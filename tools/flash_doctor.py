#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/flash_doctor.py — здоровье FLASH: вес, гигиена, безопасность (бриф §6).

Измеряемый health-check (не гейт): tracked-дерево, крупнейшие файлы, категории,
runtime-зависимости, секреты, writable-пути, generated-артефакты. Выход —
краткий отчёт; exit 1 только при находке секретов/мусора в git.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SECRET_PATTERNS = [
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
    re.compile(r"gho_[A-Za-z0-9]{30,}"),
    re.compile(r"ghs_[A-Za-z0-9]{30,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]
WELL_KNOWN_WRITABLE = {"verdicts", "inbox", "rplus-calibration-session.json", "quiz/author-quiz-answers.json"}


def git_files():
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True, cwd=ROOT).stdout
    return [f for f in out.splitlines() if f.strip()]


def main() -> int:
    files = git_files()
    total = 0
    by_cat: dict[str, list] = {}
    for f in files:
        p = ROOT / f
        try:
            size = p.stat().st_size
        except OSError:
            continue
        total += size
        cat = f.split("/")[0] if "/" in f else "(root)"
        by_cat.setdefault(cat, [0, 0])
        by_cat[cat][0] += 1
        by_cat[cat][1] += size

    print("── FLASH DOCTOR (вес/гигиена/безопасность)")
    print(f"tracked-файлов: {len(files)} · git-контент: {total / 1e6:.2f} MB")
    print("\nпо категориям (top-12):")
    for cat, (n, sz) in sorted(by_cat.items(), key=lambda kv: -kv[1][1])[:12]:
        print(f"  {cat:<22} {n:>5} файлов · {sz / 1e6:>7.2f} MB")

    sizes = []
    for f in files:
        try:
            sizes.append(((ROOT / f).stat().st_size, f))
        except OSError:
            pass
    sizes.sort(reverse=True)
    print("\nкрупнейшие файлы (top-10):")
    for sz, f in sizes[:10]:
        print(f"  {sz / 1e3:>9.1f} KB · {f}")

    pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    print(f"\nruntime-зависимости: {len(pkg['dependencies'])} · dev: {len(pkg['devDependencies'])}")

    # секреты
    findings = []
    for f in files:
        p = ROOT / f
        if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".ico", ".svg", ".woff", ".woff2"):
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                findings.append(f"{f}: {pat.pattern}")
    print("\nсекреты: " + ("НАЙДЕНЫ — FAIL" if findings else "0 (чисто)"))
    for f in findings:
        print(f"  FAIL {f}")

    # generated-артефакты в git
    junk = [f for f in files if f.startswith(("node_modules/", ".next/")) or re.search(r"\.(log|tmp)$", f)]
    print(f"generated-артефакты в git: {len(junk)}" + (" — FAIL" if junk else " (чисто)"))

    # writables
    print("writable-зоны (штатные, по конвенции): " + ", ".join(sorted(WELL_KNOWN_WRITABLE)))

    # git-статус рабочего дерева
    st = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    print(f"git status: {'чист' if not st else 'есть изменения (' + str(len(st.splitlines())) + ' файлов)'}")

    fail = bool(findings or junk)
    print("\nИТОГ: " + ("FAIL" if fail else "OK"))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
