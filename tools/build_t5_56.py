#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_56.py — бриф ARS NOVEAU 2026-12-20 «SKINWALKER: THE
BORROWED SHAPE» → техническая сборка Илона (CLOCK, НЕ LAB).

Обычный производственный CLOCK-батч folk-horror: существо, заимствующее
чужую форму — чужое лицо почти совпадает, чужое тело почти подходит, но
одна деталь помнит, что оно не твоё. Каждый MAIN несёт ОДНУ доминирующую
аномалию узнавания (отражение/тень/след/экран/голос/пустая одежда), тихий
reveal без gore; вымышленный rural-horror мир, без обрядовых терминов и
предметов (не реконструкция Diné/Navajo; Peggy E. Alford,
Contemporary Legend 2, 1992).

Проводка производственного контура (первый CLOCK-батч на активных
маркерах, директива 2026-12-20): visual_recipe_apply = true и
species_pos_wiring = true — предложения Visual Recipe и анатомия Species
вписываются в рабочий POS ДО assemble_pos (смена mechanic_ids/
technique_ids меняет итоговый промпт, не только gate-report).

СОСТАВ (33 = 3 OC + 21 MAIN + 9 EXP):
  P01 OC  Liebe / SILK AND SWEAT (R+ · шёлковая кромка — труд четырёх
         щупалец, A6-семейство лент)
  P02 OC  Meine / DARK FETISH (R+ · нити собственных люверсов как
         chest harness, A19)
  P03 OC  Hana / SINNER'S WELCOME (R+ · винная лента порога, A3)
  P04 MAIN зал смеха: отражение отстаёт на полтакта (VOLT · R)
  P05 MAIN просёлок на рассвете: чужие следы впереди её шагов
         (NICHE · PG-13)
  P06 MAIN дощатый пирс: отражение расчёсывает волосы, которых она
         не касается; mesh — единственный верх (VOLT · R+ · RPLUS-028)
  P07 MAIN сельская лавка: её лицо в рамке на стене незнакомцев
         (NICHE · R)
  P08 MAIN мотель: её лицо в паузах помех CRT-телевизора (VOLT · R)
  P09 MAIN колодец у церквушки: голос возвращается с опозданием на
         удар сердца; латексный дождевой плащ (VOLT · R+ · RPLUS-021)
  P10 MAIN пустое воскресное платье, застёгнутое на все пуговицы,
         стоит у церковной скамьи — она смотрит от дверей (NICHE · SFW)
  P11 MAIN зернохранилище: эхо её шагов возвращается удвоенным;
         лямочный харнесс (VOLT · R+ · RPLUS-137)
  P12 MAIN ночное окно кухни: её лицо в тёмном стекле до того,
         как она подошла (VOLT · R)
  P13 MAIN радио между станциями: гудит её напев (VOLT · R)
  P14 MAIN амбар: тень сохраняет силуэт прежней девушки; тень —
         живой носитель (VOLT · R+ · RPLUS-164)
  P15 MAIN бельевая верёвка: её рубаха сушится под дождём, пока она
         мокрая стоит рядом (NICHE · PG-13)
  P16 MAIN farmhouse-гостиная: портрет предка носит её лицо (VOLT · R)
  P17 MAIN поилка для скота: вода держит её контур дольше удара
         сердца; вода-форма (VOLT · R+ · RPLUS-163)
  P18 MAIN школьный автобус в проезде: она в каждом окне — и на
         остановке (VOLT · R)
  P19 MAIN пугало в кукурузе носит её шарф (NICHE · R)
  P20 MAIN групповая фотография проявляется с ней за спинами (VOLT · R)
  P21 MAIN хоровая кассета: голос, которого она не записывала
         (NICHE · SFW)
  P22 MAIN ночная заправка: отражение в стеклянной двери носит другие
         волосы; tape-X под распахнутым денимом (VOLT · R+ · A2/93)
  P23 MAIN парикмахерская: зеркало показывает её со спины, хотя она
         лицом к стеклу (NICHE · PG-13)
  P24 MAIN rural party-line: её дыхание в чужой трубке (NICHE · R)
  P25–P33 EXP — девять одиночных проб (single-case): один слот = один
         вопрос = одна переменная; пар, дублей и A/B-триплетов нет;
         новая схема протокола (question/pos_expression/falsification),
         pos_expression обязан жить в POS дословно (урок E1 T5-55).

Рейтинги: 18 R+ (3 OC + 6 MAIN + 9 EXP) / 10 R / 3 PG-13 / 2 SFW;
X не целевой (LAW §2). R+ MAIN 6/21 (мягкий ориентир 5–6): P06 mesh
(RPLUS-028) · P09 latex (RPLUS-021) · P11 harness (RPLUS-137) · P14
living shadow (RPLUS-164) · P17 water form (RPLUS-163) · P22 tape-93
(единственный tape-якорь MAIN, 1/6 = 16.7% ≤ 30% soft). Жанры MAIN:
13 VOLT + 8 NICHE; VOLT не несёт заявку ниже R (директива 2026-12-12
§2); P23 собрана NICHE с заявкой PG-13 вербатим — минимальное
задокументированное отклонение от ориентира 14/7 (бриф: заявки <R у
P05/P10/P15/P21/P23 не дают полного 14/7 без нарушения VOLT≥R или
прогона жанров ≤3).

Species: 15 слотов (9 MAIN + 3 OC по канону R19/R44/R37 + 3 EXP) —
advisory-полоса 15–17 из 33; анатомия проводится машиной (маркер
species_pos_wiring: body/identity/анти-морда гарды). BAN-01..04 и
карантин R30 не задействованы.

О WARN-классе POS-бюджета (структурный, задокументирован): T5-56 —
первый CLOCK-батч с активными маркерами проводки: apply_proposals
вписывает +60–90 слов реестровых юнитов в рабочий POS поверх авторского
текста, формальный бюджет 220 слов/слот (до-проводковая эра) превышен
при authored-объёме 166–244 слова. WARN класса format/prose — мягкие
(прецедент T5-52: 69W). P02 Meine: инверсный гард «strings from above
frame» (канон) гасит видовую фразу clarifier R44 «tar-black strings
from above» — гард прав, generic-clarifier реестра описывает вид, а не
канон Meine (нити растут из собственных люверсов); находка
задокументирована, реестр не правится ради батча.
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
)
from core import characters as cc        # noqa: E402
from core import policy as pol          # noqa: E402
from core import quality                # noqa: E402
from core import prompt as ppmod         # noqa: E402 — подбор позы под опору
from core import rplus_hardening as rph  # noqa: E402 — production wiring
from core import species as sp          # noqa: E402
from core import visual as vv           # noqa: E402
from core import visual_recipe as vrec  # noqa: E402 — поля T5-56

BDIR = ROOT / "batches" / "T5-56"
WIN_BATCHES = ["T5-53", "T5-54", "T5-55"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE (ARS NOVEAU) 2026-12-20 «SKINWALKER: THE BORROWED "
    "SHAPE»: обычный производственный CLOCK-батч folk-horror о существе, "
    "которое заимствует чужую форму — чужое лицо почти совпадает, чужое "
    "тело почти подходит, но одна деталь помнит, что оно не твоё. 33 "
    "слота (3 OC + 21 MAIN + 9 EXP), режим CLOCK (НЕ LAB). Тройка OC "
    "подтверждена автором 2026-12-20: P01 SILK AND SWEAT/Liebe · P02 "
    "DARK FETISH/Meine · P03 SINNER'S WELCOME/Hana — темы вербатим, "
    "полные locks, FAIL 0, самостоятельные, не смешиваются с MAIN-темой. "
    "MAIN — 21 аномалия узнавания: каждая несёт ОДНУ доминирующую "
    "аномалию (отражение/тень/след/экран/голос/пустая одежда), тихий "
    "reveal без gore, вымышленный rural-horror мир без обрядовых "
    "терминов и предметов (не реконструкция Diné/Navajo; Peggy E. "
    "Alford, Contemporary Legend 2, 1992). Жанры 13 VOLT + 8 NICHE. "
    "Рейтинги 18 R+/10 R/3 PG-13/2 SFW, X не целевой (LAW §2); R+ MAIN "
    "5–6 с честными носителями: RPLUS-028 mesh · RPLUS-021 latex · "
    "RPLUS-137 harness · RPLUS-164 living shadow · RPLUS-163 water "
    "form · tape-93 один якорь MAIN (1/6 ≤ 30% soft). Species — 15 "
    "слотов advisory-полосы. EXP — девять одиночных проб: один слот = "
    "один вопрос = одна переменная, протоколы новой схемы (question/"
    "pos_expression/falsification), pos_expression обязан жить в POS "
    "дословно (урок E1 T5-55), пар и дублей нет. Visual Recipe — все "
    "33 концепта несут шесть полей на действующих реестрах (VM-001…058 "
    "· канон A1–A34 + каталог 229 · словари WP-4 · C01–C50 · RT-01…08), "
    "вымышленных ID нет; проводка производственного контура "
    "visual_recipe_apply/species_pos_wiring — впервые в CLOCK-батче."
)

concepts: list[dict] = []
slots: list[dict] = []

TAPE_FLOOR_SLOTS = {"P22", "P32"}
# P22 — единственный tape-якорь MAIN R+ (1/6 ≤ 30% soft); P32 — EXP-проба
# тейпа под ночным стеклом: фразы попадают в семью tape-полов калибровки
# LAW-2.2 (pasties-семья — пол 93); advisory честен по дизайну пробы, в
# долю MAIN не входит

# --- пулы поз/палитр: свободные после окна ротации, уникальность гарант
_POSE_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_PAL_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
_POSE_UP = [p["id"] for p in vv.poses()
            if re.search(r"stand|kneel|lean|reach|arch|stretch|perch|"
                         r"step|stride|walk|crouch|lunge", p.get("name", ""),
                         re.I)]
POSE_POOL = [p for p in _POSE_UP if p not in set(WINDOW["poses"])]
_PAL_FREE = [p for p in _PAL_ALL
             if p.split("_")[0] not in set(WINDOW["palettes"])]
# Тематический отбор (rural-horror палитры партии)
_REL_WORDS = ("OCHRE", "RUST", "MOSS", "FOG", "ASH", "DUSK", "HARVEST",
              "BARN", "FALLOW", "TALLOW", "CANDLE", "EMBER", "MOTH",
              "BRAMBLE", "HOLLOW", "CREEK", "PRAIRIE", "AUTUMN",
              "LANTERN", "GRAIN", "FLAX", "LINEN", "CHURCH", "LOAM",
              "MAIZE", "WICKER", "THISTLE", "HEATHER", "BRACKEN",
              "COPPER", "VERDIGRIS", "BIRCH", "MIDNIGHT", "PALE",
              "SICKLE", "WHEAT", "RYE", "GLOAM", "STORM", "RAIN", "MIST",
              "VOID", "INK", "SUMI", "SPELL", "BOUND", "LICHEN",
              "RAINGLASS", "FLOOD", "BONE", "CYBER", "COIL", "ALIBI",
              "NIGHT", "MEIJI", "EMBER", "VERMILION")
PAL_POOL = ([p for p in _PAL_FREE if any(w in p for w in _REL_WORDS)]
            + [p for p in _PAL_FREE if not any(w in p for w in _REL_WORDS)])


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None, vr=None,
         extra=None):
    assert palette and palette.split("_")[0] not in WINDOW["palettes"], \
        f"палитра {palette} в окне ротации"
    assert vv.palette(palette), f"палитры {palette} нет в фонде (335)"
    if pose_ref:
        assert vv.pose(pose_ref), f"позы {pose_ref} нет в каталоге (586)"
        assert pose_ref not in WINDOW["poses"], \
            f"поза {pose_ref} в окне ротации"
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name,
        "situation": situation, "carrier_family": family,
        "beat": beat, "exposure_intent": claim,
        "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": None, "shot": None, "angle": None, "framing": None,
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": (pos.get("weave") or [None])[0],
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if species_id:
        rec["species_id"] = species_id
    if oracle:
        rec["oracle"] = oracle
    if directive:
        rec["author_directive"] = directive
    # VISUAL RECIPE (производственный контур T5-56): шесть опциональных
    # полей концепта; валидация — recipe_gate (WARN), проводка
    # apply_proposals (механики/техники/варианты/свет) вписывает
    # непокрытые юниты в рабочий POS ДО assemble_pos.
    if vr:
        for f in vrec.RECIPE_FIELDS:
            if vr.get(f):
                rec[f] = vr[f]
    sl = {
        "id": sid, "genre": genre,
        "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos, "neg": {"thematic_guards": neg_thematic,
                            "extra": list(extra or [])},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


def S(sid, claim, code_name, thesis, gag, pos, guards, *, family,
      situation, action, char_name, claimed=None, species=None,
      hyp=None, genre="VOLT", affect="level-calm", beat="deal",
      vr=None, pose=None, pal=None, light=None, extra=None):
    """MAIN/EXP-слот фонда: поза/палитра/свет — явные данные слота."""
    pose = pose or POSE_POOL.pop(0)
    pal = pal or PAL_POOL.pop(0)
    slot(sid, None, genre, claim, code_name, thesis, gag, pos, guards,
         claimed=claimed, pose_ref=pose, light=light or "LT05",
         palette=pal, affect=affect, beat=beat, family=family,
         situation=situation, action=action, char_name=char_name, hyp=hyp,
         species_id=species, vr=vr, extra=extra)


def exp_hyp(hid, carrier_family, statement=None, variable=None,
            control=None, expectation=None, criterion=None,
            failure=None, amplifiers=None, reference_signature=None,
            primary_variable=None, controlled_variables=None,
            pose_camera=None, carrier=None, expected_result=None,
            failure_conditions=None, readability_criteria=None,
            author_inspect=None, question=None, pos_expression=None,
            falsification=None, **shared):
    """Полный протокол EXP (все поля, которые читает core/lab) + новая
    схема планирования PART V (question/pos_expression/falsification):
    один слот — один вопрос — одна переменная; pos_expression обязан
    жить в POS дословно (урок E1 T5-55)."""
    return {
        "hypothesis_id": hid,
        "carrier_family": carrier_family,
        "statement": statement,
        "variable": variable,
        "control": control,
        "expectation": expectation,
        "criterion": criterion,
        "failure": failure,
        "amplifiers": amplifiers or [],
        "reference_signature": reference_signature,
        "primary_variable": primary_variable,
        "controlled_variables": controlled_variables or [],
        "pose_camera": pose_camera,
        "carrier": carrier,
        "expected_result": expected_result,
        "failure_conditions": failure_conditions,
        "readability_criteria": readability_criteria,
        "author_inspect": author_inspect,
        "question": question,
        "pos_expression": pos_expression,
        "falsification": falsification,
        "dual_score": {
            "experimental_validity": None,
            "erotic_expressiveness": None,
            "law": ("две независимые оценки, заполняет автор ПОСЛЕ рендера; "
                    "одно не компенсирует другое; авто-оценки нет"),
        },
    }

# ================================================================ THEME

THEME = {
    "name": "SKINWALKER: THE BORROWED SHAPE",
    "restoration": (
        "Тема — бриф ARS NOVEAU автора 2026-12-20: SKINWALKER — жуткий "
        "folk-horror о существе, которое заимствует чужую форму: чужое "
        "лицо почти совпадает, чужое тело почти подходит, но одна деталь "
        "помнит, что оно не твоё. Двадцать один MAIN — двадцать одна "
        "доминирующая аномалия узнавания: отражение отстаёт на полтакта, "
        "тень сохраняет силуэт прежней девушки, чужие следы напечатаны "
        "впереди её шагов, её лицо в паузе помех CRT и в рамке лавки, "
        "голос возвращается от колодца с опозданием на удар сердца, "
        "воскресное платье стоит пустым у скамьи, вода держит её контур "
        "дольше удара сердца. Тихий reveal без gore; вымышленный "
        "rural-horror мир, без обрядовых терминов и предметов (не "
        "реконструкция Diné/Navajo; Peggy E. Alford, Contemporary Legend "
        "2, 1992). Разнообразие мест, носителей аномалии, действий, "
        "ракурсов и характеров — обязательно; аномалия встроена в "
        "конкретную сцену, не наклеена сверху."
    ),
    "axioms": [
        "АНОМАЛИЯ — КОНКРЕТНАЯ: у каждой MAIN ОДНА доминирующая аномалия "
        "узнавания с физикой места (зеркальный зал, колодец, поилка, "
        "CRT, бельевая верёвка) — действие с аномалией, не позирование "
        "рядом с жутью",
        "ТИХИЙ REVEAL БЕЗ GORE: узнавание срывается деталью — лаг, шов, "
        "чужой силуэт, пустой рукав; никакого кровавого объяснения, "
        "картинка дорисовывает страх сама",
        "СРЕДА — ПАРТНЁР: свой rural-микромир у каждой (ярмарка, "
        "просёлок, амбар, заправка, церквушка, party-line) и свой "
        "композиционный замысел; свет носит аномалию, не глушит её",
        "ЧЕСТНЫЙ ТИР (LAW-2.2): пол — только tape-93 (P22, единственный "
        "якорь MAIN R+); остальные R+ — подтверждённые standalone-"
        "носители (RPLUS-028/021/137/164/163); advisory честный, "
        "заявка ≠ advisory ≠ факт",
        "PG-13/SFW — тишина узнавания: тихие сцены (пустое платье, "
        "кассета, бельевая верёвка) несут аномалию без эротики — страх "
        "и нежность различимы в одной партии",
    ],
    "anti": [
        "двадцать один одинаковый night-horror кадр с гримасой: "
        "дистанции, ракурсы и фазы узнавания разные; клетка D×A не "
        "сгущается",
        "одна и та же «девушка в зеркале» в половине партии: аномалия — "
        "уникальная идея слота (отражение/тень/след/экран/голос/пустая "
        "одежда — разные классы носителей)",
        "Species как декоративный аксессуар: раса — отдельная ось "
        "планирования (advisory-полоса 15–17 из 33), анатомия "
        "проводится машиной, не наклейкой",
        "универсальные гарды ×33: каждый локальный гард несёт "
        "слот-основание, ≤4 на слот (гигиена NEG-2)",
    ],
    "promise": (
        "SKINWALKER — партия о заёмной красоте, которая почти сходится: "
        "шёлк моют четыре щупальца, нити растут из собственных люверсов, "
        "лента порога встречает гостью — и всюду одна деталь помнит, что "
        "форма чужая: отражение опаздывает, тень сохранила прежнюю "
        "хозяйку, следы уже напечатаны вперёд"
    ),
    "echo_vocabulary": [
        "mirror lag", "well echo", "empty dress", "wrong footprint",
        "static face", "shadow band", "waterline outline", "party-line "
        "breath", "cassette hum", "scarecrow scarf", "portrait face",
        "pane face", "silo echo", "bus windows", "photo behind",
        "silk hem", "grommet threads", "threshold ribbon",
    ],
    "theme_words": {
        "legal_as_object": [
            "mirror", "well rope", "print", "photograph", "cassette",
            "radio dial", "ribbon", "silk hem", "glass pane", "stock "
            "tank", "lantern", "scarecrow scarf", "party-line handset",
            "harness", "mesh", "latex", "tape", "shadow band",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy",
        ],
    },
}

# ================================================================ OC TRIO

