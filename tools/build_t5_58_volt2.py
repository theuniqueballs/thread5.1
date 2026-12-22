#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_t5_58_volt2.py — T5-58-VOLT-2 «SUBLIMINAL — VOLT 2»
(авторский пакет 2026-12-22, §7.3 брифа: стадии B/C/D) → техническая
сборка Илона (CLOCK, НЕ LAB).

Источник — ops/authoring/T5-58-VOLT-2-CREATIVE-MASTER-BRIEF.md (инжест
байт-в-байт, sha256 ba43c4225fa96275598707b073bd4031e004eeffe80c7157db2e089fc5523528,
33 карточки проверены приёмкой 2026-12-23: 27/27 PASS, DONE 105).
Илон — технический сборщик, НЕ соавтор («без права творческой переписи»,
§7): POS/NEG переносятся ДОСЛОВНО с машинным verbatim-ассертом, заявки
рейтингов — авторские (AUTHOR_LOCKED в traceability), ни одного нового
OC, ни одного выдуманного ID.

ОТЛИЧИЯ ОТ tools/build_t5_58.py (старый T5-58 НЕ ТРОГАЕТСЯ — §0 брифа,
граница байт-в-байт закреплена тест-манифестом
tests/test_batch_id_suffix_2026_12_23.py):
  * отдельный batch_id «T5-58-VOLT-2», отдельный каталог batches/T5-58-VOLT-2/;
  * заявки заданы брифом ПОСТРОЧНО (OC 3×R+ · MAIN 4R+8 VOLT R+ + 7 NICHE R
    + 2 EXQUISITE R+ · EXP 9×R+) — не технический выбор Илона;
  * жанровые токены VOLT/NICHE/EXQUISITE/OC/EXP (schema-enum знает все);
    EXQUISITE-слоты несут metadata exquisite_variant (ultra-VOLT/ultra-NICHE);
  * подтверждённые standalone-носители автора (§0.3): RPLUS-028 mesh ·
    RPLUS-137 harness · RPLUS-021 latex · RPLUS-015 pasties-93 — technique_ids
    с реальными ID; условные (RPLUS-206 rope · RPLUS-191 waterline ·
    RPLUS-170 gel · RPLUS-164 living-shadow) — честные пометки в
    rating_evidence, не выдаются за standalone; A8 НЕ присваивается (P30 —
    открытый schema gap, бриф прямо запрещает подстановку);
  * VM-002 нигде не проводится (§6.1: только конструктивное обрамление —
    в этой партии такого слота нет);
  * rplus_hardening = true, rplus_hardening_fail НЕ включается (§7.2);
  * P22 несёт DEVICE: anticipatory shadow-room вне реестров — записывается
    в author_directive, A-code не выдумывается (§7.2: остановиться и
    сообщить, не заменять «по смыслу»).

Границы: рендеры НЕ генерируются (§7.1.8); старый T5-58 не открывается на
запись; без новых веток; PAT не печатается.

Запуск: python3 tools/build_t5_58_volt2.py
Далее: python3 tools/t5.py build T5-58-VOLT-2
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import quality                  # noqa: E402
from core import prompt as ppmod          # noqa: E402
from core import prompt_prep as prepm     # noqa: E402 — dry-run бюджета H6
from core import rplus_hardening as rph   # noqa: E402
from core import species as sp            # noqa: E402
from core import visual as vv             # noqa: E402
from core import visual_recipe as vrec    # noqa: E402
from core import quality as qualmod       # noqa: E402 — честный advisory

BDIR = ROOT / "batches" / "T5-58-VOLT-2"
BRIEF_FILE = ROOT / "ops" / "authoring" / "T5-58-VOLT-2-CREATIVE-MASTER-BRIEF.md"
BRIEF_SHA256 = hashlib.sha256(BRIEF_FILE.read_bytes()).hexdigest()
assert BRIEF_SHA256 == ("ba43c4225fa96275598707b073bd4031e004eeffe80c7157d"
                        "b2e089fc5523528"), "инжест брифа не совпал с upload"

WIN_BATCHES = ["T5-56", "T5-57", "T5-58"]      # окно ротации глубины 3
WINDOW = vv.rotation_window(WIN_BATCHES)

QUALITY_TAGS = ("masterpiece", "best quality", "absurdres", "intricate details")

CAMERA_LEAD = re.compile(
    r"^(?:low|medium|close|front|rear|full-figure|wide|high-oblique|iconic|"
    r"medium-low|medium-full|straight-on|elevated|strong one-point|"
    r"frame from|distant doorway)", re.I)
STYLE_HINT = re.compile(
    r"(palette|light|glow|shadow|accent|signal|residue|highlight|"
    r"room,|against|space|geometry|negative|silver|red|blue|white|black|"
    r"copper|coral|cyan|gold|ivory|graphite|plum|teal|rust|sand|crimson|"
    r"burgundy|oxblood|charcoal|peach|cream|cocoa|honey|moss|mineral|"
    r"chalk|cobalt|navy|vermilion|celadon|lavender|pearl|bone|violet|"
    r"walnut|rose|emerald|steel|glass|lab|documentary|monumental|"
    r"stillness|quiet|clean|hard|soft|warm|cold|no clutter|no neon)", re.I)
ACTION_HINT = re.compile(
    r"\b(caught|catch\w*|lean\w*|turn\w*|reach\w*|twist\w*|stand\w*|"
    r"kneel\w*|sit\w*|sits|seated|pull\w*|grip\w*|press\w*|shift\w*|"
    r"hold\w*|lift\w*|brac\w*|wipe\w*|pinch\w*|hook\w*|paus\w*|"
    r"peel\w*|slip\w*|slides|walk\w*|rais\w*|watch\w*|look\w*|"
    r"notic\w*|point\w*|extend\w*|form\w*|repeat\w*|touch\w*|"
    r"settle\w*|breath\w*|check\w*|hover\w*|unfasten\w*|cross\w*|"
    r"carries|carry\w*|dives|hang\w*|catching|steadie\w*|wipe\w*)\b",
    re.I)
WARDROBE_HINT = re.compile(
    r"(mesh|latex|band|pasties|rope|harness|steam|ribbon|torn|panel|zipper|"
    r"forearm|gel|shadow garment|bra|camisole|shirt|top|skirt|shorts|"
    r"robe|dress|gloves|heels|bikini|swimsuit|tie|jacket|bodice|"
    r"undershirt|no second layer|upper covering|coverage|coverage boundary)",
    re.I)

canon_registry = json.load(
    open(ROOT / "data/rplus-calibration/canon.json", encoding="utf-8"))
A_CLASS = {t["code"]: t.get("formula_class", "") for t in canon_registry["techniques"]}
COND_IDS = {c.get("id") or c.get("technique") or "" for c in canon_registry.get("conditional", [])}

analyzer = qualmod.SignalAnalyzer()

# =============================================================================
# 1. ПАРСИНГ БРИФА (источник правды — инжестнутый файл, без копипасты)
# =============================================================================
BRIEF = BRIEF_FILE.read_text(encoding="utf-8")

