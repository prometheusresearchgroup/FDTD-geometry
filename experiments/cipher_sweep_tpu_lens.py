"""Aggregate freq_sweep_full / atom_freq_sweep through the TPU lens.

For each shape, find:
  - Max concentration across all freqs/perspectives (resonance strength)
  - Frequency at which max concentration occurred
  - Max anisotropy (field directionality — proxy for vertex differentiation)
  - Max peak_count (spectral richness — proxy for mixing capability)
  - Top 3 frequencies by concentration

Then rank shapes by:
  - Concentration (TPU sorter candidates)
  - Anisotropy (vertex differentiation candidates)
  - Peak_count (mixer candidates)

Output: cipher_tpu_lens_summary.json (small, ~200KB)
"""

import json
import os
import sys
import re
from glob import glob
from collections import defaultdict

SWEEP_DIRS = [
    "/root/geometric_fdtd/freq_sweep_full",
    "/root/geometric_fdtd/atom_freq_sweep",
    "/root/geometric_fdtd/freq_sweep_13",
    "/root/geometric_fdtd/freq_sweep_coordination",
    "/root/geometric_fdtd/freq_sweep_frustrated",
]

OUT_PATH = "/root/tpu_resim_2026_05_09/cipher_tpu_lens_summary.json"


def parse_filename(fname):
    """freq_NNNN_shape_DIM_KK.json -> (idx, shape, dim, k)"""
    base = os.path.basename(fname).replace(".json", "")
    m = re.match(r"freq_(\d+)_(.+)_(\d+D)_(\d+)$", base)
    if m:
        return int(m.group(1)), m.group(2), m.group(3), int(m.group(4))
    return None, base, None, None


def main():
    by_shape = defaultdict(lambda: {
        "n_files": 0,
        "max_concentration": 0.0, "max_conc_freq": None, "max_conc_dim": None,
        "max_anisotropy": 0.0, "max_aniso_freq": None,
        "max_peak_count": 0, "max_peaks_freq": None,
        "max_total_energy": 0.0,
        "all_concentrations": [],  # for distribution stats
        "freq_range": [None, None],
        "dims_seen": set(),
        "errors": 0,
    })

    total_files = 0
    for sweep_dir in SWEEP_DIRS:
        if not os.path.isdir(sweep_dir):
            print(f"SKIP missing dir: {sweep_dir}")
            continue
        files = glob(os.path.join(sweep_dir, "freq_*.json"))
        print(f"{sweep_dir}: {len(files)} files")
        total_files += len(files)

        for i, fpath in enumerate(files):
            try:
                with open(fpath) as f:
                    d = json.load(f)
            except Exception:
                continue

            shape = d.get("shape", parse_filename(fpath)[1])
            if not shape:
                continue
            dim = d.get("dim", "3D")
            freq = d.get("injection_freq", 0)
            conc = float(d.get("concentration", 0))
            aniso = float(d.get("anisotropy", 0))
            peaks = int(d.get("peak_count", 0))
            energy = float(d.get("total_energy", 0))

            s = by_shape[shape]
            s["n_files"] += 1
            s["dims_seen"].add(dim)
            s["all_concentrations"].append(conc)

            if conc > s["max_concentration"]:
                s["max_concentration"] = conc
                s["max_conc_freq"] = freq
                s["max_conc_dim"] = dim
            if aniso > s["max_anisotropy"]:
                s["max_anisotropy"] = aniso
                s["max_aniso_freq"] = freq
            if peaks > s["max_peak_count"]:
                s["max_peak_count"] = peaks
                s["max_peaks_freq"] = freq
            if energy > s["max_total_energy"]:
                s["max_total_energy"] = energy

            if s["freq_range"][0] is None or freq < s["freq_range"][0]:
                s["freq_range"][0] = freq
            if s["freq_range"][1] is None or freq > s["freq_range"][1]:
                s["freq_range"][1] = freq

            if (i + 1) % 5000 == 0:
                print(f"  [{i+1}/{len(files)}] processed")

    summary = []
    for shape, s in by_shape.items():
        cs = s["all_concentrations"]
        if not cs:
            continue
        cs_sorted = sorted(cs, reverse=True)
        n = len(cs_sorted)
        summary.append({
            "shape": shape,
            "n_files": s["n_files"],
            "dims_seen": sorted(s["dims_seen"]),
            "freq_range": s["freq_range"],
            "max_concentration": s["max_concentration"],
            "max_conc_at_freq": s["max_conc_freq"],
            "max_conc_dim": s["max_conc_dim"],
            "concentration_top3": cs_sorted[:3],
            "concentration_p95": cs_sorted[max(0, n // 20)],
            "concentration_median": cs_sorted[n // 2],
            "max_anisotropy": s["max_anisotropy"],
            "max_aniso_at_freq": s["max_aniso_freq"],
            "max_peak_count": s["max_peak_count"],
            "max_peaks_at_freq": s["max_peaks_freq"],
            "max_total_energy": s["max_total_energy"],
        })

    summary.sort(key=lambda x: -x["max_concentration"])

    with open(OUT_PATH, "w") as f:
        json.dump({
            "date": "2026-05-09",
            "total_files_processed": total_files,
            "shapes_count": len(summary),
            "shapes": summary,
        }, f, indent=2)
    print(f"\nWrote: {OUT_PATH}")

    print(f"\n=== TOP 20 BY MAX CONCENTRATION ===")
    print(f"{'shape':<30}{'max_conc':<12}{'@freq':<10}{'dim':<6}{'aniso':<10}{'peaks':<8}")
    for s in summary[:20]:
        f_at = s['max_conc_at_freq']
        f_str = f"{f_at:.2f}" if isinstance(f_at, (int, float)) else str(f_at)
        print(f"{s['shape']:<30}{s['max_concentration']:<12.2f}{f_str:<10}"
              f"{s['max_conc_dim'] or '?':<6}{s['max_anisotropy']:<10.2f}{s['max_peak_count']:<8}")


if __name__ == "__main__":
    main()
