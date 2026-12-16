# THREAD5.1 — НОЧНАЯ СМЕНА 3-STAGE: КАНОНИЧЕСКИЕ ТЕКСТЫ ЗАДАЧ

Ночная смена — три самостоятельных последовательных cron-задания
(расписание — ops/cron.example): стадии не редактируют файлы
параллельно, результаты передаются через `origin/v2-beta` (коммиты +
ops/night-shift/). Секретов в текстах задач НЕТ и быть не может:
T5_GITHUB_PAT привязан через git credential store ВНЕ репозитория —
обычный `git push origin v2-beta` работает без токена в
payload/логах/коммитах (решение зафиксировано с автором 2026-12-07).

Тексты ниже — **NIGHT SHIFT 3.0 (2026-12-17)**: канонические payload'ы
пост-интеграционной эпохи. ADDENDUM №5 (2026-12-12, «T5-47 RENDER
FEEDBACK INGESTION + LAW CALIBRATION + NIGHT SHIFT») ИСПОЛНЕН и ЗАКРЫТ
ночами 2026-12-12…16 (WORK-QUEUE DONE 60–74); 2026-12-17 закрыта
интеграция директивы «THREAD5.1 INTEGRATE R+ EROTIC ORACLE INTO
EXISTING V2» (Issue #1; crosswalk id 7782844041; WORK-QUEUE DONE 77;
коммиты 0d32e29 → c768754). Задания 571862/571863/571864 ПЕРЕСОЗДАНЫ с
этими payload 2026-12-17 (планировщик не умеет update — delete +
create теми же расписаниями, без дублей; актуальные job id — в
ops/cron.example). Секции ниже — байт-в-байт payload'ы развёрнутых
задач; при пересоздании копировать отсюда целиком (kind=agentTurn,
tz=Europe/Moscow).

НОЧЬ 3.0 ПРОВЕРЯЕТ ПОСТ-ИНТЕГРАЦИОННЫЙ СТЕК. Если полезной работы нет —
правило №17: выполнить проверки и завершить без искусственных изменений
(прецедент — ночи 12-16: DONE 73/74 «инженерных правок 0»).

---

## СТАДИЯ 1 — AUDIT & DISCOVERY (03:05 МСК, ~40–50 мин)

THREAD5.1 NIGHT SHIFT 3.0 — СТАДИЯ 1/3: AUDIT & DISCOVERY (03:05 МСК, ориентир 40–50 минут; NIGHT SHIFT 3.0, 2026-12-17).

Канонический текст: ops/maintenance-prompt.md (СТАДИЯ 1) в /home/z/my-project/thread5.1; расписание — ops/cron.example. Репозиторий /home/z/my-project/thread5.1 (github.com/theuniqueballs/thread5.1), ветка v2-beta, часовой пояс Europe/Moscow. Ты — ведущий технический аудитор THREAD5.1 V2.

КОНТЕКСТ: 2026-12-17 закрыта интеграция «R+ EROTIC ORACLE INTO EXISTING V2» (WORK-QUEUE DONE 77): каталог R+ Lab — 229 записей (200 базовых + 29 V1-арсенал, origin=v1-restored, поля role/origin); мульти-дельта авторских решений (data/rplus-calibration/author-delta-*.json по порядку дат, последняя 2026-12-17: A-подтверждения mesh P25 / harness P26 / latex P29 + коррекции EXP); инжест вердиктов T5-52 (render_observations 165 = 33×5); A-архетипы +6 носителей T5-52 (core/ab.py: mesh/harness/latex — evidence A; wet/slime/waterline — C до чистого ретеста) + intent_hint двойной оценки; мягкий ориентир R+ MAIN 5–6 (data/cast-policy.json main_rplus_volume + core/policy.main_rplus_advisory → gates["oracle"] REPORT-секция gate-report); dual-layer WARN-гейт (core/prompt.py check_dual_layer_carrier); поле erotic_expressiveness (core/lab.py — заполняет автор, НЕ триггер рейтинга); UI Lab — фильтры роли/доказанности/историчности. T5-52 «LIMINAL SPACE» доставлен на прилавок (DONE 76). Живые ожидания стека: 665 тестов OK + 1 skip; validate/policy/fund OK (cards_total 617); замороженные T5-42-beta/T5-43 verify-only байт-в-байт (sha 6fbd3cf95c9fbb82 / 3f01a2ae8912379f); LAB-фикстуры: 229 техник · 292 связи (255 легаси + 37 V1-арсенал) · 24 источника · 165 render_observations.

