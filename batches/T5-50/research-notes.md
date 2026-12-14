# T5-50 — RESEARCH NOTES · NIGHT CITY STORIES

Исследовательский pass партии (директива 2026-12-14, PART 2 «RESEARCH —
REQUIRED BEFORE AUTHORING»). Все источники реально открыты и прочитаны
в ходе сборки; первичный материал отделён от вторичных комментариев.

## Cyberpunk 2077 — Night City

### Источники

1. **«Your Trip to Night City — Best Spots for Street Photography»**
   - URL: https://www.cyberpunk.net/en/news/50110/your-trip-to-night-city-best-spots-for-street-photography
   - Тип: официальный материал CDPR (первичный).
   - Что реально даёт: локации с их визуальным характером — Jig-Jig Street
     (Westbrook/Japantown): «glowing neons», sex shops, joytoy workers,
     street dealers, «street-side bars and food stalls», «looming
     skyscrapers»; Cherry Blossom Market — «pink cherry blossom tree
     holograms», lantern-lit glass-covered street market; Rocky Ridge и
     Badlands — abandoned town, «distinctive rock formations», wind farms,
     «Night City's lights far, far in the distance»; Dogtown — «city within
     a city», «crumbling streets», Heavy Hearts glass pyramid, Luxor
     Heights, Black Sapphire, stadium, black market, «slums of Longshore
     Stacks»; Reconciliation Park (Heywood) — зелёный «slice of
     tranquility», tall trees, wooden bridges, lake.
   - Ограничения: маркетинговый текст про режим Photo Mode; описания
     локаций точны, но дозированы.

2. **80.lv: «How Cyberpunk 2077's Night City Was Built Almost Entirely
   by Hand»** (интервью с арт-директорами CDPR)
   - URL: https://80.lv/articles/interview-how-cyberpunk-2077-s-night-city-was-built-almost-entirely-by-hand
   - Тип: интервью с разработчиками (первичные слова команды, вторичная
     площадка).
   - Что реально даёт: город построен «almost entirely by hand» —
     художники расставляли здания, рекламу, мусорные баки и листы бумаги
     вручную; «controlled chaos» с коммерцией на каждом углу; четыре
     хронологических визуальных стиля города: выцветший 80-е-ретро-киберпанк,
     яркий 60-е-пластиковый китч, корпоративный неомилитаризм,
     псевдо-натуральный нео-китч для сверхбогатых; у каждого района своя
     история и цветовое кодирование; «rule of contrast» между районами;
     вертикальность как композиционный инструмент; Dogtown — песок, пыль и
     заросли для ощущения заброшенности; предметы быта (бумага, бутылки,
     скамейки) задают масштаб человеку.
   - Ограничения: интервью о процессе, не энциклопедия локаций.

### Как это вошло в партию

- Контраст «корпоративная роскошь над уличной бедностью» → P14 (угловой
  офис, платиновая палитра) против P21 (лапша в три часа ночи) и P22
  (mailroom, флуоресцент).
- Jig-Jig Street / Cherry Blossom Market как «плотный рынок» → P02
  (VENATOR Qwen на людском рынке) и P11 (УФ-тейп-стойло ночного рынка).
- Badlands/Rocky Ridge «город далеко-далеко внизу» + wind farms → P06
  (MELANCHOLY C, ретранслятор на рассвете) и P20 (Badlands trade).
- «Almost entirely by hand» / плотность и signage как СРЕДА (не фон) →
  профили NIGHT_CITY_DOMINANT во всех EXP-триплетах.
- Reconciliation Park-контраст «зелень среди бетона» не потребовался —
  осознанно оставлен за кадром, чтобы не разбавнять урбанистическую
  доминанту партии (задокументировано как решение, не упущение).

## Cyberpunk: Edgerunners — Season 1

### Источники

