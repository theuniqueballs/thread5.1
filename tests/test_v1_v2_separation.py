# -*- coding: utf-8 -*-
"""ADDENDUM дневной смены 2026-12-09 — жёсткое разделение THREAD5 (V1) и
THREAD5.1 (V2).

Корень жалобы автора «сайт показывает старое»: несколько независимых
механизмов могли тихо подсунуть данные V1:

1. запуск приложения изнутри thread5/ — резолвер store.ts считает
   «cwd с batches/» каноничной раскладкой, а в снимке V1 есть batches/
   T5-01…41 (V1 показывается как актуальные данные);
2. тихий фолбэк кузницы в tools/run_ui.sh на снимок thread5/bot-forge
   (устаревшие боты), если рабочей зоны в корне нет;
3. реестр FORGE-ростера (forge-bridge.json) — живые V2-данные — жил
   внутри READ-ONLY снимка V1.

Исправления (та же смена): run_ui.sh v3 — префлайт V2 по машинному
маркеру V2-STATE.json, ФОЛЛБЭК КУЗНИЦЫ УДАЛЁН (громкая ошибка), реестр
перенесён в bot-forge/specs/forge-bridge.json (байт-в-байт копия
снимка; снимок — замороженная история), список партий прилавка — из
маркера (единая правда). Эти тесты фиксируют разделение.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN_UI = ROOT / "tools" / "run_ui.sh"
MARKER = ROOT / "V2-STATE.json"
RECOVERY = ROOT / "ops" / "RECOVERY.md"
V2_REGISTRY = ROOT / "bot-forge" / "specs" / "forge-bridge.json"
SNAP_REGISTRY = ROOT / "thread5" / "specs" / "forge-bridge.json"


class TestV2Marker(unittest.TestCase):
    """Машинно-проверяемый маркер рабочей зоны."""

    def test_marker_exists_and_parses(self):
        state = json.loads(MARKER.read_text(encoding="utf-8"))
        self.assertEqual(state["project"], "THREAD5.1")
        self.assertEqual(state["version"], "V2")
        self.assertEqual(state["active_branch"], "v2-beta")
        self.assertTrue(state["counter_batches"])

    def test_marker_points_to_real_objects(self):
        state = json.loads(MARKER.read_text(encoding="utf-8"))
        self.assertEqual(state["forge_registry_v2"],
                         "bot-forge/specs/forge-bridge.json")
        self.assertTrue(V2_REGISTRY.exists(), "V2-реестр должен существовать")
        self.assertTrue((ROOT / "tools" / "run_ui.sh").exists())
        self.assertTrue((ROOT / state["recovery_doc"]).exists())
        # все партии прилавка реально существуют как V2-батчи
        for b in state["counter_batches"]:
            self.assertTrue((ROOT / "batches" / b).exists(),
                             f"counter_batches ссылается на несуществующий "
                             f"батч {b}")

    def test_marker_not_inside_snapshot(self):
        """Маркер — только в рабочей зоне V2; в снимке V1 его нет."""
        self.assertFalse((ROOT / "thread5" / "V2-STATE.json").exists())


class TestLauncherNoV1Fallback(unittest.TestCase):
    """tools/run_ui.sh v3: никаких тихих переключений на V1."""

    @classmethod
    def setUpClass(cls):
        cls.src = RUN_UI.read_text(encoding="utf-8")

    def test_preflight_checks_marker(self):
        self.assertIn("V2-STATE.json", self.src)
        self.assertIn("ПРЕФЛАЙТ V2", self.src)

    def test_no_silent_bot_forge_fallback_to_snapshot(self):
        """Фолбэк кузницы на снимок удалён: SRC=$SNAP/bot-forge запрещён."""
        self.assertNotIn("SRC=\"$SNAP/bot-forge\"", self.src)
        self.assertNotIn("SRC=$SNAP/bot-forge", self.src)
        # рабочая зона линкуется напрямую из корня
        self.assertIn('ln -sfn "$ROOT/bot-forge"', self.src)
        # отсутствие рабочей зоны = громкая ошибка (ADDENDUM: не молчать)
        self.assertIn("ФОЛЛБЭКА НА СНАМОК V1 НЕТ", self.src)

    def test_t5_root_explicitly_set(self):
        """T5_ROOT задаётся явно — резолвер приложения не угадывает."""
        self.assertIn('export T5_ROOT="$RUNTIME"', self.src)

    def test_forbids_running_from_snapshot(self):
        self.assertIn("thread5/", self.src)
        self.assertIn("НЕ запускать приложение изнутри thread5/", self.src)
        self.assertIn("$PWD\" = \"$SNAP", self.src.replace("= \"\$SNAP\"",
                                                          "= \"$SNAP\""))

    def test_counter_batches_from_marker(self):
        """Список партий прилавка — единая правда из V2-STATE.json."""
        self.assertIn("counter_batches", self.src)
        # и нет навечно зашитого дефолтного списка
        self.assertNotIn("BATCHES=(T5-42-beta T5-43 T5-44)", self.src)

    def test_v2_registry_priority_in_specs(self):
        """specs: forge-bridge.json берётся из V2-зоны, остальное — снимок."""
        self.assertIn("V2_REGISTRY", self.src)
        self.assertIn('ln -sfn "$V2_REGISTRY"', self.src)


class TestForgeRegistryV2(unittest.TestCase):
    """Реестр FORGE-ростера: живая правда в V2-зоне, снимок — история.

    До 2026-12-13 данные синка V2 обязаны были совпадать со снимком (новых
    синков после миграции не было). Директива автора 2026-12-13 (ANA SO-25
    REISSUE + DOE SO-26 DELIVERY) — первый легитимный раскол данных:
    переиздание SO-25 (активная связь → FORGE SO-18) и новый синк SO-26
    (FORGE SO-19). Инварианты нового состояния: снимок — подмножество
    (строки SO-13..SO-24 неизменны), изменённые/новые строки правильны,
    дублей активных маппингов нет."""

    def test_v2_registry_supersedes_snapshot_legibly(self):
        self.assertTrue(V2_REGISTRY.exists())
        self.assertTrue(SNAP_REGISTRY.exists())
        v2 = json.loads(V2_REGISTRY.read_text(encoding="utf-8"))
        snap = json.loads(SNAP_REGISTRY.read_text(encoding="utf-8"))
        self.assertEqual(v2["version"], snap["version"])
        # неизменные строки снимка сохранены в V2 дословно
        v2_by_t5 = {r["t5"]: r for r in v2["sync"]}
        for row in snap["sync"]:
            if row["t5"] in ("SO-25",):
                continue  # переиздан директивой 2026-12-13 (см. ниже)
            self.assertEqual(v2_by_t5.get(row["t5"]), row,
                             f"строка {row['t5']} изменилась без директивы")
        self.assertEqual(v2["not_synced"], snap["not_synced"])

    def test_reissue_so25_and_new_so26_directive(self):
        """Директива 2026-12-13: SO-25 → FORGE SO-18; +SO-26 → FORGE SO-19."""
        v2 = json.loads(V2_REGISTRY.read_text(encoding="utf-8"))
        v2_by_t5 = {r["t5"]: r for r in v2["sync"]}
        self.assertEqual(v2_by_t5["SO-25"]["forge"], "SO-18")
        self.assertEqual(v2_by_t5["SO-25"]["bot"], "B-10-ana")
        self.assertIn("СЕМЬ МИНУТ", v2_by_t5["SO-25"]["order"])
        self.assertIn("ПЕРЕИЗДАНИЕ", v2_by_t5["SO-25"]["note"])
        self.assertEqual(v2_by_t5["SO-26"]["forge"], "SO-19")
        self.assertEqual(v2_by_t5["SO-26"]["bot"], "B-11-doe")
        self.assertIn("ДЕВОЧКА У ОКНА", v2_by_t5["SO-26"]["order"])
        # историческая связь SO-25 → FORGE SO-17 сохранена в notes
        notes = " ".join(v2["notes"])
        self.assertIn("FORGE SO-17", notes)
        self.assertIn("special/archive/", notes)
        # нет дублей активных маппингов
        t5s = [r["t5"] for r in v2["sync"]]
        forgs = [r["forge"] for r in v2["sync"]]
        self.assertEqual(len(t5s), len(set(t5s)), "дубли T5-номеров")
        self.assertEqual(len(forgs), len(set(forgs)),
                         "дублирующие активные FORGE-маппинги")

    def test_registry_content_sane(self):
        v2 = json.loads(V2_REGISTRY.read_text(encoding="utf-8"))
        self.assertEqual(v2["version"], "1.0.0")
        self.assertTrue(len(v2["sync"]) >= 10)
        # каждый синк указывает на существующего бота: рабочая зона V2 ИЛИ
        # архив снимка (B-02 Rook — архив по решению автора, номер не занят)
        archive = ROOT / "thread5" / "bot-forge" / "_archive"
        for row in v2["sync"]:
            bot_dir = ROOT / "bot-forge" / "bots" / row["bot"]
            bot_arc = archive / row["bot"]
            self.assertTrue(bot_dir.exists() or bot_arc.exists(),
                            f"реестр ссылается на несуществующего бота "
                            f"{row['bot']}")
        # каждый FORGE-заказ существует: в кузнице ИЛИ в архиве снимка
        # (B-02 Rook архивирован решением автора — его SO-09 живёт в
        # thread5/bot-forge/_archive, номер не занят и не реюзается)
        archive = ROOT / "thread5" / "bot-forge" / "_archive"
        for row in v2["sync"]:
            so = (ROOT / "bot-forge" / "bots" / row["bot"] / "special"
                  / f"{row['forge']}.md")
            so_arc = archive / row["bot"] / "special" / f"{row['forge']}.md"
            self.assertTrue(so.exists() or so_arc.exists(),
                            f"{row['t5']} → {row['forge']}: заказа нет")


class TestRecoveryDoc(unittest.TestCase):
    """Документ восстановления контекста GLM: короткий и однозначный."""

    @classmethod
    def setUpClass(cls):
        cls.doc = RECOVERY.read_text(encoding="utf-8")

    def test_covers_version_questions(self):
        for phrase in ("ЕДИНСТВЕННАЯ рабочая версия",
                       "исторический архив",
                       "READ ONLY"):
            self.assertIn(phrase, self.doc)

    def test_launch_instructions(self):
        self.assertIn("tools/run_ui.sh", self.doc)
        self.assertIn("V2-STATE.json", self.doc)
        self.assertIn("T5_ROOT", self.doc)

    def test_v1_launch_forbidden_documented(self):
        self.assertIn("cd thread5 && bun run dev", self.doc)
        self.assertIn("сайт показывает старое", self.doc)

    def test_post_recovery_checklist(self):
        self.assertIn("unittest discover", self.doc)
        self.assertIn("pull --ff-only", self.doc)


class TestSnapshotUntouched(unittest.TestCase):
    """Снимок V1 остаётся нетронутым разделением (архив не изменяем)."""

    def test_snapshot_registry_not_modified_by_migration(self):
        """Копия реестра сделана, оригинал в снимке на месте."""
        self.assertTrue(SNAP_REGISTRY.exists())

    def test_no_marker_or_recovery_inside_snapshot(self):
        snap = ROOT / "thread5"
        self.assertFalse((snap / "RECOVERY.md").exists())
        self.assertFalse((snap / "V2-STATE.json").exists())


if __name__ == "__main__":
    unittest.main()
