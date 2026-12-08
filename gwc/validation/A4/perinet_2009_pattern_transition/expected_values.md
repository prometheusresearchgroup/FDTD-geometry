# A4 — Périnet, Juric & Tuckerman 2009, pattern transition + a_c / k_c

## Citation

Périnet, N., Juric, D. & Tuckerman, L. S. (2009). *Numerical simulation of
Faraday waves.* *Journal of Fluid Mechanics* **635**, 1–26.

- **DOI:** [10.1017/S0022112009007551](https://doi.org/10.1017/S0022112009007551)
- **arXiv:** [0901.0464](https://arxiv.org/abs/0901.0464)
- **HAL:** hal-00350605
- **Reproduces:** Kityk et al. 2005 (silicone-oil two-fluid system) for the
  square pattern; Arbell & Fineberg 2002 for the hexagonal pattern.

## Transcription status

**`pending`** for the precise numerical values of `a_c`, `k_c`, and the
fluid-property table (Périnet 2009 Table 1). These are inside the JFM
paywalled PDF and the open-access arXiv mirror did not expose them in a
text-extractable form via WebFetch (per A4 Phase-2 research note §3.1
"HONEST FLAG — DATA-EXTRACTION INCOMPLETE").

**What IS confirmed from the abstract/arXiv listing:**
- Method: full 3D Navier–Stokes, finite-difference projection + front-tracking
  for the interface, two immiscible viscous fluids.
- Comparison: linear Floquet theory of Kumar & Tuckerman 1994 (a_c, k_c at onset).
- Reproduction targets: Kityk 2005 (square pattern), Arbell-Fineberg 2002 (hex pattern).
- Order-of-magnitude bounds: drive ≈ 12 Hz, a_c ≈ 25–30 m/s², k_c ~ 1500 m⁻¹.

## Setup (per A4 Phase-2 research note §3.1)

| Quantity | Value | Status |
|---|---|---|
| Drive frequency f | 12 Hz | `pending_transcription` (order-of-magnitude only) |
| Heavy-fluid density ρ₁ | ~1346 kg/m³ | `pending_transcription` |
| Light-fluid density ρ₂ | ~949 kg/m³ | `pending_transcription` |
| Kinematic viscosity ν₁ | ~1.0 × 10⁻⁵ m²/s | `pending_transcription` |
| Kinematic viscosity ν₂ | ~1.0 × 10⁻⁵ m²/s | `pending_transcription` |
| Surface tension σ | ~3–7 mN/m (interfacial) | `pending_transcription` |
| Critical acceleration `a_c` | ~25–30 m/s² (≈ 2.5–3 g) | `pending_transcription` (exact ≈ 26 m/s² per Kityk reportedly) |
| Critical wavenumber `k_c` | ~1500 m⁻¹ (λ ≈ 4 mm) | `pending_transcription` |

## Pass criterion (Phase-1 spec)

- `a_c` matched to **≤ 5 %** of Périnet 2009's reported value (which
  reproduces Kityk 2005).
- Pattern symmetry: SQUARE recovered at the square-pattern config (Kityk
  parameters); HEXAGONAL at the Arbell-Fineberg two-frequency config.

## Honesty caveats

- This anchor case **cannot run a numerical pass/fail test until** the
  Périnet 2009 Table 1 values are transcribed from the JFM-paywalled PDF.
- The harness will return `PENDING_TRANSCRIPTION` for this case until
  someone with PDF access updates `pre_registered.yaml`'s `expected:`
  block (currently `value: null`).
- A4 Phase-2 research note §9.2: Westra's 440 mm container is impractical
  at full resolution; per A4 Phase-3 plan, the simulator runs on a
  100 mm reduced-aspect periodic patch — that reduction must be
  declared in the run manifest's `simplifications_declared`.

## Pre-registered tolerance

≤ 5 % on `a_c` once transcribed.
Pattern-symmetry is a categorical pass/fail (square / hex).
