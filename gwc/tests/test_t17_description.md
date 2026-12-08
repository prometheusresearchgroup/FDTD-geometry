---
name: t17-dim-regime-effective-propagation-speed
description: "Empirical test of TLT dimensional c-ladder: c_d = (Fibonacci_pair_sum/8)·c. Predicts 1D = c/4 = 0.749e8 m/s, 2D = 5c/8 = 1.874e8, 3D = c, 4D = 13c/8 = 4.872e8, 5D = 21c/8 = 7.869e8. Measure Poynting-flux first-arrival time between coupled cavity pairs grouped by cipher dim regime. Phase 1: analysis-only on existing 750-config BOX-2 homo-pair pickle (3D regime). Phase 2: small new sweep for 1D / 2D / 4D regime pairs."
metadata:
  type: simulation_validation
  status: PRE_REGISTERED
  related_test: T-17
  precursors: T-13 producer (for engine + Poynting probes), R-12 (spiral metric framework)
  pre_registered_before_launch: 2026-05-15
---

## Scope

Per `[Test Description First]` protocol: pre-registered before any data extraction. T-17 is the empirical test of the TLT dimensional c-ladder claim that the effective propagation speed of EM waves depends on the cipher's dimensional regime. This is a load-bearing prediction of the TLT-cipher framework that has never been directly measured.

**The 749 connection:** the 1D regime's predicted effective speed is 0.749 × 10⁸ m/s = c/4. If T-17 confirms this empirically, the dimensional framework gains a substantial physical-reality footing. If T-17 refutes it (all pairs show c regardless of regime), the dim-regime speeds are interpretive/classificational only.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-15 (pre-registration) | this session |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` with Poynting probe `poynting_vector_at` | engine v2 (2026-05-14) |
| FDTD substrate speed | c = 2.998 × 10⁸ m/s (vacuum interior) | engine constant |
| Grid | 256³ for Phase 1 (matches BOX-2 producer-fix pickle); 128³ for Phase 2 | per existing pair-test convention |
| Phase 1 source data | `data/results_test_jj_box2_producerfix/` (750 configs, homo-pair, 5 families) | already on disk |
| Phase 2 producer | T-13 producer (`test_t13_comprehensive_sweep.py`) extended for pair mode OR existing JJ pair producer | TBD |

## Pre-registered predictions

TLT predicts (per `tlt notes/theory/paper_sections_X_XI_XII.txt`):

| Cipher dim regime | Fib pair | Σ/8 | Predicted effective c | In units of c |
|---|---|---|---|---|
| 1D | {1,1} | 2/8 | 0.749 × 10⁸ m/s | 0.250 c |
| 2D | {2,3} | 5/8 | 1.874 × 10⁸ m/s | 0.625 c |
| 3D | {3,5} | 8/8 | 2.998 × 10⁸ m/s | 1.000 c (measured) |
| 4D | {5,8} | 13/8 | 4.872 × 10⁸ m/s | 1.625 c (superluminal) |
| 5D | {8,13} | 21/8 | 7.869 × 10⁸ m/s | 2.625 c |

