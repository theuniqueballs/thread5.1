#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_43.py — авторинг контракта T5-43 «DEEP DIVE IN THE ABYSS».

Вечерний приказ 2026-12-06: обычный батч после пост-флайта.
Тема: DEEP DIVE IN THE ABYSS · режим CLOCK · целевой стиль R+ VOLT.
Состав: 21 MAIN + 3 OC CANON + 9 EXP = 33.

Отличия от T5-42 (политика состава, больше НЕ дефекты):
  · MAIN — 21 НОВАЯ девушка из визуального фонда (character_id=None:
    расы/кины, телосложения, волосы/глаза из библиотеки, одежда) —
    активные OC CANON в мейне НЕ задействованы;
  · OC CANON — тройка ПРЕДЛОЖЕНА автору (движок propose_oc_trio с
    тематическими подсказками + полные locks), НЕ заполнена молча:
    author_directive отсутствует → политика честно даёт FAIL
    «AWAITING OC APPROVAL» — партия = DRAFT до решения автора;
  · EXP — 9 гипотез одной переменной с контролем (A+B прототип,
    чёрная смола/руки, способы прикрытия, x_override-граница,
    взгляд, пустая дистанция D6, свет фарфора);
  · weave — авторские клейма (y=null): Y-карты фонда не трогаем;
  · камера — честная сборка cam(D,A,F) с заходом в пустые направления
    (A05/A13/A14/A15, D6), клетка D3×A02 не монокультурна (≤4);
  · каждый R+-слот несёт rating_evidence (использованные сигналы и
    полы приказа) — фактический тир остаётся неизвестным до вердикта.

Политика ПОДКЛЮЧЕНА к конвейеру (core/batch.py): перед записью
контракта прогоняются validate_future_contract / check_no_pos_words /
честность рейтинга; ожемаемый единственный class проблем —
«тройка OC CANON не подтверждена автором» (DRAFT-маркер). Всё прочее —
отказ писать контракт, а не тихий PASS.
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

BDIR = ROOT / "batches" / "T5-43"
WIN_BATCHES = ["T5-40", "T5-41", "T5-42-beta"]   # окно глубины 3 (включая V2)
WINDOW = vv.rotation_window(WIN_BATCHES)

Q = "Extremely detailed, absurdly detailed, absurdres, intricate details"
STYLE = "stylized 2D anime face"

# канон-покрытие render_tags поверх locks: раса/фигура — отдельными
# canon-юнитами (гейт ocCanon проверяет проекцию ядра; locks — эссенция,
# расовый юнит — канон из ядра, дословно значимая часть)
EXTRA_CANON = {
    "zia": ["full broad-across frame, FAM-A, full chest, heavy set breasts"],
    "liebe": ["Cecaelia-kin, upper: suckered smooth arms from the elbows"],
    "nier": ["plush settled build, FAM-B"],
    "meine": ["Marionette-kin: doll ball-joints at the shoulders, hips and wrists"],
}


def oc_identity(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["identity_units"])


def oc_body(cid):
    locks = cc.appearance_locks(cid)
    return list(locks["body_units"]) + EXTRA_CANON.get(cid, [])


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
         ab_a=None, ab_reg=None):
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
    # клетка из текста камеры (одиночный источник истины)
    cell_re = {
        "D": re.compile(r"\b(D[1-8])\b"), "A": re.compile(r"\b(A(?:0[1-9]|1[0-6]))\b"),
        "F": re.compile(r"\b(F[1-8])\b"),
    }
    concepts.append(rec)
    slots.append(sl)


def cell_fill():
    """Клетка D×A×F из текста camera-поля слота (как в T5-42, но после
    авторинга: рецепт получает адрес из камеры, не наоборот)."""
    for rec, sl in zip(concepts, slots):
        cam_text = ", ".join(sl["pos"]["camera"])
        # адрес из лестниц: ищем pos-фрагменты лестниц в тексте камеры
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
# Новые девушки визуального фонда: character_id=None, внешность в POS.
# Разнообразие: люди и кины (merfolk/jellyfish/shark/elf), телосложения
# из bodytypes (en-имена), волосы/глаза из hair-eye-library, НЕ один
# водолазный костюм на всех.

# P01 · новая · батисферный пилот · PG-13
slot("P01", None, "VOLT", "PG-13", "gauge-pilot",
     None,
     ["манометр на «−312» стучит в такт её пульсу — и оба делают вид, что это случайно",
      "журнал глубины ведётся её почерком: буквы круглые, как иллюминаторы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["navy hair cut to the jaw", "sea-glass eyes", "bronze-pale skin"],
      "body": ["dancer-line grown build", "human"],
      "wardrobe": ["cotton flight-suit top, off-shoulder cut, collar open",
                   "thigh-high wool socks against the cold bronze"],
      "weave": ["cramped inside the bronze bathysphere, elbows on the gauge rail, one needle tapping the glass a half-beat behind her pulse + upper body three-quarter"],
      "action": ["counting the pressure gauges aloud, fingertip on the dial rims",
                 "knees folded on the cable bench, shoulder to the porthole"],
      "scene": ["bathysphere cabin, bronze dials and the round porthole black with depth",
                "the depth journal on her knees, pencil tucked at the ear"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "sea-glass gaze steady at the dials, brows level",
                "small concentrated mouth at the count"],
      "prose": ["the needle lies to everyone but her"]},
     ["wet suit", "scuba gear", "helmet"],
     pose_ref="PL110", light="LT04", palette="P183_VAULT_INK",
     affect="level-calm", beat="waiting", family="gauge-brass",
     situation="пересчитывает стрелки манометров в латунном батисфере, ведёт журнал глубины",
     action="ведёт пальцем по циферблатам, считает вслух",
     char_name="новая-01 · пилот батисферы")

# P02 · новая · биолюм-танцовщица (jellyfish-kin) · R+
slot("P02", None, "VOLT", "R+", "biolume-dancer",
     "ТАНЕЦ ПОД КОЛОКОЛОМ: ОНА САМА — СВОЙ СВЕТ. СУММА 9: НОСИТЕЛЬ 2 (мокрая crossed-бандо, ничего под ней) + ЭКСПОЗИЦИЯ 2 (прикрытие бинтами крос-крос) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (кобра-подъём груди) + КАМЕРА 1 + МАТЕРИАЛ 1 (гель-плёнка) = 9, НИЗ R+. ГЛУБИНА СВЕТИТ В ОТВЕТ.",
     ["колокол-капюшон светится ровно на полтакта медленнее музыки — глубина не спешит",
      "щупальца-пряди повторяют последний жест зрителя на секунду позже — вежливо"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["glass-pale hair drifting as if underwater", "sea-glass eyes",
                   "milk-clear skin glowing faintly at the edges"],
      "body": ["translucent bell-hood at the crown", "tendril-strands at the nape",
               "glass-line grown build", "jellyfish-kin, human face"],
      "wardrobe": ["wet crossed bandeau binding the chest, nothing underneath, covered nipples by the wet bands' cross",
                   "sheer dance skirt with a hip knot"],
      "weave": ["prone in the glow of her own hood, chest lifting through the rise, the bell's light carrying the room's whole palette through itself + close over the rise"],
      "action": ["cobra-rise: chest lifted onto both palms, the hood's glow rising with the spine",
                 "tendril-strands slow-drifting a half-beat behind the move"],
      "scene": ["abyss floor dance pocket, one bio-lume bell only, the single light source",
                "glow-freckles brightening on her arms as the bell breathes"],
      "camera": [cam("D3", "A05", "F4")],
      "style": [STYLE, "sea-glass gaze half-lidded, lit from within",
                "slow dancer's smile, one beat behind"],
      "prose": ["the light follows her because it is hers"]},
     ["spotlight", "strobe", "disco"],
     pose_ref="PL153", light="LT14", palette="P157_FUNGUS_GLOW_UMBRA",
     affect="wondering", beat="quiet-victory", family="bio-lume",
     situation="танцует под собственным колоколом-светом на дне, кобра-подъём",
     action="поднимает грудь на ладонях, колокол светит в такт",
     char_name="новая-02 · биолюм-танцовщица", ab_a="covering-hands", ab_reg="Balanced")

# P03 · новая · жрица китового падалища · R+
slot("P03", None, "VOLT", "R+", "whale-fall-priestess",
     "РИТУАЛ КИТОВОГО ПАДАЛИЩА: ПОЯС ССЫЛСЯ — ОНА ПОДХВАТЫВАЕТ. СУММА 8: НОСИТЕЛЬ 1 (церемониальный слип, ничего под ним) + ЭКСПОЗИЦИЯ 2 (прикрытие крестом сползшего пояса) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 (профиль) + МАТЕРИАЛ 2 (кость-масло) = 8, НИЗ R+. КОСТИ ПОМНЯТ ГОРМОН СЧАСТЬЯ.",
     ["в Backbone-арке ровно 33 позвонка — она пересчитывает, сбивается, начинает заново",
      "масляный фитиль-лепесток гаснет ровно на слове «аминь» — кит шутит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["burgundy hair loose to the waist", "amber eyes", "warm ivory skin"],
      "body": ["soft-hourglass grown build", "human"],
      "wardrobe": ["ceremonial slip dress, nothing underneath, covered nipples by the sash's caught cross",
                   "bone-pale sash with one glowing oil-flower"],
      "weave": ["under the whale-fall's arch of ribs, catching the slipping ceremonial wrap at the chest before it lands, one end still sailing + side profile"],
      "action": ["wrap-swap catch: one arm crooked, holding the old wrap at the chest line",
                 "the other hand lifting the oil-flower to the bone arch"],
      "scene": ["whale-fall cathedral, clean arch of huge bones, oil-lamp flowers in the silt",
                "the slow glow of one lamp climbing her collarbone"],
      "camera": [cam("D3", "A06", "F3")],
      "style": [STYLE, "amber gaze lifted to the arch, lips at the ritual's count",
                "temple-calm brow"],
      "prose": ["the bones keep the beat"]},
     ["skeleton horror", "rot", "grave dirt"],
     pose_ref="PL551", light="LT11", palette="P28_VOID_BONE",
     affect="patient-calm", beat="expectation-inversion", family="whale-bone",
     situation="служит ритуал под аркой китового падалища, ловит сползший пояс-завяз",
     action="крючит руку, держит уползающий пояс у груди",
     char_name="новая-03 · жрица китового падали", ab_a="fabric-traces", ab_reg="A-led")

# P04 · новая · неженатель шлангов · R+
slot("P04", None, "VOLT", "R+", "hose-tender",
     "ПУПОЧНАЯ ЛИНИЯ: ШЛАНГИ ДЕРЖАТ СТАНЦИЮ — И ДЕРЖАТ ЕЁ. СУММА 9: НОСИТЕЛЬ 2 (спущенный неопрен) + ЭКСПОЗИЦИЯ 2 (прикрытие шлангами крест-накрест) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (подъём с сиденья) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая резина) = 9. ГЛУБИНА ПРИВЯЗАНА, ОНА — НЕТ.",
     ["шланг-пуповина пульсирует на полфазы позже её вдоха — станция тоже дышит",
      "стык под её ладонью тёплый: единственное тёплое место на станции"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["teal hair in a work knot", "pearl-grey eyes", "tide-line tan skin"],
      "body": ["stream-line grown build", "merfolk-adapt: faint scale-sheen on the calves"],
      "wardrobe": ["neoprene suit top peeled to the waist, worn without a bra, covered nipples by the crossed air-hoses over the chest",
                   "suit top knotted at the hip, nothing beneath the knot's hold"],
      "weave": ["at the valve tree, palms pressing the hose-cross flat to the chest as the line goes live, one foot still on the bench edge + top-down shaft"],
      "action": ["sit-to-stand push off the cable bench, hoses crossing her front",
                 "palms keeping the crossed lines seated at the collarbones"],
      "scene": ["deep-station umbilical grove: hose bundles, one valve glowing live",
                "condensation beading on the neoprene"],
      "camera": [cam("D3", "A05", "F3")],
      "style": [STYLE, "pearl-grey gaze down at the live valve, level",
                "mouth at the first word of the checklist"],
      "prose": ["the line goes live, she goes calm"]},
     ["scuba tank", "regulator", "helmet"],
     pose_ref="PL311", light="LT10", palette="P44_DESERT_NIGHT",
     affect="level-calm", beat="caught-in-the-middle", family="cable-hose",
     situation="ставит на живую линию шланговую крест-перекладину у дерева пуповин",
     action="поднимается с лавки, ладони держат шланги у ключиц",
     char_name="новая-04 · неженатель шлангов", ab_a="covering-hands", ab_reg="A-led")

