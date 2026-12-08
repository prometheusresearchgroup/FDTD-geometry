# Wall-Material Test Build Strategy

Created 2026-05-12 to coordinate parallel build of the three shared-wall material tests:
- Test JJ-Wall-σ (finite-σ uniform wall)
- Test JJ-Wall-FSS (patterned PEC with split-ring resonator array)
- Test JJ-Wall-Plasma (glass-plasma-glass sandwich with Drude middle layer)

Pre-registered test descriptions live at:
`/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_wall_{sigma,fss,plasma}_description.md`

## Engine API contract (binding for all four agents)

A new file `tpu_resim_engine_v2.py` (sibling to `tpu_resim_engine.py`, NOT a replacement) provides extended material support. The v1 PEC engine remains untouched and continues serving the running JJ sweep.

### Constructor

```python
from tpu_resim_engine_v2 import EMFDTD3DMaterial

sim = EMFDTD3DMaterial(
    # Geometry
    nx=128, ny=128, nz=128, dx=1.72e-3,
    pec_mask=None,           # 3D bool, True where conductor is perfect
    # Optional per-cell material grids (all default to vacuum/lossless if None)
    eps_r_grid=None,         # 3D float, relative permittivity; defaults to 1.0
    sigma_grid=None,         # 3D float, ohmic conductivity (S/m); defaults to 0.0
    drude_omega_p_grid=None, # 3D float, plasma frequency (rad/s); 0 means no Drude term
    drude_gamma_grid=None,   # 3D float, collision rate (rad/s); ignored where omega_p=0
)
```

### Per-cell update logic (specification)

For each Yee E-field component, the update at cell (i,j,k) is one of:

1. **PEC cell** (pec_mask is True): E_tangential = 0 (forced). H field updates normally.

2. **Vacuum cell** (eps_r=1, sigma=0, omega_p=0): standard Yee update with ε=ε₀.

3. **Lossy dielectric cell** (eps_r>1 or sigma>0, omega_p=0):
   ```
   coef1 = (1 - σΔt/(2ε)) / (1 + σΔt/(2ε))
   coef2 = (Δt/ε) / (1 + σΔt/(2ε))
   E^(n+1) = coef1 * E^n + coef2 * ∇×H^(n+1/2)
   ```
   Here ε = ε₀ × eps_r_grid[i,j,k]; σ = sigma_grid[i,j,k].

4. **Drude dispersive cell** (omega_p>0):
   Auxiliary polarization current J per Yee component:
   ```
   J^(n+1) = ((2 - γΔt)/(2 + γΔt)) * J^n + (2ε₀ω_p² Δt / (2 + γΔt)) * E^n
   E^(n+1) = E^n + (Δt/ε₀) * (∇×H - J^(n+1/2))
   ```
   Stability requires ω_p × Δt < 2 (verify in __init__ and raise if violated).

### Backward compatibility

If all material grids are None (or all-default), v2 must produce identical output to v1 EMFDTD3D within 10⁻¹⁰ relative error. **This is a hard test.** Implement a `test_v2_matches_v1_in_pec_limit` unit test that runs both engines on the same Test K2 bicone config and compares vertex spectra.

### Geometry helpers

```python
from tpu_resim_engine_v2 import build_two_cavity_pair_with_wall

sim, vertex_indices_A, vertex_indices_B = build_two_cavity_pair_with_wall(
    shape='octahedron',                # cipher_candidate_verts.json key
    R_cells=29,
    separation_R=2.3,
    wall_thickness_m=5.0e-5,           # physical thickness; converted to cells internally
    wall_material={                    # one of four wall material specs:
        'type': 'pec',                 # baseline (matches v1)
    } | {
        'type': 'finite_sigma',
        'sigma': 1e6,                  # S/m
    } | {
        'type': 'fss_srr',
        'r_srr_m': 5e-3,
        'gap_m': 1e-4,
        'conductor_width_m': 5e-4,
        'array_spacing_m': 1.2e-2,
        'array_grid': (6, 6),
        'pec_thickness_m': 1e-3,       # full wall thickness (FSS pattern is the only transparency)
    } | {
        'type': 'glass_plasma_glass',
        'glass_thickness_m': 2e-4,
        'glass_eps_r': 4.5,
        'glass_tan_delta': 1e-4,
        'plasma_thickness_m': 1e-3,
        'plasma_omega_p_hz': 2.0e9,
        'plasma_gamma_hz': 1.0e8,
    },
    nx=128, ny=128, nz=128, dx=1.72e-3,
)
```

The helper handles converting wall_thickness from meters → cells, placing the wall plane between the two cavities, and constructing the appropriate pec/eps/sigma/drude grids.

### Validation tests required (must pass before any test_jj_wall_*.py is queued on Hetzner)

In `tests/test_engine_v2_validation.py`:

1. **PEC equivalence:** v2 with default material grids == v1 to 10⁻¹⁰ rel. error on Test K2 bicone.
2. **Fresnel transmission:** plane-wave incidence on a vacuum/dielectric interface; measured |τ|² matches Fresnel formula to ±2%.
3. **Skin-depth attenuation:** plane wave through a finite-σ slab; e-folding decay length matches δ = √(2/(μ₀σω)) to ±5%.
4. **Drude reflectance:** plane wave on a half-space Drude medium; reflectance at ω < ω_p matches Re(ε)<0 analytic to ±5%.
5. **Three-layer TMM:** glass-vacuum-glass stack; FDTD transmission matches transfer-matrix-method analytic to ±5% across [0.5, 5] GHz.

A test that fails any of (1)-(5) blocks the queue on Hetzner. No exceptions.

## Test script API (binding for the three test script agents)

Each `test_jj_wall_<variant>.py` follows the existing `test_jj_fibonacci_stack.py` pattern:

- Argparse with `--smoke` / `--phase1` / `--phase2` flags
- Writes results to `results_test_jj_wall_<variant>/<config_id>/`
- Per-config output: `meta.json`, `vert_spec_A.npy`, `vert_spec_B.npy`, `baselineA_vert.npy`, `baselineB_vert.npy`, `freqs.npy`, `derived_fingerprint.json`
- Rolling summary CSV with same columns as JJ + the variant-specific axis (sigma_value / fss_design_freq_hz / plasma_omega_p_hz)
- Multiprocessing pool with `--workers` flag, defaulting to 4 (leave headroom for JJ co-running if needed)

## Hetzner queue strategy

- JJ continues uninterrupted on its 8 workers until complete (~2026-05-15 ETA).
- Wall-material tests queue behind JJ. They are NOT to interrupt the running sweep.
- The three wall-material tests can run sequentially (one after another) or in parallel at 2-3 workers each once JJ frees the box.
- Result-pull command: `rsync -av root@<BOX1_IP>:/root/tpu_resim_2026_05_09/results_test_jj_wall_*/` to local mirror.

## Git workflow

- `/root/tpu_resim_2026_05_09/` is now a git repo (initialized 2026-05-12).
- Each agent commits its own changes with a clear message after passing the validation tests.
- Engine v2 lands on `master` after validation tests pass.
- Test scripts each get their own commit after smoke-test runs locally.

## Out of scope for this build

- Heterogeneous plasma walls (different ω_p in different wall zones) — Phase 4 follow-up to JJ-Wall-Plasma.
- Substrate dielectric for FSS — Phase 1.5 follow-up to JJ-Wall-FSS (ε_r=1 baseline first).
- Dynamic modulation of ω_p mid-simulation — Phase 3 of JJ-Wall-Plasma, gated on Phase 1 landing.
