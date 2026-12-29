# THREAD5.1 FLASH — FLASH-B05 «BEAUTIFUL DAMAGE» — карта происхождения (PROVENANCE)

Статус: КАРКАС СОБРАН ИЗ ВЕРИФИЦИРУЕМЫХ ДАННЫХ. Карточка создана 2026-12-29 по
задаче автора (FLASH-B05 — BEAUTIFUL DAMAGE, PRODUCTION AUTHORIZATION EXECUTE).
Источники — задача автора (этот диалог), канон-файлы (specs/oc-canon.json canon
2.18.0, data/characters.json, data/species.json 74 записи, data/facelock.json
v1.1.0, specs/palettes.json 335), docs/ (FLASH-PRIMER, RATING-KNOWLEDGE,
NEG-BASE, OC-CANON, FACELOCK-CONTROL, FACELOCK-VARIABILITY-REPORT, B01–B04
батчи), tools/facelock.py (контракты доставки) и блок Грега `24c016a`
(inbox/FLASH-B05-GREG.md). Ничего не выдумано задним числом; вердикты автора —
в §7 после рендеров.

ПРИМЕНЁН РЕМОНТНЫЙ ПАКЕТ АВТОРА (2026-12-29, inbox/FLASH-B05-REPAIR.md):
F05-02 и F05-05/07/09/11/13/15/17/19 заменены независимыми production-картами,
A/B-эксперимент отменён (§5), проводка обновлена (§6). POS/NEG пакета —
verbatim; недостающие юниты FaceLock-доставки дозаполнены в identity-зону
(список вставок — §6), сценический текст не менялся.

## 1. Атрибуция и FaceLock аудит (задача автора §6)

- **F05-01…03 (OC), F05-04…21 (MAIN), F05-25…30 (EXP) — Илон (27 слотов).**
- **F05-22…24 (MAIN) и F05-31…33 (EXP) — Грег.** Фрагмент `24c016a`, включён
  verbatim: POS/NEG байт-в-байт, мета «MAIN · VOLT · R+» и т.д. как в фрагменте,
  THESIS собран из Hook фрагмента (прецедент сборки B04); правок POS/NEG нет.
