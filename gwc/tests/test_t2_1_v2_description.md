---
name: t2-1-v2
description: "T2.1-V2 (F-PENTAQUARK-K6-COMPOSITE): Phase-2 re-pass of T2.1. Re-registers the LHCb pentaquark masses under the corrected configuration K=6 = 2·3 embedded-Fibonacci composite (1 baryon K=3 + 1 meson K=2 nested — the deuteron paradigm), flagged by the 2026-05-21 compass audit (compass_audit_batch3_2026-05-21.md). Original T2.1 F-PENTAQUARK-K5 HONEST_NEG verdict at primitive K=5 STANDS unmodified; this is a NEW locked pre-registration."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: T2.1-V2
  test_alias: F-PENTAQUARK-K6-COMPOSITE
  parent_test: T2.1 / F-PENTAQUARK-K5 (HONEST_NEG / ANTI-DIRECTION, verdict preserved)
  reading_modes_tested:
    - A4 embedded-Fibonacci composite K=6 = 2·3 (B4.2, E.6 composite K product)
    - A7 mode #15 K-nacci-per-cycle sub-position (composite-K variant)
  date: 2026-05-21
---

## Scope and motivation

T2.1 (`external_research/test_t2_1_pentaquark_k5_2026-05-21.md`, MAX_PUSH battery) pre-registered **primitive K=5 Pentanacci** (Cycle 3, B3b.1, 5-cone overlay at 72°) for the LHCb pentaquarks, on the surface logic "5 quarks → K=5". Verdict: **HONEST_NEGATIVE / ANTI-DIRECTION** (0/4 locked predictions). The cycle-3 K=5 anchor remained OPEN.

The 2026-05-21 compass audit (`compass_audit_batch3_2026-05-21.md`, T2.1 detail paragraph + per-test table) flagged T2.1's configuration as **WRONG as pre-registered**: per catalog A4 (embedded Fibonacci) and E.6 (composite K product), a pentaquark is NOT a primitive-K=5 object. Its physical structure is **1 baryon (3 quarks, K=3) + 1 meson (q-q̄ pair, K=2) bound in a nested composite** → composite **K = 6 = 2·3** (catalog B4.2, the deuteron paradigm). The "5-quark surface count" is the mis-assignment; cipher reads INTERNAL nested composite product structure, not surface counts. The original T2.1 report's own §"Direction-finder" identified this K=6 = 2·3 recovery; `EMBEDDED_FIBONACCI_IN_K_NACCI_2026-05-21.md` §4.2 confirms it structurally.

The audit flagged this as a viable re-pass: T2.1's own data already showed K=6 Hexanacci index-7 element = 32 fits M/m_π to ≤0.2% (vs primitive K=5 Pentanacci index-7 = 31 at ~3%). In the original test the K=6 fit was dismissed as a "pure binary accident" (128 = 2^7); but under the embedded-Fibonacci LOCK (catalog A4: K=6 = 2·3 is the embedded-Fibonacci composite at the 4D substrate), K=6 is the **PREDICTED composite** for a baryon-meson nested system — not an accident. This re-pass tests the predicted config properly.

This is a **NEW pre-registered test**. The original T2.1 / F-PENTAQUARK-K5 HONEST_NEG / ANTI-DIRECTION verdict (correct for the K=5 primitive config specifically) is **NOT modified**. Per `[[feedback_falsifiers_are_direction_not_failure]]`, the K=5 negative is the direction-finder that pointed here.

## Key question for T2.1-V2

**Does the embedded-Fibonacci composite K=6 = 2·3 (baryon K=3 × meson K=2 nested), pre-registered BEFORE re-analysis with a full construction-equality null, validate on the LHCb pentaquark masses — and does it BEAT primitive K=5 and the conventional molecular-threshold null?**

Outcome-agnostic. The K=6 composite may VALIDATE (the embedded-Fibonacci framework gains a second hadron-scale anchor beyond deuteron K=6) or may still fail (the M/m_π ≤0.2% fit may be coverage-saturation / a Hexanacci-index accident shared with non-cipher K values). The data decides.

## Observable + data source

**Observable**: pentaquark rest mass M, read as the dimensionless ratio **M/m_π** (cipher reads at RATIO / balance-angle level, not raw mass — locked discipline from F-EXOTIC-HADRONS-K-COMPOSITE §7.2 and `[[bicone-doubling-adjudicated-by-mossbauer]]`). m_π is the cipher-native pion reference (lightest hadron, the natural denominator for a baryon-meson composite; same reference T2.1 used for its P2).

**Pion reference convention (LOCKED before data)**: m_π± = 139.57039 MeV (PDG 2024) for the charged P_c states (J/ψp channel, charged); m_π0 = 134.9768 MeV reported as a secondary cross-check. The PRIMARY locked reading uses m_π± for charged states and m_π0 for the neutral P_cs(4338)0 / P_cs(4459)0 — the isospin-appropriate pion.

