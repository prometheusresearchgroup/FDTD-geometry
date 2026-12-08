#!/usr/bin/env python3
"""
GEOMETRIC FAMILY TREE — Hierarchy of shapes and their lineage
================================================================
Date: 2026-04-09

Maps all geometric topologies into family trees showing how shapes
evolve from their parent forms. Each branch represents a geometric
relationship — how one shape becomes another through:
  - Adding vertices
  - Changing symmetry
  - Distortion (elongation, twist, compression)
  - Dimensional progression

Focus: PULSED data only (29% duty cycle — where the action is).
"""

import json
import os
import numpy as np

# Load all databases
MASTER_DB = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_master_database.json"
PULSED_DIR = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/fdtd_results_pulsed"
MISMATCH_DIR = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/fdtd_results_mismatch"

# Material properties by crystal structure / coordination
# These are GEOMETRIC properties — what the geometry produces
# No external explanations. The geometry speaks.
PROPERTIES_BY_GEOMETRY = {
    # CN=4 Diamond family (tetrahedron)
    "tetrahedron": {
        "elements": ["C (diamond)", "Si", "Ge", "Sn (alpha)", "SiC"],
        "properties": {
            "conductivity": "insulator to semiconductor",
            "magnetism": "diamagnetic",
            "hardness": "extreme (diamond) to moderate",
            "brittleness": "brittle",
            "optical": "transparent to IR-transparent",
        },
        "geometric_note": "4 vertices, maximum separation, single eigenvalue. Rigid, locked, no slip planes."
    },

    # CN=6 Octahedral family
    "octahedron": {
        "elements": ["NaCl-type (Na,K,Rb,Cs + Cl,Br,I)", "MgO", "FeO", "CoO", "NiO", "TiO2 (rutile)"],
        "properties": {
            "conductivity": "insulator (ionic) to semiconductor",
            "magnetism": "varies — antiferro (NiO, CoO, FeO) or diamagnetic (MgO, NaCl)",
            "hardness": "moderate",
            "brittleness": "brittle (ionic cleavage)",
            "optical": "transparent (wide gap)",
        },
        "geometric_note": "6 vertices, 3 perpendicular axes, sphericity=1.0. Highly symmetric = stable but locked."
    },

    # CN=6 Trigonal prism family
    "trigonal_prism": {
        "elements": ["MoS2", "WS2", "NbS2", "TaS2", "NbSe2"],
        "properties": {
            "conductivity": "semiconductor (MoS2) to metal (NbS2)",
            "magnetism": "diamagnetic to Pauli paramagnetic",
            "hardness": "soft (lubricant — layers slide)",
            "brittleness": "layered — flexible in-plane, cleaves between layers",
            "optical": "direct bandgap (monolayer MoS2)",
        },
        "geometric_note": "6 vertices but NOT octahedral. Two stacked triangles. Layered = slip planes between prism faces."
    },

    # CN=8 BCC family (square antiprism / cube)
    "cube_antiprism": {
        "elements": ["Fe", "Cr", "V", "W", "Mo", "Nb", "Ta", "Na", "K", "Li", "Ba"],
        "properties": {
            "conductivity": "metallic conductor",
            "magnetism": "ferromagnetic (Fe, Cr) to paramagnetic (V, Mo, W) to nonmagnetic (Na, K)",
            "hardness": "hard (W, Cr) to soft (Na, K)",
            "brittleness": "ductile (most BCC metals) — the bridge geometry allows slip",
            "optical": "metallic reflection",
            "superconductivity": "Nb (Tc=9.25K), V (5.4K), Ta (4.5K)",
        },
        "geometric_note": "8 vertices, twist between top/bottom squares. The BRIDGE between {2,3} and {3,5}. Ductile because the antiprism twist allows geometric rearrangement under stress."
    },

    # CN=12 FCC family (cuboctahedron)
    "cuboctahedron": {
        "elements": ["Cu", "Ag", "Au", "Al", "Ni", "Pt", "Pd", "Ir", "Rh", "Pb"],
        "properties": {
            "conductivity": "excellent conductor (Cu, Ag, Au, Al)",
            "magnetism": "diamagnetic (Cu, Ag, Au, Al) to ferromagnetic (Ni) to paramagnetic (Pt, Pd)",
            "hardness": "soft (Au, Ag, Cu, Al, Pb) to moderate (Ni, Pt)",
            "brittleness": "highly ductile — most ductile metals are FCC",
            "optical": "metallic reflection, Au/Cu colored",
        },
        "geometric_note": "12 vertices, sphericity=1.0. Maximum coordination = maximum slip systems = maximum ductility. Where {2,3} and {3,5} converge."
    },

    # CN=12 HCP family (also cuboctahedron-like but hexagonal stacking)
    "hexagonal_prism": {
        "elements": ["Mg", "Ti", "Zr", "Co", "Zn", "Cd", "Os", "Ru", "Re", "Hf"],
        "properties": {
            "conductivity": "metallic conductor",
            "magnetism": "paramagnetic (Ti, Zr) to ferromagnetic (Co) to diamagnetic (Zn)",
            "hardness": "moderate to hard (Ti, Zr, Os, Re)",
            "brittleness": "less ductile than FCC — fewer slip systems (hexagonal restriction)",
            "optical": "metallic reflection",
        },
        "geometric_note": "12 nearest neighbors but hexagonal stacking restricts slip to basal plane. FEWER slip systems than FCC despite same CN."
    },

    # CN=12 Icosahedral family
    "icosahedron": {
        "elements": ["B (boron)", "Al-Mn quasicrystals", "B4C", "B12 clusters"],
        "properties": {
            "conductivity": "semiconductor to insulator",
            "magnetism": "diamagnetic",
            "hardness": "extremely hard (B4C = third hardest material)",
            "brittleness": "very brittle",
            "optical": "varies",
        },
        "geometric_note": "12 vertices, {5}-fold symmetry. Cannot tile space periodically = no slip planes = extreme hardness + brittleness. The {5} frustration LOCKS the structure."
    },

    # Stellated octahedron (4Fe-4S cubane)
    "stellated_octahedron": {
        "elements": ["[4Fe-4S] clusters in ferredoxins, aconitase, nitrogenase"],
        "properties": {
            "conductivity": "electron transfer (biological redox)",
            "magnetism": "antiferromagnetic coupling between Fe atoms",
            "hardness": "N/A (molecular cluster)",
            "brittleness": "N/A",
            "optical": "dark brown/black (broad absorption)",
        },
        "geometric_note": "Two interpenetrating tetrahedra. Each tetrahedron is {2,3} organized. The interpenetration creates REDOX channels between the two sub-lattices."
    },

    # Bicone family
    "bicone": {
        "elements": ["UO2^2+ uranyl complexes"],
        "properties": {
            "conductivity": "varies",
            "magnetism": "paramagnetic (U)",
            "hardness": "N/A (molecular geometry)",
            "brittleness": "N/A",
            "optical": "fluorescent (uranyl green)",
            "radioactivity": "alpha emitter (U)",
        },
        "geometric_note": "Two cones apex-to-apex. Axial symmetry with equatorial ring. The f|t reading shape — depth (axial) and spread (equatorial) simultaneously."
    },

    # Torus_7 family (GroEL/proteasome)
    "torus_7": {
        "elements": ["N/A — biological machines only"],
        "properties": {
            "conductivity": "N/A",
            "magnetism": "N/A",
            "hardness": "N/A",
            "brittleness": "N/A",
            "function": "rotational machine — protein folding (GroEL), protein degradation (proteasome)",
        },
        "geometric_note": "7-fold ring. Non-crystallographic = cannot tile = creates functional CAVITY. Requires energy (ATP) to maintain. The {7} overtone geometry."
    },

    # C60 fullerene
    "fullerene_c60": {
        "elements": ["C60 buckminsterfullerene", "K3C60 (Tc=18K)", "Cs3C60 (Tc=38K)"],
        "properties": {
            "conductivity": "semiconductor (pure) to superconductor (doped)",
            "magnetism": "diamagnetic (pure) to superconducting (doped)",
            "hardness": "soft (molecular solid)",
            "brittleness": "molecular crystal, cleaves",
            "optical": "UV-Vis absorption, radical scavenger",
            "superconductivity": "K3C60 Tc=18K, Cs3C60 Tc=38K — HIGHEST molecular SC",
        },
        "geometric_note": "Truncated icosahedron. 12 pentagons + 20 hexagons. {5}-fold symmetry creates electron trapping. Doping fills the {5} resonant states → SC."
    },

    # 4D polytopes
    "24cell": {
        "elements": ["N/A — 4D geometry, no direct 3D material"],
        "properties": {
            "conductivity": "theoretical — 4D conductivity",
            "magnetism": "theoretical — 4D magnetic coupling",
        },
        "geometric_note": "UNIQUE TO 4D. Self-dual. 24 vertices, 96 edges. Root system D4. The matter/antimatter fork. No 3D analog exists."
    },
}


