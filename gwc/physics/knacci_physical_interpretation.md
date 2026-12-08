# K-nacci Constants — Physical Interpretation in GWC

> The K-nacci constants are NOT mode-frequency ratios. They are the dominant eigenvalues of the K-nacci transition matrix, which tells you the per-cycle growth rate of accumulated state. This file pins down what K-nacci means physically in the substrate.

## The puzzle from `02_cluster_coupled_mode_analysis.md`

A naive reading of "cluster K=3 = tribonacci ratio τ₃ ≈ 1.83929" suggests that a 3-cavity coupled cluster should exhibit mode frequencies whose ratio is τ₃.

But coupled-mode theory for 3 identical cavities (ω₀ each, κ coupling) gives modes at:
- ω₋ = ω₀ − √2·κ
- ω_mid = ω₀
- ω₊ = ω₀ + √2·κ

Ratio ω₊/ω_mid = 1 + √2(κ/ω₀). For ω₀ = 1.5 GHz, κ = 2.5 MHz: ratio ≈ 1.00236. Nowhere near τ₃ = 1.839.

So the K-nacci connection isn't at the mode-frequency-ratio level. What is it?

## The K-nacci transition matrix

A K-nacci recurrence T(n) = T(n−1) + T(n−2) + ... + T(n−K) has a companion matrix:

```
For K=2:        For K=3:           For K=5:
[1 1]           [1 1 1]            [1 1 1 1 1]
[1 0]           [1 0 0]            [1 0 0 0 0]
                [0 1 0]            [0 1 0 0 0]
                                   [0 0 1 0 0]
                                   [0 0 0 1 0]
```

The companion matrix's dominant (real, largest-modulus) eigenvalue IS the K-nacci constant:
- K=2 → eigenvalue = φ ≈ 1.61803
- K=3 → eigenvalue = τ₃ ≈ 1.83929
- K=5 → eigenvalue ≈ 1.96595
- K=8 → eigenvalue ≈ 1.99196
- K=13 → eigenvalue ≈ 1.99975

The companion matrix tells you: if you have a vector of the last K state values, applying the matrix once gives you the next K-vector (with the new T(n) at the top). The dominant eigenvalue is the per-application growth rate of the state magnitude.

## Mapping to the GWC substrate

The substrate accumulates state across pulse-rest cycles. Per the f|t framework:

```
State at end of cycle n+1 = (sum of contributions from last K cycles' states)
```

For the cell layer, K=2 means each new cycle's accumulated state depends on the last 2 cycles' states. This is the BINARY MIXING the compiler interface document references — and it matches the f|t recurrence in TLT-001 ("each frame builds on the previous frame," extended to K=2 frames).

For a cluster (K=3), the cluster-scale accumulated state at end of cycle n+1 depends on the last 3 cycles of cell-scale state inputs. This is the TRIBONACCI MIXING at the cluster scale.

**Physical interpretation:** the K-nacci constant is the per-cycle GROWTH RATE of accumulated state under the K-arity mixing rule. Not a mode-frequency ratio. Not a spatial ratio. A TEMPORAL state-accumulation rate per drive-rest cycle.

## What this means for cavity drive

Two-cavity coupled-mode theory (which gives ω± = ω₀ ± κ) is the STEADY-STATE response of an oscillator system. It tells you what frequencies you can drive at, not how fast state accumulates.

GWC operates in a PULSED-DRIVE-AND-REST regime (f|t cycles), not steady-state CW drive. Each cycle deposits energy into the cavity modes, the rest period decoheres some state away, the next cycle deposits more. The substrate's accumulated state across many cycles grows according to a recurrence rule, and THAT recurrence rule's dominant eigenvalue is the K-nacci constant.

So:
- Coupled-mode theory tells us the LINEWIDTH and MODE STRUCTURE (binding for what drive frequencies excite what modes).
- K-nacci recurrence tells us the STATE EVOLUTION across cycles (binding for the cumulative compute capacity).

These are orthogonal questions. Both true.

## What this changes about the staging proposal

The earlier framing said "cluster = K=3 tribonacci mixing" without pinning whether that meant frequency ratio or temporal evolution. Now it's pinned:

- Cell-layer compute: each cycle, the cell's accumulated state evolves under K=2 binary recurrence. Growth rate φ per cycle.
- Cluster-layer compute: each cycle, the cluster's accumulated state evolves under K=3 tribonacci recurrence. Growth rate τ₃ per cycle.
- Region: K=5, growth τ₅.
- Device: K=8, growth τ₈.

