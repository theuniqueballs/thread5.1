# -*- coding: utf-8 -*-
"""Дневная смена 2026-12-09 — регрессионные тесты фиксов T5-45.

1. Дедуп прозы (приказ дневного аудита T5-45: «разобрать десять WARN,
   исправить реальные дубли»): 7 слотов несли один и тот же визуальный
   смысл дважды (паттерн: прикрытие/плечо/линия уже в wardrobe →
   поэтически повторено в action/style). После фикса контракт T5-45
   пересобран (живой прогон build_t5_45 с явным T5_REBUILD_CONFIRMED=1,
   доказательство диффа — в отчёте дня): 10 WARN → 3 (остались P03
   граничный, P17/P25 — разные смыслы: состояние vs действие, ноги vs
   комната). Тест фиксирует: дублирующие фразы не возвращаются, FAIL 0,
   статус RENDER READY жив.
2. Гард повторной генерации: build_t5_45.main() отказывает без явного
   T5_REBUILD_CONFIRMED=1 (защита авторского подтверждения от случайных
   прогонов), текст отказа говорит про override.
"""

from __future__ import annotations

import importlib
import json
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "batches" / "T5-45" / "contract.json"
RECEIPT = ROOT / "batches" / "T5-45" / "receipt.json"

# Фразы, удалённые как реальные дубли смысла (дневной аудит 2026-12-09).
# Возвращение любой из них = регрессия дедупа.
REMOVED_DUPLICATE_PHRASES = [
    # P01 action: плечо/открытая линия уже в wardrobe2 + weave
    "the slipped shoulder reading the shirt's open line",
    # P06 action: открытая линия спины уже в wardrobe2 + weave
    "the sheet's twist riding the back's open line",
    # P18 style: цвет глаз уже в identity, счёт грозы уже в action2
    "dark moth eyes wide at the glass, storm-counting",
    # P20 action: открытые плечи уже в wardrobe1 + weave
    "the shoulders reading the robe's open weight",
    # P21 action: упавшая лямка уже в wardrobe2 + weave
    "the fallen strap reading the shoulder's line",
    # P03 wardrobe: хват рукой — действие, живёт в action1 + weave
    "the towel's edge held by one hand at her collarbone",
    # P29/P33 wardrobe: «held with one hand» — дубль хвата из action1 + weave
    "crossed front held with one hand",
]


class TestT545ProseDedup(unittest.TestCase):
    """Дедуп фиксы живут в новом контракте и не регрессируют."""

    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
        blob = json.dumps(cls.contract, ensure_ascii=False)
        cls.blob = blob
        cls.receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))

    def test_removed_duplicate_phrases_absent(self):
        for phrase in REMOVED_DUPLICATE_PHRASES:
            self.assertNotIn(
                phrase, self.blob,
                f"Дублирующая фраза вернулась в контракт T5-45: {phrase!r}")

    def test_receipt_fail_zero_and_ready_status(self):
        self.assertEqual(self.receipt["fail"], 0)
        self.assertEqual(self.receipt["verdict"], "PASS")
        self.assertIn("RENDER READY", self.receipt["authoring_status"])
        self.assertLessEqual(self.receipt["warn"], 3,
            "WARN-бюджет дедупа: ожидалось ≤3 (P03 граничный, P17/P25 — "
            "разные смыслы); выросло — проверить новые дубли прозы")

    def test_dedup_touched_only_prose_not_structure(self):
        """Состав/тема/статус/гипотезы пережили пересборку без изменений."""
        c = self.contract
        classes = [x["class"] for x in c["concepts"]]
        self.assertEqual(
            (classes.count("MAIN"), classes.count("OC_CANON"),
             classes.count("EXP")), (21, 3, 9))
        trio = [x["character_id"] for x in c["concepts"]
                if x["class"] == "OC_CANON"]
        self.assertEqual(trio, ["miyu", "mab", "dove"])
        self.assertEqual(len(c["slots"]), 33)
        self.assertIn("NO FILTER", c["theme"]["name"])
        self.assertIn("RENDER READY", c["authoring_status"])

    def test_no_dead_fields_in_live_contract(self):
        """F1-фикс (ночь 2026-12-09) в живом контракте: мёртвых полей нет."""
        for s in c if (c := self.contract) else []:
            self.assertNotIn("channel", s,
                             "F1-регрессия: slots[].channel вернулся")
            self.assertNotIn("concept_ref", s,
                             "F1-регрессия: slots[].concept_ref вернулся")
        for x in self.contract["concepts"]:
            self.assertNotIn("action", x,
                             "F1-регрессия: concepts[].action вернулся")


class TestT545RebuildGuard(unittest.TestCase):
    """Гард повторной генерации: молчаливого пересбора подтверждённого
    контракта нет; осознанный путь — T5_REBUILD_CONFIRMED=1."""

    def test_builder_refuses_without_override(self):
        saved = os.environ.pop("T5_REBUILD_CONFIRMED", None)
        try:
            spec = importlib.util.spec_from_file_location(
                "build_t5_45_guard_check", ROOT / "tools" / "build_t5_45.py")
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            with self.assertRaises(SystemExit) as cm:
                mod.main()
            self.assertIn("ОТКАЗ", str(cm.exception))
            self.assertIn("T5_REBUILD_CONFIRMED", str(cm.exception))
        finally:
            if saved is not None:
                os.environ["T5_REBUILD_CONFIRMED"] = saved

    def test_guard_source_mentions_override(self):
        src = (ROOT / "tools" / "build_t5_45.py").read_text(encoding="utf-8")
        self.assertIn("T5_REBUILD_CONFIRMED", src)
        self.assertIn("RENDER READY", src)


if __name__ == "__main__":
    unittest.main()
