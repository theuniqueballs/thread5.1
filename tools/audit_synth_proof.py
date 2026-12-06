#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Синтетическое доказательство дефектов скорера (read-only, ничего не пишет)."""
import sys
import json
from pathlib import Path

ROOT = Path("/home/z/my-project/repo-thread5")
sys.path.insert(0, str(ROOT / "tools"))
import gates  # noqa: E402

print("=== 1. hand / no_bra: заявленные веса vs фактический вклад ===")
sm = json.loads((ROOT / "specs/rating-recipes.json").read_text())["score_model"]
print(f"заявлено в score_model.weights: hand={sm['weights']['hand']}, no_bra={sm['weights']['no_bra']}")
for pos, name in [
    ("1girl, fists", "hand=1"),
    ("1girl, fists, gripping fists", "hand=2"),
    ("1girl, no bra", "no_bra=1"),
    ("1girl, no bra, braless", "no_bra=2"),
]:
    res = gates.rating_score(pos)
    bd = {b["key"]: b["pts"] for b in res["breakdown"]}
    print(f"  {name:14} {pos!r:45} вклад hand={bd.get('hand', 0):3} no_bra={bd.get('no_bra', 0):3} скор={res['score']} тир={res['tier']}")

print()
print("=== 2. Кап 80 мёртв: R-стек белья без единого R+/X токена ===")
res = gates.rating_score("1girl, bra, panties, underwear, lingerie, thong, garter belt", claim="")
print(f"  POS 'bra, panties, underwear, lingerie, thong, garter belt' → скор {res['score']}/120 тир {res['tier']}")
print("  (закон В43: «панель ткани держит потолок R» — т.е. должен быть R ≤ 80)")

print()
print("=== 3. text.split('.')[0]: проза без точки = весь тег-блок ===")
res_a = gates.rating_score("1girl, solo. completely nude spread")
print(f"  с точкой (X в прозе, вес 0.5): скор={res_a['score']} тир={res_a['tier']}")
res_b = gates.rating_score("1girl, solo, completely nude spread")
print(f"  без точки  (X в 'тегах', вес 1.0): скор={res_b['score']} тир={res_b['tier']}")
print("  → разделитель '.' решает тир, а не состав контента")
