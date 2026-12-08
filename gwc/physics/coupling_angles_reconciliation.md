# Phase Angle vs Spiral Angle Reconciliation — R-15

> User question G-5 (2026-05-15): the bonding/antibonding phase angle (from BOX-2 phase-preserving 750-config pickle) and the spiral angle Δθ in C_potential (from R-12) — are they the same object expressed in different coordinates, or two independent angles?

## The two angles

### Angle 1 — bonding/antibonding phase (φ_BA)

From the phase-preserving probe data (Thread 18 finding doc 39 + the JJ-CL family):

```
φ_BA = arg( vert_spec_A_complex[probe_0, peak_0] ) − arg( vert_spec_B_complex[probe_0, peak_0] )
```

i.e. the **complex phase difference** between cavity-A's probe-0 contribution and cavity-B's probe-0 contribution at the joint-mode peak frequency.

**Interpretation**: φ_BA = 0 ↔ in-phase oscillation = BONDING mode. φ_BA = π ↔ anti-phase = ANTIBONDING mode. Intermediate → mixed.

**Observable**: directly measurable from the existing 750-config pickle once it syncs. No new sims needed.

### Angle 2 — spiral angle Δθ_AB in C_potential (per R-12)

From R-12:

```
Δθ_AB = 2π · log_τ_K(F_TRUE_B / F_TRUE_A)
```

**Interpretation**: angular separation between A and B on the K-arity spiral, parameterized by Compton-frequency radii.

**Observable**: computed from per-cavity F_TRUE values (independent K=2 baseline runs, no pair data needed).

## Are they the same?

**Same coordinate? No.**

φ_BA is a phase in the complex plane of the SHARED joint mode (one observable per pair).
Δθ_AB is a position differential along a 1D manifold (the K-nacci spiral) — computed from two independent shapes' F_TRUE values, no joint observable.

**Same underlying object? Hypothesis: YES, with topology-dependent transformation.**

The hypothesis to test: for each (A, B) pair under each topology, there exists a topology-specific function f_topo such that:

```
φ_BA = f_topo(Δθ_AB, compat_freq_AB)
```

For **single-path topologies (aperture)**: predicted f_aperture is the identity-like mapping. Two cavities at Δθ=0 (resonant ratio) couple constructively → joint mode is in-phase → φ_BA = 0. Two cavities at Δθ=π (half-revolution offset) couple destructively → joint mode is anti-phase → φ_BA = π.

For **multi-path topologies (near_field, shared_wall)**: predicted f_topo INVERTS per HPC-014. Δθ=0 → joint mode is anti-phase (φ_BA = π) for certain graph structures.

## Empirical test (computable NOW from existing data)

The 750-config phase-preserving pickle has the data to answer this. For each config:
1. Extract F_TRUE_A and F_TRUE_B from the per-cavity baselines (baselineA, baselineB).
2. Compute Δθ_AB = 2π · log_φ(F_TRUE_B / F_TRUE_A) per R-12.
3. Extract φ_BA from joint-mode probe phases per Thread 18 method.
4. Plot φ_BA vs Δθ_AB, split by topology class.

**Prediction**:
- aperture: linear correlation φ_BA ≈ Δθ_AB
- near_field: linear correlation with INVERTED slope (φ_BA ≈ −Δθ_AB or Δθ_AB + π)
- shared_wall: depends on wall material; with current PEC walls, similar to near_field

If observed correlation is null in both topologies, the hypothesis is wrong → the two angles ARE independent and the 2-axis prediction surface (R-12 + R-13) is necessary (not redundant).

If correlation is strong in aperture but null in multi-path topologies, partial confirmation: spiral angle predicts phase angle in single-path regime only.

## Implementation pointer

Script to write: `scripts/r15_reconcile_phase_spiral_angles.py`. Inputs: BOX-2 750-config phase-preserving pickle (post-sync). Outputs: `analyses/r15_phase_vs_spiral_angle/correlation_per_topology.json` + scatter plots.

This is **read-only on existing data** — no new sims required. Can run as soon as the BOX-2 producer-fix re-run pickle syncs to local.

## What this resolves

If the two angles ARE related: R-12 spiral metric is THE coupling-prediction axis; R-13 frequency compat is a magnitude modulator on top.

If they ARE independent: T-14 needs both axes explicitly. The 2-axis prediction surface (Δθ, compat_freq) becomes the operative framework with neither subsumable in the other.

## Honest-negative protections

- **F1**: If correlation analysis shows the two angles are uncorrelated AT ALL (R² < 0.1 across all topologies), revisit the spiral hypothesis from R-12. Maybe the C_potential manifold is not a logarithmic spiral after all.
- **F2**: If correlation is strong but the SIGN of the slope is unpredictable per topology (not following the single-path/multi-path split), HPC-014's phi-inversion may not generalize cleanly. Document and revise.
- **F3**: If φ_BA distributions are dominated by drive-parameter imbalance (per the Thread 31 / Thread 20 honest-negative findings on the existing pickles), the phase signal is not topology-resolvable in current data — flag for re-run with symmetric injection.

## Sources

- Thread 18: `tests/lookup_findings/39_thread18_bonding_parity_2026-05-15.md` (bonding/antibonding phase method)
- Thread 20: `tests/lookup_findings/41_thread20_postselection_phase_aware_2026-05-15.md` (drive-asymmetry-dominated null on prior phase analyses — relevant honest-negative precedent)
- Thread 31: `tests/lookup_findings/30_info_theoretic_flow_2026-05-14.md` (drive-asymmetry dominates information-flow analysis)
- R-12 spiral metric: `physics/c_potential_metric.md` (the spiral angle definition)
- BOX-2 750-config pickle: `data/2026_05_14_pull/` once synced from BOX-2 producer-fix re-run

## Cross-references

R-12 (spiral angle source), R-13 (frequency compat — companion axis if independence holds), T-14 (gated on R-15 outcome), `[[gotcha_phi_inverts_multi_path]]` (the inversion rule R-15 tests).
