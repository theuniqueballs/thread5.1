#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_oc_canon.py — канонические инварианты OC (бриф §5.3, §2.1)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


OCS = load("specs/oc-canon.json")["ocs"]
CH = {c.get("id"): c for c in load("data/characters.json")["characters"]}
SPECIES_IDS = {r.get("id") for r in load("data/species.json")["races"]}
ACTIVE = {k for k, v in OCS.items() if v.get("active") is True}


class TestOCCanon(unittest.TestCase):
    def test_32_characters(self):
        self.assertEqual(len(OCS), 32)

    def test_active_have_full_canon(self):
        required = ["name", "hair", "eyes", "skin", "body_type", "signature_marks", "anti_shield", "id", "ocid_num"]
        for name, o in OCS.items():
            if o.get("active") is not True:
                continue
            for f in required:
                self.assertIn(f, o, f"{name}: нет поля {f}")
                self.assertTrue(o.get(f), f"{name}: пустое поле {f}")

    def test_doe_not_dove(self):
        doe, dove = OCS["Doe"], OCS["Dove"]
        self.assertNotEqual(doe["hair"], dove["hair"])
        self.assertNotEqual(doe["eyes"], dove["eyes"])
        self.assertNotEqual(doe["id"], dove["id"])

    def test_no_universal_adult_woman_in_canon(self):
        for name, o in OCS.items():
            self.assertNotIn("adult woman", json.dumps(o, ensure_ascii=False).lower(), f"{name}: adult woman в каноне")

    def test_active_ocids_unique(self):
        ocids = [o["ocid_num"] for o in OCS.values() if o.get("active") is True]
        self.assertEqual(len(ocids), len(set(ocids)))

    def test_kin_race_codes_resolve(self):
        n = 0
        for cid, ch in CH.items():
            kin = (ch.get("appearance") or {}).get("kin_race")
            if kin and re.match(r"^R\d+", str(kin)):
                code = re.match(r"^(R\d+)", str(kin)).group(1)
                self.assertIn(code, SPECIES_IDS, f"{cid}: код {code} отсутствует в species.json")
                n += 1
        self.assertGreater(n, 5, "kin-персонажи не найдены — структура сломана?")

    def test_active_have_full_cards(self):
        for name, o in OCS.items():
            if o.get("active") is not True:
                continue
            self.assertIn(o["id"], CH, f"{name}: нет полной карточки в characters.json")

    def test_anti_shields_nonempty_for_active(self):
        for name, o in OCS.items():
            if o.get("active") is not True:
                continue
            self.assertTrue(o.get("anti_shield"), f"{name}: пустой anti_shield")


if __name__ == "__main__":
    unittest.main()
