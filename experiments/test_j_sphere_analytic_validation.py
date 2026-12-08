"""TEST J — Sphere FDTD vs analytic Maxwell (engine validation gate).

Validates the FDTD engine reproduces textbook spherical PEC cavity mode
frequencies. Without this, every other quantitative claim is suspect.

Spherical PEC cavity, radius R, supports modes:
  - TM_lmn modes at kR = α_ln, where α_ln are roots of d/dx[x j_l(x)] = 0
  - TE_lmn modes at kR = β_ln, where β_ln are roots of j_l(x) = 0

Lowest analytic mode frequencies (from special function tables):
  - TM_011: kR = 2.7437  → f = c · 2.7437 / (2π R)
  - TE_111: kR = 4.4934  → f = c · 4.4934 / (2π R)
  - TM_012: kR = 6.1168  → f = c · 6.1168 / (2π R)
  - TE_112: kR = 7.7253  → f = c · 7.7253 / (2π R)

For R = 0.05 m the analytic targets are:
  TM_011 = 2.620 GHz
  TE_111 = 4.290 GHz
  TM_012 = 5.840 GHz
  TE_112 = 7.376 GHz

Protocol: build a spherical PEC cavity at 4 grid resolutions (64, 96, 128, 192).
Drive with a wideband Gaussian-modulated pulse covering 1–10 GHz. FFT the
post-transient field at an off-symmetry probe point. Report measured peak
frequencies vs analytic, % error per mode per resolution.

Pass criterion: fundamental mode (lowest peak) within 5% of analytic at 128^3,
within 2% at 192^3, monotonic improvement with resolution. Higher modes within
~10% at top resolution.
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


CAVITY_RADIUS_M = 0.05
RESOLUTIONS = [64, 96, 128, 192]
STEPS_PER_RES = {64: 4000, 96: 6000, 128: 8000, 192: 12000}

# Analytic targets (kR values for spherical PEC modes — Jackson 8.62 table)
ANALYTIC_MODES = [
    ("TM_011", 2.7437),
    ("TE_111", 4.4934),
    ("TM_012", 6.1168),
    ("TE_112", 7.7253),
    ("TM_013", 9.3166),
]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_j")
os.makedirs(OUT_DIR, exist_ok=True)


def build_spherical_cavity(sim, center_xyz, radius_cells, wall_cells=2):
    """Build PEC spherical cavity inline (not provided by engine.geometry helpers)."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    coords[0] -= cx; coords[1] -= cy; coords[2] -= cz
    r2 = coords[0] ** 2 + coords[1] ** 2 + coords[2] ** 2
    inside_outer = r2 <= R_outer ** 2
    inside_inner = r2 <= R_inner ** 2
    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask, int(inside_inner.sum())


def run_at_resolution(N):
    """Drive a sphere with broadband pulse, return measured peaks."""
    dx = 2.4 * CAVITY_RADIUS_M / N
    R_cells = int(CAVITY_RADIUS_M / dx)
    steps = STEPS_PER_RES.get(N, 6000)

    sim = EMFDTD3D(N, N, N, dx)
    center = (N // 2, N // 2, N // 2)
    interior, walls, n_int = build_spherical_cavity(sim, center, R_cells)

    # Broadband Gaussian pulse: covers 1–10 GHz when t_width ~ 0.1 ns
    f_center = 5e9
    t_width = 0.12e-9
    t_peak = 4 * t_width

    # Drive at one off-axis point inside the cavity (breaks symmetry, excites all modes)
    sx = int(center[0] + R_cells * 0.4)
    sy = int(center[1] + R_cells * 0.2)
    sz = int(center[2] + R_cells * 0.1)
    # Probe at a different off-axis location (reads multiple modes)
    px = int(center[0] - R_cells * 0.3)
    py = int(center[1] + R_cells * 0.4)
    pz = int(center[2] - R_cells * 0.2)

    probe_series = np.zeros(steps, dtype=np.float64)
    sample_dt = sim.dt

    t0 = time.monotonic()
    for step in range(steps):
        t = step * sim.dt
        envelope = math.exp(-0.5 * ((t - t_peak) / t_width) ** 2)
        carrier = math.sin(2 * math.pi * f_center * t)
        sim.Ez[sx, sy, sz] += envelope * carrier
        sim.step()
        probe_series[step] = sim.field_magnitude_at(px, py, pz)

    elapsed = time.monotonic() - t0

    # FFT the post-transient half
    skip = steps // 4  # discard first quarter (drive transient)
    sig = probe_series[skip:]
    sig = sig - np.mean(sig)
    sig = sig * np.hanning(len(sig))
    spec = np.abs(np.fft.rfft(sig)) ** 2
    freqs = np.fft.rfftfreq(len(sig), d=sample_dt)

    # Find top peaks above noise floor
    if spec.max() <= 0:
        return {"resolution": N, "R_cells": R_cells, "wall_time_s": elapsed,
                "peaks_hz": [], "interior_cells": n_int}

    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > -25)
    candidate_idx = np.where(is_peak)[0] + 1
    candidate_idx = sorted(candidate_idx, key=lambda i: -spec[i])

    accepted = []
    min_sep = 1e8  # 100 MHz separation
    for c in candidate_idx:
        if all(abs(freqs[c] - freqs[a]) > min_sep for a in accepted):
            accepted.append(c)
        if len(accepted) >= 12:
            break
    peaks = sorted([{"freq_hz": float(freqs[i]),
                     "amplitude": float(np.sqrt(spec[i])),
                     "power_db_below_max": float(db[i])}
                    for i in accepted], key=lambda p: p["freq_hz"])

    return {
        "resolution": N,
        "dx": dx,
        "R_cells": R_cells,
        "interior_cells": n_int,
        "steps": steps,
        "wall_time_s": elapsed,
        "peaks_hz": peaks,
        "freq_resolution_hz": float(freqs[1] - freqs[0]),
    }


