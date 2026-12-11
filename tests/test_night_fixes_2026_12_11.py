"""tests/test_night_fixes_2026_12_11.py — регрессионные тесты ночной смены
2026-12-11, СТАДИЯ 2/3 ENGINEERING & FIXES.

Каждый класс = один исправленный дефект из аудита
ops/night-shift/audits/2026-12-11-v2-deep-audit.md (карта работ стадии 2:
машинные F1/F2/F7/F8; F3–F6/F9 — BLOCKED, решение автора, не
импровизируется). Гард стадии: замороженные партии (T5-42-beta, T5-43) —
verify-only байт-в-байт; все фиксы меняют только post-LAW путь или
доказанно дефектное поведение, legacy-вызовы не тронуты.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

# demo D1 аудита 2026-12-11: non-evidence фраза в поле scene, заявка R+ —
# «…demands covered nipples stay hidden…» (словарная фраза rplus_hard,
# тейпа/handbra/стрэпов в слоте нет)
D1_SCENE = "the corset demands covered nipples stay hidden under lacework"
D1_POS = {"scene": [D1_SCENE], "wardrobe": ["corset dress, closed front"]}


class TestF1LawEpochConsistency(unittest.TestCase):
    """F1 (аудит 2026-12-11, высокий): один слот — разные профили закона.

    Эпоха контракта доезжала только до advisory: LAW2, рейтинговая таблица
    и вердикт-шаблон звали law_floor_hits/analyze с дефолтом legacy —
    post-LAW слот внутри одного вердикта проверялся двумя профилями
    (demo D1: строка таблицы «пол R+ 81» от non-evidence фразы при
    advisory SFW, LAW2 молчит, LAW4 падает). Фикс: law_report вычисляет
    эпоху один раз и пробрасывает во все проверки; rating_table и
    verdict_template читают маркер контракта. Дефолт False = legacy-путь
    без изменений (замороженные байт-в-байт).
    """

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer, law_floor_hits
        cls.sa = SignalAnalyzer()
        cls.law_floor_hits = staticmethod(law_floor_hits)

    def _slot(self, advisory: dict | None = None) -> dict:
        slot = {"id": "P01", "claim": "R+", "pos": dict(D1_POS)}
        if advisory is not None:
            slot["advisory"] = advisory
        return slot

    def test_demo_d1_floors_split_by_epoch(self):
        """Доказательство аудита: non-evidence фраза в scene даёт «пол R+ 81»
        на legacy-пути и пустой список post-LAW (один и тот же слот)."""
        legacy = self.law_floor_hits(D1_POS)
        self.assertEqual(legacy, ["пол R+ 81 (handbra/hard-таблица)"])
        self.assertEqual(self.law_floor_hits(D1_POS, post_law=True), [])

    def test_law2_flags_consistent_with_law4_post_law(self):
        """Post-LAW: LAW2 больше не молчит по «механизму» от non-evidence
        фразы — пол не сработал, слот флагается rplusEvidence согласованно
        с LAW4 (claimAdvisory), а не самопротиворечивый вердикт."""
        from core.law import check_rplus_evidence
        advisory = self.sa.analyze(D1_POS, post_law=True)  # SFW-класс
        self.assertNotEqual(advisory["advisory_band"], "RPLUS")
        post = check_rplus_evidence([self._slot()], post_law=True)
        self.assertTrue(any("rplusEvidence" in p for p in post),
                        f"LAW2 молчит post-LAW: {post}")
        legacy = check_rplus_evidence([self._slot()])
        self.assertEqual(legacy, [],
                         "legacy-путь изменился: пол 81 признавался механизмом")

    def test_law_report_propagates_epoch_once(self):
        """law_report читает маркер контракта один раз: post-LAW вердикт
        содержит и LAW2 (механизм не опознан), и LAW4 (advisory ниже
        заявки); legacy-контракт с теми же слотами — LAW2 молчит."""
        from core.law import law_report
        advisory = self.sa.analyze(D1_POS, post_law=True)
        post_contract = {"law_epoch": "post-law-2026-12-10",
                         "slots": [self._slot(advisory=advisory)]}
        rep = law_report(post_contract)
        tags = {tag for tag, _ in rep["problems"]}
        self.assertIn("LAW2", tags, f"LAW2 молчит: {rep['problems']}")
        self.assertIn("LAW4", tags)
        legacy_contract = {"slots": [self._slot(advisory=None)]}
        rep_legacy = law_report(legacy_contract)
        self.assertNotIn("LAW2", {tag for tag, _ in rep_legacy["problems"]})

    def test_rating_table_evidence_matches_epoch(self):
        """Evidence-колонка таблицы согласована с advisory одной строки:
        post-LAW — floors не цитируют «пол R+ 81» от non-evidence фразы;
        legacy-путь — цитирует (поведение до-LAW партий прежнее)."""
        from core.law import rating_table

        def _contract(epoch: str | None) -> dict:
            slot = self._slot(advisory=None)
            contract = {
                "batch_id": "T5-TEST-EPOCH",
                "authoring_status": "DRAFT",
                "law_epoch": epoch,
                "concepts": [{"id": "P01", "class": "MAIN"}],
                "slots": [slot],
            }
            return contract

        post_row = [l for l in rating_table(_contract("post-law-2026-12-10"),
                                            post_law=True).splitlines()
                    if l.startswith("| P01 ")]
        self.assertEqual(len(post_row), 1)
        self.assertNotIn("пол R+ 81", post_row[0],
                         "evidence от non-evidence фразы в post-LAW таблице")
        self.assertIn("| — |", post_row[0])
        legacy_row = [l for l in rating_table(_contract(None)).splitlines()
                      if l.startswith("| P01 ")]
        self.assertEqual(len(legacy_row), 1)
        self.assertIn("пол R+ 81 (handbra/hard-таблица)", legacy_row[0])

    def test_verdict_template_epoch_post_law(self):
        """Вердикт-шаблон post-LAW контракта считает advisory-колонку в
        эпохе контракта (не дефолт legacy)."""
        from core import lab
        contract = {
            "batch_id": "T5-TEST-EPOCH",
            "law_epoch": "post-law-2026-12-10",
            "slots": [{"id": "P01", "character_id": "x",
                       "character_name": "Тест", "claim": "R+",
                       "pos": dict(D1_POS),
                       "neg": {}, "claimed_subjects": []}],
            "concepts": [],
        }
        tmp = Path(tempfile.mkdtemp())
        old_batches = lab.BATCHES
        lab.BATCHES = tmp
        try:
            (tmp / "T5-TEST-EPOCH").mkdir()
            (tmp / "T5-TEST-EPOCH" / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False), encoding="utf-8")
            text = lab.verdict_template("T5-TEST-EPOCH")
        finally:
            lab.BATCHES = old_batches
            shutil.rmtree(tmp, ignore_errors=True)
        m = re.search(r"\| P01 \| Тест \| R\+ \| (\w+) \((\d+)\) \|", text)
        self.assertIsNotNone(m, f"advisory-колонка пуста: {text!r}")
        want = self.sa.analyze(D1_POS, post_law=True)
        self.assertEqual((m.group(1), int(m.group(2))),
                         (want["advisory_band"], want["score"]),
                         "шаблон считает чужой профиль (дефолт legacy)")

    def test_legacy_equivalence_real_party(self):
        """До-LAW партия (T5-46, маркера нет): analyze(pos, post_law=False)
        == analyze(pos) на всех 33 слотах — фиксы не меняют legacy-путь;
        шаблон/таблица этих партий байт-в-байт."""
        contract = json.loads(
            (ROOT / "batches" / "T5-46" / "contract.json").read_text(
                encoding="utf-8"))
        for s in contract["slots"]:
            self.assertEqual(self.sa.analyze(s["pos"]),
                             self.sa.analyze(s["pos"], post_law=False),
                             f"{s['id']}: legacy-путь изменился")


if __name__ == "__main__":
    unittest.main()
