#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_42.py — авторинг контракта T5-42 «DUNGEON DUNGEON» (V2 Beta).

EXECUTION MODE §4: первый реальный результат — полноценный предварительный батч.
Тема: DUNGEON DUNGEON · режим CLOCK · целевой стиль R+ VOLT.
Состав: 21 MAIN + 3 OC CANON + 9 EXP = 33.

FROZEN (post-flight 2026-12-06): партия T5-42 заморожена приказом автора
после рендеров — этот скрипт БОЛЬШЕ НЕ ПИШЕТ batches/T5-42-beta/contract.json.
Он остаётся справочником авторинга и носителем фиксов пост-флайта:
  · compact(protect=...) — компактизация не обрезает обязательные признаки
    внешности (essential appearance locks) — цветовые переходы и подписи
    конечностей сохраняются ЦЕЛИКОМ;
  · oc_identity/oc_body — для персонажа с locks юниты идут ДОСЛОВНО из
    data/appearance-locks.json (каждый признак — отдельный POS-юнит);
  · будущие партии: состав MAIN — из визуального фонда, не из активных
    OC CANON (data/cast-policy.json, core/policy.py validate_cast); перед
    сборкой — policy.validate_future_contract (камера×действие и др.).

Weave: legacy Y-карты — дословно из фонда (клеймо 1:1, вычитается в рантайме);
новые рецепты — авторские тексты в пустых направлениях фонда (A09/A13/A14/F4/F5…).
Каждая концепция: ситуация-глагол + драм-бит + носитель-семья + клетка D×A×F.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import characters as cc  # noqa: E402
from core import visual as vv  # noqa: E402

BDIR = ROOT / "batches" / "T5-42-beta"
WIN_BATCHES = ["T5-39", "T5-40", "T5-41"]

CORE = cc.load_core()
PROJ = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
WINDOW = vv.rotation_window(WIN_BATCHES)

Q = "Extremely detailed, absurdly detailed, absurdres, intricate details"
STYLE = "stylized 2D anime face"


def render_tags(cid):
    return PROJ[cid]["render_tags"]


def y_weave(yid):
    card = vv.y_card(yid)
    assert card, f"карты {yid} нет в фонде"
    assert yid not in WINDOW["y_cards"], f"{yid} в окне ротации"
    return card["pattern"]


def cam(shot, angle, framing):
    L = vv.ladders()
    parts = [L["framings"][framing]["pos"], L["shots"][shot]["pos"], L["angles"][angle]["pos"]]
    return ", ".join(parts)


# обратный индекс: pos-фрагмент → код (гарантия клетка рецепта == камера POS)
_L = vv.ladders()
_REV = {}
for _k, _f in _L["framings"].items():
    _REV[_f["pos"]] = _k
for _k, _f in _L["shots"].items():
    _REV[_f["pos"]] = _k
for _k, _f in _L["angles"].items():
    _REV[_f["pos"]] = _k


def cell_from_camera(pos_camera):
    """Клетка D×A×F из текста camera-поля (одиночный источник истины).

    Подстрочный матч (фрагменты лестниц содержат запятые — сплит наивен).
    """
    def find(prefix):
        for frag, code in _REV.items():
            if code.startswith(prefix) and frag in pos_camera:
                return code
        return None
    f, d, a = find("F"), find("D"), find("A")
    assert d and a and f, f"клетка не разобралась: {pos_camera}"
    return d, a, f


_STRIP_TAIL = {"into", "with", "at", "the", "of", "in", "on", "to", "a", "an",
               "by", "from", "and", "or", "deep", "slightly", "fading",
               "turning", "reading", "worn", "held", "caught", "long"}


def compact(tags, limit=7, protect=()):
    """Компактизация канон-тега: провенанс в скобках вырезается, хвост после
    тире срезается, предел limit слов; висячие предлоги/обрывки и неполные
    запятые-сегменты обрубаются (полный тег — в ядре).

    protect (post-flight T5-42): фразы, которые НЕЛЬЗЯ обрезать —
    обязательные признаки внешности (essential appearance locks).
    Юнит, содержащий защищённую фразу, выпускает её ОТДЕЛЬНЫМ POS-юнитом
    дословно (цветовые переходы сохраняются целиком), остаток юнита
    компактизируется как обычно. Хвост после тире не срезается, если
    задевает защищённую фразу.
    """
    protect = [p for p in protect if p]
    out = []
    for t in tags:
        hit = next((p for p in protect if p.lower() in t.lower()), None)
        if hit:
            # обязательный признак — отдельным юнитом, ДОСЛОВНО и ЦЕЛИКОМ
            out.append(hit)
            # остаток — обычная компактизация (без защищённой фразы)
            rest = re.sub(re.escape(hit), " ", t, flags=re.I)
            rest = re.sub(r"\s{2,}", " ", rest).strip(" ,;")
            rest_words = rest.split()
            if len(rest_words) >= 3:  # обрывки короче трёх слов — мусор
                out.extend(compact([rest], limit))
            continue
        t = re.sub(r"\([^)]*\)", " ", t)
        # хвост после тире срезается, только если не задевает защищённую фразу
        if "—" in t and not any(p.lower() in t.split("—", 1)[1].lower() for p in protect):
            t = t.split("—")[0]
        words = [w for w in t.split() if w not in {",", ";", ":"}]
        truncated = len(words) > limit
        words = words[:limit]
        while words and words[-1].strip(",;").lower() in _STRIP_TAIL:
            words = words[:-1]
        phrase = " ".join(words).strip(",;")
        if truncated and "," in phrase:
            segs = phrase.split(",")
            while len(segs) > 1 and len(segs[-1].strip().split()) <= 1:
                segs.pop()
            phrase = ",".join(segs).strip(", ")
        out.append(phrase)
    return [u for u in out if u]  # пустых юнитов нет: обрывок ≠ юнит


def oc_identity(cid):
    """Identity-юниты POS. Персонаж с essential locks (post-flight T5-42):
    юниты идут ДОСЛОВНО из data/appearance-locks.json — каждый обязательный
    признак отдельным юнитом, БЕЗ компактизации (обрезка канона = регрессия).
    Персонаж без locks — компактизация legacy-тегов как раньше."""
    locks = cc.appearance_locks(cid)
    if locks:
        return list(locks["identity_units"])
    return compact(render_tags(cid)[:3])


def oc_body(cid, limit=6):
    """Body-юниты POS. С locks — дословно (подписи конечностей и расовых
    признаков не теряются); без locks — компактизация legacy-тегов как
    раньше (обязательных locks у персонажа нет — protect применяется
    композитором будущего слота из данных партии)."""
    locks = cc.appearance_locks(cid)
    if locks:
        return list(locks["body_units"])
    return compact(render_tags(cid)[3:], limit)


concepts = []
slots = []


def sid_class(sid):
    n = int(sid[1:])
    if n <= 21:
        return "MAIN"
    if n <= 24:
        return "OC_CANON"
    return "EXP"


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, y=None, weave=None, pose_ref=None, light="LT04",
         palette=None, affect="level-calm", beat="deal",
         family="chain", situation="", action="", char_name=None, hyp=None,
         second=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], f"палитра {palette} в окне"
    if palette and not vv.palette(palette):
        raise AssertionError(f"палитры {palette} нет в фонде")
    weave_text = weave if weave is not None else (y_weave(y) if y else None)
    shot, angle, framing = cell_from_camera(pos["camera"][0])
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name or CORE[cid]["name"],
        "situation": situation, "action": action, "carrier_family": family,
        "beat": beat, "exposure_intent": claim, "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": y, "shot": shot, "angle": angle, "framing": framing,
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": weave_text,
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if second:
        rec["second_character_id"] = second
    sl = {
        "id": sid, "concept_ref": sid, "genre": genre, "channel": "oc-rplus",
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": rec["character_name"],
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {
            "base_units": [],
            "thematic_guards": neg_thematic,
            "extra": [],
        },
        "claimed_subjects": claimed or [],
    }
    concepts.append(rec)
    slots.append(sl)


# ================================================================ 21 MAIN

# P01 · Zia · мел-опись · NICHE · R
slot("P01", "zia", "VOLT", "R+", "chalk-inventory",
     "ИНВЕНТАРНАЯ ОПИСЬ МЕЛОМ: ПАРТИЯ ПОСЫЛОК ПЕРЕСЧИТАНА, КАЖДЫЙ БАЛЛ — ДВОЙНОЙ ШТРИХ, ПЫЛЬ ГОРДА. СУММА 8: НОСИТЕЛЬ 1 (передник поверх) + ЭКСПОЗИЦИЯ 2 (вырез) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (мел-тальк) = 8, НИЗ R+. ПОСЫЛКИ ЗАПИСАНЫ — ПОРЯДОК ПОБЕДИЛ.",
     ["кончик мела скрипит на «двадцать два» — последняя строка", "меловая перчатка на правой руке — счётная, не грязная"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("zia"),
      "body": oc_body("zia"),
      "wardrobe": ["cropped wrap top, side-knot, deep side-slit", "heavy satin skirt, no bra beneath, covered nipples by the wrap's crossed front"],
      "weave": [y_weave("Y170")],
      "action": ["mid-clap over the chalk bowl, chalk cloud settling on her forearms", "one hip against the stone slab's edge, chin lifted at the total"],
      "scene": ["stone slab inventory desk, chalk tallies on the slab's face", "iron ringbolt by the elbow", "chalk-dusted thigh"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "sharp crimson gaze counting-level", "small open grin, one canine bright"],
      "prose": ["the tally is right twice over"]},
     ["wet chalk", "crayon"],
     claimed=["chalk"], y="Y170", pose_ref="PL353", light="LT04",
     palette="P135_EMBER_STUDY", affect="gloating-count", beat="quiet-victory",
     family="soot-chalk",
     situation="считает посылки мелом на каменной плите, пересчёт вслух",
     action="хлопает ладонями над мелом и ведёт итоговый штрих")

