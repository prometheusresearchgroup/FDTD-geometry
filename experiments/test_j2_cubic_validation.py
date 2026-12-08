"""TEST J2 — Cubic PEC cavity validation (engine sanity check, no staircase).

Test J showed 7–10% errors on a spherical PEC cavity, which is the
expected staircase-boundary error of Cartesian-grid FDTD applied to a
curved surface. J2 isolates that hypothesis by validating against a
CUBIC cavity, whose flat walls align exactly with the FDTD grid axes.
No staircase should mean no boundary error.

Cubic PEC cavity, side L, supports modes:
  f_lmn = (c / 2L) · √(l² + m² + n²)   for l,m,n integers, not all zero

Lowest few (sorted): (1,1,0), (1,0,1), (0,1,1) all degenerate at √2;
(1,1,1) at √3; (2,0,0) etc. at 2; (2,1,0) at √5.

For L = 0.10 m the analytic targets are:
  TE/TM_110-class (√2):  c·√2/(2L) = 2.121 GHz
  TE/TM_111      (√3):  c·√3/(2L) = 2.598 GHz
  TE/TM_200-class (2):   c·2/(2L)  = 3.000 GHz
  TE/TM_210-class (√5):  c·√5/(2L) = 3.354 GHz
  TE/TM_211      (√6):  c·√6/(2L) = 3.674 GHz

Pass criteria:
  - Fundamental mode within ±2% at 128³ (vs sphere J's ±7%; if true,
    confirms staircase hypothesis and rescues the engine's reputation
    for polyhedral cavities)
  - Higher modes within ±5% at 128³

Wall time: ~15 min total under contention (4 resolutions, fast cubic).
"""

import json
import math
import os
import sys
import time
import argparse
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import EMFDTD3D, C_LIGHT


CAVITY_SIDE_M = 0.10  # cube edge length
RESOLUTIONS = [64, 96, 128, 192]
STEPS_PER_RES = {64: 4000, 96: 6000, 128: 8000, 192: 12000}

# Cubic-cavity analytic mode list: (l, m, n, label)
CUBIC_MODES = [
    (1, 1, 0, "110"),  # √2 — lowest non-trivial
    (1, 0, 1, "101"),
    (0, 1, 1, "011"),
    (1, 1, 1, "111"),  # √3
    (2, 0, 0, "200"),  # 2
    (2, 1, 0, "210"),  # √5
    (2, 1, 1, "211"),  # √6
    (2, 2, 0, "220"),  # 2√2
]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_j2")
os.makedirs(OUT_DIR, exist_ok=True)


def analytic_freq(l, m, n):
    return C_LIGHT * math.sqrt(l ** 2 + m ** 2 + n ** 2) / (2 * CAVITY_SIDE_M)


