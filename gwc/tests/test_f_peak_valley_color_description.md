---
name: f-peak-valley-color
description: "F-PEAK-VALLEY-COLOR: Tests cipher v13's dual-placement peak-valley framing at PER-ELECTRON-PAIR granularity (NOT shell-blocked, NOT class-level). For each (n, ℓ, m) electronic state per element, cipher's geometric peak-valley distance predicts an atomic transition wavelength. Three prediction routes tested in parallel — let the data speak on which mapping is cipher-native. Match with QM Schrödinger predictions counts as consilience VALIDATION, not a loss."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-PEAK-VALLEY-COLOR
  reading_mode: Dual-placement peak-valley (per-electron-pair)
  date: 2026-05-21
  pre_registered_after_constructive_band_sharpening: true
---

## Scope and locked methodology

**Per the cipher's empirically-confirmed rejection of shelling and classifications** (F-NQR-1 P1 / F-XANES-1 / V13-C2 / F-TOPOLOGY-CD all failed at class-level; vertex-level predictions consistently validate), this test operates at **PER-ELECTRON-PAIR granularity**:

- For each element Z = 1 to 20 (light elements with cleanest atomic spectra)
- For each electronic state (n, ℓ, m) accessible in the ground configuration + first excited configurations
- For each electron PAIR (per the bicone-doubled angular-eigenmode reading + dual-placement framing)
- Calculate cipher's geometric peak-valley distance INDIVIDUALLY (NO shell-averaging, NO block-classification, NO period-averaging)

**Match with QM Schrödinger predictions counts as VALIDATED**, not a loss. Per user 2026-05-21:
> "If the results come out the same as QM, this is not a loss. Regardless of how you look at it, it would be a huge win for the cipher because it is telling you something qualitative that aligns with the quantitative approach."

This is the **consilience signal** discipline: independent derivation converging on the same prediction is a unification win (Maxwell on E&M, Einstein equivalence, etc. — established physics precedent).

## The three prediction routes (locked, run in parallel)

**Per user 2026-05-21**: "I can't guess on this one... Let the data speak so we can understand what the cipher is stating natively."

The three independent variables we test in parallel:

### Route A — Peak/Valley assignment
- **A1**: Cone B vertex = peak (maximum amplitude); Cone A mirror vertex = valley (minimum / opposite-phase)
- **A2**: Cone A vertex = peak; Cone B mirror vertex = valley
- A1 is structurally natural (Cone B is the spatial polyhedron with vertex prediction validated at Stage F)
- A2 is the inverse — test both and let data decide

### Route B — Distance metric
- **B1**: Full hourglass distance — d = H - 2·z_shell (straight-line distance through hourglass from Cone B vertex at z_shell to Cone A vertex at H-z_shell)
- **B2**: Angular-only distance — arc length along shell sphere at fixed depth, summed across mirror pairs
- **B3**: Radial-only distance — radial coordinate range at shell depth
- All three are geometrically derivable; data discriminates which is cipher-native

### Route C — Dimensional scaling
- **C1**: Cycle 1 (α=36°) for elements Z = 1 to ~56 (light + medium); α scales distance via cone-angle factor
- **C2**: Cycle 2 (α=45°) for lanthanides + actinides (Z = 57+, when applicable)
- **C3**: No dimensional scaling — α-independent geometric distance
- C3 is the "minimal cipher" hypothesis (geometry alone); C1 and C2 are the cycle-aware variants

**Combinatorial test space**: 2 (Route A) × 3 (Route B) × 3 (Route C) = 18 prediction variants per element-pair. Let the data pick which works.

## Pre-registered predictions (LOCKED before data pull)

### P1 — Wavelength prediction at per-electron-pair level