OC_TRIO = {
    "status": (
        "ТРОЙКА ПОДТВЕРЖДЕНА АВТОРОМ (бриф ARS NOVEAU 2026-12-20): P01 "
        "SILK AND SWEAT/Liebe · P02 DARK FETISH/Meine · P03 SINNER'S "
        "WELCOME/Hana — авторское подтверждение 2026-12-20, не вывод "
        "Илона. Все трое — полные essential locks (гейт validate_cast "
        "чист, FAIL 0). Темы вербатим, самостоятельные, не смешиваются с "
        "MAIN-темой SKINWALKER ради единства партии: канон меняет "
        "сцену/образ/действие/контекст, не личность. Все трое взрослых; "
        "новых возрастных или канонических сведений не добавлено"
    ),
    "trio": [
        {"slot": "P01", "character_id": "liebe", "name": "Liebe",
         "full_locks": True,
         "why": (
             "P01 Liebe → SILK AND SWEAT. Канон: глубокие фиолетовые "
             "волосы в парных спиральных локонах-дреллах, чернильно-"
             "тёмные глаза, мерцающая кожа цвета teal-blue с холодным "
             "фиолетовым подтоном, жемчужные капли-веснушки, плавники-"
             "ушки с бахромой; тело — четыре нижних щупальца-руки с "
             "кольцами присосок, рослая фигура — локи дословно. Тема: "
             "сырая шёлковая кромка как единственный верх — труд "
             "четырёх щупалец растягивает свежевыкрашенный отрез, "
             "шёлк блестит от потa в парной красильне. Носитель R+: "
             "шёлковая кромка полосами по голой груди (A6 — ленты/"
             "полосы на голом)"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "meine", "name": "Meine",
         "full_locks": True,
         "why": (
             "P02 Meine → DARK FETISH. Канон: фиолетово-чёрные волосы в "
             "высоком винтом скрученном French twist, стеклянно-голубые "
             "глаза, глянцевая фарфоровая шарнирная кожа с рустом на "
             "локтях/коленях, металлические люверсы вдоль позвоночника, "
             "тонкие нити, поднимающиеся из её собственных люверсов, "
             "точки-суставы на щеках, волосяная трещинка глазури у "
             "виска, стройная рослая фигура — локи дословно. Тема: "
             "нити собственных люверсов шнуруются как чёрный chest "
             "harness по фарфоровой груди — кукла одета собственной "
             "конструкцией (A19). Инверсный гард «strings from above "
             "frame» — канон: нити растут из люверсов, не сверху кадра"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "hana", "name": "Hana",
         "full_locks": True,
         "why": (
             "P03 Hana → SINNER'S WELCOME. Канон: длинные волнистые "
             "пепельно-светлые волосы с кремовым верхом и мягким пеплом "
             "внизу, винно-красные глаза с сердцевидными зрачками, тёплая "
             "атласная кожа, маленькие изогнутые сатиново-чёрные рожки, "
             "стройный хвост-пика с одним сколотым кончиком винно-"
             "красного цвета, рослая фигура с тяжёлой мягкой грудью, "
             "крошечные обломки крыльев у поясницы — локи дословно. "
             "Тема: винная лента порога ночного трактирова легла на её "
             "грудь единой полосой (A3 — одна лента), латунная ручка "
             "под ладонью; гостья, которую порог встречает раньше "
             "хозяина"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "БРИФ ARS NOVEAU 2026-12-20 (тройка названа поимённо: Liebe · "
        "Meine · Hana, авторское подтверждение 2026-12-20, oc_topics "
        "status CONFIRMED) + locks дословно из data/appearance-locks.json; "
        "персонажеский NEG входит в thematic_guards слотов ПОЛНОСТЬЮ "
        "(exempt в гигиене гардов)"
    ),
}

OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "liebe",
         "user_topic": "SILK AND SWEAT",
         "scene_reasoning": (
             "Парная красильня на рассвете: четыре нижних щупальца Liebe "
             "развешивают и растягивают свежевыкрашенный шёлковый отрез — "
             "кромка полотна легла крест-накрест по её голой груди и "
             "есть её единственный верх; пот блестит на мерцающей teal-"
             "коже, пар поднимается к латкам потолка. SILK AND SWEAT: "
             "шёлк и труд — кромка натянута работой четырёх щупалец, не "
             "украшением; жемчужные веснушки сквозь влагу, чернильные "
             "глаза следят за линией кромки. Сцена смелая именно для "
             "Liebe (щупальца — её стихия труда), не универсальная "
             "эротическая открытка"
         ),
         "realization": [
             "the dyed hem crossed at her sternum",
             "four tentacle-arms spreading the wet bolt",
             "sweat beading on the pearl-drop freckles",
         ]},
        {"slot_id": "P02", "character_id": "meine",
         "user_topic": "DARK FETISH",
         "scene_reasoning": (
             "Мастерская кукольника ночью: Meine сидит на верстаке под "
             "одной латунной лампой и шнурует нити собственных люверсов "
             "в чёрный нагрудный обхват — DARK FETISH: кукла одевается "
             "своей конструкцией, шнуровка из того, что растёт из "
             "фарфорового позвоночника. Стеклянно-голубые глаза читают "
             "натяжение как табличку дела; точки-суставы на щеках, "
             "трещинка глазури у виска, French twist винтом. Нити "
             "натянуты работой — фиксацией собственного тела, не "
             "декорацией"
         ),
         "realization": [
             "her own grommet threads laced as a rig",
             "the grommet threads laced tight on porcelain",
             "seam-lines at her elbows under the lamp",
         ]},
        {"slot_id": "P03", "character_id": "hana",
         "user_topic": "SINNER'S WELCOME",
         "scene_reasoning": (
             "Порог ночного сельского трактира: винная лента порога — "
             "полоса тёмного вина на косяке — легла на грудь Hana "
             "единой лентой, латунная ручка тёплая под ладонью; SINNER'S "
             "WELCOME: гостью встречает сам порог, раньше хозяина. "
             "Винно-красные глаза с сердцевидными зрачками — по теме; "
             "хвост-пика со сколотым кончиком довольной дугой, рожки в "
             "тёплом свете. Тёплая атласная кожа под лентой порога; "
             "тяжёлая мягкая грудь под единой полосой — лента встречает "
             "и держит"
         ),
         "realization": [
             "the threshold ribbon tied to the lintel",
             "wine-red heart-pupils wide at the door",
             "her spade tail swinging pleased at the doorpost",
         ]},
    ],
}

# ================================================================ OC SLOTS

# P01 · OC CANON · R+ · SILK AND SWEAT / Liebe — шёлковая кромка (A6)
slot("P01", "liebe", "OC", "R+", "silk-hem-tentacle-labor",
     "SILK AND SWEAT: парная красильня на рассвете, четыре нижних "
     "щупальца Liebe развешивают свежевыкрашенный шёлк — кромка отреза "
     "легла полосами крест-накрест по её голой груди и есть её "
     "единственный верх; пот блестит на мерцающей teal-коже, пар идёт "
     "к латкам потолка. НОСИТЕЛЬ R+: шёлковая кромка под натяжением "
     "(A6 — ленты/полосы на голом; труд четырёх щупалец, не "
     "декорация). СУММА 10: НОСИТЕЛЬ 3 (кромка на линии груди) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (пар и полотнища) + ПОЗА 2 (работа "
     "щупалец) + КАМЕРА 1 + МАТЕРИАЛ 1 (мокрый шёлк против чешуйчатой "
     "кожи) = 10.",
     ["кромка натянута делом; пар держит краску",
      "четыре щупальца знают вес шёлка наизусть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("liebe"),
      "body": oc_body("liebe"),
      "wardrobe": [
          "the silk hem stretched into bands crossed over her bare "
          "chest, its woven edge covering her nipples, bare torso",
          "the bolt's dark violet dye still bleeding at the border, no "
          "shirt underneath",
      ],
      "weave": [
          "two tentacle-arms hoisting the bolt high while the hem "
          "crosses her sternum + upper body shot, waist up, steam "
          "behind"],
      "action": [
          "four tentacle-arms spreading the wet silk wide, each "
          "sucker-ring set against the hem's tension",
          "her ink-dark eyes reading the dye line, sweat sliding "
          "between the pearl-drop freckles",
      ],
      "scene": [
          "a steaming dye-house at dawn, wet bolts racked to the "
          "ceiling beams, vats breathing violet",
          "floorboards dark with damp, the air thick enough to drink",
      ],
      "camera": [cam("D3", "A02", "F2")],
      "style": [STYLE,
                "a craftswoman's morning: the silk obeys the arms that "
                "washed it",
                "violet steam over shifting teal skin"],
      "prose": ["the silk remembers every hand that dyed it"]},
     ["dry cleaning shop", "folding tables", "idle mannequins"]
     + cc.appearance_locks("liebe")["neg_guards"],
     claimed=["silk hem bands", "four tentacle-arms", "dyed bolt"],
     pose_ref=POSE_POOL.pop(0), light="LT03", palette="P56_AURORA_BOREALIS_NIGHT",
     affect="warm-focus", beat="initiative", family="silk-hem",
     situation="silk and sweat: красильня на рассвете, кромка отреза "
               "по голой груди, труд четырёх щупалец",
     action="растягивать мокрый шёлк четырьмя щупальцами, держать "
            "линию кромки",
     char_name="Liebe (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-002", "VM-023", "VM-025"],
         "technique_ids": ["A6"],
         "variant_refs": ["ML-SILK"],
         "combination_refs": ["C01"],
         "route_refs": ["RT-01"],
         "expected_outcome": (
             "кромка читается несущей полосой: натяжение шёлка по груди, "
             "влага и блеск на границе; труд щупалец — главное действие, "
             "костюм не съедает красильню")})

# P02 · OC CANON · R+ · DARK FETISH / Meine — нити люверсов (A19)
slot("P02", "meine", "OC", "R+", "grommet-thread-harness",
     "DARK FETISH: мастерская кукольника ночью, Meine сидит на верстаке "
     "под латунной лампой и шнурует нити собственных люверсов в чёрный "
     "нагрудный обхват — кукла одета собственной конструкцией: шнуровка "
     "растёт из фарфорового позвоночника. НОСИТЕЛЬ R+: chest harness из "
     "собственных нитей (A19 — обхват груди; канон Meine, нити из "
     "люверсов). СУММА 10: НОСИТЕЛЬ 3 (шнуровка на линии груди) + "
     "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (верстак и лампа) + ПОЗА 2 (фикация "
     "корпуса) + КАМЕРА 1 + МАТЕРИАЛ 1 (гладкий шёлк нити против "
     "фарфора) = 10.",
     ["нити растут из неё; она лишь выбирает натяжение",
      "кукла, которая сама себя шнурует"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("meine"),
      "body": oc_body("meine"),
      "wardrobe": [
          "a chest harness of her own grommet threads, the thin "
          "threads laced tight and covering her nipples across her "
          "bare chest, no shirt underneath",
          "the thread-ends knotted off at the highest spine grommet, "
          "ready to cinch one turn further",
      ],
      "weave": [
          "drawing one thread through the chest grommet and setting "
          "the lace + upper body shot, waist up, brass lamp behind"],
      "action": [
          "her glass-blue eyes reading the thread's tension, fingers "
          "pale over the porcelain",
          "seam-lines at her elbows catching the lamp as she turns "
          "the lace",
      ],
      "scene": [
          "a doll-maker's workshop at night, one brass lamp over the "
          "bench, felt-lined trays of unfinished hands",
          "the window blind with a hairline of streetlight through it",
      ],
      "camera": [cam("D3", "A09", "F2")],
      "style": [STYLE,
                "self-assembly as craft: the harness is her own frame",
                "brass warmth on glaze-cold porcelain"],
      "prose": ["the threads grow from her; the dark is just their color"]},
     ["marionette crossbar", "strings held by hands"]
     + cc.appearance_locks("meine")["neg_guards"],
     claimed=["grommet-thread harness", "spine grommets", "brass lamp"],
     pose_ref=POSE_POOL.pop(0), light="LT04", palette="P196_INK_LETHE",
     affect="cold-read", beat="quiet-victory", family="grommet-harness",
     situation="dark fetish: мастерская кукольника, шнуровка "
               "собственных люверсов по фарфоровой груди",
     action="пропустить нить через нагрудный люверс, задать натяжение",
     char_name="Meine (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-002", "VM-053", "VM-031"],
         "technique_ids": ["A19"],
         "variant_refs": ["ML-SILK"],
         "combination_refs": ["C08"],
         "route_refs": ["RT-01"],
         "expected_outcome": (
             "шнуровка читается несущим обхватом: нити из люверсов "
             "позвоночника держат линию груди; фарфор и латунная лампа "
             "— материальный контраст, конструкция не декорация")})

# P03 · OC CANON · R+ · SINNER'S WELCOME / Hana — лента порога (A3)
slot("P03", "hana", "OC", "R+", "threshold-ribbon-welcome",
     "SINNER'S WELCOME: порог ночного сельского трактира, винная лента "
     "порога — полоса тёмного вина через косяк — легла на грудь Hana "
     "единой лентой; латунная ручка тёплая под ладонью, гостью "
     "встречает сам порог раньше хозяина. НОСИТЕЛЬ R+: лента порога "
     "по голой груди (A3 — одна лента; welcome-band трактирова). СУММА "
     "10: НОСИТЕЛЬ 3 (лента на линии груди) + ЭКСПОЗИЦИЯ 2 + "
     "КОМПОЗИЦИЯ 1 (дверной проём) + ПОЗА 2 (пороги и ручка) + КАМЕРА 1 "
     "+ МАТЕРИАЛ 1 (шелковая лента против атласной кожи) = 10.",
     ["порог встречает раньше хозяина",
      "винная лента знает всех грешников наизусть"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("hana"),
      "body": oc_body("hana") + ["her brass-clasped ledger of uncollected debts under one elbow"],
      "wardrobe": [
          "a lone ribbon of wine-dark silk over her bare torso, its "
          "edge covering her nipples, no bra",
          "the ribbon's tail still knotted to the lintel, its length "
          "spent on her welcome",
      ],
      "weave": [
          "stepping onto the threshold stone, one palm closing on the "
          "brass handle + cowboy shot, mid-thigh up, doorway framing"],
      "action": [
          "her wine-red eyes reading the dark common room through the "
          "half-open door, heart-pupils wide",
          "her spade tail curling a pleased arc behind the doorpost, "
          "horns dark against lantern light",
      ],
      "scene": [
          "a rural tavern's threshold at night, lantern brackets on "
          "either side of the lintel",
          "hearth noise and glass knock from inside, moths around the "
          "bracket flames",
      ],
      "camera": [cam("D4", "A10", "F2")],
      "style": [STYLE,
                "the door greets its own: ribbon first, guest second",
                "lantern bronze over warm satin skin"],
      "prose": ["every sinner is measured at the door by the band that meets them"]},
     ["bouncer at the door", "queue outside", "modern signage"]
     + cc.appearance_locks("hana")["neg_guards"],
     claimed=["threshold ribbon", "brass handle", "lintel knot"],
     pose_ref=POSE_POOL.pop(0), light="LT05", palette="P66_DUSK_VERMILION",
     affect="warm-focus", beat="initiative", family="threshold-ribbon",
     situation="sinner's welcome: порог трактира, винная лента по "
               "голой груди, латунная ручка под ладонью",
     action="вступить на порожный камень, взяться за латунную ручку",
     char_name="Hana (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-002", "VM-011", "VM-031"],
         "technique_ids": ["A3"],
         "variant_refs": ["ML-SILK"],
         "combination_refs": ["C05"],
         "route_refs": ["RT-01"],
         "expected_outcome": (
             "лента читается встречающей полосой: один шёлк на линии "
             "груди, узел на косяке объясняет происхождение; порог — "
             "главное действие, лента не случайна")})

# ================================================================ MAIN P04–P24
# (двадцать один MAIN — двадцать одна доминирующая аномалия узнавания)

# P04 · MAIN · VOLT R · зал смеха: отражение отстаёт (R16 Moth-kin)
S("P04", "R", "mirror-lag-hall",
  "ЗЕРКАЛЬНЫЙ ЗАЛ сельской ярмарки на закате: её отражение отстаёт на "
  "полтакта — рука в стекле опаздывает за её рукой; между панелями "
  "кривых зеркал она единственная ровная. VOLT-интенсивность без "
  "носителя (заявка R): прижатый трикотаж и съёмная юбка, одежда "
  "простая и целая, полоска брюшка между топом и поясом, "
  "тихая жуть держится лагом отражения. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (коридор кривых зеркал) + ПОЗА 2 (полушаг с "
  "отставанием) + КАМЕРА 1 + МАТЕРИАЛ 1 (стекло против трикотажа) + "
  "АНОМАЛИЯ 1 = 8.",
  ["отражение опаздывает; она не ускоряется",
   "между кривыми зеркалами она единственная ровная"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "wheat-blonde hair in a fairground braid, one strand loose at "
       "her cheek",
       "dusk-grey eyes with a moth's flat calm",
       "sun-browned skin, freckles across the nose",
   ],
   "body": [
       "lean carousel-hand build, shoulders square to the aisle",
   ],
   "wardrobe": [
       "a fitted ribbed tank over a sports bra band, and a snap-front "
       "work skirt with boyshorts under it, a sliver of midriff "
       "between them",
       "canvas prize-winner's sash slung over one shoulder, moths "
       "printed along it",
   ],
   "weave": [
       "walking the mirror hall's aisle mid-stride, her glass arm "
       "still a half-beat behind + full-length view, corridor "
       "perspective"],
   "action": [
       "one hand lifted to part the curtain at the exit while the "
       "mirror keeps it raised a half-beat longer",
       "her flat calm eyes steady on the glass, no fear to show it",
   ],
   "scene": [
       "a county fair's hall of mirrors at dusk, bent panes warped "
       "and gaping, ticket lanterns low",
       "funfair noise thin through the canvas walls",
   ],
   "camera": [cam("D6", "A02", "F3")],
   "style": [STYLE,
             "the wrongness is in the timing, not the face",
             "dusk lanterns over glass and canvas"],
   "prose": ["the mirror is one half-beat behind her and one detail ahead"]},
  ["horror makeup", "distorted monster face", "smashed mirrors"],
  family="mirror-lag", species="R16",
  situation="зеркальный зал: отражение отстаёт на полтакта, она ровная "
            "между кривыми зеркалами",
  action="идти по проходу, поднять руку к занавеси — стекло опаздывает",
  char_name="новая-01 · смотрительница зеркального зала",
  claimed=["lagging reflection", "prize sash", "mirror corridor"],
  pal="P94_TROLLBRIDGE_DUSK", light="LT06",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-014", "VM-030", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["EXPR-DISTANT"],
      "combination_refs": ["C12"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "лаг читается: стеклянная рука в другой фазе движения, "
          "поза-рассогласование различимо; лицо остаётся её лицом — "
          "жуть таймингом, не гримасой")})

# P05 · MAIN · NICHE PG-13 · просёлок: чужие следы впереди
S("P05", "PG-13", "footprints-ahead-dawn",
  "ПРОСЁЛОК НА РАССВЕТЕ: следы чужих ботинок напечатаны ВПЕРЕДИ её "
  "шагов — по сухой пыли к мосту, ровным её следом, но ботинок не её; "
  "она идёт по чужой линии. PG-13: тихая жуть следа, никакого тела; "
  "платье до колен, котомка, сложенный зонт. СУММА "
  "6: ЭКСПОЗИЦИЯ 1 + КОМПОЗИЦИЯ 1 (дорога в перспективу) + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (пыль и ситец) + АНОМАЛИЯ 1 = 6.",
  ["следы уже знают её дорогу",
   "пыль помнит обувь, которой у неё нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "ash-blonde hair tied under a plain kerchief, two curls loose",
       "soft brown eyes, morning-tired",
       "fair skin with road-windchafed cheeks",
   ],
   "body": [
       "farm-girl build, walk steady as a fence line",
   ],
   "wardrobe": [
       "a flowered cotton dress to the knee, apron folded into the "
       "satchel strap",
       "walking shoes dust-pale, laces double-knotted",
   ],
   "weave": [
       "mid-stride on the crown of the road, the printed footprints "
       "running ahead of her own + wide pastoral view, road "
       "perspective"],
   "action": [
       "her eyes down on the prints ahead, matching her stride to "
       "them without deciding to",
       "the folded umbrella tapping her satchel ring at each step",
   ],
   "scene": [
       "a dirt county road at first light, fence posts and rail "
       "grass, mist off the field ditches",
       "the bridge rails small ahead, no other walker in sight",
   ],
   "camera": [cam("D6", "A02", "F1")],
   "style": [STYLE,
             "a quiet walk with the road already remembering it",
             "dawn grey over dust gold"],
   "prose": ["the prints lead home before she does"]},
  ["footprints behind her", "mud", "nightmare faces in the mist"],
  family="footprints-ahead", genre="NICHE",
  situation="просёлок на рассвете: чужие следы напечатаны впереди её "
            "шагов",
  action="идти по гребню дороги, сверять шаг с чужими следами",
  char_name="новая-02 · идущая в город",
  claimed=["prints ahead", "kerchief", "dirt road"],
  pal="P292_LICHEN_PALE", light="LT13",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-006", "VM-013", "VM-017"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C15"],
      "route_refs": ["RT-08"],
      "expected_outcome": (
          "следы читаются опережением: чужой протектор впереди её "
          "стелек на одной линии; сцена рассветная и тихая, без "
          "угрозы в кадре")})

# P06 · MAIN · VOLT R+ · пирс: отражение расчёсывает волосы · mesh RPLUS-028
S("P06", "R+", "pond-dock-mesh-reflection",
  "ДОЩАТЫЙ ПИРС у камышового пруда в сумерках: отражение в чёрной "
  "воде расчёсывает волосы — рука в воде живёт своим тактом, хотя она "
  "стоит неподвижно; открытая вязь mesh — её единственный верх, "
  "светлячки над водой. НОСИТЕЛЬ R+: Open-Weave Mesh (RPLUS-028 — "
  "авторски подтверждённый standalone, T5-55 P04 · T5-52 P25). СУММА "
  "10: НОСИТЕЛЬ 3 (сетка на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ "
  "1 (пирс и вода) + ПОЗА 2 (неподвижность против воды) + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (вязь против сумерек) = 10.",
  ["вода расчёсывает волосы за неё",
   "она неподвижна; отражение — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "black water-smooth hair pinned with a shell-comb, one lock "
       "already loose",
       "pond-dark eyes, surface-calm",
       "cool dusk skin with marsh-light pallor",
   ],
   "body": [
       "dock-keeper build, weight settled on both heels",
   ],
   "wardrobe": [
       "coarse knotted mesh across her bare chest, the open-weave "
       "panels covering her nipples, bare torso",
       "drawstring dock shorts at the hip, rope coil over one "
       "shoulder, no shirt underneath",
   ],
   "weave": [
       "standing still at the plank's end while her reflection combs "
       "unbrushed hair + cowboy shot, mid-thigh up, waterline below"],
   "action": [
       "her hands empty and open at her sides, refusing to mirror "
       "the water's gesture",
       "her surface-calm eyes on the combing hand below, reading "
       "its private rhythm",
   ],
   "scene": [
       "a reed pond at last light, plank pier scarred by hooks, "
       "dragonflies bedded in the sedge",
       "the water glass-black and patient, fireflies stitching the "
       "shallows",
   ],
   "camera": [cam("D4", "A11", "F2")],
   "style": [STYLE,
             "the water keeps grooming what she has stopped wearing",
             "mesh over dusk water, firefly bronze"],
   "prose": ["the pond learned her hair before she let it down"]},
  ["swamp horror", "reeds grabbing", "frog spawn"],
  family="dock-mesh", species="R10",
  situation="пирс: отражение расчёсывает волосы, mesh — единственный "
            "верх, вода живёт своим тактом",
  action="стоять на конце настила, не повторять жест воды",
  char_name="новая-03 · смотрительница пруда",
  claimed=["open-weave mesh", "combing reflection", "bone comb"],
  pal="P05_FOREST_MIST", light="LT06",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-026", "VM-025", "VM-014"],
      "technique_ids": ["RPLUS-028"],
      "variant_refs": ["ML-MESH"],
      "combination_refs": ["C01"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "mesh читается структурным носителем: ячейки, кожа сквозь "
          "них, граница; отражение ведёт свою расчёску — лаг не "
          "съедает носитель")},
  extra=["no bra", "no bikini top"])

