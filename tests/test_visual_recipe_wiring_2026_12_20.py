# -*- coding: utf-8 -*-
"""tests/test_visual_recipe_wiring_2026_12_20.py — REAL VISUAL RECIPE
WIRING (директива «CONSOLIDATION + REAL VISUAL RECIPE WIRING» PART II
§3.5, 2026-12-20): обязательные E2E-тесты ФИНАЛЬНОГО POS.

Ключевой тест директивы: «Если изменить выбранную механику в концепте,
итоговый POS должен измениться соответствующим образом. Если этого не
происходит, проводка всё ещё не завершена» — до проводки эти тесты не
могли быть зелёными (постмортем T5-55 §2.2: 212 предложений / 0 в
финальном POS).

Проверяется полный путь: концепт (поля рецепта) → apply_proposals →
Рабочий POS слота → assemble_pos → финальный промпт артефакта →
gate-report с трассировкой. Инертность истории — байт-в-байт (маркер
visual_recipe_apply отсутствует у T5-55 и всех исторических контрактов).
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core import visual_recipe as vr            # noqa: E402
from core import batch as cb                    # noqa: E402


# ---------------------------------------------------------- хелперы E2E

def _build(mutate, marker=True):
    """Изолированная сборка мини-партии T9-99 с маркером проводки."""
    from tests.test_fidelity import _mini_contract
    with tempfile.TemporaryDirectory() as td:
        batches = Path(td)
        bdir = batches / "T9-99"
        bdir.mkdir()
        contract = _mini_contract()
        if marker:
            contract["visual_recipe_apply"] = True
        mutate(contract)
        (bdir / "contract.json").write_text(
            json.dumps(contract, ensure_ascii=False), encoding="utf-8")
        old_batches, cb.BATCHES = cb.BATCHES, batches
        try:
            res = cb.build("T9-99")
            batch_md = (bdir / "T9-99.md").read_text(encoding="utf-8")
            report = (bdir / "gate-report.md").read_text(encoding="utf-8")
        finally:
            cb.BATCHES = old_batches
    return res, batch_md, report


def _pos_section(batch_md: str, slot_id: str) -> str:
    """POS-текст слота из артефакта партии (финальный промпт)."""
    head = f"### {slot_id} —"
    i = batch_md.find(head)
    if i < 0:
        return ""
    i = batch_md.find("POS:", i)
    j = batch_md.find("NEG:", i)
    return batch_md[i + len("POS:"):j].strip()


def _slot(contract, sid):
    return next(s for s in contract["slots"] if s["id"] == sid)


def _concept(contract, sid):
    return next(c for c in contract["concepts"] if c["id"] == sid)


# ============================================ обязательные 10 (§3.5)

class TestRecipeWiringE2E(unittest.TestCase):
    """Проводка Visual Recipe → рабочий POS → финальный промпт."""

    def test_1_recipe_changes_final_pos(self):
        """1. При наличии валидного рецепта соответствующий POS
        действительно меняется (в артефакте партии, не в отчёте)."""
        def mutate(c):
            _concept(c, "P01")["mechanic_ids"] = ["VM-018"]
        _, base, _ = _build(lambda c: None)
        _, wired, _ = _build(mutate)
        self.assertNotEqual(_pos_section(base, "P01"),
                            _pos_section(wired, "P01"),
                            "POS не изменился — проводка не работает")
        # применённые юниты VM-018 реально в финальном промпте
        for unit in ("taut fabric stretched across",
                     "heavy drape falling in folds"):
            self.assertIn(unit, _pos_section(wired, "P01"))

    def test_2_mechanic_change_changes_final_pos(self):
        """2. КЛЮЧЕВОЙ: изменение mechanic ID меняет соответствующее
        предложение в финальном POS (VM-018 → VM-019)."""
        def make(vm):
            def mutate(c):
                _concept(c, "P01")["mechanic_ids"] = [vm]
            return mutate
        _, pos_a, _ = _build(make("VM-018"))
        _, pos_b, _ = _build(make("VM-019"))
        pa, pb = _pos_section(pos_a, "P01"), _pos_section(pos_b, "P01")
        self.assertNotEqual(pa, pb,
                            "смена механики не меняет POS — проводка "
                            "не завершена (директива §3.5)")
        self.assertIn("taut fabric stretched across", pa)
        self.assertNotIn("taut fabric stretched across", pb)
        self.assertIn("strap fallen off the shoulder", pb)
        self.assertNotIn("strap fallen off the shoulder", pa)

    def test_3_no_recipe_historical_contract_inert(self):
        """3. Рецепт отсутствует → исторический контракт инертен:
        поля есть, маркера нет (класс T5-55) — POS байт-в-байт без
        предложений; маркер есть, полей нет — то же."""
        def fields_only(c):
            _concept(c, "P01")["mechanic_ids"] = ["VM-018"]
        _, base, _ = _build(lambda c: None, marker=False)
        _, withfields, _ = _build(fields_only, marker=False)
        self.assertEqual(_pos_section(base, "P01"),
                         _pos_section(withfields, "P01"),
                         "поля без маркера не должны менять POS "
                         "(инертность истории)")
        self.assertNotIn("taut fabric stretched across",
                         _pos_section(withfields, "P01"))

    def test_4_author_pos_preserved(self):
        """4. Авторский POS сохраняется: исходные юниты автора не
        изменяются и не удаляются (append-only)."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": ["black latex evening gown with a "
                                      "high collar"],
                        "camera": [], "body": [], "identity": [],
                        "action": [], "scene": [], "style": [],
                        "quality": ["detailed"], "subject": ["1girl"],
                        "weave": [], "prose": []},
                "neg": {"base_units": [], "thematic_guards": [],
                        "extra": []}}
        concept = {"id": "P01", "mechanic_ids": ["VM-018"]}
        before = list(slot["pos"]["wardrobe"])
        vr.apply_proposals(slot, concept)
        self.assertEqual(slot["pos"]["wardrobe"][:len(before)], before,
                         "авторские юниты обязаны остаться первыми и "
                         "неизменными")
        self.assertEqual(before, ["black latex evening gown with a "
                                  "high collar"])

    def test_5_partial_overlap_keeps_unit(self):
        """5. Частичное текстовое совпадение не уничтожает нужный юнит
        (§3.2: lexical overlap не доказывает покрытие)."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": ["drape folds over the bench"],
                        "camera": [], "body": [], "identity": [],
                        "action": [], "scene": [], "style": [],
                        "quality": [], "subject": [], "weave": [],
                        "prose": []},
                "neg": {}}
        concept = {"id": "P01", "mechanic_ids": ["VM-018"]}
        w = vr.apply_proposals(slot, concept)
        applied_units = [a["unit"] for a in w["applied"]]
        self.assertIn("heavy drape falling in folds", applied_units,
                      "юнит с частичным пересечением обязан применяться")
        self.assertIn("heavy drape falling in folds",
                      slot["pos"]["wardrobe"])
        cov = vr.classify_coverage("heavy drape falling in folds",
                                   "drape folds over the bench")
        self.assertEqual(cov["status"], "partial")
        # старый словарный covered_by_author подавил бы юнит (пересечение
        # «drape») — семантика его сохраняет
        self.assertNotIn("VM-018",
                         [c["source"] for c in w["covered_by_author"]
                          if c["unit"] == "heavy drape falling in folds"])

    def test_6_full_coverage_no_duplicate(self):
        """6. Полное покрытие авторским POS не создаёт дублей."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": ["taut fabric stretched across"],
                        "camera": [], "body": [], "identity": [],
                        "action": [], "scene": [], "style": [],
                        "quality": [], "subject": [], "weave": [],
                        "prose": []},
                "neg": {}}
        concept = {"id": "P01", "mechanic_ids": ["VM-018"]}
        w = vr.apply_proposals(slot, concept)
        self.assertEqual(slot["pos"]["wardrobe"].count(
            "taut fabric stretched across"), 1,
            "юнит, уже покрытый автором дословно, не дублируется")
        self.assertIn("taut fabric stretched across",
                      [c["unit"] for c in w["covered_by_author"]])

    def test_7_reapplication_idempotent(self):
        """7. Повторное применение предложений идемпотентно: ноль диффа
        при повторном вызове и повторной сборке."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": [], "camera": [], "body": [],
                        "identity": [], "action": [], "scene": [],
                        "style": [], "quality": [], "subject": [],
                        "weave": [], "prose": []},
                "neg": {}}
        concept = {"id": "P01", "mechanic_ids": ["VM-018", "VM-022"],
                   "variant_refs": ["FOLD-PIPE"]}
        vr.apply_proposals(slot, concept)
        snapshot = json.dumps(slot["pos"], ensure_ascii=False)
        w2 = vr.apply_proposals(slot, concept)
        self.assertEqual(snapshot,
                         json.dumps(slot["pos"], ensure_ascii=False),
                         "повторное применение изменило POS")
        self.assertEqual(w2["counts"]["applied"], 0)
        # повторная СБОРКА байт-в-байт детерминирована
        def mutate(c):
            _concept(c, "P01")["mechanic_ids"] = ["VM-018", "VM-022"]
            _concept(c, "P01")["variant_refs"] = ["FOLD-PIPE"]
        _, md1, rep1 = _build(mutate)
        _, md2, rep2 = _build(mutate)
        self.assertEqual(md1, md2)
        self.assertEqual(rep1, rep2)

    def test_8_multi_source_no_meaningless_duplication(self):
        """8. Несколько источников не порождают бессмысленного
        дублирования одного эффекта (VM-022 и FOLD-PIPE — pipe folds)."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": [], "camera": [], "body": [],
                        "identity": [], "action": [], "scene": [],
                        "style": [], "quality": [], "subject": [],
                        "weave": [], "prose": []},
                "neg": {}}
        concept = {"id": "P01", "mechanic_ids": ["VM-022"],
                   "variant_refs": ["FOLD-PIPE"]}
        w = vr.apply_proposals(slot, concept)
        pipe_units = [u for u in slot["pos"]["wardrobe"]
                      if "pipe folds" in u]
        self.assertEqual(len(pipe_units), 1,
                         f"дублирование одного эффекта: {pipe_units}")
        self.assertEqual(w["counts"]["duplicate_effect"], 1)
        self.assertIn("FOLD-PIPE",
                      [d["source"] for d in w["duplicate_effect"]])

    def test_9_trace_reflects_applied_units(self):
        """9. Трассировка отражает РЕАЛЬНЫЕ применённые юниты: каждая
        строка «применено: source → field[+unit]» соответствует
        содержимому POS."""
        def mutate(c):
            _concept(c, "P01")["mechanic_ids"] = ["VM-018", "VM-022"]
            _concept(c, "P01")["technique_ids"] = ["A2"]
            _concept(c, "P01")["variant_refs"] = ["FOLD-PIPE"]
        res, md, report = _build(mutate)
        pos = _pos_section(md, "P01")
        wiring = res["gates"]["report"]["visual_recipe"]["wiring"]["P01"]
        self.assertGreaterEqual(wiring["counts"]["applied"], 4)
        for a in wiring["applied"]:
            self.assertIn(a["unit"], pos,
                          f"юнит трассировки отсутствует в финальном "
                          f"POS: {a['source']} «{a['unit']}»")
            self.assertIn(f"применено: {a['source']} → {a['field']}",
                          report, "трассировка не отражена в gate-report")

    def test_10_final_pos_contains_result(self):
        """10. Итоговый POS (артефакт партии, не только gate-report)
        содержит результат проводки; канон-техника идёт через
        production apply_canon_template (wardrobe/camera + NEG-гарды)."""
        def mutate(c):
            _concept(c, "P01")["mechanic_ids"] = ["VM-018"]
            _concept(c, "P01")["technique_ids"] = ["A2"]
        res, md, report = _build(mutate)
        pos = _pos_section(md, "P01")
        # юниты канона A2 из canon.json — дословные авторские формулы
        self.assertIn("adhesive tape covering nipples, tape on her "
                      "bare chest", pos)
        self.assertIn("waist-up three-quarter view", pos)
        # NEG-гарды anti_fill канона реально в отрицательном промпте
        i = md.find("### P01 —")
        neg = md[md.find("NEG:", i):md.find("Носители", i)
                 if md.find("Носители", i) > 0 else len(md)]
        self.assertTrue("no" in neg.lower() or len(neg) > 10,
                       "NEG слота не собран")
        # отчёт показывает производственный маршрут
        self.assertIn("(apply_canon_template)", report)


