# -*- coding: utf-8 -*-
"""Тесты dual-layer WARN-гейта (директива THREAD5.1 «INTEGRATE R+ EROTIC
ORACLE INTO EXISTING V2», 2026-12-17, crosswalk строка 07 — аддитивная
advisory-проверка carrier-in-frame/dual-layer как WARN-гейт).

Честность детекции задокументирована: T5-52 P03/P33 убиты на стороне
РЕНДЕРА (текст был «over bare skin» / «a swimsuit bottom» — слой вставил
генератор) — текстовый гейт их не ловит и не должен. Ловит только
авторинг-конструкции «топ под/над механическим носителем» (sweater under
the rope, one-piece under the wave). Carrier-in-frame — уже есть
(TORSO_ZONE × CLOSE_FACE, F6а 2026-12-12) — не дублируется.
"""
import json
import unittest
from pathlib import Path

import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import prompt as pp  # noqa: E402


class TestDualLayerCarrierGate(unittest.TestCase):

    def test_synthetic_killers_caught(self):
        """Явные авторинг-конструкции dual-layer — WARN: кофта под
        верёвкой (P03-класс), one-piece под волной (P33-класс)."""
        for unit in (
                "a grey sweater under the rope harness, sleeves pushed up",
                "an one-piece swimsuit under the wave crest",
                "rope harness over a knit shirt, the knot at the sternum",
        ):
            slot = {"pos": {"wardrobe": [unit]}}
            problems = pp.check_dual_layer_carrier(slot)
            self.assertTrue(problems, f"«{unit}» обязан ловиться")
            self.assertIn("dual-layer", problems[0])

    # Задокументированные ИНТЕНЦИОННЫЕ dual-layer-слоты живых контрактов:
    # эксперимент партии, не ложный WARN гейта. T5-55 P32 — EXP-протокол
    # «Rope Frame Carrier dual-layer» (директива ILON 2026-12-19 «BUILD
    # T5-55 MECHA-MUSUME · VOLT LAB · VISUAL FOUNDATION FIELD TEST»):
    # репликация рендер-находки T5-52 P03 на уровне текста, пара
    # P31 (чистый повтор, контроль) / P32 (dual-layer) заморожена — WARN
    # и есть наблюдение эксперимента (gate-report T5-55, LAW6 P32).
    DOCUMENTED_INTENTIONAL = {("T5-55", "P32")}

    def test_live_contracts_zero_false_positives(self):
        """Все живые партии — 0 НЕЗАДОКУМЕНТИРОВАННЫХ WARN: гейт не шумит
        на легальных конструкциях (двойной прогон: wardrobe/weave/action);
        исключение — интент-слоты DOCUMENTED_INTENTIONAL (эксперимент
        dual-layer партии T5-55, WARN = наблюдение, не дефект)."""
        seen = []
        for b in sorted((ROOT / "batches").glob("T5-*/contract.json")):
            c = json.loads(b.read_text(encoding="utf-8"))
            batch = b.parent.name
            for s in c.get("slots", []):
                if pp.check_dual_layer_carrier(s):
                    seen.append((batch, s["id"]))
        unexpected = [x for x in seen if x not in self.DOCUMENTED_INTENTIONAL]
        self.assertEqual(unexpected, [])
        self.assertEqual(seen, sorted(self.DOCUMENTED_INTENTIONAL),
                         "интент-слот из списка пропал — протокол партии "
                         "не собран/изменён; обнови список осознанно")

    def test_render_injection_not_caught_and_documented(self):
        """T5-52 P03/P33 — текст был чистым («over bare skin», «a swimsuit
        bottom»): рендер-инъекция слоя текстом не детектится — проверка
        обязана молчать на чистом тексте (честность задокументирована в
        докстринге и §13.4 RATING-CALIBRATION.md)."""
        self.assertEqual(pp.check_dual_layer_carrier(
            {"pos": {"wardrobe": [
                "her jump rope wrapped criss-cross around her chest over "
                "bare skin, the wooden handles hanging at her sides",
                "a swimsuit bottom below the water"]}}), [])
        doc = (ROOT / "docs" / "RATING-CALIBRATION.md").read_text(
            encoding="utf-8")
        self.assertIn("Dual-layer", doc)   # §13.4 класс жив в документации

    def test_legal_constructions_pass(self):
        """Легальные конструкции не ловятся: открытый верх (open
        windbreaker над тейпом P06) · «her only top under the open coat»
        (top — сам носитель) · sports-bra/bodysuit КАК носитель ·
        deep-plunge (T5-44 P06: вырез открыт, harness — носитель) ·
        топ-предмет без предикации к носителю · отрицание второго слоя
        (D2 аудита 2026-12-21: T5-56 P06 «no shirt underneath» — носитель
        по голой коже, легальная R+-конструкция; до фикса гейт ловил
        «shirt» в отрицании и красил квиток сборки ложным dual: WARN)."""
        legal = [
            "black nipple tape crossed in an X, tape on her bare chest "
            "under the open windbreaker",
            "bone-porcelain nipple covers on bare chest, her only top "
            "under the open archive coat",
            "a worn grey sports bra and short shorts, covered nipples by "
            "the bra's firm shelf",
            "deep-plunge one-piece in matte onyx under a cross-laced "
            "underbust harness, covered nipples by the harness lattice",
            "the annex bodysuit in scale-pattern mesh, low at the spine",
            "her wrap of silk ribbon trailing the scene",
            # D2 (аудит 2026-12-21): дословный юнит T5-56/P06 — отрицание
            # второго слоя, носитель работает по голой коже
            "drawstring dock shorts at the hip, rope coil over one "
            "shoulder, no shirt underneath",
            # вторая форма отрицания (без «no»): явное отсутствие слоя
            "without a top, rope coil across her bare chest",
        ]
        for unit in legal:
            self.assertEqual(
                pp.check_dual_layer_carrier({"pos": {"wardrobe": [unit]}}), [],
                f"ложный WARN на легальном «{unit[:40]}…»")

    def test_negation_does_not_silence_live_layer(self):
        """Гард отрицания (D2) не глушит юниты, где рядом с отрицанием
        есть НЕ-отрицанный слой: «rope harness over a grey sweater, no
        shirt underneath» — sweater живой (второй слой), WARN обязателен;
        в докстринге гейта это требование регрессии зафиксировано."""
        mixed = [
            "rope harness over a grey sweater, no shirt underneath",
            "rope coil over one shoulder, no shirt underneath, a grey "
            "sweater tied at the waist",
            "mesh across her chest, no shirt, but a hoodie draped over "
            "the mesh at her collar",
        ]
        for unit in mixed:
            problems = pp.check_dual_layer_carrier(
                {"pos": {"wardrobe": [unit]}})
            self.assertTrue(
                problems, f"гард заглушил живой слой в «{unit[:50]}…»")
            self.assertIn("dual-layer", problems[0])

    def test_wired_as_warn_not_fail(self):
        """Ярус — WARN (не FAIL): вызов в core/batch.py рядом с
        check_geometry_contradiction (§3.1), в gates["warn"], префикс
        «dual:»; validate_future_contract (гейт партии) не содержит."""
        batch_src = (ROOT / "core" / "batch.py").read_text(encoding="utf-8")
        self.assertIn('gates["warn"] += [f"{s[\'id\']} dual: {w}"',
                      batch_src)
        self.assertIn("pp.check_dual_layer_carrier", batch_src)
        # не в гейте партии
        from core import policy as cp
        self.assertNotIn("check_dual_layer_carrier",
                         cp.validate_future_slots.__doc__ or "")


if __name__ == "__main__":
    unittest.main()
