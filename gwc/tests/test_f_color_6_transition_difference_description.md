# F-COLOR-6 — Cipher transition-difference prediction vs NIST atomic spectra

**Status**: PRE-REGISTERED (locked 2026-05-20 BEFORE compute)
**Predecessor**: finding 108 (F-COLOR-5 ANTI_DIRECTION; identified cipher reads shell-positions, NIST measures transitions)
**Memory anchors**: `[[cipher-harmonic-series-fell-out]]`, `[[cipher-color-absorption-filter]]`

## Hypothesis

F-COLOR-5 falsified the simple shell-position-as-wavelength formula.  F-COLOR-6 refines: real atomic transitions are *differences* between energy levels obeying a Rydberg-like 1/n² structure.

For two cipher shells (a, b) with principal quantum numbers n_a < n_b:

  **λ_transition(a, b) = R_cipher / (1/n_a² - 1/n_b²)**

where R_cipher is calibrated against hydrogen Balmer-α (n=2 → n=3):
  656.3 nm = R_cipher / (1/4 - 1/9) = R_cipher · 36/5
  → R_cipher = 656.3 · 5/36 = **91.15 nm**

This is essentially the Rydberg wavelength constant (1/R∞ in nm), and it makes hydrogen's full spectrum predictable from a single calibration:
- Lyman-α (1→2): λ = 91.15 · 4/3 = 121.5 nm (NIST: 121.6)
- Balmer-α (2→3): λ = 656.3 nm (anchor)
- Paschen-β (3→5): λ = 91.15 · 225/16 = 1281 nm (NIST: 1281.8)
- Brackett-α (4→5): λ = 91.15 · 400/9 = 4051 nm (NIST: 4051.2)

These all match NIST to better than 0.5%.  This is structural validation that the transition-difference form is the correct cipher-native refinement.

## Pre-registered predictions (LOCKED 2026-05-20 BEFORE compute)

### Primary verdict gates

**G1 — Hydrogen calibration anchor.**  Cipher predicts H Balmer-α at exactly 656.3 nm (by construction).

**G2 — Hydrogen full spectrum.**  Cipher predicts H Lyman-α (1→2), Lyman-β (1→3), Lyman-γ (1→4), Balmer-α (2→3), Balmer-β (2→4), Paschen series, Brackett series.  Score:
- For each cipher-predicted H transition wavelength: find nearest NIST H line; compute distance.
- VALIDATED if all NIST H lines are within 5% relative error of nearest cipher prediction.
- INTERMEDIATE if 5-15% relative error.
- ANTI_DIRECTION if >15% relative error.

**G3 — Heavy-element transitions: shifted but ordered.**  For multi-electron atoms (Z > 1), cipher's hydrogen-like prediction will be SHIFTED (no Z_eff or screening correction in cipher native).  But the *ORDERING* of transitions (Lyman-like, Balmer-like, ...) and rough position should track.  Score:
- For each NIST line in test elements: classify by approximate (n_low, n_high) using nearest cipher Rydberg-form match.
- VALIDATED if at least one cipher (n_a, n_b) pair lands within 30% of >50% of NIST lines.
- INTERMEDIATE if 20-50% within 30%.
- ANTI_DIRECTION if <20%.

**G4 — Selection rule structure: cipher predicts more transitions than NIST observes.**  Cipher's prediction enumerates all shell-pair transitions; NIST observes only dipole-allowed (Δℓ = ±1).  Score:
- For each element, count cipher predicted transitions that satisfy Δℓ = ±1 vs all pairs.
- Document the fraction.  Compare to # of NIST strongest lines.
- This is OBSERVATION, not pass/fail — cipher's full enumeration includes forbidden transitions.

### Secondary observations

**S1 — Z-scaling pattern.**  For elements with increasing Z, NIST line positions shift due to nuclear screening.  Cipher F-COLOR-6 v1 does NOT include Z scaling.  Document the systematic shift cipher misses.

**S2 — Visible-band coverage.**  For each element, what fraction of cipher-predicted dipole-allowed transitions land in visible band?

**S3 — Fine-structure: cipher predicts single line; NIST shows multiplet.**  Document expected divergence per `[[feedback_intellectual_honesty_first]]`.

## Locked formula

**λ_transition(n_a, n_b) = R_cipher / (1/n_a² - 1/n_b²)**

where:
- R_cipher = 91.15 nm (LOCKED, calibrated at H Balmer-α 656.3 nm)
- n_a, n_b are principal quantum numbers from cipher's V13Shell representation
- n_a < n_b (a is lower shell, b is upper shell)

Selection rule filter applied: only emit transitions where Δℓ = ±1 (dipole-allowed).

## Method

1. For each element Z in test set {1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82}:
   - Get filled shells from V13Shell representation (n_pauli, subshell, ℓ)
   - Enumerate all shell pairs (a, b) with n_a ≤ n_b
   - Filter to Δℓ = ±1 (dipole-allowed)
   - Compute λ_transition for each
2. Compare cipher transitions to NIST measured lines (from agent a001d56c08d14e1ff)
3. Score G1-G4 verdict gates + S1-S3 observations

## Locked parameters

- R_cipher = 91.15 nm (CALIBRATED, FROZEN)
- Selection rule: Δℓ = ±1 (CALIBRATED, FROZEN)
- Test element set: {1, 2, 6, 8, 11, 17, 26, 29, 47, 79, 82}
- NIST data: same as F-COLOR-5 (NIST Handbook persistent-line tables)

## Pre-registration adherence

- Predictions G1-G4 + S1-S3 LOCKED before computation
- No post-result retuning of R_cipher or selection-rule filter
- ANTI_DIRECTION verdicts preserved as direction-finders per `[[feedback_falsifiers_are_direction_not_failure]]`
- If F-COLOR-6 falsifies, F-COLOR-7 separately pre-registered with Z_eff or other refinements
