#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""tools/export_v2_ui.py — мост V2 → legacy-прилавок (THREAD5.1, 2026-12-06;
расширен NIGHT SHIFT 2.0 2026-12-07: параметризация партии + полная мета).

Читает batches/<ID>/contract.json и собирает POS/NEG ЧЕРЕЗ ядро V2
(core.prompt.assemble_pos / assemble_neg — тот же код, что собирает партию),
а пишет legacy-файл .runtime-ui/batches/<ID>.md, который понимает старый
парсер прилавка (thread5/src/lib/t5/parse.ts, формат эпохи T5-41).

Запуск: python3 tools/export_v2_ui.py [batch_id]   (по умолчанию T5-42-beta)

Правила моста (заказ THREAD5.1 «вернуть копировалку» + NIGHT SHIFT 2.0
«UI снова показывает NICHE, EXQUISITE, VOLT, OC, EXP и все рейтинги»):
  - POS/NEG — плоская однострочная форма (клипборд-канон прилавка:
    перенос-обёртка склеивается пробелом, урок копировалки T5-31);
  - в файле ТОЛЬКО заголовки слотов и POS/NEG: THESIS, гэг-стек,
    advisory, «Носители концепции», gate-report и прочая служебная
    метаинформация НИКОГДА не попадают в буфер обмена;
  - ЗАГОЛОВОК несёт полную legacy-мету: жанр (VOLT/NICHE/EXQUISITE/OC/EXP —
    таксономия V1, восстановлена в контрактах) · персонаж · заявленный
    рейтинг · поза PL-id · Y-карта (если есть) · палитра P###_NAME;
    EXP-слоты несут ⚗ после скобки — прилавок показывает значок эксперимента;
  - у каждого слота правильные ID, персонаж, жанр и заявленный
    рейтинг — прямо из контракта; ratings (SFW/PG-13/R/R+/X) без смешения
    с целевым стилем партии;
  - Channel/Corridor/Y-card-строки тела НЕ пишутся (правило копировалки:
    между заголовком и POS/NEG ничего нет); коридор A+B виден в
    ab-pairs.md партии;
  - экспорт повторяем: перезапуск атомарно перезаписывает мост,
    исходники V2 и исторический снимок thread5/ не трогает.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import prompt as pp  # noqa: E402

BATCHES = ROOT / "batches"
RUNTIME = ROOT / ".runtime-ui"
# жанры таксономии V1, которые прилавок показывает бейджами (parse.ts GENRE_RE)
LEGACY_GENRES = {"VOLT", "NICHE", "EXQUISITE", "OC", "EXP"}
# алфавит рейтингов прилавка; SFW добавлен доставкой T5-50 (2026-12-14) —
# первая V2-партия с честными SFW-слотами (тир 0–5 по core/quality.py:
# три MELANCHOLY + тихие NICHE-сцены). Алфавит ЭКСПОРТЁРА синхронизирован
# с парсером прилавка (parse.ts RATING_RE, оверлей tools/overlay_sfw_rating.py
# в runtime-копию; снимок thread5/ READ ONLY не редактируется)
LEGACY_RATINGS = {"SFW", "PG-13", "R", "R+", "X", "XXX"}

SLOT_HEADER_RE = re.compile(r"^P(\d{2})\s*[—–-]\s*(\S[^(]*?)\s*\((.+)\)\s*(⚗?)\s*$", re.M)
# служебные поля, которым в мосте не место (страховка: парсер бы их съел в POS)
FORBIDDEN_MARKERS = ("THESIS", "Гэг-стек", "Носители концепции", "advisory",
                     "GATE REPORT", "гипотеза", "HYPOthes")

# порядок секций прилавка (авторский post-flight T5-43, §5.1 приказа
# 2026-12-07): OC CANON — первые три слота, MAIN — следующие 21,
# EXP — последние девять. Класс берётся из жанра (таксономия V1);
# внутренние ID слотов не меняются — только порядок подачи.
GENRE_CLASS = {"OC": "OC", "VOLT": "MAIN", "NICHE": "MAIN",
               "EXQUISITE": "MAIN", "EXP": "EXP"}
