#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_44.py — авторинг контракта T5-44 «IMAGINATION».

Дневной приказ автора 2026-12-08: новый батч и запуск THREAD5.
Тема: IMAGINATION · режим CLOCK · целевой формат R+.
Состав: 21 MAIN + 3 OC CANON + 9 EXP = 33.

Три тематических направления (по каждому: 7 MAIN + 1 OC + 3 EXP):
  · A. HIGH-END SWIMWEAR — выразительная архитектура купальника
    (P01–P07, OC-1 Sue, EXP P25–P27);
  · B. CHARACTER SHOWCASE / IMAGE EDITOR BANNER — художественный
    character-постер: имя-типографика, палитра, фон, рама (P08–P14,
    OC-2 Qwen, EXP P28–P30). НЕ игровой интерфейс: NEG-гарды против
    game UI / статов / гача-рангов — часть концепции;
  · C. EVA-INSPIRED PLUGSUIT — оригинальный пилотский костюм в духе
    Evangelion без IP-символики (P15–P21, OC-3 Nun Harrow,
    EXP P31–P33).

AUTHOR OVERRIDE (2026-12-08): тройка OC CANON утверждена окончательно —
  Sue (OCID 1) — HIGH-END SWIMWEAR;
  Qwen (OCID 25) — CHARACTER SHOWCASE BANNER;
  Nun Harrow (OCID 31) — EVA-INSPIRED PLUGSUIT.
Повторное подтверждение не запрашивается: author_directive проставлен
текстом приказа, locks тройки добавлены в data/appearance-locks.json
дословно из канона ядра и thread5/specs/oc-canon.json (PH-REWRITE Qwen,
рендер-лок Nun Harrow, канон Sue). Новых записей канона нет, внешность
не менялась.

Все 33 слота несут requested_rating = R+ как ЦЕЛЕВОЙ ИНТЕНТ:
  · R+ — заявка, не утверждение о готовом изображении;
  · actual_render_rating не заполняется до рендера и вердикта автора;
  · никаких автоматически присвоенных фактических R+;
  · R+ ≠ X и ≠ explicit-анатомия: носители — одежда/конструкция/поза/
    камера/подача (механика прикрытия в wardrobe — гейт prose);
  · жанр (VOLT/EXQUISITE/NICHE/OC/EXP) и рейтинг — разные измерения.

MAIN — 21 новая девушка из визуального фонда (character_id=None),
активные OC CANON в мейне не задействованы; новые записи канона не
создаются. EXP — 9 гипотез одной переменной с контролем (протокол H-23),
по три на направление.

Замороженные T5-42-beta и T5-43 не трогаются. Гейты — те же, что в
конвейере (core/batch.py): политика состава, post-flight уроки P03/P14/
колокольчик-расчёска, LIGHTS = TYPE NOT DEVICE, PROSE SUPPLEMENTS TAGS,
A+B-слой, окно ротации глубины 3 (T5-41/42-beta/43).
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

BDIR = ROOT / "batches" / "T5-44"
WIN_BATCHES = ["T5-41", "T5-42-beta", "T5-43"]   # окно глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

Q = "Extremely detailed, absurdly detailed, absurdres, intricate details"
STYLE = "stylized 2D anime face"

# Авторский приказ-оверрайд 2026-12-08: тройка утверждена окончательно.
AUTHOR_OVERRIDE = (
    "AUTHOR OVERRIDE 2026-12-08: тройка OC CANON T5-44 утверждена автором "
    "окончательно — Sue (OCID 1) HIGH-END SWIMWEAR / Qwen (OCID 25) "
    "CHARACTER SHOWCASE BANNER / Nun Harrow (OCID 31) EVA-INSPIRED "
    "PLUGSUIT; повторное подтверждение не запрашивается; locks — дословно "
    "из канона ядра и thread5/specs/oc-canon.json")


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
    n = int(sid[1:])
    if n <= 21:
        return "MAIN"
    if n <= 24:
        return "OC_CANON"
    return "EXP"


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT04", palette=None,
         affect="level-calm", beat="deal", family="chain", situation="",
         action="", char_name=None, hyp=None, second=None,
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
        "situation": situation, "action": action, "carrier_family": family,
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
        "id": sid, "concept_ref": sid, "genre": genre, "channel": "oc-rplus",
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


# ================================================================ 21 MAIN
# Направление A: HIGH-END SWIMWEAR (P01–P07) — архитектура купальника
# как главный носитель кадра; никаких «микробикини + мокрая ткань» ×9.

# P01 · новая · кольцевой хайнек (human) · R+
slot("P01", None, "VOLT", "R+", "towel-gate",
     "ВОРОТА ПОЛОТЕНЦА: КОЛЬЦА РАБОТАЮТ РАНЬШЕ ТКАНИ. СУММА 9: НОСИТЕЛЬ 2 (кольцевой хайнек-каркас) + ЭКСПОЗИЦИЯ 2 (крест-чашка, ничего под ней) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (ловля полотенца у груди) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая ткань) = 9. УТРО СДАЁТСЯ ПЕРВЫМ.",
     ["полотенце соскальзывает ровно на той секунде, когда она решила, что утро её",
      "кольца на спине нагрелись раньше воды — бассейн явно на её стороне"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["jet-black hime cut with blunt sidelocks", "jade-green eyes", "warm ivory skin"],
      "body": ["dancer-line grown build", "human"],
      "wardrobe": ["high-neck architectural one-piece with a brass ring-spine down the back, nothing underneath, covered nipples by the suit's cross-cup",
                   "bare shoulders above the high neck, high-cut legs reading bare thighs at the frame's base",
                   "wet clothes drying in the morning air, the ring line printing the spine"],
      "weave": ["the towel mid-slip, hauling the garment with both fists back against the chest before the ring-spine is fully shown, the morning pool deck holding its breath + upper body three-quarter"],
      "action": ["catching the towel at the chest line, knees slightly inward",
                 "one shoulder reading the halter's return line"],
      "scene": ["pool deck at first light, the water flat and unused",
                "the brass rings ticking warm as the sun reaches them"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "jade gaze flicking up mid-catch, brows level",
                "mouth at the start of an apology she won't finish"],
      "prose": ["the rings stay warm; the towel never had a chance"]},
     ["swimming cap", "flippers", "scuba gear", "wet t-shirt", "pool float"],
     pose_ref="PL291", light="LT05", palette="P233_SALT_SKIN_SUN",
     affect="caught-warm", beat="caught-in-the-middle", family="ring-spine-suit",
     situation="ловит соскальзывающее полотенце у груди на утренней террасе бассейна, кольца купальника на спине",
     action="тянет полотенце кулаками к груди, колени чуть внутрь",
     char_name="новая-01 · кольцевые ворота",
     ab_a="fabric-traces", ab_reg="B-balanced")

# P02 · новая · скользящий узел (cat-kin) · R+
slot("P02", None, "VOLT", "R+", "slip-knot",
     "УЗЕЛ ДЕРЖИТСЯ НА ЧУЖОМ ТЕРПЕНИИ. СУММА 9: НОСИТЕЛЬ 2 (моно с вырезанным бортом) + ЭКСПОЗИЦИЯ 2 (полка-крест, ничего под ней) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (ловля края узла) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая ткань) = 9. КОШКА СЧИТАЕТ ХОЗЯЙКУ ДОЛЖНИЦЕЙ.",
     ["узел отпустил ровно один виток — она разрешает, потому что утро тёплое",
      "хвост считает плитку кабаны: тук, тук, и ни одного лишнего движения"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper-brown hair in a choppy wolf cut with curtain bangs", "chartreuse cat eyes", "tawny skin"],
      "body": ["small cat ears set high in the copper hair", "long tail curled at the ankle",
               "small-proud grown build, human face", "cat-kin"],
      "wardrobe": ["matte plum monokini with a side-tie knot one pull loose, nothing underneath, covered nipples by the mono's carved shelf",
                   "the mono's straps covering the chest's bare line at the carved shelf, bare shoulders where the string runs behind the neck",
                   "the shelf's cleavage line honest at the turn, wet clothes drying in stripes"],
      "weave": ["one palm flat-catch of the slipped knot's edge at the hip, the cat's whole morning stretching through her wrists + close over the hip line"],
      "action": ["catching the knot's loose end between two fingers, hips set",
                 "a slow blink at the sun, tail tip ticking the lounger's edge"],
      "scene": ["cabana shade, water caustics crossing the mat in slow rungs",
                "an untouched drink sweating on the tile"],
      "camera": [cam("D3", "A08", "F3")],
      "style": [STYLE, "chartreuse gaze half-lidded over the shoulder, unbothered",
                "the mouth's small pride curving at one corner"],
      "prose": ["the knot was always one pull from gone"]},
     ["swimming cap", "flippers", "goggles", "wet t-shirt", "dog ears"],
     pose_ref="PL515", light="LT10", palette="P170_SEAFOAM_GLASS",
     affect="lazy-alert", beat="quiet-victory", family="side-tie-mono",
     situation="ловит край распускающегося бокового узла моно на кабанской тени, хвост на плитке",
     action="зажимает край узла двумя пальцами, бёдра в покое",
     char_name="новая-02 · скользящий узел",
     ab_a="fabric-traces", ab_reg="B-subtle")

# P03 · новая · жемчужные ярусы (shark-kin) · R+
slot("P03", None, "VOLT", "R+", "pearl-tier-set",
     "ЯРУСЫ СТРАДУЮТ ПЕРВЫМИ, ВЛАДЕЛИЦА — НИКОГДА. СУММА 9: НОСИТЕЛЬ 2 (ярусные лямки с жемчугом) + ЭКСПОЗИЦИЯ 2 (решётка ярусов, ничего под ней) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (подъём из воды на бортик) + КАМЕРА 1 + МАТЕРИАЛ 1 (вода листом) = 9.",
     ["жемчуг на лямках обсохнет первым — она никогда: акулы не спешат",
      "бортик тёплый только там, где её ладони уже побывали — суверенитет объявлен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["silver-grey hair cropped short at the nape", "dark slate eyes", "cool tan skin"],
      "body": ["dorsal fin ridge along the forearm", "streamlined river grown build", "human face", "shark-kin"],
      "wardrobe": ["scalloped swim set in deep teal, tiered shoulder straps strung with small pearls, nothing underneath, covered nipples by the tiered lattice",
                   "the tiered straps covering the chest's bare line in a lattice, bare shoulders through the tiers' open weave",
                   "the lattice's cleavage line honest at the rise, wet clothes in sheets where she climbs"],
      "weave": ["arms straight on the pool rim, body half-lifted from the water, one knee finding the tile, the pearl tiers catching the low sun + low three-quarter"],
      "action": ["push-up hold at the rim, shoulder blades reading the back line",
                 "water running off the fin ridge in one clean sheet"],
      "scene": ["the pool at low sun, the water flat behind her",
                "the rim's tile warm where her palms have claimed it"],
      "camera": [cam("D4", "A03", "F3")],
      "style": [STYLE, "slate gaze up and level, no hurry in it",
                "the grin of the pool's owner"],
      "prose": ["the pool yields; it always does"]},
     ["swimming cap", "flippers", "scuba gear", "diving board", "pool float"],
     pose_ref="PL94", light="LT02", palette="P151_MEGAMARE_BRINE",
     affect="gloating-calm", beat="initiative", family="pearl-tier-set",
     situation="поднимается из бассейна на бортик на прямых руках, жемчужные ярусы лямок в низком солнце",
     action="выталкивает себя из воды на бортик, вода стекает листом",
     char_name="новая-03 · жемчужные ярусы")

