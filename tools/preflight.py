#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/preflight.py — THREAD5.1 FLASH: лёгкий префлайт (не CORE-валидатор).

Бриф §6: небольшой полезный preflight, НЕ новая тяжёлая система:
  1. целостность структуры батча (заголовок, слоты, POS/NEG на месте);
  2. количество слотов (грамматика 3 OC + 21 MAIN + 9 EXP = 33);
  3. наличие POS/NEG у каждого слота (не пустые);
  4. уникальность идентификаторов P##;
  5. ссылки на существующие каноны (имя OC в specs/oc-canon.json);
  6. базовая проверка файлов (маркер, specs, лаборатория, reference);
  7. UI smoke (опционально: T5_UI_SMOKE=1 — прилавок уже поднят).

Только stdlib. Творческое качество (композиция, вкус, попадание в рейтинг)
префлайтом НЕ проверяется — это работа автора.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import species as species_registry  # noqa: E402  (соседний модуль реестра видов)
import facelock as facelock_registry  # noqa: E402  (FaceLock ADDENDUM 2026-12-27)

FAILS: list[str] = []
WARNS: list[str] = []
OKS: list[str] = []

SLOT_RE = re.compile(r"^(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*[^()]*$", re.M)
META_SPLIT = "·"
RATINGS = {"SFW", "PG-13", "R", "R+", "X", "XXX"}
GENRES = {"OC", "NICHE", "VOLT", "EXQUISITE", "EXP"}


def slot_number(pid: str) -> int:
    """P01 -> 1 · F01-07 -> 7 (FLASH-режим FLASH-B01, 2026-12-25)"""
    return int(pid[1:]) if pid.startswith("P") else int(pid.split("-")[1])

REF_SHAS = {
    "T5-59": "728835279f4b1db14f12eae50253f1e15719e5ed",
    "T5-60": "28899c1540acf59ae029eefc274d49cbb746c569",
}
REF_FILES = {
    "T5-59": "reference/T5-59-PAPER-PLANES.md",
    "T5-60": "reference/T5-60-WILD-CARD.md",
}
CORE_SPECS = [
    "specs/camera.json",
    "specs/oc-canon.json",
    "specs/forge-bridge.json",
    "specs/carriers.json",
    "specs/raw-plus.json",
]
LAB_FILES = ["rplus-calibration/techniques.json", "rplus-calibration/sources.json", "rplus-calibration/relationships.json"]


def ok(msg: str) -> None:
    OKS.append(msg)


def fail(msg: str) -> None:
    FAILS.append(msg)


def warn(msg: str) -> None:
    WARNS.append(msg)


def check_files() -> None:
    marker = ROOT / "FLASH-STATE.json"
    if not marker.is_file():
        fail("нет FLASH-STATE.json — рабочая зона FLASH не распознана")
        return
    try:
        state = json.loads(marker.read_text(encoding="utf-8"))
        ok(f"FLASH-STATE.json: {state.get('project')} {state.get('version')}, ветка {state.get('active_branch')}")
        listed = state.get("counter_batches") or []
        for slug in listed:
            if not (ROOT / "batches" / f"{slug}.md").is_file():
                fail(f"counter_batches: нет batches/{slug}.md")
    except Exception as exc:  # noqa: BLE001
        fail(f"FLASH-STATE.json не парсится: {exc}")
        return
    for rel in CORE_SPECS + LAB_FILES:
        if (ROOT / rel).is_file():
            ok(f"файл: {rel}")
        else:
            fail(f"нет файла {rel}")
    # Species RESTORATION: инварианты реестра видов (уникальность id,
    # словарь статусов, BAN-квота 4, карантин R30 — законы фонда V1)
    sp_problems = species_registry.validate()
    if sp_problems:
        for pr in sp_problems:
            fail(f"species.json: {pr}")
    else:
        a = species_registry.audit()
        ok(f"species.json: {a['fund_total']} записей "
           f"({a['statuses']}), plannable {a['plannable']}, инварианты OK")
    # FaceLock ADDENDUM: инварианты реестра лица (без decade/retro — ADDENDUM 2,
    # без звериной морды — граница Species, анти-клон закон Core)
    fl_problems = facelock_registry.validate()
    if fl_problems:
        for pr in fl_problems:
            fail(f"facelock.json: {pr}")
    else:
        fa = facelock_registry.audit()
        ok(f"facelock.json: Core POS {len(fa['core_pos'])}+{len(fa['core_pos_optional'])}? / NEG {len(fa['core_neg'])}, "
           f"профили {len(fa['profiles'])}, акценты {fa['accents']} (кап {fa['accent_cap']}), инварианты OK")
    for slug, rel in REF_FILES.items():
        p = ROOT / rel
        if not p.is_file():
            fail(f"нет reference-оригинала {rel}")
        else:
            ok(f"reference: {rel} ({p.stat().st_size} B, SHA в manifest: {REF_SHAS[slug][:12]}…)")
    fmt = ROOT / "docs" / "REFERENCE-FORMAT.md"
    if fmt.is_file():
        text = fmt.read_text(encoding="utf-8")
        for slug, sha in REF_SHAS.items():
            if sha in text:
                ok(f"REFERENCE-FORMAT.md фиксирует SHA {slug}")
            else:
                fail(f"REFERENCE-FORMAT.md не фиксирует SHA {slug} ({sha})")
    else:
        warn("docs/REFERENCE-FORMAT.md отсутствует (Stage B не завершён)")


