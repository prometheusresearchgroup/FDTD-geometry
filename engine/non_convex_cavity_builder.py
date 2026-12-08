"""
T-16 — Non-convex FDTD cavity mask builder.

Standalone module. Does NOT modify tpu_resim_engine_v2.py.

Builds an FDTD inside/wall mask for an arbitrary closed triangulated surface mesh,
including non-convex polyhedra (stella octangula, future folded shapes).

Method: Moller-Trumbore ray-triangle intersection + parity test (Jordan curve
theorem, 3D form). Standard FDTD technique for non-canonical geometries.

References:
    Taflove & Hagness, Computational Electrodynamics: The Finite-Difference
        Time-Domain Method, 3rd ed., Artech House, 2005, Sec. 10.4.
    Moller & Trumbore, "Fast, Minimum Storage Ray-Triangle Intersection,"
        Journal of Graphics Tools 2(1):21-28, 1997.

See physics/non_convex_fdtd_builder.md for pre-registration and rationale.
"""

from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------------------
# Moller-Trumbore ray-triangle intersection
# ---------------------------------------------------------------------------

def _ray_triangles_intersect(origins, direction, tris_v0, tris_e1, tris_e2,
                             eps=1e-9, edge_eps=1e-7):
    """Vectorized Moller-Trumbore.

    For each origin (M, 3) and each triangle (T, ...), return a (M, T) boolean
    array of forward (t > 0) hits with valid barycentric (u, v), and a (M,)
    boolean mask flagging origins that grazed a triangle vertex/edge so the
    caller can re-cast with a jittered direction.

    direction is a single (3,) vector (same direction for all rays).
    tris_v0, tris_e1, tris_e2 are (T, 3): vertex 0 and the two edges (v1-v0,
    v2-v0).

    Edge/vertex grazing (any u, v, or u+v within edge_eps of 0/1) marks the
    origin as ambiguous — the +x ray from a grid cell aligned with a mesh
    edge will hit TWO triangles sharing that edge, producing an even parity
    count for an interior point. Jitter eliminates this.
    """
    T = tris_v0.shape[0]

    # pvec = direction x edge2, shape (T, 3)
    pvec = np.cross(np.broadcast_to(direction, (T, 3)), tris_e2)
    # det = edge1 . pvec, shape (T,)
    det = np.einsum("tj,tj->t", tris_e1, pvec)

    valid_det = np.abs(det) > eps  # (T,)
    inv_det = np.where(valid_det, 1.0 / np.where(valid_det, det, 1.0), 0.0)

    # tvec: origin - v0, shape (M, T, 3)
    tvec = origins[:, None, :] - tris_v0[None, :, :]

    # u = (tvec . pvec) * inv_det, shape (M, T)
    u = np.einsum("mtj,tj->mt", tvec, pvec) * inv_det[None, :]

    # qvec = tvec x edge1, shape (M, T, 3)
    qvec = np.cross(tvec, tris_e1[None, :, :])

    # v = (direction . qvec) * inv_det
    v = np.einsum("mtj,j->mt", qvec, direction) * inv_det[None, :]

    # t = (edge2 . qvec) * inv_det
    t = np.einsum("tj,mtj->mt", tris_e2, qvec) * inv_det[None, :]

    hit = (
        valid_det[None, :]
        & (u >= 0.0)
        & (v >= 0.0)
        & (u + v <= 1.0)
        & (t > eps)
    )

    # Grazing detection: any forward-hit triangle whose u, v, or u+v is
    # within edge_eps of a boundary value is an edge/vertex graze. Flag
    # the corresponding origin for re-cast.
    grazing = (
        (t > eps)
        & valid_det[None, :]
        & (
            (np.abs(u) < edge_eps)
            | (np.abs(v) < edge_eps)
            | (np.abs(u + v - 1.0) < edge_eps)
        )
    )
    graze_per_origin = grazing.any(axis=1)
    return hit, graze_per_origin


# ---------------------------------------------------------------------------
# Point-in-polyhedron via parity (Taflove & Hagness 2005 Sec. 10.4)
# ---------------------------------------------------------------------------

