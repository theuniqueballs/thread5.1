"""tests/test_night_fixes_2026_12_09.py — регрессионные тесты ночной смены
2026-12-09, СТАДИЯ 2/3 ENGINEERING & FIXES.

Каждый класс = один исправленный дефект из аудита
ops/night-shift/audits/2026-12-09-v2-deep-audit.md (F1–F8, карта работ
стадии 2). Гард стадии: контракт T5-45 на диске НЕ пересобирается без
подтверждения автора (смена заявленного sha d4c4de1d2a69ddca) — тесты
проверяют ПОВЕДЕНИЕ билдера в памяти, не файл партии.
"""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def _load_builder():
    """build_t5_45 как модуль: main() под гардом __main__ не выполняется,
    но модульный уровень строит все 33 слота в памяти (asserts состава,
    палитр и поз отрабатывают при импорте)."""
    sys.path.insert(0, str(ROOT / "tools"))
    spec = importlib.util.spec_from_file_location(
        "build_t5_45_night_check", ROOT / "tools" / "build_t5_45.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestF1DeadFieldsNotCopied(unittest.TestCase):
    """F1 (аудит 2026-12-09): мёртвые поля контракта channel/concept_ref/
    concepts[].action — читателей 0, помечены BLOCKED решением автора
    (схемы, коммит bf88ea2) — НЕ копируются в новые партии. Билдер
    T5-45 больше не эмиттирует их; контракт на диске не тронут (история,
    не пересобирается без автора — BLOCKED #4 очереди)."""

    @classmethod
    def setUpClass(cls):
        cls.mod = _load_builder()

    def test_builder_emits_no_channel_or_concept_ref(self):
        self.assertEqual(len(self.mod.slots), 33)
        for sl in self.mod.slots:
            self.assertNotIn("channel", sl, f"{sl['id']}: мёртвое поле channel")
            self.assertNotIn("concept_ref", sl,
                             f"{sl['id']}: мёртвое поле concept_ref")

    def test_builder_emits_no_concept_action(self):
        self.assertEqual(len(self.mod.concepts), 33)
        for rec in self.mod.concepts:
            self.assertNotIn("action", rec,
                             f"{rec['id']}: мёртвое поле concepts[].action")

    def test_authoring_action_strings_preserved(self):
        """Решение автора по BLOCKED #4 не принято — авторские строки
        action= в вызовах slot() сохранены (если автор выберет «подключить
        потребителя», эмиттер возвращается одной строкой без потери
        данных). Проверка: параметр action живёт в сигнатуре slot()."""
        import inspect
        sig = inspect.signature(self.mod.slot)
        self.assertIn("action", sig.parameters)


if __name__ == "__main__":
    unittest.main()
