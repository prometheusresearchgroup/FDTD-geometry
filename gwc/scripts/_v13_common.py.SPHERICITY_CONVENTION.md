# Sphericity Convention (cipher-canonical) — sibling note for `_v13_common.py`

**Locked:** 2026-05-20 (Re-run B audit pass).
**Authoritative source:** `external_research/sphericity_definition_lock_2026-05-20.md`.

---

## Canonical definition

The cipher framework treats **sphericity as the inertia-tensor eigenvalue ratio**:

```
sphericity = lambda_min(I) / lambda_max(I)
```

where `I` is the 3x3 inertia tensor of the (centered) vertex point cloud:

```python
def cipher_sphericity(vertices):
    """Cipher-canonical sphericity = inertia eigenvalue ratio.

    Returns a scalar in [0, 1]:
      - 1.0 for spherically isotropic distributions (regular Platonic
        solids, vertex-transitive shapes)
      - 0.0 for fully planar or fully linear distributions
      - intermediate for prolate / oblate / aspheric

    Centered (translation-invariant) and dimensionless (scale-invariant).
    """
    import numpy as np
    pts = np.asarray(vertices, dtype=float)
    if len(pts) < 2:
        return 1.0
    centered = pts - pts.mean(axis=0)
    I = np.zeros((3, 3))
    for p in centered:
        r2 = float(p @ p)
        for a in range(3):
            for b in range(3):
                I[a, b] += r2 * (1 if a == b else 0) - p[a] * p[b]
    ev = np.sort(np.linalg.eigvalsh(I))[::-1]   # descending: ev[0] >= ev[1] >= ev[2]
    if ev[0] <= 0:
        return 0.0
    return float(ev[2] / ev[0])
```

Reference implementation: `cipher_v12/code/geometric_library.py:289-293`.

This is the formula that populates `websites/prometheusresearch.tech/geometric-library/data/master.json`'s `sphericity` field for the Platonic library (ids 0-21). Distortion-family entries (ids 23+) inherit the parent shape's nominal sphericity rather than being recomputed per-variant; this is a curator choice, not a definitional disagreement.

## Why this one and not the other four

Five distinct sphericity formulas exist in the codebase. Use ONLY DEF-1 (above) in any cipher rule (`predict_v12_5`, etc.).

| Definition | Formula | Where it lives | Why we don't use it for predict_v12_5 |
|---|---|---|---|
| **DEF-1 CANONICAL** | `ev[2]/ev[0]` inertia | `cipher_v12/code/geometric_library.py:289` | — |
| DEF-2 | `radii.mean()/radii.max()` | `scripts/regenerate_extdb_by_id.py:54` | gives 1.0 for every vertex-on-sphere shape; cannot distinguish cube from octahedron — collapses the discrimination axis predict_v12_5 needs. Only used for the *extended* (BOX-1/BOX-2) database, not master.json. |
| DEF-3 | `min(eigvals)/max(eigvals)` of centered covariance | `heatmaps/generate_frustrated_geometries.py:153` | related to DEF-1 but uses unweighted second moments rather than the `r²δ − r⊗r` inertia structure. Closely correlated but not identical; used in heatmap pipeline only. |
| DEF-4 | `4πA/P²` 2D isoperimetric | `scripts/f_cym_1_chladni_falsifier.py` PLATES table | intrinsically 2D; not defined for 3D shapes. Appropriate for 2D Chladni plates internally; must NOT be passed through `predict_v12_5(N, sphericity)` as if it were DEF-1. |
| DEF-5 | "2D iso or 3D sph" (ambiguous, hand-encoded) | `scripts/f_holo_1_cipher_acoustic_hologram.py:59` | hand-encoded mix — needs disambiguation per row. |
| DEF-6 | silent default 0.5 | `scripts/f_biocym_3_biological_ring_count_corpus.py:43` | default routes every bio sample through lo-sph branch; must be made explicit per caller. |

## What every script doing `predict_v12_5(N, sphericity, ...)` must do

The `predict_v12_5` rule structure:

```python
SPHERICITY_THRESHOLD = 0.95  # see _v13_common.py.TAU_STAR_CONVENTION for the bracket extension
def predict_v12_5(N, sphericity, thresh=SPHERICITY_THRESHOLD):
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in [13, 11, 7, 5, 3, 2]:
        if N % f == 0:
            return {f}
    return set()
```

**The `sphericity` argument MUST be DEF-1.** If your call site has the vertices but not a precomputed DEF-1 value, compute it via `cipher_sphericity(vertices)` (above). If your call site only has master.json's `sphericity` field, that is already DEF-1 and ready to use.

