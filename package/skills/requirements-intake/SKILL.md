---
name: requirements-intake
description: Use at intake for a moderately complex request.
license: MIT
metadata:
  tags: '["требования", "intake", "чек-лист", "потери", "контроль"]'
  related_skills: '["lesson-marker"]'
  version: 1.2.0
  author: Hermes Agent
  portable-edition: project-orchestrator-0.4.8
---

# Requirements Intake

Capture the whole request before acting so that side requirements and constraints survive execution.

## When to use

- At intake for any moderately complex request with related actions, a comparison, a document, or material risk. A clear short question needs no separate questionnaire.
- When a message has three or more independent requirements, marked by bullets, «и ещё», «плюс», or paragraphs with different tasks.
- For voice input, an unstructured stream of requests, or «сделай всё вот это» followed by a list.
- On explicit triggers such as «разбери требования», «чек-лист», or «поймай всё».

## Procedure before execution

1. **Extract every requirement.** Include side requests («заодно», «кстати»), conditions («если X, то Y»), limits («не дольше», «без»), and questions. Track questions separately from requirements.
2. **Capture the result, requirements, boundaries, and completion checks.** Number independent items for reconciliation. Use a requirement / type / interpretation table for a long list and a short list for a small request. Numbers serve reconciliation without requiring a table in every reply. Before assigning dependent work, name the useful outcome and observable completion criterion. Split independent results. For a product task, identify the user or scenario and consequential edge cases. Keep intake proportional. Item types are action, question, clarification needed, decision needed, and constraint.
3. **Resolve ambiguity from available context.** Check active documents first. Accepted status and explicit supersession take priority over timestamps. Treat a chat link as a targeted source for a missing decision. Reuse known answers. For a reversible technical choice within scope, state a reasonable assumption and proceed. Ask when alternatives materially change the goal, scope, risk, cost, access, or external data transfer. Silence cannot replace required authorization. If a new branch appears mid-task, ask about that branch alone. Preserve conditions literally, including “A or B”; propose doing both separately if useful.
   For a bug, identify the observed symptom, conditions, and expected behavior. Treat the proposed fix as a hypothesis until the cause is supported. Use known permitted context and ask only about material gaps. Respect restrictions on reproductions or tests. When exact execution matters, name the confirmed project command and a suitable actual example file if they resolve ambiguity. Avoid inventing commands from examples or looking in neighboring projects for samples.
4. **Name meaningful scope exclusions** so the owner can see the boundary.
5. **Execute the clear request without micro-approvals.** Choose and explain a suitable method and useful next step. Ask before dependent work when an unknown changes the goal, material result, or risk. Define an observable result and stop condition for each part. Keep new ideas from silently widening scope, and keep a broad improvement mandate from being narrowed to an arbitrary issue list. A prior assistant plan cannot override a new request or turn a recommendation into an owner decision. Supply wider perspective alongside the requested outcome. Explain real access and safety limits specifically. Intake grants no new spending or protected actions and creates no need to ask about ordinary internal steps. In examples or draft messages, identify speaker and recipient so a refusal drafted for a third party reads as that party's intended message.
6. **Reconcile every accepted condition with the result.** Distinguish completed, pending, excluded, and unverified items. Save a large matrix in the project when appropriate. In the answer, show the material result and remainder. Account for each item.

## Limited authorization and renewed confirmation

1. **Distinguish grants before acting.** A narrow technical check, stage kickoff, access to personal material, and sending it to a cloud model each require their own applicable authorization. Resolve only the answered item after a partial answer.
2. **Check access without reading bodies.** When only an access check is authorized, inspect metadata such as machine and profile, file existence and permissions, relevant chat and folder names, and storage location. Avoid exposing records, excerpts, or profiles. Finding a folder does not confirm every record and attachment is readable. Keep questions in chat when writes remain prohibited.
3. **Request confirmation again on explicit owner request.** Distinguish an expired or missed confirmation from a denial. If the owner requests another confirmation and the action genuinely blocks work, ask once through a supported mechanism, naming the exact action, data read, change, and authorization boundary. Wait for consent before retrying or switching tools. Respect a denial without persuading or bypassing.
4. **Resume at the stopping point after consent.** Perform and verify only the confirmed action. Permission to ask again is separate from permission to perform. Reuse finished preparation and leave the next unauthorized stage pending.

## Repackage an existing product

Use for independent parts, extensions, configurable interfaces, or a text-only skill. Establish the chosen form and effort limit first. Compare architectures, interfaces, or storage only for real open decisions.

