# Formats (contracts/formats.md)

This set applies to a structured run. For a limited quick comparison, use the compact record from SKILL.md in existing project materials; do not create this set merely to comply with form. If a run is already underway or explicitly requested, preserve its formats and IDs.

## Registries — JSONL
One record = one line, UTF-8, no embedded line breaks (escape \n in values). Filenames: sources.jsonl, candidates.jsonl, evidence.jsonl, claims.jsonl, hypotheses.jsonl, extractions.jsonl, conclusions.jsonl, recommendations.jsonl, search_actions.jsonl, issues.jsonl, events.jsonl.

## Current state — state.json
Snapshot after every accepted step: task specification (task_ver), approvals, method_plan, open/closed branches, accepted records (counts by type), context summaries (links to summaries/), errors, next_safe_step. Full field schema: contracts/entities.md (run).

## Event log — events.jsonl
Event: {"ts": "ISO-8601", "type": "stage_change|record_added|external_action|approval|error|recovery", "detail": "...", "refs": ["ev-14"]}. Record external actions (searches, downloads) as external_action and check them before repeating.

## Retrieved materials — corpus/
One file per source: <source_id>.<ext> + metadata in the filename or alongside it (<source_id>.meta.json: url, accessed, version, sha256). Material version = content sha256. Changed version → new cache key.

## A database is optional
File queries suffice for up to thousands of records (grep/jq/validation script). Use SQLite only when file queries are genuinely insufficient (hundreds of thousands of records, complex joins); introducing SQLite changes the data setup and must be recorded in issues with justification.

## Cache and extraction (7.4)
Cache key = source_id + material version (sha256) + question coverage. Do not extract the same version for the same questions again; use the extraction record and corpus. Valid reasons to access again: a new question, changed material (new version), discovered incompleteness, contradiction. Freshness policy by claim type: price/version — strict (recheck on every encounter); historical fact — lenient (initial recording date suffices).

## Index and loading (7.5)
runs/<id>/index.md is a deterministic index: IDs → topics → entities → fragments (locators). Build it from registries; update at steps 9 and 12. Load ONLY these into active context: task specification, method_plan, branch summaries, critical gaps, specific evidence for the current question. Never load the entire corpus into context.

## Compression with loss control (7.6)
Store hierarchical branch summaries in summaries/<branch_id>.md with required fields: «исключения / противоречия / неизвестное». Preserve verbatim: important quotes, numbers with units and denominators, negations, dates, versions, access conditions, exclusion reasons. Do not lose rare or contradictory cases during compression. The synthesis evidence package includes counterevidence and grounds for exclusions. Check a key conclusion against evidence, not a chain of summaries.

## Recovery (7.3)
A damaged final registry line does not destroy the registry: move the line to quarantine/ (preserve for investigation), then restore the registry to the last confirmed point. Do not repeat external actions until events.jsonl has been checked to determine whether they were already performed. next_safe_step in state.json is the entry point after interruption.

## Time zone and dates
All dates use YYYY-MM-DD; set the time zone in the recipient's task specification and state it explicitly in events. Do not inherit the author's time zone. Use ISO-8601 with an offset in events.jsonl.

## Directory restoration rule
Create runs/<id>/ by copying runs/TEMPLATE/. Empty registries (empty .jsonl files) are allowed at startup.
