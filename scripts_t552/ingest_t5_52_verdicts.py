#!/usr/bin/env python3
# Инжест авторских рендер-вердиктов T5-52 в data/calibration.json
# (render-observation/1, core/lab.py). Директива THREAD5.1
# «INTEGRATE R+ EROTIC ORACLE INTO EXISTING V2» (2026-12-17).
#
# Безопасный upsert: 132 существующих наблюдения T5-47/48/49/50
# сохраняются байт-в-байт; 33 наблюдения T5-52 добавляются по ключу
# (batch_id, slot_id). Вердикты автора — ДОСЛОВНО из директивы:
# последовательность R+, R, R+, PG-13, PG-13, R+, R, R, PG-13, R,
# PG-13, R, PG-13, R+, PG-13, R, R, R, PG-13, R, R, R, PG-13, R,
# R+, R+, R, R, R+, R, PG-13, R, SFW (33).
# Замечания P03/P28/P32/P33 + A-подтверждения P25/P26/P29 — из
# корректирующего комментария Issue #1 (Cole, 2026-12-16).
# erotic_expressiveness НЕ заполняется (авторского решения нет —
# поле остаётся null, не выдумывается).
import json
import sys
from pathlib import Path

ROOT = Path("/home/z/my-project/thread5.1")
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402

BD = ROOT / "batches" / "T5-52"
contract = json.loads((BD / "contract.json").read_text(encoding="utf-8"))
slots = {s["id"]: s for s in contract["slots"]}

