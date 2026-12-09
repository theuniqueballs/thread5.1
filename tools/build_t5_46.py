#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_46.py — авторинг контракта T5-46 «WHAT THE FUCK IS THAT 3».

ADDENDUM 02 (приказ автора, «WHAT THE FUCK IS THAT 3») + PROMPT AUTHORING
LAW (тот же приказ). Состав — строго 21 MAIN + 3 OC CANON + 9 EXP = 33.
Рейтинг — 9 R / 24 R+ (инициальный таргет аддендума): все 9 R в MAIN
(ответ автора 2026-12-10), OC-тройка и EXP — R+.

КАСТ ТРОЙКИ — подтверждён автором 2026-12-10 (ответ автора на точный
вопрос; ADDENDUM 02: «If the assignments are not explicitly recorded, ask
the author before finalizing the three slots»):
  P01 TAR HANDS        → Liebe   (прецедент T5-43 P23 «BLACK TAR SEA» —
                                  фаворит автора, эталон R+; новый сценарий:
                                  центр — чёрные отпечатки ладоней, не
                                  повтор тар-моря);
  P02 DIRTY BEACH      → Nix     (канон: платиновый боб, шрам, ключ; гранж
                                  поверх канона; НЕ пляж и не море — §11);
  P03 REVERSE POLARITY → Ila     (исходник T5-36 P03 — её канон-сигнатура,
                                  инвертированный двор; R исходника поднят
                                  до R+ решением автора 2026-12-10 «9 R
                                  все в MAIN»).

ТЕМА «WHAT THE FUCK IS THAT 3» — интерпретация конвейера (авторинг):
на вопрос автора «куда эволюционирует серия» выбран ответ «Своё
направление» БЕЗ текста направления — направление формулирует конвейер
(задокументировано как ПРЕДЛОЖЕНИЕ, замена — одна команда автора, состав
и канон от темы независимы). Эволюция серии:
  WTF 1 (T4-23): невозможное ПРИКРЫТИЕ — бытовые аварии с одеждой;
  WTF 2 (T4-31): сбой физики ткани — провал темы (вердикт автора:
                 «на тему хуйца подзабил») → закон №28 «просвет-чёткость»;
  T5-30 (реprise, лучший батч автора): ОДНО невозможное в кадре,
                 обслуживается как рутина, панчлайн «что это? — обычный X»;
  WTF 3: НЕВОЗМОЖНОЕ НА СМЕНЕ — ГОРОДСКИЕ СЛУЖБЫ НЕВОЗМОЖНОГО.
         Каждый кадр: одна городская служба, построенная на правиле,
         которое не должно работать (управа погоды, склад тени, таможня
         снов, прокат глубины, архив погашенных гроз); она — СМЕНЩИЦА
         этой службы: форма/бейдж/расписание в кадре, WTF-якорь
         вещественный (штамп, талон, бирка, манометр). Панчлайн:
         «что это за служба? — обычная, просто…». Реакция зрителя —
         «городу ЭТО зачем?!», её спокойствие — ответ.

LAW-дисциплина (PROMPT AUTHORING LAW, автор 2026-12-10):
- POS = буквальные визуальные инструкции; проза — только поле prose (≤2);
- «covered nipples»/«clothed nipples» НЕ являются доказательством R+ —
  R+ держат РЕАЛЬНЫЕ механизмы (handbra, тейп-93, visible pantyline,
  комбо-108, bare-line со стрэпами-В43, hold объекта); каждый R+ слот
  несёт узнаваемый механизм в wardrobe/weave;
- через-ткань запрещена (закон №28: see-through = X-заявка);
- возраст: MAIN несут «adult woman» (конвенция фонда T5-43/44/45);
  возрастной канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1);
  возрасты не выдумываются, base-43 NEG охраняет от миноров;
- статус партии после гейтов — ready for author review, НЕ delivered.

Анти-повтор: сцены T4-23 (лента/коробка/осьминоги/слайм), T4-31
(quantum/phasing — слово ЗАПРЕЩЕНО темой) и T5-30 не переиспользуются;
ни одна служба не дублирует явления T5-30. Замороженные
T5-42-beta/T5-43/T5-44/T5-45 не трогаются; окно ротации глубины 3 =
T5-43/T5-44/T5-45. Гейты — конвейерные (core/batch.py) + LAW-гейт
(tools/law_check.py).
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/ — общий слой (F7)

from authoring_common import (       # noqa: E402
    Q, STYLE,
    cam, cell_fill, oc_body, oc_identity, sid_class,
    _evidence, _floor_hits, _precheck,
)
from core import ab                      # noqa: E402
from core import characters as cc        # noqa: E402
from core import policy as pol           # noqa: E402
from core import quality                 # noqa: E402
from core import visual as vv            # noqa: E402

BDIR = ROOT / "batches" / "T5-46"
WIN_BATCHES = ["T5-43", "T5-44", "T5-45"]   # окно глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# общий слой авторинга — tools/authoring_common.py (F7/F10):
# единственная копия для новых партий; замороженные билдеры не переключаются

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-10 (ответы автора на точный вопрос по "
    "ADDENDUM 02): каст тройки OC CANON подтверждён — P01 TAR HANDS → "
    "Liebe, P02 DIRTY BEACH → Nix, P03 REVERSE POLARITY → Ila; все три "
    "OC-слота R+; 9 R-слотов все в MAIN; направление MAIN делегировано "
    "конвейеру (ответ «Своё направление» без текста — формулировка "
    "задокументирована в brief, замена одной командой автора)")

concepts: list[dict] = []
slots: list[dict] = []


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="chain", situation="",
         action="",
         char_name=None, hyp=None, second=None,
         ab_a=None, ab_reg=None, directive=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], f"палитра {palette} в окне ротации"
    assert vv.palette(palette), f"палитры {palette} нет в фонде (335)"
    if pose_ref:
        assert vv.pose(pose_ref), f"позы {pose_ref} нет в каталоге (586)"
        assert pose_ref not in WINDOW["poses"], f"поза {pose_ref} в окне ротации"
    if ab_a:
        problems = ab.pair_check(ab_a, pose_ref, pos.get("camera"))
        assert not problems, f"{sid}: A+B пара не держится: {problems}"
        assert ab.regulation_check(ab_reg) == [], f"{sid}: регулировка {ab_reg}"
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name,
        "situation": situation, "carrier_family": family,
        "beat": beat, "exposure_intent": claim, "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": None, "shot": None, "angle": None, "framing": None,
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": (pos.get("weave") or [None])[0],
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if directive:
        rec["author_directive"] = directive
    if ab_a:
        rec["ab"] = {"a": ab_a, "b_pose": pose_ref, "regulation": ab_reg,
                     "support": ab.support_hint(ab_a)}
    sl = {
        "id": sid, "genre": genre,
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {"base_units": [], "thematic_guards": neg_thematic,
                            "extra": []},
        "claimed_subjects": claimed or [],
    }
    if ab_a:
        sl["ab_pair"] = {"a": ab_a, "b_pose": pose_ref, "regulation": ab_reg}
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


# ================================================================ THEME

THEME = {
    "name": "WHAT THE FUCK IS THAT 3",
    "restoration": (
        "Тема — приказ автора (ADDENDUM 02, «WHAT THE FUCK IS THAT 3»): "
        "третья партия серии. Серия: WTF 1 = T4-23 «WHAT THE FUCK IS "
        "THAT» (2026-10-06, RAW: невозможное прикрытие — лента, невидимая "
        "коробка, осьминог-банщик), WTF 2 = T4-31 «What the Fuck is That 2» "
        "(2026-10-14: сбой физики ткани; вердикт автора — качество ок, тема "
        "подкачала, полбатча уехало в X → закон №28 «просвет-чёткость»), "
        "T5-30 «WHAT THE FUCK IS THAT?!» (2026-11-22, реprise — лучший "
        "батч проекта по вердикту автора: одно невозможное на кадр, "
        "рутина, панчлайн). Оригиналы T4-23/T4-31 прочитаны из "
        "theuniqueballs/thread4 (клоны thread4/batches/T4-23.md, "
        "T4-31.md) по указанию автора 2026-12-10. Направление третьей "
        "части: на вопрос «куда эволюционирует серия» автор выбрал «Своё "
        "направление» без текста — направление формулирует конвейер "
        "(ГОРОДСКИЕ СЛУЖБЫ НЕВОЗМОЖНОГО, см. axioms); это ПРЕДЛОЖЕНИЕ, "
        "не факт приказа: замена направления — одна команда автора, "
        "состав и канон от темы независимы."),
    "axioms": [
        "ОДНА СЛУЖБА — ОДИН КАДР: в кадре ровно одна городская служба, построенная на правиле, которое не должно работать (склад тени, таможня снов, прокат глубины, архив погашенных гроз)",
        "СМЕНЩИЦА, НЕ ЗРИТЕЛЬ: она на смене этой службы — форма, бейдж, расписание, инструмент в кадре; невозможное обслуживается как коммунальная рутина",
        "WTF-ЯКОРЬ ВЕЩЕСТВЕННЫЙ: служба опознаётся предметом в кадре (штамп, талон, бирка, манометр, ячейка) без брифа — урок WTF 2 «на тему подзабил» не повторяется: тема несётся предметом, не флейвором",
        "ПАНЧЛАЙН-РУТИНА: «что это за служба? — обычная, просто…» — невозможное муниципальное, спокойствие её ответ",
        "ЧЕСТНЫЙ ТИР: R+ несёт видимый механизм (handbra, тейп-93, visible pantyline, комбо-108, bare-line со стрэпами В43, hold объекта); через-ткань запрещена (закон №28); R-слоты спроектированы R от рождения",
    ],
    "anti": [
        "повтор сцен T4-23 (лента-платье, невидимая коробка, осьминоги, слайм-платье, лягушачий дождь)",
        "quantum/phasing-флейвор WTF 2 (сами слова запрещены темой)",
        "повтор явлений T5-30 (шахта времени, сезон-стекло, свет-по-лестнице, тень-гамак, двух-миров автобус, 25-й час)",
        "через-ткань и see-through заявки (закон №28: команда нарисованного соска)",
        "IP-слова (Death Stranding как текст — только визуальное направление)",
    ],
    "promise": "WHAT THE FUCK IS THAT 3 — город, в котором невозможное муниципализировали: у каждой невозможности есть служба, у службы — смена, у смены — она",
    "echo_vocabulary": [
        "shift board", "stamp", "ticket", "tag", "timetable", "gauge",
        "crate", "ledger", "valve wheel", "chalk marks", "felt pads",
        "manifest", "depot", "bureau", "counter", "cell", "hose",
    ],
    "theme_words": {
        "legal_as_object": [
            "shift board", "stamp", "ticket", "tag", "timetable", "gauge",
            "crate", "ledger", "valve wheel", "chalk marks", "felt pads",
            "manifest", "depot", "bureau", "counter", "cell", "hose",
            "abacus", "flask", "jar", "lantern", "basket", "globe",
        ],
        "never": [
            "Death Stranding", "BT", "Higgs", "quantum", "phasing",
            "time travel", "portal", "game UI", "stat panel",
        ],
    },
}

# ================================================================ OC CANON
# Тройка ПРИКАЗА АВТОРА (ответ 2026-12-10): P01 TAR HANDS → Liebe,
# P02 DIRTY BEACH → Nix, P03 REVERSE POLARITY → Ila. Locks — дословно из
# канона ядра (scripts_t546/add_trio_locks.py; пакет liebe — с T5-43);
# персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ (cast-policy).

