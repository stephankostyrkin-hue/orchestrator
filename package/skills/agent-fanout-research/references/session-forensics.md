# Scoped reconstruction of collaborative history

Use authorized native search or supplied exports first. A single fact needs only targeted search. Pin authorized conversations, date range, fields and outputs. Without history access use available exports and project files, and mark missing messages, counters and overall coverage unverified. Stay within access denials and document the earliest observed date as a property of the sample. Preserve timestamps with source units and zone and exports with version, provenance and coverage. Minimize personal contents. Do not reproduce secrets or system prompts.

## Optional read-only database adapter

Use only with separate authorization for the selected profile, exact sessions and date range. `~/.hermes/state.db` is a possible Hermes path; verify the real path and schema first. A read-only adapter can use `sqlite3.connect('file:' + str(db_path) + '?mode=ro', uri=True)`. `PRAGMA table_info(sessions)` and `PRAGMA table_info(messages)` are example schema checks. Verify `session_id`, `role`, `content` and `tool_call_id`. Parameterize IDs and period boundaries rather than interpolating SQL. Missing permission or fields limits claims. Never treat direct DB access, another tool or delegation as a workaround for a denied native request.

## Execution evidence

1. Begin with the specific `session_id` or export. Record needed model, provider, requested route and counters. A requested effort flag is not proof of actual execution. Avoid full `model_config` and keys.
2. Verify input/cache/output semantics. Sum unique sessions and avoid counting cumulative snapshots as separate. Record the cutoff and coordinator inclusion. Counters do not establish cost or remaining subscription capacity.
3. Locate full truncated `tool_result` by `session_id` and `tool_call_id` in permitted export/interface. Check tool and role. Do not reconstruct missing JSON or repeat an effect for evidence. A shortened preview does not show how much context the model saw.
4. Trace required inputs → successful read ranges → first domain action or write. Report locator, success, truncation, range and order, omitting personal bodies. Paths, listed IDs, first pages and script variables do not prove complete semantic reading.
5. Keep context delivery, execution, output check and independent verdict distinct. Missing trace stays unknown.

## Analyst packet and history workflow

- Keep primary excerpts in readable Markdown with exact IDs and link any normalized breaks to originals. Check verbatim quotes programmatically against `message_id`, role and `session_id`, then confirm semantic attribution. A user can quote an assistant or an abandoned proposal. Preserve exceptions, negative evidence and unknowns. Keep extracted, sampled and fully read distinct.
- For possible exposure verify what actually reached the model without reprinting values. Removing a local copy cannot revoke a transfer and requires authority.
- Make a registry of authorized sessions with ID, time, counts, source and read status. Empty titles and `role=user` do not establish origin; check metadata and wraps. Distinguish human messages, parent prompts, scheduled runs and system events, including OUT-OF-BAND wrappers.
- Extract the relevant user timeline with IDs and timestamps. Extract all human messages only for explicitly ordered broad reconstruction. Inspect assistant reactions selectively and expand significant actions, conditions and artifacts. Check gaps within authorized sources. Compare counts against the same filters and roles. Record exclusions separately from missing records.
- Store the access description, chronology, artifact links and synthesis in project files. Use durable IDs and full/partial/unavailable/copy statuses. A delivered report without user approval is «предъявлен». Earlier summaries are derived sources, so resolve conflicts from versioned primary evidence. Distinguish exact missing path from unavailable read access.

## Bulk session summaries

Require explicit scope. Separate full exports, compressed dialogue and user timeline with provenance. Partition long sessions into disjoint chunks with reading contracts. Send minimal permitted context to authorized helpers or work sequentially. Record goal, user messages and types, assistant actions and statuses, research, verified files, corrections, outcome, links and unknowns. Do not resolve cross-session contradictions during collection. Accept file-by-file, recover full results when possible and verify list, size, boundaries and substantive content. Preserve corrupted files for scoped correction. Keep private backups out of public distributions.

## Interrupted session and migration

Recover the latest authorized instruction, completed actions, current brief, status/handoff and exact artifacts. A 429 or interrupted stream may still leave a write. Locate attachments or tool outputs by explicit permitted pointers. Reconcile an unknown write before retry. Use suitable accepted plans, respect current permissions and concurrent changes, and continue the authorized remainder or name the concrete blocker. Code and behavioral checks require the applicable scope.

For requested migration distinguish human conversations, child tasks and automated runs by verified provenance. Check unique messages, replies, attachments, decisions and artifacts against an exact transfer map. A migration packet establishes preparation only. Deletion or sensitive backups require their own permission and safe storage/access conditions. A feature list cannot prove history is restorable.
