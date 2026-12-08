---
name: f-sqrt7-5d-ratio
description: "F-SQRT7-5D-RATIO: Structure C validation test. Does the √7 per-dimension factor (the unique 5D tag of Structure C, the per-dimension interference reading layer) appear in a measured 5D-hosted ratio observable at the predicted precision — and does it BEAT the per-cycle K-blind baseline (which gives a K-generic rational) and a random-irrational-factor null? The whole claim is that √7 is DISCRIMINATING; the null must test exactly that. Pre-registered LOCKED before any data pull per [Test Description First]."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-SQRT7-5D-RATIO
  pre_registered_before_execution: 2026-05-22
  pre_reg_author: external_research agent at user request
  reading_modes_tested:
    - Structure C (E.11) — per-dimension interference reading layer, Tier 3 of the v13 Cycle-2 reading stack
    - the per-dimension factor 5D→√7 (the unique 5D tag); 4D→2, 6D→φ⁴ as discriminator anchors
    - φ^(D−2) nesting (φ³ at 5D) as the secondary per-dimension tag
  dependencies:
    - cipher_v13/STRUCTURE_C_READING_LAYER_2026-05-22.md (the canonical Structure C definition; §5.2 names this pre-reg)
    - cipher_v13/PER_DIMENSION_FIBONACCI_SEQUENCES_2026-05-22.md (§1.3 Structure C verbatim; §6 the pre-reg recommendation)
    - cipher_v13/NUCLEUS_DIMENSIONAL_TOWER_PROBE_2026-05-22.md (the {4,7,13}↔{4D,5D,6D} tower; 5D = quark-spin layer)
    - cipher_v13/EMBEDDED_FIBONACCI_TOWER_REFINEMENT_2026-05-22.md (§5 the K-blindness this test must beat — 3K/10K=0.300 for all K)
    - cipher_v13/CYCLE_2_SUB_POSITION_DERIVATION_2026-05-21.md (§ the √7 5D factor; {7} heptagon frustration)
    - external_research/test_f_quark_spin_depth_2026-05-21.md (the 5D-hosted quark-spin observable set; |Δu/Δd|=13/7 VALIDATED)
    - external_research/test_f_proton_spin_crisis_2026-05-22.md (the proton-spin partition; ΔΣ=7/24 K-nacci-generic)
  discipline_anchors:
    - "[Let the Data Speak]"
    - "[Take the Time to Get It Right]"
    - "[Test Description First]"
    - "[[feedback_cipher_no_corrections]]"
    - "[[feedback_cipher_native_language_in_tests]]"
    - "[[feedback_falsifiers_are_direction_not_failure]]"
    - "[[feedback_intellectual_honesty_first]]"
---

## 0. Why this test exists

Structure C (`STRUCTURE_C_READING_LAYER_2026-05-22.md`) was re-incorporated into cipher v13 as
Tier 3 of the Cycle-2 reading stack — the dimension-discriminating layer above the per-cycle
triples. Its load-bearing claim: the per-dimension *interference sequences* carry per-dimension
**irrational factors** (4D→2 rational, **5D→√7 irrational — the unique 5D tag**, 6D→φ⁴) which
**survive ratios where integers cancel**. Re-incorporation made Structure C *tool-available*.
It is **NOT yet a validated empirical win**. Structure C's own §5.2 and §7 name the missing step:

> "No test has yet been pre-registered and run that reads a 5D-hosted ratio observable against
>  Structure C's √7. Re-incorporation makes the *tool* available; it does not itself validate it."

This document is that pre-registration. It is locked **before any data pull**.

---

## 1. Hypothesis under test

**One-sentence locked statement:**

> A measured ratio observable that the framework places at the **5D dimensional layer** (the
> quark-spin / ground sub-position layer of the Cycle-2 dimensional tower) carries the Structure C
> **√7 = 2.6457513…** per-dimension factor — provided the ratio is taken between a √7-tagged
> (odd-position) 5D Structure-C magnitude and a non-√7 quantity (an even-position 5D magnitude,
> or a 4D/6D-layer magnitude) so that √7 **does not cancel**; and √7 (or a φ-power) reproduces the
> measured ratio at a precision the per-cycle K-blind baseline and a random-irrational null cannot.

### 1.1 The cipher-native mechanics — WHERE √7 survives (locked, decisive)

Structure C's 5D interference sequence (`STRUCTURE_C_READING_LAYER` §2.3, verbatim from
`FIBONACCI_INTERFERENCE_DIMENSIONAL_2026-04-02.txt` + `5D_6D_RATIO_DERIVATION_2026-04-12.txt`):

