# F-COLOR-8 — Cross-feature-space meta-study: cipher × toroidal Faraday × NIST × dimensional regime

**Status**: PRE-REGISTERED (locked 2026-05-20 BEFORE compute)
**Predecessors**: findings 109 (F-COLOR-6 VALIDATED on dipole subset), 110 (F-COLOR-7 75% median match, ℓ-degeneracy flagged)
**Memory anchors**: `[[4d-regime-classification-for-color-and-cymatic]]`, `[[cipher-toroidal-signature-catalog-118]]`, `[[nist-vs-cipher-methodology-gap]]`, `[[cipher-4d-24cell-extension]]`

## Hypothesis

Cipher's wavelength-domain predictions (F-COLOR-7) and its substrate-shape predictions (toroidal Faraday signature catalog) are two views of the same C_potential substrate.  If both are correct, their patterns should CO-VARY in interpretable ways across the periodic table.  Specifically:

1. **Cross-axis correlation**: elements where cipher matches NIST poorly should ALSO have distinctive toroidal Faraday signatures (mode density, frequency range) compared to high-match elements.
2. **Dimensional regime split**: 4D-regime elements (lanthanides, actinides, heavy relativistic per `[[4d-regime-classification-for-color-and-cymatic]]`) should show distinct patterns in BOTH cipher-NIST match AND toroidal signature characteristics.
3. **Failure mode clustering**: the F-COLOR-7 worst performers (He, B, Sn, Pb, Bi at <50% match) should cluster by either (a) light multi-electron correlation OR (b) heavy relativistic 4D regime.

## Pre-registered predictions (LOCKED 2026-05-20 BEFORE compute)

### Primary verdict gates

**G1 — Dimensional regime split in cipher-NIST match rate.**
- Hypothesis: 3D regime median match > 4D regime median match (cipher's 3D Rydberg formula misses 4D structure)
- Test: compute median frac_within_30pct for elements classified 3D vs 4D
- VALIDATED if: |Δ_median| > 15 percentage points AND direction matches (3D > 4D)
- ANTI_DIRECTION if: Δ_median < 0 (4D > 3D) — would mean 4D-regime elements MATCH BETTER, contrary to hypothesis
- INTERMEDIATE if: |Δ_median| ≤ 15 pp

**G2 — Cross-axis correlation: cipher-NIST match rate vs toroidal mode density.**
- Hypothesis: elements with higher cipher-NIST match rate have more "regular" toroidal Faraday signatures (lower variance in drive frequencies, more uniform mode distribution by m_v)
- Test: compute Pearson correlation between (frac_within_30pct vs NIST) and (toroidal mode count, drive-frequency variance)
- VALIDATED if: |ρ| > 0.4 for at least one toroidal-feature axis
- INTERMEDIATE if: 0.2 < |ρ| ≤ 0.4
- ANTI_DIRECTION if: |ρ| ≤ 0.2 (no meaningful correlation)

**G3 — Period 4 sweet spot pattern: do toroidal signatures differ at Period 4 specifically?**
- F-COLOR-7 finding 110 showed Period 4 has highest NIST match (94%).  Does toroidal signature show similar Period 4 signature?
- Test: compute median toroidal-feature values per period; compare Period 4 to overall
- VALIDATED if Period 4 toroidal signature is distinct (≥ 1 standard deviation from overall median on at least one feature)
- INTERMEDIATE if marginal distinction
- ANTI_DIRECTION if Period 4 toroidal signature is INDISTINGUISHABLE from overall

**G4 — Lanthanide/actinide test (now with NIST data).**
- With lanthanide NIST data (from agent a4ac3e33ef905f484), test 4D regime hypothesis:
  - 4D regime cipher-NIST match rate: track per-element
- VALIDATED if 4D regime mean match < 60% AND clearly distinct from 3D mean (~75%)
- INTERMEDIATE if 4D regime mean 60-70%
- ANTI_DIRECTION if 4D regime mean > 75% (would mean 4D elements MATCH BETTER under 3D Rydberg cipher — surprising)

### Secondary observations

**S1 — Outlier analysis.**  For each element with cipher-NIST match < 30%, document:
- Z, period, block, regime
- Number of cipher transitions, number of NIST lines
- Notable mismatches in line position
- Likely physical mechanism (relativistic? electron correlation? 4D regime?)

**S2 — Toroidal mode density vs match rate scatter plot.**  Visual showing whether high-match elements cluster at specific mode counts.

**S3 — Period × block × regime heatmap.**  3-way categorical heatmap of match rates.

**S4 — Discovery of unexpected patterns.**  Document any pattern not predicted in G1-G4 that emerges from cross-axis analysis.

## Data sources

- **Cipher F-COLOR-7 predictions** (unfiltered): `scripts/f_color_6_transition_difference.py::predict_transitions(Z, dipole_only=False)`
- **Toroidal Faraday signatures**: `analyses/cipher_element_toroidal_signature/per_element_signatures.json`
- **NIST data**: F-COLOR-5 + F-COLOR-7 extended (39 elements) + agent a4ac3e33ef905f484 (target additional 40 elements, especially lanthanides for G4)
- **Dimensional regime**: `scripts/dimensional_regime.py::element_dimensional_regime(Z)`

## Method

1. For each element Z = 1..118:
   - Compute cipher F-COLOR-7 unfiltered predictions
   - Load toroidal Faraday signature (modes, drive frequencies)
   - Load NIST data if available
   - Compute regime classification
2. For elements with NIST data: compute match rate (frac_within_30pct)
3. Cross-axis analysis:
   - Match rate vs regime (G1, G4)
   - Match rate vs toroidal features (G2)
   - Pattern by (period, block, regime) (G3)
4. Generate visualizations + verdict per G1-G4 + S1-S4

## Locked parameters

- R_cipher = 91.15 nm (frozen from F-COLOR-6)
- Toroidal cell: R_major=8 cm, r_minor=1.5 cm, depth=2 cm (frozen from F-COLOR-7)
- Regime classification: per `scripts/dimensional_regime.py` (frozen at this revision)
- Element coverage: all 118
- NIST scoring tolerance: within 30% relative error (frozen)
- Date locked: 2026-05-20

## Pre-registration adherence

Predictions G1-G4 + S1-S4 LOCKED before computation.  No post-hoc tuning of:
- R_cipher
- Regime classification boundaries
- Toroidal cell dimensions
- NIST tolerance threshold

ANTI_DIRECTION verdicts preserved as direction-finders per `[[feedback_falsifiers_are_direction_not_failure]]`.

## Output specification

- `analyses/f_color_8_meta_study/`
  - `meta_study_table.csv`: per-element, all features + regime + match rates
  - `regime_match_distribution.png`: violin plot of match rates by regime
  - `match_vs_toroidal_features.png`: scatter plots of match rate vs mode count, drive freq variance
  - `period_block_regime_heatmap.png`: 3-way categorical heatmap
  - `outlier_analysis.txt`: G1-G4 verdicts + S1 outlier details
  - `verdict_summary.txt`: full pre-reg gate verdicts
