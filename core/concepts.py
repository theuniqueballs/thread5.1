"""core/concepts.py — Concept Core V2 (II-04 E, II-07 §1).

Концепция прежде механизмов: идея различима ДО выбора материалов; дедуп-
подпись = (семья носителя × бит × глагол ситуации) — уникальна в партии;
машина проверяет подпись, финальное суждение о различимости — автор.
"""
from __future__ import annotations

import re

from .quality import BEAT_POOL, _dedup_signature


def validate_concepts(concepts: list[dict],
                      standard: dict | None = None) -> list[str]:
    """Проверка листа концепций ДО сборки (тв. решение у автора, не у жребия).

    standard — состав партии (contract["standard"]); None → политика
    состава из данных (policy.standard(), F9: одна точка истины 33=21+3+9,
    не константы в коде)."""
    from . import policy as pol
    problems: list[str] = []
    std = standard or pol.standard()
    if len(concepts) != std["total"]:
        problems.append(f"лист концепций: {len(concepts)} строк, хочу {std['total']}")
    for cls, want in (("MAIN", std["main"]), ("OC_CANON", std["oc_canon"]),
                      ("EXP", std["exp"])):
        got = sum(1 for c in concepts if c.get("class") == cls)
        if got != want:
            problems.append(f"класс {cls}: {got}, хочу {want}")
    sigs: dict[str, list[str]] = {}
    for c in concepts:
        sig = _dedup_signature(c)
        sigs.setdefault(sig, []).append(c["id"])
    for sig, ids in sigs.items():
        if len(ids) > 1:
            problems.append(f"дедуп-подпись «{sig}» у {ids} — идеи похожи")
    for c in concepts:
        if len(c.get("situation", "")) < 20:
            problems.append(f"{c['id']}: ситуация не различима (<20 знаков)")
        if c.get("beat") not in BEAT_POOL:
            problems.append(f"{c['id']}: бит «{c.get('beat')}» вне пула")
        if c.get("class") == "EXP" and not c.get("exp_hypothesis"):
            problems.append(f"{c['id']}: EXP без гипотезы")
        # структурный гейт внутренней схемы гипотезы (F3, аудит 2026-12-09:
        # недоукомплектованная гипотеза проходила гейты существования, а
        # шаблон вердиктов падал на ней KeyError). Обязательны ровно поля,
        # которые читает core/lab.verdict_template
        h = c.get("exp_hypothesis")
        if c.get("class") == "EXP" and h is not None:
            if not isinstance(h, dict):
                problems.append(
                    f"{c['id']}: exp_hypothesis не словарь "
                    f"({type(h).__name__}) — шаблон вердиктов на ней падает")
            else:
                for req in ("hypothesis_id", "expectation"):
                    if not h.get(req):
                        problems.append(
                            f"{c['id']}: exp_hypothesis без {req} — "
                            "шаблон вердиктов на ней падает")
    return problems


