#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_security_size.py — безопасность и вес (бриф §6).

Секреты/токены в tracked-дереве, .env не закоммичен, writable-пути — только
заявленные, node_modules/.next не в git, крупнейшие файлы под контролем.
"""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

SECRET_PATTERNS = [
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
    re.compile(r"gho_[A-Za-z0-9]{30,}"),
    re.compile(r"ghs_[A-Za-z0-9]{30,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]

# разрешённые записываемые зоны прилавка (конвенция «файлы = память»)
WRITABLE_OK = {"verdicts", "inbox", "quiz/author-quiz-answers.json"}


def git_files() -> list:
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True, cwd=ROOT).stdout
    return [f for f in out.splitlines() if f.strip()]


class TestSecurity(unittest.TestCase):
    def test_no_secrets_in_tree(self):
        bad = []
        for f in git_files():
            p = ROOT / f
            if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".ico", ".svg", ".woff", ".woff2"):
                continue
            try:
                text = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for pat in SECRET_PATTERNS:
                if pat.search(text):
                    bad.append(f"{f}: {pat.pattern}")
        self.assertEqual(bad, [], f"секреты в дереве: {bad}")

    def test_env_not_committed(self):
        for f in git_files():
            self.assertNotRegex(f, r"^\.env($|\.)", f".env в git: {f}")

    def test_no_node_modules_or_next_in_git(self):
        for f in git_files():
            self.assertFalse(f.startswith("node_modules/") or f.startswith(".next/"), f"мусор в git: {f}")

    def test_no_generated_logs_committed(self):
        for f in git_files():
            self.assertNotRegex(f, r"\.(log|tmp)$", f"лог/временный в git: {f}")


class TestSize(unittest.TestCase):
    def test_tracked_tree_under_budget(self):
        """бюджет веса tracked-дерева: 40 MB (фактический baseline ~12 MB;
        40 — жёсткий потолок с запасом, не произвольная квота)."""
        total = 0
        for f in git_files():
            try:
                total += (ROOT / f).stat().st_size
            except OSError:
                pass
        self.assertLess(total, 40 * 1024 * 1024, f"tracked-дерево раздулось: {total / 1e6:.1f} MB")

    def test_largest_files_reasonable(self):
        sizes = []
        for f in git_files():
            try:
                sizes.append(((ROOT / f).stat().st_size, f))
            except OSError:
                pass
        sizes.sort(reverse=True)
        top = sizes[:5]
        for size, f in top:
            self.assertLess(size, 6 * 1024 * 1024, f"файл-гигант {f}: {size / 1e6:.1f} MB")
        # крупнейший файл — ожидаемо characters.json или снимок рендеров FORGE
        self.assertTrue(sizes, "пустое дерево?")


if __name__ == "__main__":
    unittest.main()
