"""TEST JJ-Wall-σ — Shared-Wall Cluster Coupling vs Wall Conductivity.

Pre-registered description:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_wall_sigma_description.md
Engine API contract (binding):
  /root/tpu_resim_2026_05_09/STRATEGY_wall_material_build_2026_05_12.md

Pre-registered predictions (locked at script-creation time, do not edit;
sigma values rescaled 2026-05-12 14:55 UTC for D=400μm wall, see docstring
note "Geometry & wall-thickness rescaling"):
  P1  Coupling rises monotonically as σ decreases from 1e7 → 1e4 S/m, with
      peak coupling somewhere in σ ∈ [1e3, 1e4] S/m at fixed D = 400 μm
      (D/δ ≈ 1-3 regime; sweet spot shifts ~2 decades below original spec
      because wall is 8× thicker than the original 50 μm spec).
  P2  Below σ ≈ 1e3 S/m the two cavity modes merge into a single doublet
      (cavities become one big cell). Defines the lower σ-bound of the
      operating window. Wall transparent when D/δ < 1, i.e., δ > 400 μm,
      i.e., σ < 0.7e3 S/m at 1.125 GHz.
  P3  Above σ ≈ 1e5 S/m the PEC limit is recovered — coupling collapses to
      the level the current Test JJ shared_wall PEC configs show
      (novel_total_power ≈ 6.1×10⁵). Wall opaque when D/δ > 4, i.e., σ >
      1e5 S/m at this D and frequency.
  P4  Per-vertex leakage stays localized on boundary-facing vertices (v0 of
      cell A, v2 of cell B) across the whole sweep; localization index
      decreases monotonically as σ drops.

Geometry & wall-thickness rescaling (2026-05-12):
  Original pre-registered spec used 5 cm cavity + 50 μm wall at dx=1.72 mm.
  At that resolution the σ slab is 1 cell thick — can't resolve skin-depth
  exponential decay across <2 cells for the σ ≥ 1e5 regime where the
  pre-registered sweet spot was predicted to live. Rescaled to small-cavity
  geometry (1.16 mm radius, dx=40 μm, mirroring test_jj_wall_plasma.py for
  cross-test comparability) with thicker 400 μm wall. New geometry resolves
  skin-depth decay properly across the entire predicted operating window,
  AND keeps the two tests' results in directly comparable dimensional
  regimes. Pre-registered description updated in lockstep.

CLI:
  python test_jj_wall_sigma.py --smoke            # 1 config, ~5 min wall
  python test_jj_wall_sigma.py --phase1           # primary σ sweep at D=50 μm
  python test_jj_wall_sigma.py --phase2 --phase2-enabled
                                                   # secondary D sweep at sweet-spot σ
  python test_jj_wall_sigma.py --audit-geometry   # dump wall + cavity masks for visual audit
  python test_jj_wall_sigma.py --workers N        # parallel pool size, default 4

Output: results_test_jj_wall_sigma/<config_id>/{meta.json, vert_spec_A.npy,
        vert_spec_B.npy, baselineA_vert.npy, baselineB_vert.npy, freqs.npy,
        global_spec.npy, joint_spectrum.npy, derived_fingerprint.json}
Rolling summary: results_test_jj_wall_sigma/rolling_summary.csv
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# v1 PEC engine — used for shape registry helpers and baseline solo sims (which
# do not need any wall-material extension). Identical to test_jj_fibonacci_stack.
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    get_octahedron_faces,
    injection_pulsed_ft,
)

# v2 engine — REQUIRED for finite-σ shared walls. Binding API contract in
# STRATEGY_wall_material_build_2026_05_12.md.
try:
    from tpu_resim_engine_v2 import EMFDTD3DMaterial, build_two_cavity_pair_with_wall
except ImportError:
    EMFDTD3DMaterial = None
    build_two_cavity_pair_with_wall = None
    _ENGINE_V2_IMPORT_ERROR = (
        "Engine v2 not yet built; see STRATEGY_wall_material_build_2026_05_12.md."
    )
else:
    _ENGINE_V2_IMPORT_ERROR = None


def _require_engine_v2():
    """Raise iff a code path that needs engine v2 is reached without it present."""
    if EMFDTD3DMaterial is None or build_two_cavity_pair_with_wall is None:
        raise RuntimeError(_ENGINE_V2_IMPORT_ERROR)


try:
    from scipy.spatial import ConvexHull
except ImportError:
    ConvexHull = None


# ============================================================================
# Constants — small-cavity geometry, mirrored from test_jj_wall_plasma.py for
# cross-test comparability of wall-material findings.
# ============================================================================
# The cavity is intentionally scaled down (~43× vs the original Test JJ 5 cm
# geometry) so the 50 μm σ slab resolves at ≥1 cell at the FDTD resolution.
# At dx = 40 μm:
#   - 50 μm wall  → 1.25 cells (rounds to 1; smallest σ slab thickness)
#   - 100 μm wall → 2.5 cells (adequate for >σ=1e5 skin-depth physics)
#   - 250 μm wall → 6.25 cells (well-resolved)
# The cavity fundamental rises with the smaller geometry (64.66 GHz vs 1.5 GHz
# original); the 1.125 GHz drive is therefore deeply sub-fundamental
# (drive/f₀ ≈ 0.017). This is the SAME operating regime as the plasma test —
# we read pure wall-mediated coupling, isolated from cavity-resonance effects.
# Cross-test results between σ and plasma sweeps will live in a directly
# comparable dimensional regime.
PHI = (1 + math.sqrt(5)) / 2

NX = NY = NZ = 256
DX = 4.0e-5                        # 40 μm — matches plasma test
CAVITY_RADIUS_M = 1.16e-3          # ~1.16 mm
R_CELLS = int(round(CAVITY_RADIUS_M / DX))  # 29
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)   # 64.66 GHz

# Per the pre-registered description §"Test configuration":
#   steps: 6000, sample_every: 2, symmetric drive at decoh=0.10.
# Grid 256 × steps 6000 ≈ 8× the cell count of the original 128 × 6000 spec;
# wall-time per config will run ~6-8× longer than the 128³ JJ baseline.
STEPS_DEFAULT = 6000
SAMPLE_EVERY = 2

# Drive: symmetric pair at 1.125 GHz (the cleanest case for resolving P1-P3
# because both cavities ring at the same drive, so any spectral splitting is
# purely a wall-σ effect). At small-cavity geometry the drive is deeply
# sub-fundamental — this isolates wall physics from cavity resonance.
F_DRIVE_HZ = 1.125e9
F_DRIVE_FACTOR = F_DRIVE_HZ / F_FUNDAMENTAL   # ≈ 0.0174 (sub-fundamental)
DECOH_DEFAULT = 0.10

# Phase 1 axis: σ sweep at fixed wall thickness.
#
# Wall-thickness choice: 400 μm = 10 cells at dx=40μm. This is THICKER than
# the photolithographic spec in the pre-registered description (50 μm) but
# is required for skin-depth FDTD resolvability across the full σ sweep:
#   σ=1e5: δ=47 μm   → D/δ=8.5  (skin-depth decay resolved in ~10 cells)
#   σ=1e6: δ=15 μm   → D/δ=27   (well-resolved opaque regime)
#   σ=1e7: δ=5  μm   → D/δ=80   (PEC limit, single-cell-deep absorption)
#   σ=1e4: δ=150 μm  → D/δ=2.7  (operating sweet-spot per pre-reg P1)
#   σ=1e3: δ=470 μm  → D/δ=0.85 (transparent — cavities merge per P2)
#   σ=1e2: δ=1.5 mm  → D/δ=0.27 (fully transparent)
# Covers the entire predicted (σ, D/δ) operating window with proper FDTD
# resolution. The 50 μm photolithographic-scale data point is recovered as
# one of the Phase 2 thickness-sweep points (PHASE2_WALL_THICKNESSES_M
# includes 50 μm).
PHASE1_SIGMA_SWEEP_S_PER_M = [
    1.0e2, 1.0e3, 1.0e4, 3.0e4, 1.0e5, 3.0e5, 1.0e6, 3.0e6, 1.0e7, 1.0e8,
]
PHASE1_WALL_THICKNESS_M = 4.0e-4   # 400 μm = 10 cells at dx=40μm

# Phase 2 (DEFERRED — only generated if --phase2-enabled is passed):
# fixed σ at the predicted sweet-spot from Phase 1 (default σ=3e5 S/m,
# update after Phase 1 lands), wall thickness sweep covering the
# photolithographic regime down to fully-transparent.
PHASE2_SIGMA_S_PER_M = 3.0e5   # predicted near sweet spot; revisit after Phase 1
PHASE2_WALL_THICKNESSES_M = [4.0e-5, 8.0e-5, 1.6e-4, 4.0e-4, 8.0e-4, 1.6e-3]
# All thicknesses ≥ 1 cell at dx=40μm; 50μm photolithographic scale included
# via the 40μm (1-cell limit), 80μm (2-cell), 160μm (4-cell) entries.

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results_test_jj_wall_sigma")
os.makedirs(OUT_DIR, exist_ok=True)

SUMMARY_CSV = os.path.join(OUT_DIR, "rolling_summary.csv")
SUMMARY_COLS = [
    "timestamp", "config_id",
    "sigma", "wall_thickness_m",
    "f_A_ghz", "f_B_ghz", "decoh_A", "decoh_B",
    "steps_used",
    "cos_joint_vs_r1", "magnitude_ratio", "n_joint_peaks",
    "boundary_vertex_leakage_score",
    "novel_total_power",
    "max_vertex_A", "localization_A",
    "elapsed_s", "diverged",
]
if not os.path.exists(SUMMARY_CSV):
    with open(SUMMARY_CSV, "w") as f:
        f.write(",".join(SUMMARY_COLS) + "\n")


def append_summary(row):
    """Append a row to the rolling summary CSV. Process-safe via append mode."""
    line = ",".join(str(row.get(c, "")) for c in SUMMARY_COLS)
    with open(SUMMARY_CSV, "a") as f:
        f.write(line + "\n")
        f.flush()
        try:
            os.fsync(f.fileno())
        except OSError:
            pass


# Atomic helpers — match test_jj_fibonacci_stack pattern.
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


def save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta):
    """Persist a single sim's outputs immediately on completion."""
    os.makedirs(out_dir, exist_ok=True)
    _atomic_save_npy(os.path.join(out_dir, "joint_spectrum.npy"), result["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_A.npy"), result["vert_spec_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_B.npy"), result["vert_spec_B"])
    _atomic_save_npy(os.path.join(out_dir, "global_spec.npy"), result["global_spec"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), result["freqs"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_vert.npy"), baseline_A["vert_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_vert.npy"), baseline_B["vert_spec"])
    # baselineA_joint / baselineB_joint kept for backward-compat with JJ analyses.
    _atomic_save_npy(os.path.join(out_dir, "baselineA_joint.npy"), baseline_A["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_joint.npy"), baseline_B["joint_spec"])
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "derived_fingerprint.json"), fingerprint)