1. Use the named baseline as input and preserve its IDs and statuses. Map retained meaning, former implementation, requested change, and open choice. Prior authors' proposals remain proposals. Reading the baseline does not verify its entire history.
   Start with product mechanics and their relationships: human situation → approach → action → result → next scenario. Then compare technical layouts. If the owner flags missing approved mechanics, recover them from direct statements and later changes. An ID table or another agent's summary alone does not establish approval. Distinguish new connecting mechanics from recovered decisions and show optional extensions separately from the required core.
2. Before choosing components, separate methods, personal data, execution, and views. For independent operation, show what remains available without each component, model, or network. A missing agent application does not necessarily mean a model is unavailable. Identify the useful scenario and actual limit in each promised mode.
3. For open editable memory, compare shared files, a one-way view, and two-way edits. Assign a source of truth per data type. Address conflicts, rename, delete, and update. For views such as Obsidian, distinguish initial population, updates triggered by actions, and updates only on request. The need to see a daily plan grants no continuous rewrite of goals or reference points. A view copy is not inherently an editable original. For a future interface, retain stable IDs, versions, relations, and separation of data from conversation instructions. Verify that data can be read independently. A design for future use neither ships an interface nor establishes integration. Explain visible logic as methods, rules, sources, and action history without promising internal model reasoning.
4. Define observable behavior per mode: conversational purpose, answer depth, tone, allowed context, initiative, and useful result. Role names alone do not define these. Read a positive reference prompt fully and identify working techniques such as judgment, rhythm, imagery, flexible form, and helpful approach. When anonymizing, remove biography, assumed traits, and personal goals while preserving the adviser’s distinctive character. A chosen alchemist, sage, or mentor style can remain. Distinguish style from false claims of actual status, experience, or powers. Lead with the positive role and type of help, then concise rules about factual claims and action.
   Preserve distinct behavior, a positive human response, judgment, and practical help on request. Ask the current user about initiative, depth, tone, and result. Do not inherit the author's personal goals or chosen personas. The method makes no treatment claim and style creates no real expertise, status, or authority.
   Use lightweight guidance, without compulsory openings, praise, metaphors, questions, or homework. «Без списка» constrains form while usefulness remains. Honor «без советов» without disguising advice as homework. Compare shared and mode-specific prompts on the same clearly fictional input with identical facts, plus a contrasting direct request. Avoid inventing feelings or events or presenting an authored image as a quote. If examples are repeatedly rejected, clarify the intended result, initiative, and voice before revising. The next revision still needs acceptance where applicable.
   Separate behavior settings from presentation and the private panel from the public page. Do not impose the author's settings. For adaptation, agree what can change in memory, behavior, or instructions, protected commitments, grounds, notice, and reversal. Possible product functionality grants no permissions to the current executor. Accumulating rules does not retrain model weights.
   Propose history and review limits without implying the owner accepted your numbers. Load the agreement, selected mode, and relevant memory in ordinary use. Reserve the full examples for authorized tests. Review meaning in one sufficient pass plus targeted fixes, while retaining permission and external action checks. Distinguish a reference sample, reviewed text, observed model run, and accepted voice. Respect restrictions on tests.
5. If form is still open, compare choices and development order, including each result, dependencies, transition check, and reversibility. If the owner already chose and requests the final brief, provide one executable plan in that scope. A limited trial does not cancel the rest of the requirements. Optional integration stays optional.
   For visual redesign, use `Existing-product visual exploration` in `claude-design`. In a short plan, show the nearest results and owner decisions. Agent integration architecture, libraries, and a full audit are prerequisites only if they change the available directions. Simplify a plan by removing work and early dependencies. For briefs on selected items, specify their exact inputs, outputs, and limits. State a future output of the first brief as the second brief's dependency without silently executing it.
6. If many questions are requested, lead with the small set that changes the product, then give a prioritized questionnaire by topic. Reuse settled answers. Distinguish the owner's design questionnaire from mandatory end-user intake. Recommendations await explicit selection. Future acceptance criteria are not completed tests.

## Short product map after research

Use when the owner accepts the direction but cannot tell what they will get or control after extensive research.

1. **State the human result.** Give one sentence on the change in everyday use, then a short grouped table of action → result. Keep full coverage.
2. **Show relationships.** Give a simple request → help → action/result → memory → next request diagram and one short end-to-end example. A textual diagram can satisfy a simple request. Explain file structure after the user-facing result.
3. **Show control.** Identify autonomous actions, owner decisions, where to see changes, and how to undo them. Mark proposed controls as proposals unless accepted and technically present.
4. **Explain portability with the same action.** Compare an agent editing the original and reading it back with a chat receiving a copy and producing an edit the user still needs to apply. Distinguish memory transfer, tools, and synchronization. Skip brand details if the example resolves the issue.
5. **Give a short delivery sequence.** Name each result and observable check. Separate assembling text from authorizing and testing external actions. Keep the chosen simple form. Close with decisions the owner needs for the next step and identify current blockers, owners, and impact separately.

