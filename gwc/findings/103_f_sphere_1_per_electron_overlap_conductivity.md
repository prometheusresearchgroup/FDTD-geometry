# Finding 103 — F-SPHERE-1: per-electron sphere-overlap graph vs. electrical conductivity (ANTI_DIRECTION at locked params; graph degenerate at K-nacci rung spacing × constant r_sphere)

**Date:** 2026-05-20
**Status:** ANTI_DIRECTION (per locked pre-reg Section 7 gates; verdict driven by ρ < 0). Honest direction-finding read in Section 6: the graph is degenerate at locked params; the locked verdict reflects geometric degeneracy more than a real anti-prediction.
**Pre-registration:** `tests/test_f_sphere_1_per_electron_overlap_conductivity_description.md` (LOCKED 2026-05-20 with user sign-off)
**Origin:** `[[sphere-overlap-network-intuition]]` user reframing 2026-05-20 morning, after the 2026-05-19 magnitude-axis F-MADELUNG-1 cluster (findings 98, 101, 102) closed yesterday.
**Discipline anchors:** `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_per_electron_not_block_shell]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_findings_documentation_protocol]]`, `[[feedback_analysis_documentation_protocol]]`, `[[feedback_verify_summary_stats_against_raw]]`.

---

## 1. Headline

ρ(mean_degree_surface, log₁₀σ) = **−0.0946** on n=90 elements with permutation p = 0.379. Cipher prediction underperforms both baselines: ρ_valence_count = −0.007 (essentially zero), ρ_inv_IE₁ = **+0.314** (significantly positive, beats cipher by 0.41).

Per pre-reg Section 7 gates: ρ_cipher < 0 → **ANTI_DIRECTION**.

**Direction-finding observation (not verdict-altering):** the locked parameter combination (K-nacci ladder rungs [2,3,5,8,13,21,34] for shell radii + constant r_sphere=1.0 with edge threshold 2.0) produces a graph in which **most surface electrons have zero degree** because within-shell electron separations (e.g., octahedron vertices at radius 5 are separated by 5√2 ≈ 7.07) exceed the edge threshold by 3–4×. This degeneracy means the locked test cannot distinguish the *cipher's actual predictive content* on the per-electron-overlap-network axis from the degeneracy artifact. Per `[[feedback_falsifiers_are_direction_not_failure]]`, this is direction — but direction in the geometric-scale parameter space, not in the cipher's vocabulary.

---

## 2. Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Corpus | 90 elements with summary.json + CRC σ > 0 + IE₁ available | pre-reg Section 5 |
| Position rule | `canonical_pts(occupancy, r=K_NACCI_LADDER[K_ladder_position])` stacked per shell | `_v13_common.py` |
| K-nacci ladder | [2, 3, 5, 8, 13, 21, 34] (rungs 0..6, capped) | `_v13_common.K_NACCI_LADDER` |
| Sphere radius `r_sphere` | 1.0 (cipher-native, fixed for all electrons) | LOCKED pre-reg §3 |
| Edge threshold | 2 · r_sphere = 2.0 | LOCKED pre-reg §4 |
| Surface set rule | `d_i ≥ median(d_*)` | LOCKED pre-reg §4 |
| Primary metric | mean degree of surface subgraph | LOCKED pre-reg §4 |
| Conductivity source | CRC 99th ed 2018 at 293 K (substituted for pre-reg CRC 95th 2014 at 298 K; table values stable across editions) | sourcing note in `run.log` |
| IE₁ source | NIST Standard Reference Database 78 (hard-coded values Z=1..92 in script) | `f_sphere_1_per_electron_overlap_conductivity.py` |
| Permutation count | 10,000 | LOCKED pre-reg §7 |
| Random seed | 20260520 | LOCKED pre-reg §7 |

---

## 3. Method (precise)

