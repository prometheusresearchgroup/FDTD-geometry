"""TEST U — Fibonacci-pair drive sweep (dimensional band selection).

Hypothesis: drive frequencies set at Fibonacci-pair ratios bias which
dimensional band's modes light up in a multi-band-capable cavity. Five
operating points, with f0 = 1.0 GHz:

  Label   Mult on f0   Fib pair   Band
  f_23    1.500        {2,3}      2D
  f_35    1.618 (phi)  {3,5}      3D
  f_58    1.707        {5,8}      4D
  f_813   1.751        {8,13}     5D
  f_1321  1.799        {13,21}    6D

Two shapes: bicone (canonical single-band-dominant primitive) and 120cell
(4D-projected polytope, expected to be multi-band-capable). The bicone
should respond similarly across the five drives (single-band shape can't
select a band). The 120cell should show clean band selection — different
spectra at different Fibonacci-pair drives, and the dominant SVD ratio
of the response should fall in the Fibonacci-pair band of the drive.

Protocol mirrors F-2 / K2:
  - F-2 drive: 3 source points on circle at R*0.5, coherent (unison),
    pulsed sine at the test drive frequency, duty = 1 - decoh.
  - decoh = 0.30 (canonical F-2 operating point).
  - 128^3 grid, R_cells = 29, STEPS = 3000.
  - Per-vertex time series, FFT post-transient half, top-10 peaks.
  - Aggregate: n_unique_peaks_100mhz_bins.
  - Save full per-vertex spectrum (binned, 200 bins) for downstream re-bin.
  - Dominant response eigenvalue ratio: ratio of top-2 singular values of
    the per-vertex spectrum matrix. Check which Fibonacci band it lands
    in, compare to drive's band.

2 shapes x 5 drives = 10 runs. Bicone ~10s, 120cell heavy (56 verts) ~250s.
Estimated wall: 2*5*~250s = ~40 min worst case; faster on idle Hetzner.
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

SHAPES = ["bicone", "120cell"]

# Reference frequency (independent of cavity geometry). All drives are
# absolute Hz at multipliers of this f0.
F0_HZ = 1.0e9  # 1.0 GHz

# Fibonacci-pair operating points: (label, multiplier, fib_pair, band)
DRIVES = [
    ("f_23",   1.500,            (2, 3),   "2D"),
    ("f_35",   (1 + 5 ** 0.5) / 2, (3, 5),  "3D"),   # phi = 1.6180339887...
    ("f_58",   1.707,            (5, 8),   "4D"),
    ("f_813",  1.751,            (8, 13),  "5D"),
    ("f_1321", 1.799,            (13, 21), "6D"),
]

# Decoherence per spec: 0.30 (canonical F-2 operating point).
DRIVE_DECOH = 0.30

# Geometry: mirror F-2 / K2 / test_t.
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)  # ~1.5 GHz, kept for reference
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_u")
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


def find_top_peaks(freqs, spec, top_n=10, db_threshold=40.0):
    """Same scheme as F-2: top-N spectral peaks within db_threshold of max."""
    if len(spec) < 3:
        return []
    # Local maxima
    peak_idx = []
    for i in range(1, len(spec) - 1):
        if spec[i] > spec[i - 1] and spec[i] > spec[i + 1]:
            peak_idx.append(i)
    if not peak_idx:
        return []
    peak_idx = np.array(peak_idx)
    peak_pow = spec[peak_idx]
    order = np.argsort(peak_pow)[::-1][:top_n]
    chosen = peak_idx[order]
    max_p = spec[chosen[0]] if len(chosen) > 0 else 1.0
    db = 10 * np.log10(np.maximum(spec[chosen], 1e-30) / max(max_p, 1e-30))
    accepted = [i for i, d in zip(chosen, db) if d > -db_threshold]
    return [{"freq_hz": float(freqs[i]),
             "power": float(spec[i]),
             "power_db_below_max": float(db[i])}
            for i in accepted]


def classify_ratio_to_band(ratio):
    """Map a numeric ratio to the closest Fibonacci-pair band label.

    Boundaries are midpoints between adjacent drive multipliers:
      <  1.559  -> 2D ({2,3}, 1.500)
      <  1.6625 -> 3D ({3,5}, phi=1.618)
      <  1.729  -> 4D ({5,8}, 1.707)
      <  1.775  -> 5D ({8,13}, 1.751)
      else      -> 6D ({13,21}, 1.799)
    """
    if ratio < 1.559:
        return "2D"
    if ratio < 1.6625:
        return "3D"
    if ratio < 1.729:
        return "4D"
    if ratio < 1.775:
        return "5D"
    return "6D"


def run_single(shape_name, drive_label, drive_freq_hz, drive_band):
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
        sa = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
        # F-2 drive protocol: 3 source points on circle at R*0.5, all
        # driven coherently (unison) with the same pulsed sine.
        for k in range(3):
            angle = 2 * math.pi * k / 3
            sx = int(center[0] + R_CELLS * 0.5 * math.cos(angle))
            sy = int(center[1] + R_CELLS * 0.5 * math.sin(angle))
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

    # Per-vertex spectrum (post-transient half), and binned matrix.
    per_vertex = {}
    n_bins = 200
    spec_matrix = []
    all_peaks_freqs = []
    for name in vtx_names:
        sig = np.array(series[name], dtype=np.float64)
        skip = len(sig) // 2
        sig_t = sig[skip:]
        if len(sig_t) < 4:
            spec_matrix.append(np.zeros(n_bins))
            continue
        rms = float(np.sqrt(np.mean(sig_t ** 2)))
        sig_w = (sig_t - np.mean(sig_t)) * np.hanning(len(sig_t))
        spec = np.abs(np.fft.rfft(sig_w)) ** 2
        freqs = np.fft.rfftfreq(len(sig_w), d=sample_dt)
        peaks = find_top_peaks(freqs, spec, top_n=10)
        all_peaks_freqs.extend([p["freq_hz"] for p in peaks])

        # Bin spectrum (linear bins, matching K2) for cross-shape comparison.
        if len(spec) > n_bins:
            chunk = len(spec) // n_bins
            binned = np.array([spec[i * chunk:(i + 1) * chunk].sum()
                               for i in range(n_bins)])
        else:
            binned = np.pad(spec, (0, max(0, n_bins - len(spec))))[:n_bins]
        spec_matrix.append(binned)

        per_vertex[name] = {
            "rms_amplitude": rms,
            "n_significant_peaks": len(peaks),
            "top_peaks": peaks,
            "spectral_centroid_hz": float(np.sum(freqs * spec) / max(np.sum(spec), 1e-30)),
            "total_spectral_power": float(np.sum(spec)),
        }

    spec_matrix = np.array(spec_matrix)  # (N_vertices, n_bins)
    N = len(vtx_names)

    # Per-vertex L2 normalization, then SVD (shape-of-response).
    row_norms = np.linalg.norm(spec_matrix, axis=1, keepdims=True) + 1e-30
    spec_norm = spec_matrix / row_norms
    try:
        sv = np.linalg.svd(spec_norm, compute_uv=False)
    except Exception:
        sv = np.array([])

    sv_list = sv.tolist() if len(sv) else []
    if len(sv) >= 2 and sv[1] > 1e-30:
        sv_ratio_top2 = float(sv[0] / sv[1])
    else:
        sv_ratio_top2 = float("inf") if len(sv) == 1 else 0.0
    response_band = classify_ratio_to_band(sv_ratio_top2) if math.isfinite(sv_ratio_top2) else "n/a"

    # Aggregate: unique peaks at 100 MHz binning
    n_unique_peaks = len(set(round(f / 1e8) for f in all_peaks_freqs))

    return {
        "shape": shape_name,
        "drive_label": drive_label,
        "drive_freq_hz": drive_freq_hz,
        "drive_freq_ghz": drive_freq_hz / 1e9,
        "drive_multiplier": drive_freq_hz / F0_HZ,
        "drive_band": drive_band,
        "decoh": DRIVE_DECOH,
        "duty": duty,
        "n_vertices": N,
        "interior_cells": int(n_int),
        "wall_time_s": elapsed,
        "per_vertex_fingerprint": per_vertex,
        "spectrum_matrix_binned": spec_matrix.tolist(),
        "spectrum_n_bins": n_bins,
        "spectrum_sample_dt_s": sample_dt,
        "n_unique_peaks_100mhz_bins": int(n_unique_peaks),
        "singular_values_normalized_spec": sv_list,
        "sv_ratio_top2": sv_ratio_top2,
        "response_band_classification": response_band,
        "response_band_matches_drive": (response_band == drive_band),
    }


def main():
    print(f"TEST U — Fibonacci-pair drive sweep")
    print(f"  Shapes: {SHAPES}")
    print(f"  f0 = {F0_HZ/1e9:.3f} GHz; drives:")
    for label, mult, pair, band in DRIVES:
        print(f"    {label:<7} mult={mult:.4f}  freq={mult*F0_HZ/1e9:.4f} GHz  "
              f"pair={pair}  band={band}")
    print(f"  grid={NX}^3  R_cells={R_CELLS}  steps={STEPS}  decoh={DRIVE_DECOH}")
    print()

    results = []
    total = len(SHAPES) * len(DRIVES)
    idx = 0
    for shape in SHAPES:
        for label, mult, pair, band in DRIVES:
            idx += 1
            drive_hz = mult * F0_HZ
            print(f"  [{idx}/{total}] shape={shape}  drive={label} ({drive_hz/1e9:.4f} GHz, {band})")
            r = run_single(shape, label, drive_hz, band)
            r["fib_pair"] = list(pair)
            results.append(r)
            print(f"    n_verts={r['n_vertices']}  wall={r['wall_time_s']:.0f}s  "
                  f"n_unique_peaks_100mhz={r['n_unique_peaks_100mhz_bins']}  "
                  f"sv_ratio_top2={r['sv_ratio_top2']:.4f}  "
                  f"response_band={r['response_band_classification']}  "
                  f"match_drive={r['response_band_matches_drive']}")

    # Summary: per-shape band selection table
    print()
    print(f"=== SUMMARY (response band vs drive band) ===")
    for shape in SHAPES:
        print(f"  {shape}:")
        for r in [x for x in results if x["shape"] == shape]:
            print(f"    drive={r['drive_label']:<7} ({r['drive_band']})  "
                  f"-> response_band={r['response_band_classification']:<4}  "
                  f"peaks={r['n_unique_peaks_100mhz_bins']:>3}  "
                  f"sv_ratio={r['sv_ratio_top2']:.4f}  "
                  f"{'MATCH' if r['response_band_matches_drive'] else 'MISS'}")

    out_path = os.path.join(OUT_DIR, "test_u_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "U",
            "date": "2026-05-11",
            "hypothesis": "Fibonacci-pair drive ratios select dimensional bands "
                          "in multi-band-capable cavities",
            "config": {
                "shapes": SHAPES,
                "f0_hz": F0_HZ,
                "drives": [
                    {"label": l, "multiplier": m, "freq_hz": m * F0_HZ,
                     "fib_pair": list(p), "band": b}
                    for (l, m, p, b) in DRIVES
                ],
                "grid": [NX, NY, NZ],
                "dx_m": DX,
                "cavity_radius_m": CAVITY_RADIUS_M,
                "R_cells": R_CELLS,
                "steps": STEPS,
                "sample_every": SAMPLE_EVERY,
                "drive_decoh": DRIVE_DECOH,
                "drive_protocol": "F-2 unison: 3 source points on circle R*0.5, coherent",
                "engine": "tpu_resim_engine (linear Yee FDTD)",
                "f_fundamental_reference_hz": F_FUNDAMENTAL,
            },
            "results": results,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
