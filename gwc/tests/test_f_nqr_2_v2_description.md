---
name: f-nqr-2-v2
description: "F-NQR-2-V2: re-pass of the 227-compound expanded NQR corpus (²H, ¹⁴N, ³⁵Cl, ⁶³Cu, ¹²⁷I, ¹³³Cs, ⁵⁹Co) reading NQR η under the corrected D.6 globally-fixed K=3 PEAK thirteenths band, with C1+C2 environment staging against the surviving narrow sub-modes (D.2 heptagonal sevenths, D.3 D5h-pentagonal fifths). Original F-NQR-2 was ANTI_DIRECTION (sevenths beat fixed thirds). This is a NEW test; the original F-NQR-2 ANTI_DIRECTION verdict STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NQR-2-V2
  parent_test: F-NQR-2 (ANTI_DIRECTION, verdict preserved)
  reading_modes_tested:
    - D.6 globally-fixed K=3 PEAK thirteenths {0, 1/13, 4/13, 7/13, 1}
    - C1+C2 staging — D.2 heptagonal sevenths / D.3 D5h-pentagonal fifths sub-modes
  date: 2026-05-21
---

## Scope and motivation

F-NQR-2 (2026-05-21) tested NQR η at cipher-vocabulary fractions {0, 1/3, 1/2, 2/3, 1} across a 227-compound, 7-nucleus corpus. Verdict: ANTI_DIRECTION — cipher's fixed thirds lost to sevenths (89.4% vs 78.9%) and did not clear the random-rational null (p=0.10). The killer cluster was η≈1/7 (n=43), dominated by heptagonal pyrrole-type aromatic N-H.

The 2026-05-21 compass audit (`compass_audit_batch5_2026-05-21.md` §7) flagged F-NQR-2 RE-PASS-NEEDED with a viable corrected config. F-NQR-2 used a **single fixed fraction vocabulary with no environment conditioning and no K-cycle assignment** — violating catalog Part D (environment-conditional bands) and Part C1.1 (NQR environment symmetry is a Stage-1 read). The η≈1/7 cluster is exactly catalog D.2 (heptagonal C7v/D7 → sevenths). The corrected config: **D.6 globally-fixed K=3 PEAK thirteenths** as the dominant default, with C1+C2 staging exposing the surviving narrow environment-conditional sub-modes (D.2 heptagonal sevenths, D.3 D5h-pentagonal fifths).

This re-pass is a NEW pre-registered test. The original F-NQR-2 ANTI_DIRECTION verdict is NOT modified.

## Key question for F-NQR-2-V2

The original F-NQR-2 result located the heptagonal sevenths sub-mode but tested it as a fixed universal. F-NQR-2-V2 applies the corrected staging:

**Does globally-fixed D.6 K=3 PEAK thirteenths beat the original fixed thirds AND the fixed sevenths on the full 227-compound corpus, AND do the environment-conditional sub-modes (D.2 heptagonal→sevenths, D.3 D5h-pentagonal→fifths) hold up under proper C1+C2 staging?** The test is outcome-agnostic.

## Observable + data source

**Observable**: NQR asymmetry parameter η = |V_xx − V_yy| / V_zz, η ∈ [0,1], Mehring-Weil convention.

**Corpus (LOCKED — the original F-NQR-2 corpus, unchanged)**: n=227 compounds, 7 nuclei: ²H (n=21), ¹⁴N (n=43), ³⁵Cl (n=49), ⁶³Cu (n=31), ¹²⁷I (n=34), ¹³³Cs (n=23), ⁵⁹Co (n=26). Source file: `test_f_nqr_2_workdir/nqr_data_corpus_v2.py`. Primary references: Lucken 1969; Das & Hahn 1958; Semin et al. 1975; Chihara & Nakamura Landolt-Börnstein NQR vols; Cherubini & Bain 2003; Schempp & Bray 1968; Marino & Bray 1968; Edmonds 1977; Yamasaki et al. 1968; Bowmaker et al. 1985; Townes & Dailey 1949/1955; Cornwell 1962; Whitehead 1979; Pies & Weiss 1975; Plessis & Bain 2006; Yamabe et al. 1981; Endo et al. 1980; Hayashi & Hayamizu 1990; Wiench et al. 2006; Itoh et al. 1962; Spiess & Sheline 1970; Hartmann et al. 1973; Yamamoto et al. 1984; Khasanov et al. 2008.

