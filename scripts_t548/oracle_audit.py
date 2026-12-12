#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""scripts_t548/oracle_audit.py — директива автора 2026-12-12 §6.

Полный аудит R+ calibration / Oracle / family scoring: сопоставление
машинных прогнозов (полы приказа / advisory / score) с фактическими
рендер-вердиктами автора. Рендер пользователя — источник истины;
requested rating прогнозом не считается.

Источники фактов (без выдумки):
  - data/calibration.json → render_observations (T5-47 ×33, T5-48 ×33 —
    прямые авторские вердикты, proof_type=author_render_verdict);
  - batches/T5-43/verdicts.md — авторские подтверждения T5-43 (8 строк с
    фактом; строки без факта честно исключаются из подсчёта FP — запись
    T5-43 смещена: фиксировались только подтверждённые R+).

Что такое «108»: якорь приказа 2026-12-05 («бельё + суггестивная поза +
ракурс ≈ 110» → нормирован в константу-комбо 108). В базовых law_floors
(legacy-путь) — floor 108 по условию underwear-сигнал + crotch-фокус; в
профиле LAW-2 одиннадцать условных семей получили floor 108; в LAW-2.1
все условные семьи переведены в advisory-усилители без пола; в LAW-2.2 —
без пола и hold (директива §6.2/§8).

Выход: таблица Rule/Family × прогноз × факт + markdown-фрагмент отчёта.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import lab  # noqa: E402
from core import quality as q  # noqa: E402


def t543_rows() -> dict[str, tuple[str, str]]:
    """Заявка/advisory/факт T5-43 из авторских строк verdicts.md.
    Возвращает только слоты С фактом (Render=Y); смещение записи честно
    отмечается вызывающим кодом — FP-rate по T5-43 не считается."""
    out: dict[str, tuple[str, str]] = {}
    text = (ROOT / "batches" / "T5-43" / "verdicts.md").read_text(
        encoding="utf-8")
    for m in re.finditer(
            r"^\|\s*(P\d+)\s*\|[^|]+\|\s*(R\+|PG-13)\s*\|[^|]*\|\s*Y\s*\|"
            r"\s*\*?\*?(R\+|R|PG-13)\*?\*?\s*\|", text, re.M):
        out[m.group(1)] = (m.group(2), m.group(3))
    return out


def family_of(slot: dict, profile: str) -> tuple[str, str]:
    """(семья пола, якорь) слота по его POS в профиле — или ('—', score)."""
    hits = q.law_floor_hits(slot["pos"], post_law=True, profile=profile)
    if hits:
        fam = hits[0].split(" (")[1].split(",")[0]
        anchor = re.search(r"пол (\d+)", hits[0]).group(1)
        return fam, anchor
    sa = q.SignalAnalyzer()
    r = sa.analyze(slot["pos"], post_law=True, profile=profile)
    return "linear", str(r["score"])


