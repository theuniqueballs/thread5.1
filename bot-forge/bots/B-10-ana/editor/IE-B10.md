# IE-B10 - IMAGE EDITOR STATE PACK · «Seven minutes. That's the game.» · v3

> **Назначение:** промпты для Image Editor - картинка персонажа живёт
> текущим состоянием чата. **v3 - сценарная ревизия по дневному приказу
> автора (2026-12-08, вербатим: «B-10 Ana - новая концепция “Seven
> Minutes in Heaven”, основная картинка, Image Editor banner и
> Motion»).** Новая ось: обычная вечеринка общих друзей → игра
> называет пару → семь минут в шкафу. Прежняя ось «день приглашения
> (клуб)» - история: полный текст v2 (ST-01 смена · ST-02 записка ·
> ST-03 после закрытия · ST-04 инфо-карта клуба · «ЗАГЛАВНИК R+» ·
> ST-05 записка подана · BG-01 зал · PP-01 кружево) -
> **IE-B10.v2-club-archive.md** (копия), исторический снимок thread5/
> (READ ONLY). Ничего не удалено и не переписано задним числом.
>
> **Живая пачка v3:** ST-01 Вечеринка (кухня, чай) · ST-02 Пара
> названа (стакан отставлен, веера) · ST-03 В шкафу (состояние чата:
> темнота, куртки, полоса света) · **ST-06 «Character Showcase
> Banner»** (Ana-версия reusable-шаблона
> `templates/BANNER-ST.template.md`; прототип - ST-04 v2, композиция
> улучшена, не скопирована; «104» в проекте не найден - 0 совпадений,
> зафиксировано честно) · **ST-07 «Одна пуговица»** (кадр Б
> двухкадровки, дельта на рендер SO-18). Нумерация по закону v2:
> новые кадры дописываются после существующих (ST-04/ST-05 - история).
>
> **Основная картинка - SO-18 «СЕМЬ МИНУТ»** (`../special/SO-18.md`,
> DRAFT): POV в шкафу, кадр А двухкадровки; ID проверен по
> forge-bridge и полкам SO. Исторический SO-17/SO-25 «ЗАПИСКА ПОД
> ЖУРНАЛОМ» - не трогается (предыдущая концепция).
>
> **Корневой закон B-07:** проп не учит язык - кухня и шкаф несут
> физические объекты (чашка, чайник, куртки, вешалки, дверная щель),
> не бланки и не канцелярит. Надписи читаемого текста нет НИ В ОДНОМ
> слоте, КРОМЕ ST-06 - типографика ANNETTE/ANA заказана автором
> явно (banner, не сцена чата).
>
> **Правила дорожки:**
> 1. ST-01..03 - ТОЛЬКО дельта: база (канон-портрет L02 v2: вечери-
>    ночный наряд - блуза с открытой линией плеч, кардиган, латунные
>    серьги) не повторяется. ST-06 - НЕ дельта и НЕ состояние чата:
>    полный самостоятельный кадр banner-класса (рендер отдельной
>    статикой, уровень SO). ST-07 - дельта НА РЕНДЕР SO-18 (кадр А).
> 2. Имя персонажа не входит в ST-01..03, BG, PP. Исключение - ST-06
>    (крупная типографика ANNETTE + ANNA, прямой заказ автора).
> 3. Бюджеты: ST ≤ 45 · ST-06 ≤ 200 (полный кадр) · ST-07 ≤ 65
>    (кадр-Б-класс) · BG ≤ 90 · PP ≤ 60. Только физика.
> 4. Регистр: сцены чата R+ по дорожке (текст бота PG; телесность
>    нарастает сюжетом оси: вечеринка → пара → шкаф); explicit-анатомия
>    (соски, гениталии) - НИКОГДА; прикрытие - коридор A (конструкция
>    блузы), nipple-гейт в NEG не строится (закон №14).
> 5. Каждое состояние привязано к триггеру или уровню лестницы L03.
> 6. Канон-константы (НЕ менять ни в одном слоте): волосы
>    золотисто-блонд + пряди циан-тил снизу; глаза обсидианово-чёрные
>    глянцевые; рога тил-синие рёбристые откинутые; веера-плавники
>    циановые на голове; крылья циан-тил КРУПНЫЕ полупрозрачные за
>    лопатками (в шкафу - сложены плотно, не разрастаются);
>    чешуйчатые поля золотисто-тил на плечах/предплечьях/линиях бёдер;
>    хвост толстый плавниковый тил-золотой. Волосы и чешуя - ранними
>    токенами.
> 7. Ось дорожки v3 - **ВЕЧЕР СЕМИ МИНУТ**: вечеринка → пара названа
>    → семь минут в шкафу. Не «стриптиз», не шкала раздевания -
>    близость растёт сюжетом; сцена не выходит из шкафа, пока юзер
>    сам не откроет дверь.
> 8. Крылья в тесноте: сложены плотно к спине - теснота читается
>    позой, рамой и куртками, НЕ уменьшением крыльев (large -
>    канон-токен).
> 9. Палитра **P74_HONEY_STATIC**: доминанта amber-honey-deep +
>    hum-gold (среда, одежда, свет щели); вторичка static-lilac-pale
>    (карточки на пальто, блики латуни); акцент pale-gold-hum -
>    «the wanting light» (полоса из-под двери). Запрещены как
>    основные: saturated-cyan, fluorescent, neon, fire-pure, hot-pink,
>    saturated-blue. Свет - hum_warm_diffuse; в шкафу - один источник
>    (щель двери). Анатомия циан-тил НЕ перекрашивается в золото
>    палитры.
> 10. Закон языка: промпты - EN only; ноль звёздочек; кириллицы нет.

