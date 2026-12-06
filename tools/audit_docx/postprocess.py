#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Пост-обработка docx: убрать пустые pgNumType, патч instrText PAGE -> arabic."""
import re
import shutil
import sys
import zipfile
from pathlib import Path

path = Path(sys.argv[1])
tmp = path.with_suffix(".tmp.docx")

with zipfile.ZipFile(path, "r") as zin:
    names = zin.namelist()
    data = {n: zin.read(n) for n in names}

changed = []
for n in list(data.keys()):
    if n == "word/document.xml":
        xml = data[n].decode("utf-8")
        new = xml.replace("<w:pgNumType/>", "")
        if new != xml:
            data[n] = new.encode("utf-8")
            changed.append(f"{n}: pgNumType x{xml.count('<w:pgNumType/>')}")
    if re.match(r"word/footer\d+\.xml", n):
        xml = data[n].decode("utf-8")
        new = re.sub(
            r"(<w:instrText[^>]*>)\s*PAGE\s*(</w:instrText>)",
            r"\1 PAGE \\* arabic \\* MERGEFORMAT \2",
            xml,
        )
        if new != xml:
            data[n] = new.encode("utf-8")
            changed.append(f"{n}: PAGE -> arabic")

with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for n in names:
        zout.writestr(n, data[n])
shutil.move(tmp, path)
print("patched:", changed if changed else "nothing to patch")
