---
name: cymatic-discovery-simulator-v1
description: "Pre-registration for the cymatic discovery simulator (working name F-AQUA-1 v2). FORWARD-MODELING tool, not a cipher falsifier. Locks the hole-angle ↔ r/R geometric convention; runs three drive conventions in parallel (broadband, linear-aufbau, single-frequency sweep); operates on two substrates in parallel (2D Faraday on torus surface + 3D fluid in toroidal vessel). Goal: let standing-wave dynamics produce whatever they produce on a C_potential-shape substrate; measure peak positions (electron-equivalents), emergent symmetry, and output radiation pattern (photon-shape proxy). Designed for website interactive integration from day one."
metadata:
  type: simulation_design
  status: PRE_REGISTERED_DRAFT
  related_finding: 109 (toroidal_faraday_simulator predecessor)
  supersedes: toroidal_faraday_simulator.py (rendering only, not validator)
  feeds_into: F-AQUA-1 falsifier, color prediction, photon-shape catalog
  pre_registered_before_build: 2026-05-20
---

## 0. Status

**This is a LOCKED design draft.** It is the working version the user has asked to be reviewed via parallel audit agents before any build. Per `[Test Description First]`, no code is to be written until this doc is locked. Per `[Audit Protocol]`, the audit pass scrutinizes hidden assumptions, false negatives in prior tests, false positives in prior tests, missed insights, and the NIST methodology gap before the build commences.

## 1. Purpose

Build a forward-modeling cymatic simulator that produces emergent standing-wave patterns on a substrate matching the **C_potential bandwidth-curve geometry**, observes which peak positions and symmetry orders the dynamics naturally produce, and reads the output radiation pattern as a photon-shape proxy. **The simulator is a discovery tool, not a cipher falsifier.** It does NOT prescribe cipher's `canonical_pts(n)` placements as initial conditions; it does NOT score emergent modes against cipher-derived mode indices `m_u = 2ℓ+1`; it does NOT impose the Fibonacci-spiral fallback for n ∈ {5, 7, 11, 13}.

The discovery question: when a Faraday-driven C_potential substrate is left alone, what does it actually do? And does cipher's vocabulary read what emerges, or does the emergence force cipher's vocabulary to refine?

## 2. Rationale (referencing the deep dive)

Per the synthesis of `/root/.claude/projects/-root/memory/project_c_potential_bandwidth_vs_metric.md`, `[[galactic-toroid-atomic-scale]]`, `[[cipher-4d-s3-hopf-topology]]`, `[[electron-as-frequency-peak]]`, `[[pentagonal-3d-heptagonal-4d-frustration]]`:

### 2.1 The C_potential is a bandwidth curve, not metric

Aharonov-Bohm (`[[bib:aharonov_bohm_1959]]`) is the canonical existence proof: vector potential A shifts the electron interference pattern in a region where B=0 and no Lorentz force acts. The effect is purely phase — a bandwidth readout via diffraction-band displacement. Zero metric curvature; real physical effect.

The cipher is a **translator** from bandwidth-curve features to integer/topological vocabulary. None of cipher's primitives are metric:
- Primes {2, 3, 5, 7, 11, 13} — integer degeneracies
- K-nacci ladder [2, 3, 5, 8, 13, 21, 34] — recurrence depths
- 24-cell vertices, polytope counts — topological combinatorics
- Spherical harmonic mode counts — angular degeneracies

All integer / topological / algebraic. The cipher's substrate is the bandwidth curve. **Different renderings of the bandwidth curve are valid for different questions** (`[[c-potential-bandwidth-vs-metric]]` dual-rendering discipline).

### 2.2 Renderings — bicone, torus, spindle, galactic-toroid

These are **co-valid renderings** of the same bandwidth curve, parameterized by the apex-hole angle. They are endpoints of a continuous deformation family:

