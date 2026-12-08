"""TEST POLYHEDRAL — F3: 4-polytope sweep at K=8 drive ratio (1.8393).

Pre-registered description: queued via session-checklist 2026-05-14 as
QUEUED-HETZNER F3. Mirror of the original cipher_v12 fdtd_results_4d
producer (fdtd_geometric_cavity.py, 2026-04-09) and of F2 (this script's
sibling test_polyhedral_5d_k5_drive.py), with:

  1. Drive frequency scaled to the K=8 (tribonacci) ratio = 1.8393 ×
     the K=2 (Fibonacci) base. Per Thread 25
     (lookup_findings/25_dataset_5d6d_inventory_2026-05-14.md), the
     "6D" label is a DRIVE-PROGRAM axis, NOT a 6-dimensional spatial
     polytope. Cavity geometry is still 3D projections of 4-polytopes.

     Ratio reconciled 2026-05-15: the existing atom_freq_sweep 6D files
     use 1.8393 (tribonacci constant) per `dim_ratio` column documented
     in finding doc 25. The task-brief value (1.928, "octanacci limit")
     was an error in the brief. This script uses 1.8393 to keep cross-K
     analysis consistent with the existing dataset; future analyses
     comparing F3 output to atom_freq_sweep 6D entries will line up.

  2. Engine swap: original used a custom standalone scalar-wave solver;
     this script uses the patched phase-preserving EM Yee solver
     (tpu_resim_engine_v2.EMFDTD3DMaterial as EMFDTD3D), so probes
     return signed Ex/Ey/Ez (no DC-bin FFT artifact) and complex FFT
     spectra are persisted alongside legacy squared-magnitude.

  3. Persistence pattern follows the 2026-05-14 producer-protocol fix
     applied to test_jj_fibonacci_stack.py — both legacy fields
     (cross-sections, peak_field, stats) AND new complex FFT + raw Ez
     time-domain trace per vertex probe + central probe. Storage cost
     ~6× legacy per shape, trivial vs FDTD compute.

CLI:
  python test_polyhedral_6d_k8_drive.py --smoke              # 1 shape, ~30 sec
  python test_polyhedral_6d_k8_drive.py                      # full sweep, 16 workers
  python test_polyhedral_6d_k8_drive.py --workers 8          # custom worker count

Output: cipher_v12/fdtd_results_6d/fdtd_NNN_topology.json
        + per-shape .npy bundle for the time-domain traces and complex spectra.
"""

import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    C_LIGHT,
    injection_pulsed_ft,
)
from tpu_resim_engine_v2 import EMFDTD3DMaterial as EMFDTD3D  # noqa: F811

try:
    from scipy.spatial import ConvexHull, Delaunay
except ImportError:
    ConvexHull = None
    Delaunay = None


# ============================================================================
# Constants
# ============================================================================
# Drive ratio per Thread 25 dim_context table:
#   K=2 (Fibonacci, 3D)   ratio = 1.618
#   K=3 (Tribonacci, 4D)  ratio = 1.707
#   K=5 (Pentanacci, 5D)  ratio = 1.755
#   K=8 (Tribonacci, 6D)  ratio = 1.8393  <-- this script (matches atom_freq_sweep)
DRIVE_RATIO_K2_BASE = 1.618
DRIVE_RATIO = 1.8393
DIM_LABEL = "6D"
K_NACCI = 8

NX = NY = NZ = 64       # grid resolution; matches engine_v2 default scale
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
SAMPLE_EVERY = 2

# Drive freq sweep around the K-nacci ratio. Single point keeps the
# original 4D producer's "one drive per shape" pattern; we add 3 points
# (low, on-ratio, high) so each shape produces a small fingerprint
# spread useful for downstream regression. Disable via --single-drive.
DRIVE_FACTORS = [
    DRIVE_RATIO * 0.9,   # below K-nacci
    DRIVE_RATIO,         # on K-nacci
    DRIVE_RATIO * 1.1,   # above K-nacci
]

