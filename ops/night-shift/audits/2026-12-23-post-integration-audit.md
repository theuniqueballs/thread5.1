# AUDIT & DISCOVERY — 2026-12-23 (НОЧЬ 3.0, СТАДИЯ 1/3)

- Время: 2026-12-23, 03:05 МСК (cron, job 577425, трассировка cron-agent-loop-202612230805).
- Старт: песочница откатила клон к снапшоту `f20a0b6` (2026-12-21, 15 партий, без T5-57/58) — восстановлено `git pull --ff-only origin v2-beta` до **HEAD `bbef0cc`**; working tree чистое, байт-в-байт == remote (проверено `git diff HEAD` по V2-STATE.json — пусто).
- Состояние на входе: DONE 108 (T5-58-VOLT-2 Stage E handoff, `faad1e4`), инскрипция SHA (`bbef0cc`). Ночных стадий прошлой даты на remote нет — аудит не повторяется, инвентарь в WORK-QUEUE.
- Прилавок поднят до прогона сьюта (нужен живому test_live_rplus_and_counter): `tools/run_ui.sh`, Ready in 713ms, GET `/` → 200, `/api/t5/batches` → **59 записей**, `/api/t5/batches/T5-58` → 200, `/api/t5/batches/T5-58-VOLT-2` → 200, `/api/t5/rplus` → 200. Мост: паритет OK по всем 18 партиям, T5-58-VOLT-2 = 33 слота (OC×3 · VOLT×12 · NICHE×7 · EXQUISITE×2 · EXP×9; R+×22 · R×11 — ровно распределение брифа).

## 1. Живой прогон стека

| Проверка | Ожидание (актуальный remote-контекст) | Факт | Вердикт |
|---|---|---|---|
| `python3 -m unittest discover -s tests` | 954 passed · 0 skipped (DONE 107/108) | **Ran 954 — FAILED (failures=3, errors=2)**: 949 OK, живой тест прилавка прошёл (0 skip), 5 красных все в `tests/test_night_delivery_sync_2026_12_18.py` | **регресс — находка №1** |
| `python3 tools/t5.py validate` | OK | `валидация ядра: OK`, exit 0 | зелёный |
| `python3 tools/t5.py policy` | exit 0 | exit 0; предложение тройки Nier/Ruuj/Qwen (у автора) | зелёный |
| `python3 tools/t5.py fund` | exit 0, cards_total 617 | exit 0, **cards_total 617** — не дрейфовал (fund считает карточки фонда, не слоты партий) | зелёный |

Состав красных пяти (все — последняя партия `counter_batches[-1]` = T5-58-VOLT-2, файл `tests/test_night_delivery_sync_2026_12_18.py`):

1. `TestDeliveryPackageCompleteness.test_latest_counter_batch_has_full_package` (строка 56) — subTest ×2: нет `verdicts.md` и нет `rating-table.md`.
2. `TestDeliveryPackageCompleteness.test_verdicts_template_has_zero_labels` (строка 62) — `FileNotFoundError: batches/T5-58-VOLT-2/verdicts.md`.
3. `TestDeliveryPackageCompleteness.test_rating_table_covers_all_slots` (строка 75) — `FileNotFoundError: batches/T5-58-VOLT-2/rating-table.md`.
4. `TestV2StateMarkerSync.test_counter_note_cites_current_receipt_sha` (строка 116) — `'T5-58-VOLT-2' not found in '17 партий: T5-58 SUBLIMINAL добавлен 2026-12-22 импортом Илона…' : T5-58-VOLT-2 не упомянут в маркере`.

## 2. Находка №1 — доказанный дефект: регресс Stage E (delivery-пакет последней партии + синхронность маркера)

