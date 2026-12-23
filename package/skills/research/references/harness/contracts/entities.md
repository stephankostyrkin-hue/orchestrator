# Harness entities (contracts/entities.md)

All registries use JSONL (one record = one line). Field names are English; human-readable values and user-facing messages must be Russian. Requirement levels: required (reject records missing the field) / optional. Review status, relationships between objects, and evidence quality are separate fields.

## run (runs/<id>/state.json)
| Field | Requirement | Values |
|---|---|---|
| id | required | YYYYMMDD-slug string |
| task_ver | required | task specification version (integer) |
| mode | required | быстрый / полный / полный-контрольные-точки |
| method_plan | required | entry from router.md |
| stage | required | 1-13 in the SKILL.md cycle |
| approvals | required | list: what was approved, by whom (owner), when |
| branches | required | open/closed branches (question, status, result) |
| limits | required | action limit and remaining allowance |
| next_safe_step | required | next safe step after interruption |

## source (sources.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | src-N |
| url_or_path | required | address or path |
| type | required | веб / документ / репозиторий / форум / данные / интервью |
| origin | required | первичный / вторичный / перепечатка (+ origin_to for перепечатка) |
| author | optional | author/organization |
| published | optional | publication date (YYYY-MM-DD or year) |
| accessed | required | access date |
| version | optional | material version (release, revision) |
| constraints | optional | access/use restrictions |

## evidence (evidence.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | ev-N |
| source_id | required | reference to source |
| locator | required | precise locator (URL+fragment / path+lines / time) |
| quote_or_obs | required | quote or observation description |
| method | required | how obtained (web_search / чтение / инструмент) |
| direction | required | поддерживает / опровергает / нейтрально |
| claim_id | optional | related claim |

## claim (claims.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | cl-N |
| text | required | claim |
| status | required | подтверждено / противоречиво / не подтверждено / опровергнуто |
| significance | required | высокая / средняя / низкая |
| confidence | optional | высокая / средняя / низкая / недостаточно данных + reason |

## candidate (candidates.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | cand-N |
| name | required | name |
| category | required | облако / open source / гибрид / ручной / самодельный / региональный |
| family | optional | term family used to find it |
| relation_type | optional | дубль / форк / перепечатка / нет |
| relation_to | optional | related candidate's id |
| fields | required | characteristics (license, price, platform, language, release) |
| status | required | зарегистрирован / изучается / испытать / принять / отложить / исключён |
| check_depth | required | полная / вторичные источники / регистрация |
| exclusion_reason | required when status is исключён | confirmed mismatch + locator |
| data_date | required | data date |

## hypothesis (hypotheses.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | hyp-N |
| type | required | механизм / причина / связь / прогноз |
| observations | required | basis (ev-/cl- references) |
| testable_consequence | required | testable consequence |
| test_method | optional | verification method |
| status | required | выдвинута / проверяется / подтверждена / опровергнута / неопределённо |
| impact | required | impact on the conclusion (высокое/среднее/низкое) |

## search_action (search_actions.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | sa-N |
| query | required | verbatim query |
| channel | required | channel (веб-поиск, база, GitHub, форум...) |
| date | required | date |
| result | required | findings (count, src-/cand- references) |
| new_info | required | new information: да/нет + what |

## issue (issues.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | iss-N |
| kind | required | пробел / противоречие / недоступность |
| description | required | specifics |
| impact | required | impact on conclusions |
| status | required | открыт / закрыт / принят как ограничение |
| check_method | optional | how to verify/close |

## branch (in state.branches)
| Field | Requirement | Values |
|---|---|---|
| id | required | br-N |
| question | required | branch question |
| status | required | открыт / закрыт / заблокирован |
| result | required on closure | result with reason |

## extraction (extractions.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | ex-N |
| source_id | required | source |
| source_version | optional | material version |
| coverage | required | questions covered |
| extracted | required | extracted information (design, sample, numbers with denominators) |

## conclusion (conclusions.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | con-N |
| text | required | conclusion |
| basis | required | supporting grounds (ev-/cl- references) |
| alternatives | required | alternative explanation |
| confidence | required | level + reason |
| revisit_when | required | condition for reconsideration |

## recommendation (recommendations.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | rec-N |
| group | required | group (e.g.: основной путь / запасной / наблюдать) |
| level | required | условная (by scenario) |
| action | required | action |
| priority_reason | required | reason for this priority |
| applicability | required | when applicable / inapplicable |
| links | required | links to conclusions |
| conflicts | optional | incompatibilities with other recommendations |
| revisit_when | required | condition for reconsideration |

## change (core/versions/changes.jsonl)
| Field | Requirement | Values |
|---|---|---|
| id | required | ch-N |
| note | required | feedback |
| defect_class | required | defect class |
| version | required | rule version |
| test | required | how verified |
| before_after | required | comparison of old and new versions |
| rollback | required | how to roll back |

## Relationships
source → evidence → claim → conclusion → recommendation; candidate → evidence (checks); hypothesis → evidence; search_action → source/candidate; issue → anything (impact); extraction → source. IDs are stable: do not rename records; append corrections as new lines referencing the old record.
