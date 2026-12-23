#!/usr/bin/env python3
"""Read-only, explicit-scope project structure diagnostics (stdlib only)."""
import argparse
import errno
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat

MAX_BYTES = 2 * 1024 * 1024


class CheckError(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def relative_parts(value):
    """Validate literally, before normalization or opening any target."""
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise CheckError("invalid_path", "Нужен непустой относительный путь без крайних пробелов")
    if (Path(value).is_absolute() or PureWindowsPath(value).drive or "\\" in value
            or ":" in value or "\x00" in value or "#" in value):
        raise CheckError("unsafe_path", "Абсолютные пути, URI, обратный слеш и якоря здесь запрещены")
    parts = value.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise CheckError("unsafe_path", "Пустые компоненты, . и .. запрещены")
    for part in parts:
        low = part.lower()
        if low == ".env" or low.startswith(".env.") or low in (
                "auth", "auth.json", "credentials", "credentials.json", ".ssh"):
            raise CheckError("protected_path", "Защищённое имя файла/каталога не читается")
    return parts


def read_selected(root, relative):
    """Pin directories with dir_fd; refuse ALL symlinks, special/large files.

    O_NOFOLLOW on each component also prevents a symlink-swap escape between
    validation and open. This is not a sandbox against hostile OS/root changes.
    """
    parts = relative_parts(relative)
    if not hasattr(os, "O_NOFOLLOW"):
        raise CheckError("unsupported_platform", "Нет O_NOFOLLOW: безопасное чтение недоступно")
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
            raise CheckError("not_regular_file", "Ожидался обычный файл")
        if metadata.st_size > MAX_BYTES:
            raise CheckError("file_too_large", f"Предел файла {MAX_BYTES} байт")
        chunks = []
        remaining = MAX_BYTES + 1
        while remaining:
            block = os.read(fd, min(65536, remaining))
            if not block:
                break
            chunks.append(block)
            remaining -= len(block)
        if remaining == 0:
            raise CheckError("file_too_large", f"Предел файла {MAX_BYTES} байт")
        text = b"".join(chunks).decode("utf-8")
        if not text.strip():
            raise CheckError("empty_file", "Файл пустой или содержит только пробелы")
        return text
    except UnicodeError as exc:
        raise CheckError("invalid_utf8", "Файл должен быть UTF-8") from exc
    except OSError as exc:
        code = "missing_file" if exc.errno == errno.ENOENT else "unreadable_or_unsafe_path"
        raise CheckError(code, "Файл отсутствует, недоступен или путь содержит symlink") from exc
    finally:
        if fd is not None:
            os.close(fd)


def parse_json(text):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise CheckError("invalid_json", "Повторяющийся ключ JSON")
            result[key] = value
        return result
    try:
        return json.loads(text, object_pairs_hook=unique_object,
                          parse_constant=lambda value: (_ for _ in ()).throw(
                              CheckError("invalid_json", "Нечисловые константы JSON запрещены")))
    except (ValueError, RecursionError) as exc:
        raise CheckError("invalid_json", "Невалидный JSON (или чрезмерная вложенность)") from exc


def meaningful(value, depth=0):
    if depth > 64:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, list):
        return bool(value) and all(meaningful(item, depth + 1) for item in value)
    if isinstance(value, dict):
        return bool(value) and all(meaningful(item, depth + 1) for item in value.values())
    return False  # false/0/null are not explanations of applicability.


def field_list(value, location, allow_empty=False):
    if (not isinstance(value, list) or (not value and not allow_empty)
            or any(not isinstance(item, str) or not item.strip() for item in value)
            or len(value) != len(set(value))):
        raise CheckError("invalid_pipeline", "Нужен список непустых уникальных имён: " + location)
    return value


def load_pipeline(path):
    # This ONE explicit external input is selected by the operator, never discovered.
    try:
        selected = Path(path).absolute()
        raw = parse_json(read_selected(selected.parent.resolve(), selected.name))
    except CheckError:
        raise
    except (OSError, RuntimeError, ValueError) as exc:
        raise CheckError("invalid_pipeline", "Недоступный путь pipeline") from exc
    if not isinstance(raw, list) or not raw:
        raise CheckError("invalid_pipeline", "pipeline должен быть непустым массивом стадий")
    stages = {}
    for item in raw:
        stage = item.get("stage_id") if isinstance(item, dict) else None
        if not isinstance(stage, str) or not re.fullmatch(r"PIPE-[0-9]{2}", stage) or stage in stages:
            raise CheckError("invalid_pipeline", "Некорректный или повторный stage_id")
        stages[stage] = item
    return stages


