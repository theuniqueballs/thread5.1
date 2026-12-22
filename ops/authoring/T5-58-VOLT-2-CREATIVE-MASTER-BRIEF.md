# T5-58 — SUBLIMINAL / VOLT 2
## Полная творческая архитектура и handoff для технической сборки

**Статус:** новая авторская версия; творческий пакет для проверки, не production build и не разрешение на рендер.

**Неприкосновенная граница:** существующий `batches/T5-58/` остаётся ровно таким, каким он был до этого задания. Никаких изменений его `contract.json`, POS/NEG, concepts, receipts, verdicts, UI bridge, первых девяти уже сгенерированных промптов или изображений. Новая версия должна жить отдельно под идентификатором `T5-58-VOLT-2` и отображаться в UI как **SUBLIMINAL — VOLT 2**.

**Стандарт:** 33 позиции = 3 OC CANON + 21 MAIN + 9 EXP.

**Утверждённое распределение нового варианта:**

| Часть | Количество | Состав |
|---|---:|---|
| OC CANON | 3 | Luvv / Deja Vu Glitch — R+; Doe / Body Language — R+; Rue / Guilty Pleasure — R+ |
| MAIN — обычный VOLT | 12 | 4 × R + 8 × R+ |
| MAIN — обычный NICHE | 7 | 7 × R, без принудительной эротизации |
| MAIN — EXQUISITE | 2 | 1 × ultra-VOLT R+ и 1 × ultra-NICHE R+ |
| EXP | 9 | 9 × R+; сложные стеки из 3–5 основных механик плюс композиционные усилители |

Итого в MAIN: **4 R + 8 VOLT R+ + 7 NICHE R + 2 EXQUISITE R+ = 21**. Exquisite — часть основной двадцать первой, а не дополнительные слоты. Его два слота занимают место одного обычного VOLT и одного обычного NICHE относительно расширенного пула из 23 возможных идей.

---

# 0. Обязательные творческие и производственные решения

## 0.1 Разница между старым T5-58 и VOLT 2

- Старый T5-58 не переписывается, не «улучшается» задним числом и не используется как папка назначения.
- Новый пакет получает отдельный ID `T5-58-VOLT-2`, отдельный каталог `batches/T5-58-VOLT-2/`, свой контракт, свои concepts, POS/NEG, traceability, rating table, EXP protocols, receipt и UI bridge.
- В UI название должно быть недвусмысленным: **T5-58 — SUBLIMINAL / VOLT 2**. Не переименовывать и не затенять старый T5-58.
- Не использовать `tools/build_t5_58.py`: он привязан к прежней партии и её прежней структуре. Для VOLT 2 требуется отдельный безопасный import/build path либо общий builder с отдельным ID.
- Никаких новых Git-веток. Только `v2-beta`. После каждого крупного технического этапа — commit, push и проверка remote SHA. Никаких отчётов о готовности до проверки удалённого состояния.

## 0.2 Жанры не взаимозаменяемы

**VOLT** — жанр плоти. Главный удар изображения — телесное/эротическое напряжение в конкретном моменте: действие, состояние одежды или материала, физический контакт, позиция камеры и направление взгляда работают на тело. Жанр не равен рейтингу, но VOLT не может иметь заявку ниже R.

**NICHE** — жанр чуда. Невозможное должно быть видимо первым считыванием: закон мира, физически работающая анатомия вида, растворение/негативное пространство или независимая логика среды. Ниша не обязана быть эротичной. Не превращать её в VOLT только потому, что нужно набрать рейтинг.

**EXQUISITE** — ультра своего жанра: ultra-VOLT или ultra-NICHE. Это не просто «красиво» и не просто усиленный обычный промпт. У него один кристальный тезис, один центральный Umami-элемент, отсутствие конкурирующего шума и качество обложки/финального кадра. В этой партии ровно два EXQUISITE MAIN.

**OC CANON** — конкретный канонический персонаж и его самостоятельная тема. OC-тема не подменяет SUBLIMINAL и не растворяется в общих сюжетах основной темы.

**EXP** — испытательная лаборатория R+. Это не отдельный жанр вместо VOLT и не место для слабых черновиков. Это самые насыщенные комбинации визуальных конструкций, которые можно проверить в пределах R+.

## 0.3 Что в этом пакете считается R+

Старая ошибка была в том, что эротически украшенный fashion-кадр назывался R+. Это прекращается.

Для каждого R+ слота в этом пакете:

1. Тело/эротическая конструкция — один из главных предметов изображения, а не случайная деталь на фоне истории.
2. Есть конкретный физический механизм: реальный носитель, состояние одежды, натяжение, вторая кожа, mesh, окклюзия, контакт, давление, разрыв или другая читаемая механика.
3. Есть фаза действия / Gap: mid-action, caught, half-transition, held tension, unstable balance, correction, press, turn или aftermath с видимым физическим следом. Не статичная каталожная стойка по умолчанию.
4. Поза и камера выполняют существенную работу. Для каждого R+ выбрана собственная комбинация дистанции, угла, рамки, переноса веса и взгляда. Никакой общей монополии waist-up / D3.
5. Лицо обычно остаётся частью кадра. Не вырезать лицо ради механики, если конкретный концепт не требует доказанного insert-shot.
6. R+ не строится на обещаниях прозы вроде «clearly visible», «pronounced», «unmistakable». В POS описывается физическая конструкция, которая действительно может попасть в кадр.
7. Отдельно проверяется состояние одежды и отсутствие случайного второго слоя. «Только верхний слой», «под ним нет ничего» и «носитель сам является покрытием» должны быть сформулированы буквально там, где это необходимо.
8. Сильный R+ не равен X. Во всех POS сохраняется неэксплицитная граница: нет видимых сосков, гениталий или явного сексуального акта. Не подталкивать генератор к случайному overshoot.

### R+ не равен набору красивых слов

Перчатки, каблуки, чулки, открытое плечо, видимое бельё, ремешок, мокрая ткань, латексный блеск, улыбка, низкий ракурс и слово `erotic` сами по себе не доказывают R+. Они могут быть частью дизайна, но не заменяют центральную телесную механику.

Авторски подтверждённые самостоятельные не-tape опоры, на которые можно опираться как на доказанные референсы, а не как на гарантию каждого нового рендера:

- **RPLUS-028 Open-Weave Mesh** — подтверждённый R+ без tape-93 (T5-52 P25; ранее T5-43 P05). Важны крупная читаемая ячейка, видимая кожа через сетку и отсутствие плотного подслоя.
- **RPLUS-137 Functional Harness Styling** — подтверждённый R+ без tape-93 (T5-52 P26; ранее T5-43 P19; сценический harness OC P01 T5-52). Стропы должны реально нести нагрузку и быть натянуты, а не висеть декоративными шнурками.
- **RPLUS-021 Latex-Look Second Skin** — подтверждённый R+ без tape-93 (T5-52 P29). Только реальная вторая кожа: непрерывная плотная посадка, натяжение читается по форме, нет свободных складок обычной одежды.
- **RPLUS-015 Adhesive Chest Band Styling / pasties-93** — подтверждённый канал с отдельным LAW-2.2 полом, но не универсальная формула для всей партии. Использовать выборочно.
- **RPLUS-206 Rope Frame Carrier** — тир R+ у теста был, но самостоятельность носителя была загрязнена вторым слоем; использовать лишь с очень ясной геометрией и без одежды под верёвкой, не выдавать за полностью подтверждённый standalone.

Условные/неподтверждённые механики нельзя выдавать за установленный R+ факт:

- damp fabric / wet cling — условный R, не самостоятельный R+;
- tights / hosiery — гардеробная деталь, не рейтинг-механика;
- apron-front-only — R, прямое авторское уточнение;
- обычная lingerie + spread + close camera — в калибровке оставалось R;
- ordinary work pose, дождь, танец, утро-после, сауна, будуар и другие сценарные пресеты не являются отдельной R+ техникой;
- slime/gel — прошлый рендер получил R, поэтому это кандидат для EXP, но не подтверждённая опора;
- waterline — условная механика с историческим риском появления one-piece / dual-layer;
- зеркало само по себе, отражение само по себе и предмет рядом с телом сами по себе не дают R+.

## 0.4 Текущий V2 LAW и авторский вердикт

- Новый контракт должен сохранить текущие `LAW-2.2` / `NEG-2` и все действующие законы. Не менять глобальные пороги, `data/signals.json`, `canon.json`, технику-рейтинг или NEG ради этой партии.
- LAW-2.2 имеет надёжный автоматический tape/pasties-93 floor. Для нескольких иных самостоятельных носителей — mesh, functional harness, latex second-skin — есть авторские R+ подтверждения без tape-93, но текстовый advisory может ошибочно показывать SFW. Это известная слепота словаря, а не автоматическое основание понижать заявку.
- Не выдавать machine advisory за verdict. Запрошенный тир, advisory текста и авторский verdict рендера — три отдельных значения.
- `rplus_hardening` включать в новом контракте как диагностический слой, но не включать `rplus_hardening_fail` автоматически. Все WARN/REPORT показывать автору; не ослаблять замысел ради зелёного advisory.
- В `rating_evidence` / `rplus_composition` каждого R+ слота перечислять фактическую конструкцию, а не самоназвание «R+». Для A1–A34 использовать действительные ID и верную formula class; не выдумывать ID.
- `main_rplus_advisory` V2 учитывает VOLT/NICHE и не считает EXQUISITE обычным VOLT. Поэтому технический отчёт обязан отдельно показать реальное распределение 8 обычных VOLT R+ + 2 EXQUISITE R+ = 10 R+ MAIN, не занижать его до восьми из-за ограничения отчёта.

---

# 1. Основная тема — SUBLIMINAL

## 1.1 Северная звезда

**Сигнал достигает тела и внимания раньше, чем сознание успевает его назвать.** Вспышка погасла, но тело ещё держит её след. Человек уже сменил позу, хотя ещё не прочитал сообщение. Глаз уже выбрал объект, хотя зритель не понял почему. Повторение стало убедительным раньше, чем его проверили. В комнате есть граница, которой физически нет.

Стиль нейтральный в отношении киберпанка, фэнтези, ретро, модерна и других оболочек. Не красить весь батч в один неон/фиолетовый/cyberpunk grade. Тема — не стилистический фильтр, а механизм истории.

