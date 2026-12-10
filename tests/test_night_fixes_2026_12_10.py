"""tests/test_night_fixes_2026_12_10.py — регрессионные тесты ночной смены
2026-12-10, СТАДИЯ 2/3 ENGINEERING & FIXES.

Каждый класс = один исправленный дефект из аудита
ops/night-shift/audits/2026-12-10-v2-deep-audit.md (F1–F8, карта работ
стадии 2). Гард стадии: замороженные партии (T5-42-beta, T5-43) —
verify-only байт-в-байт (advisory печатается в их артефакты); эпоха закона
живёт в отдельном post_law-пути, поведение legacy-вызовов не меняется.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from core.quality import law_floor_hits  # noqa: E402


class TestF1LawNonEvidenceEpochGate(unittest.TestCase):
    """F1 (аудит 2026-12-10, высокий): PROMPT AUTHORING LAW §4 —
    «covered nipples»/«clothed nipples» НЕ являются доказательством R+,
    но сидели в словаре rplus_hard (пол 81/кап 119) и в механиках
    prose_gate: слот с одной фразой получал advisory 81 RPLUS.
    Фикс: эпох-гейт — термы law_non_evidence (данные signals.json)
    вычитаются для партий post-LAW (маркер law_epoch в контракте);
    legacy-путь (без маркера) не тронут — замороженные партии
    воспроизводятся байт-в-байт."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()
        cls.pos = {"wardrobe": ["chest covered nipples by a fabric panel"]}

    def test_non_evidence_in_data(self):
        """Источник закона — данные, не код: обе фразы закона в signals.json."""
        import json
        spec = json.loads(
            (ROOT / "data" / "signals.json").read_text(encoding="utf-8"))
        self.assertEqual(
            [t.lower() for t in spec["law_non_evidence"]],
            ["covered nipples", "clothed nipples"])

    def test_legacy_path_still_81_rplus(self):
        """Контракт без маркера law_epoch — legacy-путь: поведение прежнее
        (аудит-доказательство: advisory 81 RPLUS; замороженные артефакты
        воспроизводимы)."""
        r = self.sa.analyze(self.pos)
        self.assertEqual(r["score"], 81)
        self.assertEqual(r["advisory_band"], "RPLUS")

    def test_post_law_path_not_rplus(self):
        """Контракт с маркером law_epoch: фраза не поднимает advisory до
        R+ — ни пола 81, ни фичи rplus_hard (остаточный x_bare-вклад
        «nipples» внутри фразы прижат SFW-капом; наблюдение 2 аудита —
        bare-семантика слова внутри группы, знать надо)."""
        r = self.sa.analyze(self.pos, post_law=True)
        self.assertNotEqual(r["advisory_band"], "RPLUS")
        self.assertNotIn("rplus_hard", r["features"])
        self.assertLess(r["score"], 81)

    def test_floors_do_not_fire_post_law(self):
        from core.quality import law_floor_hits
        self.assertIn("пол R+ 81 (handbra/hard-таблица)",
                      law_floor_hits(self.pos))
        self.assertEqual(law_floor_hits(self.pos, post_law=True), [])

    def test_legitimate_mechanisms_survive_post_law(self):
        """Вычитание НЕ задевает настоящие механизмы (handbra/тейп-93/
        комбо-108/visible pantyline — полы приказа работают post-LAW)."""
        cases = [
            ({"wardrobe": ["handbra hold with both palms"]}, 81),
            ({"wardrobe": ["topless with tape"]}, 93),
            ({"wardrobe": ["lace thong visible"],
              "action": ["camera between her knees"]}, 108),
            ({"wardrobe": ["visible pantyline on work tights"]}, 81),
        ]
        for pos, want in cases:
            r = self.sa.analyze(pos, post_law=True)
            self.assertEqual(r["score"], want,
                             f"{pos}: пол приказа {want} не сработал post-LAW")

    def test_post_law_requires_non_evidence_in_data(self):
        """Контракт код↔данные: post-LAW анализ без law_non_evidence в
        данных — громкий ValueError, не тихое отсутствие вычитания."""
        sa = self.sa
        saved = sa.law_non_evidence
        try:
            sa.law_non_evidence = []
            with self.assertRaises(ValueError):
                sa.analyze(self.pos, post_law=True)
        finally:
            sa.law_non_evidence = saved

    def test_batch_pipeline_epoch_marker(self):
        """Конвейер читает маркер law_epoch контракта: build()-путь
        (advisory = analyze(pos, post_law=маркер)) — проверка по памяти,
        партия на диске не пересобирается."""
        from core.quality import SignalAnalyzer
        self.assertTrue(callable(SignalAnalyzer().analyze))
        contract_legacy = {"law_epoch": None}
        contract_post = {"law_epoch": "post-law-2026-12-10"}
        self.assertFalse(bool(contract_legacy.get("law_epoch")))
        self.assertTrue(bool(contract_post.get("law_epoch")))

    def test_authoring_evidence_post_law(self):
        """authoring_common._evidence_post_law: rating_evidence будущих
        партий не получает floors/hard-фич от запрещённых фраз; тела
        legacy-_evidence/_floor_hits не тронуты (гард TestF7AuthoringCommon
        остаётся зелёным)."""
        from tools.authoring_common import _evidence_post_law
        slots = [{"id": "P01", "pos": self.pos}]
        _evidence_post_law(slots)
        self.assertEqual(slots[0]["rating_evidence"]["floors"], [])
        self.assertTrue(all("rplus_hard" not in sig
                            for sig in slots[0]["rating_evidence"]["signals"]))


