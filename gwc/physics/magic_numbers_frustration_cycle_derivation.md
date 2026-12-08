---
title: Magic Numbers — Frustration-Resolution Per 3-Dimensional Cycle
date: 2026-05-16
status: REFERENCE — clean derivation audit
type: physics/derivation
related:
  - architecture/07_levers_and_alternative_routes.md (Multi-substrate K-ladder)
  - architecture/00_state_of_architecture.md (locked decisions)
  - physics/knacci_physical_interpretation.md
  - physics/fibonacci_bands.md
  - memory: [[project_magic_numbers_dimensional_confirmation]]
  - memory: [[project_meta_fibonacci_cycles]]
---

# Magic Numbers — Frustration-Resolution Per 3-Dimensional Cycle

## Purpose

Provide a clean, audited derivation of the seven nuclear magic numbers {2, 8, 20, 28, 50, 82, 126} from the 3-dimensional cycle structure of the K-nacci ladder, with **one frustration prime resolved per cycle**. This refines the earlier framing (`[[project_magic_numbers_dimensional_confirmation]]`) which lumped all four intruder primes {7, 9, 11, 13} into a single "post-cycle-1" stage. The cleaner reading: each 3D cycle hosts exactly one frustration resolution.

## Cycle-by-cycle derivation

The 3D isotropic harmonic oscillator gives shell degeneracies (N+1)(N+2) for principal quantum number N ≥ 0. Cumulative occupancy at shell N is Σ (n+1)(n+2) for n = 0…N. Intruders are the highest-ℓ orbitals lifted from shell N+1 by spin-orbit coupling, contributing 2(2ℓ+1) states with ℓ = the intruder's orbital angular momentum.

| Cycle | Spatial dims | HO shells (N) | HO cumulative | Intruder (frustration prime p) | Intruder ℓ | Intruder deg | Magic |
|-------|--------------|---------------|---------------|-------------------------------|------------|--------------|-------|
| 1 | 1–3 | N=0 | 2 | — | — | — | **2** |
| 1 | 1–3 | N=1 | 8 | — | — | — | **8** |
| 1 | 1–3 | N=2 | 20 | — | — | — | **20** |
| 2 | 4–6 | N=3, cum 40 | 40 | p=7 → f_{7/2} | ℓ=3 | 8 | 20 + 8 = **28** |
| 3 | 7–9 | N=4, cum 70 | 70 | p=9 → g_{9/2} | ℓ=4 | 10 | 40 + 10 = **50** |
| 4 | 10–12 | N=5, cum 112 | 112 | p=11 → h_{11/2} | ℓ=5 | 12 | 70 + 12 = **82** |
| 5 | 13–15 | N=6, cum 168 | 168 | p=13 → i_{13/2} | ℓ=6 | 14 | 112 + 14 = **126** |

All seven magic numbers reproduced exactly. The frustration prime p indexes the intruder via the spectroscopic notation j = p/2: f_{7/2}, g_{9/2}, h_{11/2}, i_{13/2}.

### Verification

- Cycle 1 produces the three closed-shell magics from pure 3D HO shells; no intruder needed.
- Cycles 2–5 each lift one orbital from the next HO shell by spin-orbit coupling. The frustration prime p of each cycle matches the 2j of the lifted orbital: 7, 9, 11, 13.
- Total dimensional span: 5 cycles × 3 dims = **15 dimensions**.
- The frustration set {7, 9, 11, 13} is exhausted by cycles 2–5. No additional primes are required, and no prime is reused.

## Mapping to K-nacci ladder

The K-nacci recurrence depth K is itself Fibonacci-indexed: K ∈ {2, 3, 5, 8, 13, 21, 34} = Fib(3)…Fib(9). The cycle index is the position in this sequence:

| Cycle | Dims | Fibonacci K | Frustration prime resolved | Magic produced |
|-------|------|-------------|---------------------------|----------------|
| 1 | 1–3 | K ∈ {2, 3, 5} (within-cycle ladder) | — (no frustration) | 2, 8, 20 |
| 2 | 4–6 | K = 8 | p = 7 | 28 |
| 3 | 7–9 | K = 13 | p = 9 | 50 |
| 4 | 10–12 | K = 21 | p = 11 | 82 |
| 5 | 13–15 | K = 34 | p = 13 | 126 |

