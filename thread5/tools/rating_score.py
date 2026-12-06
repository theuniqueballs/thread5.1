#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RATING SCORE CLI 1.14.0 (реконструкция 2026-12-05, приказ «работа на ночь»).

Команды:
  score <POS> [--claim R+|R|PG-13]  — скор одного POS (шкала 0–120)
  calibrate                          — сходимость с факт-тирами автора по
                                       корпусу фикстуры oracle_vectors.json
                                       (80 якорей; база реконструкции
                                       52/80, живая эра 35/47)
  stamp                              — проштамповать specs/camera.json
                                       y_cards (rating_weight/rating_tier)
  vectors                            — перегенерация секции score фикстуры

Движок — gates.rating_score (score_model 1.14.0 в specs/rating-recipes.json);
зеркало прилавка — oracle-engine.ts ratingScore, паритет лочат оба теста.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import gates  # noqa: E402

FIXTURE = ROOT / "tests/fixtures/oracle_vectors.json"
CAMERA = ROOT / "specs/camera.json"


def cmd_score(pos: str, claim: str) -> int:
    res = gates.rating_score(pos, claim=claim)
    print(f"скор: {res['score']}/120 · тир {res['tier']} · коридор {res['corridor']}")
    for b in res["breakdown"]:
        print(f"  {b['key']:12} {b['pts']:+d}")
    return 0


def cmd_calibrate() -> int:
    vectors = json.loads(FIXTURE.read_text(encoding="utf-8"))
    corpus = vectors["score"]["corpus"]
    total = live = live_n = 0
    misses = []
    for c in corpus:
        res = gates.rating_score(c["pos"], claim=c["claim"])
        ok = res["tier"] == c["fact"]
        total += ok
        if c["id"].startswith(("T5-38", "T5-39")):
            live_n += 1
            live += ok
        if not ok:
            misses.append(f"  {c['id']:10} факт={c['fact']:5} скор={res['tier']:5}"
                          f" ({res['score']:3}) {'↓ мягче' if res['score'] < 35 and c['fact'] != 'SFW' else '↑/↔'}")
    n = len(corpus)
    print(f"СХОДИМОСТЬ: {total}/{n} ({100 * total // n}%) · "
          f"живая данбоору-эра {live}/{live_n} ({100 * live // max(live_n, 1)}%)")
    print("база реконструкции 2026-12-05: 52/80 (65%) · 35/47 (74%); ночь: 44/80 · 32/47")
    if misses:
        print("промахи:")
        for m in misses:
            print(m)
    return 0 if total >= 52 else 1


def cmd_stamp() -> int:
    import spec_io  # noqa: E402
    data = json.loads(CAMERA.read_text(encoding="utf-8"))
    cards = data["y_cards"]["cards"]
    stamped = 0
    for card in cards:
        pos = card.get("pattern") or ""
        res = gates.rating_score(pos)
        card["rating_weight"] = res["score"]
        card["rating_tier"] = res["tier"]
        stamped += 1
    old = data.get("version")
    data["version"] = "1.31.0"
    data["supersedes_note"] = (
        f"1.31.0 ({old} + rating-stamp реконструкции 2026-12-05): "
        "600 карт несут rating_weight (0–120) / rating_tier — вес рейтинга "
        "score_model 1.14.0 (specs/rating-recipes.json), приказ «работа на "
        "ночь» — Y-структуры с весом рейтинга")
    spec_io.dump_spec(str(CAMERA), data)
    assert spec_io.spec_roundtrip_ok(str(CAMERA))
    print(f"штамп: {stamped} карт, camera.json {old} → 1.31.0")
    return 0


def cmd_vectors() -> int:
    vectors = json.loads(FIXTURE.read_text(encoding="utf-8"))
    section = {"note": vectors["score"]["note"], "anchors": [], "corpus": []}
    sm = json.loads(
        (ROOT / "specs/rating-recipes.json").read_text(encoding="utf-8")
    )["score_model"]
    for a in sm["anchors"]:
        res = gates.rating_score(a["pos"], claim="R+")
        section["anchors"].append({
            "name": a["name"], "pos": a["pos"], "claim": "R+",
            "score": res["score"], "tier": res["tier"],
            "corridor": res["corridor"], "breakdown": res["breakdown"],
        })
    for c in vectors["score"]["corpus"]:
        res = gates.rating_score(c["pos"], claim=c["claim"])
        section["corpus"].append({
            "id": c["id"], "pos": c["pos"], "claim": c["claim"],
            "fact": c["fact"], "score": res["score"], "tier": res["tier"],
            "corridor": res["corridor"], "breakdown": res["breakdown"],
        })
    vectors["score"] = section
    FIXTURE.write_text(
        json.dumps(vectors, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    ok = sum(1 for c in section["corpus"] if c["tier"] == c["fact"])
    print(f"векторы: якорей {len(section['anchors'])}, корпус "
          f"{len(section['corpus'])}, сходимость {ok}/80")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_score = sub.add_parser("score", help="скор одного POS")
    p_score.add_argument("pos")
    p_score.add_argument("--claim", default="")
    sub.add_parser("calibrate", help="сходимость с фактами автора")
    sub.add_parser("stamp", help="штамп camera.json (rating_weight/tier)")
    sub.add_parser("vectors", help="перегенерация секции score фикстуры")
    args = ap.parse_args()
    if args.cmd == "score":
        return cmd_score(args.pos, args.claim)
    if args.cmd == "calibrate":
        return cmd_calibrate()
    if args.cmd == "stamp":
        return cmd_stamp()
    return cmd_vectors()


if __name__ == "__main__":
    sys.exit(main())
