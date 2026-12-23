# causal.md - causal analysis

Loaded at the router's discretion. General rules are inherited from core/POLICY.md and SKILL.md. Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## 1. When to use
- «Почему X», «X влияет на Y?», «поможет ли X сократить Y»: cause-and-effect questions.
- Observational data suggests a relationship, and its causality needs assessment.
- Planning an impact test (A/B, before/after, regression discontinuity) and assessing which design is actually available.
- Assessing confounders and competing explanations.

## 2. When not to use
- Description or correlation without a causal question: evidence.
- Forecasting what will happen without a causal mechanism: forecast.
- User-needs questions without causal inference: product.
- Insufficient time/data even for a diagram: give an honest refusal, «причинный ответ невозможен на этих данных», rather than simulate an answer.

## 3. Input
Proposed treatment (X) and outcome (Y); population; timeline; available data (observational / experimental / qualitative only); cost of error; feasible tests.

## 4. Steps
1. **Causal diagram.** Specify the treatment, outcome, population, and time window. Draw the proposed path X → Y.
2. **Competing explanations.** At least 3 alternatives explaining why X and Y occur together: reverse causality (Y → X), confounding (Z → X and Z → Y), chance, sample selection.
3. **Separate confounders and mediators.** Confounders (affect both X and Y: Z → X, Z → Y) and mediators (on the path X → M → Y) require different treatment: control for confounders; do not blindly “control” for mediators (this can block the mechanism).
4. **Counterfactual question.** «Что было бы с Y, если бы X не произошло при прочих равных?» is the benchmark for assessing any data.
5. **Assess available testing strategies.** Feasible options include a randomized test (A/B), natural experiment, before/after with a control, regression discontinuity, and qualitative triangulation. State honestly what the owner actually has or can implement.
6. **Sensitivity to assumption violations.** For the selected strategy, identify what breaks when assumptions fail (no interchange between groups, treatment diffusion, data loss).
7. **Limits of observational conclusions.** With observational data, the result = inference limits + a design for the required test, NOT a claim that X causes Y. «Данные согласуются с X → Y, но смешивание не исключено; проверка: A/B на 2 неделях, метрика Z».
8. **Do not invent precise probabilities.** Label probabilities without data as estimates/assumptions, with a range and rationale.

## 5. Output format
Causal diagram (text/ASCII); competing explanations with an assessment of each; separate confounders and mediators; counterfactual question; available testing strategies with an assessment of each; bounded conclusion: «согласуется / не согласуется / неопределённо» + test design; sensitivity to violations.

## 6. Quality checks
- ≥3 competing explanations, each assessed.
- Confounders are not called mediators or vice versa.
- Observational results are not presented as causal.
- The test design specifies design, metric, period, and expected signal.
- Probabilities are absent or include a range and rationale.

## 7. Stop criterion
Diagram built; alternatives assessed; testing strategy selected and designed; inference limits stated. Further data searches do not change the diagram's structure (saturation), or the limit is exhausted (record the gap).

## 8. Limitations and common mistakes
- Correlation presented as causation.
- Complaint frequency declared a cause of churn (classic example: signal ≠ cause).
- A mediator is controlled for and the effect disappears, although it was the mechanism.
- Only one explanation, without alternatives.
- An “average effect” without heterogeneity (who benefits, who is harmed).
- Invented probabilities.
- Observational data converted into an unqualified claim.
- Promising to prove causality without an experiment.

## 9. Correct application example

Educational illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Вопрос: «поможет ли новая онбординг-анимация сократить время до первой ценности?». Схема: анимация → понятность → время до ценности. Конкурирующие: (1) новые пользователи и так быстрее осваивают (селекция), (2) быстрый онбординг был до анимации (обратная причинность), (3) анимацию дали в период сезонного трафика (смешивание). Смешивающие: источник трафика, устройство; посредник: понятность - его не контролируем в анализе времени. Контрфактический: «время до ценности у тех же пользователей без анимации». Доступная проверка: A/B 50/50 на 2 недели, метрика - медиана времени до первого опубликованного ролика. Вывод до проверки: «данные согласуются с гипотезой, причинность не установлена; критерий: −15% медианы при p<0.05».

## 10. Incorrect application example
«После запуска анимации retention вырос на 8% - анимация работает». Нет альтернатив (сезонность, параллельная рассылка), нет смешивающих, до-после без контроля выдано за причинность, гетерогенность не проверена, вероятности будущих эффектов взяты «из опыта». Нарушено: пп. 2, 4, 5, 7, 8.