- **Файл+функция**: `V2-STATE.json` (`counter_batches`, `counter_batches_note`), коммит **`faad1e4`** (T5-58-VOLT-2 STAGE E); контракт тестов — `tests/test_night_delivery_sync_2026_12_18.py` (`REQUIRED = (contract.json, gate-report.md, receipt.json, verdicts.md, rating-table.md)` для последней партии, строки 44–56; шаблон без меток, строка 62; покрытие слотов таблицей, строка 75; цитата квитанции, строка 116).
- **Доказательство**:
  - `batches/T5-58-VOLT-2/` содержит 8 артефактов (T5-58-VOLT-2.md, brief.md, concepts.md, contract.json, exp-protocols.md, gate-report.md, receipt.json, traceability.json) — **отсутствуют `verdicts.md` и `rating-table.md`** (эталонный пакет `batches/T5-58/` несёт все 10).
  - `counter_batches_note` = «17 партий: T5-58 SUBLIMINAL добавлен 2026-12-22 …; квитанция T5-58 sha `aca391d1d24e6600`», тогда как последняя партия — T5-58-VOLT-2 с квитанцией sha **`f27c219088b49e7e`** (`batches/T5-58-VOLT-2/receipt.json`; note_mentions=False, note_cites_sha=False).
  - Окно регрессии по истории V2-STATE: `git show 0627db0:V2-STATE.json` → 17 партий (последняя T5-58) — сьют на Stage D зелёный (954 passed, заявлено в коммите); `git show faad1e4:V2-STATE.json` → 18 партий (последняя T5-58-VOLT-2) — Stage E продвинул маркер, **полный сьют после изменения маркера не прогонялся** (в сообщении `faad1e4` прогон сьюта не заявлен; проверены только мост/прилавок). Регресс отправлен на remote.
- **Реальный пример**: `test_latest_counter_batch_has_full_package (batch='T5-58-VOLT-2', file='rating-table.md')` → `AssertionError: False is not true : T5-58-VOLT-2: нет rating-table.md в доставочном пакете`.
- **Последствия**: (а) сьют красный на HEAD remote — контрольный контур ночной смены не замкнут; (б) нарушен канон доставки T5-46…53 (rating-table коммитится в пакет партии до рендер-прохода); (в) у автора нет пустого шаблона вердиктов VOLT-2 — некуда вписывать вердикты будущего рендер-прохода; (г) маркер объявляет себя «единой правдой для tools/run_ui.sh и регресс-тестов», но отстал на одну партию.
- **Минимальный фикс** (карта для стадии 2; **без пересборки партии** — прецедент T5-54, закрыто добавлением артефактов, 6cb66eb):
  1. `rating-table.md` для T5-58-VOLT-2 — штатный генератор таблицы существует: `python3 tools/t5.py law T5-58-VOLT-2` (без `--check-only`; H1-гард отличает read-only прогон от записи — `tools/t5.py:255-263`). Альтернатива при нежелании запускать LAW-запись: производная генерация из contract.json (только чтение generation-входов). Требование теста: строки `| P\d\d |` покрывают ровно 33 слота контракта.
  2. `verdicts.md` — пустой шаблон (0 меток `[x]`), формат эталона `batches/T5-58/verdicts.md`.
  3. `counter_batches_note` — аддитивное обновление: упомянуть T5-58-VOLT-2, процитировать sha `f27c219088b49e7e`, историю T5-58 сохранить (прецедент формата DONE 104).
  4. После изменения маркера — полный сьют (урок Stage E: V2-STATE меняет набор «живых» требований delivery-тестов).
- **Возможная регрессия фикса**: не трогать contract.json/POS/NEG/gate-report (generation-входы + рендер-гейт у автора); advisory-колонка таблицы — текстовый анализ машины, не авторское решение (rating_honesty); манифест-граница Stage A касается только старого `batches/T5-58/` (тесты 8/8 OK, VOLT-2 файлы не закреплены манифестом).
- **Нужен ли авторский выбор**: НЕТ — синхронизация пакета/маркера механическая. Открытые авторские решения VOLT-2 (17 FAIL negBase одного класса / WARN 475>60 / P01 228 слов R42 / рендер-проход §7.1.8) фикс не трогает и не скрывает.