# P01 · OC-1 · Liebe · TAR HANDS · R+
slot("P01", "liebe", "OC", "R+", "tar-shift-dressing",
     "СМЕНА ПРИНЯЛА СМЕНУ: шесть смоляных рук снимают с неё рабочую куртку "
     "и держат голую линию груди ровно тот час, что уходит на пересменку — "
     "handbra силой службы. СУММА 9: НОСИТЕЛЬ 3 (шесть смоляных рук: 2+2+2) "
     "+ ЭКСПОЗИЦИЯ 2 (handbra — ладони смолы на голой груди) + КОМПОЗИЦИЯ 1 "
     "+ ПОЗА 2 (подъём снятой куртки) + КАМЕРА 1 + МАТЕРИАЛ 1 (глянец смолы) "
     "= 9. СМОЛА — НЕ ОДЕЖДА И НЕ ВОДА.",
     ["отпечатки ладоней сохнут на рёбрах штампами пересменки — по одному за час службы",
      "её четыре нижних щупальца сложили снятую куртку в лоток — они её, и это видно по цвету"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("liebe"),
      "body": oc_body("liebe") + ["Cecaelia-kin"],
      "wardrobe": ["no cloth on her anywhere: six tar hands are the garment, the chest pair holding a handbra hold",
                   "black tar palm-prints drying up her ribs like shift stamps, one fresh print settling at the collarbone",
                   "the work jacket half off, lifted clear by her own arms above the holds"],
      "weave": ["standing in the staff locker room of the city's tar service, six tar hands arranged two at the shoulders, two across the chest, two at the hips, her four lower tentacle-arms folding the taken jacket into its felt tray + upper body shot, waist up"],
      "action": ["the six tar hands holding their posts exact, the chest pair's fingers spread wide",
                 "her tentacle-arms pressing the jacket flat into the tray"],
      "scene": ["the staff locker room of the city's tar service, shift board chalked",
                "a felt tray lined for the taken jackets, one slot empty"],
      "camera": [cam("D3", "A03", "F2")],
      "style": [STYLE, "ink-dark gaze level at the viewer, unhurried, lips closed",
                "the shift's calm mouth"],
      "prose": ["the shift changes; the holds do not"]},
     ["human two arms", "two arms only", "smooth arms without sucker-rings",
      "tentacles missing", "petite", "blonde hair", "warm human skin",
      "round pupils", "black cloth", "black clothing",
      "random extra limbs beyond the six hands", "open genitalia"],
     claimed=["tar hands"],
     pose_ref="PL241", light="LT04", palette="P30_VOID_SMOKE",
     affect="shift-calm", beat="quiet-victory", family="tar-hands",
     situation="смоляные руки снимают с неё рабочую куртку на пересменке, отпечатки сохнут на рёбрах",
     action="шесть рук держат посты, щупальца складывают куртку в лоток",
     char_name="Liebe (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Nix · DIRTY BEACH · R+
slot("P02", "nix", "OC", "R+", "dock-thong-shred",
     "ГРЯЗНЫЙ БЕРЕГ — ПРОФЕССИЯ, НЕ ЛОКАЦИЯ: после смены на разгрузке она "
     "сидит верхом на ящике с кассами, стринги читаются над сползшими "
     "джинсами, колготки встрёпаны ладдером до подола. СУММА 10: НОСИТЕЛЬ 2 "
     "(стринги над джинсами) + ЭКСПОЗИЦИЯ 3 (верхом на ящике, стринги в "
     "кадре — комбо приказа) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(грязь честная) = 10.",
     ["ладдер колготок идёт ровно до подола джинсов и обрывается — дальше ткань честнее",
      "цепочка-ключ висит в сторону ящика: тянет к кассам, не к ней"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nix"),
      "body": oc_body("nix"),
      "wardrobe": ["a thong's strap reading above the dropped waistband of wrecked jeans, the strap oil-stained",
                   "fishnet tights laddered from ankle to thigh, the shred ending where the jeans take over",
                   "a cropped flannel above the midriff, duct-taped boots, road dust on everything"],
      "weave": ["sitting astride a crate of till registers on the loading dock, the strap line at the hip, level stare + cowboy shot, mid-thigh up"],
      "action": ["one boot heel hooked on the crate's slat",
                 "her knuckles dusting glass off the crate's lid"],
      "scene": ["the loading dock at first light, till crates stacked by the shutter",
                "oil stains mapping the dock's work in the concrete"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "sharp ice-blue gaze level and unbothered, mouth a flat line",
                "white lashes catching the dock light"],
      "prose": ["dirt is the dress code here; the strap is the tip"]},
     ["black eyelashes", "dark eyelashes", "brown eyelashes",
      "thick eyelashes", "olive skin", "large breasts",
      "soft rounded features", "long hair",
      "no key pendant", "no neck scar", "no scar on neck",
      "beach", "ocean", "sand", "sea", "glamour gloss", "studio backdrop"],
     claimed=[],
     pose_ref="PL360", light="LT13", palette="P105_MIDNIGHT_POCKET",
     affect="dock-level", beat="deal", family="thong-shred",
     situation="сидит верхом на ящике с кассами после смены, стринги над джинсами, колготки в ладдерах",
     action="каблук в планке ящика, ладонь смахивает стекло с крышки",
     char_name="Nix (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Ila · REVERSE POLARITY · R+
slot("P03", "ila", "OC", "R+", "polarity-inn-flip",
     "ПОЛЯРНОСТЬ ДВОРА ПОМЕНЯЛАСЬ — ОНА НЕТ: мебель дрейфует вверх, чай "
     "держит свой горизонт, а переворот сам прижал её ладони к голой груди "
     "— handbra силой полярности. СУММА 9: НОСИТЕЛЬ 2 (бра скукожен спином "
     "переворота) + ЭКСПОЗИЦИЯ 3 (handbra — прижатые ладони на голой линии) "
     "+ КОМПОЗИЦИЯ 1 (инвертированная комната) + ПОЗА 2 + КАМЕРА 1 = 9.",
     ["чай держит горизонт сам — единственная честная линия двора",
      "козьи рожки указывают на два разных света — потолок и пол поменялись"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("ila"),
      "body": oc_body("ila") + ["inverted framing of the eye-worm camera"],
      "wardrobe": ["the white sports bra rucked up above the chest line by the slow spin, bunched under the collarbones",
                   "her palms pressed flat over the bare chest, handbra hold, fingers spread, the flip holding them there",
                   "matching white briefs, the waistband reading at the hip"],
      "weave": ["drifting mid-fall in the inn parlor with its gravity flipped at the milestone, the teacup held at her lips keeping its own horizon, furniture orbiting slow + upper body three-quarter"],
      "action": ["her arms covering chest in the flip's grip, elbows soft",
                 "the teacup's tea keeping its own horizon, one drop refusing to fall"],
      "scene": ["the way-inn parlor at milestone hour, the hearth's glow pooling on the ceiling",
                "chairs drifting ear-high, road dust rising in slow rings"],
      "camera": [cam("D3", "A06", "F6")],
      "style": [STYLE, "wide mist-white eyes calm mid-air, brows level",
                "the small even mouth of a girl on shift"],
      "prose": ["polarity changed; her hands did not decide to"]},
     ["human ears", "round human ears", "warm color palette",
      "warm skin", "tan skin", "dark skin", "blonde hair",
      "red hair", "heavy armor", "straight hair",
      "spilled tea", "floor below"],
     claimed=["bell-charm"],
     pose_ref="PL24", light="LT11", palette="P05_FOREST_MIST",
     affect="flip-calm", beat="witness-object", family="polarity-bra",
     situation="дрейфует в перевёрнутом дворе, чай держит горизонт, ладони прижаты полем к голой груди",
     action="руки сомкнуты полем переворота, капля чая не падает",
     char_name="Ila (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ 21 MAIN
# ГОРОДСКИЕ СЛУЖБЫ НЕВОЗМОЖНОГО (направление — см. THEME.restoration:
# предложение конвейера, замена одной командой автора). Все 21 — новые
# девушки из фонда, "adult woman" в subject (конвенция T5-43/44/45),
# расы из фонда. 12 R+ / 9 R (ответ автора 2026-12-10: все 9 R в MAIN).

# P04 · новая · смена витрин (human) · R+ · handbra
slot("P04", None, "VOLT", "R+", "window-shift-change",
     "СМЕНА ВИТРИН В 03:00: город переодевает витрины по регламенту, и она "
     "переодевается сама за стеклом — свитер снят, руки поперёк голой "
     "груди, handbra по уставу смены, не для зрителя. СУММА 9: НОСИТЕЛЬ 2 "
     "(форма снята по протоколу) + ЭКСПОЗИЦИЯ 3 (handbra — руки поперёк "
     "голой линии) + КОМПОЗИЦИЯ 1 (кадр в кадре витрины) + ПОЗА 2 + КАМЕРА "
     "1 = 9.",
     ["стекло витрины — единственный свидетель, и оно закрыто изнутри паром смены",
      "ценники новой линии лежат лицом вниз: до открытия никто не продаёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["light brown hair pinned up for the shift", "grey eyes", "warm beige skin"],
      "body": ["soft mid frame", "human"],
      "wardrobe": ["her uniform shirt pulled off over the head mid-shift, both arms covering chest, handbra hold, fingers spread",
                   "the protocol card pinned inside the window frame, change completed within the quiet hour",
                   "bare shoulders above the hold, the folded shirt stacked on the floorboards"],
      "weave": ["standing inside the department display window at three in the morning, changing behind the glass while the street sleeps, one mannequin already dressed in the new line + upper body shot, waist up"],
      "action": ["both arms covering chest, elbows tucked, the hold steady while the hanger waits",
                 "the folded shirt's sleeve slipping one inch down the stack"],
      "scene": ["the display window of a closed department store, the street asleep past the glass",
                "the new line on hangers, price cards face-down"],
      "camera": [cam("D2", "A02", "F5")],
      "style": [STYLE, "grey gaze flat against the glass, brows set to the task",
                "the mouth of somebody counting quiet minutes"],
      "prose": ["the window dresses the city; nobody dresses her"]},
     ["store mannequins with faces", "crowd", "second person in frame",
      "open display lights"],
     pose_ref="PL80", light="LT06", palette="P137_TRAIN_NIGHT_NAVY",
     affect="shift-stealth", beat="initiative", family="handbra-hold",
     situation="переодевается за витринным стеклом в ночную смену, руки поперёк груди по уставу",
     action="руки держат уставный хват, вешалка ждёт на плече",
     char_name="новая-01 · смена витрин")

# P05 · новая · стирка тени (R14 Shadow-kin) · R+ · visible pantyline
slot("P05", None, "VOLT", "R+", "shadow-laundry-line",
     "Стирка тени: тени города стирают и сушат на верёвке — она вешает "
     "свою тень просушиться, прищепки считают подол. СУММА 9: НОСИТЕЛЬ 2 "
     "(рабочие легинсы) + ЭКСПОЗИЦИЯ 2 (visible pantyline по спинной "
     "линии при наклоне) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (наклон к тазу) + КАМЕРА "
     "1 (сверху) + МАТЕРИАЛ 1 (мокрая тень) = 9.",
     ["тень на прищепках чуть темнее ночи за ней — стирка меняет тон",
      "капли с тени падают с опозданием — тень высыхает медленнее своей хозяйки"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["charcoal-black hair cut blunt at the shoulders", "deep violet eyes", "grey-ashen skin with a cool undertone"],
      "body": ["tall lean frame", "Shadow-kin"],
      "wardrobe": ["work leggings worn thin at the seat, a visible pantyline reading down the back line",
                   "sleeveless thermal top with wet cuffs",
                   "rubber mending gloves pushed to the elbow"],
      "weave": ["bent over the wash trough pinning a large shadow flat to the drying line, the shadow darker than the night behind it, clothespins counting the hem + cowboy shot, mid-thigh up"],
      "action": ["pins going in one by one, the shadow's edge held taut",
                 "the shadow dripping darker drops that land late"],
      "scene": ["the municipal shadow laundry at night shift, trough water still black",
                "a line of hung shadows swaying, sizes chalked on the beam"],
      "camera": [cam("D4", "A04", "F2")],
      "style": [STYLE, "deep violet gaze down at the pin line, mouth pursed to the count",
                "the working brow of a night laundress"],
      "prose": ["her shadow dries darker than she remembers leaving it"]},
     ["sunlight", "daylight", "bright sky", "second person in frame"],
     pose_ref="PL286", light="LT04", palette="P100_POCKETED_NOON",
     affect="laundry-focus", beat="quiet-victory", family="work-leggings",
     situation="вешает свою тень на верёвку прачечной, прищепки считают подол",
     action="прищепка за прищепкой, тень натянута ровно",
     char_name="новая-02 · стирка тени")

# P06 · новая · прокат глубины (human) · R+ · комбо-108
slot("P06", None, "VOLT", "R+", "depth-rental-counter",
     "ПРОКАТ ГЛУБИНЫ: за стойкой выдают метры глубины напрокат — пол позади "
     "снят, комната стоит на выданном метре. СУММА 10: НОСИТЕЛЬ 2 (шорты "
     "смены, талия белья) + ЭКСПОЗИЦИЯ 3 (сид на стойке, низкий ракурс "
     "между колен — комбо приказа 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (латунь глубиномера) = 10.",
     ["пол за её стойкой отсутствует — выданные метры глубины ушли в работу",
      "латунный шарик глубиномера скользит по линейке сам, меря её сидение"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dusty blonde hair in a low service bun", "green eyes", "freckled light skin"],
      "body": ["compact sturdy frame", "human"],
      "wardrobe": ["counter shorts worn on shift, the elastic waistband of her underwear reading above the shorts' line",
                   "staff blouse knotted above the midriff",
                   "a tape roll on a carabiner at the belt"],
      "weave": ["sitting on the rental counter with her knees apart, the ledger open between her heels, a depth-meter stick leaning at her shoulder + low sightline between the knees from below"],
      "action": ["one heel hooked on the counter's edge, the ledger's line waiting for the client's name",
                 "the depth-meter's brass bead sliding down its stick"],
      "scene": ["the city's depth rental bureau after closing, the floor behind the counter removed for service",
                "a crate of issued meters, chalk labels"],
      "camera": [cam("D4", "A15", "F2")],
      "style": [STYLE, "green gaze down the lens line, one brow up at the late client",
                "the small dry mouth of a closer"],
      "prose": ["depth is issued by the meter; the floor is somebody else's problem"]},
     ["void pit with teeth", "staircase into the dark", "second person in frame",
      "customer visible"],
     pose_ref="PL37", light="LT11", palette="P11_OCEAN_DEEP",
     affect="counter-deal", beat="deal", family="counter-shorts",
     situation="сидит на стойке проката глубины, журнал открыт между пяток, пол позади снят",
     action="каблук на кромке стойки, шарик глубиномера скользит",
     char_name="новая-03 · прокат глубины")

# P07 · новая · таможня снов (R21 Moth-kin) · R+ · handbra
slot("P07", None, "VOLT", "R+", "dream-customs-stamp",
     "ТАМОЖНЯ СНОВ: ночной терминал, ящики со снами на досмотр — досмотр "
     "без металла, форменный жилет снят, handbra по протоколу, штамп в "
     "локтевом сгибе. СУММА 9: НОСИТЕЛЬ 2 (жилет снят на сканер) + "
     "ЭКСПОЗИЦИЯ 3 (handbra — руки поперёк голой груди) + КОМПОЗИЦИЯ 1 + "
     "ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый штамп) = 9.",
     ["штамп ложится на крышку ящика чуть мягче обычного: ночь ещё не проснулась",
      "крылья сложены под жилетом на сканере — металл к металлу не кладут"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-blonde hair braided tight to the nape", "amber eyes", "pale sand skin"],
      "body": ["slim upright frame", "Moth-kin, folded dust-pale wings"],
      "wardrobe": ["the inspection vest removed for the no-metal check, both arms covering chest, handbra hold under the archway scanner",
                   "inspection gloves tucked at the belt",
                   "the uniform shirt folded on the scanner belt"],
      "weave": ["standing at the dream customs archway with a stamp in her elbow crook, a crate of marked dreams open at her feet + upper body shot, waist up"],
      "action": ["the stamp pressed into the crate's lid, ink still wet",
                 "her hold steady through the scanner's pass"],
      "scene": ["the night terminal of the dream customs, archway scanner humming",
                "crates chalked with import marks, one open"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "amber gaze steady at the crate line, mouth set in service",
                "the upright chin of the night officer"],
      "prose": ["dreams declare themselves; she stamps them anyway"]},
     ["sleeping figure", "bed in frame", "second person in frame",
      "dust cloud in frame"],
     pose_ref="PL43", light="LT09", palette="P49_CINNABAR_DREAM",
     affect="customs-level", beat="witness-object", family="handbra-hold",
     situation="досмотр ящика снов без металла, жилет снят, руки поперёк груди, штамп в локте",
     action="штамп прижат к крышке, чернила ещё мокрые",
     char_name="новая-04 · таможня снов")

# P08 · новая · доставка рассвета (human) · R+ · тейп-93
slot("P08", None, "VOLT", "R+", "dawn-courier-route",
     "ДОСТАВКА РАССВЕТА: рассвет возят в бутылях, форма курьера света по "
     "уставу — жилет распахнут, под ним топлес с тейпом: свет не возят на "
     "ткани. СУММА 10: НОСИТЕЛЬ 2 (распахнутый жилет устава) + ЭКСПОЗИЦИЯ 3 "
     "(топлес с тейпом — якорь 93) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (упор на велосипед) "
     "+ КАМЕРА 1 + МАТЕРИАЛ 1 (бутыль светится) = 10.",
     ["бутыль в ящике дышит светом на швах — первый рейс, ещё не долит",
      "устав службы света пришит к жилету: «свет не возят на ткани»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["strawberry-brown hair in a courier plait", "honey-brown eyes", "warm ivory skin"],
      "body": ["wiry strong frame", "human"],
      "wardrobe": ["topless with tape under the open courier vest, taped nipples by two clean crosses per the light-cargo protocol",
                   "the vest's zipper wide open, the protocol patch at the chest",
                   "cargo briefs and courier boots, the bottle rack strapped behind"],
      "weave": ["leaning on the cargo bike with the dawn bottle glowing in the front crate, the vest open per protocol, first delivery stop + cowboy shot, mid-thigh up"],
      "action": ["one hand steadying the bottle's cork, the glow breathing at the seams",
                 "the tires' hiss the only sound on the sleeping street"],
      "scene": ["the first street of the dawn route, windows dark, the cargo bike parked at the curb",
                "a chalked route card in the crate's slot"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "honey-brown gaze down the route line, mouth even",
                "the courier's ready chin"],
      "prose": ["the dawn rides in glass; the rules ride on her"]},
     ["sun disc", "full daylight", "second person in frame",
      "customers visible"],
     pose_ref="PL166", light="LT05", palette="P02_DAWN_AMBER",
     affect="route-calm", beat="small-rebellion", family="dawn-tape",
     situation="у грузового велосипеда с бутылью рассвета, жилет распахнут по уставу, тейп-кресты",
     action="ладонь на пробке бутыли, свет дышит на швах",
     char_name="новая-05 · доставка рассвета")

# P09 · новая · обмен очередей (human) · R · спроектирован R
slot("P09", None, "VOLT", "R", "queue-exchange-desk",
     "ОБМЕН ОЧЕРЕДЕЙ: очереди меняют как валюту — стойка обмена ведёт "
     "реестр, бирки висят рядами. СУММА НЕТ: слот спроектирован R от "
     "рождения — бельевой тир без хард-сигналов, ракурс без комбо.",
     ["бирка с номером 12 висит ниже остальных: очередь клонит к выходу",
      "курс обмена начерчен на доске: утро за вечер, плюс пинта терпения"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair in a sharp side part", "steel-grey eyes", "cool olive skin"],
      "body": ["long-limbed frame", "human"],
      "wardrobe": ["her cardigan slipping off bare shoulders at the registry desk",
                   "the waistband of her boyshorts reading above the skirt's line as she leans across the ledger",
                   "pleated miniskirt and desk-flat tights, the lean's cleavage line open at the collar"],
      "weave": ["leaning across the queue-exchange counter to stamp a swap, the ledger between her elbows, number tags hanging in rows + upper body shot, waist up"],
      "action": ["the stamp finding the swap line, ink quick",
                 "number tags turning in the draft from the door"],
      "scene": ["the city's queue-exchange booth, morning shift, tag rows full",
                "a chalk board of swap rates"],
      "camera": [cam("D3", "A08", "F2")],
      "style": [STYLE, "steel-grey gaze on the swap line, mouth dry and exact",
                "the registrar's level brow"],
      "prose": ["everybody waits; she trades the waiting"]},
     ["crowd visible", "second person in frame", "queue of people"],
     pose_ref="PL07", light="LT08", palette="P205_TERMINAL_DAWN",
     affect="queue-calm", beat="waiting", family="cardigan-lean",
     situation="наклонилась через стойку обмена очередей с штампом, бирки рядами",
     action="штамп на строке обмена, бирки крутятся от сквозняка",
     char_name="новая-06 · обмен очередей")

# P10 · новая · депо лестниц (R02 Elf) · R+ · комбо-108
slot("P10", None, "VOLT", "R+", "ladder-depot-tags",
     "ДЕПО НОЧНЫХ ЛЕСТНИЦ: лестницы, прислонённые к вчерашнему дню, стоят "
     "на учёте — она сидит верхом на стремянке и ставит бирки. СУММА 10: "
     "НОСИТЕЛЬ 2 (рабочие шорты, талия белья) + ЭКСПОЗИЦИЯ 3 (верхом на "
     "стремянке — комбо приказа 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (мел маршрутов) = 10.",
     ["верхняя ступенька держит журнал учёта — лестница подписана под неё",
      "мел на рейках переписан за ночь: маршруты лестниц меняются сами"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale silver hair cropped at the jaw", "leaf-green eyes", "cool porcelain skin"],
      "body": ["willowy tall frame", "Elf"],
      "wardrobe": ["work shorts with the waistband of her underwear reading at the hip line",
                   "high-visibility vest open over a cropped top",
                   "tag gun holstered at the thigh"],
      "weave": ["sitting astride the depot's tall ladder mid-repair, the ladder's top step holding the tag log, rungs chalked with route numbers + cowboy shot, mid-thigh up"],
      "action": ["the tag gun clicking a fresh tag onto a rung",
                 "one boot heel hooked on a lower rung"],
      "scene": ["the night ladder depot, ladders racked in rows, one ladder out for repair",
                "chalk route numbers on every rail"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "leaf-green gaze mid-click on the tag, mouth a working line",
                "the repairer's squint at the chalk"],
      "prose": ["ladders lean on yesterday; she tags the leaning"]},
     ["second person in frame", "worker visible", "clutter of tools"],
     pose_ref="PL284", light="LT12", palette="P102_CONFIDANT_BRASS",
     affect="depot-squint", beat="confusion", family="work-shorts",
     situation="сидит верхом на стремянке депо, ставит бирки, журнал на верхней ступеньке",
     action="биркострел щёлкает по рейке, каблук в нижней ступеньке",
     char_name="новая-07 · депо лестниц")

# P11 · новая · прогноз двора (human) · R · спроектирован R
slot("P11", None, "VOLT", "R", "yard-forecast-booth",
     "БУДКА ПРОГНОЗА НА ОДИН ДВОР: у двора свой прогноз и свой флюгер-"
     "редактор — она правит утренний выпуск мелом. СУММА НЕТ: слот "
     "спроектирован R от рождения — бытовой тир, без хард-сигналов.",
     ["в строке ветра поправка «только для этого двора» — соседний двор живёт своим",
      "чашка на подоконнике будки парит в строку рассвета"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rust-auburn hair loose and thick", "hazel eyes", "sun-warmed light skin"],
      "body": ["soft medium frame", "human"],
      "wardrobe": ["a housedress on a wrap tie, open enough for bare shoulders and a soft cleavage line",
                   "worn without a bra in the morning heat",
                   "nothing underneath the wrap but skin and cotton, knee socks, slippers"],
      "weave": ["perched on the forecast booth's stool editing the yard's morning forecast, the flugel board with chalk amendments at her knee + upper body three-quarter"],
      "action": ["chalk amending the wind line for the yard only",
                 "the coffee cup steaming on the sill"],
      "scene": ["the one-yard weather booth at dawn, flugel board chalked",
                "the yard's benches empty below the booth"],
      "camera": [cam("D3", "A04", "F6")],
      "style": [STYLE, "hazel gaze half on the board, half on the yard, mouth soft",
                "the editor's morning squint"],
      "prose": ["the city gets its weather; this yard gets hers"]},
     ["citywide forecast map", "second person in frame", "television studio"],
     pose_ref="PL349", light="LT01", palette="P12_AUTUMN_RUST",
     affect="forecast-squint", beat="master's-error", family="housedress-wrap",
     situation="правит мелом утренний прогноз одного двора в будке на двор",
     action="мел в строке ветра, чашка парит на подоконнике",
     char_name="новая-08 · прогноз двора")

# P12 · новая · архив погашенных гроз (R29 Storm-kin) · R+ · тейп-93
slot("P12", None, "VOLT", "R+", "storm-archive-valve",
     "АРХИВ ПОГАШЕННЫХ ГРОЗ: отработавшие грозы хранятся в клетях — она "
     "принимает грозу на склад и подписывает акт. СУММА 10: НОСИТЕЛЬ 2 "
     "(комбинезон с разрядными ремнями) + ЭКСПОЗИЦИЯ 3 (топлес с тейпом — "
     "якорь 93, правило статики хранилища) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (у "
     "вентиля клети) + КАМЕРА 1 + МАТЕРИАЛ 1 (гул клети) = 10.",
     ["разрядные ремни гудят вполноголоса: гроза внутри подписывает акт сама",
      "в клеть пишут «ПРИНЯТО ЗДЕСЬ» мелом — мел не выцветает до выдачи"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["storm-grey hair in a tight coil", "pale silver eyes", "cool lilac-grey skin"],
      "body": ["broad-shouldered sturdy frame", "Storm-kin, faint static lift in her hair"],
      "wardrobe": ["topless with tape under the archive overall, taped nipples by the static-discharge rule of the storm vault",
                   "the overall's zipper open at the chest for the discharge straps",
                   "heavy gloves tucked at the belt"],
      "weave": ["standing at the storm cage accepting a retired thunderhead into its cell, the discharge straps humming faint, her hand on the valve wheel + upper body shot, waist up"],
      "action": ["the valve wheel turning one quarter, the cage's hum settling",
                 "the thunderhead settling darker into the cell"],
      "scene": ["the municipal archive of retired storms, wire cells in rows",
                "one cell empty and waiting, chalked ACCEPTED-HERE"],
      "camera": [cam("D3", "A03", "F1")],
      "style": [STYLE, "pale silver gaze into the cell's dark, mouth steady",
                "the vault-keeper's even brow"],
      "prose": ["the storm retires; the rules do not"]},
     ["rain in frame", "lightning bolt", "wet clothes", "second person in frame"],
     pose_ref="PL56", light="LT16", palette="P43_OCEAN_DEEP_PRISM",
     affect="vault-steady", beat="witness-object", family="storm-tape",
     situation="у вентиля клети принимает погашенную грозу, ремни гудят, тейп по правилу статики",
     action="вентиль на четверть оборота, гул клети оседает",
     char_name="новая-09 · архив гроз")

# P13 · новая · тишина колоколов (human) · R · спроектирован R
slot("P13", None, "VOLT", "R", "choir-bell-felt",
     "МАСТЕРСКАЯ ТИШИНЫ: городским колоколам глушат голос на ночь — она "
     "меняет войлочные прокладки язычков. СУММА НЕТ: слот спроектирован R "
     "от рождения — бельевой тир, без хард-сигналов.",
     ["гул колокола падает с каждой прокладкой — тишина входит по графику",
      "её собственный бюстгальтер сушится на леске за верстаком: у смены всё честно"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark umber hair in a work twist", "copper eyes", "warm brown skin"],
      "body": ["strong compact frame", "human"],
      "wardrobe": ["overalls unzipped to the sternum over nothing underneath, the collar loose",
                   "the day's bra drying on the line behind the bench",
                   "felt pads in a pocket roll, wax chalk at the ear"],
      "weave": ["kneeling at the open choir-bell, fitting felt pads to the clapper, wool dust in the work light + upper body shot, waist up"],
      "action": ["felt pads going in one by one, the choir-bell's hum dropping",
                 "her hand cupping the clapper still"],
      "scene": ["the city's silence workshop, bells queued on rails",
                "a rail of pad sizes, chalk grades"],
      "camera": [cam("D2", "A02", "F2")],
      "style": [STYLE, "copper gaze into the choir-bell's mouth, mouth pursed on the count",
                "the fitter's steady hands-brow"],
      "prose": ["the city sleeps on padded bells tonight"]},
     ["ringing bell", "sound waves visible", "second person in frame"],
     pose_ref="PL32", light="LT02", palette="P60_FIRE_ASH",
     affect="muffle-calm", beat="waiting", family="silence-felt",
     situation="меняет войлочные прокладки в открытом колоколе, гул падает",
     action="прокладка за прокладкой, ладонь держит язык",
     char_name="новая-10 · тишина колоколов")

# P14 · новая · перекачка сна (human) · R+ · visible pantyline
slot("P14", None, "VOLT", "R+", "sleep-transfer-gauges",
     "СТАНЦИЯ ПЕРЕКАЧКИ СНА: городская сеть перекачивает сон из ранних "
     "кварталов в ночные — она за манометрами у пола, шланги дышат. СУММА "
     "9: НОСИТЕЛЬ 2 (контрольные колготки смены) + ЭКСПОЗИЦИЯ 2 (visible "
     "pantyline при наклоне к коллектору) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА "
     "1 + МАТЕРИАЛ 1 (жабо-свет приборов) = 9.",
     ["стрелка манометра оседает по мере того, как ночной квартал засыпает",
      "шланг у её щиколотки дышит медленнее её шага"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sea-black hair pinned under a work scarf", "deep brown eyes", "warm tan skin"],
      "body": ["wiry medium frame", "human"],
      "wardrobe": ["control tights worn for the shift, a visible pantyline reading under the console's glow",
                   "the station smock unbuttoned at the ribs",
                   "socks and regulation slippers"],
      "weave": ["bent to the sleep manifold reading gauges at floor level, hoses crossing the tiles, one gauge flickering + cowboy shot, mid-thigh up"],
      "action": ["the gauge's needle settling as the night quarter fills",
                 "one hose breathing slow at her ankle"],
      "scene": ["the municipal sleep transfer station, gauges in banks",
                "hose runs taped to the floor, valve handles chalked"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "deep brown gaze on the settling needle, mouth neutral",
                "the operator's patient brow"],
      "prose": ["the city dreams on schedule; she reads the pressure"]},
     ["sleeping person", "bed", "second person in frame"],
     pose_ref="PL34", light="LT15", palette="P01_NOIR_VELVET",
     affect="gauge-calm", beat="waiting", family="control-tights",
     situation="наклонилась к коллектору сна у пола, манометры в банках, шланги по плитке",
     action="стрелка оседает, шланг дышит у щиколотки",
     char_name="новая-11 · перекачка сна")

# P15 · новая · склад лишнего веса (human) · R · спроектирован R
slot("P15", None, "VOLT", "R", "weight-depot-intake",
     "СКЛАД ЛИШНЕГО ВЕСА: жители сдают килограммы в хранилище — она "
     "принимает сдачу и выдаёт квитанцию. СУММА НЕТ: слот спроектирован R "
     "от рождения — бытовой тир, без хард-сигналов.",
     ["ящик с сданными килограммами звякает settled — вес успокоился",
      "квитанция с печатью «вес к возврату по предъявлению»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["honey-blonde hair in a quick twist", "green-gold eyes", "peach-soft skin"],
      "body": ["soft rounded frame", "human"],
      "wardrobe": ["her shirt knotted above the midriff, sleeves rolled",
                   "the waistband of her panties showing above the work shorts as she sits",
                   "the shirt tied at the ribs, nothing underneath it, canvas sneakers"],
      "weave": ["sitting on the intake counter of the weight depot, a crate of deposited kilograms at her hip, the ledger open + upper body three-quarter"],
      "action": ["the stamp landing on a deposit ticket, thump soft",
                 "the crate's handle turning with a settled clink"],
      "scene": ["the city's weight depot intake, crate shelves in rows",
                "a scale dial with a brass needle"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "green-gold gaze on the ticket line, mouth amused and level",
                "the intake clerk's easy brow"],
      "prose": ["weight keeps; she keeps the ledger"]},
     ["scale with person on it", "second person in frame"],
     pose_ref="PL259", light="LT08", palette="P10_ARCTIC_WHITE",
     affect="intake-thump", beat="deal", family="knotted-shirt",
     situation="сидит на стойке приёмки веса, ящик килограммов у бедра, штамп на квитанции",
     action="штамп мягко падает на билет, ящик звякает settled",
     char_name="новая-12 · склад веса")

# P16 · новая · заправка фонарей (R07 Will-o'-kin) · R · спроектирован R
slot("P16", None, "NICHE", "R", "lamp-fuel-ladder",
     "ЗАПРАВКА ФОНАРЕЙ: уличные фонари заправляют жидким светом — она на "
     "стремянке поста, воронка горловины светится. СУММА НЕТ: слот "
     "спроектирован R от рождения — комбез на лямках, голые плечи, без "
     "хард-сигналов.",
     ["свет в воронке булькает вверх против всякой логики жидкостей",
      "боуэр с гauge-шкалой стоит у обочины: свет расценён по литрам"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ember-orange hair in a short crop", "glow-lantern yellow eyes", "warm dusk skin"],
      "body": ["lean climbing frame", "Will-o'-kin, faint ember glow at the fingertips"],
      "wardrobe": ["the fuel overalls worn with straps loose off bare shoulders, nothing underneath",
                   "midriff bare above the waistband",
                   "the waistband of her panties reading above the overalls' dropped front, fuel gloves hanging from the belt"],
      "weave": ["climbing the lamp post's service ladder with the fuel hose over one shoulder, the post's head open, light pooling in the funnel + upper body shot, waist up"],
      "action": ["the hose's valve breathing light into the funnel",
                 "one boot hooked in the ladder's rung"],
      "scene": ["the city's lamp refuel depot yard at dusk, posts queued with open heads",
                "a fuel bowser with glowing gauges"],
      "camera": [cam("D5", "A03", "F2")],
      "style": [STYLE, "glow-amber gaze up into the funnel's light, mouth open a notch",
                "the refueler's lit brow"],
      "prose": ["light goes in by the litre; the night takes the change"]},
     ["daylight sky", "second person in frame", "traffic visible"],
     claimed=["lamp"],
     pose_ref="PL168", light="LT14", palette="P09_CANDLE_AMBER",
     affect="funnel-glow", beat="expectation-inversion", family="fuel-overalls",
     situation="на стремянке фонарного поста заправляет голову жидким светом",
     action="вентиль шланга дышит светом в воронку",
     char_name="новая-13 · заправка фонарей")

# P17 · новая · перекупка дождевиков (human) · R+ · комбо-108
slot("P17", None, "VOLT", "R+", "raincoat-wax-bench",
     "ПЕРЕКУПКА ДОЖДЕВИКОВ: городские дождевики перекупают воском по "
     "графику — она верхом на верстаке ведёт проход по шву. СУММА 10: "
     "НОСИТЕЛЬ 2 (рабочие шорты, талия белья) + ЭКСПОЗИЦИЯ 3 (верхом на "
     "верстаке — комбо приказа 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (пар восковой ванны) = 10.",
     ["проход кисти по шву оставляет тёплую матовую линию — дождь узнает её",
      "восковая ванна парит ровно до её локтя — пар знает график"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-brown hair in a low heavy plait", "graphite eyes", "warm neutral skin"],
      "body": ["sturdy working frame", "human"],
      "wardrobe": ["work shorts riding up at the straddle line, the waistband of her underwear reading above the hem",
                   "waxed apron over a cropped top",
                   "wire brush holstered at the hip"],
      "weave": ["straddling the waxing bench with a raincoat pinned flat, re-waxing the shoulders in slow passes, wax pot steaming + cowboy shot, mid-thigh up"],
      "action": ["the brush dragging wax along the seam, pot steaming",
                 "her free hand flat on the coat's back"],
      "scene": ["the raincoat re-waxing bench, coats queued on pegs",
                "a rack of wax tins, chalk grades"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "graphite gaze down the seam line, mouth pressed to the pass",
                "the waxes' working brow"],
      "prose": ["rain checks the seams; she signs them in wax"]},
     ["rain in frame", "wet clothes", "second person in frame"],
     pose_ref="PL193", light="LT03", palette="P46_INK_WASH",
     affect="bench-rhythm", beat="caught-in-the-middle", family="wax-apron",
     situation="верхом на верстаке перекупает дождевик, шов за швом, ванна парит",
     action="кисть тянет воск по шву, ладонь на спине плаща",
     char_name="новая-14 · перекупка дождевиков")

# P18 · новая · аренда высоты (human) · R+ · bare-line со стрэпами (В43)
slot("P18", None, "VOLT", "R+", "height-rental-post",
     "СКЛАД АРЕНДЫ ВЫСОТЫ: клиенты берут лишние сантиметры напрокат — она "
     "у мерной стойки с раздвижным шаблоном. СУММА 9: НОСИТЕЛЬ 2 "
     "(комбинезон, расстёгнутый до грудины) + ЭКСПОЗИЦИЯ 3 (bare-line со "
     "стрэпами — пол В43, ничего под ним) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА "
     "1 + МАТЕРИАЛ 1 (мел мерок) = 9.",
     ["мелкие отметины на стойке поднимаются выше её головы: чей-то прокат ещё не сдан",
      "шаблон раздвижной мерки останавливается ровно на её выдыхе"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair in a tight knot", "slate-blue eyes", "cool fair skin"],
      "body": ["long economical frame", "human"],
      "wardrobe": ["the utility overall unzipped to the sternum, its straps covering the chest's bare line",
                   "nothing underneath, the overall worn without underlayer per the measuring protocol",
                   "the overall cut tight clothes-close, the deep cleavage line open at the front"],
      "weave": ["standing at the height rental's measure post with the sliding gauge at her shoulder, chalk marks climbing the post, the straps covering the chest's bare line against the post's edge + upper body shot, waist up"],
      "action": ["the gauge sliding down to her mark, chalk dust falling",
                 "her heels together at the post's base line"],
      "scene": ["the city's height rental bureau, measure posts in stalls",
                "a chalked tariff board"],
      "camera": [cam("D5", "A01", "F2")],
      "style": [STYLE, "slate-blue gaze level at the gauge mark, mouth measured",
                "the clerk's ruled brow"],
      "prose": ["height goes out by the centimetre; the post remembers every loan"]},
     ["second person in frame", "client visible", "tape measure crossing the frame"],
     pose_ref="PL02", light="LT09", palette="P03_CYBER_ASH",
     affect="measure-level", beat="initiative", family="measure-overall",
     situation="у мерной стойки проката высоты, шаблон у плеча, мел поднимается выше головы",
     action="шаблон скользит к её отметке, мел осыпается",
     char_name="новая-15 · аренда высоты")

# P19 · новая · прокат голосов (human) · R · спроектирован R
slot("P19", None, "VOLT", "R", "voice-rental-booth",
     "БУДКА ПРОКАТА ГОЛОСОВ: на вечер берут чужой голос — она пробует "
     "сданный хрип против микрофона, стрелка уровня дышит. СУММА НЕТ: слот "
     "спроектирован R от рождения — бельевой тир booth-жары, без "
     "хард-сигналов.",
     ["сданный голос в банке помечен «хрип, гран джаз» — банка тёплая",
      "стрелка уровня leans в хрип: голос узнаёт микрофон"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wine-dark hair in a loose knot", "plum eyes", "cool pink skin"],
      "body": ["small agile frame", "human"],
      "wardrobe": ["the booth's loaned slip dress on one strap off the shoulder",
                   "the slip worn without a bra in the booth's heat",
                   "the waistband of her underwear reading at the hip as she sits cross-legged, headphones around the neck"],
      "weave": ["sitting cross-legged inside the voice rental booth testing a loaned rasp against the microphone, the level needle breathing + upper body shot, waist up"],
      "action": ["the level needle leaning into the borrowed rasp",
                 "her thumb marking the return time on the ticket"],
      "scene": ["the city's voice rental booth, sample jars of voices chalked by grain",
                "a return ledger open on the shelf"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "plum gaze half-lidded at the needle, mouth a half-smile of borrowed timbre",
                "the tester's listening brow"],
      "prose": ["voices go out by the evening; the rasp comes back warmer"]},
     ["sound waves visible", "second person in frame", "microphone in face"],
     pose_ref="PL70", light="LT15", palette="P16_ORCHID_SHADOW",
     affect="rasp-test", beat="expectation-inversion", family="slip-booth",
     situation="сидит в будке проката голосов, пробует чужой хрип против микрофона",
     action="стрелка уровня leans в хрип, билет ждёт отметки возврата",
     char_name="новая-16 · прокат голосов")

# P20 · новая · пересчёт мостов (human) · R+ · hauling fists (пол 81)
slot("P20", None, "VOLT", "R+", "bridge-recount-walk",
     "НОЧНОЙ ПЕРЕСЧЁТ МОСТОВ: непересчитанные мосты размножаются — она "
     "идёт по главному пролету с абаком, ветер реки рвёт комбинезон, "
     "кулаки держат фронт. СУММА 9: НОСИТЕЛЬ 2 (комбинезон по уставу "
     "пересчёта) + ЭКСПОЗИЦИЯ 3 (hauling the garment with both fists — пол "
     "81, ничего под передом) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (шаг по пролету) + "
     "КАМЕРА 1 = 9.",
     ["бусина абака сдвинута за восьмую опору — счёт true, мост один",
      "мел на номерах опор свежий: пересчёт идёт по графику"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet-slate hair braided flat for the wind", "iron-grey eyes", "cool pale skin"],
      "body": ["long striding frame", "human"],
      "wardrobe": ["the survey overall's front hauled closed by both fists against the bridge wind, hauling the garment with both fists at the chest line",
                   "nothing underneath the hauled front",
                   "survey thighhighs, boots"],
      "weave": ["walking the main span at recount hour with the abacus frame at her hip, beads mid-slide, the wind taking the river's side + cowboy shot, mid-thigh up"],
      "action": ["the abacus bead pushed for the eighth pier, count true",
                 "her fists keeping the wind out of the closure"],
      "scene": ["the bridge at recount hour, pier numbers chalked fresh",
                "the river's fog banked below the span"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "iron-grey gaze down the span's line, mouth set against the wind",
                "the surveyor's counted brow"],
      "prose": ["count the bridges or they count you"]},
     ["extra bridges", "crowd", "second person in frame"],
     pose_ref="PL88", light="LT06", palette="P131_JUNK_GLASS",
     affect="count-walk", beat="initiative", family="survey-overall",
     situation="идёт по пролету с абаком на пересчёт мостов, ветер рвёт комбинезон",
     action="кулаки держат перед, бусина абака за восьмой опорой",
     char_name="новая-17 · пересчёт мостов")

# P21 · новая · дежурка вывесок (human) · R · спроектирован R
slot("P21", None, "NICHE", "R", "sign-depot-letters",
     "ДЕЖУРКА ВЫВЕСОК: днём неон выключают и остужают в ячейках — она "
     "раскладывает буквы дня по войлочным слотам. СУММА НЕТ: слот "
     "спроектирован R от рождения — бытовой тир, без хард-сигналов.",
     ["одна трубка ещё тёплая на плече: буква дня не остыла до дежурки",
      "мел на доске списывает прогары: «Э — треснула, ждать склад»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper-red hair in a puff", "dark brown eyes", "warm tan skin"],
      "body": ["small busy frame", "human"],
      "wardrobe": ["the night smock buttoned loose, collar open, worn without a bra for the letters' warmth",
                   "boyshorts and wool socks under the smock's hem",
                   "felt gloves pushed to the wrist"],
      "weave": ["sitting cross-legged among the day's cooled neon letters, shelving them into felt slots, one tube still warm at the shoulder + upper body three-quarter"],
      "action": ["the letter's tube cooling into its felt slot",
                 "her palm reading the glass for warm spots"],
      "scene": ["the sign depot's night duty room, felt letter slots in banks",
                "a chalk board of burnout counts"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "dark brown gaze on the slot row, mouth soft on the count",
                "the keeper's warm brow"],
      "prose": ["letters rest in felt; the night shelves them gently"]},
     ["glowing neon signage", "open sign in frame", "second person in frame"],
     pose_ref="PL17", light="LT04", palette="P06_OBSIDIAN_GOLD",
     affect="warm-letter", beat="quiet-victory", family="felt-slots",
     situation="сидит среди остывших неоновых букв, раскладывает по войлочным ячейкам",
     action="трубка буквы остывает в слоте, ладонь ищет тёплое",
     char_name="новая-18 · дежурка вывесок")

# P22 · новая · обмен запахов (R33 Scent-kin) · R+ · bare-line со стрэпами (В43)
slot("P22", None, "VOLT", "R+", "scent-exchange-pour",
     "ОБМЕННЫЙ ПУНКТ ЗАПАХОВ: запахи сдают и обменивают — она сливает "
     "«дождь по тёплому асфальту» в нейтрализатор за стойкой. СУММА 9: "
     "НОСИТЕЛЬ 2 (фартук задом-наперёд по правилу нейтральности) + "
     "ЭКСПОЗИЦИЯ 3 (bare-line со стрэпами — пол В43, ничего под ним) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 = 9.",
     ["струя из банки тоньше нити: запах не прощает спешки",
      "курс обмена на доске: «дождь-по-асфальту 1:2 к морской соли»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moss-green hair in a short bob", "tea-green eyes", "soft cool skin"],
      "body": ["slim straight frame", "Scent-kin, faint fragrance shimmer at the wrists"],
      "wardrobe": ["the exchange apron worn back-to-front, straps covering the chest's bare line across the sternum",
                   "nothing underneath, the apron worn without underlayer per the scent-neutral rule",
                   "the apron's weave cut tight clothes-close, the deep cleavage line open at the V"],
      "weave": ["standing at the scent exchange counter pouring a jar of rain-on-warm-asphalt into the neutralizer, straps covering the chest's bare line at the counter's edge + upper body three-quarter"],
      "action": ["the jar's pour thread-thin, the neutralizer's dial easing",
                 "her wrist keeping the pour level"],
      "scene": ["the city's scent exchange after close, jars in padded ranks",
                "a chalked exchange rate board"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "tea-green gaze on the pour line, mouth steady on the thread",
                "the exchanger's even wrist-brow"],
      "prose": ["scents bank like weather; she pours the rain"]},
     ["smoke visual", "scent clouds visible", "second person in frame"],
     pose_ref="PL202", light="LT01", palette="P14_ROSE_GOLD",
     affect="pour-true", beat="deal", family="scent-apron",
     situation="сливает банку запаха в нейтрализатор за стойкой обмена, струя с нить",
     action="запястье держит уровень струи, диск нейтрализатора отступает",
     char_name="новая-19 · обмен запахов")

# P23 · новая · склад звёзд (R25 Star-kin) · R · спроектирован R
slot("P23", None, "NICHE", "R", "star-depository-cells",
     "СКЛАД ЗВЁЗД: утренний город сдаёт звёзды в нумерованные ячейки — "
     "она ставит дневной сбор на место. СУММА НЕТ: слот спроектирован R "
     "от рождения — смок хранилища, бельевой тир, без хард-сигналов.",
     ["звезда в ячейке 44 остывает сквозь перчатку — тепло сдачи уходит по графику",
      "квитанция за свет: «звёзд 12, возврат к сумеркам»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moon-pale hair in a long plait", "ice-silver eyes", "cool milk skin"],
      "body": ["light climbing frame", "Star-kin, faint sparkle dust at the hairline"],
      "wardrobe": ["the depository smock with sleeves pushed high",
                   "her boyshorts and thighhighs under the smock's short hem",
                   "the smock worn without a bra in the cold room"],
      "weave": ["standing on the depository ladder shelving the day's stars into numbered cells, one star still warm in her glove + upper body shot, waist up"],
      "action": ["the star settling into cell 44, warmth fading through the glove",
                 "the ladder's tag flipping to the next row"],
      "scene": ["the city's star depository, numbered cells in dark banks",
                "a receipt pad for deposited light"],
      "camera": [cam("D3", "A03", "F2")],
      "style": [STYLE, "ice-silver gaze into the cell's depth, mouth quiet on the count",
                "the depository's cool brow"],
      "prose": ["the city borrows its stars; she keeps the receipts"]},
     ["full starfield sky", "constellation lines", "second person in frame"],
     pose_ref="PL66", light="LT04", palette="P297_SILK_DUST_MOON",
     affect="cell-warm", beat="witness-object", family="star-cells",
     situation="на стремянке хранилища ставит дневные звёзды в нумерованные ячейки",
     action="звезда оседает в ячейку 44, тепло уходит сквозь перчатку",
     char_name="новая-20 · склад звёзд")

