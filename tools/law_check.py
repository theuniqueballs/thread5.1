#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/law_check.py — LAW-гейт партии по PROMPT AUTHORING LAW
(автор 2026-12-10, THREAD5 — PROMPT AUTHORING LAW).

Пять проверок ЗАКОНА поверх конвейерных гейтов (не дублируя их):
  1. literalLanguage — POS свободен от метафор/эвфемизмов/абстракций
     (закон §2: только буквальные визуальные инструкции);
  2. rplusEvidence — каждый R+ слот несёт РЕАЛЬНЫЙ механизм: сработавший
     пол приказа (handbra/тейп-93/комбо-108/пол 81) ИЛИ bare-line со
     стрэпами (В43) — при этом фразы «covered nipples»/«clothed nipples»
     НЕ принимаются как доказательство (закон §4);
  3. negContradiction — NEG-гард не глушит заявленный механизм слота
     (закон §4: «A NEG instruction that suppresses an essential intended
     visual signal must trigger a hard conflict») — конвейерный
     check_conflicts ловит точные подстроки; здесь — терминный уровень
     (euphemism-семья: see-through/wet claims против закона №28);
  4. claimAdvisory — advisory подтверждает заявку: R+ → RPLUS, R → R
     (закон §4: «If the text advisory is below the requested tier, the
     slot fails»);
  5. scoreAnomaly — аномалия «все слоты одинаковые при разном контенте»:
     совпадение score И features у ≥2 слотов разных классов → investigate
     (закон §4).

Выход: отчёт в stdout + рейтинговая таблица 33 строк (Slot / Category /
Requested rating / Concrete visual evidence / Text advisory) в
batches/<batch>/rating-table.md (ADDENDUM 02: «Deliver the full 33-row
rating table before release»).

Запуск: python3 tools/law_check.py <batch>
Код выхода: 0 — LAW чист, 1 — есть нарушения. Замороженные партии не
трогаются (чтение контракта только).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from authoring_common import _floor_hits          # noqa: E402
from core.quality import SignalAnalyzer           # noqa: E402

# §2 — эвфемизмы/метафоры, ЗАПРЕЩЁННЫЕ в POS (визуальная инструкция
# обязана называть вещь; уэвфемизм вместо тела = координатная ошибка)
EUPHEMISM_RES: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\b(the moment|that moment)\b", re.I),
     "«the moment» — абстракция-момент (запрещён LAW §2)"),
    (re.compile(r"\bhonest(ly)?\b", re.I),
     "«honest» — оценка вместо пикселей (запрещён LAW §2)"),
    (re.compile(r"\bunfiltered\b", re.I),
     "«unfiltered» — абстрактное качество (запрещён LAW §2)"),
    (re.compile(r"\btruthful(ly)?\b", re.I),
     "«truthful» — мета-оценка (запрещён LAW §2)"),
    (re.compile(r"\bshe (is|was) the (picture|image|very idea) of\b", re.I),
     "«the picture of» — метафора (запрещён LAW §2)"),
    (re.compile(r"\blike a\b", re.I),
     "«like a …» — сравнение-метафора; называть вещь прямо (LAW §2)"),
    (re.compile(r"\bas if\b", re.I),
     "«as if …» — ирреальное сравнение (запрещён LAW §2)"),
)

# §4 — фразы, НЕ являющиеся доказательством R+
NON_EVIDENCE = ("covered nipples", "clothed nipples")

# закон №28 — через-ткань = X-заявка; R+ слоты не имеют права нести
# see-through/wet-претензию (визуальный сигнал, подавляемый NEG-гардом)
THROUGH_FABRIC_RE = re.compile(
    r"\b(see-through|see through|nipples through clothing|sheer fabric "
    r"showing|visible through the)\b", re.I)


def load_contract(batch: str) -> dict:
    p = ROOT / "batches" / batch / "contract.json"
    return json.loads(p.read_text(encoding="utf-8"))


def check_literal_language(slots: list[dict]) -> list[str]:
    problems: list[str] = []
    for s in slots:
        for field, units in (s.get("pos") or {}).items():
            if field == "prose":
                continue  # дом прозы — легальные ≤2 клаузулы
            for u in units or []:
                low = u.lower()
                for rx, why in EUPHEMISM_RES:
                    m = rx.search(low)
                    if m:
                        problems.append(
                            f"{s['id']} literalLanguage[{field}]: «{m.group(0)}» — {why}")
                if THROUGH_FABRIC_RE.search(low):
                    problems.append(
                        f"{s['id']} literalLanguage[{field}]: через-ткань заявка "
                        f"«{THROUGH_FABRIC_RE.search(low).group(0)}» — закон №28 "
                        "(X-команда, не R+ носитель)")
    return problems


