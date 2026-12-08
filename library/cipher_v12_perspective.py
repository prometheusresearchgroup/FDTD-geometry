#!/usr/bin/env python3
"""
CIPHER v12 — DIMENSIONAL PERSPECTIVE ENGINE
=============================================
Date: 2026-04-09

The cipher reads geometry from the correct dimensional perspective
based on the cluster's fill state relative to the kissing number.

IF the cluster is at or below the decoherence boundary (r=0.5 of
the kissing number = CN ≤ 6), the geometry is still in the {2,3}
regime. Read from the 2D PERSPECTIVE: top-down, maximum separation.
This IS the {2,3} natural geometry.

IF the cluster is above decoherence (CN ≥ 7), {3,5} has entered.
Read from the 3D PERSPECTIVE: the terrain spiral with golden angle
packing.

This is NOT an imposed rule — it is reading the fill state and using
the perspective that the dimensional geometry demands.

The kissing number (12) is the capacity of {3,5} on a sphere.
  CN/12 < 0.29:  below overflow → {2} pure
  CN/12 = 0.50:  decoherence → {2,3} equilibrium (octahedron)
  CN/12 = 0.67:  above decoherence → {3,5} entering
  CN/12 = 1.00:  full → {3,5} complete

PERSPECTIVES:
  2D (top-down): maximum separation on sphere (Thomson equilibrium)
    This is the natural geometry of {2,3}: pairs and right angles.
  3D (x,y,z): terrain spiral (golden angle, progressive filling)
    This is the natural geometry of {3,5}: phi packing.
  4D (24-cell): matter/antimatter perspectives (future, CN>12)
  5D: includes neutral (future)
"""

import math
import numpy as np
from itertools import combinations

# Import the terrain engine
from cipher_v12_clean import (
    compton_d, ratio_at, angle_rad, topo_factor,
    fill_cluster_clean, measure_bond_angles, pitch_angle
)

# === KISSING NUMBER AND DECOHERENCE ===
KISSING_3D = 12   # 3D sphere kissing number
DECOHERENCE = 0.5  # r=0.5 universal decoherence


# === 2D PERSPECTIVE: THOMSON EQUILIBRIUM ===
# Maximum separation on a sphere = the {2,3} natural geometry

def thomson_placement(n_atoms, R=10.0):
    """
    Place atoms at maximum separation on a sphere.
    This IS the 2D perspective — top-down, {2,3} organized.

    Uses the Fibonacci sphere as the initial placement
    (which converges with Thomson for small N), then
    the known exact solutions for N=2,3,4,5,6,8.
    """
    if n_atoms == 1:
        return [np.array([0, 0, 0])]

    if n_atoms == 2:
        # Linear: opposite poles
        return [np.array([0, 0, R]), np.array([0, 0, -R])]

    if n_atoms == 3:
        # Equilateral triangle in equatorial plane
        positions = []
        for i in range(3):
            angle = 2 * math.pi * i / 3
            positions.append(np.array([R * math.cos(angle), R * math.sin(angle), 0]))
        return positions

    if n_atoms == 4:
        # Tetrahedron
        positions = [
            np.array([1, 1, 1]),
            np.array([1, -1, -1]),
            np.array([-1, 1, -1]),
            np.array([-1, -1, 1]),
        ]
        return [R * p / np.linalg.norm(p) for p in positions]

    if n_atoms == 5:
        # Trigonal bipyramid: 2 poles + 3 equatorial
        positions = [
            np.array([0, 0, R]),
            np.array([0, 0, -R]),
        ]
        for i in range(3):
            angle = 2 * math.pi * i / 3
            positions.append(np.array([R * math.cos(angle), R * math.sin(angle), 0]))
        return positions

    if n_atoms == 6:
        # Octahedron: 3 mutually perpendicular axes
        return [
            np.array([R, 0, 0]), np.array([-R, 0, 0]),
            np.array([0, R, 0]), np.array([0, -R, 0]),
            np.array([0, 0, R]), np.array([0, 0, -R]),
        ]

    if n_atoms == 8:
        # Square antiprism (Thomson solution for N=8)
        positions = []
        for i in range(4):
            angle = 2 * math.pi * i / 4
            z = R * 0.5
            r_xy = R * math.sqrt(1 - 0.25)
            positions.append(np.array([r_xy * math.cos(angle), r_xy * math.sin(angle), z]))
        for i in range(4):
            angle = 2 * math.pi * (i + 0.5) / 4
            z = -R * 0.5
            r_xy = R * math.sqrt(1 - 0.25)
            positions.append(np.array([r_xy * math.cos(angle), r_xy * math.sin(angle), z]))
        return positions

    # Fallback for other N: Fibonacci sphere (good approximation)
    golden = math.pi * (3.0 - math.sqrt(5.0))
    positions = []
    for i in range(n_atoms):
        if n_atoms == 1:
            z_frac = 0.0
        elif n_atoms == 2:
            z_frac = 1.0 - 2.0 * i
        else:
            z_frac = 1.0 - 2.0 * i / (n_atoms - 1)
        phi = golden * i
        r_xy = R * math.sqrt(max(0, 1 - z_frac**2))
        z = z_frac * R
        positions.append(np.array([r_xy * math.cos(phi), r_xy * math.sin(phi), z]))
    return positions


