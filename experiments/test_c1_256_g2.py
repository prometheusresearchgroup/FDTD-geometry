"""TEST C1 — 256^3 G2 follow-up on bicone (asymptote-pinning).

Test G2 converged at 192^3:81 peaks but the peak count was still
monotonically increasing:
  64^3  -> 57 peaks
  96^3  -> 69 peaks
  128^3 -> 76 peaks
  192^3 -> 81 peaks

One more grid step (256^3) tightens the asymptote. Single run, heavy:
~2 h wall on idle Hetzner, up to 4 h under contention.

Same drive (1.125 GHz), same decoh (0.10), same shape (bicone),
same drive_mode (unison), same peak-finder thresholds as G2.
R_cells scaled with grid: 256^3 -> R = 58.

LAUNCH LAST: this is single-process heavy and shouldn't compete with
the B-suite for CPU time.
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


NX = NY = NZ = 256
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL  # = 1.125 GHz
SHAPE = "bicone"

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_c1")
os.makedirs(OUT_DIR, exist_ok=True)

SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")


def load_shape():
    with open(SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[SHAPE], dtype=float)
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


def run():
    print(f"  Initializing 256^3 sim (this takes a few seconds)...")
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape()
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())
    duty = 1.0 - DRIVE_DECOH
    print(f"  Cavity interior cells: {n_int}, N_verts: {len(vtx_names)}")

    series = {n: [] for n in vtx_names}
    t0 = time.monotonic()
    t_last_log = t0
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
            for name in vtx_names:
                vx, vy, vz = vtx_pos[name]
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                series[name].append(sim.field_magnitude_at(vx, vy, vz))
        now = time.monotonic()
        if now - t_last_log > 120:  # log every 2 min
            frac = (step + 1) / STEPS
            eta_s = (now - t0) * (1.0 - frac) / max(frac, 1e-9)
            print(f"  step {step+1}/{STEPS}  elapsed {now-t0:.0f}s  ETA {eta_s:.0f}s")
            t_last_log = now
    elapsed = time.monotonic() - t0
    print(f"  Sim done in {elapsed:.0f}s")

    sample_dt = sim.dt * SAMPLE_EVERY
    all_peak_freqs = []
    rms_per = []
    per_vtx_peaks = {}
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
        per_vtx_peaks[name] = peaks
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)
    n_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    return {
        "shape": SHAPE,
        "grid": NX,
        "R_cells": R_CELLS,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "n_vertices": len(vtx_names),
        "rms_per_vertex_sorted": sorted(rms_per),
        "per_vertex_peaks": per_vtx_peaks,
    }


def main():
    print(f"TEST C1 — 256^3 G2 follow-up on bicone")
    print(f"  Grid: {NX}^3  R_cells={R_CELLS}  DX={DX:.4e} m")
    print(f"  Drive: freq={DRIVE_FREQ/1e9:.3f} GHz, decoh={DRIVE_DECOH}, unison")
    print(f"  Steps: {STEPS}  Sample_every: {SAMPLE_EVERY}")
    print()
    t0 = time.monotonic()
    r = run()
    print(f"\n=== RESULT ===")
    print(f"  n_unique_peaks_100mhz_bins (256^3): {r['n_unique_peaks_100mhz_bins']}")
    print(f"  vs G2 sequence: 64->57, 96->69, 128->76, 192->81")
    print(f"  wall_time: {r['wall_time_s']:.0f}s ({r['wall_time_s']/3600:.2f} h)")

    # Convergence assessment
    g2_history = {64: 57, 96: 69, 128: 76, 192: 81}
    c1_count = r["n_unique_peaks_100mhz_bins"]
    delta_192 = c1_count - 81
    print(f"\n=== CONVERGENCE ASSESSMENT ===")
    print(f"  delta from 192^3: {delta_192:+d} peaks")
    if -1 <= delta_192 <= 3:
        verdict = f"ASYMPTOTE PINNED — 256^3 = {c1_count} consistent with 192^3 = 81"
    elif delta_192 > 5:
        verdict = f"NOT YET CONVERGED — 256^3 = {c1_count} is {delta_192} more than 192^3; try 384^3"
    elif delta_192 < -1:
        verdict = f"REGRESSION — 256^3 = {c1_count} fewer than 192^3; peak-finder artifact?"
    else:
        verdict = f"NEAR-CONVERGED — delta {delta_192}"
    print(f"  {verdict}")

    out_path = os.path.join(OUT_DIR, "test_c1_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "C1", "date": "2026-05-11",
            "config": {
                "shape": SHAPE,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "DX": DX, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "drive_mode": "unison",
            },
            "g2_history": g2_history,
            "result": r,
            "verdict": verdict,
            "total_wall_time_s": time.monotonic() - t0,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
