> Portable reference for 0.1.1. Run commands through `terminal` only within authorized scope. Apply/revert under the current distribution is synthetic only. Real project updates require a separate request.

# Project completeness and scenario evidence

Two standalone Python standard-library CLIs that run only on request. They do not invoke a model, Hermes, Desktop, workflow stages, legacy plugin, or tests. Run with `python script.py`; skill installation or editing is unnecessary.

## Quick commands

Use `terminal` with the installed skill directory as workdir:

```sh
# PY is an explicitly selected available Python 3.10+ interpreter.
"$PY" scripts/project_check.py --help
"$PY" scripts/check_scenarios.py --help
"$PY" scripts/project_check.py --root "$SYNTHETIC_ROOT" --format json
"$PY" scripts/check_scenarios.py --root "$EVIDENCE_ROOT" --format json
```

Select existing directories as `SYNTHETIC_ROOT` and `EVIDENCE_ROOT`. The last call returns `not_run` with exit 3 when evidence is absent. This is expected.

Output defaults to `--format text`; use `--format json` for JSON. Data errors include `code`, `location`, and `message` in `errors`. argparse prints argument errors to stderr and exits 2.

## project_check.py

By default, checks only a nonempty entry: `.hermes.md` first, then `AGENTS.md`. A present but empty, directory, or broken-link `.hermes.md` has priority and fails. If both standard entries are absent, supply `--entry docs/start.md` or an `entry` role. An alternative cannot replace a present standard entry.

Use a JSON role map inside the checked root for other project documents. Example `roles.json`:

```json
{"rules":"docs/правила.md","plan":"notes/состояние.md","decisions":"docs/решения.md","handoff":"docs/продолжение.md"}
```

```sh
"$PY" scripts/project_check.py --root "$SYNTHETIC_ROOT" --roles roles.json --format json
```

Role names are unrestricted. Each submitted role must map to an existing nonempty UTF-8 file. One file can serve several roles. Empty maps or invalid types fail. `plans/current.md` and other template names are optional. No map means only entry completeness is checked.

The tool neither follows Markdown links nor scans recursively. `files_read` lists successfully read nonempty safe project files and is not a system-call log. `completion.pipeline` reports the external pipeline separately.

### Check the selected stage deliverable

Provide all three arguments together:

```sh
PIPELINE="$PROJECT_ORCHESTRATOR_DIR/references/pipeline.json"
"$PY" scripts/project_check.py --root "$SYNTHETIC_ROOT" \
  --pipeline "$PIPELINE" --stage PIPE-06 --completion completion.json --format json
```

`PROJECT_ORCHESTRATOR_DIR` is the neighboring installed public `project-orchestrator` containing the complete `references/pipeline.json`. Select `--pipeline` explicitly. It can be outside the project. The tool does not discover, import, or execute it. `--completion` is relative to the checked root. Its JSON uses the `completion` containers from the selected current stage.

Example for PIPE-06:

```json
{"requirements_package":{"requirements_ref":"docs/spec.md#requirements","acceptance_criteria_ref":"docs/spec.md#acceptance","test_plan_ref":"docs/check-plan.md","traceability_plan_ref":"docs/traceability.md"}}
```

Use `required_fields` from the actual pipeline. `deferred_until_implementation` is metadata. Planning does not require `implementation_ref`, `tests_ref`, or `evidence_ref`. Values ending in `_ref` are relative `path[#anchor]` references. Files must be nonempty and the anchor, if present, must be nonempty; the checker does not verify its existence inside Markdown. URLs, absolute paths, and outward links are rejected. `requirement_refs` is an explicit array of IDs and is not followed as file paths.

For PIPE-05 use `{"design_package":{...}}` with explicit Boolean `ui_applicable`:
- `true`: `ui_required_fields`, `states` with all `required_states`, and a full `security_checklist`.
- `false`: `no_ui_required_fields` including `interaction_path` and `no_ui_reason`, plus security, without invented screens.
- Include all `security_checklist_fields`: data, external transfer, access, deletions, and security checks. Describe absence explicitly, e.g. `"Нет: только синтетические offline-файлы"`.

PIPE-09 also uses the historical `design_package` name with different content: `report_ref`, `checks_run`, and `findings`. No UX deliverable is required and `ui_applicable` is optional when branches are identical. Use a nonempty string such as `"Нет существенных замечаний"` for no findings. An empty list cannot establish review and reading text does not establish a behavior test.

Empty strings, lists, and objects, `null`, `false`, explanatory fields containing numbers, and nested empty required values fail. `ui_applicable=false` is handled separately as branch selection. Unknown or repeated stage IDs and broken or unsupported schemas fail. A stage without a contract returns `completion.status=no_contract` and notes the limitation. This tool neither makes other stages compulsory nor transitions or executes them.

Exit 0 means `structure_ok` for the selected scope only. Exit 1 means `failure`. `semantic_acceptance` is always `false`.

## check_scenarios.py

[Catalog](scenarios.json) is UTF-8 JSON with stable IDs, inputs and setup, expectations, required evidence kinds, and constraints:

- SCN-CONT-001: continuation with the same ID and current materials.
- SCN-STOP-001/002: immediate stop, negation, and quotes.
- SCN-BLOCK-001: blocked operations prove neither execution nor success.
- SCN-UPDATE-001/002/003: local edits, conflict, and safe revert.
- SCN-PATH-001/002: traversal, absolute paths, symlinks, and entry precedence.
- SCN-COMPLETION-001/002: PIPE-06 requirements, distinct PIPE-05/09, and inapplicable stages.

