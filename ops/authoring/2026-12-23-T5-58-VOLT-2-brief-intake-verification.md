# T5-58-VOLT-2 — приёмка творческого пакета и верификация фактов (STAGE 0 → стадия импорта)

**Дата:** 2026-12-23 (МСК) · **Ветка:** `v2-beta` · **Контрольная точка:** `9462451` (remote HEAD верифицирован)
**Пакет автора:** `upload/T5-58-SUBLIMINAL-VOLT-2-CREATIVE-MASTER-BRIEF.md` («Полная творческая архитектура и handoff для технической сборки», новая авторская версия 2026-12-22)
**Инжест:** `ops/authoring/T5-58-VOLT-2-CREATIVE-MASTER-BRIEF.md` — байт-в-байт,
`sha256 = ba43c4225fa96275598707b073bd4031e004eeffe80c7157db2e089fc5523528` (совпадает с upload; сверка скриптом `verify_t58v2_brief.py`, вне репо).

## 0. Статус пакета (по брифу, дословно)

- Творческий пакет **для проверки**; «не production build и не разрешение на рендер» — изображения на этом этапе запрещены (§7.1.8: сначала импорт и показ автору 33 карточек / POS/NEG / wiring / word counts / gate-report; рендер — только после отдельного явного одобрения).
- Неприкосновенная граница: старый `batches/T5-58/` не изменяется ни одним байтом (contract, POS/NEG, concepts, receipts, verdicts, мост, первые 9 промптов/рендеров). Новый вариант — отдельный ID **`T5-58-VOLT-2`**, отдельный каталог, в UI — **SUBLIMINAL — VOLT 2**.
- `tools/build_t5_58.py` не запускать и не модифицировать (привязан к старой партии). Отдельный безопасный import/build path.
- Без новых веток, только `v2-beta`; после каждого крупного технического этапа — commit + push + проверка remote SHA; никаких отчётов о готовности до проверки удалённого состояния.

## 1. Верификация фактов пакета — 27/27 PASS

Машинная сверка скриптом (вне репо) против live-дерева `v2-beta` @ `9462451`:

