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


class TestF2ExpProtocolRenders(unittest.TestCase):
    """F2 (аудит 2026-12-09): протокол EXP-экспериментов (statement/
    variable/control/expectation/criterion) жил только в contract.json —
    0 вхождений в авторские артефакты. Теперь рендерится в T5-NN.md
    (render_slot) и concepts.md — ГАРД по criterion: поле появилось в
    T5-45, у замороженных партий его нет, их артефакты не меняются."""

    _HYP_FULL = {"hypothesis_id": "H-nf-test", "statement": "найденный носитель",
                 "variable": "тип носителя", "control": "T5-44 конструкции",
                 "expectation": "R+ доезжает", "criterion": "≥15 из 21"}

    def test_render_slot_prints_protocol_with_criterion(self):
        from core.batch import render_slot
        slot = {"id": "P25", "code_name": "тест", "genre": "EXP",
                "character_name": "Тест", "claim": "R+",
                "advisory": {"advisory_band": "RPLUS", "score": 81},
                "pos_text": "x", "neg_text": "y"}
        out = "\n".join(render_slot(slot, self._HYP_FULL))
        self.assertIn("EXP-ПРОТОКОЛ «H-nf-test»", out)
        for key in ("утверждение", "переменная", "контроль", "ожидание",
                    "критерий"):
            self.assertIn(f"- {key}:", out)

    def test_render_slot_silent_without_criterion(self):
        """Гипотеза замороженного образца (без criterion) — артефакт не
        меняется ни на один байт."""
        from core.batch import render_slot
        slot = {"id": "P25", "code_name": "тест", "genre": "EXP",
                "character_name": "Тест", "claim": "R+",
                "advisory": {"advisory_band": "RPLUS", "score": 81},
                "pos_text": "x", "neg_text": "y"}
        hyp_old = {"hypothesis_id": "H-old", "statement": "s",
                   "expectation": "e"}
        out = "\n".join(render_slot(slot, hyp_old))
        self.assertNotIn("EXP-ПРОТОКОЛ", out)

    def test_render_concepts_md_protocol_section_guarded(self):
        from core.concepts import render_concepts_md
        contract = {"batch_id": "T5-TEST-F2", "title": "тест", "mode": "CLOCK",
                    "theme": {"name": "тест"}, "target_style": "R+",
                    "concepts": [{
                        "id": "P25", "class": "EXP", "character_id": None,
                        "character_name": "Тест", "situation": "ситуация",
                        "carrier_family": "chain", "beat": "deal",
                        "recipe": {"shot": "D1", "angle": "A1", "framing": None},
                        "palette_id": None, "exp_hypothesis": self._HYP_FULL,
                    }]}
        text = render_concepts_md(contract)
        self.assertIn("## EXP-протоколы", text)
        self.assertIn("### P25 «H-nf-test»", text)
        contract["concepts"][0]["exp_hypothesis"] = {
            "hypothesis_id": "H-old", "expectation": "e"}
        self.assertNotIn("## EXP-протоколы", render_concepts_md(contract))

    def test_frozen_hypotheses_lack_criterion(self):
        """Предпосылка гарда закреплена данными: гипотезы замороженных
        партий не несут criterion. Если появится — verify-only байт-в-байт
        сломается, и это должно быть осознанным решением, не сюрпризом."""
        import json
        for b in ("T5-42-beta", "T5-43"):
            contract = json.loads(
                (ROOT / "batches" / b / "contract.json").read_text(encoding="utf-8"))
            for c in contract["concepts"]:
                h = c.get("exp_hypothesis") or {}
                self.assertNotIn("criterion", h, f"{b}/{c['id']}")


