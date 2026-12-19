#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/outcome_index.py — WP-2 THREAD5.2a Phase 2: ИНДЕКС ИСХОДОВ.

Read-only индекс доказательств поверх data/calibration.json (165
render_observations — авторитет не переписывается, не выводится и не
подменяется; advisory ≠ рендер-факт).

ПРИНЦИПЫ (директива PART VII §2.5):
- оригинальные данные авторитетны; индекс — производный вид;
- отсутствующие рейтинги НЕ выводятся (actual_render_rating None →
  «нерешённый», не факт);
- текстовый advisory НЕ считается рендер-доказательством (поле
  text_advisory живёт отдельно от actual_render_rating);
- confirmed / rejected / unconfirmed / inconclusive различаются;
- ненадёжно отображаемая механика остаётся UNRESOLVED (маппинг-таблица
  честно перечисляет только достоверные соответствия канону/фундаменту).

Команды:
  summary               — сводка: объёмы, партии, срезы advisory×факт
  mechanics [--json]   — матрица механик: claimed/verified/rejected ×
                         канон/VM-маппинг
  mechanic <term>       — деталь: все наблюдения с термином (BA/SL, тир,
                         композиция, нота автора, статус)
  search <text>         — наблюдения, упоминающие текст
  exp [--json]          — статусы гипотез (confirmed/rejected/
                         inconclusive) из exp_hypothesis_status
  advisory-only         — наблюдения, где вывод — ТОЛЬКО advisory
                         (вердикта нет)
  canon-accuracy        — пересчёт precision/recall advisory-детектора
                         на полном массиве (машино-повторяемо)
  author-approved       — слоты с авторским R+ (факт): их механики
  favorites             — author_favorite слоты
  unresolved            — механики без надёжного маппинга (честный
                         список)
Выход: человекочитаемый отчёт; --json — структура для планировщика/
LAB. Код возврата 0 всегда (read-only отчётный инструмент).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAL = ROOT / "data" / "calibration.json"

# Честный маппинг «сигнал-механика записи → канон/фундамент» (директива:
# ненадёжное остаётся UNRESOLVED; таблица открыта для расширения
# автором). Согласовано с data/visual-foundation (VM-*) и canon A1–A34.
MECHANIC_MAP = {
    "tape": {"canon": "A2", "vm": ["VM-020", "VM-044"]},
    "tape/pasties-93": {"canon": "A2", "vm": ["VM-020"]},
    "pasties": {"canon": "A2", "vm": ["VM-020"]},
    "hold-81": {"canon": "A1", "vm": ["VM-021"]},
    "handbra": {"canon": "A1", "vm": ["VM-021"]},
    "harness": {"canon": "A19", "vm": ["VM-020"]},
    "stage-harness": {"canon": "A19", "vm": ["VM-020"]},
    "mesh": {"canon": "A2", "vm": ["VM-026"]},
    "mesh-узлы": {"canon": "A2", "vm": ["VM-026"]},
    "latex": {"canon": None, "vm": ["VM-028"]},
    "латекс": {"canon": None, "vm": ["VM-028"]},
    "cameltoe": {"canon": "A16", "vm": ["VM-004"]},
    "wet": {"canon": "A10", "vm": ["VM-027"]},
    "мокр": {"canon": "A10", "vm": ["VM-027"]},
    "transparent": {"canon": None, "vm": ["VM-026"]},
    "intimate_framing": {"canon": None, "vm": ["VM-044"]},
    "prone": {"canon": None, "vm": []},
    "allfours": {"canon": None, "vm": []},
    "kneeling_spread": {"canon": "A17", "vm": []},
    "garment_pull": {"canon": "A21", "vm": ["VM-019"]},
    "lingerie_geometry": {"canon": "A11", "vm": ["VM-024"]},
    "fit_anatomy": {"canon": None, "vm": ["VM-024"]},
    "hand_contact": {"canon": "A1", "vm": ["VM-021"]},
    "bare-line": {"canon": None, "vm": []},
    "слизь": {"canon": "A30", "vm": []},
    "waterline": {"canon": None, "vm": []},
    "slime": {"canon": "A30", "vm": []},
    "prone_rear": {"canon": None, "vm": []},
    "бельё": {"canon": "A11", "vm": ["VM-024"]},
    "singlescreenreflect": {"canon": None, "vm": ["VM-014"]},
    "singlebeam": {"canon": None, "vm": ["VM-031"]},
    "softlatex": {"canon": None, "vm": ["VM-028"]},
}


def _observations() -> list[dict]:
    cal = json.loads(CAL.read_text(encoding="utf-8"))
    return cal["render_observations"]


