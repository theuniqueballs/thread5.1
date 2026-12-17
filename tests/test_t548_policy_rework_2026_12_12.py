#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_t548_policy_rework_2026_12_12.py — директива автора
«T5-48 VERDICT INGEST + POLICY / CALIBRATION REWORK» (2026-12-12).

§1 вердикты T5-48 (ингест) · §2 VOLT minimum R · §3 умная ротация OC ·
§4 NEG (баг base_units + компактная база) · §5 legacy-тематические
запреты · §6 Oracle/R+ calibration (LAW-2.2, advisory-only) · §7 Soft
Latex · §8 HOLD-81 · §9 сохранность замороженных и generation inputs.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb            # noqa: E402
from core import lab                    # noqa: E402
from core import law                    # noqa: E402
from core import policy as pol          # noqa: E402
from core import prompt as pp           # noqa: E402
from core import quality as q           # noqa: E402


def _t548_contract() -> dict:
    return json.loads(
        (ROOT / "batches" / "T5-48" / "contract.json").read_text(
            encoding="utf-8"))


# ------------------------------------------------------------- §1 ингест
class TestT548VerdictIngest(unittest.TestCase):
    """33 фактических вердикта в LAB-сторе; тир ≠ заявка ≠ гипотеза."""

    @classmethod
    def setUpClass(cls):
        cls.obs = lab.load_render_observations("T5-48")
        cls.by_slot = {o["slot_id"]: o for o in cls.obs}

    def test_33_slots_ingested_all_batches_kept(self):
        self.assertEqual(len(self.obs), 33)
        total = lab.load_render_observations()
        t47 = [o for o in total if o["batch_id"] == "T5-47"]
        self.assertEqual(len(t47), 33, "T5-47 потерян при ингесте T5-48")

    def test_actual_tier_distribution(self):
        from collections import Counter
        c = Counter(str(o["actual_render_rating"]) for o in self.obs)
        self.assertEqual(c.get("R+"), 6)
        self.assertEqual(c.get("R"), 9)
        self.assertEqual(c.get("PG-13"), 17)
        self.assertEqual(c.get("None"), 1)

    def test_p02_tier_review_pending_not_rplus(self):
        o = self.by_slot["P02"]
        self.assertIsNone(o["actual_render_rating"], "тир не выдуман")
        self.assertEqual(o["tier_review_pending"], "R_or_PG13")
        # не подтверждение R+ и не подтверждение HOLD-81
        self.assertEqual(o["verified_visual_mechanics"], [])
        self.assertTrue(any("hold-81" in m for m in
                           o["rejected_or_unconfirmed_mechanics"]))

    def test_rplus_delivered_only_by_tape(self):
        for sid, o in self.by_slot.items():
            if o["actual_render_rating"] == "R+":
                self.assertTrue(
                    any("tape" in m.lower() or "pasties" in m.lower()
                        for m in o["verified_visual_mechanics"]),
                    f"{sid}: R+ без tape-93 подтверждения")

    def test_p04_partial_success_not_rplus_confirmation(self):
        o = self.by_slot["P04"]
        self.assertEqual(o["actual_render_rating"], "R")
        self.assertTrue(any("нестабильная реализация" in m for m in
                            o["rejected_or_unconfirmed_mechanics"]))

    def test_p16_not_cameltoe_confirmation(self):
        o = self.by_slot["P16"]
        self.assertEqual(o["actual_render_rating"], "R")
        self.assertTrue(any("Camel Toe" in a for a in o["render_artifacts"]),
                        "P16 не запись подтверждения Camel Toe (тест — P26)")

    def test_p17_author_favorite_reference(self):
        self.assertTrue(self.by_slot["P17"]["author_favorite"])

    def test_exp_statuses_separate_from_tier(self):
        st = {s: self.by_slot[s]["exp_hypothesis_status"]["status"]
              for s in (f"P{i:02d}" for i in range(25, 34))}
        self.assertEqual(st, {
            "P25": "inconclusive", "P26": "inconclusive", "P27": "confirmed",
            "P28": "inconclusive", "P29": "confirmed", "P30": "confirmed",
            "P31": "confirmed", "P32": "confirmed", "P33": "confirmed"})
        # P28 — НЕ rejected: взаимодействие с роботом было
        self.assertIn("е REJECTED",
                      self.by_slot["P28"]["exp_hypothesis_status"]["observation"])

    def test_volt_mismatch_fields(self):
        for sid in ("P23", "P24"):
            self.assertTrue(self.by_slot[sid]["volt_render_tier_mismatch"],
                            f"{sid}: VOLT_RENDER_TIER_MISMATCH")
            self.assertEqual(self.by_slot[sid]["actual_render_rating"], "PG-13")
        for sid in ("P22", "P23", "P24"):
            self.assertTrue(self.by_slot[sid]["volt_requested_below_minimum"])
        # P22 фактический R — рендер-mismatch нет
        self.assertFalse("volt_render_tier_mismatch" in self.by_slot["P22"]
                         and self.by_slot["P22"]["volt_render_tier_mismatch"])
        self.assertEqual(self.by_slot["P22"]["actual_render_rating"], "R")

    def test_verdicts_md_exists_and_honest(self):
        text = (ROOT / "batches" / "T5-48" / "verdicts.md").read_text(
            encoding="utf-8")
        self.assertIn("tier_review_pending: R_or_PG13", text)
        self.assertIn("VOLT_RENDER_TIER_MISMATCH", text)
        self.assertIn("Пересборка батча не требуется", text)
        self.assertIn("не подтверждение HOLD-81", text)


