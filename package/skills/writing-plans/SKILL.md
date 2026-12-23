---
name: writing-plans
description: Use when a multi-step task has a specification.
metadata:
  portable-edition: project-orchestrator-0.4.8
---

# Writing Plans

## Overview

Write implementation plans for an engineer who has not seen this codebase or this spec. Assume they write idiomatic code in the project's language once they know the exact interface and the exact test, and that they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what you decided: which files, which names and signatures, which values from the spec, which tests prove each task. Document those. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD. Frequent commits only when separately authorized.

**Announce at start:** "I'm using the writing-plans skill to create the implementation plan."

**Context:** If working in an isolated worktree, create it only at authorized execution time using an available supported workflow; `superpowers:using-git-worktrees` is an optional external method, not bundled here.

**Save plans to:** `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`
- (User preferences for plan location override this default)

## Scope Check

Check whether the requested result is software implementation, an operating model, or a migration plan before choosing a template. Separate genuinely independent results, not every technical responsibility into a new project. For an existing autonomous mandate, keep one owner-facing assignment with internal, independently testable steps. Ask only about unresolved meaning, risk or permission; technical stage numbers are not approval gates.

## Simplification and migration plans

1. Recover the owner's mandatory everyday scenarios and the actual growth dimension before choosing a replacement. Prefer maximum result quality with minimum creation, adoption and maintenance complexity; a suggested folder structure is a hypothesis to test, not a requirement to obey blindly.
2. Inventory existing behaviour without conflating source code, connected handlers, enabled configuration, saved tests and newly verified operation. Record direct callers and real consumers; library code or a named stage alone is not an executed workflow.
3. Deliver a target operating model as well as an audit: one understandable entry, responsibilities, one authoritative location per kind of state, information flow, failure behaviour and ordinary management. Do not make the owner choose technical decomposition on your behalf.
4. Order the move: preserve data and a usable return point → isolated pilot → remove conflicting old instructions/executors → verify real scenarios → expand to a second use case → final physical cleanup. Before switching daily execution, prepare the actual acceptance fixtures and confirm that the required protected instruction-file writes, fresh-session invocation and independent review are permitted; otherwise the migration can be left switched but unaccepted. Request protected writes through the direct tool so its approval is visible, not buried inside a long batch. A timed-out permission is not approval: stop that action without retrying it through another path, and preserve the exact completed/blocked boundary. Distinguish navigation cleanup from moving dependent files; analysis does not authorize implementation.
5. Bind projects to explicit common-instruction revisions. Test a new revision through the pilot's reference while other projects retain the accepted revision; a shared mutable 'latest' pointer would update everyone before the pilot succeeds.
6. Put a complete index of confirmed active rules and their applicability conditions before skill selection; preserve each rule's full text, scope, source and status. Never interpret a short entry point as permission to select an arbitrary minimum or weaken heterogeneous owner rules. Read all unconditional rules and the full applicable conditional rules; when applicability is uncertain, read the full rule rather than discard it. Keep detailed methods in on-demand skills. Test a rare relevant accepted rule in a new project and exclude revoked, proposed and unrelated rules.
7. Map every retained source requirement to its own concrete consequence, exact instruction or implementation locator, observable scenario, evidence reference and honest verification status. Preserve the original requirement text and distinguish file coverage, native configuration checks, behavioral acceptance, instruction-only support, agreed exclusion and blocked/not-run work. Matching identifier counts, a generic 'preserved' explanation or the same evidence placeholder on every row is not semantic coverage. Never label an empty fixture as a pilot or infer whole-requirement acceptance from one narrow scenario. State losses such as manual return after quota, no alert after worker death or no continuous background review explicitly as proposed trade-offs, not accomplished equivalence or already approved reductions.
8. Include interruption between an external action and status recording, checking the actual effect before retry, restoration without erasing newer results, scoped stop, permission revocation and old-rule reappearance. Group tests by behaviour rather than creating a separate test bureaucracy for every requirement.

For the owner-facing version, lead with a short decision and the first useful outcome; put full stage/skill inventories and evidence in expandable detail. Explain the operating arrangement before its internal taxonomy: executor, project files, rules, skills, and any separately scheduled work. A skill is a procedure, a plugin is executable integration, and a schedule starts work at a specified time; naming a weekly-review skill does not enable recurring reviews. Show one ordinary request end to end so the owner can see who reads, acts, checks and saves. Do not describe instruction-driven behaviour as guaranteed software enforcement.

