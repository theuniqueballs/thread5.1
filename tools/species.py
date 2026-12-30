#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/species.py — Species (кины) в планировании FLASH (директива ILON, THREAD5.1).

Лёгкое восстановление Species-возможностей CORE в архитектуре FLASH:
реестр data/species.json (74 записи, байт-в-байт снимок V1 v2.7.0) снова
читается планированием — без тяжёлой папки core/, без контрактов и гейтов.

ИСТОРИЯ: фонд рас жил в thread5/specs/races.json (v2.7.0, READ ONLY).
В CORE (v2-beta@412609f) работал core/species.py: resolve kin_race → id,
pos_tags (анатомия в identity/body, не wardrobe), plannable, diversity,
проводка слота с приоритетом канона OC (H3.1). При сборке FLASH (Stage A,
dcd514e) данные перенесены байт-в-байт (data/species.json), модуль остался
в v2-beta — и Species выпал из рабочего планирования. Этот модуль
восстанавливает необходимое — той же логикой, что проверена CORE:

  - единая точка истины расы персонажа: data/characters.json
    appearance.kin_race (сырая строка канона); Species-слой только РЕШАЕТ
    строку в id реестра на чтении — данных не дублирует;
  - Species не навязывается: раса в слоте появляется только когда
    запланирована (мета-токен слота «R17 Jellyfish-kin»); human/plain —
    штатный случай, не дефект;
  - канон OC не подменяется: плановая раса, конфликтующая с kin_race
    канона, НЕ применяется — конфликт показывается, решение за автором;
  - BAN-01..04 и карантин R30 Frog-kin не назначаются никогда;
  - ориентир старого рабочего модуля: до ЧЕТЫРЁХ анатомических тегов
    на слот (pos_tags реестра → identity/body-зона POS-порядка FLASH,
    не wardrobe); граница «human face» из clarifier: телесный fur
    снимается (fur остаётся на видовых ушах/хвосте), NEG получает
    анти-морда гарды — видовые уши/хвосты не превращаются в морду;
  - сводка по батчу — информационная статистика (не гейт, не квота).

CLI-точки входа: tools/lookup.py (species | oc | species-summary);
проверки батчей: tools/preflight.py. Примеры планирования — §3.5
docs/FLASH-PRIMER.md.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIES_FILE = ROOT / "data" / "species.json"
CHARACTERS_FILE = ROOT / "data" / "characters.json"

# реестр: коды двузначные (R01..R70); решаем сырую строку по коду
_RACE_ID_RE = re.compile(r"\bR(\d{1,3})\b")
# мета-токен вида в шапке слота: «R17 Jellyfish-kin» или просто «R17»;
# BAN-коды тоже токен («BAN-01 Dwarves») — чтобы запрещённый вид ЛОВИЛСЯ
# проверкой, а не проходил молча. Имя без кода не токен — по коду и решаем.
SPECIES_META_RE = re.compile(r"^(?:R\d{1,3}|BAN-\d{2})(?:\s+\S.*)?$")
_BAN_RE = re.compile(r"^(BAN-\d{2})\b")
# шапка слота батча (тот же синтаксис, что tools/preflight.py; T5 и FLASH-id)
SLOT_HEAD_RE = re.compile(r"^(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*[^()]*$", re.M)
META_SPLIT = "·"

_CACHE: dict | None = None
_CHARS_CACHE: dict | None = None

# Фильтр анатомии для проводки (наследован от core/species.py, стоп-слова
# те же): метафоры LAW1 («like a») и wardrobe-дрейф не идут в POS-анатомию —
# рисуемые существительные, не проза и не одежда.
_ANATOMY_FILTER = ("like a", "dress", "wardrobe", "cuffs", "collar high",
                   "gold bell", "kimono", "tail-slit",
                   "wet-look knitwear")

# анти-морда гарды при границе «human face» (постмортем T5-55 §3.3, класс P16:
# уточнитель человеческого лица обязан попадать в производственный путь)
HUMAN_FACE_NEG_GUARDS = ("animal muzzle", "furry face", "animal snout")

# статусы, доступные планированию (BAN-01..04 и R30 — никогда)
PLANNABLE_STATUSES = ("active", "gold")


def _load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(SPECIES_FILE.read_text(encoding="utf-8"))
    return _CACHE