- **Аудит FaceLock (старая vs текущая), выводы без рефакторинга:**
  1. Старый FaceLock = T4-ядро (anime eyes plain, NEG-пара «3d face, realistic
     facial structure», приказ автора 2026-12-12) + FACE-ран T5-38/39 последней
     строкой POS (хвост — слабая позиция) + гейт-фантом, который никогда не
     существовал (честность-заметка v1.34.0). Изолированного A/B ядра не было.
  2. Удачное из старого, что сохранено и работает: NEG-пара стиля (ядро NEG-2,
     жива в v1.1.0 Core и в каждом FACE-слоте B05 после флооров) и форма
     «stylized 2D anime face» как якорь прозы (lineage-статус, реисепты T5-38/39).
  3. Текущий v1.1.0 (задача B04 PART 1): Core без форму-фиксаторов (анти-клон
     закон), 5 профилей, 25 акцентов (кап 2), 7 несовместимых пар, identity-зона
     размещения вместо хвоста, ретро-блоклист, year-аудит. B04 провёл Матрицу C
     в производство (22 FACE-слота). Ничего из этого B05 не меняет: проводка
     продолжена (см. §6), глобальный рефакторинг не проводился — рендерных
     доказательств для него нет.
  4. Структурное разнообразие лиц в B05 обеспечено проводкой: 6 структурных
     измерений v1.1.0 задействованы (форма лица round, щёки full/hollow, брови
     thick/thin, нос defined, губы full) + глазные вариации аддендума (sanpaku,
     jitome) + профильные пакеты (tareme/tsurime/half-closed/lipstick/sparkling).
     Контрастные измерения собраны в разные слоты; противоположности в один слот
     не ставились (валидатор).
  5. Manhwa/cartoon drift: специального NEG-гарда в репо НЕТ и не было (проверено
     grep по batches/docs/rplus-calibration — 0 вхождений manhwa/webtoon/semi-
     realistic). В рендер-доказательствах такого дрейфа на полке B01–B04 не
     зафиксировано, поэтому глобальный NEG-тег против дрейфа НЕ добавлялся
     (правило: без рендер-доказательства правило не создаётся). Действующий
     стилистический гарда — пара «3d face, realistic facial structure» + anti-wash
     «washed-out, faded colors» + retro-блоклист POS. Если на рендерах B05
     появится manhwa/cartoon-дрейф, точечная мера — локальный NEG слота
     («manhwa, webtoon style, semi-realistic»), решение за автором по факту.
  6. Кукольные лица: KIN-природа (R15 Porcelain-doll в F05-04/05 — шарниры,
     фарфор, шовные линии) — species-слой канона, существовавший до FaceLock;
     в аудит FaceLock-регрессий НЕ записывается. Doll-контент в B05 изолирован
     в паре кинцуги и не смешивается с FACE-профилями (FACE:soft задаёт
     рисовку, вид задаёт материал).
  7. Языковая вариативность глаз «последних добавлений» (закон автора: дали
     отличный результат) сохранена целиком: tareme/tsurime/jitome/sanpaku/
     half-closed/narrowed/sparkling/long-eyelashes — в B05 используются, но
     без самоповторов соседних слотов.

  Дополнение 2026-12-29 (после вербальной приёмки B04 автором): пункт 5 выше
  отражал состояние на момент сборки B05; теперь стилевой дрейф и кукольные
  глаза на B04-рендерах автором зафиксированы (F04-04/05/06/13/14/15 — глаза/
  стиль, F04-09 — юные пропорции лица, референсы удачных глаз F04-26/28).
  Глобальных правок FaceLock не внесено; разбор причин, минимальные
  предложения и контролируемый тест — docs/FACELOCK-B04-RENDER-ANALYSIS.md.
  Проводка B05 стакам не противоречит: youth-геометрия нигде не стакается
  (round-face и full-cheeks не встречаются в одном слоте), декоративные
  глазные акценты не остаются единственным глазным сигналом. Вердикт по
  различимости структурных акцентов — §7 после рендеров.

## 2. OC-тройка (тема → персонаж — явное назначение по задаче автора)

| Тема автора | Персонаж | Обоснование канона | Что НЕ повторено |
|---|---|---|---|
| F05-01 BROKEN HALO (R+) | Nun Harrow | единственный «сакральный» OC ростера: монашеская рама лица, полумесяц, псалтырь — нимб собран из треснувших витражных сегментов на смещённой проволоке (сломанный предмет в её родном регистре часовни); R+ по канонной форме В44 — облачение распахнуто у груди, собрано брошью | нимб не «золотой обруч с трещиной»-клише; очки/полумесяц/псалтырь не сняты (анти_shield); witch-kin огонь — один сигнальный, не декоративный файер-шоу |
| F05-02 MAINTENANCE (R+) | Nier | РЕМОНТНЫЙ ПАКЕТ 2026-12-29: AU-мехамусуме «Open Chassis» — почти полная разборка на сервисном столе (снятая броня, раскрытый торсовый каркас, открытая механическая спина, жгуты проводов, часть девяти хвостов открыта по сегментным рамам); тихое лисье лицо читаемо. Разборка объявлена alternate-universe interpretation — канон органической fox-kin не переписывается | девять хвостов доставлены («nine massive fox tails», NEG: single/two/three/extra tails); лисья идентичность (fox ears, lacquer-red eyes) — verbatim пакета; счётчик species-токенов информационно видит 1 слот с видом: литеральный токен «nine tails» не подстрока нового POS, гейты не затронуты |
| F05-03 PRETTY UGLY (R+) | Ruuj | некрасивое держит красивое: осушенный фонтан, ил и нефтяная плёнка против перламутра кожи; жабры-пёрышки розовеют под весом воды — расовый закон «flush with load» как эмоция кадра | «грязная девушка»-клише обойдено: грязь — среда, струи смыва прочерчивают кожу; CL-DR-08 чёрное платье с разрезом — канон |