class TestF4WarnBudgetEnforced(unittest.TestCase):
    """F4 (аудит 2026-12-09): WARN_BUDGET=60 существовал как константа и
    печатался, но превышение не порождало ни FAIL, ни отчёта — партия с
    200 WARN прошла бы с печатью «бюджет ≤60». Теперь превышение громко
    репортится в квитанции и gate-report (семантика WARN не меняется —
    перевод в FAIL: решение автора)."""

    _CON = {"batch_id": "T5-TEST-F4", "title": "тест", "mode": "CLOCK",
            "theme": {"name": "тест"}, "core_version": "2.0.0-beta",
            "slots": []}

    def test_over_budget_reported_loudly(self):
        from core.batch import render_batch_md, render_gate_report
        gates = {"fail": [], "warn": ["w"] * 61, "warn_budget": 60,
                 "warn_over_budget": 1, "report": {
                     "distinct_beats": 0, "beat_counts": {},
                     "carrier_families": 0, "carrier_family_counts": {},
                     "distances": [], "angles": [], "framings": [],
                     "cell_counts": {}, "affect_counts": {},
                     "boundary_hits": 0}}
        md = render_batch_md(self._CON, gates)
        self.assertIn("WARN-БЮДЖЕТ ПРЕВЫШЕН — 61 > 60 (перебор 1)", md)
        gr = render_gate_report(self._CON, gates)
        self.assertIn("## WARN-БЮДЖЕТ ПРЕВЫШЕН: 61 > 60", gr)

    def test_under_budget_no_header(self):
        """Партия в бюджете — ни одного нового заголовка (артефакты
        существующих партий, включая замороженные, не меняются)."""
        from core.batch import render_batch_md, render_gate_report
        gates = {"fail": [], "warn": ["w"] * 10, "warn_budget": 60,
                 "report": {"distinct_beats": 0, "beat_counts": {},
                            "carrier_families": 0, "carrier_family_counts": {},
                            "distances": [], "angles": [], "framings": [],
                            "cell_counts": {}, "affect_counts": {},
                            "boundary_hits": 0}}
        self.assertNotIn("ПРЕВЫШЕН", render_batch_md(self._CON, gates))
        self.assertNotIn("ПРЕВЫШЕН", render_gate_report(self._CON, gates))

    def test_build_sets_over_budget_flag(self):
        """build() ставит флаг только при превышении — на живых данных:
        у реальных партий (замороженные валидируются тем же кодом) флага
        нет, значит артефакты не сдвинулись."""
        import json
        from core import characters as cc
        from core import quality as q
        contract = json.loads(
            (ROOT / "batches" / "T5-45" / "contract.json").read_text(encoding="utf-8"))
        projections = json.loads(
            cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        gates = q.lint_gates(contract, cc.load_core(), projections)
        self.assertNotIn("warn_over_budget", gates)
        self.assertLessEqual(len(gates["warn"]), gates["warn_budget"])


class TestF6DeadCodeRemoved(unittest.TestCase):
    """F6 (аудит 2026-12-09): четыре функции без единого вызова (двойной
    скан с учётом атрибутных вызовов) удалены; недостижимый гард advisory
    в render_slot выровнен. cross_batch_window сохранена — задокументиро-
    ванная честная заглушка, судьба — решение автора."""

    def test_dead_functions_gone(self):
        from core import characters as cc
        from core import visual as vv
        self.assertFalse(hasattr(cc, "by_kind"), "cc.by_kind удалён")
        for n in ("grid_cells", "salon_items", "closet_shelves"):
            self.assertFalse(hasattr(vv, n), f"vv.{n} удалён")

    def test_cross_batch_window_kept(self):
        """Задокументированная заглушка не удалялась (решение автора)."""
        from core.concepts import cross_batch_window
        self.assertEqual(cross_batch_window([], []), [])

    def test_render_slot_without_advisory_no_keyerror(self):
        """Недостижимая ветка выровнена: слот без advisory рендерится,
        бэнд честно «—» (раньше — KeyError по прямому доступу)."""
        from core.batch import render_slot
        slot = {"id": "P01", "code_name": "тест", "genre": "VOLT",
                "character_name": "Тест", "claim": "R+",
                "pos_text": "x", "neg_text": "y"}
        out = "\n".join(render_slot(slot))
        self.assertIn("advisory —)", out)

    def test_render_slot_with_advisory_byte_identical(self):
        """Поведение при наличии advisory — прежнее: бэнд и счёт на месте."""
        from core.batch import render_slot
        slot = {"id": "P01", "code_name": "тест", "genre": "VOLT",
                "character_name": "Тест", "claim": "R+",
                "advisory": {"advisory_band": "RPLUS", "score": 81},
                "pos_text": "x", "neg_text": "y"}
        self.assertIn("advisory RPLUS (81))", "\n".join(render_slot(slot)))


class TestF5ProseShareGate(unittest.TestCase):
    """F5 (аудит 2026-12-09): «Бюджет прозы = prose + микропроза
    action/scene ≤ 30% слов — гейт тривиален» (II-04 §F) не существовал в
    коде — перекос «партия-поэма» ловился только поэтикой отдельных юнитов.
    Теперь агрегатная доля считается в prose_gate (WARN с числами)."""

    def _pos(self, prose_units, action_units, extra=None):
        pos = {"quality": ["Extremely detailed"], "subject": ["1girl", "solo"],
               "identity": ["grey eyes", "pale skin"],
               "body": ["adult woman", "slim waist"],
               "wardrobe": ["oversized shirt"], "weave": [],
               "action": action_units, "scene": ["a small kitchen"],
               "camera": ["medium shot"],
               "style": ["stylized 2D anime face"]}
        if prose_units:
            pos["prose"] = prose_units
        if extra:
            pos.update(extra)
        return {"id": "P01", "pos": pos}

    def test_prose_poem_flagged(self):
        from core.prompt import prose_gate
        long_prose = (" ".join(["soft"] * 60))
        problems = prose_gate(self._pos([long_prose],
                                        ["standing by the window"]))
        self.assertTrue(any("доля прозы" in p for p in problems), problems)
        share_line = next(p for p in problems if "доля прозы" in p)
        self.assertRegex(share_line, r"доля прозы \d+/\d+ слов \(\d+%\) > 30%")

    def test_tagged_slot_clean(self):
        """Теговый слот в бюджете — класса 5 нет; все реальные партии
        (T5-45 максимум ~9.9% при калибровке) остаются без новых WARN."""
        import json
        from core.prompt import prose_gate
        self.assertEqual([p for p in prose_gate(
            self._pos([], ["standing by the window, steam climbing"])
        ) if "доля прозы" in p], [])
        contract = json.loads(
            (ROOT / "batches" / "T5-45" / "contract.json").read_text(encoding="utf-8"))
        for s in contract["slots"]:
            self.assertFalse(
                any("доля прозы" in p for p in prose_gate(s)),
                f"{s['id']}: неожиданный перекос прозы")


class TestF7AuthoringCommon(unittest.TestCase):
    """F7 (аудит 2026-12-09, карта F10): общий слой авторинга существовал
    в трёх-четырёх копиях по build-скриптам — policy-критичные
    _floor_hits/_evidence в трёх копиях, багфикс одной молча не доезжал
    до остальных. build_t5_45 переключён на tools/authoring_common.py —
    единственную копию для новых партий. Замороженные build_t5_42/43/44
    НЕ переключены (гард стадии 2). Гард эквивалентности: тела в общем
    модуле == телам в замороженных копиях (AST-дампы, сигнатуры исключены
    — _evidence/cell_fill параметризованы вместо модульных глобалов)."""

    @staticmethod
    def _body_dump(func) -> str:
        import ast
        import inspect
        fn = ast.parse(inspect.getsource(func)).body[0]
        return "\n".join(ast.dump(n) for n in fn.body)

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "tools"))
        import authoring_common
        cls.ac = authoring_common
        def load(alias, fname):
            spec = importlib.util.spec_from_file_location(
                alias, ROOT / "tools" / fname)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
        cls.b43 = load("build_t5_43_night_check", "build_t5_43.py")
        cls.b44 = load("build_t5_44_night_check", "build_t5_44.py")

    def test_bodies_identical_to_frozen_copies(self):
        """Тела дословны, пары соответствуют AST-карте аудита F7:
        cam/oc_identity/_floor_hits/_evidence == копии build_t5_43
        (байт-в-байт ×4/×3/×3/×3), oc_body/_precheck/cell_fill == копии
        build_t5_44 (байт-в-байт ×2; в 43 oc_body несёт EXTRA_CANON —
        намеренное расхождение, снятое в 44/45)."""
        for name in ("cam", "oc_identity", "_floor_hits", "_evidence"):
            self.assertEqual(
                self._body_dump(getattr(self.ac, name)),
                self._body_dump(getattr(self.b43, name)), name)
        for name in ("oc_body", "_precheck", "cell_fill"):
            self.assertEqual(
                self._body_dump(getattr(self.ac, name)),
                self._body_dump(getattr(self.b44, name)), name)

    def test_constants_identical(self):
        self.assertEqual(self.ac.Q, self.b43.Q)
        self.assertEqual(self.ac.STYLE, self.b43.STYLE)

    def test_sid_class_matches_live_contract(self):
        """sid_class(параметризованный) даёт ровно классы живого контракта
        T5-45 при дефолтном составе (P01-P03 OC / P04-P24 MAIN / P25-P33 EXP)."""
        import json
        contract = json.loads(
            (ROOT / "batches" / "T5-45" / "contract.json").read_text(encoding="utf-8"))
        for c in contract["concepts"]:
            self.assertEqual(self.ac.sid_class(c["id"]), c["class"],
                             f"{c['id']}: {self.ac.sid_class(c['id'])} ≠ {c['class']}")

    def test_builder_uses_common_module(self):
        """build_t5_45 импортирует общий модуль — локальных копий больше
        нет (слой авторинга не может снова расползтись)."""
        mod = _load_builder()
        self.assertIs(mod.cam, self.ac.cam)
        self.assertIs(mod._precheck, self.ac._precheck)
        self.assertIs(mod.Q, self.ac.Q)
        self.assertTrue(
            "from authoring_common import" in
            (ROOT / "tools" / "build_t5_45.py").read_text(encoding="utf-8"))


def _standard(main: int, oc: int, exp: int) -> dict:
    """Состав партии для validate_concepts (политика из данных, не константы)."""
    from core import policy as pol
    std = dict(pol.standard())
    std.update({"main": main, "oc_canon": oc, "exp": exp, "total": main + oc + exp})
    return std


if __name__ == "__main__":
    unittest.main()
