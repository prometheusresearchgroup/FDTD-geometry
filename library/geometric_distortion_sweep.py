#!/usr/bin/env python3
"""
GEOMETRIC DISTORTION SWEEP — Full configuration space for each topology
========================================================================
Date: 2026-04-09

For each topology (N vertices + connectivity), sweep all distortion
parameters to map the FULL family of possible geometries.

The ideal polyhedron is ONE point in a continuous family.
This sweep maps the entire family.

"If the geometry fits, wear it."
"""

import math
import numpy as np
from itertools import combinations
import json

def normalize_to_sphere(vertices, R=1.0):
    result = []
    for v in vertices:
        v = np.array(v, dtype=float)
        norm = np.linalg.norm(v)
        if norm > 1e-10:
            result.append(v * R / norm)
        else:
            result.append(v)
    return result

def compute_angles(vertices):
    n = len(vertices)
    if n < 2: return []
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
    pts = np.array(vertices)
    c = np.mean(pts, axis=0)
    centered = pts - c
    I = np.zeros((3, 3))
    for p in centered:
        r2 = np.dot(p, p)
        for a in range(3):
            for b in range(3):
                I[a, b] += r2 * (1 if a == b else 0) - p[a] * p[b]
    return np.sort(np.linalg.eigvalsh(I))[::-1]

def sphericity(ev):
    return ev[2] / ev[0] if ev[0] > 0 else 0

def char_angles(angles):
    return sorted(set(round(a) for a in angles))

def snapshot(name, topology, N, dimension, harmonics, param_name, param_val, vertices):
    verts = [np.array(v) for v in vertices]
    angles = compute_angles(verts)
    ev = compute_eigenvalues(verts)
    sph = sphericity(ev)
    return {
        "name": name,
        "topology": topology,
        "N": N,
        "dimension": dimension,
        "harmonics": harmonics,
        "distortion_param": param_name,
        "distortion_value": round(param_val, 4),
        "characteristic_angles": char_angles(angles),
        "eigenvalue_ratios": [round(ev[1]/ev[0], 4) if ev[0] > 0 else 0,
                               round(ev[2]/ev[0], 4) if ev[0] > 0 else 0],
        "sphericity": round(sph, 4),
        "vertices": [v.tolist() for v in verts],
    }


# =========================================================================
# TOPOLOGY FAMILIES — each with distortion sweeps
# =========================================================================

def sweep_N2_linear():
    """N=2: Only one configuration. No distortion possible on a sphere."""
    family = []
    verts = [np.array([0, 0, 1]), np.array([0, 0, -1])]
    family.append(snapshot("Linear", "linear", 2, "1D", [2],
                           "none", 0, verts))
    return family


def sweep_N3_triangle():
    """N=3: Triangle family. Distortion = vertex lift (planar → 3D)."""
    family = []
    steps = 15
    for i in range(steps):
        t = i / (steps - 1)  # 0 = equilateral planar, 1 = collapsed to line
        lift = t * 1.5  # z-lift of one vertex
        verts = normalize_to_sphere([
            [1, 0, lift],
            [-0.5, math.sqrt(3)/2, 0],
            [-0.5, -math.sqrt(3)/2, 0]
        ])
        label = f"Triangle lift={t:.2f}"
        family.append(snapshot(label, "triangle", 3, "2D", [3],
                               "vertex_lift", t, verts))
    return family


def sweep_N4_tetrahedron():
    """N=4: Tetrahedron family.
    Distortion: elongation along z-axis.
    t=0: flat square planar
    t=0.5: regular tetrahedron
    t=1.0: extreme elongation (approaching linear pair + pair)
    """
    family = []
    steps = 20
    for i in range(steps):
        t = i / (steps - 1)  # 0 to 1
        # Elongation: z-separation of top/bottom pair
        z_sep = t * 2.0  # 0 = flat, 1.0 = regular tet scale, 2.0 = extreme
        verts = normalize_to_sphere([
            [1, 0, z_sep],
            [-1, 0, z_sep],
            [0, 1, -z_sep],
            [0, -1, -z_sep],
        ])
        label = f"Tet elongation={t:.2f}"
        family.append(snapshot(label, "tetrahedron", 4, "2D", [2, 3],
                               "elongation", t, verts))
    return family


def sweep_N4_square():
    """N=4: Square planar → rectangular → linear.
    Distortion: aspect ratio of the rectangle.
    """
    family = []
    steps = 15
    for i in range(steps):
        t = i / (steps - 1)
        aspect = 0.2 + t * 1.8  # 0.2 = very elongated, 1.0 = square, 2.0 = elongated other way
        verts = normalize_to_sphere([
            [aspect, 0, 0], [-aspect, 0, 0],
            [0, 1, 0], [0, -1, 0],
        ])
        label = f"Square aspect={aspect:.2f}"
        family.append(snapshot(label, "square_planar", 4, "2D", [2],
                               "aspect_ratio", aspect, verts))
    return family


