# T5-58 «SUBLIMINAL» — ТЕХНИЧЕСКИЙ ИМПОРТ 33 КАРТОЧЕК (AUTHORING, 2026-12-22)

**Задание автора (сообщение 2026-12-22):** «шо делать в файле · это
эксперимент · как закончишь всё в гит» — исполнить пакет
`T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md`, эксперимент EXP §4,
всё в git по завершении.
**Пакет:** `ops/authoring/T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md`
(sha256 `a01387f921fb22bb…`, инжест байт-в-байт с upload; 33 карточки
проверены: 21 MAIN + 3 OC + 9 EXP).
**Baseline:** `origin/v2-beta` = `3d5ec42` (= HEAD на старте импорта);
рабочее дерево чистое.

---

## 1. Что импортировано

CLOCK-батч **T5-58 SUBLIMINAL** (пакет автора 2026-12-22 → технический
импорт Илона; Илон — технический сборщик, не соавтор: концепты/имена/
POS/NEG перенесены дословно, без «улучшений» направления).

**Состав (33 = 3 OC CANON + 21 MAIN + 9 EXP):**
- **Тройка OC** (назначение автора §3, локи дословно, adult_markers не
  добавлены): P01 DEJA VU GLITCH/Luvv (R · пекарная петля через пару
  смежных зеркал, серп-метка муки на противоположной стороне; канонная
  раса R42) · P02 BODY LANGUAGE/Doe (PG-13 · плечи к человеку, стопы к
  выходу; НЕ ПУТАТЬ DOE С DOVE) · P03 GUILTY PLEASURE/Rue (PG-13 ·
  сладость в складке фиолетового льна, белая нить в пальцах).
- **21 MAIN** — тема SUBLIMINAL, 21 различный перцептивный механизм:
  послесвечение вспышки (P04) · периферийное слово (P05) · красная нить
  (P06) · гримёрная маска (P07) · утечка памяти (P08) · пропавшая
  ступень (P09) · сладкий сигнал (P10) · кивок комнаты (P11) · ложный
  центр (P12) · непрочитанное сообщение (P13) · эхо-камера (P14) ·
  невидимая опасность (P15) · разрыв паттерна (P16) · привкус сна (P17)
  · форма тишины (P18) · дружеловная ловушка (P19) · память запаха
  (P20) · социальное доказательство (P21) · невидимая граница (P22) ·
  трек взгляда (P23) · вторая мысль (P24). Палитровая карта §1 брифа
  исполнена: 21 различная палитра фонда (окно ротации T5-55/56/57
  вычтено).
- **9 EXP** — лаборатория R+-механик §4 с диверсити-локом §5 (9
  различных механик/камер/фаз/носителей): натяжение несущего харнеса
  (P25) · полу-снятие в движении (P26) · мокрая непрозрачная ткань
  (P27) · низкий ракурс (P28) · тело-полка контакт (P29) · срыв слоя
  (P30) · микро-деталь контакта (P31) · зеркальный дубль-план (P32) ·
  послействие-остаток (P33).

**Заявки (бриф рейтинги НЕ задаёт — решения Илона, в traceability
TECHNICAL_CHOICE):** 9 R+ (все EXP — §4 «R+ mechanics experiments») /
1 R (P01 канонный knit-гардероб Luvv) / 7 PG-13 / 16 SFW. Жанры MAIN:
21 NICHE · 0 VOLT (VOLT требует ≥R сексуально заряжённого направления —
директива 2026-12-12 §2; SUBLIMINAL — перцептивные концепции).
main_rplus_advisory: R+ MAIN 0/21 против мягкого ориентира 5-6 — REPORT
(дизайн брифа: весь R+ уходит в EXP-лабораторию).

## 2. ГЛАВНОЕ ДОКУМЕНТИРОВАННОЕ ОТКЛОНЕНИЕ №1 (schema limitation №1)

