# AUDIT & DISCOVERY — 2026-12-17 — пост-интеграционная стабильность (NIGHT SHIFT 3.0, СТАДИЯ 1)

Первый прогон NIGHT SHIFT 3.0 (job 577425, 03:05 МСК). Аудит стабильности
стека после закрытия интеграции «R+ EROTIC ORACLE INTO EXISTING V2»
(WORK-QUEUE DONE 77) и директивы «THREAD5.1 POST-INTEGRATION CLOSEOUT»
(DONE 79). Начало: `git fetch origin && git pull --ff-only origin v2-beta`
— `c768754..4b4aa26`, fast-forward, конфликтов нет; HEAD на момент аудита
**4b4aa26473f8c48850a971d2912d0b22180cfb04**, working tree чистое на всём
протяжении аудита (единственные записи в дереве — артефакты verify-only
сборок, которых не было: FROZEN-гард отработал, файлы не перезаписаны).

**Сводка: доказанных дефектов 0; дрейфов данных (задокументированных,
исправлений не требующих) 2; ложных тревог (пробы аудитора, снятые при
проверке) 2. Инженерных правок — 0 (правило №17).**

---

## 1. Живой прогон

| Проверка | Ожидание payload | Факт | Статус |
|---|---|---|---|
| `python3 -m unittest discover -s tests` | 665 OK + 1 skip | **679 OK + 1 skip** (Ran 679 tests in 13.9s) | Дрейф №1 (см. §7) |
| skip идентифицирован | живой `test_live_rplus_and_counter` | `RplusLabLiveServer.test_live_rplus_and_counter … skipped 'прилавок не поднят — живые проверки в отчёте QA'` | канон DONE 67, честный skip |
| `python3 tools/t5.py validate` | OK | «валидация ядра: OK», exit 0 | PASS |
| `python3 tools/t5.py policy` | exit 0 | exit 0 | PASS |
| `python3 tools/t5.py fund` | exit 0, cards_total 617 | exit 0, `"cards_total": 617` | PASS |

База 679 — не регрессия: DONE 79 зафиксировал +14 тестов закрытия
(10 UI-знаменателей `tests/test_ui_dynamic_denominators_2026_12_17.py` +
4 upsert-целостности `tests/test_upsert_integrity_2026_12_17.py`) поверх
базы 665+1skip. Все 10 UI-регресс-тестов прогнаны отдельно (`-v`) — OK.

## 2. LAB-фикстуры

| Фикстура | Ожидание | Факт | Статус |
|---|---|---|---|
| `techniques.json` count | 229 | 229 (поле и длина списка совпадают) | PASS |
| разбивка origin | 200 базовых + 29 V1-арсенал | `v2-core: 200 · v1-restored: 29` | PASS |
| роли | 11 категорий | wardrobe 21 · carrier 16 · material 19 · fit 23 · pose 25 · camera 24 · intent 24 · prop 20 · interaction 20 · scene 18 · compound 19 (сумма 229) | PASS |
| `relationships.json` | 292 пары (255 легаси + 37 с V1) | 292; пар, затрагивающих v1-restored-техники — 37, легаси — 255 | PASS |
| `sources.json` | 24 | 24 | PASS |
| `calibration.json` render_observations | 165 = 33×5 | 165: T5-47 33 · T5-48 33 · T5-49 33 · T5-50 33 · T5-52 33 | PASS |
| дубликаты (batch_id, slot_id) | 0 | 0 | PASS |

## 3. Замороженные партии (verify-only)

- `python3 tools/t5.py build T5-42-beta` → FROZEN-гард: «verify-only,
  файлы не перезаписаны; пересчёт совпал с диском»; **T5-42: PASS · FAIL 0
  · WARN 0 · sha 6fbd3cf95c9fbb82** (канон) — PASS.
- `python3 tools/t5.py build T5-43` → тот же гард; **T5-43: PASS · FAIL 0
  · WARN 0 · sha 3f01a2ae8912379f** (канон) — PASS.
- `git status` после обеих сборок чистый — артефакты на диске не
  перезаписаны, байт-в-байт подтверждён повторным пересчётом самого
  гарда («пересчёт совпал с диском»).