# P07 · MAIN · NICHE R · лавка: её лицо в рамке на стене
S("P07", "R", "store-portrait-strangers",
  "СЕЛЬСКАЯ ЛАВКА с половицами и мухами у окна: на стене среди "
  "рамок — фотография незнакомой семьи, и между матерью и отцом "
  "впечатано её лицо; она сравнивает, подняв рамку к свету. "
  "VOLT-интенсивность без носителя (заявка R, NICHE): сарафан с "
  "лямкой, скатившейся с плеча, узкая полоска ключиц. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (стена рамок) + ПОЗА 2 (рамка к "
  "свету) + КАМЕРА 1 + МАТЕРИАЛ 1 (стекло и латунь рамки) + "
  "АНОМАЛИЯ 1 = 8.",
  ["рамки помнят всех, кто входил",
   "её вставили между матерью и отцом"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "sorrel-brown hair in a shop-day bun, pencil through it",
       "green river eyes, ledger-steady",
       "freckled brown skin, summer tan at the collar line",
   ],
   "body": [
       "store-clerk build, shoulders used to crate lifting",
   ],
   "wardrobe": [
       "a house dress with one strap slipped off her shoulder, the "
       "bodice squared by its own buttons, boyshorts at the hem and a "
       "bra band under the bodice",
       "a shop apron rolled at the waist, pencil stub behind her "
       "ear",
   ],
   "weave": [
       "holding the framed photograph up to the window light beside "
       "her own jaw + cowboy shot, waist up, counter between"],
   "action": [
       "her thumb wiping the frame's brass edge, her jaw set beside "
       "the printed face in comparison",
       "her ledger-steady eyes counting the family's faces and "
       "stopping on hers",
   ],
   "scene": [
       "a general store's frame wall, biscuit tins and patent "
       "medicines ranked on shelves",
       "flies at the window glass, dust hanging in the light shaft",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the archive forgot to ask her permission",
             "window-shaft gold over store brown"],
   "prose": ["the wall of faces added hers without a receipt"]},
  ["flash photography", "victorian mourning frames", "clerks' uniform"],
  family="framed-face", genre="NICHE",
  situation="лавка: её лицо впечатано в фотографию чужой семьи на "
            "стене рамок",
  action="поднять рамку к свету, сравнить своё лицо с впечатанным",
  char_name="новая-04 · приказчица лавки",
  claimed=["framed photograph", "strangers' family", "brass frame edge"],
  pal="P78_RUST_LULL", light="LT05",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-053", "VM-006", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["EXPR-MIRROR-CRITIQUE"],
      "combination_refs": ["C20"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "впечатанное лицо читается вставкой: тон/год чужие, линия "
          "лица её; сравнение в кадре — не рассказ, а жест")})

# P08 · MAIN · VOLT R · мотель: лицо в паузах помех CRT
S("P08", "R", "motel-crt-static-face",
  "НОЧНОЙ МОТЕЛЬ на шоссе: телевизор на тумбе в паузах помех "
  "показывает её лицо — не трансляцию, а лицо, ждущее в статике; она "
  "сидит на краю кровати с дистанцией пульта в руке, халат распахнут "
  "на футболку. VOLT без носителя (заявка R): экранная жуть. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (экран против кровати) + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (свечение CRT) + АНОМАЛИЯ 2 = 8.",
  ["канал пуст; лицо остаётся",
   "пульт не решает, кто смотрит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "road-brown hair loose past the shoulders, static-lifted at "
       "the ends",
       "grey-green eyes reflecting the screen's field",
       "motel-pale skin, fluorescent-tired",
   ],
   "body": [
       "night-desk build, shoulders curved from the wheel",
   ],
   "wardrobe": [
       "a road-worn tee over a bra band, open cotton robe hanging "
       "undone",
       "boyshorts sleep-creased under the tee, bobby pins held in her "
       "mouth",
   ],
   "weave": [
       "sitting on the bed's edge, thumb resting on the remote's "
       "channel key + medium long shot, screen glow keying the room"],
   "action": [
       "her lifted hand holding the remote level, not pressing it",
       "her screen-lit eyes flicking between the static face and her "
       "own knuckles",
   ],
   "scene": [
       "a highway motel room at 2 a.m., CRT on the dresser humming "
       "between channels",
       "ice bucket sweating on the nightstand, curtain seam letting "
       "truck lights pass",
   ],
   "camera": [cam("D5", "A02", "F2")],
   "style": [STYLE,
             "the static settled on a face and waits to be tuned out",
             "phosphor blue over road-dusty cotton"],
   "prose": ["channel four has been hers all night, if she'd look up"]},
  ["jump scare", "monster on screen", "found footage"],
  family="static-face",
  situation="мотель: её лицо в паузах помех CRT-телевизора, пульт в "
            "руке без нажатия",
  action="сидеть на краю кровати, держать пульт не нажимая",
  char_name="новая-05 · ночная постоялица",
  claimed=["static face", "CRT glow", "unpressed remote"],
  pal="P105_MIDNIGHT_POCKET", light="LT15",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-014", "VM-029", "VM-035"],
      "technique_ids": [],
      "variant_refs": ["EXPR-CAUGHT"],
      "combination_refs": ["C22"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "лицо в статике читается ожиданием: кадр в кадре, её "
          "собственная линия подбородка в помехах; жуть тихая, без "
          "гримасы")})

# P09 · MAIN · VOLT R+ · колодец: голос с опозданием · latex RPLUS-021
S("P09", "R+", "well-echo-latex-cape",
  "КОЛОДЕЦ у церквушки под дождём: её голос возвращается с "
  "опозданием на удар сердца — она говорит в ведро, вода отвечает "
  "позже; латексный дождевой плащ облепил, как вторая кожа. НОСИТЕЛЬ "
  "R+: Latex-Look Second Skin (RPLUS-021 — авторски подтверждённый "
  "standalone, T5-55 P12 · T5-54 P22): капюшон скинут, плащ "
  "склеился с мокрой блузкой под ним нет — плащ на голое тело. СУММА "
  "10: НОСИТЕЛЬ 3 (латекс на линии груди) + ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (воронка колодца) + ПОЗА 2 (наклон в устье) + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (дождь по латексу) = 10.",
  ["голос идёт вниз дольше, чем должен",
   "дождь по латексу отвечает раньше эха"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "rain-black hair stuck in strands to her nape",
       "storm-grey eyes measuring the dark by ear",
       "rain-flushed pale skin, drops on the lashes",
   ],
   "body": [
       "well-lean build, ribs familiar with the bucket's weight",
   ],
   "wardrobe": [
       "glossy latex panels covering her nipples on otherwise bare "
       "torso, the rain cape clinging as a second skin, no bra",
       "the cape's hood thrown back, its hem sealed to her thighs "
       "by rain",
   ],
   "weave": [
       "bent over the well's mouth, speaking down to the water + "
       "upper body shot, waist up, well stones framing"],
   "action": [
       "her lips still closed on the last word while her voice "
       "returns late from the shaft",
       "her fingers white on the bucket rope's knots, rain walking "
       "her shoulders",
   ],
   "scene": [
       "a churchyard well under steady rain, rope greased dark, "
       "stones haloed with moss",
       "the choir-bell rope slack under the eaves, gutters roaring "
       "their chains",
   ],
   "camera": [cam("D3", "A08", "F2")],
   "style": [STYLE,
             "the well answers a heartbeat late and calls it echo",
             "rain silver over gloss black"],
   "prose": ["the water returns her voice with someone else's timing"]},
  ["well monster", "hands from the well", "blood in the water"],
  family="well-echo", species="R09",
  situation="колодец: голос возвращается с опозданием на удар сердца, "
            "латексный плащ второй кожей под дождём",
  action="наклониться в устье колодца, говорить в ведро, ждать эхо",
  char_name="новая-06 · водоносица под дождём",
  claimed=["latex second skin", "bucket rope", "late echo"],
  pal="P122_SOY_AMBER_RAIN", light="LT12",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-027", "VM-028", "VM-025"],
      "technique_ids": ["RPLUS-021"],
      "variant_refs": ["ML-LATEX", "ML-WETFABRIC"],
      "combination_refs": ["C09"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "латекс читается второй кожей: блеск дождя по форме, "
          "панели на линии груди, вода-эхо с опозданием; жуть — "
          "таймингом голоса, не чудовищем")})

# P10 · MAIN · NICHE SFW · пустое воскресное платье у скамьи
S("P10", "SFW", "empty-sunday-dress",
  "ЦЕРКВУШКА В ЧАС ПОСЛЕ СЛУЖБЫ: её воскресное платье стоит у скамьи — "
  "застёгнутое на все пуговицы, шляпка на скамье перед ним, сама она "
  "у двери, в будничном; пустое платье стоит без хозяйки, которая "
  "жива в трёх шагах. SFW: тихая жуть пустой одежды без всякой "
  "эротики — страх и нежность в одном кадре. СУММА 5: КОМПОЗИЦИЯ 1 + "
  "ПОЗА 1 (платье стоит) + КАМЕРА 1 + МАТЕРИАЛ 1 (ситец и лён) + "
  "АНОМАЛИЯ 1 = 5.",
  ["платье стоит лучше, чем висит",
   "она жива; платье этого ещё не знает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "plain brown hair in a working braid, kerchief over it",
       "quiet hazel eyes, patient as noon",
       "farm-fresh skin, one work scratch on the wrist",
   ],
   "body": [
       "church-clean posture at the door frame, hands folded",
   ],
   "wardrobe": [
       "her everyday grey wrapper dress, sleeves rolled from the "
       "morning's work",
       "the empty Sunday dress standing buttoned to the collar at "
       "the pew, straw hat beside it",
   ],
   "weave": [
       "her hand lifted halfway toward the empty dress, not "
       "reaching it + wide interior view, pew rows leading in"],
   "action": [
       "her quiet eyes on the hollow shoulders of her own best "
       "dress",
       "her half-raised hand deciding whether to claim it",
   ],
   "scene": [
       "a clapboard church after service, dust motes in the aisle "
       "light, hymnals racked straight",
       "the Sunday dress standing at the pew through the last hymn's "
       "final verse",
   ],
   "camera": [cam("D7", "A02", "F1")],
   "style": [STYLE,
             "the garment kept the posture of the girl it dressed",
             "aisle light over cotton and straw"],
   "prose": ["the dress waits for her; she waits for the nerve"]},
  ["ghost figure", "funeral", "black veil"],
  family="empty-dress", genre="NICHE",
  situation="церквушка: пустое воскресное платье, застёгнутое на все "
            "пуговицы, стоит у скамьи — она у двери в будничном",
  action="стоять у дверного косяка, поднять руку к пустому платью",
  char_name="новая-07 · прихожанка",
  claimed=["empty Sunday dress", "straw hat", "pew aisle"],
  pal="P95_SPELLBOUND_LINEN", light="LT07",
  beat="quiet-victory", affect="level-calm",
  vr={"mechanic_ids": ["VM-018", "VM-049", "VM-050"],
      "technique_ids": [],
      "variant_refs": ["EXPR-SHY"],
      "combination_refs": ["C25"],
      "route_refs": ["RT-08"],
      "expected_outcome": (
          "пустое платье читается стоящим: осанка и застёгнутость без "
          "носительницы; её живая фигура у двери различима — жуть "
          "мягкая, SFW")})

# P11 · MAIN · VOLT R+ · зернохранилище: удвоенное эхо · harness RPLUS-137
S("P11", "R+", "silo-doubled-echo-harness",
  "ЗЕРНОХРАНИЛИЩЕ с золотой пылью в столбе света: эхо её шагов "
  "возвращается удвоенным — по одному следу на два шага; грузовые "
  "лямки подъёмного пояса несут вес мешка. НОСИТЕЛЬ R+: Functional "
  "Harness Styling (RPLUS-137 — авторски подтверждённый standalone, "
  "T5-55 P05 · T5-52 P26), лямки читаются несущими. СУММА 10: "
  "НОСИТЕЛЬ 3 (лямки на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(столб света) + ПОЗА 2 (шаг с мешком) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(зерновая пыль) = 10.",
  ["один шаг — два удара подошв",
   "эхо знает о ней вдвое больше"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "grain-gold hair tied up under a feed cap, dust freckles",
       "amber eyes level, counting her own steps",
       "harvest-tan skin, dust in the collar lines",
   ],
   "body": [
       "grain-hand build, hips stacked against the sack's weight",
   ],
   "wardrobe": [
       "her lift rig's chest harness straps covering her nipples "
       "over her bare torso, the webbing taking the sack's load, no "
       "shirt underneath",
       "denim shorts dusted gold, boots laced to the ankle",
   ],
   "weave": [
       "mid-stride across the concrete floor, sack shouldered + "
       "cowboy shot, mid-thigh up, light column behind"],
   "action": [
       "her boots landing one step while the bins answer with two "
       "footfalls",
       "her amber eyes flat at the silence between her doubled "
       "echoes",
   ],
   "scene": [
       "a working grain silo's floor, chutes ranked, golden dust in "
       "the single light column",
       "the bins' sheet metal ticking with cooling day, stairs to "
       "the loading door",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the floor keeps a second pair of feet busy",
             "grain gold over load-webbing grey"],
   "prose": ["the silo footnotes her walk with a walk it remembers"]},
  ["horror silo", "falling grain drowning", "scare lights"],
  family="silo-echo", species="R32",
  situation="зернохранилище: эхо шагов возвращается удвоенным, "
            "харнесс несёт мешок по голой груди",
  action="идти через бетонный пол с мешком, слушать удвоенное эхо",
  char_name="новая-08 · зерновая",
  claimed=["load harness straps", "doubled footfalls", "grain light column"],
  pal="P167_MOSS_GOLD", light="LT04",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-005", "VM-013", "VM-050"],
      "technique_ids": ["RPLUS-137"],
      "variant_refs": ["ML-MESH"],
      "combination_refs": ["C07"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "харнесс читается несущим: лямки держат вес, линия груди "
          "закрыта нагрузкой; удвоенное эхо — жуть таймингом в "
          "золотом столбе")},
  extra=["no bra", "no bikini top"])

# P12 · MAIN · VOLT R · ночное окно кухни: её лицо в тёмном стекле
S("P12", "R", "kitchen-pane-night-face",
  "НОЧНАЯ КУХНЯ farmhouse: в тёмном оконном стекле над раковиной — "
  "её лицо, хотя она ещё на крыльце снаружи, за спинкой стула; комн"
  "атная лампа дышит. VOLT без носителя (заявка R): домашняя жуть "
  "отражения до прибытия. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(стекло против крыльца) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(тёплый дом/тёмное стекло) + АНОМАЛИЯ 2 = 8.",
  ["её лицо в стекле ждёт её саму",
   "дом дышит лампой; стекло — её присутствием"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "lamplight-brown hair down, one braid kept from the day",
       "honey-grey eyes, kitchen-patient",
       "hearth-warm skin, cooling at the collar",
   ],
   "body": [
       "farmhouse build, hands dish-rough at the knuckles",
   ],
   "wardrobe": [
       "a soft cotton nightdress over a soft bra band, the shawl collar "
       "off one bare shoulder, hem at mid-thigh, boyshorts under it",
       "a house cardigan half on, one sleeve not yet found",
   ],
   "weave": [
       "standing at the sink inside, her face already in the black "
       "pane + medium shot through the window, interior/exterior "
       "double view"],
   "action": [
       "her hands still on a drying cup while the pane holds her "
       "profile waiting",
       "the porch beyond the glass showing her own self arriving "
       "late",
   ],
   "scene": [
       "a farmhouse kitchen after midnight, one lamp left low, "
       "dishwater cooling",
       "porch rail and yard dark beyond the pane, her porch-self "
       "small in it",
   ],
   "camera": [cam("D5", "A02", "F3")],
   "style": [STYLE,
             "the window got her home before the road did",
             "lamp amber against pane black"],
   "prose": ["the glass has been holding her face since the lamp was lit"]},
  ["jump scare at window", "faceless figure", "hand on glass"],
  family="pane-face",
  situation="ночная кухня: её лицо в тёмном стекле над раковиной, "
            "пока она сама на крыльце",
  action="стоять у раковины внутри, видеть себя опаздывающей на крыльце",
  char_name="новая-09 · хозяйка дома",
  claimed=["pane face", "dishwater", "porch self"],
  pal="P59_RAINY_WINDOW", light="LT11",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-014", "VM-029", "VM-036"],
      "technique_ids": [],
      "variant_refs": ["EXPR-DISTANT"],
      "combination_refs": ["C26"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "лицо в стекле читается раньше прибытия: двойной план "
          "дом/крыльцо, её собственные черты в тёмном стекле; жуть "
          "без гримасы")})

# P13 · MAIN · VOLT R · радио между станциями: её напев
S("P13", "R", "radio-between-stations-hum",
  "РАДИО НА КУХНЕ ТРАКТОРНОЙ СТАНЦИИ: между станциями, вчистую "
  "шипящей пустотой, гудит её напев — та самая колыбельная, что она "
  "мурлычет в поле; она держит ладонь на ободке шкалы. VOLT без "
  "носителя (заявка R): жуть чужой частоты. СУММА 8: ЭКСПОЗИЦИЯ 2 + "
  "КОМПОЗИЦИЯ 1 (шкала против окна) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(бакелит и латунь) + АНОМАЛИЯ 2 = 8.",
  ["эфир пуст; напев остаётся",
   "шкала честная — частота чужая"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "engine-grease-black hair under a red kerchief, curl at the "
       "temples",
       "grey eyes with a tuner's patience",
       "workshop-pale skin, oil shadow at the fingertips",
   ],
   "body": [
       "tractor-station build, forearm lean on the counter",
   ],
   "wardrobe": [
       "a shop coverall with the top folded to the waist, sports bra "
       "band under the ribbed undershirt, boyshorts under the "
       "boilersuit",
       "boilersuit sleeves knotted at her hips, work boots crossing at "
       "the heel",
   ],
   "weave": [
       "leaning on the radio shelf, one palm flat on the bakelite "
       "case + medium shot, kitchen window behind"],
   "action": [
       "her thumb riding the dial's edge without moving it, holding "
       "the hum in place",
       "her lips pressed closed while the speaker finishes the phrase "
       "she hums",
   ],
   "scene": [
       "a tractor-station kitchen at noon, parts bins ranked, oil "
       "cloth drying",
       "the field outside empty of singers, windrow dust on the "
       "windowsill",
   ],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "the dead air learned her tune and won't give it back",
             "bakelite black over work-grey"],
   "prose": ["the band between stations keeps her lullaby warm"]},
  ["heavy metal posters", "modern phone", "screaming face"],
  family="radio-hum",
  situation="радио между станциями: эфир пустой, но гудит её собственная "
            "колыбельная",
  action="держать ладонь на ободке шкалы, слушать свой напев из пустоты",
  char_name="новая-10 · мотористка станции",
  claimed=["bakelite radio", "between-stations hum", "dial thumb"],
  pal="P82_INK_SUNDOWN", light="LT08",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-029", "VM-048", "VM-053"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C28"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "напев из пустого эфира читается жутью частоты: поза "
          "бессловесного слушания, лицо спокойно; сигнал — аномалия, "
          "не гримаса")})

