# Test M-LIN — Linear Mixer Baseline (Architecture D)

**STATUS: PRE-REGISTRATION DRAFT — SAVED, NOT QUEUED. HELD 2026-05-22.**
Saved as a faithful capture of the Architecture-D mixer design decision. NOT to be
run: the mixer/fingerprint paradigm is under review against OAM / bipolar-photon /
color-substrate alternatives (see `external_research/` exploration 2026-05-22).
The Audit Protocol (internal contrarian → Gemini + Grok) applies before any run.

## Purpose

Establish, with pre-registered predictions, **what the Architecture-D icosidodecahedron
mixer actually does with Fibonacci-tuned inputs under the existing linear FDTD engine,
with NO mixing mechanism.** This is the honest floor for the mixer concept — it makes
explicit the mixing physics that `architecture/05_24cell_fibonacci_mixer_architecture.md`
assumed ("the icosidodecahedral mode spectrum does the mixing") but never specified.
It is the pre-registered baseline that Test M-GATE is measured against.

## Relation to Architecture D

This is the mixing-physics pre-registration underneath D-2 (single node → mixer) and
D-5 (multi-band activation). D-2/D-5 assumed the mixer "mixes"; M-LIN pins down that,
in a linear engine, the mixer **superposes** — it does not frequency-convert.

## Hypothesis

**H0 (expected):** A linear cavity does not mix frequencies. With N Fibonacci-tuned
linear inputs, the *field* spectrum everywhere in the mixer contains only the input
frequencies (and their individual drive harmonics). New spectral content (combination
tones f_i ± f_j) appears ONLY in a square-law / power readout, as a detection
cross-term — not in the field. The mixer's compute content is a *spatial* recombination
(a fingerprint), not a spectral one.

## Preconditions

1. A multi-port mixer geometry builder — the icosidodecahedron cavity with N coupled
   input cells. Generalizes `build_multi_chamber_cluster` (see `ENGINE_LOCATION.md`);
   here the chambers are 1 mixer + N small input cells, `walls=[]`, near-field ports.
2. Engine: existing **linear** `tpu_resim_engine_v2.py`. No engine change.

## Geometry

- **Mixer:** icosidodecahedron cavity (30 vertices, 10 three-fold axes), per
  Architecture D §"Central mixer".
- **Input cells:** 3 identical small cells = one +Fib K=2 track (3-node Fibonacci comb).
  Each couples near-field into one mixer vertex of a single three-fold axis ring.
  (Minimal arm — not the full 30-node activation. The baseline question is the mixing
  physics, which 3 inputs suffice to settle.)

## Drive

- F-2 pulsed injection (`injection_pulsed_ft`) per cell, `decoh = 0.1`.
- Three cells at three consecutive Fibonacci-derivative frequencies of the K=2 track —
  e.g. f₀ = 1.125 GHz, f₁ = 1.125·φ, f₂ = 1.125·φ² (exact values locked at producer
  build from the cell eigenfrequencies; ratios are the pre-registered quantity).
- Long run ≥ 20,000 steps (FFT bins ≪ inter-mode spacing).

## Readout

- **Phase-preserving field** (`field_component_at` / `field_vector_at`) — required;
  the squared-magnitude probe has the known DC artifact.
- **Power** (|E|²) — computed separately, explicitly, to expose square-law cross-terms.
- Probes: all 30 mixer vertices + interior face-center probes.
- Complex FFT (Hann-windowed) of every trace.

## Baselines / null

- Three solo runs (each cell alone driven at its own frequency).
- The linear-superposition prediction: the 3-input field at every probe = the exact
  sum of the three solo fields, to FDTD numerical precision (~1e-6 relative).

## Pre-registered predictions

- **P1 (field = inputs only).** The phase-preserving field spectrum at every mixer
  probe contains ONLY f₀, f₁, f₂ and their individual pulsed-drive harmonics — no
  combination tone f_i ± f_j above the numerical + windowing-artifact floor.
  *Falsifier:* a clean f_i ± f_j peak in the FIELD spectrum → the engine is not linear
  (bug) — halt and audit the engine.
- **P2 (power shows combination tones).** The |E|² / power readout DOES contain
  f_i ± f_j (and 2f_i, DC) — the square-law cross-terms of the superposition.
  *Falsifier:* combination tones absent in the power readout → probe/readout bug.
- **P3 (joint spatial fingerprint).** The pattern across the 30 mixer vertices depends
  jointly on all three inputs: distinct input triples yield distinct fingerprints
  (pairwise cosine distance > 0.1 across a small input-triple sweep). The mixer is not
  a passive splitter. *Falsifier:* fingerprints indistinguishable across input triples
  → the mixer adds no compute content; Architecture D's mixer claim weakens.
- **P4 (superposition exactness).** The 3-input field equals the sum of the three solo
  fields to ≤ 1e-5 relative at every probe. *Falsifier:* residual above 1e-5 → either
  a nonlinearity (engine bug) or a geometry/coupling error.

## What each outcome means

- All predictions hold → the linear mixer is a *spatial* combiner with no field-level
  frequency mixing. Confirms that genuine combined tones REQUIRE a mixing mechanism →
  Test M-GATE is the necessary follow-up.
- P1 or P4 fails → engine integrity problem; nothing else interpretable until fixed.
- P3 fails → the icosidodecahedron mixer is not earning its place in Architecture D.

## Cost

3-input run + 3 solo baselines + a small input-triple sweep (~6 triples) ≈ 12 runs at
20k steps, 128³. Splittable across BOX-1 / BOX-2. ~1–2 days on the pool.
