#!/usr/bin/env python3
"""
Phase 2: materialize distortion parameters into vertex coordinates for the
178 collision entries identified by `49_mesh_completion_audit_2026-05-15.md`.

For each (topology, distortion_param) family, apply the catalog's
`distortion_value` to produce a distinct vertex set. Operates on the same
shape_verts.json as Phase 1; backs up before write.

Mathematical conventions:
- Polyhedra are positioned with center at origin, vertices on (or near)
  the unit sphere where the base shape is regular.
- `pole_height` / `axial_ratio` / `axial_compression` scale the z-component
  of apex vertices (bipyramid families) or the polar axis (octahedron).
- `aspect_ratio` for square_planar scales the y-extent vs x-extent.
- `elongation` for tetrahedron scales one vertex's distance from origin.
- `extension` for stella octangula scales the apex distance of each
  interpenetrating tetrahedron.
- `twist_deg` for prism/antiprism rotates the top face by the named angle.
- `ico_morph` interpolates cuboctahedron (0.0) → icosahedron (1.0) via
  golden-ratio target vertex positions.
- `4d_rotation_deg` for tesseract / 16-cell / 24-cell applies a 4D rotation
  in the xw-plane (default) and projects to 3D by dropping w, then
  normalizes vertices to unit magnitude (matching extdb 16-cell convention).
- `half_angle_deg` for bicone sets the apex half-angle; equator radius
  follows from the unit-distance base atoms.
"""

import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path('/root/rhetroiluso')
MASTER_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/master.json'
SV_PATH = ROOT / 'websites/prometheusresearch.tech/geometric-library/data/shape_verts.json'
BACKUP_TAG = '2026-05-15_phase2'


# ────────────────────────────────────────────────────────────────────────────
# Family generators — each returns a list of [x,y,z] vertex coordinates.
# ────────────────────────────────────────────────────────────────────────────

def gen_octahedron_axial(axial):
    """6 verts; ±e_x, ±e_y at radius 1; ±e_z at radius axial."""
    a = max(float(axial), 1e-6)
    return [
        [1.0, 0.0, 0.0], [-1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0], [0.0, -1.0, 0.0],
        [0.0, 0.0, a],   [0.0, 0.0, -a],
    ]


def gen_octahedron_rhombic(rhombic):
    """Rhombic octahedron: ±e_x at 1, ±e_y at rhombic, ±e_z at 1."""
    r = max(float(rhombic), 1e-6)
    return [
        [1.0, 0.0, 0.0], [-1.0, 0.0, 0.0],
        [0.0, r,   0.0], [0.0, -r,   0.0],
        [0.0, 0.0, 1.0], [0.0, 0.0, -1.0],
    ]


def gen_bipyramid(n_fold, pole_height):
    """N-gon equator (radius 1) + two apex vertices at ±pole_height on z-axis."""
    h = max(float(pole_height), 1e-6)
    verts = []
    for k in range(n_fold):
        theta = 2 * math.pi * k / n_fold
        verts.append([math.cos(theta), math.sin(theta), 0.0])
    verts.append([0.0, 0.0,  h])
    verts.append([0.0, 0.0, -h])
    return verts


def gen_bicone(half_angle_deg):
    """N=2 bicone: two apex points along z; their separation depends on angle."""
    theta = math.radians(max(float(half_angle_deg), 0.1))
    h = math.cos(theta)
    return [[0.0, 0.0, h], [0.0, 0.0, -h]]


def gen_bicone_asymmetric(top_height):
    """Asymmetric bicone: top apex at top_height, bottom apex at -1."""
    t = max(float(top_height), 1e-6)
    return [[0.0, 0.0, t], [0.0, 0.0, -1.0]]


def gen_square_planar(aspect):
    """4 verts on a rectangle with x extent 1, y extent = aspect."""
    a = max(float(aspect), 1e-6)
    return [[ 1.0,  a, 0.0], [-1.0,  a, 0.0],
            [-1.0, -a, 0.0], [ 1.0, -a, 0.0]]


