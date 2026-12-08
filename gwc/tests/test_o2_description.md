# Test O2 — Aperture-Coupled Cavity Pair Driven at the PREDICTED META-RESONANCE

**Status:** Designed and launched 2026-05-11. Pre-registered per [Test Description First] protocol.
**Predecessor:** Test O (`tests/INDEX.md`, results at `tpu_resim_2026_05_09/results_test_o/`) — drove aperture pair at 1.125 GHz, well OFF the cavity's near-drive eigenmode at 1.92 GHz, and measured max coupling −41 dB at 28% R aperture. That measurement is uninformative about whether Patent 7's aperture-coupling claim works at the architecturally relevant operating point.
**Driver:** `architecture/02_cluster_coupled_mode_analysis.md` Verdict 3: *"Test O drove the aperture-coupled pair OFF-resonance and measured −41 dB. At meta-resonance with proper mode-matching, coupling can be near unity. Patent 7's original aperture-coupling claim may not be dead — it may have been tested at the wrong drive frequency."*

**Double-duty (2026-05-11):** Test O2 is simultaneously the resolution of the PAUSED 2-part / piece-circuit work in the Lattice/Circuit Geometry project. The single-shape language there is solid; the 2-shape "language" — how two coupled shapes share signal — was paused because the empirical data didn't exist. This test (and the Test H3 2D shared-edge coupling follow-up) IS that data. Whatever joint-mode structure emerges between cavity-1 and cavity-2 at meta-resonance is both the GWC cluster-layer evidence AND the empirical foundation for the 2-shape circuit language. The "vibrating shape" frame: each shape has its intrinsic mode spectrum (single-shape language); coupling produces hybrid modes at ω₀ ± κ (the new compositional language). Findings should be cross-cited into the lattice/circuit project record when O2 lands.

## Question

When the aperture-coupled cavity pair from Test O is driven at the predicted coupled-cavity META-RESONANCE frequency (ω₀ ± κ, where κ is the inter-cavity coupling coefficient), does the cavity-2 / cavity-1 energy ratio rise from Test O's −41 dB (off-resonance) into the regime where the cluster-layer architecture is alive (≥ −15 dB strong, ≥ −10 dB unambiguous)?

