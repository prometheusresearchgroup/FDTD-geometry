# Amplitude in GWC — Linear Engine, Nonlinear-Hardware Hypothesis

> The α·u² nonlinearity gotcha from REG does NOT apply to the current GWC FDTD engine. The GWC engine is linear Maxwell, so amplitude is a benign gain knob in simulation. Whether real hardware exhibits nonlinear cavity behavior is a separate physical question that hasn't been measured.

## The REG confound, where it came from, why it does not transfer

REG's FDTD engine included `α·u²` quadratic nonlinearity. With that term:
- Drive amplitude A → field amplitude in cavity ∝ A
- Squared term in nonlinearity → response ∝ A²
- Combined intensity readout → ~A⁴ scaling at the output

Sourced 2026-05-11 to `/root/rhetroiluso/project_prometheus/research_data_raw/resonant_energy_generator/lattice_sim/results/experimental_results_log.txt` lines 341–344.

## The GWC engine is linear

Verified 2026-05-11: `/root/tpu_resim_2026_05_09/tpu_resim_engine.py` implements the standard linear FDTD Yee scheme:

- Magnetic field update: curl-E only, coefficient `dt / (MU_0 * dx)`, no nonlinear term.
- Electric field update: `Ca * E + Cb * curl-H` with linear Ca, Cb coefficients incorporating conductivity loss. No `E²`, no `u²`, no nonlinear coupling.

Grep for `alpha`, `nonlinear`, `u**2`, `u*u`, `α` against the engine returns NOTHING. The engine is fully linear in field amplitudes.

**Implication:** under the current GWC F-2 sims, A is a benign gain knob. Fingerprint SHAPE is invariant under A scaling. Only amplitude RATIOS between modes matter, and those are set by drive structure and cavity geometry, not by absolute A.

## What this means for the program surface

Per `feedback_measurable_signal_use_it.md`: a parameter goes on the program surface if it carries signal. Under linear Maxwell, A does not carry independent signal — sweeping A produces fingerprints that are just scaled copies. So **A does not belong on the GWC simulation program surface as an independent operator axis.**

The f+A|t framework remains useful at the cipher / material-design level (where formation states are amplitude-dependent thermal/pressure regimes). But at the cell-layer sim level, GWC reduces to f|t plus geometry plus drive structure.

This is a meaningful tightening of the program surface:
```
operation = (shape, f, decoh, dim_context, drive_phase, drive_mode, scale)
```
instead of the earlier 8-parameter form including A.

## When amplitude WOULD re-enter the program surface

Three conditions could put A back as an independent axis:

1. **Nonlinear FDTD extension.** If we extend the engine to include real cavity nonlinearities (Kerr effect, breakdown, mode mixing at high field), A becomes operator-level for sims that use the extended engine.

2. **Real-hardware nonlinear regime.** When the bench prototype is built, if it operates at field strengths where the cavity material exhibits measurable nonlinearity (which it will at sufficient power), A becomes a real hardware axis. The compiler needs to know the linear/nonlinear boundary.

3. **Cipher-level amplitude (formation state) becomes load-bearing.** The cipher v11 vs v12 distinction is exactly this: v11 reads formation states (f+A|t, amplitude-present), v12 reads equilibrium states (f|t, amplitude-drained). If GWC compute operates during transient formation states rather than steady-state equilibrium, A becomes a real operator.

## What to record for now

- A is a gain knob in GWC F-2 sims. Sweep A only to verify linearity assumption; do not treat A as a programming axis.
- A is a hypothesis for the hardware program surface. Test at bench prototype stage.
- The REG α·u² → A⁴ confound does NOT propagate into GWC F-2 results. Any earlier conversation that treated it as a live GWC concern is now corrected.

## Source on the confound

**Sourced 2026-05-11.** Origin: `/root/rhetroiluso/project_prometheus/research_data_raw/resonant_energy_generator/lattice_sim/results/experimental_results_log.txt`, lines 341–344, from Hetzner session 2026-03-15.

Exact wording: "The FDTD engine has a quadratic nonlinearity (α·u²), so output scales as ~amplitude⁴, not amplitude². Part of the 41.9× is NONLINEAR AMPLITUDE SCALING, not pure timing advantage."

**Important caveat:** the source is the Resonant Energy Generator (REG) sim, not the active GWC F-2 sims. The confound originates from REG's FDTD engine. Whether the current GWC engine (`tpu_resim_2026_05_09/tpu_resim_engine.py`) carries the same α·u² nonlinearity needs explicit verification against the engine source code. **TODO: open the GWC engine, confirm whether it has the quadratic nonlinearity term.** If yes, the confound applies to all GWC cell-layer measurements. If no, the confound is REG-specific and the gotcha does not transfer.

The original observation: rotation drive at duty=0.10 showed 41.9× advantage over unison in REG sims. Audit found part of this was the A⁴ scaling, not phase timing. Honest reading per the log: "rotation is genuinely better, but the magnitude depends on the nonlinearity strength." Recommended remediation: peak-amplitude-matched comparison.

## Convention choices on the table

| Convention | What's held constant | What scales | Where it's useful |
|---|---|---|---|
| **Constant amplitude (A)** | E-field amplitude | energy-per-pulse grows with f (integrate Poynting over pulse time) | Compares fingerprint shape at fixed drive strength |
| **Constant energy-per-pulse** | Total energy injected per pulse | A ∝ 1/√f at fixed pulse time fraction | Compares fingerprint at fixed energy budget |
| **Constant peak power** | Time-averaged power during pulse | A constant; energy-per-pulse ∝ 1/f | Compares fingerprint at fixed thermal load |

## Per `feedback_measurable_signal_use_it.md`: don't pick one, characterize all three

The user's principle on 2026-05-11:

> "It doesn't have to be an either or situation either. If there isn't a clear 'this is the must go direction', why not include them as various readings or levels of internal compute? The key here is, if we can measure it, if it holds a signal we can utilize, predict, etc, then we should be using it."

So the working assumption is:

- Each convention produces a measurably distinct fingerprint family.
- The compiler can specify which convention an operation uses.
- The cell's program surface includes a `amplitude_convention` parameter.

This stops being true only if a directed sim shows that two conventions are degenerate (produce identical fingerprints) or that one carries no usable signal. Neither has been demonstrated.

## Rotation-vs-unison part of the confound

The gotcha context flagged: "Part of rotation effect may be from amplitude not rotation."

The hypothesis is that rotation drive (phase-rotated coherent sources) delivers higher peak amplitude at constructive interference points than unison drive (in-phase coherent sources). If output scales as ~A⁴, the apparent "rotation advantage" could be partially or wholly an amplitude effect, not a phase effect.

**Path to disentangling:**
1. Normalize peak A across rotation and unison drives (hold constant peak field at the most-constructive vertex).
2. Re-measure fingerprint distinguishability under both modes.
3. If rotation still wins after normalization → real phase effect, drive_mode is a real axis.
4. If the wins collapse → drive_mode is degenerate after A normalization, and we should report it as an amplitude phenomenon.

This test should run when the rotation gotcha is sourced and confirmed.

## Open work

- **Locate the rotation/unison gotcha source** (search bots in progress as of 2026-05-11).
- **Run the A-normalization test** for rotation vs unison once source is found.
- **Sweep A at fixed f, decoh, shape** and measure fingerprint shape change. Confirms or refines the A⁴ scaling and tells us where the linear-vs-nonlinear regime boundary is.
- **Sweep f at three amplitude conventions** (constant A, constant energy, constant power) on a fixed shape. Measures whether the three conventions are degenerate or genuinely distinct.
