# THREAD5.1 — CORE HARDENING · STAGE 0: BASELINE / FORENSIC CONFIRMATION

**Дата:** 2026-12-21 (вечер). **Ветка:** v2-beta. **Задание:** CORE
HARDENING MASTER BRIEF (пользователь, upload). **Тип:** engineering /
architecture / QA / delivery — БЕЗ создания новой партии, брифа, рендеров.

**Baseline:** локальный HEAD = `d1756afc95af51ad73159c8d36ac7325b8ed2cee`
= `git ls-remote origin refs/heads/v2-beta` (сверено живым fetch; рабочее
дерево чистое, `git status --short` — пусто). Контрольная точка брифа
совпадает — откатов не требуется. PAT для push выдан пользователем в чате;
в репозиторий/отчёты/коммиты не попадает (правило ночных смен
подтверждается здесь же).

**Baseline-манифест защищённых артефактов:**
`ops/hardening/baseline-protected-manifest.sha256` — 1170 файлов
(batches/ целиком, thread5/, V2-STATE.json, tools/build_t5_56.py,
защищённые data/ (characters, appearance-locks, species, signals,
negative-base, cast-policy, calibration, rplus-calibration, cast,
visual-foundation), ops/night-shift/, reports/). Метод сверки до/после:
`sha256sum -c` на Stage 6.

**T5-56 POSTMORTEM (полный документ с corrective protocol A–I): НЕ НАЙДЕН**
— отсутствует в upload/ (проверено: THREAD5.1-CORE-HARDENING-MASTER-BRIEF.md,
два брифа T5-56, RPLUS-author-calibration-decisions, thread-5.1-upload.zip,
Pasted Content = THREAD5.2a PHASE 1.1+2, не постмортем) и в репо (reports/
содержит только T5-53-RPLUS-ASSEMBLY-POSTMORTEM.md и T5-55-POSTMORTEM.md;
ночной аудит 2026-12-21 §11 фиксировал то же). Работаю от §1.3 брифа
(«Главные уже известные уроки T5-56») — они покрывают выводы постмортема,
необходимые этой задаче. Отсутствие полного документа — ограничение, не
блокер: ни один пункт H1–H10 не требует его буквального текста. Если
пользователь предоставит полный постмортем — сверю матрицу с ним.

---

## 1. Состояние базы (сверено живыми прогонами этого Stage 0)

| Проверка | Результат |
|---|---|
| `python3 -m unittest discover -s tests` | 884 теста — OK + 1 skip (~18 c); skip — test_live_rplus_and_counter (прилавок не поднят, канон DONE 67) |
| `python3 tools/t5.py validate` | валидация ядра: OK |
| `python3 tools/t5.py policy` | exit 0; 33 = 21/3/9; живой контракт T5-56; ORACLE REPORT |
| `python3 tools/t5.py fund` | exit 0; cards_total 617; mono_D3A02_share 0.609; legacy_never_used 255 |
| `.github/workflows/` | отсутствует (подтверждено) — CI добавляется на Stage 6 (H10) |
| UI runtime | HTTP 000 на :3000/:3001/:8080 — не поднят; smoke — Stage 6 по RECOVERY.md/run_ui.sh |

D1/D2/D3 ночи 2026-12-21 подтверждены закрытыми (коммиты `44f3381`,
`c70a058`, `89e48b2`, push верифицирован ночью) — повторно не чинятся.

## 2. Матрица findings: finding → текущий код → воспроизведение → план фикса → тесты → риск

### H1 — Два разных входа у одного закона (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `core/batch.py::build()` (строки ~98–184): для
  контрактов с `visual_recipe_apply`/`species_pos_wiring` (T5-56 — оба
  true) мутирует `slot["pos"]` через `vrmod.apply_proposals` /
  `spw.wire_slot_species`, собирает `pos_text/neg_text`, advisory после
  проводки, `law.law_report(contract)` — на ПОДГОТОВЛЕННОМ контракте.
  `tools/law_check.py::run()` (строки 52–83): тот же raw
  `contract.json`, advisory только `if not s.get("advisory")`, LAW —
  на RAW `s["pos"]` (поля юнитов, без wiring, без pos_text). Для T5-56
  CLI-law давал 35 наблюдений против 37 build-эпохи (LAW1×2 «honest»
  P09/P15) — тот же класс расхождения: разные входы.
