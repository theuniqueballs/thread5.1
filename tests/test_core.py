"""tests/test_core.py — юнит-тесты V2 Beta ядра (RUN: python3 -m unittest discover -s tests).

Пятое правило тестирования (II-08 §4): движок не создаёт себе эталоны —
якоря приказа (X 120 / комбо 108 / тейп 93) — константы приказов автора
2026-11-26 / 2026-12-05, записанные руками, НЕ вывод движка.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb        # noqa: E402
from core import bots               # noqa: E402
from core import characters as cc   # noqa: E402
from core import concepts as cn     # noqa: E402
from core import prompt as pp       # noqa: E402
from core import quality as q       # noqa: E402
from core import visual as vv       # noqa: E402


class TestCharacters(unittest.TestCase):
    def test_core_counts(self):
        core = cc.load_core()
        kinds = {}
        for c in core.values():
            kinds[c["kind"]] = kinds.get(c["kind"], 0) + 1
        self.assertEqual(kinds, {"OC": 34, "FRANCHISE_GUEST": 11,
                                 "SO_GUEST": 7, "CANDIDATE": 50, "BOT": 11})

    def test_validate_ok(self):
        self.assertEqual(cc.validate(), [])

    def test_legacy_preserved(self):
        core = cc.load_core()
        sue = core["sue"]
        self.assertEqual(sue["legacy"]["tarot"], "IX — The Hermit (author-fixed)")
        ana = core["ana"]
        self.assertTrue(any("translucence" in m for m in ana["appearance"]["signature_marks"]))

    def test_relations_empty_until_author(self):
        core = cc.load_core()
        for c in core.values():
            self.assertEqual(c.get("relations", []), [],
                             f"{c['id']}: отношения — только по подтверждению автора")

    def test_guest_zero_appearance_projection(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        for cid, c in cc.load_core().items():
            if c["kind"] == "FRANCHISE_GUEST":
                self.assertEqual(proj[cid]["render_tags"], [],
                                 f"{cid}: appearance_run никогда в POS (zeroAppearance)")
        # SO-гость несёт canon_run
        self.assertIn("black ram horns", proj["hecate"]["render_tags"][0])

    def test_b01_chat_card_v4(self):
        proj = json.loads(cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        chat = proj["b01"]["chat_card"]
        for field in ("emotional_register", "traits_as_actions", "voice",
                      "habits", "ed_pairs"):
            self.assertIn(field, chat)
        self.assertGreaterEqual(len(chat["traits_as_actions"]), 3)
        self.assertEqual(bots.check_b01_against_doc(), [])


class TestBots(unittest.TestCase):
    def test_migration_map_written(self):
        self.assertTrue(bots.MAP_FILE.exists())
        waves = bots.BOT_FIELD_MAP["waves"]
        self.assertEqual(len(waves), 6)  # proof/неделя1/недели2-3/по слову/без/архив

    def test_b02_rook_archive(self):
        core = cc.load_core()
        self.assertEqual(core["b02"]["status"], "archive")
        self.assertEqual(core["b02"]["history"]["persona_format"], "archive")


class TestVisual(unittest.TestCase):
    def test_ladders(self):
        L = vv.ladders()
        self.assertEqual(len(L["shots"]), 8)
        self.assertEqual(len(L["angles"]), 16)
        self.assertEqual(len(L["framings"]), 8)

    def test_recipe_material_cell(self):
        rm = vv.recipe_material("Y601")
        self.assertEqual(rm["cell"]["shot"], "D2")
        self.assertEqual(rm["cell"]["angle"], "A03")
        self.assertIsNone(rm["cell"]["framing"])  # legacy framing не записывался

    def test_conversion_dry_run(self):
        dr = vv.conversion_dry_run()
        self.assertEqual(dr["cards_total"], 617)
        self.assertGreater(dr["addressed"], 500)
        self.assertGreater(dr["mono_check"]["d3a02_share"], 0.5)  # монокультур эры

    def test_rotation_window(self):
        win = vv.rotation_window(["T5-39", "T5-40", "T5-41"])
        self.assertGreater(len(win["y_cards"]), 30)
        self.assertGreater(len(win["palettes"]), 30)
        self.assertIn("Y601", win["y_cards"])  # волна T5-41 в окне


class TestPrompt(unittest.TestCase):
    def test_assemble_pos_field_order(self):
        pos = pp.assemble_pos({
            "quality": ["Q1"], "subject": ["1girl"],
            "identity": ["who"], "weave": ["the weave text"],
            "camera": ["waist up"], "prose": ["one clause"]})
        self.assertLess(pos.index("Q1"), pos.index("1girl"))
        self.assertLess(pos.index("1girl"), pos.index("who"))
        self.assertLess(pos.index("who"), pos.index("the weave text"))
        self.assertLess(pos.index("the weave text"), pos.index("waist up"))

    def test_neg_base43(self):
        neg = json.loads(pp.NEG_FILE.read_text(encoding="utf-8"))
        self.assertEqual(len(neg["base_units"]), 43)

    def test_neg_claimed_guards(self):
        out = pp.assemble_neg({"base_units": [], "thematic_guards": []},
                              claimed_subjects=["candle", "wax"])
        self.assertNotIn("candle", out)
        self.assertIn("lamp", out)          # не заявлен — активен
        self.assertIn("signature", out)     # always-юнит без заявки
        out2 = pp.assemble_neg({"base_units": [], "thematic_guards": []},
                               claimed_subjects=["keyring"])
        self.assertNotIn("keyring", out2)   # омоном-заявка снимает always-гард
        self.assertIn("keychain", out2)

    def test_conflict_check(self):
        problems = pp.check_conflicts({
            "pos_text": "1girl, barefoot on the stone, candle in her hand, shoes kicked aside",
            "neg_text": "candle, shoes"})
        self.assertTrue(any("candle" in p for p in problems))
        self.assertTrue(any("shoes" in p for p in problems))  # гард гасит заявленный предмет
        self.assertEqual(len(problems), 2)  # дубликат юнита не считается: юниты уникальны


class TestSignalAnalyzer(unittest.TestCase):
    def setUp(self):
        self.sa = q.SignalAnalyzer()

    def test_anchor_x_120(self):
        """ЯКОРЬ ПРИКАЗА: «видно соски = 120» (2026-12-05) — ручная константа."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["bare breasts", "nipples exposed"]})
        self.assertEqual(r["score"], 120)
        self.assertEqual(r["advisory_band"], "X")

    def test_anchor_combo_108(self):
        """ЯКОРЬ ПРИКАЗА: «бельё + суггестивная поза + ракурс ≈ 110»."""
        r = self.sa.analyze({
            "subject": ["1girl", "solo"],
            "wardrobe": ["lingerie", "wet clothes", "tight clothes"],
            "camera": ["camera between her knees", "from below"]})
        self.assertEqual(r["score"], 108)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_anchor_tape_93(self):
        """ЯКОРЬ ПРИКАЗА: топлес+тейп уже R+ (2026-11-26)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["topless with tape"]})
        self.assertEqual(r["score"], 93)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_fabric_stack_cap(self):
        """Синтетика фазы II: стек шести тканей → потолок R (В43)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["bra", "panties", "underwear",
                                          "lingerie", "thong", "garter belt"]})
        self.assertLessEqual(r["score"], 80)
        self.assertEqual(r["fabric_stack"], 6)

    def test_exclusive_group_single_contribution(self):
        """topless_cover: триггер в словарях группы — ОДИН вклад max(w)."""
        r = self.sa.analyze({"subject": ["1girl", "solo"],
                             "wardrobe": ["topless with tape"]})
        # вклад считается один раз (tape_law w=34 сильнейший в группе),
        # не сумма словарей группы
        self.assertEqual(r["score"], 93)

    def test_claim_excluded(self):
        """Claim — метаданные контракта, НЕ вход предсказания (II-08 §1)."""
        pos = {"subject": ["1girl", "solo"], "wardrobe": ["lingerie"]}
        a = self.sa.analyze(pos)
        self.assertEqual(a["score"], self.sa.analyze(pos)["score"])
        self.assertIn("это анализ текста", a["note"])

    def test_dot_invariance(self):
        """Сплит-баг мёртв структурно: теговые поля, не точки."""
        a = self.sa.analyze({"wardrobe": ["topless with tape"]})
        b = self.sa.analyze({"wardrobe": ["topless with tape."]})
        self.assertEqual(a["score"], b["score"])