When explaining rules, distinguish scope from applicability: shared rules belong to all projects; local rules belong to one project; either can apply only during a particular action. Do not turn these two dimensions into several mysterious subsystems or describe project additions as permission to override shared prohibitions. State when rules are loaded and refreshed: entry, relevant changes, project switch or loss of working context, not redundant full rereading after every message. Preserve all active obligations; keep detailed methods on demand.

State the approval boundary explicitly. Distinguish choosing a stage/skill from approving its substantive work plan. Present outcome, actions, verification and exclusions before work that still needs approval. When resuming a handed-off plan, read the final substantive reply and its linked execution brief, then apply the owner's latest explicit approval to that exact scope. If the owner explicitly approves the whole plan and directs execution without further stage approvals, treat that as superseding earlier per-stage approval instructions in the handoff; do not ask them to approve the first stage or choose the execution method again. An already approved multi-stage plan covers its ordinary internal transitions; ask again only for a meaningful scope change, a separately reserved action such as deletion of an exact list, or a required tool/access permission. Keep substantive plan approval separate from runtime permission: one does not substitute for the other. When asked whether the previous plan required approval, report what it actually said before proposing a different rule. A clarification question or general readiness alone is not approval of a concrete work plan.

For a one-session migration, follow this order:
1. Preserve every retained stage's methods, inputs, outputs, completion checks, permissions, waiting conditions and return paths, not only stage names. Enumerate unique skills programmatically and inspect supporting files, external method packages and old-plugin calls; an existing SKILL.md is not a self-contained working method.
2. Reuse the owner's original project structure when requested instead of substituting a smaller template. Move necessary unfinished material during the same migration, and test independence from files slated for deletion. Reconstruct task state from its authoritative journal when the task table is only a cache. Preserve task IDs together with status, source-event locators, historical waiting reasons and available result evidence; leave an unknown next step unknown rather than inventing it. Partitioned exports must account for unregistered and project-less records in an explicit history location. Compare complete source/export ID sets and uniqueness, not just counts or the registered-project subset.
3. Separate removal from daily execution, retention for future development, and physical deletion. If the owner wants a cleaned dormant project, retain the exact installed version, useful unique candidate changes, necessary data/tests/dependencies, the current plan and meaningful decision history. Classify caches and redundant snapshots by recoverability and use, not age or filename; an index or environment is not disposable until restoration is proven. Check external jobs separately because disabling a plugin does not stop unrelated processes.
4. Treat 'do not connect this component yet' as exclusion from implementation, not permission for a bounded repair attempt. Preserve useful code, configuration, data, evidence and the known next step without enabling it. A scheduler is not an indexer: inspect whether a reusable memory loader depends on the database being retired. Distinguish immediate source-file saving, backup and optional semantic indexing.
5. Apply changed decisions throughout the document, summary tables, estimates and generated artifact; remove superseded conditional activation paths. Limit old review claims to the version actually reviewed. A one-session estimate is conditional on the observed migration volume and mandatory tests, never permission to skip them.

## File Structure

Before defining tasks, map out which files will be created or modified and what each one is responsible for. This is where decomposition decisions get locked in.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- You reason best about code you can hold in context at once, and your edits are more reliable when files are focused. Prefer smaller, focused files over large ones that do too much.
- Files that change together should live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If the codebase uses large files, don't unilaterally restructure - but if a file you're modifying has grown unwieldy, including a split in the plan is reasonable.

This structure informs the task decomposition. Each task should produce self-contained changes that make sense independently.

## Task Right-Sizing

A task is the smallest unit that carries its own test cycle and is worth a
fresh reviewer's gate. When drawing task boundaries: fold setup,
configuration, scaffolding, and documentation steps into the task whose
deliverable needs them; split only where a reviewer could meaningfully
reject one task while approving its neighbor. Each task ends with an
independently testable deliverable.

## Step Granularity

**Each step is one action with a checkable result:**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step
- "Commit" - step

## Plan Document Header

**Software implementation plans use this header. An owner-facing operating-model or migration analysis uses the structure above instead; do not force coding-agent commands or implementation approval into an analysis-only deliverable:**

