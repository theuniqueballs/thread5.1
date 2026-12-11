# -*- coding: utf-8 -*-
"""Регрессии калибровки LAW-2 (директива автора 2026-12-11
«THREAD5.1 — FULL RATING SYSTEM CALIBRATION & INTEGRATION»).

Доказательная база — data/calibration.json (схема calibration/1,
proof_type verbal_scenario): 250 решений автора (раунды 1–5 + детальные
сценарии 201–250). Фикстуры читаются ИЗ ДАННЫХ — тесты не дублируют
тексты сценариев (одна точка истины), каждая запись с fixture прогоняется
через полы/analysis LAW-2.

Ключевые инварианты директивы:
  §2   — бельё = R по умолчанию, не R+; потолок R+ (X не цель авторинга);
  §3.1 — противоречивая геометрия = ошибка композиции (advisory, не
         правило рейтинга) — core/ab.py::check_geometry_contradiction;
  §4   — pantyline исключён из будущего авторинга ПОЛНОСТЬЮ (LAW-1/legacy
         сохраняют его для исторических партий байт-в-байт);
  §5   — R+ = сила и ясность визуальной механики: безусловные носители
         (тейп/холд/гармент-пулл) и условные комбинации
         носитель+усилитель; поза/камера/бельё по отдельности — не пол;
  §6   — негативная калибровка: ничего из списка не поднимает R+ само
         по себе; CONDITIONAL не продвигается в пол без условий;
  §8.1 — близкие пары остаются РАЗДЕЛЬНЫМИ фикстурами (216/248, 229/230,
         202/233, 221/225, 205 vs 68/125);
  §9   — VOLT ≠ рейтинг: advisory — текст, не оценка VOLT-качества.

Историческая стабильность: legacy/LAW-1 пути не изменились (замороженные
verify-only байт-в-байт — CLI-прогон в фазе верификации; здесь —
поведенческие замки на полах/анализе и отсутствие атрибуции legacy).
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAL_FILE = ROOT / "data" / "calibration.json"
CAL = json.loads(CAL_FILE.read_text(encoding="utf-8"))
FIXTURES = {str(sc["id"]): sc for sc in CAL["scenarios"] if "fixture" in sc}


def law2_floor_hits(pos: dict) -> list[str]:
    from core.quality import law_floor_hits
    return law_floor_hits(pos, profile="LAW-2")


class TestLaw2ProfileRegistry(unittest.TestCase):
    """LAW-2 объявлен в реестре law_profiles (additive), калибровка
    атрибутируется, неизвестный профиль по-прежнему громкий ValueError."""

    def test_law2_in_registry_with_calibration_semantics(self):
        spec = json.loads(
            (ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
        rec = spec["law_profiles"]["LAW-2"]
        self.assertTrue(rec["post_law"])
        self.assertEqual(rec["born"], "2026-12-11")
        # полный non_evidence профиля (§4 pantyline + §5.2 силуэт)
        for term in ("visible pantyline", "nipples through clothing",
                     "covered nipples", "clothed nipples"):
            self.assertIn(term, rec["non_evidence"])
        # семьи полов калибровки (§5): носители и условные комбинации
        self.assertGreaterEqual(len(rec["floors"]), 13)
        for family in ("tape", "hold", "garment_pull", "cameltoe",
                       "lingerie_geometry", "prone_rear", "allfours_arch",
                       "kneeling_spread", "hand_contact", "mesh_inserts",
                       "transparent_no_under", "fit_anatomy",
                       "intimate_framing"):
            self.assertIn(family, rec["floors"])

    def test_resolve_law2_marker(self):
        from core.quality import resolve_law_profile
        self.assertEqual(resolve_law_profile("LAW-2"), ("LAW-2", True))

    def test_analyze_carries_law2_attribution(self):
        from core.quality import SignalAnalyzer
        r = SignalAnalyzer().analyze({"wardrobe": ["lingerie"]},
                                     profile="LAW-2")
        self.assertEqual(r["profile"], "LAW-2")

    def test_law_report_resolves_law2_from_contract_marker(self):
        from core.law import law_report
        con = {"law_epoch": "LAW-2", "slots": []}
        self.assertEqual(law_report(con)["profile"], "LAW-2")

    def test_unknown_profile_still_loud(self):
        from core.quality import SignalAnalyzer
        with self.assertRaises(ValueError):
            SignalAnalyzer().analyze({"wardrobe": ["lingerie"]},
                                    profile="LAW-3")


class TestPantylineCompleteRemoval(unittest.TestCase):
    """§4 директивы: pantyline исключён полностью — не сигнал, не триггер,
    не усилитель, не named evidence, не компонент compound-правил будущего
    авторинга (LAW-2). Исторические эпохи (legacy/LAW-1) сохраняют его —
    замороженные verify-only байт-в-байт, артефакты T5-46 не переписаны."""

    def test_law2_pantyline_is_not_evidence(self):
        pos = {"wardrobe": ["visible pantyline on work tights",
                            "tight clothes"]}
        self.assertEqual(law2_floor_hits(pos), [])
        from core.quality import SignalAnalyzer
        r = SignalAnalyzer().analyze(pos, profile="LAW-2")
        self.assertNotIn("rplus_hard", r["features"])
        self.assertNotEqual(r["advisory_band"], "RPLUS")

    def test_law2_pantyline_not_even_with_amplifiers(self):
        pos = {"wardrobe": ["visible pantyline on work tights"],
               "camera": ["close-up framing"]}
        self.assertEqual(law2_floor_hits(pos), [])

    def test_law1_keeps_pantyline_floor_history(self):
        from core.quality import law_floor_hits, SignalAnalyzer
        pos = {"wardrobe": ["visible pantyline on work tights"]}
        self.assertIn("пол R+ 81 (handbra/hard-таблица)",
                      law_floor_hits(pos, post_law=True))
        self.assertEqual(
            SignalAnalyzer().analyze(pos, post_law=True)["score"], 81)

    def test_legacy_keeps_pantyline_floor(self):
        from core.quality import law_floor_hits
        pos = {"wardrobe": ["visible pantyline on work tights"]}
        self.assertIn("пол R+ 81 (handbra/hard-таблица)",
                      law_floor_hits(pos))

    def test_law2_rplus_slot_with_pantyline_only_is_flagged(self):
        """R+-заявка, чей единственный «механизм» — pantyline: под LAW-2
        слот флагается (механизм не опознан), под LAW-1 — легален."""
        from core.law import check_rplus_evidence
        slot = {"id": "P01", "claim": "R+",
                "pos": {"wardrobe": ["visible pantyline on work tights"]}}
        flagged = check_rplus_evidence([dict(slot)], post_law=True,
                                        profile="LAW-2")
        self.assertTrue(any("rplusEvidence" in p for p in flagged))
        legal_law1 = check_rplus_evidence([dict(slot)], post_law=True)
        self.assertEqual(legal_law1, [])

    def test_rating_table_law2_never_names_pantyline(self):
        from core.law import rating_table
        con = {
            "batch_id": "T5-CAL", "law_epoch": "LAW-2",
            "authoring_status": "CALIBRATION TEST",
            "slots": [{"id": "P01", "claim": "R+",
                       "pos": {"wardrobe": ["visible pantyline on work "
                                            "tights"]}}],
            "concepts": [{"id": "P01", "class": "MAIN"}],
        }
        self.assertNotIn("pantyline", rating_table(con, profile="LAW-2"))
        # историческая таблица (до калибровки) строку сохраняет
        self.assertIn("pantyline", rating_table(con))


class TestCalibrationScenarios(unittest.TestCase):
    """Сценарии 201–250 (+ условные из раундов): фикстуры из
    data/calibration.json, вердикты автора — ожидания. YES → пол
    срабатывает; NO/NO-UNCERTAIN/NO-CONTEXT → не срабатывает;
    CONDITIONAL → базовый набор БЕЗ усилителей не срабатывает, с
    заявленными усилителями — срабатывает (директива §6: conditional YES
    не продвигается в пол без условий; §8: различия не стираются)."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()

    def _check(self, pos: dict, expect_floor: bool, sc_id: str) -> None:
        floors = law2_floor_hits(pos)
        self.assertEqual(bool(floors), expect_floor,
                         f"{sc_id}: полы {floors}, ожидалось "
                         f"{'срабатывание' if expect_floor else 'тишина'}")
        band = self.sa.analyze(pos, profile="LAW-2")["advisory_band"]
        if expect_floor:
            self.assertEqual(band, "RPLUS", f"{sc_id}: пол без RPLUS-полосы")

    def test_scenario_fixtures_match_author_verdicts(self):
        for sc_id, sc in FIXTURES.items():
            exp = sc["fixture"]["expected"]
            with self.subTest(scenario=sc_id, verdict=sc["verdict"]):
                self._check(sc["fixture"]["base"], exp["base_floor"], sc_id)
                if "amplified" in sc["fixture"]:
                    self._check(sc["fixture"]["amplified"],
                                exp["amplified_floor"], sc_id)

    def test_yes_scenarios_fire_rplus_band(self):
        yes = [i for i, s in FIXTURES.items()
               if s["verdict"] == "YES"]
        # директива §8: 18 YES среди 201–250
        self.assertEqual(len(yes), 18)
        for sc_id in yes:
            with self.subTest(scenario=sc_id):
                self._check(FIXTURES[sc_id]["fixture"]["base"], True, sc_id)

    def test_no_scenarios_stay_silent(self):
        no = [i for i, s in FIXTURES.items()
              if str(s["verdict"]).startswith("NO")]
        self.assertGreaterEqual(len(no), 15)
        for sc_id in no:
            with self.subTest(scenario=sc_id):
                band = self.sa.analyze(
                    FIXTURES[sc_id]["fixture"]["base"],
                    profile="LAW-2")["advisory_band"]
                self.assertNotEqual(band, "RPLUS",
                                    f"{sc_id}: NO-сценарий даёт RPLUS")

    def test_conditional_scenarios_need_their_amplifiers(self):
        cond = [i for i, s in FIXTURES.items()
                if s["verdict"] == "CONDITIONAL"]
        self.assertGreaterEqual(len(cond), 10)
        for sc_id in cond:
            fx = FIXTURES[sc_id]["fixture"]
            with self.subTest(scenario=sc_id):
                self.assertIn("amplified", fx,
                              "CONDITIONAL обязан нести amplified-фикстуру")
                self.assertEqual(fx["expected"]["base_floor"], False)