The "growth rate" here is the state norm per cycle under the recurrence rule. Higher K = faster accumulation per cycle (closer to 2 = doubling each cycle).

**Important corollary:** the per-cycle growth rate per scale gives a hard prediction the compiler should be able to verify. After N cycles of drive at the cluster layer, the cluster's accumulated state norm should grow approximately as τ₃^N (modulo dissipation). This is measurable in a coupled-mode FDTD multi-chamber sim with successive drives.

## Connection to the dim_context band claim

The dim_context band (e.g., {2,3}, {3,5}, {5,8}) is the FIBONACCI-PAIR ratio of the cavity's eigenvalue spectrum — a static / geometric property of a single cavity's modes. Cipher v12 reads it via CN-based classification.

The K-nacci recurrence is the TEMPORAL ACCUMULATION rule of state across cycles at a given architectural scale.

These two are different even though both involve Fibonacci-family numbers. A single cavity has a fixed dim_context band (set by geometry). Across scales, the K-nacci accumulation rate changes (set by architecture). Both can be active simultaneously and are not in conflict.

**Practical compiler implication:** the compiler picks (a) which dim_context band a cell reads in, and (b) which K-nacci accumulation rule applies at the active scale. These are two separate parameter selections, not one collapsed parameter.

## Drive frequency, K-nacci, and meta-cycle selection

Test V (pending launch) drives at the K-nacci CONSTANTS as frequencies. The hypothesis there is that drive frequency at, say, τ₃ × f₀ biases mode subset selection toward the meta-cycle 2 organizing topology.

If this works, here's why it works (now that we have the right interpretation): the cavity's mode spectrum has eigenvalue ratios that may cluster around specific organizing topologies (per cipher v12 framework). Driving at a K-nacci constant frequency may preferentially excite the modes whose eigenvalue ratio CLASS matches that K-nacci constant. Mode ratio class is a discrete property (not the literal frequency ratio between modes); it's about which Fibonacci-pair structure the mode amplitudes follow.

If Test V doesn't show clean band selection at K-nacci constants, the implication is that K-nacci constants are NOT a drive-frequency lever — they're an architectural temporal-accumulation rule, period. Either result is informative.

## Math sketch — K=3 cluster growth verification

Consider 3 cavities in a chain with weak coupling κ << ω₀, drive cycle period T_cycle = 1/f.

Define s_i(n) = state amplitude in cavity i at end of cycle n.

If we set up the drive pattern so that each cycle's drive injection into cavity 1 is offset by the previous cycle's transmitted amplitude into cavity 1 from cavities 2 and 3 during the rest period, the recurrence approaches:

```
s_1(n+1) = α [s_1(n) + s_2(n) + s_3(n)]
```

where α is a per-cycle gain. After K=3 cycles, s_1 has accumulated state proportional to the tribonacci sequence. The asymptotic per-cycle growth rate is α·τ₃.

For the substrate to operate "in the K=3 regime," α must be tuned such that the cluster accumulates state across cycles in the tribonacci pattern. This is a DRIVE-SCHEDULE design constraint, not just a geometry constraint.

**Compiler implication:** the compiler's cluster-layer ops must emit drive schedules whose per-cycle inputs sum to the previous K=3 cycles' outputs (or some constant multiple). This is what "tribonacci mixing op" actually means in compiler IR. Pending compiler ADR 0007.

## What's open

- The above "growth rate τ_K per cycle" interpretation is the most coherent reading of the framework I can construct from the documents. It needs explicit confirmation from the user that this matches the original intent.
- The Test V design (K-nacci-constants drive sweep) doesn't directly test the per-cycle growth rate; it tests drive-frequency band selection. A separate Test W would measure cluster-state growth across N cycles to confirm τ₃ scaling at the cluster scale.

## Pointers

- `physics/fibonacci_bands.md` — the dim_context band axis (static / geometric)
- `architecture/02_cluster_coupled_mode_analysis.md` — coupled-mode theory for cluster coupling (steady-state mode structure)
- `tests/test_v_description.md` — drive-frequency band selection test
- TLT-001 (`time_ledger_theory/tlt tests/TLT-001_foundation_pathway.txt`) — sequential frame accumulation under f|t