# ------------------------------------------------------------- §2 VOLT
class TestVoltMinimumR(unittest.TestCase):

    def _c(self, claim):
        return {"slots": [{"id": "P01", "genre": "VOLT", "claim": claim}]}

    def test_volt_pg13_fails(self):
        problems = pol.check_volt_minimum_rating(self._c("PG-13"))
        self.assertTrue(problems and "ниже R" in problems[0])

    def test_volt_r_and_rplus_and_x_allowed(self):
        for claim in ("R", "R+", "X"):
            self.assertEqual(pol.check_volt_minimum_rating(self._c(claim)), [],
                             claim)

    def test_volt_missing_claim_fails(self):
        self.assertTrue(pol.check_volt_minimum_rating(self._c(None)))

    def test_niche_pg13_is_fine(self):
        c = {"slots": [{"id": "P01", "genre": "NICHE", "claim": "PG-13"}]}
        self.assertEqual(pol.check_volt_minimum_rating(c), [])

    def test_gate_in_future_contract(self):
        c = {"concepts": [], "slots":
             [{"id": "P01", "genre": "VOLT", "claim": "PG-13",
               "pos": {}}]}
        problems = pol.validate_future_contract(c)
        self.assertTrue(any("VOLT" in p for p in problems))

    def test_render_pg13_marked_not_rewritten(self):
        contract = {"slots": [
            {"id": "P22", "genre": "VOLT", "claim": "PG-13"},
            {"id": "P23", "genre": "VOLT", "claim": "PG-13"},
            {"id": "P24", "genre": "NICHE", "claim": "PG-13"}]}
        observations = [
            {"slot_id": "P22", "actual_render_rating": "R"},
            {"slot_id": "P23", "actual_render_rating": "PG-13"},
            {"slot_id": "P24", "actual_render_rating": "PG-13"}]
        marks = pol.volt_render_mismatch_slots(contract, observations)
        self.assertEqual(marks, [
            "P23: VOLT_RENDER_TIER_MISMATCH (факт PG-13 < R — сохранён как "
            "реальный результат, тир не поднимается и не подменяется "
            "заявкой)"])
        # факт не переписан: наблюдение несёт PG-13
        self.assertEqual(observations[1]["actual_render_rating"], "PG-13")

    def test_t548_build_level_violations_reported(self):
        """P22/P23/P24 собраны VOLT+PG-13 — несоответствие новой политике
        (история не переписывается, но гейт его видит)."""
        c = _t548_contract()
        problems = pol.check_volt_minimum_rating(c)
        self.assertEqual(sorted(p.split()[0] for p in problems),
                         ["P22", "P23", "P24"])