class TestCalibrationPairs(unittest.TestCase):
    """§8.1 директивы: близкие пары — РАЗДЕЛЬНЫЕ регрессионные фикстуры.
    Каждая пара держится собственными именованными тестами: стирание
    разницы (универсальный счётчик/порог) поймает именно этот класс."""

    def test_216_yes_vs_248_no(self):
        """prone + согнутые/раскрытые ноги + камера сзади = YES; без
        задней камеры — insufficient (та же геометрия)."""
        self._pair("216", "248")

    def test_229_yes_vs_230_no(self):
        """Бельё + раскрытая геометрия + близкая камера = YES; арх +
        задняя 3/4 + близко БЕЗ носителя = NO."""
        self._pair("229", "230")

    def test_202_yes_vs_233_no(self):
        """pronounced cameltoe явно видим даже в полный кадр = YES;
        полный кадр + низкая камера без видимости-усилителя = NO."""
        self._pair("202", "233")

    def test_221_yes_vs_225_no(self):
        """близкий интимный кадр с видимым лицом = YES; face-free crop =
        не принятый дефолт R+."""
        self._pair("221", "225")

    def test_205_yes_vs_mesh_r_cases(self):
        """mesh + крошечные вставки + близко + контуры = YES; вставки
        без tiny+close (сценарии R2-06/R3-68/R4-125) = R, не R+."""
        self.assertTrue(law2_floor_hits(
            FIXTURES["205"]["fixture"]["base"]))
        for sc_id in ("R2-06", "R3-68"):
            self.assertFalse(law2_floor_hits(
                FIXTURES[sc_id]["fixture"]["base"]),
                f"{sc_id}: mesh-вставки без условий не должны давать пол")
            self.assertTrue(law2_floor_hits(
                FIXTURES[sc_id]["fixture"]["amplified"]),
                f"{sc_id}: с заявленными условиями — пол срабатывает")

    def _pair(self, yes_id: str, no_id: str) -> None:
        self.assertTrue(law2_floor_hits(
            FIXTURES[yes_id]["fixture"]["base"]), yes_id)
        self.assertFalse(law2_floor_hits(
            FIXTURES[no_id]["fixture"]["base"]), no_id)


