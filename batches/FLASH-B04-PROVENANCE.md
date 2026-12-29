# THREAD5.1 FLASH — FLASH-B04 «ENDLESS VOID» — карта происхождения (PROVENANCE)

Статус: КАРКАС СОБРАН ИЗ ВЕРИФИЦИРУЕМЫХ ДАННЫХ. Карточка создана 2026-12-28 по
задаче автора (FLASH-B04 — ENDLESS VOID: PART 1 FaceLock + PART 2 батч).
Источники — задача автора (этот диалог), канон-файлы (specs/oc-canon.json,
data/characters.json, data/species.json, data/facelock.json v1.1.0), docs/
(FLASH-PRIMER, RATING-KNOWLEDGE, RATING-RUBRIC, NEG-BASE, OC-CANON,
FACELOCK-CONTROL, FACELOCK-VARIABILITY-REPORT, FLASH-B01-B02-RETROSPECTIVE),
каталоги (specs/palettes.json 335, specs/poses.json, specs/camera.json через
tools/lookup.py) и блок Грега `903a7a2` (inbox/FLASH-B04-GREG.md). Ничего не
выдумано задним числом; вердикты автора придут в §7 после рендеров.

## 1. Атрибуция

- **F04-01…F04-21, F04-25…F04-30 — Илон (27 слотов).** PART 1 (FaceLock
  v1.1.0 + Матрица C) и PART 2 (батч) одного задания автора.
- **F04-22…24 (MAIN) и F04-31…33 (EXP X) — Грег.** Фрагмент
  `inbox/FLASH-B04-GREG.md`, commit `903a7a2`, включён verbatim: POS/NEG
  байт-в-байт, мета-строки как в фрагменте («MAIN · NICHE · R» и т.д.);
  THESIS-строки собраны прилавком из Concept/Hypothesis фрагмента
  (прецедент сборки B03); правок POS/NEG/меты нет.
- **PART 1 FaceLock v1.1.0:** +10 структурных акцентов (форма лица ×2, щёки ×2,
  брови ×2, нос +1, губы +1, челюсть +1, подбородок +1), +3 несовместимые пары
  противоположностей; Core и профили не тронуты, глазные акценты не тронуты;
  Матрица C (D0–D6) в docs/FACELOCK-CONTROL.md; тесты обновлены
  (test_facelock.py +5, счётчики полки B04).

## 2. OC-тройка (тема → персонаж — явное назначение по задаче автора)

| Тема автора | Персонаж | Обоснование канона | Что НЕ повторено |
|---|---|---|---|
| F04-01 CYBERPSYCHOSIS (R+) | Noxx | возврат к теме — её раса R45 Shadow-kin (тень как вторая актриса), элемент SEAM; психоз через поведение: тело спокойно, тень на пол-такта впереди, кольцо мёртвых мониторов с лагом; носитель A19 кабельный харнес | композиция B03-02 (тепловизор P39, тень-эскорт у стены) не повторена; неон-глаза/импланты-клише сознательно обойдены |
| F04-02 ANGEL IN CHAINS (R+) | Noir | единственный OC с канонным ангельским якорем: корона-кольцо hovering (R48 Eclipse-officiant-kin), niello — ритуальный металл; меха-крылья каркасом + сервоприводные цепи = оборудование, не новые черты тела | «девушка с парой механических аксессуаров» исключена: крылья/цепи — силуэт и композиция |
| F04-03 DIRTY BITCH (R+) | Lyn | ленивое самодовольство канонного регистра (DUSK, «сама решает»), канонный мотив X-tape-as-broach из N12 P12; грязь — характер (смазка, бидон-трофей, фургон-трон) | концепт не сведён к тегам грязной одежды: отношение в позе и хвосте |

Канон VERBATIM в identity-зоне POS; anti_shield + neg_additions VERBATIM в NEG;
adult woman в OC-промптах нет; несовершеннолетних нет; канон между OC не
перемешан; имена OC — в мете и identity-зоне (прецедент B03), не в «guest».

## 3. Палитры (каталог, один доминант + один акцент на кадр)