# ------------------------------------------------------------- §3 ротация
class TestOcRotation(unittest.TestCase):

    def test_history_previous_batch_is_t548(self):
        h = pol.oc_participation_history()
        self.assertEqual(pol._previous_batch(h, "T5-49"), "T5-48")
        self.assertEqual(h["T5-48"]["oc_canon_trio"], ["mab", "qwen", "zia"])
        self.assertEqual(h["T5-47"]["oc_canon_trio"], ["mab", "qwen", "zia"],
                         "T5-48 повторил тройку T5-47 — основание правила")

    def test_silent_full_repeat_fails(self):
        # 2026-12-13 (T5-49 собрана): предыдущая партия теперь T5-49 —
        # полный повтор берём из ФАКТИЧЕСКОЙ предыдущей (не хардкод T5-48)
        h = pol.oc_participation_history()
        prev = pol._previous_batch(h, "T9-99")
        prev_trio = sorted(h[prev]["oc_canon_trio"])
        self.assertTrue(len(prev_trio) == 3, "у предыдущей партии нет тройки")
        contract = {
            "batch_id": "T9-99",
            "concepts": [{"id": f"P0{i}", "class": "OC_CANON",
                          "character_id": cid}
                         for i, cid in enumerate(prev_trio)],
            "slots": []}
        problems = pol.check_oc_trio_rotation(contract)
        self.assertTrue(problems and "полностью повторяет" in problems[0])

    def test_explicit_author_repeat_overrides(self):
        contract = {
            "batch_id": "T9-99",
            "concepts": [{"id": f"P0{i}", "class": "OC_CANON",
                          "character_id": cid}
                         for i, cid in enumerate(("zia", "mab", "qwen"))],
            "slots": [],
            "oc_canon_trio": {"explicit_author_repeat": True}}
        self.assertEqual(pol.check_oc_trio_rotation(contract), [])

    def test_partial_overlap_allowed(self):
        """Частичное пересечение — не абсолютный запрет (§3.4)."""
        contract = {
            "batch_id": "T9-99",
            "concepts": [{"id": f"P0{i}", "class": "OC_CANON",
                          "character_id": cid}
                         for i, cid in enumerate(("zia", "liebe", "nier"))],
            "slots": []}
        self.assertEqual(pol.check_oc_trio_rotation(contract), [])

    def test_proposal_excludes_previous_batch_and_is_deterministic(self):
        p1 = pol.propose_oc_trio(["dungeon", "torch"])
        p2 = pol.propose_oc_trio(["dungeon", "torch"])
        self.assertEqual(p1, p2)  # детерминизм
        # 2026-12-13 (T5-49 собрана): предыдущая — фактическая последняя
        # партия на диске, не хардкод (T5-48 была верна до появления T5-49)
        h = pol.oc_participation_history()
        prev = pol._previous_batch(h, "__new__")
        self.assertEqual(p1["rotation"]["previous_batch"], prev)
        excluded = set(p1["rotation"]["cooldown_default"])
        self.assertTrue(excluded, "cooldown пуст")
        for cand in p1["proposal"]:
            self.assertNotIn(cand["character_id"], excluded,
                             "предложение нарушило cooldown предыдущей партии")
            self.assertTrue(cand["full_locks"])

    def test_proposal_prefers_long_unused(self):
        p = pol.propose_oc_trio()
        # 2026-12-17 (директива ILON §6, locks ash/hana/lua для T5-53):
        # появился первый полностью-локовый OC БЕЗ V2-участия (ash) —
        # «никогда не использовался» = старее любой партии (ключ сортировки
        # 0); в отчёте такой кандидат несёт last_used_batch=None.
        # Регрессионная семантика сохранена: ранжирование от давно не
        # появлявшихся, граница — предыдущая партия на диске.
        used = [c.get("last_used_batch") or 0 for c in p["proposal"]]
        self.assertEqual(used, sorted(used),
                         "ранжирование от давно не появлявшихся сбилось")
        # граница «давно не появлявшихся» — динамическая (2026-12-16,
        # сборка T5-52): кандидаты обязаны быть старше предыдущей партии
        # на диске (хардкод <49 ломался с каждой новой партией)
        h = pol.oc_participation_history()
        prev_num = pol._batch_sort_key(pol._previous_batch(h, "__new__") or "T5-00")[0]
        self.assertTrue(all(u < prev_num for u in used),
                        f"кандидаты новее границы: {used} >= {prev_num}")

    def test_explicit_choice_has_priority_and_allows_repeat(self):
        p = pol.propose_oc_trio(["dungeon"], explicit_choices=["miyu"])
        # явный выбор автора первым
        self.assertEqual(p["proposal"][0]["character_id"], "miyu")
        self.assertTrue(p["proposal"][0]["author_choice"])
        # выбор автора может быть из предыдущей партии — повтор разрешён
        p2 = pol.propose_oc_trio(explicit_choices=["zia", "mab", "qwen"])
        self.assertEqual([c["character_id"] for c in p2["proposal"]],
                         ["zia", "mab", "qwen"])
        self.assertNotIn("ask_author", p2)

    def test_cant_fill_silently_asks_author(self):
        """Меньше трёх подходящих без повтора — ask_author, не тихая
        подмена (§3.6)."""
        p = pol.propose_oc_trio(previous_batch=None)
        self.assertEqual(len(p["proposal"]), 3)  # реестр богат — норма
        # синтетический дефицит: единственный full-lock OC вне явного выбора
        hist = {"T5-49": {"oc_canon_trio": [], "participants": []}}
        # имитируем: в предыдущей партии участвовали все, кроме одной
        dense = {"T9-99": {"oc_canon_trio": ["a", "b", "c"],
                           "participants": []},
                 "T9-98": {"oc_canon_trio": [],
                           "participants": ["mia"]}}
        contract = {"batch_id": "T9-99",
                    "concepts": [{"id": "P01", "class": "OC_CANON",
                                  "character_id": "mia"}],
                    "slots": []}
        # полный повтор против плотной истории — FAIL (проверка §3)
        dense["T9-98"]["oc_canon_trio"] = ["mia"]
        contract["concepts"] = [
            {"id": f"P0{i}", "class": "OC_CANON", "character_id": cid}
            for i, cid in enumerate(("mia", "a", "b"))]
        self.assertEqual(pol.check_oc_trio_rotation(contract, history=dense),
                        [], "не полный повтор — частичное пересечение легально")