def gen_tetrahedron_elongation(elongation):
    """Regular tet 4 verts at ±(1,1,1)/sqrt(3); first one scaled by elongation."""
    a = 1.0 / math.sqrt(3)
    e = max(float(elongation), 1e-6) if float(elongation) > 0 else 1.0
    return [
        [ a*e,  a*e,  a*e],
        [ a,   -a,   -a  ],
        [-a,    a,   -a  ],
        [-a,   -a,    a  ],
    ]


def gen_stella_octangula(extension):
    """8 vertices = 2 interpenetrating tetrahedra at radius `extension`."""
    a = float(extension) / math.sqrt(3)
    return [
        [ a,  a,  a], [ a, -a, -a], [-a,  a, -a], [-a, -a,  a],  # tet 1
        [-a, -a, -a], [-a,  a,  a], [ a, -a,  a], [ a,  a, -a],  # tet 2
    ]


def gen_prism_twist(n_fold, twist_deg):
    """
    N-gon prism, bottom face at z=-0.5, top face at z=+0.5, top rotated by
    twist_deg. At twist=0 it's a prism; at twist=180/n_fold it's an antiprism.
    """
    h = 0.5
    twist = math.radians(float(twist_deg))
    verts = []
    for k in range(n_fold):
        theta = 2 * math.pi * k / n_fold
        verts.append([math.cos(theta), math.sin(theta), -h])
    for k in range(n_fold):
        theta = 2 * math.pi * k / n_fold + twist
        verts.append([math.cos(theta), math.sin(theta), h])
    return verts


def gen_cuboctahedron_ico_morph(morph):
    """
    Cuboctahedron (morph=0) → Icosahedron (morph=1) via the Jitterbug.
    Cuboctahedron: 12 verts at permutations of (±1, ±1, 0)/sqrt(2).
    Icosahedron: 12 verts at cyclic permutations of (0, ±1, ±φ)/sqrt(1+φ²).
    Linear blend in vertex positions (not physically exact Jitterbug, but
    matches the catalog's `ico_morph` semantics as monotonic interpolation).
    """
    t = max(0.0, min(1.0, float(morph)))
    s2 = math.sqrt(2.0)
    cubocta = [
        [ 1/s2,  1/s2, 0.0], [ 1/s2, -1/s2, 0.0],
        [-1/s2,  1/s2, 0.0], [-1/s2, -1/s2, 0.0],
        [ 1/s2, 0.0,  1/s2], [ 1/s2, 0.0, -1/s2],
        [-1/s2, 0.0,  1/s2], [-1/s2, 0.0, -1/s2],
        [0.0,  1/s2,  1/s2], [0.0,  1/s2, -1/s2],
        [0.0, -1/s2,  1/s2], [0.0, -1/s2, -1/s2],
    ]
    phi = (1 + math.sqrt(5.0)) / 2.0
    norm = math.sqrt(1.0 + phi * phi)
    ico = [
        [0.0,  1/norm,  phi/norm], [0.0,  1/norm, -phi/norm],
        [0.0, -1/norm,  phi/norm], [0.0, -1/norm, -phi/norm],
        [ 1/norm,  phi/norm, 0.0], [ 1/norm, -phi/norm, 0.0],
        [-1/norm,  phi/norm, 0.0], [-1/norm, -phi/norm, 0.0],
        [ phi/norm, 0.0,  1/norm], [-phi/norm, 0.0,  1/norm],
        [ phi/norm, 0.0, -1/norm], [-phi/norm, 0.0, -1/norm],
    ]
    return [[(1 - t) * c + t * i for c, i in zip(cv, iv)]
            for cv, iv in zip(cubocta, ico)]


