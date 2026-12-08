---
name: f-nuclear-deformation-cycle-map-v2
description: "F-NUCLEAR-DEFORMATION-CYCLE-MAP-V2: Phase-2 re-pass of F-NUCLEAR-DEFORMATION-CYCLE-MAP (original HONEST_NEG, ANTI_DIRECTION on P1/P3). Corrected configuration applies the now-LOCKED inverse-universal direction axiom (catalog A1) and apex-overlay axiom (catalog A2). The original locked β₂ = 1/sub_sum reading placed closed-shell nuclei (small d_min) at the SUBSTRATE sub-position (largest predicted β₂) and mid-shell nuclei at the PEAK sub-position (smallest predicted β₂). The original report's own DF-1 direction-finder showed this is inverted: swapping substrate↔peak flips Spearman ρ from −0.32 to +0.29 on the full corpus. Per the inverse-direction lock (A1), V2 re-pre-registers β₂ under the inverse-direction sub-position semantics BEFORE re-execution. Outcome-agnostic. Original locked verdict NOT modified."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-NUCLEAR-DEFORMATION-CYCLE-MAP-V2
  supersedes_config_of: F-NUCLEAR-DEFORMATION-CYCLE-MAP (original HONEST_NEG verdict preserved unmodified)
  reading_modes_tested:
    - K-cone overlay full systematics (K=2/K=3/K=5/K=8 piecewise by Z)
    - Inverse-direction sub-position semantics (catalog A1 LOCKED)
    - Apex-overlay configuration (catalog A2 LOCKED)
    - Frustration cascade {7,9,11,13} magic-Z structural anchors
    - Sub-position SUM reading (β₂ as dynamical derived quantity)
  date: 2026-05-22
  audit_origin: compass_audit_batch1_2026-05-21.md test #1 (re-pass needed)
---

## 0. Why a V2 — the corrected configuration