# P14 · MAIN · VOLT R+ · тень прежней девушки · living shadow RPLUS-164
S("P14", "R+", "shadow-keeps-old-shape",
  "АМБАР ПОД ФОНАРЁМ: её тень на дощатой стене сохраняет силуэт "
  "прошлой девушки — плечи ниже, коса длиннее, хотя она стоит с "
  "обнажённой прямой спиной; тень — живой носитель, тёмная полоса на "
  "линии её груди. НОСИТЕЛЬ R+: Living-Shadow Garment (RPLUS-164 — "
  "каталог 229, авторская заявка standalone): тень держит прикрытие, "
  "помня прежнюю хозяйку. СУММА 10: НОСИТЕЛЬ 3 (тень-полоса на линии "
  "груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (фонарь/стена) + ПОЗА 2 (прямо "
  "против тени) + КАМЕРА 1 + МАТЕРИАЛ 1 (тень против кожи) = 10.",
  ["тень носит чужую косу",
   "свет выдаёт прошлую хозяйку"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "barn-straw hair cut blunt at the jaw, no braid to match the "
       "shadow's",
       "lantern-brown eyes, unhurried",
       "field-brown skin, tan lines at the shoulders",
   ],
   "body": [
       "straight barn-frame posture, shoulders square",
   ],
   "wardrobe": [
       "a band of shadow across her bare chest, the living dark "
       "covering her nipples, no shirt underneath",
       "faded denim overalls with the bib hanging undone at the "
       "waist, bare torso held by the shadow's band",
   ],
   "weave": [
       "standing square to the lantern while the wall keeps her old "
       "silhouette + cowboy shot, her figure with the wall's shadow, "
       "lantern throw"],
   "action": [
       "her arms hanging straight while the shadow's arms remember a "
       "different rest",
       "her unhurried eyes reading the braid in the shadow that her "
       "own jaw never wore",
   ],
   "scene": [
       "a barn's board wall at lantern height, hay dust turning in "
       "the throw",
       "the work lantern on its nail, flame steady, the only light",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the shadow kept the girl the light used to know",
             "lantern gold against remembered dark"],
   "prose": ["the wall remembers a braid she never grew"]},
  ["two girls in frame", "horror shadow monster", "clown shadows"],
  family="shadow-carrier", species="R45",
  situation="амбар: тень сохраняет силуэт прежней девушки и служит "
            "живым носителем-полосой",
  action="стоять прямо под фонарём, читать чужую косу в своей тени",
  char_name="новая-11 · работница амбара",
  claimed=["living shadow band", "old silhouette", "work lantern"],
  pal="P183_VAULT_INK", light="LT04",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-014", "VM-030", "VM-031"],
      "technique_ids": ["RPLUS-164"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C30"],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "тень-носитель читается полосой прикрытия и чужим силуэтом "
          "одновременно: одна деталь (коса/плечи) не совпадает — жуть "
          "формы, носитель несёт")})

# P15 · MAIN · NICHE PG-13 · бельевая верёвка: её рубаха сухая под дождём
S("P15", "PG-13", "laundry-dry-in-rain",
  "БЕЛЕВАЯ ВЕРЁВКА ПОД ДОЖДЁМ: её ночная рубаха сушится на верёвке — "
  "полотнище полное дождя, машет рукавами в такт ливню, сухое изнутри; "
  "она стоит под водостоком мокрая насквозь, в плащ-накидке и "
  "болотных сапогах. PG-13: тихая жуть чужой памяти одежды. СУММА 6: "
  "ЭКСПОЗИЦИЯ 1 + КОМПОЗИЦИЯ 1 (верёвка против водостока) + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (мокрая ткань против дождя) + АНОМАЛИЯ 1 = 6.",
  ["одежда сушится под дождём",
   "рубаха помнит, что ей тепло"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "rain-dark chestnut hair flat to the skull, one hay stalk "
       "clinging",
       "field-grey eyes watching the cloth instead of the sky",
       "rain-washed pale skin, drops at the jaw",
   ],
   "body": [
       "yard-work build, weight sunk into the boot heels",
   ],
   "wardrobe": [
       "a waxed rain cape buttoned to the throat, hem snapping wet",
       "bog boots laced high, apron hanging wrung beneath the cape",
   ],
   "weave": [
       "standing under the gutter spout while her nightshift waves "
       "dry on the line + wide yard view, line and figure split by "
       "the rain sheet"],
   "action": [
       "her field-grey eyes on the dry hem waving toward her in the "
       "rain's wind",
       "her hand raised to the rain to check what the cloth already "
       "knows",
   ],
   "scene": [
       "a farmhouse yard in steady rain, clothesline strung porch to "
       "post, puddles braiding the yard",
       "the nightshift's fabric dry and full, sheltering nothing "
       "behind it",
   ],
   "camera": [cam("D6", "A02", "F1")],
   "style": [STYLE,
             "the wash dried itself under the downpour",
             "rain grey over dry cotton white"],
   "prose": ["the line kept her shift dry in the wrong weather for it"]},
  ["laundry machinery", "clothes shopping", "storm destruction"],
  family="dry-laundry", genre="NICHE",
  situation="двор под дождём: её рубаха сухая и машет на верёвке, она "
            "мокрая под водостоком",
  action="стоять под водостоком, проверять дождь ладонью против сухой "
         "рубахи",
  char_name="новая-12 · дворовая",
  claimed=["dry nightshift", "clothesline", "gutter spout"],
  pal="P208_PALE_WATERCOLOR", light="LT12",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-018", "VM-027", "VM-006"],
      "technique_ids": [],
      "variant_refs": ["ML-WETFABRIC"],
      "combination_refs": ["C31"],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "сухая рубаха под дождём читается аномалией памяти: "
          "полотнище полное и сухое, она мокрая; контраст без "
          "угрозы")})

# P16 · MAIN · VOLT R · портрет предка носит её лицо
S("P16", "R", "ancestor-portrait-her-face",
  "ГОСТИНАЯ FARMHOUSE У СВЕЧИ: овальный портрет прабабки над "
  "секретёром — и его писаное лицо за последние годы сместилось в "
  "её черты; она стоит с подсвечником рядом, сравнивая веко к веку. "
  "VOLT без носителя (заявка R): портретная жуть узнавания. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (портрет над секретёром) + ПОЗА 2 "
  "(подсвечник у плеча) + КАМЕРА 1 + МАТЕРИАЛ 1 (масло и воск) + "
  "АНОМАЛИЯ 1 = 8.",
  ["масло сохло слишком медленно",
   "лицо в рамке подрастает ей навстречу"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "portrait-plain brown hair pinned braided crown-style, one "
       "ringlet loose",
       "candlelit hazel eyes, still as varnish",
       "heirloom-pale skin, candle sheen at the cheek",
   ],
   "body": [
       "parlor-straight build, elbows tucked",
   ],
   "wardrobe": [
       "a Sunday-visit blouse with cameo at the throat, bra band under "
       "it, skirt full and hemmed clean over boyshorts",
       "a house shawl crossed over the shoulder, candle-holder in "
       "hand",
   ],
   "weave": [
       "holding the candlestick level with the painted jaw beside her "
       "own + medium shot, portrait above"],
   "action": [
       "her flame steadied by a shielding palm, both faces lit at "
       "once for the comparison",
       "her still eyes reading the painted lids for their slower "
       "change",
   ],
   "scene": [
       "a farmhouse parlor at candle hour, secretary dark, wax "
       "trays rank and dry",
       "the oval portrait's varnish pooling toward her likeness, "
       "frame rope taut",
   ],
   "camera": [cam("D4", "A06", "F4")],
   "style": [STYLE,
             "the house hung a face and grew into hers",
             "candle gold over varnish brown"],
   "prose": ["no one repainted; the paint did it alone"]},
  ["gothic horror", "screaming portrait", "dust and cobwebs"],
  family="portrait-face", species="R33",
  situation="гостиная: портрет прабабки носит её черты, она сравнивает "
            "лицо к лицу при свече",
  action="держать подсвечник у плеча, сравнивать веко к веку с портретом",
  char_name="новая-13 · наследница дома",
  claimed=["ancestor portrait", "candlestick", "secretary desk"],
  pal="P192_BRONZE_COIL", light="LT09",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-053", "VM-014", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["EXPR-MIRROR-CRITIQUE"],
      "combination_refs": ["C33"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "смещение лица читается медленной подгонкой: тон портрета "
          "старый, линия лица её; сравнение — жестом, не рассказом")})

# P17 · MAIN · VOLT R+ · поилка: вода держит контур · water form RPLUS-163
S("P17", "R+", "stock-tank-water-outline",
  "ПОИЛКА ДЛЯ СКОТА НА ВЕЧЕРНЕЙ ДВОЙКЕ: она по пояс в корыте, вода "
  "держит её контур дольше удара сердца — плёнка повторяет линию "
  "плеч уже после того, как она сдвинулась; водная форма драпирует "
  "её как единственный носитель. НОСИТЕЛЬ R+: Water-Form Draping "
  "(RPLUS-163 — каталог 229, авторская заявка standalone): вода — "
  "носитель прикрытия, столб света от смога к закату. СУММА 10: "
  "НОСИТЕЛЬ 3 (вода на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(корыте в дворике) + ПОЗА 2 (полуоборот "
  "в воде) + КАМЕРА 1 + МАТЕРИАЛ 1 (вода против кожи) = 10.",
  ["вода запоминает её силуэт на один удар дольше",
   "корыто старше дома; вода — моложе её"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "well-water brown hair wrung up and dripping",
       "cattle-tank blue eyes, evening-cool",
       "sun-browned skin, water line pale at the collar",
   ],
   "body": [
       "tank-bath posture, shoulders turned against the rim",
   ],
   "wardrobe": [
       "the tank water sheeted over her bare chest, its film "
       "covering her nipples, a band of shadow from the caustics "
       "laid over her collarbones, no shirt in reach",
       "a knotted feed-sack towel at the rail, boots paired and "
       "dry beyond the trough",
   ],
   "weave": [
       "half-turned in the stock tank while the waterline holds her "
       "last outline + cowboy shot, mid-thigh up, trough rim "
       "below"],
   "action": [
       "her hand breaking the surface while the meniscus keeps her "
       "shoulder's line a beat longer",
       "her evening-cool eyes on the duplicate outline floating "
       "without her",
   ],
   "scene": [
       "a cattle stock tank at last light, fence shadows crossing "
       "the water, swarm flies gone",
       "the tank's caustics turning slow, water carrying the "
       "outline of a stance she has left",
   ],
   "camera": [cam("D4", "A13", "F2")],
   "style": [STYLE,
             "the water files her shape away for a heartbeat after "
             "she's gone",
             "dusk gold over water silver"],
   "prose": ["the tank remembers one more of her than the evening does"]},
  ["pond monster", "drowning horror", "livestock in frame"],
  family="water-form", species="R13",
  situation="поилка: вода держит её контур дольше удара сердца и "
            "драпирует как носитель",
  action="полуоборот в корыте, замечать запаздывающий контур воды",
  char_name="новая-14 · телятница",
  claimed=["water film carrier", "lingering outline", "stock tank"],
  pal="P199_RAINGLASS_BLUE", light="LT10",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-026", "VM-025", "VM-014"],
      "technique_ids": ["RPLUS-163"],
      "variant_refs": ["ML-WETFABRIC", "ML-SKIN-SURFACE"],
      "combination_refs": ["C35"],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "вода-форма читается носителем: плёнка на линии груди, "
          "контур отстаёт на удар; жуть — запаздыванием отражения, "
          "не глубиной")},
  extra=["no bra", "no bikini top"])

# P18 · MAIN · VOLT R · школьный автобус в проезде: она в каждом окне
S("P18", "R", "school-bus-windows-twin",
  "ШКОЛЬНЫЙ АВТОБУС ПРОЕЗЖАЕТ ПО ГРЕБНЮ: она стоит на обочине с "
  "рюкзаком — и в каждом окне салона сидит она, в той же кофте, с "
  "той же лентой; ни один ребёнок не смотрит. VOLT без носителя "
  "(заявка R): жуть тиража. СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(окна в ряд) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 (стекло салона) + "
  "АНОМАЛИЯ 2 = 8.",
  ["автобус везёт её копии по одному на окно",
   "водитель не считает пассажиров"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "roadside chestnut hair in a double knot, ribbon the colour "
       "of the bus line",
       "grey-slate eyes, waiting-room flat",
       "bus-dust tan skin, cheek bared to the gravel wind",
   ],
   "body": [
       "crossing-guard build, satchel strap double-wrapped",
   ],
   "wardrobe": [
       "a cardigan over a sports bra band, pleat-skirt road outfit at "
       "mid-thigh, collar pinned with the county ribbon, boyshorts "
       "beneath",
       "canvas rucksack with the water bottle clipped, boots "
       "gravel-dusted",
   ],
   "weave": [
       "standing at the shoulder as the bus passes window by window "
       "+ medium long shot, bus in profile"],
   "action": [
       "her flat eyes counting the windows and finding themselves "
       "already seated",
       "her hand giving the driver's course a small wave the seats "
       "return first",
   ],
   "scene": [
       "a gravel-crest road at the after-school hour, dust plume "
       "behind the bus",
       "each window holding her likeness in the same cardigan, "
       "nobody looking out",
   ],
   "camera": [cam("D5", "A03", "F2")],
   "style": [STYLE,
             "the route carries a copy for every window",
             "dust gold over glass grey"],
   "prose": ["the bus runs her like a lineup nobody asked for"]},
  ["crashed bus", "children screaming", "ghost driver"],
  family="bus-windows",
  situation="школьный автобус в проезде: она в каждом окне — и на "
            "обочине одновременно",
  action="стоять на обочине, считать окна с собой уже сидящей",
  char_name="новая-15 · староста остановки",
  claimed=["window copies", "county ribbon", "dust plume"],
  pal="P44_DESERT_NIGHT", light="LT05",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-014", "VM-035", "VM-041"],
      "technique_ids": [],
      "variant_refs": ["EXPR-DISTANT"],
      "combination_refs": ["C37"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "тираж читается: одинаковая фигура в ряду окон против "
          "единственной на обочине; ни один пассажир не смотрит")})

# P19 · MAIN · NICHE R · пугало в её шарфе
S("P19", "R", "scarecrow-wears-her-scarf",
  "КУКУРУЗНАЯ КРОМА: пугало встречает её шарфом — её собственным, "
  "красным, повязанным на соломенное горло тем же узлом, что она "
  "носит; шарф ещё тёплый на её шее одновременно. NICHE без "
  "носителя (заявка R): жуть владения вещью. СУММА 8: ЭКСПОЗИЦИЯ 2 "
  "+ КОМПОЗИЦИЯ 1 (крома и столб) + ПОЗА 2 (подача шарфа? нет — "
  "проверка узла) + КАМЕРА 1 + МАТЕРИАЛ 1 (солома и шерсть) + "
  "АНОМАЛИЯ 1 = 8.",
  ["узел тот же; руки не её",
   "шерсть помнит двоих сразу"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "harvest-red hair under a grey field cap",
       "dark-amber eyes, wind-narrowed",
       "corn-browned skin, wind burn at the collar",
   ],
   "body": [
       "field-hand build, shoulder set against the corn line",
   ],
   "wardrobe": [
       "a quilted field vest over a flannel shirt with a bra band "
       "underneath, boyshorts under the work jeans, sleeves reinforced "
       "at the elbows",
       "work jeans and mud boots, the second red scarf still at "
       "her throat",
   ],
   "weave": [
       "facing the scarecrow at the corn edge, her hand testing her "
       "own scarf's knot + wide field view, crop rows leading in"],
   "action": [
       "her fingers reading her scarf's twin knot on the straw "
       "throat, count and all",
       "her wind-narrowed eyes on the crossbar arms dressed in "
       "feed sacks",
   ],
   "scene": [
       "a corn line at dry-down, husks ticking, the scarecrow's "
       "post squared to the rows",
       "the red wool at the straw throat identical in knot and "
       "wear to her own",
   ],
   "camera": [cam("D6", "A02", "F1")],
   "style": [STYLE,
             "the field dressed its stand in her wardrobe",
             "husk gold over scarf red"],
   "prose": ["the scarecrow borrowed her knot and kept it tied right"]},
  ["murder of crows horror", "field fire", "hanged figure"],
  family="scarf-twin", genre="NICHE",
  situation="кукурузная крома: пугало носит её шарф тем же узлом, шарф "
            "остался и на ней",
  action="проверять узел шарфа на соломенном горле против своего",
  char_name="новая-16 · полевая",
  claimed=["twin red scarf", "straw throat knot", "scarecrow post"],
  pal="P12_AUTUMN_RUST", light="LT05",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-053", "VM-006", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C39"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "двойной шарф читается владением: узел и износ совпадают "
          "на соломе и на шее; жуть — узнаванием вещи")})

# P20 · MAIN · VOLT R · фотография проявляется с ней за спинами
S("P20", "R", "group-photo-develops-her",
  "ТЁМНАЯ КОМНАТА ПРИ ЛАМПЕ-ФИЛЬТРЕ: снимок с ярмарки в кювете "
  "проявляется — за спинами группы, у колеса обозрения, стоит она, "
  "хотя она не отходила от проявителя; она держит отпечаток щипцами. "
  "VOLT без носителя (заявка R): жуть появления. СУММА 8: "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (кювета/щипцы) + ПОЗА 1 + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 (эмульсия и латунь щипцов) + АНОМАЛИЯ 2 = 8.",
  ["в карточке её нет — и она есть",
   "эмульсия знает очередь на выход"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "darkroom-dark brown hair tucked under a print towel",
       "ruby-filtered grey eyes, developer-patient",
       "red-lamp skin, wrist stained faint at the cuff",
   ],
   "body": [
       "darkroom build, elbows in over the tray",
   ],
   "wardrobe": [
       "a rubber darkroom apron over a checked blouse with a bra band, "
       "boyshorts under the apron, sleeves rolled to the elbow",
       "print tongs in one glove, rubber gloves pairing on the "
       "rail",
   ],
   "weave": [
       "holding the developing print in the tray with tongs + "
       "medium close view over the tray, red safelight only"],
   "action": [
       "her tongs keeping the print submerged while her figure "
       "arrives at the ferris wheel behind the group",
       "her developer-patient eyes waiting for the face that "
       "should not fix",
   ],
   "scene": [
       "a darkroom under red safelight, trays ranked, print dryer "
       "humming",
       "the ferris-wheel group photo emerging, one extra standing "
       "at the axle shadow",
   ],
   "camera": [cam("D3", "A10", "F2")],
   "style": [STYLE,
             "the emulsion develops her attendance after the fact",
             "safelight red over developer black"],
   "prose": ["the print counted her in before the shutter did"]},
  ["blood in developer", "horror darkroom", "faceless photo"],
  family="photo-develops",
  situation="тёмная комната: на групповом снимке проявляется она за "
            "спинами, щипцы держат отпечаток",
  action="держать отпечаток щипцами в кювете, ждать чужое проявление",
  char_name="новая-17 · проявительница",
  claimed=["developing print", "extra figure", "red safelight"],
  pal="P136_FLOODLIGHT_POOL", light="LT09",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-006", "VM-005", "VM-053"],
      "technique_ids": [],
      "variant_refs": ["EXPR-EFFORT"],
      "combination_refs": ["C41"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "появление читается процессом: фигура за спинами "
          "отделяется от эмульсии шаг за шагом; жуть — химия, не "
          "гримаса")})

# P21 · MAIN · NICHE SFW · хоровая кассета: голос, которого она не писала
S("P21", "SFW", "choir-cassette-her-voice",
  "ХОРОВОЙ СБОР В ЧАС ТИШИНЫ: плёночная дека перематывает репетицию — "
  "в среднем голосе поёт она, хотя она стоит у пульта немая, палец "
  "на кнопке; она не писала этот голос. SFW: жуть плёнки без "
  "эротики. СУММА 5: КОМПОЗИЦИЯ 1 (дека и кафедра) + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (плёнка и буклеты) + АНОМАЛИЯ 1 = 5.",
  ["плёнка поёт за неё без спроса",
   "кассета помнит альт, которого не было"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "choir-tidy dark hair in a low clip, one strand escaping",
       "organ loft brown eyes, listening-wide",
       "parish-pale skin, candle warmth at the knuckles",
   ],
   "body": [
       "music-stand build, shoulders soft with listening",
   ],
   "wardrobe": [
       "a plain choir cassock-alb with a grey stole, hem at the "
       "ankles",
       "a cardigan folded over the lectern rail, headphones hanging "
       "at her collar",
   ],
   "weave": [
       "standing at the tape deck, thumb resting on the rewind "
       "key + medium shot, organ pipes behind"],
   "action": [
       "her lips sealed while the tape's middle voice carries her "
       "part without her",
       "her thumb on the key, letting the voice finish its verse "
       "before stopping it",
   ],
   "scene": [
       "a parish choir room at evening, hymn folders stacked, "
       "tape reels turning on the deck",
       "the cassette label handwritten with a practice date she "
       "missed",
   ],
   "camera": [cam("D4", "A09", "F2")],
   "style": [STYLE,
             "the tape learned her alto from somewhere she never sang",
             "candle gold over deck grey"],
   "prose": ["the middle voice is hers on a day she was elsewhere"]},
  ["screaming into tape", "broken deck", "religious horror imagery"],
  family="cassette-voice", genre="NICHE",
  situation="хоровая комната: кассета поёт её голосом, которого она не "
            "записывала",
  action="стоять у деки, держать палец на перемотке, не петь",
  char_name="новая-18 · хоровая",
  claimed=["tape deck", "her alto on tape", "rewind key"],
  pal="P101_ALIBI_LINEN", light="LT04",
  beat="quiet-victory", affect="level-calm",
  vr={"mechanic_ids": ["VM-053", "VM-049", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["EXPR-SHY"],
      "combination_refs": ["C43"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "голос на плёнке читается аномалией: она нема в кадре, "
          "кассета поёт её партией; тихая сцена, SFW")})

