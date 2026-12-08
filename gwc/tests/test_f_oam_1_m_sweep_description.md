---
name: f-oam-1-m-sweep-cipher-symmetry-photon-coupling
description: "Pre-registration for F-OAM-1: m-sweep experiment testing whether cipher's symmetry-class prediction for filled atomic shells (m=3 p-shell, m=5 d-shell, m=7 f-shell at angular-eigenmode level) matches the OAM-mode coupling strength of incident structured light. The single highest-leverage hardware test in the project per `[[cipher-as-symmetry-class-classifier]]` framing. Tests on the axis cipher actually predicts on (OAM symmetry), bypasses the NIST methodology gap entirely."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  related_test: F-OAM-1
  feeds_into: cipher-as-symmetry-class-classifier framework lock
  pre_registered_before_execution: 2026-05-20
  dependencies: experimental access to Schmiegelow Ca+ platform OR Schulz Rydberg platform
---

## Scope

The cipher's central post-audit claim (per `[[cipher-as-symmetry-class-classifier]]`) is that it predicts angular symmetry classes for atomic shells via `canonical_pts(occupancy/2)` at the angular-eigenmode level (bicone-doubled per Mössbauer adjudication). The photon emitted from a transition involving an m-fold symmetric shell should carry m-fold OAM. F-OAM-1 tests this directly.

This is the experiment that would either consolidate or break the symmetry-class-classifier framing's full reach. It is the single highest-leverage hardware test in the project.

## Background — the data gap

The published OAM-photon-atom coupling literature is dominated by m = ±1 and m = ±2 experiments. Lasers at higher m are technically harder to produce (typically via spatial light modulators or spiral phase plates with increasing fabrication tolerance). Cipher's specific high-fold predictions (m=3, m=5, m=7) for closed and partially-filled shells are systematically absent from the published corpus per the OAM corpus review in `external_research/rerun_C_color_5_compton_debroglie_oam_2026-05-20.md`.

