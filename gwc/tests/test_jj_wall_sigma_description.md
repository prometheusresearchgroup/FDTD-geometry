# Test JJ-Wall-σ — Shared-Wall Cluster Coupling vs Wall Conductivity

**Status:** Pre-registered 2026-05-12. Implemented same-day; geometry rescaled 2026-05-12 14:55 UTC for FDTD resolvability (see "Geometry rescaling note" at bottom). Test script at `/root/tpu_resim_2026_05_09/test_jj_wall_sigma.py`.
**Predecessor:** Test JJ shared_wall configs (first 99 analyzed in `tests/test_jj_leakage_findings_2026-05-12.md`) ran with the default PEC (perfect electric conductor) wall and measured novel_total_power ≈ 6.1×10⁵ — three to four orders of magnitude weaker than the near_field topology. PEC corresponds to D/δ = ∞ (zero transmission), so the result is uninformative about whether shared-wall coupling can be made useful with realistic (finite-σ) materials.
**Driver:** `tests/test_jj_leakage_findings_2026-05-12.md` §6 / Implications: "Materials physics — not geometry — is the next variable to vary in the shared-wall arc."

## Question

For a shared wall of fixed thickness D between two octahedron cavities, how does cluster-layer coupling strength scale with wall conductivity σ? Where is the operating sweet spot (in the (σ, D) plane) that maximizes coupling without losing cavity confinement?

This is the simplest of the three shared-wall material tests and the prerequisite for the other two. JJ-Wall-FSS varies *pattern* at fixed bulk σ; JJ-Wall-Plasma varies *dispersion* of an effective Drude medium. Both reduce to JJ-Wall-σ in their non-dispersive, unpatterned limits.

## Physics — pre-registered predictions

For a planar conducting wall of thickness D and conductivity σ at angular drive frequency ω, the skin depth is:

```
δ = √(2 / (μ₀ σ ω))
```

Power transmission coefficient in the thick-wall (D ≫ δ) limit:

```
|τ|² ∝ exp(−2D/δ)
```

In the thin-wall (D ≪ δ) limit, the wall becomes effectively transparent and the two cavities merge into one combined cavity (cavity confinement is lost).

The operating window for coupled-but-distinguishable cavities is approximately:

```
1 ≲ D/δ ≲ 4     (≈ −15 to −35 dB transmission)
```

At fixed D = 50 μm (representative thin photolithographic wall), the σ value that puts us in the window at f = 1.125 GHz drive (ω = 2π × 1.125e9):

```
δ at σ = 10⁷ S/m (Al, near-PEC): δ = 4.74 μm   ⇒ D/δ = 10.5  (too opaque)
δ at σ = 10⁶ S/m (ITO, c-polymer): δ = 15.0 μm ⇒ D/δ = 3.3  (sweet spot)
δ at σ = 10⁵ S/m (graphite):        δ = 47.4 μm ⇒ D/δ = 1.05 (very strong coupling, near transparent)
δ at σ = 10⁴ S/m (c-loaded poly):  δ = 150 μm  ⇒ D/δ = 0.33 (transparent — cavities merge)
δ at σ = 10³ S/m (low-doped Si):    δ = 474 μm  ⇒ D/δ = 0.11 (fully transparent)
```

**Pre-registered prediction P1:** Coupling rises monotonically as σ decreases from 10⁷ to 10⁵ S/m, reaching peak coupling (likely comparable to or exceeding near-field) somewhere in σ ∈ [10⁵, 10⁶] S/m.

**Pre-registered prediction P2:** Below σ ≈ 10⁴ S/m, the dominant cavity-1 mode at 1.9195 GHz (from Test O) merges with cavity-2's mode — the spectrum shows a single doublet (ω₀ ± κ with κ now comparable to ω₀) rather than two slightly-coupled singlets. *This is the boundary between "two coupled cells" and "one big cell."* It defines the lower σ-bound of the operating window.

