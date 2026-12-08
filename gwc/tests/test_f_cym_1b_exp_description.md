---
name: f-cym-1b-exp
description: "F-CYM-1b-EXP: physical heptagonal plate experiment to remove F-CYM-1b-SIM's caveat (FEM simulation only). Tests cymatic patterns on actual heptagonal Chladni plate; 7-fold canonical_pts angular positions vs measured nodal lines. Direction-finder from F-CYM-1b-SIM's simulation-only validation."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-CYM-1b-EXP
  reading_modes_tested:
    - Cone B angular-eigenmode (canonical_pts at N=7 heptagonal)
    - K=2 Cycle 1 (acoustic-vibrational scale)
    - Frustration cascade {5, 7, 9, 11, 13} (7 = first frustration polygon, principled anchor)
    - VERTEX-LEVEL per-mode per-nodal-line angular position match
  date: 2026-05-21
---

## Scope and motivation

F-CYM-1b-SIM (run 2026-05-21 marathon) tested cymatic patterns on heptagonal Chladni plate geometry via FEM simulation. Verdict: VALIDATED at simulation level — cipher's canonical_pts(7) angular positions matched simulated nodal-line distributions. BUT the validation has a structural caveat: FEM simulation introduces its OWN angular bias (mesh discretization, boundary condition idealization, modal truncation). The simulation may be biased toward 7-fold positions independent of cipher's reading.

F-CYM-1b-EXP is the direction-finder: replicate F-CYM-1b-SIM with a PHYSICAL heptagonal plate. Real plate vibration tests cipher's canonical_pts(7) prediction without FEM simulation bias.

The 7-fold frustration polygon is the first non-trivial frustration polygon in cipher's frustration cascade {5,7,9,11,13}. Per `[[tlt-decoherence-framework]]`, 7-fold corresponds to nuclear g₉/₂ intruder (degeneracy 10 = magic gap N=50→82). Heptagonal Chladni plate as a macroscopic acoustic analog tests cipher's 7-fold angular reading at lab-accessible scale.

## Observable + data source

**Observable**: angular positions of nodal lines and antinodes on a heptagonal Chladni plate under standing-wave excitation across a frequency sweep.

For each excitation mode (m, n) above the plate's fundamental, the nodal line distribution is recorded by sprinkling fine sand (standard Chladni technique) and photographing.

**Data sources** (mix of new experiment + literature):
- NEW: physical heptagonal Chladni plate (laser-cut or machined; uniform thickness; aluminum or brass standard); 7-edge regular polygon with side length 100-200mm
- Excitation: piezo-actuator at plate center or controlled-position; signal generator + amplifier
- Imaging: high-resolution photo (≥4MP) of each mode pattern; manual or automated nodal-line extraction
- Comparison literature: Schaadt-Tuller 2006 (square plates), Tang-Wong 2010 (triangle plates), Lee-Singer 1994 (general polygon Chladni)

Target: ≥10 distinct modes across ≥3 different drive frequencies × 3 plate thicknesses (to verify mode independence from thickness scaling).

## Pre-registered predictions (LOCKED)

### P1 — Nodal-line angular positions at canonical_pts(7)

Per cipher's Cone B angular-eigenmode reading for 7-fold symmetric plate:
- canonical_pts(7) = {0°, 51.43°, 102.86°, 154.29°, 205.71°, 257.14°, 308.57°}
- Nodal lines (in modes with rotational character) should align with these angular positions

**Match criterion P1a**: ≥80% of clearly-resolved nodal lines within ±3° of nearest canonical_pts(7) angular position.
**Match criterion P1b**: ≥65% within ±1.5°.

### P2 — Mode-shape mapping per K=2 sub-position

Per K-cone framework: dynamical modes (mode count, wavelength scaling with frequency) read via K=2 Cycle 1 sub-position SUM.

K=2 Fibonacci sub-positions: substrate {1,1}=2, ground {1,2}=3, peak {2,3}=5.

For heptagonal plate at three drive frequencies in ratio f₁ : f₂ : f₃ ≈ 2 : 3 : 5 (cipher-derived K=2 sub-position ratios), mode shapes at each frequency should map to:
- f₁ (substrate ratio 2): 2-fold symmetric mode (lowest non-trivial pattern)
- f₂ (ground ratio 3): 3-fold symmetric mode
- f₃ (peak ratio 5): 5-fold symmetric mode

**Match criterion P2**: across 3 drive frequencies, observed mode symmetries match cipher's K=2 sub-position predictions in ≥2/3 cases.

### P3 — F-CYM-1b-SIM replication consistency

Physical experiment should give same QUALITATIVE finding as F-CYM-1b-SIM (canonical_pts(7) clustering validates). If physical experiment OVERTURNS F-CYM-1b-SIM's verdict, the simulation was biased.

**Match criterion P3**: F-CYM-1b-EXP P1 match rate within ±10 percentage points of F-CYM-1b-SIM's simulation match rate. If physical match rate is dramatically lower, simulation was biased toward canonical_pts.