Notable existing data points:
- **Schmiegelow et al. 2016** (Nature Comm): m=1 OAM transfer to a Ca⁺ ion's E2 (electric quadrupole) transition; the LG (Laguerre-Gauss) photon's OAM was demonstrated to drive transitions forbidden for plane-wave light. Single m value tested.
- **Schulz et al. 2020**: m=30 Rydberg-state sculpting; out-of-domain (Rydberg states are far from ground; bypass cipher's ground-shell geometry prediction)
- **Tabosa & Petrov 1999**: m=2 OAM in Rb cold atoms via stimulated Raman; ground-state, but only m=2 tested
- **Andersen et al. 2006**: m=1 vortex storage in BEC
- **Verbeeck et al. 2010**: OAM electron vortex beams, separate from photon-atom coupling

**No published study has swept m ∈ {1, 2, 3, 5, 7} on the same atomic species with the same ground-state preparation.** This is the gap F-OAM-1 fills.

## Predictions (LOCKED before execution per `[Let the Data Speak]` + `[Test Description First]`)

For a chosen atomic species (Ca⁺ is the recommended platform — Schmiegelow demonstrated single-ion sensitivity), F-OAM-1 sweeps photon OAM mode m ∈ {1, 2, 3, 5, 7} and measures coupling strength to a chosen quadrupole transition (e.g., 4²S₁/₂ → 3²D₅/₂ in Ca⁺, the same transition Schmiegelow used).

**Cipher's prediction per `[[cipher-as-symmetry-class-classifier]]` + `[[bicone-doubling-adjudicated-by-mossbauer]]`:**

| Transition involves | Cipher's angular-eigenmode prediction | Predicted dominant OAM mode |
|---|---|---|
| s ↔ d (4s ↔ 3d): involves ℓ=2 d-shell angular structure | `canonical_pts(5)` = pentagonal | **m = 5 should peak** |
| s ↔ p (4s ↔ 4p): involves ℓ=1 p-shell angular structure | `canonical_pts(3)` = triangular | **m = 3 should peak** |
| s ↔ f: involves ℓ=3 f-shell angular structure | `canonical_pts(7)` = heptagonal | **m = 7 should peak** |
| s ↔ s (no angular structure change): | n/a — multipole-forbidden | All m equally weak |

**LOCKED quantitative criterion:**

For the s ↔ d transition (Ca⁺ 4²S₁/₂ → 3²D₅/₂, the established Schmiegelow demonstration target):

- **VALIDATED**: coupling strength at m=5 exceeds m=1, 2, 3, 7 by ≥ 2σ measurement statistical significance, AND m=5 enhancement is ≥ 30% above m=1 baseline
- **INTERMEDIATE**: m=5 is the strongest coupling but enhancement is 10-30% over m=1
- **ANTI_DIRECTION**: a different m value (m=2 most likely under conventional QM dipole-via-vortex-gradient picture) is the strongest coupling
- **HONEST_NEGATIVE**: no m-dependence beyond statistical noise; cipher's symmetry-class-to-photon-OAM mapping is falsified

For s ↔ p (Ca⁺ 4²S₁/₂ → 4²P₁/₂, dipole-allowed E1 transition; cipher predicts m=3 dominance over conventional m=1):
- Same gates with m=3 as the cipher prediction

**Pre-registered hypothesis chain:**
- If both s↔d (m=5) AND s↔p (m=3) land VALIDATED: the symmetry-class-to-photon-OAM mapping is empirically locked
- If s↔d (m=5) lands but s↔p (m=3) doesn't (or vice versa): partial framework support; need to investigate why one shell axis transfers and the other doesn't
- If neither lands: framework's photon-shape extension is falsified; cipher's classification applies to atomic shells but not to their radiation

## Method

### Locked hardware constraints (proposed for an experimentalist collaborator):

| Parameter | Value | Notes |
|---|---|---|
| Atomic species | Ca⁺ | Schmiegelow platform precedent; single-ion sensitivity |
| Trap | Linear Paul trap | standard ion-trap quantum optics |
| Cooling | Doppler cooling on 4²S₁/₂ → 4²P₁/₂ (397 nm) | standard |
| Excitation transition (primary) | 4²S₁/₂ → 3²D₅/₂ at 729 nm (E2, quadrupole) | Schmiegelow target |
| Excitation transition (secondary) | 4²S₁/₂ → 4²P₁/₂ at 397 nm (E1, dipole) | cross-check |
| OAM beam preparation | spatial light modulator (SLM) or holographic mask | standard |
| m values | {1, 2, 3, 5, 7} | five values; LOCKED before execution |
| Per-m measurement | Rabi frequency at fixed pulse area | extract coupling strength |
| Repetition | n ≥ 50 measurements per m value | statistical significance |
| Beam alignment | LG mode centered on ion to within 0.5 μm | critical for OAM transfer |
| Polarization | LCP/RCP each measured separately | spin-orbit factoring |

### Pre-registered analysis

1. Per m, compute mean Rabi frequency Ω(m) ± σ
2. Normalize by m=1 baseline: Ω_norm(m) = Ω(m) / Ω(1)
3. Locked verdict criterion: argmax(Ω_norm) = 5 for s↔d, = 3 for s↔p (per cipher's prediction)
4. Statistical test: bootstrap CI; p < 0.01 for cipher's predicted m being strictly larger than baseline

## Falsifiers

- F-OAM-1-FAIL-1: If argmax(Ω_norm) for s↔d is m=2 (the conventional QM prediction via E2 selection rules), cipher's photon-symmetry prediction is falsified for this transition.
- F-OAM-1-FAIL-2: If Ω_norm is flat across m ∈ {1, 2, 3, 5, 7} within measurement noise, no symmetry-class signal exists; cipher applies to atomic structure but not photon-atom coupling.

## Dependencies + collaboration ask

This is a hardware experiment outside this project's compute scope. Required:
- Single-ion trapping expertise (Ca⁺ Paul trap)
- LG-mode laser preparation (SLM + characterization)
- Single-ion fluorescence detection
- Collaboration with an ion-trap quantum optics group

Schmiegelow's group at TU Munich has done exactly this style of experiment for m=1. Krenn / Padgett groups have OAM-beam expertise. A collaboration approach: propose F-OAM-1 as a follow-on to Schmiegelow 2016, with a clear pre-registration in hand and predicted outcomes ready.

Estimated cost: m-sweep + statistics on existing platform ~ 3-6 months of grad student time. Not industrial-scale.

## What it would mean

**If VALIDATED**: cipher's symmetry-class prediction extends to photon-atom coupling. Atoms and their emitted/absorbed light share symmetry class predictably. This opens a designable channel for OAM-coded atomic transitions, with implications for OAM-based quantum information, structured-light spectroscopy, and the cipher framework's core claim about angular structure transfer.

**If FALSIFIED**: cipher's atomic-shell classification still stands (it's empirically validated at the bond-angle / Mössbauer / catalog-match levels), but its extension to photon-shape doesn't reach. We need to find what the photon's OAM content is actually controlled by.

## Cross-references

- `[[cipher-as-symmetry-class-classifier]]` — the framework this tests
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — the angular-eigenmode reading
- `[[compton-debroglie-cipher-filter-reframing]]` — geometric/topological axis framing
- `[[nist-vs-cipher-methodology-gap]]` — why this is the right test (vs NIST wavelength tests)
- `external_research/rerun_C_color_5_compton_debroglie_oam_2026-05-20.md` — OAM corpus gap
- Schmiegelow et al. 2016 "Transfer of optical orbital angular momentum to a bound electron" Nature Communications 7:12998
- Schulz et al. 2020 "Generation of helical Rydberg atoms with sculpted OAM light"

## Discipline anchors

- `[Let the Data Speak]` — predictions LOCKED above; do not retune
- `[Take the Time to Get It Right]` — this is the highest-leverage test; warrant a careful proposal
- `[Test Description First]` — this doc IS the pre-registration
- `[Audit Protocol]` — internal contrarian audit first if this gets executed
- `[[feedback_falsifiers_are_direction_not_failure]]` — falsified outcome is direction-finding, not framework collapse

## Amendment 2026-05-22 — function-selection error (from Finding 113 / Test E-1)

E-1 (`findings/113_e1_oam_symmetry_overlap_consistency.md`) found that this
pre-registration's prediction table holds only under `canonical_pts_regular`
(the planar regular n-gon — the *cymatic* geometry), NOT under the
`canonical_pts` "bicone-doubled" placement cited in §Scope. Under the
3D bicone-halved `canonical_pts`, the d and f shells are azimuthally FLAT
(no OAM selectivity). **Before execution, this pre-registration must be amended
to specify `canonical_pts_regular` as the prediction geometry**, and the
"pentagonal / heptagonal" descriptions reconciled accordingly. Predictions
otherwise unchanged (p→m3, d→m5, f→m7 all hold under `canonical_pts_regular`).

## Status

**PRE-REGISTERED 2026-05-20. EXECUTION QUEUED. AMENDMENT PENDING (see above, 2026-05-22).** Hardware collaboration required before execution. Companion to user-decision item 10 (F-CYM-1b heptagon Chladni hardware) and item 11 (Mössbauer EFG, now COMPLETED) in the pre-flight checklist.
