---
name: 41-f-true-eigenmode-sweep
description: "Established canonical cavity fundamentals via broadband-Gaussian + FFT eigenmode discovery for 5 geometries. The c/(4R) heuristic used in test_jj_fibonacci_stack is 2.2× too low; this caused wave-2 (BC-Trap, Photon-Harvest, JJ-CL-2) to drive at HALF resonance. F_TRUE values now in cipher_v12/cavity_eigenfrequencies.json for all future tests."
metadata:
  node_type: finding
  type: infrastructure
  status: BASELINE_ESTABLISHED
---

## Headline

**The c/(4R) heuristic underestimates closed-cavity TM010 fundamentals by ~2.2×.** Discovered fundamentals (broadband-Gaussian FDTD eigenmode sweep, NX=64, R=22, DX=2.5mm):

| Shape | Fundamental (GHz) | c/(4R) heuristic (GHz) | Ratio | Other low modes (GHz) |
|---|---|---|---|---|
| bicone | **2.799** | 1.364 | 2.05× | 2.974 |
| prism_7fold | **3.044** | 1.364 | 2.23× | 3.184 |
| prism_11fold | **3.044** | 1.364 | 2.23× | (single mode found) |
| prism_13fold | **3.009** | 1.364 | 2.21× | 3.499, 3.674, 5.564, 7.733 |
| octahedron | **3.044** | 1.364 | 2.23× | 3.289, 7.138, 8.853, 8.993 |

Bicone is uniquely lower (~2.8 GHz vs ~3.0 GHz for the prism family + octahedron) — consistent with dipyramidal-vs-prism volume difference. The prism/octahedron clustering near 3.04 GHz reflects shared effective inner-radius geometry.

## Why this matters (the wave-2 retroactive diagnosis)

