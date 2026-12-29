#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/facelock.py — FaceLock в планировании FLASH (ADDENDUM: ANIME FACE
CONSISTENCY / FACELOCK + ADDENDUM 2: MODERN ANIME ONLY / YEAR TAG AUDIT).

Лёгкий слой контроля анимешной стилизации лица, совместимый с архитектурой
FLASH (паттерн — tools/species.py, без тяжёлой папки core/): реестр
data/facelock.json читается планированием, слот решает сам — базовый Core,
конкретный Face Profile, ограниченные Feature Accents (≤2, несовместимые
пары запрещены) или FACE:off для экспериментального теста.

Границы слоя (несгибаемые):
  - Species отвечает за КТО (анатомия), FaceLock — за КАК НАРИСОВАНО лицо;
    видовые признаки (ears/horns/tails/gills/tendrils) не трогаются,
    звериная морда не добавляется НИКОГДА (инвариант валидатора);
  - канон лица OC приоритетен: OC-слот без FACE-токена профиля не получает;
    FACE-токен на OC-слоте — подчинённый слой, канон VERBATIM не подменяется;
  - современная аниме-иллюстрация — единственное направление: decade/retro-
    теги в FaceLock-юнитах запрещены (ADDENDUM 2 §1), годовые теги
    (year 20XX/recent/newest) в базу не включаются до подтверждения
    рендерами (ADDENDUM 2 §2);
  - ни один вывод не «proven» до контрольных рендеров — статусы lineage /
    hypothesis / proven; сводка по батчу информационная (не гейт).

CLI-точки входа: tools/lookup.py (facelock | facelock-summary); проверки
батчей: tools/preflight.py. Примеры планирования — §3.6 FLASH-PRIMER.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACELOCK_FILE = ROOT / "data" / "facelock.json"

# мета-токен лица в шапке слота: FACE:core | FACE:soft | … | FACE:off;
# акценты после «+» (≤2): FACE:soft+tareme, FACE:core+sanpaku+long-eyelashes
FACE_META_RE = re.compile(r"^FACE:(off|[a-z-]+(?:\+[a-z-]+){0,2})$")
_FACE_CODE_RE = re.compile(r"^FACE:(off|[a-z-]+(?:\+[a-z-]+){0,2})$")

# decade/retro-маркеры POS (ADDENDUM 2 §1) — проверяются ТОЛЬКО у слотов
# с FACE-токеном: профиль современного аниме несовместим с ретро-дескриптором
# ранов. Слоты без FACE-токена не сканируются (ретро-концепт слота легален,
# прецедент T5-60 P16 «wrong-timeline-selfie-80s-outfit»).
RETRO_POS_RE = re.compile(
    r"\b(?:[6789]0s|1950s|1960s|1970s|1980s|1990s|2000s|2010s)\b"
    r"|\bretro (?:anime|artstyle)\b|\bfaux retro\b"
    r"|\bold anime\b|\bvintage anime\b"
    r"|\b(?:2000s|1990s|1980s|1970s|2010s) \(style\)",
    re.I,
)
INTENTIONAL_RETRO = "[INTENTIONAL RETRO]"

# годовые/временные маркеры POS (ADDENDUM 2 §2) — информационный аудит;
# голое слово year не матчится (сцены «new year» — не дескриптор эстетики)
YEAR_POS_RE = re.compile(
    r"\byear 20\d{2}\b|\bnewest\b|\brecent\b", re.I,
)

# звериная морда: FaceLock-юниты никогда её не несут (валидатор реестра)
BEAST_FACE_FORBIDDEN = (
    "animal muzzle", "animal snout", "furry face", "animal head",
    "beast face", "muzzle",
)

_CACHE: dict | None = None


def _load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(FACELOCK_FILE.read_text(encoding="utf-8"))
    return _CACHE


# --------------------------------------------------------------- реестр

def core() -> dict:
    return _load()["core"]


# ------------------------------------------- FaceLock Lite (NOAH §II, 2026-12-29)

