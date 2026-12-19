# -*- coding: utf-8 -*-
"""tests/test_visual_foundation_2026_12_19.py — THREAD5.2a Phase 2
(WP-1…WP-7) регрессионные тесты.

Правило №17: один класс дефекта → один регресс-тест. Покрытие:
  1. WP-1 — фундамент: 8 измерений, 58 механик (уникальные/последовательные),
     целостность ссылок, словари (7 складок/11 материалов/10 мимик/…),
     маршруты 8, гипотезы 10 (все registered), манифест.
  2. Билдер идемпотентен, аудит PASS, файлы на диске соответствуют.
  3. WP-2 — outcome-индекс: 198 наблюдений (165→198 — инжест T5-55,
     директива POST-RENDER FORENSIC AUDIT 2026-12-20), матрица механик,
     честные per-batch precision (сверка с аудитом 2026-12-15),
     UNRESOLVED без фальсификации, lab-export датасет.
  4. WP-3 — визуальный рецепт: инертность для исторических концептов,
     громкие ошибки неизвестных ссылок, детерминизм компиляции, приоритет
     авторского POS, полнота карты механика→поле.
  5. WP-3 E2E — полная сборка мини-партии с рецептом: артефакты пишутся,
     VISUAL RECIPE-отчёт в gate-report, WARN на несуществующую механику.
  6. WP-6 — единая политика carrier-in-frame: общие предикаты, канонические
     теги, сохранность пользовательских текстов.
  7. WP-7 — Evidence-раздел R+ LAB: датасет валиден, оверлей его читает.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb  # noqa: E402
from core import prompt as pp  # noqa: E402
from core import visual_foundation as vf  # noqa: E402
from core import visual_recipe as vr  # noqa: E402
from core import carrier_frame as cfp  # noqa: E402
from core import rplus_hardening as rh  # noqa: E402

VF_DIR = ROOT / "data" / "visual-foundation"


class TestFoundationData(unittest.TestCase):
    """WP-1: данные фундамента — размеры и целостность."""

    def test_dimensions_eight(self):
        dims = vf.dimensions()
        self.assertEqual([d["id"] for d in dims],
                         [f"A{i}" for i in range(1, 9)])
        for d in dims:
            self.assertTrue(d["definition"] and d["registry_map"],
                             f"измерение {d['id']} без определения/маппинга")

    def test_mechanics_count_unique_sequential(self):
        mechs = vf.mechanics()
        ids = [m["id"] for m in mechs]
        self.assertEqual(len(ids), 58)
        self.assertEqual(ids, [f"VM-{i:03d}" for i in range(1, 59)])
        self.assertEqual(len(set(ids)), len(ids))

    def test_mechanics_all_dimensions_covered(self):
        for d in vf.dimensions():
            self.assertTrue(vf.mechanics_by_dimension(d["id"]),
                            f"измерение {d['id']} без механик")

    def test_mech_groups_preserved(self):
        """Пять mech_groups carriers.json продолжены механиками."""
        for g in ("FABRIC", "BODY", "POSITION", "PHYSICS", "AMPLIFIER"):
            self.assertTrue(vf.mechanics_by_group(g),
                            f"мех-группа {g} не продолжена")

    def test_integrity_no_broken_refs(self):
        self.assertEqual(vf.validate_integrity(), [],
                         "битые перекрёстные ссылки в фундаменте")

    def test_dictionaries_sizes(self):
        self.assertEqual(len(vf.folds()), 7)
        self.assertEqual(len(vf.materials_light()), 11)
        self.assertEqual(len(vf.skin_entries()), 5)
        self.assertEqual(len(vf.crops()), 8)
        self.assertEqual(len(vf.expressions()), 10)
        self.assertEqual(len(vf.contacts()), 8)
        self.assertEqual(len(vf.process_poses()), 4)
        self.assertEqual(len(vf.local_color()), 4)
        self.assertEqual(len(vf.multi_char()), 3)

    def test_routes_and_hypotheses(self):
        self.assertEqual(len(vf.routes()), 8)
        for r in vf.routes():
            self.assertTrue(r["required_mechanics"])
            self.assertTrue(r["known_failures"])
            self.assertTrue(str(r["evidence_status"]).strip())
        hyps = vf.hypotheses()
        self.assertEqual([h["id"] for h in hyps],
                         [f"H{i}" for i in range(10)])
        for h in hyps:
            self.assertEqual(h["status"], "registered",
                             "статус гипотез меняется только вердиктом "
                             "автора (WP-5)")

    def test_builder_idempotent_and_audited(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import build_visual_foundation as bvf
        before = {f: (VF_DIR / f).read_text(encoding="utf-8")
                  for f in sorted(x.name for x in VF_DIR.iterdir())}
        self.assertEqual(bvf.main(), 0, "аудит билдера упал")
        after = {f: (VF_DIR / f).read_text(encoding="utf-8")
                 for f in before}
        self.assertEqual(before, after, "билдер не идемпотентен")

    def test_manifest_counts_match_files(self):
        man = json.loads((VF_DIR / "manifest.json").read_text(encoding="utf-8"))
        rep = vf.foundation_report()
        self.assertEqual(man["counts"], rep["counts"])
        self.assertEqual(man["counts"]["mechanics"], len(vf.mechanics()))
        self.assertTrue(man["rules"])


class TestOutcomeIndex(unittest.TestCase):
    """WP-2: индекс исходов — read-only, честный, повторяемый."""

    def setUp(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import outcome_index as oi
        self.oi = oi
        self.obs = oi._observations()

    def test_observations_untouched_count(self):
        self.assertEqual(len(self.obs), 198)
        # индекс не мутирует источник
        snap = json.dumps(self.obs, ensure_ascii=False, sort_keys=True)
        self.oi.summary(self.obs, as_json=True)
        self.oi.mechanics_matrix(self.obs, as_json=True)
        self.assertEqual(
            json.dumps(self.obs, ensure_ascii=False, sort_keys=True), snap)

    def test_matrix_has_tape_evidence(self):
        m = self.oi.mechanics_matrix(self.obs, as_json=True)
        self.assertIn("tape-93", m["mechanics"])
        row = m["mechanics"]["tape-93"]
        self.assertGreaterEqual(row["verified"], 14)
        self.assertEqual(row["mapping"]["canon"], "A2")

    def test_unresolved_not_fabricated(self):
        m = self.oi.mechanics_matrix(self.obs, as_json=True)
        self.assertTrue(m["unresolved"], "UNRESOLVED обязаны быть честно "
                        "перечислены, а не подгоняться")
        for name in m["unresolved"]:
            self.assertFalse(m["mechanics"][name]["mapping"]["resolved"])

    def test_canon_accuracy_matches_night_audit(self):
        acc = self.oi.canon_accuracy(self.obs, as_json=True)
        pb = acc["per_batch"]
        self.assertAlmostEqual(pb["T5-49"]["precision"], 0.9, places=3)
        self.assertEqual(pb["T5-50"]["precision"], 1.0)
        self.assertAlmostEqual(pb["T5-47"]["precision"], 0.0938, places=3)
        self.assertAlmostEqual(pb["T5-48"]["precision"], 0.4615, places=3)
        # эпохи не смешиваются: overall precision не выдаётся вовсе
        self.assertNotIn("overall_precision", acc)

    def test_advisory_only_count(self):
        rows = [o for o in self.obs if not o.get("actual_render_rating")]
        self.assertEqual(len(rows), 10)

    def test_lab_export_file_valid(self):
        p = ROOT / "data" / "rplus-calibration" / "evidence-index.json"
        self.assertTrue(p.exists())
        d = json.loads(p.read_text(encoding="utf-8"))
        self.assertEqual(d["schema"], "rplus-evidence-index/1")
        self.assertEqual(d["summary"]["observations"], 198)
        self.assertEqual(len(d["foundation"]["mechanics"]), 58)
        self.assertEqual(len(d["foundation"]["hypotheses"]), 10)


class TestVisualRecipe(unittest.TestCase):
    """WP-3: мост концепт→рецепт→POS."""

    def _concept(self, **extra):
        c = {"id": "P01", "class": "MAIN",
             "situation": "слот держит линию без спешки и уходит в текст",
             "carrier_family": "fam-x", "beat": "waiting",
             "recipe": {"y_card": None, "shot": "D3", "angle": "A02",
                        "framing": "F2", "pose_ref": None,
                        "carrier_refs": [], "affect_ref": None,
                        "light": None, "weave_text": None}}
        c.update(extra)
        return c

    def test_inert_for_legacy_concepts(self):
        """Исторические концепты без полей — ноль предупреждений, ноль
        предложений (байт-нейтральность артефактов)."""
        c = self._concept()
        self.assertEqual(vr.validate_recipe(c), [])
        comp = vr.compile_recipe(c)
        self.assertEqual(comp["proposals"], {})
        self.assertEqual(vr.recipe_gate({"concepts": [c]}), [])
        rep = vr.recipe_report({"concepts": [c]})
        self.assertFalse(rep["visual_recipe"])

    def test_unknown_mechanic_loud_error(self):
        c = self._concept(mechanic_ids=["VM-999"])
        problems = vr.validate_recipe(c)
        self.assertTrue(any("VM-999" in p for p in problems),
                        "неизвестная механика обязана громко ошибаться")

    def test_unknown_refs_loud_errors(self):
        c = self._concept(mechanic_ids=["VM-001"],
                          technique_ids=["RPLUS-999"],
                          variant_refs=["FOLD-NOPE"],
                          combination_refs=["C999"],
                          route_refs=["RT-99"])
        problems = vr.validate_recipe(c)
        for token in ("RPLUS-999", "FOLD-NOPE", "C999", "RT-99"):
            self.assertTrue(any(token in p for p in problems), token)

    def test_known_refs_clean(self):
        c = self._concept(mechanic_ids=["VM-044", "VM-035"],
                          technique_ids=["A2", "RPLUS-021"],
                          variant_refs=["FOLD-SPIRAL"],
                          combination_refs=["C01"],
                          route_refs=["RT-01"],
                          expected_outcome="читаемый носитель")
        self.assertEqual(vr.validate_recipe(c), [])

    def test_compile_deterministic_and_idempotent(self):
        c = self._concept(mechanic_ids=["VM-044", "VM-035", "VM-018"])
        slot = {"pos": {"camera": [], "wardrobe": ["taut weave"]}}
        a = vr.compile_recipe(c, slot)
        b = vr.compile_recipe(c, slot)
        self.assertEqual(a, b)
        # порядок полей стабилен, источники трассируются
        cam = a["proposals"]["camera"]
        self.assertTrue(all(i["source"] in ("VM-044", "VM-035") for i in cam))
        self.assertTrue(any(i["source"] == "VM-018"
                           for i in a["proposals"]["wardrobe"]))

    def test_author_pos_precedence_and_coverage(self):
        """Авторский POS не перезаписывается; совпавшие юниты помечены
        покрытыми (прецедент §2.4-E)."""
        c = self._concept(mechanic_ids=["VM-018"])
        slot = {"pos": {"wardrobe": ["taut fabric stretched across"]}}
        comp = vr.compile_recipe(c, slot)
        self.assertIn("wardrobe", comp["proposals"])
        self.assertIn("VM-018", comp["covered_by_author"].get("wardrobe", []))
        self.assertEqual(slot["pos"]["wardrobe"],
                         ["taut fabric stretched across"])

    def test_level_pseudo_units_not_compiled(self):
        """Формулировки-«(слоями)/(уровень партии)» в POS не компилируются."""
        c = self._concept(mechanic_ids=["VM-058", "VM-057"])
        comp = vr.compile_recipe(c)
        warned = " ".join(comp["trace"])
        self.assertIn("не компилируется", warned)

    def test_mechanic_pos_field_complete(self):
        self.assertEqual(set(vr.MECHANIC_POS_FIELD),
                         {m["id"] for m in vf.mechanics()},
                         "карта механика→POS-поле покрывает ВСЕ механики")

    def test_light_proposal_compiles_from_recipe(self):
        c = self._concept(mechanic_ids=["VM-031"],
                          recipe={"y_card": None, "shot": "D3",
                                  "angle": "A02", "framing": "F2",
                                  "pose_ref": None, "carrier_refs": [],
                                  "affect_ref": None, "light": "LT04",
                                  "weave_text": None})
        comp = vr.compile_recipe(c)
        scene = [i["unit"] for i in comp["proposals"].get("scene", [])]
        self.assertTrue(any("pool" in u or "dark" in u for u in scene),
                        f"LT04-поведение не добралось в scene: {scene}")


class TestVisualRecipePipeline(unittest.TestCase):
    """WP-3 E2E: полная сборка мини-партии с рецептом (PART XIII-G:
    идея → концепт → механики → рецепт → слот → POS/NEG → гейты →
    артефакты)."""

    def _build(self, mutate):
        import tempfile
        from tests.test_fidelity import _mini_contract
        with tempfile.TemporaryDirectory() as td:
            batches = Path(td)
            bdir = batches / "T9-99"
            bdir.mkdir()
            contract = _mini_contract()
            mutate(contract)
            (bdir / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False), encoding="utf-8")
            old_batches, cb.BATCHES = cb.BATCHES, batches
            try:
                res = cb.build("T9-99")
                report = (bdir / "gate-report.md").read_text(encoding="utf-8")
                batch_md = (bdir / "T9-99.md")
                batch_text = batch_md.read_text(encoding="utf-8") \
                    if batch_md.exists() else ""
            finally:
                cb.BATCHES = old_batches
        return res, report, batch_text

    def test_recipe_reaches_gates_and_artifacts(self):
        def mutate(contract):
            c = contract["concepts"][0]
            c["mechanic_ids"] = ["VM-044", "VM-035", "VM-018"]
            c["technique_ids"] = ["A2"]
            c["route_refs"] = ["RT-01"]
            c["expected_outcome"] = "читаемый носитель в кадре"
        res, report, _ = self._build(mutate)
        self.assertIn("VISUAL RECIPE", report)
        self.assertIn("VM-044", report)
        self.assertIn("RT-01", report)
        # WARN от рецепта отсутствует: все ссылки валидны
        recipe_warns = [w for w in res["gates"]["warn"]
                        if w.startswith("recipe:")]
        self.assertEqual(recipe_warns, [])
        # рецепт не добавляет FAIL (мини-контракт несёт собственные
        # исторические FAIL от ocCanon/diversity — вне рамок WP-3)
        self.assertEqual([f for f in res["gates"]["fail"]
                          if "recipe" in f], [])

    def test_recipe_unknown_mechanic_warns_in_pipeline(self):
        def mutate(contract):
            contract["concepts"][0]["mechanic_ids"] = ["VM-999"]
        res, report, _ = self._build(mutate)
        self.assertTrue(any("VM-999" in w for w in res["gates"]["warn"]),
                        "неизвестная механика обязана дойти до WARN конвейера")

    def test_legacy_minicontract_unchanged_by_recipe(self):
        """Без полей фундамента артефакты сборки не несят VISUAL RECIPE."""
        res, report, _ = self._build(lambda c: None)
        self.assertNotIn("VISUAL RECIPE", report)
        self.assertEqual([f for f in res["gates"]["fail"]
                          if "recipe" in f], [])


class TestCarrierFramePolicy(unittest.TestCase):
    """WP-6: единая политика «носитель в кадре»."""

    def test_shared_predicates_single_home(self):
        self.assertIs(pp.CLOSE_FACE, cfp.CLOSE_FACE)
        self.assertIs(pp.TORSO_ZONE, cfp.TORSO_ZONE)
        self.assertIs(pp.LEG_ZONE, cfp.LEG_ZONE)
        self.assertIs(rh.CARRIER_NOUN_RE, cfp.CARRIER_NOUN_RE)
        self.assertIs(rh.FACE_ONLY_RE, cfp.FACE_ONLY_RE)
        self.assertIs(rh.FULL_FRAME_RE, cfp.FULL_FRAME_RE)

    def test_family_diagnostic_format(self):
        d = cfp.family_diagnostic("carrier_out_of_frame")
        self.assertIn("carrier-in-frame", d)
        self.assertIn("carrier_out_of_frame", d)

    def test_one_crop_instruction(self):
        self.assertTrue(cfp.one_crop_instruction("cowboy shot, mid-thigh up"))
        self.assertFalse(cfp.one_crop_instruction(
            "cowboy shot, mid-thigh up, full body shot"))

    def test_user_texts_preserved(self):
        """Пользовательские тексты проверок не изменились (байт-совмести-
        мость живых партий; тесты фазы 2 требуют подстроки)."""
        src = (ROOT / "core" / "prompt.py").read_text(encoding="utf-8")
        self.assertIn("не держит", src)
        rhsrc = (ROOT / "core" / "rplus_hardening.py").read_text(encoding="utf-8")
        self.assertIn("carrier_out_of_frame", rhsrc)

    def test_policy_consumers_documented(self):
        for consumer in ("core/prompt.py", "core/ab.py",
                         "core/rplus_hardening.py", "core/law.py"):
            self.assertTrue(any(consumer in k
                                for k in cfp.POLICY["consumers"]),
                            f"{consumer} не описан в политике")


class TestEvidenceOverlay(unittest.TestCase):
    """WP-7: Evidence-раздел R+ LAB (аддитивный оверлей)."""

    def test_route_reads_evidence_file(self):
        src = (ROOT / "ui-rplus-lab" / "src" / "app" / "api" / "t5" /
               "rplus" / "route.ts").read_text(encoding="utf-8")
        self.assertIn("evidence-index.json", src)

    def test_view_has_evidence_section(self):
        src = (ROOT / "ui-rplus-lab" / "src" / "components" / "t5" /
               "rplus-view.tsx").read_text(encoding="utf-8")
        self.assertIn("'evidence'", src)
        self.assertIn("Доказательства", src)
        self.assertIn("EvidenceSection", src)
        self.assertIn("UNRESOLVED", src)

    def test_evidence_dataset_in_lab_dir(self):
        """Датасет лежит в каталоге лаборатории — симлинк run_ui.sh уже
        доставляет его в runtime без правки скрипта."""
        p = ROOT / "data" / "rplus-calibration" / "evidence-index.json"
        self.assertTrue(p.exists())
        d = json.loads(p.read_text(encoding="utf-8"))
        self.assertIn("advisory ≠ рендер-факт", " ".join(d["principles"]))


if __name__ == "__main__":
    unittest.main()