This is the single load-bearing experiment between *"aperture coupling is dead"* (Patent 7 needs rewrite, Test W with waveguide coupling is the next step) and *"aperture coupling is alive at the right drive"* (Patent 7's original architecture survives; on to the K-nacci cluster sweep).

## κ back-calculation and meta-resonance prediction (auditable)

### Step 1 — extract cavity-1 dominant mode near drive

From Test O at 28% R aperture (r=8 cells), cavity-1 vertex-00 top 6 peaks (`results_test_o/test_o_results.json`):

| Rank | f (GHz) | amp |
|---:|---:|---:|
| 1 | 24.6045 | 2.09e-1 |
| 2 | 41.3565 | 1.87e-1 |
| 3 | 20.5910 | 1.83e-1 |
| 4 | 6.6310 | 1.74e-1 |
| 5 | **1.9195** | **1.69e-1** |
| 6 | 58.6321 | 1.64e-1 |

The peak at **f₀ = 1.9195 GHz** is the lowest-frequency cavity mode and the one nearest the Test O drive frequency (1.125 GHz). It is the same peak at 28% R, 21% R, 14% R, 7% R, and even at the closed-control (within numerical noise), so it is a genuine cavity-1 eigenmode rather than a coupling artifact. **f₀ = 1.9195 GHz is the operating point for the meta-resonance test.**

(Higher peaks at 6.6, 20.6, 24.6, 41, 58 GHz are higher cavity modes — driving at any of them would test the same claim at a different mode and is left as a follow-up if O2 is positive.)

### Step 2 — back-calculate κ from Test O's off-resonance measurement

Test O drove at f_drive = 1.125 GHz; the cavity mode is at f₀ = 1.9195 GHz. Detuning:

```
Δ_f      = f₀ − f_drive = 0.7945 GHz
Δ (rad)  = 2π × 0.7945e9 = 4.99e9 rad/s
```

For coupled-mode theory in the far-detuned regime (|Δ| >> κ, γ/2):

```
|a₂/a₁|² ≈ κ² / Δ²
⇒  κ ≈ |Δ| × √(E₂/E₁)
```

For 28% R (r=8 cells), Test O measured E₂/E₁ = 7.751e−5:

```
|a₂/a₁| = √(7.751e−5) = 8.80e−3
κ_28 ≈ 4.99e9 × 8.80e−3 = 4.40e7 rad/s = 7.00 MHz
```

For 21% R (r=6 cells), Test O measured E₂/E₁ = 4.601e−5:

```
|a₂/a₁| = √(4.601e−5) = 6.78e−3
κ_21 ≈ 4.99e9 × 6.78e−3 = 3.39e7 rad/s = 5.39 MHz
```

### Step 3 — independent Bethe aperture sanity check

For a small circular aperture in a PEC wall (Bethe 1944, Pozar §4.8), the field through the hole is proportional to electric polarizability α_e ∝ a³ and magnetic α_m ∝ a³. Coupling between two identical cavities sharing the apertured wall:

```
κ / ω₀ ≈ (α_eff / V_cavity) × G       (G ~ 0.5, mode-overlap factor)
α_eff ≈ a³
```

With R = 0.05 m, octahedron mode volume V ≈ ½ × (4/3) R³ ≈ 83.3 cm³ (rough interior),
DX = 2.2 × R / 128 × 2 = 1.72e−3 m, a = ar × DX:

| Aperture | a (mm) | a³ (m³) | α/V | κ_Bethe (MHz) |
|---|---:|---:|---:|---:|
| 28% R (r=8) | 13.75 | 2.6e−6 | 3.12e−2 | **29.9** |
| 21% R (r=6) | 10.31 | 1.1e−6 | 1.32e−2 | **12.6** |

The back-calc (κ_28 ≈ 7 MHz) and Bethe (κ_28 ≈ 30 MHz) agree to within a factor of ~4 — consistent with G being closer to 0.1 than 0.5 (octahedron mode shape is far from a uniform field at the wall), and with the back-calc's Lorentzian-far-detuned approximation underestimating κ when Δ/κ is not yet very large. **Both methods say κ is in the 5–30 MHz range, so meta-resonance shift |f − f₀| < 30 MHz from f₀ = 1.9195 GHz.**

### Step 4 — pick the meta-resonance drive frequency

We use the back-calculated κ as the conservative central estimate and Bethe as the upper bracket. The two hybrid mode frequencies are:

```
f_meta_plus  = f₀ + κ      (symmetric / even mode)
f_meta_minus = f₀ − κ      (antisymmetric / odd mode)
```

For each aperture, Test O2 runs TWO sub-tests: drive at f_meta_plus, drive at f_meta_minus. To bracket κ (since back-calc says 7 MHz but Bethe says 30 MHz), each sub-test uses the **geometric mean** of the back-calc and Bethe κ estimates as the drive offset. This is a single number per aperture; if cavity is genuinely at meta-resonance for either hybrid, we should see a coupling pop.

| Aperture | f₀ (GHz) | κ_back (MHz) | κ_Bethe (MHz) | κ_used = √(κ_b · κ_B) (MHz) | f_meta_plus (GHz) | f_meta_minus (GHz) |
|---|---:|---:|---:|---:|---:|---:|
| 28% R | 1.9195 | 7.00 | 29.94 | **14.47** | **1.93397** | **1.90503** |
| 21% R | 1.9195 | 5.39 | 12.63 | **8.25** | **1.92775** | **1.91125** |

If neither hybrid resonates and coupling stays at −41 dB, we widen the bracket to drive a small frequency sweep in the next iteration.

## Pre-registered Predictions

**P1 (strong, Test O2's primary):** Driving at f_meta (either + or − branch) for the 28% R aperture lifts E₂/E₁ from −41 dB to ≥ **−15 dB**, i.e., factor 10⁵.⁵ ≈ 3×10⁵ increase. If we see anything ≥ −15 dB on either branch, the meta-resonance hypothesis is supported and Patent 7's aperture-coupling architecture is alive.

**P2 (load-bearing, qualitative):** At meta-resonance, the spectrum of cavity 2 develops a clear, dominant peak at f_meta itself (the symmetric or antisymmetric hybrid mode), distinct from the cavity-1 mode at f₀ = 1.9195 GHz. Off-resonance, cavity 2's peaks are just leakage of cavity-1's spectrum; on-resonance, the hybrid mode is a NEW spectral feature visible in both cavities.

**P3 (architectural, mode overlap):** At meta-resonance the per-vertex spectra of the two cavities become much more similar (Jaccard peak-overlap ≥ **0.6**, vs. Test O's 0.18–0.23 off-resonance). The hybrid mode is shared by both cavities by construction.

**P4 (sanity):** If we drive at f₀ EXACTLY (the bare cavity mode, not the meta-resonance), coupling should rise above Test O's level but stay below the meta-resonance level. This is included as a control run for one aperture (28%) to anchor that what we see at f_meta is specifically the hybrid, not just resonance with f₀.

## Falsification

- **Hard kill (Patent 7 aperture mechanism dead):** If both f_meta_plus and f_meta_minus, at BOTH apertures, give E₂/E₁ ≤ −20 dB, the meta-resonance rescue fails and Patent 7's aperture-coupling architecture is falsified. Next step: Test W (waveguide-coupled pair) or shared-wall option B1 (engineered Al windows).
- **Soft kill (geometry-specific):** If meta-resonance works at 28% R but not at 21% R, the rescue depends on having a large aperture — call it conditionally alive, and budget hits the cluster geometry sweep.

## Success

- **Unambiguous (publishable):** E₂/E₁ ≥ **−10 dB** at either f_meta branch for 28% R AND ≥ −15 dB for 21% R. Patent 7's cluster-layer claim survives via aperture mechanism at meta-resonance. Move directly to K-nacci cluster sweep (3 cavities in tribonacci configuration) with confidence.
- **Marginal:** −15 dB ≤ E₂/E₁ < −10 dB at 28% R. Architecture works in principle; needs better mode-matching engineering. Proceed to a 256³ refinement at the best aperture before fabrication planning.

## Configuration

| Parameter | Value | Source |
|---|---|---|
| Grid | 128³ | match Test O |
| dx | 1.71875e−3 m | match Test O (R_cells=29) |
| Cavity shape | octahedron, R = 0.05 m | match Test O |
| Separation | 2.3 × R = ~67 cells center-to-center | match Test O |
| Septum thickness | 2 cells | match Test O |
| Aperture radii | 8 cells (28% R), 6 cells (21% R) | Test O top-2 apertures |
| Drive | F-2 pulsed, 3 sources on circle in cavity 1 | match Test O |
| Drive decoh | 0.10 | match Test O |
| Drive freq | f_meta_plus AND f_meta_minus for each aperture, plus 1 control at f₀ for 28% R only | computed above |
| Steps | 3500 | match Test O |
| Sample every | 2 steps | match Test O |

**Total runs:** 2 apertures × 2 branches + 1 control = **5 sub-runs**.
**Wall time per run:** ~6 min idle on Hetzner (Test O reported ~30 min for 5 apertures total on a contended box).
**Total wall:** ~30 min idle, allow up to 60 min under contention.
**Hetzner state at launch:** load average 0.00, Test U finished. 8-core budget free.

## Analysis steps (pre-registered)

1. For each (aperture, drive_freq) sub-run, compute E₂/E₁ (linear) and dB(E₂/E₁).
2. Extract per-vertex spectra for both cavities; identify the dominant peak nearest f_meta.
3. Compute Jaccard peak-overlap between cavity-1 and cavity-2 spectra at 100-MHz bin resolution (match Test O's metric).
4. Compare to Test O's off-resonance numbers at the same aperture: is the lift > 25 dB (P1)?
5. Update `tests/INDEX.md` cluster-layer row with the verdict; update `architecture/02_cluster_coupled_mode_analysis.md` decision section if Patent 7 is alive/dead.

## Hard rules followed

- `tpu_resim_engine.py` not modified — Test O's aperture geometry is reused as-is.
- Test O's script and results not touched.
- Calculation shown in this doc AND in the script docstring for audit.
- Launched in background; this doc was written and committed before the simulation completes.

## Linked work

- Drives the cluster-layer claim in `CANONICAL_STATE.md`.
- Closes the gate identified in `architecture/02_cluster_coupled_mode_analysis.md` §"Decision on the cluster-layer gate" step 1.
- Result feeds `RELATED_RESEARCH.md` "GWC → theory" table (Patent 7 aperture-coupling architecture viability).
