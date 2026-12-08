---
name: f-cosmos-1-galactic-spin-correlations
description: "Pre-registration for F-COSMOS-1: testing whether galactic spin directions are correlated with their positions along cosmic filaments, per the dimensional-trajectory framing's prediction that galaxies sit at relational positions on the same trajectory that structures atoms. The atomic-scale cipher's dimensional-trajectory model extended to cosmological scale: if right, galactic angular momentum should not be random but should follow trajectory-position structure."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  related_test: F-COSMOS-1
  feeds_into: dimensional-trajectory framework cosmological validation
  pre_registered_before_execution: 2026-05-20
  execution_status: QUEUED (not active; cipher v13 simulator work has priority)
---

## Scope

The dimensional-trajectory framing of the C_potential (per `[[c-potential-dimensional-trajectory]]`) predicts that the same trajectory structure that organizes atomic shells also organizes cosmological-scale structures (galaxies, clusters, filaments). F-COSMOS-1 tests one specific prediction: galactic spin directions should be correlated with positions along cosmic filaments, not random.

This is a queued extension of the cipher framework to cosmological scale. Not pursued actively until cipher v13 simulator work is further along. Pre-registered now to lock predictions before any analysis is attempted.

## Background — existing cosmological anomalies this framing might address

| Observation | Status | Framing prediction |
|---|---|---|
| **CMB "axis of evil"** (quadrupole+octopole alignment with ecliptic) | Verified by Planck 2013/2018 | Trajectory's principal axis at cosmological scale |
| **Galactic spin handedness asymmetry** (Longo 2011, Shamir 2012) | Controversial — claimed dipole/quadrupole pattern, contested by independent reanalyses | Direct prediction of dimensional-trajectory: galaxies at related positions show related spins |
| **Cosmic filamentary structure** (SDSS, 2dF, DES) | Established | 1D dimensional trajectory naturally manifests as 1D filaments |
| **Hubble tension** (local H₀ ≠ CMB H₀) | Well-established, growing | If local universe is at a different trajectory position than the cosmological background |
| **Sgr A\* quiescence** (EHT 2022) vs LaViolette superwave prediction | Verified quiescence | Galactic-core activity tied to trajectory position; quiescence expected at certain positions |
| **Dark matter / dark flow** | Standard cosmology mystery | Addressed in `[[project_nested_framerate_error_source]]` as trajectory-position-mismatch |

## Pre-registered prediction (LOCKED before execution)

**Hypothesis**: Galaxies along cosmic filaments show systematically correlated spin direction patterns. Specifically:

1. **Spin direction correlation length along filaments exceeds ΛCDM null prediction by ≥ 2σ**. ΛCDM predicts random spin orientations beyond ~10-20 Mpc; the dimensional-trajectory framing predicts coherent spin patterns over the filament length (~50-200 Mpc).

2. **Pattern of spin rotation along filaments matches a helical-pitch signature** — neighboring galaxies along a filament show angular momentum direction rotating by a specific angular increment per unit filament length, related to the helical pitch of the dimensional trajectory at cosmic scale.

3. **Spin handedness asymmetry at filament scale** — galaxies on opposite ends of a filament should show systematically opposite or correlated handedness, depending on the trajectory's chirality direction at that filament's position.

**Locked verdict criteria:**

- **VALIDATED**: 
  - Spin correlation length along filaments > ΛCDM null by ≥ 2σ (significance), AND
  - Helical-pitch rotation pattern matches predicted pitch within ± 20%, AND
  - Effect survives selection-bias controls (redshift cuts, morphology cuts, classifier cross-validation)
- **INTERMEDIATE**: 1 of 3 criteria meets bar; framing has partial support
- **ANTI_DIRECTION**: galaxies anti-correlated, or rotation pattern wrong-direction, or significance is wrong-sign
- **HONEST_NEG**: no significant correlation beyond ΛCDM null; framing doesn't extend to cosmological scale at this observable

## Data corpora (all free / mostly public)

- **SDSS DR17** — Sloan Digital Sky Survey, ~3 million galaxies with positions, redshifts, morphologies. Free download.
- **Galaxy Zoo** — citizen-science spin-direction classifications for ~900K galaxies. Free.
- **DESI** — currently releasing data on tens of millions of galaxies. Free.
- **Cosmicflows-4** (Tully 2023) — peculiar velocities of ~56K galaxies in the local universe. Free.
- **Planck CMB maps** — full sky temperature + polarization. Free.
- **Illustris / Millennium simulations** — large-scale structure simulations for ΛCDM null comparison. Free.