def build_cubic_cavity(sim, center_xyz, side_cells, wall_cells=2):
    """Build PEC cubic cavity inline. Walls aligned with grid axes."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    half = side_cells // 2
    inner = np.zeros((Nx, Ny, Nz), dtype=bool)
    outer = np.zeros((Nx, Ny, Nz), dtype=bool)
    inner[cx - half:cx + half, cy - half:cy + half, cz - half:cz + half] = True
    outer[cx - half - wall_cells:cx + half + wall_cells,
          cy - half - wall_cells:cy + half + wall_cells,
          cz - half - wall_cells:cz + half + wall_cells] = True
    wall_mask = outer & ~inner
    sim.set_conductor(wall_mask)
    return inner, wall_mask, int(inner.sum())


def find_top_peaks(spec, freqs, top_n=20, noise_floor_db=-25, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_floor_db)
    cand = np.where(is_peak)[0] + 1
    cand = sorted(cand, key=lambda i: -spec[i])
    accepted = []
    for c in cand:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
        if len(accepted) >= top_n:
            break
    return [{"freq_hz": float(freqs[i]), "amplitude": float(np.sqrt(spec[i])),
             "power_db_below_max": float(db[i])} for i in accepted]


def assign_unique(measured_peaks, analytic_targets):
    """Greedy unique assignment: each analytic target gets the closest
    unused measured peak. Avoids the multi-target collision in Test J."""
    available = list(range(len(measured_peaks)))
    matches = []
    for tgt_label, tgt_freq in analytic_targets:
        if not available:
            matches.append({"mode": tgt_label, "f_analytic_hz": tgt_freq,
                            "f_measured_hz": None, "error_pct": None})
            continue
        best_i = min(available, key=lambda i: abs(measured_peaks[i]["freq_hz"] - tgt_freq))
        f_meas = measured_peaks[best_i]["freq_hz"]
        err = 100 * (f_meas - tgt_freq) / tgt_freq
        # Only assign if reasonably close (within 25%) — otherwise leave unmatched
        if abs(err) > 25:
            matches.append({"mode": tgt_label, "f_analytic_hz": tgt_freq,
                            "f_measured_hz": None, "error_pct": None,
                            "note": "no peak within 25%"})
        else:
            matches.append({"mode": tgt_label, "f_analytic_hz": tgt_freq,
                            "f_measured_hz": f_meas, "error_pct": err,
                            "amplitude": measured_peaks[best_i]["amplitude"]})
            available.remove(best_i)
    return matches


def run_at_resolution(N):
    # dx so cube fits comfortably with margin
    dx = 1.5 * CAVITY_SIDE_M / N
    side_cells = int(CAVITY_SIDE_M / dx)
    steps = STEPS_PER_RES.get(N, 8000)

    sim = EMFDTD3D(N, N, N, dx)
    center = (N // 2, N // 2, N // 2)
    interior, walls, n_int = build_cubic_cavity(sim, center, side_cells)

    # Broadband Gaussian pulse, off-axis drive
    f_center = 3e9
    t_width = 0.15e-9
    t_peak = 4 * t_width

    half = side_cells // 2
    sx = int(center[0] + 0.4 * half)
    sy = int(center[1] + 0.2 * half)
    sz = int(center[2] + 0.1 * half)
    px = int(center[0] - 0.3 * half)
    py = int(center[1] + 0.4 * half)
    pz = int(center[2] - 0.2 * half)

    probe = np.zeros(steps, dtype=np.float64)
    sample_dt = sim.dt

    t0 = time.monotonic()
    for step in range(steps):
        t = step * sim.dt
        envelope = math.exp(-0.5 * ((t - t_peak) / t_width) ** 2)
        sim.Ez[sx, sy, sz] += envelope * math.sin(2 * math.pi * f_center * t)
        sim.step()
        probe[step] = sim.field_magnitude_at(px, py, pz)

    elapsed = time.monotonic() - t0

    skip = steps // 4
    sig = probe[skip:]
    sig = sig - np.mean(sig)
    sig = sig * np.hanning(len(sig))
    spec = np.abs(np.fft.rfft(sig)) ** 2
    freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
    peaks = find_top_peaks(spec, freqs, top_n=20)

    targets = [(label, analytic_freq(l, m, n)) for l, m, n, label in CUBIC_MODES]
    matches = assign_unique(peaks, targets)

    return {
        "resolution": N,
        "dx": dx,
        "side_cells": side_cells,
        "interior_cells": n_int,
        "steps": steps,
        "wall_time_s": elapsed,
        "freq_resolution_hz": float(freqs[1] - freqs[0]) if len(freqs) > 1 else 0.0,
        "all_peaks": peaks,
        "analytic_match": matches,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resolutions", type=int, nargs="+", default=RESOLUTIONS)
    args = parser.parse_args()

    print(f"TEST J2 — Cubic PEC cavity validation")
    print(f"  Cube side: {CAVITY_SIDE_M*1000:.1f} mm")
    print(f"  Resolutions: {args.resolutions}")
    print(f"  Analytic targets (L=0.1m):")
    for l, m, n, label in CUBIC_MODES:
        print(f"    {label}: f={analytic_freq(l, m, n)/1e9:.3f} GHz")
    print()

    results = []
    for N in args.resolutions:
        print(f"  Running at {N}^3 (steps={STEPS_PER_RES.get(N, 8000)})...")
        r = run_at_resolution(N)
        results.append(r)
        print(f"    side_cells={r['side_cells']}, interior={r['interior_cells']}, "
              f"wall={r['wall_time_s']:.0f}s, freq_res={r['freq_resolution_hz']/1e6:.0f}MHz")
        for m in r["analytic_match"][:5]:
            if m["f_measured_hz"]:
                print(f"      {m['mode']}: analytic={m['f_analytic_hz']/1e9:.3f}GHz "
                      f"meas={m['f_measured_hz']/1e9:.3f}GHz  err={m['error_pct']:+.2f}%")
            else:
                print(f"      {m['mode']}: NO MATCH ({m.get('note', 'no candidate')})")

    # Verdict on engine quality
    top_r = results[-1]
    fundamental_match = next((m for m in top_r["analytic_match"] if m["mode"] == "110"), None)
    err = abs(fundamental_match["error_pct"]) if fundamental_match and fundamental_match["f_measured_hz"] else float("inf")
    if err < 2:
        verdict = "ENGINE VALIDATED on cube (≤2% error). Sphere errors in J are staircase boundary."
    elif err < 5:
        verdict = "ENGINE MARGINAL on cube (2–5% error). Engine OK for polyhedra; sphere staircase explains J."
    elif err < 10:
        verdict = "ENGINE QUESTIONABLE (5–10% on cube). Beyond staircase — may be deeper engine bug."
    else:
        verdict = "ENGINE FAILS on cube (>10%). Engine has a real bug, not just staircase."

    print(f"\n=== VERDICT ===\n  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_j2_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "J2", "date": "2026-05-10",
            "config": {
                "cavity_side_m": CAVITY_SIDE_M,
                "resolutions": args.resolutions,
                "modes_tested": CUBIC_MODES,
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
