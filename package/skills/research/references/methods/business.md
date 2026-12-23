# business.md - business and economics

Loaded at the router's discretion. General rules are inherited from core/POLICY.md and SKILL.md. This method researches external subjects; it does not estimate orchestration costs: orchestration is free by policy. Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## 1. When to use
- The research subject's business model: how it earns money and what its offering comprises.
- Unit economics: the cost of a unit (video, subscriber, order) and its drivers.
- Willingness to pay: stated (price list) and revealed (behavior).
- Sales cycle, time to value, switching and cancellation: behavioral economics.

## 2. When not to use
- Estimates or budgets for orchestration itself are prohibited by policy; do not assess its finances.
- Strategic choices about where to play: strategy (business provides input).
- Revenue forecasts: forecast (business provides structure).
- Technical implementation: tech.

## 3. Input
Subject (company, product, owner's own project); available data (pricing pages, reports, reviews, interviews, observed behavior); boundaries (which units to count); assumptions with sources.

## 4. Steps
1. **Business-model blocks and connections.** Segments, offering, channels, revenue streams, resources, activities, partners, costs, and connections between blocks (which segment pays through which channel for which offering). Produce a relationship map, not a flat list.
2. **Separate observed behavior from statements.** For each block, record what the company claims (website, marketing) and what is observed (behavior: actual prices, disconnections, contract terms, reviews). Record discrepancies.
3. **Separate stated and revealed willingness to pay.** Stated: price lists, plans, surveys. Revealed: actual purchases, churn, upgrades, competitors' responses to price. «Готов платить X» without observation is a hypothesis, not a fact.
4. **Unit economics.** Explicit inputs: unit price, variable costs, fixed costs per period, volume. Include sources and dates for all inputs. Use ranges instead of point estimates where data is noisy.
5. **Sensitivity analysis.** Identify which input most affects the result (vary each input by ±20% and assess the change in the outcome). One or two drivers usually dominate.
6. **Sales cycle.** Stages from first contact to payment and repeat purchase; customer time to value; costs and friction of switching to an alternative and leaving (canceling a subscription).
7. **Synthesis.** Where the model holds and where it breaks: the most fragile blocks and sensitivity drivers.

## 5. Output format
Business-model map (text/table with blocks and connections); «заявлено / наблюдается» table with discrepancies; unit-economics calculation: formula, inputs (value + source + date), ranges, result; sensitivity: drivers ranked by impact; sales cycle with time to value and switching friction. Exact numbers derived from unverified assumptions are prohibited: use a range + source instead of false precision.

## 6. Quality checks
- Every calculation input has a source and date.
- Statements and observations are separate.
- Stated willingness to pay is not presented as revealed willingness.
- Include ranges and sensitivity, not a single point estimate.
- Cover the sales cycle, time to value, and switching.
- No “exact” number comes from an unverified assumption.

## 7. Stop criterion
All model blocks are filled or marked «нет данных»; unit economics and sensitivity are calculated; discrepancies between statements and observations are recorded; further data searches do not change the picture (saturation), or the limit is exhausted (record the gap).

## 8. Limitations and common mistakes
- An exact figure from an unverified assumption (classic example: «CAC = $5» from one blog).
- Company statements treated as observed behavior.
- Stated willingness to pay presented as revealed willingness.
- A flat model without connections between blocks.
- No sensitivity analysis: only one scenario calculation.
- Orchestration economics calculated against policy.
- Currency and taxes unspecified (Russia: including/excluding VAT).

## 9. Correct application example

Educational illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Объект: облачный планировщик контента (кандидат для учебного конвейера контента). Блоки: сегмент - сольные креаторы; предложение - автопостинг; выручка - подписка $15-39/мес (прайс, 26.09.2026). Заявлено: «безлимит постов»; наблюдается: в терво-условиях лимит API-вызовов площадок, отзывы упоминают трение (3 отзыва, форумы). Юнит-экономика для владельца: цена $15/мес против ручного пути (2 ч/нед × ставка) - входы с источниками; диапазон $0-39 по тарифам; чувствительность: основной драйвер - число площадок (расход API-вызовов). Цикл: триал 7 дней, время до ценности - первая автопубликация (~30 мин), отказ - отмена в 2 клика, переключение - перенос календаря вручную (трение среднее).

## 10. Incorrect application example
«Сервис стоит $15, значит год - $180, окупится, если выложим 10 роликов». Один тариф без диапазона, нет источников цен (не проверен прайс), заявления «безлимит» приняты без наблюдения, нет чувствительности, нет цикла сделки, готовность платить владельца угадана. Нарушено: пп. 3, 4, 5, 6.