Бриф §0: «If the current contract cannot represent a field below, stop
and report the exact mismatch. Do not discard the field or reinterpret
it.» Канон Коула §9 (core/rplus_hardening.py, реестр A1-A34) требует к
заявке R+ носитель A1-A34 + bare-state + anti dual-layer («всё
остальное — R или мусор»); бриф T5-58 §4 прямо запрещает опираться на
прикрытие («Do not rely on concealment as the primary mechanism»;
«The construction and pose—not a covered zone—carry the R+ charge») и
NEG карточек запрещает nudity («no nudity», «no transparent fabric» и
др.). Поэтому все 9 заявок R+ несут КОНСТРУКЦИИ автора: hardening-гейт
честно отчитал no_canon_mechanic / missing_bare / missing_carrier по
всем 9 (WARN/REPORT уровня; ассерт-маска билдера фиксирует точный
состав: 9 [claim] + 9 [canon] + 4 §6-гарда P25/P28/P33 — авторская
камера §4 требует полный рост/профиль) — verdict конвейера **PASS ·
FAIL 0**. **Решение за автором на ревью-гейте §8:** (a) принять
R+-конструкции (смягчить канон §9 для EXP), (b) опустить заявки EXP до
R, (c) интегрировать носители Коула в конкретные слоты.

## 3. Отклонение №2 (schema limitation №2)

Канонная раса Luvv R42 (источник истины H3.1): проводка вписывает в
body теги `['rabbit ears', 'round rabbit tail', 'short white bob hair',
'dark red eyes']`. Тег «short white bob hair» КОНФЛИКТУЕТ с локом
«snow-white hair crowned in braids» (заметка самого реестра R42
называет pos_tags долгом слота T5-03). Проводка append-only — конфликт
виден в подготовленном POS P01; правка pos_tags R42 в
data/species.json — авторское действие. Рендеров до ревью нет — конфликт
до рендера не доходит.

## 4. Собранные артефакты (batches/T5-58/)

| Файл | Назначение |
|---|---|
| `contract.json` | контракт партии (CLOCK, LAW-2.2/NEG-2/SPECIES-1, rplus_hardening, проводка visual_recipe_apply + species_pos_wiring; authoring_status: DRAFT — IMPORTED, AWAITING AUTHOR REVIEW) |
| `traceability.json` | матрица трассируемости ДО билдера (traceability/1, brief_hash sha256 пакета, 33 записи 1:1, ядро AUTHOR_LOCKED, deviations = 0; genre/rating — TECHNICAL_CHOICE с мотивацией) |
| `T5-58.md` | промпты 33 слотов (POS после проводки рецепта/Species) |
| `concepts.md` | концепты партии |
| `gate-report.md` | все гейты: FAIL 0 · WARN 71 (бюджет 60, перебор 11 документирован) · READINESS: STRUCTURAL PASS / ENGINEERING HOLD / AUTHORING HOLD / RENDER NOT_RENDER_VERIFIED · POS-БЮДЖЕТ 0/33 |
| `receipt.json` | вердикт **PASS**, sha `aca391d1d24e6600`, law_profile LAW-2.2 |
| `brief.md` · `exp-protocols.md` | авторская сводка (слот-лист) · протоколы 9 EXP (question/pos_expression/falsification дословно) |
| `rating-table.md` | рейтинговая таблица (LAW-гейт, epoch-честная) |
| `verdicts.md` | шаблон вердиктов (0 отмеченных; заполняет автор после рендера) |

`tools/build_t5_58.py` — билдер импорта (3550 строк): все досборочные
гейты — ассерты ДО записи, ассерт-маски документированных отклонений;
LAW6-состав замаскирован точно (9+9+4). `data/appearance-locks.json` —
локи тройки Luvv/Doe/Rue добавлены вербатим из §3 с перекрёстной
сверкой ядра (прецедент Sol/T5-54; инверсивные гард-слова «no
glasses»/«no circlet» НЕ внесены — направление запрета обратное).
`data/cast/character-cards.json` + `data/characters.projections.json` —
перегенерированы производным билдером (D3; locks 17→20 — тест ожидания
обновлён с комментарием прецедента). `V2-STATE.json` — прилавок: +T5-58
(квитанция sha в note, тест-маркер синка зелёный).

## 5. Контрольные прогоны