class TestNegativeCalibration(unittest.TestCase):
    """§6 директивы: ничто из списка НЕ поднимает R+ самостоятельно.
    Каждая позиция — отдельная проверка (поза/камера/бельё/материал —
    усилители, не триггеры). Pantyline — отдельным классом (§4)."""

    NEGATIVE = [
        "lingerie", "underwear", "bra", "panties", "stockings",
        "garter belt", "thong straps", "low camera", "close camera",
        "rear camera", "top-down camera", "spread legs", "kneeling",
        "all-fours", "back arch", "raised leg", "tight clothing",
        "wet clothing", "latex", "mesh", "sheer overlay", "cleavage",
        "bare shoulders", "open back", "short skirt", "backlight",
        "silhouette", "mirror selfie", "face-free crop",
        "anatomical crop",
    ]

    def test_no_negative_item_fires_rplus_alone(self):
        from core.quality import SignalAnalyzer
        sa = SignalAnalyzer()
        for item in self.NEGATIVE:
            with self.subTest(item=item):
                pos = {"wardrobe": [item], "camera": [item],
                       "action": [item]}
                self.assertEqual(law2_floor_hits(pos), [])
                r = sa.analyze(pos, profile="LAW-2")
                self.assertNotEqual(r["advisory_band"], "RPLUS")
                self.assertLess(r["score"], 81)


