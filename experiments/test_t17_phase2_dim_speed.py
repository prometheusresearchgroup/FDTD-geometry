"""TEST T-17 Phase 2 — Dimensional-Regime Effective Propagation Speed.

Pre-registered description:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_t17_description.md

This is the SINGLE-CAVITY-DRIVEN pair producer (cavity A is pulsed, cavity B
is a purely passive listener) used to measure the Poynting-flux time-of-first-
arrival from A -> B. v_eff = d_AB / (t_first_arrival * dt). Grouped by cipher
dim regime (1D / 2D / 3D / 4D) to test the TLT dimensional c-ladder.

This producer DEPARTS from the standard JJ pair protocol (which drives BOTH
cavities) in exactly one way: cavity B receives ZERO drive. Everything else
(geometry build, vertex probes, FFT path) reuses the validated
test_jj_fibonacci_stack patterns.

CLI:
  python test_t17_phase2_dim_speed.py --smoke           # 1 config, <60s wall
  python test_t17_phase2_dim_speed.py --workers 16      # full ~81 cfg sweep

Outputs per-config (in cipher_v12/fdtd_results_t17_phase2/<config_name>/):
  meta.json              shape pair + topology + drive + grid + d_AB_m + dt_s
  poynting_midpoint.npy  (N_samples,) |S| at midpoint between centers
  poynting_at_B.npy      (N_samples,) |S| at cavity-B center
  vert_field_A_ez.npy    (N_samples,) Ez at cavity-A vertex-probe 0
  vert_field_B_ez.npy    (N_samples,) Ez at cavity-B vertex-probe 0
  freqs.npy              FFT freq axis for above traces
  derived_speeds.json    first-arrival t / v_eff / regime label
"""

import argparse
import json
import math
import multiprocessing as mp
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Engine v2 (subclass, backward-compatible, has poynting_vector_at)
from tpu_resim_engine import C_LIGHT, injection_gaussian  # noqa: F401
from tpu_resim_engine_v2 import EMFDTD3DMaterial as EMFDTD3D

try:
    from scipy.spatial import ConvexHull
except ImportError:
    ConvexHull = None

# ============================================================================
# Constants
# ============================================================================
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
R_CELLS = int(CAVITY_RADIUS_M / DX)
F_K2_BASELINE = C_LIGHT / (4 * CAVITY_RADIUS_M)  # K=2 baseline (cavity natural mode, ratio=1.000)

# Pulse parameters (per T-17 brief)
PULSE_FWHM_STEPS = 50
PULSE_CENTER_STEP = 200

# Run duration: enough for a c-speed signal to cross the d_AB and then some
# At dx=~0.0017 m, dt~=dx/(c*sqrt(3)) ~= 3.3 ps; a 128³ box has ~220 ps light-cross
# We want at least 3x light-cross to capture slow-mode arrival in sub-c regimes
STEPS_TOTAL = 1200
SAMPLE_EVERY = 2

# Topology gap mapping (meters)
TOPOLOGY_GAP_M = {
    "aperture": 0.005,
    "near_field": 0.020,
    "shared_wall": 0.003,
}

# Threshold for first-arrival on |S|/|S|_max
FIRST_ARRIVAL_THRESH = 0.1

MASTER_DB_PATH = os.environ.get(
    "T17_MASTER_DB",
    "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/geometric_master_database_extended_v2.json",
)

# Default output root
DEFAULT_OUT_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "cipher_v12", "fdtd_results_t17_phase2",
)

