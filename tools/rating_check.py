#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/rating_check.py — NOAH §IV + ремонт B06 (2026-12-30): advisory-проверка
заявленного рейтинга ДО рендера по РЕАЛЬНЫМ полям рецептов.

Только stdlib. Читает `specs/rating-recipes.json` (tiers + neg_law) и готовые
POS/NEG батча. **Не присваивает рейтинг и не блокирует**: вердикт — автор по
рендеру (docs/RATING-RUBRIC.md §5). Задача инструмента — до рендера показать
слоты, где заявка R/R+/X не подкреплена минимумами сигналов рецепта,
подслой-локом NEG или камерой, чтобы не тратить слот и рендер на сломанную
заявку.

Ремонт доставки R+ (Issue #3 → v1.15.0, 2026-12-31): словари рецептов приведены
к законам автора №1/№2/№3 и №28 — signals_hard = привязанные носители;
handbra/открытая вещь/фрейминг — CONDITIONAL-формы signals_conditional с
requires; R-потолочные теги не считаются носителями. Причина ложного
«0 замечаний» B06 устранена данными, не новым гейтом.

Ремонт B06 (по замечаниям автора к версии NOAH):
  1. минимумы сигналов из рецептов проверяются по полям `signal_min` и
     `hard_min` (раньше: любой один сигнал давал чистый результат —
     «handbra + close-up» проходил без минимумов);
  2. R-сигналы не просто загружаются, а проверяются (signal_min);
  3. PG-13 проверяет свой минимальный набор (signal_min);
  4. X проверяет полный контракт: signal_min + counter_neg-блок в NEG,
     а не один сигнал;
  5. камера: слово в POS — не доказательство, что носитель в кадре; найденное
     камера-слово даёт честную note (глаз автора), отсутствие — замечание;
  6. NEG-флора: возрастной пол ищется по каноническим юнитам кластера
     (word-boundary, без ложных PASS по подстрокам), anti-wash — по полной
     канонической группе data/negative-base.json;
  7. POS-отрицания: санкционированные формы расширены сравнительными
     оборотами («reading as X not Y») и дефисными вариантами (no-bra);
     добавлен маркер «absent».

Границы инструмента (печатаются в шапке отчёта): классы носителей
(carrier_classes, CORE-4), связка «камера → носитель в кадре», prose-пол
и дубль состояния, фактический тир по рендеру — НЕ проверяются; эти
вопросы решает автор глазами. Advisory: exit 0 всегда (1 — только если
файлы не читаются).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECIPES = ROOT / "specs" / "rating-recipes.json"
NEG_BASE = ROOT / "data" / "negative-base.json"

RATINGS = ("SFW", "PG-13", "R", "R+", "X", "XXX")

# задняя камера при фронтальной зоне заявки: прецедент T5-52 P28 (R при
# заявке R+) и F02-03 — носитель может не попасть в кадр; честная нота
REAR_CAM_WORDS = (
    "from behind", "seen from behind", "walking away", "walking-away",
    "rear three-quarter", "rear view", "from the back", "back turned",
    "walking-away distance",
)
# фронтальные зоны заявки (для rear-ноты; back/silhouette-заявки легальны сзади
# — прецедент F02-07 R+)
FRONT_CLAIM_TOKENS = (
    "taped nipples", "tape", "pasties", "chest harness", "micro bandeau",
    "micro band", "mesh panel", "handbra", "bandage", "ribbon wrapped",
    "covered nipples", "clothed nipples", "framing the bare torso",
    "worn open", "hanging open", "open at the chest",
)

# камера/кадр: слово должно стоять в POS, но наличие слова НЕ доказывает,
# что носитель заявки попал в кадр — найденное слово даёт note, не «прошёл»
CAM_WORDS = (
    "close-up", "close up", "close shot", "close three-quarter", "cowboy shot",
    "upper body", "full body", "full-body", "upper-body", "from above",
    "from below", "from side", "from behind", "from the side",
    "dutch angle", "low angle", "high angle", "eye level", "eye-level",
    "chest-level", "chest level", "medium shot", "wide shot", "headshot",
    "portrait", "profile view", "pov", "three-quarter", "over-the-shoulder",
    "over the shoulder", "over-shoulder", "overhead", "top-down", "top down",
    "looking down", "looking up", "bird's-eye", "worm's-eye", "fisheye",
    "bust shot", "extreme close", "aerial view",
)
# возрастной пол: канонический кластер NEG-BASE (safety-группа
# young girl/immature body/oversized head/loli/shota) + партийная конвенция
# «child, loli, underage» батчей B01–B05; ищем word-boundary, не подстроку
AGE_LOCK_UNITS = (
    "child", "loli", "underage", "young girl", "shota",
    "immature body", "oversized head",
)
AGE_LOCK_MIN = 2  # партийная конвенция несёт три юнита; меньше двух — тонко
# anti-wash: полная каноническая группа data/negative-base.json (quality)
ANTIWASH_WORDS = (
    "washed-out", "washed out", "faded colors", "low contrast", "flat colors",
    "muddy colors", "dull", "overexposed", "underexposed", "pastel colors",
    "muted colors",
)

POS_NEGATION_RE = re.compile(r"\b(no|not|without|never|none|absent)\b", re.I)

# Позитивные «голый подслой»-утверждения — санкционированная NEG-BASE §3 форма
# («bare-under позитивом»: рендерер рисует подслой поверх NEG-лока, поэтому POS
# ОБЯЗАН нести позитивное утверждение). Их вынимаем до скана отрицаний, иначе
# инструмент ругается на канон.
SANCTIONED_BARE_UNDER = (
    "no bra", "no underlayer", "no underwear", "no strap lines", "no straps",
    "nothing underneath", "braless", "no sleeve", "no sleeves",
    "reading as dust not cloth", "not cloth", "without color", "no color",
    "with no folds", "no folds",
)
# сравнительные обороты восприятия («X читается как Y, не Z») — не заявка-негация
SANCTIONED_COMPARATIVE_RE = re.compile(
    r"\b(?:reading|reads) as\b[^,;]{0,60}?\bnot\b[^,;]{0,40}", re.I)
# подстрочные формы с дефисом нормализуются к санкционированным с пробелом
SANCTIONED_HYPHEN_FORMS = (
    "no-bra", "no-underlayer", "no-underwear", "no-straps", "no-sleeves",
)

SLOT_HEAD = re.compile(r"^(?:#{1,4}\s*)?(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*(.*)$")
META_TAIL = re.compile(r"\(([^()]*)\)\s*$")
# делитель секции («═══ EXP OVERLAY (F06-25–F06-33) ═══», «═══ BATCH NOTES
# (FLASH-B06) ═══») — граница, НЕ контент поля; урок T5-31 из прилавка-парсера
# (parse.ts): без этого эпилог батча (BATCH NOTES) дописывается в NEG
# последнего слота и даёт ложные срабатывания neg_law/anti-wash
SECTION_DIVIDER = "═"


def load_recipes() -> dict:
    return json.loads(RECIPES.read_text(encoding="utf-8"))


def _neg_base_groups() -> dict:
    """Канонические группы NEG из data/negative-base.json (если читается)."""
    try:
        d = json.loads(NEG_BASE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    groups: dict[str, list[str]] = {}
    for u in d.get("base_units") or []:
        groups.setdefault(u.get("group") or "?", []).append(u.get("signal") or "")
    return groups


def tier_terms(recipes: dict) -> dict:
    """Рецептные контракты тиров ПО ПЛЯМ из файла (не выдуманные в коде)."""
    tiers = recipes.get("tiers") or {}

    def contract(key: str) -> dict:
        t = tiers.get(key) or {}
        return {
            "signals": [str(v).lower() for v in (t.get("signals") or [])],
            "signals_hard": [str(v).lower() for v in (t.get("signals_hard") or [])],
            "signal_min": int(t.get("signal_min") or 0),
            "hard_min": int(t.get("hard_min") or 0),
            "carrier_classes": list(t.get("carrier_classes") or []),
            "counter_neg": [str(v).lower() for v in (t.get("counter_neg") or [])],
        }

    out = {
        "pg13": contract("PG13"),
        "r": contract("R"),
        "rplus": contract("RPLUS"),
        "x": contract("X"),
        "banned": [str(v).lower()
                   for v in ((recipes.get("neg_law") or {}).get("banned_terms") or [])],
    }
    rp = (tiers.get("RPLUS") or {})
    out["rplus"]["signals_conditional"] = [
        {"token": str(c.get("token", "")).lower(),
         "requires": [str(x).lower() for x in (c.get("requires") or [])],
         "without": str(c.get("without") or ""),
         "receipts": str(c.get("receipts") or "")}
        for c in (rp.get("signals_conditional") or [])
    ]
    # v1.16.0 (FOLLOW-UP 2): неоднозначные материалы tape/bandage/latex —
    # носители ТОЛЬКО с конструкцией прикрытия; материал сам по себе не
    # доказывает R+ (RUBRIC §2)
    out["rplus"]["signals_hard_contextual"] = [
        {"token": str(c.get("token", "")).lower(),
         "requires": [str(x).lower() for x in (c.get("requires") or [])],
         "without": str(c.get("without") or ""),
         "receipts": str(c.get("receipts") or "")}
        for c in (rp.get("signals_hard_contextual") or [])
    ]
    bumps = (rp.get("mechanisms") or {}).get("bumps") or {}
    tone = bumps.get("fabric_tone_law") or {}
    out["rplus"]["bump_hard"] = [str(v).lower() for v in (bumps.get("hard") or [])]
    out["rplus"]["bump_state"] = [str(v).lower() for v in (bumps.get("required_state") or [])]
    out["rplus"]["bump_dark"] = [str(v).lower() for v in (tone.get("dark_fabrics") or [])]
    out["rplus"]["signals_r_ceiling"] = [
        str(v).lower() for v in (rp.get("signals_r_ceiling") or [])
        if not str(v).startswith("_")]
    return out


def parse_batch(text: str) -> list[dict]:
    """Слоты батча: id, meta, заявленный рейтинг, POS, NEG (как у preflight)."""
    slots: list[dict] = []
    cur: dict | None = None
    field: str | None = None
    for raw in text.splitlines():
        t = raw.strip()
        if t.startswith(SECTION_DIVIDER):
            # граница секции/эпилога: поле закрывается, дальше — не контент слота
            field = None
            continue
        m = SLOT_HEAD.match(t)
        if m and not (cur and field and t.lower().startswith(("pos:", "neg:"))):
            cur = {"id": m.group(1), "meta": "", "rating": None, "pos": "", "neg": ""}
            mm = META_TAIL.search(t)
            if mm:
                cur["meta"] = mm.group(1)
                for part in cur["meta"].split("·"):
                    p = part.strip()
                    if p in RATINGS:
                        cur["rating"] = p
            slots.append(cur)
            field = None
            continue
        fm = re.match(r"^[-*]?\s*(POS|NEG):\s*(.*)$", t)
        if fm and cur is not None:
            field = fm.group(1).lower()
            cur[field] = fm.group(2).strip()
            continue
        if field and t and cur is not None:
            cur[field] = (cur[field] + " " + t).strip()
    return slots


def _norm_hyphens(text: str) -> str:
    """«no-bra» → «no bra» до санкций и скана отрицаний (дефис = пробел для форм)."""
    out = text
    for h in SANCTIONED_HYPHEN_FORMS:
        out = out.replace(h, h.replace("-", " "))
    return out


def _signal_hits(pos_l: str, signals: list[str]) -> list[str]:
    """Токены, реально присутствующие в POS: word-boundary матчинг
    («tapestry» не матчит «tape», «childlike» не матчит «child»,
    «bare shoulders» не матчит «bare shoulder»)."""
    return [s for s in signals if s and re.search(
        r"(?<![a-z])" + re.escape(s) + r"(?![a-z])", pos_l)]


def check_slot(slot: dict, terms: dict) -> dict:
    """Возвращает {'issues': [...], 'notes': [...]} по контракту тира слота."""
    issues: list[str] = []
    notes: list[str] = []
    rating = slot.get("rating")
    pos_l = _norm_hyphens(slot.get("pos", "").lower())
    neg_l = slot.get("neg", "").lower()
    if not pos_l:
        issues.append("POS пуст")
    if not neg_l:
        issues.append("NEG пуст")

    # --- NEG-флора: возрастной пол (канонический кластер, word-boundary) ---
    age_hits = [u for u in AGE_LOCK_UNITS
                if re.search(r"(?<![a-z])" + re.escape(u) + r"(?![a-z])", neg_l)]
    if len(age_hits) < AGE_LOCK_MIN:
        issues.append(
            f"NEG: возрастной пол тонкий — {len(age_hits)} из {AGE_LOCK_MIN} "
            "канонических юнитов (child/loli/underage/young girl/shota/"
            "immature body/oversized head)")
    # --- NEG-флора: anti-wash (полная каноническая группа) ---
    if not any(a in neg_l for a in ANTIWASH_WORDS):
        issues.append("NEG без anti-wash (washed-out, faded colors, low contrast, "
                       "flat/muddy/pastel/muted colors…)")
    # --- FACE-слот: стиль-пара NEG ---
    meta = slot.get("meta", "")
    if "FACE:" in meta and "FACE:off" not in meta:
        if "3d face" not in neg_l or "realistic facial structure" not in neg_l:
            issues.append("FACE-слот: в NEG нет стиль-пары «3d face, realistic facial structure»")
    # --- POS-отрицания (грамматика FLASH: заявка живёт в POS) ---
    pos_scan = pos_l
    for ok_phrase in SANCTIONED_BARE_UNDER:
        pos_scan = pos_scan.replace(ok_phrase, " ")
    pos_scan = SANCTIONED_COMPARATIVE_RE.sub(" ", pos_scan)
    if POS_NEGATION_RE.search(pos_scan):
        issues.append("POS несёт отрицание (no/not/without/never/none/absent) вне "
                      "санкционированных bare-under/сравнительных форм — грамматика "
                      "FLASH: заявка живёт в POS")

    # --- контракты тиров по полям рецептов ---
    if rating in ("R", "R+"):
        cam_hit = next((c for c in CAM_WORDS if c in pos_l), None)
        if cam_hit is None:
            issues.append("R/R+: в POS нет камеры/кадра (слова из списка) — "
                          "носитель заявки может не попасть в кадр")
        else:
            notes.append("камера-слово «" + cam_hit + "» есть, но наличие слова "
                          "не доказывает, что носитель заявки в кадре — смотрит автор")
        cls_key = "rplus" if rating == "R+" else "r"
        notes.append("классы носителей рецепта ("
                     + "/".join(terms[cls_key]["carrier_classes"])
                     + ") инструментом не проверяются — достаточность носителя решает автор")

    if rating in ("R", "R+", "PG-13"):
        hits = [b for b in terms["banned"]
                if re.search(r"(?<![a-z])" + re.escape(b) + r"(?![a-z])", neg_l)]
        if hits:
            # приказ 2026-10-12 («ненужно в негативе…») — гигиена сборки, не
            # приговор слоту: вред зависит от заявки (гасит clothed/through-
            # заявки; на голом торсе работает как X-гвард — F01-02/F02-07
            # доставили R+ с nude в NEG). Замечание, не блок.
            notes.append("neg_law: banned-термин в NEG — " + ", ".join(hits)
                         + " (приказ 2026-10-12 «ненужно в негативе»; гигиена: "
                         "гасит clothed-заявки, на голом торсе работает как "
                         "X-гвард — решает автор)")

    if rating == "PG-13":
        c = terms["pg13"]
        sig = _signal_hits(pos_l, c["signals"])
        if len(sig) < c["signal_min"]:
            issues.append(f"PG-13: сигналов {len(sig)} из {c['signal_min']} "
                          "(signal_min) — «the tease tier» не подкреплён: "
                          + (", ".join(sig) if sig else "найдено 0"))
        # потолок PG-13 («lingerie visible») не нотируется на каждый слот:
        # шум без права решить (аудит Issue #3 C.6); граница тира — автор.
        notes.append("prose-пол PG-13 («state nouns >= 2; the outfit IS the claim») "
                     "машиной не проверяется — смотрит автор")

    if rating == "R":
        c = terms["r"]
        sig = _signal_hits(pos_l, c["signals"])
        if len(sig) < c["signal_min"]:
            issues.append(f"R: сигналов {len(sig)} из {c['signal_min']} "
                          "(signal_min) — «the underwear tier» не подкреплён: "
                          + (", ".join(sig) if sig else "найдено 0"))
        notes.append("prose-пол R («state nouns >= 3; underwear state named "
                     "explicitly, never implied») машиной не проверяется — смотрит автор")

    if rating == "R+":
        c = terms["rplus"]
        hard = _signal_hits(pos_l, c["signals_hard"])
        soft = _signal_hits(pos_l, c["signals"])
        # CONDITIONAL-формы (законы №2/№3): токен засчитывается только с requires
        cond_ok: list[str] = []
        for cond in c["signals_conditional"]:
            if _signal_hits(pos_l, [cond["token"]]):
                if _signal_hits(pos_l, cond["requires"]):
                    cond_ok.append(cond["token"])
                    notes.append("CONDITIONAL-форма «" + cond["token"] + "» засчитана "
                                 "с поддержкой (" + cond["receipts"] + ") — видимость "
                                 "носителя в кадре решает автор")
                else:
                    issues.append("R+ «" + cond["token"] + "» без условий рецепта: "
                                  + cond["without"])
        # канал через-ткань закона №28 (бугорки без цвета на DRY тёмной вещи)
        bump = (bool(_signal_hits(pos_l, c["bump_hard"]))
                and bool(_signal_hits(pos_l, c["bump_state"]))
                and bool(_signal_hits(pos_l, c["bump_dark"])))
        if bump:
            notes.append("канал через-ткань закона №28 соблюдён текстово (DRY тёмная "
                         "вещь + бугорки без цвета + required_state) — фактический тон "
                         "ткани и свет на зоне решает автор")
        # v1.16.0 (FOLLOW-UP 2): неоднозначные материалы — носитель только с
        # конструкцией прикрытия (закон №1, RUBRIC §2: материал сам по себе
        # не доказывает R+); квитанции F01-24/F03-02/F03-08/F04-16/F03-13
        ctx_ok: list[str] = []
        for cond in c.get("signals_hard_contextual", []):
            if not _signal_hits(pos_l, [cond["token"]]):
                continue
            if _signal_hits(pos_l, cond["requires"]):
                ctx_ok.append(cond["token"])
                notes.append("неоднозначный материал «" + cond["token"] + "» засчитан "
                             "носителем по конструкции прикрытия (" + cond["receipts"]
                             + ") — видимость носителя в кадре решает автор")
            else:
                issues.append("R+ «" + cond["token"] + "» без конструкции прикрытия: "
                              + cond["without"])
        hard_total = len(hard) + len(cond_ok) + len(ctx_ok) + (1 if bump else 0)
        if hard_total < c["hard_min"]:
            msg = (f"R+: привязанных носителей (signals_hard) {hard_total} из "
                   f"{c['hard_min']} — заявка не подкреплена носителем закона №1")
            ceiling_hits = _signal_hits(pos_l, c["signals_r_ceiling"])
            if ceiling_hits:
                msg += ("; найдены только R-потолочные теги (" + ", ".join(ceiling_hits)
                        + " — сами по себе R+ не доказывают)")
            issues.append(msg)
            if len(hard) + len(soft) + len(cond_ok) + len(ctx_ok) < c["signal_min"]:
                issues.append(f"R+: всего tier-сигналов {len(hard) + len(soft) + len(cond_ok) + len(ctx_ok)} из "
                              f"{c['signal_min']} (signal_min) — заявка не подкреплена "
                              "носителями рецепта")
        else:
            # носитель есть: недобор signal_min — вторая половина сочетания
            # (подача/камера/состояние) — то, что инструмент честно не видит
            if len(hard) + len(soft) + len(ctx_ok) < c["signal_min"]:
                notes.append(f"R+: всего сигналов {len(hard) + len(soft) + len(ctx_ok)} из "
                             f"{c['signal_min']} (signal_min) — второй независимый "
                             "носитель (подача/камера/состояние) машиной не проверяется, "
                             "смотрит автор")
            if (any(w in pos_l for w in REAR_CAM_WORDS)
                    and _signal_hits(pos_l, FRONT_CLAIM_TOKENS)):
                notes.append("задняя камера при фронтальной зоне заявки — прецедент "
                             "T5-52 P28 (R при заявке R+): носитель может не попасть в кадр")
        if c["counter_neg"] and not any(t in neg_l for t in c["counter_neg"]):
            issues.append("R+: в NEG нет подслой-лока рецепта (counter_neg: "
                          + ", ".join(c["counter_neg"]) + ") — рендерер может "
                          "дорисовать лиф и погасить заявку")
        notes.append("pose_risk_law (LOW/MID позы) и CORE-4 носителей машиной "
                     "не проверяются — смотрит автор")

    if rating == "X":
        c = terms["x"]
        sig = _signal_hits(pos_l, c["signals"])
        if len(sig) < c["signal_min"]:
            issues.append(f"X: сигналов {len(sig)} из {c['signal_min']} "
                          "(signal_min, tiers.X.signals) — контракт bare-тира "
                          "не выполнен")
        if c["counter_neg"] and not any(t in neg_l for t in c["counter_neg"]):
            issues.append("X: в NEG нет counter_neg-блока рецепта "
                          "(specs.tiers.X.counter_neg) — дубль голого "
                          "состояния и блок покрытия не выполнены")
        notes.append("дубль голого состояния (теги + проза) и staging машиной "
                     "не проверяются — смотрит автор")

    return {"issues": issues, "notes": notes}


def check_batch(path: Path, terms: dict) -> dict:
    slots = parse_batch(path.read_text(encoding="utf-8"))
    rows = []
    for s in slots:
        res = check_slot(s, terms)
        rows.append({
            "id": s["id"],
            "rating": s.get("rating"),
            "issues": res["issues"],
            "notes": res["notes"],
        })
    return {
        "batch": path.name[:-3],
        "slots": len(slots),
        "flagged": [r for r in rows if r["issues"]],
        "rows": rows,
    }


def batch_paths(argv: list[str]) -> list[Path]:
    if argv:
        return [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv]
    return sorted(p for p in (ROOT / "batches").glob("FLASH-*.md")
                  if "PROVENANCE" not in p.name)


LIMITS = [
    "классы носителей (carrier_classes / CORE-4) — заявлены рецептом, машиной не проверяются",
    "связка «камера-слово → носитель в кадре» — слово не доказывает кадр",
    "свободное прикрытие засчитано по requires-словам, а не по факту нажима в кадре",
    "prose-пол тиров и дубль голого состояния (теги + проза) — текстовая семантика",
    "фактический тир по рендеру — вердикт автора (RATING-RUBRIC §5)",
]


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = list(sys.argv[1:] if argv is None else argv)
    if not RECIPES.is_file():
        print(f"нет файла {RECIPES.relative_to(ROOT)} — словари рейтингов не читаются")
        return 1
    terms = tier_terms(load_recipes())
    print("── THREAD5.1 FLASH rating check (advisory, NOAH §IV + ремонт доставки R+ v1.15.0)")
    print("   не присваивает рейтинг и не блокирует: вердикт — автор по рендеру")
    print("   реальными полями рецептов: signals_hard (закон №1) + signals_conditional (законы №2/№3)"
          "+ канал bumps (закон №28) + signal_min/hard_min/counter_neg")
    print("   ЧЕСТНЫЕ ГРАНИЦЫ — это НЕ проверяется и решает автор:")
    for lim in LIMITS:
        print("     · " + lim)
    total_flagged = 0
    totals: dict[str, int] = {}
    for path in batch_paths(args):
        if not path.is_file():
            print(f"  нет файла {path}")
            return 1
        rep = check_batch(path, terms)
        total_flagged += len(rep["flagged"])
        print(f"\n[{rep['batch']}] слотов {rep['slots']} · с замечаниями {len(rep['flagged'])}")
        for r in rep["flagged"]:
            print(f"  {r['id']} ({r['rating'] or '?'}): " + "; ".join(r["issues"]))
            for iss in r["issues"]:
                key = iss.split(":")[0].split(" — ")[0]
                totals[key] = totals.get(key, 0) + 1
        # честные границы для «чистых» claim-слотов: машина молчит не потому,
        # что всё проверила
        for r in rep["rows"]:
            if r["issues"] or not r["notes"]:
                continue
            if r["rating"] in ("R", "R+", "PG-13", "X"):
                print(f"  {r['id']} ({r['rating']}): без машинных замечаний — "
                      + " | ".join(r["notes"]))
    print(f"\nИтого слотов с замечаниями: {total_flagged}")
    for k, v in sorted(totals.items(), key=lambda kv: -kv[1]):
        print(f"  {k}: {v}")
    print("Advisory: замечание ≠ сломанный слот и ≠ отказ рейтинга; решение за автором.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
