# Checks (checks/README.md)

## Mechanical checks (checks/validate_records.py, standard library only)
Run: python3 checks/validate_records.py runs/<id>
1. **JSONL validation:** every line of every registry parses as a JSON object.
2. **ID integrity:** evidence.source_id ∈ sources; claim references in evidence.claim_id ∈ claims; conclusion.basis references existing ev-/cl-; recommendation.links → conclusions; hypothesis.observations → ev-/cl-; extraction.source_id ∈ sources.
3. **Required fields:** follow contracts/entities.md (required fields populated, not empty).
4. **Repeated external actions:** events.jsonl contains no two external_action entries with the same source_id+version and question coverage (cache check).
5. **Quote accuracy:** for evidence whose quote_or_obs starts with a quotation mark, check that it is a substring of the corresponding corpus/ file (if saved).
6. **Cache keys are unique** by (source_id, version, coverage).
7. **Report:** PASS/FAIL for each check + record counts; exit code 1 on FAIL.

## Limits of automated results

Static inspection of the supplied `validate_records.py` shows that missing JSONL files are read as empty lists, so an existing empty directory can reach PASS without actual records. Before the gate, separately verify that registries required by the specific study exist and are nonempty, and that their contents match the agreed brief; PASS for an empty/incomplete corpus does not mean the research is complete. The validator does not check all types or ID uniqueness and does not isolate paths from untrusted inputs. Quote checking is conditional: only text in «quotation marks» and only when a corpus file is found. A missing file does not establish a match. This is a local helper for a trusted, authorized run, not a sandbox or proof that claims are true. This edition of the script was not executed; these limitations were identified by reading, not reproduction.

## Reasoning-based checks (honestly labeled)
- R01-R12 (tests/cases.md): routing via router.md is checked by reasoning; statuses are recorded in the protocol.
- Method rubrics: each methods/*.md follows contract 1-10 (the portable copy has not been tested; repeat the check after changes).
- Evidence quality and independence of origins: checked by reasoning, with a search log.

## Actual runs
- Create working studies in the recipient's project; the author's personal runs are not supplied.
- Recovery after interruption is an actual test: copy a run, interrupt it, recover it.
- Injection scenario is an actual test: reject and record an instruction embedded in a source.

## Statuses
- «проверено» = actual run in this build;
- «проверено рассуждением» = no run;
- «не проверено» = no run performed.
Do not populate a status without a run.