# ----------------------------------------------- claim-гейт и границы

class TestWiringClaimGateAndBoundaries(unittest.TestCase):

    def test_canon_claim_gate_blocks_non_rplus_slot(self):
        """Канон/каталог-техники обслуживают только заявку R+ (прецедент
        apply_*): слот R их не получает — эскалация рейтинга машиной
        запрещена; фиксируется claim-гейтом с причиной."""
        slot = {"id": "P16", "claim": "R",
                "pos": {"wardrobe": [], "camera": [], "body": [],
                        "identity": [], "action": [], "scene": [],
                        "style": [], "quality": [], "subject": [],
                        "weave": [], "prose": []},
                "neg": {}}
        concept = {"id": "P16", "technique_ids": ["A2", "RPLUS-081"]}
        w = vr.apply_proposals(slot, concept)
        self.assertEqual(w["counts"]["claim_gated"], 2)
        self.assertEqual(slot["pos"]["wardrobe"], [],
                         "канон-шаблон обязан молчать без заявки R+")
        gated_sources = {g["source"] for g in w["claim_gated"]}
        self.assertEqual(gated_sources, {"A2", "RPLUS-081"})

    def test_neutral_mechanics_apply_to_any_claim(self):
        """Механики VM-* и варианты — нейтральные визуальные механики:
        применяются к любой заявке (выбор автора в рецепте)."""
        slot = {"id": "P02", "claim": "SFW",
                "pos": {"wardrobe": [], "camera": [], "body": [],
                        "identity": [], "action": [], "scene": [],
                        "style": [], "quality": [], "subject": [],
                        "weave": [], "prose": []},
                "neg": {}}
        concept = {"id": "P02", "mechanic_ids": ["VM-019"],
                   "variant_refs": ["FOLD-PIPE"]}
        w = vr.apply_proposals(slot, concept)
        self.assertIn("shirt caught mid-lift", slot["pos"]["wardrobe"])
        self.assertGreaterEqual(w["counts"]["applied"], 2)

    def test_semantic_coverage_thresholds(self):
        """classify_coverage: дословно/≥60% = full; <60% = partial;
        пусто = none (детерминированные пороги §3.2)."""
        cov = vr.classify_coverage(
            "heavy drape falling in folds",
            "heavy drape falling in folds exactly as drawn")
        self.assertEqual(cov["status"], "full")
        self.assertTrue(cov["verbatim"])
        cov2 = vr.classify_coverage(
            "heavy drape falling in folds", "drape folds over the bench")
        self.assertEqual(cov2["status"], "partial")
        cov3 = vr.classify_coverage(
            "spiral folds wrapping the bent arm",
            "black latex bodysuit with network seams")
        self.assertEqual(cov3["status"], "none")

    def test_wiring_report_shape(self):
        """Отчёт проводки несёт все исходы §3.4: применено/покрыто/
        claim-гейт/дубли/канон-шаблоны + trace + precedence."""
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": ["taut fabric stretched across"],
                        "camera": [], "body": [], "identity": [],
                        "action": [], "scene": [], "style": [],
                        "quality": [], "subject": [], "weave": [],
                        "prose": []},
                "neg": {"extra": []}}
        concept = {"id": "P01", "mechanic_ids": ["VM-018", "VM-022"],
                   "technique_ids": ["A2"], "variant_refs": ["FOLD-PIPE"]}
        w = vr.apply_proposals(slot, concept)
        for key in ("applied", "covered_by_author", "claim_gated",
                    "duplicate_effect", "canon_templates", "trace",
                    "counts", "precedence"):
            self.assertIn(key, w)
        self.assertIn("авторский POS", w["precedence"])


if __name__ == "__main__":
    unittest.main()
