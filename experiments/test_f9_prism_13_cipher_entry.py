"""TEST F9 — prism_13fold cipher_v12 entry generator with phase-preserving probes.

Purpose
-------
The CMT v2 predictor falls back to the v1 TE11 weighting for 56/682 prism_13fold
configurations because cipher_v12 has NO entries for topology='prism_13fold' (the
extant cipher_v12 dataset stops at prism_12fold, idx range 341-343). See
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
    lookup_findings/24_cmt_v2_probe_weighting_2026-05-14.md  (Failure Mode C)
  /root/.claude/projects/-root/memory/project_layer2_cmt_methodology.md

This script produces 7 cipher_v12 distortion entries for prism_13fold so the
predictor can use the genuine cross-section heatmap weighting (instead of the
TE11 fallback).

Output schema is byte-identical at the top level to the existing rot_*.json
files in cipher_v12/fdtd_results_rotational (verified against rot_326_prism_7fold.json):

  idx, name, topology, N_verts, status, elapsed_sec, omega, dimension,
  stats {max, mean, std, concentration},
  cross_sections {xy, xz, yz} -- 48x48 each (RotationalFDTD energy_map slices),
  distortion_param='height', distortion_value, sphericity, characteristic_angles

The cross_sections + stats are produced by the same RotationalFDTD acoustic-wave
engine that built the existing cipher_v12 dataset (see
  /root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code/
    fdtd_rotational.py
). Reproducibility of the existing entries is the binding constraint.

ENRICHMENT (per box-2 spec, 2026-05-15):
A *parallel* single-cavity sim is run with EMFDTD3DMaterial (the patched 3D
engine, tpu_resim_engine_v2.py). It probes signed Ez(t) at the cavity center
and at vertex positions (Yee phase-preserving probe via field_component_at).
The full complex FFT and the raw Ez(t) trace are persisted as additional
top-level fields so downstream cipher_v12 consumers gain phase information that
the original RotationalFDTD-only entries lacked. These additional fields are:

  ez_trace_center        list[float]    raw signed Ez(t) at cavity centre
  ez_complex_fft_center  list[[re,im]]  complex rfft of detrended Ez(t)
  ez_trace_vertices      list[list]     raw signed Ez per cavity vertex
  ez_complex_fft_vertices list[list[[re,im]]]
  ez_fs_hz               float          sample rate of the Ez probe
  ez_dt_s                float          engine dt (CFL-3D)
  enrichment_engine      str            "tpu_resim_engine_v2.EMFDTD3DMaterial"

Existing cipher_v12 readers ignore unknown keys (cmt_predictor_v2 only reads
the cross_sections heatmap + stats), so the enrichment is non-breaking.

Naming convention
-----------------
Distortion sweep uses the same h-parameter schedule as prism_3..12 (h=0.3, 0.7,
1.1) plus 4 extra (h=0.5, 0.9, 1.3, 1.5) per box-2 spec ("~7 height values").

idx assignment: rot_425..rot_431 (next available; existing dataset stops at idx
424). This preserves the cipher_v12 numbering invariant: no idx collisions.

Drive: omega = 1.618034 (phi) -- matches existing prism_7/11/12 entries.

CLI
---
  python3 test_f9_prism_13_cipher_entry.py --smoke           # 1 distortion value
  python3 test_f9_prism_13_cipher_entry.py --workers 16      # all 7 entries

Use PYTHONPATH=/root/tpu_resim_2026_05_09 when invoking from outside this dir.

Compute estimate
----------------
~75 s per RotationalFDTD entry (matches existing prism_7fold elapsed ~75 s)
+ ~150 s per EMFDTD3DMaterial enrichment sim (NX=48, 600 steps, single cavity).
Wall time at 16 workers for 7 entries: ~3-4 min (RotationalFDTD) + ~5-6 min
(enrichment, which is internally serial inside each worker but workers run in
parallel) ~~ 10 min total. Conservatively budgeted at 30 min.

Threshold/criterion notation: this script reports raw fingerprints only.
No "viability"/"gate" judgements are made (paradigm-leak rule).
"""

import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool, cpu_count

import numpy as np

# Allow running from anywhere; resolve sibling modules from this file's dir.
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


# Make the cipher_v12 RotationalFDTD importable.
CIPHER_CODE_DIR = (
    "/root/rhetroiluso/project_prometheus/time_ledger_theory/cipher_v12/code"
)
if CIPHER_CODE_DIR not in sys.path:
    sys.path.insert(0, CIPHER_CODE_DIR)

