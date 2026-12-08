"""core/characters.py — Character Core V2 (II-06 §1).

Миграция пяти старых реестров в единое ядро data/characters.json + генерация
проекций (render_tags / chat_card / story_card / ui_card).

Правила миграции (II-06):
  1. данные канона внешности, батчей, квитанций — неприкосновенны;
  2. relations и новые канонические факты — ТОЛЬКО по подтверждению автора
     (миграция пишет relations: []);
  3. исходные записи сохраняются в legacy дословно (без потерь полей);
  4. 9 имённых кандидатов T5-41 в канон НЕ вносятся (только по вердикту автора).

Источники (thread5/specs + thread5/bot-forge):
  oc-canon.json (34: 32 active + 2 reserve) -> kind=OC
  guest-roster.json (11) -> kind=FRANCHISE_GUEST
  special-roster.json (7) -> kind=SO_GUEST
  oc-candidates.json (50 анонимных) -> kind=CANDIDATE
  bot-forge/bots/B-01..B-11 -> kind=BOT (11; внешний вид — проекция, миграция формата по док. II-06 §1.5-bis)
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # thread5.1/
LEGACY = ROOT / "thread5"                                # исторический снимок (read-only)
CORE_FILE = ROOT / "data" / "characters.json"
PROJ_FILE = ROOT / "data" / "characters.projections.json"
LOCKS_FILE = ROOT / "data" / "appearance-locks.json"    # essential appearance locks (post-flight T5-42)

KINDS = ("OC", "FRANCHISE_GUEST", "SO_GUEST", "BOT", "CANDIDATE")


def _slug(name: str) -> str:
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s or "unnamed"


def _as_list(v) -> list:
    """Нормализация списочных полей: одна строка — ОДИН элемент списка,
    а не массив символов (инцидент Miyu 2026-12-06: строковые
    signature_marks разворачивались по буквам через tags.extend →
    render_tags из отдельных букв, ui_card.one_line = «s»).
    None → []; список/кортеж/множество → без None-элементов; прочее → один элемент."""
    if v is None:
        return []
    if isinstance(v, (list, tuple, set, frozenset)):
        return [x for x in v if x is not None]
    return [v]


def _read(rel: str) -> dict:
    return json.loads((LEGACY / rel).read_text(encoding="utf-8"))


# ------------------------------------------------- essential appearance locks

_LOCKS_CACHE: dict | None = None


def _locks_data() -> dict:
    """data/appearance-locks.json: обязательные признаки внешности
    каноничных OC — отдельные POS-юниты, дословно (не компактизация).
    Канон данных не трогает: полный legacy-текст в ядре без изменений."""
    global _LOCKS_CACHE
    if _LOCKS_CACHE is None:
        _LOCKS_CACHE = json.loads(LOCKS_FILE.read_text(encoding="utf-8"))["characters"]
    return _LOCKS_CACHE


def appearance_locks(cid: str) -> dict | None:
    """Locks персонажа или None. Юниты identity/body — ЦЕЛЫЕ строки:
    цветовые переходы сохраняются целиком, строки не разворачиваются
    в символы (инцидент Miyu — закон)."""
    return _locks_data().get(cid)


def locked_pos_units(cid: str) -> dict[str, list[str]]:
    """POS-юниты essential locks: {'identity': [...], 'body': [...]}.
    Для персонажа без locks — пустые списки (компактизация legacy тегов
    по-прежнему возможна, но не обрезает обязательные признаки — см.
    tools/build_t5_42.py compact(protect=...))."""
    lk = appearance_locks(cid)
    if not lk:
        return {"identity": [], "body": []}
    return {"identity": list(lk["identity_units"]),
            "body": list(lk["body_units"])}


def character_neg_guards(cid: str) -> list[str]:
    """Персонажеский NEG из locks (складывается с базой-43 и тематическими
    гардами слота при сборке)."""
    lk = appearance_locks(cid)
    return list(lk["neg_guards"]) if lk else []


def no_pos_words(cid: str) -> list[str]:
    """Слова, запрещённые в POS данного персонажа (Ruuj: 'young')."""
    lk = appearance_locks(cid)
    return list(lk.get("no_pos_words") or []) if lk else []


def has_full_locks(cid: str) -> bool:
    """Полные каноничные ограничения внешности есть? Требование к тройке
    OC CANON (политика состава, data/cast-policy.json)."""
    return appearance_locks(cid) is not None


# ---------------------------------------------------------------- миграция

def _migrate_oc(rec: dict, name: str) -> dict:
    """oc-canon: старый (12) и новый (22) форматы -> единая запись."""
    return {
        "id": rec.get("id") or _slug(name),
        "name": name,
        "aliases": [],
        "kind": "OC",
        "status": "active" if rec.get("active", True) else "reserve",
        "origin": {
            "franchise": None,
            "tarot": rec.get("tarot"),
            "element": rec.get("element"),
            "zodiac": rec.get("zodiac"),
        },
        "appearance": {
            "hair": rec.get("hair"),
            "eyes": rec.get("eyes"),
            "skin": rec.get("skin"),
            "build": rec.get("body_type"),
            "kin_race": rec.get("race"),
            "signature_marks": _as_list(rec.get("signature_marks")),
            "locks": _as_list(rec.get("appearance_lock")),
            "wardrobe": rec.get("canonical_garment"),
            "wardrobe_policy": rec.get("wardrobe_policy"),
            "allowed_variations": _as_list(rec.get("allowed_variations")),
            "appearance_run": None,
            "canon_run": None,
        },
        "persona": {
            "emotional_register": rec.get("emotional_register") or None,
            "traits_as_actions": [],
            "voice": None,   # выкройка — из B-10; заполняется по случаю (II-06 §1.7)
            "habits": [],
            "ed_pairs": [],
        },
        "relations": [],  # ДАННЫЕ — только по подтверждению автора
        "usage": {
            "pos_policy": "canon_tags",
            "zero_appearance": False,
            "modes_allowed": [],
            "forbidden": [],
            "mandatory_elements": [],
            "notes": rec.get("neg_additions") or rec.get("anti_shield") or None,
        },
        "history": {
            "birth": rec.get("birth"),
            "ocid_num": rec.get("ocid_num"),
            "promoted_from": rec.get("promoted_from"),
            "render_receipts": [rec["render_receipts"]] if isinstance(rec.get("render_receipts"), str) else (rec.get("render_receipts") or []),
            "verdict_refs": [],
            "usage": [],
            "origin_research": None,
            "bot_doc": None,
            "persona_format": None,
            "orders": [],
        },
        "adult": None,  # OC-канон: взрослость — закон проекта (eternal floors anti_loli)
        "legacy": rec,
    }


def _migrate_guest(g: dict, idx: int) -> dict:
    return {
        "id": g.get("id") or f"g{idx + 1:02d}",
        "name": g["canonical_name"],
        "aliases": g.get("aliases") or [],
        "kind": "FRANCHISE_GUEST",
        "status": "active",
        "origin": {"franchise": g.get("franchise"), "tarot": None, "element": None,
                   "zodiac": None, "note": g.get("notes")},
        "appearance": {
            "hair": None, "eyes": None, "skin": None, "build": None,
            "kin_race": None,
            "signature_marks": g.get("unique_traits") or [],   # kind-политика: маркеры, не POS-ран
            "locks": [],
            "wardrobe": None, "wardrobe_policy": None, "allowed_variations": [],
            "appearance_run": g.get("appearance_run"),  # РЕЕСТР: исследование/вердикты, НИКОГДА в POS
            "canon_run": None,
        },
        "persona": None,
        "relations": [],
        "usage": {
            "pos_policy": "name_only_franchise",
            "zero_appearance": True,  # zeroAppearance-закон (гейт эры 1.38.0)
            "modes_allowed": [],
            "forbidden": g.get("usage") or [],
            "mandatory_elements": [],
            "notes": "имя — последняя строка POS; франшиза-триггер — ранний тег; appearance_run никогда",
        },
        "history": {
            "birth": None, "ocid_num": None, "promoted_from": None,
            "render_receipts": g.get("appearance_fixes") or [],
            "verdict_refs": [],
            "usage": g.get("usage") or [],
            "origin_research": g.get("research"),
            "bot_doc": None, "persona_format": None,
            "orders": [],
        },
        "adult": (g.get("adult", {}).get("status") == "confirmed") if isinstance(g.get("adult"), dict) else bool(g.get("adult")),  # рендер только 18+ (guest-roster политика)
        "legacy": g,
    }


def _migrate_so(g: dict, idx: int) -> dict:
    return {
        "id": _slug(g["name"]),
        "name": g["name"],
        "aliases": [],
        "kind": "SO_GUEST",
        "status": "active",
        "origin": {"franchise": None, "tarot": None, "element": None,
                   "zodiac": None, "note": g.get("origin")},
        "appearance": {
            "hair": None, "eyes": None, "skin": None, "build": None, "kin_race": None,
            "signature_marks": [],
            "locks": [],
            "wardrobe": None, "wardrobe_policy": None, "allowed_variations": [],
            "appearance_run": None,
            "canon_run": g.get("canon_run"),  # verbatim первыми ~10 токенами POS
        },
        "persona": None,
        "relations": [],
        "usage": {
            "pos_policy": "descriptors_only",
            "zero_appearance": False,
            "modes_allowed": [],
            "forbidden": [],
            "mandatory_elements": [],
            "notes": "имя НИКОГДА в POS; canon_run verbatim; заказы SO — по SO-дорожке",
        },
        "history": {
            "birth": None, "ocid_num": None, "promoted_from": None,
            "render_receipts": [], "verdict_refs": [],
            "usage": [], "origin_research": g.get("notes"),
            "bot_doc": None, "persona_format": None,
            "orders": g.get("orders") or [],
        },
        "adult": None,
        "legacy": g,
    }


def _migrate_candidate(c: dict) -> dict:
    return {
        "id": f"cand-{c['batch'].lower()}-{c['slot'].lower()}",
        "name": f"{c['batch']} {c['slot']} candidate",
        "aliases": [],
        "kind": "CANDIDATE",
        "status": c.get("status") or "pending",
        "origin": {"franchise": None, "tarot": None, "element": None,
                   "zodiac": None, "note": c.get("note")},
        "appearance": {
            "hair": None, "eyes": None, "skin": None,
            "build": c.get("bodytype"), "kin_race": c.get("race"),
            "signature_marks": [c["marks"]] if c.get("marks") and c["marks"] != "—" else [],
            "locks": [], "wardrobe": None, "wardrobe_policy": None,
            "allowed_variations": [], "appearance_run": None, "canon_run": None,
        },
        "persona": None,
        "relations": [],
        "usage": {
            "pos_policy": "canon_tags",
            "zero_appearance": False,
            "modes_allowed": [], "forbidden": [],
            "mandatory_elements": [],
            "notes": "кандидат EXP-полки; промоция в OC — только вердикт автора",
        },
        "history": {
            "birth": f"batch {c.get('batch')} slot {c.get('slot')}",
            "ocid_num": None,
            "promoted_from": None,
            "render_receipts": [], "verdict_refs": [],
            "usage": [], "origin_research": c.get("gimmick"),
            "bot_doc": None, "persona_format": None,
            "orders": [],
        },
        "adult": None,
        "legacy": c,
    }


def _bot_format(name_dir: str) -> str:
    """Формат персоны бота по директории (II-06 §1.5/1.5-bis)."""
    if "B-02" in name_dir:
        return "archive"
    if name_dir.split("-")[1] in {"08", "09", "10"}:
        return "v4"
    if "B-11" in name_dir:
        return "concept"
    if name_dir.split("-")[1] in {"06", "07"}:
        return "v3"
    return "v2"


def _migrate_bot(bots_dir: Path) -> list[dict]:
    out = []
    # активные: bots/ (B-01, B-03…B-11); архив: _archive/B-02-rook (номер зарезервирован, II-06 §1.5)
    dirs = sorted(bots_dir.iterdir()) + [bots_dir.parent / "_archive" / "B-02-rook"]
    for d in dirs:
        if not d.is_dir():
            continue
        m = re.match(r"B-(\d+)-([a-z-]+)", d.name)
        if not m:
            continue
        num, slug = m.group(1), m.group(2)
        doc = d / "BOT-DOC.md"
        fmt = _bot_format(d.name)
        archived = "_archive" in d.parts
        # B-10/B-11 — OC-ссылка (внешность из ядра, II-04 D)
        oc_ref = "ana" if num == "10" else ("doe" if num == "11" else None)
        out.append({
            "id": f"b{int(num):02d}",
            "name": slug.replace("-", " ").title(),
            "aliases": [f"B-{num}"],
            "kind": "BOT",
            "status": "archive" if archived else "active",
            "origin": {"franchise": None, "tarot": None, "element": None,
                       "zodiac": None, "note": "продукт FORGE; bot-слои — собственность FORGE"},
            "appearance": {
                "hair": None, "eyes": None, "skin": None, "build": None,
                "kin_race": None, "signature_marks": [], "locks": [],
                "wardrobe": None, "wardrobe_policy": None, "allowed_variations": [],
                "appearance_run": None, "canon_run": None,
            },
            "persona": None,  # миграция формата — по волнам II-06 §1.5-bis; доказательство: b01 (bots.py)
            "relations": [],
            "usage": {
                "pos_policy": "bot_reference",
                "zero_appearance": False,
                "modes_allowed": [], "forbidden": [],
                "mandatory_elements": [],
                "notes": "chat_card-проекция; внешность — из ядра для B-10/B-11 (oc_ref)",
            },
            "history": {
                "birth": None, "ocid_num": None, "promoted_from": None,
                "render_receipts": [], "verdict_refs": [],
                "usage": [], "origin_research": None,
                "bot_doc": str(doc.relative_to(ROOT)),
                "persona_format": fmt,
                "orders": [],
            },
            "adult": None,
            "legacy": {"dir": d.name, "bot_doc": str(doc.relative_to(ROOT)),
                       "oc_ref": oc_ref, "persona_format": fmt},
        })
    return out


def _author_facts_in_core() -> list[str]:
    """Непустые авторские факты ТЕКУЩЕГО ядра (relations/verdict_refs).

    F4 (аудит 2026-12-08): миграция строит записи из legacy-реестров
    (relations: [], verdict_refs: []) — без гарда повторный запуск молча
    стёр бы то, что автор подтвердил после первой миграции (II-06 §1.7:
    данные канона — только по подтверждению автора; правило миграции №1
    того же файла — «данные канона неприкосновенны»)."""
    if not CORE_FILE.exists():
        return []
    cur = json.loads(CORE_FILE.read_text(encoding="utf-8"))
    facts = []
    for c in cur.get("characters") or []:
        rel = len(c.get("relations") or [])
        vr = len((c.get("history") or {}).get("verdict_refs") or [])
        if rel or vr:
            facts.append(f"{c['id']} ({c['kind']}): relations={rel}, verdict_refs={vr}")
    return facts


def migrate(dry_run: bool = False, force: bool = False) -> dict:
    """Дри-ран/запись миграции. Возвращает отчёт (дифф-счётчики, II-06 §4.1).

    Гард авторских фактов (F4): запись поверх ядра с непустыми
    relations/verdict_refs отказывает без force=True — повторная миграция
    строит записи из реестров и обнулила бы авторские решения (dry_run
    не пишет и не отказывает)."""
    oc = _read("specs/oc-canon.json")
    guests = _read("specs/guest-roster.json")["guests"]
    so = _read("specs/special-roster.json")["guests"]
    cand = _read("specs/oc-candidates.json")["candidates"]

    records: list[dict] = []
    for name, rec in oc["ocs"].items():
        records.append(_migrate_oc(rec, name))
    for name, rec in oc.get("inactive_reserve", {}).items():
        if isinstance(rec, dict):
            r = _migrate_oc({"name": name, **rec}, name)
            r["status"] = "reserve"
            records.append(r)
    for i, g in enumerate(guests):
        records.append(_migrate_guest(g, i))
    for i, g in enumerate(so):
        records.append(_migrate_so(g, i))
    for c in cand:
        records.append(_migrate_candidate(c))
    records.extend(_migrate_bot(LEGACY / "bot-forge" / "bots"))

    counts = {k: sum(1 for r in records if r["kind"] == k) for k in KINDS}
    report = {
        "total": len(records),
        "counts": counts,
        "expected": {"OC": 34, "FRANCHISE_GUEST": 11, "SO_GUEST": 7,
                     "CANDIDATE": 50, "BOT": 11},
        "named_t5_41_candidates_included": False,  # закон Q77: только по вердикту автора
        "relations_filled": 0,
        "lost_fields": [],
        "projections": "см. characters.projections.json",
    }
    mismatches = {k: (counts[k], report["expected"][k])
                  for k in report["expected"] if counts[k] != report["expected"][k]}
    report["count_mismatch"] = mismatches

    if not dry_run:
        facts = _author_facts_in_core()
        if facts and not force:
            raise RuntimeError(
                "миграция перезаписала бы авторские факты ядра (II-06 §1.7: "
                "relations/verdict_refs — только по подтверждению автора): "
                + "; ".join(facts[:8])
                + (f" … ещё {len(facts) - 8}" if len(facts) > 8 else "")
                + ". Запись возможна только с force=True (CLI: t5.py migrate "
                  "--force) после осознанного решения автора.")
        data = {
            "version": "1.0.0",
            "born": "2026-12-06, THREAD5.1 V2 Beta (EXECUTION MODE)",
            "source": {
                "oc-canon": "thread5/specs/oc-canon.json",
                "guest-roster": "thread5/specs/guest-roster.json",
                "special-roster": "thread5/specs/special-roster.json",
                "oc-candidates": "thread5/specs/oc-candidates.json",
                "bot-forge": "thread5/bot-forge/bots/",
            },
            "characters": records,
        }
        CORE_FILE.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8", newline="\n")
        project()
    return report


# ------------------------------------------------------------- валидация

def validate() -> list[str]:
    """Проверки ядра (II-06 §4.2): уникальность id/ocid, kind-политики, ссылки."""
    errors = []
    data = json.loads(CORE_FILE.read_text(encoding="utf-8"))
    chars = data["characters"]
    ids = [c["id"] for c in chars]
    if len(ids) != len(set(ids)):
        dupes = {i for i in ids if ids.count(i) > 1}
        errors.append(f"дубли id: {sorted(dupes)}")
    ocids = [c["history"].get("ocid_num") for c in chars
             if c["kind"] == "OC" and c["history"].get("ocid_num") is not None]
    if len(ocids) != len(set(ocids)):
        errors.append("дубли ocid_num")
    id_set = set(ids)
    for c in chars:
        kind = c["kind"]
        # kind-политики
        if kind == "FRANCHISE_GUEST" and not c["usage"]["zero_appearance"]:
            errors.append(f"{c['id']}: гость без zero_appearance")
        if kind == "FRANCHISE_GUEST" and not c["appearance"]["appearance_run"]:
            errors.append(f"{c['id']}: гость без реестрового appearance_run")
        if kind == "SO_GUEST" and not c["appearance"]["canon_run"]:
            errors.append(f"{c['id']}: SO без canon_run")
        if kind == "BOT" and not c["history"]["bot_doc"]:
            errors.append(f"{c['id']}: бот без BOT-DOC ссылки")
        # связи ссылаются на существующие id
        for rel in c.get("relations", []):
            if rel["target_id"] not in id_set:
                errors.append(f"{c['id']}: связь на несуществующий {rel['target_id']}")
            if rel["confirmed"] != "author":
                errors.append(f"{c['id']}: неподтверждённая связь в ядре (запрещено)")
        # взрослость гостей — рендер только 18+
        if kind == "FRANCHISE_GUEST" and c.get("adult") is False:
            errors.append(f"{c['id']}: гость младше 18 — рендер запрещён")
    return errors


# ------------------------------------------------------------- проекции

def _render_tags(c: dict) -> list[str]:
    """Проекция Render: POS-фрагмент внешности (по kind-политике)."""
    kind = c["kind"]
    a = c["appearance"]
    if kind == "FRANCHISE_GUEST":
        return []  # имя-тег только; appearance_run НИКОГДА (zeroAppearance)
    if kind == "SO_GUEST":
        return [a["canon_run"]] if a.get("canon_run") else []
    if kind == "BOT":
        return []  # внешность через oc_ref (b10/b11) или BOT-DOC (остальные)
    tags = []
    for f in (a.get("hair"), a.get("eyes"), a.get("skin"), a.get("build"), a.get("kin_race")):
        if f and f != "—":   # «—» — пустой маркер легаси-реестров, не тег
            tags.append(f)
    # строка здесь — ОДИН тег, не буквы (инцидент Miyu)
    tags.extend(_as_list(a.get("signature_marks")))
    return tags


def _ui_card(c: dict) -> dict:
    one = ""
    if c["kind"] == "OC":
        m = _as_list(c["appearance"].get("signature_marks"))
        one = m[0] if m else (c["appearance"].get("hair") or "")
    elif c["kind"] == "CANDIDATE":
        one = c["legacy"].get("gimmick") or ""
    elif c["kind"] == "BOT":
        one = f"BOT-DOC {c['history'].get('bot_doc')}"
    return {
        "id": c["id"], "name": c["name"], "kind": c["kind"], "status": c["status"],
        "one_line": one[:160],
    }


def _essential_locks(cid: str) -> dict | None:
    """Проекция essential locks (Character Fidelity, post-flight T5-42):
    обязательные признаки — отдельные POS-юниты + персонажеский NEG.
    render_tags (legacy-проекция) не меняется."""
    lk = appearance_locks(cid)
    if not lk:
        return None
    return {
        "pos_units": locked_pos_units(cid),
        "neg_guards": character_neg_guards(cid),
        "no_pos_words": no_pos_words(cid),
        "adult_markers": list(lk.get("adult_markers") or []),
        "critical_lock": lk.get("critical_lock"),
        "identity_note": lk.get("identity_note"),
    }


def project() -> dict:
    """Генерация DERIVED-проекций characters.projections.json (равенство тестом)."""
    data = json.loads(CORE_FILE.read_text(encoding="utf-8"))
    out = {}
    for c in data["characters"]:
        out[c["id"]] = {
            "render_tags": _render_tags(c),
            "chat_card": c.get("persona") if c["kind"] == "BOT" else None,
            "story_card": {"relations": c.get("relations", [])},
            "ui_card": _ui_card(c),
            "essential_locks": _essential_locks(c["id"]),
        }
    PROJ_FILE.write_text(
        json.dumps({"version": data["version"], "projections": out},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")
    return out


def load_core() -> dict:
    data = json.loads(CORE_FILE.read_text(encoding="utf-8"))
    return {c["id"]: c for c in data["characters"]}


def by_kind(kind: str) -> list[dict]:
    return [c for c in load_core().values() if c["kind"] == kind]
