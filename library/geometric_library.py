#!/usr/bin/env python3
"""
GEOMETRIC LIBRARY — Comprehensive enumeration of all unique configurations
==========================================================================
Date: 2026-04-09

For each dimensional regime, enumerate every unique vertex configuration:
  - {2} pure: 2-fold symmetry only
  - {2,3}: 2D organizing pair
  - {3,5}: 3D organizing pair (includes {2,3} as inherited)
  - {5,7}: 4D boundary (overtone territory)
  - Overtones: {7}, {9}, {11} at dimensional boundaries

Each geometry is defined by:
  - N: number of vertices
  - Name: standard polyhedron/configuration name
  - Symmetry: which harmonics organize it
  - Dimension: which regime it belongs to
  - Vertices: exact 3D coordinates (unit sphere)
  - Characteristic angles: all unique angles from centroid
  - Eigenvalues: inertia tensor eigenvalues
  - Sphericity: eigenvalue ratio
"""

import math
import numpy as np
from itertools import combinations


# =========================================================================
# VERTEX DEFINITIONS — exact coordinates for each geometry
# =========================================================================

def normalize_to_sphere(vertices, R=1.0):
    """Project all vertices onto unit sphere."""
    result = []
    for v in vertices:
        v = np.array(v, dtype=float)
        norm = np.linalg.norm(v)
        if norm > 1e-10:
            result.append(v * R / norm)
        else:
            result.append(v)
    return result


# --- {2} PURE (1D organizing) ---

def linear_2():
    """N=2: Linear / dimer. Two opposite points."""
    return [np.array([0, 0, 1]), np.array([0, 0, -1])]

# --- {2,3} REGIME (2D organizing) ---

def triangle_3():
    """N=3: Equilateral triangle. {3}-fold."""
    return normalize_to_sphere([
        [1, 0, 0], [-0.5, math.sqrt(3)/2, 0], [-0.5, -math.sqrt(3)/2, 0]
    ])

def square_4():
    """N=4: Square planar. {2,2}-fold (not tetrahedron)."""
    return normalize_to_sphere([
        [1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0]
    ])

def tetrahedron_4():
    """N=4: Tetrahedron. {2,3}-fold. THE 2D equilibrium for 4 points."""
    return normalize_to_sphere([
        [1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]
    ])

def trigonal_bipyramid_5():
    """N=5: Trigonal bipyramid. {2,3}-fold. 2 poles + 3 equatorial."""
    verts = [[0, 0, 1], [0, 0, -1]]
    for i in range(3):
        a = 2 * math.pi * i / 3
        verts.append([math.cos(a), math.sin(a), 0])
    return normalize_to_sphere(verts)

def square_pyramid_5():
    """N=5: Square pyramid. {2,4}-fold. 1 apex + 4 base."""
    verts = [[0, 0, 1]]
    for i in range(4):
        a = 2 * math.pi * i / 4 + math.pi/4
        verts.append([math.cos(a), math.sin(a), -0.5])
    return normalize_to_sphere(verts)

def octahedron_6():
    """N=6: Octahedron. {2,3,4}-fold. 3 perpendicular axes."""
    return normalize_to_sphere([
        [1, 0, 0], [-1, 0, 0],
        [0, 1, 0], [0, -1, 0],
        [0, 0, 1], [0, 0, -1]
    ])

def trigonal_prism_6():
    """N=6: Trigonal prism. {2,3}-fold. 2 stacked triangles."""
    verts = []
    for z in [0.5, -0.5]:
        for i in range(3):
            a = 2 * math.pi * i / 3 + (math.pi/6 if z < 0 else 0)
            verts.append([math.cos(a), math.sin(a), z])
    return normalize_to_sphere(verts)

def pentagonal_bipyramid_7():
    """N=7: Pentagonal bipyramid. {2,5}-fold. THE {7} overtone geometry.
    This is where {5} first appears as an overtone."""
    verts = [[0, 0, 1], [0, 0, -1]]
    for i in range(5):
        a = 2 * math.pi * i / 5
        verts.append([math.cos(a), math.sin(a), 0])
    return normalize_to_sphere(verts)

def capped_octahedron_7():
    """N=7: Capped octahedron. {2,3}-fold + 1 cap."""
    verts = octahedron_6()
    verts.append(np.array([1, 1, 1]) / math.sqrt(3))  # cap on one face
    return normalize_to_sphere(verts)

def cube_8():
    """N=8: Cube. {2,3,4}-fold."""
    return normalize_to_sphere([
        [1, 1, 1], [1, 1, -1], [1, -1, 1], [1, -1, -1],
        [-1, 1, 1], [-1, 1, -1], [-1, -1, 1], [-1, -1, -1]
    ])

