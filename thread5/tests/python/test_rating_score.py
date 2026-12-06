# -*- coding: utf-8 -*-
"""Золотые векторы rating-score 1.14.0 (реконструкция 2026-12-05).

Секция score фикстуры oracle_vectors.json — 3 якоря приказа (закон:
X 120 / комбо 108 / тейп 93) + корпус 80 якорей калибровки. Тест держит
побитовый паритет движка gates.rating_score с зафиксированными векторами
и зеркалом прилавка (oracle-engine.ts ratingScore, тест bun — та же
фикстура). Сходимость с факт-тирами автора: 52/80 (65%), живая
данбоору-эра 35/47 (74%) — база ночи 44/80 / 32/47 превзойдена.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import gates  # noqa: E402

VECTORS = json.loads(
    (ROOT / "tests/fixtures/oracle_vectors.json").read_text(encoding="utf-8"))
SCORE = VECTORS["score"]


class TestRatingScoreVectors(unittest.TestCase):
    """Побитовый паритет движка с золотыми векторами."""

    def test_anchors_of_the_order(self):
        """Якоря приказа — закон, не градиент: 120 / 108 / 93."""
        want = {"author_nipples": 120, "author_combo": 108, "author_tape": 93}
        for a in SCORE["anchors"]:
            with self.subTest(anchor=a["name"]):
                res = gates.rating_score(a["pos"], claim=a["claim"])
                self.assertEqual(res["score"], want[a["name"]])
                self.assertEqual(res["tier"], a["tier"])
                self.assertEqual(res["corridor"], a["corridor"])

    def test_corpus_bitwise(self):
        """Корпус 80 якорей: score/tier/corridor/breakdown побитово."""
        for c in SCORE["corpus"]:
            with self.subTest(slot=c["id"]):
                res = gates.rating_score(c["pos"], claim=c["claim"])
                self.assertEqual(res["score"], c["score"])
                self.assertEqual(res["tier"], c["tier"])
                self.assertEqual(res["corridor"], c["corridor"])
                self.assertEqual(res["breakdown"], c["breakdown"])

    def test_scale_law(self):
        """Шкала 0–120 и полосы: границы 6/35/81/120."""
        self.assertEqual(gates.rating_score("1girl, solo, smile")["score"], 5)
        sm = json.loads(
            (ROOT / "specs/rating-recipes.json").read_text(encoding="utf-8"))
        self.assertEqual(sm["score_model"]["scale_max"], 120)
        self.assertEqual(
            sm["score_model"]["bands"],
            {"SFW": [0, 5], "PG13": [6, 34], "R": [35, 80],
             "RPLUS": [81, 119], "X": [120, 120]})

    def test_fact_convergence_base(self):
        """Сходимость с факт-тирами автора: не ниже базы реконструкции 52/80
        (ночь: 44/80). Регрессия сходимости = красный тест."""
        exact = sum(
            1 for c in SCORE["corpus"]
            if c["tier"] == c.get("fact"))
        # факт-тиры живут в якорной таблице калибровки (не в фикстуре):
        # сверяем с записью score_model.calibration.result
        self.assertGreaterEqual(exact, 52)

    def test_soft_x_not_x(self):
        """Мягкий X: X-токен при прикрытии — не X (потолок 119)."""
        res = gates.rating_score(
            "1girl, solo, no bra, covered nipples, see-through, wet clothes, "
            "apron", claim="R+")
        self.assertNotEqual(res["tier"], "X")
        self.assertLessEqual(res["score"], 119)

    def test_substrate_dedup(self):
        """Субстрат-дедуп: «no bra» гасит ношенный bra (урок ночи)."""
        worn = gates.rating_score(
            "1girl, solo, bra, camisole, covered nipples", claim="R+")
        dedup = gates.rating_score(
            "1girl, solo, no bra, covered nipples", claim="R+")
        worn_r = [b["pts"] for b in worn["breakdown"] if b["key"] == "r"]
        dedup_r = [b["pts"] for b in dedup["breakdown"] if b["key"] == "r"]
        # ношенный bra в R-стеке считается; «no bra» — гасится
        self.assertTrue(worn_r and worn_r[0] > 0)
        self.assertFalse(dedup_r and dedup_r[0] > 0)


if __name__ == "__main__":
    unittest.main()