# Токен lite: FACE:lite | FACE:lite+<один простой акцент>. Профили и акценты
# 1.1.0 в lite автоматически НЕ подключаются — материал 5.2.
LITE_CODE = "lite"


def default_mode() -> str:
    """Режим слоя по умолчанию: lite (простая старая фейс-линия) | full (1.1.0).

    ВАЖНО (аудит B06, 2026-12-30): это РЕКОМЕНДАЦИЯ планированию для новых
    слотов, а НЕ автоматическое применение. Слой включается только явным
    FACE-токеном в шапке слота — слот без токена слоя не несёт (штатно;
    см. data/facelock.json default_mode_note). Функция ни одним гейтом не
    вызывается для авто-применения: поведение слотов не меняется без
    рендер-доказательств (OC-канон / FACE:off / ретро-концепты)."""
    return _load().get("default_mode") or "full"


def lite() -> dict:
    """Блок lite: шаблон старой фейс-строки T5-38/39, скелет POS, стиль-пара NEG."""
    return _load().get("lite") or {}


def lite_pos_units() -> list[str]:
    """Обязательный скелет POS lite-строки (цвет/выражение — слоты шаблона)."""
    return list(lite().get("pos_skeleton") or [])


def lite_neg_units() -> list[str]:
    return list(lite().get("neg_units") or [])


def lite_accent_cap() -> int:
    return int(lite().get("accent_cap") or 1)


# «<цвет> anime eyes <выражение>» — доставка lite-строки в фактический POS
LITE_EYES_RE = re.compile(
    r"\b([a-z][a-z0-9-]*) anime eyes\b(\s+[a-z][a-z0-9-]+)?", re.I)


def _lite_delivery_issues(pos_text: str) -> list[str]:
    """Аудит фактического POS (не только реестра): якорь стиля, цвет и
    выражение при «anime eyes», малые нос и рот — скелет lite."""
    m = LITE_EYES_RE.search(pos_text or "")
    if not m:
        return ["доставка lite: POS не несёт «<цвет> anime eyes <выражение>» "
                "(шаблон lite: " + str(lite().get("template") or "") + ")"]
    if not m.group(2):
        return ["доставка lite: у «anime eyes» нет слова выражения "
                "(шаблон lite требует <цвет> anime eyes <выражение>)"]
    return []


def _lite_leak_notes(pos_text: str, declared_accents: list[str] | None = None) -> list[str]:
    """NOAH §II: профили и акценты 1.1.0 не должны «прилипать» к стандартному
    FLASH-промпту. Пакет lite их не отдаёт — эта проверка смотрит ФАКТИЧЕСКИЙ
    POS lite-слота и говорит, если там оказался юнит профиля/акцента, не
    объявленный токеном (advisory, не гейт: рендер-доказательства нет)."""
    low = (pos_text or "").lower()
    if not low:
        return []
    skeleton = {u.lower() for u in lite_pos_units()}
    allowed = {accent_tag(a).lower() for a in (declared_accents or [])}
    leaks: list[str] = []
    for p in profiles():
        for u in profile_units(p):
            ul = u.lower()
            if ul in skeleton or ul in allowed:
                continue
            if ul in low:
                leaks.append(f"«{u}» ({p['code']})")
    if not leaks:
        return []
    return ["advisory: lite-слот несёт юниты полного реестра 1.1.0 — "
            + ", ".join(dict.fromkeys(leaks))
            + " — профиль/акцент прилип к стандартному промпту (NOAH §II: "
              "материал 5.2 подключается только явным FACE-токеном)"]


def profiles() -> list[dict]:
    return _load()["profiles"]


def accents() -> list[dict]:
    return _load()["feature_accents"]


def get_profile(code: str) -> dict | None:
    for p in profiles():
        if p["code"] == code:
            return p
    return None


def get_accent(aid: str) -> dict | None:
    for a in accents():
        if a["id"] == aid:
            return a
    return None