def square_antiprism_8():
    """N=8: Square antiprism. {2,4}-fold. THE BCC geometry.
    The bridge number between {2,3} and {3,5}."""
    verts = []
    for i in range(4):
        a = 2 * math.pi * i / 4
        verts.append([math.cos(a), math.sin(a), 0.5])
    for i in range(4):
        a = 2 * math.pi * (i + 0.5) / 4
        verts.append([math.cos(a), math.sin(a), -0.5])
    return normalize_to_sphere(verts)

def hexagonal_bipyramid_8():
    """N=8: Hexagonal bipyramid. {2,3,6}-fold."""
    verts = [[0, 0, 1], [0, 0, -1]]
    for i in range(6):
        a = 2 * math.pi * i / 6
        verts.append([math.cos(a), math.sin(a), 0])
    return normalize_to_sphere(verts)

# --- {3,5} REGIME (3D organizing) ---

def tricapped_trigonal_prism_9():
    """N=9: Tricapped trigonal prism. {3}-fold. Transition geometry."""
    verts = []
    for z in [0.6, -0.6]:
        for i in range(3):
            a = 2 * math.pi * i / 3
            verts.append([math.cos(a), math.sin(a), z])
    # 3 equatorial caps
    for i in range(3):
        a = 2 * math.pi * (i + 0.5) / 3
        verts.append([1.2 * math.cos(a), 1.2 * math.sin(a), 0])
    return normalize_to_sphere(verts)

def bicapped_square_antiprism_10():
    """N=10: Bicapped square antiprism. {2,5}-fold."""
    verts = [[0, 0, 1], [0, 0, -1]]
    for i in range(4):
        a = 2 * math.pi * i / 4
        verts.append([math.cos(a), math.sin(a), 0.4])
    for i in range(4):
        a = 2 * math.pi * (i + 0.5) / 4
        verts.append([math.cos(a), math.sin(a), -0.4])
    return normalize_to_sphere(verts)

def pentagonal_antiprism_10():
    """N=10: Pentagonal antiprism. {2,5}-fold. First full {5} structure."""
    verts = []
    for i in range(5):
        a = 2 * math.pi * i / 5
        verts.append([math.cos(a), math.sin(a), 0.5])
    for i in range(5):
        a = 2 * math.pi * (i + 0.5) / 5
        verts.append([math.cos(a), math.sin(a), -0.5])
    return normalize_to_sphere(verts)

def icosahedron_12():
    """N=12: Icosahedron. {2,3,5}-fold. THE 3D kissing number geometry.
    Full {5}-fold expression."""
    phi = (1 + math.sqrt(5)) / 2
    verts = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            verts.append([0, s1, s2 * phi])
            verts.append([s1, s2 * phi, 0])
            verts.append([s2 * phi, 0, s1])
    return normalize_to_sphere(verts)

def cuboctahedron_12():
    """N=12: Cuboctahedron. {2,3,4}-fold. THE FCC/HCP geometry.
    Where {2,3} and {3,5} converge."""
    verts = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            verts.append([s1, s2, 0])
            verts.append([s1, 0, s2])
            verts.append([0, s1, s2])
    return normalize_to_sphere(verts)

# --- OVERTONE GEOMETRIES ---

def heptagonal_prism_14():
    """N=14: Heptagonal prism. {2,7}-fold. The {7} overtone at scale."""
    verts = []
    for z in [0.5, -0.5]:
        for i in range(7):
            a = 2 * math.pi * i / 7 + (math.pi/7 if z < 0 else 0)
            verts.append([math.cos(a), math.sin(a), z])
    return normalize_to_sphere(verts)

def dodecahedron_20():
    """N=20: Dodecahedron. {2,3,5}-fold. THE {5}-dominated geometry."""
    phi = (1 + math.sqrt(5)) / 2
    iphi = 1 / phi
    verts = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            for s3 in [1, -1]:
                verts.append([s1, s2, s3])
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            verts.append([0, s1 * iphi, s2 * phi])
            verts.append([s1 * iphi, s2 * phi, 0])
            verts.append([s2 * phi, 0, s1 * iphi])
    return normalize_to_sphere(verts)

def _24cell_vertices():
    """N=24: 24-cell vertices. THE 4D geometry projected to 3D.
    {2,3,4}-fold in 4D. The matter/antimatter fork."""
    verts = []
    # 8 vertices from ±e_i
    for i in range(4):
        for s in [1, -1]:
            v = [0, 0, 0, 0]
            v[i] = s
            verts.append(v[:3])  # project to 3D by dropping 4th coord
    # 16 vertices from (±1,±1,±1,±1)/2 — project to 3D
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            for s3 in [1, -1]:
                for s4 in [1, -1]:
                    verts.append([s1*0.5 + s4*0.2, s2*0.5 + s4*0.1, s3*0.5])
    return normalize_to_sphere(verts)