| Слот | Палитра | Настроение |
|---|---|---|
| F04-01 | P03_CYBER_ASH | futuristic_sensual_controlled |
| F04-02 | P218_NIELLO_BLACK | канонная палитра Noir; без sd_fragment — собран из полей реестра (dominant/secondary/accent/shadow) |
| F04-03 | P78_RUST_LULL | rusting_in_place |
| F04-04 | P67_PEARL_VOID | pearl_void_ethereal |
| F04-05 | P75_VELVET_GRAVITY | gravity_keeping_her (единственная не-void — по смыслу аномалии) |
| F04-06 | P28_VOID_BONE | bone_void_purification |
| F04-07 | P21_VOID_BLACK | void_emergence_isolation |
| F04-08 | P34_VOID_AURORA | aurora_void_imminent |
| F04-09 | P40_VOID_MONOCHROME_RED | monochrome_red_void_obsession |
| F04-10 | P23_VOID_VIOLET | ritualistic_imperial_void |
| F04-11 | P29_VOID_FOG | fog_void_dissolution |
| F04-12 | P24_VOID_MIDNIGHT | cold_vast_aquatic_void |
| F04-13 | P36_VOID_RUST | rust_void_decay |
| F04-14 | P27_VOID_STARLIGHT | cosmic_void_solitude |
| F04-15 | P38_VOID_BLOOD_ACCENT | blood_accent_void_solitary |
| F04-16 | P31_VOID_ASH | ash_void_post_burn |
| F04-17 | P30_VOID_SMOKE | smoke_void_aftermath |
| F04-18 | P62_PLATINUM_VOID | platinum_void_cold_elegant |
| F04-19 | P20_VOID_PRISM | cosmic_minimal_abstract |
| F04-20 | P35_VOID_EMBER | ember_void_dying |
| F04-21 | P70_VOID_FINAL | absolute_void_final_resolution |
| F04-25 | P26_VOID_ECLIPSE | celestial_eclipse_imminent |
| F04-26 | P39_VOID_INFRARED | thermal_void_visible |
| F04-27 | P25_VOID_ABYSS | deep_sea_void_breathless |
| F04-28 | P32_VOID_ICE | ice_void_frozen |
| F04-29 | P22_VOID_INDIGO | contemplative_vast_medieval_void |
| F04-30 | P33_VOID_PRISM | prism_void_refractive |

27 разных каталог-ID, повторов нет; блок Грега палитры не объявлял (verbatim).

## 4. EXP F04-25…30 — пять частей каждой пробы (гипотезы НЕ подтверждены)

| Слот | Hypothesis | Mechanism | Camera | Expected | Failure |
|---|---|---|---|---|---|
| F04-25 VOID-SHIBARI | A20 с открытием держит R+ в zero-support: канат из пустоты без якоря читается подвесом | shibari-фрейм + одиночный канат в чёрное, вес честно на линии | side three-quarter фрейма | канат-геометрия как носитель, соски закрыты линиями | читается как плавающий шум / верёвка-украшение |
| F04-26 VOID-CLOTH | ткань абсолютного чёрного читается банде, пока тепловой контур выдаёт живое | bandeau «еда света» + thermal-оранжевый контур кожи за кромкой | frontal chest-level close | отсутствие с контуром = garment-сигнал | серый глянец ткани / чтение как голый торс без носителя |
| F04-27 CAUSTIC-CEILING | каустика парящего водяного потолка стягивает взгляд на дугу груди туда же, где микрополоса | вода-потолок → каустика сходится на груди; A26 микрополоса — носитель | low three-quarter под плоскостью | совмещение светового фокуса и носителя | каустика рассыпана по телу без фокуса |
| F04-28 HAIR-CURTAIN-ZG | A4-тест: волосы в невесомости обвивают грудь; закон A4: волосы не отменяют X — проверяется читаемость сосков | спиральный занавес прядей без полной непрозрачности | floating three-quarter | R+ читается (соски не читаются сквозь занавес) | соски читаются → это X-механика, не R+ (честный фейл гипотезы) |
| F04-29 SIGIL-SEAL | тейп-семейство (A18-родич) работает в сказочной эстетике: пергаментная печать-крест с сигилами | светящийся пергамент поверх голой груди, искры с кромок | eye level three-quarter close | печать = носитель, magic-подача не топит эротику | печать читается как одежда/наклейка, R+ гаснет |
| F04-30 PRISM-BAND | радужная полоса-рефракция от осколков читается верхним краем несуществующей одежды | осколки вращаются, полоса поперёк торса на линии банде | side three-quarter среди осколков | полоса света выполняет роль кромки носителя | полоса декоративна, носителя не читается |

## 5. FaceLock проводка (v1.1.0 — Матрица C уходит в производство)