| Проверка | Результат | Детали |
|---|---|---|
| sha256 == upload | PASS | `ba43c422…` |
| Заголовки слотов P01..P33 | PASS | 33, порядок сплошной |
| POS-блоки 33/33 | PASS | ```text-блок у каждого слота |
| NEG-блоки 33/33 | PASS |  |
| OC=3 · MAIN=21 · EXP=9 | PASS | P01–P03 OC, P04–P24 MAIN, P25–P33 EXP |
| VOLT=12 · NICHE=7 · EXQUISITE=2 | PASS | §0-таблица подтверждена |
| VOLT 4×R + 8×R+ | PASS |  |
| NICHE 7×R (без принудительной эротизации) | PASS |  |
| EXQUISITE 2×R+, варианты ultra-VOLT / ultra-NICHE | PASS | P19 / P22 |
| EXP 9×R+ | PASS |  |
| OC 3×R+ (тройка повторена автором) | PASS | Luvv / Doe / Rue, `explicit_author_repeat` по §2 |
| Чередование жанров ≤3 подряд | PASS | max run = 3 (P08–P10 VOLT) |
| Карта §1.3 == карточки (21) | PASS | жанры/заявки совпадают построчно |
| Все ID-токены существуют в реестрах | PASS | 60 токенов: RPLUS×7 · VM×25 · ML×4 · CNT×4 · CROP×2 · EXPR×3 · A×14 · C×1 — ни одного отсутствующего |
| RPLUS-028/137/021 подтверждены в author-delta | PASS | author-delta-2026-12-13/17 |
| Условные механики не выдаются за standalone | PASS | rope (RPLUS-206), waterline (RPLUS-191), slime (RPLUS-170), living-shadow (RPLUS-164) честно помечены в §0.3/P22/P29/P30 |
| Канон-локи OC вербатим в POS | PASS | luvv/doe/rue против `data/appearance-locks.json` |
| Палитры 21/21 для MAIN | PASS | §6.3 |
| raw POS ≤220 слов до проводки (33/33) | PASS | max 216 (P22); после system-wiring — контроль в стадии C |
| §7.1.3 верен: pattern `^T5-[0-9]+$` | PASS | `schemas/batch-contract.schema.json:9` — суффиксный ID не пройдёт без минимального расширения |
| genre-enum слота знает EXQUISITE/OC/EXP | PASS | `["VOLT","EXQUISITE","NICHE","OC","EXP",null]` |
| §7.1.6 верен: `MAIN_GENRES=("VOLT","NICHE")` | PASS | `core/policy.py:763` — EXQUISITE в advisory не считается VOLT/NICHE |
| sort-key терпит суффикс | PASS | `_batch_sort_key` → T5-58 < **T5-58-VOLT-2** < T5-59 |
| Темы OC == старый T5-58 | PASS | Deja Vu Glitch / Body Language / Guilty Pleasure (user_topic дословно) |

## 2. Особые случаи (фиксируются для стадии C)

1. **`A8` встречается в пакете только как запрет** («Не присваивать `A8`: это open-shirt bare, а не waterline», P30) — в стеки не входит; в проводке не использовать, schema/gate gap показать явно, если hardening потребует A-code для waterline.
2. **`DEVICE: anticipatory shadow-room`** (P22) — уникальный прибор вне реестров; A-code для shadow garment не выдумывать (прямое указание брифа); при требовании A1–A34 от hardening — честный WARN/schema gap автору.
3. **C40** — легальный код каталога combos (50 комбинаций), используется P12/P27.
4. **EXP-протоколы**: у каждого EXP зафиксировать `exp_hypothesis` / `exp_variable` / `exp_expected` / `exp_falsification` + фактические carrier/mechanic IDs (§4); «зачесть» тест по одному вердикту нельзя.
5. **`rplus_hardening = true`, `rplus_hardening_fail` не включать** (§7.2) — диагностический слой без авто-фэйла; WARN/REPORT — технический сигнал, не author verdict.
6. **Отчёт обязан показать 10 R+ MAIN** (8 обычных VOLT R+ + 2 EXQUISITE R+), не занижать до 8 из-за `MAIN_GENRES`-ограничения отчёта (§0.4/§7.1.6).

## 3. Контрольные прогоны стека @ `9462451` (перед импортом)

- Сьют: **946 passed, 0 skipped** (369 subtests) — прилавок поднят в сессии, живой live-counter тест пройден.
- `t5.py validate` — **OK**, exit 0.
- `t5.py policy` — exit 0 (тройка Nier/Ruuj/Qwen по-прежнему ОЖИДАЕТ АВТОРА — к VOLT-2 не относится, тройка повторена прямым авторским указанием §2).
- `t5.py fund` — exit 0.
- Замороженные `T5-42-beta` / `T5-43` `law --check-only` — PASS, FROZEN-гард активен, таблицы не пишутся; канонические SHA байт-в-байт: receipt.json `6fbd3cf95c9fbb82` / `3f01a2ae8912379f` (сверены напрямую).
- Дерево чистое, `batches/T5-58/` не тронут (git status: только новые файлы ops/authoring/).

## 4. Вывод и следующий этап

Пакет **внутренне непротиворечив и принят к техническому импорту**: 27/27 фактов подтверждены против live-дерева, все 60 ID-токенов существуют в реестрах, канон-локи тройки вербатим, заявки автора зафиксированы как есть (без права творческой переписи, §7).

Далее — стадии технического импорта по §7.3 брифа, каждая с commit+push+verify remote SHA:

- **Stage A** — изолированный скелет: минимальное расширение schema-паттерна batch_id (`^T5-[0-9]+(?:-[A-Z0-9-]+)?$`, отдельные тесты), каталог `batches/T5-58-VOLT-2/`, contract.json (batch_id/title/mode/theme/standard 33), UI slug/title/мост; старый T5-58 байт-в-байт.
- **Stage B** — 33 concepts в порядке брифа + traceability (заявки автора — AUTHOR_LOCKED).
- **Stage C** — дословная сборка POS/NEG (33), проверка A-codes/technique/mechanic IDs, канон-локов, word budgets ≤220 после проводки (без молчаливого truncation), NEG-parity.
- **Stage D** — полный гейт-аудит LAW/policy/LAW6/rplus_hardening/readiness/recipe/species/EXP/traceability/rotation; gate-report с разделением claimed tier / machine advisory / технические предупреждения / неизвестное до рендера; автору — список 33 слотов и все POS/NEG; рендеров нет.
- **Stage E** — финальный handoff: UI (VOLT 2 бейдж/заголовок), экспорт, старый T5-58 и его первые 9 слотов байт-в-байт; отчёт с SHA всех этапов и remote HEAD.

**Definition of Done (§7.3)** — чек-лист брифа; пункт «Автор просмотрел все 33 собранные карточки и отдельно разрешил рендер» остаётся открытым до авторского решения — рендеры не запускаются.

## 5. STAGE A — изолированный скелет (исполнено, commit + push + verify)

**Schema (§7.1.3, минимальное расширение, разрешённое брифом):**
`schemas/batch-contract.schema.json` → batch_id pattern `^T5-[0-9]+$` →
`^T5-[0-9]+(?:-[A-Z0-9-]+)?$`. Надмножество старого паттерна: все исторически
валидные ID остаются валидными; сортировка/исторические партии не менялись.
Факт по прецеденту: каталог `T5-42-beta` несёт в contract.json базовый
`"T5-42"` — суффикс beta жил только в имени каталога/slug прилавка, поэтому
schema-регрессий истории нет; `T5-58-VOLT-2` — первый schema-валидный
суффиксный batch_id (имя каталога == batch_id).

**Slug/UI/мост:** `tools/export_v2_ui.py::build_bridge` строит slug и имя
файла из batch_id как есть (`"slug": batch_id`, `{batch_id}.md`) — суффиксный
slug проходит без правок (прецедент T5-42-beta на полке); API-роут
`/api/t5/batches/[slug]` динамический; заголовок берётся из contract.title —
`"SUBLIMINAL — VOLT 2"` появится на полке при доставке (Stage E, V2-STATE).

**Новые регресс-тесты** `tests/test_batch_id_suffix_2026_12_23.py` (8):
1. паттерн принимает T5-58 / T5-42 / T5-58-VOLT-2 / T5-58-A-2;
2. паттерн отвергает lowercase-суффиксы, пустые/двойные дефисы, мусор;
3. надмножество старого `^T5-[0-9]+$` (история не теряется);
4. jsonschema-валидация синтетического ПОЛНОГО контракта (33 concepts +
   33 slots, batch_id T5-58-VOLT-2) на расширенной схеме — PASS;
5. **МАНИФЕСТ-ГРАНИЦА старого T5-58**: SHA-256 всех 10 файлов
   (contract/T5-58.md/brief/concepts/gate-report/rating-table/exp-protocols/
   receipt/traceability/verdicts) зафиксированы — любое изменение старой
   партии ловится тестом (§0 брифа, «ровно таким, каким был»);
6. в старом T5-58 не появляются новые файлы;
7. сортировка `_batch_sort_key`: T5-57 < T5-58 < T5-58-VOLT-2 < T5-59,
   T5-42-beta < T5-43 — без изменений;
8. slug-инвариант моста (`"slug": batch_id`).

**Контроль:** сьют **954 passed · 0 skipped** (946 + 8 новых; прилавок жив)
· validate OK · policy exit 0 · fund exit 0.

**Почему каталога batches/T5-58-VOLT-2/ ещё нет:** schema требует ровно 33
concepts/slots (minItems/maxItems), а `core/policy.py` (rotation/
oc_participation_history) читает ВСЕ contracts/ из batches/ — заглушка сломала
бы policy/сьют. Каталог создаётся в Stage B полным (33 concepts), без
промежуточных заглушек. Старый T5-58 байт-в-байт (тест-манифест зелёный).

## 6. STAGES B+C — concepts + traceability + дословный POS/NEG (commit `695d801`, remote верифицирован)

Новый отдельный билдер `tools/build_t5_58_volt2.py` (старый `build_t5_58.py` не
тронут): источник — инжестнутый бриф (парсинг без копипасты), **машинный
verbatim-ассерт**: собранный typed POS каждого из 33 слотов == блоку брифа
посимвольно — ни одной творческой замены. NEG: бриф-специфичные гарды дословно;
юниты, которые система добавляет сама (база-43 + core-15 + optional-28 +
анти-морда видов из `core/species.py`), отфильтрованы — иначе negBase-гейт
честно ловит дубли (гвард продолжает действовать через базу). Канон-body
тройки OC — вербатим канона ядра (прецедент T5-58: те же персонажи).

- `batches/T5-58-VOLT-2/`: contract.json (33 слота, schema-валидация
  jsonschema — **0 ошибок**), traceability.json (traceability/1, 33 записи,
  заявки/жанры/POS/NEG/локи — AUTHOR_LOCKED; deviations 0), brief.md,
  exp-protocols.md (9 EXP: гипотеза/переменная/контроль/фальсификация/
  pos_expression), T5-58-VOLT-2.md (промпты), gate-report.md, rating-table.md,
  receipt.json.
- Recipe-поля не заполняются: авторский POS уже несёт конструкции стека
  (системная проводка механик вставила бы дубли +75..+104 слов — поймал H6).
- Production: 20 различных поз (только проходящие гейт опоры), 25 палитр
  вне окна ротации T5-56/57/58, камеры с клетками ≤4, биты канонического
  пула, cast-cards перегенерирован (производный реестр).
- POS-бюджет после проводки: max 228 (P01 = 200 авторских + 28 канон-раса
  R42 Luvv — конфликт «pos_tags R42 vs лок», унаследованное отклонение №2
  старого T5-58, вынесено на авторский ремонт; молчаливого truncation нет),
  avg 146.

## 7. STAGE D — полный гейт-аудит (LAW/policy/LAW6/rplus_hardening/readiness/recipe/species/EXP/traceability/rotation)

Итеративная доводка до устойчивого состояния: биты → канонический пул;
diversity-клетки D×A ≤ 4; опора позы (P03 T5-47) — picker с репликой гейта,
pose_ref ставится только при проходящей позе (иначе None — авторский POS
самонесёт позу); oc_topics: realization/scene_reasoning со POS-дословными
якорями и **swap-тест** (взаимно-уникальные токены тройки) — PASS.

**Итог Stage D: FAIL 17 · WARN 475 · verdict FAIL (receipt
`8cb25c052d2983a7…`), и все 17 FAIL — ОДИН класс:**

- **negBase «гард X глушит собственный POS-юнит»** ×17: авторский NEG несёт
  гарды-двойники POS-отрицаний («camisole» ↔ POS «no bra or camisole
  underneath» §0.3.7 брифа; «portal» ↔ «without a portal»; P30
  «one-piece swimsuit/bikini top/shirt» ↔ «no one-piece swimsuit, no bikini
  top, no bra, no shirt»; P33 «towel» ↔ «no towel»). Гейт-проверка —
  substring, NEG-идиомы «POS отрицает, NEG запрещает» не видит. Семантически
  гарды ЗАЩИЩАЮТ конструкцию (принуждают отсутствие), не глушат её — но
  §7 брифа («без права творческой переписи») запрещает мне править и POS, и
  NEG. **Класс задокументирован для авторского решения**: (а) принять как
  защитный дубль (рекомендация — семантически гард корректен), (б) снять
  17 гардов из NEG брифа, (в) переформулировать POS-отрицания. Рендер-гейт
  §7.1.8 в любом случае требует явного апрува автора.

WARN 475 (бюджет 60 превышен — решение за автором, прецедент T5-58: WARN 71):
format «строка POS > 400 знаков» (25) — длинные клаузы автора; prose-
недостаточность полей фонда (identity/body пустые у фонда — канон-норма);
инверсные гарды-состояния («tray not attached…») — тот же substring-класс
в WARN-секции. LAW/NEG/LAW6/rplus_hardening/readiness/rotation — REPORT
без блокирующих находок сверх списка.

Контроль: сьют **954 passed · 0 skipped** · validate OK · policy exit 0 ·
fund exit 0. РЕНДЕРОВ 0.
