# Test M-GATE — Gated Fibonacci Parametric Mixing (Architecture D)

**STATUS: PRE-REGISTRATION DRAFT — SAVED, NOT QUEUED. HELD 2026-05-22.**
Saved as a faithful capture of the Architecture-D mixer design decision (mechanism =
parametric gating, gate frequency = Fibonacci, both locked by the project owner
2026-05-22). NOT to be run: the mixer/fingerprint paradigm is under review against
OAM / bipolar-photon / color-substrate alternatives. The Audit Protocol (internal
contrarian → Gemini + Grok) applies before any run.

## Purpose

Test whether **parametric gating of the cell→mixer coupling at a Fibonacci frequency**
produces genuine field-level combination tones — the "combined tones" Architecture D
is meant to compute with — and whether those tones are **Fibonacci-closed**.

Rationale: Test M-LIN establishes that a linear mixer only superposes — no field-level
mixing without a mechanism. Frequency mixing requires either a material nonlinearity
or a time-varying parameter. A periodically-gated coupling is a linear-time-varying
(LTV) system, and LTV systems frequency-convert: a signal at f_s acquires sidebands at
f_s ± n·f_gate. The gate IS the mixing mechanism. Mechanism choice (c) parametric
gating + Fibonacci gate frequency were locked by the owner 2026-05-22.

## The deep hypothesis

If the input tones are Fibonacci-derivative frequencies and the gate is itself a
Fibonacci frequency, then the combination tones f_i ± f_gate (and chamber-mediated
f_i ± f_j) may land **back on the Fibonacci comb**. If so, the mixer is *closed under
the recurrence* — a Fibonacci-comb input produces a Fibonacci-comb output. That
closure would be the genuine compute claim, and it connects to the cipher
embedded-Fibonacci identity F₂ₖ = Fₖ·Lₖ (Fibonacci is compositionally closed).

## Preconditions

1. The multi-port mixer geometry of Test M-LIN.
2. **ENGINE EXTENSION — new work.** A time-varying coupling coefficient: the
   cell→mixer coupling aperture/strength modulated in time, g(t) = g₀·gate(f_gate·t).
   This is a parametric (LTV) extension of `tpu_resim_engine_v2.py` — a time-dependent
   coefficient in the update loop. Smaller than a full χ³ nonlinear term, but it is a
   real engine change and must be validated (parametric-conversion smoke test:
   single input + gate → confirm sidebands at f_s ± f_gate at predicted amplitude).
   It does NOT exist yet; M-GATE cannot run until it lands.

## Geometry & drive

Identical to Test M-LIN: icosidodecahedron mixer + 3 Fibonacci-tuned input cells
(one +Fib K=2 track), F-2 pulsed drive, `decoh = 0.1`, ≥ 20,000 steps.

## Mechanism

The near-field coupling between each input cell and the mixer is **gated** —
modulated at `f_gate`, a Fibonacci/K-nacci-derivative frequency (e.g. a Fibonacci
ratio of the K=2 band; exact value locked at producer build). Primary form: a
sinusoidal modulation of the coupling coefficient; a square-wave (hard on/off) gate
is the secondary arm (richer harmonic content).

## Readout

As Test M-LIN — phase-preserving field + power, all 30 mixer vertices + interior
probes, complex FFT.

## Baselines / null

- **Test M-LIN is the primary null.** Combination tones absent in the M-LIN field
  spectrum, present here = the gate did it.
- **Non-Fibonacci-gate control:** repeat with `f_gate` set to a deliberately
  non-Fibonacci value. Tests whether Fibonacci closure (P2) requires a Fibonacci gate.
- Gate-off control (g(t) = g₀ constant) must reproduce M-LIN exactly.

## Pre-registered predictions

- **P1 (field-level sidebands appear).** With the gate on, the phase-preserving FIELD
  spectrum at mixer probes contains sideband tones at f_i ± f_gate (and ± n·f_gate for
  the square-wave arm) — combination tones ABSENT from the M-LIN baseline.
  *Falsifier:* no new field-spectrum content vs M-LIN → the gate did not
  frequency-convert; the parametric mechanism failed.
- **P2 (Fibonacci closure — the decisive prediction).** The combination tones land on
  the Fibonacci/K-nacci comb: each f_i ± f_gate is within a pre-registered tolerance
  (locked at producer build, target ≤ 1%) of a Fibonacci-derivative frequency.
  *Falsifier:* combination tones land off-comb → the mixer is a generic frequency
  converter, not a K-closed compute element. The non-Fibonacci-gate control must
  show NO closure for P2 to count.
- **P3 (chamber-mediated cross-cell mixing).** f_i ± f_j combination tones appear in
  the FIELD spectrum (not only the power readout as in M-LIN) — the gate lets tones
  from different cells mix through the modulated coupling. *Falsifier:* f_i ± f_j
  remain power-only → no genuine inter-cell mixing, only per-cell sidebanding.
- **P4 (bipolar sign structure).** Repeating one cell as an anti-Fib (π-phase) input
  yields combination-tone amplitudes showing the constructive/destructive sign
  opposition Architecture D's Fib/anti-Fib structure predicts. *Falsifier:* no
  amplitude difference between Fib and anti-Fib inputs → the sign channel is inert.

## What each outcome means

- P1 + P2 + P3 hold → the gated mixer produces genuine, Fibonacci-closed combined
  tones — a real compute primitive. Promote toward Architecture D D-5.
- P1 holds, P2 fails → the gate mixes but the output is not K-structured; the mixer
  is a frequency converter, not a recurrence engine. Reframe.
- P1 fails → the parametric mechanism does not work as designed; revisit the
  mechanism (material nonlinearity, or square-law readout as the v1 answer).

## Cost

Gated run + non-Fibonacci-gate control + gate-off control + anti-Fib arm ≈ 8–10 runs
at 20k steps, plus the M-LIN baseline. Splittable across BOX-1 / BOX-2. ~2–3 days on
the pool, AFTER the parametric-engine extension lands and passes its smoke test.
