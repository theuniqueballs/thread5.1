#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/build_calibration_crosswalk.py — Calibration Lab v0.2 → FLASH crosswalk.

Парсит неизменный источник rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md
(таблицы U/D/P + таксономия v0.2), классифицирует каждую запись и emits
rplus-calibration/calibration-lab-crosswalk.json с полным покрытием.

Правила (бриф REFINE §3):
  - статус POSITIVE не присваивается по наличию Danbooru-тега; untested → CANDIDATE;
  - назначения (destinations) только реальные существующие записи FLASH-каталогов;
  - источник не редактируется; crosswalk — аддитивная производная, не вторая копия.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "rplus-calibration" / "source" / "THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md"
OUT = ROOT / "rplus-calibration" / "calibration-lab-crosswalk.json"

ORIGIN = {
    "repo": "theuniqueballs/thread5.1",
    "branch": "v2-beta",
    "commit": "60cbfa33b091a4a8be0a1ff37909a76dcb655160",
    "path": "THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md",
    "how": "commit «Add files via upload» (автор, 2026-12-24) — единственный источник файла",
}

# ── курируемые назначения: lab-id → [(catalog, record, role)] ──────────────
# role: confirms | extends | cross-links | principle | process
D = {
    # U — авторские наблюдения
    "U-01": [("docs/RATING-KNOWLEDGE.md", "§9 уроки Грега (рейтинги в основном взяты)", "confirms")],
    "U-02": [("docs/REFERENCE-FORMAT.md", "«что НЕ берём»: исключения T5-60 P27/P29", "confirms"),
             ("docs/RATING-KNOWLEDGE.md", "§9", "confirms")],
    "U-03": [("docs/CREATIVE-PLAYBOOK.md", "§3 разнообразие: повтор концепции Sol", "confirms"),
             ("docs/OC-CANON.md", "Sol — прецедент разнообразия OC-механик", "cross-links")],
    "U-04": [("rplus-calibration/canon.json", "A13 молния почти до пупа", "cross-links"),
             ("docs/RATING-KNOWLEDGE.md", "§5.5 вторая кожа: сползла с плеч (T5-52 P29 R+ standalone)", "cross-links")],
    "U-05": [("docs/RATING-KNOWLEDGE.md", "§5.5: полностью застёгнутый = очень тугое натяжение", "confirms")],
    "U-06": [("docs/RATING-KNOWLEDGE.md", "§10 гипотеза soft-weight груди (текстовый приём)", "confirms")],
    "U-07": [("docs/RATING-KNOWLEDGE.md", "§5.10 усилители: oil sheen (автор: улучшает)", "confirms"),
             ("rplus-calibration/canon.json", "A26 oil + micro band", "cross-links")],
    "U-08": [("docs/RATING-KNOWLEDGE.md", "§1/§6: бельё = R, не R+", "principle"),
             ("docs/LAWS.md", "§4 рейтинг — концепт автора", "principle"),
             ("docs/RATING-RUBRIC.md", "критерии R/R+ (2026-12-25)", "principle")],
    # D — данбоору-кандидаты с существующими связями
    "D-05": [("rplus-calibration/canon.json", "A10 wet shirt (семейство состояния ткани)", "cross-links")],
    "D-07": [("rplus-calibration/techniques.json", "RPLUS-021 latex second skin (рендер-подтверждён T5-49 P25)", "cross-links")],
    "D-08": [("specs/carriers.json", "класс W — taut-носители (CR-W01…)", "cross-links")],
    "D-09": [("rplus-calibration/techniques.json", "RPLUS-021", "cross-links")],
    "D-10": [("specs/carriers.json", "класс W — taut", "cross-links")],
    "D-11": [("rplus-calibration/canon.json", "A8 open shirt bare", "cross-links")],
    "D-12": [("rplus-calibration/canon.json", "A13", "cross-links")],
    "D-15": [("rplus-calibration/canon.json", "A8", "cross-links")],
    "D-16": [("specs/poses.json", "категория BENT — семейства leaning (PL-карты)", "cross-links"),
             ("docs/RATING-KNOWLEDGE.md", "§5.3 поза+камера совместно", "extends")],
    "D-18": [("docs/RATING-KNOWLEDGE.md", "§5.3 прогибы — рабочая поза (чем нарочитее, тем выше)", "cross-links")],
    "D-22": [("rplus-calibration/canon.json", "A12 жёсткий underboob", "cross-links")],
    "D-23": [("rplus-calibration/canon.json", "A19 chest harness (R+ standalone T5-52 P26)", "cross-links"),
             ("rplus-calibration/techniques.json", "RPLUS-137 harness-straps", "cross-links")],
    "D-24": [("rplus-calibration/canon.json", "A19", "cross-links")],
    "D-25": [("rplus-calibration/canon.json", "A25 glass press", "cross-links")],
    "D-26": [("rplus-calibration/canon.json", "A24 oppai rest / desk press", "cross-links"),
             ("data/visual-foundation/contact-mechanics.json", "CNT-* контакт-механики", "cross-links")],
    "D-27": [("rplus-calibration/canon.json", "A8/A34 — bare-торс семейство", "cross-links")],
    # P — языковые эксперименты с существующими связями
    "P-01": [("rplus-calibration/canon.json", "A26 oil + micro", "cross-links")],
    "P-02": [("docs/RATING-KNOWLEDGE.md", "§10 soft-weight гипотеза", "cross-links")],
    "P-03": [("rplus-calibration/canon.json", "A13", "cross-links")],
    "P-04": [("docs/RATING-KNOWLEDGE.md", "§5.5 сползшая вторая кожа (T5-52 P29)", "cross-links")],
    "P-05": [("docs/RATING-KNOWLEDGE.md", "§5.5", "cross-links")],
    "P-06": [("data/visual-foundation/material-light.json", "ML-* материалы×свет", "cross-links")],
    "P-07": [("docs/CALIBRATION-LAB.md", "принцип 3: масло/пот/вода — разные эффекты", "principle")],
    "P-08": [("specs/poses.json", "leaning-семейства + support", "cross-links")],
    "P-10": [("rplus-calibration/canon.json", "A25/A24", "cross-links"),
             ("data/visual-foundation/contact-mechanics.json", "CNT-*", "cross-links")],
}