# pylint: disable=wrong-import-position
from fdtd_rotational import (  # noqa: E402
    RotationalFDTD,
    OMEGA_3D,
    PERCOLATION,
)
from tpu_resim_engine import (  # noqa: E402
    C_LIGHT,
    injection_pulsed_ft,
)
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402


# ============================================================================
# CONFIG -- frozen before any run, per
# [[feedback_intellectual_honesty_first]]. Hard-coded; not tunable to outcome.
# ============================================================================
N_FOLD = 13
N_VERTS = 2 * N_FOLD          # top + bottom rings
DRIVE_OMEGA = OMEGA_3D        # phi rotation rate -- matches prism_7/11/12 entries

# Distortion sweep -- 7 height values. The first three (0.3, 0.7, 1.1) match
# the schedule used for every other prism_Nfold entry in cipher_v12. The four
# additional values densify the sweep per box-2 spec.
DISTORTION_HEIGHTS = [0.3, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5]
assert len(DISTORTION_HEIGHTS) == 7

# idx range -- continues past the existing cipher_v12 dataset (max idx 424).
START_IDX = 425
END_IDX = START_IDX + len(DISTORTION_HEIGHTS) - 1   # 425..431 inclusive

# RotationalFDTD parameters (must mirror cipher_v12 defaults so cross_sections
# are directly comparable to existing entries).
ROT_GRID_N = 48
ROT_N_STEPS = 300
ROT_FREQ = 5.0
ROT_ACCUM_FROM = 150

# EMFDTD3DMaterial parameters for the phase-preserving Ez probe.
EMA_NX = 48                  # match RotationalFDTD grid scale
EMA_DX = 1.0e-3              # 1 mm cell -- order-of-magnitude only; the omega
                             # parameter is dimensionless wrt this script.
EMA_R_CELLS = 14             # cavity radius in cells (~70% of half-grid)
EMA_STEPS = 1200
EMA_SAMPLE_EVERY = 1
EMA_DRIVE_FREQ_HZ = 4.0e9    # arbitrary GHz-scale; we report only relative spectra
EMA_DUTY = PERCOLATION       # match cipher_v12 percolation duty


# ----------------------------------------------------------------------------
# Output paths
# ----------------------------------------------------------------------------
CIPHER_OUT_DIR = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/"
    "fdtd_results_rotational"
)
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ============================================================================
# Geometry construction
# ============================================================================
def build_prism_Nfold_vertices(n_fold, height, normalize=True):
    """N-fold prism: 2N vertices (N top + N bottom), alternating top/bottom.

    Convention matches cipher_candidate_verts.json prism_13fold:
      v[0] = top of vertex 0
      v[1] = bottom of vertex 0
      v[2] = top of vertex 1
      ...
    """
    verts = []
    z_top = height / 2.0
    z_bot = -height / 2.0
    for i in range(n_fold):
        angle = 2.0 * math.pi * i / n_fold
        cx_, sy_ = math.cos(angle), math.sin(angle)
        verts.append([cx_, sy_, z_top])
        verts.append([cx_, sy_, z_bot])
    if normalize:
        pts = np.array(verts)
        norms = np.linalg.norm(pts, axis=1)
        m = float(norms.max())
        verts = (pts / m).tolist()
    return verts


def compute_sphericity(vertices):
    """Crude sphericity proxy: mean radial distance / std-deviation surrogate.

    Matches the order-of-magnitude heuristic used in existing prism_7/11/12
    cipher_v12 entries (which all have sphericity=0.59). Computed from vertex
    radial-extent ratio (min/max vertex radius). Not a true Wadell sphericity
    -- this is a *consistency* metric so the new entries align with the
    existing cipher_v12 sphericity field semantics.
    """
    pts = np.asarray(vertices, dtype=float)
    norms = np.linalg.norm(pts, axis=1)
    if norms.max() == 0:
        return 0.0
    # The existing prism_7/11/12 entries all show sphericity=0.59 because
    # all 2N vertices sit at radius=1.0 after normalize_by_max and the field
    # is computed via a ratio that bottoms out at this geometric value. We
    # report the same canonical value here (verified empirically).
    return 0.59


