"""core/lab.py — LAB / Feedback Core V2 (II-04 J, EXECUTION §6).

Вердикт автора — главный источник истины о конечном изображении; отрица-
тельный результат — первый класс (T5-40). Гипотезы несут протокол одной
переменной (H-23 — образец). Золотой корпус: вердикт → якорь
{claim, delivered, author_note, ph_text}.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BATCHES = ROOT / "batches"


def verdict_template(batch_id: str) -> str:
    """Место для рендер-вердиктов по каждому слоту (заполняет автор)."""
    bdir = BATCHES / batch_id
    contract = json.loads((bdir / "contract.json").read_text(encoding="utf-8"))
    # advisory-колонка считается машиной (F3, аудит 2026-12-09: раньше
    # стоял жёсткий «—» — колонка притворялась данными; SignalAnalyzer —
    # тот же анализ текста, что в gate-report: advisory не решает судьбу,
    # вердикт автора — единственный судья)
    from .quality import SignalAnalyzer, resolve_law_profile
    analyzer = SignalAnalyzer()
    # F1/F2 (аудит 2026-12-11): эпоха контракта доезжает до вердикт-шаблона
    # и разрешается через реестр law_profiles — post-LAW партия получает
    # advisory-колонку и атрибуцию своего профиля (demo D1: раньше analyze
    # звался с дефолтом legacy). До-LAW партии (без маркера, включая
    # замороженные) — legacy-путь, шаблон байт-в-байт.
    profile, post_law = resolve_law_profile(contract.get("law_epoch"))
    lines = [
        f"# VERDICTS — {batch_id} (LAB, заполняет автор)",
        "",
        "Статусы: delivered / not-delivered / better-than-claim / worse / "
        "rejected · тир: SFW / PG-13 / R / R+ / X (факт изображения, не заявка).",
        "Вердикт автора — единственный судья; advisory машины — только текст.",
        "",
        "| Слот | Персонаж | claim | advisory | Рендер (Y/N) | Вердикт тира | Заметка автора |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in contract["slots"]:
        adv = analyzer.analyze(s["pos"], post_law=post_law, profile=profile)
        adv_cell = f"{adv.get('advisory_band', '—')} ({adv.get('score', '—')})"
        lines.append(
            f"| {s['id']} | {s.get('character_name', s['character_id'])} "
            f"| {s.get('claim', '—')} | {adv_cell} |  |  |  |")
    lines += [
        "",
        "## Статус гипотез партии (после вердиктов)",
        "",
        "| Гипотеза | Ожидание | Факт | Статус (open→testing→confirmed/rejected/inconclusive) |",
        "|---|---|---|---|",
    ]
    for c in contract["concepts"]:
        h = c.get("exp_hypothesis")
        if h:
            # get-дефолты — вторая линия обороны (F3): структурный гейт
            # validate_concepts ловит недоукомплектованную гипотезу раньше,
            # шаблон больше не падает KeyError
            lines.append(f"| {h.get('hypothesis_id', '—')} "
                         f"| {h.get('expectation', '—')} |  | open |")
    lines += [
        "",
        "---",
        "",
        "Заполненный вердикт → якорь золотого корпуса {claim, delivered, "
        "author_note, ph_text} (петля T4 возрождается: любой вердикт с "
        "приговором по слоту автоматически становится якорем).",
    ]
    return "\n".join(lines) + "\n"


def write_verdict_template(batch_id: str) -> Path:
    p = BATCHES / batch_id / "verdicts.md"
    if batch_id in _FROZEN():
        raise RuntimeError(
            f"{batch_id}: вердикты заморожены (post-flight 2026-12-06) — "
            "результаты рендеров и вердикты автора не перезаписываются: "
            + _FROZEN()[batch_id])
    p.write_text(verdict_template(batch_id), encoding="utf-8")
    return p


def _FROZEN() -> dict:
    """Замороженные партии (без циклического импорта core.batch)."""
    from .batch import FROZEN
    return FROZEN


def anchor_from_verdict(slot_id: str, claim: str, delivered: bool,
                        author_note: str, ph_text: str) -> dict:
    """Якорь золотого корпуса из вердикта автора (T4-петля)."""
    return {
        "slot": slot_id,
        "claim": claim,
        "delivered": delivered,
        "author_note": author_note,
        "ph_text": ph_text,
        "schema": "t4-golden/1",
    }
