#!/usr/bin/env python3
"""TDD-тесты механических проверок валидатора (checks/validate_records.py).

Дефект W-I3 (2026-10-01): checks/README.md п.2 обещает связность
  - conclusion.basis → существующие ev-/cl-
  - hypothesis.observations → существующие ev-/cl-
Код проверял только cl- в conclusions; ev- в basis и hypotheses целиком
не проверялись — висячая ссылка проходила как PASS.

Запуск: python3 -m unittest tests.test_validate_records -v (из корня обвязки)
Только стандартная библиотека (политика п.10).
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "checks"))
import validate_records  # noqa: E402


def make_run(tmpdir: Path, records: dict) -> Path:
    """Собирает минимальный прогон из переданных реестров."""
    run = Path(tmpdir) / "run"
    run.mkdir()
    for reg in validate_records.REGISTRIES + ["events"]:
        rows = records.get(reg, [])
        with open(run / f"{reg}.jsonl", "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return run


BASE_SOURCE = {"id": "src-1", "url_or_path": "https://example.com", "type": "веб",
               "origin": "первичный", "accessed": "2026-10-01"}
BASE_EVIDENCE = {"id": "ev-1", "source_id": "src-1", "locator": "url, абзац 1",
                 "quote_or_obs": "наблюдение без кавычек", "method": "web_search",
                 "direction": "поддерживает"}
BASE_CLAIM = {"id": "cl-1", "text": "утверждение", "status": "подтверждено",
              "significance": "низкая"}


class ConclusionBasisEvRefTest(unittest.TestCase):
    """conclusion.basis с висячей ev- ссылкой обязан давать FAIL."""

    def test_dangling_ev_in_basis_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = make_run(tmp, {
                "sources": [BASE_SOURCE],
                "evidence": [BASE_EVIDENCE],
                "claims": [BASE_CLAIM],
                "conclusions": [{
                    "id": "con-1",
                    "text": "вывод",
                    "basis": "ev-99 (несуществующая ссылка)",
                    "alternatives": "нет", "confidence": "средняя",
                    "revisit_when": "условие",
                }],
            })
            code = validate_records.main(str(run))
            self.assertEqual(code, 1, "висячая ev- в basis должна давать FAIL")

    def test_valid_ev_in_basis_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = make_run(tmp, {
                "sources": [BASE_SOURCE],
                "evidence": [BASE_EVIDENCE],
                "claims": [BASE_CLAIM],
                "conclusions": [{
                    "id": "con-1", "text": "вывод", "basis": "ev-1",
                    "alternatives": "нет", "confidence": "средняя",
                    "revisit_when": "условие",
                }],
            })
            code = validate_records.main(str(run))
            self.assertEqual(code, 0, "корректная ev- ссылка должна проходить")


class HypothesisObservationsRefTest(unittest.TestCase):
    """hypothesis.observations с висячей ev-/cl- ссылкой обязан давать FAIL."""

    def test_dangling_ev_in_hypothesis_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = make_run(tmp, {
                "sources": [BASE_SOURCE],
                "evidence": [BASE_EVIDENCE],
                "claims": [BASE_CLAIM],
                "hypotheses": [{
                    "id": "hyp-1", "type": "причина",
                    "observations": "ev-42 (висячая ссылка)",
                    "testable_consequence": "следствие", "status": "выдвинута",
                    "impact": "среднее",
                }],
            })
            code = validate_records.main(str(run))
            self.assertEqual(code, 1, "висячая ev- в observations должна давать FAIL")

    def test_dangling_cl_in_hypothesis_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = make_run(tmp, {
                "sources": [BASE_SOURCE],
                "evidence": [BASE_EVIDENCE],
                "claims": [BASE_CLAIM],
                "hypotheses": [{
                    "id": "hyp-1", "type": "причина",
                    "observations": "cl-77 (висячая ссылка)",
                    "testable_consequence": "следствие", "status": "выдвинута",
                    "impact": "среднее",
                }],
            })
            code = validate_records.main(str(run))
            self.assertEqual(code, 1, "висячая cl- в observations должна давать FAIL")

    def test_valid_refs_in_hypothesis_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = make_run(tmp, {
                "sources": [BASE_SOURCE],
                "evidence": [BASE_EVIDENCE],
                "claims": [BASE_CLAIM],
                "hypotheses": [{
                    "id": "hyp-1", "type": "причина",
                    "observations": "ev-1, cl-1",
                    "testable_consequence": "следствие", "status": "выдвинута",
                    "impact": "среднее",
                }],
            })
            code = validate_records.main(str(run))
            self.assertEqual(code, 0, "корректные ссылки в observations должны проходить")


if __name__ == "__main__":
    unittest.main()
