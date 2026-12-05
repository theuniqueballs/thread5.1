# 06 — DATA & CHARACTER MIGRATION
## THREAD5 PHASE II · полный план миграции данных, Persona и канона

Правила миграции: (1) данные вердиктов, канона внешности, батчей, квитанций — неприкосновенны; (2) отношения и любые новые канонические факты о персонажах — ТОЛЬКО по подтверждению автора; (3) каждая миграция — dry-run + diff-отчёт + git-тег + валидатор новой схемы; (4) старые файлы не удаляются до проверки двойным прогоном (док. 09).

---

## 1. Полная таблица персонажей — откуда куда

### 1.1 oc-canon.json → Character Core (kind=OC)

34 записи: 32 active + 2 reserve. Старый формат (без birth/emotional_register) — 12: sue, miyu, yui, sol, noa, doe, lua, nix, vae, ash (active) + rae, iya (reserve). Новый — 22 (ocid 11–31, 34).

| Сущность | Полнота сейчас | Уникальные фишки (переносить как locks) | Проблемы/пропуски | Автоматический перенос | Ручная часть |
|---|---|---|---|---|---|
| Sue (ocid 1) | appearance+signature+er ✓ | повязка на глазу LEFT + тату шеи; MILF-presentation | presentation_modes ретро-легаси | 100 % | пометить generation: legacy-1 |
| Miyu (2) | ✓, er ✗ | гетерохромия red/blue (cap 1) | er/birth нет | 100 % | er — по автору |
| Yui (3) | ✓ | кольцевые зрачки, клыки, мушка | er/birth нет | 100 % | er |
| Sol (4) | ✓ | NO TAIL-директива, локи ушей, neg_additions | er/birth | 100 % | er |
| Noa (5) | ✓ | ожог+шрам брови, палочки-серьги | er/birth | 100 % | er |
| Doe (6) | ✓ | пенсне-канон, оленьи рога, чешуйки | приёмный статус — в relations (пустым, до автора) | 100 % | relations |
| Lua (7) | ✓ | бараньи рога+хвост; mourning dress | er/birth | 100 % | er |
| Nix (8) | ✓ | белые ресницы, ключ-кулон, шрам горла | er/birth | 100 % | er |
| Vae (9) | ✓ | ELDRITCH-режим (отозван), X-tape, 2 презентации | история режимов | 100 % | er; правка modes |
| Ash (10) | ✓ | VEIL-REWRITE, PERMISSION-GATED глаза | двух-режимный NEG | 100 % | er |
| Mab (11) … Seleste (34) — 22 новых | ✓✓ | appearance_lock, canonical_garment, race, situational_marks, render_receipts | Ana (17): er ✗ — характер только в B-10 | 100 % | Ana: подтянуть er из B-10 |
| Rae, Iya (32/33) | минимальные | — | «added accidentally, never used» | 100 % | вопрос автору: retire? |

Итого: **автоматически — 32/34 записи; ручные точки — er для 11, birth для 12, relations для всех (после автора), судьба резервов.**

### 1.2 guest-roster.json → kind=FRANCHISE_GUEST

11 записей (G01–G11): Nami, Unohana, Reze, Lisa, Mona, Nicole, Anby (usage пуст), 2B, Orihime (random_pool=false), Ruan Mei, Black Swan. Поля каноничны и однородны. Автоперенос — 100 %: appearance_run → appearance (политика name_only_franchise), unique_traits → signature_marks (kind-полит.), usage[] → history, research → history.origin. Ручное: ничего. Политика zeroAppearance остаётся гейтом эры (v1.38.0) — гейт читает ядро.

### 1.3 special-roster.json → kind=SO_GUEST

7 записей: Hecate, Ereshkigal (order_invariants «pink glasses» — В55), Miramme, Eclipse-officiant (ph_prompt, имя не присвоено), Haumea, BALLS, Azy. Автоперенос — 100 %. Политика descriptors_only (имя никогда в POS, canon_run verbatim) — правило kind. Ручное: Haumea «очки-поправка — квитанция ждёт» — висяк автору.

### 1.4 oc-candidates.json + кандидаты T5-41 → kind=CANDIDATE

50 анонимных (batch+slot) — переносятся как есть (статусы trial/passed/pending/promoted; promoted_to — ссылка на ocid). **9 имённых T5-41 (Vela, Fenn, Lyre, Rame, Brume, Odile, Senna, Isla, Umbra)** — физически в батче; перенос в реестр — **только по вердикту автора** (закон Q77/brief:135-143). Автоперенос 50; ручное — 9.

### 1.5 bot-forge/bots → kind=BOT (продукт FORGE)

| Бот | Формат | Судьба |
|---|---|---|
| B-08 Sable, B-09 Wick, B-10 Ana | v4 эталон | как есть; B-10 — внешность по ссылке на OC-ядро (ocid 17), поведение — bot-слои |
| B-06 Ophelia, B-07 Sylvaine | v3 | миграция v3→v4 по случаю (трудоёмкость лёгкая) |
| B-01 Mora, B-03 Niko, B-04 Mona, B-05 Agnes | v2 атрибутный | миграция средняя; не авралом |
| B-11 Doe | concept v1.1 | сборка по слову автора; сразу v4 + OC-ссылка |
| B-02 Rook | _archive | номер зарезервирован; остаётся архивом |

BOT-DOC слои L03 engine / L04 voice / L05 scenario остаются бот-специфичными; из ядра берутся только appearance+locks (+ persona-эскиз при наличии). forge-bridge.json — остаётся мостом синка SO.

### 1.6 Дубли/омонимы — сверка перед слиянием

