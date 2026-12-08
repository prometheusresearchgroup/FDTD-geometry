---
name: f-nqr-3-v2
description: "F-NQR-3-V2: re-pass of the 4D+ NQR corpus (¹²⁷I, ¹³³Cs, ⁵⁹Co, ⁶³Cu — Z≥27) reading NQR η under the corrected D.6 globally-fixed K=3 PEAK thirteenths band, with a properly pre-registered construction-equality null. Original F-NQR-3 was ANTI_DIRECTION at fixed sevenths, and its own report surfaced thirteenths at 87.7% as an UNREGISTERED direction-finder. This test pre-registers thirteenths properly. The original F-NQR-3 ANTI_DIRECTION verdict STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NQR-3-V2
  parent_test: F-NQR-3 (ANTI_DIRECTION, verdict preserved)
  reading_modes_tested:
    - D.6 globally-fixed K=3 PEAK thirteenths {0, 1/13, 4/13, 7/13, 1}
    - per-nucleus K-by-Z secondary direction-finder (¹²⁷I sevenths)
  date: 2026-05-21
---

## Scope and motivation

F-NQR-3 (2026-05-21, within `test_rerun_lanthanide_v2_and_nqr_3_2026-05-21.md`) tested K=3 sevenths {0,1/7,3/7,4/7,6/7,1} on the 4D+ NQR-η subset (¹²⁷I, ¹³³Cs, ⁵⁹Co, ⁶³Cu; 4D+ strict = ¹²⁷I+¹³³Cs, n=57). Verdict: ANTI_DIRECTION (0/3) — sevenths scored 63.2% on the 4D+ subset, below the random-rational null (68.9%, p=0.84) and below K=2 thirds (77.2%). The report ITSELF surfaced an UNREGISTERED direction-finder: **K=3 thirteenths {0,1/13,4/13,7/13,1} = 87.7%** on the same 4D+ corpus.

The 2026-05-21 compass audit (`compass_audit_batch4_2026-05-21.md` §1b) flagged F-NQR-3 as the clearest D-band misconfiguration: it used D.2 environment-conditional sevenths as a universal 4D+ claim, when catalog D.6 (K=3 PEAK thirteenths, LOCKED 2026-05-21 from F-NQR-4 6/8 + F-XANES-2b) globally overrides on the NQR-η observable class. The audit recommended F-NQR-3-V2 pre-registering D.6 with a prime-denominator construction-equality null.

This re-pass is a NEW pre-registered test. The original F-NQR-3 ANTI_DIRECTION verdict (correctly an anti-direction for the *sevenths* config specifically) is NOT modified.

## Key question for F-NQR-3-V2

F-NQR-3's report read thirteenths at 87.7% post-hoc, UNREGISTERED — `[[feedback_cipher_no_corrections]]` prohibits promoting that. F-NQR-3-V2 locks thirteenths as the pre-registered band BEFORE re-analysis, with a proper construction-equality null:

**Does D.6 K=3 PEAK thirteenths, pre-registered with a prime-denominator construction-equality null, validate on the 4D+ NQR-η corpus?** Outcome-agnostic — the 87.7% may survive the proper null, or it may collapse to coverage-saturation as F-NQR-4's P2 did.

## Observable + data source

**Observable**: NQR asymmetry parameter η = |V_xx − V_yy| / V_zz, η ∈ [0,1], Mehring-Weil convention.

**Corpus (LOCKED — the original F-NQR-3 4D+ subset, unchanged)**: n=114 compounds, 4 nuclei: ¹²⁷I (n=34), ¹³³Cs (n=23), ⁵⁹Co (n=26), ⁶³Cu (n=31). 4D+ strict subset = ¹²⁷I+¹³³Cs (n=57). Source file: `test_f_nqr_2_workdir/nqr_data_corpus_v2.py`. Primary references: Lucken 1969; Semin et al. 1975; Buslaev et al. 1987 (CRC NQR data); Yamasaki et al. 1968; Bowmaker et al. 1985; Townes & Dailey 1949/1955; Cornwell 1962; Whitehead 1979; Pies & Weiss 1975; Plessis & Bain 2006; Yamabe et al. 1981; Endo et al. 1980; Hayashi & Hayamizu 1990; Wiench et al. 2006; Itoh et al. 1962; Spiess & Sheline 1970; Hartmann et al. 1973; Yamamoto et al. 1984; Khasanov et al. 2008.

