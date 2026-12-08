"""TEST A — On/off ratio under three injection modes.

Tests whether the icosahedron >10^7 vertex on/off ratio (Paper 5 headline claim)
holds across continuous-CW, Gaussian-impulse (HPC-025 original), and 29%-duty
f|t pulsed injection.

Output: results_test_a/test_a_results.json
- vertex field intensities for each injection mode
- on/off ratio per mode
- raw vertex time series for re-analysis
"""

import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    get_icosahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_continuous, injection_gaussian, injection_pulsed_ft,
)


N = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / N * 2
R_CELLS = int(CAVITY_RADIUS_M / DX)
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
FREQ = F_FUNDAMENTAL  # drive at fundamental
STEPS = 1500          # long enough for steady-state in CW + pulsed modes

INJECTION_MODES = {
    "continuous_cw": injection_continuous,
    "gaussian_impulse": injection_gaussian,
    "pulsed_ft_29pct": injection_pulsed_ft,
}

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_a")
os.makedirs(OUT_DIR, exist_ok=True)


def run_single_mode(mode_name, source_fn):
    print(f"\n=== Mode: {mode_name} ===")
    sim = EMFDTD3D(N, N, N, DX)
    center = (N // 2, N // 2, N // 2)
    verts, faces = get_icosahedron_faces()
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    print(f"  Interior cells: {n_int}, R_cells={R_CELLS}, freq={FREQ/1e9:.2f} GHz")

    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_series = {name: [] for name in vtx_pos}

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        source_val = source_fn(t, FREQ)

        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(N - 2, sx))
            sy = max(1, min(N - 2, sy))
            sim.Ez[sx, sy, sz] += source_val

        sim.step()

        if step % 5 == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(N-1, vx))
                vy = max(0, min(N-1, vy))
                vz = max(0, min(N-1, vz))
                vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))

    elapsed = time.monotonic() - t0
    print(f"  Wall time: {elapsed:.1f}s")

    last_quarter = STEPS // (5 * 4)
    vtx_intensity = {}
    for name, series in vtx_series.items():
        arr = np.array(series[-last_quarter:])
        vtx_intensity[name] = float(np.sqrt(np.mean(arr ** 2)))

    intensities = list(vtx_intensity.values())
    i_max = max(intensities)
    i_min = min(intensities)
    on_off_ratio = i_max / i_min if i_min > 0 else float("inf")

    sorted_intensities = sorted(intensities, reverse=True)
    active_set = sorted_intensities[:6]
    silent_set = sorted_intensities[6:]
    on_off_ratio_split = (np.mean(active_set) / np.mean(silent_set)
                          if np.mean(silent_set) > 0 else float("inf"))

    print(f"  Max/Min vertex: {i_max:.3e} / {i_min:.3e}")
    print(f"  on/off (max/min): {on_off_ratio:.3e}")
    print(f"  on/off (top6/bot6 mean): {on_off_ratio_split:.3e}")

    return {
        "mode": mode_name,
        "freq_hz": FREQ,
        "freq_fundamental_hz": F_FUNDAMENTAL,
        "grid_N": N,
        "cavity_radius_m": CAVITY_RADIUS_M,
        "R_cells": R_CELLS,
        "steps": STEPS,
        "wall_time_s": elapsed,
        "vertex_intensities": vtx_intensity,
        "vertex_time_series": vtx_series,
        "on_off_ratio_max_min": on_off_ratio,
        "on_off_ratio_top6_bot6": on_off_ratio_split,
        "interior_cells": n_int,
    }


def main():
    print(f"TEST A — Injection mode comparison on icosahedron, {N}^3 grid")
    print(f"  freq = {FREQ/1e9:.3f} GHz (1.0x fundamental)")
    print(f"  steps = {STEPS}")

    results = []
    for mode_name, fn in INJECTION_MODES.items():
        results.append(run_single_mode(mode_name, fn))

    print("\n=== SUMMARY ===")
    print(f"{'mode':<22}{'on/off (max/min)':<22}{'on/off (6/6)':<22}")
    for r in results:
        print(f"{r['mode']:<22}{r['on_off_ratio_max_min']:<22.3e}{r['on_off_ratio_top6_bot6']:<22.3e}")

    out_path = os.path.join(OUT_DIR, "test_a_results.json")
    with open(out_path, 'w') as f:
        json.dump({"test": "A", "date": "2026-05-09", "results": results}, f, indent=2)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