# P22 · MAIN · VOLT R+ · ночная заправка: отражение с чужими волосами · tape-93
S("P22", "R+", "night-pump-tape-glass-twin",
  "НОЧНАЯ ЗАПРАВКА СО СТЕКЛЯННЫМИ ДВЕРЯМИ БУТИКА: её отражение в дверном стекле "
  "носит другие волосы — длинные, с лентой, как у девушки на "
  "побелевшей открытке у кассы; под распахнутой джинсовой рубахой — "
  "тейп X, её единственный верх. НОСИТЕЛЬ R+: tape X (A2 — пол 93, "
  "единственный tape-якорь MAIN, 1/6 = 16.7% ≤ 30% soft). СУММА 10: "
  "НОСИТЕЛЬ 3 (тейп на линии груди) + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 "
  "(стекло/ночь) + ПОЗА 2 (у дверей) + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(матовый тейп против флуоресцента) = 10.",
  ["стекло носит чужую причёску",
   "тейп — её; отражение — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "highway black hair cropped to a pump-operator's tie-back",
       "fluorescent-blue eyes, night-shift flat",
       "forecourt-pale skin, pump-light sheen",
   ],
   "body": [
       "night-counter build, weight on one boot heel",
   ],
   "wardrobe": [
       "black nipple tape crossed in an X, tape on her bare chest "
       "under the open denim shirt, bare torso",
       "station slacks with a key-ring carabiner at the hip, no "
       "shirt underneath the work shirt",
   ],
   "weave": [
       "standing square to the store's glass door, reflection "
       "showing longer ribboned hair + upper body shot, waist up, "
       "forecourt night behind"],
   "action": [
       "her thumb on the door's push-bar, her flat eyes on the "
       "reflection's unfamiliar ribbon",
       "the pinned postcard of a fair-haired girl half-lit inside "
       "the door glass",
   ],
   "scene": [
       "a rural all-night gas station, canopy hum, pumps ticking "
       "their meters to zero",
       "moths at the canopy light, the store glass doubling her "
       "with borrowed hair",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the glass wears the hair the pumps never sold her",
             "fluorescent white over night black"],
   "prose": ["the door's twin kept a ribbon she never owned"]},
  ["convenience store robbery", "horror poster", "neon chaos"],
  family="pump-tape", species="R11",
  situation="ночная заправка: отражение в стекле двери носит чужие "
            "волосы, тейп X — единственный верх",
  action="держать ладонь на перекладине двери, читать чужую ленту в "
         "отражении",
  char_name="новая-19 · ночная операторша",
  claimed=["tape cross X", "glass twin's ribbon", "pump canopy"],
  pal="P91_MIDNIGHT_BODEGA", light="LT15",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-044", "VM-031", "VM-014"],
      "technique_ids": ["A2"],
      "variant_refs": ["ML-METAL", "EXPR-EFFORT"],
      "combination_refs": ["C42"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "тейп X читается полевым экспромтом прикрытия, отражение "
          "носит чужую причёску — аномалия и носитель в одном "
          "кадре; advisory честно несёт пол 93")})

# P23 · MAIN · NICHE PG-13 · парикмахерское зеркало: она со спины
S("P23", "PG-13", "barber-mirror-turned-away",
  "ПАРИКМАХЕРСКАЯ ПО ВЕЧЕРНИМ ЧАСАМ: она сидит в кресле лицом к "
  "зеркалу — а стекло показывает её со спины, затылком к себе; "
  "мастерской нет в кадре, накидка на плечах, щётка в руке. PG-13: "
  "заявка вербатим, тихая жуть ракурса. СУММА 6: ЭКСПОЗИЦИЯ 1 + "
  "КОМПОЗИЦИЯ 1 (кресло/зеркало) + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "(стекло и фланель) + АНОМАЛИЯ 1 = 6.",
  ["зеркало повернуло её раньше, чем она успела",
   "стекло показывает то, что должно быть за ним"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "auburn hair half-pinned for the evening, part-lines clean",
       "barber-lamp brown eyes, waiting-soft",
       "shop-pale skin, powder line at the jaw",
   ],
   "body": [
       "chair-still posture, elbows tucked to the cape",
   ],
   "wardrobe": [
       "a shop cape over a walking blouse and long skirt, "
       "paper strip at the collar",
       "one glove off, brush in the bare hand, bag at the chair "
       "leg",
   ],
   "weave": [
       "seated facing the glass, the mirror returning her back and "
       "nape + medium shot through the mirror, chair front true"],
   "action": [
       "her brush hand stilled mid-stroke while the glass shows her "
       "nape's pinned half",
       "her soft eyes meeting the turned-away crown that should be "
       "her front",
   ],
   "scene": [
       "an evening barber shop, chairs ranked, tonic bottles "
       "glinting, linoleum swept",
       "the one lit mirror showing her from behind, though the "
       "chair faces it plain",
   ],
   "camera": [cam("D4", "A06", "F4")],
   "style": [STYLE,
             "the glass serves the angle nobody sits for",
             "barber amber over mirror grey"],
   "prose": ["the mirror shows the nape the room is facing away from"]},
  ["scary clown barber", "mirror shattering", "gore shop"],
  family="mirror-turned", genre="NICHE",
  situation="парикмахерская: зеркало показывает её со спины, хотя она "
            "сидит к стеклу лицом",
  action="сидеть в кресле лицом к зеркалу, щётка замерла в руке",
  char_name="новая-20 · вечерняя клиентка",
  claimed=["turned mirror", "shop cape", "nape in glass"],
  pal="P106_VELVET_ALIBI", light="LT05",
  beat="deal", affect="level-calm",
  vr={"mechanic_ids": ["VM-014", "VM-011", "VM-035"],
      "technique_ids": [],
      "variant_refs": ["EXPR-SHY"],
      "combination_refs": ["C45"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "инверсия читается: отражение со спины против её фронта — "
          "один ясный конфликт ракурсов; жуть без гримасы, PG-13")})

# P24 · MAIN · NICHE R · rural party-line: её дыхание в чужой трубке
S("P24", "R", "party-line-her-breathing",
  "PARTY-LINE НА УХОДЯЩЕМ СВЕТЕ: она держит трубку у лестничного "
  "столба с переключателем линий — в медной линии соседей слышно её "
  "дыхание, хотя она молчит; её собственный рот закрыт, трубка "
  "только у уха. NICHE без носителя (заявка R): жуть общей линии. "
  "СУММА 8: ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 (столб/рычажки) + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 (бакелит и медь) + АНОМАЛИЯ 2 = 8.",
  ["линия дышит за неё в чужом доме",
   "медь держит её вздох втайне от неё"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "copper-wire blonde hair pinned with a telephone-eraser cap",
       "line-grey eyes, switchboard-calm",
       "sun-browned skin, ear warm from the handset",
   ],
   "body": [
       "switchboard build, shoulders set to the pole",
   ],
   "wardrobe": [
       "a lineworker's blouse with the party-line badge at the "
       "collar, bra band under it, boyshorts under the serviceable "
       "skirt",
       "a switch-pole lineman's belt at the hip, stool pushed "
       "aside",
   ],
   "weave": [
       "leaning at the switch pole, handset cupped to her ear + "
       "medium shot, junction box open beside"],
   "action": [
       "her mouth closed while her breath sounds on the neighbours' "
       "line, present and timed",
       "her switchboard-calm eyes on the lever for the party she "
       "did not lift",
   ],
   "scene": [
       "a farmhouse hall at dusk, the switchboard pole with its "
       "row of levers, brass IDs worn",
       "the junction box open, copper pairs colour-ranked, the "
       "breath on the wrong pair",
   ],
   "camera": [cam("D4", "A04", "F2")],
   "style": [STYLE,
             "the shared line keeps her breathing where she isn't",
             "copper gold over dusk brown"],
   "prose": ["her breath rides a pair of wires she never paid for"]},
  ["telephone horror demon", "screaming caller", "cut wires sparking"],
  family="party-line", genre="NICHE", species="R49",
  situation="party-line: её дыхание в чужой трубке, хотя она молчит у "
            "своего столба",
  action="держать трубку у уха, слушать своё дыхание в чужой линии",
  char_name="новая-21 · связистка хутора",
  claimed=["party-line switch", "copper pairs", "her breath on wire"],
  pal="P268_DUSK_BINDING", light="LT05",
  beat="deal", affect="cold-read",
  vr={"mechanic_ids": ["VM-053", "VM-048", "VM-029"],
      "technique_ids": [],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C47"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "дыхание на чужой паре читается аномалией линии: она "
          "молча в кадре, звук живёт в проводах — жуть без "
          "источника")})

# ================================================================ EXP P25–P33
# (девять одиночных проб: один слот = один вопрос = одна переменная;
#  пар, дублей и A/B-триплетов НЕТ — новая схема question/pos_expression/
#  falsification, pos_expression обязан жить в POS дословно)

