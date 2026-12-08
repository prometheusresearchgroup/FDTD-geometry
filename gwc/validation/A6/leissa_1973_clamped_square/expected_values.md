# A6 — Leissa 1969 NASA SP-160 Table 4.22 / Leissa 1973, clamped square plate (C-C-C-C)

## Citation

- **Primary:** Leissa, A. W. (1969). *Vibration of Plates.* NASA SP-160,
  U.S. Government Printing Office.
  NTRS: https://ntrs.nasa.gov/citations/19700009156 — Table 4.22
  (clamped-clamped-clamped-clamped square plate, first 6 sets of
  frequency parameters from Tomotika ref. 4.30 + Young ref. 4.47).
- **Secondary:** Leissa, A. W. (1973). *The Free Vibration of Rectangular
  Plates.* *J. Sound Vib.* **31**, 257–293.
  DOI: [10.1016/S0022-460X(73)80371-2](https://doi.org/10.1016/S0022-460X(73)80371-2)
  — independent cross-confirmation.

## Phase-2 framing correction

The A6 research note §4.2 refers to "Leissa Table 4.5 (clamped square
plate, CCCC)." **SP-160 Table 4.5 is actually SS-C-SS-C** (simply
supported on two opposite edges, clamped on the other two — the M_x = 0
boundary differs from the C-C-C-C edge). The true C-C-C-C clamped square
plate appears in **Table 4.22** (§4.3.1 "All Sides Clamped (C-C-C-C)").
This case uses Table 4.22.

## Transcription status

**`complete`** — values transcribed verbatim from the NTRS PDF
(p. 60-61 of the print edition / line ~3361 of the text dump):

| Mode | Pattern | λ ≡ ω·a²·√(ρh/D) (Tomotika row, ref. 4.30) | λ (Young row, ref. 4.47) |
|---|---|---|---|
| 1 | (1,1) single bubble | **35.9866** | 35.99 |
| 2 | (2,1)≡(1,2) (degenerate) | **73.40** | 73.41 |
| 3 | (2,2) | **108.22** | 108.27 |
| 4 | (3,1)≡(1,3) (degenerate) | **132.18** | 131.64 (Young), 132.25 (Iguchi) |
| 5 | (3,2)≡(2,3) (near-degenerate, distinct mode) | n/a in Tomotika col | 132.25 (Young) |
| 6 | (4,1)≡(1,4) | **164.99** | 165.15 |

Cross-checks from same chapter:
- Table 4.25 (Bazley-Fox-Stadter bounds, fourfold-symmetric subset):
  mode 1 = 35.986 (50-term upper bound); mode 4 = 132.21; mode 5 = 220.04.
- Table 4.26 (Aronszajn-Weinstein bounds, four symmetry classes): each
  mode-symmetry-class fundamental falls inside [lower, upper].
- Table 4.27 (Ödman Galerkin): full 36-mode table for m,n=1..6.

## Normalisation convention used by the FEM

The codebase normalises D = ρh = 1 and inscribes the n-gon in the
circumradius R = 1. The square's side length is then `a = R·√2 = √2`
(NOT 2 — Phase-2 research-note §4.2 explicit caveat).

The Leissa parameter `λ = ω·a²·√(ρh/D)` then maps to the FEM biharmonic
eigenvalue `λ_FEM` via

```
λ_FEM = β⁴ = ω² · ρh / D
λ     = ω · a² · √(ρh/D)
⇒ λ_FEM = (λ / a²)² · (ρh/D)
        = (λ / a²)²        (when D = ρh = 1)
        = λ² / a⁴
```

With `a = √2`, `a⁴ = 4`, so

```
λ_FEM(R=1, a=√2)  =  λ_Leissa² / 4
```

| Leissa λ (Tomotika) | λ_Leissa² | FEM β⁴ (a⁴ = 4) |
|---|---|---|
| 35.9866 | 1295.04 | **323.76** |
| 73.40 | 5387.56 | **1346.89** |
| 108.22 | 11711.57 | **2927.89** |
| 132.18 | 17471.55 | **4367.89** |
| 164.99 | 27222.70 | **6805.67** |

## Pass criterion (Phase-1 spec gate 2)

For the FEM with `n_sides = 4` (square), `n_radial ≥ 30`, `element_order
= 'HCT'`, recover the lowest 5 distinct modes within **≤ 2 %**.

## Honesty caveats

- The Phase-2 research note §4.2 says "Table 4.5" — corrected to
  **Table 4.22** here (SP-160 Table 4.5 is SS-C-SS-C, not C-C-C-C).
- The Phase-2 note also writes "a = 2R = 2" but then immediately
  corrects to `a = √2` in the caveat block; we use `a = √2` as the
  inscribed-in-R=1-square side length.
- Mode (3,1) and (3,2) are very near-degenerate (Young: 131.581 vs
  132.205); whether the FEM cleanly separates them depends on mesh
  resolution. Phase-3 should report both raw eigenvalues; the harness
  groups them only if they fall within 0.5 %.
- Tomotika's column appears in Leissa Table 4.22 as the primary; we use
  it as the anchor. Young's column is a cross-check.

## Pre-registered tolerance

≤ 2 % per Leissa β⁴ entry (Tomotika column), lowest 5 distinct modes.
