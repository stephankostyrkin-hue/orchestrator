# review.md - systematic and rapid reviews

Loaded at the router's discretion. Inherits general rules from core/POLICY.md and SKILL.md. Write user-facing messages in the project’s primary language.

## 1. When to apply
- «Какие исследования / доказательства по X», «что подтверждено / опровергнуто».
- A reproducible picture across many records is needed, with an explicit selection process.
- Mapping has gathered candidate studies; synthesis with risk-of-bias assessment is needed.
- Rapid review: when the owner explicitly limits time and accepts shortcuts (see section 8).

## 2. When not to apply
- Causal question about one's own product → causal + product.
- Mapping tools without claiming an evidence assessment → mapping.
- Narrow fact → quick mode.
- Checking one source/candidate → evidence / tech.
- «Собери и очисти данные» → data preparation; review as needed.

## 3. Input
Review question; record types to include (studies, reports, benchmarks, abstracts); inclusion/exclusion criteria; required reproducibility; available free databases: arXiv, PubMed Central, Semantic Scholar, OpenAlex, DOAJ, SSRN, conferences; time and action limits; language coverage.

## 4. Steps
1. **Advance protocol.** Before the first search: question, criteria, databases, exact queries, screening and extraction plan, extraction form. Store in runs/<id>/brief.md. Any change during the work requires a reason and date in events.jsonl.
2. **Search strategy.** For each database: verbatim query, date, result count (search_action record). Saturation: stop when the latest queries yield no new inclusions. Paid databases (Scopus, WoS) are not mandatory; record their unavailability as a limitation.
3. **Deduplication.** By DOI / arXiv ID / title+year. A preprint and journal version form one record with version fields. Republications form one provenance record. Track record-flow counts from the first step.
4. **Record screening** (title + abstract): включить / исключить, with a reason from the protocol's closed list.
5. **Full-text screening:** включить / исключить, with a reason. Unavailable full text does not mean automatic exclusion: assign status «включено по аннотации, полный текст недоступен» and note it in the final limitations.
6. **Extraction.** An extraction record for each included source: design, sample, intervention/exposure, outcomes, key numbers with denominators, locator (URL/DOI + access date).
7. **Risk-of-bias assessment.** For each included record: design and vulnerabilities, sample size and composition, sponsorship and conflicts of interest, selective reporting. Record risk by dimension, not an overall quality score.
8. **Synthesis.** Choose the type based on the data: narrative / tabular / direction counting / formal meta-analysis (only if data are compatible and it suits the question). Confidence depends on the body of evidence (see evidence.md), not journal authority.
9. **Record-flow diagram.** found → after deduplication → record screening → full text → included; counts at each step + summary of exclusion reasons. This is an adapted PRISMA-like diagram; do not claim formal compliance with PRISMA 2020 / Cochrane—call it an adaptation.

## 5. Output format
Table of included records with key fields; record-flow diagram with counts; synthesis by question with confidence levels; review limitations: databases not searched, unavailable texts, language restrictions, omitted coverage. Label the result «адаптированный систематический (или ускоренный) обзор», not «соответствующий PRISMA».

## 6. Quality checks
- Protocol existed before searching; changes have reasons.
- Every exclusion has a reason from the closed list.
- Flow counts reconcile (found = deduplicated + duplicates; screened = included + excluded).
- Queries are reproducible verbatim (copy and paste into the same database).
- Unavailable full texts are reflected in limitations, not silently dropped.
- Rapid-review shortcuts, if any, are explicitly listed with each one's risk.

## 7. Stopping criterion
Search saturation (latest query families yield no new inclusions); protocol databases exhausted; action limit not exceeded; counterevidence actively sought (not just confirming evidence). For a rapid review: fulfill the conditions of the shortcuts agreed in advance.

## 8. Limitations and common errors
- **A rapid review is a separate adaptation, not quick mode or a synonym for a short answer.** Quick mode makes no promise of systematic coverage; a rapid review promises a systematic process with explicit shortcuts and their risks (e.g., one database instead of five—risk: coverage bias; abstract-only screening—risk: missed methodological details).
- Calling a collection of links a systematic review without a protocol, criteria, or flow diagram.
- «Систематически, но нужен быстрый ответ»—provide either an honest rapid review with explicit shortcuts or a preliminary answer with limitations; never promise full systematic coverage while making arbitrary cuts.
- Treating missing full text as a failure of the study.
- Claiming formal standards compliance without a basis.
- Omitting publication bias when only positive results are included.
- Changing criteria during the work without recording a reason.

## 9. Correct application example

Teaching illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Вопрос: «подтверждает ли что-либо, что вертикальный формат удерживает внимание лучше горизонтального». Протокол: базы arXiv + Semantic Scholar + OpenAlex; запросы 6 штук; критерии включения: эмпирические исследования просмотра видео 2020+. Найдено 47 → дедуплицировано 39 → по записи включено 11 → полный текст доступен 8 (3 - «по аннотации, текст недоступен») → включено 9. Извлечение и риск искажений по каждому; синтез: 5 исследований «за», 3 «против», 1 смешанное; уверенность средняя: лабораторные выборки, нет полевых A/B. Схема движения с числами; границы: три источника не прочитаны полностью.

## 10. Incorrect application example
«Собрал 15 статей по эффекту X, вот список ссылок - систематический обзор завершён». Нет протокола, нет критериев, нет схемы движения, нет оценки искажений, все найденное - первые страницы Google Scholar, включено всё, что «выглядит по теме». Нарушено: пп. 1, 4, 5, 7; заявленный статус не подтверждён процедурой.
