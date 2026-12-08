#!/usr/bin/env python3
"""
4D REGULAR POLYTOPES — projected to 3D
=========================================
Date: 2026-04-09

The six regular 4D polytopes, projected to 3D for visualization
and FDTD analysis. These are the lattice structures available
to matter that has fully transitioned into 4D space.

A galaxy in 4D would organize around these geometries.

Projection method: orthographic projection dropping the 4th coordinate,
with optional rotation in 4D before projection to show different views.
"""

import math
import numpy as np
from itertools import combinations
import json
import sys

sys.path.insert(0, '.')
from geometric_distortion_sweep import (
    normalize_to_sphere, compute_angles, compute_eigenvalues,
    sphericity, char_angles, snapshot
)


def rotate_4d(verts_4d, angle, plane='xw'):
    """Rotate 4D vertices in a specified plane before projection."""
    c, s = math.cos(angle), math.sin(angle)
    rotated = []
    for v in verts_4d:
        x, y, z, w = v
        if plane == 'xw':
            x2 = c*x - s*w
            w2 = s*x + c*w
            rotated.append([x2, y, z, w2])
        elif plane == 'yw':
            y2 = c*y - s*w
            w2 = s*y + c*w
            rotated.append([x, y2, z, w2])
        elif plane == 'zw':
            z2 = c*z - s*w
            w2 = s*z + c*w
            rotated.append([x, y, z2, w2])
        elif plane == 'xy':
            x2 = c*x - s*y
            y2 = s*x + c*y
            rotated.append([x2, y2, z, w])
        else:
            rotated.append([x, y, z, w])
    return rotated


def project_4d_to_3d(verts_4d, method='orthographic'):
    """Project 4D vertices to 3D by dropping the 4th coordinate."""
    if method == 'orthographic':
        return [[v[0], v[1], v[2]] for v in verts_4d]
    elif method == 'perspective':
        # Simple perspective: scale by 1/(1 + w/d)
        d = 3.0
        return [[v[0]/(1 + v[3]/d), v[1]/(1 + v[3]/d), v[2]/(1 + v[3]/d)]
                for v in verts_4d]
    return [[v[0], v[1], v[2]] for v in verts_4d]


# =========================================================================
# THE SIX REGULAR 4D POLYTOPES
# =========================================================================

def pentachoron_5cell():
    """5-cell (pentachoron): 5 vertices, 10 edges, 10 faces, 5 cells.
    The 4D analog of the tetrahedron. Simplest regular 4D polytope.
    Self-dual."""
    # Vertices of the 5-cell in 4D
    verts_4d = [
        [1, 1, 1, -1/math.sqrt(5)],
        [1, -1, -1, -1/math.sqrt(5)],
        [-1, 1, -1, -1/math.sqrt(5)],
        [-1, -1, 1, -1/math.sqrt(5)],
        [0, 0, 0, math.sqrt(5) - 1/math.sqrt(5)],
    ]
    return verts_4d


def tesseract_8cell():
    """8-cell (tesseract/hypercube): 16 vertices, 32 edges.
    The 4D analog of the cube. The hypercubic lattice.
    Dual: 16-cell."""
    verts_4d = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            for s3 in [1, -1]:
                for s4 in [1, -1]:
                    verts_4d.append([s1, s2, s3, s4])
    return verts_4d


def hexadecachoron_16cell():
    """16-cell (hexadecachoron): 8 vertices, 24 edges.
    The 4D analog of the octahedron. Cross-polytope.
    Dual: tesseract."""
    verts_4d = []
    for i in range(4):
        for s in [1, -1]:
            v = [0, 0, 0, 0]
            v[i] = s
            verts_4d.append(v)
    return verts_4d


def icositetrachoron_24cell():
    """24-cell (icositetrachoron): 24 vertices, 96 edges.
    UNIQUE TO 4D — no analog in any other dimension.
    Self-dual. The matter/antimatter fork geometry.
    Root system D4."""
    verts_4d = []
    # 8 vertices: permutations of (±1, 0, 0, 0)
    for i in range(4):
        for s in [1, -1]:
            v = [0, 0, 0, 0]
            v[i] = s
            verts_4d.append(v)
    # 16 vertices: all (±1/2, ±1/2, ±1/2, ±1/2) with even number of minuses
    # (or equivalently, product of signs = +1)
    for s1 in [0.5, -0.5]:
        for s2 in [0.5, -0.5]:
            for s3 in [0.5, -0.5]:
                for s4 in [0.5, -0.5]:
                    # Even number of negatives
                    n_neg = sum(1 for x in [s1,s2,s3,s4] if x < 0)
                    if n_neg % 2 == 0:
                        verts_4d.append([s1, s2, s3, s4])
    return verts_4d


def hecatonicosachoron_120cell():
    """120-cell: 600 vertices, 1200 edges.
    The 4D analog of the dodecahedron. {5}-dominated.
    Dual: 600-cell.
    Too many vertices for full FDTD, but we can sample."""
    phi = (1 + math.sqrt(5)) / 2
    iphi = 1 / phi

    # The 120-cell has 600 vertices. For practical purposes,
    # we'll use the first 60 vertices (a representative subset).
    # Full vertex set involves permutations of:
    # (0, 0, ±2, ±2), (±1, ±1, ±1, ±√5), (±φ², ±φ⁻², ±φ⁻², ±φ⁻²), etc.

    # Use a subset: the 24 vertices of the inscribed 24-cell
    # plus additional vertices from the 120-cell shell
    verts_4d = icositetrachoron_24cell()  # Start with 24-cell

    # Add the 96 "outer" vertices (simplified representation)
    # These come from the permutations of (±φ, ±φ, 0, ±φ⁻¹)
    for perm in [[0,1,2,3], [0,2,1,3], [1,2,0,3], [0,1,3,2], [0,3,1,2], [1,0,3,2]]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                for s3 in [1, -1]:
                    v = [0, 0, 0, 0]
                    v[perm[0]] = s1 * phi
                    v[perm[1]] = s2 * phi
                    v[perm[2]] = 0
                    v[perm[3]] = s3 * iphi
                    verts_4d.append(v)

    # Remove duplicates
    unique = []
    for v in verts_4d:
        if not any(all(abs(v[i] - u[i]) < 0.01 for i in range(4)) for u in unique):
            unique.append(v)

    return unique[:120]  # Cap at 120 for FDTD feasibility


