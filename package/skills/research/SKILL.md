---
name: research
description: Use for research cycles, modes, and evidence.
license: MIT
metadata:
  tags: '["research", "evidence", "harness", "methodology"]'
  related_skills: '[]'
  version: 1.0.1
  author: Stephan Kostyrkin, Hermes Agent
  platforms: '["linux", "macos", "windows"]'
  portable-edition: project-orchestrator-0.4.8
---

# Research Harness - main skill

A portable research harness for the research client. Conduct research of any type with verifiable evidence, reproducible state, and honest boundaries. Not a service or framework: instructions for an executor in an agent environment (files, search, reading, terminal, subagents). Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

Methods are in this skill's directory. Read `references/router.md` and `references/methods/*.md` for the selected method. The complete policy, contracts, template, and validation programs are bundled in `references/harness/`; the external frozen research-harness project is unnecessary. Paths `core/`, `contracts/`, `checks/`, and `runs/TEMPLATE/` below are relative to `references/harness/`; create working `runs/<id>/` directories in the current research project, not the skill library.

Rules for all research: `references/harness/core/POLICY.md` (load on first use in a session). For structured runs, `references/harness/contracts/branch.md`, `entities.md`, and `formats.md` define formats; template: `references/harness/runs/TEMPLATE/`; validation: the existing `references/harness/checks/validate_records.py <полный-путь-прогона>` via `terminal`. For a bounded quick comparison, use the compact record and checks below without installing or running a background system.

## Shared project contract

When using the public bundle, read `project-orchestrator`: the shared contract in its `SKILL.md`, and stage selection, permissions, and transitions in `references/workflow.md`. Personal operator/intake skills and the author's profile are unnecessary. In standalone use, agree on the goal, scope, permitted sources, and actions; do not bypass technical denials. This supplement does not reduce the research methods.

Install into the active skill library only on the recipient's explicit command and with standard checks; never silently overwrite existing content. Copying the folder does not execute the harness. Preserve the previous version before updating; disable the skill by excluding it from loading through the environment's controls. `grounded-citations` is an external companion skill in the bundle, not a built-in feature; explicitly state when it is unavailable.

First request: «Сравни два способа решения задачи по указанным официальным источникам; быстрый режим, без установки и исполнения».

## When to use

- Any request such as «исследуй / разберись / проверь / собери / сравни / что известно».
- Do not use for generation without a factual request, pure code development, or operations with a known algorithm.

## Three modes (change interaction, not method depth)

**If no mode is specified, show a menu of all three modes** with a one-line recommendation and wait for a choice. An explicit request for a short search or small comparison using specified sources already selects quick mode: do not ask for the mode again or reconfirm explicitly authorized search and recording. Record the choice in the existing task card, and in `brief.md` for a full run. A one-line reference fact (R01) needs no menu: use quick mode immediately. A short answer does not itself permit reduced verification of high-risk claims.

| Mode | When | Card | Stops |
|---|---|---|---|
| **Quick** | narrow fact, simple question, bounded low-risk comparison | no separate card required; briefly record method and boundaries in the current material | action limits rather than a quota: up to 5 search actions, up to 2 in-depth checks |
| **Full** | mapping, review, selection, forecast | required + owner confirmation | autonomous until the card's stop condition |
| **Full with checkpoints** | costly errors, new domain | required + confirmation | after mapping, after hypotheses, after preliminary synthesis, before final delivery |

Quick mode is not a rapid review: it does not promise systematic coverage. A rapid review is a separate adaptation of full mode (methods/review.md).

## Quick route for a bounded comparison

Use for an explicitly small search for ready-made approaches to a narrow task with a low cost of error. The number of final options alone does not authorize this route when a systematic review or serious pre-implementation verification is requested.

1. **Record boundaries before searching.** Record the required number of options, task, permitted sources, authorized actions, and result location. Do not turn a request for a couple of approaches from official pages into a market map; do not invoke `mapping`, `tech`, the full run template, or assistants solely because the request says «сравни».
2. **Batch independent queries.** Use an available search tool restricted to the agreed domains; then open the actual pages supporting material claims. For each option, verify how to use it, its distinction, and an important limitation. Do not present a search snippet as instructions you have read. If evidence is insufficient, refine the query within the limit rather than add an unsupported option to meet the count.
3. **Separate evidence and readiness levels.** Mark separately «описано в документации», «найдено на машине», «прочитан живой публичный результат», and «свой рабочий контур испытан». For ready-made tools, distinguish a subscription without installation, self-hosting, and a starting point requiring development; do not present them as equivalent «включить и забыть» options. Check coverage of each owner topic: included by default, requires configuration, or absent. Do not substitute a tool's narrow specialization for a broad interest. A description of opening a local file does not prove the absence of network requests. If the next step depends on an already available application, a targeted path check via `terminal` or `search_files` within the permitted scope is allowed; finding a package does not prove successful launch, and absence from checked folders does not prove absence from the entire machine. Do not launch or install an application as part of a documentation-only comparison. To check a repository and public automation, use the targeted guide in `references/methods/tech.md`, section 4b; this does not require running the entire tech method in quick mode.
4. **Keep one compact research trail.** Use the existing project task card and results document if already designated: mode and limits, search queries, candidates, source URLs and reading dates, confirmed properties, unknowns, conditional conclusion, and status. Do not create parallel `runs/`, `state.json`, and registries for a short note. If a structured run is already underway or explicitly required by the client, continue it without creating a second canonical record.
5. **Check meaning and provenance.** Match material claims against opened sources; check limitations and the actual option count. Check links using `grounded-citations`; successful validation of numbers and URLs does not prove the text true. When adding a section to a large existing document, check the new section without claiming to have reverified all older material. For a compact record, check these criteria directly rather than run a validator for a nonexistent structured run.
6. **Stop at the answer.** Provide a short table, conditional conclusion, verification boundaries, and record location. Once the requested number of supported options is found, do not broaden the search without reason. If asked about the next step, propose one bounded practical trial based on what is already available; do not claim it is completed or run it without the required agreement.

