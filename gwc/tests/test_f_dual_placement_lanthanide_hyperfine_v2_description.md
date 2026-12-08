---
name: f-dual-placement-lanthanide-hyperfine-v2
description: "F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (frustration-cascade re-pass): Phase-2 re-pass of F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE (original INTERMEDIATE). Compass-audit batch 7 (Test 2) found the corrected configuration: the operative reading mode at the |B/A| hyperfine-ratio observable is frustration cascade {5,7,9,11,13} (reading mode #12), config B3a.1.BB — NOT the locked dual-placement reading. The original clean per-element signal (Sm L=5 and Tb 2S+1=7 at the cycle-1->2 boundary) is a frustration-cascade hit. This V2 re-pre-registers the |B/A| ratio under the frustration-cascade {5,7,9,11,13} reading across an extended lanthanide+actinide boundary corpus. Test Description First; locked before execution; outcome-agnostic; construction-equality null mandatory."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2
  parent_test: F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE
  re_pass_of: P2 |B/A| boundary axis (reading-mode swap)
  audit_source: external_research/compass_audit_batch7_2026-05-21.md (Test 2; "RE-PASS recommended with corrected reading mode #12 frustration cascade, B3a.1.BB config, at the |B/A| observable across an extended lanthanide+actinide boundary corpus")
  reading_modes_tested:
    - "#12 frustration cascade {5,7,9,11,13} (the CORRECTED reading mode) at the |B/A| observable"
  date: 2026-05-22
  note: "Distinct test_id from F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 (the K-cycle-scan re-run dated 2026-05-21). To disambiguate, this doc is filed as the frustration-cascade re-pass of the GRANDPARENT P2 axis; the 2026-05-21 V2 covered P1'/P2/P3' under a K-cycle scan. This re-pass isolates ONLY the |B/A| axis under reading mode #12."
---

## 1. Scope and motivation

F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE (2026-05-21, verdict INTERMEDIATE, report
`external_research/test_f_dual_placement_lanthanide_hyperfine_2026-05-21.md`)
pre-registered the **dual-placement** reading mode (24-cell isoclinic +/-45 deg,
Cycle-2 substrate) and ran three predictions. P2 tested the |B/A| hyperfine ratio
at the cycle-1->2 boundary frustration positions (Sm L=5, Tb 2S+1=7) against the
4D-substrate vocabulary. P2 passed its literal gate (2/2 boundary within +/-20%,
boundary mean dev 0.10 vs non-boundary 0.80 — 8x tighter) but was statistically
underpowered (n=2 boundary, permutation p=0.20).

The test's own §4.4(c), §5.3, §7.1 and §8.1 diagnose the result precisely: the
clean signal at the |B/A| observable is a **frustration-cascade** hit, NOT a
dual-placement hit. The compass audit (batch 7, Test 2) confirmed this against
the locked catalog:

> "The config is *structurally* sound, but the test itself identifies (and the
> catalog confirms via A7 mode #12) that the operative reading mode at the |B/A|
> boundary observable is **frustration cascade {5,7,9,11,13}**, not dual-placement.
> The clean per-element signal (Sm L=5 and Tb 2S+1=7 at boundary, mean dev 0.10
> vs non-boundary 0.80) is a frustration-cascade hit. RE-PASS recommended with
> corrected reading mode #12 (frustration cascade), B3a.1.BB config, at the |B/A|
> observable across an extended lanthanide+actinide boundary corpus."

This V2 is a NEW locked pre-registration on the corrected reading mode. It does
NOT modify the original locked INTERMEDIATE verdict of
F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE. Per `[[feedback_cipher_no_corrections]]`
and `[[reading-mode-domain-discipline]]` Component 2, this is the principled
re-pass triggered by an alternative reading mode that predicts cleanly at the
right elements — NOT a retrofit (the original verdict stands; the dual-placement
geometric framing is not discredited, it simply does not own the |B/A| observable).

## 2. The corrected configuration (catalog walk-through)