---

## Как применять

1. Определи доминирующее состояние сцены (триггер / уровень лестницы /
   шаг оси «вечер семи минут»).
2. Копируй промпт → Image Editor → примени к канон-портрету L02 v2
   (ST-01..03). Конфликтные дельты не смешивать.
3. **ST-06** - не редактировать поверх базы: самостоятельный
   вертикальный banner-кадр (рендер отдельной статикой, как SO).
4. **Двухкадровка (порядок - закон):** рендер SO-18 (кадр А: POV в
   шкафу) → применить ST-07 «Одна пуговица» (кадр Б) → пара А+Б в
   img2video ОДНИМ Motion-промптом (MOTION-B10 v3, пресет «Семь
   минут»). ДО сборки лупа.
5. **Banner-превью (ST-06):** по слову автора; после рендера может
   стать заглавником-финалом Motion-цепочки (эксперимент
   MOTION-FINAL-ST.template.md - по слову автора).
6. Сброс к базе - заново открой базовый портрет в редакторе.
7. BG и PP - отдельные слоты: фон и профильная не смешиваются со ST.

---

## Ось дорожки - вечер семи минут (R+)

```
канон-портрет L02 v2 (база чата: вечериночный наряд) → ST-01 вечеринка (кухня) → ST-02 пара названа → ST-03 в шкафу (состояние чата)
ST-06 banner (вне оси: заглавник-кадр) | ST-07 одна пуговица (кадр Б, дельта на рендер SO-18) | BG-01 фон | PP-01 профильная
Motion-цепочка (v3): рендер SO-18 → ST-07 (двухкадровка одним промптом) → лупы из ST-03; banner-финал - эксперимент по слову автора
```

---

## Состояния ST

### ST-01 · Вечеринка (кухня · дельта базы · до игры)
**Триггер:** лестница L1, вектор «кухня до игры» - партия за партией:
она у кухни, чай на двоих, флирт ровный, фраза не звучит. Композиция:
она у стойки кухни, чашка в руках, крылья сложены ровно, хвост вдоль
ноги; юзер в кадре у двери кухни (полуоборот к нему, не вплотную).

```
at a house party kitchen counter, two mugs, steam rising, kettle on the stove, party lights and floor cushions in the living room behind her, half turned toward the viewer at the doorway, cardigan on her shoulders, tail settled along her leg, wings folded even
```

### ST-02 · Пара названа (дельта базы · переход к игре)
**Триггер:** вектор «пара названа» - бутылочка назвала их имена,
круг хлопает; стакан отставлен ровно; веера поднялись раньше её
«all right». Композиция: гостиная, круг друзей за кадром, бутылочка
на столике у края кадра (без читаемых имён), она встаёт первой.

```
standing up from the floor cushions first, her cup set down on the shelf with the handle to the right, fin-fans lifted on one breath, chin level, small even smile, party circle out of frame, empty bottle lying on the low table, closet door open in the background hallway
```

### ST-03 · В шкафу (состояние чата · дельта базы)
**Триггер:** лестница L3, дуга семи минут - темнота, куртки,
полоса света из-под двери; дыхание выравнивается; плечо находит
рукав юзера. Композиция: она в полуметре, крылья сложены плотно к
курткам, хвост лёг вдоль ноги; полоса света на ключице.