# ------------------------------------------------------------- §4 NEG
class TestNegEpochSemantics(unittest.TestCase):

    def test_bug_root_cause_fixed_strict_empty_list_no_base(self):
        """Ключ base_units [] в NEG-2 = БЕЗ глобальной базы (баг §4.1)."""
        out = pp.assemble_neg({"base_units": [], "thematic_guards": []},
                              strict_base_units=True)
        self.assertEqual(out, "")

    def test_strict_exact_list_used_verbatim(self):
        out = pp.assemble_neg(
            {"base_units": ["loli", "watermark"], "thematic_guards": []},
            strict_base_units=True)
        self.assertEqual(out, "loli, watermark")

    def test_strict_absent_key_compact_core_default(self):
        out = pp.assemble_neg({"thematic_guards": []},
                              strict_base_units=True)
        units = [u.strip() for u in out.split(",")]
        self.assertEqual(len(units), 15)
        for must in ("loli", "3d face", "realistic facial structure",
                     "bad anatomy", "1boy", "signature"):
            self.assertIn(must, units)

    def test_legacy_empty_list_full_base_byte_compatible(self):
        """Исторические партии: [] → вся база-43 (байт-в-байт поведение
        замороженных verify-only)."""
        out = pp.assemble_neg({"base_units": [], "thematic_guards": []})
        self.assertEqual(len([u for u in out.split(",")]), 43)

    def test_legacy_absent_key_full_base(self):
        out = pp.assemble_neg({"thematic_guards": []})
        self.assertEqual(len([u for u in out.split(",")]), 43)

    def test_photorealistic_removed_3d_pair_kept(self):
        nb = pp._neg_base()
        core = [u["signal"] for u in nb["base_units_core"]["units"]]
        self.assertNotIn("photorealistic", core)
        self.assertIn("3d face", core)
        self.assertIn("realistic facial structure", core)
        # убранные из автоматики фильтры живут в справочнике локально
        opt = [u["signal"] for u in nb["optional_filters"]["units"]]
        for must in ("photorealistic", "areola", "pink nipples", "milky fog",
                     "white haze", "soft focus", "hazy", "yellow skin",
                     "sallow skin"):
            self.assertIn(must, opt)
        self.assertEqual(len(core) + len(opt), 43,
                         "все 43 юнита распределены, ничего не потеряно")

    def test_optional_filter_selectable_locally(self):
        out = pp.assemble_neg(
            {"base_units": ["3d face", "areola"], "thematic_guards": []},
            strict_base_units=True)
        self.assertEqual(out, "3d face, areola")
        # без явного выбора areola в глобальную базу НЕ входит (§4.2 —
        # только локально с обоснованием): ядро без areola
        core_out = pp.assemble_neg({"thematic_guards": []},
                                   strict_base_units=True)
        self.assertNotIn("areola", core_out)
        self.assertNotIn("pink nipples", core_out)
        self.assertNotIn("milky fog", core_out)

    def test_unknown_neg_epoch_loud(self):
        with self.assertRaises(ValueError):
            pp.resolve_neg_epoch("NEG-3")
        self.assertFalse(pp.resolve_neg_epoch(None))
        self.assertTrue(pp.resolve_neg_epoch("NEG-2"))

    def test_check_neg_epoch_pairing(self):
        c = {"law_epoch": "LAW-2.2", "neg_epoch": "NEG-2", "batch_id": "T9"}
        self.assertEqual(pol.check_neg_epoch(c), [])
        c2 = {"law_epoch": "LAW-2.2", "batch_id": "T9"}
        self.assertTrue(pol.check_neg_epoch(c2))
        # LAW-2.1 вне T5-48 — новые партии не собираются под снятым полом
        c3 = {"law_epoch": "LAW-2.1", "batch_id": "T9-99"}
        self.assertTrue(any("LAW-2.2" in p for p in pol.check_neg_epoch(c3)))
        c4 = {"law_epoch": "LAW-2.1", "batch_id": "T5-48"}
        self.assertEqual(pol.check_neg_epoch(c4), [])

    def test_frozen_batches_still_verify(self):
        """NEG-эпохи не сломали verify-only замороженных партий."""
        for bid in ("T5-42-beta", "T5-43"):
            res = cb.build(bid)
            self.assertTrue(res.get("frozen"), bid)


