#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_50.py — директива автора 2026-12-14 «BUILD T5-50:
NIGHT CITY STORIES».

Сборка контракта новой партии:
  - состав ПРИКАЗ: 3 OC CANON + 21 MAIN + 9 EXP = 33;
  - эпоха: law_epoch=LAW-2.2 + neg_epoch=NEG-2 (текущие продакшн-профили;
    единственный пол — tape-93; hold-81/108 — advisory; bare-line не
    standalone; заявка ≠ advisory ≠ факт); NEG-2: компактное ядро ×15,
    локальные гарды только с причиной; НИКАКОГО разворота базы-43;
  - MAIN-тема NIGHT CITY STORIES: высокотехнологичная жизнь в мире
    низкого уровня комфорта; город существует до кадра и после; тема
    читается действием, профессией, средой и предметом, а не грудой
    неоновых клише; три обязательных MELANCHOLY-слота (пустой транзит,
    синтетический компаньон, город снаружи) — явно помечены;
  - OC-темы PART 6 (самостоятельные): OC-01 CYBERPSYCHOSIS / OC-02
    VENATOR / OC-03 ANGELS OF BATTLE — тройка по механизму propose_oc_trio
    (Meine / Qwen / Mab), статус PENDING AUTHOR (автор не назвал
    персонажей; молчаливое CONFIRMED запрещено директивой);
  - EXP PART 7: 3×3 матрица style_mix_profile (NIGHT_CITY_DOMINANT 80/20,
    HYBRID_BALANCED 50/50, BLADE_RUNNER_DOMINANT 20/80) × три сценарные
    группы (A wardrobe/material, B hologram/projection, C mechanical/
    weapon/exosuit); управляемые триплеты, гипотезы с полным протоколом;
  - рейтинги PART 8: R+ — только слоты с полом tape-93; R — честный
    R-дизайн; SFW/PG-13 — тихие MELANCHOLY/NICHE-сцены без накрутки;
    X не целевой.

Гарды: T5_REBUILD_CONFIRMED, окно ротации глубины 3 (T5-47/48/49),
33 разных позы/палитры, полный протокол EXP-гипотез, LAW1/LAW3/
геометрия §3.1, политика (_precheck_pending_oc) до записи, NEG-2
strict-семантика.
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/ — общий слой

from authoring_common import (       # noqa: E402
    Q, STYLE,
    cam, cell_fill, oc_body, oc_identity, sid_class,
    _precheck,
)
from core import characters as cc        # noqa: E402
from core import policy as pol          # noqa: E402
from core import quality                # noqa: E402
from core import visual as vv           # noqa: E402

BDIR = ROOT / "batches" / "T5-50"
WIN_BATCHES = ["T5-47", "T5-48", "T5-49"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

# ЭПОХА: T5-50 — текущая продакшн-эпоха LAW-2.2 + NEG-2. Полы: ТОЛЬКО
# tape-93 (рендер-подтверждён 8/8). hold-81/108-семьи — advisory без пола.
# NEG-2: компактное ядро ×15, локальные гарды с причиной, никакой базы-43.

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE 2026-12-14 «BUILD T5-50 — NIGHT CITY STORIES» "
    "PART 0–16: партия 33 слотов (21 MAIN + 3 OC CANON + 9 EXP); эпоха "
    "LAW-2.2 + NEG-2 обязательна, LEGACY-маршрут запрещён; полы — только "
    "tape-93, hold-81 и 108-семьи — advisory, X не целевой. MAIN-тема: "
    "HIGH-TECH LIFE IN A LOW-LIFE WORLD; три обязательных MELANCHOLY-"
    "слота (пустой транзит / синтетический компаньон / город снаружи) "
    "визуально различны; 14 VOLT + 7 NICHE. OC-темы PART 6 "
    "самостоятельны (CYBERPSYCHOSIS / VENATOR / ANGELS OF BATTLE); "
    "тройка — через propose_oc_trio, статус PENDING AUTHOR (автор не "
    "назвал персонажей; молчаливое CONFIRMED запрещено). EXP PART 7 — "
    "3×3 матрица style_mix_profile × сценарные группы A/B/C; управляемые "
    "триплеты, честные гипотезы. Рейтинги PART 8 честные: R+ только "
    "tape-93; R — R-дизайн; SFW/PG-13 — тихие сцены без накрутки; "
    "заявка ≠ advisory ≠ факт."
)

