---
name: f-nqr-1-v2
description: "F-NQR-1-V2: re-pass of the original F-NQR-1 corpus (²H, ¹⁴N, ³⁵Cl, ⁶³Cu — Z≤29 cycle-1-boundary nuclei) reading NQR η under the corrected D.6 globally-fixed K=3 PEAK thirteenths band {0, 1/13, 4/13, 7/13, 1}. The original F-NQR-1 was INTERMEDIATE (P2 at fixed D.1 thirds). The compass audit (batch5 §6) flagged P2's D.1-thirds-as-universal as the misconfiguration; the catalog's corrected band is D.6. This is a NEW test with its own locked pre-reg. The original F-NQR-1 INTERMEDIATE verdict STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NQR-1-V2
  parent_test: F-NQR-1 (INTERMEDIATE, verdict preserved)
  reading_modes_tested:
    - D.6 globally-fixed K=3 PEAK thirteenths {0, 1/13, 4/13, 7/13, 1}
    - C1+C2 staging surviving narrow sub-modes (D.2 heptagonal sevenths)
  date: 2026-05-21
---

## Scope and motivation

F-NQR-1 (2026-05-21) tested NQR η partition for I≥1 nuclei across a 94-compound corpus (²H, ¹⁴N, ³⁵Cl, ⁶³Cu — all Z≤29). Verdict: INTERMEDIATE (1/3). P1 (axial/non-axial CN-class partition) FAILED its label-shuffle null (a class-level A6 violation). P2 (η clustering at cipher-vocabulary fractions {0, 1/3, 1/2, 2/3, 1}) PASSED at p=0.0028 against a uniform-η null — but used **D.1 thirds as a fixed universal band**, which F-NQR-2 subsequently falsified.