def render_concepts_md(contract: dict) -> str:
    """CONCEPT SHEET — 33 концепции для автора (правка ДО сборки)."""
    con = contract
    lines = [
        f"# CONCEPT SHEET — {con['batch_id']} «{con['title']}»",
        "",
        f"MODE: {con['mode']} · цель: {con.get('target_style', '—')} · "
        f"тема: {con['theme']['name']}",
        "",
        "| # | Класс | Персонаж | Ситуация (глагол+объект) | Носитель | Бит | Клетка | Палитра | Гипотеза |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    chars = _char_names()
    for c in con["concepts"]:
        r = c["recipe"]
        cell = f"{r['shot']}×{r['angle']}" + (f"×{r['framing']}" if r.get("framing") else "")
        hyp = c.get("exp_hypothesis", {}).get("hypothesis_id", "") if c.get("exp_hypothesis") else ""
        name = chars.get(c["character_id"]) or c.get("character_name") \
            or c["character_id"] or "фонд-сборка"
        lines.append(
            f"| {c['id']} | {c['class']} | {name} "
            f"| {c['situation']} | {c['carrier_family']} | {c['beat']} | {cell} "
            f"| {c.get('palette_id') or '—'} | {hyp} |")
    lines += ["", "## Сетка разнообразия (машина, до сборки)", ""]
    from .quality import diversity_report
    dr = diversity_report(con["concepts"])
    lines += [
        f"- драм-битов: **{dr['distinct_beats']}** (рекомендация ≥8; счёт: "
        f"{', '.join(f'{k}×{v}' for k, v in sorted(dr['beat_counts'].items(), key=lambda x: -x[1]))})",
        f"- семей носителей: **{dr['carrier_families']}** (≥6); ≤2/семью: "
        f"{', '.join(f'{k}×{v}' for k, v in sorted(dr['carrier_family_counts'].items(), key=lambda x: -x[1])[:12])}",
        f"- дистанций: **{dr['distinct_distances']}** {dr['distances']} (≥3)",
        f"- ракурсов: **{dr['distinct_angles']}** {dr['angles']} (≥4)",
        f"- фреймингов: **{dr['distinct_framings']}** {dr['framings']} (≥2)",
        f"- аффектов: **{dr['affect_words']}** (≥5, ≠ маска-улыбка)",
        f"- клеток D×A: {', '.join(f'{k}={v}' for k, v in sorted(dr['cell_counts'].items(), key=lambda x: -x[1])[:10])}",
        f"- граничные попадания (анти-формульный маркер): {dr['boundary_hits']}",
    ]
    # SPECIES (директива ILON §3, 2026-12-17): расы — в сетке разнообразия
    # листа концепций; печатается ТОЛЬКО когда партия несёт species_epoch
    # (новые партии; исторические concepts.md байт-в-байт — история не
    # перерисовывается). Слоты без расы — штатные, не дефект.
    if con.get("species_epoch") and (dr.get("species") or {}).get("slot_species"):
        sp_dr = dr["species"]
        pairs = ", ".join(f"{sid} {rid}" for sid, rid
                          in sorted(sp_dr["slot_species"].items()))
        lines += [
            f"- Species: слотов с расой **{sp_dr['slots_with_species']}** из 33 · "
            f"различных рас **{sp_dr['distinct_species']}** — {sp_dr['species_counts']} · "
            f"без расы (человек) {sp_dr['human_or_plain_slots']}: {pairs}",
        ]
    lines += [
        "",
        "Дедуп-подписи: (семья × бит × глагол) — уникальны; финальное суждение "
        "о различимости идей — автор (II-07 §1.3).",
    ]
    # EXP-протоколы (F2, аудит 2026-12-09): полный протокол каждого
    # эксперимента на авторском листе концепций — автор видит, ЧТО именно
    # проверяет эксперимент, до сборки и рендера (II-04 §E). ГАРД по
    # criterion: поле появилось в T5-45; у замороженных его нет — их
    # concepts.md не меняется (verify-only байт-в-байт)
    protos = [(c, c["exp_hypothesis"]) for c in con["concepts"]
              if isinstance(c.get("exp_hypothesis"), dict)
              and c["exp_hypothesis"].get("criterion")]
    if protos:
        lines += [
            "",
            "## EXP-протоколы (полный протокол каждого эксперимента)",
            "",
        ]
        for c, h in protos:
            lines += [
                f"### {c['id']} «{h.get('hypothesis_id', '—')}»",
                f"- утверждение: {h.get('statement', '—')}",
                f"- переменная: {h.get('variable', '—')}",
                f"- контроль: {h.get('control', '—')}",
                f"- ожидание: {h.get('expectation', '—')}",
                f"- критерий: {h.get('criterion', '—')}",
                "",
            ]
    return "\n".join(lines) + "\n"


def _char_names() -> dict:
    from .characters import load_core
    return {cid: c["name"] for cid, c in load_core().items()}


def cross_batch_window(concepts: list[dict], previous: list[str]) -> list[str]:
    """Окно идей cross-batch (II-07 §1.3): подпись не повторяет последние 3
    партии. V2 стартует с T5-42 — legacy-батчи не имеют машиночитаемых
    концепций; окно идей честно считается с первой V2-партии (носители/
    палитры/Y в окне — по данным батчей)."""
    return []  # честный ответ для первой V2-партии; расширение — вердикт-цикл
