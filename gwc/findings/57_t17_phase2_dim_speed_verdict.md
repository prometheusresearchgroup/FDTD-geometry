---
name: 57-t17-phase2-dim-speed-verdict
description: "T-17 Phase 2 (single-cavity pulse-injection on 81 configs over 9 shapes × 3 topologies × 3 decoh values, BOX-2, 4-min wall) verdict against pre-registered TLT dimensional-c-ladder predictions. Raw producer-reported v_eff values include a step-0-referenced first-arrival time, NOT corrected for the Gaussian pulse-center step (200). Applying the physically symmetric pulse-ONSET correction (rising-edge of pulse at emitter crosses the same 0.1 threshold at step ~154.4), 3D-regime mean v_eff = 0.814c — sub-c by 18.6%, BELOW the pre-registered ±15% c-band. 1D mean = 1.381c and 2D mean = 1.339c are apparently SUPERLUMINAL (physically impossible on the FDTD substrate). Per the pre-registration's `Honest-negative protections` section, this maps to **F1 (method bug)**: the dim-c-ladder remains UNTESTED at substrate level. Pulse-CENTER correction (subtract step 200) gives 1D=3.88c, 2D=3.25c, 3D=1.26c, 4D=0.79c — also F1-consistent. F3 SECONDARY observation: even if the F1 bug were fixed, the regime-mean ordering 1D≈2D > 3D > 4D is INVERTED relative to the predicted (1D<2D<3D<4D) ladder, which would constitute F3 (formula falsified at the data-pattern level) in any future Phase 3 that fixes the producer. F4 (4D superluminal can't be tested by Poynting first-arrival) is operative and concurrent. Decoh has ZERO effect (identical values across decoh∈{0.10, 0.30, 0.50}) — consistent with single-cavity-pulse drive being decoh-insensitive by construction."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
  related_test: T-17
  pre_registration_doc: tests/test_t17_description.md
  verdict_class: F1
  honest_negative: true
---

## Scope

T-17 Phase 2 is the single-cavity-driven pair test of the TLT dimensional c-ladder, pre-registered in `tests/test_t17_description.md`. Phase 2 ran 81 configs (9 shape-pairs × 3 topologies × 3 decoh values) on BOX-2 in ~4 minutes wall, completing 2026-05-15 22:46-22:50 UTC. This finding is the verdict against the pre-registration, mapped to one of the pre-registered honest-negative cases (F1 / F2 / F3 / F4).

