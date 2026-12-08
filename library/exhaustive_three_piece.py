#!/usr/bin/env python3
"""
EXHAUSTIVE THREE-PIECE GEOMETRIC CIRCUITS
==========================================
Date: 2026-04-10

Every combination of three shapes that fit together via face-sharing.
For each: the component specs (from FDTD), the junction types,
and the predicted signal flow.

This is combinatorial: for N shape types with compatible faces,
enumerate all A→B→C chains where A-B share a face and B-C share a face.
"""

import json
import itertools

# Component specs from FDTD pulsed measurements
COMPONENTS = {
    "tet": {
        "name": "Tetrahedron", "N": 4,
        "faces": ["tri", "tri", "tri", "tri"],
        "conc": 104.3, "axis_diag": 1.70, "aniso": 0.000,
        "wall": 0.008, "center": 0.908,
        "mode": "TRAP",
    },
    "oct": {
        "name": "Octahedron", "N": 6,
        "faces": ["tri"] * 8,
        "conc": 28.5, "axis_diag": 2.93, "aniso": 0.000,
        "wall": 0.006, "center": 0.399,
        "mode": "CHANNEL",
    },
    "trigprism": {
        "name": "Trigonal Prism", "N": 6,
        "faces": ["tri", "tri", "sq", "sq", "sq"],
        "conc": 17.1, "axis_diag": 2.02, "aniso": 0.071,
        "wall": 0.000, "center": 0.342,
        "mode": "LAYER",
    },
    "antiprism": {
        "name": "Square Antiprism", "N": 8,
        "faces": ["tri"] * 8 + ["sq", "sq"],
        "conc": 27.3, "axis_diag": 2.07, "aniso": 0.383,
        "wall": 0.003, "center": 0.471,
        "mode": "BRIDGE (twisted)",
    },
    "cube": {
        "name": "Cube", "N": 8,
        "faces": ["sq"] * 6,
        "conc": 50.3, "axis_diag": 2.07, "aniso": 0.000,
        "wall": 0.000, "center": 0.865,
        "mode": "DISTRIBUTE (cubic)",
    },
    "pentbipyr": {
        "name": "Pentagonal Bipyramid", "N": 7,
        "faces": ["tri"] * 10,
        "conc": 45.3, "axis_diag": 2.09, "aniso": 0.355,
        "wall": 0.003, "center": 0.414,
        "mode": "OVERTONE ({5} enters)",
    },
    "cuboct": {
        "name": "Cuboctahedron", "N": 12,
        "faces": ["tri"] * 8 + ["sq"] * 6,
        "conc": 41.0, "axis_diag": 1.41, "aniso": 0.000,
        "wall": 0.000, "center": 0.425,
        "mode": "DISTRIBUTE (uniform)",
    },
    "ico": {
        "name": "Icosahedron", "N": 12,
        "faces": ["tri"] * 20,
        "conc": 62.2, "axis_diag": 1.41, "aniso": 0.000,
        "wall": 0.000, "center": 0.813,
        "mode": "FRUSTRATE ({5}-fold)",
    },
    "stella": {
        "name": "Stellated Octahedron", "N": 8,
        "faces": ["tri"] * 24,
        "conc": 30.4, "axis_diag": 2.29, "aniso": 0.000,
        "wall": 0.000, "center": 0.432,
        "mode": "INTERNAL CHANNEL (interpenetrating)",
    },
    "bicone": {
        "name": "Bicone", "N": 10,
        "faces": ["tri"] * 16,  # tri faces from the pyramids
        "conc": 47.3, "axis_diag": 3.05, "aniso": 1.335,
        "wall": 0.012, "center": 0.419,
        "mode": "AXIAL FOCUS (f|t split)",
    },
    "hexprism": {
        "name": "Hexagonal Prism", "N": 12,
        "faces": ["hex", "hex", "sq", "sq", "sq", "sq", "sq", "sq"],
        "conc": 37.4, "axis_diag": 1.56, "aniso": 0.000,
        "wall": 0.000, "center": 0.876,
        "mode": "DISTRIBUTE (hexagonal)",
    },
    "dodec": {
        "name": "Dodecahedron", "N": 20,
        "faces": ["pent"] * 12,
        "conc": 62.2, "axis_diag": 1.41, "aniso": 0.000,
        "wall": 0.000, "center": 0.813,
        "mode": "FRUSTRATE ({5}-dominant)",
    },
    "truncoct": {
        "name": "Truncated Octahedron", "N": 24,
        "faces": ["sq"] * 6 + ["hex"] * 8,
        "conc": 59.6, "axis_diag": 1.56, "aniso": 0.000,
        "wall": 0.007, "center": 0.755,
        "mode": "DISTRIBUTE (space-filler)",
    },
}


