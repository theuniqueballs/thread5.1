#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/reference_checksums.py — реестр хешей immutable source-файлов FLASH.

Бриф REFINE §5.2: проверка тождества содержимого по РЕАЛЬНЫМ байтам (SHA-256),
а не по наличию SHA-строк в документации. Для каждого файла фиксируется
происхождение (repo/branch/commit/path). Тест tests/flash падает при изменении
любого байта. Генерация: python3 tools/reference_checksums.py [--check].
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "reference-checksums.json"

# path → provenance
FILES = {
    "reference/T5-59-PAPER-PLANES.md": {
        "origin": {
            "repo": "theuniqueballs/thread5",
            "branch": "flash/T5-59-paper-planes",
            "commit": "728835279f4b1db14f12eae50253f1e15719e5ed",
            "path": "T5-59-PAPER-PLANES.md",
        },
        "policy": "оригинал Грега, байт-в-байт, не редактируется (LAWS §7)",
    },
    "reference/T5-60-WILD-CARD.md": {
        "origin": {
            "repo": "theuniqueballs/thread5",
            "branch": "flash/T5-60-wild-card",
            "commit": "28899c1540acf59ae029eefc274d49cbb746c569",
            "path": "T5-60-WILD-CARD.md",
        },
        "policy": "оригинал Грега, байт-в-байт, не редактируется (LAWS §7)",
    },
    "reference/T5-59-FLASH-NOTE.md": {
        "origin": {
            "repo": "theuniqueballs/thread5",
            "branch": "flash/T5-59-paper-planes",
            "commit": "728835279f4b1db14f12eae50253f1e15719e5ed",
            "path": "T5-59-FLASH-NOTE.md",
        },
        "policy": "сопроводительная записка автора о партии, не редактируется",
    },
    "rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md": {
        "origin": {
            "repo": "theuniqueballs/thread5.1",
            "branch": "v2-beta",
            "commit": "60cbfa33b091a4a8be0a1ff37909a76dcb655160",
            "path": "THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md",
        },
        "policy": "оригинал Calibration Lab v0.2, загружен автором (Add files via upload, 2026-12-24), не редактируется",
    },
    "rplus-calibration/source/RPLUS-author-calibration-decisions-2026-12-13.md": {
        "origin": {
            "repo": "theuniqueballs/thread5.1",
            "branch": "v2-beta",
            "commit": "зафиксирован в rplus-calibration/author-delta-2026-12-13.json (source_file)",
            "path": "data/rplus-calibration/source/RPLUS-author-calibration-decisions-2026-12-13.md",
        },
        "policy": "авторские уточнения калибровки, не редактируется",
    },
    "batches/T5-59.md": {
        "origin": {
            "repo": "theuniqueballs/thread5",
            "branch": "flash/T5-59-paper-planes",
            "commit": "728835279f4b1db14f12eae50253f1e15719e5ed",
            "path": "T5-59-PAPER-PLANES.md (POS/NEG вербатим; мета нормализована под парсер)",
        },
        "policy": "UI-упаковка: POS/NEG дословные из оригинала — тоже под защитой байт",
    },
    "batches/T5-60.md": {
        "origin": {
            "repo": "theuniqueballs/thread5",
            "branch": "flash/T5-60-wild-card",
            "commit": "28899c1540acf59ae029eefc274d49cbb746c569",
            "path": "T5-60-WILD-CARD.md (POS/NEG вербатим; мета нормализована под парсер)",
        },
        "policy": "UI-упаковка: POS/NEG дословные из оригинала — тоже под защитой байт",
    },
}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_blob(p: Path) -> str:
    r = subprocess.run(["git", "hash-object", str(p)], capture_output=True, text=True, check=True)
    return r.stdout.strip()


def build() -> dict:
    entries = []
    for rel, meta in FILES.items():
        p = ROOT / rel
        if not p.is_file():
            print(f"WARN: {rel} отсутствует — пропущен", file=sys.stderr)
            continue
        entries.append({
            "path": rel,
            "sha256": sha256_file(p),
            "git_blob_sha1": git_blob(p),
            "bytes": p.stat().st_size,
            **meta,
        })
    return {
        "schema": "flash-reference-checksums/1",
        "algorithm": "SHA-256 (содержимое файла) + git blob SHA-1 (для сверки с git-объектами); происхождение — repo/branch/commit/path источника",
        "generated": "2026-12-25",
        "files": entries,
    }


def check() -> int:
    reg = json.loads(OUT.read_text(encoding="utf-8"))
    bad = []
    for e in reg["files"]:
        p = ROOT / e["path"]
        if not p.is_file():
            bad.append(f"{e['path']}: файл отсутствует")
            continue
        actual = sha256_file(p)
        if actual != e["sha256"]:
            bad.append(f"{e['path']}: SHA-256 не совпал (байты изменены)")
    if bad:
        for b in bad:
            print(f"FAIL {b}")
        return 1
    print(f"checksum OK: {len(reg['files'])} immutable-файлов байт-в-байт")
    return 0


def main(argv):
    if argv and argv[0] == "--check":
        return check()
    reg = build()
    OUT.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"записан {OUT}: {len(reg['files'])} файлов")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
