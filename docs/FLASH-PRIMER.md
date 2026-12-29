# FLASH-PRIMER — что такое THREAD5.1 FLASH и как собирать батчи

Облегчённая производственная система: тот же конвейер батчей, что в THREAD5.1,
без тяжёлой инфраструктуры. «Оригами»: чуть проще, та же работоспособность
при малом весе. Собрана из v2-beta (см. FLASH-MANIFEST.md); UI, знания и
лаборатория R+ сохранены, контракты/гейты/receipts — нет.

## 1. Батч-грамматика (21/3/9)

Один батч = 33 слота:

| Группа | Слоты | Назначение | Принцип заполнения |
|---|---|---|---|
| OC CANON | P01–P03 | 3 утверждённых персонажа, все R+ | автор выбирает 3 OC из 32 активных по вайбу темы; внешность канона VERBATIM; у каждой — своя R+-механика (разные семейства, не одна) |
| MAIN | P04–P24 | раскрытие темы батча | 21 слот: смесь рейтингов (не моно-рейтинг), жанровый разброс VOLT/NICHE/EXQUISITE, разнообразие носителей R+ |
| EXP | P25–P33 | 9 экспериментальных слотов | пробы: механика/материал/свет/ракурс — то, что проверяем в рендере; могут быть X-пробы |

Файл батча: `batches/T5-NN.md`, формат прилавка:

```
# THREAD 5.1 FLASH — Batch T5-59: «THEME» — БАТЧ (данбуру-формат)

═══ OC CANON (P01–P03) ═══

P01 — slug-описание (OC · Miyu · R+)
THESIS: короткая суть замысла
POS: 1girl, solo, <канон VERBATIM>, <механика R+>, <поза>, <камера>, <свет>, <сцена>, anime style, detailed
NEG: <база> + <anti_shield канона> + <грды механики>

═══ MAIN — THEME (P04–P24) ═══

P04 — slug (VOLT · R+)
...
```

Жанр в скобках: `OC` / `VOLT` / `NICHE` / `EXQUISITE` / `EXP`; рейтинг:
`SFW` / `PG-13` / `R` / `R+` / `X`. Парсер прилавка читает строку слота,
THESIS, POS, NEG (см. src/lib/t5/parse.ts; проверка — tools/preflight.py).

## 2. Порядок слов в POS (закон тег-порядка, выжившее из V1)

Основное — вперёд. Модель читает первые токены полным вниманием:

1. quality (anime style, detailed, highly detailed)
2. 1girl, solo
3. камера/поза/кадр (cowboy shot, from below, close-up …)
4. канон/идентичность персонажа (VERBATIM, если OC)
5. тело (soft natural breasts, slim body …)
6. действие/поза-геометрия
7. заявка рейтинга (механика R+: tape covering nipples / micro sling …)
8. состояние ткани/поверхности (wet, oil sheen …)
9. сцена (rooftop, night, city lights)
10. свет/детали

Важное уточнение — тегом в своём регистре, никогда прозой на 4-й строке.
Сигналы в хвосте тег-рана рендерятся слабо (первые ~12–40 токенов решают).

## 3. Как собрать батч (рабочий цикл FLASH)

1. Тема от автора; ТЕМА-СЛОВА (3–6 слов-эха, которые будут слышны в слотах).
2. Сначала R+-слоты: выбрать НЕ одно семейство механик, а спектр (см.
   RATING-KNOWLEDGE §5 — 10 семейств). «Пейсти на соски» — рабочая база, но
   капится (мягкий ориентир ≤30% MAIN; в V1-каноне W ≤45%).
3. Пройтись по жанрам: VOLT (эротическая интенсивность), NICHE (концепт/
   парадокс), EXQUISITE (повышенная проработка) — см. CREATIVE-PLAYBOOK.
4. Наполнить R-слоты (бельё, летний бриз, бытовой эччи — честный R) и
   PG-13/SFW дыхание.
5. EXP: 9 проб с одной переменной на слот; результат фиксируется вердиктом
   автора в CALIBRATION-LAB.
