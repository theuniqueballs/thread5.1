#!/usr/bin/env python3
"""tools/t5.py — CLI V2 Beta (EXECUTION §7: логика важнее UI; CLI + Markdown).

Команды:
  migrate            — персонажи: 5 реестров → ядро + проекции + боты (proof)
  validate           — проверки ядра (id/ocid/kind-политики/связи)
  characters         — состав ядра по kind
  signals <batch>    — advisory-анализ всех слотов партии
  build <batch>      — контракт → T5-NN.md + concepts.md + gate-report.md + receipt
  lab <batch>        — шаблон вердиктов партии
  fund               — отчёт фонда (сетка/монокультуры/пустые направления)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core import batch as cb            # noqa: E402
from core import characters as cc        # noqa: E402
from core import bots                    # noqa: E402
from core import lab                     # noqa: E402
from core import visual as vv            # noqa: E402


def cmd_migrate() -> int:
    report = cc.migrate()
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
        print(f"FROZEN · {batch}: партия заморожена (post-flight 2026-12-06) — "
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


def main() -> int:
    ap = argparse.ArgumentParser(prog="t5")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("migrate")
    sub.add_parser("validate")
    sub.add_parser("characters")
    p_sig = sub.add_parser("signals"); p_sig.add_argument("batch")
    p_bld = sub.add_parser("build"); p_bld.add_argument("batch")
    p_lab = sub.add_parser("lab"); p_lab.add_argument("batch")
    sub.add_parser("fund")
    sub.add_parser("policy")
    p_lk = sub.add_parser("locks"); p_lk.add_argument("cid", nargs="?")
    args = ap.parse_args()
    return {
        "migrate": cmd_migrate, "validate": cmd_validate,
        "characters": cmd_characters, "signals": cmd_signals,
        "build": cmd_build, "lab": cmd_lab, "fund": cmd_fund,
        "policy": cmd_policy, "locks": cmd_locks,
    }[args.cmd](*( [args.batch] if hasattr(args, "batch") else
                    ([args.cid] if hasattr(args, "cid") else []) ))


if __name__ == "__main__":
    raise SystemExit(main())