def _key(term: str) -> str:
    """Нормализация термина записи → ключ маппинга (только надёжные
    префиксы; прочее — UNRESOLVED)."""
    low = term.strip().lower()
    for k in sorted(MECHANIC_MAP, key=len, reverse=True):
        if low.startswith(k.lower()) or k.lower() in low:
            return k
    return ""


def _mapped(term: str) -> dict:
    k = _key(term)
    if not k:
        return {"canon": None, "vm": [], "resolved": False}
    m = MECHANIC_MAP[k]
    return {"canon": m["canon"], "vm": m["vm"],
            "resolved": bool(m["canon"] or m["vm"])}


def _note(obs: dict, limit: int = 110) -> str:
    n = (obs.get("author_note") or "").strip().replace("\n", " ")
    return n[:limit] + ("…" if len(n) > limit else "")


# ------------------------------------------------------------ отчёты

def summary(obs: list[dict], as_json: bool) -> dict:
    by_batch: dict[str, int] = {}
    adv_vs_fact: dict[str, int] = {}
    comp: dict[str, int] = {}
    for o in obs:
        by_batch[o["batch_id"]] = by_batch.get(o["batch_id"], 0) + 1
        adv = (o.get("text_advisory") or "?").split()[0]
        fact = o.get("actual_render_rating") or "нерешён"
        adv_vs_fact[f"{adv}→{fact}"] = adv_vs_fact.get(f"{adv}→{fact}", 0) + 1
        cs = o.get("composition_status") or "?"
        comp[cs] = comp.get(cs, 0) + 1
    fav = [f"{o['batch_id']}/{o['slot_id']}" for o in obs
           if o.get("author_favorite")]
    out = {
        "observations": len(obs),
        "batches": by_batch,
        "advisory_vs_fact": adv_vs_fact,
        "composition_status": comp,
        "author_favorites": fav,
        "resolved": sum(1 for o in obs if o.get("actual_render_rating")),
        "unresolved_ratings": sum(
            1 for o in obs if not o.get("actual_render_rating")),
        "verified_obs": sum(
            1 for o in obs if o.get("verified_visual_mechanics")),
        "rejected_obs": sum(
            1 for o in obs if o.get("rejected_or_unconfirmed_mechanics")),
        "exp_with_status": sum(1 for o in obs
                               if isinstance(o.get("exp_hypothesis_status"),
                                             dict)),
    }
    if as_json:
        return out
    print(f"НАБЛЮДЕНИЙ: {out['observations']} "
          f"(решённых {out['resolved']}, без вердикта "
          f"{out['unresolved_ratings']})")
    print(f"ПАРТИИ: {json.dumps(out['batches'], ensure_ascii=False)}")
    print(f"КОМПОЗИЦИЯ: {json.dumps(out['composition_status'])}")
    print("advisory→факт: " + json.dumps(out["advisory_vs_fact"],
                                        ensure_ascii=False, sort_keys=True))
    print(f"фавориты автора ({len(fav)}): {', '.join(fav)}")
    print(f"с verified-механиками: {out['verified_obs']} · с "
          f"rejected/unconfirmed: {out['rejected_obs']} · с EXP-статусом: "
          f"{out['exp_with_status']}")
    return out


def mechanics_matrix(obs: list[dict], as_json: bool) -> dict:
    rows: dict[str, dict] = {}
    for o in obs:
        for term in (o.get("mechanics_claimed") or []):
            name = term.strip()
            r = rows.setdefault(name, {"claimed": 0, "verified": 0,
                                       "rejected_unconfirmed": 0,
                                       "slots": [], "actual_rplus": 0})
            r["claimed"] += 1
            r["slots"].append(f"{o['batch_id']}/{o['slot_id']}")
            if o.get("actual_render_rating") == "R+":
                r["actual_rplus"] += 1
        for v in (o.get("verified_visual_mechanics") or []):
            name = str(v).split(" —")[0].split(" — ")[0].strip()
            r = rows.setdefault(name, {"claimed": 0, "verified": 0,
                                       "rejected_unconfirmed": 0,
                                       "slots": [], "actual_rplus": 0})
            r["verified"] += 1
            r["slots"].append(f"{o['batch_id']}/{o['slot_id']}")
        for v in (o.get("rejected_or_unconfirmed_mechanics") or []):
            m = re.match(r"[««\"]?([^»»\"]+?)[»»\"]?\s*[—-]", str(v))
            name = (m.group(1) if m else str(v)).strip()
            r = rows.setdefault(name, {"claimed": 0, "verified": 0,
                                       "rejected_unconfirmed": 0,
                                       "slots": [], "actual_rplus": 0})
            r["rejected_unconfirmed"] += 1
            r["slots"].append(f"{o['batch_id']}/{o['slot_id']}")
    for name, r in rows.items():
        r["mapping"] = _mapped(name)
        r["slots"] = sorted(set(r["slots"]))
    ranked = dict(sorted(
        rows.items(),
        key=lambda kv: (kv[1]["verified"] + kv[1]["claimed"],
                        kv[0]), reverse=True))
    if as_json:
        return {"mechanics": ranked,
                "resolved": sum(1 for r in rows.values()
                                if r["mapping"]["resolved"]),
                "unresolved": [n for n, r in ranked.items()
                               if not r["mapping"]["resolved"]]}
    print(f"{'механика':32} {'claimed':>8} {'verified':>9} "
          f"{'rej/unconf':>11} {'R+факт':>7}  маппинг")
    for name, r in ranked.items():
        mp = r["mapping"]
        tag = (f"A:{mp['canon']} " if mp["canon"] else "") + \
              (",".join(mp["vm"]) if mp["vm"] else "") or "UNRESOLVED"
        print(f"{name[:32]:32} {r['claimed']:>8} {r['verified']:>9} "
              f"{r['rejected_unconfirmed']:>11} {r['actual_rplus']:>7}  "
              f"{tag}")
    return {"mechanics": ranked}


