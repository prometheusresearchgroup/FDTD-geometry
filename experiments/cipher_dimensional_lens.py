"""Dimensional re-analysis of cipher freq_sweep data through TPU lens.

For each (shape, dim) combination, aggregate metrics. Identify:
  - Top performers per dimension (3D, 4D, 5D, 6D)
  - Dim-specialists: shapes where dim choice changes performance dramatically
  - Best (shape, dim) combinations overall
  - Frequency dependence per dimension (what freq is optimal in each dim?)
  - Decoherence response per dimension

Output: cipher_dimensional_lens_summary.json
"""

import json
import os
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

OUT_PATH = "/root/tpu_resim_2026_05_09/cipher_dimensional_lens_summary.json"


def main():
    # Per (shape, dim) aggregation
    by_shape_dim = defaultdict(lambda: {
        "n_files": 0,
        "max_concentration": 0.0, "max_conc_freq": None, "max_conc_decoh": None,
        "max_anisotropy": 0.0, "max_aniso_freq": None, "max_aniso_decoh": None,
        "max_peak_count": 0, "max_peaks_freq": None,
        "concentrations": [], "anisotropies": [], "peak_counts": [],
        "freq_at_max_conc": None, "decoh_at_max_conc": None,
    })

    total_files = 0
    for sweep_dir in SWEEP_DIRS:
        if not os.path.isdir(sweep_dir):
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

            shape = d.get("shape")
            dim = d.get("dim", "3D")
            if not shape:
                continue

            freq = d.get("injection_freq", 0)
            decoh = d.get("decoherence", 0)
            conc = float(d.get("concentration", 0))
            aniso = float(d.get("anisotropy", 0))
            peaks = int(d.get("peak_count", 0))

            key = (shape, dim)
            s = by_shape_dim[key]
            s["n_files"] += 1
            s["concentrations"].append(conc)
            s["anisotropies"].append(aniso)
            s["peak_counts"].append(peaks)

            if conc > s["max_concentration"]:
                s["max_concentration"] = conc
                s["max_conc_freq"] = freq
                s["max_conc_decoh"] = decoh
            if aniso > s["max_anisotropy"]:
                s["max_anisotropy"] = aniso
                s["max_aniso_freq"] = freq
                s["max_aniso_decoh"] = decoh
            if peaks > s["max_peak_count"]:
                s["max_peak_count"] = peaks
                s["max_peaks_freq"] = freq

            if (i + 1) % 10000 == 0:
                print(f"  [{i+1}/{len(files)}] processed")

    # Build summary
    rows = []
    for (shape, dim), s in by_shape_dim.items():
        cs = sorted(s["concentrations"], reverse=True) if s["concentrations"] else [0]
        a_s = sorted(s["anisotropies"], reverse=True) if s["anisotropies"] else [0]
        rows.append({
            "shape": shape, "dim": dim,
            "n_files": s["n_files"],
            "max_concentration": s["max_concentration"],
            "conc_at_freq": s["max_conc_freq"],
            "conc_at_decoh": s["max_conc_decoh"],
            "concentration_p95": cs[max(0, len(cs) // 20)],
            "concentration_median": cs[len(cs) // 2],
            "max_anisotropy": s["max_anisotropy"],
            "aniso_at_freq": s["max_aniso_freq"],
            "aniso_at_decoh": s["max_aniso_decoh"],
            "max_peak_count": s["max_peak_count"],
            "peaks_at_freq": s["max_peaks_freq"],
        })

    # Identify dim specialists: same shape, different dims, dramatically different performance
    by_shape = defaultdict(list)
    for r in rows:
        by_shape[r["shape"]].append(r)

    dim_specialists = []
    for shape, shape_rows in by_shape.items():
        if len(shape_rows) < 2:
            continue
        max_conc = max(r["max_concentration"] for r in shape_rows)
        min_conc = min(r["max_concentration"] for r in shape_rows if r["max_concentration"] > 0)
        if max_conc > 0 and min_conc > 0:
            ratio = max_conc / min_conc
            if ratio > 2.0:  # at least 2x variation across dims
                best_dim = max(shape_rows, key=lambda r: r["max_concentration"])
                worst_dim = min(shape_rows, key=lambda r: r["max_concentration"]
                                if r["max_concentration"] > 0 else float("inf"))
                dim_specialists.append({
                    "shape": shape,
                    "dim_dependence_ratio": ratio,
                    "best_dim": best_dim["dim"],
                    "best_dim_max_conc": best_dim["max_concentration"],
                    "worst_dim": worst_dim["dim"],
                    "worst_dim_max_conc": worst_dim["max_concentration"],
                    "all_dims": sorted([(r["dim"], r["max_concentration"]) for r in shape_rows]),
                })

    dim_specialists.sort(key=lambda x: -x["dim_dependence_ratio"])

    # Top per dimension
    top_per_dim = {}
    for dim in ["3D", "4D", "5D", "6D"]:
        dim_rows = [r for r in rows if r["dim"] == dim]
        dim_rows.sort(key=lambda r: -r["max_concentration"])
        top_per_dim[dim] = dim_rows[:15]

    # Save
    out = {
        "date": "2026-05-09",
        "total_files_processed": total_files,
        "n_shape_dim_combos": len(rows),
        "rows": rows,
        "top_per_dim": top_per_dim,
        "dim_specialists": dim_specialists[:30],
    }
    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote: {OUT_PATH}")

    # Quick summary
    print(f"\n=== TOP 10 PER DIMENSION (by max concentration) ===")
    for dim in ["3D", "4D", "5D", "6D"]:
        if dim in top_per_dim and top_per_dim[dim]:
            print(f"\n[{dim}]")
            print(f"  {'shape':<26}{'max_conc':<10}{'@freq':<10}{'@decoh':<10}{'aniso':<8}{'peaks'}")
            for r in top_per_dim[dim][:10]:
                f_at = r['conc_at_freq']
                d_at = r['conc_at_decoh']
                f_str = f"{f_at:.2f}" if isinstance(f_at, (int, float)) else "?"
                d_str = f"{d_at:.2f}" if isinstance(d_at, (int, float)) else "?"
                print(f"  {r['shape']:<26}{r['max_concentration']:<10.1f}{f_str:<10}{d_str:<10}"
                      f"{r['max_anisotropy']:<8.1f}{r['max_peak_count']}")

    print(f"\n=== TOP 15 DIM-SPECIALISTS (largest performance variation across dims) ===")
    print(f"  {'shape':<28}{'ratio':<8}{'best':<10}{'best_conc':<12}{'worst':<10}{'worst_conc'}")
    for d in dim_specialists[:15]:
        print(f"  {d['shape']:<28}{d['dim_dependence_ratio']:<8.2f}{d['best_dim']:<10}"
              f"{d['best_dim_max_conc']:<12.1f}{d['worst_dim']:<10}{d['worst_dim_max_conc']:.1f}")


if __name__ == "__main__":
    main()