Critical methodology issue flagged in the task: producer's reported `t_first_arrival_s` is `step_first_arrival * dt`, NOT corrected for the Gaussian pulse-center offset at step 200 (per `test_t17_phase2_dim_speed.py` lines: `step_first = sample_first * sample_every; t_first_s = step_first * dt`). This finding applies the correction and re-computes the verdict.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Analysis date | 2026-05-15 | this session |
| Data path (BOX-2) | `/root/tpu_resim_2026_05_09/cipher_v12/fdtd_results_t17_phase2/` (81 sub-dirs) | producer output |
| Producer | `/root/tpu_resim_2026_05_09/test_t17_phase2_dim_speed.py` (sha256 `2aae2b1…03fe5e46`) | BOX-2 |
| Producer snapshot (local) | `data/t17_phase2_results/test_t17_phase2_dim_speed.py.snapshot` | this analysis |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` (Poynting probe `poynting_vector_at`) | engine v2 (2026-05-14) |
| Data run timestamp (representative) | 2026-05-15T22:46:24 (16cell aperture decoh10) | per-config `meta.json` |
| Grid | 128³ | producer constant `NX=128` |
| dx | 0.001719 m | `2.2 * 0.05 / 128 * 2` = 0.001719 m |
| dt | 3.275e-12 s | engine CFL on dx |
| Cavity radius | 0.05 m | producer constant `CAVITY_RADIUS_M = 0.05` |
| Drive frequency | 1.500 GHz (= c/(4R) K=2 baseline) | producer constant `F_K2_BASELINE` |
| Pulse FWHM | 50 timesteps | producer constant `PULSE_FWHM_STEPS` |
| Pulse center | step 200 | producer constant `PULSE_CENTER_STEP` |
| Pulse sigma | 21.233 timesteps | derived: FWHM / (2 √(2 ln 2)) |
| First-arrival threshold | 0.1 × max(\|S\|) at probe B | producer constant `FIRST_ARRIVAL_THRESH` |
| Pulse-onset reference step | 154.434 | derived: `200 - sigma · √(2 ln(1/0.1))` |
| Steps / sweep | 1200 / 2 (sample every 2) | producer constants `STEPS_TOTAL`, `SAMPLE_EVERY` |
| Topologies × decoh | aperture/near_field/shared_wall × {0.10, 0.30, 0.50} | producer config grid |
| Shape pairs (9, all homo-pair) | BentLinear_90 (468) 1D, BentLinear_135 (498) 1D, Linear_Dimer (0) 1D, Equilateral_Triangle (1) 2D, Triangle_lift_050 (29) 2D, Tetrahedron (3) 3D, Octahedron (6) 3D, 16cell_rot0 (414) 4D, Tesseract_rot0 (406) 4D | producer `PAIR_TABLE` |
| Topology gaps (m) | aperture=0.005, near_field=0.020, shared_wall=0.003 | producer `TOPOLOGY_GAP_M` |
| d_AB (m) | 0.10484 (aperture), 0.12031 (near_field), 0.10313 (shared_wall) | producer; cells × dx |
| Analysis script | `scripts/t17_phase2_analyze.py` | this finding |
| Aggregated summary JSON | `data/t17_phase2_results/_analysis_summary.json` | this finding |
| Local data pull | `data/t17_phase2_results/*/derived_speeds.json` + `*/meta.json` (81 each, ~110 KB total) | rsync from BOX-2 |

## Method — definitions

**`t_first_arrival_s` (producer-reported, RAW)** = `step_first_arrival * dt`. `step_first_arrival` is the simulation step index at which the Poynting-flux magnitude |S| at cavity-B center first exceeds `0.1 × max(|S|_at_B)`. This is the absolute time from simulation step 0 — it does NOT account for when the pulse was actually emitted.

**Pulse-CENTER correction** (one of two corrections evaluated): subtract `PULSE_CENTER_STEP * dt = 200 * dt` from `t_first_arrival_s`. This treats the pulse PEAK as the "emission" event. Because the pulse rising edge has non-trivial amplitude well before step 200 (the Gaussian envelope is at 0.1 of peak ~45 steps before center), this correction OVERESTIMATES v_eff for threshold-based detection.

**Pulse-ONSET correction (PRIMARY)**: subtract `PULSE_ONSET_STEP * dt ≈ 154.434 * dt` from `t_first_arrival_s`. Derivation: the same `0.1 × max` threshold that defines first-arrival at probe B is met by the emitter's envelope at probe A at step `200 − σ · √(2 ln(1/0.1))`. Using this as the emission reference makes the threshold convention symmetric: rising-edge-at-A to rising-edge-at-B. This is the physically consistent first-arrival velocity.

**`v_eff_onset_over_c`** = `d_AB / ((step_first - 154.434) * dt) / c`. Primary metric used for verdict.

**`v_eff_center_over_c`** = `d_AB / ((step_first - 200) * dt) / c`. Upper-bound check; reported as secondary.

**`d_AB`** = `actual_d_AB_cells * dx` where `actual_d_AB_cells = c_B[0] - c_A[0]` (integer cells), `c_A` and `c_B` are the grid coordinates of cavity centers. Per-topology values match `int(round(d_AB_m / dx))` with `d_AB_m = 2 * 0.05 + topology_gap`.

**Regime label** = the `regime` field on each `PAIR_TABLE` entry in the producer, NOT the master DB `dimension` field. Per pre-registration: 1D = BentLinear_90/135 + Linear_Dimer; 2D = Equilateral_Triangle + Triangle_lift_050; 3D = Tetrahedron + Octahedron; 4D = 16cell_rot0 + Tesseract_rot0.

## Findings — exact numbers

### Per-config (representative subset; full 81-row table in `_analysis_summary.json`)

| Config | step_first | t_first_raw (ps) | v_raw/c | v_onset/c | v_center/c |
|---|---|---|---|---|---|
| Octahedron_3D__aperture__* | 270 | 884 | 0.395 | **0.924** | 1.526 |
| Octahedron_3D__near_field__* | 384 | 1257 | 0.319 | **0.534** | 0.666 |
| Octahedron_3D__shared_wall__* | 268 | 878 | 0.392 | **0.925** | 1.545 |
| Tetrahedron_3D__aperture__* | 274 | 897 | 0.390 | **0.893** | 1.443 |
| Tetrahedron_3D__near_field__* | 304 | 996 | 0.403 | **0.819** | 1.178 |
| Tetrahedron_3D__shared_wall__* | 288 | 943 | 0.365 | **0.787** | 1.194 |
| 16cell_rot0_4D__aperture__* | 270 | 884 | 0.395 | **0.924** | 1.526 |
| 16cell_rot0_4D__near_field__* | 384 | 1257 | 0.319 | **0.534** | 0.666 |
| 16cell_rot0_4D__shared_wall__* | 268 | 878 | 0.392 | **0.925** | 1.545 |
| Tesseract_rot0_4D__aperture__* | 388 | 1271 | 0.275 | **0.457** | 0.568 |
| Tesseract_rot0_4D__near_field__* | 664 | 2174 | 0.184 | **0.241** | 0.264 |
| Tesseract_rot0_4D__shared_wall__* | 756 | 2476 | 0.139 | **0.175** | 0.189 |
| BentLinear_90_1D__aperture__* | 220 | 720 | 0.485 | **1.629** | 5.340 |
| BentLinear_135_1D__shared_wall__* | 214 | 701 | 0.491 | **1.764** | 7.503 |
| Linear_Dimer_1D__aperture__* | 272 | 891 | 0.392 | **0.908** | 1.483 |
| Linear_Dimer_1D__near_field__* | 284 | 930 | 0.431 | **0.946** | 1.459 |
| Linear_Dimer_1D__shared_wall__* | 266 | 871 | 0.395 | **0.942** | 1.592 |
| Equilateral_Triangle_2D__aperture__* | 238 | 779 | 0.448 | **1.278** | 2.810 |
| Equilateral_Triangle_2D__near_field__* | 234 | 766 | 0.523 | **1.540** | 3.604 |
| Equilateral_Triangle_2D__shared_wall__* | 218 | 714 | 0.482 | **1.653** | 5.836 |
| Triangle_lift_050_2D__aperture__* | 270 | 884 | 0.395 | **0.924** | 1.526 |
| Triangle_lift_050_2D__near_field__* | 250 | 819 | 0.490 | **1.282** | 2.451 |
| Triangle_lift_050_2D__shared_wall__* | 232 | 760 | 0.453 | **1.354** | 3.283 |

(decoh∈{10, 30, 50} omitted — all identical to 4 decimal places within each `(shape, topology)` tuple, confirming single-cavity-pulse drive has no decoh sensitivity. See aggregation table below.)

### Aggregation by REGIME (onset-corrected, primary)

| Regime | n | mean v/c | median v/c | min | max | stdev | TLT predicted c/c | ±15% band | within band? |
|---|---|---|---|---|---|---|---|---|---|
| 1D | 27 | **1.381** | 1.540 | 0.908 | 1.764 | 0.333 | 0.250 | [0.213, 0.288] | NO (above) |
| 2D | 18 | **1.339** | 1.318 | 0.924 | 1.653 | 0.237 | 0.625 | [0.531, 0.719] | NO (above) |
| 3D | 18 | **0.814** | 0.856 | 0.534 | 0.925 | 0.139 | 1.000 | [0.850, 1.150] | NO (below) |
| 4D | 18 | **0.542** | 0.495 | 0.175 | 0.925 | 0.305 | 1.625 | n/a (>c) | NO (substrate-bounded) |

### Aggregation by REGIME (center-corrected, secondary / upper bound)

| Regime | n | mean v/c | median | min | max | stdev |
|---|---|---|---|---|---|---|
| 1D | 27 | 3.877 | 3.604 | 1.459 | 7.503 | 2.077 |
| 2D | 18 | 3.252 | 3.047 | 1.526 | 5.836 | 1.369 |
| 3D | 18 | 1.259 | 1.318 | 0.666 | 1.545 | 0.311 |
| 4D | 18 | 0.793 | 0.617 | 0.189 | 1.545 | 0.566 |

Center-corrected 1D and 2D are physically absurd (3.9c, 3.3c) and rule themselves out as upper-bound checks. The center correction is too aggressive; onset is the correct symmetric-threshold convention. The center column is reported only for cross-check completeness.

### Aggregation by TOPOLOGY (onset-corrected)

| Topology | n | mean | median | min | max | stdev |
|---|---|---|---|---|---|---|
| aperture | 27 | 1.058 | 0.924 | 0.457 | 1.629 | 0.358 |
| near_field | 27 | 0.989 | 0.946 | 0.241 | 1.540 | 0.472 |
| shared_wall | 27 | 1.131 | 0.942 | 0.175 | 1.764 | 0.498 |

### Aggregation by DECOH (onset-corrected)

| Decoh | n | mean | stdev within group |
|---|---|---|---|
| 0.10 | 27 | 1.059 | 0.450 |
| 0.30 | 27 | 1.059 | 0.450 |
| 0.50 | 27 | 1.059 | 0.450 |

`decoh` produces ZERO difference (identical to 6 decimal places). This is expected — per producer comment: "single-cavity drive doesn't have a teeter-totter; we still sweep it so analysis can ask whether methodological decoh (steps/duty equivalent) matters. To stay close to the JJ protocol we just record the value." The decoh field is metadata-only for this producer. Aggregations over decoh effectively collapse to 27 distinct `(shape, topology)` measurements × 3 decoh-replicates each.

### Aggregation by (REGIME, TOPOLOGY), onset-corrected

| Regime × Topology | n | mean | median | min | max |
|---|---|---|---|---|---|
| 1D × aperture | 9 | 1.373 | 1.581 | 0.908 | 1.629 |
| 1D × near_field | 9 | 1.318 | 1.467 | 0.946 | 1.540 |
| 1D × shared_wall | 9 | 1.453 | 1.653 | 0.942 | 1.764 |
| 2D × aperture | 6 | 1.101 | 1.101 | 0.924 | 1.278 |
| 2D × near_field | 6 | 1.411 | 1.411 | 1.282 | 1.540 |
| 2D × shared_wall | 6 | 1.503 | 1.503 | 1.354 | 1.653 |
| 3D × aperture | 6 | 0.909 | 0.909 | 0.893 | 0.924 |
| 3D × near_field | 6 | 0.677 | 0.677 | 0.534 | 0.819 |
| 3D × shared_wall | 6 | 0.856 | 0.856 | 0.787 | 0.925 |
| 4D × aperture | 6 | 0.691 | 0.691 | 0.457 | 0.924 |
| 4D × near_field | 6 | 0.387 | 0.387 | 0.241 | 0.534 |
| 4D × shared_wall | 6 | 0.550 | 0.550 | 0.175 | 0.925 |

### TLT c-ladder predictions vs OBSERVED summary

| Regime | Predicted c/c | Observed mean c/c (onset) | Δ (pred − obs) | within ±15%? |
|---|---|---|---|---|
| 1D | 0.250 | 1.381 | −1.131 | NO |
| 2D | 0.625 | 1.339 | −0.714 | NO |
| 3D | 1.000 | 0.814 | +0.186 | NO |
| 4D | 1.625 | 0.542 | +1.083 | NO |

Zero regimes match prediction within ±15%. The OBSERVED ordering is 4D < 3D < 2D ≈ 1D — INVERTED relative to the predicted (1D < 2D < 3D < 4D) ladder.

## Verdict — mapping to pre-registered F-cases

Per pre-registration `tests/test_t17_description.md` §`Honest-negative protections`:

- **F1 (method bug)** — *"If Phase 1 returns v_eff ≠ c for 3D-regime homo-pairs, method has a bug. Halt and debug before Phase 2."* — Phase 1 not run (per current state of project); Phase 2 launched directly on the new producer. 3D mean = 0.814c is more than ±15% below 1.000c (−18.6% deviation). 3D max = 0.925c (Octahedron + 16cell aperture/shared_wall) lands just inside the lower edge of the band; 3D min = 0.534c (Octahedron near_field) is far below. The mean is below band ⇒ F1 triggered.

- **F2 (regime-dep falsified at substrate level)** — *"If Phase 2 returns v_eff ≈ c for ALL regimes (no regime-dependence)"* — Phase 2 does NOT return ≈ c for all regimes. Observed regimes differ substantially from c AND from each other. F2 NOT triggered.

- **F3 (formula partially right but values miss)** — *"If Phase 2 returns intermediate values not matching any predicted c_dim (e.g. 1D gives 0.6c instead of 0.25c)"* — Yes in principle, BUT the regime ORDERING is also inverted (1D > 3D > 4D) which means the framework structure itself doesn't survive even charitably-fitted variants of the formula. F3 is a SECONDARY observation: even if F1 method bug is fixed, the framework predicts 1D ≤ 2D ≤ 3D ≤ 4D (ascending) while data shows 4D ≤ 3D ≤ 2D ≤ 1D (descending in 1D-2D-3D, then 4D drops further). A "fitted" formula could not save this.

- **F4 (4D inconclusive because v > c can't manifest)** — Pre-registered: *"4D regime test may be inconclusive because predicted v > c can't manifest as literal first-arrival speed (Maxwell forbids). Look for anomalous phase velocity or negative group delay signatures instead."* — Phase 2 collected only Poynting magnitude at midpoint and at cavity-B center (`poynting_midpoint.npy`, `poynting_at_B.npy`) and Ez magnitude at vertex probes (`vert_field_*_ez.npy`). Phase velocity / group delay observables (complex Ez at multiple positions for cross-correlation, dispersion fitting) were NOT collected. F4 is OPERATIVE for 4D regardless of 3D verdict — the producer cannot probe the predicted superluminal phase velocity.

- **F5 (Phase 1 drive-asymmetry artifact)** — N/A; Phase 1 not run.

### Primary verdict: **F1**

The methodology has at least one substrate-level bug (3D sub-band by 18.6%, 1D/2D apparent-superluminal). The dim-c-ladder remains UNTESTED at substrate level. Phase 2 cannot be read as either confirmation or substrate-level falsification of the TLT dimensional-c-ladder claim.

### Concurrent secondary verdicts:

- **F3 SECONDARY** (pre-emptive): the regime ordering is inverted vs prediction, suggesting that even a bug-fixed Phase 3 will trigger F3 — but this should be confirmed by Phase 3 with the bug fixed before declared.
- **F4 OPERATIVE** for 4D: the producer's observable set cannot probe superluminal phase velocity / negative group delay; this is inherent to the Phase 2 design, not a runtime bug.

## Two-context interpretation

### Context A — "Substrate-level falsification" reading

If the F1 bug is taken at face value, a charitable reading is that the FDTD substrate is doing exactly what physics requires (light at c, threshold-detected with rising-edge crossing) and the data are simply showing methodological artifacts:
- The 1D "needle" cavities (Linear_Dimer, BentLinear_90/135) have unphysically thin walls and ConvexHull-padded geometry (per producer's "add two micro-perturbation vertices" path) — the Poynting probe at cavity-B "center" may sit in an unphysical region or near a wall hot-spot, triggering threshold crossing from leakage, not propagating wave.
- The single drive port at probe A is at vertex 0 of cavity A — for very-low-vertex-count shapes (N=2 dimers), the drive geometry overlaps the cavity-B detection region more closely (because both cavities have very limited spatial extent in the dimer's perpendicular directions).
- The 4D Tesseract has 16 vertices projected to 3D — the 3D-projected drive injection is spread across many points, but the cavity-B detection at center may sit in an interior near-field that's never strongly excited (consistent with Tesseract's measured v=0.18–0.46c, the slowest in the dataset).
- In this reading, the dim-c-ladder is **untested**, and the data are consistent with FDTD-baseline at-or-below-c with geometry-dependent artifacts. Future Phase 3 with a fixed methodology (per `Active pursuits` below) would re-test.

### Context B — "Dim-c-ladder falsified at the data-pattern level" reading

If the F1 bug is ignored and the observed regime ordering is taken seriously, the data ORDER is inverted from prediction: 1D and 2D appear FASTER than 3D, with 4D slowest. This is the exact opposite of what TLT predicts (Fibonacci-pair-sum/8 ascending with dimension). Even if a fitted formula could rescale magnitudes, an inversion of order is hard to rescue — the structural claim "higher-dim regimes propagate FASTER" would be falsified at the pattern level.

However, attributing the inversion to physics is unsafe because:
1. The 1D-vs-2D mean values (1.38c vs 1.34c) are physically impossible (substrate is FDTD; Maxwell ≤ c). So at least 1D and 2D values are method artifacts.
2. The 3D < c result (0.81c) also crosses the substrate ceiling in the "wrong" direction (sub-c by 18.6%), indicating that the threshold-onset correction itself is geometry-sensitive (different shapes have different envelope dispersion, so the simple onset-shift correction doesn't fully compensate).

The two interpretations converge on: **the dim-c-ladder is untested by Phase 2**. Context A (charitable reading) is preferred because Context B requires attributing physical meaning to provably non-physical values.

## Phase 3 prerequisites (informational; user will decide whether to launch)

NOT a launch proposal. Pre-registration §F1 explicitly says "Halt and debug before Phase 2" — since Phase 2 already ran, the equivalent ask is "halt before Phase 3 and debug." Notes that future Phase 3 would need:

- **Pulse-onset reference in producer**: subtract `(PULSE_CENTER - σ·√(2 ln(1/thresh)))` in `t_first_arrival_s` directly (currently producer reports `step_first * dt`, requiring downstream correction).
- **Probe-B placement check**: ensure cavity-B "center" probe is inside the actual cavity interior, not on a wall or in a degenerate region. For N=2 (Linear/BentLinear) and N=3 (Triangle) shapes, the ConvexHull-padding makes the interior thin; probe placement should be the geometric centroid of the actual interior mask, not the grid coordinate `c_B`.
- **Phase-velocity observables**: complex Ez (or Ex/Ey) traces at probe B, FFT'd against the drive-frequency carrier, give phase velocity. Group delay needs envelope cross-correlation between two distinct points along the propagation path. Both are required for F4-aware 4D test.
- **Sanity calibration**: pre-emit a c-speed plane-wave pulse with no cavity geometry and measure step_first_arrival at d_AB. Subtract this baseline from all geometry-included measurements. Calibrates out the producer's threshold-convention residue.
- **Asymmetry check**: drive cavity B (instead of A), measure step_first at cavity A. v_eff should be symmetric — if not, asymmetry quantifies the geometry/probe artifact.

## Data provenance

- **Raw data**: BOX-2 (178.105.112.40), path `/root/tpu_resim_2026_05_09/cipher_v12/fdtd_results_t17_phase2/`, 81 subdirs (one per `(shape, topology, decoh)` config), each containing `meta.json`, `derived_speeds.json`, `poynting_midpoint.npy`, `poynting_at_B.npy`, `vert_field_A_ez.npy`, `vert_field_B_ez.npy`, `freqs.npy`. Total ~366 MB on BOX-2.
- **Producer**: `/root/tpu_resim_2026_05_09/test_t17_phase2_dim_speed.py`, sha256 `2aae2b11eb4400c303cb8982e46d33af6796a5fde2e53202b24e045203fe5e46`. Pilot log: `/root/tpu_resim_2026_05_09/logs/t17_phase2.log` (81 configs / 4.0 min wall / 16 workers; 0 failed; 0 skipped).
- **Local pull (JSON only, ~110 KB)**: `data/t17_phase2_results/*/derived_speeds.json` + `*/meta.json`. The raw `.npy` traces remain on BOX-2 and were NOT pulled (per task instruction "don't pull 366M of raw npy"). Future Phase 3 phase-velocity work will need the `.npy` traces; ad-hoc fetch via `rsync --include='*_ez.npy'` when needed.
- **Producer snapshot (local)**: `data/t17_phase2_results/test_t17_phase2_dim_speed.py.snapshot` (immutable copy for reproducibility).
- **Analysis script**: `scripts/t17_phase2_analyze.py`.
- **Aggregated summary**: `data/t17_phase2_results/_analysis_summary.json` (per-config rows + by-regime / by-topology / by-decoh / by-regime-topology aggregations + verdict block + onset/center comparison).

## Sources

Internal:
- Pre-registration: `tests/test_t17_description.md` (this finding's primary anchor)
- Producer: `test_t17_phase2_dim_speed.py` (BOX-2)
- Engine: `tpu_resim_engine_v2.py` (BOX-2; engine v2 with Poynting + phase-preserving probes)
- Memory: `[[project_c_ladder_per_cycle]]` — c-ladder canonical for d ≤ 3; d ≥ 4 from extrapolation
- Memory: `[[project_dimensional_progression_v2]]` — dim regime convention
- Memory: `[[gotcha_c_over_4r_heuristic_wrong]]` — drive frequency 1.5 GHz used in producer is per the c/(4R) baseline; this gotcha already warns that c/(4R) underestimates TM010 by ~2.2× for the well-known shapes, but T-17 first-arrival is envelope-driven (per producer comment), so we accept the residue for this measurement.
- Memory: `[[feedback_intellectual_honesty_first]]` — operative protocol for this verdict
- Memory: `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — operative structure
- Companion finding (different test, same engine): `42_wave2_honest_negatives_2026-05-15.md` (F_TRUE retune family); `45_z6_hpc039_group_delay_2026-05-15.md` (group-delay methodology, relevant for future Phase 3 F4-aware test).

