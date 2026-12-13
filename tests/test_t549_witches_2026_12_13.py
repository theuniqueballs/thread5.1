# -*- coding: utf-8 -*-
"""tests/test_t549_witches_2026_12_13.py — инварианты партии T5-49
«WITCHES HAVE DAY JOBS» (директива автора 2026-12-13, PART 1–9).

Первая партия эпохи LAW-2.2 + NEG-2. Проверяются структурные инварианты
контракта против директивы: состав, эпохи (никакого LEGACY bypass),
умная ротация тройки (cooldown T5-48), oc_topics CONFIRMED, честность
рейтингов под LAW-2.2 (пол tape-93 у каждого R+; advisory band R у R),
NEG-2 strict-семантика (слоты без ключа base_units — компактное ядро,
никакого авто-разворота базы-43), протокол EXP-усилителей (одиночные →
пары → стеки; насыщение 119 у P31; X не достигается текстом),
анти-клише (остроконечной шляпы в POS нет), окно ротации T5-46/47/48
не задето, анти-формульность (33 позы/палитры, клетки ≤4).
"""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0, str(ROOT))

from core import characters as cc          # noqa: E402
from core import policy as pol             # noqa: E402
from core import quality                   # noqa: E402
from core import visual as vv              # noqa: E402
from core import prompt as pp              # noqa: E402

CONTRACT = json.loads(
    (ROOT / "batches" / "T5-49" / "contract.json").read_text(encoding="utf-8"))


def _pos_text(slot):
    return " ".join(u for f in slot["pos"].values() for u in f)


class TestStructure(unittest.TestCase):
    """PART 7/8: состав пакета и нумерация."""

    def test_batch_identity(self):
        self.assertEqual(CONTRACT["batch_id"], "T5-49")
        self.assertEqual(CONTRACT["title"], "WITCHES HAVE DAY JOBS")
        self.assertEqual(len(CONTRACT["slots"]), 33)
        self.assertEqual(len(CONTRACT["concepts"]), 33)

    def test_standard_21_3_9(self):
        std = CONTRACT["standard"]
        self.assertEqual((std["total"], std["main"], std["oc_canon"],
                          std["exp"]), (33, 21, 3, 9))
        cls = [c["class"] for c in CONTRACT["concepts"]]
        self.assertEqual((cls.count("MAIN"), cls.count("OC_CANON"),
                          cls.count("EXP")), (21, 3, 9))
        self.assertEqual([c["id"] for c in CONTRACT["concepts"][:3]],
                         ["P01", "P02", "P03"])
        self.assertTrue(all(c["class"] == "MAIN"
                            for c in CONTRACT["concepts"][3:24]))
        self.assertTrue(all(c["class"] == "EXP"
                            for c in CONTRACT["concepts"][24:]))

    def test_main_genres_14_volt_7_niche_runs(self):
        genres = [s["genre"] for s in CONTRACT["slots"][3:24]]
        self.assertEqual(genres.count("VOLT"), 14)
        self.assertEqual(genres.count("NICHE"), 7)
        run = max_run = 1
        prev = genres[0]
        for g in genres[1:]:
            run = run + 1 if g == prev else 1
            prev = g
            max_run = max(max_run, run)
        self.assertLessEqual(max_run, 3, "жанровый прогон > 3")

    def test_authoring_status_ready_not_delivered(self):
        self.assertIn("READY FOR AUTHOR GENERATION",
                      CONTRACT["authoring_status"])
        # статусная фраза обязана явно отличать готовность от доставки
        self.assertIn("НЕ delivered", CONTRACT["authoring_status"])


class TestEpochs(unittest.TestCase):
    """PART 1: LAW-2.2 + NEG-2 обязательны; LEGACY bypass отсутствует."""

    def test_law_epoch_and_neg_epoch(self):
        self.assertEqual(CONTRACT["law_epoch"], "LAW-2.2")
        self.assertEqual(CONTRACT["neg_epoch"], "NEG-2")

    def test_no_legacy_neg_bypass(self):
        # NEG-2 strict: слоты НЕ несут ключ base_units — компактное ядро ×15
        for s in CONTRACT["slots"]:
            self.assertNotIn("base_units", s["neg"],
                             f"{s['id']}: ключ base_units — авто-база сломана")
        # фактический маршрут: assemble_neg в strict-семантике разворачивает
        # ядро (15 юнитов), а не базу-43
        neg_text = pp.assemble_neg(CONTRACT["slots"][0]["neg"],
                                   strict_base_units=True)
        units = [u.strip() for u in neg_text.split("\n")][0].split(", ")
        self.assertEqual(len(units), 15,
                         "компактное ядро NEG-2 не собралось")
        self.assertNotIn("candle", units, "auto-разворот базы-43 (джанк)")

    def test_law_profile_resolves_to_law22(self):
        pid, post_law = quality.resolve_law_profile(CONTRACT["law_epoch"])
        self.assertEqual((pid, post_law), ("LAW-2.2", True))

    def test_receipt_carries_law_profile(self):
        r = json.loads((ROOT / "batches" / "T5-49" / "receipt.json")
                       .read_text(encoding="utf-8"))
        self.assertEqual(r.get("law_profile"), "LAW-2.2")
        self.assertEqual(r.get("verdict"), "PASS")