def build_family_tree():
    """Build the hierarchical family tree of geometric shapes."""

    tree = {
        "name": "All Geometry",
        "children": [
            {
                "name": "1D — Linear",
                "dimension": "1D",
                "children": [
                    {"name": "Linear (N=2)", "topology": "linear", "N": 2,
                     "descendants": ["triangle", "square_planar"]}
                ]
            },
            {
                "name": "2D — {2,3} Regime",
                "dimension": "2D",
                "children": [
                    {
                        "name": "Triangle Family (N=3)",
                        "topology": "triangle", "N": 3,
                        "children": [
                            {
                                "name": "Tetrahedron (N=4)",
                                "topology": "tetrahedron", "N": 4,
                                "properties": PROPERTIES_BY_GEOMETRY.get("tetrahedron"),
                                "children": [
                                    {"name": "Trigonal Bipyramid (N=5)", "topology": "trigonal_bipyramid", "N": 5},
                                    {"name": "Square Pyramid (N=5)", "topology": "square_pyramid", "N": 5},
                                ]
                            },
                            {
                                "name": "Square Planar (N=4)",
                                "topology": "square_planar", "N": 4,
                            },
                        ]
                    },
                    {
                        "name": "Octahedron Family (N=6)",
                        "topology": "octahedron", "N": 6,
                        "properties": PROPERTIES_BY_GEOMETRY.get("octahedron"),
                        "children": [
                            {"name": "Trigonal Prism (N=6)", "topology": "trigonal_prism", "N": 6,
                             "properties": PROPERTIES_BY_GEOMETRY.get("trigonal_prism")},
                            {
                                "name": "Capped Octahedron (N=7)",
                                "topology": "capped_octahedron", "N": 7,
                            },
                        ]
                    },
                    {
                        "name": "Dipyramid Progression (N=3→12)",
                        "children": [
                            {"name": f"{n}-Dipyramid (N={n+2})", "topology": f"dipyramid_{n}fold", "N": n+2}
                            for n in range(3, 13)
                        ]
                    },
                    {
                        "name": "Prism Progression (N=3→12)",
                        "children": [
                            {"name": f"{n}-Prism (N={2*n})", "topology": f"prism_{n}fold", "N": 2*n}
                            for n in range(3, 13)
                        ]
                    },
                ]
            },
            {
                "name": "2D→3D Boundary — {7} Overtone",
                "dimension": "2D→3D",
                "children": [
                    {
                        "name": "Pentagonal Bipyramid (N=7)",
                        "topology": "pentagonal_bipyramid", "N": 7,
                        "note": "{5} first appears as overtone through {7}",
                    },
                    {
                        "name": "Cube / Square Antiprism (N=8) — THE BRIDGE",
                        "topology": "cube_antiprism", "N": 8,
                        "properties": PROPERTIES_BY_GEOMETRY.get("cube_antiprism"),
                        "children": [
                            {"name": "Cube (twist=0°)", "topology": "cube", "N": 8},
                            {"name": "Square Antiprism (twist=45°)", "topology": "square_antiprism", "N": 8},
                            {"name": "Hexagonal Bipyramid (N=8)", "topology": "hexagonal_bipyramid", "N": 8},
                        ]
                    },
                    {
                        "name": "Stellated Octahedron (N=8)",
                        "topology": "stellated_octahedron", "N": 8,
                        "properties": PROPERTIES_BY_GEOMETRY.get("stellated_octahedron"),
                        "note": "Two interpenetrating tetrahedra. [4Fe-4S] cubane cluster.",
                    },
                    {
                        "name": "Antiprism Progression (N=3→12)",
                        "children": [
                            {"name": f"{n}-Antiprism (N={2*n})", "topology": f"antiprism_{n}fold", "N": 2*n}
                            for n in range(3, 13)
                        ]
                    },
                ]
            },
            {
                "name": "3D — {3,5} Regime",
                "dimension": "3D",
                "children": [
                    {
                        "name": "Pentagonal Antiprism (N=10)",
                        "topology": "pentagonal_antiprism", "N": 10,
                        "note": "First full {5} closed structure",
                    },
                    {
                        "name": "Tricapped Trigonal Prism (N=9)",
                        "topology": "tricapped_trigonal_prism", "N": 9,
                        "note": "{9}=3² overtone. 3D recursion.",
                    },
                    {
                        "name": "Icosahedron Family (N=12)",
                        "topology": "icosahedron", "N": 12,
                        "properties": PROPERTIES_BY_GEOMETRY.get("icosahedron"),
                        "note": "Full {5} expression. 3D kissing number.",
                    },
                    {
                        "name": "Cuboctahedron Family (N=12)",
                        "topology": "cuboctahedron", "N": 12,
                        "properties": PROPERTIES_BY_GEOMETRY.get("cuboctahedron"),
                        "note": "FCC/HCP geometry. Where {2,3} and {3,5} converge.",
                        "children": [
                            {"name": "Cuboctahedron→Icosahedron morph",
                             "topology": "cuboctahedron_ico", "N": 12,
                             "note": "Continuous Mackay distortion between the two N=12 forms"}
                        ]
                    },
                    {
                        "name": "Helical Family",
                        "children": [
                            {"name": f"Helix N={n}", "topology": f"helix_{n}", "N": n}
                            for n in [6, 8, 10, 12, 18]
                        ]
                    },
                    {
                        "name": "Toroidal Family",
                        "children": [
                            {"name": f"Torus N={n}", "topology": f"torus_{n}", "N": n,
                             "properties": PROPERTIES_BY_GEOMETRY.get(f"torus_{n}")}
                            for n in [7, 8, 10, 12, 14]
                        ]
                    },
                    {
                        "name": "Dodecahedron (N=20)",
                        "topology": "dodecahedron", "N": 20,
                        "note": "{5}-dominated. Dual of icosahedron.",
                    },
                    {
                        "name": "C60 Fullerene (N=60)",
                        "topology": "fullerene_c60", "N": 60,
                        "properties": PROPERTIES_BY_GEOMETRY.get("fullerene_c60"),
                        "note": "Truncated icosahedron. {5}-resonant electron trap.",
                    },
                    {
                        "name": "Archimedean Solids",
                        "children": [
                            {"name": "Truncated Tetrahedron (N=12)", "topology": "truncated_tetrahedron", "N": 12},
                            {"name": "Truncated Octahedron (N=24)", "topology": "truncated_octahedron", "N": 24,
                             "note": "Space-filler. BCC Wigner-Seitz cell. Sodalite cage."},
                        ]
                    },
                ]
            },
            {
                "name": "3D→4D Boundary",
                "dimension": "3D→4D",
                "children": [
                    {
                        "name": "Heptagonal Prism (N=14)",
                        "topology": "heptagonal_prism", "N": 14,
                        "note": "{7} overtone at scale. 14={2}×{7}.",
                    },
                    {
                        "name": "Pentagrammic Star (N=10)",
                        "topology": "pentagrammic_star", "N": 10,
                        "note": "Star geometry. Quasicrystal motif.",
                    },
                ]
            },
            {
                "name": "f|t Fundamental",
                "dimension": "fundamental",
                "children": [
                    {
                        "name": "Bicone Family",
                        "topology": "bicone", "N": 10,
                        "properties": PROPERTIES_BY_GEOMETRY.get("bicone"),
                        "note": "The cipher's reading shape. f(down) + |t(up).",
                        "children": [
                            {"name": "Symmetric Bicone", "topology": "bicone", "N": 10},
                            {"name": "Asymmetric Bicone", "topology": "bicone_asymmetric", "N": 10},
                        ]
                    },
                ]
            },
            {
                "name": "4D — Regular Polytopes",
                "dimension": "4D",
                "children": [
                    {"name": "5-cell (N=5)", "topology": "5cell", "N": 5,
                     "note": "4D tetrahedron. Simplest 4D structure."},
                    {"name": "Tesseract (N=16)", "topology": "tesseract", "N": 16,
                     "note": "4D cube. Hypercubic lattice."},
                    {"name": "16-cell (N=8)", "topology": "16cell", "N": 8,
                     "note": "4D octahedron. Dual of tesseract."},
                    {"name": "24-cell (N=24)", "topology": "24cell", "N": 24,
                     "properties": PROPERTIES_BY_GEOMETRY.get("24cell"),
                     "note": "UNIQUE TO 4D. Self-dual. Matter/antimatter fork."},
                    {"name": "120-cell (N=600)", "topology": "120cell", "N": 120,
                     "note": "4D dodecahedron. {5}-dominated."},
                    {"name": "600-cell (N=120)", "topology": "600cell", "N": 120,
                     "note": "4D icosahedron. 4D kissing number."},
                ]
            },
        ]
    }

    return tree


