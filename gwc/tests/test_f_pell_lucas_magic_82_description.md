---
name: f-pell-lucas-magic-82
description: "F-PELL-LUCAS-MAGIC-82: tests whether the Pell-Lucas sequence V(P=2,Q=−1) — recurrence V_n = 2V_{n-1} + V_{n-2}, start (2,2) — is the structural source of nuclear magic number 82, since V_5 = 82 uniquely anchors magic-82 (h₁₁/₂ shell closure) at low index. Observable: Z=82 (Pb) and N=82 nuclei — magic-shell structural features, charge radii, binding. Lucas-Lehmer K-class context: the Z=82 region is K=8-asymptotic class. Pre-registered LOCKED before data execution per [Test Description First]."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: F-PELL-LUCAS-MAGIC-82
  pre_registered_before_execution: 2026-05-22
  pre_reg_author: external_research agent at user request
  reading_modes_tested:
    - cross-family vocabulary (A5 — Pell-Lucas V(2,−1) as magic-82 source)
    - cross-family vocabulary unit (E.7 — Pell-Lucas element at low index)
    - frustration cascade {5,7,9,11,13} (reading mode #12 — h₁₁/₂ {11} closure at magic-82)
    - K-nacci INDEX (static sequence-element reading)
    - Lucas-Lehmer K-class discriminator (A5.2 — Z=82 region K=8-asymptotic context)
  dependencies:
    - cipher_v13/FIBONACCI_MODES_DEEP_DIVE_2026-05-21.md (§7 Pell-Lucas V(2,−1); V_5=82 uniquely anchors magic-82; F-PELL-LUCAS-MAGIC-82 candidate)
    - cipher_v13/FIBONACCI_FINDINGS_SYNTHESIS_2026-05-21.md (§2 cross-family vocabulary; §9.2 F-PELL-LUCAS-MAGIC-82 priority 2)
    - cipher_v13/FIBONACCI_DERIVATIONS_PART1_2026-05-21.md (§1 Zeckendorf — magic-82 anomalous 4-term, converges with Pell-Lucas lens)
    - cipher_v13/FIBONACCI_DERIVATIONS_PART2_2026-05-21.md (Derivation 5 — V(2,−3) hits 82 at V_4; A5.2 Lucas-Lehmer K-class)
    - cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md (A5 cross-family vocabulary; A5.1 Zeckendorf; A5.2 Lucas-Lehmer K-class; E.7)
    - "[[tlt-decoherence-framework]]" (frustration cascade; h₁₁/₂ {11} = magic-82 closure)
    - "[[k-cone-overlay-framework]]" (K=8 asymptotic class at Z≈82)
    - F-MIXED-K-LANTHANIDE-Z82 (Pb-208 β₂ K=8 anchor; Z≈82 K=8-asymptotic context)
    - "[[k5-cycle3-anchor-open-status-2026-05-21]]"
    - "[[vertex-level-vs-class-level]] / [[constructive-band-reading]]"
    - "[[feedback_let_the_data_speak]] / [[feedback_take_time_to_get_it_right]] / [[feedback_cipher_no_corrections]] / [[feedback_falsifiers_are_direction_not_failure]]"
  companion_doc: external_research/test_f_k5_cycle3_generalized_lucas_2026-05-22.md (companion magic-82 pre-reg via U/V(2,−3); N-C/N5 head-to-head)
---

## User-locked discipline

> "Let the data adjudicate. Pre-register predictions LOCKED. Do not modify post-data-pull. Falsifiers are direction-finders, not failures. Outcome agnostic."
>
> Per `FIBONACCI_MODES_DEEP_DIVE` §candidates: "examine all heavy nuclei with Z=82 or N=82 and test if observables read through Pell-Lucas index structure vs through K-nacci index structure." Observables are locked here before data.

Discipline anchors: `[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`.

---

## 1. Hypothesis under test

**One-sentence locked statement:**

> The Pell-Lucas sequence V(P=2, Q=−1) — recurrence V_n = 2·V_{n-1} + V_{n-2}, start (2,2) — is the cipher cross-family vocabulary source for the nuclear magic number 82, because V_5 = 82 uniquely anchors magic-82 at low sequence index (no other tested family hits 82 at comparably low index except the companion generalized-Lucas V(2,−3) at V_4), and this {82} reading structurally underlies the magic-shell features of Z=82 (Pb) and N=82 nuclei.

### 1.1 Why Pell-Lucas V(2,−1) is the cipher-native candidate (no fitting)

`FIBONACCI_MODES_DEEP_DIVE` §7 establishes: Pell-Lucas V(2,−1) sequence (start 2,2): 2, 2, 6, 14, 34, **82**, 198, 478, 1154, ... — V_5 = 82. Cipher's frustration cascade {5,7,9,11,13} places {11} at the h₁₁/₂ orbital, whose shell closure IS magic-82. No Fibonacci-only or K-nacci-only mode reaches 82 at low index. The Pell recurrence multiplier P=2 has an independent cipher tie: the 4D substrate ratio 1.707 = (Pell-ratio + 1)/2 — the silver-ratio half-step (A5).

Zeckendorf convergence (`FIBONACCI_DERIVATIONS_PART1` §1, A5.1): magic-82 has an ANOMALOUS 4-term Zeckendorf representation {55,21,5,1} — the only cycle-2 magic with a 4-term (not 3-term) representation. This anomaly converges with the separately-flagged Pell-Lucas V_5 identity: 82 is flagged "anomalous" by BOTH the Zeckendorf and Pell-Lucas lenses, two independent routes pointing at the same special status for 82.

### 1.2 Lucas-Lehmer K-class context (A5.2)

Per the Mersenne-stability discriminator: the Z=82 region is the K=8 ASYMPTOTIC class — M_8 = 255 = 3·5·17 composite, so K=8 anchors asymptotically (not vertex-level). Empirically, Pb-208 β₂ reads K=8 octanacci at 0.7% (F-MIXED-K-LANTHANIDE-Z82). This test asks whether, alongside the K=8-asymptotic deformation reading, the magic-NUMBER 82 itself is sourced from the Pell-Lucas cross-family vocabulary V_5 = 82 — the magic-number identity being a distinct observable class from the K=8-asymptotic β₂ deformation. The two are not in competition; they read different observables at Z≈82.

### 1.3 Honest scoping

Pell-Lucas is ADJACENT, not a Fibonacci derivative: multiplier P=2 (silver ratio), not P=1 (golden). Per `FIBONACCI_FINDINGS_SYNTHESIS` §9.1 gap 7, Pell-family sequences are not cleanly derivable from the C_potential dimensional trajectory. This is a single-anchor-confirmation test: does V_5 = 82 STRUCTURALLY source magic-82, or is it numerical coincidence?

---

## 2. Observable specification + data sources

Z=82 (Pb isotopic chain) and N=82 (isotone chain) nuclei. VERTEX-LEVEL, per-nuclide, value-level.

| Observable | Specification | Cipher target |
|---|---|---|
| **O1** Magic-shell closure | Z=82 proton-shell and N=82 neutron-shell closure: shell-gap energy from S_2p / S_2n | V_5 = 82 INDEX identity |
| **O2** Charge radii, Z=82 / N=82 chains | r_ch for the Pb isotopic chain and N=82 isotone chain; charge-radius kink at the magic closure | r_ch kink magnitude vs Pell-Lucas index structure |
| **O3** Binding energy / two-nucleon separation | S_2n drop across N=82, S_2p drop across Z=82 — the magic-shell signature | shell-gap magnitude vs V(2,−1) adjacent elements (V_4=34, V_6=198) |
| **O4** First 2⁺ excitation | E(2⁺) for ¹³²Sn (Z=50,N=82 double magic), ²⁰⁸Pb (Z=82,N=126 double magic) and neighbors | magic-shell rigidity (high E(2⁺)) at the 82 closures |

**Data sources (free public):**
- **AME2020** — masses, binding energies, S_2n / S_2p (https://www-nds.iaea.org/amdc/)
- **NuDat 3 / ENSDF** (BNL) — E(2⁺), level schemes, magic-shell data
- **Angeli-Marinova 2013** — charge radii for Pb chain and N=82 isotones
- **Stone 2014** — moments, shell-structure cross-check
- **PDG 2022** — nuclear magic-number reference

**Triage gate:** O1 (the V_5 = 82 magic-shell closure) is the structural primary. O2/O3 are the value-level discriminators. O4 supporting.

---

## 3. Locked numerical predictions

### P1 — Magic-82 closure reads at Pell-Lucas V_5 = 82 (INDEX rule, E.1/E.7)
**Locked:** the Z=82 and N=82 magic-shell closures are structurally V_5 = 82 readings (Pell-Lucas V(2,−1) INDEX 5). The locked claim: across the Z=82 isotopic chain and N=82 isotone chain, the magic-shell two-nucleon separation-energy gap aligns with the V_5 position, AND Pell-Lucas V(2,−1) gives a lower median |residual| on shell-gap structure (O1/O3) than Fibonacci (no element 82) and than K-nacci K=2/K=3/K=5 (none hit 82 at low index) by Δ(median |residual|) ≥ 10%.

### P2 — Charge-radius kink at the magic closure (DYNAMICAL)
**Locked:** the charge-radius kink across the N=82 and Z=82 closures (O2) is a value-level scalar. **Locked match criterion:** the kink magnitude / shell-gap-to-mean ratio falls within a Pell-Lucas-adjacent-index band — V_5/V_4 = 82/34 = 2.412, V_6/V_5 = 198/82 = 2.415, ratio limit 1+√2 ≈ 2.414 (silver ratio). The N=82 kink-related scalar sits in [2.41, 2.42] for ≥70% of the chain.

### P3 — Cross-family low-index uniqueness at 82
**Locked:** among the cipher cross-family vocabulary {Fibonacci, Lucas, Tribonacci/K=3, Pentanacci/K=5, Octanacci/K=8, Pell, Pell-Lucas, Padovan}, Pell-Lucas V(2,−1) reaches 82 at the lowest clean index EXCEPT for the companion generalized-Lucas V(2,−3) which reaches 82 at V_4 (one index earlier). **Locked match criterion:** Pell-Lucas V_5 = 82 confirmed; the head-to-head with V(2,−3) V_4 = 82 is adjudicated by per-observable residual structure (cross-referenced with F-K5-CYCLE3-GENERALIZED-LUCAS null N-C/N5). If a non-Pell-Lucas, non-V(2,−3) family produces 82 at index ≤5 AND reads O1 better, P3 fails.

### P4 — Zeckendorf-anomaly consilience (DIRECTION-FINDER, not gate-critical)
**Locked:** magic-82's anomalous 4-term Zeckendorf {55,21,5,1} (vs 3-term for the other cycle-2 magics 28,50,126) converges with the Pell-Lucas V_5 identity — two independent lenses flag 82 as anomalous. This is a consilience consistency check confirming 82's special structural status; it does not by itself promote the verdict.

---

## 4. Construction-equality nulls (locked — minimum 5)

| Null | Computation | Test statistic |
|---|---|---|
| **N-A — Fibonacci / Lucas** | Read O1–O4 under Fibonacci (no element 82; nearest 55, 89) and standard Lucas L_n | Pell-Lucas must beat both on O1/O3 by Δ(median |residual|) ≥ 10% — the cross-family discrimination |
| **N-B — K-nacci K=2/K=3/K=5/K=8** | Read O1–O4 under each K-nacci sequence (none hit 82 at low index) | Pell-Lucas must beat all four K-nacci sequences on O1 |
| **N-C — generalized Lucas V(2,−3)** | the OTHER magic-82 path: V(2,−3) hits 82 at V_4 (one index earlier), with co-anchors 10, 20 | head-to-head — index-5 (Pell-Lucas) vs index-4 (V(2,−3)); per-observable residual adjudicates; cross-referenced with F-K5-CYCLE3-GENERALIZED-LUCAS |
| **N-D — random (P,Q) Lucas sequences** | Draw 10⁴ random integer (P,Q), |P|≤5,|Q|≤5; count those hitting 82 at index ≤5 | fraction < 0.05 (p<0.05) — Pell-Lucas's magic-82 hit must be rare |
| **N-E — random integer K-nacci** | Draw 10⁴ random integer K ∈ [2,13]; read O1 under each | fraction beating Pell-Lucas O1 residual < 0.05 |
| **N-F — standard nuclear shell model** | Mayer-Jensen shell model magic numbers {2,8,20,28,50,82,126} | Pell-Lucas must match or fall consilient; if shell model strictly wins and cipher adds no structure, HONEST_NEG |

Non-circularity: Pell-Lucas V_5 = 82 and the magic-82 / h₁₁/₂ {11}-closure tie were established in `FIBONACCI_MODES_DEEP_DIVE` §7 BEFORE any heavy-nuclei data is pulled; 82 is a pre-existing magic number, not fitted.

---

## 5. Locked verdict gates

**VALIDATED** — all of:
- P1 holds: Pell-Lucas beats Fibonacci/Lucas (N-A) and all K-nacci (N-B) on O1/O3 by Δ(median |residual|) ≥ 10%.
- ≥3 of P1–P4 match within locked tolerances.
- Beats N-D (random (P,Q)) and N-E (random K) at p < 0.05.
- P2 holds: ≥70% silver-ratio-band bracketing.
- Matches or falls consilient with N-F (shell model).
→ Pell-Lucas V(2,−1) is the cipher cross-family vocabulary source for magic-82; the {82} magic number is structurally sourced, not coincidental.

**INTERMEDIATE** — exactly 2 of P1–P4 match, OR Pell-Lucas V_5=82 beats Fibonacci/K-nacci but does NOT cleanly separate from the generalized-Lucas V(2,−3) V_4=82 path (N-C ambiguous). Framework preserved; the index-5-vs-index-4 question flagged for joint adjudication with F-K5-CYCLE3-GENERALIZED-LUCAS.

**ANTI_DIRECTION** — Pell-Lucas reads magic structure but systematically mis-orients (e.g., aligns the shell gap with the wrong nuclide / wrong index). The cross-family axis is real but the Pell-Lucas parameterization is mis-set; direction-finder.

**HONEST_NEG** — any of: <2 of P1–P4 match; Fibonacci/Lucas (N-A) or some K-nacci (N-B) ties/wins; random (P,Q) (N-D) commonly hits 82 at index ≤5 (p≥0.05 → not rare). Then: Pell-Lucas V_5 = 82 is numerical coincidence, NOT a structural source; the cross-family-vocabulary axis does not source magic-82. Per `[[feedback_falsifiers_are_direction_not_failure]]` this bounds the cross-family axis and is preserved in the audit trail.

---

## 6. VERTEX-LEVEL discipline

Per `[[vertex-level-vs-class-level]]`: predictions are per-NUCLIDE — specific Pb isotopes, specific N=82 isotones, ¹³²Sn and ²⁰⁸Pb specifically — NOT against a class-averaged "magic nuclei" or "heavy nuclei" partition. Shell-gap and charge-radius residuals are computed per-nuclide. A class-level pass with vertex-level failure is HONEST_NEG. Per `[[constructive-band-reading]]`: the silver-ratio [2.41, 2.42] band in P2 is locked before data.

---

## 7. Method (locked pipeline)

1. Pull Z=82 / N=82 data from AME2020 + NuDat/ENSDF + Angeli-Marinova 2013 + Stone 2014. No fitting.
2. Generate Pell-Lucas V(2,−1) and comparison sequences (Fibonacci, Lucas, K=2/3/5/8 K-nacci, generalized Lucas V(2,−3)) — values locked in §1.
3. Map O1–O4 to V_5 and to comparison-family indices.
4. Compute N-A (Fibonacci/Lucas), N-B (K-nacci), N-C (V(2,−3) head-to-head).
5. Compute N-D (random (P,Q)) and N-E (random K) — 10⁴ replicates each, seed recorded.
6. Pull/cite N-F shell-model magic-shell predictions.
7. Apply §5 verdict gates per-nuclide.
8. Document at `external_research/test_f_pell_lucas_magic_82_2026-05-22.md` (~2500–3000 words); cross-reference F-K5-CYCLE3-GENERALIZED-LUCAS for the joint magic-82 adjudication.

---

## 8. Single sharpest locked prediction

> **The Z=82 and N=82 nuclear magic-shell closures read at Pell-Lucas V(2,−1) index V_5 = 82, and Pell-Lucas beats Fibonacci and every K-nacci sequence (K=2,3,5,8) — none of which hits 82 at low index — at per-nuclide median |residual| on magic-shell-gap structure by Δ ≥ 10%.**

If Fibonacci or a K-nacci sequence ties/wins, or a random (P,Q) Lucas sequence commonly hits 82 at index ≤5, V_5 = 82 is coincidental and the verdict is HONEST_NEG (direction-finder).

## 9. Cross-references

- `cipher_v13/FIBONACCI_MODES_DEEP_DIVE_2026-05-21.md` — §7 Pell-Lucas; F-PELL-LUCAS-MAGIC-82 candidate
- `cipher_v13/FIBONACCI_FINDINGS_SYNTHESIS_2026-05-21.md` — §2, §9.2 (priority 2)
- `cipher_v13/FIBONACCI_DERIVATIONS_PART1_2026-05-21.md` — §1 Zeckendorf magic-82 anomaly
- `cipher_v13/FIBONACCI_DERIVATIONS_PART2_2026-05-21.md` — Derivation 5 (V(2,−3) V_4=82); A5.2 Lucas-Lehmer K-class
- `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` — A5, A5.1, A5.2, E.7
- `[[tlt-decoherence-framework]]` — frustration cascade; h₁₁/₂ {11} = magic-82 closure
- F-K5-CYCLE3-GENERALIZED-LUCAS — companion magic-82 pre-reg (V(2,−3) V_4=82 path); N-C head-to-head
- F-MIXED-K-LANTHANIDE-Z82 — Pb-208 β₂ K=8 asymptotic context
- `[[k-cone-overlay-framework]]`, `[[vertex-level-vs-class-level]]`, `[[constructive-band-reading]]`

## Status

**PRE_REGISTERED 2026-05-22.** Locked predictions before execution. Pell-Lucas V(2,−1) V_5=82 as cipher cross-family vocabulary source for nuclear magic-82; observables Z=82/N=82 magic-shell structure, charge radii, binding. Nulls span Fibonacci/Lucas, K-nacci K=2/3/5/8, generalized Lucas V(2,−3), random (P,Q), random K, shell model. Lucas-Lehmer K-class context noted (Z=82 region K=8-asymptotic). Verdict gates explicit. Vertex-level per-nuclide discipline locked. Test execution awaits user approval.