# =========================================================================
# ANALYSIS FUNCTIONS
# =========================================================================

def compute_angles(vertices):
    """Compute all unique pairwise angles from centroid."""
    n = len(vertices)
    if n < 2:
        return []
    center = np.mean(vertices, axis=0)
    angles = []
    for i, j in combinations(range(n), 2):
        v1, v2 = vertices[i] - center, vertices[j] - center
        n1, n2 = np.linalg.norm(v1), np.linalg.norm(v2)
        if n1 > 1e-10 and n2 > 1e-10:
            ca = np.clip(np.dot(v1, v2) / (n1 * n2), -1, 1)
            angles.append(round(math.degrees(math.acos(ca)), 1))
    return sorted(angles)


def compute_eigenvalues(vertices):
    """Compute inertia tensor eigenvalues."""
    pts = np.array(vertices)
    c = np.mean(pts, axis=0)
    centered = pts - c
    I = np.zeros((3, 3))
    for p in centered:
        r2 = np.dot(p, p)
        for a in range(3):
            for b in range(3):
                I[a, b] += r2 * (1 if a == b else 0) - p[a] * p[b]
    ev = np.sort(np.linalg.eigvalsh(I))[::-1]
    return ev


def compute_sphericity(ev):
    """Sphericity from eigenvalues."""
    if ev[0] <= 0:
        return 0
    return ev[2] / ev[0]


def characteristic_angles(angles):
    """Extract unique characteristic angles (rounded to nearest degree)."""
    rounded = sorted(set(round(a) for a in angles))
    return rounded


# =========================================================================
# THE COMPLETE LIBRARY
# =========================================================================

GEOMETRIES = [
    # {2} pure
    {"name": "Linear (Dimer)", "N": 2, "symmetry": "{2}", "dimension": "1D",
     "harmonics": [2], "func": linear_2,
     "description": "Two opposite points. The simplest geometry."},

    # {2,3} regime
    {"name": "Equilateral Triangle", "N": 3, "symmetry": "{3}", "dimension": "2D",
     "harmonics": [3], "func": triangle_3,
     "description": "Three points at 120°. Pure {3}-fold."},

    {"name": "Square Planar", "N": 4, "symmetry": "{2,2}", "dimension": "2D",
     "harmonics": [2], "func": square_4,
     "description": "Four coplanar points at 90°. Pure {2}-fold."},

    {"name": "Tetrahedron", "N": 4, "symmetry": "{2,3}", "dimension": "2D",
     "harmonics": [2, 3], "func": tetrahedron_4,
     "description": "Four points at 109.47°. THE {2,3} equilibrium for N=4."},

    {"name": "Trigonal Bipyramid", "N": 5, "symmetry": "{2,3}", "dimension": "2D",
     "harmonics": [2, 3], "func": trigonal_bipyramid_5,
     "description": "2 poles + 3 equatorial. Axial 90°, equatorial 120°."},

    {"name": "Square Pyramid", "N": 5, "symmetry": "{2,4}", "dimension": "2D",
     "harmonics": [2], "func": square_pyramid_5,
     "description": "1 apex over 4-fold base."},

    {"name": "Octahedron", "N": 6, "symmetry": "{2,3,4}", "dimension": "2D",
     "harmonics": [2, 3], "func": octahedron_6,
     "description": "6 points, 3 perpendicular axes. 90°+180°. THE decoherence geometry."},

    {"name": "Trigonal Prism", "N": 6, "symmetry": "{2,3}", "dimension": "2D",
     "harmonics": [2, 3], "func": trigonal_prism_6,
     "description": "Two stacked triangles. {2}×{3} product."},

    # {7} overtone (boundary)
    {"name": "Pentagonal Bipyramid", "N": 7, "symmetry": "{2,5}", "dimension": "2D→3D boundary",
     "harmonics": [2, 5, 7], "func": pentagonal_bipyramid_7,
     "description": "{5} overtone through {7}. First appearance of pentagonal angles."},

    {"name": "Capped Octahedron", "N": 7, "symmetry": "{2,3}+cap", "dimension": "2D→3D boundary",
     "harmonics": [2, 3, 7], "func": capped_octahedron_7,
     "description": "Octahedron + 1 cap. Asymmetric, non-equilibrium."},

    # {2,3} bridge
    {"name": "Cube", "N": 8, "symmetry": "{2,3,4}", "dimension": "2D (bridge)",
     "harmonics": [2, 3], "func": cube_8,
     "description": "8 vertices, all 90°. Pure {2}-fold product (2³)."},

    {"name": "Square Antiprism", "N": 8, "symmetry": "{2,4}", "dimension": "2D→3D bridge",
     "harmonics": [2, 3], "func": square_antiprism_8,
     "description": "THE BCC geometry. 70.5°+109.5°. Bridge between {2,3} and {3,5}."},

    {"name": "Hexagonal Bipyramid", "N": 8, "symmetry": "{2,3,6}", "dimension": "2D",
     "harmonics": [2, 3], "func": hexagonal_bipyramid_8,
     "description": "2 poles + 6 equatorial hexagon. {2}×{3} layered."},

    # {3,5} regime (transition)
    {"name": "Tricapped Trigonal Prism", "N": 9, "symmetry": "{3}", "dimension": "3D (early)",
     "harmonics": [3, 9], "func": tricapped_trigonal_prism_9,
     "description": "{9}={3²} overtone. 3D recursion beginning."},

    {"name": "Bicapped Square Antiprism", "N": 10, "symmetry": "{2,5}", "dimension": "3D",
     "harmonics": [2, 5], "func": bicapped_square_antiprism_10,
     "description": "BCC antiprism + 2 caps. {5} entering through capping."},

    {"name": "Pentagonal Antiprism", "N": 10, "symmetry": "{2,5}", "dimension": "3D",
     "harmonics": [2, 5], "func": pentagonal_antiprism_10,
     "description": "First full {5}-fold closed structure. Two pentagons twisted."},

    {"name": "Icosahedron", "N": 12, "symmetry": "{2,3,5}", "dimension": "3D",
     "harmonics": [2, 3, 5], "func": icosahedron_12,
     "description": "THE 3D kissing number. Full {5} expression. 12 vertices."},

    {"name": "Cuboctahedron", "N": 12, "symmetry": "{2,3,4}", "dimension": "3D",
     "harmonics": [2, 3], "func": cuboctahedron_12,
     "description": "THE FCC geometry. Where {2,3} and {3,5} converge at N=12."},

    # Overtones and 4D
    {"name": "Heptagonal Prism", "N": 14, "symmetry": "{2,7}", "dimension": "3D→4D boundary",
     "harmonics": [2, 7], "func": heptagonal_prism_14,
     "description": "{7} overtone at scale. 14={2}×{7}. Non-crystallographic machine."},

    {"name": "Dodecahedron", "N": 20, "symmetry": "{2,3,5}", "dimension": "3D (deep)",
     "harmonics": [2, 3, 5], "func": dodecahedron_20,
     "description": "{5}-dominated. 20 vertices. Dual of icosahedron."},

    {"name": "24-cell (3D projection)", "N": 24, "symmetry": "{2,3,4} in 4D", "dimension": "4D",
     "harmonics": [2, 3], "func": _24cell_vertices,
     "description": "THE 4D regular polytope. Matter/antimatter fork. 24-cell projected to 3D."},
]


