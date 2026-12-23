# tech.md - technology and due diligence

Loaded at the router's discretion. Inherits general rules from core/POLICY.md and SKILL.md. Write user-facing messages in the project’s primary language.

## 1. When to apply
- Selecting replaceable technology: scouting implementation approaches.
- Candidate due diligence: open source project, library, service, API.
- Assessing open projects: activity, maintenance, releases, license, lifecycle.
- For finalists: testing, migration, exit, worst-case scenario.

## 2. When not to apply
- Mapping what exists without due diligence → mapping (tech applies to finalists).
- Strategic question of where to play → strategy.
- Candidate economics → business.
- Reference fact about a technology → quick mode.

## 3. Input
Candidate(s) after mapping; mandatory constraints (commercial license, platform, access in the client's region, language); owner's criteria; cost of error; feasibility of local testing (whether a free sandbox run is possible).

## 4. Steps
1. **Scout implementation approaches, not brands.** Identify implementation classes for the task (cloud, open source self-host, hybrid, manual), then specific projects within each. Ask «как задачу делают», not «кто победил в рейтинге».
2. **Statuses: принять / испытать / изучить / отложить.** Give each candidate a status with a basis:
   - принять: verified to meet mandatory constraints and checked;
   - испытать: appears suitable; a test is planned;
   - изучить: insufficient data; deeper investigation needed;
   - отложить: confirmed failure to meet a mandatory constraint (with a locator).
   Record transition conditions (what must happen for «изучить» to become «испытать»).
3. **Assess open projects.** For each: activity (commits, PRs over 3-6 months), maintenance concentration (1 maintainer = bus-factor risk), issue response (response time, proportion closed), releases (frequency, latest), license (compatibility with the task), lifecycle stage (эксперимент / зрелый / архивные). Do not exclude a small stable project for infrequent commits; infrequent commits are normal for a small scope.
4. **Test finalists.** First select a testable claim and available free evidence: documentation supports a stated capability; a live demo or public release provides an observable result; your own run verifies the tested scope. Do not call reading a README a software test. A local run, including in an isolated folder, requires the owner's permission and the applicable security check; never execute discovered code blindly. Mark untested software operation «не испытано», even if documentation was read.
5. **Migration and exit.** For each finalist: how data and processes enter (migration) and how to leave (export, formats, lock-in factors).
6. **Worst-case scenario.** What happens if things fail: project dies, service shuts down, price rises. Provide a Plan B for each finalist.
7. **Synthesis.** Statuses with their bases; test results for tested candidates; an exit plan for every finalist.

## 4a. Method boundaries
tech does not choose for the owner: it provides statuses, tests, and transition conditions. Selection is step 11 of the SKILL.md cycle, on request.

## 4b. Targeted checks of an existing repository and public automation

Apply to collections of open tools, bots, and aggregators. In quick mode, perform only checks that change the recommendation; do not automatically add full maintenance analysis or local tests.

1. **Establish the canonical project.** Distinguish the original repository from namesakes, copies, and link directories. When reading GitHub directly, first fetch `https://api.github.com/repos/{owner}/{repo}`. Extract `default_branch`, `archived`, `license.spdx_id`, `pushed_at`, and the project address. Then read the README and license file through repository links; for a known filename, use `https://raw.githubusercontent.com/{owner}/{repo}/{default_branch}/{path}`. Do not guess the branch or treat a missing file under one name as an absent license.
2. **Use an official text source if extraction fails.** If the search tool finds a page but cannot extract its body, read the official API or raw file using an allowed HTTP tool. Minimal working Python path: `urllib.request.Request(url, headers={"User-Agent": "Hermes-readonly-research"})` → `urllib.request.urlopen(request, timeout=30)` → save response bytes and parse JSON or text. Save the final URL and reading time, not just the search snippet. See `grounded-citations` for citation and snapshot procedures; do not change the owner's settings to enable extraction.
3. **Check readiness requirements, not just features.** List required sources, output language, model access, persistent hosting location, delivery method, and manual maintenance. For schedules, look for evidence of activity, automatic disabling, delays, and external storage: these affect the promise «автоматически». Distinguish free code from possible model and server costs. A template's license does not establish the required platform's license.
4. **Check live public output if claimed.** For RSS/Atom, fetch the body and parse it with `xml.etree.ElementTree.fromstring`; check entries, publication dates, and links. For a public channel, check the time and content of a visible post. Put brief metadata and a few entries into context, not an entire multi-megabyte feed. HTTP 200 from a source directory does not prove an individual feed works. An author's live publication does not prove delivery by the owner's own bot.
5. **Make a conditional recommendation.** Match each owner topic to default sources, required connections, and gaps. Check whether the person receives a complete short digest or only a notification linking to long reports. Show stars and `pushed_at` only as dated signals: updates to generated reports do not prove code maintenance. Call a small starter a starter; do not present it as equivalent to a mature service merely to fill a table.

## 5. Output format
Candidate table: candidate | implementation class | status (принять/испытать/изучить/отложить) | status basis | license | activity | migration/exit | worst-case scenario. Report actual tests separately (what was run, what was observed). Mark untested items.

## 6. Quality checks
- Every candidate has a status with a basis and transition condition.
- License verified from the license page, not the words «open source» in a README.
- Discovered code was not executed without permission (policy section 9).
- Small stable projects were not excluded for infrequent commits.
- Finalists have an exit plan and worst-case scenario.
- Popularity alone is not a basis for selection.

## 7. Stopping criterion
Every mapped candidate has a status; finalists were tested or marked «не испытано» with a reason; migration/exit/worst-case scenario are documented; new data no longer changes statuses (saturation) or the limit is exhausted.

## 7a. Checks without installation
Distinguish free documentary checks (instructions, published benchmarks with methodology), observation of someone else's result (demo, public publication), and your own test (sandbox or isolated local run). The first two do not prove your own installation works. Code execution and data transfer require applicable permission, even without system installation. Policy prohibits paying for tests.

## 8. Limitations and common errors
- Selecting by popularity without an exit plan.
- Guessing the license (trusting a README's open source claim).
- Executing unverified repository code.
- Ignoring maintenance concentration (bus factor).
- Requiring recent commits from a small stable project.
- No worst-case scenario for a finalist.
- «Принять» without a test or basis.

## 9. Correct application example

Teaching illustration, not information about the recipient or a current verification of the named products, prices, or regional conditions.

Задача: выбор локального TTS для черновиков русского озвучивания. Карта дала: Kokoro-ru, Piper, Edge-tts (неофициальный). Разведка по способам: локальные движки против неофициальных API. Статусы: Kokoro-ru - «испытать» (Apache-2.0 базовой модели подтверждён по репо, WER-замер найден с методологией); Piper - «изучить» (проигрывает по WER, но лёгкость - плюс); Edge-tts - «отложить» (лицензия: неофициальный API, Microsoft может отрезать; issue #473 открыт с 08.04.2026 - локатор). Испытание Kokoro-ru: чтение документации и прослушивание демо - достаточно для черновиков, полноценный запуск - с разрешения владельца. Выход: веса и код локальны, лок-ина нет. Худший сценарий: порт заброшен - базовая модель Apache-2.0 остаётся, форк возможен.

## 10. Incorrect application example
«Взял топ GitHub по звёздам, MIT в README - значит надёжно». Звёзды вместо оценки поддержки, лицензия не сверена с файлом LICENSE, релизы и issues не смотрелись, план выхода отсутствует, «стабильный малый проект с редкими коммитами» исключён как «мёртвый». Нарушено: пп. 2, 3, 5, 6.