def get_shared_faces(comp_a, comp_b):
    """Find face types that both components share."""
    faces_a = set(comp_a["faces"])
    faces_b = set(comp_b["faces"])
    return faces_a & faces_b


def describe_junction(comp_a, comp_b, face_type):
    """Describe what happens at a junction based on measured specs."""
    mode_a = comp_a["mode"]
    mode_b = comp_b["mode"]
    wall_a = comp_a["wall"]
    wall_b = comp_b["wall"]
    center_a = comp_a["center"]
    center_b = comp_b["center"]

    # Transfer potential: limited by whichever side has less wall energy
    transfer = min(wall_a, wall_b)

    # Directionality: determined by axis/diagonal difference
    ad_diff = comp_a["axis_diag"] - comp_b["axis_diag"]

    # Anisotropy change
    aniso_change = comp_b["aniso"] - comp_a["aniso"]

    desc_parts = []

    # What enters B from A
    if center_a > 0.8:
        desc_parts.append(f"{comp_a['name']} holds most energy at center ({center_a:.0%}), little reaches junction")
    elif center_a > 0.5:
        desc_parts.append(f"{comp_a['name']} holds moderately ({center_a:.0%} center), some reaches junction")
    else:
        desc_parts.append(f"{comp_a['name']} spreads broadly ({center_a:.0%} center), more available at junction")

    # What B does with what it receives
    if comp_b["center"] > 0.8:
        desc_parts.append(f"→ {comp_b['name']} TRAPS what it receives ({center_b:.0%} center retention)")
    elif comp_b["axis_diag"] > 2.5:
        desc_parts.append(f"→ {comp_b['name']} CHANNELS along axes (axis preference {comp_b['axis_diag']:.1f}x)")
    elif comp_b["axis_diag"] < 1.5:
        desc_parts.append(f"→ {comp_b['name']} DISTRIBUTES uniformly (axis preference {comp_b['axis_diag']:.1f}x)")
    else:
        desc_parts.append(f"→ {comp_b['name']} moderately directs (axis preference {comp_b['axis_diag']:.1f}x)")

    # Anisotropy transition
    if abs(aniso_change) > 0.1:
        if aniso_change > 0:
            desc_parts.append(f"Anisotropy INCREASES ({comp_a['aniso']:.3f}→{comp_b['aniso']:.3f}): directional preference gained")
        else:
            desc_parts.append(f"Anisotropy DECREASES ({comp_a['aniso']:.3f}→{comp_b['aniso']:.3f}): directional preference lost")

    return "; ".join(desc_parts)