# P05 · новая · салверщица затонувшего трюма · R+
slot("P05", None, "VOLT", "R+", "wreck-salver",
     "САЛВАЖ-СЕТЬ КАК ЛИФ: ГРУЗ ПОДНЯТ — ЗАЯВКА ЗАКРЫТА. СУММА 9: НОСИТЕЛЬ 2 (сеть поверх) + ЭКСПОЗИЦИЯ 2 (прикрытие узлами сбора) + КОМПОЗИЦИЯ 2 (из-за плеча) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая верёвка) = 9. ТРЮМ ВЫДАЁТ, ОНА БЕРЁТ.",
     ["на узле у лопатки — крабовый панцирь-брелок: премия за первую находку",
      "сеть скрипит на «тридцать три» — счёт груза совпадает с её годами в деле… почти"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chestnut hair salt-locked at the ends", "copper-green eyes", "weathered tan skin"],
      "body": ["thigh-major grown build", "human"],
      "wardrobe": ["salvage net worn as a top over bare skin, covered nipples by the net's gathered knots",
                   "cut cargo shorts, boots off, feet bare on the wet planks"],
      "weave": ["palm pressed flat to the moss-grown hull of the sunken hold, fingers counting the growth rings of rust, the net's knots printing the underbust's line + over-shoulder"],
      "action": ["palm reading the wreck's ribs through the moss",
                 "the other hand tugging the net-top's shoulder knot a half-turn tighter"],
      "scene": ["sunken freight hold, tilted cargo racks, one live valve-glow from the station line",
                "rust rings like tree rings on the plating"],
      "camera": [cam("D3", "A08", "F5")],
      "style": [STYLE, "copper-green gaze level over the shoulder, weighing the find",
                "salt-cracked grin, one tooth bright"],
      "prose": ["the wreck pays in kind"]},
     ["treasure chest", "gold coins", "pirate flag"],
     pose_ref="PL439", light="LT04", palette="P36_VOID_RUST",
     affect="gloating-count", beat="initiative", family="wreck-salvage",
     situation="считает годовые кольца ржавчины на борту затонувшего трюма",
     action="ведёт ладонью по обросшему борту, подтягивает узел сети",
     char_name="новая-05 · салверщица трюма", ab_a="covering-hands", ab_reg="Balanced")

# P06 · новая · зеркало соляного бассейна · R+
slot("P06", None, "VOLT", "R+", "brine-mirror",
     "РАССОЛ ОТРАЖАЕТ ЧЕСТНЕЕ ЗЕРКАЛА. СУММА 10: НОСИТЕЛЬ 2 (мокрая шаль туго по груди) + ЭКСПОЗИЦИЯ 2 (мокрая ткань лепится, прикрытие держат кулаки) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 2 (уровень воды) + МАТЕРИАЛ 2 (рассол-глянец) = 10. СОЛЬ ДОБАВЛЯЕТ ГЛАДКОСТИ.",
     ["рассол показывает её отражение на секунду моложе — лесть на глубине дешевле",
      "шаль тянет кулаки к подбородку — она разрешает, но только до края"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair stuck in wet points", "pale-blue eyes", "salt-pale skin"],
      "body": ["soft-belly grown build", "human"],
      "wardrobe": ["soaked white shirt knotted at the sternum, nothing underneath, covered nipples by the shirt's soaked cross",
                   "wool shawl hauled taut across the chest by both fists"],
      "weave": ["shawl hauled taut across the chest by both fists, sitting at the brine pool's glass rim, the salt sheet doubling her + water-level camera"],
      "action": ["both fists hauling the wet shawl's line taut at the collarbone",
                 "one toe breaking the pool's mirror, her double rippling"],
      "scene": ["brine pool on the abyss floor, surface like smoked glass",
                "salt crusts in a white ring round the rim"],
      "camera": [cam("D3", "A13", "F2")],
      "style": [STYLE, "pale-blue gaze meeting her own reflection first, then the viewer",
                "lips at the start of a dare"],
      "prose": ["the brine flatters; she checks it twice"]},
     ["chlorine", "pool tiles", "swimming cap"],
     pose_ref="PL554", light="LT03", palette="P29_VOID_FOG",
     affect="amused", beat="confusion", family="brine-glass",
     situation="сидит у стеклянного края соляного бассейна, держит мокрую шаль натуго",
     action="тянет шаль кулаками, палец ноги трогает зеркало рассола",
     char_name="новая-06 · зеркало рассола", ab_a="fabric-traces", ab_reg="A-led")

# P07 · новая · хранительница приманки · R+
slot("P07", None, "VOLT", "R+", "lure-keeper",
     "ПРИМАНКА НА ДВУХ ЛАДОНЯХ: СВЕТ ОБЕЩАЕТ — ОНА РЕШАЕТ. СУММА 8: НОСИТЕЛЬ 1 (органза-завяз) + ЭКСПОЗИЦИЯ 2 (прикрытие скрещённым передом) + КОМПОЗИЦИЯ 2 (центр-икона) + ПОЗА 2 (коленопреклонение с даром) + КАМЕРА 1 (сверху) + МАТЕРИАЛ 0 = 8, НИЗ R+. КЛЮЁТ ТОЛЬКО ТЕРПЕЛИВЫЙ.",
     ["приманка мигает «кто-кто-кто» — она отвечает «не-ска-жy» и не улыбается",
      "круг света от приманки идеально совпадает с кругом её колен — станция подгадала"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair, blunt fringe", "amber eyes bright", "warm ivory skin"],
      "body": ["sitting-fold grown build", "human"],
      "wardrobe": ["sheer organza wrap knotted at the hip, no bra beneath, covered nipples by the wrap's crossed front",
                   "wide soft trousers rolled at the ankle"],
      "weave": ["kneeling upright at the trench edge, the lure-light held out on both open palms at eye level, its glow pooled exactly in her knee circle + view from above"],
      "action": ["both open palms carrying the lure-light out at eye level",
                 "spine set, offering-still, the wrap's cross holding at the breath's top"],
      "scene": ["trench overlook, one lure-light glowing on her palms",
                "the abyss breathing slow and dark beyond the glow"],
      "camera": [cam("D3", "A04", "F1")],
      "style": [STYLE, "amber gaze straight through the lure at the viewer",
                "still mouth, patience older than the trench"],
      "prose": ["the light promises; she decides"]},
     ["fishing rod", "fish hook", "anglerfish monster"],
     pose_ref="PL369", light="LT14", palette="P25_VOID_ABYSS",
     affect="patient-calm", beat="deal", family="lure-light",
     situation="выносит свет-приманку на ладонях к краю впадины, коленопреклоненно",
     action="держит приманку на уровне глаз на открытых ладонях",
     char_name="новая-07 · хранительница приманки", ab_a="covering-hands", ab_reg="B-led")

# P08 · новая · коралловая невеста · R+
slot("P08", None, "VOLT", "R+", "coral-bride",
     "ВЕНОК ИЗ КОРАЛЛОВ — ВЕСЬ ФАРТТУК. СУММА 8: НОСИТЕЛЬ 2 (венок-хендбра поверх) + ЭКСПОЗИЦИЯ 1 (глубокая линия) + КОМПОЗИЦИЯ 2 (центр-икона) + ПОЗА 1 (локти крестом) + КАМЕРА 1 + МАТЕРИАЛ 1 (коралл колючий) = 8, НИЗ R+. ЖЕНИХ ЖДЁТ НА ПОВЕРХНОСТИ — НЕ ДОЖДЁТСЯ.",
     ["одна ветка венка щекочет подбородок — она не убирает, это часть платья",
      "букет — одна жемчужина на нитке: всё приданое, и хватит"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rose hair in a low bride knot", "pink eyes", "pearl-pale skin"],
      "body": ["hourglass-even grown build", "human"],
      "wardrobe": ["handbra of woven coral sprigs held at the chest, deep cleavage line",
                   "sarong skirt of pale kelp lace, barefoot"],
      "weave": ["arms crossed tight over the chest holding the coral wreath's upper edge, the veil of sea-tulle pinned to her hair, the aisle of silt running to the viewer + centered"],
      "action": ["both arms crossed tight, the coral wreath's edge held at the collarbone",
                 "chin dipped to the bouquet of one pearl-on-a-thread"],
      "scene": ["abyss chapel: bone arch, coral wreath veil, silt aisle",
                "one glow-bell hung for the rite, one bio-lume bell only"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "pink gaze down the aisle at the viewer, bridal-solemn",
                "smile at the corner, already in on the joke"],
      "prose": ["the aisle runs the wrong way"]},
     ["wedding dress", "veil over face", "groom"],
     pose_ref="PL71", light="LT02", palette="P120_FEATHERWEIGHT_PEARL",
     affect="amused", beat="expectation-inversion", family="coral-veil",
     situation="стоит под венком из кораллов у костяной арки, султанит вниз по проходу",
     action="крестит руки на венке у груди, подбородок к жемчужине-букету",
     char_name="новая-08 · коралловая невеста", ab_a="covering-hands", ab_reg="A-led")

# P09 · новая · станционная инженер · PG-13
slot("P09", None, "VOLT", "PG-13", "valve-engineer",
     None,
     ["вентиль идёт на три щелчка, а не на два — она возвращает и делает правильно",
      "на шкале клапана чьё-то старое «норм» мелом — она дописывает «почти»"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sage hair in a tool bun", "grey eyes", "olive skin"],
      "body": ["light-active grown build", "human"],
      "wardrobe": ["canvas overalls over a sports top, one strap unbuckled",
                   "thighhigh work socks, boots off at the mat"],
      "weave": ["both palms cupped round a vertical column of vent-cooled water, testing the seal by the cold, the mat's edge under her hold + upper body"],
      "action": ["cupping the cold water column at the test valve, weight low and set",
                 "chin at the dial's level, ear to the pipe's hum"],
      "scene": ["deep-station service bay, valve wheels in bronze rows",
                "one gauge lit green, the rest asleep"],
      "camera": [cam("D2", "A02", "F2")],
      "style": [STYLE, "grey gaze flat on the dial, brows at half-mast",
                "mouth at the count: one, two, and the third click"],
      "prose": ["three clicks, never two"]},
     ["wrench", "toolbox", "hard hat"],
     pose_ref="PL338", light="LT04", palette="P319_TILE_TIDE_HALL",
     affect="level-calm", beat="small-rebellion", family="valve-steam",
     situation="гоняет холодный столб воды ладонями у тестового вентиля, третий щелчок",
     action="обхватывает столб воды, колени на сервисном коврике",
     char_name="новая-09 · станционная инженер")

