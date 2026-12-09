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


def _concept(cid: str, cls: str = "MAIN", **extra) -> dict:
    """Валидная концепция-минимум для validate_concepts (ситуация ≥20 знаков,
    бит из пула)."""
    from core.quality import BEAT_POOL
    base = {"id": cid, "class": cls, "beat": BEAT_POOL[0],
            "situation": "она вынимает простыню из барабана и держит узел",
            "carrier_family": "chain", "recipe": {}, "character_id": None,
            "character_name": "тест"}
    base.update(extra)
    return base


class TestF3IncompleteHypothesisGated(unittest.TestCase):
    """F3 (аудит 2026-12-09): гейты существования пропускали
    недоукомплектованную exp_hypothesis ({"statement": ...} проходил
    validate_concepts), а t5.py lab падал на ней KeyError. Теперь:
    структурный гейт громко FAIL'ит с именем поля, шаблон вердиктов
    не падает (get-дефолты), advisory-колонка считается машиной."""

    def test_validate_concepts_catches_missing_fields(self):
        from core.concepts import validate_concepts
        bad = _concept("P25", "EXP",
                       exp_hypothesis={"statement": "тест без обязательных полей"})
        problems = validate_concepts([bad], _standard(0, 0, 1))
        joined = "; ".join(problems)
        self.assertIn("hypothesis_id", joined)
        self.assertIn("expectation", joined)

    def test_validate_concepts_catches_non_dict(self):
        from core.concepts import validate_concepts
        bad = _concept("P25", "EXP", exp_hypothesis="строка вместо словаря")
        problems = validate_concepts([bad], _standard(0, 0, 1))
        joined = "; ".join(problems)
        self.assertIn("не словарь", joined)

    def test_validate_concepts_accepts_full_hypothesis(self):
        from core.concepts import validate_concepts
        good = _concept("P25", "EXP", exp_hypothesis={
            "hypothesis_id": "H-x", "statement": "s", "variable": "v",
            "control": "c", "expectation": "e", "criterion": "cr"})
        self.assertEqual(validate_concepts([good], _standard(0, 0, 1)), [])

    def test_verdict_template_no_keyerror_and_live_advisory(self):
        """Шаблон вердиктов на недоукомплектованной гипотезе не падает
        (дефолты «—»), advisory-колонка несёт бэнд и счёт машины."""
        import json
        import shutil
        import tempfile
        from core import lab
        contract = {
            "batch_id": "T5-TEST-F3",
            "slots": [{
                "id": "P01", "character_id": "x", "character_name": "Тест",
                "claim": "R+",
                "pos": {"quality": ["Extremely detailed"], "subject": ["1girl", "solo"],
                        "identity": ["grey eyes"], "body": ["adult woman"],
                        "wardrobe": ["oversized shirt"], "weave": [],
                        "action": ["standing by the window"], "scene": ["morning kitchen"],
                        "camera": ["medium shot"], "style": ["stylized 2D anime face"]},
                "neg": {}, "claimed_subjects": [],
            }],
            "concepts": [{"id": "P01", "class": "EXP",
                          "exp_hypothesis": {"statement": "недоукомплектованная"}}],
        }
        tmp = Path(tempfile.mkdtemp())
        old_batches = lab.BATCHES
        lab.BATCHES = tmp
        try:
            (tmp / "T5-TEST-F3").mkdir()
            (tmp / "T5-TEST-F3" / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False), encoding="utf-8")
            text = lab.verdict_template("T5-TEST-F3")  # раньше — KeyError
        finally:
            lab.BATCHES = old_batches
            shutil.rmtree(tmp, ignore_errors=True)
        self.assertIn("| P01 | Тест | R+ |", text)
        # дефолты гипотезы без обязательных полей: строка статуса с «—», не KeyError
        self.assertRegex(text, r"\| — \| — \|  \| open \|")
        # advisory-колонка: бэнд (счёт), не жёсткий «—»
        import re
        m = re.search(r"\| P01 \| Тест \| R\+ \| (\w+ \(\d+\)) \|", text)
        self.assertIsNotNone(m, f"advisory-колонка не считается: {text!r}")


def _standard(main: int, oc: int, exp: int) -> dict:
    """Состав партии для validate_concepts (политика из данных, не константы)."""
    from core import policy as pol
    std = dict(pol.standard())
    std.update({"main": main, "oc_canon": oc, "exp": exp, "total": main + oc + exp})
    return std


if __name__ == "__main__":
    unittest.main()
