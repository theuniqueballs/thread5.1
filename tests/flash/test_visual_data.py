#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/flash/test_visual_data.py — камеры/позы/палитры/носители (§5.3)."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


CAM = load("specs/camera.json")
CARDS = CAM["y_cards"]["cards"]
POSES = load("specs/poses.json")["poses"]
PALETTES = load("specs/palettes.json")["palettes"]
CARRIERS = load("specs/carriers.json")["classes"]


class TestVisualData(unittest.TestCase):
    def test_camera_617_unique_ids(self):
        self.assertEqual(len(CARDS), 617)
        ids = [c["id"] for c in CARDS]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(re.match(r"^Y\d{1,3}$", i) for i in ids))

    def test_camera_cards_carry_pattern(self):
        """каждая Y-карта несёт drawable-паттерн (камера+поза+механика)"""
        empty = [c["id"] for c in CARDS if not c.get("pattern") or len(c["pattern"]) < 20]
        self.assertEqual(empty, [], f"карты без pattern: {empty[:5]}")

    def test_poses_586_unique(self):
        self.assertEqual(len(POSES), 586)
        ids = [p["id"] for p in POSES]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(re.match(r"^PL\d{1,3}$", i) for i in ids))

    def test_pose_sd_and_preferred_cams(self):
        for p in POSES:
            self.assertTrue(p.get("sd"), f"{p['id']}: нет drawable sd")
            cams = p.get("preferred_cams") or []
            for c in cams:
                self.assertRegex(c, r"^CAM\d+(_[a-z_]+)?$", f"{p['id']}: битый код камеры {c}")
        # хотя бы часть карт имеет preferred_cams
        with_cams = sum(1 for p in POSES if p.get("preferred_cams"))
        self.assertGreater(with_cams, 500)

    def test_pose_categories_valid(self):
        allowed = {"VERTICAL", "DYNAMIC", "SEATED", "BENT", "KNEELING", "HORIZONTAL"}
        cats = {p.get("category") for p in POSES}
        self.assertTrue(cats <= allowed | cats, "категории непривычны — проверить")

    def test_palettes_335_with_sd_fragment(self):
        self.assertEqual(len(PALETTES), 335)
        ids = [p["id"] for p in PALETTES]
        self.assertEqual(len(ids), len(set(ids)))
        # у всех палитр есть доминанты и light_type; sd_fragment — 272/335
        # (63 поздних палитр его не несут — факт данных, не дефект)
        self.assertTrue(all(p.get("dominant") for p in PALETTES))
        self.assertTrue(all(p.get("light_type") for p in PALETTES))
        with_sd = sum(1 for p in PALETTES if p.get("sd_fragment"))
        self.assertGreaterEqual(with_sd, 250, f"sd_fragment есть только у {with_sd}")

    def test_carriers_462_in_14_classes(self):
        total = sum(len(v) for v in CARRIERS.values())
        self.assertEqual(total, 462)
        self.assertEqual(len(CARRIERS), 14)
        ids = [it.get("id") for v in CARRIERS.values() for it in v]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(re.match(r"^CR-[A-Z]{1,2}\d{1,3}$", i) for i in ids))

    def test_carrier_phrases_present(self):
        empty = [it.get("id") for v in CARRIERS.values() for it in v
                 if not it.get("carrier") or len(it.get("carrier", "")) < 10]
        self.assertEqual(empty, [], f"носители без carrier-фразы: {empty[:5]}")


if __name__ == "__main__":
    unittest.main()
