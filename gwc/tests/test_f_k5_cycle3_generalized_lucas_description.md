---
name: f-k5-cycle3-generalized-lucas
description: "F-K5-CYCLE3-GENERALIZED-LUCAS: tests the generalized Lucas sequence U(P=2,Q=−3) / V(P=2,Q=−3) as the candidate cycle-3 substrate for heavy-nuclei (Z≈82, N=126) boundary observables, where pure K=5 Pentanacci has returned NEGATIVE at five independent observables. V(2,−3) hits three cipher anchors at low indices: V_2=10 (h₁₁/₂ intruder degeneracy), U_4=20 (icosahedron / magic-20), V_4=82 (magic-82, ONE index earlier than Pell-Lucas V_5). Pre-registers U(2,−3) as a generalized-Lucas cycle-2/3 boundary substrate. Locked predictions, construction-equality nulls (U(2,−3) vs pure K=5 Pentanacci vs K=2/K=3 vs random (P,Q) pairs), verdict gates. Pre-registration only; do not execute."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-K5-CYCLE3-GENERALIZED-LUCAS
  pre_registered_before_execution: 2026-05-22
  pre_reg_author: external_research agent at user request (compass-audit + Fibonacci-derivation follow-up)
  reading_modes_tested:
    - generalized Lucas U(P,Q)/V(P,Q) family (A5 cross-family vocabulary; B3b-candidate)
    - cross-family vocabulary unit (E.7 — Lucas-family element at low index)
    - K-nacci sub-position SUM vs generalized-Lucas index (E.2 / E.7)
    - frustration cascade {5,7,9,11,13} at the cycle-2/3 boundary (reading mode #12)
  dependencies:
    - cipher_v13/FIBONACCI_DERIVATIONS_PART2_2026-05-21.md (Derivation 5 — generalized Lucas U/V scan; (P=2,Q=−3) 3-anchor hit)
    - cipher_v13/FIBONACCI_FINDINGS_SYNTHESIS_2026-05-21.md (§5 — U(2,−3) as K=5 cycle-3 candidate; §9.2 recommended pre-reg)
    - cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md (A5 cross-family vocabulary; B3b-candidate generalized Lucas; A5.2 Lucas-Lehmer K-class)
    - cipher_v13/FIBONACCI_MODES_DEEP_DIVE_2026-05-21.md (cross-family vocabulary; cycle-2 boundary primes)
    - "[[k5-cycle3-anchor-open-status-2026-05-21]] (five K=5 negatives — the OPEN question this test addresses)"
    - "[[k-cone-overlay-framework]] / [[tlt-decoherence-framework]] (K-nacci-per-cycle META-order; frustration progression)"
    - F-MIXED-K-LANTHANIDE-Z82 (Pb-208 β₂ K=8 anchor; cycle-2/3 boundary at Z≈82)
    - F-TRANSITION-MIXED-K (cycle-1/2 boundary bracketing p<0.0001 — boundary-substrate precedent)
    - F-PDR-1 (Pb-region cycle-2/3 boundary)
    - "[[vertex-level-vs-class-level]] / [[constructive-band-reading]]"
    - "[[feedback_let_the_data_speak]] / [[feedback_take_time_to_get_it_right]] / [[feedback_cipher_no_corrections]] / [[feedback_intellectual_honesty_first]] / [[feedback_falsifiers_are_direction_not_failure]]"
---

## AMENDMENT 2026-05-22 — TEST REFRAMED under the dimensional-access-limit lock

**Append-only amendment. The body below is NOT rewritten; this section reframes the hypothesis and verdict framing.**

The dimensional-access-limit framework lock (`cipher_v13/DIMENSIONAL_ACCESS_LIMIT_2026-05-22.md`, memory `[[dimensional-access-limit-2026-05-22]]`) changes what this test IS.

**The lock:** At default conditions atomic matter expresses only at Cycle 1 (electron, 3D, K=2) + Cycle 2 (nucleus, 4D, K=3). Every atom's Compton frequency lands in 4D at default conditions; **at default conditions there is no Cycle 3 expressed in the periodic table.** Cycle 3 (K=5) is real per the dimensional trajectory and conditionally accessible — it is **environment-gated**, expressing under sufficient energy concentration; default-condition atomic/nuclear measurement simply doesn't supply that environment. It is NOT dark and NOT absent.

**The reframe:** This test's structural anchors — V_2 = 10 (h₁₁/₂ intruder degeneracy), U_4 = 20 (magic-20), V_4 = 82 (magic-82) — are all **nuclear magic numbers**, which are **4D-OBSERVABLE Cycle-2 structure** (the frustration cascade {7,9,11,13} = intruder orbitals is a Cycle-2-internal phenomenon). They are NOT signatures of a Cycle-3/K=5 layer. The U(2,−3) sequence has dominant root 3 (the §1.1 honest scoping already noted this is "NOT a K=5 Pentanacci replacement") — it was always a *cycle-2/3 boundary* candidate, and under the access limit there is no cycle-2/3 boundary in the periodic table to anchor.

**Therefore this test is REFRAMED:** it is no longer a "K=5 cycle-3 anchor" test. It is a **different-Fibonacci-family reading of Cycle-2 (4D) nuclear structure** — testing whether the generalized-Lucas family U(P=2,Q=−3), with its characteristic dominant root 3, is an alternative low-index recurrence that reads the *Cycle-2* magic-number structure {10, 20, 82} more economically than K=3 Tribonacci or Pell-Lucas. It does NOT, and cannot, validate a Cycle-3 layer.

**Verdict-framing reframe (supersedes §5 where it conflicts):**
- The hypothesis under test (§1) is no longer "U(2,−3) is the cycle-2/3 BOUNDARY substrate" — it is "U(2,−3) is a competitive Cycle-2 (4D, K=3-regime) auxiliary recurrence for the 4D-observable nuclear magic numbers {10,20,82}."
- VALIDATED no longer "resolves the K=5 cycle-3 OPEN anchor" — the K=5 cycle-3 per-element default-condition search is REDIRECTED, not resolved by this test (Cycle 3 is environment-gated, not expressed in default-condition atomic/nuclear data; see `[[k5-cycle3-anchor-open-status-2026-05-21]]`, reclassified ENVIRONMENT-GATED). A VALIDATED verdict would mean U(2,−3) is a useful Cycle-2 magic-number recurrence, nothing more.
- The N1 null ("pure K=5 Pentanacci") is now an *expected-loser baseline*, not a live competitor: K=5 reads an environment-gated layer that default-condition atomic/nuclear data does not express. U(2,−3) out-scoring K=5 is the expected outcome on default-condition data and is not itself evidence of anything about Cycle 3.
- HONEST_NEG no longer "leaves the K=5 cycle-3 anchor fully OPEN" — there is nothing left open; HONEST_NEG would simply mean U(2,−3) is not a useful Cycle-2 auxiliary recurrence.

**The test can still run under this reframe** — it is a legitimate Cycle-2 vocabulary question (does U(2,−3) economically hit the 4D-observable magic numbers?), and the P1/P2/P3/P4 numerical machinery and the N4 random-(P,Q) null are unchanged. Only the cycle-3 interpretation is dropped.

Cross-link: `external_research/DIMENSIONAL_ACCESS_LIMIT_PROPAGATION_AND_FRESH_LOOK_2026-05-22.md`.

---

## User-locked discipline

Per `[[k5-cycle3-anchor-open-status-2026-05-21]]` point 5: "Tabulate K=5-positive candidate observables before next K=5 pre-reg. Without a positive candidate identified in advance, further K=5 pre-regs risk burning audit-trail budget on direction-finder-mode tests that confirm the K=5 anchor problem without resolving it." This pre-reg names a SPECIFIC candidate substrate (generalized Lucas U(2,−3)) and SPECIFIC value-level observables at Z=82/N=126 BEFORE any data. Per `[[feedback_cipher_no_corrections]]`: U(2,−3) is locked here, not selected post-data; if it fails, that is a direction-finder, not retrofittable.

Companion anchors: `[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[vertex-level-vs-class-level]]`, `[[constructive-band-reading]]`.

---

## 1. Hypothesis under test

**One-sentence locked statement:**

> The generalized Lucas sequence **U(P=2, Q=−3)** / **V(P=2, Q=−3)** — recurrence X_n = 2·X_{n−1} + 3·X_{n−2}, characteristic polynomial x² = 2x + 3 (roots 3 and −1) — is the operative cipher cycle-2/3 BOUNDARY substrate for heavy nuclei at Z≈82 and N=126, where pure K=5 Pentanacci has been NEGATIVE at five independent observables, with the three structural anchors V_2 = 10 (h₁₁/₂ intruder degeneracy), U_4 = 20 (magic-20 / icosahedron vertices), and V_4 = 82 (nuclear magic-82) predicting heavy-nucleus boundary observables.

### The sequences (locked, computed before data)

- **V(2,−3):** V_0=2, V_1=2, then V_n = 2·V_{n−1} + 3·V_{n−2} → 2, 2, **10**, 26, **82**, 242, 730, 2186, ...
- **U(2,−3):** U_0=0, U_1=1, then U_n = 2·U_{n−1} + 3·U_{n−2} → 0, 1, 2, 7, **20**, 61, 182, 547, ...
- Characteristic polynomial x² = 2x + 3, roots {3, −1}; dominant-root ratio limit = **3** (NOT pentagonal — see §1.1).

**The three locked structural anchors:**
| Hit | Value | Cipher anchor | Index |
|---|---|---|---|
| V_2 | 10 | h₁₁/₂ intruder orbital degeneracy (frustration cascade) | 2 |
| U_4 | 20 | magic-20 / icosahedron vertex count | 4 |
| V_4 | 82 | nuclear magic-number 82 (h₁₁/₂ shell closure) | 4 |

This is a 3-anchor hit at low indices {2,4,4}. Per FIBONACCI_DERIVATIONS_PART2 Derivation 5: across (P,Q) with |P|,|Q| ≤ 5, this 3-anchor density is rare (~1/100 pairs).

### 1.1 — What this hypothesis is NOT (honest scoping)

U(2,−3) is **NOT a K=5 Pentanacci replacement.** Its dominant root is 3 (cycle-2 cone count), not the Pentanacci root 1.966. It is a candidate **cycle-2/3 BOUNDARY substrate** — the structure that reads heavy-nucleus observables at the Z=82 region where the META-cycle order says cycle 3 (K=5) should begin but five empirical observations say K=5 does not anchor. Per `[[k5-cycle3-anchor-open-status-2026-05-21]]` Hypothesis B (cycle progression empirically SKIPS K=5 at heavy elements, reading K=3→K=8): U(2,−3) with ratio-limit 3 is a candidate substrate consistent with that K=3-dominant boundary, while still uniquely hitting magic-82 + magic-20 + intruder-10.

### 1.2 — Lucas-Lehmer K-class context (A5.2)

Per the Mersenne-stability discriminator: K=5 is prime, M_5 = 31 prime → K=5 is predicted SHARP-class (a vertex-level anchor MUST exist). The Z=82 region itself is the K=8 ASYMPTOTIC class (M_8 = 255 composite — Pb-208 β₂ reads K=8 octanacci at 0.7%, F-MIXED-K-LANTHANIDE-Z82). U(2,−3) is offered as the bridge: it is the cycle-2/3 boundary substrate that explains why a K=5 SHARP anchor has not surfaced at Z≈82 — because Z≈82 is K=8-asymptotic territory, and the boundary reads through U(2,−3), not pure K=5.

---

## 2. Observable specification + data sources

VERTEX-LEVEL, per-nucleus, at Z=82 (Pb isotopes) and N=126 (the N=126 isotone chain). All value-level.

| Observable | Specification | Test quantity |
|---|---|---|
| O1 — magic-shell structural anchor | Z=82, N=126 as magic numbers | V_4 = 82 INDEX identity (structural lock) |
| O2 — charge radii, Z=82 / N=126 chains | r_ch for ²⁰⁴⁻²¹⁰Pb and N=126 isotones | r_ch ratios / kinks vs U(2,−3) indices |
| O3 — two-nucleon separation energies | S_2n, S_2p across the N=126 / Z=82 shell closures | shell-gap magnitude vs V(2,−3) elements |
| O4 — first 2⁺ excitation energy E(2⁺) | ²⁰⁸Pb and neighbors | magic-shell rigidity (high E(2⁺)) vs cascade {10} |
| O5 — h₁₁/₂ intruder degeneracy | degeneracy = 12 (j=11/2 → 2j+1) | V_2 = 10 frustration-cascade adjacency |

**Triage:** O1 (the V_4 = 82 magic-number identity) is the structural PRIMARY. O2/O3 are the value-level discriminators. O4/O5 supporting.

**Data sources (all free public):**
- AME2020 (Wang et al. 2021) — masses, separation energies S_2n / S_2p.
- NuDat 3 / ENSDF (BNL) — E(2⁺), level schemes, magic-shell data.
- Angeli & Marinova 2013 (ADNDT 99:69) — charge radii for Pb and N=126 isotones.
- Stone 2014 (IAEA-NDS) — moments, cross-check on shell structure.
- PDG 2022 — nuclear-shell magic-number reference.

---

## 3. Locked numerical predictions

### P1 — V_4 = 82 magic-number identity (PRIMARY structural lock)

**Locked:** V(2,−3) generates 82 at index 4 (V_4 = 82), one index EARLIER than Pell-Lucas V(2,−1) which gives 82 at V_5. The cipher prediction: the heavy-nucleus magic number 82 (both Z=82 and N=82 closures) is the V(2,−3) element V_4, and the adjacent V_3 = 26 / V_5 = 242 bracket the next structural features. **Locked match: 82 = V_4 exactly (integer identity); the test passes P1 iff no random (P,Q) null (§4 N3) produces a magic-number at an equal-or-lower index with equal-or-better multi-anchor density.**

### P2 — Multi-anchor density at low index

**Locked:** U(2,−3)/V(2,−3) hits magic-10 (V_2), magic-20 (U_4), magic-82 (V_4) — three cipher-relevant integers at indices {2,4,4}. **Locked: this 3-anchor hit must be reproduced by FEWER than 5% of random (P,Q) pairs in |P|,|Q| ≤ 5** (the construction-equality null, §4 N3).

### P3 — Z=82 / N=126 boundary observable bracketing

The cycle-2/3 boundary at Z≈82: per F-TRANSITION-MIXED-K precedent (cycle-1/2 boundary brackets β₂ between K_a and K_b predictions, 93.75%, p<0.0001), the locked prediction is a BRACKETING claim.

**Locked:** value-level boundary observables at Z=82/N=126 (charge-radius kink magnitude across the N=126 closure; shell-gap S_2n drop) fall in the band bracketed by U(2,−3) adjacent-index ratios. U(2,−3) adjacent ratios: U_4/U_3 = 20/7 = 2.857; V_4/V_3 = 82/26 = 3.154; ratio limit 3. **Locked match: the N=126 shell-gap-to-mean ratio (a value-level scalar) falls in [2.857, 3.154] — the U(2,−3) adjacent-ratio band — for ≥70% of the N=126 isotone sample.** (Outcome-agnostic bracketing, not a point hit.)

### P4 — h₁₁/₂ intruder adjacency

**Locked:** V_2 = 10 sits adjacent to the h₁₁/₂ intruder degeneracy 12 (frustration cascade {8,10,12,14}). Cipher prediction: the {10} member of the frustration cascade is the V(2,−3) V_2 element; the test passes P4 iff the cascade-{10} observable (intruder-orbital structural signature near the Z=82 closure) reads at V_2, not at a pure-K=5 Pentanacci element.

---

## 4. Construction-equality nulls (locked — 6)

| Null | Construction | Test statistic | Cipher must |
|---|---|---|---|
| **N1 — pure K=5 Pentanacci** | Z=82/N=126 observables read at K=5 Pentanacci sequence + sub-position sums {6,9,16} | count P1–P4 hits under K=5 | U(2,−3) strictly out-scores pure K=5 (this is the OPEN-question discriminator) |
| **N2 — K=2 Fibonacci / Lucas** | same observables read at K=2 / standard Lucas L_n | hit count | U(2,−3) ≥ K=2-family; if K=2 ties, boundary is K=2-dominant not generalized-Lucas |
| **N3 — K=3 Tribonacci** | same observables read at K=3 Tribonacci + triple-sums {4,7,13} | hit count | U(2,−3) ≥ K=3; tie → boundary is plain K=3 (consistent with Hypothesis-B cycle-skip; flag) |
| **N4 — random (P,Q) pairs** | 10⁴ random integer (P,Q) with |P|,|Q| ≤ 5; same U/V machinery; count 3-anchor-density hits | fraction reaching the {10,20,82}-class 3-anchor density | p < 0.05 (U(2,−3)'s 3-anchor hit is rare — fewer than 500/10⁴) |
| **N5 — Pell-Lucas V(2,−1)** | the OTHER magic-82 path: V(2,−1) gives 82 at V_5 | index of magic-82 + total anchor count | U(2,−3) hits 82 one index EARLIER (V_4 vs V_5) AND carries the 10+20 co-anchors |
| **N6 — standard nuclear shell model** | Mayer-Jensen shell model magic numbers {2,8,20,28,50,82,126} | per-observable residual on O2/O3 | U(2,−3) must match shell-model OR derive shell-closure structure geometrically (consilience = VALIDATED) |

**Construction-equality discipline:** N1–N3 + N5 use the IDENTICAL value-level reading machinery — only the recurrence/family differs. N4 is the formal random-(P,Q) null. The OPEN-question resolution hinges on N1: if pure K=5 ties or beats U(2,−3), the K=5 cycle-3 anchor remains OPEN and this candidate is ruled out.

---

## 5. Locked verdict gates

| Verdict | Criteria |
|---|---|
| **VALIDATED** | P1 PASS AND P2 PASS (N4 p<0.05) AND P3 PASS (≥70% bracketing) AND U(2,−3) strictly out-scores N1 (pure K=5) AND N5 (Pell-Lucas) — i.e., generalized Lucas U(2,−3) IS the cycle-2/3 boundary substrate; K=5 cycle-3 OPEN anchor RESOLVED via the boundary-substrate path. |
| **INTERMEDIATE** | P1+P2 PASS but P3 bracketing falls in [50%,70%); OR U(2,−3) out-scores K=5 but ties K=3 (N3) — boundary is generalized-Lucas-OR-plain-K=3 ambiguous (consistent with cycle-skip Hypothesis B). K=5 OPEN status PARTIALLY narrowed. |
| **ANTI_DIRECTION** | pure K=5 Pentanacci (N1) strictly BEATS U(2,−3) — the cycle-3 anchor IS pure K=5 after all, and it was the heavy-nucleus observable CLASS (not the substrate) that was wrong in the five prior negatives. Direction-finder back toward Hypothesis A (K=5 different observable class). |
| **HONEST_NEG** | U(2,−3) fails the random-(P,Q) null N4 (p≥0.05) — the 3-anchor hit is not rare; generalized Lucas does not carry cycle-3 boundary signal. K=5 cycle-3 anchor remains fully OPEN; one more candidate ruled out per `[[feedback_falsifiers_are_direction_not_failure]]`. |

### Single sharpest locked prediction

> **V(2,−3) generates the heavy-nucleus magic number 82 at index V_4 (one index earlier than Pell-Lucas V_5), while simultaneously hitting magic-10 (V_2) and magic-20 (U_4) — and this 3-anchor density at indices {2,4,4} is reproduced by fewer than 5% of random (P,Q) pairs in |P|,|Q| ≤ 5 (N4, 10⁴ replicates).**

If the random-(P,Q) null shows the 3-anchor hit is common (p ≥ 0.05), U(2,−3) is not special and the verdict is HONEST_NEG.

### Resolution of the K=5 cycle-3 OPEN anchor

This test is the most direct of the four pre-regs at resolving `[[k5-cycle3-anchor-open-status-2026-05-21]]`: a VALIDATED verdict resolves the OPEN anchor via the boundary-substrate path (cycle-2/3 boundary reads U(2,−3), explaining the five K=5 negatives as wrong-substrate); an ANTI_DIRECTION verdict redirects to Hypothesis A; a HONEST_NEG rules out the generalized-Lucas candidate and leaves the anchor OPEN.

---

## 6. VERTEX-LEVEL discipline

Per `[[vertex-level-vs-class-level]]`: predictions are per-nucleus / per-isotone (specific Pb isotopes, specific N=126 isotones), with specific numeric residuals. NOT a class-level "heavy nuclei read at U(2,−3)" partition. Per `[[constructive-band-reading]]`: the [2.857, 3.154] U(2,−3) adjacent-ratio band in P3 is locked BEFORE data. Class-level fallback excluded — vertex-level fail with class-level pass = HONEST_NEG.

## 7. Method (locked pipeline — NOT executed in this pre-reg)

1. Pull Z=82 / N=126 masses, S_2n/S_2p, charge radii, E(2⁺) from AME2020 + NuDat3/ENSDF + Angeli-Marinova 2013 + Stone 2014. No fitting.
2. Generate U(2,−3), V(2,−3) sequences + the comparison recurrences (K=5 Pentanacci, K=2, K=3, Pell-Lucas) — values locked in §1.
3. Evaluate P1–P4 against locked numeric gates.
4. Compute N1–N6 nulls; N4 = 10⁴ random-(P,Q) replicates, seed recorded.
5. Apply §5 verdict gates, no post-data modification.
6. Document at `external_research/test_f_k5_cycle3_generalized_lucas_2026-05-22.md`; feed result back to `[[k5-cycle3-anchor-open-status-2026-05-21]]`.

## 8. Cross-references

- `cipher_v13/FIBONACCI_DERIVATIONS_PART2_2026-05-21.md` — Derivation 5 (U(2,−3) 3-anchor scan); recommended pre-reg #2 F-PELL-LIKE-CYCLE-3-MAGIC-82.
- `cipher_v13/FIBONACCI_FINDINGS_SYNTHESIS_2026-05-21.md` — §5 U(2,−3) cycle-3 candidate; §9.2.
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — A5 cross-family vocabulary; B3b-candidate generalized Lucas; A5.2 Lucas-Lehmer K-class.
- `[[k5-cycle3-anchor-open-status-2026-05-21]]` — the five K=5 negatives; Hypotheses A/B; this test's parent OPEN question.
- F-MIXED-K-LANTHANIDE-Z82 — Pb-208 β₂ K=8 anchor; cycle-2/3 boundary K=8-asymptotic context.
- F-TRANSITION-MIXED-K — cycle-1/2 boundary bracketing precedent for the P3 bracketing form.
- F-PELL-LUCAS-MAGIC-82 (companion pre-reg, this batch) — tests Pell-Lucas V_5=82; N5 here is the head-to-head against that path.

## Status

**PRE_REGISTERED 2026-05-22.** Locked before execution. Generalized Lucas U(2,−3)/V(2,−3) as cycle-2/3 boundary substrate for Z≈82/N=126. Predictions, 6 construction-equality nulls, verdict gates locked. Most direct of the four batch pre-regs at resolving the K=5 cycle-3 OPEN anchor. Test EXECUTION AWAITS USER APPROVAL — pre-registration only, no data pulled.