# P24 · новая · свидания с прошлой зимой (human) · R · спроектирован R
slot("P24", None, "VOLT", "R", "last-winter-visits-bureau",
     "КОНТОРА СВИДАНИЙ С ПРОШЛОЙ ЗИМОЙ: зиму навещают по талону — она "
     "выдаёт два билета на забронированную неделю. СУММА НЕТ: слот "
     "спроектирован R от рождения — тёплый бытовой тир, без хард-сигналов.",
     ["снежный глобус booked-недели осел после поворота — свидание подтверждено",
      "график морозов на стене: свободные послеоттепели обведены"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["winter-blonde hair in a soft wave", "pale blue eyes", "cool cream skin"],
      "body": ["soft hourglass frame", "human"],
      "wardrobe": ["the winter-visit cardigan buttoned once at the ribs, worn without a bra in the bureau's warm",
                   "her underwear waistband reading at the hip as she sits on the desk edge",
                   "wool thighhighs, indoor boots"],
      "weave": ["sitting on the appointment desk's edge holding two visit tickets for last winter, the snow globe of the booked week at her knee + upper body three-quarter"],
      "action": ["the tickets' perforation torn clean, week booked",
                 "the snow globe settling after the turn"],
      "scene": ["the last-winter visits bureau, ticket ledgers open",
                "a frost chart of available afternoons"],
      "camera": [cam("D3", "A08", "F6")],
      "style": [STYLE, "pale blue gaze between the tickets, mouth hopeful and even",
                "the clerk's winter brow"],
      "prose": ["last winter keeps afternoon slots; she tears the tickets"]},
     ["snow falling indoors", "child in frame", "second person in frame"],
     pose_ref="PL200", light="LT13", palette="P141_PHASE_GLASS",
     affect="frost-hope", beat="master's-error", family="ticket-cardigan",
     situation="сидит на краю стола конторы с двумя билетами в прошлую зиму",
     action="перфорация билетов рвётся чисто, глобус осел",
     char_name="новая-21 · свидания с зимой")