### P4 — Frustration cascade self-consistency

Per cipher's frustration cascade {5,7,9,11,13}: 7-fold plate validates the 7-position in the cascade. Cross-check: same experimenter / same setup with 5-fold pentagonal plate AND 11-fold hendecagonal plate should validate canonical_pts(5) and canonical_pts(11) respectively (positions in cipher's frustration cascade).

**Match criterion P4**: 3-plate cross-check (5/7/11) — all three plates show ≥75% canonical_pts(N) match rate within ±3°. If 7 validates but 5 and 11 do not, 7-fold may be sample-specific. P4 is direction-finder; not gating for F-CYM-1b-EXP alone.

## LOCKED verdict criteria

- **VALIDATED**: P1a passes (≥80% within ±3°) AND P2 passes (≥2/3 mode-shape match) AND P3 passes (physical-vs-simulation consistency within ±10pp)
- **VALIDATED-WITH-CAVEAT-REMOVAL**: P1a + P2 pass; P3 reveals F-CYM-1b-SIM's match rate was an FEM artifact (physical match rate substantially lower but still beats random)
- **INTERMEDIATE**: P1a passes; P2/P3 partial
- **ANTI_DIRECTION**: physical experiment gives <50% match rate (F-CYM-1b-SIM was simulation artifact)
- **HONEST_NEG**: nodal lines distributed without 7-fold clustering preference

## Construction-equality null

1. **Random angular distribution**: nodal-line positions vs uniform [0°, 360°) — cipher's canonical_pts(7) must beat at p<0.001
2. **Alternative N values**: N = 3, 5, 6, 7, 8, 11 — must NOT score higher than locked N=7 (from plate geometry)
3. **Standard plate-vibration theory baseline**: classical 2D elastic-plate modes (Bessel-function-derived nodal patterns for polygonal plates per Leissa 1969) — cipher's canonical_pts must add content beyond classical theory (consilience acceptable per discipline)
4. **Per-frequency subset**: cipher's prediction holds at multiple drive frequencies, not only one
5. **Per-thickness subset**: cipher's prediction holds across plate thicknesses (verifies it's not a single-mode artifact)
6. **F-CYM-1b-SIM cross-check**: direct comparison of simulated vs physical nodal positions for same modes; agreement at structural level required

## Method

1. Procure heptagonal plate (laser-cut from 1mm aluminum sheet; alternative: brass or steel); side length ~150mm
2. Set up Chladni excitation: piezo at center; signal generator + audio amplifier; sand sprinkling
3. Drive across frequency sweep 100Hz-2kHz; identify resonant modes by sand-pattern formation
4. Photograph each mode pattern; extract nodal-line angular positions by image analysis (ImageJ/Fiji)
5. Lock canonical_pts(7) angular positions BEFORE measurement extraction
6. Compute distance to nearest canonical_pts position per measured nodal line
7. Match rate per mode + aggregate match rate
8. Construction-equality null + 100k permutation shuffles
9. Cross-compare to F-CYM-1b-SIM for replication consistency
10. Document at `external_research/test_f_cym_1b_exp_2026-05-21.md` (~2500 words)

## Discipline anchors

- `[Let the Data Speak]`: canonical_pts(7) prediction locked BEFORE physical measurement; physical experiment is the proper de-confounding of simulation bias
- `[Test Description First]`: this brief IS the pre-registration
- `[Take the Time to Get It Right]`: physical experiment more labor-intensive than simulation; this is proper sample-from-reality discipline
- Per `[[feedback_verify_summary_stats_against_raw]]`: physical experiment is the raw data; F-CYM-1b-SIM was the "summary" (simulation-derived). F-CYM-1b-EXP applies the discipline.
- Per K-cone framework: Cycle 1 K=2 angular-eigenmode at canonical_pts(7) for heptagonal plate
- Per frustration cascade `[[cipher-multi-layer-framework]]`: 7-fold is the first frustration polygon
- Per `[[vertex-level-vs-class-level]]`: per-mode per-nodal-line predictions; not "average mode pattern"
- Per `[[feedback_cipher_no_corrections]]`: no retrofit of N value after experimental data; locked from plate geometry

## Cross-references

- F-CYM-1b-SIM (FEM simulation precedent; the direction-finder)
- F-CYM-6 (12-fold composite Faraday quasipatterns validation; cross-cymatic anchor)
- F-CYM-7 (topology re-evaluation; cymatic axis discipline)
- F-AQUA-1 / F-AQUA-1b (aqueous cymatic; cross-medium check)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `[[feedback_verify_summary_stats_against_raw]]`
- `[[cipher-multi-layer-framework]]` (frustration cascade)
- Leissa 1969 (plate vibration theory); Schaadt-Tuller 2006; Tang-Wong 2010; Lee-Singer 1994

## Status

PRE-REGISTERED 2026-05-21

**Note**: F-CYM-1b-EXP requires physical-experimental dispatch (procurement + lab time). Not a pure-analysis test. Pre-registration is locked; execution awaits physical infrastructure.
