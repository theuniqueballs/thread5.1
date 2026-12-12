# -*- coding: utf-8 -*-
"""AUTHOR DECISIONS 2026-12-09 §6 — миграция рабочей SO-полки в V2.

Рабочая SO-полка перенесена из READ-ONLY снимка thread5/special/ в V2
(special/ в корне) байт-в-байт с сохранением идентификаторов и истории;
снимок V1 не тронут. Эти тесты фиксируют соответствие источник ↔ назначение
и то, что прилавок читает полку V2 (M4 закрыт: новые SO не требуют правок
thread5/)."""

from __future__ import annotations

import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAP_SHELF = ROOT / "thread5" / "special"
V2_SHELF = ROOT / "special"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


class TestSOShelfV2(unittest.TestCase):
    """Инвентарь полки V2: миграция байт-в-байт (2026-12-09) + первый
    легитимный раскол директивой автора 2026-12-13 (ANA SO-25 REISSUE
    + DOE SO-26 DELIVERY): SO-25 переиздан (активное = FORGE SO-18
    «СЕМЬ МИНУТ», прежняя версия — в special/archive/ byte-for-byte),
    SO-26 добавлен (синк FORGE SO-19 «ДЕВОЧКА У ОКНА»). Остальные
    заказы остаются байт-в-байт копиями снимка."""

    def test_shelf_exists_with_26_orders(self):
        orders = sorted((p for p in V2_SHELF.glob("SO-*.md")
                         if ".gate-report." not in p.name),
                        key=lambda p: int(re.search(r"(\d+)", p.stem).group(1)))
        self.assertEqual(len(orders), 26, "на полке V2 должно быть 26 заказов")
        nums = [int(re.search(r"(\d+)", p.stem).group(1)) for p in orders]
        self.assertEqual(nums, list(range(1, 27)),
                         "нумерация SO-01..SO-26 без пропусков и дублей")

    def test_orders_byte_identical_to_snapshot(self):
        # 2026-12-13: SO-25 переиздан, SO-26 — новый синк (нет источника
        # в снимке); оба исключены из байт-в-байт-инварианта легитимно
        orders = [p for p in V2_SHELF.glob("SO-*.md")
                  if ".gate-report." not in p.name]
        for p in orders:
            if p.name in ("SO-25.md", "SO-26.md"):
                continue  # директива автора 2026-12-13 (см. ниже)
            src = SNAP_SHELF / p.name
            self.assertTrue(src.exists(), f"{p.name}: нет источника в снимке")
            self.assertEqual(sha(p), sha(src),
                             f"{p.name}: полка V2 ≠ снимок (миграция байт-в-байт)")

    def test_so25_reissue_directive(self):
        """SO-25 — переиздание: активное = FORGE SO-18; прежняя версия
        заархивирована byte-for-byte (снимок = источник сверки)."""
        active = (V2_SHELF / "SO-25.md").read_text(encoding="utf-8")
        self.assertIn("СЕМЬ МИНУТ", active, "активный SO-25 = FORGE SO-18")
        self.assertIn("ПЕРЕИЗДАНИЕ", active)
        arc = V2_SHELF / "archive" / "SO-25.md"
        self.assertTrue(arc.exists(), "архивная копия прежнего SO-25")
        snap25 = SNAP_SHELF / "SO-25.md"
        self.assertEqual(sha(arc), sha(snap25),
                         "архив = прежняя версия byte-for-byte (снимок)")
        self.assertIn("ЗАПИСКА ПОД ЖУРНАЛОМ", arc.read_text(encoding="utf-8"))
        # архивная квитанция прежней версии тоже сохранена
        arc_gr = V2_SHELF / "archive" / "SO-25.gate-report.md"
        snap_gr = SNAP_SHELF / "SO-25.gate-report.md"
        self.assertTrue(arc_gr.exists(), "архивная квитанция прежнего SO-25")
        self.assertEqual(sha(arc_gr), sha(snap_gr))

    def test_so26_doe_sync_directive(self):
        """SO-26 — синк FORGE SO-19 (B-11 Doe) следующим свободным
        номером (директива автора 2026-12-13)."""
        so26 = (V2_SHELF / "SO-26.md").read_text(encoding="utf-8")
        self.assertIn("ДЕВОЧКА У ОКНА", so26)
        self.assertIn("SO-19", so26, "источник синка — FORGE SO-19")
        self.assertIn("B-11", so26)

    def test_gate_reports_byte_identical(self):
        grs = sorted(V2_SHELF.glob("SO-*.gate-report.md"))
        self.assertEqual(len(grs), 14,
                         "14 квитанций гейтов (SO-13..SO-26; SO-25 — "
                         "свежая квитанция переиздания 2026-12-13)")
        for p in grs:
            if p.name in ("SO-25.gate-report.md", "SO-26.gate-report.md"):
                continue  # свежие квитанции V2-эпохи (переиздание SO-25,
                # синк SO-26 — директива 2026-12-13); в снимке их нет
            src = SNAP_SHELF / p.name
            self.assertTrue(src.exists())
            self.assertEqual(sha(p), sha(src))

    def test_verdicts_migrated_byte_identical(self):
        vd = V2_SHELF / "verdicts"
        files = sorted(list(vd.glob("SO-*-verdict-*.md")) + list(vd.glob("SO-*.json")))
        self.assertEqual(len(files), 14,
                         "14 SO-вердиктов (SO-01..05 md + SO-13..21 json)")
        snap_verdicts = ROOT / "thread5" / "verdicts"
        for p in files:
            src = snap_verdicts / p.name
            self.assertTrue(src.exists())
            self.assertEqual(sha(p), sha(src))

    def test_so_template_present(self):
        tpl = V2_SHELF / "_SO-TEMPLATE.md"
        self.assertTrue(tpl.exists(), "шаблон авторинга SO на полке V2")
        src = ROOT / "thread5" / "batches" / "_SO-TEMPLATE.md"
        self.assertEqual(sha(tpl), sha(src), "шаблон — вербатим-копия снимка")

    def test_shelf_readme_documents_migration(self):
        rd = (V2_SHELF / "README.md").read_text(encoding="utf-8")
        self.assertIn("AUTHOR DECISIONS 2026-12-09", rd)
        self.assertIn("SO-27", rd, "следующий свободный номер задокументирован")
        self.assertIn("forge-bridge.json", rd)
        self.assertIn("archive/", rd, "архив переиздания задокументирован")

    def test_next_t5_number_free(self):
        self.assertFalse((V2_SHELF / "SO-27.md").exists(),
                          "SO-27 должен быть свободен (следующий T5-номер "
                          "после синка SO-26 директивой 2026-12-13)")