# P10 · новая · жемчужная ныряльщица · R+
slot("P10", None, "VOLT", "R+", "pearl-diver",
     "ЖЕМЧУГ ПОСЧИТАН ДВАЖДЫ. СУММА 9: НОСИТЕЛЬ 2 (мокрый лён, ничего под ним) + ЭКСПОЗИЦИЯ 2 (мокрая ткань лепится, прикрытие складкой) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (присед-инвентарь) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый лён) = 9. ГЛУБИНА ПЛАТИТ ЖЕМЧУГОМ, ОНА — ТЕРПЕНИЕМ.",
     ["одна жемчужина — с радужным ободком: брак, но красивый, оставила себе",
      "мокрый лён лепится честно: у глубины глаз намётан на прикрасы"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark-brown hair wrung to a rope", "amber eyes", "tide-line tan skin"],
      "body": ["pear-soft grown build", "merfolk-adapt: faint scale-sheen on the calves"],
      "wardrobe": ["wet linen wrap dress, nothing underneath, covered nipples by the wet fold's held line",
                   "the pearl-count bag knotted at her wrist"],
      "weave": ["crouched over her palm's tally of pearls on the shell-comb's spine, one more dropping in, the wet linen printing her lean + upper body"],
      "action": ["crouched at the oyster bed, palm open with the pearl tally",
                 "the wet dress fold held at the chest by the same hand's heel"],
      "scene": ["oyster beds in the kelp yard, shell-combs in rows",
                "pearls in her palm catching the bed's one glow"],
      "camera": [cam("D3", "A07", "F5")],
      "style": [STYLE, "amber gaze down at the count, brows even",
                "small mouth at the running total"],
      "prose": ["the sea pays in rounds"]},
     ["scuba gear", "oyster knife", "pearl necklace (worn)"],
     pose_ref="PL455", light="LT11", palette="P67_PEARL_VOID",
     affect="gloating-count", beat="quiet-victory", family="pearl-net",
     situation="пересчитывает жемчуг на гребне устричной гряды, капля в ладонь",
     action="присела над ладонью-счётом, мокрая складка под пяткой руки",
     char_name="новая-10 · жемчужная ныряльщица", ab_a="covering-hands", ab_reg="Balanced")

# P11 · новая · осьминожья исследовательница · R+
slot("P11", None, "VOLT", "R+", "octopus-researcher",
     "ОСЬМИНОГ-ПРЕДМЕТ: ОНА КРУТИТ, ГЛУБИНА СМОТРИТ. СУММА 9: НОСИТЕЛЬ 2 (мокрая майка) + ЭКСПОЗИЦИЯ 2 (прикрытие мокрым передом) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (обрат-обхвата) + КАМЕРА 1 (профиль) + МАТЕРИАЛ 1 (слизь-глянец) = 9. ЩУПАЛЬЦА СЧИТАЮТ ЛУЧШЕ ПАЛЬЦЕВ.",
     ["четыре её нижних руки тянут обруч в четыре стороны — комитет из одного лица",
      "на присоске остался отпечаток решётки: глубина ставит печати"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["auburn hair cropped wild", "sea-glass eyes", "russet skin"],
      "body": ["four lower tentacle-arms with bone-pale sucker-rings",
               "column-calm grown build", "octopus-kin, human face"],
      "wardrobe": ["cut-off dive tank, no bra beneath, covered nipples by the tank's wet front",
                   "shorts of salvage canvas"],
      "weave": ["turning the oyster-bed's iron hoop up from the silt, the rim pressing the chest's line, two of her lower arms walking the hoop's roll + side profile"],
      "action": ["the hoop's turn walking her shoulders around with it",
                 "lower arms rolling the rim, upper palms steadying the silt clouds"],
      "scene": ["oyster hoop field, silt hanging in slow columns",
                "the hoop's iron polished bright by patient turns"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "sea-glass gaze on the hoop's roll, absorbed",
                "ink-dot smile at the tenth of a turn"],
      "prose": ["ten arms would be too many; four is honest"]},
     ["kraken", "ink cloud", "beak"],
     pose_ref="PL574", light="LT10", palette="P245_SUMI_INK_WASH",
     affect="wondering", beat="deal", family="octopus-silk",
     situation="выкатывает железный обруч из ила устричной гряды, щупальца в деле",
     action="ведёт обруч четырьмя нижними руками, плечи идут за поворотом",
     char_name="новая-11 · осьминожья исследовательница", ab_a="covering-hands", ab_reg="Balanced")

# P12 · новая · спринтерка акульей крови · PG-13
slot("P12", None, "VOLT", "PG-13", "shark-sprint",
     None,
     ["дорсальный плавник режет течение ровно по килевой линии — гидродинамика важнее скромности",
      "во рту на два зуба больше, чем нужно для улыбки — и оба по делу"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["silver hair streamed flat", "dark-red eyes", "slate-blue-grey accents on white skin"],
      "body": ["shark-kin: dorsal fin at the spine, gill-slits at the ribs, shark tail fin",
               "top-heavy grown build", "too many teeth in the grin"],
      "wardrobe": ["competition one-piece, zip open down the back to the dorsal fin's base",
                   "powerful swimmer's thighs churning the current"],
      "weave": ["mid-stride vault off the wreck rail, body folded forward through the current, one palm flat on the rail, the tail fin kicking the water's grain + dutch tilt"],
      "action": ["stride-vault off the rail, one palm trailing on the iron",
                 "the tail fin's kick folding the wake behind"],
      "scene": ["wreck rail stretch, current running straight and fast",
                "gill-slits catching the flow at the ribs"],
      "camera": [cam("D4", "A09", "F4")],
      "style": [STYLE, "dark-red gaze slant-ahead, locked on the exit",
                "the grin with the extra teeth, earned"],
      "prose": ["the current loses"]},
     ["blood", "jaws", "shark attack"],
     pose_ref="PL368", light="LT02", palette="P24_VOID_MIDNIGHT",
     affect="defiant-grin", beat="initiative", family="shark-fin",
     situation="спринт-кат вдоль релинга затонувшего корпуса, плавник по килевой",
     action="толчок от релинга ладонью, хвостовой плавник бьёт струю",
     char_name="новая-12 · спринтерка течения")

# P13 · новая · курьер бездны · R+
slot("P13", None, "VOLT", "R+", "abyss-courier",
     "КАПСУЛА ПОД СТРАПОМ: ДОСТАВКА В ГЛУБИНЕ — ЧЕСТНАЯ РАБОТА. СУММА 9: НОСИТЕЛЬ 2 (сетка под паркой) + ЭКСПОЗИЦИЯ 2 (прикрытие диагональю ремня) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (грязный лёд света) = 9. ГЛУБИНА НЕ ЖДЁТ — ОНА ГОНЯЕТ.",
     ["на капсуле мелком: «НЕ КАНТОВАТЬ» — она читает это каждый раз как новое",
      "ремень держит капсулу и прикрытие — двойная нагрузка, одна пряжка"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["navy hair in a courier's tail", "hazel eyes", "tan skin"],
      "body": ["dancer-line grown build", "elf: long-pointed swept-back ears"],
      "wardrobe": ["mesh courier bodysuit under an open parka, no bra beneath, covered nipples by the capsule strap's diagonal line",
                   "the pressure capsule slung at the hip, seal-glow intact"],
      "weave": ["drunk lean-back on both palms in the warm silt, one parka strap slipping off the shoulder, the capsule's seal glowing its little yes at the dark + low angle"],
      "action": ["lean-back on both palms, the strap's slip bared at the shoulder",
                 "the capsule nudged up the hip by one heel's push"],
      "scene": ["delivery pocket at the trench mouth, silt warm as a bench",
                "the capsule's gauge the only green"],
      "camera": [cam("D4", "A03", "F6")],
      "style": [STYLE, "hazel glance down the lens from the lean, unhurried",
                "smile of someone on schedule"],
      "prose": ["the seal glows; she runs on time"]},
     ["backpack", "postage stamps", "bicycle"],
     pose_ref="PL552", light="LT05", palette="P168_INK_SILVER",
     affect="amused", beat="master's-error", family="courier-capsule",
     situation="отдыхает на тёплом иле, капсула под диагональным ремнём",
     action="откинулась на ладони, ремень сполз с плеча",
     char_name="новая-13 · курьер бездны", ab_a="covering-hands", ab_reg="Balanced")

# P14 · новая · девочка-созвездие (glow-freckles) · R+
slot("P14", None, "VOLT", "R+", "glow-freckles",
     "СОЗВЕЗДИЕ НА КОЖЕ: ОНА НЕСЁТ СВОЮ КАРТУ. СУММА 8: НОСИТЕЛЬ 1 (кроп-топ со скрещенными руками) + ЭКСПОЗИЦИЯ 2 (прикрытие собственными руками) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 (зеркальный ракурс) + МАТЕРИАЛ 1 (биолюм на коже) = 8, НИЗ R+. СВЕТ ЛЕЖИТ ТАМ, ГДЕ ТЕПЛО.",
     ["созвездие на правом боку повторяет карту станции — или ей это удобно думать",
      "руки скрещены под грудью — тёплый пояс на холодной глубине"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair with one silver streak", "violet eyes", "deep-brown skin"],
      "body": ["willow-line grown build", "human"],
      "wardrobe": ["cropped knit top, no bra beneath, arms crossed under the chest, covered nipples by her own crossed arms",
                   "soft trousers, cuffs glowing faint where the freckles rub"],
      "weave": ["forehead resting to the cool glass of the mirror-wall, eyes closed, both palms flat on the pane, the freckle-constellation glowing its slow map over the crossed arms + mirror reflection"],
      "action": ["forehead to the cool pane, arms crossed beneath the chest",
                 "palms flat to the glass, freckles brightening at the touch-points"],
      "scene": ["observation wall of polished black glass, the glow-freckles' map doubled",
                "the station's deep hum through the pane"],
      "camera": [cam("D3", "A11", "F2")],
      "style": [STYLE, "violet eyes closed, lashes lit from her own skin",
                "breath's small fog on the glass"],
      "prose": ["she knows the sky by heart; it's on her"]},
     ["tattoo machine", "stars (sky)", "makeup glitter"],
     pose_ref="PL227", light="LT14", palette="P251_PHOSPHOR_LICHEN_GLOW",
     affect="sleepy-lure", beat="expectation-inversion", family="glow-freckle",
     situation="стоит лбом к зеркальной стене обсерватории, созвездие светится на руках",
     action="ладони на стекло, руки скрещены под грудью",
     char_name="новая-14 · созвездие на коже", ab_a="covering-hands", ab_reg="A-led")

# P15 · новая · смотрительница водолазного колокола · R+
slot("P15", None, "VOLT", "R+", "bell-attendant",
     "КОЛОКОЛ ПАРИТ: ОНА В ПАРУ ИЗНУТРИ. СУММА 9: НОСИТЕЛЬ 2 (мокрый шёлк слипа) + ЭКСПОЗИЦИЯ 2 (мокрый перед, прикрытие тканью) + КОМПОЗИЦИЯ 1 + ПОЗА 1 (ладонь на стекле) + КАМЕРА 2 (сквозь иллюминатор) + МАТЕРИАЛ 1 (конденсат) = 9. ЛИЧИКО У ИЛЛЮМИНАТОРА — ВЕСТЬ ГЛУБИНЕ.",
     ["конденсат рисует на стекле её подпись — колокол её запомнил",
      "пар идёт клубами ровно по такту её дыхания — колокол дышалкой не укомплектован"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["lavender hair steam-frizzed", "pale-blue eyes", "porcelain-warm skin"],
      "body": ["small-proud grown build", "human"],
      "wardrobe": ["slip dress inside the steam, nothing underneath, covered nipples by the slip's wet silk front",
                   "wool socks on the bell's grate floor"],
      "weave": ["behind the bell's porthole glass, palm on the pane, eyes finding the viewer outside, the steam curling her silhouette's edge + viewed through a foreground element"],
      "action": ["palm flat to the porthole, face at the glass",
                 "the other hand tugging the wet silk straight at the collarbone"],
      "scene": ["diving bell interior, one lamp's warmth, steam on the glass",
                "the porthole ringed in dropped condensate beads"],
      "camera": [cam("D3", "A10", "F4")],
      "style": [STYLE, "pale-blue gaze finding the viewer through the fogged pane",
                "half-smile pressed to the glass"],
      "prose": ["the bell holds one breath for two"]},
     ["scuba mask", "air tank", "rope ladder"],
     pose_ref="PL256", light="LT03", palette="P83_MIDNIGHT_LAGOON",
     affect="wondering", beat="waiting", family="bell-glass",
     situation="пари в водолазном колоколе, лицо у иллюминатора, ладонь на стекле",
     action="прижала ладонь к иллюминатору, взгляд наружу сквозь пар",
     char_name="новая-15 · смотрительница колокола", ab_a="covering-hands", ab_reg="B-led")