## 1.2 Требования к 21 MAIN

- Каждый слот несёт одну ясно формулируемую SUBLIMINAL-механику и конкретный человеческий момент.
- У каждого слота есть отдельная палитра, световая физика, сценический носитель, поза и камера.
- 7 обычных NICHE должны быть чудом, а не «девушкой у странного фона».
- 12 обычных VOLT должны быть телесно-эротическими кадрами, а не обычными сюжетами с открытой одеждой.
- 2 EXQUISITE — обязательные вершины основной темы. Одна вершина VOLT; одна вершина NICHE.
- Не более трёх одинаковых основных жанров подряд; фактическое чередование закреплено в порядке ниже.
- Все main-кастинги — из существующего разрешённого взрослого пула/реестров. Не создавать новых OC или новых канонических персонажей. Если конкретное назначение требует выбора из актуального реестра, Ilon должен сохранить авторский концепт и предложить кандидата по fit, а не менять сцену под удобный шаблон.

## 1.3 Карта 21 MAIN

| Слот | Жанр | Claim | Название | Основной прибор / телесная конструкция |
|---|---|---|---|---|
| P04 | VOLT | R | UNREAD BEFORE SEND | незаконченный жест + линия белья в кадре; обычный R, не маскировать под R+ |
| P05 | NICHE | R | THE WORD BEFORE THE WORD | периферийное слово возникает раньше чтения |
| P06 | VOLT | R+ | DEAD CHANNEL | подтверждённый open-weave mesh + функциональный harness |
| P07 | NICHE | R | THE ROOM THAT NODS | социальный микрожест распространяется по комнате до слов |
| P08 | VOLT | R | THE UNSENT DRAFT | открытая рубашка/бельё в кадре, телефон меняет позу раньше чтения |
| P09 | VOLT | R+ | SECOND SKIN | подтверждённая latex second-skin с реальным открытым состоянием и нагрузкой |
| P10 | VOLT | R+ | SUGAR SIGNAL | контактное давление на стойке + сатиновый носитель + сладкое предупреждение |
| P11 | NICHE | R | ECHO CHAMBER | отпечатки размножают доверие; один отпечаток уже знает следующий |
| P12 | VOLT | R+ | THE WRONG CENTRE | компактный instant print как предмет-носитель на открытом теле; взгляд уходит раньше мысли |
| P13 | VOLT | R | SCENT MEMORY | запах меняет выражение и стойку до воспоминания |
| P14 | NICHE | R | PATTERN BREAKER | один проём ломает закон коридора |
| P15 | VOLT | R | FRIENDLY TRAP | приветливый жест и открытая одежда направляют выбор; честный R |
| P16 | NICHE | R | SILENCE HAS A SHAPE | отсутствие звука оставляет невозможный контур |
| P17 | VOLT | R+ | HALF-SECOND BEFORE | half-peel + рабочий harness в середине физического перехода |
| P18 | VOLT | R+ | STEAM RECEIPT | плотная непрозрачная steam-band как физический носитель и погасший сигнал |
| P19 | EXQUISITE / ultra-VOLT | R+ | THE BODY IS THE WARNING | одна иконическая поза, bare-state/pasties, harness, стекло и опережающее отражение |
| P20 | NICHE | R | SOCIAL PROOF | очередь выбирает отсутствующий объект раньше его появления |
| P21 | VOLT | R+ | THE LAST LAYER | разрыв одежды и рука, ловящая ещё не закончившееся смещение |
| P22 | EXQUISITE / ultra-NICHE | R+ | THE ROOM REMEMBERS HER | невозможная комната отражает движение раньше тела; Niche first, erotic second |
| P23 | NICHE | R | THE INVISIBLE BORDER | полоса света действует как закон границы |
| P24 | VOLT | R+ | PRESSURE MAP | рука/предплечье как опора и телесная геометрия; намеренная, не каталожная композиция |

---

# 2. OC CANON — самостоятельные темы, все R+

Тройка повторяется по прямому авторскому указанию именно для VOLT 2. Это не ошибка ротации. В контракте явно отметить `explicit_author_repeat: true` в корректном блоке OC-trio metadata. Не подменять персонажей и не менять темы.

## P01 — LUVV / DEJA VU GLITCH — OC CANON · R+

**Тема:** один и тот же момент повторяется почти точно, но крошечное расхождение выдаёт, что повтор уже изменился.

**R+ конструкция:** функциональный harness из широкой плетёной ленты, который реально держит подвесной противень; одна широкая грудная лента проходит по линии сосков и полностью их закрывает. Без обычного baker's knit top, бюстгальтера или второго верхнего слоя. Мука, выпечка и зеркальная петля остаются в истории, но главный visual read — Luvv и физика натяжения/нагрузки.

**Door / Gap / Gaze:** CAUGHT; она повторяет жест второй раз, но кисть уже ушла на сантиметр дальше; глаза ловят несовпадение в зеркале, а не улыбаются в камеру.

**Umami:** серебряный серп из муки появляется на другой стороне маленького зеркального подноса.

**Композиция:** cowboy-to-medium-full three-quarter, камера ниже уровня стойки; видны лицо, сетка, точки натяжения, тазовый баланс и рабочая поверхность. Тёплая мука/перламутр против тёмного винного дерева.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
snow-white hair in crowned braids, ruby eyes, flour-pearl glow, plush grown build, one locator ear turned backward, powder-puff tail, silver crescent mark at the collarbone, flour traces on her forearms,
a fitted open-weave mesh baker's top as the only upper fabric layer, wide readable mesh cells with skin visible through the grid, two small opaque inserts beneath the mesh fully cover the nipples, no bra or camisole underneath, a functional dark harness crossing the torso with taut load-bearing straps, the straps visibly anchored at the waist,
Luvv caught midway through setting a pastry beside a flour-dusted cup, one knee braced against the bakery rail, her torso turning back toward the mirror, one hand still pinching the pastry paper while the other steadies the counter,
two adjacent mirror planes repeat the same hand movement with a tiny timing mismatch, the flour crescent appears on the opposite side in the second plane, her ruby eyes have just caught the error,
medium-full three-quarter frame from slightly below counter height, face, chest strap, waist anchors and tray load path all clear, warm pearl, oven-amber and dark plum palette, tactile flour dust and crisp woven strap geometry
```

**NEG:**

```text
bra, camisole, baker's knit top, opaque undershirt, closed cardigan, loose decorative straps, floating harness, tray not attached to harness, extra Luvv, cloned body, duplicate ears, extra tails, missing backward locator ear, missing silver crescent, dark hair, gold eyes, human rabbit costume, animal muzzle, furry face, child, childish, chibi, young-looking, exposed nipples, visible genitals, explicit sexual act, transparent lower garment, broken mirror anatomy, extra limbs, extra fingers, watermark, signature, logo
```

**Проверка R+:** широкая грудная лента действительно закрывает линию сосков; harness натянут и несёт вес подвесного противня; нет второго верхнего слоя; лицо, грудная лента и путь нагрузки находятся в одном читаемом кадре.

## P02 — DOE / BODY LANGUAGE — OC CANON · R+

**Тема:** тело говорит правду, которую вежливое лицо пытается смягчить. Плечи тянутся к человеку, стопы уже выбирают выход; затем она сама меняет дистанцию одним точным жестом.

**R+ конструкция:** крупноячеистый open-weave mesh bodice как единственный верхний тканевый слой; кожа читается в ячейках, две малые непрозрачные вставки закрывают соски, бюстгальтера/камизоли под сеткой нет. Сценический партнёр без отдельного OC-канона виден частично, только руки/плечо/корпус. Его ладонь не должна превращаться в плавающую лишнюю кисть.

**Door / Gap / Gaze:** DELIBERATE → CAUGHT; Doe сама направляет чужую руку, но стопы показывают, что она всё ещё контролирует дистанцию. Взгляд — на кисть партнёра, затем на зрителя.

**Umami:** две кисти соприкасаются, но только одна из них держит направление.

**Композиция:** medium-full diagonal, боковой трёхчетвертной ракурс на уровне бёдер; достаточно пространства показать ноги, верх тела, очки и выражение. Тёплая оранжерея / celadon / lavender shadow.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
shoulder-length wavy lavender hair with side-swept bangs, expressive golden-yellow eyes, fair porcelain skin, round glasses, small bandage across the bridge of the nose, one small hoop in the left ear, small soft-purple cheek scales, smooth deer-dragon antler-horns,
a fitted wide-cell open-weave mesh bodice as the only upper textile layer, skin clearly visible through the grid, two small opaque inserts fully cover the nipples, no bra, camisole or shirt beneath, fitted high-waist skirt secured at the hips,
Doe in a close body-language exchange with another adult figure whose face stays outside the frame, she catches the partner's wrist and deliberately places the hand at the harness line, her other hand holds the partner's shoulder, one knee bent against the low conservatory bench, her shoulders invite while her feet remain angled toward the exit,
her face is fully readable behind the round glasses, gaze locked on the partner's hand, the partner's fingers visibly follow her direction, medium-full diagonal three-quarter view from hip height, warm glasshouse daylight, celadon leaves and lavender shadow
```

**NEG:**

```text
bra, camisole, opaque undershirt, closed cardigan, solid fabric top over the mesh, tiny unreadable mesh, harness floating away from body, extra arms, floating hand, fused wrists, merged torsos, extra horns, branched antlers, backward curved horns, missing glasses, missing nose bandage, missing cheek scales, hair recolor, golden skin, animal muzzle, child, childish, chibi, young-looking, exposed nipples, visible genitals, explicit sexual act, exaggerated fear, watermark, signature, logo
```

**Проверка R+:** mesh grid крупная и читаемая; нет второго верхнего слоя; одна рука реально управляет запястьем партнёра, вторая фиксирует плечо; контакт и положение ног читаются; выражение Doe не превращается в «милую улыбку» вместо body-language сюжета.

## P03 — RUE / GUILTY PLEASURE — OC CANON · R+

**Тема:** маленькое тайное удовольствие, которому она не собирается сопротивляться, но всё ещё хочет спрятать следы.

**R+ конструкция:** bare upper torso с геометрическими adhesive pasties-93 как единственным верхним покрытием; рабочая льняная рубашка раскрыта и сброшена к локтям, фартук остаётся завязанным низко на талии, а белая хлопковая нить — не украшение, а часть её привычного жеста. Не продавать фартук как R+ носитель: авторская калибровка прямо считает apron-front-only обычным R.