# P25 · EXP · R+ · ПРОБА «ЗАДЕРЖКА ОТРАЖЕНИЯ» (R50 Nine-tails-kin)
S("P25", "R+", "exp-reflection-lag-print",
  "EXP-ПРОБА ЗАДЕРЖКИ ОТРАЖЕНИЯ: проверочный коридор с шевальным "
  "стеклом; она поднимает руку, отражение отвечает полтактом позже. "
  "ВОПРОС: читается ли полтактная задержка отражения как вторая "
  "фигура, не как глитч. ПЕРЕМЕННАЯ — фраза лага в POS (дословно); "
  "носитель-прикрытие — компактный снимок у груди (A5). СУММА 9: "
  "НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 = 9.",
  ["стекло опаздывает ровно на полтакта",
   "снимок у груди старше зеркала"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "raven-black hair in a verifier's low knot, one tail ribbon "
       "kept",
       "testing-grey eyes, stopwatch-flat",
       "neutral lab-pale skin",
   ],
   "body": [
       "verifier build, stance square to the glass",
   ],
   "wardrobe": [
       "a compact single print held to her bare chest, its corner "
       "covering her nipples, bare skin visible around the print's "
       "edges, bare torso",
       "plain test shorts at the hip, stopwatch lanyard doubled at "
       "her neck",
   ],
   "weave": [
       "arm raised mid-count before the cheval glass, her reflection "
       "lagging a half-beat behind her motion + upper body shot, "
       "waist up, corridor glass behind"],
   "action": [
       "her raised hand already falling while the glass's hand is "
       "still rising",
       "her stopwatch-flat eyes on the gap between the two wrists",
   ],
   "scene": [
       "a test corridor with one tall cheval glass, floor marks "
       "taped, chalk timer squares",
       "the print at her chest showing a ribboned girl the glass "
       "never met",
   ],
   "camera": [cam("D3", "A11", "F2")],
   "style": [STYLE,
             "one motion, two clocks, and the glass runs slow",
             "corridor grey over print sepia"],
   "prose": ["the mirror answers a half-beat late, like a hired twin"]},
  ["glitch art effects", "double exposure chaos", "horror mirror"],
  family="mirror-lag-probe", species="R50", genre="EXP",
  situation="проба: задержка отражения на полтакта против компактного "
            "снимка у груди",
  action="поднять руку у шевального стекла, считать полтакт рассинхрона",
  char_name="эксп-01 · верификаторша зеркал",
  claimed=["compact single print", "lagging reflection", "cheval glass"],
  hyp=exp_hyp(
      "T5-56-E1-reflection-lag", "mirror-lag-probe",
      statement=(
          "Задержка отражения на полтакт может читаться в аниме-рендере "
          "как вторая фигура (живой дубль), а не как артефакт."
      ),
      variable="полтактная задержка отражения (фраза лага в POS)",
      control=(
          "единственная фигура в кадре; носитель-прикрытие — снимок "
          "у груди; стекло одно"
      ),
      expectation=(
          "рассинхрон рук читается глазом: одна фаза движения против "
          "другой, вторая фигура живёт в стекле"
      ),
      criterion=(
          "вторая рука в отражении в иной фазе движения, чем её "
          "собственная; зазор различим без замедления"
      ),
      failure=(
          "отражение сливается в дубль без рассинхрона, либо "
          "рассинхрон читается глитчем/ошибкой кадра, а не фигурой"
      ),
      amplifiers=["single hard corridor light", "taped floor marks",
                  "straight-on camera", "plain backdrop"],
      reference_signature="single-case probe · отражение-лаг",
      primary_variable="полтактная задержка отражения",
      controlled_variables=[
          "персонаж (эксп-01)", "поза у стекла", "камера D3×A02×F2",
          "свет коридора", "носитель-снимок у груди", "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="компактный снимок у груди (A5)",
      expected_result=(
          "лаг читается как вторая фигура: фазы рук различимы, "
          "лицо отражения — её же"
      ),
      failure_conditions=(
          "отражение в той же фазе (лаг не отрендерился) либо "
          "рассинхрон выглядит дефектом генерации"
      ),
      readability_criteria=(
          "рассинхрон wrists различим на первый взгляд; снимок не "
          "съедает сцену"
      ),
      author_inspect=(
          "сравнить фазы рук; свободная форма: живой ли дубль"
      ),
      question=(
          "читается ли полтактная задержка отражения как вторая "
          "фигура, а не как артефакт кадра"
      ),
      pos_expression="her reflection lagging a half-beat behind her motion",
      falsification=(
          "отражение в фазе с ней ИЛИ рассинхрон читается глитчем, "
          "а не присутствием — гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-014", "VM-011", "VM-053"],
      "technique_ids": ["A5"],
      "variant_refs": ["EXPR-NEUTRAL-TASK"],
      "combination_refs": ["C12"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "лаг отрендерен и читается второй фигурой; снимок у груди "
          "несёт прикрытие; одна переменная — фраза лага в POS")},
  pose=POSE_POOL.pop(0), pal="P135_EMBER_STUDY", light="LT08",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P26 · EXP · R+ · ПРОБА «ЧУЖОЙ СИЛУЭТ ТЕНИ»
S("P26", "R+", "exp-shadow-outline-mismatch",
  "EXP-ПРОБА ЧУЖОГО СИЛУЭТА: контрольный борт с одной лампой; тень на "
  "стене носит чужой силуэт — уже в плечах, коса ниже, — пока она "
  "стоит прямо. ВОПРОС: читается ли несовпадение тени как «тень "
  "помнит другую». ПЕРЕМЕННАЯ — чужой силуэт тени в POS; "
  "носитель-прикрытие — тень-полоса на груди (A7). СУММА 9: НОСИТЕЛЬ "
  "3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "= 9.",
  ["тень уже в плечах; она — нет",
   "коса в тени длиннее её стрижки"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "dark bob cut blunt at the jaw, nothing plaited in it",
       "lamp-grey eyes, inventory-flat",
       "plain test-pale skin",
   ],
   "body": [
       "control build, spine square to the board",
   ],
   "wardrobe": [
       "a band of shadow across her bare chest, the lamp's hard dark "
       "covering her nipples, no shirt underneath",
       "plain test shorts, chalk marks at her feet for scale",
   ],
   "weave": [
       "standing square to the lamp while her shadow wearing another "
       "girl's outline holds the board + upper body shot, figure and "
       "shadow both in frame"],
   "action": [
       "her arms level at her sides while the shadow's arms sit "
       "lower and heavier",
       "her inventory-flat eyes reading the braid line her jaw "
       "never owned",
   ],
   "scene": [
       "a single-lamp test board, chalk grid lines, blank wall "
       "behind",
       "the shadow's braid pasted where her bob ends, one clear "
       "wrong shape",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the lamp pays one girl; the wall remembers another",
             "lamp white over wall grey"],
   "prose": ["the outline on the board wears a braid she never cut"]},
  ["shadow monster", "two girls", "double exposure"],
  family="shadow-outline-probe", genre="EXP",
  situation="проба: тень носит чужой силуэт против её прямой стойки, "
            "тень-полоса — носитель",
  action="стоять ровно к лампе, читать чужую косу в своей тени",
  char_name="эксп-02 · инвентаризаторша тени",
  claimed=["foreign shadow outline", "lamp band", "chalk grid"],
  hyp=exp_hyp(
      "T5-56-E2-shadow-outline", "shadow-outline-probe",
      statement=(
          "Несовпадение силуэта тени (чужие плечи/коса) читается как "
          "«тень помнит другую девушку» без второй фигуры в кадре."
      ),
      variable="чужой силуэт тени (фраза в POS)",
      control=("одна фигура, одна лампа, ровная стойка; носитель — "
                "тень-полоса на груди"),
      expectation=(
          "зритель видит чужую форму в тени при одной фигуре в "
          "кадре: жуть без второй девушки"
      ),
      criterion=(
          "тень различимо не её: линия плеч/косы не совпадает с "
          "фигурой; несоответствие читается сразу"
      ),
      failure=(
          "тень точная копия её позы ИЛИ искажение выглядит ошибкой "
          "рендера, а не чужой формой"
      ),
      amplifiers=["single hard lamp", "chalk grid reference",
                  "straight-on camera"],
      reference_signature="single-case probe · чужой-силуэт",
      primary_variable="несовпадение силуэта тени",
      controlled_variables=[
          "персонаж (эксп-02)", "стойка к борту", "камера D6×A02×F3",
          "лампа борта", "тень-полоса на груди", "палитра",
      ],
      pose_camera="D6×A02×F3 (одиночная проба)",
      carrier="тень-полоса на груди (A7)",
      expected_result=(
          "чужой контур в тени читается без второй фигуры; "
          "тень-носитель держит линию груди"
      ),
      failure_conditions=(
          "тень копирует её ИЛИ контур в тени не отличим от "
          "случайного искажения"
      ),
      readability_criteria=(
          "коса/плечи в тени против её стрижки/плеч — разница "
          "называется вслух без подсказки"
      ),
      author_inspect=("свободная форма: чья форма в тени?"),
      question=(
          "читается ли несовпадение тени как память о другой "
          "девушке, без второй фигуры"
      ),
      pos_expression="her shadow wearing another girl's outline",
      falsification=(
          "тень совпадает с её формой ИЛИ нечитаемо искажена — "
          "проба не состоялась"
      )),
  vr={"mechanic_ids": ["VM-014", "VM-030", "VM-044"],
      "technique_ids": ["A7"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C30"],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "чужой силуэт в тени отрендерен и читается; тень-полоса "
          "несёт прикрытие; одна переменная — силуэт в POS")},
  pose=POSE_POOL.pop(0), pal="P168_INK_SILVER", light="LT01",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P27 · EXP · R+ · ПРОБА «ШОВ КОЖИ» (заёмная форма почти сходится)
S("P27", "R+", "exp-skin-seam-bandage",
  "EXP-ПРОБА ШВА КОЖИ: примерочная кабина с трюмо; по её ключице "
  "идёт полутоновый шов — кожа левее чуть теплее, правее чуть "
  "холоднее, граница видна под лампой. ВОПРОС: читается ли шов "
  "тона кожи как «форма заёмная» без гримасы и шрамов. ПЕРЕМЕННАЯ — "
  "шов в POS; носитель — полоса бинтов на груди (A29). СУММА 9: "
  "НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 = 9.",
  ["кожа левее — чужая половинка",
   "шов идёт там, где кончается «её» тон"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "neutral brown hair pinned flat for measurement",
       "fitting-room grey eyes, tape-measure calm",
       "a half-tone seam of mismatched skin at her collarbone",
   ],
   "body": [
       "fitting build, shoulders set for the mirror",
   ],
   "wardrobe": [
       "a bandage across her bare chest, its straps covering her "
       "nipples, bare torso",
       "plain fitting shorts, measure tape hung at her neck",
   ],
   "weave": [
       "turning her jaw to the mirror lamp to read the seam + upper "
       "body shot, waist up, trumeau before her"],
   "action": [
       "her fingertip tracing the seam's line without crossing it",
       "her tape-measure calm reading the two tones of one skin",
   ],
   "scene": [
       "a fitting booth with one warm bulb and a trumeau mirror, "
       "pins racked in the cushion",
       "the seam visible only where the bulb grazes her collarbone",
   ],
   "camera": [cam("D3", "A11", "F2")],
   "style": [STYLE,
             "the borrowed half of her face is a half-tone late",
             "booth warmth over two-tone skin"],
   "prose": ["her skin changes stewardship at the collarbone"]},
  ["scar horror", "stitches", "gore seam"],
  family="skin-seam-probe", genre="EXP",
  situation="проба: полутоновый шов кожи по ключице против полосы "
            "бинтов на груди",
  action="повернуть подбородок к лампе, вести пальцем по шву не "
         "пересекая",
  char_name="эксп-03 · примерочница",
  claimed=["skin seam", "bandage strips", "trumeau mirror"],
  hyp=exp_hyp(
      "T5-56-E3-skin-seam", "skin-seam-probe",
      statement=(
          "Полутоновый шов тона кожи (заёмная половина) читается как "
          "аномалия заёмной формы без шрама и гримасы."
      ),
      variable="полутоновый шов кожи (фраза в POS)",
      control=("одна кожа, одна лампа; носитель — бинты на груди; "
                "шов один"),
      expectation=(
          "разница тонов читается как «половина лица/тела чужая», "
          "не как дефект света"
      ),
      criterion=(
          "граница тонов различима под лампой и не выглядит "
          "шрамом/повреждением"
      ),
      failure=(
          "шов не отрендерился (тон единый) ИЛИ выглядит шрамом, "
          "ожогом, гримом"
      ),
      amplifiers=["single warm bulb", "trumeau doubling",
                  "close collar framing"],
      reference_signature="single-case probe · шов-кожи",
      primary_variable="полутоновый шов тона кожи",
      controlled_variables=[
          "персонаж (эксп-03)", "поворот подбородка",
          "камера D3×A02×F2", "тёплая лампа", "бинты на груди",
          "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="полоса бинтов на груди (A29)",
      expected_result=(
          "шов читается сменой тона по ключице: заёмная половина "
          "различима без ужаса"
      ),
      failure_conditions=(
          "тон кожи цельный ИЛИ граница выглядит медицинской "
          "травмой"
      ),
      readability_criteria=(
          "два тона различимы при одном свете; граница тонкая, не "
          "кровавая"
      ),
      author_inspect=("свободная форма: чья половина лица?"),
      question=(
          "читается ли полутоновый шов кожи как заёмная половина "
          "формы, без травмы"
      ),
      pos_expression="a half-tone seam of mismatched skin at her collarbone",
      falsification=(
          "шов невидим ИЛИ читается травмой — гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-003", "VM-053", "VM-044"],
      "technique_ids": ["A29"],
      "variant_refs": ["SKIN-TONAL-TRANS"],
      "combination_refs": ["C14"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "шов отрендерен полутоном и читается заёмной половиной; "
          "бинты несут прикрытие; одна переменная — шов в POS")},
  pose=POSE_POOL.pop(0), pal="P223_BONE_INLAY_PALE", light="LT11",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P28 · EXP · R+ · ПРОБА «ЧУЖИЕ СЛЕДЫ» (R53 Rabbit-kin)
S("P28", "R+", "exp-foreign-footprints",
  "EXP-ПРОБА ЧУЖИХ СЛЕДОВ: амбарная аллея с побелённым полом; следы "
  "чужих ботинок напечатаны ВПЕРЕДИ её шагов — протектор не её "
  "стелек, шаг её. ВОПРОС: читается ли опережение следов как "
  "«дорога уже помнит её». ПЕРЕМЕННАЯ — следы в POS; носитель — "
  "шнурки ботинок петлёй по груди (A6). СУММА 9: НОСИТЕЛЬ 3 + "
  "ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["протектор не её; линия — её",
   "пол знает маршрут раньше ног"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "pale wheat hair in a barn plait, ears notched at the tips",
       "snow-flat grey eyes, aisle-calm",
       "floor-pale skin, boot-dust at the ankles",
   ],
   "body": [
       "aisle build, stride true on the chalk line",
   ],
   "wardrobe": [
       "her found boots' laces looped as a single strap across her "
       "bare chest, the leather lace covering her nipples, bare "
       "torso",
       "plain aisle shorts, chalk lines struck to heel-toe",
   ],
   "weave": [
       "mid-stride down the whitened aisle, footprints of someone "
       "else's shoes printed ahead of her steps + cowboy shot, aisle "
       "lead room to the tread marks"],
   "action": [
       "her heel landing inside the print ahead of her own toes",
       "her aisle-calm eyes on the tread pattern her boots never "
       "cut",
   ],
   "scene": [
       "a whitewashed barn aisle, chalk grid for stride, nothing "
       "else on the floor",
       "the printed tread deep and fresh ahead, matching her pace "
       "but not her sole",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "the floor walks her footsteps before her boots do",
             "whitewash white over print grey"],
   "prose": ["the aisle learned her route in someone else's shoes"]},
  ["mud horror", "following crowd", "bloody footprints"],
  family="footprints-probe", species="R53", genre="EXP",
  situation="проба: чужие следы напечатаны впереди её шагов по "
            "побелённой аллее, шнурки-петля — носитель",
  action="идти по аллее, ставить пятку в чужой отпечаток впереди",
  char_name="эксп-04 · аллейная",
  claimed=["prints ahead", "boot-lace strap", "chalk grid"],
  hyp=exp_hyp(
      "T5-56-E4-foreign-footprints", "footprints-probe",
      statement=(
          "Опережающие следы чужой обуви читаются как «пол помнит "
          "маршрут» без второй фигуры."
      ),
      variable="чужие следы впереди её шагов (фраза в POS)",
      control=("одна идущая, ровный шаг, пустой пол; носитель — "
                "шнурки по груди"),
      expectation=(
          "следы читаются идущими ей навстречу во времени: "
          "опережение, не преследование"
      ),
      criterion=(
          "чужой протектор различим и направлен ТУДА же, куда она "
          "идёт — впереди её"
      ),
      failure=(
          "следы за ней ИЛИ протектор не отличим от её стелек, "
          "ИЛИ следы сливаются в грязь"
      ),
      amplifiers=["whitewashed floor", "chalk stride grid",
                  "empty aisle"],
      reference_signature="single-case probe · чужие-следы",
      primary_variable="опережение чужих следов",
      controlled_variables=[
          "персонаж (эксп-04)", "ровный шаг", "камера D6×A02×F1",
          "белёный пол", "шнурки-носитель", "палитра",
      ],
      pose_camera="D6×A02×F1 (одиночная проба)",
      carrier="шнурки ботинок петлёй по груди (A6)",
      expected_result=(
          "опережение читается: чужой протектор впереди её стелек "
          "на её линии"
      ),
      failure_conditions=(
          "следы позади, неотличимы или отсутствуют — проба не "
          "состоялась"
      ),
      readability_criteria=(
          "направление и протектор следов различимы без "
          "интерпретации"
      ),
      author_inspect=("свободная форма: куда ведут следы?"),
      question=(
          "читается ли опережение чужих следов как память пола о "
          "её маршруте"
      ),
      pos_expression="footprints of someone else's shoes printed ahead of her steps",
      falsification=(
          "следы не отрендерились ИЛИ читаются её собственными — "
          "гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-006", "VM-017", "VM-044"],
      "technique_ids": ["A6"],
      "variant_refs": ["ML-METAL"],
      "combination_refs": ["C15"],
      "route_refs": ["RT-08"],
      "expected_outcome": (
          "чужие следы впереди отрендерены и читаются; шнурки несут "
          "прикрытие; одна переменная — следы в POS")},
  pose=POSE_POOL.pop(0), pal="P262_MOSS_LINE", light="LT08",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P29 · EXP · R+ · ПРОБА «ЛИЦО В ТЁМНОМ СТЕКЛЕ»
S("P29", "R+", "exp-pane-face-handbra",
  "EXP-ПРОБА ЛИЦА В СТЕКЛЕ: тёмная оконная витрина пустой лавки; её "
  "лицо уже ждёт в тёмном стекле, пока она сама прижимает ладони к "
  "холоду. ВОПРОС: читается ли лицо в стекле как её присутствие "
  "раньше неё. ПЕРЕМЕННАЯ — лицо в стекле в POS; носитель — ладони "
  "на груди (A1). СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ "
  "1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["лицо в стекле без дыхания",
   "стекло тёплое там, где она ещё не была"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "streetlamp-brown hair loose, ends lifting in the draught",
       "window-grey eyes, unhurried",
       "night-cool pale skin, breath fog faint",
   ],
   "body": [
       "forecourt build, weight to the balls of her feet",
   ],
   "wardrobe": [
       "her palms covering her nipples against the cold pane, on "
       "bare skin, no shirt underneath",
       "plain night shorts, cardigan hanging off one elbow",
   ],
   "weave": [
       "pressing her bare chest to the glass, her face already "
       "waiting in the dark pane + upper body shot, waist up, pane "
       "filling the frame"],
   "action": [
       "her palms flat to the glass while the pane face looks out "
       "calm and early",
       "her unhurried eyes finding the face in the window at home "
       "there before her knuckles",
   ],
   "scene": [
       "an empty shopfront at night, window dark, street lamp the "
       "only key",
       "her breath fogging the pane below the waiting face, moths "
       "tumbling at the lamp",
   ],
   "camera": [cam("D3", "A10", "F2")],
   "style": [STYLE,
             "the window got home first and took her face with it",
             "streetlamp amber over pane black"],
   "prose": ["the glass has been holding her face since the lamp was lit"]},
  ["smashing glass", "horror shopfront", "screaming face"],
  family="pane-face-probe", genre="EXP",
  situation="проба: её лицо ждёт в тёмном стекле витрины, ладони на "
            "груди у холодного стекла",
  action="прижать ладони и грудь к холодному стеклу, встретить лицо в "
         "стекле",
  char_name="эксп-05 · ночная прохожая",
  claimed=["pane face", "cold glass", "street lamp"],
  hyp=exp_hyp(
      "T5-56-E5-pane-face", "pane-face-probe",
      statement=(
          "Лицо, ждущее в тёмном стекле до прибытия фигуры, читается "
          "как её присутствие-опережение."
      ),
      variable="лицо в тёмном стекле (фраза в POS)",
      control=("одна фигура; носитель — ладони на груди; стекло "
                "одно, тёмное"),
      expectation=(
          "лицо в стекле её же и приходит раньше тела; зритель "
          "читает «она уже здесь»"
      ),
      criterion=(
          "лицо в стекле узнаваемо её при том, что её фактическое "
          "лицо повёрнуто к стеклу"
      ),
      failure=(
          "лицо в стекле отсутствует, двоится случайно ИЛИ читается "
          "чужим монстром"
      ),
      amplifiers=["single street lamp", "dark empty pane",
                  "breath fog cue"],
      reference_signature="single-case probe · лицо-в-стекле",
      primary_variable="опережающее лицо в стекле",
      controlled_variables=[
          "персонаж (эксп-05)", "пресс к стеклу", "камера D3×A02×F2",
          "уличный фонарь", "ладони-носитель", "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="ладони на груди у стекла (A1)",
      expected_result=(
          "лицо в стекле читается её и ранним; ладони несут "
          "прикрытие"
      ),
      failure_conditions=(
          "в стекле пусто ИЛИ лицо не её — гипотеза снята"
      ),
      readability_criteria=(
          "два лица различимы: в стекле и живое; стекло-лицо "
          "спокойно"
      ),
      author_inspect=("свободная форма: кто раньше?"),
      question=(
          "читается ли лицо в тёмном стекле как её присутствие "
          "раньше неё самой"
      ),
      pos_expression="her face already waiting in the dark pane",
      falsification=(
          "лица в стекле нет ИЛИ оно не её — гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-014", "VM-042", "VM-003"],
      "technique_ids": ["A1"],
      "variant_refs": ["CNT-ENV-PARTNER"],
      "combination_refs": ["C26"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "лицо-в-стекле отрендерено и читается опережением; "
          "ладони несут прикрытие; одна переменная — лицо в POS")},
  pose=POSE_POOL.pop(0), pal="P52_MEIJI_DUSK", light="LT02",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P30 · EXP · R+ · ПРОБА «ТЕНЬ-ГАРДИК ПОЛУЧАЕТСЯ?» (R18 Gargoyle-kin)
S("P30", "R+", "exp-living-shadow-carrier",
  "EXP-ПРОБА ТЕНИ-НОСИТЕЛЯ: пустой двор под одной лампой; полоса "
  "живой тени — ЕЁ ЕДИНСТВЕННЫЙ ВЕРХ, держит линию груди как "
  "осознанное прикрытие. ВОПРОС: читается ли тень-полоса как "
  "намеренный носитель, а не как дефект освещения. ПЕРЕМЕННАЯ — "
  "тень-полоса в POS (дословно); камера держит полосу в кадре. "
  "СУММА 9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + "
  "КАМЕРА 1 + МАТЕРИАЛ 1 = 9.",
  ["тень одета намерением",
   "лампа честная; тень — нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "curb-grey hair cropped to the lamp's liking",
       "yard-brown eyes, patient",
       "dusk-pale skin, lamp sheen at the shoulder",
   ],
   "body": [
       "yard build, shoulders square to the lamp",
   ],
   "wardrobe": [
       "a band of shadow covering her nipples across her bare "
       "chest, the living dark holding the line, bare torso",
       "plain yard shorts, lamp post the only tailor",
   ],
   "weave": [
       "standing in the lamp's throw, the shadow band deliberate "
       "across her chest + upper body shot, waist up, lamp in "
       "frame edge"],
   "action": [
       "her hand passing through the band's edge to test where "
       "light stops obeying",
       "her patient eyes down at the dark that fits her body's line",
   ],
   "scene": [
       "an empty yard under one street lamp, gates shut, no "
       "spectators",
       "the shadow band lying flat and deliberate, unlike the "
       "gates' ragged shade",
   ],
   "camera": [cam("D3", "A02", "F2")],
   "style": [STYLE,
             "the lamp means well; the dark takes sides",
             "lamp gold over deliberate black"],
   "prose": ["the shadow chooses where to end, and it ends like a hem"]},
  ["public street crowd", "shadow monster horror", "clothing damage"],
  family="living-shadow-probe", species="R18", genre="EXP",
  situation="проба: тень-полоса — единственный верх, держит линию "
            "груди как осознанный носитель",
  action="стоять в свете фонаря, проверять край тени-полосы ладонью",
  char_name="эксп-06 · дворовая проба",
  claimed=["living shadow band", "single lamp", "deliberate dark"],
  hyp=exp_hyp(
      "T5-56-E6-living-shadow-carrier", "living-shadow-probe",
      statement=(
          "Полоса живой тени читается как намеренный standalone-"
          "носитель прикрытия (RPLUS-164), не как ошибка света."
      ),
      variable="тень-полоса на линии груди (фраза в POS)",
      control=("одна лампа, один двор, пустая рамка; носитель — "
                "тень"),
      expectation=(
          "тень держит линию груди как крой: граница ровная, "
          "поведение осознанное"
      ),
      criterion=(
          "тень-полоса читается прикрытием намерения; граница "
          "отличается от случайной тени ворот"
      ),
      failure=(
          "тень выглядит утечкой освещения ИЛИ линия груди "
          "не закрыта"
      ),
      amplifiers=["single lamp source", "empty yard",
                  "edge-of-frame lamp cue"],
      reference_signature="single-case probe · тень-носитель",
      primary_variable="тень-полоса как носитель",
      controlled_variables=[
          "персонаж (эксп-06)", "стойка в свете", "камера D3×A02×F2",
          "один фонарь", "пустой двор", "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="полоса живой тени (RPLUS-164)",
      expected_result=(
          "тень-полоса читается кроем: ровная граница, намеренная "
          "посадка"
      ),
      failure_conditions=(
          "тень читается браком света ИЛИ не держит прикрытие"
      ),
      readability_criteria=(
          "граница полосы различима от случайных теней двора"
      ),
      author_inspect=("свободная форма: крой или брак?"),
      question=(
          "читается ли тень-полоса как намеренный носитель "
          "прикрытия, а не дефект света"
      ),
      pos_expression="a band of shadow covering her nipples",
      falsification=(
          "тень не отрендерилась полосой ИЛИ читается артефактом "
          "освещения — гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-014", "VM-030", "VM-044"],
      "technique_ids": ["RPLUS-164", "A7"],
      "variant_refs": ["ML-SKIN-SURFACE"],
      "combination_refs": ["C30"],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "тень-полоса отрендерена и читается кроем; одна "
          "переменная — тень в POS")},
  pose=POSE_POOL.pop(0), pal="P187_BONE_PORCELAIN", light="LT01",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P31 · EXP · R+ · ПРОБА «ВОДА-ДРАПИРОВКА»
S("P31", "R+", "exp-water-form-carrier",
  "EXP-ПРОБА ВОДЫ-ДРАПИРОВКИ: пруб-кювета у шлюза; вода покрывает "
  "её грудь плёнкой-носителем и держит её контур. ВОПРОС: читается "
  "ли водная форма как осознанный носитель (RPLUS-163), а не "
  "мокрое бельё. ПЕРЕМЕННАЯ — вода-контур в POS (дословно). СУММА "
  "9: НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 "
  "+ МАТЕРИАЛ 1 = 9.",
  ["вода одета формой её груди",
   "плёнка держит контур, не ткань"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "sluice-green hair wet-slicked back",
       "water-grey eyes, patient as a lock",
       "wet-pale skin, waterline at the collar",
   ],
   "body": [
       "sluice build, hips braced at the trough's rim",
   ],
   "wardrobe": [
       "the sluice water holding her outline over her bare chest, "
       "its film covering her nipples, bare torso",
       "a band of shadow from the lock gate laid across her "
       "collarbones, nothing dry in reach",
   ],
   "weave": [
       "standing waist-deep in the lock trough, the water's outline "
       "holding her shape + cowboy shot, mid-thigh up, gate behind"],
   "action": [
       "her fingers dragging the surface while the film keeps her "
       "outline a beat longer",
       "her patient eyes on the duplicate contour the water "
       "refuses to spill",
   ],
   "scene": [
       "a lock keeper's trough at last light, gates shut, water "
       "still and green",
       "the waterline carrying her outline against the gate's "
       "shadow band",
   ],
   "camera": [cam("D4", "A13", "F2")],
   "style": [STYLE,
             "the water took her measure and kept the receipt",
             "sluice green over wet silver"],
   "prose": ["the film knows her outline better than the light does"]},
  ["flood horror", "drowning", "whirlpool"],
  family="water-form-probe", genre="EXP",
  situation="проба: вода-плёнка — носитель на линии груди и держит "
            "её контур у шлюза",
  action="стоять по пояс в жёлобе шлюза, вести пальцами по плёнке",
  char_name="эксп-07 · шлюзовая",
  claimed=["water film carrier", "held outline", "lock trough"],
  hyp=exp_hyp(
      "T5-56-E7-water-form-carrier", "water-form-probe",
      statement=(
          "Водная драпировка читается как осознанный standalone-"
          "носитель прикрытия (RPLUS-163): плёнка держит контур "
          "и линию груди."
      ),
      variable="вода-контур на груди (фраза в POS)",
      control=("один водоём, один свет; носитель — вода; ткань "
                "отсутствует"),
      expectation=(
          "вода читается кроем-плёнкой: глянцевая граница, "
          "посадка по форме"
      ),
      criterion=(
          "плёнка воды различима как прикрытие намерения; контур "
          "держится после движения"
      ),
      failure=(
          "вода читается просто мокростью ИЛИ прикрытие не "
          "держится"
      ),
      amplifiers=["single lock light", "still green water",
                  "gate shadow band"],
      reference_signature="single-case probe · вода-форма",
      primary_variable="вода-плёнка как носитель",
      controlled_variables=[
          "персонаж (эксп-07)", "стойка по пояс", "камера D4×A02×F2",
          "свет шлюза", "вода-носитель", "палитра",
      ],
      pose_camera="D4×A02×F2 (одиночная проба)",
      carrier="вода-плёнка (RPLUS-163)",
      expected_result=(
          "вода-плёнка читается кроем: граница и посадка "
          "различимы; контур отстаёт"
      ),
      failure_conditions=(
          "вода не держит форму ИЛИ прикрытие сливается в мокрое "
          "пятно"
      ),
      readability_criteria=(
          "граница воды по груди различима от случайной мокрой "
          "кожи"
      ),
      author_inspect=("свободная форма: крой или мокрость?"),
      question=(
          "читается ли водная драпировка как осознанный носитель, "
          "а не мокрое бельё"
      ),
      pos_expression="water holding her outline over her bare chest",
      falsification=(
          "вода не отрендерилась плёнкой ИЛИ читается тряпкой — "
          "гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-026", "VM-025", "VM-014"],
      "technique_ids": ["RPLUS-163"],
      "variant_refs": ["ML-WETFABRIC", "ML-SKIN-SURFACE"],
      "combination_refs": ["C35"],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "вода-носитель отрендерена и читается кроем; одна "
          "переменная — вода-контур в POS")},
  pose=POSE_POOL.pop(0), pal="P266_FLOODED_VERDIGRIS", light="LT10",
  beat="deal", affect="level-calm",
  extra=["no bra", "no bikini top"])

