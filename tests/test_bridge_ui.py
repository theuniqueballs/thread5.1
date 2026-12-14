"""tests/test_bridge_ui.py — REGRESSION: порядок секций и меты моста V2 →
legacy-прилавок (авторский post-flight T5-43 §5.1/§5.3, приказ 2026-12-07).

Закон (приказ автора):
  · порядок секций прилавка: OC CANON — первые три слота, MAIN —
    следующие 21, EXP — последние девять (в копировалке и в детальном
    разборе — делители актов); внутренние ID слотов НЕ меняются;
  · маркировки не смешиваются: жанр (VOLT/NICHE/EXQUISITE/OC/EXP) и
    рейтинг слота (R+/R/PG-13/X) — отдельные поля меты каждого слота,
    рейтинг отражает конкретный слот, а не общий стиль партии;
  · EXP-слоты несут ⚗ — обозначение экспериментального назначения.
"""
from __future__ import annotations

import importlib
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

ex = importlib.import_module("tools.export_v2_ui")


class TestBridgeSectionOrder(unittest.TestCase):
    """Мост несёт порядок подачи OC CANON → MAIN → EXP-ОВЕРЛЕЙ."""

    BATCHES = ("T5-43", "T5-42-beta")

    def _bridge(self, batch_id: str) -> tuple[str, dict]:
        return ex.build_bridge(batch_id)

    def test_section_dividers_in_order(self):
        for b in self.BATCHES:
            with self.subTest(batch=b):
                text, _ = self._bridge(b)
                divs = [re.sub(r"═{3,}", " ", l).strip()
                        for l in text.splitlines() if re.search(r"═{3,}", l)]
                self.assertEqual(
                    [d.split(" (")[0].strip() for d in divs],
                    ["OC CANON", "MAIN", "EXP-ОВЕРЛЕЙ"],
                    f"{b}: порядок секций")

    def test_first_three_slots_are_oc(self):
        for b in self.BATCHES:
            with self.subTest(batch=b):
                _, expected = self._bridge(b)
                genres = [s["genre"] for s in expected["slots"]]
                self.assertEqual(genres[:3], ["OC", "OC", "OC"], f"{b}: первые три — OC CANON")
                self.assertNotIn("OC", genres[3:24], f"{b}: MAIN без OC")
                self.assertEqual(genres[24:], ["EXP"] * 9, f"{b}: хвост — EXP")

    def test_internal_ids_untouched(self):
        """Внутренние ID слотов не меняются: полный набор P01…P33."""
        for b in self.BATCHES:
            with self.subTest(batch=b):
                _, expected = self._bridge(b)
                ids = [s["id"] for s in expected["slots"]]
                self.assertEqual(set(ids), {f"P{i:02d}" for i in range(1, 34)})
                self.assertEqual(len(ids), 33)

    def test_self_check_passes(self):
        for b in self.BATCHES:
            with self.subTest(batch=b):
                text, _ = self._bridge(b)
                self.assertEqual(ex.self_check(text), [], f"{b}: self_check")


class TestBridgeMetadataSeparation(unittest.TestCase):
    """Жанр и рейтинг — отдельные поля меты слота (§5.3: VOLT ≠ R+)."""

    def test_every_slot_carries_genre_and_rating(self):
        for b in ("T5-43", "T5-42-beta"):
            with self.subTest(batch=b):
                text, expected = ex.build_bridge(b)
                self.assertEqual(ex.self_check(text), [])
                for s in expected["slots"]:
                    self.assertIn(s["genre"], ex.LEGACY_GENRES, s["id"])
                    self.assertIn(s["rating"], ex.LEGACY_RATINGS, s["id"])
                    self.assertNotEqual(s["genre"], s["rating"], s["id"])

    def test_ratings_reflect_slot_not_batch_style(self):
        """Рейтинг — конкретного слота: в T5-43 есть и PG-13, и R+ слоты,
        хотя целевой стиль партии R+ VOLT."""
        _, expected = ex.build_bridge("T5-43")
        ratings = {s["rating"] for s in expected["slots"]}
        self.assertEqual(ratings, {"R+", "PG-13"})

    def test_exp_slots_marked(self):
        _, expected = ex.build_bridge("T5-43")
        exp = [s for s in expected["slots"] if s["genre"] == "EXP"]
        self.assertEqual(len(exp), 9)
        self.assertTrue(all(s["experimental"] for s in exp))
        main_oc = [s for s in expected["slots"] if s["genre"] != "EXP"]
        self.assertTrue(not any(s["experimental"] for s in main_oc))

    def test_genres_keep_own_values(self):
        """NICHE и EXQUISITE — собственные значения, не коллапс в VOLT."""
        _, expected = ex.build_bridge("T5-43")
        genres = {s["genre"] for s in expected["slots"]}
        self.assertEqual(
            genres, {"OC", "VOLT", "NICHE", "EXQUISITE", "EXP"})


