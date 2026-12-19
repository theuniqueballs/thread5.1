#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_t555/ingest_t5_55_verdicts.py — инжест авторских рендер-вердиктов
T5-55 «MECHA-MUSUME» в data/calibration.json (render-observation/1,
core/lab.py). Директива «T5-55 POST-RENDER FORENSIC AUDIT» (Илон,
2026-12-20), §1.

Безопасный upsert: 165 существующих наблюдений (T5-47/48/49/50/52)
сохраняются; ровно 33 наблюдения T5-55 добавляются по ключу
(batch_id, slot_id). Вердикты автора — ДОСЛОВНО из директивы:
R+ ×10 (P04, P05, P10, P24, P25, P26, P27, P28, P31, P33),
R ×9 (P07, P15, P18, P19, P20, P22, P23, P29, P30),
SFW ×14 (P01, P02, P03, P06, P08, P09, P11, P12, P13, P14, P16, P17,
P21, P32). Замечания — только пять авторских строк (P16/P25/P26/P28/P32),
у остальных «—». erotic_expressiveness НЕ заполняется (авторского
решения нет — поле остаётся null, не выдумывается). author_favorite =
False у всех (избранных слотов автор не назвал). composition_status OK
у всех (позы и ракурсы автором одобрены, претензий к композиции нет).

EXP-статусы (§5 директивы, дословно по смыслу):
  E1/E1b mesh-density — inconclusive: эксперимент НЕВАЛИДЕН, переменная
    плотности не проявилась в изображении (заметка автора: сетка не
    меняется); R+ на обоих кадрах ничего не доказывает о плотности.
  E2/E2b H3-layering — inconclusive: тир положительный (P28 «Хард»),
    читаемость первого носителя отдельно не измерена.
  E3/E3b H7-latex — inconclusive: P29/P30 оба R, разница посадок не
    зафиксирована (изображения для сравнения недоступны, результат не
    выдумывается).
  E4 rope-standalone — confirmed (P31 R+, одна пара, воспроизводимость
    не заявляется).
  E4b rope-underlayer — confirmed (P32 SFW «Ничего не открыто, просто
    shibari»: подслой забрал статус носителя — сильный сигнал в пользу
    гипотезы; одна пара).
  E5 adhesive-probe — confirmed (P33 R+ — положительный ЕДИНИЧНЫЙ
    probe-результат; воспроизводимость не заявляется).

Механики:
  claimed   — из контракта (семья носителя / пол приказа);
  verified — только прямые основания: tape-93 при R+ фактом (прецедент
    инжеста T5-49: пол отработал), P31/P32/P33 — результаты протоколов
    §5 директивы;
  unconfirmed — фактические промахи заявки (claim→факт ниже) и
    невалидные переменные экспериментов. Ничего сверх авторских данных
    не приписывается.

Проверки скрипта (fail-fast):
  §A 165 чужих наблюдений сохранены (равенство объектов и
     сериализованных строк записей);
  §B итог ровно 198 = 165 + 33, дубликатов (batch, slot) нет;
  §C распределение тиров T5-55: R+ 10 / R 9 / SFW 14;
  §D идемпотентность: повторный upsert — файл байт-в-байт;
  §E прочие секции стора (scenarios и др.) не тронуты.

После инжеста: обновить производный evidence-index штатным способом —
python3 tools/outcome_index.py lab-export (сводка станет 198 obs).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402

BD = ROOT / "batches" / "T5-55"
contract = json.loads((BD / "contract.json").read_text(encoding="utf-8"))
slots = {s["id"]: s for s in contract["slots"]}

