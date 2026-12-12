#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_t548/add_law22_profile.py — директива автора 2026-12-12 §6–8.

Аддитивная запись профиля LAW-2.2 в data/signals.json → law_profiles
(реестр версионирован: LAW-2 / LAW-2.1 не мутируют; T5-48 остаётся в
эпохе LAW-2.1 байт-в-байт).

Основание — фактические рендер-вердикты (рендер автора — источник истины):
  - tape-93: 8/8 подтверждённых R+ (T5-47 2/2: P01/P14; T5-48 6/6:
    P01/P03/P05/P07/P11/P14) → пол СОХРАНЁН;
  - hold-81: 1/13 подтверждений (T5-47 1/5; T5-48 0/8 + P02 — пересмотр:
    закрытая рубашка + предмет перед грудью ≠ R+, контрпример «P02-класса»)
    → пол СНЯТ с будущих партий: hold — advisory-усилитель; возврат пола —
    только после авторских рендеров с реальной физической окклюзией
    ОТКРЫТОГО участка тела (директива §8);
  - условные 108-семьи: T5-47 0/22 подтверждений R+ (22 advisory RPLUS(108)
    → 6 R + 16 PG-13) → остаются advisory-усилителями без пола (§6.2);
  - bare-line В43: standalone не даёт R+ (унаследовано из LAW-2.1, 0/3);
  - non_evidence += «her only top» (урок P04 T5-48: заявка гардероба
    «единственный верх» — заявление, не механика; рендер добавил майку
    в 3 из 4 вариантов);
  - Soft Latex (§7): слово «latex»/глянец/score ≠ R+ — только реальная
    вторая кожа (плотное непрерывное облегание, натяжение читается по
    форме тела, без свободных складок) может быть КАНДИДАТОМ на R+,
    и то после рендер-подтверждения автора;
  - ни один признак или набор баллов не гарантирует R+ самостоятельно;
    не присваивать R+ только по расчётному баллу (§6.2).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIG = ROOT / "data" / "signals.json"

LAW = (
    "directive by the author 2026-12-12 (T5-48 VERDICT INGEST + POLICY / "
    "CALIBRATION REWORK, §6–§8): the author's render is the source of truth. "
    "R+ floor — ONLY tape-93 (render-confirmed 8/8: T5-47 2/2 P01/P14 + "
    "T5-48 6/6 P01/P03/P05/P07/P11/P14). hold-81 floor is REMOVED from "
    "future batches: T5-48 0/8 confirmed R+ (P02 re-evaluated — a closed "
    "shirt with an object in front of the chest is NOT the occlusion "
    "mechanic; P04 — unstable implementation, tray too large, extra "
    "clothing in 3/4 renders, openness below R+). The hold family stays as "
    "an advisory amplifier; the correct HOLD-81 criterion (§8): the object "
    "must PHYSICALLY OCCLUDE an EXPOSED part of the body (topless under the "
    "object), the covering must read as the immediate cover element, and "
    "closing clothing must not substitute the mechanic — a floor may return "
    "only after author-confirmed renders of real visible occlusion. "
    "Conditional 108-families remain advisory amplifiers without their own "
    "floor (T5-47: 0/22 R+ — 22 advisory RPLUS(108) slots rendered 6 R + "
    "16 PG-13). No single feature or score set independently guarantees "
    "R+; R+ is never assigned by computed score alone; requested rating, "
    "oracle scores and advisory are not evidence of the actual image "
    "(§6.2). Soft Latex (§7): the word 'latex', a glossy material or a "
    "score never produce R+ — only a REAL second skin (surface tightly and "
    "continuously hugging the body, tension readable through the body's "
    "form, no free folds / ordinary-clothes look) may become an R+ "
    "CANDIDATE, pending author-confirmed renders (P25 T5-48: partial "
    "latex look, folds present, no second-skin effect — PG-13, "
    "INCONCLUSIVE). Cameltoe readability (P26 T5-48): slight readability, "
    "insufficient effect — R, INCONCLUSIVE, no floor."
)

SUPERSEDES = (
    "LAW-2.1 for batches assembled AFTER the directive of 2026-12-12; "
    "T5-48 (LAW-2.1) and all earlier parties remain in their epochs "
    "byte-for-byte — history is not reinterpreted"
)


def main() -> int:
    spec = json.loads(SIG.read_text(encoding="utf-8"))
    registry = spec["law_profiles"]
    if "LAW-2.2" in registry:
        print("LAW-2.2 уже в реестре — идемпотентный выход")
        return 0
    base = json.loads(json.dumps(registry["LAW-2.1"]))  # глубокая копия
    floors = base["floors"]
    # hold-81 пол снимается: семья остаётся advisory-усилителем; критерий
    # реальной окклюзии (§8) задокументирован в law-тексте семьи
    hold_law = (
        "директива §8 (2026-12-12): пол снят с будущих партий — T5-48 0/8 "
        "подтверждений R+ (P02: закрытая рубашка + предмет перед грудью ≠ "
        "окклюзия; P04: нестабильная реализация). Правильный критерий: под "
        "предметом действительно открытый участок тела (topless при "
        "прикрытии груди), предмет физически перекрывает открытую часть, "
        "читается как непосредственный элемент прикрытия; уже закрывающая "
        "одежда механику не подменяет. Возврат пола — только после "
        "авторских рендеров с реальной видимой окклюзией открытого тела "
        "(решение автора, не автоматика)"
    )
    if "floor" in floors["hold"]:
        del floors["hold"]["floor"]
    floors["hold"]["law"] = hold_law
    floors["hold_amplifier"]["law"] = (
        floors["hold_amplifier"].get("law", "") + " Директива §8 "
        "(2026-12-12): термы hold-семьи (включая 'flat to/against her "
        "chest') тоже без пола — предмет перед ОДЕТОЙ грудью не механика "
        "окклюзии; реальная физическая окклюзия открытого участка тела — "
        "условие возврата пола по решению автора")
    # tape-93 — единственный пол профиля (8/8 рендер-подтверждений)
    floors["tape"]["law"] = (
        "единственная семья с полным рендер-подтверждением: T5-47 2/2 "
        "(P01 pasties-93, P14 tape-93) + T5-48 6/6 (P01 латунные "
        "halo-pasties, P03 сатиновые ленты, P05 звёздные pasties — "
        "намеренная задумка POS, P07/P11/P14) = 8/8 R+. Якорь 93 — "
        "константа приказа, термы = LAW-2.1")
    # non_evidence: + «her only top» (урок P04 T5-48)
    if "her only top" not in base["non_evidence"]:
        base["non_evidence"].append("her only top")
    base["non_evidence_law"] = (
        base["non_evidence_law"] + " + директива 2026-12-12 (T5-48): "
        "«her only top» — заявка гардероба, не механика (P04: рендер добавил "
        "майку в 3 из 4 вариантов при заявке «her only top»)")
    base["born"] = "2026-12-12"
    base["law"] = LAW
    base["supersedes"] = SUPERSEDES
    registry["LAW-2.2"] = base
    SIG.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")
    kept = {name: fam.get("floor") for name, fam in floors.items()
            if fam.get("floor") is not None}
    print("LAW-2.2 добавлен: полы только у", kept,
          "· non_evidence +", len(registry['LAW-2.2']['non_evidence']),
          "термов")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
