"""core/species.py — Species Registry Core V2 (директива ILON §3, 2026-12-17).

Species (кины) — восстановление утраченной подсистемы V1 в планирование V2.

ИСТОРИЯ И ИСТОЧНИК: фонд рас жил в реестре эпохи V1
thread5/specs/races.json (v2.7.0, READ ONLY снимок). После перехода V2
(2026-12-06) расы выпали из производственного маршрута: данные остались
в снимке, но planning/rotation/diversity V2 их не читали. Директива
ILON «FULL INTEGRATION» §3: вернуть Species как полноценную часть
визуального и персонажного планирования — без выдумывания нового списка,
на восстановлении существующего фонда.

РЕШЕНИЯ (директива §3):
  - реестр: data/species.json — байт-в-байт перенос races[] из снимка
    (без клонов и новых имён; происхождение — в source);
  - единая точка истины расы персонажа: data/characters.json
    appearance.kin_race (сырая строка канона);Species-слой только
    РЕШАЕТ строку в id реестра — данных не дублирует;
  - Species не навязывается каждой картинке: раса в слоте появляется
    только когда запланирована (concept.species_id); без расы — штатно;
  - канон персонажа не подменяется: раса OC приходит из его канона,
    слот её наследует, а не выбирает;
  - BAN-01..04 (dwarves/goblins/trolls/orcs) и карантин R30 Frog-kin
    не назначаются никогда (законы реестра V1, сохранены).

Использование:
  sp.load()                      — реестр (74 записи);
  sp.get("R37")                  — запись расы или None;
  sp.resolve("R37 Succubus-kin…")— id расы из сырой kin_race строки;
  sp.character_species(cid)      — раса персонажа ядра (id + запись);
  sp.pos_tags(["R03"], …)        — анатомические POS-теги для сборки
                                   (анатомия в identity/body, не в
                                   wardrobe: раса — не одежда и не
                                   аксессуар);
  sp.plannable()                 — активные расы для планирования слотов;
  sp.diversity(slot_species)     — сводка разнообразия Species партии.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # thread5.1/
SPECIES_FILE = ROOT / "data" / "species.json"
CORE_FILE = ROOT / "data" / "characters.json"

_RACE_ID_RE = re.compile(r"\bR(\d{1,3})\b")
_CACHE: dict | None = None
_CHARS_CACHE: dict | None = None


def _load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(SPECIES_FILE.read_text(encoding="utf-8"))
    return _CACHE


def races() -> list[dict]:
    """Полный фонд (включая banned/quarantine — для аудита и UI)."""
    return _load()["races"]


def get(race_id: str) -> dict | None:
    for r in races():
        if r["id"] == race_id:
            return r
    return None


def by_name(name: str) -> dict | None:
    low = name.strip().lower()
    for r in races():
        if r["name"].strip().lower() == low:
            return r
    return None


def status(race_id: str) -> str | None:
    r = get(race_id)
    return r["status"] if r else None


def plannable() -> list[dict]:
    """Расы, доступные планированию: active + gold.
    banned (BAN-01..04) и quarantine (R30) не назначаются никогда."""
    return [r for r in races() if r["status"] in ("active", "gold")]


def resolve(raw: str | None) -> str | None:
    """Id расы из сырой kin_race-строки канона («R37 Succubus-kin (…)» → R37).

    Канон персонажа — единая точка истины: строка сохраняется дословно,
    реестр решается по коду. Отсутствие кода (человек/«—») → None —
    штатный случай «без расы»."""
    if not raw:
        return None
    m = _RACE_ID_RE.search(raw)
    if not m:
        return None
    rid = f"R{int(m.group(1)):02d}"
    # нормализация: в реестре коды двузначные (R01..R70); расширение
    # трёхзначными кодами не предвидится, но решаем одинаково
    return rid if get(rid) else (m.group(0) if get(m.group(0)) else None)


def _core() -> dict:
    global _CHARS_CACHE
    if _CHARS_CACHE is None:
        data = json.loads(CORE_FILE.read_text(encoding="utf-8"))
        _CHARS_CACHE = {c["id"]: c for c in data["characters"]}
    return _CHARS_CACHE


def character_species(cid: str) -> dict | None:
    """Раса персонажа ядра: {'id': 'R37', 'race': {...}, 'raw': …} | None.

    Данные не дублируются: kin_race канона решается в реестр на чтении.
    Персонажи без расы (человек, «—», null) → None — это не дефект."""
    c = _core().get(cid)
    if not c:
        return None
    raw = (c.get("appearance") or {}).get("kin_race")
    rid = resolve(raw)
    if not rid:
        return None
    return {"id": rid, "race": get(rid), "raw": raw}


def pos_tags(race_ids: list[str], max_tags: int = 6) -> list[str]:
    """Анатомические POS-теги рас для сборки слота.

    Теги идут в identity/body (раса — анатомия идентичности, НЕ wardrobe
    и НЕ аксессуар — директива §3 «не смешивать с тегами/аксессуарами»).
    Порядок — реестр; бюджет max_tags бережёт POS от floods; дубликаты
    между расами снимаются."""
    out: list[str] = []
    for rid in race_ids:
        r = get(rid)
        if not r or r["status"] not in ("active", "gold"):
            continue   # banned/quarantine в POS не попадают никогда
        for t in r.get("pos_tags") or []:
            if t not in out:
                out.append(t)
    return out[:max_tags]


def clarifier(race_ids: list[str]) -> str | None:
    """Дополнительный clarify-тег («kitsune, fox ears, fox tail, human face»).
    Один на слот: первый по порядку рас; склейки дифференциалов не создаём."""
    for rid in race_ids:
        r = get(rid)
        if not r or r["status"] not in ("active", "gold"):
            continue
        cl = r.get("clarifiers") or []
        if cl:
            return cl[0]
    return None


def wardrobe_hook(race_id: str) -> str | None:
    r = get(race_id)
    return (r or {}).get("wardrobe_hook")


def light_hook(race_id: str) -> str | None:
    r = get(race_id)
    return (r or {}).get("light_hook")


# ------------------------------------------------- разнообразие партии

def diversity(slot_species: dict[str, str]) -> dict:
    """Сводка Species партии: slot → race_id.

    Читается в отчёте разнообразия (quality.py): сколько слотов несут
    расу, сколько различных рас, повтор «одна раса на всё» — маркер
    монотонности. Слоты без расы — штатные, в дефекты не идут."""
    from collections import Counter
    used = [v for v in slot_species.values() if v]
    counts = Counter(used)
    return {
        "slots_with_species": len(used),
        "distinct_species": len(counts),
        "species_counts": dict(counts.most_common()),
        "human_or_plain_slots": len(slot_species) - len(used),
        "note": "Species — часть визуального разнообразия: расы не "
                "навязываются каждому слоту; повторы одной расы без "
                "исследовательской причины — маркер монотонности",
    }


def validate() -> list[str]:
    """Инварианты реестра: уникальность id, статусы, BAN-квота."""
    problems: list[str] = []
    ids = [r["id"] for r in races()]
    if len(ids) != len(set(ids)):
        dupes = {i for i in ids if ids.count(i) > 1}
        problems.append(f"дубли id рас: {sorted(dupes)}")
    allowed = {"active", "gold", "banned", "quarantine"}
    for r in races():
        if r.get("status") not in allowed:
            problems.append(f"{r['id']}: неизвестный статус {r.get('status')}")
    banned = [r["id"] for r in races() if r.get("status") == "banned"]
    if len(banned) != 4:
        problems.append(f"BAN-квота реестра изменилась: {banned} (закон BAN-01..04)")
    quar = [r["id"] for r in races() if r.get("status") == "quarantine"]
    if quar != ["R30"]:
        problems.append(f"карантин изменился: {quar} (закон R30 Frog-kin)")
    return problems


def audit() -> dict:
    """Машинная сводка для отчётов: фонд, статусы, покрытие персонажей."""
    from collections import Counter
    core = _core()
    with_race = {}
    for cid, c in core.items():
        rid = resolve((c.get("appearance") or {}).get("kin_race"))
        if rid:
            with_race[cid] = rid
    st = Counter(r["status"] for r in races())
    return {
        "fund_total": len(races()),
        "statuses": dict(st),
        "plannable": len(plannable()),
        "characters_total": len(core),
        "characters_with_species": len(with_race),
        "character_species": with_race,
    }