def accent_tag(aid: str) -> str:
    """Канонический POS-тег акцента по его id-коду токена."""
    a = get_accent(aid)
    return a["canonical"] if a else aid


def profile_units(prof: dict) -> list[str]:
    """POS-юниты профиля (строки для identity-зоны)."""
    return list(prof.get("pos_units") or [])


def profile_neg_units(prof: dict) -> list[str]:
    return list(prof.get("neg_units") or [])


def core_pos_units(include_optional: bool = False) -> list[str]:
    units = [u["tag"] for u in core().get("pos_units") or []]
    if include_optional:
        units += [u["tag"] for u in core().get("pos_units_optional") or []]
    return units


def core_neg_units() -> list[str]:
    return [u["tag"] for u in core().get("neg_units") or []]


# ------------------------------------------------------- разбор токена

def parse_token(token: str) -> dict:
    """FACE-токен → {'off': bool, 'profile': str|None, 'accents': [id…]}.
    None — не FACE-токен. Структурно неверный код возвращается как
    {'invalid': token} — preflight ловит до рендера."""
    m = _FACE_CODE_RE.match(token.strip())
    if not m:
        return None
    body = m.group(1)
    if body == "off":
        return {"off": True, "profile": None, "accents": []}
    parts = body.split("+")
    prof = parts[0]
    known_profiles = {"core", LITE_CODE} | {p["code"] for p in profiles()}
    known_accents = {a["id"] for a in accents()}
    cap = lite_accent_cap() if prof == LITE_CODE else (_load().get("accent_cap") or 2)
    return {"off": False, "profile": prof,
            "accents": parts[1:],
            "invalid": prof not in known_profiles
            or len(parts) - 1 > cap
            or any(a not in known_accents for a in parts[1:])}


def resolve_token(raw_meta: str) -> str | None:
    """FACE-токен из мета-строки шапки слота. None — слоя нет (штатно)."""
    for part in raw_meta.split("·"):
        p = part.strip()
        if FACE_META_RE.match(p):
            return p
    return None


# ------------------------------------------------------ пакет слота

def slot_face_bundle(token: str | None) -> dict | None:
    """Производственный пакет FaceLock для слота по FACE-токену.

    pos_units → identity-зона POS (§2 п.4), neg_units → NEG после флооров.
    FACE:off → {'off': True} (слой отключён для теста). None — слоя нет.
    Несовместимые пары акцентов и структурные ошибки отдаются как issues."""
    if not token:
        return None
    t = parse_token(token)
    if t is None:
        return {"issues": [f"токен «{token}» не распознан (FACE:…)"]}
    if t.get("invalid"):
        return {"issues": [f"токен «{token}» — неизвестный профиль/акцент"]}
    if t["off"]:
        return {"off": True, "pos_units": [], "neg_units": [],
                "accents": [], "issues": []}
    issues: list[str] = []
    is_lite = t["profile"] == LITE_CODE
    prof = get_profile(t["profile"])
    if is_lite:
        # lite: ТОЛЬКО простая строка старой школы — ни профилей, ни Core-опций
        pos_units = lite_pos_units()
        neg_units = lite_neg_units()
        if not pos_units or not neg_units:
            return {"issues": [f"токен «{token}» — блок lite отсутствует в реестре"]}
    else:
        pos_units = list(core_pos_units())
        if prof is not None:
            pos_units += list(profile_units(prof))
        neg_units = list(core_neg_units())
        if prof is not None:
            neg_units += list(profile_neg_units(prof))
    for aid in t["accents"]:
        pos_units.append(accent_tag(aid))
    # дубли: акцент уже несётся профилем/ядром — шум, не ошибка
    low_seen: set[str] = set()
    for u in pos_units:
        if u.lower() in low_seen:
            issues.append(f"дубль юнита «{u}» (уже в профиле/ядре/акцентах)")
        low_seen.add(u.lower())
    # несовместимые пары (внутри пакета: профиль-юниты + акценты)
    all_units_low = [u.lower() for u in pos_units]
    pair_index = {a: i for i, a in enumerate(all_units_low)}
    incompat = _load().get("incompatible_pairs") or []
    for a1, a2 in incompat:
        t1, t2 = accent_tag(a1).lower(), accent_tag(a2).lower()
        if t1 in pair_index and t2 in pair_index:
            issues.append(
                f"несовместимая пара «{t1}» + «{t2}» — противоположные "
                "характеристики не собираются ради количества тегов")
    return {"off": False, "profile": t["profile"],
            "mode": LITE_CODE if is_lite else "full",
            "profile_name": (lite().get("name") if is_lite else
                             (prof["name"] if prof else (
                                 core().get("name") if t["profile"] == "core" else None))),
            "accents": t["accents"],
            "pos_units": pos_units, "neg_units": neg_units,
            "issues": issues}


