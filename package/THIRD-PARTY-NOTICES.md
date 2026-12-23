# Уведомления о происхождении и правах

Общая OSS-лицензия комплекту не назначена. Владелец разрешил публичную передачу и использование только собственных локальных материалов и дополнений; чужие права, условия и неизвестное авторство этим не затрагиваются. Полные тексты лицензий и их SHA перечислены в `legal/LICENSE-SOURCES.md`; машинная карта без личных путей — `legal/rights-inventory.json`.

## 1. Superpowers

Компоненты: `requesting-code-review`, `systematic-debugging`, `test-driven-development`, `verification-before-completion`, `writing-plans`.

Источник: `obra/superpowers`, дерево `22f0b463e7a5e579904dd6211a520321035526f7`. Полный MIT: `legal/MIT-superpowers.txt`, copyright (c) 2025 Jesse Vincent. Комплектные редакции содержат отмеченные локальные адаптации; исходная часть остаётся под MIT, принадлежащие владельцу дополнения покрыты отдельным ограниченным по объекту разрешением владельца.

## 2. Hermes Agent и первичные авторы портов

Компоненты: `architecture-diagram`, `baoyu-infographic`, `claude-design`, `dogfood`, `grounded-citations`, `weekly-review-planning`.

Срез Hermes: дерево `a5f20c5c04d52dd92a55c01e58dcc004896b52c2`; полный MIT Hermes: `legal/MIT-nous-research.txt`, copyright (c) 2025 Nous Research. Сохраняются указания Cocoon AI, 宝玉/Jim Liu, BadTechBandit, Teknium/Hermes Agent и Ben Barclay/Hermes Agent.

Для первичных источников дополнительно вложены: Cocoon AI MIT из commit `4b9087d55268c79a935105439dbcd37b630fc3f3` (`legal/LICENSE-cocoon-architecture-diagram.txt`) и Jim Liu MIT из commit `ca703c2d7c2c4399a1dc0cf82224f8551e05a96d` (`legal/LICENSE-baoyu-skills.txt`). Корневой `NOTICE` по каждому точному commit вернул HTTP 404; это фиксирует отсутствие именно такого файла, но не отменяет LICENSE/copyright.

## 3. Product on Purpose PM Skills

Компоненты: `define-hypothesis`, `define-problem-statement`, `deliver-acceptance-criteria`, `deliver-edge-cases`, `deliver-launch-checklist`, `deliver-prd`, `deliver-release-notes`, `develop-adr`, `develop-solution-brief`, `discover-competitive-analysis`, `discover-interview-synthesis`, `foundation-prioritized-action-plan`, `measure-instrumentation-spec`, `tool-design-sprint-prototype-plan`, `tool-design-sprint-test-and-score`.

Источник: `product-on-purpose/pm-skills`, commit `1cef1a9eae10017389863d51e289e0ae41e17fcb`. Полный Apache-2.0 с copyright 2026 Jonathan Prisant: `legal/LICENSE-pm-skills-Apache-2.0.txt`. Корневой `NOTICE` на этом commit: HTTP 404. Комплектные PROVENANCE и этот документ обозначают изменения/адаптацию; copyright и attribution сохраняются.

## 4. Everything Claude Code

Компоненты: `growth-log-pattern` (адаптация `growth-log`), `production-audit`, `verification-loop`.

Источник: `affaan-m/everything-claude-code`, commit `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b`. Полный MIT, copyright (c) 2026 Affaan Mustafa: `legal/LICENSE-everything-claude-code.txt`. Корневой `NOTICE`: HTTP 404. Нужные upstream SKILL повторно получены по commit; SHA: growth-log `1cfaf2a0...`, production-audit `3ab3dd8a...`, verification-loop `9ee288d4...`. Локальные редакции не выдаются за неизменные upstream.

## 5. Anthropic knowledge-work-plugins

Компонент: `documentation`.

Источник: commit `e050c2ec856373787143d7057663a6ebd1277df3`, путь `engineering/skills/documentation/SKILL.md`, SHA-256 `1d469418f786a05be83d2a05f04d68788aeed584d13863a650f5ad73c6c4cf50`. Полный корневой файл: `legal/LICENSE-anthropic-knowledge-work-plugins.txt`; его SHA-256 `a6946284993aeec75c7d75906064b66210c46051e562077efb30eb6dcfe72e26`. Файл сохранён без исправления, включая необычный хвост после Apache-2.0. Корневой `NOTICE`: HTTP 404.

## 6. Wondel skills

Компонент: `good-strategy-bad-strategy`.

Источник: `wondelai/skills`, commit `c172996495bed0fcd26896a9416b2093fd7073f0`. Полный MIT, copyright (c) 2025 Wondel.ai sp. z o.o.: `legal/LICENSE-wondelai-skills.txt`. Корневой `NOTICE`: HTTP 404.

## 7. Локальные авторские редакции

Компоненты: `project-orchestrator`, `agent-fanout-research`, `content-delivery`, `data-charts`, `lesson-card`, `lesson-marker`, `orchestrator-file-tools`, `project-handoff`, `requirements-intake`, `research`, `research-digest`.

Для материалов и дополнений, права на которые принадлежат владельцу, действует его явное решение 08.11.2026: публичная передача и использование разрешены без назначения общей OSS-лицензии. Это решение не доказывает авторство спорных частей и не применяется к материалам иных правообладателей. Ранее явно объявленные лицензии сторонних частей сохраняются.

## 8. Developer Tools

`check_scenarios.py`, `context_weight.py`, `project_check.py`, `rule_duplicates.py`, `template_update.py` входят в `orchestrator-file-tools`. Авторские metadata Stephan Kostyrkin, Hermes Agent сохранены. Применимость разрешения владельца ограничена принадлежащими ему материалами; сведения об адресных проверках находятся в docs/developer-checks.json. В тот же каталог перенесён review_run.py из project-orchestrator 0.4.9 с сохранением исходных байтов и применимых условий.

## Дополнение 0.4.4: оригинальные методы

`orchestrator-editorial` и `orchestrator-marketing` написаны для выпуска 0.4.4. В них нет перенесённого стороннего текста или кода; новых внешних лицензий нет. Общая OSS-лицензия на комплект не назначалась; применяются условия DISTRIBUTION-TERMS.md.