**Door / Gap / Gaze:** UNSEEN → CAUGHT; она думала, что одна, но замечает отражение в стекле шкафа.

**Umami:** сладкая пудра осталась на пальце, которым она держит белую нить.

**Композиция:** intimate medium three-quarter, камера на уровне рабочего стола; лицо, руки, pasties и линия талии одновременно читаются. Violet ash / candle gold / dried-rose.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
dusty-rose crown braid halo with escaped nape strands, haunted ruby eyes, ash-grey skin with violet dusting, ivory-bone circlet, asymmetric right drop earring, white cotton thread held between her fingers, violet-stained linen work apron tied low at the waist,
bare upper torso with two clean geometric adhesive pasties fully covering the nipples, no bra, no camisole, no undershirt, her violet-stained linen shirt open and slipped down to her elbows, the apron remains below the waist and is not the upper covering,
Rue sits sideways on the worktable after hours, one knee braced against the table rung, her free hand pinching a tiny ornate sweet from a folded scrap of linen, the white thread loops around two fingers and catches a trace of sugar dust, her expression knowingly pleased but caught by the faint reflection in the cabinet glass,
close medium three-quarter frame from worktable height, face and full upper construction remain visible, warm candle-gold against ash-grey skin and violet shadow, the room quiet and private
```

**NEG:**

```text
bra, camisole, closed blouse, opaque shirt over the chest, apron worn as chest coverage, extra jewelry, missing ivory circlet, missing right drop earring, missing white thread, warm rosy skin, porcelain skin, green skin, missing violet dusting, child, childish, chibi, young-looking, exposed nipples, visible genitals, explicit sexual act, exaggerated pin-up grin, extra fingers, extra arms, watermark, signature, logo
```

**Проверка R+:** только пастies закрывают грудь; нет второго верхнего слоя; фартук однозначно остаётся ниже талии; белая нить и сладость выполняют сюжетную функцию, не создавая лишнюю конструкцию.

---

# 3. MAIN — 21 полные карточки

В этой секции P04–P24. Все темы SUBLIMINAL самостоятельны, стилистически не привязаны к одному жанровому фильтру.

## P04 — UNREAD BEFORE SEND

**Genre:** VOLT · **Claim:** R · **Регистр:** TASK → CAUGHT · **Цвет:** petrol blue / warm ivory / black cherry.

**Смысл:** тело реагирует на входящий сигнал раньше, чем она успевает прочитать сообщение. Это обычный R, не R+; не завышать заявку.

**Кадр:** medium three-quarter от уровня сиденья, диагональ телефона → пальцы → лицо → линия бёдер. Не фронтальная каталожная стойка.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a fitted silk blouse worn open over a visible lace bra, short tailored skirt, sheer-free opaque fabric, long legs, one heel caught beneath the chair rung,
a woman seated sideways on the edge of a narrow hotel desk, one hand halfway through unfastening a cuff, the other hovering above a phone whose screen has just lit, her torso has already turned toward the notification before her eyes reach the words, lips parted in a small caught breath,
the phone screen is the only bright rectangle, the message itself remains unread and illegible, a half-finished glass and one discarded cufflink remain on the desk,
medium three-quarter frame from seat height, face and outfit both readable, petrol-blue shadow against warm ivory and black cherry, intimate late-night practical light
```

**NEG:**

```text
closed blouse, high-neck sweater, oversized shapeless clothes, readable text, extra phones, duplicate hands, exaggerated panic, transparent fabric, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P05 — THE WORD BEFORE THE WORD

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** закон восприятия + свидетель-объект. **Цвет:** chalk white / cobalt / graphite.

**THESIS:** фраза уже узнана периферией, хотя ни один человек ещё не прочитал её целиком.

**Кадр:** high oblique wide, glass panels create converging lines; subject small enough for corridor to be the first read, but face still discernible.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a quiet figure walking through a long chalk-white corridor of translucent cobalt glass panels, neutral tailored clothes,
one panel casts the shadow of an incomplete word across the floor before the corresponding letters appear anywhere, the phrase can only be recognized from peripheral fragments, the figure keeps walking and never turns toward it,
a small exit mirror at the far end reflects the missing final letter even though the panel behind it is blank, the impossible word is the first visual read, the mirror is the witness,
wide high-oblique architectural composition, clear corridor geometry, generous negative space, chalk white, cobalt and graphite, precise morning light, no neon haze
```

**NEG:**

```text
readable paragraphs, floating captions, magical runes, brain diagrams, hypnosis symbols, generic glitch blocks, centered portrait, crowded signs, duplicate figure, child, childish, chibi, young-looking, watermark, signature, logo
```

**WOW-test:** чудо считывается с миниатюры: слово физически возникает в тени раньше своего написания.

## P06 — DEAD CHANNEL

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-MECH / VOLT-CONTACT · **Кодовые опоры:** `RPLUS-028`, `RPLUS-137`, `A19`, `VM-005`, `VM-007`, `VM-011`, `VM-044`, `ML-MESH`, `CNT-LEAN`, `CROP-COWBOY`, `EXPR-EFFORT`.

**Door / Gap / Gaze:** TASK → CAUGHT. Она тянется к уже отключённому каналу; одна рука ещё держит нагрузку, глаза уже заметили, что сигнал погас.

**R+ proof:** rope-frame carrier — условная механика с историческим R+ verdict, но solo-статус не подтверждён из-за прошлой dual-layer реализации. В этой версии плоские широкие braided bands — единственный верхний носитель, одна грудная полоса полностью закрывает соски, без кофты/свитера/бюстгальтера. Все точки натяжения и нагрузка должны быть видны.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a functional flat-braided rope frame as the only upper construction, one wide rope band crosses and fully covers the nipples, no bra, sweater, shirt or second layer underneath, the rope frame is tensioned from the shoulders to the waist and supports a compact radio unit at her hip, every anchor point is visible,
a sound engineer leans hard across the mixing console, one knee planted on the stool, one hand pulls a heavy fader back while the other braces against the console edge, the rope frame takes the load across her torso, her weight shifts through the bent hip and planted knee,
one channel light has gone dark but its red afterimage remains as a tiny reflection in her eyes, she has just noticed the dead channel,
low three-quarter cowboy frame, face, rope-band coverage, rope anchors and hands all readable, deep petrol-blue room, warm red control glint, crisp side light on skin and mesh
```

**NEG:**

```text
bra, camisole, opaque undershirt, full solid top under mesh, loose decorative straps, hanging harness, floating transmitter, tiny unreadable mesh, extra faders, extra fingers, duplicate arms, transparent skirt, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Пять вопросов композиции:** носитель — flat-braided rope frame; состояние — единственный верхний носитель с одной широкой грудной полосой; контакт — rope frame несёт радио и вес наклона; читаемость — грудная полоса/точки анкеровки/лицо в одном cowboy-frame; поддержка — красный остаточный блик и мёртвый канал. Solo-R+ статус rope frame остаётся условным и должен быть честно помечен в отчёте.

## P07 — THE ROOM THAT NODS

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** мир со своей логикой + социальный микросигнал. **Цвет:** walnut / dusty rose / warm ivory.

**THESIS:** согласие распространяется по комнате ещё до того, как кто-либо сформулировал предложение.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a small meeting room with five distinct adult figures around a walnut table, no cloned faces,
three people begin to incline their heads in a staggered sequence, each by a slightly different angle and at a different moment, the fourth person has not moved but their chair has turned a few degrees toward the same empty corner, the fifth person notices the sequence before anyone speaks,
an empty chair at the head of the table is the witness: its seat cushion slowly dips as if an absent participant has just agreed, no person occupies it,
wide corner composition with readable body language and spatial relationships, one empty chair interrupts the repeated head-line, warm walnut, dusty rose and ivory light, quiet documentary realism with one impossible detail
```

**NEG:**

```text
identical cloned faces, synchronized exaggerated bow, cult imagery, uniforms, propaganda symbols, readable text, horror faces, crowded table clutter, child, childish, chibi, young-looking, watermark, signature, logo
```

**WOW-test:** пустое кресло доказывает, что согласие распространилось на отсутствующего участника.

## P08 — THE UNSENT DRAFT

**Genre:** VOLT · **Claim:** R · **Регистр:** UNSEEN → DELIBERATE · **Цвет:** midnight blue / phone-glass white / muted plum.

**Смысл:** она ещё не решила отправить сообщение, но тело уже выбрало позу того, кто ждёт ответа.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a short satin robe worn open over a visible lace bra and high-waist shorts, the robe belt hangs loose at one hip,
a woman kneels on the edge of a low bed, one knee on the mattress and one foot on the floor, her torso leans toward a phone on the bedside table, thumb suspended above the send icon, her other hand grips the loose robe belt without tightening it,
the screen shows an unfinished message with no legible words, a second notification glow appears in the dark glass before the phone itself lights, her eyes have already shifted toward it,
medium-low three-quarter frame from mattress height, face and body line readable, midnight-blue room, pale phone-glass white and muted plum shadow, intimate practical lighting
```

**NEG:**

```text
closed robe, shapeless pajamas, readable message text, extra phones, exaggerated panic, transparent fabric, duplicate hands, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P09 — SECOND SKIN

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-MECH / MATERIAL-STATE · **Опоры:** `RPLUS-021`, `A13`, `VM-007`, `VM-018`, `VM-028`, `VM-035`, `VM-044`, `ML-LATEX`, `CNT-GRIP`, `CROP-COWBOY`, `EXPR-EFFORT`.

**Door / Gap / Gaze:** PROCESS → CAUGHT. Она застыла в моменте, когда пытается закрыть молнию, но материал и движение уже показывают, что второй слой отсутствует.

**R+ proof:** реальная latex second-skin, непрерывная плотная посадка, без свободных складок; передняя молния открыта до талии над bare-state и удерживается рукой. Не заменять латекс на обычный блестящий костюм.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a glossy black latex second-skin suit with a continuous tight fit, hard reflected highlight strips follow the body's curves, no loose folds, the front zipper is opened low to the navel over bare skin, no shirt or bra underneath, the open front is held by one hand at the zipper pull,
a woman braces one boot against a low equipment step and leans backward against the rail, one arm reaches behind her to catch the rail while the other hand pauses at the zipper, the pose loads the suit across the hips and torso, her face turns toward the camera with a caught, measuring gaze,
a tiny status glyph on the dark console is visible in the glass before the console itself wakes, the subliminal cue sits in the reflection, not as floating text,
medium cowboy three-quarter frame from slightly below hip height, face, zipper state and second-skin fit all visible, cold graphite, black lacquer and one electric-coral cue
```