**Pre-registered prediction P3:** Above σ ≈ 10⁷ S/m (the PEC limit), coupling collapses to the same value the current Test JJ shared_wall configs show — confirms PEC is the high-σ limit, not a separate artifact regime.

**Pre-registered prediction P4 (boundary-vertex test):** Per Test JJ leakage findings, leakage should remain localized on boundary-facing vertices (v0 of cell A, v2 of cell B in current octahedron geometry) across the entire σ sweep. Localization index should fall as σ drops (broader coupling channel → less concentrated), tracking the same trend seen between aperture (7.0×) and near_field (3.7×).

## Test configuration

```yaml
shapes: [octahedron, octahedron]
topology: shared_wall
wall_thickness_m: 5.0e-5   # 50 μm, photolithographic scale
sigma_sweep: [1e2, 1e3, 1e4, 3e4, 1e5, 3e5, 1e6, 3e6, 1e7, 1e8]   # 10 points, log-spaced
drive_freq_A_ghz: 0.750    # F_FUND × 0.5, the JJ baseline
drive_freq_B_ghz: 0.750    # symmetric pair (the cleanest case)
decoh_A: 0.10
decoh_B: 0.10
grid: 128
steps: 6000
sample_every: 2
```

Secondary sweep (after primary lands): repeat at fixed σ = 3×10⁵ S/m (predicted near sweet spot) with wall_thickness varied across [10, 25, 50, 100, 250, 500] μm to map the (σ, D) operating window's other axis.

## FDTD engine extension required

Current `tpu_resim_engine.py` uses PEC boundary conditions on cavity walls (E_tangential = 0 inside conductor). For finite-σ walls we need:

1. **Lossy-dielectric region in the grid:** mask out wall cells with effective complex permittivity ε*(ω) = ε₀ + iσ/ω.
2. **FDTD update equation modification:** the standard Yee update for the E field in a lossy medium becomes:
   ```
   E^(n+1) = ((1 - σΔt/(2ε))/(1 + σΔt/(2ε))) × E^n + (Δt/ε) / (1 + σΔt/(2ε)) × ∇×H
   ```
   The coefficient on E^n is the "loss factor"; in the PEC limit (σ → ∞) it goes to −1 (perfect reflection); in the σ → 0 limit it goes to 1 (no loss).
3. **Per-cell σ assignment:** cells inside the cavity interior have σ = 0; cells in the wall region have σ = σ_wall; cells outside both cavities should stay PEC or absorbing.

This is a standard Yee-scheme extension; reference implementation patterns exist in any FDTD textbook (Taflove & Hagness Ch. 7). Estimated implementation effort: ~1 day for the engine patch, ~1 day for unit tests (verify thin-film transmission against Fresnel coefficient analytic solution).

## Falsification criteria

- **Prediction failure mode 1:** P1 fails — no monotonic coupling-vs-σ curve. If coupling is flat across [10², 10⁷] S/m, our skin-depth model of shared-wall coupling is wrong; something else (radiation around the wall edges, mode-overlap geometry) dominates and σ is not the right control variable. Major surprise.

- **Prediction failure mode 2:** P2 fails — cavities never merge into a single doublet even at σ → 0. Would mean the FDTD setup has artificial mode-isolation (e.g., the cavity boundaries are defining modes independent of wall σ). Engine bug suspect.

- **Prediction failure mode 3:** P4 fails — localization vanishes (uniform across vertices) at all σ. Would suggest the near-field topology's broad-coupling regime is what shared-wall converges to, and the boundary-hotspot picture from Test JJ doesn't generalize to non-PEC walls.

## Implications by outcome

- **All predictions confirmed:** the (σ, D) operating window for shared-wall cluster coupling is mapped. Pick the sweet-spot σ (probably in [10⁵, 10⁶] S/m at 50 μm) and run a full JJ-style sweep there to characterize the architecture. Materials shortlist for fab: graphite, ITO, doped polymers, sputtered thin-film Al with controlled oxide.