def plan_face(slot_id: str | None = None,
              token: str | None = None,
              is_oc_slot: bool = False,
              species_has_human_face: bool | None = None,
              pos_text: str = "",
              neg_text: str = "") -> dict:
    """Решение о face-слое слота: канон OC приоритетен, видовая граница
    уважается, доставка пакета в POS/NEG проверяется.

    - слот без токена: ок, face-слой не запланирован (human/plain-штатно,
      для OC — канон VERBATIM управляет лицом);
    - OC-слот с профилем: подчинённый слой — информационный note;
    - вид без clarifier «human face»: advisory (face-геометрия — решение
      автора);
    - токен при off: ок (экспериментальный тест);
    - юниты пакета, отсутствующие в POS/NEG: fail доставки (прецедент
      affect-гейта: «THESIS обещает эмоцию, POS её не несёт»)."""
    out: dict = {"slot": slot_id, "decision": "ok", "token": token,
                 "bundle": None, "issues": [], "notes": []}
    if not token:
        out["notes"].append("face-слой не запланирован"
                            + (" (OC: канон лица VERBATIM)" if is_oc_slot else ""))
        return out
    bundle = slot_face_bundle(token)
    out["bundle"] = bundle
    if bundle is None:
        out["decision"] = "blocked"
        out["issues"].append(f"токен «{token}» не распознан")
        return out
    # дубль юнита (акцент уже несётся профилем/ядром) — сигнал выбора, не
    # структурная ошибка: блокировать его = запрещать легальный токен
    # FACE:soft+tareme при полной доставке (находка PHASE A 2026-12-27).
    # Комментарий slot_face_bundle: «шум, не ошибка» — routed в notes.
    for i in bundle.get("issues") or []:
        if i.startswith("дубль юнита"):
            out["notes"].append(i + " — акцент избыточен, POS не дублируется")
        else:
            out["issues"].append(i)
    if out["issues"]:
        # структурные ошибки пакета (неизвестный профиль/акцент/пара) —
        # блок до рендера, доставка не проверяется
        out["decision"] = "blocked"
        return out
    if bundle.get("off"):
        out["notes"].append("FACE:off — слой отключён для эксперимента")
        return out
    if bundle.get("mode") == LITE_CODE:
        out["notes"].append(
            "FaceLock Lite: простая фейс-строка старой школы; профили и "
            "акценты 1.1.0 автоматически НЕ подключаются (материал 5.2) — "
            "только явный FACE-токен")
    if is_oc_slot:
        out["notes"].append(
            "OC-слот: профиль подчинён канону — утверждённые черты лица "
            "канона VERBATIM не переписываются, конфликт виден, решение "
            "за автором")
    if species_has_human_face is False:
        out["notes"].append(
            "вид без clarifier «human face»: face-геометрия профиля — "
            "advisory, решение за автором")
    pos_l = (pos_text or "").lower()
    neg_l = (neg_text or "").lower()
    missing_pos = [u for u in bundle["pos_units"] if u.lower() not in pos_l]
    missing_neg = [u for u in bundle["neg_units"] if u.lower() not in neg_l]
    if missing_pos:
        out["decision"] = "blocked"
        out["issues"].append(
            "доставка: POS не несёт юниты токена " + token + ": "
            + ", ".join(missing_pos))
    if missing_neg:
        out["decision"] = "blocked"
        out["issues"].append(
            "доставка: NEG не несёт гарды токена " + token + ": "
            + ", ".join(missing_neg))
    # lite-доставка (NOAH §II): шаблон требует <цвет> anime eyes <выражение>
    if bundle.get("mode") == LITE_CODE:
        for i in _lite_delivery_issues(pos_text):
            out["decision"] = "blocked"
            out["issues"].append(i)
        out["notes"].extend(_lite_leak_notes(pos_text, bundle.get("accents")))
    # ретро-маркеры в POS face-слота (ADDENDUM 2 §1)
    if RETRO_POS_RE.search(pos_text or "") and INTENTIONAL_RETRO not in (pos_text or ""):
        out["decision"] = "blocked"
        out["issues"].append(
            "retro-маркер decade в POS face-слота (ADDENDUM 2 §1): профиль "
            "современного аниме несовместим с ретро-дескрипторами; намеренный "
            "ретро-концепт — [INTENTIONAL RETRO] и слот без FaceLock")
    # годовые маркеры (ADDENDUM 2 §2) — информационно, не блок
    if YEAR_POS_RE.search(pos_text or ""):
        out["notes"].append(
            "year-маркер в POS (ADDENDUM 2 §2): эффект не подтверждён "
            "рендерами — если тянет к старой манере, убрать из POS")
    return out


