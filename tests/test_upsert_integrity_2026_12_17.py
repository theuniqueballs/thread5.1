#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tests/test_upsert_integrity_2026_12_17.py — целостность render
observations при upsert (директива THREAD5.1 POST-INTEGRATION CLOSEOUT,
2026-12-17, PART 4).

Вопрос closeout: upsert_render_observations() сохраняет старые записи
других партий через Python-объекты, после чего
save_render_observations() пересериализует секцию render_observations
через json.dumps. Сохранность ДАННЫХ и буквальная побайтовая идентичность
СЕРИАЛИЗАЦИИ — разные свойства; тест фиксирует оба раздельно.

Гарантии (реальный стор data/calibration.json только читается; записи
идут во временные копии через подмену lab.CALIBRATION_STORE):
  §1 инвентарь: 198 наблюдений = 33×6 (T5-47/48/49/50/52/55 — инжест
     T5-55 — директива T5-55 POST-RENDER FORENSIC AUDIT, 2026-12-20);
     старые 165 целы; дубликатов (batch_id, slot_id) нет; прочие секции
     стора (scenarios и др.) на месте;
  §2 идемпотентность: повторный upsert тех же 33 записей T5-52 —
     итоговый файл байт-в-байт совпадает с исходным;
  §3 сценарий добавления: upsert записи НОВОЙ партии — все существующие
     записи (а) семантически равны (равенство разобранных объектов),
     (б) сериализованный текст каждой старой записи не изменился,
     (в) префикс файла до секции — байт-в-байт, (г) прочие секции равны.

Нюанс для документации: байт-идентичность старых записей — следствие
детерминированной пересериализации (порядок ключей разбора + те же
настройки json.dumps), а не raw-byte механизма; контракт функции —
сохранность данных. Тест защищает оба свойства от регрессии.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402

STORE = ROOT / "data" / "calibration.json"


def _record_slices(text: str) -> list[str]:
    """Сериализованный текст каждой записи секции render_observations."""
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


class TestUpsertIntegrity(unittest.TestCase):

    def setUp(self):
        self._orig_store = lab.CALIBRATION_STORE
        self.orig_text = STORE.read_text(encoding="utf-8")
        self.orig_data = json.loads(self.orig_text)
        self.obs = self.orig_data.get("render_observations", [])

    def tearDown(self):
        lab.CALIBRATION_STORE = self._orig_store

    def _temp_copy(self, td) -> Path:
        tmp = Path(td) / "calibration.json"
        tmp.write_text(self.orig_text, encoding="utf-8")
        lab.CALIBRATION_STORE = tmp
        return tmp

    def test_inventory_198_no_duplicates(self):
        """§1: 198 наблюдений, ровно 33×6 по партиям T5-47/48/49/50/52/55
        (инжест T5-55 — директива 2026-12-20); старые 165 целы;
        дубликатов (batch,slot) нет; прочие секции на месте."""
        by_batch: dict[str, int] = {}
        keys = set()
        for o in self.obs:
            by_batch[o["batch_id"]] = by_batch.get(o["batch_id"], 0) + 1
            keys.add((o["batch_id"], o["slot_id"]))
        self.assertEqual(len(self.obs), 198)
        self.assertEqual(
            by_batch,
            {"T5-47": 33, "T5-48": 33, "T5-49": 33, "T5-50": 33,
             "T5-52": 33, "T5-55": 33},
        )
        self.assertEqual(len(keys), 198)  # дубликатов нет
        for key in ("scenarios", "schema", "purpose", "source"):
            self.assertIn(key, self.orig_data,
                          f"секция {key} пропала из калибровочного стора")

    def test_reingest_t5_52_idempotent_byte_identical(self):
        """§2: повторный upsert тех же 33 записей T5-52 — итоговый файл
        байт-в-байт совпадает с исходным (детерминированная сериализация)."""
        t52 = [o for o in self.obs if o["batch_id"] == "T5-52"]
        self.assertEqual(len(t52), 33)
        with tempfile.TemporaryDirectory() as td:
            tmp = self._temp_copy(td)
            res = lab.upsert_render_observations(t52)
            self.assertEqual(res["updated"], 33)
            self.assertEqual(res["added"], 0)
            self.assertEqual(tmp.read_text(encoding="utf-8"), self.orig_text)

    def test_append_new_batch_preserves_old_records(self):
        """§3: upsert записи НОВОЙ партии — все 198 существующих записей
        сохранены и семантически (равенство объектов), и байт-в-байт
        (сериализованный текст записи не изменился); префикс файла и
        прочие секции целы."""
        t52 = [o for o in self.obs if o["batch_id"] == "T5-52"]
        synthetic = json.loads(json.dumps(t52[0]))
        synthetic["batch_id"] = "T5-VERIFY"
        synthetic["slot_id"] = "P99"
        n = len(self.obs)
        with tempfile.TemporaryDirectory() as td:
            tmp = self._temp_copy(td)
            res = lab.upsert_render_observations([synthetic])
            self.assertEqual(res["added"], 1)
            self.assertEqual(res["updated"], 0)
            after_text = tmp.read_text(encoding="utf-8")
            after_data = json.loads(after_text)
            after_obs = after_data.get("render_observations", [])
            self.assertEqual(len(after_obs), n + 1)
            # (а) семантическое равенство всех старых
            self.assertTrue(all(a == b for a, b in zip(after_obs[:n], self.obs)))
            # (б) байтовое равенство сериализации старых записей
            self.assertEqual(_record_slices(self.orig_text),
                            _record_slices(after_text)[:n])
            # (в) префикс до секции — байт-в-байт (сценарии/фикстуры/стиль)
            prefix = self.orig_text[:self.orig_text.index(lab.RENDER_OBS_SECTION)]
            self.assertTrue(after_text.startswith(prefix))
            # (г) прочие секции равны
            other = {k: v for k, v in after_data.items()
                     if k != "render_observations"}
            self.assertEqual(
                other, {k: v for k, v in self.orig_data.items()
                        if k != "render_observations"})

    def test_upsert_rejects_duplicate_keys_in_payload(self):
        """Дубли (batch_id, slot_id) внутри одного payload отклоняются —
        дублей в стор не заводится."""
        t52 = [o for o in self.obs if o["batch_id"] == "T5-52"]
        dup = json.loads(json.dumps(t52[0]))
        with self.assertRaises(ValueError):
            lab.upsert_render_observations([t52[0], dup])


if __name__ == "__main__":
    unittest.main()
