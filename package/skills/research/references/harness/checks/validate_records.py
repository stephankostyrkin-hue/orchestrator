#!/usr/bin/env python3
"""Механические проверки реестров прогона. Только стандартная библиотека.
Запуск: python3 checks/validate_records.py runs/<id>
Выход: отчёт PASS/FAIL, exit 1 при любом FAIL."""
import json, sys, hashlib, re
from pathlib import Path

REGISTRIES = ["sources", "candidates", "evidence", "claims", "hypotheses",
              "extractions", "conclusions", "recommendations", "search_actions", "issues"]
REQUIRED = {
    "sources": ["id", "url_or_path", "type", "origin", "accessed"],
    "candidates": ["id", "name", "category", "fields", "status", "check_depth", "data_date"],
    "evidence": ["id", "source_id", "locator", "quote_or_obs", "method", "direction"],
    "claims": ["id", "text", "status", "significance"],
    "hypotheses": ["id", "type", "observations", "testable_consequence", "status", "impact"],
    "extractions": ["id", "source_id", "coverage", "extracted"],
    "conclusions": ["id", "text", "basis", "alternatives", "confidence", "revisit_when"],
    "recommendations": ["id", "group", "level", "action", "priority_reason", "applicability", "links", "revisit_when"],
    "search_actions": ["id", "query", "channel", "date", "result", "new_info"],
    "issues": ["id", "kind", "description", "impact", "status"],
}

def load_jsonl(path: Path):
    rows, bad = [], []
    if not path.exists():
        return rows, bad
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as e:
            bad.append((i, str(e)))
    return rows, bad

def main(run_dir: str):
    run = Path(run_dir)
    if not run.is_dir():
        print(f"FAIL: каталог прогона не найден: {run}"); return 1
    fails, warnings = [], []
    data = {}
    # 1. JSONL валидность
    for reg in REGISTRIES:
        rows, bad = load_jsonl(run / f"{reg}.jsonl")
        data[reg] = rows
        if bad:
            fails.append(f"{reg}.jsonl: {len(bad)} повреждённых строк: {bad[:3]}")
    # 2. Обязательные поля
    for reg, req in REQUIRED.items():
        for row in data.get(reg, []):
            for f in req:
                v = row.get(f)
                if v is None or v == "" or v == [] or v == {}:
                    fails.append(f"{reg} {row.get('id','?')}: пустое обязательное поле {f}")
    # 3. Связность
    src_ids = {r["id"] for r in data.get("sources", [])}
    ev_ids = {r["id"] for r in data.get("evidence", [])}
    cl_ids = {r["id"] for r in data.get("claims", [])}
    con_ids = {r["id"] for r in data.get("conclusions", [])}
    for r in data.get("evidence", []):
        if r.get("source_id") not in src_ids:
            fails.append(f"evidence {r['id']}: source_id {r.get('source_id')} не найден")
        if r.get("claim_id") and r["claim_id"] not in cl_ids:
            fails.append(f"evidence {r['id']}: claim_id {r['claim_id']} не найден")
    for r in data.get("extractions", []):
        if r.get("source_id") not in src_ids:
            fails.append(f"extraction {r['id']}: source_id не найден")
    for r in data.get("conclusions", []):
        for ref in re.findall(r"(?:ev|cl)-\d+", str(r.get("basis", ""))):
            if ref not in ev_ids and ref not in cl_ids:
                fails.append(f"conclusion {r['id']}: ссылка {ref} не найдена")
    for r in data.get("hypotheses", []):
        for ref in re.findall(r"(?:ev|cl)-\d+", str(r.get("observations", ""))):
            if ref not in ev_ids and ref not in cl_ids:
                fails.append(f"hypothesis {r['id']}: ссылка {ref} не найдена")
    for r in data.get("recommendations", []):
        for ref in re.findall(r"con-\d+", str(r.get("links", ""))):
            if ref not in con_ids:
                fails.append(f"recommendation {r['id']}: ссылка {ref} не найдена")
    # 4. Повторные внешние действия (кэш): тот же source+version+coverage в extractions
    seen = set()
    for r in data.get("extractions", []):
        key = (r.get("source_id"), str(r.get("source_version", "")), str(r.get("coverage", "")))
        if key in seen:
            fails.append(f"extraction {r['id']}: повторное извлечение той же версии по тем же вопросам {key}")
        seen.add(key)
    # 5. Точность цитат: если corpus/<source_id>.* существует и quote в кавычках - подстрока
    corpus = run / "corpus"
    for r in data.get("evidence", []):
        q = str(r.get("quote_or_obs", ""))
        if q.startswith("«") and corpus.is_dir():
            sid = r.get("source_id")
            files = list(corpus.glob(f"{sid}.*"))
            text_files = [f for f in files if f.suffix in (".txt", ".md", ".html")]
            if text_files:
                text = text_files[0].read_text(encoding="utf-8", errors="replace")
                frag = q.strip("«»").strip()
                if frag and frag not in text:
                    fails.append(f"evidence {r['id']}: цитата не найдена в corpus/{sid}")
    # 6. events.jsonl: external_action по одному source_id+version не повторяется
    events, bad = load_jsonl(run / "events.jsonl")
    if bad:
        fails.append(f"events.jsonl: повреждённые строки {bad[:3]}")
    ext_seen = {}
    for e in events:
        if e.get("type") == "external_action" and e.get("source_id"):
            key = (e.get("source_id"), e.get("version"))
            if key in ext_seen and not e.get("repeat_ok"):
                fails.append(f"events: повторное external_action {key} без repeat_ok")
            ext_seen[key] = True
    # Итог
    print(f"Прогон: {run}")
    for reg in REGISTRIES + ["events"]:
        print(f"  {reg}: {len(data.get(reg, events if reg=='events' else []))} записей")
    if warnings:
        for w in warnings: print(f"WARN: {w}")
    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails[:30]: print(f"  - {f}")
        return 1
    print("PASS: все механические проверки пройдены")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "runs/TEMPLATE"))