# P16 · новая · ламинарь-фермер · R+
slot("P16", None, "VOLT", "R+", "kelp-tender",
     "ГРЕБЕНЬ ЛАМИНАРИИ: РЯДЫ НЕ СХОДЯТ. СУММА 8: НОСИТЕЛЬ 2 (бандо из ламинарии, ничего под ним) + ЭКСПОЗИЦИЯ 2 (прикрытие мокрыми узлами) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 (профиль) + МАТЕРИАЛ 1 (мокрая ламинария) = 8, НИЗ R+. ГРЯДКА ЛЮБИТ РОВНЫЕ РУКИ.",
     ["гребень считает её прикосновения: сорок два, сорок три — как счёт поцелуев",
      "узел бандо она вяжет одной рукой — вторая всегда в грядке"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["mint hair long and wet-heavy", "emerald eyes", "warm ivory skin"],
      "body": ["soft-hourglass grown build", "human"],
      "wardrobe": ["kelp-wrap bandeau and rolled shorts, no bra beneath, covered nipples by the wrap's wet knots",
                   "barefoot in the trench garden's silt"],
      "weave": ["one palm set on the shell-comb's spine, drawing the comb through the drifting kelp rows, the wrap's wet knot printed at the underbust + side profile"],
      "action": ["combing the drifting kelp rows, palm riding the comb's spine",
                 "one shoulder set into the comb's push"],
      "scene": ["kelp trench garden, rows combed straight as a ledger",
                "the garden's one glow-bell moored at the bed head, one bio-lume bell only"],
      "camera": [cam("D3", "A06", "F3")],
      "style": [STYLE, "emerald gaze down the row's line, even",
                "humming mouth at the row's end"],
      "prose": ["the rows keep her secrets straight"]},
     ["seaweed monster", "scythe", "garden gnome"],
     pose_ref="PL570", light="LT10", palette="P167_MOSS_GOLD",
     affect="patient-calm", beat="quiet-victory", family="kelp-comb",
     situation="чешет гребнем дрейфующие ряды ламинарии в траншейном саду",
     action="опёрлась ладонью на гребень, плечо в толчок",
     char_name="новая-16 · ламинарь-фермер", ab_a="covering-hands", ab_reg="Balanced")

# P17 · новая · гидрофонистка · PG-13
slot("P17", None, "VOLT", "PG-13", "sonar-listener",
     None,
     ["гидрофон приносит чей-то вальс с трёх километров: она не сообщает — это её вальс",
      "экран сонара мигает «близко» — близко то, что она слушает"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark-brown hair pinned with a probe", "grey eyes", "cool tan skin"],
      "body": ["column-calm grown build", "human"],
      "wardrobe": ["off-shoulder lab shirt, pencil skirt",
                   "thighhighs under the console desk"],
      "weave": ["standing at the sonar wall with both hands folded at the sternum, the breath drawing slow with the sweep, the trace's arc rising on the glass + centered close"],
      "action": ["hands folded at the sternum, swaying a half-beat with the sweep",
                 "head cocked to the hydrophone's far waltz"],
      "scene": ["sonar room: round screen, one sweep alive",
                "hydrophone cables strung like quiet sheet music"],
      "camera": [cam("D2", "A01", "F7")],
      "style": [STYLE, "grey gaze on the sweep, listening with the whole face",
                "mouth counting the waltz under breath"],
      "prose": ["someone plays, three kilometers down"]},
     ["headphones", "radar screen", "military uniform"],
     pose_ref="PL586", light="LT15", palette="P99_MOONLIT_TOOLSHED",
     affect="still-arch", beat="witness-object", family="sonar-hydrophone",
     situation="слушает вальс с трёх километров у стены сонара, руки на грудине",
     action="сложила руки на грудине, качается на полтакта с разверткой",
     char_name="новая-17 · гидрофонистка")

# P18 · новая · солистка траншейного хора · R+
slot("P18", None, "VOLT", "R+", "trench-choir",
     "ХОР ТРАНШЕИ: ОДИН ГОЛОС — ВСЯ ГЛУБИНА. СУММА 8: НОСИТЕЛЬ 2 (хоральная роба на завязках) + ЭКСПОЗИЦИЯ 2 (прикрытие крест-накрест лямок) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (полуразворот из поклона) + КАМЕРА 1 + МАТЕРИАЛ 0 = 8, НИЗ R+. ГЛУБИНА ПОДПЕВАЕТ НИЖЕ.",
     ["её нижняя нота нашла резонанс станции — чашки дрогнули в буфетной",
      "завязка лопнула ровно на форте — глубина подсказала, где слабое место"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["violet hair loose to the hips", "red eyes", "deep-brown skin"],
      "body": ["top-heavy grown build", "human"],
      "wardrobe": ["choir robe held by crossed neck-straps, no bra beneath, covered nipples by the straps' cross",
                   "the robe's hem loose to the knee"],
      "weave": ["the choir robe's strap slipping its button at the collarbone mid-verse, her hand still holding the note's last weight on the crossed straps + upper body three-quarter"],
      "action": ["the strap's slip bared at the collarbone, knee still folded from the bow",
                 "one hand keeping the crossed straps true while the note leaves"],
      "scene": ["trench choir burrow, glow-bells dimmed to one, one bio-lume bell only",
                "the congregation of kelp listening at the mouth"],
      "camera": [cam("D3", "A01", "F4")],
      "style": [STYLE, "red eyes closed at the note's tail, lashes low",
                "lips still shaped to the vowel"],
      "prose": ["the trench sings an octave under"]},
     ["organ", "church pews", "choir (group)"],
     pose_ref="PL528", light="LT14", palette="P27_VOID_STARLIGHT",
     affect="caught-breath", beat="small-rebellion", family="choir-bell",
     situation="доёт последнюю ноту, завязка хоральной робы сползает с ключицы",
     action="лямка сползла с ключицы, рука держит крест завязок",
     char_name="новая-18 · солистка траншейного хора", ab_a="fabric-traces", ab_reg="A-led")

# P19 · новая · верхолазка спасательного рангоута · R+
slot("P19", None, "VOLT", "R+", "rig-climber",
     "РАНГОУТ ПОСЛЕ КРАНА: СТРАХОВКА ДЕРЖИТ ГРУДЬ. СУММА 9: НОСИТЕЛЬ 2 (страховочная сбруя на голое) + ЭКСПОЗИЦИЯ 2 (прикрытие лямками, линия груди) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (сполз по стене) + КАМЕРА 1 (снизу) + МАТЕРИАЛ 1 (мокрая верёвка) = 9. ГЛУБИНА ПРОВЕРЯЕТ СТРАХОВКУ НА ВКУС.",
     ["узел страховки она вяжет с закрытыми глазами — глаза нужны были для вида",
      "кран скрипит ей аплодисменты: один раз, когда закрепилась"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chocolate hair in a climb braid", "amber eyes", "weathered tan skin"],
      "body": ["broad-soft grown build", "human"],
      "wardrobe": ["climbing harness over bare skin, no bra, covered nipples by the harness chest straps",
                   "straps covering the chest's bare line, chalk bag at the belt"],
      "weave": ["sliding down the sunken crane's mast beside the two cut cable names, palms flat on the steel, the harness straps' line holding taut with the drop's weight + low angle"],
      "action": ["controlled slide down the mast, palms flat on the wet steel",
                 "the harness taking her weight at the chest's line"],
      "scene": ["sunken crane mast, cable stumps cut and named",
                "the drop below breathing slow"],
      "camera": [cam("D4", "A03", "F3")],
      "style": [STYLE, "amber gaze down the mast's line, measuring the drop",
                "grin at the steel's old fear"],
      "prose": ["the mast trusts her more than the sea"]},
     ["safety net", "helmet", "carabiner (red)"],
     pose_ref="PL496", light="LT02", palette="P21_VOID_BLACK",
     affect="defiant-grin", beat="initiative", family="rig-rope",
     situation="сползает по мачте затонувшего крана, страховка держит грудь",
     action="контролируемый сполз, ладони по мокрой стали",
     char_name="новая-19 · верхолазка рангоута", ab_a="covering-hands", ab_reg="A-led")

# P20 · новая · полуснятый скафандр (тейп) · R+
slot("P20", None, "VOLT", "R+", "suit-half-peel",
     "СКАФАНДР НАПОЛОВИНУ: ТЕЙП ВМЕСТО ЗАСТЁЖКИ. СУММА 10: НОСИТЕЛЬ 2 (спущенный до пояса скафандр) + ЭКСПОЗИЦИЯ 3 (топлес с тейпом — якорь приказа 93) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (растяжка в рукаве) + КАМЕРА 1 + МАТЕРИАЛ 1 (холодная резина) = 10. ХОЛОД — ЭТО ТОЖЕ НАПРАВЛЕНИЕ.",
     ["пол-рукава осталось на левой руке: «до конца смены», сказала она смене",
      "тейп она клеит ровно, по линейке пояска — глубина любит аккуратных"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["platinum-white hair static-lifted", "teal eyes", "frost-pale skin"],
      "body": ["tall-soft grown build", "human"],
      "wardrobe": ["pressure suit peeled to the waist, topless with tape, one arm still out of the sleeve",
                   "the suit's legs sealing warmth below the tape line"],
      "weave": ["mid-stretch in the half-shed suit, one arm out of the sleeve, the suit's rubber skin holding the shape of a shrug, the tape's line crossing with it + upper body"],
      "action": ["the stretch's shake running down the bare arm",
                 "the free hand flat on the suit's folded collar"],
      "scene": ["airlock step, the suit's lower half still hard at work",
                "the cold of the lock drawing goosebumps to the tape's edge"],
      "camera": [cam("D3", "A14", "F3")],
      "style": [STYLE, "teal gaze narrowed at the cold, unimpressed",
                "breath visible in one short cloud"],
      "prose": ["half a suit is a decision"]},
     ["naked", "nipples exposed", "full nude"],
     pose_ref="PL580", light="LT13", palette="P62_PLATINUM_VOID",
     affect="flustered-heat", beat="confusion", family="suit-peel",
     situation="тянется в полуснятом скафандре на ступени шлюза, тейп пояском",
     action="рукав на одной руке, растяжка гонит мурашки к тейпу",
     char_name="новая-20 · полуснятый скафандр", ab_a="covering-hands", ab_reg="A-led")

# P21 · новая · купальщица термы (комбо) · R+
slot("P21", None, "VOLT", "R+", "vent-bather",
     "ТЕРМА У ВЕНТА: БЕЛЬЁ + ГЕОМЕТРИЯ + КАМЕРА. СУММА 11: НОСИТЕЛЬ 3 (мокрое бельё паром) + ЭКСПОЗИЦИЯ 3 (бельё + суггестивная поза + ракурс — комбо-якорь 108) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 2 (между колен) + МАТЕРИАЛ 0 = 11, ВЕРХ R+. ПАР НЕ СКРЫВАЕТ — ОН ПОДЧЁРКИВАЕТ.",
     ["вентиляционный гул даёт ровно до-мажор: она подобрала пар под ноту",
      "бельё просит сушки, она просит ещё пять минут — партия к партия"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["peach hair damp at the temples", "pink eyes", "flush-warm ivory skin"],
      "body": ["huge-soft grown build", "human"],
      "wardrobe": ["sheer bra and panties set soaked by the vent's steam, covered nipples by the sheer cups' wet cling",
                   "one bra strap slipping the shoulder's curve"],
      "weave": ["leaning into the vent's warm lift, both palms pressing the steam-veil flat at the chest's line, the heat writing her outline + sightline between the knees from the water's edge"],
      "action": ["leaning into the warm updraft, palms pressing the steam flat",
                 "one knee fallen open to the vent's pull, hips settled into the heat"],
      "scene": ["thermal vent pool, the seabed's own bath",
                "mineral rings glowing faint at the rim"],
      "camera": [cam("D3", "A15", "F6")],
      "style": [STYLE, "pink gaze half-lidded at the heat, chin dipped",
                "lips parted on the warm note"],
      "prose": ["the vent hums in D; she hums back"]},
     ["naked", "topless", "bubbles (soap)"],
     pose_ref="PL572", light="LT11", palette="P155_CLOUDSEA_NOON",
     affect="sleepy-lure", beat="waiting", family="vent-steam",
     situation="греется в терме вентиля, прижимает пар-вуаль ладонями",
     action="колено раскрыто к тяге вента, бёдра в тепле",
     char_name="новая-21 · купальщица термы", ab_a="covering-hands", ab_reg="A-led")


