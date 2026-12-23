---
name: documentation
description: Write and maintain technical documentation. Trigger with "write docs for", "document this", "create a README",
  "write a runbook", "onboarding guide", or when the user needs help with any form of technical writing — API docs, architecture
  docs, or operational runbooks.
metadata:
  portable-edition: project-orchestrator-0.4.3
---

## Portable use and authority

This is a procedural skill, not an installer, controller, or permission grant. Read `PORTABILITY.md` before deployment. Run only the phases authorized for the current task; preparing or copying this skill never triggers its audit, tests, lint, browser QA, installation, or publication. Report omitted phases as NOT_RUN or not applicable with a reason, never PASS. Commands below are examples to adapt to the project and tools actually available; do not install missing tools implicitly. Do not expose secrets or personal data in findings.

When used with the public orchestration bundle, its common work order is `project-orchestrator`, not a private operator skill. This skill itself has no required private canon dependency. Related skills and named browser APIs are capability references, not bundled tools; if unavailable, name the missing capability and use an authorized equivalent only when it preserves the requested method.

# Technical Documentation

Write clear, maintainable technical documentation for different audiences and purposes.

## Document Types

### README
- What this is and why it exists
- Quick start (< 5 minutes to first success)
- Configuration and usage
- Contributing guide

### API Documentation
- Endpoint reference with request/response examples
- Authentication and error codes
- Rate limits and pagination
- SDK examples

### Runbook
- When to use this runbook
- Prerequisites and access needed
- Step-by-step procedure
- Rollback steps
- Escalation path

### Architecture Doc
- Context and goals
- High-level design with diagrams
- Key decisions and trade-offs
- Data flow and integration points

### Onboarding Guide
- Environment setup
- Key systems and how they connect
- Common tasks with walkthroughs
- Who to ask for what

## Principles

1. **Write for the reader** — Who is reading this and what do they need?
2. **Start with the most useful information** — Don't bury the lede
3. **Show, don't tell** — Code examples, commands, screenshots
4. **Keep it current** — Outdated docs are worse than no docs
5. **Link, don't duplicate** — Reference other docs instead of copying