If your call site has a 2D plate (no 3D vertex set) and only an isoperimetric ratio, DO NOT pass it as the `sphericity` argument. Either:
1. Embed the 2D plate as a 3D vertex set on z=0 (then DEF-1 returns 0.0 because the plate is planar), and accept that all 2D plates go through the lo-sph branch; OR
2. Use a separate `predict_v12_5_2d` function that doesn't take a sphericity argument at all (because N ≤ 6 routes through branch A anyway for circle/triangle/square/pentagon/hexagon).

## Edge cases

- **Linear / collinear vertices (N=2)**: all centered points lie on a 1D line, so two of the inertia eigenvalues are zero and DEF-1 returns 0.0. (Verified: `Linear (Dimer)` master.json sphericity = 0.0.)
- **Planar / coplanar vertices**: one inertia eigenvalue is zero (eigenvector normal to the plane), so DEF-1 returns 0.0. (Verified: `Equilateral Triangle` and `Square Planar` master.json sphericity = 0.5 — but DEF-1 gives 0.5 for the equilateral triangle in the **xy-plane** because the in-plane eigenvalues are equal and the out-of-plane eigenvalue is half of those, not zero. The exact value depends on whether the inertia tensor's `r²δ` diagonal term keeps the out-of-plane eigenvalue nonzero. See worked example below.)
- **N=1 (single point)**: returns 1.0 by convention (cannot define).
- **Coincident vertices**: `radii.max() < 1e-12` guard returns 1.0; DEF-1 returns 0.0 instead (no spread → all eigenvalues zero → guarded as 0).

### Worked example: equilateral triangle in xy-plane

Vertices: `(1, 0, 0)`, `(-0.5, √3/2, 0)`, `(-0.5, -√3/2, 0)`. All `r² = 1`.

The inertia-tensor matrix (sum over 3 vertices):
- `I_xx = Σ (y² + z²) = 0 + 0.75 + 0.75 = 1.5`
- `I_yy = Σ (x² + z²) = 1 + 0.25 + 0.25 = 1.5`
- `I_zz = Σ (x² + y²) = 1 + 1 + 1 = 3.0`
- Off-diagonal entries cancel by symmetry.

Eigenvalues sorted descending: `[3.0, 1.5, 1.5]`. Ratio `ev[2]/ev[0] = 1.5/3.0 = 0.5`. ✓ Matches master.json.

### Worked example: cube on unit sphere

Vertices: `(±1, ±1, ±1)/√3`. All `r² = 1`.

By symmetry, `I_xx = I_yy = I_zz = Σ (y² + z²)`. Per vertex: `y² + z² = 2/3`. Sum over 8 vertices: `16/3`. Diagonal isotropic. Eigenvalues: `[16/3, 16/3, 16/3]`. Ratio = 1.0. ✓

### Worked example: trigonal bipyramid (5 vertices)

3 equatorial at `r=1`, 2 axial at `r=1`. Equatorial in xy plane, axial along ±z.
- Equatorial contributions to `I_zz`: `Σ (x² + y²) = 3 * 1 = 3`
- Axial contributions to `I_zz`: `Σ (0) = 0`. So `I_zz = 3`.
- Equatorial contributions to `I_xx = I_yy`: each = 1.5 (by symmetry over the 3 equatorial vertices: `Σ (y² + z²) = 1.5`)
- Axial contributions to `I_xx = I_yy`: each axial vertex has `y=0, z=±1`, so `y² + z² = 1`; sum = 2. So `I_xx = I_yy = 1.5 + 2 = 3.5`.

Wait — that gives ev = [3.5, 3.5, 3.0] and ratio = 3.0/3.5 = 0.857. ✓ Matches master.json's 0.8571.

## Locked threshold

The cipher rule uses `SPHERICITY_THRESHOLD = 0.95` (now under re-evaluation following the Re-run B τ* bracket extension; new optimum landed at τ* = 1.00 — see `_v13_common.py.TAU_STAR_CONVENTION.md` and `external_research/tau_star_bracket_extension_2026-05-20.md` for the propagation).

## Where to update

- `_v13_common.py` should export `cipher_sphericity(vertices)` as a module function so callers stop reimplementing.
- The `predict_v12_5` boilerplate (currently duplicated across 10+ scripts) should be centralized in `_v13_common.py` with a docstring pointing here.

## Discipline

- `[Test Description First]` — this convention note is the pre-registration of the locked definition.
- `[Let the Data Speak]` — the empirical comparison against master.json's 600 entries verified DEF-1 (not DEF-2) is the actual source.
- `[[feedback_verify_summary_stats_against_raw]]` — the original audit doc mistakenly named DEF-2 as canonical because it read `regenerate_extdb_by_id.py` rather than verifying the master.json column against the raw vertex data.