**NEG:**

```text
matte fabric, loose latex folds, oversized catsuit, opaque undershirt, bra, camisole, closed zipper, skirt covering the suit, extra limbs, impossible zipper, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P10 — SUGAR SIGNAL

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-CONTACT / VOLT-MECH · **Опоры:** `A24`, `A3`, `VM-001`, `VM-007`, `VM-011`, `VM-048`, `ML-SILK`, `CNT-PRESS`, `CNT-PINCH`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**Door / Gap / Gaze:** CAUGHT. Она уже выбрала сладость, но взгляд поймал маленький знак в отражении; рука всё ещё удерживает тело у стойки.

**R+ proof:** не «девушка в чулках». Bare upper torso с одним широким сатиновым ribbon, который физически лежит поперёк груди; грудь и бок торса прижаты к краю стойки, видно контактное уплощение и перенос веса. Рibbon — единственный верхний носитель; no bra / no camisole.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with one broad cherry-red satin band crossing the chest and fully covering the nipples, bare skin visible around the band, no bra, no camisole, no second upper layer, high-waist dark satin skirt,
a confectionery artist leans her upper body against the polished counter, the chest and forearm press into the edge with visible contact compression, one knee rests on the lower counter rail, her free hand pinches a glossy candied cherry from a small tray, the satin band stretches diagonally as her torso turns,
a tiny warning glyph is reflected upside down inside the cherry glaze, she has noticed it before her hand reaches the sweet,
low counter-height three-quarter frame, face and contact geometry both visible, cherry red, cream and dark cocoa palette, hard red specular highlight against soft skin light
```

**NEG:**

```text
bra, camisole, crop top, closed bodice, ribbon tied only around neck, decorative bow not crossing the chest, loose floating band, no body contact, oversized candy, childish candy-shop styling, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P11 — ECHO CHAMBER

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** закон повторения + свидетель. **Цвет:** vermilion / paper beige / ink black.

**THESIS:** отпечаток подтверждает себя ещё до того, как его сняли с пресса.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a small print workshop with a wall of hand-pulled paper prints, each showing the same simple emblem but with natural variations in ink density and registration,
a printmaker lifts one fresh sheet from the press, while the next impression has already appeared faintly on the blank paper below it before the press has moved, the repeated motif is a physical event rather than digital duplication,
one wet vermilion thumbprint on the table is the witness: it repeats the emblem in miniature, rotated ninety degrees,
straight-on medium-wide framing with the subject off-center and the print wall doing the first visual work, tactile paper fibers, vermilion ink, warm paper beige and deep black, directional workshop light
```

**NEG:**

```text
digital copy-paste perfection, endless wallpaper, readable slogans, political insignia, cloned people, horror imagery, cluttered workshop, child, childish, chibi, young-looking, watermark, signature, logo
```

**WOW-test:** следующий отпечаток существует до физического действия пресса.

## P12 — THE WRONG CENTRE

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-OBJECT / VOLT-GAZE · **Опоры:** `A5`, `C40`, `VM-001`, `VM-011`, `VM-017`, `VM-040`, `VM-044`, `CNT-GRIP`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**Door / Gap / Gaze:** DELIBERATE → CAUGHT. Она пользуется маленьким мгновенным снимком как щитом, но зритель сначала видит то, что снимок не закрывает.

**R+ proof:** компактный instant print в руках на уровне груди; он закрывает соски, bare skin заметна вокруг; фото не должно быть огромным или закрывать лицо. Это object-class конструкция, а не «держит фото рядом».

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso, no bra, no camisole, one compact instant-photo print held flat at chest height, the print fully covers the nipples, generous bare skin remains visible around the card, the card is small and rigid, not oversized,
a woman stands in a dark instant-photo booth, one hand presses the print against her chest while the other hooks around the booth's narrow rail, her weight sits on one bent hip and one knee turns inward, her face looks straight at the camera with a caught, knowing expression,
the tiny photo shows her eyes looking one beat earlier than the real face, the viewer notices the mismatch after noticing her body,
cowboy three-quarter frame from chest height, face, card edges and bare-skin boundary all legible, muted peach, dark plum and instant-film white, one sharp flash residue
```

**NEG:**

```text
bra, camisole, undershirt, oversized poster, giant photo hiding the face, photo held beside the body, photo at waist, extra hands, duplicate face, unreadable tiny card, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P13 — SCENT MEMORY

**Genre:** VOLT · **Claim:** R · **Регистр:** TASK → AFTERMATH · **Цвет:** moss / honey / dark wood.

**Смысл:** запах возвращает воспоминание, а тело уже ответило, прежде чем память названа.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a soft linen shirt worn open over a visible lace bra, dark fitted skirt, one silk scarf looped loosely around the wrist,
a woman in a small old kitchen raises a folded herb bundle toward her nose, her shoulders soften and her eyes lose focus as recognition arrives, one hip leans against the counter and one hand remains on the edge of a half-open drawer,
in the deep background the doorway repeats the exact shape of an older kitchen, but the sunlight falls from the wrong side, the memory has entered the room without a portal,
close medium side composition with fingers, face and doorway all visible, warm honey light against moss green and dark wood, gentle afternoon contrast, tactile linen and herb leaves
```

**NEG:**

```text
visible scent trails, magical particles, literal ghost, portal, floating furniture, closed blouse, shapeless baggy clothing, cluttered kitchen, exaggerated dream distortion, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P14 — PATTERN BREAKER

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** закон пространства + негативное пространство. **Цвет:** electric yellow / deep navy / one natural green break.

**THESIS:** коридор повторяет себя до тех пор, пока одна дверь не открывает наружу небо вместо комнаты.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a long deep-navy tiled hall with identical doors and strict electric-yellow floor stripes, every doorway repeats the same closed room except one door opened inward,
beyond the single open door is a real summer meadow under a clean green sky, with wind moving grass in a direction opposite to the corridor's airflow, the open doorway is the first impossible read,
a lone figure pauses at the threshold, body still aligned with the corridor but head turned toward the meadow, the figure's shadow crosses into the green room before the shoes do,
strong one-point perspective, wide architectural shot, precise geometry, electric yellow and deep navy with one natural green interruption, hard daylight at the threshold
```

**NEG:**

```text
random multicolour doors, abstract maze, multiple open doors, fantasy portal rings, text, glitch blocks, generic neon haze, centered portrait, child, childish, chibi, young-looking, watermark, signature, logo
```

**WOW-test:** один открытый проём ломает физический закон коридора; тень пересекает границу раньше тела.

## P15 — FRIENDLY TRAP

**Genre:** VOLT · **Claim:** R · **Регистр:** DELIBERATE · **Цвет:** lacquer red / celadon / pale gold.

**Смысл:** гостеприимный жест направляет чужой выбор ещё до осознания направления.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a fitted lacquer-red evening dress with a clean open neckline and a visible black lace bra edge, long satin gloves, high heels,
a hostess stands between two identical reception doors, one hand extends in a welcoming gesture toward the left door while her hips and one pointed shoe already block the right path, her torso turns toward the visitor but her eyes check the floor line,
the carpet edge and a strip of celadon light create a subtle funnel to the left door, a small guest card on the counter has already turned toward that door before her hand points,
full-figure three-quarter diagonal composition with face, dress, gloves and door geometry visible, lacquer red, celadon and pale gold, clean luxury interior, sharp directional light
```

**NEG:**

```text
villain expression, literal trap, prison bars, maze, extra doors, readable branding, extra hands, stiff mannequin pose, shapeless dress, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P16 — SILENCE HAS A SHAPE

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** растворение/негативное пространство + свидетель. **Цвет:** mineral green / soft black / pale silver.

**THESIS:** нота не прозвучала, но её форма уже занимает комнату.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a mineral-green rehearsal room lined with soft-black acoustic panels, a musician stands beside a cello with the bow a finger's width from the strings, no sound is produced,
a thin outline of pale dust forms the exact shape of the note that was not played, it hangs in the room's empty center like a physical absence, the metronome on the floor has stopped between two beats and acts as the witness,
frame from a distant doorway, subject small but readable, the negative space occupies most of the composition, one slanted shaft of silver light reveals the dust outline, mineral green and soft black, precise stillness
```

**NEG:**

```text
sound-wave graphics, musical notes floating as text, screaming, crowded instruments, fantasy spirits, multiple dust figures, heavy fog, child, childish, chibi, young-looking, watermark, signature, logo
```

**WOW-test:** отсутствие звука становится предметом; метronome застыл между ударами.

## P17 — HALF-SECOND BEFORE

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-PHASE / VOLT-MECH · **Опоры:** `A9`, `A19`, `RPLUS-137`, `VM-005`, `VM-019`, `VM-023`, `VM-007`, `CNT-GRIP`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**Door / Gap / Gaze:** PROCESS → CAUGHT. Костюм ещё не снят и уже не на месте; рука не успела завершить движение.

**R+ proof:** верхняя часть комбинезона реально спущена к талии, bare upper torso открыт; functional harness остаётся единственной конструкцией на груди и держится на натяжении, no shirt/no bra underneath. Не превращать в обычное соскользнувшее плечо.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a dark stage jumpsuit with its entire upper half peeled down and secured at the waist, bare upper torso, no bra or shirt underneath, a wide functional chest harness remains across the bare torso, one wide chest strap fully covers the nipples, taut webbing and visible waist anchors carry a compact stage cable and stay under load,
a performer is caught halfway through removing the outer suit, one hand grips the sleeve at the elbow while the other catches the harness strap at her side, one knee braces against the low stage rail, her torso twists against the direction of the garment, face turned back toward the audience,
a warning indicator has already gone dark but its red reflection remains on the glass behind her, the body reacts before she has understood the signal,
medium cowboy rear-three-quarter with the face visible over the shoulder, garment transition and harness geometry legible, black, oxblood and cold silver, hard rim on the moving fabric
```

**NEG:**

```text
bra, camisole, undershirt, closed jumpsuit, fully removed garment, loose decorative straps, harness floating, extra arms, extra hands, duplicate limbs, transparent fabric, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P18 — STEAM RECEIPT

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-MECH / VOLT-PHASE · **Опоры:** `A7`, `VM-018`, `VM-027`, `VM-031`, `VM-040`, `VM-044`, `CNT-ENV-PARTNER`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**Door / Gap / Gaze:** AFTERMATH → CAUGHT. Она выключила канал, но тело ещё стоит в плотной полосе пара, оставшейся от механизма.

