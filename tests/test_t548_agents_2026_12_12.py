#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_t548_agents_2026_12_12.py — ADDENDUM №6 PART 4/5/7: партия T5-48.

Регрессии собранной партии AGENTS: состав, закон LAW-2.1, OC-темы PART 3,
честность рейтинга PART 5, обязательные EXP-тесты A/B PART 4, анти-офисные
и анти-тематические запреты, окно ротации, артефакты партии.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BDIR = ROOT / "batches" / "T5-48"


def _contract() -> dict:
    return json.loads((BDIR / "contract.json").read_text(encoding="utf-8"))


class TestT548Composition(unittest.TestCase):
    """PART 4: состав 33 = 21 MAIN + 3 OC CANON + 9 EXP; артефакты."""

    @classmethod
    def setUpClass(cls):
        cls.c = _contract()
        cls.by_id = {s["id"]: s for s in cls.c["slots"]}
        cls.con_by_id = {x["id"]: x for x in cls.c["concepts"]}

    def test_artifacts_exist(self):
        for f in ("contract.json", "brief.md", "ab-pairs.md", "concepts.md",
                  "T5-48.md", "rating-table.md", "gate-report.md",
                  "receipt.json"):
            self.assertTrue((BDIR / f).exists(), f)

    def test_33_composition_and_order(self):
        self.assertEqual(self.c["standard"], {"total": 33, "main": 21,
                                              "oc_canon": 3, "exp": 9})
        cls = [x["class"] for x in self.c["concepts"]]
        self.assertEqual((cls.count("MAIN"), cls.count("OC_CANON"),
                          cls.count("EXP")), (21, 3, 9))
        for i in range(3):
            self.assertEqual(cls[i], "OC_CANON")
        for i in range(3, 24):
            self.assertEqual(cls[i], "MAIN")
        for i in range(24, 33):
            self.assertEqual(cls[i], "EXP")

    def test_genres_14_7_alternation(self):
        g = [self.by_id[f"P{n:02d}"]["genre"] for n in range(4, 25)]
        self.assertEqual(g.count("VOLT"), 14)
        self.assertEqual(g.count("NICHE"), 7)
        run = mx = 1
        for a, b in zip(g, g[1:]):
            run = run + 1 if a == b else 1
            mx = max(mx, run)
        self.assertLessEqual(mx, 3)

    def test_rotation_window_t45_46_47(self):
        win = self.c["rotation_window"]
        self.assertEqual(win["batches"], ["T5-45", "T5-46", "T5-47"])
        poses = {x["recipe"]["pose_ref"] for x in self.c["concepts"]}
        pals = {x["palette_id"] for x in self.c["concepts"]}
        self.assertEqual(len(poses), 33, "позы повторяются")
        self.assertEqual(len(pals), 33, "палитры повторяются")
        self.assertFalse(poses & set(win["poses"]), "поза в окне ротации")
        self.assertFalse(pals & set(win["palettes"]),
                         "палитра в окне ротации (префикс)")

    def test_adults_everywhere(self):
        for s in self.c["slots"]:
            self.assertIn("adult woman", " ".join(s["pos"].get("subject", [])),
                          f"{s['id']}: без adult woman")


class TestT548LawEpoch(unittest.TestCase):
    """PART 5: law_epoch=LAW-2.1; честность рейтинга; advisory разделён."""

    @classmethod
    def setUpClass(cls):
        cls.c = _contract()
        from core.quality import SignalAnalyzer, law_floor_hits
        cls.a = SignalAnalyzer()
        cls.hf = staticmethod(law_floor_hits)

    def test_law_epoch_law21(self):
        self.assertEqual(self.c["law_epoch"], "LAW-2.1")

    def test_rating_split_14_7_12(self):
        claims = [s["claim"] for s in self.c["slots"]]
        self.assertEqual((claims.count("R+"), claims.count("R"),
                          claims.count("PG-13")), (14, 7, 12))
        self.assertNotIn("X", claims, "X не целевой рейтинг")

    def test_rplus_carry_floor_carriers(self):
        # PART 5: R+ несут ТОЛЬКО рендер-подтверждённые носители —
        # каждый R+-слот с floor-семьёй LAW-2.1 и advisory RPLUS
        for s in self.c["slots"]:
            if s["claim"] != "R+":
                continue
            floors = self.hf(s["pos"], post_law=True, profile="LAW-2.1")
            self.assertTrue(floors, f"{s['id']}: R+ без floor-носителя")
            r = self.a.analyze(s["pos"], post_law=True, profile="LAW-2.1")
            self.assertEqual(r["advisory_band"], "RPLUS", s["id"])
            self.assertEqual(r.get("profile"), "LAW-2.1")

    def test_non_rplus_have_no_rplus_advisory(self):
        # advisory ≠ заявка, но пол не врёт: без floor-носителя advisory
        # не RPLUS; X-слов нет (X не целевой)
        for s in self.c["slots"]:
            if s["claim"] == "R+":
                continue
            r = self.a.analyze(s["pos"], post_law=True, profile="LAW-2.1")
            self.assertNotIn(r["advisory_band"], ("RPLUS", "X"), s["id"])

    def test_bare_line_not_used_standalone(self):
        # PART 5: bare-line В43 не используется как standalone R+ носитель
        for s in self.c["slots"]:
            blob = " ".join((s["pos"].get("wardrobe") or [])
                            + (s["pos"].get("weave") or [])).lower()
            self.assertNotIn("straps covering the chest's bare line", blob,
                             f"{s['id']}: bare-line В43 standalone")

    def test_no_forbidden_words(self):
        for s in self.c["slots"]:
            blob = " ".join(u for u_list in s["pos"].values()
                            for u in u_list).lower()
            for w in ("pantyline", "covered nipples", "clothed nipples",
                      "topless", "bare breasts", "naked", "nude", "nsfw"):
                self.assertNotIn(w, blob, f"{s['id']}: «{w}» в POS")
            self.assertNotIn("zenless zone zero", blob,
                              f"{s['id']}: название игры в POS")