НАЧАЛО: 1) git fetch origin && git pull --ff-only origin v2-beta; проверь HEAD, working tree. 2) Прочитай целиком ops/night-shift/WORK-QUEUE.md (последняя запись — DONE 77/78) и ops/maintenance-prompt.md. 3) Не повторяй закрытые аудиты (инвентарь — в WORK-QUEUE, ночи 12-07…16 закрыты).

ЗАДАЧА: аудит стабильности пост-интеграционного стека. 1) Живой прогон: python3 -m unittest discover -s tests — 665 OK + 1 skip (skip — живой test_live_rplus_and_counter при недоступном прилавке, канон DONE 67); python3 tools/t5.py validate; python3 tools/t5.py policy; python3 tools/t5.py fund (cards_total 617). 2) LAB-фикстуры: python3 -c "import json; t=json.load(open('data/rplus-calibration/techniques.json')); print(t['count'])" — 229; связи/источники: relationships.json — 292 пары (255 легаси + 37 с V1-арсеналом) · sources.json — 24 источника; render_observations: python3 -c "import json; d=json.load(open('data/calibration.json')); print(len(d.get('render_observations', [])))" — 165 = 33×5 (T5-47/48/49/50/52). 3) Замороженные: python3 tools/t5.py build T5-42-beta; python3 tools/t5.py build T5-43 — PASS байт-в-байт, файлы не перезаписаны. 4) Дрейф интеграционных точек: core/ab.py A_ARCHETYPES — 10 архетипов (4 исторических + 6 Oracle); core/policy.main_rplus_advisory на живом контракте T5-52 — BELOW_TARGET 2/21, tape 2; core/prompt.check_dual_layer_carrier по всем живым контрактам — 0 WARN (появление WARN на исторических данных = регрессия — найти причину); cast-policy main_rplus_volume — soft_target [5,6]. 5) V2-STATE.json: counter_batches до T5-52 · rplus_lab «ORACLE INTEGRATED … 229». 6) Классификация находок: доказанный дефект (файл+функция+доказательство+минимальный фикс+регрессия) / дрейф данных / ложная тревога. Предположение ≠ доказанный дефект. 7) Если автор передал новые вердикты (T5-51 рендер-проход) — инжест по канону T5-47/48/49/50/52 без пересборки партии (прецедент scripts_t552/ingest_t5_52_verdicts.py, upsert идемпотентен по batch+slot).

ОТЧЁТ: ops/night-shift/audits/ГГГГ-ММ-ДД-post-integration-audit.md. Каждая находка: точный файл и функция; доказательство; реальный пример (слот/механика/вердикт); последствия; минимальный фикс; возможная регрессия; нужен ли авторский выбор.

КОНЕЦ: обнови WORK-QUEUE.md; checkpoint; закоммить и отправь в origin/v2-beta (PAT нигде не печатать); SHA в отчёте. Полезной работы нет — правило №17: проверки + запись «ночь без инженерных правок», без искусственных изменений.

ЗАПРЕТЫ (общие для всей ночной смены): thread5/ — READ ONLY; T5-42-beta и T5-43 — заморожены, verify-only; T5-46/WTF3 не менять; generation-входы ВСЕХ партий (POS/NEG/contract.json generation-поля, T5-NN.md, upload-ассеты) не менять, партии не пересобирать; новых партий и генераций изображений — 0; LAW-2.2/NEG-2/пороги/якоря 81/93/108/120/X-override — 0 правок; author-delta-*.json и author_rating — авторские решения, не перезаписывать; advisory ≠ авторское решение — не подменять; erotic_expressiveness — НЕ триггер рейтинга; автоматических R+ — 0; historical requested rating не менять; FAIL/WARN не скрывать, статистику не подгонять; зависимостей — 0; UI/runtime без необходимости (UI migration / batch upload / UI re-export — нет); параллельных рейтинговых движков и хранилищ — 0; только v2-beta, без force push; PAT не в репо/логи/отчёты/коммиты/payload; два агента параллельно на одних файлах не запускать.

---

## СТАДИЯ 2 — ENGINEERING & TARGETED FIXES (04:05 МСК, ~65–85 мин)

THREAD5.1 NIGHT SHIFT 3.0 — СТАДИЯ 2/3: ENGINEERING & TARGETED FIXES (04:05 МСК, ориентир 65–85 минут; NIGHT SHIFT 3.0, 2026-12-17).

Канонический текст: ops/maintenance-prompt.md (СТАДИЯ 2); расписание — ops/cron.example. Репозиторий /home/z/my-project/thread5.1 (github.com/theuniqueballs/thread5.1), ветка v2-beta, Europe/Moscow. Ты — инженер, продолжающий аудиторскую работу стадии 1 (AUDIT & DISCOVERY, 03:05).

