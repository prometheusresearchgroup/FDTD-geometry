#!/usr/bin/env python3
"""
Generate heat/flow map images from FDTD geometric cavity results.
Shows how frequency concentrates and diffuses through each shape.

Output: 3 cross-section views per geometry (xy, xz, yz)
        combined into a single image per geometry.
"""

import json
import os
import glob
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm
import re


RESULTS_DIR = "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/fdtd_results"
OUTPUT_DIR = "/root/rhetroiluso/prometheus_research_group/images/geometric_heat_map"


def snake_case(name):
    s = name.lower()
    s = re.sub(r'[^a-z0-9]+', '_', s)
    return s.strip('_')


def generate_heatmap(result_path, output_dir):
    """Generate heat map image from one FDTD result file."""
    with open(result_path) as f:
        data = json.load(f)

    if data.get("status") != "ok":
        return False

    idx = data.get("idx", 0)
    name = data.get("name", "unknown")
    topology = data.get("topology", "unknown")
    N_verts = data.get("N_verts", 0)
    concentration = data.get("stats", {}).get("concentration", 0)
    sphericity = data.get("sphericity", 0)
    angles = data.get("characteristic_angles", [])
    param_name = data.get("distortion_param", "none")
    param_val = data.get("distortion_value", 0)

    cross = data.get("cross_sections", {})
    peak = data.get("peak_field", {})

    # Use energy map (accumulated) for heat visualization
    xy = np.array(cross.get("xy", [[]]))
    xz = np.array(cross.get("xz", [[]]))
    yz = np.array(cross.get("yz", [[]]))

    if xy.size < 4:
        return False

    # Create figure: 3 panels + info
    fig = plt.figure(figsize=(5.5, 3.5), dpi=300, facecolor='white')

    # Color normalization — power norm to enhance contrast
    all_data = np.concatenate([xy.ravel(), xz.ravel(), yz.ravel()])
    vmax = np.percentile(all_data[all_data > 0], 99) if np.any(all_data > 0) else 1
    if vmax <= 0:
        vmax = 1

    cmap = 'inferno'  # hot colormap: black → purple → red → yellow → white

    # XY cross-section (top view)
    ax1 = fig.add_axes([0.02, 0.15, 0.28, 0.65])
    ax1.imshow(xy.T, origin='lower', cmap=cmap, vmin=0, vmax=vmax,
               aspect='equal', interpolation='bilinear')
    ax1.set_title('XY (top)', fontsize=6, color='#333333', fontfamily='serif')
    ax1.set_xticks([]); ax1.set_yticks([])

    # XZ cross-section (front view)
    ax2 = fig.add_axes([0.33, 0.15, 0.28, 0.65])
    ax2.imshow(xz.T, origin='lower', cmap=cmap, vmin=0, vmax=vmax,
               aspect='equal', interpolation='bilinear')
    ax2.set_title('XZ (front)', fontsize=6, color='#333333', fontfamily='serif')
    ax2.set_xticks([]); ax2.set_yticks([])

    # YZ cross-section (side view)
    ax3 = fig.add_axes([0.64, 0.15, 0.28, 0.65])
    ax3.imshow(yz.T, origin='lower', cmap=cmap, vmin=0, vmax=vmax,
               aspect='equal', interpolation='bilinear')
    ax3.set_title('YZ (side)', fontsize=6, color='#333333', fontfamily='serif')
    ax3.set_xticks([]); ax3.set_yticks([])

    # Title and info
    title = f"{topology.replace('_', ' ').title()} (N={N_verts})"
    fig.text(0.5, 0.95, title, fontsize=8, fontweight='bold',
             color='#333333', fontfamily='serif', ha='center', va='top')

    # Info line below panels
    angles_str = ", ".join(f"{a}°" for a in angles[:5])
    info = f"Concentration: {concentration:.1f}x  |  Sphericity: {sphericity:.4f}  |  {param_name}: {param_val}"
    fig.text(0.5, 0.06, info, fontsize=5, color='#555555',
             fontfamily='serif', ha='center', va='top')

    angles_info = f"Angles: {angles_str}"
    fig.text(0.5, 0.02, angles_info, fontsize=4.5, color='#777777',
             fontfamily='serif', ha='center', va='top')

    # Colorbar
    cbar_ax = fig.add_axes([0.94, 0.15, 0.015, 0.65])
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, vmax))
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cbar_ax)
    cb.ax.tick_params(labelsize=4)
    cb.set_label('Energy density', fontsize=5, color='#555555')

    # Save
    fname = f"heat_{idx:03d}_{snake_case(topology)}.png"
    outpath = os.path.join(output_dir, fname)
    plt.savefig(outpath, dpi=300, facecolor='white', bbox_inches='tight',
                pad_inches=0.03)
    plt.close(fig)
    return True


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Find all FDTD result files
    result_files = sorted(glob.glob(os.path.join(RESULTS_DIR, "fdtd_*.json")))
    print(f"GENERATING HEAT MAP IMAGES")
    print(f"=" * 60)
    print(f"  Result files: {len(result_files)}")
    print(f"  Output: {OUTPUT_DIR}")

    success = 0
    fail = 0
    for i, rpath in enumerate(result_files):
        ok = generate_heatmap(rpath, OUTPUT_DIR)
        if ok:
            success += 1
            if (i + 1) % 20 == 0:
                print(f"  [{i+1}/{len(result_files)}] generated...")
        else:
            fail += 1

    print(f"\n  Generated: {success}")
    print(f"  Skipped:   {fail}")
    print(f"  Output:    {OUTPUT_DIR}")
    print(f"=" * 60)


if __name__ == "__main__":
    main()
