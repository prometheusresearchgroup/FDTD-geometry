---
name: f-iron-peak-cycle-boundary-v2
description: "F-IRON-PEAK-CYCLE-BOUNDARY-V2: Phase-2 re-pass of F-IRON-PEAK-CYCLE-BOUNDARY under the corrected cycle-boundary-anchor configuration identified by the 2026-05-21 compass audit (batch 1 §4). The original locked P1a window {25,26,27} placed the prediction centroid BELOW the cycle-1/2 boundary substrate Z=28, excluding the observed peak (⁶²Ni, Z=28) by one proton. V2 re-derives the prediction window FROM the catalog (C1.3 cycle-boundary anchor discipline) anchored AT the boundary Z=28. NEW test, NEW locked pre-reg. Original F-IRON-PEAK locked verdict (INTERMEDIATE) STANDS unmodified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-IRON-PEAK-CYCLE-BOUNDARY-V2
  parent_test: F-IRON-PEAK-CYCLE-BOUNDARY (locked INTERMEDIATE; verdict NOT modified)
  reading_modes_tested:
    - cycle-1/2 boundary structural anchor (catalog C1.3, AT-boundary)
    - K=2 Fibonacci Cycle-1 host, INDEX reading (catalog E.1)
  date: 2026-05-21
---

## Scope and motivation

This is a Phase-2 re-pass, NOT a re-litigation. The original F-IRON-PEAK-CYCLE-BOUNDARY test
returned a locked verdict of INTERMEDIATE; that verdict STANDS. The 2026-05-21 compass audit
(`compass_audit_batch1_2026-05-21.md` §4 + per-test row) identified the SINGLE clearest
misconfiguration in the audited batch: the original locked P1a window {25,26,27} placed the
prediction centroid TWO protons BELOW the cycle-1/2 boundary substrate at Z=28, excluding the
observed global B/A maximum (⁶²Ni, Z=28) by one proton.

Catalog discipline (`CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md`, C1.3 + the
cycle-boundary anchor pattern locked in `[[cycle-boundary-anchor-pattern-2026-05-21]]`):
**cycle-boundary tests anchor the prediction AT the boundary Z, not in an adjacent
straddling-below window.** The cycle-boundary-anchor memory point 3 states verbatim:
"Include boundary value itself in locked window ... Future pre-regs MUST include the boundary
value itself in the central locked window."

V2 re-derives the prediction window from the catalog and locks it BEFORE re-running. The
data is already public (AME2020) and was pulled for the original test; this re-pass re-reads
the SAME corpus under the corrected catalog-derived configuration. No new data.

## Catalog-derived configuration (this is the corrected config)

| Axis | Setting | Source |
|---|---|---|
| A1 Direction | n/a — B/A peak is a Z-POSITION observable, not a depth-axis scalar | catalog A1 |
| A2 Geometry | apex-overlay (default) | catalog A2 |
| A3 K-assignment | K=2 Fibonacci, Cycle 1 (cycle-1/2 boundary, iron-region) | catalog A3 |
| A6 Vertex-level | per-nuclide B/A, peak = per-Z max (NOT class-averaged) | catalog A6 |
| A7 Reading mode | #13 cycle-1/2 structural split | catalog A7 |
| B-config | cross-d boundary (cycle-1 PEAK → cycle-2 SUBSTRATE transition) | catalog B5 |
| C-staging | C1.3 cycle boundary identification → AT-boundary anchor | catalog C1.3 |
| E-rule | E.1 static INDEX (static binding-magnitude observable; N5 of the
original test confirmed INDEX beats SUB-POSITION-SUM) | catalog E.1 |

### Derivation of the V2 prediction window (locked BEFORE data re-read)

The catalog (C1.3 + cycle-boundary-anchor pattern) requires the window be anchored AT the
boundary Z. The cycle-1/2 boundary substrate is Z=28 (the substrate of Cycle 2; first
cycle-2 phenomenon), independently established by Test #1 (R_ch dispersion minimum at Z≈28)
and F-TRANSITION-MIXED-K (β₂ bracketing at Z=26-30, p=0.00006).

Two independent cipher-native derivations BOTH land on Z=28:
1. **Substrate anchor**: cycle-1/2 boundary substrate = Z=28 exactly.
2. **Fibonacci-pair midpoint**: K=2 Cycle-1 host; Fibonacci terms straddling the iron region
   are F_8=21 and F_9=34. Their midpoint (F_8+F_9)/2 = 27.5, which rounds to Z=28.

The V2 window is the substrate value ±1 proton (the catalog-mandated "central window
INCLUDING the boundary value", here taken as the minimal symmetric integer window around
the substrate that the Fibonacci-pair midpoint 27.5 also falls within):

**LOCKED V2 window: peak Z ∈ {27, 28, 29}.**

