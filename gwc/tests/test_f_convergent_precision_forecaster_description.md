---
name: test-f-convergent-precision-forecaster-description
description: "PRE-REGISTRATION (LOCKED before held-out data pull). F-CONVERGENT-PRECISION-FORECASTER: flips the φ-continued-fraction convergent ladder from a DEFENSIVE audit discriminator (classifies a sub-1% win as derived-structure vs genuine-external) into a FORWARD predictive tool. Hypothesis: given a cipher prediction expressed as a rational p/q under a stated K-nacci reading, the convergent rung of p/q determines an architecture-derived expected-precision band that can be FORECAST before the test is run. Validated predictively on a held-out test set NOT used to establish the ladder. Outcome-agnostic; construction-equality null = flat / random precision guess."
metadata:
  date: 2026-05-22
  task: "#68 Convergent ladder as a precision-forecaster"
  status: PRE-REGISTRATION LOCKED
  related:
    - "[[fibonacci-derivations-part2-2026-05-21]]"
    - "[[fibonacci-findings-synthesis-2026-05-21]]"
    - "CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md Part A8 / H6a"
    - "CIPHER_VS_CONVENTIONAL_BASELINES_2026-05-22.md §2 (convergent-bound classification)"
  discipline_anchors:
    - "[[feedback_let_the_data_speak]]"
    - "[[feedback_take_time_to_get_it_right]]"
    - "[[feedback_intellectual_honesty_first]]"
    - "[[feedback_falsifiers_are_direction_not_failure]]"
---

## 0. Motivation and the flip

The φ-continued-fraction convergent ladder was established by `FIBONACCI_DERIVATIONS_PART2_2026-05-21.md` Derivation 4 and locked as audit discriminator A8 / H6a. It has so far been used ONLY DEFENSIVELY: when a test reports a sub-1% precision win, the auditor checks whether that precision sits on a convergent rung; if YES, the win is re-classified `convergent-bounded` / DERIVED-STRUCTURE (precision is architecture, not an independent achievement), per `CIPHER_VS_CONVENTIONAL_BASELINES_2026-05-22.md` §2.

**The flip under test:** if a prediction's precision is *set* by which convergent rung its rational p/q sits on, then — given only the rational and its rung — one should be able to **FORECAST the expected precision band BEFORE running the test.** That would give the framework architecture-derived error bars: every cipher prediction would carry a built-in expected precision.

This pre-registration locks the forecaster rule, the held-out test set, and the verdict gate BEFORE any held-out precision is pulled into the scoring.

## 1. The forecaster rule (locked, cipher-native, not fitted)

**Inputs:** a cipher prediction expressed as a reduced rational `p/q` and its K-nacci reading `K` (K=2 → φ ladder; K=3 → τ ladder).

**Continued-fraction theory basis (Hardy & Wright Thm 171; Hurwitz 1891):** a convergent `h_n/k_n` of an irrational α is its best rational approximation under denominator `k_n`, with error `|h_n/k_n − α| ≈ 1/(k_n·k_{n+1})`. For α=φ the convergent denominators are the Fibonacci numbers `{1,2,3,5,8,13,21,34,55,89,...}` and the relative-error ladder is `{38.2, 23.6, 7.29, 3.01, 1.115, 0.431, 0.164, 0.0627, 0.0239, 0.00914, ...}%`.

**RULE F (locked):**
1. Reduce p/q. Take the reduced denominator `q`.
2. Compute `rung = fib_rung(q)` = the index of the largest Fibonacci number ≤ q (K=2); for K=3 use τ-convergent denominators `{1,6,25,56,...}`.
3. Emit `forecast_band = relative-error of the convergent at that rung` (the φ- or τ-ladder value above).
4. If p/q is *itself* a convergent of the operative constant, mark `ON-RUNG` (rule applies cleanly). If not, mark `OFF-RUNG` — RULE F still emits the q-driven band, but OFF-RUNG predictions are flagged: the convergent theory bounds approximation to the *nearest rational*, NOT to the *physical target*.
5. Composite / non-rational readings (e.g. τ³ cube, φ²/2) have no single p/q → forecaster emits `N/A`.

