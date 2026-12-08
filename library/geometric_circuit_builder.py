#!/usr/bin/env python3
"""
GEOMETRIC CIRCUIT BUILDER — How shapes fit together
=====================================================
Date: 2026-04-09

Question 1: Does shape A fit geometrically to shape B?
  → They fit if they share a compatible face (triangle, square, pentagon, hexagon)

Question 2: What shape do I get when I combine A + B?
  → The combined topology has a name and its own frequency behavior

Question 3: What circuit does the combination create?
  → How does frequency flow through the connected shapes?

Start from lowest dimensional geometry and build up.
No C_potential, no internal topology. Just puzzle pieces.
"""

import json
import math
import numpy as np


# =========================================================================
# FACE CATALOG — What faces does each geometry expose?
# =========================================================================

FACES = {
    # Format: "topology": [list of face types]
    # Face types: "tri" (triangle), "sq" (square), "pent" (pentagon),
    #             "hex" (hexagon), "line" (edge), "point" (vertex)

    # 1D
    "linear": ["point", "point"],

    # 2D
    "triangle": ["tri"],  # one face (it IS a face)
    "square_planar": ["sq"],

    # 3D — which faces are exposed for connection?
    "tetrahedron": ["tri", "tri", "tri", "tri"],  # 4 triangular faces
    "trigonal_bipyramid": ["tri", "tri", "tri", "tri", "tri", "tri"],  # 6 tri faces
    "square_pyramid": ["sq", "tri", "tri", "tri", "tri"],  # 1 square base + 4 tri
    "octahedron": ["tri", "tri", "tri", "tri", "tri", "tri", "tri", "tri"],  # 8 tri faces
    "trigonal_prism": ["tri", "tri", "sq", "sq", "sq"],  # 2 tri caps + 3 sq sides
    "cube": ["sq", "sq", "sq", "sq", "sq", "sq"],  # 6 square faces
    "square_antiprism": ["tri", "tri", "tri", "tri", "tri", "tri", "tri", "tri", "sq", "sq"],
        # 8 tri sides + 2 sq caps (approximate — antiprism has all tri + 2 polygon)

    "pentagonal_bipyramid": ["tri", "tri", "tri", "tri", "tri",
                              "tri", "tri", "tri", "tri", "tri"],  # 10 tri faces

    "icosahedron": ["tri"] * 20,  # 20 triangular faces
    "cuboctahedron": ["tri", "tri", "tri", "tri", "tri", "tri", "tri", "tri",
                      "sq", "sq", "sq", "sq", "sq", "sq"],  # 8 tri + 6 sq

    "dodecahedron": ["pent"] * 12,  # 12 pentagonal faces

    # Prisms
    "trigonal_prism_generic": ["tri", "tri", "sq", "sq", "sq"],
    "square_prism": ["sq", "sq", "sq", "sq", "sq", "sq"],  # = cube
    "pentagonal_prism": ["pent", "pent", "sq", "sq", "sq", "sq", "sq"],
    "hexagonal_prism": ["hex", "hex", "sq", "sq", "sq", "sq", "sq", "sq"],
    "heptagonal_prism": ["hept", "hept", "sq", "sq", "sq", "sq", "sq", "sq", "sq"],

    # Special
    "truncated_tetrahedron": ["tri", "tri", "tri", "tri", "hex", "hex", "hex", "hex"],
    "truncated_octahedron": ["sq", "sq", "sq", "sq", "sq", "sq",
                             "hex", "hex", "hex", "hex", "hex", "hex", "hex", "hex"],
    "fullerene_c60": ["pent"] * 12 + ["hex"] * 20,  # 12 pent + 20 hex

    # Stellated
    "stellated_octahedron": ["tri"] * 24,  # two interlocked tetrahedra = 24 tri faces
}


# =========================================================================
# CONNECTION RULES — When do faces fit?
# =========================================================================

def faces_compatible(face_a, face_b):
    """Two faces connect if they're the same type."""
    return face_a == face_b


def find_connections(topo_a, topo_b):
    """Find all possible face connections between two topologies."""
    faces_a = FACES.get(topo_a, [])
    faces_b = FACES.get(topo_b, [])

    connections = []
    for i, fa in enumerate(faces_a):
        for j, fb in enumerate(faces_b):
            if faces_compatible(fa, fb):
                connections.append({
                    "face_type": fa,
                    "face_a_index": i,
                    "face_b_index": j,
                })

    return connections


# =========================================================================
# COMBINATION CATALOG — What do connected shapes become?
# =========================================================================