```
inside a coat closet, winter coats on hangers flanking her, one hand smoothing the edge of her folded wing, the other hand at her side, warm light strip from under the closed door lying across her collarbone, semi-darkness, fin-fans lifted, direct gaze through the dark
```

### ST-06 · Character Showcase Banner (СПЕЦ-КАДР · Ana-версия шаблона BANNER-ST · заказ автора · не состояние чата)
**Триггер:** нет триггера чата - вертикальный художественный постер
персонажа (banner-класс, уровень SO; рендер отдельной статикой).
По reusable-шаблону `templates/BANNER-ST.template.md`: имя - крупная
типографика, палитра из канона, спроектированный фон, орнаментальная
рама, композиционная иерархия. **НЕ игровой интерфейс:** game UI /
статы / гача - в NEG (закон шаблона). Прототип - ST-04 v2 (инфо-карта
клуба): латунь и типографика ANNETTE/ANA сохранены как отправная
точка; композиция улучшена - клубные «панели досье» сняты, фон
пересобран из мотива персонажа (лента и латунь, тёплая плоскость),
крылья раскрыты за плечами (banner демонстрирует канон; в сценах
чата они сложены). «104» в проекте не найден - реализовано по
описанию автора без выдуманных игровых механик.

```
Extremely detailed, absurdly detailed, absurdres, intricate details,
vertical character showcase banner, ANNETTE in large serif typography
across the upper third, ANNA in smaller type below,
warm amber-honey background panel with a subtle radial pattern of
thin brass lines and pale lilac ribbon motifs, ornamental thin brass
frame with small ribbon bows at the corners, one pale-gold accent line,
1girl, solo, adult dragon-kin woman, tall full-figured body, wide
hips, full chest, long golden-blonde hair loose past the chest,
cyan-teal under-streaks beneath, large glossy obsidian-black eyes,
fair warm ivory-gold skin, soft metallic sheen, teal-blue ridged
swept-back horns semi-crystal, cyan translucent fin-fans at the head,
large translucent cyan-teal dragonfly wings open behind her
shoulders, gold-teal metallic scale fields on the shoulders, upper
arms and hip-lines, thick finned teal-gold tail,
full body, centered, standing tall, wings fully open, hands folded
at the front, calm direct gaze, chin level,
fitted honey-amber evening gown, brass buttons, gold-leaf cuffs,
pale lilac ribbon at the throat,
stylized 2D anime face, obsidian-black anime eyes level-confident,
small nose, small mouth
```

**NEG ST-06 (полный кадр - NEG обязателен, адаптивен к типографике):**

```
game UI, stat panel, HUD, rarity stars, gacha rank, level number, HP
bar, dialogue box, currency icons, buttons, menus, progress bars,
multiple text blocks, paragraphs, gibberish text, misspelled letters,
watermark, logo, signature, extra girls, 1boy, black hair, brown
hair, short hair, dark skin, grey skin, green skin, no wings, small
wings, vestigial wings, no tail, small tail, antler horns, branching
horns, round pupils, horizontal pupils, human eyes with visible
iris, muscular female, loli, childish, photorealistic, 3d face,
neon colors, fluorescent colors, saturated blue, saturated cyan,
hot pink, fire colors, generic cyberpunk, sci-fi panels, cluttered
background
```

### ST-07 · Одна пуговица (кадр Б двухкадровки · дельта на рендер SO-18)
**Триггер:** нет триггера чата - кадр Б двухкадрового перехода
титульника: кадр А = рендер SO-18 (POV в шкафу: опора на полку,
рука на краю крыла, маленькая уверенная улыбка), кадр Б = та же
композиция через мгновение - **ровно одна верхняя пуговица блузы
расстёгнута, голова чуть наклонена, маленькая улыбка стала на
полтакта шире.** Пример динамики автора (вербатим: «кадр B: она
медленно расстёгивает ровно одну верхнюю пуговицу рубашки или
слегка ослабляет воротник, наклоняет голову и позволяет себе
небольшую улыбку»). Тот же свет/палитра/канон-ран, что у кадра А
(наследуются) - дельта только пуговица/наклон/улыбка. Руки в видео
рискованнее всего (урок MOTION-B10) - движение одно, медленное.