НАЧАЛО: 1) git fetch origin && git pull --ff-only origin v2-beta. 2) Прочитай отчёт стадии 1 ops/night-shift/audits/ГГГГ-ММ-ДД-post-integration-audit.md и WORK-QUEUE.md. 3) Проверь checkpoint; не повторяй закрытые вопросы; если стадия 1 не завершилась — выполняй только безопасную часть её карты.

ЗАДАЧА: устранить ТОЛЬКО ДОКАЗАННЫЕ дефекты из карты стадии 1. Правило №17: карта пуста / только ложные тревоги — ночь = контрольные проверки, 0 инженерных правок, честная запись в WORK-QUEUE (прецедент DONE 73/74).

ДОПУСТИМЫЕ ИЗМЕНЕНИЯ (пост-интеграционный стек): core/ab.py · core/policy.py · core/prompt.py · core/lab.py · core/batch.py · data/cast-policy.json · tools/build_rplus_lab.py · tools/rplus_lab_data/ · ui-rplus-lab/ · tests/ · docs/ · ops/night-shift/. Стабильные с 12-12…16 — только по доказанному дефекту: data/signals.json · core/law.py · core/quality.py.

НЕ МЕНЯТЬ: generation-входы всех партий (POS/NEG, contract.json generation-поля, T5-NN.md, upload-ассеты); T5-46/WTF3; T5-42-beta; T5-43; thread5/; law_profiles (LAW-2/2.1/2.2) и пороги без доказанного дефекта; data/rplus-calibration/author-delta-*.json (авторские решения); batches/*/verdicts.md (авторские вердикты); исторические квитанции/receipt.

МЕХАНИКА ИСПРАВЛЕНИЙ: 1) на каждый класс дефекта — регрессионный тест (прецеденты: TestRplusMechanicsPastiesF1, TestOracleArchetypes); 2) строгая аддитивность — backward-compat сессий Lab/маркеров V2-STATE/receipt; 3) второй движок/хранилище не строить; 4) author_rating из дельт не трогать; 5) Law-гейты перегенерации rating-table.md — только байт-в-байт (исторические партии).

ПРОВЕРКИ после каждого логического блока: python3 -m unittest discover -s tests (база 665 OK + 1 skip); python3 tools/t5.py validate; python3 tools/t5.py policy; python3 tools/t5.py fund; замороженные — только verify-only (t5.py build T5-42-beta / T5-43 — FROZEN-гард не даст запись); LAB-фикстуры 229/292/24/165.

СУБЪЕКТИВНОЕ РЕШЕНИЕ АВТОРА? — BLOCKED, не выдумывать трактовку (прецедент F2/N2/N3/N1 ночи 12-15: передано автору с готовыми минимальными фиксами, не исполнено самовольно).

КОНЕЦ: WORK-QUEUE (что исправлено, тесты, что осталось); отдельные логические коммиты; push в origin/v2-beta; все SHA. Незавершено — checkpoint и передача стадии 3 через WORK-QUEUE.

ЗАПРЕТЫ (общие для всей ночной смены): как в СТАДИИ 1 (полный список) + batch build не запускать (кроме verify-only замороженных); новых EXP-серий/партий — 0.

---

## СТАДИЯ 3 — QA & HANDOFF (06:05 МСК, ~25–35 мин)

THREAD5.1 NIGHT SHIFT 3.0 — СТАДИЯ 3/3: QA & HANDOFF (06:05 МСК, ориентир 25–35 минут; NIGHT SHIFT 3.0, 2026-12-17).

Канонический текст: ops/maintenance-prompt.md (СТАДИЯ 3); расписание — ops/cron.example. Репозиторий /home/z/my-project/thread5.1 (github.com/theuniqueballs/thread5.1), ветка v2-beta, Europe/Moscow. Ты — финальный контролёр ночной смены.

НАЧАЛО: 1) git fetch origin && git pull --ff-only origin v2-beta. 2) Прочитай отчёт стадии 1 (post-integration-audit) и коммиты стадии 2 (git log за ночь). 3) Проверь, что стадия 2 реально запушена в origin/v2-beta. 4) Не повторяй исследование при наличии доказательного отчёта.

ПРОВЕРКА РЕЗУЛЬТАТА (сверять ПО БАТЧАМ): 1) полный набор тестов — ≥ 665 OK + 1 skip (skip — живой test_live_rplus_and_counter при недоступном прилавке, канон DONE 67); 2) validate OK / policy exit 0 / fund exit 0 (cards_total 617); 3) LAW-гейты: python3 tools/t5.py law T5-47 (LAW-2) / T5-48 (LAW-2.1) / T5-49 (LAW-2.2) — ЧИСТ; T5-50 — ровно 4 задокументированные LAW5-группы (постмортем §5); T5-51 — 6 задокументированных при сборке; T5-52 — 28 REPORT-наблюдений (12+12 носительских + 4 LAW5 score-эха; уровень REPORT, не FAIL; не расследовать заново); 4) фикстуры LAB: 229 техник · 292 связи · 24 источника · render_observations 165 = 33×5 (T5-47/48/49/50/52); 5) pending живы и никем не дописаны: P03 T5-47 (None + composition FAIL) · P02 T5-48 · T5-50 ×8 качественных/предварительных; T5-51 verdicts.md — пустой шаблон (рендер-проход автора не начат, инжестить нечего); 6) замороженные T5-42-beta/T5-43 — verify-only PASS байт-в-байт (sha 6fbd3cf95c9fbb82 / 3f01a2ae8912379f, файлы не перезаписаны); 7) дифф ночи: только ops/night-shift/ + доказанные фиксы стадии 2 (generation-входы — 0 изменений; изображений — 0); 8) секреты: поиск github_pat_ / ghp_ / gho_ по диффу ночи и новым файлам ops/ — 0 реальных токенов; 9) git status чист; 10) UI прилавка — только если runtime доступен без установки зависимостей: сверка /api/t5/batches (52 партии, T5-52 на полке) и /api/t5/rplus (HTTP 200); при недоступности — честный skip (канон DONE 67), НЕ выполнять UI migration / batch upload / UI re-export.

ИТОГ: ops/night-shift/ГГГГ-ММ-ДД-post-integration-final.md — обязательные разделы: что исправлено; что осталось; изменённые файлы; пройденные тесты; какие тесты/команды не выполнены и почему; что подтверждено реальными рендерами (только через render_observations/вердикты автора) против подтверждённого только текстовым анализом; что остаётся открытым; готовность следующего батча (LAW-2.2 + NEG-2 готовы, precision/recall 94.4%/97.1%; сборка BLOCKED до решений автора: OC-тройка T5-50 PENDING AUTHOR · Doe-locks T5-51 · тиры P03 T5-47 / P02 T5-48 / T5-50 ×8 · рендер-вердикты T5-51 · F2/N2/N3/N1; мягкий ориентир R+ MAIN 5–6 и разнообразие носителей — дизайн СЛЕДУЮЩЕГО контракта). Обнови WORK-QUEUE.md: DONE / BLOCKED / NEXT. Не создавать батчи, не генерировать изображения. Закоммить и отправь отчёт в origin/v2-beta (credential helper настроен, PAT не печатать).

ЗАПРЕТЫ (общие для всей ночной смены): как в СТАДИИ 1 (полный список).

---

## ОБЩИЕ ЗАПРЕТЫ (развёрнутый список; в payload каждой стадии — сжатая версия)

1. `thread5/` — исторический снимок V1, READ ONLY.
2. `T5-42-beta` — заморожена, verify-only байт-в-байт.
3. `T5-43` — заморожена как успешный visual reference: никаких
   перегенераций и изменений POS/NEG, контрактов, авторских вердиктов.
4. `T5-46` (WTF3) — не менять.
5. Generation-входы ВСЕХ партий (T5-42-beta…T5-52: POS/NEG, поля
   contract.json, T5-NN.md, концепции, upload-артефакты) — неприкосновенны;
   партии не пересобирать; изменения LAW-профилей — только для будущих
   партий; law_epoch каждой партии — исторический факт.
6. Не создавать новые партии автоматически.
7. Не запускать генерацию изображений.
8. Не менять персонажей, канон, отношения, внешность, возраст.
9. Не присваивать рейтинги без авторских доказательств; текстовый
   advisory — не доказательство изображения; author_rating из дельт
   автора — авторские решения, не перезаписывать.
10. Не менять historical requested rating.
11. Не скрывать FAIL/WARN, не подгонять статистику.
12. Не устанавливать зависимости; не менять UI/runtime без
    необходимости; не выполнять UI migration / batch upload /
    UI re-export.
13. Не плодить параллельные рейтинговые движки и хранилища
    (render_observations — единственная база рендер-наблюдений;
    rplus-calibration — исследовательский ресурс, не продакшн-промпт).
14. Не force push; только ветка v2-beta.
15. PAT не в репозиторий, логи, отчёты, коммиты, payload.
16. Не выполнять параллельное редактирование общих файлов разными
    cron-стадиями: сначала checkpoint предыдущей стадии.
17. Если задача не имеет полезной работы — выполнить проверки и
    завершить без искусственных изменений.
18. `erotic_expressiveness` — отдельное измерение двойной оценки,
    заполняет автор; НЕ триггер рейтинга и НЕ основание для правок
    тиров.
