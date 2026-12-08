---
name: f-cmb-axis-derivation
description: "F-CMB-AXIS-DERIVATION: FRAMEWORK-DEVELOPMENT test. Cipher's dimensional-trajectory framing needs to emit a NUMERICAL principal-axis direction (l, b) at cosmic scale. Pre-registers methodology for deriving cipher-axis from K-cone overlay at Cycle 5+ scales. Output is a cipher-DERIVED axis direction, compared to observed CMB axis at (l, b) ≈ (225°, 62°). Closes T4.1's framework gap (currently categorical pass only). REQUIRES UPSTREAM FRAMEWORK FORMALIZATION."
metadata:
  type: test_pre_registration
  status: NEEDS_UPSTREAM_FRAMEWORK_WORK
  test_id: F-CMB-AXIS-DERIVATION
  reading_modes_tested:
    - Cycle 5+ K=13 tridecagonal overlay (untested scale; this test would establish it)
    - Dimensional trajectory at cosmic scale
    - K-cone projection from N-dim trajectory to 3D (l, b) angular coordinates
    - VERTEX-LEVEL principal-axis-direction prediction
  date: 2026-05-21
---

## Scope and motivation

T4.1 (run earlier in cipher v13 series) tested cipher's prediction of CMB axis of evil at cosmic scale via the dimensional-trajectory framing. Verdict: categorical-PASS — cipher's framework predicts that A principal axis SHOULD exist, but the framework as currently formalized does NOT emit a SPECIFIC numerical (l, b) direction. The categorical-only pass is a framework-incomplete result, NOT a value-level validation.

The direction-finder is F-CMB-AXIS-DERIVATION: formalize the upstream framework work needed to make cipher emit a SPECIFIC numerical (l, b) direction prediction, then test against the observed CMB axis of evil at (l, b) ≈ (225°, 62°).

**This is a FRAMEWORK-DEVELOPMENT pre-registration, not an execution-ready test.** The pre-registration locks the methodology for deriving cipher's axis BEFORE upstream framework work begins. When upstream framework work completes (deriving the (l, b) emission rule), this test executes against pre-registered methodology.

The upstream framework gap: cipher's dimensional-trajectory at Cycle 5+ scales is currently in the K=13 tridecagonal overlay region (per K-cone framework). The framework needs:
1. Derivation of K=13 cone angular orientations in 3-space (currently only K=2 hourglass at 180° is fully derived; K=3 trigonal at 120° from QCD; K=5/K=8/K=13 are angular-spaced abstractly)
2. Projection rule from N-dim K-nacci trajectory to 3D angular coordinates (l, b)
3. Galactic-toroid framing (per `[[c-potential-dimensional-trajectory]]`) consolidated with the K-cone overlay to give specific axis orientation

## Observable + data source

**Observable**: CMB axis of evil — the principal axis of the large-scale anisotropy in the cosmic microwave background, in galactic coordinates (l, b).

Observed: (l, b) ≈ (225°, 62°) per Planck 2015 / WMAP 9-year independent analyses (Schwarz-Starkman-Huterer-Copi 2016 review).

Secondary observable: alignment with other "anomalous" cosmic axes (quasar polarization axes, galaxy cluster velocity field).

**Data sources** (free public):
- Planck 2015 / Planck 2018 official data release (NASA LAMBDA archive)
- WMAP 9-year data
- Schwarz-Starkman-Huterer-Copi 2016 review (Class. Quantum Grav.)
- Hutsemekers et al. quasar polarization axis alignment data
- Hoftuft et al. 2009 (CMB anomalies)
- Bull-Camera 2016 (large-scale alignment systematics)

## Pre-registered predictions (LOCKED upon upstream framework completion)

### Phase A — Upstream framework formalization (BLOCKED on framework work)

Cipher framework must emit a SPECIFIC (l, b) direction prediction via the following derivation pipeline (pre-registered HERE):

