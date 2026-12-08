"""TEST L — Fine duty-cycle sweep around 0.5 (Patent 6 foundational claim).

F-2 saw a "dip" in unique peak count at duty=0.5 sampled at only 5 levels
(0.10, 0.30, 0.50, 0.70, 0.90). Patent 6 claims "discrete two-regime
selector." That claim needs measurement of the dip's width and shape:
is it sharp (a true two-regime structure), or smooth (a continuous
function with a minimum)?

Protocol: bicone, 1 drive frequency (0.75 × f_fundamental, the F-2 default),
sweep duty in 0.025 steps from 0.30 to 0.70 (17 levels). Same readout
protocol as F-2.

Pass criterion (for sharp two-regime claim): peak count drops within ≤0.05
of duty=0.5 and recovers within ≤0.05 on the other side. If the function
is smooth across 0.30→0.70 with a soft minimum, Patent 6's claim language
must be re-cast as "duty cycle parameter with measurable optimum at 0.5"
rather than "discrete two-regime selector."

~17 runs × 83s ≈ 24 min.
"""

import json
import math
import os
import sys
import time
import numpy as np
from scipy.spatial import ConvexHull

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
SHAPE = "bicone"

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_FREQ = 0.75 * F_FUNDAMENTAL
DUTY_LEVELS = [round(0.30 + i * 0.025, 4) for i in range(17)]  # 0.300, 0.325, ..., 0.700

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_l")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape_name], dtype=float)
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def find_top_peaks(freqs, spec, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    above = db > noise_floor_db
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & above[1:-1]
    candidate_idx = np.where(is_peak)[0] + 1
    candidate_idx = sorted(candidate_idx, key=lambda i: -spec[i])
    accepted = []
    for c in candidate_idx:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
        if len(accepted) >= top_n:
            break
    return [{"freq_hz": float(freqs[i]),
             "amplitude": float(np.sqrt(spec[i])),
             "power_db_below_max": float(db[i])}
            for i in accepted]


def run_single(decoh):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(SHAPE)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)

    vtx_series = {name: [] for name in vtx_pos}
    duty = 1.0 - decoh

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))

    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    per_vertex = {}
    all_peaks = []
    for name, ts in vtx_series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(freqs, spec, top_n=10)
        per_vertex[name] = {
            "n_peaks": len(peaks),
            "top_peaks": peaks,
            "rms": float(np.sqrt(np.mean(np.array(ts[skip:]) ** 2))),
        }
        all_peaks.extend(p["freq_hz"] for p in peaks)

    n_unique = len(set(round(f / 1e8) for f in all_peaks))

    return {
        "decoh": decoh,
        "duty": duty,
        "n_unique_peaks_100mhz_bins": n_unique,
        "wall_time_s": elapsed,
        "per_vertex": per_vertex,
    }


def main():
    print(f"TEST L — Fine duty-cycle sweep ({SHAPE}, {len(DUTY_LEVELS)} levels)")
    print(f"  Drive freq: {DRIVE_FREQ/1e9:.2f} GHz (0.75 × fundamental)")
    print(f"  Decoh range: {DUTY_LEVELS[0]} → {DUTY_LEVELS[-1]} step 0.025")
    print()

    results = []
    for d in DUTY_LEVELS:
        r = run_single(d)
        results.append(r)
        print(f"  decoh={d:.3f}  n_unique_peaks={r['n_unique_peaks_100mhz_bins']:>3}  "
              f"wall={r['wall_time_s']:.0f}s")

    # Find dip
    npks = [r["n_unique_peaks_100mhz_bins"] for r in results]
    min_idx = int(np.argmin(npks))
    min_val = npks[min_idx]
    min_decoh = results[min_idx]["decoh"]

    # FWHM of dip (width at half-min relative to baseline)
    baseline = max(npks[0], npks[-1])
    half = (baseline + min_val) / 2
    left = next((i for i in range(min_idx, -1, -1) if npks[i] >= half), 0)
    right = next((i for i in range(min_idx, len(npks)) if npks[i] >= half), len(npks) - 1)
    fwhm_decoh = results[right]["decoh"] - results[left]["decoh"]

    if fwhm_decoh <= 0.10:
        verdict = "SHARP (FWHM ≤ 0.10) — two-regime claim supported"
    elif fwhm_decoh <= 0.20:
        verdict = "MODERATE (FWHM 0.10–0.20) — soft transition, two-regime is approximate"
    else:
        verdict = "BROAD (FWHM > 0.20) — claim should be 'minimum at 0.5', not 'two regimes'"

    print(f"\n=== DIP ANALYSIS ===")
    print(f"  Dip minimum: {min_val} peaks at decoh={min_decoh}")
    print(f"  Baseline (edges): {baseline}")
    print(f"  FWHM (decoh units): {fwhm_decoh:.3f}")
    print(f"  Verdict: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_l_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "L", "date": "2026-05-10",
            "config": {
                "shape": SHAPE, "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "steps": STEPS, "drive_freq_hz": DRIVE_FREQ,
                "duty_levels": DUTY_LEVELS,
            },
            "results": results,
            "dip": {
                "min_value": min_val, "min_decoh": min_decoh,
                "baseline": baseline, "fwhm_decoh": fwhm_decoh,
            },
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
