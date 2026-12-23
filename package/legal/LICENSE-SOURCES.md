# Источники лицензионных документов

Этот каталог не назначает общую лицензию комплекту. Полные тексты сохранены без редактирования из указанных ревизий; SHA-256 относится к вложенному файлу.

| Компонент/источник | Ревизия | Вложенный файл | SHA-256 | Корневой NOTICE |
|---|---|---|---|---|
| Superpowers (`obra/superpowers`) | tree `22f0b463e7a5e579904dd6211a520321035526f7` | `MIT-superpowers.txt` | `a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400` | в сохранённом срезе отдельный NOTICE не заявлен |
| Hermes Agent (`NousResearch/hermes-agent`) | tree `a5f20c5c04d52dd92a55c01e58dcc004896b52c2` | `MIT-nous-research.txt` | полный сохранённый upstream-текст; контрольный SHA учитывается упаковочным манифестом | в сохранённом срезе отдельный NOTICE не заявлен |
| Product on Purpose PM Skills | commit `1cef1a9eae10017389863d51e289e0ae41e17fcb` | `LICENSE-pm-skills-Apache-2.0.txt` | `e5fe46f4634972731b752114e9992023e95e89e37c11713fdbee92dbc5141e85` | точный GET `/NOTICE`: HTTP 404 |
| Wondel skills | commit `c172996495bed0fcd26896a9416b2093fd7073f0` | `LICENSE-wondelai-skills.txt` | `87c3c90f9e673a76b8ca81049b8fe30996b910a7a80140c3ed57a2ee922d2579` | точный GET `/NOTICE`: HTTP 404 |
| Everything Claude Code | commit `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b` | `LICENSE-everything-claude-code.txt` | `326146379f01bb137c0a5d3c54770c1aa31076705c8b88a7f6b26a460f6221b2` | точный GET `/NOTICE`: HTTP 404 |
| Anthropic knowledge-work-plugins | commit `e050c2ec856373787143d7057663a6ebd1277df3` | `LICENSE-anthropic-knowledge-work-plugins.txt` | `a6946284993aeec75c7d75906064b66210c46051e562077efb30eb6dcfe72e26` | точный GET `/NOTICE`: HTTP 404 |
| Cocoon AI architecture diagram | commit `4b9087d55268c79a935105439dbcd37b630fc3f3` | `LICENSE-cocoon-architecture-diagram.txt` | `b9c8cd280ba143d733a73491e5bfa418f4b98a74d7700b81344a0981613126a1` | точный GET `/NOTICE`: HTTP 404 |
| Jim Liu baoyu-skills | commit `ca703c2d7c2c4399a1dc0cf82224f8551e05a96d` | `LICENSE-baoyu-skills.txt` | `601839401f6ce68b7a8aec0f7ba247ab8ef0848113378220bec4b2615cc84ee7` | точный GET `/NOTICE`: HTTP 404 |

Особенность источника Anthropic сохранена буквально: после полного стандартного текста Apache-2.0 в корневом `LICENSE` присутствует посторонний хвост, начинающийся `Syntax-file, code seperations...`. Он не был молча удалён или исправлен; вложенный SHA совпадает с точным raw-файлом указанного commit.

Проверка нужных upstream SKILL по commit подтвердила ранее сохранённые байтовые SHA: ECC growth-log `1cfaf2...`, ECC production-audit `3ab3dd...`, ECC verification-loop `9ee288...`, Anthropic documentation `1d4694...`, Cocoon architecture-diagram `a8dc11...`, Baoyu infographic `c65cb4...`. Локальные редакции при несовпадении остаются обозначенными как adaptations, а не неизменный upstream.