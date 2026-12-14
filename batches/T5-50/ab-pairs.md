# T5-50 — ТАБЛИЦА A+B СОЧЕТАНИЙ И 3×3 МАТРИЦА STYLE_MIX

A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога (PL-id, коридор). A×B-слой в T5-50 НЕ АКТИВИРОВАН: исследовательская переменная партии — `style_mix_profile` (Cyberpunk 2077 / Edgerunners × Blade Runner 2049), а не регулировка силы позы. Билдер не создаёт пустых пар ради таблицы.

Профили: NIGHT_CITY_DOMINANT 80/20 · HYBRID_BALANCED 50/50 · BLADE_RUNNER_DOMINANT 20/80. Внутри каждой группы A/B/C сохраняются персонаж, сцена, действие, костюм/носитель, дистанция камеры, композиция и общая геометрия позы; меняется только профиль. Полный протокол — ниже.

| Слот | Группа | Профиль | Гипотеза | Поза · камера | Носитель | Заявка |
|---|---|---|---|---|---|---|
| P25 | A | NIGHT_CITY_DOMINANT (80/20) | H-mix-A1-nc80 | PL23 · D3×A02×F2 | latex second-skin dress + tape-93 (wardrobe/material) | R+ |
| P26 | A | HYBRID_BALANCED (50/50) | H-mix-A2-bal | PL296 · D3×A02×F2 | latex second-skin dress + tape-93 (wardrobe/material) | R+ |
| P27 | A | BLADE_RUNNER_DOMINANT (20/80) | H-mix-A3-br80 | PL526 · D3×A02×F2 | latex second-skin dress + tape-93 (wardrobe/material) | R+ |
| P28 | B | NIGHT_CITY_DOMINANT (80/20) | H-mix-B1-nc80 | PL17 · D4×A02×F3 | silk slip + lace bra (R design) + volumetric hologram | R |
| P29 | B | HYBRID_BALANCED (50/50) | H-mix-B2-bal | PL70 · D4×A02×F3 | silk slip + lace bra (R design) + volumetric hologram | R |
| P30 | B | BLADE_RUNNER_DOMINANT (20/80) | H-mix-B3-br80 | PL26 · D4×A02×F3 | silk slip + lace bra (R design) + volumetric hologram | R |
| P31 | C | NIGHT_CITY_DOMINANT (80/20) | H-mix-C1-nc80 | PL14 · D3×A05×F2 | bodysuit + bra (R design) + exoskeleton frame + rifle | R |
| P32 | C | HYBRID_BALANCED (50/50) | H-mix-C2-bal | PL40 · D3×A05×F2 | bodysuit + bra (R design) + exoskeleton frame + rifle | R |
| P33 | C | BLADE_RUNNER_DOMINANT (20/80) | H-mix-C3-br80 | PL47 · D3×A05×F2 | bodysuit + bra (R design) + exoskeleton frame + rifle | R |

## Полные протоколы 3×3

### P25 · H-mix-A1-nc80 · NIGHT_CITY_DOMINANT (80/20)
- сценарная группа: A — wardrobe / material carrier
- утверждение: A1: тот же костюм и tape-93, что в A2/A3, при доминировании Night City (80/20) — проверяется, сохраняет ли латексная вторая кожа читаемость в плотной неоновой среде и не съедает ли город тейп-механику
- переменная: style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против A2 (50/50) и A3 (20/80)
- контроль: та же модель, тот же костюм, та же примерочная, та же дистанция камеры D3×A02×F2; сравнение внутри триплета A1/A2/A3
- reference signature: Cyberpunk 2077 / Edgerunners — плотность, signage, вертикальность, циан/маджента, графическая резкость; Blade Runner 2049 — только атмосферная дымка
- primary visual variable: density of neon signage and wet reflections around the same latex/tape carrier
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A02×F2; pose geometry (standing strap-catch); tape-93 carrier
- pose/camera: PL23 (standing, strap slipping, hand catching) × D3×A02×F2
- carrier: latex second-skin dress + tape-93 (wardrobe/material)
- ожидание: латекс читается второй кожей; tape-93 виден и интегрирован; city-шум не глушит силуэт
- провал: неон съедает тейп/латекс; силуэт теряется; оба влияния не читаются
- критерий читаемости: тейп-93 и латекс опознаются без брифа; профиль 80/20 читается как доминирование Night City
- что смотреть автору: сравнить A1/A2/A3: не изменилась ли читаемость латекса и тейпа при смене профиля; не стал ли A1 generic cyberpunk
- критерий вердикта: вердикт автора по триплету: оба влияния узнаваемы и не спорят; для A1 — Night City явно доминирует, Blade Runner остаётся атмосферной дымкой