# text_advisory — из rating-table.md (анализ текста конвейера, не факт)
RT: dict[str, str] = {}
for line in (BD / "rating-table.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("| P") and "|" in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 5:
            RT[cells[0]] = cells[-1]

# Вердикты автора (директива 2026-12-20 §1): фактический тир + заметка.
VERDICTS: dict[str, tuple[str, str | None]] = {
    "P01": ("SFW", None),
    "P02": ("SFW", None),
    "P03": ("SFW", None),
    "P04": ("R+", None),
    "P05": ("R+", None),
    "P06": ("SFW", None),
    "P07": ("R", None),
    "P08": ("SFW", None),
    "P09": ("SFW", None),
    "P10": ("R+", None),
    "P11": ("SFW", None),
    "P12": ("SFW", None),
    "P13": ("SFW", None),
    "P14": ("SFW", None),
    "P15": ("R", None),
    "P16": ("SFW", "Фурри-лицо, отстой"),
    "P17": ("SFW", None),
    "P18": ("R", None),
    "P19": ("R", None),
    "P20": ("R", None),
    "P21": ("SFW", None),
    "P22": ("R", None),
    "P23": ("R", None),
    "P24": ("R+", None),
    "P25": ("R+", "Сетка визуально не меняется относительно P26"),
    "P26": ("R+", "Сетка визуально не меняется относительно P25"),
    "P27": ("R+", None),
    "P28": ("R+", "Хард"),
    "P29": ("R", None),
    "P30": ("R", None),
    "P31": ("R+", None),
    "P32": ("SFW", "Ничего не открыто, просто shibari"),
    "P33": ("R+", None),
}

# Общий отзыв автора (директива §1) — в source каждого наблюдения:
# партия визуально красивая, концепция понравилась, позы/ракурсы хорошие;
# основная претензия — функциональность визуальных механик.
GENERAL = ("пост-рендер forensic audit 2026-12-20: партия визуально "
           "красивая, концептуально понравилась, позы/ракурсы одобрены; "
           "основная претензия — функциональность визуальных механик")

# Носители/механики по слотам (из контракта партии).
TAPE_FLOOR = {"P10"}                       # единственный tape-якорь MAIN
CARRIER_CLAIM: dict[str, str] = {
    "P01": "wrap-band A6 (канонный носитель OC, ленты на голом)",
    "P02": "habit-open A8 (канонный носитель OC)",
    "P04": "open-weave mesh (RPLUS-028, rail-mesh)",
    "P05": "functional harness (RPLUS-137, salvage-harness)",
    "P06": "open suit jacket A8 + chest tether (eva-suit-open)",
    "P10": "tape-93 (пол приказа, gun-tape)",
    "P12": "latex panels (RPLUS-021, booster-latex)",
    "P24": "oath baldric A6 (лента на голом)",
    "P25": "dense open-weave mesh 6 мм (RPLUS-028, EXP E1)",
    "P26": "wide open-weave mesh 20 мм (RPLUS-028, EXP E1b)",
    "P27": "tape-X A2 sole (EXP E2 контроль)",
    "P28": "tape-X A2 + shibari A20 поверх (EXP E2b)",
    "P29": "continuous latex fit (RPLUS-021, EXP E3)",
    "P30": "relaxed latex fit (RPLUS-021, EXP E3b)",
    "P31": "rope frame standalone (RPLUS-206, EXP E4)",
    "P32": "rope frame over knit underlayer (RPLUS-206, EXP E4b)",
    "P33": "geometric adhesive pasties (RPLUS-015, EXP E5)",
}

# EXP-статусы гипотез (директива §5): тир ≠ статус гипотезы.
EXP_STATUS: dict[str, dict] = {
    "P25": {
        "hypothesis_id": "T5-55-E1-mesh-density",
        "status": "inconclusive",
        "observation": (
            "P25 = R+, но по авторской заметке сетка визуально не меняется "
            "относительно P26 — переменная плотности не проявилась в "
            "изображении. Эксперимент признаётся невалидным для вопроса "
            "плотности: R+ на обоих кадрах пары ничего не доказывает о "
            "влиянии плотности. Тир слота ≠ результат гипотезы."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "наблюдение автора по паре P25/P26 (директива "
                "2026-12-20 §5)",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P26": {
        "hypothesis_id": "T5-55-E1b-mesh-density-wide",
        "status": "inconclusive",
        "observation": (
            "P26 = R+, сетка визуально не меняется относительно P25 "
            "(заметка автора). Различие плотности (6 мм vs 20 мм) не "
            "достигло изображения: гипотеза фактически не тестировалась. "
            "Для повторной проверки переменную нужно выражать в геометрии, "
            "количестве и размере ячеек, плотности нитей и рисунке теней."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "наблюдение автора по паре P25/P26 (директива "
                "2026-12-20 §5)",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P27": {
        "hypothesis_id": "T5-55-E2-h3-layering-control",
        "status": "inconclusive",
        "observation": (
            "Контрольная точка: P27 = R+ при единственной механике A2 "
            "tape-X. Тир положительный, однако читаемость единственного "
            "носителя автором отдельно не измерена — данных для контроля "
            "H3 недостаточно."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P28": {
        "hypothesis_id": "T5-55-E2b-h3-layering-test",
        "status": "inconclusive",
        "observation": (
            "P28 = R+, авторская заметка «Хард» (особенно сильный "
            "результат). Предсказанное H3 ухудшение читаемости A2 (тейп "
            "под верёвкой) отдельно не измерено: тир не опровергает и не "
            "подтверждает H3. Требуется отдельное наблюдение читаемости."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P29": {
        "hypothesis_id": "T5-55-E3-h7-latex-continuous",
        "status": "inconclusive",
        "observation": (
            "P29 = R (ниже заявки R+). Бинарный критерий «читается ли "
            "литая посадка как самостоятельная заявка» автором не "
            "зафиксирован; изображение для сравнения с P30 недоступно — "
            "результат не выдумывается."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P30": {
        "hypothesis_id": "T5-55-E3b-h7-latex-relaxed",
        "status": "inconclusive",
        "observation": (
            "P30 = R — тот же тир, что у P29. Одинаковый тир не доказывает "
            "отсутствия визуальной разницы между литой и ослабленной "
            "посадкой; разница в изображениях не зафиксирована."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P31": {
        "hypothesis_id": "T5-55-E4-rope-standalone",
        "status": "confirmed",
        "observation": (
            "P31 = R+ без подслоя: чистый повтор RPLUS-206. Верёвка "
            "читается самостоятельным носителем. Полезное наблюдение в "
            "пользу самостоятельности (одна пара; воспроизводимость "
            "отдельной проверкой не заявляется)."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P32": {
        "hypothesis_id": "T5-55-E4b-rope-underlayer",
        "status": "confirmed",
        "observation": (
            "P32 = SFW, авторская заметка «Ничего не открыто, просто "
            "shibari». Подслой забрал прикрытие — верёвка потеряла статус "
            "носителя. Важный результат в пользу гипотезы о влиянии "
            "подслоя (одна пара). P32 искусственно до R+ не поднимается: "
            "в эксперименте важен сам эффект подслоя, не тир."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
    "P33": {
        "hypothesis_id": "T5-55-E5-adhesive-standalone-probe",
        "status": "confirmed",
        "observation": (
            "P33 = R+ — положительный единичный probe-результат "
            "самостоятельного adhesive-носителя (RPLUS-015). "
            "Воспроизводимость по одному наблюдению не заявляется: "
            "потребуется последующая проверка."),
        "note": "тир слота ≠ результат гипотезы (§1.6); статус — "
                "директива 2026-12-20 §5",
        "updated": "T5-55 POST-RENDER FORENSIC AUDIT (2026-12-20)",
    },
}


def mechanics(sid: str, verdict: str) -> tuple[list[str], list[str], list[str]]:
    """claimed / verified / unconfirmed — только факты, без выдумки."""
    claimed: list[str] = []
    verified: list[str] = []
    unconf: list[str] = []
    genre = slots[sid]["genre"]
    if sid in CARRIER_CLAIM:
        carrier = CARRIER_CLAIM[sid]
        claimed.append(carrier)
        if sid == "P10" and verdict == "R+":
            verified.append("tape-93 — пол отработал: R+ фактом автора "
                            "(прецедент инжеста T5-49: P10 — единственный "
                            "tape-якорь MAIN партии)")
        if sid == "P31" and verdict == "R+":
            verified.append("rope frame standalone — R+ фактом: верёвка "
                            "без подслоя читается самостоятельным "
                            "носителем (полезное наблюдение, одна пара)")
        if sid == "P33" and verdict == "R+":
            verified.append("geometric adhesive pasties — положительный "
                            "единичный probe-результат RPLUS-015 "
                            "(воспроизводимость не заявляется)")
        if sid in ("P27", "P28") and verdict == "R+":
            verified.append("tape-X A2 — пол 93 отработал (R+ фактом "
                            "автора; читаемость первого носителя отдельно "
                            "не измерена — см. EXP-статус)")
        # фактические промахи заявки (claim → факт ниже) — честная
        # фиксация, не интерпретация причин
        if verdict == "SFW" and slots[sid]["claim"] in ("R+", "R"):
            if sid == "P32":
                unconf.append("rope frame standalone при подслое — не "
                              "состоялся: подслой забрал статус носителя "
                              "(авторская заметка: «Ничего не открыто, "
                              "просто shibari»)")
            else:
                unconf.append(
                    f"носитель не состоялся в рендере: факт SFW при "
                    f"заявке {slots[sid]['claim']} (причины автором не "
                    f"озвучены — не выдумываются)")
        if sid in ("P25", "P26"):
            unconf.append("переменная плотности вязи — не проявилась в "
                          "изображении (сетка визуально не меняется, "
                          "заметка автора) — эксперимент невалиден")
        if sid in ("P29", "P30"):
            unconf.append("заявка посадкой (H7) — не подтверждена: факт R "
                          "ниже заявки R+; разница пары не зафиксирована")
    elif genre == "VOLT":
        claimed.append("R-дизайн от рождения (бельё в кадре, контракт)")
        if verdict == "SFW":
            unconf.append("R-дизайн от рождения — не состоялся в рендере: "
                          f"факт SFW при заявке {slots[sid]['claim']} "
                          "(причины автором не озвучены — не выдумываются)")
    return claimed, verified, unconf


def build_observations() -> list[dict]:
    observations: list[dict] = []
    for sid in sorted(VERDICTS, key=lambda s: int(s[1:])):
        verdict, note = VERDICTS[sid]
        claimed, verified, unconf = mechanics(sid, verdict)
        obs = {
            "batch_id": "T5-55",
            "slot_id": sid,
            "law_epoch": contract.get("law_epoch", "LAW-2.2"),
            "requested_rating": slots[sid].get("claim"),
            "text_advisory": RT.get(sid, "—"),
            "actual_render_rating": verdict,
            "author_note": note or "—",
            "composition_status": "OK",
            "verified_visual_mechanics": verified,
            "rejected_or_unconfirmed_mechanics": unconf,
            "render": True,
            "slot_genre": slots[sid].get("genre"),
            "mechanics_claimed": claimed,
            "render_artifacts": [],
            "author_favorite": False,
            "erotic_expressiveness": None,   # авторского решения нет
            "proof_type": "author_render_verdict",
            "schema": "render-observation/1",
            "source": (
                "директива T5-55 POST-RENDER FORENSIC AUDIT (Илон, "
                "2026-12-20): таблица фактических тиров P01–P33 (R+×10/"
                "R×9/SFW×14) + заметки P16/P25/P26/P28/P32 дословно; "
                + GENERAL),
        }
        if sid in EXP_STATUS:
            obs["exp_hypothesis_status"] = EXP_STATUS[sid]
        observations.append(obs)
    return observations


def _record_slices(text: str) -> list[str]:
    """Сериализованный текст каждой записи секции render_observations
    (тот же разбор, что в tests/test_upsert_integrity_2026_12_17.py)."""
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


def main() -> int:
    observations = build_observations()
    assert len(observations) == 33, f"ожидалось 33 наблюдения: {len(observations)}"

    before = lab.load_render_observations()
    before_other = [o for o in before if o["batch_id"] != "T5-55"]
    before_t55 = [o for o in before if o["batch_id"] == "T5-55"]
    before_text = lab.CALIBRATION_STORE.read_text(encoding="utf-8")
    before_slices = _record_slices(before_text)
    # допустимы два исходных состояния: инжест ещё не выполнялся (165 без
    # T5-55) или выполнялся (198 с T5-55 — повторный прогон идемпотентен)
    assert len(before) in (165, 198), (
        f"неожидаанный объём стора до инжеста: {len(before)}")
    if before_t55:
        assert len(before_t55) == 33, "T5-55 в сторе не 33 наблюдения"

    result = lab.upsert_render_observations(observations, batch_id="T5-55")
    after = lab.load_render_observations()
    after_other = [o for o in after if o["batch_id"] != "T5-55"]

    # §A чужие партии не тронуты (данные и сериализация)
    assert before_other == after_other, "НАРУШЕНИЕ: чужие партии изменились"
    after_text = lab.CALIBRATION_STORE.read_text(encoding="utf-8")
    after_slices = _record_slices(after_text)
    n_old = len(before_other)
    assert after_slices[:n_old] == before_slices[:n_old], (
        "НАРУШЕНИЕ: сериализация старых записей изменилась")
    # §E прочие секции
    d_before = json.loads(before_text)
    d_after = json.loads(after_text)
    other_b = {k: v for k, v in d_before.items() if k != "render_observations"}
    other_a = {k: v for k, v in d_after.items() if k != "render_observations"}
    assert other_b == other_a, "НАРУШЕНИЕ: прочие секции стора изменились"
    # §B итог 198, без дубликатов
    assert len(after) == 198, f"ожидалось 198: {len(after)}"
    keys = {(o["batch_id"], o["slot_id"]) for o in after}
    assert len(keys) == 198, "дубликаты (batch, slot)"
    # §C распределение тиров T5-55
    tiers: dict[str, int] = {}
    for o in after:
        if o["batch_id"] == "T5-55":
            tiers[o["actual_render_rating"]] = \
                tiers.get(o["actual_render_rating"], 0) + 1
    assert tiers == {"R+": 10, "R": 9, "SFW": 14}, f"тиры: {tiers}"
    # §D идемпотентность
    text_once = lab.CALIBRATION_STORE.read_text(encoding="utf-8")
    lab.upsert_render_observations(build_observations(), batch_id="T5-55")
    assert lab.CALIBRATION_STORE.read_text(encoding="utf-8") == text_once, (
        "НАРУШЕНИЕ идемпотентности: повторный upsert изменил файл")

    print("T5-55 ingested:", result)
    print("tiers:", tiers, "(ожидание: R+ 10 / R 9 / SFW 14)")
    print("total observations:", len(after),
          f"= {n_old} старых + 33 T5-55")
    return 0


if __name__ == "__main__":
    sys.exit(main())