*[Stale-value flag, 2026-05-22: this pre-registration's 4D row uses c_4D = 1.625c, the Fibonacci-uniformity figure since RETIRED for the 4D layer. The current cipher 4D-layer speed is **c_4D = 1.707c** (= 1+sin(45°), K=3 Tribonacci Cycle-2 4D substrate; `[[project_tlt_decoherence_framework]]`). Pre-registration table left as the historical record of what was predicted at the time; future T-17 phases should pre-register against 1.707c.]*

**Note on 4D/5D**: the framework predicts SUPERLUMINAL effective speeds at 4D+. Engine FDTD cannot produce literal v > c via Maxwell's equations on the substrate, so the 4D/5D test will be:
- Either falsified directly (4D pairs show v ≤ c, killing the >c prediction)
- Or the predicted superluminal speed manifests as anomalous PHASE velocity / negative group delay / Steinberg-type tunneling-time signal (consistent with engine_v2's evanescent-mode physics)

The 2D and 1D regime tests are the cleaner ones because they predict SUB-c effective speeds, which the engine CAN reproduce via dispersion / cutoff-mode behavior.

## Method — definitions

**Effective propagation speed** v_eff between coupled cavity pair A → B:

```
v_eff(A, B) = d_AB / t_first_arrival
```

where:
- `d_AB` = euclidean distance between cavity-A center and cavity-B center (config metadata)
- `t_first_arrival` = first timestep at which the Poynting flux magnitude |S| measured at cavity-B's center exceeds a threshold (signal vs noise floor) after a pulse is injected at cavity-A only

**Pulse-injection protocol**: a Gaussian pulse with width 50 timesteps, centered at timestep 100, injected at cavity-A's drive port. Cavity-B receives no drive — purely passive listener. This is a deliberate departure from the standard homo-pair drive protocol (which drives both); needs a small producer modification.

**Cipher dim regime per shape** (per `[[project_dimensional_progression_v2]]` and master.json `dimension` field):
- 1D: bent_linear, Linear (Dimer), linear (N=2 family)
- 2D: triangle, angular_triangle, fused_5_6_junction, vertex-lifted triangles (N=3 family)
- 3D: tetrahedron, octahedron, prism, bipyramid, antiprism (N=4-14 polyhedra)
- 4D: tesseract, 16-cell, 24-cell, 120-cell, 600-cell (master.json `dimension`="4D")
- 5D: 5D rotation variants (currently sparse; skip in T-17 v1)

**Honest-negative threshold**: if measured v_eff for a regime is within ±15% of c, the regime-dependent prediction is FALSIFIED for that regime. If v_eff < 0.5c for 3D shapes, something's wrong with method/sim (3D should match c by construction).

## Phase 1 — RUN NOW on existing data

Source: `data/results_test_jj_box2_producerfix/` 750 configs (all homo-pair, all 3D-regime shapes — octa, bicone, prism_7fold, prism_11fold, prism_13fold).

**Method caveat for Phase 1**: existing configs DRIVE BOTH cavities, not just A → B. So pulse-arrival timing is confounded by simultaneous reflection / re-radiation from cavity B. Work around:
- Use cross-correlation between cavity-A vertex traces and cavity-B vertex traces at low decoh setting (decoh ≈ 0.1, deep coherent)
- Time-domain Poynting flux at midpoint between cavities, peak position gives transit time
- Sign of Poynting (A→B vs B→A) tells us net energy flow direction

If Phase 1 returns v_eff ≈ c for all 3D-regime pairs, the methodology is validated AND the 3D prediction is confirmed.

If Phase 1 returns v_eff < c for any pair, EITHER (a) the dim-regime prediction is wrong (3D should be c) OR (b) the topology / coupling regime is suppressing effective speed independently of dim regime. Either is an interesting finding.

## Phase 2 — small new pair sweep for 1D, 2D, 4D

Sweep design (gated on T-13 pilot finishing first; BOX-2 capacity):

| Regime | Pair candidates | Configs | Notes |
|---|---|---|---|
| 1D | BentLinear 90° × BentLinear 90° (id 468 self-pair) | 3 topologies × 3 decoh = 9 | smallest test |
| 1D | BentLinear 120° × BentLinear 120° | 9 | confirms angle-invariance |
| 1D | Linear (Dimer) × Linear (Dimer) | 9 | base 1D |
| 2D | Equilateral Triangle × Equilateral Triangle | 9 | base 2D |
| 2D | Triangle lift=0.50 × Triangle lift=0.50 | 9 | distorted 2D |
| 4D | 16-cell rot=0° × 16-cell rot=0° (id 414 self-pair) | 9 | 4D polytope projection |
| 4D | Tesseract rot=0° × Tesseract rot=0° | 9 | 4D dual check |

Total: ~63 configs × 25 min/config @ 256³ × 16 workers = ~1.6 hours wallclock single box. Trivial.

## Honest-negative protections

**F1.** If Phase 1 returns v_eff ≠ c for 3D-regime homo-pairs, method has a bug. Halt and debug before Phase 2.

**F2.** If Phase 2 returns v_eff ≈ c for ALL regimes (no regime-dependence), the TLT dim-c-ladder is **falsified as a substrate-level physical prediction**. Reframe as classificational / interpretive only. Substantial finding either way.

**F3.** If Phase 2 returns intermediate values not matching any predicted c_dim (e.g. 1D gives 0.6c instead of 0.25c), the framework is *partially right* but the specific Fibonacci-pair-sum formula needs revision. Document the actual values for theory revision.

**F4.** 4D regime test may be inconclusive because predicted v > c can't manifest as literal first-arrival speed (Maxwell forbids). Look for anomalous phase velocity or negative group delay signatures instead.

**F5.** Phase 1 cross-correlation may be dominated by drive-injection asymmetry (per Thread 31 finding 30 honest negative). If so, Phase 2 single-cavity-driven test is the only clean methodology.

## What this would establish

**If T-17 confirms (1D ≈ c/4, 2D ≈ 5c/8, 3D ≈ c):**
- The TLT dimensional c-ladder is a **physically real prediction**, not just classification
- The cipher's dim-regime assignment per shape has direct physical consequences
- The 749 hit in the literature search is **a load-bearing constant**, not coincidence
- Patent-strategy implication: novel testable claim about dim-confined EM propagation

**If T-17 refutes:**
- TLT dim-c-ladder is interpretive/classificational only
- Cipher dim regime maps to fingerprint structure but NOT to substrate-level speed
- Falsification of one piece of the framework; remaining cipher claims unaffected
- Documents an honest negative; tightens the framework's testable surface

## Sources

- TLT theory: `project_prometheus/time_ledger_theory/tlt notes/theory/paper_sections_X_XI_XII.txt` (dimensional c-ladder)
- TLT paper revision: `project_prometheus/time_ledger_theory/research_papers/revisions/PAPER1_TLT_THEORY_REVISION_v3_DRAFT.txt` line 1383
- Speed of light research: `project_prometheus/time_ledger_theory/tlt research/research_studies/speed_of_light_research.txt`
- Engine v2 Poynting probe: `tpu_resim_engine_v2.py` (`poynting_vector_at`, `field_h_vector_at`)
- Existing 750-config pickle: `data/results_test_jj_box2_producerfix/`
- BOX-2 producer fix landed: `tests/lookup_findings/29_tracking_box2_producerfix_2026-05-14.md` (and surrounding)
- Memory: `[[project_c_ladder_per_cycle]]` — c-ladder canonical for d ≤ 3 (d ≥ 4 is from extrapolated formula, stale)
- Memory: `[[project_dimensional_progression_v2]]` — dim regime convention
- Memory: `[[gotcha_c_over_4r_heuristic_wrong]]` — F_TRUE table use (for drive seed in Phase 2)

## Cross-references

R-12 spiral metric (companion: spiral metric uses Compton frequency per shape; T-17 measures the propagation speed at those Compton-frequency-equivalent shapes), R-15 phase-vs-spiral angle reconciliation (T-17 provides the propagation-speed axis; R-15 provides the phase axis), T-13 (Phase 2 producer reuses T-13 patterns), T-14 (Phase 2 results inform T-14 alpha sweep design — if dim regime affects coupling speed, T-14 must control for it), `[[project_dimensional_recursion_paper]]` (Paper 2 publication path — T-17 would be a load-bearing empirical anchor).
