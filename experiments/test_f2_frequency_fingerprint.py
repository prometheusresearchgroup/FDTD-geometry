"""TEST F-2 — Frequency fingerprint readout (paradigm pivot from on/off ratio).

PRE-REGISTERED PREDICTIONS (per Test Description First protocol):
  H1: Each (shape, decoh, freq) input produces a spectral fingerprint with
      multiple distinguishable peaks per vertex (>3 peaks above noise floor)
  H2: Fingerprints are distinguishable across input conditions (configs that
      differ in shape, decoh, or freq produce visibly different fingerprints)
  H3: Bicone's 3 vertex classes (apex/apex/equator) produce 3 distinct
      fingerprints — confirming the natural symmetry-class structure
  H4: bicone_asymmetric breaks the apex degeneracy and produces 3 fully
      independent fingerprints (not 2-degenerate-1)
  H5: Information density per cavity (entropy of fingerprint distribution)
      exceeds binary on/off (~3 bits) by 10× or more

Candidates: bicone, bicone_asymmetric, trigonal_pyramidal, octahedron, square_planar
Sweep: 5 shapes x 5 decoh x 3 freq = 75 runs at 128^3 (~100 min total)

Output: results_test_f2/test_f2_results.json
- per-vertex E-field time series (after transient)
- per-vertex FFT spectrum (frequency, amplitude, phase)
- top 10 spectral peaks per vertex per config
- fingerprint distinguishability matrix (pairwise distance between configs)
- information density estimate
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
    get_octahedron_faces,
    build_polyhedral_cavity, get_vertex_positions,
    injection_pulsed_ft,
)


SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")
CANDIDATES = ["bicone", "bicone_asymmetric", "trigonal_pyramidal",
              "octahedron", "square_planar"]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2  # finer sampling for FFT resolution

DECOH_LEVELS = [0.10, 0.30, 0.50, 0.70, 0.90]
DRIVE_FREQS = [F_FUNDAMENTAL * 0.75, F_FUNDAMENTAL * 1.0, F_FUNDAMENTAL * 1.5]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_f2")
os.makedirs(OUT_DIR, exist_ok=True)


def load_shape(shape_name):
    if shape_name == "octahedron":
        return get_octahedron_faces()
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
    """Return top N spectral peaks above noise floor."""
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


def run_single(shape_name, decoh, freq):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)

    vtx_series = {name: [] for name in vtx_pos}
    duty = 1.0 - decoh

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, freq, duty=duty)
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
            sz = center[2]
            sx = max(1, min(NX-2, sx)); sy = max(1, min(NY-2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(NX-1, vx)); vy = max(0, min(NY-1, vy)); vz = max(0, min(NZ-1, vz))
                vtx_series[name].append(sim.field_magnitude_at(vx, vy, vz))

    elapsed = time.monotonic() - t0

    # Compute spectral fingerprint per vertex (FFT of post-transient half)
    sample_dt = sim.dt * SAMPLE_EVERY
    per_vertex = {}
    for name, ts in vtx_series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2  # discard transient half
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        sig = sig - np.mean(sig)
        sig = sig * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(freqs, spec, top_n=10)

        rms = float(np.sqrt(np.mean(np.array(ts[skip:]) ** 2)))

        per_vertex[name] = {
            "rms_amplitude": rms,
            "n_significant_peaks": len(peaks),
            "top_peaks": peaks,
            "spectral_centroid_hz": float(np.sum(freqs * spec) / max(np.sum(spec), 1e-30)),
            "total_spectral_power": float(np.sum(spec)),
        }

    # Aggregate fingerprint metrics
    all_peaks_freqs = []
    for v in per_vertex.values():
        all_peaks_freqs.extend([p["freq_hz"] for p in v["top_peaks"]])
    n_unique_peaks = len(set(round(f / 1e8) for f in all_peaks_freqs))  # unique to 100 MHz

    rms_values = [v["rms_amplitude"] for v in per_vertex.values()]
    on_off = max(rms_values) / max(min([v for v in rms_values if v > 1e-15], default=1), 1e-30) \
             if rms_values else 0

    return {
        "shape": shape_name,
        "decoh": decoh,
        "duty": duty,
        "freq_hz": freq,
        "freq_normalized": freq / F_FUNDAMENTAL,
        "n_vertices": len(per_vertex),
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "per_vertex_fingerprint": per_vertex,
        "n_unique_peaks_100mhz_bins": n_unique_peaks,
        "on_off_ratio_legacy": on_off,
    }


def fingerprint_distance(fp_a, fp_b):
    """Compute distance between two fingerprints (sum of vertex-wise spectral L2)."""
    total = 0.0
    common = set(fp_a["per_vertex_fingerprint"].keys()) & set(fp_b["per_vertex_fingerprint"].keys())
    for vname in common:
        a = fp_a["per_vertex_fingerprint"][vname]
        b = fp_b["per_vertex_fingerprint"][vname]
        # Compare top-peak frequencies
        af = sorted([p["freq_hz"] for p in a["top_peaks"]])
        bf = sorted([p["freq_hz"] for p in b["top_peaks"]])
        # L2 of frequency lists (pad with zeros)
        n = max(len(af), len(bf))
        af_pad = af + [0] * (n - len(af))
        bf_pad = bf + [0] * (n - len(bf))
        total += sum((x - y) ** 2 for x, y in zip(af_pad, bf_pad)) ** 0.5
    return total


def main():
    print(f"TEST F-2 — Frequency fingerprint sweep at {NX}^3, R_cells={R_CELLS}")
    print(f"  Candidates: {CANDIDATES}")
    print(f"  Sweep: {len(CANDIDATES)} x {len(DECOH_LEVELS)} x {len(DRIVE_FREQS)} = "
          f"{len(CANDIDATES)*len(DECOH_LEVELS)*len(DRIVE_FREQS)} runs")
    print()

    all_results = []
    run_count = 0
    total = len(CANDIDATES) * len(DECOH_LEVELS) * len(DRIVE_FREQS)
    for shape in CANDIDATES:
        for decoh in DECOH_LEVELS:
            for freq in DRIVE_FREQS:
                run_count += 1
                r = run_single(shape, decoh, freq)
                all_results.append(r)
                print(f"  [{run_count}/{total}] {shape:<22} decoh={decoh:.2f} f={freq/1e9:.2f}GHz  "
                      f"unique_peaks={r['n_unique_peaks_100mhz_bins']:>3}  "
                      f"({r['wall_time_s']:.0f}s)")

    # Distinguishability matrix
    print("\nComputing fingerprint distinguishability matrix...")
    n = len(all_results)
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            d = fingerprint_distance(all_results[i], all_results[j])
            dist_matrix[i, j] = dist_matrix[j, i] = d

    median_dist = float(np.median(dist_matrix[dist_matrix > 0]))
    min_dist = float(np.min(dist_matrix[dist_matrix > 0])) if (dist_matrix > 0).any() else 0
    max_dist = float(np.max(dist_matrix))

    out_path = os.path.join(OUT_DIR, "test_f2_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "F-2", "date": "2026-05-09",
            "config": {
                "grid": [NX, NY, NZ], "R_cells": R_CELLS,
                "fundamental_hz": F_FUNDAMENTAL, "steps": STEPS,
                "candidates": CANDIDATES,
                "decoh_levels": DECOH_LEVELS,
                "drive_freqs_hz": DRIVE_FREQS,
            },
            "results": all_results,
            "distinguishability": {
                "median_pairwise_distance": median_dist,
                "min_pairwise_distance": min_dist,
                "max_pairwise_distance": max_dist,
                "n_configs": n,
            },
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")
    print(f"\nDISTINGUISHABILITY: min={min_dist:.2e}, median={median_dist:.2e}, max={max_dist:.2e}")
    print(f"  (higher median = more distinguishable fingerprints across configs)")


if __name__ == "__main__":
    main()