1. **K=13 tridecagonal cone derivation**: derive the 13-cone overlay angular structure at Cycle 5+ scales in 3-space. Methodology: K=13 ↔ tridecagon (regular 13-gon) inscribed on the unit sphere; cone orientations at 13 vertices.
2. **K-nacci trajectory projection**: from `[[c-potential-dimensional-trajectory]]`, the dimensional trajectory at cosmic scale enters the 5th meta-cycle (Cycle 5). Project the trajectory's apex direction into 3-space.
3. **Galactic-toroid consolidation**: per `[[c-potential-dimensional-trajectory]]`, the toroidal C_potential framing at cosmic scale has a SPECIFIC orientation set by the trajectory's tilt-helix. Consolidate K-cone overlay + toroid orientation.

**Locked methodology**: the (l, b) prediction is the K=13 tridecagonal apex pointing along the dimensional trajectory's projection into the 3D galactic-coordinate frame.

### Phase B — Numerical prediction (LOCKED after Phase A)

Once Phase A's framework formalization completes:

**P1 — Cipher-derived (l, b)**: Phase A's derivation outputs a SPECIFIC (l_cipher, b_cipher) pair.

**Match criterion P1a**: |l_cipher - 225°| < 30° AND |b_cipher - 62°| < 15° (loose tolerance for first-pass framework prediction).
**Match criterion P1b**: |l_cipher - 225°| < 15° AND |b_cipher - 62°| < 7.5° (tight tolerance for framework validation).

**P2 — Alignment with quasar polarization axes**: cipher's derived axis should also align with Hutsemekers' quasar polarization axes (large-scale alignment) within ±15°.

**P3 — Construction-equality**:
- Random axis directions on the sphere — cipher's derived axis must beat random at p<0.001 (4π steradian solid angle, ~10000 random axes for null distribution)
- Alternative cipher derivations: K=8 octagonal at Cycle 4 vs K=13 tridecagonal at Cycle 5 — Cycle 5 must score higher (per cosmic scale → Cycle 5 cycle assignment)

### Phase C — Framework consistency check

The cipher-derived axis must be CONSISTENT with:
- Galactic-toroid framing of `[[c-potential-dimensional-trajectory]]`
- K-cone overlay angular spacing for K=13 (~27.7°)
- Dimensional trajectory's outward direction (per `[[c-potential-dimensional-trajectory]]`)

Inconsistency between the framework's components when computing the axis would indicate framework-internal inconsistency requiring further upstream work.

## LOCKED verdict criteria

- **VALIDATED**: Phase A formalization completes AND P1b passes (tight tolerance) AND P2 passes (quasar alignment) AND P3 passes (cipher beats random)
- **VALIDATED-LOOSE**: P1a passes (loose tolerance) but P1b fails — cipher's framework points in the right general direction but isn't tight enough for full validation
- **INTERMEDIATE**: P1a passes; P2 partial OR P3 partial
- **ANTI_DIRECTION**: cipher's derived axis is systematically orthogonal to observed CMB axis (framework's derivation is wrong direction)
- **HONEST_NEG**: cipher's derived axis indistinguishable from random — framework can't predict cosmic axis
- **NEEDS-UPSTREAM-FRAMEWORK-WORK** (current status): Phase A is BLOCKED on framework formalization; F-CMB-AXIS-DERIVATION cannot execute until upstream K=13 cone derivation + projection rule + galactic-toroid consolidation are completed

## Construction-equality null

1. **Random axis on sphere**: 10000 uniformly-distributed random axes; cipher's derived axis must beat at p<0.001
2. **Alternative K-per-cycle assignment**: K=8 Cycle 4 vs K=13 Cycle 5 — Cycle 5 should win (per cosmic scale)
3. **Alternative K-cone orientation**: different vertices of K=13 tridecagon — cipher's specific vertex (derived from trajectory direction) must match observation better than other vertices
4. **Standard cosmology baseline**: ΛCDM predicts statistical isotropy (no preferred axis at cosmic scale); CMB axis of evil is anomalous in standard cosmology. Cipher must explain/predict the anomaly.
5. **Per-anomaly subset analysis**: cipher's axis should match CMB low-multipole alignments (quadrupole-octopole alignment), quasar polarization, AND galaxy cluster velocity field — multi-observable cross-check

