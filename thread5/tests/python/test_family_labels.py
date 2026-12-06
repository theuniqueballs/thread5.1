#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Юнит-тесты ЧЕЛОВЕКО-ИМЁН У КОДОВ (тикет #10, 2026-11-29).

Приказ автора 2026-11-28: «я половины чё придумал не понимаю нахуй… какие-то
A + B нахуй хуйня всякая». Аудит Доу: Gregory называет вещи серийниками
вместо слов — автор обязан понимать жребий без шпаргалки.

Приёмка тикета (машинная часть):
1. у КАЖДОЙ family в poses.json есть непустой label словами (не код);
2. 14 буквенных волн A1–A9/X1–X5 названы (имена из таблицы аудита Доу);
3. у КАЖДОЙ секции gate-registry.json есть человеческое название (label);
4. gates.pose_family_tag: PL-код -> «X5 седла-кресла» (пусто, если семьи нет);
5. oracle.draw_family_legend: легенда семей расклада с именами и счётчиками.

Прогон: python3 -m unittest discover -s tests/python -v
"""

import json
import re
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "tools"))

import gates  # noqa: E402
import oracle  # noqa: E402

POSES_PATH = REPO / "specs/poses.json"
REGISTRY_PATH = REPO / "specs/gate-registry.json"
WAVES = ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9",
         "X1", "X2", "X3", "X4", "X5"]
# имена волн из таблицы тикета #10 (аудит Доу, проверено по содержимому поз)
WAVE_NAMES = {
    "A1": "взгляд-между-колен", "A2": "поднимает-одежду",
    "A3": "рамы-и-подоконники", "A4": "полотенца-и-входы",
    "A5": "через-стекло", "A6": "быт-мойка", "A7": "к-стене",
    "A8": "пояса-трусов", "A9": "зеркала", "X1": "верхом-на-нитях",
    "X2": "тропы-и-коньки", "X3": "шёпот-сиденья",
    "X4": "клети-стеллажи", "X5": "седла-кресла",
}
SERIAL_RE = re.compile(r"^[A-Za-z]+\d+$")


class FamilyLabelsTest(unittest.TestCase):
    """poses.json family_labels: полнота и «слова, не код»."""

    @classmethod
    def setUpClass(cls):
        cls.poses = json.loads(POSES_PATH.read_text(encoding="utf-8"))
        cls.labels = cls.poses.get("family_labels") or {}

    def test_spec_version(self):
        self.assertEqual(self.poses["version"], "1.20.0")  # 1.20.0 — family_labels (тикет #10)

    def test_every_family_has_word_label(self):
        fams = {p.get("family") for p in self.poses["poses"]}
        self.assertTrue(fams, "poses.json без семейств — реестр не читается")
        missing = sorted(f for f in fams if not (self.labels.get(f) or "").strip())
        self.assertEqual(missing, [], f"семейства без человеко-имени: {missing}")
        for f in sorted(fams):
            label = self.labels[f].strip()
            self.assertNotEqual(label, f, f"семья {f}: label = сам код")
            self.assertFalse(SERIAL_RE.match(label),
                             f"семья {f}: label «{label}» — серийник, не слова")
            letters = re.findall(r"[а-яёА-ЯЁa-zA-Z]", label)
            self.assertGreaterEqual(len(letters), 4,
                                    f"семья {f}: label «{label}» слишком короток для имени")

    def test_fourteen_waves_named_from_issue_table(self):
        for w in WAVES:
            self.assertIn(w, self.labels, f"волна {w} пропала из family_labels")
            self.assertEqual(self.labels[w], WAVE_NAMES[w],
                             f"волна {w}: имя дрейфнуло от таблицы тикета")

    def test_family_counts_untouched_machine_keys(self):
        # машинные ключи не тронуты: family_counts живёт рядом и согласован
        counts = self.poses.get("family_counts") or {}
        for f, label in self.labels.items():
            if f in counts:
                self.assertIsInstance(counts[f], int)


class GateRegistryLabelsTest(unittest.TestCase):
    """gate-registry.json: человеческое название у каждой секции."""

    @classmethod
    def setUpClass(cls):
        cls.reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    def test_version_and_rows(self):
        self.assertEqual(self.reg["version"], "1.14.0")  # 1.13.0 — SYSTEM REPAIR T5-40: +ySync/yCover/abPair/guestIdentity/styleDrift/rplusMatrix/affect; 1.11.0 — label секций (тикет #10)
        self.assertEqual(len(self.reg["gates"]), 52)  # 51 — +7 секций SYSTEM REPAIR T5-40 (ySync/yCover/abPair/guestIdentity/styleDrift/rplusMatrix/affect); 45 — +guestGate; 44 — +guestGate (заказ AFTER HOURS 2026-12-03)

    def test_every_section_has_label(self):
        for row in self.reg["gates"]:
            label = (row.get("label") or "").strip()
            self.assertTrue(label, f"секция {row['section']} без человеческого названия")
            self.assertNotEqual(label, row["section"])
            self.assertFalse(SERIAL_RE.match(label),
                             f"секция {row['section']}: label «{label}» — серийник")

    def test_living_gates_named_by_issue_examples(self):
        by_sec = {g["section"]: g.get("label") for g in self.reg["gates"]}
        self.assertEqual(by_sec.get("carrierTruth"), "данбоору-носители")
        self.assertEqual(by_sec.get("specialCharter"), "устав-SO-дорожки")
        self.assertEqual(by_sec.get("nudeTruth"), "прямой-ню-токен")


class PoseFamilyTagTest(unittest.TestCase):
    """gates.pose_family_tag: PL-код -> «семья имя» для сообщений гейтов."""

    @classmethod
    def setUpClass(cls):
        cls.poses = json.loads(POSES_PATH.read_text(encoding="utf-8"))
        cls.labels = cls.poses["family_labels"]

    def test_tag_caries_name(self):
        for wave in ("X5", "A3"):
            pl = next(p["id"] for p in self.poses["poses"] if p["family"] == wave)
            self.assertEqual(gates.pose_family_tag(pl), f"{wave} {self.labels[wave]}")

    def test_tag_silent_on_unknown(self):
        self.assertEqual(gates.pose_family_tag(""), "")
        self.assertEqual(gates.pose_family_tag("PL99999"), "")


class DrawFamilyLegendTest(unittest.TestCase):
    """oracle.draw_family_legend: жребий печатает имена рядом с кодом."""

    @classmethod
    def setUpClass(cls):
        cls.poses = json.loads(POSES_PATH.read_text(encoding="utf-8"))
        cls.labels = cls.poses["family_labels"]

    def test_legend_counts_and_names(self):
        x5 = next(p["id"] for p in self.poses["poses"] if p["family"] == "X5")
        a3 = next(p["id"] for p in self.poses["poses"] if p["family"] == "A3")
        draw = {"oc": [{"builtFrom": x5}], "main": [{"builtFrom": a3}, {"builtFrom": x5}],
                "exp": []}
        legend = oracle.draw_family_legend(draw)
        self.assertIn(f"X5 {self.labels['X5']} ×2", legend)
        self.assertIn(f"A3 {self.labels['A3']} ×1", legend)

    def test_legend_empty_without_families(self):
        self.assertEqual(oracle.draw_family_legend({"oc": [], "main": [], "exp": []}), "")
        self.assertEqual(oracle.draw_family_legend(
            {"oc": [{"builtFrom": ""}], "main": [], "exp": []}), "")


if __name__ == "__main__":
    unittest.main()