## Pre-registered predictions (LOCKED before re-analysis)

### P1 — D.6 globally-fixed K=3 PEAK thirteenths band membership

D.6 band **{0, 1/13, 4/13, 7/13, 1}** beats both the original F-NQR-2 fixed thirds {0,1/3,1/2,2/3,1} and fixed sevenths {0,1/7,3/7,4/7,6/7,1} on the full 227-compound corpus, at ±0.05.

- **P1a (LOCKED)**: D.6 thirteenths match rate ≥ thirds match rate AND ≥ sevenths match rate at ±0.05.
- **P1b (LOCKED)**: D.6 thirteenths ≥70% at ±0.10.

### P2 — Construction-equality discrimination (prime-denominator null)

D.6 thirteenths beats random cipher-prime 5-frac vocabs (denominators {3,5,7,11,13}), 10,000 draws, at p<0.05, at ±0.05. (±0.05 chosen per the F-NQR-4 §8 lesson; ±0.10 is coverage-saturated.)

### P3 — C1+C2 environment staging

Stage 1 classifies each compound's environment symmetry: heptagonal (pyrrole-type aromatic N-H), D5h-pentagonal (pentagonal-bipyramidal / pentagonal-prismatic sites), trigonal, or other. Stage 2 applies — **with D.6 thirteenths as the global default** — the environment-conditional band:
- heptagonal subset → D.2 sevenths
- D5h-pentagonal subset → D.3 fifths
- all other → D.6 thirteenths

**P3 PASS**: the staged (per-environment) reading beats the single globally-fixed D.6 reading on aggregate match rate at ±0.05, AND the heptagonal subset reads D.2 sevenths above D.6 by ≥5 pts. (If no D5h-pentagonal subset exists in the corpus, P3 evaluates on the heptagonal sub-mode alone.)

## LOCKED verdict gates

- **VALIDATED**: P1a PASS AND P2 PASS AND (P1b OR P3 PASS).
- **INTERMEDIATE**: P1a PASS; P2/P1b/P3 partial.
- **ANTI_DIRECTION**: D.6 thirteenths WORSE than thirds OR sevenths on the corpus by >5 pts at ±0.05.
- **HONEST_NEG**: D.6 does not beat random prime-denominator 5-frac vocabs (p≥0.05) and staging delivers no clean sub-mode.

## Construction-equality nulls (LOCKED)

1. Alternative cipher bands: D.1 thirds, D.2 sevenths, D.3 fifths, D.6 thirteenths — at ±0.05 and ±0.10.
2. Random cipher-prime 5-frac vocab (q ∈ {3,5,7,11,13}), 10,000 draws.
3. Random non-cipher 5-frac vocab (q ∈ {4,6,8,9,10}), 10,000 draws.
4. Per-nucleus subset analysis (7 nuclei).
5. Per-environment (C1+C2 staging): heptagonal / D5h-pentagonal / trigonal / other subsets isolated; per-environment best band reported.
6. η=0 dominance control: re-run all comparisons on the non-zero subset (η ≥ 0.08) to confirm any D.6 advantage is not a zero-bin artefact.

## Discipline anchors

- `[Test Description First]`: locked pre-reg BEFORE re-analysis.
- `[Let the Data Speak]`: D.6, the sevenths sub-mode, and the fifths sub-mode may each validate or fail independently.
- `[[feedback_cipher_no_corrections]]`: D.6 band + environment-to-band rule locked from catalog before data.
- `[[feedback_falsifiers_are_direction_not_failure]]`.
- `[[constructive-band-reading]]`: environment-conditional band selection with D.6 as global default.
- Original F-NQR-2 ANTI_DIRECTION verdict preserved per re-pass Component 3.

## Status

PRE-REGISTERED 2026-05-21. Output report: `external_research/test_f_nqr_2_v2_2026-05-21.md`.
