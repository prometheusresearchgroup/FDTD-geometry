# A5b — Henderson & Miles 1994, measured total damping

## Citation

Henderson, D. M. & Miles, J. W. (1994). *Surface-wave damping in a
circular cylinder with a fixed contact line.* *Journal of Fluid Mechanics*
**275**, 285–299.

- **DOI:** [10.1017/S0022112094002363](https://doi.org/10.1017/S0022112094002363)
- **Open access:** NO. JFM-paywalled.

## Transcription status

**Geometry + frequency-class results: `complete`** (from abstract).
**Per-mode Table 2 damping values: `pending`** (paywalled PDF).

What IS confirmed from the abstract:

| Quantity | Value | Source |
|---|---|---|
| Cylinder radius R | **2.77 cm** | abstract |
| Fluid depth h | **3.80 cm** | abstract |
| Configuration | **brimful, sharp-edged** | abstract |
| Fluid | clean water | abstract |
| Contact line | **fixed** (pinned at sharp brim) | abstract |
| Frequency-prediction accuracy | **< 0.5 %** for all but fundamental axisymmetric mode | abstract |
| Damping-ratio accuracy (dominant mode, clean) | **~20 %** (Phase-1 spec target) | abstract |
| Damping accuracy at higher modes / contaminated surface | "significantly larger" | abstract |

## Pass criterion (Phase-1 spec)

Simulator's `Γ_total = Γ_bulk + Γ_BL_bottom + Γ_BL_wall(meniscus) +
Γ_contact + Γ_surface` matches Table 2 measured values to **≤ 20 %**
across the lowest 5 modes.

## Approximate per-mode values (PRELIMINARY, from review citations of H-M 1994 — see A5b research note §4.2)

These are **from review-paper citations + abstract**, NOT a verbatim
read of H-M 1994 Table 2. **Carry as preliminary; the harness will set
`transcription_status: pending` until the actual Table 2 is opened.**

| Mode (m, n) | f (Hz, predicted) | Γ_total (1/s, measured) | Notes |
|---|---|---|---|
| (1, 1) | ≈ 6.0 | ≈ 0.30 | Lowest sloshing mode (preliminary) |
| (2, 1) | ≈ 8.4 | ≈ 0.35 | preliminary |
| (0, 1) | ≈ 9.0 | ≈ 0.40 | Axisymmetric — the 20% discrepancy mode (preliminary) |
| (3, 1) | ≈ 10.5 | ≈ 0.45 | preliminary |
| (1, 2) | ≈ 12 | ≈ 0.55 | preliminary |

## Honesty caveats

- The Γ_total ~0.30–0.55 numbers above are **within-an-order-of-
  magnitude approximations** from review citations, NOT direct reads of
  Table 2. Treat as preliminary — they are recorded in the YAML's
  `expected` block as best-effort guesses with explicit `(preliminary)`
  flags, but Phase-3 MUST replace them with verbatim Table 2 values
  before declaring pass.
- Per A5b research note §4.2: "the table above is from review-paper
  citations and abstracts, not from a direct read of H-M 1994 Table 2
  (paywalled PDF)."
- Even with the preliminary numbers, this case can run a "soft" pass/fail
  with a widened tolerance (e.g. ±50 %) as a sanity check; the strict
  20 % gate is gated on transcription.

## Pre-registered tolerance

**Strict: 20 %** per mode (Phase-1 spec target).
**Soft (provisional): 50 %** until Table 2 is transcribed.
The YAML records the strict value; harness will report PENDING_TRANSCRIPTION.