# Phys-time budget per sim. The original 4D producer used ~250 steps
# at a 48-grid; here at 64-grid we want ~3000 steps for a clean FFT.
N_STEPS = 3000
DECOH = 0.30  # injection duty fraction = 0.70 — moderate cooling

# Output dirs
DB_PATH = (
    "/root/rhetroiluso/project_prometheus/time_ledger_theory/"
    "cipher_v12/code/geometric_4d_database.json"
)
OUTPUT_DIR = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/"
    "cipher_v12/fdtd_results_6d"
)
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================================
# Cavity mask construction (mirrors original fdtd_geometric_cavity.py
# set_cavity_from_vertices but uses Delaunay for speed)
# ============================================================================

def make_cavity_mask(verts_raw, N=NX):
    """Build a 3D PEC wall mask from convex hull of vertices.

    Returns (inner_mask, wall_mask, was_coplanar). wall_mask is what's
    passed to sim.set_conductor; inner_mask is the cavity interior.
    """
    if Delaunay is None:
        raise RuntimeError("scipy.spatial.Delaunay required")
    verts = np.asarray(verts_raw, dtype=float)
    if len(verts) < 4:
        # Need at least 4 non-coplanar verts for a 3D hull
        return None, None, True

    # Center + normalize so largest vertex sits at 0.7 of grid radius
    norms = np.linalg.norm(verts, axis=1, keepdims=True)
    norms[norms < 1e-10] = 1.0
    verts_n = verts / norms.max() * 0.7

    # Coplanarity test
    centered = verts_n - verts_n.mean(axis=0)
    _, s, _ = np.linalg.svd(centered)
    coplanar = s[-1] < 1e-6

    # Build inner mask via Delaunay containment
    try:
        if coplanar:
            # Slightly perturb in z to avoid Delaunay degeneracy.
            # Same trick the JJ producer uses for planar shapes.
            verts_p = verts_n + np.random.normal(0, 1e-3, verts_n.shape)
            d = Delaunay(verts_p)
        else:
            d = Delaunay(verts_n)
    except Exception:
        return None, None, coplanar

    # Test grid points in [-1, 1]^3
    axis = np.linspace(-1.0, 1.0, N, dtype=np.float32)
    X, Y, Z = np.meshgrid(axis, axis, axis, indexing='ij')
    pts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
    inside = d.find_simplex(pts) >= 0
    inner = inside.reshape(N, N, N)

    # Wall = thin shell just outside inner. Erosion-dilation difference.
    # Approximate via 1-cell dilation of inner minus inner.
    dilated = np.zeros_like(inner)
    dilated[1:, :, :] |= inner[:-1, :, :]
    dilated[:-1, :, :] |= inner[1:, :, :]
    dilated[:, 1:, :] |= inner[:, :-1, :]
    dilated[:, :-1, :] |= inner[:, 1:, :]
    dilated[:, :, 1:] |= inner[:, :, :-1]
    dilated[:, :, :-1] |= inner[:, :, 1:]
    wall = dilated & ~inner
    return inner, wall, coplanar