def collect_fields(text: str) -> tuple[dict[str, str], dict[str, str]]:
    """POS/NEG по слотам: общий извлекатель для check_batch и check_sidecar
    (та же логика, что была инлайн в check_batch)."""
    pos: dict[str, str] = {}
    neg: dict[str, str] = {}
    cur: str | None = None
    field: str | None = None
    slot_head_re = re.compile(r"^(P\d{1,3}|F\d{2}-\d{2})\s*[—–-]\s*\S")
    for line in text.splitlines():
        t = line.strip()
        m = slot_head_re.match(t)
        if m:
            cur = m.group(1)
            field = None
            continue
        fm = re.match(r"^(POS|NEG):\s*(.*)$", t)
        if fm and cur:
            field = fm.group(1).lower()
            val = {cur: fm.group(2).strip()}
            if field == "pos":
                pos.update(val)
            else:
                neg.update(val)
            continue
        if field and t:
            if field == "pos":
                pos[cur] = (pos.get(cur, "") + " " + t).strip()
            else:
                neg[cur] = (neg.get(cur, "") + " " + t).strip()
    return pos, neg


def check_sidecar(path: Path) -> None:
    """Sidecar TSUBAKI 3.5 (пересборка по прямому указанию автора, 2027-01-02):
    22 НЕЗАВИСИМЫЕ копируемые генерации P01–P22, вне грамматики 3/21/9.
    Формат: один слот = одна тема = один законченный промпт; никаких
    A/B-пар, Focus-троек и Recipe-пар; слоты НЕ маркируются жанровыми и
    рейтинговыми токенами (sidecar — не production-слоты EXP·SFW).
    Проверяем: ровно 22 слота, id уникальны и идут подряд с P01, в мете НЕТ
    жанровых/рейтинговых токенов, POS непустой, NEG — служебная строка."""
    slug = path.name[:-3]
    text = path.read_text(encoding="utf-8")
    heads = SLOT_RE.findall(text)
    if not heads:
        fail(f"{slug}: слоты не распознаны")
        return
    ids = [h[0] for h in heads]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        fail(f"{slug}: неуникальные id: {sorted(dupes)}")
    else:
        ok(f"{slug}: {len(ids)} слотов, id уникальны")
    if len(ids) != 22:
        fail(f"{slug}: слотов {len(ids)}, а требуется ровно 22 независимые генерации")
    else:
        ok(f"{slug}: ровно 22 независимые генерации")
    expected = [f"P{n:02d}" for n in range(1, len(ids) + 1)]
    if ids != expected:
        fail(f"{slug}: id не идут подряд с P01 (найдено: {', '.join(ids[:6])}…)")
    else:
        ok(f"{slug}: id идут подряд P01…P{len(ids):02d}")
    marked = []
    for h in heads:
        parts = [p.strip() for p in h[2].split(META_SPLIT) if p.strip()]
        bad = [p for p in parts if p.upper() in GENRES or p in RATINGS]
        if bad:
            marked.append(f"{h[0]} ({', '.join(bad)})")
    if marked:
        fail(f"{slug}: sidecar-слоты не маркируются как production (жанры/рейтинги в мете): {'; '.join(marked[:5])}")
    else:
        ok(f"{slug}: мета без жанровых/рейтинговых меток (sidecar не production-слоты)")
    pos, neg = collect_fields(text)
    missing_pos = [i for i in ids if not pos.get(i)]
    missing_neg = [i for i in ids if not neg.get(i)]
    if missing_pos:
        fail(f"{slug}: POS пуст у {missing_pos[:5]}")
    else:
        ok(f"{slug}: POS у всех слотов ({len(ids)})")
    if missing_neg:
        fail(f"{slug}: NEG пуст у {missing_neg[:5]}")
    else:
        ok(f"{slug}: NEG (служебная строка empty-by-protocol) у всех слотов ({len(ids)})")