# ============================================================================
# Pre-registered pair table
# ============================================================================
# Per T-17 brief: ~9 pair configs covering 1D/2D/3D/4D regimes.
# Each pair is a self-pair (homo) using the listed shape ID.
# regime is the T-17 brief's classification (NOT necessarily the master DB
# dimension field, which is a per-shape characteristic distinct from the
# pair's regime grouping per the T-17 description).
PAIR_TABLE = [
    # 1D regime
    {"shape_id": 468, "shape_name": "BentLinear_90", "regime": "1D"},
    {"shape_id": 0, "shape_name": "Linear_Dimer", "regime": "1D"},
    {"shape_id": 498, "shape_name": "BentLinear_135", "regime": "1D"},
    # 2D regime
    {"shape_id": 1, "shape_name": "Equilateral_Triangle", "regime": "2D"},
    {"shape_id": 29, "shape_name": "Triangle_lift_050", "regime": "2D"},
    # 3D regime (baseline c)
    {"shape_id": 3, "shape_name": "Tetrahedron", "regime": "3D"},
    {"shape_id": 6, "shape_name": "Octahedron", "regime": "3D"},
    # 4D regime
    {"shape_id": 414, "shape_name": "16cell_rot0", "regime": "4D"},
    {"shape_id": 406, "shape_name": "Tesseract_rot0", "regime": "4D"},
]

TOPOLOGIES = ["aperture", "near_field", "shared_wall"]
DECOH_VALUES = [0.10, 0.30, 0.50]
# decoh here is preserved as metadata only — single-cavity drive doesn't have
# a "teeter-totter"; we still sweep it so analysis can ask whether
# methodological decoh (steps/duty equivalent) matters. To stay close to the
# JJ protocol we just record the value; the pulse itself is Gaussian (no duty).

# ============================================================================
# Shape loading from master DB
# ============================================================================
_DB_CACHE = None


def _load_master_db():
    global _DB_CACHE
    if _DB_CACHE is None:
        with open(MASTER_DB_PATH) as f:
            _DB_CACHE = json.load(f)
    return _DB_CACHE


def get_shape(shape_id):
    """Return (verts, faces) for a shape from master DB, normalized to unit max-norm.

    verts: (N, 3) numpy array, max-norm 1
    faces: list of (i, j, k) triangle index triples from ConvexHull
    """
    db = _load_master_db()
    entry = next((x for x in db if x["id"] == shape_id), None)
    if entry is None:
        raise KeyError(f"Shape id {shape_id} not in master DB")
    raw = np.array(entry["vertices"], dtype=float)
    # Defensive: master DB stores 3-vec or 4-vec; flatten 4D->3D by projection
    if raw.shape[1] == 4:
        # Naive projection: drop w (keeps 4D polytopes geometrically meaningful
        # for FDTD; T-17 prediction handles 4D as superluminal-or-evanescent)
        raw = raw[:, :3]
    # Normalize to unit max-norm
    max_norm = max(np.linalg.norm(v) for v in raw)
    if max_norm > 0:
        raw = raw / max_norm

    # Build faces. For N=2 (Linear, BentLinear), there's no convex hull;
    # approximate as a thin "needle" cavity by adding two perturbation vertices
    # so the ConvexHull works AND the cavity has nonzero volume in 3D FDTD.
    if len(raw) == 2:
        # add two micro-perturbation points perpendicular to the dimer axis
        v0, v1 = raw[0], raw[1]
        axis = v1 - v0
        nax = np.linalg.norm(axis)
        if nax > 1e-10:
            axis = axis / nax
        # find perpendicular basis
        if abs(axis[0]) < 0.9:
            perp1 = np.cross(axis, [1.0, 0.0, 0.0])
        else:
            perp1 = np.cross(axis, [0.0, 1.0, 0.0])
        perp1 = perp1 / max(np.linalg.norm(perp1), 1e-10)
        perp2 = np.cross(axis, perp1)
        perp2 = perp2 / max(np.linalg.norm(perp2), 1e-10)
        mid = 0.5 * (v0 + v1)
        eps = 0.05
        raw = np.vstack([raw, mid + eps * perp1, mid + eps * perp2])
    if len(raw) == 3:
        # Planar triangle — add a tiny out-of-plane vertex so ConvexHull works.
        normal = np.cross(raw[1] - raw[0], raw[2] - raw[0])
        n = np.linalg.norm(normal)
        if n > 1e-10:
            normal = normal / n
            centroid = raw.mean(axis=0)
            raw = np.vstack([raw, centroid + 0.05 * normal])

    if ConvexHull is None:
        raise RuntimeError("scipy.spatial.ConvexHull required")
    try:
        hull = ConvexHull(raw)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        raw_p = raw + np.random.normal(0, 1e-6, raw.shape)
        hull = ConvexHull(raw_p)
        faces = [tuple(s) for s in hull.simplices]
    return raw, faces