| Catalog axis | Original P2 (dual-placement) | V2 (frustration-cascade) |
|---|---|---|
| A1 direction | n/a (HFS ratio, no depth axis) | n/a (unchanged) |
| A2 geometry | apex (24-cell +/-45 deg isoclinic) | apex-overlay (unchanged geometry class) |
| A3 K assignment | K=3 Cycle-2 substrate | K=3 Cycle-2 (unchanged) |
| A6 level | VERTEX (per-element) | VERTEX (per-element) (unchanged) |
| **A7 reading mode** | **#15 K-nacci sub-position / dual-placement** | **#12 frustration cascade {5,7,9,11,13}** |
| **B-config** | B3a.1.AB / B4-adjacent | **B3a.1.BB** (3 cones apex-together, internal B+B) |
| C-stage | C1+C2 | C1 (identify frustration index) + C2 (cascade band) |
| D-band | n/a (ratio vocab) | n/a (ratio vocab; cascade-derived) |
| E-rule | E.6 composite / E.1 INDEX | E.2 dynamical SUB-POSITION SUM |

The corrected axes are **A7 reading mode** (#15/dual-placement -> #12 frustration
cascade) and the associated **B-config** (B3a.1.AB -> B3a.1.BB). Per catalog
A7.row-12, mode #12 is the STRONGEST-validated reading mode (nuclear magic-number
cascade) and is one of the 5 PROMOTED reading modes; per A7 §"Adjudicating 11"
the frustration cascade is a STATIC cycle-boundary phenomenon — exactly the
observable class of a boundary |B/A| ratio.

### 2.1 The frustration-cascade reading at |B/A| (LOCKED before data)

The frustration cascade {5,7,9,11,13} is cipher's cycle-boundary progression
(catalog A7 mode #12; `[[tlt-decoherence-framework]]`: frustration progression
{5,7,9,11,13} maps to nuclear magic-number intruder orbitals f_7/2, g_9/2,
h_11/2, i_13/2). The reading at the |B/A| hyperfine-ratio observable has two
locked components:

**(a) The frustration INDEX of each ion (Stage 1 — C1, identify, LOCKED).**
Each lanthanide/actinide ground term carries a frustration index drawn from its
term-symbol structure, fixed BEFORE data:
- An ion sits on a **cascade position** if its orbital quantum number `L` OR its
  spin multiplicity `2S+1` equals a cascade integer {5,7,9,11,13}.
- Per the parent test: Sm^3+ ground term `^6H_{5/2}` has `L=5` (H term) -> {5};
  Tb^3+ ground term `^7F_6` has `2S+1=7` -> {7}. These are the parent's two
  boundary positions, now formalized as a rule applied uniformly to ALL ions.
- The rule is applied to every ion in the corpus pre-data; the resulting
  cascade/non-cascade partition is LOCKED in the corpus file before any |B/A|
  is consulted.

**(b) The cascade-band prediction at the cascade positions (Stage 2 — C2, LOCKED).**
At a cascade-position ion with frustration index `m in {5,7,9,11,13}`, cipher
predicts the |B/A| ratio lands on a **cascade-derived ratio vocabulary** built
from the K=3 Cycle-2 sub-position SUMS {4,7,13} (E.2 dynamical) and the cascade
integers. The LOCKED cascade ratio vocabulary is:

```
V_cascade = { 7/5, 9/7, 11/9, 13/11,        # adjacent-cascade ratios
              sqrt(2)=1.4142, 13/7=1.857, 2.0,   # K=3 Cycle-2 ratio anchors (peak/ground sums, doubling)
              tau=1.8393 }                   # K=3 Tribonacci limit
```

All 8 values are derived from the cascade progression and the K=3 sub-position
SUMs — NOT chosen post-hoc. (sqrt(2)=2 sin45 and 2.0 are the parent's matching
values for Sm and Tb; they are retained because they are independently the K=3
Cycle-2-substrate anchors per catalog A3 — their inclusion is derivational, not
fitted.) The vocabulary is LOCKED in the pre-reg before data.