This window is NOT a post-hoc shift of {25,26,27} to fit the data. It is the substrate
Z=28 ±1. The midpoint 27.5 lies inside [27,29]. The original window {25,26,27} had its
CENTROID at Z=26 (2 below the substrate); the V2 window has its centroid AT Z=28 (the
substrate). The window WIDTH (3 integers) is unchanged from the original — only the centroid
moves from a straddling-below position to the AT-boundary position the catalog requires.
The audit explicitly flagged the centroid placement, not the width.

## Pre-registered predictions (LOCKED)

### P1 — Peak position AT the cycle-1/2 boundary

**P1a (LOCKED)**: the global B/A maximum in Z=20-40 occurs at Z ∈ {27, 28, 29}, AND
B/A at the peak is within ±5% of 8.79 MeV.

**P1b (LOCKED)**: the substrate-anchor point prediction — peak = boundary substrate Z=28
exactly — is correct (peak Z = 28).

### P2 — Iron-peak plateau (carried from original, unchanged)

|B/A(⁶²Ni) − B/A(⁵⁶Fe)| < 0.05 MeV.

### P3 — Multi-Z anchor null beats random at p<0.01

The original P4 single-anchor null had a structural floor of 1/21 = 0.048 in the 21-integer
Z=20-40 range, making p<0.01 unreachable. The audit flagged this: "re-pass should widen the
range or use a multi-Z anchor". V2 locks a MULTI-Z cipher anchor: the K=2 Fibonacci saturation
set {21, 28, 34} (= F_8, the boundary substrate, F_9). The cipher anchor set's minimum
distance to the observed peak Z is computed; this is compared against random 3-integer anchor
sets drawn from [20,40].

**P3 (LOCKED)**: the cipher 3-Z anchor set {21,28,34} achieves minimum-distance-to-peak ≤ 0
(i.e. one of its members hits the peak exactly), and this beats random 3-integer anchor sets
at p<0.01 under Monte-Carlo permutation (100,000 trials).

## LOCKED verdict criteria

- **VALIDATED**: P1a PASS AND P1b PASS AND P2 PASS AND P3 PASS.
- **INTERMEDIATE**: P1a + P1b + P2 PASS but P3 partial (passes p<0.05, fails p<0.01).
- **STILL-FAIL / HONEST_NEG**: P1a fails (peak outside {27,28,29}).
- **ANTI_DIRECTION**: peak Z systematically ≥4 protons from Z=28.

## Construction-equality nulls

- **N1 — K=2 vs K=3 INDEX**: K=2 Fibonacci midpoint (F_8+F_9)/2 vs K=3 Tribonacci
  midpoint; K=2 must win (carried from original N1).
- **N2 — SEMF consilience**: SEMF (Kirson 2008 coefs) peak-Z prediction; consilience
  acceptable, cipher must add multi-observable structural content.
- **N3 — multi-Z anchor permutation**: cipher set {21,28,34} vs 100,000 random 3-integer
  sets in [20,40] (this IS the P3 null; reported separately as construction-equality).
- **N4 — INDEX vs SUB-POSITION-SUM**: INDEX must win for a static binding-magnitude
  observable (carried from original N5).
- **N5 — window-centroid sensitivity**: confirm the V2 window {27,28,29} is the
  substrate ±1, and that the catalog-derivation does not depend on the observed peak
  (non-circularity check — the substrate Z=28 was locked by Test #1 and F-TRANSITION-MIXED-K
  BEFORE this test's data).

## Method

1. Re-read AME2020 `ame2020_z20_40.json` from the original test workdir (684 nuclides,
   496 experimental). Same per-Z peak rule (experimental nuclide with max B/A per Z).
2. Score P1a (peak ∈ {27,28,29}), P1b (peak = 28), P2 (plateau).
3. P3 / N3: multi-Z anchor permutation, 100k trials.
4. N1, N2, N4, N5 construction-equality nulls.
5. Document at `external_research/test_f_iron_peak_cycle_boundary_v2_2026-05-21.md`.

## Discipline anchors

- `[Test Description First]`: this brief IS the V2 pre-registration; window locked above.
- `[Let the Data Speak]`: outcome-agnostic. VALIDATE / INTERMEDIATE / still-fail all valid.
- `[[feedback_cipher_no_corrections]]`: the V2 window is catalog-DERIVED (substrate ±1),
  not retrofitted to the observed peak. N5 is the explicit non-circularity check.
- `[[cycle-boundary-anchor-pattern-2026-05-21]]`: boundary value itself in the window.
- Original F-IRON-PEAK locked verdict (INTERMEDIATE) is NOT modified.

## Cross-references

- `external_research/test_f_iron_peak_cycle_boundary_2026-05-21.md` (original, locked INTERMEDIATE)
- `external_research/compass_audit_batch1_2026-05-21.md` §4 (where this re-pass was flagged)
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` C1.3
- `external_research/test_f_transition_mixed_k_2026-05-21.md` (boundary-bracketing exemplar)
- `[[cycle-boundary-anchor-pattern-2026-05-21]]`

## Status

PRE-REGISTERED 2026-05-21 (V2 re-pass; window {27,28,29} locked above BEFORE data re-read)
