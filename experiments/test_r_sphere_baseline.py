"""TEST R — Sphere baseline (control for Patent 7 vertex-count claim).

Patent 7 / white paper §4.3 claims fingerprint distinguishability scales
linearly with vertex count at ~1 unit/vertex. Test R provides the null
hypothesis: a sphere (zero vertices, smooth surface) with N readout
points placed AT THE SAME RELATIVE POSITIONS as a bicone's 10 vertices.
If the sphere produces a similar peak count as bicone under the same
drive, then "vertex" structure is irrelevant and the claim is really
about readout-point count, not cavity geometry.

Protocol:
  - Sphere PEC cavity at R_cells=29 (matches F-2 bicone size).
  - Drive at 0.75 × sphere fundamental (TM_011 ≈ 2.62 GHz at R=0.05m).
  - 10 readout points at bicone-vertex relative positions (apex axis ±R,
    8 equatorial points at unit radius), with F-2's 3-source-point drive.
  - Compute n_unique_peaks_100mhz_bins.

Compare to F-2 bicone result (~76 peaks at decoh=0.10) and Test K2
bicone result (rank=10/10).

If sphere gives:
  - ~80 peaks: vertex structure irrelevant; readout count drives
    distinguishability. Patent 7 linear-scaling claim weakens.
  - ~30-50 peaks: bicone has some genuine geometry advantage.
  - <10 peaks: sphere cavity weakly excited at this drive frequency
    (test inconclusive — drive frequency mismatch).

1 run at 128³, ~150s under contention.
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
    injection_pulsed_ft,
)


NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

# Sphere TM_011 analytic: f = c * α₁₁ / (2π R), α₁₁ ≈ 2.7437
F_SPHERE_FUNDAMENTAL = C_LIGHT * 2.7437 / (2 * math.pi * CAVITY_RADIUS_M)
DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_SPHERE_FUNDAMENTAL  # ~1.97 GHz

# Bicone-vertex relative positions: ±z apexes + 8 equatorial points
BICONE_RELATIVE_POSITIONS = [
    (0, 0, 1.0), (0, 0, -1.0),
    (1, 0, 0), (0.70711, 0.70711, 0), (0, 1, 0), (-0.70711, 0.70711, 0),
    (-1, 0, 0), (-0.70711, -0.70711, 0), (0, -1, 0), (0.70711, -0.70711, 0),
]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_r")
os.makedirs(OUT_DIR, exist_ok=True)


def build_spherical_cavity(sim, center_xyz, radius_cells, wall_cells=2):
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    coords[0] -= cx; coords[1] -= cy; coords[2] -= cz
    r2 = coords[0] ** 2 + coords[1] ** 2 + coords[2] ** 2
    inside_outer = r2 <= (radius_cells + wall_cells) ** 2
    inside_inner = r2 <= radius_cells ** 2
    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask, int(inside_inner.sum())


def find_top_peaks(spec, freqs, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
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
    return [{"freq_hz": float(freqs[i]), "amp": float(np.sqrt(spec[i]))} for i in accepted]


def run_sphere_with_readouts(n_readouts):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    interior, walls, n_int = build_spherical_cavity(sim, center, R_CELLS)

    # Place readout points at bicone-relative positions, scaled by 0.85 inside cavity
    frac = 0.85
    readouts = {}
    rel_positions = BICONE_RELATIVE_POSITIONS[:n_readouts]
    for i, v in enumerate(rel_positions):
        rx = int(center[0] + v[0] * R_CELLS * frac)
        ry = int(center[1] + v[1] * R_CELLS * frac)
        rz = int(center[2] + v[2] * R_CELLS * frac)
        rx = max(0, min(NX - 1, rx)); ry = max(0, min(NY - 1, ry)); rz = max(0, min(NZ - 1, rz))
        readouts[f"rdt_{i:02d}"] = (rx, ry, rz)

    series = {n: [] for n in readouts}
    duty = 1.0 - DRIVE_DECOH

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        for k in range(3):
            ang = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(ang))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(ang))
            sz = center[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in readouts.items():
                series[name].append(sim.field_magnitude_at(vx, vy, vz))
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY
    all_peak_freqs = []
    rms_per = []
    for name, ts in series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        rms_per.append(float(np.sqrt(np.mean(sig ** 2))))
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(spec, freqs, top_n=10)
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)
    n_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    # Spectrum independence — same protocol as K2
    n_bins = 200
    spec_matrix = []
    for name, ts in series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            spec_matrix.append(np.zeros(n_bins))
            continue
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum() for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)
    spec_matrix = np.array(spec_matrix)
    N = len(readouts)
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms
    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_5 = int(np.sum(sv > 0.05 * sv_max))
    cos_sim = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
    else:
        mean_cos = 0.0

    return {
        "n_readouts": n_readouts,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "rms_per_readout": rms_per,
        "singular_values": sv.tolist(),
        "effective_rank_5pct": eff_rank_5,
        "rank_ratio_5pct": eff_rank_5 / N,
        "mean_offdiag_cosine_sim": mean_cos,
    }


def main():
    print(f"TEST R — Sphere baseline (control for vertex-count claim)")
    print(f"  Sphere R_cells={R_CELLS}, drive {DRIVE_FREQ/1e9:.2f} GHz "
          f"(0.75 × sphere fundamental {F_SPHERE_FUNDAMENTAL/1e9:.2f} GHz)")
    print()

    results = []
    for nr in [4, 6, 10]:
        print(f"  Running with {nr} readout points (bicone-relative positions)...")
        r = run_sphere_with_readouts(nr)
        results.append(r)
        print(f"    interior={r['interior_cells']}, wall={r['wall_time_s']:.0f}s")
        print(f"    n_unique_peaks={r['n_unique_peaks_100mhz_bins']}  "
              f"rank/N (5%)={r['rank_ratio_5pct']:.2f}  "
              f"mean cos sim={r['mean_offdiag_cosine_sim']:.3f}")

    print(f"\n=== COMPARISON TO BICONE ===")
    print(f"  Bicone (F-2, K2): n_unique_peaks=76, rank=10/10=100%, mean cos=0.50")
    sphere10 = next((r for r in results if r["n_readouts"] == 10), None)
    if sphere10:
        print(f"  Sphere (10 rdt): n_unique_peaks={sphere10['n_unique_peaks_100mhz_bins']}, "
              f"rank/N (5%)={sphere10['rank_ratio_5pct']:.2f}, mean cos={sphere10['mean_offdiag_cosine_sim']:.3f}")

        n_sphere = sphere10["n_unique_peaks_100mhz_bins"]
        if n_sphere >= 60:
            verdict = "VERTEX STRUCTURE WEAKLY DISTINCT — sphere with 10 readouts gives comparable peaks; geometry-vs-readout-count claim is muddied"
        elif n_sphere >= 20:
            verdict = "PARTIAL VERTEX EFFECT — sphere gives fewer peaks than bicone but more than naive baseline"
        else:
            verdict = "STRONG VERTEX EFFECT — sphere produces few peaks, polyhedron geometry matters"
        print(f"\n  VERDICT: {verdict}")
    else:
        verdict = "INDETERMINATE"

    out_path = os.path.join(OUT_DIR, "test_r_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "R", "date": "2026-05-10",
            "config": {
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "sphere_fundamental_hz": F_SPHERE_FUNDAMENTAL,
                "readout_positions": "bicone_relative",
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
