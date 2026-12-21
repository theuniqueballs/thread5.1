# -*- coding: utf-8 -*-
"""tests/test_prompt_prep_parity_2026_12_21.py — регрессии CORE HARDENING
Stage 1 (H1): единый канонический подготовительный слой контракта
(core/prompt_prep.prepare_contract) для build и LAW CLI.

Паритет-доказательства (бриф §6.1):
  1. CLI LAW на подготовленном входе T5-56 = 37 нарушений ВКЛЮЧАЯ
     LAW1 «honest» P09/P15 — ровно исторический gate-report build-эпохи
     (строка 110: 37 наблюдений). Расхождение классов «CLI raw 35 vs
     build 37» закрыто архитектурно.
  2. Партии БЕЗ wiring-маркеров: подготовка = raw-вход, таблица
     байт-в-байт равна диску (детерминизм по всей истории T5-47…55).
  3. Подготовка идемпотентна и не мутирует исходный контракт.
  4. --check-only и исторические wiring-партии (NO_RATING_TABLE_WRITE)
     не пишут НИ ОДИН файл партии.
  5. FROZEN-контракт проводки не получает.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from core import law                       # noqa: E402
from core.batch import FROZEN              # noqa: E402
from core.prompt_prep import prepare_contract, prepared_digest  # noqa: E402


def _raw(batch: str) -> dict:
    return json.loads(
        (ROOT / "batches" / batch / "contract.json").read_text(
            encoding="utf-8"))


def _dir_sha(batch: str) -> dict:
    return {p.name: p.read_bytes()
            for p in sorted((ROOT / "batches" / batch).iterdir())
            if p.is_file()}


class TestPreparedParity(unittest.TestCase):
    """Один вход → один подготовленный POS/NEG/advisory → один LAW."""

    def test_cli_law_prepared_t5_56_matches_build_gate_report(self):
        """CLI LAW на подготовленном T5-56 = 37 наблюдений (gate-report:110),
        включая LAW1 «honest» P09/P15 — расхождение 35-vs-37 закрыто H1."""
        raw = _raw("T5-56")
        self.assertTrue(raw.get("visual_recipe_apply"))
        self.assertTrue(raw.get("species_pos_wiring"))
        prep = prepare_contract(raw, batch_id="T5-56", frozen=False)
        self.assertTrue(prep["wired"], "wiring обязан примениться")
        report = law.law_report(prep["contract"])
        self.assertEqual(len(report["problems"]), 37)
        honest = [p for tag, p in report["problems"]
                  if tag == "LAW1" and "honest" in p]
        self.assertEqual({p.split()[0] for p in honest}, {"P09", "P15"})

    def test_prepared_pos_differs_from_raw_t5_56(self):
        """Документация расхождения: подготовка РЕАЛЬНО меняет POS юниты
        (wiring) — раньше CLI анализировал raw и терял эти юниты."""
        raw = _raw("T5-56")
        prep = prepare_contract(raw, batch_id="T5-56", frozen=False)
        raw_units = {u for s in raw["slots"]
                     for f in (s["pos"] or {}) for u in s["pos"][f]}
        prep_units = {u for s in prep["contract"]["slots"]
                      for f in (s["pos"] or {}) for u in s["pos"][f]}
        self.assertGreater(len(prep_units - raw_units), 0,
                            "wiring не добавил ни одного юнита")
        # Исходник не мутирован (mutation boundary)
        self.assertEqual(raw, _raw("T5-56"))

    def test_prepare_idempotent_and_source_intact(self):
        raw = _raw("T5-56")
        blob = json.dumps(raw, ensure_ascii=False, sort_keys=True)
        p1 = prepare_contract(raw, batch_id="T5-56", frozen=False)
        p2 = prepare_contract(raw, batch_id="T5-56", frozen=False)
        self.assertEqual(prepared_digest(p1), prepared_digest(p2),
                         "повторная подготовка обязана быть идентичной")
        self.assertEqual(
            json.dumps(raw, ensure_ascii=False, sort_keys=True), blob,
            "исходный контракт мутирован — нарушение mutation boundary")

    def test_frozen_contract_gets_no_wiring(self):
        raw = _raw("T5-42-beta")
        prep = prepare_contract(raw, batch_id="T5-42-beta", frozen=True)
        self.assertFalse(prep["wired"])
        self.assertFalse(prep["recipe_wirings"])
        self.assertFalse(prep["species_wirings"])
        # слоты тождественны raw (кроме pos_text/neg_text/advisory)
        for s_raw, s_prep in zip(raw["slots"], prep["contract"]["slots"]):
            self.assertEqual(s_raw["pos"], s_prep["pos"])

    def test_plain_history_wiring_inert(self):
        """Исторический контракт без маркеров — подготовка инертна:
        POS-юниты байт-в-байт raw (прецедент инертности истории)."""
        raw = _raw("T5-47")
        prep = prepare_contract(raw, batch_id="T5-47", frozen=False)
        self.assertFalse(prep["wired"])
        for s_raw, s_prep in zip(raw["slots"], prep["contract"]["slots"]):
            self.assertEqual(s_raw["pos"], s_prep["pos"])
            self.assertEqual(s_raw["neg"], s_prep["neg"])


class TestRatingTableParity(unittest.TestCase):
    """CLI rating_table на подготовленном входе == дисковая таблица
    (детерминизм по всей истории без wiring; бриф §6.1 «byte-for-byte»)."""

    BATCHES = ("T5-47", "T5-48", "T5-49", "T5-50", "T5-51",
               "T5-52", "T5-53", "T5-54", "T5-55")

    def test_tables_match_disk(self):
        for b in self.BATCHES:
            with self.subTest(batch=b):
                raw = _raw(b)
                prep = prepare_contract(raw, batch_id=b,
                                        frozen=b in FROZEN)
                tbl = law.rating_table(
                    prep["contract"], post_law=prep["post_law"],
                    profile=prep["profile"])
                disk = (ROOT / "batches" / b / "rating-table.md").read_text(
                    encoding="utf-8")
                self.assertEqual(tbl, disk)


class TestCheckOnlyNoWrite(unittest.TestCase):
    """--check-only / NO_RATING_TABLE_WRITE не пишут ни один файл партии."""

    def test_check_only_t5_56_no_writes(self):
        import law_check
        before = _dir_sha("T5-56")
        rc = law_check.run("T5-56", check_only=True)
        self.assertEqual(rc, 1)  # 37 нарушений — REPORT-уровень
        self.assertEqual(before, _dir_sha("T5-56"),
                         "check-only обязан не тронуть НИ ОДИН файл")

    def test_default_run_t5_56_guarded_no_writes(self):
        """Default-режим для исторической wiring-партии: таблица НЕ
        перегенерируется (CORE HARDENING §2.2-4 — файлы T5-56 не
        меняются), анализ — полный на подготовленном входе."""
        import law_check
        before = _dir_sha("T5-56")
        rc = law_check.run("T5-56")
        self.assertEqual(rc, 1)
        self.assertEqual(before, _dir_sha("T5-56"),
                         "NO_RATING_TABLE_WRITE нарушен: файлы изменились")

    def test_default_run_plain_batch_rewrites_same_table(self):
        """Workflow записи не сломан: default для обычной незамороженной
        партии пишет таблицу (байт-в-байт ту же) — совместимость."""
        import law_check
        disk = (ROOT / "batches" / "T5-47" / "rating-table.md")
        before = disk.read_bytes()
        rc = law_check.run("T5-47")
        self.assertEqual(rc, 0)
        self.assertEqual(disk.read_bytes(), before,
                         "таблица обязана перегенерироваться байт-в-байт")


if __name__ == "__main__":
    unittest.main()
