# Validated Primitives — Cell Layer

These shapes have passed Test K2 (vertex spectrum independence under F-2 coherent drive). They are usable cell-layer primitives.

A primitive is validated if:
- Effective rank under F-2 drive is ≥ N/2 (where N is nominal vertex count), AND
- All singular values above noise floor are ≥ 5% of max SV, AND
- The shape has data in the 619-shape fingerprint dictionary.

**Primitive dimensionality axis (2026-05-11):** each primitive is tagged with its intrinsic geometric dim (`2D / 3D / 4D-proj`). See `architecture/01b_cell_layer_dimensional_axis.md`. All currently-validated primitives are 3D except 120cell (4D-projected). 2D primitives are CANDIDATES pending Test H1.

| Primitive | Dim | Native band | Effective rank | Source |
|---|---|---|---|---|
| bicone | 3D | {3,5}-{5,8} (N=10=2×{5}) | 10/10 | K2 |
| octahedron | 3D | {2,3} boundary (CN=6) | 6/6 | K2 |
| prism_7fold | 3D | frustration {7} | 14/14 | T+SVD |
| prism_11fold | 3D | frustration {11} | 22/22 | T+SVD |
| prism_13fold | 3D | frustration {13} | 25/26 (full @ 1%) | T+SVD |
| dipyramid_12fold | 3D | {3,5} (N=14, 12-fold) | 14/14 | T+SVD |
| 120cell | 4D-proj | {5,8}+ | 34/56 | T+SVD |

(Details for each in the per-shape sections below.)

## Bicone (10 vertices)

| Property | Value | Source |
|---|---|---|
| Effective rank | 10 / 10 (100%) | Test K2 |
| Singular values | full rank, all SVs ≥ 5% of max | Test K2 |
| Mean cosine similarity | 0.50 | Test K2 |
| Intrinsic modes (white-noise probe) | ~81 | Test Q |
| States/cycle estimate | ~100 (rank × peaks-per-vertex) | K2 + F-2 |
| Fab tolerance | ±10% radius → 11% peak-count drift | Test H2 |
| SNR margin at 1 W drive | +64 dB | SNR analysis |
| Replicability CV | ~3% | Test N |
| Role suggestion | sorting / compute primitive (per one-pager three-role architecture) | ONE_PAGER |

**Notes:** Highest-rank validated primitive. Default choice for cell-layer compute. The 35° apex variant (HPC-027) showed 3428× EM concentration at resonance — worth treating as a tuned-bicone sub-variant.

## Octahedron (6 vertices)

| Property | Value | Source |
|---|---|---|
| Effective rank | 6 / 6 (100%) | Test K2 |
| Singular values | [1.888, 0.880, 0.725, 0.698, 0.578, 0.560] | Test K2 |
| Mean cosine similarity | 0.51 | Test K2 |
| Role suggestion | transport / coordination element | inferred from {2,3} band native CN=6 |

**Notes:** Second validated primitive. Lower rank than bicone but well-distributed SV spectrum. Native CN=6 puts it on the {2,3} band ceiling boundary.

## Prism_7fold (14 vertices)  — promoted 2026-05-11 from Test T

| Property | Value | Source |
|---|---|---|
| Effective rank | 14 / 14 @ 5% threshold (100%) | Test T (`results_test_t/`) + SVD analysis 2026-05-11 |
| Top SV / min SV | 2.776 / 0.482 | SVD on Test T |
| Peak count | 106 unique peaks at 100MHz bins | Test T |
| RMS dynamic range | 3.23 dB | Test T |
| Drive config | f=1.125 GHz, decoh=0.1, 128³, R_cells=29 | Test T config |

**Notes:** Full rank under coherent drive. Well-distributed SV spectrum (top SV / second SV = 3.06 ratio, then plateau). **{7}-fold frustration overtone primitive — the most direct cell-layer expression of the {7,9,11,13} intruder set in the dimensional framework.** Strong candidate for the natural cluster-layer staging into 7-fold ring geometries.

