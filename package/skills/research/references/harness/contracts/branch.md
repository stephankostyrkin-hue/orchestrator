# Branch and subagent contracts (contracts/branch.md)

## Branch cycle
Open question → check records and cache (do not search again for what is already available) → authorized action → record result → check format and supporting grounds → accept or return with a specific defect → update question → next step or close with a reason.

Record every branch transition in events.jsonl (what, when, result) and state.branches.

## Assignment contract (for a subagent or role)
```json
{
  "id": "br-N",
  "question": "конкретный вопрос",
  "method": "метод из methods/",
  "boundaries": "границы: что входит/не входит",
  "known_ids": ["src-1", "cand-3"],
  "allowed_sources": ["веб-поиск", "доки вендоров"],
  "allowed_actions": ["web_search", "web_extract", "чтение"],
  "expected_records": ["source", "candidate"],
  "done_when": "критерий завершения",
  "retry_limit": 2
}
```

## Return contract
```json
{
  "branch_id": "br-N",
  "new_records": ["src-12", "cand-7"],
  "updated_records": ["cand-3 + новые поля"],
  "evidence": [{"locator": "...", "quote": "..."}],
  "contradictions": ["что противоречит известному"],
  "remaining_questions": ["что осталось"],
  "actions_done": ["какие действия выполнены"],
  "errors": ["что не удалось и почему"]
}
```

## Accepting a return
- Always check required fields (format, locators, identifiers).
- Spot-check substantive grounds (1-2 evidence items per return: the quote is actually in the source, the link works).
- Describe return defects specifically, in the project’s primary language: «нет локатора у ev-14», «цитата не совпадает с сохранённым текстом», not «переделай».
- After acceptance, one responsible component (parent session/coordinator) writes shared registries, not every subagent.

## Duplicate searches
Allowed only as explicitly assigned independent verification (a second executor searches the same material to check completeness); label the assignment «независимая проверка».

## Waves
- Show the branch plan in the brief (brief.md) before starting.
- Preapproved waves do not require another pause for the owner.
- A risky action (installation, code execution, publication, data transfer) or a change of goal requires separate permission each time.

## Roles
- One model may perform roles sequentially (coordinator, branch executor, critic).
- Use subagents (if the environment supports them) for independent branches and critical review.
- Give the critic an evidence package including counterevidence; the critic looks for gaps, not confirmation.

## Recovering a branch after interruption
1. Read state.json: stage, branches, next_safe_step.
2. Check events.jsonl for external actions already performed (do not repeat).
3. If the registry's final line is damaged, save it in quarantine/ for investigation and restore the last confirmed point (the last valid line).
4. Continue from next_safe_step.