def check_batch(path: Path) -> None:
    slug = path.name[:-3]
    text = path.read_text(encoding="utf-8")
    if not text.startswith("# "):
        warn(f"{slug}: нет H1-заголовка")
    if f"Batch {slug}" not in text:
        warn(f"{slug}: H1 не содержит «Batch {slug}» — парсер возьмёт slug из имени файла")
    heads = SLOT_RE.findall(text)
    if not heads:
        fail(f"{slug}: слоты не распознаны")
        return
    ids = [h[0] for h in heads]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        fail(f"{slug}: неуникальные id: {sorted(dupes)}")
    else:
        ok(f"{slug}: {len(ids)} слотов, id уникальны")
    pos, neg = collect_fields(text)

    # грамматика: 3 OC + 21 MAIN + 9 EXP = 33 (T5-батчи и FLASH-B01: расширение
    # 2026-12-25 X-блоком Грега F01-28…F01-33 — EXP теперь 9, из них 6 X)
    def band(pid: str) -> str:
        n = slot_number(pid)
        return "OC" if n <= 3 else ("MAIN" if n <= 24 else "EXP")

    counts = {"OC": 0, "MAIN": 0, "EXP": 0}
    for h in heads:
        counts[band(h[0])] += 1
    expected = {"OC": 3, "MAIN": 21, "EXP": 9}
    if counts == expected:
        ok(f"{slug}: грамматика {expected['OC']} OC + {expected['MAIN']} MAIN + {expected['EXP']} EXP")
    else:
        fail(f"{slug}: грамматика сломана — {counts} (ожидалось {expected['OC']}/{expected['MAIN']}/{expected['EXP']})")

    # ---- грамматика-2 (глава 1 аудита, FLASH-B08+): тематическая гигиена ----
    # OC 01-03: жанр OC + рейтинг R+; MAIN 04-24: жанр VOLT или NICHE у каждого
    # слота и не более двух одинаковых жанров подряд; EXP 25-33: жанр EXP.
    # Художественную самостоятельность тем примитивным поиском ключевых слов
    # НЕ проверяем (решение автора). Гейт по номеру батча: исторические полки
    # B01-B07 не ретроактивны.
    m_bnum = re.match(r"FLASH-B(\d+)", slug)
    bnum = int(m_bnum.group(1)) if m_bnum else 0
    if bnum >= 8:
        bad_layout: list[str] = []
        main_genres: list[str] = []
        for h in heads:
            pid, meta = h[0], h[2]
            parts = [p.strip() for p in meta.split(META_SPLIT) if p.strip()]
            genres = [p for p in parts if p.upper() in GENRES]
            ratings = [p for p in parts if p in RATINGS]
            b = band(pid)
            if b == "OC" and (not genres or genres[0] != "OC" or "R+" not in ratings):
                bad_layout.append(f"{pid}: OC-слот без жанра OC/R+ (жанры={genres}, рейтинги={ratings})")
            if b == "MAIN":
                if not genres or genres[0] not in ("VOLT", "NICHE"):
                    bad_layout.append(f"{pid}: MAIN-слот без VOLT/NICHE (жанры={genres})")
                else:
                    main_genres.append(genres[0])
            if b == "EXP" and (not genres or genres[0] != "EXP"):
                bad_layout.append(f"{pid}: EXP-слот без жанра EXP (жанры={genres})")
        if bad_layout:
            fail(f"{slug}: раскладка B08+ нарушена: " + "; ".join(bad_layout[:5]))
        else:
            ok(f"{slug}: раскладка B08+ (OC 01-03 R+ · MAIN VOLT/NICHE · EXP 25-33)")
        run, prev, run3 = 0, None, None
        for g in main_genres:
            run = run + 1 if g == prev else 1
            if run >= 3 and run3 is None:
                run3 = g
            prev = g
        if run3:
            fail(f"{slug}: жанры MAIN — три и более одинаковых подряд ({run3})")
        else:
            ok(f"{slug}: жанры MAIN перемешаны (серий ≥3 нет)")

    # канон OC-имён
    oc_names: set[str] = set()
    oc_path = ROOT / "specs" / "oc-canon.json"
    if oc_path.is_file():
        try:
            oc_names = set(json.loads(oc_path.read_text(encoding="utf-8"))["ocs"].keys())
        except Exception as exc:  # noqa: BLE001
            warn(f"oc-canon.json не распознан: {exc}")

    # POS/NEG по слотам (общая выдача с sidecar — collect_fields)
    for i in ids:
        if not pos.get(i):
            fail(f"{slug} {i}: POS пуст")
        if not neg.get(i):
            fail(f"{slug} {i}: NEG пуст")
    if len(pos) == len(ids) and len(neg) == len(ids) and all(pos.values()) and all(neg.values()):
        ok(f"{slug}: POS/NEG у всех слотов ({len(ids)})")

    # жанры/рейтинги/OC-канон по мете-строке
    oc_names_to_ids: dict[str, str] = {}
    chars_path = ROOT / "data" / "characters.json"
    if chars_path.is_file():
        try:
            oc_names_to_ids = {
                c.get("name", "").strip().lower(): c["id"]
                for c in json.loads(chars_path.read_text(encoding="utf-8"))["characters"]
            }
        except Exception as exc:  # noqa: BLE001
            warn(f"characters.json не распознан: {exc}")
    for h in heads:
        pid = h[0]
        parts = [p.strip() for p in h[2].split(META_SPLIT) if p.strip()]
        genres = [p for p in parts if p.upper() in GENRES]
        ratings = [p for p in parts if p in RATINGS]
        if not genres:
            warn(f"{slug} {pid}: жанр не распознан в «({h[2]})»")
        if not ratings:
            warn(f"{slug} {pid}: рейтинг не распознан в «({h[2]})»")
        if band(pid) == "OC" and oc_names:
            named = [p for p in parts if p not in RATINGS and p.upper() not in GENRES and p != "—"
                     and not species_registry.SPECIES_META_RE.match(p)]
            if named and named[0] not in oc_names:
                fail(f"{slug} {pid}: OC «{named[0]}» отсутствует в specs/oc-canon.json")

        # ---- Species RESTORATION: мета-токен вида ----
        tokens = [p for p in parts if species_registry.SPECIES_META_RE.match(p)]
        if len(tokens) > 1:
            warn(f"{slug} {pid}: больше одного видового токена {tokens} — берётся первый")
        named_oc = None
        if band(pid) == "OC":
            cand = [p for p in parts if p not in RATINGS and p.upper() not in GENRES
                    and p != "—" and not species_registry.SPECIES_META_RE.match(p)]
            if cand:
                named_oc = cand[0]
        if tokens:
            token = tokens[0]
            race_id = species_registry.token_race_id(token)
            rec = species_registry.get(race_id) if race_id else None
            if rec is None:
                fail(f"{slug} {pid}: видовой токен «{token}» — код отсутствует в реестре species.json (74)")
            else:
                if named_oc:
                    cid = oc_names_to_ids.get(named_oc.lower())
                    if cid is not None:
                        decision = species_registry.plan_race(
                            character_id=cid, species_id=race_id, slot_id=f"{slug} {pid}")
                        if decision["decision"] == "blocked":
                            fail(f"{slug} {pid}: {decision['reason']}")
                if rec["status"] not in species_registry.PLANNABLE_STATUSES:
                    fail(f"{slug} {pid}: {race_id} {rec['name']} — статус {rec['status']}, назначение запрещено (BAN-01..04 / карантин R30)")
                else:
                    name_part = token.split(None, 1)[1].strip() if len(token.split(None, 1)) > 1 else ""
                    if name_part and name_part.lower() != rec["name"].strip().lower():
                        warn(f"{slug} {pid}: имя в токене «{name_part}» ≠ реестр «{rec['name']}» ({race_id})")
        elif band(pid) == "OC" and named_oc:
            # OC без видового токена: канон расы всё равно не должен быть запрещённым
            cid = oc_names_to_ids.get(named_oc.lower())
            cs = species_registry.character_species(cid) if cid else None
            if cs is not None and cs["race"]["status"] not in species_registry.PLANNABLE_STATUSES:
                fail(f"{slug} {pid}: канон OC {named_oc} несёт {cs['id']} "
                     f"со статусом {cs['race']['status']} — запрещено (BAN-01..04 / карантин R30)")

    # ---- информационная сводка Species по батчу (не гейт) ----
    summary = species_registry.batch_summary_line(text)
    ok(f"{slug}: {summary}")

    # ---- FaceLock ADDENDUM: мета-токен лица (FACE:…) ----
    for h in heads:
        pid, meta = h[0], h[2]
        face_token = facelock_registry.resolve_token(meta)
        if not face_token:
            continue
        is_oc = band(pid) == "OC" and any(
            p not in RATINGS and p.upper() not in GENRES and p != "—"
            and not species_registry.SPECIES_META_RE.match(p)
            and not facelock_registry.FACE_META_RE.match(p)
            for p in [q.strip() for q in meta.split(META_SPLIT)]
        )
        # вид слота: clarifier «human face» → полный профиль; без clarifier → advisory
        sp_hf = None
        sp_tok = species_registry.extract_species_token(meta)
        if sp_tok:
            rid = species_registry.token_race_id(sp_tok)
            rec = species_registry.get(rid) if rid else None
            if rec is not None:
                sp_hf = any("human face" in (c or "").lower()
                            for c in (rec.get("clarifiers") or []))
        decision = facelock_registry.plan_face(
            slot_id=f"{slug} {pid}", token=face_token, is_oc_slot=is_oc,
            species_has_human_face=sp_hf,
            pos_text=pos.get(pid, ""), neg_text=neg.get(pid, ""))
        for i in decision["issues"]:
            fail(f"{slug} {pid}: FaceLock: {i}")
        for n in decision["notes"]:
            if "year-маркер" in n:
                warn(f"{slug} {pid}: FaceLock: {n}")
            elif "дубль юнита" in n:
                warn(f"{slug} {pid}: FaceLock: {n}")
            elif "advisory" in n:
                warn(f"{slug} {pid}: FaceLock: {n}")
            elif "подчинён" in n:
                warn(f"{slug} {pid}: FaceLock: {n}")
            else:
                ok(f"{slug} {pid}: FaceLock: {n}")

    # ---- информационная сводка FaceLock по батчу (не гейт) ----
    fl_summary = facelock_registry.batch_summary_line(text)
    ok(f"{slug}: {fl_summary}")