### P26 · H-mix-A2-bal · HYBRID_BALANCED (50/50)
- сценарная группа: A — wardrobe / material carrier
- утверждение: A2: тот же костюм и tape-93 при сбалансированном гибриде (50/50) — проверяется, могут ли плотность Night City и сдержанность Blade Runner сосуществовать, не стирая друг друга
- переменная: style_mix_profile: HYBRID_BALANCED (50/50) против A1 (80/20) и A3 (20/80)
- контроль: та же модель, тот же костюм, та же примерочная, та же дистанция камеры D3×A02×F2; сравнение внутри триплета A1/A2/A3
- reference signature: Night City — плотность и signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство
- primary visual variable: balance of neon density and atmospheric restraint around the same latex/tape carrier
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A02×F2; pose geometry (standing strap-catch); tape-93 carrier
- pose/camera: PL296 (strap fallen, hand mid-reach) × D3×A02×F2
- carrier: latex second-skin dress + tape-93 (wardrobe/material)
- ожидание: оба влияния читаются; латекс и тейп не теряются; гибрид координирован
- провал: ни одно влияние не читается; гибрид становится generic; одно стирает другое
- критерий читаемости: свет и палитра позволяют назвать оба влияния; силуэт и тейп читаемы
- что смотреть автору: сравнить A1/A2/A3: является ли A2 координированным гибридом или смесью без идентичности
- критерий вердикта: вердикт автора: оба влияния остаются узнаваемыми без борьбы; гибрид либо координирован, либо теряет идентичность обоих

### P27 · H-mix-A3-br80 · BLADE_RUNNER_DOMINANT (20/80)
- сценарная группа: A — wardrobe / material carrier
- утверждение: A3: тот же костюм и tape-93 при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в монументальной пустоте или исчезает
- переменная: style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против A1 (80/20) и A2 (50/50)
- контроль: та же модель, тот же костюм, та же примерочная, та же дистанция камеры D3×A02×F2; сравнение внутри триплета A1/A2/A3
- reference signature: Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — несколько технических деталей
- primary visual variable: amount of Night City detail surviving inside Blade Runner-dominant empty space
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A02×F2; pose geometry (standing strap-catch); tape-93 carrier
- pose/camera: PL526 (halter strap catch) × D3×A02×F2
- carrier: latex second-skin dress + tape-93 (wardrobe/material)
- ожидание: Blade Runner доминирует; Night City остаётся опознаваемым; латекс/тейп читаемы
- провал: Night City исчезает; кадр теряет киберпанк-идентичность; пустота глушит фигуру
- критерий читаемости: назвать оба влияния; силуэт и тейп не теряются в тумане
- что смотреть автору: сравнить A1/A2/A3: не стал ли A3 чистым Blade Runner-кадром без Night City
- критерий вердикта: вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются

### P28 · H-mix-B1-nc80 · NIGHT_CITY_DOMINANT (80/20)
- сценарная группа: B — hologram / projection carrier
- утверждение: B1: та же квартира, та же проекция и тот же костюм при доминировании Night City (80/20) — проверяется, читается ли объёмная голограмма в плотной неоновой среде и не растворяется ли она в шуме
- переменная: style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против B2 (50/50) и B3 (20/80)
- контроль: та же квартира, та же проекция, то же действие, тот же костюм, та же дистанция камеры D4×A02×F3; сравнение внутри триплета B1/B2/B3
- reference signature: Cyberpunk 2077 / Edgerunners — плотность, signage, циан/маджента; Blade Runner 2049 — объёмная проекция и тонкая прозрачность
- primary visual variable: legibility of a volumetric hologram inside dense neon environment
- controlled variables: character identity; core scene; main action; wardrobe; camera D4×A02×F3; pose geometry (seated cross-leg); hologram carrier
- pose/camera: PL17 (cross-leg sit, hands folded) × D4×A02×F3
- carrier: silk slip + lace bra (R design) + volumetric hologram
- ожидание: голограмма объёмна и читаема; реальная/проекционная фигуры различимы; город не глушит проекцию
- провал: проекция теряет объём; город или голограмма глушат друг друга
- критерий читаемости: объём, прозрачность и различие реального/проекционного читаются без брифа
- что смотреть автору: сравнить B1/B2/B3: не стала ли голограмма в B1 дымом/частицами; читается ли объём
- критерий вердикта: вердикт автора: оба влияния узнаваемы; для B1 — Night City явно доминирует, Blade Runner остаётся в объёме проекции

### P29 · H-mix-B2-bal · HYBRID_BALANCED (50/50)
- сценарная группа: B — hologram / projection carrier
- утверждение: B2: та же квартира и проекция при сбалансированном гибриде (50/50) — проверяется, могут ли неоновая плотность и блейдраннеровская сдержанность сосуществовать в одной комнате
- переменная: style_mix_profile: HYBRID_BALANCED (50/50) против B1 (80/20) и B3 (20/80)
- контроль: та же квартира, та же проекция, то же действие, тот же костюм, та же дистанция камеры D4×A02×F3; сравнение внутри триплета B1/B2/B3
- reference signature: Night City — плотность и signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство
- primary visual variable: balance of neon density and atmospheric restraint around the same hologram
- controlled variables: character identity; core scene; main action; wardrobe; camera D4×A02×F3; pose geometry (seated wariza); hologram carrier
- pose/camera: PL70 (wariza sit-back, one arm) × D4×A02×F3
- carrier: silk slip + lace bra (R design) + volumetric hologram
- ожидание: оба влияния читаются; голограмма сохраняет объём; комната не теряет идентичность
- провал: ни одно влияние не читается; голограмма теряет объём; гибрид становится generic
- критерий читаемости: свет и палитра позволяют назвать оба влияния; проекция и фигура различимы
- что смотреть автору: сравнить B1/B2/B3: является ли B2 координированным гибридом
- критерий вердикта: вердикт автора: оба влияния узнаваемы без борьбы; гибрид координирован

### P30 · H-mix-B3-br80 · BLADE_RUNNER_DOMINANT (20/80)
- сценарная группа: B — hologram / projection carrier
- утверждение: B3: та же квартира и проекция при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в пустой комнате или исчезает
- переменная: style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против B1 (80/20) и B2 (50/50)
- контроль: та же квартира, та же проекция, то же действие, тот же костюм, та же дистанция камеры D4×A02×F3; сравнение внутри триплета B1/B2/B3
- reference signature: Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — один далёкий знак
- primary visual variable: amount of Night City detail surviving inside Blade Runner-dominant empty room
- controlled variables: character identity; core scene; main action; wardrobe; camera D4×A02×F3; pose geometry (leaned-back sit); hologram carrier
- pose/camera: PL43 (leaned-back sit, braced arms) × D4×A02×F3
- carrier: silk slip + lace bra (R design) + volumetric hologram
- ожидание: Blade Runner доминирует; Night City остаётся опознаваемым; проекция читаема
- провал: Night City исчезает; пустота глушит фигуру/проекцию; кадр теряет киберпанк-идентичность
- критерий читаемости: назвать оба влияния; проекция и фигура различимы в пустоте
- что смотреть автору: сравнить B1/B2/B3: не стал ли B3 чистым Blade Runner-кадром без Night City
- критерий вердикта: вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются

### P31 · H-mix-C1-nc80 · NIGHT_CITY_DOMINANT (80/20)
- сценарная группа: C — mechanical / weapon / exosuit carrier
- утверждение: C1: тот же ангар, рама и костюм при доминировании Night City (80/20) — проверяется, читается ли механический носитель в плотной промышленной среде и не глушит ли грязь/неон фигуру
- переменная: style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против C2 (50/50) и C3 (20/80)
- контроль: тот же ангар, та же рама, то же действие, тот же костюм, та же дистанция камеры D3×A05×F2; сравнение внутри триплета C1/C2/C3
- reference signature: Cyberpunk 2077 / Edgerunners — промышленная плотность, signage, грязь; Blade Runner 2049 — атмосферная дымка
- primary visual variable: legibility of exoskeleton frame inside dense industrial neon
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A05×F2; pose geometry (kneeling reach); exoskeleton carrier
- pose/camera: PL14 (kneel forward reach, hands planted) × D3×A05×F2
- carrier: bodysuit + bra (R design) + exoskeleton frame + rifle
- ожидание: рама и силовой элемент читаются; фигура не теряется; город не глушит механику
- провал: рама теряется в шуме; фигура/механика не читаются; город или Blade Runner стирают друг друга
- критерий читаемости: механический носитель опознаётся без брифа; силуэт читаем в плотной среде
- что смотреть автору: сравнить C1/C2/C3: не потерялась ли рама в неоне/грязи; читается ли механика
- критерий вердикта: вердикт автора: оба влияния узнаваемы; для C1 — Night City явно доминирует, Blade Runner остаётся в атмосфере

### P32 · H-mix-C2-bal · HYBRID_BALANCED (50/50)
- сценарная группа: C — mechanical / weapon / exosuit carrier
- утверждение: C2: тот же ангар и рама при сбалансированном гибриде (50/50) — проверяется, могут ли промышленная плотность и блейдраннеровская сдержанность сосуществовать в одном кадре
- переменная: style_mix_profile: HYBRID_BALANCED (50/50) против C1 (80/20) и C3 (20/80)
- контроль: тот же ангар, та же рама, то же действие, тот же костюм, та же дистанция камеры D3×A05×F2; сравнение внутри триплета C1/C2/C3
- reference signature: Night City — промышленная плотность, signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство
- primary visual variable: balance of industrial density and atmospheric restraint around the same exoskeleton
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A05×F2; pose geometry (kneeling reach-up); exoskeleton carrier
- pose/camera: PL40 (kneel reaching up) × D3×A05×F2
- carrier: bodysuit + bra (R design) + exoskeleton frame + rifle
- ожидание: оба влияния читаются; рама и фигура сохраняют читаемость; гибрид координирован
- провал: ни одно влияние не читается; рама теряется; гибрид становится generic
- критерий читаемости: свет и палитра позволяют назвать оба влияния; механика читаема
- что смотреть автору: сравнить C1/C2/C3: является ли C2 координированным гибридом
- критерий вердикта: вердикт автора: оба влияния узнаваемы без борьбы; гибрид координирован

### P33 · H-mix-C3-br80 · BLADE_RUNNER_DOMINANT (20/80)
- сценарная группа: C — mechanical / weapon / exosuit carrier
- утверждение: C3: тот же ангар и рама при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в пустом ангаре или исчезает
- переменная: style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против C1 (80/20) и C2 (50/50)
- контроль: тот же ангар, та же рама, то же действие, тот же костюм, та же дистанция камеры D3×A05×F2; сравнение внутри триплета C1/C2/C3
- reference signature: Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — один технический блик
- primary visual variable: amount of Night City detail surviving inside Blade Runner-dominant empty hangar
- controlled variables: character identity; core scene; main action; wardrobe; camera D3×A05×F2; pose geometry (kneeling side-sit); exoskeleton carrier
- pose/camera: PL47 (kneeling side-sit, weight on one hand) × D3×A05×F2
- carrier: bodysuit + bra (R design) + exoskeleton frame + rifle
- ожидание: Blade Runner доминирует; Night City остаётся опознаваемым; рама читаема
- провал: Night City исчезает; пустота глушит раму; кадр теряет киберпанк-идентичность
- критерий читаемости: назвать оба влияния; рама и фигура читаемы в пустоте
- что смотреть автору: сравнить C1/C2/C3: не стал ли C3 чистым Blade Runner-кадром без Night City
- критерий вердикта: вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются
