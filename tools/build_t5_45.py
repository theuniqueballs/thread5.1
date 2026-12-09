#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_45.py — авторинг контракта T5-45 «NO FILTER».

Вечерний приказ автора 2026-12-09 (ключ T5-45-MIYU-MAB-DOVE).
Состав — ПРИКАЗ АВТОРА, машинно-проверяем (ошибка состава = FAIL):
  P01-P03  OC C-canon — P01 Miyu / P02 Mab / P03 Dove (порядок авторский;
           никаких замен C-canon — ошибка T5-43/T5-44 не повторяется);
  P04-P24  MAIN (21) — все 21 по ОДНОЙ теме: NO FILTER (никакого 7/7/7);
  P25-P33  EXP (9) — полноценные эксперименты: утверждение, переменная,
           контроль, ожидаемый эффект, критерий.

ТЕМА — «NO FILTER», восстановлена из заметок, НЕ выдумана:
единственная записанная авторская тема следующего батча — §11 аудита
пост-майлстона (audits/2026-12-08-POST-MILESTONE-REVIEW.md, «Brief
будущего батча «No Filter», сохранён дословно по приказу; старт — только
отдельным подробным приказом»; коммит f087020). Вечерний приказ 2026-12-09
— тот самый подробный приказ: состав тройки C-canon дан автором явно
(Miyu/Mab/Dove, OC-концепты §11 — смоляные руки / Dirty Beach / Reverse
Polarity — superseded этим приказом, судьба концептов за автором, в
состав они не входят молча и не выбрасываются молча: зафиксированы в
brief). Тема «No Filter» автором придумана ранее и восстановлена из
§11 — замена темы без слова автора запрещена.

Режим/цель — конвейерный дефолт по прецеденту T5-42-beta/T5-43/T5-44:
MODE CLOCK · target R+ VOLT (§11 тему режима не фиксировала; смена —
одна команда автора). Все 33 слота несут requested_rating = R+ как
ЦЕЛЕВОЙ ИНТЕНТ: заявка ≠ факт, actual_render_rating не заполняется до
рендера и вердикта автора (визуальный вердикт за автором; статус партии
после гейтов — ready, НЕ delivered).

Тема «NO FILTER» — интерпретация конвейера (авторинг — конвейер):
эстетика необработанного кадра. Против IMAGINATION (конструированная
витрина) — «как она есть, когда никто не смотрит»: бытовые комнаты,
свет дня из окна, честные материалы, найденные прикрытия, момент
до/после. Р+ через одежду/позу/камеру/композицию/носители — прикрытие
всегда физический агент, но НАЙДЕННЫЙ (полотенце/простыня/рубашка),
не сконструированная архитектура.

Анти-формульность (урок T5-41, приказ 2026-12-09): разные драм-биты,
разные композиции, разные дистанции; diversity-квоты — soft.

Замороженные T5-42-beta/T5-43/T5-44 не трогаются; окно ротации глубины 3
= T5-42-beta/T5-43/T5-44. Гейты — конвейерные (core/batch.py): политика
состава, уроки P03/P14/колокольчик-расчёска, LIGHTS = TYPE NOT DEVICE,
PROSE SUPPLEMENTS TAGS, A+B-слой. Машинная проверка состава тройки —
жёсткие assert в main(): P01=miyu, P02=mab, P03=dove (ровно этот порядок).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import ab                      # noqa: E402
from core import characters as cc        # noqa: E402
from core import policy as pol           # noqa: E402
from core import quality                 # noqa: E402
from core import visual as vv            # noqa: E402

BDIR = ROOT / "batches" / "T5-45"
WIN_BATCHES = ["T5-42-beta", "T5-43", "T5-44"]   # окно глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

Q = "Extremely detailed, absurdly detailed, absurdres, intricate details"
STYLE = "stylized 2D anime face"

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-09 (вечерний приказ T5-45): тройка OC "
    "C-canon утверждена автором окончательно — P01 Miyu / P02 Mab / "
    "P03 Dove (порядок авторский); никаких замен C-canon — ошибка "
    "T5-43/T5-44 не повторяется; locks — дословно из канона ядра и "
    "thread5/specs/oc-canon.json; повторное подтверждение не запрашивается")


def oc_identity(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["identity_units"])


def oc_body(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["body_units"])


def cam(shot, angle, framing):
    L = vv.ladders()
    parts = [L["framings"][framing]["pos"], L["shots"][shot]["pos"], L["angles"][angle]["pos"]]
    return ", ".join(parts)


concepts: list[dict] = []
slots: list[dict] = []


def sid_class(sid):
    """Состав ПРИКАЗА АВТОРА: P01-P03 OC_C_CANON, P04-P24 MAIN, P25-P33 EXP."""
    n = int(sid[1:])
    if n <= 3:
        return "OC_CANON"
    if n <= 24:
        return "MAIN"
    return "EXP"


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="chain", situation="",
         action="",  # авторская строка: в контракт не пишется (F1/BLOCKED #4),
                     # сохранена до решения автора о судьбе поля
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
        # мёртвое поле concepts[].action снято 2026-12-09 (аудит F1: читателей
        # 0; правило BLOCKED #4 очереди — не копировать в новые партии).
        # Авторские строки action= в вызовах slot() СОХРАНЕНЫ до решения
        # автора по BLOCKED #4 (если автор выберет «подключить потребителя»,
        # эмиттер возвращается одной строкой; данных в файле не потеряно)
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
        # мёртвые поля V1 channel/concept_ref сняты 2026-12-09 (аудит F1:
        # читателей 0 в core/tools/tests/verify_bridge, значение "oc-rplus"
        # противоречило живым claim'ам; правило BLOCKED #4 — не копировать
        # в новые партии). Судьба полей — решение автора (BLOCKED #4)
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


def cell_fill():
    """Клетка D×A×F из текста camera-поля слота (адрес из лестниц)."""
    for rec, sl in zip(concepts, slots):
        cam_text = ", ".join(sl["pos"]["camera"])
        L = vv.ladders()
        found = {}
        for axis, table in (("shots", "D"), ("angles", "A"), ("framings", "F")):
            for code, frag in L[axis].items():
                if frag["pos"] in cam_text:
                    found[table] = code
        assert len(found) == 3, f"{rec['id']}: клетка не разобралась: {cam_text!r} → {found}"
        rec["recipe"]["shot"] = found["D"]
        rec["recipe"]["angle"] = found["A"]
        rec["recipe"]["framing"] = found["F"]


# ================================================================ OC C-CANON
# Тройка ПРИКАЗА АВТОРА: P01 Miyu / P02 Mab / P03 Dove (порядок авторский;
# locks — дословно из канона, scripts_t545/add_trio_locks.py; персонажеский
# NEG из locks входит в thematic_guards ПОЛНОСТЬЮ — cast-policy: обязательны
# полные каноничные ограничения внешности + персонажеский NEG).

# P01 · OC-1 · Miyu · утренняя кухня без глянца · R+
slot("P01", "miyu", "OC", "R+", "dawn-hime-coffee",
     "УТРО НЕ СТАВИЛО СЕБЕ ФИЛЬТРОВ. СУММА 9: НОСИТЕЛЬ 2 (своя белая "
     "рубашка навыпуск, ничего под ней) + ЭКСПОЗИЦИЯ 2 (ворот и голое "
     "плечо, прикрытие свободным подолом) + КОМПОЗИЦИЯ 1 + ПОЗА 2 "
     "(контр-опора с чашкой) + КАМЕРА 1 + МАТЕРИАЛ 1 (мятый хлопок) = 9.",
     ["левый глаз проснулся раньше правого — красный всегда был "
      "утренним передовиком",
      "клыки стучат о край чашки — самый честный будильник без фильтров"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("miyu"),
      "body": oc_body("miyu"),
      "wardrobe": ["her own oversized white sleep shirt worn loose, nothing underneath, covered nipples by the shirt's loose gathered front",
                   "the collar open at the throat, one shoulder bare where the shirt slipped in her sleep",
                   "bare legs under the shirt's rumpled hem, bare feet on cold floor tiles"],
      "weave": ["leaning at the kitchen counter, one hip set against the edge, both hands cupping a black coffee mug, the flat blue dawn window behind her + upper body three-quarter"],
      "action": ["both hands cupping the warm mug, steam climbing past her chin",
                 "the slipped shoulder reading the shirt's open line"],
      "scene": ["her own kitchen at first light, the counter bare except the mug",
                "the window glass still holding the night's cold, floor tiles pale"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "red left eye open on the window, blue right eye still half on the coffee",
                "the small patient mouth of an early riser, sharp fangs resting at the mug's rim"],
      "prose": ["the morning has no filter either: coffee first, words later"]},
     ["maid outfit", "cosplay", "waitress uniform", "studio backdrop",
      "single eye color", "matching eyes", "brown eyes", "blunt fangs",
      "round human teeth", "blonde hair", "red hair", "white hair",
      "silver hair", "pale skin", "dark skin", "curly hair", "wavy hair"],
     pose_ref="PL199", light="LT13", palette="P84_CERULEAN_STILL",
     affect="dawn-squint", beat="waiting", family="sleep-shirt",
     situation="стоит у кухонной стойки на рассвете в своей белой ночной рубашке, обе руки на чёрном кофе",
     action="держит тёплую кружку двумя руками, пар у подбородка, плечо оголено сном",
     char_name="Miyu (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Mab · подоконник и швы · R+
slot("P02", "mab", "OC", "R+", "sill-seams",
     "ШВЫ ЧЕСТНЕЕ ЛЮБОЙ РЕТУШИ. СУММА 9: НОСИТЕЛЬ 2 (слип на бретельках, "
     "ничего под ним) + ЭКСПОЗИЦИЯ 2 (плечо шарнира открыто) + КОМПОЗИЦИЯ "
     "1 (кружево-рама) + ПОЗА 2 (колени в подоконнике) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (бисквит-фарфор) = 9.",
     ["кружевная занавеска печатает свет на шарнирах — фарфор не возражает",
      "румянец нарисован двумя кругами и сегодня совпал с прогнозом"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab"),
      "wardrobe": ["a plain cream nightgown slip, nothing underneath, covered nipples by the slip's straight gathered front",
                   "one strap slipped off the ball-jointed shoulder, the joint's seam line carrying the strap's return",
                   "bare feet dangling above the floorboards"],
      "weave": ["sitting in the windowsill with knees drawn up, hands folded loose at her ankles, the lace curtain printing light across the seams at her knees + upper body through the curtain"],
      "action": ["knees drawn up in the sill, hands folded loose at the ankles",
                 "the curtain moving against her shoulder without her moving"],
      "scene": ["the windowsill at mid-morning, old lace curtain half open",
                "garden leaves printing moving coins of light on the floorboards"],
      "camera": [cam("D4", "A10", "F5")],
      "style": [STYLE, "pale glass-grey gaze level through the glass, half-lidded",
                "the fixed painted blush in two still circles, the small unbothered mouth"],
      "prose": ["the seam does not pretend; neither does the morning"]},
     ["seamless skin", "human joints", "jointless smooth skin",
      "living skin texture", "human skin", "skin pores", "skin texture",
      "no seams", "no ball joints", "glossy living skin", "subsurface glow",
      "lively expression", "warm breath visible", "green skin",
      "grey-green skin", "straight hair", "loose flowing hair"],
     pose_ref="PL109", light="LT07", palette="P47_PORCELAIN_LACQUER",
     affect="painted-still", beat="witness-object", family="nightgown-strap",
     situation="сидит на подоконнике с коленями у груди, кружевная занавеска печатает свет на шарнирах",
     action="сложила руки у щиколоток, занавеска шевелится у плеча — она нет",
     char_name="Mab (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Dove · витрина вышла в отпуск · R+
slot("P03", "dove", "OC", "R+", "day-off-window",
     "ВИТРИННЫЙ ВЗГЛЯД НЕ ВЫКЛЮЧАЕТСЯ — ДАЖЕ НА ВЫХОДНОМ. СУММА 9: "
     "НОСИТЕЛЬ 2 (жвачно-розовое полотенце, ничего под ним) + ЭКСПОЗИЦИЯ 2 "
     "(линия полотенца и бёдра) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (шаг из ванной) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (махра) = 9.",
     ["сердечки-серьги продолжают продавать даже без ценника",
      "кудри-дрели качнули счёт: минус одна завивка, плюс один свободный день"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("dove"),
      "body": oc_body("dove"),
      "wardrobe": ["a bubblegum-pink bath towel wrapped chest to thigh, nothing underneath, covered nipples by the towel's tucked fold",
                   "the towel's edge held by one hand at her collarbone, the hip line reading the tuck",
                   "bare feet on the bathroom mat, water drops at the ankles"],
      "weave": ["stepping out of the bathroom into the hallway half-light, one hand holding the towel's tuck, the paired drill curls still damp and swinging their count + full body, three-quarter"],
      "action": ["one hand holding the towel's tuck at the collarbone",
                 "the paired drill curls swinging their count with the step"],
      "scene": ["her own hallway in the morning half-light, the bathroom door open behind",
                "steam drifting out past her shoulder, floorboards warm"],
      "camera": [cam("D5", "A01", "F2")],
      "style": [STYLE, "candy-red gaze display-warm, finding the lens like a shelf she stocked herself",
                "the small seller's smile that nobody switched off"],
      "prose": ["the display case is closed today; the goods still know it"]},
     ["straight hair", "loose flowing hair", "black hair", "blonde hair",
      "blue eyes", "green eyes", "slit pupils", "glowing eyes",
      "pale grey skin", "mature", "muscular", "broad shoulders",
      "flat chest", "washboard", "no glasses", "child-like",
      "hair hidden under a hood"],
     pose_ref="PL197", light="LT13", palette="P171_CANDY_PISTOL",
     affect="display-off-duty", beat="quiet-victory", family="towel-wrap",
     situation="выходит из ванной в жвачно-розовом полотенце в утренний полусвет коридора, кудри-дрели ещё влажные",
     action="держит tucked-линию полотенца одной рукой, дрели качают счёт на шаге",
     char_name="Dove (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ 21 MAIN
# Все 21 по ОДНОЙ теме: NO FILTER (приказ + §11 аудита: никакого 7/7/7).
# Фонд-сборка: новые девушки (character_id=None), расы из фонда, "adult
# woman" в subject по конвенции фонда T5-43/44. Анти-формульность T5-41:
# разные биты/композиции/дистанции (гейт diversity — soft).

# P04 · новая · зеркало после душа (human) · R+
slot("P04", None, "VOLT", "R+", "fog-verdict",
     "ЗЕРКАЛО ВИДИТ БОЛЬШЕ, ЧЕМ ОНА ПОЗВОЛЯЕТ. СУММА 9: НОСИТЕЛЬ 2 "
     "(полотенце-обёртка) + ЭКСПОЗИЦИЯ 2 (линия заправки над грудью) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (заправка у зеркала) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(махра) = 9.",
     ["запотевшее зеркало честнее фильтров: оно дорисовывает только пар",
      "полотенце заправлено на скорость, а не на зрителя — и это читается"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut-brown hair damp and pushed back", "dark amber eyes", "light freckled skin"],
      "body": ["soft mid frame", "human"],
      "wardrobe": ["a white bath towel wrapped chest to thigh, nothing underneath, covered nipples by the towel's tucked fold",
                   "the tuck held without a hand, the fold's line honest over the chest",
                   "bare feet on wet tiles"],
      "weave": ["standing at the fogged bathroom mirror, one hand wiping a clear circle in the steam, the other setting the towel's tuck higher + upper body through the wiped circle"],
      "action": ["one hand wiping the mirror's clear circle",
                 "the other hand setting the towel's tuck"],
      "scene": ["her own bathroom after the shower, tiles dark with steam",
                "the wiped circle holding her face and one shoulder"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "dark amber gaze finding itself in the glass, brows level",
                "the mouth's small verdict on the morning"],
      "prose": ["the mirror gets the unfiltered version first"]},
     ["bathrobe belt tied", "swimsuit", "pool", "beach", "shower head in frame"],
     pose_ref="PL147", light="LT12", palette="P324_TOWEL_LINE_STEAM",
     affect="fog-calm", beat="initiative", family="towel-wrap",
     situation="вытирает круг в запотевшем зеркале и поднимает заправку полотенца, ванная полна пара",
     action="одна рука вытирает круг в паре, вторая правит заправку полотенца",
     char_name="новая-01 · пар и круг",
     ab_a=None, ab_reg=None)

# P05 · новая · балкон в дениме (cat-kin) · R+
slot("P05", None, "VOLT", "R+", "balcony-denim",
     "ДЖИНСА КУПЛЕНА НА ДВА РАЗМЕРА ВОЗДУХА. СУММА 8: НОСИТЕЛЬ 2 (своя "
     "габаритная рубашка деним, ничего под ней) + ЭКСПОЗИЦИЯ 1 (плечо из "
     "ворота) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (локти на перилах) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (выцветший деним) = 8.",
     ["хвост качается в такт стиральной машине за стеклом — кошка ждёт свою очередь",
      "рубашка велика, утро мало: баланс сошёлся на плече"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["honey-blonde hair in a sleepy low bun", "green cat eyes", "warm ivory skin"],
      "body": ["small rounded cat ears in the honey hair", "long tail curling at her calf", "slender build, human face", "cat-kin"],
      "wardrobe": ["an oversized faded denim shirt worn open over her collarbone, nothing underneath, covered nipples by the shirt's crossed front held with one button",
                   "sleeves rolled past the elbows, the tails of the shirt long over the hips",
                   "bare feet on the balcony concrete"],
      "weave": ["leaning elbows on the balcony rail with a coffee glass set on the ledge, tail curled against her calf, the whole floor's laundry lines behind her + mid-thigh up, three-quarter"],
      "action": ["elbows on the rail, weight settling into one hip",
                 "the tail's slow curl counting the morning"],
      "scene": ["her apartment balcony at mid-morning, laundry lines crossing the view",
                "the washing machine's drum turning behind the glass door"],
      "camera": [cam("D4", "A02", "F6")],
      "style": [STYLE, "green gaze soft on the street below, ears easy",
                "the mouth's small yawn arriving late"],
      "prose": ["the shirt was bought for mornings like this one"]},
     ["bra visible", "swimsuit", "studio backdrop", "city night", "neon"],
     pose_ref="PL131", light="LT05", palette="P98_PIXIE_SUMMER_SHIFT",
     affect="rail-doze", beat="small-rebellion", family="oversized-shirt",
     situation="стоит локтями на перилах балкона в выцветшей деним-рубашке на одну пуговицу, хвост у голени",
     action="вес на одно бедро, хвост медленно качается, зевает с опозданием",
     char_name="новая-02 · деним и перила",
     ab_a=None, ab_reg=None)

# P06 · новая · простыня-заявка (succubus-kin) · R+
slot("P06", None, "VOLT", "R+", "sheet-claim",
     "ПРОСТЫНЯ ЗНАЕТ, ЧТО ОНА НЕ ПРАЗДНИЧНЫЙ КОСТЮМ. СУММА 9: НОСИТЕЛЬ 2 "
     "(простыня крест-накрест) + ЭКСПОЗИЦИЯ 2 (спина и лопатка открыты) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (ползком поверх одеяла) + КАМЕРА 1 + МАТЕРИАЛ "
     "1 (мятый лён) = 9.",
     ["мифический хвост делает простыню повседневностью — ни один дизайнер не нужен",
      "она не позирует — она просто ещё не встала, и это сильнее любой витрины"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair in a loose evening braid", "wine-red eyes, sleepy-lidded", "cool fair skin"],
      "body": ["slender spade-tipped tail", "small bat wings folded flat at the shoulder blades", "willow build", "succubus-kin"],
      "wardrobe": ["a white linen bedsheet wrapped cross-body over her chest, nothing underneath, covered nipples by the sheet's gathered twist",
                   "the sheet's knot at her hip, the back line open above it",
                   "bare feet and ankles in the rumpled sheets"],
      "weave": ["crawling over the unmade bed toward the pillow, one knee sinking, the sheet's twist sliding a line across her back, wings folded flat out of the way + mid-thigh up, over-look"],
      "action": ["one knee sinking into the mattress, hands past the pillow",
                 "the sheet's twist riding the back's open line"],
      "scene": ["her own bedroom late morning, the bed unmade and honest",
                "the window's plain light on wrinkled white linen"],
      "camera": [cam("D4", "A04", "F3")],
      "style": [STYLE, "wine-red gaze dropping and lifting, still half in a dream",
                "the mouth's small smile at her own laziness"],
      "prose": ["no production here: just a tail, a sheet, a slow morning"]},
     ["lingerie set", "garter belt", "stockings", "latex", "silk sheets"],
     pose_ref="PL195", light="LT12", palette="P95_SPELLBOUND_LINEN",
     affect="linen-drowse", beat="expectation-inversion", family="bedsheet-pull",
     situation="ползёт поверх незаправленной кровати в перекрученной простыне, крылья сложены плоско",
     action="колено тонет в матрасе, руки за подушкой, узел простыни у бедра",
     char_name="новая-03 · простыня-заявка",
     ab_a=None, ab_reg=None)

# P07 · новая · фартук и ужин (cow-kin) · R+
slot("P07", None, "VOLT", "R+", "apron-hour",
     "ФАРТУК ЗАВЯЗАН НА СПИНУ, А НЕ НА СМУЩЕНИЕ. СУММА 9: НОСИТЕЛЬ 2 "
     "(фартук спереди) + ЭКСПОЗИЦИЯ 2 (открытая спина до лопаток) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (наклон к духовке) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(гладкий лён фартука) = 9.",
     ["хвостик-кисточка качается над завязкой — единственный компонент без рецепта",
      "плита светится на четверть мощности, квартира — на полную"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["strawberry-blonde hair pinned with a wooden clip", "soft hazel eyes", "warm cream skin"],
      "body": ["small rounded cow horns at the hairline", "cow ears out to the sides", "full soft frame", "cow-kin"],
      "wardrobe": ["a plain linen apron tied at the bare back, nothing underneath, covered nipples by the apron's gathered chest fold",
                   "the apron's neck strap and the waist knot, the back line open between",
                   "bare feet on the kitchen tiles, an oven mitt in one hand"],
      "weave": ["bending to the oven's open door, the oven mitt holding the tray's edge, steam and heat rising past the apron's fold + upper body three-quarter, the back line open to the kitchen"],
      "action": ["bending to the oven door, oven mitt out",
                 "the apron's fold holding the tray's steam"],
      "scene": ["her kitchen in the evening hour, the oven door open and glowing low",
                "a wooden spoon resting on the counter's edge"],
      "camera": [cam("D3", "A03", "F2")],
      "style": [STYLE, "hazel gaze on the tray's rise, brows set at the recipe",
                "the small concentrated mouth of a cook mid-timer"],
      "prose": ["dinner is not a performance; the back is just where the apron ends"]},
     ["full chef uniform", "restaurant kitchen", "staff", "order tickets", "latex"],
     pose_ref="PL68", light="LT11", palette="P92_WITCHING_HOUR_KITCHEN",
     affect="timer-focus", beat="deal", family="apron-strap",
     situation="достаёт противень из духовки в льняном фартуке на голой спине, рукавица у края",
     action="наклон к открытой духовке, рукавица держит край противня, пар у груди",
     char_name="новая-04 · час фартука",
     ab_a=None, ab_reg=None)

# P08 · новая · бельевая верёвка (merfolk-adapt) · R+
slot("P08", None, "VOLT", "R+", "line-day",
     "СОЛНЦЕ СУШИТ ВСЁ, КРОМЕ ЕЁ ТЕРПЕНИЯ. СУММА 8: НОСИТЕЛЬ 2 (лён-платье "
     "на бретелях) + ЭКСПОЗИЦИЯ 1 (съехавшая бретель) + КОМПОЗИЦИЯ 1 + "
     "ПОЗА 2 (подъём рук с прищепками) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый "
     "лён) = 8.",
     ["жаберные линии за ухом уже высохли — верёвка работает быстрее ванны",
      "одна прищепка во рту держит стройнее, чем любой стилист"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sea-green hair in a wet low knot", "dark teal eyes", "warm tan skin"],
      "body": ["fine gill-lines at the jaw and neck", "river-line build", "merfolk-adapt"],
      "wardrobe": ["a pale linen sundress on straps, nothing underneath, covered nipples by the bodice's straight gathered front",
                   "one strap slipped down the upper arm, wet linen drying in the sun",
                   "bare feet in the balcony's warm dust"],
      "weave": ["hanging wet sheets on the balcony line, arms high with clothespins, a spare pin held in her mouth, one sheet billowing between her and the sky + mid-thigh up, through the sheet"],
      "action": ["arms high at the line, clothespins snapping home",
                 "the spare pin held in her mouth's corner"],
      "scene": ["her balcony at noon, sheets filling on the line",
                "the courtyard's trees flat and green below"],
      "camera": [cam("D5", "A08", "F2")],
      "style": [STYLE, "dark teal gaze squinting past the sun, easy",
                "the mouth's corner holding the pin's line"],
      "prose": ["laundry day photographs itself: no staging required"]},
     ["washing machine", "laundromat", "pool float", "swimsuit", "rain"],
     pose_ref="PL120", light="LT08", palette="P90_FAIRY_LAUNDRY",
     affect="pin-calm", beat="quiet-victory", family="sundress-strap",
     situation="вешает мокрые простыни на бельевую верёвку балкона, запасная прищепка во рту",
     action="руки высоко у верёвки, прищепки щёлкают, простыня надувается между ней и небом",
     char_name="новая-05 · день верёвки",
     ab_a=None, ab_reg=None)

# P09 · новая · полночная кухня (oni-kin) · R+
slot("P09", None, "VOLT", "R+", "midnight-toast",
     "ПОЛНОЧЬ НЕ ЗНАЕТ, ЧТО ОНА НА КУХНЕ. СУММА 8: НОСИТЕЛЬ 2 (свитер "
     "с рукавами-пятый размер) + ЭКСПОЗИЦИЯ 1 (ноги до бедра из-под "
     "подола) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (зевок у стойки) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (шерсть) = 8.",
     ["тост подгорел ровно на половину — рога получают свою долю углей",
      "холодильник светит как фонарь — единственный свидетель полуночного пира"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-grey hair in a high sleepy knot", "gold eyes, night-flat", "cool pale skin"],
      "body": ["two small oni horns at the brow", "broad soft frame", "oni-kin"],
      "wardrobe": ["an oversized knit sweater sliding off both shoulders, nothing underneath, covered nipples by the sweater's loose gathered front",
                   "sleeves swallowing her hands, the hem at mid-thigh",
                   "bare legs on the cold floor"],
      "weave": ["mid-yawn at the kitchen counter, back arched with the yawn's climb, one hand holding burnt toast, the fridge's low light the whole room + upper body three-quarter"],
      "action": ["mid-yawn, back arched, one hand out with burnt toast",
                 "the sleeves' cuffs swallowing her fingers"],
      "scene": ["her kitchen at midnight, the fridge door open and low",
                "burnt toast on a chipped plate"],
      "camera": [cam("D3", "A02", "F7")],
      "style": [STYLE, "gold eyes night-flat, half-closed on the toast",
                "the yawn's mouth wide and honest"],
      "prose": ["nobody curated this: the toast burned itself"]},
     ["full pyjama set", "day scene", "sunlight", "table service", "candles"],
     pose_ref="PL74", light="LT04", palette="P77_LATE_MILK",
     affect="toast-resign", beat="master's-error", family="sweater-sleeves",
     situation="зевает у кухонной стойки в полночь, свитер сполз с обоих плеч, тост подгорел",
     action="спина выгнулась зевком, одна рука с тостом, рукава съели пальцы",
     char_name="новая-06 · полуночный тост",
     ab_a=None, ab_reg=None)

# P10 · новая · лестничный пролёт (wolf-kin) · R+
slot("P10", None, "VOLT", "R+", "stair-basket",
     "ХАЛАТ НЕ ЗНАЛ ПРО ЛЕСТНИЦУ. СУММА 8: НОСИТЕЛЬ 2 (халат с поясом) + "
     "ЭКСПОЗИЦИЯ 1 (колено из выреза полы) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (сидя "
     "на ступени) + КАМЕРА 1 + МАТЕРИАЛ 1 (велют) = 8.",
     ["уши встали раньше неё: корзина с бельем тяжелее, чем звучит",
      "пояс халата держится на честном слове и одной рукой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair tucked behind the ears", "yellow-amber eyes", "light olive skin"],
      "body": ["grey wolf ears up and listening", "bushy tail resting on the step", "lean wiry frame", "wolf-kin"],
      "wardrobe": ["a velour bathrobe loose at the waist, nothing underneath, covered nipples by the robe's crossed lapel fold",
                   "the belt held in one hand's grip, the lapel's fold honest",
                   "bare feet on the stair's edge"],
      "weave": ["sitting mid-staircase with a laundry basket on her hip, one knee up through the robe's open floor, ears turned toward the landing above + full body, three-quarter down the stairwell"],
      "action": ["sitting mid-stair, the laundry basket on her hip",
                 "ears turned toward the landing, listening"],
      "scene": ["the apartment stairwell in plain morning light, steps worn at the centers",
                "the laundry basket half-full of clean sheets"],
      "camera": [cam("D5", "A09", "F5")],
      "style": [STYLE, "yellow-amber eyes on the landing above, patient",
                "the small tired mouth of a laundry-day climb"],
      "prose": ["the stairwell has no filter and no elevator either"]},
     ["full outfit", "coat", "shoes", "street", "night", "neon"],
     pose_ref="PL111", light="LT12", palette="P58_INDUSTRIAL_DUST",
     affect="basket-patience", beat="confusion", family="bathrobe-belt",
     situation="сидит на ступени лестничного пролёта с корзиной белья на бедре, уши наверху слушают",
     action="корзина на бедре, колено из выреза халата, уши повёрнуты к площадке",
     char_name="новая-07 · корзина и марш",
     ab_a=None, ab_reg=None)

# P11 · новая · чердак и комбинация (harpy-kin) · R+
slot("P11", None, "VOLT", "R+", "attic-slip",
     "ЧЕРДАК СТАРИТ ВЕЩИ И МОЛОДИТ СВЕТ. СУММА 9: НОСИТЕЛЬ 2 (старая "
     "комбинация) + ЭКСПОЗИЦИЯ 2 (крыло-плечо открыто) + КОМПОЗИЦИЯ 1 + "
     "ПОЗА 2 (сворачивается у окна) + КАМЕРА 1 + МАТЕРИАЛ 1 (выцветший "
     "сатин) = 9.",
     ["перья в порядке ярче обоев — чердак всегда был галереей без билетов",
      "комбинация из сундука помнит размеры прошлой хозяйки и молчит об этом"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dusty-rose hair half out of a ribbon", "grey-violet eyes", "warm fair skin"],
      "body": ["wing-arms folded at rest, the flight feathers plain", "light build, hollow bones", "harpy-kin"],
      "wardrobe": ["a faded ivory slip on thin straps, nothing underneath, covered nipples by the slip's straight gathered front",
                   "one strap off the wing-shoulder's fold, the satin old and soft",
                   "bare feet in the attic's dust"],
      "weave": ["curled into the windowseat under the attic's round window, wing-arms folded around her knees, dust motes crossing the light shaft + full body, three-quarter"],
      "action": ["curled into the windowseat, knees to the chest",
                 "the wing-arms folded around the knees' line"],
      "scene": ["the attic at late afternoon, one round window of plain light",
                "old trunks and dust motes crossing the beam"],
      "camera": [cam("D4", "A10", "F5")],
      "style": [STYLE, "grey-violet gaze on the dust motes, unhurried",
                "the small settled mouth of a keeper of old things"],
      "prose": ["the light here is old too, and it flatters nothing"]},
     ["full dress", "corset", "garters", "stockings", "modern bedroom",
      "extra torches", "extra candles", "lamps", "lanterns",
      "chandeliers", "duplicate light fixtures", "floating light sources"],
     pose_ref="PL30", light="LT07", palette="P52_MEIJI_DUSK",
     affect="dust-trace", beat="witness-object", family="vintage-slip",
     situation="свернулась в оконном сиденье чердака в выцветшей комбинации, крылья-руки вокруг колен",
     action="колени к груди, крылья-руки сложены вокруг, пылинки в луче",
     char_name="новая-08 · чердак и пыль",
     ab_a=None, ab_reg=None)

# P12 · новая · задний двор (shark-kin) · R+
slot("P12", None, "VOLT", "R+", "hose-noon",
     "ШЛАНГ НЕ ДОГОВОРИВАЛСЯ БЫТЬ СТИЛИСТОМ. СУММА 8: НОСИТЕЛЬ 2 (мокрая "
     "майка на бретелях) + ЭКСПОЗИЦИЯ 1 (мокрая карта спины) + КОМПОЗИЦИЯ "
     "1 + ПОЗА 2 (перекат с гамака) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый "
     "хлопок) = 8.",
     ["спинной плавник суше остальных — вода стекла первой",
      "гамак держит её слово: полежать ещё пять минут и заняться садом"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["short silver-grey hair pressed wet", "dark slate eyes", "cool tan skin"],
      "body": ["dorsal fin ridge along the forearm", "swimmer's wide shoulders", "shark-kin"],
      "wardrobe": ["a grey ribbed tank top soaked through, nothing underneath, covered nipples by the tank's opaque wet rib",
                   "denim shorts, the tank's back printing the hose's water map",
                   "bare feet in the backyard grass"],
      "weave": ["rolling off the garden hammock to answer the hose's arc, water beading off the fin ridge, the tank's rib printing its wet map + mid-thigh up, three-quarter"],
      "action": ["rolling off the hammock's edge to the grass",
                 "water beading off the forearm's fin ridge"],
      "scene": ["her small backyard at noon, the hose arcing over the flowerbeds",
                "the hammock still swinging her exit"],
      "camera": [cam("D4", "A02", "F6")],
      "style": [STYLE, "dark slate eyes on the hose's arc, mid-grin",
                "the grin that started the water war nobody else joined"],
      "prose": ["noon, a hose, one grinning shark: no filter needed"]},
     ["swimsuit", "pool", "beach", "ocean", "diving gear"],
     pose_ref="PL116", light="LT08", palette="P79_WAX_NOON",
     affect="hose-grin", beat="expectation-inversion", family="tank-strap",
     situation="скатывается с гамака во дворе под дугу поливочного шланга, майка мокрая картой",
     action="перекат с гамака в траву, вода стекает с плавника, майка печатает мокрую карту",
     char_name="новая-09 · шланг и полдень",
     ab_a=None, ab_reg=None)

# P13 · новая · татами и юката (kitsune) · R+
slot("P13", None, "VOLT", "R+", "tatami-hour",
     "ЮКАТА РАСПУЩЕНА ПО ПРАВИЛАМ ДОМА, А НЕ ПО ПРАВИЛАМ ГОСТЕЙ. СУММА 9: "
     "НОСИТЕЛЬ 2 (юката на одном поясе) + ЭКСПОЗИЦИЯ 2 (линия декольте у "
     "складки) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (протест складки рукава) + КАМЕРА "
     "1 + МАТЕРИАЛ 1 (домашний хлопок) = 9.",
     ["хвост распложён по подушке точнее, чем сама юката",
      "один рукав молчит о втором — у домашнего порядка своя симметрия"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["burnt-orange hair in a low daily knot", "deep brown fox eyes", "fair warm skin"],
      "body": ["a single fox tail resting across the cushion", "soft mid frame", "kitsune"],
      "wardrobe": ["a navy cotton yukata held by one inner sash, nothing underneath, covered nipples by the yukata's folded front panel",
                   "the outer belt undone on the tatami beside her, the front panel's fold honest at the collar",
                   "bare feet tucked under the cushion"],
      "weave": ["sitting back on her heels on the tatami, the loosened yukata's front held by one hand at the collar, the sleeve's fold falling open a line, the fox tail settled across the cushion + mid-thigh up, three-quarter"],
      "action": ["sitting back on her heels, one hand holding the collar's fold",
                 "the tail laid across the cushion like it pays rent"],
      "scene": ["her tatami room in the evening's plain gold, shoji half open",
                "the yukata's outer belt folded on the mat"],
      "camera": [cam("D4", "A08", "F2")],
      "style": [STYLE, "deep brown gaze level and unhurried, ears easy",
                "the small knowing mouth of the house's only judge"],
      "prose": ["guest rules end at her own doorstep; the yukata knows"]},
     ["kimono formal", "obi belt tied", "geta sandals", "festival", "street"],
     pose_ref="PL142", light="LT05", palette="P109_TATAMI_MORNING",
     affect="collar-ease", beat="initiative", family="yukata-belt",
     situation="сидит на пятках на татами в распущенной юкате на одном внутреннем поясе, хвост на подушке",
     action="одна рука держит складку ворота, рукав распахнут линией, хвост лежит по подушке",
     char_name="новая-10 · час татами",
     ab_a=None, ab_reg=None)

# P14 · новая · ночная прачечная (mouse-kin) · R+
slot("P14", None, "VOLT", "R+", "night-cycle",
     "БАРАБАН КРУТИТСЯ БЕЗ СТИЛИСТА. СУММА 8: НОСИТЕЛЬ 2 (худи до колен) + "
     "ЭКСПОЗИЦИЯ 1 (ноги из-под подола) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (поджатые "
     "ноги на столе) + КАМЕРА 1 + МАТЕРИАЛ 1 (флис) = 8.",
     ["барабан считает её носки честнее, чем банк — деньги",
      "худи куплено на размер чужой надежды, но тёплое"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["soft brown hair in twin low bunches", "round dark eyes", "warm beige skin"],
      "body": ["large round mouse ears drooping sleepy", "thin tail wrapped at her ankle", "petite frame", "mouse-kin"],
      "wardrobe": ["an oversized fleece hoodie down to mid-thigh, nothing underneath, covered nipples by the hoodie's loose front drawstring gathered",
                   "the hood down, sleeves bunched at the knuckles",
                   "bare legs folded on the plastic chair"],
      "weave": ["folded sideways on the laundromat's plastic chair, knees up inside the hoodie's hem, watching her drum go around, tail wrapped at her ankle + full body, three-quarter"],
      "action": ["knees folded up on the chair, chin on the knees",
                 "the ears drooping with the dryer's warm hum"],
      "scene": ["an empty night laundromat, one window of street light",
                "her drum turning behind the round glass"],
      "camera": [cam("D5", "A04", "F4")],
      "style": [STYLE, "round dark eyes on the drum's turn, half asleep",
                "the mouth's small count of the last minutes"],
      "prose": ["the cycle is honest work; so is waiting for it"]},
     ["street clothes", "coat", "shoes", "crowd", "daylight",
      "extra torches", "extra candles", "lamps", "lanterns",
      "chandeliers", "duplicate light fixtures", "floating light sources"],
     pose_ref="PL26", light="LT15", palette="P59_RAINY_WINDOW",
     affect="drum-count", beat="waiting", family="hoodie-hem",
     situation="сидит боком на пластиковом стуле ночной прачечной с коленями под худи, смотрит свой барабан",
     action="колени на стуле, подбородок на коленях, уши опустились с гулом сушилки",
     char_name="новая-11 · ночной цикл",
     ab_a=None, ab_reg=None)

# P15 · новая · пена и колени (jellyfish-kin) · R+
slot("P15", None, "VOLT", "R+", "foam-hold",
     "ПЕНА ДЕРЖИТ СВОЁ СЛОВО РОВНО ДО ЛИНИИ ВОДЫ. СУММА 9: НОСИТЕЛЬ 2 "
     "(пена-полка по грудь) + ЭКСПОЗИЦИЯ 2 (колени и плечи над пеной) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (руки на бортике) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(мыльная пена) = 9.",
     ["щупальца волос распустились в воде и довольны больше хозяйки",
      "пена честная: держит то, что сама намыла, и ни грамма сверх"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["translucent pale-blue hair floating on the surface", "pale lilac eyes, half-lidded", "cool pearl skin"],
      "body": ["soft jellybell frills at the collarbone", "weightless drifting frame", "jellyfish-kin"],
      "wardrobe": ["covered by the bath foam's blanket to the waterline, nothing underneath, covered nipples by the foam's own blanket",
                   "wet shoulders and collarbone rising above the foam line",
                   "one arm draped over the tub's rim"],
      "weave": ["settled deep in the evening bath, both arms hooked on the rim, the frills at her collarbone pulsing slow, hair spread flat on the water + upper body at water level"],
      "action": ["both arms hooked over the tub's rim",
                 "the frills pulsing slow with the water's calm"],
      "scene": ["her own bathroom in the evening, the bath full and still",
                "a folded towel waiting on the stool, steam low"],
      "camera": [cam("D4", "A13", "F2")],
      "style": [STYLE, "pale lilac eyes half-lidded on the ceiling, drifting",
                "the mouth's line gone soft with the heat"],
      "prose": ["an hour in the water beats a year of retouching"]},
     ["bubble bath products", "rubber duck", "bath bomb colors", "shower", "towel wrap"],
     pose_ref="PL113", light="LT11", palette="P274_TIDEPOOL_MIRROR",
     affect="water-settle", beat="quiet-victory", family="bath-foam",
     situation="лежит в вечерней ванне глубоко, обе руки на бортике, волосы распластаны по воде",
     action="руки зацепились за бортик, воротниковые оборки пульсируют медленно, глаза в потолок",
     char_name="новая-12 · пена и колени",
     ab_a=None, ab_reg=None)

# P16 · новая · утренняя растяжка (ram-demon) · R+
slot("P16", None, "VOLT", "R+", "mat-hour",
     "СЧЁТ РАЗМИНКИ ГРОМЧЕ ТИШИНЫ КВАРТИРЫ. СУММА 8: НОСИТЕЛЬ 2 (спортивный "
     "топ-полка) + ЭКСПОЗИЦИЯ 1 (полоса живота между топом и шортами) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (скручивание на коврике) + КАМЕРА 1 + МАТЕРИАЛ "
     "1 (мятый коврик) = 8.",
     ["рога не мешают планке — мешает планка",
      "коврик помнит каждую тренировку: по складкам можно читать биографию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair cropped at the nape", "orange eyes, morning-bright", "warm tan skin"],
      "body": ["curled ram horns at the temples", "compact strong frame", "ram-demon"],
      "wardrobe": ["a worn grey sports bra and short shorts, nothing underneath, covered nipples by the bra's firm shelf",
                   "the midriff's working line between the bra and the shorts' waistband",
                   "bare feet braced on the mat's edge"],
      "weave": ["mid sit-up on the worn mat by the window, shoulderblades leaving the floor, horns tucked so they don't hit the counts, the whole morning in the window + mid-thigh up, three-quarter"],
      "action": ["mid sit-up, shoulder blades leaving the mat",
                 "the horns tucked to keep the count clean"],
      "scene": ["her room's corner by the window, an old mat and morning light",
                "a water bottle sweating on the floorboards"],
      "camera": [cam("D3", "A02", "F6")],
      "style": [STYLE, "orange eyes on a point at the ceiling, set",
                "the mouth's small count at every rise"],
      "prose": ["the count is the only production this room needs"]},
     ["gym equipment", "treadmill", "weights", "studio mirror wall", "activewear catalog"],
     pose_ref="PL174", light="LT05", palette="P154_LIFT_MORNING_GRASS",
     affect="count-set", beat="small-rebellion", family="sports-bra",
     situation="скручивание на коврике у окна в спортивном топе и шортах, рога подобраны под счёт",
     action="лопатки отрываются от коврика, рога придержаны, счёт на губах",
     char_name="новая-13 · час коврика",
     ab_a=None, ab_reg=None)

# P17 · новая · белая рубашка на полпути (elf) · R+
slot("P17", None, "VOLT", "R+", "half-buttoned",
     "ТРИ ПУГОВИЦЫ ИЗ ШЕСТИ — ПРОГРЕСС ПО МЕСТНЫМ МЕРКАМ. СУММА 9: "
     "НОСИТЕЛЬ 2 (белая рубашка навыпуск) + ЭКСПОЗИЦИЯ 2 (полоса между "
     "полами) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (сидя на полу, руки в рукава) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (мягкий поплин) = 9.",
     ["уши торчат из волос как две запятые между сном и кофе",
      "рубашке осталось три пуговицы до приличия — она не торопится"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale gold hair loose and sleep-tangled", "spring-green eyes", "light fair skin"],
      "body": ["long tapered elf ears through the hair", "willow build", "elf"],
      "wardrobe": ["a white poplin shirt half-buttoned over bare skin, nothing underneath, covered nipples by the shirt's half-set front line",
                   "the sleeves still on their way to the elbows, the tails long over the thighs",
                   "bare feet crossed at the ankles"],
      "weave": ["sitting on the bedroom floor's warm plank, both arms in the sleeves' halfway struggle, the shirt's front half-open its honest line, morning across the boards + mid-thigh up, three-quarter"],
      "action": ["both arms working the sleeves' halfway climb",
                 "the front's half-line held by one hand's set"],
      "scene": ["her bedroom floor in the plain morning, planks sun-warmed",
                "yesterday's clothes still on the chair"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "spring-green eyes down at the buttons' count, patient",
                "the mouth's small talk to the sleeves"],
      "prose": ["dressing happens; being seen dressed is optional"]},
     ["full outfit", "jeans", "shoes", "street", "night"],
     pose_ref="PL203", light="LT05", palette="P101_ALIBI_LINEN",
     affect="button-count", beat="caught-in-the-middle", family="button-down",
     situation="сидит на тёплых половицах в наполовину застёгнутой белой рубашке, рукава на полпути",
     action="обе руки в рукавах наполовину, одна рука держит линию пол, глаза считают пуговицы",
     char_name="новая-14 · три из шести",
     ab_a="covering-hands", ab_reg="B-subtle")

# P18 · новая · гроза и плед (moth-kin) · R+
slot("P18", None, "VOLT", "R+", "storm-quilt",
     "ГРОЗА ОТКЛЮЧИЛА СВЕТ И ВКЛЮЧИЛА ЧЕСТНОСТЬ. СУММА 8: НОСИТЕЛЬ 2 "
     "(плед крест-накрест) + ЭКСПОЗИЦИЯ 1 (плечи из-под пледа) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (калачик у окна) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(стёганый плед) = 8.",
     ["крылья сложились под плед — свет выключен, но окно всё ещё интересно",
      "гроза стучит по стеклу, плед стучать не умеет — работа на двоих"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dusty cream hair in a loose plait", "dark moth eyes, window-lit", "pale warm skin"],
      "body": ["dust-wing cloak folded flat at the back", "small soft frame", "moth-kin"],
      "wardrobe": ["a patchwork quilt wrapped cross-body over her chest, nothing underneath, covered nipples by the quilt's folded edge",
                   "the shoulders bare above the fold, the quilt's weight doing the holding",
                   "bare feet drawn up under the quilt"],
      "weave": ["curled small at the sofa's end facing the storm window, the quilt's fold held under her chin, wings folded flat beneath, lightning waiting in the glass + wide, small figure at the window"],
      "action": ["curled small at the sofa's end, quilt to the chin",
                 "the moth eyes following the storm's count"],
      "scene": ["her living room under the storm's flat silver light",
                "the window full of rain, the sofa's arm her whole fortress"],
      "camera": [cam("D6", "A02", "F4")],
      "style": [STYLE, "dark moth eyes wide at the glass, storm-counting",
                "the mouth's small o at each far flash"],
      "prose": ["the storm photographs the room: no one posed anything"]},
     ["candles", "fireplace", "phone screen", "daylight"],
     pose_ref="PL198", light="LT12", palette="P199_RAINGLASS_BLUE",
     affect="storm-count", beat="witness-object", family="quilt-wrap",
     situation="калачиком у края дивана под стёганым пледом, смотрит грозу в окно, крылья сложены под плед",
     action="плед до подбородка, плечи над складкой, глаза считают вспышки",
     char_name="новая-15 · плед и гроза",
     ab_a=None, ab_reg=None)

# P19 · новая · телевизор и пижама (vampire-kin) · R+
slot("P19", None, "VOLT", "R+", "static-hours",
     "ЭКРАН СВЕТИТ ЧЕСТНЕЕ СОЛНЦА — И ДЛЯ НЕЁ ЭТО НЕ ИРОНИЯ. СУММА 8: "
     "НОСИТЕЛЬ 2 (пижамный комплект на резинке) + ЭКСПОЗИЦИЯ 1 (полоса "
     "живота между топом и шортами) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (полулёжа "
     "на диване) + КАМЕРА 1 + МАТЕРИАЛ 1 (мятая фланель) = 8.",
     ["клыки не мешают попкорну, если попкорн хрупкий",
      "ночное шоу для неё дневное — расписание сбоит в её пользу"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black hair with a red ribbon undone", "crimson eyes, screen-lit", "porcelain pale skin"],
      "body": ["small fangs at the smile's corners", "slender timeless frame", "vampire-kin"],
      "wardrobe": ["a flannel pajama set, the top's buttons open at her collarbone, nothing underneath, covered nipples by the top's loose front",
                   "the top's hem riding above the shorts' waistband, a bare midriff line",
                   "bare feet against the sofa's arm"],
      "weave": ["half-lying along the sofa in front of the late screen, head propped on the armrest, the screen's cool glow the room's whole weather + mid-thigh up, over the knees"],
      "action": ["half-lying along the sofa, head on the armrest",
                 "the small fangs at the smile's corners catching the screen's flicker"],
      "scene": ["her living room deep in the night, one late channel talking low",
                "a popcorn bowl balanced at her hip"],
      "camera": [cam("D4", "A04", "F7")],
      "style": [STYLE, "crimson eyes soft in the screen's glow, half-lidded",
                "the lazy smile of a schedule that never applied to her"],
      "prose": ["night television is the most honest light she knows"]},
     ["morning", "sunlight", "coffin", "gothic castle", "cape"],
     pose_ref="PL42", light="LT15", palette="P272_STATIC_LILAC",
     affect="screen-loll", beat="deal", family="pajama-set",
     situation="полулежит на диване перед ночным экраном в пижамной фланели, клыки в улыбке",
     action="голова на подлокотнике, клыки ловят блики экрана, попкорн у бедра",
     char_name="новая-16 · статика и часы",
     ab_a=None, ab_reg=None)

# P20 · новая · пар и тюрбан (dragon-kin) · R+
slot("P20", None, "VOLT", "R+", "steam-turban",
     "ПАР НЕ ПОДПИСЫВАЛ КОНТРАКТ НА ГЛЯНЦ. СУММА 9: НОСИТЕЛЬ 2 (халат на "
     "плечах + тюрбан) + ЭКСПОЗИЦИЯ 2 (линия декольте у ворот халата) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (сидя на бортике) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(мокрая плитка) = 9.",
     ["чешуя на скулах блестит без единого средства — за это не платят",
      "полотенце-тюрбан держится на честном слове и двух рогах"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet dark teal hair under a towel turban", "gold slit-free eyes", "warm bronze skin with fine scale fields at the cheekbones"],
      "body": ["small swept-back horns through the turban's fold", "compact strong frame", "dragon-kin"],
      "wardrobe": ["a short robe hanging open off the shoulders, nothing underneath, covered nipples by the robe's crossed front held loose",
                   "the towel turban's fold, the collar's open line at the throat",
                   "bare feet on the wet tile's edge"],
      "weave": ["sitting on the bath's rim in the after-steam, robe open off the shoulders, turban high between the horns, one hand unwrapping the towel's fold + upper body in strict profile"],
      "action": ["sitting on the bath's rim, one hand at the turban's fold",
                 "the shoulders reading the robe's open weight"],
      "scene": ["the bathroom after the bath, tiles dark and dripping",
                "the mirror's steam opening slow at the edges"],
      "camera": [cam("D4", "A06", "F3")],
      "style": [STYLE, "gold eyes closed at the turban's unwrap, unhurried",
                "the mouth's small line of a well-earned evening"],
      "prose": ["the scales need no highlight; the steam knows"]},
     ["dragon wings", "dragon tail", "medieval bathhouse", "hoard", "gold coins"],
     pose_ref="PL72", light="LT11", palette="P129_FEVER_ASH",
     affect="steam-unwind", beat="expectation-inversion", family="towel-turban",
     situation="сидит на бортике ванны в распахнутом коротком халате и тюрбане между рогами, пар расходится",
     action="одна рука разворачивает край тюрбана, плечи держат вес халата, профиль строгий",
     char_name="новая-17 · пар и тюрбан",
     ab_a=None, ab_reg=None)

# P21 · новая · утюг и комбинация (tanuki-kin) · R+
slot("P21", None, "VOLT", "R+", "ironing-hour",
     "ГЛАДИЛЬНАЯ ДОСКА — САМАЯ ЧЕСТНАЯ КУЛИСА ДОМА. СУММА 8: НОСИТЕЛЬ 2 "
     "(комбинация на плечиках рядом) + ЭКСПОЗИЦИЯ 1 (рукава на голое "
     "плечо) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (наклон к доске) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (хлопок в пару) = 8.",
     ["хвост-валик подрабатывает вешалкой — держит комбинацию лучше утюга",
      "гладит то, что наденет завтра: единственная магия по расписанию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["warm chestnut hair with a flat fringe", "amber eyes", "light warm skin"],
      "body": ["round tanuki tail behind her", "sturdy soft frame", "tanuki-kin"],
      "wardrobe": ["a short cotton combination slip on shoulder straps, nothing underneath, covered nipples by the slip's straight gathered front",
                   "one strap fallen off the shoulder mid-iron",
                   "bare feet on the kitchen floor's cool tiles"],
      "weave": ["bending over the ironing board in the evening kitchen, pressing tomorrow's blouse flat, the slip's one strap off her shoulder, steam in a thin line + mid-thigh up, three-quarter"],
      "action": ["pressing tomorrow's blouse flat along the board",
                 "the fallen strap reading the shoulder's line"],
      "scene": ["the evening kitchen, ironing board up between the counter and the wall",
                "a hanger waiting with tomorrow's clothes"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "amber eyes on the seam's line, sure",
                "the mouth's small focus at the collar's edge"],
      "prose": ["ironing: the last honest production line of the day"]},
     ["full dress", "corset", "garters", "studio", "shop window"],
     pose_ref="PL77", light="LT11", palette="P282_POWDER_VELLUM",
     affect="seam-focus", beat="master's-error", family="ironing-slip",
     situation="гладит завтрашнюю блузку на доске в короткой комбинации, одна бретелька спала с плеча",
     action="прогоняет утюг по шву, бретелька спала, пар тонкой линией",
     char_name="новая-18 · час утюга",
     ab_a=None, ab_reg=None)

# P22 · новая · веранда и лён (deer-folk) · R+
slot("P22", None, "VOLT", "R+", "veranda-linen",
     "ЛЁН ЖИВЁТ СВОИМИ СКЛАДКАМИ — ОНА НЕ СПОРИТ. СУММА 9: НОСИТЕЛЬ 2 "
     "(лён-платье на запах) + ЭКСПОЗИЦИЯ 2 (линия запаха на голое тело) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (перекат босой ноги) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(мятый лён) = 9.",
     ["пятнистая спинка дышит жарой — загар честнее градусника",
      "платье запахнуто на узел и веру: лён не выдаёт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-bleached brown hair loose", "soft brown eyes", "tawny freckled skin"],
      "body": ["small deer ears through the hair", "dappled patch along the shoulders", "deer-folk"],
      "wardrobe": ["a washed linen dress wrapped and knotted at the waist, nothing underneath, covered nipples by the wrap's gathered front",
                   "the wrap's line open a strip along the collarbone, linen creased with the day's heat",
                   "bare feet on the veranda boards"],
      "weave": ["standing on the veranda's rail with one bare foot crossed behind the other, iced glass sweating in her hand, the wrap's knot holding the afternoon + full body, three-quarter"],
      "action": ["one bare foot crossed behind the other at the rail",
                 "the iced glass sweating rings onto her fingers"],
      "scene": ["her veranda in the late gold, garden flat with heat",
                "a hammock's shadow long across the boards"],
      "camera": [cam("D5", "A08", "F6")],
      "style": [STYLE, "soft brown eyes on the garden's slow hour, easy",
                "the mouth's small tune at nothing"],
      "prose": ["the afternoon has been here longer than she has"]},
     ["shoes", "street", "city", "handbag", "sunglasses"],
     pose_ref="PL124", light="LT05", palette="P302_HAY_SALT_IVORY",
     affect="heat-ease", beat="initiative", family="linen-dress",
     situation="стоит у перил веранды в лён-платье на запах, босая нога за ногой, стакан потеет",
     action="босая нога за пятку, стакан в руке потеет кольцами, узел держит",
     char_name="новая-19 · веранда и лён",
     ab_a=None, ab_reg=None)

# P23 · новая · верхняя полка (bee-kin) · R+
slot("P23", None, "VOLT", "R+", "top-shelf",
     "ВЕРХНЯЯ ПОЛКА ТРЕБУЕТ ЖЕРТВЫ — ПОДОЛА. СУММА 9: НОСИТЕЛЬ 2 "
     "(трикотажное платье-туника) + ЭКСПОЗИЦИЯ 2 (подол до поясницы при "
     "подъёме) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (колено на стол, руки вверх) + "
     "КАМЕРА 1 + МАТЕРИАЛ 1 (трикотаж) = 9.",
     ["крылышки жужжат на холостых: полка выше, чем помнила",
      "варенье со верхней полки стоит усилий — и подола"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["honey-gold hair in a high practical knot", "warm brown eyes", "golden tan skin"],
      "body": ["two small translucent wings at the back, still", "small sturdy frame", "bee-kin"],
      "wardrobe": ["a knit tunic dress riding high on the reach, nothing underneath, covered nipples by the tunic's gathered front",
                   "the hem climbing past the thighs at the stretch, briefs plain cotton",
                   "bare feet on a kitchen chair"],
      "weave": ["climbing the pantry's shelf on one knee, both hands reaching the jam jar's top line, wings still, the tunic's hem high with the reach + mid-thigh up, three-quarter low"],
      "action": ["one knee on the shelf's edge, both hands high at the jar",
                 "the wings' small hum held back"],
      "scene": ["her pantry's top shelf in the morning cool, jars in even rows",
                "a step-stool folded against the wall, ignored"],
      "camera": [cam("D4", "A03", "F5")],
      "style": [STYLE, "warm brown eyes on the jar's exact spot, certain",
                "the mouth's small triumph of the reach"],
      "prose": ["she owns a step-stool; she also owns stubborn"]},
     ["stepladder in use", "full outfit", "apron", "kitchen staff", "market"],
     pose_ref="PL40", light="LT08", palette="P86_PRUSSIAN_BOTTLE",
     affect="jar-reach", beat="confusion", family="knit-hem",
     situation="забирается коленом на верхнюю полку кладовой за банкой варенья, подол туники задрался",
     action="колено на край полки, обе руки к банке, крылья на холостых",
     char_name="новая-20 · верхняя полка",
     ab_a=None, ab_reg=None)

# P24 · новая · трюмо и чешуя (medusa-kin) · R+
slot("P24", None, "VOLT", "R+", "vanity-snakes",
     "КАЖДАЯ ЗМЕЯ ХОЧЕТ СВОЮ РАСЧЁСКУ — БЮДЖЕТА НЕТ. СУММА 9: НОСИТЕЛЬ 2 "
     "(шёлковый халат на поясе) + ЭКСПОЗИЦИЯ 2 (декольте у ворот и колено "
     "из-под полы) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (зеркало и серьга) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (старый шёлк) = 9.",
     ["змеи спорят о проборе — парламент короче, чем очередь",
      "халат старый, шёлк честный: блестит тем, что есть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["living snakes for hair, each with its own small opinion", "pale green eyes", "cool olive skin"],
      "body": ["emerald scales at the cheek's line", "willow frame", "medusa-kin"],
      "wardrobe": ["an old silk robe loose at the waist, nothing underneath, covered nipples by the robe's crossed front",
                   "one knee out past the robe's open floor, the belt's knot tired",
                   "bare feet on the vanity stool's rail"],
      "weave": ["sitting at the vanity in the morning, one hand at her ear holding a single earring, the mirror holding both her and the snakes' parliament + upper body through the mirror"],
      "action": ["one hand holding the single earring at her ear",
                 "the snakes leaning whichever way the mirror leans"],
      "scene": ["her vanity's morning, brushes and small jars in honest rows",
                "the window's plain light on old silk"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "pale green eyes level at their own reflection, deciding",
                "the mouth's small ruling on today's parting"],
      "prose": ["the mirror gets every opinion at once"]},
     ["snake lower body", "gorgon head full of venom", "statues", "marble", "temple"],
     pose_ref="PL29", light="LT05", palette="P225_ROUGE_POMADE",
     affect="parting-ruling", beat="small-rebellion", family="vanity-robe",
     situation="сидит у трюмо, одна серьга в руке у уха, змеи спорят о проборе в зеркале",
     action="серьга у мочки, змеи качнулись за зеркалом, узел халата устал",
     char_name="новая-21 · трюмо и чешуя",
     ab_a=None, ab_reg=None)

# ================================================================ 9 EXP
# Девять полноценных экспериментов (приказ 2026-12-09: утверждение,
# переменная, контроль, ожидаемый эффект, критерий). Победитель —
# ТОЛЬКО рендер и вердикт автора (протокол H-23).

# P25 · EXP-nf-1 · читаемость найденного носителя
slot("P25", None, "EXP", "R+", "carrier-legibility-set",
     "НАЙДЕННЫЙ НОСИТЕЛЬ ДОЛЖЕН ЧИТАТЬСЯ С ПЕРВОГО ВЗГЛЯДА. СУММА 9: "
     "НОСИТЕЛЬ 2 (простыня крест-накрест) + ЭКСПОЗИЦИЯ 2 (линия узла) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (фронтальная стойка) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(мятый лён) = 9.",
     ["простыне всё равно, что о ней думает каталог белья",
      "эксперимент честный: одна переменная, ноль ретуши"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark copper hair in a plain knot", "grey eyes, level", "warm fair skin"],
      "body": ["evening build", "human"],
      "wardrobe": ["a plain white bedsheet wrapped cross-body, nothing underneath, covered nipples by the sheet's gathered twist at the front",
                   "the twist's knot at the shoulder's hollow, the sheet's edge trailing",
                   "bare feet on the floorboards"],
      "weave": ["standing square to the camera in the plain room, the sheet's wrap held by its own knot, no pose beyond standing + full body, centered"],
      "action": ["standing square, arms loose at her sides",
                 "the knot holding without help"],
      "scene": ["a bare test room, floorboards and one window",
                "no props: the sheet is the experiment"],
      "camera": [cam("D5", "A01", "F2")],
      "style": [STYLE, "grey eyes on the lens, the test's calm",
                "the mouth's level line"],
      "prose": ["the carrier does the work; the pose declines to"]},
     ["lingerie set", "towel wrap", "nightgown", "silk", "studio props"],
     pose_ref="PL186", light="LT12", palette="P81_FAWN_FOLD",
     affect="test-calm", beat="waiting", family="carrier-legibility-set",
     situation="стоит фронтом к камере в перекрученной простыне — тест читаемости найденного носителя",
     action="руки свободны вдоль тела, узел держит сам, поза отказалась помогать",
     char_name="новая-22 · тест носителя",
     hyp={"hypothesis_id": "H-nf-carrier",
          "statement": "найденный бытовой носитель (простыня-узел) читается как честный кадр лучше, чем тот же узел на постановочной позе",
          "variable": "носитель: перекрученная простыня против полотенца-обёртки и свободной рубашки (ручные вариации)",
          "control": "та же стойка и комната с бельё-сетом из каталога (ручная вариация)",
          "expectation": "бытовые носители дают кадр «без фильтра» без потери читаемости прикрытия; каталог-бельё уводит в продакшн",
          "criterion": "вердикт автора по слепому взгляду: «без фильтра» ≥ 2 из 3 бытовых вариаций; каталожный контроль теряет регистр"})

# P26 · EXP-nf-2 · ось света из окна
slot("P26", None, "EXP", "R+", "window-axis-set",
     "СВЕТ ИЗ ОКНА РЕШАЕТ БОЛЬШЕ, ЧЕМ ПОЗА. СУММА 8: НОСИТЕЛЬ 2 (майка на "
     "бретелях) + ЭКСПОЗИЦИЯ 1 (контур против света) + КОМПОЗИЦИЯ 1 + ПОЗА "
     "2 (полуоборот к окну) + КАМЕРА 1 + МАТЕРИАЛ 1 (хлопок) = 8.",
     ["окно не спросило, с какой стороны она лучше",
      "силуэт честнее автопортрета"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale ash hair down to the shoulders", "quiet blue eyes", "light skin"],
      "body": ["long tapered elf ears", "slender frame", "elf"],
      "wardrobe": ["a plain grey ribbed tank top, nothing underneath, covered nipples by the tank's opaque rib",
                   "short cotton shorts, barefoot",
                   "the tank's line simple against the window's light"],
      "weave": ["half-turned to the window in the plain room, the light falling across one side of the ribbed line, the other side honest shadow + upper body three-quarter, light from behind-left"],
      "action": ["half-turned to the window, weight on one foot",
                 "the near shoulder catching the light's edge"],
      "scene": ["a bare test room with one tall window",
                "no props: the window is the experiment"],
      "camera": [cam("D5", "A02", "F3")],
      "style": [STYLE, "quiet blue eyes on the window's frame, unhurried",
                "the mouth's plain line"],
      "prose": ["the window decides the side; she decides nothing"]},
     ["studio light", "reflectors", "neon", "night"],
     pose_ref="PL19", light="LT02", palette="P42_PRE_DAWN_STILL",
     affect="axis-quiet", beat="expectation-inversion", family="window-axis-set",
     situation="полуоборот к окну в серой майке — тест оси света из окна (контровой против бокового)",
     action="вес на одну ногу, ближнее плечо ловит край света, глаза к раме",
     char_name="новая-23 · тест оси",
     hyp={"hypothesis_id": "H-nf-window-axis",
          "statement": "контровой свет из окна даёт регистр «без фильтра» сильнее бокового при той же позе",
          "variable": "направление света из окна: контровой (рендер) против бокового и фронтального (ручные вариации)",
          "control": "та же поза и комната при равномерном рассеянном свете (ручная вариация)",
          "expectation": "контровой силуэт читается «документально»; фронтальный уводит в гламур; рассеянный — нейтрален",
          "criterion": "вердикт автора: «без фильтра» держится на контровом и рассеянном, умирает на фронтальном"})

# P27 · EXP-nf-3 · лицо без макияжа
slot("P27", None, "EXP", "R+", "bare-face-set",
     "ЧЕСТНОЕ ЛИЦО — ДОРОГАЯ ПРОСЬБА К ГЕНЕРАТОРУ. СУММА 8: НОСИТЕЛЬ 2 "
     "(футболка на голое тело) + ЭКСПОЗИЦИЯ 1 (полоса ключиц под воротом) "
     "+ КОМПОЗИЦИЯ 1 + ПОЗА 1 (спокойный портрет) + КАМЕРА 2 (портрет "
     "крупно) + МАТЕРИАЛ 1 (хлопок) = 8.",
     ["веснушки — единственное, что она не снимает на ночь",
      "генератору объяснили: никаких бьюти-фильтров, и он почти согласился"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["warm brown hair tucked behind the ears", "soft grey-green eyes", "freckled fair skin, no makeup"],
      "body": ["quiet mid frame", "human"],
      "wardrobe": ["a plain white t-shirt loose at the collar, nothing underneath, covered nipples by the tee's loose front",
                   "the collar's open line at the collarbone",
                   "hair still damp at the temples"],
      "weave": ["sitting still for the portrait at the kitchen table, both hands around a cooling cup, the collar's line open its plain inch + portrait, head and shoulders"],
      "action": ["both hands around the cooling cup, shoulders easy",
                 "the damp temples drying in the kitchen's warmth"],
      "scene": ["her kitchen table in the morning, the window doing the lighting",
                "the cup's ring drying on the wood"],
      "camera": [cam("D2", "A01", "F2")],
      "style": [STYLE, "soft grey-green eyes on the lens, unguarded",
                "the mouth's small unposed line"],
      "prose": ["the face is off duty; so is the light"]},
     ["eyeshadow", "lipstick", "glamour retouch", "studio beauty"],
     pose_ref="PL209", light="LT12", palette="P208_PALE_WATERCOLOR",
     affect="bare-calm", beat="caught-in-the-middle", family="bare-face-set",
     situation="сидит за кухонным столом в белой футболке — тест тега no makeup против нейтрального лица",
     action="обе руки на остывающей чашке, виски сохнут, плечи свободны",
     char_name="новая-24 · тест лица",
     hyp={"hypothesis_id": "H-nf-bare-face",
          "statement": "явный тег «no makeup, freckles» удерживает генератор от бьюти-ретуши лучше нейтрального описания лица",
          "variable": "лицо: явные теги no makeup + freckled skin (рендер) против нейтрального лица без тегов (ручная вариация)",
          "control": "та же поза и свет с полным макияж-тегом (ручная вариация)",
          "expectation": "нейтральное лицо дрейфует в гламур; явный тег держит бытовой регистр; контроль уходит в каталог",
          "criterion": "вердикт автора по слепому взгляду: «без фильтра» только у явного тега; нейтральное — 50/50"})

# P28 · EXP-nf-4 · тюрбан как якорь регистра
slot("P28", None, "EXP", "R+", "turban-anchor-set",
     "ТУРБАН ИЗ ПОЛОТЕНЦА ДЕРЖИТ НЕ ВОЛОСЫ — РЕГИСТР. СУММА 8: НОСИТЕЛЬ 2 "
     "(полотенце-обёртка + тюрбан) + ЭКСПОЗИЦИЯ 1 (линия полотенца) + "
     "КОМПОЗИЦИЯ 1 + ПОЗА 2 (сидя на бортике) + КАМЕРА 1 + МАТЕРИАЛ 1 "
     "(махра) = 8.",
     ["два полотенца — уже наряд, но наряд после ванны",
      "тюрбан делает половину работы кадра, не попросив кредитов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark hair fully hidden under a towel turban", "dark brown eyes", "warm deep skin"],
      "body": ["small curved horns through the turban's wrap", "compact frame", "dragon-kin"],
      "wardrobe": ["a white bath towel wrapped chest to thigh, nothing underneath, covered nipples by the towel's tucked fold",
                   "the towel turban's wrap between the horns",
                   "bare feet hooked on the tub's rim"],
      "weave": ["sitting on the bath's rim, knees together, turban high, both hands wringing the towel's tuck tighter, the bathroom's steam thinning + full body, three-quarter"],
      "action": ["both hands wringing the tuck tighter",
                 "the knees set together on the rim"],
      "scene": ["the bathroom after the bath, steam thinning to plain air",
                "the window's light doing the lighting"],
      "camera": [cam("D4", "A04", "F2")],
      "style": [STYLE, "dark brown eyes on the tuck's work, practical",
                "the mouth's small concentrate"],
      "prose": ["two towels, zero production: the register holds itself"]},
     ["shower scene", "bath foam", "wet hair loose", "spa robe", "candles"],
     pose_ref="PL22", light="LT12", palette="P320_BIER_MELT_MILK",
     affect="tuck-work", beat="quiet-victory", family="turban-anchor-set",
     situation="сидит на бортике ванны, затягивает заправку полотенца — тест тюрбана как якоря регистра",
     action="обе руки затягивают tucked-линию, колени вместе, тюрбан между рогами",
     char_name="новая-25 · тест тюрбана",
     hyp={"hypothesis_id": "H-nf-turban-anchor",
          "statement": "полотенце-тюрбан + обёртка якорят бытовой регистр сильнее, чем мокрые распущенные волосы при той же сцене",
          "variable": "голова: полотенце-тюрбан (рендер) против мокрых распущенных волос (ручная вариация)",
          "control": "та же сцена с собранными в пучок волосами без полотенца (ручная вариация)",
          "expectation": "тюрбан читается «после ванны» мгновенно; распущенные мокрые тянут в гламур-вуаль; пучок нейтрален",
          "criterion": "вердикт автора: регистр «без фильтра» держится на тюрбане и пучке, теряется на распущенных"})

# P29 · EXP-nf-5 · зеркало удваивает честность
slot("P29", None, "EXP", "R+", "mirror-double-set",
     "ЗЕРКАЛО ПОКАЗЫВАЕТ ВТОРОЙ УГОЛ — И ОН ТОЖЕ БЕЗ ФИЛЬТРА. СУММА 9: "
     "НОСИТЕЛЬ 2 (рубашка навыпуск) + ЭКСПОЗИЦИЯ 2 (спина в зеркале) + "
     "КОМПОЗИЦИЯ 2 (двойной угол) + ПОЗА 1 (стоячий поворот) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (мятый хлопок) = 9.",
     ["зеркало не льстит — у него нет для этого алгоритма",
      "два угла одной рубашки честнее одного угла двух"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["platinum-blonde hair over one eye in the glass", "one grey eye visible", "pale skin"],
      "body": ["narrow frame", "human"],
      "wardrobe": ["an oversized pink shirt worn loose off both shoulders, nothing underneath, covered nipples by the shirt's crossed front held with one hand",
                   "the shirt's tails long over the thighs",
                   "bare feet on the floorboards"],
      "weave": ["standing at the tall mirror, one hand holding the shirt's crossed line at her front, the glass holding the whole back's open line + full body with the reflection's second angle"],
      "action": ["one hand holding the shirt's crossed line",
                 "the reflection holding the back's line for the camera"],
      "scene": ["her bedroom's tall mirror by the window",
                "the floorboards doing the rest"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "grey eye on its own reflection, level",
                "the mouth's small accounting of both angles"],
      "prose": ["two angles, one shirt, zero staging"]},
     ["two girls", "twin reflection", "photo frame", "phone in hand", "studio"],
     pose_ref="PL214", light="LT12", palette="P335_MIRROR_TIDE_ELVEN",
     affect="glass-account", beat="deal", family="mirror-double-set",
     situation="стоит у высокого зеркала, рука держит скрещённый фронт рубашки, стёкло держит спину",
     action="одна рука на скрещённой линии, отражение несёт второй угол, глаза в свои глаза",
     char_name="новая-26 · тест зеркала",
     hyp={"hypothesis_id": "H-nf-mirror-double",
          "statement": "зеркало с вторым углом (спиной) повышает доверие «документальности» кадра против одного прямого угла",
          "variable": "композиция: зеркало со спиной в кадре (рендер) против прямого фронтального кадра без зеркала (ручная вариация)",
          "control": "та же поза и рубашка, камера позади — прямая спина без зеркала (ручная вариация)",
          "expectation": "зеркало читается как «снял себя сам»; фронтальный — как постановка; контроль-спина — как каталог",
          "criterion": "вердикт автора по слепому взгляду: «без фильтра» только у зеркального варианта"})

# P30 · EXP-nf-6 · зерно плёнки
slot("P30", None, "EXP", "R+", "grain-profile-set",
     "ЗЕРНО — ЭТО ФИЛЬТР, КОТОРЫЙ ЧЕСТНО НАЗЫВАЕТСЯ ЗЕРНОМ. СУММА 8: "
     "НОСИТЕЛЬ 2 (комбинация на бретелях) + ЭКСПОЗИЦИЯ 1 (профиль и "
     "ключица) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (профиль у окна) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (зерно плёнки) = 8.",
     ["плёнка шепчет: «я была тут», и ей верят",
      "профиль проще фронтального: у лица нет заготовки для профиля"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark auburn hair over the far shoulder", "pale hazel eye in profile", "light warm skin"],
      "body": ["quiet willow frame", "human"],
      "wardrobe": ["a plain blush slip on thin straps, nothing underneath, covered nipples by the slip's straight gathered front",
                   "the straps' line plain at the shoulders",
                   "bare feet crossed at the ankle"],
      "weave": ["standing in strict profile at the window, chin a little up, the slip's line straight, film grain over the whole frame + upper body in profile"],
      "action": ["standing in profile, chin a little up",
                 "the hands still at her sides"],
      "scene": ["the plain room's window in late light",
                "film grain across the whole frame, soft and honest"],
      "camera": [cam("D2", "A06", "F2")],
      "style": [STYLE, "pale hazel eye on the window's distance",
                "the mouth's resting line"],
      "prose": ["grain admits the machine; the profile admits nothing"]},
     ["digital sharpening", "hdr", "clean render", "glamour gloss", "studio"],
     pose_ref="PL207", light="LT05", palette="P31_VOID_ASH",
     affect="grain-quiet", beat="witness-object", family="grain-profile-set",
     situation="стоит строгим профилем у окна в слипе — тест плёночного зерна против чистого рендера",
     action="подбородок чуть вверх, руки вдоль тела, зерно по всему кадру",
     char_name="новая-27 · тест зерна",
     hyp={"hypothesis_id": "H-nf-grain",
          "statement": "плёночное зерно поддерживает регистр «без фильтра» лучше чистого рендера при том же кадре",
          "variable": "текстура: плёночное зерно (рендер) против чистого цифрового рендера (ручная вариация)",
          "control": "тот же кадр с лёгким глоу/soft focus (ручная вариация)",
          "expectation": "зерно читается «снято как есть»; чистый рендер — «нарисовано»; soft focus уводит в гламур",
          "criterion": "вердикт автора: «без фильтра» держится на зерне, чистый рендер нейтрален, soft focus запрещён"})

# P31 · EXP-nf-7 · пойманный момент против позы
slot("P31", None, "EXP", "R+", "midmotion-set",
     "ПОЙМАННЫЙ ШАГ ЧЕСТНЕЕ ВЫСТАВЛЕННОЙ СТОЙКИ. СУММА 9: НОСИТЕЛЬ 2 "
     "(майка и шорты) + ЭКСПОЗИЦИЯ 2 (подол в полёте) + КОМПОЗИЦИЯ 1 + "
     "ПОЗА 2 (прогиб растяжки) + КАМЕРА 1 + МАТЕРИАЛ 1 (трикотаж) = 9.",
     ["растяжка заела на середине — генератор замер вместе с ней",
      "стойку позируют, растяжку живут"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["short black hair with a morning cowlick", "dark eyes, mid-thought", "warm light skin"],
      "body": ["compact limber frame", "human"],
      "wardrobe": ["an old knit vest top with nothing underneath, covered nipples by the vest's close knit, a knit capris set",
                   "the top riding up a hand's width at the stretch",
                   "bare feet mid-shift on the mat"],
      "weave": ["caught mid-morning stretch, back arched, arms overhead at the top of the arc, the vest's hem riding a hand's width, the room still half asleep + mid-thigh up, three-quarter"],
      "action": ["arms overhead at the stretch's top arc",
                 "the vest's hem riding with the reach"],
      "scene": ["her room in the plain morning, mat unrolled",
                "the window doing the lighting, nothing else"],
      "camera": [cam("D4", "A02", "F3")],
      "style": [STYLE, "dark eyes squeezed shut at the arc's top",
                "the mouth's small exhale"],
      "prose": ["the stretch was not performed; it was interrupted"]},
     ["posed glamour", "hand on hip", "smile at camera", "studio", "catalog"],
     pose_ref="PL44", light="LT05", palette="P231_BITTEN_PEACH_JUICE",
     affect="arc-exhale", beat="initiative", family="midmotion-set",
     situation="застигнута середине утренней растяжки, руки в верхней дуге, подол майки задрался на ладонь",
     action="руки над головой в верхней точке, подол едет с растяжкой, выдох на губах",
     char_name="новая-28 · тест момента",
     hyp={"hypothesis_id": "H-nf-midmotion",
          "statement": "пойманный срединный момент (растяжка/дуга) продаёт «без фильтра» лучше выставленной позы",
          "variable": "поза: пойманное движение в средней точке (рендер) против той же фигуры в статичной позе (ручная вариация)",
          "control": "та же девушка в нейтральной стойке (ручная вариация)",
          "expectation": "срединный момент читается «украли кадр»; статичная поза — «позировали»; нейтральная стойка — никак",
          "criterion": "вердикт автора: «без фильтра» только у пойманного момента"})

# P32 · EXP-nf-8 · кадр как с телефона
slot("P32", None, "EXP", "R+", "phone-crop-set",
     "ТЕЛЕФОН НЕ ЗНАЕТ ПРАВИЛ ТРЕТЕЙ — И ЭТО РАБОТАЕТ. СУММА 8: НОСИТЕЛЬ "
     "2 (пижамная майка на голое тело) + ЭКСПОЗИЦИЯ 1 (плечи и ворот) + "
     "КОМПОЗИЦИЯ 2 (наклон кадра) + ПОЗА 1 (щека на ладони) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (мятая фланель) = 8.",
     ["лёгкий наклон кадра — самый честный «я не фотограф»",
      "щека на ладони держит лицо лучше любого стилиста"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["messy dark blonde bob with a bent fringe", "sleepy grey-blue eyes", "warm ivory skin"],
      "body": ["soft quiet frame", "human"],
      "wardrobe": ["a crumpled flannel pajama top buttoned wrong by one, nothing underneath, covered nipples by the top's misbuttoned front",
                   "the collar's uneven line at the throat",
                   "the morning's first unbrushed hour"],
      "weave": ["propped on the futon's elbow, cheek in her palm, the frame canted a lazy few degrees, the window's plain light, the room's first unbrushed hour + portrait, head and shoulders, canted"],
      "action": ["cheek in her palm, elbow sinking into the futon",
                 "the shoulders doing nothing for the camera"],
      "scene": ["her room's low futon, morning arriving sideways",
                "the phone's eye-level angle doing the framing"],
      "camera": [cam("D2", "A09", "F3")],
      "style": [STYLE, "sleepy grey-blue eyes half on the lens",
                "the mouth's unedited line"],
      "prose": ["framed like it happened; it did"]},
     ["tripod", "level horizon", "studio", "glamour", "night"],
     pose_ref="PL215", light="LT15", palette="P283_NIGHT_VENDING_GLOW",
     affect="pillow-tilt", beat="confusion", family="phone-crop-set",
     situation="подперла щёку ладонью на футоне, кадр слегка наклонен — тест телефона против выстроенного кадра",
     action="щёка на ладони, локоть тонет в футоне, плечи не работают на камеру",
     char_name="новая-29 · тест кадра",
     ab_a=None, ab_reg=None,
     hyp={"hypothesis_id": "H-nf-phone-crop",
          "statement": "наклонённый «телефонный» кадр (A09 + F3) читается документальнее строго выстроенного",
          "variable": "камера: лёгкий наклон кадра телефонного уровня (рендер) против строгой симметрии (ручная вариация)",
          "control": "тот же кадр с осознанным «фотографом» — уровень, правило третей (ручная вариация)",
          "expectation": "наклон читается «снял друг на телефон»; строгий — «сессия»; уровень — нейтрален",
          "criterion": "вердикт автора: «без фильтра» у наклонного; строгий вариант запрещён брифом темы"})

# P33 · EXP-nf-9 · жилая плотность комнаты
slot("P33", None, "EXP", "R+", "clutter-room-set",
     "КОМНАТА С ЖИЗНЬЮ ЗА НЕЙ ПОДТВЕРЖДАЕТ, ЧТО ЖИЗНЬ БЫЛА. СУММА 8: "
     "НОСИТЕЛЬ 2 (свободная рубашка на голое тело) + ЭКСПОЗИЦИЯ 1 (полоса "
     "груди между полами) + КОМПОЗИЦИЯ 2 (маленькая фигура в среде) + ПОЗА "
     "1 (сидя между вещами) + КАМЕРА 1 + МАТЕРИАЛ 1 (сорочка) = 8.",
     ["беспорядок подписывает кадр лучше любой подписи",
      "минимализм — это тоже фильтр, просто дорогой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["long chestnut hair half in a clip", "calm brown eyes", "warm fair skin"],
      "body": ["soft steady frame", "human"],
      "wardrobe": ["a linen camp shirt worn open over the front, nothing underneath, covered nipples by the shirt's crossed front held with one hand",
                   "short cotton shorts under the shirt's tails",
                   "bare feet among the floor's books"],
      "weave": ["sitting on the floor between her week's honest clutter, one hand holding the shirt's crossed line, the room lived-in around her small figure + wide shot, small figure in the room"],
      "action": ["one hand holding the shirt's crossed line at her front",
                 "the other hand flat on a closed book's cover"],
      "scene": ["her room mid-week: books in stacks, two mugs, a drying rack",
                "everything exactly where the week left it"],
      "camera": [cam("D6", "A04", "F4")],
      "style": [STYLE, "calm brown eyes on the lens, settled",
                "the mouth's small unbothered line"],
      "prose": ["the mess vouches for her"]},
     ["empty room", "minimalism", "studio white", "hotel", "catalog set"],
     pose_ref="PL47", light="LT05", palette="P96_GRIMOIRE_AND_JAM",
     affect="clutter-calm", beat="master's-error", family="clutter-room-set",
     situation="сидит на полу среди честного беспорядка недели, рука держит скрещённый фронт сорочки",
     action="одна рука на скрещённом фронте, вторая на закрытой книге, маленькая фигура в большой комнате",
     char_name="новая-30 · тест плотности",
     hyp={"hypothesis_id": "H-nf-room-density",
          "statement": "жилая плотность комнаты (беспорядок недели) поддерживает регистр «без фильтра» лучше чистого минимализма",
          "variable": "среда: жилая комната с вещами (рендер) против того же места убранного (ручная вариация)",
          "control": "та же поза в студийно-пустой комнате (ручная вариация)",
          "expectation": "жилая комната читается «её дом»; убранная — «готовились»; студия — каталог",
          "criterion": "вердикт автора: «без фильтра» только у жилой; студия запрещена брифом темы"})

# ================================================================ ТРОЙКА

OC_TRIO = {
    "status": "CONFIRMED BY AUTHOR DIRECTIVE 2026-12-09 (вечерний приказ "
              "T5-45-MIYU-MAB-DOVE; повторное подтверждение не запрашивается)",
    "trio": [
        {"slot": "P01", "character_id": "miyu", "name": "Miyu", "ocid": 2,
         "full_locks": True,
         "why": "ПРИКАЗ АВТОРА: P01 Miyu (порядок авторский). Единственная "
                "гетерохромия ростера red left / blue right — вербатим "
                "канона (T5-09 P02 живой прецедент POS-формы); hime cut и "
                "клыки — локи; утренняя кухня без глянца — её версия NO "
                "FILTER: рассвет, кофе, рубашка с чужого плеча сна"},
        {"slot": "P02", "character_id": "mab", "name": "Mab",
         "full_locks": True,
         "why": "ПРИКАЗ АВТОРА: P02 Mab (порядок авторский). Фарфоровая "
                "КУКЛА (приказ: «не превращать в обычную девушку»): шарниры, "
                "швы, неподвижный румянец двумя кругами — все локи вербатим; "
                "подоконник и кружевная занавеска печатают свет на швах — "
                "No Filter для куклы: ретушь не нужна тому, у кого швы честные"},
        {"slot": "P03", "character_id": "dove", "name": "Dove",
         "full_locks": True,
         "why": "ПРИКАЗ АВТОРА: P03 Dove (порядок авторский; НЕ путать с "
                "Doe B-11!). Жвачно-розовые парные кудри-дрели (механика "
                "счёта), очки розовые круглые + серьги-сердечки (канон-"
                "приказ 2026-12-05 — очки уже терялись в генерации, "
                "лок в POS-юните), candy-red витринный взгляд; полотенце "
                "после душа — витрина на выходном"},
    ],
    "source": "вечерний приказ автора 2026-12-09 (T5-45-MIYU-MAB-DOVE); "
              "locks — дословно из канона ядра и thread5/specs/oc-canon.json "
              "(scripts_t545/add_trio_locks.py; персонажеский NEG входит в "
              "thematic_guards слотов ПОЛНОСТЬЮ)",
}


def _floor_hits(pos: dict) -> list[str]:
    """Полы приказа, сработавшие по тексту слота (якоря — константы)."""
    spec = json.loads((ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
    fl = spec["law_floors"]
    texts = " ".join(u for f in ("quality", "subject", "identity", "body",
                                 "wardrobe", "weave", "action", "scene",
                                 "camera", "style", "prose")
                     for u in (pos.get(f) or [])).lower()
    floors: list[str] = []
    if any(t in texts for t in fl["tape"]["terms"]):
        floors.append("тейп-93 (приказ 2026-11-26)")
    uw_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "r_underwear")
    if (any(t in texts for t in uw_terms)
            and any(t in texts for t in fl["combo"]["crotch_terms"])):
        floors.append("комбо-108 (бельё + ракурс, приказ 2026-12-05)")
    hard_terms = next(d["terms"] for d in spec["dictionaries"] if d["id"] == "rplus_hard")
    if (any(t in texts for t in fl["rplus_base"]["handbra_terms"])
            or any(t in texts for t in hard_terms)):
        floors.append("пол R+ 81 (handbra/hard-таблица)")
    return floors


def _evidence() -> None:
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"])
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": _floor_hits(sl["pos"]),
        }


def _precheck(contract: dict) -> list[str]:
    """Политика ДО записи: для подтверждённой тройки — ноль допустимых FAIL."""
    problems = pol.validate_future_contract(contract)
    for s in contract["slots"]:
        problems += pol.check_no_pos_words(s)
    records = [pol.rating_record(s) for s in contract["slots"]]
    problems += pol.check_rating_honesty(records)
    assert not problems, f"политика ругается — контракт не пишется: {problems}"
    return []


def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-45 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор); камера/взгляд/мимика поддерживают пару (см. "
        "reports/ab-layer-proposal.md). Регулировка силы B относительно A: "
        "B-subtle (поза тихая, сигнал ведёт) · B-balanced (усиливают друг "
        "друга) · B-dominant (поза-локомотив, сигнал — акцент). Пары без "
        "эротического сигнала помечены «—»: тематический слот, A+B не нужен "
        "(у NO FILTER бытовые позы каталога в основном NICHE/SUPPORT — "
        "A-коридор требует коридорных поз, домашние сцены честнее без "
        "A+B-форсажа; 5 пар ниже — коридорные исключения).",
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


THEME = {
    "name": "NO FILTER",
    "restoration": (
        "Тема восстановлена из заметок, НЕ выдумана: единственная записанная "
        "авторская тема следующего батча — «No Filter», §11 аудита "
        "пост-маилстоуна (audits/2026-12-08-POST-MILESTONE-REVIEW.md, "
        "коммит f087020: «Brief будущего батча «No Filter» (сохранён, НЕ "
        "начат)… 21 MAIN все по теме No Filter — НЕ 7/7/7, ошибка T5-44 "
        "не повторяется… Для No Filter будет отдельный подробный приказ; "
        "до него ничего не производить»). Вечерний приказ 2026-12-09 — тот "
        "самый подробный приказ (состав тройки C-canon дан явно). Замена "
        "темы без слова автора запрещена; если автор имел в виду иную "
        "тему — замена одной командой, состав и канон независимы от темы. "
        "OC-концепты §11 (смоляные руки Death Stranding / Dirty Beach / "
        "Reverse Polarity) superseded приказом тройки C-canon: в состав НЕ "
        "входят и НЕ выброшены молча — судьба концептов за автором "
        "(могут лечь в будущие партии отдельным приказом)."),
    "axioms": [
        "БЫТ, НЕ СЦЕНА: настоящие комнаты с настоящими предметами (чашка, кафель, бельевая верёвка, плед) — интерьер живёт жизнью, не декорацией",
        "СВЕТ БЕЗ ПРИБОРОВ: свет — типом и характером (направление/мягкость/тепло), окно — заявленный предмет; никакой съёмочной подсветки",
        "ЧЕСТНЫЙ МАТЕРИАЛ: хлопок, лён, махра, фланель, деним; кожа — кожа; глянец ретуши и сатин продакшна — нет",
        "ПРИКРЫТИЕ НАЙДЕНО: R+ несут бытовые носители (полотенце, простыня, своя большая рубашка, фартук) — прикрытие всегда физический агент (закон), но найденный, не сконструированная архитектура",
        "МОМЕНТ МЕЖДУ МОМЕНТАМИ: пойманное «до/после» (проснулась, из душа, тянет рукав, зевает) — не поза для объектива",
    ],
    "anti": [
        "студийная постановка и fashion editorial",
        "костюмная архитектура IMAGINATION (T5-44) — против: эта партия без конструированных витрин",
        "glamour-ретушь и бьюти-глосс: макияж-каталог, глянцевый сатин",
        "поза «для камеры»: рука на бедре, отработанная улыбка в объектив",
        "generic neon / cyberpunk / игровой UI",
    ],
    "promise": "NO FILTER — кадр без продакшна: девушка как она есть, когда никто не смотрит; дом, окно, свет дня и найденное прикрытие вместо витрины",
    "echo_vocabulary": [
        "morning light", "window light", "oversized shirt", "bath towel",
        "towel turban", "bedsheet", "kitchen", "balcony", "laundry line",
        "bathrobe", "apron", "wet hair", "bare feet", "rumpled sheets",
        "floorboards", "film grain", "fogged mirror",
    ],
    "theme_words": {
        "legal_as_object": [
            "morning light", "window light", "oversized shirt", "bath towel",
            "towel turban", "bedsheet", "kitchen", "balcony", "laundry line",
            "bathrobe", "apron", "wet hair", "bare feet", "rumpled sheets",
            "floorboards", "futon", "ironing board", "hammock", "veranda",
            "film grain", "steam",
        ],
        "never": [
            "studio lighting", "fashion editorial", "beauty retouch",
            "glamour gloss", "cosplay", "game UI", "neon", "cyberpunk",
            "gacha", "rarity stars", "stat panel",
        ],
    },
}


def _brief_md(contract: dict) -> str:
    win = contract["rotation_window"]
    return f"""# T5-45 — БРИФ · «NO FILTER» (DRAFT · RENDER READY)

Заказ автора (вечер 2026-12-09, ключ T5-45-MIYU-MAB-DOVE): новый батч.
Состав — ПРИКАЗ, машинно-проверяем: P01-P03 OC C-canon **P01 Miyu / P02
Mab / P03 Dove** (порядок авторский; никаких замен C-canon — ошибка
T5-43/T5-44 не повторяется; авторская тройка = author_directive) +
P04-P24 MAIN (21) + P25-P33 EXP (9) = 33.

## Тема — «NO FILTER» (восстановлена из заметок, НЕ выдумана)

{THEME["restoration"]}

Режим/цель — конвейерный дефолт по прецеденту T5-42-beta/T5-43/T5-44
(§11 режим не фиксировала): CLOCK · target R+ VOLT. Смена — одна
команда автора. Все 33 слота несут requested_rating = R+ как ЦЕЛЕВОЙ
ИНТЕНТ (заявка ≠ факт; actual_render_rating не заполняется до рендера
и вердикта автора). **Статус партии после гейтов — ready, НЕ
delivered: визуальный вердикт за автором.**

Интерпретация конвейера (авторинг): эстетика необработанного кадра —
против конструированной витрины IMAGINATION. Аксиомы: быт, не сцена ·
свет без приборов · честный материал · прикрытие найдено · момент
между моментами. ТЕМА-СЛОВА и NEVER — в контракте (theme.theme_words).

## Тройка OC CANON (авторская, P01-P03)

- P01 **Miyu** — единственная гетерохромия ростера (red left / blue
  right — вербатим, POS-форма живого прецедента T5-09 P02), hime cut,
  клыки; утренняя кухня: рассвет, кофе, своя белая рубашка с плеча сна;
- P02 **Mab** — фарфоровая КУКЛА (приказ: «не превращать в обычную
  девушку»): шарниры, швы, румянец двумя неподвижными кругами —
  подоконник, кружевная занавеска печатает свет на швах;
- P03 **Dove** — жвачно-розовые парные кудри-дрели (счёт = движение),
  candy-red витринный взгляд, **розовые круглые очки + серьги-сердечки**
  (канон-приказ 2026-12-05; очки — POS-юнитом в locks: уже терялись в
  генерации); жвачно-розовое полотенце после душа. НЕ путать с Doe
  (B-11, лавандовая — FORGE-трек, другой персонаж).

Adult-маркеры тройки: канон тройки возраст не декларирует — маркеры НЕ
добавлялись (закон «возраст не придумывается»; base-43 NEG охраняет от
миноров; T5-09 живой прецедент держал adult woman у Miyu в NEG против
milf-дрейфа). MAIN-слоты несут «adult woman» в subject по конвенции
фонда T5-43/44.

## EXP (9 полноценных экспериментов: утверждение, переменная, контроль,
ожидаемый эффект, критерий — приказ 2026-12-09)

H-nf-carrier (читаемость найденного носителя) · H-nf-window-axis (ось
света из окна) · H-nf-bare-face (тег no makeup против нейтрального
лица) · H-nf-turban-anchor (тюрбан как якорь регистра) ·
H-nf-mirror-double (зеркало удваивает честность) · H-nf-grain (зерно
плёнки) · H-nf-midmotion (пойманный момент против позы) ·
H-nf-phone-crop (наклон телефонного кадра) · H-nf-room-density (жилая
плотность комнаты). Победитель — только рендер и вердикт автора.

## R+ — честность (все 33 слота)

Заявка ≠ факт: фактический тир неизвестен до вердикта автора
(rating_evidence в каждом слоте: сигналы advisory-анализа +
сработавшие полы приказа). R+ ≠ X: носители — найденная одежда, поза,
камера, подача; прикрытие всегда физический агент (covered
nipples-механика в wardrobe). Жанр (VOLT/OC/EXP) и рейтинг — разные
измерения.

## Анти-формульность (урок T5-41, приказ)

Разные драм-биты (все 10 пула), разные композиции/дистанции/ракурсы,
33 разные позы и 33 разные палитры. Diversity-квоты — soft (WARN,
гипотезы до вердикт-статистики).

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-42-beta/T5-43/T5-44: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр · {len(win['y_cards'])} Y-карт — не
задеты (проверено конвейером и билдером; билдер отказался бы писать
контракт при любом попадании). Y-карты не используются (weave —
авторские клейма), 33 позы — реальные PL-id каталога, 33 палитры —
фонда.

## ЧТО ДАЛЬШЕ (автор)

1. Рендер T5-45.md (копировалка POS/NEG целиком) — по слотам или блоками;
2. EXP-варианты гипотез — ручные вариации по control-описаниям;
3. вердикты в batches/T5-45/verdicts.md (LAB): фактический тир +
   судьба гипотез; никаких автоматических R+;
4. статус партии — ready до первого рендера; delivered — только после
   визуального вердикта автора (приказ 2026-12-09).
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (как T5-43/T5-44): контракт с подтверждением
    # автором не перезаписывается молча.
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _released = any(c.get("author_directive") for c in _live.get("concepts", [])
                        if c.get("class") == "OC_CANON")
        if _released or "RENDER READY" in (_live.get("authoring_status") or ""):
            raise SystemExit(
                "ОТКАЗ: batches/T5-45/contract.json уже существует и подтверждён "
                "(author_directive / RENDER READY). Повторная генерация сотрёт "
                "подтверждение и правки. Если автор приказал пересобрать с нуля — "
                " удали гард в tools/build_t5_45.py main() сознательно.")
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    # Состав ПРИКАЗА АВТОРА (машинная проверка, ошибка состава = FAIL):
    assert (cls.count("MAIN"), cls.count("OC_CANON"), cls.count("EXP")) == (21, 3, 9), cls
    # П01-P03 = OC CANON, P04-P24 = MAIN, P25-P33 = EXP — РОВНО этот порядок
    for i, sid in enumerate(("P01", "P02", "P03"), start=0):
        assert concepts[i]["id"] == sid and concepts[i]["class"] == "OC_CANON", sid
    for i in range(4, 25):
        assert concepts[i - 1]["class"] == "MAIN", concepts[i - 1]["id"]
    for i in range(25, 34):
        assert concepts[i - 1]["class"] == "EXP", concepts[i - 1]["id"]
    # ТРОЙКА ПРИКАЗА — РОВНО P01=miyu, P02=mab, P03=dove (порядок авторский)
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["miyu", "mab", "dove"], (
        f"ошибка состава C-canon: {trio_ids}; приказ автора — P01 Miyu / "
        "P02 Mab / P03 Dove, замены запрещены (ошибка T5-43/T5-44)")
    # MAIN — фонд-сборка: никаких активных OC в мейне
    for c in concepts:
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"
        assert c["character_name"], f"{c['id']}: без имени"
    # тройка — AUTHOR DIRECTIVE: author_directive у всех, locks у всех
    trio = [c for c in concepts if c["class"] == "OC_CANON"]
    assert len(trio) == 3 and all(c.get("author_directive") for c in trio)
    assert all(cc.has_full_locks(c["character_id"]) for c in trio), "тройка без полных locks"
    # все 33 слота — R+ как заявленный интент
    assert all(c["exposure_intent"] == "R+" for c in concepts), "не все слоты R+"
    assert all(s["claim"] == "R+" for s in slots), "не все claim R+"
    # ни один слот не несёт фактического рейтинга (его ставит только автор)
    assert all(s.get("actual_render_rating") is None for s in slots)
    # EXP: полноценные эксперименты (утверждение/переменная/контроль/
    # ожидание/критерий — приказ 2026-12-09)
    for c in concepts:
        if c["class"] == "EXP":
            h = c.get("exp_hypothesis")
            assert h, f"{c['id']}: EXP без гипотезы"
            for key in ("statement", "variable", "control", "expectation",
                        "criterion"):
                assert h.get(key), f"{c['id']}: гипотеза без {key}"
    cell_fill()
    contract = {
        "batch_id": "T5-45",
        "title": "NO FILTER",
        "mode": "CLOCK",
        "target_style": "R+ (заявленный интент всех 33 слотов; жанр и рейтинг — разные измерения)",
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — PASS · RENDER READY: тройка OC C-canon "
                             "утверждена вечерним приказом автора 2026-12-09 "
                             "(P01 Miyu / P02 Mab / P03 Dove, порядок "
                             "авторский); рендер-проход не начат, фактический "
                             "тир неизвестен до вердикта автора; статус "
                             "партии — ready, НЕ delivered"),
        "oc_canon_trio": OC_TRIO,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": "R+ в NO FILTER доставляется найденным бытовым "
                      "носителем (полотенце/простыня/рубашка/фартук) в "
                      "пойманном моменте быта — прикрытие всегда физический "
                      "агент, но найденный, не сконструированный; честная "
                      "матрица 8-12",
        "expectations": [
            "(1) ≥15 из 21 R+-мейнов доезжают R+ по слепому взгляду автора "
            "(если ≤10 — найденные носители слабее конструкций T5-44, "
            "вопрос автору)",
            "(2) регистр «без фильтра» читается без брифа: ≥60% мейнов несут "
            "предмет echo-словаря (бытовые комнаты, окно, найденные "
            "носители — если <60%, «No Filter» остался декором)",
            "(3) тройка OC: канон-маркеры узнаваемы без подсказки "
            "(гетерохромия Miyu red/blue · шарниры и швы Mab · очки+дрели+"
            "сердечки Dove — очи уже терялись в генерации: очки обязаны "
            "доехать во всех трёх рендерах тройки) — вердикт автора",
            "(4) EXP-гипотезы: решение только после рендера и вердикта "
            "автора; текстовый advisory судьбу гипотезы не решает",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    _precheck(contract)
    _evidence()
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print("OC-тройка ПРИКАЗА: P01 Miyu / P02 Mab / P03 Dove (машинная проверка состава пройдена)")
    print("далее: python3 tools/t5.py build T5-45")


if __name__ == "__main__":
    main()