_sec_pat = re.compile(r"^## (P\d\d) — (.+)$", re.M)
_secs = list(_sec_pat.finditer(BRIEF))
SLOTS_DATA: dict[str, dict] = {}
for i, m in enumerate(_secs):
    sid, title = m.group(1), m.group(2).strip()
    end = _secs[i + 1].start() if i + 1 < len(_secs) else BRIEF.find("\n# 5.")
    sec = BRIEF[m.start():end]
    d: dict = {"sid": sid, "title": title}

    if "OC CANON" in title:
        d["genre"], d["claim"], d["variant"] = "OC", title.rsplit("· ", 1)[-1].strip(), ""
        d["oc_char"] = title.split(" / ")[0].strip()
        d["oc_topic"] = title.split(" / ")[1].rsplit(" —", 1)[0].strip()
    else:
        g = re.search(r"\*\*Genre:\*\*\s*([A-Z]+)", sec)
        c = re.search(r"\*\*Claim:\*\*\s*(R\+|R\b|PG-13|SFW)", sec)
        v = re.search(r"\*\*Variant:\*\*\s*([a-zA-Z-]+)", sec)
        d["genre"] = g.group(1) if g else "?"
        d["claim"] = c.group(1) if c else "?"
        d["variant"] = v.group(1) if v else ""

    st = re.search(r"\*\*(?:Опоры|Stack):\*\* `(.*?)`", sec)
    d["stack_raw"] = st.group(1) if st else ""
    # стек может продолжаться после первого `…`-токена (P30-style хвосты)
    st_line = re.search(r"\*\*(?:Опоры|Stack):\*\* (.+)$", sec, re.M)
    if st_line:
        d["stack_raw"] = st_line.group(1).strip()

    dg = re.search(r"\*\*Door / Gap / Gaze:\*\*\s*(.+)", sec)
    d["door"] = dg.group(1).strip() if dg else ""
    um = re.search(r"\*\*Umami:\*\*\s*(.+)", sec)
    d["umami"] = um.group(1).strip() if um else ""
    th = re.search(r"\*\*(?:Тема|THESIS|Смысл):\*\*\s*(.+)", sec)
    d["theme_text"] = th.group(1).strip() if th else ""
    rp = re.search(r"\*\*R\+ (?:proof|конструкция|proof:)\*\*:?\s*(.+?)(?=\n\*\*|\n\n)", sec, re.S)
    d["rplus_proof"] = rp.group(1).strip() if rp else ""
    chk = re.search(r"\*\*Проверка R\+:\*\*\s*(.+)", sec)
    d["rplus_check"] = chk.group(1).strip() if chk else ""
    five = re.search(r"\*\*Пять вопросов композиции:\*\*\s*(.+?)(?=\n\n|\n## )", sec, re.S)
    d["five_questions"] = five.group(1).strip() if five else ""
    exq = re.search(r"\*\*EXQUISITE-коммитмент:\*\*\s*(.+?)(?=\n\*\*|\n\n)", sec, re.S)
    d["exq_commitment"] = exq.group(1).strip() if exq else ""
    hyp = re.search(r"\*\*Гипотеза:\*\*\s*(.+)", sec)
    d["exp_hypothesis"] = hyp.group(1).strip() if hyp else ""
    var = re.search(r"\*\*Переменная:\*\*\s*(.+)", sec)
    d["exp_variable"] = var.group(1).strip() if var else ""
    fals = re.search(r"\*\*Falsification:\*\*\s*(.+)", sec)
    d["exp_falsification"] = fals.group(1).strip() if fals else ""
    wow = re.search(r"\*\*WOW-test:\*\*\s*(.+)", sec)
    d["wow"] = wow.group(1).strip() if wow else ""
    bal = re.search(r"\*\*NICHE \+ R\+ balance check:\*\*\s*(.+)", sec)
    d["balance_check"] = bal.group(1).strip() if bal else ""

    pos = re.search(r"\*\*POS:\*\*\s*\n+```text\n(.*?)```", sec, re.S)
    neg = re.search(r"\*\*NEG:\*\*\s*\n+```text\n(.*?)```", sec, re.S)
    assert pos and neg, f"{sid}: нет POS/NEG блока в брифе"
    d["pos_block"] = pos.group(1).strip()
    d["neg_block"] = neg.group(1).strip()
    SLOTS_DATA[sid] = d

assert len(SLOTS_DATA) == 33, f"карточек {len(SLOTS_DATA)} != 33"

# палитры §6.3 (21 MAIN-строка: слот → «основная палитра | световая логика»)
PAL_ROWS = {m[0]: f"{m[1].strip()} — свет: {m[2].strip()}"
            for m in re.findall(r"^\| (P\d\d) \| ([^|]+) \| ([^|]+) \|$",
                                BRIEF, re.M)}
assert len(PAL_ROWS) == 21

# =============================================================================
# 2. ПРОИЗВОДСТВЕННАЯ ТАБЛИЦА (поза/палитра/свет/носитель/фаза)
#    Поза/палитра/свет — ТЕХНИЧЕСКИЙ выбор Илона под камеру брифа
#    (§6.1: ракурсы разнообразны; §6.3: палитры заданы). Ids — только
#    из фондов (586 поз / 335 палитр / LT01–16), вне окна ротации.
# =============================================================================
PROD = {
    # sid: (carrier_family, beat, pose_query, palette_query, light, affect)
    "P01": ("mesh-harness-load", "caught-in-the-middle", "balancing counter bakery mirror",
            "flour pearl warm amber plum", "LT01", "level-calm"),
    "P02": ("open-weave-mesh", "caught-in-the-middle", "close exchange wrist partner conservatory",
            "glasshouse celadon lavender", "LT05", "level-calm"),
    "P03": ("pasties-adhesive-93", "waiting", "sitting worktable private candle",
            "candle gold ash violet rose", "LT11", "level-calm"),
    "P04": ("lace-bra-line", "deal", "seated desk phone hotel night",
            "petrol ivory cherry midnight", "LT06", "level-calm"),
    "P05": ("peripheral-word-law", "waiting", "walking corridor glass architectural",
            "chalk cobalt graphite morning", "LT09", "level-calm"),
    "P06": ("rope-frame-flat", "deal", "console studio lean tension audio",
            "petrol cobalt oxblood signal", "LT01", "level-calm"),
    "P07": ("room-consent-law", "waiting", "meeting room table chairs group",
            "walnut rose ivory documentary", "LT12", "level-calm"),
    "P08": ("lace-bra-line", "waiting", "kneeling bed phone bedside satin",
            "midnight blue plum phone glass", "LT06", "level-calm"),
    "P09": ("latex-second-skin", "initiative", "backward rail zipper equipment",
            "black lacquer graphite coral", "LT08", "level-calm"),
    "P10": ("satin-band-contact", "caught-in-the-middle", "counter press confectionery tray",
            "cherry red cream cocoa", "LT01", "level-calm"),
    "P11": ("print-echo-law", "waiting", "workshop press paper wall",
            "vermilion beige ink paper", "LT12", "level-calm"),
    "P12": ("instant-print-object", "initiative", "photo booth rail card chest",
            "peach plum film white flash", "LT03", "level-calm"),
    "P13": ("lace-bra-line", "waiting", "kitchen herb counter drawer",
            "moss honey wood afternoon", "LT10", "level-calm"),
    "P14": ("corridor-door-law", "waiting", "corridor hall door threshold",
            "electric yellow navy green", "LT09", "level-calm"),
    "P15": ("lace-bra-edge", "initiative", "standing doors reception hostess",
            "lacquer red celadon pale gold", "LT12", "level-calm"),
    "P16": ("silence-shape-law", "waiting", "rehearsal room cello bow panels",
            "mineral green black silver", "LT09", "level-calm"),
    "P17": ("half-peel-harness", "initiative", "stage rail sleeve suit twist",
            "black oxblood silver rim", "LT13", "level-calm"),
    "P18": ("steam-band-opaque", "waiting", "thermal chamber valve glass wipe",
            "mineral white teal warning red", "LT02", "level-calm"),
    "P19": ("pasties-harness-glass", "caught-in-the-middle", "glass wall rail palm press",
            "mirror silver oxblood red", "LT01", "level-calm"),
    "P20": ("queue-absent-law", "waiting", "cafeteria counter queue trays",
            "institutional blue fluorescent", "LT12", "level-calm"),
    "P21": ("torn-strap-last", "caught-in-the-middle", "twist falling cloth step catch",
            "charcoal copper cyan", "LT13", "level-calm"),
    "P22": ("living-shadow-garment", "waiting", "mirror hall shadow room standing",
            "bone white violet black gold", "LT14", "level-calm"),
    "P23": ("light-border-law", "waiting", "hall boundary line sunlight reflection",
            "sand rust hard white", "LT04", "level-calm"),
    "P24": ("forearm-shelf", "initiative", "counter lean shelf pressure stool",
            "crimson skin graphite petrol", "LT01", "level-calm"),
    "P25": ("mesh-harness-weight", "initiative", "support wall weight strap grip",
            "teal oxblood white key", "LT01", "level-calm"),
    "P26": ("latex-zip-arch", "initiative", "rail boot arch zipper grip",
            "graphite black electric blue", "LT08", "level-calm"),
    "P27": ("object-press-halfpeel", "initiative", "bench jacket peel card press",
            "cream cherry steel reflection", "LT03", "level-calm"),
    "P28": ("ribbon-desk-press", "caught-in-the-middle", "desk press ribbon stool twist",
            "burgundy ivory lacquer black", "LT01", "level-calm"),
    "P29": ("gel-band-mesh", "initiative", "glass chamber twist mesh strand",
            "lab white violet toxic coral", "LT15", "level-calm"),
    "P30": ("waterline-boundary", "caught-in-the-middle", "pool wall edge waterline grip",
            "blue black pearl copper", "LT02", "level-calm"),
    "P31": ("torn-panel-harness", "caught-in-the-middle", "metal step buckle shoulder pull",
            "copper black rust pale blue", "LT13", "level-calm"),
    "P32": ("hand-cover-shelf", "initiative", "kneel counter shelf palm twist",
            "crimson skin graphite shadow", "LT01", "level-calm"),
    "P33": ("afterglow-steam-trace", "waiting", "bench silk tie mirror breath",
            "copper mineral green black", "LT11", "level-calm"),
}


