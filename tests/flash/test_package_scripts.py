#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_package_scripts.py — package.json без мёртвых команд (§5.1).

Каждый script либо имеет существующую цель (файл/команда), либо относится к
штатным инструментовочным командам (lint/typecheck/build/start/dev). Мёртвых
целей (gates.py/taste.py/validate.py/window.py/make_oracle_vectors.ts/tests/unit
— из CORE) быть не должно: команда обязана выполняться в чистом checkout.
"""
import json
import shutil
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PKG = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))

# скрипты, чьи цели — файлы репозитория
FILE_TARGETS = {
    "flash:preflight": "tools/preflight.py",
    "flash:test:python": "tests/flash/run_py.py",
    "flash:checksums": "tools/reference_checksums.py",
    "flash:crosswalk": "tools/build_calibration_crosswalk.py",
    "flash:oc-audit": "tools/oc_audit.py",
    "flash:rating-check": "tools/rating_check.py",
    "flash:doctor": "tools/flash_doctor.py",
}
TOOLING = {"dev", "build", "start", "lint", "typecheck", "flash:test"}
FORBIDDEN_LEGACY = ["gates", "taste", "validate", "window", "test:py", "test", "oracle:vectors"]
PYTHON_ENTRYPOINTS = {"python3", "bun"}


class TestPackageScripts(unittest.TestCase):
    def test_no_legacy_dead_commands(self):
        for name in FORBIDDEN_LEGACY:
            self.assertNotIn(name, PKG["scripts"], f"мёртвая команда CORE осталась: {name}")

    def test_flash_file_targets_exist(self):
        for script, target in FILE_TARGETS.items():
            self.assertIn(script, PKG["scripts"], f"нет команды {script}")
            self.assertTrue((ROOT / target).is_file(), f"цель {script} не существует: {target}")

    def test_only_known_scripts(self):
        known = set(FILE_TARGETS) | TOOLING
        unknown = set(PKG["scripts"]) - known
        self.assertEqual(unknown, set(), f"незаявленные команды: {unknown}")

    def test_runtime_deps_count_reasonable(self):
        deps = PKG["dependencies"]
        self.assertLessEqual(len(deps), 20, f"runtime-зависимости раздулись: {len(deps)}")
        self.assertGreaterEqual(len(deps), 10)


if __name__ == "__main__":
    unittest.main()
