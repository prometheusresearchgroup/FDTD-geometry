#!/usr/bin/env python3
"""Render JJ coupled-pair spectral heatmaps for the geometric-library viewer.

For each (shape × best-topology) bucket in the 2026-05-14 JJ pull, build one
heatmap PNG (saved as .webp to match the existing image class) and copy it to
the destination filename for every master.json entry whose `topology` field
matches the JJ shape label.

Heatmap layout
--------------
- x-axis: configurations in the bucket, sorted by (f_A_hz, f_B_hz) drive grid
  index (categorical drive index). Tick labels show f_A / f_B in GHz at
  selected positions.
- y-axis: output frequency in GHz, log-spaced from 0.1 to 100 GHz (the band
  observed in the 2026-05-14 pull spans 2 ms-ns; the Nyquist of the FDTD grid
  caps near ~50 GHz).
- color: peak amplitude (top-30 peak list per config, scattered + binned to
  a 2D histogram). Colormap: `magma`.
- An overlay horizontal band marks the bucket's BW-lock centroid ± std (from
  analysis/bwlock.json).

Output filename pattern (per the website proposal):
    jj_pair_<id>_<shape>_<topology>.webp

Only entries with a JJ-matched `topology` get a real PNG; the other 131 prism
entries get `heatmap_jj_pair: null` from the field-append script.
"""
from __future__ import annotations

import json
import pickle
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PULL_ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_14_pull")
PKL = PULL_ROOT / "jj_fingerprints.pkl"
BWLOCK = PULL_ROOT / "analysis" / "bwlock.json"
OUT_DIR = Path("/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/images/heatmaps/jj_pair")
MASTER = Path("/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json")

# Per the website proposal:
#   prism_7/11fold -> near_field (locked-narrow primitives, BW CV 2.8 / 2.9 %)
#   prism_13fold   -> highest-coverage topology in the dataset (n=50 aperture,
#                     n=6 shared_wall — pick aperture for coverage)
BEST_TOPOLOGY = {
    "prism_7fold": "near_field",
    "prism_11fold": "near_field",
    "prism_13fold": "aperture",
}


def load_data():
    data = pickle.load(open(PKL, "rb"))
    bw = json.load(open(BWLOCK))
    bw_st = {(r["shape"], r["topology"]): r for r in bw if r["scope"] == "shape_topo"}
    return data, bw_st


def bucket_records(data, shape: str, topology: str):
    """All A==B records for the bucket (auto-pair sweep is symmetric)."""
    return [r for r in data if r["shape_A"] == shape and r["shape_B"] == shape and r["topology"] == topology]