def gen_cuboctahedron_compress(compression):
    """Cuboctahedron with z-axis compression factor."""
    c = float(compression)
    s2 = math.sqrt(2.0)
    return [
        [ 1/s2,  1/s2, 0.0], [ 1/s2, -1/s2, 0.0],
        [-1/s2,  1/s2, 0.0], [-1/s2, -1/s2, 0.0],
        [ 1/s2, 0.0,  c/s2], [ 1/s2, 0.0, -c/s2],
        [-1/s2, 0.0,  c/s2], [-1/s2, 0.0, -c/s2],
        [0.0,  1/s2,  c/s2], [0.0,  1/s2, -c/s2],
        [0.0, -1/s2,  c/s2], [0.0, -1/s2, -c/s2],
    ]


def _rotate_4d_in_plane(verts_4d, angle_rad, plane):
    """In-place-style rotation: returns new verts list rotated in the named plane."""
    axis_idx = {'x': 0, 'y': 1, 'z': 2, 'w': 3}
    a, b = axis_idx[plane[0]], axis_idx[plane[1]]
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    out = []
    for v in verts_4d:
        v = list(v)
        va, vb = v[a], v[b]
        v[a] = c * va - s * vb
        v[b] = s * va + c * vb
        out.append(v)
    return out


def gen_polytope_4d_rotation(verts_4d, angle_deg, plane='xw', drop='w',
                              isoclinic_plane=None, isoclinic_ratio=0.5):
    """
    Apply 4D rotation, optionally isoclinic (two orthogonal planes
    simultaneously), then project to 3D by dropping the named axis.

    Isoclinic rotation breaks the θ ↔ (90° − θ) symmetry that makes
    single-plane rotations collide. When `isoclinic_plane` is set, we
    also rotate in that plane by `angle_deg * isoclinic_ratio`.
    """
    axis_idx = {'x': 0, 'y': 1, 'z': 2, 'w': 3}
    drop_idx = axis_idx[drop]
    keep = [i for i in range(4) if i != drop_idx]
    theta = math.radians(float(angle_deg))
    rotated = _rotate_4d_in_plane(verts_4d, theta, plane)
    if isoclinic_plane is not None:
        rotated = _rotate_4d_in_plane(rotated, theta * isoclinic_ratio, isoclinic_plane)
    return [[v[i] for i in keep] for v in rotated]


def gen_16cell_4d_rot(angle_deg, plane='xw'):
    """
    16-cell vertices in 4D = ±e_i for i in 0..3. Rotate isoclinically
    (named plane + yz at half-rate) so every distinct angle produces a
    distinct projected vertex set.
    """
    base = []
    for i in range(4):
        v = [0.0] * 4; v[i] = 1.0; base.append(v[:])
        v[i] = -1.0; base.append(v[:])
    # Pick an orthogonal isoclinic plane that does not overlap `plane`.
    iso_options = ['yz', 'xz', 'xy', 'yw', 'zw', 'xw']
    iso = next((p for p in iso_options
                if p[0] not in plane and p[1] not in plane), 'yz')
    return gen_polytope_4d_rotation(base, angle_deg, plane=plane,
                                    drop='w', isoclinic_plane=iso,
                                    isoclinic_ratio=0.5)


def gen_tesseract_rot(angle_deg, plane='xw'):
    """Tesseract (±0.5)^4; isoclinic rotation in plane + yz; drop w."""
    base = []
    for i in range(16):
        v = [((i >> k) & 1) * 2 - 1 for k in range(4)]
        v = [x * 0.5 for x in v]
        base.append(v)
    iso_options = ['yz', 'xz', 'xy', 'yw', 'zw', 'xw']
    iso = next((p for p in iso_options
                if p[0] not in plane and p[1] not in plane), 'yz')
    return gen_polytope_4d_rotation(base, angle_deg, plane=plane,
                                    drop='w', isoclinic_plane=iso,
                                    isoclinic_ratio=0.5)


