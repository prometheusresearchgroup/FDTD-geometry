# A6 — F-CYM-1b heptagon angular-peak preservation (regression gate)

## Citation (internal)

F-CYM-1b validated result (3/3 PASS), pre-registered + verified
2026-04-XX. Verdict file:
`external_research/test_f_cym_1b_sim_workdir/verdict.json` (located in
the GWC tree, NOT a paywalled paper — this is an internal regression
gate).

## What was validated originally

Under the existing P1 + edge-clamped FEM solver, the heptagon's 7-fold
modes' angular peak positions matched `canonical_pts_regular(7)` (the
exact 7 equally-spaced angular positions) with a residual margin
**~24 000× tighter than the random / Fibonacci-spiral nulls.** (The
A6 research note §4.3 quotes "~11000×" as the historical figure; the
verdict.json shows ~24 000× for the membrane formulation; both numbers
are well above the ≥ 1000× regression gate.)

From `verdict.json` (membrane formulation):
- `cipher_canonical_pts_7_med_deg`: **0.000672°** (the test signal vs
  the canonical-7 grid)
- `fibonacci_spiral_med_deg`: 16.776°
- `random_uniform_med_deg`: 15.675°
- **Ratio (Fibonacci null / cipher-7) ≈ 24 957×** (~25 000×)
- **Ratio (random null / cipher-7) ≈ 23 318×** (~23 000×)

For the **clamped** formulation (the one A6 changes):
- `cipher_canonical_pts_7_med_deg`: **0.001413°**
- `fibonacci_spiral_med_deg`: 16.777°
- **Ratio (Fibonacci / cipher-7) ≈ 11 879×** (~11 900×) — matches the
  research-note "~11 000×" figure.

## Transcription status

**`complete`** — internal verdict.json on disk.

## Pass criterion (Phase-1 spec gate 3)

Re-run F-CYM-1b at `n_sides=7, formulation='plate_clamped',
element_order='HCT'` and confirm:

- Angular-residual margin against Fibonacci/random nulls is **≥ 1000×**
  (regression on the original ~11 900× — A6 should preserve or improve).

## Why this regression gate is preserved under A6

Per A6 research note §4.3: angular peak positions are determined by the
*symmetry* of the domain (D₇ for the heptagon), not by the absolute
frequency. A C¹ element will move the absolute eigenvalues but cannot
change which m-fold modes exist (group theory) nor their angular phases
(boundary discretisation). So the F-CYM-1b angular discriminator should
remain ≥ 1000× tight under HCT.

## Honesty caveats

- This is a **regression** gate, not a precision physics gate. It exists
  to ensure A6 doesn't break the existing F-CYM-1b finding.
- Pass criterion is the MARGIN (ratio between cipher-7 residual and null
  residual). The harness asserts this ratio crosses 1000×, not absolute
  cipher-7 residual.
- The "1000×" gate is well below the historical 11 900× — even
  substantial element-upgrade-driven shift would still pass.

## Pre-registered tolerance

≥ 1000× ratio (Fibonacci-null median / cipher-7 median).