Канон VERBATIM в identity-зоне POS (сигнатурные токены первых ~10 тегов);
anti_shield + neg_additions VERBATIM в NEG; adult woman в OC-промптах нет;
канон между OC не перемешан; tarot/element/zodiac реестра в промпты НЕ перенесены
(usage_policy oc-canon.json). Интерпретация MAINTENANCE на organic fox-kin: вся
«разобранная конструкция» вынесена в док-оборудование (rig/панели/крепления/
кабели), тело не разбирается — иначе нарушался бы канон вида; решение отмечено
автору на вето в §7. РЕШЕНИЕ АВТОРА (2026-12-29): вето реализовано заменой —
F05-02 переписан ремонтным пакетом в AU-мехамусуме «Open Chassis»
(alternate-universe interpretation); пункт §7 «принять/вето» закрыт заменой промпта.

## 3. Палитры (каталог, один доминант + один акцент на кадр; ни одной из B01–B04)

| Слот | Палитра | Настроение |
|---|---|---|
| F05-01 | P51_RAIN_STAINED_GLASS | cathedral_rain_sacred |
| F05-02 | P217_URUSHI_LACQUER | палитра сохранена (пакет её не менял): pearl-белый стол/титан/керамика, один лак-красный диагностический глоу |
| F05-03 | P158_INSECT_SHELL_IRIDESCENT | the_shed_skin_world |
| F05-04 | P187_BONE_PORCELAIN | relic-case calm — bone-pale fields, warm porcelain skin-light, one thi |
| F05-05 | P185_SALT_GLASS | salt-glass pale light over oxblood velvet — минерализовавшаяся роскошь купальни (пакет) |
| F05-06 | P107_LAST_WALTZ_AMBER | one-more-song-then-the-door |
| F05-07 | P110_RIPOSTE_SILVER | cold silver reflections, deep navy shadows, one pale champagne highlight (пакет) |
| F05-08 | P60_FIRE_ASH | fire_ash_aftermath |
| F05-09 | P78_RUST_LULL | rust-orange and old-brass, patina-green shadows, one narrow warm shaft (пакет) |
| F05-10 | P72_OPIUM_PLUM | drugged_decadent_lull |
| F05-11 | P163_VERDIGRIS_PATINA | muted copper and patina-green with a single oxblood rose (пакет) |
| F05-12 | P95_SPELLBOUND_LINEN | linen_that_remembers_the_spell |
| F05-13 | P196_INK_LETHE | ink-black bleeding into paper-ivory fields, one vermilion route line (пакет) |
| F05-14 | P183_VAULT_INK | vault-dark — ink-black air, brass dials striking thin lines, ivory pap |
| F05-15 | P192_BRONZE_COIL | aged bronze and umber, one vivid red ribbon (пакет) |
| F05-16 | P167_MOSS_GOLD | moss-gold wash — deep moss green under warm gold light, bark-brown str |
| F05-17 | P174_ROSE_WINDOW | rose-window pink and plaster ivory with muted gold pigment (пакет) |
| F05-18 | P162_GASLIGHT_BRASS | warm brass-gaslight wash — lamplit amber and burnished brass, soot in  |
| F05-19 | P168_INK_SILVER | monochrome ink-blue and silver, one darkroom-red point (пакет) |
| F05-20 | P53_OPULENT_DECADENCE | opulent_decadence_ripe |
| F05-21 | P106_VELVET_ALIBI | the-dress-answers-later |
| F05-25 | P254_SHOUSUGIBAN_CHAR | обжиг-хранитель: уголь ест блики, живая доска — единственный тёплый ак |
| F05-26 | P135_EMBER_STUDY | the-hand-that-never-arrives |
| F05-27 | P104_HUSH_GREEN | libraries-keep-hours |
| F05-28 | P159_GILDED_LAND_WARM | the_warmth_that_was_bought |
| F05-29 | P184_PEACH_RANSOM | peach-flesh warm — amber-fruit light over cream skin, one soft plum br |
| F05-30 | P228_OILED_SILK | slow_gloss_hunger |
| F05-22…24, F05-31…33 | — (блок Грега) | палитры в тексте фрагмента вербатим |