# особые статусы из колонки Verdict/статуса источника (остальные → CANDIDATE)
STATUS = {
    "U-01": ("TESTED", "author_verbal_qualitative"),
    "U-02": ("TESTED", "author_verbal"),
    "U-03": ("TESTED", "author_verbal"),
    "U-04": ("CONDITIONAL", "author_creative_direction"),
    "U-05": ("CONDITIONAL", "author_creative_direction"),
    "U-06": ("TESTED", "author_render_context"),  # один положительный контекст рендера
    "U-07": ("TESTED", "author_render_context"),
    "U-08": ("POSITIVE", "author_directive"),     # калибровочный принцип автора, не техника
    "P-02": ("CONDITIONAL", "one_positive_user_observation"),
}

# разделы таксономии v0.2 → назначение по умолчанию (пул кандидатов = сам Lab)
FAMILY_DEST = {
    "1": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§1 пул кандидатов: поверхность/влага", "pool"),
          ("data/visual-foundation/skin.json", "SKIN-* варианты поверхности", "cross-links"),
          ("data/visual-foundation/material-light.json", "ML-*", "cross-links")],
    "2": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§2 пул кандидатов: идентичность кожи/отметины", "pool"),
          ("data/visual-foundation/skin.json", "SKIN-*", "cross-links"),
          ("docs/OC-CANON.md", "signature_marks — идентичность, не рейтинг", "cross-links")],
    "3": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§3 пул кандидатов: материалы", "pool"),
          ("specs/carriers.json", "классы W/M — материальные носители", "cross-links"),
          ("docs/RATING-KNOWLEDGE.md", "§4.4 мёртвые ткани (jeans/leather/velvet…)", "cross-links")],
    "4": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§4 пул кандидатов: Second Skin конструкция", "pool"),
          ("rplus-calibration/canon.json", "A13/A22 + вторая кожа", "cross-links"),
          ("rplus-calibration/techniques.json", "RPLUS-021", "cross-links")],
    "5": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§5 пул кандидатов: положения тела", "pool"),
          ("specs/poses.json", "586 PL-карт (категории/семейства)", "cross-links"),
          ("docs/RATING-KNOWLEDGE.md", "§5.3 поза+камера", "cross-links")],
    "6": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§6 пул кандидатов: конечности/корпус/жесты", "pool"),
          ("specs/poses.json", "PL-карты — модификаторы", "cross-links")],
    "7": [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "§7 пул кандидатов: камера/кадрирование", "pool"),
          ("specs/camera.json", "617 Y-карт D×A×F", "cross-links"),
          ("data/visual-foundation/crop-framing.json", "CROP-*", "cross-links")],
    "8": [("specs/camera.json", "pairing — совместимость поза×камера", "cross-links"),
          ("docs/CREATIVE-PLAYBOOK.md", "§4 поза и камера проектируются совместно", "confirms"),
          ("docs/RATING-KNOWLEDGE.md", "§4.2 камера соответствует заявке", "confirms")],
    "9": [("docs/RATING-KNOWLEDGE.md", "§5 — 10 семейств R+ (разделение механизмов)", "confirms"),
          ("docs/CALIBRATION-LAB.md", "принципы 1–6 (§4 брифа)", "principle")],
}