This rule is keyed entirely off the K-nacci / convergent denominator structure. No free parameter is fitted. The band is computable from `q` alone before any measurement.

## 2. Held-out test set (locked)

The 4 marquees that ESTABLISHED the ladder (F-TRITON-HELION 7/5, T1.4 Cabibbo, T3.2 Weinberg, T1.2/3 GMO) are EXCLUDED — they are training data. The held-out set is cipher test results that (a) were NOT used to build the ladder and (b) carry a cipher prediction expressed as a rational with a measured precision:

| ID | Cipher rational | K | Source report |
|---|---|---|---|
| H1 | F-QUARK-SPIN \|Δu/Δd\| = 13/7 | K=3 | test_f_quark_spin_depth_2026-05-21.md |
| H2 | F-MUONIC ⁴He/³He = 1+2/21 = 23/21 | K=2 | test_f_muonic_cross_nucleus_systematics_2026-05-21.md |
| H3 | F-QUARK-SPIN P2 \|μ_Σ⁻/μ_Σ⁺\| = 7/17 | K=3 | test_f_quark_spin_depth_2026-05-21.md |
| H4 | F-EXOTIC Z_b/Z_c baseline-ratio ≈ 2.68 (268/100) | K=4 comp | test_f_exotic_hadrons_k_composite_2026-05-21.md |
| H5 | F-MUONIC D/H substrate = 1/1 | K=2 | test_f_muonic_cross_nucleus_systematics_2026-05-21.md |

Non-rational held-out readings noted but scored `N/A` (forecaster does not claim them): F-MUONIC ³He/H τ³ cube; F-NUCLEON deuteron D-state 1/13 has no published single-number precision (only band membership) → excluded from scoring.

## 3. Verdict gate (locked)

For each held-out prediction: FORECAST the band from RULE F, THEN compare to the actual measured precision. A forecast **HIT** = actual precision falls within `[forecast/10, forecast×10]` (one order-of-magnitude tolerance — generous, because the claim is "architecture-derived error BAR", not exact precision).

**Construction-equality null:** a flat-guess forecaster that emits the same precision (median of the 4 marquee precisions) for every prediction, scored identically. Also: Pearson r between log(forecast) and log(actual) across the held-out set.

- **VALIDATED** — forecaster ≥ 4/5 hits AND beats flat-null by ≥ 2 hits AND log-log r ≥ +0.6. The framework gains genuine architecture-derived error bars.
- **INTERMEDIATE** — forecaster 3/5 hits OR beats flat-null by exactly 1 with r ≥ +0.3. Partial forward signal.
- **HONEST_NEG** — forecaster ≤ 2/5 hits OR does not beat the flat-null OR r < +0.3. The convergent ladder is a post-hoc classification, not a forward predictive tool.

Outcome-agnostic: the test is run to find out which, not to confirm either.

## 4. Honest reservation pre-registered

A known logical hazard (already flagged in `CIPHER_VS_CONVENTIONAL_BASELINES_2026-05-22.md` §2.1): convergent theory bounds how well p/q approximates *the nearest rational*; it does NOT bound how a *physical measurement* lands relative to p/q. The 4 marquees may match the ladder only because they were *selected* (post-hoc) for landing near a rung. If so, the held-out set — never selected for rung-proximity — will scatter, and the verdict will be HONEST_NEG. The pre-registration explicitly anticipates this and treats it as the informative outcome.

## Status

**PRE-REGISTRATION LOCKED 2026-05-22.** Forecaster RULE F, held-out set H1–H5, and verdict gate fixed before held-out precisions entered the scoring computation. Execution report: `external_research/test_f_convergent_precision_forecaster_2026-05-22.md`.