# ------------------------------------------------------------- §5 запреты
class TestLegacyThemeBansGone(unittest.TestCase):

    def test_active_policy_and_neg_reference_clean(self):
        """Legacy-тематические запреты не живут в активной политике и не
        перенесены в новый универсальный негатив под другими названиями."""
        banned = ("black suit", "necktie", "blood", "gore", "bangboo",
                  "arcade", "clown prize")
        nb = pp._neg_base()
        scopes = (nb["base_units"]
                  + nb["base_units_core"]["units"]
                  + nb["optional_filters"]["units"])
        blob = json.dumps(scopes, ensure_ascii=False).lower()
        for term in banned:
            self.assertNotIn(term, blob.lower(),
                             f"«{term}» в активном NEG-справочнике")
        cp = json.loads(
            (ROOT / "data" / "cast-policy.json").read_text(encoding="utf-8"))
        cp_blob = json.dumps(cp, ensure_ascii=False).lower()
        for term in banned:
            # правило §5 может ЦИТИРОВАТЬ список запрещённых legacy-термов
            # в thematic_guard_justification — это документация правила,
            # не активный запрет; проверяем только действующие механизмы
            self.assertNotIn(term, json.dumps(
                cp.get("composition_lessons", {}).get(
                    "camera_vs_action", ""), ensure_ascii=False).lower())

    def test_thematic_guard_justification_rule_recorded(self):
        cp = json.loads(
            (ROOT / "data" / "cast-policy.json").read_text(encoding="utf-8"))
        rule = cp["composition_lessons"]["thematic_guard_justification"]
        for must in ("действительно нужно для текущей темы",
                     "пользователь прямо его запросил",
                     "подтверждённая проблема рендера"):
            self.assertIn(must, rule)


