---
name: v13-a4-fblock-v2-multilayer
description: "V13-A4-FBLOCK-V2: Phase-2 re-pass of the f-block sub-corpus of cipher v13 test V13-A4 (magnetic susceptibility anisotropy Δχ sign). The original V13-A4 was VALIDATED on the full 23-ion corpus but INTERMEDIATE on the f-block alone (6/10 strict L/R sign), because cipher's binary chirality L/R partition does not capture the within-tier oblate/prolate sign split. The corrected configuration is the Stage-0-adjudicated MULTI-LAYER read: chirality mode #11 (parity-odd L/N/R) PLUS bicone-doubled Cone B mode #9 (parity-even rank-2 quadrupole asphericity SIGN, oblate/prolate, via canonical_pts(7) for the ℓ=3 f-shell). Cipher-native readings ONLY — n_f f-shell occupancy is NOT used as a cipher coordinate per the f-block contamination caveat."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: V13-A4-FBLOCK-V2
  alt_id: F-V13-A4-FBLOCK-MULTILAYER
  reading_mode: "multi-layer — chirality mode #11 (parity-odd L/N/R) + bicone-doubled Cone B mode #9 (parity-even oblate/prolate quadrupole asphericity sign, canonical_pts(2ℓ+1)=canonical_pts(7))"
  date: 2026-05-22
  cluster: Phase-2 C7
  supersedes: none — NEW test; original V13-A4 locked verdict (VALIDATED full / INTERMEDIATE f-block) NOT modified
---

## 1. Scope and provenance

