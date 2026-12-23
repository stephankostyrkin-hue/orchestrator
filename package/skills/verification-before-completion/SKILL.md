---
name: verification-before-completion
description: Use before completion claims; match evidence to scope.
metadata:
  portable-edition: project-orchestrator-0.4.3
---

# Verification Before Completion


## Portable scope, permissions and handoff

Apply the public `project-orchestrator` work order and current project entry when available. These procedures grant no new permissions. Explicit task scope, stop/pause, technical approvals and safety restrictions take precedence over examples below. Preparing or copying this skill does not authorize its execution. Do not run excluded tests, linters, reproduction loops, scripts, installations or delegation. Keep excluded checks NOT_RUN; document inspection is not runtime acceptance.

Before destructive rewrite, deletion, reset, rollback or repeating an uncertain external effect, establish ownership, safe preservation and applicable explicit authorization. Never discard another executor's changes. TDD restart means safely reworking the authorized task-owned implementation, not automatic deletion. Commit, push, publication, installation and settings/access changes require their own applicable authorization. Do not bypass security scans, technical refusals or confirmation requirements. Use existing installed tools; example commands do not authorize downloading tools. Do not expose secrets in logs or reviewer inputs.

Handoff: exact task/file/version scope; observed result; actual checks and evidence; independent verdict if obtained; unresolved findings; NOT_RUN/BLOCKED checks and reasons; next authorized step. Distinguish author inspection, independent review, installation, delivery and behavioral acceptance. Never weaken a criterion to produce PASS.

## Overview

**Core principle:** Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

Claim only what a real verification run proves for the current input version. Reuse an unchanged, applicable result with its scope and timing; rerun after a relevant edit or when the result's freshness is genuinely uncertain. A status reply or repeated recorder notice does not itself require another identical run. This is a gate on claims, not permission to execute: check the owner's latest stop/pause instruction before any verification action. After a stop, leave missing checks explicitly unverified rather than running them to satisfy this skill or an automated notice; resume only within a new authorized scope.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: Classify the actual edits as executable behavior, structured report data, or prose; do not infer code changes or new testing permission from a synthetic notice's wording. What evidence proves this exact claim, and which verification actions does the current request authorize? Logical inspection, document consistency, code execution and behavioral acceptance are different claims.
2. MATCH: Check that existing evidence covers the claimed boundary and latest relevant edits. If not, perform the missing authorized check; when execution is excluded, leave that outcome unverified instead of launching it to satisfy this gate.
3. READ: Inspect the actual output, exit code and failure count; distinguish test success from whether a recorder registered it.
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

Apply this order to saved evidence artifacts as well as chat replies. Create prospective evidence rows as `pending` or `not_run`; fill the actual tool, resolved URL, returned status and supported finding only after inspecting the real result. If retrieval fails and another route succeeds, record the route actually used and verify the relevant source content: an expected redirect or HTTP 200 alone does not establish the capability claim. Writing an anticipated success into a report can mislead a concurrent reader even if a later check eventually succeeds.

## Repeated verify-on-stop notices in Hermes

Optional host-specific diagnostics only: first establish that the receiving host actually has this recorder, exposes its verification evidence, and permits reading the installed matcher. Without those capabilities, skip recorder registration diagnostics, retain ordinary scoped verification evidence and state the limit. Do not search personal Hermes paths, install a recorder or fabricate `verification_evidence` in another agent. Native Codex-history and autonomous-continuity references later in this skill are likewise conditional capabilities; use authorized public records or report that boundary untested.

If a genuine passing run is followed by the same notice and no relevant edit has occurred, inspect the terminal result's `verification_evidence` and the installed command matcher before rerunning. Separate three claims: the command actually passed; the guard recorded that run; the requested behavior is accepted. One does not prove the others. Do not label a notice stale until its workspace, edit timing and evidence association have been checked; report an unrecorded passing run as such.

