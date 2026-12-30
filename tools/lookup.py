#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/lookup.py — выбор данных для промпта FLASH (бриф REFINE §2.3–2.5).

Тонкая точка входа: палитра/поза/карта камеры/носитель по id, поиск по имени,
случайная выборка без повтора сессии. Печатает РИСУЕМЫЕ фрагменты, которые
копируются в POS (sd_fragment палитры, sd позы, pattern карты, carrier-фразу).

Примеры:
  python3 tools/lookup.py palette P52_MEIJI_DUSK
  python3 tools/lookup.py pose PL248
  python3 tools/lookup.py camera Y14
  python3 tools/lookup.py carrier CR-W02
  python3 tools/lookup.py species R17               # карточка вида по коду
  python3 tools/lookup.py species jellyfish          # …или по имени
  python3 tools/lookup.py species list               # 69 доступных (active+gold)
  python3 tools/lookup.py species list all           # весь фонд со статусами
  python3 tools/lookup.py search species fox         # поиск по реестру видов
  python3 tools/lookup.py oc noxx                    # канон расы персонажа
  python3 tools/lookup.py species-summary batches/FLASH-B02.md
  python3 tools/lookup.py facelock core              # FaceLock Core: юниты + гарды
  python3 tools/lookup.py facelock list              # Core + профили + акценты
  python3 tools/lookup.py facelock sharp             # карточка профиля
  python3 tools/lookup.py facelock tsurime           # карточка акцента
  python3 tools/lookup.py facelock-summary batches/FLASH-BXX.md  # сводка face-слоя
  python3 tools/lookup.py search facelock tareme     # поиск по акцентам/профилям
  python3 tools/lookup.py search palettes noire      # поиск по id/имени/настроению
  python3 tools/lookup.py search poses arch
  python3 tools/lookup.py random palette             # случайная (без повтора)
  python3 tools/lookup.py compatible PL248            # камеры, совместимые с позой
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import species as sp  # noqa: E402  (соседний модуль реестра видов)
import facelock as fl  # noqa: E402  (соседний модуль FaceLock, ADDENDUM 2026-12-27)


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


PALETTES = load("specs/palettes.json")["palettes"]
POSES = load("specs/poses.json")["poses"]
CAMERA = load("specs/camera.json")
CARDS = CAMERA["y_cards"]["cards"]
CARRIERS = load("specs/carriers.json")["classes"]

CAM_TO_A = {
    "CAM01_eye_level": "A01", "CAM02_three_quarter": "A03", "CAM04_from_below": "A02",
    "CAM05_from_above": "A04", "CAM06_profile": "A05", "CAM07_back": "A06",
    "CAM08_low": "A02", "CAM09_high": "A04", "CAM10_cowboy": "—", "CAM11_close": "—",
}


def _flat(v) -> list[str]:
    """Список строк из любого представления (строка / список / вложенный
    список): защита от рукотворных записей каталога (P166 TypeError, ремонт
    Issue #3 D.7)."""
    if v is None:
        return []
    if isinstance(v, str):
        return [v]
    out: list[str] = []
    for x in v:
        if isinstance(x, (list, tuple)):
            out.extend(str(i) for i in x)
        elif x:
            out.append(str(x))
    return out


def show_palette(p):
    print(f"◆ Палитра {p['id']} — {p.get('name')}")
    print(f"  dominant : {', '.join(_flat(p.get('dominant')))}")
    if p.get("secondary"):
        print(f"  secondary: {', '.join(_flat(p['secondary']))}")
    print(f"  accent   : {', '.join(_flat(p.get('accent1')))}"
          f"{'+ ' + ', '.join(_flat(p.get('accent2'))) if p.get('accent2') else ''}")
    print(f"  shadow   : {p.get('shadow')} · свет: {p.get('light_type')}")
    if p.get("forbidden"):
        print(f"  forbidden: {', '.join(_flat(p['forbidden']))}  (→ NEG anti-wash)")
    print(f"  mood     : {p.get('mood')}")
    print(f"  В POS (sd_fragment): {p.get('sd_fragment')}")
    print(f"  источник: {p.get('source')}")


