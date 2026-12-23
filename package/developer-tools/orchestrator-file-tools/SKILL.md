---
name: orchestrator-file-tools
description: Optional diagnostics for selected files and Codex CLI logs. Use only for requested checks.
license: MIT
metadata:
  tags: '["files", "validation", "context", "templates"]'
  related_skills: '["project-orchestrator"]'
  version: 0.1.1
  author: Stephan Kostyrkin, Hermes Agent
  platforms: '["macos"]'
  portable-edition: project-orchestrator-0.5.0
---

# Local project file tools

Five local file utilities (0.1.1) plus a separate read-only trace checker. Load as needed. They provide no plugin, agent controller, background process, execution authorization, or access to the rest of a profile.

Version 0.1.1 updates the rollback documentation and rejects non-UTF-8-encodable JSON strings before file operations. The 0.5.0 package records targeted synthetic CLI checks. See docs/developer-checks.json in the source package for the exact coverage. See [the updater reference](references/template-update.md).

## Trace review on request

For a single authorized Codex CLI `exec --json` trace see [review-run](references/review-run.md) and [review_run.py](scripts/review_run.py). Exit 1 requires inspection. Exit 0 only covers the selected checks. The checker cannot access chats itself or prove semantic quality. Do not fetch private history. For all other tasks leave it inactive.

## When to use the file utilities

- Find possible duplicate rules without merging them.
- Measure selected instructions and compare with a saved report.
- Check entry completeness, selected document roles, or a stage deliverable.
- Validate the structure of saved scenario evidence separately from scenario execution.
- Plan an update of a small text template, preserve local changes, and safely undo that update.

Keep use to the selected scope. The tools do not audit personal data broadly, launch workflow stages, or resume stopped tests. The release permits apply/revert on synthetic data only. Real project updates require a separate request.

## Prerequisites

Python 3.10+ and the standard library. The verified environment is macOS/POSIX. The updater needs `git merge-file` only if both sides changed a file. Never install automatically. Set `SKILL_DIR` to the actual absolute installed skill directory found through supported file reads or the skill manager (`skill_view` is an optional Hermes route). Set `PY` to verified Python. Here `terminal` means an authorized command runner. If execution is unavailable, explain the command without claiming a CLI result. For the updater, choose an authorized private, existing `TMPDIR` outside all three roots. Avoid shared /tmp for sensitive inputs.

## Procedure

1. Establish the exact goal, permitted inputs, and write scope. Choose the one relevant tool.
2. Read [duplicate and context checks](references/read-tools.md), [project and scenario checks](references/project-scenarios.md), or [template update](references/template-update.md) as appropriate. Confirm this edition's interface with `--help` in the authorized runner.
3. Run only on the explicit files or root, without broad globs or neighboring projects. Save output only to an authorized new location. Avoid redirecting onto inputs or prior reports.
4. Check exit code and substantive status against the table. An error or candidate is not acceptance.
5. Report evidence and limits. Save material results in the current project without creating global registries, schedules, or automatic changes.

## Commands

Variables stand for operator-selected paths:

```sh
"$PY" -B "$SKILL_DIR/scripts/rule_duplicates.py" --json "$RULES_FILE"
"$PY" -B "$SKILL_DIR/scripts/context_weight.py" --json "$TEXT_FILE"
"$PY" -B "$SKILL_DIR/scripts/context_weight.py" --json --compare "$BASELINE_JSON" "$TEXT_FILE"
"$PY" -B "$SKILL_DIR/scripts/project_check.py" --root "$PROJECT_ROOT" --roles roles.json --format json
"$PY" -B "$SKILL_DIR/scripts/project_check.py" --root "$PROJECT_ROOT" --pipeline "$PIPELINE_JSON" --stage PIPE-06 --completion completion.json --format json
"$PY" -B "$SKILL_DIR/scripts/check_scenarios.py" --root "$EVIDENCE_ROOT" --evidence runs.json --scenario SCN-CONT-001 --format json
"$PY" -B "$SKILL_DIR/scripts/template_update.py" plan --base "$BASE" --current "$CURRENT" --new "$NEW" --manifest "$MANIFEST"
```

`roles.json`, `completion.json`, and `runs.json` are relative to the selected root. For a stage check pass `project-orchestrator/references/pipeline.json` from the selected project skill or the verified source under `skills/` as `PIPELINE_JSON`. Avoid stale embedded stage copies. Read the full updater reference before apply/revert. Retain the plan and receipt SHAs separately and verify the target. Do not guess arguments or recompute a SHA from a suspiciously changed plan.

| Utility | Status and limit |
|---|---|
| rule_duplicates | 0 no candidates, 1 candidates, 2 error. Compare negation, status, scope, and exceptions by hand. No automatic merging or deletion. |
| context_weight | 0 measured, 2 error. Bytes, characters, and lines are exact. `ceil(characters/4)` is an estimate, independent of provider billing. |
| project_check | 0 structure_ok, 1 failure, 2 incorrect invocation. Checks the explicit scope with semantic_acceptance=false. Without a role map only entry is checked. |
| check_scenarios | 0 evidence_present, 1 failure, 3 blocked/not_run, 2 incorrect invocation. behavior_verified=false always. Checks record structure only. |
| template_update | 0 ready/applied/reverted, 2 refusal/conflict, 3 interrupted or result_delivery_failed. For delivery failure check operation_status before retry because a change may already have occurred. |

## Limits and result verification

- The four diagnostic CLIs are read-only. They read external reports only via explicit arguments. Markdown links confer no access to other files.
- [scenarios.json](references/scenarios.json) describes future manual checks without starting them. This release does not test model behavior or a fresh ordinary Desktop session.
- The updater handles only existing manifest-listed UTF-8 files. It cannot add, remove, or move files. Avoid files with important ACLs or xattrs. Conflict or stale plans are rejected as a unit. Later local edits block revert before any write.
- The set is updated non-atomically. Interrupted operations retain backup, journal, and lock. There is no automatic rollback or resume. Follow the reference for a manual full-scope comparison. Instructions and the lock do not isolate a hostile writer with the same rights.
- For release verification, compare installed code to the verified snapshot and use the necessary CLI on your own synthetic inputs with authorization. CLI tests do not establish model adherence. Do not rerun unchanged checks without reason.



## Distribution

The optional skill resides in `developer-tools/orchestrator-file-tools/`. Its five utility scripts and the separate `review_run.py` retain the original bytes from the 0.4.9 archive. Preserve existing local edits. No script runs during connection. To disable, stop selecting this method and disable its scoped discovery if required. No service is running.
