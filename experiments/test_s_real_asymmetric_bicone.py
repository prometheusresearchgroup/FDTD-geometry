"""TEST S — Real asymmetric bicone vs symmetric (resolves data bug).

cipher_candidate_verts.json's "bicone_asymmetric" was discovered to be
literally identical to "bicone" (Test K diagonal energies matched to 8
decimal places). F-2's "bicone_asymmetric is a 5D specialist with 2.25×
boost" claim was a misattribution.

We added a TRUE asymmetric bicone to the JSON as `bicone_asymmetric_real`:
  - Top apex at z = +1.0
  - Bottom apex at z = -0.5  (asymmetric)
  - 8 equatorial points at unit radius

Test S runs F-2 + K2 protocol on this corrected shape and compares to
symmetric bicone. Question: does ASYMMETRY in the geometry actually
change the fingerprint, or are bicone vertices fundamentally redundant?

If bicone_asymmetric_real has:
  - Different rank or significantly different cos similarity → asymmetry
    matters; F-2's "bicone_asymmetric is distinct" framing has SOME
    physical basis (just not where the data was claiming)
  - Identical metrics → geometry of vertex SET matters less than vertex
    PRESENCE; both bicones are functionally the same primitive

2 shapes × ~150s = ~6 min wall under contention.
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

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_s")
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
    cos_sim = spec_norm @ spec_norm.T
    off = cos_sim[~np.eye(N, dtype=bool)]
    mean_cos = float(np.mean(np.abs(off)))

    return {
        "shape": shape_name,
        "n_vertices": N,
        "interior_cells": n_int,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "rms_per_vertex": rms_per,
        "singular_values": sv.tolist(),
        "effective_rank_5pct": eff_rank_5,
        "rank_ratio_5pct": eff_rank_5 / N,
        "mean_offdiag_cosine_sim": mean_cos,
    }


def main():
    print(f"TEST S — Real asymmetric bicone vs symmetric")
    print(f"  Comparing 'bicone' (h₁=h₂=1) vs 'bicone_asymmetric_real' (h₁=1, h₂=0.5)")
    print(f"  Drive: F-2 protocol, decoh={DRIVE_DECOH}, freq={DRIVE_FREQ/1e9:.2f} GHz")
    print()

    results = []
    for shape in ["bicone", "bicone_asymmetric_real"]:
        print(f"  Running {shape}...")
        r = run_shape(shape)
        results.append(r)
        print(f"    n_verts={r['n_vertices']}, interior={r['interior_cells']}, wall={r['wall_time_s']:.0f}s")
        print(f"    n_unique_peaks={r['n_unique_peaks_100mhz_bins']}, "
              f"rank/N (5%)={r['rank_ratio_5pct']:.2f}, "
              f"mean cos={r['mean_offdiag_cosine_sim']:.3f}")
        print(f"    SVs: {[f'{s:.3f}' for s in r['singular_values']]}")
        print(f"    RMS sorted: {sorted(r['rms_per_vertex'])}")

    sym = next(r for r in results if r["shape"] == "bicone")
    asym = next(r for r in results if r["shape"] == "bicone_asymmetric_real")
    peak_diff = abs(asym["n_unique_peaks_100mhz_bins"] - sym["n_unique_peaks_100mhz_bins"])
    rank_diff = abs(asym["effective_rank_5pct"] - sym["effective_rank_5pct"])
    cos_diff = abs(asym["mean_offdiag_cosine_sim"] - sym["mean_offdiag_cosine_sim"])

    print(f"\n=== ASYMMETRY EFFECT ===")
    print(f"  Δn_unique_peaks: {peak_diff}")
    print(f"  Δrank: {rank_diff}")
    print(f"  Δmean cos similarity: {cos_diff:.3f}")
    if peak_diff >= 5 or rank_diff >= 1 or cos_diff >= 0.05:
        verdict = "ASYMMETRY MATTERS — different geometry produces different fingerprint. Patent 5 can list as separate primitive (with corrected JSON)."
    else:
        verdict = "ASYMMETRY DOES NOT MATTER — both bicones produce essentially the same fingerprint. Drop bicone_asymmetric from primitive vocabulary."
    print(f"\n  VERDICT: {verdict}")

    out_path = os.path.join(OUT_DIR, "test_s_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "S", "date": "2026-05-10",
            "config": {
                "shapes": ["bicone", "bicone_asymmetric_real"],
                "asymmetric_h1": 1.0, "asymmetric_h2": 0.5,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
            },
            "results": results,
            "deltas": {
                "n_unique_peaks": peak_diff,
                "rank": rank_diff,
                "mean_cos_similarity": cos_diff,
            },
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
