#!/usr/bin/env python3
"""Validate explicit scenario evidence, never execute or certify behavior."""
import argparse
from datetime import datetime
import errno
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat

MAX_BYTES = 2 * 1024 * 1024
KINDS = {"transcript", "snapshot", "diff", "command_output"}
STATUSES = ("evidence_present", "not_run", "blocked", "failure")


class EvidenceError(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def read_selected(root, relative):
    """Same no-symlink policy as project_check, intentionally self-contained."""
    if not nonblank(relative) or relative != relative.strip():
        raise EvidenceError("invalid_path", "Нужен непустой относительный путь без крайних пробелов")
    if (Path(relative).is_absolute() or PureWindowsPath(relative).drive or "\\" in relative
            or ":" in relative or "\x00" in relative or "#" in relative):
        raise EvidenceError("unsafe_path", "Абсолютные пути, URI и якоря запрещены")
    parts = relative.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise EvidenceError("unsafe_path", "Пустые компоненты, . и .. запрещены")
    if any(part.lower() in (".env", "auth", "auth.json", "credentials", "credentials.json", ".ssh")
           or part.lower().startswith(".env.") for part in parts):
        raise EvidenceError("protected_path", "Защищённое имя файла/каталога не читается")
    if not hasattr(os, "O_NOFOLLOW"):
        raise EvidenceError("unsupported_platform", "Нет O_NOFOLLOW: безопасное чтение недоступно")
    fd = None
    try:
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        for part in parts[:-1]:
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        child = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        os.close(fd)
        fd = child
        metadata = os.fstat(fd)
        if not stat.S_ISREG(metadata.st_mode):
            raise EvidenceError("not_regular_file", "Ожидался обычный файл")
        if metadata.st_size > MAX_BYTES:
            raise EvidenceError("file_too_large", f"Предел файла {MAX_BYTES} байт")
        blocks = []
        remaining = MAX_BYTES + 1
        while remaining:
            block = os.read(fd, min(65536, remaining))
            if not block:
                break
            blocks.append(block)
            remaining -= len(block)
        if not remaining:
            raise EvidenceError("file_too_large", f"Предел файла {MAX_BYTES} байт")
        text = b"".join(blocks).decode("utf-8")
        if not text.strip():
            raise EvidenceError("empty_file", "Пустой файл или только пробелы")
        return text
    except UnicodeError as exc:
        raise EvidenceError("invalid_utf8", "Нужен файл UTF-8") from exc
    except OSError as exc:
        code = "missing_file" if exc.errno == errno.ENOENT else "unreadable_or_unsafe_path"
        raise EvidenceError(code, "Файл отсутствует, недоступен или содержит symlink в пути") from exc
    finally:
        if fd is not None:
            os.close(fd)


def parse_json(text):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise EvidenceError("invalid_json", "Повторяющийся ключ JSON")
            result[key] = value
        return result

    def reject_constant(value):
        raise EvidenceError("invalid_json", "Нечисловая константа JSON запрещена")

    try:
        return json.loads(text, object_pairs_hook=unique_object, parse_constant=reject_constant)
    except (ValueError, RecursionError) as exc:
        raise EvidenceError("invalid_json", "Невалидный JSON или чрезмерная вложенность") from exc


def string_list(value):
    return isinstance(value, list) and bool(value) and all(nonblank(item) for item in value)


def load_catalog(path):
    try:
        selected = Path(path).absolute()
        raw = parse_json(read_selected(selected.parent.resolve(), selected.name))
    except EvidenceError:
        raise
    except (OSError, RuntimeError, ValueError) as exc:
        raise EvidenceError("invalid_catalog", "Недоступный путь каталога сценариев") from exc
    if (not isinstance(raw, dict) or type(raw.get("schema_version")) is not int
            or raw["schema_version"] != 1 or not string_list(raw.get("limitations"))
            or not isinstance(raw.get("scenarios"), list) or not raw["scenarios"]):
        raise EvidenceError("invalid_catalog", "Нужны schema_version=1, limitations и непустой scenarios")
    catalog = {}
    for item in raw["scenarios"]:
        identifier = item.get("id") if isinstance(item, dict) else None
        if (not nonblank(identifier) or not re.fullmatch(r"SCN-[A-Z]+-[0-9]{3}", identifier)
                or identifier in catalog):
            raise EvidenceError("invalid_catalog", "Неверный или повторный ID сценария")
        if not nonblank(item.get("title")) or item.get("kind") not in ("manual", "utility"):
            raise EvidenceError("invalid_catalog", "Нужны title и kind=manual/utility")
        inputs = item.get("input")
        if not isinstance(inputs, dict) or not all(nonblank(inputs.get(key)) for key in (
                "setup", "prompt_or_command", "preconditions")):
            raise EvidenceError("invalid_catalog", "Неполный input сценария")
        if not all(string_list(item.get(key)) for key in ("expected", "evidence", "limitations")):
            raise EvidenceError("invalid_catalog", "Неполные expected/evidence/limitations сценария")
        if set(item["evidence"]) - KINDS or len(set(item["evidence"])) != len(item["evidence"]):
            raise EvidenceError("invalid_catalog", "Неверные или повторные виды свидетельств")
        catalog[identifier] = item
    return catalog


class ScenarioCheck:
    def __init__(self, root):
        self.root = root
        self.report = {"status": "failure", "root": str(root), "behavior_verified": False,
                       "synthetic": None, "errors": [], "files_read": [], "scenarios": [],
                       "limitations": ["Только структура записей и наличие выбранных UTF-8 файлов; "
                                       "не проверка истинности и не независимая приёмка поведения",
                                       "manual_verdict сохранён как заявление наблюдателя; "
                                       "evidence_present не означает поведенческий pass"]}

    def error(self, code, location, message):
        self.report["errors"].append({"code": code, "location": location, "message": message})

    def read(self, path, location, as_json=False):
        try:
            text = read_selected(self.root, path)
            if path not in self.report["files_read"]:
                self.report["files_read"].append(path)
            return parse_json(text) if as_json else text
        except EvidenceError as exc:
            self.error(exc.code, location, str(exc))
            return None

    def check(self, catalog_path, evidence_path=None, selected=None):
        try:
            catalog = load_catalog(catalog_path)
            ids = list(dict.fromkeys(selected)) if selected else list(catalog)
            self.report["catalog"] = str(catalog_path)
            for identifier in ids:
                if identifier not in catalog:
                    raise EvidenceError("unknown_scenario", "Выбранного ID нет в каталоге: " + identifier)
            self.report["scenarios"] = [{"scenario_id": identifier, "status": "not_run",
                                         "reason": "Нет записи прогона"} for identifier in ids]
            if evidence_path is None:
                return self.finish()
            manifest = self.read(evidence_path, "evidence", as_json=True)
            if (not isinstance(manifest, dict) or type(manifest.get("schema_version")) is not int
                    or manifest["schema_version"] != 1 or type(manifest.get("synthetic")) is not bool
                    or not isinstance(manifest.get("runs"), list)):
                raise EvidenceError("invalid_manifest", "Нужны schema_version=1, synthetic=true/false и runs=[]")
            self.report["synthetic"] = manifest["synthetic"]
            by_id = {}
            for run in manifest["runs"]:
                identifier = run.get("scenario_id") if isinstance(run, dict) else None
                if not isinstance(identifier, str) or identifier not in catalog or identifier in by_id:
                    raise EvidenceError("invalid_manifest", "Неизвестный/повторный ID или неверный объект прогона")
                by_id[identifier] = run
            for row in self.report["scenarios"]:
                identifier = row["scenario_id"]
                if identifier in by_id:
                    self.check_run(catalog[identifier], by_id[identifier], row)
        except EvidenceError as exc:
            self.error(exc.code, "input", str(exc))
        return self.finish()

    def check_run(self, scenario, run, row):
        location = row["scenario_id"]
        before = len(self.report["errors"])
        declared = run.get("status")
        row["declared_status"] = declared
        if declared not in ("not_run", "blocked", "failure", "observed"):
            self.error("invalid_run", location, "status: not_run/blocked/failure/observed; pass не допускается")
            row["status"] = "failure"
            return
        if declared != "observed":
            if not nonblank(run.get("reason")):
                self.error("missing_reason", location, "Нужна непустая причина незавершения/неуспеха")
            row["status"] = declared
            row["reason"] = run.get("reason")
            if run.get("manual_verdict") == "pass":
                self.error("contradictory_verdict", location, "Неисполненный/заблокированный прогон не может иметь pass")
        else:
            for field in ("observer", "observed_at", "observation"):
                if not nonblank(run.get(field)):
                    self.error("missing_observation", location + "." + field, "Нужно непустое поле")
                row[field] = run.get(field)
            try:
                stamp = datetime.fromisoformat(run.get("observed_at", "").replace("Z", "+00:00"))
                if stamp.utcoffset() is None:
                    raise ValueError("timezone required")
            except (ValueError, TypeError, AttributeError):
                self.error("invalid_timestamp", location, "observed_at: ISO 8601 с часовым поясом")
            verdict = run.get("manual_verdict")
            if verdict not in ("pass", "failure", "inconclusive"):
                self.error("invalid_verdict", location, "Нужен manual_verdict=pass/failure/inconclusive")
            row["manual_verdict"] = verdict
            row["status"] = ("evidence_present" if verdict == "pass" else
                             "failure" if verdict == "failure" else "not_run")
            row["reason"] = "Заявление наблюдателя; истинность и поведение машиной не проверены"
        evidence = run.get("evidence", [])
        present_kinds = set()
        row["evidence"] = []
        if not isinstance(evidence, list):
            self.error("invalid_evidence", location, "evidence должен быть массивом объектов")
        else:
            seen = set()
            for item in evidence:
                if (not isinstance(item, dict) or not isinstance(item.get("kind"), str)
                        or item["kind"] not in KINDS or not nonblank(item.get("description"))
                        or not nonblank(item.get("path"))):
                    self.error("invalid_evidence", location, "Нужны kind, path, description")
                    continue
                pair = (item["kind"], item["path"])
                if pair in seen:
                    self.error("duplicate_evidence", location, "Повторное свидетельство")
                    continue
                seen.add(pair)
                if self.read(item["path"], location + ".evidence") is not None:
                    present_kinds.add(item["kind"])
                    row["evidence"].append({"kind": item["kind"], "path": item["path"]})
            if declared == "observed":
                missing = sorted(set(scenario["evidence"]) - present_kinds)
                if missing:
                    self.error("missing_evidence", location, "Нет видов свидетельств: " + ", ".join(missing))
        if len(self.report["errors"]) != before:
            row["status"] = "failure"

    def finish(self):
        counts = {status: 0 for status in STATUSES}
        for row in self.report["scenarios"]:
            counts[row["status"]] += 1
        self.report["summary"] = counts
        if self.report["errors"] or counts["failure"]:
            status = "failure"
        elif counts["blocked"]:
            status = "blocked"
        elif counts["not_run"] or not self.report["scenarios"]:
            status = "not_run"
        else:
            status = "evidence_present"
        self.report["status"] = status
        return self.report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Явный корень свидетельств")
    parser.add_argument("--catalog", default=str(Path(__file__).resolve().parents[1] / "references" / "scenarios.json"),
                        help="Явный каталог сценариев; по умолчанию bundle/references/scenarios.json")
    parser.add_argument("--evidence", help="JSON-манифест прогонов относительно --root; без него всё not_run")
    parser.add_argument("--scenario", action="append", help="Выбранный ID; можно повторять, без него весь каталог")
    parser.add_argument("--format", choices=("json", "text"), default="text")
    args = parser.parse_args()
    check = ScenarioCheck(args.root)
    try:
        if not args.root.strip():
            raise ValueError("empty root")
        root = Path(args.root).resolve(strict=True)
        if not root.is_dir():
            raise ValueError("not directory")
    except (OSError, RuntimeError, ValueError):
        check.error("invalid_root", "root", "Корень должен быть существующим каталогом")
        report = check.finish()
    else:
        check.root = root
        check.report["root"] = str(root)
        report = check.check(args.catalog, args.evidence, args.scenario)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("Свидетельства:", report["status"], "(поведение не подтверждено)")
        for row in report["scenarios"]:
            print(row["scenario_id"], row["status"], "-", row["reason"])
        for error in report["errors"]:
            print(f"{error['code']}: {error['location']}: {error['message']}")
    return {"evidence_present": 0, "failure": 1, "not_run": 3, "blocked": 3}[report["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