def mechanic_detail(obs: list[dict], term: str) -> None:
    hits = []
    for o in obs:
        blob = " ".join(
            (o.get("mechanics_claimed") or [])
            + [str(x) for x in (o.get("verified_visual_mechanics") or [])]
            + [str(x) for x in (o.get("rejected_or_unconfirmed_mechanics")
                                or [])])
        if term.lower() in blob.lower():
            hits.append(o)
    if not hits:
        print(f"«{term}» — не найдено в 165 наблюдениях")
        return
    mp = _mapped(term)
    print(f"МЕХАНИКА «{term}» — наблюдений: {len(hits)}; маппинг: "
          f"{mp['canon'] or '—'} / {', '.join(mp['vm']) or '—'} "
          f"{'(UNRESOLVED)' if not mp['resolved'] else ''}")
    for o in hits:
        print(f"  {o['batch_id']}/{o['slot_id']} · request "
              f"{o.get('requested_rating')} · advisory "
              f"{o.get('text_advisory')} · ФАКТ "
              f"{o.get('actual_render_rating') or 'нерешён'} · comp "
              f"{o.get('composition_status')}"
              + (" · FAV" if o.get("author_favorite") else ""))
        for v in (o.get("verified_visual_mechanics") or []):
            print(f"      ✓ {str(v)[:120]}")
        for v in (o.get("rejected_or_unconfirmed_mechanics") or []):
            print(f"      ✗ {str(v)[:120]}")
        if o.get("author_note"):
            print(f"      автор: {_note(o)}")


def search(obs: list[dict], text: str) -> None:
    low = text.lower()
    found = 0
    for o in obs:
        blob = json.dumps(o, ensure_ascii=False).lower()
        if low in blob:
            found += 1
            print(f"  {o['batch_id']}/{o['slot_id']} · request "
                  f"{o.get('requested_rating')} · ФАКТ "
                  f"{o.get('actual_render_rating') or 'нерешён'} · "
                  f"{_note(o)}")
    print(f"«{text}» — {found} наблюдений")


def exp_status(obs: list[dict], as_json: bool) -> dict:
    rows = []
    for o in obs:
        h = o.get("exp_hypothesis_status")
        if isinstance(h, dict):
            rows.append({
                "slot": f"{o['batch_id']}/{o['slot_id']}",
                "hypothesis_id": h.get("hypothesis_id"),
                "status": h.get("status"),
                "actual_rating": o.get("actual_render_rating"),
                "observation": (h.get("observation") or "")[:160],
            })
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    if as_json:
        return {"exp": rows, "counts": counts}
    print(f"EXP-статусы: {json.dumps(counts)}")
    for r in rows:
        print(f"  {r['hypothesis_id']:28} {r['status']:13} "
              f"{r['slot']:12} тир {r['actual_rating'] or '—'}")
    return {"exp": rows, "counts": counts}


def advisory_only(obs: list[dict]) -> None:
    rows = [o for o in obs if not o.get("actual_render_rating")]
    print(f"ТОЛЬКО advisory (вердикта нет — не факт): {len(rows)}")
    for o in rows:
        print(f"  {o['batch_id']}/{o['slot_id']} · request "
              f"{o.get('requested_rating')} · advisory "
              f"{o.get('text_advisory')} · comp "
              f"{o.get('composition_status')} · {_note(o, 80)}")


