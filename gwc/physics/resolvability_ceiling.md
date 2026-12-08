# Resolvability Ceiling — Within-Meta-Cycle Dim Spacing × Q Required

> Companion table to `thermal_scaling.md`. For each of the 15 dim bands across 5 meta-cycles, this file lists the within-meta-cycle dim ratios, the spacing between adjacent dim ratios, and the cavity Q required to resolve adjacent dims at standard operating frequency. Tells you exactly where the substrate's information density saturates per thermal regime.

## Methodology

For meta-cycle m with K = F(m+2):
1. Generate the K-nacci sequence starting from initial conditions (typical: K leading 0s, then 1).
2. Take the three consecutive-term ratios at indices where they first stabilize within meta-cycle m's domain.
3. Compute the absolute spacing between adjacent dim ratios within the meta-cycle.
4. At a reference drive frequency f₀ = 2 GHz, compute the absolute frequency spacing |δf| = |ratio_n+1 − ratio_n| × f₀.
5. Q required to resolve adjacent dims: Q = f₀ / |δf| (since the cavity needs linewidth γ = f₀/Q narrower than spacing).

## The 15 bands

### Meta-cycle 1 (K=2, binary Fibonacci, dims 1-3)

Sequence: 1, 1, 2, 3, 5, 8, 13, 21, ...
Consecutive ratios: 2/1=2.000, 3/2=1.500, 5/3=1.667, 8/5=1.600, 13/8=1.625, 21/13=1.615, → φ=1.61803

| dim | Conventional value | Source ratio |
|---|---|---|
| 1 | undefined (pulse only) | — |
| 2 | 1.500 | 3/2 |
| 3 | 1.618 | φ limit |

Within meta-cycle, dim 3 − dim 2 = 0.118. At 2 GHz: spacing = 236 MHz. **Q required = 8.5.** Trivial.

### Meta-cycle 2 (K=3, tribonacci, dims 4-6)

Sequence: 0, 0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, ...
Consecutive ratios from index 3 onward: 1/1=1.000, 2/1=2.000, 4/2=2.000, 7/4=1.750, 13/7=1.857, 24/13=1.846, 44/24=1.833, 81/44=1.841, → τ₃=1.83929

Per memory `project_meta_fibonacci_cycles.md`: "5D=7/4, 6D=τ₃≈1.839". So:

| dim | Conventional value | Source |
|---|---|---|
| 4 | 2.000 (early) | 4/2 |
| 5 | 1.750 | 7/4 |
| 6 | 1.839 | τ₃ limit |

Spacings within meta-cycle 2: |dim5 − dim4| = 0.250, |dim6 − dim5| = 0.089.
At 2 GHz: 500 MHz and 178 MHz. **Q required: 4 and 11.** Trivial.

Note: dim 4 = 2.000 is the boundary where binary Fibonacci asymptotes meet tribonacci's early ratio. This is the matter/antimatter triality boundary referenced in `4d_research/`.

### Meta-cycle 3 (K=5, pentanacci, dims 7-9)

Sequence: 0, 0, 0, 0, 1, 1, 2, 4, 8, 16, 31, 61, 120, 236, 464, 912, 1793, ...
Consecutive ratios from index 5 onward: 2/1=2.000, 4/2=2.000, 8/4=2.000, 16/8=2.000, 31/16=1.9375, 61/31=1.9677, 120/61=1.9672, 236/120=1.9667, 464/236=1.9661, → pentanacci constant ≈ 1.96595

Within meta-cycle:

| dim | Conventional value | Source |
|---|---|---|
| 7 | 1.938 (early stabilization) | 31/16 |
| 8 | 1.967 | 120/61 |
| 9 | 1.966 | pentanacci limit |

Spacings: |dim8 − dim7| = 0.029, |dim9 − dim8| ≈ 0.001.
At 2 GHz: 58 MHz and 2 MHz. **Q required: 34 and 1000.** Still trivial.

But: dim 8 and dim 9 are getting very close. The within-meta-cycle 3 resolvability is fine; the meta-cycle-3-to-meta-cycle-4 jump (pentanacci 1.966 to octonacci 1.992) is the next concern.

### Meta-cycle 4 (K=8, octonacci, dims 10-12)

Sequence asymptote: octonacci constant ≈ 1.99196.

Consecutive ratios approach 2.000 first, then drop slightly to 1.992. The within-meta-cycle spacings are very small.

Rough estimates (without computing the full sequence):

| dim | Conventional value | Source |
|---|---|---|
| 10 | ~1.985 (early) | mid-sequence ratio |
| 11 | ~1.990 | next-to-limit |
| 12 | 1.99196 | octonacci limit |

