---
name: f-cosmological-symmetry-topology
description: "F-COSMOLOGICAL-SYMMETRY-TOPOLOGY: alternative cosmological test approach. Tests SYMMETRY-CLASS / TOPOLOGY axis at Cycle 5+ scales (the direction-finder from T4.2/T4.3/T4.4 HONEST_NEG). Rather than continuous magnitudes (BAO, cluster mass, rotation curves), tests SYMMETRY/TOPOLOGY observables: CMB hemispherical asymmetry, large-scale structure topology, cosmic web filament chirality. Pre-registration of HOW cipher reads cosmological topology."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-COSMOLOGICAL-SYMMETRY-TOPOLOGY
  reading_modes_tested:
    - Topology axis reading at cosmic scale (per `[[project_cipher_two_axis_domain_split]]`)
    - Symmetry-class classifier (cipher's native domain per `[[project_cipher_as_symmetry_class_classifier]]`)
    - Cycle 5+ K=13 untested scale
    - Helical chirality at cosmic-web filament scale
    - VERTEX-LEVEL per-region topology classification
  date: 2026-05-21
---

## Scope and motivation

T4.2 (large-scale structure clustering), T4.3 (galaxy rotation curves), T4.4 (cluster mass profile) all returned HONEST_NEG when tested with continuous-magnitude observables at cosmic scale. The direction-finders consolidated into a discipline lesson: per `[[project_cipher_two_axis_domain_split]]` and `[[project_cipher_as_symmetry_class_classifier]]`, cipher's NATIVE domain is the SYMMETRY-CLASS / TOPOLOGY axis, NOT continuous magnitudes (which are domain-restricted to 3D closed cavities + spherical deformable surfaces).

At cosmic scale, the continuous-magnitude axis is the WRONG axis to test on. The topology axis survives across transmission media (per `[[substrate-independence-topological-confirmed]]`) and is cipher's universal axis. F-COSMOLOGICAL-SYMMETRY-TOPOLOGY is the direction-finder testing cipher at its native axis at cosmic scale.

The test asks: does cipher's framework predict the SYMMETRY-CLASS / TOPOLOGY of cosmological observables — specifically the hemispherical asymmetry direction (categorical), large-scale structure topology (Minkowski functionals signature), and cosmic-web filament chirality (handedness)?

This is a companion to F-CMB-AXIS-DERIVATION. Both test cipher at cosmic scale, but:
- F-CMB-AXIS-DERIVATION tests a SPECIFIC numerical axis direction (l, b) — requires upstream framework work
- F-COSMOLOGICAL-SYMMETRY-TOPOLOGY tests CATEGORICAL topology observables — executable now under existing framework

## Observable + data source

**Observable A — CMB hemispherical asymmetry**: per Hansen et al. 2004 and Hoftuft et al. 2009, CMB power is statistically anisotropic between two hemispheres. The asymmetry direction (vector pointing from low-power to high-power hemisphere) is categorical (L vs R hemisphere label) AND has a specific angular orientation.

**Observable B — Large-scale structure topology**: Minkowski functionals (volume V₀, surface area V₁, integral mean curvature V₂, Euler characteristic V₃) of the cosmic-web at multiple smoothing scales. Topology signature is a categorical structural fingerprint.

**Observable C — Cosmic-web filament chirality**: filament handedness distribution in galaxy spin alignments along filaments. Per Tempel et al. 2013, Codis et al. 2018, there is observed alignment between galaxy spins and host filament axes. Chirality of this alignment is a topological observable.

**Data sources** (free public):
- Planck 2018 official CMB maps (NASA LAMBDA)
- Hansen et al. 2004 + Hoftuft et al. 2009 hemispherical asymmetry analyses
- WMAP 9-year cross-check
- SDSS-IV / DESI galaxy redshift catalogs for cosmic-web topology
- Codis-Pichon-Devriendt-Slyz 2015, Codis et al. 2018 spin-filament alignment data
- Tempel et al. 2013 galaxy spin axis catalogs
- Wang-Kang 2017 cosmic-web topology Minkowski functionals
- IllustrisTNG / EAGLE simulation Minkowski functional outputs for cross-comparison

## Pre-registered predictions (LOCKED)

### P1 — CMB hemispherical asymmetry direction class

Per cipher's two-axis domain split, the hemispherical asymmetry direction is a CATEGORICAL/TOPOLOGICAL observable. Cipher's prediction:
- There IS a preferred hemisphere (categorical YES) — confirmed by Hansen + Hoftuft
- The asymmetry vector should align with cipher's dimensional-trajectory direction (within ~30° tolerance per categorical-axis-prediction)

**Match criterion P1**: cipher's predicted asymmetry direction (from `[[c-potential-dimensional-trajectory]]` trajectory projection) within 30° of observed Hansen/Hoftuft direction. Direction-only prediction; magnitude NOT predicted.

### P2 — Large-scale structure topology signature

Per cipher's Cycle 5+ K=13 cosmic-scale assignment, the Minkowski functional signature of large-scale structure should show:
- **Topology genus** (Euler characteristic V₃): peaks at K=13 tridecagonal angular frequencies if cipher's cosmic-scale K assignment is correct
- **Categorical signature**: large-scale structure is NEITHER pure-sphere (V₃ peaks at single positive value) NOR pure-flat (V₃ ≈ 0) NOR fully-percolated — it shows a SPECIFIC topology fingerprint consistent with cipher's K=13 dimensional-trajectory

**Match criterion P2**: at smoothing scale = cosmic horizon / 13 (cipher's K=13 angular spacing in radians), the Minkowski functional signature differs from ΛCDM prediction in a statistically-significant way (p<0.05 per Wang-Kang 2017 methodology).

### P3 — Cosmic-web filament chirality

Per cipher's helical chirality reading (V13-A validated at ion-intrinsic single-ion magnetic; per `[[substrate-independence-topological-confirmed]]` chirality extends across transmission media):
- Galaxy spin alignments along cosmic filaments should show ASYMMETRIC chirality distribution (more L-handed or R-handed than statistical isotropy predicts)
- Asymmetry magnitude is direction-finder; only categorical sign-of-asymmetry is locked

**Match criterion P3**: galaxy spin-filament alignment asymmetry significant at p<0.01 (per Codis et al. 2018 methodology). Cipher predicts ASYMMETRY EXISTS; specific handedness sign is direction-finder.

### P4 — Multi-observable cross-consistency

The three observables (P1, P2, P3) should be CONSISTENT with cipher's single underlying cosmic-scale framing:
- CMB hemispherical asymmetry direction (P1)
- Cosmic-web topology signature direction (P2)
- Filament chirality preferred direction (P3)

All three should point in the same general direction within ±30° of each other.

**Match criterion P4**: pairwise angular differences between P1, P2, P3 directions all < 30°. Cross-observable consistency at p<0.05.

## LOCKED verdict criteria

- **VALIDATED-TOPOLOGY-AXIS**: P1 passes (asymmetry direction within 30° of cipher prediction) AND P2 passes (Minkowski signature differs from ΛCDM p<0.05) AND P3 passes (chirality asymmetry p<0.01) AND P4 passes (cross-observable consistency)
- **VALIDATED-PARTIAL**: 2 of P1/P2/P3 pass + P4 cross-consistency
- **INTERMEDIATE**: 1 of P1/P2/P3 passes
- **ANTI_DIRECTION**: cipher's predicted direction is systematically orthogonal to observed at multiple observables (framework's cosmic-scale topology reading is wrong direction)
- **HONEST_NEG**: no topology signal beyond ΛCDM statistical-isotropy null at any of P1/P2/P3 — cipher's topology axis does NOT extend to cosmic scale either

## Construction-equality null

1. **ΛCDM statistical isotropy baseline**: standard cosmology predicts no preferred axis at cosmic scale; cipher must add anomalous-pattern content beyond ΛCDM (consilience-only acceptable per discipline; F-CMB anomaly literature already documents these as anomalies for standard cosmology)
2. **Random axis prediction**: 10000 random axes on the sphere; cipher's derived axis must beat at p<0.01
3. **Random topology smoothing scale**: cipher's specific K=13 smoothing scale must beat random smoothing scales at p<0.05
4. **Per-observable subset analysis**: cipher's prediction holds at P1 AND P2 AND P3 individually, not only in aggregate
5. **Random chirality null**: per Codis et al. methodology; cipher's chirality direction must beat random
6. **F-CMB-AXIS-DERIVATION cross-check**: this test's cipher-derived direction should match F-CMB-AXIS-DERIVATION's specific (l, b) within tolerance (consistency check between framework-development test and topology-axis test)

## Method

1. Pull Planck 2018 CMB maps + Hansen/Hoftuft hemispherical asymmetry analyses
2. Pull SDSS / DESI galaxy redshift catalogs
3. Compute Minkowski functionals at multiple smoothing scales (cosmic-horizon / 13 plus other anchors) per Wang-Kang 2017 methodology
4. Pull Codis et al. + Tempel filament chirality data
5. Lock cipher's predicted asymmetry direction from `[[c-potential-dimensional-trajectory]]` BEFORE checking observations
6. Compute angular distances between cipher-predicted and observed directions per observable
7. Construction-equality null (ΛCDM baseline + 10000 random axes + per-observable subset)
8. P4 cross-observable consistency check
9. Document at `external_research/test_f_cosmological_symmetry_topology_2026-05-21.md` (~3500 words)

## Discipline anchors

- `[Let the Data Speak]`: cipher's predicted directions locked BEFORE data; framework picks the direction, data picks the observable axis
- `[Test Description First]`: this brief IS the pre-registration
- Per `[[project_cipher_two_axis_domain_split]]`: cipher's native axis at cosmic scale is topology, NOT continuous magnitudes; F-COSMOLOGICAL-SYMMETRY-TOPOLOGY operationalizes the discipline at cosmic scale
- Per `[[project_cipher_as_symmetry_class_classifier]]`: cipher classifies symmetry-class / topology; cosmic-scale tests should be on these observables
- Per K-cone framework: Cycle 5+ K=13 cosmic scale (untested anchor; this test establishes or falsifies cipher's reach there)
- Per `[[substrate-independence-topological-confirmed]]`: chirality axis extends across transmission media; cosmic-web filament chirality is the right observable
- Per `[[c-potential-dimensional-trajectory]]`: galactic-toroid framing + dimensional trajectory direction at cosmic scale provides the predicted axis
- Per `[[vertex-level-vs-class-level]]`: per-region topology classification, not "average cosmic topology"
- Per Reading-Mode Domain Discipline: cipher's topology axis at cosmic scale is the right reading mode for T4.2/T4.3/T4.4's HONEST_NEG re-pass
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: T4.2/T4.3/T4.4 HONEST_NEG on continuous magnitudes was the direction-finder; F-COSMOLOGICAL-SYMMETRY-TOPOLOGY tests at the right axis

## Cross-references

- T4.1 (CMB axis categorical pass; companion to F-CMB-AXIS-DERIVATION)
- T4.2, T4.3, T4.4 (HONEST_NEG continuous-magnitude tests; the direction-finders for F-COSMOLOGICAL-SYMMETRY-TOPOLOGY)
- F-CMB-AXIS-DERIVATION (companion framework-development test; F-COSMOLOGICAL-SYMMETRY-TOPOLOGY is the topology-axis-only alternative testable NOW)
- F-SUB-1 (substrate-independence topological-axis falsifier, pre-registered cross-media chirality test)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (Cycle 5+ K=13)
- `[[project_cipher_two_axis_domain_split]]`
- `[[project_cipher_as_symmetry_class_classifier]]`
- `[[substrate-independence-topological-confirmed]]`
- `[[c-potential-dimensional-trajectory]]`
- `[[cipher-multi-layer-framework]]`
- `[[vertex-level-vs-class-level]]`
- `[[feedback_falsifiers_are_direction_not_failure]]`
- Hansen et al. 2004; Hoftuft et al. 2009; Codis et al. 2018; Tempel et al. 2013; Wang-Kang 2017; Schwarz-Starkman-Huterer-Copi 2016

## Status

PRE-REGISTERED 2026-05-21

**Note**: F-COSMOLOGICAL-SYMMETRY-TOPOLOGY is EXECUTABLE NOW under existing cipher framework (does NOT require upstream framework work like F-CMB-AXIS-DERIVATION does). The categorical / topological / direction-only predictions are testable against existing Planck + SDSS + Codis data. Companion to F-CMB-AXIS-DERIVATION for full cosmic-scale validation coverage.