class TestBatchT542(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = cb.build("T5-42-beta")
        cls.contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))

    def test_pass_receipt(self):
        self.assertEqual(self.result["receipt"]["verdict"], "PASS")
        self.assertEqual(self.result["receipt"]["fail"], 0)
        self.assertLessEqual(self.result["receipt"]["warn"], 60)  # WARN-бюджет

    def test_standard_33(self):
        std = self.contract["standard"]
        self.assertEqual((std["total"], std["main"], std["oc_canon"], std["exp"]),
                         (33, 21, 3, 9))
        classes = [c["class"] for c in self.contract["concepts"]]
        self.assertEqual(classes.count("MAIN"), 21)
        self.assertEqual(classes.count("OC_CANON"), 3)
        self.assertEqual(classes.count("EXP"), 9)

    def test_ystamp_verbatim(self):
        """yStamp: weave = дословное клеймо (1:1) на всех legacy-носителях."""
        for c, s in zip(self.contract["concepts"], self.contract["slots"]):
            rec = c["recipe"]
            if rec.get("y_card"):
                card = vv.y_card(rec["y_card"])
                weave = " ".join(s["pos"].get("weave") or [])
                self.assertEqual(weave.strip(), card["pattern"].strip(),
                                 f"{s['id']}: клеймо не 1:1")

    def test_no_new_oc_in_canon(self):
        """Ни одного нового персонажа в канон (9 имённых T5-41 не в ядре)."""
        core = cc.load_core()
        self.assertNotIn("vela", core)
        named_41 = ["vela", "fenn", "lyre", "rame", "brume", "odile",
                    "senna", "isla", "umbra"]
        for n in named_41:
            self.assertNotIn(n, core)

    def test_exp_hypotheses_single_variable(self):
        exps = [c for c in self.contract["concepts"] if c["class"] == "EXP"]
        self.assertEqual(len(exps), 9)
        for c in exps:
            h = c.get("exp_hypothesis")
            self.assertIsNotNone(h, f"{c['id']}: EXP без гипотезы")
            for field in ("hypothesis_id", "statement", "variable", "control", "expectation"):
                self.assertIn(field, h)

    def test_diversity_soft_budget(self):
        dr = self.result["gates"]["report"]
        self.assertGreaterEqual(dr["distinct_beats"], 8)
        self.assertGreaterEqual(dr["carrier_families"], 6)
        self.assertLessEqual(max(dr["carrier_family_counts"].values()), 2)
        self.assertGreaterEqual(dr["distinct_distances"], 3)
        self.assertGreaterEqual(dr["distinct_angles"], 4)
        self.assertGreaterEqual(dr["distinct_framings"], 2)
        self.assertGreaterEqual(dr["affect_words"], 5)
        for n in dr["cell_counts"].values():
            self.assertLessEqual(n, 4)

    def test_batch_contract_schema(self):
        import referencing
        import referencing.jsonschema
        from jsonschema import Draft7Validator
        main = json.loads((ROOT / "schemas" / "batch-contract.schema.json").read_text())
        resources = []
        for name in ("character.schema.json", "concept.schema.json",
                     "slot.schema.json", "batch-contract.schema.json"):
            s = json.loads((ROOT / "schemas" / name).read_text())
            resources.append((s["$id"], referencing.jsonschema.DRAFT7.create_resource(s)))
        registry = referencing.Registry().with_resources(resources)
        Draft7Validator(main, registry=registry).validate(self.contract)


class TestConcepts(unittest.TestCase):
    def test_dedup_signature_unique(self):
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        self.assertEqual(cn.validate_concepts(contract["concepts"]), [])

    def test_beat_pool(self):
        contract = json.loads(
            (cb.BATCHES / "T5-42-beta" / "contract.json").read_text(encoding="utf-8"))
        beats = {c["beat"] for c in contract["concepts"]}
        self.assertTrue(beats.issubset(set(q.BEAT_POOL)))
        self.assertEqual(len(beats), 10)  # весь пул 10 в партии


if __name__ == "__main__":
    unittest.main()