def load_pulsed_concentrations():
    """Load concentration data from pulsed FDTD results."""
    import glob
    concentrations = {}
    for fpath in glob.glob(os.path.join(PULSED_DIR, "pulse_*.json")):
        with open(fpath) as f:
            data = json.load(f)
        if data.get("status") == "ok":
            topo = data.get("topology", "unknown")
            conc = data.get("stats", {}).get("concentration", 0)
            if topo not in concentrations or conc > concentrations[topo]:
                concentrations[topo] = conc
    return concentrations


def load_mismatch_concentrations():
    """Load concentration data from mismatch FDTD results."""
    import glob
    concentrations = {}
    for fpath in glob.glob(os.path.join(MISMATCH_DIR, "mismatch_*.json")):
        with open(fpath) as f:
            data = json.load(f)
        if data.get("status") == "ok":
            topo = data.get("topology", "unknown")
            mismatch = data.get("mismatch", "unknown")
            conc = data.get("stats", {}).get("concentration", 0)
            key = f"{topo}__{mismatch}"
            if key not in concentrations or conc > concentrations[key]:
                concentrations[key] = conc
    return concentrations


def annotate_tree(node, pulsed_conc, mismatch_conc):
    """Add concentration data to each tree node."""
    topo = node.get("topology")
    if topo:
        node["pulsed_concentration"] = round(pulsed_conc.get(topo, 0), 1)
        # Find best mismatch for this topology
        best_mismatch = 0
        best_label = None
        for key, conc in mismatch_conc.items():
            if key.startswith(topo + "__"):
                if conc > best_mismatch:
                    best_mismatch = conc
                    best_label = key.split("__")[1]
        node["mismatch_concentration"] = round(best_mismatch, 1)
        node["mismatch_type"] = best_label

    for child in node.get("children", []):
        annotate_tree(child, pulsed_conc, mismatch_conc)