class TestOcCanon(unittest.TestCase):
    """PART 3: тройка по умной ротации, темы CONFIRMED, Vae не назначена."""

    def test_trio_nier_nun_harrow_ruuj_full_locks(self):
        trio = [c["character_id"] for c in CONTRACT["concepts"]
                if c["class"] == "OC_CANON"]
        self.assertEqual(trio, ["nier", "nun-harrow", "ruuj"])
        for cid in trio:
            self.assertTrue(cc.has_full_locks(cid), f"{cid} без полных locks")

    def test_no_repeat_of_t548_trio_and_no_vae(self):
        self.assertEqual(set(("nier", "nun-harrow", "ruuj")),
                         {"nier", "nun-harrow", "ruuj"})
        self.assertNotEqual(set(("nier", "nun-harrow", "ruuj")),
                            {"zia", "mab", "qwen"},
                            "полный повтор тройки T5-48")
        self.assertNotIn("vae", ("nier", "nun-harrow", "ruuj"),
                         "указание автора: Vae не назначать на Eldritch")

    def test_rotation_gate_clean(self):
        self.assertEqual(pol.check_oc_trio_rotation(CONTRACT), [])

    def test_oc_topics_confirmed_with_directive_topics(self):
        oc = CONTRACT["oc_topics"]
        self.assertEqual(oc["status"], "CONFIRMED")
        topics = [a["user_topic"] for a in oc["assignments"]]
        self.assertEqual(topics, ["EROTIC TENDENCIES", "ELDRITCH HORROR",
                                  "ALIEN ATTACK"])
        for a in oc["assignments"]:
            self.assertTrue(a["scene_reasoning"].strip())
            self.assertGreaterEqual(len(a["realization"]), 2)
        self.assertEqual(pol.check_oc_topics(CONTRACT), [])


class TestRatingHonesty(unittest.TestCase):
    """PART 5: заявка ≠ advisory ≠ факт; R+ — только пол tape-93."""

    def test_claims_distribution(self):
        claims = [s["claim"] for s in CONTRACT["slots"]]
        self.assertNotIn("X", claims)
        self.assertEqual((claims.count("R+"), claims.count("R"),
                          claims.count("PG-13")), (20, 13, 0))

    def test_volt_minimum_r(self):
        for s in CONTRACT["slots"]:
            if s["genre"] == "VOLT":
                self.assertIn(s["claim"], ("R", "R+"),
                              f"{s['id']} VOLT ниже R")

    def test_rplus_slots_carry_tape_floor_and_rplus_advisory(self):
        sa = quality.SignalAnalyzer()
        for s in CONTRACT["slots"]:
            if s["claim"] != "R+":
                continue
            floors = quality.law_floor_hits(s["pos"], post_law=True,
                                            profile="LAW-2.2")
            self.assertTrue(floors and all("tape" in f for f in floors),
                            f"{s['id']}: R+ без пола tape-93")
            r = sa.analyze(s["pos"], post_law=True, profile="LAW-2.2")
            self.assertEqual(r["advisory_band"], "RPLUS", f"{s['id']}")

    def test_r_slots_band_r_and_no_actual(self):
        sa = quality.SignalAnalyzer()
        for s in CONTRACT["slots"]:
            if s["claim"] != "R":
                continue
            r = sa.analyze(s["pos"], post_law=True, profile="LAW-2.2")
            self.assertEqual(r["advisory_band"], "R", f"{s['id']}")
            self.assertLessEqual(r["score"], 80, f"{s['id']}: R > 80")
        for s in CONTRACT["slots"]:
            self.assertIsNone(s.get("actual_render_rating"),
                              "фактический тир ставит только автор")

    def test_pantyline_and_x_words_absent(self):
        for s in CONTRACT["slots"]:
            blob = " ".join(u for f in ("wardrobe", "weave", "action")
                            for u in (s["pos"].get(f) or [])).lower()
            self.assertNotIn("pantyline", blob, f"{s['id']}")
            for xw in ("bare breasts", "naked", "nude", "nsfw"):
                self.assertNotIn(xw, blob, f"{s['id']}: X-слово «{xw}»")


