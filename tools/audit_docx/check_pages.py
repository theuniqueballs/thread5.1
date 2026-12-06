#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Пиксельная проверка страниц: пустые/бланковые, доля не-белого."""
from pathlib import Path
from PIL import Image

pages = sorted(Path("/tmp/render").glob("page-*.jpg"))
print(f"страниц: {len(pages)}")
bad = []
for p in pages:
    img = Image.open(p).convert("L")
    w, h = img.size
    px = list(img.getdata())
    nonwhite = sum(1 for v in px if v < 245) / len(px)
    dark = sum(1 for v in px if v < 100) / len(px)
    flag = ""
    if nonwhite < 0.005:
        flag = "ПУСТАЯ?"
        bad.append((p.name, nonwhite, "blank"))
    print(f"{p.name}: nonwhite={nonwhite:.3f} dark={dark:.3f} {flag}")
if bad:
    print("ПРОБЛЕМНЫЕ:", bad)
else:
    print("пустых страниц нет")
