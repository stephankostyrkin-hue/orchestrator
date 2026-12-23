#!/usr/bin/env python3
"""Read-only offline context sizes, not provider token usage or billing."""
import argparse
import json
from pathlib import Path
import re
import os
import stat
import sys

MAX_BYTES = 8 * 1024 * 1024


def read_selected(path):
    """No directories, symlink components, special files or unbounded reads."""
    if path.suffix.lower() not in {".md", ".markdown", ".json"}:
        raise ValueError("only .md, .markdown and .json files are supported")
    absolute = path.absolute()
    if any(part.is_symlink() for part in (absolute, *absolute.parents)):
        raise ValueError(f"symlink path refused: {path}")
    path = absolute.resolve(strict=True)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"not a regular file: {path}")
        if info.st_size > MAX_BYTES:
            raise ValueError(f"file exceeds {MAX_BYTES} bytes: {path}")
        raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError(f"file exceeds {MAX_BYTES} bytes: {path}")
    return path, raw.decode("utf-8")

ESTIMATOR = {"approximate": True, "method": "ceil(characters / 4)",
             "warning": "Грубая эвристика, не токенизатор модели; не измеряет списания, кэш или экономию."}


def metrics(text):
    return {"bytes": len(text.encode("utf-8")), "characters": len(text),
            "lines": len(text.splitlines()), "estimated_tokens": (len(text) + 3) // 4}


def sections(text):
    lines = text.splitlines(keepends=True)
    starts = []
    fence = None
    for index, line in enumerate(lines):
        stripped = line.rstrip("\r\n")
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", stripped)
        if marker:
            run, tail = marker.groups()
            if fence is None:
                fence = (run[0], len(run))
            elif run[0] == fence[0] and len(run) >= fence[1] and not tail.strip():
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?)|[ \t]*)$", stripped)
        if heading:
            title = re.sub(r"[ \t]+#+[ \t]*$", "", heading[2] or "")
            starts.append((index, title, len(heading[1])))
            continue
        if stripped.strip() and index + 1 < len(lines):
            underline = re.fullmatch(r" {0,3}(=+|-+)[ \t]*", lines[index + 1].rstrip("\r\n"))
            if underline and not re.match(r"^(?: {4}|\t| {0,3}[-*+>] )", stripped):
                starts.append((index, stripped.strip(), 1 if underline[1][0] == "=" else 2))
    if lines and (not starts or starts[0][0] != 0):
        starts.insert(0, (0, None, 0))
    out = []
    for i, (start, title, level) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(lines)
        out.append({"title": title, "level": level, "line_start": start + 1,
                    "line_end": end, **metrics("".join(lines[start:end]))})
    return out


METRICS = ("bytes", "characters", "lines", "estimated_tokens")


def load_baseline(path):
    _, text = read_selected(path)

    def unique(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError("duplicate key in baseline")
            out[key] = value
        return out

    data = json.loads(text, object_pairs_hook=unique)

    def require(condition):
        if not condition:
            raise ValueError("invalid or incompatible context_weight baseline report")

    def valid_metrics(item):
        require(isinstance(item, dict))
        require(all(type(item.get(key)) is int and item[key] >= 0 for key in METRICS))
        require(item["estimated_tokens"] == (item["characters"] + 3) // 4)

    require(isinstance(data, dict))
    require(data.get("schema_version") == 1 and data.get("tool") == "context_weight")
    require(data.get("estimator") == ESTIMATOR)
    require(isinstance(data.get("files"), list))
    valid_metrics(data.get("totals"))
    paths = set()
    for item in data["files"]:
        valid_metrics(item)
        require(isinstance(item.get("path"), str) and bool(item["path"]))
        require(item["path"] not in paths)
        paths.add(item["path"])
        require(isinstance(item.get("sections"), list))
        next_line = 1
        for section in item["sections"]:
            valid_metrics(section)
            require("title" in section and (section["title"] is None or isinstance(section["title"], str)))
            require(type(section.get("level")) is int and 0 <= section["level"] <= 6)
            require(type(section.get("line_start")) is int and section["line_start"] == next_line)
            require(type(section.get("line_end")) is int and section["line_end"] >= next_line)
            require(section["lines"] == section["line_end"] - next_line + 1)
            next_line = section["line_end"] + 1
        require(all(sum(s[key] for s in item["sections"]) == item[key] for key in METRICS[:3]))
    require(all(sum(item[key] for item in data["files"]) == data["totals"][key] for key in METRICS[:3]))
    return data


def compare(current, baseline):
    """Signed size deltas; section identity is (title, level, occurrence)."""
    def delta(new, old):
        return {key: new.get(key, 0) - old.get(key, 0) for key in METRICS}

    def indexed_sections(items):
        counts, indexed = {}, {}
        for section in items:
            title = (section["title"], section["level"])
            counts[title] = counts.get(title, 0) + 1
            indexed[(*title, counts[title])] = section
        return indexed

    old_files = {item["path"]: item for item in baseline["files"]}
    new_files = {item["path"]: item for item in current["files"]}
    files = []
    for path in sorted(old_files.keys() | new_files.keys()):
        old, new = old_files.get(path, {}), new_files.get(path, {})
        old_sections, new_sections = indexed_sections(old.get("sections", [])), indexed_sections(new.get("sections", []))
        section_deltas = []
        for key in list(new_sections) + [key for key in old_sections if key not in new_sections]:
            section_deltas.append({"title": key[0], "level": key[1], "occurrence": key[2],
                                   "delta": delta(new_sections.get(key, {}), old_sections.get(key, {}))})
        changes = delta(new, old)
        status = "added" if not old else "removed" if not new else "changed" if any(changes.values()) or new.get("sections") != old.get("sections") else "unchanged"
        files.append({"path": path, "status": status, "delta": changes, "sections": section_deltas})
    return {"direction": "current - baseline", "totals_delta": delta(current["totals"], baseline["totals"]),
            "files": files, "warning": "Сравниваются размеры, не смысл или фактические расходы модели."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="Explicit UTF-8 Markdown (.md, .markdown) or JSON (.json) files")
    parser.add_argument("--json", action="store_true", help="Machine-readable report")
    parser.add_argument("--compare", type=Path, help="Explicit saved context_weight JSON report")
    args = parser.parse_args(argv)
    try:
        files, seen = [], set()
        for path in args.files:
            path, text = read_selected(path)
            if path in seen:
                continue
            seen.add(path)
            files.append({"path": str(path), **metrics(text), "sections": sections(text)})
        totals = {key: sum(item[key] for item in files) for key in ("bytes", "characters", "lines")}
        totals["estimated_tokens"] = (totals["characters"] + 3) // 4
        report = {"schema_version": 1, "tool": "context_weight", "estimator": ESTIMATOR,
                  "files": files, "totals": totals}
        if args.compare:
            report["comparison"] = compare(report, load_baseline(args.compare))
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print(ESTIMATOR["warning"])
            print("method:", ESTIMATOR["method"])
            for item in files:
                print(item["path"], {key: item[key] for key in totals})
                for section in item["sections"]:
                    print(f'  {section["line_start"]}-{section["line_end"]} {section["title"] or "(preamble)"}: '
                          f'{ {key: section[key] for key in METRICS} }')
            print("total:", totals)
            if "comparison" in report:
                print("current - baseline:", report["comparison"]["totals_delta"])
                for item in report["comparison"]["files"]:
                    print(item["status"], item["path"], item["delta"])
                print(report["comparison"]["warning"])
        return 0
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