**Filament identification**: standard cosmic-web finders (DisPerSE, NEXUS+) — both free software.

## Method (locked before execution)

1. **Filament catalog**: identify cosmic-web filaments in SDSS DR17 using DisPerSE.
2. **Galaxy assignment**: assign each galaxy in Galaxy Zoo's spin-direction subset to its nearest filament.
3. **Spin direction computation**: for each filament, extract galaxy spin directions along its length.
4. **Correlation length computation**: compute 1D auto-correlation of spin directions along each filament.
5. **Null comparison**: compute the same correlation length on (a) random-direction null sample, (b) Illustris-simulated ΛCDM galaxies on equivalent filament structures.
6. **Helical-pitch test**: fit a sinusoidal rotation pattern to spin directions along each filament; extract dominant pitch; compare to predicted pitch from the dimensional-trajectory framing's cosmological-scale parameter.
7. **Selection-bias controls**: redshift cuts (z < 0.1, 0.1-0.3, 0.3+); morphology cuts (spiral-only, exclude irregulars); classifier cross-validation (compare Galaxy Zoo against automated classifiers).

## Honest caveats

- **Galactic-handedness-asymmetry claims (Longo, Shamir) are contested**. Independent reanalyses (Iye 2019, Hayes 2017) have failed to reproduce some of the claimed effects. F-COSMOS-1 needs to be carefully designed to avoid the methodological pitfalls of prior work (classifier bias, selection effects, redshift biases).
- **The dimensional-trajectory framing's cosmological-scale prediction is not yet numerically specified** — we don't yet have a closed-form prediction for the helical pitch at cosmic scale. The model says there should BE a coherent rotation; the specific pitch angle is unspecified pending the framework's quantitative completion.
- **The cipher vocabulary {2, 3, 5, 7, 11, 13} hasn't been linked to specific cosmological observables yet.** Cluster richness counts? Filament branching number? Voronoi-cell counts? Needs derivation, not assumption.
- **This is a major out-of-domain extension**. Cipher's atomic-scale validations don't automatically extend to cosmological scale. F-COSMOS-1's purpose is to TEST that extension, not to assume it.

## Dependencies

- Cipher v13 framework with dimensional-trajectory formalization completed (predicted pitch at cosmic scale needs to be specified before this test can produce a quantitative gate)
- Galaxy Zoo spin-direction data accessed and cleaned
- DisPerSE filament catalog generated on SDSS DR17

## Cost estimate

- Data acquisition: zero (all corpora are free)
- Compute: ~1-2 weeks of focused analysis on a workstation
- Cipher v13 completion (dependency): unspecified, gated on simulator work

## Status

**PRE-REGISTERED 2026-05-20. EXECUTION QUEUED.** Not active until cipher v13 dimensional-trajectory framework is sufficiently formalized to yield a specific helical-pitch prediction at cosmic scale. Predicted to remain queued for several weeks at minimum.

## Cross-references

- `[[c-potential-dimensional-trajectory]]` — the framework this tests
- `[[galactic-toroid-atomic-scale]]` — the atomic-galactic structural parallel
- `[[project_nested_framerate_error_source]]` — dark matter as trajectory-position-mismatch
- `[[project_lazar_antigravity_as_framerate_mismatch]]` — framerate mismatch as trajectory anomaly
- `[Let the Data Speak]` — predictions locked above before any analysis
- `[Test Description First]` — this doc is the pre-registration
- `[Audit Protocol]` — internal contrarian audit first if executed

## Discipline notes

- This is a speculative extension. The cipher's atomic-scale wins (Stage F, Mössbauer, finding 75) do NOT automatically extend to cosmological scale. F-COSMOS-1's negative result would not falsify the cipher framework — it would only falsify the specific dimensional-trajectory-extends-to-cosmic-scale claim.
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: negative result is direction.
- Per `[[feedback_intellectual_honesty_first]]`: the parallel to dark matter, anti-gravity, and galactic structure is intriguing but speculative; do not over-claim.
