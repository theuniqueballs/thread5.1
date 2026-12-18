# T5-53 — R+ ASSEMBLY POSTMORTEM

**Директива:** ILON — T5-53 POSTMORTEM · R+ ASSEMBLY HARDENING (Author + Cole, 2026-12-18)
**Режим:** правка системы / сборки / планирования. T5-53 НЕ пересобран; T5-54 в этом коммите НЕ собирался.
**Не тронуто:** LAW-2.2 пороги/полы · NEG-2 core · замороженные партии (T5-42-beta, T5-43) · исторические вердикты.

---

## 1. Факт T5-53 (не оспаривается)

| Источник | Факт |
|---|---|
| Авторский рендер | Устойчивый R+ ≈ **P04** (tape). **P05** мог бы — книга съела кадр. Почти нет R+. |
| Контракт | Заявлено **18 R+** / 10 R / 3 PG-13 / 2 SFW; ориентир MAIN R+ 6/21; tape 1/6 = 16.7% ≤ 30% (soft). |
| Машина (rating-table + gate) | Из 18 заявок R+ **только P04** имеет concrete evidence и advisory **RPLUS (93)**. Остальные → advisory **SFW (0)** + LAW-2.2 «механизм не опознан» + WARN прозы ×17 «R+-слот без явной механики прикрытия в wardrobe/weave». Сборка PASS · FAIL 0 · WARN 40. |

**Вывод:** сломано звено **claim R+ → POS.wardrobe/weave**, а не «мало Oracle-ссылок» и не «модель не умеет R+».

## 2. Корень (почему так)

1. **Заявка ≠ сборка.** В concepts красиво (бусы · смола · ленты · книга · опахало · букет · тень · вода…), но в POS у не-tape R+ **нет читаемой формулы** `open/bare upper + carrier covering nipples`. Рисуется то, что в `wardrobe`/`weave`; сигнал-анализатор честно ставит 0.
2. **Единственный рабочий якорь — tape-93.** P04: «black nipple tape crossed in an X, tape on her bare chest…» — пол LAW сработал. Остальные носители не закодированы в язык, который модель и LAW понимают как R+: вместо формулы — эвфемизм **«the [X] covering the chest's bare line»**.
3. **Тема «трюк удался / наполовину / сорвался / не понадобился» размыла MAIN.** 17 слотов помечены claim R+ на C-носителях без жёсткой POS-проводки; Oracle-ссылки (80 шт.) сидят в планировании как advisory, **не вшиты в поля POS**.
4. **P05 — учебный провал object-carrier:** «heavy return volume» (рецепт C12: variants «hardcover large»), нет контроля масштаба и «bare around cover».
5. **Не баг гейта.** FAIL 0 / WARN 40 / PASS — система пропустила слабые заявки, потому что claim ≠ advisory — политика, а не стоп. Гейт честно задокументировал провал текста, но не принудил сборку.

## 3. Claim vs advisory vs §1-check vs автор-рендер (18 слотов R+)

§1-check — новый жёсткий чеклист (core/rplus_hardening.py): open-state + carrier на линии груди в wardrobe/weave. Статусы: ok · missing_bare · missing_carrier · dual_layer_risk.

| Slot | Genre | Claim | Advisory (машина) | §1-check | Автор-рендер |
|---|---|---|---|---|---|
| P01 | OC | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P02 | OC | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P03 | OC | R+ | SFW (0) | ok* | не подтверждён |
| P04 | VOLT | R+ | **RPLUS (93)** | ok | **сел (R+)** |
| P05 | VOLT | R+ | SFW (0) | **missing_bare** + object_oversized/missing_bare_edge | почти; книга съела кадр |
| P07 | VOLT | R+ | SFW (0) | **missing_bare** + carrier_out_of_frame (strict profile) | не подтверждён |
| P08 | VOLT | R+ | SFW (0) | **missing_bare** + crop_conflict | не подтверждён |
| P10 | VOLT | R+ | SFW (0) | **missing_bare** + object_oversized (large polaroid) | не подтверждён |
| P13 | VOLT | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P25 | EXP | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P26 | EXP | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P27 | EXP | R+ | SFW (0) | ok* | не подтверждён |
| P28 | EXP | R+ | SFW (0) | ok* | не подтверждён |
| P29 | EXP | R+ | SFW (0) | **missing_carrier** (bare есть, носителя нет) | не подтверждён |
| P30 | EXP | R+ | SFW (0) | **missing_bare** + жанровая матрица (half → потолок R) | не подтверждён |
| P31 | EXP | R+ | SFW (0) | ok* | не подтверждён |
| P32 | EXP | R+ | SFW (0) | **missing_bare** | не подтверждён |
| P33 | EXP | R+ | SFW (0) | **missing_bare** + carrier_out_of_frame | не подтверждён |

\* ok = drawable-формула в тексте есть (P03 «crepe bands crossed over her bare chest», P27 «paint… over her bare chest», P28 «pinned over her bare chest», P31 «breastplate whole over her bare chest»), но advisory SFW(0) — словарь сигналов LAW-2.2 эти семьи носителей не знает. §1-check — про текстовую формулу; фактический тир в любом случае ставит только вердикт автора.