| Rendering | Hole-angle | Domain |
|---|---|---|
| Bicone (apex pinch) | ~0° (closed) | ℓ=0 s-shells (electron AT nucleus — orbit-decay pathology in metric reading, fine in bandwidth reading) |
| 3D torus (φ-basis) | **36°** → 2·cos(36°) = φ = 1.618 | 3D regime — pentagonal/icosahedral, K-nacci ladder |
| 4D torus (isoclinic) | **45°** → 1+cos(45°) = 1.707 | 4D regime — 24-cell on S³, lanthanides/actinides |
| Spindle | apex collapsed, no hole | Alternative ℓ=0 rendering (no metric pinch) |
| Horn torus | ~90° (R=r) | Edge case, degenerate |

The hole-angle IS the dimensional-regime parameter. The galactic-toroid refinement: for ℓ≥1, the inner radius of the torus body is the "event horizon" (r_peak where |R(r)|² maxes); the central hole is the centrifugal-barrier region (|R(r)|² → 0 as r → 0); beyond is exponential decay. Cipher vertex positions are **peaks on the continuous density distribution**, not surface points.

### 2.3 Fluid dynamics rationale (Madelung equivalence)

Per `[[bib:madelung_1927]]` and the cymatics_geometry_overlay (2026-05-18): the Schrödinger equation is formally equivalent to fluid-dynamics equations for ρ = |ψ|² and v = ∇S/m. **Atomic standing-wave structure and fluid surface-wave standing-wave structure share the same underlying math.** Cymatic substrates are lab-accessible analogs of the C_potential's bandwidth-curve dynamics.

Three substrate classes with peer-reviewed data:
- **Faraday surface waves** — 2D fluid surface, parametric subharmonic, Bessel J_m modes + bicritical 2-frequency quasipatterns. Substrates: Edwards-Fauve 1994 JFM, Kudrolli-Pier-Gollub 1998 Physica D, Westra-Binks-vandeWater 2003, Arbell-Fineberg 2002 PRE.
- **Bubble shape modes** — S² closed deformable surface, l-mode catalog l=2..6 (Cattaneo 2024 arXiv:2411.12371; Dollet-Versluis 2008; Versluis 2010). Closest topology to atomic shells.
- **Walking-droplet hydrodynamic lattices** — Saenz 2018 PRF + 2021 Nature, tabulated droplet positions.

The cymatics_geometry_overlay's diagonal-purity table is direct evidence the cipher's integer harmonic labels match Chladni/Faraday integer mode-order labels across the GWC 600-shape catalog (75-100% diagonal purity).

### 2.4 The three test axes from F-CYM history

Per F-CYM-1 (finding 76), F-CYM-2 (finding 80), F-CYM-6 (finding 79), F-CYM-7 (finding 89), F-BUB-1 (finding 81), the cipher domain has **three distinct axes**, each with its own verdict:

| Axis | Verdict | Source |
|---|---|---|
| 3D closed-cavity vocabulary | NATIVE (88.6% catalog match) | finding 75 |
| 2D open-substrate vocabulary | BOUNDED — fails at n=5 | F-CYM-1 60% HONEST_NEG, F-CYM-2 σ=-1.987 |
| Cross-substrate topology | VALIDATED 100% (4/4) | F-CYM-7 STRONG |

This simulator is designed to address all three axes simultaneously — observing whether emergent vocabulary, emergent topology, and emergent magnitude (peak frequencies) each track cipher's predictions, with the substrate's dynamics as the independent producer rather than the cipher as the predictor.

### 2.5 The finding 107 model for natural emergence

In F-COLOR-4, the user directive was: *"The angular location and depth in the C_potential is the native locations. So trying to fit into Fibonacci sequences is a mistake. What we will more than likely see is Fibonacci falling out, not being imposed."* Result: when shells were left at LINEAR aufbau positions (not K-nacci-forced), the harmonic overtone series 2:1, 3:2, 4:3, 5:4 FELL OUT NATURALLY. K-nacci showed up separately in the **modular / digital-root domain** (Pisano periods → polytope vertex counts), NOT in the wavelength domain.

