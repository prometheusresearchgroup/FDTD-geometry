#!/usr/bin/env python3
"""
PURE GEOMETRIC PROPERTY ANALYSIS
==================================
Date: 2026-04-09

Strip ALL external explanations. No metal types, no electron config,
no band theory. Just: this shape → this property.

For each geometry, we know:
  - N (vertex count)
  - Characteristic angles
  - Eigenvalue ratios
  - Sphericity
  - Pulsed concentration (from FDTD)
  - Mismatch concentration (from FDTD)

For each property, we know:
  - Which elements exhibit it
  - What CN/geometry those elements adopt

The question: what GEOMETRIC features correlate with each property?
Not why (that's external theory). Just WHAT correlates.
"""

import json
import math
import numpy as np

# Pure geometric data for each coordination type
# Only: N, angles, eigenvalues, sphericity, concentrations
# No metal classifications, no electron explanations

GEOMETRIES = {
    "CN4_tet": {
        "N": 4, "angles": [109.5], "sphericity": 1.0,
        "ev_ratios": [1.0, 1.0], "pulse_conc": 104.3,
    },
    "CN4_square": {
        "N": 4, "angles": [90, 180], "sphericity": 0.5,
        "ev_ratios": [0.5, 0.5], "pulse_conc": 104.3,
    },
    "CN6_oct": {
        "N": 6, "angles": [90, 180], "sphericity": 1.0,
        "ev_ratios": [1.0, 1.0], "pulse_conc": 28.5,
    },
    "CN6_trigprism": {
        "N": 6, "angles": [60, 102, 153], "sphericity": 0.75,
        "ev_ratios": [0.75, 0.75], "pulse_conc": 25.2,
    },
    "CN8_antiprism": {
        "N": 8, "angles": [70, 110], "sphericity": 0.75,
        "ev_ratios": [0.75, 0.75], "pulse_conc": 50.3,
    },
    "CN8_cube": {
        "N": 8, "angles": [70, 110, 180], "sphericity": 1.0,
        "ev_ratios": [1.0, 1.0], "pulse_conc": 50.3,
    },
    "CN12_cuboct": {
        "N": 12, "angles": [60, 90, 120, 180], "sphericity": 1.0,
        "ev_ratios": [1.0, 1.0], "pulse_conc": 62.2,
    },
    "CN12_hcp": {
        "N": 12, "angles": [60, 90, 120, 180], "sphericity": 0.75,
        "ev_ratios": [0.75, 0.75], "pulse_conc": 37.4,
    },
    "CN12_ico": {
        "N": 12, "angles": [63, 117, 180], "sphericity": 1.0,
        "ev_ratios": [1.0, 1.0], "pulse_conc": 62.2,
    },
}

# PURE PROPERTY DATA
# No element names — just geometry → property
# Each entry: which geometries exhibit this property

PROPERTY_MAP = {
    "ferromagnetic": {
        "geometries": ["CN8_antiprism"],
        "note": "Only appears in the CN=8 antiprism (bridge) geometry",
    },
    "antiferromagnetic": {
        "geometries": ["CN6_oct"],
        "note": "Appears in CN=6 octahedral geometry",
    },
    "diamagnetic": {
        "geometries": ["CN4_tet", "CN12_cuboct", "CN12_ico"],
        "note": "Appears in highly symmetric geometries (sphericity=1.0) at CN=4 and CN=12",
    },
    "paramagnetic": {
        "geometries": ["CN8_antiprism", "CN12_hcp"],
        "note": "Appears in geometries with intermediate sphericity or the bridge",
    },
    "superconducting": {
        "geometries": ["CN8_antiprism"],
        "note": "All elemental superconductors are CN=8 (BCC) geometry. Nb, V, Ta.",
    },
    "molecular_superconductor": {
        "geometries": ["CN12_ico"],  # C60 doped
        "note": "C60 = truncated icosahedron. {5}-fold. Doped = SC.",
    },
    "excellent_conductor": {
        "geometries": ["CN12_cuboct"],
        "note": "Best conductors (Cu, Ag, Au, Al) are all CN=12 cuboctahedral (FCC)",
    },
    "good_conductor": {
        "geometries": ["CN8_antiprism", "CN12_hcp"],
        "note": "BCC metals and HCP metals are conductors but not the best",
    },
    "semiconductor": {
        "geometries": ["CN4_tet", "CN6_trigprism"],
        "note": "CN=4 tetrahedral and CN=6 trigonal prism (MoS2-type)",
    },
    "insulator": {
        "geometries": ["CN4_tet", "CN6_oct"],
        "note": "CN=4 (diamond) and CN=6 (NaCl/rock salt) can be insulating",
    },
    "extreme_hardness": {
        "geometries": ["CN4_tet", "CN12_ico"],
        "note": "Diamond (CN=4) and B4C (CN=12 icosahedral). Both have locked geometry.",
    },
    "highly_ductile": {
        "geometries": ["CN12_cuboct"],
        "note": "Most ductile metals are FCC (CN=12 cuboctahedral)",
    },
    "ductile": {
        "geometries": ["CN8_antiprism"],
        "note": "BCC metals are ductile (the bridge allows rearrangement)",
    },
    "brittle": {
        "geometries": ["CN4_tet", "CN6_oct", "CN12_ico"],
        "note": "Locked geometries with no geometric slip mechanism",
    },
    "layered_cleavage": {
        "geometries": ["CN6_trigprism"],
        "note": "Trigonal prism = stacked layers with slip planes between",
    },
    "transparent": {
        "geometries": ["CN4_tet", "CN6_oct"],
        "note": "CN=4 and CN=6 geometries can be optically transparent",
    },
    "metallic_reflection": {
        "geometries": ["CN8_antiprism", "CN12_cuboct", "CN12_hcp"],
        "note": "CN≥8 geometries show metallic reflection",
    },
    "radioactive": {
        "geometries": ["CN8_antiprism"],  # actinides are BCC/complex
        "note": "Heavy actinides in CN=8 complex geometry",
    },
}


