"""HPC-039 -- {7}-fold envelope-lock single-cavity re-run with phase-preserving probes.

Purpose
-------
The original HPC-039 (2026-04-07,
  /root/rhetroiluso/project_prometheus/harmonic_parallel_compute/test_database/
    HPC-039_heptagonal_cavity_resonance.py
) reported a {7}-fold envelope lock with a 2.7% uniformity error across
seven vertex detectors -- the central evidence behind
[[project_seven_fold_spectral_lock_jj]]. That run used a 2D TM-mode FDTD with a
custom-engine probe that returned signed Ez (acceptable in 2D), but the broader
GWC dataset has been rebuilt around the patched 3D engine
EMFDTD3DMaterial (`tpu_resim_engine_v2.py`) with explicit phase-preserving
probes (field_component_at -- Yee-aware signed Ez/Ey/Ex).

This script re-runs the HPC-039 single-cavity sweep using the patched 3D engine
so the {7}-fold uniformity claim gains direct phase-spectrum validation. We
sweep N=3..9 polygon orders, build each as an N-fold prism (height 0.6) inside
the 3D grid, drive at the cavity centre with a Gaussian-windowed pulse, and
record signed Ez(t) at the centre + each vertex.

For each polygon order we persist:
  ez_trace_center.npy           (n_samples,)              raw signed Ez(t) at centre
  ez_trace_vertices.npy         (n_vert, n_samples)       raw signed Ez(t) per vertex
  ez_complex_fft_center.npy     (n_bins,) complex64       complex rfft of detrended
  ez_complex_fft_vertices.npy   (n_vert, n_bins) complex64
  meta.json                     config + grid + dt + drive + threshold settings
  result.json                   per-vertex centroid, peak count, uniformity error,
                                top peaks (legacy fields preserved for direct
                                back-comparison with the 2026-04-07 hpc039 run)

Output layout:
  /root/tpu_resim_2026_05_09/results_hpc039_phase_preserving/<polygon_order>/

CLI
---
  python3 test_hpc_039_seven_fold_phase_preserving.py --smoke           # 1 polygon
  python3 test_hpc_039_seven_fold_phase_preserving.py --workers 16      # all 7

Use PYTHONPATH=/root/tpu_resim_2026_05_09 when invoking from outside this dir.

Compute estimate
----------------
NX=64, steps=4000 per polygon -> ~10-15 min/polygon at 1 worker. With 7
polygon orders running in parallel on 16 workers we should finish in
~20-30 min wall.

Threshold/criterion notation: results report fingerprints + uniformity error
only. No "viability"/"gate" judgements (paradigm-leak rule per
[[project_harmonic_compute_paradigm_clean_room]]).
"""

import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool, cpu_count

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

# pylint: disable=wrong-import-position
from tpu_resim_engine import injection_pulsed_ft  # noqa: E402  (legacy compat)
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402


# ============================================================================
# CONFIG -- frozen pre-run, [[feedback_intellectual_honesty_first]]. Hard-coded.
# ============================================================================
POLYGON_ORDERS = [3, 4, 5, 6, 7, 8, 9]      # match original HPC-039 {3..9}
PRISM_HEIGHT = 0.6                          # extruded slab height (normalised)

NX = 64                                     # 3D grid side
DX = 1.0e-3                                 # 1 mm cell -- order-of-magnitude
R_CELLS = 22                                # cavity radius in cells
WALL_CELLS = 2                              # PEC wall thickness

STEPS = 4000
SAMPLE_EVERY = 1                            # full-rate phase capture
DRIVE_FREQ_HZ = 4.0e9                       # arbitrary GHz; relative spectra only
DRIVE_PULSE_T0_FRACTION = 0.04              # Gaussian pulse centre at 4% of run
DRIVE_PULSE_SIGMA_CYCLES = 4.0              # pulse width in source-cycles

# Vertex probe placement (fraction of cavity radius outward from centre).
PROBE_RADIUS_FRAC = 0.85

# Spectral analysis thresholds.
PEAK_DB_FLOOR = -30.0                       # peaks must be within 30 dB of max
PEAK_SKIP_DC_BINS = 3                       # ignore lowest 3 freq bins
PEAK_TOP_N = 30                             # report top-N peaks per probe

