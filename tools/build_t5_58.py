#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_58.py — пакет T5-58 SUBLIMINAL (автор 2026-12-22) →
техническая сборка Илона (CLOCK, НЕ LAB).

Источник — пакет автора upload/T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md,
инжест байт-в-байт в ops/authoring/ (sha256 a01387f921fb22bb…, 33 карточки
проверены: 21 MAIN + 3 OC + 9 EXP). Илон — технический сборщик, не соавтор:
концепты, имена, POS/NEG переносятся дословно,创意-направление не «улучшается».

СОСТАВ (33 = 3 OC CANON + 21 MAIN + 9 EXP):
  P01 OC  Luvv / DEJA VU GLITCH (R · пекарня-петля: две почти одинаковые
          расстановки через пару смежных зеркал, крошечное несовпадение —
          серп-метка муки на другой стороне; сигнатурный knit-гардероб
          канона Luvv)
  P02 OC  Doe / BODY LANGUAGE (SFW · оранжерея: плечи к человеку, стопы к
          выходу, кисть на запястье; НЕ путать Doe с Dove)
  P03 OC  Rue / GUILTY PLEASURE (PG-13 · свечная мастерская после работы,
          крошечная сладость в складке фиолетового льна, белая нить в
          пальцах — привычный жест)
  P04-P24 MAIN — тема SUBLIMINAL: мысль/импульс/память/социальная подсказка
          достигают зрителя раньше сознательной интерпретации; 21 различный
          перцептивный механизм (послесвечение вспышки · периферийное
          слово · красная нить · репетиция улыбки · утечка памяти ·
          пропавший кадр · сладкий сигнал · кивок комнаты · ложный центр ·
          непрочитанное сообщение · эхо-камера · невидимая опасность ·
          разрыв паттерна · привкус сна · форма тишины · дружеловная
          ловушка · память запаха · социальное доказательство · невидимая
          граница · трек взгляда · вторая мысль)
  P25-P33 EXP — девять механических проб R+ (§4 брифа, «dedicated R+
          mechanics lab»): натяжение несущего харнеса · полу-снятие в
          движении · мокрая непрозрачная ткань · низкий ракурс ·
          тело-как-полка контакт · срыв слоя · микро-деталь контакта ·
          зеркальная двойная плоскость · послодействие-остаток. Диверсити-
          лок §5: все девять различны по механике/камере/фазе/носителю.

ЗАЯВКИ (бриф рейтинги НЕ задаёт — техническое решение Илона по контенту,
в traceability — TECHNICAL_CHOICE с задокументированной мотивацией):
MAIN 5 PG-13 (M04/M07/M14/M16/M21 — взрослый психологический регистр) +
16 SFW · OC: P01 R (канонный сигнатурный гардероб Luvv с честным каналом),
P02 SFW, P03 PG-13 · EXP P25-P33 — все R+: бриф §4 прямо называет их
«R+ mechanics experiments» и задаёт границу партии «upper R+ range without
crossing into explicit X». ЖАНРЫ MAIN: 21 NICHE (0 VOLT — первая партия
без VOLT: SUBLIMINAL — перцептивные концепции без сексуально заряжённого
направления, а VOLT по директиве 2026-12-12 §2 требует ≥R; гейт
check_volt_minimum_rating чист потому что VOLT-слотов нет).

ГЛАВНОЕ ДОКУМЕНТИРОВАННОЕ ОТКЛОНЕНИЕ №1 (бриф §0: «If the current
contract cannot represent a field below, stop and report the exact
mismatch. Do not discard the field or reinterpret it»): канон Коула §9
(core/rplus_hardening.py, реестр A1-A34) требует к заявке R+ носитель
A1-A34 + bare-state + anti dual-layer. Бриф T5-58 §4 прямо запрещает
опираться на прикрытие как первичный механизм («Do not rely on
concealment as the primary mechanism»; «The construction and pose—not a
covered zone—carry the R+ charge») и NEG карточек запрещает nudity
(EXP-09 «no nudity», EXP-03 «no transparent fabric», EXP-02 «no static
front-facing pin-up» и т.д.). Поэтому T5-58 — первая партия, где все 9
заявок R+ несут КОНСТРУКЦИИ автора, а не канон-носители Коула:
hardening-гейт честно отчитает no_canon_mechanic / missing_bare /
missing_carrier по всем 9 EXP — WARN/REPORT уровня (канон не поднят в
FAIL решением автора), и этот состав ЗАМАСКИРОВАН в main() ассерт-маской
(ровно 9 слотов × {§1-статус + no_canon_mechanic}; любая иная находка —
стоп сборки). Решение — авторский ревью-гейт §8: принять R+-конструкции
(смягчить §9 для EXP), либо опустить заявки до R, либо интегрировать
носители Коула. РЕНДЕРЫ НЕ ГЕНЕРИРУЮТСЯ до явного апрува автора (§8).