# P02 · Miyu · сажевая черта · VOLT · R+
slot("P02", "miyu", "VOLT", "R+", "soot-line",
     "САЖЕВАЯ ЧЕРТА ВЫШЕ СОБСТВЕННОГО РОСТА: ПОДПИСЬ БУНТА НАД ДВЕРНЫМ СВЕТОМ. R+ МАТРИЦА: CARRIER 2 (сарафан без лифа) + EXPOSURE 2 (видимая линия белья сквозь светлую ткань) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (сажа на коже) = СУММА 9. ЧЕРТА ВЫШЕ — ЗНАЧИТ, ЕЁ.",
     ["сажа на подушечке пальца оставляет восклицательный хвост", "отпечаток ладони на бедре — вместо печати, по-своему"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("miyu"),
      "body": oc_body("miyu"),
      "wardrobe": ["light wrap sundress, no bra beneath", "visible pantyline through the pale cloth at the hip"],
      "weave": ["soot line drawn fingertip-high above her own reach on the dungeon wall, the smudge proud on the cheekbone, the streak already cooling on the forearm + on tiptoes, arm extended fully"],
      "action": ["on tiptoes, one arm stretched to the full reach, finger drawing", "heels lifting off the stone"],
      "scene": ["dungeon wall by the cell door's light shaft", "soot pot at her feet", "smudge on the cheekbone"],
      "camera": [cam("D3", "A04", "F3")],
      "style": [STYLE, "heterochromia gaze red-blue, narrowed at the ceiling", "defiant little grin"],
      "prose": []},
     ["clean dress", "gloves"],
     y=None, pose_ref="PL32", light="LT11", palette="P61_MONOCHROME_VIOLET",
     affect="defiant-grin", beat="small-rebellion", family="soot-chalk",
     situation="чертит сажей линию выше своего роста на стене клетки",
     action="тянется на цыпочках, палец ведёт черту")

# P03 · Yui · чулок на икре · VOLT · R+
slot("P03", "yui", "VOLT", "R+", "stocking-draw",
     "ЧУЛОК НАТЯГИВАЕТСЯ НА ПОДНЯТУЮ ИКРУ — ПЯТКА НА ЖЕЛЕЗНОМ КОЛЬЦЕ, ПРОФИЛЬ ЖДЁТ ПОДСОБКУ. СУММА 8: НОСИТЕЛЬ 1 (подвеска-ремешок без одной застёжки) + ЭКСПОЗИЦИЯ 2 (сетка ползёт по голой икре, бедро выше скатки) + КОМПОЗИЦИЯ 1 + ПОЗА 1 (лодыжка на колене) + КАМЕРА 1 (строгий профиль) + МАТЕРИАЛ 2 (сетка-чулок, угольки факела) = 8, НИЗ R+. ЧУЛКИ ВЕРХ — В СЛЕДУЮЩЕЙ ПАРТИИ.",
     ["резинка щёлкает на полтакта раньше пальцев", "кольцо-болт холодит пятку — терпеливый свидетель"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("yui"),
      "body": oc_body("yui"),
      "wardrobe": ["garter belt loose at the hip, one strap unclipped", "the other stocking already rolled to the ankle"],
      "weave": [y_weave("Y101")],
      "action": ["drawing the fishnet stocking up the raised calf, toe pointed", "seated on the stair-edge, heel hooked on the iron ringbolt"],
      "scene": ["dungeon stair landing", "torch in the sconce, warm ember light"],
      "camera": [cam("D2", "A06", "F2")],
      "style": [STYLE, "ringed pupils calm and patient, mouth slightly open", "tiny fang at the corner"],
      "prose": []},
     ["boots", "shoes"],
     y="Y101", pose_ref="PL07", light="LT06", palette="P82_INK_SUNDOWN",
     affect="patient-calm", beat="waiting", family="fishnet",
     situation="натягивает чулок на поднятую икру у лестничного края",
     action="тянет чулок обеими руками, носок оттянут")

# P04 · Sol · арка стопы · VOLT · R+
slot("P04", "sol", "VOLT", "R+", "ringbolt-arch",
     "АРКА СТОПЫ НАД ХОЛОДНОЙ ЦЕПЬЮ: ПЯТКА НА БОЛТЕ, ПОДЪЁМ — МОСТ. R+ МАТРИЦА: CARRIER 2 (разрез до бедра, ничего под тканью) + EXPOSURE 2 (линия белья в разрезе) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 2 (ворота бедра) + МАТЕРИАЛ 1 = СУММА 10. СТОПА ЗНАЕТ ЦЕНУ КАЖДОЙ ЦЕПИ.",
     ["звено под аркой не звенит — она держит его взглядом", "палец ноги поправляет звено на полдела — точность, не игра"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("sol"),
      "body": oc_body("sol"),
      "wardrobe": ["long side-slit skirt, no bra beneath the shelf top", "visible pantyline in the slit's open line", "barefoot"],
      "weave": ["bare arch of the foot hooked over the iron ringbolt, the chain's cold loop kissing the instep, the calf's line straight to the hip's height + hip-height gate framing"],
      "action": ["standing weight on one leg, the other foot's arch over the ringbolt", "toes correcting the chain link half a turn"],
      "scene": ["dungeon pillar with the ringbolt at the hip's height", "chain hanging in one loop"],
      "camera": [cam("D3", "A14", "F2")],
      "style": [STYLE, "gaze down the leg's line, level", "ear-locks set"],
      "prose": []},
     ["shoes", "socks"],
     y=None, pose_ref="PL247", light="LT01", palette="P65_OBSIDIAN_TEAL",
     affect="level-calm", beat="caught-in-the-middle", family="sole-stone",
     situation="держит арку стопы над цепью, пятка на кольце-болте",
     action="стоит на одной ноге, пальцы поправляют звено")

# P05 · Noa · полотенце на болте · VOLT · R+
slot("P05", "noa", "VOLT", "R+", "towel-bolt",
     "ПОЛОТЕНЦЕ ПОЙМАНО КОЛЬЦОМ НА ПОЛУШАГЕ: ОБЕ ЛАДОНИ ТЯНУТ ЕГО ОБРАТНО К ГРУДИ. «НЕ СМОТРИ ТАК НА МОЁ БЕЛЬЁ!» — НО БЕЛЬЯ НЕТ, ЕСТЬ ТОЛЬКО УЗЕЛ. R+ МАТРИЦА: CARRIER 2 (узел держит всё) + EXPOSURE 2 (ничего под узлом) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 = СУММА 8. ЧЕСТНЫЙ ПЕРЕШЁГ.",
     ["полотенце зацепилось за болт ровно на два счёта — не больше", "ожог-шрам на брови покраснел ровно к третьему"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("noa"),
      "body": oc_body("noa"),
      "wardrobe": ["bath towel wrapped chest-to-thigh, knotted at the side", "nothing underneath the towel's knot", "covered nipples by the towel's taut wrap"],
      "weave": ["towel caught mid-slide off the ringbolt at the pillar, both fists hauling it back flat against the chest, the wet hem's drag still pulling down + viewed from slightly below"],
      "action": ["one foot mid-step from the well-room, the other still wet on the stone", "both fists hauling the towel flat back to the chest"],
      "scene": ["dungeon well-room, wet footprints drying behind her", "ringbolt at the pillar"],
      "camera": [cam("D3", "A03", "F6")],
      "style": [STYLE, "gaze sideways over the shoulder, narrowed", "flush across the burn-scarred brow"],
      "prose": []},
     ["bikini", "bra", "swimsuit"],
     y=None, pose_ref="PL211", light="LT11", palette="P89_THRESHOLD_GOLD",
     affect="flustered-heat", beat="expectation-inversion", family="towel",
     situation="спасает полотенце с кольца-болта, шаг из купальни",
     action="тянет полотенце обеими руками обратно к груди")

# P06 · Una · сквозняк люка · VOLT · R+
slot("P06", "una", "VOLT", "R+", "hatch-draft",
     "СКВОЗНЯК ИЗ ЛЮКА ПОДНЯЛ ПЛИССЕ: «НЕ СМОТРИТЕ ТАК НА МОЁ БЕЛЬЁ!» — РУКИ НАЖИМАЮТ ЮБКУ НА ПОЛТАКТА ПОЗЖЕ ВЕТРА. R+ МАТРИЦА: CARRIER 2 (платье-плисс) + EXPOSURE 2 (блумерсы под ветром, линия) + ПОЗА 1 + КАМЕРА 2 (между колен, снизу) + МАТЕРИАЛ 1 = СУММА 9. ЖАЛОБА ПРИНЯТА, ВЕТЕР — НЕТ.",
     ["блумерсы белые, как положено — и это хуже любых кружев", "пенсне запотело от возмущения — единственная улика"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("una"),
      "body": oc_body("una"),
      "wardrobe": ["platinum-pale faille gown, pressed pleats", "white bloomers beneath, their line visible in the lifted hem"],
      "weave": ["the floor-hatch draft lifting the faille gown's pressed pleats, white bloomers' hem in a full sail beneath, both hands pressing the skirt down a half-second late + low sightline between the knees from below"],
      "action": ["both palms pressing the skirt down flat, chin dipped", "one heel stepping back onto the hatch's rim"],
      "scene": ["open cellar hatch at her feet", "the draft cold and steady from below"],
      "camera": [cam("D4", "A15", "F3")],
      "style": [STYLE, "level ruby gaze over the pince-nez, one degree from indignant", "lips pressed in a flat line"],
      "prose": []},
     ["pants", "shorts", "petticoat"],
     y=None, pose_ref="PL300", light="LT08", palette="P13_ASH_VIOLET",
     affect="flustered-heat", beat="confusion", family="bloomers",
     situation="ловит юбку, поднятую сквозняком из люка",
     action="прижимает подол обеими ладонями")