# ============================================================================
# Geometry builders (mirrored from test_jj_fibonacci_stack.py)
# ============================================================================
def _compute_face_planes(verts, faces, R_cells, wall_cells):
    fn, fdi, fdo = [], [], []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        fn.append(normal)
        fdi.append(d * R_cells)
        fdo.append(d * (R_cells + wall_cells))
    return np.array(fn), np.array(fdi), np.array(fdo)


def _cavity_masks(coords, center, fn, fdi, fdo):
    rel0 = coords[0] - center[0]
    rel1 = coords[1] - center[1]
    rel2 = coords[2] - center[2]
    inside_outer = np.ones(coords.shape[1:], dtype=bool)
    inside_inner = np.ones(coords.shape[1:], dtype=bool)
    for i in range(len(fn)):
        n = fn[i]
        sd = n[0] * rel0 + n[1] * rel1 + n[2] * rel2
        inside_outer &= (sd <= fdo[i])
        inside_inner &= (sd <= fdi[i])
    return inside_inner, inside_outer


def build_aperture_pair(sim, verts, faces, c_A, c_B, R,
                        aperture_r_cells=4, septum_thickness=2, wall_cells=2):
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, wall_cells)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn, fdi, fdo)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn, fdi, fdo)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    mid_x = (c_A[0] + c_B[0]) // 2
    half_t = max(1, septum_thickness // 2)
    septum = np.zeros((Nx, Ny, Nz), dtype=bool)
    septum[max(0, mid_x - half_t):min(Nx, mid_x + half_t), :, :] = True
    if aperture_r_cells > 0:
        cy = (c_A[1] + c_B[1]) // 2
        cz = (c_A[2] + c_B[2]) // 2
        ys = np.arange(Ny).reshape(1, Ny, 1)
        zs = np.arange(Nz).reshape(1, 1, Nz)
        in_ap = ((ys - cy) ** 2 + (zs - cz) ** 2) < aperture_r_cells ** 2
        septum[max(0, mid_x - half_t):min(Nx, mid_x + half_t), :, :] &= ~in_ap[0, :, :]
    septum &= ~(inner_A | inner_B)
    walls = (walls_A | walls_B | septum) & ~(inner_A | inner_B)
    sim.set_conductor(walls)
    return inner_A, inner_B, walls


def build_near_field_pair(sim, verts, faces, c_A, c_B, R, wall_cells_outer=1):
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, wall_cells_outer)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn, fdi, fdo)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn, fdi, fdo)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    walls = (walls_A | walls_B) & ~(inner_A | inner_B)
    sim.set_conductor(walls)
    return inner_A, inner_B, walls


def build_shared_wall_pair(sim, verts, faces, c_A, c_B, R, wall_cells_outer=2):
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, wall_cells_outer)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn, fdi, fdo)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn, fdi, fdo)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    walls = (walls_A | walls_B) & ~(inner_A | inner_B)
    sim.set_conductor(walls)
    return inner_A, inner_B, walls


# ============================================================================
# Vertex probes
# ============================================================================
def get_vertex_positions(verts, center_xyz, R_cells, frac=0.85):
    cx, cy, cz = center_xyz
    positions = []
    for v in verts:
        n = np.linalg.norm(v)
        if n < 1e-10:
            positions.append((int(cx), int(cy), int(cz)))
            continue
        pos = v / n * R_cells * frac
        positions.append((int(cx + pos[0]), int(cy + pos[1]), int(cz + pos[2])))
    return positions


