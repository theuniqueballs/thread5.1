# T5-51 — ТАБЛИЦА A+B СОЧЕТАНИЙ И 3×3 МАТРИЦА OCCLUSION

A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога (PL-id, коридор). A×B-слой в T5-51 НЕ АКТИВИРОВАН: исследовательская переменная партии — `occlusion_profile` (доля кадра, скрытая носителем слепой зоны: 80/20 · 50/50 · 20/80), а не регулировка силы позы. Билдер не создаёт пустых пар ради таблицы.

Профили: REVEALED_DOMINANT 80/20 · BALANCED 50/50 · CONCEALED_DOMINANT 20/80. Внутри каждой группы A/B/C сохраняются персонаж, сцена, действие, костюм/носитель, ПОЗА (одинаковый PL-id — урок PART 4 постмортема T5-50), камера и палитра; меняется только доля укрытия. Полный протокол — ниже.

| Слот | Группа | Профиль | Гипотеза | Поза · камера | Носитель | Заявка |
|---|---|---|---|---|---|---|
| P25 | A | REVEALED_DOMINANT (80/20) | H-occ-A1-rev80 | PL194 · D4×A11×F8 | angled mirror tiles + tape-93 (R+ carrier) | R+ |
| P26 | A | BALANCED (50/50) | H-occ-A2-bal | PL194 · D4×A11×F8 | angled mirror tiles + tape-93 (R+ carrier) | R+ |
| P27 | A | CONCEALED_DOMINANT (20/80) | H-occ-A3-con80 | PL194 · D4×A11×F8 | angled mirror tiles + tape-93 (R+ carrier) | R+ |
| P28 | B | REVEALED_DOMINANT (80/20) | H-occ-B1-rev80 | PL114 · D3×A02×F2 | steam bank + wrap over bra (R design) | R |
| P29 | B | BALANCED (50/50) | H-occ-B2-bal | PL114 · D3×A02×F2 | steam bank + wrap over bra (R design) | R |
| P30 | B | CONCEALED_DOMINANT (20/80) | H-occ-B3-con80 | PL114 · D3×A02×F2 | steam bank + wrap over bra (R design) | R |
| P31 | C | REVEALED_DOMINANT (80/20) | H-occ-C1-rev80 | PL433 · D5×A10×F5 | frosted partition + off-shoulder knit (PG-13 design) | PG-13 |
| P32 | C | BALANCED (50/50) | H-occ-C2-bal | PL433 · D5×A10×F5 | frosted partition + off-shoulder knit (PG-13 design) | PG-13 |
| P33 | C | CONCEALED_DOMINANT (20/80) | H-occ-C3-con80 | PL433 · D5×A10×F5 | frosted partition + off-shoulder knit (PG-13 design) | PG-13 |

## Полные протоколы 3×3

### P25 · H-occ-A1-rev80 · REVEALED_DOMINANT (80/20)
- сценарная группа: A — angled mirror tiles (зеркальные фасеты)
- утверждение: A1: та же стена и tape-93 при доминировании фигуры (80/20) — проверяется, остаются ли фасеточные карманы читаемой механикой слепой зоны, а не шумом
- переменная: occlusion_profile: REVEALED_DOMINANT (80/20) против A2 (50/50) и A3 (20/80)
- контроль: та же экскурсовод, тот же костюм, тот же фасеточный зал, та же поза PL194 и камера D4×A11×F8; сравнение внутри триплета A1/A2/A3
- reference signature: shard-hall: угловые зеркальные плитки — механика зеркального укрытия против целостности фигуры
- primary visual variable: share of the frame hidden by the facet pockets at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D4×A11×F8; pose geometry (chest-first to the facet plane); tape-93 carrier
- pose/camera: PL194 (chest-first into the facet plane) × D4×A11×F8
- carrier: angled mirror tiles + tape-93 (R+ carrier)
- ожидание: фигура и тейп читаются; карманы фасетов опознаются как намеренная слепая зона
- провал: фасеты съедают тейп/драп; слепая зона читается шумом; фигура теряется
- критерий читаемости: 80/20 опознаётся без брифа: фигура доминирует, карманы малы
- что смотреть автору: сравнить A1/A2/A3: не стал ли A1 «просто девушка у зеркала» — карманы обязаны работать механикой
- критерий вердикта: вердикт автора по триплету: фасеточные карманы читаются как слепая зона (не шум), тейп и драп опознаются, композиция не рассыпается