class TestBridgeFrozenFidelity(unittest.TestCase):
    """Замороженные партии не меняют POS/NEG от новых данных гардов:
    prop_guards — отдельная секция negative-base, base_units не тронуты."""

    def test_prop_guards_absent_from_frozen_neg(self):
        text, _ = ex.build_bridge("T5-43")
        for guard in ("handheld bell", "hairbrush", "handheld comb"):
            self.assertNotIn(guard, text)

    def test_expected_order_matches_contract_slots(self):
        """Все 33 слота контракта доезжают в мост — никто не потерян."""
        contract = json.loads(
            (ROOT / "batches" / "T5-43" / "contract.json").read_text(encoding="utf-8"))
        _, expected = ex.build_bridge("T5-43")
        contract_ids = {s["id"] for s in contract["slots"]}
        bridge_ids = {s["id"] for s in expected["slots"]}
        self.assertEqual(contract_ids, bridge_ids)


class TestBridgeMarkerListSync(unittest.TestCase):
    """Единый список служебных маркеров (F8-в, аудит 2026-12-09): списки
    экспортёра и верификатора дрейфовали 7-vs-4 — новая мета, пойманная
    экспортёром, могла пройти верификатор. Теперь список несёт сам
    expected.json: экспортёр пишет, верификатор (verify_bridge.ts) читает."""

    def test_expected_carries_forbidden_markers(self):
        for b in ("T5-43", "T5-42-beta"):
            with self.subTest(batch=b):
                _, expected = ex.build_bridge(b)
                self.assertEqual(expected.get("forbidden_markers"),
                                 list(ex.FORBIDDEN_MARKERS), b)

    def test_self_check_catches_injected_marker(self):
        text, _ = ex.build_bridge("T5-43")
        poisoned = text.replace("POS:\n", "POS:\nGATE REPORT ", 1)
        problems = ex.self_check(poisoned)
        self.assertTrue(any("маркер" in p and "GATE REPORT" in p
                            for p in problems), problems)


class TestBridgeHeaderVsPayloadMarkers(unittest.TestCase):
    """Шапка моста ≠ полезная нагрузка слотов (доставка T5-48, 2026-12-12).

    target_style партии T5-48 легально содержит слово «advisory» («заявка ≠
    advisory ≠ факт», ADDENDUM №6 PART 5) — это мета батча в ШАПКЕ файла
    моста, а не служебное поле, утёкшее в буфер POS/NEG. Самопроверка
    экспортёра выравнена под паритет-верификатор (verify_bridge.ts проверяет
    маркеры только в POS/NEG слотов): маркеры ищутся в области слотов — от
    первого делителя секций, шапка не входит в область."""

    def _payload_split(self, text: str) -> tuple[str, str]:
        first_divider = re.search(r"═{3,}", text)
        self.assertTrue(first_divider, "в мосте есть делители секций")
        return text[:first_divider.start()], text[first_divider.start():]

    def test_t548_export_passes_with_advisory_in_header(self):
        """Прецедент: слово «advisory» в шапке не ломает доставку T5-48."""
        text, _ = ex.build_bridge("T5-48")
        header, _payload = self._payload_split(text)
        self.assertIn("advisory", header.lower(),
                      "T5-48: слово живёт в шапке (target_style)")
        self.assertEqual(ex.self_check(text), [], "T5-48: self_check")

    def test_t548_payload_clean_of_forbidden_markers(self):
        """Область слотов T5-48 чиста от служебных маркеров."""
        text, _ = ex.build_bridge("T5-48")
        _header, payload = self._payload_split(text)
        for marker in ex.FORBIDDEN_MARKERS:
            self.assertNotIn(marker, payload, f"маркер «{marker}» в payload")

    def test_advisory_in_slot_payload_still_refused(self):
        """Тот же маркер в ПОЛЕЗНОЙ НАГРУЗКЕ слота — по-прежнему отказ."""
        text, _ = ex.build_bridge("T5-48")
        poisoned = text.replace("POS:\n", "POS:\nadvisory ", 1)
        self.assertIn("advisory", poisoned.split("POS:\n", 1)[1][:40],
                      "инъекция попала в payload после первого POS")
        problems = ex.self_check(poisoned)
        self.assertTrue(any("advisory" in p for p in problems), problems)