def canon_accuracy(obs: list[dict], as_json: bool = False) -> dict:
    """Пересчёт точности advisory-детектора по ХРАНИМЫМ полям (машинно-
    повторяемо, эпоха-честно).

    ВАЖНО (принцип WP-2 «advisory ≠ рендер-факт» и «не выводить
    отсутствующее»): историческая цифра 94.4%/97.1% (аудит
    2026-12-15) — ретроспективный пересчёт LAW-2.2 по фактическому
    POS-корпусу ТЩ НОЧИ, а НЕ вывод из хранимого поля text_advisory:
    T5-47 — эпоха LAW-2 (33 advisory-RPLUS, precision 9% закрыта как
    история), T5-48 — LAW-2.1 (известные FP ×7), T5-49/50/52 — LAW-2.2.
    Смешивать эпохи в одну цифру — методологическая ошибка; индекс
    считает per-batch по хранимым полям и НЕ выдаёт смешанную метрику
    за новую."""
    resolved = [o for o in obs if o.get("actual_render_rating")]
    per_batch = {}
    for o in resolved:
        b = o["batch_id"]
        r = per_batch.setdefault(b, {"resolved": 0, "adv_rplus": 0,
                                    "tp": 0, "fact_rplus": 0,
                                    "fp_slots": [], "missed_slots": []})
        r["resolved"] += 1
        adv = (o.get("text_advisory") or "").upper().startswith(
            ("RPLUS", "R+"))
        if o["actual_render_rating"] == "R+":
            r["fact_rplus"] += 1
            if not adv:
                r["missed_slots"].append(f"{o['batch_id']}/{o['slot_id']}")
        if adv:
            r["adv_rplus"] += 1
            if o["actual_render_rating"] == "R+":
                r["tp"] += 1
            else:
                r["fp_slots"].append(f"{o['batch_id']}/{o['slot_id']}")
    for b, r in per_batch.items():
        r["precision"] = (round(r["tp"] / r["adv_rplus"], 4)
                          if r["adv_rplus"] else None)
        r["recall"] = (round(r["tp"] / r["fact_rplus"], 4)
                       if r["fact_rplus"] else None)
    total_rplus = sum(r["fact_rplus"] for r in per_batch.values())
    total_tp = sum(r["tp"] for r in per_batch.values())
    out = {
        "per_batch": per_batch,
        "overall_recall_stored_advisory": (
            round(total_tp / total_rplus, 4) if total_rplus else None),
        "formula": "per-batch precision = TP/(хранимое advisory RPLUS ∩ "
                   "решённые) — эпохи LAW-2/2.1/2.2 НЕ смешиваются",
        "note": "хранимое text_advisory — advisory СВОЕЙ эпохи: T5-47 "
                "(LAW-2) и T5-48 (LAW-2.1) несут исторические advisory с "
                "известными FP — это не дефект детектора LAW-2.2, а "
                "слои истории. Ретроспективная метрика 94.4%/97.1% "
                "(аудит 2026-12-15, 132 факта) считалась пересчётом "
                "LAW-2.2 по POS-корпусу (SignalAnalyzer), не хранимым "
                "полем — воспроизводится отдельным прогоном аудита, не "
                "индексом. Директива WP-2: индекс не подменяет вердикты "
                "и не выдаёт смешанную метрику за новую.",
        "verdicts_never_rewritten": True,
    }
    if as_json:
        return out
    print("PER-BATCH (по ХРАНИМЫМ advisory):")
    for b, r in per_batch.items():
        print(f"  {b}: решённых {r['resolved']} · advisory RPLUS "
              f"{r['adv_rplus']} · TP {r['tp']} · precision "
              f"{r['precision']} · recall {r['recall']}")
    print(f"overall recall (по хранимым): "
          f"{out['overall_recall_stored_advisory']} · фактических R+ "
          f"всего {total_rplus}")
    print(out["note"])
    return out


def author_approved(obs: list[dict]) -> None:
    rows = [o for o in obs if o.get("actual_render_rating") == "R+"]
    print(f"АВТОРСКИЙ R+ (факт): {len(rows)} слотов")
    for o in rows:
        mechs = ", ".join((o.get("mechanics_claimed") or [])[:3])
        print(f"  {o['batch_id']}/{o['slot_id']} · заявлено: {mechs}"
              + (" · FAV" if o.get("author_favorite") else "")
              + f" · comp {o.get('composition_status')}")


def favorites(obs: list[dict]) -> None:
    for o in obs:
        if o.get("author_favorite"):
            print(f"  {o['batch_id']}/{o['slot_id']} · "
                  f"{o.get('actual_render_rating')} · {_note(o)}")