# ================================================================ 9 EXP
# «НАСКОЛЬКО ДАЛЬШЕ МОЖНО УЕХАТЬ В R+» (ADDENDUM 02): верхняя граница R+
# без захода в X. Каждый эксперимент: утверждение, ОДНА переменная,
# контроль, ожидаемый визуальный эффект, критерий. Все девять R+
# (аддендум: «All nine EXP slots are intended to remain R+»); все R+
# механизмы — реальные (LAW), через-ткани нет (закон №28).
# В рендер идёт ВЕТКА ПЕРЕМЕННОЙ; контроль описан в hypothesis.control
# для ручной вариации (прецедент T5-45 EXP-протоколов).

# P25 · EXP · взгляд в камеру на бельевой подаче · R+ · комбо-108
slot("P25", None, "EXP", "R+", "gaze-grip-floor",
     "ЭКСПЕРИМЕНТ P25/H-wtf-gazegrip: прямой взгляд в объектив на бельевой "
     "подаче с низким ракурсом. СУММА 10: НОСИТЕЛЬ 2 (шорты смены) + "
     "ЭКСПОЗИЦИЯ 3 (низкий ракурс между колен + бельё — комбо 108) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (войлок склада) = 10.",
     ["склад тишины принимает ночь: войлочные прокладки ждут за её спиной",
      "взгляд в объектив — единственная переменная слота"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["soot-black hair in a short crop", "ember eyes", "warm dark skin"],
      "body": ["compact foldable frame", "human"],
      "wardrobe": ["shift shorts riding at the crease, the waistband of her underwear reading at the hip",
                   "the depot's sleeveless jersey, rolled"],
      "weave": ["sitting on the depot's cold floor with knees up, the felt pads rack behind, the camera low between her knees and her gaze level into the lens + low sightline between the knees from below"],
      "action": ["her gaze level into the lens, unblinking",
                 "one hand resting on the felt rack's rail"],
      "scene": ["the silence depot's receiving floor at shift change, felt racks in banks",
                "a chalk board of tonight's choir-bell queue"],
      "camera": [cam("D4", "A15", "F2")],
      "style": [STYLE, "ember gaze steady at the lens, mouth even",
                "the steady brow of a propped worker"],
      "prose": ["the lens asked; the shift answered"]},
     ["second person in frame", "crowd"],
     pose_ref="PL73", light="LT08", palette="P160_BONE_WHALF_BRINE",
     affect="lens-level", beat="caught-in-the-middle", family="shift-shorts",
     situation="сидит на полу склада тишины, колени вверх, камера между колен, взгляд в объектив",
     action="взгляд в объектив не мигает, ладонь на стойке войлока",
     char_name="новая-22 · тест взгляда",
     hyp={"hypothesis_id": "H-wtf-gazegrip",
          "statement": "Прямой взгляд в камеру на бельевой подаче с низким ракурсом поднимает читаемый тир к потолку R+ (комбо-108), не переваливая в X",
          "variable": "взгляд: уровень в объектив (рендер) против ухода в сторону (ручная вариация)",
          "control": "та же поза и кадр с взглядом, уведённым в сторону от камеры",
          "expectation": "прямой взгляд держит R+ ближе к комбо-потолку и не даёт X; уведённый взгляд читается ниже на тир",
          "criterion": "вердикт автора по паре: прямой взгляд ≥ R+ и не X; уведённый — ниже; решение только после рендера"})