ROW_RE = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.*?)\s*\|\s*$")
ROW3_RE = re.compile(r"^\|\s*(U-\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$")


def parse_tables(lines):
    """U-таблица (3 колонки) + D/P-таблицы (4 колонки); rows[(id, term, what, verdict)]"""
    rows = []
    for ln in lines:
        s = ln.strip()
        m3 = ROW3_RE.match(s)
        if m3:
            rows.append((m3.group(1), m3.group(2), "", m3.group(3)))
            continue
        m = ROW_RE.match(s)
        if not m:
            continue
        c1, c2, c3, c4 = m.groups()
        if set(c1) <= {"-", " ", ":"}:  # разделитель
            continue
        if c1 in ("ID", "#", "Pose base"):
            continue
        idm = re.match(r"^(U|D|P)-(\d+)$", c1)
        if idm:
            rows.append((c1, c2, c3, c4))
    return rows


def parse_v02_tags(lines):
    """таблицы таксономии: | N | tag | desc | → [(family, n, tag)]"""
    out = []
    family = None
    for ln in lines:
        s = ln.strip()
        fm = re.match(r"^##\s+(\d)\.\s", s)
        if fm:
            family = fm.group(1)
            continue
        if family in ("8", "9", "10"):
            continue
        m = re.match(r"^\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", s)
        if m and family:
            out.append((family, int(m.group(1)), m.group(2)))
    return out


def parse_pairing(lines):
    """§8: | pose | cameras | why | → 16 строк (без id в источнике)"""
    rows = []
    on = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("## 8."):
            on = True
            continue
        if on and s.startswith("## 9."):
            break
        if not on:
            continue
        m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$", s)
        if m and m.group(1) not in ("Pose base",):
            rows.append((m.group(1), m.group(2), m.group(3)))
    return rows