def vertex_grid_positions(verts_raw, N=NX):
    """Map normalized vertex positions onto grid indices for probe placement."""
    verts = np.asarray(verts_raw, dtype=float)
    norms = np.linalg.norm(verts, axis=1)
    nmax = norms.max() if len(norms) else 1.0
    if nmax < 1e-10:
        nmax = 1.0
    # Place probes at 0.85 * the cavity radius (fraction) so they're
    # safely inside the wall, matching the JJ producer convention.
    frac = 0.85
    c = N // 2
    positions = []
    for v in verts:
        pos = v / nmax * (N // 2) * 0.7 * frac  # 0.7 = same scale as mask
        ix, iy, iz = int(c + pos[0]), int(c + pos[1]), int(c + pos[2])
        ix = max(1, min(N - 2, ix))
        iy = max(1, min(N - 2, iy))
        iz = max(1, min(N - 2, iz))
        positions.append((ix, iy, iz))
    return positions


# ============================================================================
# Single-shape FDTD run
# ============================================================================

def run_one(args):
    """Run FDTD for one (shape_entry, drive_factor) combo.

    Persists JSON (legacy schema) + .npy bundle (complex FFT + raw Ez
    traces, per the 2026-05-14 producer-protocol fix).
    """
    idx, entry, drive_idx, drive_factor, output_dir = args
    name = entry.get("name", f"shape_{idx}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", len(entry.get("vertices", [])))
    vertices = entry.get("vertices", [])

    fname = f"fdtd_{idx:03d}_{topology}_drive{drive_idx}.json"
    fpath = os.path.join(output_dir, fname)
    if os.path.exists(fpath):
        return {"idx": idx, "drive_idx": drive_idx, "status": "cached"}

    if len(vertices) < 4:
        return {"idx": idx, "name": name, "drive_idx": drive_idx,
                "status": "skip", "reason": "<4 vertices"}

    t0 = time.time()
    try:
        inner, wall, was_coplanar = make_cavity_mask(vertices, N=NX)
        if inner is None or inner.sum() < 100:
            return {"idx": idx, "name": name, "drive_idx": drive_idx,
                    "status": "skip", "reason": "cavity_too_small"}

        sim = EMFDTD3D(NX, NY, NZ, DX)
        sim.set_conductor(wall)

        # Drive frequency: K-nacci ratio × fundamental, scaled by drive_factor
        f_drive = drive_factor * F_FUNDAMENTAL

        # Probe positions: cavity center + each vertex
        c = (NX // 2, NY // 2, NZ // 2)
        vert_pos = vertex_grid_positions(vertices, N=NX)
        n_probes = len(vert_pos)

        # Sample buffers — both legacy magnitude and signed Ez component
        n_samples = N_STEPS // SAMPLE_EVERY
        center_field_mag = np.zeros(n_samples, dtype=np.float32)
        center_field_ez = np.zeros(n_samples, dtype=np.float32)
        vert_field_mag = np.zeros((n_probes, n_samples), dtype=np.float32)
        vert_field_ez = np.zeros((n_probes, n_samples), dtype=np.float32)

        # Energy accumulator for legacy cross_sections + peak_field outputs
        energy = np.zeros((NX, NY, NZ), dtype=np.float32)
        accumulate_from = N_STEPS // 2
        acc_count = 0

        dt = sim.dt
        duty = 1.0 - DECOH
        sample_idx = 0

        for step in range(N_STEPS):
            t = step * dt
            sig = injection_pulsed_ft(t, f_drive, duty=duty)
            # Inject at cavity center
            sim.Ez[c[0], c[1], c[2]] += sig
            # Add small Gaussian spread (matches original 5x5x5 source)
            for di in range(-1, 2):
                for dj in range(-1, 2):
                    for dk in range(-1, 2):
                        if di == 0 and dj == 0 and dk == 0:
                            continue
                        ii, jj, kk = c[0] + di, c[1] + dj, c[2] + dk
                        sim.Ez[ii, jj, kk] += sig * 0.5 * math.exp(
                            -(di*di + dj*dj + dk*dk) / 2.0)
            sim.step()

            if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
                center_field_mag[sample_idx] = sim.field_magnitude_at(*c)
                center_field_ez[sample_idx] = sim.field_component_at(
                    *c, component='z')
                for i, p in enumerate(vert_pos):
                    vert_field_mag[i, sample_idx] = sim.field_magnitude_at(*p)
                    vert_field_ez[i, sample_idx] = sim.field_component_at(
                        *p, component='z')
                sample_idx += 1

            if step >= accumulate_from:
                # Accumulate squared E-field magnitude per cell
                e_squared = sim.Ex**2 + sim.Ey**2 + sim.Ez**2
                energy += e_squared
                acc_count += 1

        if acc_count > 0:
            energy /= acc_count

        # Stats over inner cavity
        em = energy[inner]
        if len(em) > 0 and np.mean(em) > 0:
            stats = {
                "max": float(np.max(em)),
                "mean": float(np.mean(em)),
                "std": float(np.std(em)),
                "concentration": float(np.max(em) / np.mean(em)),
            }
        else:
            stats = {"max": 0.0, "mean": 0.0, "std": 0.0, "concentration": 0.0}

        # Legacy 2D cross sections + peak_field (instantaneous final-step)
        cz = NZ // 2
        cy = NY // 2
        cx = NX // 2
        cross_sections = {
            "xy": energy[:, :, cz].tolist(),
            "xz": energy[:, cy, :].tolist(),
            "yz": energy[cx, :, :].tolist(),
        }
        Ez_now = sim.Ez
        Ex_now = sim.Ex
        Ey_now = sim.Ey
        peak_inst = Ex_now**2 + Ey_now**2 + Ez_now**2
        peak_field = {
            "xy": peak_inst[:, :, cz].tolist(),
            "xz": peak_inst[:, cy, :].tolist(),
            "yz": peak_inst[cx, :, :].tolist(),
        }

        # Spectra — both legacy |FFT|^2 and complex FFT
        fs = 1.0 / (SAMPLE_EVERY * dt)
        freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
        w = np.hanning(n_samples)

        def spec_complex(x):
            return np.fft.rfft(x * w)

        center_spec_complex = spec_complex(center_field_ez)
        center_spec_legacy = np.abs(spec_complex(center_field_mag)) ** 2
        vert_spec_complex = np.array(
            [spec_complex(vert_field_ez[i]) for i in range(n_probes)])
        vert_spec_legacy = np.array(
            [np.abs(spec_complex(vert_field_mag[i])) ** 2
             for i in range(n_probes)])

        elapsed = time.time() - t0

        # Persist .npy bundle (complex FFT + raw Ez traces) — atomic
        npy_dir = os.path.join(output_dir, f"npy_{idx:03d}_drive{drive_idx}")
        os.makedirs(npy_dir, exist_ok=True)

        def _atomic_save(path, arr):
            tmp = path + ".tmp"
            with open(tmp, "wb") as f:
                np.save(f, arr)
            os.rename(tmp, path)

        _atomic_save(os.path.join(npy_dir, "freqs.npy"), freqs)
        _atomic_save(os.path.join(npy_dir, "center_spec_complex.npy"),
                     center_spec_complex)
        _atomic_save(os.path.join(npy_dir, "vert_spec_complex.npy"),
                     vert_spec_complex)
        _atomic_save(os.path.join(npy_dir, "center_field_ez_trace.npy"),
                     center_field_ez)
        _atomic_save(os.path.join(npy_dir, "vert_field_ez_trace.npy"),
                     vert_field_ez)
        _atomic_save(os.path.join(npy_dir, "center_spec_legacy.npy"),
                     center_spec_legacy)
        _atomic_save(os.path.join(npy_dir, "vert_spec_legacy.npy"),
                     vert_spec_legacy)

        result = {
            "idx": idx,
            "name": name,
            "topology": topology,
            "N_verts": N_verts,
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "stats": stats,
            "cross_sections": cross_sections,
            "peak_field": peak_field,
            "distortion_param": entry.get("distortion_param", "none"),
            "distortion_value": entry.get("distortion_value", 0),
            "sphericity": entry.get("sphericity", 0),
            "characteristic_angles": entry.get("characteristic_angles", []),
            # NEW fields specific to F2 (5D drive program)
            "dim_context": DIM_LABEL,
            "k_nacci": K_NACCI,
            "drive_ratio_base": DRIVE_RATIO,
            "drive_ratio_k2_baseline": DRIVE_RATIO_K2_BASE,
            "drive_idx": drive_idx,
            "drive_factor": round(drive_factor, 4),
            "drive_freq_hz": float(f_drive),
            "f_fundamental_hz": float(F_FUNDAMENTAL),
            "decoh": DECOH,
            "grid": NX,
            "n_steps": N_STEPS,
            "sample_every": SAMPLE_EVERY,
            "dt_sample_s": float(SAMPLE_EVERY * dt),
            "coplanar_fix": bool(was_coplanar),
            "cavity_cells": int(inner.sum()),
            "n_probes": n_probes,
            "npy_bundle": os.path.basename(npy_dir),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "axis_note": ("dim_context is the DRIVE-PROGRAM axis "
                          "(K-nacci ratio of injection frequency), "
                          "NOT a 5-spatial-dimension polytope. "
                          "Cavity is still a 3D projection of a 4-polytope."),
        }

        # Atomic JSON write
        tmp = fpath + ".tmp"
        with open(tmp, "w") as f:
            json.dump(result, f)
        os.rename(tmp, fpath)

        return {"idx": idx, "name": name, "drive_idx": drive_idx,
                "status": "ok", "elapsed": round(elapsed, 1),
                "concentration": round(stats["concentration"], 2),
                "cells": int(inner.sum())}

    except Exception as e:
        import traceback
        return {"idx": idx, "name": name, "drive_idx": drive_idx,
                "status": "error", "reason": f"{e!r}",
                "traceback": traceback.format_exc()[:500]}


# ============================================================================
# Driver
# ============================================================================

def load_database(path=DB_PATH):
    with open(path) as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="run smoke test (1 shape × 1 drive point)")
    ap.add_argument("--workers", type=int, default=16,
                    help="parallel worker count (default 16, BOX-2 capacity)")
    ap.add_argument("--single-drive", action="store_true",
                    help="use only the on-ratio drive point (1 per shape)")
    ap.add_argument("--db", default=DB_PATH, help="path to polytope database")
    ap.add_argument("--out", default=OUTPUT_DIR, help="output directory")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)

    database = load_database(args.db)

    if args.single_drive:
        drive_factors = [DRIVE_RATIO]
    else:
        drive_factors = DRIVE_FACTORS

    # Build task list
    if args.smoke:
        tasks = [(0, database[0], 1, DRIVE_RATIO, args.out)]
        print(f"SMOKE TEST (F3: K={K_NACCI}, ratio={DRIVE_RATIO}): "
              f"1 shape × 1 drive point")
    else:
        tasks = []
        for idx, entry in enumerate(database):
            for di, df in enumerate(drive_factors):
                tasks.append((idx, entry, di, df, args.out))
        print(f"F3 — POLYHEDRAL 6D K=8 DRIVE SWEEP")
        print(f"  Database: {args.db}")
        print(f"  Output:   {args.out}")
        print(f"  Shapes:   {len(database)}")
        print(f"  Drive points per shape: {len(drive_factors)}  "
              f"(factors: {[round(d,4) for d in drive_factors]})")
        print(f"  Total tasks: {len(tasks)}")
        print(f"  Workers:  {args.workers}")
        print(f"  Engine:   tpu_resim_engine_v2.EMFDTD3DMaterial "
              f"(phase-preserving)")
        print(f"  Drive-axis note: K-nacci ratio is a DRIVE-PROGRAM axis, "
              f"NOT a spatial polytope (per Thread 25).")

    t0 = time.time()
    counts = {"ok": 0, "cached": 0, "skip": 0, "error": 0}

    if args.smoke or args.workers == 1:
        # Serial — easier to read smoke output
        for r in map(run_one, tasks):
            s = r.get("status", "unknown")
            counts[s] = counts.get(s, 0) + 1
            print(f"  {r}")
    else:
        with Pool(args.workers) as pool:
            for i, r in enumerate(pool.imap_unordered(run_one, tasks)):
                s = r.get("status", "unknown")
                counts[s] = counts.get(s, 0) + 1
                if (i + 1) % 8 == 0 or i < 6 or s in ("error", "skip"):
                    el = time.time() - t0
                    eta_min = el / max(i + 1, 1) * (len(tasks) - i - 1) / 60
                    print(f"  [{i+1:4d}/{len(tasks)}] "
                          f"{r.get('name','?')[:30]:30s} drive{r.get('drive_idx','?')} "
                          f"{s} eta~{eta_min:.1f}min", flush=True)

    el = time.time() - t0
    print()
    print(f"DONE in {el:.0f}s ({el/60:.1f} min)  counts={counts}")


if __name__ == "__main__":
    main()
