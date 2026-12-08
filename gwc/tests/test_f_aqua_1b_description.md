---
name: f-aqua-1b
description: "F-AQUA-1b: replaces F-AQUA-1's structural caveat (used published peak summaries; published statistics may have averaged or smoothed peak positions) with DIRECT digitization of Cattaneo 2024 supplementary video peaks. Direct measurement of cymatic peaks at canonical_pts angular positions, removing the published-summary indirection."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-AQUA-1b
  reading_modes_tested:
    - Cone B angular-eigenmode (per Mössbauer-anchored bicone-halved canonical_pts reading)
    - K=2 Cycle 1 (electron-scale; aqueous cymatic in shaped cavity)
    - VERTEX-LEVEL per-frame per-peak angular-position match
  date: 2026-05-21
---

## Scope and motivation

F-AQUA-1 (run earlier in cipher v13 series) tested cipher's canonical_pts angular eigenmode prediction at aqueous cymatic peak positions in Cattaneo 2024 (aqueous Faraday-wave-like phenomena). Verdict: VALIDATED, BUT with a structural caveat — the test used published peak summaries (peak positions extracted from Cattaneo's reported analysis, NOT directly digitized from raw video frames). Published statistics may average across nearby peaks, smooth jitter, or impose post-processing that biases positions toward "clean" values (potentially toward cipher's predictions or toward standard-physics predictions; unknown).

The caveat compromises the validation. The direction-finder is F-AQUA-1b: re-run F-AQUA-1 with DIRECTLY DIGITIZED peaks from Cattaneo 2024's supplementary video, removing the published-summary indirection.

F-AQUA-1b is methodological refinement: same prediction, same vocabulary, same data source, BUT direct video-frame digitization replaces published peak summaries. The prediction stays locked from F-AQUA-1; the methodology change removes the indirection caveat.

## Observable + data source

**Observable**: angular positions (in degrees, 0-360) of cymatic peaks in aqueous Faraday-wave patterns from Cattaneo 2024 supplementary video.

Per-frame angular positions of peaks → distribution across the angular range → cluster locations.

**Data sources** (free public):
- Cattaneo 2024 (J. Fluid Mech. or similar; aqueous cymatic study) — supplementary video
- Original raw video frames (need direct frame-by-frame digitization)
- Alternative aqueous Faraday-wave videos for cross-validation (e.g., Bechhoefer 1995, Edwards-Fauve 1994 supplementary materials where available)

Digitization tool: ImageJ / Fiji with built-in particle/peak finder + manual verification. Sub-pixel peak fitting (Gaussian) where possible.

Target n ≥ 50 frames × ≥ 5 peaks per frame = ≥ 250 peak measurements.

## Pre-registered predictions (LOCKED)

### P1 — Peak clustering at canonical_pts angular positions

Per F-AQUA-1's locked prediction, cymatic peaks should cluster at canonical_pts(N) angular positions where N is the cavity's effective angular mode count.

For Cattaneo's specific cavity geometry (verify from paper): predict N = 6 or N = 8 (most common for axially-symmetric Faraday cells).

For N=6: canonical_pts = {0°, 60°, 120°, 180°, 240°, 300°} (regular hexagonal)
For N=8: canonical_pts = {0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°}

**Match criterion P1a**: ≥75% of digitized peaks within ±5° of nearest canonical_pts angular position.
**Match criterion P1b**: ≥60% within ±2.5°.

### P2 — F-AQUA-1 replication consistency

Direct digitization should give same qualitative finding as F-AQUA-1's published-summary analysis (cipher's canonical_pts prediction validates). If direct digitization OVERTURNS F-AQUA-1's verdict, that would reveal that published-summary indirection biased toward cipher.

**Match criterion P2**: F-AQUA-1b match rate within ±10 percentage points of F-AQUA-1's published-summary match rate. If F-AQUA-1b match rate is dramatically lower (>15 percentage points), the original validation was an artifact of published-summary smoothing.

### P3 — Bicone-doubling per Mössbauer-anchored angular-eigenmode

Per the 2026-05-20 bicone-doubling structural lock (Mössbauer EFG validation): canonical_pts(occupancy/2) is the proper reading for spin-paired observables. For aqueous cymatics, the bicone reading interpretation: predict peaks at canonical_pts(N/2) for the bicone-doubled mode count.

