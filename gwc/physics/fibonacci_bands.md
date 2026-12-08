# Fibonacci Bands — the dim_context Axis

> "Dimension" in this framework is NOT spatial axis count. It is a band of organizing topology indexed by a K-nacci recurrence. Each cavity at each scale reads in one of these bands. There are 15 bands across 5 meta-cycles before the super-meta-cycle close.

## The full ladder — 15 dims across 5 meta-cycles

Each meta-cycle uses a K-nacci recurrence where the next term equals the sum of the previous K terms. K itself runs through Fibonacci: K = 2, 3, 5, 8, 13. The K-progression is self-similar (Fibonacci of Fibonacci).

| Meta-cycle | Dims | K | Recurrence | Limit constant (super-meta close direction) |
|---|---|---|---|---|
| 1 | 1–3 | 2 | F(n) = F(n−1) + F(n−2) | φ ≈ 1.61803 |
| 2 | 4–6 | 3 | T(n) = T(n−1) + T(n−2) + T(n−3) | τ₃ ≈ 1.83929 (tribonacci) |
| 3 | 7–9 | 5 | sum of last 5 terms | ≈ 1.96595 (pentanacci) |
| 4 | 10–12 | 8 | sum of last 8 terms | ≈ 1.99196 (octonacci) |
| 5 | 13–15 | 13 | sum of last 13 terms | ≈ 1.99975 (tridecanacci) |
| (super-meta close) | ∞ | → ∞ | — | → 2.000 |

The limit constants are well-known mathematical objects (K-nacci constants approach 2 as K → ∞ — this is a theorem, not an assumption).

Within each meta-cycle, the three dim ratios are consecutive-term ratios of the K-nacci sequence that PROGRESS toward the K-nacci constant. So:
- Meta-cycle 1: dim 2 ≈ 1.500, dim 3 → φ ≈ 1.618.
- Meta-cycle 2: dim 4 ≈ 7/4 = 1.75, dim 5 ≈ 13/7 = 1.857, dim 6 → τ₃ ≈ 1.839.
- Meta-cycle 3: dim 7, 8 progress toward, dim 9 → pentanacci constant.
- And so on.

**Working convention for dim_context labels:** I use `dim_n` to mean the nth band (dims 1–15). Within meta-cycle m, the three dims are labeled (m, "early"), (m, "middle"), (m, "close"). The "close" dim equals the K-nacci constant for that K. Confirmation of the exact within-meta-cycle indexing is pending.

## Conservation and overflow

Conserved per SIM-003 v7: `f_max_temporal(d) + global_r(d) ≈ FRAMERATE[d]`.

Each band has a hard ceiling at `r = 0.5`. When local accumulation reaches r=0.5, excess overflows into the next band.

## Framerate (still under verification beyond meta-cycle 2)

SIM-003 v7 established framerates for dims 1–6: `{2/8, 5/8, 8/8, 13/8, 21/8, 34/8}` (Fibonacci/8). 8/8 ≡ c. This is the binary-Fibonacci framerate ladder.

**Open question:** does the framerate ladder for higher meta-cycles follow K-nacci similarly? I.e., dim 4–6 framerate from tribonacci/some-denominator, dim 7–9 from pentanacci, etc.? SIM-003 v7 input the framerate values for dims 1–6 directly; it did not derive them from the recurrence. A clean test would be to run an analogous SIM-003-style simulation for dims 7+ with K-nacci framerate inputs and check the conservation sum holds.

If yes, the framerate-conservation law generalizes naturally to all 15 bands.

## How cipher v12 reads dim_context for a given atom

`cipher_v12.txt`: CN ≤ 6 → {2,3} dominates ("2D read"). CN ≥ 7 → {3,5} dominates ("3D read"). The transition is at CN = 6, which is exactly 50% of the 3D kissing number (12) — the r=0.5 ceiling expressed at cluster scale.

## How dim_context applies to a GWC cavity

A cavity's eigenvalue ratio class sets which Fibonacci band it natively reads in. A cuboctahedral or icosahedral cavity (CN=12, {3,5} dominant) reads 3D. A hex / HC cavity ({2,3} dominant) reads 2D. A 24-cell-projected cavity ({5,8} dominant) reads 4D.

This is a property of cavity geometry. It is largely set at fabrication time. But:

- Drive frequency can BIAS which band's modes get most excited if the cavity has eigenmodes in more than one band (open question — see `frequency_scaling.md`).
- The 619-shape library covers all six bands and is the cell-layer fingerprint dictionary for the dim_context axis.