concepts: list[dict] = []
slots: list[dict] = []


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="chain", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], f"палитра {palette} в окне ротации"
    assert vv.palette(palette), f"палитры {palette} нет в фонде (335)"
    if pose_ref:
        assert vv.pose(pose_ref), f"позы {pose_ref} нет в каталоге (586)"
        assert pose_ref not in WINDOW["poses"], f"поза {pose_ref} в окне ротации"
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
    sl = {
        "id": sid, "genre": genre,
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {"thematic_guards": neg_thematic,
                            "extra": []},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


# ================================================================ THEME

THEME = {
    "name": "NIGHT CITY STORIES",
    "restoration": (
        "Тема — приказ автора (2026-12-14): NIGHT CITY STORIES. Night City — "
        "не набор неоновых вывесок, кибернетических девушек, футуристического "
        "оружия и дождливых улиц; это обжитая среда, где технология повсюду, "
        "а комфорт, стабильность, приватность, безопасность и человеческая "
        "связь редки. Центральная идея: HIGH-TECH LIFE IN A LOW-LIFE WORLD. "
        "Каждый MAIN-слот — конкретная история из Night City, а не "
        "генерический портрет с футуристическим декором. Три MAIN-слота "
        "обязательно посвящены меланхолии, одиночеству и пустому "
        "архитектурному пространству: контраст маленького человеческого "
        "присутствия и огромной технологической среды. Девять EXP-слотов "
        "сохраняют амбицию T5-49 и проверяют, как эстетика Cyberpunk 2077 / "
        "Edgerunners взаимодействует с эстетикой Blade Runner 2049, включая "
        "сочетания, которые могут не сработать."
    ),
    "axioms": [
        "HIGH-TECH / LOW-LIFE: технология — обычная инфраструктура, а не витрина; дорогое оборудование в разрушающейся среде, корпоративная роскошь над уличной бедностью, механическая аугментация как необходимость, старое оборудование рядом с футуристическим, человеческие рутины внутри почти нечеловеческого города",
        "ИСТОРИЯ, А НЕ ПОРТРЕТ: кадр = конкретный персонаж + профессия/роль + одно центральное действие + средовой якорь + визуальный крючок + камера + палитра + читаемое эмоциональное состояние; сцена понятна без названия партии",
        "MELANCHOLY-ТРИПТИХ: три обязательных MAIN-слота — пустой транзит, синтетический компаньон, город снаружи; разные локации, разные дистанции камеры, разные палитры, намеренное негативное пространство, сильный фокус; не все три — дождливая ночь",
        "НЕОН — ИНСТРУМЕНТ, А НЕ ЗАПРЕТ: неон разрешён, но не является единственным светом; партия варьирует дневной свет, холодный флуоресцент, тёплый натриевый, красный аварийный, промышленный, голографический, грязно-янтарный, бледный корпоративный, почти монохром",
        "ЧЕСТНЫЙ ТИР (LAW-2.2, PART 8): R+ несут ТОЛЬКО пол tape-93; hold-81 и 108-семьи — advisory без пола; bare-line не standalone; обычная облегающая ткань ≠ латекс; заявка ≠ advisory ≠ факт — фактический тир ставит только вердикт автора после рендера",
    ],
    "anti": [
        "21 вариация «девушка в неоне» и одинаковый фронтальный портрет с рандомными рекламами; 33 разных PL-id, 33 разные палитры, разные дистанции/ракурсы/фрейминги",
        "сведение киберпанка к розово-синему неону: партия варьирует свет и время суток (рассвет, полдень, канцелярский день, смена, ночь, предрассветный Badlands)",
        "запрет тематических идентификаторов: неон, хром, импланты, оружие, голограммы, реклама, футуристическая одежда, стрит-фуд, меха и корпоративная архитектура — легальны как предметы; NEG-гарды только по техническим/композиционным/канонным/безопасностным причинам (урок T5-49: не запрещать то, что сообщает тему)",
        "все сцены ночные и мокрые; палитры партии разно-временные и разно-световые",
        "перегруженная композиция: один главный фокус, одна поддерживающая идея, затем среда; сложность welcome, если читаема",
    ],
    "promise": (
        "NIGHT CITY STORIES — город, который продаёт лучшее будущее, "
        "делая обычную жизнь всё дороже; её жители работают, ждут, "
        "теряют и находят друг друга внутри него"
    ),
    "echo_vocabulary": [
        "megabuilding", "NCART platform", "ripperdoc clinic", "chrome chair",
        "noodle cart", "delivery pod", "corpo plaza", "server crypt",
        "bathhouse", "cage", "speaker stack", "sample rail", "mail cart",
        "relay dish", "wind turbine", "laundromat", "exoskeleton frame",
        "hologram projector", "data trail", "chit",
    ],
    "theme_words": {
        "legal_as_object": [
            "hologram", "neon sign", "cybernetic arm", "vending machine",
            "noodle cart", "data trail", "exoskeleton", "rifle",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual", "franchise character copy",
        ],
    },
}

# ------------------------------------------------------------ OC TRIO

# Тройка по механизму propose_oc_trio (умная ротация §3): cooldown —
# тройка T5-49 (Nier / Nun Harrow / Ruuj); предпочтение давно не
# появлявшимся; пригодность под тему — главный ранг; полные locks
# обязательны. Выбраны Meine (T5-43, 6 партий без неё), Qwen (T5-48),
# Mab (T5-48). Статус PENDING AUTHOR: автор не назвал персонажей,
# молчаливое CONFIRMED запрещено директивой PART 6.
OC_TRIO = {
    "status": (
        "ПРЕДЛОЖЕНИЕ — УТВЕРЖДЕНИЕ АВТОРА ТРЕБУЕТСЯ (PENDING AUTHOR): "
        "тройка собрана механизмом propose_oc_trio (cooldown T5-49 — "
        "Nier / Nun Harrow / Ruuj не выбираются; предпочтение давно не "
        "появлявшимся; полные locks обязательны; пригодность под тему — "
        "главный ранг). Выбраны Meine (T5-43) → CYBERPSYCHOSIS, Qwen "
        "(T5-48) → VENATOR, Mab (T5-48) → ANGELS OF BATTLE. Автор не "
        "назвал трёх персонажей; назначение не помечено CONFIRMED до "
        "решения автора (директива PART 6: молчаливое CONFIRMED "
        "запрещено)"
    ),
    "trio": [
        {"slot": "P01", "character_id": "meine", "name": "Meine",
         "full_locks": True,
         "why": (
             "P01 Meine → CYBERPSYCHOSIS. Ротация: последний раз T5-43 — "
             "6 партий без неё, полные locks. Канон: воронёно-фиолетовые "
             "волосы в высоком французском пучке, стеклянно-голубые глаза, "
             "глянцевая фарфоровая кожа с шарнирами; шовные линии на "
             "локтях и коленях, металлические люверсы вдоль позвоночника, "
             "тонкие нити, поднимающиеся из её собственных люверсов, "
             "муаровая трещина у виска — локи дословно. Смысловая пара: "
             "её собственные нити-струны становятся интерфейсом города — "
             "киберпсихоз читается как тело, которомуaccoльку чужие нити "
             "двигаются раньше её воли; отражение в зеркальной решётке "
             "запаздывает на полсекунды. Оптика — вторжение, а не декор; "
             "экипировка ношена и чинена. R — открытый хромированный халат "
             "над чёрным бра: тело показано, не эротизировано"),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "qwen", "name": "Qwen",
         "full_locks": True,
         "why": (
             "P02 Qwen → VENATOR. Ротация: последний раз T5-48 — 2 партии "
             "без неё, полные locks. Канон: медово-жёлтые волосы в loose "
             "high pigtails, янтарные лисьи глаза, тёплая слоновая кожа, "
             "R03 Kitsune: настороженные лисьи уши с розовой внутренней "
             "шерстью, единственный дымно-серый хвост-противовес, ряды "
             "золотой нити вокруг правого запястья — локи дословно. "
             "Смысловая пара: охотник, который читает город через "
             "золотую нить-след; нить — инструмент розыска, не "
             "украшение; она идёт по следу через людской рынок, а не "
             "сидит в засаде с винтовкой. VENATOR — профессиональный "
             "охотник, чья среда и технология неразделимы с концепцией. "
             "R — тактический жилет над спортивным бра: практичная "
             "экипировка, не бельевой сет"),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "mab", "name": "Mab",
         "full_locks": True,
         "why": (
             "P03 Mab → ANGELS OF BATTLE. Ротация: последний раз T5-48 — "
             "2 партии без неё, полные locks. Канон: глянцевые "
             "тёмно-кариевые кукольные локоны до подбородка, бледные "
             "стеклянно-серые глаза с полуопущенными веками, тёплая "
             "бисквитная фарфоровая кожа, маленький кукольный каркас с "
             "шарнирными суставами, шарики в локтях и коленях, бисквитные "
             "швы, скромная мягкая грудь, фиксированный нарисованный "
             "румянец — локи дословно. Смысловая пара: mecha-musume, чей "
             "экзоскелет шарнирится ровно там, где у неё шарниры; "
             "огнестрел встроен в раму, а не висит декором; тело "
             "остаётся женским и кукольным. R+ — tape-93 под открытой "
             "нагрудной пластиной: sexy design, честный пол"),
         "explicit_author_repeat": False},
    ],
    "source": (
        "PART 6 директивы 2026-12-14 + propose_oc_trio §3: locks — "
        "дословно из data/appearance-locks.json; темы сопоставлены по "
        "потенциалу канона (нити-люверсы Meine / золотая нить Qwen / "
        "шарнирный каркас Mab); персонажеский NEG входит в thematic_guards "
        "слотов ПОЛНОСТЬЮ"
    ),
}

# Контракт индивидуальных тем тройки OC. Статус PENDING AUTHOR — автор
# не назвал персонажей; директива PART 6 запрещает молчаливое CONFIRMED.
# Гейт pol.check_oc_topics ожидает строго CONFIRMED: это единственный
# ожидаемый FAIL партии, документированный в отчёте; после решения автора
# статус меняется на CONFIRMED без пересборки остальных 30 слотов.
OC_TOPICS = {
    "status": "PENDING AUTHOR",
    "assignments": [
        {"slot_id": "P01", "character_id": "meine",
         "user_topic": "CYBERPSYCHOSIS",
         "scene_reasoning": (
             "Киберпсихоз — не «больше хрома и красные глаза», а "
             "распад отношения человека с реальностью и собственным телом. "
             "В ночной хромированной клинике Meine стоит перед зеркальной "
             "решёткой; нити из её спинных люверсов подстыкованы к холодному "
             "терминалу. Её отражение запаздывает на полсекунды: нити "
             "двигаются раньше её воли, муаровая трещина у виска ползёт, "
             "стеклянно-голубые глаза теряют фокус. Вложенная рама (зеркало "
             "в зеркале) и одна навязчивая оптика дают контролируемое "
             "искажение, а не двадцать случайных глитчей. Лицо остаётся "
             "человеческим; ужас — в эрозии человечности, не в превращении "
             "в машину"
         ),
         "realization": [
             "the threads from her spine grommets moving a half-second before her hands",
             "the reflection in the mirror-array lagging behind her",
             "the hairline glaze-crack at her temple spreading under the cold light",
         ]},
        {"slot_id": "P02", "character_id": "qwen",
         "user_topic": "VENATOR",
         "scene_reasoning": (
             "VENATOR — охотник/следопыт, а не генерический ассасин с "
             "винтовкой. На людском рынке у Jig-Jig Street Qwen читает "
             "след: золотая нить с её правого запястья туго натянута к "
             "дверному косяку, которого касалась цель; лисьи уши "
             "разворачиваются к шуму, хвост-противовес держит низкий "
             "охотничий присест. Один сильный визуальный якорь — нить — "
             "делает охоту читаемой мгновенно; окружение и технология "
             "неразделимы с концепцией. Она профессионал, который ведёт "
             "розыск, не поза с оружием"
         ),
         "realization": [
             "the golden thread taut from her wrist to the doorframe",
             "one fingertip reading the ground in a low hunting crouch",
             "her fox ears turned toward the alley, tail counterweighting the crouch",
         ]},
        {"slot_id": "P03", "character_id": "mab",
         "user_topic": "ANGELS OF BATTLE",
         "scene_reasoning": (
             "ANGELS OF BATTLE — mecha-musume + огнестрел + стильный "
             "взрослый дизайн. В меха-ангаре Mab стоит en-garde: "
             "экзоскелетная рама шарнирится ровно в её кукольных "
             "шарнирах, компактная винтовка заперта в правой руке рамы, "
             "нагрудная пластина открыта, под ней tape-93. Оружие, поза, "
             "броня и силуэт работают вместе; она остаётся женщиной с "
             "меха-дизайном, не закрытым роботом. Кукольный каркас — "
             "оригинальная основа, не копия существующего аниме-меха"
         ),
         "realization": [
             "the exoskeleton frame articulated at her ball joints",
             "the compact rifle locked into the frame's right arm",
             "matte black tape over her nipples under the open chest plate",
         ]},
    ],
}

# ================================================================ OC CANON SLOTS
# Три самостоятельные темы PART 6; locks — дословно; персонажеский NEG
# входит в thematic_guards полностью.

# P01 · OC-1 · Meine · CYBERPSYCHOSIS · R (честный R-дизайн, не R+)
slot("P01", "meine", "OC", "R", "strings-before-hands",
     "CYBERPSYCHOSIS — КИБЕРПСИХОЗ: ночной хром-часовня-клиника; нити из "
     "спинных люверсов Meine подстыкованы к терминалу, отражение в "
     "зеркальной решётке запаздывает на полсекунды, трещина у виска "
     "ползёт. Киберпсихоз — распад отношения с реальностью и телом, а не "
     "«красные глаза и хром». Вложенная рама, одна навязчивая оптика, "
     "носшаяся экипировка; лицо остаётся человеческим. Р-дизайн: "
     "открытый хромированный халат над чёрным бра, открытые плечи, "
     "декольте — тело показано, не эротизировано.",
     ["нить помнит её имя; зеркало отвечает на полсекунды позже",
      "хром новый; тело, которое за него платит, — нет"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("meine"),
      "body": oc_body("meine") + ["R44 Marionette-kin, doll ball joints at shoulders and wrists"],
      "wardrobe": ["a black bra under an open chrome clinic coat, bare shoulders, the coat's neckline open to a deep cleavage",
                   "the coat's sleeves rolled to the elbow",
                   "a jack cable plugged into the spine grommets, its other end in the terminal"],
      "weave": ["leaning brow to the mirror-array, one hand flat on the glass, gaze locked on the reflection's eyes + upper body shot, waist up, face fully visible"],
      "action": ["one hand flat on the mirror glass, the other at the jack cable at her nape",
                 "the reflection's threads moving a half-second before her own"],
      "scene": ["a chrome chapel clinic at 3 a.m.: mirror-array, cold terminal, steel chair",
                "the city's ad-light bleeding through the blinds"],
      "camera": [cam("D3", "A11", "F2")],
      "style": [STYLE, "glass-blue eyes losing focus, one pupil wider than the other",
                "the stillness of a puppet whose strings are being tested"],
      "prose": ["the thread knows her name; the mirror answers a half-second late"]},
     cc.appearance_locks("meine")["neg_guards"] + [
         "gore", "blood", "child", "second person in frame",
         "fractured face", "extra limbs", "glitch overlay"],
     claimed=["mirror-array", "jack cable", "spine grommets"],
     pose_ref="PL147", light="LT09", palette="P21_VOID_BLACK",
     affect="cold-read", beat="witness-object", family="strings-cyber",
     situation="киберпсихоз: нити из спинных люверсов Meine подстыкованы к терминалу, отражение запаздывает, лицо остаётся человеческим",
     action="ладонь на зеркале, взгляд на отражение, нити двигаются раньше её рук",
     char_name="Meine (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P02 · OC-2 · Qwen · VENATOR · R
slot("P02", "qwen", "OC", "R", "thread-venator",
     "VENATOR — ОХОТНИК: золотая нить с запястья Qwen туго натянута к "
     "дверному косяку на людском рынке; низкий охотничий присест, "
     "палец читает след, лисьи уши развернуты к alley. Охота читается "
     "одним якорем — нитью, а не винтовкой; среда и технология "
     "неразделимы с концепцией. Р-дизайн: тактический жилет над "
     "спортивным бра, открытые плечи, midriff — практичная экипировка.",
     ["нить помнит каждую руку, касавшуюся двери; она только идёт следом",
      "рынок шумит; след тише — его и слушают"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("qwen"),
      "body": oc_body("qwen"),
      "wardrobe": ["a black sports bra under an open tactical vest, bare shoulders",
                   "shorts with a low holster strap, midriff bare above the waistband",
                   "the golden thread from her wrist to the doorframe, taut"],
      "weave": ["crouched low at the market's edge, one fingertip reading the ground, the golden thread taut from her wrist + upper body shot, waist up, face fully visible"],
      "action": ["one fingertip reading the ground, the golden thread taut to the doorframe",
                 "her fox ears turned toward the alley, tail counterweighting the crouch"],
      "scene": ["a crowded Night City market at dusk: noodle steam, fabric stalls, a doorframe touched by the thread",
                "the crowd's noise held out of frame"],
      "camera": [cam("D4", "A04", "F5")],
      "style": [STYLE, "amber fox eyes on the thread, not the crowd",
                "the patience of a hunter who reads the city's ledger"],
      "prose": ["the thread remembers every hand that touched the door; she only follows"]},
     cc.appearance_locks("qwen")["neg_guards"] + [
         "second person in frame", "gore", "child", "sniper rifle"],
     claimed=["golden thread", "doorframe", "market stalls"],
     pose_ref="PL532", light="LT05", palette="P102_CONFIDANT_BRASS",
     affect="focus-read", beat="initiative", family="thread-venator",
     situation="venator: золотая нить ведёт Qwen через рынок к дверному косяку, низкий присест, уши на alley",
     action="палец читает след, нить натянута к косяку, уши развёрнуты",
     char_name="Qwen (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# P03 · OC-3 · Mab · ANGELS OF BATTLE · R+ (tape-93)
slot("P03", "mab", "OC", "R+", "doll-frame-live-fire",
     "ANGELS OF BATTLE — MECHA-MUSUME + ОГНЕСТРЕЛ: в меха-ангаре Mab "
     "стоит en-garde; экзоскелетная рама шарнирится ровно в её кукольных "
     "шарнирах, компактная винтовка заперта в правой руке рамы, "
     "нагрудная пластина открыта, под ней tape-93. Оружие, поза, броня и "
     "силуэт работают вместе; она остаётся женщиной с меха-дизайном, не "
     "закрытым роботом. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп на голой груди "
     "под пластиной — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (рама "
     "держит силуэт) + ПОЗА 2 (en-garde, колени согнуты) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (бисквит против стали) = 10.",
     ["рама движется там, где движутся её шарниры; винтовка — единственное, что она не выбирала",
      "кукла выбрала себе броню; город не успел возразить"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("mab"),
      "body": oc_body("mab"),
      "wardrobe": ["matte black tape on her bare chest under the open chest plate, a single strip over her nipples",
                   "a mecha-musume exoskeleton frame articulated at her ball joints, chest plate open",
                   "a compact rifle locked into the frame's right arm"],
      "weave": ["standing en-garde in the hangar bay, knees bent, rear arm arched, the rifle level + full body shot, head to toe, face fully visible"],
      "action": ["the rifle held level in the frame's right arm, her hand on the grip",
                 "the exoskeleton's joints mirroring her ball joints as she steps"],
      "scene": ["a mecha hangar at night: gantry, tool carts, the city's haze",
                "the frame's maintenance lights catching the doll seams"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "glass-grey eyes half-lidded, a painted stillness",
                "the calm of a doll who chose her own armor"],
      "prose": ["the frame moves where her joints move; the rifle is the only thing she did not choose"]},
     cc.appearance_locks("mab")["neg_guards"][:11] + [
         "gore", "child", "second person in frame", "closed helmet",
         "generic robot face"],
     claimed=["exoskeleton frame", "rifle", "doll ball joints"],
     pose_ref="PL150", light="LT01", palette="P171_CANDY_PISTOL",
     affect="cold-read", beat="initiative", family="mecha-doll",
     situation="mecha-musume: кукольная шарнирная Mab в экзоскелетной раме, винтовка в руке рамы, нагрудная пластина открыта",
     action="en-garde, винтовка на уровне, рама повторяет шарниры",
     char_name="Mab (OC CANON)",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ MAIN
# P04-P06 — обязательный MELANCHOLY-ТРИПТИХ (NICHE): пустой транзит,
# синтетический компаньон, город снаружи. Три разные локации, три
# разные дистанции камеры, три разные палитры, не все три — дождь/ночь.

# P04 · MAIN · MELANCHOLY A — EMPTY TRANSIT · SFW
slot("P04", None, "NICHE", "SFW", "last-train-empty-platform",
     "MELANCHOLY A — ПУСТОЙ ТРАНЗИТ: женщина одна на платформе NCART "
     "после последнего поезда; огромное пространство станции, маленькая "
     "фигура, сильное негативное пространство, холодный флуоресцент. "
     "Эмоция — усталость и одиночество без преувеличенной мимики. "
     "Честный SFW: полностью одета, без эротических сигналов.",
     ["последний поезд ушёл; станция осталась ждать следующего — или её",
      "билет уже не нужен; она держит его, чтобы было что держать"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["ash-brown hair in a low tie, loose strands",
                   "grey eyes, tired",
                   "rain-pale skin"],
      "body": ["slender commuter build, shoulders squared against the cold", "human"],
      "wardrobe": ["a long grey transit coat, collar up",
                   "a scarf wound twice, a paper ticket in one gloved hand",
                   "a worn shoulder bag, strap across the chest"],
      "weave": ["standing alone at the platform's center, weight even on both feet, arms relaxed at her sides + full body shot, head to toe, face fully visible"],
      "action": ["the paper ticket held in one gloved hand, the other hand in her coat pocket",
                 "her gaze down the empty track, the last train's tail light gone"],
      "scene": ["an empty NCART platform after the final train: a vast concrete vault, one bench, the tracks stretching into dark",
                "the station's cold light pooling far from her"],
      "camera": [cam("D7", "A01", "F1")],
      "style": [STYLE, "grey eyes on the empty track",
                "the quiet of a shift that ended without anyone waiting"],
      "prose": ["the station is large enough to lose a city in; she is the only thing it kept"]},
     ["second person in frame", "gore", "child", "crowd", "train in frame"],
     claimed=["NCART platform", "paper ticket", "station bench"],
     pose_ref="PL01", light="LT15", palette="P10_ARCTIC_WHITE",
     affect="quiet-tired", beat="waiting", family="empty-transit",
     situation="melancholy A: женщина одна на пустой платформе NCART после последнего поезда, огромное пространство, маленькая фигура",
     action="стоит одна, билет в руке, взгляд на пустой путь",
     char_name="новая-01 · пассажир последнего поезда",
     directive=AUTHOR_DIRECTIVE)

# P05 · MAIN · MELANCHOLY B — SYNTHETIC COMPANIONSHIP · PG-13
slot("P05", None, "NICHE", "PG-13", "roommate-made-of-light",
     "MELANCHOLY B — СИНТЕТИЧЕСКИЙ КОМПАНЬОН: одинокая женщина в "
     "крошечной квартире; рядом — оригинальный голографический компаньон "
     "(объёмная проекция, тонкая прозрачность, телесный силуэт, "
     "контролируемые артефакты). Идея — искусственная близость в мире, "
     "где настоящая связь редка; пространство значит не меньше персонажей. "
     "Урок Joi: проекция читается как объёмное присутствие, а не как "
     "дым/частицы/цифровой шум. PG-13: тонкая камисоль, открытые плечи, "
     "midriff — без накрутки.",
     ["голограмма ждёт её; она не знает её имени",
      "комната отвечает только светом — и этого достаточно, чтобы не уйти"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["dark hair loose, pushed behind one ear",
                   "brown eyes, sleep-soft",
                   "apartment-pale skin"],
      "body": ["small tired build, shoulders rounded", "human"],
      "wardrobe": ["a thin camisole with bare shoulders and a lace edge, midriff bare above the shorts",
                   "high-waisted shorts, a blanket over her knees",
                   "a chipped cup on the floor beside her"],
      "weave": ["seated sideways in the window seat, knees drawn up, one arm looped around them, head resting on her knee + upper body shot, waist up, face fully visible"],
      "action": ["one hand reaching toward the hologram's hand, stopping short",
                 "the hologram's fingers passing through hers, a soft projection seam"],
      "scene": ["a tiny apartment: a window with the city's towers, a single chair, a projector on the floor",
                "the hologram's cool light against the room's one warm lamp"],
      "camera": [cam("D4", "A06", "F3")],
      "style": [STYLE, "brown eyes on the hologram, not the city",
                "the loneliness of a room that answers only in light"],
      "prose": ["the hologram is the only one who waits for her; it does not know her name"]},
     ["second person in frame", "gore", "child", "particle smoke hologram",
      "glitch overlay", "hologram billboard"],
     claimed=["hologram projector", "window seat", "chipped cup"],
     pose_ref="PL30", light="LT04", palette="P09_CANDLE_AMBER",
     affect="quiet-tired", beat="witness-object", family="synthetic-companion",
     situation="melancholy B: одинокая женщина в маленькой квартире тянется к руке объёмного голографического компаньона",
     action="рука тянется к руке голограммы и не касается, пальцы проходят насквозь",
     char_name="новая-02 · соседка из света",
     directive=AUTHOR_DIRECTIVE)

# P06 · MAIN · MELANCHOLY C — THE CITY FROM OUTSIDE · SFW
slot("P06", None, "NICHE", "SFW", "relay-at-the-edge",
     "MELANCHOLY C — ГОРОД СНАРУЖИ: женщина на удалённом ретрансляторе в "
     "Badlands на рассвете; город светится далеко внизу, вокруг — "
     "ветряки, пустота, дорога. Эмоция — дистанция, усталость, тоска без "
     "преувеличенной мимики. Честный SFW: тяжёлый полушубок, полная "
     "экипировка, никаких эротических сигналов.",
     ["город продаёт будущее всю ночь; она держит ретранслятор, который переносит счёт",
      "дорога обратно в Night City длиннее, чем смена"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-tangled black hair, short",
                   "dark eyes, squinting against dawn",
                   "weathered brown skin"],
      "body": ["lean field-build, hands in a parka's pockets", "human"],
      "wardrobe": ["a heavy insulated parka, hood down",
                   "work trousers, boots, a relay key on a chain",
                   "a thermos clipped to the parka's belt"],
      "weave": ["standing at the relay platform's rail, both elbows on it, hips canted, the city's glow far below + full body shot, head to toe, face fully visible"],
      "action": ["both elbows on the rail, the thermos uncapped in one hand",
                 "her gaze on the distant city glow, the wind pulling her collar"],
      "scene": ["a Badlands communications relay at first light: a wind turbine, a dish, the city's lights far below the ridge",
                "the empty road back to Night City"],
      "camera": [cam("D6", "A04", "F5")],
      "style": [STYLE, "dark eyes on the city's far glow",
                "the tired peace of a place the city cannot reach"],
      "prose": ["the city sells its future all night; she keeps the relay that carries the bill"]},
     ["second person in frame", "gore", "child", "city street level",
      "crowd"],
     claimed=["relay dish", "wind turbine", "thermos"],
     pose_ref="PL131", light="LT13", palette="P42_PRE_DAWN_STILL",
     affect="quiet-tired", beat="witness-object", family="city-outside",
     situation="melancholy C: женщина на ретрансляторе в Badlands на рассвете, город далеко внизу, пустота и ветряки",
     action="локти на поручне, термос в руке, взгляд на далёкое свечение города",
     char_name="новая-03 · смотритель ретранслятора",
     directive=AUTHOR_DIRECTIVE)

# P07 · MAIN · VOLT · R+ · CHROME CALIBRATION
slot("P07", None, "VOLT", "R+", "chrome-calibration",
     "CHROME CALIBRATION — ХРОМ-КАЛИБРОВКА: модель телемодификаций в "
     "кресле рипердока после смены; новая хромированная рука наполовину "
     "подсоединена, инструменты на лотке,(patient gown) распахнут, под "
     "ним tape-93. Дорогой хром против дешёвой больничной накидки — "
     "контраст высоких технологий и низкого комфорта. СУММА 10: НОСИТЕЛЬ "
     "3 (чёрный тейп-крест на голой груди под накидкой — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (кресло-горизонталь) + ПОЗА 2 (сидит, "
     "руки на коленях, хром поднята) + КАМЕРА 1 + МАТЕРИАЛ 1 (сталь "
     "против ткани) = 10.",
     ["хром новый; тело, которое за него платит, — нет",
      "калибровка занимает больше времени, чем сама рука"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["chrome-pale hair shaved at one temple",
                   "one grey eye, one replacement optic ringed in steel",
                   "clinic-pale skin"],
      "body": ["athletic frame, the new chrome arm a shade too bright", "human"],
      "wardrobe": ["black nipple tape crossed in an X, tape on her bare chest under the open patient gown",
                   "the patient gown open at the front, sleeves rolled",
                   "a tool tray with calibration probes at her elbow"],
      "weave": ["seated on the edge of the chrome chair, hands resting on knees, spine straight, the new arm half-raised + upper body shot, waist up, face fully visible"],
      "action": ["the new chrome fingers flexing one by one, a calibration probe touching the wrist",
                 "her eyes on the readout, not the arm"],
      "scene": ["a ripperdoc clinic after hours: chrome chair, tool tray, a wall of spare optics",
                "the readout's green line steady"],
      "camera": [cam("D3", "A10", "F2")],
      "style": [STYLE, "the grey eye steady, the optic's ring catching the light",
                "the patience of a body being tuned like an engine"],
      "prose": ["the chrome is new; the body paying for it is not"]},
     ["second person in frame", "gore", "blood", "child", "surgeon in frame",
      "hospital bed"],
     claimed=["chrome chair", "calibration probe", "patient gown"],
     pose_ref="PL07", light="LT01", palette="P03_CYBER_ASH",
     affect="focus-read", beat="master's-error", family="chrome-calibration",
     situation="рипердок-клиника: модель в хромированном кресле, новая рука наполовину подсоединена, tape-93 под распахнутой накидкой",
     action="сидит на краю кресла, руки на коленях, хромированные пальцы сжимаются по одному",
     char_name="новая-04 · модель хром-калибровки",
     directive=AUTHOR_DIRECTIVE)

# P08 · MAIN · VOLT · R+ · ROUND SIX
slot("P08", None, "VOLT", "R+", "round-six",
     "ROUND SIX — РАУНД ШЕСТЬ: бойщица в подземной клетке поднимается с "
     "колена после шестого раунда; распахнутый бойцовский халат, tape-93 "
     "под ним, бинты до локтя, капа в кулаке. Дешёвая ткань халата против "
     "денег толпы. СУММА 10: НОСИТЕЛЬ 3 (чёрный тейп-крест на голой груди "
     "под халатом — якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (сетка-тень) "
     "+ ПОЗА 2 (вставание с колена) + КАМЕРА 1 + МАТЕРИАЛ 1 ( пот против "
     "холста) = 10.",
     ["шесть раундов — и халат дешевле всего в клетке",
      "капа в кулаке; счёт ещё не окончен"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sweat-dark hair braided tight to the scalp",
                   "a swollen brow over one dark eye",
                   "cage-flush skin"],
      "body": ["fighter's build, shoulders heavy from the wraps", "human"],
      "wardrobe": ["black nipple tape crossed in an X under the open fight robe, tape on her bare chest",
                   "hand wraps to the elbow, the robe's belt undone",
                   "a mouthguard in one gloved fist"],
      "weave": ["rising from one knee, the other foot planted, torso half-turned, the wrapped fist coming up + full body shot, head to toe, face fully visible"],
      "action": ["rising off one knee, the wrapped fist lifting to guard",
                 "the mouthguard pressed to her teeth, the cage's chain-link shadow on her"],
      "scene": ["an underground cage after round six: chain-link, a work light, the crowd's noise outside the mesh",
                "the mat stained with water and sweat"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "the dark eye level over the guard",
                "the arithmetic of a body that has already spent too much"],
      "prose": ["six rounds in, the robe is the cheapest thing in the cage"]},
     ["second person in frame", "gore", "blood", "child", "crowd in frame",
      "referee"],
     claimed=["cage", "hand wraps", "mouthguard"],
     pose_ref="PL16", light="LT01", palette="P139_FLAGFALL_CRIMSON",
     affect="cold-read", beat="master's-error", family="cage-fight",
     situation="подземная клетка: бойщица поднимается с колена после шестого раунда, tape-93 под распахнутым халатом",
     action="встаёт с колена, забинтованный кулак идёт в.guard, капа у зубов",
     char_name="новая-05 · бойщица шестого раунда",
     directive=AUTHOR_DIRECTIVE)

# P09 · MAIN · VOLT · R+ · STEAM SHIFT
slot("P09", None, "VOLT", "R+", "steam-shift",
     "STEAM SHIFT — ПАРОВАЯ СМЕНА: банщица в ночной купальне; чёрные "
     "пейсти на груди над линией воды, тонкий халат распахнут, руки "
     "перекинуты через борт, пар поднимается. Тело обычное, пар — "
     "роскошь. СУММА 10: НОСИТЕЛЬ 3 (чёрные пейсти на голой груди — якорь "
     "93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (борт-горизонталь) + ПОЗА 2 (руки "
     "на борту, подбородок на запястьях) + КАМЕРА 1 + МАТЕРИАЛ 1 (пар "
     "против воды) = 10.",
     ["вода — единственная комната, где город перестаёт продавать",
      "пар скрывает больше, чем халат"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wet black hair slicked back",
                   "warm brown eyes, lashes damp",
                   "steam-flush skin"],
      "body": ["soft bathhouse build, shoulders wet", "human"],
      "wardrobe": ["black pasties on her nipples above the waterline, pasties on bare chest",
                   "a thin cotton robe open at the front, sleeves pushed up",
                   "a wooden bucket at her feet"],
      "weave": ["in the bath, both arms draped over the tub's rim, chin stacked on crossed wrists, the waterline riding her ribs + upper body shot, waist up, face fully visible"],
      "action": ["both arms draped over the rim, chin on her wrists",
                 "the pasties above the waterline, steam curling over the tape"],
      "scene": ["a Night City bathhouse: a deep tub, a wooden bucket, steam in the cold light",
                "the tiles cracked, the water clean"],
      "camera": [cam("D3", "A06", "F2")],
      "style": [STYLE, "warm brown eyes half-closed in the steam",
                "the tired luxury of hot water in a cold city"],
      "prose": ["the bath is the only room where the city stops selling"]},
     ["second person in frame", "gore", "child", "towel covering chest",
      "shower heads", "pool party"],
     claimed=["tub", "wooden bucket", "steam"],
     pose_ref="PL113", light="LT11", palette="P170_SEAFOAM_GLASS",
     affect="quiet-tired", beat="quiet-victory", family="bathhouse",
     situation="ночнала купальня: банщица в ванне, пейсти над линией воды, руки на борту, пар",
     action="руки перекинуты через борт, подбородок на запястьях, пар клубится",
     char_name="новая-06 · банщица ночной смены",
     directive=AUTHOR_DIRECTIVE)

# P10 · MAIN · NICHE · THREE A.M. NOODLES · SFW
slot("P10", None, "NICHE", "SFW", "three-am-noodles",
     "THREE A.M. NOODLES — ЛАПША В ТРИ ЧАСА НОЧИ: повариха тележки на "
     "улице Night City; пар, пластиковые табуреты, город за спиной. "
     "Она наливает бульон тем, кто ещё не доехал домой. Честный SFW: "
     "белый китель, фартук, никаких эротических сигналов.",
     ["лапша в три часа — это не еда, а обещание, что утро наступит",
      "тележка кормит тех, кого город уже списал"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair under a paper cap",
                   "brown eyes, tired",
                   "steam-flush skin"],
      "body": ["cook's build, shoulders rounded", "human"],
      "wardrobe": ["a white cook's coat, sleeves rolled",
                   "an apron with a noodle stain, a towel over one shoulder",
                   "a ladle in one hand"],
      "weave": ["sitting on the crate's edge, both heels hooked on the cart's crossbar, leaning back on both hands + upper body shot, waist up, face fully visible"],
      "action": ["the ladle resting across the pot, her hands folded on her knees",
                 "steam rising past her face, her brown eyes on the street"],
      "scene": ["a Night City street at 3 a.m.: a noodle cart, plastic stools, a streetlight's cone",
                "the city's signs reflected in the cart's steel"],
      "camera": [cam("D4", "A02", "F2")],
      "style": [STYLE, "brown eyes on the street, a tired half-smile",
                "the patience of a cook who feeds the night shift"],
      "prose": ["the cart feeds the people the city has already written off"]},
     ["second person in frame", "gore", "child", "customer in frame",
      "clean kitchen"],
     claimed=["noodle cart", "plastic stools", "ladle"],
     pose_ref="PL259", light="LT11", palette="P177_GUTTER_CHAMPAGNE",
     affect="quiet-tired", beat="waiting", family="noodle-cart",
     situation="улица в три часа ночи: повариха сидит на ящике у тележки, пар от котла, город за спиной",
     action="сидит по-турецки на ящике, руки на коленях, половик на котле, взгляд на улицу",
     char_name="новая-07 · повариха ночной тележки",
     directive=AUTHOR_DIRECTIVE)