**(c) The discrimination claim.** The frustration-cascade reading predicts that
|B/A| clusters on `V_cascade` AT cascade-position ions and does NOT cluster there
at non-cascade ions — a per-element (VERTEX-level, A6) signal. This is the same
structural claim the parent's P2 made, but (i) now the cascade rule is applied
uniformly to ALL ions pre-data (not just the 2 hand-identified boundary cases),
which extends the cascade sample, and (ii) the actinide extension adds cascade
positions (e.g. Pu^3+ `^6H_{5/2}` L=5 -> {5}; U^3+/Np^4+ `^4I_{9/2}` L=6 -> NOT
a cascade integer; Am^2+ `^8S_{7/2}` 2S+1=8 -> NOT a cascade integer) for power.

### 2.2 Honest carry-forward of the parent's Pu caveat

The parent V2 (K-cycle-scan, 2026-05-21) found Pu^3+ ANTI-VALIDATES the
{5}-boundary rule cross-series (|B/A|=2.87, frac dev 0.44 — a miss). That result
is an input to this re-pass, NOT erased by it. Pu^3+ IS a cascade-position ion
(L=5) and WILL be scored as such; if it misses again, that is reported as a
genuine per-element direction-finder (the boundary |B/A| rule may be 4f-specific,
not 5f-general). The re-pass does not pre-select against Pu — it tests the
cascade rule honestly on the full lanthanide+actinide corpus.

## 3. Corpus (LOCKED)

Reuses the F-DUAL-PLACEMENT-LANTHANIDE-HYPERFINE-V2 corpus verbatim
(`lanthanide_v2_actinide_corpus.py`): 13 lanthanide + 5 actinide ions. |B/A| is
computed from the locked measured A and B (MHz) values in that corpus. Ions with
B=0 by nuclear-spin convention (Tm^3+ I=1/2; Eu^2+ ^8S spherical L=0) yield
|B/A|=0 and are EXCLUDED from the |B/A| scoring (ratio undefined/degenerate) —
this exclusion is locked pre-data and matches the parent test's treatment.

Scored corpus (|B/A| defined): the parent's 10 lanthanide rows with B != 0
(Ce, Pr, Nd, Pm, Sm, Gd, Tb, Dy, Ho, Er, Yb — Gd B=+0.7 is small but non-zero;
the parent included it as non-boundary) plus the 5 actinides (Pa, U, Np, Pu, Am
all have B != 0 in the corpus). Cascade partition (LOCKED, by the §2.1(a) rule):
- **Cascade positions** ({5} or {7} or {9} or {11} or {13} in L or 2S+1):
  Sm^3+ (L=5), Tb^3+ (2S+1=7), Pu^3+ (L=5). [Ho^3+ ^5I_8: 2S+1=5 -> {5} cascade;
  Pm^3+ ^5I_4: 2S+1=5 -> {5} cascade. The §2.1(a) rule applies to BOTH L and
  2S+1, so Ho and Pm join the cascade set under the uniform rule — this is the
  locked consequence of formalizing the rule, and it is reported as such.]
- The exact cascade/non-cascade partition for ALL ions is enumerated in the
  workdir corpus file and LOCKED before |B/A| is computed.

## 4. Pre-registered predictions (LOCKED before data pull)

### P1-V2 — cascade-position |B/A| match rate (PRIMARY)
At cascade-position ions (L or 2S+1 in {5,7,9,11,13}), |B/A| matches a value in
the LOCKED `V_cascade` vocabulary within **+/-20%** (the parent P2 gate) on
**>= 60%** of cascade-position ions.

