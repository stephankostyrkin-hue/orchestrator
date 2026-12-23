---
name: growth-log-pattern
description: Extract a reusable lesson from a difficult task.
license: MIT
metadata:
  tags: '["lessons", "postmortem", "learning"]'
  related_skills: '["lesson-card", "lesson-marker"]'
  version: 1.0.0
  author: Hermes Agent (адаптация ECC skills/growth-log, MIT)
  portable-edition: project-orchestrator-0.4.8
---

## Portable use and authority

This is a procedural skill, not an installer, controller, or permission grant. Read `PORTABILITY.md` before deployment. Run only the phases authorized for the current task; preparing or copying this skill never triggers its audit, tests, lint, browser QA, installation, or publication. Report omitted phases as NOT_RUN or not applicable with a reason, never PASS. Commands below are examples to adapt to the project and tools actually available; do not install missing tools implicitly. Do not expose secrets or personal data in findings.

When used with the public orchestration bundle, its common work order is `project-orchestrator`, not a private operator skill. This skill itself has no required private canon dependency. Related skills and named browser APIs are capability references, not bundled tools; if unavailable, name the missing capability and use an authorized equivalent only when it preserves the requested method.

# Extract a reusable lesson

«Починил баг в X» describes an event. Capture a pattern you can recognize and act on next time.

Use after difficult work, failure, surprising complexity, or rollback. Record a lesson when the work involved debugging, rework, rollback, or a nonobvious decision. Skip small typo or configuration edits.

1. Prioritize failures. A routine first-try success needs no lesson.
2. Check for an existing record first (the Boleh principle, «Принцип Бо́ле»). Add a new example to the existing lesson when symptoms differ but the root cause is the same.
3. Make the pattern transferable. State the next recognizable signal and the action to take.

## Template

Use four to eight sentences. If it takes more than two minutes, narrow the record to the pattern.

```markdown
## [Name the pattern]
Context: what you did and what failed or worked unexpectedly.
Root cause: the mechanism, using three to five whys.
Pattern: the class of problem.
Signal: how to recognize it.
Action: what to do on that signal.
```

## Example

Плохо: «релиз упал в фоне».

Хорошо: «Фоновые терминалы не наследуют PATH юзера → фолбэк берёт системный python без новых фич. Сигнал: ImportError на стандартную библиотеку в фоновом прогоне. Действие: контрольные вызовы через явный абсолютный путь к venv, фолбэк логировать громко».

Use `lesson-marker` to check for duplicates, choose where to save, and determine approval. Use `lesson-card` to show the lesson. The project determines its recording mechanism. This skill neither requires an old plugin nor creates a background job or schedule.