class TestCounterUsesV2Shelf(unittest.TestCase):
    """Прилавок читает полку V2, не снимок (M4 закрыт)."""

    def setUp(self):
        self.src = (ROOT / "tools" / "run_ui.sh").read_text(encoding="utf-8")

    def test_special_symlink_points_to_v2(self):
        self.assertIn('V2_SO_SHELF="$ROOT/special"', self.src)
        self.assertIn('ln -sfn "$V2_SO_SHELF" "$RUNTIME/special"', self.src,
                      "runtime-симлинк special → полка V2")

    def test_no_silent_fallback_to_snapshot_special(self):
        self.assertNotIn('"$SNAP/special"', self.src,
                         "фолбэк полки на снимок запрещён (тихая подмена V1)")
        # спец-каталоги из симлинк-цикла снимка исключены
        loop = re.search(r"for d in ([^\n]+); do", self.src)
        self.assertTrue(loop)
        self.assertNotIn("special", loop.group(1).split(),
                         "special не должен симлинковаться из снимка")

    def test_preflight_fails_without_v2_shelf(self):
        self.assertIn('[ ! -d "$V2_SO_SHELF" ]', self.src,
                      "отсутствие полки V2 = громкая ошибка префлайта")

    def test_verdicts_overlay(self):
        self.assertIn('cp -n "$V2_SO_SHELF"/verdicts/*', self.src,
                      "SO-вердикты полки V2 доливаются в runtime-вердикты")


class TestStateMarker(unittest.TestCase):
    """Машинный маркер знает про полку V2."""

    def test_marker_has_so_shelf(self):
        state = json.loads((ROOT / "V2-STATE.json").read_text(encoding="utf-8"))
        self.assertEqual(state["so_shelf_v2"]["path"], "special/")
        self.assertEqual(state["so_shelf_v2"]["orders"], 26,
                         "26 заказов после директивы 2026-12-13 "
                         "(SO-25 переиздан, SO-26 добавлен)")
        self.assertEqual(state["so_shelf_v2"]["next_free_t5_number"], "SO-27")


class TestForgeSide(unittest.TestCase):
    """FORGE-сторона согласована с миграцией."""

    def test_forge_registry_points_to_v2_shelf(self):
        reg = json.loads(
            (ROOT / "bot-forge" / "specs" / "forge-bridge.json")
            .read_text(encoding="utf-8"))
        self.assertIn("рабочую SO-полку V2 special/", reg["usage_policy"])

    def test_doe_so19_on_forge_side(self):
        so19 = ROOT / "bot-forge" / "bots" / "B-11-doe" / "special" / "SO-19.md"
        self.assertTrue(so19.exists(), "титульник Doe (FORGE SO-19, DRAFT)")
        # синк исполнен директивой автора 2026-12-13 (DOE SO-26 DELIVERY):
        # T5 SO-26 на полке, источник — FORGE SO-19
        self.assertTrue((V2_SHELF / "SO-26.md").exists(),
                        "T5 SO-26 — синк FORGE SO-19 (директива 2026-12-13)")

    def test_forge_numbers_no_clash_with_t5(self):
        """FORGE- и T5-нумерации — отдельные ряды: оба ряда целы."""
        forge_files = sorted(
            (ROOT / "bot-forge" / "bots").glob("B-*/special/SO-*.md"))
        forge_nums = sorted(int(re.search(r"(\d+)", p.stem).group(1))
                            for p in forge_files)
        self.assertEqual(forge_nums,
                         [6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
                         "FORGE-ряд: SO-06..08,10..19 (SO-09 в архиве снимка)")


if __name__ == "__main__":
    unittest.main()
