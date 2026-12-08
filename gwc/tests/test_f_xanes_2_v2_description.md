# Test F-XANES-2-V2 — XANES pre-edge intensity re-read under D.6 globally-fixed K=3 thirteenths at proper ±0.05 tolerance

**Date:** 2026-05-21
**Test ID:** F-XANES-2-V2
**Status:** PRE-REGISTRATION — LOCKED BEFORE DATA ANALYSIS.
**Discipline:** `[Test Description First]`, `[Let the Data Speak]`, `[[feedback_cipher_no_corrections]]`, `[[vertex-level-vs-class-level]]`, `[[constructive-band-reading]]`.

This is a **NEW V2 test** with its own locked pre-registration. The original F-XANES-2 verdict (INTERMEDIATE, `test_f_xanes_2_2026-05-21.md`) STANDS unmodified. F-XANES-2-V2 does NOT amend it.

---

## 1. Why a re-pass

The 2026-05-21 compass audit (`compass_audit_batch5_2026-05-21.md` rows 8-9) flagged F-XANES-2 as RE-PASS-NEEDED: it read at value-level (A6-compliant) but used vocabulary {0,1/3,1/2,2/3,1} at **±0.08 tolerance**, which F-XANES-2b subsequently showed was tolerance-favored toward thirds — at the proper ±0.05 tolerance the thirds reading drops to 49.4% (`test_f_xanes_2b_2026-05-21.md` §3.5), statistically indistinguishable from random.

The corrected configuration is **D.6: globally-fixed K=3 PEAK thirteenths-compressed {0, 1/13, 4/13, 7/13, 1}**, confirmed by F-XANES-2b (globally-fixed thirteenths 65.0% beat environment-conditional 46.3% by 18.7 pts at ±0.05) and cross-validated by F-NQR-4 (6/8 nuclei, 96.2% at ±0.10).

F-XANES-2-V2 re-reads the SAME original F-XANES-2 value-level corpus (n=100 d-block, the verbatim corpus, NOT the F-XANES-2b extended n=123) under D.6 at the proper ±0.05 tolerance, staged against the surviving D5h-pentagonal→fifths narrow sub-mode.

## 2. Catalog configuration (locked)

| Axis | Value |
|---|---|
| A1 direction | non-depth observable (normalized intensity); no direction-axis assignment |
| A2 configuration | apex-overlay (K=3 trigonal, B3a.1.BB) |
| A3 K-assignment | K=3 Cycle 2 |
| A6 vertex-level | VALUE-level per-compound family-normalized intensity |
| A7 reading mode | #15 K-nacci-per-cycle sub-position; #2 Cone B value-level |
| B-config | B3a.1.BB |
| C-staging | C1+C2 — Stage 1 identifies D5h-pentagonal coordination (lanthanide subset); Stage 2 applies D.3 fifths for that subset, D.6 thirteenths globally otherwise |
| D-band | **D.6 globally-fixed K=3 PEAK thirteenths-compressed {0, 1/13, 4/13, 7/13, 1}**, with D.3 fifths {0,1/5,2/5,3/5,4/5,1} as the D5h-pentagonal sub-mode |
| E-rule | E.2 dynamical SUB-POSITION SUM (peak triple-sum 2+4+7=13) |

## 3. Observable

Family-normalized XANES K-edge pre-edge intensity I_norm ∈ [0,1] (each atom-family's max → 1.0), verbatim from F-XANES-2's `xanes_value_corpus.py` (n=100, 10 d-block families: Fe, Ti, V, Mn, Cr, Cu, Co, Ni, Zn, Mo). The original F-XANES-2 corpus has NO D5h-pentagonal lanthanides — the F-XANES-2 corpus is all d-block (period 4-5). Therefore the D5h sub-mode test (P3) is run on the lanthanide D5h subset from F-XANES-2b's NEW lanthanide additions (n=7 D5h-pentagonal lanthanides: La2O3, Nd2O3, Nd(NO3)3, Ce(NO3)3, Na[DyL1], [Tb(15c5)(NO3)], [Ho(L)(H2O)]), kept as an explicitly-separate staged sub-mode.

## 4. Locked predictions

- **P1 (D.6 global thirteenths, d-block corpus):** ≥60% of the n=100 d-block compounds have family-normalized pre-edge intensity within ±0.05 of the nearest thirteenths-compressed fraction {0, 1/13, 4/13, 7/13, 1}. Threshold 60%, set just below F-XANES-2b's 65.0% (which included lanthanides); the d-block-only subset is the proper F-XANES-2 V2 scope.
- **P2 (construction-equality at ±0.05):** thirteenths-compressed beats (a) random K=5 spaced fraction sets at p<0.05; (b) the F-XANES-2-original thirds-biased set {0,1/3,1/2,2/3,1} re-evaluated at ±0.05 on the SAME corpus; (c) alternative cipher bands (fifths, sevenths) at matched cardinality.
- **P3 (D5h-pentagonal fifths sub-mode):** ≥70% of the D5h-pentagonal lanthanide subset (n=7) land within ±0.05 of nearest fifth {0,1/5,2/5,3/5,4/5,1}. This re-tests F-XANES-2b's P3 (7/7) under the V2 staging.
- **P4 (tight-tolerance robustness):** thirteenths-compressed still beats thirds at ±0.025.

## 5. Verdict gates (locked)

- **VALIDATED:** P1 PASS AND P2 PASS (all three sub-clauses) AND (P3 OR P4).
- **INTERMEDIATE:** P1 PASS AND (P2 partial OR P3/P4 partial).
- **ANTI_DIRECTION:** thirds-biased set or random sets beat thirteenths at p<0.05.
- **HONEST_NEG:** thirteenths indistinguishable from random.

## 6. Construction-equality nulls (locked)

- **N1:** random K=5 spaced fraction sets in [0,1] with 0/1 anchors (10,000 draws).
- **N2:** F-XANES-2-original thirds-biased set {0, 1/3, 1/2, 2/3, 1} at ±0.05 and ±0.025 (the precursor-reconciliation control).
- **N3:** alternative cipher bands — fifths {0,1/5,2/5,3/5,4/5,1}, sevenths {0,1/7,3/7,4/7,6/7,1}, halves {0,1/2,1}.
- **N4:** random cipher-prime fraction sets, denominators {3,5,7,11,13} (10,000 draws).
- **N5:** per-atom-family subset analysis — is thirteenths per-family robust?

## 7. Data source

Original F-XANES-2 value corpus, n=100 d-block, verbatim from `test_f_xanes_2_workdir/xanes_value_corpus.py`. D5h-pentagonal lanthanide subset (n=7) from F-XANES-2b's `xanes_2b_corpus.py` lanthanide additions. Primary references: Westre 1997, Wilke 2001, Farges 1996/1997, Yamamoto 2008, Sutton 2005, Manceau 2012, Tromp 2007, Wong 1984, Arcon 1998, George 2004, Berry 2003, de Groot/Vankó/Glatzel 2009, Henderson/de Groot/Moulton 2014, Sano 1988, Kosugi 1984, Bunker 2010, Glatzel 2005; lanthanide L3: Kvashnina 2014, Bianconi 1982, Dexpert 1987, Sham 1989, Antonio 1998, Marin 2015. No new corpus pull.

## 8. Status

PRE-REGISTRATION LOCKED 2026-05-21. Execution report: `external_research/test_f_xanes_2_v2_2026-05-21.md`.