## 3. Находка №2 — доказанный дефект (низкая severity): сортировщик полки UI не терпит суффиксные batch_id

- **Файл+функция**: `shelfOrder` + `SHELF_NUM_RE`, runtime-копия прилавка `.runtime-ui-app/src/lib/t5/store.ts:54-67` (исходник — READ-ONLY снимок `thread5/`, в репозиторий не входит; компаратор применяется в `listSource`, `store.ts:147-154`, отдаётся через `/api/t5/batches`).
- **Доказательство**: `SHELF_NUM_RE = /^(T5|SO)-(\d+)(R)?(?=\.|$)/iu` не матчит `T5-58-VOLT-2.md` (после `\d+` = «58» lookahead `(?=\.|$)` видит «-» → весь матч падает) → fallback `a.localeCompare(b)`, где «-» (U+002D) < «.» (U+002E) → **T5-58-VOLT-2 встаёт перед T5-58**. Факт: `GET /api/t5/batches` → …T5-57, **T5-58-VOLT-2, T5-58**. Каноническая сортировка python `_batch_sort_key` даёт T5-57 < T5-58 < T5-58-VOLT-2 < T5-59 и покрыта регресс-тестом Stage A (`test_batch_id_suffix_2026_12_23.py`, 8/8 OK) — JS-сторона регресс-тестов не получила (Stage A проверял slug/мост «по коду», компаратор полки не затрагивал).
- **Реальный пример**: полка прилавка — карточка «SUBLIMINAL — VOLT 2» отображается выше исходного T5-58 SUBLIMINAL при том, что по канону и по истории T5-58 старше.
- **Последствия**: косметика порядка на полке (визуальный дезордер у автора); данных не портит, «latest»-зависимостей в UI-коде нет (grep `length - 1]` / `at(-1)` / `latest` по `src/app` — пусто); детальные роуты не затронуты (200).
- **Минимальный фикс**: аддитивный оверлей runtime-копии (механизм прецедентов `tools/overlay_sfw_rating.py` / control-room revision — снимок `thread5/` READ ONLY не редактируется): расширить `SHELF_NUM_RE`/`shelfOrder` до терпимости `-SUFFIX`-хвостов с зеркалом python-канона (одинаковый номер → голый раньше суффиксного → суффиксы лексикографически).
- **Возможная регрессия фикса**: сохранить поведение T5-9 < T5-10 < T5-100 и «T5-05R после T5-05» (ma[3]); порядок T5-42-beta < T5-43 не должен измениться.
- **Нужен ли авторский выбор**: нет для самого фикса (механическое зеркало канона), но исполнение — на усмотрение стадии 2 с учётом запрета «UI/runtime без необходимости»: интеграционный дрейф создан schema-расширением Stage A, т.е. необходимость аргументирована; при отказе — задокументировать осознанное отклонение.

## 4. Классификация остальных расхождений канона (ложные тревоги / задокументированный дрейф)

