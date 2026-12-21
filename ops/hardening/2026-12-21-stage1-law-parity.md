# CORE HARDENING · STAGE 1 — CANONICAL PROMPT PREPARATION / LAW PARITY (H1)

**Дата:** 2026-12-21 (вечер). **Базовый checkpoint:** Stage 0 `4d6b656`.
**Deliverable:** единый подготовительный слой + перевод build/LAW CLI на
него + read-only CLI-режим + паритет-регрессии + read-only
воспроизведение исторического расхождения T5-56.

## 1. Что сделано

### 1.1. Новый модуль `core/prompt_prep.py` (служебный, без второго движка)

`prepare_contract(contract, *, batch_id, frozen=False) -> dict`:
- работает на **глубокой копии** (mutation boundary: исходный контракт
  не мутируется — регрессия сверяет байт-в-байт);
- эпохи `law_epoch`/`neg_epoch` решаются тем же кодом, что раньше в
  build (`q.resolve_law_profile`, `pp.resolve_neg_epoch`);
- wiring `visual_recipe_apply`/`species_pos_wiring` применяется **ровно
  один раз**, теми же вызовами (`vrmod.apply_proposals`,
  `spw.wire_slot_species`), только для незамороженных (маркер + не-FROZEN);
- финальные POS/NEG собираются теми же `assemble_pos`/`assemble_neg`
  с теми же параметрами (word_boundary=post_law,
  strict_base_units=strict_neg, claimed_subjects, neg_text-override);
- advisory вычисляется **после подготовки POS** тем же
  `SignalAnalyzer().analyze(pos, post_law, profile)`;
- возвращает подготовленный contract + отчёты проводки
  (recipe_wirings/species_wirings/wiring_warns) + профиль/эпохи + флаг
  wired; **файлов не пишет**;
- `prepared_digest()` — документированная детерминированная
  каноническая сериализация аналитически значимых полей слотов
  (pos/neg/pos_text/neg_text/advisory/claim/id, sort_keys) — для
  паритет-сверок.

### 1.2. `core/batch.py::build()` — перевод на общий слой

Встроенный блок подготовки (эпохи → wiring-цикл → assemble →
`contract["slots"] = slots`) и блок advisory заменены вызовом
`prepare_contract`. Функции/условия/параметры идентичны — поведение
байт-в-байт прежнее для ВСЕЙ истории:
- замороженные T5-42-beta/T5-43 — verify-only **PASS, sha
  6fbd3cf95c9fbb82 / 3f01a2ae8912379f, файлы не перезаписаны**
  (живой прогон Stage 1);
- полный сьют до/после — 884→893 OK + 1 skip (0 неожиданных
  FAIL/ERROR; +9 — новые регрессии этого этапа);
- `git status` после всех прогонов — только файлы этого этапа,
  `batches/` не тронуты ни одним прогоном.

### 1.3. `tools/law_check.py` + `tools/t5.py law` — тот же слой + read-only

- `run(batch, check_only=False)`: LAW-гейт на **подготовленном**
  контракте (`prepare_contract`) — тот же вход, что у build;
- `--check-only` / `--no-write` (CLI + t5.py argparse): подготовка +
  LAW + печать, **без записи rating-table.md** (регрессия сверяет все
  файлы партии до/после);
- default-режим записи таблицы для незамороженных партий **сохранён**
  (совместимость workflow; регрессия: T5-47 default — таблица пишется
  байт-в-байт та же);
- `NO_RATING_TABLE_WRITE = {"T5-56"}`: историческая wiring-партия —
  таблица НЕ перегенерируется (бриф §2.2-4: файлы T5-56 не меняются),
  анализ при этом полный, на подготовленном входе.

## 2. Паритет build-vs-CLI — точные измерения

**Головное доказательство (production T5-56, read-only):**

| Вход | LAW-наблюдений | LAW1 «honest» P09/P15 |
|---|---|---|
| RAW contract (прежний CLI, до Stage 1) | 35 | нет |
| **Подготовленный вход (новый CLI, == build)** | **37** | **есть (P09, P15)** |
| Исторический gate-report.md T5-56 (build-эпоха, строка 110) | 37 | есть |

Расхождение 35-vs-37 закрыто архитектурно: build и CLI читают
ОДИН подготовленный вход. Причина разницы — scene-юниты «honest»,
вносимые wiring'ом рецепта в P09/P15, которые raw-CLI не видел
(документировано ночным отчётом 2026-12-21 как «нюанс дневной
финализации»; теперь вход единый — расследование не требуется, артефакты
T5-56 не переписаны).

**Детерминизм по всей истории:** для T5-47…T5-55 (без wiring-маркеров)
`law.rating_table(prepared)` **байт-в-байт равен дисковому
rating-table.md** (живая сверка 9/9 партий; регрессия
`TestRatingTableParity.test_tables_match_disk`) — подготовленный вход
для немаркированных контрактов тождествен raw-входу.

**Idempotency:** два вызова `prepare_contract` на одном raw —
`prepared_digest` идентичен; исходник байт-в-байт нетронут (регрессия).

## 3. Регрессии (tests/test_prompt_prep_parity_2026_12_21.py, 9 тестов)

1. CLI LAW на подготовленном T5-56 = 37 наблюдений, включая LAW1
   P09/P15 (== gate-report build-эпохи) — закрывает класс расхождения.
2. Подготовка T5-56 реально расширяет POS (wired-юниты есть) —
   документирует, ЧТО терял raw-CLI.
3. Idempotency + mutation boundary (исходник нетронут).
4. FROZEN-контракт: wired=False, wiring-отчёты пусты, POS-юниты == raw.
5. История без маркеров: POS/NEG-юниты == raw (инертность).
6. Таблицы 9 партий == диск (byte-for-byte).
7. `--check-only` на T5-56 — ни один файл партии не изменён, exit 1
   (37 REPORT-нарушений).
8. Default `run("T5-56")` (guard) — ни один файл не изменён.
9. Default `run("T5-47")` — таблица перезаписана байт-в-байт та же
   (workflow записи не сломан).

Плюс фикс устойчивости: слот без `neg` (синтетика старого F5-теста)
— `assemble_neg(s.get("neg") or {})` — старый тест F5 снова зелёный.

## 4. Команды и фактические результаты

- `python3 -m unittest discover -s tests` — **893 теста: OK + 1 skip**
  (было 884; +9 регрессий Stage 1; 0 неожиданных FAIL/ERROR);
- `python3 tools/t5.py validate` — OK; `policy` — exit 0; `fund` —
  exit 0;
- `python3 tools/t5.py build T5-42-beta` / `T5-43` — FROZEN verify-only
  PASS байт-в-байт (sha 6fbd3cf95c9fbb82 / 3f01a2ae8912379f);
- `python3 tools/t5.py law T5-56 --check-only` — 37 нарушений, таблица
  не пишется;
- `python3 tools/t5.py law T5-47 --check-only` — ЧИСТ (exit 0).

## 5. Риски / заметки

- Rating-table guard для T5-56 — осознанное ограничение default-CLI
  (бриф §2.2-4); будущие wiring-партии под guard НЕ попадают
  (список фиксирует только исторические).
- `resolve_law_profile`/`SignalAnalyzer` больше не импортируются в
  law_check напрямую (мёртвый импорт снят — прецедент гигиены D3).
- Исторические артефакты не переписаны: расхождение T5-56
  зафиксировано этим отчётом (§2), файлы партии не тронуты.

**Checkpoint Stage 1:** коммит следует за этим отчётом; SHA и remote
сверка — в итоговом отчёте Stage 6.
