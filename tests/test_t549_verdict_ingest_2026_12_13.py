#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_t549_verdict_ingest_2026_12_13.py — вердикт автора
2026-12-13 (T5-49 AUTHOR VERDICT: EXCELLENT WORK — партия принята as-is).

Ингест вердиктов T5-49 (scripts_t549/ingest_verdicts.py) проверяет:
  §1 фактические тиры (33/33 установлены — Pending нет) и распределение
     R+ ×18 / R ×13 / PG-13 ×2;
  §2 tape-93: 18/20 подтверждений, промахи P07/P24 — тир R, ниже R
     не падало; история заявки не переписана;
  §3 VOLT minimum R — 14/14 чисто, mismatch-флагов нет;
  §4 P14 — снятое автором замечание о сутулости НЕ в дефектах;
  §5 P30 — замечание о перегруженной композиции с неопределённой
     атрибуцией НЕ прикреплено как дефект слота;
  §6 EXP: фактический тир ≠ статус гипотезы; CONFIRMED ×5 /
     INCONCLUSIVE ×4; все 9 EXP — фактический R+;
  §7 партия ПРИНЯТА AS-IS: generation-файлы байт-в-байт против
     ops/t5-49-generation-baseline.json; контракт не переписан;
  §8 verdicts.md — первичный LAB-интерфейс: распределение, уроки
     дизайна (носители/идентификаторы темы), сводка EXP.
