#!/usr/bin/env python3
"""tools/t5.py — CLI V2 Beta (EXECUTION §7: логика важнее UI; CLI + Markdown).

Команды:
  migrate            — персонажи: 5 реестров → ядро + проекции + боты (proof)
  validate           — проверки ядра (id/ocid/kind-политики/связи)
  characters         — состав ядра по kind
  signals <batch>    — advisory-анализ всех слотов партии
  build <batch>      — контракт → T5-NN.md + concepts.md + gate-report.md + receipt
  law <batch>        — LAW-гейт партии (PROMPT AUTHORING LAW): 5 проверок +
                       рейтинговая таблица (замороженным — чтение только)
  lab <batch>        — шаблон вердиктов партии
  fund               — отчёт фонда (сетка/монокультуры/пустые направления)
  poses [фильтр]     — каталог поз: PL-id | коридор A/B/A+B/SUPPORT/NICHE/UNKNOWN |
                       use V/N/NV | риск HIGH/MID/LOW (пусто — сводка)
  species [код|имя]  — реестр Species (директива ILON §3): фонд рас,
                       планирование, персонажи с расой; R-код/имя — карточка
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from core import batch as cb            # noqa: E402
from core import characters as cc        # noqa: E402
from core import bots                    # noqa: E402
from core import lab                     # noqa: E402
from core import prompt as pp            # noqa: E402
from core import visual as vv            # noqa: E402


def cmd_migrate(force: bool = False) -> int:
    try:
        report = cc.migrate(force=force)
    except RuntimeError as e:
        # F4 (аудит 2026-12-08): гард авторских фактов — громкий отказ,
        # не traceback: данные канона не тронуты
        print("МИГРАЦИЯ ОСТАНОВЛЕНА:", e)
        return 1
    bots.write_map()
    bot = bots.migrate_b01()
    print(json.dumps(report, ensure_ascii=False, indent=1))
    print(f"bots: B-01 Mora → {bot['persona_format']} "
          f"(ed_pairs {bot['ed_pairs']} · traits {bot['traits']} · "
          f"ban_lexicon {bot['ban_lexicon']})")
    return 0 if not report["count_mismatch"] else 1


def cmd_validate() -> int:
    errors = cc.validate()
    problems = bots.check_b01_against_doc()
    for e in errors + problems:
        print("FAIL:", e)
    print("валидация ядра:", "OK" if not (errors or problems) else f"{len(errors)+len(problems)} проблем")
    return 1 if (errors or problems) else 0


def cmd_characters() -> int:
    core = cc.load_core()
    from collections import Counter
    kinds = Counter(c["kind"] for c in core.values())
    print(json.dumps(dict(kinds), ensure_ascii=False, indent=1), "· всего", len(core))
    for kind in ("OC", "BOT"):
        names = sorted(c["name"] for c in core.values() if c["kind"] == kind)
        print(f"{kind}: {', '.join(names)}")
    return 0


def cmd_signals(batch: str) -> int:
    contract = json.loads((cb.BATCHES / batch / "contract.json").read_text(encoding="utf-8"))
    from core.quality import SignalAnalyzer
    sa = SignalAnalyzer()
    for s in contract["slots"]:
        r = sa.analyze(s["pos"])
        s["advisory"] = r
        print(f"{s['id']}: {r['score']:3} · {r['advisory_band']:5} · "
              f"{r['confidence']:4} · фичи {r['features']}")
    return 0


def cmd_build(batch: str) -> int:
    res = cb.build(batch)
    r, g = res["receipt"], res["gates"]
    if res.get("frozen"):
        print(f"FROZEN · {batch}: партия заморожена ({res.get('frozen_reason', '')[:60]}…) — "
              "verify-only, файлы не перезаписаны; пересчёт совпал с диском")
    print(f"{r['batch']}: {r['verdict']} · FAIL {r['fail']} · WARN {r['warn']} · sha {r['sha256']}")
    for f in g["fail"][:20]:
        print("  FAIL:", f)
    if len(g["fail"]) > 20:
        print(f"  … ещё {len(g['fail']) - 20} FAIL (полный список — gate-report.md)")
    for w in g["warn"][:10]:
        print("  WARN:", w)
    if len(g["warn"]) > 10:
        print(f"  … ещё {len(g['warn']) - 10} WARN")
    return 0 if r["verdict"] == "PASS" else 1


def cmd_law(batch: str, check_only: bool = False) -> int:
    """LAW-гейт партии (PROMPT AUTHORING LAW, core/law.py): пять проверок
    поверх конвейерных гейтов на ПОДГОТОВЛЕННОМ входе (CORE HARDENING
    H1: единый слой с build); рейтинговая таблица — только незамороженным
    (FROZEN-гард, F5 аудита 2026-12-10; исторические wiring-партии —
    NO_RATING_TABLE_WRITE). --check-only — read-only без записи таблицы.
    Уровень REPORT: код выхода отражает нарушения, конвейерные ярусы не
    меняются (перевод в FAIL — решение автора)."""
    import law_check  # tools/law_check.py — CLI-обёртка над core.law
    return law_check.run(batch, check_only=check_only)


def cmd_lab(batch: str) -> int:
    try:
        p = lab.write_verdict_template(batch)
    except RuntimeError as e:
        print(f"ВЕРДИКТЫ НЕ ТРОНУТЫ: {e}")
        return 1
    print(f"шаблон вердиктов: {p.relative_to(ROOT)}")
    return 0


def cmd_policy() -> int:
    """Политика состава (post-flight T5-42) + предложение тройки OC CANON."""
    from core import policy as cp
    pol = cp.load()
    print(json.dumps(pol["standard"], ensure_ascii=False))
    print("MAIN:", pol["main"]["source_description"])
    print("БАН:", pol["main"]["ban_reason"])
    print("OC CANON:", pol["oc_canon"]["if_author_silent_rule"])
    print("EXP:", pol["exp"]["whole_canon_dump_ban"])
    mrv = pol.get("main_rplus_volume")
    if mrv:
        # Oracle (2026-12-17, crosswalk 09): мягкий ориентир объёма R+ MAIN
        # — REPORT, не гейт; печать рядом со стандартом состава
        lo, hi = mrv["soft_target"]
        print(f"ORACLE: R+ MAIN мягкий ориентир {lo}–{hi} — {mrv['level']}")
        print("ORACLE carrier:", mrv["carrier_diversity"])
    prop = cp.propose_oc_trio()
    print("ПРЕДЛОЖЕНИЕ ТРОЙКИ (решает автор):",
          json.dumps(prop["proposal"], ensure_ascii=False))
    return 0


def cmd_locks(cid: str | None = None) -> int:
    """Essential appearance locks персонажа(ей)."""
    from core import characters as ccmod
    ids = [cid] if cid else sorted(ccmod._locks_data())
    for i in ids:
        lk = ccmod.appearance_locks(i)
        if not lk:
            print(f"{i}: без locks")
            continue
        print(f"{i} ({lk.get('name')}): критический лок — {lk.get('critical_lock')}")
        for u in lk["identity_units"]:
            print(f"  identity: {u}")
        for u in lk["body_units"]:
            print(f"  body: {u}")
        print("  NEG:", ", ".join(lk["neg_guards"]))
    return 0


def cmd_fund() -> int:
    rep = vv.fund_report()
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    return 0


def cmd_poses(flt: str | None) -> int:
    """Каталог поз (audit 2026-12-06): карточка по PL-id или выборка по
    коридору/use/риску. Реальные карты фонда, без выдумки."""
    if flt and re.match(r"(?i)^PL\d+$", flt):
        p = vv.pose(flt.upper())
        if not p:
            print(f"позы {flt} нет в каталоге (586 карт)")
            return 1
        print(json.dumps(p, ensure_ascii=False, indent=1))
        return 0
    poses = vv.poses()
    if flt:
        key = flt.upper()
        if key in ("A", "B", "A+B", "SUPPORT", "NICHE", "UNKNOWN"):
            poses = [p for p in poses if (p.get("corridor") or "UNKNOWN").upper() == key]
        elif key in ("V", "N", "NV"):
            poses = [p for p in poses if p.get("use") == key]
        elif key in ("HIGH", "MID", "LOW", "MEDIUM"):
            poses = [p for p in poses if p.get("risk") == key]
        elif key != "ALL":
            poses = [p for p in poses if key.lower() in (p.get("family") or "").lower()]
    print(f"карт: {len(poses)} (из 586) · фильтр: {flt or 'сводка'}")
    for p in poses[:80]:
        print(f"{p['id']} {p.get('corridor') or '—':8} {p['risk']:6} "
              f"use={p['use']:3} {p['name'][:52]:54} | {p['sd'][:70]}")
    if len(poses) > 80:
        print(f"… ещё {len(poses) - 80} (уточните фильтр: A/B/A+B/SUPPORT/"
              f"NICHE/UNKNOWN, V/N/NV, HIGH/MID/LOW, PL-id)")
    return 0


def cmd_prose(batch: str) -> int:
    """PROSE SUPPLEMENTS TAGS — аудит прозы против тегов (NIGHT SHIFT 2.0,
    2026-12-07). Печатаются замечания по слотам; фикс — ручной авторинг,
    аудит только помечает (проза не удаляется автоматически)."""
    contract = json.loads((cb.BATCHES / batch / "contract.json").read_text(encoding="utf-8"))
    total = 0
    for s in contract["slots"]:
        problems = pp.prose_gate(s)
        total += len(problems)
        for p in problems:
            print(f"{s['id']} {p}")
    print(f"аудит прозы: {total} замечаний · правило PROSE SUPPLEMENTS TAGS — "
          "PROSE NEVER REPLACES TAGS")
    return 0


def cmd_species(query: str | None) -> int:
    """Реестр Species (директива ILON §3, 2026-12-17): фонд рас V1
    восстановлен в планирование V2. Карточка по R-коду или имени;
    без аргумента — фонд и покрытие персонажей."""
    from core import species as sp
    if query:
        rec = sp.get(query.upper()) if re.match(r"(?i)^R\d+$", query) else sp.by_name(query)
        if not rec:
            print(f"раса «{query}» не найдена в реестре (74 записи)")
            return 1
        print(json.dumps(rec, ensure_ascii=False, indent=1))
        return 0
    a = sp.audit()
    print(f"SPECIES FUND: {a['fund_total']} записей · статусы {a['statuses']} "
          f"· планированию доступно {a['plannable']} (active+gold)")
    print("законы реестра: BAN-01..04 и карантин R30 Frog-kin не назначаются")
    print(f"персонажи: {a['characters_with_species']} из {a['characters_total']} "
          "несут расу канона (остальные — человек/без расы: штатный случай)")
    for r in sp.plannable():
        tag = "GOLD " if r["status"] == "gold" else ""
        print(f"  {tag}{r['id']:4} {r['name'][:34]:36} "
              f"{', '.join((r.get('pos_tags') or [])[:2])[:86]}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="t5")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_mig = sub.add_parser("migrate")
    p_mig.add_argument("--force", action="store_true",
                       help="перезаписать ядро поверх авторских фактов "
                            "(relations/verdict_refs обнуляются) — только "
                            "после осознанного решения автора")
    sub.add_parser("validate")
    sub.add_parser("characters")
    p_sig = sub.add_parser("signals"); p_sig.add_argument("batch")
    p_bld = sub.add_parser("build"); p_bld.add_argument("batch")
    p_law = sub.add_parser("law"); p_law.add_argument("batch")
    p_law.add_argument("--check-only", "--no-write", dest="check_only",
                       action="store_true",
                       help="read-only прогон: подготовка + LAW без записи "
                            "rating-table.md (CORE HARDENING H1)")
    p_lab = sub.add_parser("lab"); p_lab.add_argument("batch")
    sub.add_parser("fund")
    sub.add_parser("policy")
    p_lk = sub.add_parser("locks"); p_lk.add_argument("cid", nargs="?")
    p_ps = sub.add_parser("poses"); p_ps.add_argument("filter", nargs="?")
    p_pr = sub.add_parser("prose"); p_pr.add_argument("batch")
    p_spc = sub.add_parser("species"); p_spc.add_argument("query", nargs="?")
    args = ap.parse_args()
    if args.cmd == "migrate":
        return cmd_migrate(force=args.force)
    if args.cmd == "species":
        return cmd_species(args.query)
    if args.cmd == "law":
        return cmd_law(args.batch, check_only=args.check_only)
    dispatch = {
        "migrate": cmd_migrate, "validate": cmd_validate,
        "characters": cmd_characters, "signals": cmd_signals,
        "build": cmd_build, "law": cmd_law, "lab": cmd_lab, "fund": cmd_fund,
        "policy": cmd_policy, "locks": cmd_locks, "poses": cmd_poses,
        "prose": cmd_prose, "species": cmd_species,
    }
    fn = dispatch[args.cmd]
    if hasattr(args, "batch"):
        return fn(args.batch)
    if hasattr(args, "cid"):
        return fn(args.cid)
    if hasattr(args, "filter"):
        return fn(args.filter)
    return fn()


if __name__ == "__main__":
    raise SystemExit(main())