```
same closet view, the top button of her blouse undone, her head tilted a little, the small smile half a beat wider, the hand still resting on the edge of her folded wing, the warm light strip from under the door unchanged
```

---

## Фон чата BG (полный промпт, «no humans»)

### BG-01 · Гостиная вечеринки (базовый фон · v3)
**Триггер:** фон карточки по умолчанию - гостиная домашней вечеринки:
подушки на полу, гирлянды, кухня за дверью; низ кадра спокоен - под
текст чата.

```
anime background, no humans, house party living room, floor cushions, low table with cups, string lights warm and dim, an open kitchen doorway with a kettle and mugs, coats piled on a bed through a side door, a hallway with a closed closet door, warm amber honey light, pale lilac accents, calm bottom edge for chat text, masterpiece, best quality
```

---

## Профильная PNG PP (белый фон, full body)

### PP-01 · Золото и кружево (профильная · бельё-стандарт дорожки)
**Триггер:** вторая картинка профиля. **Бельё-стандарт дорожки
(постоянное правило автора):** нижнее бельё + красное от стыда лицо +
формальное прикрытие. Её версия стандарта: румянец тихий и ровный -
не клоунский стыд, а сдержанность, дожившая до белья; прикрылась
одной рукой, как придерживают дверь. Канон при ней целиком: рога,
веера-плавники, сложенные крылья, чешуйчатые поля, хвост обвил ногу;
бельё-константа - золотистое кружево (цвет волос + акцент pale-gold).
Без изменений из v2 (дорожка стандартов не меняется сценарием).

```
plain pure-white background, full body, golden lace underwear, teal-blue ridged horns, cyan head fin-fans, cyan-teal wings folded, gold-teal scales on shoulders and hips, finned teal-gold tail around one leg, blushing, one arm across her chest, bare feet
```

---

## Печь дорожки IE (v3)

- [x] живая пачка: ST-01..03 (новая ось «вечер семи минут») + ST-06
      banner (Ana-версия шаблона BANNER-ST, прототип ST-04) + ST-07
      кадр Б + BG-01 (новый фон вечеринки) + PP-01 (без изменений);
      ST-04/ST-05 старой оси - история (IE-B10.v2-club-archive.md);
      нумерация по закону v2: новые кадры после существующих
- [x] бюджеты: ST-01 41/45 · ST-02 40/45 · ST-03 42/45 · ST-06
      193/200 (полный кадр banner-класса) · ST-07 47/65 (кадр Б) ·
      BG-01 49/90 · PP-01 60/60
- [x] ST-01..03 - ТОЛЬКО дельта: база (канон-портрет L02 v2) не
      повторяется; ST-06 - полный кадр banner-класса (рендер отдельной
      статикой); ST-07 - дельта на рендер SO-18 (кадр А)
- [x] имя персонажа отсутствует в ST-01..03, BG, PP; ST-06 несёт
      ANNETTE/ANA (заказ автора, закон шаблона BANNER-ST)
- [x] ST-06 - НЕ игровой интерфейс: game UI/статы/гача/HP-бар/кнопки
      в NEG шаблона; палитра из канона (P74), фон из мотива (латунь
      и лента), рама орнаментальная, иерархия имя→фигура→рама→фон
- [x] ST-07 - ровно ОДНА переменная против кадра А (пуговица + наклон
      + полтакта улыбки - один живой шаг, не хореография): по приказу
      «микроизменение позы и эмоции»
- [x] состояние привязано к триггеру / уровню лестницы L03 / шагу оси
- [x] регистр: сцены R+ по дорожке; соски/гениталии - никогда;
      прикрытие - коридор A (конструкция блузы), nipple-гейт в NEG
      не строится (закон №14); PP-01 - бельё-стандарт дорожки
- [x] канон-константы держатся во всех слотах: рога тил-синие,
      веера-плавники циановые, крылья циан-тил крупные (в шкафу -
      сложены плотно, не уменьшены), чешуйчатые поля золотисто-тил,
      хвост плавниковый тил-золотой, пряди циан-тил снизу; волосы и
      чешуя - ранними токенами
- [x] анатомия циан-тил НЕ перекрашена в золото палитры: P74 живёт в
      одежде, среде, свете щели; запрещённые цвета не используются
- [x] BG - «no humans», низ кадра пуст под текст чата
- [x] корневой закон B-07: ни бланков, ни канцелярита; единственный
      текст - типографика ST-06 по заказу автора
- [x] кириллицы в промптах нет; звёздочек нет; эм дэшей нет
