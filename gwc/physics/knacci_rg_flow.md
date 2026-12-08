---
name: knacci-rg-flow
description: "K-nacci ladder Wilsonian RG flow — symbolic derivation. Fixed points, scaling exponents, spiral pitch per meta-cycle K∈{2,3,5,8,13,21,34}. Outputs feed R-12 C_potential metric (spiral coordinates) and pre-register Test V meta-cycle selectivity predictions."
metadata:
  type: theory_derivation
  status: PRE_REGISTERED
  related_research: R-14
  feeds_into: R-12, R-15, T-14
---

## Scope

Symbolic derivation of the Wilsonian renormalization-group flow on the K-nacci ladder. **Purpose:** determine the spiral pitch of C_potential per meta-cycle K-arity, which R-12 then uses to formalize the spiral-metric on C_potential, which T-14 then uses to predict pair-coupling outcomes.

This is **theory work** (SymPy + Mathematica-style symbolic algebra) — no FDTD compute required for the derivation. Empirical validation comes from Test V (queued, ~30 min Hetzner), not from this work.

Per the [Test Description First] protocol: this document pre-registers predictions BEFORE the SymPy script runs. Findings doc will be written AFTER the derivation completes, comparing actual outputs to these predictions.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Derivation date | 2026-05-15 | this session |
| K-arity values | {2, 3, 5, 8, 13, 21, 34} | Fibonacci, project memory `[[project_meta_fibonacci_cycles]]` |
| Symbolic engine | SymPy | Python stdlib + sympy package |
| Output JSON | `physics/knacci_rg_flow_results.json` | this work |
| Cross-validation | Numerical eigenvalues at 16-digit precision | mpmath |
| Spiral mapping | logarithmic spiral r = r₀ · τ_K^(θ/2π) | candidate; alternative considered: Archimedean |

## Method — definitions

**K-nacci recurrence** — `x_{n+1} = x_n + x_{n−1} + ... + x_{n−K+1}` (sum of last K terms).

**Companion matrix** — K × K matrix encoding the recurrence as a linear map on the state-vector (x_n, x_{n−1}, ..., x_{n−K+1}). Top row is all 1s; subdiagonal is identity-shifted. Dominant eigenvalue = K-nacci constant τ_K.

**Characteristic polynomial** — det(M − λI) = λ^K − λ^{K−1} − λ^{K−2} − ... − λ − 1. Equivalent form: λ^K = Σ_{i=0}^{K−1} λ^i.

**Wilsonian block-spin transformation** — coarse-graining map B: state-space → state-space that aggregates K consecutive states into one composite state. RG fixed points are states invariant under B (modulo overall scale).

**Scaling exponents** — eigenvalues of the linearized RG flow near a fixed point. Relevant directions: |eigenvalue| > 1; irrelevant: |eigenvalue| < 1; marginal: = 1.

**Spiral pitch per K** — angular advance dθ per radial advance dr along the logarithmic spiral characterizing the K-arity flow. Mathematically: if r(θ) = r₀ · τ_K^(θ/2π), then pitch = ln(τ_K) / (2π). One full revolution increases r by factor τ_K.

**Spiral angle (coupling angle precursor)** — for two shapes A, B at radial positions r_A, r_B on a K-nacci spiral, the arc angle Δθ_AB = 2π · log_τ_K(r_B / r_A). This is the operational input to R-12 spiral metric.

## Pre-registered predictions (PROPHET section)

These are predictions made BEFORE running the derivation. If actual results disagree, that's a finding to write up.

**P1.** Dominant eigenvalue τ_K monotonically increases with K, approaching limit 2:
| K | predicted τ_K |
|---|---|
| 2 | 1.61803 |
| 3 | 1.83929 |
| 5 | 1.96595 |
| 8 | 1.99196 |
| 13 | 1.99975 |
| 21 | (NEW prediction) ≈ 1.99999... approaching 2 |
| 34 | ≈ 2.0 to 15+ decimal places |

**P2.** Subdominant eigenvalues of the K-nacci companion matrix are complex conjugate pairs (for K ≥ 3) with magnitude < 1. Their phase angles encode the spiral's secondary periodicity.

**P3.** Spiral pitch ln(τ_K) / (2π) values:
| K | pitch (rad/rev) |
|---|---|
| 2 | ln(φ)/(2π) ≈ 0.0766 |
| 3 | ln(τ₃)/(2π) ≈ 0.0970 |
| 5 | ≈ 0.1075 |
| 8 | ≈ 0.1099 |
| 13 | ≈ 0.1103 |

Pitch monotonically increases with K, approaches ln(2)/(2π) ≈ 0.1103 as K → ∞.

**P4.** Wilson RG block-spin transformation B at K=2: aggregates pairs of consecutive states. Fixed points satisfy B(x) = λ · x for some scaling factor λ. Predicted λ_fixed = τ_K (the K-nacci constant itself appears as the RG eigenvalue).

**P5.** Cross-K-arity coupling (Research Gap G-4): the RG flow from K=2 to K=3 (cell-layer → cluster-layer transition) corresponds to a discrete jump in spiral pitch (0.0766 → 0.0970, ratio 1.266). This jump is the "interface friction" between Layer-1 and Layer-2 architectures.

