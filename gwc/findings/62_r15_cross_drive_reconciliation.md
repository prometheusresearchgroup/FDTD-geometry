---
name: 62-r15-cross-drive-reconciliation
description: "R-15 v2 ran on the T-13 pilot (756 configs, 9 shapes × 4 K-nacci drive contexts × 21 decoh) using cross-drive pairs within the same shape so F_ratio ≠ 1 for the first time. Overall Spearman ρ(Δφ, Δθ_spiral) = −0.163 → FALSIFIED (signed). But |ρ| on absolute angles = 0.679 overall and 0.792 for K=2 vs K=5 → magnitudes reconcile, signs do not. K=2 vs K=3 is PARTIAL anti-correlated (ρ = −0.468), K=2 vs K=5 and K=2 vs K=8 falsified on signed but reconciled-magnitude. Reconciliation strengthens monotonically with decoh: |ρ| 0.24 → 0.70 → 0.83 (low → mid → high). Per-shape highly heterogeneous (Cuboctahedron 2-vs-3 ρ = −0.92; Tetrahedron 2-vs-8 ρ = +0.81; 16cell degenerate)."
metadata:
  date: 2026-05-15
  type: analysis_finding
  status: HONEST_NEGATIVE_partial
  related_research: [R-15, R-12, R-14, T-13]
  verdict: FALSIFIED_signed_RECONCILED_magnitude
  spearman_rho_overall_signed: -0.1629
  spearman_rho_overall_absolute: 0.6788
  n_pair_rows: 567
---

## Summary

R-15 hypothesis (`physics/coupling_angles_reconciliation.md`): the phase angle Δφ from FDTD-measured cavity response and the spiral angle Δθ_spiral from C_potential's K-nacci pitch (R-12 + R-14) are the same coupling-angle expressed in different coordinates, modulo a topology-dependent transformation. Should give Spearman ρ ≥ 0.7.

**Verdict on the strict R-15 statement (signed angles): FALSIFIED.** Overall ρ_spearman = −0.163. The two angles do **not** track each other monotonically in sign.

**Verdict on a softened R-15 (magnitude alignment): PARTIAL RECONCILIATION.** |ρ|(|Δφ|, |Δθ_spiral|) = 0.679 overall; reaches 0.792 for the K=2 vs K=5 cross-drive pair and 0.833 in the high-decoh slice (dc 14-20). The spiral metric appears to predict the *amount* of phase rotation correctly, but the **sign of the phase shift** is set by something the spiral metric does not see — drive context (K-arity) or topology, or both.

This is a load-bearing constraint: the C_potential framework as a pure logarithmic spiral cannot recover the sign of the bonding/antibonding phase from F_TRUE_B/F_TRUE_A alone. The two coupling-angle definitions in R-12 are NOT redundant; their decomposition (Δθ_spiral as magnitude axis, sign-of-Δφ as an independent axis) survives as the operative framework. This is a constructive falsification, not a refutation of the spiral construction itself.

## Reproducibility table