1. **Wikipedia: «Cyberpunk: Edgerunners»**
   - URL: https://en.wikipedia.org/wiki/Cyberpunk:_Edgerunners
   - Тип: вторичная сводка (факты релиза: Netflix, 13 сентября 2022,
     co-production CDPR × Studio Trigger).
   - Что реально даёт: фактологию (даты, студии, формат), базовый контекст
     «David Martinez… becomes an edgerunner».
   - Ограничения: энциклопедическая выжимка, не визуальный анализ.

### Что вошло в партию из S1 (через общеизвестный визуальный язык Trigger,
сверенный с фактологией и прессой)

- Высокая энергия и графическая резкость → стиль-юниты NIGHT_CITY_DOMINANT
  («Edgerunners graphic sharpness, high contrast»).
- Контраст плоти/хрома/одежды/машин → OC-01 CYBERPSYCHOSIS: тело, чьё
  отношение к собственным аугментациям нестабильно.
- Named-персонажи (David, Lucy, Rebecca, Maine) НЕ копируются — директива
  §2.2 прямо запрещает; созданы оригинальные взрослые персонажи.

## Cyberpunk: Edgerunners 2 — Season 2

### Источники

1. **CDPR Press: «Edgerunners 2 Update Announced for Cyberpunk 2077»**
   - URL: https://press.cdprojektred.com/en/news/1876/edgerunners-2-update-announced-for-cyberpunk-2077?pubDate=20261020
   - Тип: официальный анонс (первичный).
   - Что реально даёт: премьера 20 октября 2026 на Netflix, 10 эпизодов
     доступны; новый каст — «veteran edgerunner, a young cinephile, a
     chrome-obsessed delinquent, a Snake Nation netrunner»; режиссёр Kai
     Ikarashi; lead character designer Kanno Ichigo; standalone-история
     мести и искупления, «deeper than ever into the chaos and violence of
     Night City».
   - Ограничения: анонс-комьюнике, не визуальный разбор.

2. **Game*Spark: интервью с режиссёром Kai Igarashi (2026-10-27)**
   - URL: https://en.gamespark.jp/article/2026/10/27/1670.html
   - Тип: интервью с режиссёром (первичные слова автора).
   - Что реально даёт — прямо по пунктам директивы PART 2.3:
     - «frames-within-frames» техника «Romance Frame» (именована по
       персонажу Roman, который снимает) — god's-eye view, меняет тональность
       сцен, создаёт ритм и перцептивные разрывы (только Roman реагирует
       на «35mm», остальные не замечают);
     - аналоговая плёнка против цифровой насыщенности: сцена с «35mm»
       огромными буквами в эпизоде 1, которую режиссёр ждал отклонить —
       приняли; возбуждение Романа передаётся эстетикой аналоговой плёнки;
     - «shakiness in the Cyberpsycho's eyes» — нестабильность взгляда
       кибер-психоза сохранена из S1 и дополнена перцептивными элементами;
     - дневной Night City стал иконическим визуальным элементом S2 —
       внимание к тому, как свет входит в сцену;
     - everyday Night City life: «ordinary people you'd see in side jobs»
       (Kyoko, Yupi) — город ужасен, но обычные люди пытаются выжить;
     - различия с S1: другой режиссёр и молодая команда, angular-дизайны
       Kanno против Yoshinari, более offbeat-комедия, более позитивный
       финал, отказ от глорификации трагических смертей;
     - тема «what happens when your humanity is gradually squeezed out of
       you» — персонажи обязаны механизироваться, чтобы выжить, но не
       слишком — иначе cyberpsychosis.
   - Ограничения: интервью о режиссёрских решениях, без таймкодов.