```markdown
# [Feature Name] Implementation Plan

> **For agentic workers:** Execution method: use an available, authorized task-by-task workflow. Optional external methods are superpowers:subagent-driven-development or superpowers:executing-plans; neither is bundled or assumed installed. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

**Spec:** [path to the spec/design doc this plan implements — the plan
argues from the spec, so the spec travels with it; executors read both]

## Global Constraints

[The spec's project-wide requirements — version floors, dependency limits,
naming and copy rules, platform requirements — one line each, with exact
values copied verbatim from the spec. Every task's requirements implicitly
include this section.]

## Review Focus

[The five input classes or failure modes the spec implies but no task's
tests exercise that are most likely to bite a person using this software
— one line each, naming the input or condition and the behavior a
reasonable person would expect, most likely first. The spec is a vision
document: it says what the software must do, not everything it will
meet, and its silence on an input is not permission for that input to
break the program. Write the list here, once, with the spec in front of
you. Then, for each line, add the test that pins it to the task that
owns the code, in that task's own step style.]

---
```

## Task Structure

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

- [ ] **Step 3: Implement `function(input: InputType) -> ResultType` in `exact/path/to/file.py`**

One line on the approach when the signature and the test leave a choice
(which library call, which data structure); a code block only for an
algorithm they do not determine.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
````

## What a Step Contains

A step is done when the implementer can write exactly one reasonable thing
from it. That is the whole requirement: unambiguous, not complete. Each kind
of step carries what makes it unambiguous and nothing more:

- **A test step:** the test's name and its assertions, as code, with the
  spec's exact values in them.
- **A code step:** the exact signature (name, parameters, return type), the
  file it lives in, and the specific values the spec pins. The implementer
  writes the body. A body appears only for an algorithm the signature and
  tests do not determine, or for exact copy the spec fixes.
- **A verification step:** the command to run and the output that means it
  passed.
- **A reference to another task:** that task's Interfaces block says what
  to use; the plan does not repeat that task's code.

A plan is the set of decisions the implementer cannot make alone. A plan
longer than the code it describes has written the code instead. Lines that
decide nothing ("TBD", "handle edge cases", "add appropriate validation",
"write tests for the above", a type or function no task defines) are the
opposite failure, and the self-review catches both.

## Self-Review

After writing the complete plan, look at the spec with fresh eyes and check the plan against it. This is a checklist you run yourself — not a subagent dispatch.

**1. Spec coverage:** Skim each section/requirement in the spec. Can you point to a task that implements it? List any gaps.

**2. Step scan:** Every step must let the implementer write exactly one reasonable thing, and no step may carry more than that: a line that decides nothing is a gap, a function body the signature and tests already determine is a transcript. Fix both.

**3. Type consistency:** Do the types, method signatures, and property names you used in later tasks match what you defined in earlier tasks? A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

**4. Review Focus:** For each input class or failure mode the spec implies, is there a task whose tests exercise it? The five uncovered ones most likely to bite a person go in the Review Focus section, and each line there gets its test added to the owning task. An empty section means you checked and found none, not that you skipped the check.

**5. Proportion:** Compare the plan's length to the spec's. A plan several times longer than the spec it implements is a transcript of the program, not a plan. If code blocks are most of the document, replace bodies with signatures, test names and assertions, and check that each step is still unambiguous.

If you find issues, fix them inline. No need to re-review — just fix and move on. If you find a spec requirement with no task, add the task.

## Multi-document package finalization

- Before assigning document writers or renderers, inspect the existing source schema and designate one editable authority per content type. Keep requirement wording, IDs, sources, statuses and cancellations in the existing registry; keep architectural explanation separately only when it is complementary, not another requirement catalog. Generate the unified Markdown/HTML reading views deterministically from those authorities and label them as generated. Join separately stored formulations by exact ID, preserve unnumbered records without inventing owner-approved IDs, and validate embedded data against its authorities; independently rewritten views otherwise drift while their counts still match.
- Keep milestone IDs and meanings consistent across the plan, engineering guide, acceptance criteria and handoff; validate duplicated milestone tables mechanically after renumbering.
- Bind verification evidence to hashes of its exact input files. Reject empty or shortened requirement registries explicitly; test the validator with deliberately broken fixtures.
- Freeze review inputs before independent review. After an interrupted reviewer, inspect the promised report before assuming it produced nothing; preserve actual findings and their input version, keep execution interruption separate from any explicit report verdict, and do not infer PASS or reuse an older approval.
- Separate finalizing the specification from implementing the product. A green specification validator never proves plugin integration, product tests or deployment. Before handing off or stopping on a blocker, update the one canonical task status and its continuation pointer to the actual completed boundary; keep criteria, observed results and untested behavior distinct. Name the executor responsible for remaining work and the exact owner decision, if any, rather than silently transferring implementation to the owner.