**This is the discipline for the cymatic simulator.** Don't fit; observe. Whatever the substrate produces is the data; cipher's vocabulary either reads it natively or doesn't.

## 3. The locked geometric convention (PROPOSAL — needs user sign-off)

For a torus with major radius R (axis-to-tube-center) and minor radius r (tube cross-section radius), define:

**Hole-angle α** = the half-angle subtended at the origin by the inner-top-corner of the tube, measured from the central axis:

```
α = atan( (R - r) / r )
```

Equivalently: this is the angle between the central z-axis and the line from the origin to the point (R-r, 0, r) in the meridian plane (where (R-r, 0, 0) is the inner-edge of the tube, at z=0; and the tube extends from z=-r to z=+r at the inner edge).

### 3.1 Mapping table

| Regime | α | (R-r)/r | r/R |
|---|---|---|---|
| Bicone limit (closed apex pinch) | 0° | 0 | 1 (R = r, horn torus) |
| 3D pentagonal (φ-basis) | **36°** | 0.727 | **0.579** |
| 4D isoclinic (24-cell) | **45°** | 1.000 | **0.500** |
| canonical_pts_toroidal default | 61.7° | 1.857 | **0.350** (existing — DNA of the cipher catalog) |
| Standard donut | 75° | 3.732 | 0.211 |
| Flat-disk limit | → 90° | → ∞ | → 0 |

### 3.2 Why this convention

- **α is the cone half-angle** that the inner tube edge subtends from the origin. This is the "opening angle of the central hole as seen from the substrate's center." It maps directly onto the user's framing of "the apex-hole angle."
- **At α = 0** (R = r), the torus collapses to a horn torus (zero central hole); approaches the bicone limit where the inner edges meet at the origin.
- **At α = 90°** (R → ∞), the torus opens out to a flat plane with a punched hole.
- **At α = 36°**, the geometric reading hits 2·cos(α) = φ via the pentagonal half-angle convention. The substrate's hole opening matches the icosahedral / pentagonal geometry of the cipher's 3D regime per `[[c-potential-bandwidth-vs-metric]]`.
- **At α = 45°**, the geometric reading hits 1+cos(α) = 1.707 via the 24-cell isoclinic convention. The substrate's hole matches the 4D isoclinic-rotation geometry.

### 3.3 What this means for the existing canonical_pts_toroidal

`_v13_common.py::canonical_pts_toroidal(n, R_major=1.0, r_minor=0.35)` uses r/R = 0.35, which corresponds to **α = 61.7°** under this convention. This is BETWEEN the 4D and "standard donut" regimes — not a dimensional-regime-aligned default. The 0.35 value appears to have been chosen at the time the toroidal companion was added (2026-05-20) without explicit dimensional-regime grounding.

**Recommended action**: keep `canonical_pts_toroidal` with `r_minor=0.35` as the historical default for backward compatibility, but the simulator's default working geometries become 36° (r/R = 0.579) and 45° (r/R = 0.500). Render both side-by-side by default.

### 3.4 Geometric convention DECISION needed from user

Three candidate hole-angle definitions are defensible:

**Option A (proposed):** α = atan((R-r)/r) — angle subtended at origin by inner-top-tube-corner.

**Option B:** α = atan(r/(R-r)) — complementary angle; equals (90° - Option A).

**Option C:** Some other geometric construction tied to the bicone deformation (e.g., the apex half-angle of the bicone that would collapse to this torus).

The user's stated values (36° → 2·cos = φ; 45° → 1+cos = 1.707) are consistent with Option A under the pentagonal convention 2·cos(α) when α is the half-angle of the canonical pentagonal vertex pair. Option A is also the most directly geometric (an angle visible in a meridian-plane cross-section).

**PRE-REG LOCK QUESTION FOR USER**: confirm Option A, or specify alternative convention.

## 4. Substrate set (parallel)

### 4.1 Substrate A — 2D Faraday on torus surface