def _chars() -> dict:
    global _CHARS_CACHE
    if _CHARS_CACHE is None:
        data = json.loads(CHARACTERS_FILE.read_text(encoding="utf-8"))
        _CHARS_CACHE = {c["id"]: c for c in data["characters"]}
    return _CHARS_CACHE


# --------------------------------------------------------------- реестр

def races() -> list[dict]:
    """Полный фонд (включая banned/quarantine — для аудита и UI)."""
    return _load()["races"]


def get(race_id: str) -> dict | None:
    for r in races():
        if r["id"] == race_id:
            return r
    return None


def by_name(name: str) -> dict | None:
    """Запись по имени: точное совпадение, затем уникальная подстрока
    («kitsune» → R03 «Kitsune (fox-kin)»)."""
    low = name.strip().lower()
    for r in races():
        if r["name"].strip().lower() == low:
            return r
    hits = [r for r in races() if low in r["name"].strip().lower()]
    return hits[0] if len(hits) == 1 else None


def status(race_id: str) -> str | None:
    r = get(race_id)
    return r["status"] if r else None


def plannable() -> list[dict]:
    """Расы, доступные планированию: active + gold (69 из 74)."""
    return [r for r in races() if r["status"] in PLANNABLE_STATUSES]


def resolve(raw: str | None) -> str | None:
    """Id расы из сырой kin_race-строки канона («R37 Succubus-kin (…)» → R37).

    Канон персонажа — единая точка истины: строка сохраняется дословно,
    реестр решается по коду. Отсутствие кода (human/«—») → None —
    штатный случай «без расы» (dove, cand-t5-34-p27)."""
    if not raw:
        return None
    m = _RACE_ID_RE.search(raw)
    if not m:
        return None
    rid = f"R{int(m.group(1)):02d}"
    return rid if get(rid) else (m.group(0) if get(m.group(0)) else None)


def character_species(cid: str) -> dict | None:
    """Раса персонажа ядра: {'id': 'R45', 'race': {…}, 'raw': …} | None.

    Данные не дублируются: kin_race канона решается в реестр на чтении.
    Персонажи без расы (human, «—», null) → None — это не дефект."""
    c = _chars().get(cid)
    if not c:
        return None
    raw = (c.get("appearance") or {}).get("kin_race")
    rid = resolve(raw)
    if not rid:
        return None
    return {"id": rid, "race": get(rid), "raw": raw}


# ------------------------------------------- анатомия слота (проводка)

def slot_species_bundle(race_id: str, max_tags: int = 4) -> dict | None:
    """Производственный пакет Species для слота (ориентир — до 4 тегов).

    anatomy: теги pos_tags реестра после фильтра wardrobe/метафор; при
    границе «human face» в clarifier телесный fur-тег снимается (fur
    остаётся на видовых ушах/хвосте — границу описывает сам clarifier).
    clarifier: уточнение вида → identity-зона POS-порядка FLASH.
    anchor: якорь-существительное вида из clarifier («jellyfish girl»,
    «incense wisp spirit») — обязателен в identity-зоне POS, в лимит ≤4
    анатомии НЕ входит (ремонт B06: слово вида должно доходить до промпта,
    иначе гештальт читается аксессуаром/причёской — Issue #3 C.4).
    neg_guards: анти-морда гарды + видовые neg_additions реестра → NEG.
    banned/quarantine пакета не имеют — никогда."""
    r = get(race_id)
    if not r or r.get("status") not in PLANNABLE_STATUSES:
        return None
    tags = [t for t in (r.get("pos_tags") or [])
            if not any(w in t.lower() for w in _ANATOMY_FILTER)]
    cl = (r.get("clarifiers") or [None])[0] if r.get("clarifiers") else None
    neg_guards: list[str] = []
    if cl and "human face" in cl.lower():
        def _keeps_anatomy_boundary(t: str) -> bool:
            low = t.lower()
            return "ear" in low or "tail" in low or "fur" not in low
        tags = [t for t in tags if _keeps_anatomy_boundary(t)]
        neg_guards = list(HUMAN_FACE_NEG_GUARDS)
    neg_guards += [g for g in (r.get("neg_additions") or [])
                   if g not in neg_guards]
    return {
        "race": r["id"],
        "race_name": r["name"],
        "anchor": r.get("anchor"),          # якорь-существительное → identity-зона
        "tags": tags[:max_tags],          # анатомия → identity/body-зона
        "clarifier": cl,                  # уточнение вида → identity-зона
        "neg_guards": neg_guards,         # анти-морда + видовые → NEG
        "wardrobe_hook": r.get("wardrobe_hook"),
        "light_hook": r.get("light_hook"),
    }