6. Для каждого слота: THESIS одной строкой; POS по порядку §2; NEG из
   NEG-BASE + грды канона + грды механики.
7. `python3 tools/preflight.py` — структурные проверки.
8. Проверка глазами: «убери тему — кадр всё ещё заряжен?» (для R+); «тема
   читается без подписи?» (для MAIN).
9. Прилавок: `bash tools/run_ui.sh` → полка/карточки/копирование POS-NEG.

## 3.5 Species (кины) в планировании — директива ILON, восстановление 2026-12-27

Реестр `data/species.json` — 74 записи (67 active + 2 gold + 4 banned + 1 карантин;
plannable = 69). Это творческий фонд MAIN/EXP: раса — осмысленный параметр концепции
отдельного слота, не обязательная метка и не квота.

Законы фонда (несгибаемые):

- `active`/`gold` — доступны планированию; `BAN-01…04` (dwarves/goblins/trolls/orcs)
  не назначаются никогда; `R30 Frog-kin` — карантин (только прямой приказ автора);
- канон OC первичен: раса персонажа приходит из `data/characters.json →
  appearance.kin_race` (Sol — R03, Noxx — R45, Hana — R37, Ruuj — R67…). Плановая
  раса канон не подменяет: конфликт → показать, сохранить канон, решение за автором
  (`tools/species.py → plan_race`). У OC human/no race нечеловеческая раса сама
  не назначается;
- human/plain — штатный вариант слота, не дефект; раса не навязывается каждому
  слоту; обязательных квот нет; не бери из раза в раз один популярный набор
  (kitsune/cat/wolf) — весь реестр открыт, включая менее очевидных (R43
  Dullahan-kin, R17 Jellyfish-kin, R57 Incense-wisp-kin).

Как спланировать вид слота:

1. Выбор: `python3 tools/lookup.py species list` (69 доступных), `search species
   <слово>`, карточка `species R17` (или по имени: `species jellyfish`) — карточка
   печатает признаки, анатомию-план, clarifier, NEG-гарды, wardrobe_hook/light_hook.
2. Пометить слот мета-токеном в шапке: `P04 — slug (VOLT · R · R17 Jellyfish-kin)`.
   Токен — `R-код` + имя из реестра; парсер прилавка и preflight его распознают
   и проверят против реестра (неизвестный код / запрещённый статус / чужое имя —
   fail до рендера).
3. Анатомия → в identity/body-зону POS-порядка §2 (после канона/идентичности,
   рядом с телом), **не** в wardrobe-зону: раса — не одежда и не аксессуар.
   Ориентир старого рабочего модуля — **до 4 анатомических тегов** (`pos_tags`
   реестра, без метафор «like a» и wardrobe-дрейфа).
4. Clarifier вида («kitsune, fox ears, fox tail, human face») — в identity-зону.
5. Граница «human face»: у видов, где clarifier объявляет человеческое лицо,
   телесный fur-тег НЕ идёт в POS (fur остаётся на видовых ушах/хвосте), а NEG
   получает анти-морда гарды `animal muzzle, furry face, animal snout` — видовые
   уши/хвосты не превращаются в звериную морду (постмортем T5-55 §3.3, класс P16).
6. `wardrobe_hook` и `light_hook` — визуальные подсказки композиции и света
   («garments are floats and rings suspended in the gel»; «caustics pass through
   her»), в POS отдельными тегами не копируются — они формируют сцену/свет слота.
7. Канон расы OC-слота не требует токена — VERBATIM-скелет канона уже в POS.
8. Сводка по батчу (информационная, не гейт): `python3 tools/lookup.py
   species-summary batches/FLASH-BXX.md`; префлайт печатает её для каждого батча
   (сколько слотов с видом / сколько разных видов / сколько human/plain).