## 4. Дрейф интеграционных точек

| Точка | Ожидание | Факт | Статус |
|---|---|---|---|
| `core/ab.py` A_ARCHETYPES | 10 (4 истор. + 6 Oracle) | 10: covering-hands · fabric-traces · underwear-fastening · tar-hands (истор.) + mesh-knots **A** · harness-straps **A** · latex-second-skin **A** · wet-sheer **C** · slime-strand **C** · waterline **C** | PASS |
| `core/policy.main_rplus_advisory` на T5-52 | BELOW_TARGET 2/21, tape 2 | `verdict BELOW_TARGET · rplus_main 2 · main_total 21 · tape_carriers 2 · soft_target [5,6]`; notes: P06/P14 оба tape-93 | PASS |
| `core/prompt.check_dual_layer_carrier` по всем живым контрактам | 0 WARN | **0 WARN** по всем `batches/T5-42-beta…T5-52/contract.json` (исторические включительно) — регрессии нет | PASS |
| `data/cast-policy.json` main_rplus_volume | soft_target [5,6] | `soft_target [5, 6]`; level REPORT — не гейт/не квота; not_a_law на месте | PASS |
| дельта `author-delta-2026-12-17.json` | A-подтверждения mesh P25 / harness P26 / latex P29 + коррекции EXP | schema rplus-author-delta/1; `rerated` 10 записей (RPLUS-028 Open-Weave Mesh → R+ confirmed standalone по T5-52 P25 и др.); stats: confirmed_standalone 3 · confirmed_with_condition 3 · downgraded 4; `t5_52_a_confirmed_no_tape`: mesh-knots P25 · harness-straps P26 · latex-skin P29 · stage-harness P01 (OC) | PASS |

## 5. V2-STATE.json

- `counter_batches`: 11 записей, последняя **T5-52** (T5-48 → T5-51 в
  хвосте) — PASS.
- `rplus_lab`: маркер содержит **ORACLE INTEGRATED** и **229 записей —
  200 базовых + 29 V1-арсенала (origin=v1-restored)**, поля
  role/origin/erotic_expressiveness, фильтры — PASS.

## 6. Новые вердикты автора (п. 7 payload)

- `batches/T5-51/verdicts.md` — **пустой шаблон** (колонки «Рендер (Y/N)»
  и «Вердикт тира» пусты; последний коммит по файлу 0d32e29 — инжест
  эпохи T5-52, не авторский проход). Рендер-проход T5-51 не начат —
  **инжестить нечего, пункт NOT NEEDED**.
- `batches/T5-52/verdicts.md` — изменений с 0d32e29 нет; `upload/`
  содержит только уже проглоченный `RPLUS-author-calibration-decisions-2026-12-13.md`
  и старый `thread-5.1-upload.zip`; новых авторских артефактов нет.
- След «oracle» в gate-report T5-52 — см. Дрейф №2.

## 7. Находки

### Находка 1 — ДРЕЙФ ДАННЫХ (дефект не доказан, исправление не требуется)

**Файл/функция:** `ops/maintenance-prompt.md` (СТАДИЯ 2, «ПРОВЕРКИ… база
665 OK + 1 skip») против фактической базы **679 OK + 1 skip**.
**Доказательство:** прогон §1 — `Ran 679 tests … OK (skipped=1)`;
DONE 79 документирует +14 тестов закрытия поверх базы 665.
**Реальный пример:** payload СТАДИИ 2 (job 577426) при значении «база
665» может ошибочно счесть 679 отклонением, если не прочитает
WORK-QUEUE/отчёт стадии 1.
**Последствия:** минимальные — формулировка СТАДИИ 3 («≥ 665 OK + 1
skip») покрывает 679 арифметически; WORK-QUEUE DONE 79 и настоящий отчёт
фиксируют новую базу до старта СТАДИИ 2.
**Минимальный фикс:** правка payload'а в maintenance-prompt.md
(665→679) — но это ломает байт-в-байт равенство файл↔развёрнутые
payload 577425/577426/577427, верифицированное SHA-256 в DONE 79.
**Возможная регрессия:** правка канонического текста без
переразвёртывания заданий создаёт расхождение файл↔планировщик — хуже
дрейфа числа.
**Решение автора:** ДА — либо оставить как есть (числа сверяются через
WORK-QUEUE/отчёты стадий, прецедент DONE 72 «планировщик продолжает
нести исполненный payload»), либо переразвёрнуть задания 577426/577427
после правки текста. Самовольно не делалось.

