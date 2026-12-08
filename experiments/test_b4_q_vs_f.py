"""TEST B4 — Q vs drive frequency on bicone and octahedron.

Measure cavity quality factor as a function of drive frequency on the
two validated primitives. Confirms or refines the 1/sqrt(f) surface-loss
scaling assumption used in physics/frequency_scaling.md and
physics/thermal_scaling.md.

For each (shape, f), drive coherently at f, record per-vertex time
series, aggregate spectrum (sum over vertices, post-transient half),
identify dominant mode (highest peak within +/- 200 MHz of drive),
compute FWHM by interpolating -3 dB crossings on either side,
Q = f_peak / FWHM.

Shapes: bicone, octahedron. Freqs (GHz): 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5.
14 runs. ~35 min wall idle, ~70 min contended.

Fit Q ~ f^alpha; theory predicts alpha = -0.5 (surface-limited losses).
Important caveat: engine walls are PEC, so "Q" here is dominated by
numerical dispersion + windowing, not physical surface resistance.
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
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3000
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10

SHAPES = ["bicone", "octahedron"]
DRIVE_FREQS_HZ = [0.5e9, 0.75e9, 1.0e9, 1.25e9, 1.5e9, 2.0e9, 2.5e9]

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_b4")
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


def estimate_q(freqs, spectrum, drive_freq, search_window_hz=200e6):
    """Find dominant peak within +/- search_window of drive, compute FWHM.

    Returns dict with f_peak_hz, fwhm_hz, q, peak_power, n_samples_used.
    Returns Q = None if peak can't be resolved.
    """
    # Restrict to search window around drive
    in_win = (freqs >= drive_freq - search_window_hz) & (freqs <= drive_freq + search_window_hz)
    if not np.any(in_win):
        return {"f_peak_hz": None, "fwhm_hz": None, "q": None,
                "peak_power": 0.0, "reason": "no_freqs_in_window"}
    win_idx = np.where(in_win)[0]
    spec_win = spectrum[win_idx]
    peak_local = int(np.argmax(spec_win))
    peak_idx = win_idx[peak_local]
    f_peak = float(freqs[peak_idx])
    peak_power = float(spectrum[peak_idx])
    if peak_power <= 0:
        return {"f_peak_hz": f_peak, "fwhm_hz": None, "q": None,
                "peak_power": 0.0, "reason": "zero_peak"}

    half = peak_power / 2.0

    # Walk left from peak until we cross half
    left_idx = peak_idx
    while left_idx > 0 and spectrum[left_idx] >= half:
        left_idx -= 1
    if spectrum[left_idx] >= half:
        return {"f_peak_hz": f_peak, "fwhm_hz": None, "q": None,
                "peak_power": peak_power, "reason": "left_FWHM_not_resolved"}
    # interpolate between left_idx and left_idx+1
    f1, f2 = freqs[left_idx], freqs[left_idx + 1]
    p1, p2 = spectrum[left_idx], spectrum[left_idx + 1]
    if p2 != p1:
        f_left = f1 + (half - p1) / (p2 - p1) * (f2 - f1)
    else:
        f_left = f2

    # Walk right from peak
    right_idx = peak_idx
    while right_idx < len(spectrum) - 1 and spectrum[right_idx] >= half:
        right_idx += 1
    if spectrum[right_idx] >= half:
        return {"f_peak_hz": f_peak, "fwhm_hz": None, "q": None,
                "peak_power": peak_power, "reason": "right_FWHM_not_resolved"}
    f1, f2 = freqs[right_idx - 1], freqs[right_idx]
    p1, p2 = spectrum[right_idx - 1], spectrum[right_idx]
    if p2 != p1:
        f_right = f1 + (half - p1) / (p2 - p1) * (f2 - f1)
    else:
        f_right = f1

    fwhm = float(f_right - f_left)
    if fwhm <= 0:
        return {"f_peak_hz": f_peak, "fwhm_hz": fwhm, "q": None,
                "peak_power": peak_power, "reason": "non_positive_FWHM"}
    q = float(f_peak / fwhm)
    return {"f_peak_hz": f_peak, "fwhm_hz": fwhm, "q": q,
            "peak_power": peak_power, "f_left_hz": float(f_left),
            "f_right_hz": float(f_right), "reason": "ok"}


def run_one(shape_name, drive_freq):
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
        sa = injection_pulsed_ft(t, drive_freq, duty=duty)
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
    # Aggregated spectrum across vertices (post-transient half)
    agg = None
    for name, ts in series.items():
        sig = np.array(ts, dtype=np.float64)
        skip = len(sig) // 2
        sig = sig[skip:]
        if len(sig) < 4:
            continue
        sig = (sig - np.mean(sig)) * np.hanning(len(sig))
        spec = np.abs(np.fft.rfft(sig)) ** 2
        if agg is None:
            agg = spec
            n_samples = len(sig)
        else:
            agg = agg + spec
    freqs = np.fft.rfftfreq(n_samples, d=sample_dt)

    q_info = estimate_q(freqs, agg, drive_freq)

    return {
        "shape": shape_name,
        "drive_freq_hz": float(drive_freq),
        "wall_time_s": elapsed,
        "n_vertices": len(vtx_names),
        **q_info,
        "agg_spectrum_max": float(agg.max()) if agg is not None else 0.0,
    }


def fit_alpha(qs, fs):
    """Fit log(Q) = alpha * log(f) + b. Return (alpha, b, r2, n)."""
    qs = np.array(qs)
    fs = np.array(fs)
    mask = (qs > 0) & np.isfinite(qs)
    if mask.sum() < 2:
        return None, None, None, int(mask.sum())
    lq = np.log10(qs[mask])
    lf = np.log10(fs[mask])
    coeffs = np.polyfit(lf, lq, 1)
    fit_lq = np.polyval(coeffs, lf)
    ss_res = float(np.sum((lq - fit_lq) ** 2))
    ss_tot = float(np.sum((lq - np.mean(lq)) ** 2))
    r2 = 1 - (ss_res / ss_tot) if ss_tot > 0 else None
    return float(coeffs[0]), float(coeffs[1]), r2, int(mask.sum())


def main():
    print(f"TEST B4 — Q vs drive frequency on bicone and octahedron")
    print(f"  Shapes: {SHAPES}")
    print(f"  Drive freqs (GHz): {[f/1e9 for f in DRIVE_FREQS_HZ]}")
    print(f"  Grid: {NX}^3  R_cells={R_CELLS}  steps={STEPS}, decoh={DRIVE_DECOH}")
    print()

    runs = []
    for shape in SHAPES:
        for f in DRIVE_FREQS_HZ:
            print(f"  Running {shape:<12} f={f/1e9:.3f} GHz...", end=" ")
            r = run_one(shape, f)
            runs.append(r)
            q_str = f"{r['q']:.1f}" if r['q'] is not None else "N/A"
            fwhm_str = f"{r['fwhm_hz']/1e6:.2f} MHz" if r['fwhm_hz'] is not None else "N/A"
            f_peak_str = f"{r['f_peak_hz']/1e9:.3f} GHz" if r['f_peak_hz'] is not None else "N/A"
            print(f"wall={r['wall_time_s']:.0f}s  f_peak={f_peak_str}  "
                  f"FWHM={fwhm_str}  Q={q_str}  ({r['reason']})")

    # Per-shape alpha fit
    print(f"\n=== Q ~ f^alpha FITS ===")
    fits = {}
    for shape in SHAPES:
        qs = []
        fs = []
        for r in runs:
            if r["shape"] == shape and r["q"] is not None:
                qs.append(r["q"])
                fs.append(r["drive_freq_hz"])
        alpha, b, r2, n = fit_alpha(qs, fs)
        fits[shape] = {"alpha": alpha, "intercept": b, "r2": r2, "n_points": n,
                       "qs_used": qs, "freqs_used_hz": fs}
        if alpha is not None:
            print(f"  {shape:<12} alpha={alpha:+.3f}  intercept={b:+.3f}  "
                  f"r^2={r2:.3f}  ({n} points)")
        else:
            print(f"  {shape:<12} fit failed ({n} points usable)")

    # Verdict
    print(f"\n=== VERDICT ===")
    THEORY_ALPHA = -0.5
    BAND_HALF = 0.2
    verdicts = {}
    for shape in SHAPES:
        a = fits[shape]["alpha"]
        if a is None:
            v = "INSUFFICIENT_POINTS"
        elif abs(a - THEORY_ALPHA) <= BAND_HALF:
            v = f"CONSISTENT with alpha=-0.5 (1/sqrt(f) surface-loss scaling)"
        else:
            v = f"INCONSISTENT — alpha={a:+.3f} outside band [{THEORY_ALPHA-BAND_HALF:+.3f}, {THEORY_ALPHA+BAND_HALF:+.3f}]"
        verdicts[shape] = v
        print(f"  {shape:<12} {v}")

    # Aggregate
    alphas = [fits[s]["alpha"] for s in SHAPES if fits[s]["alpha"] is not None]
    if len(alphas) == len(SHAPES):
        spread = max(alphas) - min(alphas)
        if spread <= 0.2:
            agg = f"BOTH SHAPES AGREE within 0.2 — alpha_mean={np.mean(alphas):+.3f}"
        else:
            agg = f"SHAPES DISAGREE (spread {spread:.3f}) — loss mechanism may be shape-dependent"
        print(f"\n  AGGREGATE: {agg}")
    else:
        agg = "Incomplete shape coverage; cannot aggregate"

    out_path = os.path.join(OUT_DIR, "test_b4_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "B4", "date": "2026-05-11",
            "config": {
                "shapes": SHAPES, "drive_freqs_hz": DRIVE_FREQS_HZ,
                "grid": [NX, NY, NZ], "R_cells": R_CELLS, "steps": STEPS,
                "drive_decoh": DRIVE_DECOH, "drive_mode": "unison",
            },
            "runs": runs,
            "fits": fits,
            "verdicts": verdicts,
            "aggregate": agg,
            "theory_alpha": THEORY_ALPHA,
            "theory_acceptance_band": [THEORY_ALPHA - BAND_HALF, THEORY_ALPHA + BAND_HALF],
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