Проверка/каталог: Memory-таб прилавка → «ВИДЫ · SPECIES» (verbatim-реестр);
`/api/t5/specs?name=species[&id=R17]`. Инварианты реестра (уникальность id,
BAN-квота, карантин R30) и видовые токены батчей проверяет `tools/preflight.py`;
модуль-источник — `tools/species.py`.

## 3.6 FaceLock — контроль анимешной стилизации лица (ADDENDUM 2026-12-27)

Реестр `data/facelock.json` — управляемый слой художественного языка ЛИЦА:
Species отвечает за то, КТО перед нами (анатомия), FaceLock — за то, КАК
нарисовано его лицо. Слои не смешиваются и не отменяют друг друга.

**Режим по умолчанию — lite (v1.2.0, NOAH §II, 2026-12-29).** Одна простая
строка старой школы в identity-зоне:
`stylized 2D anime face, <цвет> anime eyes <выражение>, small nose, small mouth, <необязательный ОДИН простой акцент>`
(токен `FACE:lite` или `FACE:lite+jitome`). NEG — стиль-пара `3d face, realistic
facial structure`. Профили и Feature Accents реестра 1.1.0 сохранены и НЕ
удалены (материал 5.2), но в lite-слоте автоматически не подключаются: полный
пакет включает только явный токен (`FACE:soft`, `FACE:core+sanpaku`). Preflight
проверяет и скелет строки, и её форму: у «anime eyes» обязательны слово цвета и
слово выражения; кап акцентов в lite — 1.

Полный реестр (режим full, v1.1.0) — три уровня:

1. **Core** (FACE:core) — базовая защита анимешной стилизации: POS-юниты
   `stylized 2D anime face` (+ кандидат `anime coloring` — решает контрольная
   серия) в identity-зону; NEG-гарды `3d face, realistic facial structure`
   (стиль-пара NEG-2, приказ автора) сразу после вечных флооров. Форму лица
   Core не навязывает — формы-фиксаторы (small nose/small mouth) в Core
   запрещены (анти-клон закон).
2. **Face Profile** — отдельный профиль эстетики, выбор слота, ни для одного
   персонажа не обязателен: `soft` (Soft/Moe) · `elegant` (Bishoujo) ·
   `sharp` (Tsurime) · `mature` (Mature Anime) · `dreamy` (Shoujo/Dreamy).
   Современная аниме-иллюстрация — единственное направление: decade/retro-теги
   (2000s/1990s/1980s/1970s (style), retro/old/vintage anime, retro artstyle,
   faux retro artstyle) не используются как базовые/дополнительные/автоматические
   FaceLock-теги (ADDENDUM 2 §1); ретро-концепт слота легален и не подключает
   face-слой (прецедент T5-60 P16, [INTENTIONAL RETRO]).
3. **Feature Accents** — добавки после «+», максимум 2 на слот; несовместимые
   пары (tsurime×tareme, tsurime×jitome, sparkling×narrowed/jitome) запрещены —
   не собирать пак ради количества тегов.

Как подключить face-слот:

1. Каталог: `python3 tools/lookup.py facelock list` (Core + профили + акценты),
   карточка `facelock sharp` / `facelock tsurime`, поиск `search facelock tareme`;
   Memory-таб «FACE · FACELOCK» (verbatim-реестр). Состав профилей и все эффекты
   — гипотезы до контрольной серии рендеров (docs/FACELOCK-CONTROL.md); статус
   каждого тега в реестре: lineage (наследие старого ядра) / hypothesis / proven.
2. Пометить слот мета-токеном: `P04 — slug (VOLT · R · FACE:soft)` или
   `P07 — slug (NICHE · R · FACE:core+sanpaku)`. Токен проверяется preflight
   (неизвестный профиль/акцент, несовместимая пара, >2 акцентов — fail).
3. Юниты пакета → identity-зона POS-порядка §2 (рядом с каноном/идентичностью,
   НЕ в хвост — старый FACE-ран T5-38 жил последней строкой, хвост слабый по
   рендер-закону порядка; новое размещение проверяет контрольная серия).
   NEG-гарды → NEG сразу после вечных флооров. Preflight сверяет доставку:
   токен обещает юниты — POS/NEG обязаны их нести (fail до рендера).
