# A4 — Westra, Binks & van de Water 2003, monochromatic Faraday-wave threshold

## Citation

Westra, M.-T., Binks, D. J. & van de Water, W. (2003). *Patterns of
Faraday waves.* *Journal of Fluid Mechanics* **496**, 1–32.

- **DOI:** [10.1017/S0022112003005895](https://doi.org/10.1017/S0022112003005895)
- **Open-access mirror:** academia.edu hosts a full-text version that the
  A4 research note successfully extracted parameters from.

## Transcription status

**`complete`** for the experimental parameters extracted from the
academia.edu mirror (per A4 research note §3.2):

| Quantity | Value | Source |
|---|---|---|
| Driving-frequency range | 25–42.5 Hz | §4.3 |
| Specific frequencies tested | 25, 27, 29, 30, 35, 40, 45, 50, 64 Hz | figure captions |
| Fluid | water | §3.2 |
| Kinematic viscosity ν | **(3.63 ± 0.03) × 10⁻⁶ m²/s** at experimental T | §3.2 |
| Container diameter | **440 mm** | §2.4 |
| Depth range | 2–20 mm; primary at h = 20 mm | §2.4 |
| Onset acceleration range (vs f) | **~1–8 m/s²** depending on f and h | Fig. 9 |
| Subharmonic-wave scaling | P₁ ∝ ε^{1/2} | Fig. 17 |
| Harmonic-wave scaling | P ∝ ε | Fig. 20 |

**Pattern-transition map (Fig. 13 + Table 1):**

| f range | Pattern |
|---|---|
| Low (~25 Hz) | square |
| Mid (~35 Hz) | hexagonal |
| Higher (~50 Hz) | 8-fold |
| Highest (~64 Hz) | 12-fold quasipattern |

(Specific transition frequencies are in Table 1 — pending precise
transcription, but the qualitative sequence is confirmed.)

## Pass criterion (revised per A4 research note §3.2)

- Onset acceleration `a_c(f)` at h = 20 mm matched to **~10 %** at three
  representative frequencies: **25 Hz, 35 Hz, 50 Hz**.
- Pattern transition sequence recovered: **square → hex → higher symmetry**
  as f increases (Fig. 13 qualitative).

## Correction to Phase-1 spec (per A4 research note §3.2)

The Phase-1 A4 spec mis-attributed the two-frequency 12-fold
quasipattern experiment to Westra. **Westra is monochromatic.** The
two-frequency 12-fold experiment is Edwards-Fauve 1994 (a separate
case). Westra observes 12-fold under monochromatic high-frequency drive
in a large-aspect container, but the validation anchor is the **onset
threshold curve** of Fig. 9 + the **pattern-transition map** of Fig. 13.

## Honesty caveats

- The exact a_c values at 25/35/50 Hz at h=20 mm are **read from Fig. 9**
  (a graph, not a table). Per the A4 research note, Fig. 9 shows
  a_c ≈ **1–8 m/s²** across the f range — the per-frequency values are
  approximate digitisations from the figure.
- Per A4 research note §9.2 + §4.2, the full 440 mm container is
  impractical at full resolution; the simulator runs on a 100 mm
  reduced-aspect periodic patch. The reduction must be declared in
  manifest's `simplifications_declared`.
- Westra's results are aspect-ratio-asymptotic, so the periodic-patch
  surrogate captures the same threshold + pattern physics.

## Approximate digitised Fig. 9 values (h = 20 mm)

These are **READ FROM A FIGURE** (Westra Fig. 9) — they are anchor
targets but carry digitisation uncertainty of ~10 %. **The Phase-3
implementor should digitise more carefully or open the original.**

| f (Hz) | a_c (m/s²) (digitised, h=20 mm) |
|---|---|
| 25 | ~1.5 (digitised, ±10%) |
| 35 | ~3.5 (digitised, ±10%) |
| 50 | ~6.5 (digitised, ±10%) |

Pass tolerance is 10 % per Phase-1 spec, which is comparable to the
digitisation uncertainty — pass declarations should report this
explicitly.

## Pre-registered tolerance

≤ 10 % per onset-acceleration entry; categorical pattern-transition
sequence.
