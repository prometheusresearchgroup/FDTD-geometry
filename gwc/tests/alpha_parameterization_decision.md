# α Parameterization for Cluster Pair Orientation — R-16

> Decision doc for the physical-rotation axis α (the real-space orientation of cavity B relative to cavity A in pair tests). Currently α=0 is baked into all 682-config and 750-config pair pickles — this is the "external geometric configuration" axis user surfaced 2026-05-15.

## What α is

For two cavities A, B coupled via aperture / near_field / shared_wall:
- A sits with its principal axis along z (canonical orientation)
- B is connected to A through the topology-specific channel
- **α** = rotation angle of B about the **connection-channel normal axis**
  - For aperture: rotation around the aperture's normal (which is z if aperture is in the z-face)
  - For near_field: rotation around the displacement vector between cavity centers
  - For shared_wall: rotation around the wall's surface normal

α = 0 means B is in "canonical alignment" with A (vertex-aligned). α = 2π/N (where N is cavity B's rotational symmetry) is a partial cycle.

## Choice (1D constraint)

**Use a single rotation axis: the connection-channel normal.** This is a 1D scalar α ∈ [0, π) (half-range because of pair symmetry — full 2π would double-count).

**Sampling**: 6 angles per pair:
```
α ∈ {0, π/8, π/4, 3π/8, π/2, 5π/8} = {0°, 22.5°, 45°, 67.5°, 90°, 112.5°}
```

6 angles (not 5) because:
- 0 + π/N for N-fold rotational symmetry tests "vertex-aligned vs edge-aligned"
- π/2 and 5π/8 probe higher-order asymmetries
- Coarse enough to keep compute bounded (T-14 needs to multiply this in)

Why not full 3D Euler angles: each additional angle dimension multiplies T-14 compute by 6×. 3D Euler at 6 samples each = 216× config explosion. Empirically, the connection-channel symmetry is the dominant effect — the other two rotation axes are dominated by individual-cavity symmetry which is already captured by the shape's own topology.

## Why this is defensible

The pair-coupling literature (CMT v1, CMT v2, finding doc 39 bonding/antibonding parity) implicitly assumes α=0. Existing 682-config + 750-config pickles ALL have α=0.

Per [[project_drive_vs_geometry_directionality]]: drive imposes directionality; geometry sets symmetry. α is a **geometry-imposed** axis — varying α tests whether the cavity-pair symmetry breaking has measurable coupling consequences.

Per HPC-014 phi-inversion: the inversion in multi-path topologies depends on graph structure. Different α may yield different graph structures (e.g. near_field with α=0 has the two cavities' principal axes coplanar; near_field with α=π/4 has them in tilted planes — different mutual-inductance + capacitance topology).

## Pre-registered T-14 prediction

**At single-path topology (aperture)**: α is mostly a phase rotation — should weakly modulate coupling magnitude. Predicted variation across α: < 10% peak coupling magnitude.

**At multi-path topologies (near_field, shared_wall)**: α modulates which graph structure is active. Predicted variation across α: could be > 30% peak coupling magnitude; may exhibit α-resonance / α-antiresonance patterns aligned with the shapes' rotational symmetries.

## Implementation note

The cavity-B orientation rotation is applied to its **vertex set** before passing to the FDTD mask builder. Specifically:
```python
R = rotation_matrix(axis=connection_normal, angle=alpha)
verts_B_rotated = verts_B @ R.T
```

This is a standalone 3-line addition to the existing pair-test producer (`test_jj_fibonacci_stack.py` family). Will be added when T-14 producer is written (post T-13).

## What's deliberately deferred

- **Full 3D Euler-angle sweep**: deferred until 1D α shows clear signal. If T-14 returns null on α, no point in 216×-compute Euler sweep.
- **Per-cavity self-rotation (B's own internal orientation independent of pair)**: deferred. Currently using α purely as B-relative-to-A.
- **Asymmetric α per cavity-A vs cavity-B**: only B rotates relative to A by α. A is canonical-z. Symmetric extension can be added if needed.

## Sources

- Section E5 of `questions.txt` (origin of α as "external geometric configuration" axis)
- 2026-05-15 discussion: user identified α as separate from spiral angle Δθ
- HPC-014 finding (memory `[[gotcha_phi_inverts_multi_path]]`) — phi-inversion depends on graph structure, motivating α sweep
- Existing pair-test producers: `test_jj_fibonacci_stack.py` (α=0 baked in)
- R-12 spiral metric (companion axis for the 2-axis coupling-prediction surface)

## Cross-references

R-12 (spiral angle Δθ — independent axis), R-13 (frequency compatibility — independent axis), R-15 (phase-vs-spiral angle reconciliation — tests whether α correlates with bonding/antibonding phase), T-14 (primary consumer; T-14 producer must implement the α rotation), questions.txt Section E5.