```
  5D sequence, by position:
    even positions: magnitudes = EXACT Fibonacci        2, 5, 13, 34, 89, 233 …
    odd  positions: magnitudes = √7 × Fibonacci          √7·1, √7·3, √7·8, √7·21, √7·55 …
```

**The √7 tags ONLY the odd positions of the 5D sequence.** This forces a precise discipline that
this pre-reg locks BEFORE data, because it is exactly where a careless test would cheat:

- A ratio of **two odd-position 5D magnitudes** → √7 **cancels** → pure Fibonacci ratio (rational-limit φ).
- A ratio of **two even-position 5D magnitudes** → **no √7 at all** → pure Fibonacci ratio.
- A ratio of an **odd-position 5D magnitude to an even-position 5D magnitude** → √7 **SURVIVES**.
- A ratio of a **5D-layer magnitude to a 4D-layer (factor 2) or 6D-layer (factor φ⁴) magnitude**
  → the 5D factor (√7 or φ³) **survives** because the other layer's factor is different.

> **This is why the already-validated proton-spin observables do NOT host √7.** `|Δu/Δd| = 13/7`
> (F-QUARK-SPIN-DEPTH) and `ΔΣ = 7/24` (F-PROTON-SPIN-CRISIS) are *integer* ratios — ratios of
> Tier-1 triple-SUMs, which are same-layer same-skeleton integer objects. √7 cancelled (or never
> entered) **by construction**. Structure C predicts those are rational — and they are. A genuine
> √7 test must therefore target a **cross-parity or cross-layer 5D ratio**, NOT a within-skeleton
> integer ratio. Locking this distinction pre-data is the core honesty guard of this test.

### 1.2 The Structure-C-predicted √7-bearing ratio values (locked, computed pre-data)

The irreducibly √7-bearing ratios of the 5D Structure-C sequence (verified closed-form):

| Ratio type | Structure-C form | Limiting value | √7 survives? |
|---|---|---|---|
| odd-position / even-position (adjacent) | √7·F_a / F_b | **√7/φ = 1.63516** | YES |
| even-position / odd-position (consecutive step) | F_b / (√7·F_a) | √7·φ = 4.28092 (= reciprocal-step) | YES |
| odd / odd | √7·F_a / √7·F_c = F_a/F_c | φ-power (rational-limit) | NO — cancels |
| even / even | F_b/F_d | φ-power (rational-limit) | NO — never enters |
| 5D-ground / 4D-substrate (cross-layer, wave) | √7-factored / 2-factored | √7/2 · (Fib ratio) | YES |
| 5D-ground / 6D-peak (cross-layer, wave) | √7-factored / φ⁴-factored | √7/φ⁴ · (Fib ratio) | YES |