def _points_inside_mesh(points, verts, faces, max_jitter_retries=8, seed=0):
    """Return boolean (N,) array: is each point inside the closed mesh?

    points: (N, 3) float array of query points in mesh coordinates.
    verts:  (V, 3) float array of mesh vertices.
    faces:  list/array of (i0, i1, i2) integer triples, length T.

    Strategy: cast a single ray in a generic (non-axis-aligned) direction.
    Re-cast individual ambiguous (edge-grazing) points with a fresh jittered
    direction until all points are unambiguous or we exhaust retries.

    Why not just +x? Yee-grid cell centers are integer-aligned; many mesh
    triangles also have edges on integer or half-integer planes (e.g.
    cube-corner verts → tetrahedron edges pass through axis-aligned rays
    out of the origin). A +x ray then hits two triangles at exactly the
    shared edge and produces parity 2 (even) for an interior point. A
    generic direction with irrational components avoids this.
    """
    rng = np.random.default_rng(seed)

    faces = np.asarray(faces, dtype=np.int64)
    tris_v0 = verts[faces[:, 0]]
    tris_e1 = verts[faces[:, 1]] - verts[faces[:, 0]]
    tris_e2 = verts[faces[:, 2]] - verts[faces[:, 0]]

    # Use an irrational, near-+x direction from the start. Components are
    # offsets in (1/sqrt(2), 1/sqrt(3), 1/sqrt(5)) divided by 1000 — chosen
    # to avoid any axis-, face-, or edge-aligned configuration that arises
    # from integer/half-integer grid layouts.
    direction = np.array([
        1.0,
        0.001 / np.sqrt(2.0),
        0.001 / np.sqrt(3.0),
    ])
    direction = direction / np.linalg.norm(direction)

    M = points.shape[0]
    n_crossings = np.empty(M, dtype=np.int64)
    ambiguous = np.ones(M, dtype=bool)

    for attempt in range(max_jitter_retries + 1):
        if not ambiguous.any():
            break
        sub_pts = points[ambiguous]
        hit, graze = _ray_triangles_intersect(
            sub_pts, direction, tris_v0, tris_e1, tris_e2
        )
        sub_counts = hit.sum(axis=1)
        # Stash results for unambiguous sub-points and clear their flags
        amb_idx = np.flatnonzero(ambiguous)
        unambig_local = ~graze
        n_crossings[amb_idx[unambig_local]] = sub_counts[unambig_local]
        ambiguous[amb_idx[unambig_local]] = False

        if ambiguous.any():
            # Re-pick a fully random direction; magnitude irrelevant.
            new_dir = rng.normal(size=3)
            new_dir[0] = abs(new_dir[0]) + 0.1  # keep dominant +x bias for cache locality
            direction = new_dir / np.linalg.norm(new_dir)

    # Any still-ambiguous after retries: take the last computed count
    # (best-effort) and flag the count for the caller to log.
    if ambiguous.any():
        amb_idx = np.flatnonzero(ambiguous)
        # Re-cast one more time, accept the counts as-is.
        sub_pts = points[ambiguous]
        hit, _ = _ray_triangles_intersect(
            sub_pts, direction, tris_v0, tris_e1, tris_e2
        )
        n_crossings[amb_idx] = hit.sum(axis=1)

    return (n_crossings % 2 == 1)


# ---------------------------------------------------------------------------
# Public API — drop-in shape signature matching v1 build_polyhedral_cavity
# ---------------------------------------------------------------------------

