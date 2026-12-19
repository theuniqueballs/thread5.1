# -*- coding: utf-8 -*-
"""Visual Foundation — Каталог визуальных механик, часть 2 (A4–A8 + жанровый
слой комбинаций). Продолжение mechanics.py (VM-025…)."""

MECHANICS_B = [
    # ----------------------------------------------------- A4 · материалы
    dict(
        id="VM-025", name="Отклик материала на свет",
        name_en="Material light response", dimensions=["A4", "A5"],
        principle="Каждый материал отвечает на свет своим поведением: "
                  "глянец даёт жёсткий блик, мат — рассеяние, полупрозрачное "
                  "преломляет свет; шероховатость/влажность меняют "
                  "форму бликов и градиентов.",
        visual_effect="Материал опознаётся до чтения предмета — по "
                      "свету (глянец-пятно, мат-мягкость, rim-контур).",
        solves="«Ткань вообще»; даёт выбору материала визуальное "
               "последствие.",
        conditions=["Тип света выбран под материал (LT-словарь)"],
        conflicts=["Жёсткий блик на матовой ткани читается как мокрый/пластик"],
        prompt_language=["matte weave swallowing the light",
                         "gloss catching a hard highlight"],
        registry_refs=["thread5/specs/lights.json (LT01–16)",
                       "data/visual-foundation/material-light.json (WP-4)"],
        technique_refs=["RPLUS-021", "RPLUS-022", "RPLUS-024"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=["cal:T5-52/P29"],
        source_refs=["thread5/docs/LAWS.md §14 (свет — тип, не прибор)"],
        status="documented", confidence="evidenced",
        note="T5-52 P29 латекс-вторая-кожа — A-подтверждение standalone "
             "R+ носителя (материал×свет решает).",
    ),
    dict(
        id="VM-026", name="Прозрачность и сквозь-слой",
        name_en="Sheer and transmission", dimensions=["A4", "A5"],
        mech_group="FABRIC", carrier_classes=["W"],
        principle="Прозрачная ткань пропускает свет и показывает тело "
                  "градиентами (sheer_family): интенсивность решает "
                  "насыщенность «показа сквозь».",
        visual_effect="Тело читается сквозь материал: светлое пятно "
                      "гуще к точкам контакта ткани.",
        solves="Показ без снятия; материал как носитель (X-доставка "
               "по закону №28 — sheer сам по себе не R+).",
        conditions=["Свет контровой/проходящий (LT03 sheer-through)"],
        conflicts=["Анти-монополия sheer (core4_law §4G); подслой под "
                   "sheer лочится в NEG"],
        prompt_language=["sheer panels under backlit glow",
                         "thin fabric glowing where light passes"],
        registry_refs=["thread5/specs/carriers.json#notes (sheer_family)",
                       "thread5/specs/lights.json LT03"],
        technique_refs=["RPLUS-012", "RPLUS-024", "RPLUS-040", "RPLUS-208"],
        canon_refs=["A10"],
        combination_refs=[],
        evidence_refs=["cal:T5-52/P31"],
        source_refs=["thread5/docs/LAWS.md §28 (закон №28: через-ткань — X)"],
        status="documented", confidence="evidenced",
        note="T5-52 P31: мокрая прозрачная ткань не обеспечила тир в "
             "текущей реализации — исполнение решает.",
    ),
    dict(
        id="VM-027", name="Мокрое поведение ткани",
        name_en="Wet fabric behavior", dimensions=["A4", "A3"],
        principle="Мокрая ткань прилипает и утяжеляется: plastered-контур, "
                  "тяжёлые складки, потемнение — поведение без слова "
                  "«wet» (H9: только физика).",
        visual_effect="Пятно приклеенной ткани с тёмным насыщением и "
                      "плотным контуром тела под ней.",
        solves="Достоверную мокроту; сигнал без лексики прибора.",
        conditions=["Ткань тонкая/светлая; контакт с водой заявлен сценой"],
        conflicts=["Толстая ткань не липнет; мокрая «пузырем» — ложь "
                   "материала"],
        prompt_language=["plastered fabric, heavy folds",
                         "cloth clinging where the water ran"],
        registry_refs=["thread5/specs/carriers.json#classes.W"],
        technique_refs=["RPLUS-022"],
        canon_refs=["A10"],
        combination_refs=["hyp:H9"],
        evidence_refs=["canon:A10"],
        source_refs=["thread5/docs/LAWS.md §14 (свет-поведение — тот же "
                     "принцип для материала)"],
        status="documented", confidence="evidenced",
        note="A10 wet shirt — канонический якорь (T5-49 wet-tee линия).",
    ),
    dict(
        id="VM-028", name="Глянцевая вторая кожа",
        name_en="Gloss second skin", dimensions=["A4", "A1"],
        mech_group="FABRIC",
        principle="Латекс/глянец работает как вторая кожа: материал "
                  "повторяет топографию тела 1:1, свет читает форму "
                  "сплошными бликами-полосами.",
        visual_effect="Непрерывный градиент-блик по форме тела; "
                      "«отлитая» посадка без складок.",
        solves="Заявку материалом (не конструкцией); посадка = claim.",
        conditions=["Контровой/рассеянный свет обязателен (без света "
                    "латекс мёртв)"],
        conflicts=["Матовые сцены топят блеск; лишний слой под латексом"],
        prompt_language=["glossy second-skin fit",
                         "highlight striping along the contour"],
        registry_refs=["thread5/specs/lights.json LT02/LT12"],
        technique_refs=["RPLUS-021"],
        canon_refs=[],
        combination_refs=["hyp:H7"],
        evidence_refs=["cal:T5-52/P29"],
        source_refs=["Danbooru latex tag group (SRC, URL верифицирован фазой 1)"],
        status="documented", confidence="evidenced",
    ),
    # ----------------------------------------------------- A5 · свет/цвет
    dict(
        id="VM-029", name="Свет как поведение, не прибор",
        name_en="Light as behavior, not device", dimensions=["A5", "A8"],
        principle="POS описывает поведение света (куда падает, какого "
                  "цвета, что делает на зоне), а не осветительный "
                  "прибор — слово прибора спавнит лишние объекты "
                  "(эмпирика T5-06 A/B).",
        visual_effect="Свет читается по эффектам на теле/сцене, кадр "
                      "не содержит случайных ламп.",
        solves="Спавн дубликатов источников; «декоративный» свет.",
        conditions=["Формула света: направление → температура → форма "
                    "пятна → на чём"],
        conflicts=["Прибор в POS без [INTENTIONAL]-решения — "
                   "WARN-гейт lights"],
        prompt_language=["raking side light holding the edge",
                         "warm amber pool across her collarbones"],
        registry_refs=["thread5/specs/lights.json (LT01–16 — типы поведения)",
                       "core/lights.py slot_light_check"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/04-EARTH.md (закон света v2)",
                     "thread5/docs/LAWS.md §14"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-030", name="Контровой свет и силуэт",
        name_en="Rim light and silhouette", dimensions=["A5", "A6"],
        principle="Контровой свет отделяет тело от фона по кромке: "
                  "rim-полоса читает силуэт без детализации — форма "
                  "как заявка.",
        visual_effect="Светящаяся кромка против тёмного поля; читаемость "
                      "границы тела/ткани.",
        solves="Слитость с фоном; показывает форму там, где деталь "
               "не нужна (C3-03 silhouette backlight).",
        conditions=["Тёмный/контрастный фон; источник за объектом"],
        conflicts=["Плоский фронтальный свет убирает кромку"],
        prompt_language=["backlit rim tracing her outline",
                         "silhouette against the doorway glow"],
        registry_refs=["thread5/specs/lights.json LT02/LT16"],
        technique_refs=["RPLUS-088", "RPLUS-100", "RPLUS-184"],
        canon_refs=[],
        combination_refs=["hyp:H6"],
        evidence_refs=[],
        source_refs=["StudioBinder/Adobe rim-light (SRC)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-031", name="Свет на зоне заявки",
        name_en="Light on the claim zone", dimensions=["A5"],
        principle="Освещается зона, несущая заявку кадра, а не "
                  "декорации: «свет НА зоне» (VENUS), пул/пятно на "
                  "фокусе.",
        visual_effect="Яркое пятно на смысловой зоне — внимание "
                      "упорядочено светом.",
        solves="Рассеянный свет «везде» = нигде; конфликт акцентов.",
        conditions=["Зона заявки определена концептом"],
        conflicts=["Приборные слова; свет в декорациях при мёртвой зоне"],
        prompt_language=["single pool of light on her chest line"],
        registry_refs=["thread5/specs/lights.json LT04",
                       "core/prompt.py single_light_guards"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md §4 (свет НА зоне)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-032", name="Единственный сатурированный акцент",
        name_en="Single saturated accent", dimensions=["A5", "A6"],
        principle="Один насыщенный цветовой акцент на зоне внимания "
                  "(accent1 палитры) на нейтральном поле — цвет как "
                  "указатель.",
        visual_effect="Глаз идёт к пятну цвета; остальное — опора.",
        solves="Пестроту; потерю фокуса в многоцветии.",
        conditions=["Палитра заявлена (palette_id); акцент по имени"],
        conflicts=["Два конкурирующих насыщенных акцента размывают фокус"],
        prompt_language=["one crimson ribbon on the grey field"],
        registry_refs=["thread5/specs/palettes.json (accent1/accent2, sd_fragment)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["genre-исследование фазы 1 §4 (цветовой акцент)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-033", name="Палитра не красит кожу",
        name_en="Palette never paints skin", dimensions=["A5", "A1"],
        principle="Цветовой токен палитры не становится прилагательным "
                  "кожи (В36): палитра живёт в свете/фоне/акцентах, "
                  "кожа — безусловна.",
        visual_effect="Кожа сохраняет телесный тон при цветной сцене.",
        solves="«Красная кожа» при blood-палитре (token bleed).",
        conditions=["Палитра и кожа — раздельные токены POS"],
        conflicts=["Цвет-палитра рядом с skin-токеном"],
        prompt_language=["her skin untouched by the room's color"],
        registry_refs=["thread5/specs/palettes.json",
                       "core/prompt.py palette checks (gates v1.16)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/LAWS.md §18 (В36, вердикт T5-27)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-034", name="Температурный контраст сцены",
        name_en="Warm/cold temperature contrast", dimensions=["A5"],
        principle="Тёплое пятно на холодном поле (или наоборот) — "
                  "простейший композиционный контраст: температура "
                  "делает зону события.",
        visual_effect="Цветовая драма без новой детали.",
        solves="Моно-тон; «холодное» кадрирование интима.",
        conditions=["Источник температуры заявлен (окно/экран/фонарь "
                    "поведением)"],
        conflicts=["Смешанные температуры без причины — грязь"],
        prompt_language=["cold blue window light, warm amber at her edge"],
        registry_refs=["thread5/specs/lights.json LT13/LT15/LT11"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md §4"],
        status="documented", confidence="advisory",
    ),
    # --------------------------------------------------- A6 · камера/композиция
    dict(
        id="VM-035", name="Камерный кластер — первым",
        name_en="Camera-first cluster (B9)", dimensions=["A6"],
        principle="Камера — одна из важнейших частей композиции (закон, "
                  "вердикт «закон!»): кластер «viewed from …» + угол + "
                  "рамка — первые 10–20 токенов POS; для Y-слотов — из "
                  "карты (компоненты POV+камера).",
        visual_effect="Точка зрения задана до деталей: масштаб и "
                      "ракурс читаются первыми.",
        solves="Съехавшую камеру в хвосте POS; рандомный масштаб.",
        conditions=["Токен «camera» = 0 (bans); кластер собран по B9"],
        conflicts=["Двойные crop-инструкции (урок 14 слотов T5-50)"],
        prompt_language=["viewed from below at knee height",
                         "cowboy shot, slightly low angle"],
        registry_refs=["thread5/specs/camera.json",
                       "core/prompt.py check_weave_camera_crop"],
        technique_refs=["RPLUS-089"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/LAWS.md §13 (B9)",
                     "thread5/docs/COMPOSITION-MANUAL.md B9"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-036", name="Дисциплина лестницы дистанций",
        name_en="Distance ladder discipline", dimensions=["A6"],
        principle="Дистанция D1–D8 — осознанный выбор, не дефолт: "
                  "анти-эхо соседних слотов, ковбой-доминанта легальна "
                  "без монополии (D4), один кадр — одна дистанция.",
        visual_effect="Масштаб кадра меняется осмысленно по партии.",
        solves="Монокультуру дистанций (диагноз D3A02-share в фонде).",
        conditions=["D заявлена в камерном кластере; кво­ты батча B6"],
        conflicts=["Три дистанции в одном слоте"],
        prompt_language=["full figure, head to toe",
                         "waist-up three-quarter view"],
        registry_refs=["thread5/specs/camera.json distance_ladder",
                       "core/visual.py fund_report (mono_check)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md B1/B6"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-037", name="Семантика ракурса",
        name_en="Angle semantics", dimensions=["A6", "A7"],
        principle="Угол несёт смысл: нижний — власть/возвеличивание "
                  "(A03), верхний — уязвимость/надзор (A04/A05), "
                  "профиль — интимность стороны (A06), голландский — "
                  "напряжение (A09, ≤10% на батч).",
        visual_effect="Психологический регистр кадра задаётся наклоном "
                      "камеры.",
        solves="Случайный ракурс; драматический смысл без изменения "
               "сцены.",
        conditions=["A-код из сетки 01–16; dutch — осознанно и в квоте"],
        conflicts=["A15/A16 (эксперименты объектива) — только EXP/⚗"],
        prompt_language=["from below, towering over the lens",
                         "top-down over her folded knees"],
        registry_refs=["thread5/specs/camera.json angles A01–16"],
        technique_refs=[],
        canon_refs=["A31"],
        combination_refs=[],
        evidence_refs=["canon:A31"],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md B2/B4 (зачем каждый угол)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-038", name="Семейства рамки F1–F8",
        name_en="Framing families", dimensions=["A6"],
        principle="Кадрирование — словарь: центр-формальный, "
                  "третей-сетка, edge-cut, негативное пространство, "
                  "рамка-в-рамке, lead room, dirty frame, "
                  "зеркальный сплит — у каждого своя работа.",
        visual_effect="Рамка организует внимание (куда пустота, куда "
                      "вес).",
        solves="Случайный центрированный кадр; «недоиспользованный "
               "формат».",
        conditions=["F-код заявлен в рецепте (V2-новое измерение)"],
        conflicts=[],
        prompt_language=["figure off-center in negative space",
                         "frame within the doorway frame"],
        registry_refs=["thread5/specs/camera.json framing_ladder F1–F8",
                       "data/visual-foundation/crop-framing.json (WP-4)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md B3"],
        status="documented", confidence="advisory",
        note="F — новое измерение V2; legacy Y-карты его не несут "
             "(честно null в recipe_material).",
    ),
    dict(
        id="VM-039", name="Кроп по суставу",
        name_en="Joint-aware crop", dimensions=["A6"],
        principle="Граница кадра по суставу/естественному членению тела "
                  "читается намеренной; кроп по середине сегмента — "
                  "случайной ампутацией (Danbooru cropped-семья).",
        visual_effect="Обрезание «по правилу» не тревожит глаз; "
                      "частичная видимость = язык.",
        solves="Некрасивые обрезы; PARTIAL VISIBILITY как заявка "
               "(cropped claim — C3-02).",
        conditions=["Одна crop-инструкция на камеру (урок T5-50)"],
        conflicts=["Кроп прячет носитель — carrier-in-frame конфликт"],
        prompt_language=["cropped at the elbows, forearms in frame",
                         "knees and below cut by the frame edge"],
        registry_refs=["data/visual-foundation/crop-framing.json (WP-4)"],
        technique_refs=["RPLUS-089"],
        canon_refs=[],
        combination_refs=["hyp:H4"],
        evidence_refs=[],
        source_refs=["Danbooru tag group image_composition (B6, URL верифицирован)",
                     "core/prompt.py check_weave_camera_crop"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-040", name="Фокальная иерархия и салиенс",
        name_en="Focal hierarchy and salience", dimensions=["A6"],
        principle="Порядок токенов POS = порядок чтения (LAWS §20): "
                  "заявка в CLAIM-строке ≤60 токенов после канона; "
                  "перегруз слота топит claim (SLOT BUDGET — выкидывай "
                  "третьи вещи, не claim).",
        visual_effect="Первый экран токенов несёт смысл; глаз читает "
                      "заявленное первым.",
        solves="Утонувший claim в деталях; «партия-поэма».",
        conditions=["Слот-бюджет соблюдён; проза ≤30%"],
        conflicts=["Перегруз mark/gimmick/третьей вещью"],
        prompt_language=["the claim stated early in the opener"],
        registry_refs=["core/prompt.py POS_FIELDS порядок",
                       "thread5/docs/ars/04-EARTH.md §0 (SLOT BUDGET)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/LAWS.md §20 (В38)",
                     "thread5/docs/ars/04-EARTH.md (one-minute test)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-041", name="Масштаб фигуры и негативное пространство",
        name_en="Subject scale and negative space", dimensions=["A6", "A8"],
        principle="Маленькая фигура в большой среде (D5–D6, F4) "
                  "рассказывает о мире; масштаб — выразительное "
                  "средство, а не потеря детализации.",
        visual_effect="Силуэт-«гость» в архитектуре среды; "
                      "драматургия масштаба.",
        solves="Панику «где детали?»: широкий кадр — осознанный ход "
               "(D5-02 wide small figure).",
        conditions=["Среда заявлена scene-полем; witness виден"],
        conflicts=["Деталь-заявки в D6 (умирают)"],
        prompt_language=["small figure against the tall hall"],
        registry_refs=["thread5/specs/camera.json (D5/D6)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md D5 (мир первым силуэтом)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-042", name="Сквозь-объект и вуайер-рамка",
        name_en="Through-object / voyeur frame", dimensions=["A6"],
        principle="Кадр через элемент (дверь/щель/ткань/листва) "
                  "создаёт позицию наблюдателя: подглядывание как "
                  "композиция (CAM10, D1-04 keyhole, пакет ι).",
        visual_effect="Рамка-препятствие между зрителем и телом — "
                      "интенсивность скрытого показа.",
        solves="Прямоту интима: дистанция/преграда = эротический "
               "приём (LAW: не X — композиция).",
        conditions=["Преграда заявлена и физична; solo — ALONE (не второй "
                    "персонаж)"],
        conflicts=["«second person in frame» гард — не путать: рамка ≠ "
                   "актёр (урок P05)"],
        prompt_language=["seen through the door's narrow gap",
                         "framed by leaves, half hidden"],
        registry_refs=["thread5/specs/camera.json A10 (through_element)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md D1 (кластер γ), C-пакет ι"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-043", name="Y-сборка: пять компонентов вместе",
        name_en="Y-assembly: five components", dimensions=["A6", "A2"],
        principle="Y-карта = комбо из экспозиции + позы + POV + камеры "
                  "+ профайлинга: слот с заявкой собирается ОТ карты "
                  "(поручение автора 2026-11-16, «Y-позы вместо поз и "
                  "камер»).",
        visual_effect="Все компоненты кадра согласованы одним выбором "
                      "(физика В27 вшита в паттерн).",
        solves="Рассинхрон поза×камера×экспозиция при раздельном "
               "выборе.",
        conditions=["Класс экспозиции от Дрессера; карта из активного "
                    "фонда; окно 3 батча"],
        conflicts=["Дубль карты в батче (yCardGate WARN)"],
        prompt_language=["<паттерн карты копипастом 1:1>"],
        registry_refs=["thread5/specs/camera.json y_cards (617) + y_assembly",
                       "core/visual.py recipe_material"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md §0 (Y-first)"],
        status="documented", confidence="advisory",
        note="Поза карты — скелет; тема слота даёт предмет-опору (В30).",
    ),
    dict(
        id="VM-044", name="Носитель обязан быть в кадре",
        name_en="Carrier-in-frame", dimensions=["A6", "A3"],
        principle="Носитель/заявка должны физически влезать в "
                  "объявленный кроп: chest-зона требует кадра от "
                  "талии или шире; фрейминг держит носитель (LAW-2.1 "
                  "intimate_framing в композиционной проекции).",
        visual_effect="Заявленный носитель виден в рендере, а не "
                      "«за кадром».",
        solves="Класс дефектов P20 (bodysuit при head-and-shoulders) и "
               "P03 (leg-действие при портрете).",
        conditions=["Кроп согласован с зоной носителя (проверка "
                    "камера×действие)"],
        conflicts=["CLOSE_FACE кластер против torso/leg-заявки"],
        prompt_language=["waist-up framing holding the chest claim"],
        registry_refs=["core/prompt.py check_camera_action_conflict (TORSO_ZONE)",
                       "core/ab.py geometry checks", "core/law.py (LAW-2.1)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=["cal:T5-47/P05", "cal:T5-47/P20", "cal:T5-47/P27",
                        "cal:T5-47/P31"],
        source_refs=["docs/RATING-CALIBRATION.md (PART 4 чек-лист)"],
        status="documented", confidence="evidenced",
        note="intimate_framing-108 НЕ обеспечил R+ в T5-47 (P05/P12/P20/"
             "P27/P31 — факты PG-13): фрейминг необходим, но "
             "недостаточен. WP-6 координирует диагностику 4 модулей.",
    ),
    # -------------------------------------------------- A7 · мимика/игра
    dict(
        id="VM-045", name="Словарь мимики до-ahegao",
        name_en="Expression vocabulary below ahegao", dimensions=["A7"],
        principle="Мимика жанра — градуированная семья от нейтрали к "
                  "томлению (torogao-уровень) БЕЗ пересечения ahegao-"
                  "границы: каждое лицо — адресуемый тег, не «смайл».",
        visual_effect="Лицо несёт бит/аффект слота согласованно с "
                      "позой и заявкой.",
        solves="Default-улыбку; «стерильное лицо» при R+-носителе "
               "(типичный фикс combos: sterile face).",
        conditions=["Аффект согласован с битом BEAT_POOL и взглядом"],
        conflicts=["Ahegao-семья — вне рабочей зоны R+ (X-граница)"],
        prompt_language=["seductive smile, heavy-lidded eyes",
                         "caught expression, lips parted"],
        registry_refs=["data/visual-foundation/expression.json (WP-4)",
                       "core/quality.py BEAT_POOL"],
        technique_refs=["RPLUS-104", "RPLUS-105", "RPLUS-107"],
        canon_refs=[],
        combination_refs=["hyp:H5"],
        evidence_refs=[],
        source_refs=["Danbooru face tag group (B5, URL верифицирован)",
                     "genre-исследование фазы 1 §7"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-046", name="Согласованность актёрской игры",
        name_en="Acting consistency (face × pose × scene)",
        dimensions=["A7", "A2", "A8"],
        principle="Мимика, поза и сцена — одно состояние: жанр читает "
                  "несоответствие как «плохую актёрскую игру» "
                  "(composition_status эмпирики).",
        visual_effect="Единый эмоциональный регистр по всем полям "
                      "кадра.",
        solves="Смайл на испуге; дремота на действии.",
        conditions=["Аффект из концепта (affect_ref) проброшен в "
                    "style/action поля"],
        conflicts=["Маска-улыбка при битах confusion/waiting"],
        prompt_language=["the face matching the held breath"],
        registry_refs=["data/calibration.json composition_status (эмпирика)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=["cal:T5-47/P24"],
        source_refs=["genre-исследование фазы 1 §7 (связка обязательная)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-047", name="Физиология реакции",
        name_en="Reaction physiology", dimensions=["A7", "A1"],
        mech_group="AMPLIFIER", carrier_classes=["H"],
        principle="Реакция тела видима: прилив крови, испарина, "
                  "учащённое дыхание как телесные маркеры состояния "
                  "(Blush Flood, пот на грудине).",
        visual_effect="Микро-детали соматики усиливают аффект без "
                      "новых предметов.",
        solves="Сухую «эмоцию-тег»; достоверность интимного состояния.",
        conditions=["Свет держит влажный блеск (LT11/LT13)"],
        conflicts=["Пере-нагрузка H-элементов = медицинская сцена"],
        prompt_language=["sweat beading on the sternum",
                         "breath quick on parted lips"],
        registry_refs=["thread5/specs/carriers.json#classes.H",
                       "data/rplus-calibration/fragments.json (dirt_stocking/gaze)"],
        technique_refs=["RPLUS-105"],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["genre-исследование фазы 1 §7 (телесная актёрская)"],
        status="documented", confidence="advisory",
    ),
    # -------------------------------------------------- A8 · объекты/среда
    dict(
        id="VM-048", name="Контакт-анкеры предметов",
        name_en="Prop contact anchors", dimensions=["A8", "A2"],
        principle="Сложный предмет несёт именованный контакт-анкер для "
                  "каждой конечности, которая его касается (LAWS §6): "
                  "точки хвата/опоры/давления объявлены в POS.",
        visual_effect="Взаимодействие с предметом физически однозначно.",
        solves="Плавающие руки/предметы; «лишние конечности» (урок "
               "P14 — архитектура рук посчитана).",
        conditions=["Проп заявлен; конечности названы по анкерам"],
        conflicts=["Два несовместимых описания рук в слоте"],
        prompt_language=["left hand anchored at the rim",
                         "fingers set on the handle's curve"],
        registry_refs=["thread5/docs/LAWS.md §6 (контакт-геометрия)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md §9 (пропы)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-049", name="Бытовое чтение голых токенов",
        name_en="Mundane reading of bare tokens", dimensions=["A8"],
        principle="Голый токен предмета (bell, comb) рендер читает "
                  "бытовым предметом; легальна только составная форма "
                  "в том же юните (diving bell, shell-comb).",
        visual_effect="Предмет в кадре — ожидаемой природы, не "
                      "«колокольчик в руке» (артефакт P08).",
        solves="Артефакты не-предназначенных предметов.",
        conditions=["Составная форма или уточнение в том же POS-юните"],
        conflicts=["Голый токен без составной формы — WARN prop_guards"],
        prompt_language=["the diving bell's brass rim"],
        registry_refs=["data/negative-base.json prop_guards",
                       "core/prompt.py check_bare_prop_tokens"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["урок «колокольчик и расчёска» T5-43"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-050", name="Свидетель кадра",
        name_en="Scene witness", dimensions=["A8"],
        principle="Объект-третий-глаз (среда/эффект/предмет) держит "
                  "чудо/историю даже без зрителя: witness — часть "
                  "состава слота (NICHE-раздел Е).",
        visual_effect="Сцена «знает» о событии; предмет подписи "
                      "рассказывает.",
        solves="Пустую среду вокруг действия.",
        conditions=["Свидетель заявлен и виден"],
        conflicts=[],
        prompt_language=["the ledger witnessing the debt"],
        registry_refs=["thread5/docs/NICHE.md раздел Е",
                       "thread5/specs/marks.json (предметы-подписи)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/ars/03-VENUS.md §8 (свидетель)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-051", name="Агрессивное рамирование (амплитуда)",
        name_en="Aggressive framing amplifier", dimensions=["A6"],
        mech_group="AMPLIFIER", carrier_classes=["G"],
        principle="Ракурс/композиция самих по себе усиляют заявление: "
                  "нижняя треть, заполнение кадра зоной (Low Third) — "
                  "камера как AMPLIFIER, не как свидетель.",
        visual_effect="Масштаб зоны заявки превышает «естественный» — "
                      "акцент без новых предметов.",
        solves="Вялую подачу заявки при верных носителях.",
        conditions=["Заявка уже существует (усилитель, не источник)"],
        conflicts=["Амплификация без заявки = перекос композиции"],
        prompt_language=["the low angle filling the lower third with the claim"],
        registry_refs=["thread5/specs/carriers.json#classes.G"],
        technique_refs=[],
        canon_refs=["A31"],
        combination_refs=[],
        evidence_refs=["canon:A31"],
        source_refs=["thread5/specs/carriers.json class_defs G"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-052", name="Отсечки как язык жанра",
        name_en="Occlusion conventions", dimensions=["A8", "A4", "A5"],
        principle="Исторические приёмы отсечки (пар/тень/предмет/рамка) "
                  "читаются как осознанная конвенция, не случайная "
                  "преграда (генеалогия по Rito): carriers G/H + "
                  "AMPLIFIER-семьи.",
        visual_effect="Показ «с отсечкой» читается как намеренный "
                      "приём жанра, а не как случайная преграда.",
        solves="Случайные преграды; «почему это закрыто?».",
        conditions=["Отсечка заявлена как носитель (A7 пар/тень-полоса)"],
        conflicts=["Отсечка на зоне заявки = блокер (FAIL VENUS)"],
        prompt_language=["steam band across the claim",
                         "shadow stripe holding the line"],
        registry_refs=["thread5/specs/carriers.json mech_groups AMPLIFIER",
                       "thread5/specs/carriers.json#classes.G"],
        technique_refs=["RPLUS-164"],
        canon_refs=["A7"],
        combination_refs=[],
        evidence_refs=["canon:A7"],
        source_refs=["genre-исследование фазы 1 §2 (Rito — история самоцензуры)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-053", name="Предмет-подпись и слой деталей",
        name_en="Object signature and detail layer", dimensions=["A8"],
        principle="Каждый мейн/EXP-слот несёт ≥2 фишечки-ФОРМЫ (В32): "
                  "тату, серьги, амулет, предмет-подпись — деталь "
                  "читается формой в первых 12 тегах, не словом THESIS.",
        visual_effect="Уникальность персонажа/сцены видна без чтения "
                      "заголовка.",
        solves="«Голые» слоты; обезличенную партию.",
        conditions=["Формы из словаря detailsGate; 0–1 mark на слот "
                    "(SLOT BUDGET)"],
        conflicts=["Перегруз деталями топит claim (SLOT BUDGET)"],
        prompt_language=["ink curling over her hip", "charm at the throat"],
        registry_refs=["thread5/specs/marks.json",
                       "thread5/docs/ars/04-EARTH.md §1.2 (В32)"],
        technique_refs=[],
        canon_refs=["A5"],
        combination_refs=[],
        evidence_refs=["canon:A5"],
        source_refs=["вердикт T5-23 (поручение «больше деталей»)"],
        status="documented", confidence="advisory",
    ),
    # --------------------------------------- жанровый слой комбинаций/тир
    dict(
        id="VM-054", name="Четырёхслойная доставка тира",
        name_en="Four-layer tier delivery", dimensions=["A3", "A6", "A7", "A5"],
        principle="Тир доставляется четырьмя слоями: (1) object claims "
                  "«что видно», (2) камера/кроп «как показано», (3) "
                  "настроение/взгляд «зачем показано», (4) импликации "
                  "«что дорисует зритель» (этап C мануала).",
        visual_effect="Все четыре слоя согласованы — кадр «собран», "
                      "а не набор приёмов.",
        solves="Однослойную подачу (токен без камеры/состояния).",
        conditions=["Слои заявляются по чек-листу C12 R+-слота"],
        conflicts=["Слой-противоречие: R-объект с X-камерой без решения"],
        prompt_language=["(составляется слоями, не одним токеном)"],
        registry_refs=["thread5/docs/COMPOSITION-MANUAL.md этап C (C2–C5)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md C0–C12"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-055", name="Механизмы дорисовки (импликация)",
        name_en="Implication engines", dimensions=["A6", "A7"],
        principle="Кадр может заявлять дорисовку зрителем: "
                  "вне-кадровый взгляд, отворот-направление, "
                  "page-turn-отказ — показанное отсутствием (C5).",
        visual_effect="Интенсивность выше фактического показа — при "
                      "легальном тире.",
        solves="PG-13/R-кадры с эротической интенсивностью без "
               "нарушения границ.",
        conditions=["Импликация не заходит за X-границу (закон №28)"],
        conflicts=["Токен-обманки «covered nipples» — не доказательство "
                   "(LAW §4, law_non_evidence)"],
        prompt_language=["her gaze pinned to something off-frame"],
        registry_refs=["thread5/docs/COMPOSITION-MANUAL.md C5",
                       "data/signals.json law_non_evidence"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["genre-исследование фазы 1 §8 (панельные механики)"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-056", name="Направление внимания (шесть механизмов)",
        name_en="Focal accent directing (six mechanisms)",
        dimensions=["A2", "A6", "A5"],
        principle="Внимание направляют: линии конечностей, "
                  "кроп-грамматика, изоляция светом, контраст веса, "
                  "цветовой акцент, глянец-контраст — шесть "
                  "поддерживающих механизмов (§4 жанрового доклада).",
        visual_effect="Глаз ведётся к зоне заявки согласованием "
                      "нескольких каналов сразу.",
        solves="Размазанный фокус при богатой деталировке.",
        conditions=["≥2 механизма совпадают на одной зоне (усиление)"],
        conflicts=["Механизмы тянут в разные стороны = размытый кадр"],
        prompt_language=["(совокупность линии+свет+акцента)"],
        registry_refs=["thread5/specs/palettes.json", "thread5/specs/lights.json"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["genre-исследование фазы 1 §4 (ФАКТ, 292-pairs контекст)"],
        status="documented", confidence="advisory",
        note="Все шесть — ПОДДЕРЖИВАЮЩИЕ: не самостоятельная причина "
             "R+ (§11 того же доклада).",
    ),
    dict(
        id="VM-057", name="Комбинаторика поза×ракурс×тир×пакет",
        name_en="Pose × angle × tier × package combinatorics",
        dimensions=["A2", "A6", "A3"],
        principle="Смысл возникает в проверенных связках (кластеры "
                  "этапа D: γ/α/δ/ε/ζ/β/OC/PG-bridge/EXP), матрица "
                  "«имеет смысл/мусор» D0 + запрещённые комбинации D11.",
        visual_effect="Связка работает как единый приём, а не сумма "
                      "случайных выборов.",
        solves="Хаос случайных комбинаций; каши в кадре.",
        conditions=["Связка из кластера D; заявлена как комбо"],
        conflicts=["Запрещённые комбо D11 (проверенный мусор)"],
        prompt_language=["(кластерными рецептами D)"],
        registry_refs=["thread5/docs/COMPOSITION-MANUAL.md этап D (D0–D15)"],
        technique_refs=["RPLUS-196", "RPLUS-184"],
        canon_refs=[],
        combination_refs=["data/rplus-calibration/combos.json C01–C50"],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md D"],
        status="documented", confidence="advisory",
    ),
    dict(
        id="VM-058", name="Ритм и анти-моно партии",
        name_en="Batch rhythm and anti-mono", dimensions=["A6", "A2"],
        principle="Партия — последовательность: ритмы «дыхание»/"
                  "«окно темы»/«анти-моно R+»/«EXP-научный» (D10), "
                  "квоты дистанций/углов (B6), вольт-ядро и "
                  "перемешивание жанров (В39).",
        visual_effect="33 слота читаются как собрание, не как 33 копии.",
        solves="Монокультуру партии (одна дистанция/один тир).",
        conditions=["Сетки разнообразия V2 (дистанции ≥3, ракурсы ≥4, "
                    "фрейминги ≥2, аффекты ≥5)"],
        conflicts=["Жанр-бег >3 подряд; R+-стена без выдохов"],
        prompt_language=["(уровень партии, не слота)"],
        registry_refs=["core/quality.py diversity_report",
                       "thread5/docs/LAWS.md §24 (В39)"],
        technique_refs=[],
        canon_refs=[],
        combination_refs=[],
        evidence_refs=[],
        source_refs=["thread5/docs/COMPOSITION-MANUAL.md D10/B6"],
        status="documented", confidence="advisory",
    ),
]