Ana: oc-canon (ocid 17) + B-10 — **осознанная двойная запись** → после миграции единственная точка — ядро, BOT-DOC ссылается. Doe: oc-canon + B-11 — то же. Reze: G03 (батчи) vs SO-заказы — разные системы (закон №19), обе политики сохраняются как kind-правила. Nicole: SP-registry (висячая ссылка oc-canon:890 → download/SP_ORDERS.md, файла нет) vs G06 Nicole Demara — омонимы; висячий указатель — удалить или восстановить файл (вопрос автору). Eclipse-officiant (SO) vs Noir (OC, R48 Eclipse-officiant-kin) — разные сущности одной расы: обе записи сохраняются, race-коллизия фиксируется полем kin.

### 1.7 Чего в данных НЕТ и что добавляется (пустым, до автора)

`relations` — поле схемы создаётся пустым; Sue↔Miyu (сёстры), Doe (приёмный), Lua↔Sue, Sol↔Miyu — **данные не вносятся до подтверждения автора в любой форме** (заполнение — отдельным приказом, затем гейт уникальности связей). `voice` для OC — создаётся пустым (заполнять по случаю, выкройка — из B-10). `emotional_register` для 11 старых — пустым.

---

## 2. Миграция данных (не-персонажных)

| Реестр | Судьба | Механика |
|---|---|---|
| specs/camera.json 617 Y | остаётся; recipes-слой для modern-105 + incremental для legacy по мере использования; штампы rating_weight/tier — прекратить запись (потребителей нет), поле оставить как есть (история) | кодоген: лестницы → TS |
| specs/poses.json | дедуп 2 пары (PL260=PL327, PL295=PL329 → одна запись + alias), унификация risk-словаря | валидатор |
| specs/palettes.json | без изменений | — |
| specs/rating-recipes.json | словари → сигнал-анализатор; weights — только advisory; anchors 3 якоря приказа — независимые эталоны тестов | кодоген словарей |
| specs/gates.json + gate-registry.json | диета: ~30 секций; словари yCover — из кода в данные; сирота slot_format — регистрация | миграция секций с сохранением эр |
| specs/delivery-index.json, y-trust.json | без изменений (HISTORY) | — |
| specs/open-hypotheses.json | версия 1.3.0→актуальная; поля статусов confirmed/rejected; H-18-слот — заглушить | миграция + валидатор |
| specs/raw-plus.json | законы сохраняются; negBase → база + condition-поля; law_prose_budget → измеритель полей грамматики | версионный апгрейд |
| specs/engines.json, engine-forge.json, taxonomy/source/*, tools/out/taste-brief, council-*, t5-27-ui.png, shadcn×5, bot-forge/special/* | RETIRE: перенос в archive/retired-* с тегом и причиной | git mv + тег |
| docs/ars/*, LAWS | → agent-cards + living-rules; оригиналы — в docs/history/ | переписывание, оригиналы сохранить |
| golden-corpus.json (24 якоря T4) | данные — как есть; механизм петли — REBUILD (конвейер вердикт→якорь) | новый tools/anchors.py |
| Фантомы: inbox-patterns.json (15 ссылок на несуществующий файл), SP_ORDERS.md | создать заглушки-документы «register retired/never created» ИЛИ вычистить ссылки | grep-проход |

## 3. Кодоген-контур (закрытие класса ручных зеркал)

`scripts/gen_ts.py` (вернуть каталог scripts в git — сейчас он gitignored): читает specs/{rating-recipes (словари сигналов/полосы/веса), camera (лестницы+счётчики), gates (словари yCover), characters (счётчики)} → пишет `src/lib/t5/generated/*.ts`. Тест равенства: `bun test generated.spec.ts` — дифф генерации против эталона. Ручные константы SM_CORRIDOR_A/B, CORRIDOR_A/B (lite), словари yCover в gates.py — упраздняются; oracle-engine.ts читает только generated/*.

## 4. Порядок миграции и проверки

1. **Дри-ран:** каждый конвертер (`tools/migrate/01_characters.py`, `02_specs_canon.py`, `03_gates_diet.py`) печатает diff-отчёт (поля до/после, счётчики записей, потерянные поля = FAIL).
2. **Валидатор новой схемы:** `tools/validate.py` + проверки ядра (уникальность ocid, kind-политики, связи ссылаются на существующие id, candidate — не в активном пуле).
3. **Двойной прогон:** старые гейты на старом файле vs новые гейты на новом — квитанции должны совпасть по FAIL/WARN-составу (допустимая дельта — только плановые изменения диеты).
4. **Git-теги:** `pre-migration`, `stage-1-data`, откат — checkout тега.

## 5. Риски и что делается с ними

| Риск | Мера |
|---|---|
| Потеря данных при переносе 34 записей | дри-ран diff-отчёт + валидатор полей + ручная сверка 5 выборочных записей |
| Гейты эры (guestIdentity 1.38.0) не увидят новые файлы | адресация гейтов через ядро — часть миграции 03, контр-тест эры на T5-41-фикстуре |
| FORGE-копировалка зависит от BOT-DOC-структуры | FORGE мигрирует ПОСЛЕ стабилизации ядра (стадия 6, не 1) |
| Автор не подтвердит relations | поле остаётся пустым — система работает и без него (деградация — только сюжетная связность, как сейчас) |
| Версионный ад (спеки с ручной шапкой) | canon-сериализация сразу всех 42 — до контентных изменений (тикет №4 не повторяется) |

**Чего миграция НЕ делает:** не объединяет OC и ботов в одну запись (kind разные, проекции разные); не «выпрямляет» политик гостей/SO (они различны by design); не заполняет ни одного нового факта о персонажах (только автор).