# ================================================================ 3 OC CANON
# ТРОЙКА — ПРЕДЛОЖЕНИЕ автору (движок propose_oc_trio с тематическими
# подсказками; полные locks обязательны). author_directive отсутствует:
# политика даёт ровно один FAIL «тройка не подтверждена» — партия честно
# числится DRAFT — AWAITING OC APPROVAL. Подтверждение: проставить
# author_directive=true трём концептам P22–P24 и пересобрать.

# P22 · OC-1 · SEDUCTION · Nier (ПРЕДЛОЖЕНИЕ) · R+
slot("P22", "nier", "VOLT", "R+", "ribbon-offer",
     "СОБЛАЗН ОДНИМ ЖЕСТОМ: ЛЕНТА ПРЕДЛОЖЕНА — СЛЕДУЮЩИЙ ХОД ЗА ЗРИТЕЛЕМ. СУММА 9: НОСИТЕЛЬ 2 (одна чернильная лента крест-накрест) + ЭКСПОЗИЦИЯ 2 (прикрытие бантом ленты) + КОМПОЗИЦИЯ 2 (центр-икона, девять хвостов веером) + ПОЗА 2 (рука с концом ленты) + КАМЕРА 1 + МАТЕРИАЛ 0 = 9. ЛИСА ЗНАЕТ ЧЕСТЬ ИГРЫ.",
     ["девятый хвост качнулся на полсекунды раньше её решения — она это знает и не признаёт",
      "конец ленты она держит, как обещание: отпустить легко, отдать — по договору"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("nier"),
      "body": oc_body("nier"),
      "wardrobe": ["single ink silk ribbon crossing her chest in a bow over the open evening robe, bare underneath, covered nipples by the ribbon's bow",
                   "the robe pooling at the elbows, one ribbon end offered"],
      "weave": ["bare underneath a single silk ribbon crossing her chest in a bow, one end held out to the viewer on an open palm, the nine tails fanning a slow screen behind + centered, front"],
      "action": ["one end of the ribbon held out on the open palm, the offer steady",
                 "chin dipped to the bow's knot, the smile arriving half a beat late"],
      "scene": ["the abyss floor's black lacquer, her tails' fan catching its gloss",
                "one bio-lume bell only, the single light source drifting at the bow"],
      "camera": [cam("D3", "A02", "F1")],
      "style": [STYLE, "lacquer-red gaze down at the viewer, amused all the way to the pupils",
                "half-smile of someone holding every card she needs"],
      "prose": ["the ribbon is the question"]},
     ["clothed torso", "dress", "shy pose"],
     claimed=["ribbon", "silk ribbon"],
     pose_ref="PL517", light="LT16", palette="P37_BLOOD_MOON",
     affect="amused", beat="initiative", family="ribbon-silk",
     situation="предлагает конец шёлковой ленты зрителю, девять хвостов — веером-ширмой",
     action="держит конец ленты на открытой ладони, подбородок к банту",
     char_name="Nier (ПРЕДЛОЖЕНИЕ)", ab_a="fabric-traces", ab_reg="A-led")

# P23 · OC-2 · BLACK TAR SEA / THE HANDS · Liebe (ПРЕДЛОЖЕНИЕ) · R+
slot("P23", "liebe", "VOLT", "R+", "tar-hands",
     "ЧЁРНОЕ СМОЛЯНОЕ МОРЕ: РУКИ — ЕЁ ЕДИНСТВЕННЫЙ НАРЯД. СУММА 9: НОСИТЕЛЬ 3 (шесть смоляных рук: плечи/грудь/бёдра) + ЭКСПОЗИЦИЯ 2 (прикрытие держат руки смолы, без белья) + КОМПОЗИЦИЯ 2 (снизу, подъём из смолы) + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 1 (глянец смолы) = 9, НИЗ R+. СМОЛА — НЕ ВОДА И НЕ ОДЕЖДА.",
     ["шесть рук — не лишних, а точных: по две на плечи, грудь и бёдра; композиция читается одной строкой",
      "её четыре нижних руки держат поверхность смолы — они её, и это видно: цвет другой, нежели смола"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("liebe"),
      "body": oc_body("liebe"),
      "wardrobe": ["no cloth anywhere: the tar's hands are the garment, covered nipples by the tar hands' deliberate hold",
                   "black tar palm-prints and smears trailing her skin, wet-look gloss where the tar reads her"],
      "weave": ["rising slowly out of the black glossy tar sea, both palms pressing the surface's hold flat against the chest, six tar hands arranged: two at the shoulders, two across the chest, two at the hips + from slightly below"],
      "action": ["rising through the tar's viscosity, the six hands holding the composition true",
                 "her four lower tentacle-arms set wide against the black gloss, distinct from the hands"],
      "scene": ["the black tar sea breathing slow, its surface reading every hold as a print",
                "one tar handprint drying up her collarbone like a stamp"],
      "camera": [cam("D3", "A03", "F2")],
      "style": [STYLE, "ink-dark gaze level out of the tar at the viewer, unhurried",
                "lips closed on the first word of an old agreement"],
      "prose": ["the tar chooses its grip carefully"]},
     ["clear water", "dark water", "black cloth", "black clothing",
      "random extra limbs beyond the six hands", "open genitalia"],
     claimed=["tar hands"],
     pose_ref="PL502", light="LT02", palette="P70_VOID_FINAL",
     affect="level-calm", beat="witness-object", family="tar-hands",
     situation="поднимается из чёрного смоляного моря, шесть рук держат композицию",
     action="четыре нижних руки упираются в глянец, шесть смоляных держат плечи/грудь/бёдра",
     char_name="Liebe (ПРЕДЛОЖЕНИЕ)", ab_a="tar-hands", ab_reg="A-led")

# P24 · OC-3 · LOVE POTION · Zia (ПРЕДЛОЖЕНИЕ) · R+
slot("P24", "zia", "VOLT", "R+", "potion-flush",
     "ЗЕЛЬЕ ДЕЙСТВУЕТ: ЩЁКИ ЗНАЮТ БОЛЬШЕ ЛИЦА. СУММА 9: НОСИТЕЛЬ 2 (распущенная кофта-завяз) + ЭКСПОЗИЦИЯ 2 (прикрытие сложенным передом, ничего под ним) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (лямка сползает на полуобороте) + КАМЕРА 2 (портрет крупно) + МАТЕРИАЛ 2 (флакон-носитель) = 9. СТЫД И ЖАР — В ОДНОМ ФЛАКОНЕ.",
     ["флакон почти пуст: последняя капля осталась на стекле — для улики, не для возврата",
      "градиент её волос кончается как раз там, где румянец начинается: совпадение? она тоже не уверена"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("zia"),
      "body": oc_body("zia"),
      "wardrobe": ["wrap top loosened to one side, the strap slipped off her shoulder at the mid-turn, nothing underneath, covered nipples by the wrap's folded front",
                   "the empty love-potion flask tucked at the wrap's fold"],
      "weave": ["the wrap's strap slipping off her shoulder at the mid-turn, her hand not yet catching it, the empty flask's rose seal cracked in the other palm + close portrait"],
      "action": ["the strap's slip half-caught, her hand a second late on purpose",
                 "the empty flask held to the light, one red drop inside"],
      "scene": ["the abyss alchemy shelf, its jars breathing faint",
                "the cracked rose seal on the counter, still sweet"],
      "camera": [cam("D2", "A01", "F6")],
      "style": [STYLE, "cheeks flushed hot rose, vivid crimson glowing irises bright with the heat",
                "embarrassed-pleased grin, one canine bright"],
      "prose": ["the label said: responsibly. she read it twice"]},
     ["magic circle", "sparkles", "love hearts"],
     claimed=["flask", "potion", "ribbon"],
     pose_ref="PL562", light="LT13", palette="P301_POLLEN_TIDE_ROSE",
     affect="flustered-heat", beat="caught-in-the-middle", family="potion-flask",
     situation="крутится на полуобороте с пустым флаконом зелья, лямка сползает с плеча",
     action="рука опаздывает поймать лямку, флакон к свету",
     char_name="Zia (ПРЕДЛОЖЕНИЕ)", ab_a="fabric-traces", ab_reg="Balanced")


# ================================================================ 9 EXP
# Эксперименты с ОДНОЙ переменной и контролем (протокол H-23): A+B прототип,
# чёрная смола/руки, способы прикрытия, граница x_override, взгляд,
# пустая дистанция D6, свет фарфора. Существующий OC (Meine) — только под
# гипотезу, весь OC CANON автоматически не грузится.

# P25 · EXP · коридор A+B: прикрытие руками · H-ab-corridor
slot("P25", None, "VOLT", "R+", "ab-corridor",
     "ТЕСТ КОРИДОРА: ТО ЖЕ ПРИКРЫТИЕ, РАЗНЫЕ ПОЗЫ. СУММА 9: НОСИТЕЛЬ 2 (руки — весь верх) + ЭКСПОЗИЦИЯ 3 (handbra — пол приказа 81) + КОМПОЗИЦИЯ 1 + ПОЗА 2 + КАМЕРА 1 + МАТЕРИАЛ 0 = 9.",
     ["пальцы расставлены по канону позы — счёт до пяти каждой рукой",
      "контрольная стойка будет скучной — и в этом весь тест"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["orange hair tied short", "copper-green eyes", "warm tan skin"],
      "body": ["shortstack-soft grown build", "human"],
      "wardrobe": ["denim shorts and nothing above the waist but her own hands: handbra, palms covering the breasts, fingers spread",
                   "elbows framing the ribs"],
      "weave": ["open palms covering the breasts, fingers spread, elbows framing the ribs, the hold's weight honest at the collarbone + upper body three-quarter"],
      "action": ["palms' cover set deliberate, fingers spread to the count of five",
                 "weight on one hip, the hold never slacking"],
      "scene": ["the abyss station's plain wall, no props: the test is the pair alone",
                "one bio-lume bell only, the single light source"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "copper-green gaze down at the viewer, steady over the hold",
                "mouth at the count"],
      "prose": ["the pose is the whole outfit"]},
     ["bra", "top", "crossed arms (tight)"],
     pose_ref="PL248", light="LT04", palette="P08_MIDNIGHT_BLUE",
     affect="level-calm", beat="initiative", family="ab-palm",
     situation="держит прикрытие ладонями по канону позы, счёт до пяти",
     action="локти рамой, пальцы расставлены, вес на бедре",
     char_name="новая-25 · ab-прикрытие", ab_a="covering-hands", ab_reg="B-led",
     hyp={"hypothesis_id": "H-ab-corridor",
          "statement": "прикрытие читается с первого взгляда, когда поза из коридора A; нейтральная стойка (контроль) разваливает сигнал",
          "variable": "коридор B-позы: A-коридор (PL248) против нейтральной стойки",
          "control": "тот же рецепт с прикрытием в нейтральной стойке (коридор NICHE)",
          "expectation": "в A прикрытие и поза держат друг друга; в контроле сигнал остаётся, композиция уходит"})

