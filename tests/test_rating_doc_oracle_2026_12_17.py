# -*- coding: utf-8 -*-
"""Тесты раздела «advisory ≠ факт: носители» (директива THREAD5.1
«INTEGRATE R+ EROTIC ORACLE INTO EXISTING V2», 2026-12-17, crosswalk
строка 01 — доп. раздел RATING-CALIBRATION.md, текст не код).

Раздел объясняет КЛАСС несоответствия advisory↔факт по носителям:
advisory оценивает текст, самостоятельность носителя доказывает только
авторский вердикт без tape-пола; A/C-доказательность T5-52, убийцы
носителя, мягкий ориентир объёма, границы V1. LAW-2.2/NEG-2/пороги
разделом НЕ меняются.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "RATING-CALIBRATION.md"


class TestAdvisoryVsFactCarriersDoc(unittest.TestCase):

    def test_section_present(self):
        """§13 «Advisory ≠ факт: носители» существует и объясняет класс
        (несоответствие advisory↔факт по носителям задокументировано
        с T5-49 — теперь объяснено как класс текстом, не кодом)."""
        doc = DOC.read_text(encoding="utf-8")
        self.assertIn("## 13. Advisory ≠ факт: носители (Oracle, 2026-12-17)", doc)
        self.assertIn("Advisory (SignalAnalyzer) оценивает ТЕКСТ", doc)
        self.assertIn("без общего пола tape-93", doc)

    def test_confirmed_and_conditional_tables(self):
        """A-подтверждения T5-52 (mesh/harness/latex) и C-гипотезы с
        условиями ретеста (wet/slime/waterline) — с опорой на слоты."""
        doc = DOC.read_text(encoding="utf-8")
        for carrier, slot in (("mesh-knots", "T5-43 P05"),
                              ("mesh-knots", "T5-52 P25"),
                              ("harness-straps", "T5-52 P26"),
                              ("latex-second-skin", "T5-52 P29")):
            self.assertIn(carrier, doc)
        self.assertIn("T5-43 P05 + T5-52 P25", doc)
        for cond in ("wet-sheer", "slime-strand", "waterline",
                     "bikini bottom only"):
            self.assertIn(cond, doc)
        # правило коррекции Issue №1 дословно
        self.assertIn("чистого ретеста", doc)

    def test_v1_boundary_stated(self):
        """Граница V1: тировые отметки V1 — исторический контекст;
        auto-floor НЕ возвращается (§4/LAW-2.1); 29 карточек — словарь."""
        doc = DOC.read_text(encoding="utf-8")
        self.assertIn("законами V2 не стали", doc)
        self.assertIn("НЕ возвращаются", doc)
        self.assertIn("origin=v1-restored", doc)
        self.assertIn("RPLUS-201..229", doc)

    def test_soft_target_and_dual_score_crossrefs(self):
        """Перекрёстные ссылки живые: cast-policy main_rplus_volume ·
        main_rplus_advisory · erotic_expressiveness (НЕ триггер) ·
        author-delta-2026-12-17.json · A-архетипы core/ab.py."""
        doc = DOC.read_text(encoding="utf-8")
        self.assertIn("main_rplus_volume", doc)
        self.assertIn("main_rplus_advisory", doc)
        self.assertIn("erotic_expressiveness", doc)
        self.assertIn("НЕ триггер", doc)
        self.assertIn("author-delta-2026-12-17.json", doc)
        self.assertIn("evidence: A", doc)

    def test_no_law_change_claim(self):
        """Раздел — текст, не код: LAW-2.2/NEG-2/пороги НЕ меняются
        (заявлено в преамбуле раздела)."""
        doc = DOC.read_text(encoding="utf-8")
        self.assertIn("правила LAW-2.2/NEG-2/порогов не меняются", doc)


if __name__ == "__main__":
    unittest.main()