class ProjectCheck:
    def __init__(self, root):
        self.root = root
        self.report = {"status": "failure", "root": str(root), "entry": {"path": None},
                       "roles": {}, "files_read": [], "errors": [],
                       "semantic_acceptance": False, "completion": {"status": "not_requested"},
                       "limitations": ["Только наличие и структура явно выбранных файлов; "
                                       "не смысловая или поведенческая приёмка"]}

    def error(self, code, location, message):
        self.report["errors"].append({"code": code, "location": location, "message": message})

    def read(self, relative, location, as_json=False):
        try:
            text = read_selected(self.root, relative)
            if relative not in self.report["files_read"]:
                self.report["files_read"].append(relative)
            return parse_json(text) if as_json else text
        except CheckError as exc:
            self.error(exc.code, location, str(exc))
            return None

    def check_files(self, roles_path=None, entry_override=None):
        roles = {}
        if roles_path is not None:
            value = self.read(roles_path, "roles", as_json=True)
            if not isinstance(value, dict) or not value:
                self.error("invalid_roles", "roles", "Нужна непустая карта роль -> относительный путь")
            else:
                roles = value
        for name, value in roles.items():
            if not name.strip() or not isinstance(value, str) or not value.strip():
                self.error("invalid_roles", "roles", "Роль и путь должны быть непустыми строками")
                continue
            self.read(value, "roles." + name)
            self.report["roles"][name] = value
        # lexists matters: an empty file or dangling symlink MUST NOT trigger fallback.
        entry = next((name for name in (".hermes.md", "AGENTS.md")
                      if os.path.lexists(self.root / name)), None)
        alternative = entry_override if entry_override is not None else roles.get("entry")
        if entry is None:
            entry = alternative
        elif alternative is not None and alternative != entry:
            self.report["limitations"].append("Альтернативный вход не заменяет .hermes.md/AGENTS.md")
        self.report["entry"]["path"] = entry
        if entry is None:
            self.error("entry_missing", "entry", "Нет .hermes.md/AGENTS.md или явно заданного входа")
        else:
            self.read(entry, "entry")

    def check_completion(self, stage_id, completion_path, pipeline_path):
        self.report["completion"] = {"stage_id": stage_id, "status": "failure",
                                     "pipeline": pipeline_path}
        try:
            stages = load_pipeline(pipeline_path)
            if stage_id not in stages:
                raise CheckError("unknown_stage", "stage_id отсутствует в выбранном pipeline")
            stage = stages[stage_id]
            data = self.read(completion_path, "completion", as_json=True)
            if not isinstance(data, dict):
                raise CheckError("invalid_completion", "completion JSON должен быть объектом пакетов")
            contract = stage.get("completion")
            if contract is None:
                self.report["completion"]["status"] = "no_contract"
                self.report["limitations"].append("У выбранной стадии нет структурного completion-контракта")
                return
            if not isinstance(contract, dict) or not contract:
                raise CheckError("invalid_pipeline", "Пустой или неверный completion-контракт")
            before = len(self.report["errors"])
            packages = 0
            for name, descriptor in contract.items():
                if name == "deferred_until_implementation":
                    field_list(descriptor, name, allow_empty=True)
                    continue  # Planning must not fabricate implementation evidence.
                if name not in ("design_package", "requirements_package"):
                    raise CheckError("unsupported_contract", "Неизвестный контейнер completion: " + name)
                packages += 1
                self.check_package(name, descriptor, data.get(name))
            if not packages:
                raise CheckError("invalid_pipeline", "Нет пакета завершения в completion")
            if len(self.report["errors"]) == before:
                self.report["completion"]["status"] = "structure_ok"
        except CheckError as exc:
            self.error(exc.code, "completion", str(exc))

    def check_package(self, name, descriptor, package):
        if not isinstance(descriptor, dict) or not descriptor:
            raise CheckError("invalid_pipeline", "Не задан состав " + name)
        allowed = {"required_fields", "ui_required_fields", "no_ui_required_fields",
                   "required_states", "security_checklist_fields"}
        if set(descriptor) - allowed:
            raise CheckError("unsupported_contract", "Неизвестные поля схемы " + name)
        for key, value in descriptor.items():
            field_list(value, name + "." + key, allow_empty=(key == "required_states"))
        if "required_fields" in descriptor:
            required = descriptor["required_fields"]
        elif "ui_required_fields" in descriptor and "no_ui_required_fields" in descriptor:
            ui = package.get("ui_applicable") if isinstance(package, dict) else None
            needs_choice = (descriptor["ui_required_fields"] != descriptor["no_ui_required_fields"]
                            or bool(descriptor.get("required_states")))
            if needs_choice and type(ui) is not bool:
                self.error("missing_or_invalid_field", name + ".ui_applicable", "Нужно явное true/false")
            required = descriptor["no_ui_required_fields" if ui is False else "ui_required_fields"]
        else:
            raise CheckError("invalid_pipeline", "Нет required_fields или двух веток UI в " + name)
        if not isinstance(package, dict):
            self.error("missing_package", name, "Нужен объект пакета")
            return
        for key in required:
            value = package.get(key)
            if not meaningful(value):
                self.error("missing_or_empty_field", name + "." + key, "Отсутствует или пустое поле")
            elif key.endswith("_ref"):
                if not isinstance(value, str):
                    self.error("invalid_ref", name + "." + key, "Ссылка должна быть строкой path[#anchor]")
                else:
                    target, sep, anchor = value.partition("#")
                    if sep and not anchor.strip():
                        self.error("invalid_ref", name + "." + key, "Пустой якорь")
                    self.read(target, name + "." + key)
        nested = [("security_checklist", descriptor.get("security_checklist_fields", []))]
        if package.get("ui_applicable") is not False:
            nested.append(("states", descriptor.get("required_states", [])))
        for container, fields in nested:
            if not fields:
                continue
            values = package.get(container)
            if not isinstance(values, dict):
                self.error("invalid_field_type", name + "." + container, "Нужен объект с именованными полями")
                continue
            for key in fields:
                if not meaningful(values.get(key)):
                    self.error("missing_or_empty_field", name + "." + container + "." + key,
                               "Отсутствует или пустое поле")

    def finish(self):
        self.report["status"] = "failure" if self.report["errors"] else "structure_ok"
        return self.report


