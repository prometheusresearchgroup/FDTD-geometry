# F-COLOR-7 — Cipher UNFILTERED transition prediction vs all 118 elements + pattern analysis

**Status**: PRE-REGISTERED (locked 2026-05-20 BEFORE compute)
**Predecessor**: finding 109 (F-COLOR-6 VALIDATED on dipole subset with methodology caveat)
**Memory anchors**: `[[nist-vs-cipher-methodology-gap]]`, `[[cipher-harmonic-series-fell-out]]`

## Hypothesis

F-COLOR-6 validated cipher's Rydberg-like transition-difference formula against NIST dipole-allowed lines for 11 elements (62.6% mean within 30%).  F-COLOR-7 scales up:
1. Drop the Δℓ = ±1 dipole filter — predict cipher's FULL native transition set
2. Cover all 118 elements in the atomic library
3. Analyze patterns in alignment and mismatch (per user direction 2026-05-20: "let's see what aligns, what doesn't, and what the data is indicating")

## Locked formula (per pre-reg, no post-hoc tuning)

**λ_transition(n_a, n_b) = R_cipher / (1/n_a² − 1/n_b²)**

- R_cipher = 91.15 nm (locked from F-COLOR-6 H Balmer-α calibration)
- All shell pairs (a, b) with n_a < n_b enumerated (no Δℓ filter)
- Cipher predicts transitions even between same-ℓ shells and same-shell sub-transitions

## Pre-registered predictions

### Primary verdict gates

**G1 — Per-element NIST match rate distribution.**  For each of the 11 elements with NIST data (from F-COLOR-6), compute fraction of NIST lines within 30% of nearest cipher transition.
- Distribution across elements: VALIDATED if median ≥ 60% and IQR contained within [50%, 80%]
- Heavy-element trend: VALIDATED if Z > 50 elements maintain ≥ 50% within 30%
- Light-element trend: VALIDATED if Z < 20 elements maintain ≥ 70% within 30%

**G2 — Cipher's UNFILTERED prediction increases coverage.**  Unfiltered cipher prediction should match MORE NIST lines than the Δℓ=±1 filtered version.  Specifically:
- Per-element: unfiltered fraction-matched-within-30% ≥ dipole-filtered fraction
- Document the increase, document where unfiltered catches lines dipole missed

**G3 — Period-pattern analysis.**  Group elements by periodic table position.  Look for cipher's match-rate clustering by:
- Period (1-7)
- Block (s, p, d, f)
- Group (1-18)
- Magic numbers (2, 10, 18, 36, 54, 86 for noble-gas filled shells)

Pre-registered prediction: cipher's success will be HIGHER for "closed-shell" elements (noble gases, IIA divalent, transition-metal d^5 / d^10) where cipher's clean polyhedral geometry maps naturally.  Cipher's success will be LOWER for elements with partial shells where electron-electron screening is strongest.

**G4 — Lanthanide/actinide pattern.**  Per `[[cipher-4d-24cell-extension]]`, lanthanides and actinides may sit in cipher's 4D regime.  Pre-registered prediction:
- 4f-shell-filling elements (Z = 57-71, lanthanides) and 5f-shell-filling (Z = 89-103, actinides) will show DISTINCT pattern of cipher-vs-NIST agreement compared to non-4D-regime elements
- Specifically: lanthanide/actinide match rate either significantly HIGHER (cipher's 4D structure captures their unique spectroscopy) or significantly LOWER (cipher's 3D-projection prediction misses 4D structure)

### Secondary observations

**S1 — Where cipher predicts more than NIST observes**: log all cipher transitions that have NO close NIST counterpart.  These are candidates for OAM-coupled / M1 / E2 / forbidden transitions.  Per `[[nist-vs-cipher-methodology-gap]]`, these are the cipher's OAM-relevant predictions.

**S2 — Where NIST observes lines cipher predicts NONE near**: log all NIST lines that have no close cipher transition.  These are cipher's structural gaps and direction-finders for v13+.

**S3 — Element-Z trend in match rate**: scatter plot of cipher-match-fraction vs Z.  Look for monotonic trend, cliffs at magic numbers, or other systematic structure.

**S4 — Visible-band-specific pattern**: same analysis restricted to 380-780 nm visible band.  Documents cipher's reach in the human-perceived band.

## Method

1. For each element Z in {1, ..., 118}:
   - Get filled shells from V13Shell representation
   - Enumerate all (a, b) shell pairs with n_a < n_b
   - NO selection rule filter
   - Compute λ_transition for each via Rydberg-like formula
2. For each element with available NIST data, score cipher vs NIST (per G1-G4)
3. Aggregate across periodic table (S1-S4)
4. Document patterns

## Data sources

- **Cipher predictions**: `scripts/f_color_6_transition_difference.py::predict_transitions(Z, dipole_only=False)` — already implemented, just unset the filter
- **NIST data for 11 elements (from finding 109)**: NIST Handbook tables retrieved by agent a001d56c08d14e1ff
- **NIST data for additional elements**: spawn additional lit-search agent for 30-50 more elements to expand coverage where data is accessible
- **For non-NIST-available elements**: cipher predictions stand alone; document the predictions as "unverified but cipher-native" candidates

## Pre-reg locks

- R_cipher = 91.15 nm (FROZEN)
- No selection rule filter (FROZEN, no Δℓ filtering)
- Element coverage: all 118 (FROZEN)
- Test metric: fraction of NIST lines within 30% of nearest cipher transition (FROZEN)
- Date locked: 2026-05-20

## Pre-registration adherence

Per `[Test Description First]`, predictions G1-G4 + secondary observations S1-S4 are LOCKED before computation.  Post-result tuning of R_cipher, selection-rule filter, or scoring metric NOT permitted.  ANTI_DIRECTION verdicts preserved as direction-finders per `[[feedback_falsifiers_are_direction_not_failure]]`.

## Output specification

- `analyses/f_color_7_unfiltered_full_pt/`
  - `per_element_match_table.csv`: Z, sym, period, block, n_cipher_transitions, n_NIST_lines, frac_within_30pct, frac_within_15pct, frac_within_5pct, dipole_only_frac, unfiltered_frac
  - `pattern_analysis.txt`: G1-G4 verdicts + S1-S4 observations
  - `match_rate_vs_Z.png`: scatter plot of cipher-NIST match rate vs Z (per S3)
  - `per_period_block_heatmap.png`: 2D heatmap of match rate across (period, block)
  - `cipher_only_predictions.csv`: cipher predictions with no NIST counterpart (S1)
  - `nist_only_lines.csv`: NIST lines with no cipher counterpart (S2)
- All renders to dark theme per project visual library