### Находка 2 — ДРЕЙФ ДАННЫХ (дефект не доказан, исправление не требуется)

**Файл/функция:** `batches/T5-52/gate-report.md` на диске не содержит
oracle-REPORT-секции; `core/batch.py:147` (`gates["oracle"] =
pol.main_rplus_advisory(contract)`) и рендер `core/batch.py:485–496`
подключены в живом конвейере.
**Доказательство:** `git log -- batches/T5-52/gate-report.md` — последний
коммит файла **29111ae (2026-12-16, сборка партии)**, oracle-гейт
добавлен позже в **7330174 (фаза 5, 2026-12-17)**; пересборка T5-52
после этого не проводилась (запрет «партии не пересобирать» соблюдён).
Покрытие тестами: `tests/test_policy_oracle_advisory_2026_12_17.py`
(T5-52 BELOW_TARGET + проводка gates["oracle"]) — зелёные в прогоне §1.
**Реальный пример:** advisory-секция появится в gate-report следующей
собираемой партии; в T5-52 она не появятся до пересборки, которая
запрещена.
**Последствия:** нулевые для гейтов — advisory уровень REPORT, вердикт
2/21 известен и зафиксирован в cast-policy/delta/V2-STATE.
**Минимальный фикс:** не требуется; альтернатива (пересборка T5-52 ради
косметики отчёта) запрещена и вредна.
**Решение автора:** НЕТ.

### Ложные тревоги аудитора (для честности протокола)

1. `author-delta-2026-12-17.json`: первая проба по ключу `decisions`
   дала «0 решений» — в схеме rplus-author-delta/1 ключ называется
   `rerated` (10 записей, полный набор A-подтверждений на месте).
   Ошибка пробы, не репозитория.
2. `A_ARCHETYPES` — dict, а не list; первая проба итерации упала.
   Фактура (10 архетипов, evidence A/A/A/C/C/C) подтверждена.

## 8. Что НЕ проверялось и почему

- Живой прилавок (UI runtime, `/api/t5/batches`, `/api/t5/rplus`) —
  сервер не поднят (причина canonical skip, §1);(runtime-проверка —
  предмет СТАДИИ 3 и только «если runtime доступен без установки
  зависимостей»).
- Пересборка каких-либо партий для свежести gate-report — запрещена
  (ЗАПРЕТЫ, generation-входы).
- Cron-планировщик и run_count заданий 577425/577426/577427 — проверены
  часом раньше в рамках DONE 79 (report
  `ops/night-shift/2026-12-17-post-integration-closeout.md`, §PART 3);
  дублирование аудита на тех же файлах — нарушение запрета №16
  (параллельное редактирование/аудит одним окном).

## 9. Вердикт стадии

**Стек стабилен.** Все канонические числа интеграционной эпохи сходятся:
679 OK + 1 canonical skip · validate/policy/fund exit 0 · cards_total
617 · 229/292/24/165 · замороженные 6fbd3cf95c9fbb82 / 3f01a2ae8912379f
байт-в-байт · A_ARCHETYPES 10 · advisory BELOW_TARGET 2/21 tape 2 ·
dual-layer 0 WARN · cast-policy [5,6] · V2-STATE T5-52 + ORACLE
INTEGRATED 229. **Инженерных правок — 0 (правило №17).** Карта для
СТАДИИ 2 пуста: к исполнению нечего брать, кроме двух дрейфов-заметок,
решение по одной (payload 665→679) — авторское.

— Аудит ведён автоматически, NIGHT SHIFT 3.0 СТАДИЯ 1, 03:05–03:12 МСК
2026-12-17. **SHA отчётного коммита:** be4c320 (запись WORK-QUEUE DONE 80).