def species_compatibility(species_clarifiers: list[str] | None) -> dict:
    """Совместимость face-слоя с видом: clarifier «human face» → полный
    профиль; без clarifier → advisory. Звериная морда никогда не добавляется."""
    cl_text = " ".join((species_clarifiers or [])).lower()
    if "human face" in cl_text:
        return {"mode": "full", "note": "clarifier вида объявляет human face — полный профиль совместим"}
    if species_clarifiers:
        return {"mode": "advisory",
                "note": "clarifier не объявляет human face — face-геометрия профиля по решению автора"}
    return {"mode": "full", "note": "вид не указан — human/plain, профиль совместим"}


# ----------------------------------------------------- сводка по батчу

def batch_scan(text: str) -> dict:
    """Сводка FaceLock по тексту батча — информационная статистика.

    Токен сверяется с реестром: неизвестный профиль/акцент, несовместимые
    пары, ретро-маркеры в face-слоте → issues (проверка, не гейт творчества).
    Ретро-маркеры слотов БЕЗ FACE-токена не сканируются (ретро-концепт
    слота легален, T5-60 P16)."""
    slot_head_re = re.compile(
        r"^(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*[^()]*$", re.M)
    slots: list[dict] = []
    for m in slot_head_re.finditer(text):
        sid, slug, meta = m.group(1), m.group(2).strip(), m.group(3).strip()
        token = resolve_token(meta)
        issues: list[str] = []
        parsed = parse_token(token) if token else None
        if token and (parsed is None or parsed.get("invalid")):
            issues.append(f"{sid}: токен «{token}» — неизвестный профиль/акцент")
        slots.append({"id": sid, "slug": slug, "token": token,
                      "profile": (parsed or {}).get("profile"),
                      "accents": (parsed or {}).get("accents", []),
                      "off": bool((parsed or {}).get("off")), "issues": issues})
    with_face = [s for s in slots if s["token"] and not s["off"]]
    off = [s for s in slots if s["off"]]
    prof_counts: dict[str, int] = {}
    for s in with_face:
        prof_counts[s["profile"]] = prof_counts.get(s["profile"], 0) + 1
    acc_counts: dict[str, int] = {}
    for s in with_face:
        for a in s["accents"]:
            acc_counts[a] = acc_counts.get(a, 0) + 1
    return {
        "total_slots": len(slots),
        "slots_with_face": len(with_face),
        "slots_face_off": len(off),
        "slots_no_face": len(slots) - len(with_face) - len(off),
        "profile_counts": dict(sorted(prof_counts.items(),
                                      key=lambda kv: (-kv[1], kv[0]))),
        "accent_counts": dict(sorted(acc_counts.items(),
                                     key=lambda kv: (-kv[1], kv[0]))),
        "slots": slots,
        "issues": [i for s in slots for i in s["issues"]],
    }