V13-A4 (`external_research/test_v13_a4_mag_susceptibility_anisotropy_2026-05-20.md`) read the helical-chirality layer (mode #11) against the single-crystal magnetic susceptibility anisotropy Δχ = χ_∥ − χ_⊥ sign. Verdict: **VALIDATED** on the full 23-ion corpus (17/19 = 89% L/R sign, 4/4 half-fill isotropy) but **INTERMEDIATE** on the f-block alone (6/10 = 60% strict L/R sign). The f-block shortfall is structural: cipher's binary L/R chirality partition predicts "all L same sign, all R opposite sign", but the f-block Δχ sign splits along a DIFFERENT boundary — the Sievers (1982) 4f-shell quadrupole asphericity sign (oblate Q<0 vs prolate Q>0). Tb/Dy/Ho are oblate (same Δχ sign as the L-tier Ce/Pr/Nd), and Er/Tm/Yb are prolate (opposite). The binary chirality partition cannot capture this within-tier sign reversal.

Compass audit batch 6 (`compass_audit_batch6_2026-05-21.md` §2, §4) flagged this and recommended a "quadrupole-shape / asphericity" reading mode. The Stage-0 Catalog Adjudication (`cipher_v13/CATALOG_ADJUDICATION_2026-05-21.md` Gap 2) **REJECTED** adding a 16th mode and instead established that **the quadrupole asphericity SIGN is already reading mode #9** — the bicone-doubled Cone B angular-eigenmode (`canonical_pts(2ℓ+1)`, B2.1.BB), Mössbauer-adjudicated. The Mössbauer EFG anchor reads V_zz, a rank-2 traceless quadrupole tensor whose sign IS the oblate/prolate distinction; the bicone memory states verbatim for Eu³⁺ 4f⁶ "large axial oblate". Mode #9 already reads oblate/prolate sign at an f-block element.

This is a **NEW V2 test (V13-A4-FBLOCK-V2)** of the f-block sub-corpus under the adjudicated MULTI-LAYER configuration: chirality mode #11 + bicone-doubled Cone B mode #9. The original V13-A4 locked verdict STANDS and is NOT modified. Outcome-agnostic: the multi-layer config may VALIDATE the f-block or may still fall short.

## 2. f-block contamination caveat (MANDATORY — LOCKED)

Per `external_research/lanthanide_imported_terminology_sanity_check_2026-05-22.md` and `feedback_fblock_cycle_assignment_imported.md`: the f-block cycle/K assignment ("4f → Cycle 2 K=3") is a periodic-table block import, NOT cipher-native, and moreover contradicts the framework's own Z-anchored cycle partition. Therefore this test uses ONLY cipher-native readings:

- **PERMITTED:** chirality mode #11 (L/N/R from open-shell occupancy relative to half-fill 2ℓ+1, the V13-A-validated rule); bicone-doubled Cone B mode #9 angular eigenmode `canonical_pts(2ℓ+1)` with ℓ the f-shell angular momentum (ℓ=3, a geometric/topological quantum number, NOT a block label); the oblate/prolate SIGN of that heptagonal angular charge distribution.
- **FORBIDDEN:** n_f (4f electron count) used directly as a K-nacci INDEX or as a cipher trajectory coordinate; the "4f→Cycle 2 K=3" block-adjacency cycle assignment; any prediction conditioned on periodic-table block / period membership.

The ℓ=3 → 2ℓ+1=7 heptagon is cipher-native: ℓ is the orbital angular-momentum geometric quantum number that sets the number of angular nodes; `canonical_pts(7)` is the heptagonal angular eigenmode of an ℓ=3 charge distribution. This is the SAME construction the Mössbauer adjudication used for d-shells (`canonical_pts(2ℓ+1)`); using it for ℓ=3 introduces no block import. The chirality L/N/R rule keys on occupancy-relative-to-half-fill (a within-shell geometric position), not on n_f as an absolute index.

## 3. Reading-mode, layer, observable (LOCKED)

- **Layer 1 — chirality mode #11 (parity-odd):** L/N/R from open-shell occupancy n relative to half-fill 2ℓ+1 (n < 2ℓ+1 → L; n = 2ℓ+1 → N; n > 2ℓ+1 → R). This is the V13-A-validated rule, applied UNCHANGED. It sets the spin-orbit-coupling sign.
- **Layer 2 — bicone-doubled Cone B mode #9 (parity-even):** the rank-2 quadrupole asphericity SIGN (oblate/prolate) of the f-shell angular charge distribution, read from the bicone-doubled `canonical_pts(7)` heptagonal angular eigenmode. The bicone-doubled reading uses `canonical_pts(occupancy/2)`-style spin-pairing where applicable; the OBSERVABLE this layer predicts is the SIGN of the rank-2 quadrupole moment of the angular distribution (V_zz>0 ⇔ prolate, V_zz<0 ⇔ oblate) — the same observable class the Mössbauer EFG adjudication validated at Fe²⁺ d⁶ and Eu³⁺ 4f⁶.
- **Combined read:** Δχ sign = function(chirality SO-sign, quadrupole asphericity sign). The two layers are orthogonal axes (parity-odd vs parity-even). The multi-layer prediction is: Δχ sign matches the bicone-doubled mode #9 oblate/prolate sign, with the chirality layer #11 confirming the half-fill isotropy (N → Δχ=0) and the overall ground-state-intrinsic domain.
- **Observable:** single-crystal magnetic susceptibility anisotropy Δχ sign, canonically encoded in the Bleaney constant C_J for the f-block (C_J>0 ⇔ Δχ>0 ⇔ easy-axis ⇔ prolate; C_J<0 ⇔ Δχ<0 ⇔ easy-plane ⇔ oblate). REUSED verbatim from V13-A4 §3.2 — same observable, same data, no re-pull.
- **Element scope:** f-block ions from V13-A4 §3.2 — Ce³⁺, Pr³⁺, Nd³⁺, Sm³⁺, Eu²⁺, Gd³⁺, Tb³⁺, Dy³⁺, Ho³⁺, Er³⁺, Tm³⁺, Yb³⁺ (Eu³⁺ J=0 excluded as in V13-A4). n=12 ions, of which 10 are non-half-filled and 2 (Eu²⁺, Gd³⁺) are half-filled.

## 4. Pre-registered predictions (LOCKED before data analysis)

**P1 — chirality layer half-fill isotropy:** the chirality-N ions (Eu²⁺ 4f⁷, Gd³⁺ 4f⁷, half-fill) show Δχ ≈ 0 (isotropic), |Δχ_half| < 10% of the strongly-anisotropic R-tier |Δχ|. (UNCHANGED from V13-A4; this layer-1 sub-prediction is expected to hold.)

**P2 — bicone-doubled mode #9 oblate/prolate sign (the LOAD-BEARING new prediction):** the Δχ sign of each non-half-filled f-block ion matches the bicone-doubled `canonical_pts(7)` quadrupole asphericity sign. Operationally, the mode-#9 reading must reproduce the Sievers asphericity-sign sequence (the parity-even quadrupole-moment sign of the 4fⁿ Hund's-rule ground state) as a geometric eigenmode prediction. Predicted match: the mode-#9 oblate/prolate sign equals the observed C_J sign for ≥ 8/10 of the non-half-filled f-block ions.

**P3 — multi-layer recovers the f-block where chirality alone failed:** the combined (chirality #11 + mode #9) read scores ≥ 80% on the f-block Δχ sign — strictly above the original chirality-alone 60% (6/10), demonstrating that the verdict shortfall was a missing-layer problem and not a framework failure.

**Tolerance / gates:** sign observable — exact sign match per ion. Half-fill isotropy gate: |Δχ_half|/|Δχ_R-tier| < 10% (same as V13-A4).

**Construction-equality null (MANDATORY).** The mode-#9 oblate/prolate sign prediction must beat:
1. **Random sign assignment** — Monte-Carlo binomial over the 10 non-half-filled ions; mode #9 must beat 50% by ≥ 2σ.
2. **Chirality-alone (binary L/R sign)** — the original V13-A4 f-block reading (6/10). The multi-layer read must strictly improve on this.
3. **Occupancy parity (n mod 2)** — the V13-A4 Null 2 comparator.

A note on non-circularity: mode #9 is `canonical_pts(2ℓ+1)`, a fixed geometric construction locked by the Mössbauer adjudication BEFORE this test. The asphericity-sign sub-reading of mode #9 is the same one validated at Fe²⁺/Eu³⁺ EFG. If mode #9's geometric eigenmode reproduces the Sievers sign sequence, that is a genuine cross-observable confirmation (EFG sign → Δχ sign). If mode #9 must be tuned per-ion to match Sievers, that is a retrofit and the verdict caps at INTERMEDIATE or HONEST_NEG.

## 5. LOCKED verdict criteria

- **VALIDATED:** P1 holds (half-fill isotropy) AND P2 holds (mode #9 oblate/prolate sign ≥ 8/10) AND P3 holds (multi-layer f-block ≥ 80%) AND the construction-equality null passes (mode #9 beats random by ≥2σ AND strictly beats chirality-alone 60%).
- **INTERMEDIATE:** the multi-layer read improves on chirality-alone (> 60%) but does not reach 80%, OR P2 holds but the mode-#9 sign reproduction required a non-derived per-ion adjustment, OR the null is only marginally beaten.
- **HONEST_NEG:** the multi-layer read does not improve on chirality-alone 60%, OR mode #9's geometric eigenmode does not reproduce the asphericity sign sequence without retrofit.
- **ANTI_DIRECTION:** mode #9's predicted oblate/prolate sign is systematically opposite the observed C_J sign.

## 6. Discipline anchors

`[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_fblock_cycle_assignment_imported]]` (f-block contamination caveat — §2). Original V13-A4 locked verdict NOT modified. Cipher-native readings only: chirality #11 + bicone-doubled Cone B #9; n_f is NOT a cipher coordinate. Mode #9 is the Mössbauer-adjudicated mode, locked before this test (no 16th mode invented — Gap 2 REJECTED). Construction-equality null mandatory.

## 7. Data sources

- f-block Δχ-sign / Bleaney C_J data: REUSED verbatim from `external_research/test_v13_a4_mag_susceptibility_anisotropy_2026-05-20.md` §3.2 (Bleaney 1972; Sievers 1982; Parigi et al. 2019; Mironov et al. 2015 — all already cited in the V13-A4 bibliography). No new data pull.
- Mössbauer mode-#9 adjudication: `[[bicone-doubling-adjudicated-by-mossbauer]]`; `external_research/rerun_D_mossbauer_efg_2026-05-20.md`.
- `canonical_pts` construction: `scripts/_v13_common.py`.
