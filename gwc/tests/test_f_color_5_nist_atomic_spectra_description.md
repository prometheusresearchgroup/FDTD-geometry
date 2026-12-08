# F-COLOR-5 — Cipher full-spectrum prediction vs NIST Atomic Spectra Database

**Status**: PRE-REGISTERED (locked 2026-05-20 BEFORE compute)
**Companion to**: finding 107 (cipher color arc F-COLOR-1 → F-COLOR-4)
**Memory anchors**: `[[cipher-harmonic-series-fell-out]]`, `[[bipolar-color-reading]]`, `[[cipher-color-absorption-filter]]`

## Hypothesis

Cipher's full-spectrum prediction (F-COLOR-4 formula) for each element's atomic line positions matches measured NIST Atomic Spectra Database lines within a tolerance derived from cipher's calibration uncertainty.

Specifically:

**λ_peak(θ, shell_n) = base_λ · shell_n · (1 + α · cos(θ)) / (1 + α)**

where:
- shell_n = LINEAR aufbau index (1-based) of the electron's shell
- (θ, φ) = cipher's native angular position of the electron-peak on the unit sphere
- base_λ = calibration anchor at H Balmer-α 656.3 nm
- α = angular modulation depth (locked at 0.5 in F-COLOR-4 v1)

For each element Z, F-COLOR-4 generates a set of predicted line positions {λ_pred,i}.  NIST ASD provides a set of measured line positions {λ_NIST,j} for the same element.

## Pre-registered predictions (LOCKED 2026-05-20 BEFORE compute)

### Primary verdict gates

**G1 — Visible-band match for hydrogen.** Cipher predicts H's single visible-band line at exactly base_λ = 656.3 nm.  NIST H Balmer series includes Hα at 656.3 nm.  Cipher should match to <0.1 nm.  This is the CALIBRATION ANCHOR, not an independent test.

**G2 — Within-tolerance match for elements Z ∈ {2, 6, 8, 11, 17, 26, 29}.** For these 7 elements, score:
- For each cipher predicted line in visible band (380-780 nm): find nearest NIST line; record distance.
- VALIDATED if median distance < 20 nm AND ≥40% of cipher lines have nearest NIST line within 10 nm
- INTERMEDIATE if median 20-50 nm OR 20-40% lines within 10 nm
- ANTI_DIRECTION if median > 50 nm

**G3 — Full-spectrum coverage check.** Cipher predicts large fractions of heavy-element peaks in IR (per finding 107).  Score:
- For Z ∈ {47, 79, 82}: fraction of cipher lines in MWIR (3-8 μm) should be >50%
- Confirms F-COLOR-4 "heavy elements outside visible" finding

**G4 — Harmonic-series-spacing test.** Cipher predicts shell-to-shell wavelength ratios of 2:1, 3:2, 4:3, 5:4 (harmonic series).  Score:
- For each element with ≥3 visible lines: compute ratios of consecutive line wavelengths
- Median ratio should approach 1.5 (3:2) for low-order shells; closer to 1.0 for higher-order
- VALIDATED if cipher's predicted ratios match NIST's observed line-spacing ratios within ±0.15

### Secondary observations to record

**S1 — Wavelength absolute accuracy.** Mean signed offset (cipher minus NIST) over all matched pairs.  Documents calibration bias.

**S2 — Line-count comparison.** Cipher predicts # lines per element = electron count (Z).  NIST has more lines per element (typically 10-1000× more due to fine structure, hyperfine, forbidden transitions cipher doesn't natively express).  Record ratio.

**S3 — UV-vs-visible-vs-IR distribution.** Document how cipher's predicted spectrum splits across bands per element.  Validates F-COLOR-4 finding that heavy elements are MWIR-dominant.

**S4 — Within-shell α-sensitivity.** Note whether changing α from 0.5 to 0.3 or 0.7 improves NIST match.  Document optimal α as informational only — do NOT retune α in this test (locked).

## What cipher is NOT expected to predict

Per `[[feedback_intellectual_honesty_first]]` and `[[feedback_falsifiers_are_direction_not_failure]]`, document expected failure modes:

- **Fine-structure splitting**: NIST lines often appear as doublets/multiplets from spin-orbit coupling.  Cipher's simple angular modulation doesn't capture this.  Expected: cipher line is a single peak; NIST shows multiple closely-spaced peaks (~0.01-1 nm apart).
- **Hyperfine structure**: nuclear-spin-coupling-induced splitting.  Not in cipher's prediction.
- **Selection rules**: NIST lines are TRANSITIONS between energy levels obeying ΔL=±1, etc.  Cipher's lines are POSITIONS where peaks sit.  Direct equivalence may be only approximate.
- **Forbidden transitions**: weakly-observed lines that violate dipole selection rules.  Not in cipher.
- **Bound-state lines vs continuum**: NIST also reports series limits, continuum thresholds.  Cipher doesn't natively predict these.

These are all expected divergences.  Per `[[feedback_falsifiers_are_direction_not_failure]]`, document them as direction-finders for cipher v13+, not as failures.

## Data sources

**Cipher prediction**: `scripts/cipher_color_full_spectrum_predictor.py` (F-COLOR-4 v1)
- Parameters LOCKED: base_λ = 656.3 nm, α = 0.5
- Shell list per element: from `_v13_common.py::load_element_v13(Z).shells`
- Vertex positions per shell: from `canonical_pts(occupancy)` (cipher's native unit-sphere representation)

**NIST data**: NIST Atomic Spectra Database
- URL: https://physics.nist.gov/asd
- Slug: `[ref:nist-asd-2025]`
- For each element Z ∈ {1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82}: retrieve observed-line catalog
- Filter: strongest measured lines (highest relative intensity); top ~20-50 lines per element
- Extracted fields: λ_air or λ_vac (nm), relative intensity, lower/upper level configurations

**Note on access**: NIST ASD has both web interface and API access.  For this test, pulling via WebFetch / lit-research-agent is acceptable; large-scale extraction would benefit from the official NIST API.  Data extraction is itself part of F-COLOR-5 setup and should be documented in finding write-up.

## Method

1. For each element Z in the test set:
   - Compute cipher's predicted line list using F-COLOR-4 formula
   - Retrieve NIST's measured line list (top strongest lines in UV-visible-IR)
   - For each cipher line: find nearest NIST line; record (λ_cipher, λ_NIST, |Δλ|)
   - Compute median |Δλ|, % cipher lines within 10 nm, fraction matched
2. Aggregate across elements:
   - Per-element scoring against G2 (visible-band match), G3 (MWIR coverage), G4 (harmonic-spacing)
3. Document expected-divergence cases (fine-structure, hyperfine, selection-rule effects) explicitly per `[[feedback_intellectual_honesty_first]]`.

## Output specification

- `analyses/f_color_5_nist_comparison/`
  - `per_element_match_table.csv`: Z, sym, n_cipher_lines, n_NIST_lines, median_dist_nm, frac_within_10nm, frac_visible_cipher, frac_visible_NIST
  - `cipher_vs_nist_plot_Z<NNN>_<sym>.png`: visualization per element showing cipher lines (gold) and NIST lines (red) overlaid on log-scale wavelength axis
  - `verdict_summary.txt`: G1-G4 verdicts + secondary observations
  - `methodology_notes.md`: data extraction details, edge cases, calibration notes

## Reproducibility

- Locked parameters: base_λ = 656.3 nm, α = 0.5 (per F-COLOR-4 v1)
- Locked element test set: {1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82}
- NIST retrieval method: WebFetch from official NIST ASD (or lit-search-agent-mediated retrieval if WebFetch denied)
- Date locked: 2026-05-20
- Producer script: `scripts/f_color_5_nist_comparison.py` (TO BE WRITTEN; pre-reg blocks coding until this doc lands)

## Pre-registration commitment per `[Test Description First]`

Predictions G1-G4 + secondary observations S1-S4 are LOCKED before computation.  Post-result tuning of α or shell_index function is NOT permitted under this pre-reg.  If results show ANTI_DIRECTION, that becomes a direction-finder per `[[feedback_falsifiers_are_direction_not_failure]]` and informs F-COLOR-6 (which would be SEPARATELY pre-registered with refined hypotheses).