SECTION_TITLES = {"OC": "OC CANON", "MAIN": "MAIN", "EXP": "EXP-ОВЕРЛЕЙ"}
SECTION_ORDER = ("OC", "MAIN", "EXP")
SECTION_COUNTS = {"OC": 3, "MAIN": 21, "EXP": 9}


def _slot_class(s: dict) -> str:
    return GENRE_CLASS[s["genre"]]


def _order_slots(slots: list[dict]) -> list[dict]:
    """Порядок подачи: OC CANON → MAIN → EXP (ID не меняются)."""
    groups: dict[str, list[dict]] = {k: [] for k in SECTION_ORDER}
    for s in slots:
        groups[_slot_class(s)].append(s)
    for cls, want in SECTION_COUNTS.items():
        assert len(groups[cls]) == want, (
            f"секция {cls}: {len(groups[cls])} слотов, нужно {want}")
    return [s for cls in SECTION_ORDER for s in groups[cls]]


def _id_range(slots: list[dict]) -> str:
    ids = [s["id"] for s in slots]
    return ids[0] if len(ids) == 1 else f"{ids[0]}–{ids[-1]}"


def flat_neg(neg_text: str) -> str:
    """NEG в одну строку — как парсер прилавка склеивает перенос-обёртку."""
    return re.sub(r"\s*\n\s*", " ", neg_text).strip()


def _display_name(character_name: str | None) -> str:
    """Имя для меты: без вложенных скобок и без «·» (мета делится по «·»).
    «Nier (OC CANON)» → «Nier»; «новая-01 · пилот батисферы» →
    «новая-01 — пилот батисферы» (одна часть меты, целиком видна в UI)."""
    name = (character_name or "?").split(" (")[0].strip()
    return name.replace(" · ", " — ") or "?"


def build_bridge(batch_id: str) -> tuple[str, dict]:
    contract = json.loads(
        (BATCHES / batch_id / "contract.json").read_text(encoding="utf-8"))
    slots = contract["slots"]
    by_concept = {c["id"]: c for c in contract["concepts"]}
    assert len(slots) == 33, f"слотов {len(slots)} — мост не строится (нужно 33)"

    lines = [
        f"# THREAD 5 — Batch {batch_id} «{contract['title']}» — БАТЧ "
        f"(V2 bridge · ядро {contract['core_version']} · MODE {contract['mode']} · "
        f"стиль {contract['target_style']})",
        "",
        f"V2-партия «{contract['theme']['name']}» — экспорт ядра V2 Beta в "
        "legacy-формат прилавка: 33 слота = 3 OC CANON + 21 MAIN + 9 EXP "
        "(порядок подачи секций — авторский post-flight T5-43, 2026-12-07). "
        "POS/NEG собраны из типизированных полей контракта "
        "(core.prompt.assemble_pos / assemble_neg) в однострочной форме буфера. "
        "Мета слота: жанр · персонаж · рейтинг · поза PL · Y-карта · палитра.",
        "",
    ]
    expected: dict = {"slug": batch_id, "theme": contract["title"],
                      # единый список служебных маркеров (F8-в, аудит
                      # 2026-12-09: списки экспортёра и верификатора дрейфовали
                      # 7-vs-4 — новая мета, пойманная экспортёром, могла
                      # пройти верификатор). Экспортёр пишет, верификатор
                      # читает: одна точка истины
                      "forbidden_markers": list(FORBIDDEN_MARKERS),
                      "slots": []}
    ordered = _order_slots(slots)
    current_section: str | None = None
    for s in ordered:
        c = by_concept.get(s["id"]) or {}
        rec = c.get("recipe") or {}
        pos = pp.pos_text_flat(pp.assemble_pos(s["pos"]))
        neg = flat_neg(pp.assemble_neg(s["neg"],
                                      claimed_subjects=s.get("claimed_subjects")))
        assert pos.strip() and neg.strip(), f"{s['id']}: пустой POS/NEG — мост не строится"
        # мета: жанр · имя · claim · поза · Y · палитра (как в заголовках V1)
        meta_parts = [s["genre"], _display_name(s.get("character_name")), s["claim"]]
        if rec.get("pose_ref"):
            meta_parts.append(rec["pose_ref"])
        if rec.get("y_card"):
            meta_parts.append(str(rec["y_card"]))
        if c.get("palette_id"):
            meta_parts.append(c["palette_id"])
        experimental = " ⚗" if s["genre"] == "EXP" else ""
        cls = _slot_class(s)
        if cls != current_section:
            # граница секции — именованный делитель прилавка (parse.ts
            # dividerTitle создаёт акт; урок T5-31: делитель — не контент)
            group = [x for x in ordered if _slot_class(x) == cls]
            lines += [f"═══ {SECTION_TITLES[cls]} ({_id_range(group)}) ═══", ""]
            current_section = cls
        lines += [
            f"{s['id']} — {s['code_name']} ({' · '.join(meta_parts)}){experimental}",
            "POS:",
            pos,
            "NEG:",
            neg,
            "",
        ]
        expected["slots"].append({
            "id": s["id"], "genre": s["genre"], "rating": s["claim"],
            "character": _display_name(s.get("character_name")),
            "code_name": s["code_name"],
            "pose": rec.get("pose_ref"),
            "y_card": rec.get("y_card"),
            "palette": c.get("palette_id"),
            "experimental": s["genre"] == "EXP",
            "pos_flat": re.sub(r"\s+", " ", pos).strip(),
            "neg_flat": re.sub(r"\s+", " ", neg).strip(),
        })
    return "\n".join(lines) + "\n", expected