def unresolved(obs: list[dict]) -> None:
    matrix = mechanics_matrix(obs, as_json=True)
    unres = matrix["unresolved"]
    print(f"UNRESOLVED-механики (маппинг ненадёжен — не фальсифицируем): "
          f"{len(unres)}")
    for name in unres:
        print(f"  - {name}")


def lab_export(obs: list[dict]) -> dict:
    """WP-7: датасет Evidence-раздела R+ LAB (read-only производный вид).

    Пишет data/rplus-calibration/evidence-index.json (симлинкается в
    runtime тем же каталогом): сводка + матрица механик + EXP-статусы +
    per-batch точность + фундамент-дайджест (механики/маршруты/гипотезы).
    Источник вердиктов НЕ меняется; файл пересобирается этой командой
    (идемпотентно).
    """
    matrix = mechanics_matrix(obs, as_json=True)
    foundation = {}
    try:
        sys.path.insert(0, str(ROOT / "tools" / "visual_foundation_data"))
        from dimensions import DIMENSIONS
        from mechanics import MECHANICS_A
        from mechanics2 import MECHANICS_B
        from routes_hypotheses import ROUTES, HYPOTHESES
        foundation = {
            "dimensions": [d["id"] for d in DIMENSIONS],
            "mechanics": [
                {"id": m["id"], "name": m["name"], "dimensions":
                 m["dimensions"], "principle": m["principle"],
                 "visual_effect": m["visual_effect"], "mech_group":
                 m.get("mech_group") or None, "prompt_language":
                 m.get("prompt_language") or [], "status": m["status"],
                 "confidence": m["confidence"]}
                for m in MECHANICS_A + MECHANICS_B],
            "routes": [{"id": r["id"], "name": r["name"],
                        "intended_outcome": r["intended_outcome"],
                        "required_mechanics": r["required_mechanics"],
                        "known_failures": r["known_failures"],
                        "evidence_status": r["evidence_status"]}
                       for r in ROUTES],
            "hypotheses": [{"id": h["id"], "title": h["title"],
                            "status": h["status"]}
                           for h in HYPOTHESES],
        }
    except ImportError:
        foundation = {"note": "модули фундамента недоступны — только "
                             "outcome-часть"}
    payload = {
        "schema": "rplus-evidence-index/1",
        "born": "2026-12-19",
        "source": f"data/calibration.json ({len(obs)} render_"
                  f"observations; WP-2 tools/outcome_index.py) + "
                  f"data/visual-foundation",
        "principles": [
            "авторские вердикты — авторитет; индекс не переписывает и не "
            "выводит рейтинги",
            "advisory ≠ рендер-факт (text_advisory живёт отдельно от "
            "actual_render_rating)",
            "confirmed/rejected/unconfirmed/inconclusive различаются",
            "UNRESOLVED-механики остаются без маппинга (не "
            "фальсифицируются)",
        ],
        "summary": summary(obs, as_json=True),
        "mechanics": matrix["mechanics"],
        "unresolved": matrix["unresolved"],
        "exp": exp_status(obs, as_json=True),
        "canon_accuracy": canon_accuracy(obs, as_json=True),
        "foundation": foundation,
    }
    out_path = ROOT / "data" / "rplus-calibration" / "evidence-index.json"
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print(f"OK: {out_path} "
          f"(механик-строк: {len(matrix['mechanics'])}; "
          f"UNRESOLVED: {len(matrix['unresolved'])})")
    return payload


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if a != "--json"]
    as_json = "--json" in argv
    obs = _observations()
    cmd = args[0] if args else "summary"
    if cmd == "summary":
        data = summary(obs, as_json)
    elif cmd == "mechanics":
        data = mechanics_matrix(obs, as_json)
    elif cmd == "mechanic" and len(args) > 1:
        mechanic_detail(obs, " ".join(args[1:]))
        return 0
    elif cmd == "search" and len(args) > 1:
        search(obs, " ".join(args[1:]))
        return 0
    elif cmd == "exp":
        data = exp_status(obs, as_json)
    elif cmd == "advisory-only":
        advisory_only(obs)
        return 0
    elif cmd == "canon-accuracy":
        data = canon_accuracy(obs, as_json)
    elif cmd == "author-approved":
        author_approved(obs)
        return 0
    elif cmd == "favorites":
        favorites(obs)
        return 0
    elif cmd == "unresolved":
        unresolved(obs)
        return 0
    elif cmd == "lab-export":
        lab_export(obs)
        return 0
    else:
        print(__doc__)
        return 0
    if as_json:
        print(json.dumps(data, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