def batch_summary_line(text: str) -> str:
    """Одна информационная строка сводки (для preflight/lookup)."""
    s = batch_scan(text)
    prof = ", ".join(f"{k}×{v}" for k, v in s["profile_counts"].items()) or "—"
    acc = ", ".join(f"{k}×{v}" for k, v in s["accent_counts"].items()) or "—"
    return (f"FaceLock — {s['slots_with_face']} слот(ов) с FACE "
            f"(профили: {prof}; accents: {acc}) · off {s['slots_face_off']} · "
            f"без-face {s['slots_no_face']} "
            f"(из {s['total_slots']}; информационно, не гейт)")


# ------------------------------------------------- инварианты и аудит

def validate() -> list[str]:
    """Инварианты реестра (ADDENDUM 1 §3 + ADDENDUM 2):
    - профили/акценты уникальны, коды нижним регистром;
    - НИ ОДИН юнит реестра не несёт decade/retro-тег (ADDENDUM 2 §1);
    - НИ ОДИН юнит не несёт звериной морды (граница Species);
    - исключённые теги (anime, anime screenshot, official art/style,
      mature female, flat cel-shaded…) не используются как юниты;
    - несовместимые пары ссылаются на существующие акценты;
    - Core не несёт форму-фиксаторы (анти-клон закон)."""
    problems: list[str] = []
    d = _load()
    codes = [p["code"] for p in profiles()]
    if len(codes) != len(set(codes)):
        problems.append(f"дубли кодов профилей: {codes}")
    if any(c != c.lower() for c in codes):
        problems.append(f"коды профилей не в нижнем регистре: {codes}")
    aids = [a["id"] for a in accents()]
    if len(aids) != len(set(aids)):
        problems.append(f"дубли id акцентов: {aids}")
    canon_codes = {"core"} | set(codes)
    if not canon_codes <= {"core", "soft", "elegant", "sharp", "mature", "dreamy"}:
        problems.append(f"неожиданные коды профилей: {canon_codes}")
    # все юниты: без decade/retro, без морды, без исключённых тегов
    all_units: list[tuple[str, str]] = []
    for u in core().get("pos_units") or []:
        all_units.append(("core", u["tag"]))
    for u in core().get("pos_units_optional") or []:
        all_units.append(("core?", u["tag"]))
    for u in core().get("neg_units") or []:
        all_units.append(("core-neg", u["tag"]))
    for p in profiles():
        for u in p.get("pos_units") or []:
            all_units.append((p["code"], u))
        for u in p.get("neg_units") or []:
            all_units.append((p["code"] + "-neg", u))
    for a in accents():
        all_units.append(("accent:" + a["id"], a["canonical"]))
    for u in lite().get("pos_skeleton") or []:
        all_units.append(("lite", u))
    for u in lite().get("neg_units") or []:
        all_units.append(("lite-neg", u))
    for src, u in all_units:
        low = u.lower()
        if RETRO_POS_RE.search(low):
            problems.append(f"{src}: юнит «{u}» несёт decade/retro-маркер (ADDENDUM 2 §1)")
        if any(b in low for b in BEAST_FACE_FORBIDDEN):
            problems.append(f"{src}: юнит «{u}» несёт звериную морду (Species-граница)")
        for bad in ("anime", "anime screenshot", "official art", "official style",
                    "mature female", "flat cel-shaded", "beautiful detailed eyes",
                    "large expressive"):
            if bad == "anime":
                # точное слово anime как отдельный тег запрещено; составные
                # («anime coloring», «stylized 2D anime face») легальны
                if low == "anime" or low.startswith("anime,") or low.endswith("anime"):
                    problems.append(f"{src}: юнит «{u}» — универсальный тег anime")
            elif bad in low:
                problems.append(f"{src}: юнит «{u}» — исключённый тег «{bad}»")
    core_low = [u["tag"].lower() for u in core().get("pos_units") or []]
    for fixator in ("small nose", "small mouth"):
        if fixator in core_low:
            problems.append(f"core: форма-фиксатор «{fixator}» в Core (анти-клон закон)")
    # lite (v1.2.0, NOAH §II): возвращённая старая фейс-строка — скелет POS,
    # стиль-пара NEG без photorealistic, кап акцентов 1; профили/акценты
    # 1.1.0 не удалены (материал 5.2) и в lite автоматически не подключаются.
    lt = lite()
    if not lt:
        problems.append("lite: блок отсутствует в реестре (v1.2.0)")
    else:
        skel = [u.lower() for u in lt.get("pos_skeleton") or []]
        for need in ("stylized 2d anime face", "anime eyes",
                     "small nose", "small mouth"):
            if need not in skel:
                problems.append(f"lite: в скелете POS нет «{need}»")
        lneg = [u.lower() for u in lt.get("neg_units") or []]
        for need in ("3d face", "realistic facial structure"):
            if need not in lneg:
                problems.append(f"lite: в NEG нет стиль-пары «{need}»")
        if any("photorealistic" in u for u in lneg):
            problems.append(
                "lite: «photorealistic» в NEG (приказ автора 2026-12-12 — "
                "не возвращать)")
        if int(lt.get("accent_cap") or 0) != 1:
            problems.append(
                f"lite: кап акцентов {lt.get('accent_cap')} (должен быть 1)")
    incompat = _load().get("incompatible_pairs") or []
    for a1, a2 in incompat:
        for x in (a1, a2):
            if x not in aids:
                problems.append(f"incompatible_pairs: неизвестный акцент «{x}»")
    return problems