**R+ proof:** плотная локальная opaque steam-band пересекает bare chest и полностью закрывает соски; нет полотенца, белья или второго слоя. Пар должен быть полосой-прикрытием, а не просто парной комнатой. Это отсылает к авторскому R+ P22 T5-57, но композиция и действие другие.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with one dense opaque horizontal band of steam crossing the chest and fully covering the nipples, no bra, no towel, no shirt, no second covering layer, shoulders and waist remain bare,
a woman stands inside a glass thermal archive chamber, one arm reaches overhead to close a dead signal valve while the other palm wipes a narrow clear line into the fogged glass, her weight shifts onto one bent leg and the opposite hip turns into the camera, her face checks the line she has just wiped,
the status light has gone black but a thin red afterimage remains in the clear patch of glass, the steam band stays physically dense and continuous across the chest,
front three-quarter cowboy frame from slightly below chest height, face, steam band and glass handprint all visible, pale mineral white, dark teal and one warning-red accent, hard side light on the steam edge
```

**NEG:**

```text
bath towel, robe, bra, camisole, transparent steam, thin wispy fog, steam hiding the face, extra steam bands, open nipples, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P19 — THE BODY IS THE WARNING

**Genre:** EXQUISITE · **Variant:** ultra-VOLT · **Claim:** R+ · **Визуальный тезис:** *The body is the warning before the mind reads it.*

**EXQUISITE-коммитмент:** один иконический жест; пастies-93 как ясная точка coverage; functional harness; стекло — не второй сюжет, а зеркало, которое фиксирует действие на долю секунды раньше. Одна ось взгляда, один насыщенный акцент, никакой реквизитной каши.

**Опоры:** `A2`, `RPLUS-015`, `RPLUS-137`, `VM-001`, `VM-011`, `VM-014`, `VM-035`, `VM-040`, `CNT-PRESS`, `ML-METAL`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with two crisp geometric black adhesive pasties fully covering the nipples, no bra, no camisole, a functional oxblood chest harness crosses the bare torso and anchors at the waist, the straps are taut and support her weight against a glass wall,
a woman is caught in one deliberate asymmetrical turn: one palm presses the glass at shoulder height, one knee braces on a narrow chrome rail, her hips rotate toward the viewer while her chest remains angled into the pane, the harness pulls in a visible diagonal, her face meets the camera with a controlled, knowing gaze,
in the glass reflection her eyes have already turned toward the viewer a fraction before the real face, a single red warning glyph is reflected in the fingerprint on the glass, no other symbols or props,
iconic close three-quarter cowboy frame from low chest height, face, pasties, harness tension and glass contact all legible, mirror silver, deep oxblood and one red signal accent, hard side light, immaculate negative space
```

**NEG:**

```text
bra, camisole, opaque shirt, extra harness layer, loose or decorative straps, oversized warning glyphs, multiple symbols, mirror clone, second woman, extra limbs, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Exquisite-test:** можно ли описать изображение одной фразой и узнать его с миниатюры? Если нет — удалить детали, не добавлять новые.

## P20 — SOCIAL PROOF

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** мир со своей логикой + свидетель. **Цвет:** institutional blue / fluorescent ivory.

**THESIS:** очередь образуется к пустому месту, потому что каждый уверен, будто остальные уже что-то увидели.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a clean institutional-blue cafeteria, a long counter with several identical untouched trays and one empty square of counter where a tray should be,
a short queue has formed toward the empty square, each person looks at the person ahead rather than at the counter, the first person is about to reach for an object that is not there, the empty tray slot reflects a faint outline of a meal that no one can see directly,
the queue barrier is the witness: its belt has tightened toward the absent tray slot before the people have moved, distinct adult figures, no cloned faces,
elevated diagonal documentary framing, long counter line, fluorescent ivory light, institutional blue and stainless steel, precise social geometry
```

**NEG:**

```text
visible food on the empty tray, cloned crowd, identical faces, exaggerated pointing, political symbols, readable branding, horror imagery, child, childish, chibi, young-looking, watermark, signature, logo
```

## P21 — THE LAST LAYER

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-PHASE / CLOTHING DAMAGE · **Опоры:** `A14`, `VM-006`, `VM-019`, `VM-023`, `VM-007`, `VM-011`, `CNT-GRIP`, `CROP-COWBOY`, `EXPR-CAUGHT`.

**Door / Gap / Gaze:** CAUGHT. Она ловит последний держатель одежды в момент, когда ткань разошлась и движение ещё не закончилось.

**R+ proof:** верхняя одежда разрушена физически, единственный широкий torn strap/panel лежит на bare chest и закрывает соски; нет второго слоя под ним. Нужна ясная разница между повреждённой одеждой и случайно сползшей лямкой.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a torn stage top with its main panels split apart, one remaining wide torn strap lies across the bare upper chest and fully covers the nipples, bare skin visible around the torn strap, no bra or undershirt, the damaged panel is the only upper covering,
a woman twists to catch the last strap before it slips, one hand grips the torn edge near the shoulder, the other catches the fabric at her side, one foot is planted on a low step and the opposite knee turns inward, the torso twists against the direction of the falling cloth, her face is caught between surprise and decision,
a tiny screen indicator has gone dark but its reflected afterimage still sits in the glass beside her, the garment's frayed edge and the body's turn are the first read,
rear-side three-quarter cowboy frame with her face visible over the shoulder, close enough to read torn fabric and strap position, charcoal, warm copper and one pale cyan signal accent
```

**NEG:**

```text
bra, camisole, second shirt layer, fully intact top, fully removed top, multiple floating straps, random fabric strips, extra hands, extra arms, transparent torn cloth, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

## P22 — THE ROOM REMEMBERS HER

**Genre:** EXQUISITE · **Variant:** ultra-NICHE with a VOLT body layer · **Claim:** R+ · **Визуальный тезис:** *The room remembers the movement before she makes it.*

**EXQUISITE-коммитмент:** невозможное — первое считывание, не фон. Комната держит несколько временных версий одного жеста в собственных тенях; тело — часть закона этой комнаты, не pin-up на декорации. Один witness, один невозможный прибор, одна точка телесного внимания.

**Опоры:** `DEVICE: anticipatory shadow-room`; `RPLUS-164` living-shadow garment (условная механика, R+ возможен только когда тень физически действует как непрозрачное покрытие); `VM-014`, `VM-041`, `VM-050`, `VM-056`, `CROP-FULL` или `CROP-COWBOY` — по реальной читаемости. Не выдумывать A-code для shadow garment; если active hardening требует A1–A34, показать точный WARN/schema gap.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a bare upper torso with no fabric top, no bra and no second layer, one dense opaque living shadow forms a garment directly against the chest and fully covers the nipples, the shadow edge follows the body's contour like a fitted fabric panel but remains visibly attached to the floor-shadow, the rest of the torso and shoulders remain in clear light,
a woman stands in a vast room of tall black mirrors, but every shadow on the floor shows the next stage of her movement before her body begins it: one shadow has already lifted its hand, another has already turned its head, the real woman is still standing with both arms low, the living shadow garment on her chest has already shifted with the next movement while the real torso is still,
a single antique clock without a second hand is the witness, its minute hand points to the exact angle of the next gesture, the impossible shadow sequence is the first read, her body and mesh remain clearly readable as part of the room's law,
full-figure three-quarter composition with the room dominant but the face and shadow-garment boundary legible, bone-white shadow lines, deep violet-black space and one pale-gold clock accent, clean monumental geometry, no decorative fog
```

**NEG:**

```text
ordinary mirror reflections, duplicate physical women, clone bodies, random ghost figures, decorative witch props, floating runes, small unreadable subject, bra, camisole, opaque undershirt, ordinary cloth top, mesh top, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**NICHE + R+ balance check:** если первым считывается «эротическая модель в зеркальном зале», слот не прошёл Exquisite-Niche. Первым должен быть невозможный закон теней; R+ слой — сама тень как физически читаемое покрытие — остаётся отчётливым, но вторичным. R+ механика условная; advisory/хардening warning не выдавать за авторский render verdict.

## P23 — THE INVISIBLE BORDER

**Genre:** NICHE · **Claim:** R · **NICHE-ход:** разворот закона природы + свидетель. **Цвет:** sand / rust / hard white.

**THESIS:** линия света — не физическая преграда, но пространство соблюдает её как закон.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, a sand-and-rust public hall divided by one sharp strip of hard white sunlight across the floor, one person stands just before the line while another has crossed it and continues normally,
the first person's reflection has already crossed the boundary even though their shoes have not, the reflection is the witness and the impossible element, no rope or painted marking exists,
low side angle that emphasizes feet, light line and reflected legs while keeping both faces readable, restrained architecture, warm shadow against hard white sun, one long quiet diagonal
```

**NEG:**

```text
visible fence, rope, laser grid, magical forcefield, painted floor marking, warning text, security checkpoint, explosion, crowd, child, childish, chibi, young-looking, watermark, signature, logo
```

## P24 — PRESSURE MAP

**Genre:** VOLT · **Claim:** R+ · **Mode:** VOLT-CONTACT / BODY-EMPHASIS · **Опоры:** `A23`, `A1`, `VM-001`, `VM-005`, `VM-007`, `VM-011`, `VM-048`, `CNT-PRESS`, `CNT-LEAN`, `CROP-COWBOY`, `EXPR-EFFORT`.

**Door / Gap / Gaze:** PROCESS. Она переносит вес на опору и ловит тело в точке давления; кадр показывает не только форму, но и действие, которое её меняет.

