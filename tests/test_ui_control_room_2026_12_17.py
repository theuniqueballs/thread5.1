# -*- coding: utf-8 -*-
"""tests/test_ui_control_room_2026_12_17.py — оверлей ревизии прилавка
CONTROL ROOM (директива ILON §5, 2026-12-17).

Проверяет СОСТОЯНИЕ РЕПО (статически, без bun — сетевые/сборочные шаги
дороже их пользы): состав оверлея, семантическую ревизию, сохранность
всех старых функций, идемпотентную машину применения (apply_overlay.py:
маркеры, якоря, must_keep, громкие ошибки), шаг 2.7 в run_ui.sh и
взаимную совместимость с оверлеем R+ LAB (ревизия несёт его маркер —
патч лаборатории после ревизии — no-op).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERLAY = ROOT / "ui-control-room"
REVISED = OVERLAY / "src" / "app" / "page.tsx"
CSS = OVERLAY / "src" / "app" / "control-room.css"
SNAPSHOT_PAGE = ROOT / "thread5" / "src" / "app" / "page.tsx"


class TestControlRoomOverlay(unittest.TestCase):
    """Состав оверлея и статические инварианты ревизии."""

    def test_состав_оверлея(self):
        for p in (OVERLAY / "apply_overlay.py", REVISED, CSS,
                  OVERLAY / "README.md"):
            self.assertTrue(p.exists(), f"нет файла оверлея {p}")

    def test_ревизия_несёт_маркеры(self):
        text = REVISED.read_text(encoding="utf-8")
        self.assertIn("CONTROL_ROOM_OVERLAY", text)
        # ревизия несёт интеграцию R+ LAB — её оверлей на следующих сетапах no-op
        self.assertIn("RPLUS_LAB_OVERLAY", text)

    def test_семантическая_структура(self):
        """§5: семантическая новая структура — лендмарки и роли."""
        text = REVISED.read_text(encoding="utf-8")
        self.assertIn('id="t5-main"', text)                    # main-якорь
        self.assertIn('className="t5-skip"', text)             # skip-link
        self.assertIn('href="#t5-main"', text)
        self.assertIn('<main', text)
        self.assertIn("<header", text)
        self.assertIn("<footer", text)
        self.assertIn('<nav aria-label="Разделы"', text)
        # section per таб (9 разделов)
        for label in ("Инбокс", "Память", "Оракул", "Кузница FORGE",
                      "Квиз", "СОК", "Лаборатория калибровки R+"):
            self.assertIn(f'aria-label="{label}"', text, f"нет section {label}")
        # полка — список карточек, загрузка — роль
        self.assertIn('<ul role="list"', text)
        self.assertIn('role="status"', text)
        self.assertIn('aria-live="polite"', text)
        self.assertIn('aria-busy="true"', text)

    def test_эргономика_ревизии(self):
        """§5: эргономика — «/» в поиск, ScrollTop, aria-keyshortcuts."""
        text = REVISED.read_text(encoding="utf-8")
        self.assertIn("searchRef", text)                       # фокус поиска по «/»
        self.assertIn("e.key !== '/'", text)
        self.assertIn("function ScrollTop", text)
        self.assertIn('aria-label="Наверх"', text)
        self.assertIn("aria-keyshortcuts", text)

    def test_все_старые_функции_сохранены(self):
        """§5: сохранение всех старых функций — все 9 табов, роутинг, juice."""
        text = REVISED.read_text(encoding="utf-8")
        # табы: 8 базовых + R+ ЛАБ
        for tid in ("'batches'", "'special'", "'inbox'", "'docs'",
                    "'oracle'", "'forge'", "'quiz'", "'sok'", "'rplus'"):
            self.assertIn(tid, text, f"потерян таб {tid}")
        # компоненты прилавка
        for comp in ("<BatchView", "<CommandPalette", "<ForgeView",
                     "<InboxView", "<OraclePanel", "<QuizView", "<SokView",
                     "<RplusView", "<T5Markdown"):
            self.assertIn(comp, text, f"потерян компонент {comp}")
        # juice + festive
        for juice in ("useKonami", "startDisco", "burstConfetti", "fartAt",
                      "LongPressable", "SoundToggle", "FartBadge", "GoldenThread",
                      "Garland", "MiniTree"):
            self.assertIn(juice, text, f"потерян juice {juice}")
        # hotkeys прежние: 1–9, Esc, [ ], палитра
        self.assertIn("/^[1-9]$/", text)
        self.assertIn("Escape", text)
        self.assertIn("'[' || e.key === ']'", text)
        # hash-роутинг прежний
        self.assertIn("parseHash()", text)
        self.assertIn("syncHash", text)
        self.assertIn("pushState", text)

    def test_css_ревизии_красота_и_доступность(self):
        css = CSS.read_text(encoding="utf-8")
        self.assertIn(".t5-skip", css)                          # skip-link
        self.assertIn(".t5-tab-underline", css)                 # подчёркивание таба
        self.assertIn("prefers-reduced-motion", css)            # reduced motion
        self.assertIn("@media print", css)                      # печать
        self.assertIn("focus-visible", css)

    def test_run_ui_шаг_27(self):
        """run_ui.sh вызывает оверлей после SFW-шага, до моста V2."""
        sh = (ROOT / "tools" / "run_ui.sh").read_text(encoding="utf-8")
        self.assertIn("2.7 CONTROL ROOM REVISION", sh)
        self.assertIn("ui-control-room/apply_overlay.py", sh)
        # порядок: SFW (2.6) → CONTROL ROOM (2.7) → мост (3); ищем ВЫЗОВЫ,
        # не упоминания в шапке-комментарии
        sfw_call = 'python3 "$ROOT/tools/overlay_sfw_rating.py"'
        cr_call = 'python3 "$ROOT/ui-control-room/apply_overlay.py"'
        bridge_loop = 'for BATCH in "${BATCHES[@]}"'
        self.assertLess(sh.index(sfw_call), sh.index(cr_call))
        self.assertLess(sh.index(cr_call), sh.index(bridge_loop))

    def test_снимок_не_изменён(self):
        """thread5/ READ ONLY: ревизия не трогает снимок (страница та же)."""
        snap = SNAPSHOT_PAGE.read_text(encoding="utf-8")
        self.assertNotIn("CONTROL_ROOM_OVERLAY", snap)
        self.assertNotIn("t5-skip", snap)


class TestControlRoomApply(unittest.TestCase):
    """Машина применения: идемпотентность, маркеры, громкие ошибки."""

    def _prj(self, app: Path) -> None:
        app.mkdir(parents=True, exist_ok=True)
        (app / "src" / "app").mkdir(parents=True, exist_ok=True)

    def test_применение_и_идемпотентность(self):
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "runtime-app"
            self._prj(app)
            # стартовая страница = свежий снимок (как при пересоздании копии)
            shutil.copy2(SNAPSHOT_PAGE, app / "src" / "app" / "page.tsx")
            env = dict(PYTHONPATH=str(ROOT))
            run = lambda: subprocess.run(
                [sys.executable, str(OVERLAY / "apply_overlay.py"),
                 "--app", str(app), "--root", str(ROOT)],
                capture_output=True, text=True, env=env, cwd=str(ROOT))
            r1 = run()
            self.assertEqual(r1.returncode, 0, r1.stderr)
            self.assertIn("ревизия CONTROL ROOM применена", r1.stdout)
            page1 = (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8")
            css1 = (app / "src" / "app" / "control-room.css").read_text(encoding="utf-8")
            # повторное применение — no-op, файлы байт-в-байт
            r2 = run()
            self.assertEqual(r2.returncode, 0, r2.stderr)
            self.assertIn("маркер CONTROL_ROOM_OVERLAY уже стоит", r2.stdout)
            self.assertEqual(page1,
                             (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8"))
            self.assertEqual(css1,
                             (app / "src" / "app" / "control-room.css").read_text(encoding="utf-8"))

    def test_rplus_патч_молчит_на_ревизии(self):
        """Патч R+ LAB поверх ревизии — no-op (маркер лаборатории сохранён)."""
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "runtime-app"
            self._prj(app)
            shutil.copy2(SNAPSHOT_PAGE, app / "src" / "app" / "page.tsx")
            # сначала R+ LAB (как в run_ui.sh), затем ревизия
            subprocess.run([sys.executable,
                            str(ROOT / "ui-rplus-lab" / "apply_overlay.py"),
                            "--app", str(app), "--root", str(ROOT)],
                           capture_output=True, text=True, env=dict(PYTHONPATH=str(ROOT)),
                           cwd=str(ROOT), check=True)
            before = (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8")
            self.assertIn("RPLUS_LAB_OVERLAY", before)
            r = subprocess.run([sys.executable, str(OVERLAY / "apply_overlay.py"),
                               "--app", str(app), "--root", str(ROOT)],
                              capture_output=True, text=True,
                              env=dict(PYTHONPATH=str(ROOT)), cwd=str(ROOT))
            self.assertEqual(r.returncode, 0, r.stderr)
            after = (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8")
            self.assertIn("CONTROL_ROOM_OVERLAY", after)
            # и повторный rplus-патч поверх ревизии — no-op
            r2 = subprocess.run([sys.executable,
                                 str(ROOT / "ui-rplus-lab" / "apply_overlay.py"),
                                 "--app", str(app), "--root", str(ROOT)],
                                capture_output=True, text=True,
                                env=dict(PYTHONPATH=str(ROOT)), cwd=str(ROOT))
            self.assertEqual(r2.returncode, 0, r2.stderr)
            self.assertIn("маркер оверлея уже стоит", r2.stdout)
            self.assertEqual(after,
                             (app / "src" / "app" / "page.tsx").read_text(encoding="utf-8"))

    def test_нет_страницы_громкая_ошибка(self):
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "runtime-app"
            self._prj(app)  # page.tsx отсутствует
            r = subprocess.run([sys.executable, str(OVERLAY / "apply_overlay.py"),
                                "--app", str(app), "--root", str(ROOT)],
                               capture_output=True, text=True,
                               env=dict(PYTHONPATH=str(ROOT)), cwd=str(ROOT))
            self.assertEqual(r.returncode, 1)
            self.assertIn("нет", r.stdout)

    def test_неизвестная_версия_страницы_громкая_ошибка(self):
        with tempfile.TemporaryDirectory() as td:
            app = Path(td) / "runtime-app"
            self._prj(app)
            (app / "src" / "app" / "page.tsx").write_text(
                "export default function Unknown() { return null; }",
                encoding="utf-8")
            r = subprocess.run([sys.executable, str(OVERLAY / "apply_overlay.py"),
                                "--app", str(app), "--root", str(ROOT)],
                               capture_output=True, text=True,
                               env=dict(PYTHONPATH=str(ROOT)), cwd=str(ROOT))
            self.assertEqual(r.returncode, 1)
            self.assertIn("PAGE-REPLACE FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main()
