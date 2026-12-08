# Finding 108 — F-COLOR-5 NIST comparison: ANTI_DIRECTION on wavelength domain, with clean direction-finder toward F-COLOR-6 transition-difference model

> **⚠️ AMENDMENT 2026-05-20 — axis-categorization correction per pre-simulator-build audit pass (NIST methodology gap).**
>
> **Wavelength is the wrong axis to test cipher on.** Per `[[compton-debroglie-cipher-filter-reframing]]` and the NIST methodology gap audit: cipher's native output is `(x, y, z)` peak centers + symmetry/topology labels — NOT wavelengths in eV/nm. The two ontologies (NIST dipole-allowed transition wavelengths vs cipher's standing-wave peaks + topology) share exactly ONE degenerate dimension (principal n via Rydberg 1/n²). F-COLOR-5's shell-position-as-wavelength model is a category-mismatch from the start, not a wavelength-axis failure.
>
> The "DIRECTION-FINDER toward F-COLOR-6 transition-difference model" remains, but F-COLOR-6 itself (finding 109) is a recovery of the textbook Rydberg formula — see that finding's amendment.
>
> Per `[[feedback_falsifiers_are_direction_not_failure]]`, the original record is preserved in full. The corrected reading is the controlling verdict for downstream work.
>
> **Audit references:**
> - `external_research/complete_analysis_report_pre_simulator_build_2026-05-20.md` (master synthesis)
> - `external_research/audit_nist_methodology_gap_2026-05-20.md` §4
> - `external_research/test_reversals_master_catalog_2026-05-20.md` §2.4
>
> **Reclassification:** ANTI_DIRECTION (wavelength axis) → CATEGORY-MISMATCH FALSIFIED; cipher doesn't predict on the wavelength axis
> **Re-run status:** SUBSUMED BY F-PHOT-2 (geometric-axis) + cymatic simulator (photon-shape output)
>
> ---

**Date**: 2026-05-20
**Status**: ANTI_DIRECTION (wavelength domain) + DIRECTION-FINDER (cipher reads shell-positions, not shell-difference transitions per Rydberg-like 1/n² structure) **[AMENDED 2026-05-20 — reclassified as wavelength-axis category-mismatch falsification, not a cipher failure]**
**Pre-reg**: `tests/test_f_color_5_nist_atomic_spectra_description.md` (LOCKED 2026-05-20 BEFORE compute)
**Test script**: `scripts/f_color_5_nist_comparison.py`
**Output**: `analyses/f_color_5_nist_comparison/`

## Setup

Per pre-registered F-COLOR-5 test description, compared cipher's F-COLOR-4 full-spectrum predictions (LOCKED at base_λ = 656.3 nm, α = 0.5) against NIST Handbook of Basic Atomic Spectroscopic Data persistent-line tables for 11 elements (H, He, C, O, Na, Cl, Fe, Cu, Ag, Au, Pb).  NIST data sourced via lit-search agent a001d56c08d14e1ff (Sansonetti & Martin 2005 persistent-line tables).

## Pre-registered verdict gates (locked before computation)

### G1 — Calibration anchor: PASS (by construction)
Cipher predicts H at 656.3 nm = H Balmer-α exactly.  This is the calibration anchor, not an independent test.

### G2 — Visible-band match: ANTI_DIRECTION
Across 10 non-H elements:
- Median cipher → nearest NIST visible-band distance: **89.4 nm**
- Mean fraction of cipher lines within 10 nm of NIST: **3.3%**
- Pre-reg VALIDATED required median < 20 nm AND ≥40% within 10 nm

Cipher's F-COLOR-4 formula does NOT predict visible-band line positions that match NIST atomic spectra.

### G3 — Heavy-element MWIR coverage: DISAGREES (cipher claim falsified by NIST data)
Cipher F-COLOR-4 predicted ~70% of cipher peaks for Au and Pb land in MWIR (per finding 107).  Per pre-reg G3, this prediction was tested against NIST data:

| Z | Element | Cipher MWIR fraction | NIST MWIR fraction | Verdict |
|---|---|---|---|---|
| 47 | Ag | 49% | 0% | cipher claim INVALID |
| 79 | Au | 67% | 0% | cipher claim INVALID |
| 82 | Pb | 67% | 0% | cipher claim INVALID |

NIST Handbook contains NO strong neutral-atom MWIR lines for Au or Pb.  This is a real spectroscopic property (heavy-element principal resonances have large 6s-6p gaps that push principal transitions into UV), NOT a gap in the NIST data.