def build_library():
    """Compute everything for the full library."""
    library = []

    for geo in GEOMETRIES:
        vertices = geo["func"]()
        vertices_np = [np.array(v) for v in vertices]

        angles = compute_angles(vertices_np)
        char_angles = characteristic_angles(angles)
        ev = compute_eigenvalues(vertices_np)
        spher = compute_sphericity(ev)

        entry = {
            "name": geo["name"],
            "N": geo["N"],
            "symmetry": geo["symmetry"],
            "dimension": geo["dimension"],
            "harmonics": geo["harmonics"],
            "description": geo["description"],
            "vertices": [v.tolist() for v in vertices_np],
            "characteristic_angles": char_angles,
            "all_angles": angles,
            "eigenvalues": ev.tolist(),
            "eigenvalue_ratios": [round(ev[1]/ev[0], 4) if ev[0] > 0 else 0,
                                   round(ev[2]/ev[0], 4) if ev[0] > 0 else 0],
            "sphericity": round(spher, 4),
            "found_in": [],  # populated in step 3
        }
        library.append(entry)

    return library


def print_library(library):
    """Print the library summary."""
    print(f"{'Name':30s} {'N':>3} {'Sym':>10} {'Dim':>15} {'Angles':40s} {'Spher':>7} {'EV ratios':>15}")
    print("-" * 130)
    for e in library:
        angles_str = str(e["characteristic_angles"][:8])
        evr = f"{e['eigenvalue_ratios'][0]:.3f}, {e['eigenvalue_ratios'][1]:.3f}"
        print(f"{e['name']:30s} {e['N']:3d} {e['symmetry']:>10} {e['dimension']:>15} "
              f"{angles_str:40s} {e['sphericity']:7.4f} {evr:>15}")


if __name__ == "__main__":
    library = build_library()
    print(f"\nGEOMETRIC LIBRARY — {len(library)} unique configurations")
    print("=" * 130)
    print_library(library)
    print(f"\n  Total unique geometries: {len(library)}")

    # Save
    import json
    outpath = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_library.json"
    with open(outpath, 'w') as f:
        json.dump(library, f, indent=2)
    print(f"  Saved: {outpath}")