CANDIDATE_VERTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "cipher_candidate_verts.json")


# ============================================================================
# Shape registry — octahedron-only here. (The wall-σ test is octa+octa per
# the pre-registered description; shape-axis sweeps belong to other tests.)
# ============================================================================
def get_shape(name):
    """Unified shape access. Returns (verts, faces) normalized to unit max-norm."""
    if name == "octahedron":
        return get_octahedron_faces()
    raise KeyError(f"Unknown shape for JJ-Wall-σ: {name}")


def get_vertex_positions(verts, center_xyz, R_cells, frac=0.85):
    """Probe positions slightly inside each vertex (avoid wall-cell zeros)."""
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
# Geometry helpers (used by --audit-geometry and the baseline solo sim).
# Mirror the structure of test_jj_fibonacci_stack._compute_face_planes etc.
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


# ============================================================================
# Pair-sim driver — uses engine v2 build_two_cavity_pair_with_wall per the
# API contract in STRATEGY_wall_material_build_2026_05_12.md §"Geometry helpers".
# ============================================================================
def run_pair_sim_finite_sigma(sigma, wall_thickness_m,
                              f_A_hz, decoh_A, f_B_hz, decoh_B,
                              nx=NX, steps=STEPS_DEFAULT,
                              sample_every=SAMPLE_EVERY, dx=DX,
                              sep_R=2.3, verbose=False):
    """Single pair simulation with a finite-σ shared wall.

    Returns dict with per-vertex spectra (cell A + cell B), joint-midpoint
    spectrum, global-probe spectra, freq axis, elapsed wall time, and the
    boundary-vertex indices reported by the engine helper.
    """
    _require_engine_v2()

    # Engine v2 helper builds the geometry, masks, and per-cell material grids
    # (pec_mask + sigma_grid) in one call. The wall_material spec for this
    # test variant is finite_sigma; the helper handles unit conversion of
    # wall_thickness_m → wall cells internally.
    sim, vertex_indices_A, vertex_indices_B = build_two_cavity_pair_with_wall(
        shape='octahedron',
        R_cells=R_CELLS,
        separation_R=sep_R,
        wall_thickness_m=wall_thickness_m,
        wall_material={'type': 'finite_sigma', 'sigma': float(sigma)},
        nx=nx, ny=nx, nz=nx, dx=dx,
    )

    # Cavity centres: the helper places them symmetrically along x.
    # Reconstruct them from the vertex index lists so downstream probes
    # are consistent with whatever the helper actually used.
    sep_cells = sep_R * R_CELLS
    c_A = (nx // 2 - int(sep_cells / 2), nx // 2, nx // 2)
    c_B = (nx // 2 + int(sep_cells / 2), nx // 2, nx // 2)

    # Probe positions: each vertex of cell A and cell B (interior, 85 % radius).
    verts, _ = get_shape('octahedron')
    vert_pos_A = get_vertex_positions(verts, c_A, R_CELLS)
    vert_pos_B = get_vertex_positions(verts, c_B, R_CELLS)

    # Joint probe: midpoint inside the shared wall.
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])

    # 7 global probes at grid-symmetric points (match JJ convention).
    global_probes = [
        (nx // 2, nx // 2, nx // 2),
        (nx // 4, nx // 2, nx // 2), (3 * nx // 4, nx // 2, nx // 2),
        (nx // 2, nx // 4, nx // 2), (nx // 2, 3 * nx // 4, nx // 2),
        (nx // 2, nx // 2, nx // 4), (nx // 2, nx // 2, 3 * nx // 4),
    ]

    # F-2 injection: up to 3 sources around vertex 0 of each cell.
    inj_A = [vert_pos_A[0]] + (
        [vert_pos_A[1], vert_pos_A[2]] if len(vert_pos_A) >= 3 else [])
    inj_B = [vert_pos_B[0]] + (
        [vert_pos_B[1], vert_pos_B[2]] if len(vert_pos_B) >= 3 else [])

    n_samples = steps // sample_every
    vert_field_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)
    global_field = np.zeros((len(global_probes), n_samples), dtype=np.float32)

    dt = sim.dt
    duty_A = 1.0 - decoh_A
    duty_B = 1.0 - decoh_B
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig_A = injection_pulsed_ft(t, f_A_hz, duty=duty_A)
        sig_B = injection_pulsed_ft(t, f_B_hz, duty=duty_B)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_A
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_B

        sim.step()

        if step % sample_every == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_field_A[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_field_B[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            for i, p in enumerate(global_probes):
                global_field[i, sample_idx] = sim.field_magnitude_at(*p)
            sample_idx += 1

    elapsed = time.time() - t_start
    if verbose:
        print(f"  pair-sim: {elapsed:.1f}s ({n_samples} samples)")

    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    def spec(x):
        w = np.hanning(len(x))
        return np.abs(np.fft.rfft(x * w)) ** 2

    vert_spec_A = np.array([spec(vert_field_A[i]) for i in range(len(vert_pos_A))])
    vert_spec_B = np.array([spec(vert_field_B[i]) for i in range(len(vert_pos_B))])
    joint_spec = spec(joint_field)
    global_spec = np.array([spec(global_field[i]) for i in range(len(global_probes))])

    return {
        "freqs": freqs,
        "vert_spec_A": vert_spec_A,
        "vert_spec_B": vert_spec_B,
        "joint_spec": joint_spec,
        "global_spec": global_spec,
        "elapsed_s": elapsed,
        "n_samples": n_samples,
        "vert_pos_A": vert_pos_A,
        "vert_pos_B": vert_pos_B,
        # vertex_indices_* may be a dict (v2 helper returns {'vtx_00': (i,j,k), ...})
        # or a list-like in alternate API revisions. Pass through whichever
        # shape it comes in so analysis scripts can inspect it.
        "vertex_indices_A": vertex_indices_A,
        "vertex_indices_B": vertex_indices_B,
    }


def run_single_baseline(f_hz, decoh, nx=NX, steps=STEPS_DEFAULT,
                        sample_every=SAMPLE_EVERY, dx=DX):
    """Isolated single-cavity baseline at same drive params.

    Uses the v1 PEC engine — the solo cell has no shared wall, so its outer
    walls are just standard PEC. This matches test_jj_fibonacci_stack's
    run_single_baseline pattern.
    """
    verts, faces = get_shape('octahedron')
    sim = EMFDTD3D(nx, nx, nx, dx)
    R = R_CELLS
    c = (nx // 2, nx // 2, nx // 2)

    fn, fdi, fdo = _compute_face_planes(verts, faces, R, 2)
    coords = np.mgrid[0:nx, 0:nx, 0:nx].astype(np.float32)
    inner, outer = _cavity_masks(coords, c, fn, fdi, fdo)
    walls = outer & ~inner
    sim.set_conductor(walls)

    vert_pos = get_vertex_positions(verts, c, R)
    inj = [vert_pos[0]] + (
        [vert_pos[1], vert_pos[2]] if len(vert_pos) >= 3 else [])
    mid = (nx // 2, nx // 2, nx // 2)

    n_samples = steps // sample_every
    vert_field = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - decoh
    sample_idx = 0

    for step in range(steps):
        t = step * dt
        sig = injection_pulsed_ft(t, f_hz, duty=duty)
        for (ix, iy, iz) in inj:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig
        sim.step()
        if step % sample_every == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos):
                vert_field[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            sample_idx += 1

    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    def spec(x):
        w = np.hanning(len(x))
        return np.abs(np.fft.rfft(x * w)) ** 2

    vert_spec = np.array([spec(vert_field[i]) for i in range(len(vert_pos))])
    joint_spec = spec(joint_field)
    return {"freqs": freqs, "vert_spec": vert_spec, "joint_spec": joint_spec}


# ============================================================================
# Fingerprint derivation — matches JJ's derive_fingerprint plus a new field
# `boundary_vertex_leakage_score` from the leakage_analysis pattern.
# ============================================================================
def cos_distance(a, b):
    a = np.asarray(a, dtype=float).flatten()
    b = np.asarray(b, dtype=float).flatten()
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-30 or nb < 1e-30:
        return 1.0
    return 1.0 - float(np.dot(a, b) / (na * nb))


def normalize_spectrum(s):
    s = np.asarray(s, dtype=float)
    n = np.linalg.norm(s)
    return s / n if n > 1e-30 else s


def _amplitude_at_freq(freqs, spec_per_vertex, f_target, half_window_hz=50e6):
    """Mean (over vertices) of windowed-power summed around f_target."""
    if spec_per_vertex is None or freqs is None:
        return float("nan")
    mask = (freqs >= f_target - half_window_hz) & (freqs <= f_target + half_window_hz)
    if not mask.any():
        return float("nan")
    band = spec_per_vertex[:, mask].sum(axis=1)
    return float(np.mean(band))


def _per_vertex_leakage(freqs, vert_pair, vert_solo, f_target, half_window_hz=50e6):
    """Per-vertex windowed power excess at f_target (pair − solo)."""
    if vert_pair is None or vert_solo is None or freqs is None:
        return None
    mask = (freqs >= f_target - half_window_hz) & (freqs <= f_target + half_window_hz)
    if not mask.any():
        return None
    p_pair = vert_pair[:, mask].sum(axis=1)
    p_solo = vert_solo[:, mask].sum(axis=1)
    return p_pair - p_solo


def derive_fingerprint(result, baseline_A, baseline_B, f_A_hz, f_B_hz):
    """JJ-style fingerprint + boundary-vertex leakage score.

    boundary_vertex_leakage_score is the leakage_analysis-style per-vertex
    partner-frequency power, restricted to the boundary-facing vertex of
    cell A (v0 in current octa orientation). Defined here so the script's
    rolling summary can plot localization-vs-σ directly.
    """
    joint = result["joint_spec"]
    vert_A = result["vert_spec_A"]
    vert_B = result["vert_spec_B"]
    freqs = result["freqs"]

    invalid_zero_field = bool(
        joint.sum() < 1e-30 or vert_A.sum() < 1e-30 or vert_B.sum() < 1e-30
    )
    diverged = bool(
        not np.isfinite(joint).all() or not np.isfinite(vert_A).all() or
        not np.isfinite(vert_B).all()
    )

    cell_A_agg = vert_A.sum(axis=0)
    cell_B_agg = vert_B.sum(axis=0)
    baseline_A_agg = baseline_A["vert_spec"].sum(axis=0)
    baseline_B_agg = baseline_B["vert_spec"].sum(axis=0)

    cos_A_vs_singleA = cos_distance(normalize_spectrum(cell_A_agg),
                                    normalize_spectrum(baseline_A_agg))
    cos_B_vs_singleB = cos_distance(normalize_spectrum(cell_B_agg),
                                    normalize_spectrum(baseline_B_agg))
    cos_joint_vs_r1 = max(cos_A_vs_singleA, cos_B_vs_singleB)

    joint_total_energy = float(vert_A.sum() + vert_B.sum())
    r1_total_energy = float(baseline_A["vert_spec"].sum() +
                            baseline_B["vert_spec"].sum())
    magnitude_ratio = (joint_total_energy / r1_total_energy
                       if r1_total_energy > 1e-30 else float("nan"))

    # ---- Novel-tone block (mirrors jj_leakage_analysis) -------------------
    agg_joint = cell_A_agg + cell_B_agg
    agg_solo = baseline_A_agg + baseline_B_agg
    novel = agg_joint - agg_solo
    novel_abs = np.abs(novel)
    bg_med = float(np.median(novel_abs))
    bg_mad = float(np.median(np.abs(novel_abs - bg_med))) + 1e-30
    threshold = bg_med + 5.0 * bg_mad
    above = novel_abs > threshold
    if above.any():
        local_idx = np.argsort(novel_abs[above])[-10:][::-1]
        global_idx = np.where(above)[0][local_idx]
        novel_top_freqs = freqs[global_idx]
        novel_top_powers = novel_abs[global_idx]
    else:
        novel_top_freqs = np.array([])
        novel_top_powers = np.array([])

    def classify(f, tol_mhz=75):
        tol = tol_mhz * 1e6
        candidates = {
            "fA": f_A_hz, "fB": f_B_hz,
            "fA+fB": f_A_hz + f_B_hz,
            "|fA-fB|": abs(f_A_hz - f_B_hz),
            "2fA": 2 * f_A_hz, "2fB": 2 * f_B_hz,
            "2fA-fB": 2 * f_A_hz - f_B_hz,
            "2fB-fA": 2 * f_B_hz - f_A_hz,
        }
        for label, target in candidates.items():
            if target > 0 and abs(f - target) < tol:
                return label
        return "unknown"

    novel_labels = [classify(f) for f in novel_top_freqs]
    cat_counts = {}
    for lbl in novel_labels:
        cat_counts[lbl] = cat_counts.get(lbl, 0) + 1
    novel_total_power = float(novel_top_powers.sum()) if len(novel_top_powers) else 0.0
    novel_n_peaks = int(len(novel_top_freqs))

    # ---- Per-vertex localization (boundary-vertex test, P4) ---------------
    delta_A_per_vert = _per_vertex_leakage(freqs, vert_A, baseline_A["vert_spec"], f_B_hz)
    delta_B_per_vert = _per_vertex_leakage(freqs, vert_B, baseline_B["vert_spec"], f_A_hz)

    if delta_A_per_vert is not None and len(delta_A_per_vert):
        max_vtx_A = int(np.argmax(delta_A_per_vert))
        delta_A_max = float(delta_A_per_vert.max())
        delta_A_mean = float(delta_A_per_vert.mean())
        localization_A = (float(delta_A_max / (abs(delta_A_mean) + 1e-30))
                          if delta_A_mean > 0 else float("nan"))
    else:
        max_vtx_A, delta_A_max, delta_A_mean, localization_A = -1, float("nan"), float("nan"), float("nan")

    if delta_B_per_vert is not None and len(delta_B_per_vert):
        max_vtx_B = int(np.argmax(delta_B_per_vert))
        delta_B_max = float(delta_B_per_vert.max())
        delta_B_mean = float(delta_B_per_vert.mean())
        localization_B = (float(delta_B_max / (abs(delta_B_mean) + 1e-30))
                          if delta_B_mean > 0 else float("nan"))
    else:
        max_vtx_B, delta_B_max, delta_B_mean, localization_B = -1, float("nan"), float("nan"), float("nan")

    # ---- boundary_vertex_leakage_score (NEW) ------------------------------
    # Per the pre-registered description: "per-vertex partner-frequency power,
    # restricted to the vertex closest to the wall". For the octahedron pair
    # placed along x with cell A at lower x and cell B at higher x, the
    # boundary-facing vertex of A is the +x-most vertex (v0 in
    # get_octahedron_faces ordering — confirmed by Test JJ leakage findings,
    # which report v0-of-A and v2-of-B as the hotspot vertices). We compute
    # the leakage power at f_B at v0_A and at f_A at v2_B and return the
    # mean as the headline score.
    BOUNDARY_VTX_A = 0   # +x vertex of octahedron, faces cell B
    BOUNDARY_VTX_B = 2   # -x vertex of octahedron when placed on the +x side
    boundary_score_A = float("nan")
    boundary_score_B = float("nan")
    if delta_A_per_vert is not None and len(delta_A_per_vert) > BOUNDARY_VTX_A:
        boundary_score_A = float(delta_A_per_vert[BOUNDARY_VTX_A])
    if delta_B_per_vert is not None and len(delta_B_per_vert) > BOUNDARY_VTX_B:
        boundary_score_B = float(delta_B_per_vert[BOUNDARY_VTX_B])
    boundary_vertex_leakage_score = float(np.nanmean([boundary_score_A, boundary_score_B]))

    # ---- Top-peak extraction (JJ schema parity) ---------------------------
    def top_peaks(spec, freqs_arr, top_n=30, noise_db=-40):
        spec = np.asarray(spec)
        if not np.isfinite(spec).all() or spec.max() <= 0:
            return []
        db = 10 * np.log10(spec / spec.max() + 1e-30)
        is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_db)
        cand = np.where(is_peak)[0] + 1
        cand = sorted(cand, key=lambda i: -spec[i])[:top_n]
        return [{"freq_hz": float(freqs_arr[i]),
                 "amp": float(np.sqrt(spec[i]))} for i in cand]

    def spectrum_summary(spec, freqs_arr):
        spec = np.asarray(spec, dtype=float)
        if not np.isfinite(spec).all() or spec.sum() <= 0:
            return {"centroid_hz": 0.0, "bandwidth_hz": 0.0,
                    "entropy_bits": 0.0, "peak_count_above_-30dB": 0,
                    "band_energy_fraction": [0.0] * 8}
        total = spec.sum()
        centroid = float((freqs_arr * spec).sum() / total)
        bandwidth = float(np.sqrt(((freqs_arr - centroid) ** 2 * spec).sum() / total))
        p = spec / total
        p_nz = p[p > 1e-30]
        entropy = float(-(p_nz * np.log2(p_nz)).sum())
        if spec.max() > 0:
            db = 10 * np.log10(spec / spec.max() + 1e-30)
            is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > -30)
            peak_count = int(is_peak.sum())
        else:
            peak_count = 0
        f_max = freqs_arr.max() if freqs_arr.max() > 0 else 1.0
        edges = np.linspace(0, f_max, 9)
        band_frac = []
        for i in range(8):
            mask = (freqs_arr >= edges[i]) & (freqs_arr < edges[i + 1])
            band_frac.append(float(spec[mask].sum() / total) if mask.any() else 0.0)
        return {
            "centroid_hz": centroid,
            "bandwidth_hz": bandwidth,
            "entropy_bits": entropy,
            "peak_count_above_-30dB": peak_count,
            "band_energy_fraction": band_frac,
        }

    emergence_flag = (cos_joint_vs_r1 > 0.15) and not invalid_zero_field and not diverged

    return {
        "cos_joint_vs_r1_additive": float(cos_joint_vs_r1),
        "cos_cell_A_vs_singleA": float(cos_A_vs_singleA),
        "cos_cell_B_vs_singleB": float(cos_B_vs_singleB),
        "joint_total_energy": joint_total_energy,
        "r1_total_energy": r1_total_energy,
        "magnitude_ratio": magnitude_ratio,
        "emergence_flag": bool(emergence_flag),
        "invalid_zero_field": invalid_zero_field,
        "diverged": diverged,
        # Leakage-analysis fields
        "novel_total_power": novel_total_power,
        "novel_n_peaks": novel_n_peaks,
        "novel_cat_counts": cat_counts,
        "max_vertex_A": max_vtx_A,
        "delta_A_max_vertex": delta_A_max,
        "delta_A_mean_vertex": delta_A_mean,
        "localization_A": localization_A,
        "max_vertex_B": max_vtx_B,
        "delta_B_max_vertex": delta_B_max,
        "delta_B_mean_vertex": delta_B_mean,
        "localization_B": localization_B,
        # NEW headline score for the wall-σ sweep
        "boundary_vertex_leakage_score": boundary_vertex_leakage_score,
        "boundary_vertex_score_A_at_fB": boundary_score_A,
        "boundary_vertex_score_B_at_fA": boundary_score_B,
        # Top peaks + spectrum summaries (JJ schema parity)
        "joint_top_peaks": top_peaks(joint, freqs),
        "cell_A_top_peaks": top_peaks(cell_A_agg, freqs),
        "cell_B_top_peaks": top_peaks(cell_B_agg, freqs),
        "singleA_top_peaks": top_peaks(baseline_A["joint_spec"], baseline_A["freqs"]),
        "singleB_top_peaks": top_peaks(baseline_B["joint_spec"], baseline_B["freqs"]),
        "joint_spectrum_summary": spectrum_summary(joint, freqs),
        "cell_A_spectrum_summary": spectrum_summary(cell_A_agg, freqs),
        "cell_B_spectrum_summary": spectrum_summary(cell_B_agg, freqs),
        "singleA_spectrum_summary": spectrum_summary(baseline_A["joint_spec"], baseline_A["freqs"]),
        "singleB_spectrum_summary": spectrum_summary(baseline_B["joint_spec"], baseline_B["freqs"]),
    }


# ============================================================================
# Unit of work: one config = pair sim + 2 baselines + save + summary append
# ============================================================================
def _sigma_exp_label(sigma):
    """Format σ as '{coeff}e{exp}' string for config_id (e.g. '3e6', '1e8')."""
    if sigma <= 0:
        return "0"
    exp = int(math.floor(math.log10(sigma)))
    coeff = sigma / (10 ** exp)
    coeff_int = int(round(coeff))
    if abs(coeff - coeff_int) < 1e-6:
        return f"{coeff_int}e{exp}"
    return f"{coeff:g}e{exp}"


def _thickness_um_label(wall_thickness_m):
    """Format wall thickness in microns (integer)."""
    return f"{int(round(wall_thickness_m * 1e6))}um"


def _config_id_for(sigma, wall_thickness_m, f_A_hz, f_B_hz):
    """JJ-style config_id, e.g.
       octahedron+octahedron__wall_sigma_3e6_t50um__fA1125_fB1125
    """
    return (
        f"octahedron+octahedron__wall_sigma_{_sigma_exp_label(sigma)}"
        f"_t{_thickness_um_label(wall_thickness_m)}"
        f"__fA{int(round(f_A_hz / 1e6)):04d}_fB{int(round(f_B_hz / 1e6)):04d}"
    )


def do_config(config):
    """Run one config end-to-end. Save outputs immediately on completion."""
    np.random.seed(42)
    config_id = config["config_id"]
    out_dir = os.path.join(OUT_DIR, config_id)

    # Resume support: skip if fingerprint already written.
    if os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
        return None

    t0 = time.time()
    try:
        steps_used = config.get("steps_used", STEPS_DEFAULT)

        result = run_pair_sim_finite_sigma(
            sigma=config["sigma"],
            wall_thickness_m=config["wall_thickness_m"],
            f_A_hz=config["f_A_hz"], decoh_A=config["decoh_A"],
            f_B_hz=config["f_B_hz"], decoh_B=config["decoh_B"],
            steps=steps_used,
        )

        baseline_A = run_single_baseline(
            f_hz=config["f_A_hz"], decoh=config["decoh_A"], steps=steps_used)
        baseline_B = run_single_baseline(
            f_hz=config["f_B_hz"], decoh=config["decoh_B"], steps=steps_used)

        fingerprint = derive_fingerprint(
            result, baseline_A, baseline_B,
            f_A_hz=config["f_A_hz"], f_B_hz=config["f_B_hz"])

        elapsed = time.time() - t0
        meta = {
            **config,
            "nx": NX,
            "dx": DX,
            "cavity_radius_m": CAVITY_RADIUS_M,
            "f_fundamental_hz": F_FUNDAMENTAL,
            "steps_used": steps_used,
            "sample_every": SAMPLE_EVERY,
            "elapsed_total_s": elapsed,
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "wall_material": {
                "type": "finite_sigma",
                "sigma": float(config["sigma"]),
            },
            "engine": "tpu_resim_engine_v2",
            "predictions": {
                "P1": "monotonic rise in coupling as sigma drops 1e7 -> 1e5 S/m",
                "P2": "below sigma ~ 1e4 cavity modes merge into single doublet",
                "P3": "above sigma ~ 1e7 PEC limit recovered",
                "P4": "boundary-vertex localization holds across the sweep; localization_A falls as sigma drops",
            },
            "source_snapshot": config.get("source_snapshot", None),
        }

        save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta)

        append_summary({
            "timestamp": meta["run_timestamp"],
            "config_id": config_id,
            "sigma": config["sigma"],
            "wall_thickness_m": config["wall_thickness_m"],
            "f_A_ghz": config["f_A_hz"] / 1e9,
            "f_B_ghz": config["f_B_hz"] / 1e9,
            "decoh_A": config["decoh_A"],
            "decoh_B": config["decoh_B"],
            "steps_used": steps_used,
            "cos_joint_vs_r1": fingerprint["cos_joint_vs_r1_additive"],
            "magnitude_ratio": fingerprint["magnitude_ratio"],
            "n_joint_peaks": len(fingerprint["joint_top_peaks"]),
            "boundary_vertex_leakage_score": fingerprint["boundary_vertex_leakage_score"],
            "novel_total_power": fingerprint["novel_total_power"],
            "max_vertex_A": fingerprint["max_vertex_A"],
            "localization_A": fingerprint["localization_A"],
            "elapsed_s": elapsed,
            "diverged": int(fingerprint["diverged"]),
        })

        return fingerprint
    except Exception as exc:
        import traceback
        tb = traceback.format_exc()
        sys.stderr.write(f"\n[do_config FAILED for {config_id}]\n{tb}\n")
        sys.stderr.flush()
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "error.txt"), "w") as f:
                f.write(f"Exception: {exc}\n\n{tb}\n")
        except Exception:
            pass
        append_summary({
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "config_id": config_id,
            "sigma": config.get("sigma", ""),
            "wall_thickness_m": config.get("wall_thickness_m", ""),
            "diverged": 1,
        })
        return None


# ============================================================================
# Sweep generators
# ============================================================================
def _generate_phase1_configs():
    """Phase 1: σ sweep at fixed D = 50 μm, symmetric drive at 1.125 GHz."""
    configs = []
    for sigma in PHASE1_SIGMA_SWEEP_S_PER_M:
        cfg = {
            "sigma": float(sigma),
            "wall_thickness_m": PHASE1_WALL_THICKNESS_M,
            "f_A_hz": F_DRIVE_HZ,
            "decoh_A": DECOH_DEFAULT,
            "f_B_hz": F_DRIVE_HZ,
            "decoh_B": DECOH_DEFAULT,
            "shape_A": "octahedron",
            "shape_B": "octahedron",
            "topology": "shared_wall_finite_sigma",
        }
        cfg["config_id"] = _config_id_for(
            cfg["sigma"], cfg["wall_thickness_m"], cfg["f_A_hz"], cfg["f_B_hz"])
        configs.append(cfg)
    return configs


def _generate_phase2_configs():
    """Phase 2 (DEFERRED): wall-thickness sweep at predicted sweet-spot σ.

    Generated only when --phase2-enabled is passed alongside --phase2.
    """
    configs = []
    for D in PHASE2_WALL_THICKNESSES_M:
        cfg = {
            "sigma": float(PHASE2_SIGMA_S_PER_M),
            "wall_thickness_m": float(D),
            "f_A_hz": F_DRIVE_HZ,
            "decoh_A": DECOH_DEFAULT,
            "f_B_hz": F_DRIVE_HZ,
            "decoh_B": DECOH_DEFAULT,
            "shape_A": "octahedron",
            "shape_B": "octahedron",
            "topology": "shared_wall_finite_sigma",
        }
        cfg["config_id"] = _config_id_for(
            cfg["sigma"], cfg["wall_thickness_m"], cfg["f_A_hz"], cfg["f_B_hz"])
        configs.append(cfg)
    return configs


def _snapshot_source_for_scope(scope):
    """Archive this script + engines so each run has provenance."""
    import shutil
    import hashlib
    timestamp = time.strftime("%Y-%m-%dT%H-%M-%S")
    snap_rel = os.path.join("_scripts", f"{scope}_{timestamp}")
    snap_abs = os.path.join(OUT_DIR, snap_rel)
    os.makedirs(snap_abs, exist_ok=True)

    here = os.path.dirname(os.path.abspath(__file__))
    files_to_archive = [
        ("test_jj_wall_sigma.py", os.path.abspath(__file__)),
        ("tpu_resim_engine.py", os.path.join(here, "tpu_resim_engine.py")),
        ("tpu_resim_engine_v2.py", os.path.join(here, "tpu_resim_engine_v2.py")),
        ("cipher_candidate_verts.json", CANDIDATE_VERTS_PATH),
    ]

    manifest = {"scope": scope, "timestamp": timestamp, "files": {}}
    for fname, src in files_to_archive:
        if not os.path.exists(src):
            manifest["files"][fname] = {"status": "missing", "src": src}
            continue
        dst = os.path.join(snap_abs, fname)
        shutil.copy2(src, dst)
        with open(src, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        manifest["files"][fname] = {
            "src": src, "size_bytes": os.path.getsize(src), "sha256": sha,
        }
    with open(os.path.join(snap_abs, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    return snap_rel


# ============================================================================
# Smoke test
# ============================================================================
def run_smoke(n_workers=1):
    """One config end-to-end via do_config. ~5 min wall on local machine.

    Picks σ = 1e6 S/m (predicted near sweet spot per the pre-registered
    description's δ-table) so the smoke run also gives a first read of where
    the coupling lands.
    """
    _require_engine_v2()
    print("=" * 60)
    print("TEST JJ-Wall-σ SMOKE TEST")
    print(f"  shapes:    octahedron + octahedron")
    print(f"  wall:      σ = 1.0e6 S/m, D = {PHASE1_WALL_THICKNESS_M*1e6:.0f} μm")
    print(f"  drive:     fA = fB = {F_DRIVE_HZ/1e9:.4f} GHz (sub-fundamental, drive/F_FUND={F_DRIVE_FACTOR:.4f})")
    print(f"  decoh:     {DECOH_DEFAULT}/{DECOH_DEFAULT}")
    print(f"  steps:     {STEPS_DEFAULT}, sample_every={SAMPLE_EVERY}")
    print(f"  rolling:   {SUMMARY_CSV}")
    print("=" * 60)

    config = {
        "sigma": 1.0e6,
        "wall_thickness_m": PHASE1_WALL_THICKNESS_M,
        "f_A_hz": F_DRIVE_HZ,
        "decoh_A": DECOH_DEFAULT,
        "f_B_hz": F_DRIVE_HZ,
        "decoh_B": DECOH_DEFAULT,
        "shape_A": "octahedron",
        "shape_B": "octahedron",
        "topology": "shared_wall_finite_sigma",
    }
    config["config_id"] = "smoke__" + _config_id_for(
        config["sigma"], config["wall_thickness_m"],
        config["f_A_hz"], config["f_B_hz"])

    t0 = time.time()
    fp = do_config(config)
    if fp is None:
        print("SMOKE FAILED — see rolling_summary.csv for error row "
              "(or the per-config error.txt).")
        return None

    print()
    print("=" * 60)
    print(f"SMOKE COMPLETE in {time.time() - t0:.1f}s")
    print(f"  Output: {os.path.join(OUT_DIR, config['config_id'])}")
    print(f"  Key metrics:")
    print(f"    cos(joint, R1_additive)        = {fp['cos_joint_vs_r1_additive']:.4f}")
    print(f"    magnitude_ratio                = {fp['magnitude_ratio']:.4f}")
    print(f"    novel_total_power              = {fp['novel_total_power']:.4e}")
    print(f"    boundary_vertex_leakage_score  = {fp['boundary_vertex_leakage_score']:.4e}")
    print(f"    max_vertex_A                   = {fp['max_vertex_A']}")
    print(f"    localization_A                 = {fp['localization_A']:.3f}")
    print("=" * 60)
    return fp


# ============================================================================
# Sweep driver (multiprocessing)
# ============================================================================
def _run_sweep(configs, scope, n_workers):
    """Common multiprocessing loop for Phase 1 / Phase 2."""
    import multiprocessing as mp
    np.random.seed(42)

    snap_rel = _snapshot_source_for_scope(scope)
    print(f"Source snapshot: {os.path.join(OUT_DIR, snap_rel)}")
    for c in configs:
        c["source_snapshot"] = snap_rel

    pending = []
    for c in configs:
        out_dir = os.path.join(OUT_DIR, c["config_id"])
        if not os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
            pending.append(c)
    n_pending = len(pending)
    n_skip = len(configs) - n_pending

    print("=" * 60)
    print(f"TEST JJ-Wall-σ — scope={scope}")
    print(f"  Total configs:   {len(configs)}")
    print(f"  Already done:    {n_skip} (skipping)")
    print(f"  Pending:         {n_pending}")
    print(f"  Workers:         {n_workers}")
    print(f"  Rolling summary: {SUMMARY_CSV}")
    print(f"  Per-config out:  {OUT_DIR}/<config_id>/")
    print("=" * 60)
    print()
    print("To monitor live:")
    print(f"  tail -f {SUMMARY_CSV}")
    print()

    if n_pending == 0:
        print("Nothing to do — all configs already complete.")
        return

    t0 = time.time()
    completed = 0
    failed = 0

    if n_workers <= 1:
        for i, c in enumerate(pending):
            r = do_config(c)
            elapsed = time.time() - t0
            if r is None:
                failed += 1
            else:
                completed += 1
            avg_per = elapsed / max(1, i + 1)
            eta_min = avg_per * (n_pending - i - 1) / 60
            print(f"[{i+1}/{n_pending}] done={completed} failed={failed} "
                  f"avg={avg_per:.1f}s/config eta~{eta_min:.1f}min", flush=True)
    else:
        with mp.Pool(n_workers) as pool:
            for i, result in enumerate(pool.imap_unordered(do_config, pending)):
                elapsed = time.time() - t0
                if result is None:
                    failed += 1
                else:
                    completed += 1
                avg_per = elapsed / max(1, i + 1)
                eta_min = avg_per * (n_pending - i - 1) / 60
                print(f"[{i+1}/{n_pending}] done={completed} failed={failed} "
                      f"avg={avg_per:.1f}s/config eta~{eta_min:.1f}min", flush=True)

    total_elapsed = time.time() - t0
    print()
    print("=" * 60)
    print(f"{scope.upper()} COMPLETE in {total_elapsed/60:.1f} min")
    print(f"  Configs completed: {completed}")
    print(f"  Failed:            {failed}")
    print(f"  Summary CSV:       {SUMMARY_CSV}")
    print("=" * 60)


def run_phase1(n_workers=4):
    _require_engine_v2()
    configs = _generate_phase1_configs()
    _run_sweep(configs, scope="phase1_sigma_sweep", n_workers=n_workers)


def run_phase2(n_workers=4, enabled=False):
    """Phase 2 (wall-thickness sweep at sweet-spot σ). Deferred by default.

    Per task spec: "spec it but don't enable unless --phase2-enabled is also
    passed". This lets Phase 2 stay in the file as a documented, code-reviewed
    plan without anyone accidentally launching the secondary sweep before
    Phase 1's sweet spot has been confirmed.
    """
    if not enabled:
        print("Phase 2 is DEFERRED. Pass --phase2-enabled to actually run it.")
        print("Configs that WOULD run:")
        for c in _generate_phase2_configs():
            print(f"  {c['config_id']}   "
                  f"(σ={c['sigma']:.1e} S/m, D={c['wall_thickness_m']*1e6:.1f} μm)")
        print(f"Sweet-spot σ used: {PHASE2_SIGMA_S_PER_M:.1e} S/m "
              f"(revise after Phase 1 lands if the empirical sweet spot differs).")
        return
    _require_engine_v2()
    configs = _generate_phase2_configs()
    _run_sweep(configs, scope="phase2_thickness_sweep", n_workers=n_workers)


# ============================================================================
# Geometry audit — dump wall + cavity masks for visual inspection. Does NOT
# run any simulation. Works even when engine v2 is not present, by falling
# back to a v1-style PEC build to verify the cavity-pair geometry (the σ
# distribution is independent of mask geometry).
# ============================================================================
def run_geometry_audit():
    """Dump central-slice masks of the two cavities + shared wall.

    If engine v2 is available, also dump the σ grid so reviewers can confirm
    the wall mask is hitting the right cells with the right σ value.
    """
    audit_dir = os.path.join(OUT_DIR, "geometry_audit")
    os.makedirs(audit_dir, exist_ok=True)
    verts, faces = get_shape("octahedron")

    nx = NX
    sep_cells = 2.3 * R_CELLS
    c_A = (nx // 2 - int(sep_cells / 2), nx // 2, nx // 2)
    c_B = (nx // 2 + int(sep_cells / 2), nx // 2, nx // 2)

    # Sanity: cavity inner volumes via v1-style mask construction (these are
    # the same inner volumes the v2 helper produces — the v2 extension only
    # changes WHAT happens in wall cells, not which cells are walls vs interior).
    fn_A, fdi_A, fdo_A = _compute_face_planes(verts, faces, R_CELLS, wall_cells=2)
    fn_B, fdi_B, fdo_B = _compute_face_planes(verts, faces, R_CELLS, wall_cells=2)
    coords = np.mgrid[0:nx, 0:nx, 0:nx].astype(np.float32)
    inner_A, outer_A = _cavity_masks(coords, c_A, fn_A, fdi_A, fdo_A)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn_B, fdi_B, fdo_B)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    shared = outer_A & outer_B & ~(inner_A | inner_B)
    walls_all = (walls_A | walls_B) & ~(inner_A | inner_B)

    slice_y = nx // 2
    composite = (walls_all[:, slice_y, :].astype(np.int8)
                 + 2 * inner_A[:, slice_y, :].astype(np.int8)
                 + 3 * inner_B[:, slice_y, :].astype(np.int8))
    out_path = os.path.join(audit_dir, "octahedron_pair_central_slice.npy")
    np.save(out_path, composite)

    print("=" * 60)
    print("TEST JJ-Wall-σ GEOMETRY AUDIT")
    print("=" * 60)
    print(f"  Cavity radius (cells):  R = {R_CELLS}")
    print(f"  Center separation:      {int(sep_cells)} cells "
          f"= 2.3 × R")
    print(f"  Cell A center: {c_A}")
    print(f"  Cell B center: {c_B}")
    print(f"  inner_A cells: {int(inner_A.sum())}")
    print(f"  inner_B cells: {int(inner_B.sum())}")
    print(f"  walls (total): {int(walls_all.sum())}")
    print(f"  shared-wall region (outer_A & outer_B \\ inner): "
          f"{int(shared.sum())}")
    print(f"  central-slice composite: {out_path}")
    print(f"    legend: 0=vacuum, 1=wall, 2=cell A interior, 3=cell B interior")

    # Per-sigma wall-mask dump if v2 is available — exercises
    # build_two_cavity_pair_with_wall on three representative σ points
    # (one per regime: P3 PEC-like, predicted-sweet-spot, P2 merger).
    if EMFDTD3DMaterial is not None and build_two_cavity_pair_with_wall is not None:
        for sigma_test in (1.0e7, 1.0e6, 1.0e3):
            try:
                sim, vidx_A, vidx_B = build_two_cavity_pair_with_wall(
                    shape='octahedron',
                    R_cells=R_CELLS,
                    separation_R=2.3,
                    wall_thickness_m=PHASE1_WALL_THICKNESS_M,
                    wall_material={'type': 'finite_sigma', 'sigma': sigma_test},
                    nx=nx, ny=nx, nz=nx, dx=DX,
                )
            except Exception as exc:
                print(f"  [v2 helper] σ={sigma_test:.0e}: build FAILED: {exc}")
                continue

            # Pull whichever grids the engine exposes. v2 stores per-cell σ
            # in EMFDTD3D.sigma (inherited from v1) and the PEC mask is
            # encoded by setting σ = V1_PEC_SIGMA (≈1e7) at PEC cells. So
            # `sigma` IS the wall-material grid here.
            sigma_grid = getattr(sim, 'sigma', None)
            tag = _sigma_exp_label(sigma_test)
            if sigma_grid is not None:
                sig_arr = np.asarray(sigma_grid)
                np.save(os.path.join(audit_dir, f"sigma_grid_sigma_{tag}_central.npy"),
                        sig_arr[:, slice_y, :])
                n_wall = int((sig_arr > 0).sum())
                n_at_target = int(np.isclose(sig_arr, sigma_test).sum())
                print(f"  [v2] σ={sigma_test:.0e} S/m: "
                      f"cells with σ>0 = {n_wall}, "
                      f"cells at target σ = {n_at_target}, "
                      f"vertex_indices_A={vidx_A}, vertex_indices_B={vidx_B}")
            else:
                print(f"  [v2] σ={sigma_test:.0e}: sim built, but no `sigma` attribute. "
                      "Check engine v2 API.")
    else:
        print()
        print("  Engine v2 NOT YET BUILT — skipping σ-grid dump.")
        print(f"  Reason: {_ENGINE_V2_IMPORT_ERROR}")
        print("  Cavity-mask audit above is sufficient to validate the")
        print("  cavity-pair geometry; σ-grid validation needs v2 in place.")

    print("=" * 60)
    print(f"Geometry audit dumps at: {audit_dir}")


# ============================================================================
# CLI
# ============================================================================
def _build_parser():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--smoke", action="store_true",
                    help="run smoke test (1 config at σ=1e6, ~5 min wall)")
    ap.add_argument("--phase1", action="store_true",
                    help="run primary σ sweep at D=50 μm "
                         f"({len(PHASE1_SIGMA_SWEEP_S_PER_M)} configs)")
    ap.add_argument("--phase2", action="store_true",
                    help="describe (or, with --phase2-enabled, run) the "
                         f"secondary D sweep at σ={PHASE2_SIGMA_S_PER_M:.0e} S/m")
    ap.add_argument("--phase2-enabled", action="store_true",
                    help="actually launch Phase 2 (no-op without --phase2)")
    ap.add_argument("--workers", type=int, default=4,
                    help="multiprocessing pool size (default 4)")
    ap.add_argument("--audit-geometry", action="store_true",
                    help="dump wall + cavity masks for visual inspection; "
                         "does NOT run any sim")
    return ap


if __name__ == "__main__":
    parser = _build_parser()
    args = parser.parse_args()
    if args.audit_geometry:
        run_geometry_audit()
    elif args.smoke:
        run_smoke()
    elif args.phase1:
        run_phase1(n_workers=args.workers)
    elif args.phase2:
        run_phase2(n_workers=args.workers, enabled=args.phase2_enabled)
    else:
        parser.print_help()
        sys.exit(1)