def plan_race(character_id: str | None = None,
              species_id: str | None = None,
              slot_id: str | None = None) -> dict:
    """Решение о расе слота: приоритет КАНОНА OC (H3.1 CORE HARDENING).

      - слот ссылается на персонажа ядра → canonical kin_race — источник
        истины: та же плановая раса — штатно; другая — КОНФЛИКТ (плановая
        НЕ применяется, канон НЕ подменяется, решение за автором);
      - канонический персонаж БЕЗ расы (human) + плановая nonhuman —
        вид НЕ назначается автоматически: author review;
      - анонимный/фондовый персонаж MAIN/EXP: плановая раса по правилам
        реестра (species_id);
      - banned/quarantine блокируются всегда.

    Возвращает {'decision': 'ok'|'blocked', ...}; ok без расы — штатный
    human/plain-слот."""
    race_id: str | None = None
    origin: str | None = None
    blocked: str | None = None
    if character_id:
        cs = character_species(character_id)
        if cs is not None:
            if species_id and species_id != cs["id"]:
                return {
                    "slot": slot_id, "decision": "blocked",
                    "race": cs["id"], "race_name": cs["race"]["name"],
                    "planned": species_id,
                    "reason": (f"Species конфликт: канон {character_id} — "
                               f"{cs['id']} ({cs['race']['name']}), плановая "
                               f"{species_id}; плановая НЕ применяется, канон "
                               "НЕ подменяется — решение за автором"),
                }
            race_id = cs["id"]
            origin = f"канон OC ({character_id})"
        elif species_id:
            return {
                "slot": slot_id, "decision": "blocked", "race": None,
                "planned": species_id,
                "reason": (f"канонический персонаж {character_id} без расы "
                           f"(human), плановая {species_id} — вид НЕ "
                           "назначается автоматически; решение за автором"),
            }
    elif species_id:
        race_id = species_id
        origin = "планирование (мета-токен слота)"
    if race_id and not get(race_id):
        return {
            "slot": slot_id, "decision": "blocked", "race": race_id,
            "planned": species_id,
            "reason": f"раса {race_id} отсутствует в реестре (74 записи R01–R70)",
        }
    if race_id and status(race_id) not in PLANNABLE_STATUSES:
        return {
            "slot": slot_id, "decision": "blocked", "race": race_id,
            "planned": species_id,
            "reason": (f"раса {race_id} — статус {status(race_id)}: "
                       "назначение запрещено (BAN-01..04 / карантин R30)"),
        }
    if not race_id:
        return {"slot": slot_id, "decision": "ok", "race": None,
                "origin": None, "bundle": None}
    bundle = slot_species_bundle(race_id)
    return {"slot": slot_id, "decision": "ok", "race": race_id,
            "race_name": (get(race_id) or {}).get("name"),
            "origin": origin, "bundle": bundle}


# ----------------------------------------------------- сводка по батчу

def extract_species_token(raw_meta: str) -> str | None:
    """Мета-токен вида из шапки слота («OC · R · R17 Jellyfish-kin» →
    «R17 Jellyfish-kin»). None — слот human/plain (штатно)."""
    for part in raw_meta.split(META_SPLIT):
        p = part.strip()
        if SPECIES_META_RE.match(p):
            return p
    return None


def token_race_id(token: str) -> str | None:
    """Id реестра из мета-токена: «R17 Jellyfish-kin» → R17; «BAN-01 …» → BAN-01;
    неизвестный код (R99) → None. Один ресолвер для batch_scan и preflight."""
    m = _RACE_ID_RE.search(token)
    if m:
        rid = f"R{int(m.group(1)):02d}"
        return rid if get(rid) else (m.group(0) if get(m.group(0)) else None)
    bm = _BAN_RE.match(token.strip())
    return bm.group(1) if bm and get(bm.group(1)) else None