def render_one(records, shape: str, topology: str, bw_stats: dict, out_path: Path):
    """Build the heatmap PNG for one (shape, topology) bucket."""
    # Sort by drive grid (fA, fB) so x-axis traces the sweep
    recs = sorted(records, key=lambda r: (r["f_A_hz"], r["f_B_hz"]))
    n_cfg = len(recs)
    if n_cfg == 0:
        return False

    # Build the (config_idx, freq_GHz, amp) scatter from joint_top_peaks
    xs, ys, ws = [], [], []
    for i, r in enumerate(recs):
        peaks = r.get("joint_top_peaks") or []
        for p in peaks:
            f_ghz = p["freq_hz"] / 1e9
            if f_ghz <= 0:
                continue
            xs.append(i)
            ys.append(f_ghz)
            ws.append(p["amp"])

    if not xs:
        return False

    xs = np.asarray(xs)
    ys = np.asarray(ys)
    ws = np.asarray(ws)

    # Bin to a 2D histogram (config_idx x log10(freq_GHz))
    f_lo, f_hi = 0.1, 60.0  # GHz
    log_lo, log_hi = np.log10(f_lo), np.log10(f_hi)
    n_x = max(40, n_cfg)  # at least 40 columns of width
    n_y = 120
    x_edges = np.linspace(-0.5, n_cfg - 0.5, n_x + 1)
    y_edges = np.logspace(log_lo, log_hi, n_y + 1)

    # Mask out frequencies outside band
    in_band = (ys >= f_lo) & (ys <= f_hi)
    H, xe, ye = np.histogram2d(
        xs[in_band], ys[in_band], bins=[x_edges, y_edges], weights=ws[in_band]
    )

    # Plot
    fig, ax = plt.subplots(figsize=(8.0, 7.35), dpi=100)
    # imshow expects rows = y, cols = x; H is (x, y), so transpose.
    im = ax.pcolormesh(
        xe, ye, H.T, cmap="magma", shading="auto",
        norm=matplotlib.colors.PowerNorm(gamma=0.5, vmin=0.0),
    )
    ax.set_yscale("log")
    ax.set_ylim(f_lo, f_hi)
    ax.set_xlim(-0.5, n_cfg - 0.5)
    ax.set_ylabel("Output frequency (GHz, log)")
    ax.set_xlabel(f"Drive configuration index (sorted by f_A then f_B; n={n_cfg})")
    ax.set_title(
        f"JJ coupled-pair spectrum  ·  {shape} × {topology}\n"
        f"{n_cfg} drive configs · joint top-30 peaks per config",
        fontsize=11,
    )

    # Overlay BW-lock centroid + std
    bw = bw_stats.get((shape, topology))
    if bw is not None:
        c, s = bw["mean_ghz"], bw["std_ghz"]
        ax.axhline(c, color="cyan", lw=1.0, alpha=0.85,
                   label=f"BW-lock centroid {c:.2f} GHz")
        ax.axhspan(max(c - s, f_lo), min(c + s, f_hi), color="cyan", alpha=0.10,
                   label=f"± std ({s:.2f} GHz, CV {bw['cv']*100:.1f}%)")
        ax.legend(loc="upper right", fontsize=8, framealpha=0.85)

    cbar = fig.colorbar(im, ax=ax, pad=0.015, fraction=0.045)
    cbar.set_label("Σ peak amplitude / bin", fontsize=9)

    ax.tick_params(labelsize=9)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="webp", bbox_inches="tight")
    plt.close(fig)
    return True


def main():
    data, bw_stats = load_data()
    master = json.load(open(MASTER))

    # Build cached PNGs per (shape, topology) bucket
    cache: dict[tuple[str, str], Path | None] = {}

    written = []
    skipped_no_jj = []

    for entry in master:
        topo = entry.get("topology") or ""
        if topo not in BEST_TOPOLOGY:
            continue
        shape = topo
        best_topo = BEST_TOPOLOGY[shape]
        cache_key = (shape, best_topo)
        if cache_key not in cache:
            recs = bucket_records(data, shape, best_topo)
            if not recs:
                cache[cache_key] = None
                continue
            tmp_out = OUT_DIR / f"_bucket_{shape}_{best_topo}.webp"
            ok = render_one(recs, shape, best_topo, bw_stats, tmp_out)
            cache[cache_key] = tmp_out if ok else None

        src = cache[cache_key]
        if src is None:
            skipped_no_jj.append(entry["id"])
            continue

        eid = entry["id"]
        dst_name = f"jj_pair_{eid:04d}_{shape}_{best_topo}.webp"
        dst = OUT_DIR / dst_name
        # Copy bytes (cheap; 7 entries)
        dst.write_bytes(src.read_bytes())
        written.append((eid, dst_name))

    # Cleanup the bucket cache files (only the per-id copies should remain)
    for cache_key, p in cache.items():
        if p is not None and p.exists() and p.name.startswith("_bucket_"):
            p.unlink()

    print(f"Wrote {len(written)} PNGs to {OUT_DIR}")
    for eid, name in written:
        print(f"  id={eid}  {name}")
    if skipped_no_jj:
        print(f"Topology-matched but no JJ data: {skipped_no_jj}")


if __name__ == "__main__":
    main()