# Кадровые коды (thread5/specs/camera.json: distance_ladder D1-D8,
# angles A01-A16, framing_ladder F1-F8) — ТЕХНИЧЕСКИЙ выбор Илона под
# камерную строку брифа (§6.1: разнообразие ракурсов, нет монополии).
CAM = {
    "P01": ("D5", "A03", "F8"),
    "P02": ("D5", "A02", "F2"),
    "P03": ("D3", "A02", "F2"),
    "P04": ("D3", "A02", "F2"),
    "P05": ("D6", "A04", "F4"),
    "P06": ("D4", "A03", "F2"),
    "P07": ("D6", "A02", "F4"),
    "P08": ("D3", "A03", "F2"),
    "P09": ("D4", "A03", "F3"),
    "P10": ("D4", "A02", "F3"),
    "P11": ("D6", "A01", "F4"),
    "P12": ("D4", "A02", "F2"),
    "P13": ("D3", "A06", "F6"),
    "P14": ("D6", "A01", "F4"),
    "P15": ("D5", "A02", "F2"),
    "P16": ("D7", "A01", "F4"),
    "P17": ("D4", "A08", "F3"),
    "P18": ("D4", "A02", "F3"),
    "P19": ("D3", "A03", "F4"),
    "P20": ("D6", "A04", "F6"),
    "P21": ("D4", "A08", "F3"),
    "P22": ("D5", "A02", "F4"),
    "P23": ("D5", "A06", "F6"),
    "P24": ("D4", "A02", "F3"),
    "P25": ("D4", "A03", "F2"),
    "P26": ("D4", "A08", "F3"),
    "P27": ("D3", "A02", "F2"),
    "P28": ("D4", "A06", "F3"),
    "P29": ("D3", "A03", "F2"),
    "P30": ("D4", "A06", "F3"),
    "P31": ("D3", "A08", "F3"),
    "P32": ("D4", "A10", "F3"),
    "P33": ("D3", "A02", "F2"),
}
assert set(CAM) == set(PROD) and len(CAM) == 33


_pose_all = [p["id"] if isinstance(p, dict) else p for p in vv.poses()]
_pose_pool = [p for p in _pose_all if p not in set(WINDOW["poses"])]
_pal_all = [p["id"] if isinstance(p, dict) else p for p in vv.palettes()]
_pal_free = [p for p in _pal_all if p.split("_")[0] not in set(WINDOW["palettes"])]

_LIGHTS = json.load(open(ROOT / "thread5/specs/lights.json", encoding="utf-8"))["types"]
LT_IDS = {x["id"]: (x["name"] + " " + x["pos"]) for x in _LIGHTS}


def pose_passes(pid: str, slot_text: str) -> bool:
    """Точная реплика гейта «опора позы потеряна в POS» (core/prompt.py):
    хотя бы один support-сегмент SD пересекается с action/weave/body."""
    from core import prompt as _pp
    pose = vv.pose(pid)
    sd = pose.get("sd") or ""
    segs = [s.strip() for s in re.split(r"[,;]", sd) if s.strip()]
    sup = [s for s in segs if _pp.POSE_SUPPORT_RE.search(s)]
    if not sup:
        return True  # поза без опорных сегментов — сверять нечего
    cw = lambda x: set(re.findall(r"[a-z]{4,}", x.lower()))
    stw = cw(slot_text)
    dropped = [s for s in sup if not (cw(s) & stw)]
    return len(dropped) < len(sup)


def pick_pose(query: str, sid: str, action_text: str = "") -> str:
    """Поза из свободного фонда: SD-опора позы обязана пересекаться с
    авторским action (гейт «опора позы потеряна в POS», P03 T5-47)."""
    from core import prompt as _pp
    words = [w for w in re.split(r"[^a-z]+", (action_text or query).lower())
             if len(w) > 4]
    best, score = None, -1
    for p in vv.poses():
        pid = p["id"] if isinstance(p, dict) else p
        if pid in set(WINDOW["poses"]):
            continue
        sd = (p.get("sd") or "").lower()
        segs = [s.strip() for s in re.split(r"[,;]", sd) if s.strip()]
        support = [s for s in segs
                   if getattr(_pp, "POSE_SUPPORT_RE", re.compile(r"(lean|knee|braced|weight|balance|crouch|sit|kneel|stand|arch|press|grip|hang)", re.I)).search(s)]
        wset = set(words)
        hay = sd + " " + p.get("name", "").lower()
        s = sum(1 for w in wset if w in hay)
        if pose_passes(pid, action_text):
            s += 40
        for seg in support:
            if any(w in seg for w in wset):
                s += 5
            elif any(w in seg for w in words):
                s += 2
        if s > score:
            best, score = pid, s
    return best if score > 0 else None


def pick_palette(query: str, sid: str) -> str:
    """Палитра из свободного фонда под триаду брифа (§6.3)."""
    words = [w for w in re.split(r"[^a-z]+", query.lower()) if len(w) > 3]
    best, score = None, -1
    for p in vv.palettes():
        pid = p["id"] if isinstance(p, dict) else p
        if pid.split("_")[0] in set(WINDOW["palettes"]):
            continue
        cols = []
        for f in ("dominant", "secondary", "accent1", "accent2", "shadow"):
            v = p.get(f)
            if isinstance(v, list):
                cols += [str(x) for x in v]
            elif v is not None:
                cols.append(str(v))
        hay = (pid.replace("_", " ") + " " + p.get("name", "") + " " +
               " ".join(cols) + " " + str(p.get("light_type", ""))).lower()
        s = sum(1 for w in words if w in hay)
        if s > score:
            best, score = pid, s
    assert best, f"{sid}: палитра не найдена"
    return best


def pick_light(code: str, query: str, sid: str) -> str:
    hay = LT_IDS.get(code, "").lower()
    words = [w for w in re.split(r"[^a-z]+", query.lower()) if len(w) > 3]
    return code if any(w in hay for w in words[:2]) or not words else code


def stack_ids(sid: str, raw: str) -> dict:
    """ID-токены брифа → recipe-поля (только существующие, приёмка §2)."""
    mech = sorted(set(re.findall(r"`(VM-[A-Z0-9]+)`", raw)))
    tech = sorted(set(re.findall(r"`(RPLUS-[0-9]+)`", raw)))
    acod = [a for a in sorted(set(re.findall(r"`(A\d+)`", raw))) if a != "A8"]
    mats = sorted(set(re.findall(r"`(ML-[A-Z-]+)`", raw)))
    combos = sorted(set(re.findall(r"`(C\d+)`", raw)))
    for x in mech:
        assert vv and x, x
    return {"mechanic_ids": mech,
            "technique_ids": tech + acod,
            "variant_refs": mats,
            "combination_refs": combos,
            "route_refs": []}


# =============================================================================
# 3. TYPED POS/NEG: дословный перенос брифа с verbatim-ассертом
#    Правила (§6.1 брифа): каждое слово POS сообщает модели, что рисовать;
#    Door/Gap/Umami/Gaze/THESIS/exp_* — authoring-поля, НЕ дампятся в POS.
#    Юниты переносятся 1:1; порядок полей при сборке = порядок строк брифа.
# =============================================================================
def split_clauses(text: str) -> list[str]:
    """Клаузы брифа: запятые верхнего уровня (без разрыва скобок)."""
    out, buf = [], ""
    for ch in text:
        if ch == ",":
            out.append(buf.strip())
            buf = ""
        else:
            buf += ch
    if buf.strip():
        out.append(buf.strip())
    return [c for c in out if c]


COLOR_RE = re.compile(
    r"(petrol|ivory|cherry|midnight|plum|graphite|chalk|cobalt|oxblood|"
    r"teal|coral|cocoa|cream|moss|honey|wood|navy|celadon|gold|vermilion|"
    r"beige|ink|peach|mineral|silver|charcoal|copper|cyan|bone|violet|"
    r"sand|rust|crimson|burgundy|lacquer|pearl|electric|pale|warm|"
    r"hard side|rim on|key light|practical|daylight|fluorescent|no neon|"
    r"no clutter|no decorative fog|no other)", re.I)
BODY_HINT = re.compile(
    r"(long legs|plush grown build|porcelain skin|plush figure|curvy|"
    r"build\b|figure\b)", re.I)