OUT_DIR_DEFAULT = os.path.join(HERE, "results_hpc039_phase_preserving")
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ============================================================================
# Geometry construction (3D extruded prism cavity for clean Yee mapping)
# ============================================================================
def build_prism_vertices_and_faces(n_fold, height):
    """N-fold extruded prism: 2N vertices (N top + N bottom), triangulated.

    Vertex layout: v[2k]=top of vertex k, v[2k+1]=bottom of vertex k.
    Each vertex sits on the unit cylinder (radius=1, after normalize_by_max).
    """
    verts = []
    z_top = height / 2.0
    z_bot = -height / 2.0
    for i in range(n_fold):
        a = 2.0 * math.pi * i / n_fold
        verts.append([math.cos(a), math.sin(a), z_top])
        verts.append([math.cos(a), math.sin(a), z_bot])

    pts = np.array(verts, dtype=float)
    norms = np.linalg.norm(pts, axis=1)
    pts /= float(norms.max())
    verts = pts.tolist()

    # Triangulate: top cap fan, bottom cap fan, side rectangles (2 tris each).
    faces = []
    for k in range(1, n_fold - 1):
        faces.append((0, 2 * k, 2 * (k + 1)))            # top cap fan
    for k in range(1, n_fold - 1):
        faces.append((1, 2 * (k + 1) + 1, 2 * k + 1))    # bot cap fan
    for k in range(n_fold):
        kn = (k + 1) % n_fold
        a = 2 * k       # top_k
        b = 2 * kn      # top_kn
        c = 2 * kn + 1  # bot_kn
        d = 2 * k + 1   # bot_k
        faces.append((a, b, c))
        faces.append((a, c, d))
    return verts, faces