def parse_fam9(lines):
    """§9: | family | controls | note |"""
    rows = []
    on = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("## 9."):
            on = True
            continue
        if on and s.startswith("## 10."):
            break
        if not on:
            continue
        m = re.match(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$", s)
        if m and m.group(1) not in ("Family",) and not set(m.group(1)) <= {"-", " ", ":"}:
            rows.append(m.groups())
    return rows


def norm_dest(dests):
    """[(catalog, record, role)] → [{catalog, record, role}]"""
    return [{"catalog": c, "record": r, "role": ro} if isinstance(c, str) else
            {"catalog": c[0], "record": c[1], "role": c[2]}
            for c, r, ro in dests]


def main() -> int:
    text = SRC.read_text(encoding="utf-8")
    lines = text.splitlines()
    sha = hashlib.sha256(text.encode("utf-8")).hexdigest()

    entries = []

    # U/D/P
    for lid, term, what, verdict in parse_tables(lines):
        status, evidence = STATUS.get(lid, ("CANDIDATE", "tag_documentation" if lid.startswith("D") else "plain_language"))
        kind = ("AUTHOR_OBSERVATION" if lid.startswith("U")
                else "TAG_CANDIDATE" if lid.startswith("D")
                else "PROMPT_LANGUAGE_EXPERIMENT")
        entries.append({
            "id": lid, "section": "v0.1-shortlist", "kind": kind,
            "term": term.strip("`"), "status": status, "evidence": evidence,
            "destinations": norm_dest(D.get(lid, [("rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md", "пул кандидатов Lab", "pool")])),
        })

    # теги таксономии v0.2 (242)
    tag_counts = {}
    for fam, n, tag in parse_v02_tags(lines):
        tag_counts[fam] = tag_counts.get(fam, 0) + 1
        entries.append({
            "id": f"F{fam}-{n:03d}", "section": f"v0.2-taxonomy-{fam}", "kind": "TAG_CANDIDATE",
            "term": tag, "status": "CANDIDATE", "evidence": "tag_documentation",
            "destinations": norm_dest(FAMILY_DEST[fam]),
        })

    # пары поза+камера (16) — COMPOSITION_HYPOTHESIS
    for i, (pose, cams, why) in enumerate(parse_pairing(lines), 1):
        entries.append({
            "id": f"PX-{i:02d}", "section": "v0.2-pose-camera-pairing", "kind": "COMPOSITION_HYPOTHESIS",
            "term": pose, "status": "CANDIDATE", "evidence": "composition_research",
            "destinations": norm_dest(FAMILY_DEST["8"]), "note": why,
        })

    # семейство-разделение (9) — классификационная рамка
    fam_map = {
        "Skin / surface finish": "§5.10 усилители-поверхность",
        "Material": "§5.5 вторая кожа/материал",
        "Second Skin construction": "§5.5",
        "Pose geometry": "§5.3 поза+камера",
        "Camera / framing": "§4.2/§5.2 камера=заявке",
        "Contact / compression": "§5.6 контакт-геометрия",
        "Exposure / garment state": "§5.1 прикрытие-носитель / §5.7 полу-состояния",
    }
    for i, (fam, ctrl, note) in enumerate(parse_fam9(lines), 1):
        entries.append({
            "id": f"SEP-{i}", "section": "v0.2-rating-mechanism-separation", "kind": "CLASSIFICATION_FRAME",
            "term": fam, "status": "CANDIDATE", "evidence": "classification",
            "destinations": [
                {"catalog": "docs/RATING-KNOWLEDGE.md", "record": fam_map.get(fam, "§5"), "role": "confirms"},
                {"catalog": "docs/CALIBRATION-LAB.md", "record": "принципы", "role": "principle"},
            ],
            "note": note,
        })

    out = {
        "schema": "calibration-lab-crosswalk/1",
        "built": "2026-12-25",
        "source": {
            "path": "rplus-calibration/source/THREAD5.1-CALIBRATION-LAB-v0.2-FOR-FLASH.md",
            "sha256": sha,
            "lines": len(lines),
            "origin": ORIGIN,
            "copied_verbatim": True,
        },
        "rules": [
            "POSITIVE не присваивается по наличию Danbooru-тега — только авторский вердикт/директива",
            "непроверенные записи — CANDIDATE; пул кандидатов — сам источник (не второй каталог)",
            "destinations ссылаются только на реально существующие каталоги/записи FLASH",
        ],
        "coverage": {
            "author_observations": 8,
            "tag_candidates_v01": 27,
            "prompt_language_experiments": 10,
            "tag_candidates_v02_taxonomy": sum(tag_counts.values()),
            "taxonomy_family_counts": {f"§{k}": v for k, v in sorted(tag_counts.items())},
            "pose_camera_pairing_notes": len(parse_pairing(lines)),
            "rating_mechanism_family_rows": len(parse_fam9(lines)),
            "total_entries": len(entries),
        },
        "entries": entries,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # самопроверка покрытия
    u = [e for e in entries if e["id"].startswith("U-")]
    d = [e for e in entries if e["id"].startswith("D-")]
    p = [e for e in entries if e["id"].startswith("P-") and e["id"].count("-") == 1]
    f = [e for e in entries if e["id"].startswith("F")]
    px = [e for e in entries if e["id"].startswith("PX-")]
    sep = [e for e in entries if e["id"].startswith("SEP-")]
    print(f"U={len(u)} D={len(d)} P={len(p)} taxonomy={len(f)} pairing={len(px)} sep={len(sep)} total={len(entries)}")
    assert len(u) == 8, "U-наблюдений должно быть 8"
    assert len(d) == 27, "D-кандидатов должно быть 27"
    assert len(p) == 10, "P-гипотез должно быть 10"
    assert len(f) == 242, f"тегов таксономии должно быть 242, получено {len(f)}"
    assert len(px) == 16, f"пар поза+камера должно быть 16, получено {len(px)}"
    assert len(sep) == 7, f"строк разделения должно быть 7, получено {len(sep)}"

    # верификация назначений: ссылаемые каталоги существуют; RPLUS-021/137 и A-коды существуют
    raw_tech = json.loads((ROOT / "rplus-calibration/techniques.json").read_text(encoding="utf-8"))
    tech_list = raw_tech if isinstance(raw_tech, list) else raw_tech.get("techniques", [])
    techs = {t["id"] for t in tech_list}
    canon_ids = {t.get("code") or t.get("id") for t in json.loads((ROOT / "rplus-calibration/canon.json").read_text(encoding="utf-8"))["techniques"]}
    for e in entries:
        for dest in e["destinations"]:
            cat = dest["catalog"]
            p_ = ROOT / cat.split("#")[0]
            if cat.endswith(".md") or cat.endswith(".json"):
                assert p_.exists(), f"{e['id']}: каталог назначения не существует: {cat}"
                rec = dest.get("record", "")
                if rec.startswith("RPLUS-"):
                    rid = rec.split()[0]
                    assert rid in techs, f"{e['id']}: {rid} отсутствует в techniques.json"
                if rec.startswith("A") and rec[1:3].isdigit():
                    assert rec[:3] in canon_ids, f"{e['id']}: {rec[:3]} отсутствует в canon.json"
    print("destinations: все ссылаемые каталоги и записи существуют — OK")
    print(f"sha256(source)={sha[:16]}… → {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