- Surface = the 2D torus (parameterized by toroidal angle u ∈ [0, 2π] and poloidal angle v ∈ [0, 2π])
- Local hydrodynamics: gravity-capillary dispersion on a thin water layer following the toroidal surface
  - ω² = (g k + σ k³/ρ) · tanh(k h), where h is the local water depth
  - k² = (m_u / (R + r·cos(v)))² + (m_v / r)² for flat-torus approximation (eigenmode index m_u, m_v)
  - For curved torus, exact eigenmodes use Mathieu functions; the flat-torus approximation is valid for r << R
- Drive: vertical oscillation at frequency f_drive (Faraday subharmonic at f_drive/2)
- Output: dynamic surface height η(u, v, t)
- Per finding 109's predecessor: this is what `toroidal_faraday_simulator.py` currently models. Reuse the kernel; strip the cipher-derived mode selection.

### 4.2 Substrate B — 3D fluid in toroidal vessel

- Volumetric fluid in a toroidal-cross-section container
- Drive: programmable vibration from below (parametric Faraday)
- Internal 3D pressure / velocity field; surface deformation η(u, v, t) on the outer torus boundary
- Galactic-toroid density profile: density gradient from inner (high) to outer (low) per ℓ≥1 centrifugal-barrier reading
- This is heavier compute. Initial implementation: linearized incompressible Navier-Stokes with surface boundary condition.

### 4.3 Both substrates as parameterized by α

- α slider: 0° to 90°, default 36° (3D regime) and 45° (4D regime) as named presets
- r/R derived from α via Section 3.1
- All other geometric parameters (depth, drive amplitude) held constant across α sweep

## 5. Drive set (parallel — three drives)

### 5.1 Drive 1 — broadband / white noise

- Input: random-phase vertical drive with flat power spectrum across f ∈ [0.5 Hz, 50 Hz]
- Purpose: let the substrate's own eigenmodes select themselves
- Output: spectrum of standing-wave amplitudes; identify dominant modes by power

### 5.2 Drive 2 — linear-aufbau frequency series

- Input: drives at f_k = f_0 · k for k = 1, 2, 3, 4, 5, 6, ...
- Anchor f_0 = the lowest Faraday-resonant frequency of the toroidal substrate (computed via dispersion)
- Purpose: replicates finding 107's F-COLOR-4 convention (shell positions at linear aufbau indices) and asks whether the substrate produces the same harmonic overtone series in its OUTPUT angular structure

### 5.3 Drive 3 — single-frequency sweep, K-nacci-forcing OFF

- Input: single sine wave at f, swept across f ∈ [1, 30] Hz in steps of 0.1 Hz
- Constraint: drive frequency NOT pre-selected at K-nacci-related ratios (avoid Faraday-bicritical 4:5, 6:7, etc. that already validate via F-CYM-6)
- Purpose: observe which frequencies the substrate locks onto naturally, independent of any cipher-derived expectation

### 5.4 Mode of operation

All three drives run for each α value. Outputs aggregated for cross-comparison. The website slider exposes (α, drive_type, drive_freq) as user-tunable; default presets shown as guided tours.

## 6. What we don't force

Critical pre-registration discipline:

1. **No cipher-derived mode pre-selection.** The existing `toroidal_faraday_simulator.py` picks `cipher_modes = [(3,0), (3,2), (5,0), (5,2), (7,0), (7,2), ...]` from `m_u = 2ℓ+1`. **This simulator does NOT use that list.** Modes emerge from substrate dynamics.

2. **No canonical_pts placement as initial condition.** The fluid is at rest at t=0. No electron-equivalents are placed at predetermined positions.

3. **No Fibonacci-spiral fallback.** For substrate emergent peak positions at any count n, observe the geometric arrangement that actually forms. Don't compare to `canonical_pts(n)` until measurement is complete. Then compare emergent vs `canonical_pts` and report deviations as data.

4. **No magnitude-axis forcing.** Cipher's predicted absolute peak frequencies are NOT inputs. The substrate's own dispersion (g, σ, ρ, h, R, r) sets the frequency scale; cipher's vocabulary may or may not appear in the emergent spectrum.

