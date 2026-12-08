# THREAD5.1 — V2 CORE (Beta)

Компактная документация ядра V2. Рабочая спецификация — `phase2-deliverables/`
(II-01…II-10); этот файл — как система устроена ФАКТИЧЕСКИ на Beta и куда
что добавлять. Исторический снимок V1 — `thread5/` (read-only, источник
данных миграций).

## Конвейер (вертикальный срез)

```
BRIEF → CONCEPT SHEET (33, дедуп-подписи) → CONTRACT.json
      → ASSEMBLY (POS/NEG слот-грамматика) → QUALITY (гейты + advisory)
      → BATCH OUTPUT (T5-NN.md) → VERDICT CAPTURE (LAB) → FEEDBACK
```

Первый проход: `batches/T5-42-beta/` (DUNGEON DUNGEON · CLOCK · R+ VOLT).

## Карта репозитория

| Путь | Класс (II-04 C) | Что внутри |
|---|---|---|
| `schemas/` | — | JSON Schema: персонаж / концепт / слот / контракт партии |
| `data/characters.json` | CANON | ядро персонажей: 34 OC + 11 гостей + 7 SO + 50 кандидатов + 11 ботов (все старые поля — в `legacy` дословно) |
| `data/characters.projections.json` | DERIVED | render_tags / chat_card / story_card / ui_card / essential_locks |
| `data/appearance-locks.json` | CANON | essential appearance locks: обязательные признаки OC — отдельные POS-юниты + персонажеский NEG (zia, liebe, meine, ruuj, nier) |
| `data/cast-policy.json` | CANON | политика состава 21/3/9: MAIN из визуального фонда, тройка OC CANON по автору, EXP-правила, честность рейтинга |
| `data/signals.json` | CANON | словари сигналов (из rating-recipes 1.14.0), полосы, полы закона, якоря приказа |
| `data/negative-base.json` | CANON | база-43 NEG + гарды-как-данные (conditions, омонимы) + scene_light_guards (условные гарды одного источника света) |
| `data/bot-migration-map.json` | CANON | план волн персон B-01…B-11 → v4 (док. II-06 §1.5-bis) |
| `core/` | код | characters / bots / visual / concepts / prompt / quality / batch / lab / policy / **ab** (прототип A+B) |
| `tools/` | код | `t5.py` (CLI), `gen_data.py` (генерация канона из legacy-спек), `build_t5_42.py` (авторинг T5-42 — заморожен для записи, носитель фикса компактизации), `build_t5_43.py` (авторинг T5-43 — DRAFT) |
| `batches/T5-42-beta/` | HISTORY·FROZEN | первый V2-батч — ЗАМОРОЖЕН (post-flight 2026-12-06): без пересборки и перезаписи; build() работает verify-only |
| `batches/T5-43/` | DRAFT | «DEEP DIVE IN THE ABYSS» (CLOCK · R+ VOLT): 21 MAIN из фонда + 3 OC CANON (ПРЕДЛОЖЕНИЕ: Nier/Liebe/Zia — ждёт подтверждения автора) + 9 EXP; FAIL=1 ровно «AWAITING OC APPROVAL» |
| `reports/` | — | pose-catalog-audit.md (аудит фонда поз), ab-layer-proposal.md (предложение A+B) |
| `ops/` | — | maintenance-prompt.md (общий текст вечернего обслуживания), cron.example (расписание 03:05/04:05/06:05 MSK) |
| `tests/` | — | 91 юнит-тест (32 ядра + post-flight + ПОЛИТИКА-В-КОНВЕЙЕРЕ: мини-партия через настоящий build() не обходит гейты + A+B-слой) |
| `thread5/` | история | снимок V1 @2021fac+ (969 файлов) — НЕ рабочая директория |

## CLI

```bash
python3 tools/t5.py migrate      # 5 реестров → ядро + проекции + B-01 Mora v4 (proof)
python3 tools/t5.py validate     # id/ocid/kind-политики/связи + сверка BOT-DOC
python3 tools/t5.py characters   # состав ядра
python3 tools/t5.py build T5-42-beta   # ЗАМОРОЖЕНА: verify-only, файлы не трогаются
python3 tools/t5.py signals T5-42-beta # advisory-анализ (не оценка картинки!)
python3 tools/t5.py lab T5-42-beta      # ЗАПРЕЩЕНО: вердикты автора не перезаписываются
python3 tools/t5.py fund         # отчёт фонда: сетка/монокультуры/пустые клетки
python3 tools/t5.py poses [ф.]  # каталог поз: PL-id | A/B/A+B/SUPPORT/NICHE/UNKNOWN | V/N/NV | HIGH/MID/LOW
python3 tools/t5.py policy       # политика состава + предложение тройки OC CANON
python3 tools/t5.py locks [cid]  # essential appearance locks персонажа(ей)
python3 tools/t5.py build T5-43    # DRAFT — AWAITING OC APPROVAL (FAIL=1 честно)
python3 -m unittest discover -s tests  # 91 OK
```