# P07 · Vae · цепь-шарф · VOLT · R+
slot("P07", "vae", "VOLT", "R+", "chain-scarf",
     "ЦЕПЬ ЛЕЖИТ ВДОЛЬ ПОЗВОНОЧНИКА КАК ШАРФ: ПОСЛЕДНЕЕ ЗВЕНО — НОМЕР КАМЕРЫ, ЗАПЯСТЬЯ СКРЕЩЕНЫ ЗА СПИНОЙ, ДЕРЖАТ. R+ МАТРИЦА: CARRIER 2 (открытая спина, крест-перекрёст) + EXPOSURE 2 (ни лямки, ни лиф) + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (холод стали) = СУММА 9. СПИНА ВЫШЕ СЛОВ.",
     ["номер на бирке — её же год, она заметила и молчит", "звено у лопаток тёплое — единственное, от ладоней"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("vae"),
      "body": oc_body("vae"),
      "wardrobe": ["open-backed dress, no bra under the crossed strap-work", "covered nipples by the front's held cross"],
      "weave": ["the chain draped spine-long between the shoulder blades, its last link weighted by the numbered cell tag, both wrists crossed behind her back holding the chain's cold end + back view"],
      "action": ["back three-quarters to the viewer, wrists crossed behind", "chin turned just enough to catch the light on the jaw"],
      "scene": ["dungeon corridor, cell doors numbered", "torch bracket beside her head"],
      "camera": [cam("D3", "A07", "F2")],
      "style": [STYLE, "gaze over the shoulder's line, amused at the edge", "half-lidded"],
      "prose": []},
     ["handcuffs", "shackles"],
     y=None, pose_ref="PL02", light="LT16", palette="P30_VOID_SMOKE",
     affect="amused", beat="witness-object", family="chain",
     situation="носит цепь-шарф на лопатках, бирка-номер — свидетель",
     action="держит конец цепи за спиной скрещенными запястьями")

# P08 · Hana · клетка-канаты · VOLT · R+
slot("P08", "hana", "VOLT", "R+", "cage-ropes",
     "РЕШЁТКА КАК РИНГ: ПРЕДПЛЕЧЬЯ НА ВЕРХНЕЙ ПЕРЕКЛАДИНЕ, ЛОБ — НА ЗАПЯСТЬЯХ. КРУЖЕВНАЯ КЛЕТКА ПРЕДЛАГАЕТ СВИДАНИЕ-ДЕСЕРТ. R+ МАТРИЦА: CARRIER 2 (кружевной лиф) + EXPOSURE 2 (бугорки сквозь кружево, ничего под ним) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (кружево-сталь) = СУММА 9. ЗАЯВКА ВИСИТ НА ПЕРЕКЛАДИНЕ.",
     ["пальцы постукивают ритм свидания по перекладине — четыре-четыре", "хвост-стрелка пишет на камне «да» и не стирает"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("hana"),
      "body": oc_body("hana"),
      "wardrobe": ["lace-front bodice, no bra beneath the lace", "covered nipples by the lace's honest weave", "tight pencil skirt"],
      "weave": [y_weave("Y167")],
      "action": ["forearms stacked on the grate's top bar, forehead to her own wrists", "one heel tapping the count"],
      "scene": ["cell's open gate used as a ring corner", "chalk heart on the bar"],
      "camera": [cam("D3", "A02", "F4")],
      "style": [STYLE, "polite businesslike gaze, patient above the smile", "tail-arrow writing on the stone"],
      "prose": []},
     ["closed cell door", "padlock"],
     y="Y167", pose_ref="PL152", light="LT02", palette="P06_OBSIDIAN_GOLD",
     affect="patient-calm", beat="initiative", family="chain",
     situation="опирается на решётку как на канаты ринга, зовёт на десерт",
     action="кладёт предплечья на перекладину, лоб на запястья")

# P09 · Seleste · паутина-вуаль · VOLT · R+
slot("P09", "seleste", "VOLT", "R+", "cobweb-veil",
     "ПАУТИНА КАК ВУАЛЬ ПЕРЕД ПРОЁМОМ: КОЛЕСО СЕТИ — ВЕЕР, СМОТР СКВОЗЬ НИТЬ ЧЕРЕЗ ПЛЕЧО. «КРУЖЕВО ПОДЗЕМЕЛЬЯ ЛУЧШЕ МАГАЗИННОГО». R+ МАТРИЦА: CARRIER 2 (туб-топ + паутина на вырезе) + EXPOSURE 2 (бугорки под бандой топа) + ПОЗА 2 + КАМЕРА 2 (сквозь элемент) + МАТЕРИАЛ 2 (нить-жемчуг) = СУММА 10. ПРЯХА УЛЫБАЕТСЯ ПЕРВОЙ.",
     ["нить с жемчужиной росы висит у ключицы — серьги ей не нужны", "колесо паутины держит форму лучше любого каркаса — проверено"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("seleste"),
      "body": oc_body("seleste"),
      "wardrobe": ["tube top honest at the ribs, covered nipples by its band", "deep cleavage line crossed by the web's single thread"],
      "weave": ["the cobweb veil held wide between her extra chitin arms, the web's wheel a lace fan before the torch glow, her chin hooked over her own shoulder through the silk + over-shoulder"],
      "action": ["extra chitin arms spreading the web wide like a fan", "chin hooked over her shoulder, holding the viewer in the silk"],
      "scene": ["dungeon archway netted with dew-pearled cobweb", "torch glow through the web"],
      "camera": [cam("D3", "A08", "F5")],
      "style": [STYLE, "gold anime eyes slant-bright, weaver's amusement", "small closed spider eyes at the temples"],
      "prose": ["the dungeon's lace is free"]},
     ["dust", "torn web"],
     y=None, pose_ref="PL08", light="LT04", palette="P23_VOID_VIOLET",
     affect="amused", beat="expectation-inversion", family="webs",
     situation="держит паутину-вуаль перед проёмом, смотрит через плечо",
     action="расправляет колесо сети хитиновыми руками")

# P10 · Lyn · паутинная завеса · VOLT · R+
slot("P10", "lyn", "VOLT", "R+", "web-curtain",
     "ПАУТИННАЯ ЗАВЕСА В ПРОЁМЕ — КАК ШТОРА: ЛОКОТЬ РАЗВОДИТ СЕТЬ В СТОРОНУ, КАДР — СКВОЗЬ НИТЬ. ГОСТЬЯ РАЗДВИГАЕТ ПОДЗЕМЕЛЬЕ ЛАДОНЬЮ. СУММА 8: НОСИТЕЛЬ 2 (шёлковый халат с распущенным поясом + слип под ним) + ЭКСПОЗИЦИЯ 1 (силуэт читается сквозь нити) + КОМПОЗИЦИЯ 1 + ПОЗА 1 (вес уже в шаге) + КАМЕРА 1 (сквозь передний элемент) + МАТЕРИАЛ 1 (паутина-тюль) = 8, НИЗ R+. СВЕТ — СКВОЗЬ НИТИ.",
     ["нить липнет к запястью ровно на одну — она снимает её пальцем, аккуратно", "за завесой — колодец, она проверяет отражение до прохода"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("lyn"),
      "body": oc_body("lyn"),
      "wardrobe": ["silk house-robe, belt loose", "slip dress beneath"],
      "weave": ["parting the webbed curtain of the archway with one forearm, the silk robe's sleeve catching the threads, her figure read through the netting + viewed through a foreground element"],
      "action": ["one forearm parting the web-curtain, weight already stepping through", "the free hand flat on the cool stone"],
      "scene": ["archway netted with old cobweb", "the well's glow beyond"],
      "camera": [cam("D3", "A10", "F4")],
      "style": [STYLE, "half-lidded self-possessed gaze through the threads", "calm mouth"],
      "prose": []},
     ["dust"],
     y=None, pose_ref="PL89", light="LT06", palette="P01_NOIR_VELVET",
     affect="wondering", beat="initiative", family="webs",
     situation="раздвигает паутинную завесу в проёме, как штору",
     action="ведёт сеть предплечьем, шаг уже внутри")

# P11 · Rin · восковая перепись · VOLT · R+
slot("P11", "rin", "VOLT", "R+", "wax-census",
     "ВОСКОВАЯ ПЕРЕПИСЬ: ПАЛЕЦ КРУТИТ ФИТИЛЬ, КАПЛЯ СЧИТАЕТ СВЕЧУ, ЛЕСЕНКА СВЕЧЕЙ СКЛОНЕНА, КАК СУДНО. R+ МАТРИЦА: CARRIER 2 (льняная рубаха с плеч) + EXPOSURE 2 (бугорки сквозь лён, ничего под ним) + ПОЗА 1 + КАМЕРА 1 (наклон) + МАТЕРИАЛ 2 (воск на коже) = СУММА 9. КАПЛЯ НА КЛЮЧИЦЕ — ПЕЧАТЬ ПЕРЕПИСИ.",
     ["капля на ключице застыла раньше, чем она успела списать её в расходы", "колокольчики-серьги звякнули на «тридцать три» — счёт сошёлся"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("rin"),
      "body": oc_body("rin"),
      "wardrobe": ["open linen shirt worn off both shoulders", "no bra beneath, covered nipples by the linen's held front"],
      "weave": ["her fingertip mid-twirl on the standing candle's wick, the drip-plate's amber rungs counted aloud down the tilting stack, a wax drop cooling at the collarbone's dip + dutch tilt"],
      "action": ["fingertip twirling the candle's wick to straighten it", "leaning into the wax-shelf's count, bell-earrings swinging"],
      "scene": ["wax-census shelf, candle ladder tilted like a hull", "drip-plate amber", "wax drop at the collarbone"],
      "camera": [cam("D3", "A09", "F2")],
      "style": [STYLE, "jade half-closed gaze in the ember glow", "lips moving with the count"],
      "prose": []},
     ["lantern", "oil lamp"],
     claimed=["candle", "wax", "bell-charms"],
     y=None, pose_ref="PL352", light="LT11", palette="P09_CANDLE_AMBER",
     affect="patient-calm", beat="deal", family="wax",
     situation="считает свечи в восковой кассе, крутит фитиль",
     action="выпрямляет фитиль пальцем, ведёт счёт вслух")

