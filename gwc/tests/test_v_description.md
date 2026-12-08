# Test V — K-nacci Constants Drive Sweep (Meta-Cycle Selectivity)

**Status:** Designed 2026-05-11. Awaiting launch (queued after Test U lands).
**Pre-registration per [Test Description First] protocol.**

## Question

Does drive frequency set to a K-nacci limit constant cleanly bias the cavity's mode response toward that meta-cycle's organizing topology?

The K-nacci constants are limit ratios of K-nacci recurrences (next term = sum of last K). They converge to 2 as K → ∞. Each meta-cycle has a characteristic K and a characteristic limit constant.

| Meta-cycle | K | Limit constant | Drive freq (GHz) at f₀=1 |
|---|---|---|---|
| 1 (cell) | 2 | φ ≈ 1.61803 | 1.618 |
| 2 (cluster) | 3 | τ₃ ≈ 1.83929 | 1.839 |
| 3 (region) | 5 | pentanacci ≈ 1.96595 | 1.966 |
| 4 (device) | 8 | octonacci ≈ 1.99196 | 1.992 |
| 5 (beyond) | 13 | tridecanacci ≈ 1.99975 | 1.999 |

If the framework holds, drive at each constant should excite a measurably different fingerprint family, where the dominant mode subset's eigenvalue ratio class corresponds to that meta-cycle.

## Distinction from Test U

Test U drives at consecutive-binary-Fibonacci pair ratios (1.500, 1.618, 1.707, 1.751, 1.799 GHz). All five are within meta-cycle 1's binary recurrence; they progress toward φ. Test U probes within-meta-cycle 1 variation.

Test V drives at the K-nacci limit constants ACROSS meta-cycles. Different recurrence widths, different limit values. Cleanly separates meta-cycle 1 from meta-cycles 2-5.

## Predictions (pre-registered)

**Prediction P1 (strong):** Drive at φ (1.618 GHz) produces the SAME fingerprint family as Test U's φ point. (Sanity check.)

**Prediction P2 (load-bearing):** Drive at the five K-nacci constants produces five distinguishable fingerprint families. "Distinguishable" = pairwise cosine similarity between the spectrum vectors at adjacent K-nacci constants is < 0.7. If pairwise similarities are all ≈ 1.0, meta-cycles do not select via drive frequency alone — they must be selected architecturally (via scale).

**Prediction P3 (architectural):** At each drive frequency, the dominant mode subset's eigenvalue ratio class is closer to the corresponding K-nacci constant than to the other constants. I.e., at drive 1.839 GHz, the dominant modes' ω_n / ω_n-1 ≈ 1.839 ± ε rather than near 1.618 or 1.966.

**Prediction P4 (resolvability):** At room-temp Q (~10⁴ for Al), the meta-cycle 4 and 5 constants (1.992 and 1.999) may be indistinguishable because the cavity's own linewidth (~150 kHz at 1.5 GHz, ~200 kHz at 2 GHz) approaches the spacing. The 1.992 vs 1.999 spacing is ~7 MHz absolute, well above linewidth, so they SHOULD resolve. If they don't, the resolvability ceiling is lower than the math predicts.

## Falsification criteria

- P2 fails (cosines ≈ 1.0 across all K-nacci constants): drive_frequency alone does NOT select meta-cycle. Meta-cycle is locked at the architectural scale level. This narrows the program surface but does not invalidate the framework.
- P3 fails (dominant ratios bear no relation to the drive constant): the cavity's mode subset selection is not biased by drive frequency at the predicted ratios. This would force a rethink of the dim_context axis as a drive-controllable parameter.
- P1 fails (φ at Test V doesn't match Test U's φ): something is wrong with the test setup; not informative about the framework.

## Configuration

- **Shapes:** bicone (canonical primitive), 120-cell (4D-projected multi-band candidate). Same as Test U for direct comparison.
- **Drive frequencies:** 1.618, 1.839, 1.966, 1.992, 1.999 GHz (the five K-nacci constants).
- **Decoh:** 0.30 (canonical pulsed operating point).
- **Drive mode:** unison 3-source F-2 standard.
- **Grid:** 128³, R_cells=29.
- **Steps:** 3000.
- **Readout:** per-vertex spectrum at 200 bins, full eigenvalue spectrum, aggregate `n_unique_peaks_100mhz_bins`.

**Total runs:** 2 shapes × 5 drives = 10 simulations. Estimated wall ~25 min on idle Hetzner, longer under contention.

## Analysis steps (pre-registered)

1. For each (shape, drive) run, extract: per-vertex spectrum, peak count, top-10 SVs.
2. For each shape, compute pairwise cosine similarity matrix across the 5 drives. Report which adjacent K-nacci constants are distinguishable.
3. For each (shape, drive), identify the dominant mode subset (top 3-5 spectral peaks). Compute ratio of adjacent dominant frequencies ω_n+1 / ω_n. Compare to the drive constant.
4. Cross-reference Test U results: at drive=1.618 GHz, V and U should produce identical fingerprints (sanity check P1).
5. Update `physics/fibonacci_bands.md` "Test U context" section with the V outcome.

## Linked work

- Drives the `dim_context` discrete-axis claim in `PROGRAMMING_SURFACE.md`.
- Tests theory-side claims in `RELATED_RESEARCH.md`:
  - "Drive frequency at K-nacci constants may bias meta-cycle selection" (currently theory → GWC, working assumption)
  - "Cipher v12's CN-based band-assignment generalizes to drive-frequency band-assignment" (currently open question)

## Implementation

To be written as `test_v_knacci_drive_sweep.py` after Test U completes. Will mirror Test U's structure with the new drive frequency set. Same engine, same protocol; only the drive frequency table changes.