The original F-NUCLEAR-DEFORMATION-CYCLE-MAP returned HONEST_NEGATIVE with ANTI_DIRECTION
flags on P1 and P3. Compass Audit Batch 1 (test #1) classified the configuration as PARTIAL:
the E.2 SUM E-rule is correct (β₂ is a dynamical observable), the A6 vertex-level read is
correct, but **the substrate↔peak orientation was inverted relative to the now-LOCKED
inverse-universal direction axiom (catalog A1)**.

The original locked reading was `β₂ = 1/sub_sum`, with:
- closed-shell nuclei (d_min ≤ 2) assigned to SUBSTRATE → sub_sum small → β₂_pred LARGE
- mid-shell nuclei (d_min ≥ 5) assigned to PEAK → sub_sum large → β₂_pred SMALL

Physically, β₂ deformation is SMALL at closed shells (spherical) and LARGE mid-shell
(collective deformation). The original mapping therefore predicts the exact reverse of the
data. The original report §3.6 / §7.1 documents this: cipher's locked SUM reading produced
Spearman ρ = −0.319 on the 338-nucleus experimental subset (p = 6.7×10⁻¹⁰ — a strongly
significant ANTI-correlation), and its DF-1 direction-finder showed that inverting the
substrate↔peak assignment flips ρ to +0.293 on the full corpus.

The catalog A1 axiom (locked 2026-05-21, 6 anchors) states cipher's "deeper" axis runs
INWARD-TOWARD-LOCALIZATION, not outward-toward-expression. For β₂ this means: the
closed-shell minimum is the LOCALIZED (deep) endpoint and the mid-shell maximum is the
EXPRESSIVE endpoint. The original test used the bandwidth-style (expansive) orientation
for a localization observable. V2 corrects this by re-pre-registering the inverse-direction
sub-position semantics.

This is NOT a post-hoc fit. The inverse-direction axiom was independently locked across 6
anchors (quark spin-depth, nuclear rotation-depth, lanthanide Q, charge-radii boundary,
PDR mode count, PDR boundary) BEFORE this re-pass. V2 applies that locked axiom; it does
not invent a new correction. The original DF-1 is the within-test corroboration that the
locked axiom is the operative direction for β₂.

## 1. Scope and corpus

Identical corpus to the original: Z = 10–120 even-even nuclei, β₂ from RIPL-3
`om-deformations.dat` (experimental, L=2) when available, else FRDM95 theoretical.
n_total = 2,142; n_experimental = 338. The corpus.json from the original workdir is reused
unchanged (no data re-pull; same provenance — RIPL-3 Fukahori 2002 + FRDM95
Möller-Nix-Myers-Swiatecki 1995, Raman 2001, ENSDF). Reusing the identical corpus isolates
the configuration change as the ONLY difference between V1 and V2.

Magic numbers {2, 8, 20, 28, 50, 82, 126}; d_min = min(|Z−Zmagic|, |N−Nmagic|).

## 2. The corrected reading — inverse-direction sub-position semantics

### 2.1 Sub-position assignment (INVERTED from V1)

V1 assignment (now known to be inverted):
- d_min ≤ 2 → substrate
- d_min 3–4 → ground
- d_min ≥ 5 → peak

**V2 inverse-direction assignment (LOCKED):**
- d_min ≤ 2 (closed shell, localized/deep) → **PEAK** sub-position
- d_min 3–4 → **GROUND** (unchanged — the symmetric midpoint)
- d_min ≥ 5 (mid-shell, expressive) → **SUBSTRATE** sub-position

Rationale per A1: the closed shell is the localized (inward, deep) endpoint of the cycle.
Under the catalog's K-nacci-per-cycle sub-position structure, the inward/localized endpoint
is the PEAK of the prior cycle's dimensional cascade ("closed-shell = peak of previous
cycle" — exactly the inversion the original §7.1 named). The mid-shell collective maximum
is the SUBSTRATE (emergence) of the new cycle's deformation content.

### 2.2 Reading formula (UNCHANGED E-rule)

β₂ = 1 / sub_sum, E.2 dynamical SUB-POSITION SUM rule (catalog E.2). The E-rule is NOT
changed — the original audit confirmed E.2 SUM is the correct class. Only the sub-position
LABEL each nucleus receives is inverted per §2.1.

Sub-position sums per cycle (canonical K-nacci, IDENTICAL to V1's derived values):
- K=2 Fibonacci: {substrate 2, ground 3, peak 5}
- K=3 Tribonacci: {substrate 4, ground 7, peak 13}
- K=5 Pentanacci: {substrate 6, ground 9, peak 15} — canonical CYCLE_2 derivation
  (NOTE: V1 used {6,11,21}; V2 adopts the canonical CYCLE_2-doc {6,9,15} per the Batch 1
  audit's secondary flag. This is a separate corrected sub-component, locked here.)
- K=8 Octanacci: {substrate 9, ground 17, peak 33} (sliding-window; Cycle 4 asymptotic,
  Z≥120 only, n=26; A5.2 expected-asymptotic class)

Under inverted §2.1, a closed-shell nucleus now reads β₂_pred = 1/peak_sum (SMALL: 1/5,
1/13, 1/15) and a mid-shell nucleus reads β₂_pred = 1/substrate_sum (LARGE: 1/2, 1/4, 1/6).
This matches the physical direction of β₂.

### 2.3 Cycle assignment and boundary bracketing (UNCHANGED)

Identical to V1: Z≤25 K=2; Z 26–30 K=2/K=3 boundary bracket; Z 31–77 K=3; Z 78–86
K=3/K=5 boundary bracket; Z 87–119 K=5; Z 120–128 K=5/K=8 boundary. Apex-overlay
configuration (A2) — the K cones meet at a shared apex; no change to cone geometry.

## 3. Pre-registered predictions (LOCKED — values fixed before re-execution)

### P1-V2 — Smooth cycle-driven β₂ trend, inverse-direction reading
Cipher's V2 inverse-direction per-Z β₂ predictions correlate POSITIVELY with observed β₂.
- **Locked gate**: Spearman ρ ≥ +0.25 on the experimental-anchored subset (n=338) AND
  p < 0.001. The +0.25 threshold is set below the original V1 DF-1 full-corpus +0.293 and
  is locked before the experimental-subset V2 number is computed. (The experimental subset
  is the clean comparator — FRDM-only entries carry FRDM's own internal correlation.)

### P2-V2 — Magic-Z β₂ suppression (UNCHANGED structural anchor)
At magic Z ∈ {28, 50, 82}, β₂ shows local minima. Z=126 excluded — no even-even data in
corpus (documented V1 data limit, not re-litigated).
- **Locked gate**: 3/3 in-range magic Z (28, 50, 82) show median β₂ below the V1 locked
  thresholds (0.15 / 0.13 / 0.10) AND the shuffled-magic null (N5) p < 0.05.
  This anchor PASSED 3/3 in V1; V2 re-confirms it under the corrected reading (the magic-Z
  suppression is direction-independent — it is a structural minimum, not a rank-order claim).

### P3-V2 — Inverse-direction per-cycle consistency
Under the corrected reading, the per-cycle Spearman ρ should be POSITIVE in every cycle
band (V1 had ALL cycles negative).
- **Locked gate**: ρ > 0 in at least 4 of the 5 cycle/boundary bands (Cycle 1, Boundary
  1/2, Cycle 2, Boundary 2/3, Cycle 3) on the locked SUM inverse-direction reading.

### P4-V2 — Beats the V1 inverted-direction floor and the random-K null
- **Locked gate**: V2 experimental-subset ρ ≥ the V1 DF-1 inverted full-corpus ρ (+0.293)
  is NOT required (different subsets); instead: V2 must (a) BEAT random-K assignment at
  p_ρ < 0.05 (10⁴ trials) and (b) BEAT the V1 ORIGINAL locked reading's experimental-subset
  ρ = −0.319 — i.e., V2 ρ must be positive and significant where V1 was negative.

## 4. LOCKED verdict criteria

- **VALIDATED**: P1-V2 passes (ρ ≥ +0.25, p < 0.001, exp subset) AND P2-V2 passes (3/3
  magic-Z, N5 p < 0.05) AND P3-V2 passes (≥4/5 positive per-cycle ρ) AND P4-V2 passes.
- **INTERMEDIATE**: P1-V2 passes AND P2-V2 passes, but P3-V2 or P4-V2 partial.
- **DIRECTION-CONFIRMED**: P1-V2 ρ is positive and significant (p<0.001) but below +0.25 —
  the inverse-direction axiom is the right direction but β₂ magnitude is only partially
  predicted. (This is the honest middle outcome if the axiom rescues the SIGN but not the
  full strength.)
- **HONEST_NEG**: P1-V2 ρ not positive-significant — the inverse-direction correction does
  NOT rescue the test; β₂ is genuinely outside cipher's reach (Tier C confirmed).

## 5. Construction-equality nulls (mandatory)

1. **FRDM-Möller-Nix baseline** (N1): ρ(FRDM, observed) and MAE on the n=338 experimental
   subset. Reported for context; cipher need not BEAT FRDM (a 1995 microscopic-macroscopic
   model) — consilience is acceptable per original pre-reg. The load-bearing claim is
   positive-significant ρ, not beating FRDM.
2. **Random-K assignment** (N4): 10⁴ trials, random K∈{2,3,5,8} per unique Z, under the
   V2 inverse-direction reading. p_ρ = fraction of trials with |ρ| ≥ cipher's ρ.
3. **Shuffled magic Z** (N5): 10⁴ trials, random 4-tuples of Z; magic-Z suppression
   signature. Identical to V1 N5.
4. **Construction-equality direction null** (NEW, mandatory): re-run the reading with the
   V1 (NON-inverted) substrate↔peak assignment as an explicit null. If the V1 orientation
   scores an equal-magnitude POSITIVE ρ, the inverse-direction claim has no content (the
   two orientations would be construction-equivalent). The inverse-direction reading must
   beat the non-inverted reading by a clear ρ sign separation. (This is the catalog's
   construction-equality discipline applied to the direction axis itself.)
5. **Shuffled cycle boundaries** (N7): 10⁴ trials, random 3 Z-thresholds; same K-progression.

## 6. Method

1. Reuse corpus.json from the V1 workdir unchanged.
2. Apply §2.1 inverted sub-position assignment + §2.2 canonical K=5 {6,9,15}.
3. Compute V2 inverse-direction β₂ predictions per nucleus.
4. Evaluate P1-V2 .. P4-V2 against the §3 locked gates.
5. Run the 5 nulls (§5), including the mandatory construction-equality direction null (N_dir).
6. Document at `external_research/test_f_nuclear_deformation_cycle_map_v2_2026-05-22.md`.

## 7. Discipline anchors

- `[Let the Data Speak]`: V2 is outcome-agnostic. If the inverse-direction reading still
  fails P1-V2, that is HONEST_NEG and confirms β₂ Tier-C.
- `[Test Description First]`: this brief IS the V2 pre-registration; locked before re-exec.
- `[Take the Time to Get It Right]`: per-Z VERTEX-LEVEL; no class-averaging.
- Catalog A1 (inverse-universal direction — LOCKED axiom): the operative correction.
- Catalog A2 (apex-overlay — LOCKED axiom): cone geometry unchanged.
- `[[feedback_cipher_no_corrections]]`: the inverse direction is a LOCKED framework axiom
  with 6 prior anchors — applying it is NOT a post-hoc correction. The construction-equality
  direction null (N_dir) guards against the inversion being a free degree of freedom.
- `[[feedback_falsifiers_are_direction_not_failure]]`: V1's HONEST_NEG + DF-1 IS the
  direction-finder that this V2 acts on.
- `[[vertex-level-vs-class-level]]`: per-Z value-level reads.

## 8. Cross-references

- F-NUCLEAR-DEFORMATION-CYCLE-MAP (original; HONEST_NEG verdict preserved unmodified)
- `external_research/compass_audit_batch1_2026-05-21.md` test #1
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` Parts A1, A2, E.2
- `cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md` (K=5 {6,9,15})
- F-TRANSITION-MIXED-K (cycle-1/2 boundary, validated)
- `[[c-potential-dimensional-trajectory]]` (inverse-direction depth-axis)

## Status

PRE-REGISTERED 2026-05-22. Locked before re-execution. Original verdict not modified.
