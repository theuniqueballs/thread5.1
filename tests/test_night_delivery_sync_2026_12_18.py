# -*- coding: utf-8 -*-
"""Регрессионные тесты ночи 3.0, стадия 2/3 (2026-12-18): синхронность
доставочного пакета и маркеров V2-STATE.

Два класса дефектов, закрытых ночью (прецедент механики стадии 2 —
«на каждый класс дефекта — регрессионный тест»):

§1 Delivery-пакет активной партии. T5-54 была доставлена без
rating-table.md (пробел данных; канон T5-46…53 — таблица коммитится
в пакете партии до рендер-прохода, прецедент T5-53 72069e9) и без
verdicts.md (закрыт стадией 1, 6cb66eb). Инвариант: последняя партия
в counter_batches несёт полный пакет — contract, gate-report, receipt,
verdicts.md (пустой шаблон), rating-table.md.

§2 Синхронность маркеров V2-STATE. Два факта ушли от реальности:
(a) rplus_lab.status не упоминал канон Коула, хотя аудит 1/3
(2026-12-18 §3) заявил «+ CANON COLE A1–A34» как факт — маркер
догнан стадией 2 (добавление в строку статуса, аддитивно);
(b) counter_batches_note cites sha исходной сборки T5-54
(1fee4de487bf3bed), в то время как жанр-фикс 5a365c7 пересобрал
партию (a74b3f97e09f97ca) — маркер объявляет себя «единой правдой
для tools/run_ui.sh и регресс-тестов». Инвариант: квитанция последней
партии прилавка цитируется в counter_batches_note; канон-фикстуры
(canon.json) отражены в rplus_lab.status.

Не тестируется здесь (вне скоупа): пересборка партий (запрещена),
содержимое вердиктов (авторское), исторические партии (только
последняя в counter_batches — инвариант доставки).
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _state() -> dict:
    return json.loads((ROOT / "V2-STATE.json").read_text(encoding="utf-8"))


def _latest_counter() -> str:
    batches = _state()["counter_batches"]
    return batches[-1]


class TestDeliveryPackageCompleteness(unittest.TestCase):
    """§1: активная партия прилавка несёт полный доставочный пакет."""

    REQUIRED = ("contract.json", "gate-report.md", "receipt.json",
                "verdicts.md", "rating-table.md")

    def test_latest_counter_batch_has_full_package(self):
        batch = _latest_counter()
        for name in self.REQUIRED:
            with self.subTest(batch=batch, file=name):
                self.assertTrue((ROOT / "batches" / batch / name).exists(),
                                f"{batch}: нет {name} в доставочном пакете")

    def test_verdicts_template_has_zero_labels(self):
        """Шаблон вердиктов — пустой (0 меток; рендер-проход за автором)."""
        batch = _latest_counter()
        text = (ROOT / "batches" / batch / "verdicts.md").read_text(
            encoding="utf-8")
        marked = [ln for ln in text.splitlines()
                  if ln.strip().startswith(("- [x]", "* [x]", "- [X]"))]
        self.assertEqual(marked, [], "верdict-шаблон содержит метки")

    def test_rating_table_covers_all_slots(self):
        """Таблица покрывает все слоты партии ровно по одному разу."""
        batch = _latest_counter()
        contract = json.loads(
            (ROOT / "batches" / batch / "contract.json").read_text(
                encoding="utf-8"))
        slots = {s["id"] for s in contract["slots"]}
        table = (ROOT / "batches" / batch / "rating-table.md").read_text(
            encoding="utf-8")
        import re
        rows = set(re.findall(r"^\|\s*(P\d\d)\s*\|", table, re.M))
        self.assertEqual(rows, slots,
                         "rating-table.md не покрывает слоты контракта")


class TestV2StateMarkerSync(unittest.TestCase):
    """§2: маркеры V2-STATE не отстают от документированной реальности."""

    def test_rplus_lab_marker_mentions_canon_cole(self):
        state = _state()
        canon_path = ROOT / "data" / "rplus-calibration" / "canon.json"
        self.assertTrue(canon_path.exists(),
                        "canon.json отсутствует — маркер проверять нечему")
        canon = json.loads(canon_path.read_text(encoding="utf-8"))
        status = state["rplus_lab"]["status"]
        self.assertIn("CANON COLE", status,
                      "rplus_lab.status не отражает канон Коула")
        self.assertIn(canon["version"], status,
                      "rplus_lab.status не называет версию canon.json")
        # состав канона: A-механики / условия / отрицания — из данных
        self.assertEqual(len(canon["techniques"]), 34)
        self.assertEqual(len(canon["conditional"]), 6)
        self.assertEqual(len(canon["no_list"]), 9)

    def test_counter_note_cites_current_receipt_sha(self):
        """Квитанция последней партии прилавка цитируется в маркере.

        Дефект-источник: жанр-фикс 5a365c7 пересобрал T5-54
        (1fee4de487bf3bed → a74b3f97e09f97ca), маркер остался на
        исходном sha.
        """
        state = _state()
        batch = _latest_counter()
        receipt = json.loads(
            (ROOT / "batches" / batch / "receipt.json").read_text(
                encoding="utf-8"))
        sha = receipt["sha256"]
        note = state["counter_batches_note"]
        self.assertIn(batch, note, f"{batch} не упомянут в маркере")
        self.assertIn(sha, note,
                      f"counter_batches_note не цитирует актуальный sha "
                      f"квитанции {batch} ({sha})")


if __name__ == "__main__":
    unittest.main()