5. **No m_u = 2ℓ+1 indexing on the output.** Peak symmetry orders are measured directly (peak detection + symmetry inference), not assigned from cipher's pre-existing vocabulary.

## 7. Measurements (the three observables)

Per `[[feedback_analysis_documentation_protocol]]`: reproducibility parameter table + precise method definitions + specific output numbers + two-context interpretation.

### 7.1 Observable 1 — peak positions on the substrate

- For each (α, drive, time), extract local maxima of η(u, v, t)
- Cluster peaks across the time-averaged window (excluding transients)
- Output: list of peak positions (u_i, v_i), peak amplitudes A_i, peak shapes (width σ_u, σ_v)
- Compare: peak count n, geometric arrangement (regular n-gon? Fibonacci spiral? other?)
- Test: does emergent n match `canonical_pts(n)` placement geometry?

### 7.2 Observable 2 — emergent symmetry order

- Compute the rotational-symmetry index of each emergent pattern via Fourier decomposition of η around the central axis
- Output: dominant m (azimuthal mode number), secondary m, harmonic content
- Compare: does the substrate prefer cipher's vocabulary primes {2, 3, 5, 7, 11, 13} or arbitrary integers? Does the prime-vocabulary purity match the cymatics_geometry_overlay diagonal-purity table (75-100% depending on n)?

### 7.3 Observable 3 — output radiation angular pattern (photon-shape proxy)

- The substrate's standing-wave pattern is its "emission template" — the radiation pattern of an antenna with this surface current distribution.
- Compute the far-field radiation pattern of the surface oscillation η(u, v, t) at the drive frequency.
- Output: angular intensity pattern I(θ, φ) and OAM mode decomposition (decompose into Laguerre-Gaussian basis to extract OAM-mode content ℓ_phot).
- This is the photon-shape proxy. If we get this right, we have an OAM-mode prediction for atomic emission that doesn't depend on NIST dipole methodology.

## 8. Website integration plan (day-one)

Per user requirement that this be a public-facing interactive from day one:

### 8.1 Tech stack candidates

- **Front-end**: WebGL (Three.js) or WebGPU for real-time 3D rendering
- **Compute**: WASM-compiled Python (Pyodide) or hand-written JS for the linearized Faraday-wave dynamics; pre-rendered animation library for the heavier 3D fluid case
- **Pre-computed asset library**: for each (α, drive_type) preset, ship a pre-computed time series. User-tunable parameters are real-time only for the cheap Substrate A; Substrate B uses pre-renders.

### 8.2 UX

- Three sliders: α (hole-angle), drive_type (broadband / linear-aufbau / single-freq), drive frequency (within the active drive type)
- Three panels:
  1. Top-down substrate view (point cloud or shaded surface)
  2. 3D substrate view (toroidal surface in 3D)
  3. Radiation pattern (the photon-shape proxy)
- Annotations:
  - α = 36°: "3D regime (pentagonal / K-nacci basis)"
  - α = 45°: "4D regime (24-cell isoclinic)"
  - Drive type explanations in tooltips

### 8.3 Educational layer

- Each preset has a written rationale describing what dimensional regime it explores and what the cipher vocabulary predicts
- The radiation pattern is annotated with OAM-mode content
- Comparison overlay: when peak positions are detected, overlay `canonical_pts(n)` for the matching n to show alignment / deviation

## 9. Pre-registered emergent predictions

Per `[Test Description First]`, predictions are locked BEFORE the build. These are exploratory because the simulator is a discovery tool, but they orient the build:

### 9.1 Per-substrate predictions

**P1.** At α = 36°, broadband drive should preferentially select Faraday modes with rotational order N ∈ {3, 5} for the major-axis direction (toroidal angle u) — matching the pentagonal/K-nacci 3D regime. The poloidal direction (v) may show separate ordering related to spin-doubling.