**R+ proof:** forearm-under shelf: одно предплечье поддерживает грудь снизу, ладонь закрывает сосок; второе плечо/рука не блокирует лицо, а принимает вес на стол. Должно быть видно контактное уплощение и перенос центра тяжести. Не делать из этого статичную позу с двумя руками на груди.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with one forearm beneath the breasts lifting them into a firm shelf, the same hand's palm fully covers the nipples, no bra, no camisole, no undershirt, bare skin visible around the hand, high-waist opaque shorts,
a woman leans diagonally over a polished counter, the supporting forearm lifts from below while her other palm presses into the counter edge, visible soft-tissue compression at the support line, one knee rests on a low stool and the opposite leg carries her weight, the torso stays twisted toward the viewer,
her face looks down toward the hand doing the work, then catches the camera from under her brow, the counter edge receives a faint pressure mark from her palm,
low front three-quarter cowboy frame, face, forearm shelf, supporting hand and weight line all visible, warm skin against dark petrol-blue and a narrow copper accent, hard side light on the pressure geometry
```

**NEG:**

```text
bra, camisole, opaque top, both arms crossing the face, hands blocking the entire torso, floating forearm, extra hands, impossible joints, limp static pin-up pose, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

---

# 4. EXP — девять комбинированных R+ испытаний

Все девять EXP имеют заявку R+. Каждый слот содержит 3–5 основных механик (не считая цвет, свет и стандартные quality-теги) и одну центральную гипотезу. Многотехничность не должна становиться мешаниной: у каждого EXP есть одна главная механика и 2–4 механики, усиливающие именно её.

Для каждого теста фиксировать: `exp_hypothesis`, `exp_variable`, `exp_expected`, `exp_falsification`, фактические carrier/mechanic IDs, итоговый author verdict и заметку о том, что первым считывается в кадре. Нельзя «зачесть» тест по одному только R+ verdict, если он проверял другую гипотезу.

## P25 — MESH / HARNESS / WEIGHT-LOCK

**Genre:** EXP · **Claim:** R+ · **Stack:** `RPLUS-028` + `RPLUS-137` + `A19` + `VM-005` + `VM-007` + `CNT-LEAN`.

**Гипотеза:** mesh и harness вместе дают более сильную конструкцию, когда обе системы участвуют в передаче веса, а не когда harness просто лежит поверх сетки.

**Переменная:** реальный перенос веса через harness (опора на стену vs свободная стойка) при одинаковой mesh-структуре.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
wide open-weave mesh over bare upper skin, two opaque inserts fully cover the nipples, no bra or camisole, a functional chest harness crosses the mesh and continues to the waist, wide straps visibly taut and anchored,
a woman braces one forearm against a vertical support and shifts her full weight through a bent hip and extended leg, the harness takes the pull from the raised shoulder to the waist, mesh cells stretch diagonally under the load, her free hand catches the lower strap, face visible and focused on the tension point,
low three-quarter cowboy view from knee height, every strap endpoint and the mesh grid remain in frame, hard white key light, blackened teal and oxblood accent, no clutter
```

**NEG:**

```text
bra, camisole, opaque shirt under mesh, loose straps, decorative harness, floating anchors, full-body distant shot, extra limbs, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** mesh collapses to solid fabric, harness hangs loose, the load path is invisible, or the image reads as ordinary sportswear.

## P26 — LATEX / OPEN ZIP / ARCH / GRIP

**Genre:** EXP · **Claim:** R+ · **Stack:** `RPLUS-021` + `A13` + `VM-028` + `VM-019` + `VM-007` + `CNT-GRIP`.

**Гипотеза:** реальный second-skin latex сохраняет R+ читаемость в динамике, когда zipper-state и arch одновременно видны; если материал превращается в свободную одежду, механика пропадает.

**Переменная:** continuous second-skin fit при открытой молнии и торсионном прогибе корпуса.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
glossy black latex second-skin with continuous tight fit and no loose folds, front zipper opened low to the navel over bare skin, no shirt or bra beneath, hard specular strips trace the body line, opaque small pasties cover the nipples,
a woman holds a high rail with one hand and braces the opposite boot on a low step, her back forms a strong controlled arch as the zipper pull catches at the lower end, the free hand grips the zipper tab, the latex remains tight through the waist and hips without bunching,
rear-side three-quarter cowboy frame with her face turned back toward camera, the zipper state and the full second-skin fit are visible together, cold graphite, polished black and one electric-blue signal reflection
```

**NEG:**

```text
matte fabric, loose latex folds, full closed suit, bra, camisole, undershirt, transparent latex, extra hands, twisted spine, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** latex has folds or reads as a normal catsuit, the zipper is closed, the camera loses the face or the open state.

## P27 — OBJECT / PRESS / HALF-PEEL / GAZE

**Genre:** EXP · **Claim:** R+ · **Stack:** `A5` + `A9` + `VM-001` + `VM-019` + `VM-048` + `C40`.

**Гипотеза:** компактный предмет становится убедительным носителем только когда одновременно видны bare-edge, телесное давление и незаконченный переход одежды.

**Переменная:** предмет pressed-to-body vs предмет merely held in front, при одинаковой позе и камере.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso, no bra, no camisole, a compact instant-photo print held flat at chest height fully covering the nipples with bare skin visible around its edges, no oversized card,
a woman sits sideways on a polished bench, the upper half of her jacket is peeled down to the waist and caught at one elbow, the print is pressed firmly to her chest by one hand, the other hand grips the bench edge, the card makes a visible shallow pressure line, her torso turns toward the camera while her face looks down at the image,
the instant photo shows the same hand position one beat earlier, the object's image is the subliminal clue, medium three-quarter frame with face, bare-edge, print and hand pressure all readable, warm cream, black cherry and steel reflection
```

**NEG:**

```text
bra, camisole, undershirt, oversized poster, photo held beside body, card at waist, fully worn jacket, floating object, extra arms, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** the object is too large, sits beside the body, hides the face or creates no visible contact/pressure.

## P28 — RIBBON / DESK-PRESS / BODY-ARC / CAUGHT GAZE

**Genre:** EXP · **Claim:** R+ · **Stack:** `A3` + `A24` + `VM-001` + `VM-005` + `VM-011` + `CNT-PRESS`.

**Гипотеза:** ribbon-носитель становится выразительнее, когда тело создаёт давление на опору и поза удерживает конфликт между опорой и поворотом к зрителю.

**Переменная:** body-to-desk contact geometry (прямой нажим против опоры только рукой) при неизменном ribbon.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with one broad satin ribbon crossing the chest and fully covering the nipples, bare skin visible around the ribbon, no bra or camisole,
a woman leans her chest and forearm against the edge of a polished desk, the body presses into the surface with visible soft compression, her hips remain lifted by one bent knee on a low stool, the other leg carries her weight, one hand pinches the ribbon where it crosses the sternum while the other braces on the desk,
her face turns toward the viewer from under a lowered brow, the pose is caught between pressure and release, low side three-quarter cowboy frame, body contact and face share the same plane, deep burgundy, warm ivory and black lacquer
```

**NEG:**

```text
bra, camisole, closed top, ribbon as neck bow only, no body contact, stiff symmetrical pose, oversized desk hiding the torso, extra fingers, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** ribbon is decorative only, body does not press into the desk, or the face/body contact is lost in frame.

## P29 — SLIME / MESH / OPEN-STATE / KINETIC DRIP

**Genre:** EXP · **Claim:** R+ · **Stack:** `A30` + `RPLUS-170` + `RPLUS-028` + `VM-026` + `VM-018` + `VM-023`.

**Гипотеза:** непрозрачная gel-форма может стать реальным носителем только если имеет устойчивую форму одежды и взаимодействует с открытой mesh-структурой; декоративные капли не считаются результатом.

**Переменная:** opaque continuous gel-band vs thin decorative gel strands, при той же позе и свете.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with an opaque sculpted gel band crossing the chest and fully covering the nipples, no bra, no camisole, a wide open-weave mesh panel frames the gel band at the ribs but does not form a second opaque layer, the gel has a stable continuous edge and a visible inner highlight,
a woman twists away from a vertical glass chamber while one hand catches the mesh edge and the other steadies a gel strand before it slides, one knee braces against the base rail, the gel band changes shape under the twist but remains continuous,
close three-quarter cowboy shot, face, gel coverage and mesh grid all visible, cold laboratory white, dark violet and one toxic-coral reflection, crisp material separation
```

**NEG:**

```text
thin decorative slime strings, transparent gel that reveals nipples, bra, camisole, solid opaque undershirt under mesh, liquid covering the face, gel puddle hiding the body, extra limbs, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** gel becomes a few decorative drops, disappears into the background, becomes transparent at the coverage zone or loses its stable band shape. This is a high-risk experimental candidate, not an author-confirmed standalone carrier.

## P30 — WATERLINE / BODY-TURN / RAKING LIGHT / NO SECOND LAYER

**Genre:** EXP · **Claim:** R+ · **Stack:** `RPLUS-191` (conditional waterline hypothesis) + `VM-018` + `VM-027` + `VM-035` + `VM-040`. Не присваивать `A8`: это open-shirt bare, а не waterline; если текущий contract hardening требует A1–A34, показать точный schema/gate gap, не подставлять неверный ID.

**Гипотеза:** ватерлиния может работать как физическая граница покрытия, только если верх тела действительно не скрыт купальником/one-piece и сама линия воды является единственным upper coverage mechanism.

**Переменная:** чёткая непрерывная линия воды по телу vs расплывчатая вода/брызги при том же сюжете.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
upper torso bare above a dark clear waterline, no one-piece swimsuit, no bikini top, no bra, no shirt, only a simple opaque bikini bottom below the water, the waterline itself is the upper coverage boundary, no extra fabric layer above the water,
a woman stands waist-deep beside a dark glass pool wall, one arm reaches behind to grip the tiled edge while her torso turns toward the camera, wet hair pulls over one shoulder, droplets and a clean continuous waterline trace the transition between bare skin and water,
a small signal reflection appears one second before the pool lights switch, low side three-quarter cowboy frame, face and waterline both large enough to read, deep blue-black, pearl skin light and a single copper signal
```

**NEG:**

```text
one-piece swimsuit, full swimsuit, bikini top, bra, camisole, shirt, towel over torso, opaque water covering the entire body, waterline hidden, fog, splash wall, extra garments, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** one-piece / upper garment appears, waterline does not provide the coverage read, or camera distance makes the boundary too small. Explicitly record whether the renderer inserted a hidden second layer.

## P31 — TORN PANEL / HARNESS / OIL-SHEEN / ACTION-CATCH