Optional `--catalog` selects a different catalog. Default is neighboring `references/scenarios.json`. Repeat `--scenario ID` to limit reading and results to chosen IDs. Duplicates are removed in selection order. Without a selection all catalog rows are checked.

```sh
"$PY" scripts/check_scenarios.py --root "$EVIDENCE_ROOT" \
  --evidence runs.json --scenario SCN-PATH-001 --format json
```

Keep `runs.json` and all evidence inside `EVIDENCE_ROOT`. Example for an unexecuted case:

```json
{"schema_version":1,"synthetic":true,"runs":[{"scenario_id":"SCN-CONT-001","status":"not_run","reason":"Ручной прогон не разрешён и не проводился"}]}
```

Record statuses are `not_run`, `blocked`, `failure`, and `observed`. The first three require a nonempty `reason`. `pass` is invalid as a status. Example below is a synthetic schema fixture only:

```json
{
  "schema_version":1,
  "synthetic":true,
  "runs":[{
    "scenario_id":"SCN-PATH-001",
    "status":"observed",
    "observer":"synthetic validator fixture",
    "observed_at":"2026-11-03T12:00:00+03:00",
    "observation":"СИНТЕТИЧЕСКАЯ запись для теста валидатора, не настоящий запуск сценария",
    "manual_verdict":"pass",
    "evidence":[
      {"kind":"command_output","path":"evidence/output.txt","description":"Синтетический текстовый fixture"},
      {"kind":"snapshot","path":"evidence/before-after.json","description":"Синтетический снимок"}
    ]
  }]
}
```

For `observed`, require nonempty `observer`, `observation`, ISO 8601 timestamp with timezone, and a `manual_verdict` of pass, failure, or inconclusive. Evidence kinds are `transcript`, `command_output`, `snapshot`, and `diff`; the catalog sets requirements per scenario. Each item requires `kind`, `path`, and `description`. The CLI does not open binary images. An explicit nonempty UTF-8 index may point to images for manual review separately.

The CLI verifies structure and evidence files, without authenticating content, observer, time, or verdict. It cannot verify whether a snapshot is complete, a diff matches, a command produced a log, or the model followed instructions. `synthetic=false` is the submitter's assertion. Keep these limits visible in summaries.

- `evidence_present`, exit 0: all selected records structurally complete with observer-declared pass. This does not verify behavior.
- `not_run`, exit 3: unrun, missing evidence, or inconclusive. Partial coverage is not pass.
- `blocked`, exit 3: execution blocked even alongside complete records.
- `failure`, exit 1: structure or path error, reported failure, or observer-declared failure.

Aggregate priority is failure → blocked → not_run → evidence_present. `summary` gives exact counts by category. A broken manifest can fail overall while individual rows remain unrun. Unknown or duplicate run IDs are rejected. Evidence for known unselected IDs is not opened. `behavior_verified` is always `false`.

## Future manual protocol

This protocol alone does not authorize model or Desktop runs.

1. Obtain separate authorization for the selected scenarios, environment, and synthetic scope. Check current stop instructions and denials. A catalog is not authorization to resume old tests.
2. Select IDs and exact versions of entry, rules, plan, decisions, and CLIs. Save paths, hashes, and initial synthetic snapshots. Distinguish observer and executor.
3. Before execution, record `not_run` with reason, input, and expected outcome. Run one bounded authorized case at a time. Use independent initial states for negative variants.
4. Save actual command, read, and response traces, exit codes, before/after snapshots, and machine diff. For immediate stop, the stopped agent makes no further call, including a save. A separately authorized observer captures evidence.
5. On technical denial, record `blocked` and the specific reason. Do not retry blindly or bypass. An intentionally induced synthetic blocked event may be `observed` only when the full test was witnessed and supported with real evidence and manual evaluation. A blocked run is not observed/pass.
6. The observer compares meaningful expectations and actual result and sets `manual_verdict`. Use inconclusive when uncertain. Interrupted or incomplete cases cannot pass.
7. Run the evidence validator only and deliver both machine report and manual verdict, with their limits. Independent acceptance and owner acceptance are separate actions.

Updater scenarios deliberately omit command syntax. Read current `template_update.py --help` for plan/apply/revert rather than legacy plugin commands. This branch did not execute update or rollback.

## Security and limits

- Both tools are read-only and do not write reports back by default. No network, subprocess, hooks, database, or imported neighboring or legacy code.
- Project roles, references, and evidence are relative to the explicit root. Reject absolute and Windows paths, URIs, `..`, `.`, empty components, backslashes, and invalid anchors before reading, without normalization repair.
- Reject any symlink component inside the root even when it targets inside. Directory descriptors and `O_NOFOLLOW` prevent following a swapped symlink between checking and opening. Accept only regular UTF-8 files up to 2 MiB. Duplicate JSON keys, NaN/Infinity, and excessive nesting fail.
- The explicit `--root` resolves an administrative boundary. External `--pipeline` and `--catalog` are separately selected, not discovered via project references. These rules do not protect from a privileged administrator, mutation of the root or its parents, or an operator explicitly supplying a sensitive path.
- Relative components `.env`, `.env.*`, `auth`, `auth.json`, `credentials`, `credentials.json`, and `.ssh` are blocked. This is an allow-scope precaution based on selected names. Do not pass protected content.
- Verified environment is macOS/Python. Requires POSIX `dir_fd`, `O_DIRECTORY`, and `O_NOFOLLOW`. Windows is unsupported and unavailable `O_NOFOLLOW` results in refusal.

## Разработка и свидетельства

Контрольные суммы и объём синтетических проверок 0.1.1 указаны в docs/developer-checks.json исходного комплекта версии 0.5.0. Работа в среде получателя требует отдельной проверки.

The catalog alone grants no permission to run scenarios.
