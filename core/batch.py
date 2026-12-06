"""core/batch.py — Batch Engine V2 (II-04 H).

BRIEF → CONCEPT SHEET → CONTRACT.json → ASSEMBLY (33 POS/NEG) →
QUALITY (гейты + квитанция) → RENDER LIST → VERDICT CAPTURE.

Стандарт 33 = 21 MAIN + 3 OC_CANON + 9 EXP — свят (инвариант).
Контракт читают гейты — «гейт проверяет контракт, а не пересказ писца».
"""
from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

from . import characters as cc
from . import concepts as cn
from . import prompt as pp
from . import quality as q
from . import visual as vv

ROOT = Path(__file__).resolve().parent.parent
BATCHES = ROOT / "batches"

FIELD_TITLES = {
    "quality": "качество", "subject": "субъект", "identity": "идентичность",
    "body": "тело", "wardrobe": "одежда", "weave": "клеймо (1:1)",
    "action": "поза-действие", "scene": "сцена", "camera": "камера",
    "style": "стиль", "prose": "проза (≤2)",
}


def build(batch_id: str) -> dict:
    """Собрать партию из контракта: T5-NN.md + concepts.md + gate-report.md."""
    bdir = BATCHES / batch_id
    contract = json.loads((bdir / "contract.json").read_text(encoding="utf-8"))
    chars = cc.load_core()
    projections = json.loads(
        cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]

    # --- сборка слотов (ASSEMBLY): POS-текст из полей грамматики
    slots = []
    for s in contract["slots"]:
        pos_text = pp.assemble_pos(s["pos"])
        neg_text = s.get("neg_text") or pp.assemble_neg(
            s["neg"], claimed_subjects=s.get("claimed_subjects"))
        slot = {**s, "pos_text": pos_text, "neg_text": neg_text}
        slots.append(slot)
    contract["slots"] = slots

    # --- гейты (QUALITY)
    gates = q.lint_gates(contract, chars, projections)
    concept_problems = cn.validate_concepts(contract["concepts"])
    gates["fail"] += [f"concepts: {p}" for p in concept_problems]

    # --- сигнальный анализ (advisory, НЕ факт)
    analyzer = q.SignalAnalyzer()
    for s in contract["slots"]:
        s["advisory"] = analyzer.analyze(s["pos"])

    # --- окно ротации (28 поз/89 палитр/Y последних 3 партий)
    window = vv.rotation_window(contract["rotation_window"]["batches"])
    hits = []
    for c in contract["concepts"]:
        r = c["recipe"]
        if r.get("y_card") and r["y_card"] in window["y_cards"]:
            hits.append(f"{c['id']}: Y {r['y_card']} в окне ротации")
        if c.get("palette_id") and c["palette_id"].split("_")[0] in window["palettes"]:
            hits.append(f"{c['id']}: палитра {c['palette_id']} в окне ротации")
        if r.get("pose_ref") and r["pose_ref"] in window["poses"]:
            hits.append(f"{c['id']}: поза {r['pose_ref']} в окне ротации")
    gates["fail"] += hits

    # --- артефакты
    (bdir / "T5-42.md").write_text(render_batch_md(contract, gates), encoding="utf-8")
    (bdir / "concepts.md").write_text(cn.render_concepts_md(contract), encoding="utf-8")
    (bdir / "gate-report.md").write_text(render_gate_report(contract, gates), encoding="utf-8")
    receipt = {
        "batch": contract["batch_id"], "date": date.today().isoformat(),
        "fail": len(gates["fail"]), "warn": len(gates["warn"]),
        "sha256": hashlib.sha256(
            json.dumps(contract, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16],
        "verdict": "PASS" if not gates["fail"] else "FAIL",
    }
    (bdir / "receipt.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    return {"receipt": receipt, "gates": gates}


# ------------------------------------------------------------- T5-NN.md

def render_batch_md(con: dict, gates: dict) -> str:
    t = con["theme"]
    lines = [
        f"# THREAD 5.1 — {con['batch_id']} «{con['title'].upper()}» — БАТЧ",
        "",
        f"V2 BETA · ядро: {con['core_version']} · MODE: **{con['mode']}** · "
        f"стиль: **{con.get('target_style', '—')}** · стандарт 33 = 21 MAIN + "
        f"3 OC CANON + 9 EXP · слот-грамматика V2 (типизированные поля)",
        "",
        f"## ТЕМА: {t['name']}",
    ] + [f"- {a}" for a in t.get("axioms", [])] + [
        "", "## ANTI",
    ] + [f"- {a}" for a in t.get("anti", [])] + [
        "", f"## PROMISE: {t.get('promise', '—')}",
        "",
        "## THEME-ECHO (словарь предметов)",
        ", ".join(t.get("echo_vocabulary", [])),
        "",
        "## ТЕМА-СЛОВА (легально как предмет / никогда)",
        "- легально как предметы: " + ", ".join(t.get("theme_words", {}).get("legal_as_object", [])),
        "- никогда (IP/титул): " + ", ".join(t.get("theme_words", {}).get("never", [])),
        "",
        f"## ГИПОТЕЗА ПАРТИИ: {con.get('hypothesis', '—')}",
        "",
        f"## ОЖИДАНИЯ (фальсифицируемые): " + "; ".join(con.get("expectations", [])),
        "",
        "## СЛОТЫ (33)",
        "",
    ]
    for s in con["slots"]:
        lines += render_slot(s)
    lines += ["", "## КВИТАНЦИЯ",
              f"- FAIL: {len(gates['fail'])} · WARN: {len(gates['warn'])} "
              f"(бюджет ≤{gates['warn_budget']}) · полная глубина — gate-report.md",
              f"- advisory-полосы: " + ", ".join(
                  f"{s['id']}={s['advisory']['advisory_band']}" for s in con["slots"])[:1000],
              "- R+ VOLT — авторский интент партии, НЕ автоматическое "
              "доказательство фактического результата (II-A2)"]
    return "\n".join(lines) + "\n"


def render_slot(s: dict) -> list[str]:
    out = [
        f"### {s['id']} — {s.get('code_name', '')} "
        f"({s.get('genre', '—')} · {s.get('character_name', s.get('character_id', '?'))} · "
        f"{s.get('claim', '—')} · advisory {s['advisory']['advisory_band']}"
        f"{f" ({s['advisory']['score']})" if s.get('advisory') else ''})",
        "",
    ]
    if s.get("thesis"):
        out += [f"THESIS: «{s['thesis']}»", ""]
    if s.get("gag_stack"):
        out += ["Гэг-стек: " + " · ".join(s["gag_stack"]), ""]
    out += ["POS:", s["pos_text"], "", "NEG:", s["neg_text"], ""]
    if s.get("claimed_subjects"):
        out += [f"Носители концепции (гарды условных юнитов сняты): "
                + ", ".join(s["claimed_subjects"]), ""]
    return out


# --------------------------------------------------------- gate-report.md

def render_gate_report(con: dict, gates: dict) -> str:
    lines = [
        f"# GATE REPORT — {con['batch_id']} (V2 diet, II-08 §3.4)",
        "",
        f"FAIL: **{len(gates['fail'])}** · WARN: **{len(gates['warn'])}** "
        f"(бюджет {gates['warn_budget']}; полный список — здесь, цензуры нет)",
        "",
        "## FAIL (HARD)",
    ]
    lines += [f"- {f}" for f in gates["fail"]] or ["- пусто"]
    lines += ["", "## WARN (SOFT, гипотезы до вердикт-статистики)"]
    lines += [f"- {w}" for w in gates["warn"]] or ["- пусто"]
    dr = gates["report"]
    lines += [
        "", "## REPORT (метрики, не гейтят)",
        f"- драм-биты: {dr['distinct_beats']} — {dr['beat_counts']}",
        f"- семьи носителей: {dr['carrier_families']} — {dr['carrier_family_counts']}",
        f"- дистанции: {dr['distances']} · ракурсы: {dr['angles']} · "
        f"фрейминги: {dr['framings']}",
        f"- клетки D×A: {dr['cell_counts']}",
        f"- аффекты: {dr['affect_counts']}",
        f"- граничные попадания (анти-формульный маркер): {dr['boundary_hits']}",
        "",
        "## Якоря приказа (фикстуры, НЕ вывод движка)",
        "- X=120 (видно соски без прикрытия) · комбо=108 (бельё+поза+ракурс) · "
        "тейп=93 (топлес+тейп) — константы приказов 2026-11-26 / 2026-12-05",
        "",
        "## Заявления честности",
        "- advisory-полосы — анализ ТЕКСТА, не изображений; вердикт автора — "
        "единственный судья факта",
        "- diversity-пороги — рекомендации-гипотезы (soft) до набора "
        "вердикт-статистики (II-07 §1.5)",
    ]
    return "\n".join(lines) + "\n"
