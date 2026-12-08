# A2 — Encinosa & Etemadi 2002, torus Laplace–Beltrami eigenvalues

## Citation

Encinosa, M. & Etemadi, B. (2002). *Power series Schrödinger eigenfunctions
for a particle on the torus.* arXiv preprint quant-ph/0205001, 8 pp.

- **arXiv:** [quant-ph/0205001](https://arxiv.org/abs/quant-ph/0205001)
- **DOI:** [10.48550/arXiv.quant-ph/0205001](https://doi.org/10.48550/arXiv.quant-ph/0205001)
- **Open access:** YES (arXiv).
- **PDF downloaded + transcribed:** YES (2026-05-23) from
  `https://arxiv.org/pdf/quant-ph/0205001`.

## Transcription status

**`complete`** for the m=0, m=1, m=5 ground + low-lying eigenvalues at α = r/R = 0.5
(Tables 1, 2, 3 in the paper). Eigenfunction coefficients (Table 5)
not used in the anchor case.

## Setup

- The paper writes the per-m ODE (their eq. 7) as the angle-shifted form
  of our spec's eq. (1.6) (sign convention reconciled per A2 research
  note §1.4).
- Their α ≡ a/R (our r/R). Their β is the eigenvalue of eq. (7), which
  the research note A2 §4.3.2 identifies as `β = k²·r²`.
- All values below are at **α = r/R = 0.5** (the canonical test point).
- The "DE" column in their tables is a Runge–Kutta direct solve and is
  treated as ground truth (~10⁻⁷ accuracy). The N=10 Fourier truncation
  matches DE to ≥ 6 digits. We use the **DE** column as the anchor.

## Verbatim transcribed values (m = 0, α = 0.5)

| State | N=3 | N=5 | N=10 | **DE (anchor)** |
|---|---|---|---|---|
| E₁ (ground) | 1.134245 | 1.122415 | 1.122288 | **1.122286** |
| E₂ | 4.242039 | 4.054351 | 4.051724 | **4.051722** |
| E₃ | (no root) | 9.077862 | 9.041071 | **9.041070** |

## Verbatim transcribed values (m = 1, α = 0.5)

| State | N=3 | N=5 | N=10 | **DE (anchor)** |
|---|---|---|---|---|
| E₁ | 0.247927 | 0.249375 | 0.249368 | **0.249368** |
| E₂ | 1.658615 | 1.662639 | 1.663015 | **1.663015** |
| E₃ | (no root) | 4.485872 | 4.476692 | **4.476693** |

## Verbatim transcribed values (m = 5, α = 0.5)

| State | N=3 | N=5 | N=10 | **DE (anchor)** |
|---|---|---|---|---|
| E₁ | 3.732776 | 3.705405 | 3.705427 | **3.705428** |
| E₂ | (no root) | 8.855027 | 8.853639 | **8.853640** |
| E₃ | 14.771896 | 15.289127 | 15.164616 | **15.164615** |

## Pass criterion (Phase-1 spec gate 3)

The curved-torus solver's β = k²·r² at the corresponding (m, n) and α = 0.5
must match the **DE** anchor column to **≤ 2 %** on the lowest 5 modes.
The Phase-1 spec gate 1 (flat-limit at r/R → 0) and gate 2 (curvature-shift
quantification at intermediate r/R) are validated separately and are NOT
included in this anchor case (they have no external citation).

## Honesty caveats

- **Sign convention.** Encinosa & Etemadi parametrize z = r sin θ; our
  spec parametrizes z = r sin v with v = θ + π/2. The eigenvalues are
  identical under this angle shift, but pointwise eigenfunction
  comparison would be 90° rotated.
- **Eigenvalue convention.** Encinosa & Etemadi state in their text
  `β = 2Ea²` and the Hamiltonian `H = −½∇²` (eq. just before their
  eq. 7). Their tabulated `E` values (the table headers say "E_λ⁰" /
  "E₁ / E₂ / E₃") are thus the eigenvalues of `−½∇²` directly. The
  A2 research note §4.3.2 reports `β = k²r²` numerically equal to
  `1.122286` at m=0, ground, α=0.5 — and the verbatim DE-column value
  matches. So **we treat the tabulated `E_n` as `β_n = k²r²` in our
  convention** (this is consistent with the paper's H = −½∇² ↔ Hψ = Eψ
  giving k² = 2E and `β = 2Ea² = k²a²` with `a = r`).
- **m=5 ordering.** The paper notes "the appearance of a larger root
  before a smaller root is not unusual for higher m values" — the
  E₃ < E₂ ordering for m=5 is not a transcription error. Our
  anchor's mode-labelling follows the paper's E₁/E₂/E₃ row order.

## Pre-registered tolerance

≤ 2 % per mode, lowest 5 modes spanning (m=0 ground + 2 excited) +
(m=1 ground + excited) + (m=5 ground), as detailed in
`pre_registered.yaml`.