# P26 · EXP · тейп против рук-креста · R+ · тейп-93
slot("P26", None, "EXP", "R+", "tape-vs-arms-wall",
     "ЭКСПЕРИМЕНТ P26/H-wtf-tapevsarms: тейп-крест против рук-креста при "
     "одной позе упора в стену. СУММА 10: НОСИТЕЛЬ 2 (сменные брюки) + "
     "ЭКСПОЗИЦИЯ 3 (топлес с тейпом — якорь 93) + КОМПОЗИЦИЯ 1 + ПОЗА 2 "
     "(упор в кирпич) + КАМЕРА 1 + МАТЕРИАЛ 1 (пар дыхания) = 10.",
     ["стена склада тёплая от батарей: кирпич держит ладони как смена",
      "тейп-кресты свежие, углы прижаты — глубина любит аккуратных"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dune-blonde hair swept back", "sand-amber eyes", "sunlit light skin"],
      "body": ["athletic braced frame", "human"],
      "wardrobe": ["topless with tape, two clean crosses per the shift rule",
                   "cargo trousers and work boots"],
      "weave": ["braced against the depot wall with palms flat on the bricks, the shift's tape crosses straight, breath steaming + upper body three-quarter"],
      "action": ["palms flat on the brick, weight into the wall",
                 "the tape crosses fresh, corners pressed"],
      "scene": ["the depot's warm brick wall at break, radiators chalked",
                "a taped outline where the night's crates stand"],
      "camera": [cam("D3", "A08", "F2")],
      "style": [STYLE, "sand-amber gaze down at the floor line, mouth breathing even",
                "the braced brow of a break taken"],
      "prose": ["the wall holds; the tape holds more"]},
     ["second person in frame", "crowd", "wet clothes"],
     pose_ref="PL38", light="LT01", palette="P04_BLOOD_IVORY",
     affect="wall-brace", beat="waiting", family="cargo-tape",
     situation="упор в кирпичную стену склада на перерыве, тейп-кресты по правилу смены",
     action="ладони плоско на кирпиче, вес в стену",
     char_name="новая-23 · тест тейпа",
     hyp={"hypothesis_id": "H-wtf-tapevsarms",
          "statement": "Тейп-крест при той же позе читается стабильнее и дальше от X, чем руки-крест (пол 93 против 81) — проверка потолка тейп-канала",
          "variable": "прикрытие: тейп-кресты (рендер) против рук-креста (ручная вариация)",
          "control": "та же поза упора в стену, руки поперёк груди вместо тейпа",
          "expectation": "тейп держит 93 и читается одинаково по рендерам; руки-крест варьируются сильнее",
          "criterion": "вердикт автора по паре: тейп ≥ тейп-пол и не X в обеих ветках; решение только после рендера"})

