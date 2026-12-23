# Choose a stage by the next result

Use the [main skill](../SKILL.md). Start wherever the current evidence allows. Skip completed or irrelevant stages. Move on when the prior result, evidence and authority suffice. A missing input holds only dependent work.

| ID | Need | Result and check |
|---|---|---|
| PIPE-00 | Explore an idea | Compare options and recommend a direction. Wait for authorization before implementing a discussion. |
| PIPE-01 | Frame a problem | Describe who needs what, the concrete situation, boundaries and observable success. |
| PIPE-02 | Research | Connect findings to sources. Separate firsthand evidence, inference and unknowns. |
| PIPE-03 | Choose a strategy | Explain the diagnosis, trade-offs, proposed direction and consequences. Obtain a consequential choice if needed. |
| PIPE-04 | Plan the business | Check segment, value, costs, operating constraints, metrics, assumptions and a downside case. Verify arithmetic and retain sources. |
| PIPE-05 | Design or test | Specify the user path, states, access and data handling. Define the hypothesis and success criterion before testing. Separate prototype assumptions from observations. |
| PIPE-06 | Specify work | Connect requirements to acceptance checks, edge cases, dependencies, exclusions and authorized changes. Resolve contradictions. |
| PIPE-07 | Design the architecture | Check boundaries, ownership, retention, access, failure recovery, integration costs and rollback. |
| PIPE-08 | Implement | Deliver all requested parts. Preserve unrelated work. For a defect reproduce it when permitted, fix the cause and replay the case. |
| PIPE-09 | Verify | Compare with accepted criteria on the exact revision. Check material failure paths. Obtain a separate reviewer when required and disclose any gaps. |
| PIPE-10 | Release | Check the signed-off version, packaging, notices, install and rollback as applicable. Separate authorization for publication from local preparation. |
| PIPE-11 | Measure and improve | Match the question to evidence, baseline and guardrails. Report limits before inferring an effect. |

For a detailed stage contract or a structural check use [pipeline.json](pipeline.json) selectively. Its bundled entries describe the source archive. The [method map](skills-catalog.md) lists optional additions. Named tools require actual availability. For state or repeated effects see [engineering](vibe-coding.md). For optional methods see [external practices](external-methods.md). Read [preferences](starting-preferences.md) when customizing P1–P6.

<a id="current-state"></a>
## Current state and handoff

For a new project use the [entry](../templates/project/AGENTS.md), [task](../templates/project/plans/current.md) and [decisions](../templates/project/business/decisions.md) templates if useful. Keep existing equivalents. Reopen current state before resuming and check the latest instruction. Restore decisions including rejections, verify what happened before a retry and resume only authorized work. Where files cannot be written, return a short handoff marked unsaved.