External (slugged in BIBLIOGRAPHY.md, see also):
- FDTD pulse-arrival convention: see Taflove & Hagness (Computational Electrodynamics, 3rd ed., 2005) Ch. 7 for the standard "threshold-on-rising-edge" first-arrival definition. The producer's choice of `0.1 × max` threshold without rising-edge-emission-reference is non-standard; the onset correction in this analysis restores the symmetric-threshold convention. New slug: `[ref:taflove-hagness-2005]`.
- Anomalous phase velocity / negative group delay (relevant to F4): see Steinberg et al., PRL 71, 708 (1993) on tunneling-time superluminal phase velocity (does NOT carry information faster than c); and Garrett & McCumber, PRA 1, 305 (1970) on anomalous group velocity in dispersive media. Both are NOT engaged by this verdict (Phase 2 doesn't collect phase-velocity observables), but are the literature anchor for any future Phase 3 4D-aware design. New slugs: `[ref:steinberg-1993]`, `[ref:garrett-mccumber-1970]`.

## Cross-references

- Pre-registration: `tests/test_t17_description.md`
- Companion test (Phase 1, not yet run): same doc, §`Phase 1`
- Engine readiness: `tpu_resim_engine_v2.py` has phase-preserving Ez probe (`field_component_at`, gap #2 resolved 2026-05-14, per `data/engine_gaps.md`). This means a future Phase 3 with phase-velocity observables IS feasible on existing infrastructure; the producer just needs to record complex Ez time series and run FFT vs drive carrier.
- R-15 phase-spiral angle test (`54_r15_homo_pair_null_2026-05-15.md`): independent honest-negative on phase observables in homo-pair data; methodologically related (phase-aware probes on JJ pair data) but tests a different theoretical claim (R-15 spiral angle, not c-ladder).
- T-13 producer: shares engine + grid + pulse infrastructure with T-17 Phase 2; Phase 3 producer would reuse T-13 patterns.
- Memory candidate (new gotcha): `gotcha_pulse_center_offset_first_arrival.md` — *Any FDTD first-arrival velocity measurement must reference the time of THRESHOLD CROSSING at the emitter, NOT step 0 nor the pulse center.* The onset-step calculation is `pulse_center - sigma * sqrt(2 * ln(1/threshold))`. Documented in this finding; will write project-memory file separately.