### P26 · H-occ-A2-bal · BALANCED (50/50)
- сценарная группа: A — angled mirror tiles (зеркальные фасеты)
- утверждение: A2: та же стена и тейп при сбалансированной доле (50/50) — проверяется, держит ли шов-граница носителя композицию, а не рассыпает её
- переменная: occlusion_profile: BALANCED (50/50) против A1 (80/20) и A3 (20/80)
- контроль: та же экскурсовод, тот же костюм, тот же фасеточный зал, та же поза PL194 и камера D4×A11×F8; сравнение внутри триплета A1/A2/A3
- reference signature: shard-hall: граница носителя как композиционный шов при неизменной позе/костюме/камере
- primary visual variable: readability of the seam between facet bands at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D4×A11×F8; pose geometry (chest-first to the facet plane); tape-93 carrier
- pose/camera: PL194 (chest-first to the facet plane) × D4×A11×F8
- carrier: angled mirror tiles + tape-93 (R+ carrier)
- ожидание: шов-граница читается намеренным; тейп/драп опознаваемы на обеих половинах
- провал: шов глушит тейп; граница читается случайной; фигура рвётся без композиции
- критерий читаемости: 50/50 опознаётся без брифа: половина читаема, половина скрыта
- что смотреть автору: сравнить A1/A2/A3: держит ли шов A2 композицию лучше полного укрытия A3
- критерий вердикта: вердикт автора: шов читается как намеренная композиция, не случайность; тейп/драп не теряются на границе

### P27 · H-occ-A3-con80 · CONCEALED_DOMINANT (20/80)
- сценарная группа: A — angled mirror tiles (зеркальные фасеты)
- утверждение: A3: та же стена и тейп при доминировании носителя (20/80) — проверяется нижняя граница читаемости: сколько фигуры достаточно, чтобы слепая зона осталась фигурой, а не пятном
- переменная: occlusion_profile: CONCEALED_DOMINANT (20/80) против A1 (80/20) и A2 (50/50)
- контроль: та же экскурсовод, тот же костюм, тот же фасеточный зал, та же поза PL194 и камера D4×A11×F8; сравнение внутри триплета A1/A2/A3
- reference signature: shard-hall: нижняя граница читаемости фигуры в фасеточном укрытии
- primary visual variable: minimum readable fragment share at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D4×A11×F8; pose geometry (chest-first to the facet plane); tape-93 carrier
- pose/camera: PL194 (chest-first to the facet plane) × D4×A11×F8
- carrier: angled mirror tiles + tape-93 (R+ carrier)
- ожидание: фрагменты опознаются как фигура с тейпом; укрытие — замысел
- провал: кадр — абстракция без фигуры; тейп потерян; слепая зона победила сцену
- критерий читаемости: 20/80 опознаётся без брифа: носитель доминирует, фрагменты на грани
- что смотреть автору: сравнить A1/A2/A3: где граница читаемости — на A3 или раньше
- критерий вердикта: вердикт автора: фрагменты достаточны для опознания фигуры и тейпа; укрытие читается как замысел, не как потеря кадра