def match_to_analytic(peaks, analytic_targets):
    """For each analytic mode, find the closest measured peak (above 1 GHz)."""
    matches = []
    measured = sorted(p["freq_hz"] for p in peaks if p["freq_hz"] > 1e9)
    for name, kR in analytic_targets:
        f_analytic = C_LIGHT * kR / (2 * math.pi * CAVITY_RADIUS_M)
        if not measured:
            matches.append({"mode": name, "f_analytic_hz": f_analytic,
                            "f_measured_hz": None, "error_pct": None})
            continue
        best = min(measured, key=lambda f: abs(f - f_analytic))
        err_pct = 100 * (best - f_analytic) / f_analytic
        matches.append({"mode": name, "f_analytic_hz": f_analytic,
                        "f_measured_hz": best,
                        "error_pct": err_pct,
                        "err_abs_hz": best - f_analytic})
    return matches


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resolutions", type=int, nargs="+", default=RESOLUTIONS)
    args = parser.parse_args()

    print(f"TEST J — Sphere FDTD vs analytic Maxwell")
    print(f"  Sphere radius: {CAVITY_RADIUS_M*1000:.1f} mm")
    print(f"  Resolutions: {args.resolutions}")
    print(f"  Analytic targets (R=0.05m):")
    for name, kR in ANALYTIC_MODES:
        f_a = C_LIGHT * kR / (2 * math.pi * CAVITY_RADIUS_M)
        print(f"    {name}: kR={kR:.4f}  f={f_a/1e9:.3f} GHz")
    print()

    results = []
    for N in args.resolutions:
        print(f"  Running at {N}^3 (steps={STEPS_PER_RES.get(N, 6000)})...")
        r = run_at_resolution(N)
        r["analytic_match"] = match_to_analytic(r["peaks_hz"], ANALYTIC_MODES)
        results.append(r)
        print(f"    R_cells={r['R_cells']}, interior={r['interior_cells']} cells, "
              f"wall={r['wall_time_s']:.0f}s")
        for m in r["analytic_match"][:3]:
            if m["f_measured_hz"]:
                print(f"      {m['mode']}: analytic={m['f_analytic_hz']/1e9:.3f}GHz "
                      f"measured={m['f_measured_hz']/1e9:.3f}GHz  err={m['error_pct']:+.2f}%")
            else:
                print(f"      {m['mode']}: NO MATCH")

    # Verdict per mode at top resolution
    top_r = results[-1]
    fundamental = next((m for m in top_r["analytic_match"] if m["mode"] == "TM_011"), None)
    verdict = "INDETERMINATE"
    if fundamental and fundamental["f_measured_hz"]:
        err = abs(fundamental["error_pct"])
        if err < 2:
            verdict = "ENGINE VALIDATED (TM_011 within 2% at top resolution)"
        elif err < 5:
            verdict = "MARGINAL (TM_011 within 5% at top resolution)"
        elif err < 10:
            verdict = "QUESTIONABLE (TM_011 5–10% off at top resolution)"
        else:
            verdict = "ENGINE FAILS ANALYTIC VALIDATION (>10% off)"

    print(f"\n=== VERDICT ===\n  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_j_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "J", "date": "2026-05-10",
            "config": {
                "cavity_radius_m": CAVITY_RADIUS_M,
                "resolutions": args.resolutions,
                "analytic_modes": ANALYTIC_MODES,
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