# P11 · MAIN · VOLT · R+ · UV BODY TAPE
slot("P11", None, "VOLT", "R+", "uv-body-tape",
     "UV BODY TAPE — УФ-ТЕЙП: модель художницы телесной тейп-графики в "
     "стойле ночного рынка; фиолетовый tape-93 выложен геометрической "
     "линией на груди, поверх — прозрачный виниловый плащ, в руке "
     "зеркало. Тейп — одежда, а не прикрытие; рынок даёт свет. СУММА 10: "
     "НОСИТЕЛЬ 3 (фиолетовый тейп на голой груди — якорь 93) + ЭКСПОЗИЦИЯ "
     "2 + КОМПОЗИЦИЯ 1 (стойло-рамка) + ПОЗА 2 (бёдра на стойке, рука в "
     "волосах) + КАМЕРА 1 + МАТЕРИАЛ 1 (винил против фиолетового) = 10.",
     ["тейп — это одежда; рынок поставляет свет",
      "зеркало проверяет линию, а не лицо"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["violet buzz-cut hair, a shaved pattern at the nape",
                   "dark eyes, UV-lit",
                   "market-pale skin"],
      "body": ["lean model build, collarbones sharp", "human"],
      "wardrobe": ["violet tape over her nipples in a geometric line, tape on her bare chest",
                   "a clear vinyl coat open over the tape, nothing under it",
                   "a hand mirror in one hand"],
      "weave": ["standing with one hip against the counter, same-side hand flat on its edge, other hand in her hair, checking the tape lines + upper body shot, waist up, face fully visible"],
      "action": ["checking the tape lines in the hand mirror, head tilted",
                 "her fingers following the tape's edge, the UV lamp's purple light on her skin"],
      "scene": ["a night-market body-tape stall: a counter of tape rolls, a UV lamp, a mirror propped on crates",
                "the market's noise and steam outside the stall"],
      "camera": [cam("D3", "A01", "F2")],
      "style": [STYLE, "dark eyes on the mirror, not the market",
                "the calm of a body being made into a sign"],
      "prose": ["the tape is the outfit; the market supplies the light"]},
     ["second person in frame", "gore", "child", "artist in frame",
      "neon sign in frame"],
     claimed=["UV lamp", "tape rolls", "hand mirror"],
     pose_ref="PL199", light="LT02", palette="P61_MONOCHROME_VIOLET",
     affect="focus-read", beat="deal", family="body-tape",
     situation="ночной рынок: модель тейп-художницы проверяет фиолетовую линию tape-93 в зеркале под УФ-лампой",
     action="бедро на стойке, рука в волосах, проверяет линию тейпа",
     char_name="новая-08 · модель УФ-тейпа",
     directive=AUTHOR_DIRECTIVE)

# P12 · MAIN · VOLT · R+ · ZERO HOUR SET
slot("P12", None, "VOLT", "R+", "zero-hour-set",
     "ZERO HOUR SET — СЕТ В НОЛЬ ЧАСОВ: танцовщица на акустической "
     "стенке клуба; mesh-комбинезон с открытой грудной панелью, под ней "
     "tape-93, кабель обёрнут вокруг запястья, толпа ниже кадра. Клубный "
     "свет — единственный дневной свет, который она видит. СУММА 10: "
     "НОСИТЕЛЬ 3 (чёрный тейп на голой груди под mesh — якорь 93) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стенка-высота) + ПОЗА 2 (astride, "
     "колени шире) + КАМЕРА 1 + МАТЕРИАЛ 1 (mesh против пота) = 10.",
     ["бас — единственное сердцебиение, за которое город платит",
      "кабель вокруг запястья держит её лучше, чем контракт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["slicked-back silver hair, a single long strand over one eye",
                   "grey eyes, kohl-rimmed",
                   "club-pale skin"],
      "body": ["dancer's build, thighs hard from the speaker stack", "human"],
      "wardrobe": ["black tape over her nipples under the mesh bodysuit, tape on her bare chest",
                   "a black mesh bodysuit, the chest panel open over the tape",
                   "a cable wrapped around one wrist"],
      "weave": ["astride the speaker stack, knees wide, weight sinking forward onto the stack's edge, one hand on the cable + upper body shot, waist up, face fully visible"],
      "action": ["astride the speaker stack, one hand on the cable, the other flat on the stack's edge",
                 "her knees wide, the mesh catching the club's red light"],
      "scene": ["a Night City club at zero hour: a speaker stack, a cable run, the crowd's hands below the frame",
                "the DJ booth's light cutting the haze"],
      "camera": [cam("D4", "A03", "F2")],
      "style": [STYLE, "grey eyes over the crowd, kohl running",
                "the confidence of a set that owns the room"],
      "prose": ["the bass is the only heartbeat the city pays for"]},
     ["second person in frame", "gore", "child", "crowd in frame",
      "DJ in frame", "microphone"],
     claimed=["speaker stack", "cable", "mesh bodysuit"],
     pose_ref="PL56", light="LT02", palette="P148_FINAL_BLITZ",
     affect="show-calm", beat="expectation-inversion", family="club-set",
     situation="клуб в ноль часов: танцовщица на акустической стенке, mesh-комбинезон с открытой панелью, tape-93, кабель в руке",
     action="сидит на стенке, колени шире, рука на кабеле, другая на кромке",
     char_name="новая-09 · танцовщица нулевого сета",
     directive=AUTHOR_DIRECTIVE)

