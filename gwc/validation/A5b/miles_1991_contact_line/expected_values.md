# A5b — Miles 1991, analytical Γ_contact closed form

## Citation

Miles, J. W. (1991). *The capillary boundary layer for standing waves.*
*Journal of Fluid Mechanics* **222**, 197–205.

- **DOI:** [10.1017/S0022112091001052](https://doi.org/10.1017/S0022112091001052)
- **Open access:** NO. JFM-paywalled.

## Phase-2 citation correction (A5b research note §0)

The Phase-1 A5b spec mis-cites this paper as "Proc. R. Soc. Lond. A 432,
671." That's a different Miles paper. **The damping/capillary-boundary-
layer Miles paper this upgrade builds on is J. Fluid Mech. 222, 197–205.**
This correction is carried in the A5b research note's frontmatter and is
the citation of record for A5b.

## Transcription status

**`pending`** for the ℱ-table (the per-mode dimensionless form-factor at
ζₙ values). What IS established from the A5b research note + Phase-1 spec:

- Master formula (Miles 1991 eq. 2.7):
  `ω² = ωₙ²·[1 + (ℓ_c/a)·ℱ(ζₙ; c/ωₙℓ_c)]`
- Per-mode damping (M2):
  `Γ_contact,n = ½·ωₙ·(ℓ_c/a)·Im[ℱ(ζₙ; c/ωₙℓ_c)]`
- The ζₙ ≡ dimensionless wavenumber for mode n in a cylinder;
  c ≡ complex contact-line mobility (Hocking's Λ rescaled).

## Setup (matched to Henderson-Miles 1994 cylinder for cross-validation)

| Quantity | Value | Source |
|---|---|---|
| Cylinder radius R | 2.77 cm | Henderson-Miles 1994 geometry |
| Fluid depth h | 3.80 cm | Henderson-Miles 1994 |
| Fluid | clean water | |
| ρ | 998 kg/m³ | tabulated |
| σ | 72.8 mN/m | tabulated |
| ν | 1.0 × 10⁻⁶ m²/s | tabulated |
| Contact angle | irrelevant for brimful (sharp edge absorbs angle) | Henderson-Miles config |
| θ_c clamp | n/a; brimful + pinned regime |

## Pass criterion (Phase-1 spec)

Simulator's per-mode Γ_contact(k_n, ωₙ, θ_c=0) for the lowest 5 cylinder
modes (m, n) ∈ {(1,1), (2,1), (0,1), (3,1), (1,2)} must reproduce Miles
1991 ℱ-table values within **~10 %**.

## Honesty caveats

- **The ℱ-table itself is not transcribed.** The A5b research note §4.1
  flags: "Phase-3 implementation MUST obtain the printed paper (JFM 222,
  197–205) and transcribe ℱ(ζₙ) for n = 1…5 into a docstring-table
  inside `meniscus.py`. That table IS the Phase-3 validation gate, and
  the gate cannot be self-tested without it."
- Without the ℱ-table, this anchor case marks PENDING_TRANSCRIPTION.
- The substrate (`meniscus.py` + `gamma_contact_per_mode`) may already
  exist (per task #24 marked completed); but until the ℱ-table is in
  the docstring + this YAML's `expected` block, the validation is
  blocked.

## Pre-registered tolerance

≤ 10 % per mode (n = 1..5), pending ℱ-table transcription.