### P28 · H-occ-B1-rev80 · REVEALED_DOMINANT (80/20)
- сценарная группа: B — steam bank (паровой банк)
- утверждение: B1: та же зала и костюм при доминировании фигуры (80/20) — проверяется, читается ли кромка пара как слепая зона, а не как ванная дымка
- переменная: occlusion_profile: REVEALED_DOMINANT (80/20) против B2 (50/50) и B3 (20/80)
- контроль: та же посетительница, тот же костюм, та же паровая зала, та же поза PL114 и камера D3×A02×F2; сравнение внутри триплета B1/B2/B3
- reference signature: steam hall: кромка пара как слепая зона против «просто дымки»
- primary visual variable: share of the frame hidden by the steam edge at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D3×A02×F2; pose geometry (chin on crossed forearms); steam carrier
- pose/camera: PL114 (chin stacked on crossed forearms) × D3×A02×F2
- carrier: steam bank + wrap over bra (R design)
- ожидание: фигура и костюм читаются; кромка пара опознаётся как намерение
- провал: пар читается фоном без функции; костюм потерян в дымке
- критерий читаемости: 80/20 опознаётся без брифа: пар — кромка, не баня
- что смотреть автору: сравнить B1/B2/B3: не стал ли B1 генерической ванной сценой
- критерий вердикта: вердикт автора: кромка пара — механика слепой зоны, не фон; фигура и костюм читаются

### P29 · H-occ-B2-bal · BALANCED (50/50)
- сценарная группа: B — steam bank (паровой банк)
- утверждение: B2: та же зала и костюм при сбалансированной доле (50/50) — проверяется, работает ли граница пара как композиционный шов, а не как обрез кадра
- переменная: occlusion_profile: BALANCED (50/50) против B1 (80/20) и B3 (20/80)
- контроль: та же посетительница, тот же костюм, та же паровая зала, та же поза PL114 и камера D3×A02×F2; сравнение внутри триплета B1/B2/B3
- reference signature: steam hall: граница пара как шов против случайного обреза
- primary visual variable: readability of the seam as the carrier's boundary at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D3×A02×F2; pose geometry (chin on crossed forearms); steam carrier
- pose/camera: PL114 (chin stacked on crossed forearms) × D3×A02×F2
- carrier: steam bank + wrap over bra (R design)
- ожидание: шов читается намеренным; верхняя половина держит сцену
- провал: шов — брак обреза; сцена не читается; пар — фон
- критерий читаемости: 50/50 опознаётся без брифа: половина в банке, половина над
- что смотреть автору: сравнить B1/B2/B3: держит ли шов B2 сцену лучше кромки B1
- критерий вердикта: вердикт автора: шов — граница носителя, не брак обреза; верхняя половина несёт сцену

### P30 · H-occ-B3-con80 · CONCEALED_DOMINANT (20/80)
- сценарная группа: B — steam bank (паровой банк)
- утверждение: B3: та же зала и костюм при доминировании носителя (20/80) — проверяется, читается ли фигура в разрывах банка или кадр теряет её в белом
- переменная: occlusion_profile: CONCEALED_DOMINANT (20/80) против B1 (80/20) и B2 (50/50)
- контроль: та же посетительница, тот же костюм, та же паровая зала, та же поза PL114 и камера D3×A02×F2; сравнение внутри триплета B1/B2/B3
- reference signature: steam hall: нижняя граница читаемости в плотном банке
- primary visual variable: minimum readable fragment share in the dense bank at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D3×A02×F2; pose geometry (chin on crossed forearms); steam carrier
- pose/camera: PL114 (chin stacked on crossed forearms) × D3×A02×F2
- carrier: steam bank + wrap over bra (R design)
- ожидание: разрывы опознаются как фигура; белое поле — замысел
- провал: туман без субъекта; фигура потеряна; слепая зона победила
- критерий читаемости: 20/80 опознаётся без брифа: пар доминирует, лицо на грани
- что смотреть автору: сравнить B1/B2/B3: где граница читаемости — на B3 или раньше
- критерий вердикта: вердикт автора: разрывов достаточно для опознания; белое поле — замысел, не потеря