def _check_section_order(text: str) -> list[str]:
    """Порядок секций моста: делители OC CANON → MAIN → EXP-ОВЕРЛЕЙ, под
    каждым — слоты только своего класса (жанр в метe), счёт 3/21/9,
    EXP-слоты несут ⚗. Внутренние ID не проверяются на последовательность:
    порядок подачи ≠ порядок ID (авторский post-flight T5-43 §5.1)."""
    problems: list[str] = []
    order: list[tuple[str, list[str]]] = []
    current: tuple[str, list[str]] | None = None
    for line in text.splitlines():
        if not re.search(r"═{3,}", line):
            if current is not None and SLOT_HEADER_RE.match(line):
                current[1].append(line)
            continue
        title = re.sub(r"═{3,}", " ", line).strip()
        if title:
            current = (title, [])
            order.append(current)
    want = [SECTION_TITLES[k] for k in SECTION_ORDER]
    got = [t.split(" (")[0].strip() for t, _ in order]
    if got != want:
        return [f"порядок секций {got} ≠ {want} (нужно OC CANON → MAIN → EXP)"]
    counts = {SECTION_ORDER[i]: len(order[i][1]) for i in range(3)}
    for cls, want_n in SECTION_COUNTS.items():
        if counts[cls] != want_n:
            problems.append(f"секция {SECTION_TITLES[cls]}: {counts[cls]} слотов, нужно {want_n}")
    for cls, (_, hdrs) in zip(SECTION_ORDER, order):
        for h in hdrs:
            genre = h.split("(")[1].split("·")[0].strip() if "(" in h else "?"
            if GENRE_CLASS.get(genre) != cls:
                problems.append(f"слот {h[:6]}с жанром {genre} в секции {SECTION_TITLES[cls]}")
                break
            if cls == "EXP" and "⚗" not in h:
                problems.append(f"EXP-слот {h[:6]}без ⚗-метки")
                break
    return problems


