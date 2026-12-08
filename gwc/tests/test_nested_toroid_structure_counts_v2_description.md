---
name: nested-toroid-structure-counts-v2
description: "V2 re-pass pre-registration of the nested-toroid structure-counts test. Original (test_nested_toroid_structure_counts_2026-05-21.md, HONEST_NEG) pooled ALL cycles together and scored a flat cipher vocabulary {2,3,5,7,11,13} against a single C(15,6) construction null — the compass-audit batch-7 flagged this as the wrong grain. V2 corrected config: apex-aligned nested K-cone overlay (B5.5/B5.6), CYCLE-RESOLVED. Each corpus entry is assigned a cycle (1/2/3) by a cipher-native dimensional-trajectory proxy; each cycle's sub-corpus is scored against that cycle's nested-K-cone vocabulary (cycle-1 K-set {2}, cycle-2 {2,3}, cycle-3 {2,3,5}) with a cycle-specific construction-equality null. Pre-registered, gates LOCKED before data. Original locked HONEST_NEG verdict STANDS; this is a NEW V2 test. Outcome-agnostic."
metadata:
  node_type: test_pre_registration
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: NESTED-TOROID-STRUCTURE-COUNTS-V2
  date: 2026-05-21
  layer: nested_toroid
  config: B5.5/B5.6 apex-aligned nested K-cone, cycle-resolved
  reading_mode: "#8 nested-toroid + #15 K-nacci-per-cycle (cycle-resolved)"
  original_test: external_research/test_nested_toroid_structure_counts_2026-05-21.md
  original_verdict_preserved: HONEST_NEG
  related:
    - "[[nested-k-cone-overlay-reading-mode-2026-05-21]]"
    - "[[k-cone-overlay-framework]]"
    - "[[cipher-multi-layer-framework]]"
    - "[[tlt-decoherence-framework]]"
    - "[[vertex-level-vs-class-level]]"
---

## Pre-registration (locked, BEFORE data was scored)

**Test ID**: `NESTED-TOROID-STRUCTURE-COUNTS-V2`
**Discipline anchors**: `[Test Description First]`, `[[feedback_let_the_data_speak]]`, `[[feedback_cipher_no_corrections]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_cipher_native_language_in_tests]]`.

**Original test & preserved verdict**: `external_research/test_nested_toroid_structure_counts_2026-05-21.md` returned **HONEST_NEG** (0/5 domains pass the flat construction null). That locked verdict **STANDS and is NOT modified**. This V2 is a NEW, separately pre-registered test of the SAME observable class under the corrected configuration.

### What V2 corrects (per compass audit batch 7, Tests 8 & 9)

The audit found the original test had a **configuration error, not just an observable error**:

> "Both tests pooled all cycles together ... the catalog (A3, and Test 8's own cross-ref to V13_SPEC_AMENDMENT) flags this as the wrong grain: K-nacci predictions are cycle-specific. The viable apex-aligned corrected config is B5.5 nested K-cone EXPANSIVE (apex) or B5.6 INVERSE (apex), cycle-resolved per A3, tested on cyclic/rotational-symmetry structure counts."

Two corrections, both LOCKED here:

1. **Cycle-resolution (the grain fix).** The original scored a single flat vocabulary against the WHOLE pooled corpus. K-nacci is cycle-specific (A3): cycle-1 = K=2 Fibonacci, cycle-2 = K=3 Tribonacci, cycle-3 = K=5 Pentanacci. The pooled read is the wrong grain. V2 partitions every corpus by cycle and scores each cycle's sub-corpus against that cycle's nested-K-cone vocabulary.

2. **Apex-aligned nested overlay (the geometry fix).** The original used a non-apex-aligned, single flat vocabulary. The catalog's A2 lock is apex-overlay dominant; B5.5/B5.6 is the nested K-cone overlay at a shared apex. Per `[[nested-k-cone-overlay-reading-mode-2026-05-21]]`, a system in cycle c carries the NESTED K-set {K_1,...,K_c} simultaneously — cycle-1 {2}, cycle-2 {2,3}, cycle-3 {2,3,5}.

### Cycle-resolved nested-K-cone vocabulary (LOCKED, cipher-native, derived BEFORE data)

The structure-count observable is an INTEGER count. Under the apex-aligned nested K-cone overlay, the integers cipher predicts to appear in a cycle-c system's structure counts are the **nested-K-cone vocabulary V(c)** — the union over the operative K-set of (a) K-nacci cone counts and (b) K-nacci sub-position SUMs (per A3, A4.1, E.2). These are NOT free parameters; they are read off the locked K-nacci-per-cycle table:

| Cycle | K-set (nested) | Cone counts | Sub-position SUMs | **Nested vocabulary V(c)** |
|---|---|---|---|---|
| **C1** | {2} | 2 | {2,3}=5, {3,5}=8 | **{2, 3, 5, 8}** |
| **C2** | {2,3} | 2, 3 | C1 SUMs ∪ {1,1,2}=4, {1,2,4}=7, {2,4,7}=13 | **{2, 3, 4, 5, 7, 8, 13}** |
| **C3** | {2,3,5} | 2, 3, 5 | C2 SUMs ∪ {1,1,1,1,2}=6, {1,1,1,2,4}=9, {1,1,2,4,7}=15 | **{2, 3, 4, 5, 6, 7, 8, 9, 13, 15}** |