def audit() -> dict:
    """Машинная сводка: состав, статусы, покрытие."""
    d = _load()
    st: dict[str, int] = {"lineage": 0, "hypothesis": 0, "proven": 0}
    for p in profiles():
        st[p.get("status", "?")] = st.get(p.get("status", "?"), 0) + 1
    return {
        "version": d.get("version"),
        "default_mode": d.get("default_mode"),
        "lite": {
            "template": lite().get("template"),
            "pos_skeleton": lite_pos_units(),
            "neg_units": lite_neg_units(),
            "accent_cap": lite_accent_cap(),
        },
        "core_pos": core_pos_units(),
        "core_pos_optional": [u["tag"] for u in core().get("pos_units_optional") or []],
        "core_neg": core_neg_units(),
        "profiles": {p["code"]: p["name"] for p in profiles()},
        "profile_statuses": st,
        "accents": len(accents()),
        "accent_cap": d.get("accent_cap"),
        "incompatible_pairs": d.get("incompatible_pairs"),
        "retro_patterns": len((d.get("retro_blocklist") or {}).get("patterns") or []),
        "excluded_tags": len(d.get("excluded_tags") or []),
        "year_matrix_arms": len((d.get("year_audit") or {}).get("matrix_b_arms") or []),
    }


if __name__ == "__main__":
    import sys
    a = audit()
    print(f"FaceLock {a['version']} · Core POS {a['core_pos']} / NEG {a['core_neg']}")
    print(f"режим по умолчанию: {a['default_mode']} · lite POS {a['lite']['pos_skeleton']} "
          f"/ NEG {a['lite']['neg_units']} (кап {a['lite']['accent_cap']})")
    print(f"профили: {a['profiles']} · статусы: {a['profile_statuses']}")
    print(f"акценты: {a['accents']} (кап {a['accent_cap']}) · "
          f"несовместимые пары: {a['incompatible_pairs']}")
    problems = validate()
    print("инварианты:", "OK" if not problems else problems)
    sys.exit(1 if problems else 0)