## Brief a text-only skill

1. **Set the medium and budget.** When the user requests instructions for an existing agent in one evening, design within that boundary. Exclude new cores, databases, APIs, plugins, interfaces, installers, and background services. Time constrains implementation complexity while the requested logical functions remain. Permission to use many subagents does not widen product scope.
2. **Check canonical definitions before delegation.** Use `read_file` for source IDs, mode names, and late corrections. Read large registries in chunks via `execute_code`. Pass original IDs and terms so one summary error does not propagate. Distinguish scenario purpose, model access, and technical medium.
3. **Preserve all meaning verifiably.** Link each source item's status and rationale to trigger → allowed inputs → agent action → presentation or write → refusal or continuation → evidence. Check flows across functions. Preserve later cancellations and deferrals. Leave unknowns as unknowns and reuse approved scope.
4. **Assemble instructions.** Use a meaningful `SKILL.md` for the overall procedure plus thematic `references/` or `templates/`. Avoid one file per function and link-only methods. Keep work data separate in existing authorized project files. Show what can be merged without losing behavior and what should stay out of always-loaded context.
5. **State real text-only limits.** Scheduling, external writes, voice, and integrations require existing, verified, permitted tools. Give a concrete limitation and useful manual route when they are absent. Text instructions cannot guarantee transactions, precise timing, automatic wakeups, or flawless model adherence. Stay within the chosen form.
6. **Distinguish execution and owner decisions.** The executor prepares procedures, grouping, examples, and checks. The owner chooses personal aims, disputed behavior, and new access. Ask only about real dependencies. A partial profile does not block independent scenarios or force a big mandatory questionnaire.
7. **Deliver one final brief.** Include the concrete deliverable, write boundary, one-evening sequence, completion checks, and copyable launch prompt. Attach the detailed coverage map. Describe verification as observable conversations and reading saved results in a fresh session. Distinguish a prepared brief from a built and tested skill. Deliver the document even if helpers were involved.

## Reconcile honestly

- A dropped requirement is an intake defect. Acknowledge it directly when found.
- Consolidate only owner-identified minor items or clear duplicates. Show consolidation in the matrix, such as R3 = R1 for this task.
- Group and retain a large supplied list yourself. Split execution if it helps verify the result and maintain a complete cross-check.

## Open items and questions

Keep the remainder in one current project location. Follow “Questions, corrections and evidence” in `project-orchestrator/SKILL.md` and `references/workflow.md`. Distinguish owner questions from technical or external blockers. Ordinary executor work and historical branches do not belong in the owner's current question queue. Show asked questions once in this block without duplicating a questionnaire.

When current clarifications or blockers remain, use the answer to each new owner message to show what is needed, what it blocks, and who acts next. Use «Ждёт твоего ответа / мешает продолжению» for Russian output. For tool continuations within the same request, mention changes only as the common agreement prescribes. Tool captions and empty lists do not require a block. A partial reply clears only resolved items. Do not repeat the entire task list.

Use the location set by the current project or request. Avoid making a historical project the default or requiring a legacy tool for ordinary reconciliation.

## Portable edition and shared agreement

This portable edition removes personal profile data and retains original attribution and licensing. The common agreement is in [project-orchestrator/SKILL.md](../project-orchestrator/SKILL.md) and [references/workflow.md](../project-orchestrator/references/workflow.md). Relative links describe the package layout. After installation, locate `project-orchestrator` through the project entry or installed skill map. If it is absent, use the saved `package_root/skills/project-orchestrator/`. Read the root `legal/`, DEPENDENCIES and MANIFEST from the recorded `package_root`, without assuming a fixed `../../../` path. Private operator/intake/common-rules are unnecessary. Read the applicable agreement before dependent project work. If a required input is unavailable, name the gap without inventing its contents.

Saved user exceptions can change format, document organization, and review recommendations within scope. Safety, authorization, stop instructions, truthful reporting, and current state still apply. Preparing text, installation, and publication are distinct. For requested deployment, obtain missing components through supported mechanisms after checking provenance and safety. Preserve existing copies unless replacement is authorized. Reading commands does not authorize running them.

An immediate stop halts new actions, including a final state write. Plan, read, write, transfer, install, and external actions require their applicable permissions. Respect technical denials. If tools are unavailable, provide usable text for manual application and state whether it was saved or executed. Track file existence, logical checks, execution, independent conclusions, recipient opening, and human acceptance as separate observations.