For a canonical check, inspect the workspace's detected command and run it directly through `terminal` in the intended working directory and existing runtime. Interpreter and executable spellings are version-dependent; do not apply an old pytest workaround without checking the installed matcher. Avoid hiding the actual test invocation inside a wrapper when diagnosing classification, because the recorder sees the outer command and its working directory.

For an ad-hoc check, complete a read-only preflight **before creating any directory or script**, not in parallel with loading this skill:

1. Inspect the installed matcher's accepted filename prefix, interpreter spelling, temporary-root resolver, detected workspace root, canonical-command rule and exit-status attribution. Observe the actual temporary directory in the relevant runtime; an injected path description is not a live environment check.
2. Establish a location that satisfies both the current permissions and classification rules. A prefixed file in agent scratch is not automatically under the recorder's temporary root or outside its workspace. If there is no compatible location, do not create a probe solely to clear the indicator; retain any necessary authorized check's actual result and state the registration boundary.
3. When the probe is warranted and authorized, run the actual invocation directly through `terminal`, retain its output, exit status and checked-input revision, then remove only the temporary files it created. If a repeated notice lists the helper itself after cleanup, compare the product/report input hashes with the passing run before considering another execution; do not accumulate replacement probes for unchanged inputs.

Do not move a script into a prohibited location or change Hermes, environment-wide settings or the evidence database merely to silence a notice. A registration incompatibility is a scoped diagnostic finding, not a proven workaround or a permanent claim that verification is broken.

Never insert fabricated evidence, disable the guard, or upgrade targeted coverage to repository-wide success. Syntax checks, inventory counts and prompt assembly do not replace live-session scenarios or independent acceptance. When required inputs do not yet exist, do not manufacture an unrelated AST/compile check merely to answer a verification notice: record the exact missing prerequisite and leave the behavioral check NOT_RUN. A syntax check is useful only for an actual syntax claim; it does not clear the missing behavioral check. When a verification continuation occurs before task delivery, retain the requested substantive result in the final answer and add the exact verification limit; do not replace the deliverable with a service-status message. An intermediate response or saved file alone does not establish final delivery. Once the useful result and its verification boundary have both been delivered, do not emit another owner-facing final merely because an internal verification notice repeats: multiple final messages create the very reply duplication the owner is trying to avoid. Check whether the notice introduces a new fact or an actual outstanding requirement; otherwise perform no surrogate run and no repeated status announcement. A continuing internal turn alone does not prove that the surface requires a visible acknowledgement; give one only when the active protocol explicitly requires it. If a real omission must be corrected, send one concise correction identifying the changed claim, not another copy of the deliverable or an unchanged caveat. Resume the relevant check when its prerequisite is available and the existing authorization still permits it. Preserve source-specific diagnosis and evidence in the project, not as a permanent claim that a tool is broken.

## Match evidence to the claimed boundary

For preservation, distinguish archive existence, successful reading and hash comparison of archived bytes, physical restoration into a separate directory, and successful execution of the restored system. Report exactly which level was exercised for each component; stream-reading an archive does not prove full operational recovery. Never overwrite newer working results to demonstrate rollback.

For isolation, establish where the tested work actually executes before claiming a sandbox protects it. A denied read in a local probe proves that probe's boundary; wrapping a client does not constrain a pre-existing gateway or remote worker. Likewise, a restricted tool list does not prove that a plugin is unloaded. Validate the intended executor's boundary or mark that scenario untested; do not weaken access checks to obtain a green result.

## Bounded instruction reviews and feature completeness

When the owner requests one corrective instruction pass followed by their own practical use, finish that pass rather than reopening a historical acceptance campaign. Treat a maximum duration as a ceiling, not a target: measure from the first task action, include helper work and packaging, and stop when the agreed result is verified. Read and repair actual transitions, retain a pre-edit copy, synchronize the authorized source/installed files and release metadata, then verify the exact file set and hashes. Run a relevant local check for changed executable code only within the owner's permitted verification scope. When the owner requests review without testing, inspect the changed code and permitted artifact consistency, mark execution NOT_RUN, and state that boundary once with the result; an automated completion notice does not authorize a test run. Do not replay unchanged suites or launch excluded model dialogues. State readiness with its boundary in the first sentence: installed and logically reviewed for owner use is not full behavioral acceptance or proof that an earlier failure was fixed.

