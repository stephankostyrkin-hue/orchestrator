"""Read-only review of Codex exec --json output. Exit 1 means human review is needed."""
import argparse
import json
import re
import shlex
import sys
from pathlib import Path


def cat_paths(command):
    """Recognize plain cat commands only. Never execute commands in a trace."""
    try:
        words = shlex.split(command)
        if len(words) == 3 and Path(words[0]).name in {"sh", "bash", "zsh"} and words[1] in {"-lc", "-c"}:
            command = words[2]
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        lexer.commenters = ""
        segments = [[]]
        for word in lexer:
            if word in {";", "&&"}:
                segments.append([])
            else:
                segments[-1].append(word)
    except ValueError:
        return []
    if any(len(part) < 2 or part[0] != "cat" for part in segments):
        return []
    paths = [word for part in segments for word in part[1:]]
    if any(word.startswith("-") or any(c in word for c in "|&;<>$()*?[]`") for word in paths):
        return []
    return paths


def has_skill_header(output, name):
    parts = output.split("---", 2)
    return (len(parts) == 3 and not parts[0].strip() and parts[2].strip()
            and re.search(r"(?m)^name:\s*['\"]?" + re.escape(name) + r"['\"]?\s*$", parts[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--skill", action="append", default=[], help="Skill claimed at delivery; repeat for each")
    parser.add_argument("--source", type=Path, action="append", default=[], metavar="SKILL.md",
                        help="Trusted local edition. For batched cat, require its full text and matching path.")
    parser.add_argument("--workdir", type=Path, help="Known working directory of relative cat paths")
    parser.add_argument("--expect", action="append", default=[], metavar="METHOD",
                        help="Method expected from the task or route before the work; repeat for each")
    parser.add_argument("--before-line", type=int, help="First dependent action in this trace (1-based)")
    parser.add_argument("--feedback", help="Exact user correction or complaint from the task")
    args = parser.parse_args()
    sources = {}
    for source in args.source:
        if source.name != "SKILL.md" or source.parent.name in sources:
            parser.error("--source требует один точный SKILL.md на имя метода")
        body = source.read_text()
        if not has_skill_header(body, source.parent.name):
            parser.error(f"Некорректный заголовок {source}")
        sources[source.parent.name] = (source.resolve(), body.rstrip())
    observed = {}
    issues = []
    completed = 0
    started = 0
    failed_commands = []
    lines = args.trace.read_text().splitlines()
    for line_no, line in enumerate(lines, 1):
        if not line.strip():
            continue
        event = json.loads(line)
        kind = event.get("type")
        if kind == "turn.started":
            started += 1
        if kind == "turn.completed":
            completed += 1
            if started != 1 or completed != 1:
                issues.append(f"Неверная граница завершения хода, строка {line_no}")
        if kind in {"error", "turn.failed"}:
            issues.append(f"Сбой сессии, строка {line_no}")
        item = event.get("item") or {}
        if kind != "item.completed" or item.get("type") != "command_execution":
            continue
        if started != 1 or completed:
            issues.append(f"Команда вне проверяемого хода, строка {line_no}")
            continue
        if item.get("exit_code") != 0:
            failed_commands.append(line_no)
            continue
        paths = cat_paths(item.get("command", ""))
        output = item.get("aggregated_output") or ""
        for word in paths:
            path = Path(word)
            if path.name != "SKILL.md":
                continue
            name = path.parent.name
            if name in sources:
                trusted, body = sources[name]
                if not path.is_absolute():
                    if args.workdir is None:
                        continue
                    path = args.workdir / path
                if path.resolve() != trusted or body not in output:
                    continue
            elif len(paths) != 1 or not has_skill_header(output, name):
                continue
            observed.setdefault(name, []).append([line_no, str(path)])
    if completed != 1 or started != 1:
        issues.append("Нужна полная трасса одного хода")
    if not args.skill:
        issues.append("Укажите заявленные методы или вручную сравните выбранный маршрут с задачей")
    if args.before_line is not None and not 1 <= args.before_line <= len(lines):
        parser.error("--before-line выходит за границы журнала")
    for name in dict.fromkeys(args.expect):
        if name not in args.skill:
            issues.append(f"Ожидался {name}, его нет среди переданных заявленных методов. Сверьте результат, пропуск или замену")
    for name in dict.fromkeys(args.skill + args.expect):
        if name not in observed:
            issues.append(f"Чтение {name} не подтверждено поддерживаемым форматом")
        elif args.before_line is not None and not any(n < args.before_line for n, _ in observed[name]):
            issues.append(f"Раннее чтение {name} до зависимого действия не подтверждено")
    if failed_commands:
        issues.append(f"Проверить причины и повторную проверку для команд в строках {failed_commands}")
    if args.feedback:
        issues.append("Проверить претензию по исходному результату, причину, исправление и повторный сценарий")
    print(json.dumps({"наблюдаемые чтения": observed, "на разбор": issues,
                      "ожидаемые методы": args.expect,
                      "область": "Одиночный cat подтверждается заголовком и непустым телом, пакетный — указанной через --source редакцией и полным текстом в выводе. Ожидаемые методы и границу действия задаёт проверяющий. Редакцию, обоснованность выбора, замену и результат сверяют по задаче."},
                     ensure_ascii=False, indent=2))
    return int(bool(issues))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, AttributeError) as error:
        sys.exit(f"Журнал не проверен: {error}")