# P13 · MAIN · VOLT · R+ · ROOFTOP FITTING
slot("P13", None, "VOLT", "R+", "rooftop-fitting",
     "ROOFTOP FITTING — ПРИМЕРКА НА КРЫШЕ: модель на крыше на рассвете; "
     "oversized-жакет распахнут, под ним tape-93, каблуки, в руке "
     "английская булавка. Жакет — образец; рассвет не продаётся. "
     "СУММА 10: НОСИТЕЛЬ 3 (серебряный тейп на голой груди под жакетом — "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (город-фон) + ПОЗА 2 (руки "
     "распахивают жакет) + КАМЕРА 1 + МАТЕРИАЛ 1 (подкладка против "
     "рассвета) = 10.",
     ["жакет — образец; рассвет не для продажи",
      "булавка держит драпировку лучше, чем контракт"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["copper hair in a loose knot, pins falling",
                   "green eyes, sleepy",
                   "dawn-pale skin"],
      "body": ["model build, collarbones long", "human"],
      "wardrobe": ["silver tape over her nipples under the open jacket, tape on her bare chest",
                   "an oversized sample jacket open at the front, nothing under it but the tape",
                   "high heels, a safety pin in one hand"],
      "weave": ["standing with both hands drawing the jacket open at the front, the city behind her + full body shot, head to toe, face fully visible"],
      "action": ["both hands drawing the jacket open, the safety pin catching the drape",
                 "her green eyes on the city, not the camera"],
      "scene": ["a rooftop at first light: a sample rail, a folding screen, the city's towers below",
                "the jacket's lining catching the dawn"],
      "camera": [cam("D5", "A02", "F6")],
      "style": [STYLE, "green eyes sleepy over the city",
                "the borrowed confidence of a fitting before the client arrives"],
      "prose": ["the jacket is a sample; the dawn is not for sale"]},
     ["second person in frame", "gore", "child", "photographer in frame",
      "camera crew"],
     claimed=["sample rail", "safety pin", "rooftop"],
     pose_ref="PL48", light="LT05", palette="P02_DAWN_AMBER",
     affect="show-calm", beat="deal", family="rooftop-fitting",
     situation="крыша на рассвете: модель распахивает oversized-жакет, под ним tape-93, город внизу",
     action="обе руки распахивают жакет, булавка подхватывает драпировку, взгляд на город",
     char_name="новая-10 · модель рассветной примерки",
     directive=AUTHOR_DIRECTIVE)

# P14 · MAIN · NICHE · MAILROOM FLUORESCENT · SFW
slot("P14", None, "NICHE", "SFW", "mailroom-fluorescent",
     "MAILROOM FLUORESCENT — ФЛУОРЕСЦЕНТ ПОЧТОВОГО ОТДЕЛА: клерк "
     "корпоративного mailroom; тележка посылок, сканер, бейдж. "
     "Корпорация двигает город; mailroom двигает корпорацию. Честный "
     "SFW: корпоративный смок, никаких эротических сигналов.",
     ["корпорация двигает город; mailroom двигает корпорацию",
      "посылка доходит раньше, чем решение наверху"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["mousy brown hair in a clip",
                   "grey eyes, bored",
                   "office-pale skin"],
      "body": ["clerk's build, shoulders soft", "human"],
      "wardrobe": ["a corporate smock over a shirt, sleeves rolled",
                   "a mail cart at her hip, a scanner in one hand",
                   "a lanyard with a photo badge"],
      "weave": ["standing at the mail cart, a parcel held chest-high in both hands, one knee bent to the cart's wheel + upper body shot, waist up, face fully visible"],
      "action": ["a parcel held chest-high in both hands, the scanner in the other",
                 "her grey eyes on the label, a yawn suppressed"],
      "scene": ["a corporate mailroom: a wall of parcel bins, a conveyor, fluorescent light",
                "the building's logo on the wall"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE, "grey eyes on the label, a bored set to her mouth",
                "the patience of a job that moves paper for a living"],
      "prose": ["the corporation moves the city; the mailroom moves the corporation"]},
     ["second person in frame", "gore", "child", "manager in frame",
      "window office"],
     claimed=["mail cart", "parcel bins", "scanner"],
     pose_ref="PL434", light="LT08", palette="P144_REFUSED_SPOT",
     affect="quiet-bored", beat="waiting", family="mailroom",
     situation="корпоративный mailroom: клерк держит посылку на уровне груди, тележка рядом, флуоресцент",
     action="держит посылку обеими руками, сканер в другой, взгляд на этикетку",
     char_name="новая-11 · клерк mailroom",
     directive=AUTHOR_DIRECTIVE)

# P15 · MAIN · VOLT · R · RAIN SHIFT
slot("P15", None, "VOLT", "R", "rain-shift",
     "RAIN SHIFT — ДОЖДЕВАЯ СМЕНА: курьер на мотоцикле под дождём; "
     "промокший мотоциклетный жакет распахнут над спортивным бра, мокрые "
     "шорты, посылка сухая. Р-дизайн: бра + мокрая одежда + короткие "
     "шорты; никакой tape-93 — честный R, не накрученный R+.",
     ["посылка остаётся сухой; курьер — нет",
      "трекер на запястье знает адрес лучше, чем она"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["rain-black hair under a courier hood",
                   "dark eyes, rain-lit",
                   "delivery-flush skin"],
      "body": ["rider's build, thighs strong on the bike", "human"],
      "wardrobe": ["a soaked sports bra under the open courier jacket",
                   "wet short shorts, the jacket's reflective strips dark with rain",
                   "a package pod strapped to the bike's rack"],
      "weave": ["on the motorcycle, leaned off the seat mid-dismount, one leg to the ground, the machine still swaying + full body shot, head to toe, face fully visible"],
      "action": ["leaning off the bike, one leg to the ground, the package tracker on her wrist",
                 "rain running off the jacket's edge, her eyes on the tracker"],
      "scene": ["a Night City street in the rain: a leaning bike, a delivery pod, a noodle stall's steam",
                "the rain turning the neon into long streaks"],
      "camera": [cam("D4", "A04", "F2")],
      "style": [STYLE, "dark eyes on the tracker, rain on her mouth",
                "the efficiency of a rider who knows the city's wet streets"],
      "prose": ["the package stays dry; the rider does not"]},
     ["second person in frame", "gore", "child", "dry clothes",
      "umbrella in frame"],
     claimed=["motorcycle", "delivery pod", "package tracker"],
     pose_ref="PL166", light="LT12", palette="P59_RAINY_WINDOW",
     affect="focus-read", beat="initiative", family="rain-delivery",
     situation="дождливая улица: курьерка слезает с мотоцикла, мокрый жакет над спортивным бра, посылка сухая",
     action="нога на земле, рука на трекере, дождь стекает по жакету",
     char_name="новая-12 · курьер под дождём",
     directive=AUTHOR_DIRECTIVE)

# P16 · MAIN · VOLT · R · CORNER OFFICE OVERTIME
slot("P16", None, "VOLT", "R", "corner-office-overtime",
     "CORNER OFFICE OVERTIME — СВЕРХУРОЧНАЯ СМЕНА В УГЛОВОМ ОФИСЕ: "
     "корпоративная ассистентка ночью в стеклянном офисе; блуза "
     "расстёгнута над белым бра, юбка-карандаш, туфли сброшены под стол. "
     "Офис пуст, работа — нет. Р-дизайн: бра + декольте + чулки.",
     ["угловой офис — лучший вид и худшие часы",
      "город за стеклом не знает, что она ещё здесь"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["blonde hair in a strict low bun, loose strands at the temple",
                   "blue eyes, tired",
                   "corporate-pale skin"],
      "body": ["slender office build, shoulders stiff", "human"],
      "wardrobe": ["a white bra under the open blouse, the blouse's top buttons undone, a deep cleavage line",
                   "a pencil skirt, heels kicked off under the desk",
                   "thighhighs, a lanyard on the desk"],
      "weave": ["standing, mid-shrugging the jacket off one shoulder, chin tucked to the freed side + upper body shot, waist up, face fully visible"],
      "action": ["shrugging the jacket off one shoulder, the other hand loosening the blouse",
                 "her blue eyes on the city's towers through the glass"],
      "scene": ["a corner office after hours: a glass wall, a desk with a cold coffee, the city's lights below",
                "the office's pale light on the glass"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "blue eyes tired over the city",
                "the quiet arithmetic of an office that never sleeps"],
      "prose": ["the corner office has the best view and the worst hours"]},
     ["second person in frame", "gore", "child", "boss in frame",
      "meeting room", "daylight"],
     claimed=["corner office", "cold coffee", "lanyard"],
     pose_ref="PL196", light="LT06", palette="P62_PLATINUM_VOID",
     affect="quiet-tired", beat="caught-in-the-middle", family="office-overtime",
     situation="угловой офис ночью: ассистентка сбрасывает жакет с плеча, блуза над белым бра, город за стеклом",
     action="сбрасывает жакет с одного плеча, другая рука ослабляет блузу, взгляд на башни",
     char_name="новая-13 · ассистентка сверхурочной смены",
     directive=AUTHOR_DIRECTIVE)

# P17 · MAIN · VOLT · R · ICE BATH
slot("P17", None, "VOLT", "R", "ice-bath",
     "ICE BATH — ЛЕДЯНАЯ ВАННА: нетраннер в серверном крипте; "
     "комбинезон скинут до талии, чёрное бра видно, ледяные пакеты на "
     "шее и запястьях. Холод держит её человеком. Р-дизайн: бра + "
     "открытые плечи + декольте; без tape-93 — честный R.",
     ["крипта холодная, чтобы город мог оставаться горячим",
      "лёд на шее считает секунды до следующего погружения"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["white hair in a wet braid, ice in the strands",
                   "pale blue eyes, cold-lit",
                   "crypt-pale skin"],
      "body": ["netrunner's build, shoulders narrow", "human"],
      "wardrobe": ["a black bra under the unzipped bodysuit",
                   "the bodysuit peeled to the waist, sleeves knotted at her hips, the zipper's run open past the bra's clasp, a deep cleavage line",
                   "ice packs on her neck and wrists"],
      "weave": ["seated on the crypt floor, torso leaned back on braced arms, chest lifted, legs extended forward + upper body shot, waist up, face fully visible"],
      "action": ["leaning back on braced arms, an ice pack pressed to her neck",
                 "her pale eyes on the server light, breath shallow"],
      "scene": ["a server crypt: a cold aisle, blue racks, frost on the floor",
                "the ice bath's water still steaming"],
      "camera": [cam("D3", "A09", "F2")],
      "style": [STYLE, "pale eyes on the server light, lips blue",
                "the calm of a body kept cold enough to think"],
      "prose": ["the crypt is cold so the city can stay hot"]},
     ["second person in frame", "gore", "child", "server room crowd",
      "jacket on"],
     claimed=["server racks", "ice packs", "frost"],
     pose_ref="PL43", light="LT06", palette="P32_VOID_ICE",
     affect="cold-read", beat="quiet-victory", family="ice-bath",
     situation="серверный крипт: нетраннер сидит на полу, комбинезон скинут до талии, чёрное бра, лёд на шее",
     action="откинулась на руки, ледяной пакет у шеи, взгляд на серверный свет",
     char_name="новая-14 · нетраннер в ледяной ванне",
     directive=AUTHOR_DIRECTIVE)

# P18 · MAIN · NICHE · MEGABUILDING SKELETON · SFW
slot("P18", None, "NICHE", "SFW", "megabuilding-skeleton",
     "MEGABUILDING SKELETON — КАРКАС МЕГАБИЛДИНГА: строительница на "
     "стальной балке на рассвете; страховочная привязь, жилет, radio на "
     "поясе. Город растёт вверх; она держит равновесие. Честный SFW: "
     "полная рабочая экипировка, никаких эротических сигналов.",
     ["город растёт вверх; работница держит равновесие",
      "кран поднимает балку; она поднимает город"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["hard-hat hair, a braid down her back",
                   "brown eyes, squinting at the sun",
                   "construction-tan skin"],
      "body": ["worker's build, shoulders strong", "human"],
      "wardrobe": ["a high-visibility vest over a long-sleeve shirt",
                   "a harness clipped to the beam, gloves, boots",
                   "a radio on her belt"],
      "weave": ["standing on the beam, one foot mid-step, opposite arm swung high for balance, the other hand on the harness line + full body shot, head to toe, face fully visible"],
      "action": ["one foot mid-step on the beam, one arm swung high for balance",
                 "her hand shading her eyes, the city's towers below"],
      "scene": ["a megabuilding skeleton at dawn: steel beams, a crane, the city's smog below",
                "the sunrise catching the beam's rust"],
      "camera": [cam("D5", "A04", "F5")],
      "style": [STYLE, "brown eyes on the city below",
                "the calm of a body that builds the city's height"],
      "prose": ["the city grows upward; the worker keeps her balance"]},
     ["second person in frame", "gore", "child", "crowd on beam",
      "unfinished roof"],
     claimed=["steel beam", "harness", "crane"],
     pose_ref="PL180", light="LT13", palette="P87_ICE_SHEET_FIRSTLIGHT",
     affect="focus-read", beat="quiet-victory", family="construction",
     situation="каркас мегабилдинга на рассвете: строительница идёт по балке, страховка пристёгнута, город внизу",
     action="шаг по балке, рука на страховке, другая рука заслоняет глаза от солнца",
     char_name="новая-15 · строительница мегабилдинга",
     directive=AUTHOR_DIRECTIVE)

# P19 · MAIN · VOLT · R · TRIGGER MAINTENANCE
slot("P19", None, "VOLT", "R", "trigger-maintenance",
     "TRIGGER MAINTENANCE — ОБСЛУЖИВАНИЕ СПУСКА: оружейница в мастерской; "
     "серый топ под распахнутым комбинезоном, край бра виден, спусковой "
     "механизм в руках. Оружие чище комнаты. Р-дизайн: бра + декольте + "
     "открытые плечи; честный R.",
     ["оружие чище комнаты; комната честнее оружия",
      "спуск проверяется пальцем, а не словами"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["red hair tied back with a strip of shop rag",
                   "hazel eyes, focused",
                   "grease-flecked skin"],
      "body": ["gunsmith's build, forearms strong", "human"],
      "wardrobe": ["a grey band top under the open overalls, the bra's edge visible, bare shoulders and midriff",
                   "the overalls tied at the waist, sleeves rolled",
                   "a trigger assembly in both hands"],
      "weave": ["seated on the counter's edge, both heels hooked on the rung, leaning back on both hands, the trigger assembly across her knees + upper body shot, waist up, face fully visible"],
      "action": ["the trigger assembly across her knees, both hands steady on the pins",
                 "her hazel eyes on the sear, not the room"],
      "scene": ["a weaponsmith's workshop: a bench of gun parts, a lamp with a shade, a wall of tool silhouettes",
                "the room's amber light on the oil"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE, "hazel eyes on the sear, a frown of concentration",
                "the patience of a craft that cannot fail"],
      "prose": ["the gun is cleaner than the room; the room is honest about it"]},
     ["second person in frame", "gore", "child", "loaded gun aimed at camera",
      "customer in frame"],
     claimed=["trigger assembly", "workbench", "tool wall"],
     pose_ref="PL316", light="LT01", palette="P192_BRONZE_COIL",
     affect="focus-read", beat="master's-error", family="gunsmith",
     situation="оружейная мастерская: мастерица сидит на верстаке, спусковой механизм на коленях, комбинезон распахнут",
     action="сидит на краю верстака, пятки на перекладине, руки на штифтах спуска",
     char_name="новая-16 · оружейница",
     directive=AUTHOR_DIRECTIVE)

# P20 · MAIN · VOLT · R · GRILL SMOKE
slot("P20", None, "VOLT", "R", "grill-smoke",
     "GRILL SMOKE — ДЫМ ГРИЛЯ: повариха прилавка на ночном рынке; "
     "урезанный топ над чёрным бра, фартук, короткие шорты, сковорода "
     "вспыхивает. Очередь длиннее смены. Р-дизайн: бра + декольте + "
     "midriff; честный R.",
     ["очередь длиннее смены; сковороде всё равно",
      "лапша переворачивается быстрее, чем город меняет клиентов"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["black hair under a net cap, a strand stuck to her cheek",
                   "brown eyes, smoke-lit",
                   "cook-flush skin"],
      "body": ["cook's build, forearms burned from the wok", "human"],
      "wardrobe": ["a cropped tank over a black bra, the bra's band visible under the apron, midriff bare",
                   "the apron tied at the waist, short shorts under it",
                   "a ladle in one hand, a wok on the burner"],
      "weave": ["bending to the oven's low door, apron strings the back's only claim, heels lifting, both hands on the handle + upper body shot, waist up, face fully visible"],
      "action": ["bending to the wok, both hands on the handle, the flame flaring",
                 "the ladle in one hand, the noodles turning in the pan"],
      "scene": ["a Night City food stall at the dinner rush: a wok, a burner, a counter of plastic stools",
                "the market's steam and the city's signs outside"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "brown eyes on the noodles, a half-smile",
                "the speed of a cook who feeds the whole street"],
      "prose": ["the queue is longer than the shift; the wok does not care"]},
     ["second person in frame", "gore", "child", "customer in frame",
      "clean kitchen"],
     claimed=["wok", "burner", "ladle"],
     pose_ref="PL68", light="LT11", palette="P169_HONEY_COGNAC",
     affect="show-calm", beat="deal", family="noodle-stall",
     situation="ночной рынок: повариха наклоняется к сковороде, урезанный топ над бра, фартук, пламя вспыхивает",
     action="наклоняется к сковороде, обе руки на ручке, половик в огне",
     char_name="новая-17 · повариха ночного рынка",
     directive=AUTHOR_DIRECTIVE)

# P21 · MAIN · VOLT · R · GREASE PIT
slot("P21", None, "VOLT", "R", "grease-pit",
     "GREASE PIT — МАСЛЯНАЯ ЯМА: механик в гараже; комбинезон завязан на "
     "талии, урезанный топ над бра, короткие шорты, она выезжает на "
     "крипере из-под машины. Машина стоит дороже гаража. Р-дизайн: бра + "
     "короткие шорты + midriff; честный R.",
     ["машина стоит дороже гаража; механик знает обе цены",
      "масло на полу честнее корпоративного контракта"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["grease-black hair in a short ponytail",
                   "green eyes, a smudge on one cheek",
                   "garage-tan skin"],
      "body": ["mechanic's build, shoulders square", "human"],
      "wardrobe": ["a crop top over a bra, the bra's edge visible, bare shoulders and midriff",
                   "the overalls tied at the waist, short shorts under them",
                   "a creeper board under one hand"],
      "weave": ["sliding on the garage floor on the side of one leg, the other extended, one hand near the floor for the push + full body shot, head to toe, face fully visible"],
      "action": ["sliding out from under the car on the creeper, one hand pushing the floor",
                 "her green eyes on the oil pan, the car's shadow over her"],
      "scene": ["a Night City garage: a lift, a tool chest, a car with its belly open",
                "the garage's work light on the oil"],
      "camera": [cam("D4", "A04", "F5")],
      "style": [STYLE, "green eyes on the oil pan, a grin",
                "the ease of a body that knows the underside of the city"],
      "prose": ["the car is worth more than the garage; the mechanic knows both prices"]},
     ["second person in frame", "gore", "child", "customer in frame",
      "clean garage"],
     claimed=["creeper board", "oil pan", "car lift"],
     pose_ref="PL99", light="LT08", palette="P76_IRON_TIDE",
     affect="show-calm", beat="initiative", family="garage-mechanic",
     situation="гараж: механик выезжает на крипере из-под машины, комбинезон на талии, урезанный топ над бра",
     action="скользит по полу на боку, рука толкает пол, взгляд на масляный поддон",
     char_name="новая-18 · механик ночной смены",
     directive=AUTHOR_DIRECTIVE)

# P22 · MAIN · NICHE · LAUNDRY NIGHT · SFW
slot("P22", None, "NICHE", "SFW", "laundry-night",
     "LAUNDRY NIGHT — НОЧНАЯ ПРАЧЕЧНАЯ: женщина в круглосуточной "
     "прачечной; запуталась в простыне, смеётся, стиральная машина "
     "гудит. Маленькая комедия ночи, которая не кончается. Честный SFW: "
     "оверсайз-рубашка, рабочие брюки, никаких эротических сигналов.",
     ["прачечная — единственное, что в городе отстирывается",
      "простыня победила; она не против"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["brown hair in a loose bun, a strand escaping",
                   "dark eyes, sleepy",
                   "laundromat-pale skin"],
      "body": ["small tired build, shoulders rounded", "human"],
      "wardrobe": ["an oversized shirt, sleeves past her hands",
                   "loose work trousers, slippers",
                   "a basket of clothes on her hip"],
      "weave": ["standing mid-tangled in a bedsheet strung to dry, one arm lost in the fold, laughing at the sheet + full body shot, head to toe, face fully visible"],
      "action": ["one arm lost in the sheet, the other trying to free it",
                 "her dark eyes on the washing machine's drum"],
      "scene": ["a 24-hour laundromat at night: a row of machines, a folding table, a window with the street",
                "the fluorescent light and the city's signs outside"],
      "camera": [cam("D4", "A09", "F2")],
      "style": [STYLE, "dark eyes on the drum, a sleepy laugh",
                "the small comedy of a night that will not end"],
      "prose": ["the laundry is the only thing in the city that comes clean"]},
     ["second person in frame", "gore", "child", "attendant in frame",
      "clean floor"],
     claimed=["washing machines", "bedsheet", "laundry basket"],
     pose_ref="PL120", light="LT15", palette="P77_LATE_MILK",
     affect="quiet-amused", beat="confusion", family="laundromat",
     situation="круглосуточная прачечная: женщина запуталась в простыне, смеётся, машина гудит, флуоресцент",
     action="одна рука потеряна в простыне, другая пытается выпутаться, взгляд на барабан",
     char_name="новая-19 · посетительница ночной прачечной",
     directive=AUTHOR_DIRECTIVE)

# P23 · MAIN · VOLT · R · PLAZA COURIER
slot("P23", None, "VOLT", "R", "plaza-courier",
     "PLAZA COURIER — КУРЬЕР ПЛАЦЫ: велокурьер в Corpo Plaza в полдень; "
     "урезанный джерси над спортивным бра, велошорты, рюкзак-посылка, "
     "она едет без рук по мрамору. Мрамор не для её велосипеда; "
     "доставка — для неё. Р-дизайн: бра + велошорты + midriff.",
     ["мрамор площади не для её велосипеда; доставка — для неё",
      "дрон охраны выше кадра; у неё всё равно быстрее"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["wind-blown brown hair in a cycling cap",
                   "grey eyes, squinting",
                   "courier-flush skin"],
      "body": ["courier's build, calves hard from the bike", "human"],
      "wardrobe": ["a cropped jersey over a sports bra, bare shoulders and bare midriff, the bra's band visible",
                   "cycling shorts under a pleated miniskirt, the shorts' band visible at the hem",
                   "a package backpack, a delivery slip in one hand"],
      "weave": ["standing tall on the moving pedals, no hands, spine long, arms back at the sides + full body shot, head to toe, face fully visible"],
      "action": ["standing on the pedals, no hands, the delivery slip in her teeth",
                 "the bike rolling through the plaza's marble, her eyes on the door"],
      "scene": ["Corpo Plaza at noon: marble steps, a corporate tower, a bike lane painted on the stone",
                "the plaza's security drones above the frame"],
      "camera": [cam("D4", "A01", "F2")],
      "style": [STYLE, "grey eyes on the door, a courier's frown",
                "the speed of a body that delivers the city's paper"],
      "prose": ["the plaza's marble is not for her bike; the delivery is"]},
     ["second person in frame", "gore", "child", "security guard in frame",
      "car traffic"],
     claimed=["bicycle", "package backpack", "delivery slip"],
     pose_ref="PL95", light="LT08", palette="P132_GAMBIT_IVORY",
     affect="focus-read", beat="initiative", family="plaza-courier",
     situation="Corpo Plaza в полдень: велокурьер едет без рук по мрамору, урезанный джерси над спортивным бра, рюкзак-посылка",
     action="стоит на педалях без рук, квитанция в зубах, велосипед катится по мрамору",
     char_name="новая-20 · велокурьер Corpo Plaza",
     directive=AUTHOR_DIRECTIVE)

# P24 · MAIN · VOLT · R · BADLANDS TRADE
slot("P24", None, "VOLT", "R", "badlands-trade",
     "BADLANDS TRADE — СДЕЛКА В BADLANDS: торговка на пыльной придорожной "
     "станции; дастер распахнут над поношенным кружевным бра, пояс с "
     "оружием, она считает чипы на стойке. Правила города кончаются на "
     "границе округа; её цены — нет. Р-дизайн: бра + открытые плечи + "
     "midriff; честный R.",
     ["правила города кончаются на границе округа; её цены — нет",
      "чипы считают лучше任何 контракта"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": ["sun-bleached hair under a dust hat",
                   "amber eyes, squinting",
                   "desert-weathered skin"],
      "body": ["trader's build, hands hard from the road", "human"],
      "wardrobe": ["a worn lace bra under the open duster, deep cleavage at the open front, bare shoulders and midriff",
                   "the duster open at the front, a gun belt slung low",
                   "a stack of chits in one hand"],
      "weave": ["astride the stool turned backwards, elbows stacked on its backrest, chin on the forearms, eyes holding the bar + upper body shot, waist up, face fully visible"],
      "action": ["counting chits on the bar, one elbow on the backrest",
                 "her amber eyes on the door, the duster's hem dusty"],
      "scene": ["a Badlands roadhouse at dusk: a bar of stamped metal, a fan turning, the desert outside",
                "the roadhouse's warm light on the chits"],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE, "amber eyes on the door, a trader's calm",
                "the ease of a body that knows the county line"],
      "prose": ["the city's rules stop at the county line; her prices do not"]},
     ["second person in frame", "gore", "child", "bartender in frame",
      "city street"],
     claimed=["roadhouse bar", "chits", "dust hat"],
     pose_ref="PL193", light="LT05", palette="P17_DESERT_BLEACH",
     affect="cold-read", beat="deal", family="badlands-trade",
     situation="придорожная станция в Badlands: торговка считает чипы на стойке, дастер распахнут над кружевным бра",
     action="сидит на стуле задом наперёд, локти на спинке, считает чипы, взгляд на дверь",
     char_name="новая-21 · торговка Badlands",
     directive=AUTHOR_DIRECTIVE)

