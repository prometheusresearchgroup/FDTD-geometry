"""Cipher element toroidal Faraday signature — per-element cymatic fingerprint.

Per user 2026-05-20: run every element through the toroidal Faraday simulator
to generate a cymatic signature catalog.  This is data we need for OAM design
and for empirical validation independent of NIST atomic spectra.

For each element Z = 1..118:
  - Get cipher's filled shells (n, ℓ, occupancy)
  - For each shell ℓ: predict toroidal eigenmodes (m_u = 2ℓ+1, m_v ∈ {0, 2})
  - Compute drive frequency for each mode on standard 8cm × 1.5cm × 2cm water cell
  - Store element signature = [(shell_label, m_u, m_v, f_drive_Hz), ...]

Output:
  - analyses/cipher_element_toroidal_signature/
    - per_element_signatures.csv (master table, all 118 elements)
    - per_element_signatures.json (structured data for hardware test reference)
    - signature_cards/element_Z<NNN>_<sym>.txt (per-element text card)
    - aggregate_f_drive_vs_Z.png (scatter of drive frequencies across periodic table)
    - period_block_signature_heatmap.png (period × block grid of distinct mode counts)
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    LIBRARY,
    apply_library_theme,
    load_element_v13,
)
from toroidal_faraday_simulator import faraday_drive_for_mode  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_element_toroidal_signature"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CARDS_DIR = OUTPUT_DIR / "signature_cards"
CARDS_DIR.mkdir(exist_ok=True)

# Standard toroidal cell (locked, matches toroidal_faraday_simulator defaults)
R_MAJOR = 0.08   # m, major radius (8 cm)
R_MINOR = 0.015  # m, minor radius (1.5 cm)
DEPTH = 0.020    # m, water depth (2 cm)

BLOCK_TO_ELL = {"s": 0, "p": 1, "d": 2, "f": 3}


def element_signature(Z: int) -> Dict:
    """Compute cipher's toroidal Faraday signature for element Z.

    Returns dict with element metadata and a list of cipher-predicted modes:
      [{shell_label, n_pauli, ell, occupancy, m_u, m_v, k_1m, f_drive_Hz}, ...]
    """
    el = load_element_v13(Z)
    if el is None:
        return {"Z": Z, "modes": [], "error": "element not in library"}

    modes = []
    seen = set()  # dedupe modes with same (m_u, m_v)
    for sh in el.shells:
        ell = BLOCK_TO_ELL.get(sh.block, 0)
        m_u = 2 * ell + 1
        # Cipher predicts (m_u, m_v=0) and (m_u, m_v=2) per finding 106 torus eigenmode test
        for m_v in [0, 2]:
            if m_u < 1:  # s-shell ℓ=0 → m_u=1, valid
                pass
            key = (m_u, m_v)
            if key in seen:
                # Different shells can share (m_u, m_v); store all to track which shells contribute
                pass
            f_drive, omega_resp = faraday_drive_for_mode(m_u, m_v, R_MAJOR, R_MINOR, DEPTH)
            k = (m_u ** 2 / R_MAJOR ** 2 + m_v ** 2 / R_MINOR ** 2) ** 0.5
            modes.append({
                "shell": sh.subshell,
                "n_pauli": sh.n_pauli,
                "ell": ell,
                "block": sh.block,
                "occupancy": sh.occupancy,
                "m_u": m_u,
                "m_v": m_v,
                "k_1m": round(k, 2),
                "omega_response_rad_s": round(omega_resp, 2),
                "f_drive_Hz": round(f_drive, 2),
            })
            seen.add(key)

    return {
        "Z": Z,
        "symbol": el.symbol,
        "name": el.name,
        "period": el.period,
        "block": el.block,
        "n_shells": len(el.shells),
        "modes": modes,
        "unique_drive_freqs_Hz": sorted({m["f_drive_Hz"] for m in modes}),
    }


def write_signature_card(sig: Dict, output_path: Path):
    """Write a per-element text card with full signature details."""
    lines = []
    lines.append(f"Cipher Toroidal Faraday Signature — Element {sig['Z']}")
    lines.append("=" * 60)
    lines.append(f"Symbol: {sig['symbol']}  Name: {sig.get('name', '?')}")
    lines.append(f"Period: {sig['period']}  Block: {sig['block']}")
    lines.append(f"# filled shells: {sig['n_shells']}")
    lines.append("")
    lines.append(f"Toroidal cell: R_major={R_MAJOR*100} cm, r_minor={R_MINOR*100} cm, depth={DEPTH*100} cm")
    lines.append("Faraday subharmonic: drive ω_drive = 2 · ω_response on water surface.")
    lines.append("")
    lines.append(f"{'shell':>5} {'n_q':>3} {'ℓ':>2} {'occ':>4} "
                 f"{'m_u':>4} {'m_v':>4} {'k (1/m)':>9} {'f_drive (Hz)':>12}")
    lines.append("-" * 60)
    for m in sig["modes"]:
        lines.append(f"{m['shell']:>5} {m['n_pauli']:>3} {m['ell']:>2} {m['occupancy']:>4} "
                     f"{m['m_u']:>4} {m['m_v']:>4} {m['k_1m']:>9.2f} {m['f_drive_Hz']:>12.2f}")
    lines.append("")
    lines.append(f"Unique drive frequencies (Hz): {sig['unique_drive_freqs_Hz']}")
    output_path.write_text("\n".join(lines))


def render_aggregate_scatter(all_sigs: List[Dict], output_path: Path):
    """Scatter plot: f_drive vs Z, colored by m_u (substrate symmetry order)."""
    apply_library_theme()
    fig, ax = plt.subplots(figsize=(14, 7), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])

    # Color map by m_u: 1=blue (s), 3=green (p), 5=gold (d), 7=red (f)
    color_by_m_u = {1: LIBRARY["blue"], 3: LIBRARY["green"],
                     5: LIBRARY["gold"], 7: LIBRARY["accent"]}

    for sig in all_sigs:
        if not sig.get("modes"):
            continue
        for m in sig["modes"]:
            color = color_by_m_u.get(m["m_u"], LIBRARY["text_dim"])
            marker = "o" if m["m_v"] == 0 else "^"
            alpha = 0.5
            ax.scatter([sig["Z"]], [m["f_drive_Hz"]],
                        c=color, s=20, marker=marker, alpha=alpha, edgecolors="none")

    ax.set_xlabel("Atomic number Z", color=LIBRARY["text"])
    ax.set_ylabel("Faraday drive frequency (Hz)", color=LIBRARY["text"])
    ax.set_title("Cipher toroidal Faraday signature across periodic table\n"
                 f"R_major={R_MAJOR*100} cm, r_minor={R_MINOR*100} cm, depth={DEPTH*100} cm\n"
                 "Color: m_u (substrate symmetry order). Marker: ○ m_v=0, △ m_v=2.",
                 color=LIBRARY["text"], fontsize=11)
    ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])

    # Add a legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', label='m_u=1 (s-shell, ℓ=0)',
               markerfacecolor=LIBRARY["blue"], markersize=8),
        Line2D([0], [0], marker='o', color='w', label='m_u=3 (p-shell, ℓ=1, trigonal)',
               markerfacecolor=LIBRARY["green"], markersize=8),
        Line2D([0], [0], marker='o', color='w', label='m_u=5 (d-shell, ℓ=2, pentagonal)',
               markerfacecolor=LIBRARY["gold"], markersize=8),
        Line2D([0], [0], marker='o', color='w', label='m_u=7 (f-shell, ℓ=3, heptagonal)',
               markerfacecolor=LIBRARY["accent"], markersize=8),
    ]
    ax.legend(handles=legend_elements, loc="upper right",
              facecolor=LIBRARY["bg"], edgecolor=LIBRARY["border"],
              labelcolor=LIBRARY["text"], fontsize=9)

    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def render_period_block_heatmap(all_sigs: List[Dict], output_path: Path):
    """Heatmap of mode density per (period, block) cell."""
    apply_library_theme()
    # Build grid: rows = period 1-7, cols = block s/p/d/f
    blocks = ["s", "p", "d", "f"]
    periods = list(range(1, 8))
    grid = np.zeros((len(periods), len(blocks)))
    counts = np.zeros((len(periods), len(blocks)))

    for sig in all_sigs:
        if not sig.get("modes"):
            continue
        period = sig.get("period", 1) - 1
        block = sig.get("block", "s")
        if block not in blocks or period < 0 or period >= len(periods):
            continue
        col = blocks.index(block)
        grid[period, col] += len(sig["modes"])
        counts[period, col] += 1

    # Normalize to mean modes per element
    with np.errstate(divide='ignore', invalid='ignore'):
        mean_grid = np.where(counts > 0, grid / counts, 0)

    fig, ax = plt.subplots(figsize=(8, 8), facecolor=LIBRARY["bg"])
    ax.set_facecolor(LIBRARY["bg"])
    im = ax.imshow(mean_grid, cmap="viridis", aspect="auto", origin="upper")
    ax.set_xticks(range(len(blocks)))
    ax.set_xticklabels(blocks, color=LIBRARY["text"])
    ax.set_yticks(range(len(periods)))
    ax.set_yticklabels([f"Period {p}" for p in periods], color=LIBRARY["text"])
    ax.set_xlabel("Block", color=LIBRARY["text"])
    ax.set_ylabel("Period", color=LIBRARY["text"])
    ax.set_title("Mean # cipher toroidal modes per element\n(by period and block)",
                 color=LIBRARY["text"], fontsize=11)
    # Add value annotations
    for i in range(len(periods)):
        for j in range(len(blocks)):
            n = int(counts[i, j])
            v = mean_grid[i, j]
            ax.text(j, i, f"{v:.0f}\nn={n}", ha="center", va="center",
                    color="white" if v < mean_grid.max() / 2 else "black",
                    fontsize=9)
    cbar = fig.colorbar(im, ax=ax)
    cbar.ax.tick_params(colors=LIBRARY["text"])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY["border"])
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("Cipher Toroidal Faraday Signature — all 118 elements")
    print(f"Output: {OUTPUT_DIR}\n")
    print(f"Standard cell: R_major={R_MAJOR*100} cm, r_minor={R_MINOR*100} cm, depth={DEPTH*100} cm\n")

    all_sigs = []
    elements_missing = []
    for Z in range(1, 119):
        sig = element_signature(Z)
        if "error" in sig:
            elements_missing.append(Z)
            continue
        all_sigs.append(sig)
        card_path = CARDS_DIR / f"element_Z{Z:03d}_{sig['symbol']}.txt"
        write_signature_card(sig, card_path)

    print(f"Processed {len(all_sigs)} elements; {len(elements_missing)} missing from atomic library.")
    if elements_missing:
        print(f"Missing Z: {elements_missing}")

    # Aggregate CSV
    csv_path = OUTPUT_DIR / "per_element_signatures.csv"
    with open(csv_path, "w") as f:
        f.write("Z,symbol,period,block,n_shells,n_modes,unique_f_drive_Hz,"
                "min_f_Hz,max_f_Hz,shell_list\n")
        for sig in all_sigs:
            unique_freqs = sig["unique_drive_freqs_Hz"]
            shell_list = ";".join(m["shell"] for m in sig["modes"])
            f.write(f"{sig['Z']},{sig['symbol']},{sig['period']},{sig['block']},"
                    f"{sig['n_shells']},{len(sig['modes'])},"
                    f"\"{unique_freqs}\","
                    f"{min(unique_freqs):.2f},{max(unique_freqs):.2f},"
                    f"\"{shell_list}\"\n")
    print(f"\nCSV written: {csv_path}")

    # JSON for structured access
    json_path = OUTPUT_DIR / "per_element_signatures.json"
    with open(json_path, "w") as f:
        json.dump({
            "cell_geometry": {
                "R_major_m": R_MAJOR, "r_minor_m": R_MINOR, "depth_m": DEPTH,
                "R_major_cm": R_MAJOR * 100, "r_minor_cm": R_MINOR * 100,
                "depth_cm": DEPTH * 100,
            },
            "physics": {
                "model": "gravity-capillary flat-torus eigenmodes",
                "dispersion": "ω² = (g·k + σ·k³/ρ)·tanh(k·h)",
                "drive_relation": "ω_drive = 2 · ω_response (Faraday subharmonic)",
                "gravity_m_s2": 9.81, "surface_tension_N_m": 0.0728, "density_kg_m3": 1000.0,
            },
            "elements": all_sigs,
        }, f, indent=2, default=str)
    print(f"JSON written: {json_path}")

    # Visualizations
    print("\nRendering aggregate visualizations...")
    render_aggregate_scatter(all_sigs, OUTPUT_DIR / "aggregate_f_drive_vs_Z.png")
    render_period_block_heatmap(all_sigs, OUTPUT_DIR / "period_block_signature_heatmap.png")
    print(f"  aggregate scatter: aggregate_f_drive_vs_Z.png")
    print(f"  period×block heatmap: period_block_signature_heatmap.png")

    # Summary of drive-frequency distribution
    all_freqs = []
    for sig in all_sigs:
        for m in sig["modes"]:
            all_freqs.append(m["f_drive_Hz"])
    print(f"\nDrive-frequency statistics across all elements + modes ({len(all_freqs)} total modes):")
    print(f"  min: {min(all_freqs):.2f} Hz")
    print(f"  max: {max(all_freqs):.2f} Hz")
    print(f"  median: {float(np.median(all_freqs)):.2f} Hz")
    print(f"  mean: {float(np.mean(all_freqs)):.2f} Hz")

    # Per-Z mode count
    mode_counts = [len(sig["modes"]) for sig in all_sigs]
    print(f"\nModes per element:")
    print(f"  min: {min(mode_counts)}, max: {max(mode_counts)}")
    print(f"  mean: {float(np.mean(mode_counts)):.1f}")

    # Element with most modes
    most_modes = max(all_sigs, key=lambda s: len(s["modes"]))
    print(f"\nElement with most cipher modes: Z={most_modes['Z']} ({most_modes['symbol']}) "
          f"with {len(most_modes['modes'])} modes spanning {min(most_modes['unique_drive_freqs_Hz']):.1f}-"
          f"{max(most_modes['unique_drive_freqs_Hz']):.1f} Hz")


if __name__ == "__main__":
    main()