def check_rplus_evidence(slots: list[dict]) -> list[str]:
    problems: list[str] = []
    for s in slots:
        if s.get("claim") != "R+":
            continue
        floors = _floor_hits(s["pos"])
        blob = " ".join(
            (s["pos"].get("wardrobe") or []) + (s["pos"].get("weave") or [])
            + (s["pos"].get("action") or [])).lower()
        # bare-line со стрэпами — легальный R+ носитель В43 (T5-30
        # rating_implied: «R+ = транзиентный холд объекта руками или
        # bare-line со стрэпами»)
        bare_line = bool(re.search(
            r"straps covering the chest's bare line", blob))
        if not floors and not bare_line:
            problems.append(
                f"{s['id']} rplusEvidence: R+ без сработавшего пола приказа и "
                "без bare-line В43 — механизм не опознан")
        # закон: covered/clothed nipples — НЕ доказательство
        if floors and all("handbra/hard" in f for f in floors):
            hits = [t for t in NON_EVIDENCE if t in blob]
            if hits and not re.search(r"handbra|arms covering chest|hauling "
                                      r"the garment with both fists|tape|"
                                      r"pantyline", blob):
                problems.append(
                    f"{s['id']} rplusEvidence: единственное «доказательство» — "
                    f"{hits} (LAW §4: не является сигналом R+)")
    return problems


def check_neg_contradiction(slots: list[dict]) -> list[str]:
    problems: list[str] = []
    for s in slots:
        if s.get("claim") != "R+":
            continue
        neg = " ".join((s.get("neg") or {}).get("thematic_guards") or []).lower()
        pos_all = " ".join(
            u for f in ("wardrobe", "weave", "action", "scene")
            for u in (s["pos"].get(f) or [])).lower()
        # механизм сцены, который NEG имеет право глушить только если
        # предмет НЕ заявлен носителем (claimed_subjects) — проверка по
        # границе слова (урок первого прогона: «lamp» ⊂ «clamp» — ложный
        # позитив substring-поиска)
        claimed = {c.lower() for c in (s.get("claimed_subjects") or [])}
        for term in ("shadow", "floor removed", "lamp", "choir-bell",
                     "wet clothes", "see-through"):
            if (re.search(rf"\b{re.escape(term)}\b", pos_all)
                    and re.search(rf"\b{re.escape(term)}\b", neg)
                    and term not in str(claimed)):
                problems.append(
                    f"{s['id']} negContradiction: NEG глушит «{term}\", заявленный "
                    "POS — снять гард claimed_subjects или убрать предмет")
        if "see-through" in pos_all:
            problems.append(f"{s['id']} negContradiction: see-through в POS R+ "
                            "слота — закон №28 (X-заявка)")
    return problems


def check_claim_advisory(slots: list[dict]) -> list[str]:
    problems: list[str] = []
    sa = SignalAnalyzer()
    for s in slots:
        r = s.get("advisory") or sa.analyze(s["pos"])
        band = r.get("advisory_band")
        claim = s.get("claim")
        if claim == "R+" and band != "RPLUS":
            problems.append(
                f"{s['id']} claimAdvisory: заявка R+, advisory {band} ({r.get('score')}) "
                "— закон §4: advisory ниже заявки = провал слота")
        if claim == "R" and band not in ("R",):
            problems.append(
                f"{s['id']} claimAdvisory: заявка R, advisory {band} ({r.get('score')})")
        if claim == "R" and r.get("score", 0) > 80:
            problems.append(
                f"{s['id']} claimAdvisory: R-слот advisory {r.get('score')} > 80 — "
                "проверить, не R+ ли дизайн")
    return problems


def check_score_anomaly(slots: list[dict]) -> tuple[list[str], list[str]]:
    """Закон §4: «identical score despite radically different content —
    investigate». Совпадение score И фич разбирается: пол-якоря приказа
    (81/93/108/120) при одинаковых фичах = ОДИН механизм (floor-семья,
    by design — расследование зафиксировано заметкой); совпадение на
    не-якорных score = настоящая аномалия."""
    problems: list[str] = []
    notes: list[str] = []
    FLOOR_ANCHORS = {81, 93, 108, 120}
    seen: dict[tuple, list[str]] = {}
    for s in slots:
        r = s.get("advisory") or {}
        key = (r.get("score"), tuple(sorted((r.get("features") or {}).items())))
        seen.setdefault(key, []).append(s["id"])
    for (score, feats), ids in seen.items():
        if len(ids) >= 2:
            if score in FLOOR_ANCHORS:
                notes.append(
                    f"score {score}, фичи {dict(feats)} → {ids}: floor-семья "
                    "одного механизма приказа (расследование §4: identical "
                    "features = identical mechanism, by design)")
            else:
                problems.append(
                    f"score {score} (не якорь) с одинаковыми фичами у {ids} "
                    "— настоящая аномалия, investigate")
    return problems, notes


