# Test F-XANES-1-V2 — Pre-edge feature counts re-read at VERTEX-LEVEL under D.6 globally-fixed K=3 thirteenths

**Date:** 2026-05-21
**Test ID:** F-XANES-1-V2
**Status:** PRE-REGISTRATION — LOCKED BEFORE DATA ANALYSIS.
**Discipline:** `[Test Description First]`, `[Let the Data Speak]`, `[[feedback_cipher_no_corrections]]`, `[[vertex-level-vs-class-level]]`, `[[constructive-band-reading]]`.

This is a **NEW V2 test** with its own locked pre-registration. The original F-XANES-1 verdict (INTERMEDIATE-WITH-CONFOUND, `test_f_xanes_1_2026-05-21.md`) STANDS unmodified. F-XANES-1-V2 does NOT amend it.

---

## 1. Why a re-pass

The 2026-05-21 compass audit (`compass_audit_batch5_2026-05-21.md` row 8) flagged F-XANES-1 as RE-PASS-NEEDED: its locked predictions P1/P2/P3 partitioned the corpus by **coordination-number CLASS** ({5,7} vs {4,6,8,12}). Per catalog axis A6 (`CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md`), cipher reads at VERTEX-LEVEL (specific values per-compound), NOT at CLASS-level partitions; class-level predictions are non-promotable and dissolve under construction-equality null. F-XANES-1's INTERMEDIATE-WITH-CONFOUND verdict empirically confirmed the A6 prediction (signal dissolved into conventional XAS theory).

The corrected configuration identified by the audit and confirmed today by F-XANES-2b (globally-fixed thirteenths beat environment-conditional by 18.7 pts) and cross-validated by F-NQR-4 is **D.6: globally-fixed K=3 PEAK thirteenths-compressed {0, 1/13, 4/13, 7/13, 1}**.

F-XANES-1-V2 re-reads the SAME original corpus (n=177, Z=14..82, pre-edge feature counts, periods 3-6) at the VERTEX-LEVEL, per-compound, under D.6.

## 2. Catalog configuration (locked)

| Axis | Value |
|---|---|
| A1 direction | non-depth observable (count magnitude); no direction-axis assignment |
| A2 configuration | apex-overlay (K=3 trigonal, B3a.1.BB) |
| A3 K-assignment | K=3 Cycle 2 (4D+ d-block / lanthanide) |
| A6 vertex-level | VALUE-level per-compound (the V2 correction) |
| A7 reading mode | #15 K-nacci-per-cycle sub-position; #12 frustration cascade as alt |
| B-config | B3a.1.BB |
| C-staging | C0 (single-stage; D.6 is globally-fixed, no Stage-1 environment read) |
| D-band | **D.6 globally-fixed K=3 PEAK thirteenths-compressed {0, 1/13, 4/13, 7/13, 1}** |
| E-rule | E.2 dynamical SUB-POSITION SUM (peak triple-sum 2+4+7=13) |

## 3. Observable and per-compound construction

The original observable is the **integer pre-edge feature count** c ∈ {0,1,2,3} per compound. To read it at vertex-level value-level (not class), apply the same family-normalization protocol F-XANES-2/2b used for intensity:

- For each central-atom family, c_norm = c / c_max(family), where c_max(family) is the maximum pre-edge count observed within that family across the corpus. c_norm ∈ [0,1].
- This is a per-compound value (vertex-level), NOT a per-CN-class average. Each compound gets its own c_norm.

The D.6 prediction: family-normalized pre-edge counts cluster at the thirteenths-compressed fractions {0, 1/13, 4/13, 7/13, 1}.

**Tolerance note (locked):** because counts are integers, c_norm takes only a few discrete rational values per family. We lock tolerance ±0.05 (the proper tolerance per F-XANES-2b, which showed ±0.08 is artifact-favored). We also report ±0.025 (F-XANES-2b P1b tolerance) as the strict secondary read.

## 4. Locked predictions

- **P1 (vertex-level D.6 membership):** ≥55% of all n compounds have family-normalized pre-edge count within ±0.05 of the nearest thirteenths-compressed fraction {0, 1/13, 4/13, 7/13, 1}. Threshold set conservatively (counts are coarse: only 0–3, so c_norm is low-resolution; 55% is below F-XANES-2b's 65.0% intensity result, acknowledging count-granularity).
- **P2 (construction-equality):** the thirteenths-compressed band beats (a) random K=5 spaced fraction sets at p<0.05 AND (b) is not beaten by the F-XANES-1-original class-level CN-partition reading on the same compounds.
- **P3 (per-family robustness):** ≥half of the families with n≥5 compounds have within-family thirteenths-compressed hit rate ≥50%.

## 5. Verdict gates (locked)

- **VALIDATED:** P1 PASS AND P2 PASS (both null sub-clauses).
- **INTERMEDIATE:** P1 PASS, P2 partial (one sub-clause); OR P1 fails but thirteenths beats class-level CN reading decisively.
- **ANTI_DIRECTION:** class-level CN partition or random fraction sets beat thirteenths-compressed at p<0.05.
- **HONEST_NEG:** thirteenths indistinguishable from random AND no per-family structure.

## 6. Construction-equality nulls (locked)

- **N1:** random K=5 spaced fraction sets in [0,1] with 0/1 anchors (10,000 draws).
- **N2:** alternative cipher-band selections at matched cardinality — thirds {0,1/3,2/3,1}, fifths {0,1/5,2/5,3/5,4/5,1}, sevenths {0,1/7,3/7,4/7,6/7,1}.
- **N3:** the F-XANES-1-ORIGINAL class-level reading — does the CN={5,7}-over-cipher-vocab partition score as well? (the A6 violation control).
- **N4:** random cipher-prime fraction sets, denominators {3,5,7,11,13} (10,000 draws).

## 7. Data source

Original F-XANES-1 corpus, n=177, periods 3-6, Z=14..82, verbatim from `test_f_xanes_1_workdir/xanes_data_corpus.py`. Primary references: Westre 1997, Wilke 2001, Yamamoto 2008, Henderson/de Groot/Moulton 2014, Farges 2005, Tromp 2007, George 2004, Berry 2003, Pickering 1995, Manning 1998, Cabaret 2014, Soldatov 1994, Bunker 2010, de Groot 2001, Glatzel 2005, plus period-5/6 minor sources (Mountjoy 2000, Choy 1995, Bus 2005, Behrens 1992, etc.). No new corpus pull; the re-pass is a re-reading of the SAME data at vertex-level.

## 8. Status

PRE-REGISTRATION LOCKED 2026-05-21. Execution report: `external_research/test_f_xanes_1_v2_2026-05-21.md`.