## Why dim_context is NOT a free knob

You cannot change a cavity's dim_context by twisting a dial. You can:

- Choose a cavity whose geometry is in the band you want.
- Drive at a frequency that biases excitation toward modes in the band you want.
- Compose multiple cavities in a cluster where each reads a different band, then exploit cross-scale coupling between bands.

## What {7}-fold IS and IS NOT (don't get this wrong again)

{7}-fold rotational symmetry (HPC-039 winner, 2.7% error vs 8–56% others) is a **frustration overtone** inside whatever Fibonacci band the cavity is in. {7,9,11,13} intruders produce the second set of nuclear magic numbers (28, 50, 82, 126).

- {7}-fold is NOT dimension 7.
- {7}-fold is NOT a band.
- {7}-fold IS a self-resonant rotor element usable as a gate / memory inside a band.

## Why the K-progression itself being Fibonacci matters

K runs through 2, 3, 5, 8, 13 — these are the Fibonacci numbers F₃ through F₇. The recurrence WIDTH at each meta-cycle is itself a Fibonacci term. So the meta-structure is self-similar: Fibonacci-of-Fibonacci.

Architectural consequence: the 4-layer architecture (cell → cluster → region → device) maps onto K = 2, 3, 5, 8. Each layer is one meta-cycle. The fifth meta-cycle (K=13) is past the architectural ceiling and at the super-meta-cycle close, which gives a natural stopping point for the architecture.

Composition consequence: a cluster (K=3) implements tribonacci mixing on cell-scale modes. The cluster's response at each tick is the sum of the previous 3 cell-scale ticks. Region (K=5) is pentanacci mixing on cluster modes. Device (K=8) is octonacci mixing on region modes. The recurrence IS the cross-scale coupling math, not a metaphor for it.

## Test U context

The Fibonacci-ratio drive sweep currently running (Test U) drives at the consecutive-binary-Fibonacci pair ratios (1.500, 1.618, 1.707, 1.751, 1.799). These are all within meta-cycle 1's binary recurrence — they progress toward φ. The 1.751 and 1.799 points I earlier labeled "5D" and "6D" are actually still meta-cycle 1 ratios that approach φ from above.

**A follow-on Test V would drive at K-nacci CONSTANTS** (φ, τ₃, pentanacci, octonacci, tridecanacci) to test meta-cycle selection cleanly. Each constant biases the cavity toward its own meta-cycle. Distinguishable fingerprints across the K-nacci constants → meta-cycle axis is real and the cell can read multiple meta-cycle bands. Degenerate fingerprints → the cell layer is locked to a single meta-cycle and band selection happens architecturally (via scale, not drive).

## Source

- `time_ledger_theory/cipher_v12/cipher_v12.txt`
- `time_ledger_theory/tlt notes/theory/formula.txt` (Fibonacci pair table)
- `time_ledger_theory/sim003_v7_code/TEST_DESCRIPTION_V7_RUN_2026-04-19.txt` (framerate per band)
- TLT-001 foundation pathway
- Memory `project_meta_fibonacci_cycles.md` (cycle recurrence orders Fibonacci)
- User clarification 2026-05-11 (K-nacci interpretation)

## Drive frequency at Fibonacci ratios — hypothesis to test

If a cell's eigenmode spectrum spans multiple bands, driving at the ratio f₀ × 1.5 should bias the {2,3} modes, f₀ × 1.618 should bias the {3,5} modes, f₀ × 1.707 the {5,8} modes, etc. Cleanly testable:

1. Pick a multi-band-capable shape (e.g., a 120-cell or a multi-shell composite).
2. Sweep drive frequency across f₀ × {1.5, 1.618, 1.707, 1.751, 1.799}.
3. Measure which mode subset lights up at each drive.
4. Check whether the dominant mode's eigenvalue ratio class matches the corresponding Fibonacci pair.

If the hypothesis holds, drive frequency is a clean lever for selecting dim_context, and the compiler gets a discrete 5-value `band` parameter instead of a continuous bias.

If the hypothesis fails, drive frequency is just a mode subset selector and dim_context is locked at fabrication time.

## Source

- `time_ledger_theory/cipher_v12/cipher_v12.txt`
- `time_ledger_theory/tlt notes/theory/formula.txt` (Fibonacci pair table)
- `time_ledger_theory/sim003_v7_code/TEST_DESCRIPTION_V7_RUN_2026-04-19.txt` (framerate per band)
- TLT-001 foundation pathway