3. **CDPR Blog «Back to Night City — Cyberpunk: Edgerunners 2 Transcript
   Included»**
   - URL: https://www.cdprojektred.com/en/blog/200/back-to-night-city-cyberpunk-edgerunners-2-transcript-included
   - Тип: официальный блог-транскрипт (первичный).
   - Что реально дало при открытии: страница отдаёт только cookie-consent
     обвес; содержимое транскрипта недоступно без сессии — честно
     зафиксировано как НЕ ПРОЧИТАНО. Требование покрыто интервью Game*Spark
     и пресс-релизом; цитирование транскрипта не выполнялось.

### Как это вошло в партию

- Вложенные рамки («Romance Frame») → P01 CYBERPSYCHOSIS: зеркало-в-зеркале
  (mirror-array), отражение запаздывает — одна вложенная рамка как
  контролируемое искажение, не двадцать глитчей (директива PART 6).
- Аналоговая плёнка в цифровой насыщенности → style-юниты
  BLADE_RUNNER_DOMINANT («analog film grain») во всех A3/B3/C3 и слот P05.
- «Кибер-психоз — нестабильность взгляда» → P01: стеклянно-голубые глаза
  теряют фокус, один зрачок шире; нити двигаются на полсекунды раньше рук.
- Дневной город → P19 (Corpo Plaza в полдень), P12 (рассветная крыша),
  P06 (рассветный Badlands) — анти-тезис «всё ночь и неон».
- Everyday people → MAIN-подход всей партии: повариха, курьер, механик,
  клерк, оружейница — «ordinary side jobs», не только наёмники.

## Blade Runner 2049 (вторичный референс)

### Источники

1. **Wired: «How Blade Runner 2049's VFX Team Made K's Hologram
   Girlfriend»** (интервью с VFX-супервайзером DNEG Paul Lambert)
   - URL: https://www.wired.com/story/blade-runner-2049-visual-effects-oscar-double-negative/
   - Тип: интервью с VFX-командой (первичные слова создателей эффекта).
   - Что реально даёт — «урок Joi» директивы PART 2.4 дословно:
     - Joi строилась как «simple, realistic» эффект, а не визардри:
       CG-версию актрисы разрезали пополам и композитили только заднюю
       половину поверх живого дубля — «the sense of a photographic volume»;
     - прозрачность между персонажами в эмоциональных сценах, «synced»
       моменты сливают двух актрис в третью женщину, которая появляется и
       исчезает;
     - гигантский розовый Joi-билборд: розовый против синего источника
       света, RGB-расщепление, «break ups» на большей структуре;
     - Лос-Анджелес: «a city under a cloud», «you would never see a
       pretty vista» — постоянная дымка/дым/снег/дождь; брутальные
       top-heavy здания, «feel oppressive when viewed from below»; Deakins
       держал полные чёрные зоны в кадре — VFX-художникам пришлось
       разрешить себе «black pixels» (негативное пространство как приём).
   - Ограничения: интервью о VFX-процессе; цвета даны через описания.

2. **AWN/VFXWorld: «Double Negative Delivers the Joi of Blade Runner
   2049»**
   - URL: https://www.awn.com/vfxworld/double-negative-delivers-joi-blade-runner-2049
   - Тип: интервью с Paul Lambert (первичные слова, вторичная площадка).
   - Что реально даёт: подтверждение механики «cut in half, back half
     composited» = объём; сцена слияния Joi/Mariette — обе сняты в одном
     положении и наложены; «Pink Joi» реклама — LED-экран 40×30 футов
     для интерактивного света; дождь как самый дорогой элемент рендера.
   - Ограничения: пересекается с Wired, использовано для подтверждения.

3. **The ASC (American Cinematographer): «Uncanny Valley: Blade Runner
   2049»** (интервью с Roger Deakins)
   - URL: https://theasc.com/article/uncanny-valley-blade-runner-2049
   - Тип: интервью с оператором (первичные слова).
   - Что реально даёт: практическое освещение прежде CGI; в штаб-квартире
     Wallace — 35 десятикиловаттных Fresnel по кругам на диммерах; в
     Лас-Вегасе — space lights + Maxi-Brutes с зелёным гелем и фильтры
     Tiffen (Moroccan Pink + 105 Orange) для красного мира; «pools of
     light surrounded by darkness» — изоляция; чёрные зоны кадра
     сознательно пустые.
   - Ограничения: ASC-материал частично за пейволлом — тезисы интервью
     получены из доступной части статьи.

