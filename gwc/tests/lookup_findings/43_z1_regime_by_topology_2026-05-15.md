---
name: 43-z1-regime-by-topology
description: "JJ pickle hybridization-regime distribution by topology. Aperture 27.2% non-INDEPENDENT (vs near_field 0%, shared_wall 0.5%) — INVERTS the prior assumption that aperture coupling is dead. Aperture is the richest topology in the JJ pickle for active coupling mechanisms. Original interpretation (-41 dB aperture FALSIFIED) was scope-specific; CMT v2 v4-notation analysis reveals broader coupling life."
metadata:
  node_type: finding
  type: analysis
  status: REPRODUCIBLE
---

## Test parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Input file | `data/pair_notation_v4_populated.json` | A4.1 task — CMT v1 + v2 populator output |
| Total entries | 682 | Pre-A1 BOX-1 pickle config count (canonical) |
| Engine | `tpu_resim_engine_v2.py` (BOX-1, 2026-05-12 snapshot) | snapshot at `data/2026_05_14_pull/_scripts/full_phase1_2026-05-12T04-33-07/` |
| Geometry params | NX = 128, R_cells = 22, DX = 2.5 mm | as documented in `test_jj_fibonacci_stack.py` snapshot |
| dt | ≈ 4.76 ps (CFL `0.99·dx/(c·√3)`) | engine `EMFDTD3D.__init__` |
| N_STEPS | 7777 (per cipher v12 producer convention) | snapshot harness |
| Drive | injection_pulsed_ft at F_FUNDAMENTAL = c/(4·R·DX) = **1.364 GHz** (heuristic; see `[[gotcha_c_over_4r_heuristic_wrong]]`) | snapshot harness |
| Topology subset | aperture (gap=8), near_field (gap=4), shared_wall (gap=0) | per topology builder |
| Phase 1 scope | `full_phase1` (250 + 225 + 207 = 682 configs) | `_generate_phase1_configs('full_phase1')` |
| CMT v1 populator | `populate_pair_notation_v4.py` (deterministic Q=π·BW γ derivation per A4.1) | `data/analyses/` |
| Analysis script | `data/analyses/z1_regime_by_topology/run.py` | this finding |

## Method

Group 682 v4-populated entries by topology (from `config_id` substring match `__aperture_` / `__near_field_` / `__shared_wall_`). Count `hybridization_regime` enum values (`INDEPENDENT` / `PERTURBED` / `HYBRIDIZED` / `MERGED` / `CHAOTIC`) and `coupling_mechanism` enum values per topology.

## Results — exact counts

### Hybridization regime by topology

| topology | INDEPENDENT | PERTURBED | HYBRIDIZED | MERGED | CHAOTIC | total | pct non-INDEPENDENT |
|---|---|---|---|---|---|---|---|
| aperture | 182 | 64 | 0 | 0 | 4 | 250 | **27.2 %** |
| near_field | 225 | 0 | 0 | 0 | 0 | 225 | 0.0 % |
| shared_wall | 205 | 1 | 0 | 0 | 0 | 206 | 0.5 % |

### Coupling mechanism by topology

| topology | CHEBYSHEV-LOCK | DETUNED-PARTIAL | DISPERSIVE-SHIFT | PARAMETRIC | RESONANT-EXCHANGE |
|---|---|---|---|---|---|
| aperture (n=250) | 12 | 115 | 27 | 36 | 60 |
| near_field (n=225) | 4 | 18 | 137 | 31 | 35 |
| shared_wall (n=206) | 4 | 25 | 112 | 28 | 37 |

### Shared_wall by shape (cluster-mechanism check)

| shape | INDEP / total |
|---|---|
| bicone | 50/50 |
| octahedron | 49/50 |
| prism_7fold | 50/50 |
| prism_11fold | 50/50 |
| prism_13fold | 6/6 |

## Two-context interpretation

### Context A (original framing prior to 2026-05-15)

Aperture coupling FALSIFIED at -41 dB (HPC-038 era, single-aperture CRIT-target measurement at one geometry/frequency). Shared_wall positioned as the validated cluster-coupling mechanism for the GWC architecture.

