# evidence.md - evidence, provenance, arguments

Loaded at the router's discretion. Inherits general rules from core/POLICY.md and SKILL.md. Write user-facing messages in the project’s primary language.

## 1. When to apply
- Every material conclusion needs a basis: how it is known, how reliable the source is, and whether corroboration is independent.
- Checking a candidate, link, or quotation; disputed or conflicting data.
- Synthesis in review, selection in tech/strategy/business, forecast justifications—wherever claims carry a status.
- Building an evidence graph for the final result.

## 2. When not to apply
- Routine source registration during mapping (mapping writes source records; evidence applies to material claims, not every registry row).
- A reference fact in quick mode without material conclusions.
- A list of links without claims—until a conclusion appears.

## 3. Input
Claim to assess; source(s); locator (URL/path + fragment); retrieval method; materiality to the task (высокая/средняя/низкая).

## 4. Steps
1. **Record the claim.** claim record: text, status (подтверждено / противоречиво / не подтверждено / опровергнуто), materiality.
2. **Document the observation after obtaining it.** evidence record: quotation actually read or observation actually made, exact locator, retrieval method, direction (поддерживает / опровергает). For planned reading, save only the candidate and pending check, not an expected result. State coverage: bibliography, abstract, specific results/discussion, or full text; opening a file alone does not prove all pages were read.
3. **Check provenance.** Is this a republication? Find the original report. Republications of one report share one origin; they are not independent corroboration. An independence check is a recorded search (where, what was found, when), not a checkbox.
4. **Assess four separate axes:**
   - source: provenance (первичный / вторичный / перепечатка), author interests (вендор / конкурент / независимый), currency (data date);
   - observation: design and method, sample and coverage, conditions (поле / лаборатория / стенд / маркетинг);
   - evidence body: independence of corroboration, consistency of directions, completeness of coverage (including counterevidence in the corpus);
   - conclusion: direct support (the observation directly supports the claim) and applicability to the task (observation conditions match task conditions).
   Assess confidence from the body of evidence for the specific claim, not the website's authority.
5. **Build the graph.** source → evidence → claim → conclusion → recommendation. Material conclusions require an alternative explanation, limitations, and a condition for reconsideration.
6. **Actively seek counterevidence.** Use separate queries against the direction («X не работает», «X критика», «X скандал»). The synthesis evidence package includes counterevidence and reasons for exclusions, not just supporting evidence.
7. **Do not turn correlation into causation.** X and Y occurring together is not a causal claim; that requires the causal profile.
8. **Update the claim status** with links to evidence records; change status only with a basis.

### Empirical claims: outcome verification

Apply to scientific justifications, product promises, and public summaries of research. Work with the existing claim map; do not restart a literature review to fix one phrase.

1. Write out the exact testable phrase and identify the action, actor, and promised outcome. Distinguish the proposed mechanism, participant expectation, intention, intermediate measure, and measured result.
2. In a source actually read, find the measured outcome, sample, comparison, time interval, and denominator. If the abstract leaves material ambiguity, open the relevant results and limitations with an exact locator; do not claim to have read the full text after finding one paragraph.
3. Check for shifts in meaning, not just matching terms:

| Что есть в основании | Чего из этого не следует |
|---|---|
| Ожидание улучшения настроения | Что откладывание действительно принесло облегчение |
| Больше времени на подготовку | Что итоговая работа или результат теста стали лучше |
| Меньше оптимистическое смещение прогноза | Что уменьшилась абсолютная ошибка прогноза |
| Доля среди приславших отчёт | Та же доля среди всех назначенных участников |
| Результат отдельного упражнения в исследованной выборке | Такой же эффект его AI-адаптации или всего продукта |

4. Keep the wording strong but supported. If only expectation is supported, describe expectation; do not add «иногда» to an unsupported actual effect. Do not call absence of evidence for an effect proof that it is impossible.
5. Find every public repetition of the changed claim and its row in the evidence map. Fix only affected passages, retain the previous verdict with its associated revision, and check the delta. Do not reopen unchanged sources or the entire market without a new dependency; claim renewed independent acceptance only after an actual targeted reading of the new revision.

## 5. Output format
- claims.jsonl + evidence.jsonl, linked by id.
- Evidence graph for material conclusions: claim ← evidence (support/refutation) ← sources (provenance, independence), as a table or text.
- Confidence: высокая / средняя / низкая / недостаточно данных—based on the evidence body, with a reason.

## 6. Quality checks
- Every material claim has at least one piece of evidence with a locator.
- Independence was checked by searching (recorded in search_actions), not assumed.
- Republications are grouped by origin.
- Counterevidence was actively sought and included in the synthesis package.
- Quotations match the saved source text exactly.
- A real quotation that does not support a claim is not recorded as support.

## 7. Stopping criterion
For every material claim: supporting evidence exists and counterevidence was actively sought; provenance and independence are established or honestly marked «не установлено»; confidence has a stated reason. Stop at saturation (new searches do not change status) or the action limit (record the gap; do not silently narrow scope).

## 8. Limitations and common errors
- Treating website authority as claim reliability.
- Counting republications as independent corroboration.
- Turning correlation into causation.
- Fabricated link or inaccurate quotation (critical error).
- Recording a real quotation as support when it does not support the conclusion.
- «Три ссылки - значит надёжно» without checking independence.
- An «независимо» checkbox without a search record.
- Failure to find counterevidence through active searching is a confidence boundary, not «доказательство отсутствия».

## 9. Correct application example

Teaching illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Утверждение: «Kling 3.0 - лучшая видеомодель по качеству на сентябрь 2026». Доказательства: (а) лидерборд Artificial Analysis №1 (метод: агрегированные слепые оценки; ограничение: неизвестна методология взвешивания), (б) слепое голосование 1394 голосов (метод: краудсорс-голосование; ограничение: самоотбор участников). Происхождения разные (два независимых агрегатора) - совокупность: средняя уверенность, направление согласовано. Контрдоказательство: продакшен-рейтинги ставят выше Veo 3.1 (иное измерение «качества»: реализм против популярности). Вывод: «лучший по слепым оценкам популярности; по реализму конкурирует Veo» - условие пересмотра: новые релизы моделей.

## 10. Incorrect application example
«Три сайта пишут, что X лучше всех - проверено». Не искали происхождение (все три - перепечатки одного пресс-релиза вендора), не искали контрдоказательства, авторитет сайтов принят за надёжность, цитата вендора «лучший в 2026» без методологии оформлена как факт. Нарушено: пп. 3, 4, 6; уверенность завышена.