def print_tree(node, indent=0):
    """Print the family tree with data."""
    prefix = "  " * indent
    name = node.get("name", "?")
    topo = node.get("topology", "")
    pulse_c = node.get("pulsed_concentration", "")
    mismatch_c = node.get("mismatch_concentration", "")

    line = f"{prefix}{name}"
    if pulse_c:
        line += f"  [pulse: {pulse_c}x"
        if mismatch_c:
            line += f", mismatch: {mismatch_c}x"
        line += "]"

    props = node.get("properties")
    if props:
        line += " ***HAS PROPERTIES***"

    print(line)

    for child in node.get("children", []):
        print_tree(child, indent + 1)


def main():
    print("GEOMETRIC FAMILY TREE — Shape Lineage with Pulsed Concentration")
    print("=" * 90)

    tree = build_family_tree()

    # Load pulsed concentration data
    pulsed = load_pulsed_concentrations()
    mismatch = load_mismatch_concentrations()

    print(f"  Loaded {len(pulsed)} pulsed concentrations")
    print(f"  Loaded {len(mismatch)} mismatch concentrations")
    print()

    # Annotate tree with concentration data
    annotate_tree(tree, pulsed, mismatch)

    # Print
    print_tree(tree)

    # Save
    outpath = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/geometric_family_tree.json"
    with open(outpath, 'w') as f:
        json.dump(tree, f, indent=2)
    print(f"\n  Saved: {outpath}")

    # Property summary
    print("\n" + "=" * 90)
    print("PROPERTY MAP — What the geometry produces")
    print("=" * 90)
    for topo, props in PROPERTIES_BY_GEOMETRY.items():
        pulse_c = pulsed.get(topo, 0)
        print(f"\n  {topo.upper()} (pulse conc: {pulse_c:.0f}x)")
        print(f"    Elements: {props.get('elements', ['N/A'])}")
        for prop_name, prop_val in props.get("properties", {}).items():
            print(f"    {prop_name:20s}: {prop_val}")
        print(f"    Geometric note: {props.get('geometric_note', '')}")


if __name__ == "__main__":
    main()