1. For each Z in [1, 92], if `summary.json` exists AND `sigma_S_per_m > 0` in `element_property_table.csv` AND `IE1` in NIST hard-coded table:
   a. Load `ElementV13` via `load_element_v13(Z)`.
   b. For each `sh` in `el.shells`, compute `r_rung = K_NACCI_LADDER[min(sh.K_ladder_position, 6)]` and stack `canonical_pts(sh.occupancy, r=r_rung)` into a single (N_electrons × 3) per-element point cloud. **No shell labels retained.**
2. Build pairwise distance matrix; mark edge `(i, j)` if `‖p_i − p_j‖ ≤ 2.0`.
3. Compute distance from origin `d_i = ‖p_i‖` per electron; surface set `S = {i : d_i ≥ median(d_*)}`.
4. Compute `mean_degree_surface = 2 · |E_subgraph| / |S|`.
5. Across the 90-element corpus, compute Spearman ρ with `log₁₀(sigma_S_per_m)`.
6. Compute baseline ρ values for `valence_count` (outermost shell occupancy) and `1/IE₁`.
7. Permutation null: 10,000 random shuffles of conductivity column against fixed cipher predictions; `p_perm = Pr(|ρ_perm| ≥ |ρ_observed|)`.
8. Verdict via LOCKED pre-reg Section 7 gates.

---

## 4. Specific output numbers

Per `[[feedback_analysis_documentation_protocol]]`:

**Primary statistics (per-element table at `analyses/f_sphere_1_per_electron_overlap_conductivity/per_element_table.csv`):**

- Corpus size: **n = 90 elements**
- Block distribution: 14 s-block, 36 p-block, 30 d-block, 10 f-block
- `mean_degree_surface` distribution: min=0.000, 25th=0.000, median=0.750, 75th=1.287, max=2.418, mean=0.726
- **40 elements (44.4%) have `mean_degree_surface = 0`** (no edges in surface subgraph). This is the degeneracy.

**Correlation results (`results.json`):**

```
rho_cipher (mean_degree_surface vs log_sigma):    -0.0946  (spearman p = 0.3753)
rho_valence_count vs log_sigma:                   -0.0072  (spearman p = 0.9463)
rho_inv_IE1 vs log_sigma:                         +0.3136  (spearman p = 0.002612)
rho_baseline_max (inv_IE1):                       +0.3136
rho_cipher − rho_baseline:                        −0.4082
permutation_p (10,000 shuffles, seed 20260520):    0.3794
```

**Verdict gate trace (pre-reg Section 7):**
- `ρ_cipher = −0.0946 < 0` → ANTI_DIRECTION (gate top of priority chain)
- No further gates evaluated (would be HONEST_NEG at 0.00 ≤ ρ < 0.30, but the negative ρ takes precedence)

**Top conductors by log σ (with cipher prediction):**
| Z | symbol | block | N_electrons | mean_degree_surface | log σ |
|---|---|---|---|---|---|
| 47 | Ag | d | 47 | 0.750 | 7.799 |
| 29 | Cu | d | 29 | **0.000** | 7.775 |
| 79 | Au | d | 79 | 1.345 | 7.613 |
| 13 | Al | p | 13 | **0.000** | 7.576 |
| 20 | Ca | s | 20 | **0.000** | 7.474 |
| 4 | Be | s | 4 | **0.000** | 7.398 |
| 45 | Rh | d | 45 | **0.000** | 7.369 |
| 12 | Mg | s | 12 | **0.000** | 7.356 |

**Bottom conductors by log σ:**
| Z | symbol | block | mean_degree_surface | log σ |
|---|---|---|---|---|
| 16 | S | p | 0.000 | −15.30 |
| 2 | He | s | 0.000 | −15.00 |
| 7 | N | p | 0.000 | −15.00 |
| 8 | O | p | 0.000 | −15.00 |
| 9 | F | p | 0.000 | −15.00 |
| 10 | Ne | p | 0.000 | −15.00 |
| 18 | Ar | p | 0.000 | −15.00 |
| 36 | Kr | p | 0.000 | −15.00 |

Best conductors AND worst conductors both predominantly score zero. The locked metric does not separate them.

---

## 5. Why the graph is degenerate (root cause)

