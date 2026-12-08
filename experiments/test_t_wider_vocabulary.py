"""TEST T — Wider primitive vocabulary scan (Patent 5 expansion).

F-2 / K2 only tested 5 candidate shapes (bicone, octahedron, trig_pyr,
sq_planar, bicone_asymmetric). cipher_candidate_verts.json has 6 more
shapes from the cipher dimensional analysis that were never tested under
the F-2/K2 protocol:

  prism_7fold       (14 verts)
  prism_11fold      (22 verts)
  prism_13fold      (26 verts)
  antiprism_8fold   (16 verts)
  dipyramid_12fold  (14 verts)
  120cell           (56 verts)

If any of these have full effective rank under F-2 drive, Patent 5's
vocabulary expands. The 120cell in particular is interesting — F-2's
cipher dimensional analysis claimed it has 1200 peaks, but that was a
different metric, never validated under K2 protocol.

Also: with 7 shapes (bicone, octahedron, plus the 6 here, ranging from
4 to 56 vertices), Patent 7's "1 unit per vertex" linear scaling claim
gets a real fit, not the 4-point fragility we have now.

Protocol: F-2 drive (decoh=0.10, freq=0.75 × f_fundamental, 3-source-
point) on each shape. Compute n_unique_peaks_100mhz_bins, vertex spectrum
matrix, SVD → effective rank, mean cosine similarity between vertices.

6 shapes × ~150s each = ~15 min wall under contention. The 120cell
might be slower due to higher vertex count (more readouts + larger SVD).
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
CANDIDATES = [
    "prism_7fold", "prism_11fold", "prism_13fold",
    "antiprism_8fold", "dipyramid_12fold", "120cell",
]

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_t")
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


def run_shape(shape_name):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())
    duty = 1.0 - DRIVE_DECOH

    series = {n: [] for n in vtx_names}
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
            for name in vtx_names:
                vx, vy, vz = vtx_pos[name]
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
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
    N = len(vtx_names)
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms
    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_5 = int(np.sum(sv > 0.05 * sv_max))
    eff_rank_1 = int(np.sum(sv > 0.01 * sv_max))
    cos_sim = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
    else:
        mean_cos = 0.0

    # Effective vertex count: count vertices with RMS > 1% of max RMS
    if rms_per:
        max_rms = max(rms_per)
        n_effective = sum(1 for r in rms_per if r > 0.01 * max_rms)
    else:
        n_effective = 0

    return {
        "shape": shape_name,
        "n_vertices_nominal": N,
        "n_vertices_effective": n_effective,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "rms_per_vertex_sorted": sorted(rms_per),
        "rms_dynamic_range_dB": 20 * math.log10(max(rms_per) / max(min(rms_per), 1e-30)) if rms_per and min(rms_per) > 0 else float("inf"),
        "singular_values": sv.tolist(),
        "effective_rank_1pct": eff_rank_1,
        "effective_rank_5pct": eff_rank_5,
        "rank_ratio_5pct": eff_rank_5 / N,
        "mean_offdiag_cosine_sim": mean_cos,
    }


def main():
    print(f"TEST T — Wider primitive vocabulary scan")
    print(f"  Shapes: {CANDIDATES}")
    print(f"  Drive: F-2 protocol, decoh={DRIVE_DECOH}, freq={DRIVE_FREQ/1e9:.2f} GHz")
    print()

    results = []
    for shape in CANDIDATES:
        print(f"  Running {shape}...")
        r = run_shape(shape)
        results.append(r)
        N = r["n_vertices_nominal"]
        Neff = r["n_vertices_effective"]
        print(f"    N_nominal={N}, N_effective={Neff}, wall={r['wall_time_s']:.0f}s")
        print(f"    n_unique_peaks={r['n_unique_peaks_100mhz_bins']}, "
              f"rank/N (5%)={r['rank_ratio_5pct']:.2f}, "
              f"mean cos={r['mean_offdiag_cosine_sim']:.3f}")
        print(f"    SVs (top 5): {[f'{s:.3f}' for s in r['singular_values'][:5]]}")
        print(f"    RMS dynamic range: {r['rms_dynamic_range_dB']:.1f} dB")

    # Linear scaling check (combine T data with K2 results for bicone, octahedron)
    print(f"\n=== LINEAR SCALING ANALYSIS (Patent 7) ===")
    # Reference points from K2 + Test F-2:
    print("  Reference (K2 + F-2):")
    print("    bicone:     N_eff=10, fp_dist=10.0, ratio=1.00/vert")
    print("    octahedron: N_eff= 6, fp_dist= 7.6, ratio=1.27/vert")
    print()
    print("  Test T results:")
    print(f"  {'shape':<22} {'N_eff':>5}  {'rank/N':>7}  {'meanCos':>8}  {'unique_peaks':>13}")
    for r in results:
        print(f"  {r['shape']:<22} {r['n_vertices_effective']:>5}  "
              f"{r['rank_ratio_5pct']:>6.2f}  {r['mean_offdiag_cosine_sim']:>8.3f}  "
              f"{r['n_unique_peaks_100mhz_bins']:>13}")

    # Verdicts per shape
    print(f"\n=== PER-SHAPE VERDICTS ===")
    for r in results:
        N = r["n_vertices_nominal"]
        Neff = r["n_vertices_effective"]
        ratio = r["rank_ratio_5pct"]
        if Neff < 0.5 * N:
            v = f"DEGENERATE — only {Neff}/{N} vertices have signal"
        elif ratio < 0.5:
            v = f"VERTEX-CORRELATED — rank {r['effective_rank_5pct']}/{N} only"
        elif ratio >= 0.75:
            v = f"GOOD CANDIDATE — rank ≥75% under F-2 drive"
        else:
            v = f"PARTIAL — rank {100*ratio:.0f}%"
        print(f"  {r['shape']:<22} {v}")

    out_path = os.path.join(OUT_DIR, "test_t_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "T", "date": "2026-05-10",
            "config": {
                "candidates": CANDIDATES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
            },
            "results": results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