def show_pose(p):
    print(f"◆ Поза {p['id']} — {p.get('name')}")
    print(f"  В POS (sd): {p.get('sd')}")
    print(f"  категория: {p.get('category')} · риск: {p.get('risk')} · семья: {p.get('family')}")
    print(f"  use: {p.get('use')} · коридор: {p.get('corridor')} · rating_trust: {p.get('rating_trust')}")
    if p.get("preferred_cams"):
        print(f"  preferred_cams: {', '.join(p['preferred_cams'])}")
    if p.get("combo"):
        print(f"  combo: {p['combo']}")
    if p.get("card"):
        print(f"  card: {p['card']}")
    if p.get("pick"):
        print(f"  ★ авторский пик (pick)")


def show_card(c):
    print(f"◆ Y-карта {c['id']} ({c.get('era')}) · коридор {c.get('corridor')}")
    print(f"  pattern (в POS): {c.get('pattern')}")
    if c.get("built_from"):
        print(f"  built_from: {c.get('built_from')}")
    print(f"  trust: {str(c.get('trust'))[:160]}")
    if c.get("verdict"):
        print(f"  verdict: {str(c.get('verdict'))[:200]}")


def flat_carriers():
    for cls, items in CARRIERS.items():
        for it in items:
            yield cls, it


def show_carrier(cls, c):
    print(f"◆ Носитель {c.get('id')} · класс {cls}")
    print(f"  name: {c.get('name')}")
    print(f"  В POS (carrier): {c.get('carrier')}")
    if c.get("note"):
        print(f"  note: {c.get('note')}")
    if c.get("deg"):
        print(f"  deg: {c.get('deg')} · sheer_family: {c.get('sheer_family')}")


STATUS_MARK = {"active": "", "gold": " ★gold", "banned": " ✕BAN (никогда)",
               "quarantine": " ⌛карантин (только приказ автора)"}


def show_species(r):
    """Карточка вида + план проводки в POS (анатомия/clarifier/гарды/хуки)."""
    mark = STATUS_MARK.get(r.get("status"), "")
    print(f"◆ Вид {r['id']} — {r.get('name')}{mark}")
    feats = r.get("features") or []
    if feats:
        print(f"  признаки : {'; '.join(feats)}")
    if r.get("skin_type"):
        print(f"  skin     : {r['skin_type']}")
    if r.get("gimmick"):
        print(f"  gimmick  : {r['gimmick']}")
    if r.get("note"):
        print(f"  note     : {r['note']}")
    b = sp.slot_species_bundle(r["id"])
    if b is None:
        print("  проводка : ЗАПРЕЩЕНА (banned/quarantine — пакет не выдаётся)")
        return
    print("  ── план проводки в слот (§3.5 FLASH-PRIMER) ──")
    if b.get("anchor"):
        print(f"  якорь вида (identity-зона, обязателен, в лимит ≤4 анатомии не входит): {b['anchor']}")
    print("  анатомия (≤4, identity/body-зона, не wardrobe):")
    for t in b["tags"]:
        print(f"    + {t}")
    if b["clarifier"]:
        print(f"  clarifier (identity-зона): {b['clarifier']}")
    if b["neg_guards"]:
        print(f"  NEG-гарды (граница «human face» из clarifier): {', '.join(b['neg_guards'])}")
    if b["wardrobe_hook"]:
        print(f"  wardrobe_hook (подсказка композиции одежды, не тег): {b['wardrobe_hook']}")
    if b["light_hook"]:
        print(f"  light_hook (свет/атмосфера): {b['light_hook']}")


def show_oc(cid):
    c = sp._chars().get(cid)
    if not c:
        hits = [x for x in sp._chars().values()
                if x.get("name", "").strip().lower() == cid.strip().lower()]
        if not hits:
            print(f"нет персонажа «{cid}» в data/characters.json (113)")
            return 1
        c = hits[0]
    cs = sp.character_species(c["id"])
    print(f"◆ Персонаж {c['id']} — {c.get('name')} ({c.get('kind')}, {c.get('status')})")
    if cs is None:
        raw = (c.get("appearance") or {}).get("kin_race")
        if raw:
            print(f"  kin_race : «{raw[:100]}» → human/без вида (штатно, канон не трогается)")
        else:
            print("  kin_race : null → human/без вида (штатный случай)")
    else:
        print(f"  вид      : {cs['id']} {cs['race']['name']} [{cs['race']['status']}]")
        print(f"  канон    : {cs['raw']}")
        print("  правило  : канон OC — источник истины; плановая раса слота канон не подменяет (конфликт → решение автора)")
    return 0


