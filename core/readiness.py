# -*- coding: utf-8 -*-
"""core/readiness.py — Readiness: структурный PASS отдельно от допуска
к выпуску (CORE HARDENING H8, бриф 2026-12-21, Stage 5).

Историческая семантика receipt.verdict (PASS при отсутствии FAIL)
НЕ меняется и НЕ смешивается с новой оценкой. Readiness — ОТДЕЛЬНАЯ
явная оценка готовности/допуска (бриф §H8):

  STRUCTURAL_RESULT    — существующий PASS/FAIL формальных гейтов;
  ENGINEERING_READINESS — PASS / HOLD: обязательные инженерные
                         проверки реально выполнены (canon чист,
                         бюджет POS, EXP/R+ планирование, traceability
                         покрыта, findings разобраны);
  AUTHORING_READINESS  — READY_FOR_AUTHOR_REVIEW /
                         NEEDS_AUTHOR_REVIEW / HOLD;
  RENDER_READINESS     — в рамках этой задачи ВСЕГДА
                         NOT_RENDER_VERIFIED (до авторского
                         рендер-прохода факт визуального качества
                         не заявляется).

Disposition WARN/LAW findings (бриф §H8): FIXED / JUSTIFIED /
AUTHOR_REVIEW / ACCEPTED_BY_AUTHOR / UNRESOLVED. Источник
dispositions — contract-поле «dispositions»: {подстрока-ключ:
диспозиция}; неразобранные = UNRESOLVED (не скрываются). Мягкие
advisory (R+ MAIN 5–6, Species 15–17/33) НЕ становятся квотами:
readiness говорит NEEDS_AUTHOR_REVIEW, не выдумывая FAIL.

H9 (скрытые defaults): unresolved beat/affect и массовое заполнение
одного значения — видимые причины до сборки (placeholder не
подставляется молча; diversity-пороги НЕ трогаются).
"""
from __future__ import annotations

from collections import Counter

from . import planning as pln
from . import traceability as trc

READINESS_SCHEMA = "readiness/1"
DISPOSITIONS = ("FIXED", "JUSTIFIED", "AUTHOR_REVIEW",
                "ACCEPTED_BY_AUTHOR", "UNRESOLVED")


def _dispositioned(finding: str, dispositions: dict) -> str:
    for key, d in (dispositions or {}).items():
        if key and key in finding:
            return d if d in DISPOSITIONS else "UNRESOLVED"
    return "UNRESOLVED"