4. **Colorway/Foundry: «The Iconic Look of Blade Runner 2049»**
   - URL: https://colorway.foundry.com/insights/film-tv/iconic-look-blade-runner-2049
   - Тип: материал поставщика ПО о работе Framestore (вторичный).
   - Что реально дало при открытии: страница отдаёт материал про
     Las Vegas Framestore («desolate look», песчаная буря, самый долгий
     рендер) и отсылку к Mari-пайплайну; раздела о палитре Joi нет.
   - Ограничения: обещанный в URL разбор палитры фактически отсутствует —
     честно зафиксировано; палитра взята из Wired/ASC-источников.

### Как это вошло в партию

- Joi-урок (объёмная проекция, тонкая прозрачность, телесный силуэт,
  без дыма/частиц) → P05 (MELANCHOLY B, синтетический компаньон) и
  весь EXP-триплет B: «volumetric hologram with subtle transparency»,
  NEG-гарды «particle smoke hologram», «glitch overlay».
- «Pools of light surrounded by darkness» / негативное пространство /
  чёрные зоны → все MELANCHOLY-слоты и BLADE_RUNNER_DOMINANT-профили.
- Контролируемая палитра (янтарь/бирюза/серый; Moroccan Pink + 105
  Orange как справка о происхождении «orange fog») → палитры P46_INK_WASH
  (A3), P195_HEARSE_GLASS (B3), P166_GLACIER_STEEL (C3), P09_CANDLE_AMBER
  (P05).
- Top-heavy брутальная архитектура → P04 (NCART-платформа как «vast
  concrete vault»), монументальная пустота C3/B3.
- Joi-билборд RGB-расщепление НЕ копируется (директива: проекция —
  объёмное присутствие, не билборд) — осознательное решение.

## Сводка влияний по слотам

| Влияние | Слоты |
|---|---|
| CP2077 плотность/signage/рынок | P02, P11, P17, P19, P20, P21, P22, P23, все *1-EXP |
| CP2077 Badlands/ветряки/дистанция города | P06, P20 |
| Edgerunners S1 резкость/контраст | style-юниты NC_DOMINANT |
| Edgerunners 2 Romance Frame / аналог | P01 (вложенная рама), P05, grain-юниты A3/B3/C3 |
| Edgerunners 2 дневной город | P12, P19, P06 |
| Blade Runner 2049 Joi-объём | P05, B-триплет (P28–P30) |
| Blade Runner 2049 пустота/палитра | P04, P06, P14, A3/B3/C3 |

## Ограничения исследования (честно)

- CDPR-блог транскрипт S2 — недоступен за cookie-стеной, не прочитан.
- Foundry-статья о палитре — заявленная тема отсутствует в теле, палитра
  взята из Wired/ASC.
- Weak-гайд 2026 (косплей-справочник Weak) скачан и распакован: страницы 3
  и 6 содержат развороты PRE-CYBERPSYCHOSIS и POST-CYBERPSYCHOSIS как
  изображения с минимумом текста; текстового описания «до/после» PDF не
  несёт — визуальное сравнение в этой сессии недоступно; зафиксировано
  как ограничение. Концепт P01 построен по словесным характеристикам из
  интервью (нестабильность взгляда, Romance Frame, выжимание
  человечности), а не по копированию визуала Weak; копирование Weak
  запрещено директивой PART 6 («Do not copy Weak's exact face, outfit»).
- Районы и локации использованы выборочно (директива PART 2.1: «reference
  directions, not a mandatory checklist»); неиспользованное
  задокументировано как решение.