- **Воспроизведение (read-only, без правки):** на копии T5-56 в /tmp —
  build-путь готовит слоты с wiring, CLI-путь нет; различие финальных
  POS юнитов между путями измеримо (Stage 1 сделает fixture-репорт).
- **План фикса (Stage 1):** общий слой подготовки
  `core/prompt_prep.py::prepare_contract(contract, mode)` —
  контролируемая копия, применяет wiring ровно один раз (маркеры +
  не-FROZEN), собирает final POS/NEG тем же кодом, advisory после
  подготовки, ничего не пишет; `build()` и `law_check.run()` переходят
  на него; CLI `--check-only` не пишет rating-table.
- **Тесты (Stage 1):** паритет build-vs-CLI на синтетике с обоими
  маркерами (hash подготовленных POS/NEG/advisory), idempotency
  повторного вызова, --check-only не пишет файлы, FROZEN не получает
  записей, read-only reproduction расхождения T5-56 на /tmp-копии.
- **Риск:** изменения артефактов незамороженных исторических партий при
  их пересборке (не выполняется в задаче) — проверяется регрессией
  «история без маркеров байт-в-байт» + существующими тестами
  проводки; FROZEN-verify-only не затрагивается.

### H2 — Системные юниты считаются авторскими (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `core/visual_recipe.py::apply_proposals()` — блок
  R2 `apply_canon_template` мутирует `pos` ДО цикла предложений;
  `author_units = list(existing)` (строка ~704) берётся ПОСЛЕ этих
  мутаций → канон-юниты попадают в «авторский» снимок покрытости;
  `recipe_report()` (строка ~795) заново компилирует recipe на уже
  мутированном слоте вместо фактического wiring-результата.
- **План фикса (Stage 2):** снимок исходного author POS/NEG в начале
  `apply_proposals` (до R2), покрытость против него; статусы юнитов
  (AUTHOR_AUTHORED / AUTHOR_FULLY_COVERS / SYSTEM_INSERTED /
  PARTIAL_OVERLAP / DUPLICATE_EFFECT_SUPPRESSED / CLAIM_GATED /
  BLOCKED); `recipe_report` использует фактический wiring-отчёт.
- **Тесты (Stage 2):** юнит apply_canon_template не попадает в
  covered_by_author; авторский дословный юнит → AUTHOR_FULLY_COVERS;
  partial остаётся partial; повторная проводка без дублей;
  исторический контракт без маркера инертен.
- **Риск:** gate-report меняет форму VISUAL RECIPE секции у НОВЫХ партий
  (T5-56 артефакты не пересобираются — история инертна).

### H3 — Species молча перебивает канон; канон не проверяется после проводки (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `core/species.py::wire_slot_species()` (строки
  311–321): `rid = concept.species_id` … `elif character_id:` — при
  обоих значениях плановая раса МОЛЧА побеждает канон (бриф §H3.1
  точен). Финальной проверки locks/POS↔NEG после recipe+species нет:
  `lint_gates` проверяет структуру, `format_gate` — форматы.
- **План фикса (Stage 3):** приоритет канона: canonical kin_race —
  истина; planned species при обоих: совпал — штатно, разошёлся —
  громкий конфликт → blocked + NEEDS AUTHOR REVIEW; canonical без расы
  + planned nonhuman → author review (override-механизма в схеме нет —
  не выдумывать); аноним + species_id — штатно. Плюс финальный
  canon-аудит подготовленного промпта: mandatory locked_pos_units в
  POS, character_neg_guards в NEG, инверсии «no horns» при
  обязательных horns — из `core/characters.py` API
  (appearance_locks/locked_pos_units/character_neg_guards/no_pos_words),
  без копирования канона.
- **Тесты (Stage 3):** все восемь обязательных кейсов брифа §H3.
- **Риск:** новые WARN для контрактов с расхождениями плановая↔канон
  (исторические партии их не имеют: species_id у истории согласован с
  каноном — проверяется тестом инертности на T5-56-копии).

### H4 — EXP: атомарность переменной не проверяется; expression сверяется с raw POS (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `core/planning.py::exp_planning_check()` — сверка
  pos_expression с `slot["pos"]`-юнитами (raw), а не с финальным
  pos_text после wiring; `exp_pairing_check()` — пара ловится только
  при идентичной pos_expression строке; «одна основная переменная» —
  только в докстринге, проверки нет.