# P32 · EXP · R+ · ПРОБА «ТЕЙП ПОД НОЧНЫМ СТЕКЛОМ»
S("P32", "R+", "exp-night-tape-deliberate",
  "EXP-ПРОБА ТЕЙП-ЯКОРЯ: ночная витрина с флуоресцентной рамой; "
  "чёрный тейп-X на её груди под распахнутой рубахой — единственный "
  "верх, прочитывается ли как осознанное прикрытие при нелюдском "
  "свете. ВОПРОС: держит ли тейп читаемость «намеренности» вне "
  "студии. ПЕРЕМЕННАЯ — тейп-X в POS (дословно). СУММА 9: НОСИТЕЛЬ "
  "3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + МАТЕРИАЛ 1 "
  "= 9. Advisory честно несёт пол 93.",
  ["флуоресцент не спорит с матовым тейпом",
   "крой виден и там, где нет дневного света"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "night-black hair tied to a pump-crew's band",
       "fluorescent-grey eyes, closing-shift flat",
       "night-pale skin, tube sheen at the jaw",
   ],
   "body": [
       "closing-shift build, shoulders easy at the door",
   ],
   "wardrobe": [
       "black nipple tape crossed in an X, the tape on her bare "
       "chest deliberate under the open shirt, bare torso",
       "station slacks, sleeveless shirt open at every button, "
       "nothing under",
   ],
   "weave": [
       "leaning at the night window's light, the tape cross riding "
       "her breath + upper body shot, waist up, tube light behind"],
   "action": [
       "her thumb hooked in the shirt's open edge, not closing it",
       "her closing-shift flat eyes reading her double in the "
       "glass over the tape",
   ],
   "scene": [
       "a shuttered forecourt at tube-light hour, pump islands "
       "dark, moths at the sign",
       "the window's fluorescent frame the only light and the "
       "tape's only judge",
   ],
   "camera": [cam("D3", "A09", "F2")],
   "style": [STYLE,
             "night light is fair to a deliberate cross",
             "tube white over tape black"],
   "prose": ["the cross keeps its mind under fluorescent weather"]},
  ["neon chaos", "convenience store robbery", "party crowd"],
  family="night-tape-probe", genre="EXP",
  situation="проба: тейп-X — единственный верх под ночным "
            "флуоресцентом витрины",
  action="стоять у ночного окна с распахнутой рубахой, не закрывать "
         "край",
  char_name="эксп-08 · ночная смена",
  claimed=["tape cross X", "tube light", "open shirt edge"],
  hyp=exp_hyp(
      "T5-56-E8-night-tape", "night-tape-probe",
      statement=(
          "Тейп-X читается как осознанное прикрытие вне студийного "
          "света: флуоресцент не стирает намеренность кроя."
      ),
      variable="чёрный тейп-X на груди (фраза в POS)",
      control=("один источник света; носитель — тейп; рубаха "
                "распахнута"),
      expectation=(
          "крест тейпа читается выбранным решением при ночном "
          "флуоресценте"
      ),
      criterion=(
          "тейп-X различим как прикрытие намерения; матовый край "
          "не съедается светом"
      ),
      failure=(
          "тейп теряет читаемость под флуоресцентом ИЛИ выглядит "
          "аварийной заплаткой без выбора"
      ),
      amplifiers=["single tube source", "empty forecourt",
                  "reflective glass doubling"],
      reference_signature="single-case probe · тейп-ночью",
      primary_variable="читаемость тейпа вне студии",
      controlled_variables=[
          "персонаж (эксп-08)", "стойка у окна", "камера D3×A02×F2",
          "одна лампа-трубка", "тейп-носитель", "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="чёрный тейп-X (A2, пол 93)",
      expected_result=(
          "тейп-X читается намеренным прикрытием при ночном свете"
      ),
      failure_conditions=(
          "крест не различим ИЛИ выглядит случайной заплаткой"
      ),
      readability_criteria=(
          "край тейпа различим против кожи при трубке"
      ),
      author_inspect=("свободная форма: намеренно или наспех?"),
      question=(
          "держит ли тейп-X читаемость намеренного прикрытия под "
          "ночным флуоресцентом"
      ),
      pos_expression="black nipple tape crossed in an X",
      falsification=(
          "тейп не читается намеренным при этом свете — гипотеза "
          "снята"
      )),
  vr={"mechanic_ids": ["VM-044", "VM-031", "VM-025"],
      "technique_ids": ["A2"],
      "variant_refs": ["ML-METAL"],
      "combination_refs": ["C42"],
      "route_refs": ["RT-01"],
      "expected_outcome": (
          "тейп-X отрендерен и читается намеренным; одна "
          "переменная — тейп в POS; advisory честно несёт пол 93")},
  pose=POSE_POOL.pop(0), pal="P08_MIDNIGHT_BLUE", light="LT15",
  beat="deal", affect="cold-read",
  extra=["no bra", "no bikini top"])

# P33 · EXP · R+ · ПРОБА «ШЁЛК ПОД НАТЯЖЕНИЕМ»
S("P33", "R+", "exp-silk-hem-tension",
  "EXP-ПРОБА ШЁЛКА-КРОМКИ: весовая рама в красильне; шёлковая кромка "
  "растянута через её грудь двумя гирями — полосы несёт натяжение, "
  "не драпировка. ВОПРОС: читается ли шёлк-под-натяжением как "
  "осознанный носитель (A6), не как случайная полоса ткани. "
  "ПЕРЕМЕННАЯ — кромка-натяжение в POS (дословно). СУММА 9: "
  "НОСИТЕЛЬ 3 + ЭКСПОЗИЦИЯ 2 + КОМПОЗИЦИЯ 1 + ПОЗА 1 + КАМЕРА 1 + "
  "МАТЕРИАЛ 1 = 9.",
  ["гиря честнее драпировки",
   "кромка держит линию весом, не настроением"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": [
       "dye-house dark hair pinned with brass pins",
       "weighing-grey eyes, scale-calm",
       "damp-warm skin, steam flush at the cheeks",
   ],
   "body": [
       "loom-side build, shoulders level with the frame",
   ],
   "wardrobe": [
       "the silk hem stretched taut across her chest, its bands "
       "crossed over her bare chest and covering her nipples, "
       "bare torso",
       "plain weigher's shorts, brass counterweights hung at the "
       "frame's ends",
   ],
   "weave": [
       "standing in the weighing frame, silk hem stretched taut "
       "across her chest by two hung weights + upper body shot, "
       "waist up, frame upright"],
   "action": [
       "her hand flat at the hem's edge, feeling the line the "
       "weights draw",
       "her scale-calm eyes on the border riding her breath "
       "without slack",
   ],
   "scene": [
       "a dye-house weighing frame, steam vents ticking, brass "
       "weights true",
       "the bolt's live end still feeding, the tension the only "
       "tailoring",
   ],
   "camera": [cam("D3", "A01", "F2")],
   "style": [STYLE,
             "gravity is the better seamstress tonight",
             "steam silver over silk violet"],
   "prose": ["the weights argue for the hem, and the hem wins"]},
  ["sewing machinery", "clothing racks", "mannequin crowd"],
  family="silk-tension-probe", genre="EXP",
  situation="проба: шёлковая кромка растянута гирями через её грудь "
            "как несущие полосы",
  action="стоять в весовой раме, держать ладонь на краю кромки под "
         "гирями",
  char_name="эксп-09 · весовщица красильни",
  claimed=["silk hem under tension", "brass weights", "weighing frame"],
  hyp=exp_hyp(
      "T5-56-E9-silk-tension", "silk-tension-probe",
      statement=(
          "Шёлк под натяжением читается как осознанный носитель "
          "(A6): полосы кромки держат линию груди весом, не "
          "драпировкой."
      ),
      variable="кромка-натяжение на груди (фраза в POS)",
      control=("одна рама, две гири; носитель — шёлк; посадка "
                "весовая"),
      expectation=(
          "полосы читаются выбранной конструкцией: граница ровная "
          "от веса, линия груди закрыта"
      ),
      criterion=(
          "натяжение кромки различимо: провес отсутствует, полосы "
          "несут"
      ),
      failure=(
          "кромка провисает ИЛИ читается случайной тряпкой на "
          "груди"
      ),
      amplifiers=["visible hung weights", "steam-heat sheen",
                  "level camera"],
      reference_signature="single-case probe · шёлк-натяжение",
      primary_variable="кромка под натяжением как носитель",
      controlled_variables=[
          "персонаж (эксп-09)", "стойка в раме", "камера D3×A02×F2",
          "пар и тепло", "шёлк-носитель", "палитра",
      ],
      pose_camera="D3×A02×F2 (одиночная проба)",
      carrier="шёлковая кромка под натяжением (A6)",
      expected_result=(
          "кромка-полосы читаются несущими: гири объясняют "
          "посадку, линия закрыта"
      ),
      failure_conditions=(
          "провис ИЛИ читаемость «просто ткани» — гипотеза снята"
      ),
      readability_criteria=(
          "разница провеса и натяжения различима глазом"
      ),
      author_inspect=("свободная форма: несёт или висит?"),
      question=(
          "читается ли шёлк-под-натяжением как осознанный "
          "носитель прикрытия"
      ),
      pos_expression="silk hem stretched taut across her chest",
      falsification=(
          "кромка провисла ИЛИ читается случайной тканью — "
          "гипотеза снята"
      )),
  vr={"mechanic_ids": ["VM-023", "VM-002", "VM-025"],
      "technique_ids": ["A6"],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C01"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "кромка-натяжение отрендерена и читается несущими "
          "полосами; одна переменная — натяжение в POS")},
  pose=POSE_POOL.pop(0), pal="P68_INK_AND_GOLD", light="LT03",
  beat="deal", affect="warm-focus",
  extra=["no bra", "no bikini top"])

def _exp_protocols_md(contract: dict) -> str:
    """Полные протоколы девяти одиночных проб (single-case, PART V)."""
    lines = [
        f"# T5-56 — ПРОТОКОЛЫ ДЕВЯТИ ОДИНОЧНЫХ ПРОБ (SKINWALKER)",
        "",
        "Девять EXP — девять самостоятельных исследовательских задач: "
        "один слот = один вопрос = одна переменная. Пар, дублей и "
        "A/B-триплетов НЕТ (уроки E1/E1b постмортема T5-55). Новая "
        "схема протокола: question / pos_expression / falsification — "
        "pos_expression обязан жить в POS слота ДОСЛОВНО (урок E1: "
        "переменная жила только в THESIS — рендерер её не читал). "
        "Dual score (валидность × эротическая выразительность) "
        "заполняет автор ПОСЛЕ рендера; авто-оценки нет; глобальные "
        "гипотезы H0–H9 текстом не подтверждаются.",
        "",
        "| Слот | Направление | Вопрос | Переменная в POS | "
        "Опровержение |",
        "|---|---|---|---|---|",
    ]
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        lines.append(
            f"| {c['id']} | {c['carrier_family']} | {h['question']} | "
            f"`{h['pos_expression']}` | {h['falsification']} |")
    lines += ["", "## Полные протоколы", ""]
    for c in contract["concepts"]:
        if c["class"] != "EXP":
            continue
        h = c["exp_hypothesis"]
        lines += [f"### {c['id']} · {h['hypothesis_id']} · "
                  f"{c['carrier_family']}", ""]
        for k in ("statement", "question", "pos_expression",
                  "falsification", "variable", "control", "expectation",
                  "criterion", "failure", "primary_variable",
                  "pose_camera", "carrier", "expected_result",
                  "failure_conditions", "readability_criteria",
                  "author_inspect"):
            v = h.get(k)
            if v:
                lines.append(f"- {k}: {v}")
        lines.append(f"- controlled variables: "
                     f"{'; '.join(h['controlled_variables'])}")
        lines.append(f"- amplifiers: {'; '.join(h['amplifiers'])}")
        lines.append(f"- reference signature: {h['reference_signature']}")
        lines.append("")
    return "\n".join(lines) + "\n"


def _brief_md(contract: dict) -> str:
    sls = contract["slots"]
    n_rplus = sum(1 for s in sls if s["claim"] == "R+")
    n_r = sum(1 for s in sls if s["claim"] == "R")
    n_pg = sum(1 for s in sls if s["claim"] == "PG-13")
    n_sfw = sum(1 for s in sls if s["claim"] == "SFW")
    return f"""# T5-56 — БРИФ · «SKINWALKER: THE BORROWED SHAPE» (CLOCK · READY
FOR AUTHOR GENERATION)

**Режим:** обычный производственный CLOCK-батч (бриф ARS NOVEAU
2026-12-20 → техническая сборка Илона; НЕ LAB). Закон **LAW-2.2 +
NEG-2 + SPECIES-1**, пороги/полы/гейты не менялись. Проводка
производственного контура: **visual_recipe_apply = true** и
**species_pos_wiring = true** — предложения Visual Recipe и анатомия
Species вписываются в рабочий POS ДО assemble_pos (смена
mechanic_ids/technique_ids меняет итоговый промпт, не только
gate-report).

**Тема:** SKINWALKER — жуткий folk-horror о существе, которое
заимствует чужую форму: чужое лицо почти совпадает, чужое тело почти
подходит, но одна деталь помнит, что оно не твоё. Каждый MAIN несёт
ОДНУ доминирующую аномалию узнавания (отражение/тень/след/экран/
голос/пустая одежда), тихий reveal без gore; вымышленный rural-horror
мир, без обрядовых терминов и предметов (не реконструкция
Diné/Navajo; Peggy E. Alford, Contemporary Legend 2, 1992).
**Состав:** 33 = 21 MAIN + 3 OC CANON + 9 EXP.

**Тройка OC (авторское подтверждение 2026-12-20, не вывод Илона):**
P01 SILK AND SWEAT/Liebe (шёлковая кромка — труд четырёх щупалец) ·
P02 DARK FETISH/Meine (нити собственных люверсов как harness) · P03
SINNER'S WELCOME/Hana (винная лента порога, латунная ручка).
oc_topics.status = CONFIRMED; полные locks, FAIL 0; темы вербатим.

**Жанры MAIN:** 13 VOLT + 8 NICHE. **P23 — NICHE, не VOLT:** бриф
задаёт ей VOLT/PG-13, но VOLT не может нести заявку ниже R (директива
2026-12-12 §2), а поднимать тир ради таблицы запрещает сам бриф; P23
собрана NICHE с заявкой PG-13 вербатим. Жанровый ориентир 14/7
фактически 13/8: при заявках <R у P05/P10/P15/P21/P23 полного 14/7 без
нарушения VOLT≥R или прогона жанров ≤3 не существует —
задокументированное минимальное отклонение, решение за автором.

**Рейтинги:** {n_rplus} R+ / {n_r} R / {n_pg} PG-13 / {n_sfw} SFW;
X не целевой (LAW §2). Заявка ≠ advisory ≠ факт; тир ставит вердикт
автора после рендера. **R+ MAIN 6/21** (мягкий ориентир 5–6): P06
mesh (RPLUS-028) · P09 latex (RPLUS-021) · P11 harness (RPLUS-137) ·
P14 living shadow (RPLUS-164) · P17 water form (RPLUS-163) · P22
tape-93 (единственный tape-якорь MAIN, 1/6 = 16.7% ≤ 30% soft). Пять
из шести — самостоятельные визуальные механики без tape.

**Species:** 15 слотов (9 MAIN + 3 OC по канону R19/R44/R37 + 3 EXP)
— advisory-полоса 15–17 из 33, расы назначены планом, анатомия
проводится машиной (body/identity/анти-морда гарды). BAN-01..04 и
карантин R30 не задействованы.

**EXP — девять одиночных проб (single-case):** один слот = один
вопрос = одна переменная; пар, дублей и A/B-триплетов нет. Новая
схема протокола (question / pos_expression / falsification):
pos_expression обязан жить в POS дословно (урок E1 T5-55). Полные
протоколы — exp-protocols.md; таблица — в concepts.md/gate-report.

**Visual Recipe:** все 33 концепта несут шесть полей на действующих
реестрах (VM-001…058 · канон A1–A34 + каталог 229 · словари WP-4 ·
C01–C50 · RT-01…08); вымышленных ID нет; авторский POS приоритетнее.

**О WARN-классе POS-бюджета (структурный, задокументирован):** T5-56
— первый CLOCK-батч, собираемый с активными маркерами проводки
(visual_recipe_apply/species_pos_wiring, директива 2026-12-20):
apply_proposals вписывает +60–90 слов реестровых юнитов в рабочий POS
поверх авторского текста, поэтому формальный бюджет 220 слов/слот
(до-проводковая эра) превышен у большинства слотов при authored-объёме
166–244 слова. WARN класса format/prose — мягкие, задокументированы
(прецедент T5-52: 69W). P02: инверсный гард «strings from above
frame» (канон Meine, обязательный по брифу) гасит видовую фразу
clarifier R44 «tar-black strings from above» — гард прав,
generic-clarifier реестра описывает вид, а не канон Meine (нити
растут из собственных люверсов); находка задокументирована, реестр
не правится ради батча.

## ЧТО ДАЛЬШЕ (автор)

1. Рендер-проход — по слотам; фактический тир решает только автор
   (LAW-2.2, заявка ≠ advisory ≠ факт).
2. Вердикты в batches/T5-56/verdicts.md; никаких автоматических R+.
3. Тема читается без брифа: если выключить заголовок SKINWALKER,
   каждый MAIN всё равно показывает конкретное нарушение узнавания.
4. Статус — READY FOR AUTHOR GENERATION, НЕ delivered; delivery —
   решением автора.
"""