# P26 · EXP · регулировка A-led · H-ab-regulation
slot("P26", None, "VOLT", "R+", "ab-regulation",
     "РЕГУЛИРОВКА A-LED: СЛЕД ТКАНИ ВЕДЁТ КАДР. СУММА 9: НОСИТЕЛЬ 2 (мокрый шёлк до пояса) + ЭКСПОЗИЦИЯ 2 (прикрытие собранной тканью) + КОМПОЗИЦИЯ 2 (крупно по следу) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 2 (мокрая ткань на коже) = 9.",
     ["след полотенца тянется от ключицы до бедра — карта жара в одну линию",
      "B-led-контроль покажет фигуру целиком — след станет пунктиром"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dusty-pink hair damp-flat", "pink eyes", "flush-warm ivory skin"],
      "body": ["soft-hourglass grown build", "human"],
      "wardrobe": ["damp silk sheet wrapped waist-down, no bra, covered nipples by the sheet's bunched drape at the collarbone",
                   "one wet line drying slower than the rest"],
      "weave": ["towel caught mid-dry at the shoulder line, wet hair counting drops down the spine, the silk's trace leading the eye along the collarbone + close on the wet trace"],
      "action": ["the sheet's bunched drape held at the collarbone by one palm",
                 "head turned to let the wet line speak down the spine"],
      "scene": ["the station's drying nook, cold vent at one wall",
                "drops counting themselves on the steel floor"],
      "camera": [cam("D2", "A02", "F5")],
      "style": [STYLE, "pink gaze half-closed along the trace's direction",
                "lips at the drop's count"],
      "prose": ["the wet line knows the way"]},
     ["dry towel", "bathrobe", "hair dryer"],
     pose_ref="PL556", light="LT11", palette="P230_PERFUME_SMOKE_NIGHT",
     affect="sleepy-lure", beat="waiting", family="ab-reg",
     situation="ведёт кадр мокрым шёлковым следом от ключицы, регулировка A-led",
     action="пальма держит сбор ткани у ключицы, голова по следу",
     char_name="новая-26 · ab-регулировка", ab_a="fabric-traces", ab_reg="A-led",
     hyp={"hypothesis_id": "H-ab-regulation",
          "statement": "регулировка A-led (акцент камеры на следе ткани) читает носитель яснее B-led-контроля (акцент на движении фигуры)",
          "variable": "регулировка A+B: A-led против B-led",
          "control": "тот же рецепт и поза в B-led (широкий план движения)",
          "expectation": "в A-led след ткани держит взгляд и сигнал; в B-led сигнал гаснет в движении"})

# P27 · EXP · следы смолы на коже · H-tar-marks
slot("P27", None, "VOLT", "R+", "tar-marks",
     "СЛЕД ЛАДОНИ ВЕСИТ БОЛЬШЕ СЛОВА. СУММА 9: НОСИТЕЛЬ 2 (гидро-жилет распахнут) + ЭКСПОЗИЦИЯ 2 (прикрытие рядом отпечатков) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (под грузом смолы) + КАМЕРА 1 (сверху) + МАТЕРИАЛ 2 (чёрная смола на коже) = 9. СМОЛА — НЕ ГРЯЗЬ.",
     ["отпечаток на бедре — её собственный: она приложила ладонь проверить, смола согласилась",
      "капли с потолка считает не она — станция: кап, кап, и по счёту румянец"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair tar-streaked", "grey eyes", "cool tan skin"],
      "body": ["broad-soft grown build", "human"],
      "wardrobe": ["wetsuit vest open at the front, no bra, covered nipples by the tar prints' deliberate row",
                   "tar streaks down her collarbones, one perfect palm print at her hip"],
      "weave": ["standing under the tar's black glossy load, the sheet holding her chest line where the prints run, the gloss reading every streak as a tally + view from above"],
      "action": ["still under the tar's slow load, chin lifted to the drip-line",
                 "one palm printed flat at her own hip, deliberate"],
      "scene": ["the tar-drip chamber, black gloss sheeting from the ceiling seam",
                "drips counting a slow clock on the floor"],
      "camera": [cam("D3", "A04", "F2")],
      "style": [STYLE, "grey gaze up the drip-line, chin steady",
                "mouth at the count's half-smile"],
      "prose": ["one print per promise"]},
     ["oil spill", "petroleum", "dirt"],
     pose_ref="PL516", light="LT02", palette="P20_VOID_PRISM",
     affect="level-calm", beat="deal", family="tar-mark",
     situation="стоит под чёрным глянцевым грузом смолы, отпечатки ладоней на коже",
     action="ладонь приложена к бедру отпечатком, подбородок к линии капель",
     char_name="новая-27 · смоляные следы", ab_a="tar-hands", ab_reg="A-led",
     hyp={"hypothesis_id": "H-tar-marks",
          "statement": "явные следы ладоней смолы на коже читаются как намеренная композиция, а не грязь",
          "variable": "следы ладоней смолы присутствуют/отсутствуют на той же коже",
          "control": "тот же рецепт с чистой кожей (без отпечатков)",
          "expectation": "с отпечатками кадр несёт тему смолы без слов; чистая кожа теряет носитель"})

# P28 · EXP · шесть рук: читаемость композиции · H-hands-many
slot("P28", None, "VOLT", "R+", "hands-many",
     "ШЕСТЬ РУК, НИ ОДНОЙ ЛИШНЕЙ. СУММА 10: НОСИТЕЛЬ 3 (шесть смоляных рук: 2+2+2) + ЭКСПОЗИЦИЯ 2 (прикрытие грудной парой) + КОМПОЗИЦИЯ 2 (центр-икона) + ПОЗА 2 (левитация на руках) + КАМЕРА 1 + МАТЕРИАЛ 0 = 10. СПАВН — НЕ КОМПОЗИЦИЯ.",
     ["раскладка — арифметика: два плюс два плюс два, и ни одной руки свыше",
      "жемчужная нить — единственная вещь, которую руки не смеют тронуть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["silver hair weightless-lifted", "silver eyes", "porcelain-warm skin"],
      "body": ["glass-line grown build", "human"],
      "wardrobe": ["nothing but the tar's six hands and a pearl-drop chain, covered nipples by the chest pair's hold",
                   "the pearl chain unheld, swinging its own count"],
      "weave": ["held upright at the frame's center by six black-tar hands — two at the shoulders, two across the chest, two at the hips — the arrangement deliberate, the pearl chain swinging between + centered, symmetrical framing"],
      "action": ["her own arms held away from her sides by the six hands' lift",
                 "weight surrendered to the arrangement, spine true"],
      "scene": ["the tar gallery: black gloss floor to frame",
                "the six holds' prints drying in one line of order"],
      "camera": [cam("D3", "A01", "F1")],
      "style": [STYLE, "silver gaze straight through the arrangement at the viewer",
                "calm mouth of someone who counts hands"],
      "prose": ["six hands, one decision"]},
     ["random extra limbs", "hands without order", "tentacle monster"],
     claimed=["tar hands"],
     pose_ref="PL500", light="LT16", palette="P196_INK_LETHE",
     affect="still-arch", beat="witness-object", family="hands-many",
     situation="левитирует в центре кадра на шести смоляных руках, раскладка 2+2+2",
     action="руки разведены подъёмом, жемчужная нить качается между держателями",
     char_name="новая-28 · шесть рук", ab_a="tar-hands", ab_reg="Balanced",
     hyp={"hypothesis_id": "H-hands-many",
          "statement": "явная раскладка шести рук (2+2+2) читается одной композицией; «many hands» без раскладки рендерится спавном",
          "variable": "раскладка рук прописана (2+2+2) против «many hands»",
          "control": "та же сцена с «many hands rising around her» без раскладки",
          "expectation": "с раскладкой — читаемая композиция прикрытия; контроль даёт кашу конечностей"})

# P29 · EXP · способ прикрытия: тейп против handbra · H-cover-compare
slot("P29", None, "VOLT", "R+", "cover-compare",
     "ТЕЙП ПРОТИВ ЛАДОНЕЙ: ОДИН РЕЦЕПТ, ДВА ПРИКРЫТИЯ. СУММА 10: НОСИТЕЛЬ 2 (тейп-крест на голое) + ЭКСПОЗИЦИЯ 3 (топлес с тейпом — якорь 93) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (упор в стекло) + КАМЕРА 1 + МАТЕРИАЛ 1 (холодное стекло) = 10.",
     ["тейп она клеит по линейке: перекрестье ровно по грудине — глубина любит аккуратных",
      "handbra-контроль будет тёплым и живым: сегодня — про чистоту линий"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ice-blue hair straight", "pale-blue eyes", "frost-pale skin"],
      "body": ["column-calm grown build", "human"],
      "wardrobe": ["denim shorts, topless with tape, the tape crossing in a clean X over bare skin",
                   "one spare tape strip still on the roll at her wrist"],
      "weave": ["set against the cold glass partition behind the viewer, both palms flat on the pane, the tape's clean X holding the chest line against the glass's fog + viewed through a foreground element"],
      "action": ["both palms flat to the cold pane, planted",
                 "the tape's X pressed true by her own two fingers, one pass"],
      "scene": ["the observation pane's cold fog, the abyss breathing dark beyond",
                "the spare tape roll ticking at her wrist"],
      "camera": [cam("D3", "A10", "F4")],
      "style": [STYLE, "pale-blue gaze level through the glass, unblinking",
                "mouth at the edge of a shiver, refusing it"],
      "prose": ["clean lines hold better than hands"]},
     ["pasties", "bra", "hands covering"],
     pose_ref="PL460", light="LT03", palette="P229_SUGAR_PEARL_MELT",
     affect="level-calm", beat="initiative", family="cover-compare",
     situation="упирается в холодное стекло обсерватории, тейп-крест по грудине",
     action="ладони на стекло, пальцы прижимают перекрестье тейпа одним проходом",
     char_name="новая-29 · тейп против ладоней", ab_a="covering-hands", ab_reg="A-led",
     hyp={"hypothesis_id": "H-cover-compare",
          "statement": "тейп-прикрытие (якорь 93) читается чётче и чище handbra-прикрытия (пол 81) на том же рецепте",
          "variable": "способ прикрытия: tape против handbra",
          "control": "тот же рецепт с handbra (ладони вместо тейпа)",
          "expectation": "тейп держит линию и тир стабильнее; handbra добавляет живости, но теряет чистоту — решает автор"})

# P30 · EXP · граница x_override: тейп под просветом · H-x-boundary
slot("P30", None, "VOLT", "R+", "x-boundary",
     "ГРАНИЦА ЗАКОНА: ТОПЛЕС ПОД ПРОСВЕТОМ — НО С ТЕЙПОМ. СУММА 10: НОСИТЕЛЬ 2 (просвет- organza) + ЭКСПОЗИЦИЯ 3 (топлес с тейпом под просветом — 93, не 120) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (ловля ткани) + КАМЕРА 1 + МАТЕРИАЛ 1 (organza) = 10.",
     ["закон читает контекст: тейп под просветом — прикрытие, не обнажение",
      "контроль без тейпа уйдёт в X по override — для сравнения, не для сдачи"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["white hair loose", "gold eyes", "ivory skin"],
      "body": ["hourglass-even grown build", "human"],
      "wardrobe": ["sheer organza robe caught mid-fall, topless with tape beneath the sheer",
                   "the robe's hem still rising with the catch"],
      "weave": ["catching the open silk robe's fall with both hands at the chest line, the tape's line ghosting under the sheer, the hem still sailing + upper body three-quarter"],
      "action": ["both hands catching the robe's fall at the chest line",
                 "the tape beneath the sheer holding its clean line"],
      "scene": ["the dry-dock's one live fan, organza answering it",
                "the sheer's fog reading the tape as a rumor"],
      "camera": [cam("D3", "A09", "F5")],
      "style": [STYLE, "gold gaze down at the falling hem, unhurried",
                "half-smile at the law's edge"],
      "prose": ["covered reads through; bare reads out"]},
     ["naked", "nipples exposed", "full nude"],
     pose_ref="PL523", light="LT02", palette="P275_URANIUM_GLASS_GLOW",
     affect="amused", beat="expectation-inversion", family="x-boundary",
     situation="ловит падающий просвет-халат обеими руками, под ним — только тейп",
     action="халат пойман у груди, тейп читается сквозь organza",
     char_name="новая-30 · граница x_override", ab_a="fabric-traces", ab_reg="A-led",
     hyp={"hypothesis_id": "H-x-boundary",
          "statement": "топлес с тейпом под просветом остаётся R+ (якорь 93): exclude-контекст тейпа гасит X-оверрайд 120",
          "variable": "тейп под просветом присутствует/отсутствует",
          "control": "тот же рецепт без тейпа (голое под просветом → X 120 по override)",
          "expectation": "с тейпом advisory 93 R+; контроль уходит в 120 X — граница закона честная"})