# === DIMENSIONAL PERSPECTIVE FILL ===

def fill_cluster_perspective(atom_mass, n_atoms):
    """
    Place atoms using the correct dimensional perspective
    based on the cluster's fill state.

    The if-statement:
      IF the cluster is at or below decoherence (CN/12 ≤ 0.5):
        Read from 2D perspective (Thomson, maximum separation)
      ELSE:
        Read from 3D perspective (terrain spiral)

    This is reading the geometry from the vantage point that
    the dimensional fill state demands.
    """
    fill_fraction = n_atoms / KISSING_3D

    d_atom = compton_d(atom_mass)
    topo = topo_factor(d_atom)

    if fill_fraction <= DECOHERENCE:
        # 2D perspective: top-down, {2,3} geometry
        # Maximum separation IS the natural {2,3} equilibrium
        positions = thomson_placement(n_atoms)
        perspective = "2D"
    else:
        # 3D perspective: terrain spiral, {3,5} geometry
        # The golden angle packing IS the natural {3,5} equilibrium
        positions, depths, topo = fill_cluster_clean(atom_mass, n_atoms)
        perspective = "3D"

    return positions, topo, perspective


# === FULL TEST RUNNER ===

KNOWN_ANGLES = {
    "12AB":  {"cn":12, "angles":[60,90,120,180]},
    "12ABC": {"cn":12, "angles":[60,90,120,180]},
    "8open": {"cn":8,  "angles":[70.5,109.5]},
    "4tet":  {"cn":4,  "angles":[109.5]},
    "6layer":{"cn":6,  "angles":[90,180]},
    "mol":   {"cn":1,  "angles":[]},
    "complex":{"cn":8, "angles":[60,70.5,90,109.5]},
    "ortho": {"cn":6,  "angles":[85,90,95,180]},
    "rhombo":{"cn":6,  "angles":[60,90,120]},
    "SC":    {"cn":6,  "angles":[90,180]},
}

