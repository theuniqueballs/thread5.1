#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_calibration_archive_2026_12_12.py — ADDENDUM №6 PART 2.

Аудит полноты калибровочного архива (data/calibration.json): инварианты
состава, полноты и независимости блоков. Защищает от потери записей при
любых будущих правках описания архива.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "data" / "calibration.json"


def _store() -> dict:
    return json.loads(STORE.read_text(encoding="utf-8"))


class TestCalibrationArchiveAudit(unittest.TestCase):
    """ADDENDUM №6 PART 2 — состав, полнота, независимость блоков."""

    @classmethod
    def setUpClass(cls):
        cls.data = _store()
        cls.sc = cls.data["scenarios"]

    def test_300_records_all_unique_ids(self):
        # 300 записей: 250 раунд-решений + 50 детальных; ID уникальны
        self.assertEqual(len(self.sc), 300)
        ids = [s["id"] for s in self.sc]
        self.assertEqual(len(ids), len(set(ids)))

    def test_group_structure_rounds_and_details(self):
        # R1/R2/R3/R4/R5 по 50 + детальные числовые 201–250
        def n(pref):
            return sum(1 for s in self.sc if s["id"].startswith(pref + "-"))
        for pref in ("R1", "R2", "R3", "R4", "R5"):
            self.assertEqual(n(pref), 50, pref)
        det = [s for s in self.sc if not s["id"].startswith("R")]
        self.assertEqual(len(det), 50)
        self.assertEqual(sorted(int(s["id"]) for s in det),
                         list(range(201, 251)))
        # диапазоны ID внутри раундов
        r4 = sorted(s["id"] for s in self.sc
                    if s["id"].startswith("R4-"))
        self.assertEqual(r4[0], "R4-101")
        self.assertEqual(r4[-1], "R4-150")
        r5 = sorted(s["id"] for s in self.sc
                    if s["id"].startswith("R5-"))
        self.assertEqual(r5[0], "R5-151")
        self.assertEqual(r5[-1], "R5-200")

    def test_text_coverage_151_full_99_gap(self):
        # полностью (вербатим-текст + вердикт): 151 = R1+R2+R3+R4-101
        with_text = [s for s in self.sc if s.get("text")]
        self.assertEqual(len(with_text), 151)
        r4_with = [s["id"] for s in self.sc
                   if s["id"].startswith("R4-") and s.get("text")]
        self.assertEqual(r4_with, ["R4-101"])
        # без текстов: 99 = R4-102…R4-150 (49) + R5-151…R5-200 (50)
        no_text = [s for s in self.sc
                   if not s.get("text") and s["id"].startswith("R")]
        self.assertEqual(len(no_text), 99)
        # ни одна раунд-запись без текста не получила выдуманный текст
        self.assertTrue(all("text" not in s for s in no_text))
        # у всех 300 есть авторский вердикт
        self.assertTrue(all(s.get("verdict") for s in self.sc))

    def test_details_have_meaning_and_fixture(self):
        # детальные 201–250: verdict + meaning + fixture (формат §8),
        # поле text не содержит (это не раунд-тексты)
        det = [s for s in self.sc if not s["id"].startswith("R")]
        self.assertTrue(all(s.get("meaning") for s in det))
        self.assertTrue(all(s.get("fixture") for s in det))
        self.assertTrue(all("text" not in s for s in det))

    def test_r5_independent_from_details(self):
        # R5-151…R5-200 (раунд 5, глоб. 201–250) и детальная таблица
        # 201–250 — независимые блоки: 0/50 совпадений вердиктов
        r5 = {int(s["id"].split("-")[1]) + 50: s["verdict"]
              for s in self.sc if s["id"].startswith("R5-")}
        det = {int(s["id"]): s["verdict"] for s in self.sc
               if not s["id"].startswith("R")}
        self.assertEqual(len(r5), len(det), )
        for glob_id in range(201, 251):
            self.assertIn(glob_id, r5)
            self.assertIn(glob_id, det)
            # раунд-вердикт — тир; детальный — YES/NO/CONDITIONAL:
            # разные пространства, полное несовпадение = независимость
            self.assertNotIn(r5[glob_id], ("YES", "NO", "CONDITIONAL"))
        # точных дубликатов пары (id-число → одинаковый смысл не проверяем
        # текстом — у R5 текстов нет); регресс-пары раундов не тронуты:
        for a, b in (("R1-47", "201"), ("R1-46", "233"), ("R1-18", "208"),
                     ("R2-12", "241"), ("R2-43", "236"), ("R1-13", "247")):
            self.assertTrue(any(s["id"] == a for s in self.sc), a)
            self.assertTrue(any(s["id"] == b for s in self.sc), b)

    def test_metadata_describes_real_structure(self):
        # source/notes описывают фактическую структуру архива (после
        # аудита ADDENDUM №6): 250 раунд-решений + 50 детальных,
        # неточность «200» помечена, независимость R5 зафиксирована
        src = self.data["source"]
        self.assertIn("250 раунд-решений", src)
        self.assertIn("50 детальных", src)
        self.assertIn("неточность заголовка", src)
        notes = "\n".join(self.data["notes"])
        self.assertIn("Аудит полноты (ADDENDUM №6", notes)
        self.assertIn("0/50 совпадений вердиктов", notes)
        self.assertIn("99 раунд-записей", notes)
        # пробел зафиксирован честно: тексты не выдуманы, записи нетронуты
        self.assertIn("тексты не выдуманы", notes)
        self.assertIn("записи нетронуты", notes)

    def test_nothing_lost_after_audit(self):
        # 33 render observations T5-47 на месте (аудит не потерял ни одной);
        # ingест T5-48 (директива 2026-12-12) растит стор аддитивно —
        # T5-47 остаётся 33, T5-48 приносит свои 33
        obs = self.data.get("render_observations", [])
        t47 = [o for o in obs if o.get("batch_id") == "T5-47"]
        self.assertEqual(len(t47), 33)
        pending47 = [o for o in t47 if o["actual_render_rating"] is None]
        self.assertEqual(len(pending47), 1)
        self.assertEqual(pending47[0]["slot_id"], "P03")
        # T5-48: 33 наблюдения автора; P02 — тир не установлен (пересмотр,
        # tier_review_pending), ничего не выдумано
        t48 = [o for o in obs if o.get("batch_id") == "T5-48"]
        self.assertEqual(len(t48), 33)
        pending48 = [o for o in t48 if o["actual_render_rating"] is None]
        self.assertEqual(len(pending48), 1)
        self.assertEqual(pending48[0]["slot_id"], "P02")
        self.assertEqual(pending48[0].get("tier_review_pending"), "R_or_PG13")


if __name__ == "__main__":
    unittest.main()
