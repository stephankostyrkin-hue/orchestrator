#!/usr/bin/env python3
"""Offline, read-only lexical candidates, never semantic duplicate verdicts."""
import argparse
from bisect import bisect_right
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


WARNING = "Проверьте отрицания, статус, область и исключения вручную; похожесть слов не доказывает дубль."


def normalize(text):
    return " ".join(re.sub(r"[^\w\s]", " ", text.casefold()).split())


def similarity(left, right):
    a, b = normalize(left).split(), normalize(right).split()
    best = 0.0
    for size in (1, 2):
        sa = {tuple(a[i:i + size]) for i in range(max(1, len(a) - size + 1))} if a else set()
        sb = {tuple(b[i:i + size]) for i in range(max(1, len(b) - size + 1))} if b else set()
        if sa and sb:
            best = max(best, len(sa & sb) / len(sa | sb))
    return best


def markdown_rules(path, text):
    """Plain paragraphs/list items, not a full CommonMark semantic parser."""
    rules, block = [], []
    lines = text.splitlines()
    start = end = 0
    fence = None
    section = None

    def flush():
        if block and normalize(" ".join(block)):
            rules.append({"source": str(path), "line_start": start, "line_end": end,
                          "text": " ".join(block), "status": None, "scope": None,
                          "section": section})
        block.clear()

    for index, content in enumerate(lines):
        line = index + 1
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", content)
        if marker:
            flush()
            run, tail = marker.groups()
            if fence is None:
                fence = (run[0], len(run))
            elif run[0] == fence[0] and len(run) >= fence[1] and not tail.strip():
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r"^ {0,3}#{1,6}(?:[ \t]+(.*)|[ \t]*)$", content)
        setext = index + 1 < len(lines) and re.fullmatch(r" {0,3}(?:=+|-+)[ \t]*", lines[index + 1]) and content.strip()
        if heading or setext:
            flush()
            section = heading[1] if heading else content.strip()
            continue
        if not content.strip() or re.fullmatch(r"\s*([-*_])(?:\s*\1){2,}\s*|\s*=+\s*", content):
            flush()
            continue
        bullet = re.match(r"^\s*(?:[-*+][ \t]+|\d+[.)][ \t]+)(.*)", content)
        if bullet:
            flush()
            content = bullet[1]
        if not block:
            start = line
        block.append(content.strip())
        end = line
    flush()
    return rules


def json_rules(path, text):
    """Locate string values by JSON pointer, not by searching repeated text."""
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    data = json.loads(text, object_pairs_hook=unique)
    spans = {}
    line_ends = [match.end() for match in re.finditer(r"\r\n|[\n\r\v\f\x1c-\x1e\x85\u2028\u2029]", text)]
    decoder = json.JSONDecoder()

    def space(pos):
        while pos < len(text) and text[pos] in " \t\r\n":
            pos += 1
        return pos

    def locate(pos, pointer):
        pos = space(pos)
        start = pos
        if text[pos] in "[{":
            array = text[pos] == "["
            pos = space(pos + 1)
            index = 0
            while text[pos] != ("]" if array else "}"):
                if array:
                    key = str(index)
                else:
                    key, pos = decoder.raw_decode(text, pos)
                    pos = space(pos) + 1  # colon, syntax already validated
                escaped = key.replace("~", "~0").replace("/", "~1")
                pos = space(locate(pos, pointer + "/" + escaped))
                index += 1
                if text[pos] == ",":
                    pos = space(pos + 1)
                else:
                    break
            pos += 1
        else:
            _, pos = decoder.raw_decode(text, pos)
        spans[pointer] = (bisect_right(line_ends, start) + 1, bisect_right(line_ends, pos - 1) + 1)
        return pos

    locate(0, "")
    prefix = ""
    if isinstance(data, dict) and isinstance(data.get("rules"), list):
        data, prefix = data["rules"], "/rules"
    if not isinstance(data, list):
        raise ValueError("JSON must be a list or an object with a rules list")
    rules = []
    for index, item in enumerate(data):
        pointer = f"{prefix}/{index}"
        status = scope = None
        if isinstance(item, str):
            value = item
        elif isinstance(item, dict):
            keys = [key for key in ("text", "compila", "rule") if key in item]
            if len(keys) != 1 or not isinstance(item[keys[0]], str):
                raise ValueError("each rule needs exactly one string: text, compila or rule")
            value, pointer = item[keys[0]], pointer + "/" + keys[0]
            status, scope = item.get("status"), item.get("scope")
            if any(v is not None and not isinstance(v, str) for v in (status, scope)):
                raise ValueError("status and scope must be strings or null")
        else:
            raise ValueError("each rule must be a string or an object")
        if normalize(value):
            start, end = spans[pointer]
            rules.append({"source": str(path), "pointer": pointer, "line_start": start,
                          "line_end": end, "text": value, "status": status, "scope": scope})
    return rules


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="Explicit UTF-8 Markdown (.md, .markdown) or JSON (.json) files; no traversal")
    parser.add_argument("--json", action="store_true", help="Machine-readable output")
    args = parser.parse_args(argv)
    try:
        rules, seen = [], set()
        for path in args.files:
            path, text = read_selected(path)
            if path in seen:
                continue
            seen.add(path)
            rules.extend(json_rules(path, text) if path.suffix.lower() == ".json" else markdown_rules(path, text))
            if len(rules) > 1000:
                raise ValueError("at most 1000 nonempty rules per invocation; select fewer files")
        hits = []
        for i, left in enumerate(rules):
            for right in rules[i + 1:]:
                score = similarity(left["text"], right["text"])
                if score >= 0.6:
                    negation = {"не", "нет", "нельзя", "запрещено", "без", "not", "never", "no", "mustn't"}
                    mismatch = bool(set(normalize(left["text"]).split()) & negation) != bool(set(normalize(right["text"]).split()) & negation)
                    warnings = [WARNING]
                    if mismatch:
                        warnings.append("Различаются признаки отрицания: возможны противоположные правила.")
                    if left["status"] != right["status"]:
                        warnings.append("Различается статус; отменённое не считать действующей нормой.")
                    if left["scope"] != right["scope"]:
                        warnings.append("Различается область действия.")
                    hits.append({"left": left, "right": right, "score": score,
                                 "kind": "lexical_candidate", "negation_mismatch": mismatch,
                                 "warnings": warnings})
        report = {"rule_count": len(rules), "candidates": hits, "warnings": [WARNING]}
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print(WARNING)
            for hit in hits:
                print(f'{hit["score"]:.3f}: {hit["left"]["source"]}:{hit["left"]["line_start"]} - '
                      f'{hit["right"]["source"]}:{hit["right"]["line_start"]}')
                for side in ("left", "right"):
                    item = hit[side]
                    print(f'  {side}: {item["text"]} [status={item["status"]!r}, scope={item["scope"]!r}]')
                for warning in hit["warnings"]:
                    print("  warning:", warning)
        return 1 if hits else 0
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
