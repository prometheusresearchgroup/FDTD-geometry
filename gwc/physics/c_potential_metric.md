# C_potential Metric Structure — Compton-Frequency Spiral

> R-12 formalization. Builds on R-14 K-nacci RG-flow output. Operationalizes the coupling-angle construct from `questions.txt` Section E. Inputs from R-14 are concrete: spiral pitch values ln(τ_K)/(2π) per K-arity layer, with the K-nacci constants τ_K computed to 16+ digits.

## Why this document exists

Per the 2026-05-15 user direction, C_potential is a 3D spiral manifold. Each shape under a drive occupies a point in this manifold; two shapes that couple have an angular separation Δθ that's the geometric component of their coupling. Frequency compatibility is a separate (spectral) feature. The 2-axis prediction surface is (Δθ, freq_compat) → coupling outcome.

This document pins down the math so T-14 (the pair connection sweep) has a defensible metric to compute Δθ from, and so future analysis has an unambiguous "where is shape X in C_potential" answer.

## Coordinate system

C_potential is parameterized by **three** coordinates per shape, per drive context:

| Coord | Symbol | Domain | Physical meaning |
|---|---|---|---|
| Radial | r | ℝ⁺ | Compton-frequency-equivalent radius (per F_TRUE) |
| Angular | θ | [0, 2π) per revolution; ℝ for unwrapped | Position around the K-arity spiral |
| Depth | z | [0.0, 0.5] | Decoherence depth (existing project convention) |

### Radial coordinate r

For a cavity mode with dominant peak F_TRUE (from `cipher_v12/cavity_eigenfrequencies.json` — required per `[[gotcha_c_over_4r_heuristic_wrong]]`):

```
r_shape = F_TRUE_shape / F_REF
```

where **F_REF** is the cell-layer reference: the octahedron's dominant K=2 mode, F_REF = F_TRUE_octahedron ≈ 1.5 GHz (to be confirmed from cavity_eigenfrequencies.json octahedron entry).

Why Compton frequency: for an EM cavity mode at frequency ν, the photon energy is E = hν. The mass-equivalent via E = m·c² gives a Compton-frequency interpretation: ν_C = mc²/h = ν itself for a single-photon excitation. So r_shape is the cavity's mass-equivalent (in dimensionless units, normalized to the cell-layer reference).

### Angular coordinate θ

The spiral is **logarithmic** with pitch determined by the K-arity layer the shape inhabits:

```
r(θ) = r₀ · τ_K^(θ / 2π)
```

Equivalently:

```
θ_shape = 2π · log_τ_K(r_shape / r₀)
```

where r₀ is the spiral origin (chosen so that the cell-layer reference shape has θ = 0).

**K-arity layer per shape**: which spiral does a shape sit on? Determined by the shape's structural scale:
- Cell-layer (K=2): single-cavity primitives (619-catalog single shapes)
- Cluster-layer (K=3): coupled pairs (the 682-config JJ data)
- Region-layer (K=5): coupled clusters (Test H queue, not yet measured)
- Device-layer (K=8): coupled regions (architectural target, not measured)

For T-13 + T-14, we're working at K=2 (cell) and K=3 (cluster). R-14 values:

| K-arity | τ_K (R-14) | Spiral pitch = ln(τ_K)/(2π) (rad/rev) |
|---|---|---|
| K=2 (cell) | 1.618033988749895 (φ) | 0.07658724063250828 |
| K=3 (cluster) | 1.839286755214161 | 0.09698549917661834 |

**Pitch interpretation**: one full revolution around the cell-layer spiral multiplies r by φ. One full revolution around the cluster-layer spiral multiplies r by τ₃ ≈ 1.839.

### Depth coordinate z

`z = decoherence` (existing project convention). Each shape's K=2 baseline produces a trajectory through z as decoherence sweeps 0.1 → 0.5. The trajectory's projection onto (r, θ) reveals how strongly the shape moves through the spiral as it transitions from deep-coherent to surface.

## Coupling angle (the key deliverable)

For two shapes A and B at radii r_A, r_B on the **same** K-arity spiral:

```
Δθ_AB = 2π · log_τ_K(r_B / r_A)
```

Equivalently:

```
Δθ_AB = (θ_B − θ_A) mod 2π   (using unwrapped θ)
```

**Resonant ratios** (per R-14 P7): for K=2 cell-layer, Δθ = 0 mod 2π iff r_B / r_A = φⁿ for integer n. The first few resonant ratios:

| n | φⁿ | F_TRUE_B / F_TRUE_A |
|---|---|---|
| −2 | 0.381966 | 0.382 |
| −1 | 0.618034 | 0.618 |
| 0 | 1.000000 | 1.000 |
| +1 | 1.618034 | 1.618 |
| +2 | 2.618034 | 2.618 |

Pre-registered (T-14): pairs with F_TRUE ratios near these values should show constructive coupling for **single-path topologies (aperture)**.

## ⚠️ Critical multi-path caveat

Per memory `[[gotcha_phi_inverts_multi_path]]` (HPC-014 finding, HIGH severity):

> "HPC-014 showed phi INVERTS in multi-path topologies. Do not assume phi is universally best — it depends on graph structure."

