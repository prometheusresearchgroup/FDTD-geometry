# Collatz (3n+1) loops in GWC computation and compiler design — 2026-05-14

> Lookup finding — `interesting_lookup.txt` lines 40-44.

## Question

Is the 3x+1 (Collatz) loop something we can exploit in GWC computation, setup, and compiler logic, given the unique mathematical algorithms we've identified and the fact that we're building a custom compiler specific to this compute style?

Collatz: even n → n/2; odd n → 3n+1. Conjecturally always reaches 1. The trajectory is a parity-gated alternation between a halving (binary) move and a tripling-plus-one (ternary with carry) move.

## Why Collatz might land naturally in GWC — the {2,3} alignment

The substrate's organizing language is built on {2,3}:
- Cell layer is K=2 (Fibonacci/binary), cluster layer is K=3 (tribonacci). The compiler's cross-scale lowering passes already emit explicit K-arity recurrence ops (`COMPILER_INTERFACE.md` § 3; `physics/fibonacci_bands.md`).
- "{2} transports, {3} concentrates" was the prior universal frame (`project_factor3_concentrator_hypothesis.md`). Collatz literally uses these two as its only moves.
- Parity gating maps to decoh-as-program-selector: `physics/decoherence_selector.md` and `tests/test_jj_comprehensive_2026-05-13.md` § 6 show octa near_field cells flipping 0 ↔ 24 peaks across decoh — the sharpest digital-style gate in the data.

So the bare structural mapping `Collatz(n) = (parity-test, then either /2 or *3+1)` lines up with what the cell layer does at the cartoon level.

## Three concrete compiler-level ideas, evaluated honestly

### 1. Collatz as a compute primitive (drive schedule = halve-or-triple)
Define `COLLATZ_STEP(state)` that lowers to either a K=2 cell-mode "halve" drive or a K=3 cluster-mode "triple" drive plus a "+1" amplitude injection.
- K=2/K=3 sit on *different scales*, not different phases of one trajectory. To run Collatz as a primitive, you'd alternate scales within one workload. Cluster coupling is un-validated (`COMPILER_INTERFACE.md` § 8) — you cannot emit cluster ops cleanly today.
- The "+1" carry is the killer. Pure linear Maxwell (`physics/amplitude_confound.md`) has no native "add integer constant" operator. A calibrated drive-pulse encoding would have to survive K-arity mixing without dispersion. Engineering-heavy.
- State encoding: Collatz acts on integers; GWC reads 200-bin × N-vertex spectral-spatial fingerprints (or compressed 7-vectors per `physics/seven_expressions_basis.md`). There's no clean way to put "n=27" on the substrate.

Verdict: interesting but not load-bearing. Worth one experiment, not architecture commitment.

### 2. Collatz as a branch / dispatcher (parity check via decoherence sharp-gate)
Use the Test-JJ-confirmed decoh sharp-gate (octa near_field, fA=1125 MHz, decoh flips 0 ↔ 24 peaks; `tests/test_jj_comprehensive_2026-05-13.md` § 6) as a parity-driven dispatch: low-decoh = "even path"; high-decoh = "odd path." Compiler emits this as a control-flow primitive.
- The 0 ↔ rich sharp gate is real (35 cells demonstrate it).
- "Parity of what?" is load-bearing. The decoh gate flips on the drive program (fA, fB, decoh), not on the fingerprint state being read. To make this a parity-of-state branch, an upstream readout cell's fingerprint would have to feed back into the next cell's decoh — a closed-loop drive schedule. Current ISA (`PROGRAMMING_SURFACE.md`) is open-loop indexing only.
- Once you add closed-loop, this becomes a generic conditional, not specifically Collatz.

Verdict: the dispatcher is more useful than the Collatz workload. Worth a closed-loop ISA extension with Collatz as the smoke-test program. **This is a real architectural ask.**

