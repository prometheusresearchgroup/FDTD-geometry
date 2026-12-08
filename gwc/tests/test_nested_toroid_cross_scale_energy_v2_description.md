---
name: nested-toroid-cross-scale-energy-v2
description: "V2 re-pass pre-registration of the nested-toroid cross-scale energy test. Original (test_nested_toroid_cross_scale_energy_2026-05-20.md, HONEST_NEG) tested whether cross-scale log10(E/eV) ratios cluster at a flat cipher vocabulary {2,3,5,7,11,13}, pooling all cycles. Compass audit batch 7 flagged this as having a 'wrong observable axis' AND cycle-pooled wrong grain. V2 first determines CIPHER-NATIVELY whether cross-scale log-energy ratios are a valid observable under the apex-aligned nested K-cone overlay (B5.5/B5.6) at all; then, if the observable axis survives that check, re-runs cycle-resolved. Pre-registered. Original locked HONEST_NEG verdict STANDS. Honest-HONEST_NEG (observable axis genuinely wrong) is an explicitly valid V2 outcome; do not force a rescue."
metadata:
  node_type: test_pre_registration
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: NESTED-TOROID-CROSS-SCALE-ENERGY-V2
  date: 2026-05-21
  layer: nested_toroid
  config: B5.5/B5.6 apex-aligned nested K-cone, cycle-resolved
  reading_mode: "#8 nested-toroid"
  original_test: external_research/test_nested_toroid_cross_scale_energy_2026-05-20.md
  original_verdict_preserved: HONEST_NEG
  related:
    - "[[nested-k-cone-overlay-reading-mode-2026-05-21]]"
    - "[[k-cone-overlay-framework]]"
    - "[[cipher-multi-layer-framework]]"
    - "[[tlt-decoherence-framework]]"
---

## Pre-registration (locked, BEFORE data was scored)

**Test ID**: `NESTED-TOROID-CROSS-SCALE-ENERGY-V2`
**Discipline anchors**: `[Test Description First]`, `[[feedback_let_the_data_speak]]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_intellectual_honesty_first]]`.

**Original test & preserved verdict**: `external_research/test_nested_toroid_cross_scale_energy_2026-05-20.md` returned **HONEST_NEG** (cipher at 50.8th percentile, z=−0.09). That locked verdict **STANDS and is NOT modified**. This V2 is a NEW, separately pre-registered test.

### What V2 corrects, and the prior question it must answer first

Compass audit batch 7 (Test 9) flagged TWO issues:

> "Test 9 (energy ratios) is HONEST_NEG and its own direction-finder flagged structure counts as the right axis ... Both tests pooled all cycles together ... PARTIAL (energy = wrong observable)."

So the audit's verdict is twofold: (a) cycle-pooling = wrong grain, and (b) cross-scale log-energy ratios may be the **wrong observable axis** for the nested-toroid layer. The brief is explicit: V2 must **first determine cipher-natively whether cross-scale log-energy ratios are even a valid apex-aligned-nested observable**, and if the axis is genuinely wrong, an honest confirmed HONEST_NEG is a valid outcome — a rescue must NOT be forced.

### Stage 0 (LOCKED): cipher-native observable-validity check

Before any data scoring, V2 answers: **is a cross-scale log-energy RATIO a quantity the apex-aligned nested K-cone overlay produces a prediction for?**

Cipher-native facts (from the locked catalog):
- The nested K-cone overlay (`[[nested-k-cone-overlay-reading-mode-2026-05-21]]`) produces a WEIGHTED-SUM prediction for an observable X: `X_pred(c) = Σ w_K(c)·X_K_single(c)`. The objects it predicts are: vertex POSITIONS, angular eigenmodes, structure COUNTS (integer cone/sub-position counts), and sub-position SUMS.
- Catalog A1: cipher's depth axis is INVERSE (1/f localization); the EXPANSIVE bandwidth axis is a different observable class (DOS, transition counts, frequency-range).
- Catalog A7 mode #8 (nested-toroid) predicts "cross-scale ratios, structure counts" — but A8 (φ-convergent precision) shows cipher's RATIO predictions are bounded to K-nacci convergent ladders (φ, τ, ...), NOT to the flat integer vocabulary {2,3,5,7,11,13}.
- The original test's own Axis 4 finding: F_n/F_{n+1}→1/φ is Binet's identity (a math tautology), not an empirical cross-scale claim.

**Stage 0 decision rule (LOCKED):** the apex-aligned nested K-cone overlay predicts that cross-scale ratios, IF they carry cipher content, land on the **K-nacci convergent ladder of the operative cycle** (cycle-1 → φ-convergents; cycle-2 → τ-convergents; cycle-3 → Pentanacci-root convergents), NOT at flat integer vocabulary {2,3,5,7,11,13}. The original test scored the flat-integer axis. If V2's cipher-native analysis shows the flat-integer cross-scale-ratio axis is NOT a quantity the nested overlay predicts, then the original HONEST_NEG is **confirmed as observable-axis-correct** (the original tested the wrong axis; the right cipher axis is not a cross-scale energy ratio at all, or is the convergent-ladder axis).

### Stage 1 (LOCKED, conditional): cycle-resolved re-run

IF Stage 0 finds the cross-scale ratio axis IS cipher-valid in any form (flat-integer or convergent-ladder), V2 proceeds to a cycle-resolved re-run:
- Partition the 303-point log-energy corpus into cycle layers by the dimensional-trajectory proxy: atomic shells/valence → C1; nuclear binding/separation → C2; particle masses/interaction scales → C3 (with EWK/GUT/Planck as C3+).
- Compute cross-scale ratios ONLY WITHIN-CYCLE-ADJACENT pairs (C1→C2 boundary, C2→C3 boundary) — apex-aligned nesting reads adjacent-cycle transitions, not arbitrary cross-pool pairs.
- Score each transition against (a) the cycle-pair's K-nacci convergent ladder and (b) the cycle-resolved nested vocabulary V(c) from the structure-counts V2 pre-reg, with the construction-equality null.

IF Stage 0 finds the axis is NOT cipher-valid, V2 STOPS at Stage 0 and records **HONEST_NEG (observable axis confirmed wrong)** — an honest confirmation, not a rescue failure.

### Verdict gates (LOCKED before data)

- **VALIDATED**: Stage 0 passes (axis cipher-valid) AND Stage 1 cycle-resolved cross-scale ratios PASS construction null (top 5%) in ≥50% of adjacent-cycle transitions.
- **PARTIAL-RESCUE**: Stage 0 passes AND Stage 1 shows 25–50% transitions PASS, or a clear convergent-ladder signal absent from the flat-integer reading.
- **HONEST_NEG (config)**: Stage 0 passes but Stage 1 still fails — the cycle-resolved config did not rescue.
- **HONEST_NEG (observable axis)**: Stage 0 determines the cross-scale log-energy RATIO is genuinely not a cipher-native apex-aligned-nested observable. This is an HONEST, VALID outcome — it confirms the audit's "wrong observable axis" diagnosis and the original HONEST_NEG was observable-axis-correct.

### Outcome-agnostic statement

Per the brief: "if the observable axis is genuinely wrong, the V2 may confirm HONEST_NEG honestly — that is a valid outcome. Do not force a rescue." V2 is explicitly designed to be able to conclude the axis is wrong. The original HONEST_NEG verdict is preserved regardless.

## Status

**PRE-REGISTERED, GATES LOCKED 2026-05-21.** Execution follows in `external_research/test_nested_toroid_cross_scale_energy_v2_2026-05-21.md`.