## Supplement an existing execution package

- When the owner requests additions, preserve the requirement and milestone registries; add a linked execution baseline rather than rewriting the plan or reopening completed research.
- Select a recommended component set per stage, separating recommendation, permission to install/run, and demonstrated integration. Record conditions for a justified substitution; do not invent pinned versions for untested dependencies.
- Provide one canonical start document, first-entry reading order, resume order, and a context receipt with missing sources. Absolute paths work only where those files are accessible; do not call a package portable before checking its external dependencies and copy permissions.
- Distinguish verbatim owner requirements from earlier AI-written syntheses. Review new owner rule files by their own IDs and make conflicts with established permissions explicit rather than silently adopting numerical heuristics.

## A single continuous autonomous mandate

- If the owner explicitly requires one continuous assignment without blocks or step approvals, that requirement overrides the bite-sized task/header/checklist templates. Write one detailed prose mandate, keep one root assignment, and describe internal coordination and independent tests without creating owner acceptance gates.
- Preserve the full agreed scope while changing its presentation. Keep exact source IDs and earlier behavior checks in an evidence index explicitly marked as non-executable; validate coverage, detect missing or altered records with broken fixtures, and remove stale stage references from START, overview and verification metadata.
- For an existing product reviewed only through reports, prescribe discovery and minimal supplementation rather than invented filenames, APIs or schemas. Distinguish a reported omission from a demonstrated missing feature; require real evidence for an equivalent replacement and defer only a protected or non-equivalent dependent action.
- Execute document validators with the actual target interpreter, not only the writer's syntax check. Pretty-print large Unicode fixture literals instead of emitting enormous source lines, and retain genuine command output; a successful write or compilation of an in-memory string does not prove the CLI script ran.

## Execution Handoff

### When execution belongs to a new session

1. Treat the requested deliverable as a complete, copyable executor prompt, not another promise to prepare one. In the planning session, perform only permitted discovery, calculations and document preparation; do not start behavioral tests, implementation helpers, working-skill fixes or release assembly merely to make the plan more concrete.
2. Deliver two distinct layers when requested: a point-by-point owner explanation within the stated sentence limit, and a separately labelled executor prompt containing technical detail. Do not use the prompt as a substitute for the explanation or paste its machinery into every owner-facing answer. Explain scenarios as ordinary request -> observed reply/action -> changed condition -> expected outcome. Show only the remaining execution stages: when work starts at tests, do not re-list completed discovery, strategy or architecture as future work. Put technical matrices and evidence requirements in the executor layer.
3. Deliver the prompt in the current reply even when reversible execution options remain open. Include a clearly labelled recommended configuration for scope, models, budget and repair policy; do not turn acceptance of those recommendations into a prerequisite for writing the document. Ask first only when an unknown prevents a coherent or safe draft. A proposed default is not approval to execute it.
4. Make the cold handoff self-contained: actual entry paths, current sources, authorized writes, exclusions, conversational scenarios, role/model verification, complete resource-accounting units, repair/retest limits, outputs and acceptance. Maintain one canonical launch prompt and mark earlier plans as supporting requirements or history so they cannot restore superseded limits. Apply each changed decision throughout the executable body, not only in a new header: author and reviewer models, prompt filenames and mode counts, tests, permissions, unresolved questions and child contracts must agree. Preserve meaningful history explicitly outside active instructions; contradictory old paragraphs beneath a fresh preface still misdirect a new executor.
5. Separate completion of preparation from permission to execute: deliver the finished artifact first, identify any remaining approval as the single review of that artifact, and leave execution to the requested new session. Before calling the package final or ready to hand off, check that every mandatory input exists and contains the promised result, especially a newly commissioned prompt or independent verdict. A path to an intended output is not that output; an instruction telling the executor to stop if it is missing does not complete the package. If an obligatory upstream result is absent, mark the launch document itself and the delivery as partial, name the missing input and its responsible executor, and keep completed permissions distinct from unresolved ones. Do not repeatedly answer a request for the prompt with its unresolved settings or ask the owner to reconfirm that execution belongs elsewhere.
6. For a time-boxed planning request, reserve time for the actual copyable prompt, its content check and the owner answer before expanding the plan. Reuse existing requirements, architecture and acceptance cases by exact reference; write only changed decisions, role boundaries and launch instructions rather than reproducing the whole specification. If another model must supply or approve mandatory wording, launch that bounded work as soon as its necessary inputs and permissions are ready; defer optional registry synchronization, presentation and supplementary documents until the result exists. Follow the deadline procedure in agent-fanout-research rather than inventing another timing policy. Stop optional lookups and extra renderings before they consume the delivery reserve; a longer plan cannot compensate for a missing requested prompt or model review.
7. Before planned owner absence, collect execution blockers in one bounded permission packet: exact write/install areas, authoritative data source and cloud-processing scope, accounts/calendars/lists/recipients, permitted external operations, test-object cleanup, model routes/resource limit and stop policy. Distinguish permission to act from completed OAuth or OS/tool approval; arrange interactive authorization while the owner is available, never imply a blanket approval bypasses it. Missing optional parameters leave dependent actions as drafts while independent approved work continues.