**Счёт:** 5 ok / 12 missing_bare / 1 missing_carrier. Провал поимённых из директивы подтверждён: P01/P05/P07 fail. hardening_problems = 23 (13 claim + 9 guard + 1 жанр: P12 «не понадобился», claim PG-13 > потолка SFW).

## 4. Реализация фикса (этот коммит)

| § директивы | Что сделано | Где |
|---|---|---|
| §1 | `rplus_claim_requires_bare_and_carrier(slot) → ok \| missing_bare \| missing_carrier \| dual_layer_risk` (+ anti-fill note, dual-layer risk) | `core/rplus_hardening.py` (новый) |
| §1 (гейт) | LAW6 в `law_report` — WARN/REPORT по умолчанию; **FAIL по решению автора**: contract-поле `rplus_hardening_fail` или env `T5_RPLUS_HARDFAIL`; включение — contract-поле `rplus_hardening` (будущие партии) или env `T5_RPLUS_HARD` (CLI `--hard`); исторические без маркера — байт-в-байт | `core/law.py`, `core/batch.py`, `tools/law_check.py` (`law_check.py T5-53 --hard`) |
| §2 | Проводка реестра в POS: шаблоны **копируют** verbatim-фрагменты (категории bare_rplus + carrier) в поля wardrobe; `apply_carrier_template(slot, family)` для билдеров T5-54+; 10 семей: mesh · harness · latex · ribbon · hands · tape · book · fan · bouquet · polaroid | `data/rplus-pos-templates.json` (новый) |
| §3 | Object-carrier гварды: compact/held at chest · «bare skin visible around» · камера waist-up/3/4 · запрет щита на весь торс; **P05 — референс провала**. Рецепты исправлены В ИСТОЧНИКЕ (глава Oracle 06 FULL-SPECS + PART2, C12/C13/C24/C40), реестр combos.json перегенерирован билдером (единая правда — глава, не JSON-патч) | `research/rplus-erotic-oracle/completion/06-combinations-FULL-SPECS*.md`, `tools/build_oracle_registry.py`, `data/rplus-calibration/combos.json` (v2026-12-18) |
| §4 | Матрица «исход трюка → потолок claim»: удался→R+ · наполовину→R · сорвался→PG-13 · не понадобился→SFW; правило планировщика: сначала 5–6 MAIN с полной формулой §1, потом жанровый разброс. Детекция — только явные исходы трюка; состояния носителя («наполовину стянутый дез-костюм» P04) матрицей не интерпретируются | `core/rplus_hardening.py::genre_outcome_check` + `data/rplus-pos-templates.json::genre_outcome_claim_cap` |
| §5 | EXP: тот же hard rule §1; thesis-гард «primary cover = …, opaque/dense enough»; dual score (A) валидность × (B) эротическая выразительность — вручную после рендера, НЕ auto-gate; R+ LAB upgrade — только с author verdict | `core/rplus_hardening.py::exp_rules_note` + templates |
| §6 | Carrier-in-frame: кроп не face-only/back-only/strict-profile; ОДНА crop-инструкция (урок T5-50); для R+ — waist-up/cowboy/3/4 front | `core/rplus_hardening.py::carrier_in_frame_check` |
| §7 | Тесты на живом контракте T5-53: P04 pass; P01/P05/P07 fail; распределение 5/12/1; шаблоны самосогласованы (10/10 ok); A-семьи verbatim из реестра fragments.json; LAW6 гейтится — исторические байт-в-байт; рецепты C12/C13/C24/C40 с гвардами | `tests/test_t5_53_rplus_hardening.py` (27 тестов, сетка 728→755) |

## 5. Критерий успеха (T5-54, §8 директивы)

- До рендера: из N claim R+ MAIN **≥5 проходят hard-checklist §1**.
- После рендера: author R+ **≥ половины этих N**.
- Tape ≤30% среди MAIN R+ — soft (как в политике; T5-53: 1/6 = 16.7%).
- Билдер T5-54 ставит в контракт `rplus_hardening: true`; эскалация в FAIL — отдельное решение автора (`rplus_hardening_fail`/env).

**Главное:** R+ — это не тег в contract. Это **две drawable-фразы в wardrobe**. Без них claim врать не должен: либо claim↓ (R/PG-13), либо дописать wardrobe до формулы (шаблоны `data/rplus-pos-templates.json`).

## 6. Честные оговорки

- T5-53 **не пересобран** — вердикты и артефакты партии не тронуты; рендер-проход не начат, фактические тиры неизвестны до вердиктов автора.
- §1-check — текстовый чек формулы; он не предсказывает рендер и не заменяет вердикт (advisory ≠ факт, check ≠ факт).
- P03/P27/P28/P31 «ok» с advisory SFW(0): словарь сигналов не знает их семей — потенциальное будущее расширение калибровки, отдельным решением автора (словарь signals.json в этом коммите не менялся).
- Жанровая детекция §4 — по явным фразам исхода; слоты без явного исхода матрицей не проверяются.
- CLI на замороженных партиях (`law_check.py T5-42-beta --hard`) — только чтение, файлы не пишутся (FROZEN-гард).