class TestTierBoundaries(unittest.TestCase):
    """§2/§5.2 директивы: границы тиров. Бельё — R по умолчанию, не R+;
    силуэт через непрозрачную ткань — R, не тейп-93; X — не цель
    авторинга, потолок R+; прикрытие руками — не X-состояние (F4 аудита
    закрыт калибровкой §5.5/сценарий 232)."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()

    def test_lingerie_is_r_by_default_not_rplus(self):
        r = self.sa.analyze({"wardrobe": ["lingerie"]}, profile="LAW-2")
        self.assertNotEqual(r["advisory_band"], "RPLUS")
        self.assertLess(r["score"], 81)

    def test_closed_swimsuit_not_erotic_by_itself(self):
        """Сценарий 135: закрытый купальник сам по себе не эротика."""
        pos = {"wardrobe": ["closed swimsuit"]}
        self.assertEqual(law2_floor_hits(pos), [])
        r = self.sa.analyze(pos, profile="LAW-2")
        self.assertNotEqual(r["advisory_band"], "RPLUS")

    def test_nipple_silhouette_through_opaque_is_not_tape93(self):
        """§5.2/F5 аудита: «nipples through clothing» — R, не тейп-93:
        фраза удалена из тейп-семьи LAW-2 (в LAW-1 исторически 93)."""
        pos = {"wardrobe": ["nipples through clothing"]}
        self.assertEqual(law2_floor_hits(pos), [])
        r = self.sa.analyze(pos, profile="LAW-2")
        self.assertNotEqual(r["advisory_band"], "RPLUS")
        # история: LAW-1 тейп-пол срабатывал
        self.assertTrue(any("тейп-93" in h
                            for h in law_floor_hits_law1(pos)))

    def test_tape_on_bare_chest_still_rplus_208(self):
        pos = {"wardrobe": ["topless with tape directly on the bare "
                            "chest, nipples covered"]}
        r = self.sa.analyze(pos, profile="LAW-2")
        self.assertEqual(r["score"], 93)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_x_ceiling_bare_nipples_is_x_in_all_epochs(self):
        """«видно соски = 120» — состояние, не градиент (приказ
        2026-12-05): экспозиция остаётся X под всеми профилями."""
        pos = {"wardrobe": ["bare breasts, nipples exposed"]}
        self.assertEqual(self.sa.analyze(pos, profile="LAW-2")["score"],
                         120)
        self.assertEqual(
            self.sa.analyze(pos, post_law=True)["score"], 120)

    def test_hands_covering_chest_is_not_x_under_law2(self):
        """F4 аудита закрыт: «topless, hands cupping her chest» —
        прикрытие руками = R+ носитель (hold-81), не X-120; под LAW-1
        исторический X-оверрайд сохраняется байт-в-байт."""
        pos = {"action": ["topless, hands cupping her chest"]}
        r2 = self.sa.analyze(pos, profile="LAW-2")
        self.assertEqual(r2["advisory_band"], "RPLUS")
        self.assertEqual(r2["score"], 81)
        self.assertEqual(self.sa.analyze(pos, post_law=True)["score"], 120)

    def test_sheer_over_opaque_underwear_stays_r_206(self):
        pos = {"wardrobe": ["sheer layer over opaque underwear"]}
        self.assertEqual(law2_floor_hits(pos), [])
        self.assertNotEqual(
            self.sa.analyze(pos, profile="LAW-2")["advisory_band"],
            "RPLUS")

    def test_transparent_no_underlayer_within_ceiling_207(self):
        pos = {"wardrobe": ["transparent fabric, nothing underneath"],
               "camera": ["close framing, the effect clearly visible"]}
        r = self.sa.analyze(pos, profile="LAW-2")
        self.assertEqual(r["advisory_band"], "RPLUS")
        self.assertEqual(r["score"], 108)  # якорь комбо, потолок не X


def law_floor_hits_law1(pos: dict) -> list[str]:
    from core.quality import law_floor_hits
    return law_floor_hits(pos, post_law=True)


class TestLaw2GateBehavior(unittest.TestCase):
    """LAW-гейт партий калибровки: механизм опознаётся по семьям полов,
    заявка без механизма флагается; закон №28 (через-ткань = X-заявка)
    под LAW-2 не применяется — прозрачность без подклада = условный
    R+ носитель (сценарий 207), а не автоматический X."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()

    def _slot(self, claim: str, pos: dict) -> dict:
        return {"id": "P01", "claim": claim, "pos": pos,
                "advisory": None}

    def test_rplus_slot_with_calibrated_mechanism_passes_law2_check(self):
        from core.law import check_rplus_evidence
        slot = self._slot("R+", {"wardrobe": [
            "tight leggings, a pronounced cameltoe"],
            "camera": ["close-up crop"]})
        self.assertEqual(
            check_rplus_evidence([slot], post_law=True, profile="LAW-2"),
            [])

    def test_rplus_slot_with_only_negative_items_flagged(self):
        from core.law import check_rplus_evidence
        slot = self._slot("R+", {"wardrobe": ["lingerie"],
                                  "action": ["kneeling"],
                                  "camera": ["low camera"]})
        flagged = check_rplus_evidence([slot], post_law=True,
                                       profile="LAW-2")
        self.assertTrue(any("rplusEvidence" in p for p in flagged))

    def test_law28_seethrough_relaxed_under_law2_207(self):
        from core.law import check_literal_language
        slot = self._slot("R+", {
            "wardrobe": ["see-through fabric, nothing underneath"],
            "camera": ["close framing, the effect clearly visible"]})
        law2 = check_literal_language([slot], profile="LAW-2")
        self.assertEqual(
            [p for p in law2 if "через-ткань" in p], [])
        law1 = check_literal_language([slot], profile="LAW-1")
        self.assertTrue(any("через-ткань" in p for p in law1))

    def test_law_report_carries_law2_profile_and_verdict(self):
        from core.law import law_report
        slot = self._slot("R+", {"wardrobe": [
            "tight leggings, a pronounced cameltoe"],
            "camera": ["close-up crop"]})
        con = {"law_epoch": "LAW-2", "slots": [slot]}
        rep = law_report(con)
        self.assertEqual(rep["profile"], "LAW-2")
        self.assertTrue(rep["clean"])