# ================================================================ EXP
# 3×3 матрица style_mix_profile × сценарная группа. Управляемые триплеты:
# внутри группы сохраняются персонаж, сцена, действие, гардероб/носитель,
# дистанция камеры, композиция и общая геометрия позы; меняется только
# профиль стилевого смешения. Параметр живёт в exp_hypothesis (не в
# продакшн-схеме рейтинга) и в ab-pairs.md.

STYLE_MIX = {
    "NIGHT_CITY_DOMINANT": {
        "ratio": "80/20",
        "visual": (
            "Night City доминирует: плотная рукотворная детализация, "
            "вертикальная городская теснота, signage и реклама как среда, "
            "мокрые отражения, насыщенный циан/маджента, графическая "
            "резкость Edgerunners, высокий контраст. Blade Runner — только "
            "атмосферная дымка и немного негативного пространства."
        ),
        "prompt": (
            "dense handcrafted Night City detail, vertical urban crowding, "
            "diegetic signage and advertising, wet reflective surfaces, "
            "saturated cyan and magenta, Edgerunners graphic sharpness, high "
            "contrast; Blade Runner influence limited to atmospheric haze "
            "and a pocket of negative space"
        ),
    },
    "HYBRID_BALANCED": {
        "ratio": "50/50",
        "visual": (
            "Сбалансированный гибрид: плотность Night City уравновешена "
            "сдержанностью Blade Runner — приглушённая палитра, объёмный "
            "свет, контролируемое негативное пространство, монументальная "
            "архитектура, меньше визуального шума. Оба влияния должны "
            "оставаться узнаваемыми, не споря друг с другом."
        ),
        "prompt": (
            "Night City density balanced by Blade Runner restraint: muted "
            "palette, volumetric light, controlled negative space, "
            "monumental architecture, reduced visual noise; both references "
            "legible without fighting"
        ),
    },
    "BLADE_RUNNER_DOMINANT": {
        "ratio": "20/80",
        "visual": (
            "Blade Runner доминирует: монументальная пустота, "
            "атмосферная перспектива, контролируемая палитра (янтарь/ "
            "бирюза/серый), объёмная голограмма, медленное одиночество, "
            "минимум signage, аналоговая зернистость. Night City — только "
            "несколько диегетических технических деталей."
        ),
        "prompt": (
            "monumental empty space, atmospheric perspective, controlled "
            "amber/teal/grey palette, volumetric hologram, slow loneliness, "
            "minimal signage, analog film grain; Night City influence limited "
            "to a few diegetic tech details"
        ),
    },
}

SCENARIO_GROUPS = {
    "A": "wardrobe / material carrier",
    "B": "hologram / projection carrier",
    "C": "mechanical / weapon / exosuit carrier",
}


def exp_hyp(hid, group, profile, statement, variable, control, expectation,
            criterion, failure, amplifiers, ref_sig, primary, controlled,
            pose_cam, carrier, expected_result, failure_conditions,
            readability, inspect):
    return {
        "hypothesis_id": hid,
        "scenario_group": f"{group} — {SCENARIO_GROUPS[group]}",
        "style_mix_profile": profile,
        "style_mix_ratio": STYLE_MIX[profile]["ratio"],
        "statement": statement,
        "variable": variable,
        "control": control,
        "expectation": expectation,
        "criterion": criterion,
        "failure": failure,
        "amplifiers": amplifiers,
        "reference_signature": ref_sig,
        "primary_variable": primary,
        "controlled_variables": controlled,
        "pose_camera": pose_cam,
        "carrier": carrier,
        "expected_result": expected_result,
        "failure_conditions": failure_conditions,
        "readability_criteria": readability,
        "author_inspect": inspect,
    }


# Группа A — WARDROBE / MATERIAL. Персонаж, сцена, действие, костюм и
# камера сохраняются; меняется только style_mix_profile. R+ через
# tape-93 (единственный подтверждённый пол), латекс — материал-акцент.
_A_ID = ["ash-blonde hair in a wet-look bob", "grey eyes, club-lit", "second-skin-pale skin"]
_A_BODY = ["dancer's build, collarbones long", "human"]
_A_WARDROBE = [
    "black tape over her nipples in a single strip, tape on her bare chest under the open chest panel",
    "a black latex second-skin dress with the chest panel open around the tape, no free folds, tension reading through the body's form",
    "a sample rail tag clipped at the hip",
]
_A_CONTROL = (
    "та же модель, тот же костюм, та же примерочная, та же дистанция "
    "камеры D3×A02×F2; сравнение внутри триплета A1/A2/A3"
)
_A_CARRIER = "latex second-skin dress + tape-93 (wardrobe/material)"
_A_AMPL = ["tape-93 (base R+ floor)", "latex second-skin (material accent, advisory)",
           "style_mix_profile (experimental variable)"]

# P25 · EXP · A1 · NIGHT_CITY_DOMINANT 80/20 · R+
slot("P25", None, "EXP", "R+", "mix-a1-nc-dominant",
     "EXP-A1 · style_mix_profile=NIGHT_CITY_DOMINANT (80/20): та же "
     "латексная вторая кожа и tape-93, что в A2/A3, но плотный Night City — "
     "signage, вертикальная теснота, мокрые отражения, циан/маджента, "
     "графическая резкость. Blade Runner — только дымка. СУММА 10: "
     "НОСИТЕЛЬ 3 (tape-93 на голой груди — якорь 93) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (примерочная-рамка) + ПОЗА 2 (плечо-лямка) + КАМЕРА 1 "
     "+ МАТЕРИАЛ 1 (латекс против неона) = 10.",
     ["неон здесь — среда, а не декорация; лямка всё равно соскальзывает",
      "латекс читает свет города лучше, чем зеркало"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["standing with one shoulder strap slipping down, hand loosely catching the fabric + upper body shot, waist up, face fully visible"],
      "action": ["one shoulder strap slipping down, her hand loosely catching the fabric",
                 "her grey eyes on the mirror, the club's signage reflected in it"],
      "scene": ["a Night City club fitting room dense with the city: a mirror wall, a sample rail, holographic size tags",
                "the city's signage bleeding through the doorway, wet reflections on the floor"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "saturated cyan and magenta, Edgerunners graphic sharpness, high contrast",
                "the confidence of a fitting held inside a city that never stops advertising"],
      "prose": ["the city sells the dress; the latex only remembers the body"]},
     ["second person in frame", "gore", "child", "fitting assistant in frame",
      "bladerunner orange fog"],
     claimed=["sample rail", "holographic size tags", "latex dress"],
     pose_ref="PL23", light="LT02", palette="P50_GLASS_AURORA",
     affect="show-calm", beat="deal", family="mix-a-wardrobe",
     situation="EXP-A1 · NIGHT_CITY_DOMINANT 80/20 — латексная вторая кожа и tape-93 в плотной примерочной Night City",
     action="лямка соскальзывает с плеча, рука ловит ткань, взгляд в зеркало",
     char_name="новая-22 · EXP A1 модель",
     hyp=exp_hyp(
         "H-mix-A1-nc80", "A", "NIGHT_CITY_DOMINANT",
         "A1: тот же костюм и tape-93, что в A2/A3, при доминировании Night City (80/20) — проверяется, сохраняет ли латексная вторая кожа читаемость в плотной неоновой среде и не съедает ли город тейп-механику",
         "style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против A2 (50/50) и A3 (20/80)",
         _A_CONTROL,
         "платон: плотный Night City, signage, мокрые отражения, циан/маджента; латекс читается второй кожей, tape-93 остаётся единственным покрытием груди, тейп-механика не теряется в шуме",
         "вердикт автора по триплету: оба влияния узнаваемы и не спорят; для A1 — Night City явно доминирует, Blade Runner остаётся атмосферной дымкой",
         "гибрид рассыпается в generic cyberpunk noise: неон глушит латекс и тейп, либо Blade Runner исчезает полностью",
         _A_AMPL,
         "Cyberpunk 2077 / Edgerunners — плотность, signage, вертикальность, циан/маджента, графическая резкость; Blade Runner 2049 — только атмосферная дымка",
         "density of neon signage and wet reflections around the same latex/tape carrier",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A02×F2", "pose geometry (standing strap-catch)", "tape-93 carrier"],
         "PL23 (standing, strap slipping, hand catching) × D3×A02×F2",
         _A_CARRIER,
         "латекс читается второй кожей; tape-93 виден и интегрирован; city-шум не глушит силуэт",
         "неон съедает тейп/латекс; силуэт теряется; оба влияния не читаются",
         "тейп-93 и латекс опознаются без брифа; профиль 80/20 читается как доминирование Night City",
         "сравнить A1/A2/A3: не изменилась ли читаемость латекса и тейпа при смене профиля; не стал ли A1 generic cyberpunk"),
     directive=AUTHOR_DIRECTIVE)

# P26 · EXP · A2 · HYBRID_BALANCED 50/50 · R+
slot("P26", None, "EXP", "R+", "mix-a2-hybrid",
     "EXP-A2 · style_mix_profile=HYBRID_BALANCED (50/50): тот же латекс, "
     "tape-93 и примерочная, но плотность Night City уравновешена "
     "сдержанностью Blade Runner — приглушённая палитра, объёмный свет, "
     "негативное пространство. СУММА 10: НОСИТЕЛЬ 3 (tape-93 — якорь 93) "
     "+ ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 2 (лямка-ловля) + КАМЕРА 1 + "
     "МАТЕРИАЛ 1 (латекс против приглушённого света) = 10.",
     ["город и дымка делят кадр пополам; лямка выбирает город",
      "латекс в приглушённом свете читается дороже, чем в неоне"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["standing with one strap fallen off the shoulder, hand halfway up to catch it, frozen mid-reach + upper body shot, waist up, face fully visible"],
      "action": ["one strap fallen off the shoulder, her hand halfway up to catch it",
                 "her grey eyes on the mirror, the room's volumetric light on the latex"],
      "scene": ["a Night City club fitting room with Blade Runner restraint: a mirror wall, a sample rail, one holographic tag",
                "the city's haze outside, a pocket of negative space around the mirror"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "muted palette, volumetric light, controlled negative space, reduced visual noise",
                "the balance of a fitting that refuses to shout"],
      "prose": ["the city and the haze split the frame; the strap chooses the city"]},
     ["second person in frame", "gore", "child", "fitting assistant in frame",
      "neon flood"],
     claimed=["sample rail", "holographic tag", "latex dress"],
     pose_ref="PL296", light="LT05", palette="P141_PHASE_GLASS",
     affect="quiet-read", beat="expectation-inversion", family="mix-a-wardrobe",
     situation="EXP-A2 · HYBRID_BALANCED 50/50 — тот же латекс и tape-93, плотность Night City уравновешена сдержанностью Blade Runner",
     action="лямка упала с плеча, рука замерла на полпути, взгляд в зеркало",
     char_name="новая-23 · EXP A2 модель",
     hyp=exp_hyp(
         "H-mix-A2-bal", "A", "HYBRID_BALANCED",
         "A2: тот же костюм и tape-93 при сбалансированном гибриде (50/50) — проверяется, могут ли плотность Night City и сдержанность Blade Runner сосуществовать, не стирая друг друга",
         "style_mix_profile: HYBRID_BALANCED (50/50) против A1 (80/20) и A3 (20/80)",
         _A_CONTROL,
         "баланс: плотность читается, но палитра приглушена, свет объёмный, негативное пространство держит фигуру; латекс и тейп остаются в кадре",
         "вердикт автора: оба влияния остаются узнаваемыми без борьбы; гибрид либо координирован, либо теряет идентичность обоих",
         "generic cyberpunk noise: ни Night City, ни Blade Runner не опознаются; либо одно влияние полностью стирает другое",
         _A_AMPL,
         "Night City — плотность и signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство",
         "balance of neon density and atmospheric restraint around the same latex/tape carrier",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A02×F2", "pose geometry (standing strap-catch)", "tape-93 carrier"],
         "PL296 (strap fallen, hand mid-reach) × D3×A02×F2",
         _A_CARRIER,
         "оба влияния читаются; латекс и тейп не теряются; гибрид координирован",
         "ни одно влияние не читается; гибрид становится generic; одно стирает другое",
         "свет и палитра позволяют назвать оба влияния; силуэт и тейп читаемы",
         "сравнить A1/A2/A3: является ли A2 координированным гибридом или смесью без идентичности"),
     directive=AUTHOR_DIRECTIVE)

