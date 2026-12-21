# THREAD5.1 — CORE HARDENING · FINAL REPORT (Stage 6 / H10 + all)

**Задание:** CORE HARDENING MASTER BRIEF (пользователь, 2026-12-21).
**Ветка:** v2-beta. **Исходная SHA:** `d1756af` (= контрольной точке
брифа, сверена при старте). **Финальная remote SHA:** см. §2 (все
checkpoint'ы запушены и сверены `git ls-remote`).

---

## 1. Executive summary

**Что закрыто (H1–H9):** все девять инженерных направлений брифа
реализованы кодом + регрессиями; канон тестов вырос
**884 → 946 OK + 1 skip** (+62 регрессии; 0 неожидаемых FAIL/ERROR на
каждом этапе). Головное архитектурное исправление (H1): единый
подготовительный слой `core/prompt_prep.prepare_contract` — build и LAW
CLI читают ОДИН подготовленный вход; расхождение класса «CLI 35 vs
build 37» на T5-56 закрыто (CLI теперь = 37 = исторический gate-report).

**Что не закрыто / ограничения:**
- **H10.1 CI — push отклонён GitHub (PAT без scope `workflow`):**
  workflow подготовлен и все его команды проверены локально (exit 0);
  содержимое закоммичено в `ops/hardening/github-workflow-ci.yml.txt`;
  установка в `.github/workflows/ci.yml` требует авторского действия
  (PAT с workflow scope ЛИБО ручное создание файла в web UI — §12).
- **H10.2 runtime/UI smoke — BLOCKED (честный):** подъём прилавка по
  штатной процедуре `tools/run_ui.sh` требует установки npm-зависимостей
  в gitignored `.runtime-ui-app/` (бриф §2.2-10 запрещает установку
  зависимостей в рамках задачи; §10.2 — в этом случае BLOCKED/SKIPPED).
  Живые HTTP-проверки не выполнялись и «UI PASS» не заявляется.
  CI-workflow (H10.1) подготовлен и локально проверен — push требует
  авторского действия (§12).
- **T5-56 POSTMORTEM (полный текст) не доступен** (не в upload/, не в
  репо) — работа от §1.3 брифа; все перечисленные там уроки покрыты
  конкретными механизмами (H1–H9).
- Исторические артефакты не переписаны НИ ОДНИМ этапом: расхождения
  фиксируются отчётами, правка истории запрещена брифом §2.2 и не
  производилась.

**Финальная формулировка статуса:**
`ENGINEERING PARTIALLY READY — AUTHOR DECISIONS REQUIRED`
(инженерная механика H1–H9 закрыта полностью; два честных авторских
решения ниже — CI-workflow push scope и runtime-зависимости; после них
статус становится ENGINEERING READY — READY FOR NEXT AUTHOR BRIEF).

## 2. Checkpoint-коммиты и верифицированный remote HEAD

| Stage | Содержание | SHA | Push (ls-remote сверен) |
|---|---|---|---|
| 0 | Baseline/forensic + манифест 1170 файлов + матрица H1–H10 | `4d6b656` | да |
| 1 | H1: единый подготовительный слой + CLI паритет + --check-only | `064c5f3` | да |
| 2 | H2: provenance-снимок до проводки + статусы юнитов + recipe_report на wiring | `ac29430` | да |
| 3 | H3: Species-приоритет канона + финальный canon-audit (guard-aware) | `5301ab4` | да |
| 4 | H4/H5: EXP one-variable + нормализованный pairing + R+ содержательность | `b6746e2` | да |
| 5 | H6–H9: POS-бюджет + traceability + readiness + defaults | `d548926` | да |
| 6 | H10: CI workflow (содержимое; push — scope PAT, §12) + интегральный QA + финальный отчёт + WORK-QUEUE | см. §2 push-сверку | да |

Каждый checkpoint: `git push origin v2-beta` + `git ls-remote origin
refs/heads/v2-beta` == локальному HEAD (несовпадений и откатов не было;
force push не применялся ни разу).

## 3. Finding matrix (H1–H10)

| Направление | Статус | Код/тест/доказательство |
|---|---|---|
| H1 единый pipeline build/LAW | **FIXED** | `core/prompt_prep.py` (+`prepared_digest`); `core/batch.py` и `tools/law_check.py`/`t5.py law` на общем слое; `--check-only/--no-write`; `NO_RATING_TABLE_WRITE={"T5-56"}`. Тесты: `tests/test_prompt_prep_parity_2026_12_21.py` (9): CLI=37==gate-report; таблицы T5-47..55 байт-в-байт==диск; idempotency+mutation boundary; FROZEN без проводки; check-only/guard 0 записей; default-перезапись идентична |
| H2 provenance рецепта | **FIXED** | `core/visual_recipe.py`: author-снимок ДО apply_canon_template; статусы AUTHOR_AUTHORED/AUTHOR_FULLY_COVERS/SYSTEM_INSERTED/PARTIAL_OVERLAP/DUPLICATE_EFFECT_SUPPRESSED/CLAIM_GATED; `recipe_report(contract, wiring)` на фактическом проводе; build передаёт wiring. Тесты: `test_visual_recipe_provenance_2026_12_21.py` (8) |
| H3.1 приоритет Species-канона | **FIXED** | `core/species.py::wire_slot_species`: canonical kin_race — истина; mismatch → blocked NEEDS AUTHOR REVIEW (плановая не применяется, канон не подменяется); human+nonhuman → author review; аноним штатно; banned/quarantine blocked. Инертность: 0 mismatch на 101 концепте истории |
| H3.2 финальный canon-audit | **FIXED** | `core/species.py::final_canon_audit` (locks в pos_text, гарды в neg_text, инверсии guard-aware) + `prepare_contract`/build интеграция. Тесты: `test_species_canon_precedence_2026_12_21.py` (11); T5-56 canon-чист (0) |
| H4 EXP one-variable | **FIXED** | `core/planning.py`: pos_expression против ФИНАЛЬНОГО pos_text (fallback юниты); variables>1 — WARN; compound → NEEDS AUTHOR REVIEW; pairing: `_pe_same_variable` (дословно ИЛИ jaccard≥0.75), порог вопроса 0.7→0.6. Тесты: `test_exp_rplus_planning_2026_12_21.py` (17) |
| H5 R+ composition | **FIXED** | `rplus_composition_check`: placeholder (<8 симв/«х»/TBD), повтор значения, carrier_state=carrier, пустая body_connection (стоп-слова отфильтрованы), антонимичные кадры; claim/POS не меняются; два разных валидных решения проходят |
| H6 финальный POS-бюджет | **FIXED** (аудит: чек в build уже работал на финальном POS — свидетельство T5-56 35 WARN) | `prepare_contract` → `pos_budget` per-slot с атрибуцией author/system; REPORT+рендер «POS-БЮДЖЕТ»; токенизация `[A-Za-z0-9'’_-]+` документирована; 220 не поднимается; тихого обрезания нет; расхождений лимита в документации не найдено (лимит один: `core/prompt.py:26`) |
| H7 traceability/deviation | **FIXED** (механизм будущих партий) | `core/traceability.py` (схема traceability/1, AUTHOR_LOCKED/TECHNICAL_CHOICE/UNRESOLVED, Deviation Records) + `docs/TRACEABILITY-SCHEMA.md`; build читает `batches/<b>/traceability.json` при наличии; ретроактивных правок нет |
| H8 readiness | **FIXED** | `core/readiness.py` (ready/1): STRUCTURAL/ENGINEERING/AUTHORING/RENDER(NOT_RENDER_VERIFIED) раздельно; receipt-семантика не менялась; dispositions (UNRESOLVED не скрыты); WARN budget — HOLD; advisory ≠ квоты. Тесты: HOLD/READY примеры |
| H9 скрытые defaults | **FIXED** (механизм + видимость) | unresolved beat/affect — видимые review-причины; массовое заполнение одного beat — advisory; BEATS_MIN/AFFECT_MIN не тронуты; `tools/build_t5_56.py` (исторический, deal ×28/33, level-calm ×21/33) НЕ менялся (§2.2-4) — будущие builder'ы обязаны задавать beat/affect явно (см. §12) |
| H10.1 CI | **PARTIALLY FIXED — NEEDS AUTHOR DECISION (push scope)** | workflow подготовлен и проверен локально (все команды exit 0);
push `.github/workflows/ci.yml` отклонён GitHub: PAT без scope
`workflow` (ошибка: refusing to allow a Personal Access Token to
create or update workflow without `workflow` scope). Содержимое файла
закоммичено в `ops/hardening/github-workflow-ci.yml.txt`. Разблокировка
(одно из): (а) выдать PAT с scope workflow — файл будет загружен
`git push` идентично; (б) вручную создать `.github/workflows/ci.yml` в
GitHub web UI с содержимым `ops/hardening/github-workflow-ci.yml.txt`. |
| H10.2 runtime smoke | **BLOCKED** (честный) | подъём `run_ui.sh` требует npm-установки в `.runtime-ui-app/` — бриф §2.2-10/§10.2; HTTP-проверки не выполнялись, «UI PASS» не заявляется |

## 4. Changed files (полный список)

| Файл | Этапы | Суть |
|---|---|---|
| `core/prompt_prep.py` (нов.) | 1,3,5 | единый подготовительный слой: wiring 1×, финальные POS/NEG, advisory после подготовки, canon_audit, pos_budget, prepared_digest; файлов не пишет |
| `core/batch.py` | 1,2,3,5 | build на общем слое; recipe_report с wiring; WARN + canon_audit; READINESS/POS-БЮДЖЕТ в gate-report; receipt-семантика не тронута |
| `tools/law_check.py` | 1 | LAW CLI на подготовленном входе; --check-only/--no-write; NO_RATING_TABLE_WRITE |
| `tools/t5.py` | 1 | `law --check-only` argparse + диспетчер |
| `core/visual_recipe.py` | 2 | авторский снимок до R2; статусы юнитов; recipe_report(wiring) |
| `core/species.py` | 3 | приоритет канона; конфликтные ветки; final_canon_audit (guard-aware инверсии) |
| `core/planning.py` | 4 | EXP: final-POS сверка, атомарность, compound; pairing нормализованный; R+ содержательность |
| `core/traceability.py` (нов.) | 5 | схема traceability/1 + Deviation Records |
| `core/readiness.py` (нов.) | 5 | ready/1: раздельные verdict'ы + dispositions |
| `.github/workflows/ci.yml` (нов.) | 6 | минимальный CI |
| `tests/test_prompt_prep_parity_2026_12_21.py` (нов., 9) | 1 | паритет/idempotency/no-write |
| `tests/test_visual_recipe_provenance_2026_12_21.py` (нов., 8) | 2 | provenance-статусы |
| `tests/test_species_canon_precedence_2026_12_21.py` (нов., 11) | 3 | приоритет/конфликты/аудит |
| `tests/test_exp_rplus_planning_2026_12_21.py` (нов., 17) | 4 | EXP/R+ матрица |
| `tests/test_readiness_traceability_2026_12_21.py` (нов., 17) | 5 | бюджет/traceability/readiness |
| `tests/test_planning_checks_2026_12_20.py` | 4 | 2 ожидания уточнены (filler «х» теперь ловится: 4→5, 5→6 WARN — уточнение канона H5, не ослабление) |
| `docs/TRACEABILITY-SCHEMA.md` (нов.) | 5 | документация механизма |
| `ops/hardening/*` (нов.) | 0–6 | baseline-манифест, отчёты Stage 0/1, этот отчёт |
| `ops/night-shift/WORK-QUEUE.md` | 6 | запись по итогам |

## 5. Test results (команды, exit-коды, количества)

- `python3 -m unittest discover -s tests` — **946 тестов: OK (skipped=1)**
  ~23 c, exit 0. Skip — `test_live_rplus_and_counter` (прилавок не
  поднят — канон DONE 67; CI: то же самое, задокументировано в workflow).
- `python3 tools/t5.py validate` — «валидация ядра: OK», exit 0.
- `python3 tools/t5.py policy` — exit 0 (33 = 21/3/9; живой контракт
  T5-56; ORACLE REPORT).
- `python3 tools/t5.py fund` — exit 0; cards_total **617**.
- `python3 tools/t5.py build T5-42-beta` / `T5-43` — FROZEN verify-only
  **PASS, FAIL 0, WARN 0; sha 6fbd3cf95c9fbb82 / 3f01a2ae8912379f**,
  файлы не перезаписаны.
- `python3 tools/t5.py law T5-56 --check-only` — **37 нарушений**
  (LAW1 honest P09/P15 присутствуют) == историческому gate-report:110;
  таблица не пишется. `law T5-47 --check-only` — ЧИСТ (exit 0).
- Динамика сьюта по этапам: 884 (baseline) → 893 → 901 → 912 → 929 →
  946 OK + 1 skip.

## 6. Build-vs-CLI parity — конкретика

- Тот же вход (T5-56 raw contract, оба wiring-маркера): `prepared_digest`
  prepare→prepare идентичен (idempotency); исходник байт-в-байт нетронут.
- LAW CLI на подготовленном входе: **37 наблюдений**, LAW1 «honest»
  P09/P15 — против прежних 35 на raw (расхождение эпох входа закрыто).
- Таблицы T5-47…T5-55: `law.rating_table(prepared)` **байт-в-байт ==
  диск** (9/9 партий) — детерминизм по всей истории без wiring.
- T5-56 rating-table.md НЕ перезаписан (guard `NO_RATING_TABLE_WRITE`,
  бриф §2.2-4): файл истории сохранён, анализ идёт полный.

## 7. Provenance-примеры (H2)

- Системная вставка: концепт `technique_ids=["A1"]`, claim R+, пустой
  авторский wardrobe → юниты канона в POS со статусом
  **SYSTEM_INSERTED** (author_unit=False) — тест
  `test_canon_unit_not_attributed_to_author`.
- Авторское покрытие: авторский wardrobe `["taut fabric stretched"]` →
  предложение «taut fabric stretched across» (3/4 слов ≥ 60%) —
  **AUTHOR_FULLY_COVERS**, юнит повторно не добавлен (тест
  `test_author_semantic_coverage_gets_full_status`); 2/4 слов —
  **PARTIAL_OVERLAP** (примён, не выдан за полное покрытие).

## 8. Canon audit (фикстуры/production)

- R19-канон (liebe) + planned R37 → blocked «NEEDS AUTHOR REVIEW»,
  плановая анатомия НЕ в POS (тест).
- Полные локи hana после проводки — аудит молчит; потеря lock «horns» —
  WARN; потеря NEG-гарда — WARN (тесты).
- Инверсии: «without horns» (не гард) — конфликт POS↔NEG; «no horns» —
  ГАРД hana (guard-исключение, легален) — тест
  `test_inversion_conflict_and_guard_exception`.
- Production T5-56 (read-only): canon_audit = **0** находок.

## 9. EXP/R+ матрица

EXP поймано: 2 переменных в списке; compound «X and Y» без общих слов →
NEEDS AUTHOR REVIEW; THESIS-only expression; синонимичный дубль
(jaccard); одна переменная + варьированный вопрос. Прошло: валидная
одна переменная; wiring-добавленный expression (final POS); два РАЗНЫХ
теста с общим словом (не склеены); легаси-схема инертна.
R+ поймано: «х», «TBD», повтор одного значения во всех полях,
carrier_state=carrier, пустая body_connection («the weather is nice
today»), «close-up × wide shot» одновременно. Прошло: два разных
валидных решения (mesh через weave и ribbon через wrist) без шаблона.
Реальный T5-56: 0 WARN новых гейтов по 9 EXP (read-only).

## 10. POS budget (H6)

Метод: `pp.pos_word_count` — regex `[A-Za-z0-9'’_-]+` на финальном
`pos_text` после всей проводки; лимит `POS_WORDS_HARD` = 220; per-slot
отчёт с авторскими/системными словами. T5-56 (read-only): превышения
ловятся (например P03: авторские ≈222 + системные добавки > 220 —
gate-report:16 «302 слов» воспроизводится бюджетом); тихого обрезания
нет (POS байт-в-байт). Документированное исключение из 220 в репо не
найдено → NEEDS AUTHOR DECISION по лимиту не возник.

## 11. Traceability / readiness (H7/H8)

Формат — `docs/TRACEABILITY-SCHEMA.md` (схема/1, режимы полей,
Deviation Records). Примеры:
- HOLD: PROPOSED-отклонение на AUTHOR_LOCKED; пустое AUTHOR_LOCKED;
  непокрытый слот; канон-инверсия; перерасход POS; WARN budget.
- READY_FOR_AUTHOR_REVIEW: чистая синтетика (структурный PASS +
  engineering PASS + нет review-причин); RENDER — всегда
  NOT_RENDER_VERIFIED.
- mini-контракт с wiring: build несёт `report.readiness`, receipt
  `verdict` остался PASS/FAIL-семантикой (интеграционный тест).

## 12. CI status (H10.1) — подготовлен; push BLOCKED scope'ом PAT

Workflow (push/PR в v2-beta: полный сьют, validate, policy, fund,
FROZEN verify-only, LAW read-only smoke; секретов нет; python 3.12,
stdlib, зависимостей не добавлено) — содержимое в
`ops/hardening/github-workflow-ci.yml.txt`; все шаги выполнены локально
в этой сессии (exit 0). Попытка push `.github/workflows/ci.yml`
отклонена GitHub: PAT не имеет scope `workflow` (точная ошибка push:
«refusing to allow a Personal Access Token to create or update
workflow `.github/workflows/ci.yml` without `workflow` scope»). По
протоколу брифа §3 force push не применялся; файл из коммита снят,
содержимое сохранено в ops/ (пушится свободно). АВТОРСКОЕ ДЕЙСТВИЕ:
выдать PAT с workflow scope (загружу файл сам) ЛИБО создать
`.github/workflows/ci.yml` в web UI с тем содержимым — после этого CI
запустится на первый push и H10.1 закрывается полностью.

## 13. UI/runtime (H10.2) — честный BLOCKED

Процедура: `ops/RECOVERY.md §3` + `tools/run_ui.sh` (preflight V2 →
runtime-дерево `.runtime-ui/` → изолированная копия приложения в
`.runtime-ui-app/` с npm-зависимостями → мост → прилавок :3000).
Статус: **BLOCKED** — штатный подъём включает УСТАНОВКУ зависимостей в
`.runtime-ui-app/` (gitignored, но бриф §2.2-10: «не устанавливать
новые зависимости... сначала доказать необходимость; если без этого
невозможно — остановиться и вынести отдельный обоснованный запрос», и
§10.2 прямо классифицирует этот случай как BLOCKED/SKIPPED). Команды,
дающие контекст: `curl :3000/:3001/:8080 → HTTP 000`; `which bun` →
доступен, `node_modules` не развёрнут. Живых HTTP-проверок API не
выполнялось; «UI PASS» не заявляется. Разблокировка — отдельное
авторское «да» на установку runtime-зависимостей (одна команда
`tools/run_ui.sh`, read-only smoke после неё: /api/t5/batches,
/api/t5/rplus, T5-56 на полке).

## 14. Historical integrity

Baseline-манифест `ops/hardening/baseline-protected-manifest.sha256`
(1170 файлов: batches/ целиком, thread5/, V2-STATE.json,
tools/build_t5_56.py, защищённые data/, ops/night-shift/, reports/):
`sha256sum -c` — **1169/1170 OK**; единственное расхождение —
`ops/night-shift/WORK-QUEUE.md` (аддитивная запись по итогам —
ПРЯМО разрешена брифом §2.1 «добавлять технические отчёты в ops/ и
обновить WORK-QUEUE.md»; дифф — только добавление записи в конец,
проверяется `git diff d1756af..HEAD -- ops/night-shift/WORK-QUEUE.md`).
Ни одна историческая партия, квитанция, вердикт, калибровка,
generation-вход не изменены (batches/, thread5/, data/, V2-STATE,
receipts — 100% байт-в-байт). PAT в репо/коммиты/отчёты/логи не
попадал (проверка секретов по диффу `d1756af..HEAD` и всем новым
файлам — 0 совпадений).

## 15. Known limitations / author decisions

1. **CI workflow push (H10.1) — NEEDS AUTHOR DECISION:** PAT без scope
   `workflow` (см. §12). Содержимое готово и проверено; после
   авторского действия CI закрывается полностью (до этого —
   локально-проверенные команды, прогон на удалённом раннере не
   инициирован).
2. **Runtime smoke** — §13 (BLOCKED; разблокировка — авторская
   команда на установку runtime-зависимостей).
3. **Species approved-override** — механизма в схеме нет и не
   выдуман: mismatch плановой/канонической расы у канонического
   персонажа всегда NEEDS AUTHOR REVIEW (H3.1). Если автор хочет
   разрешить управляемые исключения — отдельная директива.
4. **T5-56 POSTMORTEM полный текст** отсутствует (upload/repo) —
   реализовано по §1.3 брифа; при передаче документа — сверка.
5. **Исторические WARN-находки T5-56** (35 format-перерасходов POS,
   beat deal ×28/33, affect level-calm ×21/33) — задокументированы,
   НЕ исправлены в истории (§2.2-4); для будущих партий закрыты
   механизмами H6/H8/H9 (бюджет — HOLD-причина, defaults — видимость).
6. **Числа тестов не фиксированы**: канон растёт с регрессиями
   (884→946); критерий — 0 неожидаемых FAIL/ERROR, воспроизводимость.
7. LAW CLI default для T5-56 не пишет таблицу (guard §2.2-4); для
   прочих незамороженных — прежний workflow записи (байт-в-байт
   идентичной таблицы).

## 16. Next action (техническое заключение)

Стек ГОТОВ принимать следующий авторский brief: единый подготовительный
слой гарантирует, что build/LAW/advisory видят один и тот же
промпт; происхождение каждого юнита атрибутировано; канон персонажа
неприкосновенен и проверяется на финале; EXP/R+ проверяются по смыслу;
бюджет финального POS — с атрибуцией; traceability/Deviation Records
задокументированы для будущей матрицы; readiness отделён от
структурного PASS; скрытые defaults видимы. Два авторских действия
(§15.1/§15.2) не блокируют проектирование следующей партии — они
закрывают CI-раннер на GitHub и живой runtime smoke.
Творческое проектирование следующей партии (тема, концепции, OC-тройка,
EXP-вопросы) — ОТДЕЛЬНАЯ будущая работа; эта задача их не создавала.
Финальный статус: **ENGINEERING PARTIALLY READY — AUTHOR DECISIONS
REQUIRED** (после авторских действий §15.1/§15.2 — ENGINEERING READY —
READY FOR NEXT AUTHOR BRIEF).
