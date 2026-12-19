# -*- coding: utf-8 -*-
"""tests/test_visual_recipe_readiness_2026_12_19.py — THREAD5.2a Phase 2.1
OPERATIONAL READINESS (директива ILON 2026-12-19): судьба всех шести полей
Visual Recipe + E2E полного пути.

E2E (раздел 3 директивы): Авторская идея → Concept (шесть полей) →
Visual Recipe → механики → техники → варианты → комбинации → маршрут →
POS proposals → существующий Builder (cb.build) → гейты → gate-report —
в ИЗОЛИРОВАННОМ временном окружении (tempdir + подмена BATCHES).

Проверяется РЕАЛЬНОЕ поведение конвейера: предложения доезжают в
артефакт, несуществующие ID громко WARN-ят, пересечения предложений
диагностируются, авторский POS приоритетнее, сборка детерминирована,
контракты без новых полей инертны.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core import visual_recipe as vr            # noqa: E402
from core import batch as cb                    # noqa: E402


# ---------------------------------------------------------- E2E-фикстуры

def _e2e_concept_fields():
    """Все шесть полей + recipe.light — реальные ID живых реестров."""
    return {
        "mechanic_ids": ["VM-044", "VM-022", "VM-018"],
        "technique_ids": ["A2", "RPLUS-081"],
        "variant_refs": ["FOLD-PIPE", "FOLD-ZIGZAG"],
        "combination_refs": ["C01"],
        "route_refs": ["RT-01"],
        "expected_outcome": "читаемый носитель R+ в кадре",
        "recipe": {"y_card": None, "shot": "D3", "angle": "A02",
                   "framing": "F2", "pose_ref": None,
                   "carrier_refs": [], "affect_ref": None,
                   "light": "LT04", "weave_text": None},
    }


def _build(mutate):
    """Изолированная сборка мини-партии T9-99 (паттерн WP-3 Phase 2)."""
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
            artefacts = {
                p.name: p.read_bytes() for p in bdir.iterdir()
                if p.is_file()
            }
        finally:
            cb.BATCHES = old_batches
    return res, report, artefacts


# ============================================================== E2E

class TestVisualRecipeE2E(unittest.TestCase):
    """Раздел 3 директивы: полный путь шесть-полей → Builder → артефакт."""

    def test_e2e_full_path_six_fields_to_artifact(self):
        """Идея → концепт (6 полей) → мост → предложения POS → Builder →
        гейты → gate-report: каждый элемент пути виден в артефакте."""
        def mutate(contract):
            contract["concepts"][0].update(_e2e_concept_fields())

        res, report, _ = _build(mutate)

        # 1. секция рецепта доехала до артефакта
        self.assertIn("VISUAL RECIPE", report)
        # 2. шесть полей видны в заголовке строки слота
        self.assertIn("VM-044", report)
        self.assertIn("A2", report)
        self.assertIn("FOLD-PIPE", report)
        self.assertIn("C01", report)
        self.assertIn("RT-01", report)
        self.assertIn("читаемый носитель R+ в кадре", report)
        # 3. предложения POS доехали (механика VM-044 → camera)
        self.assertIn("waist-up framing holding the chest claim", report)
        # 4. канон A2 компилировал авторские массивы canon.json
        self.assertIn("adhesive tape covering nipples", report)
        self.assertIn("waist-up three-quarter view", report)
        # 5. техника каталога RPLUS-081 (категория E → camera)
        self.assertIn("close intimate framing", report)
        # 6. вариант словаря (механика VM-022 → wardrobe)
        self.assertIn("pipe folds falling from the shoulder", report)
        # 7. комбинация — advisory (не POS-юниты), но в трассировке
        self.assertIn("комбинация (advisory): C01", report)
        # 8. маршрут: согласование планирования в артефакте
        self.assertIn("маршрут RT-01", report)
        self.assertIn("НЕ заявлено в mechanic_ids: VM-020, VM-035", report)
        # 9. исход — проверяемая постановка + эмпирика индекса
        self.assertIn("исход (проверяемая постановка)", report)
        self.assertIn("tape-93", report)  # VM-044 → evidence механика
        # 10. пересечения предложений — диагностика в артефакте
        self.assertIn("ПЕРЕСЕЧЕНИЕ", report)
        # 11. валидные ID: рецепт не добавляет WARN/FAIL
        self.assertEqual([w for w in res["gates"]["warn"]
                          if w.startswith("recipe:")], [])
        self.assertEqual([f for f in res["gates"]["fail"]
                          if "recipe" in f], [])

    def test_e2e_deterministic_rebuild(self):
        """Повторная сборка без изменений результата: артефакты
        байт-в-байт (gate-report, T9-99.md, receipt)."""
        def mutate(contract):
            contract["concepts"][0].update(_e2e_concept_fields())

        _, _, art1 = _build(mutate)
        _, _, art2 = _build(mutate)
        self.assertEqual(sorted(art1), sorted(art2))
        for name in art1:
            self.assertEqual(art1[name], art2[name],
                             f"недетерминирован артефакт {name}")

    def test_e2e_unknown_ids_warn_loud(self):
        """Несуществующие ID всех шести семейств → громкий WARN гейта."""
        def mutate(contract):
            c = contract["concepts"][0]
            c["mechanic_ids"] = ["VM-999"]
            c["technique_ids"] = ["RPLUS-999"]
            c["variant_refs"] = ["FOLD-XXX"]
            c["combination_refs"] = ["C99"]
            c["route_refs"] = ["RT-99"]

        res, report, _ = _build(mutate)
        for bad in ("VM-999", "RPLUS-999", "FOLD-XXX", "C99", "RT-99"):
            self.assertTrue(
                any(bad in w for w in res["gates"]["warn"]),
                f"{bad} обязан дойти до WARN конвейера")
        self.assertIn("recipe:", " ".join(res["gates"]["warn"]))

    def test_e2e_inert_for_contract_without_fields(self):
        """Контракт без новых полей не меняет НИ ОДНОГО артефакта:
        секция VISUAL RECIPE отсутствует (историческая инертность)."""
        res, report, _ = _build(lambda c: None)
        self.assertNotIn("VISUAL RECIPE", report)
        self.assertEqual([f for f in res["gates"]["fail"]
                          if "recipe" in f], [])

    def test_e2e_author_pos_precedence_in_artifact(self):
        """Авторский POS приоритетнее: совпавшие предложения помечены
        «покрыто автором», slot.pos не перезаписывается."""
        def mutate(contract):
            c = contract["concepts"][0]
            c.update(_e2e_concept_fields())
            c["mechanic_ids"] = ["VM-018"]  # taut fabric stretched across
            slot = next(s for s in contract["slots"]
                        if s["id"] == c["id"])
            before = json.dumps(slot["pos"])
            slot["pos"] = dict(slot["pos"])
            slot["pos"]["wardrobe"] = ["taut fabric stretched across"]
            c["_author_pos_before"] = before

        # прямой compile: приоритет и неперезапись
        concept = {"id": "P01", "mechanic_ids": ["VM-018"]}
        slot = {"pos": {"wardrobe": ["taut fabric stretched across"]}}
        comp = vr.compile_recipe(concept, slot)
        self.assertIn("VM-018", comp["covered_by_author"].get("wardrobe", []))
        self.assertEqual(slot["pos"]["wardrobe"],
                         ["taut fabric stretched across"])
        # через конвейер: «покрыто автором» видно в артефакте
        res, report, _ = _build(mutate)
        self.assertIn("покрыто автором", report)


# ------------------------------------------------- судьба шести полей

class TestSixFieldsFate(unittest.TestCase):
    """Раздел 2 директивы: судьба каждого поля — откуда данные, как
    проверяются, как влияют, что компилируется, что остаётся advisory."""

    def _concept(self, **kw):
        c = {"id": "P01", **kw}
        return c

    def test_technique_ids_catalog_and_canon(self):
        """technique_ids: канон A2 → авторские wardrobe/camera-массивы
        canon.json; каталог RPLUS-081 → prompt_language по категории E →
        camera; оба — юниты данных реестров с трассировкой source."""
        c = self._concept(technique_ids=["A2", "RPLUS-081"])
        comp = vr.compile_recipe(c)
        w = [i["unit"] for i in comp["proposals"].get("wardrobe", [])]
        cam = [i["unit"] for i in comp["proposals"].get("camera", [])]
        self.assertIn("adhesive tape covering nipples, "
                      "tape on her bare chest", w)
        self.assertIn("bare torso", w)
        self.assertIn("waist-up three-quarter view", cam)
        self.assertIn("close intimate framing, face and focus in one shot",
                      cam)
        sources = {i["source"]
                   for f in comp["proposals"].values() for i in f}
        self.assertIn("A2", sources)
        self.assertIn("RPLUS-081", sources)
        self.assertTrue(any("канон" in t for t in comp["trace"]))

    def test_variant_refs_compile_via_own_mechanic(self):
        """variant_refs: словарь фундамента — prompt (100% записей) →
        поле по MECHANIC_POS_FIELD механики варианта (100% записей)."""
        c = self._concept(variant_refs=["FOLD-PIPE", "ML-SILK"])
        comp = vr.compile_recipe(c)
        w = [i["unit"] for i in comp["proposals"].get("wardrobe", [])]
        self.assertTrue(any("pipe folds" in u for u in w))
        self.assertTrue(any("satin highlight" in u for u in w))
        self.assertTrue(all(i["source"] in ("FOLD-PIPE", "ML-SILK")
                            for i in comp["proposals"]["wardrobe"]))

    def test_combination_refs_are_advisory_not_pos(self):
        """combination_refs: знания планирования — advisory-трейс, НИКОГДА
        не POS-юниты (проверяемая постановка — у expected_outcome)."""
        c = self._concept(combination_refs=["C01", "C02"])
        comp = vr.compile_recipe(c)
        self.assertEqual(comp["proposals"], {})
        self.assertEqual(len(comp["combination_advisories"]), 2)
        self.assertIn("C01", comp["combination_advisories"][0])
        self.assertTrue(any("advisory" in t for t in comp["trace"]))

    def test_route_refs_align_not_tag(self):
        """route_refs: согласование планирования — требуемые механики
        сверяются с mechanic_ids (недостающие громко), кандидаты —
        пересечение с technique_ids; НИКОГДА не POS-теги."""
        c = self._concept(mechanic_ids=["VM-044", "VM-018"],
                          technique_ids=["A2"], route_refs=["RT-01"])
        comp = vr.compile_recipe(c)
        ra = comp["route_alignment"][0]
        self.assertEqual(ra["required_mechanics"],
                         ["VM-044", "VM-018", "VM-020", "VM-035"])
        self.assertEqual(ra["missing_mechanics"], ["VM-020", "VM-035"])
        self.assertIn("A2", ra["declared_candidate_techniques"])
        self.assertNotIn("RT-01",
                         str(comp["proposals"]))  # не POS-теги
        self.assertTrue(any("СОГЛАСОВАНИЕ" in t for t in comp["trace"]))

    def test_expected_outcome_verifiable_with_evidence(self):
        """expected_outcome: проверяемая постановка — текст автора +
        доказательная сводка заявленных механик из evidence-index;
        UNRESOLVED — честно без эмпирики."""
        c = self._concept(mechanic_ids=["VM-044", "VM-022"],
                          expected_outcome="читаемый носитель R+ в кадре")
        comp = vr.compile_recipe(c)
        out = comp["outcome"]
        self.assertEqual(out["expected"], "читаемый носитель R+ в кадре")
        by_vm = {r["vm"]: r for r in out["mechanic_evidence"]}
        self.assertIn("tape-93", str(by_vm["VM-044"]))       # эмпирика
        self.assertTrue(by_vm["VM-022"].get("unresolved"))   # честно
        self.assertIn("проверяем", out["note"])

    def test_overlaps_technique_repeats_mechanic_and_variants(self):
        """Пересечения: механика VM-022 и вариант FOLD-PIPE предлагают
        перекрывающиеся юниты (pipe folds…); два варианта одной механики
        (FOLD-PIPE + FOLD-ZIGZAG) описывают один визуальный эффект."""
        c = self._concept(mechanic_ids=["VM-022"],
                          variant_refs=["FOLD-PIPE", "FOLD-ZIGZAG"])
        comp = vr.compile_recipe(c)
        pairs = {(o["left"], o["right"]) for o in comp["overlaps"]}
        self.assertIn(("VM-022", "FOLD-PIPE"), pairs)
        self.assertIn(("FOLD-PIPE", "FOLD-ZIGZAG"), pairs)
        self.assertTrue(any("ПЕРЕСЕЧЕНИЕ" in t for t in comp["trace"]))
        # юниты НЕ удаляются — композитор решает
        w = [i["unit"] for i in comp["proposals"].get("wardrobe", [])]
        self.assertTrue(any("pipe folds" in u for u in w))

    def test_compile_deterministic_and_idempotent(self):
        c = self._concept(**_e2e_concept_fields())
        c.pop("recipe", None)
        c["recipe"] = {"light": "LT04"}
        first = vr.compile_recipe(c)
        second = vr.compile_recipe(c)
        self.assertEqual(first, second)

    def test_all_catalog_categories_have_pos_field(self):
        """TECHNIQUE_POS_FIELD покрывает все категории каталога 229
        (никакая техника не остаётся без детерминированного поля)."""
        import collections
        doc = json.loads((vr.ROOT / "data" / "rplus-calibration" /
                          "techniques.json").read_text(encoding="utf-8"))
        cats = {t["category"] for t in doc["techniques"]}
        self.assertTrue(cats <= set(vr.TECHNIQUE_POS_FIELD),
                        f"категории без поля: {cats - set(vr.TECHNIQUE_POS_FIELD)}")

    def test_validation_loud_for_all_field_families(self):
        """Валидация кричит по всем шести семействам ссылок."""
        c = self._concept(mechanic_ids=["VM-999"],
                          technique_ids=["RPLUS-999"],
                          variant_refs=["FOLD-XXX"],
                          combination_refs=["C99"],
                          route_refs=["RT-99"],
                          expected_outcome=42)
        problems = vr.validate_recipe(c)
        self.assertEqual(len(problems), 6)

    def test_six_fields_documented_in_module_docstring(self):
        """Документация судеб всех шести полей — в самом модуле."""
        doc = vr.__doc__ or ""
        for field in vr.RECIPE_FIELDS:
            self.assertIn(field, doc)


if __name__ == "__main__":
    unittest.main()