# P04 · новая · ветер и подъём (elf) · R+
slot("P04", None, "VOLT", "R+", "updraft-skirt",
     "ВЕТЕР ПРОСИТ ПОКАЗАТЬ — ЮБКА РЕШАЕТ, СКОЛЬКО. СУММА 9: НОСИТЕЛЬ 2 (майо с колокольной юбкой) + ЭКСПОЗИЦИЯ 2 (высокие вырезы под полётом ткани) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (прижим юбки двумя ладонями) + КАМЕРА 1 + МАТЕРИАЛ 1 (прозрачный креп) = 9.",
     ["юбка предложила ветер — она предложила счёт: два к одному в её пользу",
      "ухо ловит поток раньше юбки: эльфийский форсаж без магии"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["flax-blond hair in a crown braid over loose length", "moss-green eyes", "porcelain-pale skin"],
      "body": ["long tapered elf ears through the braid", "willow-line grown build", "elf"],
      "wardrobe": ["skirted maillot in blush crepe with a sheer belled swim-skirt, nothing underneath, covered nipples by the maillot's crossed front bands",
                   "the bands' straps covering the chest's bare line where they cross, bare shoulders at the dropped line",
                   "the high-cut line reading bare thighs where the skirt lifts, tight clothes of the crepe under the belled hem"],
      "weave": ["both palms pressing the belled skirt down against the boardwalk updraft, laughing down at the hem's argument, the wind reading gold at her ears + full figure mid-laugh"],
      "action": ["pressing the skirt down with both palms, elbows out",
                 "one bare foot set on the boardwalk's warm plank"],
      "scene": ["boardwalk pergola, leaf-light in moving coins across the deck",
                "the harbor's morning crowd off-frame behind the rail"],
      "camera": [cam("D5", "A04", "F2")],
      "style": [STYLE, "moss-green eyes bent with the laugh, cheeks round",
                "the grin open, unhurt by the wind"],
      "prose": ["the wind tries; the skirt keeps its own counsel"]},
     ["wet t-shirt", "swimming cap", "flippers", "seagull", "boardwalk fries"],
     pose_ref="PL63", light="LT07", palette="P227_ROSE_CHAMPAGNE",
     affect="laughing-warm", beat="expectation-inversion", family="updraft-skirt",
     situation="прижимает ладонями юбку майо против порыва ветра на досчатом променаде",
     action="жмёт юбку двумя ладонями, локти в стороны, смеётся вниз",
     char_name="новая-04 · ветер и подъём")

# P05 · новая · тюлевый прилив (jellyfish-kin) · R+
slot("P05", None, "VOLT", "R+", "tulle-tide",
     "ПРИЛИВ И ЮБКА — ОДНО МНЕНИЕ. СУММА 9: НОСИТЕЛЬ 2 (бодис с двойным тюлем) + ЭКСПОЗИЦИЯ 2 (двойная полоса тюля) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (подъём тюля у груди) + КАМЕРА 1 + МАТЕРИАЛ 1 (стекло-ирисценция) = 9. СВЕТ — ЕЁ И НИЧЕЙ.",
     ["тюль поднимается на полтакта позже волны — она позволяет и это",
      "капюшон светится ровно настолько, чтобы прилив считал её своей"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale seafoam hair drifting loose as if underwater", "moonstone-pale eyes", "glass-clear skin with a faint inner glow"],
      "body": ["translucent tulle dome-hood at the crown", "drifting tendril-strands at the nape",
               "glass-line grown build", "jellyfish-kin, human face"],
      "wardrobe": ["iridescent swim bodice under a sheer tulle dome-skirt, nothing underneath, covered nipples by the bodice's double tulle band",
                   "the bodice's straps covering the chest's bare line under the doubled tulle, bare shoulders through the hood's clear rim",
                   "the gathered line's cleavage honest under double tulle, tight clothes of the bodice under the loose tide"],
      "weave": ["gathering the tulle skirt's mid-lift with both hands at the chest line, the hood's drift holding the whole palette through itself + close over the gathered line"],
      "action": ["both hands gathering the tulle at the chest line, fingers spread to the count",
                 "the hood's slow drift a half-beat behind her lift"],
      "scene": ["the shallow lagoon shelf, tide in one slow sheet",
                "her own glow the cooler of the whole cove"],
      "camera": [cam("D3", "A02", "F6")],
      "style": [STYLE, "moonstone gaze through the tulle, unhurried",
                "the mouth's small patient curve"],
      "prose": ["the tide and the skirt agree on everything"]},
     ["scuba gear", "flippers", "wet t-shirt", "jellyfish stings", "sea urchin"],
     pose_ref="PL520", light="LT14", palette="P50_GLASS_AURORA",
     affect="wondering", beat="witness-object", family="tulle-dome",
     situation="собирает тюлевую юбку в подъём у груди на мелководье лагуны, капюшон дрейфует",
     action="собирает тюль двумя руками у линии груди, пальцы расставлены",
     char_name="новая-05 · тюлевый прилив")

# P06 · новая · кузнечная решётка (dragon-kin) · R+
slot("P06", None, "VOLT", "R+", "plunge-lattice",
     "РЕШЁТКА КРЕПЧЕ ЧЕШУИ. СУММА 9: НОСИТЕЛЬ 2 (крест-шнуровка поверх оникса) + ЭКСПОЗИЦИЯ 2 (глубокий вырез до клипа) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (клип на бедре) + КАМЕРА 1 + МАТЕРИАЛ 1 (матовый оникс) = 9.",
     ["шнуровка крест-накрест — единственная кладка, которую она признаёт",
      "клип щёлкает на счёт «смена»: утро в кузне начинается с дисциплины"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["smoked-garnet hair in a tight coil at the nape", "molten-amber eyes", "copper-warm scales at the cheekbones"],
      "body": ["two small curled horns at the hairline", "hourglass forge build", "human face", "dragon-kin"],
      "wardrobe": ["deep-plunge one-piece in matte onyx under a cross-laced underbust harness, nothing underneath, covered nipples by the harness's crossed lattice",
                   "the harness straps covering the chest's bare line in the cross, bare shoulders through the open frame",
                   "the plunge line's cleavage honest to the clip line, tight clothes of the onyx base"],
      "weave": ["one knee on the crate, mid-clipping the hip hardware home, the lattice's cross pulled one eyelet snug, forge-heat printing her silhouette from below + mid-thigh up from the side"],
      "action": ["clipping the hip harness home, one eyelet snug",
                 "the other hand flat on the crate's hot edge"],
      "scene": ["the forge deck's rail at morning shift, ember-warm air moving",
                "the harness rack's rows behind her, unclipped"],
      "camera": [cam("D4", "A03", "F3")],
      "style": [STYLE, "molten gaze down at the clip, precise",
                "mouth set at the next step of the plan"],
      "prose": ["the lattice holds whatever she decides to hold"]},
     ["dragon tail", "wings", "full plate armor", "wet t-shirt", "swimming cap"],
     pose_ref="PL175", light="LT11", palette="P180_COPPER_TONGUE",
     affect="workday-dry", beat="small-rebellion", family="plunge-lattice",
     situation="заклипсовывает бедро шнуровочной решётки на кузнечной палубе, одно колено на ящике",
     action="вщёлкивает клип на бедре, вытягивает крест шнуровки на один глазок",
     char_name="новая-06 · кузнечная решётка")

# P07 · новая · шёлковая гавань (dryad) · R+
slot("P07", None, "VOLT", "R+", "silk-harbor-wrap",
     "ШАЛЬ УХОДИТ — ГАВАНЬ ОСТАЁТСЯ. СУММА 9: НОСИТЕЛЬ 2 (глубокий бэкулесс под шёлком) + ЭКСПОЗИЦИЯ 2 (крест-халтер, ничего под ним) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (подбор полотна кулаками) + КАМЕРА 1 + МАТЕРИАЛ 1 (шёлк в локтях) = 9.",
     ["шёлк сдался на середине банта — она посчитала это честной сделкой",
      "листовые шпильки держат причёску лучше, чем шаль держалась за плечо"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["moss-dark green hair in a low chignon with leaf pins", "bark-brown eyes", "warm brown skin"],
      "body": ["faint bark grain along the collarbone", "full-drop grown build", "human face", "dryad"],
      "wardrobe": ["plunging backless suit in leaf dark under a long silk harbor-wrap sliding off both shoulders pooling in the elbows, nothing underneath, covered nipples by the suit's crossed halter bands",
                   "the halter's straps covering the chest's bare line where the wrap has left it, bare shoulders under the pooled silk",
                   "the halter's cleavage line set by the crossed bands, tight clothes of the leaf-dark base"],
      "weave": ["the wrap undone mid-bow, silk sliding off both shoulders to pool in her elbows, her stride carrying the whole harbor's morning + mid-thigh up over the shoulder"],
      "action": ["hauling the garment with both fists, the pooling ends up one wrap-turn",
                 "chin level, the leaf pins reading the light"],
      "scene": ["the marina's morning rail, yachts breathing at their lines",
                "the tea stand's steam crossing the planks"],
      "camera": [cam("D4", "A08", "F6")],
      "style": [STYLE, "bark-brown gaze ahead, unhurried as the tide",
                "the mouth's calm of an early errand"],
      "prose": ["the silk leaves; the morning stays"]},
     ["wet t-shirt", "beach ball", "flippers", "swimming cap", "ferry crowd"],
     pose_ref="PL565", light="LT05", palette="P93_GLASS_BELL_JAR",
     affect="errand-calm", beat="caught-in-the-middle", family="silk-harbor-wrap",
     situation="несёт собравшийся в локтях шёлк вдоль утренней марины, бант распущен на середине",
     action="тянет гарнит кулаками на один оборот, подбородок в уровень",
     char_name="новая-07 · шёлковая гавань",
     ab_a="fabric-traces", ab_reg="B-balanced")

# Направление B: CHARACTER SHOWCASE / IMAGE EDITOR BANNER (P08–P14) —
# художественный постер персонажа: имя-типографика, палитра, спроектиро-
# ванный фон, орнаментальная рама. НЕ игровой интерфейс: game UI / статы /
# гача-ранги — в NEG-гардах (концептуальная защита, не украшение).

# P08 · новая · VERA · deco-marquee · R+
slot("P08", None, "EXQUISITE", "R+", "deco-marquee",
     "МАРКИЗА ДЕКО: ИМЯ — ЭТО РАМА. СУММА 9: НОСИТЕЛЬ 2 (атласный бэкулесс байас-кроя) + ЭКСПОЗИЦИЯ 2 (крест-банты, ничего под ними) + КОМПОЗИЦИЯ 2 (ось имя-фигура) + ПОЗА 1 + КАМЕРА 1 + ТИПОГРАФИКА 1 = 9.",
     ["буквы её имени держат стену твёрже, чем портье — и она это знает",
      "веер рамы повторяет её локоть: дизайнеры отеля явно читали её биографию"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["cropped platinum bob with a glassy finger wave", "smoke-blue eyes", "cool ivory skin"],
      "body": ["river-line grown build", "human"],
      "wardrobe": ["bias-cut backless evening swimsuit in platinum satin, nothing underneath, covered nipples by the suit's crossed front bands",
                   "the bands' straps covering the chest's bare line rising to a halter knot, bare shoulders framing the cross",
                   "the crossed bands' cleavage line deliberate, tight clothes of the bias satin"],
      "weave": ["centered at the name wall's axis, one hand at the hip, the other arm raised along the frame's stepped fan, the lettering's shadow crossing her collarbone + full figure, centered"],
      "action": ["one hand set at the hip, elbow's angle echoing the frame",
                 "the other arm raised along the fan's step"],
      "scene": ["the lobby's name wall: VERA in bold serif lettering across the top third",
                "ornamental stepped-fan frame, backdrop panel in polished stone"],
      "camera": [cam("D5", "A01", "F1")],
      "style": [STYLE, "smoke-blue gaze level under the lettering, composed",
                "the mouth's clean line, hotel-lobby calm"],
      "prose": ["the name holds the door; she holds the name"]},
     ["swimming cap", "flippers", "wet t-shirt",
      "game UI, stat panel, rarity stars, HP bar, dialogue box, currency icons, buttons"],
     claimed=["artist name", "logo"],
     pose_ref="PL204", light="LT01", palette="P54_ART_DECO_PLATINUM",
     affect="marquee-calm", beat="initiative", family="deco-marquee",
     situation="держит ось постера у именной стены лобби, локоть повторяет веер рамы",
     action="одна рука на бедре, вторая поднята вдоль ступенчатого веера",
     char_name="новая-08 · VERA, deco-марки")