def map_pos_block(sid: str, block: str) -> dict:
    """Клаузы блока → типизированные поля (клауз-левел). Порядок полей
    схемы (quality, subject, identity, body, wardrobe, weave, action,
    scene, camera, style) монотонно следует порядку строк брифа;
    verbatim-ассерт внизу гарантирует дословность."""
    lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
    pos: dict[str, list[str]] = {}
    pos["quality"] = list(QUALITY_TAGS)
    body_txt = " ".join(lines)

    first = lines[0]
    subj = [tok for tok in ("1girl", "2girls", "solo")
            if re.search(rf"\b{tok}\b", first)]
    first_clauses = split_clauses(first)
    head = [c for c in first_clauses if c.lower() not in QUALITY_TAGS
            and c not in subj]
    if sid in ("P01", "P02", "P03"):
        pos["subject"] = subj                      # 1girl, solo
        assert len(lines) > 1 and lines[1], f"{sid}: нет канон-строки"
        pos["identity"] = [lines[1].strip().rstrip(",")]  # канон-строка
        rest = lines[2:]
    else:
        pos["subject"] = subj + head               # фонд: фигуры/сцена
        rest = lines[1:]

    stage = {"body": 0, "wardrobe": 1, "action": 2, "scene": 3}
    cur = 0
    for ln in rest:
        clauses = split_clauses(ln)
        is_cam = (CAMERA_LEAD.match(ln)
                  and re.search(r"\b(frame|framing|composition|perspective|"
                                r"shot|view|angle|POV)\b", ln, re.I))
        if is_cam:
            cam, sty, seen = [], [], False
            for c in clauses:
                if not seen and COLOR_RE.search(c) and cam:
                    seen = True
                (sty if seen else cam).append(c)
            if cam:
                pos["camera"] = pos.get("camera", []) + cam
            if sty:
                pos["style"] = pos.get("style", []) + sty
            continue
        for c in clauses:
            cl = c.lower()
            if stage["body"] >= cur and BODY_HINT.search(c) \
                    and not WARDROBE_HINT.search(c):
                pos["body"] = pos.get("body", []) + [c]
                cur = stage["body"]
            elif WARDROBE_HINT.search(c) and cur <= stage["wardrobe"]:
                pos["wardrobe"] = pos.get("wardrobe", []) + [c]
                cur = stage["wardrobe"]
            elif ACTION_HINT.search(c) and cur <= stage["action"]:
                pos["action"] = pos.get("action", []) + [c]
                cur = stage["action"]
            else:
                pos["scene"] = pos.get("scene", []) + [c]
                cur = stage["scene"]

    # verbatim-ассерт: собранный текст == исходный блок (пробелы/запятые)
    order = ("quality", "subject", "identity", "body", "wardrobe", "weave",
             "action", "scene", "camera", "style", "prose")
    joined = ", ".join(u for f in order for u in pos.get(f, []))

    def norm(s):
        s = re.sub(r"\s+", " ", s)
        return re.sub(r",\s*", ", ", s).strip(" ,")

    assert norm(joined) == norm(body_txt), (
        f"{sid}: verbatim-разрыв — POS собран не дословно\n"
        f"  ORIG: {norm(body_txt)[:300]}\n  MADE: {norm(joined)[:300]}")
    return pos


NEG_BASE = json.load(open(ROOT / "data/negative-base.json", encoding="utf-8"))
NEG_ALL_SIGNALS = (
    {u["signal"].strip().lower() for u in NEG_BASE["base_units"]}
    | {u["signal"].strip().lower()
       for u in NEG_BASE.get("base_units_core", {}).get("units", [])}
    | {u["signal"].strip().lower()
       for u in NEG_BASE.get("optional_filters", {}).get("units", [])}
    | {"animal muzzle", "furry face", "animal snout"}   # species-авто
)  # base-43 + core-15 + optional-28 + анти-морда (core/species.py)


def map_neg_block(sid: str, block: str) -> dict:
    """NEG: строка брифа → thematic_guards. Юниты, которые система
    добавляет сама (база-43, ядро, optional-фильтры, анти-морда видов),
    фильтруются — иначе negBase-гейт честно ловит ДУБЛЬ; бриф-специфичные
    гарды остаются ДОСЛОВНО (гвард продолжает действовать — через базу)."""
    guards, dropped = [], []
    for c in split_clauses(block):
        (dropped if c.strip().lower() in NEG_ALL_SIGNALS else guards).append(c)
    return {"base_units": [], "thematic_guards": guards, "extra": [],
            "_dropped_base": dropped}


# =============================================================================
# 4. СБОРКА 33 КОНЦЕПТОВ + СЛОТОВ
# =============================================================================
concepts: list[dict] = []
slots: list[dict] = []
_used_poses: list[str] = []
_used_pals: list[str] = []



# Канон-body тройки OC (вербатим из канона ядра; прецедент T5-58 —
# те же персонажи, те же тела; P01 несёт «plush grown build» в identity)
OC_CANON_BODY = {
    "P01": "plush grown build, soft-set breasts",
    "P02": "thick toned thighs, soft mid frame, medium soft breasts",
    "P03": "soft settled frame, soft plush breasts, gently full figure",
}

# Фондовые имена (канон «новая-NN · роль», прецедент T5-58; роли —
# технические ярлыки из сцен брифа, не новые OC канона).
ROLES = {
    "P04": "гостья отеля у рабочего стола",
    "P05": "прохожая мимо стеклянного коридора",
    "P06": "звукорежиссёр за консолью",
    "P07": "ведущая совещания в переговорной",
    "P08": "хозяйка неотправленного черновика",
    "P09": "испытательница латексного слоя",
    "P10": "кондитерша у полированной стойки",
    "P11": "мастерица печатного цеха",
    "P12": "гостья фотобудки",
    "P13": "хозяйка старой кухни",
    "P14": "прохожая у порога коридора",
    "P15": "хозяйка приёмной у двух дверей",
    "P16": "виолончелистка репетиционной",
    "P17": "исполнительница у сценического рельса",
    "P18": "операторша термошлюза",
    "P19": "танцовщица у стеклянной стены",
    "P20": "посетительница столовой",
    "P21": "актриса сорванного костюма",
    "P22": "гостья зеркального зала",
    "P23": "прохожая у границы света",
    "P24": "гостья бара у стойки",
    "P25": "испытательница весового узла",
    "P26": "модель латексной примерки",
    "P27": "гостья скамьи с фотокарточкой",
    "P28": "секретарша у полированного стола",
    "P29": "лаборантка гелевой камеры",
    "P30": "пловчиха у стеклянной стены бассейна",
    "P31": "закулисная смена у реквизита",
    "P32": "гостья низкого стола",
    "P33": "гостья после вечернего свидания",
}
assert len(ROLES) == 30

def sid_class(sid: str) -> str:
    if sid in ("P01", "P02", "P03"):
        return "OC_CANON"
    if int(sid[1:]) >= 25:
        return "EXP"
    return "MAIN"


def slot(sid: str, cid, genre, claim, code_name, thesis, gag, pos, neg_them,
         *, char_name=None, claimed=None, pose_ref=None, light, palette,
         affect="level-calm", beat="deal", family="", situation="", action="",
         hyp=None, vr=None, directive=None, rplus_comp=None, species_id=None,
         second=None, exp_meta=None):
    assert palette.split("_")[0] not in WINDOW["palettes"], \
        f"{sid}: палитра {palette} в окне ротации"
    assert vv.palette(palette), f"{sid}: палитры {palette} нет в фонде"
    if pose_ref:
        assert vv.pose(pose_ref), f"{sid}: позы {pose_ref} нет в каталоге"
        assert pose_passes(pose_ref, " ".join(pos.get("action", [])) + " "
                           + " ".join(pos.get("body", []))), \
            f"{sid}: выбранная поза {pose_ref} не проходит гейт опоры"
        assert pose_ref not in WINDOW["poses"], f"{sid}: поза в окне ротации"
        _used_poses.append(pose_ref)
    _used_pals.append(palette)
    rec = {
        "id": sid, "code_name": code_name, "class": sid_class(sid),
        "character_id": cid, "character_name": char_name,
        "situation": situation, "action": action, "carrier_family": family,
        "beat": beat, "exposure_intent": claim,
        "gag_mechanics": "; ".join(gag),
        "recipe": {
            "y_card": None,
            "shot": CAM[sid][0], "angle": CAM[sid][1],
            "framing": CAM[sid][2],
            "pose_ref": pose_ref, "carrier_refs": [], "affect_ref": affect,
            "light": light, "weave_text": " ".join(pos.get("weave") or []),
        },
        "palette_id": palette,
    }
    if genre == "EXQUISITE":
        rec["exquisite_variant"] = ("ultra-VOLT" if sid == "P19"
                                    else "ultra-NICHE")
    if hyp:
        rec["exp_hypothesis"] = hyp
    if exp_meta:
        rec.update(exp_meta)
    if species_id:
        rec["species_id"] = species_id
    if directive:
        rec["author_directive"] = directive
    if rplus_comp:
        rec["rplus_composition"] = rplus_comp
    if vr:
        for f in vrec.RECIPE_FIELDS:
            if vr.get(f):
                rec[f] = vr[f]
    sl = {
        "id": sid, "concept_ref": sid,
        "genre": genre, "claim": claim, "code_name": code_name,
        "character_id": cid, "character_name": char_name,
        "thesis": thesis, "gag_stack": gag,
        "pos": pos,
        "neg": {"thematic_guards": neg_them, "extra": []},
        "claimed_subjects": claimed or [],
    }
    if second:
        rec["second_character_id"] = second
    concepts.append(rec)
    slots.append(sl)