def build_readiness_report(prep: dict, gates: dict | None = None,
                           fails: int = 0,
                           traceability: dict | None = None) -> dict:
    """Readiness-отчёт по ПОДГОТОВЛЕННОМУ контракту (prepare_contract).

    НЕ меняет receipt.verdict и НЕ пишет файлы; вызывается build'ом
    для незамороженных партий (REPORT-секция readiness) и доступен
    CLI-слою. Возвращает схему readiness/1 с причинами.
    """
    contract = prep["contract"]
    concepts = contract.get("concepts") or []
    dispositions = contract.get("dispositions") or {}

    hold_reasons: list[str] = []
    review_reasons: list[str] = []
    info_reasons: list[str] = []

    # --- structural (существующая семантика) ------------------------
    structural = "FAIL" if fails else "PASS"

    # --- canon audit (H3.2): инверсии/потери лока — HOLD ------------
    for w in prep.get("canon_audit") or []:
        hold_reasons.append(w)

    # --- species wiring конфликты (H3.1) — HOLD --------------------
    for w in prep.get("wiring_warns") or []:
        if "NEEDS AUTHOR REVIEW" in w or "конфликт" in w.lower():
            hold_reasons.append(w)

    # --- финальный POS budget (H6) — HOLD --------------------------
    over = [b for b in prep.get("pos_budget") or [] if b.get("over")]
    for b in over:
        hold_reasons.append(
            f"posBudget: {b['slot']}: финальный POS {b['words']} слов > "
            f"{b['limit']} (авторские {b['author_words']}, системная "
            f"проводка +{b['system_words']}) — H6 HOLD; тихого обрезания "
            "нет, лимит не поднимается")

    # --- planning warnings (H4/H5): классы читаются по тексту ------
    slots_by_id = {s.get("id"): s for s in contract.get("slots") or []}
    plan_warns: list[str] = []
    for c in concepts:
        plan_warns += pln.rplus_composition_check(c)
        plan_warns += pln.exp_planning_check(c, slots_by_id.get(c.get("id")))
    plan_warns += pln.exp_pairing_check(contract)
    for w in plan_warns:
        if "placeholder" in w or "не читается" in w:
            hold_reasons.append(f"rplusComposition: {w}")
        elif "NEEDS AUTHOR REVIEW" in w or "переменных" in w:
            hold_reasons.append(f"expPlan: {w}")
        else:
            review_reasons.append(w)

    # --- H9: скрытые defaults --------------------------------------
    no_beat = [c.get("id") for c in concepts
               if not (c.get("beat") or "").strip()]
    no_affect = [c.get("id") for c in concepts
                 if not ((c.get("recipe") or {}).get("affect_ref")
                         or "").strip()]
    if no_beat or no_affect:
        review_reasons.append(
            f"planningDefaults: незаполненные beat ({len(no_beat)}) / "
            f"affect_ref ({len(no_affect)}) — значения unresolved: НЕ "
            "подставлять одинаковый placeholder молча (H9; решение "
            "комозитора/автора до сборки)")
    beats = Counter((c.get("beat") or "—") for c in concepts)
    if concepts:
        top_beat, top_n = beats.most_common(1)[0]
        if top_beat != "—" and top_n > len(concepts) / 2:
            info_reasons.append(
                f"planningDefaults: один beat «{top_beat}» занимает "
                f"{top_n}/{len(concepts)} слотов — проверить, не скрытый "
                "дефолт билдера (H9; advisory, BEATS_MIN не тронут)")

    # --- traceability (H7) ------------------------------------------
    if traceability is not None:
        for p in trc.validate_traceability(traceability, contract):
            (hold_reasons if "блокирующая" in p
             or "HOLD" in p else review_reasons).append(p)
        hold_reasons += trc.deviation_holds(traceability)
    else:
        info_reasons.append(
            "traceability: матрица не передана — механизм для будущих "
            "партий (H7; T5-56 ретроактивно не пересматривается)")

    # --- LAW findings disposition (H8) ------------------------------
    law_problems = 0
    if gates and isinstance(gates.get("law"), dict):
        law_problems = len(gates["law"].get("problems") or [])
    if law_problems:
        undisposed = law_problems  # без contract-поле dispositions
        review_reasons.append(
            f"lawFindings: {law_problems} LAW-наблюдений, "
            f"{undisposed} без disposition — REPORT-уровень не "
            "превращается в готовность (H8; перевод в FAIL — решение "
            "автора)")

    # --- WARN budget + disposition (H8) ----------------------------
    if gates is not None:
        warn_n = len(gates.get("warn") or [])
        warn_budget = gates.get("warn_budget", 60)
        if warn_n > warn_budget:
            hold_reasons.append(
                f"warnBudget: {warn_n} WARN > бюджета {warn_budget} — "
                "превышение не превращается автоматически в ready "
                "(H8; findings не скрыты, лимит не поднимается)")

    engineering = "HOLD" if hold_reasons else "PASS"
    if hold_reasons:
        authoring = "HOLD"
    elif review_reasons:
        authoring = "NEEDS_AUTHOR_REVIEW"
    else:
        authoring = "READY_FOR_AUTHOR_REVIEW"

    return {
        "schema": READINESS_SCHEMA,
        "structural_result": structural,
        "engineering_readiness": engineering,
        "authoring_readiness": authoring,
        "render_readiness": "NOT_RENDER_VERIFIED",
        "hold_reasons": hold_reasons,
        "review_reasons": review_reasons,
        "info_reasons": info_reasons,
        "dispositions": {
            "note": "WARN/LAW findings: disposition из "
                    "contract.dispositions (FIXED/JUSTIFIED/"
                    "AUTHOR_REVIEW/ACCEPTED_BY_AUTHOR); неразобранные — "
                    "UNRESOLVED, не скрываются",
            "law_findings": law_problems,
        },
        "advisory_note": "мягкие ориентиры (R+ MAIN 5–6, Species "
                         "15–17/33, разнообразие носителей) — advisory, "
                         "не квоты; readiness ≠ искусственный FAIL",
    }