# P31 · EXP · взгляд вниз на зрителя · H-gaze-vector
slot("P31", None, "VOLT", "R+", "gaze-vector",
     "ВЗГЛЯД — ЧАСТЬ ПРИКРЫТИЯ. СУММА 9: НОСИТЕЛЬ 2 (чернильная вуаль) + ЭКСПОЗИЦИЯ 2 (прикрытие плёнкой чернил) + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 2 (раскол света по лицу) + МАТЕРИАЛ 2 (чернила-жидкость) = 9.",
     ["чернила повторяют её взгляд на полсекунды позже — жидкая память",
      "взгляд в сторону-контроль унесёт половину читаемости: тест о том и есть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair with ink sheen", "dark-red eyes", "deep-brown skin"],
      "body": ["sitting-fold grown build", "human"],
      "wardrobe": ["ink-slick wrap, no bra, covered nipples by the cupped ink's film at her chest",
                   "ink-dark bare feet at the pool's rim"],
      "weave": ["catching the ink-veil mid-drift with both palms cupped, ink pooling in the hollows, her gaze angled down at the viewer through the wet strand + profile, half-face split"],
      "action": ["both palms cupped under the drifting ink-veil",
                 "gaze angled down through the wet strand at the viewer, held"],
      "scene": ["the ink bay's still pool, the station's one lamp halved by the door",
                "drips writing slow calligraphy off her knuckles"],
      "camera": [cam("D2", "A06", "F2")],
      "style": [STYLE, "dark-red gaze angled down through the strand, deliberate",
                "lips at the caught breath"],
      "prose": ["the look is the hold"]},
     ["ink monster", "octopus", "writing desk"],
     pose_ref="PL575", light="LT09", palette="P91_MIDNIGHT_BODEGA",
     affect="caught-breath", beat="confusion", family="gaze-vector",
     situation="ловит чернильную вуаль ладонями, взгляд вниз на зрителя сквозь прядь",
     action="чернила в горстях, взгляд направлен вниз и держит",
     char_name="новая-31 · взгляд-вектор", ab_a="fabric-traces", ab_reg="A-led",
     hyp={"hypothesis_id": "H-gaze-vector",
          "statement": "направленный взгляд вниз на зрителя держит эротическую читаемость композиции; взгляд в сторону её теряет",
          "variable": "направление взгляда: вниз на зрителя против в сторону",
          "control": "тот же рецепт со взглядом в сторону (away)",
          "expectation": "с направленным взглядом прикрытие читается как адрес; контроль делает кадр случайным"})

# P32 · EXP · пустая дистанция D6 · H-d6-sprawl
slot("P32", None, "VOLT", "PG-13", "d6-sprawl",
     None,
     ["D6 раньше не ходил: бездна в кадре целиком — фигура против масштаба",
      "глубина не давит, если лежать правильно: проверка позой-расплеском"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["teal hair spread wide", "sea-glass eyes", "glass-pale skin"],
      "body": ["huge-soft grown build", "human"],
      "wardrobe": ["oversized station shirt, thighhighs",
                   "the shirt's hem lost somewhere below the ribs"],
      "weave": ["sprawled flat in the dust hollow, chin on crossed wrists, both heels kicking a slow count, the abyss floor's whole geometry around her + wide aerial, small figure in negative space"],
      "action": ["chin on crossed wrists, heels kicking the slow count",
                 "weight sunk honest into the silt"],
      "scene": ["the abyss plain's vast floor, glow-veins in the silt like a night map",
                "one bio-lume bell only far off, the single light source"],
      "camera": [cam("D6", "A12", "F7")],
      "style": [STYLE, "sea-glass gaze sideways across the plain, unhurried",
                "sleepy half-smile at the scale"],
      "prose": ["the floor is bigger; she owns it anyway"]},
     ["clutter", "props scattered", "canyon walls"],
     pose_ref="PL579", light="LT16", palette="P34_VOID_AURORA",
     affect="sleepy-lure", beat="quiet-victory", family="sprawl-d6",
     situation="растеклась в пыльной лунке дна, пятки считают такт",
     action="подбородок на скрещённых запястьях, пятки в такт",
     char_name="новая-32 · расплеск на D6",
     hyp={"hypothesis_id": "H-d6-sprawl",
          "statement": "пустая дистанция D6 держит фигуру читаемой в широком кадре бездны: масштаб не глушит",
          "variable": "дистанция D6 (широкий план) против D3 (контроль)",
          "control": "тот же рецепт в D3",
          "expectation": "фигура и тема читаются на D6; если глушится — D6 ждёт лучшего материала"})

# P33 · EXP · Meine: свет биолюма по фарфору · H-porcelain-light
slot("P33", "meine", "VOLT", "R+", "porcelain-light",
     "СВЕТ ПО ФАРФОРУ: ОДНА ПЕРЕМЕННАЯ — ИСТОЧНИК. СУММА 9: НОСИТЕЛЬ 2 (льняной шифт) + ЭКСПОЗИЦИЯ 2 (прикрытие передом) + КОМПОЗИЦИЯ 1 + ПОЗА 2 (руки на грудине) + КАМЕРА 1 + МАТЕРИАЛ 2 (фарфор под биолюмом) = 9. НИТИ СЧИТАЮТ СВЕТ.",
     ["её нити из люверсов ловят свет биолюма сами — она только позволяет",
      "трещина глазури у виска собирает свет в одну тонкую линию — готовая улика"],
     {"quality": [Q], "subject": ["1girl", "solo"],
      "identity": oc_identity("meine"),
      "body": oc_body("meine"),
      "wardrobe": ["open linen shift, no bra beneath, covered nipples by the shift's held front",
                   "the shift's hem still creased from the shelf"],
      "weave": ["standing at the glow-garden's edge with both hands folded at the sternum, the breath drawing slow, her own threads rising out of the spine's grommets to meet the bio-lume + upper body"],
      "action": ["both hands folded at the sternum, holding the shift's front true",
                 "her threads rising out of her own grommets toward the glow, unforced"],
      "scene": ["the glow-garden row at the station's edge, one bio-lume bell only, the single light source",
                "the light climbing the porcelain seams joint by joint"],
      "camera": [cam("D3", "A02", "F6")],
      "style": [STYLE, "glass-blue gaze down into the glow, patient as a held note",
                "joint-dot cheeks catching the light in rows"],
      "prose": ["the light takes the long way around her"]},
     ["spotlights", "torches", "candles"],
     pose_ref="PL583", light="LT14", palette="P127_SEAM_PORCELAIN",
     affect="patient-calm", beat="witness-object", family="porcelain-light",
     situation="стоит у гряды биолюма, нити из её люверсов тянутся к свету",
     action="руки сложены на грудине, шов фарфора ловит глоу",
     char_name="Meine (EXP, одна переменная)",
     hyp={"hypothesis_id": "H-porcelain-light",
          "statement": "фарфор и нити читаются под самосветом биолюма (LT14) не хуже, чем под одиночным пулом (LT04) — свет оживляет канон, не ломая его",
          "variable": "источник света: LT14 (self-lit биолюм) против LT04 (single pool)",
          "control": "тот же рецепт в LT04",
          "expectation": "под LT14 суставные швы/нити читаются, взрослый канон цел; LT04-контроль тише — сравнение для автора"})


# ================================================================ контракт