ALL_ELEMENTS = [
    (1,'H',1.008),(2,'He',4.003),(3,'Li',6.941),(4,'Be',9.012),
    (5,'B',10.811),(6,'C',12.011),(7,'N',14.007),(8,'O',15.999),
    (9,'F',18.998),(10,'Ne',20.180),(11,'Na',22.990),(12,'Mg',24.305),
    (13,'Al',26.982),(14,'Si',28.086),(15,'P',30.974),(16,'S',32.065),
    (17,'Cl',35.453),(18,'Ar',39.948),(19,'K',39.098),(20,'Ca',40.078),
    (21,'Sc',44.956),(22,'Ti',47.867),(23,'V',50.942),(24,'Cr',51.996),
    (25,'Mn',54.938),(26,'Fe',55.845),(27,'Co',58.933),(28,'Ni',58.693),
    (29,'Cu',63.546),(30,'Zn',65.380),(31,'Ga',69.723),(32,'Ge',72.640),
    (33,'As',74.922),(34,'Se',78.960),(35,'Br',79.904),(36,'Kr',83.798),
    (37,'Rb',85.468),(38,'Sr',87.620),(39,'Y',88.906),(40,'Zr',91.224),
    (41,'Nb',92.906),(42,'Mo',95.960),(43,'Tc',98.000),(44,'Ru',101.07),
    (45,'Rh',102.906),(46,'Pd',106.42),(47,'Ag',107.868),(48,'Cd',112.411),
    (49,'In',114.818),(50,'Sn',118.710),(51,'Sb',121.760),(52,'Te',127.60),
    (53,'I',126.904),(54,'Xe',131.293),(55,'Cs',132.905),(56,'Ba',137.327),
    (57,'La',138.905),(58,'Ce',140.116),(59,'Pr',140.908),(60,'Nd',144.242),
    (61,'Pm',145.0),(62,'Sm',150.36),(63,'Eu',151.964),(64,'Gd',157.25),
    (65,'Tb',158.925),(66,'Dy',162.50),(67,'Ho',164.930),(68,'Er',167.259),
    (69,'Tm',168.934),(70,'Yb',173.054),(71,'Lu',174.967),(72,'Hf',178.49),
    (73,'Ta',180.948),(74,'W',183.84),(75,'Re',186.207),(76,'Os',190.23),
    (77,'Ir',192.217),(78,'Pt',195.084),(79,'Au',196.967),(80,'Hg',200.59),
    (81,'Tl',204.383),(82,'Pb',207.2),(83,'Bi',208.980),(84,'Po',209.0),
    (85,'At',210.0),(86,'Rn',222.0),(87,'Fr',223.0),(88,'Ra',226.0),
    (89,'Ac',227.0),(90,'Th',232.038),(91,'Pa',231.036),(92,'U',238.029),
    (93,'Np',237.0),(94,'Pu',244.0),(95,'Am',243.0),(96,'Cm',247.0),
    (97,'Bk',247.0),(98,'Cf',251.0),(99,'Es',252.0),(100,'Fm',257.0),
    (101,'Md',258.0),(102,'No',259.0),(103,'Lr',262.0),(104,'Rf',267.0),
    (105,'Db',268.0),(106,'Sg',271.0),(107,'Bh',272.0),(108,'Hs',270.0),
    (109,'Mt',276.0),(110,'Ds',281.0),(111,'Rg',280.0),(112,'Cn',285.0),
    (113,'Nh',284.0),(114,'Fl',289.0),(115,'Mc',288.0),(116,'Lv',293.0),
    (117,'Ts',294.0),(118,'Og',294.0),
]

KNOWN = {
    1:"12AB",2:"12AB",3:"8open",4:"12AB",5:"rhombo",6:"4tet",
    7:"mol",8:"mol",9:"mol",10:"12ABC",11:"8open",12:"12AB",
    13:"12ABC",14:"4tet",15:"mol",16:"mol",17:"mol",18:"12ABC",
    19:"8open",20:"12ABC",21:"12AB",22:"12AB",23:"8open",24:"8open",
    25:"complex",26:"8open",27:"12AB",28:"12ABC",29:"12ABC",30:"12AB",
    31:"ortho",32:"4tet",33:"6layer",34:"6layer",35:"ortho",36:"12ABC",
    37:"8open",38:"12ABC",39:"12AB",40:"12AB",41:"8open",42:"8open",
    43:"12AB",44:"12AB",45:"12ABC",46:"12ABC",47:"12ABC",48:"12AB",
    49:"12ABC",50:"4tet",51:"6layer",52:"6layer",53:"ortho",54:"12ABC",
    55:"8open",56:"8open",57:"12AB",58:"12ABC",59:"12AB",60:"12AB",
    61:"12AB",62:"12AB",63:"8open",64:"12AB",65:"12AB",66:"12AB",
    67:"12AB",68:"12AB",69:"12AB",70:"12ABC",71:"12AB",72:"12AB",
    73:"8open",74:"8open",75:"12AB",76:"12AB",77:"12ABC",78:"12ABC",
    79:"12ABC",80:"6layer",81:"12AB",82:"12ABC",83:"6layer",84:"SC",
    85:"?",86:"12ABC",87:"8open",88:"8open",89:"12ABC",90:"12ABC",
    91:"complex",92:"complex",93:"complex",94:"complex",
    95:"12AB",96:"12AB",97:"12AB",98:"12AB",99:"12ABC",100:"?",
    101:"?",102:"?",103:"12AB",104:"12AB",105:"8open",106:"8open",
    107:"8open",108:"12AB",109:"12ABC",110:"12ABC",111:"12ABC",112:"12AB",
    113:"12AB",114:"12ABC",115:"12AB",116:"12ABC",117:"?",118:"12ABC",
}