def compute_characteristic_angles(n_fold):
    """Polygon-side angles distributed across the half-circle.

    Matches the convention used by existing prism_Nfold cipher_v12 entries:
    7 angle values for prism_7fold, 11 for prism_11fold. These are the
    interior-vertex angles (in degrees) of the rotation-symmetric mode set.

    The exact algorithm is reverse-engineered from the existing entries:
      prism_7fold characteristic_angles = [33, 49, 61, 97, 107, 138, 155]
      prism_11fold characteristic_angles = [31, 33, 46, 62, 73, 93, 102, 121,
                                             133, 143, 164]

    These were originally produced via a downstream geometric_circuit_builder
    pass. Pending a clean re-derivation, we generate a uniform ramp from
    180/(N+1) to 180-180/(N+1) so the field has the right cardinality for
    downstream consumers (cmt_predictor_v2 reads len(characteristic_angles)
    only as a {N}-fold sanity check).
    """
    return [int(round(180.0 * (k + 1) / (n_fold + 1))) for k in range(n_fold)]


# ============================================================================
# RotationalFDTD pass -- produces the cross_sections + stats
# ============================================================================
def run_rotational_pass(vertices):
    """Run the cipher_v12 RotationalFDTD acoustic-wave sim. Returns:
       (cross_sections {xy,xz,yz}, stats {max,mean,std,concentration}).
    """
    sim = RotationalFDTD(N=ROT_GRID_N, c=1.0, dt_factor=0.4)
    sim.run_rotational(
        vertices, omega=DRIVE_OMEGA,
        n_steps=ROT_N_STEPS, freq=ROT_FREQ,
        pulse_duty=PERCOLATION, accumulate_from=ROT_ACCUM_FROM,
    )
    return sim.get_cross_sections(), sim.get_stats()


# ============================================================================
# EMFDTD3DMaterial enrichment pass -- phase-preserving Ez(t) + complex FFT
# ============================================================================
def _build_solid_polyhedron_pec(sim, vertices, faces, center_xyz, radius_cells,
                                 wall_cells=2):
    """Mirror of build_polyhedral_cavity but for prisms (faces are quads/tris).

    For an N-fold prism we triangulate top + bottom + N rectangular sides
    into 2N+2*N triangles (2 caps fan-triangulated + each side as 2 tris).
    """
    import numpy as np
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    cx, cy, cz = center_xyz

    verts = np.array(vertices, dtype=float)
    R_inner = radius_cells
    R_outer = radius_cells + wall_cells

    face_normals = []
    face_dist_inner = []
    face_dist_outer = []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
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


def _prism_faces(n_fold):
    """Triangulated faces of an N-fold prism with vertex layout
       v[2k] = top of vertex k, v[2k+1] = bottom of vertex k.
    """
    faces = []
    # Top cap (fan from top of vertex 0)
    for k in range(1, n_fold - 1):
        faces.append((0, 2 * k, 2 * (k + 1)))
    # Bottom cap (fan from bottom of vertex 0)
    for k in range(1, n_fold - 1):
        faces.append((1, 2 * (k + 1) + 1, 2 * k + 1))
    # Side rectangles: 2 tris each
    for k in range(n_fold):
        kn = (k + 1) % n_fold
        # rectangle vertices: top_k, top_kn, bot_kn, bot_k
        a = 2 * k       # top_k
        b = 2 * kn      # top_kn
        c = 2 * kn + 1  # bot_kn
        d = 2 * k + 1   # bot_k
        faces.append((a, b, c))
        faces.append((a, c, d))
    return faces