def smoke() -> None:
    port = os.environ.get("T5_UI_PORT", "3001")
    base = f"http://localhost:{port}"
    for path, expect in [("/", "HTML"), ("/api/t5/batches", "JSON")]:
        try:
            with urllib.request.urlopen(f"{base}{path}", timeout=10) as resp:  # noqa: S310
                code = resp.getcode()
                payload = resp.read(2_000_000)
        except Exception as exc:  # noqa: BLE001
            fail(f"UI smoke {path}: недоступен ({exc})")
            continue
        if code == 200 and payload:
            ok(f"UI smoke {path}: HTTP 200 ({len(payload)} B)")
        else:
            fail(f"UI smoke {path}: код {code}")
        if path == "/api/t5/batches":
            try:
                data = json.loads(payload.decode("utf-8"))
                n = len(data.get("batches", []))
                ok(f"UI smoke: полка отдаёт {n} партий")
            except Exception as exc:  # noqa: BLE001
                fail(f"UI smoke: /api/t5/batches не JSON ({exc})")


def main() -> int:
    print("── THREAD5.1 FLASH preflight (лёгкий)")
    check_files()
    # PROVENANCE-карты (FLASH-B01-PROVENANCE.md) — не батчи: полка и префлайт их не читают
    batch_paths = sorted((ROOT / "batches").glob("T5-*.md")) + sorted(
        p for p in (ROOT / "batches").glob("FLASH-*.md") if "PROVENANCE" not in p.name
    )
    # Sidecar-эксперимент (бриф FLASH-B07 §7, TSUBAKI 3.5 BENCH): узкое
    # исключение по ТОЧНОМУ имени файла — 22 генерации EXP·SFW, вне
    # грамматики 3/21/9; parser/store/UI не трогаются
    SIDECAR_NAME = "FLASH-B07-TSUBAKI35-22.md"
    for path in batch_paths:
        if path.name == SIDECAR_NAME:
            check_sidecar(path)
        else:
            check_batch(path)
    if os.environ.get("T5_UI_SMOCK") == "1" or os.environ.get("T5_UI_SMOKE") == "1":
        smoke()
    print()
    for line in OKS:
        print(f"  ok   {line}")
    for line in WARNS:
        print(f"  warn {line}")
    for line in FAILS:
        print(f"  FAIL {line}")
    print(f"\nИтог: {len(OKS)} ok · {len(WARNS)} warn · {len(FAILS)} fail")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