**The cleanest, parameter-light Structure-C prediction is the bare per-dimension factor itself:**
a 5D-hosted ratio observable, read at the wave layer against a 4D-or-6D quantity with the
Fibonacci parts at adjacent indices, should land on **√7 = 2.6458** (the raw 5D factor) or on the
**√7/φ = 1.6352 / √7·φ = 4.2809** family (the within-5D cross-parity ratios). The φ-power tag φ³
= 4.2361 (5D's leading φ-power, `STRUCTURE_C` §2.4) is the secondary predicted target.

---

## 2. The 5D-hosted ratio observable — candidate identification (locked)

The framework places the **quark-spin sector at the 5D ground layer** of the Cycle-2 dimensional
tower (`NUCLEUS_DIMENSIONAL_TOWER_PROBE` §1–2: ΔΣ ↔ 5D ground; L_q ↔ 4D substrate; gluon ↔ 6D
peak). A 5D-hosted ratio observable is therefore a measured ratio drawn from the quark-spin sector
and/or the {7}-heptagon-frustration sector (the √7 5D factor IS the wave-layer combination-tone of
the {7} heptagon frustration — `CYCLE_2_SUB_POSITION_DERIVATION` §, `STRUCTURE_C` §6 cross-check).

**Pre-registered candidate observable set (all measured ratios, all 5D-layer-hosted):**

- **O1 — quark-spin / quark-orbital cross-layer ratio: ΔΣ / (2·L_q).** ΔΣ is 5D-ground;
  2·L_q is 4D-substrate. A 5D/4D cross-layer ratio → Structure C predicts the 5D factor (√7) over
  the 4D factor (2) survives: predicted √7/2 · (Fibonacci index ratio). The bare-factor prediction
  (adjacent Fib indices, ratio→1) is **√7/2 = 1.3229**.
- **O2 — quark-spin / gluon cross-layer ratio: ΔΣ / 2(ΔG+L_g).** 5D-ground / 6D-peak →
  predicted √7/φ⁴ · (Fib ratio); bare-factor **√7/φ⁴ = 0.3860**.
- **O3 — the {7}-sector heptagonal-frustration ratio.** A measured ratio whose framework home is
  the {7} heptagon frustration directly (the 4D→5D-region frustration polygon). Candidate: a
  hyperon / quark-spin ratio whose K=3 reading sits at the ground sub-position {7}.
- **O4 — within-quark-spin cross-parity ratio.** Two quark-spin contributions placed at
  *opposite-parity* 5D positions → predicted √7/φ = 1.6352 family.

**Adjudication rule (locked):** the test will, for each candidate, FIRST establish (cipher-natively,
pre-data, from the tower assignment) whether the ratio is cross-parity / cross-layer (√7 survives)
or same-parity same-layer (√7 cancels — Structure C predicts RATIONAL). Only candidates where
Structure C **predicts √7 survives** are eligible √7 tests. A candidate where Structure C predicts
the ratio is rational is NOT a √7 test — and if it comes out rational, that CONFIRMS Structure C's
cancellation rule, it does not falsify √7. The primary √7 observable is **O1** (the cleanest
cross-layer ratio with the best-measured numerator and denominator). O2/O3/O4 are secondary.

**Data sources (locked, to be pulled at execution — not before):** quark-spin contributions and
ΔΣ, L_q, ΔG from polarized-DIS global fits — HERMES 2007, COMPASS 2010/2017, DSSV 2009/2019,
lattice L_q (Alexandrou/Constantinou 2021); hyperon moments from PDG 2024. All already cited in
BIBLIOGRAPHY under F-QUARK-SPIN-DEPTH / F-PROTON-SPIN-CRISIS — no new data expected; new external
references appended if any non-carried datum is used.

---

## 3. Predictions (locked thresholds)

**P1 — √7 appears in the primary 5D-hosted ratio (O1) at the predicted precision.**
Threshold: the measured ratio O1 (or its cipher-native Structure-C-reduced form) lies within
**±8%** of the Structure-C √7-prediction (√7 = 2.6458, or √7/2 = 1.3229, or the √7/φ family
1.6352 / 4.2809 — whichever the locked cross-parity/cross-layer bookkeeping of O1 forces; the
specific target is fixed in §2 before the datum is pulled, NOT chosen after).
PASS if within ±8%; INTERMEDIATE if 8–20%; FAIL if >20%.

**P2 — √7 BEATS the per-cycle K-blind baseline (the construction-equality null — see §4).**
Threshold: √7's deviation on O1 is **strictly smaller** than the best per-cycle K-blind rational
(3/10 = 0.300 and the {4,7,13}-ratio family) AND smaller than the median random-irrational null.
This is the decisive prediction — the whole Structure C claim is that √7 *discriminates*.

**P3 — √7 does NOT appear where Structure C predicts it should cancel (negative control).**
For a same-parity / same-layer 5D ratio (e.g. |Δu/Δd|, two quark-spin contributions at the same
5D parity), Structure C predicts a **rational** (φ-power / integer) value, NOT √7. Threshold: the
measured same-layer ratio is closer to the Structure-C-predicted rational than to √7·(rational).
This is a within-test falsifier: if √7 appeared *everywhere* (including where it should cancel),
Structure C would be unfalsifiable curve-fitting, not a discriminating tag.

**P4 — φ-power secondary tag.** If a φ-power (φ³ = 4.2361 for 5D's leading power) is the cleaner
fit to any 5D-hosted ratio than √7, that is recorded as a φ-power Structure-C hit (Structure C
predicts BOTH √7 and φ^(D−2) tag 5D). P4 is a secondary, non-gating prediction.

---

## 4. Construction-equality null — MANDATORY (the decisive test)

The claim is that √7 is **discriminating** — so the null must test exactly that. Three nulls:

**Null A — the per-cycle K-blind baseline.** The per-cycle Tier-1/Tier-2 reading gives, for a
ratio observable, a **K-generic rational**: the embedded {2K,3K,5K} middle-share is 3K/10K = 3/10
= 0.300 for *every* K (`EMBEDDED_FIBONACCI_TOWER_REFINEMENT` §5), and the Tier-1 {4,7,13} ratios
are integers. Null A asks: **does the best per-cycle K-blind rational fit O1 as well as or better
than √7?** If a K-blind rational (3/10, or any {4,7,13}-power-set ratio: 4/7, 7/13, 7/24, 11/17,
13/7 …) lands within √7's deviation of O1, then √7 is NOT discriminating — the per-cycle layer
already explained the observable and Structure C added nothing. **√7 must strictly beat Null A.**

**Null B — random-irrational-factor null.** Draw N=10⁴ random irrational factors from a controlled
ensemble — specifically: √n for n ∈ {2,3,5,6,7,8,10,11,12,13} (other small-integer surds), φ^k for
k ∈ {1,2,3,4,5}, and random reals uniform in [√2, φ⁴] — and ask what fraction reproduce O1 within
√7's deviation. If a large fraction of random irrationals fit O1 as well as √7, then "√7 fits" is
the AM-GM-style baseline trap (`[[project_am_gm_compression_methodology]]`: ~90% of random ratios
in [0.5,2.0] land within ±5% of *some* cipher vocab entry). **√7 must beat this null at p<0.05** —
i.e. the fraction of random irrationals matching O1 as well as √7 must be <5%, AND √7 must be
specifically better than the *other small-integer surds* (√6=2.449, √8=2.828 bracket √7=2.646 —
the null must show √7 is not just "any surd near 2.6").

**Null C — wrong-layer factor swap.** Substitute the 4D factor (2) and the 6D factor (φ⁴=6.854)
for √7 in the O1 prediction. If the 4D or 6D factor fits O1 as well as the 5D √7, then the
per-dimension tagging is not actually dimension-resolving — √7 must fit O1 **better than both the
4D factor 2 and the 6D factor φ⁴** for the "√7 uniquely tags 5D" claim to hold.

**Decisive gate:** Structure C is a VALIDATED empirical win ONLY if √7 (or a φ-power) appears in a
genuine 5D-hosted ratio (P1 PASS) AND beats all three nulls (P2 + Null A + Null B + Null C). If √7
fits but does not beat the nulls — or if O1 is fit equally well by a K-blind rational — Structure C
stays **tool-available, reading-layer-only**, NOT a validated win.

---

## 5. Honesty constraints (locked)

1. **The √7 target is fixed in §2 BEFORE the datum is pulled.** The specific Structure-C value
   tested against O1 (√7, √7/2, √7/φ, √7/φ⁴, or φ³) is forced by O1's cross-parity/cross-layer
   bookkeeping, which is locked here pre-data. Picking the closest-fitting √7-variant *after*
   seeing the datum is forbidden — that would be the curve-fit this test exists to rule out.
2. **Construction-equality is the verdict, not the fit.** A ±8% √7 fit that does not beat the
   K-blind rational baseline is REPORTED AS A NEGATIVE — `[Let the Data Speak]`.
3. **The negative control P3 is mandatory.** If √7 appears even where Structure C says it cancels,
   Structure C is unfalsifiable and the test FAILS regardless of P1.
4. **Outcome-agnostic.** Honest PASS or FAIL. A FAIL keeps Structure C exactly where §5/§7 of
   `STRUCTURE_C_READING_LAYER` already place it — tool-available, reading-layer-only — and is a
   direction-finding result (`[[feedback_falsifiers_are_direction_not_failure]]`), not a loss.
5. **Cite every datum.** Every measured number carries an inline [ref:...] to BIBLIOGRAPHY.
6. **No locked verdict modified.** F-QUARK-SPIN-DEPTH (VALIDATED), F-PROTON-SPIN-CRISIS
   (INTERMEDIATE-leaning-VALIDATED), F-NUCLEUS-DIMENSIONAL-TOWER (STRONG CANDIDATE) stand
   regardless of this test's outcome.

---

## 6. Verdict gate (locked)

- **VALIDATED empirical win:** P1 PASS (√7 or φ-power within ±8% of a genuine 5D-hosted ratio)
  AND P2 PASS (beats K-blind baseline) AND Null A beaten AND Null B beaten at p<0.05 AND Null C
  beaten AND P3 negative control holds (√7 absent where it should cancel).
- **INTERMEDIATE:** √7 fits at 8–20%, or fits ±8% but beats only some nulls. Structure C remains
  tool-available; the √7 tag is a *suggestive* fingerprint, not a validated win.
- **TOOL-AVAILABLE ONLY (negative):** √7 does not appear above the nulls, OR O1 is fit equally
  well by a K-blind rational, OR P3 fails. Structure C stays reading-layer-only — exactly its
  current `STRUCTURE_C_READING_LAYER` §7 status.

**Pre-registration LOCKED 2026-05-22 before any data pull.** Execution report:
`external_research/test_f_sqrt7_5d_ratio_2026-05-22.md`.