### 3. Collatz cycle as a benchmark — does the hardware "want" to run 3n+1?
Run a Collatz trajectory (long sequence of {/2, *3+1} pulses driven externally) and measure substrate lock to trajectory characteristics.
- Test JJ already pulled 10,228 pairwise peak-frequency ratios across 418 configs. Factor-3 was the *least* common Fibonacci-relevant ratio (0.69% global, 0.00% in prism_7fold). The substrate does not preferentially produce /2 or *3 ratios.
- Honest read: hardware prefers Chebyshev and Fibonacci ratios; {2,3}-as-numerical-operator is a structural analogy, not a frequency lock.

Verdict: benchmark is fine to run, expect null.

## What the existing JJ data already says

From `tests/test_jj_comprehensive_2026-05-13.md` § 3 (global, 10,228 ratios):

| ratio | global | prism_7fold |
|---|---:|---:|
| 2·cos(π/7) = 1.247 | 4.98% | 9.27% |
| √2 | 3.18% | 5.85% |
| 1.5 (Fib 3/2) | 3.11% | 4.57% |
| 1.707 (4D step) | 1.92% | — |
| φ = 1.618 | 1.91% | 3.30% |
| factor-3 (×3) | 0.69% | 0.00% |
| 2 (octave, ÷2) | 1.63% | 0.40% |

The two ratios Collatz uses (÷2 and ×3) are at the **bottom** of the table. `project_factor3_concentrator_hypothesis.md` was explicitly downgraded 2026-05-13 with this data: factor-3 is shape-conditional, not universal. The {3} mechanism in GWC is geometric concentration via triangular faces, not numerical tripling. **This data point decides the question — the substrate has no hidden Collatz rhythm waiting to be exploited.**

## ISA-level: does Collatz suggest a new programming-surface axis or compiler intrinsic?

The current 8-axis surface (`PROGRAMMING_SURFACE.md`, with primitive_dim added 2026-05-11) — `(shape, primitive_dim, f, decoh, dim_context, drive_phase, drive_mode, scale)` — does not need a new axis to support Collatz directly.

The one architectural ask genuinely surfaced is **closed-loop drive scheduling** (idea 2): a control-flow extension. The current ISA is straight-line indexing (`COMPILER_INTERFACE.md` § 10: "indexing, not continuous optimization"). For a dispatcher you'd need:
- A `CONDITIONAL_DRIVE(readout_cell, low_op, high_op)` primitive selecting the next-tick drive based on the previous-tick fingerprint.
- A defined "branch bit" projection from the fingerprint — entropy threshold on the 7-vector (`physics/seven_expressions_basis.md`) is the obvious candidate.

This extension is useful far beyond Collatz; cluster-coupling control flow and reservoir-with-readout architectures need the same thing.

## Honest assessment

Most of the Collatz/GWC alignment is structural analogy on the digits "2" and "3" rather than a measurable hardware preference. The JJ data gives a direct empirical answer to "does the substrate prefer ÷2 and ×3 ratios?" — and the answer is **no**, those ratios are at the bottom of the prevalence table. The K=2 cell / K=3 cluster recurrence is a *scale-mixing recurrence*, not a numerical ÷2/×3 operator — different mathematical object, same digits.

**No-cost-no-gain verdict on the Collatz-specific question:** there is no compute primitive here worth chasing as a primitive. The substrate does not have a Collatz rhythm. This is {2,3} pattern-match pareidolia that does not survive contact with the frequency-ratio data.

**One verdict worth keeping for the compiler:** the closed-loop / conditional drive extension that idea 2 surfaces. Belongs on the compiler ADR queue framed as "conditional drive scheduling, with Collatz as one smoke-test workload" — not as "Collatz support."

## Open questions

1. If a closed-loop ISA extension lands, what's the right fingerprint projection for the branch bit? Entropy threshold on the 7-vector is the obvious candidate.
2. Has any prior FDTD trajectory-following data shown collapse to a stable cycle under iterated drives? That's the relevant data, not Collatz analogy.
3. Which number-theoretic recurrences *do* match ratios in the JJ table (2·cos(π/7) Chebyshev iterations, Fibonacci-pair recurrences)? If the substrate has a natural rhythm, it lives there, not in ÷2/×3.