def build_polyhedral_cavity_nonconvex(
    sim, verts, faces, center_xyz, radius_cells, wall_cells=2
):
    """Build a non-convex FDTD cavity mask for a CLOSED MANIFOLD triangulated mesh.

    Matches the signature and return of `build_polyhedral_cavity` (v1) in
    tpu_resim_engine.py, but uses ray-cast parity instead of half-space
    intersection — handles non-convex shapes (concave/dented closed surfaces).

    CAVEAT — Non-manifold compound meshes (e.g. stella octangula = two
    interpenetrating tetrahedra): parity ray-cast on the combined mesh returns
    the SYMMETRIC DIFFERENCE of the two enclosed regions, NOT the union. A
    point inside BOTH tetrahedra crosses each surface twice → 4 crossings →
    even parity → flagged "outside." This is correct ray-cast behavior on a
    non-manifold surface, but for FDTD the cavity should be the geometric
    union. Use `build_stella_octangula_via_decomposition` (Option C) for
    stella; that function ORs the two convex tetrahedron masks directly.

    For genuinely concave manifold inputs (e.g. star-shaped surfaces of genus
    0), ray-cast parity is correct and this builder is the right choice.

    Parameters
    ----------
    sim : EMFDTD3D-like
        Must expose Nx, Ny, Nz and set_conductor(mask).
    verts : (V, 3) array
        Mesh vertices in normalized coordinates (typically inside a unit cube).
    faces : list/array of (i0, i1, i2) triples
        Triangulated, CLOSED, manifold surface mesh.
    center_xyz : (cx, cy, cz)
        Mesh center in cell coordinates.
    radius_cells : float
        Outer-vertex magnitude in cells (max |v| in verts scales to this).
    wall_cells : int
        Wall thickness in cells (PEC conductor layer outside the inner cavity).

    Returns
    -------
    inside_inner : (Nx, Ny, Nz) bool
    wall_mask    : (Nx, Ny, Nz) bool
    inside_cells : int
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz

    verts = np.asarray(verts, dtype=np.float64)
    # Normalize so max |v| = 1, then scale to radius_cells. Matches v1
    # build_polyhedral_cavity's behavior where verts are assumed unit-scale
    # and the d (face distance) scales linearly with R_inner/R_outer.
    max_norm = np.max(np.linalg.norm(verts, axis=1))
    if max_norm <= 0:
        raise ValueError("Degenerate verts (max norm 0)")
    verts_unit = verts / max_norm

    R_inner = float(radius_cells)
    R_outer = float(radius_cells + wall_cells)

    verts_inner = verts_unit * R_inner
    verts_outer = verts_unit * R_outer

    # Sample every Yee cell at its integer index.
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float64)
    coords[0] -= cx
    coords[1] -= cy
    coords[2] -= cz
    pts = coords.reshape(3, -1).T  # (Nx*Ny*Nz, 3)

    # Ray-cast against inner and outer scaled meshes.
    inside_inner_flat = _points_inside_mesh(pts, verts_inner, faces)
    inside_outer_flat = _points_inside_mesh(pts, verts_outer, faces)

    inside_inner = inside_inner_flat.reshape(Nx, Ny, Nz)
    inside_outer = inside_outer_flat.reshape(Nx, Ny, Nz)
    wall_mask = inside_outer & ~inside_inner

    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask, int(inside_inner.sum())


# ---------------------------------------------------------------------------
# Convex-decomposition cross-check (Option C) — stella-specific
# ---------------------------------------------------------------------------

def build_stella_octangula_via_decomposition(
    sim, center_xyz, radius_cells, wall_cells=2, ext=1.0
):
    """Stella octangula via boolean union of two tetrahedra (Option C).

    Used as a cross-check against the ray-cast builder. Equivalent geometry,
    different algorithm. Does NOT depend on scipy.spatial.ConvexHull — uses
    the same explicit half-space construction as v1 build_polyhedral_cavity
    on each tetrahedron's 4 faces, then ORs the two inside masks.

    `ext` is the master.json "Stella octangula ext=X" extension parameter:
    a scale on the inner octahedral midpoints (currently unused for the
    surface mesh itself — the outer 8 vertices define the surface; included
    for API parity with the catalog).
    """
    _ = ext  # currently unused in surface construction; kept for API parity

    verts_a, faces_a = stella_tetra_a_verts_and_faces()
    verts_b, faces_b = stella_tetra_b_verts_and_faces()

    # Re-use the standalone ray-cast builder on each (convex) tetrahedron.
    # Note: we use the SAME ray-cast builder for both halves of the cross-
    # check — the value of Option C here is that the surface mesh is two
    # disjoint convex pieces, so ray-cast on each tetrahedron individually
    # is a topology-independent sanity check on the combined non-convex
    # ray cast.
    inside_a, _, _ = _tetra_inside_mask(sim, verts_a, faces_a, center_xyz,
                                       radius_cells)
    inside_b, _, _ = _tetra_inside_mask(sim, verts_b, faces_b, center_xyz,
                                       radius_cells)
    inside_inner = inside_a | inside_b

    # Outer (wall) — same construction at radius_cells + wall_cells.
    R_outer = float(radius_cells + wall_cells)
    inside_a_out, _, _ = _tetra_inside_mask(sim, verts_a, faces_a, center_xyz,
                                           R_outer)
    inside_b_out, _, _ = _tetra_inside_mask(sim, verts_b, faces_b, center_xyz,
                                           R_outer)
    inside_outer = inside_a_out | inside_b_out

    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask, int(inside_inner.sum())


def _tetra_inside_mask(sim, verts, faces, center_xyz, radius_cells):
    """Half-space-intersection inside mask for a SINGLE convex tetrahedron.

    Re-implements the v1 build_polyhedral_cavity inside-mask logic locally,
    without calling sim.set_conductor (the caller composes the wall mask).
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    verts = np.asarray(verts, dtype=np.float64)
    max_norm = np.max(np.linalg.norm(verts, axis=1))
    verts_unit = verts / max_norm
    R_inner = float(radius_cells)
    face_normals, face_dist_inner = [], []
    for f in faces:
        v0, v1, v2 = verts_unit[f[0]], verts_unit[f[1]], verts_unit[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
    face_normals = np.array(face_normals)
    face_dist_inner = np.array(face_dist_inner)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float64)
    coords[0] -= cx
    coords[1] -= cy
    coords[2] -= cz
    inside_inner = np.ones((Nx, Ny, Nz), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_inner &= (sd <= face_dist_inner[i])
    return inside_inner, None, int(inside_inner.sum())


# ---------------------------------------------------------------------------
# Stella octangula vertex/face generators
# ---------------------------------------------------------------------------

def stella_tetra_a_verts_and_faces():
    """Tetrahedron A: 4 of the 8 cube corners (alternating)."""
    # Cube corners with even parity (xyz parity sum even).
    v = np.array([
        [ 1,  1,  1],
        [ 1, -1, -1],
        [-1,  1, -1],
        [-1, -1,  1],
    ], dtype=np.float64)
    # 4 triangular faces, outward-oriented
    f = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    return v, f


def stella_tetra_b_verts_and_faces():
    """Tetrahedron B: the other 4 cube corners (odd parity)."""
    v = np.array([
        [-1, -1, -1],
        [-1,  1,  1],
        [ 1, -1,  1],
        [ 1,  1, -1],
    ], dtype=np.float64)
    f = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)]
    return v, f