def main():
    comp_keys = list(COMPONENTS.keys())

    print("EXHAUSTIVE THREE-PIECE GEOMETRIC CIRCUITS")
    print("=" * 100)
    print(f"  Components: {len(comp_keys)}")
    print(f"  Checking all A→B→C chains where A-B and B-C share face types")
    print("=" * 100)

    circuits = []

    for a_key, b_key, c_key in itertools.product(comp_keys, repeat=3):
        comp_a = COMPONENTS[a_key]
        comp_b = COMPONENTS[b_key]
        comp_c = COMPONENTS[c_key]

        # Check A-B face compatibility
        shared_ab = get_shared_faces(comp_a, comp_b)
        if not shared_ab:
            continue

        # Check B-C face compatibility
        shared_bc = get_shared_faces(comp_b, comp_c)
        if not shared_bc:
            continue

        # This chain fits geometrically
        circuit = {
            "chain": f"{a_key}→{b_key}→{c_key}",
            "names": f"{comp_a['name']}→{comp_b['name']}→{comp_c['name']}",
            "modes": f"{comp_a['mode']}→{comp_b['mode']}→{comp_c['mode']}",
            "face_ab": sorted(shared_ab),
            "face_bc": sorted(shared_bc),
            "conc_chain": f"{comp_a['conc']:.0f}→{comp_b['conc']:.0f}→{comp_c['conc']:.0f}",
            "aniso_chain": f"{comp_a['aniso']:.3f}→{comp_b['aniso']:.3f}→{comp_c['aniso']:.3f}",
            "center_chain": f"{comp_a['center']:.3f}→{comp_b['center']:.3f}→{comp_c['center']:.3f}",
        }
        circuits.append(circuit)

    print(f"\n  TOTAL valid three-piece chains: {len(circuits)}")

    # Group by the MIDDLE piece (the processor)
    by_middle = {}
    for c in circuits:
        mid = c["chain"].split("→")[1]
        if mid not in by_middle:
            by_middle[mid] = []
        by_middle[mid].append(c)

    print(f"\n  Grouped by middle piece (the processor):")
    for mid, chains in sorted(by_middle.items(), key=lambda x: -len(x[1])):
        comp = COMPONENTS[mid]
        print(f"\n  {'='*80}")
        print(f"  MIDDLE = {comp['name']} (mode: {comp['mode']})")
        print(f"  {len(chains)} possible circuits with this processor")
        print(f"  Specs: conc={comp['conc']:.0f}x  axis/diag={comp['axis_diag']:.2f}  "
              f"aniso={comp['aniso']:.3f}  center={comp['center']:.3f}")
        print(f"  {'-'*80}")

        # Categorize by circuit behavior
        # What does the middle piece DO to the signal?

        # Find unique input→output mode transitions
        transitions = {}
        for chain in chains:
            parts = chain["chain"].split("→")
            in_mode = COMPONENTS[parts[0]]["mode"]
            out_mode = COMPONENTS[parts[2]]["mode"]
            trans_key = f"{in_mode} → [{comp['mode']}] → {out_mode}"
            if trans_key not in transitions:
                transitions[trans_key] = []
            transitions[trans_key].append(chain)

        for trans, examples in sorted(transitions.items()):
            print(f"\n    {trans}")
            # Show first example
            ex = examples[0]
            print(f"      Example: {ex['names']}")
            print(f"      Faces: {ex['face_ab']} | {ex['face_bc']}")
            print(f"      Concentration: {ex['conc_chain']}")
            print(f"      Anisotropy: {ex['aniso_chain']}")
            print(f"      Center retention: {ex['center_chain']}")
            if len(examples) > 1:
                print(f"      ({len(examples)} variants of this transition)")

    # Summary statistics
    print(f"\n\n  {'='*80}")
    print(f"  SUMMARY")
    print(f"  {'='*80}")
    print(f"  Total valid chains: {len(circuits)}")
    print(f"  Unique middle-piece processors: {len(by_middle)}")

    # Count unique transition types
    all_trans = set()
    for c in circuits:
        parts = c["chain"].split("→")
        t = f"{COMPONENTS[parts[0]]['mode']}|{COMPONENTS[parts[1]]['mode']}|{COMPONENTS[parts[2]]['mode']}"
        all_trans.add(t)
    print(f"  Unique mode transitions: {len(all_trans)}")

    # Which middle piece connects to the most different inputs/outputs?
    for mid, chains in sorted(by_middle.items(), key=lambda x: -len(x[1])):
        inputs = set(c["chain"].split("→")[0] for c in chains)
        outputs = set(c["chain"].split("→")[2] for c in chains)
        comp = COMPONENTS[mid]
        print(f"    {comp['name']:25s}: {len(inputs):2d} inputs × {len(outputs):2d} outputs = {len(chains):4d} circuits")

    # Save full results
    outpath = "project_prometheus/time_ledger_theory/cipher_v12/code/exhaustive_three_piece_results.json"
    with open(outpath, 'w') as f:
        json.dump({
            "total_circuits": len(circuits),
            "by_middle": {k: len(v) for k, v in by_middle.items()},
            "circuits": circuits[:500],  # save first 500 to avoid huge file
        }, f, indent=2)
    print(f"\n  Saved: {outpath}")


if __name__ == "__main__":
    main()