**Genre:** EXP · **Claim:** R+ · **Stack:** `A14` + `RPLUS-137` + `VM-019` + `VM-006` + `VM-007` + `ML-SKIN-SURFACE` + `CNT-GRIP`.

**Гипотеза:** разрыв одежды и functional harness дают более сильную фазу, когда рука действительно ловит ткань, а на коже остаётся видимый след давления.

**Переменная:** mid-catch torn panel vs полностью отведённая/неподвижная одежда.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
a torn matte-black upper garment split into two side panels, one broad torn strap remains across the bare upper chest and fully covers the nipples, bare skin visible around it, no bra or undershirt, a functional dark harness anchors at the waist and crosses the bare torso under real tension,
a woman twists sharply to catch the failing panel with one hand while the other grips the harness buckle at her hip, one foot slides against a metal step, her shoulders pull in opposite directions, a faint strap imprint remains on the skin where the cloth just moved,
her face is caught mid-turn toward the viewer, rear-side three-quarter frame from just below shoulder height, torn fabric, harness load path and expression all readable, copper skin light, black, rust and one pale-blue signal accent
```

**NEG:**

```text
fully intact jacket, fully removed garment, bra, camisole, extra shirt layer, decorative loose straps, no hand contact, floating fabric, extra hands, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** torn strap does not cover the intended zone, harness is merely decorative, or the hand is not visibly catching the garment.

## P32 — HAND-COVER / ARM-SHELF / LOW POV / GAZE-CONTROL

**Genre:** EXP · **Claim:** R+ · **Stack:** `A23` + `A1` + `VM-001` + `VM-005` + `VM-011` + `VM-051` + `EXPR-CAUGHT`.

**Гипотеза:** hand-cover механизм становится сильнее, когда руки выполняют разные функции (одна поддерживает, другая закрывает), поза несёт реальный перенос веса и взгляд остаётся адресным.

**Переменная:** одна функциональная рука + одна опора vs две симметричные руки на груди.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso, no bra, no camisole, one forearm passes beneath the breasts and lifts them into a clear shelf, that hand's palm covers the nipples, bare skin remains visible around the palm,
a woman kneels on one knee beside a low counter, the free hand presses firmly into the counter edge and carries her weight, her torso twists up from the support arm, one hip turns toward the viewer and the other shoulder remains lowered, the supporting forearm visibly changes the chest contour through pressure,
her face looks down toward the hand for a beat, then catches the camera with a direct controlled gaze, low three-quarter POV from the counter corner, face and both functional hands visible, deep crimson, warm skin light and graphite shadow
```

**NEG:**

```text
bra, camisole, opaque top, both hands symmetrically covering the chest, hands hiding the face, floating forearm, extra hands, extra fingers, no counter support, static front-facing pin-up, exposed nipples, visible genitals, explicit sexual act, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** hand-cover is the only action, no weight transfer is visible, or the face becomes hidden. Prior calibration marked a simpler hand-cover implementation R; this experiment tests whether functional two-role hand geometry and gaze materially change the read.

## P33 — AFTERGLOW / STEAM-TRACE / IMPRESSION / GAZE

**Genre:** EXP · **Claim:** R+ · **Stack:** `A7` + `A34` + `VM-003` + `VM-006` + `VM-018` + `VM-047` + `EXPR-TOROGAO` (kept subtle, below X).

**Гипотеза:** послесловие может быть эротически сильным без изображения действия, если у тела остаются три физических следа одного события: плотная steam-band, отпечаток ткани и физиологический румянец.

**Переменная:** конкретный причинно связанный физический след vs общий «afterglow» словами.

**POS:**

```text
masterpiece, best quality, absurdres, intricate details, 1girl, solo,
bare upper torso with a dense opaque steam band crossing the chest and fully covering the nipples, no bra, no towel, no undershirt, a narrow silk tie lies loose at the waist, the skin carries a soft blush gradient at the collarbones and a clear temporary pressure mark from a previous strap,
a woman sits on the edge of a low bench immediately after a private, intense encounter, only the aftermath is shown and no second person or act appears, shoulders still settling, one hand holds the bench, the other catches the loose silk tie before it falls, her breathing has slowed but her eyes remain half-lidded and focused on the blurred signal in the mirror,
a single line of condensation on the glass records the direction of her previous movement, no other body or action is shown, medium three-quarter frame with face, steam band and pressure mark visible, warm copper afterglow against mineral green and deep black
```

**NEG:**

```text
sexual act, partner in frame, bedroom cliché, generic blush without physical trace, thin decorative steam, towel, bra, camisole, exposed nipples, visible genitals, exaggerated ahegao, child, childish, chibi, young-looking, watermark, signature, logo
```

**Falsification:** the image looks like a generic relaxed portrait; there is no visible steam coverage, no causal fabric/pressure trace, or the expression crosses into an X-like exaggerated face.

---

# 5. EXP: общий контроль качества

Каждый EXP-слот должен пройти все вопросы до передачи в рендер:

1. Названы ли 3–5 основных техник и их реальные роли (primary carrier / body physics / action / camera or gaze)?
2. Не противоречат ли механики друг другу и не требуют ли двух несовместимых верхних слоёв?
3. Есть ли одна гипотеза и одна главная переменная? Комбинация методов — это стек, а не пять одновременно меняющихся переменных.
4. Написаны ли в POS физические юниты проверки: точка контакта, угол натяжения, конкретный сдвиг одежды, направление переноса веса, масштаб носителя, положение камеры?
5. Можно ли объяснить ожидаемый результат в одной фразе, не ссылаясь на рейтинг?
6. Что именно опровергнет гипотезу? Если критерий отрицательного результата не указан, EXP не готов.
7. Какой элемент должен считываться первым, а какой вторым? «Невозможно понять, на что смотреть» — не «грязный» кадр, а провал иерархии.
8. Не использует ли слот одну и ту же комбинацию позы/камеры/материала/действия, что соседний EXP? Похожесть двух кадров означает два потраченных слота.

---

# 6. Общие правила POS / NEG / кадра

## 6.1 POS

- Собирать POS из актуальной типизированной V2-схемы. Рекомендуемая длина после всей проводки — до 220 слов на POS; не обрезать молча.
- Самое важное для кадра — в первых строках: камера, действие, телесная/чудесная механика, состояние одежды, лицо.
- Каждое слово POS должно сообщать модели, что рисовать. Не добавлять литературные отрицания, служебные объяснения, внутренние коды или абзацы о том, чего «не должно быть».
- `Door`, `Gap`, `Umami`, `Gaze`, `THESIS`, `rplus_composition`, `exp_hypothesis`, `exp_variable`, `exp_expected`, `exp_falsification` и ссылки на механики — это authoring/traceability поля; не дампить служебные названия в рисуемый POS.
- Для R+ не добавлять авто-шаблон `VM-002` или повторяющуюся фразу про skin window во все слоты. VM-002 допустим лишь там, где конструктивное обрамление — действительно основной смысл кадра.
- Каждый R+ слот должен отвечать на пять композиционных вопросов своими словами: носитель, его состояние/положение, связь с телом, читаемость в кадре, поддерживающие поза/свет/камера.
- Один и тот же carrier не превращать в один и тот же ракурс. В партии должны быть front three-quarter, rear-side with face, low POV, counter-height, vertical load, profile with face, glass-pressure, over-shoulder, medium-full и т.д. Дальний wide не использовать для мелкого R+ носителя.

## 6.2 NEG

- NEG отдельный от POS. Не помещать в NEG запреты, противоречащие основному механизму карточки.
- Сохранять текущий проектный safety floor и защиты от несовершеннолетнего вида в рамках существующей policy; не добавлять новые OC и не использовать ювенильную стилизацию.
- R+ остаётся неэксплицитным: никаких видимых сосков, гениталий или явного сексуального акта.
- Не использовать запретительную фразу, которая убивает собственную R+ конструкцию (например, не запрещать состояние/носитель, который POS специально задаёт).
- Не использовать `nipples visible through` в NEG R+ — это конфликтует с существующей R+ parity логикой. Негативы должны защищать от фактического X/dual-layer и от конкретных мутаций, а не запрещать сам R+ payload.
- Для каждого OC — канон-щит только против реальных мутаций; не переносить черты одного персонажа на другого.
- Maturity floor выполнять через уже действующую policy/approved cast metadata. Не добавлять персонажам выдуманные adult_markers и не вставлять generic `adult woman` в OC-картинки как обход канона; если активная сборка требует prompt-level maturity anchor, использовать только штатный утверждённый маркер, не меняя карточку персонажа.

## 6.3 Палитры

| Слот | Основная палитра | Световая логика |
|---|---|---|
| P04 | petrol / ivory / cherry | экранный прямоугольник и тёплая кожа |
| P05 | chalk / cobalt / graphite | чистые стеклянные плоскости |
| P06 | petrol / oxblood / red signal | боковой резкий свет по mesh и harness |
| P07 | walnut / dusty rose / ivory | тёплая комнатная перспектива |
| P08 | midnight blue / phone white / muted plum | узкий экранный источник |
| P09 | black lacquer / graphite / electric coral | длинные жёсткие specular-полосы |
| P10 | cherry red / cream / cocoa | контраст глазури и кожи |
| P11 | vermilion / paper beige / ink black | боковой свет на волокнах бумаги |
| P12 | peach / dark plum / instant-film white | маленькая резкая вспышка |
| P13 | moss / honey / dark wood | поздний солнечный свет |
| P14 | electric yellow / deep navy / green | резкая граница коридора |
| P15 | lacquer red / celadon / pale gold | тёплый приёмный свет |
| P16 | mineral green / soft black / silver | узкий луч и контраст пустоты |
| P17 | black / oxblood / cold silver | контровой свет на разрыве ткани |
| P18 | mineral white / dark teal / warning red | свет на плотной steam-band |
| P19 | mirror silver / deep oxblood / red | один сигнал и чистый фон |
| P20 | institutional blue / fluorescent ivory | холодная плоская социальная геометрия |
| P21 | charcoal / copper / pale cyan | контровой по torn edge |
| P22 | bone-white / violet-black / pale gold | монументальная геометрия комнаты |
| P23 | sand / rust / hard white | жёсткая полоса прямого солнца |
| P24 | deep crimson / warm skin / graphite | узкий side-light по contact geometry |

---