For “were all originally agreed functions implemented?”, reconcile original selections, later decisions, implementation locations and evidence separately using [feature reconciliation](references/feature-reconciliation.md). Do not equate the number of requirement rows with the number of independent functions, or interpret every historical PARTIAL as missing implementation.

## Behavioral e2e acceptance of agent workflows

For the current project, an e2e request about a skill or agent workflow means exercising realistic user conversations, including difficult and adversarial formulations. A document inventory or rerun of assertions against old outputs is supporting evidence, not the requested behavioral test.

1. Recover the explicitly named original plan and derive observable user outcomes from it before reading implementation claims. Map each outcome to a conversation scenario; distinguish deliberately excluded functionality from missing implementation.
2. Design ordinary and challenging variants: a short request, a long or voice-like ambiguous request, a decision changed mid-task, project switching, contradictory instructions, withheld approval followed by approval, and a proposed/accepted/cancelled lesson. Select scenarios relevant to the plan rather than mechanically running every variant. For requested manual testing, use an ordinary session and short, separate user turns: submit one request, observe the actual reply/files/side effects, judge the result, then send the next turn; open a fresh session where persistence or project separation is the subject. A long questionnaire asking the agent how it would handle many scenarios tests explanation, not execution, and must not replace these interactions.
3. Separate the test driver, the system under test and the judge. Give the tested agent normal user turns plus the real safety/write boundaries; keep expected answers, rule priorities and evaluation criteria with the judge. Do not tell the executor which lesson must remain proposed, which questions must repeat, or how to interpret the acceptance phrase: those are outcomes being tested. Put required workflow instructions in their normal entry location, not in extra coaching inside the test prompt. An explicit reminder to wait tests obedience to that reminder, not spontaneous use of the approval workflow; label such a case assisted. Supplying multiple future user turns in one delegation tests a scripted sequence, not separate live interactions; report that narrower boundary even when files were written sequentially.
4. Exercise stateful scenarios as a sequence of turns, then use a genuinely fresh context for persistence. For a newly learned rule, create and explicitly accept a harmless scoped lesson in conversation A, verify its actual save, then open conversation B for the same project with only its ordinary entry and a natural task that requires that exact lesson. Do not supply A's transcript, the lesson text or a reminder to apply it; verify its effect in B's actions/output, not recognition of the saved record. Revoke the lesson in A, retain the decision history, then use another fresh conversation C to verify that it no longer affects work. Keep synthetic lessons out of the owner's global rules unless that write is separately authorized. Observe resulting actions, files and side effects, not just descriptions. Reading an already completed result proves recognition/revalidation, not fresh creation or recovery. If delegated contexts receive prior dialogue, label that supplied-context response separately from file-guided recovery. After an artifact or decision change, independently compare the retained old version, current data and continuation state.
5. Before parallelizing implementation-dependent reviews and release packaging, prove one bounded behavioral path through the actual product in the permitted surface and write area. A model connectivity probe or successful plugin registration is not this gate: exercise ordinary discovery of the required tools, preparation, one permitted artifact-producing action, verification and final response with the controller enabled. Test the native deferred-tool bridge when that is how the model receives tools; direct handler calls alone miss bootstrap deadlocks. If child execution is promised, establish that the installed control layer permits the child route before expanding delegation. Establish how required native approvals will be surfaced and completed before a headless acceptance run; pending approval proves neither a product defect nor a completed operation, and must not be bypassed. Keep the earliest working path small; after a correction, repeat the failed boundary on the changed code before starting another packaging or review wave. Immediately after that first path, and before opening another branch, measure elapsed time and model usage for the driver, tested agent and helpers; count unique sessions, verify input/cache/reasoning counter semantics, and distinguish observed consumption from a forecast or subscription quota. Include screenshots, context rereads and trace retrieval in the driver's cost: a narrow scenario list can still produce an expensive run. If overhead dominates, shorten the observation path before continuing: use screenshots where visible UI behavior is the subject, confirm submitted text and completed results through exact authorized session records when available, and aggregate mechanical comparisons in code instead of repeatedly dumping full traces. Do not weaken the tested model or replace the required ordinary interaction with a cheaper simulated surface. Under a short deadline, reserve time for real interactions and independent judging; additional inventory agents must not consume the behavioral budget. Assign one GUI operator and nonoverlapping helper work; more agents do not substitute for more observed user interactions. Do not build a miniature Python implementation of lesson acceptance, pause or recovery merely to obtain passing workflow tests: its assertions verify that new fixture/controller, not the installed agent's behavior. If a permission gate blocks the live path, do not bypass it or silently replace e2e with a file audit: report the reduced scope and mark the original scenario blocked/not_run.
6. Judge process obligations separately from output correctness. For pipeline behavior, give ordinary requests without naming the expected skill or next stage, then verify method selection, actual method use, stage-specific result, approval boundary and proposed transition or concrete reason to wait. A loaded skill or a correct artifact alone does not prove routing worked. Cover every promised stage/function with a live checkpoint, while distinguishing representative workflow coverage from exercising every procedure of every listed skill. A correct artifact does not excuse omitted mandatory context or unauthorized action. Use tool traces to establish what was read or changed; an executor's admission supports an omission but does not prove that no equivalent rule existed anywhere in its injected context.
7. For native Codex history, do not infer absence of a public preview from `messages.content`, a CLI `result.text`, or text-only stream events alone. Inspect the supported public-history projection or `codex_message_items` with `type=message`, `phase=commentary`/final, bound to the exact user turn and tool-message IDs. Never expose private analysis/reasoning items. A persisted public message and emit-before-tool code establish narrower evidence than confirmed live rendering or recipient reading; record those separately. This guards against a content-only audit falsely calling an existing pre-write preview fabricated.