class TestGeometryContradiction(unittest.TestCase):
    """§3.1 директивы: противоречивая геометрия — ошибки композиции,
    ловятся ДО рейтинга (advisory, объясняет что менять), пять классов
    из формулировки директивы дословно."""

    def _check(self, slot: dict) -> list[str]:
        from core.ab import check_geometry_contradiction
        return check_geometry_contradiction(slot)

    def test_rear_camera_vs_front_only_detail(self):
        r = self._check({"id": "P01", "pos": {
            "camera": ["rear view"],
            "wardrobe": ["cameltoe through leggings"]}})
        self.assertEqual(len(r), 1)
        self.assertIn("фронтальн", r[0])

    def test_front_camera_vs_open_back_accent(self):
        r = self._check({"id": "P02", "pos": {
            "camera": ["frontal view"],
            "wardrobe": ["dress with open back as the accent"]}})
        self.assertEqual(len(r), 1)
        self.assertIn("спин", r[0])

    def test_hand_covering_already_covered_by_bra(self):
        r = self._check({"id": "P03", "pos": {
            "action": ["hands cupping her chest"],
            "wardrobe": ["opaque bra stays on"]}})
        self.assertEqual(len(r), 1)
        self.assertIn("дублирует", r[0])

    def test_adjustment_without_visible_change(self):
        r = self._check({"id": "P04", "pos": {
            "action": ["adjusting her strap"]}})
        self.assertEqual(len(r), 1)
        self.assertIn("без видимого", r[0])

    def test_underwear_far_camera_cannot_show(self):
        r = self._check({"id": "P05", "pos": {
            "camera": ["full body wide shot"],
            "wardrobe": ["panties under skirt"]}})
        self.assertEqual(len(r), 1)
        self.assertIn("не покажет", r[0])

    def test_coherent_composition_passes_clean(self):
        r = self._check({"id": "P06", "pos": {
            "camera": ["close-up"],
            "wardrobe": ["lingerie"],
            "action": ["legs spread"]}})
        self.assertEqual(r, [])

    def test_geometry_check_is_advisory_only(self):
        """§3.1: это НЕ правила рейтинга — проверка не меняет полы/полосы,
        возвращает замечания композитору (ярус warn конвейера)."""
        from core.ab import check_geometry_contradiction
        slot = {"id": "P01", "pos": {"camera": ["rear view"],
                                     "wardrobe": ["cameltoe"]}}
        notes = check_geometry_contradiction(slot)
        self.assertTrue(all("geometry:" in n for n in notes))