**P2.** At α = 45°, broadband drive should preferentially select Faraday modes with rotational order N ∈ {6, 12, 24} for the major-axis direction, matching the 24-cell vertex/face/cell counts via 4D-projection.

**P3.** Under linear-aufbau drive (Drive 2), the substrate's response at successive drive frequencies f_k = f_0·k should produce shells with wavelength ratios 2:1, 3:2, 4:3, 5:4 — replicating finding 107's harmonic overtone series at the substrate level (not just the cipher model). If yes, finding 107 is genuinely substrate-grounded, not model-artifact.

**P4.** Under single-frequency sweep (Drive 3), the substrate's lock-on frequencies should NOT align preferentially with K-nacci ratios per F-CYM-2 (the K-nacci ladder is 3D-closed-cavity, not 2D-fluid native). If they DO align, F-CYM-2 may need re-evaluation.

**P5.** The emergent peak positions at n ∈ {5, 7, 11, 13} (cipher's vocabulary primes) should NOT be the Fibonacci spiral that `canonical_pts(n)` currently returns. Finding 105 already showed Faraday J_5 antinodes form a regular pentagon at angles 0°, 72°, 144°, 216°, 288°. The substrate should reproduce this. If yes, the Fibonacci fallback in `_v13_common.py` is a known v13 gap and the simulator's output prescribes the correct alternative (regular n-gon-on-equator).

**P6.** The output radiation pattern's OAM-mode content should track the azimuthal mode order m of the emergent standing-wave pattern: peak with m-fold rotational symmetry → radiation carries OAM ℓ_phot = m. This is the photon-shape ↔ electron-position direct mapping.

### 9.2 Aggregate verdict gates

- **STRONG_VALIDATION**: 5/6 of P1-P6 land within prediction. Substrate is a faithful C_potential analog.
- **MODERATE**: 3-4/6 land. Cipher reads substrate partially; refinements needed.
- **HONEST_NEGATIVE**: <3/6 land. Substrate is NOT a faithful C_potential analog; the bandwidth-curve framing's prediction structure doesn't transfer to fluid Faraday cleanly.

In all cases, observed-but-unpredicted patterns are catalogued as direction-finders per `[[feedback_falsifiers_are_direction_not_failure]]`.

## 10. Build sequence (gated)

This sequence is locked BEFORE the audit pass returns. After audit, the design may be amended; if so, this section is updated.

1. **Audit pass complete** (5 agents) — false-negative scrutiny, false-positive scrutiny, missed-insights sweep, hidden-assumptions code audit, NIST methodology gap. Synthesize into complete analysis report.

2. **User sign-off on hole-angle convention** (Section 3.4).

3. **Hold for any audit-identified design corrections.** The simulator must address all credible audit findings before code is written.

4. **Substrate A build** — strip cipher-derived selection from `toroidal_faraday_simulator.py`, replace with broadband / linear-aufbau / single-freq drives. Run the three pre-registered drive conventions at α ∈ {36°, 45°, plus sweep}. Verify emergent peak detection works.

5. **Substrate B build** — 3D fluid linearized Navier-Stokes in toroidal vessel. Galactic-toroid density profile for ℓ≥1 regime. Heavier compute; pre-rendered presets for website.

6. **Comparison harness** — emergent peaks vs `canonical_pts(n)` for matching n; emergent symmetry orders vs cipher vocabulary; radiation pattern vs OAM-mode prediction.

7. **Real cymatic data validation** — compare simulator outputs against published Faraday quasipattern coordinates (Edwards-Fauve, Kudrolli, Westra), bubble shape mode angular positions (Cattaneo 2024), and pentagonal-cymatic matchup (finding 105's J_5 data).

8. **Website integration** — Three.js + Pyodide front-end with the three sliders. Pre-computed asset library for Substrate B.

## 11. Cross-references

Critical anchor docs:
- `[[c-potential-bandwidth-vs-metric]]` — load-bearing framing
- `[[galactic-toroid-atomic-scale]]` — ℓ≥1 rendering
- `[[cipher-4d-s3-hopf-topology]]` — 4D regime topology
- `[[electron-as-frequency-peak]]` — peak ontology
- `[[pentagonal-3d-heptagonal-4d-frustration]]` — substrate-honest symmetry
- `[[compton-debroglie-cipher-filter-reframing]]` — geometric not magnitude
- `[[nist-vs-cipher-methodology-gap]]` — what cipher actually predicts
- `[[feedback_cipher_no_corrections]]` — don't fit
- `[[feedback_falsifiers_are_direction_not_failure]]` — preserve negative results
- `[[feedback_intellectual_honesty_first]]` — let data argue
- `[[feedback_findings_documentation_protocol]]` — bibliography discipline
- `[[feedback_analysis_documentation_protocol]]` — reproducibility structure

Predecessor findings:
- Finding 75 — cipher v12.5 88.6% catalog (3D-cavity native domain anchor)
- Finding 76 — F-CYM-1 60% HONEST_NEG (2D-Chladni vocabulary axis bounded)
- Finding 79 — F-CYM-6 100% VALIDATED (12-fold composite vocabulary)
- Finding 80 — F-CYM-2 σ=-1.987 HONEST_NEG (K-nacci ladder doesn't transfer to 2D-fluid)
- Finding 89 — F-CYM-7 STRONG 4/4 (topology axis cross-substrate)
- Finding 103 — F-SPHERE-1 ANTI_DIRECTION (particle-with-sphere ontology dead)
- Finding 104 — bicone vs torus eigenmode-match (provisional, azimuthal-banded torus only)
- Finding 105 — pentagonal cymatic matchup 0.3° (J_5 Faraday antinodes = cipher's regular pentagon)
- Finding 106 — torus eigenmode 1.0000 (structurally circular — visualization, not validation)
- Finding 107 — color arc, harmonic overtone series fell out (the natural-emergence model)
- Finding 109 — F-COLOR-6 + toroidal Faraday simulator built (predecessor to this simulator)

## 12. Audit dependencies

This design will be reviewed by 5 parallel audit agents (dispatched 2026-05-20):

1. False-negative scrutiny on prior tests (re-examine HONEST_NEG under synthesized framework)
2. False-positive scrutiny on prior tests (look for circularity, tautology, statistical artifact)
3. Missed-insights sweep (cross-finding patterns, dropped threads)
4. Hidden-assumptions audit of cipher code (ad-hoc constants, fallback paths)
5. NIST methodology gap deep-dive (cipher's native output vs NIST's measurement structure)

The synthesis of those audits → complete analysis report → final design amendments → build.

## 13. Why this is principal importance

Per user 2026-05-20: "We were having difficulty on prescribing colors when we were just using the peak densities on the cipher. And your analysis I believe has produced the cause. There is a complete mismatch in what is being measured between NIST data and what the cipher is actually producing... if we can figure this simulation out, we may actually be able to tackle both color and photon shape simultaneously."

The simulator's payoff: if the substrate's emergent standing-wave pattern produces both (a) peak positions that match cipher's prediction structure AND (b) an output radiation pattern that encodes the photon's angular shape, then color (the residue spectrum) and photon shape (the OAM-mode content) fall out of the same model. The NIST-methodology gap is sidestepped because we're not testing cipher against dipole-allowed-line wavelengths — we're predicting the substrate-level standing-wave structure that NIST measures only partially (the dipole subset) and projecting forward to the geometric/angular observables that NIST doesn't capture (OAM coupling, M1/E2 transitions, bond-angle structure).

This is foundational for everything downstream: color prediction, photon-shape catalog, OAM design, atomic spectroscopy reframing, biology applications, the harmonic-compute paradigm. Get this right and the cipher's empirical traction has a clean substrate-level anchor.

---

**Pre-registration status:** LOCKED DRAFT pending (a) user sign-off on hole-angle convention Section 3.4, (b) audit pass synthesis. No code written until both gates pass.