# P27 · EXP · A3 · BLADE_RUNNER_DOMINANT 20/80 · R+
slot("P27", None, "EXP", "R+", "mix-a3-br-dominant",
     "EXP-A3 · style_mix_profile=BLADE_RUNNER_DOMINANT (20/80): тот же "
     "латекс, tape-93 и примерочная, но доминирует Blade Runner — "
     "монументальная пустота, атмосферная перспектива, янтарь/бирюза/серый, "
     "объёмный свет, минимум signage. СУММА 10: НОСИТЕЛЬ 3 (tape-93 — "
     "якорь 93) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (пустота-рамка) + ПОЗА 2 "
     "(ловля лямки) + КАМЕРА 1 + МАТЕРИАЛ 1 (латекс против тумана) = 10.",
     ["при 20/80 город остаётся несколькими техническими деталями",
      "латекс в тумане читается телом, а не рекламой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _A_ID,
      "body": _A_BODY,
      "wardrobe": _A_WARDROBE,
      "weave": ["standing in the storage door's gap seen through the frame, catching a slipping halter strap back with her fingers + upper body shot, waist up, face fully visible"],
      "action": ["catching a slipping halter strap back with her fingers",
                 "her grey eyes on the mirror, the room's haze behind her"],
      "scene": ["a sparse fitting room above the city: a mirror, a single rail, volumetric light",
                "the city reduced to haze and one distant sign beyond the window"],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "monumental empty space, atmospheric perspective, amber/teal/grey, analog grain, minimal signage",
                "the loneliness of a fitting in a room that outlasts the city"],
      "prose": ["at 20/80 the city is a few technical details; the latex reads as a body, not an ad"]},
     ["second person in frame", "gore", "child", "fitting assistant in frame",
      "neon signage wall", "crowd"],
     claimed=["sample rail", "holographic tag", "latex dress"],
     pose_ref="PL526", light="LT04", palette="P46_INK_WASH",
     affect="quiet-read", beat="witness-object", family="mix-a-wardrobe",
     situation="EXP-A3 · BLADE_RUNNER_DOMINANT 20/80 — тот же латекс и tape-93 в монументальной пустоте, город сведён к дымке",
     action="ловит соскальзывающую лямку пальцами, взгляд в зеркало, комната в тумане",
     char_name="новая-24 · EXP A3 модель",
     hyp=exp_hyp(
         "H-mix-A3-br80", "A", "BLADE_RUNNER_DOMINANT",
         "A3: тот же костюм и tape-93 при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в монументальной пустоте или исчезает",
         "style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против A1 (80/20) и A2 (50/50)",
         _A_CONTROL,
         "доминирование Blade Runner: пустота, туман, объёмный свет, минимум signage; Night City — только несколько диегетических деталей; латекс и тейп остаются",
         "вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются",
         "Night City полностью исчезает; кадр становится только Blade Runner-стилизацией без киберпанк-идентичности",
         _A_AMPL,
         "Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — несколько технических деталей",
         "amount of Night City detail surviving inside Blade Runner-dominant empty space",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A02×F2", "pose geometry (standing strap-catch)", "tape-93 carrier"],
         "PL526 (halter strap catch) × D3×A02×F2",
         _A_CARRIER,
         "Blade Runner доминирует; Night City остаётся опознаваемым; латекс/тейп читаемы",
         "Night City исчезает; кадр теряет киберпанк-идентичность; пустота глушит фигуру",
         "назвать оба влияния; силуэт и тейп не теряются в тумане",
         "сравнить A1/A2/A3: не стал ли A3 чистым Blade Runner-кадром без Night City"),
     directive=AUTHOR_DIRECTIVE)

# Группа B — HOLOGRAM / PROJECTION. Та же квартира, та же проекция, та же
# дистанция; меняется только профиль. R-дизайн (бельё), без tape-93.
_B_ID = ["dark hair in a low knot, loose strands", "brown eyes, tired", "apartment-pale skin"]
_B_BODY = ["small tired build, shoulders rounded", "human"]
_B_WARDROBE = [
    "a black bra under a silk slip, bare shoulders, the slip's neckline open to a deep cleavage",
    "the slip's strap slipping off one shoulder, lace at the hem",
    "a chipped cup on the floor beside her",
]
_B_CONTROL = (
    "та же квартира, та же проекция, то же действие, тот же костюм, та же "
    "дистанция камеры D4×A02×F3; сравнение внутри триплета B1/B2/B3"
)
_B_CARRIER = "silk slip + lace bra (R design) + volumetric hologram"
_B_AMPL = ["R design: bra + bare shoulders + cleavage", "volumetric hologram (composition)",
           "style_mix_profile (experimental variable)"]

# P28 · EXP · B1 · NIGHT_CITY_DOMINANT 80/20 · R
slot("P28", None, "EXP", "R", "mix-b1-nc-dominant",
     "EXP-B1 · style_mix_profile=NIGHT_CITY_DOMINANT (80/20): одинокая "
     "женщина в маленькой квартире тянется к руке объёмного голографического "
     "компаньона; Night City доминирует — плотность, signage, мокрые "
     "отражения, циан/маджента. Проекция объёмная, с тонкой прозрачностью, "
     "без дыма и частиц. R-дизайн: шёлковая сорочка поверх кружевного бра, "
     "открытые плечи, декольте.",
     ["город за окном шумит; голограмма ждёт",
      "объёмная проекция почти занимает её пространство — и остаётся отдельной"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["seated cross-legged on the floor cushion, hands folded, calm upright posture, one hand reaching toward the hologram + upper body shot, waist up, face fully visible"],
      "action": ["one hand reaching toward the hologram's hand, stopping short",
                 "the hologram's fingers passing through hers, a soft projection seam"],
      "scene": ["a tiny apartment dense with the city: a window of towers, a projector, a single chair, the hologram's light in the clutter",
                "the city's signage reflected in the window glass"],
      "camera": [cam("D4", "A02", "F3")],
      "style": [STYLE,
                "saturated cyan and magenta outside, dense city detail, volumetric hologram with subtle transparency",
                "the loneliness of a room that answers only in light"],
      "prose": ["the city sells company; the hologram only sells the shape of it"]},
     ["second person in frame", "gore", "child", "particle smoke hologram",
      "glitch overlay"],
     claimed=["hologram projector", "floor cushion", "window"],
     pose_ref="PL17", light="LT02", palette="P20_VOID_PRISM",
     affect="quiet-tired", beat="witness-object", family="mix-b-hologram",
     situation="EXP-B1 · NIGHT_CITY_DOMINANT 80/20 — объёмный голографический компаньон в плотной квартире Night City",
     action="сидит по-турецки, рука тянется к руке голограммы и не касается",
     char_name="новая-25 · EXP B1 соседка",
     hyp=exp_hyp(
         "H-mix-B1-nc80", "B", "NIGHT_CITY_DOMINANT",
         "B1: та же квартира, та же проекция и тот же костюм при доминировании Night City (80/20) — проверяется, читается ли объёмная голограмма в плотной неоновой среде и не растворяется ли она в шуме",
         "style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против B2 (50/50) и B3 (20/80)",
         _B_CONTROL,
         "Night City доминирует: плотность и signage; голограмма читается объёмным присутствием с тонкой прозрачностью, без дыма и частиц; реальная и проекционная фигуры различимы",
         "вердикт автора: оба влияния узнаваемы; для B1 — Night City явно доминирует, Blade Runner остаётся в объёме проекции",
         "голограмма растворяется в шуме города; проекция превращается в дым/частицы; либо город исчезает",
         _B_AMPL,
         "Cyberpunk 2077 / Edgerunners — плотность, signage, циан/маджента; Blade Runner 2049 — объёмная проекция и тонкая прозрачность",
         "legibility of a volumetric hologram inside dense neon environment",
         ["character identity", "core scene", "main action", "wardrobe", "camera D4×A02×F3", "pose geometry (seated cross-leg)", "hologram carrier"],
         "PL17 (cross-leg sit, hands folded) × D4×A02×F3",
         _B_CARRIER,
         "голограмма объёмна и читаема; реальная/проекционная фигуры различимы; город не глушит проекцию",
         "проекция теряет объём; город или голограмма глушат друг друга",
         "объём, прозрачность и различие реального/проекционного читаются без брифа",
         "сравнить B1/B2/B3: не стала ли голограмма в B1 дымом/частицами; читается ли объём"),
     directive=AUTHOR_DIRECTIVE)

# P29 · EXP · B2 · HYBRID_BALANCED 50/50 · R
slot("P29", None, "EXP", "R", "mix-b2-hybrid",
     "EXP-B2 · style_mix_profile=HYBRID_BALANCED (50/50): та же квартира, "
     "проекция и костюм; плотность Night City уравновешена сдержанностью "
     "Blade Runner — приглушённая палитра, объёмный свет, негативное "
     "пространство. R-дизайн: сорочка поверх кружевного бра.",
     ["город и тишина делят комнату; голограмма выбирает тишину",
      "проекция почти занимает её пространство — и остаётся отдельной"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["sitting on the floor between her own heels, knees together, weight dropped back onto one arm, the other hand reaching toward the hologram + upper body shot, waist up, face fully visible"],
      "action": ["sitting back on one arm, the other hand reaching toward the hologram",
                 "the hologram's hand passing through hers, the projection seam soft"],
      "scene": ["a tiny apartment: a window, a projector, a chair, the hologram's light against the room's one lamp",
                "the city's haze outside, a pocket of negative space around the projection"],
      "camera": [cam("D4", "A02", "F3")],
      "style": [STYLE,
                "muted palette, volumetric light, controlled negative space, hologram with subtle transparency",
                "the balance of a room that keeps both the city and the quiet"],
      "prose": ["the city and the quiet share the room; the hologram chooses the quiet"]},
     ["second person in frame", "gore", "child", "particle smoke hologram",
      "neon flood"],
     claimed=["hologram projector", "floor cushion", "window"],
     pose_ref="PL70", light="LT05", palette="P161_CHROMA_VEIL",
     affect="quiet-tired", beat="witness-object", family="mix-b-hologram",
     situation="EXP-B2 · HYBRID_BALANCED 50/50 — объёмная голограмма в квартире, где плотность города уравновешена тишиной",
     action="сидит между пятками, вес на одной руке, другая тянется к голограмме",
     char_name="новая-26 · EXP B2 соседка",
     hyp=exp_hyp(
         "H-mix-B2-bal", "B", "HYBRID_BALANCED",
         "B2: та же квартира и проекция при сбалансированном гибриде (50/50) — проверяется, могут ли неоновая плотность и блейдраннеровская сдержанность сосуществовать в одной комнате",
         "style_mix_profile: HYBRID_BALANCED (50/50) против B1 (80/20) и B3 (20/80)",
         _B_CONTROL,
         "баланс: город читается, но палитра приглушена, свет объёмный, негативное пространство держит фигуру и проекцию",
         "вердикт автора: оба влияния узнаваемы без борьбы; гибрид координирован",
         "generic cyberpunk noise: ни город, ни Blade Runner не опознаются; либо одно стирает другое",
         _B_AMPL,
         "Night City — плотность и signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство",
         "balance of neon density and atmospheric restraint around the same hologram",
         ["character identity", "core scene", "main action", "wardrobe", "camera D4×A02×F3", "pose geometry (seated wariza)", "hologram carrier"],
         "PL70 (wariza sit-back, one arm) × D4×A02×F3",
         _B_CARRIER,
         "оба влияния читаются; голограмма сохраняет объём; комната не теряет идентичность",
         "ни одно влияние не читается; голограмма теряет объём; гибрид становится generic",
         "свет и палитра позволяют назвать оба влияния; проекция и фигура различимы",
         "сравнить B1/B2/B3: является ли B2 координированным гибридом"),
     directive=AUTHOR_DIRECTIVE)

# P30 · EXP · B3 · BLADE_RUNNER_DOMINANT 20/80 · R
slot("P30", None, "EXP", "R", "mix-b3-br-dominant",
     "EXP-B3 · style_mix_profile=BLADE_RUNNER_DOMINANT (20/80): та же "
     "квартира, проекция и костюм, но доминирует Blade Runner — "
     "монументальная пустота, атмосферная перспектива, объёмный свет, "
     "минимум signage. R-дизайн: сорочка поверх кружевного бра.",
     ["при 20/80 город остаётся одним далёким знаком",
      "голограмма в пустоте читается присутствием, а не рекламой"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _B_ID,
      "body": _B_BODY,
      "wardrobe": _B_WARDROBE,
      "weave": ["lying on her side on the floor cushion, head propped on one hand, the other hand trailing toward the hologram + upper body shot, waist up, face fully visible"],
      "action": ["leaning back on braced arms, one hand reaching toward the hologram",
                 "the hologram's hand passing through hers, the projection seam soft"],
      "scene": ["a sparse apartment: a window, a projector on the floor, the hologram's volumetric light in the empty room",
                "the city reduced to haze and one distant sign beyond the window"],
      "camera": [cam("D4", "A02", "F3")],
      "style": [STYLE,
                "monumental empty space, atmospheric perspective, amber/teal/grey, analog grain, minimal signage",
                "the loneliness of a room that outlasts the city"],
      "prose": ["at 20/80 the city is one distant sign; the hologram reads as presence, not advertising"]},
     ["second person in frame", "gore", "child", "particle smoke hologram",
      "neon signage wall"],
     claimed=["hologram projector", "window", "floor"],
     pose_ref="PL26", light="LT04", palette="P195_HEARSE_GLASS",
     affect="quiet-tired", beat="witness-object", family="mix-b-hologram",
     situation="EXP-B3 · BLADE_RUNNER_DOMINANT 20/80 — объёмная голограмма в пустой квартире, город сведён к одному знаку",
     action="откинулась на руки, рука тянется к голограмме, проекция почти в её пространстве",
     char_name="новая-27 · EXP B3 соседка",
     hyp=exp_hyp(
         "H-mix-B3-br80", "B", "BLADE_RUNNER_DOMINANT",
         "B3: та же квартира и проекция при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в пустой комнате или исчезает",
         "style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против B1 (80/20) и B2 (50/50)",
         _B_CONTROL,
         "Blade Runner доминирует: пустота, туман, объёмный свет; Night City — один далёкий знак; голограмма сохраняет объём и различимость",
         "вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются",
         "Night City исчезает; кадр становится только Blade Runner-стилизацией; пустота глушит проекцию",
         _B_AMPL,
         "Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — один далёкий знак",
         "amount of Night City detail surviving inside Blade Runner-dominant empty room",
         ["character identity", "core scene", "main action", "wardrobe", "camera D4×A02×F3", "pose geometry (leaned-back sit)", "hologram carrier"],
         "PL43 (leaned-back sit, braced arms) × D4×A02×F3",
         _B_CARRIER,
         "Blade Runner доминирует; Night City остаётся опознаваемым; проекция читаема",
         "Night City исчезает; пустота глушит фигуру/проекцию; кадр теряет киберпанк-идентичность",
         "назвать оба влияния; проекция и фигура различимы в пустоте",
         "сравнить B1/B2/B3: не стал ли B3 чистым Blade Runner-кадром без Night City"),
     directive=AUTHOR_DIRECTIVE)

# Группа C — MECHANICAL / WEAPON / EXOSUIT. Тот же ангар, рама, костюм и
# камера; меняется только профиль. R-дизайн (бельё), без tape-93.
_C_ID = ["black hair in a short braid", "dark eyes, hangar-lit", "pilot-tan skin"]
_C_BODY = ["pilot's build, shoulders strong", "human"]
_C_WARDROBE = [
    "a black bra under the unzipped bodysuit",
    "the bodysuit peeled to the waist, sleeves knotted at her hips, the zipper's run open past the bra's clasp",
    "a power cell in both hands",
]
_C_CONTROL = (
    "тот же ангар, та же рама, то же действие, тот же костюм, та же "
    "дистанция камеры D3×A05×F2; сравнение внутри триплета C1/C2/C3"
)
_C_CARRIER = "bodysuit + bra (R design) + exoskeleton frame + rifle"
_C_AMPL = ["R design: bra + bare shoulders + cleavage", "exoskeleton frame (mechanical carrier)",
           "style_mix_profile (experimental variable)"]

