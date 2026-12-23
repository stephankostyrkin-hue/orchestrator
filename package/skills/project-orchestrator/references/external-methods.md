# Bounded external practices

Use these optional adaptations within the [main skill](../SKILL.md), [workflow](workflow.md), user [P1–P6 choices](starting-preferences.md) and exact [bundled catalog](skills-catalog.md). These notes provide no external installation, runtime integration or additional authority.

## BMad: requirements and architecture

For creating, revising or checking requirements start with applicable `deliver-prd`, `requirements-intake`, `writing-plans` and `develop-adr`. Change the current document from the accepted goal and decisions. Preserve requirement-to-criterion links. Where architecture can conflict, specify shared invariants, component boundaries, data ownership and allowed state transitions. Identify which contradiction each constraint prevents. Resolve material ambiguity before implementation. Use the bounded create/update/review idea without adding an installer, questionnaire, router or state store.

## Superpowers: engineering and acceptance

Select relevant `writing-plans`, `test-driven-development`, `systematic-debugging`, `requesting-code-review` and `verification-before-completion`. For code connect reproduction and expected failure to the smallest fix and related verification. For prose preserve the original and check meaning and references. Review requirements fit separately from quality. Independent findings require an independent reader. Each additional pass needs a specific defect. Auto-commit, workspace deletion and external coordination services require separate authority.

## Tool adaptation, including superpowers-hermes

Map each selected step to available host tools and actual rights for files, tests and delegation. The Hermes port supplies an adaptation example. Use a sufficient manual path when a tool is unavailable and report its limits. Invent no calls or automatically enabled plugins.

## Compound Engineering: lessons

After a verified non-obvious problem use `lesson-marker` and `growth-log-pattern` as applicable. Capture fact, cause or hypothesis, current equivalent, concrete improvement, scope and check. If a rule already exists, repair application. Proposed, accepted, recorded and observed are separate states. Use active project records instead of duplicate stores or automated learning.

## Compact resumption

For a substantial handoff use `project-handoff`: outcome, exact current sources, permissions, completed work, remainder, acceptance criterion and stop condition. The next context must receive or read these inputs. Return the result to the same status record. Closing a process ends its work.

## Attribution

Ideas are attributed to BMad (`bmad-code-org/BMAD-METHOD`), Superpowers (`obra/superpowers`), its Hermes port (`mechovation/superpowers-hermes`), Compound Engineering (`EveryInc/compound-engineering-plugin`) and GSD Core (`open-gsd/gsd-core`). Use package provenance, notices and `legal/` for the actual bundled skills and transfer terms.