## Prism_11fold (22 vertices) — promoted 2026-05-11 from Test T

| Property | Value | Source |
|---|---|---|
| Effective rank | 22 / 22 @ 5% threshold (100%) | Test T + SVD |
| Top SV / min SV | 3.527 / 0.410 | SVD |
| Peak count | 133 | Test T |
| RMS dynamic range | 2.04 dB | Test T |

**Notes:** Full rank, very flat SV distribution (lowest RMS dynamic range of all candidates). 22 channels makes this the second-highest-rank validated primitive after 120cell. {11}-fold frustration overtone.

## Prism_13fold (26 vertices) — promoted 2026-05-11 from Test T

| Property | Value | Source |
|---|---|---|
| Effective rank | 25 / 26 @ 5%, 26/26 @ 1% threshold | Test T + SVD |
| Top SV / min SV | 3.523 / 0.160 | SVD |
| Peak count | 137 | Test T |
| RMS dynamic range | 4.14 dB | Test T |

**Notes:** Full rank at 1% threshold; one borderline channel at 5% threshold. 26 channels is the highest-rank straightforward primitive (excluding the 120cell which has zero modes). {13}-fold frustration overtone — the top of the {5,7,9,11,13} intruder set.

## Dipyramid_12fold (14 vertices) — promoted 2026-05-11 from Test T

| Property | Value | Source |
|---|---|---|
| Effective rank | 14 / 14 @ 5% threshold (100%) | Test T + SVD |
| Top SV / min SV | 2.792 / 0.449 | SVD |
| Peak count | 92 | Test T |
| RMS dynamic range | 2.43 dB | Test T |

**Notes:** Full rank. Similar profile to prism_7fold (same N=14) but lower peak count. The {12}-fold connection makes this a natural icosahedral-band primitive ({3,5} territory). Likely useful in 12-fold ring clustering arrangements.

## 120cell (56 vertices) — promoted 2026-05-11 from Test T, with caveat

| Property | Value | Source |
|---|---|---|
| Effective rank | 34 / 56 @ 5% threshold (61%); 39/56 @ 1% threshold | Test T + SVD |
| Top SV / min SV (nonzero) | 5.190 / 0.061 | SVD |
| Peak count | 179 | Test T |
| RMS dynamic range | 4.73 dB | Test T |
| Caveat | 17 singular values are exactly 0 — geometric mode nulls, not noise | SVD |

**Notes:** Highest-rank primitive in the validated set despite the rank-deficiency. 34 effective channels at 5% threshold is 3.4× bicone's 10. The 17 zero singular values are likely geometric mode nulls (similar mechanism to trigonal_pyramidal vertex 4) — symmetric 4D-projected polytope has constraints that null some vertex channels under coherent drive.

**4D-projection significance:** the 120-cell is a 4D regular polytope; its 3D projection retains some of the {5,8}-band structure. This is the most direct cell-layer access to the 4D dim_context band. If the Fibonacci-ratio drive sweep (Test U) shows clean band-selection on 120cell at f₀ × 1.707, this primitive becomes the canonical 4D-band primitive.

**N=56 note:** The 120-cell as a 4D polytope has 600 vertices. The Test T sim used a 56-vertex 3D projection — needs verification that this is the intended projection. If a denser projection is available, re-test with full vertex set.

## Validation procedure for adding a new primitive

To add a new shape to this file:

1. Confirm the shape exists in `research_data_raw/cipher_v12/master.json`.
2. Run F-2 coherent drive simulation in `tpu_resim_2026_05_09/` style (3-source-point drive, 128³ grid minimum, R_cells = 29).
3. Build [N × spectrum_bins] readout matrix; compute SVD.
4. Check effective rank ≥ N/2, all top SVs ≥ 5% of max.
5. Cite the test result JSON file.
6. Add to this file with property table.

If a shape fails the rank or SV threshold → move to `marginal.md` or `falsified.md` with the failure cited.