Reading Z1 under that context: aperture being non-INDEPENDENT in 27% of JJ configs is surprising. Either the -41 dB falsification was scope-specific to a particular geometry / probe / drive frequency, OR the CMT v2 v4 notation is over-classifying aperture as coupled.

### Context B (harmonic-compute paradigm, post-2026-05-15)

`hybridization_regime` per `[[project_harmonic_compute_paradigm_clean_room]]` is a fingerprint-mixing-degree descriptor, NOT a gate-compute viability label. INDEPENDENT = preserves cavity isolation (USEFUL for parallelism). Non-INDEPENDENT = fingerprint mixing between cavities (USEFUL for cluster compute primitives).

Under Context B: aperture being 27% non-INDEPENDENT means aperture topology DOES host cluster-level fingerprint mixing in the JJ-scope coupling regime tested. Near_field at 0% and shared_wall at 0.5% means those topologies stay in independent-cavity regime at the JJ coupling values — they preserve isolation. **All three are valid compute primitives**; they sit at different ends of the fingerprint-mixing spectrum.

The "aperture FALSIFIED at -41 dB" finding remains true for its specific scope (the original CRIT-target was a particular geometry/frequency aperture); the broader claim that aperture coupling is dead does not survive the v4-notation aggregate.

## Cross-topology mechanism contrast

- **Aperture** is the only topology with substantial CHEBYSHEV-LOCK (12) and the highest DETUNED-PARTIAL (115), RESONANT-EXCHANGE (60), and PARAMETRIC (36) counts. Lowest DISPERSIVE-SHIFT (27).
- **Near_field** + **shared_wall** are remarkably similar: DISPERSIVE-SHIFT dominates (137 / 112), with DETUNED-PARTIAL second (18 / 25). The mechanism distributions are within ~10 % of each other.
- DISPERSIVE-SHIFT is the perturbative-coupling-via-detuning mechanism in CMT — consistent with weak inter-cavity field overlap, which is what near_field + shared_wall (PEC partition) would produce.

## What this implies for current work

1. **Hetero-pair F1 (currently running on BOX-2 PID 36701, 270 configs):** aperture is the topology where the cluster-coupling test has the most existing structure. Expect hetero-pair aperture configs to show the largest non-INDEPENDENT lift, since shape mismatch adds geometric anisotropy on top of aperture's already-active coupling-mechanism set.
2. **Wave-2 retune programmatic continuity:** BC-Trap-Composite uses `near_field` topology (gap=4) which Z1 shows is 100% INDEPENDENT in homo-bicone configs. That's consistent with the BC-Trap baseline (mag_ratio ≈ 1.0003 = uncoupled-regime null). The Lorentz-BMG infill RETUNE is what introduces coupling (κ ≈ 115 MHz measurable in retune); without infill, the cavity pair stays INDEPENDENT.
3. **Cluster-layer validation gate:** the JJ pickle's near_field + shared_wall configs (0 / 0.5 % non-INDEPENDENT) confirm that without amorphous-cell engine extension (or in-cavity Lorentz infill), the JJ-scope coupling values aren't strong enough to push pair configs out of INDEPENDENT regime in those topologies. **Aperture provides a 250-config laboratory for cluster-mechanism characterization without needing the engine extension first.**

## Sources

- Input pickle (canonical): `data/2026_05_14_pull/results_test_jj/` (BOX-1 baseline)
- v4 populator: `data/analyses/populate_pair_notation_v4_v2.py` (per `[[project_session_checklist_2026-05-14]]` A4.1)
- Architecture: `[[project_harmonic_compute_paradigm_clean_room]]`, `[[project_layer2_cmt_methodology]]`
- Falsification context for aperture: HPC-038 retraction (LIT_REVIEW_SUMMARY pre-2026-05-15)
- This finding's script + raw results: `data/analyses/z1_regime_by_topology/{run.py, summary.json}`

## Cross-references

`[[gotcha_c_over_4r_heuristic_wrong]]` (the heuristic drive freq used here), `[[project_harmonic_compute_paradigm_clean_room]]` (paradigm framing), `[[project_layer2_cmt_methodology]]` (CMT v2 methodology that produced these classifications). Finding doc 24 (CMT v2 baseline) is the parent methodology doc.
