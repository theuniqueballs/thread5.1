# -*- coding: utf-8 -*-
"""Тесты UI-расширения R+ Lab (директива THREAD5.1 «INTEGRATE R+ EROTIC
ORACLE INTO EXISTING V2», 2026-12-17, crosswalk строки 05/06 — UI Lab:
фильтры роли/доказанности/историчности + erotic expressiveness).

Границы: сессия автора остаётся файлом-памятью (route.ts merge через
spread — новое поле проходит без смены схемы записи); выразительность —
отдельное измерение, НЕ триггер тира; экспорт CSV несёт колонку.
Оверлей остаётся аддитивным (apply_overlay.py без изменений).
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "ui-rplus-lab"
VIEW = OVERLAY / "src" / "components" / "t5" / "rplus-view.tsx"
ROUTE = OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "route.ts"
EXPORT = OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "export" / "route.ts"


class TestOracleUiFilters(unittest.TestCase):

    def test_role_filter_present(self):
        """Фильтр роли: 11 ролей кадра каталога (носитель/гардероб/
        материал/посадка/поза/камера/намерение/реквизит/взаимодействие/
        сцена/компаунд) + селект в библиотеке."""
        view = VIEW.read_text(encoding="utf-8")
        for role in ("carrier", "wardrobe", "material", "fit", "pose",
                     "camera", "intent", "prop", "interaction", "scene",
                     "compound"):
            self.assertIn(f"'{role}'", view, f"роль {role} пропала")
        for ru in ("носитель", "гардероб", "материал", "посадка", "поза",
                   "камера", "намерение", "реквизит", "взаимодействие",
                   "сцена", "компаунд"):
            self.assertIn(ru, view)
        self.assertIn("ui.role !== 'all'", view)
        self.assertIn("роль: все", view)

    def test_origin_filter_present(self):
        """Фильтр историчности: v2-core база / v1-restored V1-арсенал;
        чипы происхождения на карточке и в карточке записи."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("v2-core", view)
        self.assertIn("v1-restored", view)
        self.assertIn("V1-арсенал", view)
        self.assertIn("ui.origin !== 'all'", view)
        self.assertIn("происхождение: все", view)
        self.assertIn("происхождение: {ORIGIN_RU", view)

    def test_evidence_filter_present(self):
        """Фильтр доказанности: авторские решения из дельт — есть/нет
        решения + конкретные тиры автора (R+/R/PG-13/context-dependent)."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("ui.evidence === 'decided'", view)
        self.assertIn("ui.evidence === 'none'", view)
        self.assertIn("t.author_rating != null", view)
        self.assertIn("решение автора есть", view)
        self.assertIn("без авторского решения", view)
        self.assertIn("автор: R+", view)

    def test_erotic_expressiveness_dual_score(self):
        """Двойная оценка в вердикте: expressiveness present/partial/absent
        — отдельное измерение от тира, автор заполняет, НЕ триггер;
        сохраняется в сессию и показывается в зафиксированных вердиктах."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("erotic_expressiveness", view)
        for v in ("'present'", "'partial'", "'absent'"):
            self.assertIn(v, view)
        self.assertIn("отдельно от тира", view)
        self.assertIn("НЕ триггер", ROUTE.read_text(encoding="utf-8"))
        self.assertIn("erotic_expressiveness",
                      ROUTE.read_text(encoding="utf-8"))
        self.assertIn("erotic_expressiveness: expressiveness", view)

    def test_export_csv_carries_expressiveness(self):
        """Экспорт CSV несёт колонку erotic_expressiveness после
        redundant_or_poorly_combined (сессия + advisory рядом)."""
        exp = EXPORT.read_text(encoding="utf-8")
        self.assertIn("'erotic_expressiveness'", exp)
        self.assertLess(exp.index("'redundant_or_poorly_combined'"),
                        exp.index("'erotic_expressiveness'"))
        self.assertIn("v.erotic_expressiveness ?? ''", exp)

    def test_count_is_dynamic_not_hardcoded(self):
        """Счётчик библиотеки динамический (229 записей после V1-арсенала),
        не хардкод «/ 200»."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("{filtered.length} / {techniques.length}", view)
        self.assertNotIn("/ 200</span>", view)

    def test_technique_type_extended(self):
        """Интерфейс Technique знает role/origin (билдер пишет их с
        2026-12-17); VerdictEntry — опциональное поле, backward-compatible."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("role?: string; origin?: string;", view)
        self.assertIn(
            "erotic_expressiveness?: 'present' | 'partial' | 'absent' | null;",
            view)

    def test_no_rating_trigger_semantics(self):
        """Семантический гарант: выразительность описана как НЕ-триггер
        тира (двойная оценка: тир — факт, выразительность — намерение)."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("не повышает тир", view)
        self.assertIn("тир — факт, выразительность — намерение", view)


if __name__ == "__main__":
    unittest.main()