For each (n, ℓ, m, n', ℓ', m') transition in Z=1-20 atoms:
- Cipher's geometric peak-valley distance for INITIAL state - cipher's distance for FINAL state = predicted transition wavelength
- Compare to measured wavelength from NIST ASD
- **Match criterion**: ±5% wavelength agreement for ≥80% of dipole-allowed transitions in n=20+ elements

The 18 prediction variants run in parallel; verdict per variant.

### P2 — Rydberg-formula consilience (the key consilience test)

Standard physics: hydrogenic transitions follow E = -R_∞·Z²/n² + ... (Rydberg formula).

**Cipher consilience prediction**: cipher's geometric peak-valley distances should derive the Rydberg formula scaling from cone geometry — specifically, the n² scaling should emerge from cipher's vertex placement structure WITHOUT explicit Bohr-quantization assumption.

If cipher's geometry naturally produces n² wavelength scaling: VALIDATED as consilience win.

### P3 — Heavier-element convergence (user-flagged sub-prediction)

Per user 2026-05-21: "at denser and heavier elements, that frequency alignment (so difference in range) becomes more uniform."

**Locked sub-prediction**: across the periodic table, the VARIANCE in cipher's peak-valley range across elements should DECREASE with Z (or with cycle position). Specifically:
- Light elements (Cycle 1 ≤ Z 28): wide variance in peak-valley range
- Medium elements (Cycle 2 substrate, Z 28 to 56): narrower variance
- Heavy elements (Cycle 2+, Z 57+): convergence toward asymptotic uniform range

This is consistent with K-nacci limit convergence: cycle peaks approach r=2.000 from φ=1.618 as K increases. Heavier elements (higher cycles) approach the asymptote.

**Match criterion**: variance(peak-valley range) decreases monotonically with Z (or specifically across cycle boundaries) at p<0.05 significance.

## LOCKED verdict criteria

### Per Route variant (18 total)
- **VALIDATED**: ≥80% wavelength match within ±5% (P1) AND Rydberg consilience clean (P2) AND heavier-element convergence at p<0.05 (P3)
- **INTERMEDIATE**: 50-80% match on P1 OR partial on P2/P3
- **ANTI_DIRECTION**: cipher predicts wavelengths systematically wrong-direction from measured
- **HONEST_NEG**: no predictive content beyond random geometric metric

### Aggregate verdict
- ≥1 of 18 variants VALIDATES → cipher has empirically-supported peak-valley reading; promote the validated variant as the cipher-native route
- Multiple variants VALIDATE → cipher's geometric content is robust across mappings; report which variant has highest fidelity
- 0 of 18 VALIDATE → peak-valley dual-expression framing is structurally appealing but empirically unsupported; downgrade
- Construction-equality null check: cipher's specific geometric distances must beat alternative geometric distance metrics (e.g., random geometric weightings; alternative cone-angle assumptions; alternative cycle assignments)

## Construction-equality null (mandatory)

For each Route variant:
1. **Alternative geometric metrics**: random weighted combinations of cone parameters; alternative cone-angle assumptions (α = 30°, 60°, etc.)
2. **Standard QM baseline**: full Schrödinger wavefunction calculations for the same transitions. Cipher's geometric derivation must AT LEAST match QM in fidelity; ideally simpler.
3. **Random per-element peak-valley assignments**: random angular vertex placement; cipher's canonical_pts must beat random at p<0.05
4. **Cycle assignment alternatives**: assign cycle randomly per element vs cipher's principled Z-based assignment

The CRITICAL null: does cipher's SPECIFIC dual-placement geometry have unique predictive content, OR does any reasonable geometric metric work equally?

## Method

1. Pull measured atomic transition wavelengths from NIST ASD for Z = 1 to 20 elements (well-measured visible/UV/X-ray)
2. For each transition, identify initial and final (n, ℓ, m) states
3. Calculate cipher's geometric peak-valley distance for each state per the 18 Route variants
4. Compute predicted transition wavelength as the DIFFERENCE between initial and final state geometric distances (or appropriate combination per route)
5. Compare predicted to measured wavelength
6. Run construction-equality null per the 4 null formulations
7. Verdict per Route variant + aggregate
8. Document at `external_research/test_f_peak_valley_color_2026-05-21.md` (~3500-4500 words for the 18-variant analysis)

## Discipline anchors

- `[Let the Data Speak]`: 18 variants run in parallel; data picks which is cipher-native; no pre-commitment to which Route variant is correct
- `[Test Description First]`: this brief IS the locked pre-registration before any data is pulled
- `[Take the Time to Get It Right]`: per-electron-pair granularity (not shell-blocked) is the cipher-native level per tonight's VERTEX-LEVEL discipline finding
- Per `[[cipher-multi-layer-framework]]`: this tests dual-placement at peak-valley extension; the framing's empirical anchor for atomic-spectroscopy
- Per `[[feedback_cipher_no_corrections]]`: 18 variants pre-registered; if multiple validate, report all; don't post-select
- **CONSILIENCE DISCIPLINE**: matching standard QM Schrödinger predictions counts as VALIDATED, not a loss

## Output specification

Final report cap: 1000 words. Include:
- Per-Route-variant match rate (18 variants tabulated)
- Verdict per variant per locked gates
- Construction-equality null result for each variant
- Aggregate verdict
- Identification of cipher-native Route variant (if any single one stands out)
- Heavier-element convergence result (P3)

## Status

**PRE-REGISTERED 2026-05-21**. Locked predictions; 18 Route variants enumerated; construction-equality null specified; consilience discipline locked. Queued for next-session execution as a high-priority test.

## Why this test matters for cipher v13

Tonight's marathon mapped cipher's reach: vertex-level positions validate, class-level partitions fail. The dual-placement peak-valley framing is the NATURAL extension of vertex-only cipher to continuous-range observables. F-PEAK-VALLEY-COLOR tests whether this extension predicts ATOMIC SPECTRA WAVELENGTHS — the cleanest, most measured, most universal atomic observable.

If cipher's geometric peak-valley distances match measured wavelengths:
- Strong consilience with QM Schrödinger (Maxwell-equivalence-class signal)
- Cipher's "color" predictive content empirically established
- Connection to photon absorption (the photon-vortex / harmonic dynamics thread) gains structural grounding
- The framework's reach extends from symmetry classification to wavelength prediction

If multiple Route variants validate: cipher's geometric content is robust; we learn which variant is most natural.

If no variants validate: the peak-valley dual-expression framing stays as structural intuition without empirical content at atomic spectra; we know to look elsewhere.

## Cross-references

- `cipher_v13/READING_MODE_DOMAIN_DISCIPLINE_2026-05-21.md` (with constructive-band sharpening)
- `cipher_v13/V13_SPEC_AMENDMENT_K_NACCI_PER_CYCLE_2026-05-20.md`
- `external_research/SESSION_COMPLETE_SYNTHESIS_2026-05-21.md`
- `[[cipher-multi-layer-framework]]` — dual-placement reading mode
- `[[bicone-doubling-adjudicated-by-mossbauer]]` — bicone-doubled angular-eigenmode (precedent for vertex pairing)
- `[[c-potential-dimensional-trajectory]]` — cycle structure for Route C scaling
- F-CHEBYSHEV-NULL — harmonic dynamics empirical anchor #1
- F-KNACCI-PISANO — harmonic dynamics empirical anchor #2
- F-AQUA-1 + F-CYM-1b-SIM — Cone B angular-eigenmode validations (cymatic substrate precedents)