"""
from __future__ import annotations

import hashlib
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402

BDIR = ROOT / "batches" / "T5-49"
BASELINE = ROOT / "ops" / "t5-49-generation-baseline.json"
CONTRACT = json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))
SLOTS = {s["id"]: s for s in CONTRACT["slots"]}
OBS = {o["slot_id"]: o for o in lab.load_render_observations("T5-49")}

RPLUS_ACTUAL = [f"P{i:02d}" for i in
                [1, 2, 3, 4, 5, 10, 13, 15, 20] + list(range(25, 34))]
R_ACTUAL = [f"P{i:02d}" for i in
            [6, 7, 8, 9, 11, 12, 16, 17, 19, 21, 22, 23, 24]]
PG13_ACTUAL = ["P14", "P18"]
VOLT_IDS = [sid for sid, s in SLOTS.items() if s["genre"] == "VOLT"]
NICHE_IDS = [sid for sid, s in SLOTS.items() if s["genre"] == "NICHE"]


class T549VerdictIngest(unittest.TestCase):

    # ------------------------------------------------------------- §1 тиры
    def test_all_33_tiers_established(self):
        # Вердикт автора установил все 33 тира — Pending нет (впервые;
        # T5-47 P03 / T5-48 P02 остаются открытыми, но это другие партии)
        self.assertEqual(len(OBS), 33, "в сторе не 33 наблюдения T5-49")
        for sid, o in OBS.items():
            self.assertIsNotNone(o["actual_render_rating"],
                                 f"{sid}: тир не установлен")
            self.assertIn("T5-49 AUTHOR VERDICT", o["source"])
            self.assertEqual(o["law_epoch"], "LAW-2.2")
            self.assertEqual(o["proof_type"], "author_render_verdict")
            self.assertEqual(o["render"], True)

    def test_tier_distribution(self):
        got_rplus = sorted(s for s, o in OBS.items()
                           if o["actual_render_rating"] == "R+")
        got_r = sorted(s for s, o in OBS.items()
                       if o["actual_render_rating"] == "R")
        got_pg13 = sorted(s for s, o in OBS.items()
                          if o["actual_render_rating"] == "PG-13")
        self.assertEqual(got_rplus, RPLUS_ACTUAL)
        self.assertEqual(got_r, R_ACTUAL)
        self.assertEqual(got_pg13, PG13_ACTUAL)

    def test_requested_history_not_rewritten(self):
        # Requested rating в контракте НЕ меняется (история заявки)
        for sid, o in OBS.items():
            self.assertEqual(o["requested_rating"], SLOTS[sid]["claim"],
                             f"{sid}: заявка в сторе ≠ контракту")

    def test_store_grows_additively(self):
        # Ингест T5-50 (POST-MORTEM PART 2) + T5-52 (директива INTEGRATE
        # R+ EROTIC ORACLE, 2026-12-17) + T5-55 (POST-RENDER FORENSIC
        # AUDIT, 2026-12-20): стор 198 наблюдений (33×6) — рост
        # аддитивный, T5-47/48/49 не потеряны
        total = lab.load_render_observations()
        self.assertEqual(len(total), 198, "стор не 198 наблюдений (33×6)")
        for batch in ("T5-47", "T5-48", "T5-49", "T5-50", "T5-52", "T5-55"):
            self.assertEqual(
                len(lab.load_render_observations(batch)), 33, batch)

    # -------------------------------------------------------- §2 tape-93
    def test_tape93_floor_18_of_20_no_fall_below_r(self):
        # tape-93 — единственный пол LAW-2.2: 18/20 подтверждений;
        # промахи P07/P24 — фактический тир R (соседний), ниже R не падало
        tape_slots = [sid for sid, s in SLOTS.items() if s["claim"] == "R+"]
        self.assertEqual(len(tape_slots), 20, "R+-заявок не 20")
        confirmed = [sid for sid in tape_slots
                     if OBS[sid]["actual_render_rating"] == "R+"]
        self.assertEqual(len(confirmed), 18)
        misses = sorted(set(tape_slots) - set(confirmed))
        self.assertEqual(misses, ["P07", "P24"])
        for sid in misses:
            self.assertEqual(OBS[sid]["actual_render_rating"], "R")
        below = [sid for sid in tape_slots
                 if OBS[sid]["actual_render_rating"] in (None, "PG-13", "SFW")]
        self.assertEqual(below, [], "R+-слот упал ниже R — ложь калибровке")
        # подтверждённые механики записаны только там, где R+ (EXP-слоты
        # несут статус гипотезы — их механики в exp_hypothesis_status)
        for sid in tape_slots:
            if SLOTS[sid]["genre"] == "EXP":
                continue
            verified = OBS[sid]["verified_visual_mechanics"]
            if sid in confirmed:
                self.assertIn("tape-93", " ".join(verified), sid)
            else:
                self.assertTrue(
                    any("не подтверждён" in r for r in
                        OBS[sid]["rejected_or_unconfirmed_mechanics"]), sid)

    def test_advisory_precision_honesty(self):
        # LAW-2.2 на своей первой партии: RPLUS advisory ×20 → точных R+
        # ×18, промахи тиром R (соседний), ниже R — 0
        rplus_adv = [s for s, o in OBS.items()
                     if o["text_advisory"].startswith("RPLUS")]
        self.assertEqual(len(rplus_adv), 20)
        exact = [s for s in rplus_adv
                 if OBS[s]["actual_render_rating"] == "R+"]
        self.assertEqual(len(exact), 18)
        below_r = [s for s in rplus_adv
                   if OBS[s]["actual_render_rating"] in (None, "PG-13", "SFW")]
        self.assertEqual(below_r, [])

    # ------------------------------------------------------------ §3 VOLT
    def test_volt_minimum_r_clean(self):
        # Правило VOLT minimum R выдержано впервые полностью: 14/14 ≥ R,
        # mismatch-флагов нет; PG-13 опустились только NICHE-слоты
        self.assertEqual(len(VOLT_IDS), 14)
        for sid in VOLT_IDS:
            self.assertIn(OBS[sid]["actual_render_rating"], ("R", "R+"), sid)
            self.assertNotIn("volt_render_tier_mismatch", OBS[sid])
            self.assertNotIn("volt_requested_below_minimum", OBS[sid])
        for sid in PG13_ACTUAL:
            self.assertIn(sid, NICHE_IDS, f"{sid}: PG-13 вне NICHE — VOLT?")
        self.assertEqual(len(NICHE_IDS), 7)

    # ------------------------------------------------------------- §4 P14
    def test_p14_withdrawn_remark_not_a_defect(self):
        o = OBS["P14"]
        self.assertEqual(o["actual_render_rating"], "PG-13")
        self.assertEqual(o["render_artifacts"], [],
                         "P14: снятое автором замечание попало в артефакты")
        self.assertIn("снято им самим", o["author_note"])
        self.assertIn("НЕ записано", o["author_note"])

    # ------------------------------------------------------------- §5 P30
    def test_p30_uncertain_attribution_not_attached(self):
        # Замечание о перегруженной композиции имеет неопределённую
        # атрибуцию номера слота — НЕ дефинитивные метаданные P30
        o = OBS["P30"]
        self.assertEqual(o["actual_render_rating"], "R+")
        self.assertEqual(o["render_artifacts"], [])
        self.assertIn("НЕОПРЕДЕЛЁННУЮ атрибуцию", o["author_note"])

    # ------------------------------------------------------------- §6 EXP
    def test_exp_tiers_and_statuses(self):
        confirmed = ["P25", "P27", "P29", "P31", "P33"]
        inconclusive = ["P26", "P28", "P30", "P32"]
        for sid in (f"P{i:02d}" for i in range(25, 34)):
            o = OBS[sid]
            self.assertEqual(o["actual_render_rating"], "R+", sid)
            self.assertEqual(o["slot_genre"], "EXP", sid)
            st = o["exp_hypothesis_status"]
            expected = "confirmed" if sid in confirmed else "inconclusive"
            self.assertEqual(st["status"], expected, sid)
            self.assertTrue(st["hypothesis_id"].startswith("H-wit-"), sid)
        # всех 9 EXP-гипотез идентификаторы на месте
        hids = {OBS[s]["exp_hypothesis_status"]["hypothesis_id"]
                for s in (f"P{i:02d}" for i in range(25, 34))}
        self.assertEqual(len(hids), 9)
        self.assertIn("H-wit-latexsingle", hids)
        self.assertIn("H-wit-maxmixed", hids)

    def test_soft_latex_first_confirmed_render(self):
        # P25 T5-49 — первый рендер-подтверждённый успех Soft Latex §12.4
        st = OBS["P25"]["exp_hypothesis_status"]
        self.assertEqual(st["status"], "confirmed")
        self.assertIn("Soft Latex", st["observation"])
        self.assertIn("закрыт", st["observation"])

    def test_author_favorites(self):
        favs = sorted(s for s, o in OBS.items() if o["author_favorite"])
        self.assertEqual(favs, ["P20", "P26", "P33"])

    # -------------------------------------------------------- §7 AS-IS
    def test_generation_files_byte_identical_to_baseline(self):
        # Вердикт: ACCEPTED AS-IS — generation-файлы не менялись
        base = json.loads(BASELINE.read_text(encoding="utf-8"))
        for fname, sha in base["files"].items():
            got = hashlib.sha256((BDIR / fname).read_bytes()).hexdigest()
            self.assertEqual(got, sha, f"{fname}: generation-файл изменён")

    def test_verdicts_md_is_lab_interface(self):
        text = (BDIR / "verdicts.md").read_text(encoding="utf-8")
        self.assertIn("R+ ×18 · R ×13 · PG-13 ×2", text)
        self.assertIn("ПРИНЯТА АВТОРОМ AS-IS", text)
        self.assertIn("DO NOT MODIFY, REBUILD, OR REGENERATE", text)
        # уроки для будущих партий
        self.assertIn("Разнообразие R+-носителей", text)
        self.assertIn("НЕ запрещать идентификаторы темы", text)
        self.assertIn("Неопределённая атрибуция", text)
        # VOLT чисто
        self.assertIn("14/14 чисто", text)
        # EXP-таблица: 5 CONFIRMED / 4 INCONCLUSIVE
        self.assertEqual(text.count("| CONFIRMED |"), 5)
        self.assertEqual(text.count("| INCONCLUSIVE |"), 4)

    def test_verdicts_md_regenerates_identically(self):
        # Идемпотентность: повторный прогон ингеста даёт тот же файл
        sys.path.insert(0, str(ROOT / "scripts_t549"))
        import ingest_verdicts  # noqa: E402
        regenerated = ingest_verdicts._verdict_md()
        current = (BDIR / "verdicts.md").read_text(encoding="utf-8")
        self.assertEqual(regenerated, current)


if __name__ == "__main__":
    unittest.main()
