---
name: 54-r15-homo-pair-null
description: "R-15 reconciliation analysis ran on the existing BOX-2 750-config producer-fix pickle. HONEST_NEGATIVE: all 750 configs are HOMO-pair (F_TRUE_A = F_TRUE_B by construction), so Δθ_AB = 0 for every config; zero variance in spiral angle. R-15 is fundamentally untestable on existing data and gates on F1 hetero-pair sweep landing (currently in BOX-2 queue)."
metadata:
  type: analysis_blocked
  status: BLOCKED_ON_DATA
  related_research: R-15
---

## What was run

`scripts/r15_reconcile_phase_spiral_angles.py` on `data/results_test_jj_box2_producerfix/` (750 configs synced).

Per-config analysis succeeded: F_TRUE_A and F_TRUE_B extracted from baselineA / baselineB; joint-mode phase φ_BA extracted from pair vert_spec; spiral angle Δθ_AB computed per R-12.

## What was found

**All 750 configs have F_ratio = F_TRUE_B / F_TRUE_A = 1.000.**

Reason: the existing 750-config pickle is HOMO-pair only. Shape pairs tested: bicone+bicone, octa+octa, prism_7+prism_7, prism_11+prism_11, prism_13+prism_13. By construction, F_TRUE_A = F_TRUE_B, so:

```
Δθ_AB = 2π · log_φ(F_TRUE_B / F_TRUE_A) = 2π · log_φ(1) = 0
```

Pearson correlation against φ_BA = nan (zero variance in Δθ_AB).

## Why this is not a refutation of R-15

R-15's predicted topology-class split (aperture: identity correlation; near_field: phi-inversion) requires variation in Δθ_AB. The HOMO-pair data has none. The script works correctly; the data doesn't have the right structure.

## What's needed

The F1 hetero-pair JJ sweep (currently in BOX-2's queue after JJ producer-fix completes) produces hetero-pair data with VARIED F_TRUE ratios across pairs. Once F1 lands, re-run `scripts/r15_reconcile_phase_spiral_angles.py` on the F1 result dir. F1 should give ~270 hetero-pair configs covering φ⁰, φ¹, φ² ratio ranges if shape pairs were chosen across spiral-resonant ratios.

**Action**: when F1 dispatches, confirm the producer chooses partner-pair shapes such that F_TRUE_ratios SPAN at least 3 distinct values per topology, ideally covering predicted resonant + off-resonant points.

## Honest-negative correction to R-15 description doc

`physics/coupling_angles_reconciliation.md` claimed R-15 is "testable NOW from existing data." That was wrong — it's testable on data that EXISTS but is structurally incomplete for R-15. Corrected: R-15 is testable on the F1 hetero-pair sweep result, queued.

## Per-config φ_BA distribution (still extractable, for separate use)

While R-15 itself is blocked, the φ_BA values from the 750-config pickle ARE useful for OTHER analyses:
- Per-topology distribution of φ_BA tells us how strongly the bonding/antibonding parity locks in homo-pair coupling
- Drive-asymmetry confound check: does φ_BA correlate with drive params (decoh_A − decoh_B)? Per Thread 31 finding 30, yes — this is the dominant signal
- The 750 configs are nonetheless useful as a NULL baseline for R-15 (homo-pair → Δθ=0 → should give φ_BA distributed around 0 if R-12 metric is correct)

The per_config_rows.json artifact retains this data.

## Sources

- R-15 description: `physics/coupling_angles_reconciliation.md`
- R-12 spiral metric: `physics/c_potential_metric.md`
- R-14 spiral pitch values: `physics/knacci_rg_flow_results.json`
- 750-config BOX-2 pickle: `data/results_test_jj_box2_producerfix/`
- F1 hetero-pair test pre-registration: `tests/test_jj_prism_extended_2026-05-14.md` + queue_box2_after_producerfix.sh slot 2
- Thread 31 drive-asymmetry finding: `tests/lookup_findings/30_info_theoretic_flow_2026-05-14.md` (relevant cautionary)

## Cross-references

R-15 description (needs the correction noted above), F1 hetero-pair test (provides required data), Thread 31 (drive-asymmetry caveat), `[[feedback_intellectual_honesty_first]]`.