def sweep_N5_bipyramid():
    """N=5: Trigonal bipyramid family.
    Distortion: axial compression (pole distance).
    t=0: poles close together (nearly planar triangle + 2 near-equatorial)
    t=0.5: regular trigonal bipyramid
    t=1.0: extreme axial stretch
    """
    family = []
    steps = 15
    for i in range(steps):
        t = i / (steps - 1)
        pole_h = 0.2 + t * 1.6  # height of poles
        verts = [[0, 0, pole_h], [0, 0, -pole_h]]
        for j in range(3):
            a = 2 * math.pi * j / 3
            verts.append([math.cos(a), math.sin(a), 0])
        verts = normalize_to_sphere(verts)
        label = f"TrigBipyr axial={t:.2f}"
        family.append(snapshot(label, "trigonal_bipyramid", 5, "2D", [2, 3],
                               "axial_ratio", t, verts))
    return family


def sweep_N6_octahedron():
    """N=6: Octahedron family.
    TWO distortion parameters:
    1. Axial: oblate ↔ regular ↔ prolate (z-axis stretch)
    2. Rhombic: x vs y axis inequality
    """
    family = []
    # Sweep axial distortion
    for i in range(15):
        t = i / 14
        z_scale = 0.3 + t * 1.4  # 0.3 = very oblate, 1.0 = regular, 1.7 = prolate
        verts = normalize_to_sphere([
            [1, 0, 0], [-1, 0, 0],
            [0, 1, 0], [0, -1, 0],
            [0, 0, z_scale], [0, 0, -z_scale]
        ])
        label = f"Octa axial={z_scale:.2f}"
        family.append(snapshot(label, "octahedron", 6, "2D", [2, 3],
                               "axial_ratio", z_scale, verts))

    # Sweep rhombic distortion (x ≠ y, z=1)
    for i in range(10):
        t = i / 9
        x_scale = 0.5 + t * 1.0  # x-axis stretch
        verts = normalize_to_sphere([
            [x_scale, 0, 0], [-x_scale, 0, 0],
            [0, 1, 0], [0, -1, 0],
            [0, 0, 1], [0, 0, -1]
        ])
        label = f"Octa rhombic x={x_scale:.2f}"
        family.append(snapshot(label, "octahedron", 6, "2D", [2, 3],
                               "rhombic_ratio", x_scale, verts))
    return family


def sweep_N6_trigprism():
    """N=6: Trigonal prism family.
    Distortion: twist angle between top and bottom triangles.
    0° = eclipsed (prism), 60° = staggered (antiprism-like)
    """
    family = []
    steps = 12
    for i in range(steps):
        twist = i * 60 / (steps - 1)  # 0 to 60 degrees
        twist_rad = math.radians(twist)
        verts = []
        for z in [0.6, -0.6]:
            offset = twist_rad if z < 0 else 0
            for j in range(3):
                a = 2 * math.pi * j / 3 + offset
                verts.append([math.cos(a), math.sin(a), z])
        verts = normalize_to_sphere(verts)
        label = f"TrigPrism twist={twist:.1f}°"
        family.append(snapshot(label, "trigonal_prism", 6, "2D", [2, 3],
                               "twist_deg", twist, verts))
    return family


def sweep_N7_pentbipyr():
    """N=7: Pentagonal bipyramid family.
    The {7} overtone geometry. Distortion: pole height + pentagon pucker.
    """
    family = []
    # Pole height sweep
    for i in range(12):
        t = i / 11
        pole_h = 0.3 + t * 1.4
        verts = [[0, 0, pole_h], [0, 0, -pole_h]]
        for j in range(5):
            a = 2 * math.pi * j / 5
            verts.append([math.cos(a), math.sin(a), 0])
        verts = normalize_to_sphere(verts)
        label = f"PentBipyr pole={pole_h:.2f}"
        family.append(snapshot(label, "pentagonal_bipyramid", 7, "2D→3D", [2, 5, 7],
                               "pole_height", pole_h, verts))

    # Pentagon pucker sweep
    for i in range(8):
        t = i / 7
        pucker = t * 0.8  # alternating z displacement of pentagon vertices
        verts = [[0, 0, 1.0], [0, 0, -1.0]]
        for j in range(5):
            a = 2 * math.pi * j / 5
            z = pucker * (1 if j % 2 == 0 else -1)
            verts.append([math.cos(a), math.sin(a), z])
        verts = normalize_to_sphere(verts)
        label = f"PentBipyr pucker={pucker:.2f}"
        family.append(snapshot(label, "pentagonal_bipyramid", 7, "2D→3D", [2, 5, 7],
                               "pucker", pucker, verts))
    return family