The 2026-05-21 compass audit (`compass_audit_batch5_2026-05-21.md` §6) flagged F-NQR-1 RE-PASS-NEEDED: P2's surviving value-level sub-mode should be re-expressed under the corrected catalog D-band. The catalog's D.6 lock (`CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` Part D / Part F lock #6) specifies **K=3 PEAK thirteenths {0, 1/13, 4/13, 7/13, 1}** as the globally-fixed value-level constructive band for the NQR-η observable class — confirmed by F-NQR-4 (6/8 nuclei best-or-tied-best) and F-XANES-2b (beats environment-conditional by 18.7 pts).

This re-pass is a NEW pre-registered test. The original F-NQR-1 INTERMEDIATE verdict is NOT modified.

## Key question for F-NQR-1-V2

The original F-NQR-1 corpus is composed entirely of **cycle-1-boundary nuclei (Z≤29)** — ²H (Z=1), ¹⁴N (Z=7), ³⁵Cl (Z=17), ⁶³Cu (Z=29). D.6 (K=3 PEAK thirteenths) is the catalog's lock for **4D+ (Z≥27)** NQR. So F-NQR-1-V2 directly tests a framework boundary:

**Do cycle-1-boundary light nuclei (Z≤29) read the globally-fixed K=3 PEAK thirteenths band, or do they genuinely belong to a different band?** The compass audit explicitly noted the heptagonal pyrrole N-H = sevenths environment-conditional sub-mode (D.2) is a surviving narrow sub-mode within the corpus (the η≈1/7 pyrrole cluster). The test is outcome-agnostic: D.6 may VALIDATE, INTERMEDIATE, or fail (with the D.2 heptagonal sub-mode surviving).

## Observable + data source

**Observable**: NQR asymmetry parameter η = |V_xx − V_yy| / V_zz, η ∈ [0,1], Mehring-Weil convention.

**Corpus (LOCKED — the original F-NQR-1 corpus, unchanged)**: n=94 compounds, 4 nuclei: ²H (n=15), ¹⁴N (n=23), ³⁵Cl (n=33), ⁶³Cu (n=23). Source file: `test_f_nqr_1_workdir/nqr_data_corpus.py`. Primary references: Lucken 1969 *Nuclear Quadrupole Coupling Constants*; Das & Hahn 1958; Semin et al. 1975; Chihara & Nakamura Landolt-Börnstein NQR vols II/14, II/20, II/31, II/39; Cherubini & Bain 2003; Schempp & Bray 1968; Marino & Bray 1968; Edmonds 1977; Pennington et al. 1989; Bray & Esteva 1954; Buslaev et al. 1987.

## Pre-registered predictions (LOCKED before re-analysis)

### P1 — D.6 K=3 PEAK thirteenths band membership

Each compound's measured η aggregates at the D.6 globally-fixed K=3 PEAK thirteenths band **{0, 1/13, 4/13, 7/13, 1}** = {0, 0.0769, 0.3077, 0.5385, 1}.

- **P1a (LOCKED)**: ≥85% of the 94 compounds have η within ±0.10 of nearest thirteenth fraction.
- **P1b (LOCKED)**: ≥70% within ±0.05.

### P2 — Construction-equality discrimination

D.6 thirteenths must beat cardinality-matched alternatives at ±0.05 (the tighter tolerance, per the F-NQR-4 §8 lesson that ±0.10 is coverage-saturated):

- vs D.1 thirds {0, 1/3, 2/3, 1} — the original F-NQR-1 P2 band
- vs D.2 sevenths {0, 1/7, 3/7, 4/7, 6/7, 1}
- vs cipher-prime random 5-frac vocabs (denominators {3,5,7,11,13}), 10,000 draws — **construction-equality null, prime-denominator rationals matched on cardinality (5)** — D.6 must beat at p<0.05.

### P3 — Cycle-1-boundary vs heptagonal sub-mode (C1+C2 staging)

Stage 1 classifies each compound's environment symmetry (heptagonal pyrrole-type N-H vs other). Stage 2: the heptagonal subset is predicted to read D.2 sevenths better than D.6 thirteenths (surviving narrow sub-mode); the non-heptagonal remainder reads D.6 thirteenths. **P3 PASS**: D.6 is the best band on the non-heptagonal remainder AND D.2 sevenths beats D.6 on the heptagonal subset by ≥5 pts.

## LOCKED verdict gates

- **VALIDATED**: P1a PASS AND P2 PASS (D.6 beats all alts incl. random at p<0.05) AND (P1b OR P3 PASS).
- **INTERMEDIATE**: P1a PASS; P2/P1b/P3 partial.
- **ANTI_DIRECTION**: D.6 thirteenths scores WORSE than D.1 thirds OR D.2 sevenths on the corpus by >5 pts.
- **HONEST_NEG**: D.6 does not beat random prime-denominator 5-frac vocabs (p≥0.05) and no clean sub-mode emerges.

## Construction-equality nulls (LOCKED)

1. Alternative cipher bands: D.1 thirds (card 4), D.2 sevenths (card 6), D.6 thirteenths (card 5) — at ±0.05 and ±0.10.
2. Random cipher-prime 5-frac vocab: {0,1} ∪ 3 random p/q with q ∈ {3,5,7,11,13}, 10,000 draws.
3. Random non-cipher 5-frac vocab: {0,1} ∪ 3 random p/q with q ∈ {4,6,8,9,10}, 10,000 draws.
4. Per-nucleus subset analysis: within each of ²H/¹⁴N/³⁵Cl/⁶³Cu, which band wins?
5. Per-environment (C1+C2): heptagonal pyrrole-type N-H subset isolated; D.2 sevenths vs D.6 thirteenths head-to-head.

## Discipline anchors

- `[Test Description First]`: this brief is the locked pre-reg BEFORE re-analysis.
- `[Let the Data Speak]`: D.6 may validate, intermediate, or fail; the heptagonal sub-mode may or may not survive.
- `[[feedback_cipher_no_corrections]]`: D.6 band locked from catalog Part D before data; no retrofitting.
- `[[feedback_falsifiers_are_direction_not_failure]]`: an ANTI_DIRECTION or HONEST_NEG is a direction-finder.
- `[[constructive-band-reading]]`: D.6 globally-fixed is primary; D.2 heptagonal is the surviving narrow sub-mode.
- Original F-NQR-1 INTERMEDIATE verdict preserved per re-pass Component 3.

## Status

PRE-REGISTERED 2026-05-21. Output report: `external_research/test_f_nqr_1_v2_2026-05-21.md`.