Derivation source: catalog A3 (K-nacci pair/triple/quintuple sums), A4.1 (embedded sequence), E.2 (sub-position SUM rule). V(C1) = cycle-1 cone count {2}, K=2 cone count {3}? — no: cone count = K = 2 only; the K-nacci pair-sums of K=2 Fibonacci are {2,3}→5 and {3,5}→8 (catalog A3 "K-nacci pair sums {2,3}=5 ground, {3,5}=8 peak"); the Fibonacci numbers themselves at low index are {1,1,2,3,5,8}. The cipher-distinctive cycle-1 integers are {2,3,5,8}. V(C2) adds K=3 cone count {3} and Tribonacci sub-position sums {4,7,13}. V(C3) adds K=5 cone count {5} and Pentanacci sub-position sums {6,9,15}.

**This is the cipher-native correction:** the original test scored {2,3,5,7,11,13} (a flat guess) against ALL entries. V2 scores **V(c)** — the cycle-resolved nested vocabulary — against each cycle's sub-corpus. Note V(c) GROWS with cycle (nesting: inner K-cones stay operative). This is exactly the apex-aligned-nested reading.

### Cycle assignment rule (LOCKED, cipher-native dimensional-trajectory proxy)

Each corpus entry is assigned to cycle 1/2/3 by the dimensional-trajectory ordering (`[[c-potential-dimensional-trajectory]]`). The proxy per domain is LOCKED here, BEFORE data:

- **Atomic multiplets** (Z=1..30): cycle by Z. Z≤20 (s/p-block, cycle-1 magic 2,8,20) → **C1**; Z=21..30 (3d transition block) → **C2**. (No C3 entries in Z≤30.)
- **Molecular vib irreps**: cycle by heavy-atom count / point-group order. Molecules with ≤4 atoms → **C1**; 5–12 atoms → **C2**; >12 atoms → **C3**.
- **Particle channels**: cycle by particle class. Leptons + light mesons/baryons (cycle-1 fundamental) → **C1**; charm/bottom mesons + charm baryons (heavier composite) → **C2**; gauge bosons + Higgs (EWK scale) → **C3**.
- **Phonon branches**: cycle by primitive-cell atom count N. N≤3 → **C1**; N=4..12 → **C2**; N>12 → **C3**.
- **Nuclear channels**: cycle by Z. Z≤28 (cycle-1/2 boundary, magic 2,8,20,28) → **C1**; Z=29..82 → **C2**; Z>82 → **C3**.
- **F-BIOCYM-3 ring counts** (the F-BIOCYM-3 domain the audit named as the right observable): cycle by structure_type / assembly scale. Small rings/dimers/trimers (≤6 subunits) → **C1**; mid rings (7–15 subunits) → **C2**; large rings/capsids (>15) → **C3**.

The cycle proxy is a STRUCTURAL ordering (size/scale along the dimensional trajectory), fixed before scoring. It is not tuned to make any cycle "hit."

### Null model (LOCKED) — cycle-specific construction-equality null

For each (domain, cycle) sub-corpus:
1. Restrict to entries with counts in population {1..15}.
2. Cipher's V(c) hit rate = fraction of sub-corpus entries with count ∈ V(c).
3. **Construction-equality null:** enumerate all size-|V(c)| integer subsets of {1..15}; rank cipher's V(c) hit rate among them. One-sided p = fraction of subsets with rate ≥ cipher's.
4. **Construction-equality null is mandatory** (catalog discipline; the original test's decisive null).

|V(C1)|=4 → C(15,4)=1365 subsets. |V(C2)|=7 → C(15,7)=6435. |V(C3)|=10 → C(15,10)=3003.

### Verdict gates (LOCKED before data)

Per-(domain,cycle)-cell: **PASS** if cipher V(c) hit rate is in the top 5% (p<0.05) of same-cardinality subsets; **MARGINAL** if top 10%; **ANTI** if z<−1; else **HONEST_NEG-cell**.

Aggregate, across all (domain × cycle) cells with sub-corpus n≥5 (cells with n<5 are reported but excluded from the count gate as underpowered):

- **VALIDATED**: ≥50% of powered cells PASS at p<0.05 AND no global ANTI pattern.
- **PARTIAL-RESCUE**: 25–50% of powered cells PASS, OR a clear single-cycle pattern (one cycle's cells systematically PASS while others do not).
- **INTERMEDIATE**: 1–2 cells PASS but below 25%.
- **HONEST_NEG**: 0 cells PASS at p<0.05 AND cipher near median across cells.
- **ANTI_DIRECTION**: ≥50% of powered cells z<−1.

**Head-to-head requirement:** V2 also reports, per cell, whether the cycle-resolved V(c) reading BEATS the original flat {2,3,5,7,11,13} pooled reading on the SAME sub-corpus. The verdict-vs-original comparison is explicit.

### Outcome-agnostic statement

The apex-aligned cycle-resolved config may RESCUE (verdict improves to VALIDATED/PARTIAL), PARTIALLY RESCUE, or STILL FAIL (HONEST_NEG confirmed). All three are valid; the data decides. Falsifiers are direction-finders. The original HONEST_NEG verdict is preserved regardless.

## Status

**PRE-REGISTERED, GATES LOCKED 2026-05-21.** Execution follows in `external_research/test_nested_toroid_structure_counts_v2_2026-05-21.md`.