Reading: cycle n (n ≥ 2) operates with K = Fib(n+2) and resolves the n-th frustration prime, which equals 2j where j is the lifted-orbital total angular momentum. Cycle 1 is the "pre-frustration" baseline where the three lowest Fibonacci K-values {2, 3, 5} populate the closed-shell trio {2, 8, 20} without needing an intruder.

## Implications for GWC architecture

1. **K-band structural identity.** The K-ladder {2, 3, 5, 8, 13} that GWC v1 implements corresponds to cycles 1+2+3 — i.e., the substrate spans through the second frustration resolution (cycle 3, K=13, prime 9). Cycles 4–5 (K=21, K=34) are out of v1 scope and correspond to dimensions ≥ 10.

2. **Substrate assignment consistency.** Cycle 3 (K=13) substrate candidacy:
   - Photonics-only: hard ceiling near d=11 (per finding 70).
   - Atomic-silicon (Si:Sb donor d=16, Ba+ ion d=13): structurally supported (per finding 73).
   The frustration-cycle reading favors substrates whose native Hilbert dimension matches the cycle's intruder ℓ (=6 for cycle 3, requiring 2·(2·6+1)=14 states; Si:Sb d=16 covers this comfortably; Ba+ d=13 is borderline but exactly the intruder-orbital subspace).

3. **K=8 is cycle 2's K, not cycle 3's.** Cycle 2 resolves prime 7 via the f_{7/2} intruder. Finding 71 located K=7 prevalence locally (geometric frustration showing through in the substrate); finding 72 falsified the strong "K=8 = plasma" form. The clean reading: K=8 indexes the recurrence carrying cycle 2's frustration resolution, while geometric prevalence at K=7 reflects the prime being resolved. These are two views of the same cycle, not a contradiction.

4. **The frustration primes are intruder labels, not separate dimensions.** Each cycle produces one frustration-locked magic by lifting one orbital from the next HO shell. The intruder ℓ value equals (p−1)/2, fixing the orbital geometry uniquely.

## Energy-formula partial confirmation

The original memory derivation (`[[project_magic_numbers_dimensional_confirmation]]`) noted that fitting the magic-number energy spacings yielded a quadratic coefficient ≈ 0.1964, while log10(π/2) = 0.196120. Match: 0.14%.

This is a separate empirical strand (energy spacings, not state counts). It is left as-is pending a fuller derivation of why π/2 appears in the cycle energy ladder; the state-count derivation above is independent and stands on its own.

## Cross-checks and audit

- HO cumulative degeneracies: 2, 8, 20, 40, 70, 112, 168 ✓ (Σ (n+1)(n+2) for n=0..N)
- Intruder degeneracies 2(2ℓ+1) for ℓ=3,4,5,6: 8, 10, 12, 14 ✓
- Magic sums: 2, 8, 20, 28, 50, 82, 126 ✓ (matches experimental nuclear closed-shell numbers exactly)
- Frustration primes {7, 9, 11, 13}: each used exactly once ✓
- Cycle count: 5 ✓; dimensional span: 15 ✓

## Open questions

1. Why does cycle 1 contain three sub-K values {2, 3, 5} but cycles 2–5 contain one K each? Hypothesis: cycle 1 is the "ground" cycle whose three K-values populate the three closed-shell magics directly, while frustration cycles each carry one K + one intruder. Open: whether cycles 2–5 likewise contain sub-K structure that is invisible until the next dimensional opening.

2. The K=21 / K=34 substrates for cycles 4–5 are not in v1 scope. Whether the K-ladder continues physically beyond K=13 in any realizable substrate, or only abstractly in higher-dimensional cycle counting, remains open.

3. The "frustration as resolution mechanism" reading suggests the geometric prevalence at K=7 (finding 71) is a *signature* of cycle-2 resolution rather than a competing substrate axis. This should inform finding-71 framing in the architecture docs.

## See also

- `[[project_magic_numbers_dimensional_confirmation]]` — original memory, supersedes by per-cycle attribution
- `[[project_meta_fibonacci_cycles]]` — K-ladder Fibonacci indexing math
- `architecture/07_levers_and_alternative_routes.md` § Multi-substrate K-ladder — substrate assignments by K-band
- `physics/knacci_physical_interpretation.md` — K = recurrence depth = nonlinear order χ⁽ᴷ⁾ structural identity