- **P1 confirmed but sweet spot is narrower than expected (≤ ½ decade in σ):** shared-wall coupling has a knife-edge operating point. Manufacturing tolerance becomes a real concern. May push the architecture toward FSS (JJ-Wall-FSS) which is designed-in rather than σ-dependent.

- **P1 fails, P3 confirmed:** PEC limit is correct but the operating window is empty (couplings only ever rise to ≈ near-field level, never higher). Would mean shared-wall is dominated by edge / non-bulk effects and the materials axis isn't the right lever — back to FSS or waveguide approaches (Test W).

## Cross-references

- Findings driver: `tests/test_jj_leakage_findings_2026-05-12.md`
- Cluster arc: `architecture/02_cluster_coupled_mode_analysis.md`
- Thermal scaling axis (cryo-σ enhancement): `physics/thermal_scaling.md`
- Sibling tests: `test_jj_wall_fss_description.md` (FSS pattern at fixed σ); `test_jj_wall_plasma_description.md` (Drude dispersive wall)
- Lattice/circuit cross-project: shared-wall material axis is the empirical data the lattice/circuit 2-part pair-circuit work was waiting on.

## Geometry rescaling note (2026-05-12 14:55 UTC)

Original spec called for 5 cm cavity + 50 μm wall at dx ≈ 1.72 mm. At that resolution the σ slab is **1 cell thick** — FDTD cannot resolve exponential skin-depth decay across fewer than ~2-3 cells, which kills the P1 prediction in the σ ≥ 10⁵ S/m regime where the original pre-registered sweet spot was expected to live.

**Rescaled to:** 1.16 mm cavity radius (R_cells=29) at dx = 40 μm (NX=256), matching `test_jj_wall_plasma.py` for cross-test comparability of wall-material findings. Wall thickness bumped to **400 μm = 10 cells** so skin-depth decay resolves properly across the full σ sweep.

**Consequence:** the predicted operating window σ-values shift down by ~2 decades because the wall is 8× thicker than the original 50 μm spec. New predictions:

| σ (S/m) | δ at 1.125 GHz | D/δ | Regime |
|---|---|---|---|
| 1e7 | 5 μm | 80 | PEC-equivalent (P3 limit) |
| 1e6 | 15 μm | 27 | Strongly opaque |
| 1e5 | 47 μm | 8.5 | Opaque, well-resolved skin-depth decay |
| 1e4 | 150 μm | 2.7 | **Operating sweet spot** (P1 peak) |
| 1e3 | 470 μm | 0.85 | Transparent (P2 lower bound — cavity merger) |
| 1e2 | 1.5 mm | 0.27 | Fully transparent |

Cavity fundamental rises with the smaller geometry (64.66 GHz vs 1.5 GHz original); the 1.125 GHz drive is now deeply sub-fundamental (drive/f₀ ≈ 0.017). This places us in the **same operating regime as the plasma test** — pure wall-mediated coupling, isolated from cavity-resonance contamination. The two tests' results now live in a directly comparable dimensional regime.

The 50 μm photolithographic-scale point is recovered as part of the Phase 2 thickness sweep (PHASE2_WALL_THICKNESSES_M = [40, 80, 160, 400, 800, 1600] μm at fixed σ near sweet spot). Photolithographic-scale data is still captured; it's just no longer the primary axis-1 sweep.

## 2026-05-14 sweep extension — BMG operating-point densification

**Motivation.** The composite-chamber concept under development for GWC (metal-frame BMG composite chambers, closest prior art Wang 2019 MRL — Ti6Al4V honeycomb + Zr-BMG, mechanical-only characterization, zero EM data) targets bulk metallic glass as the wall material. Vitreloy-class BMG conductivity is **σ ≈ 5.7 × 10⁵ S/m** ([ref:wang-bmg-conductivity-2007], anchor citation; flagged in `tests/lookup_findings/15_lit_review_materials_metamaterials_2026-05-14.md` and `01_metallic_glass_composite_addendum_2026-05-14.md`). The original 10-point sweep brackets this point with `3e5` and `1e6` but does not resolve the curve shape *through* the BMG operating range — exactly where the sweet-spot Q-vs-σ maximum is expected.