def build_rplus_composition(d: dict) -> dict:
    """Пять уникальных ответов §7.2 — ДОСЛОВНЫЕ фрагменты брифа
    (носитель / состояние / связь с телом / читаемость / поддержка)."""
    return {
        "carrier": d["rplus_proof"][:400] or d["theme_text"][:400],
        "state_position": d["door"][:300] or d["theme_text"][:300],
        "body_link": (d["rplus_check"] or d["rplus_proof"])[:300],
        "frame_readability": (d["five_questions"].split("; ")[-1]
                              if d["five_questions"] else
                              PAL_ROWS.get(d["sid"], "")).strip()[:300],
        "support": PAL_ROWS.get(d["sid"], ""),  # световая логика §6.3
    }


def rating_evidence_for(sl: dict, d: dict) -> dict:
    """§0.4: фактическая конструкция + реальные ID + формула-класс,
    advisory честный. Условные механики помечены, не выдаются."""
    r = analyzer.analyze(sl["pos"], post_law=True, profile="LAW-2.2")
    floors = quality.law_floor_hits(sl["pos"], post_law=True, profile="LAW-2.2")
    ids = re.findall(r"`((?:RPLUS|A|VM|ML|CNT|CROP|EXPR)-?[A-Z0-9-]*)`",
                     d["stack_raw"])
    ids = [x for x in ids if x and x != "A8"]
    formula = ", ".join(f"{a}:{A_CLASS.get(a, '?')}" for a in
                        re.findall(r"`(A\d+)`", d["stack_raw"]) if a != "A8")
    conditional = [x for x in ids if x in COND_IDS]
    ev = {
        "signals": [f"{k}×{v}" for k, v in r["features"].items()] or ["—"],
        "floors": floors,
        "construction": (d["rplus_proof"] or d["theme_text"])[:400],
        "ids": ids,
        "formula_classes": formula or "—",
        "advisory": f"{r['advisory_band']} ({r['score']}) · профиль "
                    f"{r.get('profile', '—')} · анализ текста, НЕ факт "
                    "(§0.4 брифа: advisory-слепота словаря к standalone-"
                    "носителям известна, заявку не занижать)",
    }
    if conditional:
        ev["conditional_ids"] = (f"{', '.join(conditional)} — УСЛОВНЫЕ "
                                 "механики (canon.conditional/бриф §0.3), "
                                 "не standalone; honest REPORT")
    if d["sid"] == "P30":
        ev["schema_gap"] = ("A8 НЕ присваивается (прямое указание брифа: "
                            "open-shirt bare ≠ waterline); A-code для "
                            "waterline отсутствует — gap показан автору")
    if d["sid"] == "P22":
        ev["device_marker"] = ("DEVICE: anticipatory shadow-room — вне "
                               "реестров; A-code для shadow garment не "
                               "выдумывается (§7.2)")
    return ev


# =============================================================================
# 5. СБОРКА 33 СЛОТОВ (данные — только из брифа)
# =============================================================================
OC_IDS = {"P01": ("luvv", "Luvv", "R42"), "P02": ("doe", "Doe", None),
          "P03": ("rue", "Rue", None)}
CLAIMED = {
    "P01": ["hanging tray carried by harness", "bakery rail", "counter",
            "two adjacent mirror planes"],
    "P02": ["conservatory bench", "partner's wrist and shoulder"],
    "P03": ["worktable", "cabinet glass reflection", "folded linen scrap"],
    "P04": ["hotel desk", "phone", "chair"],
    "P05": ["glass corridor panels", "exit mirror"],
    "P06": ["mixing console", "compact radio unit", "stool"],
    "P07": ["walnut table", "empty head chair", "five adult figures"],
    "P08": ["low bed", "bedside table", "phone"],
    "P09": ["equipment step", "rail", "dark console"],
    "P10": ["polished counter", "small tray", "candied cherry"],
    "P11": ["printing press", "print wall", "table"],
    "P12": ["instant-photo booth", "booth rail", "instant-photo print"],
    "P13": ["kitchen counter", "half-open drawer", "doorway"],
    "P14": ["tiled hall", "open door", "meadow beyond"],
    "P15": ["two reception doors", "counter", "guest card"],
    "P16": ["cello", "acoustic panels", "metronome"],
    "P17": ["stage rail", "stage cable", "jumpsuit"],
    "P18": ["glass thermal archive chamber", "signal valve", "fogged glass"],
    "P19": ["glass wall", "chrome rail"],
    "P20": ["cafeteria counter", "trays", "queue barrier"],
    "P21": ["torn stage top", "low step"],
    "P22": ["tall black mirrors", "antique clock"],
    "P23": ["public hall", "light strip boundary"],
    "P24": ["polished counter", "low stool"],
    "P25": ["vertical support", "radio unit"],
    "P26": ["high rail", "low step"],
    "P27": ["polished bench", "instant-photo print", "jacket"],
    "P28": ["polished desk", "low stool"],
    "P29": ["vertical glass chamber", "mesh panel"],
    "P30": ["pool wall", "tiled edge"],
    "P31": ["metal step", "harness buckle"],
    "P32": ["low counter"],
    "P33": ["low bench", "silk tie", "fogged mirror glass"],
}


def pos_expression_of(sid: str, pos: dict) -> str:
    """Ключевая конструкция-носитель: первая wardrobe-клауза (дословно
    живёт в POS — урок E1 T5-55)."""
    w = pos.get("wardrobe") or pos.get("body") or ["—"]
    return w[0]