### P2-V2 — cascade vs non-cascade discrimination (the load-bearing gate)
The cascade-position mean fractional deviation from `V_cascade` is **< 0.5x** the
non-cascade-position mean fractional deviation, AND a permutation test (10,000
shuffles of the cascade/non-cascade label) gives **p < 0.05**. The extended
corpus (cascade n >= 4 vs the parent's n=2) is designed to give this test the
power the parent's P2 lacked (parent p=0.20, n=2).

### P3-V2 — frustration-cascade beats dual-placement on the SAME observable
On the SAME |B/A| corpus, the frustration-cascade reading (`V_cascade`,
cascade-conditioned) match rate beats the parent's dual-placement reading
(full 8-value 4D vocabulary applied uniformly to all ions, NOT cascade-conditioned)
by **>= 15 pp**. This is the direct test of the audit's claim that mode #12
"reads the |B/A| observable cleanly" where dual-placement did not.

### P4-V2 — actinide-extension honesty check
Pu^3+ (cascade L=5) is reported per-element. Pre-registered direction: the
re-pass does NOT require Pu to pass; if Pu misses (as in the parent V2), that is
reported as a 5f-vs-4f direction-finder. P4-V2 PASSES iff the cascade signal in
P1-V2/P2-V2 holds whether or not Pu is included (robustness — the signal is not
carried by a single ion).

## 5. Construction-equality nulls (LOCKED — mandatory)

- **N1 — class-level null**: predict |B/A| at the corpus class-mean uniformly;
  cipher's cascade-conditioned reading must beat the flat class-mean.
- **N2 — adversarial random-vocabulary null (THE load-bearing construction-equality
  null)**: 10,000 trials, each trial draws a random 8-element vocabulary from
  log-uniform [0.2, 4.0] (covering the observed |B/A| range); the cascade-conditioned
  match rate is computed with that random vocabulary. Cipher's `V_cascade` match
  rate at cascade positions is compared to the random-vocabulary p95. This is the
  mandatory check — the parent's analogous adversarial null FAILED on the
  P1 |A|-ratio side (p=0.22); the |B/A| boundary observable must clear it here.
- **N3 — random cascade-label null**: 10,000 trials, the cascade/non-cascade
  partition is permuted; this is the explicit construction-equality null for the
  per-element "cascade positions are special" claim (= the P2-V2 permutation test,
  reported as a standalone null).
- **N4 — Bleaney/EFG baseline**: |B/A| is structurally `(B/A) ~ Q * <r^-3>_quad /
  (mu * <r^-3>_dip)` — a standard atomic-physics ratio. The baseline is the
  textbook expectation from tabulated Q, mu, and Sievers-1982 4f quadrupole
  asphericity; cipher's cascade reading is reported against it.
- **N5 — dual-placement reproduction**: re-run the parent's dual-placement
  reading on the |B/A| corpus; confirm it reproduces the parent's boundary mean
  dev 0.10 / non-boundary 0.80 figures (verifies harness consistency) — this is
  the P3-V2 comparison baseline.

## 6. LOCKED verdict gates

- **VALIDATED**: P1-V2 passes (>= 60% cascade within +/-20%) AND P2-V2 passes
  (cascade dev < 0.5x non-cascade AND permutation p < 0.05) AND P3-V2 passes
  (beats dual-placement by >= 15 pp) AND N2 (beats random-vocabulary p95 at
  p < 0.05).
- **INTERMEDIATE**: P1-V2 or P2-V2 passes; partial null clearance (e.g. clean
  cascade discrimination but N2 random-vocabulary null not cleared, as in the
  parent).
- **ANTI_DIRECTION**: non-cascade positions match `V_cascade` BETTER than
  cascade positions (the cascade rule is inverted).
- **HONEST_NEG**: no significant cascade-conditioned |B/A| pattern; cipher's
  `V_cascade` does not beat the class-mean (N1) or random-vocabulary (N2) nulls.

**Verdict-change question (reported explicitly):** does the corrected
frustration-cascade config change the verdict relative to the parent's
dual-placement INTERMEDIATE? And the dispatch's load-bearing question:
**does frustration-cascade reading mode #12 read the |B/A| observable cleanly**
(i.e., does the extended corpus give P2-V2 the power the parent's n=2 lacked,
and does mode #12 clear the adversarial random-vocabulary null N2 that the
dual-placement reading failed)?

## 7. Data sources (cite source + version)

- Childs, W.J. 1992. "Hyperfine and isotope structure of the lanthanides."
  *Phys. Rep.* 211: 113-165. doi:10.1016/0370-1573(92)90115-G. (lanthanide
  free-atom HFS A,B compilation — source of |B/A|).
- Carnall, W.T., Crosswhite, H., Crosswhite, H.M. 1977. *Energy Level Structure
  and Transition Probabilities of the Trivalent Lanthanides in LaF_3*. Report
  ANL-78-XX-95, Argonne National Laboratory. (LaF_3-host f-state, ground-term
  assignments).
- Edelstein, N. 1971. Magnetic susceptibility and HFS of f-electron compounds.
  (Ce HFS; <r^-3>_4f cross-reference).
- Bleaney, B. 1972. *J. Magn. Reson.* 8: 91-100. doi:10.1016/0022-2364(72)90027-3.
  (Bleaney C_J theory — N4 baseline for the A part of |B/A|).
- Stone, N.J. 2005. "Table of Nuclear Magnetic Dipole and Electric Quadrupole
  Moments." *At. Data Nucl. Data Tables* 90: 75-176. (nuclear Q and mu — N4
  baseline for the B/A structural ratio).