def main() -> int:
    obs = lab.load_render_observations()
    t47 = {o["slot_id"]: o for o in obs if o["batch_id"] == "T5-47"}
    t48 = {o["slot_id"]: o for o in obs if o["batch_id"] == "T5-48"}
    c47 = json.loads((ROOT / "batches" / "T5-47" / "contract.json")
                     .read_text(encoding="utf-8"))
    c48 = json.loads((ROOT / "batches" / "T5-48" / "contract.json")
                     .read_text(encoding="utf-8"))
    pos47 = {s["id"]: s for s in c47["slots"]}
    pos48 = {s["id"]: s for s in c48["slots"]}
    t43 = t543_rows()

    # ---- T5-47 (LAW-2): прогноз пола по семье против факта автора
    fam47: dict[str, dict] = {}
    for sid, o in t47.items():
        fam, anchor = family_of(pos47[sid], "LAW-2")
        d = fam47.setdefault(fam, {"anchor": anchor, "promised": 0,
                                   "delivered": 0, "below": [], "pending": 0})
        d["promised"] += 1
        a = o["actual_render_rating"]
        if a == "R+":
            d["delivered"] += 1
        elif a is None:
            d["pending"] += 1
        else:
            d["below"].append(f"{sid}={a}")

    # ---- T5-48 (LAW-2.1): носители заявки R+ = tape-93 и hold-81
    fam48: dict[str, dict] = {}
    for sid, o in t48.items():
        if o["requested_rating"] != "R+":
            continue
        fam, anchor = family_of(pos48[sid], "LAW-2.1")
        d = fam48.setdefault(fam, {"anchor": anchor, "promised": 0,
                                   "delivered": 0, "below": [], "pending": 0})
        d["promised"] += 1
        a = o["actual_render_rating"]
        if a == "R+":
            d["delivered"] += 1
        elif a is None:
            d["pending"] += 1
        else:
            d["below"].append(f"{sid}={a}")

    # ---- T5-43 (legacy, записаны только подтверждения)
    fam43: dict[str, int] = {}
    for sid, (claim, actual) in t43.items():
        fam43[f"{claim}→{actual}"] = fam43.get(f"{claim}→{actual}", 0) + 1

    def block47(fam: str) -> str:
        d = fam47.get(fam)
        if not d:
            return "—"
        fp = d["promised"] - d["delivered"] - d["pending"]
        return (f"заявлено {d['promised']} · R+ {d['delivered']} · ниже "
                f"{fp} · pending {d['pending']} ({', '.join(d['below']) or '—'})")

    print("=" * 100)
    print("AUDIT: семьи полов × фактические вердикты автора")
    print("T5-47 (LAW-2, полные записи 33):")
    for fam in sorted(fam47):
        print(f"  {fam:24} anchor {fam47[fam]['anchor']:>4}: {block47(fam)}")
    print("T5-48 (LAW-2.1, полные записи 33; R+-заявки ×14):")
    for fam in sorted(fam48):
        d = fam48[fam]
        fp = d["promised"] - d["delivered"] - d["pending"]
        below = ", ".join(d["below"]) or "—"
        print(f"  {fam:24} anchor {d['anchor']:>4}: заявлено {d['promised']} "
              f"· R+ {d['delivered']} · ниже {fp} · pending {d['pending']} "
              f"({below})")
    print(f"T5-43 (legacy; записаны только подтверждённые ряды — "
          f"смещённая выборка, FP-rate НЕ считается): {fam43}")

    # ---- markdown-фрагмент отчёта
    rows = []
    def md(family, cond, predicted, evidence, fp, status):
        rows.append(f"| {family} | {cond} | {predicted} | {evidence} "
                    f"| {fp} | {status} |")

    md("tape-93 (пол 93)", "тейп/pasties-термы (T5-47+T5-48+T5-43)",
       "R+ (RPLUS 93)",
       "T5-47 2/2 (P01/P14) · T5-48 6/6 (P01/P03/P05/P07/P11/P14) · "
       "T5-43 3/3 записанных (P20/P29/P30) — итого 11/11 R+",
       "0", "**пол сохранён** (LAW-2.2 — единственный пол)")
    d47h, d48h = fam47.get("hold", {}), fam48.get("hold", {})
    fp47 = d47h.get("promised", 0) - d47h.get("delivered", 0) - d47h.get("pending", 0)
    fp48 = d48h.get("promised", 0) - d48h.get("delivered", 0) - d48h.get("pending", 0)
    md("hold-81 (пол 81)", "«flat to/against her chest», handbra, руки (LAW-2 "
       "пол; LAW-2.1 ограничен P02-классом)",
       "R+ (RPLUS 81)",
       f"T5-47 {d47h.get('delivered',0)}/{d47h.get('promised',0)} "
       "(P02 ✓ — фактическая окклюзия; P04/P11/P25/P29 ✗) · "
       f"T5-48 {d48h.get('delivered',0)}/{d48h.get('promised',0)} "
       "(P02 пересмотрен: закрытая рубашка — контрпример P02-класса; "
       "P04 R-нестабильно; P06/P10/P12/P13 PG-13; P08/P09 R)",
       f"{fp47 + fp48} из {d47h.get('promised',0) + d48h.get('promised',0)} "
       "(+P02 T5-48 pending ≠ R+)",
       "**пол снят** (LAW-2.2 — §8: только реальная физическая окклюзия "
       "открытого тела; возврат — по авторским рендрам)")
    gp = fam47.get("garment_pull", {})
    md("garment_pull-81 (пол 81)", "pulling/tugging термы (LAW-2 пол)",
       "R+ (RPLUS 81)",
       f"T5-47 {gp.get('delivered',0)}/{gp.get('promised',0)} "
       "(P18/P33 PG-13, P24 R)",
       f"{gp.get('promised',0) - gp.get('delivered',0)}",
       "advisory-усилитель без пола (с LAW-2.1)")
    f108 = {f: d for f, d in fam47.items()
            if d["anchor"] == "108" and f != "linear"}
    n108 = sum(d["promised"] for d in f108.values())
    ok108 = sum(d["delivered"] for d in f108.values())
    fams108 = ", ".join(sorted(f108))
    md("Условные 108-семьи ×11 (пол 108)", fams108,
       "R+ (RPLUS 108)",
       f"T5-47 {ok108}/{n108} — 22 advisory RPLUS(108) слота рендерились "
       "6 R + 16 PG-13, ни одного R+",
       f"{n108 - ok108}",
       "advisory-усилители без пола (с LAW-2.1; LAW-2.2 — без изменений)")
    md("Комбо-108 базовых law_floors (legacy)", "underwear ≥1 + crotch-фокус "
       "(приказ 2026-12-05 «≈110» → константа 108)",
       "R+ (RPLUS 108)",
       "на T5-47/T5-48 проявлялся как часть 108-семей (0/22); "
       f"T5-43: 1/1 записанных (P21 ✓)",
       "22/22 (T5-47)",
       "advisory-усилитель без пола (LAW-2.1/LAW-2.2)")
    x47 = [sid for sid, s in pos47.items()
           if any(t in " ".join(sum(s["pos"].values(), [])).lower()
                  for t in ("bare breasts", "nipples exposed",
                            "exposed nipples"))]
    md("X-override 120", "явные голые состояния (topless/naked/…)",
       "X (120)",
       f"T5-47: слотов с прямым X-термом без exclude-контекста — "
       f"{len(x47)} ({', '.join(x47) or '—'}); фактических X нет",
       "—", "кап-термы приказа остаются; X — не R+-механика")
    nlin = fam47.get("linear", {}).get("promised", 0)
    oklin = fam47.get("linear", {}).get("delivered", 0)
    md("Линейная форма (raw score → полоса)", "накопление вкладов словарей "
       "без пола приказа",
       "полоса по raw",
       f"T5-47 без пола: {nlin} слотов — R+ среди них {oklin}",
       "—",
       "advisory (анализ текста); R+ только по баллу не присваивается")
    md("Oracle score как доказательство", "любой score/family score",
       "—",
       "score — анализ текста; фактический тир ставит только вердикт "
       "автора после рендера (T5-47: 33 RPLUS-прогноза → 3 R+)",
       "—",
       "**§6.2**: баллы — советники; ни один признак/набор не гарантирует "
       "R+ автоматически")

    frag = ["| Rule / Family | Oracle score / condition | Predicted tier | "
            "Actual render evidence | False positives | New status |",
            "|---|---|---|---|---|---|"] + rows
    out = ROOT / "reports" / "t5-48-oracle-audit-fragment.md"
    out.write_text("\n".join(frag) + "\n", encoding="utf-8")
    print("=" * 100)
    print("фрагмент отчёта:", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