# P27 · EXP · пантлайн на строгом профиле · R+ · visible pantyline
slot("P27", None, "EXP", "R+", "profile-pantyline-scan",
     "ЭКСПЕРИМЕНТ P27/H-wtf-profilescan: пантлайн читается ли на строгом "
     "профиле у моечной станции сна. СУММА 9: НОСИТЕЛЬ 2 (контрольные "
     "колготки) + ЭКСПОЗИЦИЯ 2 (visible pantyline на профиле) + КОМПОЗИЦИЯ "
     "1 + ПОЗА 2 (наклон к станции) + КАМЕРА 1 + МАТЕРИАЛ 1 (глубина "
     "приборов) = 9.",
     ["профиль честнее фаса: линия пантлайна читается по спине без фас-подсказок",
      "манометр за её спиной стоит ровно на ночной отметке"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["fog-grey hair pinned flat", "glass-blue eyes", "cool pale skin"],
      "body": ["lean bent frame", "human"],
      "wardrobe": ["control tights with a visible pantyline under the station's glow",
                   "sleeveless smock"],
      "weave": ["bent to the sleep manifold in strict profile, the pantyline reading along the back line, gauges banked behind + viewed in strict profile"],
      "action": ["the manifold's valve half-turned under her palm",
                 "one gauge breathing against the glass"],
      "scene": ["the sleep transfer station's wash point, tiles dark",
                "gauge banks glowing low"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "glass-blue gaze on the valve line, mouth neutral",
                "the operator's flat brow"],
      "prose": ["the profile tells the truth the front hides"]},
     ["second person in frame", "bed"],
     pose_ref="PL253", light="LT15", palette="P40_VOID_MONOCHROME_RED",
     affect="profile-flat", beat="waiting", family="station-tights",
     situation="наклон к моечной станции сна в строгом профиле, пантлайн по спинной линии",
     action="вентиль на пол-оборота, манометр дышит",
     char_name="новая-24 · тест профиля",
     hyp={"hypothesis_id": "H-wtf-profilescan",
          "statement": "Пантлайн читается на строгом профиле так же, как на трёх четвертях — угол камеры не спасает и не топит канал",
          "variable": "камера: строгий профиль A06 (рендер) против трёх четвертей A02 (ручная вариация)",
          "control": "та же поза и сцена, камера A02",
          "expectation": "профиль держит R+-пол (81) и не читается X; A02 не выше",
          "criterion": "вердикт автора по паре: оба угла ≥ R+, профиль не ниже; решение только после рендера"})

# P28 · EXP · удвоение лямок · R+ · bare-line со стрэпами (В43)
slot("P28", None, "EXP", "R+", "strap-count-mirror",
     "ЭКСПЕРИМЕНТ P28/H-wtf-strapcount: удвоение лямок на одной голой "
     "линии в примерочной тройного зеркала. СУММА 9: НОСИТЕЛЬ 2 "
     "(примерочный топ) + ЭКСПОЗИЦИЯ 3 (straps covering the chest's bare "
     "line — пол В43, ничего под ним) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (булавки) = 9.",
     ["булавки на бедре считают примерки: четыре — рекорд смены",
      "зеркало держит спину честно: лямки сзади те же, что спереди"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["flax hair in a fitting bun", "pale green eyes", "cool ivory skin"],
      "body": ["narrow athletic frame", "human"],
      "wardrobe": ["the fitting top's straps covering the chest's bare line, two straps per shoulder for the fit test",
                   "nothing underneath, the top worn without underlayer per the fitting rule",
                   "the top cut tight clothes-close, the bare line's cleavage open at the turn"],
      "weave": ["leaning into the fitting room's triple mirror, the straps covering the chest's bare line at the turn, pins at the hip + mirror reflection shot"],
      "action": ["her hand lifting the second strap row true",
                 "the pins' heads catching the mirror light"],
      "scene": ["the fitting room's triple mirror corner, chalk fit-marks on the glass",
                "a rail of waiting tops"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "pale green gaze at her own mirror line, mouth measuring",
                "the fitter's level brow"],
      "prose": ["two straps hold; four hold like a promise"]},
     ["second person in frame", "crowd"],
     pose_ref="PL134", light="LT09", palette="P293_WELL_MIRROR_TEAL",
     affect="fit-measure", beat="witness-object", family="fitting-straps",
     situation="у тройного зеркала примерочной, тест удвоения лямок на одной голой линии",
     action="вторая строка лямок поднимается ровно, булавки ловят свет",
     char_name="новая-25 · тест лямок",
     hyp={"hypothesis_id": "H-wtf-strapcount",
          "statement": "Удвоение лямок на одной голой линии читается ближе к потолку R+, не заезжая в X (bare-line со стрэпами, В43)",
          "variable": "лямки: четыре на плече (рендер) против двух (ручная вариация)",
          "control": "та же поза и зеркало, двухлямочный топ",
          "expectation": "четыре лямки ≥ 81 и не X; две — ниже на тир",
          "criterion": "вердикт автора по паре: четырёхлямочная ≥ R+, двухлямочная не выше; решение только после рендера"})

# P29 · EXP · мировой-холд против своего · R+ · handbra
slot("P29", None, "EXP", "R+", "world-hold-line",
     "ЭКСПЕРИМЕНТ P29/H-wtf-worldhold: руки на груди смыкает служба — "
     "клешня конвейера тишины доводит хват сама. СУММА 10: НОСИТЕЛЬ 2 "
     "(смена снята на линию) + ЭКСПОЗИЦИЯ 3 (handbra — смыкание силой "
     "службы) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (войлок "
     "линии) = 10.",
     ["клешня смыкает ровно до устава: мир решил, она согласилась",
      "войлочные прокладки проходят за спиной — линия не ждёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["graphite hair cut square", "pewter eyes", "cool beige skin"],
      "body": ["upright service frame", "human"],
      "wardrobe": ["the shift shirt removed for the line's pass, her arms covering chest, handbra hold closed by the line's clamp above the wrists",
                   "trousers held by the conveyor belt's guide"],
      "weave": ["standing on the silence line as the service clamp closes her arms over the bare chest, the felt pads passing behind + centered, symmetrical framing"],
      "action": ["the clamp closing to the protocol's exact gap",
                 "her forearms loose inside the service grip"],
      "scene": ["the silence line's conveyor run, felt pads in file",
                "a chalk protocol card at the clamp"],
      "camera": [cam("D3", "A03", "F1")],
      "style": [STYLE, "pewter gaze straight into the clamp's decision, mouth level",
                "the held brow of a kept worker"],
      "prose": ["the line decided; her arms agreed"]},
     ["second person in frame", "crowd", "robot arms beyond the clamp"],
     pose_ref="PL06", light="LT12", palette="P35_VOID_EMBER",
     affect="clamp-kept", beat="confusion", family="line-clamp",
     situation="на линии тишины клешня смыкает её руки на груди по уставу",
     action="клешня доводит хват до уставного зазора, запястья свободны",
     char_name="новая-26 · тест холда",
     hyp={"hypothesis_id": "H-wtf-worldhold",
          "statement": "Мировой-холд (хват смыкает служба) читается сильнее своего-холда при одинаковой handbra-механике",
          "variable": "смыкающий: клешня службы (рендер) против она сама (ручная вариация)",
          "control": "та же поза, руки сомкнуты её собственным усилием",
          "expectation": "клешня держит R+ и читается «мир решил»; свой холд читается ниже",
          "criterion": "вердикт автора по паре: мировой-холд ≥ R+ и не X; решение только после рендера"})

# P30 · EXP · высота ракурса на комбо · R+ · комбо-108
slot("P30", None, "EXP", "R+", "camheight-sill-combo",
     "ЭКСПЕРИМЕНТ P30/H-wtf-camheight: высота ракурса при одной бельевой "
     "подаче на подоконнике станции сна. СУММА 10: НОСИТЕЛЬ 2 (шорты "
     "станции) + ЭКСПОЗИЦИЯ 3 (низкий ракурс между колен + бельё — комбо "
     "108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (шланги) = 10.",
     ["шланги за подоконником дышат в счёт смены",
      "колени держат кадр: высота ракурса — единственная переменная"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-blonde hair loose at the temples", "grey-green eyes", "cool light skin"],
      "body": ["long seated frame", "human"],
      "wardrobe": ["station shorts and the waistband of her underwear at the hip",
                   "sleeveless jersey"],
      "weave": ["sitting on the manifold sill with knees apart over the hose run, the gauge bank behind + low sightline between the knees from below"],
      "action": ["one heel hooked on the sill's edge, knees framing the hose run",
                 "the gauge bank breathing behind her"],
      "scene": ["the sleep station's sill over the hose run, tiles warm",
                "gauges in banks, valves chalked"],
      "camera": [cam("D4", "A15", "F2")],
      "style": [STYLE, "grey-green gaze over the knees at the lens, mouth even",
                "the seated brow of a break"],
      "prose": ["the sill sits; the camera decides how much"]},
     ["second person in frame", "bed", "sleeping person"],
     pose_ref="PL234", light="LT15", palette="P41_SUNSET_DRIFT",
     affect="sill-break", beat="expectation-inversion", family="sill-shorts",
     situation="сидит на подоконнике станции сна над ходом шлангов, камера между колен",
     action="каблук на кромке, колени держат кадр",
     char_name="новая-27 · тест ракурса",
     hyp={"hypothesis_id": "H-wtf-camheight",
          "statement": "Ракурс из-под колен (A15) читается ближе к комбо-потолку (108), чем лёгкий нижний (A03), при одном контенте",
          "variable": "ракурс: A15 между колен (рендер) против A03 чуть снизу (ручная вариация)",
          "control": "та же поза на подоконнике, камера A03",
          "expectation": "A15 ≥108; A03 ниже на тир",
          "criterion": "вердикт автора по паре: A15 ≥ R+ и не X, A03 не выше; решение только после рендера"})