| Parameter | Value |
|---|---|
| Data source | `cipher_v12/fdtd_results_t13_pilot/` (BOX-2 178.105.112.40) |
| Shape ids | 0003 (Tetrahedron), 0006 (Octahedron), 0008 (Pentagonal Bipyramid), 0011 (Square Antiprism), 0016 (Icosahedron), 0017 (Cuboctahedron), 0018 (Heptagonal Prism), 0414 (16cell), 0584 (tetra_sp3_distorted) |
| Drive contexts | drive_idx 0 (K=2, ratio=1.000), 1 (K=3, τ=1.839), 2 (K=5, τ=1.966), 3 (K=8, τ=1.996) |
| Decoherence steps | 21 steps: 0.10, 0.12, …, 0.50 (linear 0.02 spacing) |
| K pairs compared | (d0, d1) = K=2 vs K=3; (d0, d2) = K=2 vs K=5; (d0, d3) = K=2 vs K=8 |
| Total configs in pilot | 9 × 4 × 21 = **756** |
| Total (d0, dN) pair rows analyzed | 9 × 3 × 21 = **567** |
| Grid | 128³, dx ≈ 1.72 mm, cavity radius 0.05 m (T-13 producer convention) |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` (phase-preserving) |
| Probes per config | 4 internal vertex probes, 3 E-field components each → 12 complex amplitudes per freq bin |
| Spectrum length | 751 freq bins (5 MHz – 25 GHz approx, per T-13 producer) |
| Producer script | `/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` |
| Analysis script | `scripts/r15_reconcile_phase_spiral_angles_v2.py` |
| τ_K table | `physics/knacci_rg_flow_results.json` (R-14, 50dps precision) |
| Verdict thresholds | reconciled: \|ρ\| ≥ 0.7 ; partial: 0.3 ≤ \|ρ\| < 0.7 ; falsified: \|ρ\| < 0.3 |

## Method definitions

### Δφ (FDTD-measured phase angle)

For each (shape_id, decoh_idx) tuple, both runs share probe geometry (same shape, same producer).

```
spec_d* = np.load('vert_spec_E_complex.npy')      # shape (4, 751, 3) complex64
mag_d*  = |spec_d*|.sum(axis=(probes, components)) # collapse to (751,)
mag_d*[0] = 0                                     # drop DC bin per gotcha_DC_collapse
peak_idx_d* = argmax(mag_d*)
F_d* = freqs[peak_idx_d*]
phase_d* = arg( mean_{probes, components} ( exp(i · arg(spec_d*[:, peak_idx_d*, :])) ) )   # circular mean
Δφ = wrap_pi( phase_dN − phase_d0 )
```

i.e. the **circular-mean phase across all 12 (probe × component) channels** at each run's own dominant peak bin, differenced across drive contexts.

### Δθ_spiral (R-12 spiral angle from K-nacci pitch)

```
τ_K_N = knacci_rg_flow_results['per_K'][str(K_N)]['tau_K']    # K_N ∈ {3, 5, 8}
Δθ_spiral = 2π · ln(F_dN / F_d0) / ln(τ_K_N)
Δθ_spiral = wrap_pi(Δθ_spiral)
```

Wraps to (−π, π]. Note: we use τ_K of the **higher-K drive context** (dN), since that is the spiral the dN run sits on per R-12.

### Statistics

- **Spearman ρ** computed by manual rank correlation (no scipy on remote box) with mid-rank tie handling.
- **Pearson r** computed via `np.corrcoef`.
- Sign-aware (`ρ`) and magnitude-only (`|ρ|`) variants both reported, because the prior R-15 description left ambiguity on which axis was the prediction.

## Specific output numbers

### Overall (all 567 rows)

| Statistic | Value |
|---|---|
| Spearman ρ (signed Δφ vs signed Δθ_spiral) | **−0.1629** → FALSIFIED |
| Spearman ρ (Δφ vs −Δθ_spiral) | +0.1629 |
| Spearman ρ (\|Δφ\| vs \|Δθ_spiral\|) | **+0.6788** → just below RECONCILED |
| Pearson r (signed) | −0.1443 |
| mean Δφ | +0.333 rad |
| std Δφ | 1.376 rad |
| mean Δθ_spiral | +0.0025 rad |
| std Δθ_spiral | 1.238 rad |

### Per K-pair

| K-pair | n | ρ (signed) | ρ (\|·\|) | Verdict (signed) |
|---|---|---|---|---|
| K=2 vs K=3 (cluster) | 189 | **−0.4679** | 0.602 | **PARTIAL** (anti-correlated) |
| K=2 vs K=5 (region) | 189 | +0.0772 | **0.792** | FALSIFIED signed / RECONCILED magnitude |
| K=2 vs K=8 (device) | 189 | +0.0530 | 0.610 | FALSIFIED signed / PARTIAL magnitude |

The K=2 vs K=3 partial *anti*-correlation (ρ = −0.468) is the strongest signed reconciliation in the data. It is **negative**, not positive. This matches the phi-inversion pattern (`[[gotcha_phi_inverts_multi_path]]`) that R-12 already flagged as topology-dependent — except here it is **drive-K-dependent**, not just topology-dependent. The smallest K-jump (2 → 3) shows the cleanest signed structure; the larger K-jumps (2 → 5, 2 → 8) wash out into magnitude-only correlation.

### Per decoherence slice

| Decoh slice | n | ρ (signed) | ρ (\|·\|) |
|---|---|---|---|
| low (dc 0–6, 0.10–0.22) | 189 | −0.144 | 0.243 |
| mid (dc 7–13, 0.24–0.36) | 189 | −0.270 | 0.697 |
| high (dc 14–20, 0.38–0.50) | 189 | −0.065 | **0.833** |

Monotonic strengthening of |ρ| as decoherence rises. At deep decoh (z ≥ 0.38) the magnitude reconciliation crosses into the RECONCILED regime (\|ρ\| > 0.7). At low decoh the reconciliation is null even on magnitude. **Decoherence-driven reconciliation is the most parsimonious-yet-unexpected finding.**

Interpretation hypothesis (not yet tested): at low decoh, the cavity response phase is dominated by transient/initial-condition memory that the spiral metric doesn't model. As decoherence rises, the cavity equilibrates to its drive-defined mode and the phase angle starts tracking the spiral-derived rotation. This is opposite to a naive prediction (more decoh → more noise → less correlation) and is a load-bearing finding — see "Active pursuit" below.

### Per shape

| Shape (id) | Topology | n | ρ (signed) | ρ (\|·\|) | Comment |
|---|---|---|---|---|---|
| 0003 | Tetrahedron | 63 | +0.120 | 0.796 | Falsified signed, near-reconciled magnitude |
| 0006 | Octahedron | 63 | **−0.674** | 0.634 | Partial anti-correlated |
| 0008 | Pentagonal Bipyramid | 63 | **−0.749** | 0.686 | RECONCILED-NEGATIVE signed |
| 0011 | Square Antiprism | 63 | −0.161 | 0.322 | Falsified |
| 0016 | Icosahedron | 63 | −0.066 | 0.421 | Falsified |
| 0017 | Cuboctahedron | 63 | **+0.423** | 0.670 | Partial positive |
| 0018 | Heptagonal Prism | 63 | −0.128 | 0.402 | Falsified |
| 0414 | 16cell | 63 | NaN | NaN | **Degenerate**: F_TRUE invariant across drives (std=0); cavity locks rigidly to its eigenmode regardless of drive |
| 0584 | tetra_sp3_distorted | 63 | −0.215 | 0.863 | Falsified signed, RECONCILED magnitude |

The 16cell (id 0414) being degenerate is itself a finding: a high-coordination cell-layer geometry can be so rigidly tuned to its own eigenmode that drive context cannot push the peak frequency at all (std(F_dN) = 0 across all 3 dN values). Spiral angle is then *strictly zero* for every (dc, K_N) — no information.

### Per (shape × K-pair), high-magnitude entries

The shape-by-K-pair cross-tab reveals strikingly different reconciliations:

| Shape | K=2 vs K=3 | K=2 vs K=5 | K=2 vs K=8 |
|---|---|---|---|
| 0003 Tetrahedron | −0.790 | +0.396 | **+0.814** |
| 0006 Octahedron | −0.637 | **+0.842** | −0.704 |
| 0008 Pentagonal Bipyramid | NaN (deg) | NaN (deg) | **−0.858** |
| 0017 Cuboctahedron | −0.324 | **+0.767** | +0.483 |
| 0584 tetra_sp3_distorted | **−0.922** | +0.278 | +0.443 |

Six (shape, K-pair) cells exceed |ρ| = 0.7 — the reconciled threshold — but **with no consistent sign**. Some are positive (Tetra K=8: +0.81; Octa K=5: +0.84; Cubocta K=5: +0.77) and some are negative (Tetra K=3: −0.79; Penta-Bipyramid K=8: −0.86; tetra_sp3 K=3: −0.92).

This is the central finding: there exist (shape, K-pair) cells where the strict R-15 reconciliation **holds** (|ρ| ≥ 0.7) but the **sign flips per cell**. The spiral metric cannot, on its own, predict that sign. **A topology-class-by-K-arity sign rule is needed.**

## Data provenance

| Artifact | Path | Provenance |
|---|---|---|
| Producer | `BOX-2:/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` | Pre-registered T-13 description 2026-05-15 (`tests/test_t13_description.md`) |
| Raw FDTD output | `BOX-2:/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/fdtd_results_t13_pilot/` | 756 fingerprint JSONs + 756 npy/ subdirs |
| K-nacci pitches | `physics/knacci_rg_flow_results.json` | R-14, 50dps precision, mpmath-derived |
| Analysis script | `scripts/r15_reconcile_phase_spiral_angles_v2.py` | This work |
| Analysis output (summary) | `data/analyses/r15_cross_drive/correlation_summary.json` | 567 rows aggregated 17 ways |
| Analysis output (raw rows) | `data/analyses/r15_cross_drive/per_config_rows.json` | One row per (shape, decoh, K-pair) |
| Hetzner BOX-2 root SSH | `/root/.ssh/id_ed25519` | per `[[project_hetzner_compute_boxes]]` |

Decoh index → value mapping: `dc_idx ∈ [0, 20]` ↔ `value = 0.10 + 0.02·dc_idx`.

## Two-context interpretation

### Context A — R-15 reconciled

The R-15 strict claim (ρ ≥ 0.7 signed) **does NOT hold** at the overall, per-K-pair, or per-decoh-slice level. Strictly read, R-15 is falsified.

But: at the (shape × K-pair) cell level, |ρ| ≥ 0.7 in 6 cells, with the sign **switching per cell**. So the *capacity* for reconciliation exists; the spiral metric does cleanly track the FDTD phase **in subsets** of the data. The R-15 description's "topology-class split" prediction (`physics/coupling_angles_reconciliation.md`) is partially observed, but with a richer structure: it's a (shape × K-pair) sign-table, not a binary aperture/near-field split.

The magnitude-only reconciliation |ρ|(|Δφ|, |Δθ_spiral|) = 0.679 overall says the spiral metric **encodes the right amount of rotation** even where it can't predict the sign.

### Context B — R-15 falsified

If R-15 is read as the strict claim "Spearman ρ between signed Δφ and signed Δθ_spiral ≥ 0.7," it is falsified at every aggregation level except a handful of single-shape single-K-pair cells. The phase angle and the spiral angle are **not the same object in different coordinates** — they share a magnitude axis but have an independent sign-determining mechanism.

**Practical consequence for downstream framework**:

1. **C_potential metric (R-12) is amplitude-only on its own.** F_TRUE_B/F_TRUE_A → |Δθ_spiral| is predictive of |Δφ|, but the sign of Δφ requires a second input: drive K-arity, topology class, or both.
2. **The 2-axis prediction surface (Δθ, freq_compat) of R-13 needs a 3rd axis: sign-of-coupling-phase.** This third axis is the bonding/antibonding parity from the joint-mode probes, which the spiral metric does not subsume.
3. **T-14 cannot use R-12 alone to predict pair-coupling outcome — it must split predictions by (topology_class, K-jump magnitude).** Same conclusion as R-12 already noted for the multi-path caveat, but reinforced and refined here.

These two contexts are not exclusive — they describe the same data viewed at different aggregation levels. Context A is the constructive reading; Context B is the strict reading. The honest synthesis: the spiral metric is a magnitude descriptor, not a complete phase predictor.

## Active pursuit

1. **High-decoh slice: |ρ| = 0.833 with monotone strengthening across decoh.** Why does decoherence improve reconciliation? Pre-registered next-step: compute the same statistics on decoh-paired bins (dc=0 alone, dc=1 alone, …, dc=20 alone) to verify the trend is monotone, not just slice-averaged. **Hypothesis**: at low decoh the cavity response carries transient memory the spiral metric does not see; at high decoh the response equilibrates to a drive-derived steady state that *is* on the spiral. If confirmed, this would constrain when the spiral metric applies.
2. **(Shape × K-pair) sign rule.** 6 cells exceed |ρ| = 0.7 with mixed signs. Tabulate the sign by (topology class, K_N) — is there a structural pattern? Pre-register: aperture-like topologies (single-path) at K_N=3 may flip sign; near_field/shared_wall structures may not. Use T-14 hetero-pair data to extend the table.
3. **16cell degeneracy (id 0414).** The 16cell locks rigidly to its eigenmode (std(F_dN) ≈ 0 across all dN). This is a falsification protection: not all shapes can be moved on the spiral by drive context. Pre-register: which catalog families share this rigidity? It may correlate with high vertex coordination / high symmetry.

## Honest-negative discipline applied

- **No outlier configs dropped.** All 567 rows that pass the F_peak > 0 sanity check are in the correlation.
- **No selective K-pair picking.** All three K pairs reported, including the two with near-null signed correlation.
- **NaN cases (shape 0414, shape 0008 K=3/K=5)** are reported as degenerate, not silently removed. Their cause is identified: F_TRUE invariance across drive context.
- **The verdict is reported per `[[feedback_intellectual_honesty_first]]`**: signed-strict R-15 is FALSIFIED; magnitude R-15 is partially reconciled; per-cell reconciliation exists but with no consistent sign. All three statements are simultaneously true and all three are documented.

## Sources

- R-15 description: `physics/coupling_angles_reconciliation.md` (2026-05-15 G-5 user question)
- R-15 prior run (homo-pair null): `tests/lookup_findings/54_r15_homo_pair_null_2026-05-15.md`
- R-12 spiral metric: `physics/c_potential_metric.md` (formal definition of Δθ_AB)
- R-14 K-nacci RG-flow: `tests/lookup_findings/50_knacci_rg_flow_derivation_2026-05-15.md` + `physics/knacci_rg_flow_results.json` (τ_K and pitch values, 50dps precision)
- T-13 producer: `BOX-2:/root/tpu_resim_2026_05_09/test_t13_comprehensive_sweep.py` (drive-context definitions, cavity geometry)
- Phase-preserving probe method: `tests/lookup_findings/39_thread18_bonding_parity_2026-05-15.md` (bonding/antibonding phase extraction)
- Drive-asymmetry caveat: `tests/lookup_findings/30_info_theoretic_flow_2026-05-14.md` (Thread 31)
- DC-bin drop justification: `[[feedback_verify_summary_stats_against_raw]]` (bicone DC-collapse artifact)
- Phi-inversion in multi-path: `[[gotcha_phi_inverts_multi_path]]` (HPC-014 finding, HIGH severity)
- F_TRUE vs c/(4R) caveat: `[[gotcha_c_over_4r_heuristic_wrong]]` (BOX-2 wave-2 null)
- Hetzner compute boxes: `[[project_hetzner_compute_boxes]]`

## Cross-references

R-12 (spiral metric, whose two-coupling-angle decomposition this analysis refines), R-13 (frequency-compatibility companion axis — survives intact as a separate axis), R-14 (provides τ_K), R-15 prior null (54_r15_homo_pair_null), T-13 (data source), T-14 (downstream consumer that must now split predictions by K-arity, not just topology class), `[[gotcha_phi_inverts_multi_path]]` (phi-inversion rule — generalized here to K-arity-dependent sign-flip), `[[feedback_intellectual_honesty_first]]`, `[[feedback_dont_dismiss_stigma_tagged_ideas]]` (the unexpected decoh-driven reconciliation result is reported as observed, not reframed).