**P6.** Connection to Compton frequency (Section E2 of `questions.txt`): for a cavity mode at F_TRUE, the C_potential radial coordinate r = (F_TRUE / F_REF) where F_REF is some reference (cell-layer base resonance, ~1.5 GHz). The angular coordinate θ along the K-nacci spiral is determined by 2π · log_τ_K(r / r_0).

**P7.** Two shapes A and B at radii r_A, r_B couple with spiral Δθ_AB. Pre-registered coupling rule (to be tested in T-14):
- Δθ_AB = 0 (mod 2π) → constructive coupling (resonate)
- Δθ_AB = π (mod 2π) → destructive coupling (destruct)
- intermediate → partial mixing

**P8.** Extension prediction: K=21 and K=34 (Fibonacci numbers beyond 13) should produce τ values indistinguishable from 2 at 15-digit precision. This is the "device limit" — beyond K=8 (device-layer architectural target), additional K-arity gains diminishing returns. Architectural implication: nature stops at K≈8 because the spiral pitch ceiling is reached.

## Cross-validation steps

After SymPy outputs land:

1. Numerical eigenvalue computation via mpmath at 50-digit precision; compare against SymPy symbolic roots.
2. Wilson RG fixed point check: apply block-spin B to a random initial vector, iterate 100 times, verify convergence to predicted scaling factor.
3. Cross-reference with [[knacci_physical_interpretation]] which gives τ_K values to 5 digits; confirm match.
4. Sanity check P4 prediction against literature: this would replicate Kadanoff's 1966 RG construction for K=2 in a different basis. Cite Wilson 1971-1975 RG papers.

## Predictions to test empirically (gates T-14 design)

| Prediction | Tested by | Expected outcome |
|---|---|---|
| P1 (τ_K monotone → 2) | already known to 5 digits | confirm at 15 digits |
| P3 (spiral pitch values) | R-12 implementation | exact match to ~10⁻¹⁵ |
| P5 (pitch jump K=2→K=3) | Test V analysis | identify discontinuity in meta-cycle selectivity |
| P7 (coupling Δθ rule) | T-14 (629 configs) | constructive at Δθ=0; destructive at Δθ=π |
| P8 (K≥21 = 2) | math, not data | exact at machine precision |

## Honest-negative discipline

Per [[feedback_intellectual_honesty_first]]: this work could fail in several ways.

**Failure mode F1 — spiral isn't K-nacci-pitched.** Maybe C_potential follows a different spiral (Archimedean, Cornu, hyperbolic). If P3 doesn't match empirical pitch from Test V, we'd need to reconsider the spiral identification. **What we'd report:** the actual best-fit spiral form, with the derivation re-cast in that form.

**Failure mode F2 — block-spin doesn't converge.** If Wilson RG analysis on the K-nacci ladder doesn't admit clean fixed points (e.g. the recurrence is non-renormalizable in the Wilson sense), we can't extract scaling exponents this way. **What we'd report:** the non-convergence as a finding, and pursue alternative coarse-graining schemes.

**Failure mode F3 — extension predictions disagree with Fibonacci.** P8 assumes Fibonacci-indexed K. If τ_21, τ_34 don't match the predicted ≈2 to high precision, the Fibonacci assumption may be wrong. **What we'd report:** the K-indexing rule that actually applies.

**Failure mode F4 — coupling rule P7 wrong empirically.** T-14 might show no clean Δθ rule. **What we'd report:** the actual coupling-outcome surface (likely 2D in spiral Δθ × frequency compat), without committing to the predicted Δθ=0/π rule.

## Sources

- `[[project_meta_fibonacci_cycles]]` — Fibonacci-indexed K-arity convention
- `[[knacci_physical_interpretation]]` — physical interpretation of K-nacci as state-accumulation growth rate
- `[[project_circuit_cipher_qft_path_forward]]` — RG flow as the math layer GWC needs
- `[[gotcha_c_over_4r_heuristic_wrong]]` — F_TRUE values from cavity_eigenfrequencies.json
- Wilson, K.G. (1971-1975). Renormalization group papers. *Phys. Rev. B 4* (1971) + *Rev. Mod. Phys. 47* (1975).
- Kadanoff, L.P. (1966). "Scaling laws for Ising models near T_c." *Physics 2.6*: 263-272.
- `[[project_meta_fibonacci_cycles]]` and `[[project_c_ladder_per_cycle]]` — cycle/dimensional structure
- Section E (Coupling Angle Context) and Section F (K-nacci / RG-Flow Context) of `questions.txt`
- BIBLIOGRAPHY.md (citation map): `[ref:wilson-1971-rg]`, `[ref:kadanoff-1966-scaling]`, `[ref:wilson-1975-rg-modern]` — to be added when this work lands.

## Cross-references

`[[knacci_physical_interpretation]]` (the existing K-nacci physics doc this extends), `[[fibonacci_bands]]` (the cycle/dimension structure), `[[project_circuit_cipher_qft_path_forward]]` (the broader QFT path), R-12 in questions.txt (which uses R-14 output), T-14 in questions.txt (which uses R-12 output), Test V (`tests/test_v_description.md`) for empirical validation.
