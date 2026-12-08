# Tests Index — Geometric Wave Compute

All tests indexed. For full Phase 1 result narrative, see `phase1_results.md`. For tests not yet run, see `pending.md`.

**Lookup / research findings:** `lookup_findings/` (curiosity-driven explorations; each doc cites sources via slug from `lookup_findings/BIBLIOGRAPHY.md`). Protocol: every finding doc adds new external refs to BIBLIOGRAPHY.md before merging. See [[feedback_findings_documentation_protocol]] in project memory.

## Naming convention

- Single-letter codes (A, B, C, ...) for individual tests, sometimes with version suffix (K → K2, G → G2, etc.).
- Legacy on/off-ratio tests are DEPRECATED; their replacements have the `2` suffix.

## Cell-layer tests

| Test | Question | Status | Result location |
|---|---|---|---|
| A | Injection modes | done | `tpu_resim_2026_05_09/results_pulled/results_test_a/` |
| B | Mixing vs beating | done | `results_pulled/results_test_b/` |
| C / C-v2 | State distinguishability | done | `results_pulled/results_test_c_v2/` |
| D | Cipher chain propagation | done — 14-orders-of-magnitude failure (drove Patent 7 revision) | `results_pulled/results_test_d/` |
| E | Prism Q-factor | done | `results_pulled/results_test_e/` |
| F | Single-cavity candidate sweep | done | `results_pulled/results_test_f/` |
| **F-2** | **Frequency-fingerprint readout (THE current cell-layer standard)** | **done** | `results_test_f2_*.json`, `findings/test_f2_synthesis.md` |
| G | Convergence study (legacy on/off metric) | DEPRECATED — did not converge | (killed) |
| **G2** | **Fingerprint convergence (F-2 metric)** | **CONVERGED 192³ → 81 peaks** | `results_test_g2/` |
| H | Fab tolerance (legacy metric + wrong bicone) | DEPRECATED | (killed) |
| **H2** | **Fab tolerance (F-2 metric)** | **±10% radius → 11% drift** | `results_test_h2/` |
| J | Sphere analytic validation | DEPRECATED — staircase artifact (7–10% error) | `results_test_j/` |
| **J2** | **Cubic cavity engine validation** | **<2% error on TM_110, TM_011, TE_101** | `results_test_j2/` |
| K | Vertex independence (single-vertex drive) | DEPRECATED — measurement artifact | `results_test_k/` |
| **K2** | **Vertex spectrum independence under F-2 drive (THE rank test)** | **bicone 10/10, octahedron 6/6, trig_pyr 3/4, square_planar 1/4** | `results_test_k2/` |
| L | Fine duty sweep | done — FWHM=0.05 sharp dip at d=0.5 | `results_test_l/` |
| M | Source vs cavity dip | done — SOURCE ARTIFACT confirmed, Patent 6 rebuild required | `results_test_m/` |
| N | Statistical replication | done — ~3% CV | `results_test_n/` |
| O | Hierarchical aperture-coupled pair | done — −41 dB max, FALSIFIED for "two cavities as one" | `results_test_o/` |
| P | Float64 trig_pyramidal | done — vertex 4 is true geometric node, eff rank 3 | `results_test_p/` |
| Q | Drive paradigm comparison | done — cavity has 81 intrinsic modes; structured drives select subsets | `results_test_q/` |
| R | Sphere baseline (control for vertex-count claim) | done | `results_test_r/` — TBD read |
| S | Real asymmetric bicone | done | `results_test_s/` — TBD read |
| T | Wider vocabulary sweep (prism_7/11/13, antiprism_8, dipyr_12, 120cell) | done | `results_test_t/` — TBD K2 rank test |

## Cluster-layer tests

| Test | Question | Status | Result location |
|---|---|---|---|
| O | Aperture-coupled pair at OFF-resonance drive (1.125 GHz) | FALSIFIED at off-resonance — see cell-layer row above. | `results_test_o/` |
| **O2** | **Aperture-coupled pair at PREDICTED META-RESONANCE (f₀ ± κ at 28% R and 21% R)** | **LAUNCHED 2026-05-11, PID 2688028 on Hetzner. ETA ~30 min.** | `results_test_o2/` (forthcoming) |
| W | Waveguide-coupled pair at meta-resonance (un-launched) | PENDING — to be designed if O2 falsifies. See `pending.md`. |

## Cipher v12 / dim_context tests

| Test | Question | Status | Result location |
|---|---|---|---|
| cipher_dimensional_lens | dim_context lens across 335 shape×dim combos | done | `cipher_dimensional_lens_summary.json` |
| cipher_sweep_tpu_lens | TPU-style sweep with cipher dim lens | done | `cipher_tpu_lens_summary.json` |
| SIM-003 v3/v4/v6c/v7/v8 | Cascade architecture validation, 1D-6D | done (v7) | `time_ledger_theory/sim003_v7_*` |
| HPC-021/022 | Icosahedral 12-node concentration | done — 5.3× at resonance | `research_data_raw/hpc_results/results_hpc021a-c/` |
| HPC-024 | Angular deficit sweep | done | `research_data_raw/hpc_results/results_hpc024/` |
| HPC-027 | Bicone apex sweep | done — 35° = 3428× EM gain | `research_data_raw/hpc_results/results_hpc027/` |
| HPC-039 | {7}-fold cavity resonance | done — 2.7% error self-resonant | `research_data_raw/hpc_results/results_hpc039/` |

## Analytical work

| Item | Status |
|---|---|
| SNR / power budget analysis (Johnson-Nyquist) | done — +64 dB headroom at 1 W |
| **Coupled-mode theory for shared-wall multi-chamber clusters** | **NOT STARTED — this is the next gated step** |
| Energy normalization audit (pulsed vs CW: 14.17 vs 6.81) | incomplete per gotcha (source UNSOURCED as of 2026-05-11) |
| FDTD α·u² quadratic nonlinearity confound audit | UNSOURCED as of 2026-05-11 |
