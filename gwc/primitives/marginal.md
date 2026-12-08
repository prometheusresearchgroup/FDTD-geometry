# Marginal Primitives — Cell Layer

These shapes are partially validated. They have non-trivial rank under F-2 drive but with caveats (degenerate vertices, narrow operating range, or untested at standard grid). Usable with explicit acknowledgment of their limitations.

## Trigonal Pyramidal (4 nominal / 3 effective vertices)

| Property | Value | Source |
|---|---|---|
| Effective rank | 3 / 4 (75%) | Test K2 + Test P |
| Singular values | [1.540, 1.234, 0.324, **0.020**] | Test K2 |
| 4th vertex | true geometric mode node, confirmed float64 | Test P |
| Fingerprint distance / vertex | 1.57 / effective vertex (vs bicone's 1.0) | Test P |

**Notes:** Vertex 4 sits at a geometric mode null, not a noise floor. Float64 re-run confirmed RMS 1.1e-8 there is real geometric zero, not numerical artifact. Patent 7's linear-scaling claim cannot use this shape cleanly because the effective-vertex-count framing breaks linearity. Usable as a 3-channel primitive with the 4th vertex acknowledged as a permanent null.

## Antiprism_8fold (16 vertices) — marginal 2026-05-11 from Test T

| Property | Value | Source |
|---|---|---|
| Effective rank | 2 / 16 @ 5% threshold (12.5%); 8 / 16 @ 1% threshold | Test T + SVD 2026-05-11 |
| Top SV / 2nd SV | 3.975 / 0.350 | SVD |
| RMS dynamic range | 11.15 dB | Test T (highest in candidate set — one vertex dominates) |
| Peak count | 74 (lowest in candidate set) | Test T |

**Notes:** Marginal primitive. One dominant SV plus a long tail of small SVs. Practically a 2-channel primitive at the 5% threshold, 8-channel at the 1% threshold. Strong vertex dominance pattern suggests symmetry-breaking under coherent drive.

**Pattern:** The {8}-fold (even N=8 antiprism) is the ONLY candidate in Test T's wider vocabulary that fails full-rank. All odd-N frustration overtone primitives (prism_7, prism_11, prism_13) and dipyramid_12 (which has 12-fold symmetry, native {3,5}-band) achieve full rank. {8}-fold is in the "non-frustration" zone — it's neither a clean Fibonacci ratio nor a frustration overtone. Suggests cell-layer primitives outside the {5,7,9,11,13} frustration set and the {2,3,5,8,13} Fibonacci set may be inherently degenerate.

This is one data point but it tracks the dimensional-framework prediction. Worth confirming with more even-N primitives (square antiprism, hexagonal antiprism) before stating as a pattern.

## Test T wider-vocabulary candidates — STATUS UPDATE 2026-05-11

All 6 candidates SVD-analyzed and promoted:
- ✓ prism_7fold → validated (rank 14/14)
- ✓ prism_11fold → validated (rank 22/22)
- ✓ prism_13fold → validated (rank 25/26 at 5%, 26/26 at 1%)
- ✓ antiprism_8fold → marginal (rank 2 at 5%, dominant SV)
- ✓ dipyramid_12fold → validated (rank 14/14)
- ✓ 120cell → validated with caveat (rank 34/56 at 5%, 39/56 at 1%)

## Sphere baseline (Test R)

Sphere control was run (`results_test_r/`) to test whether vertex count matters for distinguishability. Result: TBD (file size 2.6KB, content not yet read into canonical state).

If sphere has comparable distinguishability to polyhedral cavities, the "vertex count is the primary capacity proxy" claim weakens — and the cell layer might be richer than vertex-count framing suggests. Worth reading the result into this file.

## Real asymmetric bicone (Test S)

`results_test_s/` ran a true asymmetric bicone (h₁ ≠ h₂) to test the original Patent 5 claim that an asymmetric variant adds primitive vocabulary. The `bicone_asymmetric` entry in `cipher_candidate_verts.json` was a data bug (identical to bicone). Test S used a properly asymmetric geometry. Result: TBD (2.5KB result file not yet read).

If the asymmetric variant produces a measurably distinct fingerprint family from the symmetric bicone, it's a real second primitive in the bicone family. If not, drop it.
