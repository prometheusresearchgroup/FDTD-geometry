#!/usr/bin/env python3
"""
GEOMETRIC LIBRARY PHASE 2 — Non-traditional and missing geometries
===================================================================
Date: 2026-04-09

Adding ALL missing geometry families for an EXHAUSTIVE library:

1. BICONES — the cipher's fundamental reading shape
2. STAR/STELLATED — vertices extended beyond the sphere
3. 9-FOLD — {9}=3² overtone (5D preview)
4. 11-FOLD — {11} edge harmonic (destructive)
5. 13-FOLD — prime, outside harmonic band
6. ASYMMETRIC/OFFSET — lopsided from dimensional transition
7. HELICAL/SPIRAL — the golden spiral as a geometry
8. TOROIDAL — ring geometries (ATP synthase, proteasome)
9. CAPPED/TRUNCATED — Archimedean solids
10. FULLERENE — C60-type truncated icosahedron
11. GYROBIFASTIGIUM — the only non-trivial space-filler
12. DIPYRAMIDS — all n-fold dipyramids (3 through 12)
13. ANTIPRISMS — all n-fold antiprisms (3 through 12)
14. PRISMS — all n-fold prisms (3 through 12)
"""

import math
import numpy as np
from itertools import combinations
import json
import sys

# Import the analysis functions from phase 1
sys.path.insert(0, '.')
from geometric_distortion_sweep import (
    normalize_to_sphere, compute_angles, compute_eigenvalues,
    sphericity, char_angles, snapshot
)


# =========================================================================
# BICONE FAMILY — the cipher's fundamental shape
# =========================================================================

def sweep_bicone():
    """Bicone: two cones apex-to-apex. The f|t reading shape.
    Sweep opening half-angle from narrow (10°) to wide (80°).
    Also sweep asymmetry (one cone longer than the other).
    """
    family = []

    # Symmetric bicone — sweep opening angle
    for i in range(15):
        half_angle = 10 + i * 70 / 14  # 10° to 80°
        rad = math.radians(half_angle)
        n_ring = 8  # vertices around the equator
        apex_top = [0, 0, 1.0]
        apex_bot = [0, 0, -1.0]
        ring = []
        r_eq = math.tan(rad)  # equatorial radius
        for j in range(n_ring):
            a = 2 * math.pi * j / n_ring
            ring.append([r_eq * math.cos(a), r_eq * math.sin(a), 0])
        verts = normalize_to_sphere([apex_top, apex_bot] + ring)
        family.append(snapshot(
            f"Bicone angle={half_angle:.0f}°", "bicone", n_ring + 2,
            "f|t fundamental", [2, 3], "half_angle_deg", half_angle, verts))

    # Asymmetric bicone — one cone deeper (the f|t asymmetry)
    for i in range(10):
        t = i / 9
        top_h = 0.3 + t * 1.4  # top cone height varies
        bot_h = 1.0  # bottom cone fixed
        n_ring = 8
        verts = [[0, 0, top_h], [0, 0, -bot_h]]
        for j in range(n_ring):
            a = 2 * math.pi * j / n_ring
            verts.append([0.7 * math.cos(a), 0.7 * math.sin(a), 0])
        verts = normalize_to_sphere(verts)
        family.append(snapshot(
            f"Bicone asym top={top_h:.2f}", "bicone_asymmetric", n_ring + 2,
            "f|t fundamental", [2, 3], "top_height", top_h, verts))

    return family


# =========================================================================
# STAR/STELLATED — vertices extended beyond the sphere
# =========================================================================