# P09 · новая · ARANEA · tarot-card-frame · R+
slot("P09", None, "EXQUISITE", "R+", "tarot-card-frame",
     "КАРТА, КОТОРУЮ ТЯНУТ ДРУГИЕ. СУММА 9: НОСИТЕЛЬ 2 (кружевной бодисют под собственной паутиной) + ЭКСПОЗИЦИЯ 2 (радиальный ярус) + КОМПОЗИЦИЯ 2 (рама карты) + ПОЗА 2 (арка на собственной нити) + КАМЕРА 1 = 9.",
     ["рама выросла из её же нити — карта держит себя сама",
      "номер карты оставили пустым: она отказалась быть разложенной по номеру"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ink-black hair drawn into a high loose coil", "pearl-white eyes", "pale grey skin"],
      "body": ["six small spinneret-silk arms folded at the shoulder blades",
               "arachne-kin, willow-line build, human face"],
      "wardrobe": ["black lace bodysuit under her own strung web-lace, nothing underneath, covered nipples by the bodysuit's lace lattice",
                   "the web's straps covering the chest's bare line in the radial tier",
                   "the lattice's cleavage line strung in pearls, midriff bare between the low line and the silk sash",
                   "tight clothes of the lace base under the strung tier"],
      "weave": ["kneeling upright inside the card's frame, spine arched back onto her own drawn silk, the radial threads reading her outline in gold + full figure, card-centered"],
      "action": ["spine arched back, palms braced on her own drawn silk",
                 "the small spinner arms feeding one gold thread to the frame"],
      "scene": ["the drawn card: ARANEA in the plate's title line",
                "ornamental frame of radial threads, the numbered edge left blank"],
      "camera": [cam("D5", "A01", "F1")],
      "style": [STYLE, "pearl-white gaze over the arched collarbone, level",
                "the mouth's still line of the held card"],
      "prose": ["the frame was hers before the ink dried"]},
     ["spider fangs", "web trap", "tarot numerals", "multiple extra legs",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL28", light="LT09", palette="P51_RAIN_STAINED_GLASS",
     affect="held-still", beat="witness-object", family="tarot-card-frame",
     situation="выгибается на собственной натянутой нити внутри рамы нарисованной карты",
     action="прогибается назад на ладонях, малые прядильные руки ведут нить к раме",
     char_name="новая-09 · ARANEA, рама карты")

# P10 · новая · FIORE · shoujo-splash · R+
slot("P10", None, "EXQUISITE", "R+", "shoujo-splash",
     "ОБЛОЖКА ПРИДУМАЛА ВЕТЕР РАНЬШЕ ПОГОДЫ. СУММА 9: НОСИТЕЛЬ 2 (свит-харт бодис под ленточным платьем) + ЭКСПОЗИЦИЯ 2 (банд на груди, ничего под ним) + КОМПОЗИЦИЯ 2 (скрипт по дуге взмаха) + ПОЗА 2 (взмах волос) + КАМЕРА 1 = 9.",
     ["лепестки летят по её расписанию — обложка экономит на погоде",
      "роза рамы раскрылась в левом верхнем: там, где подписывают отказы от скромности"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut hair mid-flip with soft face-framing strands", "dawn-brown doe eyes", "peach-warm skin"],
      "body": ["small deer ears through the flipping hair", "dappled flank freckles at the shoulders",
               "fragile-mid grown build", "deer-folk, human face"],
      "wardrobe": ["ribboned swim dress over a sweetheart swim bodice, nothing underneath, covered nipples by the bodice's sweetheart band",
                   "the bodice's straps covering the chest's bare line tied once at the collar bone, bare shoulders through the dropped line",
                   "the flip's hem reading bare thighs at the arc, wet clothes drying at the hem's edge"],
      "weave": ["hair mid-flip, both arms still high from the swing of it, petals lifting off the page with the strands, script lettering bending around the arc + upper body three-quarter"],
      "action": ["the flip's follow-through, wrists loose above the crown",
                 "one heel just leaving the ground with the turn"],
      "scene": ["cover splash: FIORE in flowing script lettering arched overhead",
                "petal drift, the rose border opening at the top left"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "doe eyes catching the flip's landing, bright",
                "the grin just behind the hair's arc"],
      "prose": ["the petals keep up; the name barely does"]},
     ["antlers", "deer skull", "swimming cap", "wet t-shirt",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL249", light="LT13", palette="P118_FIRST_FLOOR_LILAC",
     affect="petal-bright", beat="quiet-victory", family="shoujo-splash",
     situation="заканчивает взмах волос под аркой скриптового письма обложки, лепестки в воздухе",
     action="взмах волос на след-through, запястья свободно над головой",
     char_name="новая-10 · FIORE, сёдзё-обложка")

# P11 · новая · JUNO · vinyl-strut · R+
slot("P11", None, "EXQUISITE", "R+", "vinyl-strut",
     "КОНЦЕРТ ОКОНЧЕН — ПОХОДКА НЕТ. СУММА 9: НОСИТЕЛЬ 2 (крест-топ под мото-курткой) + ЭКСПОЗИЦИЯ 2 (крест-банд, ничего под ним) + КОМПОЗИЦИЯ 2 (кирпич и кегль) + ПОЗА 2 (выход в шаге) + КАМЕРА 1 = 9.",
     ["кирпич помнит её имя дольше, чем зал — кладка не аплодирует, кирпич держит",
      "штабельная типографика не боится дождя: они с ней одной породы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["steel-grey shag with one bleached streak", "amber eyes with round pupils", "olive tan skin"],
      "body": ["wolf ears flat-set in the shag", "light-sport grown build", "wolf-kin, human face"],
      "wardrobe": ["cropped moto jacket worn open over a crossed wrap swim top, nothing underneath, covered nipples by the wrap's crossed band",
                   "the wrap's straps covering the chest's bare line under the jacket, midriff bare where the crop ends",
                   "the crossed wrap's cleavage line at the jacket's open V, tight clothes of the swim top"],
      "weave": ["mid-stride out of the stage door, one palm trailing the door frame's edge, the exit's amber bar of light laid across her shoulders + full figure, canted"],
      "action": ["mid-stride, weight already past the door",
                 "one palm trailing the frame, fingers loose"],
      "scene": ["the stage door's alley wall: JUNO in tall slab lettering on the brick",
                "the band bill torn once across the top"],
      "camera": [cam("D5", "A09", "F4")],
      "style": [STYLE, "amber gaze off-frame ahead, done with the room",
                "the mouth's flat line of a set well played"],
      "prose": ["the set ended; the strut didn't"]},
     ["tail", "full moon", "microphone", "crowd",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL373", light="LT12", palette="P108_STAGEDIVE_CRIMSON",
     affect="set-done", beat="small-rebellion", family="vinyl-strut",
     situation="выходит в шаге из служебной двери под своим именем на кирпиче",
     action="выходит в шаге, ладонь скользит по краю дверной рамы",
     char_name="новая-11 · JUNO, винил-конверт")

# P12 · новая · PORCELLE · museum-plinth · R+
slot("P12", None, "EXQUISITE", "R+", "museum-plinth",
     "ЭКСПОНАТ УМЕЕТ ЖДАТЬ ДОЛЬШЕ МУЗЕЯ. СУММА 9: НОСИТЕЛЬ 2 (силк-бодис под кружевом наследия) + ЭКСПОЗИЦИЯ 2 (кружевная панель) + КОМПОЗИЦИЯ 2 (алтарь-ниша) + ПОЗА 1 (локоть и колени) + КАМЕРА 1 + ПЛИНТУС 1 = 9.",
     ["табличка перепутала её век — она не спорит: фарфору положено терпеть",
      "бархатный шнур на уровне колен: граница, которую никто не переходит дважды"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["powder-white hair set in hard marcel waves", "glass-blue eyes with painted lashes", "bisque-pale skin"],
      "body": ["visible ball-joints at the wrists and elbow",
               "porcelain-doll-kin, fragile-mid build, human face"],
      "wardrobe": ["heirloom lace slip-gown over a silk bodice, nothing underneath, covered nipples by the bodice's lace front panel",
                   "the bodice's straps covering the chest's bare line under the gown's deep fall",
                   "the lace panel's cleavage line at the bodice's top, midriff bare where the side slit reads",
                   "tight clothes of the bodice under the heirloom lace"],
      "weave": ["propped on one elbow on the velvet chaise, knees drawn, the gown's lace catching the skylight's flat noon, the rope's shadow at the frame's edge + mid-thigh up, framed"],
      "action": ["propped on one elbow, knees drawn to one side",
                 "one wrist's ball-joint reading the light, fingers curled off the cushion"],
      "scene": ["the gallery's alcove: PORCELLE on a small brass plaque under the frame",
                "velvet rope at the knee line, skylight flat overhead"],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE, "glass-blue gaze toward the rope, unhurried",
                "the painted mouth's set curve, museum-quiet"],
      "prose": ["the plaque gets her name wrong; the paint gets her right"]},
     ["cracked porcelain", "dust", "display case", "crowd",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL192", light="LT08", palette="P187_BONE_PORCELAIN",
     affect="museum-quiet", beat="waiting", family="museum-plinth",
     situation="лежит на локте на бархатном шезлонге в нише галереи, колени собраны",
     action="опирается на локоть, колени к боку, сустав кисти ловит свет",
     char_name="новая-12 · PORCELLE, плинт-музея")

# P13 · новая · CALLA REGINA · botanical-plate · R+
slot("P13", None, "EXQUISITE", "R+", "botanical-plate",
     "ВИД, ОПИСАННЫЙ ПО ПРАВИЛАМ, ВИДЕН ЛУЧШЕ. СУММА 9: НОСИТЕЛЬ 2 (лепестковый ворот под рукой мастера) + ЭКСПОЗИЦИЯ 2 (ярусное прикрытие) + КОМПОЗИЦИЯ 2 (ось планшета) + ПОЗА 1 (руки над головой) + КАМЕРА 1 + ГРАВЮРА 1 = 9.",
     ["латынь в титуле — единственный язык, на котором её имя не сокращают",
      "золотой столб света — единственный экспонат, которому разрешено её касаться"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["petal-pink hair in a low loose bun", "leaf-green eyes", "warm ivory skin"],
      "body": ["collar of small live petals at the throat", "soft-belly grown build",
               "flower-kin, human face"],
      "wardrobe": ["leaf-green petal-collar swim wrap over a petal swim base, nothing underneath, covered nipples by the petal collar's layered fall",
                   "the base's straps covering the chest's bare line between petal tiers, bare shoulders through the open collar",
                   "the collar's cleavage line at the layered edge, tight clothes of the stem-line base"],
      "weave": ["standing tall at the plate's axis, both arms raised and crossed above the head, the petal collar opening one tier on the held breath + full figure, centered"],
      "action": ["both arms crossed above the crown, torso long",
                 "the petal collar lifting one tier on the held breath"],
      "scene": ["the botanical plate: CALLA REGINA in engraved lettering at the bottom band",
                "one gold light shaft crossing the leaf background, ruled margins"],
      "camera": [cam("D5", "A01", "F1")],
      "style": [STYLE, "leaf-green gaze up the arm line, serene",
                "the mouth's soft set of a named species"],
      "prose": ["she grew into the name they gave her"]},
     ["bees", "swimming cap", "flippers", "wet t-shirt",
      "extra torches, extra candles, lamps, lanterns, chandeliers, duplicate light fixtures, floating light sources",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo", "gold light shaft"],
     pose_ref="PL05", light="LT07", palette="P45_FOREST_MIST_DAWN",
     affect="named-calm", beat="deal", family="botanical-plate",
     situation="стоит по оси ботанического планшета, руки скрещены над головой, ворот раскрывается",
     action="руки скрещены над головой, ворот-лепестки приподнимаются на вдохе",
     char_name="новая-13 · CALLA REGINA, планшет-гербарий")

# P14 · новая · SEPPIA · riso-card · R+
slot("P14", None, "EXQUISITE", "R+", "riso-card",
     "ДВЕ КРАСКИ, ОДИН ПРИЗРАК, БЕЗ ВОЗВРАТА. СУММА 9: НОСИТЕЛЬ 2 (бодисют под графическим слипом) + ЭКСПОЗИЦИЯ 2 (матовый банд) + КОМПОЗИЦИЯ 2 (дуотон и ореол) + ПОЗА 1 (взгляд через плечо) + КАМЕРА 1 + ШРИФТ-ПЛИТА 1 = 9.",
     ["ореол смещения у щеки — единственная неточность, которую она разрешает",
      "флуоро-розовый не пугает её призрака: оба слегка не отсюда"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["translucent grey hair drifting at the shoulders", "hollow-pale eyes with a violet cast", "colorless pale skin, half see-through"],
      "body": ["ghost-kin, glass-line build, human face",
               "the floor's pattern reading through one hand"],
      "wardrobe": ["oversized graphic slip over a plain bodysuit, nothing underneath, covered nipples by the bodysuit's matte band",
                   "the bodysuit's straps covering the chest's bare line at the slip's open side, bare shoulders through the dropped side",
                   "midriff bare under the slip's cropped hem, tight clothes of the bodysuit under the slip's drift"],
      "weave": ["chin hooked over the shoulder line, one brow arching the whole card's question, the duotone print misregistering one halo at her cheek + upper body three-quarter"],
      "action": ["chin hooked over the shoulder, weight on one hip",
                 "two fingers flipping the card's corner off-frame"],
      "scene": ["the riso card face: SEPPIA in slab lettering bottom-left",
                "fluoro pink and policy blue duotone, one misregister halo along the edge"],
      "camera": [cam("D3", "A08", "F3")],
      "style": [STYLE, "hollow-pale gaze back at the lens, one brow up",
                "the mouth's dry little smile, print-steady"],
      "prose": ["two inks, one ghost, no refunds"]},
     ["horror ghost", "chains", "screaming", "graveyard",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL205", light="LT03", palette="P211_RISO_DUOTONE",
     affect="print-dry", beat="expectation-inversion", family="riso-card",
     situation="оглядывается через плечо с приподнятой бровью на грани ризо-карточки",
     action="подбородок над линией плеча, два пальца подбрасывают угол карточки",
     char_name="новая-14 · SEPPIA, ризо-карточка")

# Направление C: EVA-INSPIRED PLUGSUIT (P15–P21) — оригинальный
# пилотский костюм: облегание как конструкция, членение материала,
# функциональные швы и панели, контрастные вставки; без IP-символики.

# P15 · новая · спинной стрип (human) · R+
slot("P15", None, "VOLT", "R+", "spine-stripe-suit",
     "ЛАЗНЕТО: ПОСЛЕДНИЙ ЗАМОК. СУММА 9: НОСИТЕЛЬ 2 (грудная пластина) + ЭКСПОЗИЦИЯ 2 (вырез-нотч, ничего под слоем) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (регулировка плечевого шва) + КАМЕРА 1 + МАТЕРИАЛ 1 (матовая запайка) = 9.",
     ["красная полоса по спине — единственная строка, которую она пишет за день",
      "плечевой шов щёлкнет с первого раза: она это обещала и пустой стойке"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-blonde hair in a regulation knot, two strands loose", "iron-grey eyes", "light tan skin"],
      "body": ["light-sport grown build", "human"],
      "wardrobe": ["matte-white pilot plugsuit with one signal-red spinal stripe, worn over bare skin, nothing underneath, tight clothes of the sealed layer",
                   "covered nipples by the chest plate's firm contour, the harness straps covering the chest's bare line over the plate",
                   "the plate's notch reading one cleavage line, the waist seal's midriff gap breathing with the task"],
      "weave": ["mid-adjusting the shoulder seal over one arm, chin tucked to the task, the spinal stripe dropping into the bay's rim light + mid-thigh up, over the shoulder"],
      "action": ["adjusting the shoulder seal one handed, elbow high",
                 "the other palm flat on the suit rack's rail"],
      "scene": ["the launch bay's mouth, rim light on the hatch ring",
                "the suit rack's empty slots behind her, hers the last hung"],
      "camera": [cam("D4", "A08", "F2")],
      "style": [STYLE, "iron-grey gaze at the seal's click, set",
                "the mouth's small exhale of a job half-done"],
      "prose": ["the seal takes; the bay holds its count"]},
     ["mecha", "giant robot", "helmet", "generic neon grid",
      "game UI, HUD panel, stat readout"],
     pose_ref="PL83", light="LT02", palette="P15_INDUSTRIAL_STEEL",
     affect="checklist-calm", beat="initiative", family="spine-stripe-suit",
     situation="регулирует плечевой шов плаксиьюта у входа в стартовый док, подбородок к задаче",
     action="правит плечевой шов одной рукой, локоть высоко",
     char_name="новая-15 · спинной стрип")

# P16 · новая · контр-чешуя (serpent-kin) · R+
slot("P16", None, "VOLT", "R+", "counter-scale-suit",
     "ЧЕРЕПИЦА ПРОТИВ ШЕЛА. СУММА 9: НОСИТЕЛЬ 2 (контр-чешуйные панели спины) + ЭКСПОЗИЦИЯ 2 (разрыв пластины) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (скрутка с волосами) + КАМЕРА 1 + МАТЕРИАЛ 1 (графит-глянец) = 9.",
     ["чешуя костюма идёт против направления её собственной — спорят красиво",
      "капли с волос падают по её расписанию: линька — дело интимное"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pooled-black hair wrung over one shoulder", "yellow-lantern eyes with a slit calm", "cool olive skin with fine scale-sheen at the jaw"],
      "body": ["serpent-kin, willow-line build, human face",
               "counter-scale panels along the spine of the suit"],
      "wardrobe": ["graphite plugsuit with counter-scale back panels, worn over bare skin, nothing underneath, tight clothes of the scale segment",
                   "covered nipples by the chest plate's counter-scale contour, the plate's straps covering the chest's bare line where the scales part",
                   "the plate's parting reading one cleavage line, midriff bared at the waist's scale gap"],
      "weave": ["torso twisted with the hair wrung over one shoulder, the counter-scale seams fanning at the waist's turn, one amber wash of the bay crossing her in halves + upper body, strict profile"],
      "action": ["torso twisted, both hands wringing the hair over one shoulder",
                 "the hair's tail flicking last drops"],
      "scene": ["the suit bay's amber wash, the deck grating underfoot",
                "the panel rack's rows reading her shadow in rungs"],
      "camera": [cam("D3", "A06", "F3")],
      "style": [STYLE, "eye level along the strict profile, patient",
                "the mouth's closed line, unbothered"],
      "prose": ["the scales run against the grain, on purpose"]},
     ["snake fangs", "full snake body", "coiled tail", "generic neon",
      "game UI, HUD panel"],
     pose_ref="PL35", light="LT01", palette="P238_BLUING_HEAT_SCALE",
     affect="shed-day", beat="small-rebellion", family="counter-scale-suit",
     situation="скручивается с отжатыми волосами на плече, панели спины костюма веером",
     action="выжимает волосы двумя руками над плечом, корпус в скрутке",
     char_name="новая-16 · контр-чешуя")

# P17 · новая · пылевая мембрана (moth-kin) · R+
slot("P17", None, "VOLT", "R+", "membrane-suit",
     "ОНА НЕ САДИТСЯ — ПЫЛЬ ЖДЁТ. СУММА 9: НОСИТЕЛЬ 2 (мембранные панели плеч) + ЭКСПОЗИЦИЯ 2 (плотный тыл груди) + КОМПОЗИЦИЯ 2 (топ-даун) + ПОЗА 2 (вис в сантиметре) + КАМЕРА 1 + МАТЕРИАЛ 1 (пылевой налёт) = 9.",
     ["крылья сданы в док — пыль осталась на службе",
      "мембраны дышат в такт трюму: они думают, что они парус"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dust-pale lavender hair, buzzed at the nape", "oil-spot dark eyes", "chalk-white skin"],
      "body": ["moth-kin, fragile-mid build, human face",
               "fine wing-dust shimmer at the forearms"],
      "wardrobe": ["dust-pale plugsuit with moth-membrane shoulder panels, worn over bare skin, nothing underneath, tight clothes of the membrane layer",
                   "covered nipples by the chest panel's dense weave, the weave's straps covering the chest's bare line at the panel join",
                   "the panel's notch reading one cleavage line, midriff bare at the membrane's waist break"],
      "weave": ["hovering on hands and knees a palm above the deck, the membrane panels breathing with the hold's air, dust rising off her in one slow sheet + top-down, small in the frame"],
      "action": ["hovering on hands and knees, one palm a hair above the deck",
                 "the membrane panels' slow breath keeping her lift"],
      "scene": ["the cargo hold's night wash, one panel seam live",
                "wing-dust hanging in the still air like weather"],
      "camera": [cam("D3", "A05", "F4")],
      "style": [STYLE, "oil-spot eyes up through the dust, patient",
                "the mouth's small hold of a secret weight"],
      "prose": ["she doesn't land; the dust waits for her"]},
     ["full butterfly wings", "moth swarm", "insect legs", "generic neon",
      "game UI, HUD panel"],
     pose_ref="PL364", light="LT03", palette="P158_INSECT_SHELL_IRIDESCENT",
     affect="hover-calm", beat="witness-object", family="membrane-suit",
     situation="висит на четвереньках в сантиметре от палубы грузового трюма, пыль листом",
     action="держит ладонь в сантиметре над палубой, мембраны дышат",
     char_name="новая-17 · пылевая мембрана")

# P18 · новая · ночная вахта (wolf-kin) · R+
slot("P18", None, "VOLT", "R+", "night-ops-suit",
     "ВАХТА ТИХАЯ — ОНА ВСЁ РАВНО ЕЁ СТОИТ. СУММА 9: НОСИТЕЛЬ 2 (грудная сбруя) + ЭКСПОЗИЦИЯ 2 (шов талии) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (спина к стеклу) + КАМЕРА 1 + МАТЕРИАЛ 1 (пепл-мат) = 9.",
     ["визор на воротнике — на всякий случай: ночь и так её цвет",
      "лунная полоса на палубе — единственный прожектор, который она терпит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-black hair in a tight braid over one shoulder", "green-gold night eyes", "grey-brown skin"],
      "body": ["wolf ears set into the braid's root",
               "light-sport build, human face", "wolf-kin"],
      "wardrobe": ["ash-grey night-ops plugsuit with an amber visor clipped at the collar, worn over bare skin, nothing underneath, tight clothes of the ops layer",
                   "covered nipples by the chest rig's firm panel, the rig's straps covering the chest's bare line at the panel edge",
                   "the waist seal's midriff gap, the leg seams reading thighs in the lean"],
      "weave": ["spine flat against the cockpit glass, palms pressed beside her hips, chin dipped, the night field laying one moon bar across the deck + mid-thigh up, from behind"],
      "action": ["spine flat to the glass, palms pressed beside the hips",
                 "chin dipped, ears reading the field's quiet"],
      "scene": ["the cockpit's night field beyond the glass, moonlit cool",
                "the deck's rail reading soft and out of focus in front"],
      "camera": [cam("D4", "A07", "F7")],
      "style": [STYLE, "one green-gold eye back over the shoulder, calm",
                "the mouth's even line of the mid-watch"],
      "prose": ["the watch is quiet; she keeps it anyway"]},
     ["full moon face", "daylight", "cockpit screens", "generic neon",
      "game UI, HUD panel, stat readout"],
     pose_ref="PL15", light="LT06", palette="P19_CINDER_SKY",
     affect="watch-quiet", beat="waiting", family="night-ops-suit",
     situation="стоит спиной к стеклу кабины, ладони прижаты к бортам, подбородок опущен",
     action="спина к стеклу, ладони у бёдер, одно ухо ловит тишину",
     char_name="новая-18 · ночная вахта")

# P19 · новая · роговой клиренс (oni-kin) · R+
slot("P19", None, "VOLT", "R+", "horn-clearance-suit",
     "ТРЕТИЙ ПОДХОД — И ГРЕБЕНЬ СДАЁТСЯ. СУММА 9: НОСИТЕЛЬ 2 (лаковая пластина) + ЭКСПОЗИЦИЯ 2 (вырез у ключицы) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (коленопреклонённый упор) + КАМЕРА 1 + МАТЕРИАЛ 1 (лак-глянец) = 9.",
     ["швы костюма обходят рога, как вежливые люди — по дуге",
      "красные нити на чёрном — её подпись без единого иероглифа"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["crimson hair in a high stub knot", "gold eyes with a flat calm", "warm red-tinted skin"],
      "body": ["two short horns through the knot's base",
               "soft-hourglass build, human face", "oni-kin"],
      "wardrobe": ["lacquer-black plugsuit with twin red accent seams, worn over bare skin, nothing underneath, tight clothes of the lacquer layer",
                   "covered nipples by the chest plate's black gloss, the plate's straps covering the chest's bare line between red seams",
                   "the plate's notch reading one cleavage line, midriff bared at the waist's red break"],
      "weave": ["kneeling with both palms flat on the deck plate, hips lifted, head level between the arms, the red seams reading the whole frame from below + mid-thigh up, from slightly below"],
      "action": ["both palms flat on the deck, hips lifted high",
                 "head level between the arms, breath at the count"],
      "scene": ["the gate hall's black stone, one ember edge at the far threshold",
                "the red seams doubling in the floor's polish"],
      "camera": [cam("D4", "A03", "F3")],
      "style": [STYLE, "gold gaze low and forward, banked",
                "the mouth's set line of the third set"],
      "prose": ["she counts her own reps; the hall counts with her"]},
     ["club weapon", "oni fangs", "crowd of oni", "generic neon",
      "game UI, HUD panel"],
     pose_ref="PL18", light="LT09", palette="P38_VOID_BLOOD_ACCENT",
     affect="set-three", beat="small-rebellion", family="horn-clearance-suit",
     situation="стоит на коленях в упоре, ладони на чёрной плите, бёдра подняты — третий подход",
     action="ладони плоско на плите, бёдра вверх, голова в уровень между рук",
     char_name="новая-19 · роговой клиренс")

# P20 · новая · док крыльев (harpy-kin) · R+
slot("P20", None, "VOLT", "R+", "wing-dock-suit",
     "КРЫЛЬЯ СДАНЫ — ПОЛЁТ НЕТ. СУММА 9: НОСИТЕЛЬ 2 (спинной док) + ЭКСПОЗИЦИЯ 2 (строп сбруи) + КОМПОЗИЦИЯ 2 (высота и канат) + ПОЗА 2 (вис на крюке) + КАМЕРА 1 + МАТЕРИАЛ 1 (сумеречный мат) = 9.",
     ["кран опускается за ней — жест вежливости, а не необходимости",
      "сложенное крыло щёлкает на счёт «причалено» — звук, который слышит только она"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["storm-grey hair blown back in a hard part", "vermilion eyes with a high wind squint", "bronze tan skin"],
      "body": ["wing-arms folded tight at the back dock",
               "dancer-line build, human face", "harpy-kin"],
      "wardrobe": ["flight plugsuit with a back wing-dock, the wing pair folded in, worn over bare skin, nothing underneath, tight clothes of the flight layer",
                   "covered nipples by the chest panel's harness line, the harness straps covering the chest's bare line at the clasp",
                   "the flight line's midriff gap at the dock's hold, the leg seams reading thighs in the swing"],
      "weave": ["hanging one-handed off the crane's hook cable, body arced, the dock's wing pair folding another notch with the swing, dusk laying one bar across her + full figure, aerial"],
      "action": ["one hand on the cable, body arced in the swing",
                 "the folded span closing another notch with the arc"],
      "scene": ["the crane arm over the dusk yard, cable drawn taut",
                "the yard's far work lights small and grounded"],
      "camera": [cam("D5", "A12", "F4")],
      "style": [STYLE, "vermilion eyes on the landing mark, narrowed",
                "the grin of the last run of the day"],
      "prose": ["the wings are docked; the glide isn't"]},
     ["separate bird wings", "feathers everywhere", "safety harness", "generic neon",
      "game UI, HUD panel"],
     pose_ref="PL371", light="LT02", palette="P66_DUSK_VERMILION",
     affect="last-run", beat="quiet-victory", family="wing-dock-suit",
     situation="висит на крюке крана над сумеречным двором, дугой тела ведя замах",
     action="одна рука на тросе, тело дугой, сложенное крыло догоняет замах",
     char_name="новая-20 · док крыльев")

# P21 · новая · угольный возврат (phoenix-kin) · R+
slot("P21", None, "VOLT", "R+", "ember-seam-suit",
     "ДВЕРЬ ГОРИТ ЗА СПИНОЙ — ОНА НЕ ТОРОПИТСЯ. СУММА 9: НОСИТЕЛЬ 2 (тлеющие кромки швов) + ЭКСПОЗИЦИЯ 2 (вырез у ворота) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (шаг через порог) + КАМЕРА 1 + МАТЕРИАЛ 1 (уголь-мат) = 9.",
     ["пепел на предплечьях — её вечерний дресс-код",
      "порог тлеет ровно до её шага: пожар дисциплинирован"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ember-orange hair in a loose high tail, tips smoking pale", "coal-dark eyes with an ember ring", "warm brown skin with a faint heat flush"],
      "body": ["phoenix-kin, hourglass build, human face",
               "fine ash down at the forearms"],
      "wardrobe": ["signal-orange plugsuit with ember-edge seams, worn over bare skin, nothing underneath, tight clothes of the ember layer",
                   "covered nipples by the chest plate's warm contour, the plate's straps covering the chest's bare line under the collar",
                   "the collar's notch reading one cleavage line, the waist seal's midriff gap at the threshold"],
      "weave": ["stepping back through the dock gate, one foot still on the threshold's ember line, the seams' edges catching like slow fuses + full figure, canted"],
      "action": ["one foot through the gate, weight still split",
                 "the trailing hand at the door's hot edge"],
      "scene": ["the dock gate framed in ember light, the bay's cool field beyond",
                "ash motes hanging in the door's warmth"],
      "camera": [cam("D5", "A09", "F2")],
      "style": [STYLE, "coal-dark gaze into the bay, ember ring lit",
                "the mouth's even line of a homecoming"],
      "prose": ["the door burns behind her; she doesn't hurry"]},
     ["fire bird", "full flames engulfing", "smoke alarm", "generic neon",
      "game UI, HUD panel"],
     pose_ref="PL385", light="LT11", palette="P165_COAL_EMBER",
     affect="homecoming", beat="expectation-inversion", family="ember-seam-suit",
     situation="переступает обратно через тлеющий порог дока, вес всё ещё на двух ногах",
     action="одна нога за порогом, вес раздвоен, ладонь на горячем краю",
     char_name="новая-21 · угольный возврат")

# ================================================================ 3 OC CANON
# AUTHOR OVERRIDE 2026-12-08: тройка утверждена автором окончательно —
# Sue (HIGH-END SWIMWEAR) / Qwen (CHARACTER SHOWCASE BANNER) /
# Nun Harrow (EVA-INSPIRED PLUGSUIT). Повторное подтверждение НЕ
# запрашивается: author_directive проставлен текстом приказа, locks
# тройки — дословно из канона (data/appearance-locks.json, добавлены
# приказом; канон персонажей не менялся, новых записей нет).

# P22 · OC-1 · HIGH-END SWIMWEAR · Sue · R+
slot("P22", "sue", "OC", "R+", "frost-halter",
     "ЗЕРКАЛО ВИДИТ ОБА ГЛАЗА — МИР ПОЛУЧАЕТ ОДИН. СУММА 9: НОСИТЕЛЬ 2 (асимметричный халтер-каркас) + ЭКСПОЗИЦИЯ 2 (крест-банд, ничего под ним) + КОМПОЗИЦИЯ 1 (зеркальный дубль спины) + ПОЗА 2 (фикс лямки за шеей) + КАМЕРА 1 + МАТЕРИАЛ 1 (морозный сатин) = 9.",
     ["повязка скрывает левый глаз — зеркало так не считает: у ателье свои законы оптики",
      "кольцо спины отражается раньше, чем она успела его оценить — зеркало немного спешит"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("sue"),
      "body": oc_body("sue"),
      "wardrobe": ["asymmetric halter swimsuit in frost lavender, nothing underneath, covered nipples by the halter's structured cross-band",
                   "the halter's straps covering the chest's bare line, bare shoulders where the route runs behind",
                   "the high-cut line reading thighs in the glass, tight clothes of the lavender shell"],
      "weave": ["back to the atelier mirror, glancing at the reflection over one shoulder, one hand mid-fix of the halter's strap route, the mirror holding the whole back line + upper body, mirror-doubled"],
      "action": ["one hand fixing the strap's route behind the neck",
                 "the glance back at the glass over one shoulder"],
      "scene": ["the atelier's fitting corner, mirror pane tall, frost drapery folded back",
                "the sample rack's clips reading lavender in the glass"],
      "camera": [cam("D3", "A11", "F8")],
      "style": [STYLE, "soft purple gaze finding the lens in the glass, level",
                "the mouth's small verdict on the fit"],
      "prose": ["the mirror sees both eyes; the world gets one"]},
     ["swimming cap", "flippers", "wet t-shirt", "two eyepatches", "large breasts"],
     pose_ref="PL133", light="LT13", palette="P07_FROST_LAVENDER",
     affect="fit-verdict", beat="caught-in-the-middle", family="frost-halter",
     situation="проверяет маршрут лямки халтера за шеей по зеркалу ателье, повязка отражается в стекле",
     action="правит лямку за шеей одной рукой, взгляд в зеркало через плечо",
     char_name="Sue (OC CANON)",
     directive=AUTHOR_OVERRIDE)

# P23 · OC-2 · CHARACTER SHOWCASE BANNER · Qwen · R+
slot("P23", "qwen", "OC", "R+", "dawn-marquee",
     "РЯДЫ НЕ СХОДЯТ — УЗЕЛ СХОДИТ. СУММА 9: НОСИТЕЛЬ 2 (узел блузы на ширину слипа) + ЭКСПОЗИЦИЯ 2 (собранный узел, ничего под ним) + КОМПОЗИЦИЯ 2 (ось имя-фигура-нить) + ПОЗА 1 (дар на ладонях) + КАМЕРА 1 + ТИПОГРАФИКА 1 = 9.",
     ["узел отпустил ровно одну ширину — она посчитала и разрешила",
      "хвост-противовес держит стойку лучше любого учителя осанки"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("qwen"),
      "body": oc_body("qwen"),
      "wardrobe": ["tie-front blouse knotted at the sternum over a satin skirt, the knot loosened one slip's width, nothing underneath, covered nipples by the knot's gathered hold",
                   "straps covering the chest's bare line one slip's width, bare shoulders through the blouse's dropped line",
                   "the knot's loosened cleavage line, tight clothes of the charged satin"],
      "weave": ["presenting the golden thread spool in both open palms at the banner's axis, the smoke-grey tail set as her counterweight behind, dawn lettering catching the thread's gold + mid-thigh up, centered"],
      "action": ["both open palms carrying the spool at the chest line",
                 "the tail's counter-set holding the whole stance true"],
      "scene": ["the dawn atelier's name wall: QWEN in tall clean serif lettering",
                "honey and amber panels, the thread rack's gold catching the light"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "amber fox-patient gaze at the lens, round pupils steady",
                "the mouth's small pride at the even rows"],
      "prose": ["the rows never slip; the knot did"]},
     ["nine tails", "multiple tails", "microbikini", "wet t-shirt",
      "game UI, stat panel, rarity stars"],
     claimed=["artist name", "logo"],
     pose_ref="PL581", light="LT05", palette="P169_HONEY_COGNAC",
     affect="spool-proud", beat="deal", family="dawn-marquee",
     situation="подносит катушку золотой нити на открытых ладонях у именной стены рассветного ателье",
     action="несёт катушку на двух ладонях, хвост-противовес держит стойку",
     char_name="Qwen (OC CANON)",
     directive=AUTHOR_OVERRIDE)

# P24 · OC-3 · EVA-INSPIRED PLUGSUIT · Nun Harrow · R+
slot("P24", "nun-harrow", "OC", "R+", "urushi-plugsuit",
     "МОЛИНИЯ НЕ ЗНАЕТ ПСАЛМОВ — ОНА УЧИТ. СУММА 9: НОСИТЕЛЬ 2 (грудная пластина урбши-лака) + ЭКСПОЗИЦИЯ 2 (нотч ворота на одну ступень) + КОМПОЗИЦИЯ 1 (строгий профиль дока) + ПОЗА 2 (борьба с молнией) + КАМЕРА 1 + МАТЕРИАЛ 1 (лак-глянец) = 9.",
     ["молния упирается в последний дюйм — она уже прочла этому дюйму три псалма",
      "вуаль снята по уставу R+, очки не снимаются никогда — это не обсуждалось ни разу"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nun-harrow"),
      "body": oc_body("nun-harrow"),
      "wardrobe": ["modular pilot plugsuit in lacquer-black with vermilion edges, the collar's crescent clasp open one notch, over bare skin, nothing underneath, tight clothes of the sealed layer",
                   "covered nipples by the chest plate's firm contour, straps covering the chest's bare line under the notch",
                   "one cleavage line at the open notch, the waist seal's midriff gap at the zipper fight"],
      "weave": ["both hands at the back zipper that will not climb the last inch, elbows in, one small frown of effort, the crescent clasp holding the collar's line + upper body, strict profile"],
      "action": ["both hands at the stuck zipper behind, elbows in",
                 "the small frown of effort holding the profile's line"],
      "scene": ["the dock chapel's quiet mouth, one ember edge at the threshold",
                "the psalter open on the crate, ribbon out"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "amber-bronze gaze sideways through the smoke glass, patient",
                "the frown dissolving at the zip's give"],
      "prose": ["the zipper resists; the habit didn't"]},
     ["no glasses", "full nun habit", "game UI, HUD panel", "generic neon",
      "exposed wires"],
     pose_ref="PL246", light="LT11", palette="P217_URUSHI_LACQUER",
     affect="zipper-patience", beat="master's-error", family="urushi-plugsuit",
     situation="борется с застрявшей молнией плаксиьюта за спиной у тихого дока-часовни, псалтырь на ящике",
     action="обе руки на молнии за спиной, локти внутрь, хмурится маленькой хмуростью",
     char_name="Nun Harrow (OC CANON)",
     directive=AUTHOR_OVERRIDE)


# ================================================================ 9 EXP
# Девять гипотез одной переменной с контролем (протокол H-23): по три на
# направление. Победитель определяется ТОЛЬКО рендером и вердиктом автора
# — текстовый advisory судьбу гипотезы не решает.

# P25 · EXP-swim-1 · архитектура прикрытия
slot("P25", None, "EXP", "R+", "arch-shelf-set",
     "КОСТЮМ ДЕРЖИТ САМ — РУКИ СВИДЕТЕЛИ. СУММА 9: НОСИТЕЛЬ 2 (полка-каркас корал-сета) + ЭКСПОЗИЦИЯ 2 (полка-линия, ничего под ней) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (руки за спиной) + КАМЕРА 1 + МАТЕРИАЛ 1 (корал-мат) = 9.",
     ["руки убраны за спину не для скромности — чтобы не мешать эксперименту",
      "полка держит то, что обычно держат ладони — и делает это без вопросов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["burnt-orange hair in a short blunt cut", "sea-grey eyes", "warm tan skin"],
      "body": ["hourglass build", "human"],
      "wardrobe": ["structured coral swim set whose shelf alone carries the cover, nothing underneath, covered nipples by the shelf's carved line",
                   "straps covering the chest's bare line at the shelf's join, bare shoulders above the shelf",
                   "the shelf's cleavage line honest, tight clothes of the set's base"],
      "weave": ["hands clasped behind the back, chest set forward onto the suit's own architecture, the shelf's line carrying the whole claim + mid-thigh up, centered"],
      "action": ["hands clasped behind the back, chest carried by the suit alone",
                 "the chin set at the horizon of the deck"],
      "scene": ["the test deck's plain wall, no props: the suit is the experiment",
                "one deck stripe running level behind her"],
      "camera": [cam("D4", "A01", "F1")],
      "style": [STYLE, "sea-grey gaze level, the experiment's calm",
                "mouth at the count of one"],
      "prose": ["the suit carries it; the hands are witness"]},
     ["bra", "top", "crossed arms", "swimming cap", "flippers"],
     pose_ref="PL52", light="LT04", palette="P80_SALT_APPETITE",
     affect="test-calm", beat="waiting", family="arch-shelf-set",
     situation="держит грудь только архитектурой полки купальника, руки за спиной — тест носителя",
     action="руки за спиной, грудь на каркасе полки, подбородок в уровень",
     char_name="новая-25 · тест архитектуры",
     hyp={"hypothesis_id": "H-swim-architecture",
          "statement": "прикрытие, несомое конструкцией купальника, читается увереннее прикрытия руками",
          "variable": "носитель прикрытия: конструкция купальника (руки за спиной)",
          "control": "тот же сет с руками, добавленными к прикрытию (двойной носитель, ручная вариация)",
          "expectation": "в чистой конструкции силуэт и вырезы читаются дизайном; при добавлении рук силуэт путается — руки спорят с архитектурой"})

# P26 · EXP-swim-2 · материал той же конструкции
slot("P26", None, "EXP", "R+", "material-twin-set",
     "ОДИН КРОЙ — ТРИ КОЖИ. СУММА 9: НОСИТЕЛЬ 2 (крест-банд базовой конструкции) + ЭКСПОЗИЦИЯ 2 (мокрая карта швов) + КОМПОЗИЦИЯ 1 + ПОЗА 1 (сидя на борту) + КАМЕРА 1 + МАТЕРИАЛ 2 (мокрая лайкра против матового близнеца) = 9.",
     ["близнец на плечиках сохнет с достоинством — у неё такой же крой, но другая кожа",
      "мокрая ткань не врёт: каждая карта шва теперь подсвечена"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["pale gold hair in a single braid over the shoulder", "river-green eyes", "light olive skin"],
      "body": ["long tapered elf ears", "willow-line build", "elf"],
      "wardrobe": ["the base construction in wet lycra, nothing underneath, covered nipples by the construction's cross-band",
                   "straps covering the chest's bare line at the band's join, the cross-band's cleavage line honest",
                   "wet clothes printing the construction's every seam, thighs bare at the tailgate's edge"],
      "weave": ["seated on the marina's dropped tailgate, heels tapping the bumper, palms planted behind, the wet fabric reading every seam of the design + mid-thigh up, three-quarter"],
      "action": ["seated on the tailgate's edge, heels tapping",
                 "palms planted behind, spine long"],
      "scene": ["the marina lot at noon, the hulls' shadows short",
                "the construction's twin on a hanger beside her, dry matte"],
      "camera": [cam("D4", "A02", "F3")],
      "style": [STYLE, "river-green gaze on the dry twin, comparing",
                "the mouth's level line of a judge"],
      "prose": ["same cut, other skin: the argument is the fabric's"]},
     ["swimming cap", "flippers", "wet t-shirt", "bra", "top"],
     pose_ref="PL132", light="LT08", palette="P17_DESERT_BLEACH",
     affect="judge-calm", beat="confusion", family="material-twin-set",
     situation="сидит на опущенном борту марины в мокрой лайкре той же конструкции, что и сухой близнец на плечиках",
     action="стучит пятками по бамперу, ладони позади, спина прямая",
     char_name="новая-26 · тест материала",
     hyp={"hypothesis_id": "H-swim-material",
          "statement": "одна и та же конструкция читается разными материалами как разные купальники",
          "variable": "материал: мокрая лайкра (рендер) против матового неопрена и рифлёного трикотажа (ручные вариации)",
          "control": "та же конструкция в базовом плоском хлопке (ручная вариация)",
          "expectation": "лайкра даёт блик-путь по швам, неопрен — скульптуру, трикотаж — бытовой регистр; хлопковый контроль теряет выразительность"})

# P27 · EXP-swim-3 · камера на той же конструкции
slot("P27", None, "EXP", "R+", "camera-gate-set",
     "ПОЗА НИ ПРИ ЧЁМ — РЕШАЕТ ЛИНИЯ КАМЕРЫ. СУММА 9: НОСИТЕЛЬ 2 (крест-банд матового сета) + ЭКСПОЗИЦИЯ 2 (банд-линия) + КОМПОЗИЦИЯ 1 (нейтральная стойка) + ПОЗА 0 (контроль) + КАМЕРА 2 (гейт бедра против уровня воды) + МАТЕРИАЛ 1 = 9.",
     ["стойка — ноль, всё остальное — адрес камеры",
      "вода снизу и брус перил: два разных купальника из одного"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["storm-grey hair tied in a salt knot", "black-grey eyes", "cool tan skin"],
      "body": ["fin ridge at both forearms", "streamlined river build", "shark-kin, human face"],
      "wardrobe": ["the control construction in matte teal, nothing underneath, covered nipples by the construction's cross-band",
                   "straps covering the chest's bare line at the band's join, the band's cleavage line level",
                   "tight clothes of the matte base, thighs bare at the rail's line"],
      "weave": ["standing level at the deck's edge, weight even, arms relaxed, the rail's line cutting the frame at the hip line and the water's level below + full figure, hip-height gate"],
      "action": ["standing level, weight even on both feet",
                 "arms relaxed at the sides, breath at the rail's count"],
      "scene": ["the same deck rail, the same suit: the camera is the whole experiment",
                "the pool's still water reading her double below"],
      "camera": [cam("D5", "A14", "F2")],
      "style": [STYLE, "black-grey gaze ahead, neutral as the control",
                "mouth at rest, the experiment's zero"],
      "prose": ["nothing moves but the camera's line"]},
     ["swimming cap", "flippers", "goggles", "bra", "top"],
     pose_ref="PL01", light="LT12", palette="P32_VOID_ICE",
     affect="control-zero", beat="expectation-inversion", family="camera-gate-set",
     situation="стоит в нейтральной стойке у перил в контрольном сете — эксперимент ведёт линия камеры",
     action="нейтральная стойка, вес ровный, руки вдоль тела",
     char_name="новая-27 · тест камеры",
     hyp={"hypothesis_id": "H-swim-camera",
          "statement": "читаемость конструкции купальника зависит от линии камеры сильнее, чем от позы",
          "variable": "камера: гейт на линии бедра (A14, рендер) против уровня воды (A13, ручная вариация)",
          "control": "та же пара в нейтральной стойке с фронтальной камерой (ручная вариация)",
          "expectation": "гейт бедра читает вырезы и линии бёдер, уровень воды — верхнюю кромку и отражение; фронтальный контроль теряет обе читаемости"})

# P28 · EXP-banner-1 · масштаб и положение имени
slot("P28", None, "EXP", "R+", "name-scale-wall",
     "ИМЯ — ЭТО ПОТОЛОК ИЛИ ПОДПИСЬ? СУММА 9: НОСИТЕЛЬ 2 (крест-бодис колонны) + ЭКСПОЗИЦИЯ 2 (банд-линия) + КОМПОЗИЦИЯ 2 (кегль против фигуры) + ПОЗА 1 (рука на рельсе) + КАМЕРА 1 + ТИПОГРАФИКА 1 = 9.",
     ["буквы в верхней трети — и фигура сразу вдвое важнее своего роста",
      "рельса шрифта на уровне бедра — она держится за типографику, как за перила"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark walnut hair in a low twist", "sepia-brown eyes", "warm sand skin"],
      "body": ["river-line build", "human"],
      "wardrobe": ["column swim dress in inked linen, nothing underneath, covered nipples by the dress's crossed bodice",
                   "straps covering the chest's bare line at the bodice's cross, bare shoulders through the column's line",
                   "the bodice's cleavage line set by the cross, tight clothes of the linen's line"],
      "weave": ["standing at the column's axis, one palm settling on the lettering's rail, the name's tall caps running the whole upper band over her head + full figure, lead room"],
      "action": ["one palm settling on the letter rail at the hip",
                 "the spine reading the column's straight line"],
      "scene": ["the test wall: RILL in tall caps across the upper third",
                "the figure below at half the letter height, the letter rail's shadow crossing her forearm"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "sepia gaze up at the cap line, measuring",
                "mouth at the scale's quiet count"],
      "prose": ["the name is the ceiling; she is the proof"]},
     ["game UI, stat panel, rarity stars", "microscopic text", "paragraph text",
      "swimming cap", "wet t-shirt"],
     claimed=["artist name", "logo"],
     pose_ref="PL466", light="LT01", palette="P210_SEPIA_CARD",
     affect="scale-count", beat="initiative", family="name-scale-wall",
     situation="стоит у оси тестовой стены, крупные литвы имени занимают верхнюю треть над ней",
     action="ладонь на шрифтовой рельсе у бедра, позвоночник по линии колонны",
     char_name="новая-28 · тест масштаба имени",
     hyp={"hypothesis_id": "H-banner-name-scale",
          "statement": "масштаб и положение имени меняют иерархию постера сильнее, чем поза фигуры",
          "variable": "положение/масштаб имени: верхняя треть крупным кеглем (рендер) против линии за силуэтом (ручная вариация)",
          "control": "тот же кадр с именем-минимумом в углу (ручная вариация)",
          "expectation": "крупное имя сверху делает постер афишей, имя за фигурой — витриной персонажа; угловой минимум теряет постерность"})

# P29 · EXP-banner-2 · организация фона
slot("P29", None, "EXP", "R+", "backdrop-split",
     "ПЛОСКОСТЬ ПРОТИВ РЕШЁТКИ. СУММА 9: НОСИТЕЛЬ 2 (планкет фартинга под воротником) + ЭКСПОЗИЦИЯ 2 (планш-линия) + КОМПОЗИЦИЯ 2 (раскол фона надвое) + ПОЗА 1 (колено на стремянке) + КАМЕРА 1 = 9.",
     ["глубина слева, иконность справа: стремянка — граница двух идеологий",
      "книжные корешки рифмуются с её косичками — фон выбрал её сам"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["soft grey hair in twin buns with a blunt fringe", "dark button eyes", "pale pink skin"],
      "body": ["mouse ears through the buns", "small-proud build, human face", "mouse-kin"],
      "wardrobe": ["peter-pan collar swim frock in navy, nothing underneath, covered nipples by the frock's buttoned placket",
                   "straps covering the chest's bare line under the collar's frame, bare shoulders at the dropped line",
                   "midriff bare at the frock's short hem, tight clothes of the frock's base"],
      "weave": ["on the rolling ladder's third rung, one knee hooked on the rail, chin at the shelf's edge, the whole backdrop a rhythm of shelf spines behind her + mid-thigh up, over the shoulder"],
      "action": ["one knee hooked on the ladder rail, one hand on the shelf",
                 "the chin at the spine's edge, reading"],
      "scene": ["two backdrops split by the ladder: one plane of flat deep blue",
                "one wall of shelf spines in rows",
                "the ladder's brass rail cutting the middle"],
      "camera": [cam("D4", "A08", "F5")],
      "style": [STYLE, "button eyes on the spine's title, absorbed",
                "the mouth's small o of a found thing"],
      "prose": ["the shelf talks; the flat plane listens"]},
     ["game UI, stat panel, rarity stars", "swimming cap", "wet t-shirt", "cat",
      "heavy book avalanche"],
     claimed=["artist name", "logo"],
     pose_ref="PL130", light="LT15", palette="P104_HUSH_GREEN",
     affect="spine-reading", beat="witness-object", family="backdrop-split",
     situation="стоит коленом на стремянке между двумя фонами: плоская синь и стена книжных корешков",
     action="колено на рельсе стремянки, ладонь на полке, подбородок у корешка",
     char_name="новая-29 · тест фона",
     hyp={"hypothesis_id": "H-banner-backdrop",
          "statement": "фон организует контраст и дистанцию просмотра: плоскость даёт иконность, решётка — глубину",
          "variable": "фон: сплошная доминантная плоскость против ритмичной решётки стеллажа",
          "control": "тот же ракурс на нейтральном сером фоне (ручная вариация)",
          "expectation": "плоскость читается иконой, решётка — историей; серый контроль теряет обе"})

# P30 · EXP-banner-3 · рамка против открытой композиции
slot("P30", None, "EXP", "R+", "doorway-frame-test",
     "РАМКА ПРОСИТ — ПУСТОТА ОТВЕЧАЕТ. СУММА 9: НОСИТЕЛЬ 2 (крест-перед слипа) + ЭКСПОЗИЦИЯ 2 (полоса переда) + КОМПОЗИЦИЯ 2 (полная рама против открытого кадра) + ПОЗА 1 (ладонь на стекле) + КАМЕРА 1 = 9.",
     ["полная рама — коллекционная карточка, пустая стена — обложка",
      "её отражение в стекле — второй аргумент в споре о рамках"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chocolate-brown hair in a curtain fringe", "soft hazel eyes", "freckled ivory skin"],
      "body": ["deer ears through the fringe", "fragile-mid build, human face", "deer-folk"],
      "wardrobe": ["slip swim dress in smoked chartreuse, nothing underneath, covered nipples by the slip's crossed front",
                   "straps covering the chest's bare line at the cross, bare shoulders through the dropped line",
                   "the cross's cleavage line honest, tight clothes of the slip's line"],
      "weave": ["one palm on the glass pane, gaze level past it, the doorway's full carved frame holding her whole figure inside it + upper body three-quarter, framed"],
      "action": ["one palm flat on the pane, fingers spread",
                 "the gaze level past the glass, waiting out the frame"],
      "scene": ["the doorway test: one full ornamental frame carved round the pane, the room beyond open and plain",
                "the glass reading one soft ghost of her"],
      "camera": [cam("D3", "A10", "F5")],
      "style": [STYLE, "hazel gaze past the pane, patient with the frame",
                "mouth's soft line, doorway-quiet"],
      "prose": ["the frame asks; the plain room answers"]},
     ["game UI, stat panel, rarity stars", "wet t-shirt", "swimming cap", "antlers",
      "crowd"],
     claimed=["artist name", "logo"],
     pose_ref="PL322", light="LT03", palette="P247_PIETRA_DURA_INLAY",
     affect="frame-patience", beat="quiet-victory", family="doorway-frame-test",
     situation="стоит за стеклянной створкой с полной орнаментальной рамой, ладонь на стекле",
     action="ладонь на стекле, пальцы расставлены, взгляд сквозь раму",
     char_name="новая-30 · тест рамки",
     hyp={"hypothesis_id": "H-banner-frame",
          "statement": "полная орнаментальная рамка и открытая композиция дают два разных жанра постера",
          "variable": "наличие рамки: полная резная рама (рендер) против открытой композиции (ручная вариация)",
          "control": "тот же кадр с рамкой, обрезанной на четверть (ручная вариация)",
          "expectation": "полная рама собирает карточку-коллекционку, открытый кадр дышит обложкой, обрезанная рама читается недоделанностью"})

# P31 · EXP-plug-1 · сегментация панелей
slot("P31", None, "EXP", "R+", "segment-map-suit",
     "КРУПНЫЙ ПАНЕЛЬ — КОСТЮМ, МЕЛКИЙ — ТЕКСТУРА. СУММА 9: НОСИТЕЛЬ 2 (грудная пластина) + ЭКСПОЗИЦИЯ 2 (нотч пластины) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (упор у панели) + КАМЕРА 1 + МАТЕРИАЛ 1 (глянец-лёд) = 9.",
     ["близнец с мелким членением висит рядом — спор решит рендер, не спор",
      "большая панель ведёт себя как лист брони: ей идёт командовать"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["iron-filed grey hair in a standard cut", "flat blue eyes", "neutral tan skin"],
      "body": ["light-sport build", "human"],
      "wardrobe": ["segmented test plugsuit in glacier white, the panels cut large at the torso, worn over bare skin, nothing underneath, tight clothes of the panel layer",
                   "covered nipples by the chest panel's firm contour, the panel's straps covering the chest's bare line at the join",
                   "the panel notch reading one cleavage line, midriff bare at the segment break"],
      "weave": ["on hands and knees at the open wiring panel, screwdriver flat on the palm, spine reading one long line, the suit's big segments fanning at the waist + mid-thigh up, three-quarter"],
      "action": ["on hands and knees at the panel, screwdriver flat on the palm",
                 "the spine's long line carrying the segment map"],
      "scene": ["the test bay's open wiring panel, deck grating",
                "the twin suit's small-segment variant hung beside"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "flat blue gaze on the panel's work, unbothered",
                "mouth at the next screw's count"],
      "prose": ["big panels read a suit; small ones read a texture"]},
     ["game UI, HUD panel", "generic neon", "mecha", "wires everywhere", "helmet"],
     pose_ref="PL347", light="LT04", palette="P166_GLACIER_STEEL",
     affect="panel-work", beat="small-rebellion", family="segment-map-suit",
     situation="работает на четвереньках у открытой кабельной панели, крупные панели торса веером у талии",
     action="упор на ладони и колени, отвёртка плашмя на ладони, спина одной линией",
     char_name="новая-31 · тест сегментации",
     hyp={"hypothesis_id": "H-plug-segmentation",
          "statement": "чем крупнее панели членения, тем яснее силуэт читается как конструкция костюма",
          "variable": "сегментация: крупные панели (рендер) против мелкого членения (ручная вариация)",
          "control": "та же базовая форма без членения — гладкий слой (ручная вариация)",
          "expectation": "крупные панели читаются костюмом-конструкцией, мелкое членение уходит в текстуру, гладкий контроль — в бельевой регистр"})

# P32 · EXP-plug-2 · геометрия швов
slot("P32", None, "EXP", "R+", "seam-vector-suit",
     "ДИАГОНАЛЬ ВЕДЁТ ГЛАЗ — ГОРИЗОНТАЛЬ ДЕРЖИТ. СУММА 9: НОСИТЕЛЬ 2 (контраст-швы по торсу) + ЭКСПОЗИЦИЯ 2 (блок груди) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (складка в пояс) + КАМЕРА 1 + МАТЕРИАЛ 1 (сланец-кость) = 9.",
     ["швы растянулись до предела и не соврали — карта фигуры честная",
      "горизонтальный близнец лежит рядом: его линия — тишина, её — вектор"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["indigo-black hair in a squared-off cut", "acid gold eyes", "cool grey skin"],
      "body": ["two horn nubs filed blunt at the hairline",
               "soft-hourglass build, human face", "oni-kin"],
      "wardrobe": ["seam-test plugsuit in slate and bone, diagonal contrast-seams across the torso, worn over bare skin, nothing underneath, tight clothes of the seam layer",
                   "covered nipples by the chest block's firm edge, the block's straps covering the chest's bare line",
                   "one cleavage line at the block's notch, midriff bare at the fold"],
      "weave": ["standing folded at the hips, both hands reaching toward the deck, the diagonal seams stretching to their farthest read across her back + mid-thigh up, from above"],
      "action": ["torso folded at the hips, hands reaching to the deck",
                 "the diagonal seams at full stretch across the back"],
      "scene": ["the seam room's low platform, one chalk circle",
                "the horizontal-block twin suit hung beside"],
      "camera": [cam("D4", "A04", "F3")],
      "style": [STYLE, "acid gold eyes down through the fold, steady",
                "the mouth's line holding the stretch's count"],
      "prose": ["the seam knows the body; the fold proves it"]},
     ["game UI, HUD panel", "generic neon", "oni fangs", "club", "mecha"],
     pose_ref="PL25", light="LT01", palette="P142_CHECKER_SLATE",
     affect="stretch-count", beat="deal", family="seam-vector-suit",
     situation="складывается в поясе, дотягиваясь до палубы, диагональные контраст-швы в предельном чтении",
     action="корпус в складке, руки тянутся к палубе, швы в предельном растяжении",
     char_name="новая-32 · тест геометрии швов",
     hyp={"hypothesis_id": "H-plug-seams",
          "statement": "геометрия швов и цветовых блоков ведёт взгляд по фигуре: диагональ против горизонтали",
          "variable": "шов-геометрия: диагональные контраст-швы (рендер) против горизонтальных блоков (ручная вариация)",
          "control": "те же блоки без контраст-шва (ручная вариация)",
          "expectation": "диагональ ведёт взгляд и удлиняет, горизонталь стабилизирует и приземляет; без контраста костюм читается одним куском"})

# P33 · EXP-plug-3 · поза под технический силуэт
slot("P33", None, "EXP", "R+", "straddle-read-suit",
     "СТОЙКА ЗАКРЫВАЕТ ШОВ — СТРАДЛ ОТКРЫВАЕТ. СУММА 9: НОСИТЕЛЬ 2 (пластина груди в индиго) + ЭКСПОЗИЦИЯ 2 (бедро на перекладине) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (страдл на перекладине) + КАМЕРА 1 + МАТЕРИАЛ 1 (серебро-нить) = 9.",
     ["прямая стойка на фото рядом — та же женщина в два раза скромнее",
      "перекладина держит её вес, швы держат её тайну: договорились"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rook-black hair in a feathered shag", "ice-grey eyes", "wind-brown skin"],
      "body": ["wing-arms folded tight at the back dock",
               "dancer-line build, human face", "harpy-kin"],
      "wardrobe": ["straddle-test plugsuit in night indigo with silver-thread seams, worn over bare skin, nothing underneath, tight clothes of the test layer",
                   "covered nipples by the chest panel's firm contour, straps covering the chest's bare line",
                   "the midriff gap at the rung's hold, thighs at the straddle's read"],
      "weave": ["mid-climb the rail ladder, one rung held between the knees, looking down at the lens, the suit's hip seams opening at the straddle's read + full figure, from slightly below"],
      "action": ["one rung held between the knees, weight sunk",
                 "looking down the ladder's line at the lens"],
      "scene": ["the test rig's rail ladder, the bay's flat field behind",
                "the straight-stance twin photo pinned at the ladder's foot"],
      "camera": [cam("D5", "A03", "F3")],
      "style": [STYLE, "ice-grey gaze down the rung line, level",
                "the mouth's set line of the mid-climb"],
      "prose": ["the pose opens the seam the stance kept shut"]},
     ["game UI, HUD panel", "generic neon", "separate bird wings", "mecha",
      "safety net"],
     pose_ref="PL191", light="LT12", palette="P22_VOID_INDIGO",
     affect="climb-set", beat="small-rebellion", family="straddle-read-suit",
     situation="сидит верхом на перекладине тестовой лестницы, швы бёдер в открытом чтении",
     action="перекладина между колен, вес просел, взгляд вниз по линии лестницы",
     char_name="новая-33 · тест позы силуэта",
     hyp={"hypothesis_id": "H-plug-pose",
          "statement": "поза-геометрия раскрывает членение костюма сильнее, чем прямая стойка",
          "variable": "поза: страдл-опора на перекладине (рендер) против прямой стойки (ручная вариация)",
          "control": "та же пара в зеркальном дубле (ручная вариация)",
          "expectation": "страдл раскрывает швы бёдер и панель торса, стойка закрывает членение; зеркало проверяет, не в позе ли вся заслуга"})

# ================================================================ контракт

OC_TRIO = {
    "status": "CONFIRMED BY AUTHOR OVERRIDE 2026-12-08 (повторное подтверждение "
              "не запрашивается)",
    "trio": [
        {"slot": "P22", "direction": "HIGH-END SWIMWEAR", "character_id": "sue",
         "name": "Sue", "ocid": 1, "full_locks": True,
         "why": "платиновый белый твин-понитейл + фиолетовый правый глаз под "
                "медицинской повязкой левого — морозная зима купальника "
                "frost-lavender; узкая рама FAM-B B3 держит архитектуру "
                "халтера без конфликтов канона; зеркало ателье удваивает "
                "строп-маршрут спины"},
        {"slot": "P23", "direction": "CHARACTER SHOWCASE BANNER",
         "character_id": "qwen", "name": "Qwen", "ocid": 25, "full_locks": True,
         "why": "PH-REWRITE 2026-11-13 — её PH-промпт уже постер: золотая "
                "нить, медовые хвостики, амбер-взгляд, хвост-противовес; "
                "баннер-направление использует её собственные ряды золотой "
                "нити как элемент дизайна; R03 Kitsune лок соблюдён "
                "(один дымчато-серый хвост)"},
        {"slot": "P24", "direction": "EVA-INSPIRED PLUGSUIT",
         "character_id": "nun-harrow", "name": "Nun Harrow", "ocid": 31,
         "full_locks": True,
         "why": "рендер-лок T5-32 P29: волны под вуалью, круглые дымчатые "
                "очки (любовь автора — не снимаются), полумесяц на лбу, "
                "алый псалтырь; вуаль снимается в R+-регистре (канон), "
                "лак-чёрный плаксиьют с вермильон-кромками несёт её "
                "монашескую дисциплину в пилотский регистр"},
    ],
    "source": "приказ-оверрайд автора 2026-12-08; locks — дословно из канона "
              "ядра и thread5/specs/oc-canon.json (PH-REWRITE Qwen, "
              "рендер-лок Nun Harrow, канон Sue)",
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
        "# T5-44 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор); камера/взгляд/мимика поддерживают пару (см. "
        "reports/ab-layer-proposal.md). Регулировка силы B относительно A: "
        "B-subtle (поза тихая, сигнал ведёт) · B-balanced (усиливают друг "
        "друга) · B-dominant (поза-локомотив, сигнал — акцент). Пары без "
        "эротического сигнала помечены «—»: тематический слот, A+B не нужен.",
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
    return f"""# T5-44 — БРИФ · «IMAGINATION» (V2 BETA, RENDER READY)

Заказ автора (день 2026-12-08): новый батч IMAGINATION и запуск THREAD5.
Три направления: HIGH-END SWIMWEAR / CHARACTER SHOWCASE BANNER (НЕ игровой
интерфейс) / EVA-INSPIRED PLUGSUIT (оригинальный дизайн без IP). Все 33
слота — requested_rating = R+ как ЦЕЛЕВОЙ ИНТЕНТ (не утверждение о рендере;
фактический тир — только по вердикту автора). Режим CLOCK. Состав строго
21 MAIN + 3 OC CANON + 9 EXP.

## СТАТУС: PASS · RENDER READY — AWAITING AUTHOR RENDER PASS

OC-тройка подтверждена приказом-оверрайдом автора (Sue / Qwen /
Nun Harrow — повторное подтверждение не запрашивается, author_directive
проставлен текстом приказа). Рендер-проход не начат; actual_render_rating
не заполнен ни у одного слота — вердикт автора единственный судья факта.

## КАСТ (21 MAIN — визуальный фонд, НЕ активные OC)

21 новая девушка, character_id=null: направления A/B/C по семь слотов.
Расы/кины: human ×5, elf ×2, cat-kin, shark-kin ×2, jellyfish-kin,
dragon-kin, dryad, arachne-kin, deer-folk ×2, wolf-kin ×2, porcelain-doll,
flower-kin, ghost-kin, mouse-kin, serpent-kin, moth-kin, oni-kin ×2,
harpy-kin ×2, phoenix-kin — 12+ рас, монокультур нет; телосложения из
bodytypes фонда; палитры фонда, не в окне ротации. Активные OC в мейне
запрещены политикой состава (конвейер, обойти нельзя).

## OC CANON — AUTHOR OVERRIDE (окончательно)

- P22 HIGH-END SWIMWEAR → **Sue** (OCID 1): халтер-каркас в
  frost-lavender, зеркало ателье, повязка левого глаза в отражении;
- P23 CHARACTER SHOWCASE BANNER → **Qwen** (OCID 25): PH-REWRITE — её
  собственная золотая нить как элемент баннера, имя QWEN в шрифтовой оси,
  хвост-противовес держит стойку;
- P24 EVA-INSPIRED PLUGSUIT → **Nun Harrow** (OCID 31): лак-чёрный
  плаксиьют с вермильон-кромками, вуаль снята (R+-устав канона), очки и
  полумесяц всегда, псалтырь на ящике.

## EXP (9 гипотез одной переменной, протокол H-23)

Swimwear: H-swim-architecture (конструкция против рук) · H-swim-material
(мокрая лайкра / неопрен / трикотаж) · H-swim-camera (гейт бедра против
уровня воды). Banner: H-banner-name-scale (кегль и положение имени) ·
H-banner-backdrop (плоскость против решётки) · H-banner-frame (полная рама
против открытой композиции). Plugsuit: H-plug-segmentation (крупные панели
против мелких) · H-plug-seams (диагональ против горизонтали) ·
H-plug-pose (страдл-опора против стойки). Победитель — только рендер и
вердикт автора.

## R+ — честность (все 33 слота)

Заявка ≠ факт: фактический тир неизвестен до вердикта автора
(rating_evidence в каждом слоте: сигналы advisory-анализа + сработавшие
полы приказа). R+ ≠ X и ≠ explicit-анатомия: носители — конструкция
одежды, прикрытие (covered nipples-механика в wardrobe), поза, камера,
подача. Жанр (VOLT/EXQUISITE/NICHE/OC/EXP) и рейтинг — разные измерения.

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-41/42-beta/43: {len(win['poses'])} поз ·
{len(win['palettes'])} палитр · {len(win['y_cards'])} Y-карт — не задеты
(проверено конвейером и билдером). Y-карты не используются (weave —
авторские клейма), 33 позы — реальные PL-id каталога, 33 палитры — фонда.

## ТЕМА-СЛОВА

- легально как предметы: swimwear, halter, side-tie knot, ring hardware,
  swim dress, plunge, satin, silk, ribbon, name lettering, ornamental
  frame, backdrop panel, plugsuit, chest plate, spine seal, panel, seam,
  zipper, strap, thread spool, gold light shaft;
- никогда (IP / анти-UI): NERV, Evangelion, EVA-01, Rei Ayanami, Asuka
  Langley, gacha, rarity stars, HP bar, stat panel, game UI, dialogue box —
  0 в POS; гард-строки против game UI идут в NEG banner-слотов.

## ЧТО ДАЛЬШЕ (автор)

1. Рендер T5-44.md (копировалка POS/NEG целиком) — по слотам или блоками;
2. смотреть ab-pairs.md при выборе — B обязана усиливать A;
3. EXP-варианты гипотез — ручные вариации по control-описаниям;
4. вердикты в batches/T5-44/verdicts.md (LAB): фактический тир +
   судьба гипотез; никаких автоматических R+.
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (как в T5-43): если контракт уже существует и
    # несёт author_directive или статус релиза — генератор не источник
    # истины, повторный прогон только по прямому приказу автора.
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _released = any(c.get("author_directive") for c in _live.get("concepts", [])
                        if c.get("class") == "OC_CANON")
        if _released or "RENDER READY" in (_live.get("authoring_status") or ""):
            raise SystemExit(
                "ОТКАЗ: batches/T5-44/contract.json уже существует и подтверждён "
                "(author_directive / RENDER READY). Повторная генерация сотрёт "
                "подтверждение и правки. Если автор приказал пересобрать с нуля — "
                " удали гард в tools/build_t5_44.py main() сознательно.")
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"), cls.count("EXP")) == (21, 3, 9)
    # MAIN — фонд-сборка: никаких активных OC в мейне
    for c in concepts:
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"
        assert c["character_name"], f"{c['id']}: без имени"
    # тройка — AUTHOR OVERRIDE: author_directive у всех, locks у всех
    trio = [c for c in concepts if c["class"] == "OC_CANON"]
    assert len(trio) == 3 and all(c.get("author_directive") for c in trio)
    assert all(cc.has_full_locks(c["character_id"]) for c in trio), "тройка без полных locks"
    assert [c["character_id"] for c in trio] == ["sue", "qwen", "nun-harrow"]
    # все 33 слота — R+ как заявленный интент
    assert all(c["exposure_intent"] == "R+" for c in concepts), "не все слоты R+"
    assert all(s["claim"] == "R+" for s in slots), "не все claim R+"
    # ни один слот не несёт фактического рейтинга (его ставит только автор)
    assert all(s.get("actual_render_rating") is None for s in slots)
    # EXP: гипотезы у всех, одна переменная с контролем
    for c in concepts:
        if c["class"] == "EXP":
            assert c.get("exp_hypothesis"), f"{c['id']}: EXP без гипотезы"
            h = c["exp_hypothesis"]
            assert h.get("variable") and h.get("control"), f"{c['id']}: гипотеза без переменной/контроля"
    cell_fill()
    contract = {
        "batch_id": "T5-44",
        "title": "IMAGINATION",
        "mode": "CLOCK",
        "target_style": "R+ (заявленный интент всех 33 слотов; жанр и рейтинг — разные измерения)",
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — PASS · RENDER READY: OC-тройка подтверждена "
                              "приказом-оверрайдом автора 2026-12-08 (Sue/Qwen/"
                              "Nun Harrow); рендер-проход не начат, фактический "
                              "тир неизвестен до вердикта автора"),
        "oc_canon_trio": OC_TRIO,
        "theme": {
            "name": "IMAGINATION",
            "axioms": [
                "КОНСТРУКЦИЯ-ПЕРВАЯ: купальник, баннер и плаксиют — инженерия, а не раздевание: бретели, панели, швы и вырезы несут кадр раньше тела",
                "ПРИКРЫТИЕ — ФИЗИЧЕСКИЙ АГЕНТ: каждый R+-носитель — конкретная механика материала (узел, крест, панель, лямка), не абстрактная смелость",
                "ИМЯ-КАК-ДИЗАЙН: banner-кадр строится вокруг одного имени и палитры персонажа — рекламный постер, не игровой интерфейс",
                "ОБОЛОЧКА-КАК-КУРС: plugsuit читается членением материала, контрастными панелями и функциональными швами; облегание — конструкция, а не голая кожа",
            ],
            "anti": [
                "generic neon / generic cyberpunk: светящиеся контуры без смысла",
                "игровой UI: статы, уровни, HP-полоски, звёзды редкости, гача-ранги, валюта, меню и псевдо-HUD",
                "формула «микробикини + мокрая ткань» на девяти слотах подряд",
                "NERV/EVA-символика и готовые костюмы героинь: plugsuit — оригинальный дизайн, узнаваемый по общей эстетике, но самостоятельный",
                "нечитаемая генеративная типографика: максимум одно корректное имя и минимум второстепенного текста",
            ],
            "promise": "IMAGINATION — витрина воображения: каждый кадр — придуманная вещь (костюм, постер, оболочка), поданная как высокая мода",
            "echo_vocabulary": [
                "swimwear", "halter", "side-tie knot", "ring hardware", "swim dress",
                "plunge", "satin", "silk", "ribbon", "name lettering",
                "ornamental frame", "backdrop panel", "plugsuit", "chest plate",
                "spine seal", "seam map", "wing dock", "thread spool",
            ],
            "theme_words": {
                "legal_as_object": [
                    "swimwear", "halter", "side-tie knot", "ring hardware",
                    "swim dress", "plunge", "satin", "silk", "ribbon",
                    "name lettering", "ornamental frame", "backdrop panel",
                    "plugsuit", "chest plate", "spine seal", "panel", "seam",
                    "zipper", "strap", "thread spool", "gold light shaft",
                ],
                "never": [
                    "NERV", "Evangelion", "EVA-01", "Rei Ayanami",
                    "Asuka Langley", "gacha", "rarity stars", "HP bar",
                    "stat panel", "game UI", "dialogue box",
                ],
            },
        },
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": "R+ в IMAGINATION доставляется придуманной вещью: "
                      "конструкцией купальника, постером-баннером и панелью "
                      "плаксиьюта — прикрытие всегда физический агент "
                      "(узел/крест/панель/лямка), честная матрица 8–12",
        "expectations": [
            "(1) ≥15 из 21 R+-мейнов доезжают R+ по слепому взгляду автора "
            "(если ≤10 — носители IMAGINATION слабее бездны T5-43, вопрос автору)",
            "(2) баннеры: имя читается как имя персонажа, НЕ как игровой UI "
            "— ≥5 из 11 banner-слотов (OC+MAIN+EXP) без правки текста",
            "(3) купальники: конструкция читается с первого взгляда — "
            "≥14 из 11 swimwear-слотов (OC+MAIN+EXP) держат бретели/узлы/"
            "ярусы как архитектуру, не как случайную ткань",
            "(4) плаксиюты: членение и панели читаются конструкцией костюма, "
            "не голой кожей и не generic cyberpunk — ≥14 из 11 plug-слотов "
            "(OC+MAIN+EXP)",
            "(5) тройка OC: канон-маркеры узнаваемы без подсказки "
            "(повязка Sue / хвост+уши Qwen / очки+полумесяц Nun Harrow) — "
            "вердикт автора по рендеру",
            "(6) EXP-гипотезы: решение только после рендера и вердикта "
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
    print("OC-тройка: AUTHOR OVERRIDE — Sue / Qwen / Nun Harrow (подтверждена)")
    print("далее: python3 tools/t5.py build T5-44")


if __name__ == "__main__":
    main()