class TestBridgeSfwAlphabet(unittest.TestCase):
    """Доставка T5-50 (2026-12-14): первая V2-партия с честными SFW-слотами.

    Алфавит моста расширен SFW (LEGACY_RATINGS); парсер прилавка получает
    SFW оверлеем tools/overlay_sfw_rating.py в runtime-копию (снимок
    thread5/ READ ONLY не редактируется). Тир-расклад — ровно заявке
    партии: 10 R+ / 16 R / 1 PG-13 / 6 SFW; X — 0 (X не целевой)."""

    def test_t550_self_check_passes(self):
        text, _ = ex.build_bridge("T5-50")
        self.assertEqual(ex.self_check(text), [], "T5-50: self_check")

    def test_t550_rating_distribution(self):
        _, expected = ex.build_bridge("T5-50")
        ratings = {s["rating"] for s in expected["slots"]}
        self.assertEqual(ratings, {"R+", "R", "PG-13", "SFW"},
                         "T5-50: честный расклад без X")
        counts: dict[str, int] = {}
        for s in expected["slots"]:
            counts[s["rating"]] = counts.get(s["rating"], 0) + 1
        self.assertEqual(counts, {"R": 16, "R+": 10, "SFW": 6, "PG-13": 1},
                         "T5-50: 10 R+ / 16 R / 1 PG-13 / 6 SFW")

    def test_sfw_in_legacy_alphabet(self):
        """SFW — легальный тир прилавка с доставки T5-50 (тихие сцены)."""
        self.assertIn("SFW", ex.LEGACY_RATINGS)

    def test_sfw_overlay_patches_and_is_idempotent(self):
        """Оверлей SFW применяет ровно задокументированные якоря и
        идемпотентен при повторном применении (механизм — как R+ Lab)."""
        ov = importlib.import_module("tools.overlay_sfw_rating")
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp)
            pdir = app / "src/lib/t5"
            pdir.mkdir(parents=True)
            cdir = app / "src/components/t5"
            cdir.mkdir(parents=True)
            snap_parse = (ROOT / "thread5/src/lib/t5/parse.ts").read_text(
                encoding="utf-8")
            snap_bits = (ROOT / "thread5/src/components/t5/bits.tsx"
                         ).read_text(encoding="utf-8")
            (pdir / "parse.ts").write_text(snap_parse, encoding="utf-8")
            (cdir / "bits.tsx").write_text(snap_bits, encoding="utf-8")
            # первый прогон — патч применён по якорям
            self.assertTrue(ov._patch_file(
                app, ov.PARSE_PATH, ov.PARSE_ANCHOR_NEW, ov._patch_parse))
            self.assertTrue(ov._patch_file(
                app, ov.BITS_PATH, ov.BITS_ENTRY, ov._patch_bits))
            patched_parse = (pdir / "parse.ts").read_text(encoding="utf-8")
            patched_bits = (cdir / "bits.tsx").read_text(encoding="utf-8")
            self.assertIn(ov.PARSE_ANCHOR_NEW, patched_parse)
            self.assertIn("'SFW': 't5-badge--mint'", patched_bits)
            # снимок не тронут (патч — только в копии)
            self.assertEqual((ROOT / "thread5/src/lib/t5/parse.ts").read_text(
                encoding="utf-8"), snap_parse)
            # второй прогон — skip, содержимое не меняется (идемпотентность)
            self.assertTrue(ov._patch_file(
                app, ov.PARSE_PATH, ov.PARSE_ANCHOR_NEW, ov._patch_parse))
            self.assertTrue(ov._patch_file(
                app, ov.BITS_PATH, ov.BITS_ENTRY, ov._patch_bits))
            self.assertEqual((pdir / "parse.ts").read_text(
                encoding="utf-8"), patched_parse)
            self.assertEqual((cdir / "bits.tsx").read_text(
                encoding="utf-8"), patched_bits)


if __name__ == "__main__":
    unittest.main()