def species_summary(path_arg):
    p = Path(path_arg)
    if not p.is_absolute():
        p = ROOT / p
    if not p.is_file():
        print(f"нет файла {path_arg}")
        return 1
    text = p.read_text(encoding="utf-8")
    s = sp.batch_scan(text)
    print(f"◆ Сводка Species — {p.name} (информационная, не гейт)")
    print(f"  слотов с видом : {s['slots_with_species']} из {s['total_slots']}")
    print(f"  разных видов   : {s['distinct_species']}")
    print(f"  human/plain    : {s['human_or_plain_slots']}")
    for rid, n in s["species_counts"].items():
        r = sp.get(rid)
        print(f"    {rid} {r['name'] if r else '?'} × {n}")
    for sinfo in s["slots"]:
        if sinfo["token"]:
            print(f"    {sinfo['id']}: {sinfo['token']}")
    if s["issues"]:
        print("  вопросы:")
        for i in s["issues"]:
            print(f"    ! {i}")
    return 0


def show_facelock(code):
    """Карточка FaceLock: Core / профиль / акцент + план проводки."""
    if code == fl.LITE_CODE:
        lt = fl.lite()
        print(f"◆ FaceLock Lite — режим по умолчанию (FACE:{fl.LITE_CODE})  [default_mode={fl.default_mode()} — рекомендация планированию, НЕ автоприменение: слой включается только явным FACE-токеном]")
        print(f"  шаблон  : {lt.get('template')}")
        print("  POS-юниты (identity-зона): " + ", ".join(fl.lite_pos_units()))
        print("  NEG-гарды (после вечных флооров): " + ", ".join(fl.lite_neg_units()))
        print(f"  акценты : кап {fl.lite_accent_cap()} (полный реестр профилей/акцентов — только по явному FACE:core/profil)")
        print("  почему  : " + (lt.get("why_back") or "")[:200])
        print("  закон   : " + (lt.get("law") or "")[:200])
        print("  NEG-примечание: " + (lt.get("neg_note") or "")[:200])
        print("  статус  : " + str(lt.get("status")))
        return
    d = fl._load()
    if code == "core":
        c = fl.core()
        print(f"◆ FaceLock {c.get('name')} (FACE:core)")
        print(f"  назначение: {c.get('purpose')}")
        print("  POS-юниты (identity-зона, §2 п.4):")
        for u in c.get("pos_units") or []:
            print(f"    + {u['tag']}  [{u.get('status')}] — {(u.get('note') or '')[:90]}")
        for u in c.get("pos_units_optional") or []:
            print(f"    ± {u['tag']}  [{u.get('status')}] (кандидат, решает контрольная серия) — {(u.get('note') or '')[:80]}")
        print("  NEG-гарды (после вечных флооров):")
        for u in c.get("neg_units") or []:
            print(f"    - {u['tag']}  [{u.get('status')}] — {(u.get('note') or '')[:90]}")
        for u in c.get("neg_excluded") or []:
            print(f"    ✕ {u['tag']} — {(u.get('note') or '')[:90]}")
        print("  анти-клон закон: формы-фиксаторы (small nose/mouth) — только профили/акценты по выбору слота")
        return
    p = fl.get_profile(code)
    if p:
        print(f"◆ Face Profile {p['code']} — {p.get('name')} (FACE:{p['code']})  [{p.get('status')}]")
        print(f"  направление: {p.get('direction')}")
        print("  POS-юниты (identity-зона): " + ", ".join(p.get("pos_units") or []))
        if p.get("neg_units"):
            print("  NEG (анти-противоположность, hypothesis): " + ", ".join(p.get("neg_units") or []))
        print("  совместимые акценты: " + ", ".join(p.get("compatible_accents") or []) or "—")
        if p.get("forbidden_tags"):
            print(f"  запрещено: {', '.join(p['forbidden_tags'])} — {p.get('forbidden_reason', '')[:100]}")
        print("  статус: " + ("подтверждён рендерами" if p.get("status") == "proven" else "гипотеза до контрольной серии (docs/FACELOCK-CONTROL.md)"))
        return
    a = fl.get_accent(code)
    if a:
        print(f"◆ Feature Accent {a['id']} (канонический тег: {a.get('canonical')})")
        print(f"  группа   : {a.get('group')}")
        print(f"  эффект   : {a.get('effect')}")
        if a.get("aliases"):
            print(f"  алиасы   : {', '.join(a['aliases'])}")
        else:
            print(f"  алиасы   : — {(a.get('aliases_note') or '')[:80]}")
        print(f"  ожидание : {a.get('expected')}")
        print(f"  статус   : {a.get('status')}")
        return
    print(f"нет профиля/акцента «{code}» (core, {', '.join(x['code'] for x in fl.profiles())}; акценты: facelock list)")