After saving and self-reviewing a new or materially changed plan, present it for review if approval is still outstanding. First check whether the owner has already approved this exact plan and directed execution: if so, proceed using the agreed method, or the simplest sufficient method when none was reserved for their choice, without reopening approval or execution-mode selection. Use the questions below only for an unapproved plan. If an execution method is already supplied, preserve it rather than offering the same choice again. A later explicit approval of the whole plan supersedes an older handoff's per-stage approval procedure, but does not expand scope or bypass required tool permissions.

**When no execution method has already been supplied:**

**"Plan complete and saved to `docs/superpowers/plans/<filename>.md`. Please review the plan. Which execution approach would you prefer?**

- **Subagent-driven** - A fresh subagent implements each task and a fresh reviewer checks it before the next one starts, then a whole-branch review at the end. Most thorough; costs a fresh context per task and per review.
- **Native** - I implement every task myself in this session, the way this harness runs work, then one fresh reviewer on the most capable model checks the whole branch. Cheapest and fastest; no independent review until the end. Runs well with a mid-tier session model, since the plan carries the design.

**For this plan I recommend <one of the two>, because <one sentence from the plan: how much the tasks depend on each other's interfaces, how many there are, what a shipped mistake would cost>. Does the plan capture what you want, and which approach should we use?"**

**When an execution method has already been supplied:**

**"Plan complete and saved to `docs/superpowers/plans/<filename>.md`. Please review the plan. Does it capture what you want?"**

**If Subagent-driven chosen:**
- **Optional external method:** superpowers:subagent-driven-development, if available and authorized; otherwise use the agreed delegation tools with bounded task/reviewer contracts.

**If Native chosen:**
- **Optional external method:** superpowers:executing-plans, if available and authorized; otherwise execute the approved plan directly with the same task checks and permission boundaries.

## Portability, provenance and permissions

This copy preserves the installed, locally improved planning method, not just an upstream download. Upstream provenance recorded for this method is obra/superpowers, skills/writing-plans/SKILL.md; the upstream text differs from this local edition. The supplied local SKILL has no author or license declaration; none is invented or reassigned here. Confirm applicable upstream and local-adaptation distribution terms before public redistribution.

`superpowers:using-git-worktrees`, `superpowers:subagent-driven-development`, `superpowers:executing-plans`, and `agent-fanout-research` are external optional methods, not included files. If the deadline procedure skill is absent, retain its stated delivery reserve principle, stop optional expansion and finish the commissioned prompt within the agreed limit; disclose missing timing guidance rather than inventing a new budget. For general project coordination use the separately supplied public `project-orchestrator` when available. Discover the actual project root, interpreter, tool names and permitted scratch/output locations in the recipient environment. Default plan paths above are relative examples, overridden by the project's established canonical plan.

Code, pytest, git-add and commit blocks above are planning examples, not commands executed by loading this skill. Adapt commands to the real stack; execution, protected writes, tests, commits, installation and publication require the applicable mandate and technical permissions. Preserve all useful local corrections, including full rule applicability, source/evidence mapping, migration safety, interruption handling, review-bound revisions, cold handoff and exact approval boundaries.
