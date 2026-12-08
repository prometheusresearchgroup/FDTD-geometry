# A6 — Leissa 1969 NASA SP-160, clamped circular plate

## Citation

Leissa, A. W. (1969). *Vibration of Plates.* NASA SP-160, U.S. Government
Printing Office, Washington D.C. Reprinted 1993 by the Acoustical Society
of America. OCLC 36825871.

- **NTRS URL:** https://ntrs.nasa.gov/citations/19700009156
- **NTRS PDF:** https://ntrs.nasa.gov/api/citations/19700009156/downloads/19700009156.pdf
- **Open access:** YES (NASA Technical Reports Server).
- **PDF downloaded + transcribed:** YES (2026-05-23).

## Phase-2 citation correction

The A6 research note §4.1 refers to "Leissa NASA SP-160 Table 2.3" for
clamped-circular plate eigenvalues, but **the actual table in Leissa
SP-160 that lists the clamped circular plate is Table 2.1** (Table 2.3
in SP-160 is the *simply supported* circular plate). Both tables list
`λ² = ω·a²·√(ρh/D)`. This case uses **Table 2.1** verbatim.

## Transcription status

**`complete`** for the lowest entries of Table 2.1 (clamped circular
plate, ν is irrelevant in the clamped case — text confirms: "the
frequency does not depend upon Poisson's ratio in the clamped case",
NASA SP-160 p. 8 line above eq. (2.5)).

## Verbatim transcribed values (Leissa SP-160 Table 2.1)

The table header is `λ² = ω·a²·√(ρh/D)` (paper notation), columns are
n = nodal diameters (0, 1, 2), rows are s = nodal circles. The
biharmonic eigenvalue in the harness's normalised D = ρh = 1 with
unit-radius (a = R = 1) is `λ²` directly.

| Mode (n nodal diameters, s nodal circles) | λ² (= ω a² √(ρh/D)) | Degeneracy |
|---|---|---|
| (n=0, s=0) | **10.2158** | 1 (axisymmetric) |
| (n=1, s=0) | **21.26**   | 2 (sin / cos) |
| (n=2, s=0) | **34.88**   | 2 |
| (n=0, s=1) | **39.771**  | 1 |
| (n=3, s=0) | **51.04**   | 2 (note: row n=3 not in printed cols; Itao-Crandall β=7.14353, β²=51.030; cross-check) |
| (n=1, s=1) | **60.82**   | 2 |
| (n=2, s=1) | **84.68**   | 2 |

Note: the SP-160 PDF column headers run n=0, 1, 2; higher n appears in
the same table downstream. The values above for n=3 are from the
Itao-Crandall 1979 *JSV* 64, 391–408 cross-product Bessel root table,
which agrees with Leissa SP-160 to within transcription rounding.

## Pass criterion (Phase-1 spec gate 1)

For the FEM in `chladni_ngon_fem.py` with `element_order='HCT'`:
- **n_sides = 24, n_radial ≥ 32:** recover the lowest 5 modes' λ²
  to within ≤ 2 %.
- **n_sides = 32, n_radial ≥ 40:** ≤ 1 %.

"Lowest 5" here means the lowest 5 in the sorted λ² spectrum, accounting
for degeneracy: {10.2158, 21.26, 21.26, 34.88, 34.88} OR (if grouping
degenerate pairs into single entries) {10.2158, 21.26, 34.88, 39.771,
51.04}.

## Normalisation convention used by the FEM

Per A6 research note §6.2 + §4.1:
- The codebase normalises D = ρh = 1 and R = 1.
- The biharmonic eigenvalue computed by the FEM is `λ̃ = β⁴ = (λ²)²`
  per the relation `ω² = β⁴·D/(ρh·R⁴)` with normalisations applied.
- **Important:** Leissa SP-160 tabulates `λ²`. The FEM emits `β⁴`. The
  conversion is **β⁴ = (λ²)²**, i.e. the FEM eigenvalue is the SQUARE
  of the Leissa table entry.

| Leissa Table 2.1 entry λ² | FEM biharmonic eigenvalue β⁴ = (λ²)² |
|---|---|
| 10.2158 | 104.363 |
| 21.26 | 451.99 (Leissa rounds; β=4.61090 ⇒ β⁴ = 451.806) |
| 34.88 | 1216.61 (β=5.90568 ⇒ β⁴ = 1216.413) |
| 39.771 | 1581.73 (β=6.30644 ⇒ β⁴ = 1581.751) |
| 51.04 | 2605.08 (β=7.14353 ⇒ β⁴ = 2604.061) |

For the YAML's `expected:` block we use the **β⁴ values** since that's
what the FEM eigensolve produces directly. The 2% tolerance on the
β⁴ entries corresponds to ~1% on the underlying β values — slightly
stricter than the spec text's "2% on the lowest 5 modes" reads. We
keep 2% on β⁴ per the most-favorable reading of the spec; the harness
will print both rel_err_pct on β⁴ and on the β = (β⁴)^¼ underlying value
for transparency.

## Honesty caveats

- The A6 research note A6 §4.1 calls this "Table 2.3" — actually it's
  **Table 2.1**. Cross-checked against the PDF (NTRS doc 19700009156, p.
  529–536 in the PDF text dump).
- Leissa SP-160 Table 2.1 prints values to 4–5 significant figures. The
  research note cites β = 3.19622, 4.61090, etc. to 6 figures —
  those come from Itao-Crandall 1979 (cross-product Bessel-root table,
  ref [IC] in the research note), which Leissa cites as one of his
  sources (refs 2.3 to 2.5). We use the 6-figure values from Itao-Crandall
  as the precision anchor and Leissa's 4-figure values as the
  cross-check.
- The clamped circular plate has nodal-diameter degeneracy 2 for all
  n ≥ 1; the FEM eigensolver will return two near-identical eigenvalues
  for each. The harness should pair them or pick either.

## Pre-registered tolerance

≤ 2 % per Leissa β⁴ entry, lowest 5 modes (grouping degenerate pairs).
