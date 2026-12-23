# Swarm Workflow: Roles and Subagents (references/swarm.md)

Load alongside SKILL.md in full mode. Mechanics source: analysis of open-source research agents dated 26.09.2026 (deepagents, STORM, gpt-researcher, deep-research-agent, Openclaw-Metis/deep-research, agent-verify). Ideas are adapted; code is not borrowed (policy item 9). Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## Roles

| Role | Responsibilities | Executor |
|---|---|---|
| Coordinator | task framing, question tree, method-plan, accepting returns, registries | main model |
| Scout | parallel searches across branches; return records and quotations only | delegate_task, wave of 2-4 in parallel |
| Critic (“devil's advocate”) | challenges accumulated conclusions; criticism becomes gaps (issues), not discarded material | delegate_task, isolated context |
| Verifier | claim-by-claim verification: 3 skeptical voices per material claim; 2/3 «опровергнуто» votes downgrade or invalidate the claim | delegate_task (3 in parallel) or sequential passes |
| Writer | synthesizes the report from the evidence package (including counterevidence) | main model |

First check actual delegation tools, context isolation, and permitted roles. `delegate_task` in the table is a Hermes example, not a required API name. One model may perform roles sequentially, but rereading its own work in the same context is not independent verification. Full mode requires an actual separate context for the critic and verifier: an available, permitted subagent or a separate session/reader with an exact contract. If unavailable, continue authorized collection and author review, mark independent gates incomplete, and offer a handoff to a reviewer; do not declare full mode accepted or install a new service.

## Reconnaissance Before the Question Tree (Plan-and-Solve)

Cycle step 2 starts with 1-2 quick reconnaissance searches about the object (no questions yet). Reconnaissance shapes the tree: build questions from the actual search results. Record reconnaissance searches in search_actions as ordinary searches.

## Parallel Waves

When permitted parallel execution is available, group independent branches into a bounded wave (usually 2-4 tasks); for sequential execution, retain the same contracts and explicitly state that execution was not parallel. Task/return contract: `references/harness/contracts/branch.md`, relative to the skill root. Show the wave in the task card; a previously approved wave requires no new pause.

## Critic Pass (Required in Full Mode)

After preliminary synthesis (step 9) and before refutations (step 10):
1. Give the critic conclusions + the evidence package WITH counterevidence.
2. Task: find (a) factual claims that are actually disputed; (b) undervalued perspectives; (c) logical leaps without evidence; (d) what a smart skeptic would challenge first.
3. Critic return → NEW issues → another search pass if needed (up to 2 cycles: criticism → gap → verification → criticism again).
4. Do NOT smooth over the contradiction map: name contradictions explicitly in the final report (STORM rule).

## Claim-by-Claim Verification (Claim Voting)

For claims with materiality «высокая»:
- 3 independent skeptical voices (subagents or sequential passes): «что опровергает это утверждение?»
- 2/3 «опровергнуто» → downgrade the claim to «опровергнуто/противоречиво» and record the votes.
- 1/3 → keep the status unchanged; record the vote in evidence (direction: опровергает).
Votes are documented searches for counterevidence, not opinions.

## Delivery Gates (Do Not Release the Report Without Them)

1. Registry validator: PASS (`references/harness/checks/validate_records.py`, relative to the skill root) for the exact structured run, only if execution is available and permitted. Otherwise, check the structure through available reading, label it a manual check, and mark the automated gate NOT_RUN; this is not a validator PASS. Do not run programs excluded by the current task.
2. Process claims: every «проверено» in the report links to an events.jsonl / search_actions.jsonl record; without a link, automatically label it «заявлено» (agent-verify principle: an agent's account of its actions also requires verification).
3. Claim→evidence trace: every material report claim has a working link to an evidence record (claim-level support).

Write gate results at the end of the report: «Шлюзы: 1 PASS; 2 - N/N заявлений с записями; 3 - M/M утверждений с доказательствами».

## Efficiency Without Quality Loss

- Write records in batches at step boundaries (not after every action); use a reduced schema in quick mode.
- Immediately offload intermediate findings to corpus/ and summaries/ rather than carrying them in context (deepagents pattern).
- Keep the plan visible at every step: before acting, the executor checks stage in state.json (analogous to write_todos in every prompt).
- After a repeated technical failure, reassess the route: an available, permitted browser or other reader is allowed only if it does not bypass an access denial. `browser_navigate` is the original example, not a guaranteed capability. If no adequate route exists, record the exact gap in issues and limit the dependent conclusion; do not pretend to have read the source.