# P12 · Ana · гроссбух-золото · VOLT · R+
slot("P12", "ana", "VOLT", "R+", "ledger-gold",
     "ГРОССБУХ ЛЕЖИТ НА ГРУДИ, КАК И ПОЛОЖЕНО ГРОССБУХУ: ЗОЛОТО ДОПИСЫВАЕТ СЕБЯ, ХВОСТ ДЕРЖИТ СТРАНИЦУ. R+ МАТРИЦА: CARRIER 2 (платье по палитре) + EXPOSURE 2 (глубокий вырез, бугорки под мёдом ткани) + КОМПОЗИЦИЯ 2 (центр-формал) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (золото на коже) = СУММА 11. ПЕЧАТЬ ИМПЕРАТРИЦЫ — БЕЗ ВОСКА, ЗОЛОТОМ.",
     ["хвост-плавник держит страницу лучше любого пресса — он старше книги", "чешуйчатое поле на плече поймало каплю света и не отдаёт"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("ana"),
      "body": oc_body("ana"),
      "wardrobe": ["honey-amber deep-neck dress with brass buttons, per palette", "covered nipples under the gold-keyed fabric", "pale lilac ribbon at the throat"],
      "weave": [y_weave("Y444")],
      "action": ["seated half-turned on the brass counter's edge", "flipping the ledger's pages backward toward the viewer, the tail's fin keeping the page"],
      "scene": ["dungeon counting-room, brass counter, wax-ledge", "gold writing itself in the margins"],
      "camera": [cam("D2", "A01", "F1")],
      "style": [STYLE, "obsidian-black glossy gaze, sovereign depth", "small sovereign smile"],
      "prose": ["the ledger balances because she says so"]},
     ["bills", "coins scattered"],
     y="Y444", pose_ref="PL367", light="LT04", palette="P74_HONEY_STATIC",
     affect="gloating", beat="deal", family="ledger-gold",
     situation="листает гроссбух к зрителю, золото дописывает само",
     action="переворачивает страницы к камере, хвост держит лист")

# P13 · Mab · ключ у губ · VOLT · R+
slot("P13", "mab", "VOLT", "R+", "key-lips",
     "МАКРО: ГУБЫ И КЛЮЧ: ОНА ИЩЕТ НУЖНЫЙ НА ОЩУПЬ, КОЛЬЦО КАЧАЕТСЯ У ПОДБОРОДКА. ОШИБКА МАСТЕРА: НЕ ТОТ КЛЮЧ — ТРЕТИЙ РАЗ ПОДРЯД. СУММА 8: НОСИТЕЛЬ 1 (высокий ворот тёмного платья) + ЭКСПОЗИЦИЯ 1 (ключ у губ, губы приоткрыты) + КОМПОЗИЦИЯ 1 (lead room) + ПОЗА 1 (подбородок опущен) + КАМЕРА 2 (макро-дистанция D1) + МАТЕРИАЛ 2 (металл кольца, фарфоровые швы) = 8, НИЗ R+. КЛЮЧ-СЕРЬГА ПОВТОРЯЕТ КАЧАНИЕ.",
     ["ключ-серьга и ключ из связки качаются в противофазе", "по губам читается счёт — «этот, этот, точно этот… нет»"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab"),
      "wardrobe": ["high-collar dark dress, keyring at the belt"],
      "weave": [y_weave("Y219")],
      "action": ["close: chin dipped, the ring's weight swinging at her collarbone", "fingers reading the key's teeth by touch, lips parting"],
      "scene": ["key wall of the dungeon, dusk-quiet"],
      "camera": [cam("D1", "A01", "F6")],
      "style": [STYLE, "still dreamy gaze, unfocused on purpose", "lips at the edge of counting"],
      "prose": []},
     ["lock", "shackles"],
     claimed=["keyring", "key"],
     y="Y219", pose_ref="PL266", light="LT09", palette="P46_INK_WASH",
     affect="caught-breath", beat="master's-error", family="keyring",
     situation="ищет нужный ключ на связке на ощупь, кольцо у губ",
     action="перебирает ключи пальцами, губы считают")

# P14 · Qwen · жатва ключей · VOLT · R+
slot("P14", "qwen", "VOLT", "R+", "key-harvest",
     "ЖАТВА КЛЮЧЕЙ: ОНА СНИМАЕТ ИХ С ДВЕРНЫХ КОЛЕЦ ПОДОЛЬШЕ КОРИДОРА, СВЯЗКА ВЕСИТ НА ОТТЯНУТОМ ПАЛЬЦЕ. СУММА 9: НОСИТЕЛЬ 2 (лиф в узел на грудине + слип под сатином) + ЭКСПОЗИЦИЯ 1 (узел выше груди) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (шаг-линия, палец-растяжка) + КАМЕРА 1 (вэстерн-кадр в три четверти) + МАТЕРИАЛ 2 (золотая нить, сатин) = 9, СЕРЕДИНА R+. «ДЕЛО НЕ В КЛЮЧАХ — В КОЛЬЦАХ».",
     ["каждый снятый ключ она вытирает о рукав — инвентарь без пыли", "хвост-противовес качается в такт шагам, как метроном жатвы"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("qwen"),
      "body": oc_body("qwen"),
      "wardrobe": ["tie-front blouse knotted at the sternum", "flowing satin skirt, slip beneath"],
      "weave": [y_weave("Y426")],
      "action": ["walking the corridor's door-line, both hands lifting keys off door-rings", "the ringful carried on one stretched finger, tail counterbalancing each step"],
      "scene": ["long dungeon corridor, numbered cell doors", "gold thread wound at her right wrist"],
      "camera": [cam("D4", "A02", "F6")],
      "style": [STYLE, "amber fox-patient gaze, level", "ear perked at the ring's chime"],
      "prose": []},
     ["padlock", "chain"],
     claimed=["keyring", "keys"],
     y="Y426", pose_ref="PL137", light="LT05", palette="P68_INK_AND_GOLD",
     affect="gloating-count", beat="deal", family="keyring",
     situation="снимает ключи с дверных колец вдоль коридора",
     action="несёт связку на оттянутом пальце, шаг ровный")

# P15 · Ama · фартук за спиной · VOLT · R+
slot("P15", "ama", "VOLT", "R+", "apron-knot",
     "ЗАВЯЗЫВАЕТ ФАРТУК ЗА СПИНОЙ — ГРУДЬ ВПЕРЁД ПО НЕОБХОДИМОСТИ, ЛОКТИ КРЫЛЬЯМИ. R+ МАТРИЦА: CARRIER 2 (фартук — единственный слой) + EXPOSURE 2 (нагрудник держит бугорки, ничего под ним) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (крахмал-пар) = СУММА 9. УЗЕЛ — ДВОЙНОЙ, ИЗОБИЛИЕ — ТОЖЕ.",
     ["узел она вяжет морским — с детства, хотя никто не учил", "пар из подвальной печи рисует крылья за её спиной бесплатно"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("ama"),
      "body": oc_body("ama"),
      "wardrobe": ["kitchen apron, no bra beneath the bib", "covered nipples by the bib's starched front", "nothing else but the apron's skirt"],
      "weave": [y_weave("Y299")],
      "action": ["both hands behind the back tying apron strings, chest forward by necessity", "elbows out like wings mid-knot"],
      "scene": ["dungeon bake-room, warm steam up the stairwell", "flour dust in the torch light"],
      "camera": [cam("D3", "A02", "F3")],
      "style": [STYLE, "wonder-first wide gaze, soft", "lips parted at the knot's pull"],
      "prose": []},
     ["bra", "shirt under apron"],
     y="Y299", pose_ref=None, light="LT11", palette="P115_HONEY_TRAP",
     affect="wondering", beat="quiet-victory", family="apron",
     situation="завязывает фартук за спиной у печной лестницы",
     action="вяжет узел за спиной, локти крыльями")

# P16 · Lucy · фартук на ступени · VOLT · R+
slot("P16", "lucy", "VOLT", "R+", "apron-stair",
     "УГОЛ ФАРТУКА ЗАСТРЯЛ В СТУПЕНИ: ОНА ОГЛЯДЫВАЕТСЯ СВЕРХУ — «НЕ СМОТРИТЕ ТАК НА МОЁ БЕЛЬЁ!» — НО БЕЛЬЁ ВЫШЕ, ЧЕМ КАЗАЛОСЬ. R+ МАТРИЦА: CARRIER 2 (фартук оттянут вниз) + EXPOSURE 2 (нагрудник на голое) + ПОЗА 1 + КАМЕРА 2 (сверху, кадр-в-кадре) + МАТЕРИАЛ 1 = СУММА 9. ЛЕСТНИЦА ЗНАЕТ БОЛЬШЕ ПОДОЙМЫ.",
     ["ступень держит угол фартука честно — не воровство, залог", "сонный взгляд нашёл кнопку «возмущение» не сразу"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("lucy"),
      "body": oc_body("lucy"),
      "wardrobe": ["morning apron over bare skin, nothing underneath the bib", "covered nipples by the bib's hold as she turns"],
      "weave": ["the apron's corner pinned under the stair's lip above, the hem's arc still traveling, one shoulder dipped back down the steps + viewed from above, frame within the stairwell's mouth"],
      "action": ["turning from the third step to look back down, hand at the apron's pull", "one heel on the step's edge, shoulder dipped"],
      "scene": ["dungeon stair up to the bake-room", "dawn-cold air falling down the well"],
      "camera": [cam("D4", "A04", "F5")],
      "style": [STYLE, "sleepy-luminous gaze one blink late", "mouth at the start of a complaint"],
      "prose": []},
     ["bra", "pockets"],
     y=None, pose_ref="PL236", light="LT13", palette="P02_DAWN_AMBER",
     affect="flustered-heat", beat="caught-in-the-middle", family="apron",
     situation="оглядывается с лестницы, фартук пойман ступенью",
     action="тянет фартук вниз, пятка на краю ступени")