def self_check(text: str) -> list[str]:
    """Самопроверка моста: счётчики, меты, чистота буфера."""
    problems: list[str] = []
    headers = SLOT_HEADER_RE.findall(text)
    if len(headers) != 33:
        problems.append(f"заголовков слотов {len(headers)} (нужно 33)")
    if text.count("POS:\n") != 33 or text.count("NEG:\n") != 33:
        problems.append(f"полей POS {text.count('POS:')}/NEG {text.count('NEG:')} (нужно 33/33)")
    # служебные маркеры — про ОБЛАСТЬ СЛОТОВ (заголовки/POS/NEG — то, что
    # парсер прилавка мог бы съесть в буфер), не про шапку файла: шапка —
    # authored-мета моста (title/target_style контракта). Прецедент T5-48
    # (доставка 2026-12-12): target_style легально содержит «заявка ≠
    # advisory ≠ факт» (ADDENDUM №6 PART 5) — слово в шапке ≠ утечка
    # служебного поля в буфер; область самопроверки выравнена под
    # паритет-верификатор (verify_bridge.ts проверяет маркеры только в
    # POS/NEG слотов)
    first_divider = re.search(r"═{3,}", text)
    payload = text[first_divider.start():] if first_divider else text
    for marker in FORBIDDEN_MARKERS:
        if marker in payload:
            problems.append(f"служебный маркер «{marker}» попал в мост")
    ids = [h[0] for h in headers]
    # порядок секций (авторский post-flight T5-43 §5.1): OC CANON (3) → MAIN
    # (21) → EXP (9); внутренние ID слотов не меняются, но полный набор
    # P01…P33 присутствует ровно один раз каждый
    problems += _check_section_order(text)
    if len(set(ids)) != 33 or set(ids) != {f"{i:02d}" for i in range(1, 34)}:
        problems.append("набор ID слотов ≠ P01…P33 (дубли или пропуски)")
    # каждый POS/NEG — непустая строка (не столбик, не пустота)
    blocks = re.findall(r"^POS:\n(.+)\nNEG:\n(.+)$", text, re.M)
    if len(blocks) != 33:
        problems.append(f"POS/NEG-пар {len(blocks)} (нужно 33)")
    # таксономия жанров и рейтинги прилавка в метах
    metas = [h[2].split("·") for h in headers]
    genres = {m[0].strip() for m in metas if m}
    bad_genres = {g for g in genres if g not in LEGACY_GENRES}
    if bad_genres:
        problems.append(f"жанры вне таксономии прилавка: {sorted(bad_genres)}")
    ratings = {m[2].strip() for m in metas if len(m) > 2}
    bad_ratings = {r for r in ratings if r not in LEGACY_RATINGS}
    if bad_ratings:
        problems.append(f"рейтинги вне алфавита прилавка: {sorted(bad_ratings)}")
    return problems


def main() -> int:
    batch_id = sys.argv[1] if len(sys.argv) > 1 else "T5-42-beta"
    if not (BATCHES / batch_id / "contract.json").exists():
        print(f"FAIL: партии {batch_id} нет в batches/")
        return 1
    text, expected = build_bridge(batch_id)
    problems = self_check(text)
    if problems:
        for p in problems:
            print("FAIL:", p)
        return 1
    out_dir = RUNTIME / "batches"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{batch_id}.md"
    tmp = out.with_suffix(".md.tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(out)  # атомарно: читатель никогда не видит половину файла
    # эталон для tools/verify_bridge.ts (парсер прилавка ↔ сборка V2)
    expected_path = out_dir / f".{batch_id}.expected.json"
    expected_path.write_text(
        json.dumps(expected, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8", newline="\n")
    ratings: dict[str, int] = {}
    for e in expected["slots"]:
        ratings[e["rating"]] = ratings.get(e["rating"], 0) + 1
    genres: dict[str, int] = {}
    for e in expected["slots"]:
        genres[e["genre"]] = genres.get(e["genre"], 0) + 1
    print(f"мост: {out.relative_to(ROOT)} · слотов 33 · жанры {genres} · "
          f"рейтинги {ratings}")
    print("POS/NEG = сборка V2 (assemble_pos/assemble_neg), однострочная форма буфера")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
