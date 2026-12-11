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
| `data/negative-base.json` | CANON | база-43 NEG + гарды-как-данные (conditions, омонимы) + scene_light_guards (условные гарды одного источника света) + prop_guards (условные гарды mundane-читаемых предметов — урок «колокольчик и расчёска») |
| `data/bot-migration-map.json` | CANON | план волн персон B-01…B-11 → v4 (док. II-06 §1.5-bis) |
| `core/` | код | characters / bots / visual / concepts / prompt / quality / batch / lab / policy / **ab** (A+B-слой — advisory-WARN незамороженных) |
| `tools/` | код | `t5.py` (CLI), `gen_data.py` (генерация канона из legacy-спек; post-flight секции negative-base переносит дословно — F1), `build_t5_42.py` (авторинг T5-42 — заморожен для записи, носитель фикса компактизации), `build_t5_43.py` (носитель выпущенной T5-43 — история, запись отказывает) |
| `batches/T5-42-beta/` | HISTORY·FROZEN | первый V2-батч — ЗАМОРОЖЕН (post-flight 2026-12-06): без пересборки и перезаписи; build() работает verify-only |
| `batches/T5-43/` | HISTORY·FROZEN | «DEEP DIVE IN THE ABYSS» (CLOCK · R+ VOLT): FINAL — FROZEN VISUAL REFERENCE, PASS 0F/0W (sha 3f01a2ae8912379f); вердикты автора — 8×R+ (P05/P19/P20/P21/P23/P25/P29/P30), фавориты-эталоны P20/P23; build() verify-only, POS/NEG/вердикты не трогаются |
| `reports/` | — | pose-catalog-audit.md (аудит фонда поз), ab-layer-proposal.md (предложение A+B), t5-43-visual-reference-2026-12-07.md (отчёт-эталон 8×R+), t5-43-prop-trace-2026-12-07.md (карта колокольчик/расчёска), quality-blocks-2026-12-07.md, ui-metadata-2026-12-07.md |
| `ops/` | — | maintenance-prompt.md (общий текст вечернего обслуживания), cron.example (расписание 03:05/04:05/06:05 MSK) |
| `tests/` | — | 155 юнит-тестов (ядро + post-flight-уроки P03/P14/проп-гарды + ПОЛИТИКА-В-КОНВЕЙЕРЕ + A+B-слой + FROZEN-гарды + фиксы аудита 2026-12-08) |
| `thread5/` | история | снимок V1 @2021fac+ (969 файлов) — НЕ рабочая директория |

## CLI