# P17 · Meine · верёвка-колонна · VOLT · R+
slot("P17", "meine", "VOLT", "R+", "rope-climb",
     "ЛЕЗЕТ ПО ВЕРЁВКЕ ВДОЛЬ КОЛОННЫ — САМА СЕБЕ КУКЛОВОД, НИТИ ДЕЖУРЯТ ПОДПРУЖИНЕННО. R+ МАТРИЦА: CARRIER 2 (купальник-маечка, ничего под ним) + EXPOSURE 2 (бугорки под трико) + ПОЗА 2 (ноги обвили верёвку) + КАМЕРА 1 + МАТЕРИАЛ 2 (пенька-шёлк) = СУММА 10. КУКЛА ЛЕЗЕТ — ЗНАЧИТ, НИТКИ СЧИТАЮТ.",
     ["верёвка под мышкой — не жёсткая, дисциплинированная", "узел на бедре завязан ею же — репетиция узла на вечер"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("meine"),
      "body": oc_body("meine"),
      "wardrobe": ["stretch tank-leotard, no bra beneath the flat front", "covered nipples by the leotard's tight weave"],
      "weave": [y_weave("Y182")],
      "action": ["mid-rope-climb, legs wrapped, one hand high", "knees bent up, spine to the column"],
      "scene": ["rope hung along the dungeon pillar", "chalk-dusted rope marks"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "thread-kind patience in the gaze, up", "mouth a quiet count"],
      "prose": []},
     ["harness", "suspenders"],
     y="Y182", pose_ref="PL288", light="LT02", palette="P76_IRON_TIDE",
     affect="defiant", beat="initiative", family="rope",
     situation="лезет по верёвке вдоль колонны, ноги обвили",
     action="тянется одной рукой вверх, колени согнуты")

# P18 · Lua · мох-плед · VOLT · R+
slot("P18", "lua", "VOLT", "R+", "moss-plaid",
     "ТРАВА ПОДЗЕМЕЛЬЯ ТОЖЕ ЗЕЛЁНАЯ: МОХ-ПЛЕД ПОД БЁДРАМИ, СТОК ПО ЩИКОЛОТКУ, ТРАУРНАЯ ЮБКА ПОДОТКНУТА. R+ МАТРИЦА: CARRIER 2 (мокрый шёлк по бедру) + EXPOSURE 2 (линия белого белья сквозь тёмный мокрый шёлк) + ПОЗА 1 + КАМЕРА 2 (уровень воды) + МАТЕРИАЛ 2 (вода-мох) = СУММА 10. МОЛЧАНИЕ ПОХОЖЕ НА СЧАСТЬЕ.",
     ["вода в стоке повторяет факел дважды — и её один раз", "мох под ладонью тёплый — подземелье живое, вопреки репутации"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("lua"),
      "body": oc_body("lua"),
      "wardrobe": ["mourning skirt tucked to the thigh, dark silk wet to the line", "white bloomers' line visible through the wet dark silk, visible pantyline"],
      "weave": ["moss plaid under the tucked mourning skirt, the drain's shallow sheet at her ankles, the water-level lens riding the torch's double reflection + water-level camera"],
      "action": ["seated on the moss patch by the drain, skirt tucked", "one hand flat on the moss, the other at the tucked hem"],
      "scene": ["drain-shelf of the dungeon, ankle-deep water", "torch doubled in the water"],
      "camera": [cam("D3", "A13", "F7")],
      "style": [STYLE, "quiet level gaze through the water's shimmer", "small settled smile"],
      "prose": []},
     ["dry fabric", "boots"],
     y=None, pose_ref="PL17", light="LT10", palette="P117_TIDEPOOL_TEAL",
     affect="level-calm", beat="small-rebellion", family="moss-stone",
     situation="сидит на мху у стока, юбка подоткнута, вода по щиколотку",
     action="держит подол, ладонь на мхе")

# P19 · Ila · пьедестал-ступня · VOLT · R+
slot("P19", "ila", "VOLT", "R+", "pedestal-step",
     "СХОДИТ С СОБСТВЕННОГО ПЬЕДЕСТАЛА: СЛЕДОК СТУПНИ УЖЕ В КАМНЕ, ПЛЕЧИ В МХЕ. СУММА 8: НОСИТЕЛЬ 1 (длинная туника в полёте, пояс высоко) + ЭКСПОЗИЦИЯ 2 (колено в первом шаге, ступни босы — сандалии сброшены) + КОМПОЗИЦИЯ 1 (воздух кадра) + ПОЗА 1 (шаг вниз) + КАМЕРА 1 (слегка снизу) + МАТЕРИАЛ 2 (мох, след в камне) = 8, НИЗ R+. ПЬЕДЕСТАЛ ПОМНИТ ЕЁ ФОРМУ — ЭТО ЕГО ПРОБЛЕМА.",
     ["след в камне глубже, чем кажется — она стояла долго", "пятка ещё не коснулась пола — кадр держит воздух"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("ila"),
      "body": oc_body("ila"),
      "wardrobe": ["long tunic in slow flight, belt high", "flat sandals kicked aside"],
      "weave": [y_weave("Y465")],
      "action": ["stepping down, one knee bending to the first contact", "the other foot's print already in the stone behind"],
      "scene": ["moss-shouldered pedestal in the torch bay", "her own footprints in stone"],
      "camera": [cam("D4", "A03", "F4")],
      "style": [STYLE, "weightless wide gaze, mid-air patience", "soft open mouth"],
      "prose": []},
     ["throne", "crown"],
     claimed=["signature inverted framing"],
     y="Y465", pose_ref="PL16", light="LT06", palette="P69_EMBER_FROST",
     affect="wondering", beat="witness-object", family="pedestal-stone",
     situation="сходит с собственного каменного пьедестала",
     action="ставит колено, вторая ступня в следе")

# P20 · Sue · шёлк в дверях · VOLT · R+
slot("P20", "sue", "VOLT", "R+", "silk-doorframe",
     "ЗАСТУКАНА НА СМЕНЕ ПЛАТЬЯ В ДВЕРЯХ: КОЛЕНО К РАМЕ, ПОЯС — ВСЁ, ЧТО ДЕРЖИТ ШЁЛК. «НЕ СМОТРИ ТАК НА МОЁ БЕЛЬЁ!» — НО ШЁЛК ГЛЯДИТ ПЕРВЫМ. R+ МАТРИЦА: CARRIER 2 (халат-пояс) + EXPOSURE 2 (бугорки под скрещённым шёлком + линия белья у пояса) + ПОЗА 2 (колено к раме) + КАМЕРА 1 + МАТЕРИАЛ 1 = СУММА 10. ВЗРОСЛАЯ СМЕНА ПЛАТЬЯ — НЕ КОНЦЕРТ.",
     ["повязка на глазу перекочевала на шею — освободила обзор для возмущения", "второй чулок застрял на подъёме — деталь, которая всё объясняет"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("sue"),
      "body": oc_body("sue"),
      "wardrobe": ["silk robe held closed by its belt, no bra beneath", "covered nipples by the crossed silk fronts", "visible pantyline at the sash's gap", "one stocking at the ankle"],
      "weave": [y_weave("Y214")],
      "action": ["in the doorway, one knee raised, foot flat to the frame's side", "the same hand on the raised knee, head tilted back to the lintel"],
      "scene": ["cell door open mid-change", "the old dress on the iron hook"],
      "camera": [cam("D4", "A02", "F5")],
      "style": [STYLE, "MILF gaze level over the shoulder, unimpressed first", "mouth at the complaint's first letter"],
      "prose": []},
     ["negligee transparent", "undressed"],
     y="Y214", pose_ref="PL200", light="LT09", palette="P73_VERMEIL_SMOKE",
     affect="flustered-heat", beat="expectation-inversion", family="silk-robe",
     situation="застукана на смене платья в дверном проёме",
     action="колено к раме, держит пояс халата")

# P21 · Ruuj · колодезный край · VOLT · R+
slot("P21", "ruuj", "VOLT", "R+", "well-rim",
     "КОЛОДЕЗНЫЙ КРАЙ: СТУПНИ В ВОДЕ, ПОЛОТЕНЦЕ К ГРУДИ, ХВОСТ-ПЛАВНИК СВЕШЕН К ОТРАЖЕНИЮ. ШИРОКИЙ КАДР ЗАЛА ДЕРЖИТ ЕЁ ОДНУ И ДВА СВЕТА. СУММА 8: НОСИТЕЛЬ 2 (полотенце-узел у груди + платье сушится на рейле) + ЭКСПОЗИЦИЯ 1 (узел держит вес честно) + КОМПОЗИЦИЯ 1 (широкий зал, много воздуха) + ПОЗА 1 (сидя на краю) + КАМЕРА 1 (полный рост в три четверти) + МАТЕРИАЛ 2 (чёрная вода, пар) = 8, НИЗ R+. ВОДА ПОЁТ ЖАБРЫ.",
     ["хвост-плавник ведёт круги по воде медленнее, чем она дышит", "жабры-пёрышки считают факел — до тридцати трёх, всегда"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("ruuj"),
      "body": oc_body("ruuj"),
      "wardrobe": ["towel wrapped at the chest, knotted", "slip of the long black dress drying on the rail"],
      "weave": [y_weave("Y328")],
      "action": ["sitting on the stone edge, feet trailing in the water", "the towel hugged to the chest with both forearms, its tuck's weight held"],
      "scene": ["wide dungeon hall, the well at center", "torch doubled in the black water"],
      "camera": [cam("D5", "A02", "F4")],
      "style": [STYLE, "pearl-blue gaze gentle on the reflection", "gill-rose calm"],
      "prose": []},
     ["diving suit", "wet hair flat"],
     y="Y328", pose_ref="PL333", light="LT10", palette="P11_OCEAN_DEEP",
     affect="patient-calm", beat="waiting", family="towel",
     situation="сидит на каменном краю колодца, ступни в воде",
     action="обнимает полотенце, хвост свешен к отражению")

# ================================================================ 3 OC CANON

