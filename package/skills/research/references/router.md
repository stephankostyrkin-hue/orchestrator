# Method Router (references/router.md)

Selects the minimum sufficient set of methods for the task. Output: a method-plan entry in the task card. Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## Router Inputs

Request; object; goal; required result type (explanation / map / data / choice / forecast / recommendations); mode; cost of error (low/medium/high); availability of own data; available free tools; required reproducibility; time coverage; geographic coverage (mandatory for markets).

## Task Types

| Type | Signal | Primary method | Supporting methods |
|---|---|---|---|
| справочный | term, fact, definition | quick-lookup (built into SKILL.md, quick mode) | - |
| ограниченное сравнение | explicitly short search for a small number of ready-made approaches to a narrow task with low cost of error | quick bounded-comparison route from SKILL.md | - |
| картирование | «разберись в области», «что существует» | mapping | evidence |
| научный обзор | «какие исследования», «что доказано» | review | evidence |
| рынок и альтернативы | «какие способы/инструменты решить» | mapping | tech (for tools), business (for economics) |
| пользовательская проблема | «почему пользователи…», JTBD | product | causal (only for causal inference) |
| тематические сигналы | «о чём говорят», complaints, trends | product (thematic analysis) | mapping |
| причинный | «почему X», «X влияет на Y?» | causal | evidence |
| технологический | «выбрать/заменить технологию» | tech | mapping, evidence |
| стратегический | «как нам выиграть», positioning | strategy | - |
| бизнес и экономика | unit economics, the object's business model | business | evidence |
| прогнозный | «что будет через N лет» | forecast | - |
| проверка кандидата | due diligence of a specific solution | tech + evidence | by candidate type |

Hybrids are allowed: split the request into questions with different evidence bases and route each separately. «Тип пока не определён» is a valid answer; start with mapping, then reclassify.

## Rules

1. Classify by the required conclusion, not the request's wording («какие исследования подтверждают» calls for a review, not mapping).
2. Hybrid → decompose into questions; assign each its own method and evidence base.
3. Minimum sufficient set: cover every material question; include no method “just in case.”
4. Record ordering dependencies explicitly: typical cascade — map → candidate selection → in-depth verification (evidence/tech) → comparison.
5. Record assumptions, unavailable data, and conditions for changing routes (e.g., «если карта покажет <10 кандидатов, расширить термины; если >200 - ужесточить скрининг»).
6. Briefly explain why close alternatives were rejected (1-2 sentences per method considered). Do not list the entire catalog merely to reject it.
7. Include method-plan in the full-mode task card; in quick mode, add a brief method-and-boundaries entry to the existing task card. `state.json` is required if already maintained or a structured run is explicitly required. Do not create a second canonical record or request approval again for an explicitly authorized short search.
8. For the required result “explanation,” the minimum profile is source reading + evidence; add causal only for causal claims. Do not automatically start option comparison or selection.
9. For the required result “data” (collect/clean/prepare), prepare data with mandatory provenance (extraction + evidence for every value); add other methods only when the data itself creates a need. Unnecessary strategy or purchase recommendations are an error.

## Output: method-plan Entry

```json
{
  "task_types": ["картирование", "технологический"],
  "methods": ["mapping", "tech"],
  "question_for_method": {"mapping": "какие семейства решений существуют", "tech": "статусы и due diligence финалистов"},
  "order": ["mapping → tech (после карты)"],
  "parallel": [],
  "inputs": ["веб-поиск", "GitHub", "документации"],
  "artifacts": ["candidates.jsonl", "runs/<id>/report.md"],
  "quality_criteria": ["полнота категорий", "статусы у каждого финалиста"],
  "constraints": ["без платных API"],
  "rationale": "…",
  "rejected": {"forecast": "запрос не о будущем"},
  "revisit_when": "карта покажет новый класс решений"
}
```

## Signs of Routing Errors

- Every question receives the same method profile.
- The simplest route is always chosen (one method for everything).
- The entire method catalog is activated.
- Quick mode is called an “accelerated review” (these are different; see review.md).
- Reviews are treated as causal evidence (causal is required).
- A paid tool is selected as mandatory.
- A market is reduced to a list of popular brands (mapping with checks of underrepresented categories is required).