def facelock_summary(path_arg):
    p = Path(path_arg)
    if not p.is_absolute():
        p = ROOT / p
    if not p.is_file():
        print(f"нет файла {path_arg}")
        return 1
    text = p.read_text(encoding="utf-8")
    s = fl.batch_scan(text)
    print(f"◆ Сводка FaceLock — {p.name} (информационная, не гейт)")
    print(f"  слотов с FACE : {s['slots_with_face']} из {s['total_slots']} (off: {s['slots_face_off']})")
    print(f"  без face-слоя : {s['slots_no_face']} (штатный случай, канон/идентичность управляют)")
    print(f"  профили       : {s['profile_counts'] or '—'}")
    print(f"  акценты       : {s['accent_counts'] or '—'}")
    for sinfo in s["slots"]:
        if sinfo["token"]:
            print(f"    {sinfo['id']}: {sinfo['token']}")
    if s["issues"]:
        print("  вопросы:")
        for i in s["issues"]:
            print(f"    ! {i}")
    return 0


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, arg = argv[0].lower(), (argv[1] if len(argv) > 1 else "")

    if cmd in ("palette", "палитра"):
        p = next((x for x in PALETTES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет палитры «{arg}» ({len(PALETTES)} всего; поиск: search palettes …") or 1
        show_palette(p)
    elif cmd in ("pose", "поза"):
        p = next((x for x in POSES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет позы «{arg}» (586 всего)") or 1
        show_pose(p)
    elif cmd in ("camera", "камера", "y"):
        c = next((x for x in CARDS if x["id"].lower() == arg.lower()), None)
        if not c:
            return print(f"нет Y-карты «{arg}» (617 всего)") or 1
        show_card(c)
    elif cmd in ("carrier", "носитель"):
        hit = next(((cls, it) for cls, it in flat_carriers() if it.get("id", "").lower() == arg.lower()), None)
        if not hit:
            return print(f"нет носителя «{arg}»") or 1
        show_carrier(*hit)
    elif cmd in ("species", "вид"):
        if not arg:
            return print(__doc__) or 2
        if arg.lower() == "list":
            scope = (argv[2] if len(argv) > 2 else "").lower()
            pool = sp.races() if scope == "all" else sp.plannable()
            label = "весь фонд" if scope == "all" else "доступные планированию (active+gold)"
            print(f"виды ({len(pool)} {label}; полный фонд — species list all):")
            for r in pool:
                mark = STATUS_MARK.get(r.get("status"), "")
                print(f"  {r['id']:<7} {r.get('name')}{mark}")
            return 0
        r = next((x for x in sp.races() if x["id"].lower() == arg.lower()), None) or sp.by_name(arg)
        if not r:
            return print(f"нет вида «{arg}» (74 записи; поиск: search species …, список: species list)") or 1
        show_species(r)
    elif cmd == "oc":
        if not arg:
            return print("oc <id|имя> — канон расы персонажа (data/characters.json)") or 2
        return show_oc(arg)
    elif cmd == "species-summary":
        if not arg:
            return print("species-summary <batches/FLASH-BXX.md> — сводка видов по батчу (информационная)") or 2
        return species_summary(arg)
    elif cmd == "facelock":
        if not arg:
            return print(__doc__) or 2
        if arg.lower() == "list":
            d = fl._load()
            print(f"FaceLock Lite (FACE:{fl.LITE_CODE}) — РЕЖИМ ПО УМОЛЧАНИЮ для стандартных FLASH-промптов")
            print("  POS: " + ", ".join(fl.lite_pos_units()) + " | NEG: " + ", ".join(fl.lite_neg_units()))
            print(f"  кап акцентов: {fl.lite_accent_cap()} → FACE:lite, FACE:lite+jitome")
            print("FaceLock Core (FACE:core) — базовая защита анимешного лица, форму не навязывает")
            print("  POS: " + ", ".join(fl.core_pos_units()) + " | NEG: " + ", ".join(fl.core_neg_units()))
            print("профили (FACE:<code>):")
            for p in fl.profiles():
                print(f"  {p['code']:<9} {p.get('name')}  [{p.get('status')}] — {(p.get('direction') or '')[:70]}")
            print(f"акценты (после +, ≤{d.get('accent_cap')}):")
            for a in fl.accents():
                print(f"  {a['id']:<18} {a.get('canonical')}  [{a.get('status')}]")
            return 0
        show_facelock(arg.lower())
        return 0
    elif cmd == "facelock-summary":
        if not arg:
            return print("facelock-summary <batches/FLASH-BXX.md> — сводка face-слоя по батчу (информационная)") or 2
        return facelock_summary(arg)
    elif cmd == "search":
        if len(argv) < 3:
            return print("search <где: palettes|poses|carriers|camera|species> <подстрока>") or 1
        where, q = argv[1].lower(), argv[2].lower()
        if where == "species":
            hits = [r for r in sp.races() if q in json.dumps(r, ensure_ascii=False).lower()][:20]
            print(f"виды (74): {len(hits)} совпадений")
            for r in hits:
                mark = STATUS_MARK.get(r.get("status"), "")
                print(f"  {r['id']:<7} {r.get('name')}{mark} — {(r.get('gimmick') or '')[:70]}")
        elif where in ("facelock", "face"):
            hits = [a for a in fl.accents() if q in json.dumps(a, ensure_ascii=False).lower()][:20]
            hits += [p for p in fl.profiles() if q in json.dumps(p, ensure_ascii=False).lower()][:10]
            print(f"facelock (профили+акценты): {len(hits)} совпадений")
            for x in hits:
                kind = "profile" if "code" in x else "accent"
                name = x.get("code") or x.get("id")
                print(f"  [{kind}] {name:<16} {(x.get('name') or x.get('canonical'))} — {(x.get('direction') or x.get('effect') or '')[:70]}")
        elif where.startswith("pal"):
            hits = [p for p in PALETTES if q in json.dumps(p, ensure_ascii=False).lower()][:20]
            print(f"палитры ({len(PALETTES)}): {len(hits)} совпадений")
            for p in hits:
                print(f"  {p['id']:<24} {p.get('name')} — {p.get('mood')}")
        elif where.startswith("pose"):
            hits = [p for p in POSES if q in json.dumps(p, ensure_ascii=False).lower()][:20]
            print(f"позы (586): {len(hits)} совпадений")
            for p in hits:
                print(f"  {p['id']:<8} {p.get('name')} [{p.get('category')}/{p.get('risk')}/{p.get('corridor')}]")
        elif where.startswith("cam"):
            hits = [c for c in CARDS if q in json.dumps(c, ensure_ascii=False).lower()][:20]
            print(f"Y-карты (617): {len(hits)} совпадений")
            for c in hits:
                print(f"  {c['id']:<6} {str(c.get('pattern'))[:90]}")
        elif where.startswith("car"):
            hits = [(cls, it) for cls, it in flat_carriers() if q in json.dumps(it, ensure_ascii=False).lower()][:20]
            print(f"носители (462): {len(hits)} совпадений")
            for cls, it in hits:
                print(f"  {it.get('id'):<10} [{cls}] {it.get('name')}")
        else:
            print("где: palettes | poses | carriers | camera")
            return 1
    elif cmd == "random":
        if arg.startswith("pal"):
            p = random.choice(PALETTES)
            show_palette(p)
        elif arg.startswith("pose"):
            p = random.choice(POSES)
            show_pose(p)
        elif arg.startswith("cam"):
            c = random.choice(CARDS)
            show_card(c)
        else:
            print("random palette|pose|camera")
            return 1
    elif cmd == "compatible":
        p = next((x for x in POSES if x["id"].lower() == arg.lower()), None)
        if not p:
            return print(f"нет позы «{arg}»") or 1
        show_pose(p)
        print("\n  совместимые камеры (preferred_cams → сетка A):")
        for cam in p.get("preferred_cams") or []:
            a = CAM_TO_A.get(cam, "?")
            print(f"    {cam} → {a}")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except BrokenPipeError:
        # вывод в закрытый пайп (… | head) — не ошибка поиска
        sys.exit(0)