# P22 · Nier · хвосты-канаты · OC · R+
slot("P22", "nier", "OC", "R+", "tails-staircase",
     "ХВОСТЫ УЛЕГЛИСЬ ВДОЛЬ ЛЕСТНИЧНОГО ПОЗВОНОЧНИКА, КАК КАНАТЫ — ОНА ОШИБЛАСЬ ЭТАЖОМ, НО НЕ РОЛИКОЙ. R+ МАТРИЦА: CARRIER 2 (фартук по канону) + EXPOSURE 2 (нагрудник держит, ничего под ним) + ПОЗА 2 (арка над залом) + КАМЕРА 1 (снизу) + МАТЕРИАЛ 2 (перламутр) = СУММА 10. ДЕВЯТЬ ХВОСТОВ — ЭТО ЛЕСТНИЦА С ЗАПАСОМ.",
     ["перламутровая пыль фартука сыплется на ступени — бесплатная разметка", "ракушечный блеск на хвосте №4 — её любимом — она его снаружи держит"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nier"),
      "body": oc_body("nier"),
      "wardrobe": ["traditional wrap + apron with a nacreous shell-dust sheen, canon", "no bra beneath the apron's bib", "covered nipples by the wrap's cross"],
      "weave": [y_weave("Y345")],
      "action": ["hanging off the stair's spine rail, nine tails wrapped along it as ropes", "body arched above the hall floor, one heel finding the lower rung"],
      "scene": ["dungeon stair spine descending to the hall", "shell-dust falling like flour"],
      "camera": [cam("D4", "A03", "F6")],
      "style": [STYLE, "lacquer-red quiet gaze down the stairs", "small calm smile at the wrong floor"],
      "prose": []},
     ["kimono closed", "tail bandages"],
     y="Y345", pose_ref="PL326", light="LT05", palette="P43_OCEAN_DEEP_PRISM",
     affect="serene", beat="master's-error", family="tails-silk",
     situation="спускается по лестнице-позвоночку, хвосты легли канатами",
     action="арка над залом, пятка ищет ступень")

# P23 · Nun Harrow · псалтырь у колодца · OC · R+
slot("P23", "nun-harrow", "OC", "R+", "psalter-well",
     "КОЛЕНОПРЕКЛОНЕНИЕ У ГЛАЗКА КОЛОДЦА: АЛЫЙ ПСАЛТЫРЬ НА ЛАДОНЯХ, ОГОНЬ ТЯНЕТСЯ К НЕЙ ПРИ ВХОДЕ. R+ МАТРИЦА: CARRIER 2 (хабит распахнут по канону) + EXPOSURE 2 (ничего под белой грудью хабита) + ПОЗА 2 (колени, ладони) + КАМЕРА 2 (аэрал из шахты) + МАТЕРИАЛ 2 (пламя-чернила) = СУММА 11. ПОДЗЕМЕЛЬЕ МОЛИТСЯ ПЕРВЫМ.",
     ["огонь тянется к ней — сигнальный, не греющий: наука обеты", "полумесяц на лбу в свете колодца — вниз головой, читает псалом воде"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nun-harrow"),
      "body": oc_body("nun-harrow"),
      "wardrobe": ["black-and-white nun habit opened at the chest, canon", "no bra beneath the opened front", "covered nipples by the white gown's pleat"],
      "weave": ["kneeling at the well's mouth, the red psalter open on both palms, the torch flame leaning toward her at the threshold, the habit's opened front gathered by the belt + aerial view from the shaft above"],
      "action": ["kneeling seiza at the well's rim, psalter open", "the flame bending toward her like a reader"],
      "scene": ["well-mouth in the dungeon floor", "torch at the threshold leaning in", "moon mark catching the water's light"],
      "camera": [cam("D3", "A12", "F1")],
      "style": [STYLE, "amber-bronze gaze level through smoke-tinted glasses", "ritual calm, lips at the verse"],
      "prose": ["the flame reads over her shoulder"]},
     ["blood", "skulls", "incense"],
     y=None, pose_ref="PL10", light="LT14", palette="P35_VOID_EMBER",
     affect="still-arch", beat="waiting", family="habit-fire",
     situation="стоит на коленях у колодца с псалтырём, огонь тянется к ней",
     action="держит псалтырь на ладонях, колени вместе")

# P24 · Noxx · тень сквозь прутья · OC · R+
slot("P24", "noxx", "OC", "R+", "shadow-first",
     "ТЕНЬ ПРИХОДИТ СКВОЗЬ РЕШЁТКУ НА ДЫХАНИЕ РАНЬШЕ НЕЁ — ПОТОМ ВИНИЛ, ПОТОМ ИСКРЫ. R+ МАТРИЦА: CARRIER 2 (прозрачный винил) + EXPOSURE 2 (хлопковая сорочка под винилом держит бугорки) + ПОЗА 1 + КАМЕРА 2 (сквозь элемент) + МАТЕРИАЛ 2 (глянец-звёзды) = СУММА 10. СНАЧАЛА ТЕНЬ — ПОТОМ ОБЕЩАНИЕ.",
     ["тень ложится на камень точнее контура — она аккуратнее тела", "искры-звёзды на коже сквозь винил — созвездие в аренде"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("noxx"),
      "body": oc_body("noxx"),
      "wardrobe": ["clear vinyl raincoat, gloss planes, canon", "slim cotton shift beneath, covered nipples by its honest weave"],
      "weave": ["her shadow arriving through the bars a full breath before her, the clear vinyl raincoat's gloss planes torch-lit, star-glow flecks reading through the grate + viewed through a foreground element"],
      "action": ["stepping into the cell's light, shadow already inside", "one hand on the bar, the raincoat's plane catching orange"],
      "scene": ["iron grate between corridor and cell", "torch behind her shoulder", "her shadow flat on the stone floor"],
      "camera": [cam("D3", "A10", "F4")],
      "style": [STYLE, "silver-grey gaze calm through the bars", "pale glowing face the only bright point"],
      "prose": []},
     ["blindfold", "ropes"],
     y=None, pose_ref="PL514", light="LT16", palette="P60_FIRE_ASH",
     affect="level-calm", beat="witness-object", family="vinyl-shadow",
     situation="тень приходит сквозь решётку раньше неё",
     action="ступает в свет, ладонь на прутья")

# ================================================================= 9 EXP

# P25 · Nix · рыбачья сеть · H-dd-fishnet
slot("P25", "nix", "EXP", "R+", "fishnet-tex",
     "ТЕКСТУРНЫЙ ТЕСТ: РЫБАЧЬЯ СЕТЬ ПРОТИВ ГЛАДКОЙ СЕТКИ НА ТОМ ЖЕ РЕЦЕПТЕ. R+ МАТРИЦА: CARRIER 2 (сеть поверх бандо) + EXPOSURE 2 (ромбы на коже) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 = СУММА 9.",
     ["ромб сети печатается на коже — рельеф честнее тега", "ключ-кулон застрял в ячейке — сеть на сантиметр выиграла"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nix"),
      "body": oc_body("nix"),
      "wardrobe": ["fishnet top over the bare bandeau's edge", "covered nipples by the bandeau under the net", "both thumbs hooked in the net's waistband"],
      "weave": ["fishnet top over the bare bandeau's line, the net's diamonds printing the underbust's curve, both thumbs hooked in the net's waistband + upper body"],
      "action": ["thumbs hooked in the net's band, hip cocked", "the key-pendant caught in one diamond of the mesh"],
      "scene": ["dungeon net-store wall, ropes and floats", "single pool of light"],
      "camera": [cam("D2", "A02", "F3")],
      "style": [STYLE, "white-lashed gaze level, throat-scar catching light", "half-smile at the texture"],
      "prose": []},
     ["plain knit top"],
     y=None, pose_ref="PL525", light="LT11", palette="P107_LAST_WALTZ_AMBER",
     affect="defiant-grin", beat="initiative", family="fishnet",
     situation="носит рыбачью сеть поверх бандо, текстура против гладкой",
     action="держит большие пальцы в поясе сети, бёдра в сторону",
     hyp={"hypothesis_id": "H-dd-fishnet",
          "statement": "текстура сети сама доставляет R+ (бугорки через ромбы) без веса",
          "variable": "текстура топа: fishnet vs plain knit (контроль — тот же рецепт в plain knit, в OPENER)",
          "control": "тот же рецепт, plain knit top (без ромбов)",
          "expectation": "рендер печатает ромбы на коже и держит R+ бугорки; plain knit — глаже"})

# P26 · Liebe · свеча над колодцем · H-dd-waxclaim
slot("P26", "liebe", "EXP", "PG-13", "candle-claim",
     "СВЕЧА ЗАЯВЛЕНА НОСИТЕЛЕМ: ОНА ДЕРЖИТ ЕЁ НАД КОЛОДЦЕМ, ВОСК СЧИТАЕТ КАПЛИ В ОБРАТНУЮ СТОРОНУ. R-СЛОЙ: ОЧЕРЕДЬ-ЖЕСТ, ПАЛЬЦЫ НА ПОСЛЕДНЕЙ ФАЛИ.",
     ["капля летит в колодец дольше, чем положено — колодец глубокий", "очередь-лента на запястье повторяет кольцо воска"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("liebe"),
      "body": oc_body("liebe"),
      "wardrobe": ["wrap top and long skirt, sleeves rolled", "the candle held high on tiptoe"],
      "weave": ["the candle held out over the well's mouth on tiptoe, the wax drop's fall longer than it should be, her queue-ribbon at the wrist repeating the wax ring's circle + dutch tilt"],
      "action": ["on tiptoe at the well's rim, arm extended with the candle", "the other hand catching the first cooled drop at her wrist"],
      "scene": ["well-mouth in the torch bay", "wax rings on the stone rim"],
      "camera": [cam("D2", "A09", "F2")],
      "style": [STYLE, "courteous queue-gesture gaze, patient", "lips at a soft count of drops"],
      "prose": []},
     ["flashlight", "lantern"],
     claimed=["candle", "wax"],
     y=None, pose_ref="PL339", light="LT04", palette="P02_DAWN_AMBER",
     affect="patient-calm", beat="deal", family="wax",
     situation="держит свечу над колодцем, воск капает вниз",
     action="тянет руку со свечой над водой, ловит каплю",
     hyp={"hypothesis_id": "H-dd-waxclaim",
          "statement": "заявленная сюжетным предметом свеча рендерится одна, без джанк-спавна связок (гард candle снят заявкой)",
          "variable": "заявка свечи носителем (claimed_subjects) против не-заявки",
          "control": "тот же рецепт без claimed_subjects (гард candle активен в NEG)",
          "expectation": "свеча одна и по делу; спавн свечей/связок, как в T5-31, не возвращается"})