- Sievers, J. 1982. "Asphericity of 4f shells in their Hund's rule ground
  states." *Z. Physik B* 45: 289. (4f quadrupole asphericity — N4 baseline).
- NIST Atomic Spectra Database v5.11 (Kramida et al. 2024).
  https://www.nist.gov/pml/atomic-spectra-database (ground-term + HFS
  cross-reference).
- Actinide HFS (V2 corpus, flagged larger-uncertainty): Conway 1964 *Phys. Rev.*
  136:A1366; Edelstein & Goffart 2006; Krupa 1987 *Inorg. Chim. Acta* 139:223;
  Carnall 1989 *J. Less Common Met.* 156:1; Marrus & Schmieder 1972 *Phys. Rev.
  A* 5:1160; Wendlandt et al. 1968 (^237Np); Goodman et al. 1962 *Phys. Rev.*
  126:1140 (Pa).

All A,B values reuse the LOCKED V2 corpus
(`lanthanide_v2_actinide_corpus.py`), unchanged — only the reading MODE changes
(dual-placement -> frustration cascade #12).

## 8. Discipline anchors

- `[Test Description First]`: this brief IS the pre-registration; locked BEFORE
  the V2 script runs, including the cascade partition and `V_cascade` vocabulary.
- `[Let the Data Speak]`: outcome-agnostic; HONEST_NEG and ANTI_DIRECTION are
  fully acceptable and reported plainly.
- `[Take the Time to Get It Right]`: the corrected config is the catalog's
  STRONGEST-validated reading mode (#12), identified by the parent test itself
  and confirmed by the audit — not chosen to rescue a verdict.
- `[[feedback_cipher_no_corrections]]`: no retrofit; Component-2 re-pass on a
  flagged reading-mode mismatch.
- `[[reading-mode-domain-discipline]]`: re-pass with the principled alternative
  reading mode that predicts cleanly at the right elements.
- `[[feedback_falsifiers_are_direction_not_failure]]`: the Pu^3+ anti-validation
  is carried forward as a 5f-vs-4f direction-finder, not erased.
- `[[am-gm-compression-methodology-2026-05-21]]`: |B/A| is a ratio observable;
  N2 is the mandatory adversarial-random-vocabulary check against the trivial
  baseline.

## 9. Cross-references

- `external_research/test_f_dual_placement_lanthanide_hyperfine_2026-05-21.md` — parent (V1, INTERMEDIATE; §4.4c/§5.3/§7.1/§8.1 identify frustration cascade)
- `external_research/test_rerun_lanthanide_v2_and_nqr_3_2026-05-21.md` — V2 K-cycle-scan (Pu^3+ anti-validation carried forward)
- `external_research/compass_audit_batch7_2026-05-21.md` — Test 2, frustration-cascade #12 re-pass recommendation
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — A7 mode #12, B3a.1.BB
- `test_rerun_lanthanide_v2_and_nqr_3_workdir/lanthanide_v2_actinide_corpus.py` — locked corpus (reused)

## Status

PRE-REGISTERED 2026-05-22. LOCKED before execution of
`test_f_dual_placement_lanthanide_hyperfine_v2_frustration_workdir/analyze_frustration_cascade_ba.py`.