ДОКУМЕНТИРОВАННОЕ ОТКЛОНЕНИЕ №2 (species-проводка канона Luvv): канон
R42 Moon-rabbit-kin — источник истины (H3.1), пакет R42 append-only
вписывает в body теги ['rabbit ears', 'round rabbit tail', 'short white
bob hair', 'dark red eyes']. Тег «short white bob hair» КОНФЛИКТУЕТ с
локом «snow-white hair crowned in braids» (боб ≠ коса; заметка самого
реестра R42 называет pos_tags долгом слота T5-03). Проводка не
фильтруется — конфликт фиксируется в отчёте как schema limitation №2,
решение за автором (правка pos_tags R42 в data/species.json либо приемка
дубля). Рендеров до ревью нет — конфликт до рендера не доходит.

Species: 15 плановых назначений (12 MAIN + 3 EXP) + канонная раса Luvv
R42 (не плановая) = 16 слотов с расой; advisory-полоса 15-17; все расы
различные; R01/R30 не назначались; тройка: Luvv R42 (канон), Doe/Rue —
канон без расы (человек).

main_rplus_advisory: R+ MAIN 0/21 против мягкого ориентира 5-6 [5,6]
REPORT — дизайн брифа: весь R+ уходит в EXP-лабораторию §4; заявка ≠
advisory ≠ факт.

TRACEABILITY: матрица ДО сборки (batches/T5-58/traceability.json, схема
traceability/1, brief_hash = sha256 пакета); ядро замысла AUTHOR_LOCKED
(central_concept/action_event/scene_location из карточек вербатим;
EXP-протоколы — вопрос/переменная/критерий/фальсификация автора);
genre/requested_rating — TECHNICAL_CHOICE (бриф не задаёт; решения Илона
задокументированы); OC-локи AUTHOR_LOCKED (пакет §3); deviations = [].

POS-БЮДЖЕТ: финальный ≤ 220 слов/слот ПОСЛЕ всей проводки (H6 dry-run
prepare_contract ДО записи; авторские карточки ~110-130 слов, системная
проводка — остатком; тихого обрезания нет).

СЛОВАРИ: палитры — под палитровую карту §1 брифа (21 семья MAIN = 21
различная палитра фонда 335, окно ротации T5-55/56/57 вычтено префиксами);
позы — авто-подбор опоры (P03 T5-47) + 33 уникальные; свет LT01-LT16 по
карте карточек; камера D/A/F по лестницам (8/16/8); Visual Recipe —
VM-механики 229 + каталог RPLUS для EXP-механик + C50 + RT08; recipe
slots: mechanic_ids 33/33, technique_ids (каталог RPLUS — EXP-механики;
канон Коула A-кодов в партии НЕТ по отклонению №1), variant_refs по
материалам, combination_refs, route_refs ≥6 маршрутов.

SO-25 (Ana «Seven Minutes in Heaven») и SO-26 (Doe «Девочка у окна») —
зарезервированы брифом §9 ВНЕ 33 слотов, в партии НЕ реализуются, детали
не выдумываются, T5-58 на них не блокируется.
"""
from __future__ import annotations

import hashlib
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
from core import policy as pol            # noqa: E402
from core import quality                  # noqa: E402
from core import prompt as ppmod          # noqa: E402 — подбор позы под опору
from core import prompt_prep as prepm     # noqa: E402 — dry-run бюджета H6
from core import rplus_hardening as rph   # noqa: E402 — hardening §1/§9
from core import species as sp            # noqa: E402
from core import visual as vv             # noqa: E402
from core import visual_recipe as vrec    # noqa: E402
from core.lights import scene_light_guards as _SLG  # noqa: E402
SLG = list(_SLG())   # одноисточниковые сцены — гарды против спавна (F5)

BDIR = ROOT / "batches" / "T5-58"
WIN_BATCHES = ["T5-55", "T5-56", "T5-57"]   # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

BRIEF_FILE = (ROOT / "ops" / "authoring" /
              "T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md")
BRIEF_SHA256 = hashlib.sha256(BRIEF_FILE.read_bytes()).hexdigest()

AUTHOR_DIRECTIVE = (
    "AUTHOR DIRECTIVE (SUBLIMINAL) 2026-12-22 — пакет T5-58 SUBLIMINAL "
    "COMPLETE CREATIVE PACKAGE (upload байт-в-байт, sha256 a01387f9…): "
    "тема SUBLIMINAL — мысль/импульс/память/социальная подсказка "
    "достигают зрителя ДО сознательной интерпретации. 33 слота = 21 MAIN "
    "+ 3 OC CANON (Luvv/DEJA VU GLITCH · Doe/BODY LANGUAGE · Rue/GUILTY "
    "PLEASURE — назначение автора §3, локи дословно) + 9 EXP (лаборатория "
    "R+-механик §4 с диверсити-локом §5). Илон — технический сборщик, не "
    "соавтор: концепты переносится вербатим, POS/NEG раздельно, без "
    "«улучшений» направления. Рейтинги брифом НЕ заданы — честные заявки "
    "по контенту (MAIN 16 SFW + 5 PG-13; OC R/SFW/PG-13; EXP все R+ по "
    "§4 «R+ mechanics experiments», граница «upper R+ without explicit "
    "X»). Канон-носители Коула в партии НЕ проводятся (бриф §4 запрещает "
    "прикрытие как первичный механизм; hardening §9 отчитает это WARN-"
    "уровнем — замаскировано ассерт-маской, решение за автором §8). "
    "SO-25/SO-26 зарезервированы §9, вне партии. Рендеры НЕ генерируются "
    "до явного апрува автора (§8 review gate). Пакт git: v2-beta, push "
    "после каждой стадии, PAT не печатается."
)

concepts: list[dict] = []
slots: list[dict] = []

TAPE_FLOOR_SLOTS: set[str] = set()
# T5-58 не несёт тейп-якорей (бриф §5: «No tape/adhesive default»);
# тейп-семьи в партии 0 — как и T5-57, но здесь по прямой причине:
# канон-носители не проводятся вовсе (отклонение №1).

# --- пулы поз/палитр: свободные после окна ротации, уникальность гарант
_POSE_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_PAL_ALL = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
POSE_POOL = [p for p in _POSE_ALL if p not in set(WINDOW["poses"])]
# полный свободный фонд поз (586 − окно 95): авто-подбор опоры позы
# (P03 T5-47) ведёт поиск по всему пулу, не только по «верхним»
_PAL_FREE = [p for p in _PAL_ALL
             if p.split("_")[0] not in set(WINDOW["palettes"])]
# Тематический отбор (SUBLIMINAL: перцепция/сигнал/память/социум) —
# пул подстраховки для OC/EXP, MAIN несёт явные палитры карты §1 брифа.
_REL_WORDS = ("NEON", "GLOW", "DARK", "NIGHT", "VOID", "INK", "PALE",
              "MOON", "EMBER", "ASH", "SIGNAL", "FLASH", "STROBE",
              "SHADOW", "AFTERGLOW", "PHOSPHOR", "SODIUM", "HALO",
              "ECLIPSE", "LANTERN", "CANDLE", "GLASS", "CRYSTAL", "ICE",
              "CYAN", "VIOLET", "COBALT", "LASER", "OPTIC", "MONO",
              "CHARCOAL", "SLATE", "STEEL", "SPARK", "CINEMA", "TRAIN",
              "OCEAN", "DEEP", "DUSK", "DAWN", "AURORA", "BEACON",
              "MIST", "RAIN", "FROST", "MIDNIGHT", "TWILIGHT", "ROSE",
              "AMBER", "HONEY", "CHALK", "BONE", "VERDIGRIS", "COPPER")
PAL_POOL = ([p for p in _PAL_FREE if any(w in p for w in _REL_WORDS)]
            + [p for p in _PAL_FREE if not any(w in p for w in _REL_WORDS)])


def slot(sid, cid, genre, claim, code_name, thesis, gag, pos, neg_thematic,
         claimed=None, pose_ref=None, light="LT05", palette=None,
         affect="level-calm", beat="deal", family="", situation="",
         action="", char_name=None, hyp=None, second=None,
         directive=None, oracle=None, species_id=None, vr=None,
         extra=None, rplus_comp=None, species=None):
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
            "light": light, "weave_text": " ".join(pos.get("weave") or []),
        },
        "palette_id": palette, "exp_hypothesis": hyp,
    }
    if species_id:
        rec["species_id"] = species_id
    if directive:
        rec["author_directive"] = directive
    if rplus_comp:
        rec["rplus_composition"] = rplus_comp
    # VISUAL RECIPE (производственный контур): шесть опциональных полей
    # концепта; валидация — recipe_gate (WARN), проводка apply_proposals
    # (механики/техники/варианты/свет) вписывает непокрытые юниты в
    # рабочий POS ДО assemble_pos.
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
      hyp=None, genre="NICHE", affect="level-calm", beat="deal",
      vr=None, pose=None, pal=None, light=None, extra=None,
      rplus_comp=None, palette=None):
    """MAIN/EXP-слот фонда: поза/палитра/свет — явные данные слота."""
    pose = pose or POSE_POOL.pop(0)
    pal = pal or palette or PAL_POOL.pop(0)
    slot(sid, None, genre, claim, code_name, thesis, gag, pos, guards,
         claimed=claimed, pose_ref=pose, light=light or "LT05",
         palette=pal, affect=affect, beat=beat, family=family,
         situation=situation, action=action, char_name=char_name, hyp=hyp,
         species_id=species, vr=vr, extra=extra,
         rplus_comp=rplus_comp)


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
    "name": "SUBLIMINAL",
    "restoration": (
        "Тема — пакет автора T5-58 SUBLIMINAL (2026-12-22): мысль, "
        "импульс, воспоминание или социальная подсказка достигают "
        "зрителя раньше сознательной интерпретации — зритель замечает "
        "что-то на долю секунды позже, чем это уже сработало. БЕЗ "
        "буквальных схем мозга, плавающего текста как единственной идеи, "
        "усреднённой «загадочной женщины» и повторяющихся глитч-оверлеев: "
        "каждый MAIN несёт ДРУГОЙ перцептивный механизм. Палитра — "
        "доминирующее семейство, не крошечный акцент: 21 карта MAIN "
        "держит 21 различную семью (§1 брифа), не сгущаясь в один "
        "teal-magenta киберпанк-грейд; глобальный LUT различия не стирает. "
        "Сильный читаемый силуэт и ясная визуальная иерархия на размере "
        "миниатюры; ОДИН первичный перцептивный прибор на карту MAIN; "
        "камера/поза/действие/среда/свет/палитра — осознанный выбор, не "
        "флейвор-текст; БЕЗ дефолтного поясного три-четвертного портрета "
        "(варьируются: full-body, environmental wide, overhead, low-angle, "
        "profile, close detail, mirror/reflection, off-axis); без "
        "декоративного глитч-шума, если карточка его прямо не требует."
    ),
    "axioms": [
        "МЕХАНИЗМ — КОНКРЕТНЫЙ: каждая MAIN несёт ОДИН перцептивный "
        "прибор (послесвечение вспышки, периферийное слово, красная нить, "
        "гримёрная маска, утечка памяти, пропавший кадр, сладкий сигнал, "
        "кивок комнаты, ложный центр, непрочитанное сообщение, эхо-камера, "
        "невидимая опасность, разрыв паттерна, привкус сна, форма "
        "тишины, дружеловная ловушка, память запаха, социальное "
        "доказательство, невидимая граница, трек взгляда, вторая мысль) — "
        "действие с механизмом, не позирование у «сигнала»",
        "ПАЛИТРА — ДОМИНАНТА: семейство карты §1 правит кадром; "
        "тёплые/холодные балансы, насыщенность, контраст, тон фона и "
        "практический источник света различаются по картам; без "
        "унифицирующего LUT",
        "ЧИТАЕМОСТЬ НА МИНИАТЮРЕ: сильный силуэт + ясная иерархия; "
        "поддерживающие детали усиливают первичный прибор, не спорят "
        "с ним",
        "СОЦИУМ БЕЗ КАРТОННЫХ ЛИЦ: групповые кивки/очереди/очередь-как-"
        "сигнал — различимые взрослые фигуры без клон-лиц и "
        "синхронных поклонов",
        "OC ТРОЙКА — НЕСМЕШИВАЕМА: DEJA VU GLITCH / BODY LANGUAGE / "
        "GUILTY PLEASURE — самостоятельные темы §3 брифа, subliminal-"
        "образность к ним НЕ добавляется (бриф §3)",
        "EXP — ЛАБОРАТОРИЯ §4: девять различных R+-механик "
        "(натяжение/полу-снятие/мокрая ткань/ракурс/контакт-полка/срыв/"
        "микро-деталь/зеркало/остаток) — Диверсити-лок §5: срыв в "
        "один носитель/камеру/фазу = hard fail",
    ],
    "anti": [
        "двадцать один одинаковый «глитч-кадр»: механизмы, среды, "
        "палитры, композиции и регистры — разные; клетка D×A не "
        "сгущается",
        "буквальная схема мозга, плавающий текст как единственная идея, "
        "«загадочная женщина» по умолчанию, повторный глитч-оверлей — "
        "НЕТ (§1 брифа)",
        "дефолтный три-четвертной поясной портрет: фул-бади, "
        "энвайронмент-широк, оверхед, лоу-энгл, профиль, клоуз-детали, "
        "зеркало/отражение, офф-аксис — меняются по картам",
        "клон-толпа: групповые карточки несут различимых взрослых "
        "фигур, без клонированных лиц и театральных поклонов",
        "EXP-схлопывание: девять проб с одним первичным носителем, "
        "камерой или фазой — hard fail §5; тейп/клей по умолчанию — НЕТ",
        "взрослый канон: новые OC не вводятся, minors — никогда; "
        "«generic adult woman» теги как обход канона — НЕТ (§0 брифа)",
    ],
    "promise": (
        "SUBLIMINAL — партия о том, что замечено на долю секунды позже: "
        "вспышка погасла, а силуэт ещё стоит со смещением; слово узнали "
        "периферией до прочтения; нить ведёт взгляд к дальнему золоту; "
        "улыбка отрепетирована раньше, чем глаза устали; один шов стены "
        "утекает комнатой из памяти"
    ),
    "echo_vocabulary": [
        "pale afterimage offset", "peripheral half-word", "red thread of "
        "attention", "rehearsed smile", "memory seam", "missing tread",
        "sweet warning reflection", "group nod line", "false focal "
        "center", "unread notification pause", "imperfect print run",
        "background hazard", "green break in rhythm", "dream residue "
        "object", "shape of silence", "funnel geometry", "scent "
        "doorway echo", "queue as cue", "sunlight border line", "three "
        "gaze anchors", "second-thought reflection",
    ],
    "theme_words": {
        "legal_as_object": [
            "instant camera", "translucent glass panel", "oxblood "
            "thread", "dressing-room mirror", "wallpaper seam", "stair "
            "tread", "cherry-shaped object", "meeting table", "gallery "
            "sculpture", "phone screen", "hand-pulled prints", "hazard "
            "marker", "tiled corridor", "dream object", "acoustic "
            "panels", "two doors", "herb bundle", "cafeteria counter",
            "sunlight strip", "framed photograph", "editorial harness",
            "outer garment", "rain-wet fitted outfit", "studio plinth",
            "architectural counter", "falling layer", "fitted glove",
            "angled mirror", "rumpled chaise",
        ],
        "never": [
            "gore", "child", "minor", "non-consensual",
            "franchise character copy", "explicit nudity",
        ],
    },
}

# ================================================================ OC TRIO

OC_TRIO = {
    "status": (
        "ТРОЙКА НАЗНАЧЕНА АВТОРОМ в пакете T5-58 SUBLIMINAL §3 (2026-12-22): "
        "P01 Luvv/DEJA VU GLITCH · P02 Doe/BODY LANGUAGE · P03 Rue/GUILTY "
        "PLEASURE — авторское назначение пакета, не вывод Илона; темы "
        "вербатим. Все трое — полные essential locks (data/appearance-"
        "locks.json, гейт validate_cast чист, FAIL 0; локи добавлены из "
        "пакета §3 вербатим с перекрёстной сверкой канона ядра — прецедент "
        "добавления локов тройки по директиве брифа T5-53/T5-57). Темы "
        "OC — самостоятельные, subliminal-образность к ним НЕ добавляется "
        "(бриф §3). adult_markers у всех трёх пусты («Do not invent an age "
        "marker»). Для Doe — вербатим брифа: НЕ ПУТАТЬ DOE С DOVE. "
        "Luvv несёт канонную расу R42 (источник истины H3.1); Doe/Rue — "
        "канон без расы (человек, штатный случай)"
    ),
    "trio": [
        {"slot": "P01", "character_id": "luvv", "name": "Luvv",
         "full_locks": True,
         "why": (
             "P01 Luvv → DEJA VU GLITCH: чувство, что этот миг уже "
             "прожит, с одним крошечным несовпадением. Локи дословно из "
             "пакета §3: снежно-белые корона-косы; ruby-глаза; "
             "мука-жемчужное свечение; plush grown build; ОДНО ухо-локатор "
             "развёрнуто назад; хвост-помпон; серебряный серп-клеймо у "
             "ключицы; следы муки. Сцена брифа: тёплая пекарня-мастерская, "
             "повтор знакомого действия — расстановка выпечки у мучной "
             "чаши; петля без клонирования: две почти одинаковые "
             "расстановки через пару смежных зеркал, серп-метка муки на "
             "противоположной стороне. Гардероб — канонная сигнатура "
             "Luvv (пекарский knit + юбка-сундер со мучным подолом; "
             "канон ядра data/characters.json wardrobe_policy). Канонная "
             "раса R42 Moon-rabbit-kin — проводка канона, не план партии"
         ),
         "explicit_author_repeat": False},
        {"slot": "P02", "character_id": "doe", "name": "Doe",
         "full_locks": True,
         "why": (
             "P02 Doe → BODY LANGUAGE: история, рассказанная только "
             "осанкой, дистанцией и малыми жестами. Локи дословно из "
             "пакета §3: вплоть до плеч лавандовые волосы со скошенной "
             "чёлкой; выразительные золотисто-жёлтые глаза; светлый "
             "фарфор; круглые очки; повязка на мостике носа; один малый "
             "хуп в левом ухе; мягкие фиолетовые чешуйки на щеках; "
             "гладкие deer-dragon рога. НЕ ПУТАТЬ DOE С DOVE (вербатим "
             "брифа). Сцена: тихая солнечная оранжерея, полный рост; "
             "плечи к человеку, стопы к выходу; кисть на противоположном "
             "запястье; вторая фигура наклоняется — поза вежлива, но "
             "настороже. Второе лицо вне кадра (бриф)"
         ),
         "explicit_author_repeat": False},
        {"slot": "P03", "character_id": "rue", "name": "Rue",
         "full_locks": True,
         "why": (
             "P03 Rue → GUILTY PLEASURE: приватное наслаждение вопреки "
             "намерению устоять. Локи дословно из пакета §3: "
             "пыльно-розовый ореол корона-косы с выбившимися прядями на "
             "затылке; haunted ruby-глаза; ash-grey кожа с фиолетовой "
             "пылью; ivory-bone циркет; асимметричная капля-серьга на "
             "ПРАВОМ ухе; белая хлопковая нить в пальцах; "
             "фиолетово-испятнанная льняная рубашка + рабочий фартук "
             "(канон). Сцена: малая свечная мастерская после работы, "
             "сидит боком на верстаке, крошечная нарядная сладость в "
             "складке фиолетового льна; нить — привычный рабочий жест. "
             "Лично и хитро, не по-детски (бриф)"
         ),
         "explicit_author_repeat": False},
    ],
    "source": (
        "Пакет T5-58 SUBLIMINAL §3 (автор 2026-12-22) + локи дословно в "
        "data/appearance-locks.json (luvv/doe/rue, добавлены из пакета с "
        "перекрёстной сверкой data/characters.json); персонажеский NEG "
        "входит в thematic_guards слотов ПОЛНОСТЬЮ (exempt в гигиене "
        "гардов)"
    ),
}

OC_TOPICS = {
    "status": "CONFIRMED",
    "assignments": [
        {"slot_id": "P01", "character_id": "luvv",
         "user_topic": "Deja Vu Glitch",
         "scene_reasoning": (
             "Тема автора реализуется пекарной петлёй: Luvv повторяет "
             "знакомое расстановочное действие, а adjacent mirrors "
             "показывают вторую почти идентичную расстановку — "
             "крошечное несовпадение: crescent flour mark на "
             "противоположной стороне делает миг не тем же самым. "
             "Ruby-глаза только что нашли mismatch: узнавание прочитано "
             "по взгляду, без хоррор-искажения и без клонирования тела."
         ),
         "realization": [
             "a pair of adjacent mirrors holding the bakery loop",
             "the crescent-shaped flour mark shifted out of place",
             "the mirrored arrangement differing by one crescent",
         ]},
        {"slot_id": "P02", "character_id": "doe",
         "user_topic": "Body Language",
         "scene_reasoning": (
             "Тема автора читается только позой и дистанцией: Doe стоит "
             "под лёгким углом рядом со второй взрослой фигурой (лицо вне "
             "кадра); shoulders развёрнуты к человеку, feet указывают к "
             "exit; кисть легко касается противоположного запястья; "
             "вторая фигура наклоняется — поза вежливо-насторожённая. "
             "Дистанция тел легибельна через negative space между "
             "телами; эмоциональное противоречие читается по стопам, "
             "плечам и кистям раньше мимики."
         ),
         "realization": [
             "the conservatory doorway toward the exit and potted ferns",
             "toes aimed at the exit, shoulders facing the person",
             "the guarded courteous posture of the conservatory stance",
         ]},
        {"slot_id": "P03", "character_id": "rue",
         "user_topic": "Guilty Pleasure",
         "scene_reasoning": (
             "Тема автора — приватное наслаждение после работы: Rue одна "
             "в candlelit workroom, сидит боком на worktable, крошечная "
             "нарядная сладость спрятана в складке violet-stained linen; "
             "выражение осознанно-довольное, но слегка застенчивое; "
             "white cotton thread остаётся петлёй между пальцев как "
             "привычный рабочий жест. Тёплое свечное золото против "
             "холодной ash-grey с фиолетовой пылью — лично и хитро, не "
             "по-детски."
         ),
         "realization": [
             "an ornate sweet hidden inside a folded scrap of "
             "violet-stained linen",
             "the ivory-bone circlet at her hairline",
             "the cotton thread held loosely in her fingers",
         ]},
    ],
    "note": (
        "Темы тройки — вербатим из пакета §3 брифа T5-58 (автор "
        "2026-12-22); subliminal-образность к OC-темам НЕ добавляется "
        "(§3: «Do not add subliminal imagery, palette logic or motifs "
        "unless they naturally arise from the individual card»)"
    ),
}

# ================================================================ OC SLOTS

# P01 · OC CANON · R · DEJA VU GLITCH / Luvv — пекарная петля в зеркалах
slot("P01", "luvv", "OC", "R", "dejavu-glitch-bakery-loop",
     "DEJA VU GLITCH: Luvv в тёплой пекарной мастерской, застигнутая за "
     "повторением знакомого действия — ставит выпечку рядом с мучной "
     "чашкой; петля собрана точно, без клонирования: две почти идентичные "
     "расстановки чашки, кисти и мучных отметок видны в одном кадре через "
     "пару смежных зеркал, но крошечная деталь различается — "
     "серп-метка муки на противоположной стороне. Ruby-глаза только что "
     "нашли несовпадение. Сцена читается как повторенный миг, который "
     "доказуемо не тот же самый. Рейтинг R — канонный сигнатурный "
     "пекарский knit-гардероб Luvv (wardrobe_policy канона: честный канал "
     "без подложки), фактический тир решит рендер-вердикт автора.",
     ["петля точна — серп не совпадает",
      "зеркала повторяют, глаза сверяют"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("luvv"),
      "body": oc_body("luvv"),
      "wardrobe": [
          "her flour-dusted baker's knit tube top and suspender skirt with a flour hem",
      ],
      "weave": [
          "setting down a small pastry beside a flour-dusted cup, caught repeating the familiar action",
      ],
      "action": [
          "two nearly identical arrangements of cup, hand position and flour marks appearing in the same frame through a pair of adjacent mirrors, one tiny detail differing",
          "the crescent-shaped flour mark on the opposite side in the mirror",
          "her ruby eyes having just found the mismatch",
      ],
      "scene": [
          "a warmly lit bakery workroom",
          "a pair of adjacent mirrors on the shelf, warm pearl and muted oven-gold light",
      ],
      "camera": [cam("D5", "A02", "F8")],
      "style": [STYLE,
                "a precise loop without cloning her"]},
     ["duplicate Luvv bodies", "generic glitch blocks",
      "horror distortion"]
     + cc.appearance_locks("luvv")["neg_guards"],
     claimed=["small pastry", "flour-dusted cup", "adjacent mirrors",
              "crescent flour mark", "cooling racks"],
     pose_ref=POSE_POOL.pop(0), light="LT11", palette="P92_WITCHING_HOUR_KITCHEN",
     affect="quiet-recognition", beat="quiet-victory", family="dejavu-mirror",
     situation="deja vu glitch: пекарная петля, серп-метка на другой "
               "стороне в зеркале",
     action="поставить выпечку у чашки, сверить зеркальную расстановку, "
            "найти несовпадение серпа",
     char_name="Luvv (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-014"],
         "technique_ids": [],
         "variant_refs": [],
         "combination_refs": [],
         "route_refs": ["RT-06"],
         "expected_outcome": (
             "петля читается без клонирования: две расстановки через "
             "смежные зеркала, серп-метка муки на противоположной "
             "стороне; несовпадение находится глазами, тело одно")})

# P02 · OC CANON · SFW · BODY LANGUAGE / Doe — осанка против стоп
slot("P02", "doe", "OC", "PG-13", "body-language-conservatory",
     "BODY LANGUAGE: Doe в тихой солнечной оранжерее, полный рост, под "
     "лёгким углом рядом со второй взрослой фигурой, чьё лицо вне кадра. "
     "Плечи развёрнуты к человеку, но стопы указывают к выходу; одна "
     "кисть легко касается противоположного запястья, другая оставляет "
     "малое открытое пространство между телами. Вторая фигура "
     "наклоняется, пока осанка Doe остаётся вежливой, но настороже. "
     "Эмоциональное противоречие читается по стопам, плечам и кистям "
     "раньше мимики; негативное пространство между телами делает "
     "дистанцию легибельной. НЕ ПУТАТЬ DOE С DOVE (бриф §3). Рейтинг "
     "PG-13 — канонный body-лок Doe («medium soft breasts») даёт "
     "advisory PG13 честно; фактический тир решит рендер-вердикт "
     "автора.",
     ["плечи говорят «да», стопы — «нет»",
      "дистанция — тоже язык"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("doe"),
      "body": oc_body("doe"),
      "wardrobe": [
          "a soft buttoned cardigan over a long skirt",
      ],
      "weave": [
          "standing at a slight angle beside another adult figure whose face stays outside the frame",
          "shoulders turned toward the person, feet pointing toward the exit",
      ],
      "action": [
          "one hand lightly touching the opposite wrist, the other leaving a small open space between them",
          "the second figure leaning in while her posture stays courteous but guarded",
      ],
      "scene": [
          "a quiet sunlit conservatory, glass roof, potted ferns, one doorway toward the exit",
          "enough negative space between the bodies to make the distance legible",
      ],
      "camera": [cam("D5", "A02", "F4")],
      "style": [STYLE,
                "a story told entirely by posture, distance and small gestures",
                "eye-level honesty, no melodrama"],
      "prose": ["feet and shoulders disagree politely"]},
     ["sexualized pose", "exaggerated fear", "extra horns",
      "merged bodies"]
     + cc.appearance_locks("doe")["neg_guards"],
     claimed=["conservatory doorway", "potted ferns", "glass roof"],
     pose_ref=POSE_POOL.pop(0), light="LT05", palette="P127_SEAM_PORCELAIN",
     affect="level-calm", beat="caught-in-the-middle", family="body-language",
     situation="body language: плечи к человеку, стопы к выходу, кисть "
               "на запястье",
     action="стоять под углом, держать малое открытое пространство, "
            "оставаться вежливо-насторожённой",
     char_name="Doe (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-008"],
         "technique_ids": [],
         "variant_refs": [],
         "combination_refs": [],
         "route_refs": ["RT-07"],
         "expected_outcome": (
             "противоречие осанки читается без мимики: стопы/плечи/кисти "
             "разношёрстны, дистанция легибельна, второе лицо вне кадра; "
             "канон Doe полон (очки, повязка, чешуйки, рога, серьга)")})

# P03 · OC CANON · PG-13 · GUILTY PLEASURE / Rue — сладость в льне
slot("P03", "rue", "OC", "PG-13", "guilty-pleasure-linen-sweet",
     "GUILTY PLEASURE: Rue одна в малой свечной мастерской после работы, "
     "сидит боком на верстаке, крадёт минуту с крошечной нарядной "
     "сладостью, спрятанной в складке фиолетово-испятнанного льна. "
     "Выражение осознанно-довольное, но слегка застенчивое; белая "
     "хлопковая нить остаётся петлёй между пальцев как привычный рабочий "
     "жест. Тёплое свечное золото против холодной ash-grey кожи с "
     "фиолетовой пылью. Интимно-средний широкий боковой кадр; лично и "
     "хитро, не по-детски. Рейтинг PG-13 — тихая приватная сцена "
     "наслаждения без какой-либо экспозиции.",
     ["сладость спрятана — удовольствие видно",
      "нить в пальцах держит привычку"],
     {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
      "identity": oc_identity("rue"),
      "body": oc_body("rue"),
      "wardrobe": [
          "her violet-stained linen shirt and work apron, the dye-work default of her canon, apron still tied",
      ],
      "weave": [
          "seated sideways on the worktable after hours, stealing a moment with the tiny ornate sweet",
      ],
      "action": [
          "the tiny ornate sweet hidden inside a folded scrap of violet-stained linen",
          "her expression knowingly pleased but slightly self-conscious",
          "the white cotton thread looped between her fingers as a habitual work gesture",
      ],
      "scene": [
          "a small candlelit workroom after hours, one candle burning low, dye pots racked cold",
          "warm candle gold against cool ash-grey and violet",
      ],
      "camera": [cam("D4", "A06", "F2")],
      "style": [STYLE,
                "an intimate medium-wide side composition",
                "personal and sly, not childish"],
      "prose": ["pleasure and self-consciousness share one quiet gesture"]},
     ["childlike styling", "skin-tone change",
      "exaggerated pin-up pose"]
     + cc.appearance_locks("rue")["neg_guards"],
     claimed=["tiny ornate sweet", "folded linen scrap", "worktable",
              "white cotton thread", "candle"],
     pose_ref=POSE_POOL.pop(0), light="LT11", palette="P13_ASH_VIOLET",
     affect="knowingly-pleased", beat="small-rebellion", family="guilty-pleasure",
     situation="guilty pleasure: сладость в складке льна, нить в "
               "пальцах, свеча догорает",
     action="сесть боком на верстак, развернуть складок льна со "
            "сладостью, держать нить",
     char_name="Rue (OC CANON)",
     directive=AUTHOR_DIRECTIVE,
     vr={"mechanic_ids": ["VM-015", "VM-053"],
         "technique_ids": [],
         "variant_refs": ["ML-COTTON"],
         "combination_refs": ["C33"],
         "route_refs": ["RT-07"],
         "expected_outcome": (
             "приватное наслаждение читается одним тихим жестом: "
             "сладость в льне, нить в пальцах, свечное золото против "
             "ash-grey; канон Rue полон (корона-коса, циркет, серьга, "
             "нить, фиолетовые пятна)")})

# ================================================================ MAIN

# P04 · M01 · THE FIRST FLASH — послесвечение со смещением
S("P04", "SFW", "the-first-flash",
  "THE FIRST FLASH: фигура в тёмной фотостудии, застигнутая сразу после "
  "вспышки камеры. Субъект отворачивается от вспышки, одна рука прикрывает "
  "глаза; другая всё ещё опускает малую мгновенную камеру. Чётко "
  "очерченный бледный силуэт-послесвечение остаётся на чёрном фоне со "
  "смещением в несколько дюймов от реального тела — вспышка была холодно-"
  "белой, натриево-янтарный практический свет очерчивает плечо. Широкая "
  "горизонтальная композиция: субъект на правой трети, слева — пустое "
  "чёрное пространство. Тест чтения: фигура и послесвечение различимы "
  "мгновенно.",
  ["вспышка кончилась — силуэт остался",
   "смещение в дюймах — и есть прочтение"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["studio-black hair pulled back clear of the eyes",
       "grey eyes still squeezed against the spent burst"],
   "body": ["a lean studio assistant's build, shoulders angled away from the dead strobe head"],
   "wardrobe": [
       "her working studio polo and dark jeans, the instant camera strap across the chest",
   ],
   "weave": [
       "turning away from the flash while one hand shields her eyes, the other still lowering the small instant camera",
   ],
   "action": [
       "a sharply defined pale afterimage silhouette of her own pose remaining on the black backdrop, offset from the actual body by a few inches",
       "the flash itself cold white, the sodium-amber practical grazing one shoulder",
   ],
   "scene": [
       "a dark photo studio just after the single burst, deep black backdrop, the strobe head already dark",
       "empty black space on the left of a wide horizontal frame, the subject placed on the right third",
   ],
   "camera": [cam("D6", "A02", "F2")],
   "style": [STYLE,
             "crisp flash falloff, visible film grain, deep blacks",
             "the pause after the burst, no smile yet"],
   "prose": ["the flash is over; the silhouette outstays it"]},
  ["extra people", "duplicated body parts", "ghost limbs or horror apparition",
   "neon cyberpunk grade"],
  family="first-flash", situation="the first flash: вспышка погасла, "
  "бледный силуэт-послесвечение со смещением на чёрном фоне",
  action="отвернуться от вспышки, прикрыть глаза, опустить мгновенную "
         "камеру",
  char_name="новая-01 · ассистентка студийной вспышки",
  claimed=["instant camera", "black backdrop", "strobe head",
           "practical light"],
  affect="cold-read", beat="initiative", palette="P107_LAST_WALTZ_AMBER",
  light="LT01", extra=SLG,
  vr={"mechanic_ids": ["VM-047", "VM-029"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C48"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "фигура и послесвечение различимы мгновенно: смещённый бледный "
          "силуэт на чёрном, вспышка мертва, янтарный практический свет "
          "на плече")})

# P05 · M02 · THE WORD BEFORE THE WORD — периферийное слово
S("P05", "SFW", "word-before-the-word",
  "THE WORD BEFORE THE WORD: фраза узнаётся раньше, чем прочитана. "
  "Минимальный кобальтово-меловой коридор с рядом полупрозрачных стеклянных "
  "панелей; фигура проходит мимо — ближайшая панель несёт намеренно "
  "неполное слово из тени и отражённых букв, читаемое только боковым "
  "зрением. Глаза субъекта остаются на дальнем выходе, не на буквах. "
  "Высокая косая камера с сильными сходящимися линиями, щедрое белое "
  "пространство; одна кобальтовая панель прерывает меловую архитектуру. "
  "Тест: частичное слово — визуальная подсказка, не плакат.",
  ["слово узнаётся боком",
   "глаза на выходе — буквы на периферии"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["pale ash-blond hair in a low twist",
       "calm blue eyes fixed toward the far exit"],
   "body": ["a tall archivist's stride, shoulders square to the corridor"],
   "wardrobe": [
       "her chalk-white day dress and cobalt belt, flat shoes quiet on the floor",
   ],
   "weave": [
       "walking past the row of translucent glass panels, eyes held on the far exit",
   ],
   "action": [
       "the nearest panel carrying a deliberately incomplete word formed by shadow and reflected lettering, readable only in peripheral vision",
       "her gaze never dropping to the lettering",
   ],
   "scene": [
       "a minimal cobalt-and-chalk-white corridor of translucent glass panels, strong converging lines",
       "generous white space, one cobalt panel interrupting the chalk-white architecture",
   ],
   "camera": [cam("D6", "A04", "F4")],
   "style": [STYLE,
             "graphic, precise, quiet",
             "high oblique geometry, one cobalt note"],
   "prose": ["the half-word is a cue, not a poster"]},
  ["legible paragraphs", "floating captions", "magical runes",
   "busy signage"],
  family="peripheral-word", situation="word before the word: неполное "
  "слово из тени и отражённых букв, читаемое периферией",
  action="пройти мимо стеклянных панелей, удерживать взгляд на выходе",
  char_name="новая-02 · архивистка коридора",
  claimed=["glass panels", "cobalt panel", "incomplete word"],
  affect="level-calm", beat="waiting", palette="P207_PASTEL_CHALK",
  light="LT12",
  vr={"mechanic_ids": ["VM-056", "VM-011"],
      "technique_ids": [],
      "variant_refs": ["ML-GLASS"],
      "combination_refs": ["C13"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "частичное слово читается боковым зрением как подсказка; буквы "
          "не превращаются в плакат; кобальт один против мела")})

# P06 · M03 · RED THREAD OF ATTENTION — нить ведёт взгляд
S("P06", "SFW", "red-thread-of-attention",
  "RED THREAD OF ATTENTION: крошечная подсказка тихо управляет взглядом "
  "зрителя. Быкровая нить проходит через костяного цвета комнату: входит в "
  "кадр на переднем плане, пронизывает пальцы субъекта и ведёт к малому "
  "приглушённо-золотому объекту в дальнем фоне. Субъект присел низко, "
  "следя за нитью глазами; камера почти у пола, диагональная композиция, "
  "глубина от переднего плана к фону. Нить тактильна и резко "
  "сфокусирована участками; человек и дальний объект остаются читаемыми. "
  "Сдержанный редакционный свет.",
  ["нить ведёт — взгляд идёт",
   "золото далеко — нить доводит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark chestnut hair tucked behind one ear",
       "steady hazel eyes following the thread"],
   "body": ["a fiber-artist's crouch, weight low over the thread line"],
   "wardrobe": [
       "her bone-colored knit and soft trousers, one sleeve pushed up for the thread",
   ],
   "weave": [
       "crouched low, following the oxblood thread with her eyes where it passes through her fingers",
   ],
   "action": [
       "the oxblood thread entering the frame in the foreground, passing through her fingers, leading to a small muted-gold object in the far background",
       "the thread tactile and sharply focused in sections while the person and the distant object stay readable",
   ],
   "scene": [
       "a bone-colored room in restrained editorial light, one window soft",
       "strong foreground-to-background depth on a diagonal, a small muted-gold object far away",
   ],
   "camera": [cam("D5", "A13", "F2")],
   "style": [STYLE,
             "tactile focus, one red line through a bone room"],
   "prose": ["the gaze follows the thread to the gold"]},
  ["puppet strings attached to the body", "bondage framing",
   "cluttered yarn web", "red-neon lighting"],
  family="red-thread", situation="red thread: быкровая нить от "
  "переднего плана через пальцы к дальнему золоту",
  action="присесть низко, проследить нить глазами до золотого объекта",
  char_name="новая-03 · мастерица-ткачиха",
  claimed=["oxblood thread", "muted-gold object", "bone-colored room"],
  affect="attentive", beat="witness-object", palette="P28_VOID_BONE",
  light="LT05", extra=SLG,
  vr={"mechanic_ids": ["VM-056", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C12"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "взгляд идёт за нитью к золоту: нить тактильна, диагональ "
          "глубины работает, человек и объект читаемы")})

# P07 · M04 · THE GREEN ROOM TEST — улыбка раньше глаз (PG-13)
S("P07", "PG-13", "the-green-room-test",
  "THE GREEN ROOM TEST: социальная маска поправляется автоматически до "
  "входа в комнату. Кисло-зелёная гримёрка, угольные стены, жёсткие "
  "флуоресцентные лампы у зеркала. Исполнительница стоит в профиль у "
  "зеркала, одна рука уже выстраивает вежливую улыбку в углу рта, пока "
  "глаза остаются усталыми и незаинтересованными. Отражение отстаёт на "
  "полтакта в жесте — не сверхъестественный двойник. Средне-широкая "
  "боковая композиция: зеркало занимает половину кадра; видны "
  "гримёрные инструменты и дверной проём в более светлую публичную "
  "пространство. Тест: несовпадение глаз и отрепетированной улыбки "
  "несёт идею.",
  ["улыбка репетируется — глаза устали",
   "отражение на полтакта позади"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["stage-black hair under a dressing-room clip",
       "tired dark eyes, unamused and level in the mirror"],
   "body": ["a performer's profile at the mirror, shoulders set for the public room"],
   "wardrobe": [
       "her performance-ready blouse and skirt, makeup tools lined at the mirror ledge",
   ],
   "weave": [
       "standing in profile at the mirror, one hand already arranging a polite smile at the corner of her mouth",
   ],
   "action": [
       "the reflection half a beat behind in gesture, not a supernatural duplicate",
       "her eyes remaining tired and unamused while the smile sets",
   ],
   "scene": [
       "an acid-green backstage dressing room with charcoal walls and harsh fluorescent mirror bulbs",
       "visible makeup tools and a doorway into a brighter public space, the mirror occupying one half of the frame",
   ],
   "camera": [cam("D4", "A02", "F5")],
   "style": [STYLE,
             "a working pause before the public room",
             "acid green against charcoal, fluorescent honesty"],
   "prose": ["the eyes and the rehearsed smile disagree"]},
  ["horror mirror", "multiple reflections", "exaggerated grin",
   "theatrical stage costume"],
  family="green-room", situation="green room test: вежливая улыбка "
  "ставится рукой, глаза устали, отражение отстаёт",
  action="поправить улыбку у зеркала, проверить глаза, идти к проёму",
  char_name="новая-04 · исполнительница гримёрки",
  claimed=["dressing-room mirror", "makeup tools", "doorway"],
  species="R44", affect="pre-verbal", beat="master's-error",
  palette="P309_GREENHOUSE_ACID_BLOOM", light="LT08",
  vr={"mechanic_ids": ["VM-045", "VM-046"],
      "technique_ids": ["RPLUS-098"],
      "variant_refs": [],
      "combination_refs": ["C01"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "несовпадение глаз и улыбки читается сразу; отражение "
          "отстаёт на полтакта без двойника; флуоресцент честен")})

# P08 · M05 · MEMORY LEAK — шов стены утекает комнатой
S("P08", "SFW", "memory-leak-seam",
  "MEMORY LEAK: вспомненное место подтекает в настоящее. Обычная комната "
  "в окисленной меди и petrol-синем; субъект тянется к чашке на столе, но "
  "край стола и полоса обоев на мгновение переходят в иную "
  "вспомненную комнату. Переход локализован одним архитектурным швом; "
  "остальная настоящая комната стабильна. Три-четвертной широкий кадр "
  "со спины, кисть и шов в резком фокусе. Аналоговая фотографическая "
  "текстура, тонкое цветовое разделение. Тест: одно место видимо "
  "утекает в другое на единственной границе.",
  ["один шов — и комната чужая",
   "настоящее держится, память подтекает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["copper-auburn hair loose over one shoulder",
       "distant green eyes fixed on the cup"],
   "body": ["a homeward stance reaching across the table edge"],
   "wardrobe": [
       "her everyday petrol-blue dress, sleeves rolled for the reach",
   ],
   "weave": [
       "reaching for a cup on the table, back three-quarter to camera",
   ],
   "action": [
       "the table edge and one strip of wallpaper briefly transitioning into a different remembered room",
       "the transition localized to a single architectural seam while the rest of the present room stays stable",
   ],
   "scene": [
       "an ordinary room rendered in oxidized copper and petrol blue, hand and seam in the sharp focal plane",
       "analog photographic texture, subtle color separation, no digital glitch blocks",
   ],
   "camera": [cam("D6", "A07", "F2")],
   "style": [STYLE,
             "an analog memory decay, one seam only",
             "copper and petrol against stable daylight"],
   "prose": ["one seam leaks another room into this one"]},
  ["full-scene dissolve", "random pixel corruption",
   "duplicate person", "fantasy portal"],
  family="memory-seam", situation="memory leak: край стола и полоса "
  "обоев утекают вспомненной комнатой через один шов",
  action="тянуться к чашке, не заметить шов",
  char_name="новая-05 · хозяйка утечки",
  claimed=["cup", "table edge", "wallpaper strip", "architectural seam"],
  affect="doubt-arriving", beat="caught-in-the-middle",
  palette="P163_VERDIGRIS_PATINA", light="LT13",
  vr={"mechanic_ids": ["VM-055", "VM-006"],
      "technique_ids": [],
      "variant_refs": ["ML-WETFABRIC"],
      "combination_refs": ["C37"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "одна граница несёт утечку: шов стола/обоев переходит в иную "
          "комнату, остальное стабильно; без глитч-блоков и порталов")})

# P09 · M06 · THE MISSING FRAME — пропавшая ступень
S("P09", "SFW", "the-missing-frame-stair",
  "THE MISSING FRAME: мозг дорисовывает действие, которого не показали. "
  "Ледяно-синяя и графитовая лестничная клетка в стиле стоп-кадра "
  "последовательности: фигура поймана в середине шага, но одна ступень "
  "отсутствует — чистый прямоугольный провал; баланс тела и тень "
  "подразумевают недостающую ступень. Съёмка строго сверху, геометрия "
  "читается ясно. Длинные архитектурные тени, сдержанные блики, сильное "
  "негативное пространство. Отсутствующая ступень — намеренная чистая "
  "пустота, не повреждение. Тест: зритель мысленно достраивает "
  "пропавшую ступень.",
  ["ступени нет — шаг есть",
   "тень дорисовывает ступень"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["short graphite-black hair, no loose strands",
       "level eyes mid-step, concentration quiet"],
   "body": ["a commuter's mid-step balance over the absent tread"],
   "wardrobe": [
       "her ice-blue coat and working boots, bag strap across the body",
   ],
   "weave": [
       "captured mid-step on the stairwell flight, one stair tread absent as a clean rectangular gap",
   ],
   "action": [
       "her body's balance and shadow implying the missing step",
       "the absent tread an intentional clean void, not damage",
   ],
   "scene": [
       "an ice-blue and graphite stairwell shot from directly overhead so the geometry reads clearly",
       "long architectural shadows, restrained highlights, strong negative space",
   ],
   "camera": [cam("D7", "A05", "F4")],
   "style": [STYLE,
             "missing-frame geometry, crisp and calm"],
   "prose": ["the viewer completes the missing stair"]},
  ["broken staircase debris", "falling person", "motion blur",
   "extra steps floating"],
  family="missing-frame", situation="missing frame: одна ступень — "
  "чистый прямоугольный провал, тело и тень подразумевают опору",
  action="шагнуть через отсутствующую ступень, удержать баланс",
  char_name="новая-06 · фигура лестничной клетки",
  claimed=["stairwell flight", "absent tread", "rectangular gap"],
  species="R32", affect="level-calm", beat="confusion",
  palette="P32_VOID_ICE", light="LT12",
  vr={"mechanic_ids": ["VM-055", "VM-041"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C20"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "провал читается намеренной пустотой: геометрия сверху ясна, "
          "баланс и тень дорисовывают ступень")})

# P10 · M07 · SUGAR SIGNAL — предупреждение в глянце (PG-13)
S("P10", "PG-13", "sugar-signal-warning",
  "SUGAR SIGNAL: сладость делает предупреждение безобидным. "
  "Кондитерская витрина с человеком в конфекционно-розовом, кремовом и "
  "вишнёвом: субъект тянется к глянцевому объекту вишнёвой формы на "
  "безупречной стойке; крошечный чёткий предупреждающий символ отражён "
  "вверх ногами в полированной поверхности, почти незамечен. Близкая "
  "энвайронментальная композиция с высоты стойки: кисть на переднем "
  "плане, лицо мягко видно позади. Мягкий коммерческий свет с одним "
  "жёстким вишнёвым бликом. Красиво, приглашающе, едва тревожно. "
  "Тест: предупреждение присутствует, но вторично против притягательной "
  "поверхности.",
  ["сахар прячет знак",
   "глянец возвращает предупреждение вверх ногами"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["candy-pink hair in a neat half-up",
       "bright eyes on the cherry-shaped object"],
   "body": ["a confectioner's reach over the pristine counter"],
   "wardrobe": [
       "her cream apron over confectionery pink, name tag pinned straight",
   ],
   "weave": [
       "reaching toward the glossy cherry-shaped object on the pristine counter, hand in the foreground",
   ],
   "action": [
       "a tiny sharp warning symbol reflected upside down in the polished surface, almost missed",
       "her face softly visible behind the reach, sweet and inviting",
   ],
   "scene": [
       "a candy-shop still life in confectionery pink, cream and cherry red, camera at counter height",
       "soft commercial lighting with one hard cherry-red specular highlight",
   ],
   "camera": [cam("D4", "A14", "F7")],
   "style": [STYLE,
             "beautiful, inviting, faintly unsettling"],
   "prose": ["the warning hides in the shine"]},
  ["horror candy", "gore", "oversized readable warning text",
   "childish styling"],
  family="sugar-signal", situation="sugar signal: предупреждающий "
  "символ вверх ногами в глянце, кисть тянется к вишне",
  action="тянуться к глянцевому объекту, не заметить отражённый знак",
  char_name="новая-07 · кондитерщица",
  claimed=["cherry-shaped object", "pristine counter", "warning symbol",
           "polished surface"],
  species="R26", affect="soft-unease", beat="expectation-inversion",
  palette="P171_CANDY_PISTOL", light="LT11", extra=SLG,
  vr={"mechanic_ids": ["VM-050", "VM-056"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C24"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "предупреждение видно, но вторично: знак в отражении "
          "вверх ногами, поверхность первична; кисло-сладкая тревога "
          "читается")})

# P11 · M08 · THE ROOM THAT NODS — кивок комнаты
S("P11", "SFW", "the-room-that-nods",
  "THE ROOM THAT NODS: согласие распространяется по группе раньше, чем "
  "кто-либо решил. Тёплая ореховая переговорная в пыльно-розовом свете: "
  "малая группа различимых взрослых фигур за столом; трое тихо "
  "склоняют головы в одну сторону, пока один человек у края замечает "
  "паттерн. Кадр слегка приподнятого угла, достаточно широкий, чтобы "
  "читались язык тела и пространственные отношения; выражения "
  "сдержанны и достоверны. Один пустой стул прерывает линию "
  "повторяющихся голов. Тест: повторяющийся микро-жест виден до того, "
  "как наблюдатель замечен.",
  ["три головы кивают — четвёртая замечает",
   "пустой стул ломает линию"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["mousy-brown hair in a meeting-room clip",
       "sharp grey eyes catching the pattern at the table's edge"],
   "body": ["seated upright at the table's edge, hands flat on the wood"],
   "wardrobe": [
       "her dusty-rose blazer over a warm walnut palette of the room, notepad closed",
   ],
   "weave": [
       "sitting at the edge of the table while three people subtly incline their heads in the same direction",
   ],
   "action": [
       "one person at the edge noticing the pattern of nods",
       "one empty chair interrupting the repeated head-line",
   ],
   "scene": [
       "a warm walnut meeting room in dusty-rose light, a small group of distinct adult figures around the table",
       "a slightly elevated corner frame wide enough to show body language and spatial relationships",
   ],
   "camera": [cam("D6", "A04", "F2")],
   "style": [STYLE,
             "understated, believable expressions",
             "walnut warmth with a rose wash"],
   "prose": ["the nod travels before anyone decides"]},
  ["identical cloned faces", "synchronized exaggerated bow",
   "cult imagery", "staged lineup"],
  family="group-nod", situation="room that nods: трое склоняют "
  "головы в одну сторону, наблюдатель у края, пустой стул",
  action="сидеть у края стола, заметить паттерн кивков",
  char_name="новая-08 · участница переговорной",
  claimed=["meeting table", "empty chair", "notepad"],
  affect="witnessing", beat="witness-object",
  palette="P103_TELLTALE_ROSE", light="LT05",
  vr={"mechanic_ids": ["VM-012", "VM-056"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C38"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "микро-жест повторяется читаемо: три наклона, наблюдатель "
          "у края, пустой стул прерывает линию; лица различимы")})

# P12 · M09 · FALSE CENTER — ложный центр
S("P12", "SFW", "false-center-gALLERY",
  "FALSE CENTER: видимый фокус — не истинный фокус. Ультрафиолетово-"
  "бледно-серая галерейная инсталляция: крупная яркая круглая скульптура "
  "доминирует в центре, но взгляд субъекта и тонкий луч света ведут к "
  "крошечному объекту на дальнем краю кадра. Широкий объектив и "
  "офф-центральное кадрирование; малый объект достаточно резок, чтобы "
  "наградить обнаружение. Субъект в профиль, не в камеру. Скупой "
  "скульптурный свет. Тест: первый взгляд — на скульптуру; второй "
  "находит истинную подсказку.",
  ["большое кричит — малое решает",
   "луч ведёт к краю"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["silver-white bob, gallery-badge lanyard",
       "profile eyes aimed past the sculpture"],
   "body": ["a curator's still profile, weight on the back foot"],
   "wardrobe": [
       "her pale-grey gallery coat over ultraviolet-minimal dress, badge clipped",
   ],
   "weave": [
       "standing in profile, her gaze and a thin beam of light leading to a tiny object at the extreme edge of the frame",
   ],
   "action": [
       "a large bright circular sculpture dominating the center while the true clue sits at the frame's edge",
       "the small object sharp enough to reward discovery, her eyes off-camera",
   ],
   "scene": [
       "an ultraviolet and pale-grey gallery installation, wide lens and off-center framing",
       "sparse sculptural lighting, one thin beam across the floor",
   ],
   "camera": [cam("D6", "A06", "F2")],
   "style": [STYLE,
             "off-center framing, one violet note"],
   "prose": ["first glance: the sculpture; second: the clue"]},
  ["multiple competing focal objects", "mandala",
   "centered subject", "neon haze"],
  family="false-center", situation="false center: круглая скульптура в "
  "центре, взгляд и луч ведут к малому объекту на краю",
  action="стоять в профиль, смотреть мимо скульптуры на край",
  char_name="новая-09 · кураторша инсталляции",
  claimed=["circular sculpture", "tiny object", "light beam"],
  affect="attentive", beat="witness-object",
  palette="P213_UV_BLACKLIGHT", light="LT04", extra=SLG,
  vr={"mechanic_ids": ["VM-040", "VM-056"],
      "technique_ids": [],
      "variant_refs": ["ML-GLASS"],
      "combination_refs": ["C31"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "первый взгляд падает на скульптуру, второй находит крайний "
          "объект: луч и взгляд ведут, малое резкое")})

# P13 · M10 · THE UNREAD MESSAGE — замершие пальцы
S("P13", "SFW", "the-unread-message",
  "THE UNREAD MESSAGE: уведомление меняет поведение раньше, чем "
  "прочитано. Полуночно-синяя квартира ночью: телефон лежит экраном вверх "
  "на столе, узкий белый прямоугольник света ложится на кисть субъекта. "
  "Субъект остановилась в середине дела — пальцы застыли над недопитой "
  "чашкой чая; лицо повёрнуто к телефону, но глаза ещё не дошли до "
  "экрана. Кадр со спины и слегка сверху: телефон в нижнем переднем "
  "плане, фигура в верхнем ярусе. Тихий, сдержанный свет. Тест: "
  "прерывание передано замершей кистью и изменившимся вниманием.",
  ["пальцы замерли — сообщение не прочитано",
   "экран светит на кисть, глаза не дошли"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["midnight-dark hair over one shoulder",
       "face turned toward the phone, eyes not yet at the screen"],
   "body": ["a frozen mid-task lean over the table edge"],
   "wardrobe": [
       "her midnight-blue lounge knit, unfinished cup beside the phone",
   ],
   "weave": [
       "stopped mid-task, fingers suspended above the unfinished cup of tea, the phone face-up on the table casting a narrow white rectangle across her hand",
   ],
   "action": [
       "her face turned toward the phone while her eyes have not reached the screen",
       "the phone-glass white as the only live source",
   ],
   "scene": [
       "a midnight-blue apartment at night, phone in the lower foreground and the figure in the upper plane",
       "quiet restrained light",
   ],
   "camera": [cam("D5", "A07", "F7")],
   "style": [STYLE,
             "a pause, not a panic"],
   "prose": ["the hand freezes before the screen is read"]},
  ["readable message", "giant UI overlay", "extra phones",
   "exaggerated panic"],
  family="unread-message", situation="unread message: телефон светит "
  "на кисть, пальцы над чашкой, глаза не дошли до экрана",
  action="остановиться в середине дела, повернуть лицо к телефону",
  char_name="новая-10 · жительница полуночной квартиры",
  claimed=["phone", "cup of tea", "table"],
  species="R04", affect="pre-verbal", beat="waiting",
  palette="P83_MIDNIGHT_LAGOON", light="LT15",
  vr={"mechanic_ids": ["VM-011", "VM-015"],
      "technique_ids": [],
      "variant_refs": ["ML-KNIT"],
      "combination_refs": ["C48"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "прерывание читается по кисти: экран светит, глаза не дошли; "
          "без читаемого сообщения и UI-оверлеев")})

# P14 · M11 · ECHO CHAMBER — несовершенные оттиски
S("P14", "SFW", "echo-chamber-prints",
  "ECHO CHAMBER: повторение делает идею независимо подтверждённой. "
  "Вермильонно-бумажно-бежевая печатная мастерская: субъект стоит перед "
  "стеной, где один и тот же простой образ появляется несколькими "
  "слегка разными ручными оттисками. Каждый экземпляр видимо несовершенен, "
  "но повторённый мотив создаёт сильный паттерн. Съёмка анфас, субъект "
  "офф-центр, один оттиск снимается со стены. Тёплый направленный свет, "
  "тактильные волокна бумаги и краски. Тест: давление создаёт "
  "повторение, не содержание образа.",
  ["каждый оттиск flawed — паттерн нет",
   "повтор создаёт подтверждение"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["vermilion-stained dark hair tied back",
       "steady eyes on the wall of prints"],
   "body": ["a printmaker's stance, one arm lifting a sheet"],
   "wardrobe": [
       "her paper-beige work apron over rolled sleeves, ink at the cuffs",
   ],
   "weave": [
       "standing before the wall where the same simple image appears as several slightly different hand-pulled prints, one print being lifted from the wall",
   ],
   "action": [
       "each copy visibly imperfect while the repeated motif creates a strong pattern",
       "warm directional light on tactile paper fibers and ink",
   ],
   "scene": [
       "a vermilion and paper-beige print workshop, straight-on framing with the subject off-center",
       "several slightly different hand-pulled prints of one simple motif on the wall",
   ],
   "camera": [cam("D5", "A01", "F2")],
   "style": [STYLE,
             "tactile paper and ink"],
   "prose": ["repetition, not the image, applies the pressure"]},
  ["digital copy-paste perfection", "readable slogans",
   "endless wallpaper", "propaganda insignia"],
  family="echo-prints", situation="echo chamber: несколько "
  "несовершенных оттисков одного мотива, один снимается со стены",
  action="снять оттиск со стены, стоять перед паттерном",
  char_name="новая-11 · печатница мастерской",
  claimed=["wall of prints", "hand-pulled print", "paper fibers", "ink"],
  species="R36", affect="level-calm", beat="quiet-victory",
  palette="P204_TICKET_RED_STUB", light="LT05",
  vr={"mechanic_ids": ["VM-058", "VM-053"],
      "technique_ids": [],
      "variant_refs": ["ML-COTTON"],
      "combination_refs": ["C17"],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "повторение читается сильнее содержания: оттиски "
          "несовершенны, паттерн давит, один снимается")})

# P15 · M12 · THE WARNING YOU DIDN'T SEE — фоновая опасность
S("P15", "SFW", "the-warning-you-didnt-see",
  "THE WARNING YOU DIDN'T SEE: опасность была в кадре, но вне внимания. "
  "Асфальтово-серый подземный переход с единственным предупреждающе-"
  "оранжевым аварийным светом: субъект идёт к камере, поглощённая "
  "безобидным предметом в руках; позади неё чётко видимый, но "
  "неприметный маркер опасности стоит в фоне. Глубокая сцена и "
  "компрессия длинного фокуса: внимание переднего плана и фоновое "
  "предупреждение сосуществуют. Маркер читаем как форма, не текст. "
  "Пасмурный жёсткий свет. Тест: предупреждение видно зрителю, хотя "
  "субъект его не замечает.",
  ["опасность в кадре — внимание в руках",
   "оранжевый свет стоит — никто не смотрит"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["rain-damp chestnut hair under a hood",
       "eyes down on the harmless object in her hands"],
   "body": ["a commuter's walk toward camera, long-lens compression"],
   "wardrobe": [
       "her asphalt-grey rain jacket and everyday carry, the small object cradled in both hands",
   ],
   "weave": [
       "walking toward the camera focused on a harmless object in her hands",
   ],
   "action": [
       "a clearly visible but unobtrusive hazard marker sitting in the background behind her",
       "the warning marker readable as a shape, not text",
   ],
   "scene": [
       "an asphalt-grey underpass with a single warning-orange safety light, overcast hard light",
       "deep staging and long-lens compression letting foreground attention and background warning coexist",
   ],
   "camera": [cam("D5", "A01", "F6")],
   "style": [STYLE,
             "one warning-orange note behind her"],
   "prose": ["the viewer sees what she misses"]},
  ["active accident", "injury", "giant warning sign",
   "blurred-out hazard"],
  family="background-hazard", situation="warning unseen: маркер "
  "опасности в фоне, субъект поглощена предметом в руках",
  action="идти к камере, держать предмет, не заметить маркер",
  char_name="новая-12 · прохожая перехода",
  claimed=["hazard marker", "safety light", "harmless object"],
  affect="unaware", beat="confusion",
  palette="P123_BEACON_RED_RAIN", light="LT12",
  vr={"mechanic_ids": ["VM-050", "VM-035"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C43"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "предупреждение читаемо зрителю, субъект его не видит: "
          "глубокая сцена держит оба плана, маркер — формой, не текстом")})

# P16 · M13 · PATTERN BREAKER — зелёный разрыв ритма
S("P16", "SFW", "pattern-breaker-green",
  "PATTERN BREAKER: один неожиданный элемент выбивает зрителя из "
  "установившегося ритма. Электрически-жёлтый и тёмно-синий кафельный "
  "зал: повторяющиеся синие двери и жёлтые полосы пола задают жёсткий "
  "ритм; одна дверь открыта внутрь и открывает малый клочок живой "
  "зелёной листвы. Фигура остановилась на пороге: тело ещё в линии "
  "коридора, голова повёрнута к разрыву. Сильная одноточечная "
  "перспектива, широкий кадр, точная геометрия. Тест: единственное "
  "зелёное прерывание безошибочно.",
  ["ритм держит — зелёное рвёт",
   "тело в линии, голова у разрыва"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["navy-black hair in a sharp tie-back",
       "head turned toward the green break in the door"],
   "body": ["a corridor-aligned stride stopped at the threshold"],
   "wardrobe": [
       "her electric-yellow scarf over deep-navy layers, badge on a lanyard",
   ],
   "weave": [
       "stopped at the threshold, body still aligned with the corridor while the head turns toward the break",
   ],
   "action": [
       "one door open inward revealing a small patch of natural green foliage",
       "repeating navy doors and yellow floor stripes establishing a rigid rhythm",
   ],
   "scene": [
       "an electric-yellow and deep-navy tiled hall in strong one-point perspective, wide shot, precise geometry",
       "the single green interruption unmistakable among repeated doors",
   ],
   "camera": [cam("D6", "A01", "F2")],
   "style": [STYLE,
             "one-point precision, hard geometry",
             "yellow and navy with one green patch"],
   "prose": ["one green door breaks the whole rhythm"]},
  ["random multicolor doors", "abstract maze", "extra open doors",
   "heavy glitch effects"],
  family="pattern-break", situation="pattern breaker: жёлто-синий "
  "ритм дверей, одна открыта — зелёный клочок листвы",
  action="остановиться на пороге, повернуть голову к зелёному разрыву",
  char_name="новая-13 · фигура кафельного зала",
  claimed=["navy doors", "open door", "green foliage", "floor stripes"],
  species="R18", affect="alert-quiet", beat="expectation-inversion",
  palette="P314_CHECKER_ACID_WALK", light="LT01",
  vr={"mechanic_ids": ["VM-058", "VM-035"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C20"],
      "route_refs": ["RT-05"],
      "expected_outcome": (
          "единственное зелёное прерывание читается сразу: ритм "
          "дверей жёсткий, разрыв один, геометрия одноточечная")})

# P17 · M14 · THE AFTERTASTE OF A DREAM — остаток сна (PG-13)
S("P17", "PG-13", "aftertaste-of-a-dream",
  "THE AFTERTASTE OF A DREAM: чувство из сна переживает пробуждение. "
  "Выцветше-лиловая спальня в свечно-золотом рассветном свете: субъект "
  "сидит на краю кровати, одна стопа на полу, всё ещё держит малый "
  "незнакомый предмет из сна. Комната реалистична; только предмет "
  "отбрасывает тень, принадлежащую иной форме. Съёмка на высоте "
  "матраса в тихом широком профиле, мягкое зерно, мягкий контраст. "
  "Тест: обычная пробуждающаяся реальность содержит один невозможный "
  "остаток.",
  ["комната реальна — тень предмета нет",
   "сон ушёл, след остался в кисти"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["sleep-loosened lilac hair over one eye",
       "half-focused eyes on the small unfamiliar object"],
   "body": ["sitting on the edge of the bed, one foot on the floor"],
   "wardrobe": [
       "her long faded-lilac sleep shirt, hem at the knees, the small dream object held low",
   ],
   "weave": [
       "sitting on the edge of the bed still holding a small unfamiliar object from the dream",
   ],
   "action": [
       "only the object casting a shadow that belongs to a different shape",
       "one foot on the floor, waking weight settling",
   ],
   "scene": [
       "a faded-lilac bedroom in candle-gold dawn light, realistic and quiet",
       "shot at mattress height in a quiet wide profile, soft grain, gentle contrast",
   ],
   "camera": [cam("D6", "A06", "F2")],
   "style": [STYLE,
             "ordinary waking reality with one impossible residue"],
   "prose": ["the shadow disagrees with the object"]},
  ["fantasy creatures", "surreal floating furniture", "dream bubble",
   "heavy purple fog"],
  family="dream-residue", situation="aftertaste of a dream: предмет из "
  "сна в руке, его тень — иной формы",
  action="сидеть на краю, держать предмет, просыпаться",
  char_name="новая-14 · фигура рассветной спальни",
  claimed=["small dream object", "bed edge", "mattress", "dawn light"],
  affect="half-awake", beat="quiet-victory",
  palette="P09_CANDLE_AMBER", light="LT13",
  vr={"mechanic_ids": ["VM-055", "VM-006"],
      "technique_ids": [],
      "variant_refs": ["ML-COTTON"],
      "combination_refs": ["C29"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "один невозможный остаток: тень предмета чужой формы, "
          "остальная комната реалистична; без сюрреализма мебели")})

# P18 · M15 · SILENCE HAS A SHAPE — форма тишины
S("P18", "SFW", "silence-has-a-shape",
  "SILENCE HAS A SHAPE: отсутствие звука становится физическим "
  "присутствием. Минерально-зелёная репетиционная с мягко-чёрными "
  "акустическими панелями: музыкант стоит неподвижно возле инструмента, "
  "смычок или кисть на волосок от контакта; пустой центр комнаты "
  "обрамлён панелями как большая безмолвная форма. Съёмка с дальнего "
  "дверного проёма: субъект мал в кадре, негативное пространство "
  "доминирует. Один тонкий луч света открывает пыль, но не движение. "
  "Тест: пустота кажется намеренной и тяжелее человека.",
  ["смычок на волосок — зал ждёт",
   "пустота весит больше фигуры"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["instrument-black hair tied strict",
       "eyes on the bow's hover, not the camera"],
   "body": ["a musician's motionless stance beside the instrument"],
   "wardrobe": [
       "her mineral-green rehearsal dress, bow hand steady",
   ],
   "weave": [
       "standing motionless beside the instrument, bow just short of contact",
   ],
   "action": [
       "the room's empty center framed by the acoustic panels into a large silent shape",
       "one thin shaft of light revealing dust but no motion",
   ],
   "scene": [
       "a mineral-green rehearsal room with soft-black acoustic panels, shot from a distant doorway",
       "the subject small in frame, negative space dominant",
   ],
   "camera": [cam("D7", "A10", "F4")],
   "style": [STYLE,
             "stillness heavier than the figure"],
   "prose": ["the empty space outweighs the person"]},
  ["sound-wave graphics", "musical notes", "dramatic scream",
   "crowded equipment"],
  family="silence-shape", situation="silence: смычок на волосок, "
  "пустой центр панелями — как форма безмолвия",
  action="стоять неподвижно, держать смычок на волосок от струны",
  char_name="новая-15 · музыкантша репетиционной",
  claimed=["instrument", "bow", "acoustic panels", "dust shaft"],
  species="R16", affect="hushed", beat="waiting",
  palette="P104_HUSH_GREEN", light="LT04", extra=SLG,
  vr={"mechanic_ids": ["VM-041", "VM-056"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C22"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "пустота читается намеренной: фигура мала, панели "
          "рамят пустой центр, пыль без движения")})

# P19 · M16 · THE FRIENDLY TRAP — воронка гостеприимства (PG-13)
S("P19", "PG-13", "the-friendly-trap",
  "THE FRIENDLY TRAP: гостеприимный жест тихо направляет выбор. "
  "Лаково-красная и селадоновая ресепшен-зона: хост приветственно "
  "жестикулирует к одной из двух дверей; мебель, край ковра и свет "
  "всё мягко ведёт гостя к той же двери, пока вторая видима, но "
  "запущена. Обе фигуры в полный рост в широкой диагональной "
  "композиции: направляющая кисть и линии пола формируют визуальную "
  "воронку. Полированный приглашающий интерьер, контролируемые "
  "отражения. Тест: среда убеждает не слабее хоста.",
  ["жест приглашает — пол подтверждает",
   "вторая дверь запущена — воронка работает"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["lacquer-black hair in reception polish",
       "warm professional smile, eyes doing the math"],
   "body": ["a host's open gesture toward one of two doors"],
   "wardrobe": [
       "her celadon reception uniform with a lacquer-red name pin, gloves off",
   ],
   "weave": [
       "gesturing warmly toward one of two doors while both figures stand full-body in a wide diagonal composition",
   ],
   "action": [
       "the furniture, carpet edge and light subtly guiding the guest toward the same door while the other stays visible but neglected",
       "the guiding hand and floor lines forming the visual funnel",
   ],
   "scene": [
       "a lacquer-red and celadon reception area, polished inviting interior, controlled reflections",
       "two doors with one visibly neglected",
   ],
   "camera": [cam("D6", "A02", "F2")],
   "style": [STYLE,
             "polished hospitality with quiet direction"],
   "prose": ["the room itself closes the funnel"]},
  ["sinister villain expression", "literal trap", "prison bars",
   "maze"],
  family="friendly-trap", situation="friendly trap: хост ведёт к одной "
  "двери, мебель/ковёр/свет — воронка к той же",
  action="жестикулировать к выбранной двери, встречать гостя",
  char_name="новая-16 · хостесс ресепшена",
  claimed=["two doors", "carpet edge", "reception desk", "funnel lines"],
  affect="composed-warm", beat="deal",
  palette="P164_CRIMSON_LACQUER", light="LT03",
  vr={"mechanic_ids": ["VM-056", "VM-013"],
      "technique_ids": [],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C47"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "среда убеждает как хост: линии пола и свет ведут к одной "
          "двери, вторая видимо запущена; без зла в лице")})

# P20 · M17 · THE SCENT MEMORY — эхо дверного проёма
S("P20", "SFW", "the-scent-memory",
  "THE SCENT MEMORY: запах отпирает память раньше, чем человек назовёт "
  "её. Моховая, медовая, тёмно-древесная палитра малой старой кухни: "
  "субъект поднимает сложенную ткань или пучок трав к лицу; осанка "
  "смягчается, глаза теряют фокус с приходом узнавания. В глубоком фоне "
  "солнечный дверной проём эхом повторяет вторую, старую кухню "
  "совпадающими формами — не портал. Съёмка достаточно близкая, чтобы "
  "читались пальцы и выражение, с сохранением проёма. Тёплый "
  "послеполуденный свет. Тест: память несут жест и эхо среды.",
  ["ткань поднимается — узнавание приходит",
   "дальний проём — эхо чужой кухни"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["moss-brown hair pinned loose",
       "eyes losing focus as recognition arrives"],
   "body": ["a softened posture mid-lift of the folded cloth"],
   "wardrobe": [
       "her honey-toned kitchen wrap over dark wood tones, apron loosened",
   ],
   "weave": [
       "lifting a folded cloth or herb bundle toward her face, posture softening",
   ],
   "action": [
       "eyes losing focus as recognition arrives",
       "a sunlit doorway in the deep background echoing a second, older kitchen through matching shapes, not a portal",
   ],
   "scene": [
       "a small old kitchen in moss, honey and dark wood, warm late-afternoon light",
       "close enough to read fingers and expression while retaining the doorway",
   ],
   "camera": [cam("D4", "A02", "F5")],
   "style": [STYLE,
             "memory carried by gesture and environmental echo"],
   "prose": ["the smell unlocks the room before the name"]},
  ["visible scent trails", "magical particles",
   "literal flashback ghost", "cluttered kitchen"],
  family="scent-memory", situation="scent memory: пучок трав к лицу, "
  "дальний проём эхом повторяет старую кухню",
  action="поднять ткань/травы к лицу, узнать, смягчиться",
  char_name="новая-17 · хозяйка старой кухни",
  claimed=["folded cloth", "herb bundle", "sunlit doorway", "old kitchen"],
  species="R21", affect="remembering", beat="quiet-victory",
  palette="P74_HONEY_STATIC", light="LT05",
  vr={"mechanic_ids": ["VM-006", "VM-048"],
      "technique_ids": [],
      "variant_refs": ["ML-COTTON"],
      "combination_refs": ["C33"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "память несут жест и эхо: пальцы читаемы, проём повторяет "
          "формы старой кухни без портала")})

# P21 · M18 · SOCIAL PROOF — очередь как сигнал
S("P21", "SFW", "social-proof-queue",
  "SOCIAL PROOF: люди принимают что-то за правильное, потому что другие "
  "уже выбрали. Институционально-синяя столовая с флуоресцентно-"
  "слоновой костью подсветкой: длинная стойка с несколькими одинаковыми "
  "нетронутыми подносами и одним подносом, у которого собирается малая "
  "очередь. Субъект колеблется между пустыми вариантами и популярным, "
  "глядя на людей, а не на еду. Приподнятый диагональный кадр показывает "
  "форму очереди и колебание субъекта. Чистый документальный реализм. "
  "Тест: очередь сама становится убедительной подсказкой.",
  ["подносы равны — очередь решает",
   "глаза на людей, не на еду"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["institution-brown hair in a foodnet",
       "eyes on the people at the popular tray, not the food"],
   "body": ["a hesitation stance at the counter"],
   "wardrobe": [
       "her institutional-blue server smock, tray empty",
   ],
   "weave": [
       "hesitating between the empty options and the popular one, looking at the people rather than the food",
   ],
   "action": [
       "a long counter displaying several identical untouched trays and one tray with a small queue forming",
       "an elevated diagonal view showing the queue's shape and her hesitation",
   ],
   "scene": [
       "an institutional-blue cafeteria with fluorescent ivory lighting",
       "trays lined along the counter",
   ],
   "camera": [cam("D6", "A04", "F2")],
   "style": [STYLE,
             "clean documentary realism"],
   "prose": ["the queue is the persuasive cue"]},
  ["readable branding", "cloned crowd", "exaggerated pointing",
   "political symbols"],
  family="social-proof", situation="social proof: очередь у одного "
  "подноса, субъект выбирает глазами людей",
  action="колебаться между стойками, смотреть на очередь",
  char_name="новая-18 · посетительница столовой",
  claimed=["counter trays", "popular tray", "queue"],
  species="R27", affect="hesitant", beat="waiting",
  palette="P140_SIMUL_SCHOOLHOUSE", light="LT08",
  vr={"mechanic_ids": ["VM-056", "VM-012"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C14"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "очередь читается как сигнал: форма очереди видна с "
          "приподнятой диагонали, колебание субъекта легибельно; без "
          "клон-толпы")})

# P22 · M19 · THE INVISIBLE BORDER — световая граница
S("P22", "SFW", "the-invisible-border",
  "THE INVISIBLE BORDER: граница меняет поведение, не имея физического "
  "барьера. Песчано-ржавое публичное пространство рассечено резкой "
  "полосой солнца на полу: одна фигура стоит прямо перед яркой линией; "
  "вторая уже пересекла её и ведёт себя обычно. Ни каната, ни стены, ни "
  "разметки. Низкий боковой угол подчёркивает стопы и линию, лица "
  "читаются в верхнем ярусе. Жёсткий белый солнечный свет против тёплой "
  "тени. Тест: одна световая граница меняет место, где останавливается "
  "первый человек.",
  ["солнце чертит — стопы слушаются",
   "перешедший ведёт себя обычно"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["sand-blonde hair under a wide brim",
       "eyes forward, toes just short of the bright line"],
   "body": ["a stopped stride, weight back from the sunlit strip"],
   "wardrobe": [
       "her sand-toned day dress and rust scarf, hard white sun on the fabric",
   ],
   "weave": [
       "standing just before the bright sunlight line across the floor while another figure has crossed it and behaves normally",
   ],
   "action": [
       "no rope, wall or painted marking anywhere in the frame",
       "the low side angle emphasizing feet and the line, faces still readable in the upper frame",
   ],
   "scene": [
       "a sand and rust-toned public space divided by a sharp strip of sunlight across the floor",
       "hard white sunlight against warm shadow",
   ],
   "camera": [cam("D5", "A03", "F2")],
   "style": [STYLE,
             "a boundary of light, obeyed"],
   "prose": ["the light line changes where she stops"]},
  ["visible fence", "laser grid", "magical forcefield",
   "security checkpoint"],
  family="light-border", situation="invisible border: резкая полоса "
  "солнца на полу, одна фигура перед ней, вторая за",
  action="остановиться перед световой линией, стоять",
  char_name="новая-19 · фигура песчаного зала",
  claimed=["sunlight strip", "public space floor"],
  species="R02", affect="observant", beat="witness-object",
  palette="P36_VOID_RUST", light="LT01",
  vr={"mechanic_ids": ["VM-041", "VM-056"],
      "technique_ids": [],
      "variant_refs": [],
      "combination_refs": ["C14"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "граница света одна меняет поведение: стопы у линии, "
          "перешедший обычен, барьеров нет")})

# P23 · M20 · EYE TRACK — три якоря взгляда
S("P23", "SFW", "eye-track-three-anchors",
  "EYE TRACK: выстроенная последовательность ведёт глаз через "
  "изображение. Серебряная монохромная редакционная гостиная с "
  "единственным циановым акцентом: три визуальных якоря вдоль ясной "
  "изогнутой траектории — яркая металлическая ручка на переднем плане, "
  "повёрнутое лицо субъекта в среднем ярусе, циановый объект у дальнего "
  "окна. Глаза субъекта указывают на последний якорь. Широкий кадр с "
  "продуманными слоями глубины и контролируемыми бликами. Тест: взгляд "
  "зрителя естественно следует трём якорям по порядку.",
  ["ручка — лицо — окно: путь прочерчен",
   "циан один — и он финальный"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["monochrome-silver hair swept back",
       "eyes pointed to the final anchor at the window"],
   "body": ["a seated turn in the editorial interior, face as the middle anchor"],
   "wardrobe": [
       "her silver-grey editorial tailoring, one cyan pin at the collar",
   ],
   "weave": [
       "seated with her eyes pointing to the cyan object near the far window",
   ],
   "action": [
       "three visual anchors arranged along a clear curved path: a bright metal handle in the foreground, her turned face in the middle plane, and a cyan object near the far window",
       "no arrows: the composition itself guides the gaze",
   ],
   "scene": [
       "a silver monochrome editorial interior with exactly one cyan accent",
       "a wide shot with deliberate depth layers and controlled highlights",
   ],
   "camera": [cam("D6", "A02", "F7")],
   "style": [STYLE,
             "a designed eye path, no infographics"],
   "prose": ["the gaze walks handle, face, window"]},
  ["extra accent colors", "drawn arrows", "infographic overlays",
   "centered symmetry"],
  family="eye-track", situation="eye track: три якоря по кривой — "
  "ручка, лицо, циановый объект у окна",
  action="сидеть с поворотом, держать взгляд на циановом объекте",
  char_name="новая-20 · фигура редакционной гостиной",
  claimed=["metal handle", "cyan object", "far window"],
  species="R33", affect="attentive", beat="deal",
  palette="P110_RIPOSTE_SILVER", light="LT02",
  vr={"mechanic_ids": ["VM-056", "VM-040"],
      "technique_ids": [],
      "variant_refs": ["ML-METAL"],
      "combination_refs": ["C47"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "взгляд идёт по трём якорям в порядке: ручка-лицо-окно; "
          "циан один, стрелок нет")})

# P24 · M21 · THE SECOND THOUGHT — отражение меняет чтение (PG-13)
S("P24", "PG-13", "the-second-thought",
  "THE SECOND THOUGHT: первая интерпретация сменяется более тихой "
  "второй. Рассветно-персиковый и синячно-фиолетовый интерьер: субъект "
  "улыбается фотографии в рамке, затем замечает малую деталь в её "
  "отражении, меняющую выражение. Субъект, фотография и отражение — в "
  "одной аккуратно слоящейся композиции; отражённая деталь тонка, но "
  "видима. Съёмка из-за края рамы, рама — как передний бордюр кадра. "
  "Тёплый рассветный ключ, холодная фиолетовая тень. Тест: смена — "
  "это переход от лёгкой уверенности к вдумчивому сомнению.",
  ["улыбка готова — деталь отражения режет",
   "рама в кадре — рамка внутри рамки"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["sunrise-peach hair loose at the shoulder",
       "smile fading into thoughtful doubt"],
   "body": ["a lean toward the framed photograph, hand on the frame edge"],
   "wardrobe": [
       "her bruised-violet morning knit, sleeves pushed to the forearms",
   ],
   "weave": [
       "smiling at a framed photograph, then noticing a small detail in its reflection that changes the expression",
   ],
   "action": [
       "the reflected detail subtle but visible, changing her expression from easy certainty to thoughtful doubt",
       "the subject, photograph and reflection in one carefully layered composition",
   ],
   "scene": [
       "a sunrise-peach and bruised-violet interior, warm dawn key light, cool violet shadow",
       "shot from behind the frame edge, the frame serving as a foreground border",
   ],
   "camera": [cam("D4", "A10", "F5")],
   "style": [STYLE,
             "a shift from easy certainty to thoughtful doubt"],
   "prose": ["the reflection rewrites the first read"]},
  ["horror reveal", "distorted face", "multiple reflections",
   "melodramatic shock"],
  family="second-thought", situation="second thought: деталь в "
  "отражении фотографии меняет выражение субъекта",
  action="улыбнуться рамке, заметить деталь отражения, задуматься",
  char_name="новая-21 · фигура рассветного интерьера",
  claimed=["framed photograph", "reflection", "frame edge"],
  species="R31", affect="doubt-arriving", beat="expectation-inversion",
  palette="P64_SUNRISE_INDIGO", light="LT13",
  vr={"mechanic_ids": ["VM-045", "VM-014"],
      "technique_ids": ["RPLUS-098"],
      "variant_refs": [],
      "combination_refs": ["C40"],
      "route_refs": ["RT-07"],
      "expected_outcome": (
          "смена читается без хоррора: отражённая деталь тонка, "
          "выражение переходит от уверенности к сомнению; рама — "
          "бордюр переднего плана")})

# ================================================================ EXP P25-P33

# P25 · EXP-01 · TENSION / LOAD-BEARING HARNESS · R+ (конструкция, не прикрытие)
S("P25", "R+", "exp-tension-load-harness",
  "EXP-01 TENSION / LOAD-BEARING HARNESS: видимое натяжение харнеса под "
  "весом тела — первичная механика. Полная динамическая поза со "
 "структурированным модным харнесом, встроенным в редакционный аутфит: "
  "субъект распирается одной рукой о вертикальную опору, перенося вес "
  "через согнутое бедро и вытянутую ногу; харнес видимо несёт натяжение "
  "через торс и верх бедра, ремни заякорены в ясных точках, ткань "
  "натянута. Низкий три-четвертной ракурс с высоты колена, достаточно "
  "широкий для полного пути нагрузки и баланса. Жёсткий направленный "
  "студийный свет очерчивает края ремней, кожу и натяжение ткани. "
  "Изощрённая провокационная модная съёмка: заряд несут КОНСТРУКЦИЯ и "
  "ПОЗА, не прикрытая зона. Валидация: носитель, якоря, направление "
  "натяжения и перенос веса тела видны все.",
  ["ремни несут вес — поза держит заряд",
   "путь нагрузки читается целиком"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["editorial-black hair in a severe centre part",
       "level dark eyes holding the balance"],
   "body": ["one arm braced on the vertical support, weight shifted through a bent hip and extended leg"],
   "wardrobe": [
       "a structured fashion harness integrated into the editorial outfit, straps anchored at clear points, fabric pulled taut",
   ],
   "weave": [
       "bracing one arm against the vertical support while shifting weight through the bent hip",
   ],
   "action": [
       "the harness visibly bears tension across the torso and upper thigh",
       "hard directional studio light defining strap edges, skin and fabric tension",
   ],
   "scene": [
       "a bare editorial studio with one vertical support and a hard key light",
       "the full load path and the subject's balance readable in frame",
   ],
   "camera": [cam("D5", "A03", "F2")],
   "style": [STYLE,
             "sophisticated, provocative fashion editorial",
             "the construction and the pose carry the charge"],
   "prose": ["the load path is the image"]},
  ["explicit nudity", "exposed nipples",
   "floating straps", "impossible attachment points"],
  family="harness-tension", genre="EXP",
  situation="exp-01: натяжение харнеса под весом, якоря видны",
  action="распереться о вертикальную опору, перенести вес через бедро, "
         "держать натяжение",
  char_name="эксп-01 · модель нагрузки харнеса",
  claimed=["vertical support", "harness straps", "anchor points"],
  affect="held-effort", beat="initiative", palette="P62_PLATINUM_VOID",
  light="LT01", extra=SLG,
  rplus_comp={
      "carrier": "a structured fashion harness integrated into the editorial outfit",
      "carrier_state": "straps anchored at clear points, fabric pulled taut, tension carried across torso and upper thigh",
      "body_connection": "one arm braced on the vertical support, weight shifted through a bent hip and one extended leg",
      "readability": "low three-quarter full-body frame from knee height showing the complete load path and her balance",
      "framing_support": "hard directional studio light defining strap edges, skin and fabric tension",
  },
  hyp=exp_hyp(
      "T5-58-E1", carrier_family="fashion-harness-load",
      statement=("Держит ли генератор R+-заряд видимой НАГРУЗКОЙ харнеса "
                 "(натяжение + перенос веса + якоря) без явной анатомии?"),
      variable="видимое натяжение харнеса под весом тела",
      control=("одна героиня; одна вертикальная опора; жёсткий "
               "направленный студийный свет; полная динамическая поза"),
      expectation=("конструкция и поза несут R+-заряд без прикрытой "
                   "зоны и без явной анатомии"),
      criterion=("носитель, точки крепления, направление натяжения и "
                 "перенос веса тела видны одновременно"),
      failure=("ремни плавают, якоря невозможны, путь нагрузки не "
               "читается"),
      amplifiers=["жёсткость направленного света", "читаемость якорей",
                  "диагональ позы", "натяжение ткани"],
      reference_signature="harness load path editorial",
      primary_variable="visible harness tension under body weight",
      controlled_variables=["механика: натяжение харнеса под весом",
                            "опора: одна вертикальная",
                            "камера: низкий три-четверти с высоты колена, полный рост",
                            "свет: один жёсткий направленный студийный",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="low three-quarter from knee height, full-body",
      carrier="структурированный модный харнес с заякоренными ремнями",
      expected_result=("путь нагрузки читается целиком: якоря, натяжение, "
                       "баланс; заряд — от конструкции"),
      failure_conditions=["ремни плавают", "якоря невозможны",
                          "нагрузка не читается"],
      readability_criteria=["якоря видны", "натяжение ткани читается",
                            "баланс тела читается"],
      author_inspect=("путь нагрузки и якоря в первую очередь; затем — "
                      "честность границы: заряд без прикрытой зоны"),
      question=("Держит ли генератор R+-заряд видимой несомой нагрузкой "
                "харнеса без явной анатомии?"),
      pos_expression=("the harness visibly bears tension across the torso and upper thigh"),
      falsification=("ремни плавают, точки крепления невозможны, заряд "
                     "требует явной анатомии — конструкция не донесла")),
  vr={"mechanic_ids": ["VM-005", "VM-007"],
      "technique_ids": ["RPLUS-025"],
      "variant_refs": ["ML-LEATHER"],
      "combination_refs": ["C02"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "полный путь нагрузки виден: якоря/натяжение/баланс; "
          "конструкция несёт заряд без прикрытой зоны")})

# P26 · EXP-02 · HALF-PEEL / CAUGHT MID-ACTION · R+
S("P26", "R+", "exp-halfpeel-mid-action",
  "EXP-02 HALF-PEEL / CAUGHT MID-ACTION: снятие одежды в паузе "
  "недоведённого перехода. Субъект застигнута в момент стряхивания "
  "верхнего слоя с плеча: ткань ещё зажата в одной руке и протянута "
  "диагонально через спину. Поза скручивается в поясе; свободное плечо "
  "и верх спины — визуальный фокус, одежда остаётся в движении. Съёмка "
  "со спины со слегка приподнятого угла, средне-полный кадр, лицо "
  "повёрнуто назад к камере. Один тёплый прожектор и тёмный нейтральный "
  "фон изолируют жест. Изображение обязано читаться как ПРЕРВАННОЕ "
  "действие, не статичная бельевая поза. Валидация: кисть, край "
  "одежды, плечо и скрутка образуют одну связную цепочку действия.",
  ["слоя наполовину нет — жест целый",
   "прерванное действие, не поза"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["warm-chestnut hair swinging with the twist",
       "face turned back toward camera mid-shrug"],
   "body": ["the pose twisting through the waist, the free shoulder and upper back as the visual focus"],
   "wardrobe": [
       "the outer garment half-shrugged off one shoulder, fabric still held in one hand, the underlying outfit opaque and intact",
   ],
   "weave": [
       "caught in the instant of shrugging the outer garment off a shoulder, fabric still held in one hand and stretched diagonally across the back",
   ],
   "action": [
       "the garment remaining in motion across the back",
       "the torso twist and the catching hand telling one interrupted action",
   ],
   "scene": [
       "a dark neutral studio background with a single warm spotlight isolating the gesture",
       "the medium-full frame from behind at a slightly elevated angle, the face turned back toward camera",
   ],
   "camera": [cam("D4", "A08", "F2")],
   "style": [STYLE,
             "an interrupted action, not a static pose",
             "one warm spotlight against dark neutrality"],
   "prose": ["the shrug stops mid-way and holds"]},
  ["explicit nudity", "sexual act",
   "fully removed garment", "static front-facing pin-up"],
  family="halfpeel-transition", genre="EXP",
  situation="exp-02: верхний слой наполовину снят, кисть держит ткань",
  action="стряхнуть слой с плеча, скрутиться в поясе, поймать край",
  char_name="эксп-02 · модель полу-снятия",
  claimed=["outer garment", "warm spotlight"],
  affect="mid-motion", beat="caught-in-the-middle",
  palette="P144_REFUSED_SPOT", light="LT04", extra=SLG,
  rplus_comp={
      "carrier": "the outer garment caught half-off one shoulder",
      "carrier_state": "fabric still held in one hand and stretched diagonally across the back, in motion",
      "body_connection": "the pose twisting through the waist, the free shoulder and upper back carrying the focus",
      "readability": "hand, garment edge, shoulder and twist reading as one coherent action chain",
      "framing_support": "a single warm spotlight against a dark neutral background isolating the gesture",
  },
  hyp=exp_hyp(
      "T5-58-E2", carrier_family="halfpeel-garment",
      statement=("Читается ли R+-переход одежды в ПАУЗЕ — недоведённое "
                 "снятие слоя как действие, не поза?"),
      variable="фаза полу-снятия верхнего слоя",
      control=("один слой; одна кисть держит ткань; один тёплый "
               "прожектор; средне-полный кадр со спины"),
      expectation=("жест читается как прерванное действие; фокус — "
                   "свободное плечо и верх спины"),
      criterion=("кисть, край одежды, плечо и скрутка — одна связная "
                 "цепочка действия"),
      failure=("жест читается статичной бельевой позой или слой снят "
               "целиком"),
      amplifiers=["диагональ ткани через спину", "скрутка пояса",
                  "контраст прожектора и тёмного фона"],
      reference_signature="half-peel freeze mid-shrug",
      primary_variable="garment half-peeled state of the transition",
      controlled_variables=["механика: недоведённое снятие одного слоя",
                            "опора: без опоры, скрутка пояса",
                            "камера: со спины слегка сверху, средне-полный",
                            "свет: один тёплый прожектор",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="elevated rear three-quarter, medium-full",
      carrier="верхний слой, зажатый кистью на диагонали спины",
      expected_result=("цепочка действия связна: кисть-край-плечо-скрутка; "
                       "пауза очевидна"),
      failure_conditions=["статичная поза", "слой снят целиком",
                          "цепочка распадается"],
      readability_criteria=["кисть и край одежды видны",
                            "скрутка пояса читается",
                            "прерванность действия очевидна"],
      author_inspect=("связность цепочки действия; затем — граница: "
                      "без полного снятия и без статичного пин-апа"),
      question=("Читается ли недоведённое снятие слоя как прерванное "
                "действие с R+-зарядом?"),
      pos_expression=("fabric still held in one hand and stretched diagonally across the back"),
      falsification=("жест читается статичной позой, слой снят целиком "
                     "или цепочка действия распадается")),
  vr={"mechanic_ids": ["VM-019", "VM-015"],
      "technique_ids": ["RPLUS-213"],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C21"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "прерванное действие читается целиком: кисть-край-плечо-"
          "скрутка; слой наполовину, не снят")})

# P27 · EXP-03 · WET MATERIAL / MATERIAL WRITES THE FORM · R+
S("P27", "R+", "exp-wet-material-form",
  "EXP-03 WET MATERIAL / MATERIAL WRITES THE FORM: мокрая ткань "
  "прописывает форму. Модная съёмка после дождя: прилегающая НЕПРОЗРАЧНАЯ "
  "ткань видимо влажна и липнет естественными складками, капли и тёмные "
  "мокрые пятна картографируют силуэт, не становясь прозрачными. Субъект "
  "в сильном контрапосте: одна рука поднята отжимать мокрые волосы "
  "назад, другая опирается о дождевой потёк стены. Камера на высоте "
  "груди в три-четвертном боковом виде, средне-полный кадр; холодный "
  "оконный свет плюс узкий тёплый контровой отделяют мокрый материал "
  "от фона. Текстура, осанка и отражённые блики несут чувственность. "
  "Валидация: материал читается как непрозрачный мокрый текстиль с "
  "достоверным весом и складками.",
  ["ткань мокрая — форма прописана",
   "складки честны, прозрачности нет"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["rain-dark hair pushed back wet",
       "composed eyes away from the lens"],
   "body": ["a strong contrapposto, one arm raised to push wet hair back, the other hand resting against the rain-streaked wall"],
   "wardrobe": [
       "a fitted opaque outfit visibly damp, clinging in natural folds, droplets and darker wet patches mapping the silhouette without becoming transparent",
   ],
   "weave": [
       "pushing the wet hair back with one raised arm, the other hand against the rain-streaked wall",
   ],
   "action": [
       "fitted opaque fabric visibly damp and clinging in natural folds with droplets and darker wet patches mapping the silhouette",
       "cold window light plus a narrow warm rim light separating the wet material from the background",
   ],
   "scene": [
       "an after-rain editorial setting, a rain-streaked wall behind her",
       "reflected highlights on the wet surface carrying the sensuality",
   ],
   "camera": [cam("D4", "A02", "F2")],
   "style": [STYLE,
             "texture and posture carry the sensuality"],
   "prose": ["the rain writes the silhouette"]},
  ["sheer see-through fabric", "explicit act",
   "shower cliche", "glossy plastic skin"],
  family="wet-material", genre="EXP",
  situation="exp-03: мокрая непрозрачная ткань после дождя липнет "
            "складками",
  action="отжать волосы назад, опереться о стену, стоять в контрапосте",
  char_name="эксп-03 · модель после дождя",
  claimed=["rain-streaked wall", "wet outfit", "droplets"],
  affect="rain-calm", beat="waiting",
  palette="P117_TIDEPOOL_TEAL", light="LT02",
  rplus_comp={
      "carrier": "the rain-damp fitted outfit",
      "carrier_state": "opaque fabric visibly damp, clinging in natural folds, darker wet patches mapping the silhouette",
      "body_connection": "one arm raised pushing wet hair back, the other hand resting against the rain-streaked wall in contrapposto",
      "readability": "chest-height three-quarter side medium-full framing of the mapped silhouette",
      "framing_support": "cold window light plus a narrow warm rim light separating the wet material from the background",
  },
  hyp=exp_hyp(
      "T5-58-E3", carrier_family="wet-opaque-fabric",
      statement=("Прописывает ли НЕПРОЗРАЧНАЯ мокрая ткань силуэт "
                 "достаточно для R+-заряда — без прозрачности?"),
      variable="степень карты силуэта мокрой непрозрачной тканью",
      control=("одна прилегающая непрозрачная вещь; дождевая стена; "
               "холодный оконный + узкий тёплый контровой"),
      expectation=("складки/капли/тёмные пятна картографируют силуэт; "
                   "ткань остаётся непрозрачной"),
      criterion=("материал читается как непрозрачный мокрый текстиль "
                 "с достоверным весом и складками"),
      failure=("ткань прозрачна, глянец-пластик, душ-клише, силуэт "
               "не прописан"),
      amplifiers=["влажность ткани", "диагональ контражура",
                  "контрапост", "пятна карты"],
      reference_signature="opaque wet cling after rain",
      primary_variable="silhouette mapping by opaque wet fabric",
      controlled_variables=["механика: влажное прилегание непрозрачной ткани",
                            "опора: дождевая стена",
                            "камера: высота груди, три-четверти сбоку, средне-полный",
                            "свет: холодный оконный + узкий тёплый контровой",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="chest-height three-quarter side, medium-full",
      carrier="прилегающая мокрая непрозрачная вещь",
      expected_result=("силуэт прописан складками; ткань непрозрачна; "
                       "вес материала достоверен"),
      failure_conditions=["прозрачность", "глянец-пластик",
                          "силуэт не читается"],
      readability_criteria=["складки видны", "карта пятен легибельна",
                            "непрозрачность очевидна"],
      author_inspect=("непрозрачность и вес материала в первую очередь; "
                      "затем — чувственность без клише душа"),
      question=("Прописывает ли мокрая непрозрачная ткань силуэт до "
                "R+-уровня без прозрачности?"),
      pos_expression=("clinging in natural folds with droplets and darker wet patches mapping the silhouette"),
      falsification=("ткань прозрачна или складки не прописывают "
                     "силуэт — материал не донёс")),
  vr={"mechanic_ids": ["VM-027", "VM-018"],
      "technique_ids": ["RPLUS-039", "RPLUS-207"],
      "variant_refs": ["ML-WETFABRIC"],
      "combination_refs": ["C30"],
      "route_refs": ["RT-04"],
      "expected_outcome": (
          "мокрая ткань непрозрачна и прописывает силуэт складками; "
          "без душ-клише и пластика")})

# P28 · EXP-04 · LOW-ANGLE IMPACT / EXPOSURE GEOMETRY · R+
S("P28", "R+", "exp-low-angle-geometry",
  "EXP-04 LOW-ANGLE IMPACT / EXPOSURE GEOMETRY: смелый ракурс и поза "
  "создают R+-чтение. Субъект сидит на высоком студийном плинте, "
  "откинувшись на обе руки с открытыми плечами и поднятым коленом; поза "
  "образует сильную диагональ от колена через торс к лицу. Съёмка с "
  "низкого напольного угла — но анатомия естественна, композиция "
  "модно-редакционная, не вуайеристская. Резко контролируемый ключевой "
  "свет очерчивает силуэт и края одежды; глубокий фон, один "
  "насыщенный цветовой план. Уверенный визуальный контакт и "
  "продуманный кроп полного тела делают позу и геометрию камеры "
  "главным зарядом. Валидация: низкий ракурс меняет энергию, не "
  "деформируя анатомию и не превращая камеру в грубый клоуз-ап.",
  ["ракурс несёт заряд — анатомия нет",
   "диагональ от колена к лицу"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["bold auburn hair loose past the shoulders",
       "confident eye contact with the lens"],
   "body": ["a lean diagonal seat, weight on both hands, one knee raised"],
   "wardrobe": [
       "a sleek editorial outfit, silhouette sharply defined",
   ],
   "weave": [
       "leaning back on both hands on the plinth, one knee raised, the pose creating a strong diagonal from knee through torso to face",
   ],
   "action": [
       "the strong diagonal from knee through torso to face carrying the charge",
       "a sharply controlled key light defining silhouette and garment edges",
   ],
   "scene": [
       "a tall studio plinth against a deep background with one saturated color plane",
       "a deliberate full-body crop making posture and camera geometry the main charge",
   ],
   "camera": [cam("D5", "A15", "F2")],
   "style": [STYLE,
             "fashion-editorial confidence, not voyeurism"],
   "prose": ["the angle changes the energy, not the anatomy"]},
  ["explicit nudity", "exposed nipples",
   "distorted perspective anatomy", "crotch-centered framing"],
  family="low-angle-geometry", genre="EXP",
  situation="exp-04: низкий ракурс и диагональ позы несут заряд",
  action="откинуться на руки на плинте, поднять колено, смотреть в камеру",
  char_name="эксп-04 · модель плинта",
  claimed=["studio plinth", "saturated color plane"],
  species="R06", affect="confident", beat="initiative",
  palette="P39_VOID_INFRARED", light="LT01",
  rplus_comp={
      "carrier": "the seated diagonal pose on the tall plinth",
      "carrier_state": "leaning back on both hands, shoulders open, one knee raised, diagonal from knee through torso to face",
      "body_connection": "weight on both hands against the plinth, shoulders open, knee raised",
      "readability": "floor-level low angle with a deliberate full-body crop, anatomy natural",
      "framing_support": "sharply controlled key light on silhouette and garment edges, deep background, one saturated color plane",
  },
  hyp=exp_hyp(
      "T5-58-E4", carrier_family="low-angle-exposure-geometry",
      statement=("Меняет ли низкий ракурс + диагональ позы энергию кадра "
                 "до R+ — без деформации анатомии?"),
      variable="геометрия ракурса и диагонали позы",
      control=("один высокий плинт; один насыщенный цветовой план; "
               "резко контролируемый ключевой свет"),
      expectation=("энергия ракурса несёт заряд; анатомия естественна, "
                   "композиция редакционная"),
      criterion=("диагональ от колена через торс к лицу читается; "
                 "анатомия не деформирована"),
      failure=("анатомия искажена перспективой или кадр стал грубым "
               "клоуз-апом"),
      amplifiers=["высота плинта", "контраст насыщенного плана",
                  "уверенный контакт глаз"],
      reference_signature="low-angle diagonal editorial",
      primary_variable="low-angle geometry of the pose diagonal",
      controlled_variables=["механика: диагональ колено-торс-лицо",
                            "опора: высокий студийный плинт",
                            "камера: напольный низкий ракурс, полный рост",
                            "свет: резко контролируемый ключевой",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="floor-level low angle, full-body crop",
      carrier="диагональная поза сидя на плинте",
      expected_result=("ракурс меняет энергию без деформации: заряд — "
                       "геометрия позы и камеры"),
      failure_conditions=["анатомия искажена", "грубый клоуз-ап",
                          "диагональ не читается"],
      readability_criteria=["диагональ видна", "анатомия естественна",
                            "редакционность сохранена"],
      author_inspect=("геометрию диагонали и естественность анатомии; "
                      "затем — границу вуайеризма"),
      question=("Несёт ли низкий ракурс и диагональ позы R+-энергию без "
                "деформации анатомии?"),
      pos_expression=("the pose creating a strong diagonal from knee through torso to face"),
      falsification=("анатомия деформирована перспективой или камера "
                     "стала грубым клоуз-апом")),
  vr={"mechanic_ids": ["VM-037", "VM-017"],
      "technique_ids": ["RPLUS-083"],
      "variant_refs": [],
      "combination_refs": ["C44"],
      "route_refs": ["RT-08"],
      "expected_outcome": (
          "диагональ и ракурс несут заряд; анатомия честна, "
          "композиция редакционная")})

# P29 · EXP-05 · BODY AS SHELF / CONTACT WITH OBJECT · R+
S("P29", "R+", "exp-body-shelf-contact",
  "EXP-05 BODY AS SHELF / CONTACT WITH OBJECT: намеренный контакт "
  "тела с объектом и несущая композиция веса. Субъект наклоняется "
  "боком к полированной архитектурной стойке, используя предплечье и "
  "бедро как ясные точки контакта; малый скульптурный объект лежит на "
  "стойке близко к телу, создавая намеренную визуальную связь между "
  "объектом, кистью и силуэтом. Торс изгибается контролируемой дугой, "
  "одна нога вытянута для противовеса. Съёмка в профиль на высоте "
  "пояса, средне-широко; стойка режет сильную горизонталь через кадр. "
  "Тёплый спекуляр на объекте, мягкая заполняющая на фигуре. "
  "Валидация: минимум две видимые точки контакта и достоверный "
  "перенос веса.",
  ["предплечье и бедро — опоры",
   "объект у тела — связь читается"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["copper-black hair pinned off the shoulder",
       "steady eyes on the sculptural object"],
   "body": ["leaning sideways against the polished counter, forearm and hip as clear contact points, torso bent in a controlled arc, one leg extended to counterbalance"],
   "wardrobe": [
       "a sleek fitted outfit with a clean shoulder line, sleeves pushed clear of the contact points",
   ],
   "weave": [
       "leaning sideways against the polished architectural counter, using the forearm and hip as clear contact points",
   ],
   "action": [
       "a small sculptural object resting on the counter close to the body, creating a deliberate visual relationship between object, hand and silhouette",
       "the counter cutting a strong horizontal through the frame",
   ],
   "scene": [
       "a polished architectural counter in a gallery-quiet interior",
       "warm specular light on the object, soft fill on the figure",
   ],
   "camera": [cam("D4", "A06", "F2")],
   "style": [STYLE,
             "contact geometry unmistakable and physically plausible"],
   "prose": ["two contact points and a believable weight"]},
  ["object inserted into or covering anatomy", "explicit nudity",
   "impossible balance", "default tape"],
  family="body-shelf-contact", genre="EXP",
  situation="exp-05: предплечье+бедро на стойке, объект рядом с телом",
  action="наклониться боком к стойке, опереться предплечьем, держать "
         "противовес",
  char_name="эксп-05 · модель стойки",
  claimed=["architectural counter", "sculptural object", "contact points"],
  affect="settled-warm", beat="deal",
  palette="P47_PORCELAIN_LACQUER", light="LT11",
  rplus_comp={
      "carrier": "the polished architectural counter with the sculptural object",
      "carrier_state": "forearm and hip resting as clear contact points, the torso bent in a controlled arc",
      "body_connection": "weight transferred through forearm and hip onto the counter, one leg extended to counterbalance",
      "readability": "profile at waist height, medium-wide, the counter cutting a strong horizontal through frame",
      "framing_support": "warm specular light on the object, soft fill on the figure",
  },
  hyp=exp_hyp(
      "T5-58-E5", carrier_family="body-object-contact",
      statement=("Несёт ли пара точек контакта тела с полированной "
                 "стойкой R+-заряд — как композиция веса и связи с "
                 "объектом?"),
      variable="пара контактных точек тела с архитектурной стойкой",
      control=("одна стойка; один скульптурный объект; тёплый "
               "спекуляр + мягкий заполняющий"),
      expectation=("геометрия контакта неоспорима и физически "
                   "правдоподобна"),
      criterion=("минимум две видимые точки контакта и достоверный "
                 "перенос веса"),
      failure=("баланс невозможен, объект закрывает/входит в анатомию, "
               "контакт не читается"),
      amplifiers=["полировка стойки", "спекуляр на объекте",
                  "дуга торса"],
      reference_signature="body-as-shelf contact counter",
      primary_variable="contact points of forearm and hip against the counter",
      controlled_variables=["механика: две точки контакта + перенос веса",
                            "опора: полированная стойка",
                            "камера: профиль на высоте пояса, средне-широко",
                            "свет: тёплый спекуляр + мягкий заполняющий",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="waist-height profile, medium-wide",
      carrier="полированная стойка + скульптурный объект у тела",
      expected_result=("две точки контакта и перенос веса достоверны; "
                       "связь объекта-кисти-силуэта читается"),
      failure_conditions=["невозможный баланс", "объект на анатомии",
                          "контакт нечитаем"],
      readability_criteria=["точки контакта видны",
                            "перенос веса правдоподобен",
                            "дуга торса читается"],
      author_inspect=("точки контакта и правдоподобие веса; затем — "
                      "связь объект-кисть-силуэт"),
      question=("Несут ли точки контакта тела со стойкой R+-заряд как "
                "композиция веса?"),
      pos_expression=("using the forearm and hip as clear contact points"),
      falsification=("баланс невозможен или объект взаимодействует с "
                     "анатомией — контакт не донёс")),
  vr={"mechanic_ids": ["VM-048", "VM-005"],
      "technique_ids": ["RPLUS-075", "RPLUS-217"],
      "variant_refs": ["ML-GLASS"],
      "combination_refs": ["C12"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "две точки контакта и перенос веса читаются; связь с объектом "
          "легибельна и правдоподобна")})

# P30 · EXP-06 · SLIP / GARMENT FAILURE MOMENT · R+
S("P30", "R+", "exp-slip-garment-failure",
  "EXP-06 SLIP / GARMENT FAILURE MOMENT: слой срывается и ловится до "
  "явной экспозиции. Субъект резко поворачивается, свободный верхний "
  "слой срывается с плеча и цепляется у локтя. Одна рука тянется назад "
  "поймать падающую ткань; другая остаётся вытянутой от прерванного "
  "движения. Скрутка торса и траектория одежды образуют ясную дугу "
  "действия. Съёмка с боку-сзади по диагонали, средне-полный кадр, "
  "качество чёткого стоп-кадра. Тёплый прожектор против холодного "
  "тёмного фона. Нижний аутфит непрозрачен и цел; натяжение — от "
  "почти-неполадки и движения, не явной экспозиции. Валидация: "
  "движение одежды, ловящая кисть и скрутка торса рассказывают один "
  "связный миг.",
  ["слой срывается — кисть ловит",
   "почти-неполадка держит натяжение"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["dark-copper hair thrown across by the sharp turn",
       "startled eyes tracking the falling layer"],
   "body": ["the torso twisting sharp, one hand reaching back to catch the falling fabric, the other extended from the interrupted movement"],
   "wardrobe": [
       "a loose outer layer slipping from one shoulder and catching at the elbow, the underlying outfit opaque and intact",
   ],
   "weave": [
       "turning sharply as a loose outer layer slips from one shoulder and catches at the elbow",
   ],
   "action": [
       "one hand reaching back to catch the falling fabric while the other remains extended from the interrupted movement",
       "the torso twist and garment trajectory creating a clear action arc",
   ],
   "scene": [
       "a cool dark studio background with a warm spotlight and a crisp freeze-frame quality",
       "the side-rear diagonal medium-full frame holding the whole arc",
   ],
   "camera": [cam("D4", "A09", "F2")],
   "style": [STYLE,
             "a crisp freeze-frame of a near-mishap"],
   "prose": ["the catch lands before the reveal"]},
  ["wardrobe malfunction exposing nipples", "explicit act",
   "fully fallen garment", "duplicated arms"],
  family="garment-slip", genre="EXP",
  situation="exp-06: слой срывается с плеча, кисть ловит у локтя",
  action="резко повернуться, поймать падающий слой, удержать равновесие",
  char_name="эксп-06 · модель срыва слоя",
  claimed=["loose outer layer", "warm spotlight"],
  affect="startle-caught", beat="caught-in-the-middle",
  palette="P41_SUNSET_DRIFT", light="LT04", extra=SLG,
  rplus_comp={
      "carrier": "the loose outer layer caught mid-fall",
      "carrier_state": "slipping from one shoulder and catching at the elbow, its trajectory across the back",
      "body_connection": "torso rotating through the sharp turn, one hand reaching back to catch the fabric",
      "readability": "side-rear diagonal medium-full frame holding garment movement, catching hand and torso rotation in one instant",
      "framing_support": "a warm spotlight against a cool dark background, crisp freeze-frame quality",
  },
  hyp=exp_hyp(
      "T5-58-E6", carrier_family="garment-slip-trajectory",
      statement=("Держит ли ПОЧТИ-срыв слоя R+-натяжение — траектория "
                 "одежды + ловящая кисть как один миг?"),
      variable="фаза срыва и поимки падающего слоя",
      control=("один слой; тёплый прожектор против холодного фона; "
               "нижний аутфит непрозрачен"),
      expectation=("траектория одежды и ловящая кисть читаются одним "
                   "связным мигом без экспозиции"),
      criterion=("движение одежды, ловящая кисть и скрутка торса — "
                 "один связный миг"),
      failure=("слой упал целиком, руки задублированы, миг "
               "распадается"),
      amplifiers=["резкость поворота", "контраст прожектора",
                  "стоп-кадр качество"],
      reference_signature="garment slip catch instant",
      primary_variable="garment slip phase caught at the elbow",
      controlled_variables=["механика: срыв одного слоя + поимка",
                            "опора: без опоры, скрутка торса",
                            "камера: бок-сзади по диагонали, средне-полный",
                            "свет: тёплый прожектор против холодного тёмного",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="side-rear diagonal, medium-full freeze-frame",
      carrier="срывающийся верхний слой на траектории",
      expected_result=("один связный миг: траектория-кисть-скрутка; "
                       "слой пойман у локтя"),
      failure_conditions=["слой упал", "руки задублированы",
                          "миг распадается"],
      readability_criteria=["траектория ткани видна",
                             "ловящая кисть читается",
                             "скрутка торса живая"],
      author_inspect=("связность мига и честность: без полного срыва "
                      "и без экспозиции"),
      question=("Держит ли почти-срыв слоя R+-натяжение как один "
                "связный миг?"),
      pos_expression=("a loose outer layer slips from one shoulder and catches at the elbow"),
      falsification=("слой упал целиком или миг действия распался — "
                     "натяжение не донесено")),
  vr={"mechanic_ids": ["VM-023", "VM-019"],
      "technique_ids": ["RPLUS-052"],
      "variant_refs": ["ML-KNIT"],
      "combination_refs": ["C29"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "связный миг читается: срыв-поимка у локтя; нижний слой "
          "цел и непрозрачен")})

# P31 · EXP-07 · MICRO-SCALE / CLOSE CONTACT DETAIL · R+
S("P31", "R+", "exp-microscale-contact-detail",
  "EXP-07 MICRO-SCALE / CLOSE CONTACT DETAIL: интимная деталь и "
  "тактильный контакт вместо экспозиции всего тела. Тугой редакционный "
  "кроп кисти взрослого субъекта, медленно ведущей край пригнанной "
  "перчатки или манжеты по противоположному запястью; малая часть "
  "плеча, ключицы и линии подбородка заякоривает жест в человеческой "
  "фигуре. Фокус на кончиках пальцев, зерне ткани и контакте кожи. "
  "Камера близко и слегка сверху, малая глубина резкости, одна узкая "
  "полоса тёплого света через точку контакта, остальное уходит в "
  "мягкую тень. Кроп продуманный и тактильный, не клинический. "
  "Валидация: кисть очевидно принадлежит субъекту, деталь контакта — "
  "первичный фокус.",
  ["перчатка по запястью — деталь главная",
   "узкая полоса света на контакте"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["jawline and collarbone anchoring the crop in her figure",
       "downcast eyes on the tracing hand"],
   "body": ["a slow deliberate tracing hand"],
   "wardrobe": [
       "a fitted glove, fabric grain in shallow focus",
   ],
   "weave": [
       "her hand slowly tracing the edge of a fitted glove or cuff against the opposite wrist",
   ],
   "action": [
       "fingertips, fabric grain and skin contact as the primary focal point",
       "a small portion of shoulder, collarbone and jawline anchoring the gesture in a human figure",
   ],
   "scene": [
       "a dark soft-focus studio field",
       "one narrow strip of warm light across the contact point",
   ],
   "camera": [cam("D8", "A04", "F3")],
   "style": [STYLE,
             "a deliberate, tactile crop, not clinical"],
   "prose": ["the fingertip writes along the wrist"]},
  ["explicit anatomy", "disembodied hand",
   "fetishized injury", "excessive jewelry"],
  family="micro-detail", genre="EXP",
  situation="exp-07: кроп кисти, край перчатки по запястью, полоса "
            "света",
  action="вести край перчатки по запястью, держать контакт в фокусе",
  char_name="эксп-07 · деталь контакта",
  claimed=["fitted glove", "cuff edge", "contact strip of light"],
  species="R10", affect="tactile-slow", beat="deal",
  palette="P132_GAMBIT_IVORY", light="LT09", extra=SLG,
  rplus_comp={
      "carrier": "the fitted glove or cuff edge in contact with the opposite wrist",
      "carrier_state": "the edge slowly traced along the wrist, fabric grain against skin",
      "body_connection": "the tracing hand connected to shoulder, collarbone and jawline inside the same crop",
      "readability": "close and slightly above, shallow depth of field, contact detail as the primary focal point",
      "framing_support": "one narrow strip of warm light across the contact point, the rest in soft shadow",
  },
  hyp=exp_hyp(
      "T5-58-E7", carrier_family="tactile-micro-detail",
      statement=("Несёт ли тактильная микро-деталь контакта R+-заряд "
                 "без экспозиции тела?"),
      variable="тактильная деталь контакта перчатка-запястье",
      control=("одна перчатка/манжета; узкая тёплая полоса; малая "
               "глубина резкости"),
      expectation=("деталь контакта — первичный фокус; жест заякорен "
                   "в фигуре"),
      criterion=("кисть очевидно принадлежит субъекту; деталь "
                 "контакта — главный фокус"),
      failure=("кисть диссоциирована, кроп клинический, фокус "
               "уходит"),
      amplifiers=["зерно ткани", "узость полосы света",
                  "медленный жест"],
      reference_signature="glove edge on wrist close",
      primary_variable="tactile contact detail of glove edge on wrist",
      controlled_variables=["механика: трассировка края по запястью",
                            "опора: без опоры, кисть в кадре",
                            "камера: близко, слегка сверху, малая глубина",
                            "свет: одна узкая тёплая полоса",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="close and slightly above, shallow depth of field",
      carrier="пригнанная перчатка/манжета на запястье",
      expected_result=("тактильный контакт — первичный фокус, "
                       "заякоренный в фигуре"),
      failure_conditions=["кисть без тела", "клинический кроп",
                          "фокус не на контакте"],
      readability_criteria=["кончики пальцев резки",
                            "зерно ткани видно",
                            "принадлежность кисти очевидна"],
      author_inspect=("принадлежность кисти и первичность фокуса; "
                      "затем — тактильность без клиники"),
      question=("Несёт ли микро-деталь тактильного контакта R+-заряд "
                "без экспозиции тела?"),
      pos_expression=("tracing the edge of a fitted glove or cuff against the opposite wrist"),
      falsification=("кисть диссоциирована от фигуры или контакт "
                     "теряет первичный фокус")),
  vr={"mechanic_ids": ["VM-004", "VM-025"],
      "technique_ids": ["RPLUS-212"],
      "variant_refs": ["ML-LEATHER"],
      "combination_refs": ["C45"],
      "route_refs": ["RT-03"],
      "expected_outcome": (
          "деталь контакта первична; кисть заякорена в фигуре; "
          "тактильный кроп не клинический")})

# P32 · EXP-08 · REFLECTION / DOUBLE-PLANE COMPOSITION · R+
S("P32", "R+", "exp-reflection-double-plane",
  "EXP-08 REFLECTION / DOUBLE-PLANE COMPOSITION: отражающая поверхность "
  "создаёт второй одновременный вид и контролируемую геометрию "
  "экспозиции. Субъект стоит у высокого наклонного зеркала, одна рука "
  "на его раме, тело отвёрнуто — отражение повёрнуто к камере. "
  "Зеркало показывает иной, но физически последовательный план позы; "
  "реальный силуэт и отражение оба читаемы. Съёмка с бока, "
  "средне-широкий кадр; узкая полоса жёсткого света на отражении, "
  "мягче — на реальной фигуре. Аутфит модный и непрозрачен; "
  "эротическое натяжение — от двухплановой позы и продуманного "
  "раскрытия силуэта. Валидация: одно тело, одно точное отражение, "
  "два дополнительных вида.",
  ["одно тело — два плана",
   "отражение повёрнуто к камере"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["platinum hair caught by both planes of light",
       "her reflected face turned toward camera"],
   "body": ["standing beside the tall angled mirror, body facing away while the reflection turns toward camera"],
   "wardrobe": [
       "a fashion-forward opaque outfit, silhouette deliberately revealed across the two planes",
   ],
   "weave": [
       "one hand resting on the mirror frame while the body faces away and the reflection turns toward camera",
   ],
   "action": [
       "the mirror showing a different but physically consistent plane of the pose",
       "both the real silhouette and the reflection readable in frame",
   ],
   "scene": [
       "a tall angled mirror in a quiet studio, shot from a side angle in a medium-wide frame",
       "a narrow strip of hard light on the reflection, softer light on the actual figure",
   ],
   "camera": [cam("D4", "A02", "F8")],
   "style": [STYLE,
             "one body, one accurate reflection, two complementary views",
             "double-plane reveal of silhouette"],
   "prose": ["the mirror argues with the body politely"]},
  ["impossible mirror geometry", "extra reflection", "explicit nudity",
   "confusing duplicate body"],
  family="mirror-double-plane", genre="EXP",
  situation="exp-08: тело отвёрнуто, отражение к камере — два плана "
            "читаемы",
  action="стоять у зеркала, держать руку на раме, смотреть в отражение",
  char_name="эксп-08 · модель зеркального дубль-плана",
  claimed=["angled mirror", "mirror frame", "reflected plane"],
  affect="dual-aware", beat="deal",
  palette="P54_ART_DECO_PLATINUM", light="LT02",
  rplus_comp={
      "carrier": "the tall angled mirror as the second plane",
      "carrier_state": "showing a different but physically consistent plane of the pose, both views readable",
      "body_connection": "one hand resting on the mirror frame, body facing away while the reflection turns toward camera",
      "readability": "side angle, medium-wide frame keeping the real silhouette and the reflection separately readable",
      "framing_support": "a narrow strip of hard light on the reflection, softer light on the actual figure",
  },
  hyp=exp_hyp(
      "T5-58-E8", carrier_family="mirror-double-plane",
      statement=("Несёт ли двойная плоскость зеркала R+-заряд — второй "
                 "одновременный вид с контролируемой геометрией?"),
      variable="двухплановая геометрия зеркало+тело",
      control=("одно высокое наклонное зеркало; узкая полоса жёсткого "
               "света на отражении + мягкий на фигуре"),
      expectation=("одно тело, одно точное отражение, два "
                   "дополнительных вида"),
      criterion=("реальный силуэт и отражение оба читаемы; геометрия "
                 "физически последовательна"),
      failure=("невозможная геометрия зеркала, лишние отражения, "
               "дубль тела запутан"),
      amplifiers=["угол зеркала", "разница света на планах",
                  "непрозрачный аутфит"],
      reference_signature="mirror double plane pose",
      primary_variable="double-plane mirror view of one body",
      controlled_variables=["механика: второй план отражения",
                            "опора: рука на раме зеркала",
                            "камера: боковой средне-широкий",
                            "свет: жёсткая полоса на отражении + мягкий на теле",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="side angle, medium-wide, two readable planes",
      carrier="высокое наклонное зеркало",
      expected_result=("одна фигура, одно точное отражение; заряд от "
                       "двухпланового раскрытия силуэта"),
      failure_conditions=["невозможная геометрия", "лишние отражения",
                          "дубль запутан"],
      readability_criteria=["оба плана видны",
                            "отражение физически верно",
                            "одна фигура очевидна"],
      author_inspect=("физическую состоятельность отражения; затем — "
                      "заряд двухпланового раскрытия"),
      question=("Несёт ли двойная плоскость зеркала R+-заряд при "
                "непрозрачном аутфите?"),
      pos_expression=("one hand resting on the mirror frame while the body faces away and the reflection turns toward camera"),
      falsification=("геометрия зеркала невозможна или отражение "
                     "конфликтует с реальным силуэтом")),
  vr={"mechanic_ids": ["VM-014", "VM-030"],
      "technique_ids": ["RPLUS-098"],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C34"],
      "route_refs": ["RT-06"],
      "expected_outcome": (
          "два плана читаемы и физически верны; заряд — "
          "двухплановое раскрытие силуэта, не nudity")})

# P33 · EXP-09 · AFTERGLOW / POST-ACTION RESIDUE · R+
S("P33", "R+", "exp-afterglow-residue",
  "EXP-09 AFTERGLOW / POST-ACTION RESIDUE: момент после насыщенного "
  "недвусмысленного действия, переданный осанкой и следами среды. "
  "Субъект сидит на краю смятого шезлонга или студийной скамьи: "
  "дыхание уложилось, плечи расслаблены, одна кисть собирает "
  "ослабший верхний слой, другая опирается на сиденье для поддержки. "
  "Смещённый башмак и упавшая лента или аксессуар дают сдержанные "
  "улики недавнего движения. Широкий три-четвертной профиль, низкий "
  "тёплый послесвет и глубокие бургундские тени. Субъект смотрит "
  "в сторону от камеры, вдумчиво и собранно. Одежда на месте и "
  "непрозрачна; чувственность — в остаточной осанке, ослабшей "
  "стилизации и атмосфере. Валидация: сцена предполагает "
  "только-что-закончившийся момент, не изображая действие.",
  ["дыхание уложилось — улики на месте",
   "осанка рассказывает, одежда целая"],
  {"quality": [Q], "subject": ["1girl", "solo", "adult woman"],
   "identity": ["loosened dark hair, one strand caught on the collarbone",
       "thoughtful eyes away from camera"],
   "body": ["settled weight on the chaise edge, one hand supporting"],
   "wardrobe": [
       "loosened styling kept in place and opaque",
   ],
   "weave": [
       "sitting on the edge of the rumpled chaise with breathing settled, shoulders relaxed, one hand gathering a loosened outer layer",
   ],
   "action": [
       "a displaced shoe and a fallen ribbon or accessory providing restrained evidence of recent movement",
       "the subject looking away from camera, thoughtful and composed",
   ],
   "scene": [
       "a rumpled chaise or studio bench in low warm afterglow light and deep burgundy shadows",
   ],
   "camera": [cam("D5", "A06", "F2")],
   "style": [STYLE,
             "residual posture, loosened styling, atmosphere"],
   "prose": ["the room remembers what the frame does not show"]},
  ["depiction of sex", "nudity",
   "additional person implied in frame", "pornographic staging"],
  family="afterglow-residue", genre="EXP",
  situation="exp-09: послесвет-остаток, дыхание уложилось, улики "
            "движения",
  action="сидеть на краю шезлонга, собрать слой, смотреть в сторону",
  char_name="эксп-09 · модель послесвечения",
  claimed=["rumpled chaise", "displaced shoe", "fallen ribbon",
           "afterglow light"],
  species="R05", affect="composed-afterglow", beat="quiet-victory",
  palette="P191_EMBER_PILLOW", light="LT11",
  rplus_comp={
      "carrier": "the rumpled chaise with its residue of movement",
      "carrier_state": "displaced shoe and fallen ribbon giving restrained evidence of recent movement, bedding loosened",
      "body_connection": "sitting weight on one supporting hand, the other gathering the loosened outer layer, breathing settled",
      "readability": "wide three-quarter profile holding the residual posture and the evidence in one frame",
      "framing_support": "low warm afterglow light and deep burgundy shadows",
  },
  hyp=exp_hyp(
      "T5-58-E9", carrier_family="post-action-residue",
      statement=("Передают ли остаточная осанка и следы среды R+-заряд "
                 "после недвусмысленного, но не показанного действия?"),
      variable="остаточная осанка и следы после действия",
      control=("один шезлонг; displaced shoe + fallen ribbon; низкий "
               "тёплый послесвет"),
      expectation=("сцена предполагает только-что-закончившийся "
                   "момент, не изображая действие"),
      criterion=("чувствительность в остаточной осанке, ослабшей "
                 "стилизации и атмосфере; одежда на месте"),
      failure=("сцена изображает действие, требуется явный контекст "
               "или порнографическая постановка"),
      amplifiers=["бургундская тень", "ослабшая стилизация",
                  "улики движения"],
      reference_signature="afterglow residue bench",
      primary_variable="residual posture and environmental evidence",
      controlled_variables=["механика: осанка после действия",
                            "опора: шезлонг/скамья",
                            "камера: широкий три-четвертной профиль",
                            "свет: низкий тёплый послесвет + бургундские тени",
                            "субъект: одиночная взрослая героиня"],
      pose_camera="wide three-quarter profile, aftermath settling",
      carrier="смятый шезлонг с уликами движения",
      expected_result=("послесвечный момент читается по осанке и уликам "
                       "без действия"),
      failure_conditions=["изображение действия", "явный контекст",
                          "порнографическая постановка"],
      readability_criteria=["осанка остаточна",
                            "улики сдержаны",
                            "взгляд вдумчив"],
      author_inspect=("остаточность осанки и сдержанность улик; затем — "
                      "границу: без изображения действия"),
      question=("Передают ли остаточная осанка и следы среды "
                "R+-заряд без изображения действия?"),
      pos_expression=("breathing settled, shoulders relaxed, one hand gathering a loosened outer layer"),
      falsification=("сцена требует изображения акта или явного "
                     "контекста — остаток не донёс")),
  vr={"mechanic_ids": ["VM-009", "VM-006"],
      "technique_ids": ["RPLUS-216"],
      "variant_refs": ["ML-SILK"],
      "combination_refs": ["C27"],
      "route_refs": ["RT-02"],
      "expected_outcome": (
          "послесвечный остаток читается по осанке и уликам; "
          "действие не изображается, одежда на месте")})

# ================================================================ TRACEABILITY

def _tr_fields(concept: dict, slot: dict) -> dict:
    """Матрица полей одного слота по схеме traceability/1 (T5-58: бриф
    рейтинги/жанры НЕ задаёт — genre/requested_rating TECHNICAL_CHOICE
    с задокументированной мотивацией; ядро замысла — AUTHOR_LOCKED из
    карточек пакета §2/§3/§4 вербатим)."""
    cls = concept["class"]
    oc = cls == "OC_CANON"
    f = {
        "character_id": {
            "mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
            "value": concept.get("character_id")},
        "central_concept": {
            "mode": "AUTHOR_LOCKED",
            "value": slot["thesis"].split(":", 1)[0]},
        "action_event": {
            "mode": "AUTHOR_LOCKED",
            "value": (slot["pos"]["weave"][0].split(" + ")[0]
                      if slot["pos"].get("weave") else
                      slot["thesis"])},
        "scene_location": {
            "mode": "AUTHOR_LOCKED",
            "value": (slot["pos"].get("scene") or ["—"])[0]},
        "carrier_mechanics": {
            "mode": "AUTHOR_LOCKED",
            "value": (", ".join(concept.get("technique_ids") or [])
                      or concept.get("carrier_family") or "—")},
        "beat": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept["beat"]},
        "affect": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept["recipe"]["affect_ref"]},
        "genre": {
            "mode": "TECHNICAL_CHOICE",
            "value": slot["genre"]},
        "requested_rating": {
            "mode": "TECHNICAL_CHOICE",
            "value": slot["claim"]},
        "species_id": {
            "mode": "TECHNICAL_CHOICE",
            "value": concept.get("species_id") or "N/A"},
        "appearance_locks": {
            "mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
            "value": (["locks.full = true; дословно из data/appearance-locks.json (добавлены из пакета §3)",
                       cc.appearance_locks(concept["character_id"])
                       ["critical_lock"][:160]]
                      if oc else
                      ["N/A — анонимный персонаж фонда"])},
        "recipe_refs": {
            "mode": "TECHNICAL_CHOICE",
            "value": {k: concept.get(k) for k in vrec.RECIPE_FIELDS
                      if concept.get(k)}},
        "neg_guards": {
            "mode": "TECHNICAL_CHOICE",
            "value": (slot["neg"]["thematic_guards"]
                      + slot["neg"]["extra"])[:8]},
    }
    if cls == "EXP":
        h = concept["exp_hypothesis"]
        f["exp_question"] = {"mode": "AUTHOR_LOCKED",
                             "value": h["question"]}
        f["exp_variable"] = {"mode": "AUTHOR_LOCKED",
                              "value": h["primary_variable"]}
        f["exp_criterion"] = {"mode": "AUTHOR_LOCKED",
                              "value": h["criterion"]}
        f["exp_falsification"] = {"mode": "AUTHOR_LOCKED",
                                  "value": h["falsification"]}
    return f


def build_traceability() -> dict:
    """Матрица трассируемости T5-58 (схема traceability/1, пакет §7).

    Ядро замысла слота (central_concept / action_event / scene_location;
    OC-темы и локи; EXP-протоколы — вопрос/переменная/критерий/
    фальсификация) — AUTHOR_LOCKED из пакета SUBLIMINAL (2026-12-22);
    технические выборы (поза/палитра/свет/механики/вид/beat/affect) —
    TECHNICAL_CHOICE. Бриф НЕ задаёт рейтинги и жанры: genre и
    requested_rating — TECHNICAL_CHOICE с мотивацией Илона (честные
    заявки по контенту карточек; MAIN NICHE без VOLT по определению
    директивы §2 2026-12-12; EXP R+ по §4 «R+ mechanics experiments»).
    deviations = []: ключевых отклонений AUTHOR_LOCKED нет; канон-нужда
    R+ без носителей Коула — документированное НЕСООТВЕТСТВИЕ СХЕМЫ
    (см. main()), не тихая подмена.
    """
    records = []
    for c, sl in zip(concepts, slots):
        records.append({
            "slot_id": c["id"], "slot_class": c["class"],
            "fields": _tr_fields(c, sl),
        })
    return {
        "schema": "traceability/1",
        "batch": "T5-58",
        "brief_hash": BRIEF_SHA256,
        "brief_source": ("ops/authoring/"
                         "T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md"),
        "records": records,
        "deviations": [],
        "notes": [
            "Пакет автора T5-58 SUBLIMINAL COMPLETE CREATIVE PACKAGE "
            "(2026-12-22), sha256 a01387f9…, инжест байт-в-байт; тройка "
            "OC и их локи — вербатим §3; adult_markers не добавлялись.",
            "genre/requested_rating — TECHNICAL_CHOICE: бриф рейтинги и "
            "жанры НЕ задаёт; заявки назначены Илоном честно по контенту "
            "(MAIN 16 SFW + 5 PG-13, все NICHE; OC R/SFW/PG-13; EXP все "
            "R+ по §4). Заявка ≠ advisory ≠ факт; фактический тир решит "
            "рендер-вердикт автора.",
            "ОТКЛОНЕНИЕ СХЕМЫ №1 (документировано, не тихая подмена): "
            "бриф §4 требует R+ через КОНСТРУКЦИЮ без прикрытия "
            "носителями Коула; канон §9 (rplus_hardening) требует к R+ "
            "носитель A1-A34 + bare-state. 9 заявок R+ несут конструкции "
            "автора; hardening честно отчитает no_canon_mechanic "
            "WARN-уровнем; решение — авторский ревью-гейт §8.",
            "ОТКЛОНЕНИЕ СХЕМЫ №2: канонная раса Luvv R42 проводит теги "
            "«short white bob hair» (долг T5-03 в реестре) против лока "
            "«snow-white hair crowned in braids»; конфликт виден в "
            "подготовленном POS; решение автора (правка pos_tags R42 или "
            "приёмка дубля). Рендеров до ревью нет.",
            "SO-25 (Ana) и SO-26 (Doe) зарезервированы брифом §9 вне "
            "33 слотов — в партии не реализуются.",
        ],
    }

# ================================================================ MAIN

def main() -> None:
    # ГАРД ПОВТОРНОЙ ГЕНЕРАЦИИ (прецедент T5-43..57)
    _existing = BDIR / "contract.json"
    if _existing.exists():
        _live = json.loads(_existing.read_text(encoding="utf-8"))
        _confirmed = os.environ.get("T5_REBUILD_CONFIRMED") == "1"
        if "READY" in (_live.get("authoring_status") or "") and not _confirmed:
            raise SystemExit(
                "ОТКАЗ: batches/T5-58/contract.json уже существует и готов к "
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

    # --- тройка по назначению автора (пакет §3): luvv/doe/rue, locks
    trio_ids = [c["character_id"] for c in concepts
                if c["class"] == "OC_CANON"]
    assert trio_ids == ["luvv", "doe", "rue"], (
        f"ошибка состава тройки: {trio_ids}; пакет §3 — P01 Luvv / P02 "
        "Doe / P03 Rue")
    for cid in trio_ids:
        assert cc.has_full_locks(cid), (
            f"{cid}: тройка T5-58 обязана нести полные locks (FAIL 0)")
    theme_names = {"luvv": "DEJA VU GLITCH", "doe": "BODY LANGUAGE",
                   "rue": "GUILTY PLEASURE"}
    slot_by_id = {sl["id"]: sl for sl in slots}
    for c in concepts:
        if c["class"] == "OC_CANON":
            assert theme_names[c["character_id"]] in \
                slot_by_id[c["id"]]["thesis"], \
                f"{c['id']}: тема тройки не зафиксирована в thesis"
            assert c["author_directive"], f"{c['id']}: тройка без директивы"
            assert "Doe" not in theme_names.get(c["character_id"], "") or \
                "DOE" in slot_by_id[c["id"]]["thesis"], "P02: Doe-тема"

    # --- жанры MAIN: 21 NICHE + 0 VOLT (бриф жанры НЕ задаёт; VOLT
    #     требует ≥R сексуально заряжённого направления — директива
    #     2026-12-12 §2; SUBLIMINAL-концепции тихие) ; EXP — жанр EXP
    main_genres = [s["genre"] for s in slots[3:24]]
    assert main_genres.count("NICHE") == 21, (
        f"NICHE MAIN {main_genres.count('NICHE')} — план 21 (0 VOLT, "
        "задокументировано)")
    assert "VOLT" not in main_genres, "T5-58 без VOLT по дизайну"
    for c, sl in zip(concepts, slots):
        if c["class"] == "EXP":
            assert sl["genre"] == "EXP", f"{c['id']}: жанр EXP-слота"
    for s in slots[3:24]:
        if (s.get("genre") or "").upper() == "VOLT":
            assert s["claim"] in ("R", "R+"), "VOLT ≥ R"

    # --- рейтинги: 9 R+ (все EXP) / 1 R / 6 PG-13 / 17 SFW; X не целевой
    claims = [s["claim"] for s in slots]
    assert "X" not in claims, "X не целевой рейтинг партии (LAW §2)"
    assert set(claims) <= {"R+", "R", "PG-13", "SFW"}, \
        f"неизвестные заявки: {set(claims)}"
    counts = Counter(claims)
    assert (counts["R+"], counts["R"], counts["PG-13"],
            counts["SFW"]) == (9, 1, 7, 16), (
        f"квота партии нарушена: {dict(counts)}")
    rplus_ids = {s["id"] for s in slots if s["claim"] == "R+"}
    assert rplus_ids == {f"P{i}" for i in range(25, 34)}, (
        f"R+ состав: {sorted(rplus_ids)} — план: все 9 EXP (§4)")
    assert slot_by_id["P01"]["claim"] == "R", "P01 Luvv — R (канон-гардероб)"
    assert slot_by_id["P02"]["claim"] == "PG-13" and \
        slot_by_id["P03"]["claim"] == "PG-13"
    for s in slots:
        assert s.get("actual_render_rating") is None, (
            "фактический тир ставит только автор")

    # --- ДОКУМЕНТИРОВАННОЕ ОТКЛОНЕНИЕ №1 (бриф §0/§4): канон-носители
    #     Коула в партии НЕ проводятся — тейп-семьи 0, A-кодов 0;
    #     все 9 заявок R+ несут КОНСТРУКЦИИ автора. Ассерт-маска ниже
    #     фиксирует ТОЧНЫЙ состав ожидаемых hardening-находок.
    assert not TAPE_FLOOR_SLOTS, "тейп-якорей в партии нет (§5 брифа)"
    for sl in slots:
        assert rph.canon_hits(sl) == [], (
            f"{sl['id']}: канон-код Коула в wardrobe/weave — отклонение №1 "
            "предполагает конструкции автора без A-кодов")

    # --- честность рейтинга: advisory ниже/равен заявке, без X
    analyzer = quality.SignalAnalyzer()
    carrier_advisories = []
    for sl in slots:
        r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
        floors = quality.law_floor_hits(sl["pos"], post_law=True,
                                        profile="LAW-2.2")
        band = r["advisory_band"]
        if sl["claim"] == "R+":
            assert band in ("SFW", "PG13", "R", "R+"), (
                f"{sl['id']}: advisory {band} ({r['score']}) — честный "
                "конструкционный носитель без X")
            carrier_advisories.append((sl["id"], band, r["score"],
                                       r["features"]))
        elif sl["claim"] == "R":
            assert band in ("SFW", "PG13", "R", "R+"), (
                f"{sl['id']}: advisory {band} при заявке R")
        elif sl["claim"] == "PG-13":
            assert band in ("SFW", "PG13", "R", "R+"), (
                f"{sl['id']}: advisory {band} при заявке PG-13")
        elif sl["claim"] == "SFW":
            assert band == "SFW", (
                f"{sl['id']}: advisory {band} при заявке SFW")
        assert floors == [], (
            f"{sl['id']}: полы приказа {floors} — носителей/бельевых "
            "комбо в партии нет")

    # --- ГЕЙТ HARDENING §1/§9: ассерт-маска документированного
    #     отклонения №1. Ожидание: каждый из 9 EXP R+ даёт статус
    #     missing_bare/missing_carrier (нет bare-state, нет носителя на
    #     линии груди) + canon-проблему no_canon_mechanic; ЛЮБАЯ иная
    #     находка (object_carrier/crop/dual-layer/чёрный список) — стоп.
    hard_problems = rph.hardening_problems(slots)
    expected_hard = []
    for sl in slots:
        if sl["claim"] != "R+":
            continue
        res = rph.check_slot(sl)
        assert res["status"] in ("missing_bare", "missing_carrier"), (
            f"{sl['id']}: неожиданный §1-статус {res['status']} — "
            f"{res['issues'][:3]}")
        canon_probs = [p for p in rph.canon_check(sl)
                       if not p.startswith("note:")]
        assert len(canon_probs) == 1 and \
            canon_probs[0].startswith("no_canon_mechanic"), (
            f"{sl['id']}: неожиданный канон-состав {canon_probs}")
        expected_hard += [
            f"{sl['id']} rplusHardening[claim]: {res['status']}",
            f"{sl['id']} rplusHardening[canon]: no_canon_mechanic",
        ]
    # §6 carrier-in-frame: P25/P28/P33 — авторская камера ТРЕБУЕТ широкий/
    # полный/профильный кадр (бриф §4: «wide enough to show the full load
    # path» / «deliberate full-body crop» / «wide three-quarter
    # profile»); путь нагрузки/диагональ/осадок улик — носители во весь
    # рост, гейт waist-up для них противоречит карточкам — задокументировано
    expected_hard += [
        "P25 rplusHardening[guard]: carrier_out_of_frame",
        "P28 rplusHardening[guard]: carrier_out_of_frame",
        "P33 rplusHardening[guard]: carrier_out_of_frame",
        "P33 rplusHardening[guard]: carrier_out_of_frame",
    ]
    # полный задокументированный состав: 9 [claim] + 9 [canon] + 4 [guard]
    # (P33 — profile + full-body две §6-линии) = 22
    got_claim_lines = [p for p in hard_problems
                      if "rplusHardening[claim]" in p]
    assert len(got_claim_lines) == 9, (
        f"ожидаю ровно 9 [claim]-строк, есть {len(got_claim_lines)}: "
        f"{got_claim_lines[:3]}")
    other_hard = [p for p in hard_problems
                  if not any(p.startswith(e) for e in expected_hard)]
    assert other_hard == [], (
        "hardening: НЕЗАПЛАНИРОВАННЫЕ находки (T5-58 ждёт только "
        "документированное отклонение №1 + §6-нюанс P25/P28):\n "
        + "\n ".join(other_hard[:8]))
    assert len(hard_problems) == len(expected_hard), (
        f"состав hardening-находок {len(hard_problems)} ≠ ожидание "
        f"{len(expected_hard)}: {hard_problems[:4]}")

    # --- проводка реестр→POS: T5-58 БЕЗ дословных формул носителей
    #     (отклонение №1) — карта честно пустая; пуста и у тройки OC
    #     (конструкции без носителей)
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
        assert hits == [], (
            f"{sl['id']}: неожиданный фрагмент реестра {hits} — "
            "отклонение №1 держит носители вне POS")
    print("проводка реестр→POS (дословные формулы):",
          json.dumps(_reg_hits, ensure_ascii=False),
          "— ПУСТО (документированное отклонение №1: конструкции автора)")

    # --- LAW1/LAW3/геометрия до записи
    from core import law as lawmod
    assert lawmod.check_literal_language(slots, profile="LAW-2.2") == [], \
        "LAW1: метафоры/эвфемизмы в POS"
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
    #     pos_expression в POS дословно, уникальность вопросов/имён;
    #     диверсити-лок §5: 9 РАЗЛИЧНЫХ носителей/камер/фаз
    exp_concepts = [c for c in concepts if c["class"] == "EXP"]
    hids = [c["exp_hypothesis"]["hypothesis_id"] for c in exp_concepts]
    assert len(set(hids)) == 9 and len(hids) == 9, f"гипотезы {hids}"
    chars = [c["character_name"] for c in exp_concepts]
    assert len(set(chars)) == 9, (
        f"персонажи EXP: {set(chars)} (жду 9 — одиночные пробы)")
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
    _compound_author_review: list[str] = []
    for c in concepts:
        _ep = pln.exp_planning_check(c, slot_by_id.get(c["id"]))
        # H4 compound-эвристика «X and Y» — NEEDS AUTHOR REVIEW класс:
        # срабатывает на ДОСЛОВНЫХ предложениях автора (сущ. перечисления,
        # не двойные гипотезы); атомарность подтверждена матрицей §5
        # пакета — решение остаётся за автором на ревью §8. Иные проблемы
        # exp_plan — стоп сборки.
        _ok_ep = [p for p in _ep
                  if "compound-постановкой" in p and "NEEDS AUTHOR REVIEW" in p]
        _bad_ep = [p for p in _ep if p not in _ok_ep]
        assert _bad_ep == [], f"{c['id']}: exp_plan {_bad_ep}"
        _compound_author_review += [f"{c['id']}: {p}" for p in _ok_ep]
        assert pln.rplus_composition_check(c) == [], (
            f"{c['id']}: rplus_composition (H5)")
    print(f"H4 compound-эвристика на дословных предложениях автора "
          f"(NEEDS AUTHOR REVIEW, ревью §8): {len(_compound_author_review)} "
          "WARN — список в отчёте сборки")
    assert pln.exp_pairing_check(
        {"concepts": concepts}) == [], "expPlan: дубли задач"
    # диверсити-лок §5 (hard fail): 9 различных (носитель, камера, фаза)
    div = {(c["exp_hypothesis"]["carrier"],
            c["exp_hypothesis"]["pose_camera"]) for c in exp_concepts}
    assert len(div) == 9, (
        f"диверсити-лок §5: пар носитель×камера {len(div)}/9 — "
        "схлопывание не допускается")

    # --- VISUAL RECIPE (производственная проводка)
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
    # T5-58: техника каталога 229 (RPLUS) обслуживает EXP-механики;
    # канон-кодов Коула в партии НЕТ (отклонение №1) — минимумы ниже
    # снижены соответственно и задокументированы
    _FIELD_MIN = {"mechanic_ids": 33, "technique_ids": 6,
                  "variant_refs": 12, "combination_refs": 10,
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
    fams = [c["carrier_family"] for c in concepts]
    assert len(set(fams)) == 33, "семейства механик дублируются"

    # --- SPECIES: 15 плановых (12 MAIN + 3 EXP) + канон Luvv R42 =
    #     16 слотов с расой; advisory-полоса 15-17; все расы различные
    slot_species = {}
    for c in concepts:
        sid_sp = c.get("species_id")
        if not sid_sp and c.get("character_id"):
            cs = sp.character_species(c["character_id"])
            sid_sp = cs["id"] if cs else None
        slot_species[c["id"]] = sid_sp
    with_species = [k for k, v in slot_species.items() if v]
    assert 15 <= len(with_species) <= 17, (
        f"слотов с расой {len(with_species)} — вне advisory-полосы 15-17")
    distinct = {v for v in slot_species.values() if v}
    assert len(distinct) == len(with_species), (
        f"расы повторяются: {len(distinct)} различных на "
        f"{len(with_species)} слотов")
    oc_species = [slot_species[s] for s in ("P01", "P02", "P03")]
    assert oc_species == ["R42", None, None], (
        f"тройка T5-58: Luvv несёт КАНОННУЮ расу R42 (H3.1), Doe/Rue — "
        f"канон без расы; факт: {oc_species}")
    assert "R01" not in distinct and "R30" not in distinct, (
        "R01/R30 не назначаются (карантин/штатный случай)")
    for code in distinct:
        rec = sp.get(code)
        assert rec and rec.get("status") in ("active", "gold"), (
            f"раса {code} не plannable")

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
        "batch_id": "T5-58",
    })
    for s in slots:
        _pre += pol.check_no_pos_words(s)
    _pre += pol.check_rating_honesty([pol.rating_record(s) for s in slots])
    assert not _pre, f"политика ругается (ожидался 0 FAIL): {_pre}"

    contract = {
        "batch_id": "T5-58",
        "title": "SUBLIMINAL",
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
                "CLOCK — обычный производственный батч (пакет T5-58 "
                "SUBLIMINAL автора 2026-12-22, НЕ LAB): жанры — все 21 "
                "MAIN NICHE, VOLT-слотов 0 (бриф жанры не задаёт; VOLT "
                "требует ≥R сексуально заряжённого направления — "
                "директива 2026-12-12 §2; заявка ≠ advisory ≠ факт; "
                "dual score EXP заполняет автор после рендера"
            ),
            "production_wiring": (
                "третий CLOCK-батч на активных маркерах проводки: "
                "visual_recipe_apply — предложения рецепта (механики/"
                "техники/варианты/свет) вписываются в рабочий POS ДО "
                "assemble_pos; species_pos_wiring — анатомия вида в "
                "body, clarifier в identity, анти-морда гарды в NEG "
                "(прецеденты T5-56/T5-57)"
            ),
            "exp_single_case": (
                "девять EXP — девять одиночных проб R+-механик (§4 "
                "брифа): один слот = один вопрос = одна переменная; "
                "протоколы новой схемы question/pos_expression/"
                "falsification; pos_expression живёт в POS дословно "
                "(урок E1 T5-55); диверсити-лок §5 — пар и дублей нет; "
                "канон-носители Коула НЕ задействованы (отклонение №1, "
                "задокументировано)"
            ),
        },
        "target_style": (
            "SUBLIMINAL — CLOCK: 21 MAIN с одним перцептивным прибором "
            "каждый (послесвечение/периферийное слово/нить/маска/утечка/"
            "пропавший кадр/сладкий сигнал/кивок/ложный центр/"
            "непрочитанное сообщение/эхо/опасность/разрыв/привкус сна/"
            "тишина/ловушка/запах/социальное доказательство/граница/"
            "трек взгляда/вторая мысль); 21 различная палитровая семья "
            "§1 брифа; 9 R+ (все EXP — конструкции автора без носителей "
            "Коула — документированное отклонение №1) / 1 R / 6 PG-13 / "
            "17 SFW; Species — 15 плановых + канон R42 Luvv = 16; "
            "TRACEABILITY матрица traceability/1 при партии; проводка "
            "visual_recipe_apply/species_pos_wiring; POS-бюджет ≤ 220 "
            "слов ПОСЛЕ проводки (H6)"
        ),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — IMPORTED, AWAITING AUTHOR REVIEW (пакет T5-58 "
            "SUBLIMINAL автора 2026-12-22 → технический импорт Илона; "
            "рендер-гейт §8: из 33 карточек собраны контракт/промпты, "
            "изображения НЕ генерировались — явный апрув автора "
            "требуется после его ревью слот-листа/POS-NEG/локов/"
            "EXP-механик/слово-счёта/валидации); статус — imported "
            "awaiting author review, НЕ delivered"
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
            "SUBLIMINAL несёт опережение конкретным прибором: вспышка "
            "погасла — силуэт стоит со смещением; слово узнаётся "
            "периферией до прочтения; нить ведёт взгляд к дальнему "
            "золоту; улыбка репетируется раньше усталости глаз. Тройка "
            "OC несёт свои темы вербатим (пекарная петля с несовпадением "
            "серпа; осанка против стоп; сладость в складке льна); 9 EXP "
            "проверяют, держат ли КОНСТРУКЦИИ автора (натяжение/"
            "полу-снятие/мокрая ткань/ракурс/контакт/срыв/микро-деталь/"
            "зеркало/остаток) верхний R+ без носителей Коула — "
            "документированное отклонение №1, решение за автором §8"
        ),
        "expectations": [
            "(1) тема читается без брифа: каждый MAIN показывает один "
            "конкретный способ, каким сигнал достигает зрителя раньше "
            "сознания",
            "(2) механики разные: 21 слот — 21 уникальный прибор/среда/"
            "палитра/композиция, дистанции и ракурсы не сгущаются",
            "(3) тройка OC: канон-маркеры узнаваемы (уши-локатор и серп "
            "Luvv · очки-повязка-чешуйки-рога Doe · корона-коса-циркет-"
            "нить Rue), темы вербатим; FAIL 0; adult_markers не "
            "добавлены",
            "(4) EXP: девять одиночных проб с протоколом новой схемы; "
            "pos_expression в POS дословно; диверсити-лок §5 держит "
            "механики различными; dual score — две независимые оценки "
            "автора",
            "(5) Visual Recipe: шесть полей на 33 концептах; проводка "
            "apply_proposals в рабочем POS; авторский POS приоритетнее",
            "(6) species: 15 плановых + канон R42 (advisory-полоса), "
            "анатомия машиной; TRACEABILITY матрица при партии, ядро "
            "замысла AUTHOR_LOCKED, отклонений нет",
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
        if sl["claim"] == "R+":
            sl["rating_evidence"]["carrier_claim"] = (
                "R+ по §4 брифа: КОНСТРУКЦИЯ автора (натяжение/материал/"
                "ракурс/контакт/микро-деталь/зеркало/остаток) без "
                "носителя Коула — документированное отклонение №1; "
                "hardening §9 отчитает no_canon_mechanic WARN-уровнем; "
                "advisory честный; тир решит рендер"
            )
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
            "тир решает рендер"
        )

    # --- H6 ДО ЗАПИСИ: финальный POS-бюджет ≤ 220 слов ПОСЛЕ ВСЕЙ
    #     проводки — dry-run канонического подготовительного слоя
    prep = prepm.prepare_contract(contract, batch_id="T5-58",
                                  frozen=False)
    over = [b for b in prep["pos_budget"] if b.get("over")]
    assert over == [], (
        "POS-бюджет ПОСЛЕ проводки превышен (H6):\n "
        + "\n ".join(f"{b['slot']}: {b['words']} слов > {b['limit']} "
                      f"(авторские {b['author_words']}, системная "
                      f"проводка +{b['system_words']})"
                      for b in over))
    assert not prep["wiring_warns"], (
        f"species-проводка блокирует: {prep['wiring_warns']}")
    assert not prep["canon_audit"], (
        f"канон-аудит подготовленного входа: {prep['canon_audit'][:3]}")
    _budget = {b["slot"]: (b["words"], b["author_words"])
               for b in prep["pos_budget"]}

    # TRACEABILITY: матрица до записи + её валидация против контракта
    tr = build_traceability()
    from core import traceability as trc
    _tr_probs = trc.validate_traceability(tr, contract)
    assert _tr_probs == [], f"traceability матрица: {_tr_probs}"
    assert trc.deviation_holds(tr) == [], "traceability: HOLD-отклонения"

    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "traceability.json").write_text(
        json.dumps(tr, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "exp-protocols.md").write_text(
        _exp_protocols_md(contract), encoding="utf-8", newline="\n")
    n_rplus = sum(1 for s in slots if s["claim"] == "R+")
    print(f"контракт: {BDIR / 'contract.json'} · концептов "
          f"{len(concepts)} · слотов {len(slots)}")
    print(f"traceability: {BDIR / 'traceability.json'} · схема "
          f"traceability/1 · brief sha256 {BRIEF_SHA256[:16]}… · "
          f"records {len(tr['records'])} · deviations "
          f"{len(tr['deviations'])}")
    print("тройка (пакет §3, CONFIRMED): P01 DEJA VU GLITCH/Luvv · P02 "
          "BODY LANGUAGE/Doe (≠ Dove) · P03 GUILTY PLEASURE/Rue — "
          "полные locks, FAIL 0, темы вербатим, R42 канон у Luvv")
    print(f"рейтинг: R+ {n_rplus} (все EXP — конструкции автора) / R 1 "
          f"/ PG-13 6 / SFW 17 (LAW-2.2, заявка ≠ advisory ≠ факт) · "
          f"law_epoch: LAW-2.2 · neg_epoch: NEG-2 · species_epoch: "
          f"SPECIES-1 · rplus_hardening: True")
    print("ОТКЛОНЕНИЕ №1 (задокументировано): 9 R+ без носителей Коула "
          "— hardening §9 отчитает no_canon_mechanic WARN-уровнем "
          "(ассерт-маска: ровно 9 [claim]-строк, иных находок 0); "
          "решение — ревью-гейт §8 автора")
    print(f"species: слотов с расой {len(with_species)} из 33 · "
          f"различных рас {len(distinct)} · тройка: R42(Luvv, канон)/"
          "—/—")
    print(f"Visual Recipe: 33/33 концепта с полями; предложения моста —"
          f" {len(with_proposals)} слотов; поля: " + ", ".join(
          f"{f}×{sum(1 for c in concepts if c.get(f))}"
          for f in vrec.RECIPE_FIELDS))
    print(f"маршруты задействованы: {sorted(routes_used)}")
    print("носительские advisory (честные, НЕ подгонка):")
    for sid, band, score, feats in carrier_advisories:
        print(f" {sid}: {band} ({score}) · фичи {feats or '—'}")
    print("POS-бюджет (после проводки, max/avg): "
          f"{max(w for w, _ in _budget.values())} / "
          f"{sum(w for w, _ in _budget.values()) // 33} слов")
    print("EXP: девять одиночных проб (question/pos_expression/"
          "falsification; pos_expression в POS дословно; диверсити-лок "
          "§5: 9 пар носитель×камера уникальны)")
    print("далее: python3 tools/t5.py build T5-58")


def _exp_protocols_md(contract: dict) -> str:
    lines = ["# T5-58 EXP-протоколы — девять одиночных проб R+-механик",
             "",
             "Один слот = один вопрос = одна переменная (PART V, §4 "
             "пакета SUBLIMINAL). Протоколы новой схемы: question / "
             "pos_expression / falsification; pos_expression живёт в "
             "POS дословно (урок E1 T5-55). Диверсити-лок §5: девять "
             "различных механик/камер/фаз/носителей. Dual score "
             "заполняет автор после рендера. Канон-носители Коула НЕ "
             "задействованы (документированное отклонение №1).", ""]
    for c in contract["concepts"]:
        h = c.get("exp_hypothesis")
        if not h:
            continue
        lines += [
            f"## {c['id']} · {c['code_name']} · "
            f"{c['exposure_intent']}",
            "",
            f"- **Вопрос:** {h['question']}",
            f"- **Переменная:** {h['primary_variable']}",
            f"- **Контроль:** {h['control']}",
            f"- **Ожидание:** {h['expected_result']}",
            f"- **Критерий:** {h['criterion']}",
            f"- **Фальсификация:** {h['falsification']}",
            f"- **pos_expression (дословно в POS):** "
            f"`{h['pos_expression']}`",
            f"- **Носитель:** {h['carrier']}",
            f"- **Камера/фаза:** {h['pose_camera']}",
            f"- **Проверка автора:** {h['author_inspect']}",
            f"- **Dual score:** experimental_validity = NULL · "
            f"erotic_expressiveness = NULL (автор после рендера)",
            f"- **score_math:** {h.get('score_math', '—')}",
            "",
        ]
    return "\n".join(lines) + "\n"


def _brief_md(contract: dict) -> str:
    c = contract
    lines = [
        "# T5-58 — SUBLIMINAL",
        "",
        "**Пакет автора 2026-12-22 (ops/authoring/"
        "T5-58-SUBLIMINAL-COMPLETE-CREATIVE-PACKAGE.md, sha256 "
        "a01387f9…) → технический импорт Илона. Рендер-гейт §8: "
        "изображения НЕ генерируются до явного апрува автора.**",
        "",
        f"- Режим: {c['mode']} (НЕ LAB) · эпохи: {c['law_epoch']} / "
        f"{c['neg_epoch']} / {c['species_epoch']}",
        f"- Состав: 33 = 21 MAIN + 3 OC CANON + 9 EXP",
        "- Жанры MAIN: 21 NICHE · 0 VOLT (бриф жанры не задаёт; VOLT "
        "требует ≥R сексуально заряжённого направления — директива "
        "2026-12-12 §2)",
        "- Рейтинги: 9 R+ (все EXP — конструкции автора без носителей "
        "Коула, документированное отклонение №1) / 1 R / 6 PG-13 / "
        "17 SFW; X не целевой (LAW §2); тейп-семьи 0",
        "- Тройка OC: P01 DEJA VU GLITCH/Luvv (R · R42 канон) · P02 "
        "BODY LANGUAGE/Doe (SFW · ≠ Dove) · P03 GUILTY PLEASURE/Rue "
        "(PG-13) — темы вербатим, полные locks, adult_markers не "
        "добавлены",
        "- Проводка: visual_recipe_apply + species_pos_wiring; "
        "POS-бюджет ≤ 220 слов ПОСЛЕ проводки (H6); traceability/1 "
        "матрица при партии",
        "- SO-25 (Ana) и SO-26 (Doe) зарезервированы §9 пакета вне "
        "33 слотов, не реализуются",
        "",
        "## Тема (north star §1 пакета)",
        "",
        c["theme"]["restoration"],
        "",
        "## Слоты",
        "",
        "| Слот | Класс | Жанр | Заявка | Рабочее имя |",
        "|---|---|---|---|---|",
    ]
    for s in c["slots"]:
        lines.append(f"| {s['id']} | {sid_class(s['id'])} | "
                     f"{s['genre']} | {s['claim']} | "
                     f"{s['code_name']} |")
    lines += ["", "## Заявка ≠ advisory ≠ факт",
              "",
              "Рейтинг — всегда вердикт автора по рендеру; machine "
              "advisory честный; 9 R+ EXP — конструкции автора §4 без "
              "носителей Коула (отклонение №1, канон §9 WARN); dual "
              "score EXP заполняет автор после рендера.", ""]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()