## 4. EXP F05-25…30 — пять частей каждой пробы (гипотезы НЕ подтверждены)

| Слот | Hypothesis | Mechanism | Camera | Expected | Failure |
|---|---|---|---|---|---|
| F05-25 | медленный пепел + одна лента держат R+: пыль читается атмосферой, не одеждой | A3 лента под грудью + half-removed халат как второй носитель; пепел — состояние среды | side three-quarter среди оседающего пепла | лента и кромка халата читаются носителями; пепел — фактура кожи | пепел густеет в туман и прячет носитель / читается серой одеждой |
| F05-26 | застывший воск-камея = привязанный носитель; форма-медальон читается украшением | капли-камеи точно на груди + жемчужная нить как второй носитель | frontal chest-level close | две камеи симметричны, кромки глянцевые; R+ без X | воск заливает торс сплошь / читается грязью, не ювелиркой |
| F05-27 | полупрозрачная сырая бумага держит R+: оттиск читается поверхностью, не цветом под ней | прилипшие страницы (привязанный носитель) + шёлковый пояс (A6-родич) | profile close у читального стола | кромки бумаги просветают без цвета; оттиск букв — фактура | бумага высыхает и отваливается / соски читаются цветом сквозь бумагу → X-механика |
| F05-28 | плотная сетка нитей-наследия читается носителем R+, а не россыпью бижутерии | слои strand-net от ключиц до sternum + plunge-геометрия как второй носитель | high three-quarter сверху в открытый сундук | сетка плотная, но ключица и линия груди читаются | нити рассыпаются хаосом / прячут всё → huge object hiding everything |
| F05-29 | принт-краситель в форме одежды держит R+ (CONDITIONAL семья body paint) | stain-print bralette-силуэт + открытый халат-рамка | three-quarter medium у кухонного стола | форма бралетта симметрична, кромки мокрые; читается вещью | принт плывёт в грязь / читается как настоящая одежда → не носитель |
| F05-30 | разошедшаяся вышивка поверх банде: бахрома — фактура, носитель остаётся (A18-родич) | банде (носитель 1) + half-removed корсет (носитель 2) + нити как декоративный слой | close three-quarter вдоль линии корсета | нити падают редким приграничным слоем, банде читается | нити уплотняются в занавес и топят носитель / рисуют соски поверх ткани → X-риск |

## 5. Danbooru tag experiment — ОТМЕНЁН (ремонтный пакет автора, 2026-12-29)

A/B-дубли и NEG-пробы вытесняли production-карты: 8 из 18 MAIN-слотов были
вариантами пар, ещё 2 — NEG-пробами. Пакет (inbox/FLASH-B05-REPAIR.md) отменил
механику полностью:

- контрольные слоты F05-04/06/08/10/12/14/16/18 остались самостоятельными
  картами (промпты не тронуты; историческое слово «КОНТРОЛЬ пары» в тезисах
  сохранено verbatim — очистка возможна отдельной правкой по слову автора);
- вариантные слоты F05-05/07/09/11/13/15/17/19 заменены восемью независимыми
  сценами (POS/NEG пакета verbatim);
- F05-20/21 очищены от «score_9»/«score_8_up» в NEG и от NEG-экспериментного
  слова в тезисах; концепты остались самостоятельными картами.

Победителей тегов НЕ объявлено, ни один тег не валидирован (рендеры пар не
проводились). Будущие тег-эксперименты — отдельный небольшой непроизводственный
микротест, не за счёт production-слотов (кандидат формы — контрольная серия
T1–T3, docs/FACELOCK-B04-RENDER-ANALYSIS.md §6).

## 6. FaceLock проводка (v1.1.0 продолжение — без рефакторинга)