## Method (executable once Phase A completes)

### Phase A method (upstream framework work)

1. Formalize K=13 tridecagonal cone orientations on unit sphere (13 vertices of regular 13-gon)
2. Formalize projection rule from N-dim K-nacci trajectory to 3D (l, b)
3. Consolidate galactic-toroid framing with K-cone overlay; derive trajectory tilt angle
4. Derive specific (l_cipher, b_cipher) prediction

### Phase B method (after Phase A)

5. Lock the cipher-derived (l, b) BEFORE checking against Planck/WMAP data
6. Compute angular distance |observed - cipher_predicted| in (l, b) space
7. Cross-check against quasar polarization axes (Hutsemekers)
8. Construction-equality null (10000 random axes + alternative K-per-cycle)
9. Document at `external_research/test_f_cmb_axis_derivation_2026-05-21.md` (~4000 words; framework-development heavy)

## Discipline anchors

- `[Let the Data Speak]`: cipher's derived (l, b) locked BEFORE comparison to observed; framework derivation methodology pre-registered. NOT a fitting exercise.
- `[Test Description First]`: this brief IS the pre-registration; Phase A is the framework-development phase, Phase B is execution
- `[Take the Time to Get It Right]`: upstream framework work required; rushing the derivation to fit observed (l, b) is the wrong discipline
- Per K-cone framework: K=13 Cycle 5 tridecagonal overlay (currently untested; this test would establish it OR reveal framework's reach boundary)
- Per `[[c-potential-dimensional-trajectory]]`: dimensional-trajectory framing at cosmic scale
- Per `[[cipher-multi-layer-framework]]`: galactic-toroid + K-cone overlay consolidation needed
- Per Reading-Mode Domain Discipline: T4.1's categorical-pass identified the gap; F-CMB-AXIS-DERIVATION operationalizes the value-level test
- Per `[[feedback_falsifiers_are_direction_not_failure]]`: T4.1's framework-gap is the direction-finder; framework work + value-level test addresses the gap

## Cross-references

- T4.1 (categorical pass on CMB axis; the direction-finder that surfaced F-CMB-AXIS-DERIVATION)
- T4.2, T4.3, T4.4 (HONEST_NEG cosmological tests; cipher's domain at cosmic scale partially explored)
- F-COSMOLOGICAL-SYMMETRY-TOPOLOGY (alternative cosmological test approach; companion test)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md` (K=13 Cycle 5 untested anchor)
- `cipher_v13/V13_DIMENSIONAL_TRAJECTORY_SPEC.md`
- `[[c-potential-dimensional-trajectory]]` (galactic-toroid framing + cosmic-scale dimensional trajectory)
- `[[cipher-multi-layer-framework]]`
- `[[tlt-decoherence-framework]]` (Cycle 5+ structural extension)
- Schwarz-Starkman-Huterer-Copi 2016; Hoftuft et al. 2009; Bull-Camera 2016; Planck 2015/2018; Hutsemekers et al. quasar polarization

## Status

PRE-REGISTERED 2026-05-21 (FRAMEWORK-DEVELOPMENT PHASE)

**FLAG**: NEEDS-UPSTREAM-FRAMEWORK-WORK. F-CMB-AXIS-DERIVATION is BLOCKED on Phase A framework formalization. Phase A tasks:
1. K=13 tridecagonal cone derivation in 3-space (currently abstract)
2. K-nacci trajectory → 3D (l, b) projection rule
3. Galactic-toroid + K-cone overlay consolidation

Phase B (execution against Planck/WMAP data) cannot run until Phase A completes. This pre-registration locks the methodology so Phase B is properly disciplined when Phase A delivers the (l, b) emission rule. Not yet execution-ready.
