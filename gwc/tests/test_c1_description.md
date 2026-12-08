# Test C1 — 256³ G2 Follow-up on Bicone

**Status:** Designed 2026-05-11. Awaiting launch.
**Pre-registration per [Test Description First] protocol.**

## Question

What is the true asymptote of the bicone fingerprint peak count under fine-grained discretization?

Test G2 converged at 192³ → 81 unique peaks but the count was still monotonically increasing:
- 64³ → 57 peaks
- 96³ → 69 peaks
- 128³ → 76 peaks
- 192³ → 81 peaks

The monotone-increasing trend means convergence has not been confirmed; 81 may still be undercounting. One more grid step (256³) tightens the asymptote.

## Distinction from G2

G2 swept grid resolution at fixed drive parameters and showed convergence within its 64³ → 192³ range. C1 adds one heavier point. Same drive, same shape — just a finer mesh.

## Predictions (pre-registered)

**P1 (load-bearing):** 256³ → 82–84 peaks. If the count stays within 1–3 of the 192³ value (81), the asymptote is confirmed near 82 ± 1. We can claim the bicone fingerprint has *approximately 82 unique modes per cycle* with confidence.

**P2 (architectural):** If 256³ → ≥ 86 peaks (a > 6% bump from 192³), the asymptote is further out than expected. Either (a) grid still doesn't resolve some high-frequency mode populations and we need 384³ or 512³, or (b) the peak-finding threshold is too generous and we're counting noise peaks. Re-examine the `find_top_peaks` settings (noise floor, min separation).

**P3 (numerical):** Wall time ~2 hours under contention. Single-core process; 7 cores otherwise used by B1-B4 + Test U. If Hetzner contention is high, push to ~4 hours.

## Falsification criteria

- 256³ < 80 peaks: monotone trend breaks. Either G2 was over-counting (likely a peak-finder threshold artifact) or 256³ has some grid artifact suppressing detection.
- Wall time > 8 hours: 256³ is impractical for routine GWC work. Document the convergence claim with caveat "192³ is the practical-feasibility ceiling".

## Configuration

- **Shape:** bicone.
- **Grid:** 256³ (vs G2's 192³ max). Memory: 256³ × 6 Yee components × float32 = ~400 MB per simulation. Hetzner has plenty of RAM (~30 GB).
- **R_cells:** 58 (scaled linearly with grid; 192³ used R = 43, so 256³ → R = 58 to keep CAVITY_RADIUS_M = 0.05 with DX = 2.2 × 0.05 / 256 × 2).
- **Drive freq:** 1.125 GHz (matches G2).
- **Decoh:** 0.10.
- **Drive mode:** unison (the F-2 default).
- **Steps:** 3000.
- **Readout:** per-vertex spectrum, peak count under the same `find_top_peaks` settings used in G2 (`noise_floor_db = −30`, `min_sep_hz = 5e7`, `top_n = 10`).

**Total runs:** 1 simulation. Estimated wall ~2 h on idle Hetzner, up to 4 h under contention. **LAUNCH LAST.**

## Analysis steps (pre-registered)

1. Run 256³ bicone at the same drive/decoh as G2.
2. Extract per-vertex spectra, find top peaks per vertex, aggregate `n_unique_peaks_100mhz_bins`.
3. Plot the convergence sequence 57 → 69 → 76 → 81 → [C1] on log(N) vs n_peaks axis. Fit asymptote.
4. If consistent (within 1–3 of 81), declare the asymptote pinned at ~82 ± 1 peaks and close the G2 follow-up question.
5. Update `physics/fibonacci_bands.md` or `findings/test_g2_synthesis.md` with the C1 result.

## Outputs

- Script: `/root/tpu_resim_2026_05_09/test_c1_256_g2.py`
- Results: `/root/tpu_resim_2026_05_09/results_test_c1/test_c1_results.json`

## Linked work

- `findings/test_g2_synthesis.md` — G2 convergence narrative gets the closing data point.
- Patent 5 "distinguishable states" claim depends on the asymptote.
- `tests/pending.md` item 8 — "256³ fingerprint asymptote" (low priority but worth closing).

## Concurrency note

C1 is single-process and heavy. Launch AFTER B1/B2/B3/B4 are running so the box's BLAS threads have settled. Under the 7-core budget, B1-B4 occupy ~4 cores; C1 takes 1 (it's not BLAS-heavy — FDTD is memory-bandwidth-bound). All five tests should coexist. If we see contention (per-step wall > 1.5× idle), pause B4 (least time-critical of the B's) until C1 completes.
