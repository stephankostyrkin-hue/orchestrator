# mapping.md - mapping, market, and alternatives

Loaded at the router's discretion. General rules for sources, state, and safety are inherited from core/POLICY.md and SKILL.md. Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## 1. When to use
- «Разберись в незнакомой области», «что существует»: domain mapping.
- «Какие способы / инструменты / решения задачи существуют»: mapping the market and alternatives; the subject is solution classes, not brands.
- Preparing for systematic market selection: create a complete registry of discovered candidates before comparing finalists. Do not extend this requirement to the limited quick comparison in SKILL.md.
- The initial stage of a hybrid task or a task of uncertain type.

## 2. When not to use
- Causal inference («почему X», «X влияет на Y») → causal.
- Evidence of an effect («что подтверждает») → review + evidence.
- A narrow reference fact or an explicitly agreed small, low-risk comparison → the quick route in SKILL.md, without requirements to cover market categories or additional channels.
- Due diligence on one known candidate → tech + evidence directly, without a map.
- Forecasting («что будет») → forecast.

## 3. Input
Request; boundaries (included / excluded); mandatory candidate constraints (license, platform, availability in the client's region, language, subject budget); time coverage; starting candidates known to the owner; available free search channels; owner's criteria for allocating verification depth.

## 4. Steps
1. **Term families and channels.** Before the first search, define 2-4 synonymous terms per task facet (Russian/English, jargon) and at least 3 channels: web search, GitHub/HuggingFace, vendor docs and pricing pages, awesome lists, forums (Reddit, Habr, VC.ru, StackOverflow), alternative aggregators. For Russia-related tasks, explicitly include Russian channels. Record everything in the plan.
2. **Register every discovery.** Immediately create a candidate record for each candidate (category, term family, channel, date). Filtering at this stage is prohibited. Record duplicates, forks, and republications in relation_type/relation_to.
3. **Preliminary taxonomy.** After the first pass, categorize by solution class: облако / open source / гибрид (облако + открытые веса) / ручной путь / самодельный / региональный (client's region). Record reasons for taxonomy revisions in events.jsonl; do not delete old classifications (taxonomy_version field).
4. **Check weak and empty categories.** Recheck any category with <3 candidates or without 2+ independent mentions using the second and third term families and a targeted channel (forums for manual approaches; channels in the selected region for regional options). Record the check in events.jsonl even if empty: «подтверждённо пустая категория» is a result.
5. **Connections and traversals.** Comparative articles, awesome lists, «альтернативы X», forks, and citations are sources of new candidates. Follow internal links to depth 2. Record each traversal as search_action.
6. **Attributes.** For candidates selected for deeper review, fill required fields: license (for commercial use), price/model, platform, language, latest release, and data date for every field. Mark unknowns «проверить»; do not omit them.
7. **Allocate depth.** Finalists (by the owner's criteria): full verification; middle tier: secondary sources; tail: registration. Record the allocation rationale in events.jsonl.
8. **Summarize the observed space.** Final table: category × candidates × attributes, plus an assessment of four types of completeness (see section 5).

## 5. Output format
- Complete candidates.jsonl registry.
- Table titled «наблюдаемое пространство решений по указанным источникам и дате», not «весь рынок».
- Assess completeness as four separate measures, not one: (a) category completeness: all solution classes covered or confirmed empty; (b) candidate completeness within categories: 2+ independent sources or a primary source; (c) attribute completeness: all required finalist fields filled or marked «проверить»; (d) freshness: data date for every material field; price/version requires strict freshness (recheck whenever accessed), historical facts require soft freshness (date first recorded).
- Manual, regional, and homemade alternatives are mandatory report categories.

## 6. Quality checks
- Every weak/empty category is covered using a second term family or recorded as confirmed empty.
- No candidate is excluded for an unknown value (unknown license ≠ noncompliance).
- Recheck a sample of 2-3 tail candidates: they exist and their links work.
- Republications of one message do not count as independent mentions (check provenance).
- Title the result «наблюдаемое пространство… по указанным источникам и дате».
- Weights for weighted ranking are set by the owner; ad hoc weights are prohibited.

## 7. Stop criterion
All planned term families × channels exhausted; weak categories rechecked; the last 2 passes yielded no new categories or candidates (saturation); mandatory categories filled or confirmed empty; the action limit in the task card is not exceeded (if exceeded, stop and record the gap; do not silently narrow scope).

## 8. Limitations and common mistakes
- Replacing the market with top search results / popular brands.
- Excluding unknowns («лицензию не нашёл - вычёркиваю»).
- Omitting manual, homemade, and regional approaches.
- Counting republications as independent confirmation.
- Collapsing four completeness measures into one “market completeness” measure.
- Mapping itself declares a winner (selection is a separate step, only on request).
- A “cloud versus everything else” taxonomy without mandatory categories.
- Carrying completeness from an earlier date forward without rechecking.

## 9. Correct application example

Educational illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Запрос: «какие есть способы автоматизировать раскладку коротких роликов по площадкам». Термины: «автопостинг shorts / schedulers / раскладка контента / cross-posting»; каналы: веб-поиск, Reddit, Habr, awesome-списки, сайты сервисов. Найдено 24 кандидата в 4 категориях: облачные планировщики (12), open source скрипты (3), ручной путь через родные планировщики площадок (1, подтверждённо узкий), гибрид - API-обёртки (2); категория «самодельный» подтверждённо пустая после проверки (Python + YouTube API требует ключи с квотами - зафиксировано). Итог: «наблюдаемое пространство по 6 каналам на 26.09.2026»; у финалистов лицензии и цены с датами; у хвоста - регистрация. Глубина: полная проверка 5 финалистов, остальное - по вторичным источникам, обоснование в events.jsonl.

## 10. Incorrect application example
Тот же запрос, но: взяты первые 8 сервисов из одного топ-10, всё облачное SaaS; ручной путь и open source не искались («вряд ли есть»); у половины лицензии «не нашёл - не включил»; перепечатки одного обзора посчитаны тремя независимыми источниками; итог назван «весь рынок автопостинга». Нарушено: полнота категорий и кандидатов, правило отсева, независимость происхождения, формула итога.