## POST-FLIGHT ПОЛИТИКА (T5-42 отработана, 2026-12-06) — действующие правила

Т5-42 заморожена и НЕ пересобирается (см. freeze ниже). Правила ниже —
для СЛЕДУЮЩИХ партий. Код — `core/policy.py`, данные —
`data/cast-policy.json`, `data/appearance-locks.json`,
`data/negative-base.json` (scene_light_guards), тесты — `tests/test_fidelity.py`.

### Состав партии: 33 = 21 MAIN + 3 OC CANON + 9 EXP (источники разные)

- **MAIN (21)** — агент собирает НОВЫХ девушек из визуального фонда: расы и
  кин-типы, телосложения, лица, волосы/глаза, одежда, сочетания, франшизные
  гости по брифу. **Активный OC CANON — НЕ автокаст для MAIN** (Sue, Miyu,
  Zia, Meine, Liebe, Ruuj и прочие не заполняют мейн-пул потому, что есть в
  Character Core; исключение — прямой приказ автора, `author_directive`).
  Новых записей OC CANON автоматически не создаётся: новые девушки —
  временные персонажи партии или кандидаты.
- **OC CANON (3)** — по правилу старого `thread5/specs/oc-canon.json`:
  автор выбирает тройку под тему, ротации нет. Автор молчит →
  `policy.propose_oc_trio()` ПРЕДЛАГАЕТ три кандидатуры, не заполняет молча
  и не подставляет реестр. Для тройки обязательны полные каноничные
  ограничения внешности (essential appearance locks).
- **EXP (9)** — новые расы/типы, кандидаты, экстремальные Y, тесты
  поз/камеры/носителей/композиции/тегов, отдельные эксперименты с
  существующими — только под гипотезу одной переменной (`exp_hypothesis`).
  EXP ≠ повод грузить весь OC CANON; кандидаты не канонизируются без
  вердикта автора.
- Гейт: `policy.validate_cast(concepts)`; полный вход будущих партий:
  `policy.validate_future_contract(contract)`.
- **ПОЛИТИКА В КОНВЕЙЕРЕ (вечер 2026-12-06)**: `core/batch.py build()` для
  ВСЕХ незамороженных партий ДО записи артефактов безоговорочно прогоняет
  `validate_future_contract` (состав 21/3/9 + запрет активных OC в MAIN +
  подтверждение тройки + locks + гипотезы EXP + конфликт камера×действие),
  `check_no_pos_words` и честность рейтинга — флага отключения нет,
  интеграционные тесты доказывают невозможность обхода. Фонд-сборка MAIN:
  `character_id=null` + обязательное `character_name`; OC CANON — только
  реальные OC с locks. Замороженные партии политикой не пересматриваются.
  DRAFT-партия честно держит FAIL «AWAITING OC APPROVAL» до author_directive.

### Character fidelity — essential appearance locks

Компактизация не обрезает обязательные признаки. `compact(protect=...)`
(`tools/build_t5_42.py`) выпускает защищённую фразу ОТДЕЛЬНЫМ POS-юнитом
дословно; для персонажей с locks (`data/appearance-locks.json`: zia, liebe,
meine, ruuj, nier) `oc_identity`/`oc_body` идут по locks ЦЕЛИКОМ. Правила:
цветовые переходы (градиент Zia dark brown → deep teal-green) — целиком;
цвет кожи Liebe — отдельный юнит; нити Meine — из ЕЁ люверсов, не от
кукловода сверху; Ruuj — без слова «young» в POS (`no_pos_words` +
`policy.check_no_pos_words`), взрослость подают маркеры (adult woman /
clearly adult facial proportions / mature adult appearance / adult body
proportions), жабры на ГОЛОВЕ; Nier — exactly nine хвостов, не Qwen.
Legacy-текст ядра не переписывается: locks — проекция канона в POS.

### Композиция (послерендерные уроки P03 и света)

- Камера показывает часть тела, несущую действие: leg-focused действие не
  сочетается с head-and-shoulders / face-filling фреймингом; не повторять
  конфликтующие формулировки в нескольких POS-полях. Проверяется текст
  камеры и действия, не тематика: `prompt.check_camera_action_conflict(slot)`.
- Один источник света в сцене → POS: «one wall torch only» (одиночный
  источник, свет = освещение, не предметы) + условные NEG-гарды
  (extra torches / extra candles / lamps / lanterns / chandeliers /
  duplicate light fixtures / floating light sources):
  `prompt.single_light_guards(source)`. Гарды условные, не глобальный
  запрет света; конфликт POS×NEG×THEME проверяется.

### Честность рейтинга

`claim` — целевой интент, НЕ доказательство результата. Раздельно:
`requested_rating` (заявка) / `text_advisory` (анализ текста, confidence,
не изображение) / `actual_render_rating` (факт рендера — заполняет ТОЛЬКО
автор) / `author_verdict` (единственный судья). Текстовый PASS ≠
визуальный PASS; веса не подгоняются под желаемую статистику (якоря
приказа 120/108/93 — ручные константы, пятое правило). Код:
`policy.rating_record(slot)` + `policy.check_rating_honesty(records)`.