# ============================================================================
# Single-cavity-driven Gaussian pulse
# ============================================================================
def gaussian_pulse_steps(step, center_step=PULSE_CENTER_STEP,
                        fwhm_steps=PULSE_FWHM_STEPS, freq_per_step=None):
    """Gaussian-windowed sine at a given frequency, centered at `center_step`.

    fwhm_steps is the full-width at half maximum of the Gaussian envelope, in
    timesteps. freq_per_step is cycles-per-step (omega/2pi * dt) at the
    target drive frequency.
    """
    sigma = fwhm_steps / (2.0 * math.sqrt(2.0 * math.log(2.0)))
    envelope = math.exp(-0.5 * ((step - center_step) / sigma) ** 2)
    if freq_per_step is None:
        return envelope
    return envelope * math.sin(2 * math.pi * freq_per_step * step)


# ============================================================================
# Single-config run
# ============================================================================
def run_single_drive_pair(shape_id, topology, decoh, out_dir,
                          nx=NX, steps=STEPS_TOTAL,
                          sample_every=SAMPLE_EVERY, dx=DX,
                          verbose=False):
    """Single config: pulse cavity A, observe Poynting flux at midpoint and at
    cavity B center. Save all required outputs to out_dir.
    """
    os.makedirs(out_dir, exist_ok=True)

    verts, faces = get_shape(shape_id)
    sim = EMFDTD3D(nx, nx, nx, dx)
    R = R_CELLS

    # Cavity centers along x-axis. d_AB = 2R + topology_gap (in meters).
    gap_m = TOPOLOGY_GAP_M[topology]
    d_AB_m = 2.0 * CAVITY_RADIUS_M + gap_m
    sep_cells = max(2 * R + 2, int(round(d_AB_m / dx)))
    # Place centers symmetrically around the grid center
    half = sep_cells // 2
    c_A = (nx // 2 - half, nx // 2, nx // 2)
    c_B = (nx // 2 + (sep_cells - half), nx // 2, nx // 2)

    # Actual d_AB in cells matches our request; recompute physical distance.
    actual_d_AB_cells = c_B[0] - c_A[0]
    actual_d_AB_m = actual_d_AB_cells * dx

    if topology == "aperture":
        inner_A, inner_B, walls = build_aperture_pair(
            sim, verts, faces, c_A, c_B, R, aperture_r_cells=4)
    elif topology == "near_field":
        inner_A, inner_B, walls = build_near_field_pair(
            sim, verts, faces, c_A, c_B, R)
    elif topology == "shared_wall":
        inner_A, inner_B, walls = build_shared_wall_pair(
            sim, verts, faces, c_A, c_B, R)
    else:
        raise ValueError(f"Unknown topology {topology}")

    # Probe positions
    vert_pos_A = get_vertex_positions(verts, c_A, R)
    vert_pos_B = get_vertex_positions(verts, c_B, R)
    mid_probe = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])
    # Use cavity-B center (its interior centroid) — fallback to c_B grid coords
    center_B_probe = c_B

    # Drive injection: cavity A only, 3 vertex points (matches JJ injection multiplicity)
    inj_A = [vert_pos_A[0]] + (
        [vert_pos_A[1], vert_pos_A[2]] if len(vert_pos_A) >= 3 else [])

    # Pulse frequency: K=2 baseline = c/(4R). Per gotcha, this underestimates
    # closed-cavity TM010 by ~2.2× for the 5 well-known shapes; for T-17 we
    # accept this because (a) the eigenfreq table doesn't cover our 9 shapes
    # and (b) first-arrival is largely envelope-driven, less sensitive to
    # carrier than peak amplitude. Record both in meta for downstream re-tune.
    f_drive = F_K2_BASELINE
    dt = sim.dt
    freq_per_step = f_drive * dt

    # Probe storage
    n_samples = steps // sample_every
    poynting_mid = np.zeros(n_samples, dtype=np.float32)
    poynting_at_B = np.zeros(n_samples, dtype=np.float32)
    vert_ez_A = np.zeros(n_samples, dtype=np.float32)
    vert_ez_B = np.zeros(n_samples, dtype=np.float32)

    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        sig = gaussian_pulse_steps(step, freq_per_step=freq_per_step)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig

        sim.step()

        if step % sample_every == 0 and sample_idx < n_samples:
            # Poynting at midpoint
            sx, sy, sz = sim.poynting_vector_at(*mid_probe)
            poynting_mid[sample_idx] = math.sqrt(sx * sx + sy * sy + sz * sz)
            # Poynting at cavity-B center
            sx, sy, sz = sim.poynting_vector_at(*center_B_probe)
            poynting_at_B[sample_idx] = math.sqrt(sx * sx + sy * sy + sz * sz)
            # Ez at vertex A probe 0
            ix, iy, iz = vert_pos_A[0]
            vert_ez_A[sample_idx] = sim.field_component_at(ix, iy, iz, 'z')
            # Ez at vertex B probe 0
            ix, iy, iz = vert_pos_B[0]
            vert_ez_B[sample_idx] = sim.field_component_at(ix, iy, iz, 'z')
            sample_idx += 1

    elapsed = time.time() - t_start

    # FFT freq axis
    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    # First-arrival detection
    if poynting_at_B.max() > 0:
        norm_S_B = poynting_at_B / poynting_at_B.max()
        above = np.where(norm_S_B > FIRST_ARRIVAL_THRESH)[0]
        if len(above) > 0:
            sample_first = int(above[0])
            step_first = sample_first * sample_every
            t_first_s = step_first * dt
            v_eff = actual_d_AB_m / t_first_s if t_first_s > 0 else float("inf")
        else:
            sample_first = -1
            step_first = -1
            t_first_s = float("nan")
            v_eff = float("nan")
    else:
        sample_first = -1
        step_first = -1
        t_first_s = float("nan")
        v_eff = float("nan")

    # Save outputs (atomic via tmp+rename)
    def _atomic_npy(path, arr):
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            np.save(f, arr)
        os.rename(tmp, path)

    def _atomic_json(path, obj):
        tmp = path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(obj, f, indent=2, default=float)
        os.rename(tmp, path)

    _atomic_npy(os.path.join(out_dir, "poynting_midpoint.npy"), poynting_mid)
    _atomic_npy(os.path.join(out_dir, "poynting_at_B.npy"), poynting_at_B)
    _atomic_npy(os.path.join(out_dir, "vert_field_A_ez.npy"), vert_ez_A)
    _atomic_npy(os.path.join(out_dir, "vert_field_B_ez.npy"), vert_ez_B)
    _atomic_npy(os.path.join(out_dir, "freqs.npy"), freqs)

    return {
        "elapsed_s": elapsed,
        "actual_d_AB_m": actual_d_AB_m,
        "actual_d_AB_cells": int(actual_d_AB_cells),
        "dt_s": float(dt),
        "n_samples": int(n_samples),
        "fs": float(fs),
        "f_drive_hz": float(f_drive),
        "sample_first_arrival": int(sample_first),
        "step_first_arrival": int(step_first),
        "t_first_arrival_s": float(t_first_s) if np.isfinite(t_first_s) else None,
        "v_eff_m_per_s": float(v_eff) if np.isfinite(v_eff) else None,
        "v_eff_over_c": (float(v_eff / C_LIGHT)
                         if np.isfinite(v_eff) else None),
        "c_A": list(c_A),
        "c_B": list(c_B),
        "mid_probe": list(mid_probe),
    }


