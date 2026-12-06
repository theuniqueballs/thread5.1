#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Тесты CI-контракта СДАННЫХ партий в гейтах (тикет CI-red d240683, 2026-12-03).

Класс: шаг CI «гейты на свежайшей сданной партии» впервые дошёл до исполнения
2026-12-03 (печь всегда падала шагом раньше — чекаут без родителя) и вскрыл:
T5-38 сдана с вердиктом FAIL (8 FAIL в собственной квитанции сдачи). Требовать
от сданной партии повторный PASS = переписывать сдачу задним числом (F2).
Честный контракт — ВОСПРОИЗВЕДЕНИЕ квитанции: свежие FAIL ⊆ FAIL квитанции
сдачи; новый FAIL = дрейф = красный CI.

Прогон: python3 -m unittest discover -s tests/python -v
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "tools"))

import gates  # noqa: E402


def _mk_receipt(dirpath, stem, fails, date="2026-12-01", ver=1):
    """Мини-квитанция сдачи (shape квитанции печи: fails[{slot,gate,msg}])."""
    receipt = {
        "tool": "gates.py (тестовая болванка)",
        "batch": f"batches/{stem}.md",
        "verdict": "FAIL" if fails else "PASS",
        "fails": [{"slot": s, "gate": g, "msg": m} for (s, g, m) in fails],
        "warns": [],
    }
    suffix = f"-v{ver}" if ver else ""
    p = Path(dirpath) / f"{date}-{stem}{suffix}.json"
    p.write_text(json.dumps(receipt, ensure_ascii=False), encoding="utf-8")
    return p


class TestDeliveryReplay(unittest.TestCase):
    """delivery_replay(): сданная партия судится квитанцией, не мечтой."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="t5-replay-"))
        self.receipts = self.tmp / "gate-receipts"
        self.receipts.mkdir()

    def test_delivered_exact_replay_ok(self):
        fails = [("P34", "claim-exists", "тир держится THESIS"),
                 ("BATCH", "rating-mass", "масса 8 < 14")]
        _mk_receipt(self.receipts, "T5-38", fails)
        out = gates.delivery_replay("T5-38", fails + [], receipts_dir=self.receipts,
                                    index_status="delivered")
        self.assertIsNotNone(out, "сданная партия обязана идти в режим квитанции")
        ok, msg = out
        self.assertTrue(ok, f"точное воспроизведение квитанции — зелёный CI: {msg}")
        self.assertIn("квитанция воспроизведена", msg)
        self.assertIn("свежих нет", msg)

    def test_delivered_subset_after_legal_sync_ok(self):
        stored = [("P34", "claim-exists", "…"), ("P34", "y-stamp", "…"),
                  ("BATCH", "rating-mass", "…")]
        _mk_receipt(self.receipts, "T5-40", stored)
        now = [("P34", "claim-exists", "…")]  # синк-патч убрал два FAIL
        out = gates.delivery_replay("T5-40", now, receipts_dir=self.receipts,
                                    index_status="delivered")
        ok, msg = out
        self.assertTrue(ok, "легальный после-сдачный синк (FAIL убран) не красит CI")

    def test_delivered_new_fail_is_drift_red(self):
        stored = [("P34", "claim-exists", "…")]
        _mk_receipt(self.receipts, "T5-41", stored)
        now = [("P34", "claim-exists", "…"), ("P12", "carrier-truth", "новый носитель-гейт")]
        out = gates.delivery_replay("T5-41", now, receipts_dir=self.receipts,
                                    index_status="delivered")
        ok, msg = out
        self.assertFalse(ok, "новый FAIL против квитанции = дрейф = красный CI")
        self.assertIn("ДРЕЙФ", msg)
        self.assertIn("carrier-truth", msg)

    def test_draft_keeps_strict_mode(self):
        fails = [("P02", "claim-exists", "…")]
        out = gates.delivery_replay("T5-42", fails, receipts_dir=self.receipts,
                                    index_status="draft")
        self.assertIsNone(out, "несданная партия — строгий режим (FAIL = exit 1)")

    def test_ready_keeps_strict_mode(self):
        fails = [("P02", "claim-exists", "…")]
        out = gates.delivery_replay("T5-43", fails, receipts_dir=self.receipts,
                                    index_status="ready")
        self.assertIsNone(out, "ready — ещё не сдана: строгий режим")

    def test_delivered_without_receipt_is_red(self):
        out = gates.delivery_replay("T5-44", [("P02", "claim-exists", "…")],
                                    receipts_dir=self.receipts,
                                    index_status="delivered")
        ok, msg = out
        self.assertFalse(ok, "сданная без квитанции — строгий режим, не пропуск")
        self.assertIn("квитанции сдачи нет", msg)

    def test_none_index_entry_is_delivered_by_default_tolerance(self):
        # толерантность t5delivery: партии без записи = delivered (легаси)
        fails = [("BATCH", "volt-core", "…")]
        _mk_receipt(self.receipts, "T5-45", fails)
        out = gates.delivery_replay("T5-45", fails, receipts_dir=self.receipts,
                                    index_status="delivered")
        ok, _ = out
        self.assertTrue(ok)


class TestLiveGatesExit(unittest.TestCase):
    """Живые прогон-паритет с CI: сданная с FAIL-квитанцией — зелёная;
    чистая партия — зелёная. Это тот же вызов, что в шаге ci.yml."""

    def _run(self, slug):
        return subprocess.run(
            [sys.executable, "tools/gates.py", f"batches/{slug}.md"],
            capture_output=True, text=True, timeout=240, cwd=str(REPO),
        )

    def test_t538_delivered_with_fail_receipt_exits_zero(self):
        r = self._run("T5-38")
        self.assertEqual(r.returncode, 0,
                         f"сданная T5-38 обязана воспроизводить квитанцию: "
                         f"exit {r.returncode}\n{r.stdout[-400:]}")
        self.assertIn("квитанция воспроизведена", r.stdout)

    def test_t539_pass_batch_exits_zero(self):
        r = self._run("T5-39")
        self.assertEqual(r.returncode, 0,
                         f"PASS-партия T5-39 обязана быть зелёной: "
                         f"exit {r.returncode}\n{r.stdout[-400:]}")


if __name__ == "__main__":
    unittest.main()