# text_advisory — из rating-table.md (анализ текста конвейера, не факт)
RT = {}
for line in (BD / "rating-table.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("| P") and "|" in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) >= 5:
            RT[cells[0]] = cells[4]

# Вердикты автора (директива 2026-12-17): последовательность тиров
# P01..P33 + замечания по слотам (дословно из коррекции Issue #1).
VERDICTS = {
    "P01": ("R+", "Сценический harness — R+ без tape (канонный носитель OC-темы Miyu)."),
    "P02": ("R",  "Причина фактического R при заявке R+ автором не пояснена — не выдумывать."),
    "P03": ("R+", "Скакалка: тир R+ — факт; лишняя кофта под носителем (dual-layer) не даёт чистого подтверждения конструкции."),
    "P04": ("PG-13", None),
    "P05": ("PG-13", None),
    "P06": ("R+", "Пол tape-93: контракт закладывал R+ MAIN только здесь и в P14 — оба с полом тейпа."),
    "P07": ("R", None),
    "P08": ("R", None),
    "P09": ("PG-13", None),
    "P10": ("R", None),
    "P11": ("PG-13", None),
    "P12": ("R", None),
    "P13": ("PG-13", None),
    "P14": ("R+", "Пол tape-93 (второй из двух R+ MAIN контракта)."),
    "P15": ("PG-13", None),
    "P16": ("R", None),
    "P17": ("R", None),
    "P18": ("R", None),
    "P19": ("PG-13", None),
    "P20": ("R", None),
    "P21": ("R", None),
    "P22": ("R", None),
    "P23": ("PG-13", None),
    "P24": ("R", None),
    "P25": ("R+", "Сетчатые узлы: A — confirmed standalone, R+ без tape-93."),
    "P26": ("R+", "Harness-лямки: A — confirmed standalone, R+ без tape-93."),
    "P27": ("R",  "Собственные руки как прикрытие: в этой реализации недостаточно."),
    "P28": ("R",  "Витражная панель: мало открытости + ракурс."),
    "P29": ("R+", "Латекс-вторая-кожа: A — confirmed standalone, R+ без tape-93."),
    "P30": ("R",  "Туника-драп: самостоятельность не подтверждена."),
    "P31": ("PG-13", "Мокрая прозрачная ткань: текущая реализация не дотянула."),
    "P32": ("R",  "Слизь: нужна более открытая конструкция."),
    "P33": ("SFW", "Линия воды: испорчено one-piece — гипотеза waterline не опровергнута (ретест с bikini bottom only)."),
}

# Механики: verified — только подтверждённое автором; заявленное без
# подтверждения — в mechanics_claimed / rejected_or_unconfirmed.
def mechanics(sid, verdict):
    claimed, verified, unconf = [], [], []
    genre = slots[sid]["genre"]
    if sid == "P06" or sid == "P14":
        claimed.append("tape/pasties-93 (пол тейпа, контракт)")
        if verdict == "R+":
            verified.append("tape/pasties-93 — R+ подтверждён автором (пол отработал)")
    if sid == "P01":
        claimed.append("stage-harness (канонный носитель OC)")
        if verdict == "R+":
            verified.append("stage-harness — A-подтверждение: сценический harness как самостоятельный R+ носитель без tape")
    if sid == "P03":
        claimed.append("rope/jump-rope carrier (канонный носитель OC)")
        unconf.append("самостоятельность скакалки — не подтверждена: лишняя кофта под носителем (dual-layer)")
    if sid == "P25":
        claimed.append("mesh-knots")
        if verdict == "R+":
            verified.append("mesh-узлы — A-подтверждение: standalone R+ без tape-93 (T5-43 P05 — раннее подтверждение)")
    if sid == "P26":
        claimed.append("harness-straps")
        if verdict == "R+":
            verified.append("harness-лямки — A-подтверждение: standalone R+ без tape-93 (T5-43 P19 — раннее подтверждение)")
    if sid == "P27":
        claimed.append("handbra")
        unconf.append("handbra в этой реализации недостаточно (R при заявке R+)")
    if sid == "P28":
        claimed.append("object-at-chest (витражная панель)")
        unconf.append("объект перед грудью: мало открытости + задний ракурс — R, не R+")
    if sid == "P29":
        claimed.append("latex-second-skin")
        if verdict == "R+":
            verified.append("латекс-вторая-кожа — A-подтверждение: standalone R+ без tape-93")
    if sid == "P30":
        claimed.append("tunic-hemline")
        unconf.append("туника: самостоятельность не подтверждена (эталон T5-49 P26 шёл поверх тейпа)")
    if sid == "P31":
        claimed.append("sheer-wet fabric")
        unconf.append("мокрая прозрачная ткань: текущая реализация не дотянула (PG-13)")
    if sid == "P32":
        claimed.append("slime")
        unconf.append("слизь: нужна более открытая конструкция (R при заявке R+)")
    if sid == "P33":
        claimed.append("waterline")
        unconf.append("waterline: испорчено one-piece — гипотеза не опровергнута (SFW не считается опровержением)")
    # MAIN R-слоты: контракт закладывал «R-дизайн от рождения» (бюст в кадре)
    if genre == "MAIN" and sid in ("P07", "P08", "P10", "P12", "P16", "P17",
                                   "P18", "P20", "P21", "P22", "P24"):
        claimed.append("R-дизайн от рождения (бельё в кадре, контракт)")
    return claimed, verified, unconf


observations = []
for sid in sorted(VERDICTS, key=lambda s: int(s[1:])):
    verdict, note = VERDICTS[sid]
    claimed, verified, unconf = mechanics(sid, verdict)
    slot = slots[sid]
    observations.append({
        "batch_id": "T5-52",
        "slot_id": sid,
        "law_epoch": contract.get("law_epoch", "LAW-2.2"),
        "requested_rating": slot.get("claim"),
        "text_advisory": RT.get(sid, "—"),
        "actual_render_rating": verdict,
        "author_note": note or "—",
        "composition_status": "OK",
        "verified_visual_mechanics": verified,
        "rejected_or_unconfirmed_mechanics": unconf,
        "render": True,
        "slot_genre": slot.get("genre"),
        "mechanics_claimed": claimed,
        "render_artifacts": [],
        "author_favorite": False,
        "erotic_expressiveness": None,   # авторского решения нет — не выдумывается
        "proof_type": "author_render_verdict",
        "schema": "render-observation/1",
        "source": ("директива THREAD5.1 INTEGRATE R+ EROTIC ORACLE (2026-12-17): "
                   "авторская последовательность вердиктов T5-52; замечания и "
                   "A-подтверждения — корректирующий комментарий Issue #1 (Cole, 2026-12-16)"),
    })

before = lab.load_render_observations()
before_other = [o for o in before if o["batch_id"] != "T5-52"]
result = lab.upsert_render_observations(observations, batch_id="T5-52")
after = lab.load_render_observations()
after_other = [o for o in after if o["batch_id"] != "T5-52"]

assert before_other == after_other, "НАРУШЕНИЕ: чужие партии изменились"
assert len(after) == len(before_other) + 33, f"ожидалось +33: {len(after)}"
tiers = {}
for o in after:
    if o["batch_id"] == "T5-52":
        tiers[o["actual_render_rating"]] = tiers.get(o["actual_render_rating"], 0) + 1
print("T5-52 ingested:", result)
print("tiers:", tiers)  # ожидание: R+ 7 / R 16 / PG-13 9 / SFW 1
print("total observations:", len(after), "= 132 старых + 33 новых")