### P31 · H-occ-C1-rev80 · REVEALED_DOMINANT (80/20)
- сценарная группа: C — frosted partition (фрост-перегородка)
- утверждение: C1: тот же холл и костюм при доминировании фигуры (80/20) — проверяется, читается ли фрост-вуаль как слепая зона, а не как случайное стекло
- переменная: occlusion_profile: REVEALED_DOMINANT (80/20) против C2 (50/50) и C3 (20/80)
- контроль: та же курьерша, тот же костюм, тот же холл с фрост-перегородкой, та же поза PL433 и камера D5×A10×F5; сравнение внутри триплета C1/C2/C3
- reference signature: foyer frost: вуаль заднего контура как слепая зона
- primary visual variable: share of the figure veiled by the frost at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D5×A10×F5; pose geometry (mid-step gift hug, glance back); frost carrier
- pose/camera: PL433 (mid-step gift hug, glance back) × D5×A10×F5
- carrier: frosted partition + off-shoulder knit (PG-13 design)
- ожидание: фигура читается; вуаль фроста опознаётся как намерение
- провал: фрост декоративен; фигура/подарок потеряны; слепая зона не работает
- критерий читаемости: 80/20 опознаётся без брифа: фигура видна, вуаль — след
- что смотреть автору: сравнить C1/C2/C3: не стал ли C1 генерическим офисным холлом
- критерий вердикта: вердикт автора: фрост — механика слепой зоны, не декоративное стекло; фигура держит кадр

### P32 · H-occ-C2-bal · BALANCED (50/50)
- сценарная группа: C — frosted partition (фрост-перегородка)
- утверждение: C2: тот же холл и костюм при сбалансированной доле (50/50) — проверяется, держит ли граница фроста фигуру как шов, не теряя её читаемость
- переменная: occlusion_profile: BALANCED (50/50) против C1 (80/20) и C3 (20/80)
- контроль: та же курьерша, тот же костюм, тот же холл с фрост-перегородкой, та же поза PL433 и камера D5×A10×F5; сравнение внутри триплета C1/C2/C3
- reference signature: foyer frost: половина фигуры в матовом поле как шов
- primary visual variable: readability of the front half at the frost seam at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D5×A10×F5; pose geometry (mid-step gift hug, glance back); frost carrier
- pose/camera: PL433 (mid-step gift hug, glance back) × D5×A10×F5
- carrier: frosted partition + off-shoulder knit (PG-13 design)
- ожидание: шов читается; передняя половина держит сцену
- провал: фигура потеряна в матовом поле; шов случайный
- критерий читаемости: 50/50 опознаётся без брифа: половина видна, половина в фросте
- что смотреть автору: сравнить C1/C2/C3: держит ли шов C2 сцену лучше вуали C1
- критерий вердикта: вердикт автора: шов намеренный; передняя половина несёт сцену и подарок

### P33 · H-occ-C3-con80 · CONCEALED_DOMINANT (20/80)
- сценарная группа: C — frosted partition (фрост-перегородка)
- утверждение: C3: тот же холл и костюм при доминировании носителя (20/80) — проверяется, достаточна ли одна читаемая деталь (рука с подарком), чтобы кадр остался портретом, а не абстракцией
- переменная: occlusion_profile: CONCEALED_DOMINANT (20/80) против C1 (80/20) и C2 (50/50)
- контроль: та же курьерша, тот же костюм, тот же холл с фрост-перегородкой, та же поза PL433 и камера D5×A10×F5; сравнение внутри триплета C1/C2/C3
- reference signature: foyer frost: одна читаемая деталь против полного укрытия
- primary visual variable: minimum readable detail share in the frosted field at constant pose/wardrobe/camera
- controlled variables: character identity; wardrobe; camera D5×A10×F5; pose geometry (mid-step gift hug, glance back); frost carrier
- pose/camera: PL433 (mid-step gift hug, glance back) × D5×A10×F5
- carrier: frosted partition + off-shoulder knit (PG-13 design)
- ожидание: деталь (рука+подарок) опознаётся; силуэт — фигура за фростом
- провал: абстракция без фигуры; деталь потеряна; слепая зона победила
- критерий читаемости: 20/80 опознаётся без брифа: фрост доминирует, деталь на грани
- что смотреть автору: сравнить C1/C2/C3: где граница читаемости — на C3 или раньше
- критерий вердикта: вердикт автора: читаемой детали достаточно; укрытие — замысел; силуэт опознаётся как она
