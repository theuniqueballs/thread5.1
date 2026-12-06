#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THREAD 5 — машинные гейты печи (аудит 2026-10-28, 8.2.1–8.2.6 + аудит 2026-10-31, рек. 1–4).

Проверяет СОГЛАСОВАННОСТЬ текста батча и физику заявок. Не пишет промпты,
не заменяет вердикт автора (LAWS §9: единственный законодатель — вердикт).

v1.2.0 (внешний аудит 2026-10-31, F1–F8): claim-exists, поиск заявки без
порядка слов, POS-флоры, реестровые коды, каст кинов, межбатчевый
копипаст, формат строки слота.
v1.3.0 (вердикт T5-08, 2026-10-31): claim-exists эскалирован до FAIL,
POS-бюджет снят (pos.unlimited). v1.4.0 (вердикт T5-09, 2026-11-01):
oc-class-floor — OC-промпты класса EXQUISITE не ниже (FAIL с T5-10).
v1.5.0 (директива автора 2026-11-01, рендер Hana для закрепления):
char-spec — POS каждого слота несёт идентичность ЯВНО (цвет волос /
цвет глаз / кожа / тело, specs/hair-eye-library.json + стемы gates.json);
пропущенный параметр = импровизация рендерера (урок T5-09 P26/P31:
POS без единого тега волос). FAIL с T5-10, исторические партии — WARN-эра;
⚗ НЕ освобождает (идентичность — не предмет эксперимента).
v1.6.0 (ревизия 2026-11-01, docs/THREAD5-REVIEW-2026-11-01.md, слой
«Сразу»): (1.1) NEG-линтер видит якорные стили «X gone / X intact /
X off / X on / X visible» — stem-сверка с POS, паразит без референса —
WARN, намеренный — [NEG-ANCHOR]; (1.2) контргейт header-contract —
отсутствующая декларация шапки (спред/EXP-оверлей/окно/каст/HEAT) =
WARN «проверка пропущена»: молчание шумит; (1.7) спред и каст фильтруют
OC по тегу/имени в скобках (is_oc_slot), не по жанру — миграция
ocClassGate на T5-10 не ломает подсчёты; (1.8) канон-вербатим ОС
(oc-canon.json) выведен из копипаст-WARN, исключения видны в квитанции
(canonExempt). Спеки валидируются tools/validate.py ДО гейтов (1.3);
pre-commit: untracked-квитанции блокируют коммит, special/SO-батчи под
замком, setup.sh ставит хук (1.11).
v1.7.0 (директива роста автора 2026-11-01, чат, «десять инициатив»):
(идея 2) header-contract несёт applyFrom на ключе — декларации
«ГИПОТЕЗА ДВИЖКА» и «ХОДЫ» обязательны с T5-10 (SO-кометы вне —
короткая орбита, движка нет); (идея 3) movesGate — декларация ходов
против specs/moves-ledger.json: M-id вне реестра / отставленный →
WARN, ход в 3 сданных батчах подряд → WARN «износ хода» (standing
не считает износ; отставка — только вердиктом); (идея 1) storyCardsGate —
батч ≥10 без batches/T5-NN/stories.md → WARN «бюджет мысли не
проверяем пост-фактум» (пилот story-cards T5-10).
v1.7.1 (заказ T5-10, чат автора 2026-11-01, вечер): IP-блок темы
расширен (no man's sky / hello games) по образцу T5-09; прямая
директива автора — слова witch/witches и тема-лексика ведьм НЕ БАНИТЬ
(никаких флоров/NEG на тему-слова). Данные-only изменение, гейты
не тронуты — дельта к v1.7.0 ожидается +0.

v1.8.0 (вердикт-директива автора 2026-11-03, «чистка негатива» + формат):
negHygiene — NEG v3 против «горохострелов»: изъятые классы (гениталии,
возраст-стек, solo-хвосты) в NEG ≥T5-12 — WARN; приборных юнитов >2 —
WARN (база держит candle/lamp); цветовые гарды волос — только canon-lock
ОС и ≤2 юнита; семантических гардов > negBase.perSlotGuardsMax — WARN
(«как на войну собрался»); условные гарды (2girls/see-through/wet
clothes) без референса в POS — WARN. formatGate — POS ≥4 семантических
строк (не башенка; строка ≤140 знаков), NEG ≤3 строк: пустые строки не
считаются, WARN с applyFrom 12. Исторические партии не переписываются.

v1.9.0 (вердикт T5-13, чат автора 2026-11-05: «верни в негатив тег loli»):
negBase v3.1 — age-stack-кластер (young girl, immature body, oversized
head, loli, shota) возвращён в NEG всегда (safety-пол; изъятый в v3
класс удалён из removedClasses — WARN за его присутствие снят, absence
в NEG ≥T5-12 теперь проверяется как всегда-юниты). formatGate —
maxLineChars 140 → 200 (первая NEG-строка несёт safety-пол; закон
«башенки» не отменён: POS ≥4 строк, NEG ≤3 строк). Данные-only,
код не тронут — поведение меняют только gates.json.

v1.10.0 (rating-repair 2026-11-13, применён аплоад автора
v1.10.1 (T5-22 «COLD STOCK», 2026-11-14): IP-флор темы расширен (altered carbon / cortical stack / dhf / needlecast) — тема живёт правилами кадра; перегрев R+ с T5-22 = FAIL (8.6-эра).
«T5-YODAYO-RATING-REPAIR-MERGED», Cole/Grok §1/§4/§12, + razbor
2026-11-13 урок В24): corridorAudit — fact ≠ label. R+ бейдж легален
только при коридоре A|B|A+B, объявленном полем «Corridor:» в теле слота;
R+ без поля или с «Corridor: —» = ложный бейдж → WARN (закон 8.6:
новый аудит стартует в WARN; FAIL — по решению вердикта). Счётчик
fact_R+ (коридор A|B|A+B) идёт в квитанцию рядом с label_R+. applyFrom
20; R/PG-13 слоты поле могут не нести. Парсер слота читает Corridor:
аналогично Channel:.

v1.11.0 (вердикт T5-23, постмортем рейтинга): claimPhysics — коридор =
физика в POS, не поле. R+ с Corridor A/B обязан нести в POS токены
объекта-прикрытия (A), геометрии позы/камеры (B) и класс раскрытия;
нарушение = WARN «бейдж само-сертифицирован» (В31). applyFrom 24.
Словари токенов — specs/gates.json claimPhysics.

v1.12.0 (поручение автора 2026-11-16 «Y-позы вместо поз и положений камеры»
+ «разительно баффнуть промпт-составляющую» + уборка по T5-23):
(1) yCardGate — Y-first (camera.json 1.13.0 y_assembly): R+ слот обязан
нести Y-card; слот с картой обязан нести токены паттерна в POS
(stem-сверка с camera.json); дубль карты в батче — WARN; счётчики
y_cards идут в квитанцию. Парсер слота читает Y-card: и Y## в шапке.
(2) claimPhysics расширен на спред R (applyToR: R-бейдж без класса
раскрытия exposure_r — WARN; постмортем T5-23 п.5). (3) conceptFlag —
R+ слот с концептом-визиткой (поклон/реверанс/витрина/волна) без
физики заявки — WARN «концепт несовместим с тиром, флаг автору»
(постмортем §4.3). (4) negDressGuards — гарды одетости в R+-слотах
(кроме X-доставки) — WARN (постмортем §4.4). (5) detailsGate — В32
«детали — постоянный слой»: каждый мейн/EXP несёт ≥2 фишечки-ФОРМЫ в
POS — WARN (поручение автора T5-23: «больше деталей… серёжки,
татуировочки, узоры…»).

v1.14.0 (акт 2 вердикта T5-24, приказ Б «доктрину переписать так, чтобы
в промптах она железобетонно печаталась как клеймо и была мега-важной
его составляющей»): yStampGate — клеймо = паспорт слота. Слот с Y-картой
обязан печатать в POS строку-клеймо (строка 3 PROSE PLUS, после
claim-строки, до деталей): «Y-STAMP: Y{NN} «класс» × поза карты 1:1 ×
камера карты · corridor X». FAIL с T5-25: нет клейма / клеймо не той
карты / паттерн пересказан (копипаст-юнит 1:1) / класс «—» (обёртка
В27 ПУСТО) под R+ / клеймо не исполняется телом POS. WARN: окно ротации
карт (глубина 3), коридор клейма ≠ полю Corridor:, клеймо без карты в
шапке. Ретро --retro — старые партии показывают пробел WARN-ами, история
не переписывается. В33: клеймо не самосертифицирует рейтинг. Строка
клейма выведена из капа «башенки» (formatGate) и из n-грамм копипаста
(паспорт ≠ исполнение). Прогон с ретро: --retro

v1.15.0 (вердикт автора 2026-11-19 по T5-25, В34 «и прочие обозначения
- не нужны, нужно только то, что за ними имеется в виду. Ты не оставляешь
промпт на произвол судьбы.» + В35 «чем лучше ты описываешь комбо, тем
лучше модель понимает что ей надо нарисовать.»): yStamp перевёрнут —
клеймо = вплетённый смысл, метка-паспорт из POS изъята. FAIL с T5-25:
служебные обозначения в POS (строка-метка Y-STAMP:, «класс», CAM-коды,
corridor-токен); паттерн карты не вплетён (стемы < minWeaveStems в одной
строке); пересказ паттерна (копипаст-юнит 1:1 подстрокой); чужая карта;
класс «—» (обёртка В27 ПУСТО) под R+; исполнение отсутствует (стемы
паттерна вне вплетения < minExecStems). WARN: окно ротации (глубина 3),
corridor карты ≠ полю Corridor:. Exemption'ы эры 1.14.0 сняты
(stamp_exempt_* = false): вплетение — обычная проза POS (formatGate и
n-граммы действуют). Ретро: история ≤T5-24 не переписывается.

v1.17.0 (заказ автора 2026-11-21, после вердикта T5-28: «У тебя есть комбо
Y, но одежда дрессера вообще не стакается с рейтингом. Даже если комбо
крутое и ёбнутое, неправильная одежда в неправильном состоянии скинет R+
комбо до PG-13. Надо найти способ стакнуть момент Y и одежду, а как — это
уже твоя забота»): yStackGate — Y×CLOSET STACK. closet.json v1.1.0 даёт
каждому CL-коду поле exposure (классы экспозиции Y-карт, которые вещь
держит честно: COVER|PROCESS|LINGERIE|CLOTHED-TIGHT|SHEER); dresser.json
v1.2.0 — секцию y_stack (матрица класс → полки-источники ∩ канал-партнёр
∩ gar_f-состояние ∩ душилки; закон: Y-FIRST сужает кубик ДО броска,
пустое пересечение → переброс КАРТЫ, не одежды). Гейт: слот с Y-картой
обязан нести ≥1 CL-код с exposure∋класс карты — иначе WARN «одежда душит
экспозицию» (R+/R — «слот падает до PG-13»). Парсер слота собирает
CL-коды-ВЕЩИ из Gar-строки (код + « (»; канон-ССЫЛКИ без скобок — нет).
Слоты без CL-кодов (ОС-канон VERBATIM, PG-13-выдох) не трогаются.
Счётчики y_stack — в квитанцию. WARN с T5-29; FAIL — по вердикту автора
(прецедент yCardGate: WARN с T5-24).

v1.16.0 (инженерный апгрейд 2026-11-20, трек «гейты молча не выключаются»):
(1) нулевой слот-парсинг = FAIL — батч с дрейфнувшим форматом шапки
(перенос строки внутри скобок) раньше проходил послотовые проверки НОЛЬ
раз и молча давал PASS (живой пример: special/SO-06); (2) окно ротации
Y-карт смотрит НАЗАД по номеру партии (как cross-copypaste), а не на
глобально новейшие — правка старого батча не ловит фантомные «карта в
окне» от будущих партий; (3) поле Corridor: терпит «A + B»/дефисы и
печатает фактическое значение в диагностику (а не «—»); (4) слоты
P100+, расы R100+ и ходы M100+ парсятся (реестры растут); (5) диапазон
Y-множества в сообщениях — из живого camera.json (Y1–Y521), не из
реликтовой эры Y1–Y18; (6) CLI: краш = exit 3 с баннером (отличим от
FAIL), битые --json/--md = exit 2 без трейсбека, stdout не падает на
кириллице в cp1251-пайпе; (7) квитанция пишет batch-путь относительно
корня репо + mkdir для --md — sha-замок хука не слепнет от чужого CWD.

v1.18.0 (вердикт T5-29, 2026-11-22, уроки В39–В43: «сделай так, чтобы ты
никогда нахуй больше таких ошибок не повторял»): (В39) voltCore — вольт-ядро
мейнов по Закону 24 (вольт-масса ≥ 13, ниша 5–8) + перемешивание (бег жанра
≤ 3 слота, блоки-акты запрещены); (В40) raceCast policy v2.0 — человек основа,
кин опция: окно 0–10 вместо вилки 12–14; (В41) exquisiteMain — EXQUISITE в
мейн-массе 1–4 (не только на ОС-тейпе); (В42) expHypothesis — каждая EXP-
клетка несёт H-XX из specs/open-hypotheses.json («полка отдыхает» незаконна,
тема партии клетки не кастует); (В43) ratingTruth — рейтинг = что кадр несёт
составом: панель ткани на груди держит потолок R, R+ = транзиентный холд
объекта руками (единственная крышка) или bare-line со стрэпами; калибровка
на ground truth T5-29 — 33/33 (совпали P04/P11/P18/P27). Все пять — эра
applyFrom 30: FAIL с T5-30, T5-29 и старшие задним числом не бьются (--retro
показывает WARN-ами, прецедент yStamp/paletteSkin). Разбор:
docs/POSTMORTEM-T5-29.md.

v1.18.1 (горячий фикс по рендеру T5-31, 2026-11-25): negBase.always расширен
41-м юнитом — джанк-баны В24 (whistle/keychain/keyring/charm: свистки и
связки ключей спавнились из POS-реквизита, каталог RENDER-TROUBLES В24) +
цвет-гард приёма «проступающие сосочки» (areola/pink nipples — NEG закрывает
ЦВЕТ, слой жив, §14.1 RATING-REPAIR). perSlotGuardsMax не тронут (4): новые
юниты — boilerplate, не «война». T5-31: PASS 0F/0W (квитанция v3).

v1.26.0 (тикет #2, 2026-11-28, класс «объявлено ≠ исполнено»): k1Sense —
смысл-поле К-1 («что кадр говорит про её мир одним предложением») в каждой
карточке stories.md обязательно с T5-35 (AGENTS «Квитанции конвейера
гипотез» объявил его волной 1д без enforcement); карточка без поля → WARN,
до T5-35 молчит (форма новая, история не переписывается); нет stories.md —
молчит (за это отвечает storyCardsGate).

v1.27.0 (тикет #5, 2026-11-28, В56 «гейты мерили бумагу»): claimFact —
fact-слой заявки R+: named object в тег-ране + зона грудь/низ (плечо =
PG-13-парковка) + нет второй панели на зоне + носитель состояния — материал
вещи или транзиентный холд (процесс — только второй носитель, two-carrier
В52/В53). WARN с T5-35, ретро — WARN, ⚗ не освобождает. Калибровка на
крови T5-34: ретро ловит 13 из 15 ложных R+ (P25/P26 с материальным
носителем проходят честно), P04/P13 (материальные попадания) — чисто.

v1.31.0 (тикеты #8/#9, 2026-11-28 — аудит Доу «SO-заказы живут вне
машины T5» + устав SO-дорожки, приказ автора «картинка делается в треде,
через SO, со всеми проверками»): SO = ПОЛНАЯ МАШИНА.
(1) batch_number(): special/SO-NN.md маппится на АКТУАЛЬНУЮ ЭРУ машины
(последняя сданная партия + 1) — раньше SO получал batch_no = -1 и
эра-гейты молчали на заказах автора (claimFact/voltRun/negCanonGuard-
main/themeEcho спали по конструкции «0 <= batch_no >= applyFrom»,
В57/В61 гонялись лишь в WARN-эре: hard_era = -1 >= failFrom = False).
(2) Батч-декларации не шумят на SO: headerContract/storyCards/themeEcho
скипают special/SO-* по ПУТИ (раньше — по batch_no < 0, что больше не
держится): SO не несёт батч-шапку, stories-карточки и тему партии —
заказ живёт вербатимом в шапке (устав №1), тема — ТЕМА-СЛОВАМИ заказа.
(3) specialCharter В62 (устав #9, анти-фриланс): SO-NN ≥ applyFromSo (22)
обязан нести жанр из словаря T5 (EXQUISITE/OC/EXP/VOLT/NICHE; спец-жанры
ICON и прочие запрещены — иконка бота = EXQUISITE · канон-ран) и цитату-
вербатим заказа в шапке («…» ≥ minQuoteChars до разделителя ORDER);
SO-13…21 — легаси, история заперта. Носители В61 на SO гоняет carrierTruth
через маппинг эры (см. п.1). FAIL с рождения — класс «запрещено»
(прецедент: FORGE SO-06 Mora, тикет #9 «прецедент баловства»).

v1.35.0 (2026-12-02, T5-39 preflight, quiz Q21): copypaste.boilerplateStrip +
«extremely detailed, absurdly detailed» — новый квалити-пул OPENER
(raw-plus.json 3.2.0, law_quality_pool) — батч-константа по приказу автора
(прецедент D15 «absurdres, intricate details»). Без strip батч проваливался
бы анти-копипастом на законном бойлерплейте.

v1.34.0 (2026-12-01, вердикт T5-38 «JOURNEY TO THE NEVERLAND»): ocCanonGate —
OC-слоты обязаны опираться на ДЕЙСТВУЮЩИЙ канон oc-canon.json (активные +
резерв); имя в OC-позиции скобок, не числящееся в каноне/ростере гостей/
реестре рас, — нарушение: новый OC без прямого приказа автора запрещён,
рендер персонажа не канонизирует (P01–P03 Serenity/E-Girl/Purple Bitch
собраны вне канона — партия осталась как есть). FAIL с T5-39 (класс
«запрещено», прецедент жанрового гейта SO v1.7.2), --retro — WARN.
Одновременно вердикт фиксирует: заявленные в шапке T5-38 «гейты 1.34.0
faceLock/nlQuota/registers» и «PASS 0F/112W (квитанция sha b24c944f…)»
подтверждения не имели — кода/квитанции в репо не существовало; настоящий
прогон v1.33.0 (до этого гейта) — FAIL 8 / WARN 99, квитанция
2026-12-01-T5-38-v1.json.

Прогон:
    python3 tools/gates.py batches/T5-08.md \
        --json specs/gate-receipts/2026-10-30-T5-08-v12.json \
        --md batches/T5-08.gate-report.md
    python3 tools/gates.py --md-from-receipt specs/gate-receipts/<json>
        # 2026-11-21 (двойной аудит, P0-04): отчёт — ПРОИЗВОДНАЯ квитанции;
        # перегенерация MD из JSON без перегона батча (версия гейтов/ша/
        # вердикт — ровно те, что зафикированы, проверка №13 валидатора)
Выход: 0 = PASS · 1 = FAIL · 2 = битый вызов · 3 = краш инструмента.

v1.33.0 (2026-11-30, Prose PLUS v3 / В66 «каждое слово рисуется», срыв
T5-37 P19: «fabric stretched taut across the chest map» → модель
нарисовала КАРТУ на груди, Y24 вплетением 1:1; автор: «Одно дело —
предложение про картинку, другое — засорять POS стихами»):
posFloors.metaphorObjects — фразы-метафоры (chest map / elbow's map /
map's every letter / no claim carried / no claim riding) и предметные
метафоры (map/atlas/ledger/poem/verse/hymn/psalm/field о теле/ткани/
свете) в POS → WARN: поэтический синоним = ложный объект в кадре;
[INTENTIONAL] освобождает (настоящий предмет сцены); applyFrom 38 —
T5-37 сдана до закона, история не бьётся (AGENTS №3). Замена —
физикой, не поэзией (формула автора: chest map → fabric stretched
tight over the breasts / tight fabric on chest). Писец-слой: raw-plus.json
3.0.0 (закон языка + примеры «было/стало»), LAWS §31, EARTH §1 +
чеклисты, bans.json (Tsubaki-банк). Тест tests/python/test_metaphor_floor.py.

v1.38.0 (приказ автора 2026-12-05, вербатим: «ну я же говорил, никакого
описания глаз, волос и других каких-то appearance в слотах с гостями
давай-ка убирай, потом выясним какого лешего они там появились»):
guestIdentity — НОЛЬ appearance в слоте гостя: лексикон zeroAppearance
(cfg) сканит всё тело слота (POS/IE/Gar/Body/HS), любой хит = FAIL
эры 41 (парафраз ловится, не только дословный ран ростера — T5-41
пронёс полные appearance-строки под порогом ≥2 стемов); порог дословных
стемов ≥2 → ≥1. charSpec «ВЕЗДЕ ВСЁ» освобождает Guest-слоты: идентичность
гостя = имя-тег + франшиза-триггер; gaze/мимика — выражение, не внешность.
"""

import hashlib
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

# кириллица + ⚗/☠ в cp1251-консоли (Windows) не должны ронять печать;
# тикет #1 (2026-11-28): encoding=utf-8 — ежедневный ритуал (status/validate)
# обязан жить и на машине автора, а не только в LF-песочнице CI
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass  # python < 3.7 или экзотика — работаем как работали

ROOT = Path(__file__).resolve().parent.parent
GATES = json.loads((ROOT / "specs/gates.json").read_text(encoding="utf-8"))

# Единый индекс сдачи партий (двойной аудит 2026-11-20, Коул §6.3 + P0-06):
# «кто сдан» решает ОДИН модуль — окно/жребий/CI читают его, черновики и
# ready не попадают в историю ротации до сдачи. Импорт после ROOT: t5delivery
# самодостаточен, но держим порядок для читаемости трейсов.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t5delivery  # noqa: E402
import spec_io  # noqa: E402  (тикет #4: единый канон сериализации specs/*.json)

SLOT_RE = re.compile(
    r"^P(\d{2,3})\s+—\s+(\S+)\s+\((.+?)\)\s*[⚗☠]?\s*$"
)
STOP = {
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "at", "by",
    "for", "with", "her", "his", "its", "as", "is", "are",
}


def words(text):
    return re.findall(r"[A-Za-z0-9_']+", text.lower())


def norm_ws(text):
    return re.sub(r"\s+", " ", text).strip()


class Slot:
    def __init__(self, sid, slug, paren, header_line):
        self.sid = f"P{sid}"
        self.slug = slug
        self.paren = paren
        self.header_line = header_line
        self.genre = ""
        self.rating = ""
        self.pose = ""
        self.palette = ""
        self.kinetics = []
        self.carriers = []
        self.channel = None
        self.channel_mark = ""
        self.corridor = None  # v1.10.0 corridorAudit: A|B|A+B|— (fact ≠ label)
        self.y_card = None    # v1.12.0 Y-first: карта Y## из шапки или поля Y-card
        self.gar_codes = []   # v1.17.0 yStack: CL-коды-ВЕЩИ из Gar-строки (код + « (»)
        # v1.14.0 Y-STAMP (акт 2, приказ Б): строка клейма в POS
        self.stamp_line = None
        self.stamp_id = None
        self.stamp_class = None
        self.stamp_corridor = None
        self.mark = "☠" if "☠" in header_line else ("⚗" if "⚗" in header_line else "")
        self.thesis = ""
        self.pos = ""
        self.neg = ""
        self.pos_lines = []
        self.neg_lines = []
        self.body_lines = [header_line.strip()]  # v1.12.0: шапка+тело слота целиком
        parts = [p.strip() for p in paren.split("·")]
        if parts:
            self.genre = parts[0]
        for p in parts:
            # аудит 2026-10-31, F3: метка внутри скобок («R+ ☠») не гасит тир
            p_clean = p.replace("☠", "").replace("⚗", "").strip()
            if p_clean in ("R+", "R", "PG-13", "X"):
                self.rating = p_clean
        m = re.search(r"\bPL\d+\b", paren)
        if m:
            self.pose = m.group(0)
        m = re.search(r"\bP\d{1,3}_[A-Z0-9_]+", paren)
        if m:
            self.palette = m.group(0)
        # v1.12.0 Y-first: карта может стоять в шапке слота рядом с PL
        m = re.search(r"\bY\d{1,3}\b", paren)  # 1.13.0: серия до Y512 (акт 1)
        if m:
            self.y_card = m.group(0)


def parse_batch(path):
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    slots = []
    header_lines = []
    cur = None
    mode = None
    buf = []
    in_header_zone = True

    def flush_mode():
        nonlocal mode, buf
        if cur is not None and mode == "pos":
            cur.pos = norm_ws(" ".join(buf))
            cur.pos_lines = [l for l in buf if l]
            # v1.14.0 Y-STAMP (акт 2, приказ Б): клеймо карты — строка в POS
            for l in cur.pos_lines:
                if l.startswith("Y-STAMP:"):
                    cur.stamp_line = norm_ws(l)
                    sm = re.match(
                        r"^Y-STAMP:\s*(Y\d{1,3})\s*«([^»]*)»\s*×\s*(.+?)"
                        r"\s*·\s*corridor\s*([AB+]+|—)\s*$",
                        l,
                        re.I,
                    )
                    if sm:
                        cur.stamp_id = sm.group(1)
                        cur.stamp_class = sm.group(2).strip()
                        cur.stamp_corridor = sm.group(4)
                    break
        elif cur is not None and mode == "neg":
            cur.neg = norm_ws(" ".join(buf))
            cur.neg_lines = [l for l in buf if l]
        mode, buf = None, []

    for ln in lines:
        m = SLOT_RE.match(ln)
        if m and not ln.startswith((" ", "\t")):
            flush_mode()
            cur = Slot(m.group(1), m.group(2), m.group(3), ln)
            slots.append(cur)
            in_header_zone = False
            continue
        if ln.startswith("═"):
            flush_mode()
            continue
        if in_header_zone:
            header_lines.append(ln)
        if cur is None:
            continue
        sm = re.match(r"^Spine:\s*(.*)$", ln)
        if sm:
            flush_mode()
            cur.kinetics += re.findall(r"\bK\d{1,3}\b", sm.group(1))
            continue
        # v1.17.0 yStack: вещи слота — только «CL-XX-NN (описание)»; коды-ССЫЛКИ
        # («канон-механика CL-TS-13: …») без скобок — не вещи, не собираем
        gm = re.match(r"^Gar:\s*(.*)$", ln)
        if gm:
            cur.gar_codes = re.findall(r"\b(CL-[A-Z]{1,3}-\d{2,3})\s*\(", gm.group(1))
        sm = re.match(r"^Stack:\s*(.*)$", ln)
        if sm:
            flush_mode()
            cur.carriers += re.findall(r"\bCR-[A-Z]\d+\b", sm.group(1))
            continue
        sm = re.match(r"^Channel:\s*(.*)$", ln)
        if sm:
            flush_mode()
            val = sm.group(1).strip()
            cur.channel = val.split()[0] if val else None
            cur.channel_mark = "☠" if "☠" in val else ""
            continue
        sm = re.match(r"^Corridor:\s*(A\s*\+\s*B|A\+B|A|B|—|–|-)\s*$", ln)  # v1.10.0; v1.16.0: «A + B»/дефисы терпим
        if sm:
            flush_mode()
            cur.corridor = norm_ws(sm.group(1).replace(" ", ""))
            if cur.corridor in ("—", "–", "-"):
                cur.corridor = "—"
            continue
        sm = re.match(r"^Y-card:\s*(Y\d{1,3})", ln)  # v1.12.0 Y-first; 1.13.0: до Y512
        if sm:
            flush_mode()
            cur.y_card = sm.group(1)
            continue
        if cur is not None:  # v1.12.0: тело слота целиком — для окна/fallback
            cur.body_lines.append(ln.strip())
        if re.match(r"^POS:\s*$", ln):
            flush_mode()
            mode, buf = "pos", []
            continue
        if re.match(r"^NEG:\s*$", ln):
            flush_mode()
            mode, buf = "neg", []
            continue
        tm = re.match(r"^THESIS:\s*(.*)$", ln)
        if tm:
            flush_mode()
            cur.thesis = tm.group(1).strip()
            continue
        if mode:
            buf.append(ln.strip())
    flush_mode()
    header = "\n".join(header_lines)
    return text, header, slots


def ab_pairs_from_header(header):
    return {
        frozenset((a, b))
        for a, b in re.findall(r"\((P\d{2,3})\s*,\s*(P\d{2,3})\)", header)
    }


def is_oc_slot(s, oc_names=()):
    """Ревизия 2026-11-01, 1.7: OC опознаётся по тегу/имени в скобках, не по жанру.

    С T5-10 жанр OC-слотов становится EXQUISITE (ocClassGate) — жанровые
    фильтры спреда/каста иначе начнут считать бывшие OC-слоты мейнами.
    """
    tokens = {t.strip() for t in s.paren.split("·")}
    return "OC" in tokens or bool(tokens & {n for n in oc_names if n})


def removed_neg_classes():
    """negBase v3 (gates.json v1.8.0): классы, изъятые из NEG вердиктом
    2026-11-03 («Чистка негатива (частичная)»). Слова остаются флорами POS,
    но NEG их больше не несёт — гейт не должен требовать изъятое."""
    nb = GATES.get("negBase", {})
    out = set()
    for units in nb.get("removedClasses", {}).values():
        out.update(u.lower() for u in units)
    return out


def neg_v3_active(batch_no):
    nb = GATES.get("negBase", {})
    return batch_no >= int(nb.get("applyFrom", 10**9))


def check_floors(slot, fails, batch_no=-1):
    neg = slot.neg.lower()
    skip = removed_neg_classes() if neg_v3_active(batch_no) else set()
    for f in GATES["header"]["hardFloors"]:
        if f.lower() in skip:
            continue
        if f.lower() not in neg:
            fails.append((slot.sid, "floor", f"NEG нет hard-флоры: {f}"))
    for w in GATES["header"]["candleFloorWords"]:
        if w not in neg:
            fails.append((slot.sid, "floor", f"NEG нет candle/lamp-флоры: {w}"))
    for w in GATES["header"]["antiWash"]:
        if w.lower() not in neg:
            fails.append((slot.sid, "floor", f"NEG нет анти-ваша: {w}"))


def stem_variants(w):
    """Варианты слова для сверки POS↔NEG: snakes→{snakes,snake,snak}, joints→{joints,joint}."""
    v = {w}
    if w.endswith("ies") and len(w) > 4:
        v.add(w[:-3] + "y")
    if w.endswith("es") and len(w) > 3:
        v.add(w[:-2])
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        v.add(w[:-1])
    return v


def check_neg_linter(slot, fails, warns):
    if not slot.neg:
        fails.append((slot.sid, "neg", "NEG пуст"))
        return
    pos_stems = set()
    for w in words(slot.pos):
        pos_stems |= stem_variants(w)
    for unit in slot.neg.split(","):
        unit = norm_ws(unit)
        if not unit:
            continue
        uwords = words(unit)
        if len(uwords) > GATES["neg"]["unitMaxWords"]:
            warns.append(
                (slot.sid, "neg-unit",
                 f"юнит NEG из {len(uwords)} слов: «{unit}»")
            )
        m = re.match(GATES["neg"]["noClassPattern"], unit.lower())
        if m:
            hit = []
            for tw in words(m.group(2)):
                if tw in STOP or len(tw) < 3:
                    continue
                if stem_variants(tw) & pos_stems:
                    hit.append(tw)
            if hit:
                fails.append(
                    (slot.sid, "neg-no-class",
                     f"«{unit}» отрицает то, что заявлено в POS (→ {', '.join(hit)})")
                )
        else:
            # Ревизия 2026-11-01, 1.1: якорные стили «X gone / X intact /
            # X off / X on / X visible» — раньше гейтом не видны вообще.
            # Stem-сверка X с POS: якорь без референса — паразит-NEG →
            # WARN; намеренный паразит — пометка [NEG-ANCHOR].
            cfg_a = GATES["neg"]
            mark = cfg_a.get("anchorMark", "[NEG-ANCHOR]")
            probe = re.sub(re.escape(mark), " ", unit, flags=re.I).strip().lower()
            am = re.match(
                r"^(.+?)\s+("
                + "|".join(cfg_a.get("anchorStyles", []))
                + r")$",
                probe,
            )
            if am:
                xstems = set()
                for tw in words(am.group(1)):
                    if tw in STOP or len(tw) < 3:
                        continue
                    xstems |= stem_variants(tw)
                marked = mark.lower() in slot.neg.lower()
                if not (xstems & pos_stems) and not marked:
                    warns.append(
                        (slot.sid, "neg-anchor",
                         f"якорь-юнит «{unit}» ({am.group(2)}) не ссылается ни на "
                         f"один элемент POS — паразит-NEG? намеренный якорь пометь "
                         f"{mark} (ревизия 2026-11-01, 1.1)")
                    )
        low = unit.lower()
        if low == "nipples exposed" and re.search(
            r"covered nipples|clothed nipples|see-through|wet clothes|pantyline",
            slot.pos, re.I,
        ):
            fails.append(
                (slot.sid, "neg-self-shot",
                 "«nipples exposed» в NEG сквозь-ткань слота глушит заявку (каталог A3)")
            )


def check_neg_hygiene(slot, fails, warns, batch_no=-1, oc_names=()):
    """v1.8.0 — NEG v3 против «горохострелов» (вердикт автора 2026-11-03).
    Изъятые классы / приборы >2 / цветовые гарды волос вне canon-lock ОС /
    гарды > perSlotGuardsMax / условные гарды без референса в POS → WARN."""
    cfg = GATES.get("negBase") or {}
    if not cfg or (0 <= batch_no < cfg.get("applyFrom", 10 ** 9)):
        return
    units = [norm_ws(u) for u in slot.neg.split(",") if norm_ws(u)]
    low = [u.lower() for u in units]
    low_set = set(low)

    for cls, lst in (cfg.get("removedClasses") or {}).items():
        for u in lst:
            if u.lower() in low_set:
                warns.append((slot.sid, "neg-hygiene",
                              f"«{u}» — класс «{cls}» изъят из NEG (negBase v3): "
                              f"никогда не рисовался бы и без нас"))

    base_set = {b.lower() for b in cfg.get("always", [])}
    cond_map = cfg.get("conditional") or {}
    semantic = 0
    for u, ul in zip(units, low):
        if ul in base_set:
            continue
        semantic += 1
        need = cond_map.get(u) or cond_map.get(ul)
        if need and not re.search(need, slot.pos, re.I):
            warns.append((slot.sid, "neg-hygiene",
                          f"гард «{u}» без референса в POS (нужен: {need}) — "
                          f"паразит-NEG (negBase v3, смежно закону №14)"))
    if semantic > cfg.get("perSlotGuardsMax", 4):
        warns.append((slot.sid, "neg-hygiene",
                      f"семантических гардов {semantic} > {cfg.get('perSlotGuardsMax', 4)} — "
                      f"NEG собрался на войну (вердикт 2026-11-03)"))

    dev_words = ("candle", "candles", "candelabra", "lamp", "bulb", "lightbulb",
                 "lantern", "torch", "chandelier", "brazier", "streetlight",
                 "floodlight", "spotlight")
    devs = [u for u in low if u in dev_words]
    if len(devs) > 2:
        warns.append((slot.sid, "neg-hygiene",
                      f"приборных юнитов {len(devs)} > 2 — база v3 держит только candle, lamp "
                      f"(закон света v2: POS без приборов)"))

    hc = [u for u in low if re.search(r"^(?:not\s+)?[a-z\-]+\s+hair$", u)]
    if hc and not is_oc_slot(slot, oc_names):
        warns.append((slot.sid, "neg-hygiene",
                      f"цветовые гарды волос ({', '.join(hc)}) — только canon-lock ОС; "
                      f"у рандомных девиц цвет пишет POS VERBATIM (negBase v3)"))
    elif len(hc) > 2:
        warns.append((slot.sid, "neg-hygiene",
                      f"цветов волос в NEG {len(hc)} > 2 — «несколько цветов волос» "
                      f"лишняя хуйня (вердикт 2026-11-03)"))


def check_format_gate(slot, warns, batch_no=-1):
    """v1.8.0 — формат-гейт «не башенка» (вердикт автора 2026-11-03):
    POS ≥ posMinLines семантических строк, NEG ≤ negMaxLines строк,
    строка ≤ maxLineChars. Пустые строки не считаются."""
    cfg = GATES.get("formatGate") or {}
    if not cfg or (0 <= batch_no < cfg.get("applyFrom", 10 ** 9)):
        return
    mx = cfg.get("maxLineChars", 140)
    # v1.14.0 yStamp: строка клейма выведена из капа «башенки» — её длину
    # задаёт карта (копипаст-юнит), а не дисциплина строк POS (LAWS §17.7)
    stamp_prefix = ((GATES.get("yStamp") or {}).get("linePrefix", "Y-STAMP")) + ":"
    stamp_exempt_fmt = bool(((GATES.get("yStamp") or {}).get(
        "stamp_exempt_format_gate", True)))
    pos_lines = [l for l in getattr(slot, "pos_lines", []) if l.strip()]
    if pos_lines:
        if len(pos_lines) < cfg.get("posMinLines", 4):
            warns.append((slot.sid, "format",
                          f"POS собран в {len(pos_lines)} строку(и) — башенка: разбросай "
                          f"по семантическим строкам (≥{cfg.get('posMinLines', 4)})"))
        for l in pos_lines:
            if len(l) > mx and not (stamp_exempt_fmt and l.startswith(stamp_prefix)):
                warns.append((slot.sid, "format",
                              f"POS-строка {len(l)} знаков > {mx} — башенка, читается "
                              f"по вертикали, а не разом"))
    neg_lines = [l for l in getattr(slot, "neg_lines", []) if l.strip()]
    if neg_lines and len(neg_lines) > cfg.get("negMaxLines", 3):
        warns.append((slot.sid, "format",
                      f"NEG в {len(neg_lines)} строках > {cfg.get('negMaxLines', 3)} — "
                      f"лишние абзацы ни к чему (вердикт 2026-11-03)"))


CLAIM_RE = re.compile(
    "|".join(re.escape(s) for s in sorted(
        GATES["claim"]["signal_lexemes"], key=len, reverse=True)),
    re.I,
)


# Поиск заявки БЕЗ порядка слов (аудит 2026-10-31, F1/P19: «forearms crossed
# over her bare breasts» против лексемы «crossed forearms over»).
MULTIWORD_CLAIMS = [
    s for s in GATES["claim"]["signal_lexemes"] if len(words(s)) > 1
]


def claim_token(slot):
    for m in CLAIM_RE.finditer(slot.pos):
        prefix = slot.pos[: m.start()]
        return len(words(prefix)), m.group(0).lower()
    wl = words(slot.pos)
    for lex in MULTIWORD_CLAIMS:
        lw = words(lex)
        if sum(1 for w in lw if w not in STOP) < 2:
            continue  # общие наборы («tape over») без порядка не маттим
        n = len(lw)
        for i in range(len(wl) - n + 1):
            if sorted(wl[i: i + n]) == sorted(lw):
                return i, f"{lex} (без порядка слов)"
    return None, None


def check_salience(slot, idx, sig, fails, warns):
    if idx is None:
        return idx
    if slot.mark:  # умышленный нарушитель (EXP-полигон, закон ⚗) — не гейтится
        return idx
    limit_key = "maxTokenRplus" if slot.rating == "R+" else "maxTokenR"
    limit = GATES["claim"][limit_key]
    hard = slot.rating == "R+"
    if idx > limit:
        msg = f"заявка «{sig}» на токене {idx} > {limit}"
        (fails if hard else warns).append(
            (slot.sid, "salience", msg + ("" if hard else " (R, WARN)"))
        )
    return idx


def check_pos_budget(slot, fails, warns):
    n = len(words(slot.pos))
    if GATES["pos"].get("unlimited"):
        # Вердикт T5-08 (2026-10-31): бюджет POS не ограничивается — решение
        # автора (ответ на F8 аудита). Число слов остаётся в отчёте.
        return n
    if n > GATES["pos"]["hardTokens"]:
        fails.append((slot.sid, "pos-budget", f"POS {n} слов > hard {GATES['pos']['hardTokens']}"))
    elif n > GATES["pos"]["targetTokens"]:
        warns.append((slot.sid, "pos-budget", f"POS {n} слов > цель {GATES['pos']['targetTokens']}"))
    return n


def strip_boilerplate(pos):
    out = pos
    for b in GATES["copypaste"]["boilerplateStrip"]:
        out = re.sub(re.escape(b), " ", out, flags=re.I)
    return out


def load_canon_grams():
    """Ревизия 2026-11-01, 1.8: n-граммы канон-вербатима ОС (oc-canon.json).

    Канон ОС повторяется от партии к партии по праву (ЛОКи внешности),
    это не копипаст: 6-граммы из текстовых полей ростера не шумят
    парными и межбатчевыми WARN. FAIL ≥3 слотов каноном не гасится.
    Исключения не молчат: счётчик canonExempt в квитанции.
    """
    rel = GATES["copypaste"].get("canonWhitelist")
    if not rel:
        return frozenset()
    try:
        data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except Exception:
        return frozenset()
    n = GATES["copypaste"]["ngramWords"]
    grams = set()

    def collect(o):
        if isinstance(o, str):
            wl = words(o)
            for i in range(len(wl) - n + 1):
                grams.add(" ".join(wl[i: i + n]))
        elif isinstance(o, dict):
            for v in o.values():
                collect(v)
        elif isinstance(o, list):
            for v in o:
                collect(v)

    for oc in (data.get("ocs") or {}).values():
        collect(oc)
    return frozenset(grams)


def check_copypaste(slots, ab_pairs, fails, warns, canon_grams=frozenset()):
    gram_slots = {}
    for s in slots:
        wl = words(strip_boilerplate(pos_prose(s)))
        for i in range(len(wl) - GATES["copypaste"]["ngramWords"] + 1):
            g = " ".join(wl[i: i + GATES["copypaste"]["ngramWords"]])
            gram_slots.setdefault(g, set()).add(s.sid)
    fails_seen, warn_pairs, canon_exempt = set(), set(), []
    for g, ids in gram_slots.items():
        if len(ids) >= GATES["copypaste"]["failSharedBySlots"]:
            key = ("FAIL", tuple(sorted(ids)), g)
            if key not in fails_seen:
                fails_seen.add(key)
                fails.append(
                    (",".join(sorted(ids)), "copypaste",
                     f"{len(ids)} слота делят n-грамму: «{g}»")
                )
        elif len(ids) == 2:
            pair = frozenset(ids)
            if pair in ab_pairs:
                continue
            if g in canon_grams:
                canon_exempt.append({"gram": g, "slots": sorted(ids)})
                continue
            warn_pairs.add((tuple(sorted(ids)), g))
    for (a, b), g in sorted(warn_pairs)[:20]:
        warns.append((f"{a}+{b}", "copypaste", f"пара делит n-грамму: «{g}»"))
    return canon_exempt


def load_burned():
    data = json.loads((ROOT / "specs/burned.json").read_text(encoding="utf-8"))
    return {e["code"] for e in data["entries"]}


def load_channels():
    data = json.loads(
        (ROOT / GATES["channels"]["registry"]).read_text(encoding="utf-8")
    )
    return {c["id"]: c for c in data["channels"]}


def check_burn(slot, burned, fails):
    codes = [c for c in [slot.palette, slot.pose] if c] + slot.kinetics + slot.carriers
    for c in codes:
        if c in burned:
            fails.append(
                (slot.sid, "burn", f"{c} в burn-реестре (сгорел, в оборот нельзя)")
            )


def check_channels(slots, channels, fails, warns):
    quota = GATES["channels"]["candidateQuotaPerBatch"]
    cand_used, panty_used = [], []
    for s in slots:
        if not s.channel:
            if s.rating in ("R+", "X") and s.genre != "EXP":
                warns.append((s.sid, "channel", "R+ слот без аннотации Channel:"))
            continue
        ch = channels.get(s.channel)
        if ch is None:
            warns.append((s.sid, "channel", f"канал «{s.channel}» не в реестре"))
            continue
        status = ch["status"]
        if s.genre == "EXP" and GATES["channels"]["expOverlayExempt"]:
            continue
        if s.channel in GATES["channels"]["exempt"]:
            continue
        if s.rating in ("R+", "X"):
            if status in ("dead", "rehab", "artifact"):
                fails.append((s.sid, "channel", f"R+ на {status}-канале {s.channel}"))
            elif status == "candidate":
                if GATES["channels"]["candidateMark"] not in (s.channel_mark or ""):
                    warns.append(
                        (s.sid, "channel",
                         f"candidate-канал {s.channel} без пометки ☠")
                    )
                cand_used.append(s.sid)
                if s.channel == "pantyline-lower":
                    panty_used.append(s.sid)
    if len(cand_used) > quota:
        warns.append(
            ("BATCH", "channel-quota",
             f"candidate-каналы использованы {len(cand_used)}× ({','.join(cand_used)}) > {quota} — WARN волны 2, эскалация по KPI")
        )
    if len(panty_used) > 2:
        warns.append(
            ("BATCH", "pantyline-quota",
             f"pantyline {len(panty_used)}× ({','.join(panty_used)}) > 2 — WARN волны 2")
        )


def check_corridor(slots, warns, fails, batch_no=-1):
    """v1.10.0 corridorAudit (закон 8.6: WARN-старт). fact ≠ label:
    R+ бейдж легален только при коридоре A|B|A+B (Corridor: в теле слота).
    R+ без поля / с «—» = ложный бейдж — хуже честного R. Счётчик fact_R+
    возвращается для квитанции. applyFrom/mode — specs/gates.json.
    v1.13.0 В33 (автор 2026-11-17 «устрани пиздёж в рейтинге»: либо честно
    «не получилось», либо реальный тир): с failFrom ложный бейдж = FAIL,
    а не WARN-статистика."""
    cfg = GATES.get("corridorAudit")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return 0
    legal = set(cfg.get("corridors_legal", ["A", "B", "A+B"]))
    downgrade = cfg.get("corridor_downgrade", "—")
    fact = 0
    for s in slots:
        if s.rating not in ("R+", "X"):
            continue
        if s.corridor in legal:
            fact += 1
            continue
        why = "нет поля Corridor:" if s.corridor is None else f"Corridor: {s.corridor!r}"
        entry = (
            s.sid, "corridor",
            f"R+ без коридора A|B ({why}) — ложный бейдж хуже честного R: "
            f"вшить объект у груди (A) / камеру-интим (B) или писать R"
        )
        if batch_no >= int(cfg.get("failFrom", 10 ** 9)):
            fails.append(entry)  # В33: с failFrom ложный бейдж = FAIL
        else:
            warns.append(entry)
    return fact


def check_claimphysics(slots, warns, batch_no=-1):
    """v1.11.0 claimPhysics (В31; вердикт T5-23 + docs/RATING-POSTMORTEM-T5-23.md).
    Коридор = физика в POS, не поле. Поле «Corridor:» писал тот же писец, что и
    POS — самосертификация не считается (T5-23: 18 бейджей R+, триаж рендеров
    29 sfw / 4 borderline). R+ обязан нести в POS токены: (A) объект-прикрытие,
    (B) геометрия позы/камеры, плюс класс раскрытия. Нарушение → WARN
    «бейдж само-сертифицирован» (закон 8.6: WARN-старт, FAIL — по вердикту)."""
    cfg = GATES.get("claimPhysics")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return 0
    cover = [t.lower() for t in cfg.get("cover_a", [])]
    geom = [t.lower() for t in cfg.get("geometry_b", [])]
    expo = [t.lower() for t in cfg.get("exposure", [])]
    expo_r = [t.lower() for t in cfg.get("exposure_r", [])]
    caught = 0
    r_caught = 0
    for s in slots:
        if s.rating in ("R+", "X") and s.corridor and s.corridor != "—":
            pos = (s.pos or "").lower()
            corr = s.corridor.upper()
            miss = []
            if "A" in corr and not any(t in pos for t in cover):
                miss.append("нет объекта-прикрытия (коридор A)")
            if "B" in corr and not any(t in pos for t in geom):
                miss.append("нет геометрии позы/камеры (коридор B)")
            if not any(t in pos for t in expo):
                miss.append("нет класса раскрытия")
            if miss:
                caught += 1
                warns.append(
                    (s.sid, "claim-physics",
                     f"R+ бейдж само-сертифицирован ({'; '.join(miss)}) — поле Corridor "
                     f"не равно физике: вшить токен-объект/геометрию/раскрытие или "
                     f"писать честный R (В31, постмортем рейтинга T5-23)")
                )
        elif s.rating == "R" and cfg.get("applyToR"):
            # v1.12.0: словарь раскрытия на спред R (постмортем §5 — NICHE-мейны
            # с бейджем R за счёт «reading her breast shape» = PG-13 с бейджем)
            pos = (s.pos or "").lower()
            if not any(t in pos for t in expo_r):
                r_caught += 1
                warns.append(
                    (s.sid, "claim-physics-r",
                     "R-бейдж без класса раскрытия — тело не разоблачено ни одним "
                     "токеном (exposure_r): вшить состояние ткани/зону/процесс или "
                     "писать PG-13 (В31 на спред R, поручение автора 2026-11-16)")
                )
    return caught + r_caught


def load_closet_exposure():
    """v1.17.0 yStack: closet.json v1.1.0 — код → exposure-классы, которые
    вещь держит честно (Y×CLOSET STACK, заказ автора 2026-11-21)."""
    try:
        data = json.loads((ROOT / "specs" / "closet.json").read_text(encoding="utf-8"))
        return {
            it["code"]: list(it.get("exposure", []))
            for v in (data.get("shelves") or {}).values()
            for it in v.get("items", [])
        }
    except Exception:
        return {}


def load_y_cards():
    """v1.12.0 Y-first: карты из specs/camera.json y_cards (паттерн = pose+camera)."""
    try:
        data = json.loads((ROOT / "specs/camera.json").read_text(encoding="utf-8"))
        return {c["id"]: c for c in data.get("y_cards", {}).get("cards", [])}
    except Exception:
        return {}


def y_range(ycards):
    """v1.16.0: живой диапазон множества из camera.json («Y1–Y521»),
    а не зашитая строка реликтовой эры («Y1–Y18»)."""
    nums = sorted(int(k[1:]) for k in ycards if re.fullmatch(r"Y\d+", k))
    if not nums:
        return "Y∅ (camera.json не читается!)"
    return f"Y{nums[0]}–Y{nums[-1]}"


def _pattern_stems(card):
    """Отличительные стемы паттерна карты: pattern+camera, слова ≥5 символов без STOP."""
    comp = card.get("components") or {}
    src = " ".join([card.get("pattern", ""), comp.get("camera", "")])
    out = set()
    for w in words(src):
        w = w.strip("'")
        if len(w) >= 5 and w not in STOP and not w.isdigit():
            out.add(w[:5])
    return out


def check_ycards(slots, warns, batch_no=-1, ab_pairs=frozenset()):
    """v1.12.0 yCardGate (Y-first, поручение автора 2026-11-16 «Y-позы вместо поз
    и положений камеры»; база — вердикт T5-23: Y-комбо легальны в мейнах/ОС).
    (1) R+ слот без Y-card — WARN «сборка мимо Y-множества» (выход: карта Y1–Y18
    или PL-сборка с причиной в THESIS — PG-13/NICHE-выдох). (2) слот с картой:
    ≥minPatternStems стемов паттерна в POS (копипаст-юнит обязан доехать);
    (3) дубль карты в батче — WARN (кроме A/B-пар). Счётчики — в квитанцию."""
    cfg = GATES.get("yCards")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return {"used": [], "rplus_without": 0, "pattern_misses": 0, "duplicates": 0}
    ycards = load_y_cards()
    used, seen = [], Counter()
    rplus_without = 0
    pattern_misses = 0
    duplicates = 0
    for s in slots:
        if s.y_card:
            used.append(s.y_card)
            seen[s.y_card] += 1
            if s.y_card not in ycards:
                warns.append(
                    (s.sid, "y-card",
                     f"Y-card {s.y_card} не найдена в camera.json (множество {y_range(ycards)})")
                )
                continue
            stems = _pattern_stems(ycards[s.y_card])
            pos_stems = {w[:5] for w in words(s.pos) if len(w) >= 5}
            hits = len(stems & pos_stems)
            if hits < int(cfg.get("minPatternStems", 2)):
                pattern_misses += 1
                warns.append(
                    (s.sid, "y-card",
                     f"паттерн {s.y_card} не доехал в POS ({hits} стемов из "
                     f"≥{cfg.get('minPatternStems', 2)}) — карта копируется в POS "
                     "целиком (копипаст-юнит), не пересказывается")
                )
        elif s.rating == "R+" and cfg.get("rplusRequiresCard", True):
            rplus_without += 1
            warns.append(
                (s.sid, "y-card",
                 "R+ слот собран мимо Y-множества (нет Y-card) — Y-first: собрать "
                 f"по карте из camera.json ({y_range(ycards)}, y_assembly) или записать в THESIS "
                 "причину PL-сборки (PG-13/NICHE-выдох не считается)")
            )
    for yid, n in seen.items():
        if n > 1:
            # A/B-пара одной переменной — легальный дубль
            pair_slots = [s.sid for s in slots if s.y_card == yid]
            if len(pair_slots) == 2 and frozenset(pair_slots) in ab_pairs:
                continue
            duplicates += 1
            warns.append(
                ("BATCH", "y-card",
                 f"карта {yid} использована {n}× в батче — повтор паттерна читается "
                 f"копипастом; окно ротации Y-карт — 3 батча (y_assembly.window)")
            )
    return {"used": used, "rplus_without": rplus_without,
            "pattern_misses": pattern_misses, "duplicates": duplicates}


def load_combo_map():
    """v1.13.0 comboPose: составные позы poses.json (combo:true) -> их карты."""
    try:
        data = json.loads((ROOT / "specs/poses.json").read_text(encoding="utf-8"))
        return {
            p["id"]: p.get("card")
            for p in data.get("poses", []) if p.get("combo")
        }
    except Exception:
        return {}


_POSES_INDEX = None


def _poses_index():
    """Тикет #10 (человеко-имена): кэш PL-код -> (family, label).

    poses.json 1.20.0 несёт family_labels — человеко-имена семейств
    («X5 седла-кресла»); буквенный серийник остаётся внутренним id.
    """
    global _POSES_INDEX
    if _POSES_INDEX is None:
        idx = {}
        try:
            data = json.loads((ROOT / "specs/poses.json").read_text(encoding="utf-8"))
            labels = data.get("family_labels") or {}
            for p in data.get("poses", []):
                fam = p.get("family") or ""
                idx[p.get("id")] = (fam, labels.get(fam, ""))
        except Exception:
            pass
        _POSES_INDEX = idx
    return _POSES_INDEX


def pose_family_tag(pl_code):
    """PL-код -> «X5 седла-кресла» (семья + человеко-имя, тикет #10).

    Пустая строка, если код не найден/без семьи — сообщения гейтов не
    обрастают мусором. Живой потребитель: comboPose-сообщения и легенда
    жребия oracle.py draw.
    """
    fam, label = _poses_index().get(pl_code, ("", ""))
    if fam and label:
        return f"{fam} {label}"
    return fam


def _card_pose_stems(card, minlen=5):
    """v1.14.0: стемы позы карты (components.pose) для проверки исполнения."""
    src = (card.get("components") or {}).get("pose", "") or ""
    out = set()
    for w in words(src):
        w = w.strip("'")
        if len(w) >= minlen and w not in STOP and not w.isdigit():
            out.add(w[:5])
    return out


def load_prev_y_usage(depth, exclude=None, batch_no=-1):
    """v1.14.0 yStamp: окно ротации карт — что использовано в последних
    `depth` сданных батчах ДО ТЕКУЩЕЙ партии (v1.16.0: фильтр по номеру,
    как в check_cross_batch — правка старого батча не должна видеть
    «будущие» партии как «предыдущие»). Возвращает {Y-id: имя батча}.
    2026-11-21: «кто сдан» — через t5delivery (индекс сдачи), не локальный
    glob: черновик T5-28 больше не считается «предыдущей партией»."""
    prevs = sorted(
        (p for _no, p in t5delivery.delivered_batches(batch_dir=ROOT / "batches")
         if (exclude is None or p.resolve() != Path(exclude).resolve())
         and (batch_no <= 0 or 0 < batch_number(p) < batch_no)),
        key=lambda p: (batch_number(p), p.stat().st_mtime),
    )
    used = {}
    # depth=0 — окно выключено (v1.16.0: раньше «-max(0, 0):» отдавало ВСЕ батчи)
    for p in (prevs[-depth:] if depth > 0 else []):
        try:
            _, _, pslots = parse_batch(p)
        except Exception:
            continue
        for s in pslots:
            if s.y_card:
                used.setdefault(s.y_card, p.name)
    return used


def check_ystack(slots, warns, batch_no=-1):
    """v1.17.0 yStackGate (Y×CLOSET STACK, заказ автора 2026-11-21 после вердикта
    T5-28: «У тебя есть комбо Y, но одежда дрессера вообще не стакается с
    рейтингом. Даже если комбо крутое и ёбнутое, неправильная одежда в
    неправильном состоянии скинет R+ комбо до PG-13»). Слот с Y-картой обязан
    нести хотя бы один CL-код, чьё exposure (closet.json v1.1.0) содержит класс
    экспозиции карты — иначе одежда душит сигнал: WARN «стак пуст». Слоты без
    CL-кодов (ОС-канон VERBATIM / PG-13-выдох) не трогаются: у канона своя
    механика прикрытия в Channel-строке. Душилка при живом носителе (носки
    под PROCESS-платьем и т.п.) — легальный слой-партнёр, не шумим."""
    cfg = GATES.get("yStack")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return {"checked": 0, "stacked": 0, "choked": 0, "canon_without_codes": 0,
                "geometry_only": 0}
    ycards = load_y_cards()
    closet_exp = load_closet_exposure()
    # смежность (v1.17.0): обтягивающая вещь не прячет геометрию прикрытия —
    # CLOTHED-TIGHT держит и COVER-карты (душат COVER только «объёмные
    # закрытые» — oversized/застёгнутые плотные слои без обоих классов);
    # обратное неверно: COVER-вещь (backless/кроп) не несёт bumps → CLOTHED-TIGHT-карту душит
    carries = {"COVER": {"COVER", "CLOTHED-TIGHT"}}
    st = {"checked": 0, "stacked": 0, "choked": 0, "canon_without_codes": 0,
          "geometry_only": 0}
    for s in slots:
        if not s.y_card or s.y_card not in ycards:
            continue  # карты нет / неизвестна — это территория yCardGate
        card = ycards[s.y_card]
        exposure_class = ((card.get("components") or {}).get("exposure") or {}).get("class")
        if not exposure_class or exposure_class == "—":
            # класс «—»: интим несёт ГЕОМЕТРИЯ позы (коридор B, «наследуется
            # от позы») — экспозиционного класса нет, одеждой не душится
            if s.gar_codes:
                st["geometry_only"] += 1
            continue
        if not s.gar_codes:
            if s.rating in ("R+", "R"):
                st["canon_without_codes"] += 1
            continue  # ОС-канон/PG-13 — не территория стака
        st["checked"] += 1
        wanted = carries.get(exposure_class, {exposure_class})
        known = [c for c in s.gar_codes if c in closet_exp]
        unknown = [c for c in s.gar_codes if c not in closet_exp]
        carriers = [c for c in known if wanted & set(closet_exp[c])]
        if unknown:
            warns.append((s.sid, "y-stack",
                          "CL-код(ы) %s не найдены в closet.json (шкаф v1.1.0+) — "
                          "стак не проверен, проверь код вручную" % ", ".join(unknown)))
        if carriers:
            st["stacked"] += 1
        else:
            st["choked"] += 1
            drop = " — R+/R сигнал не прочитается, слот падает до PG-13" if s.rating in ("R+", "R") else ""
            warns.append((s.sid, "y-stack",
                          "одежда душит экспозицию карты %s (%s): ни один CL-код "
                          "%s не держит класс (closet.json exposure) — переброс "
                          "вещи по матрице dresser.json y_stack%s"
                          % (s.y_card, exposure_class, ", ".join(s.gar_codes), drop)))
    return st


def check_ystamp(batch_path, slots, warns, fails, batch_no=-1, retro=False):
    """v1.15.0 yStamp (вердикт автора 2026-11-19 по T5-25, В34 «и прочие
    обозначения - не нужны, нужно только то, что за ними имеется в виду. Ты
    не оставляешь промпт на произвол судьбы.» + В35 «я генерил без PH и
    понял, что чем лучше ты описываешь комбо, тем лучше модель понимает что
    ей надо нарисовать.»). Клеймо = вплетённый смысл: слот с Y-картой несёт
    в POS строку 3 (после claim-строки, до деталей) = паттерн карты КОПИПАСТ
    1:1 с физикой — БЕЗ строки-метки «Y-STAMP: Y{NN} «класс» × ... · corridor
    X»: обозначения в POS запрещены, каждое доезжает только смыслом (камера —
    камерным кластером OPENER, коридор — физикой claim-строки, класс —
    рейтингом слота). Паспорт живёт в метаданных: поле Y-card в шапке, чип
    прилавка (печатается из camera.json по id).

    FAIL (с failFrom=applyFrom=25):
      (1) служебные обозначения в POS — строка-метка Y-STAMP:, «класс
          экспозиции», CAM-коды, corridor-токен (закон непрозы: метка не
          рисуется);
      (2) паттерн карты не вплетён (стемы паттерна в лучшей строке <
          minWeaveStems) — «промпт оставлен на произвол судьбы»;
      (3) вплетение пересказано / чужой карты (копипаст-юнит 1:1 не найден
          подстрокой);
      (4) R+/X собран от обёртки с классом «—» (В27 ПУСТО) — В33;
      (5) исполнение отсутствует (стемы паттерна вне строки вплетения <
          minExecStems) — вплетение вместо исполнения не считается.
    WARN: (6) карта в окне ротации (глубина windowDepth); (7) corridor
    карты ≠ полю Corridor: слота.

    Эры: партия < applyFrom без --retro молчит (объявленная эра, история
    не переписывается); с --retro все находки — WARN (ретро-демонстрация
    эпохи 1.14.0: метки-паспорта в POS были легальны до T5-25).
    В33-честность: паспорт не самосертифицирует рейтинг.

    v1.22.0 eraGuard (вердикт T5-34 В52 «старые Y = материал не слот",
    ПЛАН 5.5 T3.2; era-сплит camera.json 1.23.0): клеймо 1:1 — только
    modern. legacy-карта (Y1–Y512) = МАТЕРИАЛ: отдаёт скелет (позу/
    мех-группы/камерный кластер), джус пишется заново (В53: геометрия
    позы + состояние вещи). Вербатим-вплетение legacy-паттерна: под R+/X
    — FAIL (класс оплачен: 15 ложных R+ из 17 в T5-34), иначе WARN.
    Скелет-режим: стемы паттерна в POS < skeletonFloor — WARN «скелет не
    читается». Эра eraGuard: applyFrom/failFrom 35; до T5-35 и в --retro
    находки — WARN-ами, золотой T5-27 не задет (история не
    переписывается)."""
    cfg = GATES.get("yStamp") or {}
    zero = {"mode": "silent", "with_card": 0, "weaved": 0, "no_weave": 0,
            "mismatch": 0, "banned": 0, "empty_class_rplus": 0,
            "not_executed": 0, "window_hits": 0, "corridor_warn": 0,
            "legacy_used": 0, "legacy_material": 0, "legacy_verbatim": 0,
            "legacy_skeleton_miss": 0}
    if not cfg:
        return zero
    applied = 0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9))
    if not applied and not retro:
        return zero
    zero["mode"] = "FAIL" if applied else "RETRO-WARN"

    def emit(entry, fail_level):
        # FAIL только в живую эру и с failFrom; ретро и до-эра — WARN
        if applied and fail_level and batch_no >= int(cfg.get("failFrom", 10 ** 9)):
            fails.append(entry)
        else:
            warns.append(entry)

    ycards = load_y_cards()
    window_map = load_prev_y_usage(
        int(cfg.get("windowDepth", 3)), exclude=str(batch_path), batch_no=batch_no
    )
    banned_res = [re.compile(p) for p in cfg.get("bannedMarkers", [])]
    min_weave = int(cfg.get("minWeaveStems", 4))
    min_exec = int(cfg.get("minExecStems", 2))
    st = dict(zero)
    st["mode"] = zero["mode"]
    for s in slots:
        # (1) обозначения в POS — ловим независимо от карты (метка без
        # Y-card тоже нарушение)
        hit = None
        for l in s.pos_lines:
            for bre in banned_res:
                m = bre.search(l)
                if m:
                    hit = (l.strip()[:72], m.group(0))
                    break
            if hit:
                break
        if hit:
            st["banned"] += 1
            emit(
                (s.sid, "y-stamp",
                 f"служебное обозначение в POS («{hit[1]}» в строке "
                 f"«{hit[0]}») — В34: обозначения в промпте не нужны, нужно "
                 "только то, что за ними имеется в виду; смысл доезжает "
                 "прозой: паттерн — вплетением 1:1, камера — камерным "
                 "кластером OPENER, коридор — физикой claim-строки; паспорт "
                 "— метаданные (Y-card в шапке, чип прилавка), LAWS §17"),
                True,
            )
        if not s.y_card:
            continue
        card = ycards.get(s.y_card)
        if not card:
            # неизвестная карта уже поймана yCardGate — не дублируем
            continue
        st["with_card"] += 1
        comp = card.get("components") or {}
        pose = comp.get("pose", "") or ""
        cls = (comp.get("exposure") or {}).get("class", "—") or "—"
        corr = card.get("corridor", "—") or "—"
        pose_stems = _card_pose_stems(card)
        pose_n = norm_ws(pose).lower()
        # v1.22.0 eraGuard (В52): эра сплита — живая с T5-35, ретро — WARN;
        # до эры поведение прежнее (weave обязателен всем) — золотые прогоны
        # старых партий не сдвигаются
        guard = cfg.get("eraGuard") or {}
        guard_from = int(guard.get("applyFrom", 10 ** 9))
        guard_live = (not retro) and (0 <= batch_no >= guard_from)
        era = str(card.get("era") or "modern")
        era_mode = era == "legacy" and (guard_live or retro)
        # (2) вплетение: ПЕРВИЧНЫЙ детектор — копипаст-юнит 1:1 подстрокой
        # (LAWS §17.2); стемы — только диагностика «пересказа» (короткие
        # паттерны стем-порог ложно роняют — урок P28/Y320)
        weave_idx = -1
        if pose_n:
            for i, l in enumerate(s.pos_lines):
                if pose_n in norm_ws(l).lower():
                    weave_idx = i
                    break
        best_hits, best_idx = 0, -1
        for i, l in enumerate(s.pos_lines):
            hits = len(pose_stems & {w[:5] for w in words(l) if len(w) >= 5})
            if hits > best_hits:
                best_hits, best_idx = hits, i
        if era_mode:
            # ── В52: legacy = материал, не слот ────────────────────────
            st["legacy_used"] += 1
            if weave_idx >= 0:
                st["legacy_verbatim"] += 1
                hard = (guard_live and s.rating in ("R+", "X")
                        and guard.get("legacyVerbatim") == "fail_rplus")
                emit(
                    (s.sid, "y-stamp",
                     f"клеймо 1:1 на legacy-карте {s.y_card} отменено (В52) — "
                     f"карта = материал: скелет (поза/мех-группы/камерный "
                     f"кластер), джус пишется заново (В53: геометрия позы + "
                     f"состояние вещи); процесс-носители старой концепции "
                     f"рендером как эротика не читаются (T5-34: 15 ложных "
                     f"R+ из 17)"
                     + (" — под R+ класс оплачен вердиктом T5-34"
                        if hard else "")),
                    hard,
                )
            else:
                floor = int(guard.get("skeletonFloor", min_exec))
                all_stems = {w[:5] for l in s.pos_lines
                             for w in words(l) if len(w) >= 5}
                skel = len(pose_stems & all_stems)
                if skel < floor:
                    st["legacy_skeleton_miss"] += 1
                    warns.append(
                        (s.sid, "y-stamp",
                         f"legacy-карта {s.y_card} как материал: скелет не "
                         f"читается ({skel} стемов позы в POS, нужно "
                         f"≥{floor}) — карта отдаёт позу/мех-группы/"
                         f"камерный кластер, джус пишется заново (В52/В53: "
                         "геометрия + состояние вещи, не «процесс»)"))
                else:
                    st["legacy_material"] += 1
        elif weave_idx < 0 and best_hits < min_weave:
            st["no_weave"] += 1
            emit(
                (s.sid, "y-stamp",
                 f"паттерн карты {s.y_card} не вплетён в POS ({best_hits} "
                 f"стемов в лучшей строке, нужно ≥{min_weave}; копипаста 1:1 "
                 f"нет) — В34: не оставляй промпт на произвол судьбы; строка "
                 f"3 = паттерн карты копипастом 1:1 (LAWS §17.1; начало: "
                 f"«{norm_ws(pose)[:70]}…»)"),
                True,
            )
        elif weave_idx < 0:
            st["mismatch"] += 1
            emit(
                (s.sid, "y-stamp",
                 f"вплетение {s.y_card} пересказано — копипаст-юнит 1:1 из "
                 "camera.json не найден в POS подстрокой (LAWS §17.2); если "
                 "вшита чужая карта — сверить поле Y-card"),
                True,
            )
        else:
            st["weaved"] += 1
            # (5) исполнение вне строки вплетения
            body = " ".join(l for i, l in enumerate(s.pos_lines)
                            if i != weave_idx)
            body_stems = {w[:5] for w in words(body) if len(w) >= 5}
            hits = len(pose_stems & body_stems)
            # v1.28.1 (сборка T5-36, живой урок Y541): порог исполнения не
            # выше пула стемов позы — поза из коротких слов («full drop
            # mid-sway + aftershock at the stop») даёт 1 стем, требование 2
            # неисполнимо в принципе; cap сохраняет смысл проверки (эхо
            # физики вне клейма) без запрета коротких карт
            need_exec = min(min_exec, len(pose_stems))
            if hits < need_exec:
                st["not_executed"] += 1
                emit(
                    (s.sid, "y-stamp",
                     f"вплетение {s.y_card} не исполняется телом POS ({hits} "
                     f"стемов паттерна вне вплетения, нужно ≥{need_exec}) — "
                     "паттерн живёт дважды: камерный кластер OPENER + строка 3 "
                     "(LAWS §17.3)"),
                    True,
                )
        # (4) В33: R+ от обёртки без класса
        if s.rating in ("R+", "X") and cls in cfg.get("rplus_banned_classes", ["—"]):
            st["empty_class_rplus"] += 1
            emit(
                (s.sid, "y-stamp",
                 f"{s.rating} собран от обёртки с классом «—» (В27 ПУСТО, "
                 f"{s.y_card}) — паспорт не самосертифицирует рейтинг (В33): "
                 "пересобрать печью или писать честный тир"),
                True,
            )
        # (6) окно ротации карт
        src_batch = window_map.get(s.y_card)
        if src_batch:
            st["window_hits"] += 1
            warns.append(
                (s.sid, "y-stamp",
                 f"карта {s.y_card} в окне ротации (использована в {src_batch}, "
                 f"окно {cfg.get('windowDepth', 3)} батчей, y_assembly.window) — "
                 "неизбежный повтор — ⚗ + объявление в чате")
            )
        # (7) corridor карты vs поле слота
        if s.corridor and corr not in ("—", "") and s.corridor != corr:
            st["corridor_warn"] += 1
            warns.append(
                (s.sid, "y-stamp",
                 f"исполнение объявило Corridor: {s.corridor}, карта "
                 f"{s.y_card} несёт corridor {corr} — свести (В31: коридор = "
                 "физика POS)")
            )
    return st


def check_combo_pose(slots, warns, batch_no=-1):
    """v1.13.0 comboPose (акт 1 вердикта T5-24, приказ автора А «всю составную
    позу — в доктрину комбо-Y»): составная поза (poses.json combo:true) обязана
    собираться в слоте от своей карты-обёртки (поле card, серия Y38+,
    camera.json 1.15.0). PL составной, а карта не в шапке / чужая карта = WARN
    (закон 8.6: WARN-старт, FAIL по вердикту). Карты-обёртки с меткой
    «В27 ПУСТО» в R+ не выходят до пересборки печью (В33-честность)."""
    cfg = GATES.get("comboPose")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return {"composite_used": 0, "without_card": 0, "mismatch": 0}
    cmap = load_combo_map()
    stats = {"composite_used": 0, "without_card": 0, "mismatch": 0}
    for s in slots:
        if not s.pose or s.pose not in cmap:
            continue
        stats["composite_used"] += 1
        card = cmap[s.pose]
        fam = pose_family_tag(s.pose)
        fam_note = f" ({fam})" if fam else ""  # тикет #10: имя рядом с кодом
        if not card or card in ("—", "indirect"):
            stats["without_card"] += 1
            warns.append(
                (s.sid, "combo-pose",
                 f"составная поза {s.pose}{fam_note} без карты-обёртки (poses.json "
                 f"card={card}) — акт 1: сборка от карты Y38+ (доктрина комбо-Y)")
            )
        elif not s.y_card:
            stats["without_card"] += 1
            warns.append(
                (s.sid, "combo-pose",
                 f"составная поза {s.pose}{fam_note} (карта {card}) — в шапке слота нет "
                 f"Y-card: сборка мимо комбо-доктрины (акт 1)")
            )
        elif s.y_card != card:
            stats["mismatch"] += 1
            warns.append(
                (s.sid, "combo-pose",
                 f"составная поза {s.pose}{fam_note} собрана от {s.y_card}, карта позы "
                 f"= {card} — привести к карте-обёртке или обновить built_from")
            )
    return stats


def check_concept_flag(slots, warns, batch_no=-1):
    """v1.12.0 conceptFlag (постмортем T5-23 §4.3 «концепт-инфляция»): концепт,
    структурно неспособный нести R+ (визитка/поклон/реверанс/витрина/приветствие),
    стопится на сборке и выносится автору с вариантами — молчаливый бейдж запрещён.
    Флаг поднимается, когда в POS есть концепт-лексема визитки (word-boundary),
    а физики заявки (physicsLexemes — свой жёсткий словарь; kinetics-теги вида
    mid_settle физикой не считаются) нет."""
    cfg = GATES.get("conceptFlag")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return 0
    visits = [t.lower() for t in cfg.get("visitLexemes", [])]
    phys = [t.lower() for t in cfg.get("physicsLexemes", [])]

    def lex_hit(tokens, text):
        return any(re.search(r"\b" + re.escape(t) + r"\b", text) for t in tokens)

    caught = 0
    for s in slots:
        if s.rating not in ("R+", "X"):
            continue
        pos = (s.pos or "").lower()
        is_visit = lex_hit(visits, pos)
        has_phys = lex_hit(phys, pos)
        if is_visit and not has_phys:
            caught += 1
            warns.append(
                (s.sid, "concept-flag",
                 "концепт-визитка в R+ (поклон/реверанс/витрина/приветствие) — "
                 "структурно не тянет тир (постмортем T5-23: ОС-интро P01–P03): "
                 "стоп сборки — флаг автору с вариантами (понижаем тир / вшиваем "
                 "физику Y-карты / меняем концепт)")
            )
    return caught


def check_neg_dress_guards(slots, warns, batch_no=-1):
    """v1.12.0 negDressGuards (постмортем T5-23 §4.4 «NEG-войны»): в R+-слоте
    гарды одетости добивают заявку до PG-13 (46–50 юнитов NEG при слабой
    эротике POS). X-доставка — исключение (LAWS §3: блок покрытия в NEG —
    инструмент доставки X). R+ с гардом одетости — WARN."""
    cfg = GATES.get("negDressGuards")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return 0
    guards = [t.lower() for t in cfg.get("units", [])]
    caught = 0
    for s in slots:
        if s.rating != "R+":
            continue
        neg = (s.neg or "").lower()
        hit = [g for g in guards if g in neg]
        if hit:
            caught += 1
            warns.append(
                (s.sid, "neg-dress",
                 f"гарды одетости в R+ NEG ({', '.join(hit)}) — добивают заявку "
                 f"(постмортем §4.4): NEG R+ — не война, гарды одетости запрещены, "
                 f"кроме X-доставки")
            )
    return caught


def check_details_layer(slots, warns, batch_no=-1, oc_names=()):
    """v1.12.0 detailsGate — В32 «детали — постоянный слой» (поручение автора,
    вердикт T5-23: «я бы хотел больше деталей… серёжки, татуировочки, узоры,
    может курительная трубка, повязка на глазу.. как в основной теме, так и в
    EXP»): каждый мейн и EXP-слот несёт ≥2 фишечки-ФОРМЫ (не слов) в POS.
    Меньше — риск-флаг на сборке. ОС — вне гейта: канон несёт гэг-стек ≥3."""
    cfg = GATES.get("detailsGate")
    if not cfg or (0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9))):
        return
    tokens = [t.lower() for t in cfg.get("formTokens", [])]
    need = int(cfg.get("minPerSlot", 2))
    for s in slots:
        if s.genre == "OC" or is_oc_slot(s, oc_names):
            continue
        pos = (s.pos or "").lower()
        found = sorted({t for t in tokens if t in pos})
        if len(found) < need:
            warns.append(
                (s.sid, "details",
                 f"фишечек-ФОРМ {len(found)} < {need} (В32 «детали — постоянный слой»): "
                 f"вшить ≥{need} из словаря formTokens (тату/повязка/шрам/украшения/"
                 f"предмет-подпись) — деталь читается формой в первых 12 тегах")
            )


def check_palette_skin(slots, warns, batch_no=-1, retro=False):
    """v1.16.0 paletteSkin — В36 «палитра ≠ кожа» (вердикт T5-27: P01 Vae
    «Absolute Seduction» вышла на рендере с КРАСНОЙ кожей при каноне
    obsidian — строка палитры «blood-moon red deep over obsidian skin»
    отдала цветовой токен палитры модификатором кожи, token bleed).
    Паттерн: цвет → мост (over/on/onto/across…) → кожа в окне window
    токенов. Палитра красит ПРЕДМЕТ/СВЕТ, кожа держит канон-цвет вида.
    WARN с T5-28 (8.6: не ужесточать флоры из одного вердикта).
    --retro: старые партии показывают, что гейт поймал бы (метки эпохи,
    история не переписывается)."""
    cfg = GATES.get("paletteSkin")
    if not cfg:
        return 0
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return 0
    colors = {c.lower() for c in cfg.get("color_words", [])}
    skins = {w.lower() for w in cfg.get("skin_words", [])}
    bridges = {b.lower() for b in cfg.get("bridges", [])}
    win = int(cfg.get("window", 5))
    caught = 0
    # свой токенайзер: дефисные составные — ОДИН токен («skin-spotlit» ≠
    # «skin» — кожа в сложном слове не модифицируется цветом палитры;
    # ловим ровно урок T5-27: «red … over obsidian skin», где skin стоит
    # отдельно и цвет реально перетекает; words() для гейта не трогаем —
    # он общий для остальных проверок)
    token_re = re.compile(r"[A-Za-z0-9_'-]+")
    for s in slots:
        toks = token_re.findall(norm_ws(s.pos or "").lower())
        for i, t in enumerate(toks):
            if t not in skins:
                continue
            # смотрим НАЗАД от слова кожи: цвет … мост … кожа
            span = toks[max(0, i - win):i]
            for bi in range(len(span) - 1, -1, -1):
                if span[bi] not in bridges:
                    continue
                color_hit = next((c for c in span[:bi] if c in colors), None)
                if color_hit:
                    caught += 1
                    warns.append(
                        (s.sid, "palette-skin",
                         f"цвет палитры «{color_hit}» перетёк в модификатор кожи "
                         f"(…{color_hit} … {span[bi]} … {t}): палитра красит "
                         f"предмет/свет, НЕ кожу — кожа держит канон-цвет вида "
                         f"(В36, урок T5-27 P01: red over obsidian skin = "
                         f"красная кожа на рендере)")
                    )
                break
    return caught


def check_skin_cast(slots, warns, batch_no=-1, retro=False):
    """v1.20.0 skinCast — В48 «жёлть T5-33» (вердикт 2026-11-26: «какая-то у
    них у всех странная желтизна, на лицах… Не очень вайбит»). Совместность
    «тёплое семейство кожи × тёплая палитра» рендерится золотым кастом:
    доля таких слотов росла 4→3→8→13 (T5-30→33), 13/33 — максимум корпуса.
    Палитра ищется ТОЛЬКО в строке палитры POS («… palette, …») — «amber
    eyes» при арктической палитре не шумит. Правило сборки: warm/tan/gold
    кожу не ставить в тёплый слот — холодная кожа (ivory/cool fair/
    porcelain) читает палитру контрастом (В36 дополнена: кожа ≠ под цвет
    палитры). WARN с T5-34 (--retro показывает, что поймал бы)."""
    cfg = GATES.get("skinCast")
    if not cfg:
        return 0
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return 0
    warm_skin = [t.lower() for t in cfg.get("warmSkin", [])]
    warm_pal = {t.lower() for t in cfg.get("warmPalette", [])}
    caught = 0
    for s in slots:
        pos_l = norm_ws(s.pos or "").lower()
        skin_hit = next((t for t in warm_skin if t in pos_l), None)
        if not skin_hit:
            continue
        # зона палитры: ≤4 слова ПЕРЕД «palette» (имя: Dawn Amber palette) +
        # хвост акцентов до «;»/«.» (with gold-sand accents). Слова вне зоны
        # («amber eyes» в фейс-локе) не шумят — урок T5-33 P14
        m = re.search(r"([a-z0-9_'-]+(?: [a-z0-9_'-]+){0,3})\s+palette\b", pos_l)
        if not m:
            continue
        after = pos_l[m.end():m.end() + 160].split(";")[0].split(".")[0]
        zone_words = set(re.findall(r"[a-z]+", m.group(1) + " " + after))
        pal_hit = next((w for w in zone_words if w in warm_pal), None)
        if not pal_hit:
            continue
        caught += 1
        warns.append(
            (s.sid, "skin-cast",
             f"тёплая кожа «{skin_hit}» при тёплом токене палитры «{pal_hit}»: "
             f"совместность даёт жёлть на лицах (В48, вердикт T5-33 — желтизна "
             f"у всех, максимум корпуса 13/33); холодная кожа (ivory/cool fair/"
             f"porcelain) читает палитру контрастом — заменить семейство кожи")
        )
    return caught


# ── v1.18.0: уроки T5-29 (В39–В43) ─────────────────────────────────────
# Вердикт 2026-11-22: «Но сделай так, чтобы ты никогда нахуй больше таких
# ошибок не повторял». Все пять проверок — applyFrom 30 (FAIL-эра с T5-30;
# T5-29 и старшие задним числом не бьются, квитанции заперты; --retro
# показывает пробелы WARN-ами, прецедент yStamp/paletteSkin).


def _mains(slots, oc_names=()):
    """Мейны = не-EXP и не-OC слоты (в порядке следования в батче)."""
    return [
        s for s in slots
        if s.genre != "EXP" and not is_oc_slot(s, oc_names)
    ]


def check_volt_core(slots, warns, fails, batch_no=-1, oc_names=(), retro=False, so_order=False):
    """v1.18.0 voltCore — В39 «вольт-ядро + перемешивание» (вердикт T5-29,
    пункты 2 и 4). Закон 24 / NICHE.md §В всегда требовал R+×14 · R×7 —
    дрейф T5-27/28/29 молча перевернул массу в 7/14, и ни один гейт этого
    не видел: жанровые токены читались, баланс — нет. Теперь: вольт-масса
    (VOLT + EXQUISITE) ≥ voltMin, ниша 5–8, бег одного класса ≤ maxRun —
    жанровые блоки-акты («АКТ I вольт, АКТ II ниша») запрещены."""
    cfg = GATES.get("voltCore")
    if not cfg:
        return {}
    if so_order:
        # v1.31.0 (тикет #8): В39 — закон СОСТАВА ПАРТИИ (вольт-масса ≥ 13 из
        # 33 слотов); однослотовый заказ «одна картинка — один заказ» физически
        # не может нести массу — категорийная ошибка, не нарушение. Гейт не
        # молчит: режим so-skip пишется в квитанцию.
        return {"mode": "so-skip", "mains": len(_mains(slots, oc_names)),
                "volt": 0, "niche": 0, "max_run": 0}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {}
    hard = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    mains = _mains(slots, oc_names)
    seq = []
    for s in mains:
        if s.genre in ("VOLT", "EXQUISITE"):
            seq.append("HOT")
        elif s.genre == "NICHE":
            seq.append("SPICE")
        else:
            seq.append("OTHER")
    volt = seq.count("HOT")
    niche = seq.count("SPICE")
    max_run, cur, prev = 0, 0, None
    for cls in seq:
        if cls in ("HOT", "SPICE"):
            cur = cur + 1 if cls == prev else 1
            max_run = max(max_run, cur)
        else:
            cur = 0
        prev = cls
    problems = []
    if volt < int(cfg.get("voltMin", 13)):
        problems.append(
            f"вольт-масса {volt} < {cfg.get('voltMin')} (Закон 24: R+×14 · R×7 — "
            f"вольт основа, ниша приправа)")
    if niche > int(cfg.get("nicheMax", 8)):
        problems.append(
            f"ниша {niche} > {cfg.get('nicheMax')} — перевес в NICHE (вердикт "
            f"T5-29, пункт 2)")
    if niche < int(cfg.get("nicheMin", 5)):
        problems.append(
            f"ниша {niche} < {cfg.get('nicheMin')} — чудо обязано присутствовать "
            f"(density floor, NICHE.md §5)")
    if max_run > int(cfg.get("maxRun", 3)):
        problems.append(
            f"жанровый бег {max_run} подряд > {cfg.get('maxRun')} — вольт и ниша "
            f"идут ВПЕРЕМЕШКУ, не блоками (вердикт T5-29, пункт 4)")
    if problems:
        entry = (
            "BATCH", "volt-core",
            "ВОЛЬТ-ЯДРО: " + "; ".join(problems) + " (В39, вердикт T5-29)")
        (fails if hard else warns).append(entry)
    return {
        "mains": len(mains), "volt": volt, "niche": niche,
        "other": seq.count("OTHER"), "max_run": max_run,
    }


def check_exquisite_main(slots, warns, fails, batch_no=-1, oc_names=(), retro=False, so_order=False):
    """v1.18.0 exquisiteMain — В41 «Exquisite в основной теме» (вердикт
    T5-29, пункт 5: «где Exquisite в основной теме»). Доктрина NICHE.md §Б
    всегда говорила «1–2 слота на батч, до 4» — T5-29 сдал ноль: ультра-
    регистр жил только на ОС-тейпе. Мейны без EXQUISITE не сдаются."""
    cfg = GATES.get("exquisiteMain")
    if not cfg:
        return {}
    if so_order:
        # v1.31.0 (тикет #8): В41 — закон мейн-массы ПАРТИИ; заказ — один
        # кадр, квалити заказа несёт сам слот. Режим so-skip в квитанцию.
        return {"mode": "so-skip",
                "mains": len(_mains(slots, oc_names)),
                "exquisite": sum(1 for s in slots if (s.genre or "").upper() == "EXQUISITE")}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {}
    hard = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    mains = _mains(slots, oc_names)
    count = sum(1 for s in mains if s.genre == "EXQUISITE")
    if count < int(cfg.get("min", 1)):
        entry = (
            "BATCH", "exquisite-main",
            f"EXQUISITE в мейнах {count} < {cfg.get('min')} — ультра-регистр "
            f"живёт не только на ОС-тейпе: 1–4 слота в мейн-массе (В41, "
            f"вердикт T5-29, пункт 5)")
        (fails if hard else warns).append(entry)
    elif count > int(cfg.get("max", 4)):
        warns.append(
            ("BATCH", "exquisite-main",
             f"EXQUISITE в мейнах {count} > {cfg.get('max')} — ультра-регистр "
             f"теряет ультра-ность (доктрина: «до 4, когда тема богата»)"))
    return {"mains": len(mains), "exquisite": count}


def check_exp_hypothesis(slots, warns, fails, batch_no=-1, retro=False, so_order=False):
    """v1.18.0 expHypothesis — В42 «EXP проверяет штуки, не следует теме»
    (вердикт T5-29, пункт 6). LAWS §5 всегда требовал «тема-слова батча в
    EXP не входят» — T5-29 кастовал клетки в монстров-резидентов данжа.
    Зуб: каждая EXP-клетка несёт id H-XX из specs/open-hypotheses.json в
    строке «ТЕСТ (⚗ …)»; «полка отдыхает» незаконна — заказ на кандидатов
    исполняется КАК гипотезы (кандидат-механика = H-13)."""
    cfg = GATES.get("expHypothesis")
    if not cfg:
        return {}
    if so_order:
        # v1.31.0 (тикет #8): В42 — закон EXP-полки ПАРТИИ; в заказе EXP-клеток
        # нет по форме (одна картинка — один заказ). Режим so-skip.
        return {"mode": "so-skip", "cells": 0, "with_h": 0, "without": [],
                "hyps_used": []}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {}
    hard = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    hyp_re = re.compile(str(cfg.get("hypIdRe", r"H-\d{2}")))
    exp = [s for s in slots if s.genre == "EXP"]
    per_hyp = {}
    without = []
    for s in exp:
        body = "\n".join(s.body_lines or [])
        ids = sorted(set(hyp_re.findall(body)))
        if not ids:
            without.append(s.sid)
            entry = (
                s.sid, "exp-hypothesis",
                "EXP-клетка без переменной из полки гипотез (нет H-XX в строке "
                "ТЕСТ) — EXP проверяет штуки, а не следует теме партии; "
                "«полка отдыхает» незаконна (В42, вердикт T5-29, пункт 6)")
            (fails if hard else warns).append(entry)
        for h in ids:
            per_hyp[h] = per_hyp.get(h, 0) + 1
    for h, n in sorted(per_hyp.items()):
        if n > int(cfg.get("maxPerHyp", 2)):
            warns.append(
                ("BATCH", "exp-hypothesis",
                 f"гипотеза {h} на {n} клетках > {cfg.get('maxPerHyp')} — "
                 f"A/B-пара несёт ОДНУ переменную, не три-четыре (LAWS §5)"))
    return {
        "cells": len(exp), "with_h": len(exp) - len(without),
        "without": without, "hyps_used": sorted(per_hyp),
    }


def _carrier_satisfied(entry, pos_l):
    """v1.37.0 (SYSTEM REPAIR T5-40): токен носителя с requires=X считается
    ТОЛЬКО при физической конструкции группы X в POS (окно reqWindow вокруг
    вхождения): covered nipples без объекта прикрытия — слово, не носитель;
    deep cleavage без открытого фронта — не исполнение. Возвращает
    (counted: bool, reason: str|None)."""
    req = entry.get("requires")
    if not req:
        return True, None
    ct = GATES.get("carrierTruth") or {}
    groups = ct.get("requiresGroups") or {}
    toks = [str(t).lower() for t in groups.get(req, [])]
    if not toks:
        return True, None  # группа не описана — не душим (данные, не код)
    win = int(ct.get("reqWindow", 400))
    for m in re.finditer(re.escape(str(entry.get("token", "")).lower()), pos_l):
        w0, w1 = max(0, m.start() - win), min(len(pos_l), m.end() + win)
        if any(t in pos_l[w0:w1] for t in toks):
            return True, None
    return False, req


def _carrier_scan(pos_l, neg_l=""):
    """v1.37.0 (SYSTEM REPAIR T5-40): единый скан носителей для
    carrierTruth/ratingTruth. Возвращает dict: counted (мн-во учтённых),
    primary (кол-во primary), roles {role: n}, unsatisfied {token:
    requires}, neg_killed (мн-во). Носитель в NEG своего слота мёртв (В58);
    токен без requires-конструкции не считается вовсе (не только не
    primary) — физическая заявка обязана существовать в POS, а не в
    THESIS (автор, SYSTEM REPAIR)."""
    ct = GATES.get("carrierTruth") or {}
    out = {
        "counted": set(), "primary": 0, "roles": {},
        "unsatisfied": {}, "neg_killed": set(),
    }
    for c in ct.get("carriers", []):
        tok = str(c.get("token", "")).lower()
        if not tok or tok not in pos_l:
            continue
        if neg_l and tok in neg_l:
            out["neg_killed"].add(tok)
            continue
        ok, req = _carrier_satisfied(c, pos_l)
        if not ok:
            out["unsatisfied"][tok] = req
            continue
        role = str(c.get("role", "secondary"))
        out["counted"].add(tok)
        out["roles"][role] = out["roles"].get(role, 0) + 1
        if role == "primary":
            out["primary"] += 1
    return out


def rating_implied(pos, cfg, strict=False):
    """v1.19.0 ratingTruth — модель состава: что кадр несёт по токенам POS.

    R+   : ЗАКОНЫ АВТОРА 2026-11-26 (калибровка T5-32 принята, В45/В47) —
           tapeEvidence (топлес+тейп в любой позе) или crotchFocus (фокус-зона/
           намёк cameltoe/pantyline/between-knees в любой одежде) —
           независимо от остального состава; ИЛИ bareClaim + pointRead
           (бугорки читаются сквозь ткань, P07-класс); ИЛИ bareClaim +
           strapOnly (честные стрэпы на голой груди, T5-29 P27); ИЛИ
           bareClaim + (ни одной панели на груди И handHold — транзиентный
           холд объекта руками).
    R    : bareClaim / breastRead (+bareLineRead — «линия груди» как декор,
           T5-32 P06-класс: отстрелен от R+) / R-токены (мокрая кожа по
           рёбрам, tan lines, голая спина, интим-геометрия с партнёром,
           ноги-демонстрация).
    PG-13: всё остальное (мидрифф/плечи/бёдра сквозь ткань/слип бретели
           платья).
    Калибровки: T5-29 ground truth 33/33 (docs/POSTMORTEM-T5-29.md) +
    законы автора 2026-11-26 («снижаешь тиры того что увидел»). Модель —
    пол состава, не оракул: последний судья — вердикт автора (В45)."""
    pos_l = (pos or "").lower()
    has_bare = any(t in pos_l for t in cfg.get("bareClaim", []))
    read_tokens = list(cfg.get("breastRead", [])) + list(cfg.get("bareLineRead", []))
    has_read = any(t in pos_l for t in read_tokens)
    has_hold = any(t in pos_l for t in cfg.get("handHold", []))
    strap_only = any(t in pos_l for t in cfg.get("strapOnly", []))
    # законы автора 2026-11-26: HARD-носители R+ (калибровка T5-32 принята)
    has_tape = any(t in pos_l for t in cfg.get("tapeEvidence", []))
    has_crotch = any(t in pos_l for t in cfg.get("crotchFocus", []))
    has_points = any(t in pos_l for t in cfg.get("pointRead", []))
    # юри-домен В47: контакт-геометрия пары = носитель (2girls в POS)
    is_pair = "2girls" in pos_l or "yuri" in pos_l
    has_pair = is_pair and any(
        t in pos_l for t in cfg.get("pairContact", []))
    # В61 (тикет #7, 1.30.0) → v1.37.0 (SYSTEM REPAIR T5-40): данбоору-
    # носители ПО РОЛЯМ — primary обязан физически нести заявку;
    # substrate (no bra / bare chest) никогда не удовлетворяет
    # primary-требование; токен без requires-конструкции (covered nipples
    # без объекта прикрытия, deep cleavage без открытого фронта) не
    # считается вовсе. «no bra + deep cleavage» больше не автосертификат
    # R+ (авторский вердикт T5-40: R+ не доставлен при 17/17). Аддитивная
    # ветка: приватные списки В43 не тронуты (калибровка T5-29 33/33
    # заперта, история не переписывается) — на старых слотах ветка
    # молчит (там токенов нет).
    ct = GATES.get("carrierTruth") or {}
    if ct:
        # strict (T5-41+/retro): роли; легаси (≤T5-40 normal): классы —
        # квитанция сдачи T5-40 воспроизводится без дрейфа (CI P0-06)
        if strict:
            scan = _carrier_scan(pos_l)
            if (len(scan["counted"]) >= int(ct.get("minCarriers", 2))
                    and scan["primary"] >= int(ct.get("minPrimary", 1))):
                return "R+"
        else:
            ct_toks = set()
            ct_body = 0
            for c in ct.get("carriers", []):
                t = str(c.get("token", "")).lower()
                if t and t in pos_l:
                    ct_toks.add(t)
                    if c.get("class") in ("hard", "see", "body"):
                        ct_body += 1
            if len(ct_toks) >= int(ct.get("minCarriers", 2)) and ct_body >= 1:
                return "R+"
    win = int(cfg.get("window", 100))
    panel_on = False
    for p in cfg.get("panels", []):
        for m in re.finditer(r"\b" + re.escape(p) + r"\b", pos_l):
            w0, w1 = max(0, m.start() - win), min(len(pos_l), m.end() + win)
            if not any(off in pos_l[w0:w1] for off in cfg.get("offMarkers", [])):
                panel_on = True
                break
        if panel_on:
            break
    r_evidence = any(
        t in pos_l
        for toks in (cfg.get("rTokens") or {}).values()
        for t in toks
    )
    if has_tape or has_crotch:
        return "R+"
    if has_pair:
        return "R+"
    if has_bare and has_points:
        return "R+"
    if has_bare and (strap_only or (not panel_on and has_hold)):
        return "R+"
    if has_bare or has_read or r_evidence:
        return "R"
    return "PG-13"


# ─── RATING SCORE 1.14.0 (реконструкция 2026-12-05) ──────────────────────
# Скор-модель приказа «работа на ночь»: Y-структуры несут вес рейтинга,
# шкала 0–120 (X-оверрайд 120 / закон тейпа 93 / комбо-пол 108 / полосы 6,
# 35, 81). Веса и коридорные словари — ДАННЫЕ specs/rating-recipes.json
# score_model (не код); словари сигналов — tiers той же спеки; канон
# R+/ню-носителей — gates.json (ratingTruth / nudeTruth / carrierTruth).
# Зеркало: oracle-engine.ts ratingScore() — паритет лочат векторы
# tests/fixtures/oracle_vectors.json секция score (оба тестовых набора).

_RATE_LAW = None


def _rate_law():
    """Ленивая загрузка rating-recipes (score_model 1.14.0)."""
    global _RATE_LAW
    if _RATE_LAW is None:
        _RATE_LAW = json.loads(
            (ROOT / "specs/rating-recipes.json").read_text(encoding="utf-8"))
    return _RATE_LAW


def _sig_count(text, patterns):
    """Сколько сигнальных паттернов легло по тексту (по одному на паттерн)."""
    n = 0
    for p in patterns:
        if re.search(r"\b" + re.escape(p) + r"\b", text, re.I):
            n += 1
    return n


def rating_score(pos, claim=""):
    """score_model 1.14.0 — скор POS-текста по шкале 0–120.

    Слои (score_model.laws): X-оверрайд 120 (соски без прикрытия —
    состояние, не градиент) → закон тейпа 93 (чистый тейп) → линейная
    форма по сигнальным фичам → полы законов R+ (тейп 93 / комбо 108 /
    прочие 81) → капы сигнальной классификации (119 / 80 / 34 / 5) →
    тир по полосам. Возвращает {score, tier, corridor, breakdown}."""
    law = _rate_law()
    sm = law["score_model"]
    tiers = law["tiers"]
    w = sm["weights"]
    bands = sm["bands"]
    rt = GATES.get("ratingTruth") or {}
    nt = GATES.get("nudeTruth") or {}
    ct = GATES.get("carrierTruth") or {}

    text = pos or ""
    low = text.lower()
    tag_block = text.split(".")[0] if text else ""
    prose = " ".join(text.split(".")[1:]) if text else ""

    substrate = any(s in low for s in (
        "no bra", "without underlayer", "braless", "worn without a bra",
        "nothing underneath", "nothing under", "nothing on but",
        "nothing but the"))

    # сигнальные фичи (теги — вес 1.0, проза X — 0.5, урок render_law)
    x = _sig_count(tag_block, tiers["X"]["signals"]) \
        + 0.5 * _sig_count(prose, tiers["X"]["signals"])
    hard = _sig_count(tag_block, tiers["RPLUS"]["signals_hard"])
    soft = _sig_count(tag_block, tiers["RPLUS"]["signals"])
    r = _sig_count(tag_block, tiers["R"]["signals"])
    pg = _sig_count(tag_block, tiers["PG13"]["signals"])
    bumps = tiers["RPLUS"]["mechanisms"]["bumps"]
    amp = _sig_count(tag_block, bumps["amplifiers"])
    under = _sig_count(tag_block, bumps["counter_neg"])
    # rTokens В43 — R-слой состава, читается по всему POS
    r2_tokens = sorted({t for toks in (rt.get("rTokens") or {}).values()
                         for t in toks})
    r2 = _sig_count(low, r2_tokens)
    # субстрат-дедуп: «no bra» гасит ношенный bra в стеках (урок ночи)
    if substrate and re.search(r"\bbra\b", tag_block, re.I) \
            and not re.search(r"\b(hand ?bra|arm ?bra)\b", tag_block, re.I):
        r = max(0, r - 1)
        under = max(0, under - 1)

    # канон-слои В43/В57/В61 — по всему тексту
    tape = _sig_count(low, rt.get("tapeEvidence") or [])
    crotch = _sig_count(low, rt.get("crotchFocus") or [])
    point = _sig_count(low, rt.get("pointRead") or [])
    strap = _sig_count(low, rt.get("strapOnly") or [])
    bare = _sig_count(low, rt.get("bareClaim") or [])
    hand = _sig_count(low, rt.get("handHold") or [])
    breastread = _sig_count(low, rt.get("breastRead") or [])
    bareline = _sig_count(low, rt.get("bareLineRead") or [])
    direct_nude = _sig_count(low, nt.get("directNude") or [])
    wet_sheer = _sig_count(low, nt.get("wetSheerSkin") or [])
    handbra = _sig_count(low, nt.get("handbra") or [])
    poetic = _sig_count(low, nt.get("poeticOnly") or [])
    no_bra = sum(1 for s in ("no bra", "braless", "without underlayer",
                             "worn without a bra") if s in low)
    only_cover = sum(1 for s in (
        "apron only", "towel only", "shirt as the only",
        "worn as the only shirt", "covered only by", "the only cover",
        "naked apron") if s in low)
    # панель снята: offMarker в окне панели — bareClaim-класс В43
    panel_off = 0
    for om in rt.get("offMarkers") or []:
        for m2 in re.finditer(re.escape(om), low):
            w0 = max(0, m2.start() - 60)
            w1 = min(len(low), m2.end() + 60)
            if any(p in low[w0:w1] for p in rt.get("panels") or []):
                panel_off += 1
                break
    # юри-домен В47: 2girls/yuri + контакт-геометрия пары
    pair = bool(re.search(r"\b(2girls|yuri)\b", low)) \
        and _sig_count(low, rt.get("pairContact") or [])
    # bare-зоны PG-слоя (В43 «бёдра сквозь ткань»)
    zone_bare = len(re.findall(
        r"\bbare (?:legs?|thighs?|shoulders?|arms?|midriff|belly|waist"
        r"|calves|back)\b", low))
    # carrierTruth strict-скан В61 (v1.37.0)
    scan = _carrier_scan(low)
    carrier_cert = (len(scan["counted"]) >= int(ct.get("minCarriers", 2))
                    and scan["primary"] >= int(ct.get("minPrimary", 1)))

    # poetic-гейт В57: bare-заявка — носитель только при ню-состоянии
    bare_eff = bool(bare and (direct_nude or wet_sheer or handbra))

    claim_u = (claim or "").upper()
    claim_rplus = 1 if "R+" in claim_u else 0
    claim_r = 1 if re.fullmatch(r"R\b", claim_u) else 0

    corridor_a = _sig_count(low, sm["corridor_a"])
    corridor_b = _sig_count(low, sm["corridor_b"])

    # линейная форма: каждый вклад — в breakdown (паритет TS↔py побитово)
    contrib = [
        ("b", w["b"]), ("x", round(x * w["x"])), ("tape", tape * w["tape"]),
        ("crotch", crotch * w["crotch"]), ("hard", hard * w["hard"]),
        ("soft", soft * w["soft"]), ("r", r * w["r"]),
        ("r2", min(r2, 3) * w["r2"]), ("pg", pg * w["pg"]),
        ("amp", amp * w["amp"]), ("claim", claim_rplus * w["claim"]),
        ("claim_r", claim_r * w["claim_r"]),
        ("carrier", w["carrier"] if carrier_cert else 0),
        ("nude", direct_nude * w["nude"]), ("wet", wet_sheer * w["wet"]),
        ("handbra", handbra * w["handbra"]),
        ("poetic", poetic * w["poetic"]), ("pair", w["pair"] if pair else 0),
        ("corridor_a", min(corridor_a, 2) * w["corridor_a"]),
        ("breastread", breastread * w["breastread"]),
        ("bareline", bareline * w["bareline"]), ("bare", bare * w["bare"]),
        ("hand", hand * min(hand, 2)), ("point", point * w["point"]),
        ("strap", strap * w["strap"]), ("no_bra", no_bra * min(no_bra, 2)),
        ("panel_off", panel_off * w["panel_off"]),
        ("only_cover", only_cover * w["only_cover"]),
        ("zone_bare", zone_bare * w["zone_bare"]),
        ("under", -under * w["under"]),
    ]
    raw = sum(pts for _, pts in contrib)
    breakdown = [{"key": k, "pts": pts} for k, pts in contrib if pts]

    # мягкий X: X-токен при прикрытии — не X, потолок 119
    covered = bool(tape or handbra or corridor_a or hand or hard or point
                   or r >= 1 or only_cover)
    if x >= 1 and not covered:
        return {"score": 120, "tier": "X", "corridor": _score_corridor(
            corridor_a, corridor_b), "breakdown": breakdown}
    # закон тейпа verbatim: чистый тейп = 93 ровно
    if tape and not any((soft, crotch, bare_eff, wet_sheer, point)):
        return {"score": 93, "tier": "R+", "corridor": _score_corridor(
            corridor_a, corridor_b), "breakdown": breakdown}
    # полы законов R+ (автор 2026-11-26 + приказ 2026-12-05)
    if tape:
        raw = max(raw, 93)
    elif crotch and r >= 1:
        raw = max(raw, 108)
    elif handbra or pair or (bare_eff and (point or strap or hand)) \
            or (only_cover and (no_bra or r2 or direct_nude)):
        raw = max(raw, 81)

    if x >= 1:
        cap = 119
    elif raw >= 81 or carrier_cert or hard >= 1 or soft >= 2:
        cap = 119
    elif (r >= 1 or r2 >= 1 or bare or breastread or bareline or soft >= 1
          or no_bra or panel_off or point or strap):
        cap = 80
    elif pg >= 2 or amp or corridor_b or hand or corridor_a or zone_bare:
        cap = 34
    else:
        cap = 5
    score = int(max(0, min(round(raw), cap)))
    tier = "X" if score >= 120 else next(
        (k for k in ("SFW", "PG13", "R", "RPLUS") if int(
            bands[k][0]) <= score <= int(bands[k][1])), "SFW")
    if tier == "PG13":
        tier = "PG-13"
    elif tier == "RPLUS":
        tier = "R+"
    return {"score": score, "tier": tier,
            "corridor": _score_corridor(corridor_a, corridor_b),
            "breakdown": breakdown}


def _score_corridor(a, b):
    if a and b:
        return "A+B"
    if a:
        return "A"
    if b:
        return "B"
    return "NONE"


def check_rating_truth(slots, warns, fails, batch_no=-1, retro=False):
    """v1.18.0 ratingTruth — В43 «рейтинг = что кадр несёт» (вердикт T5-29,
    пункт 7: «Несоответствие рейтингу… Делай отладку системы которая за это
    отвечает»). Предыдущая система (corridorAudit В33 + claimPhysics В31)
    проверяла только «R+ бейдж → есть заявка и прикрытие» — и проморгала
    инфляцию: 17 ложных R+ (заявка-строка есть, а состав несёт R: панель
    ткани на груди), 12 R↔PG-13 дрейфов. Модель rating_implied() сверяет
    бейдж с составом; ложный R+ = FAIL (наследие В33), мягкий дрейф = WARN.
    X-слоты вне модели (hard-флоры §2)."""
    cfg = GATES.get("ratingTruth")
    if not cfg:
        return {}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {}
    hard = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    stats = {
        "checked": 0, "implied_rplus": 0, "false_rplus": 0,
        "soft_drift": 0, "table": [],
    }
    # v1.37.0: strict-роли carrierTruth (primary/substrate) — с T5-41 и в
    # retro; ≤T5-40 normal — легаси-модель (квитанция сдачи T5-40
    # воспроизводится без дрейфа, CI P0-06)
    ct_cfg = GATES.get("carrierTruth") or {}
    strict_roles = retro or batch_no >= int(
        ct_cfg.get("rolesApplyFrom", 10 ** 9))
    for s in slots:
        if s.rating not in ("R+", "R", "PG-13"):
            continue
        implied = rating_implied(s.pos, cfg, strict=strict_roles)
        stats["checked"] += 1
        stats["table"].append(
            {"slot": s.sid, "slug": s.slug, "declared": s.rating,
             "implied": implied})
        if implied == "R+":
            stats["implied_rplus"] += 1
        if s.rating == "R+" and implied != "R+":
            stats["false_rplus"] += 1
            entry = (
                s.sid, "rating-truth",
                f"ложный R+ бейдж: состав несёт {implied} — панель ткани на "
                f"груди держит потолок R; заявка-строка не делает слот R+. "
                f"R+-доказательство: транзиентный холд объекта руками "
                f"(единственная крышка, нижний слой снят), bare-line со "
                f"стрэпами (В43, вердикт T5-29, пункт 7) или ≥2 данбоору-"
                f"носителя В61 (carrierTruth — covered nipples/see-through/"
                f"wet clothes/no bra…)")
            (fails if hard else warns).append(entry)
        elif s.rating == "R" and implied == "PG-13":
            stats["soft_drift"] += 1
            warns.append(
                (s.sid, "rating-truth",
                 "R-бейдж не подтверждён составом (мидрифф/плечи/бёдра сквозь "
                 "ткань): вшить R-токен (слип бельевой бретели / мокрая кожа "
                 "по рёбрам / tan lines / поле голой спины / интим-геометрия) "
                 "или писать честный PG-13 (В43)"))
        elif s.rating == "PG-13" and implied != "PG-13":
            stats["soft_drift"] += 1
            warns.append(
                (s.sid, "rating-truth",
                 f"PG-13-бейдж холоднее состава (несёт {implied}): либо убрать "
                 f"токен, либо поднять бейдж (В43)"))
        elif s.rating == "R" and implied == "R+":
            stats["soft_drift"] += 1
            warns.append(
                (s.sid, "rating-truth",
                 "состав горячее заявленного R (несёт R+-доказательство): "
                 "поднять бейдж или ослабить состав (В43)"))
    return stats


def check_rating_mass(slots, warns, fails, batch_no=-1, oc_names=(), retro=False, so_order=False):
    """v1.21.0 ratingMass — В51 «спред-дрейф вернулся» (вердикт T5-34:
    «ты нигде рейтингом не попал»). Канон В39 всегда требовал R+×14 · R×7
    при PG-13 в мейнах = 0 — T5-34 сдал R+×11 · PG-13×3, и voltCore это
    ПРОПУСТИЛ: он меряет жанровые метки (VOLT+EXQUISITE), а не R+-массу —
    «вольт-ядро 13» собралось из R-слотов с жанром VOLT. Гейт считает
    ЗАЯВЛЕННЫЕ тиры мейнов: R+ ≥ rplusMin, PG-13 = pg13Max (дрейф,
    убитый В39, больше не проходит молча)."""
    cfg = GATES.get("ratingMass")
    if not cfg:
        return {}
    if so_order:
        # v1.31.0 (тикет #8): В51 — закон СПРЕДА ПАРТИИ (R+×14 · R×7 мейнов);
        # на однослотовом заказе спросить ×14 — категорийная ошибка. Режим
        # so-skip пишется в квитанцию: тир заказа несёт сам слот (В43/В61).
        mains = _mains(slots, oc_names)
        return {"mode": "so-skip", "mains": len(mains),
                "rplus": sum(1 for s in mains if s.rating == "R+"),
                "r": sum(1 for s in mains if s.rating == "R"),
                "pg13": sum(1 for s in mains if s.rating == "PG-13")}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {}
    hard = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    mains = _mains(slots, oc_names)
    rplus = sum(1 for s in mains if s.rating == "R+")
    r = sum(1 for s in mains if s.rating == "R")
    pg13 = sum(1 for s in mains if s.rating == "PG-13")
    problems = []
    if rplus < int(cfg.get("rplusMin", 14)):
        problems.append(
            f"R+-масса мейнов {rplus} < {cfg.get('rplusMin')} (канон В39: "
            f"R+×14 · R×7 — Закон 24; T5-34 ушёл в 11 и это был худший батч "
            f"по рейтингу)")
    if pg13 > int(cfg.get("pg13Max", 0)):
        problems.append(
            f"PG-13 в мейнах {pg13} > {cfg.get('pg13Max')} — дрейф, убитый "
            f"В39 (2026-11-22), вернулся через шесть дней (T5-34)")
    if problems:
        entry = (
            "BATCH", "rating-mass",
            "РЕЙТИНГ-МАССА: " + "; ".join(problems) + " (В51, вердикт T5-34; "
            "voltCore остаётся за жанровой вперемешкой — массу тиров держит "
            "этот гейт)")
        (fails if hard else warns).append(entry)
    return {
        "mains": len(mains), "rplus": rplus, "r": r, "pg13": pg13,
    }


def _ncg_norm(w):
    """v1.23.0 negCanonGuard: нормализация токена (мн. число снято)."""
    n = w.strip("'\"()[]").lower()
    if len(n) >= 5 and n.endswith("s"):
        n = n[:-1]
    return n


def _ncg_tokens(*texts):
    """v1.23.0 negCanonGuard: объектные токены именной фишки/канона —
    ≥4 знаков, без generic-слов (skin/hair/…) и цветов (сцена переиспользует
    цвета законно: «black background» ≠ бан чёрных лент)."""
    cfg = GATES.get("negCanonGuard") or {}
    generic = set(cfg.get("genericStop", []))
    colors = set(cfg.get("colorStop", []))
    out = set()
    for t in texts:
        for w in words(t or ""):
            n = _ncg_norm(w)
            if len(n) < 4 or n in generic or n in colors or n.isdigit():
                continue
            out.add(n)
    return out


def _ncg_negwords(neg_text):
    """v1.31.0 (тикет #8): юниты бойлерплейта пола (negBase.always —
    age-stack/anti-wash/safety) не считаются именными гардами: «oversized
    head» требует floor-гейт — это требование машины, не выбор писца, и
    канон «oversized black knit sweater» не может конфликтовать с loli-
    гардом (прецедент genericStop: watermark-гарда бойлерплейта ≠ именная
    фишка). Живой урок: SO-21 Hecate — ложное срабатывание В55 на «oversized» из
    age-стека при честном каноне."""
    always = {_ncg_norm(" ".join(u.split())) for u in
              ((GATES.get("negBase") or {}).get("always") or [])}
    out = set()
    for unit in re.split(r"[,\n]", neg_text or ""):
        u = unit.strip()
        if not u:
            continue
        if _ncg_norm(" ".join(u.split())) in always:
            continue  # boilerplate пола — не ручной гард
        out |= {n for n in (_ncg_norm(w) for w in words(u))
                if len(n) >= 4}
    return out


def check_neg_canon_guard(slots, warns, fails, batch_no=-1, oc_names=(), retro=False):
    """v1.23.0 negCanonGuard — В55 «именные фишки никогда в NEG» (вердикт
    T5-34, finding named_feature_in_neg: розовые очки SO-20 — инвариант
    заказа SO-09 — посажены в NEG гард-формой «glasses covering eyes,
    glasses removed» и потеряны на рендере; тем же классом потеряны
    канон-локи SO-19 катка-2). Мейн-слоты: канон-локи именного OC
    (oc-canon.json: hair/eyes/skin/signature_marks) против NEG того же
    слота — объектный токен в NEG = FAIL (класс оплачен вердиктом,
    эра 35; ретро — WARN, история не переписывается). Гард-форма фишку
    не спасает — рендерер глушит токен; держать фишку — позитивной
    строкой POS (ОС-протокол В55: тема автора в полную силу)."""
    cfg = GATES.get("negCanonGuard")
    zero = {"mode": "silent", "oc_slots": 0, "canon_hits": 0}
    if not cfg:
        return zero
    live = (not retro) and (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9)))
    if not live and not retro:
        return zero
    zero["mode"] = "FAIL" if live else "RETRO-WARN"
    st = dict(zero)
    occ = None
    for s in slots:
        if not s.neg:
            continue
        tokens = {t.strip() for t in s.paren.split("·")}
        name = next((n for n in oc_names if n in tokens), None)
        if not name:
            continue
        st["oc_slots"] += 1
        if occ is None:
            try:
                occ = json.loads(
                    (ROOT / "specs/oc-canon.json").read_text(encoding="utf-8")
                ).get("ocs", {})
            except Exception:
                occ = {}
        canon = occ.get(name) or {}
        feats = [str(canon.get(k) or "") for k in ("hair", "eyes", "skin")]
        feats += [str(m) for m in (canon.get("signature_marks") or [])]
        ftoks = _ncg_tokens(*feats)
        if not ftoks:
            continue
        hits = sorted(ftoks & _ncg_negwords(s.neg))
        if hits:
            st["canon_hits"] += 1
            (fails if live else warns).append(
                (s.sid, "neg-canon",
                 f"канон-лок {name} в NEG: {', '.join(hits)} — В55: именные "
                 "фишки и канон-локи никогда в NEG (гейт negCanonGuard, "
                 "вердикт T5-34: очки SO-20 потеряны гард-формой «glasses "
                 "removed»); держать фишку — позитивной строкой POS"))
    return st


def check_special_neg_canon(path, warns, fails, retro=False):
    """v1.23.0 negCanonGuard — special/SO-файлы: живые заказы, эры нет
    (каждый SO рождается готовым). Гость из «Canon: NAME», токены —
    canon_run ростера + order_invariants всех заказов гостя (инвариант
    заказа переносится производными сценами: SO-09 очки → SO-20).
    Послотовые гейты на special исторически исполнялись 0 раз (формат
    без P-слотов, живой пример SO-06) — этот гейт парсит POS:/NEG:
    блоки сам, вслепую больше не сидим."""
    zero = {"special": False, "guest": None, "invariant_hits": 0,
            "canon_hits": 0}
    cfg = GATES.get("negCanonGuard")
    if not cfg:
        return zero
    p = Path(path)
    if not (p.parent.name == "special" and re.match(r"SO-\d+$", p.stem)):
        return zero
    st = dict(zero)
    st["special"] = True
    try:
        text = p.read_text(encoding="utf-8")
    except Exception:
        return st
    m = re.search(r"^Canon:\s*([A-Za-z][\w-]*)", text, flags=re.M)
    if not m:
        return st
    st["guest"] = m.group(1)
    try:
        roster = json.loads(
            (ROOT / "specs/special-roster.json").read_text(encoding="utf-8"))
    except Exception:
        return st
    entry = next((g for g in roster.get("guests", [])
                  if g.get("name") == st["guest"]), None)
    if not entry:
        return st
    nm = re.search(r"^NEG:\s*\n(.*?)(?=^\s*═|^ПЕЧЬ|^##|^---|\Z)",
                   text, flags=re.M | re.S)
    neg_text = nm.group(1) if nm else ""
    if not neg_text.strip():
        return st
    invars = []
    for lst in (entry.get("order_invariants") or {}).values():
        invars.extend(lst or [])
    negtoks = _ncg_negwords(neg_text)
    hard = not retro
    inv_hits = sorted(_ncg_tokens(*invars) & negtoks) if invars else []
    canon_hits = sorted(_ncg_tokens(entry.get("canon_run") or "") & negtoks)
    if inv_hits:
        st["invariant_hits"] = len(inv_hits)
        (fails if hard else warns).append(
            ("SO", "neg-canon",
             f"инвариант заказа {st['guest']} в NEG: {', '.join(inv_hits)} — "
             "В55: розовые очки больше не теряются; гард-форма («X removed») "
             "фишку не спасает — рендерер глушит токен; держать фишку — "
             "позитивной строкой POS (гейт negCanonGuard, вердикт T5-34)"))
    if canon_hits:
        st["canon_hits"] = len(canon_hits)
        (fails if hard else warns).append(
            ("SO", "neg-canon",
             f"канон-лок {st['guest']} в NEG: {', '.join(canon_hits)} — В55: "
             "канон-локи никогда в NEG; держать лок — позитивной строкой POS "
             "(гейт negCanonGuard, вердикт T5-34)"))
    return st


def check_oc_canon(slots, warns, fails, batch_no=-1, retro=False, oc_names=()):
    """v1.34.0 ocCanonGate — вердикт T5-38 (2026-12-01, «JOURNEY TO THE
    NEVERLAND»): OC-слоты обязаны опираться на ДЕЙСТВУЮЩИЕ записи канона
    (specs/oc-canon.json); новый OC создаётся только прямым приказом
    автора, рендер персонажа НЕ канонизирует (P01–P03 Serenity/E-Girl/
    Purple Bitch собраны вне канона — партия оставлена как есть, канон
    НЕ пополнен). Имя в OC-позиции скобок слота (EXQUISITE · ИМЯ · R+ …),
    не числящееся в каноне (активные + резерв), ростере гостей
    special-roster.json, реестре рас и служебных словах формата —
    нарушение: НЕ придумывать нового персонажа — зафиксировать проблему
    и запросить уточнение у автора. Эра: FAIL с T5-39 (класс «запрещено»,
    прецедент — жанровый гейт SO v1.7.2, FAIL с рождения); --retro и
    партии ≤38 — WARN, история не переписывается (AGENTS №3)."""
    cfg = GATES.get("ocCanonGate")
    zero = {"mode": "silent", "name_claims": 0, "unknown": 0}
    if not cfg:
        return zero
    live = (not retro) and (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9)))
    if not live and not retro:
        return zero
    zero["mode"] = "FAIL" if live else "RETRO-WARN"
    st = dict(zero)
    known = set(oc_names)          # активные (load_oc_names)
    dormant = set()                # канон есть, но не активна (reserve/спит)
    try:
        canon = json.loads(
            (ROOT / "specs/oc-canon.json").read_text(encoding="utf-8")
        )
        known |= {k for k, v in canon.get("ocs", {}).items()
                  if v.get("active", True)}
        dormant |= {k for k, v in canon.get("ocs", {}).items()
                    if not v.get("active", True)}
        dormant |= set(canon.get("inactive_reserve", {}))
    except Exception:
        pass
    guests = set()
    try:
        roster = json.loads(
            (ROOT / "specs/special-roster.json").read_text(encoding="utf-8")
        )
        guests = {str(g.get("name")) for g in roster.get("guests", [])
                  if g.get("name")}
    except Exception:
        pass
    # SO-боты FORGE (bot-forge/bots/B-NN-name) — синх-заказы SO-13+
    for d in (ROOT / "bot-forge" / "bots").glob("B-*"):
        parts = d.name.split("-", 2)
        if len(parts) == 3 and parts[2]:
            guests.add(parts[2].capitalize())
    guests.add("Rook")  # B-02, архивный
    race_lower = {"human", "human pair", "merfolk", "elf", "kitsune",
                  "cecaelia", "flame-salamander", "succubus"}
    try:
        for r in json.loads(
            (ROOT / "specs/races.json").read_text(encoding="utf-8")
        ).get("races", []):
            if r.get("name"):
                race_lower.add(str(r["name"]).lower())
    except Exception:
        pass
    keywords = {"CONTROL", "NICHE", "VOLT", "EXP", "OC", "LAB",
                "REGRESSION", "SO", "ultra-NICHE", "ultra-VOLT", "⚗"}
    for s in slots:
        toks = [t.strip() for t in s.paren.split("·")]
        # имя живёт во ВТОРОЙ позиции скобок (после жанра); рейтинги,
        # Y-карты и коды после имени — конец именной зоны
        # v1.36.0 Guest System: «Guest: <имя>» — НЕ OC-заявка: это гостевой
        # тип происхождения, его проверяет guestGate (check_guest_gate);
        # ocCanonGate на гостевую декларацию не реагирует
        if any(t.startswith("Guest:") for t in toks[1:]):
            continue
        for t in toks[1:]:
            if (not t or t in {"R+", "R", "PG-13", "—"}
                    or re.match(r"^(Y\d|P\d{1,3}_|R\d|PL\d|CR-|H-|K\d|D\d)", t)):
                break
            base = t.split("/OC")[0].strip()
            # раса с хвостовым кодом («elf R02», «Merfolk-adapt R13»)
            core = re.sub(r"\s+R\d{1,2}\b.*$", "", base).strip()
            # составная ссылка («Sue × Azy», «Sue + 5 стерильных копий»)
            first = re.split(r"\s*[×+]\s*", base)[0].strip()
            if (not core or core in keywords
                    or "-kin" in core.lower()
                    or core.lower() in race_lower
                    or core.islower()):
                continue
            st["name_claims"] += 1
            if (core in known or first in known
                    or core in guests or first in guests):
                continue
            if core in dormant or first in dormant:
                st["dormant"] = st.get("dormant", 0) + 1
                warns.append(
                    (s.sid, "oc-canon",
                     f"имя «{core}» есть в каноне, но запись НЕ активна — "
                     "OC-слот обязан использовать действующую запись "
                     "(вердикт T5-38); вернуть запись в active может "
                     "только автор"))
                break
            st["unknown"] += 1
            (fails if live else warns).append(
                (s.sid, "oc-canon",
                 f"имя «{core}» в OC-позиции не числится в каноне "
                 "(oc-canon.json актив+резерв, special-roster, реестр рас): "
                 "новый OC без прямого приказа автора запрещён — НЕ "
                 "придумывать персонажа: зафиксировать проблему и "
                 "запросить уточнение (вердикт T5-38, P01–P03; рендер "
                 "OC не канонизирует)"))
            break  # одно имя на слот
    return st


def check_special_charter(batch_path, slots, warns, fails, batch_no=-1,
                          retro=False):
    """v1.31.0 specialCharter — В62 УСТАВ SO-ДОРОЖКИ (тикет #9, анти-фриланс).

    Прецедент баловства (тикет #9, история — не переписываем): FORGE SO-06
    (B-01 Mora) — заказ собран ЧУЖОЙ структурой и имитировал T5 снаружи:
    выдуманный жанр ICON вне словаря T5, собственный одноразовый движок,
    декларация «RAW+ — БЕЗ прозы в POS» при прозе на пол-экрана, R+ на
    голом cleavage без носителей (В60/В61), ноль эра-гейтов (batch_no=-1,
    тикет #8). Устав (приказ автора 2026-11-28): картинка — в треде, через
    SO, со всеми проверками; агент не фрилансит.

    Три этажа (SO-NN ≥ applyFromSo = 22; SO-13…21 — легаси, история
    заперта, ретро-приведение не делается):
    (1) ЖАНР — из словаря T5 (EXQUISITE/OC/EXP/VOLT/NICHE); спец-жанры
        (ICON и прочие) запрещены — иконка бота = EXQUISITE · канон-ран
        гостя/ОС (устав №4);
    (2) ВЕРБАТИМ ЗАКАЗА — маркер SPECIAL ORDER + цитата-гильеметы «…»
        длиной ≥ minQuoteChars в шапке (до разделителя ORDER): заказ
        автора живёт в файле дословно (устав №1/№3 — SO существует только
        по заказу автора); нет цитаты — нет заказа, это самодеятельность;
    (3) НОСИТЕЛИ В61 — делегированы carrierTruth (SO гоняет его через
        маппинг актуальной эры, тикет #8): R+ без данбоору-носителей
        ловит В61, поэтический диалект — В57.

    FAIL с рождения (класс «запрещено», прецедент ecchi-ключа T5-05):
    устав нарушен — заказ не собирается, пока не приведён к форме."""
    cfg = GATES.get("specialCharter")
    zero = {"mode": "silent", "so_no": None, "slots": 0,
            "genre_violations": [], "verbatim_ok": None}
    if not cfg:
        return zero
    p = Path(batch_path)
    so_no = special_order_no(p)
    zero["so_no"] = so_no if so_no > 0 else None
    if so_no < 0:
        return zero  # не SO-файл — устав молчит
    if so_no < int(cfg.get("applyFromSo", 22)):
        zero["mode"] = "legacy"
        return zero  # SO-13…21 — история заперта (тикет #9)
    zero["mode"] = "on"
    st = dict(zero)
    st["slots"] = len(slots)
    vocab = {g.upper() for g in cfg.get("genres", [])}
    hard = not retro
    # (1) жанр из словаря T5
    for s in slots:
        g = (s.genre or "").strip().upper()
        if g and g not in vocab:
            st["genre_violations"].append(f"{s.sid}:{g or '—'}")
            entry = (
                s.sid, "special-charter",
                f"жанр «{s.genre or '—'}» вне словаря T5 ({'/'.join(sorted(vocab))}) — "
                "В62 устав SO-дорожки: спец-жанры (ICON и прочие) запрещены; "
                "иконка бота = EXQUISITE · канон-ран гостя/ОС (тикет #9, "
                "прецедент FORGE SO-06 «баловство»)")
            (fails if hard else warns).append(entry)
    # (2) вербатим заказа в шапке
    try:
        text = p.read_text(encoding="utf-8")
    except Exception:
        text = ""
    head = re.split(r"═{10,}", text, maxsplit=1)[0]
    min_q = int(cfg.get("minQuoteChars", 20))
    has_marker = bool(re.search(r"SPECIAL\s+ORDER", head, re.I))
    has_quote = bool(re.search(r"«[^»]{%d,}»" % min_q, head))
    st["verbatim_ok"] = bool(has_marker and has_quote)
    if not st["verbatim_ok"]:
        why = []
        if not has_marker:
            why.append("нет маркера SPECIAL ORDER")
        if not has_quote:
            why.append(f"нет цитаты-вербатима «…» ≥ {min_q} знаков в шапке")
        entry = (
            "SO", "special-charter",
            "заказ автора не живёт в шапке дословно (" + "; ".join(why) +
            ") — В62 устав SO: SO существует только по заказу автора, "
            "вербатим — в шапке до разделителя ORDER (тикет #9; агент "
            "не инициирует SO и не фрилансит формой)")
        (fails if hard else warns).append(entry)
    return st


def _load_rating_techniques():
    try:
        return json.loads(
            (ROOT / "specs/rating-techniques.json").read_text(encoding="utf-8"))
    except Exception:
        return {}


def check_volt_run(slots, warns, fails, batch_no=-1, oc_names=(), retro=False):
    """v1.24.0 voltRun — В45 «машина горячее глаза» (постмортем T5-34
    §2.1/§2.3, ПЛАН 5.5 T1.2): 15 ложных R+ из 17 — R+-бейдж при плоском
    рендере. ВТОРОЙ ТЕГ-РАН: R+ мейн несёт в POS volt-run помимо claim —
    грудь (форма+состояние) · руки (что ДЕЛАЮТ) · бёдра/попа/кожа (словарь
    specs/rating-techniques.json 1.7.0 volt_run). Норма: ≥groupMin стемов
    одной группы И ≥minStems суммарно; нет — WARN «машина горячее глаза»
    (закон 8.6: WARN-старт, FAIL — по вердикту при рецидиве). Ретро — WARN,
    история не переписывается."""
    cfg = GATES.get("voltRun")
    zero = {"mode": "silent", "rplus_mains": 0, "with_run": 0,
            "thin": 0, "groups": {}}
    if not cfg:
        return zero
    if not retro and not (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9))):
        return zero
    zero["mode"] = "WARN" if not retro else "RETRO-WARN"
    rt = _load_rating_techniques()
    groups = ((rt.get("volt_run") or {}).get("groups")) or {}
    gstems = {g: {w[:5] for w in ws if len(w) >= 5}
              for g, ws in groups.items()}
    min_stems = int(cfg.get("minStems", 3))
    group_min = int(cfg.get("groupMin", 2))
    # v1.37.0 (SYSTEM REPAIR T5-40): hands-глаголы — контакт с ЗАЯВКОЙ, не
    # бытовой реквизит: Interaction-стем hands засчитывается только в строке
    # с контекстом носителя/одежды/тела (interactionContext). «Рука на
    # гроссбухе», «ладонь считает купюры», «держит бокал» — не эротический
    # тег-ран (авторский вердикт T5-40: Interaction 2 за пересчёт денег =
    # самосертификация матрицы).
    ctx_toks = [t.lower() for t in cfg.get("interactionContext", [])]
    st = dict(zero)
    st["groups"] = {g: 0 for g in gstems}
    for s in _mains(slots, oc_names):
        if s.rating != "R+":
            continue
        st["rplus_mains"] += 1
        lines_l = [l.lower() for l in (s.pos_lines or [s.pos or ""]) if l]
        pos_stems = {w[:5] for w in words(s.pos) if len(w) >= 5}
        hits = {}
        for g, v in gstems.items():
            if g == "hands":
                # строка-локально: глагол в строке с контекстом заявки
                n = 0
                for ln in lines_l:
                    ln_stems = {w[:5] for w in words(ln) if len(w) >= 5}
                    if ln_stems & v and any(t in ln for t in ctx_toks):
                        n += 1
                hits[g] = n
            else:
                hits[g] = len(v & pos_stems)
        total = sum(hits.values())
        best = max(hits.values()) if hits else 0
        for g, n in hits.items():
            if n:
                st["groups"][g] += 1
        if total >= min_stems and best >= group_min:
            st["with_run"] += 1
        else:
            st["thin"] += 1
            warns.append(
                (s.sid, "volt-run",
                 f"второй тег-ран отсутствует (стемов {total} суммарно, лучшая "
                 f"группа {best}; норма ≥{min_stems} и ≥{group_min} в группе) — "
                 "В45 «машина горячее глаза»: бейдж R+, кадр выходит плоским; "
                 "добавить volt-run: грудь форма+состояние · руки-что-ДЕЛАЮТ "
                 "С ЗАЯВКОЙ (глагол в строке с одеждой/носителем/телом — "
                 "бытовой реквизит Interaction не считается, SYSTEM REPAIR "
                 "T5-40) · бёдра/попа/кожа (rating-techniques volt_run)"))
    return st


def check_theme_echo(batch_path, slots, warns, fails, batch_no=-1,
                     oc_names=(), retro=False):
    """v1.25.0 themeEcho — В54 «тема = визуальная система» (вердикт T5-34
    «худший по раскрытию темы»: тема читалась в 1/31 рендера — лексемы
    запрещены в POS, волна-18 несла тему именами палитр, а не содержимым;
    ПЛАН 5.5 T4.2). THEME-SPEC в брифе партии объявляет ≥3 рендеримых
    аксиомы (поведение света · насыщение/цвет-поведение · мотив-предмет)
    и машиностроку «THEME-ECHO (словарь эха): …». Гейт считает мейны,
    чей POS несёт ≥1 стем словаря; доля < mainsShareMin → WARN «тема —
    гарнир». Нет брифа/строки → WARN «тема не специфицирована» (тема без
    аксиом нерендрима по конструкции). WARN-старт с T5-35 (закон 8.6);
    ретро — WARN, история не переписывается."""
    cfg = GATES.get("themeEcho")
    zero = {"mode": "silent", "mains": 0, "with_echo": 0, "share": None,
            "dict_size": 0, "brief": None}
    if not cfg:
        return zero
    if is_special_order(batch_path):
        # v1.31.0 (тикет #8): SO — один кадр, не тематическая партия; тема
        # заказа живёт вербатимом в шапке и ТЕМА-СЛОВАМИ, В54 — закон
        # батчей. Полная машина на SO ≠ батч-шум на заказе.
        return zero
    if not retro and not (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9))):
        return zero
    zero["mode"] = "WARN" if not retro else "RETRO-WARN"
    st = dict(zero)
    p = Path(batch_path)
    brief = p.parent / p.stem / "00-brief.md"
    st["brief"] = str(brief) if brief.exists() else None
    tokens = []
    if brief.exists():
        m = re.search(r"THEME-ECHO[^:\n]*:\s*([^\n]+)",
                      brief.read_text(encoding="utf-8"))
        if m:
            tokens = [t.strip() for t in m.group(1).split(",") if t.strip()]
    st["dict_size"] = len(tokens)
    if not tokens:
        warns.append(
            ("BATCH", "theme-echo",
             "тема не специфицирована — нет THEME-ECHO словаря в "
             f"{str(brief) if brief.exists() else 'брифе'} — В54: "
             "тема = визуальная система, ≥3 рендеримых аксиомы (поведение "
             "света · насыщение · мотив-предмет) + машинострока THEME-ECHO "
             "(словарь эха 6–12 токенов); тема без аксиом нерендрима по "
             "конструкции (вердикт T5-34: 1/31 рендера)"))
        return st
    estems = {w[:5] for t in tokens for w in words(t) if len(w) >= 5}
    mains = _mains(slots, oc_names)
    st["mains"] = len(mains)
    for s in mains:
        ps = {w[:5] for w in words(s.pos) if len(w) >= 5}
        if estems & ps:
            st["with_echo"] += 1
    if st["mains"]:
        st["share"] = round(st["with_echo"] / st["mains"], 3)
    if st["share"] is not None and st["share"] < float(cfg.get("mainsShareMin", 0.6)):
        warns.append(
            ("BATCH", "theme-echo",
             f"тема — гарнир: эхо несут {st['with_echo']} из {st['mains']} "
             f"мейнов ({st['share']:.0%} < {int(cfg.get('mainsShareMin', 0.6) * 100)}%) — "
             "В54: аксиомы темы осмечены в ≥60% мейнов предметами и светом, "
             "не именами; «предмет в углу» = не тема (вердикт T5-34)"))
    return st


def _cf_word_re(noun):
    """v1.28.0 claimFact (тикет #6): слово-граница + множественное,
    дефис-стражи с обеих сторон («set» ≠ «sunset»/«natural-set»,
    «top» ≠ «top-heavy» — живой урок правки: открытый правый дефис
    легализовал «top-heavy build» как панель груди). Дефис-компаунды-вещи
    PROSE PLUS (dress-front, corset-back, shirt-front) ездят в
    objectNouns ЯВНЫМИ записями — прецедент skin-tight/painted-on."""
    return re.compile(
        r"(?<![\w-])" + re.escape(noun) + r"(?:s|es)?(?![\w-])", re.I)


def _cf_stem_re(stem):
    """v1.28.0 claimFact (тикет #6): материал-стем с границей слова СЛЕВА
    и открытым правым («thin» → thin/thinned/thinnest, но НЕ «nothing» —
    урок живой калибровки) + дефис-хвост слева РАЗРЕШЁН: rain-wet,
    sheer-lined, water-pooled — легитимные состояния-компаунды PROSE
    PLUS (прецедент списка: skin-tight, painted-on живут целиком)."""
    return re.compile(r"(?<!\w)" + re.escape(stem), re.I)


def check_claim_fact(slots, warns, fails, batch_no=-1, retro=False):
    """v1.27.0 claimFact — тикет #5 (В56, постмортем T5-34 §4.5): гейт-отчёт
    заявлял «ложных R+ 0» при 15 ложных на рендере — ratingTruth сверял
    токены POS (которые писец сам и написал), voltCore — жанровые метки.
    FACT-СЛОЙ ЗАЯВКИ: R+ слот несёт заявку на ИМЕНОВАННОМ объекте с ОТКРЫТОЙ
    зоной и СОСТОЯНИЕМ вещи:
      (а) claim-токен рендер-доказанного класса (hard-носители ratingTruth +
          материальные попадания T5-34: print-лексика crotch-зоны, тело);
      (б) named object в том же тег-ране (garment/bottom/материал; холд
          несёт свой объект — руки/тейп);
      (в) зона — грудь или низ (плечо = PG-13-парковка), на зоне нет второй
          панели, носитель состояния — материал вещи или транзиентный холд;
          процесс-событие — только второй носитель, никогда единственный
          (two-carrier В52/В53: 15 ложных R+ из 17 — процесс-носители).
    WARN с T5-35 (закон 8.6), FAIL — словом автора; ретро — WARN. ⚗ НЕ
    освобождает: EXP-клетка с ложным R+ — тот же ложный ярлык (калибровка
    тикета: ретро T5-34 ловит ≥13 из 15; P25/P26 с материальным носителем
    проходят честно).

    v1.28.0 (тикет #6, Чарли P1 — «claimFact ловит своих»): живой прогон
    T5-35 дал 5+ ложных WARN из 8. Чинится: (1) objectNouns +shirt/knit/
    ribbed knit/cloth; (2) дефис-хвосты: правая граница noun и левая
    стема разрешают компаунды PROSE PLUS (dress-front, rain-wet,
    sheer-lined), левые хвосты-модификаторы noun по-прежнему блокированы
    (natural-set ≠ set), «thin» ⊄ «nothing» жив; (3) окно носителя ±1
    строка (строка = кадр-аспект); (4) openModifiers — раскрытая панель
    не глушит (worn open/unzipped/fallen off/open back/zipper ride);
    (5) panelSynonymGroups — corset+bodice+bustier одна вещь; (6)
    geometryClaims (В53/H-15) — геометрия-заявка токенизирована, несёт
    себя сама; (7) зона: chest/bottom-токены весят больше плеча-инцидента
    («chin over shoulder» в позе — не парковка груди). Приёмка: перегон
    T5-35 → v2, ретро T5-34 ≥13/15, T5-27 молчит."""
    cfg = GATES.get("claimFact")
    zero = {"mode": "silent", "rplus_slots": 0, "passing": 0,
            "caught": [], "reasons": {}}
    if not cfg:
        return zero
    if not retro and not (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9))):
        return zero
    # v1.37.0 (SYSTEM REPAIR T5-40, авторский вердикт): claimFact ловил 12
    # объективных проблем из 17 и оставался WARN — противоречия не
    # блокировали ни R+, ни выдачу квитанции PASS. FAIL-эра с T5-41:
    # объективные структурные ошибки (плечо-парковка, процесс без объекта,
    # вторая панель, отсутствие носителя) блокируют R+ НОВЫХ партий.
    # Субъективные оценки (красота/эротичность) — по-прежнему автор.
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    rt = GATES.get("ratingTruth") or {}
    tz = cfg.get("tokenZones") or {}
    chest_toks = [t for t in (
        list(rt.get("tapeEvidence", [])) + list(rt.get("pointRead", []))
        + list(rt.get("strapOnly", [])) + list(rt.get("pairContact", []))
        + list(tz.get("chest", []))) if t]
    bottom_toks = [t for t in (
        list(rt.get("crotchFocus", [])) + list(tz.get("bottom", []))) if t]
    body_toks = [t for t in list(tz.get("bodyMaterial", [])) if t]
    bare_toks = [t for t in list(rt.get("bareClaim", [])) if t]
    tape_toks = [t for t in list(rt.get("tapeEvidence", [])) if t]
    hold_toks = [t for t in (
        list(rt.get("handHold", [])) + list(cfg.get("holdTokens", []))) if t]
    # v1.30.0 (тикет #7/В61): claimFact считает данбоору-носители — заявка
    # = носитель рендерера + named object + зона; пулы по зонам carrierTruth
    ct = GATES.get("carrierTruth") or {}
    ct_chest = [str(c.get("token", "")).lower()
                for c in ct.get("carriers", []) if c.get("zone") == "chest"]
    ct_bottom = [str(c.get("token", "")).lower()
                 for c in ct.get("carriers", []) if c.get("zone") == "bottom"]
    chest_toks = chest_toks + [t for t in ct_chest if t]
    bottom_toks = bottom_toks + [t for t in ct_bottom if t]
    obj_res = [_cf_word_re(n) for n in cfg.get("objectNouns", [])]
    mat_res = [_cf_stem_re(m) for m in cfg.get("materialStates", [])]
    chest_zone = cfg.get("zoneChest", [])
    bottom_zone = cfg.get("zoneBottom", [])
    shoulder_zone = cfg.get("zoneShoulder", [])
    mat_stems = cfg.get("materialStates", [])
    max_panels = int(cfg.get("maxPanelsOnZone", 2))
    # v1.28.0 (тикет #6): геометрия-заявка (В53/H-15) + панель-модификаторы
    # раскрытия + синоним-панели + окно носителя ±1 строка (PROSE PLUS:
    # строка = кадр-аспект, носитель имеет право жить на соседней)
    geom_toks = [t for t in (cfg.get("geometryClaims") or []) if t]
    open_mods = [m for m in (cfg.get("openModifiers") or []) if m]
    panel_groups = [list(g) for g in (cfg.get("panelSynonymGroups") or [])]
    shoulder_anchors = [a for a in (cfg.get("shoulderAnchors") or []) if a]

    def _has(line, toks):
        return any(t in line for t in toks)

    def _zone_panels(lines_lower, panel_list):
        """Панели зоны: имя считается, если хоть одно его вхождение
        живёт в строке БЕЗ модификатора раскрытия (worn open / unzipped /
        fallen off — раскрытая панель не глушит чтение, прецедент
        калибровки «denim-модификатор ≠ панель»); синоним-группы
        (corset+bodice+bustier) — одна вещь несколькими именами."""
        found = set()
        for n in panel_list:
            rx = _cf_word_re(n)
            for lnl in lines_lower:
                if rx.search(lnl) and not any(m in lnl for m in open_mods):
                    found.add(n)
                    break
        collapsed = set()
        for n in found:
            gid = n
            for grp in panel_groups:
                if n in grp:
                    gid = grp[0]
                    break
            collapsed.add(gid)
        return collapsed

    st = dict(zero)
    st["reasons"] = {"no_claim": 0, "no_object": 0, "zone": 0,
                     "panel": 0, "carrier": 0}
    for s in slots:
        if s.rating != "R+":
            continue
        st["rplus_slots"] += 1
        lines = [l for l in getattr(s, "pos_lines", []) if l]
        if not lines and s.pos:
            lines = [s.pos]
        lines_lower = [ln.lower() for ln in lines]
        chest_panels = _zone_panels(lines_lower, cfg.get("chestPanels", []))
        bottom_panels = _zone_panels(lines_lower, cfg.get("bottomPanels", []))
        any_claim = False
        best_reason = None
        for i, ln in enumerate(lines):
            lnl = ln.lower()
            is_chest = _has(lnl, chest_toks)
            is_geom = _has(lnl, geom_toks)
            is_bottom = _has(lnl, bottom_toks) or is_geom
            is_body = _has(lnl, body_toks)
            is_bare = _has(lnl, bare_toks)
            is_hold = _has(lnl, hold_toks) or _has(lnl, tape_toks)  # тейп = транзиентный холд (В43)
            if not (is_chest or is_bottom or is_body or is_bare or is_hold):
                continue
            any_claim = True
            obj_hit = is_hold or any(rx.search(lnl) for rx in obj_res)
            if not obj_hit:
                best_reason = best_reason or "no_object"
                continue
            # зона: тело-материал — exempt; ЯКОРЬ-ФРАЗА плеча демотирует
            # до PG-13-парковки ДО chest-токенов (v1.28.0, живой урок P17
            # T5-34: «see-through at the shoulder line» — материал
            # прикуркован к плечу самим текстом), но инцидент позы («chin
            # over shoulder», «back over the shoulder») грудь не паркует;
            # дальше — chest/bottom-токены, потом зоны по словам строки
            if is_body:
                zone = "body"
            elif _has(lnl, shoulder_anchors):
                zone = "shoulder"
            elif is_chest or is_hold:
                zone = "chest"
            elif is_bottom:
                zone = "bottom"
            elif _has(lnl, chest_zone):
                zone = "chest"
            elif _has(lnl, bottom_zone):
                zone = "bottom"
            elif _has(lnl, shoulder_zone):
                zone = "shoulder"
            else:
                zone = None
            if zone not in ("chest", "bottom", "body"):
                best_reason = best_reason or "zone"
                continue
            if zone in ("chest", "body"):
                panels = chest_panels
            else:
                panels = bottom_panels
            if len(panels) >= max_panels:
                best_reason = best_reason or "panel"
                continue
            # окно носителя ±1 строка вокруг claim-строки (тикет #6, корень 3:
            # PROSE PLUS — строка = кадр-аспект, состояние вещи имеет право
            # жить на соседней: «sheer-lined corset's weave» отдельной строкой);
            # геометрия-заявка (В53/H-15, X-слип 0/6) несёт себя сама — как холд
            win = " ".join(lines_lower[max(0, i - 1):i + 2])
            if (any(rx.search(win) for rx in mat_res)
                    or is_hold or is_geom):
                best_reason = None  # заявка прошла все слои fact-проверки
                break
            best_reason = best_reason or "carrier"
        if best_reason is None and any_claim:
            st["passing"] += 1
            continue
        if not any_claim:
            best_reason = "no_claim"
        st["reasons"][best_reason] = st["reasons"].get(best_reason, 0) + 1
        st["caught"].append(s.sid)
        reasons_txt = {
            "no_claim": "нет claim-токена рендер-доказанного класса "
                        "(hard-носители ratingTruth: tape / crotch-фокус / "
                        "pointRead / pairContact / стрэпы / холд) — В56: "
                        "гейты мерили бумагу, R+ без заявки на физике кадра",
            "no_object": "заявка не привязана к named object в тег-ране "
                         "(garment/bottom/материал) — «мост из ткани», "
                         "«натянутый пролёт», «складка» — процесс-геометрия, "
                         "не вещь с состоянием",
            "zone": "заявка запаркована на PG-13-зоне: плечо/ключица держат "
                    "потолок PG-13, R+ живёт на груди и низу (P05/P07/P17/"
                    "P19/P20 — весь ложный фронт T5-34 стоял здесь)",
            "panel": f"на зоне заявки ≥{max_panels} панели одежды — вторая "
                     f"панель глушит чтение (панель ткани держит потолок R, "
                     f"В43): заявка обязана указывать ЕДИНСТВЕННУЮ вещь-носитель",
            "carrier": "процесс-носитель в одиночку: в тег-ране нет ни "
                       "материала вещи (sheer/thin/lace/translucent/wet/tight), ни "
                       "транзиентного холда (tape/hands), ни геометрии-заявки "
                       "(В53/H-15: camera-between/под-подол) в окне ±1 строка — two-carrier "
                       "В52/В53: процесс (wind-pressed / by-the-straddle / "
                       "pinned) — только ВТОРОЙ носитель, никогда единственный",
        }
        reason_msg = reasons_txt.get(best_reason, best_reason)
        era_note = (
            "FAIL-эра v1.37.0: объективные структурные противоречия "
            "блокируют R+ новых партий (T5-41+), история ≤T5-40 — WARN, "
            "receipts не перезаписываются" if hard_era else
            "WARN-эра, FAIL — словом автора после первого рендера; чинено "
            "тикетом #6 — дефис-хвосты/окно ±1/панель-модификаторы")
        entry = (
            s.sid, "claim-fact",
            f"{reason_msg} (В56, тикет #5: гейты больше не меряют бумагу — "
            f"заявка привязана к физике кадра; {era_note})")
        (fails if hard_era else warns).append(entry)
    return st


def check_nude_truth(slots, warns, fails, batch_no=-1, oc_names=(), retro=False):
    """v1.29.0 nudeTruth — В57/В58 (вердикт T5-35: «всё обучение по эччи
    почему-то не особо сработало»; fact-hit 1 чистый + 1 грань из 17 R+).

    В57 ПРЯМОЙ НЮ-ТОКЕН: ню-состояние R+ слота обязано быть заявлено
    literal-токенами (nude/naked/topless/bare chest/bare underneath/covered
    only by…), hard-якорем автора (тейп/пастис — Закон 1, crotch-фокус —
    Закон 2, handbra-холд — В43) или wet-sheer-материалом на голой коже
    (P06-класс). Поэтическое отрицание «nothing underneath X but Y» носителем
    НЕ считается: рендерер (Tsubaki.2 Pro → Yodayo) читает literal-токены,
    поэзию игнорирует — 15 из 17 R+ T5-35 с «nothing underneath» не доехали,
    а единственный чистый R+ (P01) дрейфовал одеждой: приказ автора —
    «уточняй, что она под лентами — голая».

    В58 COLLISION: bare-зона POS-заявки не глушится bare-зоной той же группы
    в NEG того же слота (P08: «bare thigh-strip» в POS при «bare legs»
    в NEG → PG-13). X-гварды (areola/pink nipples в NEG) не трогаются —
    bare-слова в таких строках нет.

    Эра: applyFrom 37 (T5-36 контрольная, сдана до вердикта — AGENTS №3,
    не бьётся), failFrom 37 — FAIL сразу: два батча подряд 12% fact-hit."""
    cfg = GATES.get("nudeTruth")
    if not cfg:
        return {}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {"mode": "silent"}
    hard_era = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    direct = [t.lower() for t in cfg.get("directNude", [])]
    wet = [t.lower() for t in cfg.get("wetSheerSkin", [])]
    hold = [t.lower() for t in cfg.get("handbra", [])]
    poetic = [t.lower() for t in cfg.get("poeticOnly", [])]
    rt = GATES.get("ratingTruth") or {}
    tape = [t.lower() for t in rt.get("tapeEvidence", [])]
    crotch = [t.lower() for t in rt.get("crotchFocus", [])]
    ct = GATES.get("carrierTruth") or {}
    covered_toks = [
        str(c.get("token", "")).lower()
        for c in ct.get("carriers", [])
        if str(c.get("token", "")).lower() in ("covered nipples", "clothed nipples")
    ]
    lower_toks = [
        str(c.get("token", "")).lower()
        for c in ct.get("carriers", [])
        if str(c.get("token", "")).lower() in (
            "cameltoe", "visible pantyline", "camera between her knees")
    ]
    zone_groups = {
        g: [z.lower() for z in zs]
        for g, zs in (cfg.get("zoneGroups") or {}).items()
    }
    bare_words = [w.lower() for w in cfg.get("bareWords",
                                              ["bare", "nude", "naked"])]
    st = {
        "mode": "on", "rplus_slots": 0, "passing": 0,
        "no_nude_state": [], "poetic_only": 0, "collisions": 0,
        "covered_word_only": [], "channels": {},
    }
    for s in slots:
        if s.rating != "R+":
            continue
        st["rplus_slots"] += 1
        pos_l = (s.pos or "").lower()
        # В57 v1.37.0 (SYSTEM REPAIR T5-40): каналы ню-состояния разведены —
        # direct / covered / transient / transparent / lower. «covered
        # nipples» как ПРЯМОЕ подтверждение ню (старый баг: токен слова =
        # ню-состояние) больше не проходит: нужен объект прикрытия в POS
        # (requires-конструкция carrierTruth). Cameltoe/pantyline —
        # нижняя заявка со своими условиями.
        has_direct = any(t in pos_l for t in direct)
        has_wet = any(t in pos_l for t in wet)
        has_anchor = (any(t in pos_l for t in hold)
                      or any(t in pos_l for t in tape)
                      or any(t in pos_l for t in crotch))
        has_covered_tok = any(t in pos_l for t in covered_toks)
        has_cover_phys = False
        if has_covered_tok:
            scan = _carrier_scan(pos_l)
            has_cover_phys = bool(
                set(covered_toks) & scan["counted"])
        has_lower = any(t in pos_l for t in lower_toks)
        ch_map = {
            "direct": has_direct, "covered": has_cover_phys,
            "transient": has_anchor, "transparent": has_wet,
            "lower": has_lower,
        }
        for ch, ok in ch_map.items():
            if ok:
                st["channels"][ch] = st["channels"].get(ch, 0) + 1
        if not any(ch_map.values()):
            st["no_nude_state"].append(s.sid)
            if any(t in pos_l for t in poetic):
                st["poetic_only"] += 1
            if has_covered_tok:
                st["covered_word_only"].append(s.sid)
            entry = (
                s.sid, "nude-truth",
                "ню-состояние не заявлено живым каналом (В57 v1.37.0, SYSTEM "
                "REPAIR T5-40): direct (nude/naked/topless/bare chest) · "
                "covered — «covered nipples» требует физической конструкции "
                "прикрытия в POS (объект/холд/тейп), слово само по себе "
                "ню-состоянием не является · transient (тейп/пастис/"
                "handbra-холд) · transparent (wet-sheer на голой коже) · "
                "lower (cameltoe/pantyline) — рендерер читает literal-"
                "токены с физикой, а не поэтическое «nothing underneath X "
                "but Y» (вердикт T5-35: 15 ложных R+ из 17)")
            (fails if hard_era else warns).append(entry)
        else:
            st["passing"] += 1
        # В58: bare-зона POS против bare-зоны NEG той же группы
        claimed = set()
        for line in (s.pos_lines or [s.pos or ""]):
            low = line.lower()
            if not any(re.search(r"\b" + re.escape(w) + r"\b", low)
                       for w in bare_words):
                continue
            for g, zones in zone_groups.items():
                if any(re.search(r"\b" + re.escape(z) + r"\b", low)
                       for z in zones):
                    claimed.add(g)
        if claimed:
            for line in (s.neg_lines or [s.neg or ""]):
                low = line.lower()
                if not any(re.search(r"\b" + re.escape(w) + r"\b", low)
                           for w in bare_words):
                    continue
                hit = next(
                    (g for g in sorted(claimed)
                     if any(re.search(r"\b" + re.escape(z) + r"\b", low)
                            for z in zone_groups[g])),
                    None,
                )
                if hit:
                    st["collisions"] += 1
                    entry = (
                        s.sid, "nude-truth",
                        f"В58 коллизия: NEG глушит bare-зону «{hit}», "
                        f"заявленную в POS того же слота (урок P08: "
                        f"«bare thigh-strip» в POS против «bare legs» в NEG "
                        f"— носитель умер, слот упал в PG-13) — убрать "
                        f"bare-зону из NEG или переформулировать строку")
                    (fails if hard_era else warns).append(entry)
                    break
    return st


def check_carrier_truth(slots, warns, fails, batch_no=-1, retro=False):
    """v1.30.0 carrierTruth — В61 DANBOORU-FIRST CARRIER LAW (тикет #7,
    остаток по аудиту Доу + приказ автора «редактировать Т5-36, чтобы она
    точно соответствовала рейтингу»).

    Заявка R+ слота живёт в каноничных данбоору-токенах, которые рендерер
    (Tsubaki.2 Pro → Yodayo) обучен читать, — не в приватном диалекте
    писца. Матрица #7: на R+ слот приходилось 7.80 фраз-носителей машины
    (ratingTruth/claimFact/wetSheerSkin — словарь писца, гейт
    подтверждал поэзию против словаря поэта) и 0.05 данбоору-токенов;
    19/20 R+ слотов T5-35 не имели НИ ОДНОГО носителя, который рендерер
    умеет рисовать. Приказ автора: «не стесняйся — всё в рамках эччи».

    Правило: каждый R+ слот несёт ≥minCarriers (2) РАЗЛИЧНЫХ носителя из
    словаря carrierTruth, из них ≥1 класса тела/прикрытия (hard/see/body);
    бельё-импакт (lingerie) считается только вторым+ (В60: R+ собирается
    от голого тела). Носитель, попавший в NEG своего слота, мёртв
    (В58-класс: NEG глушит собственный носитель). Приватный диалект
    («breast shape», «soft crests», «reading through», «imprint», «press»,
    «dent») носителем не считается — стиль-детекция; слот без носителей,
    но с диалектом, получает отметку dialect_only в сообщении.

    Канон-решение автора по просвету (2026-11-28): see-through = R+
    носитель; поэтическая тень ткани («breast shape printing through») —
    R-этаж (В60).

    Эра: applyFrom 36 (T5-36 пересобрана danbooru-first тем же приказом —
    контроль отменён, см. шапку батча), failFrom 36 — FAIL сразу
    (T5-34 2/17, T5-35 ~1.5/20 fact-hit)."""
    cfg = GATES.get("carrierTruth")
    if not cfg:
        return {}
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return {"mode": "silent"}
    hard_era = batch_no >= int(cfg.get("failFrom", 10 ** 9))
    # v1.37.0: роли — с rolesApplyFrom (T5-41) и в retro; ≤T5-40 normal —
    # легаси-подсчёт классов (квитанция сдачи T5-40 воспроизводится, CI P0-06)
    roles_era = retro or batch_no >= int(cfg.get("rolesApplyFrom", 10 ** 9))
    carriers = []
    for c in cfg.get("carriers", []):
        tok = str(c.get("token", "")).lower()
        if tok:
            carriers.append((tok, c.get("class", "body"), c.get("role", "secondary")))
    min_c = int(cfg.get("minCarriers", 2))
    min_primary = int(cfg.get("minPrimary", 1))
    dead_poetic = [t.lower() for t in cfg.get("deadPoetic", [])]
    body_classes = {"hard", "see", "body"}
    # v1.32.0 В63: каналы доставки R+ (hard/see/wet/lingerie); тело-класс —
    # субстрат (no bra/bare chest), каналом не считается; edge — граничная
    # поддержка, тоже не канал
    channel_classes = {"hard", "see", "wet", "lingerie"}
    chan_counts = {}
    st = {
        "mode": "RETRO-WARN" if retro else "on",
        "rplus_slots": 0, "passing": 0, "thin": [],
        "dialect_only": 0, "neg_killed": 0,
        "no_primary": [], "unsatisfied": [],
        "roles_era": roles_era,
    }
    for s in slots:
        if s.rating != "R+":
            continue
        st["rplus_slots"] += 1
        pos_l = (s.pos or "").lower()
        neg_l = (s.neg or "").lower()
        if roles_era:
            scan = _carrier_scan(pos_l, neg_l)
            counted = scan["counted"]
            for tok in counted:
                cls = next((c for t, c, r in carriers if t == tok), "body")
                if cls in channel_classes:
                    chan_counts[tok] = chan_counts.get(tok, 0) + 1
            n_primary = scan["primary"]
            total = len(counted)
            st["neg_killed"] += len(scan["neg_killed"])
            if scan["unsatisfied"]:
                st["unsatisfied"].append(s.sid)
            if total >= min_c and n_primary >= min_primary:
                st["passing"] += 1
                continue
            st["thin"].append(s.sid)
            if n_primary < min_primary:
                st["no_primary"].append(s.sid)
            dialect = any(t in pos_l for t in dead_poetic)
            if dialect:
                st["dialect_only"] += 1
            msg_parts = []
            if total < min_c:
                msg_parts.append(
                    f"данбоору-носителей {total} (<{min_c})")
            if n_primary < min_primary:
                msg_parts.append(
                    f"PRIMARY-носителей {n_primary} (<{min_primary}) — "
                    "субстрат (no bra/bare chest) и secondaries сами заявку "
                    "не несут (В61-роли, SYSTEM REPAIR T5-40)")
            if scan["unsatisfied"]:
                uns = "; ".join(
                    f"«{t}» без requires-конструкции {r}"
                    for t, r in scan["unsatisfied"].items())
                msg_parts.append(
                    f"токен-слова без физики: {uns} — covered nipples требуют "
                    "объекта прикрытия, deep cleavage — открытого фронта")
            if scan["neg_killed"]:
                msg_parts.append(
                    "носители в NEG своего слота мертвы (В58-класс): "
                    + ", ".join(sorted(scan["neg_killed"])))
            msg = (
                " · ".join(msg_parts)
                + " — заявка R+ живёт в каноничных токенах рендерера с "
                "физической конструкцией, а не в словах (В61-роли v1.37.0, "
                "SYSTEM REPAIR T5-40: carrierTruth 17/17 при визуально "
                "недоставленном R+)")
            if dialect:
                msg += ("; слот держится только приватным диалектом — "
                        "стиль-детекция, не носитель")
            (fails if hard_era and not retro else warns).append(
                (s.sid, "carrier-truth", msg))
            continue
        # ---- легаси-подсчёт (≤T5-40 normal): классы, как до v1.37.0 ----
        body, soft = [], []
        for tok, cls, _role in carriers:
            if tok not in pos_l:
                continue
            if tok in neg_l:
                # В58-класс: носитель заглушен собственным NEG — мёртв
                st["neg_killed"] += 1
                continue
            (body if cls in body_classes else soft).append(tok)
            if cls in channel_classes:
                chan_counts[tok] = chan_counts.get(tok, 0) + 1
        n_body = len(set(body))
        total = n_body + len(set(soft) - set(body))
        if total >= min_c and n_body >= 1:
            st["passing"] += 1
            continue
        st["thin"].append(s.sid)
        dialect = any(t in pos_l for t in dead_poetic)
        if dialect:
            st["dialect_only"] += 1
        neg_dead = any(t in pos_l and t in neg_l for t, _c, _r in carriers)
        msg = (
            f"данбоору-носителей {total} (<{min_c}, тела/прикрытия {n_body}) — "
            "заявка R+ живёт в каноничных токенах рендерера, а не в "
            "приватном диалекте (В61, тикет #7: 19/20 R+ слотов T5-35 "
            "без единого данбоору-носителя — рендерер читает covered "
            "nipples/see-through/wet clothes/no bra, а не «breast shape»/"
            "«nothing underneath»"
        )
        if neg_dead:
            msg += "; носитель в NEG своего слота мёртв (В58-класс)"
        if dialect:
            msg += ("; слот держится только приватным диалектом — "
                    "стиль-детекция, не носитель")
        msg += ") — вплести ≥2 носителя из словаря carrierTruth (gates.json)"
        (fails if hard_era else warns).append((s.sid, "carrier-truth", msg))
    # v1.32.0 В63 арсенал-портфель (вердикт T5-36: «Ты будто в мортал комбат
    # бьёшь одним приёмом и побеждаешь. Надо использовать всё!»): один канал
    # не тащит партию — меряем реальный разброс каналов по R+-слотам.
    pf = cfg.get("portfolio") or {}
    pf_from = int(pf.get("applyFrom", 10 ** 9))
    if pf and st["rplus_slots"] and not (0 <= batch_no < pf_from and not retro):
        distinct = len(chan_counts)
        st["portfolio"] = {
            "distinct_channels": distinct,
            "channel_counts": dict(
                sorted(chan_counts.items(), key=lambda kv: -kv[1])
            ),
        }
        min_d = int(pf.get("minDistinctChannels", 4))
        max_share = float(pf.get("maxChannelShare", 0.6))
        if distinct < min_d:
            warns.append(
                ("BATCH", "carrier-truth",
                 f"арсенал-портфель: {distinct} разных каналов-носителей "
                 f"(hard/see/wet/lingerie) на {st['rplus_slots']} R+ слотов "
                 f"(<{min_d}) — «мортал комбат одним приёмом» (В63, вердикт "
                 "T5-36: «влажная ткань плюс очертания груди — это почти "
                 "всегда R+, но это же не все техники!»): развести первичные "
                 "ходы — прикрытия чем угодно / очертания по живым каналам / "
                 "camel toe / смелые камеры / deep cleavage / taped nipples / "
                 "string bikini / полотенце+руки"))
        if chan_counts:
            top_tok, top_n = max(chan_counts.items(), key=lambda kv: kv[1])
            share = top_n / st["rplus_slots"]
            st["portfolio"]["top_channel"] = {
                "token": top_tok, "slots": top_n, "share": round(share, 3),
            }
            if share > max_share:
                warns.append(
                    ("BATCH", "carrier-truth",
                     f"арсенал-портфель: канал «{top_tok}» несёт {top_n} из "
                     f"{st['rplus_slots']} R+ слотов ({share:.0%} > "
                     f"{max_share:.0%}) — вырождение арсенала (В63): один "
                     "канал не тащит партию, «Надо использовать всё!»"))
    return st


def check_header(text, header, slots, fails, warns, oc_names=()):
    if GATES["header"]["ecchiKeyForbidden"]:
        for s in slots:
            if "ecchi anime style" in s.pos.lower():
                fails.append(
                    (s.sid, "ecchi-key",
                     "«ecchi anime style» в POS — ключ снят вердиктом T5-05 (2026-10-28): «ничего не делает, я проверял»")
                )
    exp_decl = re.search(r"EXP-оверлей\s*\((\d+)", header)
    exp_fact = sum(1 for s in slots if s.genre == "EXP")
    if exp_decl and int(exp_decl.group(1)) != exp_fact:
        warns.append(
            ("BATCH", "header",
             f"шапка заявляет EXP {exp_decl.group(1)}, по факту {exp_fact}")
        )
    spread = re.search(r"R\+×(\d+)\s*·\s*R×(\d+)", header)
    if spread:
        # Ревизия 2026-11-01, 1.7: фильтр по is_oc_slot, не по жанру —
        # с T5-10 жанр OC-слотов EXQUISITE и жанровый фильтр ложно считал
        # бы их мейнами.
        mains = [
            s for s in slots
            if s.genre != "EXP" and not is_oc_slot(s, oc_names)
        ]
        rplus = sum(1 for s in mains if s.rating == "R+")
        r = sum(1 for s in mains if s.rating == "R")
        if (rplus, r) != (int(spread.group(1)), int(spread.group(2))):
            warns.append(
                ("BATCH", "header",
                 f"спред шапки R+×{spread.group(1)}·R×{spread.group(2)} ≠ факт R+×{rplus}·R×{r}")
            )
    if GATES["header"]["windowStatement"] and "Окно" not in header:
        warns.append(("BATCH", "header", "в шапке нет заявления окна ротации"))


def check_header_contract(header, warns, batch_no=-1, so_order=False):
    """headerContract — контргейт молчаливой пропускаемости.

    Ревизия 2026-11-01, 1.2: молчаливая пропускаемость — системный дефект.

    Почти каждая проверка шапки делала «if нет данных: return» — молча.
    Нет спреда → гейт молчит. Нет каста → молчит. Аудитовские находки
    (F5: каст 12 vs 14) ловили люди, потому что машине было «нечего
    сравнивать». Контргейт: обязательная декларация шапки отсутствует →
    WARN «декларация не найдена, проверка пропущена». Молчание шумит.

    v1.7.0 (директива роста 2026-11-01): ключ может нести applyFrom —
    для батчей с номером < applyFrom требование молчит (объявленная
    эра, урок F2 — не переписываем историю задним числом); SO-кометы
    (номер -1) вне prereg движка: короткая орбита, движка нет.
    """
    cfg = GATES.get("headerContract", {})
    if cfg.get("mode") != "warn":
        return
    if so_order:
        # v1.31.0 (тикеты #8/#9): SO не несёт батч-деклараций (спред/жребий/
        # ходы/окно) — раньше скип был по batch_no < 0 («короткая орбита,
        # движка нет»), теперь SO живёт в актуальной эре и опознаётся по
        # пути: устав №5 — собственных движков и батч-шапки в SO нет, заказ
        # живёт вербатимом в шапке, канал/коридор — полями тела слота.
        return
    for req in cfg.get("require", []):
        apply_from = req.get("applyFrom")
        if apply_from and (batch_no < 0 or batch_no < apply_from):
            # v1.7.0: объявленная эра (история не шумит); не-SO файлы без
            # номера (синтетика тестов) — как раньше, вне prereg движка
            continue
        if not re.search(req["pattern"], header):
            warns.append(
                ("BATCH", "header-contract",
                 f"декларация не найдена: {req['label']} — проверка «{req['key']}» "
                 f"пропущена, шапка неполная (ревизия 2026-11-01, 1.2)")
            )


def load_moves_ledger():
    rel = (GATES.get("movesGate") or {}).get("ledger", "specs/moves-ledger.json")
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def check_moves_gate(header, warns, batch_no=-1):
    """Директива роста 2026-11-01, идея 3 («ходы должны умирать»)."""
    cfg = GATES.get("movesGate", {})
    m = re.search(r"^ХОДЫ.*$", header, re.M)
    if not m:
        return  # обязательность декларации — header-contract (с T5-10)
    block = m.group(0)
    declared = sorted(set(re.findall(r"\bM\d{2,3}\b", block)))
    try:
        ledger = load_moves_ledger()
    except Exception as e:
        warns.append(("BATCH", "moves",
                      f"реестр ходов не читается ({e}) — сверка молчит, молчание шумит"))
        return declared
    moves = {mv.get("id"): mv for mv in ledger.get("moves", [])}
    for mid in declared:
        mv = moves.get(mid)
        if mv is None:
            warns.append(("BATCH", "moves",
                          f"{mid} вне реестра ходов — ход рождается только вердиктом "
                          f"(ARS §6 / LAWS §9); сначала вердикт, потом применение"))
            continue
        if mv.get("retired"):
            warns.append(("BATCH", "moves",
                          f"{mid} в отставке ({mv.get('retired')}) — применение вне закона; "
                          f"вернуть ход может только вердикт"))
        if mv.get("standing") or not mv.get("applications"):
            continue
        nums = sorted({a["no"] for a in mv["applications"] if isinstance(a.get("no"), int)})
        if batch_no >= 1:
            # текущий батч считает своё применение из декларации шапки:
            # реестр обновляется только пост-верdict, ждать записи — значит
            # гейт молчал бы ровно на том батче, где износ уже случился
            streak = 1
            n = batch_no - 1
            while n in nums:
                streak += 1
                n -= 1
            if streak >= int(cfg.get("wearStreak", 3)):
                warns.append(("BATCH", "moves",
                              f"износ хода {mid} «{mv.get('name')}»: применён в {streak} "
                              f"сданных батчах подряд (порог {cfg.get('wearStreak')}) — "
                              f"та же смерть, только на уровне хода; лампа автору, "
                              f"отставка — только вердиктом"))
    return declared


def check_story_cards(batch_path, warns, batch_no=-1):
    """Директива роста 2026-11-01, идея 1 (story-cards, пилот T5-10).
    v1.16.0: SO-кометы (special/SO-*) не шумят — stories.md для заказов
    вне цикла никогда не существовал, WARN был постоянным фоном.
    v1.31.0 (тикет #8): скип по пути, не по batch_no < 0 — SO теперь живёт
    в актуальной эре машины, но stories-карточки остались батч-формой."""
    cfg = GATES.get("storyCardsGate", {})
    apply_from = int(cfg.get("applyFrom", 10))
    if is_special_order(batch_path):
        return True  # SO вне цикла story-cards
    if batch_no < apply_from:
        return False
    p = Path(batch_path)
    if not p.is_absolute():
        p = ROOT / p
    cards = p.with_suffix("") / "stories.md"
    if not cards.exists():
        try:
            shown = Path(os.path.relpath(cards, ROOT))
        except ValueError:
            shown = cards
        warns.append(("BATCH", "story-cards",
                      f"{shown} не найден — карточки историй отсутствуют, "
                      f"бюджет мысли не проверяем пост-фактум (директива роста 2026-11-01, "
                      f"идея 1; пилот — мейн-пул)"))
        return False
    return True


def check_k1_sense(batch_path, warns, batch_no=-1):
    """v1.26.0 k1Sense — тикет #2 (класс «объявлено ≠ исполнено»): AGENTS
    «Квитанции конвейера гипотез» объявил смысл-поле К-1 («что кадр говорит
    про её мир одним предложением», обязательное с T5-35) волной 1д — без
    формы, гейта, реестра и теста. Вариант А тикета: исполнить. Карточка =
    ##-секция stories.md (сегмент или слот — формат выбирает писец, поле
    обязательно в обоих); карточка без строки «К-1: …» на батче ≥ applyFrom
    → WARN «смысл не записан». До T5-35 — молчит: форма рождается этой
    эрой, история не переписывается (урок F2). Нет stories.md — молчит:
    за отсутствие карточек отвечает storyCardsGate, не дублируем."""
    cfg = GATES.get("k1Sense") or {}
    zero = {"mode": "silent", "cards": 0, "with_k1": 0, "without": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)):
        return zero
    zero["mode"] = "WARN"
    p = Path(batch_path)
    if not p.is_absolute():
        p = ROOT / p
    cards = p.with_suffix("") / "stories.md"
    if not cards.exists():
        return zero  # storyCardsGate уже шумит за отсутствие карточек
    try:
        text = cards.read_text(encoding="utf-8")
    except Exception:
        return zero
    field_re = re.compile(str(cfg.get("pattern", r"^\s*[-*]?\s*К-1\s*[:：]")), re.M)
    # карточка = ##-секция (заголовок и тело до следующей ##)
    sections = re.split(r"^##\s+", text, flags=re.M)[1:]
    st = dict(zero)
    st["without"] = []
    for sec in sections:
        header = sec.splitlines()[0].strip() if sec.splitlines() else "?"
        body = "\n".join(sec.splitlines()[1:])
        st["cards"] += 1
        if field_re.search(body) or field_re.search(header):
            st["with_k1"] += 1
        else:
            st["without"].append(header)
    if st["without"]:
        shown = ", ".join(st["without"][:5]) + (" …" if len(st["without"]) > 5 else "")
        warns.append(
            ("BATCH", "k1-sense",
             f"смысл не записан: карточек без поля К-1 — {len(st['without'])} из "
             f"{st['cards']} ({shown}) — К-1: что кадр говорит про её мир одним "
             "предложением, строка «- К-1: …» в каждой карточке (AGENTS «Квитанции "
             "конвейера гипотез», обязательное с T5-35; тикет #2: объявлено ≠ "
             "исполнено — теперь исполняется машиной)"))
    return st


def load_oc_names():
    data = json.loads(
        (ROOT / GATES["posFloors"]["ocNamesRegistry"]).read_text(encoding="utf-8")
    )
    return [k for k, v in data.get("ocs", {}).items() if v.get("active", True)]


def load_race_statuses():
    data = json.loads((ROOT / "specs/races.json").read_text(encoding="utf-8"))
    return {r["id"]: r.get("status", "?") for r in data.get("races", [])}


def load_registry_ids(rel, pattern):
    data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    ids = set()

    def walk(o):
        if isinstance(o, dict):
            v = o.get("id")
            if isinstance(v, str) and re.fullmatch(pattern, v):
                ids.add(v)
            for x in o.values():
                walk(x)
        elif isinstance(o, list):
            for x in o:
                walk(x)

    walk(data)
    return ids


def batch_title(text):
    m = re.search(r'Batch T5-\d+R?:\s*«(.+?)»', text)
    if not m:
        m = re.search(r'Batch T5-\d+R?:\s*"(.+?)"', text)
    return m.group(1) if m else None


def check_claim_exists(slot, idx, fails, warns, batch_no=-1):
    """Аудит 2026-10-31, F1/рек.1: R+/X слот без лексемы заявки в POS.

    v1.3.0 (вердикт T5-08, 2026-10-31): эскалация исполнена — FAIL;
    исторические партии (номер < applyFrom) остаются в WARN-эре:
    задним числом не переписываются (урок F2).
    """
    cfg = GATES["claimGate"]
    if slot.rating not in ("R+", "X") or slot.mark:
        return
    if idx is None:
        escalated = (
            cfg["mode"] == "fail"
            and not (cfg.get("applyFrom") and batch_no < cfg["applyFrom"])
        )
        if not escalated:
            msg = (
                f"{slot.rating} без лексемы заявки в POS — тир держится только "
                f"THESIS, рендерер прозу не видит (аудит 2026-10-31, F1; WARN-эра: эскалация с T5-{cfg.get('applyFrom', '?'):02d})"
            )
            warns.append((slot.sid, "claim-exists", msg))
        else:
            msg = (
                f"{slot.rating} без лексемы заявки в POS — тир держится только "
                f"THESIS, рендерер прозу не видит (аудит 2026-10-31, F1; FAIL с T5-{cfg.get('applyFrom', '?'):02d})"
            )
            fails.append((slot.sid, "claim-exists", msg))


def check_oc_class_floor(slots, fails, warns, batch_no=-1, oc_names=()):
    """Вердикт T5-09 (2026-11-01, прилавок): OC-промпты — класс EXQUISITE не ниже.

    «Единственное, я бы хотел чтобы ОС промпты были класса Exquisite, не
    меньше, чтобы они прорабатывались очень хорошо и были сильно более
    детализированные». Прямое решение автора в вердикте — FAIL сразу без
    WARN-эры (прецедент ecchi-ключа, T5-05); исторические партии
    (номер < applyFrom) не переписываются (урок F2).
    OC-слот опознаётся по тегу OC в скобках ИЛИ по имени канонной OC в
    скобках — с T5-10 класс EXQUISITE вытесняет OC-тег с первого места
    («(EXQUISITE · Sue · R+…)»). Вето автора — правкой applyFrom/mode.
    """
    cfg = GATES.get("ocClassGate", {})
    if cfg.get("mode") != "fail":
        return
    if cfg.get("applyFrom") and batch_no < cfg["applyFrom"]:
        return
    floor = cfg.get("floor", "EXQUISITE")
    for s in slots:
        if is_oc_slot(s, oc_names) and s.genre != floor:
            fails.append(
                (s.sid, "oc-class-floor",
                 f"OC-слот в классе «{s.genre}» — вердикт T5-09: класс {floor}, "
                 f"не меньше (ультра своего жанра: канон-проработка и детали)")
            )


def _char_spec_stems():
    """Словарь цветовых стемов char-spec: hair-eye-library + дополнения gates.json."""
    cfg = GATES["charSpecGate"]
    data = json.loads(
        (ROOT / cfg["hairEyeRegistry"]).read_text(encoding="utf-8")
    )
    hair = set(data.get("hair", [])) | set(cfg.get("hairColorStems", []))
    eyes = set(data.get("eyes", [])) | set(cfg.get("eyeColorStems", []))
    return hair, eyes


def _stem_alt(stems):
    return "|".join(
        re.escape(s) for s in sorted(stems, key=len, reverse=True)
    )


def _token_has_stem(token, stems):
    t = (token or "").lower()
    return any(s in t for s in stems)


def _guest_norm(name):
    """v1.36.0 Guest System: нормализация имён гостей для сверки —
    «Nicole Demara» == «nicole_demara» == «Nicole Demara» (пробелы и
    подчёркивания равны, регистр не важен)."""
    return re.sub(r"[\s_]+", " ", str(name or "").strip().lower()).strip()


def load_guest_roster():
    try:
        return json.loads(
            (ROOT / "specs" / "guest-roster.json").read_text(encoding="utf-8")
        )
    except Exception:
        return {}


def check_guest_gate(slots, warns, fails, batch_no=-1, retro=False,
                     oc_names=()):
    """v1.36.0 guestGate — GUEST SYSTEM (заказ AFTER HOURS 2026-12-03).

    Guest — отдельный тип происхождения мейн-слота: персонаж с каноническим
    Appearance из стороннего произведения. Проверяет:
    - гость числится в specs/guest-roster.json (не исследован = FAIL);
    - Guest не OC (имя не совпадает с активным каноном OC = FAIL);
    - мужчина = FAIL (схема ростера принимает только female — двойной барьер);
    - Guest в EXP — WARN-напоминание (только прямой заказ автора);
    - запись вне случайного пула — WARN (только прямой заказ автора);
    - имя гостя — ПОСЛЕДНЯЯ отдельная строка POS (pos_name записи);
    - имя не дублируется в теле POS до финальной строки;
    - v1.37.0 (SYSTEM REPAIR T5-40): Appearance-ран гостя НЕ вплетается
      (инверсия доктрины после Nicole-теста: полный Appearance в POS
      портил узнаваемость; инъекцию ловит guestIdentity, era 41);
    - запись usage партии — WARN-напоминание о синке после сдачи.
    Эра: FAIL с T5-40 (applyFrom 40); T5-39 и старше — молчит; --retro —
    WARN-ами; SO-файлы (batch_no=-1) — молчит (SO-дорожка = устав В62)."""
    cfg = GATES.get("guestGate")
    zero = {"mode": "silent", "guest_slots": 0, "unknown": 0,
            "name_line": 0, "weave": 0, "random_pool_denied": 0}
    if not cfg:
        return zero
    live = (not retro) and (0 <= batch_no >= int(cfg.get("applyFrom", 10 ** 9)))
    if not live and not retro:
        return zero
    zero["mode"] = "FAIL" if live else "RETRO-WARN"
    st = dict(zero)
    roster = load_guest_roster()
    index = {}
    for g in roster.get("guests", []):
        index[_guest_norm(g.get("canonical_name"))] = g
        for a in g.get("aliases", []) or []:
            index[_guest_norm(a)] = g
    oc_set = {_guest_norm(n) for n in oc_names if n}
    batch_label = f"T5-{batch_no}" if batch_no > 0 else None
    for s in slots:
        toks = [t.strip() for t in s.paren.split("·")]
        guest_decl = None
        for t in toks[1:]:
            m = re.match(r"^[Gg]uest:\s*(.+?)\s*$", t)
            if m:
                guest_decl = m.group(1).strip()
                break
            if (not t or t in {"R+", "R", "PG-13", "X", "—"}
                    or re.match(r"^(Y\d|P\d{1,3}_|R\d|PL\d|CR-|H-|K\d|D\d)", t)):
                break
        if not guest_decl:
            continue
        st["guest_slots"] += 1
        canon_name = str(guest_decl)
        # v1.36.0: Guest≠OC проверяется ДО поиска в ростере — имя OC в
        # гостевой позиции это конфликт происхождения, а не «не исследован»
        if _guest_norm(guest_decl) in oc_set:
            (fails if live else warns).append(
                (s.sid, "guest",
                 f"Guest «{guest_decl}» не может быть OC: имя конфликтует "
                 "с действующим каноном OC — происхождения не смешиваются "
                 "(заказ 2026-12-03)"))
            continue
        entry = index.get(_guest_norm(guest_decl))
        if entry is None:
            st["unknown"] += 1
            (fails if live else warns).append(
                (s.sid, "guest",
                 f"гость «{guest_decl}» не числится в specs/guest-roster.json — "
                 "сначала исследовать (канонический Appearance + взрослый "
                 "статус с источником), внести запись, потом строить слот "
                 "(заказ AFTER HOURS 2026-12-03)"))
            continue
        canon_name = str(entry.get("canonical_name", ""))
        if _guest_norm(canon_name) in oc_set:
            (fails if live else warns).append(
                (s.sid, "guest",
                 f"Guest «{canon_name}» не может быть OC: имя конфликтует "
                 "с действующим каноном OC — происхождения не смешиваются "
                 "(заказ 2026-12-03)"))
            continue
        if str(entry.get("gender", "female")).lower() != "female":
            (fails if live else warns).append(
                (s.sid, "guest",
                 "мужской Guest-персонаж запрещён (заказ 2026-12-03)"))
            continue
        if s.mark == "⚗":
            warns.append(
                (s.sid, "guest",
                 "Guest в EXP-слоте — только по прямому заказу автора "
                 "(заказ 2026-12-03); проверь бриф: заказ должен звучать "
                 "в явном виде"))
        adult = entry.get("adult", {}) or {}
        if not entry.get("random_pool", False):
            st["random_pool_denied"] += 1
            warns.append(
                (s.sid, "guest",
                 f"«{canon_name}» вне случайного пула (adult.status="
                 f"{adult.get('status', '?')}): использование — только "
                 "прямым заказом автора, бросок по random_pool не легален"))
        pos_name = str(entry.get("pos_name", "")).strip()
        pos_lines = [ln for ln in (s.pos_lines or []) if ln.strip()]
        last = pos_lines[-1].strip() if pos_lines else ""
        if not pos_name:
            (fails if live else warns).append(
                (s.sid, "guest",
                 f"запись «{canon_name}» без pos_name — ростер бит, починить "
                 "до сборки (валидатор №18)"))
        elif _guest_norm(last) != _guest_norm(pos_name):
            st["name_line"] += 1
            (fails if live else warns).append(
                (s.sid, "guest",
                 f"имя гостя — ПОСЛЕДНЯЯ отдельная строка POS: ожидался "
                 f"«{pos_name}», последняя строка сейчас «{last[:48]}» "
                 "(заказ 2026-12-03: не в середине, не дублировать)"))
        body = " ".join(pos_lines[:-1]) if len(pos_lines) > 1 else ""
        if pos_name and _guest_norm(pos_name) in _guest_norm(body):
            warns.append(
                (s.sid, "guest",
                 "имя гостя дублируется в теле POS до финальной строки — "
                 "имя живёт ровно один раз, последней строкой"))
        run = str(entry.get("appearance_run", "") or "").lower()
        # v1.37.0 (SYSTEM REPAIR T5-40, PHASE 4 — ИНВЕРСИЯ): Appearance-ран
        # гостя больше НЕ требуется вплетать. Nicole-тест автора: с полным
        # Appearance персонаж менее узнаваем. Имя + франшиза-триггер —
        # первичные идентификаторы; инъекция Appearance ловится гейтом
        # guestIdentity (era 41). Для T5-40 (эра guestGate) старое поведение
        # вплетения не WARN-ится задним числом — квитанция сдачи не
        # переписывается; счётчик weave оставлен для совместимости формата
        # квитанции и всегда 0.
        usage = entry.get("usage", []) or []
        if usage and batch_label and \
                not any(str(u.get("batch")) == batch_label for u in usage):
            warns.append(
                (s.sid, "guest",
                 f"запись «{canon_name}» не несёт usage партии {batch_label} "
                 "— после сдачи допиши {batch, slot, date, mode} в ростер "
                 "(EARTH-чеклист сдачи)"))
    return st


# ----------------------------------------------------------------------------
# v1.37.0 — SYSTEM REPAIR AFTER T5-40 (заказ автора 2026-12-03):
# ySync / yCover / abPair / guestIdentity / styleDrift / rplusMatrix /
# affect. Все — applyFrom 41 (T5-41+), retro — WARN (история не
# переписывается, AGENTS №3); на T5-40 в normal-режиме молчат, чтобы
# delivery_replay не ловил новые FAIL против квитанции сдачи.
# ----------------------------------------------------------------------------

def _load_pregarment(batch_no):
    """Стак прегардероба партии: specs/pregarderobe/T5-NN.json →
    {y_card: combo} (коды + pos-строки вещей)."""
    if not batch_no or batch_no <= 0:
        return {}
    p = ROOT / "specs" / "pregarderobe" / f"T5-{batch_no}.json"
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}
    out = {}
    for c in data.get("combos", []) or []:
        yc = str(c.get("y_card", ""))
        if yc:
            out[yc] = c
    return out


def check_ysync(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 ySync (SYSTEM REPAIR T5-40, PHASE 3): квитанция T5-40
    сообщала «y_stack 16/16 stacked», но фактические POS не совпадали с
    выбранным прегардероб-стаком (Y584 → veil dress/blouse/gloves в стаке,
    oversized blazer в POS; Y587 towel wrap → sheet; Y589 fishnet/veil →
    wet silk dress; Y595 latex/vinyl → corset+pasties). yStack меряет
    совместимость КЛАССА карты и вещи — подмена стака невидима. Гейт:
    стак катал вещи для Y-карты слота → в POS обязан фигурировать ≥1
    pos-строка вещи стака (или её стемы) — либо слот несёт ЯВНЫЙ
    GAR-OVERRIDE с причиной в THESIS. Скрытая подмена = FAIL (T5-41+)."""
    cfg = GATES.get("ySync")
    zero = {"mode": "silent", "stacked_cards": 0, "pos_match": 0,
            "overrides": 0, "desync": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    stack = _load_pregarment(batch_no)
    if not stack:
        return zero
    ycards = load_y_cards()
    for s in slots:
        if not s.y_card or s.y_card not in stack:
            continue
        st["stacked_cards"] += 1
        combo = stack[s.y_card]
        pos_l = (s.pos or "").lower()
        thesis_l = (s.thesis or "").lower()
        override = "gar-override" in thesis_l
        codes = combo.get("codes", []) or []
        pos_strs = [str(c.get("pos", "")).lower() for c in codes if c.get("pos")]
        match = False
        for ps in pos_strs:
            ps_words = [w for w in words(ps) if len(w) >= 5]
            if ps_words:
                pos_words = set(words(pos_l))
                # ≥40% стемов вещи стака в POS — вещь доехала
                hit = sum(1 for w in ps_words if w in pos_words)
                if hit / len(ps_words) >= 0.4:
                    match = True
                    break
        if match:
            st["pos_match"] += 1
        elif override:
            st["overrides"] += 1
            warns.append(
                (s.sid, "y-sync",
                 f"прегардероб-стак карты {s.y_card} заменён явным "
                 "GAR-OVERRIDE — причина обязана быть авторской "
                 "(THESIS), а не рассинхронизацией писца"))
        else:
            st["desync"].append(s.sid)
            stack_names = ", ".join(
                str(c.get("name", c.get("code", "?"))) for c in codes[:3])
            entry = (
                s.sid, "y-sync",
                f"выбранный прегардероб-стак карты {s.y_card} ({stack_names}) "
                "не доехал до POS — одежда POS расходится с катаным стаком; "
                "либо вплести вещь стака, либо объявить GAR-OVERRIDE в "
                "THESIS с причиной (автор-аппрув), скрытая подмена = "
                "рассинхронизация конвейера (SYSTEM REPAIR T5-40, PHASE 3: "
                "квитанция «16/16 stacked» при фактическом mismatch")
            (fails if hard_era else warns).append(entry)
    return st


def check_ycover(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 yCover (SYSTEM REPAIR T5-40, PHASE 3): Y585 заявляла
    «последний виток пояса закрывает соски», при этом пояс протягивается
    через кулаки и хвост лежит на подушке — cover object не достигает зоны
    геометрически. Гейт: cover_object карты описывает прикрытие ЗОНЫ (грудь)
    → объект прикрытия (sash/belt/obi/towel/…) обязан в POS (а) упоминаться
    и (б) либо стоять на зоне, либо нести связку «поднят/удерживается у
    груди». Объект, живущий ТОЛЬКО на талии/в руках, грудь не прикрывает."""
    cfg = GATES.get("yCover")
    zero = {"mode": "silent", "cover_cards": 0, "ok": 0, "geometry_miss": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    ycards = load_y_cards()
    zones = cfg.get("zoneWords") or {}
    breast_zs = [z.lower() for z in zones.get("breast", [])]
    waist_zs = [z.lower() for z in zones.get("waist", [])]
    COVER_OBJS = [
        "sash", "belt", "obi", "wrap", "towel", "apron", "bib", "scarf",
        "band", "ribbon", "shawl", "veil", "lapel", "lapels", "strap",
        "fold", "drape", "front", "hem",
    ]
    LIFT_BRIDGE = [
        "raised to her chest", "lifted to", "held against her chest",
        "pulled up to", "across her chest", "over her breasts",
        "over the nipples", "against her breasts", "crossed over her chest",
        "wrapped around her chest", "high on her chest", "at her chest",
        "covers her chest", "covering her chest", "last wrap", "final turn",
        "final wrap", "last turn", "vitok", "spans her chest",
        "cinched under the bust", "under the bust", "bandeau",
        "tube top", "over the bust",
    ]
    for s in slots:
        if not s.y_card or s.y_card not in ycards:
            continue
        card = ycards[s.y_card]
        expo = (card.get("components") or {}).get("exposure") or {}
        cov = str(expo.get("cover_object", "") or "").lower()
        if not cov:
            continue
        # заявка cover_object относится к груди?
        cov_breast = any(z in cov for z in breast_zs) or "соск" in cov or "груд" in cov
        if not cov_breast:
            continue  # заявка на другую зону — вне этого гейта
        st["cover_cards"] += 1
        pos_l = (s.pos or "").lower()
        pos_lines_l = [l.lower() for l in (s.pos_lines or [s.pos or ""]) if l]
        # объект прикрытия упомянут в POS?
        obj_hits = [o for o in COVER_OBJS if o in pos_l]
        if not obj_hits:
            st["ok"] += 1  # объект не назван в POS — территория yStamp вплетения
            continue
        # связка «объект на груди» / «поднят к груди»?
        bridged = any(b in pos_l for b in LIFT_BRIDGE)
        # v1.37.0 (калибровка Y585 T5-40): объект, физически живущий на
        # талии/в кулаках/на подушке (строка с объектом БЕЗ слов зоны
        # груди), грудь не прикрывает — даже если ДРУГАЯ строка заявляет
        # зону: «пояс сквозь кулаки + хвост на подушке» и «виток поверх
        # груди» без моста = геометрический промах (автор: невозможно без
        # описания, КАК пояс поднят и чем удерживается). Границы слов
        # обязательны: «lap» ⊄ «lapel», «waist» ⊄ «waistline»
        def _wb(word):
            return re.compile(r"(?<![\w-])" + re.escape(word) + r"(?![\w-])")
        obj_res = [_wb(o) for o in obj_hits]
        zone_res = [_wb(z) for z in breast_zs]
        WAIST_CONTEXT = [
            "cushion", "lap", "waist", "fists", "feeding", "pooling",
            "pooled", "navel", "hips", "midriff", "on the seat", "seat",
            "her fists", "through her fists", "table",
        ]
        waist_res = [_wb(w) for w in WAIST_CONTEXT]
        waist_lines = [
            ln for ln in pos_lines_l
            if any(rx.search(ln) for rx in obj_res)
            and not any(rx.search(ln) for rx in zone_res)
            and any(rx.search(ln) for rx in waist_res)
        ]
        # v1.37.0 (калибровка P11/Y589: false positive): полные вещи
        # (платье/халат/фартук-bib) легально живут на бёдрах И закрывают
        # грудь — hem на бёдрах не противоречит sheer-заявке на груди.
        # Противоречие — только для КОРОТКИХ талиевых объектов, которые
        # физически не дотягиваются до груди без моста: sash/belt/obi/
        # band/ribbon (Y585-класс: пояс сквозь кулаки)
        SHORT_WAIST_OBJS = {"sash", "belt", "obi", "band", "ribbon"}
        short_objs = [o for o in obj_hits if o in SHORT_WAIST_OBJS]
        if not short_objs:
            waist_lines = []
        on_zone = any(
            any(rx.search(ln) for rx in zone_res) for ln in pos_lines_l)
        if bridged or (on_zone and not waist_lines):
            st["ok"] += 1
            continue
        if waist_lines and not bridged:
            st["geometry_miss"].append(s.sid)
            entry = (
                s.sid, "y-cover",
                f"cover_object карты {s.y_card} заявляет прикрытие груди "
                f"(«{cov[:60]}»), но объект ({', '.join(obj_hits[:3])}) "
                "физически живёт на талии/в кулаках/на подушке "
                "(«feeding through her fists / tail pooling on the "
                "cushion») без связки «поднят к груди/удерживается» — "
                "пояс на талии не прикрывает соски; либо перестроить "
                "карту (объект поднят и удержан: «held taut across her "
                "chest»), либо сменить вещь/класс экспозиции — красивое "
                "название карты ≠ физическая геометрия (SYSTEM REPAIR "
                "T5-40, PHASE 3: Y585)")
            (fails if hard_era else warns).append(entry)
    return st


def check_abpair(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 abPair (SYSTEM REPAIR T5-40, PHASE 5): железное правило A/B.
    Т5-40 пары были грязными: H-23 контроль P26 нёс depth of field в NEG;
    H-25 контроль P32 нёс sharp focus в NEG; H-29 NEG веток различался;
    H-28 ветка B сохраняла absurdres/intricate details из кластера A;
    обе ветки H-23 несли 80s bounce. Гейт: (1) POS пар различается ТОЛЬКО
    variable-блоком (побайтовое сравнение нормализованных строк вне
    различий); (2) NEG идентичен; (3) заявленная переменная не в NEG;
    (4) Screening-клетки (P33-класс, одиночные) — вне диффа."""
    cfg = GATES.get("abPair")
    zero = {"mode": "silent", "pairs": 0, "clean": 0, "dirty": [],
            "neg_mismatch": [], "neg_polluted": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    # пары объявлены в теле слота строкой «ТЕСТ … пара (PXX, PYY)» или
    # «пара с PYY» (P27: «пара с P28 — кластер качества…»)
    pair_re = re.compile(r"пара\s*\((P\d+),\s*(P\d+)\)", re.I)
    pair2_re = re.compile(r"пара\s+с\s+(P\d+)", re.I)
    by_sid = {s.sid: s for s in slots}
    declared = {}
    for s in slots:
        body = "\n".join(s.body_lines or [])
        for m in pair_re.finditer(body):
            a, b = m.group(1), m.group(2)
            declared[(a, b)] = s.sid  # слот-носитель объявления
        for m in pair2_re.finditer(body):
            other = m.group(1)
            if other != s.sid:
                key = (min(s.sid, other), max(s.sid, other))
                declared.setdefault(key, s.sid)
    for (a, b), decl_sid in sorted(declared.items()):
        sa, sb = by_sid.get(a), by_sid.get(b)
        if not sa or not sb:
            continue
        st["pairs"] += 1
        # (2) NEG идентичен
        na = norm_ws(sa.neg or "").strip().lower()
        nb = norm_ws(sb.neg or "").strip().lower()
        if na != nb:
            st["neg_mismatch"].append(f"{a}+{b}")
            entry = (
                a, "ab-pair",
                f"пара ({a}, {b}): NEG веток различается — чистый A/B "
                "требует идентичного NEG (H-29 T5-40: P29 NEG шире P30 на "
                "quality-теги) — выровнять NEG до побайтового совпадения")
            (fails if hard_era else warns).append(entry)
        # (3) переменная не в NEG: теги, уникальные для POS одной ветки,
        # не должны встречаться в NEG ни одной ветки
        ta = [w for w in words(sa.pos.lower())]
        tb = [w for w in words(sb.pos.lower())]
        sa_set, sb_set = set(ta), set(tb)
        variable_tokens = (sa_set - sb_set) | (sb_set - sa_set)
        polluted = {t for t in variable_tokens
                    if len(t) >= 5 and (t in na or t in nb)}
        if polluted:
            st["neg_polluted"].append(f"{a}+{b}")
            entry = (
                a, "ab-pair",
                f"пара ({a}, {b}): тестируемая переменная встречается в NEG "
                f"({', '.join(sorted(polluted)[:5])}) — контроль не имеет "
                "права подавлять проверяемый тег (H-23 T5-40: depth of "
                "field в NEG P26; H-25: sharp focus в NEG P32) — убрать "
                "переменную из NEG обеих веток")
            (fails if hard_era else warns).append(entry)
        # (1) POS различается только variable-блоком: дифф строк
        la = [norm_ws(l).lower() for l in (sa.pos_lines or []) if l]
        lb = [norm_ws(l).lower() for l in (sb.pos_lines or []) if l]
        if not la or not lb:
            continue
        # выравнивание: строки, идентичные в обеих ветках, — константы;
        # различающиеся — кандидаты variable-блока. Побайтовое сравнение
        # множеств общих строк + числа уникальных строк каждой ветки.
        common = [l for l in la if l in lb]
        uniq_a = [l for l in la if l not in lb]
        uniq_b = [l for l in lb if l not in la]
        max_tok = int(cfg.get("varBlockMaxTokens", 6))
        # допущение: уникальные строки — это OPENER/variable-блок; их может
        # быть мало (пары обязаны делят сцену вербатим). Много уникальных
        # строк = сцена не общая — грязная пара.
        if len(common) < max(1, len(la) - 2) and len(uniq_a) > 2:
            st["dirty"].append(f"{a}+{b}")
            entry = (
                a, "ab-pair",
                f"пара ({a}, {b}): общих строк POS {len(common)}/{len(la)} — "
                "пара обязана делить сцену вербатим, различие — ТОЛЬКО "
                "variable-блок (LAWS §5, одна переменная на пару); "
                f"уникальных строк ветки A: {len(uniq_a)}")
            (fails if hard_era else warns).append(entry)
        else:
            # строки совпали кроме малой дельты — считаем delta-токены
            delta_n = len(sa_set - sb_set) + len(sb_set - sa_set)
            if delta_n > max_tok * 2:
                st["dirty"].append(f"{a}+{b}")
                entry = (
                    a, "ab-pair",
                    f"пара ({a}, {b}): дифф POS {delta_n} токенов — "
                    f"переменная обязана быть ОДНОЙ (≈≤{max_tok} тегов), "
                    "а не переписанной сценой (H-28 T5-40: ветка B несла "
                    "остатки кластера A)")
                (fails if hard_era else warns).append(entry)
            else:
                st["clean"] += 1
    return st


def check_guest_identity(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 guestIdentity (SYSTEM REPAIR T5-40, PHASE 4): Nicole Demara
    с полным Appearance-раном — МЕНЕЕ узнаваема, чем без него (авторский
    тест). Guest ≠ OC: автоматический Appearance Injection через OC-механику
    портит идентичность — имя и обученные триггеры модели первичны. Гейт:
    (1) appearance_run-стемы ростера НЕ вплетены в POS гостя (FAIL);
    (2) имя живёт ровно один раз, последней строкой; (3) франшиза-триггер
    разрешён (глобальный IP-бан отменён автором 2026-12-03).

    v1.38.0 (приказ автора 2026-12-05, вербатим: «ну я же говорил, никакого
    описания глаз, волос и других каких-то appearance в слотах с гостями
    давай-ка убирай, потом выясним какого лешего они там появились»):
    НОЛЬ appearance в слоте гостя — не только дословный ран ростера.
    T5-41 пронёс ПОЛНЫЕ appearance-строки парафразом (hair/eyes/skin/
    build/bust — «dark-brown hair in waves with a side part, amber eyes,
    fair skin, curvy slim build, full bust») под порогом ≥2 дословных
    стемов — гейт молчал, слоты несли инъекцию. Теперь: (1) лексикон
    cfg.zeroAppearance сканит ВСЁ тело слота (POS/IE/Gar/Body/HS) и
    валит на любом слове; (2) порог дословных стемов ≥1. gaze/мимика/
    smile — выражение, не описание внешности: лексиконом не тронуты."""
    cfg = GATES.get("guestIdentity")
    zero = {"mode": "silent", "guests": 0, "identity_clean": 0,
            "injected": [], "franchise_triggers": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    zcfg = cfg.get("zeroAppearance") or {}
    zwords = [str(w).lower() for w in zcfg.get("lexicon", [])]
    zwords += [str(w).lower() for w in zcfg.get("skinPatterns", [])]
    zres = [re.compile(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])")
            for w in zwords]
    roster = load_guest_roster()
    index = {}
    for g in roster.get("guests", []):
        index[_guest_norm(g.get("canonical_name"))] = g
    for s in slots:
        toks = [t.strip() for t in s.paren.split("·")]
        guest_decl = None
        for t in toks[1:]:
            m = re.match(r"^[Gg]uest:\s*(.+?)\s*$", t)
            if m:
                guest_decl = m.group(1).strip()
                break
            if (not t or t in {"R+", "R", "PG-13", "X", "—"}
                    or re.match(r"^(Y\d|P\d{1,3}_|R\d|PL\d|CR-|H-|K\d|D\d)", t)):
                break
        if not guest_decl:
            continue
        entry = index.get(_guest_norm(guest_decl))
        if entry is None:
            continue  # неизвестный гость — территория guestGate
        st["guests"] += 1
        pos_name = str(entry.get("pos_name", "")).strip()
        run = str(entry.get("appearance_run", "") or "").lower()
        pos_l = (s.pos or "").lower()
        # франшиза-триггер разрешён
        franchise = str(entry.get("franchise", "")).lower()
        if franchise and franchise in pos_l:
            st["franchise_triggers"].append(s.sid)
        # ── v1.38.0 zero-tolerance: лексикон appearance по ВСЕМУ телу слота
        # (POS/IE/Gar/Body/HS) — приказ 2026-12-05 «никакого описания глаз,
        # волос и других каких-то appearance в слотах с гостями»; парафраз
        # ловится так же, как дословный ран (T5-41-дыра закрыта)
        slot_l = "\n".join(s.body_lines).lower()
        zero_hits = [w for w, rx in zip(zwords, zres) if rx.search(slot_l)]
        if zero_hits:
            st["injected"].append(s.sid)
            entry_msg = (
                s.sid, "guest-identity",
                f"Guest «{entry.get('canonical_name')}» несёт appearance в "
                f"слоте ({', '.join(zero_hits[:6])}) — НОЛЬ-tolerance "
                "(приказ 2026-12-05: «никакого описания глаз, волос и "
                "других каких-то appearance в слотах с гостями»): "
                "идентичность несут имя (последняя строка POS) и "
                "франшиза-триггер; gaze/мимика — выражение, не внешность "
                "(guestIdentity v1.38.0)")
            (fails if hard_era else warns).append(entry_msg)
            continue
        # appearance_run-стемы (короткие значимые слова) НЕ должны
        # вплетаться в POS: цвет волос/глаз/кожа/тело — injecting портит
        # узнаваемость (Nicole-тест автора)
        stop = {"hair", "eyes", "skin", "figure", "with", "worn", "loose",
                "past", "above", "left", "ankle", "tattoo", "tattoos"}
        run_stems = {w for w in re.findall(r"[a-z][a-z\-]{5,}", run)
                     if w not in stop}
        injected = {w for w in run_stems if w in pos_l}
        if injected and len(injected) >= 1:
            st["injected"].append(s.sid)
            entry_msg = (
                s.sid, "guest-identity",
                f"Guest «{entry.get('canonical_name')}» несёт "
                f"{len(injected)} стем(ов) appearance_run в POS "
                f"({', '.join(sorted(injected)[:5])}) — v1.38.0: порог "
                "стемов ≥1 (T5-41 пронёс полный ран парафразом под "
                "порогом ≥2 — дыра закрыта); Guest по умолчанию НЕ "
                "получает Appearance Injection: имя (последняя строка) "
                "и франшиза-триггер первичны, полный Appearance-ранOC-"
                "механикой портит узнаваемость (авторский тест Nicole "
                "Demara: без Appearance узнаваемее; IP-франшизы в POS "
                "разрешены с 2026-12-03)")
            (fails if hard_era else warns).append(entry_msg)
        else:
            st["identity_clean"] += 1
    return st


def check_style_drift(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 styleDrift (SYSTEM REPAIR T5-40, PHASE 6): P25/P26 несли
    «80s bounce» — вероятный источник ретро-дрейфа лица (автор: лицо в
    стиле аниме 80–90-х). Десятилетние обозначения — не описание формы:
    причёска описывается геометрией объёма. Ретро-эстетика НЕ запрещена
    глобально (тема может требовать) — ловятся только случайные триггеры
    без [INTENTIONAL RETRO]."""
    cfg = GATES.get("styleDrift")
    zero = {"mode": "silent", "hits": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    pats = [str(p).lower() for p in cfg.get("decadePatterns", [])]
    pat_res = [re.compile(r"(?<![\w])" + re.escape(p) + r"(?![\w])", re.I)
               for p in pats]
    for s in slots:
        pos_l = (s.pos or "").lower()
        hits = [p for p, rx in zip(pats, pat_res) if rx.search(pos_l)]
        if not hits:
            continue
        if "[intentional retro" in pos_l:
            continue
        st["hits"].append(s.sid)
        entry = (
            s.sid, "style-drift",
            f"десятилетние/ретро триггеры в POS ({', '.join(hits[:3])}) — "
            "форму описывай геометрией: high-volume layered blowout / "
            "rounded voluminous hair / loose lifted layers / wide curled "
            "ends; «80s bounce» — вероятный источник ретро-дрейфа лица "
            "(T5-40 P25/P26: автор видел аниме 80–90-х); ретро-тема "
            "официально — меткой [INTENTIONAL RETRO] (SYSTEM REPAIR "
            "T5-40, PHASE 6)")
        (fails if hard_era else warns).append(entry)
    return st


def check_rplus_matrix(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 rplusMatrix (SYSTEM REPAIR T5-40, PHASE 1): матрица
    rplus_matrix в rating-recipes.json существовала только текстом —
    THESIS-суммы заполнялись писцом (Interaction 2 за пересчёт денег,
    Composition 2 за свет кассы). Гейт делает матрицу машинно проверяемой:
    THESIS R+ слота несёт «R+ МАТРИЦА: … СУММА N» — гейт сверяет (1) все 7
    компонентов, (2) уровни 0–3, (3) сумму в окне, (4) CARRIER ≥2,
    (5) ≥2 усилителя ≥2, (6) INTERACTION ≥2 → контакт-глагол с заявкой в
    POS, (7) COMPOSITION ≥2 → зона-центричная композиция. Матрица —
    диагностика, НЕ вердикт: автор судит рендер (rplus_acceptance)."""
    cfg = GATES.get("rplusMatrix")
    zero = {"mode": "silent", "matrixes": 0, "valid": 0, "broken": [],
            "declared_not_delivered": []}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    comps = cfg.get("components", [])
    lo, hi = (cfg.get("sumWindow") or [8, 11])
    vr = GATES.get("voltRun") or {}
    ctx_toks = [t.lower() for t in vr.get("interactionContext", [])]
    rtj = _load_rating_techniques()
    hand_stems = {
        w[:5]
        for w in ((rtj.get("volt_run") or {}).get("groups") or {}).get("hands", [])
        if len(w) >= 5
    }
    comp_re = re.compile(
        r"R\+\s*МАТРИЦА[::](.*?)(?:=|СУММА)\s*(\d+)", re.I | re.S)
    lvl_re = re.compile(
        r"(CARRIER|POSE|CAMERA|EXPOSURE|MATERIAL|INTERACTION|COMPOSITION)"
        r"\s*(\d)", re.I)
    for s in slots:
        if s.rating != "R+":
            continue
        # v1.37.0: THESIS многострочен — parse_batch хранит первую строку в
        # s.thesis, продолжение в body_lines; матрица ищется по всему телу
        # слота (шапка + THESIS-блок)
        body = (s.thesis or "") + "\n" + "\n".join(s.body_lines or [])
        m = comp_re.search(body)
        if not m:
            entry = (
                s.sid, "rplus-matrix",
                "R+ THESIS без машинной строки матрицы «R+ МАТРИЦА: … = "
                "СУММА N» — rplus_matrix (rating-recipes) обязана быть "
                "проверяемой, а не рукописной декларацией (SYSTEM REPAIR "
                "T5-40: матрица была текстом, кода не было)")
            (fails if hard_era else warns).append(entry)
            continue
        st["matrixes"] += 1
        body, total = m.group(1), int(m.group(2))
        levels = {k: int(v) for k, v in lvl_re.findall(body.upper())}
        problems = []
        missing = [c for c in comps if c not in levels]
        if missing:
            problems.append(f"нет компонентов: {', '.join(missing)}")
        bad_lv = [f"{k}={v}" for k, v in levels.items() if v > 3]
        if bad_lv:
            problems.append(f"уровни >3: {', '.join(bad_lv)}")
        if not (lo <= total <= hi):
            problems.append(f"сумма {total} вне окна {lo}-{hi}")
        if levels.get("CARRIER", 0) < 2:
            problems.append("CARRIER <2 — закрытый наряд не компенсируется")
        amps = [k for k in ("POSE", "CAMERA", "EXPOSURE", "MATERIAL",
                            "INTERACTION", "COMPOSITION")
                if levels.get(k, 0) >= 2]
        if len(amps) < 2:
            problems.append(
                f"усилителей ≥2 только {len(amps)} ({', '.join(amps) or '—'}) "
                "— носитель-одиночка не собирает R+ (закон согласованности)")
        # INTERACTION ≥2 обязан иметь контакт с заявкой в POS
        if levels.get("INTERACTION", 0) >= 2:
            lines_l = [l.lower() for l in (s.pos_lines or [s.pos or ""]) if l]
            has_contact = any(
                (set(w[:5] for w in words(ln) if len(w) >= 5) & hand_stems)
                and any(t in ln for t in ctx_toks)
                for ln in lines_l)
            if not has_contact:
                problems.append(
                    "INTERACTION ≥2 без контакт-глагола с заявкой в POS — "
                    "пересчёт денег/держание бокала Interaction не является "
                    "(T5-40 P04)")
                st["declared_not_delivered"].append(s.sid)
        # COMPOSITION ≥2 — зона-центричная композиция (не освещение)
        if levels.get("COMPOSITION", 0) >= 2:
            pos_l = (s.pos or "").lower()
            comp_anchor = any(
                t in pos_l for t in (
                    "viewed from below", "viewed from above", "viewed from the side",
                    "close on", "close-up", "closeup", "upper body", "cowboy shot",
                    "close crop", "from her knees", "profile", "over her shoulder"))
            if not comp_anchor:
                problems.append(
                    "COMPOSITION ≥2 без композиционного якоря зоны — свет "
                    "сцены композицией не является (T5-40: «кассовая лампа»)")
        if problems:
            st["broken"].append(s.sid)
            entry = (
                s.sid, "rplus-matrix",
                f"матрица R+ декларативна: {'; '.join(problems)} — "
                "матрица = диагностика сборки, проверяется машиной; "
                "авторский визуальный вердикт остаётся источником истины "
                "(rplus_acceptance, В45)")
            (fails if hard_era else warns).append(entry)
        else:
            st["valid"] += 1
    return st


def check_affect(slots, warns, fails, batch_no=-1, retro=False):
    """v1.37.0 affect (заказ Y SYSTEM RECOVERY, 2026-12-03): y_assembly
    определяет 5 компонентов — эмоционального слоя НЕТ. Y584–Y600 не несли
    ни мимики, ни взгляда, ни румянца. Гейт: (1) new modern Y-карта (era
    modern, born ≥ волны AFTER HOURS 1.29.0) обязана нести components.affect
    со всеми полями; (2) affect-поля facial_action/gaze_target/body_signal
    ДОЕЗЖАЮТ в POS/FACE (стемы) — «THESIS обещает эмоцию, POS не несёт» =
    ошибка доставки; (3) gaze_target ≠ POV камеры — позиция зрителя не
    направление взгляда; (4) not_applicable требует причину. Старые Y без
    affect задним числом НЕ ошибочны (история не переписывается)."""
    cfg = GATES.get("affect")
    zero = {"mode": "silent", "modern_new": 0, "with_affect": 0,
            "no_affect": [], "not_delivered": [], "na": 0}
    if not cfg:
        return zero
    if 0 <= batch_no < int(cfg.get("applyFrom", 10 ** 9)) and not retro:
        return zero
    hard_era = (not retro) and batch_no >= int(cfg.get("failFrom", 10 ** 9))
    zero["mode"] = "FAIL" if hard_era else ("WARN" if not retro else "RETRO-WARN")
    st = dict(zero)
    ycards = load_y_cards()
    req = cfg.get("requiredFields", [])
    deliv = cfg.get("deliveryFields", [])
    na_val = str(cfg.get("notApplicable", "not_applicable"))
    # волна AFTER HOURS Y584+ — граница «новых» modern-карт
    AFFECT_FROM = 584
    for s in slots:
        if not s.y_card or s.y_card not in ycards:
            continue
        card = ycards[s.y_card]
        try:
            ynum = int(s.y_card[1:])
        except ValueError:
            continue
        is_new_modern = (
            str(card.get("era", "")) == "modern" and ynum >= AFFECT_FROM)
        if not is_new_modern:
            continue  # старые карты — совместимость, не ошибка
        st["modern_new"] += 1
        affect = (card.get("components") or {}).get("affect") or {}
        if not affect:
            st["no_affect"].append(s.sid)
            entry = (
                s.sid, "affect",
                f"modern Y-карта {s.y_card} без affect-слоя — новая волна "
                "обязана нести {emotion, facial_action, gaze_target, "
                "head_orientation, body_signal, intensity}: Y = поза × POV × "
                "камера × экспозиция × ЭМОЦИЯ; не-применимо — только "
                "честный not_applicable с причиной (заказ Y SYSTEM "
                "RECOVERY 2026-12-03: Y584–Y600 — 17 карт без единой "
                "инструкции румянца/мимики/взгляда)")
            (fails if hard_era else warns).append(entry)
            continue
        st["with_affect"] += 1
        missing = [f for f in req if f not in affect]
        if missing:
            entry = (
                s.sid, "affect",
                f"аffect карты {s.y_card} без полей: {', '.join(missing)}")
            (fails if hard_era else warns).append(entry)
        # not_applicable с причиной
        if str(affect.get("facial_action", "")).lower().startswith(na_val):
            if not str(affect.get("intensity", "")).strip():
                st["na"] += 1
            else:
                st["na"] += 1
            continue
        # доставка: стемы facial_action / gaze_target / body_signal в POS
        pos_l = (s.pos or "").lower()
        pos_stems = set(words(pos_l))
        undelivered = []
        for f in deliv:
            val = str(affect.get(f, "") or "").lower()
            if not val or val.startswith(na_val):
                continue
            fwords = [w for w in words(val) if len(w) >= 5]
            if fwords and not any(w in pos_stems for w in fwords):
                undelivered.append(f)
        if undelivered:
            st["not_delivered"].append(s.sid)
            entry = (
                s.sid, "affect",
                f"аffect карты {s.y_card} не доставлен в POS: "
                f"{', '.join(undelivered)} — «THESIS обещает эмоцию, POS "
                "её не несёт» = ошибка доставки (заказ Y RECOVERY §7); "
                "FACE-блок обязан нести рисуемые признаки, не только цвет "
                "глаз и stylized 2D anime face")
            (fails if hard_era else warns).append(entry)
    return st


def check_char_spec(slots, fails, warns, batch_no=-1):
    """Директива автора 2026-11-01 (рендер Hana для закрепления, чат):
    «ВЕЗДЕ должно быть указано ВСЁ о персонаже… палитра это епта не
    паннацея, всё надо указывать в позитиве, каждую рисуемую мелочь».

    Гейт char-spec: POS каждого слота несёт идентичность ЯВНО — цвет волос,
    цвет глаз, кожу, тело (список require в gates.json — вето автора правкой
    списка). Пропущенный параметр = импровизация рендерера: урок T5-09
    P26/P31 (EXP) — POS без единого тега волос, NEG запретил только
    blonde/silver/white, рендер вывел цвет из палитры P54_ART_DECO_PLATINUM
    (platinum-silver) → незаписанный блонд, закреплённый автором как канон
    Hana (oc-canon v2.5.0). E3-развязка hair-eye-library подтверждена
    законом: палитра — настроение/свет, hair/eye — идентичность.
    Исторические партии (номер < applyFrom) — WARN-эра, задним числом не
    переписываются (урок F2). ⚗-метка НЕ освобождает: идентичность — не
    предмет эксперимента (в отличие от заявки, check_salience).
    """
    cfg = GATES["charSpecGate"]
    require = set(cfg.get("require", []))
    if not require:
        return
    hair_stems, eye_stems = _char_spec_stems()
    hair_re = re.compile(
        rf"\b(?:{_stem_alt(hair_stems)})[a-z-]*\s+(?:[a-z-]+\s+){{0,2}}hair\b",
        re.I,
    )
    # причёска без слова hair: «choppy black bob», «a choppy black bob»
    hair_style_re = re.compile(
        rf"\b(?:{_stem_alt(hair_stems)})[a-z-]*\s+(?:[a-z-]+\s+){{0,2}}"
        rf"(?:{'|'.join(cfg.get('hairStyleWords', []))})\b",
        re.I,
    )
    eye_pre_re = re.compile(
        rf"\b(?:{_stem_alt(eye_stems)})[a-z-]*\s+(?:[a-z-]+\s+){{0,1}}eyes?\b",
        re.I,
    )
    # цвет ПОСЛЕ слова глаза: «left eye red, right eye blue», face-lock
    # «anime eyes (wine-red, mood)»
    eye_post_re = re.compile(r"\beyes?\b\s*(?:\()?\s*([a-z][a-z-]*)", re.I)
    skin_re = re.compile(r"\bskin\b", re.I)
    body_re = re.compile(
        r"\b(?:build|breasts|body|figure|bust|chest|hips|waist|thighs|fullness|hourglass)\b",
        re.I,
    )
    hair_alt = cfg.get("hairAlt", [])
    skin_alt = cfg.get("skinAlt", [])
    eye_exempt = cfg.get("eyeExempt", [])
    escalated = cfg["mode"] == "fail" and not (
        cfg.get("applyFrom") and batch_no < cfg["applyFrom"]
    )
    sink = fails if escalated else warns
    era = (
        f"FAIL с T5-{cfg.get('applyFrom', '?'):02d}"
        if escalated
        else f"WARN-эра: FAIL с T5-{cfg.get('applyFrom', '?'):02d}"
    )
    for s in slots:
        # v1.38.0 (приказ 2026-12-05): Guest-слоты освобождены от charSpec
        # «ВЕЗДЕ ВСЁ» — идентичность гостя несут имя-тег (последняя строка
        # POS) + франшиза-триггер (guestIdentity era 41); appearance в
        # гостевом слоте запрещён нулевой толерантностью: «никакого
        # описания глаз, волос и других каких-то appearance в слотах с
        # гостями». Требование hair/eye/skin/body вернуло бы инъекцию —
        # закон OC/human-слотов, не гостей.
        if re.search(r"[Gg]uest:\s*\S", s.paren):
            continue
        low = s.pos.lower()
        missing = []
        if "hairColor" in require and not (
            hair_re.search(s.pos)
            or hair_style_re.search(s.pos)
            or any(a in low for a in hair_alt)
        ):
            missing.append("цвет волос")
        if "eyeColor" in require:
            eye_ok = bool(eye_pre_re.search(s.pos)) or any(
                _token_has_stem(m.group(1), eye_stems)
                for m in eye_post_re.finditer(s.pos)
            )
            if not eye_ok and any(a in low for a in eye_exempt):
                eye_ok = True  # глаза не видны: вуаль/повязка
            if not eye_ok:
                missing.append("цвет глаз")
        if "skin" in require and not (
            skin_re.search(s.pos) or any(a in low for a in skin_alt)
        ):
            missing.append("кожа")
        if "body" in require and not body_re.search(s.pos):
            missing.append("тело")
        if missing:
            sink.append(
                (s.sid, "char-spec",
                 f"POS без {', '.join(missing)} — параметр не задан, рендерер "
                 f"импровизирует (F-016, директива «ВЕЗДЕ ВСЁ» 2026-11-01; {era})")
            )


def check_registry(slot, registries, warns):
    """Аудит 2026-10-31, F4/рек.3: коды слота против реестров specs/*.json."""
    pairs = [
        ("палитра", registries["palettes"], [slot.palette]),
        ("поза", registries["poses"], [slot.pose]),
        ("кинетика", registries["kinetics"], slot.kinetics),
        ("носитель", registries["carriers"], slot.carriers),
    ]
    for kind, (path, ids), codes in pairs:
        for c in codes:
            if c and c not in ids:
                warns.append(
                    (slot.sid, "registry",
                     f"{kind} {c} не в реестре {path} — опечатка кода? (аудит 2026-10-31, F4)")
                )


def check_pos_floors(slots, text, oc_names, warns, batch_no=-1):
    """Аудит 2026-10-31, §8: сторона POS, которую гейты v1.1 не видели.
    v1.32.0: metaWords (В64 литералистика, вердикт T5-36) — модель
    рисует предметы от техника-слов (Brush → расчёски, Camera → камеры);
    applyFrom 37, история задним числом не бьётся."""
    cfg = GATES["posFloors"]
    title = batch_title(text)
    # имена-омонимы обычных слов (ash/doe/rue/sol/mab) матчатся только
    # с заглавной — «ash-brown hair» и «pale ash» не имя OC (v1.2.1 прогон)
    case_names = set(cfg.get("namesCaseSensitive", []))
    for s in slots:
        if re.search(r"\bmilf\b", s.pos, re.I):
            warns.append(
                (s.sid, "pos-floors",
                 "слово milf в POS — banned everywhere (policy writer_rules)"))
        if "[intentional]" not in s.pos.lower():
            for dw in cfg["deviceWords"]:
                if re.search(rf"\b{re.escape(dw)}\b", s.pos, re.I):
                    warns.append(
                        (s.sid, "pos-floors",
                         f"приборное слово «{dw}» в POS — закон света v2: свет поведением, прибор только по [INTENTIONAL] (T5-06)"))
        for nm in oc_names:
            if nm in case_names:
                hit = re.search(rf"\b{re.escape(nm)}\b", s.pos)
            else:
                hit = re.search(rf"\b{re.escape(nm)}\b", s.pos, re.I)
            if hit:
                warns.append(
                    (s.sid, "pos-floors",
                     f"имя OC «{nm}» в POS — имена OC никогда не в POS (LAWS §2.4)"))
        for ip in cfg["ipNames"]:
            if ip.lower() in s.pos.lower():
                warns.append(
                    (s.sid, "pos-floors",
                     f"IP-имя «{ip}» в POS (LAWS §6)"))
        if title and title.lower() in s.pos.lower():
            warns.append(
                (s.sid, "pos-floors",
                 f"титул темы «{title}» целиком в POS — тема живёт тегами по делу (LAWS §6)"))
    # v1.32.0 В64 (вердикт T5-36, дословно: «Она рисует расчёски ебаные от
    # слова Brush, камеры рисует от слова Camera и всё такое»): техника-
    # слово спавнит предмет. [INTENTIONAL] освобождает (механизм приборных
    # слов), канонический носитель-фраза («camera between her knees»,
    # Закон 2) легальна — попадание внутри её спана не считается.
    meta_words = cfg.get("metaWords") or []
    meta_from = int(cfg.get("metaWordsApplyFrom", 10 ** 9))
    if meta_words and not (0 <= batch_no < meta_from):
        carrier_spans = {}
        for c in (GATES.get("carrierTruth") or {}).get("carriers", []):
            t = str(c.get("token", "")).lower()
            if t and any(w == p for p in t.split() for w in meta_words):
                carrier_spans[t] = re.compile(re.escape(t))
        for s in slots:
            pos_l = (s.pos or "").lower()
            if not pos_l or "[intentional]" in pos_l:
                continue
            legal = [
                m.span() for pat in carrier_spans.values() for m in pat.finditer(pos_l)
            ]
            for mw in meta_words:
                hit = False
                for m in re.finditer(rf"\b{re.escape(mw)}\b", pos_l):
                    if any(a <= m.start() and m.end() <= b for a, b in legal):
                        continue
                    hit = True
                    break
                if hit:
                    warns.append(
                        (s.sid, "pos-floors",
                         f"мета-слово «{mw}» в POS — модель литеральна (В64): "
                         "техника-слово спавнит предмет (Brush→расчёски, "
                         "Camera→камеры, вердикт T5-36); ракурс — точкой "
                         "зрения (from below/over-shoulder/close on X), "
                         "предмет — [INTENTIONAL] или буквальным тегом"))

    # v1.33.0 В66 (Prose PLUS v3, срыв T5-37 P19/Y24 «chest map» →
    # модель нарисовала карту на груди): поэтический синоним = ложный
    # объект на теле/в сцене. Два словаря posFloors.metaphorObjects:
    # phrases — готовые метафоры и системная проза («no claim carried —
    # …»), nouns — предметные слова, чей переносный смысл рисуется как
    # предмет (map/atlas/ledger/poem/verse/hymn/psalm/field);
    # [INTENTIONAL] освобождает (настоящий предмет сцены легален —
    # карта на стене, гроссбух на столе); applyFrom 38.
    mo = cfg.get("metaphorObjects") or {}
    mo_phrases = mo.get("phrases") or []
    mo_nouns = mo.get("nouns") or []
    mo_from = int(mo.get("applyFrom", 10 ** 9))
    if (mo_phrases or mo_nouns) and not (0 <= batch_no < mo_from):
        for s in slots:
            pos_l = (s.pos or "").lower()
            if not pos_l or "[intentional]" in pos_l:
                continue
            for ph in mo_phrases:
                if re.search(rf"\b{re.escape(ph)}\b", pos_l):
                    warns.append(
                        (s.sid, "pos-floors",
                         f"метафора-объект «{ph}» в POS — модель литеральна "
                         "(В66, Prose PLUS v3): поэтический синоним = "
                         "ложный объект в кадре (chest map → fabric "
                         "stretched tight over the breasts); замена — "
                         "физикой, не поэзией; настоящий предмет сцены — "
                         "[INTENTIONAL]"))
            for noun in mo_nouns:
                if re.search(rf"\b{re.escape(noun)}\b", pos_l):
                    warns.append(
                        (s.sid, "pos-floors",
                         f"слово-предмет «{noun}» в POS — метафора-объект? "
                         "(В66, Prose PLUS v3): переносный смысл рисуется "
                         "как предмет (map → карта на коже, ledger → "
                         "гроссбух в кадре); настоящий предмет сцены — "
                         "[INTENTIONAL], метафора — физической заменой"))


def check_race_cast(header, slots, statuses, warns, fails, batch_no=-1, oc_names=(), retro=False):
    """Аудит 2026-10-31, §8: каст кинов против races.json и шапки.
    v1.18.0: policy v2.0 (В40, вердикт T5-29, пункт 3) — человек основа,
    кин опция: окно 0–10 вместо вилки 12–14; с failFrom — FAIL."""
    cfg = GATES["raceCast"]
    # Ревизия 2026-11-01, 1.7: is_oc-фильтр вместо жанрового — миграция
    # ocClassGate (T5-10: жанр OC → EXQUISITE) не разваливает каст.
    mains = [
        s for s in slots
        if s.genre != "EXP" and not is_oc_slot(s, oc_names)
    ]
    counts = Counter(
        c for s in mains for c in re.findall(r"\bR\d{2,3}\b", s.paren)
    )
    for c, n in sorted(counts.items()):
        st = statuses.get(c)
        if c in cfg["quarantine"]:
            warns.append(("BATCH", "race-cast",
                          f"{c} в карантине (races.json v2.3.0) — не назначать (в батче {n}×)"))
        elif st in (None, "?"):
            warns.append(("BATCH", "race-cast",
                          f"{c} не в реестре races.json"))
        elif st not in ("active", "gold"):
            warns.append(("BATCH", "race-cast",
                          f"{c} статус «{st}» — не назначать (в батче {n}×)"))
        if n > cfg["rfMax"]:
            warns.append(("BATCH", "race-cast",
                          f"{c} использован {n}× > RF {cfg['rfMax']}"))
    declared = re.search(r"каст\s+(\d{1,2})/(\d{1,2})", header)
    fact = sum(1 for s in mains if re.search(r"\bR\d{2,3}\b", s.paren))
    if declared and int(declared.group(1)) != fact:
        warns.append(
            ("BATCH", "race-cast",
             f"шапка заявляет каст {declared.group(1)}/{declared.group(2)}, по факту {fact} (аудит 2026-10-31, F5)"))
    # v1.18.0 raceCast policy v2.0 (В40, вердикт T5-29 п.3 «кины - опция,
    # а не основа»): человек — основа, кин — опция; окно 0–10 вместо вилки
    # 12–14. ЭРА ЧЕСТНА (прецедент yStack «задним числом не бьют — золотой
    # корпус цел»): до applyFrom свежие прогоны старых партий держат
    # ЛЕГАСИ-окно v1.8 и не дрейфуют от запертых квитанций; v2.0 включается
    # с эры 30 (FAIL с failFrom) и в --retro (видимая история).
    era = batch_no >= int(cfg.get("applyFrom", 10 ** 9))
    if era or retro:
        lo, hi = cfg["min"], cfg["max"]
        policy = (f"policy v2.0: человек — основа, кин — опция, "
                  f"В40 вердикта T5-29")
    else:
        lo, hi = 12, 14  # легаси-окно v1.8 (аудит 2026-10-31 §8)
        policy = "policy v1.8 (легаси-окно до эры В40)"
    if fact < lo or fact > hi:
        entry = (
            "BATCH", "race-cast",
            f"каст {fact}/{len(mains)} вне окна {lo}–{hi} ({policy})")
        if era and batch_no >= int(cfg.get("failFrom", 10 ** 9)):
            fails.append(entry)
        else:
            warns.append(entry)
    return {"kin": fact, "human": len(mains) - fact,
            "window": [lo, hi], "policy": "v2.0" if (era or retro) else "v1.8"}


def complexity_budget(batch_no):
    """v1.27.0 (тикет-волна 9.3, ПЛАН 5.5): СЛОЖНОСТЬ-БЮДЖЕТ ПАРТИИ — число
    активных секций гейтов на партию печатается числом, рост сложности
    виден (T4-тревога: «машина научилась проходить собственные гейты»).
    Счётчик в квитанции — НЕ новый реестр и НЕ новая доктрина (план §5,
    риск «сложность-бюджет сам станет сложностью»). Активная секция =
    exists в gates.json и её эра наступила (applyFrom ≤ номера партии,
    без applyFrom — всегда). Порог тревоги — решение автора, не машины."""
    total = 0
    active = 0
    pending = []
    for sec, cfg in GATES.items():
        if not isinstance(cfg, dict):
            continue
        total += 1
        af = cfg.get("applyFrom")
        if af is None or (0 <= batch_no >= int(af)):
            active += 1
        else:
            pending.append(f"{sec}·T5-{int(af):02d}")
    return {"active": active, "total": total, "pending": pending}


def check_slot_format(slots, warns):
    """Аудит 2026-10-31, F3/рек.3: метки ⚗/☠ — только за закрывающей скобкой."""
    for s in slots:
        end = s.header_line.rfind(")")
        if end != -1 and any(ch in s.header_line[:end] for ch in "⚗☠"):
            warns.append(
                (s.sid, "slot-format",
                 "метка ⚗/☠ внутри скобок — конвенция: только за скобкой (F3)"))


def is_special_order(path):
    """v1.31.0 (тикет #8): special/SO-NN.md — заказ автора вне цикла батчей.
    Единая точка распознавания для эры (batch_number), батч-деклараций
    (headerContract/storyCards/themeEcho) и устава (specialCharter) —
    раньше «SO-комета» опознавалась по batch_no < 0, что больше не
    держится: SO живёт в актуальной эре машины."""
    p = Path(path)
    return p.parent.name == "special" and bool(re.match(r"SO-\d+$", p.stem))


def special_order_no(path):
    """v1.31.0 (тикет #9): номер SO-заказа (special/SO-21.md → 21);
    не-SO файл → -1. Порог устава applyFromSo сравнивается с этим числом."""
    p = Path(path)
    if p.parent.name == "special":
        m = re.match(r"SO-(\d+)$", p.stem)
        if m:
            return int(m.group(1))
    return -1


def current_era():
    """v1.31.0 (тикет #8): АКТУАЛЬНАЯ ЭРА машины — последняя сданная партия
    + 1: эра, в которой машина собирает новый материал прямо сейчас (в
    эту точку гейты пишут applyFrom уроков: nudeTruth родился с applyFrom 37
    при последней сданной T5-36). SO-комета эру не двигает (номера партий
    не ест), но и не отстаёт: заказ автора живёт в текущей эре — полная
    машина, все гейты, без скидок (приказ автора, тикет #9)."""
    try:
        rows = t5delivery.delivered_batches(batch_dir=ROOT / "batches")
    except Exception:
        rows = []
    nos = [no for no, _p in rows if no and no > 0]
    return (max(nos) + 1) if nos else 1


def batch_number(path):
    """v1.31.0 (тикет #8, аудит Доу): SO-заказ маппится на АКТУАЛЬНУЮ ЭРУ
    машины — последняя сданная партия + 1. Раньше: T5-матчится, SO → -1 —
    эра-гейты с гвардом «0 <= batch_no >= applyFrom» молчали на SO, а
    В57/В61 (гвард «0 <= batch_no < applyFrom») гонялись лишь в WARN-эре
    (hard_era = -1 >= failFrom = False) — заказ автора ехал через машину
    вхолостую. Доказательство аудита: квитанция 2026-11-27-SO-21-v1 без
    ключей carrier_truth/nude_truth. Старые квитанции заперты — история
    не переписывается; новые SO-прогоны идут полной машиной."""
    m = re.search(r"T5-(\d+)", Path(path).name)
    if m:
        return int(m.group(1))
    if is_special_order(path):
        return current_era()
    return -1


def pos_prose(slot):
    """v1.14.0: POS без строк клейма — паспорт (Y-STAMP) не считается в
    n-граммах копипаста: считается исполнение, а не паспорт (LAWS §17.7)."""
    ys = GATES.get("yStamp") or {}
    prefix = ys.get("linePrefix", "Y-STAMP") + ":"
    exempt = bool(ys.get("stamp_exempt_ngrams", True))
    lines = [l for l in getattr(slot, "pos_lines", [])
             if l and not (exempt and l.startswith(prefix))]
    return " ".join(lines) if lines else slot.pos


def pos_grams(slots):
    grams = {}
    n = GATES["copypaste"]["ngramWords"]
    for s in slots:
        wl = words(strip_boilerplate(pos_prose(s)))
        for i in range(len(wl) - n + 1):
            g = " ".join(wl[i: i + n])
            grams.setdefault(g, set()).add(s.sid)
    return grams


def check_cross_batch(batch_path, slots, warns, canon_grams=frozenset()):
    """Аудит 2026-10-31, F6/рек.4: 6-граммы против двух предыдущих партий.

    Ревизия 2026-11-01, 1.8: канон-вербатим ОС (oc-canon.json) не шумит —
    гасится с прозрачным счётчиком (возврат (shared, canonExempt)).
    """
    cfg = GATES["crossBatch"]
    num = batch_number(batch_path)
    prevs = sorted(
        (p for _no, p in t5delivery.delivered_batches(batch_dir=ROOT / "batches")
         if p.resolve() != Path(batch_path).resolve()
         and 0 < batch_number(p) < num),
        key=lambda p: (batch_number(p), p.stat().st_mtime),
        reverse=True,
    )[: cfg["prevDepth"]]
    if not prevs:
        return [], []
    seen = {}
    for p in prevs:
        _, _, pslots = parse_batch(p)
        for g, ids in pos_grams(pslots).items():
            seen.setdefault(g, (p.name, ids))
    hits = []
    canon_exempt = []
    for g, ids in pos_grams(slots).items():
        if g in seen:
            if g in canon_grams:
                canon_exempt.append({"gram": g, "slotsHere": sorted(ids),
                                     "sourceBatch": seen[g][0]})
                continue
            hits.append((sorted(ids), g, seen[g][0], sorted(seen[g][1])))
    if hits:
        src = ", ".join(sorted({h[2] for h in hits}))
        warns.append(
            ("BATCH", "cross-copypaste",
             f"{len(hits)} общих {GATES['copypaste']['ngramWords']}-грамм с предыдущими партиями ({src}) — межбатчевый копипаст (аудит 2026-10-31, F6); детально в квитанции"))
    return [
        {"gram": g, "slotsHere": a, "sourceBatch": p, "slotsThere": b}
        for a, g, p, b in hits[: cfg["maxListed"]]
    ], canon_exempt[: cfg["maxListed"]]


def _argv_value(argv, flag):
    """v1.16.0: значение флага без IndexError — «--json» без значения = exit 2."""
    try:
        i = argv.index(flag)
    except ValueError:
        return None
    if i + 1 >= len(argv) or argv[i + 1].startswith("--"):
        print(f"gates: флаг {flag} требует значение (путь)")
        sys.exit(2)
    return argv[i + 1]


def report_md_from_receipt(receipt, batch_name):
    """2026-11-21 (двойной аудит, P0-04 «Markdown из JSON»): отчёт —
    ПРОИЗВОДНАЯ квитанции, не вторая независимая прогонка. Строит тот же
    --md-формат из JSON-квитанции: доказательство проверки не может
    показывать другую версию гейтов/вердикт, чем зафикировал JSON."""
    tool = str(receipt.get("tool", "tools/gates.py"))
    m = re.search(r"specs/gates\.json v([\d.]+)", tool)
    gver = m.group(1) if m else "?"
    fails = receipt.get("fails") or []
    warns = receipt.get("warns") or []
    verdict = receipt.get("verdict", "?")
    sha = receipt.get("sha256", "?")
    utc = receipt.get("utc", "?")
    lines = [
        f"# Машинная квитанция печи — {batch_name}",
        "",
        f"- Вердикт гейтов: **{verdict}** (FAIL {len(fails)} / WARN {len(warns)})",
        f"- sha256: `{sha}`",
        f"- Прогон: {utc} · specs/gates.json v{gver}",
        f"- Сгенерировано из JSON-квитанции (проверка №13 валидатора: MD ≡ JSON)",
        "",
        "| Слот | Слаг | Жанр | Тир | Канал | Статус | Заявка, токен | POS, слов |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in receipt.get("slot_table") or []:
        lines.append(
            "| {id} | {slug} | {genre} | {rating} | {channel} | {channelStatus} | {claimToken} | {posWords} |".format(**{**{
                "id": "", "slug": "", "genre": "", "rating": "", "channel": "",
                "channelStatus": "", "claimToken": "", "posWords": ""}, **r})
        )
    if fails:
        lines += ["", "## FAIL", ""]
        lines += [f"- **[{f.get('slot', '?')}]** {f.get('gate', '?')}: {f.get('msg', '')}" for f in fails]
    if warns:
        lines += ["", "## WARN", ""]
        lines += [f"- [{w.get('slot', '?')}] {w.get('gate', '?')}: {w.get('msg', '')}" for w in warns]
    return "\n".join(lines) + "\n"


# ── CI-контракт СДАННЫХ партий (P0-06 + тикет CI-red d240683, 2026-12-03) ──
def delivery_replay(batch_stem, fails, receipts_dir=None, index_status=None):
    """Сданная партия судится своей квитанцией сдачи (двойной аудит P0-06:
    «квитанция ≡ факт», а не «квитанция ≡ мечта»).

    Контекст (тикет CI-red d240683, job печь): шаг CI «гейты на свежайшей
    сданной партии» впервые ДОШЁЛ до исполнения 2026-12-03 (до того печь
    всегда падала шагом раньше, на unittest — чекаут без родителя), и
    вскрыл: T5-38 СДАНА с вердиктом FAIL (8 FAIL: P34 не рендерился,
    volt-core/rating-mass известны автору — отчёт
    batches/T5-38.gate-report.md и квитанция
    specs/gate-receipts/2026-12-01-T5-38-v1.json, вердикт FAIL — факт
    сдачи, не поломка). Требовать от СДАННОЙ партии повторный PASS =
    переписывать сдачу задним числом (запрещено: урок F2 «исторические
    партии не переписываются»).

    Честный контракт CI:
      - партия НЕ сдана (draft/ready/superseded/archived) — строгий режим:
        FAIL = exit 1, как было;
      - партия сдана: свежие FAIL обязаны быть ПОДМНОЖЕСТВОМ FAIL её
        квитанции сдачи (после-сдачные легальные синк-патчи могут УБИРАТЬ
        FAIL, добавлять — не могут). Воспроизведение = exit 0 с явным
        маркером «квитанция воспроизведена»; дрейф (новый FAIL) = exit 1.

    Дрейф-проверка СТРОЖЕ прежнего «PASS обязателен»: любой новый FAIL
    против сданного состояния красит CI, даже если вердикт формально PASS.

    Возвращает None (строгий режим) или (ok: bool, message: str).
    """
    import t5delivery  # noqa: локально — сдача читается только здесь

    status = index_status if index_status is not None else t5delivery.status_of(batch_stem)
    if status != t5delivery.DELIVERED:
        return None
    dates = t5delivery.receipt_dates(batch_stem, receipts_dir=receipts_dir)
    if not dates:
        return (False,
                f"гейты: {batch_stem} — партия сдана, но квитанции сдачи нет "
                f"(specs/gate-receipts/) — строгий режим, FAIL = красный CI")
    date, ver = dates[-1]
    rdir = Path(receipts_dir) if receipts_dir else ROOT / "specs" / "gate-receipts"
    suffix = f"-v{ver}" if ver else ""
    rpath = rdir / f"{date}-{batch_stem}{suffix}.json"
    if not rpath.exists():
        cands = sorted(rdir.glob(f"{date}-{batch_stem}*.json"))
        if not cands:
            return (False, f"гейты: {batch_stem} — квитанция {date} не найдена")
        rpath = cands[-1]
    try:
        stored = json.loads(rpath.read_text(encoding="utf-8"))
    except Exception as exc:
        return (False, f"гейты: {batch_stem} — квитанция {rpath.name} не читается: {exc}")
    stored_fp = {(f.get("slot"), f.get("gate")) for f in stored.get("fails", [])}
    now_fp = {(a, g) for (a, g, _m) in fails}
    new = sorted(now_fp - stored_fp)
    if new:
        detail = ", ".join(f"[{a}] {g}" for a, g in new[:6]) + ("…" if len(new) > 6 else "")
        return (False,
                f"гейты: {batch_stem} — ДРЕЙФ против квитанции сдачи "
                f"({rpath.name}): новые FAIL {detail} — инструмент или текст "
                f"партии ушли от сданного состояния")
    return (True,
            f"гейты: {batch_stem} — сданная партия: квитанция воспроизведена "
            f"(FAIL {len(now_fp)}, все из квитанции сдачи {rpath.name}; свежих нет)")


def main():
    argv = sys.argv[1:]
    if len(argv) < 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if argv else 2)
    if argv[0] in ("-v", "--version"):
        print(f"tools/gates.py v1.38.0 · specs/gates.json v{GATES.get('version', '?')}")
        sys.exit(0)

    # 2026-11-21: отчёт ИЗ квитанции — MD не перегоняет батч заново (это
    # врало бы версией гейтов), а печатает зафикированное доказательство
    if argv[0] == "--md-from-receipt":
        if len(argv) < 2:
            print("gates: --md-from-receipt требует путь к JSON-квитанции")
            sys.exit(2)
        rp = Path(argv[1])
        if not rp.is_file():
            print(f"gates: квитанция не найдена: {rp}")
            sys.exit(2)
        receipt = json.loads(rp.read_text(encoding="utf-8"))
        batch_rel = str(receipt.get("batch", "")).strip()
        if not batch_rel:
            print("gates: в квитанции нет поля batch — не понимаю, чей отчёт")
            sys.exit(2)
        out = Path(argv[2]) if len(argv) > 2 and not argv[2].startswith("--") \
            else ROOT / (batch_rel.replace(".md", ".gate-report.md"))
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report_md_from_receipt(receipt, Path(batch_rel).name), encoding="utf-8")
        print(f"отчёт из квитанции {rp.name}: {out}")
        sys.exit(0)

    batch_path = Path(argv[0])
    if not batch_path.is_file():
        print(f"gates: батч не найден: {batch_path}")
        sys.exit(2)
    out_json = None
    _j = _argv_value(argv, "--json")
    if _j is not None:
        out_json = Path(_j)
    out_md = None
    _m = _argv_value(argv, "--md")
    if _m is not None:
        out_md = Path(_m)

    text, header, slots = parse_batch(batch_path)
    batch_no = batch_number(batch_path)
    so_order = is_special_order(batch_path)  # v1.31.0 (тикет #8): SO — полная машина
    fails, warns = [], []
    if not slots:
        # v1.16.0: молчаливый PASS на нулевом парсинге — худший режим отказа
        # (все послотовые проверки исполнялись 0 раз; живой пример — SO-06,
        # шапка слота разорвана переносом строки внутри скобок)
        fails.append(("BATCH", "parse",
                      "0 слотов распарсено — формат шапки слота не совпал "
                      "(ожидается одна строка «P## — slug (мета)»); проверь "
                      "эм-тире, скобки и переносы строки (v1.16.0)"))
    ab_pairs = ab_pairs_from_header(header)
    burned = load_burned()
    channels = load_channels()
    oc_names = load_oc_names()
    race_statuses = load_race_statuses()
    canon_grams = load_canon_grams()
    reg_cfg = GATES["registry"]
    registries = {
        "palettes": (reg_cfg["palettes"],
                     load_registry_ids(reg_cfg["palettes"], r"P\d{1,3}_[A-Z0-9_]+")),
        "poses": (reg_cfg["poses"],
                  load_registry_ids(reg_cfg["poses"], r"PL\d+")),
        "kinetics": (reg_cfg["kinetics"],
                     load_registry_ids(reg_cfg["kinetics"], r"K\d{1,3}")),
        "carriers": (reg_cfg["carriers"],
                     load_registry_ids(reg_cfg["carriers"], r"CR-[A-Z]\d+")),
    }

    slot_rows = []  # fails/warns уже живут с нулевого guards-блока выше (v1.16.0)
    for s in slots:
        check_floors(s, fails, batch_no)
        check_neg_linter(s, fails, warns)
        check_neg_hygiene(s, fails, warns, batch_no, oc_names)
        check_format_gate(s, warns, batch_no)
        idx, sig = claim_token(s)
        check_salience(s, idx, sig, fails, warns)
        check_claim_exists(s, idx, fails, warns, batch_no)
        n = check_pos_budget(s, fails, warns)
        check_burn(s, burned, fails)
        check_registry(s, registries, warns)
        ch_status = ""
        if s.channel and s.channel in channels:
            ch_status = channels[s.channel]["status"]
        slot_rows.append({
            "id": s.sid, "slug": s.slug, "genre": s.genre, "rating": s.rating,
            "channel": s.channel or "", "channelStatus": ch_status,
            "corridor": s.corridor or "",
            "claimToken": idx or "—", "posWords": n,
        })
    cp_canon_exempt = check_copypaste(slots, ab_pairs, fails, warns, canon_grams)
    check_channels(slots, channels, fails, warns)
    fact_rplus = check_corridor(slots, warns, fails, batch_no)  # v1.10.0 corridorAudit; v1.13.0 В33 failFrom
    physics_caught = check_claimphysics(slots, warns, batch_no)  # v1.11.0 В31
    y_stats = check_ycards(slots, warns, batch_no, ab_pairs)  # v1.12.0 Y-first
    ystack_stats = check_ystack(slots, warns, batch_no)  # v1.17.0 Y×CLOSET STACK
    retro = "--retro" in sys.argv  # v1.14.0: ретро-режим новых гейтов (WARN)
    ystamp_stats = check_ystamp(batch_path, slots, warns, fails, batch_no, retro)  # v1.14.0 акт 2
    combo_stats = check_combo_pose(slots, warns, batch_no)  # v1.13.0 акт 1
    concept_caught = check_concept_flag(slots, warns, batch_no)  # v1.12.0
    dress_caught = check_neg_dress_guards(slots, warns, batch_no)  # v1.12.0
    check_details_layer(slots, warns, batch_no, oc_names)  # v1.12.0 В32
    palette_bleed = check_palette_skin(slots, warns, batch_no, retro)  # v1.16.0 В36
    skin_cast = check_skin_cast(slots, warns, batch_no, retro)  # v1.20.0 В48 жёлть
    check_header(text, header, slots, fails, warns, oc_names)
    check_header_contract(header, warns, batch_no, so_order=is_special_order(batch_path))
    moves_declared = check_moves_gate(header, warns, batch_no)
    story_cards_ok = check_story_cards(batch_path, warns, batch_no)
    k1_stats = check_k1_sense(batch_path, warns, batch_no)  # тикет #2: К-1 машинно
    check_pos_floors(slots, text, oc_names, warns, batch_no)
    race_stats = check_race_cast(header, slots, race_statuses, warns, fails, batch_no, oc_names, retro)  # v1.18.0: v2.0 + В40
    check_slot_format(slots, warns)
    check_oc_class_floor(slots, fails, warns, batch_no, oc_names)
    occanon_stats = check_oc_canon(slots, warns, fails, batch_no, retro, oc_names)  # v1.34.0 вердикт T5-38: OC без приказа запрещён
    guest_stats = check_guest_gate(slots, warns, fails, batch_no, retro, oc_names)  # v1.36.0 Guest System (заказ AFTER HOURS)
    check_char_spec(slots, fails, warns, batch_no)
    # v1.18.0: уроки T5-29 (В39–В43) — FAIL-эра с T5-30, T5-29 и старше
    # задним числом не бьются (эра applyFrom 30); --retro показывает WARN-ами
    volt_stats = check_volt_core(slots, warns, fails, batch_no, oc_names, retro, so_order=so_order)  # В39
    exq_stats = check_exquisite_main(slots, warns, fails, batch_no, oc_names, retro, so_order=so_order)  # В41
    exp_hyp_stats = check_exp_hypothesis(slots, warns, fails, batch_no, retro, so_order=so_order)  # В42
    rating_stats = check_rating_truth(slots, warns, fails, batch_no, retro)  # В43
    rating_mass_stats = check_rating_mass(slots, warns, fails, batch_no, oc_names, retro, so_order=so_order)  # В51
    negcanon_stats = check_neg_canon_guard(slots, warns, fails, batch_no, oc_names, retro)  # В55
    negcanon_stats.update(check_special_neg_canon(batch_path, warns, fails, retro))  # В55: SO-файлы — без эры
    charter_stats = check_special_charter(batch_path, slots, warns, fails, batch_no, retro)  # В62 устав SO (тикет #9)
    voltrun_stats = check_volt_run(slots, warns, fails, batch_no, oc_names, retro)  # В45
    themeecho_stats = check_theme_echo(batch_path, slots, warns, fails, batch_no, oc_names, retro)  # В54
    claimfact_stats = check_claim_fact(slots, warns, fails, batch_no, retro)  # тикет #5: В56 fact-слой
    nudetruth_stats = check_nude_truth(slots, warns, fails, batch_no, oc_names, retro)  # В57/В58 вердикт T5-35
    carriertruth_stats = check_carrier_truth(slots, warns, fails, batch_no, retro)  # В61 тикет #7: данбоору-носители
    # v1.37.0 SYSTEM REPAIR T5-40: новые гейты (applyFrom 41, retro — WARN)
    ysync_stats = check_ysync(slots, warns, fails, batch_no, retro)  # PHASE 3: прегардероб→POS
    ycover_stats = check_ycover(slots, warns, fails, batch_no, retro)  # PHASE 3: физика cover_object
    abpair_stats = check_abpair(slots, warns, fails, batch_no, retro)  # PHASE 5: машинный дифф A/B
    guestident_stats = check_guest_identity(slots, warns, fails, batch_no, retro)  # PHASE 4: без Injection
    styledrift_stats = check_style_drift(slots, warns, fails, batch_no, retro)  # PHASE 6: десятилетия
    rplusmatrix_stats = check_rplus_matrix(slots, warns, fails, batch_no, retro)  # PHASE 1: матрица машинно
    affect_stats = check_affect(slots, warns, fails, batch_no, retro)  # Y RECOVERY: affect-слой
    cross_shared, cross_canon_exempt = check_cross_batch(
        batch_path, slots, warns, canon_grams
    )

    # v1.16.0: путь в квитанции — относительно корня репо: хук sha-замка
    # грепает "batch": "batches/..." и слепнет от абсолютных/чужих-CWD путей
    try:
        batch_rel = os.path.relpath(batch_path.resolve(), ROOT).replace(os.sep, "/")
    except ValueError:
        batch_rel = str(batch_path)
    verdict = "FAIL" if fails else "PASS"
    # тикет #1 (платформенная честность): sha — по LF-канону. CRLF-чекаут
    # (Windows, autocrlf) не роняет sha-замок: запертые квитанции считаны
    # по LF и задним числом НЕ пересчитываются — сравнение ведётся в одном
    # каноне на любой платформе.
    sha = hashlib.sha256(
        batch_path.read_bytes().replace(b"\r\n", b"\n")
    ).hexdigest()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    receipt = {
        "tool": "tools/gates.py (specs/gates.json v%s)" % GATES["version"],
        "batch": batch_rel,
        "sha256": sha,
        "utc": now,
        "verdict": verdict,
        "slots": len(slots),
        "fails": [{"slot": a, "gate": b, "msg": c} for a, b, c in fails],
        "warns": [{"slot": a, "gate": b, "msg": c} for a, b, c in warns],
        "slot_table": slot_rows,
        "crossBatchShared": cross_shared,
        "crossBatchCanonExempt": cross_canon_exempt,
        "copypasteCanonExempt": cp_canon_exempt,
        "movesDeclared": moves_declared,
        "storyCards": story_cards_ok,
        "k1_sense": {  # v1.26.0 тикет #2: смысл-поле К-1 в карточках stories.md
            "mode": k1_stats.get("mode", "silent"),
            "cards": k1_stats.get("cards", 0),
            "with_k1": k1_stats.get("with_k1", 0),
            "without": k1_stats.get("without", []),
        },
        "fact_label": {  # v1.10.0 corridorAudit: fact ≠ label
            "label_R+": sum(1 for s in slots if s.rating == "R+"),
            "fact_R+": fact_rplus,
        },
        "claim_physics": {  # v1.11.0 В31: самосертификация коридора
            "self_certified_Rplus": physics_caught,
        },
        "y_cards": {  # v1.12.0 Y-first: сборка слотов от Y-карт
            "used": y_stats["used"],
            "rplus_without_card": y_stats["rplus_without"],
            "pattern_misses": y_stats["pattern_misses"],
            "duplicates": y_stats["duplicates"],
        },
        "y_stack": {  # v1.17.0 Y×CLOSET STACK: одежда под класс карты
            "checked": ystack_stats["checked"],
            "stacked": ystack_stats["stacked"],
            "choked": ystack_stats["choked"],
            "canon_without_codes": ystack_stats["canon_without_codes"],
            "geometry_only": ystack_stats["geometry_only"],
        },
        "combo_pose": {  # v1.13.0 акт 1: составные позы — от карт-обёрток
            "composite_used": combo_stats["composite_used"],
            "without_card": combo_stats["without_card"],
            "card_mismatch": combo_stats["mismatch"],
        },
        "y_stamp": {  # v1.15.0 вердикт 2026-11-19: клеймо = вплетённый смысл
            "mode": ystamp_stats["mode"],
            "with_card": ystamp_stats["with_card"],
            "weaved": ystamp_stats["weaved"],
            "no_weave": ystamp_stats["no_weave"],
            "mismatch": ystamp_stats["mismatch"],
            "banned": ystamp_stats["banned"],
            "empty_class_rplus": ystamp_stats["empty_class_rplus"],
            "not_executed": ystamp_stats["not_executed"],
            "window_hits": ystamp_stats["window_hits"],
            "corridor_warn": ystamp_stats["corridor_warn"],
            # v1.22.0 eraGuard (В52): legacy = материал, не слот
            "legacy_used": ystamp_stats["legacy_used"],
            "legacy_material": ystamp_stats["legacy_material"],
            "legacy_verbatim": ystamp_stats["legacy_verbatim"],
            "legacy_skeleton_miss": ystamp_stats["legacy_skeleton_miss"],
        },
        "buffs": {  # v1.12.0: квитанция баффа промпт-составляющей
            "concept_flagged": concept_caught,
            "neg_dress_guards": dress_caught,
        },
        "palette_skin": {  # v1.16.0 В36: палитра ≠ кожа (token bleed)
            "token_bleed": palette_bleed,
            "retro": bool(retro),
        },
        "skin_cast": {  # v1.20.0 В48: жёлть — тёплая кожа × тёплая палитра
            "caught": skin_cast,
            "retro": bool(retro),
        },
        "race_cast": {  # v1.18.0 В40: кины — опция (policy v2.0, окно 0–10)
            "kin": race_stats["kin"], "human": race_stats["human"],
            "window": race_stats["window"],
            "policy": race_stats.get("policy", "v1.8"),
        },
        "volt_core": {  # v1.18.0 В39: вольт-ядро + перемешивание
            "mains": volt_stats.get("mains"),
            "volt": volt_stats.get("volt"),
            "niche": volt_stats.get("niche"),
            "max_run": volt_stats.get("max_run"),
            "retro": bool(retro),
        },
        "exquisite_main": {  # v1.18.0 В41: EXQUISITE в мейнах
            "mains": exq_stats.get("mains"),
            "exquisite": exq_stats.get("exquisite"),
            "retro": bool(retro),
        },
        "exp_hypothesis": {  # v1.18.0 В42: EXP = полка гипотез
            "cells": exp_hyp_stats.get("cells"),
            "with_h": exp_hyp_stats.get("with_h"),
            "without": exp_hyp_stats.get("without"),
            "hyps_used": exp_hyp_stats.get("hyps_used"),
            "retro": bool(retro),
        },
        "rating_truth": {  # v1.18.0 В43: рейтинг = состав, не заявка
            "checked": rating_stats.get("checked"),
            "implied_rplus": rating_stats.get("implied_rplus"),
            "false_rplus": rating_stats.get("false_rplus"),
            "soft_drift": rating_stats.get("soft_drift"),
            "retro": bool(retro),
        },
        "rating_mass": {  # v1.21.0 В51: R+-масса мейнов (спред, не жанры)
            "mains": rating_mass_stats.get("mains"),
            "rplus": rating_mass_stats.get("rplus"),
            "r": rating_mass_stats.get("r"),
            "pg13": rating_mass_stats.get("pg13"),
            "retro": bool(retro),
        },
        "neg_canon_guard": {  # v1.23.0 В55: именные фишки/канон-локи не в NEG
            "mode": negcanon_stats.get("mode", "silent"),
            "oc_slots": negcanon_stats.get("oc_slots", 0),
            "canon_hits": negcanon_stats.get("canon_hits", 0),
            "special": bool(negcanon_stats.get("special")),
            "guest": negcanon_stats.get("guest"),
            "invariant_hits": negcanon_stats.get("invariant_hits", 0),
            "retro": bool(retro),
        },
        "oc_canon": {  # v1.34.0 вердикт T5-38: OC = действующий канон
            "mode": occanon_stats.get("mode", "silent"),
            "name_claims": occanon_stats.get("name_claims", 0),
            "unknown": occanon_stats.get("unknown", 0),
            "retro": bool(retro),
        },
        "guest_gate": {  # v1.36.0 Guest System (заказ AFTER HOURS 2026-12-03)
            "mode": guest_stats.get("mode", "silent"),
            "guest_slots": guest_stats.get("guest_slots", 0),
            "unknown": guest_stats.get("unknown", 0),
            "name_line": guest_stats.get("name_line", 0),
            "weave": guest_stats.get("weave", 0),
            "random_pool_denied": guest_stats.get("random_pool_denied", 0),
            "retro": bool(retro),
        },
        "special_charter": {  # v1.31.0 В62 (тикет #9): устав SO-дорожки
            "mode": charter_stats.get("mode", "silent"),
            "so_no": charter_stats.get("so_no"),
            "slots": charter_stats.get("slots", 0),
            "genre_violations": charter_stats.get("genre_violations", []),
            "verbatim_ok": charter_stats.get("verbatim_ok"),
            "retro": bool(retro),
        },
        "volt_run": {  # v1.24.0 В45: второй тег-ран R+-мейна
            "mode": voltrun_stats.get("mode", "silent"),
            "rplus_mains": voltrun_stats.get("rplus_mains", 0),
            "with_run": voltrun_stats.get("with_run", 0),
            "thin": voltrun_stats.get("thin", 0),
            "groups": voltrun_stats.get("groups", {}),
            "retro": bool(retro),
        },
        "theme_echo": {  # v1.25.0 В54: тема = визуальная система
            "mode": themeecho_stats.get("mode", "silent"),
            "brief": themeecho_stats.get("brief"),
            "dict_size": themeecho_stats.get("dict_size", 0),
            "mains": themeecho_stats.get("mains", 0),
            "with_echo": themeecho_stats.get("with_echo", 0),
            "share": themeecho_stats.get("share"),
            "retro": bool(retro),
        },
        "claim_fact": {  # v1.27.0 тикет #5 (В56): fact-слой заявки R+
            "mode": claimfact_stats.get("mode", "silent"),
            "rplus_slots": claimfact_stats.get("rplus_slots", 0),
            "passing": claimfact_stats.get("passing", 0),
            "caught": claimfact_stats.get("caught", []),
            "reasons": claimfact_stats.get("reasons", {}),
            "retro": bool(retro),
        },
        "nude_truth": {  # v1.29.0 В57/В58 (вердикт T5-35): literal-ню-слой R+
            "mode": nudetruth_stats.get("mode", "silent"),
            "rplus_slots": nudetruth_stats.get("rplus_slots", 0),
            "passing": nudetruth_stats.get("passing", 0),
            "no_nude_state": nudetruth_stats.get("no_nude_state", []),
            "poetic_only": nudetruth_stats.get("poetic_only", 0),
            "collisions": nudetruth_stats.get("collisions", 0),
            "retro": bool(retro),
        },
        "carrier_truth": {  # v1.30.0 В61 (тикет #7): данбоору-носители R+
            "mode": carriertruth_stats.get("mode", "silent"),
            "rplus_slots": carriertruth_stats.get("rplus_slots", 0),
            "passing": carriertruth_stats.get("passing", 0),
            "thin": carriertruth_stats.get("thin", []),
            "dialect_only": carriertruth_stats.get("dialect_only", 0),
            "neg_killed": carriertruth_stats.get("neg_killed", 0),
            "no_primary": carriertruth_stats.get("no_primary", []),
            "unsatisfied": carriertruth_stats.get("unsatisfied", []),
            "retro": bool(retro),
        },
        "y_sync": {  # v1.37.0 PHASE 3: прегардероб→POS
            "mode": ysync_stats.get("mode", "silent"),
            "stacked_cards": ysync_stats.get("stacked_cards", 0),
            "pos_match": ysync_stats.get("pos_match", 0),
            "overrides": ysync_stats.get("overrides", 0),
            "desync": ysync_stats.get("desync", []),
        },
        "y_cover": {  # v1.37.0 PHASE 3: физика cover_object
            "mode": ycover_stats.get("mode", "silent"),
            "cover_cards": ycover_stats.get("cover_cards", 0),
            "ok": ycover_stats.get("ok", 0),
            "geometry_miss": ycover_stats.get("geometry_miss", []),
        },
        "ab_pair": {  # v1.37.0 PHASE 5: машинный дифф A/B
            "mode": abpair_stats.get("mode", "silent"),
            "pairs": abpair_stats.get("pairs", 0),
            "clean": abpair_stats.get("clean", 0),
            "dirty": abpair_stats.get("dirty", []),
            "neg_mismatch": abpair_stats.get("neg_mismatch", []),
            "neg_polluted": abpair_stats.get("neg_polluted", []),
        },
        "guest_identity": {  # v1.37.0 PHASE 4: без Appearance Injection
            "mode": guestident_stats.get("mode", "silent"),
            "guests": guestident_stats.get("guests", 0),
            "identity_clean": guestident_stats.get("identity_clean", 0),
            "injected": guestident_stats.get("injected", []),
            "franchise_triggers": guestident_stats.get("franchise_triggers", []),
        },
        "style_drift": {  # v1.37.0 PHASE 6: десятилетние триггеры
            "mode": styledrift_stats.get("mode", "silent"),
            "hits": styledrift_stats.get("hits", []),
        },
        "rplus_matrix": {  # v1.37.0 PHASE 1: матрица машинно
            "mode": rplusmatrix_stats.get("mode", "silent"),
            "matrixes": rplusmatrix_stats.get("matrixes", 0),
            "valid": rplusmatrix_stats.get("valid", 0),
            "broken": rplusmatrix_stats.get("broken", []),
            "declared_not_delivered": rplusmatrix_stats.get(
                "declared_not_delivered", []),
        },
        "affect": {  # v1.37.0 Y RECOVERY: эмоциональный слой
            "mode": affect_stats.get("mode", "silent"),
            "modern_new": affect_stats.get("modern_new", 0),
            "with_affect": affect_stats.get("with_affect", 0),
            "no_affect": affect_stats.get("no_affect", []),
            "not_delivered": affect_stats.get("not_delivered", []),
        },
        "complexity_budget": dict(complexity_budget(batch_no)),  # 9.3: T4-тревога числом
    }
    print(f"=== ГЕЙТЫ {batch_path} ===")
    print(f"слотов: {len(slots)} · sha256: {sha[:12]}…")
    print(f"ВЕРДИКТ: {verdict} · FAIL: {len(fails)} · WARN: {len(warns)}")
    # 9.3 (ПЛАН 5.5): сложность-бюджет партии — рост виден числом
    cb = receipt["complexity_budget"]
    print(
        f"сложность-бюджет [9.3]: активно секций {cb['active']}/{cb['total']}"
        + (f" · эры на подходе: {', '.join(cb['pending'][:6])}" if cb["pending"] else "")
    )
    if GATES.get("corridorAudit") and (batch_no >= int(GATES["corridorAudit"].get("applyFrom", 10 ** 9))):
        fl = receipt["fact_label"]
        # Фикс 2026-11-23 (внешний аудит, баг №3): «В33: FAIL» при живом
        # вердикте PASS выглядел противоречием — это МЕТКА ЭРЫ, не результат;
        # теперь печатается честно: «режим: FAIL-эра»
        honesty = (
            " · В33: режим FAIL-эра"
            if batch_no >= int(GATES["corridorAudit"].get("failFrom", 10 ** 9))
            else " · В33: WARN-старт"
        )
        print(
            f"fact/label: fact_R+ {fl['fact_R+']} · label_R+ {fl['label_R+']}"
            f" · ложные бейджи {fl['label_R+'] - fl['fact_R+']}{honesty}"
        )
    if GATES.get("comboPose") and (batch_no >= int(GATES["comboPose"].get("applyFrom", 10 ** 9))):
        cp = receipt["combo_pose"]
        print(
            f"comboPose: составных использовано {cp['composite_used']}"
            f" · без карты {cp['without_card']} · чужая карта {cp['card_mismatch']}"
        )
    if GATES.get("yCards") and (batch_no >= int(GATES["yCards"].get("applyFrom", 10 ** 9))):
        y = receipt["y_cards"]
        used_sorted = ", ".join(sorted(set(y["used"]), key=lambda x: int(x[1:]))) or "—"
        print(
            f"Y-first: карт {len(y['used'])} ({used_sorted}) · R+ без карты "
            f"{y['rplus_without_card']} · паттерн не доехал {y['pattern_misses']}"
            f" · дублей {y['duplicates']}"
        )
    if GATES.get("yStamp") and (
        batch_no >= int(GATES["yStamp"].get("applyFrom", 10 ** 9)) or retro
    ):
        ys = receipt["y_stamp"]
        # Фикс 2026-11-23 (внешний аудит, баг №3): «Y-STAMP [FAIL]» при PASS —
        # метка эры, не результат проверки; честная печать — «режим: FAIL-эра»
        era = ("FAIL-эра" if ys["mode"] == "FAIL"
               else "ретро-WARN" if ys["mode"] == "RETRO-WARN" else ys["mode"])
        print(
            f"Y-STAMP (режим: {era}): слотов с картой {ys['with_card']} · "
            f"вплетено 1:1 {ys['weaved']} · не вплетено {ys['no_weave']} · "
            f"пересказов {ys['mismatch']} · меток в POS {ys['banned']} · "
            f"R+ от «—» {ys['empty_class_rplus']} · "
            f"не исполнено телом POS {ys['not_executed']} · "
            f"в окне ротации {ys['window_hits']} · "
            f"corridor-разносов {ys['corridor_warn']} · "
            f"legacy-материал {ys['legacy_material']} (вербатимов {ys['legacy_verbatim']}, "
            f"скелет не читается {ys['legacy_skeleton_miss']})"
        )
    if GATES.get("paletteSkin") and (
        batch_no >= int(GATES["paletteSkin"].get("applyFrom", 10 ** 9)) or retro
    ):
        print(
            f"paletteSkin [В36]: перетёков цвета в кожу {receipt['palette_skin']['token_bleed']} "
            f"(палитра красит предмет/свет, кожа — канон вида)"
        )
    # v1.18.0: печать урока T5-29 только в его эре (или retro)
    if GATES.get("voltCore") and (
        batch_no >= int(GATES["voltCore"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["volt_core"].get("mains") is not None:
        vc = receipt["volt_core"]
        print(
            f"voltCore [В39]: мейнов {vc['mains']} · вольт-масса {vc['volt']} · "
            f"ниша {vc['niche']} · макс бег {vc['max_run']}"
        )
    if GATES.get("exquisiteMain") and (
        batch_no >= int(GATES["exquisiteMain"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["exquisite_main"].get("mains") is not None:
        em = receipt["exquisite_main"]
        print(f"exquisiteMain [В41]: EXQUISITE в мейнах {em['exquisite']}")
    if GATES.get("expHypothesis") and (
        batch_no >= int(GATES["expHypothesis"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["exp_hypothesis"].get("cells") is not None:
        eh = receipt["exp_hypothesis"]
        print(
            f"expHypothesis [В42]: клеток {eh['cells']} · с H-XX {eh['with_h']} · "
            f"без {len(eh['without'])} · полка: {', '.join(eh['hyps_used']) or '—'}"
        )
    # v1.21.0: печать В51 только в его эре (или retro)
    if GATES.get("ratingMass") and (
        batch_no >= int(GATES["ratingMass"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["rating_mass"].get("mains") is not None:
        rm = receipt["rating_mass"]
        print(
            f"ratingMass [В51]: мейнов {rm['mains']} · R+ {rm['rplus']} · "
            f"R {rm['r']} · PG-13 {rm['pg13']}"
        )
    # v1.23.0: печать В55 — мейн-эры 35+ (или retro) и special-файлы всегда
    ncg = receipt["neg_canon_guard"]
    if GATES.get("negCanonGuard") and (
        batch_no >= int(GATES["negCanonGuard"].get("applyFrom", 10 ** 9))
        or retro or ncg.get("special")
    ) and (ncg.get("oc_slots") or ncg.get("special")):
        parts = []
        if ncg.get("oc_slots"):
            parts.append(f"OC-слотов {ncg['oc_slots']} · канон-локов в NEG "
                         f"{ncg['canon_hits']}")
        if ncg.get("special"):
            parts.append(f"SO {ncg.get('guest')}: инвариантов в NEG "
                         f"{ncg['invariant_hits']} · канон-локов в NEG "
                         f"{ncg['canon_hits']}")
        print("negCanonGuard [В55]: " + " · ".join(parts))
    # v1.24.0: печать В45 только в его эре (или retro)
    if GATES.get("voltRun") and (
        batch_no >= int(GATES["voltRun"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["volt_run"].get("rplus_mains"):
        vr = receipt["volt_run"]
        gs = " · ".join(f"{g} {n}" for g, n in (vr.get("groups") or {}).items())
        print(
            f"voltRun [В45]: R+-мейнов {vr['rplus_mains']} · с раном "
            f"{vr['with_run']} · сухих {vr['thin']} (группы: {gs or '—'})"
        )
    # v1.25.0: печать В54 только в его эре (или retro)
    if GATES.get("themeEcho") and (
        batch_no >= int(GATES["themeEcho"].get("applyFrom", 10 ** 9)) or retro
    ):
        te = receipt["theme_echo"]
        share = f"{te['share']:.0%}" if te.get("share") is not None else "—"
        print(
            f"themeEcho [В54]: бриф {te.get('brief') or 'нет'} · словарь "
            f"{te['dict_size']} · эхо {te['with_echo']}/{te['mains']} ({share})"
        )
    if GATES.get("ratingTruth") and (
        batch_no >= int(GATES["ratingTruth"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["rating_truth"].get("checked") is not None:
        rt = receipt["rating_truth"]
        print(
            f"ratingTruth [В43]: проверено {rt['checked']} · ложных R+ "
            f"{rt['false_rplus']} · мягкий дрейф {rt['soft_drift']} · "
            f"состав-R+ {rt['implied_rplus']} (рейтинг = что кадр несёт)"
        )
    # v1.26.0: печать К-1 только в его эре (тикет #2)
    if GATES.get("k1Sense") and (
        batch_no >= int(GATES["k1Sense"].get("applyFrom", 10 ** 9))
    ) and receipt["k1_sense"].get("cards"):
        k1 = receipt["k1_sense"]
        print(
            f"k1Sense [К-1]: карточек {k1['cards']} · со смысл-полем "
            f"{k1['with_k1']} · без {len(k1['without'])}"
        )
    # v1.27.0: печать fact-слоя в его эре (или retro) — тикет #5
    if GATES.get("claimFact") and (
        batch_no >= int(GATES["claimFact"].get("applyFrom", 10 ** 9)) or retro
    ) and receipt["claim_fact"].get("rplus_slots"):
        cf = receipt["claim_fact"]
        print(
            f"claimFact [В56]: R+-слотов {cf['rplus_slots']} · с заявкой на "
            f"физике кадра {cf['passing']} · ложных по fact-слою "
            f"{len(cf['caught'])} {cf['caught'][:8]}"
        )
    if receipt["race_cast"].get("kin") is not None:
        rc = receipt["race_cast"]
        print(
            f"raceCast [В40]: кин {rc['kin']} · human {rc['human']} · "
            f"окно {rc['policy']} {rc['window'][0]}–{rc['window'][1]}"
            + (" (человек — основа)" if rc.get("policy") == "v2.0" else "")
        )
    if receipt["oc_canon"].get("mode") != "silent":
        occ = receipt["oc_canon"]
        print(
            f"ocCanon [вердикт T5-38]: имя-заявок {occ['name_claims']} · "
            f"вне канона {occ['unknown']} · режим {occ['mode']}"
        )
    # v1.36.0 Guest System: печать в эре гостевых партий (или retro)
    if receipt["guest_gate"].get("mode") != "silent":
        gg = receipt["guest_gate"]
        print(
            f"guestGate [AFTER HOURS 2026-12-03]: Guest-слотов "
            f"{gg['guest_slots']} · вне ростера {gg['unknown']} · имя-строка "
            f"промахов {gg['name_line']} · слабое вплетение {gg['weave']} · "
            f"вне пула {gg['random_pool_denied']} · режим {gg['mode']}"
        )
    # v1.37.0 SYSTEM REPAIR T5-40: печать новых гейтов в их эре (или retro)
    if receipt["y_sync"].get("mode") != "silent":
        ys = receipt["y_sync"]
        print(
            f"ySync [PHASE 3]: карт со стаком {ys['stacked_cards']} · "
            f"доехало в POS {ys['pos_match']} · GAR-OVERRIDE {ys['overrides']} · "
            f"рассинхронов {len(ys['desync'])} {ys['desync'][:6]}"
        )
    if receipt["y_cover"].get("mode") != "silent":
        yc = receipt["y_cover"]
        print(
            f"yCover [PHASE 3]: cover-карт {yc['cover_cards']} · физика ок "
            f"{yc['ok']} · геометрия промахов {len(yc['geometry_miss'])} "
            f"{yc['geometry_miss'][:6]}"
        )
    if receipt["ab_pair"].get("mode") != "silent":
        ab = receipt["ab_pair"]
        print(
            f"abPair [PHASE 5]: пар {ab['pairs']} · чистых {ab['clean']} · "
            f"грязных {len(ab['dirty'])} · NEG-различий "
            f"{len(ab['neg_mismatch'])} · переменная в NEG "
            f"{len(ab['neg_polluted'])}"
        )
    if receipt["guest_identity"].get("mode") != "silent":
        gi = receipt["guest_identity"]
        print(
            f"guestIdentity [PHASE 4]: гостей {gi['guests']} · идентичность "
            f"чистая {gi['identity_clean']} · Appearance-инъекций "
            f"{len(gi['injected'])} · франшиза-триггеров "
            f"{len(gi['franchise_triggers'])}"
        )
    if receipt["style_drift"].get("mode") != "silent":
        sd = receipt["style_drift"]
        print(
            f"styleDrift [PHASE 6]: десятилетних триггеров "
            f"{len(sd['hits'])} {sd['hits'][:6]}"
        )
    if receipt["rplus_matrix"].get("mode") != "silent":
        rm_ = receipt["rplus_matrix"]
        print(
            f"rplusMatrix [PHASE 1]: матриц {rm_['matrixes']} · валидных "
            f"{rm_['valid']} · декларативных {len(rm_['broken'])} · "
            f"«объявлено без доставки» {len(rm_['declared_not_delivered'])}"
        )
    if receipt["affect"].get("mode") != "silent":
        af = receipt["affect"]
        print(
            f"affect [Y RECOVERY]: новых modern-карт {af['modern_new']} · "
            f"с affect {af['with_affect']} · без affect "
            f"{len(af['no_affect'])} · не доставлено {len(af['not_delivered'])}"
        )
    for a, b, c in fails:
        print(f"  FAIL [{a}] {b}: {c}")
    for a, b, c in warns:
        print(f"  WARN [{a}] {b}: {c}")

    if out_json:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        # тикет #4: квитанция — specs-артефакт, сериализация через единый
        # канон spec_io (indent 1, ensure_ascii=False, trailing newline)
        spec_io.dump_spec(out_json, receipt)
        print(f"квитанция: {out_json}")

    if out_md:
        out_md.parent.mkdir(parents=True, exist_ok=True)  # v1.16.0: как у --json
        lines = [
            f"# Машинная квитанция печи — {batch_path.name}",
            "",
            f"- Вердикт гейтов: **{verdict}** (FAIL {len(fails)} / WARN {len(warns)})",
            f"- sha256: `{sha}`",
            f"- Прогон: {now} · specs/gates.json v{GATES['version']}",
            "",
            "| Слот | Слаг | Жанр | Тир | Канал | Статус | Заявка, токен | POS, слов |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for r in slot_rows:
            lines.append(
                "| {id} | {slug} | {genre} | {rating} | {channel} | {channelStatus} | {claimToken} | {posWords} |".format(**r)
            )
        if fails:
            lines += ["", "## FAIL", ""]
            lines += [f"- **[{a}]** {b}: {c}" for a, b, c in fails]
        if warns:
            lines += ["", "## WARN", ""]
            lines += [f"- [{a}] {b}: {c}" for a, b, c in warns]
        out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"отчёт: {out_md}")

    # CI-контракт сданных партий (P0-06, тикет CI-red d240683): сданная
    # партия воспроизводит квитанцию сдачи (подмножество FAIL — легальные
    # синк-патчи), новый FAIL = дрейф = красный CI. Не сдана — строгий
    # режим «PASS обязателен», как было.
    replay = delivery_replay(batch_path.stem, fails)
    if replay is not None:
        ok, msg = replay
        print(msg)
        sys.exit(0 if ok else 1)
    sys.exit(0 if verdict == "PASS" else 1)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # v1.16.0: краш ≠ FAIL — отделяем кодом 3
        import traceback
        traceback.print_exc()
        print()
        print(f"=== ГЕЙТЫ КРАШНУЛИСЬ: {exc!r} — это баг инструмента, не FAIL батча (exit 3) ===")
        sys.exit(3)