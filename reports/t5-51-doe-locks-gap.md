# T5-51 — ИНЖЕНЕРНЫЙ ДЕФЕКТ: У DOE НЕТ ESSENTIAL LOCKS (2026-12-15)

**Класс:** технический долг реестра, обнаружен при сборке T5-51 «BLIND SPOT».
**ADDENDUM 2026-12-15 «P02 DOE AGE CORRECTION»:** Doe — взрослая женщина;
весь OC-канон автора — взрослые; миниатюрность и полные бёдра — физические
характеристики, не возраст. Возрастная классификация дефекта не меняет:
locks-записи в реестре по-прежнему нет, FAIL P02 остаётся.
**Правило брифа (2026-12-15):** «не менять общие реестры ради батча» — дефект
фиксируется этой записью, НЕ правкой реестра. Решение за автором.

## 1. Факт

`data/appearance-locks.json` (`characters`) содержит полные essential locks
для 13 персонажей — **записи `doe` нет**. Политика состава
(`core/policy.py::validate_cast`) требует от тройки OC CANON полных
каноничных ограничений внешности:

```
P02: OC CANON doe без полных каноничных ограничений внешности
(essential appearance locks) — тройка требует их
```

Это **единственный FAIL партии T5-51** (receipt: fail=1, warn=3),
задокументирован в `batches/T5-51/gate-report.md`; квитанция партии честно
несёт verdict=FAIL до решения автора. Сборка НЕ останавливалась и реестр
НЕ правился — по правилу брифа.

## 2. Источник канона (для будущей locks-записи — по решению автора)

Канон внешности Doe существует в ядре `data/characters.json`
(kind=OC, active) и был перенесён в POS слота P02 дословно:

- hair: `shoulder-length wavy lavender hair, side-swept bangs`
- eyes: `expressive golden-yellow eyes (not glowing), light purple eyeliner`
- skin: `soft fair porcelain` (author-fixed: never tan, never golden)
- signature_marks: круглые очки-пенсне (POS-токен у лица ВСЕГДА — урок
  SO-12: «пропали круглые очки у Doe»), пластырь на переносице, одиночная
  серьга-кольцо в левом ухе (асимметрия), мягкие фиолетовые чешуйки на
  щеках, маленькие оленье-драконьи рога (гладкие, без ветвления)
- build: `thick toned thighs, soft mid frame, FAM-B (B3-B4)`
  (в POS P02 — `thick toned, soft mid frame, FAM-B (B3-B4)`: слово
  «thighs» опущено — pg13-словарный сигнал не нужен R+-слоту с полом
  tape-93, канон-слова thick/toned сохранены и проходят ocCanon-гейт по
  проекции build)
- анти-щит канона (B-11 CONCEPT, oc-canon.json): glowing eyes, branched
  antlers, curved backward horns, no glasses, symmetric earrings, tan;
  в P02 локально стоят 4 из 6 (glowing eyes / branched antlers /
  curved backward horns / tan); «no glasses» НЕ ставится — инверсный гард
  против канонных очков (урок P03 T5-50); «symmetric earrings» снят
  лимитом локальных гардов ≤4 (постмортем PART 3).

Прецедент миграции канона в locks: `tools/add_trio_locks.py` (тройки
T5-44/45). Для Doe записью locks (identity_units / body_units /
neg_guards / critical_lock) остаётся decision автора — включая выбор
body_units без pg13-словарных слов для слотов, где advisory не должен
подниматься сигналами канона.

## 3. Смежные находки того же класса (тоже вне правки в этом батче)

В канон-неге Dove и Sue есть самоинверсные записи против их же POS-канона
(класс дефекта Mab — «no ball joints» против ball joints, исправлен в
реестре по постмортему T5-50 PART 6):

- dove: `no glasses` — против канонных `pink round glasses`;
- sue: `no eyepatch` — против канонного `square white medical eyepatch
  over the left eye`.

В T5-51 обе записи **сняты из thematic_guards слотов P01/P03** (POS несёт
канон; инверсный гард гасил бы собственную заявку — WARN
`check_negation_conflicts`); реестр не правился. Чистка реестра от
самоинверсных записей — та же decision автора, что и locks для Doe.

## 4. Снятие дефекта

После решения автора (создание locks-записи Doe и/или чистка самоинверсных
гардов dove/sue в реестре) — пересборка T5-51
(T5_REBUILD_CONFIRMED=1 python3 tools/build_t5_51.py): FAIL(1)→FAIL(0),
receipt → PASS. Канон-маркеры POS уже выровнены с ядром, пересборка
остальных 32 слотов не требуется.

— сборка T5-51, 2026-12-15