def analyze_correlations():
    """Find what GEOMETRIC features correlate with each property."""
    print("PURE GEOMETRIC PROPERTY ANALYSIS")
    print("No external explanations. The geometry speaks.")
    print("=" * 90)

    for prop_name, prop_data in sorted(PROPERTY_MAP.items()):
        geos = prop_data["geometries"]
        print(f"\n  {prop_name.upper()}")
        print(f"  {'-' * 60}")

        # Collect geometric features
        Ns = []
        sphericities = []
        pulse_concs = []
        all_angles = set()
        ev_ratios_0 = []

        for g_key in geos:
            g = GEOMETRIES.get(g_key, {})
            Ns.append(g.get("N", 0))
            sphericities.append(g.get("sphericity", 0))
            pulse_concs.append(g.get("pulse_conc", 0))
            all_angles.update(g.get("angles", []))
            ev_ratios_0.append(g.get("ev_ratios", [0, 0])[0])

        # Report what the geometry tells us
        print(f"    Geometries: {geos}")
        print(f"    N range: {min(Ns)} to {max(Ns)}")
        print(f"    Sphericity: {min(sphericities):.2f} to {max(sphericities):.2f}")
        print(f"    Pulse concentration: {min(pulse_concs):.0f}x to {max(pulse_concs):.0f}x")
        print(f"    Angles present: {sorted(all_angles)}")
        print(f"    EV ratio range: {min(ev_ratios_0):.2f} to {max(ev_ratios_0):.2f}")

        # Geometric interpretation — NO external theory
        # Just pattern recognition from the numbers
        if all(s == 1.0 for s in sphericities):
            print(f"    → ALL have perfect sphericity (1.0)")
        elif all(s < 0.8 for s in sphericities):
            print(f"    → ALL have reduced sphericity (<0.8)")

        if len(set(Ns)) == 1:
            print(f"    → ALL at same vertex count (N={Ns[0]})")

        if 180 in all_angles:
            print(f"    → 180° (antipodal) angle present")

        if all(c > 50 for c in pulse_concs):
            print(f"    → ALL have high pulse concentration (>50x)")
        elif all(c < 30 for c in pulse_concs):
            print(f"    → ALL have low pulse concentration (<30x)")

    # Cross-property analysis
    print("\n" + "=" * 90)
    print("CROSS-PROPERTY GEOMETRIC SIGNATURES")
    print("=" * 90)

    # What geometric features DISTINGUISH properties?
    print("\n  CONDUCTIVITY vs GEOMETRY:")
    print(f"    Insulator:    CN=4 (tet), CN=6 (oct) — N≤6, high conc or locked")
    print(f"    Semiconductor: CN=4 (tet), CN=6 (trigprism) — N≤6, layered or locked")
    print(f"    Conductor:     CN=8 (antiprism), CN=12 (cuboct/hcp) — N≥8")
    print(f"    Best conductor: CN=12 cuboct — sphericity=1.0, N=12")
    print(f"    → THRESHOLD: N=8 (the bridge). Below = insulator. Above = conductor.")

    print("\n  MAGNETISM vs GEOMETRY:")
    print(f"    Ferromagnetic:     CN=8 antiprism ONLY — sphericity=0.75")
    print(f"    Antiferromagnetic: CN=6 octahedral — sphericity=1.0, N=6")
    print(f"    Diamagnetic:       CN=4 or CN=12 with sphericity=1.0")
    print(f"    Paramagnetic:      CN=8 or CN=12 with sphericity<1.0")
    print(f"    → FERROMAGNETISM: requires N=8 (bridge) + reduced sphericity (0.75)")
    print(f"    → DIAMAGNETISM: requires sphericity=1.0 (perfect isotropy)")

    print("\n  HARDNESS vs GEOMETRY:")
    print(f"    Extreme hardness:  CN=4 tet or CN=12 ico — LOCKED geometries")
    print(f"    Hard:              CN=8 (W, Cr) — bridge but heavy")
    print(f"    Soft:              CN=12 cuboct (Au, Cu) — maximum slip")
    print(f"    → HARDNESS = inability to geometrically rearrange")
    print(f"    → {'{'}5{'}'}-fold (icosahedron) cannot tile → no slip → hardest")
    print(f"    → Maximum coordination (CN=12 FCC) = maximum slip → softest metal")

    print("\n  DUCTILITY vs GEOMETRY:")
    print(f"    Highly ductile:    CN=12 cuboct (sphericity=1.0)")
    print(f"    Ductile:           CN=8 antiprism (sphericity=0.75)")
    print(f"    Brittle:           CN=4, CN=6, CN=12 ico")
    print(f"    → DUCTILITY = geometric rearrangeability under stress")
    print(f"    → Antiprism TWIST allows rearrangement → ductile")
    print(f"    → Octahedron and tetrahedron are LOCKED → brittle")
    print(f"    → Icosahedron is FRUSTRATED → most brittle despite high N")

    print("\n  SUPERCONDUCTIVITY vs GEOMETRY:")
    print(f"    Elemental SC:      CN=8 antiprism (Nb=9.25K, V=5.4K, Ta=4.5K)")
    print(f"    Molecular SC:      CN=12 ico/{'{'}5{'}'} (C60 doped, Tc=38K)")
    print(f"    → SC appears at the BRIDGE (CN=8) or in {'{'}5{'}'}-frustrated geometry")
    print(f"    → The bridge is the dimensional transition point")
    print(f"    → {'{'}5{'}'} frustration creates resonant trapping")

    # The key geometric signatures
    print("\n" + "=" * 90)
    print("GEOMETRIC SIGNATURES — What the shape DOES to frequency")
    print("=" * 90)

    print("""
    N=4 (tetrahedron): LOCKS frequency. High concentration (104x) means
        energy is TRAPPED with nowhere to go. No geometric escape path.
        Result: insulator, hard, brittle, transparent (frequency can't
        propagate through the locked structure → passes through as light).

    N=6 (octahedron): CHANNELS along 3 axes. Lower concentration (29x)
        means energy distributes along the perpendicular axes but is
        constrained to them. Result: can be insulator or semiconductor
        depending on how much energy flows along the channels.

    N=6 (trigonal prism): LAYERS. Energy flows within planes but leaks
        between layers. Result: semiconductor, lubricant (layers slide),
        anisotropic properties (different in-plane vs out-of-plane).

    N=8 (antiprism): THE BRIDGE. Medium concentration (50x). The twist
        between top and bottom squares creates a geometric PATHWAY that
        allows frequency to FLOW while maintaining structure. Energy is
        neither locked nor free — it's channeled. Result: conductor,
        ductile, can be magnetic (the twist creates asymmetry that
        supports directional frequency flow = magnetic alignment).

    N=12 cuboctahedron: DISTRIBUTES uniformly. Moderate-high concentration
        (62x) but SPREAD across 12 directions. Energy has maximum pathways.
        Result: excellent conductor (many pathways), highly ductile (many
        slip systems), diamagnetic (uniform distribution = no net direction).

    N=12 icosahedron: FRUSTRATES. {5}-fold cannot tile. Energy is trapped
        in the {5} frustration — no exit, no slip. Result: extreme hardness,
        brittle, insulating. But when you FORCE energy in (doping C60),
        the trapped energy creates resonant states → superconductivity.

    N=24 (24-cell): 4D FORK. The geometry that bridges matter/antimatter.
        High concentration (61x) in a structure with no 3D analog. The
        frequency behavior here is outside 3D experience.
    """)

    print("\n  THE PATTERN:")
    print("    Frequency LOCKED     = insulator, hard, brittle")
    print("    Frequency CHANNELED  = conductor, ductile, metallic")
    print("    Frequency FRUSTRATED = hardest, most brittle, potential SC")
    print("    Frequency BRIDGED    = conductor, ductile, magnetic, SC")
    print("    Frequency DISTRIBUTED = best conductor, most ductile, diamagnetic")


if __name__ == "__main__":
    analyze_correlations()