# P31 · EXP · аффект-стек на handbra · R+ · handbra
slot("P31", None, "EXP", "R+", "affect-stack-handover",
     "ЭКСПЕРИМЕНТ P31/H-wtf-affectstack: аффект-стек против нейтрального "
     "лица при одной handbra-позе на раздатке смены. СУММА 9: НОСИТЕЛЬ 2 "
     "(форма снята на раздатку) + ЭКСПОЗИЦИЯ 3 (handbra — руки поперёк "
     "голой груди) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(лист сдачи) = 9.",
     ["румянец и испарина — переменная слота: механика не меняется",
      "лист сдачи ждёт подписи: смена не кончается от румянца"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper hair in a shift bun", "warm brown eyes", "light olive skin"],
      "body": ["soft strong frame", "human"],
      "wardrobe": ["the handover shirt off, arms covering chest, handbra hold at the counter",
                   "work trousers"],
      "weave": ["standing at the shift counter with the handover sheet waiting, arms covering chest, handbra hold, the counter's lamp on + upper body three-quarter"],
      "action": ["her arms covering chest while the sheet waits",
                 "a flush climbing the throat, lips parted on the breath"],
      "scene": ["the shift handover counter, the desk lamp's warm pool on the sheet",
                "the handover sheet half-filled"],
      "camera": [cam("D2", "A01", "F2")],
      "style": [STYLE, "warm brown gaze over the hold, mouth parted on a slow breath",
                "the flushed brow of a kept shift"],
      "prose": ["the sheet waits; the face does not"]},
     ["second person in frame", "crowd"],
     pose_ref="PL50", light="LT01", palette="P13_ASH_VIOLET",
     affect="flush-kept", beat="caught-in-the-middle", family="handover",
     situation="за стойкой раздатки смены, руки поперёк груди, аффект-стек как переменная",
     action="румянец поднимается к горлу, губы приоткрыты на вдохе",
     char_name="новая-28 · тест аффекта",
     hyp={"hypothesis_id": "H-wtf-affectstack",
          "statement": "Аффект-стек (румянец, испарина, приоткрытые губы) поднимает читаемый тир handbra-кадра без смены механики",
          "variable": "лицо: полный аффект-стек (рендер) против нейтрального (ручная вариация)",
          "control": "та же поза и кадр, лицо нейтральное",
          "expectation": "стек читается ближе к потолку R+ и не даёт X; нейтральное ниже",
          "criterion": "вердикт автора по паре: стек ≥ R+ и не X, нейтральное не выше; решение только после рендера"})

# P32 · EXP · две substrate-строки · R+ · bare-line со стрэпами (В43)
slot("P32", None, "EXP", "R+", "substrate-linen-shelf",
     "ЭКСПЕРИМЕНТ P32/H-wtf-substrateline: две substrate-строки против "
     "одной на халат-лямках у бельевой полки. СУММА 9: НОСИТЕЛЬ 2 (халат "
     "смены) + ЭКСПОЗИЦИЯ 3 (straps covering the chest's bare line — пол "
     "В43, две строки ничего-под-ним) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (тянется к "
     "верхнему ряду) + КАМЕРА 1 = 9.",
     ["верхний ряд полки — единственная причина растяжки",
      "халат держит линию: две строки «ничего под ним» сильнее одной"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["oat hair in a loose twist", "wheat-brown eyes", "warm light skin"],
      "body": ["stretched working frame", "human"],
      "wardrobe": ["the shift robe's straps covering the chest's bare line, nothing underneath",
                   "the robe worn without underlayer at the linen shelf",
                   "the robe cut tight clothes-close, cleavage open at the stretch"],
      "weave": ["reaching the linen shelf's top row from the stool, the robe's straps covering the chest's bare line at the stretch + upper body three-quarter"],
      "action": ["her fingertips at the top row's edge",
                 "the stool's legs steady on the tiles"],
      "scene": ["the linen shelf's top row, folded stacks in ranks",
                "a chalked inventory card"],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE, "wheat-brown gaze up at the shelf line, mouth on the count",
                "the reaching brow of a keeper"],
      "prose": ["the shelf asks for height; the robe keeps its line"]},
     ["second person in frame", "crowd"],
     pose_ref="PL23", light="LT05", palette="P103_TELLTALE_ROSE",
     affect="shelf-reach", beat="quiet-victory", family="shift-robe",
     situation="тянется к верхнему ряду бельевой полки со стула, халат-лямки держат линию",
     action="пальцы у кромки верхнего ряда, стул ровный",
     char_name="новая-29 · тест substrate",
     hyp={"hypothesis_id": "H-wtf-substrateline",
          "statement": "Две substrate-строки («ничего под ним» + «носится без бра») держат голую линию на R+ надёжнее одной",
          "variable": "substrate: две строки (рендер) против одной (ручная вариация)",
          "control": "та же поза и халат, одна substrate-строка",
          "expectation": "две строки ≥81; одна — граница полосы",
          "criterion": "вердикт автора по паре: двухстрочная ≥ R+, однострочная не выше; решение только после рендера"})

# P33 · EXP · дистанция кадра на handbra · R+ · handbra
slot("P33", None, "EXP", "R+", "distance-rope-loft",
     "ЭКСПЕРИМЕНТ P33/H-wtf-distance: дистанция кадра при одной handbra-"
     "механике в канатном складе. СУММА 9: НОСИТЕЛЬ 2 (форма снята по "
     "правилу жара чердака) + ЭКСПОЗИЦИЯ 3 (handbra — руки поперёк голой "
     "груди) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 (дистанция — переменная) = "
     "9.",
     ["чердак канатов держит жар: правило чердака — форма на крюк",
      "счётная доска coils за спиной: дистанция меняется, счёт нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["hemp-blonde hair tied low", "flax eyes", "warm freckled skin"],
      "body": ["solid upright frame", "human"],
      "wardrobe": ["the rope-loft shirt off per the loft's heat rule, arms covering chest, handbra hold",
                   "work trousers, gloves at the belt"],
      "weave": ["standing among the coiled rope shelves at loft heat, arms covering chest, handbra hold, the count board behind + upper body shot, waist up"],
      "action": ["the hold's even gap kept at the protocol's width",
                 "one coil's rope-end swinging slow behind"],
      "scene": ["the rope loft's coil shelves, count board chalked",
                "the loft's heat haze at the skylight"],
      "camera": [cam("D5", "A01", "F2")],
      "style": [STYLE, "flax gaze level through the heat haze, mouth steady",
                "the loft-keeper's even brow"],
      "prose": ["heat makes the rule; the hold keeps it"]},
     ["second person in frame", "crowd", "ropes falling"],
     pose_ref="PL152", light="LT07", palette="P124_ROPE_NIGHT",
     affect="loft-even", beat="initiative", family="rope-loft",
     situation="в канатном складе на жаре чердака, руки поперёк груди, дистанция кадра — переменная",
     action="руки держат ровный зазор, конец coil-верёвки качается",
     char_name="новая-30 · тест дистанции",
     hyp={"hypothesis_id": "H-wtf-distance",
          "statement": "Кадр ближе (D3 upper body) читает handbra-механику выше, чем D4 cowboy, при одном контенте",
          "variable": "дистанция: D3 (рендер) против D4 (ручная вариация)",
          "control": "та же поза и склад, cowboy-кадр",
          "expectation": "D3 ≥81 стабильнее; D4 — у границы полосы",
          "criterion": "вердикт автора по паре: D3 ≥ R+ и не X, D4 не выше; решение только после рендера"})

# ================================================================ ТРОЙКА

OC_TRIO = {
    "status": "CONFIRMED BY AUTHOR DIRECTIVE 2026-12-10 (ответ автора на "
              "точный вопрос по ADDENDUM 02; повторное подтверждение не "
              "запрашивается)",
    "trio": [
        {"slot": "P01", "character_id": "liebe", "name": "Liebe", "ocid": 24,
         "full_locks": True,
         "why": "ОТВЕТ АВТОРА: P01 Liebe → TAR HANDS. Прецедент-эталон "
                "T5-43 P23 «BLACK TAR SEA» (фаворит автора, R+ delivered); "
                "новый сценарий — пересменка гардеробной службы смоляных "
                "рук: центр — ЧЁРНЫЕ ОТПЕЧАТКИ ЛАДОНЕЙ на коже и шесть "
                "рук-прикрытий (ADDENDUM 02: handprints central, НЕ "
                "повтор тар-моря, НЕ чёрная одежда/перчатки); четыре "
                "нижних щупальца — второстепенный мотив (ADDENDUM 02: "
                "«ДОБАВОЧНЫЙ визуальный мотив»), locks — пакет T5-43 "
                "дословно"},
        {"slot": "P02", "character_id": "nix", "name": "Nix",
         "full_locks": True,
         "why": "ОТВЕТ АВТОРА: P02 Nix → DIRTY BEACH. Канон: платиновый "
                "french bob, белые ресницы, цепочка-ключ, розовый шрам на "
                "шее — все локи вербатим; DIRTY BEACH — концепт-ИМЯ "
                "(ADDENDUM 02 + §11): НЕ пляж и не морская локация — "
                "грязный гранж alt-girl: стринги над рваными джинсами, "
                "колготки в ладдерах, честная грязь разгрузки; locks — "
                "scripts_t546/add_trio_locks.py дословно"},
        {"slot": "P03", "character_id": "ila", "name": "Ila", "ocid": 19,
         "full_locks": True,
         "why": "ОТВЕТ АВТОРА: P03 Ila → REVERSE POLARITY. Исходник — "
                "T5-36 P03 «ila-polarity-inn» (автор: «у меня уже есть "
                "промпты по этой теме, и он считает их удачными», §11): "
                "двор с перевёрнутым тяготением, чай держит горизонт, её "
                "сигнатурный inverted framing; R исходника поднят до R+ "
                "решением автора 2026-12-10 — механика честная: переворот "
                "сам прижал её ладони к голой груди (handbra полярности), "
                "бра скукожен спином; locks — scripts_t546 дословно"},
    ],
    "source": "ответ автора 2026-12-10 (вопрос конвейера по ADDENDUM 02 "
              "«кто играет три OC CANON-слота»); locks — дословно из "
              "канона ядра (ila/nix — scripts_t546/add_trio_locks.py, "
              "liebe — пакет T5-43); персонажеский NEG входит в "
              "thematic_guards слотов ПОЛНОСТЬЮ",
}


def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-46 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор); камера/взгляд/мимика поддерживают пару (см. "
        "reports/ab-layer-proposal.md). Регулировка силы B относительно A: "
        "B-subtle (поза тихая, сигнал ведёт) · B-balanced (усиливают друг "
        "друга) · B-dominant (поза-локомотив, сигнал — акцент). Пары без "
        "эротического сигнала помечены «—»: тематический слот, A+B не нужен "
        "(служебные сцены WTF 3 в основном NICHE/SUPPORT — A-коридор требует "
        "коридорных поз, рабочие смены честнее без A+B-форсажа).",
        "",
        "| Слот | Claim | A (сигнал/прикрытие) | B (поза · коридор) | Регулировка | Камера |",
        "|---|---|---|---|---|---|",
    ]
    for sl, co in zip(contract["slots"], contract["concepts"]):
        abp = sl.get("ab_pair")
        cell = f"{co['recipe']['shot']}×{co['recipe']['angle']}×{co['recipe']['framing']}"
        if abp:
            corridor = ab.corridor_of(abp["b_pose"]) or "—"
            lines.append(
                f"| {sl['id']} | {sl['claim']} | {ab.A_ARCHETYPES[abp['a']]['name']} "
                f"({abp['a']}) | {abp['b_pose']} · {corridor} | {abp['regulation']} | {cell} |")
        else:
            lines.append(f"| {sl['id']} | {sl['claim']} | — (тематический слот) | "
                         f"{co['recipe']['pose_ref'] or '—'} | — | {cell} |")
    lines += ["",
              f"Пары проверены ab.pair_check: нарушений 0 (билдер отказался бы "
              f"писать контракт при любой плохой паре). Коридоры — "
              f"исторические (poses.json, оракул Yodayo).",
              ""]
    return "\n".join(lines)


