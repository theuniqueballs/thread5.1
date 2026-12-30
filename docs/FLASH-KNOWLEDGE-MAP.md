# FLASH-KNOWLEDGE-MAP — карта знаний и зависимостей THREAD5.1 FLASH

Основной навигационный документ системы (бриф REFINE §2). Для каждого класса
данных: канонический источник, фактическое количество, кто его читает сейчас,
как оно доходит до промпта и что ещё не подключено. Числа посчитаны скриптом по
фактическим JSON на HEAD (не скопированы из отчётов). Пересчёт:
`python3 /home/z/my-project/flash51/tools/…` см. §10.

**Цепочка, которую обслуживает карта:**

```
тема → жанр/цель слота → персонаж/канон → идея/действие → поза+камера →
геометрия/контакт → одежда/материал/механика → палитра+свет → POS → NEG →
self-review → (авторский рендер) → вердикт автора → обновление знания
```

---

## 1. Персонажи и канон (полка 2.1)

| Класс | Канонический источник | Записей (подсчёт) | Достоверность | Читают сейчас | Путь в промпт | Связано с | Отсутствует/не подключено |
|---|---|---|---|---|---|---|---|
| OC-канон (авторитет карточек) | `specs/oc-canon.json` | **32 OC** (ключи `ocs`; 30 активных + Ama/Ila резерв; `inactive_reserve.Rae` — только био) | авторский канон V1, сверен с V2 | Memory-таб (`OC-CANON` → дамп), store.readDoc; префлайт (имена OC в батчах) | POS-скелет OC-слота: `<волосы>, <глаза>, <кожа>, <тело>, <метки>` VERBATIM; NEG ← anti_shield | characters.json, appearance-locks | имена OC **не пишутся** в POS (изъяты Грегом 28899c1); `adult woman` запрещён в новых OC POS |
| Полные карточки V2 | `data/characters.json` | **113** (`characters`) | канон V2 | раса планирования Species: `tools/species.py` читает `appearance.kin_race` (62 непустые строки, 60 решаются в R-код, 2 human-нотации — dove и cand-t5-34-p27) + `lookup.py oc <имя>` | расширенный источник внешности при ручной сверке; kin_race — источник истины расы OC слота | species.json | полная карточка — по-прежнему только чтение человеком (справочная); раса подключена, остальная внешность — нет |
| Карты кастинга | `data/cast/character-cards.json` | **113** (`characters`) | производная V2 | — | дублирует characters.json в упаковке карт | characters.json | справочный |
| Локи внешности | `data/appearance-locks.json` | **20** персонажей (`characters`; см. OC-AUDIT-32) | производная (локи из канонов) | — | identity_units — готовые POS-юниты для OC-слота | oc-canon | 12 OC без локов — канон остаётся источником; заполнять без автора не нужно |
| Расы/кины | `data/species.json` | **74** (`races`): 67 active + 2 gold + 4 banned + 1 карантин; plannable 69 | канон рас V1-snapshot (байт-в-байт v2.7.0; R53–R61 — v2.5.0 T5-18, R62–R70 — v2.6.0; source_note дополнен метаданными 2026-12-27) | **`tools/species.py`** (resolve kin_race → id, plan_race canon-first, пакет слота ≤4 анатомических тегов, batch-сводка); **`tools/lookup.py species/oc/species-summary`**; Memory-таб «SPECIES» (verbatim); `/api/t5/specs?name=species[&id=R…]`; preflight (инварианты + видовые токены батчей) | раса — параметр концепции MAIN/EXP слота (мета-токен «R17 Jellyfish-kin»): анатомия → identity/body-зона POS, clarifier → identity, NEG-гарды границы «human face» из clarifier (§3.5 FLASH-PRIMER) | characters.json (kin_race), cast-policy.json (расы — часть визуального фонда MAIN) | — (больше не «справочник без подключения»; R-коды канона проверяет `oc_audit.py`, токены батчей — preflight) |
| Политика кастинга | `data/cast-policy.json` | 1 документ (`main/oc_canon/exp` правила) | авторская V2 | — | грамматика заполнения OC/MAIN/EXP-слотов | FLASH-PRIMER §1 | справочный |
| Аудит канона | `docs/OC-AUDIT-32.md` | 32/32 строк | машинный отчёт 2026-12-25 | — (документ) | доказательство целостности канона | tests/flash | — |