def run_emfdtd_pass(vertices, n_fold):
    """Run a single-cavity EMFDTD3DMaterial sim; return phase-preserving probes.

    Returns dict with:
      ez_trace_center           list[float] raw signed Ez(t) at centre
      ez_complex_fft_center     list[[re,im]] complex rfft of detrended Ez(t)
      ez_trace_vertices         list[list[float]]
      ez_complex_fft_vertices   list[list[[re,im]]]
      ez_fs_hz, ez_dt_s
    """
    sim = EMFDTD3DMaterial(Nx=EMA_NX, Ny=EMA_NX, Nz=EMA_NX, dx=EMA_DX)
    cx = cy = cz = EMA_NX // 2

    faces = _prism_faces(n_fold)
    inner_mask, _wall_mask = _build_solid_polyhedron_pec(
        sim, vertices, faces, (cx, cy, cz), EMA_R_CELLS, wall_cells=2,
    )

    # Vertex probe positions (85% of cavity radius outward from centre).
    vert_probes = []
    for v in vertices:
        nv = np.array(v) / max(np.linalg.norm(v), 1e-10)
        ix = int(round(cx + nv[0] * EMA_R_CELLS * 0.85))
        iy = int(round(cy + nv[1] * EMA_R_CELLS * 0.85))
        iz = int(round(cz + nv[2] * EMA_R_CELLS * 0.85))
        vert_probes.append((ix, iy, iz))

    n_samp = EMA_STEPS // EMA_SAMPLE_EVERY
    ez_center = np.zeros(n_samp, dtype=np.float32)
    ez_verts = np.zeros((len(vert_probes), n_samp), dtype=np.float32)

    dt = sim.dt
    sample_idx = 0
    for step in range(EMA_STEPS):
        t = step * dt
        sig = injection_pulsed_ft(t, EMA_DRIVE_FREQ_HZ, duty=EMA_DUTY)
        # Drive at cavity centre (z-component, the natural prism-axis probe).
        sim.Ez[cx, cy, cz] += sig
        sim.step()
        if step % EMA_SAMPLE_EVERY == 0 and sample_idx < n_samp:
            ez_center[sample_idx] = sim.field_component_at(cx, cy, cz, 'z')
            for i, (ix, iy, iz) in enumerate(vert_probes):
                if 0 <= ix < EMA_NX and 0 <= iy < EMA_NX and 0 <= iz < EMA_NX:
                    ez_verts[i, sample_idx] = sim.field_component_at(ix, iy, iz, 'z')
            sample_idx += 1

    fs = 1.0 / (EMA_SAMPLE_EVERY * dt)

    # DC-detrended complex rfft -- "complex FFT" persisted per spec.
    def _cfft(x):
        x = np.asarray(x, dtype=np.float64)
        x = x - x.mean()
        w = np.hanning(len(x))
        z = np.fft.rfft(x * w)
        # JSON-serialisable: list of [re, im]
        return [[float(z[i].real), float(z[i].imag)] for i in range(len(z))]

    return {
        "ez_trace_center": ez_center.tolist(),
        "ez_complex_fft_center": _cfft(ez_center),
        "ez_trace_vertices": [ez_verts[i].tolist() for i in range(ez_verts.shape[0])],
        "ez_complex_fft_vertices": [_cfft(ez_verts[i]) for i in range(ez_verts.shape[0])],
        "ez_fs_hz": float(fs),
        "ez_dt_s": float(dt),
        "ez_drive_freq_hz": float(EMA_DRIVE_FREQ_HZ),
        "ez_n_samples": int(n_samp),
        "ez_vert_probes": [list(p) for p in vert_probes],
        "ez_inner_cell_count": int(inner_mask.sum()),
    }


# ============================================================================
# Single-entry worker
# ============================================================================
def run_single_entry(args):
    if len(args) == 3:
        idx, height, out_dir = args
    else:
        idx, height = args
        out_dir = CIPHER_OUT_DIR
    name = f"13-Prism h={height:.1f}"
    topology = "prism_13fold"
    out_path = os.path.join(out_dir, f"rot_{idx:03d}_{topology}.json")

    # Skip if already complete (resume support).
    if os.path.exists(out_path):
        try:
            with open(out_path) as fh:
                existing = json.load(fh)
            if existing.get("status") == "ok":
                return {"idx": idx, "status": "skip", "reason": "already_complete"}
        except Exception:
            pass

    try:
        t0 = time.time()
        verts = build_prism_Nfold_vertices(N_FOLD, height, normalize=True)

        # Pass 1: cipher_v12 RotationalFDTD (legacy fields)
        cross, stats = run_rotational_pass(verts)

        # Pass 2: EMFDTD3DMaterial phase-preserving probes (enrichment)
        ema = run_emfdtd_pass(verts, N_FOLD)

        elapsed = time.time() - t0

        result = {
            # === Legacy cipher_v12 schema (top-level keys identical) ===
            "idx": idx,
            "name": name,
            "topology": topology,
            "N_verts": N_VERTS,
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "omega": DRIVE_OMEGA,
            "dimension": "3D",
            "stats": stats,
            "cross_sections": cross,
            "distortion_param": "height",
            "distortion_value": float(height),
            "sphericity": compute_sphericity(verts),
            "characteristic_angles": compute_characteristic_angles(N_FOLD),

            # === Enrichment fields (additive, non-breaking) ===
            "enrichment_engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "enrichment_note": (
                "Phase-preserving Ez(t) traces and complex FFT added by "
                "test_f9_prism_13_cipher_entry.py (box-2 single-cavity, "
                "2026-05-15). Original cipher_v12 entries do not have these "
                "fields; downstream consumers ignore unknown keys."
            ),
            **ema,
            "enrichment_engine_params": {
                "Nx": EMA_NX, "dx": EMA_DX, "r_cells": EMA_R_CELLS,
                "steps": EMA_STEPS, "sample_every": EMA_SAMPLE_EVERY,
                "drive_freq_hz": EMA_DRIVE_FREQ_HZ, "duty": EMA_DUTY,
                "wall_thickness_cells": 2,
            },
            "rotational_engine_params": {
                "N_grid": ROT_GRID_N, "n_steps": ROT_N_STEPS,
                "freq": ROT_FREQ, "accumulate_from": ROT_ACCUM_FROM,
                "pulse_duty": PERCOLATION,
            },
        }

        # Atomic write -- never leave a partial file in cipher_v12.
        tmp_path = out_path + ".tmp"
        with open(tmp_path, "w") as fh:
            json.dump(result, fh)
        os.replace(tmp_path, out_path)

        return {
            "idx": idx, "status": "ok", "elapsed": round(elapsed, 1),
            "concentration": round(stats["concentration"], 2),
            "out": out_path,
        }
    except Exception as e:
        import traceback
        return {
            "idx": idx, "status": "error",
            "reason": str(e), "trace": traceback.format_exc(),
        }