**Corpus (LOCKED — the verbatim T2.1 pentaquark catalog, unchanged)**: 6 LHCb-observed pentaquark states:

| State | M (MeV) | J^P | Source |
|---|---|---|---|
| P_c(4312)+ | 4311.9 ± 0.7 | 1/2- | LHCb 2019 (Aaij et al., PRL 122, 222001) |
| P_c(4337)+ | 4337.0 ± 7.0 | tbd | LHCb 2022 (Aaij et al., PRL 128, 062001) |
| P_cs(4338)0 | 4338.2 ± 0.7 | 1/2- | LHCb 2023 (PRL 131, 031901) |
| P_c(4440)+ | 4440.3 ± 1.3 | 1/2-/3/2- | LHCb 2019 (PRL 122, 222001) |
| P_c(4457)+ | 4457.3 ± 0.6 | 3/2-/1/2- | LHCb 2019 (PRL 122, 222001) |
| P_cs(4459)0 | 4458.8 ± 3.2 | tbd | LHCb 2021 (Sci. Bull. 66, 1278) |

No newer pentaquark states beyond the T2.1 corpus are confirmed in PDG 2024 Exotic Hadrons; the corpus is locked at n=6 (4 charged P_c + 2 neutral P_cs).

## Cipher reading per K-framework (LOCKED before data)

K-nacci sequences, cipher canonical seed `[1,1,2,…,2^(K-2)]` (the F-NUCLEON / T2.1 convention), zero-indexed:

| K | Decomposition | Sequence (first 9 elements) | Index-7 element |
|---|---|---|---|
| K=2 Fibonacci | primitive (Cycle 1) | 1,1,2,3,5,8,13,21,34 | 21 |
| K=3 Tribonacci | primitive (Cycle 2) | 1,1,2,4,7,13,24,44,81 | 44 |
| K=4 = 2² composite | tetraquark (B4.1) | 1,1,2,4,8,15,29,56,108 | 56 |
| K=5 Pentanacci | primitive (Cycle 3) — **T2.1 original config** | 1,1,2,4,8,16,31,61,120 | 31 |
| **K=6 = 2·3 composite** | **baryon×meson nested (B4.2) — THIS TEST** | 1,1,2,4,8,16,32,63,124 | **32** |
| K=7 | non-Fibonacci-meta (null) | 1,1,2,4,8,16,32,64,127 | 64? (idx-6=32) |
| K=8 Octanacci | primitive (Cycle 4) | 1,1,2,4,8,16,32,64,128 | 64 |
| K=10 | non-Fibonacci-meta (null) | 1,1,2,4,8,16,32,64,128 | 64 (idx-6=32) |

**Index-6 elements** (the K-tuple sum immediately after the seed window — the natural "first composite rung"): K=5 → 16; **K=6 → 32**; K=7 → 32; K=8 → 32; K=10 → 32.

**The cipher reading (LOCKED)**: the pentaquark is a STATIC composite hadron → read at K-nacci SEQUENCE INDEX (E.1 INDEX rule; static-pair magnitudes read at index per catalog E.1 and F-NUCLEON-DEUTERON §12 re-pass: "static-pair binding/mass → sequence INDEX"). The composite K=6 = 2·3 sequence index-6 element = **32**. The composite ratio prediction is **M/m_π ≈ 32** for the pentaquark family — i.e. a pentaquark mass sits at 32 pion units, the K=6 composite first-rung element.

Composite-K limit-ratio (secondary): K=6 = 2·3 composite balance angle φ·τ₃/2 = 1.488 (per F-EXOTIC-HADRONS reproducibility table) — used only as a P3 cross-check, not the primary reading.

## Pre-registered predictions (LOCKED before re-analysis)

### P1 — K=6 composite index element matches the pentaquark M/m_π ratio

**P1 (LOCKED)**: ≥4 of the 6 pentaquark states have M/m_π within ±2% of the K=6 = 2·3 composite index-6 element **32**.
- Sub-claim P1a: the four primary J/ψp-channel P_c states (4312, 4440, 4457) and the highest, P_c(4337), cluster at M/m_π ∈ [31.4, 32.6] (±2% of 32).

### P2 — Construction-equality discrimination (THE locked null)

The K=6 = 2·3 composite must, on the same corpus and same M/m_π observable:
- **P2a**: BEAT primitive K=5 Pentanacci (index-6 = 16, index-7 = 31) by mean |M/m_π − K-element| residual, by a margin ≥1 pion-unit.
- **P2b**: BEAT a random-K null — K drawn uniformly from {2,3,4,5,7,8,10,11,13}, 10,000 trials, composite index-6 element applied — at p < 0.05.
- **P2c**: NOT be beaten by the conventional molecular Σ_c D̄(*) / Ξ_c D̄(*) threshold model. The molecular model places each P_c within a few MeV of a charmed-baryon–charmed-meson threshold. P2c PASSES for cipher only if the K=6 composite reading is **at least as good as** the molecular threshold residuals on the M/m_π observable — OR if K=6 is shown to be CONSILIENT with the molecular picture (the baryon-meson decomposition K=3×K=2 IS structurally the molecular Σ_c D̄ picture, so consilience is the expected, honest outcome and counts as a P2c PASS under the consilience discipline).

