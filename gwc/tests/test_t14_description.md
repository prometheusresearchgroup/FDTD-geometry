---
name: t14-pair-connection-sweep-coupling-angle
description: "T-14 pair connection sweep instrumenting the coupling-angle axis. ~21 cluster-centroid-seeded shapes × 5 nearest partners × 3 topologies × 5 α angles × 3 drive freqs × 2 decoh combos ≈ 3150 configs, ~24 h both Hetzner boxes parallel. Tests R-14 P7 (φⁿ resonant ratios) and HPC-014 (phi-inversion in multi-path topologies) on the same data."
metadata:
  type: simulation_sweep
  status: PRE_REGISTERED
  related_test: T-14
  precursors: R-12, R-13, R-14, R-15, R-16, T-13, T-10
  pre_registered_before_launch: 2026-05-15
---

## Scope

Per `[Test Description First]` protocol: this document is the pre-registration for T-14, written BEFORE the producer launches. T-14 is the **first test instrumenting the coupling-angle axis** from `questions.txt` Section E (user's 2026-05-15 directive). All precursor research items (R-12 through R-16) have landed and inform this design.

T-14 instruments **two new axes** that the 682+750 JJ pickles do not have:
1. Coupling angle Δθ in C_potential spiral coordinates (per R-12)
2. Physical rotation α around the connection-channel normal (per R-16)

Plus the existing axes (drive frequency, decoherence A, decoherence B, topology, shape pair).

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-15 (pre-registration) | this session |
| Producer script | `scripts/producers/t14_pair_connection_sweep.py` (TBD post T-13) | this work |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` with E + H vector probes | engine v2 |
| Shape source | extdb v2 (`geometric_master_database_extended_v2.json`) | task #10 |
| Seed shapes (~21) | 7-cluster centroids + 2 nearest-neighbor expansions | T-13 → T-10 NMF re-fit output |
| Partner selection | 5 nearest partners per seed | T-13 7-vector distance |
| Topologies | aperture, near_field, shared_wall | existing pair-test triad |
| α angles | 6 values: {0, π/8, π/4, 3π/8, π/2, 5π/8} | R-16 decision |
| Drive frequencies | 3 values: {F_A_natural, F_B_natural, F_AB_midpoint} | per-pair from T-13 F_TRUE |
| Decoh combinations | 2: (symmetric 0.30,0.30) + (asymmetric 0.20,0.40) | minimal informative split |
| Grid | 256³ (matches JJ wall-material tests) | high resolution for cluster-scale |
| FDTD steps | 3000 | clean FFT |
| Probes per config | N_verts_A + N_verts_B + global × (Ex,Ey,Ez,Hx,Hy,Hz) | per T-13 schema |
| Total configs | 21 × 5 × 3 × 6 × 3 × 2 ≈ 11,340 (reduce to ~3150 via pruning, see below) | |
| Wallclock | ~24 h both Hetzner boxes parallel | 3150 / 32 workers × ~25 min/config / 60 / 24 ≈ 1 day |
| Output dir | `cipher_v12/fdtd_results_t14_pair_alpha/<pair_id>__topo_<T>__alpha<A>__freq<F>__decoh<DA>_<DB>` | |

### Pruning rule (to get from 11K configs to ~3150)

Per-pair, only run the cartesian product if compat_freq(A, B) > 0.3 (per R-13 metric). Pairs with compat_freq ≤ 0.3 are predicted-null and skipped from the full grid; one sentinel config per pair at α=0, sym decoh, midpoint freq is recorded for the null baseline.

Expected retention: ~30% of pairs survive the compat_freq prefilter → 0.3 × 21 × 5 × 3 × 6 × 3 × 2 ≈ 3400 configs.

## Method — definitions

**Cluster-centroid seeding.** After T-13 lands, T-10 re-fits NMF on the phase-aware data. If R-7's effective-rank-~4 finding (3 inert axes) confirms, T-10 may report K=4 not K=7. T-14 uses whichever K T-10 confirms — pick the K cluster centroids as seed shapes. For now, pre-register at K=7 with fallback to K=4.

**Coupling angle Δθ_AB.** Per R-12: `Δθ_AB = 2π · log_τ_K(F_TRUE_B / F_TRUE_A)` where τ_K is the K-arity constant. For cell-layer pairs (most of T-14): K=2, τ_K = φ. **Coupling angle is computed offline** from T-13 baseline F_TRUE values; T-14 records the angle alongside each config for downstream analysis but does not sweep it directly (the sweep happens by selecting partner shapes with varied F_TRUE ratios).

**Relative orientation α.** Per R-16: 1D rotation of cavity B around the connection-channel normal. 6 sample angles. Applied via `verts_B_rotated = verts_B @ R(axis=connection_normal, angle=α).T` before passing to the cavity-mask builder.

**Frequency compatibility compat_freq.** Per R-13: K-nacci-ratio match score. Used as a pre-filter for the pair sweep grid.

**Joint mode complex phase φ_BA.** Per R-15: `arg(vert_spec_A_complex[probe_0, peak_0]) − arg(vert_spec_B_complex[probe_0, peak_0])` at the joint-mode peak. Stored per config.

## Pre-registered predictions

### Aperture (single-path) topology

**P1.** At Δθ_AB = 0 (mod 2π) — i.e. F_TRUE ratio is a power of φ — coupling magnitude maximizes. **φ_BA ≈ 0** (in-phase bonding mode).

**P2.** At Δθ_AB = π — i.e. F_TRUE ratio is φ^(n+0.5) — coupling magnitude minimizes / antiresonates. **φ_BA ≈ π** (anti-phase antibonding mode).

**P3.** α dependence is WEAK (< 10% variation in coupling magnitude across α sweep) — aperture is mostly a phase rotator.

### Near_field (multi-path) topology

**P4.** Phi-inversion per `[[gotcha_phi_inverts_multi_path]]` HPC-014: at Δθ_AB = 0, coupling may show **destructive interference** (φ_BA ≈ π) for specific α values.

**P5.** α dependence is STRONG (> 30% variation in coupling magnitude across α sweep) — the multi-path graph structure changes with α.

**P6.** α resonance pattern: peak coupling at α aligned with cavity B's rotational symmetry order (e.g. α = 2π/N for an N-fold prism shape).

### Shared_wall (multi-path) topology

**P7.** Similar to near_field but moderated by the wall's structure. With PEC walls (current default): closer to near_field behavior. With FSS / plasma walls (per Test JJ-Wall-* queue): radically different — gated on wall-material results.

**P8.** Cross-topology comparison: aperture φ_BA ≈ Δθ_AB linearly. Near_field φ_BA may be ≈ −Δθ_AB or Δθ_AB + π depending on graph. R-15's reconciliation analysis (already pre-registered) gates the magnitude prediction.

### Cross-K-arity (Gap G-4)

**P9.** When the cell-layer pair (K=2) gets analyzed under cluster-K=3 statistics (sliding window of 3 pulses), a discrete jump should appear in joint-mode behavior at decoherence transitions corresponding to the K=2 → K=3 pitch ratio 1.266 (per R-14 P5).

## 2-axis prediction surface (full empirical fit)

After T-14 lands, fit:
```
joint_mode_magnitude = f_topology(Δθ_AB, compat_freq, α; pair_features)
joint_mode_phase    = g_topology(Δθ_AB, compat_freq, α; pair_features)
```

Functional forms tested (R-11 deliverable post-T-14):
- Linear: `magnitude = a₀ + a₁·cos(Δθ) + a₂·compat_freq + a₃·cos(α)`
- Bilinear: includes cross-terms cos(Δθ)·compat_freq, cos(Δθ)·cos(α)
- Non-linear: GP regression on (Δθ, compat_freq, α) per topology

Predicted: bilinear is sufficient for aperture; non-linear required for multi-path topologies.

## Honest-negative protections

**F1.** If T-14 shows NO α dependence in any topology, R-16's α-as-an-axis decision was wrong. Either α is genuinely flat (revisit cluster-graph theory) or the rotation axis chosen was the wrong one (try Euler 3D as escalation per R-16's deferred path).

**F2.** If aperture φ_BA does NOT track Δθ_AB linearly, R-12 spiral metric needs revision. Either C_potential isn't a logarithmic spiral, or the K-arity assignment is wrong, or F_REF needs re-pick.

**F3.** If near_field shows NO phi-inversion, HPC-014's generalization to GWC's cluster-layer topologies is wrong. Document — and the single-path / multi-path split in R-12 needs revisiting.

**F4.** If compat_freq pre-filter is too aggressive (drops too many real-coupling pairs), augment with a low-compat-freq sentinel grid post-hoc.

**F5.** If wallclock exceeds 36 h (vs 24 h prediction), revisit pruning rule or split into Phase B1 / Phase B2.

## Compute scoping

**Per-config**: ~25 min at 256³ on 16-core (per JJ wall-material test baseline). With 32 cores across both boxes, ~50 configs / hour.

**Total**: 3400 configs / 50 per hour = 68 hours = ~3 days wallclock if BOX-1 + BOX-2 run pure-parallel. Original estimate of 24 h was at 128³; the 256³ resolution needed for cluster-scale physics drives the longer time.

**Storage**: 3400 × ~3 MB/config (with E+H vector probes) ≈ 10 GB total. Feasible.

## Dependencies (gate-table)

| Dependency | Status | Required for T-14 launch |
|---|---|---|
| Phase 0 mesh hygiene | DONE | YES (uses extdb v2) |
| T-13 K=2 baseline | PRE-LAUNCH (description done) | YES (provides F_TRUE per shape) |
| T-10 NMF re-fit | not started, gated on T-13 | YES (provides cluster centroids) |
| R-12 spiral metric | DONE | YES |
| R-13 freq compat metric | DONE | YES |
| R-15 phase-vs-spiral angle reconciliation analysis | DOCS DONE, analysis script pending data | partial (recommended before launch) |
| R-16 α parameterization | DONE | YES |
| T-16 non-convex builder | VALIDATED locally | only if stella shapes seed; otherwise skip stella |
| Hetzner queue capacity | both boxes full currently | YES (must finish current queues) |

## Sequencing

1. Phase 0 mesh hygiene + extdb v2 ✓
2. T-13 launches (~3.5 days)
3. T-13 lands → T-10 NMF re-fit (1 day local) → seed shape list
4. R-15 reconciliation analysis on T-13 K=2 baseline data (1 day local)
5. T-14 producer build (1 day local, gated on T-13 producer template)
6. T-14 launches (~3 days)

Total from now to T-14 results: ~8.5 days.

## Sources

- R-12: `physics/c_potential_metric.md` — spiral metric source
- R-13: `physics/frequency_compatibility_metric.md` — compat_freq scalar
- R-14: `tests/lookup_findings/50_knacci_rg_flow_derivation_2026-05-15.md` — φⁿ resonant ratios pre-registration
- R-15: `physics/coupling_angles_reconciliation.md` — phase-vs-spiral angle test
- R-16: `tests/alpha_parameterization_decision.md` — α design
- R-7: `tests/lookup_findings/52_info_density_fingerprint_2026-05-15.md` — NMF effective rank ~4 (informs K=4 vs K=7 seed selection)
- T-13 description: `tests/test_t13_description.md`
- HPC-014 phi-inversion: memory `[[gotcha_phi_inverts_multi_path]]`
- Existing pair-test producers: `test_jj_fibonacci_stack.py` (template for the new T-14 producer)
- Wall-material test pattern: `test_jj_wall_sigma.py`, `test_jj_wall_fss.py`, `test_jj_wall_plasma.py` (256³ pair-test reference)

## Cross-references

R-11 (compositional operator algebra — fits the 2-axis prediction surface to T-14 data), T-10 (provides cluster centroids), T-15 (triple-cell follow-on; uses T-14 results to seed 3-cell configs), `[[gotcha_phi_inverts_multi_path]]`, `[[gotcha_c_over_4r_heuristic_wrong]]`, Section E + F of `questions.txt`.