```bash
python3 tools/t5.py migrate [--force]  # 5 реестров → ядро + проекции + B-01 Mora v4 (proof);
                                       # повторная запись поверх авторских фактов (relations/
                                       # verdict_refs) отказывает без --force (F4)
python3 tools/t5.py validate     # id/ocid/kind-политики/связи + сверка BOT-DOC
python3 tools/t5.py characters   # состав ядра
python3 tools/t5.py build T5-42-beta   # ЗАМОРОЖЕНА: verify-only, файлы не трогаются
python3 tools/t5.py signals T5-42-beta # advisory-анализ (не оценка картинки!)
python3 tools/t5.py lab T5-42-beta      # ЗАПРЕЩЕНО: вердикты автора не перезаписываются
python3 tools/t5.py fund         # отчёт фонда: сетка/монокультуры/пустые клетки
python3 tools/t5.py poses [ф.]  # каталог поз: PL-id | A/B/A+B/SUPPORT/NICHE/UNKNOWN | V/N/NV | HIGH/MID/LOW
python3 tools/t5.py prose T5-45     # аудит прозы против тегов (PROSE SUPPLEMENTS TAGS — помечает, фикс ручной)
python3 tools/t5.py policy       # политика состава + предложение тройки OC CANON
python3 tools/t5.py locks [cid]  # essential appearance locks персонажа(ей)
python3 tools/t5.py prose T5-43    # аудит прозы PROSE SUPPLEMENTS TAGS (advisory)
python3 tools/t5.py build T5-43    # ЗАМОРОЖЕНА (FINAL — FROZEN VISUAL REFERENCE): verify-only
python3 -m unittest discover -s tests  # 155 OK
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
  подтверждение тройки + locks + гипотезы EXP + послерендерные уроки
  камера×действие P03 / архитектура рук P14 / голые токены предметов),
  `check_no_pos_words`, честность рейтинга, PROSE SUPPLEMENTS TAGS,
  LIGHTS = TYPE, NOT DEVICE и A×B-связки — флага отключения нет,
  интеграционные тесты доказывают невозможность обхода. Фонд-сборка MAIN:
  `character_id=null` + обязательное `character_name`; OC CANON — только
  реальные OC с locks. Замороженные партии политикой не пересматриваются.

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

### LAW-гейт (PROMPT AUTHORING LAW, 2026-12-10; эпохи/профили — 2026-12-11)

Пять проверок закона ПОВЕРХ конвейерных гейтов (не дублируя их): literalLanguage
(§2: POS свободен от метафор/эвфемизмов/через-ткань заявок — закон №28),
rplusEvidence (§4: R+ слот несёт реальный механизм — сработавший пол приказа
(handbra/тейп-93/комбо-108/пол 81) или bare-line со стрэпами В43; «covered
nipples»/«clothed nipples» доказательством НЕ считаются), negContradiction
(§4: NEG-гард не глушит заявленный механизм), claimAdvisory (§4: advisory
подтверждает заявку — R+ → RPLUS, R → R), scoreAnomaly (§4: одинаковый score
при радикально разном контенте — investigate). Код: `core/law.py`
(law_report, rating_table), CLI — `tools/law_check.py` / `t5.py law`.

- **Эпоха/профиль.** Контракт post-LAW несёт маркер `law_epoch` — id профиля
  закона из реестра `data/signals.json:law_profiles` (`legacy` — до-законное
  поведение, `LAW-1` — пост-законная эпоха 2026-12-10; исторический булев
  маркер маппится на LAW-1; неизвестный id — громкий ValueError при сборке,
  не молчаливый legacy). Профиль управляет: вычитанием `law_non_evidence`,
  word-boundary матчингом сигналов, сборкой NEG (claimed-подавление по
  границе слова). Все проверки одного слота — ОДИН профиль: advisory, LAW2,
  фолбэк LAW4, рейтинговая таблица и вердикт-шаблон считают в эпохе
  контракта (F1 аудита 2026-12-11 — раньше эпоха доезжала только до advisory).
- **Атрибуция.** Advisory post-LAW партий несёт `profile`; receipt —
  `law_profile`; gate-report печатает профиль в LAW-секции; law_check CLI
  печатает профиль в шапке. До-LAW партии (все пять живых, включая
  замороженные) — legacy-путь: артефакты байт-в-байт, verify-only.
- **Уровень REPORT.** LAW-вердикт печатается в gate-report post-LAW партии;
  конвейерные ярусы (FAIL/WARN) не меняются — перевод в FAIL — решение
  автора (LAW §5: зелёный структурный отчёт ≠ рейтинговая совместимость).
  Рейтинговая таблица (ADDENDUM 02) регенерируется только CLI-обёрткой с
  FROZEN-гардом; evidence-колонка считается в эпохе контракта.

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
  потерь (diff-отчёт, legacy-поля дословно), R+-доставка клейма на
  рендере (вердикты T5-43: 8×R+ подтверждены автором —
  batches/T5-43/verdicts.md).
- ГИПОТЕЗА (открытые): визуальное различие сетки (H-v2visual — протокол
  II-08 §7), реабилитация Y583, guards-as-data против джанк-спавна
  (косвенные подтверждения на T5-42/T5-43 — ждут численного порога).
- НЕ ЗАЯВЛЯЕТСЯ: «гарантия различия» — только структурное различие +
  измерение; вердикт автора — единственный судья.

## Что дальше (по приказу)

- T5-43 — ВЫПУЩЕНА И ЗАМОРОЖЕНА как visual reference (вердикты 8×R+,
  фавориты-эталоны P20/P23); reusable-паттерны эталонов — перенос формулировок
  в библиотеку авторинга (WORK-QUEUE NEXT, приказ §6);
- A+B-слой (core/ab.py): замечания — advisory-WARN незамороженных партий;
  судьба слоя (принять как стандарт авторинга / расширить реестр A /
  похоронить — удалится одним файлом без следов в гейтах) — ЖДЁТ РЕШЕНИЯ
  АВТОРА (вердикты T5-43 есть, решения о слое не зафиксировано);
- вечернее обслуживание: НОЧНАЯ СМЕНА 3-STAGE — три последовательных cron-
  задания 03:05 AUDIT & DISCOVERY → 04:05 ENGINEERING & FIXES → 06:05
  QA & HANDOFF (MSK; канонические тексты стадий —
  ops/maintenance-prompt.md, расписание и привязки — ops/cron.example;
  секретов в текстах нет);
- STAGE 6: миграция персон B-06/B-07 (волна 1, механическая v3→v4);
- UI: вкладка V2 прилавка (MODE-бейдж из contract.json) — логика уже в CLI.
- Golden anchors (петля T4): хранилище корпуса + заполнение из 8×R+
  вердиктов T5-43 (закрывает F6.10 аудита 2026-12-08).