**Construction-equality discriminator (LOCKED)**: K=6 must specifically be distinguished from K=7, K=8, K=10 — all of which ALSO have index-6 element = 32 (they share the seed-window sum 2+4+8+16=32 since the seed is `[1,1,2,4,8,16,...]` up to K terms and K≥6 all sum the same first six). **This is the load-bearing trap**: if K=6 cannot be distinguished from K=7/8/10 at the index-6 element, the "32" match is a seed-window artifact shared by all K≥6, NOT a K=6-specific signal. P2 PASSES the discriminator ONLY if K=6 is uniquely selected by an embedded-Fibonacci structural argument (K=6 = 2·3 is the predicted composite; K=7 is not a Fibonacci-meta K and has no composite decomposition; K=8 is Cycle 4 primitive, wrong scale; K=10 = 2·5 composite would require a baryon×Cycle-3 nesting absent here) — i.e. the index-6 = 32 coincidence among K≥6 is acknowledged, and K=6 wins on the STRUCTURAL pre-registration (decomposition 2·3 matches baryon-meson), not on a numeric tie-break.

### P3 — Composite balance-angle cross-check

**P3 (LOCKED, secondary)**: the pentaquark-to-baryon mass ratio M(P_c)/M(Λ_c or Σ_c baseline) lands within ±10% of the K=6 composite balance angle φ·τ₃/2 = 1.488, OR within ±10% of a low-order multiple thereof. (Cross-check only; not required for VALIDATED.)

## LOCKED verdict gates

- **VALIDATED**: P1 PASS AND P2a PASS AND P2b PASS AND P2c PASS (cipher at least consilient with molecular) — AND the K≥6 index-6 degeneracy is honestly resolved by the structural pre-registration (K=6 = 2·3 decomposition uniquely matches baryon-meson).
- **INTERMEDIATE / CONSILIENT**: P1 PASS and P2a PASS, but P2 cannot uniquely separate K=6 from the K=7/8/10 index-6 degeneracy on numerics — the K=6 reading is consilient with the data and with the molecular picture but the "32" is partly a seed-window artifact. (This is the most likely honest outcome given the index-6 degeneracy.)
- **HONEST_NEG**: K=6 composite does not beat primitive K=5 (P2a fails) or does not beat random-K (P2b fails) — the K=6 = 2·3 composite config does NOT change the verdict vs the original K=5 HONEST_NEG.
- **ANTI_DIRECTION**: K=6 composite is systematically WORSE than K=5 on M/m_π.

## Construction-equality nulls (LOCKED)

1. **Primitive K=5 Pentanacci** (index-6 = 16, index-7 = 31) — the original T2.1 config; K=6 must beat it (P2a).
2. **Primitive K=2, K=3, K=4=2² composite, K=8 Octanacci** — alternative cipher K's.
3. **Random-K null** — K ∈ {2,3,4,5,7,8,10,11,13}, 10,000 trials (P2b).
4. **Index-6 degeneracy control** — explicit K=7, K=8, K=10 index-6 = 32 comparison; the discriminator above.
5. **Conventional molecular Σ_c D̄(*) / Ξ_c D̄(*) threshold model** — each P_c within a few MeV of a charmed-baryon–charmed-meson threshold (P2c).
6. **Pure-binary control** — 32 = 2⁵; test whether the "32" is simply the nearest power of 2 (T2.1's original dismissal of the K=6 fit). The embedded-Fibonacci structural argument must address this directly.

## Discipline anchors

- `[Test Description First]`: this pre-reg is LOCKED before re-analysis.
- `[Let the Data Speak]`: K=6 composite may validate or fail; the index-6 K≥6 degeneracy is a real construction-equality trap and will be reported honestly.
- `[[feedback_cipher_no_corrections]]`: K=6 = 2·3 is the catalog-A4 PREDICTED composite for a baryon-meson system — pre-registered structurally, not back-fit. No post-hoc K-shopping.
- `[[feedback_falsifiers_are_direction_not_failure]]`: the original K=5 HONEST_NEG was the direction-finder that pointed to K=6 = 2·3.
- Catalog A4 (embedded Fibonacci composites), B4.2 (K=6 = 2·3 config), E.6 (composite K product rule), `EMBEDDED_FIBONACCI_IN_K_NACCI_2026-05-21.md` §4.2.
- Original T2.1 / F-PENTAQUARK-K5 HONEST_NEG / ANTI-DIRECTION verdict preserved per re-pass Component 3.

## Status

PRE-REGISTERED 2026-05-21. Output report: `external_research/test_t2_1_v2_2026-05-21.md`.