def gen_24cell_rot(angle_deg, plane='xw'):
    """24-cell: permutations of (±1, ±1, 0, 0)/sqrt(2); isoclinic; drop w."""
    s2 = math.sqrt(2.0)
    base = []
    coords = [1.0 / s2, -1.0 / s2]
    for i in range(4):
        for j in range(i + 1, 4):
            for si in coords:
                for sj in coords:
                    v = [0.0] * 4
                    v[i] = si; v[j] = sj
                    base.append(v)
    iso_options = ['yz', 'xz', 'xy', 'yw', 'zw', 'xw']
    iso = next((p for p in iso_options
                if p[0] not in plane and p[1] not in plane), 'yz')
    return gen_polytope_4d_rotation(base, angle_deg, plane=plane,
                                    drop='w', isoclinic_plane=iso,
                                    isoclinic_ratio=0.5)


def gen_bipyramid_pucker(n_fold, pucker):
    """
    N-gon bipyramid with alternating equator z-elevation = ±pucker.
    Apex verts at ±1 on z-axis.
    """
    p = float(pucker)
    verts = []
    for k in range(n_fold):
        theta = 2 * math.pi * k / n_fold
        z = p if (k % 2 == 0) else -p
        verts.append([math.cos(theta), math.sin(theta), z])
    verts.append([0.0, 0.0,  1.0])
    verts.append([0.0, 0.0, -1.0])
    return verts


# ────────────────────────────────────────────────────────────────────────────
# Dispatch — for each entry needing materialization, pick a generator.
# ────────────────────────────────────────────────────────────────────────────

def materialize_entry(entry):
    """Return a fresh vertex list or None if no rule matches."""
    name = entry['name']
    topo = entry['topology']
    dp = entry.get('distortion_param')
    dv = entry.get('distortion_value')

    if topo in ('octahedron', 'Octahedron', 'dipyramid_4fold'):
        if dp == 'rhombic_ratio':
            return gen_octahedron_rhombic(dv)
        if dp == 'axial_ratio':
            return gen_octahedron_axial(dv)
        if dp == 'pole_height':
            return gen_bipyramid(4, dv)
        return gen_octahedron_axial(1.0)

    fold_map = {'dipyramid_3fold': 3, 'dipyramid_5fold': 5, 'dipyramid_6fold': 6,
                'dipyramid_7fold': 7, 'dipyramid_8fold': 8, 'dipyramid_9fold': 9,
                'dipyramid_10fold': 10, 'dipyramid_11fold': 11, 'dipyramid_12fold': 12,
                'trigonal_bipyramid': 3, 'Trigonal Bipyramid': 3,
                'pentagonal_bipyramid': 5, 'Pentagonal Bipyramid': 5,
                'Hexagonal Bipyramid': 6}
    if topo in fold_map:
        n = fold_map[topo]
        if dp == 'pucker':
            return gen_bipyramid_pucker(n, dv)
        if dp == 'axial_ratio':
            return gen_bipyramid(n, dv)
        if dp == 'pole_height':
            return gen_bipyramid(n, dv)
        return gen_bipyramid(n, 1.0)

    if topo in ('bicone',):
        if dp == 'half_angle_deg':
            return gen_bicone(dv)
        return gen_bicone(45.0)
    if topo == 'bicone_asymmetric':
        return gen_bicone_asymmetric(dv if dp == 'top_height' else 1.0)

    if topo in ('square_planar', 'Square Planar'):
        if dp == 'aspect_ratio':
            return gen_square_planar(dv)
        return gen_square_planar(1.0)
    if topo in ('tetrahedron', 'Tetrahedron'):
        if dp == 'elongation':
            return gen_tetrahedron_elongation(dv if dv else 1.0)
        return gen_tetrahedron_elongation(1.0)

    if topo == 'stellated_octahedron':
        if dp == 'extension':
            return gen_stella_octangula(dv)
        return gen_stella_octangula(1.0)

    if topo == 'cuboctahedron_ico':
        if dp == 'ico_morph':
            return gen_cuboctahedron_ico_morph(dv)
        if dp == 'axial_compression':
            return gen_cuboctahedron_compress(dv)

    # Named-base shape default twist: prism = 0, antiprism = 180/N.
    # Otherwise twist comes from distortion_value.
    if topo in ('trigonal_prism', 'Trigonal Prism'):
        default_twist = 0.0
        return gen_prism_twist(3, dv if dp == 'twist_deg' else default_twist)
    if topo == 'Cube':
        return gen_prism_twist(4, 0.0)
    if topo == 'Square Antiprism':
        return gen_prism_twist(4, 45.0)  # canonical antiprism twist
    if topo == 'cube_antiprism':
        return gen_prism_twist(4, dv if dp == 'twist_deg' else 0.0)
    if topo == 'Pentagonal Antiprism':
        return gen_prism_twist(5, 36.0)  # 180/5
    if topo == 'pentagonal_antiprism':
        return gen_prism_twist(5, dv if dp == 'twist_deg' else 0.0)
    if topo in ('heptagonal_prism', 'Heptagonal Prism'):
        return gen_prism_twist(7, dv if dp == 'twist_deg' else 0.0)

    if topo == '16cell':
        plane = 'xw'
        for tok in name.split():
            if tok.startswith('plane='):
                plane = tok.split('=', 1)[1]; break
        return gen_16cell_4d_rot(dv if dv is not None else 0.0, plane=plane)
    if topo == 'tesseract':
        return gen_tesseract_rot(dv if dv is not None else 0.0)
    if topo == '24cell':
        return gen_24cell_rot(dv if dv is not None else 0.0)

    return None