All three wave-2 nulls from 2026-05-15 share one root cause:
- BC-Trap-Composite drove at 1.5 GHz → **0.49× true bicone fundamental** → cavity far off-resonance → BMG Lorentz had zero field to engage → mag_ratio identical across all arms (finding doc context: this session's C1 diag report)
- Photon-Harvest drove at 1.5 GHz → **0.49× true prism_7fold fundamental** → no Q, no concentration, no 7-fold lock, no absorption (finding doc context: C2 diag report)
- JJ-CL-2 drove at 1.5 GHz → cavity passband at 2.9–3.2 GHz per D1 → S_AB readout at float32 FFT noise floor → C1 baseline reciprocity_delta = 0.36 vs Onsager floor 0.05 (finding doc context: D1 diag report)

C2 agent's analytical estimate for prism_7fold TM010 was 2.55 GHz; FDTD discovery gives 3.044 GHz (within 20% of the analytical, expected difference because analytical uses circumscribed-cylinder approximation).

## Method

Per-shape:
1. EMFDTD3D on 64³ Cartesian grid, dx = 2.5 mm. Build PEC-walled cavity via `build_polyhedral_cavity` with R_cells = 22, wall_cells = 2.
2. Place probes at all polyhedron vertices via `get_vertex_positions(frac=0.80)`.
3. Drive **vertex 0** (additive Ez source) with HPC-039-style Gaussian-windowed sine: envelope width `t_width = 5/f_center`, center freq 3 GHz, t0 = 3·t_width.
4. Run 6000 timesteps (dt = 4.76 ps; total ~29 ns; ample ringdown after pulse).
5. FFT every probe trace (rfft, float64).
6. **Exclude probe 0 (source vertex)** from mode-discovery — it carries dominant direct source contribution that drowns weaker cavity modes by 4 orders of magnitude.
7. Find local maxima in mean-of-non-source-probes spectrum with:
   - frequency > 100 MHz (skip DC + first 5 bins)
   - amplitude > 3% of max
   - **uniformity ≥ 30%** (at least 30% of non-source probes show >20% of peak amplitude at this bin)

Took ~27 sec wallclock per shape; full sweep ~2.2 min total.

## Caveats

1. **First-pass discovery, single drive frequency (3 GHz center).** A second pass with f_center = 1.5 GHz would find any sub-3GHz modes we missed; a pass at 5 GHz would extend to higher modes. The 5 modes per shape captured are the dominant ones at 3 GHz drive, not necessarily the complete eigenmode spectrum.
2. **Bicone-aperture-pair (JJ-CL-2 geometry) NOT included** — paired-cavity discovery requires a separate run. Per the finding doc, use bicone-single fundamental as first-order approximation for the pair until a paired-discovery sweep is run.
3. **prism_11fold returned only 1 mode** with the uniformity threshold ≥ 30%. Either prism_11 has tightly-clustered modes the FFT bin width (~163 MHz) can't resolve, or its higher modes have lower vertex uniformity than the threshold. Future refinement: increase N_STEPS to 12000 to halve bin width.
4. **NX=64, R=22 is on the coarse side.** R/λ_cell ~ 9 cells per wavelength at 3 GHz — sufficient for cavity-mode identification but mode frequencies may shift by 1-3% at higher resolution.

## Output

- `cipher_v12/cavity_eigenfrequencies.json` — canonical schema:
  ```json
  {
    "discovered_at": "2026-05-15",
    "method": "broadband-gaussian-FDTD-FFT-eigenmode-discovery",
    "geometries": {
      "<shape>": {
        "fundamental_hz": <float>,
        "modes_hz": [<top-5 by amplitude, sorted by frequency>],
        "mode_uniformities": [<fraction of probes seeing each mode>],
        "f_heuristic_c_over_4R_hz": <reference>,
        "ratio_true_over_heuristic": <true/heuristic>,
        "NX": 64, "R_cells": 22, "DX_m": 0.0025, "dt_s": 4.76e-12,
        "N_STEPS": 6000, "f_center_drive_hz": 3e9, "n_probes": <int>
      }
    }
  }
  ```
- `tests/eigenmode_discovery/discover_f_true.py` — reproducible script.

## What unblocks

Per `[[project_session_checklist_2026-05-14]]` and the PRE_PLANNED_ANALYSES.md C4/C5/D2 entries:
- **C4 (BC-Trap retune)** — F_TRUE bicone fundamental 2.799 GHz replaces 1.5 GHz; combined with Lorentz parameter retune per C1 diag (ω_p/ω_0 = 1.0 was 0.3, Q=15 was 10, fill_fraction = 0.2 was 0.1) and joint_mid probe move off PEC wall.
- **C5 (Photon-Harvest retune)** — F_TRUE prism_7fold fundamental 3.044 GHz replaces 1.5 GHz; combined with drive-off-tail absorption metric per C2 diag.
- **D2 (JJ-CL-2 retune)** — F_DRIVE in bicone-aperture passband (~2.8 GHz first-order from bicone fundamental); combined with float64 trace persistence per D1 diag.
- **All new BOX-1 6-test scripts** (when F1a/F1b authoring lands) — use F_TRUE per shape instead of hardcoded F_FUNDAMENTAL.

## Sources

- C2 agent diagnostic (this session, 2026-05-15) — analytical TM010 prediction
- D1 agent diagnostic (this session) — JJ-CL-2 passband at 2.9-3.2 GHz, drive at 1.5 GHz at noise floor
- C1 agent diagnostic (this session) — BC-Trap BMG null at 1.5 GHz drive
- HPC-039 — original broadband-Gaussian + FFT eigenmode discovery methodology
- `tpu_resim_engine.py` — pinned engine snapshot at `data/results_test_jj_box2_producerfix/_scripts/full_phase1_2026-05-15T00-10-53/`

## Cross-references

`[[project_seven_fold_spectral_lock_jj]]` (HPC-039 envelope-lock methodology source), `[[feedback_intellectual_honesty_first]]` (the diagnosis chain that surfaced this systematic bug), `[[project_session_checklist_2026-05-14]]` C4/C5/D2 (consumers of F_TRUE).
