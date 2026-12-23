# product.md - user jobs and signals

Loaded at the router's discretion. Inherits general rules from core/POLICY.md and SKILL.md. Write user-facing messages in the project’s primary language.

## 1. When to apply
- «Почему пользователи перестают пользоваться функцией», «что мешает», «чего им не хватает»—user behavior and experience.
- Jobs to Be Done: circumstances, the job the product is hired to do, desired progress.
- Thematic analysis of signals: reviews, forums, support, interviews (real, not fabricated).
- Signals for hypotheses and subsequent validation; input to opportunity work.

## 2. When not to apply
- A causal conclusion such as «X вызывает отток» requires causal; complaints are signals, not causes.
- «Какие инструменты выбрать» → mapping/tech; product identifies needs, not purchases.
- Unit economics assessment → business.
- Never invent interviews, users, or behavior; missing data is a gap, not an invitation to fabricate.

## 3. Input
Question about users; available signals (reviews, forums, support, interview transcripts, analytics, the owner's own observations); sample and its boundaries; unit of analysis (пользователь / сессия / отзыв / эпизод); confidentiality constraints (handle personal data under policy rules).

## 4. Steps
1. **JTBD framework.** For each observed episode: circumstances (when/where), job (what the product is hired to do), trigger, forces attracting users to and repelling them from the new solution, anxieties, habits, desired progress. Define fields before analysis.
2. **Define the sample and unit of analysis before counting.** How many signals, from where, over what period, who is included/excluded. Count only afterward.
3. **Coding.** Open-code signals: assign code(s) to each. Maintain a codebook.
4. **Check negative cases.** Seek and include signals that contradict emerging themes; revise any theme that does not withstand a negative case.
5. **Themes and segments.** Group codes into themes; link themes to user segments when the data permits.
6. **Separate measures.** Sample frequency / severity / prevalence are three distinct measures; do not conflate them. Sample frequency: how many signals fall under a theme. Severity: how painful the episode is (based on its content). Prevalence: proportion of affected users (if the base is known; otherwise «неизвестно»).
7. **Opportunity Solution Tree and Value Proposition Canvas are conditional.** Use only when working on opportunities (OST) or a value proposition (VPC), not for every complaint.
8. **Summary.** Themes with frequencies, severity, and prevalence; negative cases; sample boundaries; gaps.

## 5. Output format
Theme table: theme | sample frequency (n/sample) | severity (низкая/средняя/высокая + why) | prevalence (if known) | example quotations with locators | negative cases. JTBD cards for key episodes. Explicit gaps: what data is missing and what checking it would establish.

## 6. Quality checks
- Sample and unit of analysis were recorded before counting (verify in events.jsonl).
- Negative cases were sought and reported.
- Frequency/severity/prevalence are not conflated.
- Quotations are exact and have locators.
- No fabricated interviews/users (by construction; verify that primary signals exist).
- OST/VPC are used only for their intended purposes.

## 7. Stopping criterion
Theme saturation (new signals yield no new codes/themes); negative cases checked; each theme has three separate measures or «неизвестно»; action limit not exceeded.

## 8. Limitations and common errors
- Sampling convenient reviews (only recent, only positive, or only one channel).
- Declaring complaint frequency a cause of churn (requires causal).
- Conflating frequency/severity/prevalence.
- Invented interviews and unsourced «типичные пользователи».
- Thematic analysis without a recorded sample.
- No negative cases: themes based only on confirming data.
- Generalizing forum findings to all users.
- Applying OST/VPC to every complaint.

## 9. Correct application example

Teaching illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Вопрос: «почему перестают пользоваться функцией автопостинга». Сигналы: 40 отзывов (2 стора, 2025-2026), 25 тредов поддержки, 3 интервью владельца. Единица - отзыв/тред. Кодирование: 12 кодов → 4 темы. Тема «обрывы публикации» - частота 18/65 (28% выборки), серьёзность высокая (потерянный контент), распространённость неизвестна (нет базы). Отрицательный случай: 5 пользователей ушли не из-за надёжности, а из-за смены ниши - тема «нишевая зависимость» добавлена. Границы: сторы перекошены на англоязычных, интервью - множественные.

## 10. Incorrect application example
«Посмотрел 10 отзывов, все жалуются на цену - значит, отток из-за цены, рекомендую снизить цену». Нет выборки и единицы анализа, нет кодирования, нет отрицательных случаев, частота объявлена причиной, серьёзность и распространённость не разделены, рекомендация выдана без causal-проверки. Нарушено: пп. 2, 4, 6, 8; причинный скачок.