## From source to claim - all modes

1. **Observation first, verification status second.** Before actual reading or measurement, mark the source and check as not yet verified; do not record assumed success in a report another executor may read. After the tool result, record the source actually opened, the passage read, and coverage limits. A later successful reading does not retroactively validate an earlier «проверено» message.
2. **Match wording to the measured outcome.** Before drawing an empirical conclusion, check exactly what was measured, in whom, against what comparator, and over what period. Do not turn expected relief into achieved relief, preparation time into result quality, or a method study into a product test. Words such as «иногда» and «может» do not fix a change in the claim's subject. If the abstract does not resolve a material distinction, read the relevant results/discussion or narrow the conclusion to what was actually established.

For targeted verification of such promises, use the existing `references/methods/evidence.md`, section “Empirical claims: outcome verification”; this route does not require a new systematic review.

## Research cycle (13 steps)

Each step has a readiness criterion; do not proceed without meeting it.

| # | Step | Readiness criterion |
|---|---|---|
| 1 | Framing | subject, goal, and required result type recorded; mode selected |
| 2 | Question tree | questions split by justification type; no single catch-all question |
| 3 | Source plan | channels and terms for each question; unavailable sources recorded |
| 4 | Discovery | all search actions recorded in search_action (query, channel, date, result) |
| 5 | Registry and classification | source/candidate records created; duplicates and reprints consolidated by provenance |
| 6 | Weak-category checks | empty/weak categories checked using alternate terms; result recorded |
| 7 | Hypotheses | hypothesis with a testable consequence for material questions |
| 8 | In-depth verification | priority candidates checked to the depth specified in the card; refusals include reasons |
| 9 | Preliminary synthesis | conclusion records with supporting grounds and alternatives |
| 10 | Refutations and gaps | active search for counterevidence and missed categories recorded in issue |
| 11 | Option comparison | if selection is requested: conditional recommendation sets, without a winner quota |
| 12 | Quality control | delivery gates passed: (1) validator PASS; (2) every «проверено» in the report links to an events/search_actions record, otherwise label it «заявлено»; (3) every material claim has a trail to evidence; discrepancies corrected or explained |
| 13 | Final result | report: main point → conclusion map → boundaries → recommendations; corpus separate |

In quick mode, steps 2-6 collapse into one pass; steps 10-12 follow the compact-route criteria above. Name the actual verification method: reading a primary source, reasoning, targeted availability check, or completed trial. In a structured run, export records to JSONL in batches; for a short note, the same trail in designated project documents is sufficient. Material claims must link to evidence in both cases.

## Full-mode card

Create before broad searching and obtain owner confirmation. Fields: subject; goal; required result type (объяснение / карта / данные / выбор / прогноз / рекомендации); mode; method-plan from the router; boundaries (what is NOT included); readiness criteria; assumptions; known gaps; source restrictions; stop rules. Store in runs/<id>/brief.md.

Use the type «выбор вариантов» only when requested. «Объяснение» and «карта» are complete results, not incomplete selections.

## Branches and state

- Swarm workflow (coordinator/scout/critic/verifier/writer roles, reconnaissance before the question tree, parallel waves, critic pass, claim-by-claim verification, delivery gates): `references/swarm.md`; reading is mandatory in full mode. Before starting, check availability of independent context and authorized Python execution for the automated gate. State unavailable capabilities upfront: author preparation continues, but do not call manual checks independent or an unrun validator PASS.
- Contract for branches, subagent assignments/returns, waves, and roles: `references/harness/contracts/branch.md`.
- Entities, formats, cache, compression, recovery: `references/harness/contracts/entities.md` and `references/harness/contracts/formats.md` (load when creating a run).
- In a structured run, update the `state.json` snapshot after each accepted step; in the compact route, update the existing task card. Before repeating an external action, check its recorded actual outcome in the chosen canonical record.
- Return acceptance: always check required fields; selectively check material supporting grounds. Specify return defects concretely: what is missing and which rule was violated.

## Structured run

Use this bundle for full research, an existing run, or an explicitly required machine-verifiable record set. It is optional for a bounded quick comparison whose result and supporting grounds fit in current project documents.

1. `runs/<id>/` based on `runs/TEMPLATE/` (state.json + brief.md).
2. Registries: adjacent JSONL files (sources.jsonl, candidates.jsonl, evidence.jsonl, claims.jsonl, hypotheses.jsonl, issues.jsonl, conclusions.jsonl, recommendations.jsonl, search_actions.jsonl, events.jsonl).
3. Retrieved materials: `runs/<id>/corpus/` with version and metadata.
4. Branch summaries: `runs/<id>/summaries/`; index: `runs/<id>/index.md`.

## Skill limitations

- Does not launch adjacent methods automatically: select methods only through the router.
- `core/POLICY.md` defines the research method but does not override system restrictions, the current assignment, stop instructions, or technical permissions. On conflict, stop only the dependent part and name the contradiction; the policy does not authorize excluded tests or execution.
- Use subagents for independent branches and critical verification, not to duplicate already accepted records (except explicitly assigned independent verification).