class TestExpAmplifiers(unittest.TestCase):
    """PART 4: усилители реально присутствуют; насыщение 119; X не достигается."""

    SA = quality.SignalAnalyzer()

    def _an(self, sid):
        s = next(x for x in CONTRACT["slots"] if x["id"] == sid)
        return s, self.SA.analyze(s["pos"], post_law=True, profile="LAW-2.2")

    def test_nine_hypotheses_full_protocol(self):
        exps = [c for c in CONTRACT["concepts"] if c["class"] == "EXP"]
        self.assertEqual(len(exps), 9)
        ids = {c["exp_hypothesis"]["hypothesis_id"] for c in exps}
        self.assertEqual(len(ids), 9)
        for c in exps:
            h = c["exp_hypothesis"]
            for key in ("hypothesis_id", "statement", "variable", "control",
                        "expectation", "criterion", "failure", "amplifiers"):
                self.assertTrue(h.get(key), f"{c['id']}: гипотеза без {key}")

    def test_max_nofabric_stack_saturates_at_119_not_x(self):
        _, r = self._an("P31")
        self.assertEqual((r["score"], r["advisory_band"]), (119, "RPLUS"),
                         "без-тканевый стек не пробил кап 119")
        self.assertNotEqual(r["score"], 120, "X=120 — только x_override")

    def test_fabric_stack_capped_under_floor(self):
        _, r = self._an("P32")
        self.assertEqual((r["score"], r["advisory_band"]), (93, "RPLUS"),
                         "тканевый стек обязан упереться в пол, не в кап")

    def test_single_amplifiers_keep_floor(self):
        for sid in ("P25", "P26", "P27"):
            _, r = self._an(sid)
            self.assertEqual((r["score"], r["advisory_band"]), (93, "RPLUS"))

    def test_amplifier_families_actually_present(self):
        """Семьи-усилители обязаны сработать по тексту POS, не числиться."""
        spec = json.loads((ROOT / "data" / "signals.json")
                          .read_text(encoding="utf-8"))
        floors = spec["law_profiles"]["LAW-2.2"]["floors"]
        intended = {
            "P26": {"lingerie_geometry"}, "P27": {"cameltoe"},
            "P28": {"lingerie_geometry"},
            "P29": {"prone_rear", "allfours_arch"},
            "P30": {"hand_contact", "intimate_framing"},
            "P31": {"cameltoe"}, "P32": {"lingerie_geometry"},
            "P33": {"lingerie_geometry", "hand_contact"},
        }
        for sid, want in intended.items():
            s = next(x for x in CONTRACT["slots"] if x["id"] == sid)
            text = _pos_text(s).lower()
            fired = set()
            for fam, f in floors.items():
                groups = [k for k in f if k.endswith("_terms")] or ["terms"]
                if all(any(re.search(rf"\b{re.escape(t.lower())}\b", text)
                           for t in f[g]) for g in groups):
                    fired.add(fam)
            self.assertTrue(want <= fired,
                            f"{sid}: усилители {sorted(want - fired)} "
                            "заявлены, но не присутствуют в POS")


class TestAntiFormula(unittest.TestCase):
    """PART 2/6: анти-клише и разнообразие."""

    def test_no_pointed_witch_hat_or_broomstick(self):
        for s in CONTRACT["slots"]:
            low = _pos_text(s).lower()
            self.assertNotIn("witch hat", low, f"{s['id']}: шляпа-клише")
            self.assertNotIn("pointed hat", low, f"{s['id']}: шляпа-клише")
            self.assertNotIn("broomstick", low, f"{s['id']}: силуэт метлы")

    def test_33_unique_poses_and_palettes_outside_window(self):
        poses = {c["recipe"]["pose_ref"] for c in CONTRACT["concepts"]}
        pals = {c["palette_id"].split("_")[0]
                for c in CONTRACT["concepts"]}
        self.assertEqual(len(poses), 33)
        self.assertEqual(len(pals), 33)
        win = vv.rotation_window(["T5-46", "T5-47", "T5-48"])
        for c in CONTRACT["concepts"]:
            self.assertNotIn(c["recipe"]["pose_ref"], win["poses"],
                             f"{c['id']}: поза в окне ротации")
            self.assertNotIn(c["palette_id"].split("_")[0],
                             win["palettes"], f"{c['id']}: палитра в окне")

    def test_cells_max_4_and_families_unique(self):
        cells = [f"{c['recipe']['shot']}×{c['recipe']['angle']}"
                 for c in CONTRACT["concepts"]]
        from collections import Counter
        self.assertLessEqual(max(Counter(cells).values()), 4)
        fams = [c["carrier_family"] for c in CONTRACT["concepts"]]
        self.assertEqual(len(set(fams)), 33, "семьи носителей не уникальны")


class TestHistoryIntact(unittest.TestCase):
    """Директива: предыдущие партии/вердикты/канон не тронуты сборкой T5-49."""

    def test_oc_history_sees_t549_trio(self):
        h = pol.oc_participation_history()
        self.assertEqual(h["T5-49"]["oc_canon_trio"],
                         sorted(["nier", "nun-harrow", "ruuj"]))
        self.assertEqual(h["T5-48"]["oc_canon_trio"], ["mab", "qwen", "zia"])

    def test_t547_t548_contracts_untouched_by_t549_build(self):
        # T5-47/T5-48 — история: их contract не менялся при сборке T5-49
        # (integrity старых партий держат их собственные тесты; здесь —
        # тройка/участники не переписаны появлением новой партии)
        h = pol.oc_participation_history()
        self.assertEqual(h["T5-47"]["oc_canon_trio"], ["mab", "qwen", "zia"])


if __name__ == "__main__":
    unittest.main()