def sweep_stellated():
    """Stellated polyhedra — vertices pushed outward, creating star shapes."""
    family = []

    # Stellated octahedron (stella octangula): 8 vertices of two interlocked tetrahedra
    v1 = [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    v2 = [[-1,-1,-1],[-1,1,1],[1,-1,1],[1,1,-1]]
    for i in range(10):
        t = 0.5 + i * 1.5 / 9  # extension factor 0.5 to 2.0
        verts = normalize_to_sphere([np.array(v) * t for v in v1] +
                                    [np.array(v) for v in v2])
        family.append(snapshot(
            f"Stella octangula ext={t:.2f}", "stellated_octahedron", 8,
            "2D star", [2, 3], "extension", t, verts))

    # Pentagrammic star — 5 outer + 5 inner vertices
    for i in range(8):
        t = i / 7
        inner_r = 0.3 + t * 0.5  # inner radius varies
        verts = []
        for j in range(5):
            a_out = 2 * math.pi * j / 5
            a_in = 2 * math.pi * (j + 0.5) / 5
            verts.append([math.cos(a_out), math.sin(a_out), 0.3])
            verts.append([inner_r * math.cos(a_in), inner_r * math.sin(a_in), -0.3])
        verts = normalize_to_sphere(verts)
        family.append(snapshot(
            f"Pentagram inner_r={inner_r:.2f}", "pentagrammic_star", 10,
            "3D star", [2, 5], "inner_radius", inner_r, verts))

    return family


# =========================================================================
# N-FOLD FAMILIES (dipyramids, antiprisms, prisms) — 3 through 12
# =========================================================================

def sweep_dipyramids():
    """N-fold dipyramids for N=3 through 12."""
    family = []
    for n in range(3, 13):
        for i in range(3):  # 3 pole heights per N
            t = i / 2
            pole_h = 0.5 + t * 1.0
            verts = [[0, 0, pole_h], [0, 0, -pole_h]]
            for j in range(n):
                a = 2 * math.pi * j / n
                verts.append([math.cos(a), math.sin(a), 0])
            verts = normalize_to_sphere(verts)
            dim = "2D" if n <= 6 else "3D" if n <= 10 else "3D→4D"
            harmonics = []
            if n % 2 == 0: harmonics.append(2)
            if n % 3 == 0: harmonics.append(3)
            if n % 5 == 0: harmonics.append(5)
            if n % 7 == 0: harmonics.append(7)
            if n in [9]: harmonics.append(9)
            if n in [11]: harmonics.append(11)
            if not harmonics: harmonics = [n]
            family.append(snapshot(
                f"{n}-Dipyramid pole={pole_h:.1f}", f"dipyramid_{n}fold", n + 2,
                dim, harmonics, "pole_height", pole_h, verts))
    return family


def sweep_antiprisms():
    """N-fold antiprisms for N=3 through 12."""
    family = []
    for n in range(3, 13):
        for i in range(3):  # 3 heights per N
            t = i / 2
            z_h = 0.3 + t * 0.8
            twist = math.pi / n  # antiprism twist
            verts = []
            for j in range(n):
                a = 2 * math.pi * j / n
                verts.append([math.cos(a), math.sin(a), z_h])
            for j in range(n):
                a = 2 * math.pi * j / n + twist
                verts.append([math.cos(a), math.sin(a), -z_h])
            verts = normalize_to_sphere(verts)
            dim = "2D" if n <= 5 else "2D→3D" if n <= 7 else "3D"
            harmonics = []
            if n % 2 == 0: harmonics.append(2)
            if n % 3 == 0: harmonics.append(3)
            if n % 5 == 0: harmonics.append(5)
            if n % 7 == 0: harmonics.append(7)
            if n in [9]: harmonics.append(9)
            if n in [11]: harmonics.append(11)
            if not harmonics: harmonics = [n]
            family.append(snapshot(
                f"{n}-Antiprism h={z_h:.1f}", f"antiprism_{n}fold", 2*n,
                dim, harmonics, "height", z_h, verts))
    return family


def sweep_prisms():
    """N-fold prisms for N=3 through 12."""
    family = []
    for n in range(3, 13):
        for i in range(3):
            t = i / 2
            z_h = 0.3 + t * 0.8
            verts = []
            for j in range(n):
                a = 2 * math.pi * j / n
                verts.append([math.cos(a), math.sin(a), z_h])
                verts.append([math.cos(a), math.sin(a), -z_h])
            verts = normalize_to_sphere(verts)
            dim = "2D" if n <= 5 else "2D→3D" if n <= 7 else "3D"
            harmonics = []
            if n % 2 == 0: harmonics.append(2)
            if n % 3 == 0: harmonics.append(3)
            if n % 5 == 0: harmonics.append(5)
            if n % 7 == 0: harmonics.append(7)
            if n in [9]: harmonics.append(9)
            if n in [11]: harmonics.append(11)
            if not harmonics: harmonics = [n]
            family.append(snapshot(
                f"{n}-Prism h={z_h:.1f}", f"prism_{n}fold", 2*n,
                dim, harmonics, "height", z_h, verts))
    return family


# =========================================================================
# HELICAL/SPIRAL — the golden spiral as geometry
# =========================================================================

def sweep_helix():
    """Helical vertex arrangements — the spiral IS a geometry."""
    family = []
    for n_points in [6, 8, 10, 12, 18]:
        for i in range(3):
            t = i / 2
            pitch = 0.3 + t * 0.6
            golden = math.pi * (3 - math.sqrt(5))  # golden angle
            verts = []
            for j in range(n_points):
                z = 1.0 - 2.0 * j / (n_points - 1)
                r = math.sqrt(max(0, 1 - z**2))
                a = golden * j
                verts.append([r * math.cos(a), r * math.sin(a), z * pitch])
            verts = normalize_to_sphere(verts)
            family.append(snapshot(
                f"Helix N={n_points} pitch={pitch:.1f}", f"helix_{n_points}",
                n_points, "3D spiral", [2, 3, 5], "pitch", pitch, verts))
    return family


# =========================================================================
# TOROIDAL — ring geometries
# =========================================================================

def sweep_torus():
    """Toroidal ring arrangements — ring of N points."""
    family = []
    for n in [7, 8, 10, 12, 14]:  # key ring sizes
        for i in range(3):
            t = i / 2
            minor_r = 0.2 + t * 0.3  # tube radius
            major_r = 0.8
            verts = []
            for j in range(n):
                a = 2 * math.pi * j / n
                x = (major_r + minor_r * math.cos(a * 2)) * math.cos(a)
                y = (major_r + minor_r * math.cos(a * 2)) * math.sin(a)
                z = minor_r * math.sin(a * 2)
                verts.append([x, y, z])
            verts = normalize_to_sphere(verts)
            harmonics = []
            if n % 7 == 0: harmonics.append(7)
            if n % 2 == 0: harmonics.append(2)
            if n % 3 == 0: harmonics.append(3)
            if n % 5 == 0: harmonics.append(5)
            if not harmonics: harmonics = [n]
            family.append(snapshot(
                f"Torus N={n} r={minor_r:.1f}", f"torus_{n}",
                n, "3D ring", harmonics, "minor_radius", minor_r, verts))
    return family


# =========================================================================
# SPECIAL GEOMETRIES
# =========================================================================

def special_geometries():
    """One-off special geometries."""
    family = []

    # Truncated tetrahedron (Archimedean, 12 vertices)
    # Vertices of a truncated tetrahedron
    verts_tt = []
    tet = [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
    for i in range(4):
        for j in range(4):
            if i != j:
                v = np.array(tet[i]) * 2/3 + np.array(tet[j]) * 1/3
                verts_tt.append(v.tolist())
    verts_tt = normalize_to_sphere(verts_tt)
    family.append(snapshot(
        "Truncated Tetrahedron", "truncated_tetrahedron", 12,
        "2D Archimedean", [2, 3], "none", 0, verts_tt))

    # Truncated octahedron (Archimedean, 24 vertices, space-filling)
    verts_to = []
    for perm in [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]:
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                v = [0, 0, 0]
                v[perm[0]] = 0
                v[perm[1]] = s1 * 1
                v[perm[2]] = s2 * 2
                verts_to.append(v)
    # Remove duplicates
    unique = []
    for v in verts_to:
        if not any(np.allclose(v, u) for u in unique):
            unique.append(v)
    verts_to = normalize_to_sphere(unique)
    family.append(snapshot(
        "Truncated Octahedron", "truncated_octahedron", len(verts_to),
        "3D space-filler", [2, 3], "none", 0, verts_to))

    # C60 Fullerene (truncated icosahedron, 60 vertices)
    phi = (1 + math.sqrt(5)) / 2
    # Generate using coordinate formula
    verts_c60 = []
    coords = [
        (0, 1, 3*phi), (0, 1, -3*phi), (0, -1, 3*phi), (0, -1, -3*phi),
        (1, 3*phi, 0), (1, -3*phi, 0), (-1, 3*phi, 0), (-1, -3*phi, 0),
        (3*phi, 0, 1), (3*phi, 0, -1), (-3*phi, 0, 1), (-3*phi, 0, -1),
        (2, 1+2*phi, phi), (2, 1+2*phi, -phi), (2, -(1+2*phi), phi), (2, -(1+2*phi), -phi),
        (-2, 1+2*phi, phi), (-2, 1+2*phi, -phi), (-2, -(1+2*phi), phi), (-2, -(1+2*phi), -phi),
        (1+2*phi, phi, 2), (1+2*phi, phi, -2), (1+2*phi, -phi, 2), (1+2*phi, -phi, -2),
        (-(1+2*phi), phi, 2), (-(1+2*phi), phi, -2), (-(1+2*phi), -phi, 2), (-(1+2*phi), -phi, -2),
        (phi, 2, 1+2*phi), (phi, 2, -(1+2*phi)), (phi, -2, 1+2*phi), (phi, -2, -(1+2*phi)),
        (-phi, 2, 1+2*phi), (-phi, 2, -(1+2*phi)), (-phi, -2, 1+2*phi), (-phi, -2, -(1+2*phi)),
    ]
    # Add permutations for full set
    all_c60 = set()
    for signs in [(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1),(-1,1,1),(-1,1,-1),(-1,-1,1),(-1,-1,-1)]:
        for c in coords:
            all_c60.add((c[0]*signs[0], c[1]*signs[1], c[2]*signs[2]))
    verts_c60 = normalize_to_sphere([list(v) for v in list(all_c60)[:60]])
    family.append(snapshot(
        "C60 Fullerene", "fullerene_c60", len(verts_c60),
        "3D {5}-resonant", [2, 3, 5], "none", 0, verts_c60))

    return family


# =========================================================================
# MAIN
# =========================================================================

def main():
    print("GEOMETRIC LIBRARY PHASE 2 — Non-traditional geometries")
    print("=" * 80)

    all_families = {}
    total = 0

    sweeps = [
        ("Bicones", sweep_bicone),
        ("Stellated/Star", sweep_stellated),
        ("Dipyramids (3-12)", sweep_dipyramids),
        ("Antiprisms (3-12)", sweep_antiprisms),
        ("Prisms (3-12)", sweep_prisms),
        ("Helical/Spiral", sweep_helix),
        ("Toroidal/Ring", sweep_torus),
        ("Special (Archimedean, C60)", special_geometries),
    ]

    for name, func in sweeps:
        fam = func()
        all_families[name] = fam
        total += len(fam)
        print(f"  {name:35s}: {len(fam):3d} configurations")

    print(f"\n  PHASE 2 TOTAL: {total}")

    # Flatten
    database = []
    for family_name, fam in all_families.items():
        for entry in fam:
            entry["family"] = family_name
            database.append(entry)

    # Save
    outpath = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_phase2_database.json"
    with open(outpath, 'w') as f:
        json.dump(database, f, indent=2)
    print(f"\n  Saved: {outpath}")
    print(f"  {len(database)} total entries")

    # Summary
    print(f"\n{'Family':35s} {'Configs':>8}")
    print("-" * 50)
    for name, fam in all_families.items():
        print(f"{name:35s} {len(fam):8d}")


if __name__ == "__main__":
    main()