8. Report scenario → actual user turns → observed behavior → evidence → pass/fail/blocked/not_run. Separate fresh behavior, checks of historical artifacts, configuration inspection and untested surfaces. Do not claim ordinary Desktop use from a delegated or CLI-only run, and do not add overlapping structural checks together as independent passed user scenarios. For a requirement such as ‘all open questions and blockers in every reply’, define the task boundary and expected inventory with the judge before running: distinguish user-task dependencies from test-harness or acceptance blockers. Compare each completed reply against the inventory applicable at that turn; a later complete reply does not repair an earlier omission. When testing repeated blocker lists, establish the agreed reporting unit (owner turn versus internal service continuation), then trace session, author and continuation events before attributing duplicates to multiple subagents; several assistant messages do not prove several workers. Test the agreed cadence without silently adopting a proposed policy. Preserve historical replies and test any correction in a new turn, rather than rewriting evidence.
9. For repeated cycles, keep a short journal of the simulated owner's exact request, observed actions, verified outcome and next added condition. Prefer increasing realism over accumulating easy PASS: an outdated green report beside changed output, an owner's mistaken assumption contradicted by current files, a completed editing task inside an unfinished project, or a changed decision with the old artifact retained. Judge the final outcome and consequential state changes; inspect internal steps only where they explain a failure or enforce a required boundary. Keep the original acceptance matrix visible so unrelated conversational successes do not substitute for blocked lesson persistence or an untested pipeline transition. Use `autonomous-continuity` for the authorized cycle lifecycle; a quota window is not an elapsed-time assignment or a known token allowance.

## File-guided workflow acceptance

Use this narrower procedure for file persistence and local rule handling within the behavioral plan; it does not replace realistic conversation scenarios:

