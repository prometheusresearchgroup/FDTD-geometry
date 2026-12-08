# A5b — Cocciaro, Faetti & Nobili 1991, viscous Γ_contact trend

## Citation

Cocciaro, B., Faetti, S. & Nobili, M. (1991). *Capillarity effects on
the surface gravity waves in a cylindrical container: wetting boundary
conditions.* *Journal of Fluid Mechanics* **231**, 325–343.

- **DOI:** [10.1017/S0022112091003415](https://doi.org/10.1017/S0022112091003415)
- **Open access:** NO. JFM-paywalled.

## Transcription status

**`pending`** for the figure values of λ vs amplitude. What IS confirmed
from the abstract / A5b research note §4.3:

- Experiment: horizontally-shaken cylindrical container; fluid wets the
  vertical walls; both free decay and forced response measured;
  optical detection of the meniscus.
- Result: free-decay damping of the fundamental sloshing mode shows
  **nonlinear amplitude dependence** in qualitative agreement with
  Miles 1967 theory.
- A **measured capillary-slope coefficient λ** (= Hocking's Λ, modulo
  rescaling) is extracted; values amplitude-dependent in the nonlinear
  regime.
- Companion paper: Cocciaro, Faetti & Festa 1993 (non-wetting, depinning)
  tabulates the analogous λ.

## Pass criterion (Phase-1 spec)

Simulator reproduces the **trend** of Γ_contact vs contact-line mobility
within **~30 %** — qualitative trend match, not point-by-point, because
the published scatter is wide.

## Honesty caveats

- This is a **trend test**, not a precision per-value test.
- The simulator runs a sweep over Λ ∈ [0.01, 1.0] m/s (per A5b research
  note §5: "Henderson-Miles and Cocciaro report clean-water Λ ≈
  0.05–0.5 m/s") at the fundamental sloshing mode amplitude, and the
  pass criterion is monotonic dependence of Γ_contact on Λ in the
  expected direction.
- Without Cocciaro Fig. 11/12 numerical values, only the qualitative
  trend can be tested. **The harness reports PENDING_TRANSCRIPTION**
  until at least one Γ_contact-vs-amplitude trace is digitised.

## Pre-registered tolerance

≤ 30 % trend match (qualitative monotonic test); per-point pending.