- **Dual-layer WARN 1 шт: T5-55 P32** (`check_dual_layer_carrier` по всем 18 живым контрактам). Канон стадии 1 («0 WARN») писался до T5-55. В `batches/T5-55/gate-report.md` (строка 24) WARN задокументирован дословно: юнит «rope harness frame across her chest over one thin knit underlayer…» — это **намеренный EXP-контраст P31/P32** (RPLUS-206 Rope Frame Carrier: P31 — верёвка одна, контроль; P32 — ровно один тонкий подслой; вопрос эксперимента — «верёвка самостоятельна или подслой становится фактическим прикрытием», учёт оговорки T5-52 P03). WARN здесь — смысл эксперимента, чекер работает честно. **Классификация: не регрессия; канонскую формулировку «0 WARN» читать как «0 неожиданных WARN».**
- **render_observations 198 = 33×6** против канонных на момент 2026-12-17 «165 = 33×5» — дрейф задокументирован (DONE 103: obs 198). Состав по данным: T5-47/48/49/50/52/55. Стабилен, изменений за ночь нет. **Дрейф данных, не дефект.**
- **A_ARCHETYPES = 10** (`core/ab.py:89`): 4 исторических (covering-hands, fabric-traces, tar-hands, underwear-fastening) + 6 Oracle (mesh-knots, harness-straps, latex-second-skin, wet-sheer, slime-strand, waterline) — ровно канон.
- **`main_rplus_advisory`** (`core/policy.py:767`): T5-52 → BELOW_TARGET 2 (канон 2/21); старый T5-58 → NO_RPLUS_MAIN 0 (ожидаемо: все 9 R+ в EXP, MAIN — NICHE SFW/PG-13); T5-58-VOLT-2 → **OK 8** (8 VOLT R+ в MAIN; 2 EXQ R+ вне MAIN_GENRES=(VOLT,NICHE) — расхождение с «10 R+ MAIN по брифу» уже задокументировано в DONE 105 как особый случай §7.1.6, отчётная секция gate-report показывает 10). REPORT-уровень, не гейт.
- **cast-policy `main_rplus_volume`**: soft_target [5,6], REPORT — не гейт — на месте без изменений.
- **V2-STATE**: counter_batches 18 (последние T5-57, T5-58, T5-58-VOLT-2); `rplus_lab.status` содержит ORACLE INTEGRATED + 229 + CANON COLE + canon.json v2026-12-18-cole (тест `test_rplus_lab_marker_mentions_canon_cole` зелёный).
- **Замороженные**: `t5.py build T5-42-beta` → PASS, FAIL 0, WARN 0, sha `6fbd3cf95c9fbb82`; `t5.py build T5-43` → PASS, sha `3f01a2ae8912379f`; FROZEN-гард активен, файлы не перезаписаны, `git status` после сборок пустой.
- **Фикстуры LAB**: techniques 229 · relationships 292 · sources 24 — без дрейфа.
- **Граница старого T5-58**: манифест-тесты Stage A 8/8 OK — старый пакет байт-в-байт, новых файлов нет.
- **Новые вердикты автора**: отсутствуют — каталог upload/ не менялся с VOLT-2-брифа (2026-12-22 21:16); T5-51 verdicts.md — шаблон цел (33 строки, 0 заполненных, 0 меток) — рендер-проход не начат, инжестить нечего.

## 5. Открытые решения автора (не трогать, переносится из DONE 104–108)

17 FAIL negBase одного класса на T5-58-VOLT-2 (NEG-идиома «POS отрицает, NEG запрещает» vs substring-гейт: принять как защитный дубль / снять гарды / переформулировать) · WARN 475 > 60 · P01 POS 228 слов (канон-раса R42 — унаследованное отклонение №2) · рендер-проход VOLT-2 (рендер-гейт §7.1.8, DoD 11/12) · трио Nier/Ruuj/Qwen · 7 решений T5-next (a90f3db) · CI-workflow PAT · рендер-проход T5-51 · CONTEXT-секция при пересоздании payload (F1) · постоянный хостинг прилавка.

## 6. Итог стадии 1

Стек стабилен на всём контуре, кроме одной зоны: **handoff Stage E продвинул маркер последней партии, не доложив delivery-артефакты и не синхронизировав note** (5 красных тестов delivery-sync) — доказанный регресс с готовым минимальным фиксом без пересборки; плюс дрейф JS-компаратора полки к суффиксным ID (косметика). Инженерных правок стадией 1 не выполнено (правило №17) — карта передана стадии 2 (04:05 МСК). Рендеров 0; новых партий 0; PAT нигде не печатался.

SHA основного коммита стадии 1: **`ba86ee9`** (отчёт + DONE 109 одним коммитом; SHA вписан следом — прецедент DONE 105/108), remote HEAD верифицирован ls-remote после push.