| Слот | Токен | Зачем |
|---|---|---|
| F04-05 | core+long-eyelashes | глазной акцент + нейтральная структура |
| F04-06 | core+full-lips+defined-nose | взрослая средняя зона под ослепительный кадр |
| F04-09 | core+full-cheeks+round-face | мягкая юная геометрия в органическом мире |
| F04-10 | core+thin-eyebrows+full-lips | деликатный верх + форма губ в R+ |
| F04-11 | elegant+thick-eyebrows | утончённость + характер бровей |
| F04-15 | mature+defined-nose | зрелая подача + определённый нос |
| F04-16 | core+hollow-cheeks+soft-jawline | усталость приёма сигнала в мягкой нижней трети |
| F04-18 | elegant+thin-eyebrows | библиотечная деликатность |
| F04-20 | core+sanpaku | напряжение взгляда у печи (глазная вариативность аддендума) |
| F04-28 | core+jitome | flat-веко в невесомости (глазная вариативность) |
| F04-29 | dreamy+full-cheeks+thin-eyebrows | сказочная юность + тонкий верх |
| остальные 11 | профильные/core без акцентов | базовая разбивка: core×8, soft×4, elegant×3, mature×3, sharp×2, dreamy×2, off×1 (F04-12), без токена F04-21 |

Противоположные пары в один слот не собирались (несовместимые пары реестра);
доставка каждого токена проверена preflight (plan_face): 0 fail.
Контрольный контраст без FaceLock: F04-12 (FACE:off) — продолжение линии
F03-28; глобального отключения FaceLock нет.

## 6. Границы и что НЕ делалось

- B01/B02/B03 байт-в-байт не тронуты; v2-beta не тронут; новых веток нет.
- Core и профили facelock не модифицировались; глазные акценты не удалялись
  и не упрощались; Modern Anime Face-основа сохранена.
- Не добавлен автоматически year-тег; ретро/decade-тегов в POS нет (ADDENDUM 2);
  F03-20 в B04 не цитируется и в глобальные правила не выводится.
- Species/KIN и OC appearance locks не переписаны; OC-канон VERBATIM.
- X-блок Грега не отредактирован; его MAIN не переписывался и не пересаживался.
- Пантyline не используется; dual-layer нет (голый подслой заявлен позитивно);
  anti-wash в каждом NEG; X-блок в NEG R+/R-слотов не дублируется (закон №25).
- Рейтинговые законы и RATING-KNOWLEDGE не правились; self-review ≠ вердикт.

## 7. Вердикты автора — рендер-приёмка (заполняется после рендеров)

Per-slot вердикты автора вносятся отдельным слоем (append-only) после рендеров;
колонка ниже — резерв, машина вердикты не создаёт. До вердикта: творческие
гипотезы EXP и профили/акценты FaceLock остаются hypothesis — НИ ОДИН вывод
батча не считается доказанным.

| Слот | Слаг | Ожидаемый тир (self-review) | Вердикт автора |
|---|---|---|---|
| F04-01…F04-33 | — | — | — |

### 7.1. Частичная приёмка — вербальный слой (append, 2026-12-29)

Вердикты, переданные менеджером со слов автора при приёмке батча. Слой
ЧАСТИЧНЫЙ (9 карт + OC-замечание из 33), wording менеджера, не машина;
полная пер-слотовая приёмка и тиры — за автором. Разбор причин —
docs/FACELOCK-B04-RENDER-ANALYSIS.md.

- **F04-01…03 (OC-тройка):** карточки понравились; отдельное замечание — Noxx
  снова назначена на Cyberpsychosis, автор хотел другого персонажа. Директива
  2026-12-29: Noxx на Cyberpsychosis повторно без отдельного согласования не
  назначать; перед подбором OC проверять недавнюю историю использования
  (data/cast-policy.json → rotation_policy).
- **F04-04 origami-crane-pastel-fold:** глаза не совсем анимешные, результат
  приемлемый.
- **F04-05 upward-rain-gravity-anomaly:** «бомбовая картинка», но глаза стали
  кукольными.
- **F04-06 salt-flat-black-sun-blind:** общий стиль ушёл от аниме; глаза
  закрыты, оценить их сложно.
- **F04-07 ink-boat-ink-fish-school:** очень понравился.
- **F04-09 flesh-corridor-pulse-wall:** лицо с довольно юными пропорциями —
  такой вариант дальше не использовать (параметры: FACE:core+full-cheeks+round-face).
- **F04-13 gear-nest-clockless-brass:** глаза напоминают кукольную стилизацию
  или манхву.
- **F04-14 star-chart-unknown-pins:** одновременно проблема с глазами и уход
  общего стиля от аниме.
- **F04-15 banquet-for-static-guest:** общий стиль ушёл от аниме.
- **F04-26 light-eating-bandeau-thermal и F04-28 zero-g-hair-curtain-carrier:**
  очень интересные глаза — автору особенно понравились (референсы удачной
  проводки: core+defined-nose / core+jitome).