def main():
    import json

    print("=" * 120)
    print("  CIPHER v12 — DIMENSIONAL PERSPECTIVE TEST")
    print("  2D perspective (Thomson) for CN ≤ 6  |  3D perspective (terrain) for CN ≥ 7")
    print("  Decoherence boundary: CN/12 = 0.5")
    print("=" * 120)

    results = []
    good = partial = miss = na = 0
    total_angles = total_hit = 0
    all_signed = []

    for Z, sym, mass in ALL_ELEMENTS:
        known_type = KNOWN.get(Z, "?")
        if known_type == "?" or known_type not in KNOWN_ANGLES:
            na += 1; continue
        known_info = KNOWN_ANGLES[known_type]
        cn = known_info["cn"]
        expected = known_info["angles"]
        if cn < 2:
            na += 1; continue

        # Perspective-based placement
        positions, topo, perspective = fill_cluster_perspective(mass, cn)
        cipher_angles, cipher_mean = measure_bond_angles(positions)
        cipher_unique = sorted(set(round(a, 0) for a in cipher_angles))

        d_atom = compton_d(mass)
        pitch = pitch_angle(d_atom)
        fill = cn / KISSING_3D

        matched = []
        for exp_a in expected:
            closest = min(cipher_unique, key=lambda x: abs(x-exp_a)) if cipher_unique else -1
            diff = abs(closest - exp_a) if closest >= 0 else 999
            signed = closest - exp_a if closest >= 0 else 999
            matched.append({"exp": exp_a, "got": closest, "diff": round(diff, 1),
                           "signed": round(signed, 1), "hit": diff <= 3.0})
            all_signed.append(signed)

        n_hit = sum(1 for m in matched if m["hit"])
        total_angles += len(expected)
        total_hit += n_hit

        if n_hit == len(expected):
            status = "ALL"; good += 1
        elif n_hit > 0:
            status = "PARTIAL"; partial += 1
        else:
            status = "MISS"; miss += 1

        results.append({
            "Z": Z, "sym": sym, "cn": cn, "topo": round(topo, 2),
            "pitch": round(pitch, 2), "fill": round(fill, 3),
            "perspective": perspective, "status": status,
            "matched": matched,
        })

        pairs = "  ".join(f"{m['exp']}>{m['got']}({m['signed']:+.0f})"
                          for m in matched)
        print(f"  Z={Z:>3d} {sym:>3s} CN={cn:>2d} fill={fill:.2f} [{perspective}] "
              f"[{status:>7s}]  {pairs}")

    total = good + partial + miss
    sv = np.array([s for s in all_signed if abs(s) < 500])

    print()
    print("=" * 120)
    print("  RESULTS — DIMENSIONAL PERSPECTIVE")
    print("-" * 120)
    print(f"  ALL match:      {good:>3d} / {total} ({100*good/total:.1f}%)")
    print(f"  PARTIAL:        {partial:>3d} / {total}")
    print(f"  MISS:           {miss:>3d} / {total}")
    print(f"  ALL + PARTIAL:  {good+partial:>3d} / {total} ({100*(good+partial)/total:.1f}%)")
    print(f"  Angle hit rate: {total_hit:>3d} / {total_angles} ({100*total_hit/total_angles:.1f}%)")
    print(f"\n  Mean signed error: {sv.mean():+.2f} deg")
    print(f"  Median signed:     {np.median(sv):+.2f} deg")
    print()
    print(f"  COMPARISON:")
    print(f"    v11 (snap+eigen):        ALL=71, angles=322/363 (88.7%)")
    print(f"    v12 (clean terrain):     ALL=82, angles=327/363 (90.1%)")
    print(f"    v12 (perspective):       ALL={good}, angles={total_hit}/{total_angles} ({100*total_hit/total_angles:.1f}%)")
    print("=" * 120)

    # Save
    output = {
        "test": "DIMENSIONAL_PERSPECTIVE",
        "date": "2026-04-09",
        "method": "Thomson for CN<=6 (2D), terrain for CN>=7 (3D)",
        "decoherence": 0.5,
        "result": {"good": good, "partial": partial, "miss": miss,
                   "angle_hit": total_hit, "angle_total": total_angles},
        "results": results,
    }
    outpath = os.path.join(os.path.dirname(__file__), 'TEST_PERSPECTIVE.json')
    with open(outpath, 'w') as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Saved: {outpath}")


if __name__ == '__main__':
    import os
    main()