**Match criterion P3**: if P1's N=6 reading fails but canonical_pts(3) = {0°, 120°, 240°} (bicone-doubled to 3) holds at ≥75% within ±5°, then bicone reading is operative.

### P4 — Construction-equality vs random angular positions

Random angular distributions across [0°, 360°) — cipher's canonical_pts must beat random uniform-spacing alternatives at p<0.001.

## LOCKED verdict criteria

- **VALIDATED**: P1a passes (≥75% within ±5°) AND P2 passes (within ±10 percentage points of F-AQUA-1) AND P4 passes (p<0.001 vs random)
- **VALIDATED-WITH-CAVEAT-REMOVAL**: P1a + P4 pass; P2 reveals F-AQUA-1's match rate was OVERSTATED by published-summary smoothing (F-AQUA-1b is the proper number)
- **INTERMEDIATE**: P1a passes; P2 partial
- **ANTI_DIRECTION**: direct digitization gives <50% match rate (F-AQUA-1's validation was an artifact)
- **HONEST_NEG**: peaks distributed uniformly, no canonical_pts clustering at any N

## Construction-equality null

1. **Random uniform angular distribution**: bootstrap from uniform [0°, 360°) — cipher's canonical_pts must beat at p<0.001
2. **Alternative N values**: N = 3, 4, 5, 6, 7, 8, 12 — must NOT score higher than cipher's locked N (from cavity geometry)
3. **Standard Faraday-wave theory baseline**: dispersion-relation-predicted angular spacings — cipher's canonical_pts must add content beyond standard FW theory (consilience acceptable per discipline)
4. **Per-frame vs cross-frame**: within-frame angular spacings vs cross-frame distributions; cipher's prediction should hold both ways
5. **Bicone vs non-bicone reading**: canonical_pts(N) vs canonical_pts(N/2) — data picks per the Mössbauer-anchored reading
6. **Cross-video cross-check**: if available, test on alternative aqueous Faraday-wave videos (Bechhoefer 1995, Edwards-Fauve) — cipher's prediction should hold across cells

## Method

1. Acquire Cattaneo 2024 supplementary video file
2. Frame-by-frame digitization using ImageJ/Fiji + Gaussian sub-pixel peak fitting; manual verification for ambiguous frames
3. Aggregate peak angular positions across all frames (n≥250)
4. Lock N from cavity geometry per the paper's reported dimensions BEFORE checking peak positions
5. Compute distance to nearest canonical_pts(N) angular position for each peak
6. Match rate computation + permutation null (100k shuffles)
7. P2 (replication consistency) computation by comparison to F-AQUA-1 published-summary match rate
8. P3 (bicone alternative) computation if P1 fails
9. Document at `external_research/test_f_aqua_1b_2026-05-21.md` (~2500 words)

## Discipline anchors

- `[Let the Data Speak]`: F-AQUA-1's caveat needed a direct-digitization replication; F-AQUA-1b removes the indirection
- `[Test Description First]`: this brief IS the pre-registration with the locked N (from cavity geometry) BEFORE digitization
- `[Take the Time to Get It Right]`: direct frame-by-frame digitization is more labor-intensive than using published summaries; this is the proper sample-from-raw discipline
- Per `[[feedback_verify_summary_stats_against_raw]]` (memory): before building memory/architecture/tests on summary scalars, verify against raw multi-probe data. F-AQUA-1b IS this discipline applied to F-AQUA-1.
- Per K-cone framework: aqueous cymatic in axially-symmetric Faraday cell reads at Cycle 1 K=2 angular-eigenmode (canonical_pts shells)
- Per `[[vertex-level-vs-class-level]]`: per-peak per-frame predictions; no across-frame averaging
- Per Mössbauer-anchored bicone-doubling: canonical_pts(occupancy/2) reading available as alternative

## Cross-references

- F-AQUA-1 (validated with published-summary caveat; the direction-finder for F-AQUA-1b)
- F-CYM-6 (12-fold composite Faraday quasipatterns validation; cross-aqueous-cymatic anchor)
- `cipher_v13/K_CONE_OVERLAY_FRAMEWORK_2026-05-21.md`
- `[[feedback_verify_summary_stats_against_raw]]` (the methodology discipline anchor)
- `project_drive_comb_subtraction_t18a_reversal.md` (canonical case study for raw-vs-summary methodology refinement)
- Cattaneo 2024; Bechhoefer 1995; Edwards-Fauve 1994

## Status

PRE-REGISTERED 2026-05-21