| Слот | Токен | Зачем |
|---|---|---|
| F05-04 | FACE:soft+full-cheeks | мягкая округлая геометрия; акценты: full cheeks |
| F05-05 | FACE:sharp+sanpaku | собранная острая геометрия; акценты: sanpaku |
| F05-06 | FACE:elegant+full-lips | утончённые пропорции; акценты: full lips |
| F05-07 | FACE:soft+jitome | мягкая округлая геометрия; акценты: jitome |
| F05-08 | FACE:elegant+thin-eyebrows | утончённые пропорции; акценты: thin eyebrows |
| F05-09 | FACE:core+defined-nose+sanpaku | чистый Core + акценты без профильной геометрии; акценты: defined nose, sanpaku |
| F05-10 | FACE:mature+hollow-cheeks | зрелые пропорции лица; акценты: hollow cheeks |
| F05-11 | FACE:elegant+thick-eyebrows | утончённые пропорции; акценты: thick eyebrows |
| F05-12 | FACE:core+defined-nose+full-lips | чистый Core + акценты без профильной геометрии; акценты: defined nose, full lips |
| F05-13 | FACE:mature+defined-nose | зрелые пропорции лица; акценты: defined nose |
| F05-14 | FACE:sharp+thick-eyebrows | собранная острая геометрия; акценты: thick eyebrows |
| F05-15 | FACE:dreamy+full-cheeks | shoujo-декоративная эстетика; акценты: full cheeks |
| F05-16 | FACE:dreamy+round-face | shoujo-декоративная эстетика; акценты: round face |
| F05-17 | FACE:core+full-lips | чистый Core + акценты без профильной геометрии; акценты: full lips |
| F05-18 | FACE:off | единственный off-слот (контроль без face-слоя) |
| F05-19 | FACE:elegant+sanpaku | утончённые пропорции; акценты: sanpaku |
| F05-20 | FACE:core+defined-nose+sanpaku | чистый Core + акценты без профильной геометрии; акценты: defined nose, sanpaku |
| F05-21 | FACE:elegant+sanpaku | утончённые пропорции; акценты: sanpaku |
| F05-25 | FACE:mature+defined-nose | зрелые пропорции лица; акценты: defined nose |
| F05-26 | FACE:core+full-lips | чистый Core + акценты без профильной геометрии; акценты: full lips |
| F05-27 | FACE:elegant+thick-eyebrows | утончённые пропорции; акценты: thick eyebrows |
| F05-28 | FACE:soft+jitome | мягкая округлая геометрия; акценты: jitome |
| F05-29 | FACE:dreamy+full-cheeks | shoujo-декоративная эстетика; акценты: full cheeks |
| F05-30 | FACE:sharp+sanpaku | собранная острая геометрия; акценты: sanpaku |

Распределение (после ремонтного пакета): 23 FACE-слота (elegant×6, core×5,
soft×3, mature×3, sharp×3, dreamy×3) + FACE:off F05-18 (единственный off);
CAP 2 соблюдён; несовместимые пары не собраны (валидатор); delivery каждого
токена проверяется preflight (fail до рендера при потере юнита).
Дозаправка доставки (пакет задал POS прозой без полных юнитов профилей;
сценический текст не тронут): F05-05 POS += tsurime, narrowed eyes / NEG +=
tareme; F05-07 POS += tareme, small nose, small mouth / NEG += tsurime;
F05-11 и F05-19 POS += long eyelashes, pointy chin, small nose; F05-13 POS +=
half-closed eyes, lipstick, defined jawline; F05-15 POS += sparkling eyes,
long eyelashes, large soft gaze. F05-09/F05-17 (core-токены) доставлялись
пакетом как есть.

## 7. Вердикты автора — рендер-приёмка (заполняется после рендеров)

- Пары A/B — ОТМЕНЕНЫ ремонтным пакетом 2026-12-29 (§5); вердикт по тегам не требуется.
- NEG-пробы score_9/score_8_up — сняты ремонтным пакетом (F05-20/21 очищены).
- FaceLock: различимость структурных акцентов на B05-полке (eye pass) — в силе.
- OC-тройка: попадание в тему (BROKEN HALO / MAINTENANCE / PRETTY UGLY) — в силе.
- Решение по интерпретации MAINTENANCE — РЕШЕНО автором заменой: F05-02 → AU-мехамусуме «Open Chassis» (§2).
- Перерендер: только F05-02 и F05-05/07/09/11/13/15/17/19; остальные промпты и уже сделанные рендеры не менялись.