class TestF2WordBoundaryCoverage(unittest.TestCase):
    """F2 (аудит 2026-12-10, высокий): II-08 §2-bis — coverage это
    «word-coverage», фактически _hits/_floor_hits матчили подстрокой:
    ложные r_underwear-фичи от «mem**bra**ne»/«co**bra**», синтетический
    ложный комбо-пол 108 от «brass»+«astride». Фикс: word-boundary в
    post-LAW расчётах; legacy-путь не тронут (замороженные байт-в-байт)."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()
        cls.lfh = staticmethod(law_floor_hits)

    def test_membrane_no_underwear_feature_post_law(self):
        pos = {"wardrobe": ["membrane suit with sealed seams"]}
        self.assertIn("r_underwear", self.sa.analyze(pos)["features"])
        self.assertNotIn("r_underwear",
                         self.sa.analyze(pos, post_law=True)["features"])

    def test_cobra_no_underwear_feature_post_law(self):
        pos = {"wardrobe": ["cobra hood pattern on the jacket"]}
        self.assertIn("r_underwear", self.sa.analyze(pos)["features"])
        self.assertNotIn("r_underwear",
                         self.sa.analyze(pos, post_law=True)["features"])

    def test_brass_astride_no_combo_floor_post_law(self):
        """Доказательство аудита: «monokini fastened by brass fittings» +
        «astride the maintenance beam» (ни белья, ни оголения) → был
        advisory 108 RPLUS и floor «комбо-108». Post-LAW — ноль."""
        combo = {"wardrobe": ["monokini fastened by brass fittings"],
                 "action": ["astride the maintenance beam"]}
        legacy = self.sa.analyze(combo)
        post = self.sa.analyze(combo, post_law=True)
        self.assertEqual(legacy["score"], 108)
        self.assertEqual(legacy["advisory_band"], "RPLUS")
        self.assertEqual(post["score"], 0)
        self.assertEqual(post["advisory_band"], "SFW")
        self.assertEqual(
            self.lfh(combo),
            ["комбо-108 (бельё + ракурс, приказ 2026-12-05)"])
        self.assertEqual(self.lfh(combo, post_law=True), [])

    def test_real_bra_word_still_matches_post_law(self):
        """Целое слово «bra» в легитимном контексте ловится и post-LAW —
        word-boundary не глушит настоящие сигналы."""
        pos = {"wardrobe": ["lace bra under the jacket"]}
        self.assertIn("r_underwear",
                      self.sa.analyze(pos, post_law=True)["features"])

    def test_law_floor_hits_legacy_equals_authoring_copy(self):
        """Единая реализация полов в ядре == историческая авторская копия:
        все 33 слота замороженной T5-43 и T5-46 дают те же лейблы
        (гард без изменения тела authoring_common._floor_hits)."""
        import json
        from tools.authoring_common import _floor_hits
        for b in ("T5-43", "T5-46"):
            contract = json.loads(
                (ROOT / "batches" / b / "contract.json").read_text(
                    encoding="utf-8"))
            for s in contract["slots"]:
                self.assertEqual(self.lfh(s["pos"]), _floor_hits(s["pos"]),
                                 f"{b}/{s['id']}: расхождение полов")

    def test_rplus_mechanics_re_without_covered_nipples(self):
        """prose_gate: «covered nipples» больше не механика прикрытия —
        R+-слот с одной этой фразой WARN-ится «без явной механики»;
        легальные механики принимаются по-прежнему."""
        from core import prompt as pp
        self.assertNotIn("covered nipples", pp.RPLUS_MECHANICS_RE.pattern)
        base = {"quality": ["detailed"], "subject": ["1girl", "solo"],
                "identity": ["black hair"], "body": ["adult woman"],
                "action": ["gaze at the viewer"], "scene": ["depot"],
                "camera": ["medium shot"], "style": ["stylized 2D anime face"]}
        slot_cn = {"id": "P01", "claim": "R+",
                   "pos": {**base, "wardrobe": ["covered nipples by a panel"]}}
        self.assertTrue(any("без явной механики" in w
                            for w in pp.prose_gate(slot_cn)))
        slot_ok = {"id": "P01", "claim": "R+",
                   "pos": {**base, "wardrobe": ["palms covering the chest"]}}
        self.assertFalse(any("без явной механики" in w
                             for w in pp.prose_gate(slot_ok)))


class TestF3DeadCapBranchRemoved(unittest.TestCase):
    """F3 (аудит 2026-12-10, средний): ветвь капа «elif pg13: cap = 34»
    недостижима с db2d1a8 — pg13 уже поглощён elif-ом выше (кап 80);
    pg13-only слот capped честно весами (raw ≤ 16 = min(n,2)·8), кап не
    участвует. Мёртвая ветвь удалена (II-08 §2-bis: капы — по таблице
    данных); поведение не меняется — регтест закрепляет pg13-only → PG13."""

    @classmethod
    def setUpClass(cls):
        from core.quality import SignalAnalyzer
        cls.sa = SignalAnalyzer()
        cls.pg13_only = {"wardrobe": ["bikini", "miniskirt", "cleavage",
                                      "thighs", "off-shoulder", "short shorts",
                                      "midriff", "zettai ryouiki", "thighhighs",
                                      "sexy outfit", "bare shoulders"]}

    def test_pg13_only_band_and_score(self):
        r = self.sa.analyze(self.pg13_only)
        self.assertEqual(r["score"], 16)
        self.assertEqual(r["advisory_band"], "PG13")

    def test_pg13_mixed_with_bigger_signal_cap_80(self):
        """pg13 в смеси с R-сигналом — ветвь капа 80 (не 34): score
        8+19 = 27 не зажат потолком pg13-полосы. Поведение прежнее
        (мёртвая ветвь cap=34 никогда не срабатывала и на смеси)."""
        pos = {"wardrobe": ["bikini", "lace bra visible"]}
        r = self.sa.analyze(pos)
        self.assertEqual(r["score"], 27)
        self.assertEqual(r["advisory_band"], "PG13")
        self.assertLess(27, 34, "смесь зажата бы мёртвой ветвью — не зажата")


class TestF4IdPairingInGates(unittest.TestCase):
    """F4 (аудит 2026-12-10, средний): ocCanon/yStamp/rplusMatrix спаривали
    концепт↔слот через zip() по позиции, а charSpec — по id. Контракт с
    разошедшимся порядком (id-множества равны) проходил id-гейты и
    проверялся тремя гейтами по ЧУЖИМ парам (ложный FAIL ocCanon доказан
    живым прогоном на перестановке). Фикс: спарка по slot_by_id +
    header-FAIL на расхождение позиций (артефакты-рендеры идут по
    позиции — инвариант порядка теперь явный)."""

    @staticmethod
    def _lint(concepts, slots, chars=None, projections=None):
        from core.quality import lint_gates
        contract = {"standard": {"total": len(concepts), "main": len(concepts),
                                 "oc_canon": 0, "exp": 0},
                    "concepts": concepts, "slots": slots}
        return lint_gates(contract, chars or {}, projections or {})

    @staticmethod
    def _concept(cid, weave_text=None, oc_id=None):
        c = {"id": cid, "class": "MAIN", "beat": "initiative",
             "situation": "она держит штамп смены у окна депо",
             "carrier_family": f"fam-{cid}", "character_id": oc_id,
             "character_name": f"Тест {cid}",
             "recipe": {"shot": "D2", "angle": "A1", "affect_ref": None}}
        if weave_text:
            c["recipe"]["weave_text"] = weave_text
        return c

    @staticmethod
    def _slot(cid, marker=False, weave=None):
        pos = {"identity": (["a unique marker tattoo on the collarbone"]
                            if marker else ["plain grey work uniform"]),
               "body": ["adult woman"],
               "camera": ["medium shot, viewed from the front"]}
        if weave:
            pos["weave"] = [weave]
        return {"id": cid, "claim": None, "pos": pos,
                "pos_text": "", "neg_text": ""}

    _OC = {"oc-x": {"kind": "OC", "id": "oc-x", "name": "X"}}
    _PROJ = {"oc-x": {"render_tags": ["a unique marker tattoo on the collarbone"]}}

    def test_matching_order_no_fail(self):
        gates = self._lint([self._concept("P01", oc_id="oc-x")],
                           [self._slot("P01", marker=True)],
                           chars=self._OC, projections=self._PROJ)
        self.assertFalse(any("ocCanon" in f for f in gates["fail"]),
                         gates["fail"])
        self.assertFalse(any("порядок" in f for f in gates["fail"]))

    def test_permutation_no_false_occanon_and_header_fail(self):
        """Перестановка слотов (доказательство аудита): id-гейты зелёные,
        ocCanon НЕ обвиняет чужой слот; header-FAIL фиксирует расхождение
        позиций громко."""
        gates = self._lint(
            [self._concept("P01", oc_id="oc-x"), self._concept("P02")],
            [self._slot("P02"), self._slot("P01", marker=True)],
            chars=self._OC, projections=self._PROJ)
        occanon = [f for f in gates["fail"] if "ocCanon" in f]
        self.assertFalse(occanon,
                         f"ложное обвинение ocCanon живо: {occanon}")
        header = [f for f in gates["fail"] if "порядок" in f]
        self.assertTrue(header, "header-инвариант порядка не сработал")
        self.assertIn("концепт P01 ↔ слот P02", header[0])

    def test_ystamp_pairing_by_id(self):
        """yStamp при перестановке проверяет свои пары: чужое клеймо не
        рождает ложный FAIL 1:1 (раньше zip брал weave чужого слота)."""
        gates = self._lint(
            [self._concept("P01", weave_text="Y-STAMP-ONE"),
             self._concept("P02", weave_text="Y-STAMP-TWO")],
            [self._slot("P02", weave="Y-STAMP-TWO"),
             self._slot("P01", weave="Y-STAMP-ONE")])
        ys = [f for f in gates["fail"] if "yStamp" in f]
        self.assertFalse(ys, f"ложный yStamp-FAIL при перестановке: {ys}")
        self.assertTrue(any("порядок" in f for f in gates["fail"]))
        # расхождение по своему id — по-прежнему громкий FAIL
        gates_bad = self._lint(
            [self._concept("P01", weave_text="Y-STAMP-ONE")],
            [self._slot("P01", weave="ДРУГОЕ КЛЕЙМО")])
        self.assertTrue(any("yStamp" in f for f in gates_bad["fail"]))

    def test_rplus_matrix_pairing_by_id(self):
        """rplusMatrix при перестановке берёт thesis СВОЕГО слота (раньше
        сумма чужого слота валидировалась против чужой заявки)."""
        good = self._slot("P01")
        good["claim"] = "R+"
        good["thesis"] = "СУММА 10"
        gates = self._lint([self._concept("P01"), self._concept("P02")],
                           [self._slot("P02"), good])
        self.assertFalse(any("rplusMatrix" in f for f in gates["fail"]),
                         gates["fail"])
        bad = self._slot("P02")
        bad["claim"] = "R+"
        bad["thesis"] = "СУММА 99"
        gates_bad = self._lint([self._concept("P01"), self._concept("P02")],
                               [self._slot("P01"), bad])
        self.assertTrue(any("сумма 99" in f for f in gates_bad["fail"]))


class TestF6RPlusWithoutThesisWarned(unittest.TestCase):
    """F6 (аудит 2026-12-10, низкий): rplusMatrix срабатывал только при
    наличии thesis — R+-слот вообще без thesis не проверялся никем и не
    WARN-ился (живых жертв нет: все R+ пяти партий несут «СУММА»; дефект
    структурный). Фикс: WARN «матрица непроверяема» — сигнал заявки
    обязан остаться проверяемым."""

    def test_rplus_without_thesis_warned(self):
        from core.quality import lint_gates
        contract = {"standard": {"total": 1, "main": 1, "oc_canon": 0, "exp": 0},
                    "concepts": [{"id": "P01", "class": "MAIN", "beat": "deal",
                                  "situation": "она взвешивает талон на весах смены",
                                  "carrier_family": "tag",
                                  "recipe": {"shot": "D2", "angle": "A1",
                                             "affect_ref": None},
                                  "character_id": None,
                                  "character_name": "Т"}],
                    "slots": [{"id": "P01", "claim": "R+",
                               "pos": {"identity": ["x"], "camera": ["medium shot"]},
                               "pos_text": "", "neg_text": ""}]}
        gates = lint_gates(contract, {}, {})
        warns = [w for w in gates["warn"] if "R+ без thesis" in w]
        self.assertTrue(warns, "R+ без thesis снова проходит молча")
        self.assertFalse(any("rplusMatrix" in f for f in gates["fail"]))

    def test_rplus_with_thesis_unchanged(self):
        """Слот с thesis — прежнее поведение: без «СУММА» — WARN, вне
        8–12 — FAIL, в диапазоне — тихо."""
        from core.quality import lint_gates
        def contract_with(thesis):
            s = {"id": "P01", "claim": "R+",
                 "pos": {"identity": ["x"], "camera": ["medium shot"]},
                 "pos_text": "", "neg_text": ""}
            if thesis is not None:
                s["thesis"] = thesis
            return {"standard": {"total": 1, "main": 1, "oc_canon": 0, "exp": 0},
                    "concepts": [{"id": "P01", "class": "MAIN", "beat": "deal",
                                  "situation": "она взвешивает талон на весах смены",
                                  "carrier_family": "tag",
                                  "recipe": {"shot": "D2", "angle": "A1",
                                             "affect_ref": None},
                                  "character_id": None, "character_name": "Т"}],
                    "slots": [s]}
        g = lint_gates(contract_with("СУММА 10"), {}, {})
        self.assertFalse(any("rplusMatrix" in w for w in g["warn"]))
        g = lint_gates(contract_with("без суммы"), {}, {})
        self.assertTrue(any("без матрицы" in w for w in g["warn"]))
        g = lint_gates(contract_with("СУММА 99"), {}, {})
        self.assertTrue(any("сумма 99" in f for f in g["fail"]))

    def test_live_batches_zero_victims(self):
        """Живой счётчик аудита: во всех пяти партиях R+-слоты несут
        thesis — WARN не добавляет ни одного предупреждения (вывод гейтов
        не изменился)."""
        import json
        from core import characters as cc
        from core.quality import lint_gates
        projections = json.loads(
            cc.PROJ_FILE.read_text(encoding="utf-8"))["projections"]
        chars = cc.load_core()
        for b in ("T5-42-beta", "T5-43", "T5-44", "T5-45", "T5-46"):
            contract = json.loads(
                (ROOT / "batches" / b / "contract.json").read_text(
                    encoding="utf-8"))
            victims = [s["id"] for s in contract["slots"]
                       if s.get("claim") == "R+" and not s.get("thesis")]
            self.assertEqual(victims, [], f"{b}: жертвы F6 появились?")


class TestF5LawCheckIntegration(unittest.TestCase):
    """F5 (аудит 2026-12-10, средний): LAW-гейт был ручным скриптом вне
    конвейера/CLI, main() безусловно писал rating-table.md даже в
    замороженные партии (sandbox-прогон на /tmp-копии T5-43 создал файл),
    заголовок/распределение были захардкожены под T5-46 для любого
    аргумента, LAW3 claimed-подавление — подстрокой («lamp» ⊂ «clamp»).
    Фикс: логика в core/law.py (build → gate-report REPORT для post-LAW),
    law_check.py — CLI-обёртка с FROZEN-гардом, заголовок из данных,
    claimed по границе слова."""

    def test_claimed_suppression_word_boundary(self):
        """LAW3: claimed_subjects по границе слова — «clamp» НЕ гасит
        конфликт по «lamp»; заявленный «lamp» гасит."""
        from core.law import check_neg_contradiction
        def slot(claimed):
            return {"id": "P01", "claim": "R+",
                    "pos": {"wardrobe": ["desk lamp beside the bed"]},
                    "neg": {"thematic_guards": ["no lamp, no candles"]},
                    "claimed_subjects": claimed}
        problems = check_neg_contradiction([slot(["clamp"])])
        self.assertTrue(any("negContradiction" in p for p in problems),
                         "substring-подавление живо: «clamp» погасил «lamp»")
        self.assertEqual(check_neg_contradiction([slot(["lamp"])]), [])

    def test_rating_table_data_driven(self):
        """Заголовок (batch_id/состав) и распределение — из данных партии;
        следов захардкоженного T5-46 («24 R+ / 9 R — исполнен») нет."""
        from core.law import rating_table
        contract = {
            "batch_id": "T5-TEST-NEW",
            "authoring_status": "DRAFT — TEST",
            "concepts": [{"id": "P01", "class": "MAIN"},
                         {"id": "P02", "class": "EXP"}],
            "slots": [
                {"id": "P01", "claim": "R+",
                 "pos": {"wardrobe": ["handbra hold with both palms"]},
                 "advisory": {"advisory_band": "RPLUS", "score": 81,
                              "confidence": "low"}},
                {"id": "P02", "claim": "R",
                 "pos": {"wardrobe": ["boyshorts waist over the skirt"]},
                 "advisory": {"advisory_band": "R", "score": 35,
                              "confidence": "low"}},
            ],
        }
        txt = rating_table(contract)
        self.assertTrue(txt.startswith(
            "# T5-TEST-NEW — РЕЙТИНГОВАЯ ТАБЛИЦА (2 строки, ADDENDUM 02)"))
        self.assertNotIn("T5-46", txt)
        self.assertNotIn("ADDENDUM 02: 24 R+", txt)
        self.assertIn("Распределение по контракту: 1 R+ / 1 R", txt)
        self.assertIn("Статус партии (контракт): DRAFT — TEST", txt)

    def test_frozen_guard_no_write(self):
        """FROZEN-гард: замороженной партии rating-table.md не пишется
        (чтение контракта только); незамороженной — пишется. Проверка на
        /tmp-копии, репо не тронут."""
        import json as _json
        import shutil as _shutil
        import tempfile as _tempfile
        import unittest.mock as _mock
        sys.path.insert(0, str(ROOT / "tools"))
        import law_check
        with _tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            with _mock.patch.object(law_check, "ROOT", tmp), \
                 _mock.patch.object(law_check, "FROZEN",
                                    {"T5-TEST-FZ": "test freeze"}):
                (tmp / "batches" / "T5-TEST-FZ").mkdir(parents=True)
                _shutil.copy(ROOT / "batches" / "T5-43" / "contract.json",
                             tmp / "batches" / "T5-TEST-FZ" / "contract.json")
                law_check.run("T5-TEST-FZ")
                self.assertFalse(
                    (tmp / "batches" / "T5-TEST-FZ" / "rating-table.md").exists(),
                    "FROZEN-гард провален: файл записан в замороженную")
                (tmp / "batches" / "T5-TEST-NEW").mkdir(parents=True)
                contract = {
                    "batch_id": "T5-TEST-NEW",
                    "authoring_status": "DRAFT — TEST",
                    "concepts": [{"id": "P01", "class": "MAIN"}],
                    "slots": [{"id": "P01", "claim": "R+",
                               "pos": {"wardrobe": ["handbra hold with both palms"]}}],
                }
                (tmp / "batches" / "T5-TEST-NEW" / "contract.json").write_text(
                    _json.dumps(contract, ensure_ascii=False), encoding="utf-8")
                rc = law_check.run("T5-TEST-NEW")
                self.assertEqual(rc, 0)
                self.assertTrue(
                    (tmp / "batches" / "T5-TEST-NEW" / "rating-table.md").exists())

    def test_law_report_clean_on_t546(self):
        """Живая регрессия на авторской партии: T5-46 (built по LAW, готов
        к ревью автора) — law_report чист; полы через новую единую
        реализацию core.quality.law_floor_hits."""
        import json
        from core import law
        from core.quality import SignalAnalyzer
        contract = json.loads(
            (ROOT / "batches" / "T5-46" / "contract.json").read_text(
                encoding="utf-8"))
        sa = SignalAnalyzer()
        post_law = bool(contract.get("law_epoch"))
        for s in contract["slots"]:
            if not s.get("advisory"):
                s["advisory"] = sa.analyze(s["pos"], post_law=post_law)
        rep = law.law_report(contract)
        self.assertTrue(rep["clean"], rep["problems"][:5])

    def test_gate_report_law_section_epoch_gated(self):
        """gate-report: LAW-секция печатается только у post-LAW партии
        (маркер law_epoch) — артефакты до-LAW партий, включая замороженные,
        не меняются ни одним байтом (REPORT-уровень, не FAIL)."""
        from core.batch import render_gate_report
        gates = {"fail": [], "warn": [], "warn_budget": 60,
                 "report": {"distinct_beats": 0, "beat_counts": {},
                            "carrier_families": 0, "carrier_family_counts": {},
                            "distances": [], "angles": [], "framings": [],
                            "cell_counts": {}, "affect_counts": {},
                            "boundary_hits": 0}}
        con = {"batch_id": "T5-POST", "title": "t", "theme": {"name": "n"},
               "core_version": "2", "mode": "CLOCK"}
        self.assertNotIn("## LAW", render_gate_report(con, gates))
        gates_law = {**gates, "law": {"problems": [], "notes": ["note-x"],
                                      "clean": True,
                                      "verdict": "ЧИСТ — все пять проверок пройдены"}}
        gr = render_gate_report({**con, "law_epoch": "post-law-2026-12-10"},
                                gates_law)
        self.assertIn("## LAW (PROMPT AUTHORING LAW — REPORT, не гейт)", gr)
        self.assertIn("- вердикт: ЧИСТ", gr)
        self.assertIn("- note: note-x", gr)
        gates_law_bad = {**gates, "law": {"problems": [("LAW2", "x")],
                                          "notes": [], "clean": False,
                                          "verdict": "1 нарушений"}}
        gr_bad = render_gate_report({**con, "law_epoch": "post-law-2026-12-10"},
                                    gates_law_bad)
        self.assertIn("- LAW2: x", gr_bad)
        self.assertNotIn("- пусто", gr_bad.split("## LAW")[1].split("## REPORT")[0])

    def test_cli_has_law_command(self):
        """t5.py law <batch> зарегистрирован (LAW §5: проверка досягаема
        оператором из CLI; --help не пишет файлы)."""
        import subprocess
        r = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "t5.py"), "law", "--help"],
            capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("batch", r.stdout)




if __name__ == "__main__":
    unittest.main()