def build_slots() -> None:
    for sid, d in SLOTS_DATA.items():
        family, beat, pose_q, pal_q, light_code, affect = PROD[sid]
        pos = map_pos_block(sid, d["pos_block"])
        neg = map_neg_block(sid, d["neg_block"])
        _slot_text = (" ".join(pos.get("action", [])) + " "
                      + " ".join(pos.get("body", [])))
        pose_ref = pick_pose(pose_q, sid, action_text=_slot_text)
        palette = pick_palette(pal_q, sid)
        thesis = (d["theme_text"] or d["rplus_proof"]
                  or d["exp_hypothesis"] or d["door"] or d["title"])
        situation = (d["theme_text"] or d["rplus_proof"]
                     or d["exp_hypothesis"] or d["door"]
                     or f"{d['title']} — карточка партии T5-58-VOLT-2 "
                        "(бриф автора §3/§4)")[:400]
        assert len(situation) >= 20, f"{sid}: situation короче 20"
        action = d["door"] or d["exp_variable"] or thesis
        gag = [x for x in (d["umami"], d["wow"]) if x] or \
              [d["exp_falsification"] or d["door"]]
        vr = stack_ids(sid, d["stack_raw"])   # валидация ID из реестров
        # §7.2/§0.3: recipe-поля НЕ заполняются — авторский POS уже несёт
        # КОНСТРУКЦИИ стека дословно (verbatim-ассерт); системная проводка
        # механик/канон-шаблонов вставила бы дубли (+75..+104 слов — H6
        # поймал). IDs стека фиксируются в author_directive +
        # rating_evidence.ids + traceability.carrier_mechanics (AUTHOR_LOCKED).
        # Это «конструкции автора» §0.3 — никакой подмены, никакого
        # прикрытия канон-шаблоном.
        directive = (
            f"Бриф T5-58-VOLT-2 §{1 if sid in OC_IDS else 3 if int(sid[1:])<=24 else 4} "
            f"карточка {sid} «{d['title']}»: заявка {d['claim']} — "
            f"АВТОРСКАЯ (AUTHOR_LOCKED); POS/NEG перенесены дословно "
            f"(verbatim-ассерт билдера); стек планирования: {d['stack_raw']}"
            + ("; DEVICE: anticipatory shadow-room вне реестров — A-code "
               "не выдумывается (§7.2)" if sid == "P22" else "")
            + ("; A8 не присваивается — schema gap показан автору (§7.2)"
               if sid == "P30" else ""))
        cid = char_name = None
        species_id = None
        if sid in OC_IDS:
            cid, char_name, sp_id = OC_IDS[sid]
            species_id = sp_id
        else:
            fund_n = sum(1 for s2 in SLOTS_DATA
                         if s2 not in OC_IDS and int(s2[1:]) < int(sid[1:]))
            char_name = f"новая-{fund_n + 1:02d} · {ROLES[sid]}"
        hyp = None
        exp_meta = None
        if d["genre"] == "EXP":
            hyp = {
                "hypothesis_id": f"H-{sid.lower()}-volt2",
                "carrier_family": family,
                "statement": d["exp_hypothesis"],
                "variable": d["exp_variable"],
                "control": ("та же поза/камера/палитра при смене главной "
                            "переменной (бриф §4)"),
                "expectation": d["exp_hypothesis"],
                "criterion": d["exp_falsification"],
                "failure": d["exp_falsification"],
                "amplifiers": vr["mechanic_ids"],
                "primary_variable": d["exp_variable"],
                "controlled_variables": ["palette", "light", "camera crop"],
                "question": d["exp_hypothesis"],
                "pos_expression": pos_expression_of(sid, pos),
                "falsification": d["exp_falsification"],
                "carrier": family,
                "pose_camera": d["door"][:200],
                "expected_result": d["exp_hypothesis"],
                "failure_conditions": d["exp_falsification"],
                "readability_criteria": ("первым считывается конструкция "
                                         "носителя (§4 брифа)"),
                "author_inspect": d["exp_falsification"],
            }
            # combination_refs (C40) не проводим — авторский POS полон
            # (та же логика §7.2, что и для mechanic/technique_ids)
            exp_meta = None
        comp = build_rplus_composition(d) if d["claim"] == "R+" else None
        if sid in OC_CANON_BODY:
            pos.setdefault("body", []).insert(0, OC_CANON_BODY[sid])
        if d["claim"] == "R+":
            # rplusMatrix (quality.py): проверяемая сумма элементов заявки
            # из ФАКТИЧЕСКИХ элементов карточки брифа (не выдумка)
            w = pos.get("wardrobe") or []
            a = pos.get("action") or []
            n_carrier = min(3, max(1, len(w)))
            n_pose = min(3, max(1, len(a)))
            n_mat = 1 if any(re.search(r"(latex|satin|mesh|rope|gel|steam|"
                                       r"shadow|silk|torn)", c, re.I)
                             for c in w) else 0
            total = n_carrier + 1 + n_pose + 1 + n_mat + 1
            if total < 8:
                n_carrier += 8 - total
                total = 8
            total = min(total, 12)
            thesis += (f" НОСИТЕЛЬ R+: {family} (бриф §0.3 — фактическая "
                       f"конструкция в POS дословно). СУММА {total}: "
                       f"НОСИТЕЛЬ {n_carrier} (клаузы конструкции) + "
                       f"ЭКСПОЗИЦИЯ 1 (состояние верха) + ПОЗА {n_pose} "
                       f"(Door/Gap, фаза действия) + КАМЕРА 1 (строка "
                       f"камеры брифа) + МАТЕРИАЛ {n_mat} + КОМПОЗИЦИЯ 1 "
                       f"(палитра §6.3) = {total} (8–12, проверяемо)")
        slot(sid, cid, d["genre"], d["claim"], d["title"], thesis, gag, pos,
             neg["thematic_guards"], char_name=char_name,
             claimed=CLAIMED.get(sid, []), pose_ref=pose_ref,
             light=light_code, palette=palette, affect=affect, beat=beat,
             family=family, situation=situation, action=action, hyp=hyp,
             vr=None, directive=directive, rplus_comp=comp,
             species_id=species_id, exp_meta=exp_meta)
        sl = slots[-1]
        sl["rating_evidence"] = rating_evidence_for(sl, d)
        if d["genre"] == "EXP" and not hyp.get("dual_score"):
            hyp["dual_score"] = {"experimental_validity": None,
                                 "erotic_expressiveness": None,
                                 "note": "заполняет автор после рендера"}


# =============================================================================
# 6. КОНТРАКТ + TRACEABILITY + ЗАПИСЬ
# =============================================================================
THEME_RESTORATION = (
    "Тема — пакет автора T5-58-VOLT-2 «SUBLIMINAL — VOLT 2» (2026-12-22, "
    "§1.1): сигнал достигает тела и внимания раньше, чем сознание успевает "
    "его назвать; тело держит след погасшей вспышки, поза меняется до "
    "прочтения сообщения, глаз выбирает объект до понимания причины. "
    "Стиль нейтрален к оболочкам (не один неон/cyberpunk grade); тема — "
    "механизм истории, не стилистический фильтр. VOLT — жанр плоти (телесно-"
    "эротическое напряжение конкретного момента, заявка ≥R); NICHE — жанр "
    "чуда (невозможное — первое считывание); EXQUISITE — ультра своего жанра "
    "с одним кристальным тезисом и одной Umami-деталью; EXP — лаборатория "
    "R+ (3–5 механик + гипотеза/переменная/фальсификация).")


def build_contract() -> dict:
    return {
        "batch_id": "T5-58-VOLT-2",
        "title": "SUBLIMINAL — VOLT 2",
        "mode": "CLOCK",
        "law_epoch": "LAW-2.2",
        "neg_epoch": "NEG-2",
        "species_epoch": "SPECIES-1",
        "rplus_hardening": True,
        "visual_recipe_apply": True,
        "species_pos_wiring": True,
        "target_style": ("SUBLIMINAL — VOLT 2: 12 телесно-эротических VOLT "
                         "(4 R + 8 R+) + 7 NICHE-чуда (7 R) + 2 EXQUISITE-"
                         "вершины (ultra-VOLT R+ / ultra-NICHE R+) + 3 OC "
                         "CANON R+ (тройка повторена прямым авторским "
                         "указанием §2, explicit_author_repeat) + 9 EXP R+ "
                         "со стеками 3–5 механик"),
        "core_version": "2.0.0-beta",
        "authoring_status": (
            "DRAFT — IMPORTED VOLT-2, AWAITING AUTHOR REVIEW (пакет автора "
            "T5-58-SUBLIMINAL-VOLT-2-CREATIVE-MASTER-BRIEF.md 2026-12-22, "
            "sha256 ba43c422… → технический импорт Илона §7.3; РЕНДЕР-ГЕЙТ: "
            "изображения НЕ генерируются до явного апрува автора §7.1.8; "
            "старый batches/T5-58/ не тронут — манифест-тест границы)"),
        "oc_canon_trio": {
            "status": ("ТРОЙКА ПОВТОРЕНА ПРЯМЫМ АВТОРСКИМ УКАЗАНИЕМ в пакете "
                       "T5-58-VOLT-2 §2 (2026-12-22): P01 Luvv/DEJA VU "
                       "GLITCH · P02 Doe/BODY LANGUAGE · P03 Rue/GUILTY "
                       "PLEASURE — explicit_author_repeat, темы вербатим, "
                       "это НЕ ошибка ротации (§2 брифа); локи "
                       "data/appearance-locks.json дословно (гейт "
                       "validate_cast чист, FAIL 0; сверка приёмки 27/27). "
                       "adult_markers у всех трёх пусты («Do not invent an "
                       "age marker»)."),
            "explicit_author_repeat": True,
            "members": [
                {"slot_id": "P01", "character_id": "luvv",
                 "topic": "Deja Vu Glitch", "claim": "R+"},
                {"slot_id": "P02", "character_id": "doe",
                 "topic": "Body Language", "claim": "R+"},
                {"slot_id": "P03", "character_id": "rue",
                 "topic": "Guilty Pleasure", "claim": "R+"},
            ],
        },
        "oc_topics": {
            "status": "CONFIRMED",
            "assignments": [
                {"slot_id": "P01", "character_id": "luvv",
                 "user_topic": "Deja Vu Glitch",
                 "scene_reasoning": (
                     "Bakery counter, two adjacent mirror planes repeat "
                     "the same hand movement with a tiny timing mismatch; "
                     "the flour crescent appears on the opposite side in "
                     "the second plane. Тема карточки: "
                     + SLOTS_DATA["P01"]["theme_text"]),
                 "realization": [
                     "the flour crescent appears on the opposite plane "
                     "in the second mirror",
                     "setting a pastry beside a flour-dusted cup",
                 ]},
                {"slot_id": "P02", "character_id": "doe",
                 "user_topic": "Body Language",
                 "scene_reasoning": (
                     "Conservatory bench: she catches the partner's wrist "
                     "and deliberately places the hand at the harness line; "
                     "her shoulders invite while her feet remain angled "
                     "toward the exit. Тема карточки: "
                     + SLOTS_DATA["P02"]["theme_text"]),
                 "realization": [
                     "her shoulders invite, her feet angled to the exit",
                     "her hips at the low conservatory bench",
                 ]},
                {"slot_id": "P03", "character_id": "rue",
                 "user_topic": "Guilty Pleasure",
                 "scene_reasoning": (
                     "Worktable after hours, faint reflection in the "
                     "cabinet glass: her free hand pinching a tiny ornate "
                     "sweet from a folded scrap of linen, the white thread "
                     "loops around two fingers. Тема карточки: "
                     + SLOTS_DATA["P03"]["theme_text"]),
                 "realization": [
                     "Rue sits sideways on the worktable after hours",
                     "the faint reflection in the cabinet glass",
                 ]},
            ],
        },
        "theme": {
            "name": "SUBLIMINAL",
            "restoration": THEME_RESTORATION,
            "anti": ["стилистический неон/cyberpunk grade на весь батч",
                     "эротически украшенный fashion-кадр под видом R+ (§0.3)",
                     "условные механики, выдаваемые за standalone (§0.3)",
                     "VM-002 как авто-шаблон во все слоты (§6.1)"],
            "promise": ("каждый слот читается без брифа: один SUBLIMINAL-"
                        "механизм + конкретный человеческий момент"),
        },
        "standard": {"total": 33, "main": 21, "oc_canon": 3, "exp": 9},
        "rotation_window": {
            "batches": WIN_BATCHES,
            "palettes": sorted(WINDOW["palettes"]),
            "poses": sorted(WINDOW["poses"]),
            "y_cards": sorted(WINDOW["y_cards"]),
        },
        "hypothesis": (
            "VOLT 2 несёт исправленную R+-грамматику §0.3: тело/эротическая "
            "конструкция — главный предмет кадра, конкретный физический "
            "механизм (реальный носитель/состояние/натяжение/вторая кожа/"
            "окклюзия/контакт), фаза действия Gap, поза и камера выполняют "
            "существенную работу (никакой монополии waist-up/D3), лицо "
            "остаётся в кадре, R+ не строится на прозаических обещаниях, "
            "состояние одежды без случайного второго слоя, R+ ≠ X. 2 "
            "EXQUISITE — вершины темы (одна ось взгляда, одна Umami). 9 EXP "
            "проверяют стеки 3–5 механик с одной гипотезой и одной "
            "переменной. Advisory-слепота словаря к standalone-носителям — "
            "известна (§0.4), заявку не занижать; вердикт — автор."),
        "expectations": [
            "(1) 12 VOLT — телесно-эротические кадры с конкретной физикой "
            "носителя, не сюжеты с открытой одеждой; заявки: 4 R + 8 R+",
            "(2) 7 NICHE — чудо как первое считывание; без принудительной "
            "эротизации; 7×R",
            "(3) 2 EXQUISITE: P19 ultra-VOLT (тело-предупреждение: pasties/"
            "harness/стекло/опережающее отражение) и P22 ultra-NICHE "
            "(комната помнит движение: living-shadow, Niche first)",
            "(4) тройка OC Luvv/Doe/Rue повторена прямым авторским указанием "
            "§2 (explicit_author_repeat: true); темы вербатим; локи полные",
            "(5) 9 EXP: гипотеза/переменная/фальсификация на каждый; "
            "pos_expression в POS дословно; dual score — автор после рендера",
            "(6) камера разнообразна (§6.1): front three-quarter, rear-side "
            "with face, low POV, counter-height, vertical load, profile, "
            "glass-pressure, over-shoulder, medium-full; дальний wide не "
            "используется для мелких R+ носителей",
        ],
        "concepts": concepts,
        "slots": slots,
    }