For two electrons within a shell at K-nacci rung radius `r`:
- Subshell `s` (2 electrons): antipodal placement, separation = 2r. At r=2 (rung 0), separation = 4 > edge threshold 2 → no edge.
- Subshell `p` (6 electrons): octahedron at radius r, adjacent-vertex separation = r√2. At r=5 (rung 2), separation = 7.07 → no edge.
- Subshell `d` (10 electrons): Fibonacci-sphere placement at r=8 (rung 3), nearest-neighbor separation ≈ 2.6r/√(10) ≈ 6.6 → no edge.
- Subshell `f` (14 electrons): Fibonacci-sphere placement at r=13 (rung 4), nearest-neighbor separation ≈ 2.6r/√(14) ≈ 9.0 → no edge.

For two electrons in **adjacent shells** at rung positions k and k+1:
- Rung 0→1: radii 2 and 3. Best case separation = 1 (along the same radius). ≤ 2.0, so edge possible.
- Rung 1→2: radii 3 and 5. Best case = 2. ≤ 2.0, edge possible (boundary case).
- Rung 2→3: radii 5 and 8. Best case = 3. > 2.0, no edge.
- All higher rung gaps are wider.

So the only edges possible are between rung 0 and rung 1, OR between rung 1 and rung 2 (boundary). For higher-Z elements, almost all electrons are at rungs 2+ with no possible edges. Hence degeneracy.