## Pre-registered predictions (LOCKED before re-analysis)

### P1 — D.6 K=3 PEAK thirteenths band membership

D.6 band **{0, 1/13, 4/13, 7/13, 1}** on the 4D+ NQR corpus:

- **P1a (LOCKED)**: ≥80% within ±0.05 on the 4D+ strict subset (¹²⁷I+¹³³Cs, n=57), replicating F-NQR-3's emergent 87.7% within ±10 pts (target ≥77.7%).
- **P1b (LOCKED)**: ≥85% within ±0.10 on the full 4-nucleus 4D+ corpus (n=114).

### P2 — Construction-equality discrimination (the properly pre-registered null)

D.6 thirteenths must beat:
- D.2 sevenths {0,1/7,3/7,4/7,6/7,1} — the original F-NQR-3 band — on the 4D+ strict subset, by ≥5 pts at ±0.05.
- D.1 thirds {0,1/3,2/3,1}, by ≥5 pts at ±0.05.
- Random cipher-prime 5-frac vocabs (q ∈ {3,5,7,11,13}), 10,000 draws — at p<0.05, at ±0.05.

**Construction-equality null mandatory**: prime-denominator rationals matched on cardinality (5). ±0.05 tolerance chosen specifically because F-NQR-4 §8 demonstrated ±0.10 is coverage-saturated for 5-fraction vocabularies on bimodal NQR η.

### P3 — Per-nucleus K-by-Z secondary direction-finder

F-NQR-3's load-bearing secondary finding: ¹²⁷I genuinely favors sevenths (+14.7 pts), ¹³³Cs decisively favors thirds (−56.5 pts vs sevenths). **P3 PASS**: per-nucleus, D.6 thirteenths is best-or-tied-best for ≥2 of the 4 nuclei (the K-by-Z-too-coarse direction-finder is preserved, not erased).

## LOCKED verdict gates

- **VALIDATED**: P1a PASS AND P2 PASS (D.6 beats sevenths/thirds/random at p<0.05) AND (P1b OR P3 PASS).
- **INTERMEDIATE**: P1a PASS; P2/P1b/P3 partial.
- **ANTI_DIRECTION**: D.6 thirteenths WORSE than D.2 sevenths OR D.1 thirds on the 4D+ corpus by >5 pts at ±0.05.
- **HONEST_NEG**: D.6 does not beat random prime-denominator 5-frac vocabs (p≥0.05) — the 87.7% was coverage-saturation, not a cipher signal.

## Construction-equality nulls (LOCKED)

1. Alternative cipher bands: D.1 thirds, D.2 sevenths, D.6 thirteenths — at ±0.05 and ±0.10, on 4D+ strict and full 4D+ corpus.
2. Random cipher-prime 5-frac vocab (q ∈ {3,5,7,11,13}), 10,000 draws.
3. Random non-cipher 5-frac vocab (q ∈ {4,6,8,9,10}), 10,000 draws.
4. Per-nucleus subset analysis (¹²⁷I, ¹³³Cs, ⁵⁹Co, ⁶³Cu).
5. η=0 dominance control: re-run on the non-zero subset (η ≥ 0.08).

## Discipline anchors

- `[Test Description First]`: locked pre-reg BEFORE re-analysis.
- `[Let the Data Speak]`: the 87.7% may survive the proper null or collapse.
- `[[feedback_cipher_no_corrections]]`: thirteenths now properly PRE-REGISTERED — no post-hoc promotion of F-NQR-3's unregistered direction-finder.
- `[[feedback_falsifiers_are_direction_not_failure]]`: the K-by-Z-too-coarse finding (¹²⁷I→sevenths) is a real direction-finder, preserved in P3.
- `[[constructive-band-reading]]`: D.6 globally-fixed; the ¹²⁷I sevenths preference is a surviving per-nucleus sub-mode.
- Original F-NQR-3 ANTI_DIRECTION verdict preserved per re-pass Component 3.

## Status

PRE-REGISTERED 2026-05-21. Output report: `external_research/test_f_nqr_3_v2_2026-05-21.md`.
