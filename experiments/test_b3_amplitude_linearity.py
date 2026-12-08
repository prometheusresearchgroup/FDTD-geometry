"""TEST B3 — Amplitude linearity sanity check on bicone.

Belt-and-suspenders confirms the FDTD engine is linear: sweep drive
amplitude across 3 orders of magnitude on bicone at fixed (f, decoh,
drive_mode). Predicts: fingerprint SHAPE invariant under A scaling
(normalized spectra collapse onto one curve); only OVERALL magnitude
scales linearly.

Falsifies if normalized spectra differ between A values — that would
mean engine has implicit nonlinearity, and all prior F-2 conclusions
need an amplitude-bias re-audit.

A in {0.01, 0.1, 1.0, 10.0}. Bicone, f=1.125 GHz, decoh=0.10, 128^3.

4 runs. ~10 min wall idle, ~20 min contended. Smallest test of the batch.

Note: engine uses float32. If A=0.01 result diverges but A>=0.1 are
consistent, the failure mode is float32 quantization, not physics.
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


NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL  # = 1.125 GHz
SHAPE = "bicone"

AMPLITUDES = [0.01, 0.1, 1.0, 10.0]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_b3")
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


def run_one(a_source):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape()
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)
    vtx_names = sorted(vtx_pos.keys())
    duty = 1.0 - DRIVE_DECOH

    series = {n: [] for n in vtx_names}
    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = a_source * injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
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
    n_bins = 200
    spec_matrix = []
    rms_per = []
    all_peak_freqs = []
    for name in vtx_names:
        sig = np.array(series[name], dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            spec_matrix.append(np.zeros(n_bins))
            rms_per.append(0.0)
            continue
        rms_per.append(float(np.sqrt(np.mean(sig ** 2))))
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        freqs = np.fft.rfftfreq(len(sig), d=sample_dt)
        peaks = find_top_peaks(spec, freqs, top_n=10)
        all_peak_freqs.extend(p["freq_hz"] for p in peaks)
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum() for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)

    spec_matrix = np.array(spec_matrix)
    N = len(vtx_names)
    n_unique = len(set(round(f / 1e8) for f in all_peak_freqs))

    # Aggregated fingerprint (sum across vertices) — normalized to its own max
    fp = spec_matrix.sum(axis=0)
    fp_max = fp.max() if fp.max() > 0 else 1.0
    fp_norm_to_max = fp / fp_max
    fp_norm_l2 = fp / (np.linalg.norm(fp) + 1e-30)

    # Top-10 SVs (un-normalized — to measure magnitude scaling)
    sv_raw = np.linalg.svd(spec_matrix, compute_uv=False)

    # Top-10 SVs (normalized matrix — to measure shape invariance)
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_normalized = spec_matrix / row_norms
    sv_norm = np.linalg.svd(spec_normalized, compute_uv=False)

    return {
        "a_source": a_source,
        "n_vertices": N,
        "wall_time_s": elapsed,
        "n_unique_peaks_100mhz_bins": n_unique,
        "fingerprint_norm_to_max": fp_norm_to_max.tolist(),
        "fingerprint_norm_l2": fp_norm_l2.tolist(),
        "fp_max_raw": float(fp_max),
        "singular_values_raw_top10": sv_raw.tolist()[:10],
        "singular_values_normalized_top10": sv_norm.tolist()[:10],
        "rms_per_vertex_max": float(max(rms_per)) if rms_per else 0.0,
        "rms_per_vertex_mean": float(np.mean(rms_per)) if rms_per else 0.0,
    }


def main():
    print(f"TEST B3 — Amplitude linearity check on bicone")
    print(f"  Drive: freq={DRIVE_FREQ/1e9:.3f} GHz, decoh={DRIVE_DECOH}, F-2 unison")
    print(f"  Amplitudes: {AMPLITUDES}")
    print(f"  Grid: {NX}^3  R_cells={R_CELLS}  steps={STEPS}")
    print()

    runs = []
    for a in AMPLITUDES:
        print(f"  Running A={a}...")
        r = run_one(a)
        runs.append(r)
        print(f"    wall={r['wall_time_s']:.0f}s  fp_max(raw)={r['fp_max_raw']:.3e}  "
              f"peaks={r['n_unique_peaks_100mhz_bins']}")
        sv_str = ", ".join(f"{s:.3e}" for s in r['singular_values_raw_top10'][:3])
        print(f"    SV_raw top 3: [{sv_str}]")

    # Pairwise cosine of normalized fingerprints (shape invariance test)
    print(f"\n=== PAIRWISE COSINE OF NORMALIZED FINGERPRINTS (shape invariance) ===")
    pairwise = []
    for i, r1 in enumerate(runs):
        for j, r2 in enumerate(runs):
            if j <= i:
                continue
            fp1 = np.array(r1["fingerprint_norm_l2"])
            fp2 = np.array(r2["fingerprint_norm_l2"])
            cos = float(np.dot(fp1, fp2))
            pairwise.append({"A1": r1["a_source"], "A2": r2["a_source"], "cosine": cos})
            print(f"  A={r1['a_source']:>6} vs A={r2['a_source']:>6}  cos={cos:.5f}")

    # SV slope (log-log fit)
    print(f"\n=== SV LOG-LOG SLOPE (linearity test) ===")
    log_a = np.log10([r["a_source"] for r in runs])
    slopes = []
    for i in range(10):
        sv_vals = [r["singular_values_raw_top10"][i] for r in runs if i < len(r["singular_values_raw_top10"])]
        if len(sv_vals) != len(runs):
            continue
        log_sv = np.log10(np.array(sv_vals) + 1e-30)
        slope = float(np.polyfit(log_a, log_sv, 1)[0])
        slopes.append(slope)
        print(f"  SV[{i}]: log-log slope = {slope:.4f} (expect 1.0)")

    # Peak count invariance
    print(f"\n=== PEAK COUNT INVARIANCE ===")
    peaks_list = [r["n_unique_peaks_100mhz_bins"] for r in runs]
    print(f"  Peak counts at A={AMPLITUDES}: {peaks_list}")
    print(f"  Range: {min(peaks_list)} - {max(peaks_list)}")

    # Verdict
    print(f"\n=== VERDICT ===")
    min_cos = min(p["cosine"] for p in pairwise) if pairwise else 0.0
    mean_slope = float(np.mean(slopes)) if slopes else 0.0
    slope_dev = max(abs(s - 1.0) for s in slopes) if slopes else float("inf")
    peak_range = max(peaks_list) - min(peaks_list)
    linear = (min_cos >= 0.99) and (slope_dev <= 0.05) and (peak_range <= 1)
    if linear:
        verdict = "LINEAR — fingerprint shape invariant, SV slopes ~1, peak count invariant"
    else:
        verdict_bits = []
        if min_cos < 0.99:
            verdict_bits.append(f"shape varies (min cos {min_cos:.4f} < 0.99)")
        if slope_dev > 0.05:
            verdict_bits.append(f"SV slope deviates (max |slope-1|={slope_dev:.3f})")
        if peak_range > 1:
            verdict_bits.append(f"peak count varies (range {peak_range})")
        verdict = "NONLINEAR — " + "; ".join(verdict_bits)
    print(f"  {verdict}")
    print(f"  min cos = {min_cos:.5f}  mean SV slope = {mean_slope:.4f}  peak range = {peak_range}")

    out_path = os.path.join(OUT_DIR, "test_b3_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "B3", "date": "2026-05-11",
            "config": {
                "shape": SHAPE, "amplitudes": AMPLITUDES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "drive_mode": "unison",
            },
            "runs": runs,
            "pairwise_fingerprint_cosine": pairwise,
            "sv_log_log_slopes": slopes,
            "peak_counts": peaks_list,
            "verdict": verdict,
            "summary_stats": {
                "min_pairwise_cosine": min_cos,
                "mean_sv_slope": mean_slope,
                "max_slope_dev_from_1": slope_dev,
                "peak_count_range": peak_range,
            },
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