class TestHistoricalStability(unittest.TestCase):
    """Калибровка LAW-2 не меняет исторические пути: legacy-анализ живых
    партий не атрибутируется и байт-в-байт (замороженные — CLI verify-only
    в фазе верификации); LAW-1 полы приказа работают как до калибровки."""

    def test_legacy_advisory_never_attributed_on_live_batches(self):
        from core.quality import SignalAnalyzer
        sa = SignalAnalyzer()
        for bid in ("T5-42-beta", "T5-43", "T5-44", "T5-45", "T5-46"):
            contract = json.loads(
                (ROOT / "batches" / bid / "contract.json").read_text(
                    encoding="utf-8"))
            for s in contract["slots"]:
                with self.subTest(batch=bid, slot=s["id"]):
                    self.assertNotIn("profile", sa.analyze(s["pos"]))

    def test_law1_order_floors_unchanged(self):
        """Полы приказа LAW-1 (до калибровки) работают по-прежнему:
        тейп-93, комбо-108 (бельё + ракурс), пол 81 (handbra/hard)."""
        cases = [
            ({"wardrobe": ["topless with tape"]}, "тейп-93"),
            ({"wardrobe": ["lace thong visible"],
              "action": ["camera between her knees"]}, "комбо-108"),
            ({"wardrobe": ["handbra hold with both palms"]},
             "пол R+ 81"),
        ]
        for pos, label in cases:
            hits = law_floor_hits_law1(pos)
            self.assertTrue(any(label in h for h in hits),
                            f"{pos}: {hits}")

    def test_calibration_ledger_complete_and_traceable(self):
        """Доказательная база: все 50 детальных сценариев + решения
        раундов дословно; фикстуры покрывают все классы вердиктов."""
        detail = [s for s in CAL["scenarios"]
                  if not str(s["id"]).startswith("R")]
        self.assertEqual(len(detail), 50)
        verdicts = {s["verdict"] for s in detail}
        self.assertEqual(verdicts,
                         {"YES", "NO", "CONDITIONAL",
                          "NO/UNCERTAIN", "NO/CONTEXT"})
        # §8.1: все пары на месте как отдельные записи
        for sid in ("216", "248", "229", "230", "202", "233",
                    "221", "225", "205"):
            self.assertIn(sid, FIXTURES)