**Вердикт полки:** канон целостный (0 конфликтов полей у 30 активных, Doe ≠ Dove,
anti_shield у всех, `adult woman` 0/32). Мастер-источник — oc-canon.json;
characters.json/cast-cards — V2-полные карточки (справочные проекции с большим
охватом: 113 персонажей, включая гостей/историю); appearance-locks — производная
20/32. Конфликтов между источниками нет (сверка hair/eyes/skin — 0 расхождений).

## 2. Рейтинги и доказательная база (полка 2.2)

| Класс | Источник | Записей | Достоверность | Читают сейчас | Путь в промпт | Связано с | Не подключено |
|---|---|---|---|---|---|---|---|
| Render observations | `data/calibration.json` | **198** = 33×6 (T5-47/48/49/50/52/55) + **300** сценариев | авторские вердикты (доказательная база) | — (человек; оракул словари ИНАЙН... см. ниже) | доказательная база RATING-KNOWLEDGE §7 (матрица дрейфа тиров) | RATING-KNOWLEDGE | справочный; не перечитывается рантаймом |
| Большой рейтинг-аудит | `docs/RATING-KNOWLEDGE.md` | 427 строк: лестница, 4 слоя, 3 закона, 10 семейств R+, анти-паттерны, конструктор | переработка V1+V2+Flash | Memory-таб (`RATING-KNOWLEDGE`) | главный справочник проектирования R/R+ слота | RATING-RUBRIC, Calibration Lab | — |
| Рубрика self-review | `docs/RATING-RUBRIC.md` | положительные критерии R/R+, VOLT/NICHE/EXQUISITE, форма self-review, авторское наблюдение 2026-12-25 | авторская позиция + бриф | Memory-таб (`RATING-RUBRIC`) | чек перед отдачей промпта автору | RATING-KNOWLEDGE §8 | — |
| R+ Lab каталог | `rplus-calibration/techniques.json` | **229** (200 v2-core + 29 v1-restored, поле `origin`) | кандидаты + 34 с авторскими вердиктами | R+ ЛАБ UI (GET/POST, сессия, export) | выбор техники семейства для слота; вердикты автора — в сессию | canon.json, relationships | — |
| Пары техник | `rplus-calibration/relationships.json` | **292** (`pairs`) | исследовательские | R+ ЛАБ UI | избегать conflicting/high-risk при стекинге | techniques | — |
| Источники | `rplus-calibration/sources.json` | **24** | библиография | R+ ЛАБ UI | провенанс техник | — | — |
| Канон Коула | `rplus-calibration/canon.json` | **34** техники A1–A34 + **6** условных + **9** no_list | операционный словарь механик | R+ ЛАБ UI (канон) | детект/сборка заявки; POS-фразы канона | techniques, RATING-KNOWLEDGE §5.1 | — |
| Комбо/рецепты | `rplus-calibration/combos.json` | **50** (C01–C50) | advisory | — (UI не читает combos) | рецепты сочетаний при планировании | relationships | справочный (дока: «не путать число рецептов с числом пар») |
| Evidence index | `rplus-calibration/evidence-index.json` | 105 mechanics + 48 unresolved + 2 exp | производная навигация | R+ ЛАБ UI | механика → исходы → вердикты | calibration.json | — |
| Авторские дельты | `author-delta-2026-12-13/17/25.json` | 3 файла | авторские решения/наблюдения | — (история) | журнал калибровки | CALIBRATION-LAB | — |
| Тег-карты V1 | `specs/rating-techniques.json` | 166 карт | исторический снимок V1 | Memory-таб (`RATING-TECHNIQUES`, вербатим) | исторический контекст «куда тег обычно попадает» | RATING-KNOWLEDGE §2 | READ ONLY история |
| Рецептура V1 | `specs/rating-recipes.json` | тиры/флооры/спре | исторический снимок V1 | оракул-движок **инлайн** (словари сгенерированы из него, паритет тестами) | словари rateTextLite/ratingScore | oracle-engine.ts | — |
| Сигналы | `data/signals.json` | банды SFW 0–5/PG-13 6–34/R 35–80/R+ 81–119/X 120 + LAW-профили | канон V2 (LAW-2/2.1/2.2) | — (человек; движок имеет инлайн-копии) | границы тиров для advisory | RATING-CALIBRATION | справочный |
| NEG-база | `data/negative-base.json` + `docs/NEG-BASE.md` | base_units/filters | V1-дистилляция | Memory-NEG-BASE (дока) | NEG-скелет по тиру + грды механик + anti-wash | RATING-KNOWLEDGE §4.4 | JSON — справочный, рабочая форма — дока |