- **План фикса (Stage 4):** проверка `variable`/структурированных
  variables (backward-compatible), pos_expression против финального
  prepared POS; эвристики compound-постановок → NEEDS AUTHOR REVIEW;
  pairing по нормализованному сравнению (стемминг-класс: совпадение
  переменной при синонимичных формулировках, при этом разные
  гипотезы с одним общим словом не склеиваются).
- **Тесты (Stage 4):** матрица брифа §H4 (одна переменная проходит;
  две переменные нет; compound → review; синонимичный повтор ловится;
  разные вопросы на одну переменную → дубль; wiring-юнит в final POS
  засчитывается; THESIS-only не проходит).

### H5 — R+ composition: формальная заполненность (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `rplus_composition_check()` проверяет только
  `.strip()`-непустоту пяти ключей — «х» проходит.
- **План фикса (Stage 4):** содержательная проверка по пяти ключам
  (минимальная длина/не-placeholder, не повтор одного значения во всех
  полях, перекрёстные связи carrier↔state↔body_connection), WARN/REVIEW
  без единого шаблона, без изменения claim/POS.
- **Тесты (Stage 4):** filler «х»/«TBD»/повтор/противоречия ловятся;
  два разных валидных решения проходят.

### H6 — POS budget: чек есть и на финальном POS в build, НО CLI-путь не считает, вердикт не отражает, атрибуции источников нет (ПОДТВЕРЖДЕНО, частично уже работает)

- **Текущий код:** `pp.format_gate` → `pos_word_count` (POS_WORDS_HARD
  = 220, regex `[A-Za-z0-9'’_-]+`); вызывается в `lint_gates` на слотах
  с pos_text ПОСЛЕ проводки. Свидетельство T5-56: gate-report несёт 35
  format-WARN, включая «P03: POS-бюджет 302 слов > hard 220» (постмортем
  подтверждён буквально). Разрывы: (а) LAW CLI-путь не считает бюджет;
  (б) превышение не влияет на receipt verdict (PASS 0F/95W — квиток
  структурно зелёный при 35 перерасходах); (в) отчёт не показывает,
  системная ли проводка источником перерасхода.
- **План фикса (Stage 5):** бюджет в общем подготовительном слое (CLI
  тоже видит), per-slot отчёт с атрибуцией источников добавок
  (system wiring vs авторские), сохранение 220 (не поднимать);
  расхождение лимитов документации → NEEDS AUTHOR DECISION.
- **Тесты (Stage 5):** счёт на финальном POS после wiring; атрибуция
  превышения; отсутствие тихих обрезаний.

### H7 — Traceability/Deviation: механизма нет (ПОДТВЕРЖДЕНО, отсутствие)

- **Текущий код:** contract хранит slots+concepts, но mapping
  author-brief → slot → final prompt и явные отклонения не существуют
  нигде (`grep` по core/ — пусто). T5-56 POSTMORTEM требование.
- **План фикса (Stage 5):** схема traceability-записи
  (AUTHOR_LOCKED / TECHNICAL_CHOICE / UNRESOLVED) + Deviation Record
  (PROPOSED / NEEDS_AUTHOR_APPROVAL / APPROVED / REJECTED) как
  ДОКУМЕНТИРОВАННЫЙ механизм для будущих партий (схема + валидатор +
  интеграционные тесты на синтетике; НЕ применяется ретроактивно к
  T5-56). Размещение — изучив существующие schemas: отдельный файл
  `traceability.json` в пакете будущей партии (однозначная версия
  схемы, brief hash, связь с slot IDs) — источник правды один,
  параллельный манифест не плодится: contract уже существует, но
  авторских полей режимов не несёт — потому отдельный файл
  обоснован (бриф §7.3 это допускает).

### H8 — Readiness: единственный вердикт = структурный PASS (ПОДТВЕРЖДЕНО, код)

- **Текущий код:** `receipt["verdict"] = "PASS" if not fail` (строка
  ~389); `warn_over_budget` фиксируется, но вердикт не меняет.
- **План фикс (Stage 5):** отдельный readiness-отчёт
  (STRUCTURAL_RESULT / ENGINEERING_READINESS / AUTHORING_READINESS /
  RENDER_READINESS=NOT_RENDER_VERIFIED) + disposition для WARN/LAW
  findings (FIXED/JUSTIFIED/AUTHOR_REVIEW/ACCEPTED_BY_AUTHOR/UNRESOLVED).
  Receipt-семантика не меняется.