def emit(report, output_format):
    if output_format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("Структурная проверка:", report["status"])
        print("Вход:", report["entry"]["path"] or "не найден")
        for error in report["errors"]:
            print(f"{error['code']}: {error['location']}: {error['message']}")
        for note in report["limitations"]:
            print("Ограничение:", note)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Явный корень проекта")
    parser.add_argument("--roles", help="JSON-карта роль -> путь, относительно корня")
    parser.add_argument("--entry", help="Альтернативный вход, только если нет стандартного")
    parser.add_argument("--stage", help="Точный stage_id из выбранного pipeline")
    parser.add_argument("--pipeline", help="Явно выбранный UTF-8 pipeline JSON (в том числе вне проекта)")
    parser.add_argument("--completion", help="JSON пакетов завершения, относительно корня проекта")
    parser.add_argument("--format", choices=("json", "text"), default="text")
    args = parser.parse_args()
    check = ProjectCheck(args.root)
    try:
        if not args.root.strip():
            raise ValueError("empty root")
        root = Path(args.root).resolve(strict=True)
        if not root.is_dir():
            raise ValueError("not directory")
    except (OSError, RuntimeError, ValueError):
        check.error("invalid_root", "root", "Корень должен быть существующим каталогом")
    else:
        check.root = root
        check.report["root"] = str(root)
        check.check_files(args.roles, args.entry)
        options = (args.stage, args.pipeline, args.completion)
        if any(value is not None for value in options):
            if not all(isinstance(value, str) and value.strip() for value in options):
                check.error("completion_options", "completion", "Нужны вместе --stage, --pipeline и --completion")
            else:
                check.check_completion(args.stage, args.completion, args.pipeline)
    report = check.finish()
    emit(report, args.format)
    return 0 if report["status"] == "structure_ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