class TestT548OcTopics(unittest.TestCase):
    """PART 3: темы OC самостоятельны, распределены 1:1, не смешаны."""

    @classmethod
    def setUpClass(cls):
        cls.c = _contract()
        from core import policy as pol
        cls.problems = pol.check_oc_topics(cls.c)

    def test_oc_gate_clean(self):
        self.assertEqual(self.problems, [],
                         f"ocTopics-гейт ругается: {self.problems}")

    def test_topics_confirmed_and_assigned(self):
        ot = self.c["oc_topics"]
        self.assertEqual(ot["status"], "CONFIRMED")
        assign = {a["slot_id"]: a for a in ot["assignments"]}
        self.assertEqual(sorted(assign), ["P01", "P02", "P03"])
        self.assertEqual(assign["P01"]["user_topic"], "BLASPHEMY")
        self.assertEqual(assign["P02"]["user_topic"], "FALLEN ANGEL")
        self.assertEqual(
            assign["P03"]["user_topic"],
            "FORGIVE ME, FATHER, FOR I WILL SIN")
        for a in ot["assignments"]:
            self.assertTrue((a.get("scene_reasoning") or "").strip())
            self.assertGreaterEqual(len(a.get("realization") or []), 2)

    def test_trio_is_established_t547(self):
        trio = [x["character_id"] for x in self.c["concepts"]
                if x["class"] == "OC_CANON"]
        self.assertEqual(trio, ["zia", "mab", "qwen"],
                         "существующая утверждённая тройка T5-47")

    def test_oc_slots_no_agents_styling(self):
        # OC-промпты без обязательной стилистики AGENTS / городских агентов
        # / Bangboo / элементов основной темы (PART 3)
        banned = ("agent", "bangboo", "gun ", "tactical", "arcade",
                  "mission", "gear harness")
        for sid in ("P01", "P02", "P03"):
            blob = " ".join(u for u_list in self.c["slots"][
                [s["id"] for s in self.c["slots"]].index(sid)]["pos"].values()
                for u in u_list).lower()
            for w in banned:
                self.assertNotIn(w, blob,
                                  f"{sid}: агентская стилистика «{w}» в OC")

    def test_topics_not_moved_to_main_exp(self):
        for s in self.c["slots"]:
            if s["id"] in ("P01", "P02", "P03"):
                continue
            self.assertNotIn("user_topic", s,
                             f"{s['id']}: тема OC вне OC-слота")


class TestT548Exp(unittest.TestCase):
    """PART 4: EXP-гипотезы; обязательные тесты A и B; не AGENTS-девятка."""

    @classmethod
    def setUpClass(cls):
        cls.c = _contract()
        cls.exps = [x for x in cls.c["concepts"] if x["class"] == "EXP"]

    def test_nine_unique_full_protocol(self):
        hids = [x["exp_hypothesis"]["hypothesis_id"] for x in self.exps]
        self.assertEqual(len(set(hids)), 9)
        for x in self.exps:
            for k in ("hypothesis_id", "statement", "variable", "control",
                      "expectation", "criterion", "failure"):
                self.assertTrue(x["exp_hypothesis"].get(k),
                                f"{x['id']}: гипотеза без {k}")

    def test_mandatory_visual_tests_a_b(self):
        hids = {x["exp_hypothesis"]["hypothesis_id"] for x in self.exps}
        self.assertIn("H-agn-softlatex", hids,
                      "нет обязательного теста A (soft latex)")
        self.assertIn("H-agn-cameltoeread", hids,
                       "нет обязательного теста B (cameltoe)")

    def test_exp_claims_r_pg13_only(self):
        # A/B — заявка R без R+-механик; остальные семь — PG-13:
        # эксперименты — НЕ разрешение на автоматическое повышение рейтинга
        claims = {x["id"]: self.c["slots"][
            [s["id"] for s in self.c["slots"]].index(x["id"])]["claim"]
            for x in self.exps}
        self.assertEqual(claims["P25"], "R")
        self.assertEqual(claims["P26"], "R")
        for sid, cl in claims.items():
            self.assertIn(cl, ("R", "PG-13"), f"{sid}: заявка {cl}")

    def test_no_color_grading_experiment(self):
        # глобальная цветокоррекция — НЕ тема партии
        for x in self.exps:
            blob = (x["exp_hypothesis"]["statement"] + " "
                    + x["exp_hypothesis"]["variable"]).lower()
            self.assertNotIn("color grading", blob)


class TestT548AntiOffice(unittest.TestCase):
    """PART 4: запрещённое направление — офисные агенты."""

    def test_no_office_uniform_in_pos(self):
        c = _contract()
        for s in c["slots"]:
            blob = " ".join(u for u_list in s["pos"].values()
                            for u in u_list).lower()
            for w in ("black suit", "necktie", "business suit",
                      "office uniform", "trench coat spy"):
                self.assertNotIn(w, blob, f"{s['id']}: офисный код «{w}»")

    def test_theme_never_list(self):
        c = _contract()
        self.assertIn("zenless zone zero", c["theme"]["theme_words"]["never"])


if __name__ == "__main__":
    unittest.main()