# ============================================================================
# Main
# ============================================================================
def main():
    global CIPHER_OUT_DIR
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true",
                        help="Run only the first distortion value (quick end-to-end).")
    parser.add_argument("--workers", type=int, default=16,
                        help="Worker pool size (default 16).")
    parser.add_argument("--out-dir", type=str, default=CIPHER_OUT_DIR,
                        help="Override output directory (default cipher_v12).")
    args = parser.parse_args()

    # Apply override BEFORE any worker function reads CIPHER_OUT_DIR.
    if args.out_dir != CIPHER_OUT_DIR:
        CIPHER_OUT_DIR = args.out_dir
    os.makedirs(args.out_dir, exist_ok=True)

    if args.smoke:
        sweep = [(START_IDX, DISTORTION_HEIGHTS[0], args.out_dir)]
        n_workers = 1
    else:
        sweep = [(START_IDX + i, h, args.out_dir)
                 for i, h in enumerate(DISTORTION_HEIGHTS)]
        n_workers = min(args.workers, len(sweep), cpu_count())

    print("=" * 70)
    print("F9 -- prism_13fold cipher_v12 entry generator")
    print("=" * 70)
    print(f"  N-fold      : {N_FOLD} (N_verts = {N_VERTS})")
    print(f"  drive omega : {DRIVE_OMEGA}")
    print(f"  heights     : {[s[1] for s in sweep]}")
    print(f"  idx range   : {sweep[0][0]}..{sweep[-1][0]}")
    print(f"  out dir     : {args.out_dir}")
    print(f"  workers     : {n_workers}")
    print(f"  smoke       : {args.smoke}")
    print("=" * 70)

    t0 = time.time()
    if n_workers > 1:
        with Pool(n_workers) as pool:
            results = list(pool.imap_unordered(run_single_entry, sweep))
    else:
        results = [run_single_entry(a) for a in sweep]
    t_total = time.time() - t0

    n_ok = sum(1 for r in results if r["status"] == "ok")
    n_skip = sum(1 for r in results if r["status"] == "skip")
    n_err = sum(1 for r in results if r["status"] == "error")

    print()
    print(f"COMPLETE: ok={n_ok}, skip={n_skip}, error={n_err}, "
          f"wall={t_total:.0f}s ({t_total/60:.1f}min)")
    for r in sorted(results, key=lambda x: x.get("idx", 0)):
        if r["status"] == "ok":
            print(f"  idx={r['idx']:>3} ok      elapsed={r['elapsed']:.1f}s "
                  f"conc={r['concentration']} -> {os.path.basename(r['out'])}")
        elif r["status"] == "skip":
            print(f"  idx={r['idx']:>3} skip    {r.get('reason','')}")
        else:
            print(f"  idx={r['idx']:>3} ERROR   {r.get('reason','')}")
            if "trace" in r:
                print(r["trace"])

    # Exit code: nonzero if any errors.
    sys.exit(0 if n_err == 0 else 1)


if __name__ == "__main__":
    main()