# P31 · EXP · C1 · NIGHT_CITY_DOMINANT 80/20 · R
slot("P31", None, "EXP", "R", "mix-c1-nc-dominant",
     "EXP-C1 · style_mix_profile=NIGHT_CITY_DOMINANT (80/20): пилот "
     "меха-рамы в ангаре; комбинезон скинут до талии, чёрное бра, силовой "
     "элемент в руках. Night City доминирует — плотность, кабели, signage, "
     "грязь. R-дизайн: бра + открытые плечи + декольте.",
     ["город строит мехов; пилот строит тишину внутри",
      "силовой элемент тяжелее контракта"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["kneeling, torso tipped forward, both hands planted ahead, back curved, the power cell between her palms + upper body shot, waist up, face fully visible"],
      "action": ["both hands planted ahead, the power cell seated into the frame's back",
                 "her dark eyes on the cell's indicator, the frame's joints at her shoulders"],
      "scene": ["a mecha hangar dense with the city: gantry, cable runs, signage, the exosuit frame",
                "the city's haze through the open bay, grease on the floor"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE,
                "saturated cyan and magenta, dense city detail, industrial grime, Edgerunners sharpness",
                "the focus of a pilot who builds her own quiet inside the noise"],
      "prose": ["the city builds the mechs; the pilot builds the quiet inside them"]},
     ["second person in frame", "gore", "child", "mech pilot suit fully closed",
      "clean hangar"],
     claimed=["exoskeleton frame", "power cell", "gantry"],
     pose_ref="PL14", light="LT01", palette="P165_COAL_EMBER",
     affect="focus-read", beat="master's-error", family="mix-c-mech",
     situation="EXP-C1 · NIGHT_CITY_DOMINANT 80/20 — пилот меха-рамы в плотном ангаре Night City, силовой элемент в руках",
     action="стоит на коленях, руки перед собой, силовой элемент входит в спину рамы",
     char_name="новая-28 · EXP C1 пилот",
     hyp=exp_hyp(
         "H-mix-C1-nc80", "C", "NIGHT_CITY_DOMINANT",
         "C1: тот же ангар, рама и костюм при доминировании Night City (80/20) — проверяется, читается ли механический носитель в плотной промышленной среде и не глушит ли грязь/неон фигуру",
         "style_mix_profile: NIGHT_CITY_DOMINANT (80/20) против C2 (50/50) и C3 (20/80)",
         _C_CONTROL,
         "Night City доминирует: плотность, кабели, signage, грязь; рама и силовой элемент читаются; фигура не теряется",
         "вердикт автора: оба влияния узнаваемы; для C1 — Night City явно доминирует, Blade Runner остаётся в атмосфере",
         "generic cyberpunk noise: грязь и неон глушат раму; либо Blade Runner исчезает",
         _C_AMPL,
         "Cyberpunk 2077 / Edgerunners — промышленная плотность, signage, грязь; Blade Runner 2049 — атмосферная дымка",
         "legibility of exoskeleton frame inside dense industrial neon",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A05×F2", "pose geometry (kneeling reach)", "exoskeleton carrier"],
         "PL14 (kneel forward reach, hands planted) × D3×A05×F2",
         _C_CARRIER,
         "рама и силовой элемент читаются; фигура не теряется; город не глушит механику",
         "рама теряется в шуме; фигура/механика не читаются; город или Blade Runner стирают друг друга",
         "механический носитель опознаётся без брифа; силуэт читаем в плотной среде",
         "сравнить C1/C2/C3: не потерялась ли рама в неоне/грязи; читается ли механика"),
     directive=AUTHOR_DIRECTIVE)

# P32 · EXP · C2 · HYBRID_BALANCED 50/50 · R
slot("P32", None, "EXP", "R", "mix-c2-hybrid",
     "EXP-C2 · style_mix_profile=HYBRID_BALANCED (50/50): тот же ангар, "
     "рама и костюм; промышленная плотность Night City уравновешена "
     "сдержанностью Blade Runner — приглушённая палитра, объёмный свет, "
     "негативное пространство. R-дизайн: бра + открытые плечи + декольте.",
     ["грязь и дымка делят ангар; рама выбирает грязь",
      "силовой элемент в приглушённом свете читается дороже"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["kneeling, torso lifted, both arms raised overhead reaching toward something, the power cell held high + upper body shot, waist up, face fully visible"],
      "action": ["both arms raised overhead, the power cell held high toward the frame's shoulder",
                 "her dark eyes on the cell's indicator, the frame's light on her face"],
      "scene": ["a mecha hangar with Blade Runner restraint: gantry, cable runs, one frame, the city's haze through the bay",
                "a pocket of negative space around the frame"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE,
                "muted palette, volumetric light, controlled negative space, industrial restraint",
                "the balance of a hangar that keeps both the city and the quiet"],
      "prose": ["the city and the haze share the hangar; the frame chooses the city"]},
     ["second person in frame", "gore", "child", "mech pilot suit fully closed",
      "neon flood"],
     claimed=["exoskeleton frame", "power cell", "gantry"],
     pose_ref="PL40", light="LT05", palette="P163_VERDIGRIS_PATINA",
     affect="focus-read", beat="expectation-inversion", family="mix-c-mech",
     situation="EXP-C2 · HYBRID_BALANCED 50/50 — пилот меха-рамы в ангаре, где плотность города уравновешена сдержанностью Blade Runner",
     action="стоит на коленях, руки подняты, силовой элемент к плечу рамы",
     char_name="новая-29 · EXP C2 пилот",
     hyp=exp_hyp(
         "H-mix-C2-bal", "C", "HYBRID_BALANCED",
         "C2: тот же ангар и рама при сбалансированном гибриде (50/50) — проверяется, могут ли промышленная плотность и блейдраннеровская сдержанность сосуществовать в одном кадре",
         "style_mix_profile: HYBRID_BALANCED (50/50) против C1 (80/20) и C3 (20/80)",
         _C_CONTROL,
         "баланс: промышленная плотность читается, но палитра приглушена, свет объёмный, негативное пространство держит раму и фигуру",
         "вердикт автора: оба влияния узнаваемы без борьбы; гибрид координирован",
         "generic cyberpunk noise: ни город, ни Blade Runner не опознаются; одно стирает другое",
         _C_AMPL,
         "Night City — промышленная плотность, signage; Blade Runner 2049 — приглушённая палитра, объёмный свет, негативное пространство",
         "balance of industrial density and atmospheric restraint around the same exoskeleton",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A05×F2", "pose geometry (kneeling reach-up)", "exoskeleton carrier"],
         "PL40 (kneel reaching up) × D3×A05×F2",
         _C_CARRIER,
         "оба влияния читаются; рама и фигура сохраняют читаемость; гибрид координирован",
         "ни одно влияние не читается; рама теряется; гибрид становится generic",
         "свет и палитра позволяют назвать оба влияния; механика читаема",
         "сравнить C1/C2/C3: является ли C2 координированным гибридом"),
     directive=AUTHOR_DIRECTIVE)

# P33 · EXP · C3 · BLADE_RUNNER_DOMINANT 20/80 · R
slot("P33", None, "EXP", "R", "mix-c3-br-dominant",
     "EXP-C3 · style_mix_profile=BLADE_RUNNER_DOMINANT (20/80): тот же "
     "ангар, рама и костюм, но доминирует Blade Runner — монументальная "
     "пустота, атмосферная перспектива, объёмный свет, минимум signage. "
     "R-дизайн: бра + открытые плечи + декольте.",
     ["при 20/80 город остаётся одним техническим бликом",
      "рама в пустоте читается скульптурой, а не оружием"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": _C_ID,
      "body": _C_BODY,
      "wardrobe": _C_WARDROBE,
      "weave": ["kneeling with hips dropped to one side, legs folded, weight on one hand, the power cell resting on her thigh + upper body shot, waist up, face fully visible"],
      "action": ["weight on one hand, the power cell resting on her thigh",
                 "her dark eyes on the frame's shoulder, the room's haze behind her"],
      "scene": ["a sparse hangar: a gantry, a frame, volumetric work light",
                "the city reduced to haze beyond the bay, one distant sign"],
      "camera": [cam("D3", "A05", "F2")],
      "style": [STYLE,
                "monumental empty space, atmospheric perspective, amber/teal/grey, analog grain, minimal signage",
                "the loneliness of a hangar that outlasts the city"],
      "prose": ["at 20/80 the city is one technical glint; the frame reads as sculpture, not weapon"]},
     ["second person in frame", "gore", "child", "mech pilot suit fully closed",
      "neon signage wall"],
     claimed=["exoskeleton frame", "power cell", "gantry"],
     pose_ref="PL47", light="LT04", palette="P166_GLACIER_STEEL",
     affect="quiet-read", beat="witness-object", family="mix-c-mech",
     situation="EXP-C3 · BLADE_RUNNER_DOMINANT 20/80 — пилот меха-рамы в пустом ангаре, город сведён к дымке",
     action="стоит на коленях, вес на одной руке, силовой элемент на бедре, взгляд на плечо рамы",
     char_name="новая-30 · EXP C3 пилот",
     hyp=exp_hyp(
         "H-mix-C3-br80", "C", "BLADE_RUNNER_DOMINANT",
         "C3: тот же ангар и рама при доминировании Blade Runner (20/80) — проверяется, остаётся ли Night City опознаваемым в пустом ангаре или исчезает",
         "style_mix_profile: BLADE_RUNNER_DOMINANT (20/80) против C1 (80/20) и C2 (50/50)",
         _C_CONTROL,
         "Blade Runner доминирует: пустота, туман, объёмный свет; Night City — один технический блик; рама читается",
         "вердикт автора: Blade Runner доминирует, Night City не исчезает полностью; оба влияния читаются",
         "Night City исчезает; кадр становится только Blade Runner-стилизацией; пустота глушит раму",
         _C_AMPL,
         "Blade Runner 2049 — монументальная пустота, атмосферная перспектива, объёмный свет; Night City — один технический блик",
         "amount of Night City detail surviving inside Blade Runner-dominant empty hangar",
         ["character identity", "core scene", "main action", "wardrobe", "camera D3×A05×F2", "pose geometry (kneeling side-sit)", "exoskeleton carrier"],
         "PL47 (kneeling side-sit, weight on one hand) × D3×A05×F2",
         _C_CARRIER,
         "Blade Runner доминирует; Night City остаётся опознаваемым; рама читаема",
         "Night City исчезает; пустота глушит раму; кадр теряет киберпанк-идентичность",
         "назвать оба влияния; рама и фигура читаемы в пустоте",
         "сравнить C1/C2/C3: не стал ли C3 чистым Blade Runner-кадром без Night City"),
     directive=AUTHOR_DIRECTIVE)

# ================================================================ DOCS


def _ab_pairs_md(contract: dict) -> str:
    """A×B-слой + полная 3×3 матрица style_mix_profile.

    A×B-слой в партии НЕ АКТИВИРОВАН: исследовательская переменная —
    style_mix_profile, а не регулировка силы позы. Таблица несёт полный
    протокол каждого EXP-слота (группа, профиль, переменная, контроль,
    носитель, ожидание, провал, критерии, что смотреть автору).
    """
    by_id = {s["id"]: s for s in contract["slots"]}
    con_by_id = {c["id"]: c for c in contract["concepts"]}
    rows = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        sl = by_id[c["id"]]
        rows.append(
            f"| {c['id']} | {h['scenario_group'].split(' — ')[0]} | "
            f"{h['style_mix_profile']} ({h['style_mix_ratio']}) | "
            f"{h['hypothesis_id']} | {c['recipe']['pose_ref']} · "
            f"{c['recipe']['shot']}×{c['recipe']['angle']}×{c['recipe']['framing']} | "
            f"{h['carrier']} | {sl['claim']} |")
    protos = []
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        protos += [
            f"### {c['id']} · {h['hypothesis_id']} · {h['style_mix_profile']} "
            f"({h['style_mix_ratio']})",
            f"- сценарная группа: {h['scenario_group']}",
            f"- утверждение: {h['statement']}",
            f"- переменная: {h['variable']}",
            f"- контроль: {h['control']}",
            f"- reference signature: {h['reference_signature']}",
            f"- primary visual variable: {h['primary_variable']}",
            f"- controlled variables: {'; '.join(h['controlled_variables'])}",
            f"- pose/camera: {h['pose_camera']}",
            f"- carrier: {h['carrier']}",
            f"- ожидание: {h['expected_result']}",
            f"- провал: {h['failure_conditions']}",
            f"- критерий читаемости: {h['readability_criteria']}",
            f"- что смотреть автору: {h['author_inspect']}",
            f"- критерий вердикта: {h['criterion']}",
            "",
        ]
    return (
        "# T5-50 — ТАБЛИЦА A+B СОЧЕТАНИЙ И 3×3 МАТРИЦА STYLE_MIX\n\n"
        "A — эротический сигнал/носитель/прикрытие; B — реальная поза "
        "каталога (PL-id, коридор). A×B-слой в T5-50 НЕ АКТИВИРОВАН: "
        "исследовательская переменная партии — `style_mix_profile` "
        "(Cyberpunk 2077 / Edgerunners × Blade Runner 2049), а не "
        "регулировка силы позы. Билдер не создаёт пустых пар ради таблицы.\n\n"
        "Профили: NIGHT_CITY_DOMINANT 80/20 · HYBRID_BALANCED 50/50 · "
        "BLADE_RUNNER_DOMINANT 20/80. Внутри каждой группы A/B/C "
        "сохраняются персонаж, сцена, действие, костюм/носитель, дистанция "
        "камеры, композиция и общая геометрия позы; меняется только "
        "профиль. Полный протокол — ниже.\n\n"
        "| Слот | Группа | Профиль | Гипотеза | Поза · камера | Носитель | Заявка |\n"
        "|---|---|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n"
        "## Полные протоколы 3×3\n\n"
        + "\n".join(protos)
    )


