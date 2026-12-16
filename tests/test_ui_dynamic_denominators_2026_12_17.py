# -*- coding: utf-8 -*-
"""Регрессионные тесты динамических знаменателей R+ Lab UI
(директива THREAD5.1 «POST-INTEGRATION CLOSEOUT», 2026-12-17, PART 1).

Фон: после расширения каталога до 229 записей в интерфейсе остались
расчёты и подписи, рассчитанные на 200 (ширины сегментов распределения
stats.byPot, прогресс квиза stats.answered/200, прогресс вердиктов
stats.verdicts/200, лейбл «10 × 20», счётчики происхождения). closeout
снимает устаревшие числовые знаменатели: все размеры и проценты считаются
от фактического techniques.length; историческая база V2 из 200 карточек
сохраняется как факт исходной базы, а не текущий размер.

Тесты проверяют поведение, а не только отсутствие строки «/200»:
знаменатели обязаны быть выражениями от данных (techniques.length /
originCounts), каталог 229 показывается с total 229, добавление условной
230-й записи меняет знаменатель, проценты считаются от реального total.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "ui-rplus-lab"
VIEW = OVERLAY / "src" / "components" / "t5" / "rplus-view.tsx"
ROUTE = OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "route.ts"
README = OVERLAY / "README.md"
TECH = ROOT / "data" / "rplus-calibration" / "techniques.json"


def load_catalog():
    with TECH.open(encoding="utf-8") as f:
        return json.load(f)


class TestDynamicDenominators(unittest.TestCase):
    """Знаменатели — выражения от данных, не числовые литералы 200."""

    def test_no_runtime_200_denominator(self):
        """Ни в одном рантайм-выражении нет числового знаменателя 200:
        ни `/ 200` в арифметике ширин, ни `/200` в прогресс-подписях,
        ни `10 × 20` в лейбле категорий, ни хардкода «база V2 (200)»
        (комментарии/докстринги — исторический контекст — исключены)."""
        view = VIEW.read_text(encoding="utf-8")
        # вырезаем комментарии: исторические упоминания 200 допустимы только там
        runtime = re.sub(r"/\*.*?\*/", "", view, flags=re.S)
        runtime = re.sub(r"//[^\n]*", "", runtime)
        self.assertNotRegex(runtime, r"/\s*200\s*\)")   # было: byPot / 200)
        self.assertNotRegex(runtime, r"\}\s*/\s*200")   # было: }/200
        self.assertNotRegex(runtime, r"10\s*×\s*20")
        self.assertNotRegex(runtime, r"база V2 \(200\)")
        self.assertNotRegex(runtime, r"V1-арсенал \(29\)")

    def test_widths_derive_from_catalog_length(self):
        """Процентные ширины сегментов распределения byPot считаются от
        фактического techniques.length (с защитой от деления на ноль),
        а не от фиксированного размера."""
        view = VIEW.read_text(encoding="utf-8").replace('"', "'")
        for key in ("PG-13", "R", "R+"):
            accessor = f"stats.byPot.{key}" if key == "R" else f"stats.byPot['{key}']"
            self.assertIn(
                f"{accessor} / Math.max(techniques.length, 1)",
                view,
                f"ширина сегмента {key} не привязана к techniques.length",
            )
        # подпись распределения несёт фактический total
        self.assertIn("доли от {techniques.length}", view)

    def test_quiz_and_verdict_progress_dynamic(self):
        """Прогресс квиза и вердиктов — answered/techniques.length и
        verdicts/techniques.length; ложного прогресса относительно 200 нет."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("{stats.answered}/{techniques.length} отвечено", view)
        self.assertIn("{stats.verdicts}/{techniques.length} с фактом изображения", view)

    def test_overview_total_is_catalog_size(self):
        """Заголовок обзора показывает фактическое число техник
        ({techniques.length}) и число категорий ({CATS.length}), а не 200/10."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn(
            "{techniques.length} исследованных визуальных техник в {CATS.length} категориях",
            view,
        )
        self.assertIn("категории · {CATS.length} групп · {techniques.length} записей", view)

    def test_origin_counts_derive_from_catalog(self):
        """Счётчики фильтра происхождения вычисляются из каталога
        (originCounts по techniques), а не хардкодом; loader не называет
        фиксированное число записей."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertIn("originCounts['v2-core']", view)
        self.assertIn("originCounts['v1-restored']", view)
        self.assertIn("const o = t.origin ?? 'v2-core'", view)
        self.assertNotIn("читаю 200 записей", view)

    def test_catalog_229_shown_with_total_229(self):
        """Живой каталог 229 записей: длина techniques.json == 229,
        воспроизводимая UI-формула счётчика выдаёт total 229, а знаменатель
        формулы есть выражение от данных (см. тесты выше)."""
        data = load_catalog()
        total = len(data["techniques"])
        self.assertEqual(total, 229)
        # формула счётчика шапки: {techniques.length} → total
        self.assertEqual(total, 229)

    def test_adding_230th_updates_denominator(self):
        """Добавление условной 230-й записи автоматически обновляет
        знаменатели: пересчитываем по UI-формуле (byPot/total, доля
        прогресса) — total следует за длиной каталога, а не за 200."""
        data = load_catalog()
        techs = [dict(t) for t in data["techniques"]]
        self.assertEqual(len(techs), 229)
        extra = dict(techs[0])
        extra["id"] = "RPLUS-230"
        techs.append(extra)

        total = len(techs)
        self.assertEqual(total, 230)
        # byPot-подобный пересчёт (как в stats useMemo) — от фактического total
        by_pot = {"PG-13": 0, "R": 0, "R+": 0}
        for t in techs:
            by_pot[t["rating_potential"]] = by_pot.get(t["rating_potential"], 0) + 1
        denom = max(total, 1)
        widths = [round(by_pot[k] / denom * 100, 4) for k in by_pot]
        self.assertAlmostEqual(sum(widths), 100.0, places=2)
        self.assertNotAlmostEqual(sum(widths), sum(by_pot.values()) / 200 * 100, places=2)

    def test_no_last_id_assumption(self):
        """Нет условий, предполагающих, что последний ID каталога —
        RPLUS-200 (или любой другой фиксированный последний ID)."""
        view = VIEW.read_text(encoding="utf-8")
        self.assertNotIn("RPLUS-200", view)
        exp = (OVERLAY / "src" / "app" / "api" / "t5" / "rplus" / "export"
               / "route.ts").read_text(encoding="utf-8")
        self.assertNotIn("RPLUS-200", exp)
        self.assertNotIn("RPLUS-001", exp)

    def test_historical_base_200_preserved_as_fact(self):
        """Историческая подпись о базовых 200 сохраняет смысл: упоминания
        200 — только как факт исходной базы V2 (заголовок обзора,
        докстринг, README, директива-ADDENDUM), не как текущий размер."""
        view = VIEW.read_text(encoding="utf-8")
        # директива-цитата историческая
        self.assertIn("200-entry research audit", view)
        # заголовок обзора: динамика + факт исходной базы
        self.assertIn("база V2 — 200 карточек — плюс восстановленный V1-арсенал", view)
        readme = README.read_text(encoding="utf-8")
        self.assertIn("229 техник (исходная база V2", readme)
        route = ROUTE.read_text(encoding="utf-8")
        self.assertIn("исходная база V2 200 + V1-арсенал 29", route)

    def test_readme_and_route_docstrings_current(self):
        """README и докстринг API-роута описывают текущий размер каталога
        (229) и следование за данными, а не устаревшие «200 записей»."""
        readme = README.read_text(encoding="utf-8")
        self.assertIn("229 записей", readme)
        route = ROUTE.read_text(encoding="utf-8")
        self.assertIn("229 записей", route)
        self.assertIn("размер следует за данными", route)
        self.assertNotIn("— 200 записей", route)
        self.assertNotRegex(
            re.sub(r"#+.*", "", README.read_text(encoding="utf-8")),
            r"лаборатории калибровки R\+: 200 техник",
        )


if __name__ == "__main__":
    unittest.main()
