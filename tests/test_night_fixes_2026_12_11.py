"""tests/test_night_fixes_2026_12_11.py — регрессионные тесты ночной смены
2026-12-11, СТАДИЯ 2/3 ENGINEERING & FIXES.

Каждый класс = один исправленный дефект из аудита
ops/night-shift/audits/2026-12-11-v2-deep-audit.md (карта работ стадии 2:
машинные F1/F2/F7/F8; F3–F6/F9 — BLOCKED, решение автора, не
импровизируется). Гард стадии: замороженные партии (T5-42-beta, T5-43) —
verify-only байт-в-байт; все фиксы меняют только post-LAW путь или
доказанно дефектное поведение, legacy-вызовы не тронуты.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

# demo D1 аудита 2026-12-11: non-evidence фраза в поле scene, заявка R+ —
# «…demands covered nipples stay hidden…» (словарная фраза rplus_hard,
# тейпа/handbra/стрэпов в слоте нет)
D1_SCENE = "the corset demands covered nipples stay hidden under lacework"
D1_POS = {"scene": [D1_SCENE], "wardrobe": ["corset dress, closed front"]}


class TestF1LawEpochConsistency(unittest.TestCase):
    """F1 (аудит 2026-12-11, высокий): один слот — разные профили закона.

    Эпоха контракта доезжала только до advisory: LAW2, рейтинговая таблица
    и вердикт-шаблон звали law_floor_hits/analyze с дефолтом legacy —
    post-LAW слот внутри одного вердикта проверялся двумя профилями
    (demo D1: строка таблицы «пол R+ 81» от non-evidence фразы при
    advisory SFW, LAW2 молчит, LAW4 падает). Фикс: law_report вычисляет
    эпоху один раз и пробрасывает во все проверки; rating_table и
    verdict_template читают маркер контракта. Дефолт False = legacy-путь
    без изменений (замороженные байт-в-байт).
    """

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer, law_floor_hits
        cls.sa = SignalAnalyzer()
        cls.law_floor_hits = staticmethod(law_floor_hits)

    def _slot(self, advisory: dict | None = None) -> dict:
        slot = {"id": "P01", "claim": "R+", "pos": dict(D1_POS)}
        if advisory is not None:
            slot["advisory"] = advisory
        return slot

    def test_demo_d1_floors_split_by_epoch(self):
        """Доказательство аудита: non-evidence фраза в scene даёт «пол R+ 81»
        на legacy-пути и пустой список post-LAW (один и тот же слот)."""
        legacy = self.law_floor_hits(D1_POS)
        self.assertEqual(legacy, ["пол R+ 81 (handbra/hard-таблица)"])
        self.assertEqual(self.law_floor_hits(D1_POS, post_law=True), [])

    def test_law2_flags_consistent_with_law4_post_law(self):
        """Post-LAW: LAW2 больше не молчит по «механизму» от non-evidence
        фразы — пол не сработал, слот флагается rplusEvidence согласованно
        с LAW4 (claimAdvisory), а не самопротиворечивый вердикт."""
        from core.law import check_rplus_evidence
        advisory = self.sa.analyze(D1_POS, post_law=True)  # SFW-класс
        self.assertNotEqual(advisory["advisory_band"], "RPLUS")
        post = check_rplus_evidence([self._slot()], post_law=True)
        self.assertTrue(any("rplusEvidence" in p for p in post),
                        f"LAW2 молчит post-LAW: {post}")
        legacy = check_rplus_evidence([self._slot()])
        self.assertEqual(legacy, [],
                         "legacy-путь изменился: пол 81 признавался механизмом")

    def test_law_report_propagates_epoch_once(self):
        """law_report читает маркер контракта один раз: post-LAW вердикт
        содержит и LAW2 (механизм не опознан), и LAW4 (advisory ниже
        заявки); legacy-контракт с теми же слотами — LAW2 молчит."""
        from core.law import law_report
        advisory = self.sa.analyze(D1_POS, post_law=True)
        post_contract = {"law_epoch": "LAW-1",
                         "slots": [self._slot(advisory=advisory)]}
        rep = law_report(post_contract)
        tags = {tag for tag, _ in rep["problems"]}
        self.assertIn("LAW2", tags, f"LAW2 молчит: {rep['problems']}")
        self.assertIn("LAW4", tags)
        legacy_contract = {"slots": [self._slot(advisory=None)]}
        rep_legacy = law_report(legacy_contract)
        self.assertNotIn("LAW2", {tag for tag, _ in rep_legacy["problems"]})

    def test_rating_table_evidence_matches_epoch(self):
        """Evidence-колонка таблицы согласована с advisory одной строки:
        post-LAW — floors не цитируют «пол R+ 81» от non-evidence фразы;
        legacy-путь — цитирует (поведение до-LAW партий прежнее)."""
        from core.law import rating_table

        def _contract(epoch: str | None) -> dict:
            slot = self._slot(advisory=None)
            contract = {
                "batch_id": "T5-TEST-EPOCH",
                "authoring_status": "DRAFT",
                "law_epoch": epoch,
                "concepts": [{"id": "P01", "class": "MAIN"}],
                "slots": [slot],
            }
            return contract

        post_row = [l for l in rating_table(_contract("LAW-1"),
                                            post_law=True).splitlines()
                    if l.startswith("| P01 ")]
        self.assertEqual(len(post_row), 1)
        self.assertNotIn("пол R+ 81", post_row[0],
                         "evidence от non-evidence фразы в post-LAW таблице")
        self.assertIn("| — |", post_row[0])
        legacy_row = [l for l in rating_table(_contract(None)).splitlines()
                      if l.startswith("| P01 ")]
        self.assertEqual(len(legacy_row), 1)
        self.assertIn("пол R+ 81 (handbra/hard-таблица)", legacy_row[0])

    def test_verdict_template_epoch_post_law(self):
        """Вердикт-шаблон post-LAW контракта считает advisory-колонку в
        эпохе контракта (не дефолт legacy)."""
        from core import lab
        contract = {
            "batch_id": "T5-TEST-EPOCH",
            "law_epoch": "LAW-1",
            "slots": [{"id": "P01", "character_id": "x",
                       "character_name": "Тест", "claim": "R+",
                       "pos": dict(D1_POS),
                       "neg": {}, "claimed_subjects": []}],
            "concepts": [],
        }
        tmp = Path(tempfile.mkdtemp())
        old_batches = lab.BATCHES
        lab.BATCHES = tmp
        try:
            (tmp / "T5-TEST-EPOCH").mkdir()
            (tmp / "T5-TEST-EPOCH" / "contract.json").write_text(
                json.dumps(contract, ensure_ascii=False), encoding="utf-8")
            text = lab.verdict_template("T5-TEST-EPOCH")
        finally:
            lab.BATCHES = old_batches
            shutil.rmtree(tmp, ignore_errors=True)
        m = re.search(r"\| P01 \| Тест \| R\+ \| (\w+) \((\d+)\) \|", text)
        self.assertIsNotNone(m, f"advisory-колонка пуста: {text!r}")
        want = self.sa.analyze(D1_POS, post_law=True)
        self.assertEqual((m.group(1), int(m.group(2))),
                         (want["advisory_band"], want["score"]),
                         "шаблон считает чужой профиль (дефолт legacy)")

    def test_legacy_equivalence_real_party(self):
        """До-LAW партия (T5-46, маркера нет): analyze(pos, post_law=False)
        == analyze(pos) на всех 33 слотах — фиксы не меняют legacy-путь;
        шаблон/таблица этих партий байт-в-байт."""
        contract = json.loads(
            (ROOT / "batches" / "T5-46" / "contract.json").read_text(
                encoding="utf-8"))
        for s in contract["slots"]:
            self.assertEqual(self.sa.analyze(s["pos"]),
                             self.sa.analyze(s["pos"], post_law=False),
                             f"{s['id']}: legacy-путь изменился")


class TestF2ProfileIdPropagation(unittest.TestCase):
    """F2 (аудит 2026-12-11, высокий): law_epoch — булев маркер без версии.

    Маркер читался только как bool(contract.get("law_epoch")); профиль не
    атрибутировался ни в advisory, ни в вердиктах, ни в receipt —
    исторические advisory нельзя привязать к профилю, калибровка (аддендум
    В4) теряла происхождение. Фикс: реестр law_profiles в signals.json
    (additive — отсутствие ключа = старое поведение), resolve_law_profile()
    (неизвестный id — громкий ValueError), analyze несёт «profile»,
    gate-report печатает профиль. Дефолт любого пути — legacy: до-LAW
    партии (включая замороженные) байт-в-байт.
    """

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer, resolve_law_profile
        cls.sa = SignalAnalyzer()
        cls.resolve = staticmethod(resolve_law_profile)
        cls.spec = json.loads(
            (ROOT / "data" / "signals.json").read_text(encoding="utf-8"))

    # -- данные: реестр в signals.json
    def test_registry_in_data_additive(self):
        reg = self.spec["law_profiles"]
        self.assertEqual(reg["legacy"]["post_law"], False)
        self.assertEqual(reg["LAW-1"]["post_law"], True)
        # additive-контракт: прежние ключи данных на месте
        for key in ("bands", "dictionaries", "law_floors", "law_non_evidence",
                    "x_override"):
            self.assertIn(key, self.spec)

    # -- разрешение маркера
    def test_resolve_no_marker(self):
        self.assertEqual(self.resolve(None), (None, False))
        self.assertEqual(self.resolve(""), (None, False))
        self.assertEqual(self.resolve(False), (None, False))

    def test_resolve_bool_marker_maps_to_LAW1(self):
        """Булев маркер (историческая форма) → пост-LAW профиль LAW-1."""
        self.assertEqual(self.resolve(True), ("LAW-1", True))

    def test_resolve_string_id(self):
        self.assertEqual(self.resolve("LAW-1"), ("LAW-1", True))
        self.assertEqual(self.resolve("legacy"), ("legacy", False))

    def test_resolve_unknown_id_loud_valueerror(self):
        with self.assertRaises(ValueError):
            self.resolve("post-law-2026-12-10")  # пример-строка из старых док
        with self.assertRaises(ValueError):
            # LAW-2 объявлен директивой автора 2026-12-11 (калибровка
            # 250 сценариев) — гард переключён на следующий незаявленный id;
            # семантика гарда не изменилась: неизвестный id — ValueError
            self.resolve("LAW-3")

    def test_resolve_registry_absent_bool_behavior(self):
        """Реестра в данных нет → текущее булево поведение, атрибуции нет
        (additive-контракт данных; tempfile вместо signals.json)."""
        import tempfile
        from unittest.mock import patch
        from core import quality
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "signals.json"
            fake.write_text(json.dumps({"law_non_evidence": []}),
                            encoding="utf-8")
            with patch.object(quality, "SIGNALS_FILE", fake):
                self.assertEqual(self.resolve(True), (None, True))
                self.assertEqual(self.resolve("X"), (None, True))
                self.assertEqual(self.resolve(None), (None, False))

    # -- атрибуция advisory
    def test_analyze_carries_profile(self):
        pos = dict(D1_POS)
        r1 = self.sa.analyze(pos, profile="LAW-1")
        self.assertEqual(r1["profile"], "LAW-1")
        post = self.sa.analyze(pos, post_law=True)
        self.assertEqual((r1["score"], r1["advisory_band"]),
                         (post["score"], post["advisory_band"]),
                         "семантика профиля LAW-1 ≠ булеву post_law=True")
        r2 = self.sa.analyze(pos, profile="legacy")
        self.assertEqual(r2["profile"], "legacy")
        self.assertEqual((r2["score"], r2["advisory_band"]),
                         (self.sa.analyze(pos)["score"],
                          self.sa.analyze(pos)["advisory_band"]))

    def test_analyze_legacy_has_no_profile_key(self):
        """Булев путь результатов не атрибутирует: словарь advisory
        legacy-вызовов байт-в-байт (замороженные sha256 не меняются)."""
        pos = dict(D1_POS)
        self.assertNotIn("profile", self.sa.analyze(pos))
        self.assertNotIn("profile", self.sa.analyze(pos, post_law=True))

    def test_analyze_unknown_profile_loud_valueerror(self):
        with self.assertRaises(ValueError):
            self.sa.analyze(dict(D1_POS), profile="no-such-profile")

    # -- вердикт и gate-report печатают профиль
    def test_law_report_carries_profile(self):
        from core.law import law_report
        advisory = self.sa.analyze(D1_POS, post_law=True)
        contract = {"law_epoch": "LAW-1",
                    "slots": [{"id": "P01", "claim": "R+", "pos": dict(D1_POS),
                               "advisory": advisory}]}
        rep = law_report(contract)
        self.assertEqual(rep["profile"], "LAW-1")
        legacy_rep = law_report({"slots": [
            {"id": "P01", "claim": "R+", "pos": dict(D1_POS)}]})
        self.assertIsNone(legacy_rep["profile"])

    def test_gate_report_prints_profile(self):
        from core.batch import render_gate_report
        from core.law import law_report
        advisory = self.sa.analyze(D1_POS, post_law=True)
        con = {"batch_id": "T5-TEST-EPOCH", "law_epoch": "LAW-1",
               "slots": [{"id": "P01", "claim": "R+", "pos": dict(D1_POS),
                          "advisory": advisory}]}
        gates = {"fail": [], "warn": [], "warn_budget": 60,
                 "law": law_report(con),
                 "report": {"distinct_beats": 0, "beat_counts": {},
                            "carrier_families": 0, "carrier_family_counts": {},
                            "distances": [], "angles": [], "framings": [],
                            "cell_counts": {}, "affect_counts": {},
                            "boundary_hits": {}}}
        text = render_gate_report(con, gates)
        self.assertIn("профиль закона: LAW-1", text)

    # -- гард сигнатур (R1 аудита: обёртки замороженных билдеров)
    def test_signature_guard_frozen_builders(self):
        """Сигнатуры, на которых стоят замороженные билдеры и авторский
        слой (analyze(pos), analyze(pos, post_law=...), law_floor_hits(pos),
        law_floor_hits(pos, post_law=...)) — параметры и дефолты на месте.
        LAW-2 (директива 2026-12-11): profile-параметр добавлен с дефолтом
        None — все исторические вызовы без профиля работают без
        изменений (обратно совместимое расширение, не смена контракта)."""
        import inspect
        from core.quality import law_floor_hits
        a_params = inspect.signature(self.sa.analyze).parameters
        self.assertEqual(list(a_params), ["pos", "post_law", "profile"])
        self.assertIs(a_params["post_law"].default, False)
        self.assertIs(a_params["profile"].default, None)
        f_params = inspect.signature(law_floor_hits).parameters
        self.assertEqual(list(f_params), ["pos", "post_law", "profile"])
        self.assertIs(f_params["post_law"].default, False)
        self.assertIs(f_params["profile"].default, None)
        from core.law import check_rplus_evidence, check_claim_advisory
        self.assertIs(
            inspect.signature(check_rplus_evidence).parameters["post_law"].default,
            False)
        self.assertIs(
            inspect.signature(check_claim_advisory).parameters["post_law"].default,
            False)
        self.assertIs(
            inspect.signature(check_rplus_evidence).parameters["profile"].default,
            None)
        self.assertIs(
            inspect.signature(check_claim_advisory).parameters["profile"].default,
            None)


class TestF7ClaimedWordBoundary(unittest.TestCase):
    """F7 (аудит 2026-12-11, средний): claimed_subjects снимает чужой гард
    по substring в обе стороны.

    assemble_neg гасил гард, если claimed-токен и юнит совпадали как
    подстроки В ЛЮБУЮ сторону: claimed «clamp» или «lampshade» молча
    снимал гард «lamp» базы-43 (demo D5); claimed вида «young-looking
    uniform» снял бы анти-юнинг гард «young girl». Конфликтный класс уже
    чинился по границе слова в LAW3 (F5 аудита 2026-12-10).

    Фикс параметризован (аудит §5, риск R3): пред-дифф-проверка показала,
    что на замороженной T5-42-beta substring-подавление несёт полезную
    работу (P11 «charm» ↔ «bell-charms» — множественное число, P13
    «keychain» ↔ «key») — чистая граница слова ломает verify-only
    байт-в-байт. Поэтому: пост-LAW партии собирают NEG по границе слова
    (batch.build передаёт пост-LAW семантику профиля), legacy-путь —
    исторический substring без изменений.
    """

    @classmethod
    def setUpClass(cls):
        from core import prompt as pp
        cls.pp = pp

    def _neg(self, claimed, word_boundary=True, units=("lamp",)):
        return self.pp.assemble_neg(
            {"base_units": list(units), "thematic_guards": []},
            claimed_subjects=claimed, word_boundary=word_boundary)

    # -- пост-LAW стандарт (word_boundary=True)
    def test_post_law_clamp_does_not_remove_lamp_guard(self):
        """Доказательство аудита D5: сюжетный предмет «clamp» — не заявка
        «lamp»; гард остаётся в NEG пост-LAW партии."""
        self.assertIn("lamp", self._neg(["clamp"]))

    def test_post_law_lampshade_does_not_remove_lamp_guard(self):
        """Вторая сторона demo D5: «lampshade» содержит «lamp» как
        подстроку — гард всё равно остаётся (граница слова)."""
        self.assertIn("lamp", self._neg(["lampshade"]))

    def test_post_law_young_looking_claim_keeps_young_guard(self):
        """Опасный класс из аудита: claimed «young-looking uniform» больше
        НЕ снимает анти-юнинг гард «young girl» базы-43."""
        out = self._neg(["young-looking uniform"], units=("young girl",))
        self.assertIn("young girl", out)

    def test_post_law_exact_claim_removes_guard(self):
        """Легальное снятие на границе слова: точная заявка «lamp»
        убирает гард."""
        self.assertEqual(self._neg(["lamp"]), "")

    def test_post_law_unit_word_inside_phrase_claim_removes_guard(self):
        """Обратное направление границы слова: заявка-фраза «hanging oil
        lamp» называет лампу носителем — гард снимается."""
        self.assertEqual(self._neg(["hanging oil lamp"]), "")

    def test_post_law_hyphenated_claim_removes_guard(self):
        """Граница слова через дефис: «candle-stub» называет свечу —
        гард «candle» снимается (семантика \\b…\\b)."""
        self.assertEqual(self._neg(["candle-stub"], units=("candle",)), "")

    # -- legacy-путь (дефолт False): поведение замороженных байт-в-байт
    def test_legacy_substring_suppression_preserved(self):
        """Замороженные P11/P13 держатся на substring-подавлении: юнит
        «keychain» снимается claimed «key», «charm» — «bell-charms»;
        demo-дефект D5 на legacy-пути сохранён сознательно (историческая
        сборка, verify-only байт-в-байт)."""
        self.assertEqual(
            self.pp.assemble_neg({"base_units": ["keychain"],
                                  "thematic_guards": []},
                                 claimed_subjects=["key"]), "")
        self.assertEqual(
            self.pp.assemble_neg({"base_units": ["charm"],
                                  "thematic_guards": []},
                                 claimed_subjects=["bell-charms"]), "")
        self.assertEqual(self._neg(["clamp"], word_boundary=False), "")

    def test_legacy_exact_claim_removes_guard(self):
        """Легальное снятие работает и на legacy-пути."""
        self.assertEqual(self._neg(["lamp"], word_boundary=False), "")

    def test_empty_claimed_keeps_all_guards(self):
        """Без заявок — все гарды активны (оба пути)."""
        for wb in (False, True):
            out = self.pp.assemble_neg(
                {"base_units": ["lamp", "candle", "young girl"],
                 "thematic_guards": []}, word_boundary=wb)
            for guard in ("lamp", "candle", "young girl"):
                self.assertIn(guard, out)

    # -- живые данные: сборка НЕ изменилась ни на одном слоте
    def _old_neg(self, slot_neg, claimed_subjects):
        """Точная репликация старой логики (substring в обе стороны) —
        эталон эквивалентности legacy-сборки живых слотов."""
        neg = self.pp._neg_base()
        claimed = {c.lower().strip() for c in (claimed_subjects or []) if c}
        selected = list(slot_neg.get("base_units") or [])
        if not selected:
            selected = [b["signal"] for b in neg["base_units"]]
        units = []
        for u in selected:
            if not any(b["signal"] == u for b in neg["base_units"]):
                continue
            if any(u.lower() in c or c in u.lower() for c in claimed):
                continue
            units.append(u)
        groups = [units,
                  [g for g in (slot_neg.get("thematic_guards") or []) if g],
                  [g for g in (slot_neg.get("extra") or []) if g]]
        lines = [", ".join(g) for g in groups if g]
        return "\n".join(lines[:self.pp.NEG_LINES_MAX])

    def test_live_party_neg_unchanged(self):
        """Все 5 живых партий: legacy-сборка (дефолт) совпадает со старой
        логикой substring на каждом слоте (включая случай пустых
        base_units = вся база-43, пропущенный первой R3-проверкой —
        он и нашёл T5-42-beta P11/P13)."""
        for bid in ("T5-42-beta", "T5-43", "T5-44", "T5-45", "T5-46"):
            contract = json.loads(
                (ROOT / "batches" / bid / "contract.json").read_text(
                    encoding="utf-8"))
            for s in contract["slots"]:
                rebuilt = self.pp.assemble_neg(
                    s.get("neg") or {},
                    claimed_subjects=s.get("claimed_subjects"))
                expected = self._old_neg(s.get("neg") or {},
                                         s.get("claimed_subjects"))
                self.assertEqual(rebuilt, expected,
                                 f"{bid}/{s['id']}: legacy-сборка изменилась")

    def test_frozen_p11_p13_neg_text_exact(self):
        """Точные строки замороженных слотов, найденных R3-диффом (негатив
        от попытки перевести замороженные на границу слова): P11 — гард
        «charm» снят substring-заявкой «bell-charms», P13 — «keychain»
        снят «key»; legacy-дефолт воспроизводит это байт-в-байт, а
        пост-LAW стандарт сборки дал бы другой NEG (гарды вернулись бы) —
        поэтому фикс параметризован, замороженные не тронуты."""
        contract = json.loads(
            (ROOT / "batches" / "T5-42-beta" / "contract.json").read_text(
                encoding="utf-8"))
        by_id = {s["id"]: s for s in contract["slots"]}
        for pid, guard in (("P11", "charm"), ("P13", "keychain")):
            s = by_id[pid]
            legacy = self.pp.assemble_neg(
                s["neg"], claimed_subjects=s["claimed_subjects"])
            post = self.pp.assemble_neg(
                s["neg"], claimed_subjects=s["claimed_subjects"],
                word_boundary=True)
            self.assertEqual(legacy, self._old_neg(s["neg"],
                                                   s["claimed_subjects"]),
                             f"{pid}: legacy-сборка изменилась")
            self.assertNotIn(guard, legacy,
                             f"{pid}: гард «{guard}» должен быть снят заявкой")
            self.assertIn(guard, post,
                          f"{pid}: пост-LAW стандарт возвращает гард "
                          f"«{guard}» (осознанное расхождение эпох)")


if __name__ == "__main__":
    unittest.main()