**Change.** Two new σ points added to `PHASE1_SIGMA_SWEEP_S_PER_M`: **5.0e4** and **5.0e5 S/m**. Existing points (1e2, 1e3, 1e4, 3e4, 1e5, 3e5, 1e6, 3e6, 1e7, 1e8) are unchanged. Total now 12 configs in Phase 1.

**Engine-v2 σ→δ bias caveat.** Per current SESSION_STATE characterization, engine v2's finite-σ FDTD update is rigorously accurate only up to σ ≈ 230 S/m; above that, the engine remains **STABLE but BIASED** (the σ → effective-δ map drifts at the few-percent-to-tens-of-percent level depending on regime). This caveat already applies to **every** σ ≥ 1e3 point in the original sweep (i.e., to 9 of the 10 original points). Adding `5e4` and `5e5` accepts incremental quantitative bias; it does **not** introduce any new instability or qualitative regime change. Cross-test calibration against the plasma sweep (which uses the same engine-v2 path) and against the analytic Fresnel thin-film coefficient remains the planned remediation, scheduled post-sweep regardless of which σ points are present.

**Pre-registered prediction P5 (NEW, locked at 2026-05-14 ~17:00 UTC, before σ-sweep launches).**
Across the full 12-point sweep, the Q-vs-σ curve at the joint-midpoint probe (or, equivalently, the cluster-coupling figure of merit `boundary_vertex_leakage_score` integrated against confinement) should exhibit:

1. **PEC-limit convergence at σ ≥ 5e5 S/m (BMG regime).** As σ rises through and past `5.0e5` toward `1e7` and `1e8`, the wall behavior should converge monotonically toward the PEC limit characterized by P3 (`novel_total_power ≈ 6.1×10⁵`, the value the original PEC-walled JJ shared_wall configs returned). The existing pre-reg P3 promised this only at σ ≥ 1e7; P5 sharpens the prediction to: the **convergence onset** lies at or below 5e5 S/m, i.e., bulk BMG already behaves PEC-like for cavity coupling at 1.125 GHz.
2. **A maximum-Q "sweet-spot" between resistive and PEC limits.** The Q-vs-σ curve should be **non-monotonic** when read end-to-end: rising from σ → 0 (transparent, no confinement, low Q) to a maximum somewhere in σ ∈ [1e3, 1e5] S/m (where wall is opaque enough to confine but lossy enough to dissipate the right amount of edge-mode energy), then falling toward the PEC plateau as σ rises further (PEC = perfect reflection but no usefully-leaky coupling channel between the two cavities). The new midpoints `5.0e4` and `5.0e5` are positioned to **resolve the descent** between sweet-spot and PEC-plateau directly.
3. **Falsification mode for P5:** if Q is monotone in σ across the full new sweep (no sweet-spot maximum), then either (a) the cluster-coupling FOM is dominated by edge-radiation, not bulk-σ, in this geometry — pushing the next test toward FSS / patterned walls (JJ-Wall-FSS), or (b) the engine-v2 σ→δ bias has flattened the curve into the noise floor — pushing the next test toward calibration before any wall-material claim is made.

**No constraint changes.** Wall thickness, drive frequency, decoh, grid, steps, and sample_every are all unchanged. The `boundary_vertex_leakage_score` / P4 localization read continues across the new points without modification.

**Files touched in this revision:**
- `test_jj_wall_sigma.py` — sigma array extended (this doc updated in lockstep)
- `tests/lookup_findings/BIBLIOGRAPHY.md` — `[ref:wang-bmg-conductivity-2007]` `Used in:` updated to include this description doc