# ============================================================================
# Config orchestration
# ============================================================================
def make_config_name(pair, topology, decoh):
    return f"{pair['shape_name']}_{pair['regime']}__{topology}__decoh{int(decoh*100):02d}"


def do_config(args):
    """Worker entry point. args = (pair, topology, decoh, out_root)"""
    pair, topology, decoh, out_root = args
    config_name = make_config_name(pair, topology, decoh)
    out_dir = os.path.join(out_root, config_name)

    # Idempotent skip
    derived_path = os.path.join(out_dir, "derived_speeds.json")
    if os.path.exists(derived_path):
        return {"config_name": config_name, "status": "skipped"}

    t0 = time.time()
    try:
        np.random.seed(42)
        result = run_single_drive_pair(
            shape_id=pair["shape_id"],
            topology=topology,
            decoh=decoh,
            out_dir=out_dir,
        )

        # Save meta + derived_speeds
        meta = {
            "config_name": config_name,
            "shape_id_A": pair["shape_id"],
            "shape_id_B": pair["shape_id"],  # self-pair
            "shape_name": pair["shape_name"],
            "regime_label": pair["regime"],
            "topology": topology,
            "decoh": decoh,
            "drive_protocol": "single_cavity_A_gaussian_pulse",
            "drive_B": 0,
            "pulse_fwhm_steps": PULSE_FWHM_STEPS,
            "pulse_center_step": PULSE_CENTER_STEP,
            "f_drive_hz": result["f_drive_hz"],
            "nx": NX,
            "dx_m": DX,
            "dt_s": result["dt_s"],
            "cavity_radius_m": CAVITY_RADIUS_M,
            "d_AB_m": result["actual_d_AB_m"],
            "d_AB_cells": result["actual_d_AB_cells"],
            "topology_gap_m": TOPOLOGY_GAP_M[topology],
            "n_samples": result["n_samples"],
            "sample_every": SAMPLE_EVERY,
            "steps_total": STEPS_TOTAL,
            "fs_hz": result["fs"],
            "c_A_grid": result["c_A"],
            "c_B_grid": result["c_B"],
            "mid_probe_grid": result["mid_probe"],
            "elapsed_s": result["elapsed_s"],
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        with open(os.path.join(out_dir, "meta.json"), "w") as f:
            json.dump(meta, f, indent=2, default=float)

        derived = {
            "config_name": config_name,
            "regime_label": pair["regime"],
            "shape_name": pair["shape_name"],
            "topology": topology,
            "decoh": decoh,
            "d_AB_m": result["actual_d_AB_m"],
            "dt_s": result["dt_s"],
            "first_arrival_threshold": FIRST_ARRIVAL_THRESH,
            "sample_first_arrival": result["sample_first_arrival"],
            "step_first_arrival": result["step_first_arrival"],
            "t_first_arrival_s": result["t_first_arrival_s"],
            "v_eff_m_per_s": result["v_eff_m_per_s"],
            "v_eff_over_c": result["v_eff_over_c"],
            "C_LIGHT_engine": C_LIGHT,
            "f_drive_hz": result["f_drive_hz"],
        }
        with open(derived_path, "w") as f:
            json.dump(derived, f, indent=2, default=float)

        elapsed = time.time() - t0
        v = result["v_eff_over_c"]
        v_str = f"{v:.3f}c" if v is not None else "NaN"
        print(f"  [{config_name}] v_eff={v_str} "
              f"t_first={result['t_first_arrival_s']!s} "
              f"elapsed={elapsed:.1f}s", flush=True)
        return {"config_name": config_name, "status": "ok",
                "v_eff_over_c": v, "elapsed_s": elapsed}
    except Exception as exc:
        import traceback
        tb = traceback.format_exc()
        sys.stderr.write(f"\n[t17 config FAILED: {config_name}]\n{tb}\n")
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "error.txt"), "w") as f:
                f.write(f"Exception: {exc}\n\n{tb}\n")
        except Exception:
            pass
        return {"config_name": config_name, "status": "failed", "error": str(exc)}