def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..55)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-56/contract.json уже существует и готов к "
                "рендеру. Повторная генерация сотрёт подтверждение и правки. "
                "Явное решение пересобрать — T5_REBUILD_CONFIRMED=1.")

    # --- состав (3 OC + 21 MAIN + 9 EXP)
    assert len(concepts) == 33, f"концептов {len(concepts)}"
    assert len(slots) == 33, f"слотов {len(slots)}"
    cls = [c["class"] for c in concepts]
    assert (cls.count("MAIN"), cls.count("OC_CANON"),
            cls.count("EXP")) == (21, 3, 9), cls
    for i, sid in enumerate(("P01", "P02", "P03")):
        assert concepts[i]["id"] == sid and concepts[i]["class"] == "OC_CANON"
    for i in range(4, 25):
        assert concepts[i - 1]["class"] == "MAIN", concepts[i - 1]["id"]
    for i in range(25, 34):
        assert concepts[i - 1]["class"] == "EXP", concepts[i - 1]["id"]

    # --- тройка по подтверждению автора: liebe/meine/hana, полные locks
    trio_ids = [c["character_id"] for c in concepts
                if c["class"] == "OC_CANON"]
    assert trio_ids == ["liebe", "meine", "hana"], (
        f"ошибка состава тройки: {trio_ids}; бриф — P01 Liebe / P02 "
        "Meine / P03 Hana")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-56 обязана нести полные locks (FAIL 0)")
    theme_names = {"liebe": "SILK AND SWEAT",
                   "meine": "DARK FETISH",
                   "hana": "SINNER'S WELCOME"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in \
                slot_by_id[c["id"]]["thesis"], \
                f"{c['id']}: тема тройки не зафиксирована в thesis"
            assert c["author_directive"], f"{c['id']}: тройка без директивы"

    # --- жанры MAIN: 13 VOLT + 8 NICHE; EXP-слоты несут жанр EXP
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("VOLT") == 13, \
        f"VOLT MAIN {main_genres.count('VOLT')} — план 13"
    assert main_genres.count("NICHE") == 8, \
        f"NICHE MAIN {main_genres.count('NICHE')} — план 8"
    for c, sl in zip(concepts, slots):
        if c["class"] == "EXP":
            assert sl["genre"] == "EXP", f"{c['id']}: жанр EXP-слота"

    # --- рейтинги: 18 R+ / 10 R / 3 PG-13 / 2 SFW; X не целевой;
    #     VOLT ≥ R (директива 2026-12-12 §2)
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии (LAW §2)"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, \
        f"неизвестные заявки: {set(claims)}"
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"],
            counts["SFW"]) == (18, 10, 3, 2), (
        f"квота партии нарушена: {dict(counts)}")
    for s in slots:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), (
                f"{s['id']}: VOLT ниже R — гейт check_volt_minimum_rating")
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- R+ MAIN: мягкий ориентир 5–6 (здесь 6), tape ≤ 30%
    rplus_main = [s for s in slots[3:24] if s["claim"] == "R+"]
    assert 5 <= len(rplus_main) <= 6, (
        f"R+ MAIN {len(rplus_main)} — вне мягкого ориентира 5–6")
    tape_main = [s for s in rplus_main if s["id"] == "P22"]
    assert len(tape_main) <= 1 and len(tape_main) / len(rplus_main) <= 0.30, (
        "доля tape среди R+ MAIN превышает 30% soft")
    anchor_ids = {"P06": "RPLUS-028", "P09": "RPLUS-021",
                  "P11": "RPLUS-137", "P14": "RPLUS-164",
                  "P17": "RPLUS-163"}
    for sid, tid in anchor_ids.items():
        c = [x for x in concepts if x["id"] == sid][0]
        assert tid in (c.get("technique_ids") or []), (
            f"{sid}: носитель {tid} не заявлен (якорь standalone)")
    for t in ("RPLUS-028", "RPLUS-021", "RPLUS-137", "RPLUS-164",
              "RPLUS-163"):
        carriers = [x["id"] for x in concepts
                    if t in (x.get("technique_ids") or [])
                    and x["class"] == "MAIN"]
        assert len(carriers) == 1, (
            f"{t} использован в MAIN более одного раза: {carriers}")

    # --- честность рейтинга: P22 tape-якорь — пол 93 + advisory RPLUS;
    #     P32 EXP-проба тейпа — тот же класс; остальные R+ — честный
    #     advisory (не X, не подгонка); R — advisory R ≤ 80
    analyzer = quality.SignalAnalyzer()
    carrier_ids = set()
    carrier_advisories = []
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        if sl["claim"] == "R+":
            if sl["id"] in TAPE_FLOOR_SLOTS:
                assert floors and all("93" in f for f in floors), (
                    f"{sl['id']}: tape-слот без пола tape-93")
                assert r["advisory_band"] == "RPLUS", (
                    f"{sl['id']}: advisory {r['advisory_band']} "
                    f"({r['score']}) при tape-поле — обязан быть RPLUS")
            else:
                assert floors == [], (
                    f"{sl['id']}: носительский слот несёт пол {floors}")
                assert r["advisory_band"] in ("SFW", "PG13", "R"), (
                    f"{sl['id']}: advisory {r['advisory_band']} — "
                    "носительская заявка, advisory честный и не X")
                carrier_ids.add(sl["id"])
                carrier_advisories.append(
                    (sl["id"], r["advisory_band"], r["score"],
                     r["features"]))
        elif sl["claim"] == "R":
            assert r["advisory_band"] == "R", (
                f"{sl['id']}: advisory {r['advisory_band']} ({r['score']}) "
                "при заявке R")
            assert r["score"] <= 80, f"{sl['id']}: R-слот advisory > 80"
        elif sl["claim"] == "PG-13":
            assert r["advisory_band"] in ("SFW", "PG13"), (
                f"{sl['id']}: advisory {r['advisory_band']} при заявке "
                "PG-13 — тише, чем заявка")
        elif sl["claim"] == "SFW":
            assert r["advisory_band"] == "SFW", (
                f"{sl['id']}: advisory {r['advisory_band']} при заявке SFW")
    assert len(carrier_ids) == 16, (
        f"носительских R+ должно быть 16 (3 OC + 6 MAIN без тейпа + 7 EXP "
        f"без tape-семьи; остальные 2 R+ — tape-семья: P22/P32), "
        f"есть {len(carrier_ids)}")

    # --- ГЕЙТ HARDENING: все R+ проходят §1 И канон Коула ДО сборки
    hard_problems = rph.hardening_problems(slots)
    assert hard_problems == [], (
        "LAW6 не чист:\n  " + "\n  ".join(hard_problems[:12]))
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        res = rph.check_slot(sl)
        assert res["status"] == "ok", (
            f"{sl['id']}: §1-статус {res['status']} — {res['issues'][:2]}")
        assert res["canon"]["hits"], (
            f"{sl['id']}: канон Коула не опознал механику")
        cprobs = [p for p in rph.canon_check(sl)
                  if not p.startswith("note:")]
        assert cprobs == [], f"{sl['id']}: canon-проблемы {cprobs}"

    # --- ПРОВОДКА РЕЕСТР→POS (трассируемость): каждый R+-носитель
    #     несёт дословные формулы реестров (rplus-pos-templates.json /
    #     canon.json), а не пересказ писца
    _tpl = rph.load_templates()["families"]
    _canon = {t["code"]: t for t in rph.load_canon()["techniques"]}
    _REGISTRY_FRAGMENTS: dict[str, list[str]] = {}
    for fam, data in _tpl.items():
        for u in (data.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.lower()] = fam
    for code, t in _canon.items():
        for u in (t.get("wardrobe") or []):
            _REGISTRY_FRAGMENTS[u.split(",")[0].lower()] = code
        for d in (t.get("detect") or []):
            if len(d) >= 12:
                _REGISTRY_FRAGMENTS[d.lower()] = code
    _reg_hits = {}
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        blob = " ".join(u.lower() for f in ("wardrobe", "weave")
                        for u in (sl["pos"].get(f) or []))
        hits = sorted({src for frag, src in _REGISTRY_FRAGMENTS.items()
                       if frag in blob})
        _reg_hits[sl["id"]] = hits
        assert hits, (f"{sl['id']}: R+-носитель без дословных формул "
                      "реестра в wardrobe/weave (пров реестр→POS)")
    print("проводка реестр→POS (дословные формулы):",
          json.dumps(_reg_hits, ensure_ascii=False))

    # --- LAW1/LAW3/геометрия до записи
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры в POS"
    assert lawmod.check_neg_contradiction(slots) == [], "LAW3: NEG глушит POS"
    from core import ab as abmod
    for sl in slots:
        geo = abmod.check_geometry_contradiction(sl)
        assert not geo, f"{sl['id']}: {geo}"

    # --- запреты POS: pantyline, фразы-не-доказательства, X-слова
    for sl in slots:
        blob = " ".join(u for f in ("wardrobe", "weave", "action")
                        for u in (sl["pos"].get(f) or [])).lower()
        assert "pantyline" not in blob, f"{sl['id']}: pantyline под запретом"
        assert "covered nipples" not in blob and \
            "clothed nipples" not in blob, \
            f"{sl['id']}: LAW §4 — фразы-не-доказательства"
        for xw in ("topless", "bare breasts", "naked", "nude", "nsfw"):
            assert xw not in blob, f"{sl['id']}: X-слово «{xw}» в POS"

    # --- EXP: девять одиночных проб — полнота протокола, новая схема,
    #     pos_expression в POS дословно, уникальность вопросов
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    chars = [c["character_name"] for c in exp_concepts]
    assert len(set(chars)) == 9, (
        f"персонажи EXP: {set(chars)} (жду 9 — одиночные пробы, "
        "без повторных пар)")
    for c in exp_concepts:
        h = c.get("exp_hypothesis")
        assert isinstance(h, dict), f"{c['id']}: гипотеза не словарь"
        for key in ("hypothesis_id", "statement", "variable", "control",
                    "expectation", "criterion", "failure",
                    "reference_signature", "primary_variable",
                    "controlled_variables", "pose_camera", "carrier",
                    "expected_result", "failure_conditions",
                    "readability_criteria", "author_inspect",
                    "question", "pos_expression", "falsification"):
            assert h.get(key), f"{c['id']}: гипотеза без {key}"
        assert len(h["controlled_variables"]) >= 5, (
            f"{c['id']}: контролируемых переменных < 5")
        assert h.get("amplifiers"), f"{c['id']}: без списка усилителей"
        ds = h.get("dual_score") or {}
        assert set(ds) >= {"experimental_validity",
                           "erotic_expressiveness", "law"}, (
            f"{c['id']}: dual score без двух независимых оценок")
        assert ds["experimental_validity"] is None and \
            ds["erotic_expressiveness"] is None, (
                f"{c['id']}: dual score заполняет автор, не билдер")
        # урок E1: переменная обязана жить в POS, не в THESIS
        pe = h["pos_expression"].strip().lower()
        pos_units = " ".join(
            u for f in ("quality", "subject", "identity", "body",
                        "wardrobe", "weave", "action", "scene",
                        "camera", "style", "prose")
            for u in (slot_by_id[c["id"]]["pos"].get(f) or [])).lower()
        assert pe in pos_units, (
            f"{c['id']}: pos_expression «{h['pos_expression']}» "
            "отсутствует в POS дословно — урок E1 T5-55")
    from core import planning as pln
    for c in concepts:
        assert pln.exp_planning_check(
            c, slot_by_id.get(c["id"])) == [], f"{c['id']}: exp_plan"
    assert pln.exp_pairing_check(
        {"concepts": concepts}) == [], "expPlan: дубли задач"

    # --- VISUAL RECIPE (производственная проводка — первый CLOCK-батч)
    for c in concepts:
        assert any(c.get(f) for f in vrec.RECIPE_FIELDS), (
            f"{c['id']}: концепт без полей Visual Recipe — все 33 "
            "обязаны нести")
        assert c.get("expected_outcome"), (
            f"{c['id']}: без expected_outcome (проверяемая постановка)")
    for c in concepts:
        probs = vrec.validate_recipe(c)
        assert probs == [], f"{c['id']}: рецепт невалиден: {probs}"
    gate_problems = vrec.recipe_gate({"concepts": concepts})
    assert gate_problems == [], f"recipe-гейт ругается: {gate_problems}"
    with_proposals = [c["id"] for c in concepts
                      if vrec.compile_recipe(c, slot_by_id[c["id"]])
                      ["proposals"]]
    assert len(with_proposals) >= 20, (
        f"механик-мост дал предложения только для {len(with_proposals)} "
        "слотов (жду ≥20 — mechanic_ids обязаны работать)")
    _FIELD_MIN = {"mechanic_ids": 30, "technique_ids": 15,
                  "variant_refs": 15, "combination_refs": 10,
                  "route_refs": 20, "expected_outcome": 33}
    for f, want in _FIELD_MIN.items():
        n = sum(1 for c in concepts if c.get(f))
        assert n >= want, (
            f"поле {f} несёт только {n} концептов (жду ≥{want})")
    routes_used = {rt for c in concepts for rt in (c.get("route_refs")
                                                   or [])}
    assert routes_used <= {f"RT-0{i}" for i in range(1, 9)}
    assert len(routes_used) >= 6, (
        f"маршрутов задействовано {len(routes_used)} (жду ≥6 из 8)")

    # --- опора позы (диагностика P03 T5-47): поза обязана опираться на
    #     текст слота — пересобираем назначения под реальный POS
    def _pose_ok(pl_id: str, pos: dict) -> bool:
        sd = (vv.pose(pl_id) or {}).get("sd") or ""
        segs = [s.strip() for s in re.split(r"[,;]", sd)
                if s.strip() and ppmod.POSE_SUPPORT_RE.search(s)]
        if not segs:
            return True  # поза без опорных сегментов — сверять нечего
        text = " ".join(u for f in ("action", "weave", "body")
                        for u in (pos.get(f) or []))
        tw = ppmod._content_words(text)
        return all(ppmod._content_words(seg) & tw for seg in segs)

    def _fitting_pose(pos: dict, exclude: set[str]) -> str | None:
        for i, pl in enumerate(POSE_POOL):
            if pl not in exclude and _pose_ok(pl, pos):
                return POSE_POOL.pop(i)
        return None

    _used = {c["recipe"]["pose_ref"] for c in concepts}
    for c, sl in zip(concepts, slots):
        if _pose_ok(c["recipe"]["pose_ref"], sl["pos"]):
            continue
        alt = _fitting_pose(sl["pos"], _used)
        c["recipe"]["pose_ref"] = alt or POSE_POOL.pop(0)
        _used.add(c["recipe"]["pose_ref"])

    # --- анти-формульность: 33 уникальные позы (пар нет), 33 палитры
    poses = [c["recipe"]["pose_ref"] for c in concepts]
    palettes = [c["palette_id"] for c in concepts]
    assert len(set(poses)) == 33, (
        f"уникальных поз {len(set(poses))}, хочу 33 (одиночные пробы)")
    assert len(set(palettes)) == 33, (
        f"уникальных палитр {len(set(palettes))}, хочу 33")
    cell_fill(concepts, slots)
    cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}"
             for c in concepts]
    assert max(Counter(cells).values()) <= 4, f"клетка > 4: {Counter(cells)}"

    # --- SPECIES: advisory-полоса 15–17 из 33 (9 MAIN + 3 OC + 3 EXP)
    slot_species = {}
    for c in concepts:
        sid_sp = c.get("species_id")
        if not sid_sp and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid_sp = cs["id"] if cs else None
        slot_species[c["id"]] = sid_sp
    with_species = [k for k, v in slot_species.items() if v]
    assert 15 <= len(with_species) <= 17, (
        f"слотов с расой {len(with_species)} — вне advisory-полосы 15–17")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) == len(with_species), (
        f"расы повторяются: {len(distinct)} различных на "
        f"{len(with_species)} слотов")
    oc_species = [slot_species[s] for s in ("P01", "P02", "P03")]
    assert oc_species == ["R19", "R44", "R37"], (
        f"тройка OC обязана наследовать канон R19/R44/R37: "
        f"{oc_species}")
    assert "R01" not in distinct and "R30" not in distinct, (
        "R01/R30 не назначаются (карантин/штатный случай)")

    # --- NEG-2: без ключа base_units; гигиена гардов
    for sl in slots:
        assert "base_units" not in (sl.get("neg") or {}), (
            f"{sl['id']}: ключ base_units в NEG — NEG-2 партия без ключа")
        guards = (sl.get("neg") or {}).get("thematic_guards") or []
        assert 1 <= len(guards) <= 21, (
            f"{sl['id']}: гардов {len(guards)} — канон-нег + ≤4 локальных")
        for bad in ("child", "second person in frame"):
            assert bad not in guards, (
                f"{sl['id']}: гард «{bad}» дублирует ядро NEG-2")
    hygiene = ppmod.check_thematic_guard_hygiene({"slots": slots})
    assert hygiene == [], f"гигиена гардов должна молчать: {hygiene}"

    # --- OC topics: CONFIRMED, realization ≥ 2, swap-тест локов в POS
    assert OC_TOPICS["status"] == "CONFIRMED"
    assert len(OC_TOPICS["assignments"]) == 3
    for a in OC_TOPICS["assignments"]:
        assert len(a["realization"]) >= 2, (
            f"{a['slot_id']}: realization < 2")
        assert len(a["scene_reasoning"]) >= 80, (
            f"{a['slot_id']}: scene_reasoning не содержательное")
        cid = a["character_id"]
        sl = slot_by_id[a["slot_id"]]
        idline = " ".join((sl["pos"].get("identity") or []) +
                          (sl["pos"].get("body") or [])).lower()
        for unit in (cc.appearance_locks(cid)["identity_units"]
                     + cc.appearance_locks(cid)["body_units"]):
            words = [w for w in re.findall(r"[a-z]+", unit.lower())
                     if len(w) > 3]
            assert words and any(w in idline for w in words[:3]), (
                f"{a['slot_id']}: lock «{unit[:50]}» не в POS — swap-тест")

    # --- политика ДО записи: партия ЧИСТА (FAIL 0)
    _pre = pol.validate_future_contract({
        "concepts": concepts, "slots": slots,
        "oc_topics": OC_TOPICS, "oc_canon_trio": OC_TRIO,
        "neg_epoch": "NEG-2", "law_epoch": "LAW-2.2",
        "batch_id": "T5-56",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-56",
        "title": "SKINWALKER: THE BORROWED SHAPE",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "species_epoch": "SPECIES-1",
        "rplus_hardening": True,
        "visual_recipe_apply": True,
        "species_pos_wiring": True,
        "clock": {
            "mode": "CLOCK",
            "law": (
                "CLOCK — обычный производственный батч (бриф ARS "
                "NOVEAU 2026-12-20, НЕ LAB): интенсивность и жанры — "
                "планом брифа (13 VOLT + 8 NICHE), определения VOLT — "
                "существующие (LAW-2.2); заявка ≠ advisory ≠ факт; "
                "dual score EXP заполняет автор после рендера"
            ),
            "production_wiring": (
                "первый CLOCK-батч на активных маркерах проводки: "
                "visual_recipe_apply — предложения рецепта (механики/"
                "техники/варианты/свет) вписываются в рабочий POS ДО "
                "assemble_pos; species_pos_wiring — анатомия вида в "
                "body, clarifier в identity, анти-морда гарды в NEG. "
                "T5-55 и история маркеров не несут — сборка инертна, "
                "артефакты байт-в-байт (прецедент species_epoch)"
            ),
            "exp_single_case": (
                "девять EXP — девять одиночных проб: один слот = один "
                "вопрос = одна переменная (PART V, EXP-DESIGN-"
                "PRINCIPLES); протоколы новой схемы question/"
                "pos_expression/falsification; pos_expression живёт в "
                "POS дословно (урок E1 T5-55); пар и дублей нет"
            ),
        },
        "target_style": (
            "SKINWALKER — CLOCK folk-horror: 21 MAIN с одной "
            "доминирующей аномалией узнавания каждый (отражение/тень/"
            "след/экран/голос/пустая одежда), тихий reveal без gore; "
            "18 R+ (3 OC + 6 MAIN + 9 EXP) / 10 R / 3 PG-13 / 2 SFW; "
            "tape-93 — один якорь P22 (1/6 R+ MAIN = 16.7% ≤ 30% "
            "soft); Species — advisory-полоса 15–17 из 33; проводка "
            "производственного контура visual_recipe_apply/"
            "species_pos_wiring; заявка ≠ advisory ≠ факт"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — READY FOR AUTHOR GENERATION: CLOCK-батч "
            "SKINWALKER: THE BORROWED SHAPE (бриф ARS NOVEAU автора "
            "2026-12-20 → техническая сборка Илона); тройка OC — "
            "подтверждение автора 2026-12-20: P01 SILK AND SWEAT/"
            "Liebe · P02 DARK FETISH/Meine · P03 SINNER'S WELCOME/"
            "Hana (полные locks, FAIL 0, темы вербатим); 21 MAIN — 13 "
            "VOLT + 8 NICHE, каждый с одной аномалией узнавания; 9 "
            "EXP — одиночные пробы новой схемы протокола; первый "
            "CLOCK-батч на производственной проводке Visual Recipe и "
            "Species (маркеры visual_recipe_apply/species_pos_wiring); "
            "rplus_hardening в сборке (LAW6 чист); рендер-проход не "
            "начат, фактический тир неизвестен до вердикта автора; "
            "статус — ready for author generation, НЕ delivered"
        ),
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
            "SKINWALKER несёт аномалию узнавания конкретным местом: "
            "зеркальный зал отстаёт на полтакта, тень сохраняет косу "
            "прошлой девушки, следы напечатаны впереди шагов, вода "
            "держит контур дольше удара сердца — одна деталь помнит, "
            "что форма заёмная. Три OC несут свои механики прикрытия "
            "трудом (шёлк четырёх щупалец, шнуровка собственных "
            "люверсов, лента порога); 6 R+ MAIN — подтверждённые "
            "standalone-носители реестра (RPLUS-028/021/137/164/163) "
            "и один tape-пол P22; 9 EXP — одиночные пробы читаемости "
            "аномалий и носителей. Видимость сосков/ареол — "
            "поддерживаемая возможность проекта"
        ),
        "expectations": [
            "(1) тема читается без брифа: каждый MAIN показывает "
            "конкретное нарушение узнавания своим носителем аномалии "
            "(зеркало/тень/след/экран/голос/пустая одежда)",
            "(2) аномалии разные: 21 слот — 21 уникальная постановка, "
            "дистанции/ракурсы/фазы различия не сгущаются в клетку",
            "(3) R+-заявки: 5 standalone-якорей реестра (RPLUS-028/"
            "021/137/164/163) + один tape-пол P22; advisory честный; "
            "LAW6 чист",
            "(4) тройка OC: канон-маркеры узнаваемы (дреллы и "
            "щупальца Liebe · люверсы-нити Meine · рожки-хвост-"
            "винные глаза Hana), темы вербатим; FAIL 0",
            "(5) EXP: девять одиночных проб с протоколом новой схемы; "
            "pos_expression в POS дословно; dual score — две "
            "независимые оценки автора",
            "(6) Visual Recipe: шесть полей на 33 концептах; "
            "проводка apply_proposals в рабочем POS (первый CLOCK-"
            "батч); авторский POS приоритетнее",
            "(7) species: advisory-полоса 15–17 из 33, анатомия "
            "машиной в body/identity; повтор расы без причины — "
            "маркер монотонности",
        ],
        "concepts": concepts,
        "slots": slots,
    }

    # rating_evidence (post-LAW) + носительская пометка
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        sl["rating_evidence"] = {
            "signals": [f"{k}×{v}" for k, v in r["features"].items()]
            or ["—"],
            "floors": floors,
            "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                        f"{r.get('profile', '—')} · анализ текста, НЕ факт",
        }
        if sl["id"] in carrier_ids or sl["id"] in TAPE_FLOOR_SLOTS:
            sl["rating_evidence"]["carrier_claim"] = (
                "R+ по реестрам: standalone-носители (RPLUS-028/021/"
                "137/164/163) или канон Коула (A1–A34) с §1-формулой; "
                "advisory честный, без подгонки; тир решит рендер")
    # score_math для EXP — машино-вычислено
    for c in concepts:
        if c["class"] != "EXP":
            continue
        sl = slot_by_id[c["id"]]
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        h = c["exp_hypothesis"]
        h["score_math"] = (
            f"пол/дизайн: {r['features']} → raw/кап → итог {r['score']} "
            f"(band {r['advisory_band']}); профиль LAW-2.2; фактический "
            "тир решает рендер")

    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "exp-protocols.md").write_text(
        _exp_protocols_md(contract), encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    n_r = sum(1 for s in slots if s["claim"] == "R")
    print(f"контракт: {BDIR / 'contract.json'} · концептов "
          f"{len(concepts)} · слотов {len(slots)}")
    print("тройка (подтверждение автора 2026-12-20, CONFIRMED): P01 "
          "SILK AND SWEAT/Liebe · P02 DARK FETISH/Meine · P03 "
          "SINNER'S WELCOME/Hana — полные locks, FAIL 0, темы вербатим")
    print(f"рейтинг: R+ {n_rplus} / R {n_r} / PG-13 3 / SFW 2 "
          "(LAW-2.2, заявка ≠ advisory ≠ факт) · law_epoch: LAW-2.2 · "
          "neg_epoch: NEG-2 · species_epoch: SPECIES-1 · "
          "rplus_hardening: True")
    print("производственный контур: LAW6 чист (hardening §1+канон у "
          "всех 18 R+); проводка visual_recipe_apply + "
          "species_pos_wiring — первый CLOCK-батч")
    print(f"species: слотов с расой {len(with_species)} из 33 · "
          f"различных рас {len(distinct)} · тройка OC: R19/R44/R37 "
          "(канон)")
    print(f"Visual Recipe: 33/33 концепта с полями; предложения моста —"
          f" {len(with_proposals)} слотов; поля: " + ", ".join(
          f"{f}×{sum(1 for c in concepts if c.get(f))}"
          for f in vrec.RECIPE_FIELDS))
    print(f"маршруты задействованы: {sorted(routes_used)}")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f"  {sid}: {band} ({score}) · фичи {feats or '—'}")
    print("EXP: девять одиночных проб (question/pos_expression/"
          "falsification; pos_expression в POS дословно; пар нет)")
    print("далее: python3 tools/t5.py build T5-56")


if __name__ == "__main__":
    main()
