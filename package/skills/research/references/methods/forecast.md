# forecast.md - forecasting and scenarios

Loaded at the router's discretion. General rules are inherited from core/POLICY.md and SKILL.md. Use the project’s primary language for user-facing messages. If no language is saved, select it from the user’s first message and confirm it in the first reply.

## 1. When to use
- «Что будет с рынком / технологией / ценами через N лет».
- Decisions that depend on the future state of the world (technology choices, time investments).
- Identifying weak signals and indicators for updating a forecast.

## 2. When not to use
- Causal questions («почему растёт»): causal.
- Strategic responses to scenarios: strategy (forecast provides scenarios; strategy provides decisions).
- Describing the current state: mapping/review.
- An exact number is required without data: refuse honestly; do not invent probabilities.

## 3. Input
Forecast subject and horizon; historical baseline period (what is already known about the subject's past); available sources (trends, reports, historical analogues); cost of error; required format (ranges / scenarios / indicators).

## 4. Steps
1. **Base rates and historical analogues.** How often similar events occurred previously (market-leader turnover, technology lifespans, price cycles). Use a historical baseline from a review/evidence run; do not invent it.
2. **Drivers and weak signals.** Driving factors (demographics, regulation, technology, economics) and weak signals (isolated events, precursors). Source each one.
3. **Key uncertainties.** 2-4 variables that determine the subject's future, each with a range and the source of uncertainty.
4. **Ranges and scenarios.** A forecast is a range with assumptions. Provide 2-4 scenarios differing in ASSUMPTIONS, not tone: not «оптимистичный/пессимистичный», but «если регулирование ужесточится» / «если open source догонит». Each scenario: assumptions → consequences → indicators.
5. **Update indicators.** Observable events that trigger forecast revision (what to monitor and how often).
6. **Separate labels.** Always label and distinguish forecast (grounded estimate of the future) / scenario (conditional future) / possibility (what could happen) / speculation (ungrounded).
7. **Do not invent probabilities.** No probabilities without data; use a range and qualitative strength of support instead of a number.

## 5. Output format
Base rates with sources; table of drivers and weak signals; key uncertainties; scenarios: name | assumptions | consequences | indicators | label (прогноз/сценарий/возможность/спекуляция). Assess forecast quality by whether testable events occur, not by persuasive wording: include testable events with dates in the final output.

## 6. Quality checks
- Scenarios differ in assumptions, not tone.
- Every variable has a range; every scenario has indicators.
- Probabilities are not invented (no «70% вероятности» without a baseline).
- Base rates have sources.
- Apply the labels прогноз/сценарий/возможность/спекуляция.
- Include testable events with dates for later quality assessment.

## 7. Stop criterion
Key uncertainties identified; scenarios based on assumptions; indicators observable; base rates sourced; new searches do not change the set of uncertainties (saturation), or the limit is exhausted.

## 8. Limitations and common mistakes
- One certain future (a single trajectory without a range).
- «хороший/плохой» scenarios instead of different assumptions.
- Invented probabilities («с вероятностью 80%...» without data).
- No indicators: the forecast is never revised.
- An unrepresentative historical analogue (wrong scale).
- Mixing forecasts, scenarios, and speculation in one text.
- Treating persuasive wording as forecast quality.

## 9. Correct application example

Educational illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Вопрос: «рынок облачной генерации видео через 2 года». Базовые частоты: за 2024-2026 лидер топ-таблиц менялся ~каждые 3-6 мес (источники: смены лидеров лидербордов, даты релизов). Ключевые неопределённости: (1) доступность в регионе заказчика, (2) судьба open source на потребительских машинах, (3) ценовые войны облаков. Сценарии: «регулирование фрагментирует рынок» (предпосылка: расширение блокировок; индикаторы: новые ограничения оплат), «open source догоняет на 16 ГБ» (индикаторы: релизы, запуски на Apple Silicon), «ценовая война» (индикаторы: снижения цен лидеров). Пометки: сценарии; конкретные даты цен - прогноз с диапазоном. Проверяемое событие: «цена секунды 720p у лидера <$0.05 к 09.2027 - да/нет».

## 10. Incorrect application example
«Через два года рынок вырастет на 300%, ИИ заменит монтажёров, с вероятностью 75% лидером будет X». Одна линия без диапазона, вероятность из воздуха, сценарии по тону, аналоги не приведены, индикаторов нет, текст убедительный - и непроверяемый. Нарушено: пп. 4, 5, 6.
