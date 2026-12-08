#!/usr/bin/env python3
"""
FREQUENCY CIRCUIT ANALYSIS — How does frequency reach the walls?
=================================================================
Date: 2026-04-09

For each geometry, classify WHERE frequency concentrates:

  WALL:   energy at the boundary/edges → TRANSMITTER
          (can pass frequency to adjacent geometry)

  CENTER: energy focused at geometric center → STABILIZER
          (holds frequency, resists propagation)

  POINT:  energy at specific vertices/nodes → CONCENTRATOR
          (collects and passes frequency at discrete points)

  AXIS:   energy along specific axes → CHANNEL
          (directional frequency flow)

  UNIFORM: energy spread everywhere → CONDUCTOR
           (passes frequency in all directions equally)

Think of these as circuit components:
  Transmitter:   passes signal to the next component
  Stabilizer:    holds signal steady (capacitor-like)
  Concentrator:  focuses signal at junctions (node)
  Channel:       directional wire
  Conductor:     bus/ground plane
"""

import json
import numpy as np
import glob
import os

PULSED_DIR = "project_prometheus/time_ledger_theory/cipher_v12/fdtd_results_pulsed"


def analyze_energy_distribution(cross_sections):
    """Classify WHERE energy concentrates in a geometry.

    Returns a classification dict with:
      - wall_fraction: energy at edges (outer 20% of grid)
      - center_fraction: energy at center (inner 20%)
      - point_count: number of distinct hot spots
      - axis_strength: how much energy prefers axes vs uniform
      - anisotropy: how different the three views are
    """
    results = {}

    for plane, data in cross_sections.items():
        arr = np.array(data)
        if arr.size < 16:
            continue

        N = arr.shape[0]
        total_energy = np.sum(arr)
        if total_energy < 1e-15:
            continue

        # Define regions
        margin = max(1, N // 5)  # outer 20%
        center_margin = max(1, N // 5)  # inner 20%
        center_start = N // 2 - center_margin
        center_end = N // 2 + center_margin + 1

        # Wall energy (outer ring)
        wall_mask = np.zeros_like(arr, dtype=bool)
        wall_mask[:margin, :] = True
        wall_mask[-margin:, :] = True
        wall_mask[:, :margin] = True
        wall_mask[:, -margin:] = True
        wall_energy = np.sum(arr[wall_mask])

        # Center energy (inner square)
        center_energy = np.sum(arr[center_start:center_end, center_start:center_end])

        # Mid-ring energy (between center and wall)
        mid_mask = ~wall_mask.copy()
        mid_mask[center_start:center_end, center_start:center_end] = False
        mid_energy = np.sum(arr[mid_mask])

        # Point detection: find distinct hot spots
        threshold = np.max(arr) * 0.3
        hot_mask = arr > threshold
        hot_cells = np.sum(hot_mask)

        # Count connected hot regions (simple: count peaks)
        # A peak is a hot cell whose value is higher than all 4 neighbors
        peaks = 0
        for i in range(1, N-1):
            for j in range(1, N-1):
                if arr[i,j] > threshold:
                    if (arr[i,j] >= arr[i-1,j] and arr[i,j] >= arr[i+1,j] and
                        arr[i,j] >= arr[i,j-1] and arr[i,j] >= arr[i,j+1]):
                        peaks += 1

        # Axis energy (cross through center)
        row_axis = np.sum(arr[N//2-1:N//2+2, :])  # horizontal strip
        col_axis = np.sum(arr[:, N//2-1:N//2+2])  # vertical strip
        axis_energy = (row_axis + col_axis) / 2

        # Diagonal energy
        diag_energy = 0
        for i in range(N):
            diag_energy += arr[i, i] + arr[i, N-1-i]

        results[plane] = {
            "wall_fraction": round(float(wall_energy / total_energy), 4),
            "center_fraction": round(float(center_energy / total_energy), 4),
            "mid_fraction": round(float(mid_energy / total_energy), 4),
            "axis_fraction": round(float(axis_energy / total_energy), 4),
            "hot_cells": int(hot_cells),
            "peaks": peaks,
            "peak_fraction": round(hot_cells / arr.size, 4),
        }

    return results


def classify_circuit_role(dist):
    """Classify the geometry's circuit role from its energy distribution."""
    if not dist:
        return "unknown", {}

    # Average across all planes
    avg_wall = np.mean([d["wall_fraction"] for d in dist.values()])
    avg_center = np.mean([d["center_fraction"] for d in dist.values()])
    avg_mid = np.mean([d["mid_fraction"] for d in dist.values()])
    avg_axis = np.mean([d["axis_fraction"] for d in dist.values()])
    avg_peaks = np.mean([d["peaks"] for d in dist.values()])
    avg_hot_frac = np.mean([d["peak_fraction"] for d in dist.values()])

    # Check for view anisotropy
    wall_fracs = [d["wall_fraction"] for d in dist.values()]
    center_fracs = [d["center_fraction"] for d in dist.values()]
    view_anisotropy = max(wall_fracs) - min(wall_fracs) if len(wall_fracs) > 1 else 0

    metrics = {
        "avg_wall": round(avg_wall, 4),
        "avg_center": round(avg_center, 4),
        "avg_mid": round(avg_mid, 4),
        "avg_axis": round(avg_axis, 4),
        "avg_peaks": round(avg_peaks, 1),
        "avg_hot_frac": round(avg_hot_frac, 4),
        "view_anisotropy": round(view_anisotropy, 4),
    }

    # Classification logic
    # Wall-dominant: energy reaches edges → transmitter
    # Center-dominant: energy stays at center → stabilizer
    # Many peaks: energy at discrete points → concentrator
    # High axis fraction: energy along specific paths → channel
    # Low hot fraction + moderate everywhere: → conductor (uniform)

    if avg_wall > 0.50:
        role = "TRANSMITTER"
        reason = "Energy reaches walls (>50%) — can pass frequency to neighbors"
    elif avg_center > 0.60:
        role = "STABILIZER"
        reason = "Energy focused at center (>60%) — holds frequency, resists propagation"
    elif avg_peaks > 4:
        role = "CONCENTRATOR"
        reason = f"Multiple peaks ({avg_peaks:.0f}) — collects at discrete nodes"
    elif avg_axis > 0.35:
        role = "CHANNEL"
        reason = "Energy along axes (>35%) — directional frequency flow"
    elif avg_hot_frac < 0.01 and avg_center < 0.40:
        role = "CONDUCTOR"
        reason = "Energy distributed broadly — passes frequency in all directions"
    elif view_anisotropy > 0.05:
        role = "DIRECTIONAL"
        reason = f"Views differ ({view_anisotropy:.3f}) — geometry creates preferred direction"
    else:
        # Determine by strongest signal
        if avg_center > avg_wall:
            role = "STABILIZER"
            reason = "Center-dominant"
        else:
            role = "TRANSMITTER"
            reason = "Wall-reaching"

    return role, metrics


def main():
    print("FREQUENCY CIRCUIT ANALYSIS")
    print("=" * 90)
    print("  What is the ALPHABET? Each geometry = a circuit component.")
    print("  What are the WORDS? How components connect to form function.")
    print("=" * 90)

    # Load all pulsed results
    all_results = []
    for fpath in sorted(glob.glob(os.path.join(PULSED_DIR, "pulse_*.json"))):
        with open(fpath) as f:
            data = json.load(f)
        if data.get("status") != "ok":
            continue

        cross = data.get("cross_sections", {})
        dist = analyze_energy_distribution(cross)
        role, metrics = classify_circuit_role(dist)

        all_results.append({
            "name": data.get("name", "?"),
            "topology": data.get("topology", "?"),
            "N": data.get("N_verts", 0),
            "concentration": data.get("stats", {}).get("concentration", 0),
            "role": role,
            "metrics": metrics,
            "distribution": dist,
        })

    # Group by role
    roles = {}
    for r in all_results:
        role = r["role"]
        if role not in roles:
            roles[role] = []
        roles[role].append(r)

    print(f"\n  Analyzed: {len(all_results)} geometries")
    print(f"\n  THE ALPHABET — Circuit Component Roles:")
    print(f"  {'-' * 70}")

    for role_name in ["TRANSMITTER", "STABILIZER", "CONCENTRATOR", "CHANNEL",
                       "CONDUCTOR", "DIRECTIONAL"]:
        members = roles.get(role_name, [])
        if not members:
            continue

        # Get unique topologies
        unique_topos = {}
        for m in members:
            topo = m["topology"]
            if topo not in unique_topos or m["concentration"] > unique_topos[topo]["concentration"]:
                unique_topos[topo] = m

        print(f"\n  {role_name} ({len(unique_topos)} unique topologies)")
        print(f"  {'~' * 60}")

        for topo, m in sorted(unique_topos.items(), key=lambda x: -x[1]["concentration"]):
            met = m["metrics"]
            print(f"    {topo:30s} N={m['N']:3d}  conc={m['concentration']:6.1f}x  "
                  f"wall={met['avg_wall']:.3f} ctr={met['avg_center']:.3f} "
                  f"axis={met['avg_axis']:.3f} peaks={met['avg_peaks']:.0f}")

    # THE WORDS — How do roles connect?
    print(f"\n\n  {'=' * 70}")
    print(f"  THE WORDS — How the alphabet connects")
    print(f"  {'=' * 70}")

    print("""
    In a crystal lattice, each atom has a coordination geometry.
    Adjacent atoms are connected. The frequency flows from one
    geometry to the next through their shared boundary.

    TRANSMITTER → TRANSMITTER: frequency propagates freely (conductor)
    TRANSMITTER → STABILIZER:  frequency enters and is held (interface)
    STABILIZER → STABILIZER:   frequency locked in place (insulator)
    CONCENTRATOR → TRANSMITTER: focused energy passes to next (junction)
    CHANNEL → CHANNEL:         directional flow maintained (wire)
    DIRECTIONAL → anything:    asymmetric flow → magnetic behavior

    The WORDS the geometry speaks:

    "CONDUCTOR" = chain of transmitters (FCC metals: Cu, Ag, Au)
    "INSULATOR" = grid of stabilizers (diamond: all tetrahedra locked)
    "SEMICONDUCTOR" = mixed transmitters + stabilizers (some paths open)
    "FERROMAGNET" = directional components aligned (BCC Fe: all twisted same way)
    "SUPERCONDUCTOR" = frustrated concentrators creating resonant loop
    """)

    # Save
    output = {
        "analysis_date": "2026-04-09",
        "total_analyzed": len(all_results),
        "roles": {role: len(members) for role, members in roles.items()},
        "results": all_results,
    }
    outpath = "project_prometheus/time_ledger_theory/cipher_v12/code/frequency_circuit_analysis.json"
    with open(outpath, 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n  Saved: {outpath}")


if __name__ == "__main__":
    main()