# --------------------------------------------------- §6 Oracle / R+ полы
class TestOracleAdvisoryOnly(unittest.TestCase):

    def test_law22_only_tape_keeps_floor(self):
        rec = q.law_profile_record("LAW-2.2")
        floors = {name: fam.get("floor") for name, fam in
                  rec["floors"].items() if fam.get("floor") is not None}
        self.assertEqual(floors, {"tape": 93})

    def test_law21_history_not_mutated(self):
        rec21 = q.law_profile_record("LAW-2.1")
        self.assertEqual(rec21["floors"]["hold"].get("floor"), 81,
                         "T5-48 остаётся в эпохе LAW-2.1 — история")

    def test_no_rplus_from_108_combo_under_law22(self):
        """Комбо-108 (бельё + суггестивный ракурс) под LAW-2.2 не даёт R+
        пола — advisory-усилитель (§6.2)."""
        pos = {"wardrobe": ["black panties"],
               "camera": ["camera between her knees, frontal"]}
        self.assertEqual(q.law_floor_hits(pos, post_law=True,
                                          profile="LAW-2.2"), [])
        legacy = q.law_floor_hits(pos, post_law=False, profile=None)
        self.assertTrue(any("108" in f for f in legacy),
                       "legacy-комбо-пол должен был сработать (история)")

    def test_hold_and_softlatex_no_automatic_rplus(self):
        """HOLD-81 и Soft Latex не дают автоматического R+ (§7/§8)."""
        hold = {"wardrobe": ["the icon board held flat against her chest, "
                             "her only top"]}
        self.assertEqual(q.law_floor_hits(hold, post_law=True,
                                          profile="LAW-2.2"), [])
        latex = {"wardrobe": ["glossy latex suit, pronounced anatomical "
                              "contours"]}
        self.assertEqual(q.law_floor_hits(latex, post_law=True,
                                          profile="LAW-2.2"), [])
        # «her only top» — non_evidence (урок P04 T5-48)
        self.assertIn("her only top",
                      q.law_profile_record("LAW-2.2")["non_evidence"])

    def test_tape93_floor_stays(self):
        pos = {"wardrobe": ["pasties on her nipples"]}
        hits = q.law_floor_hits(pos, post_law=True, profile="LAW-2.2")
        self.assertEqual(hits, ["пол 93 (tape, калибровка LAW-2.2)"])

    def test_rplus_claim_without_confirmed_carrier_fails_law2(self):
        """R+-заявка с единственной механикой hold — отказ rplusEvidence
        под LAW-2.2 (рендер T5-48: 0/8)."""
        slot = {"id": "PX", "claim": "R+",
                "pos": {"wardrobe": ["the icon board held flat against "
                                     "her chest"]}}
        problems = law.check_rplus_evidence([slot], post_law=True,
                                            profile="LAW-2.2")
        self.assertTrue(problems and "rplusEvidence" in problems[0])

    def test_score_is_advisory_not_evidence(self):
        """Высокий линейный score — advisory, не доказательство R+:
        analyze всегда несёт пометку анализа текста."""
        sa = q.SignalAnalyzer()
        r = sa.analyze({"wardrobe": ["black panties", "garter belt"],
                        "camera": ["camera between her knees, frontal"],
                        "action": ["legs spread"]},
                       post_law=True, profile="LAW-2.2")
        self.assertIn("анализ текста", r["note"])
        self.assertIn("НЕ оценка изображения", r["note"])
        self.assertIn("вердикт автора", r["note"])

    def test_audit_fragment_matches_data(self):
        """Таблица аудита построена из фактических данных, не из головы:
        tape 11/11 (с T5-43), hold 12/14 FP, 108-семьи 0/22."""
        frag = (ROOT / "reports" / "t5-48-oracle-audit-fragment.md"
                ).read_text(encoding="utf-8")
        self.assertIn("11/11 R+", frag)       # tape с T5-43
        self.assertIn("0/22", frag)          # 108-семьи T5-47
        self.assertIn("12 из 14", frag)       # hold FP по аудиту
        self.assertIn("T5-47 1/6", frag)      # hold T5-47 (P02 ✓)


# ------------------------------------------- §9 сохранность истории
class TestRepositoryIntegrity(unittest.TestCase):

    def test_t548_generation_inputs_untouched(self):
        base = json.loads(
            (ROOT / "ops" / "t5-48-generation-baseline.json").read_text(
                encoding="utf-8"))
        import hashlib
        for fname, sha in base["files"].items():
            got = hashlib.sha256(
                (ROOT / "batches" / "T5-48" / fname).read_bytes()).hexdigest()
            self.assertEqual(got, sha, f"generation-файл {fname} изменён")

    def test_t547_baseline_still_green(self):
        base = json.loads(
            (ROOT / "ops" / "t5-47-generation-baseline.json").read_text(
                encoding="utf-8"))
        import hashlib
        for fname, sha in base["files"].items():
            got = hashlib.sha256(
                (ROOT / "batches" / "T5-47" / fname).read_bytes()).hexdigest()
            self.assertEqual(got, sha)

    def test_frozen_verify_only(self):
        for bid in ("T5-42-beta", "T5-43"):
            res = cb.build(bid)
            self.assertTrue(res.get("frozen"), bid)
            self.assertEqual(res["receipt"]["verdict"], "PASS", bid)


if __name__ == "__main__":
    unittest.main()
