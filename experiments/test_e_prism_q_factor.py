"""TEST E — Prism Q-factor characterization for filter-bank architecture.

Tests whether N-fold prism cavities (7, 11, 13 fold) function as narrow-band
frequency filters by characterizing their resonance Q-factors.

Method:
  1. Single prism cavity at 128^3 (full resolution per cavity).
  2. Drive with Gaussian impulse — broadband, excites all modes.
  3. Sample readout time series at multiple positions inside cavity.
  4. FFT readout → power spectrum.
  5. Find spectral peaks above noise floor.
  6. For each peak, measure FWHM (3dB-down width).
  7. Q = f_peak / FWHM.

If Q is high (>50), prisms are usable as filter-bank elements.
If Q is low (<10), spectrum is too broad — filtering would be lossy/leaky.

Output: results_test_e/test_e_results.json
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
    injection_gaussian,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
PRISMS = ["prism_7fold", "prism_11fold", "prism_13fold"]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 4000
SAMPLE_EVERY = 2

# Drive at fundamental — Gaussian envelope makes it broadband enough to
# excite many modes (the wider the envelope, the narrower the spectrum;
# the narrower the envelope, the broader the spectrum).
DRIVE_FREQ = F_FUNDAMENTAL

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_e")
os.makedirs(OUT_DIR, exist_ok=True)


def load_geometry(shape_name):
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape_name], dtype=float)
    max_norm = max(np.linalg.norm(v) for v in verts)
    verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def find_peaks_with_q(freqs, power, noise_floor_db=-40, min_sep_hz=5e7):
    """Find peaks above noise floor and measure each peak's FWHM/Q."""
    power = np.asarray(power)
    freqs = np.asarray(freqs)
    if power.max() <= 0:
        return []

    db = 10 * np.log10(power / power.max() + 1e-30)
    above = db > noise_floor_db
    is_peak = (power[1:-1] > power[:-2]) & (power[1:-1] > power[2:]) & above[1:-1]
    candidate_idx = np.where(is_peak)[0] + 1
    candidate_idx = sorted(candidate_idx, key=lambda i: -power[i])

    accepted = []
    for c in candidate_idx:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
    accepted = sorted(accepted)

    results = []
    for idx in accepted:
        f_peak = freqs[idx]
        p_peak = power[idx]
        half_p = p_peak / 2.0  # 3 dB down

        left = idx
        while left > 0 and power[left] > half_p:
            left -= 1
        right = idx
        while right < len(power) - 1 and power[right] > half_p:
            right += 1

        if right > left:
            f_left = freqs[left]
            f_right = freqs[right]
            fwhm = f_right - f_left
            q = f_peak / fwhm if fwhm > 0 else float("inf")
        else:
            fwhm = 0
            q = float("inf")

        results.append({
            "f_peak_hz": float(f_peak),
            "f_peak_normalized": float(f_peak / F_FUNDAMENTAL),
            "power_db_below_max": float(db[idx]),
            "fwhm_hz": float(fwhm),
            "Q": float(q),
        })

    return results


def run_prism(shape_name):
    print(f"\n=== {shape_name} ===")
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_geometry(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    print(f"  interior cells: {n_int}, R_cells={R_CELLS}, drive={DRIVE_FREQ/1e9:.3f} GHz")

    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    sample_points = {}
    sample_points["axis_center"] = center
    sample_points["axis_quarter"] = (center[0], center[1], center[2] + R_CELLS // 2)
    sample_points["off_axis"] = (center[0] + R_CELLS // 2, center[1], center[2])
    for vname, pos in list(vtx_pos.items())[:3]:
        sample_points[f"vertex_{vname}"] = pos

    series = {name: [] for name in sample_points}

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        source_val = injection_gaussian(t, DRIVE_FREQ)

        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += source_val

        sim.step()

        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in sample_points.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                series[name].append(sim.field_magnitude_at(vx, vy, vz))

    elapsed = time.monotonic() - t0
    print(f"  wall: {elapsed:.1f}s")

    # FFT each readout point and find peaks/Q
    sample_dt = sim.dt * SAMPLE_EVERY
    fs = 1.0 / sample_dt
    per_point_results = {}

    all_peaks_combined = {}  # f_peak (rounded) -> list of Q values across points

    for name, sig_list in series.items():
        sig = np.array(sig_list, dtype=np.float64)
        # Skip the initial transient (first 25%) so we measure ringing not driving
        skip = len(sig) // 4
        sig = sig[skip:]
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_peaks_with_q(freqs, spec, noise_floor_db=-30, min_sep_hz=5e7)
        per_point_results[name] = {
            "n_peaks": len(peaks),
            "top_peaks": peaks[:10],
        }
        for p in peaks:
            f_round = round(p["f_peak_hz"] / 1e7) * 1e7  # 10 MHz bins for grouping
            all_peaks_combined.setdefault(f_round, []).append(p["Q"])

    # Aggregate Q stats across readout points (modes seen by multiple = real)
    aggregated_modes = []
    for f, qs in sorted(all_peaks_combined.items()):
        if len(qs) >= 2:  # mode confirmed by >= 2 readout positions
            aggregated_modes.append({
                "f_peak_hz": f,
                "f_peak_normalized": f / F_FUNDAMENTAL,
                "n_readouts_seeing_mode": len(qs),
                "Q_min": min(qs),
                "Q_max": max(qs),
                "Q_mean": sum(qs) / len(qs),
            })
    aggregated_modes.sort(key=lambda x: x["f_peak_hz"])

    if aggregated_modes:
        q_means = [m["Q_mean"] for m in aggregated_modes]
        print(f"  {len(aggregated_modes)} confirmed modes")
        print(f"  Q range: {min(q_means):.1f} – {max(q_means):.1f}, median {sorted(q_means)[len(q_means)//2]:.1f}")
    else:
        print(f"  No multi-readout-confirmed modes found")

    return {
        "shape": shape_name,
        "wall_time_s": elapsed,
        "interior_cells": n_int,
        "drive_freq_hz": DRIVE_FREQ,
        "sample_rate_hz": fs,
        "per_readout_point": per_point_results,
        "confirmed_modes": aggregated_modes,
    }


def main():
    print(f"TEST E — Prism Q-factor characterization at {NX}^3")
    print(f"  Prisms: {PRISMS}")
    print(f"  Drive: Gaussian impulse at {DRIVE_FREQ/1e9:.3f} GHz")

    results = []
    for shape in PRISMS:
        results.append(run_prism(shape))

    print("\n=== SUMMARY: Q-factor per prism ===")
    print(f"{'shape':<20}{'n_modes':<10}{'Q_min':<10}{'Q_max':<10}{'Q_median':<12}")
    for r in results:
        modes = r["confirmed_modes"]
        if modes:
            qs = [m["Q_mean"] for m in modes]
            qs_sorted = sorted(qs)
            print(f"{r['shape']:<20}{len(modes):<10}{min(qs):<10.1f}{max(qs):<10.1f}{qs_sorted[len(qs)//2]:<12.1f}")
        else:
            print(f"{r['shape']:<20}0         -         -         -")

    out_path = os.path.join(OUT_DIR, "test_e_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "E", "date": "2026-05-09",
            "config": {
                "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "drive_freq_hz": DRIVE_FREQ, "fundamental_hz": F_FUNDAMENTAL,
                "steps": STEPS,
                "prisms_tested": PRISMS,
            },
            "results": results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