def build_polyhedral_pec_walls(sim, vertices, faces, center_xyz,
                                radius_cells, wall_cells=2):
    """Build PEC walls as a thin shell between R_inner and R_outer."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz

    verts_arr = np.array(vertices, dtype=float)
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells

    face_normals, face_dist_inner, face_dist_outer = [], [], []
    for f in faces:
        v0, v1, v2 = verts_arr[f[0]], verts_arr[f[1]], verts_arr[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = float(np.linalg.norm(normal))
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = float(np.dot(v0, normal))
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_inner)
        face_dist_outer.append(d * R_outer)
    face_normals = np.array(face_normals)
    face_dist_inner = np.array(face_dist_inner)
    face_dist_outer = np.array(face_dist_outer)

    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    coords[0] -= cx; coords[1] -= cy; coords[2] -= cz

    inside_outer = np.ones((Nx, Ny, Nz), dtype=bool)
    inside_inner = np.ones((Nx, Ny, Nz), dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * coords[0] + n[1] * coords[1] + n[2] * coords[2]
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])
    wall_mask = inside_outer & ~inside_inner
    sim.set_conductor(wall_mask)
    return inside_inner, wall_mask


def gaussian_pulse(t, t0, sigma, f0):
    env = math.exp(-0.5 * ((t - t0) / sigma) ** 2)
    return env * math.sin(2.0 * math.pi * f0 * t)


# ============================================================================
# Spectrum helpers
# ============================================================================
def _detrend_dc(x):
    return x - float(np.mean(x))


def _hann_complex_rfft(x):
    x = np.asarray(x, dtype=np.float64)
    x = _detrend_dc(x)
    w = np.hanning(len(x))
    return np.fft.rfft(x * w)


def _power(z):
    return np.abs(z) ** 2


def _centroid_hz(spec_power, freqs, fmin=0.0, fmax=None):
    if fmax is None:
        fmax = float(freqs[-1])
    mask = (freqs >= fmin) & (freqs <= fmax)
    s = spec_power[mask]
    f = freqs[mask]
    tot = float(s.sum())
    if tot <= 0:
        return 0.0
    return float((s * f).sum() / tot)


def _peak_count(spec_power, db_floor):
    spec = np.asarray(spec_power)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return 0
    db = 10.0 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > db_floor)
    return int(is_peak.sum())


def _top_peaks(spec_power, freqs, top_n, db_floor, skip_dc_bins):
    spec = np.asarray(spec_power)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return []
    db = 10.0 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > db_floor)
    cand = np.where(is_peak)[0] + 1
    cand = [int(c) for c in cand if c >= skip_dc_bins]
    cand.sort(key=lambda i: -spec[i])
    cand = cand[:top_n]
    return [
        {"freq_hz": float(freqs[i]),
         "amp_sq": float(spec[i]),
         "db_below_max": float(db[i])}
        for i in cand
    ]


# ============================================================================
# Atomic save helpers
# ============================================================================
def _atomic_save_npy(path, arr):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.save(f, arr)
    os.rename(tmp, path)


def _atomic_save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=2, default=float)
    os.rename(tmp, path)


# ============================================================================
# Single polygon-order worker
# ============================================================================
def run_single_polygon(args):
    n_fold, out_root = args
    out_dir = os.path.join(out_root, str(n_fold))
    os.makedirs(out_dir, exist_ok=True)

    # Resume support: skip if both result.json and ez_trace_center.npy exist.
    if (os.path.exists(os.path.join(out_dir, "result.json")) and
            os.path.exists(os.path.join(out_dir, "ez_trace_center.npy"))):
        return {"n_fold": n_fold, "status": "skip", "reason": "already_complete"}

    try:
        t_start = time.time()

        verts, faces = build_prism_vertices_and_faces(n_fold, PRISM_HEIGHT)
        sim = EMFDTD3DMaterial(Nx=NX, Ny=NX, Nz=NX, dx=DX)
        cx = cy = cz = NX // 2

        inner_mask, _wall_mask = build_polyhedral_pec_walls(
            sim, verts, faces, (cx, cy, cz), R_CELLS, wall_cells=WALL_CELLS,
        )

        # Vertex probe positions (cells, integer rounded).
        probes = []
        for v in verts:
            nv = np.array(v) / max(np.linalg.norm(v), 1e-10)
            ix = int(round(cx + nv[0] * R_CELLS * PROBE_RADIUS_FRAC))
            iy = int(round(cy + nv[1] * R_CELLS * PROBE_RADIUS_FRAC))
            iz = int(round(cz + nv[2] * R_CELLS * PROBE_RADIUS_FRAC))
            probes.append((ix, iy, iz))

        n_samp = STEPS // SAMPLE_EVERY
        ez_center = np.zeros(n_samp, dtype=np.float32)
        ez_verts = np.zeros((len(probes), n_samp), dtype=np.float32)

        dt = sim.dt
        sigma_t = DRIVE_PULSE_SIGMA_CYCLES / DRIVE_FREQ_HZ
        t0_drive = (STEPS * DRIVE_PULSE_T0_FRACTION) * dt

        sample_idx = 0
        for step in range(STEPS):
            t = step * dt
            sig = gaussian_pulse(t, t0_drive, sigma_t, DRIVE_FREQ_HZ)
            sim.Ez[cx, cy, cz] += sig
            sim.step()
            if step % SAMPLE_EVERY == 0 and sample_idx < n_samp:
                ez_center[sample_idx] = sim.field_component_at(cx, cy, cz, 'z')
                for i, (ix, iy, iz) in enumerate(probes):
                    if 0 <= ix < NX and 0 <= iy < NX and 0 <= iz < NX:
                        ez_verts[i, sample_idx] = sim.field_component_at(ix, iy, iz, 'z')
                sample_idx += 1

        elapsed_sim = time.time() - t_start

        # === Spectral analysis ===
        fs = 1.0 / (SAMPLE_EVERY * dt)
        freqs = np.fft.rfftfreq(n_samp, d=1.0 / fs)

        z_center = _hann_complex_rfft(ez_center)
        p_center = _power(z_center)

        z_verts = np.array([_hann_complex_rfft(ez_verts[i])
                            for i in range(ez_verts.shape[0])])  # (n_vert, n_bins)
        p_verts = _power(z_verts)

        # === Persist raw + complex FFT ===
        _atomic_save_npy(os.path.join(out_dir, "ez_trace_center.npy"), ez_center)
        _atomic_save_npy(os.path.join(out_dir, "ez_trace_vertices.npy"), ez_verts)
        _atomic_save_npy(os.path.join(out_dir, "ez_complex_fft_center.npy"),
                         z_center.astype(np.complex64))
        _atomic_save_npy(os.path.join(out_dir, "ez_complex_fft_vertices.npy"),
                         z_verts.astype(np.complex64))
        _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), freqs.astype(np.float32))

        # === Per-vertex summary ===
        per_vert = []
        vert_energies_ez = []           # signed Ez time-domain energy
        vert_energies_p_total = []      # spectral total power
        for i in range(ez_verts.shape[0]):
            e_time = float((ez_verts[i].astype(np.float64) ** 2).sum())
            vert_energies_ez.append(e_time)
            vert_energies_p_total.append(float(p_verts[i].sum()))
            per_vert.append({
                "vert_idx": i,
                "probe_xyz": list(probes[i]),
                "centroid_hz": _centroid_hz(p_verts[i], freqs),
                "peak_count_above_db_floor": _peak_count(p_verts[i], PEAK_DB_FLOOR),
                "top_peaks": _top_peaks(p_verts[i], freqs, PEAK_TOP_N,
                                         PEAK_DB_FLOOR, PEAK_SKIP_DC_BINS),
                "energy_time": e_time,
                "energy_spectrum": float(p_verts[i].sum()),
            })

        # === Uniformity error across vertices ===
        # The original HPC-039 reported "uniformity = min/max" of vertex
        # energies; "uniformity error" reported in the {7}-fold lock memo is
        # 1 - uniformity. We replicate both for direct cross-comparison.
        e_arr = np.array(vert_energies_p_total)
        if len(e_arr) > 0 and e_arr.max() > 0:
            uniformity = float(e_arr.min() / e_arr.max())
            uniformity_error = float(1.0 - uniformity)
            cv_pct = float(100.0 * np.std(e_arr) / np.mean(e_arr)) if np.mean(e_arr) > 0 else 0.0
        else:
            uniformity = 0.0
            uniformity_error = 1.0
            cv_pct = 0.0

        # === Centre summary ===
        center_summary = {
            "centroid_hz": _centroid_hz(p_center, freqs),
            "peak_count_above_db_floor": _peak_count(p_center, PEAK_DB_FLOOR),
            "top_peaks": _top_peaks(p_center, freqs, PEAK_TOP_N,
                                     PEAK_DB_FLOOR, PEAK_SKIP_DC_BINS),
            "energy_time": float((ez_center.astype(np.float64) ** 2).sum()),
            "energy_spectrum": float(p_center.sum()),
        }

        result = {
            "n_fold": n_fold,
            "status": "ok",
            "elapsed_sec": round(time.time() - t_start, 1),
            "fs_hz": float(fs),
            "n_samples": int(n_samp),
            "n_vertices": int(ez_verts.shape[0]),
            "drive_freq_hz": DRIVE_FREQ_HZ,
            "uniformity": uniformity,
            "uniformity_error": uniformity_error,
            "vertex_energy_cv_pct": cv_pct,
            "center": center_summary,
            "per_vertex": per_vert,
            "thresholds": {
                "peak_db_floor": PEAK_DB_FLOOR,
                "peak_skip_dc_bins": PEAK_SKIP_DC_BINS,
                "peak_top_n": PEAK_TOP_N,
            },
        }

        meta = {
            "n_fold": n_fold,
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "engine_probes_used": [
                "field_component_at(component='z')",
            ],
            "design_choices": [
                ("3D extruded prism (h=0.6) replaces the original 2D TM cavity. "
                 "Yee 3D allows the patched phase-preserving probe; integrated "
                 "over the prism axis it should reproduce the 2D TM eigenfreq "
                 "structure (cap modes folded into TM_mn0)."),
                ("Drive: Gaussian-windowed pulse at cavity centre (axial Ez). "
                 "Broadband enough to excite all low-order TM modes within "
                 "10 dB of the carrier."),
                ("Probes: signed Ez(t) at centre + each prism vertex (top + "
                 "bottom rings). Uniformity error compared across all 2N "
                 "vertices to mirror the original HPC-039 detector layout."),
                ("Phase preservation: complex rfft persisted alongside raw "
                 "Ez(t) so downstream consumers can compute coherence, group "
                 "delay, and per-bin phase without re-running the sim."),
            ],
            "config": {
                "polygon_order": n_fold,
                "prism_height": PRISM_HEIGHT,
                "Nx": NX, "Ny": NX, "Nz": NX, "dx": DX,
                "r_cells": R_CELLS, "wall_cells": WALL_CELLS,
                "steps": STEPS, "sample_every": SAMPLE_EVERY,
                "drive_freq_hz": DRIVE_FREQ_HZ,
                "drive_pulse_t0_fraction": DRIVE_PULSE_T0_FRACTION,
                "drive_pulse_sigma_cycles": DRIVE_PULSE_SIGMA_CYCLES,
                "probe_radius_frac": PROBE_RADIUS_FRAC,
            },
            "vertices_normalised": verts,
            "probe_xyz": [list(p) for p in probes],
            "inner_cell_count": int(inner_mask.sum()),
            "dt_s": float(dt),
            "fs_hz": float(fs),
            "elapsed_sim_sec": float(elapsed_sim),
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "thresholds": {
                "peak_db_floor": PEAK_DB_FLOOR,
                "peak_skip_dc_bins": PEAK_SKIP_DC_BINS,
                "peak_top_n": PEAK_TOP_N,
            },
        }

        _atomic_save_json(os.path.join(out_dir, "result.json"), result)
        _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)

        return {
            "n_fold": n_fold, "status": "ok",
            "elapsed": round(time.time() - t_start, 1),
            "uniformity": uniformity,
            "uniformity_error": uniformity_error,
            "out_dir": out_dir,
        }

    except Exception as e:
        import traceback
        return {"n_fold": n_fold, "status": "error",
                "reason": str(e), "trace": traceback.format_exc()}


# ============================================================================
# Main
# ============================================================================
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true",
                        help="Run only the first polygon (smallest, fastest end-to-end).")
    parser.add_argument("--workers", type=int, default=16,
                        help="Worker pool size (default 16).")
    parser.add_argument("--out-dir", type=str, default=OUT_DIR_DEFAULT,
                        help="Override output root.")
    parser.add_argument("--smoke-n-fold", type=int, default=POLYGON_ORDERS[0],
                        help="Polygon order to use for --smoke (default 3).")
    parser.add_argument("--smoke-steps", type=int, default=400,
                        help="Override step count for --smoke (default 400).")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)

    if args.smoke:
        # Reduce step count for quick end-to-end exercise.
        global STEPS
        STEPS = args.smoke_steps
        sweep = [(args.smoke_n_fold, args.out_dir)]
        n_workers = 1
    else:
        sweep = [(n, args.out_dir) for n in POLYGON_ORDERS]
        n_workers = min(args.workers, len(sweep), cpu_count())

    print("=" * 70)
    print("HPC-039 -- {7}-fold envelope-lock single-cavity, phase-preserving probes")
    print("=" * 70)
    print(f"  polygon orders : {[s[0] for s in sweep]}")
    print(f"  prism height   : {PRISM_HEIGHT}")
    print(f"  grid           : {NX}^3, dx={DX}, r_cells={R_CELLS}")
    print(f"  steps          : {STEPS}")
    print(f"  drive          : Gaussian pulse, f={DRIVE_FREQ_HZ/1e9:.2f} GHz")
    print(f"  out dir        : {args.out_dir}")
    print(f"  workers        : {n_workers}")
    print(f"  smoke          : {args.smoke}")
    print("=" * 70)

    t0 = time.time()
    if n_workers > 1:
        with Pool(n_workers) as pool:
            results = list(pool.imap_unordered(run_single_polygon, sweep))
    else:
        results = [run_single_polygon(a) for a in sweep]
    t_total = time.time() - t0

    n_ok = sum(1 for r in results if r["status"] == "ok")
    n_skip = sum(1 for r in results if r["status"] == "skip")
    n_err = sum(1 for r in results if r["status"] == "error")

    print()
    print(f"COMPLETE: ok={n_ok}, skip={n_skip}, error={n_err}, "
          f"wall={t_total:.0f}s ({t_total/60:.1f}min)")
    for r in sorted(results, key=lambda x: x.get("n_fold", 0)):
        if r["status"] == "ok":
            print(f"  N={r['n_fold']:>2} ok      elapsed={r['elapsed']:.1f}s "
                  f"unif={r['uniformity']:.4f}  err={r['uniformity_error']*100:.2f}%")
        elif r["status"] == "skip":
            print(f"  N={r['n_fold']:>2} skip    {r.get('reason','')}")
        else:
            print(f"  N={r['n_fold']:>2} ERROR   {r.get('reason','')}")
            if "trace" in r:
                print(r["trace"])

    sys.exit(0 if n_err == 0 else 1)


if __name__ == "__main__":
    main()