**Три понятия, которые не смешиваются** (RATING-CALIBRATION §1): заявленный
рейтинг слота / текстовый advisory / фактический вердикт автора по рендеру.
Машина выдаёт advisory и никогда — вердикт (LAWS §4).

**Известный межэпохальный конфликт (закрыт 2026-12-31, v1.15.0):** «visible
pantyline — HARD R+» (RATING-KNOWLEDGE §5.8, эпоха v1.2.0) ↔ V2
RATING-CALIBRATION §4 «pantyline исключён полностью». Активный канон — V2:
pantyline не механизм, строка в аудите — история. Не переносить в новые
партии. Машина приведена к канону: pantyline снят с `signals_hard`
(прецеденты F02-05, F06-03/25 → SAFE) и оставлен в `signals_r_ceiling`
(R-потолок); handbra переведён в CONDITIONAL (закон №3), привязанные
носители — в signals_hard (specs/rating-recipes.json v1.15.0, ремонт
Issue #3 D.1). Точность носителей (FOLLOW-UP 2, v1.16.0): голые материалы
tape/bandage/latex переведены в `signals_hard_contextual` — носителем только
с конструкцией прикрытия (RUBRIC §2: материал сам по себе не доказывает R+);
X Cut смягчается конструкцией, не присутствием слов tape/latex/cloth.

## 3. Камеры, кадрирование, позы, геометрия (полка 2.3)

| Класс | Источник | Записей | Читают сейчас | Путь в промпт | Не подключено |
|---|---|---|---|---|---|
| Y-карты камеры | `specs/camera.json` | **617** y_cards.cards (сетка D1–D8 × A01–A16 × F1–F8) | Оракул (draw/heat — жребий), Y-чип `/api/t5/ystamp`, Memory-`POSES`… `CARRIERS`… (реестры) и **новый `/api/t5/specs?name=camera&id=Y14`** | Y-карта = камера+поза+механика одной строкой (`pattern` — drawable) | — |
| Позыв каталог | `specs/poses.json` | **586** PL-карт (категория/risk/family/use/corridor/preferred_cams/rating_trust/pick) | `tools/lookup.py pose/search/compatible`; Memory-`POSES`; `/api/t5/specs?name=poses` | `sd` позы — готовый POS-фрагмент; коридор A/B — совместимость с заявкой; preferred_cams → камера | rating_trust UNKNOWN 312/586 — честное «не проверено рендером» |
| Кадрирование | `data/visual-foundation/crop-framing.json` | 8 CROP-записей | — (справочный) | правила кропа-по-суставу при проектировании кадра | справочный |
| Измерения/маршруты | `data/visual-foundation/{dimensions,routes,hypotheses}.json` | 8 + 8 RT + H0–H9 | — (справочный) | reference-слой 2A (см. §6) | справочный |
| Контакт-механики | `data/visual-foundation/contact-mechanics.json` | 8 CNT | — | физика контакта тела со средой (семейство 6) | справочный |

**Расхождение 521/617 закрыто:** в фактическом `flash/5.1/specs/camera.json`
— **617 карт**, байт-идентичных набору `v2-beta` `thread5/specs/camera.json`
(версия 1.32.5; ID-множества совпадают, flash-only/v2-only = 0/0). Цифра «521
Y» в FLASH-MANIFEST/FLASH-BASELINE — ошибка записи Stage A (в v2-аудите поз:
617). Перенос был полным; исправлено в манифесте/базлайне этим рефайном.
Аналогично «339 носителей 13 классов» → фактически **462 в 14 классах**
(W/A/B/C/S/E/L/U/F/D/M/I/G/H).

**Совместная проекция поза×камера:** слот получает позу (`lookup.py pose PLxxx`)
+ камеру из `preferred_cams`/Y-карты; Calibration Lab §8 (16 пар) —
готовая таблица «поза → какой ракурс делает механику видимой». Камера не
подбирается отдельно от заявки (§4.2 RATING-KNOWLEDGE).

## 4. Палитры, цвет, свет (полка 2.4)

| Класс | Источник | Записей | Читают сейчас | Путь в промпт | Не подключено |
|---|---|---|---|---|---|
| Палитры | `specs/palettes.json` | **335** (id/name/dominant/secondary/accent/shadow/forbidden/light_type/**sd_fragment**/mood) | **`tools/lookup.py palette …/search/random`**; Memory-`PALETTES`; `/api/t5/specs?name=palettes&id=P01…` | `sd_fragment` — готовый свет/контраст-фрагмент POS; `forbidden` → NEG anti-wash; light_type → выбор света под материал | — |
| Свет V1 | lights.json LT-коды | 16 LT | — (через реестры-референсы 2A) | свет по поведению (не прибор): rim для прикрытий, на-зону для фокуса | справочный |
| Материал×свет | `data/visual-foundation/material-light.json` | 11 ML-вариантов | — | поведенческие варианты (латекс=глянец, wet=cling…) | справочный |
| Кожа/выражение/складки | visual-foundation `skin/expression/folds` | 5 SKIN / 10 EXPR / 7 FOLD | — | детализация поверхности/мимики/складок | справочный |

Палитра исключает повторение однотипных кадров выбором по `mood`/id и
`random` (lookup.py) + требованием Five Locks (CREATIVE-PLAYBOOK §4).
Палитра ≠ свет ≠ материал: в POS палитра идёт светом/контрастом (`sd_fragment`),
материал — отдельно (§5), свет на зоне заявки — по рендер-закону LIGHT SETS TONE.

## 5. Материалы, одежда, носители, контакт (полка 2.5)

| Класс | Источник | Записей | Читают сейчас | Путь в промпт | Не подключено |
|---|---|---|---|---|---|
| Носители | `specs/carriers.json` | **462** в **14** классах (`classes`) + mech_groups 5 + core4_law | **`tools/lookup.py carrier CR-xxx / search`**; Memory-`CARRIERS`; `/api/t5/specs?name=carriers&id=…` | `carrier`-фраза — готовый POS-юнит заявки (the taut weave of her shirt…) | core4/анти-монополия — advisory для разнообразия |
| R+-шаблоны | `data/rplus-pos-templates.json` | formula/families/genre caps | — | конструкция R+-слота по семейству | справочный |
| Мёртвые ткани | RATING-KNOWLEDGE §4.4 | список | — | NEG выбора вещи: джинса/кожа/бархат на зоне заявки — менять вещь | — |
| Second Skin | canon A13/A22 + RPLUS-021 | канон | — | молния до пупка / сползание с плеч / тугое натяжение (наблюдения U-04/05) | — |

Категории не смешиваются (бриф §2.5): теговый словарь (Calibration Lab) ≠
физическая механика (visual-foundation) ≠ техника (R+ Lab) ≠ носитель
(carriers) ≠ сочетание (combos/relationships) ≠ подтверждённый результат
(калибровка/вердикты).

## 6. Тема, жанр, концепт, композиция (полка 2.6)

| Класс | Источник | Читают сейчас | Путь в промпт |
|---|---|---|---|
| Жанровая грамматика | `docs/CREATIVE-PLAYBOOK.md` + `docs/NICHE.md` (V1, 668 строк) | Memory-таб | VOLT/NICHE/EXQUISITE различия; тема-эхо; разнообразие семейств |
| Архетипы/двери NICHE | `specs/niche-archetypes.json` (**50**) / `niche-doors.json` (**15**) | Memory… `/api/t5/specs?name=niche-archetypes` | генерация NICHE-концепта (парадокс/перенос) |
| Композиция V1 | `docs/COMPOSITION-MANUAL.md` (2342 строки) + ARS-NOVEAU | Memory-таб | композиционные законы кадра |
| Сочность V1 | `docs/JUICE-MANUAL.md` (1397) | Memory-таб | эччи-подача |
| Визуальный фундамент 2A | `data/visual-foundation/` 13 файлов (mechanics 58 + словари + маршруты) | — (справочный) | reference-слой: механики VM-001…058 связывают технику ↔ измерение; НЕ параллельный каталог |
| Гипотезы | `data/visual-foundation/hypotheses.json` H0–H9 | — | направления EXP-слотов |

## 7. NEG и формат промпта (полка 2.7)

NEG — `docs/NEG-BASE.md` (рабочая форма): вечные флооры, скелет по тиру,
грды механик (POS-механика → NEG-добавка), anti_shield OC, anti-wash.
`data/negative-base.json` — исходник V1 (справочный). Формат батча:
FLASH-PRIMER §1 (33 слота, THESIS/POS/NEG), парсер `src/lib/t5/parse.ts`
(единственный источник правды формата; POS/NEG одно-строчные после нормализации).

**FaceLock (ADDENDUM 2026-12-27; v1.2.0 NOAH §II 2026-12-29)** — управляемый
слой анимешного лица: `data/facelock.json` (режим по умолчанию `lite` — одна
простая строка T5-38/39; полный реестр 1.1.0 жив: Core + 5 современных
профилей + 25 акцентов, кап 2; статусы lineage/hypothesis/proven; археология
старого FaceLock — T4-реисепты, FACE-ран T5-38/39, гейт-фантом v1.34.0,
причина потери слоя в FLASH-эре).
Читают: `tools/facelock.py` (пакет слота, доставка POS/NEG, несовместимые
пары, ретро/годовые сканы), `tools/lookup.py facelock/facelock-summary`,
Memory-таб «FACELOCK» (verbatim) + «FACELOCK-CONTROL» (протокол серии),
`/api/t5/specs?name=facelock`, preflight (FACE-токены батчей). Путь в промпт:
FACE-токен слота → юниты в identity-зону POS (§2 п.4), NEG-парa `3d face,
realistic facial structure` после флооров; видовые признаки не трогаются
(Species-граница), канон OC приоритетен, decade/retro и year-теги в базу
не входят (ADDENDUM 2). Связано: species.json (граница «human face»),
NEG-BASE §1, FACELOCK-CONTROL.md (доказательная серия).

## 8. Интерфейс и точки доступа (полка 2.8)

| Точка | Что читает/пишет | Проверено |
|---|---|---|
| Таб «Батчи» + карточки | `batches/*.md` ← parse.ts/store; POS/NEG копирование — клиентские кнопки | Stage 4 smoke |
| Таб «Special» | `special/SO-*.md` (26) | Stage 4 smoke |
| Таб «Инбокс» | `inbox/` (uploads/meta; triage/analyze — VLM) | Stage 4 smoke |
| Таб «Memory» | `docs/<name>.md` (в белом списке — весь Knowledge Pack + REFINE-доки) + SPEC_DOCS дампы (oc-canon, palettes, poses, carriers, rating-techniques, **species** ← data/, **facelock** ← data/) | Stage 4 smoke |
| Таб «Оракул» | инлайн-движок (rateTextLite/ratingScore — словари из rating-recipes, инлайн) + camera.json (draw/heat) + delivery-index | Stage 4 smoke |
| Таб «FORGE» | `bot-forge/bots/*` + `specs/forge-bridge.json` | Stage 4 smoke |
| Таб «Квиз»/«СОК» | `quiz/author-quiz.json` (+answers), `sok/SOK-NN.md` | Stage 4 smoke |
| Таб «R+ ЛАБ» | rplus-calibration 5 JSON + сессия `rplus-calibration-session.json` (POST, атомарная запись) | Stage 4 smoke |
| API `/api/t5/specs` | REFINE: **12 реестров** (Species RESTORATION 2026-12-27 — species ← data/species.json; FaceLock ADDENDUM 2026-12-27 — facelock ← data/facelock.json), `?id=` фильтр | Stage 4 smoke |
| Вердикты | `verdicts/` (POST прилавком; старт пуст — инжест по появлению) | Stage 4 smoke |

## 9. Calibration Lab v0.2 → FLASH destinations (полное покрытие)

Источник: `rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md`
(байт-в-байт, origin v2-beta@60cbfa33, sha256 c0fb8632…494bc). Crosswalk:
`rplus-calibration/calibration-lab-crosswalk.json` — **310 записей**, каждая
классифицирована (kind/status/evidence) и направлена:

| Группа | Записей | Куда |
|---|---|---|
| U-01…08 (авторские наблюдения) | 8 | RATING-KNOWLEDGE/LAWS/RUBRIC (подтверждения); §5.5/§5.10/§10 |
| D-01…27 (данбоору-кандидаты) | 27 | 17 перекрёстных связей (A8/A10/A12/A13/A19/A24/A25/A26, RPLUS-021/137, carriers-W, poses-BENT, contact-mechanics); остальные — пул Lab |
| P-01…10 (языковые эксперименты) | 10 | canon/visual-foundation/RATING-KNOWLEDGE; P-07 — принцип разделения эффектов |
| Таксономия v0.2 §1–§7 (теги) | 242 (32/30/35/34/40/35/36) | пул Lab + skin/material-light/carriers/poses/camera/crop-framing по семействам |
| §8 пары поза×камера | 16 | camera.json `pairing` + CREATIVE-PLAYBOOK §4 + §4.2 |
| §9 разделение механизмов | 7 | рамка ↔ 10 семейств RATING-KNOWLEDGE §5 |

Сверка с большим аудитом (подтверждения / новое / противоречие pantyline /
условности / «выбор, не рейтинговый механизм») — docs/CALIBRATION-LAB.md §2.
Правило: наличие Danbooru-тега не доказывает ни понимания моделью, ни рейтинга.

## 10. Честность карты: что НЕ подключено к коду

Справочные (документационные) данные — кодом не читаются, читаются человеком
через Memory-таб/docs/CLI; это осознанное решение FLASH (лёгкость), не дефект:
`data/characters.json` (частично: kin_race читает Species-планирование —
`tools/species.py`; полная карточка остаётся справочной), `data/cast/*`,
`data/appearance-locks.json`,
`data/cast-policy.json`, `data/calibration.json`,
`data/signals.json`, `data/negative-base.json`, `data/rplus-pos-templates.json`,
`data/technique-inventory.json`, весь `data/visual-foundation/`,
`rplus-calibration/{combos,oracle-seeds,fet-directions}.json`,
`author-delta-*`, `specs/{hair-eye-library,raw-plus,golden-corpus}`,
`special/verdicts/*` (историческая полка вердиктов — прилавок пишет в
`verdicts/`). Каждая строка выше имеет своё место в знании (колонка «путь в
промпт»), но не в рантайме. Дублей-каталогов с одинаковым назначением нет:
мастер-источник у класса один.

## 11. Рабочий путь промпта (минимальная реализация, бриф §4)

1. Тема/жанр: CREATIVE-PLAYBOOK; NICHE-проверка «убери эротику — концепт жив?».
2. OC: oc-canon.json карточка (VERBATIM) + anti_shield в NEG; взрослые только.
3. Вид слота (опционально): `lookup.py species list` → карточка `species R17` →
   мета-токен слота; анатомия ≤4 тегов в identity/body, clarifier → identity,
   NEG-гарды при границе «human face»; канон OC первичен (FLASH-PRIMER §3.5).
3.1. Face-слой (опционально): `lookup.py facelock list` → карточка профиля/
   акцента → FACE-токен слота; юниты в identity-зону POS, NEG-пара после
   флооров; видовые признаки не трогаются, канон OC приоритетен, ретро/годовые
   теги не входят (FLASH-PRIMER §3.6, ADDENDUM 2).
4. Поза+камера: `python3 tools/lookup.py pose PLxxx` → preferred_cams /
   Y-карта; Lab §8 для пар. Камера = заявке.
5. Материал/носитель: `lookup.py carrier CR-xxx` — POS-юнит заявки; ≥2
   носителя в первых строках; подслой позитивно (`topless/nothing underneath`).
6. Палитра+свет: `lookup.py palette Pxxx` → `sd_fragment` в POS;
   `forbidden` → NEG.
7. POS по порядку FLASH-PRIMER §2; NEG из NEG-BASE + грды механик + канон.
8. Self-review: docs/RATING-RUBRIC.md §4 (7 вопросов) — до рендера.
9. Preflight: `python3 tools/preflight.py` (структура); UI — полка/копирование.
10. После рендера: вердикт автора — прилавок → `verdicts/`; статус техники —
   CALIBRATION-LAB журнал; advisory ≠ вердикт всегда.

## 12. Подсчёт и поддержание карты

- Пересчёт чисел: `python3 tools/lookup.py search palettes …` (поиск с
  количеством), `python3 tools/species.py` (фонд/статусы/kin_race-покрытие),
  `python3 tools/facelock.py` (Core/профили/акценты/инварианты),
  инвентарный скрипт вне репо; аудиты: `tools/oc_audit.py`
  (32/32), `tools/build_calibration_crosswalk.py` (310/310 с верификацией
  ссылок), `tools/preflight.py` (структура батчей + видовые/face-токены),
  `tools/rating_check.py` (advisory-проверка заявленного рейтинга до рендера,
  NOAH §IV: читает `specs/rating-recipes.json`, не присваивает тир).
- Снимки NOAH-аудита (2026-12-29, `flash/5.1`): `docs/FLASH-NOAH-AUDIT.md`
  (сводка внедрения и находок), `docs/FLASH-B05-POSTMORTEM.md` (почему MAIN
  однороден, замеры), `docs/FLASH-RATING-AUDIT.md` (карта рейтингового
  знания: механики, доказательность, устаревшее). Навигация — эта карта;
  новые документы-зеркала не создавались, вердикт автора первичен.
- Правило карты: каждая строка проверяется по фактическому файлу; при
  изменении данных обновлять строку и число той же правкой.
- Документы-зеркала не создаются: эта карта — единственная навигация;
  RATING-KNOWLEDGE — единственный рейтинг-каталог; CALIBRATION-LAB — единственный
  журнал калибровки.
