# Frequency Scaling — Why f is Not One Knob

> Scaling drive frequency f changes five things simultaneously. The compiler cannot treat f as an independent axis without acknowledging the compound effect. The dimensional heatmaps already show the multi-axis variation — this file makes it explicit.

## The five things that change when you scale f

1. **Period.** T = 1/f. At decoh = 0.3, pulse and rest intervals scale linearly. 1.5 GHz → 1.72 GHz: T shrinks 14.7%.

2. **Cavity intrinsic decay time τ.** τ ≈ Q / (2πf). Q itself scales as 1/√f for surface-limited losses (skin depth ∝ √f). So τ ∝ 1/f^(3/2). At 1.5 → 1.72 GHz: τ shrinks 22.6%.

3. **Ratio of rest interval to decay time** (`t_rest / τ`). At fixed decoh, this ratio scales as f^(1/2). Higher f → more decoherence completes per rest interval in relative terms. So **decoh = 0.3 at 1.5 GHz is NOT the same operation as decoh = 0.3 at 1.72 GHz.**

4. **Which mode subset of the cavity excites.** The cavity has a discrete eigenmode spectrum. Drive at 1.5 GHz lights up modes near 1.5 GHz. Drive at 1.72 GHz lights up a different subset. **These are completely different fingerprints**, not perturbations.

5. **Amplitude–energy coupling.** For same E-field amplitude, energy delivered per pulse scales differently with f depending on what's held constant (see `amplitude_confound.md`). FDTD's α·u² quadratic nonlinearity means output ~A⁴, so the convention matters.

## What this means in practice

The user's intuition is right: "changing the frequency to 1.72 GHz means that the decoherence rate is also adjusted ... you ultimately open up new configurations and new unique fingerprints with more complexity."

The mechanism behind that intuition:
- New mode subset of the cavity excites (factor #4)
- Effective decoherence per cycle changes (factor #3)
- Energy delivered per pulse changes (factor #5)

Each of these contributes to the new fingerprint. The dimensional heatmaps showing variation across frequency sweep are showing the compound effect — not just "different f → different output amplitude."

## Why this is an unlock, not just an axis

Each drive frequency is effectively a different **instruction set** running on the same cavity hardware. Staging up frequency multiplies the fingerprint vocabulary because every new (shape, f) pair is a new family of mode subsets, each with its own effective decoherence depth and amplitude coupling.

Concretely: a cavity with 81 intrinsic modes (bicone per Test Q) drives different subsets of those 81 at different f values. The accessible fingerprint dictionary per cell scales roughly as `81 × N_f` where N_f is the number of distinct operating frequencies the compiler uses.

## The Fibonacci-ratio drive hypothesis

A natural set of discrete operating frequencies: the Fibonacci ratios.

```
f_0 × 1.500  ({2,3} bias)
f_0 × 1.618  ({3,5} bias = φ)
f_0 × 1.707  ({5,8} bias = 4D)
f_0 × 1.751  ({8,13} bias = 5D)
f_0 × 1.799  ({13,21} bias = 6D)
```

If the hypothesis in `fibonacci_bands.md` holds, drive at Fibonacci-ratio frequencies biases which `dim_context` band's modes light up. The compiler then has a clean discrete `band` parameter.

User context (2026-05-11): the 1.72 GHz operating frequency was arbitrary, but using Fibonacci ratios as a deliberate starting set is on the table. **One never knows what insights fall out** — captured in `unrelated_insights/` as a parking lot for surprises.

## Pending tests

- **Sweep f across Fibonacci ratios on a multi-band-capable cell** (e.g., 120-cell or composite shape). Measure which mode subset and eigenvalue ratio class dominates at each. Confirms or falsifies the band-bias hypothesis.
- **Hold `t_rest / τ` constant across f instead of `decoh`** when comparing f-scaled fingerprints. Isolates frequency-selection from decoherence-depth.
- **Measure cavity Q as a function of f** for the validated primitives (bicone, octahedron). Confirms the 1/√f scaling assumption or surfaces deviations.

## Note on what "constant" means when scaling f

Pinning down the convention (see `amplitude_confound.md`):
- Constant amplitude (E-field) → energy-per-pulse grows with f (because pulse time shrinks; need to integrate Poynting flux)
- Constant energy-per-pulse → amplitude shrinks with √f
- Constant peak power → amplitude constant, energy-per-pulse shrinks with 1/f

These produce qualitatively different fingerprints. Per `feedback_measurable_signal_use_it.md`, they may all become separate operations rather than one being chosen.