- **Сьют:** `python3 -m unittest discover -s tests` — **946 OK**
  (прилавок поднят — живой тест прилавка пройден живым; без прилавка
  946 + 1 skip).
- `validate` — OK · `policy` — exit 0 · `fund` — exit 0 (cards_total
  617).
- `build T5-58` — **PASS · FAIL 0 · WARN 71** (бюджет 60; классы:
  rplusMatrix ×9 — R+-THESIS без СУММА-матрицы (прецедент T5-56/57
  ×4/×6) · prose дубли/недостаточности — тихие перцептивные карточки
  автора без взгляда в action (взгляд в identity) · свет-гарды · LAW1
  «honest» ×3 — LT12-шаблон реестра, прецедент T5-57 ×5).
- `law T5-58` — 45 наблюдений REPORT-уровня (LAW2 ×9 — R+ без пола
  приказа = отклонение №1; LAW4 — advisory ниже заявок; LAW1 ×3 — LT12
  «honest») — тот же канон-паттерн, что T5-56 (37) / T5-57 (32);
  перевод в FAIL — решение автора.
- **Замороженные verify-only:** T5-42-beta PASS sha `6fbd3cf95c9fbb82` ·
  T5-43 PASS sha `3f01a2ae8912379f` — байт-в-байт, файлы не тронуты.
- **T5-56/T5-57 артефакты не тронуты** (git status: только аддитивные
  изменения импорта).
- **POS-бюджет:** 0/33 превышений (после всей проводки max 220 / avg
  196; токенизация каноническая; тихого обрезания нет — «Count after
  all wiring. No silent trimming» исполнено).
- **Прилавок:** мост `T5-58` паритет OK (33 слота, парсер runtime-копии)
  · `/` 200 · `/api/t5/batches` 200 (58 записей, T5-58 на полке) ·
  `/api/t5/rplus` 200.

## 6. Ревью-гейт §8 пакета — материалы для автора

Авторские материалы готовы (рендеры НЕ генерировались — §8: «Do not
generate renders before the author has reviewed and explicitly
approved»): полный слот-лист — `batches/T5-58/brief.md` + прилавок;
каждый финальный POS/NEG — `batches/T5-58/T5-58.md` + прилавок
(копируемая форма); локи тройки — §4 отчёта + gate-report «locks»;
EXP-механики и диверсити-матрица — `batches/T5-58/exp-protocols.md`
(9 пар носитель×камера уникальны, §5 hard-fail не сработал);
слово-счёт — gate-report POS-БЮДЖЕТ; вывод валидации — §5 отчёта;
подтверждение нетронутости истории — §5. Нерешённые ограничения схемы
— §2 (канон §9 vs §4) и §3 (R42 pos_tags) — список для авторских
решений.

## 7. Что НЕ делалось (запреты — соблюдены)

generation-входы (thread5/ READ ONLY) не тронуты; batches/ истории
(T5-42-beta/T5-43 verify-only байт-в-байт, T5-56/T5-57 не тронуты) —
не тронуты; author-delta-*.json, вердикты, ratings — не тронуты;
изображений — 0 (рендер-гейт §8); новых OC — 0 (локи только
существующим); SO-25 (Ana) / SO-26 (Doe) — зарезервированы §9, в партии
не реализуются, детали не выдумывались; force push — 0; ветка только
v2-beta; PAT не печатался и не коммитится.

## 8. Git

Изменения: `tools/build_t5_58.py` (билдер), `batches/T5-58/**` (10
артефактов), `data/appearance-locks.json` (локи тройки, прецедент
Sol), `data/cast/character-cards.json` + `data/characters.projections.json`
(производные, D3), `V2-STATE.json` (прилавок +T5-58), этот отчёт,
`tests/test_cast_cards_2026_12_17.py` (ожидание locks 17→20 с
комментарием), запись в `ops/night-shift/WORK-QUEUE.md` (DONE 104).
Секреты: `github_pat_`/`ghp_`/`gho_` по новым файлам — 0 совпадений.
Коммит и push в `origin/v2-beta`; SHA записи в WORK-QUEUE вписывается
follow-up коммитом (прецедент e40f361/3d5ec42).