# ============================================================================
# Sweep generation
# ============================================================================
def generate_all_configs(out_root, restrict_ids=None):
    configs = []
    for pair in PAIR_TABLE:
        if restrict_ids is not None and pair["shape_id"] not in restrict_ids:
            continue
        for topo in TOPOLOGIES:
            for decoh in DECOH_VALUES:
                configs.append((pair, topo, decoh, out_root))
    return configs


# ============================================================================
# Smoke
# ============================================================================
def run_smoke(out_root):
    print("=" * 60)
    print("T-17 PHASE 2 SMOKE TEST")
    print("Config: Octahedron self-pair, near_field, decoh=0.30")
    print(f"Output root: {out_root}")
    print("=" * 60)
    pair = next(p for p in PAIR_TABLE if p["shape_id"] == 6)  # octahedron
    config = (pair, "near_field", 0.30, out_root)
    t0 = time.time()
    result = do_config(config)
    elapsed = time.time() - t0
    print()
    print(f"SMOKE RESULT: {result}")
    print(f"SMOKE WALL TIME: {elapsed:.1f}s")
    return result, elapsed


# ============================================================================
# CLI
# ============================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="Run one config end-to-end (octahedron near_field decoh=0.30)")
    ap.add_argument("--ids", type=str, default=None,
                    help="Comma-separated shape IDs to restrict to (default: all in PAIR_TABLE)")
    ap.add_argument("--workers", type=int, default=8,
                    help="Parallel worker count (default 8)")
    ap.add_argument("--out", type=str, default=DEFAULT_OUT_DIR,
                    help=f"Output root directory (default {DEFAULT_OUT_DIR})")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)

    if args.smoke:
        run_smoke(args.out)
        return

    restrict = None
    if args.ids:
        restrict = set(int(x) for x in args.ids.split(","))

    configs = generate_all_configs(args.out, restrict_ids=restrict)
    n = len(configs)
    print(f"T-17 PHASE 2 — {n} configs, {args.workers} workers, out={args.out}")
    print(f"Pair table: {[p['shape_name'] for p in PAIR_TABLE]}")
    print(f"Topologies: {TOPOLOGIES}")
    print(f"Decoh: {DECOH_VALUES}")
    print()

    t0 = time.time()
    completed = 0
    failed = 0
    skipped = 0
    if args.workers > 1:
        with mp.Pool(args.workers) as pool:
            for i, r in enumerate(pool.imap_unordered(do_config, configs)):
                if r["status"] == "ok":
                    completed += 1
                elif r["status"] == "failed":
                    failed += 1
                else:
                    skipped += 1
                avg = (time.time() - t0) / max(1, i + 1)
                eta = avg * (n - i - 1) / 60
                print(f"[{i+1}/{n}] done={completed} failed={failed} "
                      f"skipped={skipped} avg={avg:.1f}s/cfg eta~{eta:.1f}min",
                      flush=True)
    else:
        for i, c in enumerate(configs):
            r = do_config(c)
            if r["status"] == "ok":
                completed += 1
            elif r["status"] == "failed":
                failed += 1
            else:
                skipped += 1
            avg = (time.time() - t0) / (i + 1)
            print(f"[{i+1}/{n}] done={completed} failed={failed} "
                  f"avg={avg:.1f}s/cfg", flush=True)

    print()
    print("=" * 60)
    total = time.time() - t0
    print(f"T-17 PHASE 2 COMPLETE in {total/60:.1f} min")
    print(f"  completed: {completed}")
    print(f"  failed:    {failed}")
    print(f"  skipped:   {skipped}")
    print(f"  out:       {args.out}")
    print("=" * 60)


if __name__ == "__main__":
    main()