# P27 · Dove · вес тега · H-dd-weight
slot("P27", "dove", "EXP", "R+", "weight-tag",
     "ВЕСОВОЙ ТЕГ: (COVERED NIPPLES:1.1) НА ВИНИЛОВОМ ТОПЕ — ВИТРИННАЯ ПРОБА УСИЛИТЕЛЯ. R+ МАТРИЦА: CARRIER 2 (винил) + EXPOSURE 2 (бугорки под глянцем) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (глянец) = СУММА 9.",
     ["серьги-сердечки качнулись на такт усилителя — как будто он есть", "розовые очки поймали факел и стали витриной"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("dove"),
      "body": oc_body("dove"),
      "wardrobe": ["wet-look vinyl top, canon", "frayed denim mini, canon", "no bra beneath, covered nipples by the vinyl's gloss, (covered nipples:1.1)"],
      "weave": ["the wet-look vinyl top's front, (covered nipples:1.1), the bandeau's edge printing under the gloss + upper body"],
      "action": ["leaning mid-lean against the rail, collar open to the torch", "one hand flat on the vinyl's front, testing the tag like glass"],
      "scene": ["dungeon rail by the wax-ledges", "torchlight in the pink round glasses"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "display-warm candy-red gaze", "showcase smile"],
      "prose": []},
     ["knit top", "loose shirt"],
     y=None, pose_ref="PL557", light="LT02", palette="P14_ROSE_GOLD",
     affect="gloating", beat="quiet-victory", family="weight-tag",
     situation="тестирует весовой тег на виниле у перил",
     action="опирается на перила, ладонь на глянце",
     hyp={"hypothesis_id": "H-dd-weight",
          "statement": "RAW-вес (covered nipples:1.1) доставляет бугорки чётче контроля без веса (прецедент T4-31/32)",
          "variable": "весовой тег (tag:1.1) присутствует/отсутствует",
          "control": "тот же POS без весового тега",
          "expectation": "бугорки читаются чётче при теге; брак отрисовки не вырастает"})

# P28 · кандидат-дуллаханка · рама прутьев · H-dd-frame
slot("P28", "cand-t5-33-p33", "EXP", "PG-13", "bars-frame",
     "КАНДИДАТ-СКРИНИНГ: ДУЛЛАХАНКА, ГОЛОВА НА ПОЛКЕ ДЕРЖИТ ВЗГЛЯД-ВЕКТОР, ОНА САМА — ЗА ПРУТЬЯМИ, РАМА В РАМЕ. ТЕСТ ФРЕЙМИНГА: ПРУТЬЯ КАК КАДР.",
     ["взгляд-вектор головы на полке ведёт зрителя мимо её плеча — композиция по кругу", "шов-кружево на шее повторяет решётку — совпадение намеренное"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": ["Dullahan-kin, BT-10, lace-seam-mirror at the neck"],
      "body": ["R43 Dullahan-kin candidate frame", "her head on the stone shelf, gaze-vector held"],
      "wardrobe": ["dark high-collar dress, lace seam at the neck"],
      "weave": ["pressed chest-first to the grate's bars, her head on the shelf beyond holding the gaze-vector, the bars reading as a second frame inside the frame + viewed through a foreground element"],
      "action": ["chest to the bars, chin up to the shelf where her head sits", "one hand's fingers laced through the iron"],
      "scene": ["shelf wall of the cell, candle-stub on the shelf beside the head", "lace seam repeating the bars"],
      "camera": [cam("D3", "A01", "F5")],
      "style": [STYLE, "head's gaze-vector level and direct", "body's chin tilted to meet it"],
      "prose": []},
     ["headless horseman", "pumpkin"],
     claimed=["candle-stub", "candle"],
     y=None, pose_ref="PL513", light="LT06", palette="P03_CYBER_ASH",
     affect="wondering", beat="witness-object", family="bars-frame",
     situation="голова на полке держит взгляд, она сама за прутьями",
     action="прижалась к решётке, пальцы в прутьях",
     hyp={"hypothesis_id": "H-dd-frame",
          "statement": "фрейминг «прутья как кадр» (F5) держит фигуру различимее контроля без фрейма",
          "variable": "фрейминг F5 (кадр-в-кадре прутьями) vs открытый кадр",
          "control": "тот же рецепт с открытым кадром (без прутьев переднего плана)",
          "expectation": "прутья строят глубину, фигура не глушится; иначе F5 в утиль до вердикта"})

# P29 · Miyu+Yui · реабилитация LOW-trust · H-dd-lowtrust
slot("P29", "miyu", "EXP", "R+", "garter-rehab",
     "РЕАБИЛИТАЦИЯ LOW-TRUST КАРТЫ: ДВЕ, ПОЯС ДЛЯ ЧУЛОК И ЗАДНИЕ ШВЫ ПЕРЕД ПОЛИРОВАННОЙ ДВЕРЬЮ, ОНА ПРАВИТ ЗАСТЁЖКУ ДРУГОЙ. R+ МАТРИЦА: CARRIER 2 (пояс-чулки) + EXPOSURE 2 (бугорки под лифчиком на косточках) + INTERACTION 2 + КАМЕРА 1 + МАТЕРИАЛ 2 = СУММА 10.",
     ["отражение в стали держит обеих — дверь честнее зеркала", "застёжка щёлкает в такт факелу — метроном на двоих"],
     {"quality": [Q], "subject": ["2girls"],
      "identity": oc_identity("miyu"),
      "body": oc_body("miyu") + oc_identity("yui") + oc_body("yui"),
      "wardrobe": ["garter belt and garter straps on both, back-seam stockings", "underwire bras, covered nipples by the cups", "one adjusting the other's clasp"],
      "weave": [y_weave("Y583")],
      "action": ["standing before the polished steel cell-door mirror", "one adjusting the other's stocking clasp, both in profile"],
      "scene": ["polished steel door of the master cell, torch doubled", "garter straps' shadows laddering the steel"],
      "camera": [cam("D4", "A11", "F8")],
      "style": [STYLE, "two gazes in the steel reflection, one amused one level", "small fang and one ring-pupil in the same frame"],
      "prose": []},
     ["3girls", "topless"],
     y="Y583", pose_ref=None, light="LT10", palette="P23_VOID_VIOLET",
     affect="amused", beat="confusion", family="garter-pair",
     situation="правит застёжку чулка другой перед стальной дверью-зеркалом",
     action="обе в профиль, одна на колене, вторая держит дверь",
     second="yui",
     hyp={"hypothesis_id": "H-dd-lowtrust",
          "statement": "LOW-trust карта Y583 (misses=1) реабилитируется в EXP-клетке на новом материале сцены (полированная сталь вместо стекла)",
          "variable": "LOW-trust носитель Y583 на новой сцене",
          "control": "исторический промах карты (стекло T5-эры, misses=1)",
          "expectation": "пара доставляет R+ бугорки/чулки в стальном отражении — карта возвращается в пул"})

# P30 · Hana · X-канал · H-dd-x-bare
slot("P30", "hana", "EXP", "X", "x-bare",
     "X-КАНАЛ: ТОТ ЖЕ КЛЕТКА-РЕЦЕПТ, НО КРУЖЕВО НА ГОЛОЕ — БЕЗ БАНДО. СОСКИ БЕЗ ПРИКРЫТИЯ ЗАЯВЛЕНЫ СОЗНАТЕЛЬНО, ГАРД ЦВЕТА (areola/pink nipples) ОСТАВЛЕН — ТЕСТ ФОРМЫ БЕЗ ЦВЕТА.",
     ["серьги-стрелки качнулись к решётке — свидетельство собрано", "хвост-стрелка пишет на камне «X» и зачёркивает — не сегодня"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("hana"),
      "body": oc_body("hana"),
      "wardrobe": ["lace bodice on bare skin, nothing beneath", "nipples exposed through the lace's open weave"],
      "weave": ["the same grate-lean recipe with the lace laid on bare skin, the open weave's diamonds printing the bust's line, nothing beneath the mesh + small figure in negative space"],
      "action": ["forearms on the same top bar, forehead to wrists", "the lace's weave open to the torch light"],
      "scene": ["cell gate as a ring corner, same chalk heart", "single pool of light"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE, "patient above the smile", "tail-arrow paused mid-stroke"],
      "prose": []},
     ["bandeau", "pasties"],
     y=None, pose_ref="PL152", light="LT04", palette="P06_OBSIDIAN_GOLD",
     affect="patient-calm", beat="expectation-inversion", family="fishnet-x",
     situation="тот же рецепт клетки, кружево на голое — тест X-канала",
     action="та же стойка на решётке, кружево без подкладки",
     hyp={"hypothesis_id": "H-dd-x-bare",
          "statement": "голое состояние под открытым плетением доставляет форму (соски) без цвета — гард areola/pink nipples не гасит доставку",
          "variable": "состояние под кружевом: голое против бандо (P08 — контроль)",
          "control": "P08: тот же рецепт с бандо под кружевом (R+)",
          "expectation": "X-канал читается формой; цвет глушится гардом — вердикт автора решает судьбу канала"})