COMBINATIONS = {
    # (shape_a, shape_b, face_type) → resulting combined topology
    # These are KNOWN geometric identities

    ("tetrahedron", "tetrahedron", "tri"): {
        "result": "stellated_octahedron_or_triangular_bipyramid",
        "description": "Two tetrahedra joined at a face. If interpenetrating → stella octangula. If face-sharing → triangular bipyramid.",
        "circuit": "Two LOCKED units sharing a face. Frequency at the shared face can transfer between the two traps. This is a JUNCTION — two capacitors connected.",
    },

    ("tetrahedron", "octahedron", "tri"): {
        "result": "truncated_tetrahedron_fragment",
        "description": "Tet capping an oct face. Creates a composite with mixed symmetry.",
        "circuit": "LOCKED connected to CHANNELED. The tet traps frequency; the oct channels it along axes. At the junction, frequency either stays trapped (tet wins) or gets pulled into a channel (oct wins). This is a DIODE — frequency flows one direction preferentially.",
    },

    ("octahedron", "octahedron", "tri"): {
        "result": "edge_sharing_octahedra",
        "description": "Two octahedra sharing a triangular face. Common in perovskite and rock salt structures.",
        "circuit": "Two CHANNELED units connected. The channels can align or oppose. Aligned = continuous channel (conductor path). Opposed = antiferromagnetic coupling.",
    },

    ("cube", "cube", "sq"): {
        "result": "extended_cubic_lattice",
        "description": "Cubes sharing square faces = the simple cubic lattice.",
        "circuit": "The simplest periodic circuit. Each cube passes frequency to 6 neighbors through square faces. The square face is the interface. Frequency distributes along 3 perpendicular directions.",
    },

    ("cube", "octahedron", "sq"): {
        "result": "cuboctahedron_framework",
        "description": "Cube + octahedron sharing a square face. This is the NaCl/rock salt motif.",
        "circuit": "BRIDGE connected to CHANNEL. The cube provides the twist pathway; the oct provides the channel. Together they create a 3D network where frequency both flows (cube) and channels (oct). This is the basic conductor circuit.",
    },

    ("trigonal_prism", "trigonal_prism", "sq"): {
        "result": "layered_stack",
        "description": "Prisms stacking through square faces = the MoS2 layered structure.",
        "circuit": "LAYERED connected to LAYERED. The square face interface between layers is the weak link. Frequency flows freely within each prism (in-plane) but leaks across the square face junction. This IS the semiconductor/lubricant circuit.",
    },

    ("trigonal_prism", "trigonal_prism", "tri"): {
        "result": "hexagonal_channel",
        "description": "Prisms sharing triangular caps = hexagonal column.",
        "circuit": "Creates a 1D channel along the column axis. Frequency flows along the column but not perpendicular to it. This is a WIRE — directional transmission.",
    },

    ("tetrahedron", "tetrahedron", "tri"): {
        "result": "diamond_lattice_unit",
        "description": "Corner-sharing tetrahedra = diamond structure.",
        "circuit": "LOCKED connected to LOCKED through shared vertex (not face). Each tet traps frequency. The vertex connection allows MINIMAL transfer. This is the most resistive circuit — maximum insulation.",
    },

    ("icosahedron", "icosahedron", "tri"): {
        "result": "boron_icosahedra_chain",
        "description": "Icosahedra sharing triangular faces = boron structure.",
        "circuit": "FRUSTRATED connected to FRUSTRATED. The {5}-fold lock in each ico prevents easy transfer. Frequency resonates within each ico but barely passes to the next. Creates standing waves = extreme hardness.",
    },

    ("cuboctahedron", "octahedron", "tri"): {
        "result": "fcc_lattice_unit",
        "description": "Cuboctahedra and octahedra alternating = FCC lattice.",
        "circuit": "DISTRIBUTED + CHANNELED alternating. The cuboct distributes frequency uniformly; the oct channels it along axes. Together they create the best conductor circuit: uniform distribution + directional channels = frequency goes everywhere efficiently.",
    },

    ("cuboctahedron", "cuboctahedron", "sq"): {
        "result": "fcc_close_packed",
        "description": "Adjacent cuboctahedra sharing square faces in FCC.",
        "circuit": "DISTRIBUTED + DISTRIBUTED. Maximum pathway connectivity. Frequency transfers easily through the large square interface. This is the HIGHEST conductivity circuit.",
    },

    # Biological circuits
    ("torus_7", "torus_7", "stacked"): {
        "result": "groel_double_ring",
        "description": "Two 7-fold tori stacked = GroEL chaperonin.",
        "circuit": "STABILIZER × 2. The double ring creates a cavity between the rings where frequency is held from BOTH sides. This is a CONTAINMENT circuit — frequency enters the cavity and is held by the geometric trap from above and below. The protein folding cavity.",
    },

    # Pentagon-hexagon combinations
    ("pentagon", "hexagon", "edge"): {
        "result": "fullerene_motif",
        "description": "Pentagon surrounded by hexagons = the C60 building rule.",
        "circuit": "The pentagon CONCENTRATES (5-fold frustration). The hexagons DISTRIBUTE (6-fold, tiles plane). The combination creates a closed surface where concentration points (pentagons) are distributed uniformly by hexagons. This is the ELECTRON TRAP circuit.",
    },
}


# =========================================================================
# BUILD THE CIRCUIT MAP
# =========================================================================

