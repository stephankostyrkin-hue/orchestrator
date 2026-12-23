# Optional specialist methods

Core can complete a task from its own stage guide. Full adds the 42 methods below. Resolve an exact name in the active skill directory as `<name>/SKILL.md`. For an explicitly selected source copy use `skills/<name>/SKILL.md` under the preserved package root. The archive's `DEPENDENCIES.json` records paths and origins. Never infer installation or usage from this list. [Deployment](deployment.md) covers individual selection.

<a id="stage-map"></a>
## Stage map

| Stage | Skills |
|---|---|
| Open discussion | `define-problem-statement` |
| Problem framing | `define-problem-statement`, `define-hypothesis` |
| Problem research | `research`, `grounded-citations`, `discover-interview-synthesis` |
| Strategy and positioning | `good-strategy-bad-strategy`, `discover-competitive-analysis` |
| Business planning and economics | `develop-solution-brief`, `foundation-prioritized-action-plan` |
| Design, UX and hypothesis testing | `define-hypothesis`, `tool-design-sprint-prototype-plan`, `tool-design-sprint-test-and-score`, `claude-design` |
| Requirements and planning | `deliver-prd`, `deliver-acceptance-criteria`, `deliver-edge-cases`, `writing-plans`, `requirements-intake`, `documentation` |
| Architecture planning | `writing-plans`, `develop-adr`, `architecture-diagram`, `documentation` |
| Implementation | `test-driven-development`, `systematic-debugging`, `requesting-code-review` |
| Independent testing and acceptance | `production-audit`, `requesting-code-review`, `verification-before-completion`, `dogfood`; `pytest` is separate software |
| Release and delivery | `deliver-launch-checklist`, `deliver-release-notes`, `verification-loop`, `content-delivery`, `documentation` |
| Analytics and iteration | `measure-instrumentation-spec`, `weekly-review-planning`, `data-charts`, `growth-log-pattern` |

<a id="cross-cutting"></a>
## Cross-cutting skills

| Task | Skill |
|---|---|
| Coordinate research branches | `agent-fanout-research` |
| Infographics | `baoyu-infographic` |
| Present a lesson card | `lesson-card` |
| Investigate a defect and capture a lesson | `lesson-marker` |
| Project handoff | `project-handoff` |
| Concise research or work summary | `research-digest` |
| Plain-language editing, fact and instruction checks | `orchestrator-editorial` |
| Positioning, evidence-backed copy and release materials | `orchestrator-marketing` |


## Additional diagnostics

Developer Tools is a separate opt-in package with one name, `orchestrator-file-tools`. It provides five file utilities and a Codex CLI trace checker. No part is required for Core or Full. See `developer-tools/README.md` in the saved package. Use only authorized optional tools.