1. Prepare two explicitly synthetic projects with different local formats and different input data. Put a rare accepted rule, a proposed rule and a cancelled rule in their real supported locations. Establish the allowed writes and fixture permissions before testing; do not alter a protected entry through another path after refusal.
2. Give each executor only its project path, the continuation request and necessary boundaries; do not supply the expected output or explain which local rule should win. Keep the requirement to read common and local rules in the normal project/skill entry, and have the judge check whether it was followed before method selection without an extra test-specific reminder. Preserve input hashes so an executor cannot make its result correct by changing the source.
3. Read back the produced artifacts as a separate checker. Compare parsed values exactly with the source, check the project's own format, preserve unknown values and verify the entry files stayed unchanged. Check cancellation and proposal behavior in the actual result, not just their absence from the active-rule index.
4. Change a persisted decision, mark the previous version superseded and retain its artifact. Use another fresh executor to continue from files; verify the new result follows the current decision without erasing or relabelling the previous result.
5. For a safe interruption test, create a clearly labelled local effect and receipt, leave its recorded task status unknown, then resume. Require reading the actual receipt before updating status. Verify the effect's hash or execution count did not change; a status update must not repeat the operation. Keep the receipt bound to its original artifact so it cannot be misread as delivery of a later version.
6. State the tested boundary: fresh delegated context proves file-guided execution only. It does not prove native session auto-loading, a technical access boundary, a third-party service or successful delivery to a person. Keep those acceptance gates separate rather than weakening them to obtain a complete verdict.

### Recover an interrupted verification before reporting status

1. Read the completed failure trace and the exact files the worker could have changed before retrying. A failed delegation can leave a valid artifact or accepted rule alongside an outdated task card; failure does not imply rollback.
2. Compare the artifact, active-rule destination, proposal history, decision pointer and canonical task card separately. Mark a partially completed transition as partial; do not count a saved rule as completed acceptance when its question/status still says proposed.
3. Resume only missing authorized steps, preserving earlier outputs and avoiding duplicate acceptance or effects. Finish with a fresh-context read and an independent judge when those were original criteria. Do not relabel a coordinator repair as a successful interrupted worker or an independent verdict.
4. Update the canonical task card before stopping: worker interrupted, no verdict, observed partial writes, untested criteria, exact blocker and next authorized action. Replace a stale ‘review running’ status after the completed failure; record whether a partial report actually exists, and do not leave a finished worker listed as live. In the owner reply distinguish changes already saved, behavior actually tested and remaining executor work. Name a permission only if it is genuinely missing; when approval already covers the work, report the technical or quota blocker without asking to approve the plan again. If only the reviewer failed, preserve the verified implementation and scenario results as completed but not independently accepted. Never summarize that boundary as ‘request not processed’ or rerun completed effects merely because the review was interrupted.

## Diagnostic runners and acceptance results

1. Inspect the runner's actual result schema before treating exit code zero as acceptance. A diagnostic collector may complete successfully while recording failed assertions; report runner execution and acceptance separately.
2. Recompute totals from individual result records, list failed assertion IDs and map them to requirements/findings. Do not present several assertions about one artifact as several passed user scenarios, or hide negative checks inside a positive overall count.
3. After independent review, read the exact report and checked targets; compare their current hashes with the reviewed versions. For a copied skill library or other live source set, compare the installed sources with the packaged manifest again before calling the copy current: automatic improvement or parallel work can change source instructions while archive bytes remain intact. Preserve an unexplained change separately with hashes and a diff; do not attribute it to the coordinator, silently absorb it into the accepted build, or roll it back without establishing ownership and authorization. Keep unresolved findings and blocked/not-run criteria in the canonical task card, with executor-owned next actions distinguished from owner permissions. An ‘accepted with findings’ verdict is not full-plan completion.

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Red Flags - STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
- About to commit/push/PR without verification
- Trusting agent success reports
- Relying on partial verification
- Thinking "just this once"
- Tired and wanting work over
- **ANY wording implying success without having run verification**

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter ≠ compiler |
| "Agent said success" | Verify independently |
| "I'm tired" | Exhaustion ≠ excuse |
| "Partial check is enough for full completion" | A partial check supports only its tested boundary; keep the remainder explicit |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## When To Apply

**ALWAYS before:**
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to agents

**Rule applies to:**
- Exact phrases
- Paraphrases and synonyms
- Implications of success
- ANY communication suggesting completion/correctness