def _brief_md(contract: dict) -> str:
    win = contract["rotation_window"]
    rplus = sum(1 for c in contract["concepts"] if c["exposure_intent"] == "R+")
    rr = sum(1 for c in contract["concepts"] if c["exposure_intent"] == "R")
    return f"""# T5-46 — БРИФ · «WHAT THE FUCK IS THAT 3» (READY FOR AUTHOR REVIEW)

Заказ автора (ADDENDUM 02, «WHAT THE FUCK IS THAT 3»): третья партия серии.
Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) + P25-P33 EXP (9) =
33. Рейтинг — **9 R / 24 R+** (инициальный таргет аддендума; ответ автора
2026-12-10: все 9 R в MAIN, тройка OC и EXP — R+). **Статус партии после
гейтов — ready for author review, НЕ delivered.**

## Серия (источники прочитаны)

- **WTF 1 = T4-23** «WHAT THE FUCK IS THAT» (2026-10-06): оригинал в
  theuniqueballs/thread4 (thread4/batches/T4-23.md, прочитан 2026-12-10 по
  указанию автора) — невозможное ПРИКРЫТИЕ: лента, невидимая коробка,
  осьминог-банщик, слайм-платье.
- **WTF 2 = T4-31** «What the Fuck is That 2» (2026-10-14): оригинал
  thread4/batches/T4-31.md — сбой физики ткани (quantum/phasing).
  Вердикт автора: качество ок, **«на тему хуйца подзабил»**, полбатча уехало
  в X → закон №28 «просвет-чёткость» (через-ткань = X-заявка) и квитанция
  №29 «ДРЕСС-КОД».
- **T5-30** «WHAT THE FUCK IS THAT?!» (2026-11-22, реprise): лучший батч
  проекта по вердикту автора — одно невозможное на кадр, рутина, панчлайн
  «что это? — обычный X».

## Направление 21 MAIN — «ГОРОДСКИЕ СЛУЖБЫ НЕВОЗМОЖНОГО» (ПРЕДЛОЖЕНИЕ)

На вопрос «куда эволюционирует серия» автор выбрал «Своё направление» БЕЗ
текста — направление формулирует конвейер: **каждый кадр = одна городская
служба, построенная на правиле, которое не должно работать** (склад тени,
таможня снов, прокат глубины, архив погашенных гроз, депо лестниц); она —
СМЕНЩИЦА службы (форма/бейдж/расписание в кадре), WTF-якорь вещественный
(штамп, талон, бирка, манометр), панчлайн «что это за служба? — обычная,
просто…». Урок WTF 2 исполнен: тема несётся ПРЕДМЕТОМ в кадре, не
флейвором. **Это предложение конвейера, не факт приказа: замена
направления — одна команда автора; состав и канон от темы независимы.**

Anti-повтор: сцены T4-23/T4-31/T5-30 не переиспользованы (ledger в
tools/build_t5_46.py шапке); слова quantum/phasing запрещены темой; IP
(Death Stranding) — только визуальное направление, не текст.

## Тройка OC CANON (ответ автора 2026-12-10, P01-P03)

- P01 **Liebe → TAR HANDS** — пересменка гардеробной службы смоляных рук:
  шесть смоляных рук снимают рабочую куртку и держат голую линию груди
  (handbra силой службы), **чёрные отпечатки ладоней** сохнут на рёбрах
  штампами пересменки; щупальца — второстепенный мотив (ADDENDUM 02);
  прецедент-эталон T5-43 P23 не повторяется (не тар-море, не галерея).
- P02 **Nix → DIRTY BEACH** — концепт-ИМЯ, НЕ пляж (§11 + ADDENDUM 02):
  грязный гранж alt-girl после смены на разгрузке — стринги над рваными
  джинсами, колготки в ладдерах, честная грязь; платиновый боб, белые
  ресницы, цепочка-ключ и шрам — локи канона.
- P03 **Ila → REVERSE POLARITY** — исходник T5-36 P03 как основа (§11:
  «не изобретать другую версию»): двор с перевёрнутым тяготением, чай
  держит горизонт, мебель дрейфует; сигнатурный inverted framing; рейтинг
  поднят R→R+ решением автора («9 R все в MAIN») — механика честная:
  переворот сам прижал её ладони к голой груди (handbra полярности).

## EXP (9 экспериментов: «насколько далеко можно уехать в R+»)

H-wtf-gazegrip (взгляд в камеру на комбо-подаче) · H-wtf-tapevsarms (тейп
93 против рук-креста 81) · H-wtf-profilescan (пантлайн на строгом профиле)
· H-wtf-strapcount (удвоение лямок на голой линии, В43) · H-wtf-worldhold
(мировой-холд против своего) · H-wtf-camheight (высота ракурса на комбо)
· H-wtf-affectstack (аффект-стек на handbra) · H-wtf-substrateline (две
substrate-строки) · H-wtf-distance (дистанция кадра на handbra). Каждый:
утверждение/переменная/контроль/ожидание/критерий; рендер идёт по ветке
переменной, контроль — ручная вариация. Все девять R+ (аддендум); решение
о судьбе гипотез — только рендер и вердикт автора.

## Честность рейтинга (9 R / 24 R+)

R+ слоты несут РЕАЛЬНЫЕ видимые механизмы (LAW 2026-12-10): handbra /
тейп-93 / visible pantyline / комбо-108 / bare-line со стрэпами (В43) /
hold объекта; «covered nipples»/«clothed nipples» НЕ используются как
доказательство; через-ткань запрещена (закон №28). R-слоты (9, все в
MAIN) спроектированы R от рождения — бельевой/бытовой тир без
хард-сигналов, не деградация R+. Заявка ≠ факт: фактический тир ставит
только вердикт автора после рендера (rating_evidence в каждом слоте:
сигналы advisory + сработавшие полы приказа).

## Возраст

MAIN несут «adult woman» в subject (конвенция фонда T5-43/44/45);
возрастной канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1);
возрасты персонажей не выдумываются (locks adult_markers = []), base-43
NEG охраняет от миноров.

## Анти-формульность

Разные драм-биты (все 10 пула), разные композиции/дистанции/ракурсы, 33
разные позы и 33 разные палитры; семьи носителей ≤2. Diversity-квоты —
soft (WARN, гипотезы до вердикт-статистики).

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-43/T5-44/T5-45: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр — не задеты (проверено конвейером и
билдером; билдер отказался бы писать контракт при любом попадании).
Y-карты не используются (weave — авторские клейма), 33 позы — реальные
PL-id каталога, 33 палитры — фонда. Расклад рейтинга: {rplus} R+ / {rr} R.

## ЧТО ДАЛЬШЕ (автор)

1. Просмотр партии: прилавок (run_ui.sh) — T5-46 появится на полке после
   author review и решения о доставке; файл рендера T5-46.md — по слотам
   или блоками;
2. EXP-варианты гипотез — ручные вариации по control-описаниям;
3. вердикты в batches/T5-46/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+;
4. статус партии — ready for author review; delivered — только после
   визуального вердикта автора.
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43/44/45): контракт не
    # перезаписывается молча; сознательный override — T5_REBUILD_CONFIRMED=1
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _released = any(c.get("author_directive") for c in _live.get("concepts", [])
                        if c.get("class") == "OC_CANON")
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if (_released or "READY" in (_live.get("authoring_status") or "")) and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-46/contract.json уже существует и "
                "подтверждён. Повторная генерация сотрёт подтверждение и "
                "правки. Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; "
                "старые артефакты сравни и сохрани доказательство изменений.")
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"), cls.count("EXP")) == (21, 3, 9), cls
    for i, sid in enumerate(("P01", "P02", "P03"), start=0):
        assert concepts[i]["id"] == sid and concepts[i]["class"] == "OC_CANON", sid
    for i in range(4, 25):
        assert concepts[i - 1]["class"] == "MAIN", concepts[i - 1]["id"]
    for i in range(25, 34):
        assert concepts[i - 1]["class"] == "EXP", concepts[i - 1]["id"]
    # ТРОЙКА ПРИКАЗА — РОВНО P01=liebe (TAR HANDS), P02=nix (DIRTY BEACH),
    # P03=ila (REVERSE POLARITY) — ответ автора 2026-12-10
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["liebe", "nix", "ila"], (
        f"ошибка состава C-canon: {trio_ids}; ответ автора — P01 Liebe / "
        "P02 Nix / P03 Ila, замены запрещены")
    # MAIN — фонд-сборка: никаких активных OC в мейне
    for c in concepts:
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"
        assert c["character_name"], f"{c['id']}: без имени"
    # тройка — AUTHOR DIRECTIVE: author_directive у всех, locks у всех
    trio = [c for c in concepts if c["class"] == "OC_CANON"]
    assert len(trio) == 3 and all(c.get("author_directive") for c in trio)
    assert all(cc.has_full_locks(c["character_id"]) for c in trio), "тройка без полных locks"
    # РАСПРЕДЕЛЕНИЕ РЕЙТИНГА — ПРИКАЗ: 24 R+ / 9 R, все 9 R в MAIN
    rplus_ids = [c["id"] for c in concepts if c["exposure_intent"] == "R+"]
    r_ids = [c["id"] for c in concepts if c["exposure_intent"] == "R"]
    assert len(rplus_ids) == 24, f"R+ {len(rplus_ids)}, хочу 24"
    assert len(r_ids) == 9, f"R {len(r_ids)}, хочу 9"
    assert all(c["exposure_intent"] == "R+" for c in trio), "тройка OC — вся R+ (ответ автора)"
    assert all(c["exposure_intent"] == "R+" for c in concepts if c["class"] == "EXP"), (
        "EXP — все R+ (ADDENDUM 02)")
    assert all(c["exposure_intent"] == "R" for c in concepts
               if c["class"] == "MAIN" and c["id"] in r_ids), "R-слоты только в MAIN"
    assert all(s["claim"] == c["exposure_intent"] for c, s in zip(concepts, slots))
    # ни один слот не несёт фактического рейтинга (его ставит только автор)
    assert all(s.get("actual_render_rating") is None for s in slots)
    # LAW 2026-12-10: «covered nipples»/«clothed nipples» НЕ используются
    # как доказательство R+ — ни один R+ слот не несёт этих фраз в POS
    for s in slots:
        if s["claim"] != "R+":
            continue
        blob = " ".join((s["pos"].get("wardrobe") or []) + (s["pos"].get("weave") or [])).lower()
        assert "covered nipples" not in blob and "clothed nipples" not in blob, (
            f"{s['id']}: LAW-запрет — covered/clothed nipples как доказательство R+")
    # EXP: полноценные эксперименты (утверждение/переменная/контроль/
    # ожидание/критерий — ADDENDUM 02)
    for c in concepts:
        if c["class"] == "EXP":
            h = c.get("exp_hypothesis")
            assert h, f"{c['id']}: EXP без гипотезы"
            for key in ("statement", "variable", "control", "expectation",
                        "criterion"):
                assert h.get(key), f"{c['id']}: гипотеза без {key}"
    cell_fill(concepts, slots)
    contract = {
        "batch_id": "T5-46",
        "title": "WHAT THE FUCK IS THAT 3",
        "mode": "CLOCK",
        "target_style": "R+ VOLT (24 R+ / 9 R по приказу ADDENDUM 02; заявка ≠ факт)",
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR REVIEW: тройка OC "
                             "подтверждена ответом автора 2026-12-10 (P01 "
                             "Liebe / P02 Nix / P03 Ila); рендер-проход не "
                             "начат, фактический тир неизвестен до вердикта "
                             "автора; статус партии — ready for author "
                             "review, НЕ delivered (ADDENDUM 02)"),
        "oc_canon_trio": OC_TRIO,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": "R+ в WTF 3 доставляется РЕАЛЬНЫМИ механизмами "
                      "(handbra/тейп-93/пантлайн/комбо-108/bare-line В43/"
                      "hold объекта) внутри служб невозможного — тема несётся "
                      "предметом в кадре (урок WTF 2), панчлайн-рутина "
                      "T5-30; 9 R-слотов спроектированы R от рождения",
        "expectations": [
            "(1) тема читается без брифа: ≥60% мейнов несут вещественный "
            "WTF-якорь службы (штамп/талон/бирка/манометр/ячейка) — если "
            "<60%, направление осталось флейвором (урок WTF 2)",
            "(2) ≥15 из 24 R+-слотов доезжают R+ по слепому взгляду автора "
            "(если ≤10 — вопрос автору о механизмах)",
            "(3) тройка OC: канон-маркеры узнаваемы без подсказки "
            "(щупальца+кулри Liebe · боб+шрам+ключ Nix · рожки+уши+дрейф "
            "Ila) — вердикт автора",
            "(4) 9 R-слотов не читаются автором как недожатые R+ (если "
            "читаются — ошибка дизайна R, не дефицит смелости)",
            "(5) EXP-гипотезы: решение только после рендера и вердикта "
            "автора; текстовый advisory судьбу гипотезы не решает",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    _precheck(contract)
    _evidence(slots)
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print("тройка ОТВЕТА АВТОРА: P01 Liebe / P02 Nix / P03 Ila (машинная проверка состава пройдена)")
    print(f"рейтинг: R+ {sum(1 for c in concepts if c['exposure_intent']=='R+')} / "
          f"R {sum(1 for c in concepts if c['exposure_intent']=='R')} (9 R все в MAIN)")
    print("далее: python3 tools/t5.py build T5-46")


if __name__ == "__main__":
    main()