**The degeneracy is geometric, not cipher-content.** It reflects the cipher's K-nacci-rung-radii choice (which is rendering coordinates) against the cipher's r_sphere = 1.0 choice (which is QFT-natural in cipher's invariant-Compton-clock framing). These two cipher-native choices are mutually incompatible at the resolution of the per-electron overlap graph.

---

## 6. Two-context interpretation

Per `[[feedback_analysis_documentation_protocol]]` and `[[feedback_falsifiers_are_direction_not_failure]]`:

**Context 1 — within F-SPHERE-1 locked terms.** Verdict ANTI_DIRECTION. The locked prediction (per-electron sphere overlap at constant r_sphere = 1.0 with K-nacci rung radii) does not predict conductivity ordering. The negative ρ is statistically indistinguishable from zero (p_perm = 0.38). The result is locked and final per `[[feedback_cipher_no_corrections]]`.

**Context 2 — within the cipher framework reframe.** The result tells us the **scale combination is wrong**, not necessarily that the per-electron-sphere-overlap hypothesis is wrong. Two cipher-clean directions follow:

1. **F-SPHERE-2 (queued, separate pre-reg required):** vary r_sphere. The QFT-natural alternatives are reduced Compton ℏ/(mc), or λ_dB (which varies per electron based on local kinetic energy and would itself require a cipher-clean kinetic-energy assignment). Or: scale r_sphere as a fraction of the inter-rung spacing (so rungs 0→1 gap = 1, sphere radius = 0.5, edge threshold = 1 — equivalent rescaling).

2. **F-SPHERE-3 (queued, separate pre-reg required):** vary the radial-coordinate scheme. K-nacci rungs are one cipher-native choice; alternatives include uniform unit rungs, ⟨r⟩ scaling (imports atomic radius — separate epistemic axis), or rung-spacing-derived-from-divisor-lattice.

Importantly: neither of these is a *correction* to F-SPHERE-1's locked test. F-SPHERE-1's locked rule produced the verdict it did; subsequent tests are new pre-regs, not iterations.

**Context 3 — within the magnitude-axis cluster reading.** Findings 98 / 101 / 102 are three F-MADELUNG-1 magnitude-axis predictions all wrong-signed. F-SPHERE-1 is the FIRST test on the per-electron-mapping axis after that cluster — and it lands near-zero ρ (essentially "no signal at all"), not "wrong-sign signal." This is a different failure mode from findings 98/101/102. The per-electron-mapping discipline doesn't rescue magnitude prediction; it produces a degenerate metric at the locked scale. Cipher's atomic-axis is being narrowed further, not rescued.

---

## 7. What this does and doesn't say

**It DOES say:**
- The constant `r_sphere = 1.0` combined with K-nacci rung radii produces a metric that cannot distinguish good conductors from poor conductors at locked params (40/90 elements = 44% have identical zero metric value).
- The locked verdict is ANTI_DIRECTION but the truer story is degenerate-metric.
- Per `[[feedback_cipher_per_electron_not_block_shell]]`: the per-electron extraction worked cleanly; we successfully computed per-element point clouds from cipher primitives. The pipeline is sound; the geometric scale is the issue.

**It does NOT say:**
- Cipher's per-electron position prediction is wrong (only that this specific overlap-graph readout at these specific params doesn't track conductivity).
- The static-electricity intuition in `[[sphere-overlap-network-intuition]]` is invalidated (the intuition was about *real-space* electron overlap; the cipher's K-nacci rungs are not real-space coordinates).
- Tight-binding / Wannier / triboelectric corpus anchors are weakened (those are independent of this specific test).
- F-SPHERE-2/3 would also fail (those have not been run; they have separate scale choices).

---

## 8. Sources

**Primary data:**
- `_v13_common.py` — cipher per-electron position extraction (`canonical_pts`, `K_NACCI_LADDER`, `load_element_v13`)
- `analyses/cipher_property_color_118/element_property_table.csv` — CRC 99th ed 2018 conductivity values; built by `cipher_property_color_118_map.py` for finding 96
- NIST Standard Reference Database 78 — IE₁ values hard-coded in script

**References (slugs):**
- `[ref:crc-handbook-99-2018]` — Haynes (ed.), *CRC Handbook of Chemistry and Physics*, 99th ed (CRC Press, 2018), Table 12-41 "Electrical Resistivity of Pure Metals"
- `[ref:nist-asd-2026]` — NIST Atomic Spectra Database, Standard Reference Database 78
- `[ref:wannier-1937]` — Wannier 1937 *Phys. Rev.* 52: 191 (localized basis transformation — anchor for the sphere-overlap-as-hopping-integral reading)
- `[ref:bloch-1928]` — Bloch 1928 *Z. Phys.* 52: 555 (band theory foundation)
- `[ref:lacks-2008]` — Lacks 2008 *J. Electrostat.* 66: 491 (triboelectric threshold-percolation model family)

**Discipline memory cross-refs:**
`[[sphere-overlap-network-intuition]]`, `[[feedback_cipher_per_electron_not_block_shell]]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[project_v13_rendering_deprecation]]`, `[[fluid-band-photon-interaction]]`, `[[project_cipher_harmonic_union_representation_gap]]`.

---

## 9. Outputs

- `analyses/f_sphere_1_per_electron_overlap_conductivity/per_element_table.csv` — 90 rows, 17 columns
- `analyses/f_sphere_1_per_electron_overlap_conductivity/results.json` — verdict + ρ + p_perm + locked params
- `analyses/f_sphere_1_per_electron_overlap_conductivity/scatter_cipher_vs_sigma.png` — scatter, locked corpus
- `analyses/f_sphere_1_per_electron_overlap_conductivity/run.log` — full reproducibility log including sourcing-substitution note

---

## 10. Next-step queue (NOT pursued in this finding; separate pre-regs required)

- **F-SPHERE-2:** vary `r_sphere` (reduced Compton, λ_dB, or rescaled). Cheapest re-test.
- **F-SPHERE-3:** vary radial-coordinate scheme (unit rungs, ⟨r⟩ import with epistemic-axis flag, divisor-lattice-derived spacing).
- **F-SPHERE-BLOCK-WITHIN:** within-block sub-correlation analysis. Currently FORBIDDEN by `[[feedback_cipher_per_electron_not_block_shell]]` because it reintroduces block aggregation. Stays parked.
- **FLUID-1:** companion atomic-axis test on line-shape Fano-q (PRE-REGISTERED 2026-05-20; awaits citation verification agent).

Per `[[feedback_falsifiers_are_direction_not_failure]]`: this finding stays in audit trail at ANTI_DIRECTION verdict regardless of what F-SPHERE-2/3 land. The locked verdict is the locked verdict.