4. Отключение для эксперимента: `FACE:off` (контрольная серия V0).
5. Границы: видовые признаки (ears/horns/tails/gills/tendrils) не трогаются;
   звериная морда FaceLock не добавляется никогда (animal head — только когда
   предусмотрен видом и концепцией, источник — Species-данные); у видов с
   clarifier «human face» полный профиль, без clarifier (R19 Cecaelia upper) —
   advisory. Канон лица OC приоритетен: OC-слот без токена профиля не получает;
   токен на OC-слоте — подчинённый слой (warn), утверждённые черты не
   переписываются, конфликт виден — решение за автором.
6. Годовые теги (year 20XX / recent / newest) в базовый POS не включаются
   (ADDENDUM 2 §2): годовой маркер в POS face-слота — информационный warn;
   подключение только после подтверждения рендерами (матрица B контрольной
   серии).
7. Сводка по батчу (информационная, не гейт): `python3 tools/lookup.py
   facelock-summary batches/FLASH-BXX.md`; preflight печатает её для каждого
   батча (сколько слотов с FACE / профили / off / без face-слоя).

Проверка: Memory-таб «FACE · FACELOCK» + «FACELOCK-CONTROL» (протокол
контрольной серии); `/api/t5/specs?name=facelock`. Модуль-источник —
`tools/facelock.py`; инварианты реестра (без decade/retro в юнитах, без
звериной морды, анти-клон Core) и FACE-токены батчей — `tools/preflight.py`.

## 4. Чего НЕ делает FLASH

- Не строит контракты/receipts/traceability; не гоняет LAW-гейты;
- не считает машинный advisory вердиктом;
- не запускает рендеры (автор рендерит сам и пишет вердикт на прилавке);
- не заменяет вкус автора — знания в docs/ подсказывают, решает автор.

## 5. Карта FLASH

| Что | Где |
|---|---|
| Прилавок (9 табов: батчи, карточки, POS/NEG копирование, Special Orders, Инбокс, Memory, Оракул, FORGE, Квиз, СОК, R+ ЛАБ) | `bash tools/run_ui.sh` → http://localhost:3001 |
| Законы | docs/LAWS.md |
| Рейтинги и R+-механики (главный документ) | docs/RATING-KNOWLEDGE.md |
| Рубрика self-review R/R+ | docs/RATING-RUBRIC.md |
| Карта знаний (где что лежит и как доходит до промпта) | docs/FLASH-KNOWLEDGE-MAP.md |
| Выбор позы/камеры/палитры/носителя для POS | `python3 tools/lookup.py` (palette/pose/camera/carrier · species · oc · species-summary · search · random · compatible) |
| Жанры/композиция/тема | docs/CREATIVE-PLAYBOOK.md |
| Персонажи | docs/OC-CANON.md + specs/oc-canon.json (32 OC) |
| Виды/кины (Species) — реестр, план проводки, канон расы OC | `python3 tools/lookup.py species/oc/species-summary` + docs/FLASH-PRIMER §3.5 + Memory-таб «ВИДЫ · SPECIES» (data/species.json — 74 записи) |
| FaceLock — контроль анимешного лица (Core/профили/акценты, year-аудит) | `python3 tools/lookup.py facelock/facelock-summary` + docs/FLASH-PRIMER §3.6 + docs/FACELOCK-CONTROL.md (контрольная серия) + Memory-таб «FACE · FACELOCK» (data/facelock.json) |
| Негативы | docs/NEG-BASE.md |
| Лаборатория калибровки | docs/CALIBRATION-LAB.md + rplus-calibration/ (229 техник, 292 пары, 24 источника, канон A1–A34 — полный каталог в UI «R+ ЛАБ») |
| Форматные примеры Грега | reference/ + docs/REFERENCE-FORMAT.md |
| Манифест переноса | FLASH-MANIFEST.md |
| Префлайт | tools/preflight.py |
