---
name: verification-loop
description: Use for final session verification before a commit.
license: MIT
metadata:
  origin: ECC
  portable-edition: project-orchestrator-0.4.8
---

## Portable use and authority

This is a procedural skill, not an installer, controller, or permission grant. Read `PORTABILITY.md` before deployment. Run only the phases authorized for the current task; preparing or copying this skill never triggers its audit, tests, lint, browser QA, installation, or publication. Report omitted phases as NOT_RUN or not applicable with a reason, never PASS. Commands below are examples to adapt to the project and tools actually available; do not install missing tools implicitly. Do not expose secrets or personal data in findings.

When used with the public orchestration bundle, its common work order is `project-orchestrator`, not a private operator skill. This skill itself has no required private canon dependency. Related skills and named browser APIs are capability references, not bundled tools; if unavailable, name the missing capability and use an authorized equivalent only when it preserves the requested method.

# Verification Loop Skill

A verification procedure for authorized agent coding sessions.

## When to Use

Invoke this skill:
- After completing a feature or significant code change
- Before creating a PR
- When you want to ensure quality gates pass
- After refactoring

## Verification Phases

Select commands from the actual project configuration and existing runtime; the examples are not a universal stack. Confirm local executables first and do not download missing tools. Run the real check without a head/tail pipeline, retain its exit code and full output, then summarize separately. Inspect unstaged, staged and relevant untracked task files rather than treating the previous commit as the current task. Report every omitted or unavailable phase as NOT_RUN or not applicable with its reason; the report table permits PASS / FAIL / NOT_RUN / BLOCKED / N/A.

### Phase 1: Build Verification
```bash
# Check if project builds
npm run build 2>&1
# OR
pnpm build 2>&1
```

If build fails, STOP and fix before continuing.

### Phase 2: Type Check
```bash
set -o pipefail
# TypeScript projects
./node_modules/.bin/tsc --noEmit 2>&1

# Python projects
pyright . 2>&1
```

Report all type errors. Fix critical ones before continuing.

### Phase 3: Lint Check
```bash
# JavaScript/TypeScript
npm run lint 2>&1

# Python
ruff check . 2>&1
```

### Phase 4: Test Suite
```bash
# Run tests with coverage
npm run test -- --coverage 2>&1

# Check coverage threshold
# Target: 80% minimum
```

Report:
- Total tests: X
- Passed: X
- Failed: X
- Coverage: X%

### Phase 5: Security Scan

Report filenames, not matching secret values. These are candidate detectors, not a complete security audit; grep exit 1 means no match, exit 2 means an error that must not be hidden. Bound the scan to the permitted source paths.
```bash
# Check for secrets
grep -rl "sk-" --include="*.ts" --include="*.js" .
grep -rl "api_key" --include="*.ts" --include="*.js" .

# Check for console.log
grep -rn "console.log" --include="*.ts" --include="*.tsx" src/ 2>/dev/null | head -10
```

### Phase 6: Diff Review
```bash
# Show what changed
git diff --stat
git diff --name-only
git diff --cached --name-only
git status --short
```

Review each changed file for:
- Unintended changes
- Missing error handling
- Potential edge cases

## Output Format

After running all phases, produce a verification report:

```
VERIFICATION REPORT
==================

Build:     [PASS/FAIL]
Types:     [PASS/FAIL] (X errors)
Lint:      [PASS/FAIL] (X warnings)
Tests:     [PASS/FAIL] (X/Y passed, Z% coverage)
Security:  [PASS/FAIL] (X issues)
Diff:      [X files changed]

Overall:   [READY/NOT READY] for PR

Issues to Fix:
1. ...
2. ...
```

## Continuous Mode

For long sessions, use an agreed checkpoint after major changes; this does not create a background schedule:

```markdown
Set a mental checkpoint:
- After completing each function
- After finishing a component
- Before moving to next task

Run the applicable authorized phases above; /verify is optional if the host provides it.
```

## Integration with Hooks

This skill complements PostToolUse hooks but provides deeper verification.
Hooks can catch issues only when separately installed and enabled; this skill does not provide hooks.