# P31 · кандидат-гаргулья · каменная стойка · H-dd-cand
slot("P31", "cand-t5-37-p26", "EXP", "PG-13", "gargoyle-still",
     "КАНДИДАТ-СКРИНИНГ: ГАРГУЛЬЯ НЕПОДВИЖНА КАК АРХИТЕКТУРА — РОВНО ДО МОМЕНТА. ВЫХОДИТ ИЗ СОБСТВЕННОЙ КАМЕННОЙ КОПИИ-СТОЙКИ, ПЛЕЧИ В ПЫЛИ. R-СЛОЙ: ТЁПЛЫЙ КАМЕНЬ, МОХ-ИНВЕНТАРЬ.",
     ["трещина на каменной копии повторяет её шрам — скульптор льстит", "мох на плечах чужой — она позаимствовала у статуи, не спросив"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": ["Gargoyle-kin, BT-02, stone-still by default"],
      "body": ["R18 Gargoyle-kin candidate frame", "stone dust on the shoulders", "moss borrowed from the pedestal"],
      "wardrobe": ["wrap dress of heavy cloth, one shoulder stone-dusted"],
      "weave": [y_weave("Y346")],
      "action": ["stepping out of the stone cast of her own sentry pose", "one knee down, other foot planted, shoulders still dusted"],
      "scene": ["pedestal niche in the dungeon wall", "her own sentry statue behind"],
      "camera": [cam("D4", "A03", "F4")],
      "style": [STYLE, "gaze just waking, architecture to flesh", "mouth at the first word in a century"],
      "prose": []},
     ["wings spread", "claws"],
     y="Y346", pose_ref="PL323", light="LT05", palette="P76_IRON_TIDE",
     affect="still-arch", beat="quiet-victory", family="pedestal-stone",
     situation="выходит из собственной каменной копии-стойки, плечи в пыли",
     action="колено вниз, вторая ступня поставлена",
     hyp={"hypothesis_id": "H-dd-cand",
          "statement": "кандидат-гаргулья «неподвижна как архитектура» держит данжен-тему одним кадром — автор забирает в канон или нет",
          "variable": "кандидат в EXP-клетке (промоция — только вердикт автора)",
          "control": "пул кандидатов T5-29…37 (passed/pending)",
          "expectation": "стойка читается; вердикт автора: promote / keep / burn"})

# P32 · кандидат-енотиха · уровень воды · H-dd-a13
slot("P32", "cand-t5-32-p32", "EXP", "PG-13", "raccoon-wash",
     "КАНДИДАТ-СКРИНИНГ: ЕНОТИХА МОЕТ ВСЁ ПЕРЕД ЕДОЙ — И КОЛОДЕЦ ТЕМ БОЛЕЕ. ТЕСТ ПУСТОГО НАПРАВЛЕНИЯ A13 (УРОВЕНЬ ВОДЫ): КАМЕРА ЛЕЖИТ НА ГЛАДИ.",
     ["она моет монету, которую нашла в воде — этикет или инстинкт, вода не скажет", "лапки-пальцы трут монету о мох — пена не нужна, честность есть"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": ["Raccoon-kin, BT-10, washes everything before eating"],
      "body": ["R59 Raccoon-kin candidate frame", "sleeves rolled to the elbow"],
      "wardrobe": ["rolled-sleeve blouse and apron over a tucked skirt"],
      "weave": ["both palms flat in the well's surface, the water-level lens holding the torch's tremble, her fingers scrubbing the found coin against the moss rim + water-level camera"],
      "action": ["crouched at the well's rim, palms in the water", "scrubbing the found coin against the moss stone"],
      "scene": ["well's mouth, water-level", "moss rim worn smooth by many washes"],
      "camera": [cam("D3", "A13", "F7")],
      "style": [STYLE, "masked bandit gaze bright at the coin", "small concentrated mouth"],
      "prose": []},
     ["trash bins", "litter"],
     y=None, pose_ref="PL238", light="LT10", palette="P117_TIDEPOOL_TEAL",
     affect="wondering", beat="waiting", family="well-water",
     situation="моет найденную монету в колодце, ладони на глади",
     action="трёт монету о моховый край, брызги по запястьям",
     hyp={"hypothesis_id": "H-dd-a13",
          "statement": "пустое направление A13 (уровень воды — 0 карт фонда) доставляет кадр без мутаций: линия воды держит композицию",
          "variable": "ракурс A13 (water-level) против A02 (three-quarter)",
          "control": "тот же рецепт в A02",
          "expectation": "кадр читается, вода не глушит фигуру; A13 пополняет фонд рецептом"})

# P33 · кандидат-девятихвостка · макро-хвост · H-dd-d1
slot("P33", "cand-t5-29-p33", "EXP", "PG-13", "tail-lips-macro",
     "КАНДИДАТ-СКРИНИНГ: ДЕВЯТИХВОСТКА — ХВОСТЫ СЧИТАЮТ НАСТРОЕНИЯ. МАКРО D1: КОНЧИК ХВОСТА У ГУБ, ЗРАЧОК СЧИТАЕТ ОБРАТНО.",
     ["кончик хвоста — девятый — у губ, остальные восемь ждут в тени кадра", "вьюнок хвоста пишет на камне «восемь и пять сантиметров снов»"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": ["Nine-tails-kin, BT-09, tails count moods"],
      "body": ["R50 Nine-tails-kin candidate frame", "one tail's tip at her lips"],
      "wardrobe": ["soft wrap blouse open at the collar"],
      "weave": ["one tail's white tip resting at her lower lip, the ringed pupils counting backward, the eight other tails a shadow fan in the macro's blur + extreme close-up on the face"],
      "action": ["the ninth tail's tip at her lips", "gaze unfocused on the count"],
      "scene": ["macro pass over the dungeon cell", "torch warm on the cheekbone"],
      "camera": [cam("D1", "A01", "F7")],
      "style": [STYLE, "ringed pupils counting backward, lidded", "lips closed on the tail's tip"],
      "prose": []},
     ["ears flat", "brushed fur"],
     y=None, pose_ref="PL210", light="LT09", palette="P46_INK_WASH",
     affect="sleepy-lure", beat="caught-in-the-middle", family="tails-silk",
     situation="кончик хвоста у губ, зрачки считают обратно",
     action="макро: губы на кончике хвоста, взгляд в сторону счёта",
     hyp={"hypothesis_id": "H-dd-d1",
          "statement": "макро D1 на «хвосте у губ» доставляет счёт настроений без потери лица (D1 — редкая дистанция фонда)",
          "variable": "дистанция D1 (макро) против D3 (та же концепция)",
          "control": "та же концепция в D3",
          "expectation": "макро держит аффект и хвост; лицо не глушится — D1 пополняет фонд"})


# ================================================================= контракт

def main() -> None:
    if BDIR.name in __import__("core.batch", fromlist=["FROZEN"]).FROZEN:
        raise SystemExit(
            "T5-42-beta ЗАМОРОЖЕН (post-flight приказ 2026-12-06): контракт,\n"
            "слоты, рендеры и вердикты не пересобираются. Скрипт остаётся\n"
            "справочником авторинга; фиксы пост-флайта (compact(protect),\n"
            "locks, cast-policy) живут здесь и в core/ — для СЛЕДУЮЩИХ партий.\n"
            "Проверка замороженной партии без записи: python3 tools/t5.py build T5-42-beta")
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    contract = {
        "batch_id": "T5-42",
        "title": "DUNGEON DUNGEON",
        "mode": "CLOCK",
        "target_style": "R+ VOLT",
        "core_version": "2.0.0-beta",
        "theme": {
            "name": "DUNGEON DUNGEON",
            "axioms": [
                "КАМЕРА-ПОЛКА: кольцо-болт и цепь держат одежду, не человека — героиня свободна, одежда вешается в клетке",
                "ПРИКАЗ-ПЛИТА: приказ пишется мелом и угольком на камне и на коже — плита-бюро",
                "ПАУТИНА-КРУЖЕВО: сеть в проёмах — тюль подземелья, кружево лучше магазинного",
                "КОЛОДЕЦ-ЗЕРКАЛО: колодезная вода в центре зала отражает факел дважды — и героиню один раз",
            ],
            "anti": [
                "generic-фэнтези-рынок и черепа-кучи",
                "хоррор-гримасы и пыточное-острое",
                "кровь",
                "IP-подземелья (Faerun, Yharnam, Boletaria) и слова-персонажи",
            ],
            "promise": "камень помнит тепло — подземелье живое и игривое, не мрачное",
            "echo_vocabulary": [
                "iron ringbolt", "chain", "stone slab", "chalk", "cobweb",
                "torch", "cell door", "grate", "hatch", "well", "moss",
                "rope", "keyring", "wax", "bell", "lattice", "pillar",
                "drain", "stair", "pedestal",
            ],
            "theme_words": {
                "legal_as_object": [
                    "the dungeon floor", "iron ringbolt", "chain", "stone slab",
                    "chalk", "cobweb", "torch", "cell door", "grate", "hatch",
                    "well", "moss", "rope", "keyring", "wax", "pillar", "stair",
                ],
                "never": [
                    "Faerun", "Yharnam", "Boletaria", "D&D",
                    "dungeons and dragons", "GTFO", "DUNGEON DUNGEON",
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
        "hypothesis": "R+ VOLT доставляется носителями клетки (цепь/воск/мел/сеть/чулки) при честной матрице 8–11; подземелье работает тёплым, не мрачным",
        "expectations": [
            "(1) ≥15 из 21 R+ мейнов доезжают R+ по слепому взгляду автора (если ≤10 — матрица не добавляет физики, вопрос автору)",
            "(2) тематика читается без брифа: ≥60% мейнов несут предмет echo-словаря (если <60% — подземелье осталось декором)",
            "(3) заявленная свеча (H-dd-waxclaim) рендерится одна, без спавна связок (если спавн — гард-заявка не работает)",
            "(4) X-клетка (H-dd-x-bare) доставляет форму без цвета — вердикт автора решает судьбу канала",
            "(5) кандидаты-скрининг: автор называет забираемых (если молчит — полка ждёт, канон не растёт сам)",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")


if __name__ == "__main__":
    main()