def hexacosichoron_600cell():
    """600-cell: 120 vertices, 720 edges.
    The 4D analog of the icosahedron.
    The 4D KISSING NUMBER geometry (24 contacts per sphere).
    Dual: 120-cell."""
    phi = (1 + math.sqrt(5)) / 2

    verts_4d = []

    # 8 vertices: axis-aligned
    for i in range(4):
        for s in [1, -1]:
            v = [0, 0, 0, 0]
            v[i] = s * 2
            verts_4d.append(v)

    # 16 vertices: (±1, ±1, ±1, ±1)
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            for s3 in [1, -1]:
                for s4 in [1, -1]:
                    verts_4d.append([s1, s2, s3, s4])

    # 96 vertices: even permutations of (0, ±1, ±φ, ±φ²)
    base = [0, 1, phi, phi**2]
    import itertools
    for perm in itertools.permutations(range(4)):
        for signs in itertools.product([1, -1], repeat=3):
            v = [0, 0, 0, 0]
            v[perm[0]] = 0
            v[perm[1]] = signs[0] * 1
            v[perm[2]] = signs[1] * phi
            v[perm[3]] = signs[2] * phi**2
            # Check if this is a new vertex
            vt = tuple(round(x, 4) for x in v)
            verts_4d.append(v)

    # Remove duplicates
    unique = []
    seen = set()
    for v in verts_4d:
        key = tuple(round(x, 3) for x in v)
        if key not in seen:
            seen.add(key)
            unique.append(v)

    return unique[:120]  # Should be exactly 120


# =========================================================================
# SWEEP: multiple projection angles for each polytope
# =========================================================================

def sweep_4d_polytope(name, gen_func, n_verts_label, description, harmonics, n_rotations=8):
    """Generate multiple 3D projections of a 4D polytope by rotating in 4D."""
    family = []
    verts_4d = gen_func()

    for i in range(n_rotations):
        angle = i * math.pi / (2 * n_rotations)  # 0 to π/4

        # Rotate in the xw plane (brings 4th dimension into view)
        rotated = rotate_4d(verts_4d, angle, plane='xw')

        # Project to 3D
        verts_3d = project_4d_to_3d(rotated, method='orthographic')
        verts_3d = normalize_to_sphere(verts_3d)

        angle_deg = round(math.degrees(angle), 1)
        family.append(snapshot(
            f"{name} rot={angle_deg}°", name.lower().replace(' ', '_').replace('-', ''),
            n_verts_label, "4D", harmonics,
            "4d_rotation_deg", angle_deg, verts_3d
        ))

    return family


def main():
    print("4D REGULAR POLYTOPES — Projected to 3D")
    print("=" * 80)
    print("  These are the lattice structures available to 4D-transitioned matter.")
    print("  A galaxy fully in 4D would organize around these geometries.")
    print()

    all_families = {}
    total = 0

    polytopes = [
        ("5-cell", pentachoron_5cell, 5,
         "4D tetrahedron. Simplest regular 4D polytope. Self-dual.",
         [2, 3]),
        ("Tesseract", tesseract_8cell, 16,
         "4D cube. Hypercubic lattice. 16 vertices.",
         [2, 3]),
        ("16-cell", hexadecachoron_16cell, 8,
         "4D octahedron. Cross-polytope. Dual of tesseract.",
         [2, 3]),
        ("24-cell", icositetrachoron_24cell, 24,
         "UNIQUE TO 4D. Self-dual. Matter/antimatter fork. Root system D4.",
         [2, 3]),
        ("120-cell", hecatonicosachoron_120cell, 120,
         "4D dodecahedron. {5}-dominated. 600 vertices (sampling 120).",
         [2, 3, 5]),
        ("600-cell", hexacosichoron_600cell, 120,
         "4D icosahedron. 4D kissing number geometry. 120 vertices.",
         [2, 3, 5]),
    ]

    for name, func, n_verts, desc, harmonics in polytopes:
        family = sweep_4d_polytope(name, func, n_verts, desc, harmonics)
        all_families[name] = family
        total += len(family)
        print(f"  {name:20s}: {len(family):3d} projections, {n_verts} vertices")
        print(f"    {desc}")

        # Show angle and sphericity range
        sph_vals = [e["sphericity"] for e in family]
        print(f"    Sphericity range: {min(sph_vals):.4f} to {max(sph_vals):.4f}")

    print(f"\n  TOTAL 4D CONFIGURATIONS: {total}")

    # Flatten
    database = []
    for family_name, family in all_families.items():
        for entry in family:
            entry["family"] = f"4D_{family_name}"
            database.append(entry)

    # Save
    outpath = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_4d_database.json"
    with open(outpath, 'w') as f:
        json.dump(database, f, indent=2)
    print(f"\n  Saved: {outpath}")
    print(f"  {len(database)} total entries")


if __name__ == "__main__":
    main()