### Заморозка T5-42-beta

`core/batch.py FROZEN`: контракт/слоты/рендер-результаты/вердикты не
удаляются, не заменяются, не пересобираются. `build()` — verify-only
(пересчёт в памяти, сверка с диском, записи нет); `t5.py build` печатает
FROZEN-нотис; `t5.py lab` и `tools/build_t5_42.py main()` отказываются
писать. Состав MAIN T5-42 из активных OC — задокументированный
исторический дефект против новой политики, не повод для пересборки.
Никаких новых каноничных отношений, внешностей, имён и возрастов без
подтверждения автора.

## Ключевые решения (зафиксировано, II-04 ревизия)

1. **Слот-грамматика вместо конвенции**: POS = типизированные поля
   (quality/subject/identity/body/wardrobe/weave/action/scene/camera/style/
   prose). Сплит-баг умирает структурно: теги 1.0, weave 1.0, проза 0.5.
2. **claim — метаданные контракта**, НЕ вход предсказания; advisory всегда
   с confidence и «это анализ текста, не изображения».
3. **Сетка D×A×F** — компоновочный корсет; CAMnn — история записи
   (таблица соответствия порождается дри-раном `visual.conversion_dry_run`);
   framing в legacy не существовал — честно null, F — новое измерение.
4. **Гарды-как-данные**: база-43 + condition + омонимы; сюжетный предмет,
   заявленный в `claimed_subjects` концепции, снимает гард (candle у
   восковой переписи, keyring у жатвы ключей, signature у канон-метки Илы,
   bell-charms у Рин — четыре живых омонима в T5-42).
5. **Кандидаты — только по вердикту автора**: 9 имённых T5-41 НЕ в ядре
   (закон Q77); анонимные 50 — в ядре с kind=CANDIDATE, 4 из них — EXP-
   скрининг T5-42.
6. **relations пустые** — заполнение только подтверждением автора (II-06
   §1.7); система работает и без них.
7. **LOW-trust карты — только в EXP-клетках** (окно реабилитации II-07
   §2.4): Y583 в P29.
8. **Форматные пороги откалиброваны по практике** T5-39…41 (135–215 слов,
   строки до 386 знаков): строка 400 / hard 220 слов — WARN-гейты кода
   (мёртвая soft-константа `POS_WORDS_SOFT=175` удалена аудитом
   2026-12-08 F6.1: проверялся только hard 220).
9. **Бюджет diversity — soft/WARN** (гипотезы до вердикт-статистики);
   анти-формульный маркер boundary_hits публикуется в gate-report.
10. **Якоря приказа** (X=120 / комбо=108 / тейп=93) — константы в данных и
    тестах, НЕ вывод движка; полы приказа применяются ПОСЛЕ капа панели
    (В43 держит линейную форму, якорь 108 остаётся якорем).

## Статус механизмов (доказательный, II-04 A2)

- ДОКАЗАНО: verbatim-вплетение клейма (yStamp 1:1 — гейт + тест),
  воспроизводимость партии (build → PASS из контракта), миграция без
  потерь (diff-отчёт, legacy-поля дословно).
- ГИПОТЕЗА (до вердиктов T5-42): R+-доставка клейма на рендере
  (H-rdelivery — ждёт рендеров), визуальное различие сетки (H-v2visual —
  протокол II-08 §7), реабилитация Y583, guards-as-data против джанк-спавна.
- НЕ ЗАЯВЛЯЕТСЯ: «гарантия различия» — только структурное различие +
  измерение; вердикт автора — единственный судья.

## Что дальше (по приказу)

- T5-43 (DRAFT — AWAITING OC APPROVAL): автор подтверждает тройку OC CANON
  (предложено Nier / Liebe / Zia, у всех полные locks; прогоны движка и
  аргументация — `batches/T5-43/brief.md` + `contract.json
  oc_canon_proposal`) — или называет свою; подтверждение =
  `author_directive=true` на P22–P24 и пересборка → PASS;
- рендер T5-43 — только по команде автора (как и вердикты в LAB);
- A+B-слой (core/ab.py, прототип): судьба — по вердиктам T5-43
  (принять как стандарт авторинга / расширить реестр A / похоронить —
  удалится одним файлом без следов в гейтах);
- вечернее обслуживание: три одинаковые cron-задачи 03:05/04:05/06:05 MSK
  (ops/maintenance-prompt.md — общий текст, ops/cron.example — расписание;
  у планировщика агента задачи созданы, секретов в тексте нет);
- STAGE 6: миграция персон B-06/B-07 (волна 1, механическая v3→v4);
- UI: вкладка V2 прилавка (MODE-бейдж из contract.json) — логика уже в CLI.