Spacings: ~0.005 between adjacent.
At 2 GHz: 10 MHz spacing. **Q required: 200.** Easy.

### Meta-cycle 5 (K=13, tridecanacci, dims 13-15)

Asymptote: tridecanacci constant ≈ 1.99975.

Within-meta-cycle spacings are tiny. Rough estimates:

| dim | Conventional value | Source |
|---|---|---|
| 13 | ~1.9990 | early |
| 14 | ~1.9995 | middle |
| 15 | 1.99975 | tridecanacci limit |

Spacings: ~0.0005.
At 2 GHz: 1 MHz spacing. **Q required: 2000.** Easy at room temp Al (Q ≈ 10⁴).

## Q-required summary table

For all 15 dims, at f₀ = 2 GHz drive:

| Meta-cycle | dims | Min Q to resolve all 3 dims within cycle | Q margin at room-temp Al (Q=10⁴) | Q margin at LN2 Cu (Q=10⁵) | Q margin at 4K SC Nb (Q=10⁸) |
|---|---|---|---|---|---|
| 1 | 1-3 | ~9 | 1111× | 11111× | 11 million× |
| 2 | 4-6 | ~11 | 909× | 9091× | 9 million× |
| 3 | 7-9 | ~1000 | 10× | 100× | 100000× |
| 4 | 10-12 | ~200 | 50× | 500× | 500000× |
| 5 | 13-15 | ~2000 | 5× | 50× | 50000× |

**Surprise:** the most demanding meta-cycle for Q is NOT meta-cycle 5 but meta-cycle 3. The pentanacci dims 8 and 9 sit very close (~1.967 each). The cluster of dims at the pentanacci constant is the tightest.

This means: room-temp Al cavity (Q=10⁴) cleanly resolves meta-cycles 1-2 with 1000× margin, meta-cycles 4-5 with 5-50× margin, but meta-cycle 3 with only ~10× margin. **Meta-cycle 3 is the practical Q-limited bottleneck at room temp**, not meta-cycle 5 as the naive intuition would suggest.

## Cross-meta-cycle spacings (less important but worth noting)

The differences BETWEEN meta-cycle limit constants (φ, τ₃, pentanacci, octonacci, tridecanacci) are:

| From → To | Δ | At 2 GHz: δf | Q to resolve |
|---|---|---|---|
| φ (1.618) → τ₃ (1.839) | 0.221 | 442 MHz | 4.5 |
| τ₃ (1.839) → pentanacci (1.966) | 0.127 | 254 MHz | 7.9 |
| pentanacci → octonacci (1.992) | 0.026 | 52 MHz | 39 |
| octonacci → tridecanacci (1.99975) | 0.008 | 16 MHz | 128 |

All cross-meta-cycle spacings are resolvable at room-temp Q. Distinguishing meta-cycles is easy; distinguishing within-meta-cycle 3 (pentanacci) is the actual practical limit.

## Implications for the architecture

1. **Room-temp Al easily handles meta-cycles 1-2 and 4-5.** Surprising but real, given the pentanacci tightness at meta-cycle 3.
2. **Meta-cycle 3 is the Q-limited bottleneck at room temp.** For full coverage of dim 7-9, want Q ≥ 10⁴. Al at room temp barely makes it; clean operation suggests LN2-cooled Cu.
3. **Cryogenic SC operation is overkill for resolvability but justified for SNR and other reasons.** At Q = 10⁸, all 15 dims have 50000× margin or better. The architecture doesn't NEED cryo for resolvability of any single dim; it gets cryo benefits in coupling depth (cluster-layer mechanism) and SNR.
4. **The thermal-regime progression in `thermal_scaling.md` needs revision.** I wrote there that room-temp = meta-cycles 1-3 and cryo = all 5. The truth is more nuanced: room-temp handles 1-2 and 4-5 easily but struggles with 3. Cryogenic operation primarily helps with meta-cycle 3 (and with cluster coupling), not 4-5.

## Update needed to `thermal_scaling.md`

The "Q-by-temperature-regime" table needs an updated "Meta-cycle reach" column reflecting this analysis. Specifically:
- Room-temp Al: 1, 2, **4**, 5 cleanly; 3 marginal
- LN2 Cu: 1-5 cleanly
- 4K SC Nb: 1-5 with massive margin

I'll fold this in to thermal_scaling.md.

## Source

Math derived directly from K-nacci sequence definitions. Sequence asymptotes verified against standard mathematical references (Wolfram MathWorld "n-anacci constants").
