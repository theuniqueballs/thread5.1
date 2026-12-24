#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_reference_checksums.py — тождество immutable-файлов по байтам (§5.2)."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REG = json.loads((ROOT / "data" / "reference-checksums.json").read_text(encoding="utf-8"))


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class TestReferenceChecksums(unittest.TestCase):
    def test_registry_has_sources(self):
        self.assertGreaterEqual(len(REG["files"]), 7, "реестр контрольных сумм неполон")

    def test_all_files_byte_identical(self):
        for e in REG["files"]:
            p = ROOT / e["path"]
            self.assertTrue(p.is_file(), f"immutable-файл исчез: {e['path']}")
            self.assertEqual(sha256_file(p), e["sha256"], f"БАЙТЫ ИЗМЕНЕНЫ: {e['path']}")
            self.assertEqual(p.stat().st_size, e["bytes"], f"размер изменился: {e['path']}")

    def test_provenance_recorded(self):
        for e in REG["files"]:
            self.assertIn("origin", e, f"нет происхождения: {e['path']}")
            self.assertIn("repo", e["origin"])
            self.assertIn("branch", e["origin"])
            self.assertIn("commit", e["origin"])
            self.assertIn("algorithm", REG)
            self.assertIn("SHA-256", REG["algorithm"])

    def test_greg_references_have_commit_shas(self):
        for e in REG["files"]:
            if e["path"].startswith("reference/T5-"):
                self.assertRegex(e["origin"]["commit"], r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
