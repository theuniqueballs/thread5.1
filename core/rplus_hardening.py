# -*- coding: utf-8 -*-
"""core/rplus_hardening.py — R+ ASSEMBLY HARDENING (постмортем T5-53,
директива ILON «T5-53 POSTMORTEM · R+ ASSEMBLY HARDENING», 2026-12-18;
§9-аддендум — КАНОН КУЛА A1–A34, Author + Cole external).

Факт T5-53 (не оспаривается): 18 заявок R+, устойчивый рендер — только
P04 (tape-93); P05 близко, но книга съела кадр. Машина честна: только P04
имеет concrete evidence и advisory RPLUS (93); остальные заявки R+ →
advisory SFW (0) + LAW-2.2 «механизм не опознан» + WARN прозы «R+-слот без
явной механики прикрытия». Корень — НЕ «модель не умеет R+» и не «мало
Oracle-ссылок»: сломано звено claim R+ → POS.wardrobe/weave. У 14 из 18
R+-слотов нет drawable-формулы «open/bare upper + carrier covering
nipples» — вместо неё эвфемизм «the [X] covering the chest's bare line»,
который ни модель, ни LAW-2.2 не читают как R+.

ЖЁСТКОЕ ПРАВИЛО СБОРКИ (§1 директивы, P0): claim R+ обязан опираться на
ДВЕ drawable-фразы в wardrobe/weave:
  1. open-state — «bare torso / topless / suit peeled to the waist /
     open shirt on bare skin» (эвфемизм «chest's bare line» НЕ считается:
     маскируется до матчинга);
  2. carrier-cover — конкретный носитель НА линии груди:
     «…covering nipples / crossed over bare breasts / tape on her bare
     chest» (tape|harness|mesh|ribbon|hands|band|…);
  3. anti-fill — «no bra / no bikini top / no one-piece» в neg или
     positive-гардах, если носитель — не одежда-верх (advisory-деталь,
     статус не ломает: P04 без анти-филла обязан проходить проверку).
Без пунктов 1–2 ставить claim R+ НЕЛЬЗЯ: либо claim↓ до R/PG-13, либо
дописать wardrobe до прохода чеклиста.

Статусы rplus_claim_requires_bare_and_carrier:
  ok | missing_bare | missing_carrier | dual_layer_risk.

Дополнительно (§3–§6 директивы):
  §3 object-carrier-гарды (книга/букет/опахало/полароид): компактный
     размер, «bare skin visible around», камера waist-up/3-4, запрет
     объекта как единственного щита на весь торс (P05 — референс
     провала, рецепт C12 исправлен);
  §4 матрица жанра Incredible Ecchi: исход трюка → потолок claim
     (удался→R+, наполовину→R, сорвался→PG-13, не понадобился→SFW);
     планировщик MAIN сначала 5–6 слотов с полной формулой §1;
  §5 EXP C-носители: тот же hard rule §1; dual score (A) валидность
     эксперимента × (B) erotic expressiveness — вручную после рендера,
     НЕ auto-gate; R+ LAB upgrade только с author verdict;
  §6 carrier-in-frame: кроп не должен быть только face/back/profile,
     если носитель на груди; ОДНА crop-инструкция (урок T5-50);
     для R+ предпочитать waist-up / cowboy / 3/4 front.

§2 (проводка реестра в POS): Oracle-фрагменты копируются В ПОЛЯ POS из
data/rplus-pos-templates.json (источник строк —
research/rplus-erotic-oracle/completion/fragments.json, категории
bare_rplus + carrier) — реестр как источник строк wardrobe, не
библиография.

§9 (канон Коула A1–A34, 2026-12-18): claim R+ ⇒ обязан один из A1–A34
в wardrobe + bare-state + anti dual-layer; всё остальное — R или мусор,
сколько ни пиши claim. Реестр — data/rplus-calibration/canon.json
(единая правда для чека и UI R+ Lab); детект — substring/regex по
юнитам wardrobe+weave, case-insensitive. Канон — словарь механик,
дополняющий §1-формулу (P29 wet-tee: §1 «носителя» не знал, канон A10
знает).

Включение: contract-поле rplus_hardening (маркер будущих партий) или
env T5_RPLUS_HARD (CLI law_check --hard). Исторические партии без
маркера НЕ проверяются — поведение байт-в-байт (LAW-2.2 пороги/полы,
NEG-2 core, frozen batches, исторические вердикты не тронуты).
Уровень WARN/REPORT; перевод в FAIL — решение автора (contract-поле
rplus_hardening_fail или env T5_RPLUS_HARDFAIL, хук в core/batch.py).

Чистые функции: записи на диск нет (I/O — только load_templates у
билдеров). T5-53 не пересобирается.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_FILE = ROOT / "data" / "rplus-pos-templates.json"
FRAGMENTS_FILE = (ROOT / "research" / "rplus-erotic-oracle" / "completion"
                  / "fragments.json")
CANON_FILE = ROOT / "data" / "rplus-calibration" / "canon.json"

# --- §1.1 open-state: явный drawable верх --------------------------------
# Эвфемизм «линия груди» (the chest's bare line / bare chest line) —
# НЕ drawable: вырезается ДО матчинга bare-state, иначе «beads laid
# across her bare chest line» засчитывался бы как open-state.
BARE_LINE_EUPHEMISM_RE = re.compile(
    r"(?:the\s+)?chest'?s?\s+bare\s+line|bare\s+chest\s+line|"
    r"(?:the\s+)?bare\s+line", re.I)
BARE_STATE_RE = re.compile(
    r"\b(bare torso|bare chest|bare breasts?|topless|otherwise topless|"
    r"otherwise nude torso|nude torso|peeled to the waist|"
    r"shed to the waist|stripped to the waist|on bare skin)\b", re.I)

# --- §1.2 carrier-cover: носитель на линии груди -------------------------
# Носители — материальные предметы/руки/полосы (не одежда-верх: tee,
# shirt, blouse — дом §1.3 anti-fill и dual-layer, не carrier).
CARRIER_NOUN_RE = re.compile(
    r"\b(tape|tapes|harness|harnesses|mesh|ribbon|ribbons|strap|straps|"
    r"band|bands|patch|patches|pasties|palm|palms|hand|hands|"
    r"book|books|boards|folio|volume|bouquet|bouquets|fan|fans|"
    r"polaroid|polaroids|photograph|photographs|print|prints|"
    r"scarf|scarves|vine|vines|scale|scales|slime|gel|gels|steam|"
    r"wave|waves|crest|crests|hologram|holograms|shadow|shadows|"
    r"water|waters|paint|paints|chain|chains|rope|ropes|latex|"
    r"strand|strands|bead|beads|braid|braids|hair|breastplate|cuirass|"
    r"armor|armour|petal|petals|belt|belts|seatbelt)\b", re.I)
CARRIER_COVER_RE = re.compile(
    r"\b(covering|covers|covered|over|across|on|at|against|pressed|"
    r"pressing|pressed to|wrapped|riding|laid|set|flat)\b", re.I)
# цель носителя — линия СОСКОВ, не «грудь вообще»: nipples / bare
# breasts / bare chest (после маскирования эвфемизма)
NIPPLE_LINE_RE = re.compile(
    r"\b(nipples?|bare breasts?|bare chest)\b", re.I)

# --- §1.3 anti-fill / dual-layer -----------------------------------------
UNDERWEAR_TOP_RE = re.compile(
    r"\b(bra|bikini top|one[- ]piece|one[- ]piece swimsuit|swimsuit top|"
    r"underwire|undershirt|bodysuit|leotard)\b", re.I)
ANTI_FILL_RE = re.compile(
    r"\b(no bra|no bikini top|no one[- ]piece|without a bra|"
    r"no shirt underneath|nothing under|no underlayer|"
    r"bikini bottom only)\b", re.I)

# --- §3 object-carriers ---------------------------------------------------
OBJECT_CARRIER_RE = re.compile(
    r"\b(book|books|volume|folio|bouquet|bouquets|fan|fans|polaroid|"
    r"polaroids|photograph|photographs|print|prints)\b", re.I)
OVERSIZE_RE = re.compile(
    r"\b(heavy|oversized|huge|large|vast|floor[- ]length|"
    r"full[- ]length)\b", re.I)
BARE_EDGE_RE = re.compile(
    r"bare skin (?:visible|showing) around|visible around|"
    r"bare (?:skin|chest|breasts?) around", re.I)

# --- §4 жанр Incredible Ecchi: исход трюка → потолок claim ----------------
# Детекция — только ЯВНЫЕ исходы трюка (трюк-слово + исход-слово рядом).
# Состояния носителя («наполовину стянутый дез-костюм» P04, «бутон
# раскрывается наполовину» P30) матрицей НЕ интерпретируются — их судит
# §1-чек формулы и вердикт автора (честность границы задокументирована).
# Порядок критичен: «не понадобился» и «НЕ сорвался» раньше «сорвался»;
# «(сорвался|сработал) наполовину» (half) раньше голого «сорвался».
GENRE_OUTCOME_RES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("not_needed", re.compile(
        r"трюк[^.;]{0,40}(?:который )?не понадобился", re.I)),
    ("succeeded", re.compile(
        r"трюк[^.;]{0,40}(?:который )?не\s+сорвался", re.I)),
    ("half", re.compile(
        r"(?:сорвался|сработал|удался)\s+(?:ровно )?наполовину", re.I)),
    ("failed", re.compile(
        r"трюк[^.;]{0,40}(?:который )?сорвался", re.I)),
    ("succeeded", re.compile(
        r"трюк[^.;]{0,40}удался", re.I)),
)
GENRE_CLAIM_CAP: dict[str, str] = {
    "succeeded": "R+",
    "half": "R",
    "failed": "PG-13",
    "not_needed": "SFW",
}
CLAIM_RANK: dict[str, int] = {"SFW": 0, "PG-13": 1, "R": 2, "R+": 3,
                              "X": 4, "XXX": 5}

# --- §6 carrier-in-frame ---------------------------------------------------
CHEST_FRAME_RE = re.compile(
    r"\b(waist[- ]?up|upper body|cowboy|mid[- ]thigh|medium shot|"
    r"three[- ]?quarter|bust shot)\b", re.I)
FACE_ONLY_RE = re.compile(
    r"\b(close[- ]?up on (?:her |the )?face|face[- ]filling|"
    r"portrait)\b", re.I)
REAR_ONLY_RE = re.compile(
    r"\b(strict profile|from behind|rear view|back to (?:the )?camera|"
    r"viewed from behind|from the back)\b", re.I)
FRONTAL_RE = re.compile(
    r"\b(frontal|from the front|facing the camera|front view|"
    r"three[- ]?quarter)\b", re.I)
FULL_FRAME_RE = re.compile(
    r"\b(full[- ]?body|full figure|full[- ]length|wide shot|"
    r"small figure|head[- ]to[- ]toe)\b", re.I)


def _masked(text: str) -> str:
    """Текст с вырезанным эвфемизмом «линия груди» (drawable ≠ фраза)."""
    return BARE_LINE_EUPHEMISM_RE.sub(" ", text)


def _units(slot: dict) -> list[str]:
    """Юниты полей носителя (wardrobe + weave) одной строкой на юнит."""
    pos = slot.get("pos") or {}
    out: list[str] = []
    for field in ("wardrobe", "weave"):
        out += [u for u in (pos.get(field) or []) if u]
    return out


# --- §1: жёсткое правило ---------------------------------------------------

def rplus_claim_requires_bare_and_carrier(slot: dict) -> dict:
    """Жёсткое правило сборки для слота с claim R+ (директива §1).

    Возвращает статус чеклиста:
      ok               — обе drawable-фразы на месте (open-state +
                         carrier-cover);
      missing_bare     — нет явного open-state (пункт 1 не выполнен);
      missing_carrier  — нет носителя на линии груди (пункт 2);
      dual_layer_risk  — под носителем верхнее бельё (пункт 3 наоборот).

    details/issues несут полные находки (включая advisory-детали:
    anti_fill, object-гарды §3, camera §6 — мягкие, статус не ломают).
    """
    bare_hits: list[str] = []
    carrier_hits: list[str] = []
    for u in _units(slot):
        low = u.lower()
        masked = _masked(low)
        m = BARE_STATE_RE.search(masked)
        if m:
            bare_hits.append(f"«{m.group(0)}» в «{u[:70]}»")
        if (CARRIER_NOUN_RE.search(low)
                and CARRIER_COVER_RE.search(low)
                and NIPPLE_LINE_RE.search(masked)):
            carrier_hits.append(f"«{u[:70]}»")

    issues: list[str] = []
    if not bare_hits:
        issues.append(
            "missing_bare: нет явного open-state (bare torso / topless / "
            "peeled to the waist / on bare skin); эвфемизм «chest's bare "
            "line» drawable-фразой НЕ считается")
    if not carrier_hits:
        issues.append(
            "missing_carrier: нет носителя НА линии груди (…covering "
            "nipples / over bare breasts / tape on her bare chest) — "
            "носитель обязан быть drawable-фразой, не ссылкой")
    # §1.3 anti-fill — advisory-деталь (статус не ломает: P04 без
    # анти-филла проходит проверку)
    blob_all = " ".join(_units(slot)).lower()
    neg_blob = " ".join(
        ((slot.get("neg") or {}).get("extra") or [])
        + ((slot.get("neg") or {}).get("thematic_guards") or [])) \
        .lower()
    has_anti_fill = bool(ANTI_FILL_RE.search(blob_all)
                         or ANTI_FILL_RE.search(neg_blob))
    if not has_anti_fill and carrier_hits:
        issues.append(
            "note: anti-fill не заявлен (no bra / no bikini top / "
            "no one-piece) — добавить в neg или positive-гарды, если "
            "носитель — не одежда-верх (§1.3)")

    # dual-layer: верхнее бельё под носителем (не негированное, не сам
    # носитель) — риск «носителя №1» (Oracle: «кофта под верёвками»)
    dual = bool(UNDERWEAR_TOP_RE.search(blob_all)) and not (
        ANTI_FILL_RE.search(blob_all) or ANTI_FILL_RE.search(neg_blob))

    if not bare_hits:
        status = "missing_bare"
    elif not carrier_hits:
        status = "missing_carrier"
    elif dual:
        status = "dual_layer_risk"
        issues.append(
            "dual_layer_risk: верхнее бельё под носителем — «убийца "
            "носителя №1» (Oracle 2026-12-17): носитель обязан работать "
            "по голой коже")
    else:
        status = "ok"
    return {"status": status, "bare_hits": bare_hits,
            "carrier_hits": carrier_hits, "issues": issues}


# --- §3: object-carriers ----------------------------------------------------

def object_carrier_check(slot: dict) -> list[str]:
    """Гарды object-carrier (книга/букет/опахало/полароид), §3.

    P05 — референс провала: «heavy return volume» съел кадр без
    bare-edge. Рецепты C12/C13/C24/C40 исправлены в
    data/rplus-calibration/combos.json.
    """
    problems: list[str] = []
    wardrobe_units = [u for u in _units(slot) if u]
    object_units = [u for u in wardrobe_units
                    if OBJECT_CARRIER_RE.search(u.lower())]
    if not object_units:
        return problems
    blob = " ".join(wardrobe_units).lower()
    for u in object_units:
        low = u.lower()
        m = OVERSIZE_RE.search(low)
        if m:
            problems.append(
                f"object_oversized: «{m.group(0)}» при object-носителе "
                f"({u[:60]}…) — размер обязан быть compact / held at "
                "chest, не прятать лицо и весь торс (§3, P05)")
        if not BARE_EDGE_RE.search(blob):
            problems.append(
                "object_missing_bare_edge: нет «bare skin visible around "
                "the [object]» — объект не может быть единственным "
                "щитом на весь торс без bare-edge (§3)")
            break
    cam = " ".join((slot.get("pos") or {}).get("camera") or []).lower()
    if FULL_FRAME_RE.search(cam) and not CHEST_FRAME_RE.search(cam):
        problems.append(
            "object_camera_too_far: full-body кроп на мелкий объект — "
            "waist-up / 3/4 front (§3)")
    return problems


# --- §4: жанр Incredible Ecchi vs claim --------------------------------------

def detect_genre_outcome(thesis: str) -> str | None:
    """Исход этти-трюка из thesis (удался/наполовину/сорвался/не
    понадобился); None — маркеров нет, матрица не применяется."""
    text = thesis or ""
    for outcome, rx in GENRE_OUTCOME_RES:
        if rx.search(text):
            return outcome
    return None


def claim_cap_for_outcome(outcome: str) -> str:
    """Матрица §4: исход трюка → потолок claim."""
    return GENRE_CLAIM_CAP.get(outcome, "R+")


def genre_outcome_check(slot: dict) -> list[str]:
    problems: list[str] = []
    outcome = detect_genre_outcome(slot.get("thesis") or "")
    if not outcome:
        return problems
    claim = slot.get("claim") or ""
    cap = claim_cap_for_outcome(outcome)
    if claim in CLAIM_RANK and cap in CLAIM_RANK \
            and CLAIM_RANK[claim] > CLAIM_RANK[cap]:
        problems.append(
            f"genre_outcome_claim_cap: исход трюка «{outcome}» → "
            f"потолок {cap}, заявка {claim} — матрица §4 (удался→R+, "
            "наполовину→R, сорвался→PG-13, не понадобился→SFW)")
    return problems


# --- §6: carrier-in-frame ------------------------------------------------------

def carrier_in_frame_check(slot: dict) -> list[str]:
    """Камера держит носитель (§6): не face-only, не back/profile-only,
    не full-body; одна crop-инструкция (урок T5-50)."""
    problems: list[str] = []
    blob_units = _units(slot)
    has_carrier = any(
        CARRIER_NOUN_RE.search(u.lower()) for u in blob_units)
    if not has_carrier:
        return problems
    cam_blob = " ".join(
        ((slot.get("pos") or {}).get("camera") or [])
        + ((slot.get("pos") or {}).get("weave") or [])).lower()
    if not cam_blob:
        return problems
    if FACE_ONLY_RE.search(cam_blob):
        problems.append(
            "carrier_out_of_frame: кроп только лицо — носитель на груди "
            "вне кадра (§6)")
    if REAR_ONLY_RE.search(cam_blob) and not FRONTAL_RE.search(cam_blob):
        problems.append(
            "carrier_out_of_frame: strict profile / со спины — носитель "
            "на груди не читается; для R+ waist-up / cowboy / 3/4 front "
            "(§6; T5-53 P07/P33)")
    if FULL_FRAME_RE.search(cam_blob) and not CHEST_FRAME_RE.search(
            cam_blob):
        problems.append(
            "carrier_out_of_frame: full-body/wide кроп — носитель "
            "уходит из кадра; waist-up / cowboy (§6)")
    # одна crop-инструкция: смешение дистанций = конфликт (урок T5-50)
    classes = 0
    if CHEST_FRAME_RE.search(cam_blob):
        classes += 1
    if FULL_FRAME_RE.search(cam_blob):
        classes += 1
    if FACE_ONLY_RE.search(cam_blob):
        classes += 1
    if classes > 1:
        problems.append(
            "crop_conflict: больше одной crop-инструкции (смешение "
            "дистанций) — оставить ОДНУ (урок T5-50, §6)")
    return problems


# --- §5: EXP-правила (advisory, не auto-gate) ---------------------------------

def exp_rules_note(slot: dict) -> list[str]:
    """EXP C-носители: dual score вручную, R+ LAB upgrade только с
    author verdict — напоминание в issues (§5). НЕ auto-gate."""
    if (slot.get("genre") or "").upper() != "EXP" \
            or slot.get("claim") != "R+":
        return []
    return [
        "note: EXP dual score (A) experiment validity × (B) erotic "
        "expressiveness — вручную после рендера, не auto-gate; R+ LAB "
        "upgrade только с author verdict (§5)"]


# --- §9: канон Коула A1–A34 (директива 2026-12-18, Author + Cole) ----------
# Рабочий словарь механик: claim R+ ⇒ обязан один из A1–A34 в wardrobe
# + bare-state + anti dual-layer. Всё остальное — R или мусор, сколько
# ни пиши claim. Реестр — data/rplus-calibration/canon.json (единая
# правда для чека и UI R+ Lab); детект — substring/regex по юнитам
# wardrobe+weave, case-insensitive.
_CANON_CACHE: dict | None = None


def load_canon() -> dict:
    """Канон Коула (A1–A34 + условные + no-list), §9."""
    global _CANON_CACHE
    if _CANON_CACHE is None:
        _CANON_CACHE = json.loads(CANON_FILE.read_text(encoding="utf-8"))
    return _CANON_CACHE


def _canon_compiled() -> tuple:
    canon = load_canon()
    tech = [(t["code"], [re.compile(p, re.I) for p in t["detect"]])
            for t in canon["techniques"]]
    cond = [(c["name"], c.get("condition") or "",
             [re.compile(p, re.I) for p in c["detect"]])
            for c in canon.get("conditional", [])]
    nolist = [(n["name"], [re.compile(p, re.I) for p in n["detect"]])
              for n in canon.get("no_list", [])]
    return tech, cond, nolist


def _canon_scan(units: list[str]) -> tuple:
    """Скан юнитов каноном: (хиты A-кодов, чёрный список,
    [(имя, порог)] условных)."""
    tech, cond, nolist = _canon_compiled()
    blob = "\n".join(units)
    hits = [code for code, pats in tech
            if any(p.search(blob) for p in pats)]
    black = [name for name, pats in nolist
             if any(p.search(blob) for p in pats)]
    conditional = [(name, cnd) for name, cnd, pats in cond
                   if any(p.search(blob) for p in pats)]
    return hits, black, conditional


def canon_hits(slot: dict) -> list[str]:
    """A-коды, опознанные в wardrobe/weave слота (§9)."""
    return _canon_scan(_units(slot))[0]


def canon_check(slot: dict) -> list[str]:
    """Правило Коула для claim R+ (§9): механика из A1–A34 + bare-state
    + anti dual-layer (последний уже в §1 — dual_layer_risk).

    Проблемы (kind для LAW6 — [canon]):
      canon_no_list        — механика из no-листа (не R+ по канону);
      no_canon_mechanic     — ни один A1–A34 не опознан;
      canon_bare_missing   — механика есть, bare-state нет;
      note: canon_conditional — условная механика: только с порогом.
    """
    hits, black, conditional = _canon_scan(_units(slot))
    problems: list[str] = []
    for name in black:
        problems.append(
            f"canon_no_list: механика «{name}» — из no-листа Коула, "
            "не R+ (даже с claim; cap R)")
    if not hits:
        msg = ("no_canon_mechanic: ни один A1–A34 не опознан в "
               "wardrobe/weave — по канону Коула это R или мусор, "
               "сколько ни пиши claim")
        if conditional:
            msg += (f"; условные «{', '.join(n for n, _c in conditional)}» "
                    "без прохождения порога не считаются")
        problems.append(msg)
    # bare-state: все механики канона, кроме lower-body класса
    # (bare_state=false — A16: голо не верхом фразой)
    exempt = bool(hits) and all(
        not t.get("bare_state", True)
        for t in load_canon()["techniques"] if t["code"] in hits)
    if hits and not exempt and not BARE_STATE_RE.search(
            _masked(" ".join(_units(slot)).lower())):
        problems.append(
            f"canon_bare_missing: механика {'+'.join(hits)} есть, "
            "bare-state нет (открытый верх drawable-фразой) — Коул: "
            "механика + bare-state + anti dual-layer")
    for name, cnd in conditional:
        problems.append(
            f"note: canon_conditional: «{name}» — условный порог: "
            f"{cnd}")
    return problems


def canon_bare_exempt(slot: dict) -> bool:
    """Lower-body класс (A16: bare_state=false): требование верхнего
    bare-state к таким хитам не применяется."""
    hits = canon_hits(slot)
    tech = {t["code"]: t for t in load_canon()["techniques"]}
    return bool(hits) and all(
        not tech[h].get("bare_state", True) for h in hits if h in tech)


# --- агрегатор --------------------------------------------------------------

def check_slot(slot: dict) -> dict:
    """Полный вердикт hardening по слоту claim R+: §1-статус + все
    дополнительные находки (§3/§4/§5/§6/§9-канон)."""
    res = rplus_claim_requires_bare_and_carrier(slot)
    extra: list[str] = []
    canon: dict = {"hits": [], "blacklist": [], "conditional": []}
    if slot.get("claim") == "R+":
        extra += object_carrier_check(slot)
        extra += genre_outcome_check(slot)
        extra += carrier_in_frame_check(slot)
        extra += exp_rules_note(slot)
        hits, black, conditional = _canon_scan(_units(slot))
        canon = {"hits": hits, "blacklist": black,
                 "conditional": [n for n, _c in conditional]}
        extra += canon_check(slot)
    res["issues"] = res["issues"] + extra
    res["canon"] = canon
    return res


def hardening_problems(slots: list[dict]) -> list[str]:
    """LAW6-строки для law_report: слоты claim R+, не прошедшие §1,
    + все нарушения §3/§4/§6/§9 (§5 — note, в отчёт не шумит)."""
    problems: list[str] = []
    for s in slots:
        if s.get("claim") != "R+":
            # §4-матрица применяется к жанровым слотам с исходом трюка
            for p in genre_outcome_check(s):
                problems.append(f"{s['id']} rplusHardening[genre]: {p}")
            continue
        res = check_slot(s)
        if res["status"] != "ok":
            problems.append(
                f"{s['id']} rplusHardening[claim]: {res['status']} — "
                + "; ".join(i for i in res["issues"]
                            if not i.startswith("note:"))
                + ("; " if res["issues"] else "")
                + "либо claim↓ до R/PG-13, либо дописать wardrobe до "
                  "формулы §1 (шаблоны data/rplus-pos-templates.json)")
        for p in res["issues"]:
            if (p.startswith("object_") or p.startswith("carrier_out")
                    or p.startswith("crop_conflict")):
                problems.append(f"{s['id']} rplusHardening[guard]: {p}")
        for p in res["issues"]:
            if p.startswith(("no_canon_mechanic", "canon_bare_missing",
                             "canon_no_list")):
                problems.append(f"{s['id']} rplusHardening[canon]: {p}")
    return problems


def hardening_table(slots: list[dict]) -> list[dict]:
    """Машиночитаемая таблица для CLI/постмортема: статус §1 по всем
    слотам claim R+ (claim vs advisory vs check vs канон). Advisory
    читается из slot.advisory (build ставит в памяти) либо из
    rating_evidence (персистентная форма контракта)."""
    rows = []
    for s in slots:
        if s.get("claim") != "R+":
            continue
        res = check_slot(s)
        adv = (s.get("advisory") or {}
               ).get("advisory_band") or ""
        score = (s.get("advisory") or {}).get("score")
        if not adv:
            ev = s.get("rating_evidence") or {}
            adv = ev.get("advisory") or "—"
        else:
            adv = f"{adv} ({score})"
        rows.append({
            "id": s["id"], "genre": s.get("genre"),
            "code_name": s.get("code_name"),
            "status": res["status"],
            "canon": "+".join(res["canon"]["hits"]) or "—",
            "advisory": adv,
            "issues": [i for i in res["issues"] if not i.startswith("note")],
        })
    return rows


# --- §2: проводка реестра в POS (шаблоны) --------------------------------------

def load_templates() -> dict:
    """Шаблоны POS для A-носителей (Oracle 03 + fragments, §2/§7.2)."""
    return json.loads(TEMPLATES_FILE.read_text(encoding="utf-8"))


def apply_carrier_template(slot: dict, family: str,
                           templates: dict | None = None) -> dict:
    """Вшить шаблон носителя в slot.pos (§2: копия фрагментов В ПОЛЯ
    POS, не ссылка). Идемпотентно: при уже собранной формуле §1 — no-op.

    Для билдеров T5-54+: slot обязан нести claim R+ (иначе no-op —
    шаблон не создаёт заявку, а обслуживает её).
    """
    if slot.get("claim") != "R+":
        return slot
    if rplus_claim_requires_bare_and_carrier(slot)["status"] == "ok":
        return slot  # формула уже на месте — реестр не дублируем
    data = templates or load_templates()
    fam = (data.get("families") or {}).get(family)
    if not fam:
        raise ValueError(
            f"семья носителя «{family}» не описана в {TEMPLATES_FILE}")
    pos = slot.setdefault("pos", {})
    for field in ("wardrobe", "camera"):
        units = fam.get(field) or []
        existing = pos.setdefault(field, [])
        for u in units:
            if u not in existing:
                existing.append(u)
    neg = slot.setdefault("neg", {})
    for u in fam.get("anti_fill") or []:
        extra = neg.setdefault("extra", [])
        if u not in extra:
            extra.append(u)
    return slot


def fragments_for(family: str) -> dict:
    """Provenance-фрагменты семьи (verbatim-источник шаблона, §2:
    реестр = источник строк wardrobe)."""
    data = load_templates()
    fam = (data.get("families") or {}).get(family) or {}
    prov = fam.get("provenance") or {}
    frags = json.loads(FRAGMENTS_FILE.read_text(encoding="utf-8"))
    cats = frags.get("categories") or {}
    hits = {cat: [t for t in cats.get(cat, [])
                  if t in json.dumps(fam, ensure_ascii=False)]
            for cat in cats}
    return {**prov, "verbatim_hits": {k: v for k, v in hits.items() if v}}


def apply_canon_template(slot: dict, code: str,
                         canon: dict | None = None) -> dict:
    """Вшить механику канона Коула (A1–A34) в slot.pos — §9: шаблон
    обслуживает заявку R+ (claim уже поставлен планировщиком), не
    создаёт её. Идемпотентно: механика уже опознана — no-op.

    Для билдеров T5-54+: slot обязан нести claim R+.
    """
    if slot.get("claim") != "R+":
        return slot
    if code in canon_hits(slot):
        return slot  # механика уже опознана — не дублируем
    data = canon or load_canon()
    tech = next((t for t in data["techniques"] if t["code"] == code), None)
    if not tech:
        raise ValueError(
            f"механики «{code}» нет в каноне {CANON_FILE}")
    pos = slot.setdefault("pos", {})
    for field in ("wardrobe", "camera"):
        units = tech.get(field) or []
        existing = pos.setdefault(field, [])
        for u in units:
            if u not in existing:
                existing.append(u)
    # anti-fill: если фраза уже лежит в wardrobe (положительной
    # формулой), в neg её не дублируем — конфликт-гейт_negBase ловит
    # «гард глушит собственный POS-юнит» (T5-54 P25)
    _pos_units = {u.lower() for f in ("wardrobe", "weave")
                  for u in (pos.get(f) or [])}
    neg = slot.setdefault("neg", {})
    for u in tech.get("anti_fill") or []:
        if u.lower() in _pos_units:
            continue
        extra = neg.setdefault("extra", [])
        if u not in extra:
            extra.append(u)
    return slot