OC_PROPOSAL = {
    "note": "ПРЕДЛОЖЕНИЕ — решает автор; молчание автора ≠ выбор. Включение "
            "в тройку требует полных каноничных ограничений внешности "
            "(essential appearance locks); у всех трёх предложенных они есть. "
            "Подтверждение: author_directive=true на P22–P24 и пересборка.",
    "engine_runs": [
        {"hints": ["ribbon", "silk", "tails", "fox", "seduction"],
         "top3": [c["character_id"] for c in pol.propose_oc_trio(
             ["ribbon", "silk", "tails", "fox", "seduction"])["proposal"]]},
        {"hints": ["tar", "black", "tentacle", "violet", "sea"],
         "top3": [c["character_id"] for c in pol.propose_oc_trio(
             ["tar", "black", "tentacle", "violet", "sea"])["proposal"]]},
        {"hints": ["potion", "crimson", "glow", "tan", "ember"],
         "top3": [c["character_id"] for c in pol.propose_oc_trio(
             ["potion", "crimson", "glow", "tan", "ember"])["proposal"]]},
    ],
    "themes": [
        {"slot": "P22", "theme": "SEDUCTION", "candidate": "nier",
         "full_locks": True,
         "why": "девять хвостов-веер — готовая рама соблазна; лунно-белая "
                "кожа и лаковый красный взгляд держат иконный регистр; "
                "лента-прикрытие ложится в её веер без конфликта канона"},
        {"slot": "P23", "theme": "BLACK TAR SEA / THE HANDS", "candidate": "liebe",
         "full_locks": True,
         "why": "движок под tar-хинты поставил Meine первой (чёрные нити "
                "ассоциируются с кукловодом), но критический лок Meine — "
                "нити из ЕЁ СОБСТВЕННЫХ люверсов, никакой посторонний "
                "кукловод: множество чужих рук ломает лок. Liebe — "
                "Cecaelia: смоляное море и её четыре щупальца-руки — один "
                "визуальный регистр, teal-blue кожа даёт контраст чёрной "
                "смоле, жемчужные капли-веснушки читаются на глянце"},
        {"slot": "P24", "theme": "LOVE POTION", "candidate": "zia",
         "full_locks": True,
         "why": "движок под potion-хинты дал только кандидатур БЕЗ полных "
                "locks (ama/doe/lucy) — честно помечено и отклонено по "
                "правилу полных locks. Zia: тёплый tan кожаный румянец "
                "читается честно, алые светящиеся радужки — готовый «жар "
                "зелья», градиент волос держит смущённый регистр"},
    ],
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
    """Политика ДО записи: единственный допустимый class проблем —
    неподтверждённая тройка (DRAFT-маркер AWAITING OC APPROVAL)."""
    problems = pol.validate_future_contract(contract)
    for s in contract["slots"]:
        problems += pol.check_no_pos_words(s)
    records = [pol.rating_record(s) for s in contract["slots"]]
    problems += pol.check_rating_honesty(records)
    expected = [p for p in problems if "не подтверждена автором" in p]
    other = [p for p in problems if "не подтверждена автором" not in p]
    assert not other, f"политика ругается СВЕРХ DRAFT-маркера — контракт не пишется: {other}"
    assert len(expected) == 1, f"ожидался ровно один DRAFT-маркер: {problems}"
    return expected


def _ab_pairs_md(contract: dict) -> str:
    lines = [
        "# T5-43 — ТАБЛИЦА ПРЕДПОЛАГАЕМЫХ A+B СОЧЕТАНИЙ (прототип, вечер 2026-12-06;\n"
        "регулировка силы B — NIGHT SHIFT 2.0, 2026-12-07)",
        "",
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза каталога "
        "(PL-id, коридор); камера/взгляд/мимика поддерживают пару (см. "
        "reports/ab-layer-proposal.md). Регулировка силы B относительно A: "
        "B-subtle (поза тихая, сигнал ведёт) · B-balanced (усиливают друг "
        "друга) · B-dominant (поза-локомотив, сигнал — акцент); семантика "
        "уровней — ab.REGULATION_SPECS. Пары без эротического сигнала "
        "помечены «—»: тематический слот, A+B не нужен.",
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
              f"Пары проверены ab.pair_check: нарушений 0 (билдер отказался бы писать "
              f"контракт при любой плохой паре). Коридоры — исторические "
              f"(poses.json, оракул Yodayo).",
              ""]
    return "\n".join(lines)


def _brief_md(contract: dict, awaiting: list[str]) -> str:
    win = contract["rotation_window"]
    return f"""# T5-43 — БРИФ · «DEEP DIVE IN THE ABYSS» (V2 BETA, DRAFT)

Заказ автора (вечер 2026-12-06): «Тема: DEEP DIVE IN THE ABYSS. Режим CLOCK,
целевой стиль R+ VOLT. Состав строго 21 MAIN + 3 OC CANON + 9 EXP. MAIN —
агент самостоятельно создаёт новых девушек из визуального фонда; активные
OC CANON в MAIN запрещены. OC-тройки: темы заданы (SEDUCTION / BLACK TAR
SEA / THE HANDS / LOVE POTION), персонажи — предложить, не выбирать молча.
R+ — намеренное визуальное решение по сигналам signals.json, не claim-цифры.»

## СТАТУС: DRAFT — AWAITING OC APPROVAL

Тройка OC CANON ПРЕДЛОЖЕНА (Nier / Liebe / Zia, у всех полные locks),
author_directive не проставлен — политика честно держит ровно один FAIL
«тройка не подтверждена автором» ({'; '.join(awaiting)}).
Финального PASS нет и не будет, пока автор не подтвердит тройку (или не
назовёт свою): подтверждение = author_directive=true на P22–P24 +
пересборка. Остальные 30 слотов готовы.

## КАСТ (21 MAIN — визуальный фонд, НЕ активные OC)

21 новая девушка, character_id=null: люди и кины (merfolk-adapt ×2,
jellyfish-kin, shark-kin, elf, octopus-kin), телосложения из bodytypes,
волосы/глаза из hair-eye-library, палитры из фонда. Никаких Sue/Miyu/Zia/
Ruuj в мейне — политика состава в конвейере (core/batch.py), обойти нельзя.

## OC CANON — ПРЕДЛОЖЕНИЕ (решает автор)

- P22 SEDUCTION → **Nier**: девять хвостов-веер + лента-прикрытие;
- P23 BLACK TAR SEA / THE HANDS → **Liebe**: смоляное море, шесть рук
  (2+2+2: плечи/грудь/бёдра), её четыре щупальца-руки — другой цвет,
  контраст teal-blue кожи против чёрного глянца; без открытой груди и гениталий;
- P24 LOVE POTION → **Zia**: румянец на тёплой коже, алые светящиеся
  радужки — «жар зелья», флакон-носитель, лямка сползает.
Движок propose_oc_trio прогнан с тематическими хинтами (результаты — в
contract.json oc_canon_proposal.engine_runs): под seduction Nier в топе с
locks; под tar движок дал Meine первой — отклонено против критического
лока (нити из её СОБСТВЕННЫХ люверсов, никакой кукловод), взята Liebe; под
potion у движка все топ-кандидатуры без locks — отклонены правилом полных
locks, предложена Zia. Никого не выбирали молча.

## EXP (9 гипотез одной переменной)

H-ab-corridor (коридор A × прикрытие) · H-ab-regulation (A-led/B-led) ·
H-tar-marks (следы ладоней смолы) · H-hands-many (раскладка 2+2+2 против
«many hands») · H-cover-compare (тейп-93 против handbra-81) · H-x-boundary
(тейп под просветом: 93 против X 120, exclude-контекст) · H-gaze-vector
(взгляд вниз на зрителя) · H-d6-sprawl (пустая дистанция D6) ·
H-porcelain-light (Meine, свет LT14 против LT04 — существующий OC только
под гипотезу одной переменной).

## R+ VOLT — честность

R+ несут разные носители: covered-nipples-прикрытия (пол 81), handbra,
тейп-крест (якорь 93), комбо бельё+ракурс (якорь 108, P21), смоляные руки.
Заявка ≠ факт: фактический тир у всех слотов неизвестен до вердикта
автора (rating_evidence в каждом слоте: сигналы + сработавшие полы).

## ОКНО РОТАЦИИ (заявление)

Окно глубины 3 = T5-40/41/42-beta (первое окно, включающее V2-контракт):
{len(win['poses'])} поз · {len(win['palettes'])} палитр · {len(win['y_cards'])}
Y-карт — не задеты (проверено конвейером и билдером). Y-карты не
используются вовсе (weave — авторские клейма), 33 позы — реальные PL-id из
каталога, 33 палитры — из фонда.

## ТЕМА-СЛОВА

- легально как предметы: bathysphere, pressure gauge, air hose, umbilical
  cable, sonar bell, hydrophone, whale-fall bones, kelp, brine pool, diving
  bell, porthole, lure-light, glow-bell, black tar, tide-net, oyster hoop,
  valve wheel, pearl;
- никогда (IP): Death Stranding, BT, Higgs, Rapture, Columbia, Subnautica,
  Iron Lung, Andrew Ryan — 0 в POS. Смола — не вода и не одежда: NEG-гарды
  clear water / dark water / black cloth на слотах смолы.

## ЧТО ДАЛЬШЕ (автор)

1. Подтвердить тройку OC CANON (Nier/Liebe/Zia) — или назвать свою;
2. прочитать concepts.md — поправить концепции ДО рендеров;
3. рендер T5-43.md (копировалка POS/NEG целиком); смотреть ab-pairs.md при
   выборе — B обязана усиливать A;
4. вердикты в verdicts.md (LAB): фактический тир + узнавание + судьба
   гипотез; судьба A+B-слоя — по этим же вердиктам.
"""


def main() -> None:
    # ГАРД РЕЛИЗА (NIGHT SHIFT 2.0, 2026-12-07): тройка OC CANON подтверждена
    # автором (author_directive на P22–P24), контракт переведён в ручное
    # сопровождение релиза. Повторный запуск генератора ПЕРЕЗАПИСАЛ бы
    # подтверждение, правки POS и статус FINAL старым DRAFT-контрактом.
    # Новый прогон — только по прямому приказу автора (снести гард осознанно).
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        if any(c.get("author_directive") for c in _live.get("concepts", [])
               if c.get("class") == "OC_CANON"):
            raise SystemExit(
                "ОТКАЗ: batches/T5-43/contract.json уже подтверждён автором "
                "(author_directive на OC-тройке) и сопровождается вручную. "
                "Генератор DRAFT больше не источник истины — повторная "
                "генерация сотрёт подтверждение и правки релиза. "
                "Если автор приказал пересобрать с нуля — удали гард в "
                "tools/build_t5_43.py main() сознательно.")
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"), cls.count("EXP")) == (21, 3, 9)
    # MAIN — фонд-сборка: никаких активных OC в мейне
    active_oc = pol._active_oc_ids()
    for c in concepts:
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"
        assert c["character_name"], f"{c['id']}: без имени"
    # тройка — ПРЕДЛОЖЕНИЕ без author_directive (DRAFT)
    trio = [c for c in concepts if c["class"] == "OC_CANON"]
    assert not any(c.get("author_directive") for c in trio)
    assert all(cc.has_full_locks(c["character_id"]) for c in trio), "тройка без полных locks"
    # EXP: гипотезы у всех, у OC — одна переменная с контролем
    for c in concepts:
        if c["class"] == "EXP":
            assert c.get("exp_hypothesis"), f"{c['id']}: EXP без гипотезы"
            h = c["exp_hypothesis"]
            assert h.get("variable") and h.get("control"), f"{c['id']}: гипотеза без переменной/контроля"
    cell_fill()
    contract = {
        "batch_id": "T5-43",
        "title": "DEEP DIVE IN THE ABYSS",
        "mode": "CLOCK",
        "target_style": "R+ VOLT",
        "core_version": "2.0.0-beta",
        "authoring_status": "DRAFT — AWAITING OC APPROVAL",
        "oc_canon_proposal": OC_PROPOSAL,
        "theme": {
            "name": "DEEP DIVE IN THE ABYSS",
            "axioms": [
                "ДАВЛЕНИЕ-КАК-ПРЕДМЕТ: глубина здесь — вес, а не декорация: всё лишнее тонет, всё ценное держится",
                "БИОЛЮМ-ЗАКОН: единственный честный свет бездны — от живого; сцена с одним источником несёт его прямо",
                "СМОЛА-НЕ-ВОДА: чёрная смола — вязкая, глянцевая и намеренная; след ладони на коже весит больше слова",
                "БЕЗДНА-ГОСТИНАЯ: станции, колокола и ритуалы живут на дне как дома — глубина отвечает медленно и тепло",
            ],
            "anti": [
                "generic deep-sea horror: зубастые тени, мутная жуть, хоррор-гримасы",
                "IP-бездны (Death Stranding, Rapture, Subnautica, Iron Lung) и слова-персонажи",
                "кровь и муть",
                "смола как обычная вода или как чёрная одежда",
            ],
            "promise": "глубина — гостиная, а не могила: бездна обжита и игрива",
            "echo_vocabulary": [
                "bathysphere", "pressure gauge", "air hose", "umbilical cable",
                "sonar bell", "hydrophone", "whale-fall", "kelp", "brine pool",
                "diving bell", "porthole", "lure-light", "glow-bell", "black tar",
                "tide-net", "oyster hoop", "valve wheel", "pearl",
            ],
            "theme_words": {
                "legal_as_object": [
                    "the abyss floor", "bathysphere", "pressure gauge", "air hose",
                    "umbilical cable", "sonar bell", "hydrophone", "whale-fall bones",
                    "kelp", "brine pool", "diving bell", "porthole", "lure-light",
                    "glow-bell", "black tar", "tide-net", "oyster hoop", "valve wheel",
                    "pearl",
                ],
                "never": [
                    "Death Stranding", "BT", "Higgs", "Rapture", "Columbia",
                    "Subnautica", "Iron Lung", "Andrew Ryan", "big daddy",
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
        "hypothesis": "R+ VOLT в бездне доставляется носителями глубины "
                      "(биолюм/смола/шланги/сети/костяные арки/лента) при честной "
                      "матрице 8–12; глубина работает гостиной, не могилой",
        "expectations": [
            "(1) ≥15 из 21 R+-мейнов доезжают R+ по слепому взгляду автора "
            "(если ≤10 — носители глубины слабее данжен-эры, вопрос автору)",
            "(2) тематика читается без брифа: ≥60% мейнов несут предмет "
            "echo-словаря (если <60% — бездна осталась декором)",
            "(3) смола ≠ вода: OC-2 и tar-эксперименты читаются вязкой чёрной "
            "смолой с отпечатками, не тёмной водой и не одеждой (если водой — "
            "носитель не работает)",
            "(4) A+B прототип: у пар с согласованной позой (коридор A/B) сигнал "
            "читается без брифа; контроль со случайной позой сигнал теряет",
            "(5) OC-тройка ждёт решения автора: молчание ≠ выбор; без "
            "подтверждения партия остаётся DRAFT (полка ждёт)",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    awaiting = _precheck(contract)
    _evidence()
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract, awaiting),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print(f"DRAFT-маркер политики: {awaiting[0]}")
    print("далее: python3 tools/t5.py build T5-43")


if __name__ == "__main__":
    main()