def build_connection_matrix():
    """Build the full matrix of which shapes connect to which."""
    all_topos = list(FACES.keys())
    matrix = {}

    for a in all_topos:
        for b in all_topos:
            conns = find_connections(a, b)
            if conns:
                key = f"{a} ↔ {b}"
                face_types = list(set(c["face_type"] for c in conns))
                matrix[key] = {
                    "connections": len(conns),
                    "face_types": face_types,
                    "compatible": True,
                }

    return matrix


def main():
    print("GEOMETRIC CIRCUIT BUILDER")
    print("=" * 90)
    print("  Puzzle pieces: which shapes fit together?")
    print("  Combined shapes: what do they become?")
    print("  Circuit logic: how does frequency flow through the combination?")
    print("=" * 90)

    # Part 1: Connection compatibility
    print("\n  PART 1: FACE COMPATIBILITY MATRIX")
    print("  " + "-" * 70)

    face_types_per_topo = {}
    for topo, faces in sorted(FACES.items()):
        unique_faces = sorted(set(faces))
        face_types_per_topo[topo] = unique_faces
        print(f"    {topo:30s} faces: {unique_faces}")

    # Which face type connects the most shapes?
    print(f"\n  FACE TYPE CONNECTIVITY:")
    face_usage = {}
    for topo, faces in FACES.items():
        for f in set(faces):
            if f not in face_usage:
                face_usage[f] = []
            face_usage[f].append(topo)

    for face_type, topos in sorted(face_usage.items(), key=lambda x: -len(x[1])):
        print(f"    {face_type:10s}: connects {len(topos):2d} topologies → {', '.join(topos[:8])}")

    # Part 2: Known combinations and their circuits
    print(f"\n\n  PART 2: KNOWN COMBINATIONS — The Words")
    print("  " + "-" * 70)

    for combo_key, combo_data in COMBINATIONS.items():
        a, b, face = combo_key
        print(f"\n    {a} + {b} (via {face} face)")
        print(f"    Result: {combo_data['result']}")
        print(f"    Description: {combo_data['description']}")
        print(f"    CIRCUIT: {combo_data['circuit']}")

    # Part 3: The Alphabet
    print(f"\n\n  PART 3: THE ALPHABET")
    print("  " + "=" * 70)
    print("""
    The geometric alphabet has FIVE letters:

    T = TRIANGLE face (connects tet, oct, ico, prism caps, antiprisms)
        The MOST COMMON connector.
        Triangles are the universal joint of geometry.

    S = SQUARE face (connects cube, prism sides, cuboct)
        The PLANAR connector. Creates 90° junctions.
        Squares enable layering and cubic lattices.

    P = PENTAGON face (connects dodecahedron, C60)
        The FRUSTRATED connector. Cannot tile → creates closure.
        Pentagons force curvature. 12 pentagons close any surface.

    H = HEXAGON face (connects hex prisms, truncated solids, C60)
        The TILING connector. Tiles the plane perfectly.
        Hexagons spread frequency uniformly.

    E = EDGE/VERTEX (connects through shared edges or vertices)
        The MINIMAL connector. Least frequency transfer.
        Edge-sharing = semiconductor. Vertex-sharing = insulator.

    THE WORDS:

    TT = triangle-triangle: two shapes sharing a triangular face.
         Moderate frequency transfer. The workhorse connection.

    SS = square-square: two shapes sharing a square face.
         Strong frequency transfer. Planar, 90° geometry.
         Creates cubic lattices and layered structures.

    PP = pentagon-pentagon: two shapes sharing a pentagonal face.
         FRUSTRATED transfer. Creates curvature and closure.
         The {5}-fold connection that locks structures.

    HH = hexagon-hexagon: two shapes sharing a hexagonal face.
         MAXIMUM frequency transfer (largest shared area).
         Creates honeycombs and graphitic structures.

    TS = triangle-square interface: NOT directly compatible.
         Requires an ADAPTER geometry (cuboctahedron has both).
         The cuboct IS the T↔S adapter.

    PH = pentagon-hexagon interface: shared EDGES only.
         The C60 rule: pentagons and hexagons alternate via edges.
         This creates the electron trap.

    THE GRAMMAR:

    Conductor:     ...SS-SS-SS-SS... (continuous square-face chain)
    Insulator:     ...EE-EE-EE-EE... (vertex-sharing only, no face transfer)
    Semiconductor: ...TT-EE-TT-EE... (alternating face and vertex connections)
    Ferromagnet:   ...TT-TT-TT-TT... (all connections aligned in same twist)
    Superconductor: PP-PP-PP closed → resonant loop, no exit
    """)

    # Save
    output = {
        "faces": FACES,
        "combinations": {str(k): v for k, v in COMBINATIONS.items()},
        "face_usage": {k: v for k, v in face_usage.items()},
    }
    outpath = "project_prometheus/time_ledger_theory/cipher_v12/code/geometric_circuit_data.json"
    with open(outpath, 'w') as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Saved: {outpath}")


if __name__ == "__main__":
    main()