def sweep_N8_cube_antiprism():
    """N=8: Cube ↔ Square antiprism family.
    THE bridge topology. Distortion: twist angle.
    0° = cube, 45° = square antiprism.
    Also: compression (z-axis scaling).
    """
    family = []
    # Twist sweep (cube → antiprism)
    for i in range(18):
        twist = i * 45 / 17  # 0 to 45 degrees
        twist_rad = math.radians(twist)
        verts = []
        for z in [0.5, -0.5]:
            offset = twist_rad if z < 0 else 0
            for j in range(4):
                a = 2 * math.pi * j / 4 + offset
                verts.append([math.cos(a), math.sin(a), z])
        verts = normalize_to_sphere(verts)
        label = f"Cube→Antiprism twist={twist:.1f}°"
        family.append(snapshot(label, "cube_antiprism", 8, "2D bridge", [2, 3],
                               "twist_deg", twist, verts))

    # Compression sweep (at antiprism twist=45°)
    for i in range(10):
        t = i / 9
        z_scale = 0.2 + t * 1.6
        twist_rad = math.radians(45)
        verts = []
        for z_sign in [1, -1]:
            offset = twist_rad if z_sign < 0 else 0
            for j in range(4):
                a = 2 * math.pi * j / 4 + offset
                verts.append([math.cos(a), math.sin(a), z_sign * z_scale])
        verts = normalize_to_sphere(verts)
        label = f"Antiprism compress={z_scale:.2f}"
        family.append(snapshot(label, "cube_antiprism", 8, "2D bridge", [2, 3],
                               "compression", z_scale, verts))
    return family


def sweep_N10_pentantiprism():
    """N=10: Pentagonal antiprism family.
    First full {5} structure. Distortion: twist + compression.
    """
    family = []
    # Twist sweep
    for i in range(12):
        twist = i * 36 / 11  # 0 to 36 degrees (full antiprism range)
        twist_rad = math.radians(twist)
        verts = []
        for z in [0.5, -0.5]:
            offset = twist_rad if z < 0 else 0
            for j in range(5):
                a = 2 * math.pi * j / 5 + offset
                verts.append([math.cos(a), math.sin(a), z])
        verts = normalize_to_sphere(verts)
        label = f"PentAntiprism twist={twist:.1f}°"
        family.append(snapshot(label, "pentagonal_antiprism", 10, "3D", [2, 5],
                               "twist_deg", twist, verts))

    # Compression
    for i in range(8):
        t = i / 7
        z_scale = 0.2 + t * 1.4
        twist_rad = math.radians(36)
        verts = []
        for z_sign in [1, -1]:
            offset = twist_rad if z_sign < 0 else 0
            for j in range(5):
                a = 2 * math.pi * j / 5 + offset
                verts.append([math.cos(a), math.sin(a), z_sign * z_scale])
        verts = normalize_to_sphere(verts)
        label = f"PentAntiprism compress={z_scale:.2f}"
        family.append(snapshot(label, "pentagonal_antiprism", 10, "3D", [2, 5],
                               "compression", z_scale, verts))
    return family


def sweep_N12_cuboctahedron():
    """N=12: Cuboctahedron family.
    Distortion: continuous morph toward icosahedron (Mackay distortion).
    t=0: cuboctahedron, t=1: icosahedron.
    Also: axial compression.
    """
    phi = (1 + math.sqrt(5)) / 2
    family = []

    # Cuboctahedron vertices
    cuboct = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            cuboct.append(np.array([s1, s2, 0.0]))
            cuboct.append(np.array([s1, 0.0, s2]))
            cuboct.append(np.array([0.0, s1, s2]))

    # Icosahedron vertices
    ico = []
    for s1 in [1, -1]:
        for s2 in [1, -1]:
            ico.append(np.array([0.0, s1, s2 * phi]))
            ico.append(np.array([s1, s2 * phi, 0.0]))
            ico.append(np.array([s2 * phi, 0.0, s1]))

    # Normalize both
    cuboct = [v / np.linalg.norm(v) for v in cuboct]
    ico = [v / np.linalg.norm(v) for v in ico]

    # Sort both by angle from z-axis to get consistent pairing
    def sort_key(v): return (round(math.atan2(v[1], v[0]), 2), round(v[2], 2))
    cuboct.sort(key=sort_key)
    ico.sort(key=sort_key)

    # Morph sweep
    for i in range(20):
        t = i / 19
        morphed = [(1-t) * cuboct[j] + t * ico[j] for j in range(12)]
        morphed = normalize_to_sphere(morphed)
        label = f"Cuboct→Ico morph={t:.2f}"
        family.append(snapshot(label, "cuboctahedron_ico", 12, "3D", [2, 3, 5],
                               "ico_morph", t, morphed))

    # Axial compression of cuboctahedron
    for i in range(10):
        t = i / 9
        z_scale = 0.4 + t * 1.2
        verts = []
        for s1 in [1, -1]:
            for s2 in [1, -1]:
                verts.append([s1, s2, 0.0])
                verts.append([s1, 0.0, s2 * z_scale])
                verts.append([0.0, s1, s2 * z_scale])
        verts = normalize_to_sphere(verts)
        label = f"Cuboct compress z={z_scale:.2f}"
        family.append(snapshot(label, "cuboctahedron_ico", 12, "3D", [2, 3, 5],
                               "axial_compression", z_scale, verts))
    return family