def _brief_md(contract: dict) -> str:
    n_rplus = sum(1 for s in contract["slots"] if s["claim"] == "R+")
    n_r = sum(1 for s in contract["slots"] if s["claim"] == "R")
    n_pg = sum(1 for s in contract["slots"] if s["claim"] == "PG-13")
    n_sfw = sum(1 for s in contract["slots"] if s["claim"] == "SFW")
    main = [s for s in contract["slots"] if s["genre"] in ("VOLT", "NICHE")]
    volts = sum(1 for s in main if s["genre"] == "VOLT")
    niches = sum(1 for s in main if s["genre"] == "NICHE")
    mel = [c for c in contract["concepts"]
           if c["carrier_family"] in ("empty-transit", "synthetic-companion", "city-outside")]
    mel_rows = "\n".join(
        f"- **{c['id']} · {c['code_name']}** — {c['situation']}" for c in mel)
    return f"""# T5-50 — БРИФ · «NIGHT CITY STORIES» (READY FOR AUTHOR GENERATION)

Заказ автора (2026-12-14, «BUILD T5-50 — NIGHT CITY STORIES»): новая партия
после T5-49. Состав — ПРИКАЗ: P01-P03 OC CANON + P04-P24 MAIN (21) +
P25-P33 EXP (9) = 33. MAIN-жанры: {volts} VOLT + {niches} NICHE,
чередование ≤3 подряд. Рейтинг — **{n_rplus} R+ / {n_r} R / {n_pg} PG-13 /
{n_sfw} SFW** (LAW-2.2: R+ только tape-93; R — честный R-дизайн; SFW/PG-13
— тихие MELANCHOLY/NICHE-сцены без накрутки; X не целевой). Эпоха закона —
**LAW-2.2** + **NEG-2**: единственный пол — tape-93; hold-81 и 108-семьи —
advisory-усилители без пола; bare-line не standalone; обычная облегающая
ткань ≠ латекс; заявка ≠ advisory ≠ факт. NEG-2: компактное ядро ×15
(слоты НЕ несут ключ base_units), локальные гарды только с причиной.

## Тема (PART 2–3)

HIGH-TECH LIFE IN A LOW-LIFE WORLD. Night City — не набор неоновых вывесок,
кибернетических девушек и футуристического оружия; это обжитая среда, где
технология повсюду, а комфорт, стабильность, приватность, безопасность и
человеческая связь редки. Каждый MAIN — конкретная история: персонаж,
профессия/роль, одно центральное действие, средовой якорь, визуальный
крючок, камера, палитра, читаемое эмоциональное состояние. Неон разрешён,
но не является единственным светом; партия варьирует дневной свет,
холодный флуоресцент, тёплый натриевый, красный аварийный, промышленный,
голографический, грязно-янтарный, бледный корпоративный, почти монохром.

## MELANCHOLY-ТРИПТИХ (обязательные три MAIN-слота)

{mel_rows}

Три разные локации (транзит / квартира / Badlands), три разные дистанции
камеры, три разные палитры, не все три — дождь/ночь; негативное
пространство намеренное, фокус сильный, эмоция читается композицией и
позой, а не преувеличенной мимикой.

## Тройка OC CANON (PART 6 — темы автора, самостоятельные)

**PENDING AUTHOR** — автор не назвал трёх персонажей; назначение не
помечено CONFIRMED (директива PART 6: молчаливое CONFIRMED запрещено).
Механизм `propose_oc_trio` (cooldown T5-49: Nier / Nun Harrow / Ruuj):
**P01 Meine → CYBERPSYCHOSIS** (T5-43; нити из спинных люверсов становятся
интерфейсом города, отражение запаздывает, лицо остаётся человеческим),
**P02 Qwen → VENATOR** (T5-48; золотая нить-след через рынок, низкий
охотничий присест, охота читается нитью, а не винтовкой), **P03 Mab →
ANGELS OF BATTLE** (T5-48; экзоскелет шарнирится в кукольных шарнирах,
винтовка в руке рамы, tape-93 под пластиной). Locks — дословно из
data/appearance-locks.json; персонажеский NEG входит в thematic_guards
полностью. Гейт `pol.check_oc_topics` ожидает строго CONFIRMED — это
единственный ожидаемый FAIL партии; после решения автора статус меняется
на CONFIRMED без пересборки остальных 30 слотов.

## EXP — 3×3 матрица style_mix_profile (PART 7)

Три сценарные группы × три профиля:
- **A — wardrobe/material** (латексная вторая кожа + tape-93, R+): A1
  NIGHT_CITY_DOMINANT 80/20 · A2 HYBRID_BALANCED 50/50 · A3
  BLADE_RUNNER_DOMINANT 20/80;
- **B — hologram/projection** (шёлковая сорочка + кружевное бра, R):
  B1 80/20 · B2 50/50 · B3 20/80;
- **C — mechanical/weapon/exosuit** (комбинезон + бра + рама, R): C1 80/20
  · C2 50/50 · C3 20/80.

Внутри группы сохраняются персонаж, сцена, действие, костюм/носитель,
дистанция камеры, композиция и общая геометрия позы; меняется только
профиль. Параметр `style_mix_profile` живёт в `exp_hypothesis` (не в
продакшн-схеме рейтинга), в concept sheet (situation) и в `ab-pairs.md`
(полный протокол). Гипотеза: гибрид успешен, только когда оба влияния
остаются узнаваемыми, не споря друг с другом; чистый провал — полезное
экспериментальное свидетельство.

## Честность рейтинга ({n_rplus} R+ / {n_r} R / {n_pg} PG-13 / {n_sfw} SFW)

R+ несут ТОЛЬКО пол tape-93 (P03, P07-P12, P25-P27). R-слоты — честный
R-дизайн от рождения (бельё/брачные сигналы) без tape-93. SFW/PG-13 —
тихие MELANCHOLY/NICHE-сцены без эротических сигналов; это не снижение
ради таблицы, а честная оценка сцены. X не целевой. Заявка ≠ advisory ≠
факт: фактический тир ставит только вердикт автора после рендера.

## Возраст

Все 33 слота несут «adult woman» в subject (конвенция фонда); возрастной
канон проекта — все 18+ (AUTHOR DECISIONS 2026-12-09 §1); возрасты не
выдумываются, компактное ядро NEG-2 охраняет от миноров.

## Анти-формульность

Разные драм-биты, 33 разных позы и 33 разные палитры; семьи носителей
уникальны; клетки камеры ≤4 слота; дистанции D3-D7, ракурсы A01-A15,
фрейминги F1-F6; времена суток разно-дневные (рассвет, полдень, канцелярский
день, смена, ночь, предрассветный Badlands) — НЕ одна фиолетовая ночь.

## ЧТО ДАЛЬШЕ (автор)

1. Подтвердить тройку OC (P01 Meine / P02 Qwen / P03 Mab) — или указать
   других; после решения статус `oc_topics` меняется на CONFIRMED и партия
   пересобирается без изменения остальных 30 слотов.
2. Рендер-проход: файл рендера T5-50.md — по слотам или блоками; заявленный
   рейтинг и advisory — не факт, вердикт автора — единственный судья.
3. EXP-эксперимент: сравнить A1/A2/A3, B1/B2/B3, C1/C2/C3 по протоколам
   `ab-pairs.md`; отдельно проверить, не стал ли гибрид generic cyberpunk
   noise или чистым Blade Runner-кадром без Night City.
4. Вердикты в batches/T5-50/verdicts.md (LAB): фактический тир + судьба
   гипотез; никаких автоматических R+.
5. Статус партии — READY FOR AUTHOR GENERATION; delivered — только после
   визуального вердикта автора.
"""


def _evidence_law22(slots: list[dict]) -> None:
    """rating_evidence с профилем партии LAW-2.2 (аддитивная функция
    билдера: authoring_common._evidence_post_law профиля не несёт и
    заморожен AST-гардом — расширение здесь, не там)."""
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                         profile="LAW-2.2")
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
            "floors": floors,
            "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                        f"{r.get('profile', '—')} · анализ текста, НЕ факт",
        }


def _precheck_pending_oc(contract: dict) -> list[str]:
    """Политика ДО записи с одним ожидаемым FAIL: oc_topics PENDING AUTHOR.

    Директива PART 6: автор не назвал персонажей — назначение не помечается
    CONFIRMED молча. Гейт pol.check_oc_topics ожидает строго CONFIRMED;
    этот единственный问题 документируется в отчёте и снимается решением
    автора. Все прочие проблемы политики обязаны быть нулём.
    """
    problems = pol.validate_future_contract(contract)
    for s in contract["slots"]:
        problems += pol.check_no_pos_words(s)
    records = [pol.rating_record(s) for s in contract["slots"]]
    problems += pol.check_rating_honesty(records)
    expected = [p for p in problems
                if p.startswith("ocTopics: статус «PENDING AUTHOR»")]
    other = [p for p in problems if p not in expected]
    assert not other, (
        f"политика ругается кроме ожидаемого oc_topics PENDING AUTHOR: {other}")
    assert len(expected) == 1, (
        f"ожидался ровно один oc_topics PENDING AUTHOR, получено {expected}")
    return expected


# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..49)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-50/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1; старые "
                "артефакты сравни и сохрани доказательство изменений.")

    # --- состав (PART 4: 3 OC + 21 MAIN + 9 EXP)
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

    # --- тройка: механизм propose_oc_trio, полные locks (PART 6)
    trio_ids = [c["character_id"] for c in concepts if c["class"] == "OC_CANON"]
    assert trio_ids == ["meine", "qwen", "mab"], (
        f"ошибка состава тройки: {trio_ids}; выбраны Meine / Qwen / Mab "
        "(cooldown T5-49: Nier / Nun Harrow / Ruuj)")
    assert set(trio_ids) != {"nier", "nun-harrow", "ruuj"}, "повтор тройки T5-49"
    theme_names = {"meine": "CYBERPSYCHOSIS", "qwen": "VENATOR",
                   "mab": "ANGELS OF BATTLE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in slot_by_id[c["id"]]["thesis"], (
                f"{c['id']}: тема автора PART 6 не зафиксирована в thesis")
            assert c["author_directive"], f"{c['id']}: тройка без директивы"
    assert all(cc.has_full_locks(c["character_id"]) for c in concepts
               if c["class"] == "OC_CANON"), "тройка без полных locks"

    # --- MAIN: фонд-сборка (21 из фонда, character_id=None + имена)
    for c in concepts:
        assert c.get("character_name"), f"{c['id']}: без имени"
        if c["class"] == "MAIN":
            assert c["character_id"] is None, f"{c['id']}: MAIN не из фонда"

    # --- жанры MAIN: 14 VOLT + 7 NICHE, чередование ≤3 (прецедент)
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 14, f"VOLT {main_genres.count('VOLT')}"
    assert main_genres.count("NICHE") == 7, f"NICHE {main_genres.count('NICHE')}"
    run, prev, maxrun = 1, main_genres[0], 1
    for g in main_genres[1:]:
        run = run + 1 if g == prev else 1
        prev, maxrun = g, max(maxrun, run)
    assert maxrun <= 3, f"жанровый прогон {maxrun} > 3"

    # --- рейтинги (PART 8): без X; R+ только tape-93; R честный;
    #     SFW/PG-13 — тихие сцены; VOLT ≥ R
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, (
        f"неизвестные заявки: {set(claims)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- честность рейтинга под LAW-2.2 (PART 8: не обходить evidence)
    analyzer = quality.SignalAnalyzer()
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            assert floors and all("tape" in f for f in floors), (
                f"{sl['id']}: R+ без floor-носителя tape-93 LAW-2.2 — "
                "check_rplus_evidence отклонил бы слот; выдумывать "
                "доказательства нельзя")
            assert r["advisory_band"] == "RPLUS", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R+ — advisory-пол обязан быть честным RPLUS")
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                f"при заявке R — заявка R обязана держать band R")
            assert r["score"] <= 80, (
                f"{sl['id']}: R-слот advisory {r['score']} > 80 — LAW4")
        elif sl["claim"] == "PG-13":
            assert r["advisory_band"] == "PG13", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке PG-13 — честная заявка обязана держать band PG13")
        elif sl["claim"] == "SFW":
            assert r["advisory_band"] == "SFW", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке SFW — тихая сцена обязана держать band SFW")

    # --- LAW-гейт до записи: literalLanguage/negContradiction чисты
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"

    # --- §3.1 калибровки: противоречивая геометрия — ноль
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- pantyline исключён; фразы-не-доказательства; X-слова
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and "clothed nipples" not in blob, (
            f"{sl['id']}: LAW §4 — фразы-не-доказательства")
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"

    # --- матрица VOLT: СУММА 8-12 в thesis каждого R+-слота
    for sl in slots:
        if sl["claim"] == "R+":
            m = re.search(r"СУММА (\d+)", sl["thesis"] or "")
            assert m and 8 <= int(m.group(1)) <= 12, (
                f"{sl['id']}: R+-thesis без матрицы 8-12")

    # --- EXP: 9 гипотез с полным протоколом (PART 7)
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    groups = Counter()
    profiles = Counter()
    for c in exp_concepts:
        h = c.get("exp_hypothesis")
        assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
        for key in ("hypothesis_id", "statement", "variable", "control",
                    "expectation", "criterion", "failure", "style_mix_profile",
                    "scenario_group", "reference_signature", "primary_variable",
                    "controlled_variables", "pose_camera", "carrier",
                    "expected_result", "failure_conditions",
                    "readability_criteria", "author_inspect"):
            assert h.get(key), f"{c['id']}: гипотеза без {key}"
        assert h["style_mix_profile"] in STYLE_MIX, (
            f"{c['id']}: неизвестный style_mix_profile")
        assert len(h["controlled_variables"]) >= 5, (
            f"{c['id']}: контролируемых переменных < 5 — триплет неуправляем")
        assert h.get("amplifiers"), f"{c['id']}: без списка усилителей"
        groups[h["scenario_group"][0]] += 1
        profiles[h["style_mix_profile"]] += 1
    assert groups == Counter({"A": 3, "B": 3, "C": 3}), f"группы {groups}"
    assert profiles == Counter({"NIGHT_CITY_DOMINANT": 3,
                                "HYBRID_BALANCED": 3,
                                "BLADE_RUNNER_DOMINANT": 3}), (
        f"профили {profiles}")

    # --- анти-формульность: 33 разных позы/палитры (PART 9)
    assert len({c["recipe"]["pose_ref"] for c in concepts}) == 33, "позы повторяются"
    assert len({c["palette_id"] for c in concepts}) == 33, "палитры повторяются"
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}" for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- NEG-2 (PART 1): слоты НЕ несут ключ base_units — компактное
    #     ядро ×15 сборки, никакого авто-разворота базы-43; гарды обоснованы
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия собирается "
            "на компактном ядре без ключа (директива PART 1)")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 4 <= len(guards) <= 16, (
            f"{sl['id']}: гардов {len(guards)} — локальные гарды с причиной, "
            "не декоративная длина")

    # --- OC topics: PENDING AUTHOR, три назначения, realization ≥ 2,
    #     scene_reasoning содержательное, swap-тест: locks персонажа в POS
    assert OC_TOPICS["status"] == "PENDING AUTHOR", (
        "статус тем тройки обязан быть PENDING AUTHOR (PART 6)")
    assert len(OC_TOPICS["assignments"]) == 3, "назначений должно быть три"
    for a in OC_TOPICS["assignments"]:
        assert len(a["realization"]) >= 2, (
            f"{a['slot_id']}: realization < 2 видимых элементов")
        assert len(a["scene_reasoning"]) >= 80, (
            f"{a['slot_id']}: scene_reasoning не содержательное")
        cid = a["character_id"]
        sl = slot_by_id[a["slot_id"]]
        idline = " ".join((sl["pos"].get("identity") or []) +
                          (sl["pos"].get("body") or [])).lower()
        for unit in (cc.appearance_locks(cid)["identity_units"]
                     + cc.appearance_locks(cid)["body_units"]):
            words = [w for w in re.findall(r"[a-z]+", unit.lower()) if len(w) > 3]
            assert words and any(w in idline for w in words[:3]), (
                f"{a['slot_id']}: lock «{unit[:50]}» не в POS — swap-тест")

    contract = {
        "batch_id": "T5-50",
        "title": "NIGHT CITY STORIES",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "target_style": ("NIGHT CITY STORIES — R+ слоты несут только пол "
                         "tape-93 (LAW-2.2, единственный подтверждённый "
                         "носитель); MAIN R/R+ без снижения до PG-13 ради "
                         "таблицы (PART 8); SFW/PG-13 — только тихие "
                         "MELANCHOLY/NICHE-сцены без эротических сигналов; "
                         "заявка ≠ advisory ≠ факт; X не целевой"),
        "core_version": "2.0.0-beta",
        "authoring_status": ("DRAFT — READY FOR AUTHOR GENERATION: тройка "
                             "OC — Meine / Qwen / Mab (propose_oc_trio, "
                             "PENDING AUTHOR: автор не назвал персонажей); "
                             "OC-темы PART 6 самостоятельны; EXP — 3×3 "
                             "матрица style_mix_profile; рендер-проход не "
                             "начат, фактический тир неизвестен до вердикта "
                             "автора; статус партии — ready for author "
                             "generation, НЕ delivered"),
        "oc_canon_trio": OC_TRIO,
        "oc_topics": OC_TOPICS,
        "theme": THEME,
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": (
            "Night City Stories несёт тему действием, профессией и средой; "
            "R+ доставляет только пол tape-93 (LAW-2.2), остальные слоты "
            "честно заявлены R или SFW/PG-13; три MELANCHOLY-слота "
            "различны по локации, камере и палитре; тройка OC несёт "
            "самостоятельные темы PART 6; EXP — 3×3 матрица style_mix: "
            "гибрид успешен, только когда оба влияния остаются "
            "узнаваемыми, не споря друг с другом"
        ),
        "expectations": [
            "(1) тема читается без брифа: каждый MAIN опознаётся "
            "профессией/действием и средой — если среда не участвует в "
            "действии, тема осталась флейвором",
            "(2) три MELANCHOLY-слота различимы: пустой транзит / "
            "синтетический компаньон / город снаружи — разные локации, "
            "дистанции камеры и палитры; не все три дождливые ночи",
            "(3) R+-заявки несут только tape-93; R-слоты — честный "
            "R-дизайн; SFW/PG-13 — тихие сцены без накрутки; заявка ≠ "
            "advisory ≠ факт",
            "(4) тройка OC: канон-маркеры узнаваемы, темы PART 6 "
            "самостоятельны (нити-люверсы Meine · золотая нить Qwen · "
            "шарнирная кукла Mab); статус назначений — PENDING AUTHOR",
            "(5) EXP: девять гипотез 3×3 читаются по триплетам; гибрид "
            "успешен, когда оба влияния узнаваемы; провал — полезное "
            "свидетельство, не позор",
        ],
        "concepts": concepts,
        "slots": slots,
    }
    # Политика ДО записи: единственный ожидаемый FAIL — oc_topics
    # PENDING AUTHOR (директива PART 6); всё остальное обязано быть чисто.
    _precheck_pending_oc(contract)
    _evidence_law22(slots)
    # score_math для EXP: машино-вычислено, не выдумано
    for c in concepts:
        if c["class"] != "EXP":
            continue
        sl = slot_by_id[c["id"]]
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол/дизайн: {r['features']} → raw/кап → итог {r['score']} "
            f"(band {r['advisory_band']}); профиль LAW-2.2; X=120 — только "
            "x_override голыми состояниями, POS их не несёт; фактический "
            "тир решает рендер"
        )
    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "ab-pairs.md").write_text(_ab_pairs_md(contract),
                                      encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    n_r = sum(1 for s in slots if s["claim"] == "R")
    n_pg = sum(1 for s in slots if s["claim"] == "PG-13")
    n_sfw = sum(1 for s in slots if s["claim"] == "SFW")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} · слотов {len(slots)}")
    print("тройка (propose_oc_trio, PENDING AUTHOR): P01 Meine/CYBERPSYCHOSIS · "
          "P02 Qwen/VENATOR · P03 Mab/ANGELS OF BATTLE")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 {n_pg} / SFW {n_sfw} "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · neg_epoch: NEG-2")
    print("далее: python3 tools/t5.py build T5-50")


if __name__ == "__main__":
    main()