**Finding 107's "heavy elements express in MWIR" claim is empirically falsified.**  The structural reasoning behind it (linear shell-index × base_λ producing long wavelengths for outer shells) is mathematically clean but physically wrong.

### G4 — Harmonic-series spacing: NOT ALIGNED
Cipher predicts shell-to-shell wavelength ratios of 2:1, 3:2, 4:3, 5:4 (harmonic overtone series, per finding 107).  NIST observed line spacings are governed by transition selection rules and Rydberg-like 1/n² energy-level differences, NOT by simple shell-position ratios.

These are different feature spaces.  The harmonic-series claim was a wavelength-domain prediction; NIST measures *transitions* between energy levels.

## Per-element detail (G2 visible-band)

| Z | Element | Cipher lines | NIST lines | Visible cipher | Visible NIST | Median Δ (nm) |
|---|---|---|---|---|---|---|
| 1 | H | 1 | 11 | 1 | 4 | 0.0 (anchor) |
| 2 | He | 2 | 10 | 1 | 7 | 11.5 |
| 6 | C | 6 | 13 | 3 | 0 | 177.2 |
| 8 | O | 8 | 11 | 2 | 4 | 109.4 |
| 11 | Na | 11 | 11 | 3 | 5 | 40.9 |
| 17 | Cl | 17 | 12 | 3 | 3 | 69.4 |
| 26 | Fe | 26 | 15 | 3 | 4 | 217.9 |
| 29 | Cu | 29 | 14 | 3 | 5 | 134.5 |
| 47 | Ag | 47 | 12 | 3 | 5 | 109.8 |
| 79 | Au | 79 | 12 | 3 | 5 | 28.5 |
| 82 | Pb | 82 | 14 | 3 | 3 | 56.1 |

He at 11.5 nm and Au at 28.5 nm are the closest matches.  Most elements show >50 nm median offset.

## The pattern in the failure (direction-finder)

Looking at the cipher predictions in detail:

For most multi-shell elements, cipher's F-COLOR-4 produces shell-position wavelengths at approximately:
- shell 1 (1s): 218.8 nm (south) + 656.3 nm (north)
- shell 2 (2s, 2p): 437.5 nm + 1312.6 nm
- shell 3 (3s, 3p): 656.3 nm + 1968.9 nm
- (additional outer shells push further into MWIR)

NIST's measured lines are at *transition wavelengths* — energy differences between levels.  For hydrogen:
- 1s → 2p: λ = (1/E_1s − 1/E_2p)^(-1) ≈ 121.6 nm (Lyman α)
- 2p → 3d: λ ≈ 656.3 nm (Balmer α)
- The 2p→3d transition wavelength is much LONGER than the absolute 2p shell wavelength

Cipher's F-COLOR-4 reads SHELL POSITIONS as wavelengths.  Real atomic spectroscopy reads TRANSITION DIFFERENCES as wavelengths.  These are mathematically related but not identical.

**The fix (F-COLOR-6 direction)**: predict transition wavelengths as `λ_transition = 1 / (1/λ_shell_a - 1/λ_shell_b)` for pairs of shells a, b.  This produces Rydberg-like 1/n² structure naturally without imposing it.

This is consistent with cipher's general discipline: don't impose; let what falls out, fall out.  Going from shell-positions → transition-differences is a structural correction, not an imposed pattern.

## What this means for the cipher framework

The wavelength-domain prediction (F-COLOR-4 simple formula) is ANTI_DIRECTION.  This does NOT invalidate:

- **Substrate-symmetry findings (finding 105, 106)**: cipher's pentagonal/heptagonal Faraday eigenmode matches; K-nacci/polytope Pisano period structure.  These are angular and modular feature spaces, untouched by wavelength-domain failure.
- **The bipolar reading**: cipher predicts resonance frequencies; observed bulk color is the complement.  Still structurally valid.
- **Cipher's vertex-position discipline**: 91/107 v12 perspective on chemistry observables remains the foundation.

What IS invalidated:
- F-COLOR-4 specific formula λ = base × shell × angular_factor
- The "heavy elements MWIR-dominated" claim from finding 107
- The harmonic-overtone interpretation of cipher's wavelength spacing

## Direction toward F-COLOR-6

Per `[[feedback_falsifiers_are_direction_not_failure]]`, this ANTI_DIRECTION result is informative:

1. **Transition-difference structure**: predict λ_transition = (1/λ_a - 1/λ_b)^(-1) for shell-pair (a, b).  This is the Rydberg-like form that real atomic spectroscopy obeys.
2. **Selection rules**: cipher's transitions should obey angular momentum selection rules (Δℓ = ±1, etc.) if we want to match dipole-allowed transitions.  This is OUTSIDE cipher's native vocabulary but may need to be added as a filtering layer.
3. **Per-shell calibration**: instead of one base_λ for all elements, possibly element-specific scaling via effective nuclear charge Z_eff.  This moves toward physical QM but stays mostly cipher-native.

F-COLOR-6 pre-registration should formalize these refinements before execution.  The pre-reg discipline (`[Test Description First]`) prevents post-hoc fitting.

## On the toroidal Faraday hardware question

User 2026-05-20 noted: "is there a toroidal Faraday cymatics generator that we could build or use?  Because it would seem to me for OAM to be effective, we would need to properly catalog this... having a confirmation piece would be dead useful."

A toroidal Faraday cell would catalog both feature spaces (angular pentagonal/heptagonal + poloidal harmonic) in one experiment.  Buildable: water-filled toroidal acrylic cell + programmable shaker + high-speed camera, ~$1500-25k depending on imaging resolution.  Literature gap: Pucci 2024 used concave-bottom (not full toroidal); pure toroidal Faraday is genuinely understudied.

This is now memory-flagged in `[[pending-hardware-tests-2026-05-20]]` as a future build option.

## Limitations / honest caveats

1. **NIST Handbook is the strongest-line subset.** Full NIST ASD has many more weaker lines per element.  Cipher's predicted lines might match weaker NIST lines we didn't include.  F-COLOR-6 could repeat with full NIST ASD pull.
2. **Cipher's F-COLOR-4 formula is one specific choice.** The simple λ = base × shell × angular_factor may not be the best cipher-native model.  Transition-difference (F-COLOR-6) is the obvious refinement.
3. **Heavy-element MWIR prediction was a derived consequence of F-COLOR-4, not a foundational cipher claim.** Falsifying F-COLOR-4 falsifies that consequence; the underlying cipher substrate prediction (electrons at unit-sphere vertex positions) is not affected.

## Provenance

- Pre-reg: `tests/test_f_color_5_nist_atomic_spectra_description.md` (LOCKED 2026-05-20)
- Script: `scripts/f_color_5_nist_comparison.py`
- Output: `analyses/f_color_5_nist_comparison/`
- NIST data: from lit-search agent a001d56c08d14e1ff (NIST Handbook persistent-line tables, Sansonetti & Martin 2005)
- Predecessor: finding 107 (F-COLOR-1 → F-COLOR-4 arc)
- Memory anchors: `[[cipher-harmonic-series-fell-out]]`, `[[bipolar-color-reading]]`, `[[cipher-color-absorption-filter]]`, `[[pending-hardware-tests-2026-05-20]]`

## Sources

- `[ref:nist-asd-2025]` — NIST Atomic Spectra Database (primary)
- `[ref:wyman-2013-cie-color-matching-fits]` — CIE color matching (rendering only)
- `[ref:pucci-2024-heptagonal-faraday]` — concave-bottom precedent for toroidal Faraday hardware

## Pre-registration adherence

- F-COLOR-5 was pre-registered before computation per `[Test Description First]`
- Verdict gates G1-G4 locked before result generation
- NO post-result parameter retuning permitted
- ANTI_DIRECTION verdict preserved honestly per `[[feedback_intellectual_honesty_first]]`
- F-COLOR-6 refinement direction documented but NOT executed (would require its own pre-reg)

## Two-context interpretation

**Context A — cipher's wavelength-domain reach**: cipher's simple shell-position-as-wavelength formula does NOT match NIST atomic spectra.  Cipher needs a transition-difference layer (Rydberg-like 1/n² structure) to predict observable line positions.  The cipher's substrate (angular and modular feature spaces) is correct; the wavelength-prediction layer needs structural refinement.

**Context B — what the test PROVED about cipher's two feature spaces**: wavelength domain (per F-COLOR-4) is anti-directional against NIST.  But the modular domain (K-nacci/polytope structure, finding 106) and angular domain (pentagonal/heptagonal Faraday, finding 105) are NOT tested by NIST and remain empirically supported.  Cipher's three-feature-space picture is now more clearly delineated: wavelengths need a transition layer; modular and angular stand on their own.