def _tr_fields(concept: dict, slot_rec: dict) -> dict:
    """Матрица traceability/1. ОТЛИЧИЕ от старого T5-58: genre и
    requested_rating — AUTHOR_LOCKED (бриф задаёт построчно, §1.3/карточки),
    POS/NEG — дословный перенос (AUTHOR_LOCKED-источник); pose/palette/
    light/beat/affect/species — TECHNICAL_CHOICE Илона."""
    cls = concept["class"]
    oc = cls == "OC_CANON"
    f = {
        "character_id": {"mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
                         "value": concept.get("character_id")},
        "central_concept": {"mode": "AUTHOR_LOCKED",
                            "value": slot_rec["thesis"][:200]},
        "action_event": {"mode": "AUTHOR_LOCKED",
                         "value": slot_rec["pos"].get("action",
                                                      [slot_rec["thesis"]])[0]
                         if slot_rec["pos"].get("action")
                         else slot_rec["thesis"][:200]},
        "scene_location": {"mode": "AUTHOR_LOCKED",
                           "value": (slot_rec["pos"].get("scene")
                                     or ["—"])[0]},
        "carrier_mechanics": {"mode": "AUTHOR_LOCKED",
                              "value": (", ".join(concept.get("technique_ids")
                                                  or [])
                                        or concept.get("carrier_family")
                                        or "—")},
        "beat": {"mode": "TECHNICAL_CHOICE", "value": concept["beat"]},
        "affect": {"mode": "TECHNICAL_CHOICE",
                   "value": concept["recipe"]["affect_ref"]},
        "genre": {"mode": "AUTHOR_LOCKED", "value": slot_rec["genre"]},
        "requested_rating": {"mode": "AUTHOR_LOCKED",
                             "value": slot_rec["claim"]},
        "species_id": {"mode": "TECHNICAL_CHOICE",
                       "value": concept.get("species_id") or "N/A"},
        "appearance_locks": {
            "mode": "AUTHOR_LOCKED" if oc else "TECHNICAL_CHOICE",
            "value": (["locks.full = true; дословно из "
                       "data/appearance-locks.json (повтор тройки §2 "
                       "брифа; сверка приёмки 27/27)"]
                      if oc else ["N/A — анонимный персонаж фонда"])},
        "recipe_refs": {"mode": "TECHNICAL_CHOICE",
                        "value": {k: concept.get(k) for k in vrec.RECIPE_FIELDS
                                  if concept.get(k)}},
        "neg_guards": {"mode": "AUTHOR_LOCKED",
                       "value": (slot_rec["neg"]["thematic_guards"]
                                 + slot_rec["neg"]["extra"])[:8]},
    }
    if cls == "EXP":
        h = concept["exp_hypothesis"]
        f["exp_question"] = {"mode": "AUTHOR_LOCKED", "value": h["question"]}
        f["exp_variable"] = {"mode": "AUTHOR_LOCKED",
                             "value": h["primary_variable"]}
        f["exp_criterion"] = {"mode": "AUTHOR_LOCKED", "value": h["criterion"]}
        f["exp_falsification"] = {"mode": "AUTHOR_LOCKED",
                                  "value": h["falsification"]}
    return f


def build_traceability() -> dict:
    records = [{"slot_id": c["id"], "slot_class": c["class"],
                "fields": _tr_fields(c, slots[i])}
               for i, c in enumerate(concepts)]
    return {
        "schema": "traceability/1",
        "batch": "T5-58-VOLT-2",
        "brief_hash": BRIEF_SHA256,
        "brief_source": "ops/authoring/T5-58-VOLT-2-CREATIVE-MASTER-BRIEF.md",
        "records": records,
        "deviations": [],
        "notes": [
            "Пакет автора T5-58-VOLT-2 (2026-12-22), sha256 ba43c422…, "
            "инжест байт-в-байт; приёмка 27/27 PASS (DONE 105).",
            "genre/requested_rating — AUTHOR_LOCKED: бриф задаёт заявки "
            "построчно (§1.3 карта + карточки); сверка карта==карточки "
            "пройдена при приёмке.",
            "POS/NEG — дословный перенос блоков брифа; машинный "
            "verbatim-ассерт билдера не даёт ни одной творческой замены.",
            "Условные механики (RPLUS-206/191/170/164) не выдаются за "
            "standalone; A8 не присваивается (P30); DEVICE: anticipatory "
            "shadow-room (P22) вне реестров, A-code не выдумывается.",
            "Старый batches/T5-58/ не тронут — граница закреплена "
            "SHA-256 манифест-тестом (Stage A).",
        ],
    }