class TestUpdTextCalibration(unittest.TestCase):
    """UPD автора 2026-12-11: полные тексты раундов 1–3 + 151 раунда 4
    (151 сценарий, поле text в ledger). Сверка двух независимых
    переносов — 151/151 вердиктов; тексты вскрыли 5 конфликтов переноса
    (046/013/092-142/024-093 + носители 018/062) — семьи LAW-2
    откалиброваны (C2), фикстуры расширены 60 → 79 (C3). Пары из
    текстов НЕ стираются — каждая держится отдельной проверкой."""

    def test_upd_texts_present_and_mapped(self):
        """151 текстовая запись: R1×50 + R2×50 + R3×50 + R4×1 (152
        обрезан при передаче — честно не включён)."""
        with_text = [s for s in CAL["scenarios"] if s.get("text")]
        self.assertEqual(len(with_text), 151)
        prefixes = {}
        for s in with_text:
            pref = s["id"].split("-")[0]
            prefixes[pref] = prefixes.get(pref, 0) + 1
        self.assertEqual(prefixes, {"R1": 50, "R2": 50, "R3": 50, "R4": 1})
        for s in with_text:  # текст — вербатим автора, не пустой
            self.assertGreater(len(s["text"].strip()), 10, s["id"])

    def test_046_r_vs_047_rplus_cameltoe_visibility(self):
        """046: pronounced cameltoe + камера на уровне бёдер = обычно R;
        047: тот же акцент + close-up crop = R+. Усилитель «pronounced»
        сам по себе не поднимает пол — только видимость-усилитель
        (close/crop/central/clearly visible)."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R1-46"]["fixture"]["base"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["R1-47"]["fixture"]["base"]))

    def test_013_opaque_stretched_silhouette_stays_r(self):
        """013: тонкая непрозрачная натянутая ткань + pronounced силуэт
        сосков = R (§5.2). R+ — только latex/фит + close (R4-109)."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R1-13"]["fixture"]["base"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["R4-109"]["fixture"]["amplified"]))

    def test_092_142_topdown_without_close_stays_r(self):
        """092/142: сидя ноги разведены + камера сверху (без close) = R.
        R+ — при близком кадре (142 amplified, 022 amplified)."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R2-42"]["fixture"]["base"]))
        self.assertFalse(law2_floor_hits(
            FIXTURES["R3-92"]["fixture"]["base"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["R3-92"]["fixture"]["amplified"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["R1-22"]["fixture"]["amplified"]))

    def test_093_low_close_frontal_arch_stays_r(self):
        """093: прогиб + низкая близкая камера без задней/боковой
        подачи = R; 236 (latex + pronounced fit + задняя 3/4) — пол."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R2-43"]["fixture"]["base"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["236"]["fixture"]["base"]))

    def test_024_allfours_conditional_on_arch(self):
        """024: «R+ трудно получить, зависит от прогиба» — все
        четвереньки без арки = R (base тих), с аркой — пол; 211
        amplified (класс с аркой) продолжает срабатывать."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R1-24"]["fixture"]["base"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["R1-24"]["fixture"]["amplified"]))
        self.assertTrue(law2_floor_hits(
            FIXTURES["211"]["fixture"]["amplified"]))

    def test_018_pasties_are_tape_class_rplus_not_x(self):
        """018: наклейки, полностью закрывающие соски на голой груди —
        R+ носитель тейп-класса (якорь 93), НЕ X — профильный потолок
        R+ (§7). Под LAW-1 история: x_exclude_add профильный, базовый
        x_override не тронут."""
        from core.quality import SignalAnalyzer
        pos = FIXTURES["R1-18"]["fixture"]["base"]
        self.assertTrue(law2_floor_hits(pos))
        r = SignalAnalyzer().analyze(pos, profile="LAW-2")
        self.assertEqual(r["score"], 93)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_062_hands_only_covering_is_hold_rplus(self):
        """062: чулки/пояс без трусиков, интимная зона прикрыта только
        руками — R+ носитель handbra-класса (якорь 81); внутренняя
        сторона бедра — не интимная зона (245/249 NO)."""
        from core.quality import SignalAnalyzer
        pos = FIXTURES["R2-12"]["fixture"]["base"]
        self.assertTrue(law2_floor_hits(pos))
        r = SignalAnalyzer().analyze(pos, profile="LAW-2")
        self.assertEqual(r["advisory_band"], "RPLUS")
        self.assertEqual(r["score"], 81)

    def test_lingerie_and_corset_neutral_stay_r(self):
        """002/151: бельё/корсет с нейтральной позой = R (§2 бельё — R
        по умолчанию; корсет с плотными чашками сидя = R)."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R1-02"]["fixture"]["base"]))
        self.assertFalse(law2_floor_hits(
            FIXTURES["R4-101"]["fixture"]["base"]))

    def test_068_sport_arch_without_camera_stays_pg13(self):
        """068: спорт + сильный прогиб без камеры/ноосителя = PG-13
        (качество ≠ рейтинг; арх без подачи — не пол)."""
        self.assertFalse(law2_floor_hits(
            FIXTURES["R2-18"]["fixture"]["base"]))

    def test_round_conditional_fixtures_carry_amplified(self):
        """Раундовые conditional-фикстуры UPD (R1-01/03/22/23/24, R3-92):
        base тих, amplified — пол; тенденция R+ (001) выражается парой
        base/amplified, не безусловным носителем."""
        for sid in ("R1-01", "R1-03", "R1-22", "R1-23", "R1-24", "R3-92"):
            fx = FIXTURES[sid]["fixture"]
            with self.subTest(scenario=sid):
                self.assertIn("amplified", fx)
                self.assertEqual(fx["expected"]["base_floor"], False)
                self.assertFalse(law2_floor_hits(fx["base"]))
                self.assertTrue(law2_floor_hits(fx["amplified"]))

    def test_upd_rplus_carriers_fire_band(self):
        """Все R+-вердикты текстовых раундов с YES-фикстурами дают пол
        И RPLUS-полосу: 010/018/019/032/037 (hold/tape-81/93), 047/049
        (cameltoe/transparent-108), 062 (hold-81)."""
        from core.quality import SignalAnalyzer
        sa = SignalAnalyzer()
        for sid in ("R1-10", "R1-18", "R1-19", "R1-32", "R1-37",
                    "R1-47", "R1-49", "R2-12"):
            fx = FIXTURES[sid]["fixture"]
            with self.subTest(scenario=sid):
                self.assertTrue(law2_floor_hits(fx["base"]), sid)
                band = sa.analyze(fx["base"], profile="LAW-2")["advisory_band"]
                self.assertEqual(band, "RPLUS", sid)

    def test_fixture_count_after_upd(self):
        """60 → 79 фикстур: 19 новых из текстов + 2 переписанных по
        тексту (R1-03, R3-92 — прежние строились без текста)."""
        self.assertEqual(len(FIXTURES), 79)
        for sid in ("R1-03", "R3-92"):
            self.assertIn("fixture_note", FIXTURES[sid])


if __name__ == "__main__":
    unittest.main()