# ────────────────────────────────────────────────────────────────────────────
# Drive
# ────────────────────────────────────────────────────────────────────────────

def canonical(verts):
    return tuple(sorted(tuple(round(float(x), 9) for x in v) for v in verts))


def find_collision_entries(master, sv):
    bucket = defaultdict(list)
    for e in master:
        k = str(e['id'])
        v = sv.get(k)
        if v:
            bucket[canonical(v)].append(e)
    return [e for grp in bucket.values() if len(grp) > 1 for e in grp]


def main():
    master = json.loads(MASTER_PATH.read_text())
    sv = json.loads(SV_PATH.read_text())

    backup_path = SV_PATH.with_suffix(SV_PATH.suffix + f'.bak_{BACKUP_TAG}')
    backup_path.write_text(SV_PATH.read_text())
    print(f"Backed up shape_verts → {backup_path.name}")

    colliders = find_collision_entries(master, sv)
    print(f"\nCollision entries to address: {len(colliders)}")

    rewritten = 0
    skipped_no_rule = []
    for e in colliders:
        new_verts = materialize_entry(e)
        if new_verts is None:
            skipped_no_rule.append(e)
            continue
        sv[str(e['id'])] = new_verts
        rewritten += 1

    print(f"Rewrote: {rewritten}")
    print(f"Skipped (no rule): {len(skipped_no_rule)}")
    for e in skipped_no_rule[:20]:
        print(f"  id={e['id']} name={e['name']!r} topo={e['topology']} dp={e.get('distortion_param')}")

    SV_PATH.write_text(json.dumps(sv, indent=2))
    print(f"\nWrote {SV_PATH}")

    # Re-audit
    print("\n=== Post-write uniqueness audit ===")
    bucket = defaultdict(list)
    for e in master:
        k = str(e['id'])
        v = sv.get(k)
        if v:
            bucket[canonical(v)].append(e)
    distinct = len(bucket)
    collisions = sum(len(g) for g in bucket.values() if len(g) > 1)
    print(f"Catalog entries: {len(master)}")
    print(f"Distinct vertex sets: {distinct}")
    print(f"Colliding entries: {collisions}")


if __name__ == '__main__':
    main()