def sweep_N14_heptprism():
    """N=14: Heptagonal prism family.
    The {7} overtone at scale. Distortion: twist + compression.
    """
    family = []
    for i in range(10):
        twist = i * (180/7) / 9  # 0 to full antiprism twist
        twist_rad = math.radians(twist)
        verts = []
        for z in [0.5, -0.5]:
            offset = twist_rad if z < 0 else 0
            for j in range(7):
                a = 2 * math.pi * j / 7 + offset
                verts.append([math.cos(a), math.sin(a), z])
        verts = normalize_to_sphere(verts)
        label = f"HeptPrism twist={twist:.1f}°"
        family.append(snapshot(label, "heptagonal_prism", 14, "3D→4D", [2, 7],
                               "twist_deg", twist, verts))
    return family


# =========================================================================
# MAIN: Build the complete database
# =========================================================================

def main():
    print("GEOMETRIC DISTORTION SWEEP — Full Configuration Space")
    print("=" * 80)

    all_families = {}
    total = 0

    sweeps = [
        ("N=2 Linear", sweep_N2_linear),
        ("N=3 Triangle", sweep_N3_triangle),
        ("N=4 Tetrahedron", sweep_N4_tetrahedron),
        ("N=4 Square Planar", sweep_N4_square),
        ("N=5 Trig Bipyramid", sweep_N5_bipyramid),
        ("N=6 Octahedron", sweep_N6_octahedron),
        ("N=6 Trig Prism", sweep_N6_trigprism),
        ("N=7 Pent Bipyramid", sweep_N7_pentbipyr),
        ("N=8 Cube↔Antiprism", sweep_N8_cube_antiprism),
        ("N=10 Pent Antiprism", sweep_N10_pentantiprism),
        ("N=12 Cuboct↔Ico", sweep_N12_cuboctahedron),
        ("N=14 Hept Prism", sweep_N14_heptprism),
    ]

    for name, func in sweeps:
        family = func()
        all_families[name] = family
        total += len(family)
        print(f"  {name:30s}: {len(family):3d} configurations")

        # Show angle range for the family
        all_angles = set()
        for entry in family:
            all_angles.update(entry["characteristic_angles"])
        spher_range = [entry["sphericity"] for entry in family]
        print(f"    Angle range: {min(all_angles)}° to {max(all_angles)}°")
        print(f"    Sphericity range: {min(spher_range):.4f} to {max(spher_range):.4f}")

    print(f"\n  TOTAL CONFIGURATIONS: {total}")
    print(f"  TOTAL FAMILIES: {len(all_families)}")

    # Flatten for database
    database = []
    for family_name, family in all_families.items():
        for entry in family:
            entry["family"] = family_name
            database.append(entry)

    # Save
    outpath = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_distortion_database.json"
    with open(outpath, 'w') as f:
        json.dump(database, f, indent=2)
    print(f"\n  Database saved: {outpath}")
    print(f"  {len(database)} total entries")

    # Summary table
    print(f"\n{'Family':30s} {'Configs':>8} {'Angle min':>10} {'Angle max':>10} {'Spher min':>10} {'Spher max':>10}")
    print("-" * 88)
    for name, family in all_families.items():
        all_a = set()
        for e in family: all_a.update(e["characteristic_angles"])
        sph = [e["sphericity"] for e in family]
        print(f"{name:30s} {len(family):8d} {min(all_a):10d} {max(all_a):10d} {min(sph):10.4f} {max(sph):10.4f}")


if __name__ == "__main__":
    main()
