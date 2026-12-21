# T5-57 «AFTERIMAGE: THE EYE KEEPS THE LIGHT» — ТЕХНИЧЕСКАЯ СБОРКА (AUTHORING STAGE 1)

**Задание автора (2026-12-22):** «собирай давай» — авторский апрув чек-листа
§6 брифа AFTERIMAGE (снятие HOLD, установленного Stage 0 приёмки 093d957);
результаты — в гит (обязательно); по окончании — запуск UI.
**Бриф:** `ops/authoring/T5-57-AFTERIMAGE-CREATIVE-BRIEF.md`
(sha256 `23ac5851bdc11888…` — инжест Stage 0, байт-в-байт с upload).
**Baseline:** `origin/v2-beta` = `037f08e` (= HEAD на старте сборки);
рабочее дерево чистое.

---

## 1. Что собрано

CLOCK-батч **T5-57 AFTERIMAGE: THE EYE KEEPS THE LIGHT** (бриф автора
2026-12-21 → техническая сборка Илона; North Star §0: перцептивный
остаток яркого стимула — источник погас, глаз ещё несёт его геометрию;
positive/negative фазы по guardrails; след в поле зрения, НЕ спроецирован
физически; фосфор CRT ≠ сетчатка различён в P18/P33; без универсальной
длительности).

**Состав (33 = 3 OC CANON + 21 MAIN + 9 EXP):**
- **Тройка OC** (темы вербатим, полные locks FAIL 0, adult_markers не
  добавлены — «Do not invent an age marker»): P01 GHOSTRUNNER/Lua (R+ ·
  трос курьера A6 — раннер-костюм как явная смена против канонного
  траурного платья) · P02 REMNANTS OF WAR/Miyu (R · жетон-пластина
  мёртвой станции связи, гетерохромия red/blue не развёрнута) ·
  P03 FUJIWARA FIRE — THE LACQUER GEISHA/Mab (R · жёсткая лаку-оболочка,
  веер-ветрозаслон, фарфор читается против огня).
- **21 MAIN** — 21 различная механика последействия: строб-грид (P04),
  студийная вспышка (P05), сварочная дуга (P06), фотобудка (P07), маяк
  (P08), стадион (P09), пит-лейн (P10), витраж (P11), фейерверк (P12),
  неон-блэкаут (P13), бэкстейдж (P14), ночной поезд (P15), проектор
  (P16), лазер-гексагон (P17), CRT-фосфор (P18), печь (P19), светофор
  (P20), биолюм (P21), флюоресцент (P22), пинхол-серп (P23), последний
  фонарь (P24). Recycling аномалий узнавания T5-56 (зеркальный лаг,
  следы, паузы помех, пустое платье, кассета) — нет; призраков-двойников
  в кадре — нет (anti брифа §0).
- **9 EXP** — девять одиночных проб (один слот = один вопрос = одна
  переменная; протоколы новой схемы question/pos_expression/
  falsification; pos_expression в POS дословно — урок E1 T5-55):
  компляментарный тон (P25), положительная фаза (P26), края (P27),
  вырезы трафарета (P28), счёт импульсов (P29), привязка к полю зрения
  (P30), контрастное поле (P31), воспринимаемая дистанция (P32),
  сетчатка vs фосфор (P33).

**Рейтинги:** 11 R+ (3 OC + 6 MAIN + 4 EXP) / 16 R / 3 PG-13 / 3 SFW;
X не целевой (LAW §2). Все 11 R+ — standalone-носители канона Коула
(A3/A5/A6/A7/A12/A14/A20/A23/A26/A28/A29, каждый ровно один раз в
партии); **тейп-семьи в партии 0** — доля tape среди R+ MAIN = 0/6 = 0%
≤ 30% soft (бриф не назначил ни одного тейп-носителя).

**Жанры MAIN: 12 VOLT + 9 NICHE** — документированное минимальное
отклонение от плана брифа «13 VOLT + 8 NICHE»: P18 PHOSPHOR заявлен
брифом VOLT/PG-13, но гейт check_volt_minimum_rating (директива
2026-12-12 §2, живая ветка) требует VOLT ≥ R, а бриф §0 сам запрещает
поднимать заявку ради таблицы («not permission to falsify the VOLT
floor or raise a requested rating»). Преимущество — вербатим-заявке:
P18 собран NICHE с заявкой PG-13 (прецедент T5-56 P23).

**Species:** 15 слотов из 33 (12 MAIN + 3 EXP), advisory-полоса 15–17;
все расы различные (R16/R18/R29/R02/R36/R38/R12/R21/R32/R04/R39/R03 +
R22/R08/R24); тройка OC рас не несёт (канон Lua/Miyu/Mab без species);
R01/R30 не назначались; BAN не задействованы.

## 2. Собранные артефакты (batches/T5-57/)

| Файл | Назначение |
|---|---|
| `contract.json` | контракт партии (CLOCK, LAW-2.2/NEG-2/SPECIES-1, rplus_hardening, проводка visual_recipe_apply + species_pos_wiring) |
| `traceability.json` | **матрица трассируемости ДО билдера** (схема traceability/1, brief_hash = sha256 брифа, 33 записи 1:1, ядро замысла AUTHOR_LOCKED, deviations = 0) — механизм H7 читает её в build |
| `T5-57.md` | промпты 33 слотов (POS после проводки рецепта/Species) |
| `concepts.md` | концепты партии |
| `gate-report.md` | все гейты: FAIL 0 · WARN 48 (бюджет 60) · READINESS: ENGINEERING **PASS** / AUTHORING NEEDS_AUTHOR_REVIEW / RENDER NOT_RENDER_VERIFIED · POS-БЮДЖЕТ 0/33 превышений |
| `receipt.json` | вердикт **PASS**, sha `da95761c32220d8c`, law_profile LAW-2.2 |
| `brief.md` · `exp-protocols.md` | авторская сводка · протоколы 9 EXP |
| `rating-table.md` | рейтинговая таблица (LAW-гейт, epoch-честная) |
| `verdicts.md` | шаблон вердиктов (0 отмеченных `- [x]`; заполняет автор после рендера) |