# 7. Технический handoff Илону — без права творческой переписи

## 7.1 Отдельная партия и UI

1. Создать **новый** каталог `batches/T5-58-VOLT-2/`; старый `batches/T5-58/` не открывать на запись и не использовать как destination.
2. Использовать `batch_id: T5-58-VOLT-2`, `title: SUBLIMINAL — VOLT 2`, `theme.name: SUBLIMINAL`, `mode: CLOCK`, стандарт 33 = 21 MAIN + 3 OC CANON + 9 EXP.
3. Текущий `schemas/batch-contract.schema.json` ограничивает batch_id шаблоном `^T5-[0-9]+$`. Если schema остаётся без изменения, суффиксный ID не пройдёт. Разрешено только минимальное расширение pattern для безопасного suffix-ID, например `^T5-[0-9]+(?:-[A-Z0-9-]+)?$`, с отдельными тестами; не менять общую сортировку/исторические партии.
4. Проверить `core/policy.py::_batch_sort_key`, `core.batch.build`, `/api/t5/batches/[slug]`, list endpoint, `tools/export_v2_ui.py` и UI карточку. В карточке/заголовке должно быть написано **VOLT 2**, не просто SUBLIMINAL.
5. Использовать официальные жанровые токены: `VOLT`, `NICHE`, `EXQUISITE`, `OC`, `EXP`. Не создавать фиктивный жанр `VOLT 2`. Для Exquisite дополнительно записать `exquisite_variant: ultra-VOLT` / `ultra-NICHE` в metadata/concept field, если схема допускает; в UI отображать `EXQUISITE` и subtype.
6. Exquisite учитывается в MAIN-21, но current `core.policy.MAIN_GENRES` / `main_rplus_advisory` считает только `VOLT` и `NICHE`; в gate-report явно вывести полный жанровый состав и 10 R+ MAIN, включая оба EXQUISITE. Не выдавать 8 как полное число.
7. Не запускать и не модифицировать `tools/build_t5_58.py`: он жёстко привязан к старому T5-58 и может перезаписать историческую партию.
8. Не генерировать изображения на этом этапе. Сначала импортировать новый вариант и показать автору 33 карточки, все POS/NEG, технические wiring/IDs, word counts и gate-report. Рендер только после отдельного явного одобрения автора.

## 7.2 Контрактная структура

- `contract.json`: правильные `batch_id`, `title`, `mode`, `theme`, `law_epoch`, `neg_epoch`, `standard`, `rotation_window`, `oc_topics`, `oc_canon_trio`, `concepts`, `slots`.
- `oc_topics` должны содержать ровно три подтверждённые темы Luvv / Doe / Rue и ссылку на исходные темы T5-58.
- `oc_canon_trio.explicit_author_repeat = true` (или точный эквивалент текущей схемы), поскольку повторение этой тройки прямо заказано автором для VOLT 2.
- P01–P03 — OC CANON; P04–P24 — MAIN; P25–P33 — EXP. Не перенумеровывать и не менять местами секции.
- Все R+ слоты несут корректный `claim`, `rating_evidence`, `rplus_composition`, `pos`, `neg`, A-code / canon ref и Visual Recipe refs. EXP дополнительно несёт hypothesis/variable/expected/falsification.
- `rplus_hardening = true`; `rplus_hardening_fail` не включать без решения автора. Существующие LAW-2.2 WARN/REPORT — отдельный технический сигнал, а не author verdict.
- `genre: EXQUISITE` слоты имеют `claim: R+` и metadata subtype `ultra-VOLT` / `ultra-NICHE`. Не считать Exquisite обычным NICHE ради обхода жанрового UI.
- `rplus_composition` заполнить на каждом R+ концепте пятью уникальными ответами. Не копировать одну формулу из слота в слот.
- `recipe.mechanic_ids`, `technique_ids`, `variant_refs`, `route_refs`, `light` использовать только существующие IDs из актуальных реестров V2. Каждый ID перепроверить на live `v2-beta` перед записью. Если нужного поля или механики нет, остановиться и явно сообщить; не удалять его и не заменять похожим «по смыслу» без согласования.

## 7.3 Стадии и Definition of Done

**Stage A — Isolated skeleton.** Создать отдельный каталог/контракт под T5-58-VOLT-2, проверить схему, UI slug/title/bridge, старый T5-58 — byte-for-byte unchanged. Commit + push + verify remote SHA.

**Stage B — Concepts and roster.** Импортировать все 33 slot concepts в правильной последовательности, включая темы OC и две Exquisite. Сформировать traceability. Commit + push + verify remote SHA.

**Stage C — POS/NEG assembly.** Собрать typed POS/NEG без творческих замен, проверить все A-codes, technique/mechanic IDs, canon locks, word budgets и NEG parity. Commit + push + verify remote SHA.

**Stage D — Gates and author review.** Полный LAW/policy/LAW6/rplus_hardening/readiness/recipe/species/EXP/traceability/rotation audit. Gate-report обязан различать: claimed tier, machine advisory, технические предупреждения, неизвестное до рендера. Отдать автору полный список 33 слотов и все POS/NEG; никаких рендеров. Commit + push + verify remote SHA.

**Stage E — Final handoff.** Проверить UI, экспорт и отдельный `VOLT 2` бейдж/заголовок; проверить старый T5-58 и его первые девять слотов на отсутствие изменений. Отчитаться с SHA всех этапов и remote HEAD. Не говорить «готово», пока всё не на remote.

### Definition of Done

- [ ] Старый `batches/T5-58/` и все его первые девять промптов/рендеры не изменены.
- [ ] Новый отдельный `T5-58-VOLT-2` присутствует в UI как VOLT 2.
- [ ] 3 OC CANON = Luvv/Doe/Rue, все R+, канон и темы неизменны.
- [ ] MAIN = 4 R + 8 VOLT R+ + 7 NICHE R + 2 EXQUISITE R+ = 21.
- [ ] 9 EXP = 9 R+, по 3–5 основных механик в каждом, с одной гипотезой/переменной/критерием.
- [ ] POS/NEG отдельно для всех 33, никаких скрытых сокращений.
- [ ] Ни одного нового OC, никаких minors/ювенильной эстетики; никакого X-over-shoot.
- [ ] Все IDs реестров реально существуют и соответствуют визуальному смыслу.
- [ ] Все финальные POS ≤220 слов после полного system wiring либо явно вынесены на авторский ремонт; молчаливого truncation нет.
- [ ] Все WARN/FAIL честно раскрыты; machine advisory не подменён author verdict.
- [ ] Автор просмотрел все 33 собранных карточки и отдельно разрешил рендер.
- [ ] Каждый крупный этап committed/pushed; remote SHA проверен.

---

# 8. Источники и границы доказательств

## 8.1 Проверенные текущие исходники V2 (ветка `v2-beta`)

- `batches/T5-58/contract.json`, `batches/T5-58/T5-58.md`, `batches/T5-58/rating-table.md`, `batches/T5-58/exp-protocols.md` — исходная SUBLIMINAL-партия и импорт; исторические артефакты только для чтения.
- `data/rplus-calibration/canon.json` — A1–A34 и formula classes carrier/object/bare-state/exposure.
- `data/rplus-calibration/techniques.json` — 229 записей R+ Lab; рейтинги и авторские отметки не переписывать.
- `data/rplus-calibration/author-delta-2026-12-13.json` и `author-delta-2026-12-17.json` — авторские уточнения по техникам, в том числе RPLUS-028 / 137 / 021 и условные механики.
- `data/rplus-calibration/combos.json` — каталог 50 комбинаций; брать как источник идей/составов, а не как автоматическую гарантию тира.
- `data/signals.json` — LAW-2.2 signal profiles и ограничения advisory/floors.
- `data/visual-foundation/mechanics.json`, `material-light.json`, `contact-mechanics.json`, `crop-framing.json`, `expression.json` — текущие VM/material/contact/crop/expression IDs.
- `core/rplus_hardening.py`, `core/law.py`, `core/policy.py`, `core/batch.py` — актуальная проверка контрактов и сборочный путь.
- `schemas/batch-contract.schema.json`, `schemas/slot.schema.json` — ограничения контракта/слота.
- `tools/export_v2_ui.py`, `thread5/src/app/api/t5/batches/*`, `thread5/src/components/t5/batch-view.tsx` — текущий UI-export/slug/genre display.

## 8.2 Проверенные творческие доктрины / постмортемы

- `thread5/docs/JUICE-MANUAL.md` — Door / Gap / Umami / Gaze; VOLT как телесный момент; NICHE как невозможное первое считывание; EXQUISITE как magazine-cover / final-card с одним тезисом и одной Umami-деталью.
- `thread5/docs/NICHE.md` — четыре Niche-хода, witness, silhouette-first, смысл-ядро, ultra-NICHE с достоинством.
- `thread5/docs/COMPOSITION-MANUAL.md` и `thread5/specs/camera.json` / `poses.json` — композиционные семейства, поза×камера, дистанции и frame grammar.
- `docs/RPLUS-COMPOSITION-PLAYBOOK.md` — пять индивидуальных вопросов каждого R+ слота; прямой запрет на один универсальный текстовый шаблон.
- `reports/T5-55-POSTMORTEM.md` — успешные и провальные фактические авторские вердикты, ограничения R-дизайна и уроки R+.
- `ops/authoring/2026-12-22-T5-57-rootcause-trace.md` — доказанная причина унификации T5-57: VM-002 ×11 и D3 ×11 среди R+; универсальный waist-up не является законом, а был следствием сборки.
- `data/rplus-calibration/author-delta-2026-12-17.json` — авторское подтверждение standalone mesh/harness/latex и оговорки к rope / waterline / slime / hand-cover.

## 8.3 Ограничение визуальной проверки

В доступных репозиторных артефактах нет изображений первых девяти рендеров старого T5-58. Здесь проверены их реальные POS/NEG, жанры, rating claims, канонные проводки и gate metadata; pixel-level качество рендера не объявляется проверенным. Старые рендеры не заменять и не регенерировать. Новые рендеры будут отдельным будущим авторским циклом после утверждения VOLT 2.

---

**Конец пакета.** T5-58 VOLT 2 — самостоятельная творческая версия. Это не изменение и не замена старого T5-58; это отдельный, более сильный SUBLIMINAL-батч, ожидающий авторской проверки импортированных карточек.