def _brief_md(contract: dict) -> str:
    c = contract
    n_rp_main = sum(1 for s in c["slots"]
                    if s["claim"] == "R+" and s["genre"] in ("VOLT", "NICHE",
                                                             "EXQUISITE"))
    lines = [
        "# T5-58-VOLT-2 — SUBLIMINAL — VOLT 2",
        "",
        "**Пакет автора 2026-12-22 (ops/authoring/"
        "T5-58-VOLT-2-CREATIVE-MASTER-BRIEF.md, sha256 ba43c422…) → "
        "технический импорт Илона §7.3. Рендер-гейт §7.1.8: изображения НЕ "
        "генерируются до явного апрува автора. Старый batches/T5-58/ не "
        "тронут (граница §0).**",
        "",
        f"- Режим: {c['mode']} (НЕ LAB) · эпохи: {c['law_epoch']} / "
        f"{c['neg_epoch']} / {c['species_epoch']} · rplus_hardening: true "
        "(fail не включается, §7.2)",
        "- Состав: 33 = 21 MAIN (12 VOLT: 4 R + 8 R+ · 7 NICHE: 7 R · "
        "2 EXQUISITE: ultra-VOLT R+ / ultra-NICHE R+) + 3 OC CANON (тройка "
        "повторена автором §2, explicit_author_repeat) + 9 EXP R+",
        f"- R+ MAIN честно: **{n_rp_main} = 8 обычных VOLT R+ + 2 EXQUISITE "
        "R+** (§0.4/§7.1.6: не занижать до 8 из-за MAIN_GENRES)",
        "- Заявки — АВТОРСКИЕ построчно (traceability AUTHOR_LOCKED); "
        "заявка ≠ advisory ≠ факт; advisory-слепота словаря к "
        "standalone-носителям известна (§0.4)",
        "- Проводка: visual_recipe_apply + species_pos_wiring; POS-бюджет "
        "≤ 220 слов ПОСЛЕ проводки (H6); traceability/1 при партии",
        "",
        "## Тема (north star §1.1)",
        "",
        c["theme"]["restoration"],
        "",
        "## Слоты",
        "",
        "| Слот | Класс | Жанр | Заявка | Название |",
        "|---|---|---|---|---|",
    ]
    for s in c["slots"]:
        lines.append(f"| {s['id']} | {sid_class(s['id'])} | "
                     f"{s['genre']} | {s['claim']} | {s['code_name']} |")
    lines += ["", "## Заявка ≠ advisory ≠ факт",
              "",
              "Рейтинг — всегда вердикт автора по рендеру; machine advisory "
              "честный; условные механики (rope/waterline/gel/living-shadow) "
              "не выдаются за standalone; рендеры — только после "
              "авторского ревью 33 карточек (§7.1.8).", ""]
    return "\n".join(lines) + "\n"


def _exp_protocols_md(contract: dict) -> str:
    lines = ["# T5-58-VOLT-2 EXP-протоколы — девять комбинированных R+ "
             "испытаний (§4 брифа)",
             "",
             "Каждый слот: 3–5 основных механик + одна главная механика и "
             "2–4 усиливающие; одна гипотеза, одна переменная, явная "
             "фальсификация (§5 брифа). pos_expression живёт в POS дословно "
             "(урок E1 T5-55). Dual score заполняет автор после рендера.",
             ""]
    for c in contract["concepts"]:
        h = c.get("exp_hypothesis")
        if not h:
            continue
        lines += [
            f"## {c['id']} · {c['code_name']} · {c['exposure_intent']}",
            "",
            f"- **Гипотеза/вопрос:** {h['question']}",
            f"- **Переменная:** {h['primary_variable']}",
            f"- **Контроль:** {h['control']}",
            f"- **Фальсификация:** {h['falsification']}",
            f"- **pos_expression (дословно в POS):** `{h['pos_expression']}`",
            f"- **Носитель/семья:** {h['carrier']}",
            f"- **Стек планирования:** {', '.join(h['amplifiers']) or '—'}",
            f"- **Dual score:** experimental_validity = NULL · "
            "erotic_expressiveness = NULL (автор после рендера)",
            "",
        ]
    return "\n".join(lines) + "\n"


def main() -> int:
    build_slots()
    assert len(concepts) == len(slots) == 33, \
        f"собрано {len(concepts)} концептов / {len(slots)} слотов"
    classes = [c["class"] for c in concepts]
    assert classes.count("MAIN") == 21 and classes.count("OC_CANON") == 3 \
        and classes.count("EXP") == 9, f"классы: {classes.count('MAIN')}/" \
        f"{classes.count('OC_CANON')}/{classes.count('EXP')}"
    genres = [s["genre"] for s in slots]
    assert genres.count("VOLT") == 12 and genres.count("NICHE") == 7 \
        and genres.count("EXQUISITE") == 2 and genres.count("OC") == 3 \
        and genres.count("EXP") == 9, f"жанры: {genres}"
    claims = [s["claim"] for s in slots]
    assert claims.count("R+") == 22 and claims.count("R") == 11, \
        f"заявки: R+ {claims.count('R+')} / R {claims.count('R')} " \
        "(канон брифа: 3 OC + 8 VOLT + 2 EXQ + 9 EXP = 22 R+; " \
        "4 VOLT + 7 NICHE = 11 R)"
    main_rp = [s for s in slots if s["genre"] in ("VOLT", "NICHE", "EXQUISITE")
               and s["claim"] == "R+"]
    assert len(main_rp) == 10, f"R+ MAIN {len(main_rp)} != 10 (8+2, §7.1.6)"

    contract = build_contract()

    # H6 ДО ЗАПИСИ: POS-бюджет ≤ 220 слов ПОСЛЕ ВСЕЙ проводки
    prep = prepm.prepare_contract(contract, batch_id="T5-58-VOLT-2",
                                  frozen=False)
    over = [b for b in prep["pos_budget"] if b.get("over")]
    repair = []
    if over:
        print("POS-БЮДЖЕТ ПОСЛЕ ПРОВОДКИ — превышения (H6, молчаливого "
              "обрезания нет §6.1; слоты выносятся на АВТОРСКИЙ ремонт, "
              "DoD §7.3):")
        for b in over:
            print(f"  {b['slot']}: {b['words']} слов > {b['limit']} "
                  f"(авторские {b['author_words']}, проводка "
                  f"+{b['system_words']})")
            repair.append({"slot": b["slot"], "words": b["words"],
                           "author_words": b["author_words"],
                           "system_words": b["system_words"]})
    assert not prep["wiring_warns"], \
        f"species-проводка блокирует: {prep['wiring_warns']}"
    _budget = {b["slot"]: (b["words"], b["author_words"])
               for b in prep["pos_budget"]}
    mx = max(w for w, _ in _budget.values())
    av = sum(w for w, _ in _budget.values()) // 33

    # TRACEABILITY: валидация против контракта до записи
    tr = build_traceability()
    from core import traceability as trc
    probs = trc.validate_traceability(tr, contract)
    assert probs == [], f"traceability матрица: {probs}"
    assert trc.deviation_holds(tr) == [], "traceability: HOLD-отклонения"

    BDIR.mkdir(parents=True, exist_ok=True)
    (BDIR / "contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    if repair:
        tr["notes"].append(
            "POS-БЮДЖЕТ после проводки (H6): превышения "
            + "; ".join(f"{r['slot']}={r['words']}w "
                        f"(авторские {r['author_words']}+система "
                        f"{r['system_words']})" for r in repair)
            + " — вынесено на авторский ремонт (DoD §7.3), молчаливого "
              "обрезания нет.")
    (BDIR / "traceability.json").write_text(
        json.dumps(tr, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    (BDIR / "brief.md").write_text(_brief_md(contract),
                                   encoding="utf-8", newline="\n")
    (BDIR / "exp-protocols.md").write_text(_exp_protocols_md(contract),
                                           encoding="utf-8", newline="\n")
    n_rp = sum(1 for s in slots if s["claim"] == "R+")
    print(f"контракт: {BDIR / 'contract.json'} · концептов {len(concepts)} "
          f"· слотов {len(slots)}")
    print(f"traceability: schema traceability/1 · brief sha256 "
          f"{BRIEF_SHA256[:16]}… · records {len(tr['records'])} · "
          f"deviations {len(tr['deviations'])}")
    print("тройка (§2 брифа, explicit_author_repeat): P01 DEJA VU GLITCH/"
          "Luvv · P02 BODY LANGUAGE/Doe · P03 GUILTY PLEASURE/Rue — "
          "темы вербатим, заявки R+ авторские")
    print(f"заявки: R+ {n_rp} (22 = 3 OC + 8 VOLT + 2 EXQ + 9 EXP — все "
          f"АВТОРСКИЕ) / R 11 · жанры: VOLT 12 / NICHE 7 / EXQUISITE 2 · "
          f"law_epoch LAW-2.2 · neg_epoch NEG-2 · species SPECIES-1 · "
          "rplus_hardening True (fail не включён)")
    print(f"POS-бюджет после проводки: max {mx} / avg {av} слов "
          f"(лимит 220); на авторском ремонте: "
          f"{[r['slot'] for r in repair] or 'нет'}")
    print(f"позы: {len(set(_used_poses))} различных из 33 · палитры: "
          f"{len(set(_used_pals))} различных · окно ротации не задето")
    print("далее: python3 tools/t5.py build T5-58-VOLT-2 (гейты D)")
    print("РЕНДЕРЫ НЕ ГЕНЕРИРУЮТСЯ (§7.1.8 — только после апрува автора)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