- **Тесты (Stage 5):** пример HOLD и пример READY_FOR_AUTHOR_REVIEW на
  синтетике; WARN-over-budget не превращается автоматически в ready.

### H9 — Скрытые defaults beat/affect (ПОДТВЕРЖДЕНО, данные)

- **Текущий код/данные:** `tools/build_t5_56.py` (строки 187, 242, 760+)
  несёт `affect="level-calm", beat="deal"` дефолты в сигнатурах
  фабрик слотов. Следствие в контракте T5-56 (история, не трогаем):
  beat: deal ×28/33, quiet-victory ×3, initiative ×2; affect_ref:
  level-calm ×21, cold-read ×9, warm-focus ×3. Во ВСЕЙ истории
  концепты `affect` верхнего уровня не несут (живёт в
  `recipe.affect_ref`), `beat` заполнен везде.
- **План фикса (Stage 5):** builder-файл T5-56 защищён (§2.2 п.4) —
  НЕ меняется. Механизм для будущих партий: фабрика слотов в core
  без молчаливых дефолтов beat/affect/carrier family — отсутствие
  значения = UNRESOLVED WARN композитору до сборки (планировочная
  проверка в подготовительном слое: пустой beat/affect → WARN
  «unresolved — не подставлять одинаковый placeholder»). BEATS_MIN/
  AFFECT_MIN не трогаются (advisory-философия сохраняется).
- **Тесты (Stage 5):** концепт без beat/affect → WARN unresolved;
  заполненные — молчат; diversity-пороги не изменились.

### H10 — CI отсутствует, runtime не поднят (ПОДТВЕРЖДЕНО, absence)

- **План (Stage 6):** `.github/workflows/ci.yml` (push/PR в v2-beta;
  python3 из manifests; unittest + validate + policy + fund; без
  секретов), FROZEN verify-only, сверка manifest до/после, runtime
  smoke по ops/RECOVERY.md и tools/run_ui.sh (только если поднимается
  БЕЗ установки зависимостей — иначе честный BLOCKED/SKIPPED).

## 3. Разделение: исправлено ранее / открытое / новое

- **Уже закрыто (не повторять):** D1 (пакет T5-56), D2 (негация-гард
  dual-layer), D3 (registry+тест-гигиена) — коммиты 44f3381/c70a058/
  89e48b2, сьют 884 OK + 1 skip на baseline.
- **Открытые факты (документированы, действий не требуют):**
  T5-56 gate-report 37 vs CLI 35 (LAW1×2 P09/P15 — build-time
  финализация; история инертна); receipt self-статус «НЕ delivered» vs
  V2-STATE; UI runtime не поднят (skip каноничен).
- **Новые находки этого Stage 0:** все H1–H9 подтверждены кодом/данными
  (матрица §2); H9 факт схлопывания beat/affect измерен на контракте
  T5-56 (28/33 deal); H6 свидетельство 302 слов в gate-report:16.

## 4. Ограничения / риски / решения автора, ожидаемые по ходу

- **T5-56 POSTMORTEM полный текст не доступен** — работа от §1.3 брифа.
- **Species override**: в схеме нет механизма одобренного автором
  override канонической расы → по брифу mismatch уходит в author
  review (НЕ придумываем override молча). Если пользователь позже
  введёт override-директиву — отдельное согласование.
- **220-лимит**: сохраняется; любое документированное исключение в
  репо не найдено (лимит в `core/prompt.py:26`). Расхождений
  документации не обнаружено → NEEDS AUTHOR DECISION не возникает,
  пока не всплывёт на Stage 5.
- **Historical builders build_t5_4x/5x.py** — шаблоны будущих
  builder'ов с тем же паттерном дефолтов; аудит фиксов (H9) решается в
  core-механизме (не правкой исторических скриптов).

## 5. План по этапам (бриф §5)

Stage 1 (H1) → Stage 2 (H2) → Stage 3 (H3) → Stage 4 (H4/H5) →
Stage 5 (H6–H9) → Stage 6 (H10 + integrated QA + final report +
WORK-QUEUE). Каждый этап — отдельный checkpoint-коммит + push +
`git ls-remote` сверка. Тестовый канон растёт с 884+1skip по мере
регрессий; 0 неожиданных FAIL/ERROR.

---

**Stage 0 deliverable — этот отчёт.** Production-логика этой стадией НЕ
меняется (чтение/прогоны read-only; сьют/validate/policy/fund запуски
не мутируют репо — git status чист после всех прогонов).