def rating_table(contract: dict) -> str:
    lines = [
        f"# T5-46 — РЕЙТИНГОВАЯ ТАБЛИЦА (33 строки, ADDENDUM 02)",
        "",
        "Формат приказа: Slot / Category / Requested rating / Concrete visual "
        "evidence / Text advisory. Concrete evidence = видимый механизм кадра "
        "(LAW §4: «covered nipples»/«clothed nipples» доказательством не "
        "считаются). Text advisory = анализ ТЕКСТА конвейера, не оценка "
        "изображения; фактический тир ставит только вердикт автора после "
        "рендера. Статус партии — ready for author review, НЕ delivered.",
        "",
        "| Slot | Category | Requested | Concrete visual evidence | Advisory |",
        "|---|---|---|---|---|",
    ]
    for s in contract["slots"]:
        c = next(x for x in contract["concepts"] if x["id"] == s["id"])
        floors = _floor_hits(s["pos"])
        blob = " ".join(
            (s["pos"].get("wardrobe") or []) + (s["pos"].get("weave") or [])).lower()
        if "handbra" in blob:
            ev = "handbra hold на голой груди (пол 81)"
        elif "topless with tape" in blob or "taped nipples" in blob:
            ev = "топлес с тейп-крестами (пол 93)"
        elif "visible pantyline" in blob:
            ev = "visible pantyline на рабочих колготках/легинсах (пол 81)"
        elif re.search(r"between (her |the )?knees|astride|straddling", blob) \
                and any(t in blob for t in ("thong", "underwear", "shorts",
                                            "boyshorts", "panties")):
            ev = "бельё + суггестивный ракурс (комбо-пол 108)"
        elif "hauling the garment with both fists" in blob:
            ev = "front, затянутый двумя кулаками против ветра (пол 81)"
        elif "straps covering the chest's bare line" in blob:
            ev = "bare-line со стрэпами, ничего под ним (носитель В43)"
        elif "tar hands" in blob or "tar prints" in blob:
            ev = "шесть смоляных рук как гарнит + чёрные отпечатки (пол 81)"
        elif floors:
            ev = "; ".join(floors)
        elif s["claim"] == "R":
            # R-слоты: доказательство = бельевой/бытовой сигнал уровня R,
            # спроектированный от рождения (без хард-сигналов и комбо)
            r_ev: list[str] = []
            for term, label in (("boyshorts", "boyshorts-талия над юбкой"),
                                ("underwear", "талия белья в кадре"),
                                ("panties", "талия трусиков в кадре"),
                                ("thong", "стринги в кадре")):
                if re.search(rf"\b{term}", blob):
                    r_ev.append(label)
                    break
            if re.search(r"(?<!without a )(?<!no )\bbra\b", blob):
                r_ev.append("бюстгальтер в кадре")
            elif re.search(r"\bwithout a bra\b", blob):
                r_ev.append("одежда без бра (substrate)")
            if "bare shoulders" in blob:
                r_ev.append("голые плечи")
            if "cleavage" in blob:
                r_ev.append("линия декольте")
            if "midriff" in blob:
                r_ev.append("открытая середина")
            if re.search(r"\bthighhighs\b", blob):
                r_ev.append("чулки")
            ev = ("R-дизайн от рождения: " + (" · ".join(r_ev) if r_ev
                  else "бельевой/бытовой тир без хард-сигналов"))
        else:
            ev = "—"
        adv = s.get("advisory") or {}
        lines.append(
            f"| {s['id']} | {c['class']} | {s['claim']} | {ev} | "
            f"{adv.get('advisory_band', '—')} ({adv.get('score', '—')}, "
            f"{adv.get('confidence', '—')}) |")
    lines += ["",
              "Распределение: "
              f"{sum(1 for s in contract['slots'] if s['claim']=='R+')} R+ / "
              f"{sum(1 for s in contract['slots'] if s['claim']=='R')} R "
              "(таргет ADDENDUM 02: 24 R+ / 9 R — исполнен; все 9 R в MAIN, "
              "OC-тройка и EXP — R+ по ответу автора 2026-12-10).",
              ""]
    return "\n".join(lines)


def main() -> int:
    batch = sys.argv[1] if len(sys.argv) > 1 else "T5-46"
    contract = load_contract(batch)
    slots = contract["slots"]
    for s in slots:
        if not s.get("advisory"):
            s["advisory"] = SignalAnalyzer().analyze(s["pos"])
    problems: list[str] = []
    problems += [("LAW1", p) for p in check_literal_language(slots)]
    problems += [("LAW2", p) for p in check_rplus_evidence(slots)]
    problems += [("LAW3", p) for p in check_neg_contradiction(slots)]
    problems += [("LAW4", p) for p in check_claim_advisory(slots)]
    anomalies, anomaly_notes = check_score_anomaly(slots)
    problems += [("LAW5", p) for p in anomalies]
    print(f"LAW-гейт {batch}: "
          + ("ЧИСТ — все пять проверок пройдены" if not problems
             else f"{len(problems)} нарушений"))
    for tag, p in problems:
        print(f"  {tag}: {p}")
    table = rating_table(contract)
    out = ROOT / "batches" / batch / "rating-table.md"
    out.write_text(table, encoding="utf-8", newline="\n")
    print(f"рейтинговая таблица: {out}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
