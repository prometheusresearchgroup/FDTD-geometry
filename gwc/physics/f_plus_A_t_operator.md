# The f+A|t Operator Framework

> The f+A|t framework comes from cipher v11/v12 work (`time_ledger_theory/`). It is the operator the cavity physically sees in real-time drive. Amplitude A is an explicit degree of freedom, not implicit in f.

## The two states

Per cipher v12 cooling integral work (`project_v12_cooling_integral.md`):

| State | What it represents | Where it appears |
|---|---|---|
| **f+A|t** | formation state. Hot, amplitude present, under pressure. | What the cavity sees during pulse drive. What cipher v11 reads. |
| **f|t** | equilibrium state. Cold, amplitude drained. | What crystallography measures (the cooled material). What cipher v12 targets. |

The **delta** between f+A|t and f|t is the cooling path: phase stability, annealing, thermal expansion, eigenvalue-channel drainage.

## What this means for GWC compute

The cavity is driven continuously through the f+A|t state. Amplitude is dynamically present during operation. The fingerprint is read DURING the f+A|t state, not the cooled equilibrium f|t state. The cipher's f|t target (cold crystal) is not the compute operating point.

Three operator components, all measurable, all distinct:

- **f (frequency)** — selects which mode subset of the cavity excites. Scaling f changes period, decay time, mode subset, energy-per-pulse coupling, and `dim_context` bias.
- **A (amplitude)** — selects how energetically the mode subset rings. Quadratic FDTD nonlinearity means output scales as ~A⁴, so A is not a benign multiplier (see `amplitude_confound.md`).
- **|t (rest interval)** — selects how much decoherence accumulates between pulses. At the same duty cycle, rest interval shrinks with f.

## Why amplitude is operator-level, not "just power"

A naive view treats amplitude as a scalar multiplier on the output (linear regime). The GWC FDTD engine has `α·u²` quadratic nonlinearity baked in. So:

- **Linear regime (low A):** fingerprint shape independent of A; A is just a gain knob.
- **Nonlinear regime (operating A):** fingerprint shape depends on A. Different A values produce qualitatively different fingerprints, like decoh does. So A becomes a programming axis.

Whether GWC operates in linear or nonlinear regime is a design choice. Currently the sims operate in a regime where the amplitude⁴ output scaling matters (per `gotcha`). That puts A in the program surface.

## How |t (rest) scales with f

The rest interval at fixed duty cycle decoh is:

```
t_rest = (1 - decoh) / f
```

Cavity intrinsic mode decay time τ ≈ Q / (2π f). Q itself scales as 1/√f for surface-limited losses (skin depth grows with √f). So:

```
τ ∝ 1 / f^(3/2)
t_rest ∝ 1 / f
```

Ratio:
```
t_rest / τ ∝ f^(1/2)
```

**So as f goes up, the rest interval is LONGER relative to the decay time.** At higher f, more decoherence completes per rest interval (in relative terms). At 1.5 GHz → 1.72 GHz (14.7% f increase), `t_rest / τ` grows by ~7%.

This means the EFFECTIVE decoherence per cycle changes with f at fixed nominal decoh value. Decoh = 0.3 at 1.5 GHz is NOT the same operation as decoh = 0.3 at 1.72 GHz.

## How this changes the compiler's view

The compiler cannot treat `(f, decoh)` as independent axes. Two valid framings:

1. **Effective decoherence** `r_eff = (t_rest / τ)` becomes the program-surface axis instead of `decoh`. The compiler holds r_eff constant when sweeping f. This isolates "decoherence depth per cycle" from "frequency selection."

2. **Pinned f-decoh pairs.** Drive only at a small set of Fibonacci-ratio frequencies (1.5, 1.618, 1.707, 1.751, 1.799 GHz) × a small set of decoh values, treating each as a distinct operation. The compiler chooses among ~5 × ~5 = 25 (f, decoh) operations per shape.

Option 1 is more general; Option 2 is more tractable. Per `feedback_measurable_signal_use_it.md`, BOTH should be characterized; the compiler can choose which view to use per workload.

## Source

- `project_v12_cooling_integral.md` (cipher v11/v12 distinction)
- `project_session_20260404_marathon.md` (Hume-Rothery rules expressed through f+A|t)
- `time_ledger_theory/tlt notes/theory/theory.txt` (foundational f|t definition)
- TLT-001 foundation pathway test (pulse-rest-pulse-rest mechanism)