def batch_scan(text: str) -> dict:
    """Сводка Species по тексту батча — информационная статистика.

    Слоты с мета-токеном вида считаются species-слотами; OC-канон здесь
    НЕ учитывается (канон читается при планировании слота, не из меты).
    Токен сверяется с реестром: неизвестный код / запрещённый статус /
    несовпадение имени → issues (проверка, не гейт творчества)."""
    slots: list[dict] = []
    for m in SLOT_HEAD_RE.finditer(text):
        sid, slug, meta = m.group(1), m.group(2).strip(), m.group(3).strip()
        token = extract_species_token(meta)
        issues: list[str] = []
        race_id = None
        if token:
            race_id = token_race_id(token)
            r = get(race_id) if race_id else None
            if r is None:
                issues.append(f"{sid}: токен «{token}» — код отсутствует в реестре")
            elif r["status"] not in PLANNABLE_STATUSES:
                issues.append(f"{sid}: {race_id} {r['name']} — статус "
                              f"{r['status']}, назначение запрещено")
            else:
                name_part = token.split(None, 1)[1].strip() if len(token.split(None, 1)) > 1 else ""
                if name_part and name_part.lower() != r["name"].strip().lower():
                    issues.append(f"{sid}: имя в токене «{name_part}» ≠ реестр "
                                  f"«{r['name']}»")
        slots.append({"id": sid, "slug": slug, "token": token,
                      "race": race_id, "issues": issues})
    used = [s["race"] for s in slots if s["race"]]
    counts: dict[str, int] = {}
    for rid in used:
        counts[rid] = counts.get(rid, 0) + 1
    return {
        "total_slots": len(slots),
        "slots_with_species": len(used),
        "distinct_species": len(counts),
        "species_counts": dict(sorted(counts.items(),
                                      key=lambda kv: (-kv[1], kv[0]))),
        "human_or_plain_slots": len(slots) - len(used),
        "slots": slots,
        "issues": [i for s in slots for i in s["issues"]],
    }


def batch_summary_line(text: str) -> str:
    """Одна информационная строка сводки (для preflight/lookup)."""
    s = batch_scan(text)
    return (f"Species — {s['slots_with_species']} слот(ов) с видом · "
            f"{s['distinct_species']} разных видов · "
            f"{s['human_or_plain_slots']} human/plain "
            f"(из {s['total_slots']}; информационно, не гейт)")


# --------------------------------------------- инварианты и аудит

def validate() -> list[str]:
    """Инварианты реестра: уникальность id, словарь статусов,
    BAN-квота (4), карантин R30 — законы фонда V1."""
    problems: list[str] = []
    ids = [r["id"] for r in races()]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        problems.append(f"дубли id рас: {dupes}")
    allowed = {"active", "gold", "banned", "quarantine"}
    for r in races():
        if r.get("status") not in allowed:
            problems.append(f"{r['id']}: неизвестный статус {r.get('status')}")
    banned = [r["id"] for r in races() if r.get("status") == "banned"]
    if banned != ["BAN-01", "BAN-02", "BAN-03", "BAN-04"]:
        problems.append(f"BAN-квота реестра изменилась: {banned} (закон BAN-01..04)")
    quar = [r["id"] for r in races() if r.get("status") == "quarantine"]
    if quar != ["R30"]:
        problems.append(f"карантин изменился: {quar} (закон R30 Frog-kin)")
    return problems


def audit() -> dict:
    """Машинная сводка: фонд, статусы, покрытие персонажей kin_race.

    with_kin_string — непустых kin_race-строк; with_species — строк,
    решаемых в реестр по R-коду; разница (dove, cand-t5-34-p27) —
    human-нотации без вида: расхождение 62/60 объяснено, канон не правится."""
    with_kin = 0
    with_species: dict[str, str] = {}
    for cid, c in _chars().items():
        raw = (c.get("appearance") or {}).get("kin_race")
        if not raw:
            continue
        with_kin += 1
        rid = resolve(raw)
        if rid:
            with_species[cid] = rid
    st: dict[str, int] = {}
    for r in races():
        st[r["status"]] = st.get(r["status"], 0) + 1
    return {
        "fund_total": len(races()),
        "statuses": st,
        "plannable": len(plannable()),
        "characters_total": len(_chars()),
        "with_kin_string": with_kin,
        "characters_with_species": len(with_species),
        "character_species": with_species,
    }


if __name__ == "__main__":
    import sys
    a = audit()
    print(f"фонд: {a['fund_total']} · статусы: {a['statuses']} · "
          f"plannable: {a['plannable']}")
    print(f"персонажи: {a['characters_total']} · kin_race строк: "
          f"{a['with_kin_string']} · решаемых в вид: {a['characters_with_species']}")
    problems = validate()
    print("инварианты:", "OK" if not problems else problems)
    sys.exit(1 if problems else 0)
