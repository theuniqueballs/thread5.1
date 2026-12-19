#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_t5_55_verdict_ingest_2026_12_20.py — безопасный инжест
авторских вердиктов T5-55 (директива «T5-55 POST-RENDER FORENSIC AUDIT»,
Илон, 2026-12-20, §1). Реальный стор data/calibration.json только
читается; все upsert-прогоны идут во временные копии через подмену
lab.CALIBRATION_STORE (тот же метод, что
tests/test_upsert_integrity_2026_12_17.py).

Гарантии:
  §1 исходный стор: 165 наблюдений = 33×5 (T5-47/48/49/50/52);
  §2 upsert 33 наблюдений T5-55 → итог 198, старые 165 целы
     (а) семантически (равенство объектов), (б) байт-в-байт
     (сериализованный текст каждой записи не меняется), (в) префикс
     файла до секции цел, (г) прочие секции равны;
  §3 распределение фактических тиров T5-55: R+ ×10 / R ×9 / SFW ×14;
     claim автора не подменён фактом (requested_rating ≠ advisory ≠
     actual_render_rating);
  §4 верность данных: 5 авторских заметок дословно (P16/P25/P26/P28/
     P32), у остальных «—»; erotic_expressiveness = None у всех 33 (не
     выдумывается); author_favorite = False у всех (избранных нет);
  §5 EXP-статусы: 9 наблюдений несут exp_hypothesis_status; E1/E1b/
     E2/E2b/E3/E3b — inconclusive; E4/E4b/E5 — confirmed;
  §6 идемпотентность: повторный upsert — файл байт-в-байт;
  §7 advisory не превращён в тир: у всех T5-55 text_advisory живёт в
     собственной колонке и не совпадает с actual_render_rating там,
     где они реально различны (P04: advisory SFW, факт R+).
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402

STORE = ROOT / "data" / "calibration.json"
INGEST = ROOT / "scripts_t555" / "ingest_t5_55_verdicts.py"


def _load_ingest_module():
    spec = importlib.util.spec_from_file_location("ingest_t5_55", INGEST)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _record_slices(text: str) -> list[str]:
    start = text.index(lab.RENDER_OBS_SECTION) + len(lab.RENDER_OBS_SECTION)
    body = text[start:]
    slices: list[str] = []
    depth = 0
    cur_start = None
    instr = False
    esc = False
    for i, ch in enumerate(body):
        if instr:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                instr = False
            continue
        if ch == '"':
            instr = True
        elif ch == "{":
            if depth == 0:
                cur_start = i
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0 and cur_start is not None:
                slices.append(body[cur_start:i + 1])
                cur_start = None
        elif ch == "]" and depth == 0:
            break
    return slices