`tools/build_t5_57.py` — билдер партии (преемник build_t5_56.py):
все досборочные гейты — ассерты ДО записи (LAW6 §1+канон у 11 R+,
проводка реестр→POS дословными формулами, EXP-протоколы новой схемы,
rplus_composition H5, позы/палитры/клетки D×A ≤4, species-полоса,
гигиена гардов ≤4, oc_topics swap-тест, политика FAIL 0); **H6
dry-run**: финальный POS-бюджет ≤ 220 слов/слот ПОСЛЕ ВСЕЙ проводки
проверяется каноническим prepare_contract ДО записи контракта
(итог: max 219/avg 203, превышений 0) — требование брифа §5
«Count after all wiring. No silent trimming» исполнено.

`data/cast/character-cards.json` — перегенерирован производным
builder'ом (D3-гигиена: +T5-57 в списке партий; тест
test_rebuild_idempotent зелёный).

## 3. Контрольные прогоны

- **Сьют:** `python3 -m unittest discover -s tests` — **946 OK + 1 skip**
  (skip — `test_live_rplus_and_counter`: прилавок не поднят в момент
  прогона; после запуска UI проходит живым — см. Stage 0 §5).
- `validate` — OK · `policy` — exit 0 · `fund` — exit 0
  (cards_total 617).
- `law T5-57` — 32 наблюдения REPORT-уровня (LAW2 ×11: R+ без пола
  приказа — все 11 standalone, тейп-семьи нет по дизайну; LAW4 ×11:
  advisory ниже заявки R+ — inherent честным носителям, «заявка ≠
  advisory ≠ факт»; LAW5 ×5: группы одинаковых advisory-счётов) —
  тот же канон-паттерн, что у T5-56 (37 read-only); перевод в FAIL —
  решение автора. Рейтинговая таблица записана.
- **Замороженные verify-only:** T5-42-beta PASS sha `6fbd3cf95c9fbb82` ·
  T5-43 PASS sha `3f01a2ae8912379f` — байт-в-байт, файлы не тронуты.
- `build T5-57` — **PASS · FAIL 0 · WARN 48** (бюджет 60; классы WARN
  — rplusMatrix у 4 EXP-носителей без СУММА-матрицы, prose
  недостаточности 11 R+ standalone (регекс знает tape/handbra-семьи),
  diversity beats/affects 3/3 (канон T5-56), свет-гарды — все
  документированы, прецеденты T5-56).

## 4. TRACEABILITY (H7) — сработала

Матрица построена ДО билдера (`batches/T5-57/traceability.json`,
схема traceability/1): 33 записи 1:1 со слотами; ядро замысла каждого
слота — AUTHOR_LOCKED (central_concept/action_event/scene_location/
genre/requested_rating; OC-темы и локи; EXP-протоколы — question/
variable/criterion/falsification); технические выборы (поза/палитра/
свет/механики/вид/beat/affect) — TECHNICAL_CHOICE; **deviations = 0**
(отклонений AUTHOR_LOCKED нет; жанровый нюанс P18 — гейт VOLT≥R при
вербатим-заявке, задокументирован в контракте/матрице, тихой подмены
нет). `validate_traceability` + `deviation_holds` в build — чисто.

## 5. Статус

**DRAFT — READY FOR AUTHOR GENERATION** (НЕ delivered): рендер-проход
не начат, фактический тир неизвестен до вердикта автора; dual score
EXP заполняет автор после рендера. AUTHORING_READINESS =
NEEDS_AUTHOR_REVIEW (32 LAW-наблюдения REPORT-уровня без disposition —
канон честного advisory; перевод в FAIL — авторское решение).

**Авторские шаги после сборки (не agent-задачи):** рендер 33 слотов →
вердикты (verdicts.md) → rating-table по факту; CI-установка (PAT с
workflow scope / web UI — ops/hardening/github-workflow-ci.yml.txt
готов).

## 6. Что НЕ делалось (запреты — соблюдены)

generation-входы (thread5/ READ ONLY, prompts-канон) — не тронуты;
batches/ истории (включая T5-56 reference-only) — не тронуты
(T5-42-beta/T5-43 verify-only байт-в-байт); author-delta-*.json,
вердикты, ratings — не тронуты; изображений — 0; новых зависимостей в
репо — 0; force push — 0; ветка только v2-beta; PAT не печатался и не
коммитится; LAB-флагов партия не несёт (CLOCK); матрица трассируемости
не фабрикована задним числом для истории (механизм H7 — для будущих
партий, применён к T5-57 впервые).

## 7. Git

Изменения: `tools/build_t5_57.py` (билдер), `batches/T5-57/**` (9
артефактов), `data/cast/character-cards.json` (производный реестр,
D3), этот отчёт, запись в `ops/night-shift/WORK-QUEUE.md` (аддитивно).
Секреты: `github_pat_`/`ghp_`/`gho_` по новым файлам — 0 совпадений.
Коммит и push в `origin/v2-beta`; SHA записи в WORK-QUEUE вписывается
follow-up коммитом (прецеденты 798345b/56d55d3/037f08e).
