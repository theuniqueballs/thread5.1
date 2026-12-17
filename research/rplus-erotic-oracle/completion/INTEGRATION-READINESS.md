# Integration Readiness Report (for Ilon)

**Date:** 2026-12-17 · Delivery fix  
**Hard constraints:** no LAW-2.2 / NEG-2 / threshold / production assembly / frozen batch edits.  
**Does not implement UNIFIED plan** — only maps Oracle materials onto it.

## UNIFIED plan (bound)

**Path:** [`docs/THREAD5-UNIFIED-INTEGRATION-PLAN.md`](../../../docs/THREAD5-UNIFIED-INTEGRATION-PLAN.md)  
**Known commit cited by author:** `b8b4dc96a2a51bcc319309279c828487b12d58cd`  
**Mode:** surgical integration P0–P5; production code unchanged until author approval.

### Oracle → UNIFIED P0–P5 (map only)

| UNIFIED phase | Plan expectation | Oracle artifact | Status |
|---|---|---|---|
| **P0** source gaps | Full 06/07/08 data | 06 FULL SPECS, fragments.json, 08 seeds | Package data side of P0 |
| **P1** evidence model | A/B/C/D one registry | 01/02 codes; T5-52 A-carriers | Narrative ready; Ilon implements merge |
| **P2** visual arsenal data | C-archetypes, edges, FET↔cards | 03 A1–A15, 05 FET-01..50 | Data ready; not written into ab.py here |
| **P3** planning/generation | Combos as J-class; fragments via POS fields | 06 C01–C50, fragments.json, 09 soft MAIN R+ | Advisory data only |
| **P4** LAB feedback | Confirmed/retest → next batch | 02 ledger notes, dual-score policy | Narrative |
| **P5** UI/docs/tests | Optional Evidence tab | completion cross-ref | Docs only |

### Author-confirmed soft policy (not machine gates)
- MAIN R+ target: **~5–6 of 21**, soft only
- Tape among MAIN R+: soft **~≤30%** of MAIN R+ designs (not hard rule; supersedes older ≤50% Oracle wording where they differ)
- EXP dual score: validity **and** expressiveness independent; not fused; not auto gates

### Tensions (do not auto-resolve)
1. Author ~30% tape soft vs older notes mentioning ≤50% — prefer author confirmation.
2. ab.INTENT_CHECKLIST shorter than Oracle 05 0–8 — extension is P3/author.
3. Combos as J-class cards vs md recipes — plan prefers cards; Oracle delivers md first (P0 data).

### Do not do in this delivery
Modify LAW/NEG/thresholds/assembly; start P1–P5 code; parallel DBs.
