"""TEST B2 — Drive_mode sweep (unison vs rotation) at matched peak amplitude.

Tests whether the 3-source F-2 drive's phase configuration is a real
programming axis, given that the GWC FDTD engine is linear Maxwell
(verified separately by B3). The REG-sourced rotation/unison gotcha
is stale (REG production run 2026-03-21 contradicted the 3D claim);
GWC has never tested drive_mode under F-2 with matched amplitude.

Critical: normalize PEAK AMPLITUDE across modes, not RMS injected.
The peak field at the most-constructive vertex must match between
unison and rotation modes — otherwise we'd confound phase with amp.

Calibration step: 50-step probe per (shape, mode) at A_source=1.0,
measure max |Ez| across the cavity interior during steps 30-50.
Define peak_factor(mode). Main run uses A_source(mode) = A_target /
peak_factor(mode) to match peak |Ez|.

Shapes: bicone, octahedron (both fully validated under K2).
Modes:  unison (0°, 0°, 0°), rotation (0°, 120°, 240°).
Single drive freq (1.125 GHz), single decoh (0.10).

4 main runs + 4 calibration probes. ~10 min wall idle, ~20 min contended.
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


NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL  # = 1.125 GHz
A_TARGET_PEAK = 1.0  # arbitrary; both modes scaled to hit this peak

CALIB_STEPS = 200  # short calibration run to estimate peak factor
CALIB_WINDOW = (100, 200)  # measure peak |Ez| within this step window (after transient)

DRIVE_MODES = ["unison", "rotation"]
SHAPES = ["bicone", "octahedron"]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_b2")
os.makedirs(OUT_DIR, exist_ok=True)

SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")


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


def drive_phase(mode, k):
    """Return phase offset (radians) for source k under drive_mode."""
    if mode == "unison":
        return 0.0
    elif mode == "rotation":
        return 2.0 * math.pi * k / 3.0
    else:
        raise ValueError(f"Unknown drive_mode: {mode}")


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


def calibrate_peak(shape_name, mode):
    """Probe run with A_source=1.0; measure max |Ez| in cavity interior."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    center = (NX // 2, NY // 2, NZ // 2)
    verts, faces = load_shape(shape_name)
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    duty = 1.0 - DRIVE_DECOH

    peak = 0.0
    for step in range(CALIB_STEPS):
        t = step * sim.dt
        for k in range(3):
            ang = 2 * math.pi * k / 3
            phase = drive_phase(mode, k)
            # sa = pulse_envelope(t) * sin(2*pi*f*t + phase)
            cycle_phase = (t * DRIVE_FREQ) % 1.0
            pulse_on = 1.0 if cycle_phase < duty else 0.0
            sa = pulse_on * math.sin(2 * math.pi * DRIVE_FREQ * t + phase)
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(ang))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(ang))
            sz = center[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if CALIB_WINDOW[0] <= step < CALIB_WINDOW[1]:
            # measure peak |Ez| within interior region
            ez_int = np.where(interior, sim.Ez, 0.0)
            m = float(np.max(np.abs(ez_int)))
            if m > peak:
                peak = m
    return peak


def run_main(shape_name, mode, a_source):
    """Main 3000-step run with A_source scaled to match peak amplitude across modes."""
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
        cycle_phase = (t * DRIVE_FREQ) % 1.0
        pulse_on = 1.0 if cycle_phase < duty else 0.0
        for k in range(3):
            ang = 2 * math.pi * k / 3
            phase = drive_phase(mode, k)
            sa = a_source * pulse_on * math.sin(2 * math.pi * DRIVE_FREQ * t + phase)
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

    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms
    sv = np.linalg.svd(spec_norm, compute_uv=False)
    sv_max = sv.max() if len(sv) > 0 else 1.0
    eff_rank_1 = int(np.sum(sv > 0.01 * sv_max))
    eff_rank_5 = int(np.sum(sv > 0.05 * sv_max))

    cos_sim_mat = spec_norm @ spec_norm.T
    if N > 1:
        off = cos_sim_mat[~np.eye(N, dtype=bool)]
        mean_cos = float(np.mean(np.abs(off)))
    else:
        mean_cos = 0.0

    # Aggregated fingerprint: sum spec_matrix rows, normalize -> for cross-mode comparison
    fingerprint = spec_matrix.sum(axis=0)
    fp_norm = fingerprint / (np.linalg.norm(fingerprint) + 1e-30)

    return {
        "shape": shape_name,
        "drive_mode": mode,
        "a_source_used": a_source,
        "n_vertices": N,
        "wall_time_s": elapsed,
        "singular_values_top10": sv.tolist()[:10],
        "effective_rank_1pct": eff_rank_1,
        "effective_rank_5pct": eff_rank_5,
        "rank_ratio_5pct": eff_rank_5 / N,
        "mean_abs_offdiag_cosine_sim": mean_cos,
        "n_unique_peaks_100mhz_bins": n_unique,
        "rms_per_vertex_sorted": sorted(rms_per),
        "fingerprint_normalized": fp_norm.tolist(),
    }, spec_matrix


def main():
    print(f"TEST B2 — Drive_mode sweep (unison vs rotation), matched peak amplitude")
    print(f"  Shapes: {SHAPES}")
    print(f"  Modes:  {DRIVE_MODES}")
    print(f"  Drive:  freq={DRIVE_FREQ/1e9:.3f} GHz, decoh={DRIVE_DECOH}")
    print(f"  Grid:   {NX}^3  R_cells={R_CELLS}  steps={STEPS}")
    print()

    # Stage 1: calibrate peak factors
    print("--- Calibration probes (peak factor per shape, mode) ---")
    peak_factors = {}
    for shape in SHAPES:
        for mode in DRIVE_MODES:
            t0 = time.monotonic()
            pf = calibrate_peak(shape, mode)
            print(f"  {shape:<12} {mode:<10}  peak_|Ez|={pf:.4f}  "
                  f"(calib time {time.monotonic()-t0:.1f}s)")
            peak_factors[(shape, mode)] = pf
    print()

    # Stage 2: main runs at matched peak amplitude
    print(f"--- Main runs at A_TARGET_PEAK={A_TARGET_PEAK} ---")
    runs = {}
    for shape in SHAPES:
        for mode in DRIVE_MODES:
            pf = peak_factors[(shape, mode)]
            a_src = A_TARGET_PEAK / max(pf, 1e-12)
            print(f"  {shape:<12} {mode:<10}  a_source={a_src:.4f} (pf={pf:.4f})")
            r, spec_matrix = run_main(shape, mode, a_src)
            runs[(shape, mode)] = r
            N = r["n_vertices"]
            print(f"    N={N}  wall={r['wall_time_s']:.0f}s  "
                  f"rank/N(5%)={r['rank_ratio_5pct']:.2f}  "
                  f"meanCos={r['mean_abs_offdiag_cosine_sim']:.3f}  "
                  f"peaks={r['n_unique_peaks_100mhz_bins']}")
    print()

    # Stage 3: cross-mode fingerprint cosine similarity
    print("=== CROSS-MODE FINGERPRINT COSINE SIMILARITY ===")
    cross = {}
    for shape in SHAPES:
        fp_u = np.array(runs[(shape, "unison")]["fingerprint_normalized"])
        fp_r = np.array(runs[(shape, "rotation")]["fingerprint_normalized"])
        cos = float(np.dot(fp_u, fp_r))
        cross[shape] = cos
        if cos >= 0.95:
            verdict = "DEGENERATE — drive_mode does not affect fingerprint at F-2 readout"
        elif cos < 0.85:
            verdict = "AXIS — drive_mode is a real programming-surface parameter"
        else:
            verdict = f"INCONCLUSIVE (cos in 0.85-0.95) — needs longer integration"
        print(f"  {shape:<12} cos(unison, rotation) = {cos:.4f}  {verdict}")

    # Aggregate verdict
    print()
    if all(cross[s] >= 0.95 for s in SHAPES):
        agg = "BOTH DEGENERATE — drop drive_mode from PROGRAMMING_SURFACE; retire rotation/unison gotcha as confirmed-stale"
    elif all(cross[s] < 0.85 for s in SHAPES):
        agg = "BOTH AXIS — add drive_mode {unison, rotation} to PROGRAMMING_SURFACE"
    else:
        agg = "MIXED — drive_mode is shape-dependent; needs further per-shape characterization"
    print(f"AGGREGATE VERDICT: {agg}")

    out_path = os.path.join(OUT_DIR, "test_b2_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "B2", "date": "2026-05-11",
            "config": {
                "shapes": SHAPES, "drive_modes": DRIVE_MODES,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "A_TARGET_PEAK": A_TARGET_PEAK,
                "calib_steps": CALIB_STEPS, "calib_window": list(CALIB_WINDOW),
            },
            "peak_factors": {f"{s}_{m}": peak_factors[(s, m)] for s in SHAPES for m in DRIVE_MODES},
            "runs": {f"{s}_{m}": runs[(s, m)] for s in SHAPES for m in DRIVE_MODES},
            "cross_mode_cosine_similarity": cross,
            "aggregate_verdict": agg,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