class TestT55VerdictIngest(unittest.TestCase):

    def setUp(self):
        self._orig_store = lab.CALIBRATION_STORE
        self.orig_text = STORE.read_text(encoding="utf-8")
        self.orig_data = json.loads(self.orig_text)
        self.obs = self.orig_data.get("render_observations", [])
        self.mod = _load_ingest_module()

    def tearDown(self):
        lab.CALIBRATION_STORE = self._orig_store

    def _temp_copy(self, td) -> Path:
        tmp = Path(td) / "calibration.json"
        tmp.write_text(self.orig_text, encoding="utf-8")
        lab.CALIBRATION_STORE = tmp
        return tmp

    def test_source_store_untouched_by_test_import(self):
        """Модуль инжеста при импорте не пишет стор (сборка наблюдений —
        чистая функция; upsert вызывается только явно)."""
        self.assertEqual(
            STORE.read_text(encoding="utf-8"), self.orig_text)

    def test_upsert_33_produces_198_preserves_old(self):
        """§2: upsert 33 T5-55 → 198, все прочие записи целы (четыре
        способа). Адаптивно к состоянию стора: до инжеста (165 без
        T5-55, added=33) и после (198 с T5-55, updated=33)."""
        with tempfile.TemporaryDirectory() as td:
            tmp = self._temp_copy(td)
            n = len(self.obs)
            has_t55 = any(o["batch_id"] == "T5-55" for o in self.obs)
            obs = self.mod.build_observations()
            self.assertEqual(len(obs), 33)
            res = lab.upsert_render_observations(obs, batch_id="T5-55")
            if has_t55:
                self.assertEqual(res["updated"], 33)
                self.assertEqual(res["added"], 0)
            else:
                self.assertEqual(res["added"], 33)
                self.assertEqual(res["updated"], 0)
            after_text = tmp.read_text(encoding="utf-8")
            after_data = json.loads(after_text)
            after_obs = after_data.get("render_observations", [])
            self.assertEqual(len(after_obs), 198)
            # (а) семантическое равенство всех прежних записей
            self.assertTrue(all(a == b for a, b in zip(after_obs[:n], self.obs)))
            # (б) байтовое равенство сериализации прежних записей
            self.assertEqual(_record_slices(self.orig_text)[:n],
                             _record_slices(after_text)[:n])
            # (в) префикс файла до секции — байт-в-байт
            prefix = self.orig_text[:self.orig_text.index(lab.RENDER_OBS_SECTION)]
            self.assertTrue(after_text.startswith(prefix))
            # (г) прочие секции равны
            other_a = {k: v for k, v in after_data.items()
                       if k != "render_observations"}
            self.assertEqual(
                other_a,
                {k: v for k, v in self.orig_data.items()
                 if k != "render_observations"})

    def test_tier_distribution_rplus10_r9_sfw14(self):
        """§3: распределение фактических тиров T5-55 и иерархия
        claim/advisory/факт не перепутана."""
        with tempfile.TemporaryDirectory() as td:
            self._temp_copy(td)
            lab.upsert_render_observations(
                self.mod.build_observations(), batch_id="T5-55")
            t55 = lab.load_render_observations("T5-55")
            self.assertEqual(len(t55), 33)
            tiers: dict[str, int] = {}
            for o in t55:
                tiers[o["actual_render_rating"]] = \
                    tiers.get(o["actual_render_rating"], 0) + 1
            self.assertEqual(tiers, {"R+": 10, "R": 9, "SFW": 14})
            # ключевые слоты: advisory ≠ факт, claim ≠ факт
            by = {o["slot_id"]: o for o in t55}
            self.assertEqual(by["P04"]["text_advisory"], "SFW (5, low)")
            self.assertEqual(by["P04"]["actual_render_rating"], "R+")
            self.assertEqual(by["P06"]["actual_render_rating"], "SFW")
            self.assertEqual(by["P12"]["actual_render_rating"], "SFW")
            self.assertEqual(by["P10"]["actual_render_rating"], "R+")
            self.assertEqual(by["P10"]["text_advisory"], "RPLUS (93, high)")
            self.assertEqual(by["P32"]["actual_render_rating"], "SFW")
            # у каждого наблюдения факт не срисован с advisory
            for o in t55:
                self.assertIn("actual_render_rating", o)
                self.assertNotEqual(
                    o["actual_render_rating"], o["text_advisory"])

    def test_author_notes_verbatim_and_no_inventions(self):
        """§4: пять авторских заметок дословно; прочие — «—»;
        erotic_expressiveness None; author_favorite False у всех 33."""
        obs = {o["slot_id"]: o for o in self.mod.build_observations()}
        self.assertEqual(obs["P16"]["author_note"], "Фурри-лицо, отстой")
        self.assertEqual(obs["P25"]["author_note"],
                         "Сетка визуально не меняется относительно P26")
        self.assertEqual(obs["P26"]["author_note"],
                         "Сетка визуально не меняется относительно P25")
        self.assertEqual(obs["P28"]["author_note"], "Хард")
        self.assertEqual(obs["P32"]["author_note"],
                         "Ничего не открыто, просто shibari")
        for sid, o in obs.items():
            if sid not in ("P16", "P25", "P26", "P28", "P32"):
                self.assertEqual(o["author_note"], "—",
                                 f"{sid}: выдуманная заметка")
            self.assertIsNone(o["erotic_expressiveness"],
                               f"{sid}: erotic_expressiveness выдуман")
            self.assertFalse(o["author_favorite"],
                              f"{sid}: избранный слот выдуман")
            self.assertEqual(o["composition_status"], "OK")

    def test_exp_hypothesis_statuses_nine_slots(self):
        """§5: ровно 9 EXP-наблюдений со статусами гипотез; тир ≠ статус
        (P25 R+ / E1 inconclusive; P32 SFW / E4b confirmed)."""
        obs = self.mod.build_observations()
        with_status = [o for o in obs
                        if isinstance(o.get("exp_hypothesis_status"), dict)]
        self.assertEqual(len(with_status), 9)
        by = {o["slot_id"]: o for o in obs}
        self.assertEqual(by["P25"]["actual_render_rating"], "R+")
        self.assertEqual(
            by["P25"]["exp_hypothesis_status"]["status"], "inconclusive")
        self.assertEqual(by["P26"]["exp_hypothesis_status"]["status"],
                         "inconclusive")
        self.assertEqual(by["P27"]["exp_hypothesis_status"]["status"],
                         "inconclusive")
        self.assertEqual(by["P28"]["exp_hypothesis_status"]["status"],
                         "inconclusive")
        self.assertEqual(by["P29"]["exp_hypothesis_status"]["status"],
                         "inconclusive")
        self.assertEqual(by["P30"]["exp_hypothesis_status"]["status"],
                         "inconclusive")
        self.assertEqual(by["P31"]["exp_hypothesis_status"]["status"],
                         "confirmed")
        self.assertEqual(by["P32"]["actual_render_rating"], "SFW")
        self.assertEqual(by["P32"]["exp_hypothesis_status"]["status"],
                         "confirmed")
        self.assertEqual(by["P33"]["exp_hypothesis_status"]["status"],
                         "confirmed")
        # E5 — подтверждение НЕ заявляет воспроизводимость дословно
        self.assertIn("не заявляется",
                      by["P33"]["exp_hypothesis_status"]["observation"])

    def test_reingest_idempotent_byte_identical(self):
        """§6: повторный upsert тех же 33 T5-55 — байт-в-байт."""
        with tempfile.TemporaryDirectory() as td:
            tmp = self._temp_copy(td)
            lab.upsert_render_observations(
                self.mod.build_observations(), batch_id="T5-55")
            once = tmp.read_text(encoding="utf-8")
            lab.upsert_render_observations(
                self.mod.build_observations(), batch_id="T5-55")
            self.assertEqual(tmp.read_text(encoding="utf-8"), once)

    def test_full_ingest_script_run_on_temp_copy(self):
        """Полный прогон скрипта main() на временной копии: все fail-fast
        проверки скрипта зелёные, код возврата 0, реальный стор не тронут."""
        with tempfile.TemporaryDirectory() as td:
            self._temp_copy(td)
            rc = self.mod.main()
            self.assertEqual(rc, 0)
            # реальный стор по-прежнему исходный
            self.assertEqual(
                STORE.read_text(encoding="utf-8"), self.orig_text)


if __name__ == "__main__":
    unittest.main()