The clean Δθ=0 → constructive coupling rule above **assumes single-path topology** (e.g. aperture, where there's one electromagnetic connection between cavities). For multi-path topologies:

| Topology | Path count | Expected rule |
|---|---|---|
| aperture | 1 (single hole) | Δθ=0 → resonate; Δθ=π → destruct |
| near_field | 2+ (field overlap via multiple field components) | **May INVERT**: Δθ=0 → destruct; Δθ=π → resonate, for specific graph structures |
| shared_wall | 2+ (wall + edge paths) | **May INVERT** depending on wall material structure |

**T-14 must split the φⁿ resonant-ratio prediction by topology class** — one prediction per topology, not a single universal rule.

## Cross-K-arity coupling (Gap G-4)

When a cell-layer (K=2) shape couples with a cluster-layer (K=3) entity (e.g. the triple-cell test T-15 where 3 single cells form a cluster), they sit on **different spirals**. The spiral pitch ratio is:

```
pitch_K3 / pitch_K2 = 0.097 / 0.0766 ≈ 1.266
```

This is the "interface friction" between layers. T-15 should observe this discontinuity in joint-mode behavior at the layer transition (per R-14 P5).

## Worked example

Pre-mesh-completion data: octahedron F_TRUE ≈ 1.5 GHz (cell-layer reference, r=1, θ=0). Bicone F_TRUE ≈ TBD from new T-13 data. Hypothetical example: if bicone F_TRUE = 2.43 GHz:

```
r_bicone = 2.43 / 1.5 = 1.620 ≈ φ
θ_bicone = 2π · log_φ(1.620) ≈ 2π · 1.0 ≈ 2π ≈ 0 mod 2π
Δθ_octa_bicone ≈ 0   ↦ predicted CONSTRUCTIVE coupling at aperture topology
```

The phi-inversion caveat says near_field topology between octa-bicone may show OPPOSITE behavior.

## What this enables downstream

1. **T-14 prediction pre-registration**: compute Δθ for each (A, B) pair in the cluster-centroid-seeded T-14 sweep, separately predict outcome per topology class.
2. **R-13 frequency compatibility**: the second axis (separate from Δθ). Decoupled from this metric work; can be defined independently.
3. **R-15 phase-vs-spiral angle reconciliation**: the bonding/antibonding phase angle from the joint-mode data is a candidate observable of Δθ. R-15 will test whether bonding/antibonding phase ≈ Δθ_AB (mod π).
4. **R-16 α parameterization**: the physical rotation α is a separate axis from Δθ. R-16 chooses how to sweep α.

## Open implementation questions

- **F_REF choice**: octahedron K=2 mode is the proposed cell-layer reference. After T-13 lands, verify that octahedron's F_TRUE is the median or natural minimum of the cell-layer spiral (currently chosen for convenience).
- **K-arity assignment per shape**: for single-cavity catalog entries, all 600 sit on K=2 by definition. For dipyramid / antiprism families with internal multi-cavity-like topology, is K=2 the right layer? Open. T-13 + T-14 data will inform.
- **Spiral origin r₀**: convention chosen as F_REF (r=1 ↔ θ=0). This places octahedron at the origin of the cell-layer spiral. Alternative: choose r₀ = smallest F_TRUE in the catalog. Empirical pick after T-13.

## Honest-negative protections

Per `[[feedback_intellectual_honesty_first]]`:

- **F1**: If T-13 K=2 baseline shows F_TRUE distributions that DON'T cluster at φⁿ ratios, the Compton-spiral hypothesis is wrong. Document and abandon. Section E2 of questions.txt needs revision.
- **F2**: If phi-inversion does NOT match the multi-path/single-path split observed in T-14, the HPC-014 generalization may not apply to GWC's cluster topologies. Document and refine.
- **F3**: If 7-expression NMF re-fit (T-10) shows the 7 axes are NOT geometry-stable across drives, the cluster-spiral interpretation may be drive-dependent. Reconsider.

## Sources

- R-14: `tests/lookup_findings/50_knacci_rg_flow_derivation_2026-05-15.md` (spiral pitch values + φⁿ resonant ratios + cross-K-arity pitch jump)
- R-14 raw output: `physics/knacci_rg_flow_results.json` (16-digit precision τ_K values)
- Section E + F of `questions.txt` (2026-05-15) — coupling angle + K-nacci RG context
- Compton wavelength + photon energy: standard textbook (Jackson, *Classical Electrodynamics*, 3rd ed. §10)
- F_TRUE table: `cipher_v12/cavity_eigenfrequencies.json` (per `[[gotcha_c_over_4r_heuristic_wrong]]`)
- HPC-014 phi-inversion: memory `[[gotcha_phi_inverts_multi_path]]` (HIGH severity)

## Cross-references

`[[knacci_physical_interpretation]]` (state-accumulation interpretation of K-nacci, the temporal companion to this spatial spiral metric), `[[fibonacci_bands]]` (cycle/dimension structure), `[[gotcha_phi_inverts_multi_path]]` (multi-path caveat), `[[gotcha_c_over_4r_heuristic_wrong]]` (use F_TRUE, not c/(4R)), R-13 (frequency compat scalar — paired with this metric), R-15 (phase-vs-spiral angle reconciliation — tests this metric against bonding/antibonding data), T-14 (pair connection sweep — primary consumer), questions.txt Section E (coupling-angle construct origin), questions.txt Section F (K-nacci RG context informing pitch).