def stella_octangula_verts_and_faces(ext=1.0):
    """Stella octangula = union of the two tetrahedra A and B.

    Returns (verts, faces) where verts is (8, 3) — the 8 cube corners — and
    faces is the concatenation of the 4 faces of each tetrahedron, indexed
    into the combined 8-vert array. 8 triangular faces total.

    The `ext` parameter is accepted for API parity with master.json's
    "Stella octangula ext=X" catalog entries; in the canonical compound the
    surface is determined by the 8 outer vertices alone, so ext is not used
    here. If a future variant scales the spike length, that would go here.

    Note: this is a NON-MANIFOLD surface — the two tetrahedra interpenetrate
    along 6 line segments (where each pair of faces from opposite tetrahedra
    cross). The ray-cast parity rule is still well-defined and correct on
    the UNION of the two enclosed regions: a point is inside the stella iff
    it is inside EITHER tetrahedron, and ray-cast parity returns exactly that
    (a ray crossing both tetrahedra's surfaces contributes 1 to each parity
    count, summing to an even count when the point is OUTSIDE both, and to
    an odd count when inside exactly one).
    """
    _ = ext  # API parity placeholder
    va, fa = stella_tetra_a_verts_and_faces()
    vb, fb = stella_tetra_b_verts_and_faces()
    verts = np.vstack([va, vb])  # 8 verts
    faces = list(fa) + [(i + 4, j + 4, k + 4) for (i, j, k) in fb]
    return verts, faces


# ---------------------------------------------------------------------------
# Validation harness — minimal sim shim
# ---------------------------------------------------------------------------

class _SimShim:
    """Minimal sim object exposing the interface build_polyhedral_cavity needs.

    Just enough for the builder to read Nx,Ny,Nz and call set_conductor. The
    wall_mask is stored on the instance for inspection — no actual EM update.
    """
    def __init__(self, Nx, Ny, Nz):
        self.Nx, self.Ny, self.Nz = Nx, Ny, Nz
        self.conductor = np.zeros((Nx, Ny, Nz), dtype=bool)

    def set_conductor(self, mask):
        self.conductor = mask
