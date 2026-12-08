"""TEST JJ — Fibonacci Stack with Mismatched Drive (Phase 1: N=2).

Pre-registered description: /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_description.md
Audit status: UNAUDITED — contrarian audit pending before full launch.

Phase 1 (this script): N=2 pair tests across 9 cells × 3 coupling topologies
× teeter-totter (f, decoh) sweep. Smoke test runs one config end-to-end
to validate the framework before full sweep launches.

CLI:
  python test_jj_fibonacci_stack.py --smoke           # 1 config, ~5 min
  python test_jj_fibonacci_stack.py --phase1          # full sweep, ~3 days
  python test_jj_fibonacci_stack.py --audit-geometry  # dump wall masks for visual audit

Output: results_test_jj/<config_id>/{meta.json, vertex_spectra.npy,
joint_spectrum.npy, global_spectrum.npy, derived_fingerprint.json}
"""

import argparse
import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# 2026-05-14 producer-protocol fix: import phase-preserving probe class
# from engine_v2 (subclass of EMFDTD3D, backward-compatible per CONTRACT
# in engine_v2 docstring — reproduces v1 to <=1e-10 with material grids None).
# Helpers (injection_pulsed_ft, get_octahedron_faces, C_LIGHT) still live in v1.
from tpu_resim_engine import (
    EMFDTD3D as _EMFDTD3D_V1,  # kept as fallback; not used after producer-fix
    C_LIGHT,
    get_octahedron_faces,
    injection_pulsed_ft,
)
from tpu_resim_engine_v2 import EMFDTD3DMaterial as EMFDTD3D  # noqa: F811

try:
    from scipy.spatial import ConvexHull
except ImportError:
    ConvexHull = None

# ============================================================================
# Constants
# ============================================================================
PHI = (1 + math.sqrt(5)) / 2

NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS_BASE = 3500   # base step count at decoh=0 (full duty)
SAMPLE_EVERY = 2


def steps_for_decoh(decoh_max, base=STEPS_BASE):
    """Scale STEPS so effective ringing cycles stay constant across decoh sweep.
    Pulsed f|t has duty = 1 - decoh. Total active time = STEPS * duty.
    To keep active time constant, scale STEPS by 1/duty. Cap at 3× base
    to bound compute.
    """
    duty = max(0.1, 1.0 - decoh_max)  # floor at 10% duty
    factor = min(3.0, 1.0 / duty)
    return int(base * factor / 0.9)  # slight headroom

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_jj")
os.makedirs(OUT_DIR, exist_ok=True)

# Rolling summary CSV — appended one row per completed sim.
# tail -f this to monitor progress in real time.
SUMMARY_CSV = os.path.join(OUT_DIR, "rolling_summary.csv")
SUMMARY_COLS = [
    "timestamp", "config_id", "shape_A", "shape_B", "topology", "coupling_val",
    "f_A_ghz", "decoh_A", "f_B_ghz", "decoh_B", "steps_used",
    "cos_joint_vs_r1", "cos_cellA_vs_singleA", "cos_cellB_vs_singleB",
    "joint_total_energy", "r1_total_energy", "magnitude_ratio",
    "n_joint_peaks", "elapsed_s", "emergence_flag", "invalid_zero_field", "diverged",
]
if not os.path.exists(SUMMARY_CSV):
    with open(SUMMARY_CSV, "w") as f:
        f.write(",".join(SUMMARY_COLS) + "\n")


def append_summary(row):
    """Append a row to the rolling summary CSV. Thread/process safe via append mode."""
    line = ",".join(str(row.get(c, "")) for c in SUMMARY_COLS)
    with open(SUMMARY_CSV, "a") as f:
        f.write(line + "\n")
        f.flush()
        try:
            os.fsync(f.fileno())
        except OSError:
            pass


def save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta):
    """Persist a single sim's outputs immediately on completion. Atomic via
    write-to-tmp-then-rename so a partial file is never observed."""
    os.makedirs(out_dir, exist_ok=True)

    def _atomic_save_npy(path, arr):
        # np.save() appends .npy if path string doesn't end in .npy. Using a
        # file handle bypasses that auto-append so the temp path is what we say.
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            np.save(f, arr)
        os.rename(tmp, path)

    def _atomic_save_json(path, obj):
        tmp = path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(obj, f, indent=2, default=float)
        os.rename(tmp, path)

    _atomic_save_npy(os.path.join(out_dir, "joint_spectrum.npy"), result["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_A.npy"), result["vert_spec_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_B.npy"), result["vert_spec_B"])
    _atomic_save_npy(os.path.join(out_dir, "global_spec.npy"), result["global_spec"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), result["freqs"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_joint.npy"), baseline_A["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_vert.npy"), baseline_A["vert_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_joint.npy"), baseline_B["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_vert.npy"), baseline_B["vert_spec"])
    # 2026-05-14 producer-protocol fix: persist phase-preserving complex
    # spectra + raw Ez time-domain traces. Unblocks P1 (polarization),
    # P2 (transfer entropy), Thread 18 (bonding/antibonding parity),
    # CMT v3 (per-mode DMD/PCA), Thread 20 (delayed-choice). Storage cost
    # is ~6x the legacy npy set per config — trivial vs FDTD compute cost.
    if "vert_spec_A_complex" in result:
        _atomic_save_npy(os.path.join(out_dir, "vert_spec_A_complex.npy"),
                         result["vert_spec_A_complex"])
        _atomic_save_npy(os.path.join(out_dir, "vert_spec_B_complex.npy"),
                         result["vert_spec_B_complex"])
        _atomic_save_npy(os.path.join(out_dir, "joint_spec_complex.npy"),
                         result["joint_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "global_spec_complex.npy"),
                         result["global_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "vert_field_A_ez_trace.npy"),
                         result["vert_field_A_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "vert_field_B_ez_trace.npy"),
                         result["vert_field_B_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "joint_field_ez_trace.npy"),
                         result["joint_field_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "global_field_ez_trace.npy"),
                         result["global_field_ez_trace"])
        # Sample period for the Ez traces (sample_every * dt)
        meta["dt_sample"] = result.get("dt_sample")

    # 2026-05-15 polarization extension (P1): persist Ex/Ey traces + complex
    # FFTs alongside Ez. Storage cost: ~2× the Ez block. Together with Ez
    # this makes the full electric-field vector available for downstream
    # Stokes-parameter / ellipticity / polarization-orientation analysis.
    if "vert_field_A_ex_trace" in result:
        for kind in ("ex", "ey"):
            _atomic_save_npy(os.path.join(out_dir, f"vert_field_A_{kind}_trace.npy"),
                             result[f"vert_field_A_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"vert_field_B_{kind}_trace.npy"),
                             result[f"vert_field_B_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"joint_field_{kind}_trace.npy"),
                             result[f"joint_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"global_field_{kind}_trace.npy"),
                             result[f"global_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"vert_spec_A_{kind}_complex.npy"),
                             result[f"vert_spec_A_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"vert_spec_B_{kind}_complex.npy"),
                             result[f"vert_spec_B_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"joint_spec_{kind}_complex.npy"),
                             result[f"joint_spec_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"global_spec_{kind}_complex.npy"),
                             result[f"global_spec_{kind}_complex"])
    if "vert_spec_complex" in baseline_A:
        _atomic_save_npy(os.path.join(out_dir, "baselineA_joint_complex.npy"),
                         baseline_A["joint_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "baselineA_vert_complex.npy"),
                         baseline_A["vert_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "baselineA_joint_ez_trace.npy"),
                         baseline_A["joint_field_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "baselineA_vert_ez_trace.npy"),
                         baseline_A["vert_field_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "baselineB_joint_complex.npy"),
                         baseline_B["joint_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "baselineB_vert_complex.npy"),
                         baseline_B["vert_spec_complex"])
        _atomic_save_npy(os.path.join(out_dir, "baselineB_joint_ez_trace.npy"),
                         baseline_B["joint_field_ez_trace"])
        _atomic_save_npy(os.path.join(out_dir, "baselineB_vert_ez_trace.npy"),
                         baseline_B["vert_field_ez_trace"])
    # 2026-05-15 polarization extension (P1) baseline mirror.
    if "vert_field_ex_trace" in baseline_A:
        for kind in ("ex", "ey"):
            _atomic_save_npy(os.path.join(out_dir, f"baselineA_joint_{kind}_trace.npy"),
                             baseline_A[f"joint_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineA_vert_{kind}_trace.npy"),
                             baseline_A[f"vert_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineA_vert_{kind}_complex.npy"),
                             baseline_A[f"vert_spec_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineA_joint_{kind}_complex.npy"),
                             baseline_A[f"joint_spec_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineB_joint_{kind}_trace.npy"),
                             baseline_B[f"joint_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineB_vert_{kind}_trace.npy"),
                             baseline_B[f"vert_field_{kind}_trace"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineB_vert_{kind}_complex.npy"),
                             baseline_B[f"vert_spec_{kind}_complex"])
            _atomic_save_npy(os.path.join(out_dir, f"baselineB_joint_{kind}_complex.npy"),
                             baseline_B[f"joint_spec_{kind}_complex"])
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "derived_fingerprint.json"), fingerprint)

CANDIDATE_VERTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "cipher_candidate_verts.json")

# ============================================================================
# Shape registry
# ============================================================================
# 9 cells locked per Test JJ description. Some sourced from
# cipher_candidate_verts.json (Test T validated set), others constructed.

def _hex_prism_verts():
    """12 vertices: hexagonal top + hexagonal bottom."""
    verts = []
    for sign in [+1.0, -1.0]:
        for k in range(6):
            theta = 2 * math.pi * k / 6
            verts.append([math.cos(theta), math.sin(theta), sign * 0.75])
    return np.array(verts, dtype=float)


def _cube_antiprism_verts(twist_deg=0.0):
    """8 vertices: square top + square bottom rotated by twist_deg.
    twist=0 → cube (CUBIFY archetype purest)
    twist=45 → square antiprism
    twist≈40 → in cipher_candidate "cube_antiprism" continuum (FRUSTRATE purest)
    """
    twist = math.radians(twist_deg)
    verts = []
    for k in range(4):
        theta_top = 2 * math.pi * k / 4
        verts.append([math.cos(theta_top), math.sin(theta_top), +0.5])
    for k in range(4):
        theta_bot = 2 * math.pi * k / 4 + twist
        verts.append([math.cos(theta_bot), math.sin(theta_bot), -0.5])
    return np.array(verts, dtype=float)


def _dipyramid_9fold_verts():
    """11 vertices: 9-gon equator + 2 poles. {9}-fold dipyramid."""
    verts = []
    for k in range(9):
        theta = 2 * math.pi * k / 9
        verts.append([math.cos(theta), math.sin(theta), 0.0])
    verts.append([0.0, 0.0, +1.0])
    verts.append([0.0, 0.0, -1.0])
    return np.array(verts, dtype=float)


def _planar_hex_sheet_verts():
    """12 vertices: 6 inner hex + 6 outer hex on z=0 plane.
    Slight z offset (±0.05) gives finite 3D thickness so ConvexHull works
    and the FDTD has a meaningful cavity volume. Effectively 2D-flat.
    """
    verts = []
    for k in range(6):
        theta = 2 * math.pi * k / 6
        verts.append([0.5 * math.cos(theta), 0.5 * math.sin(theta), +0.05])
        verts.append([1.0 * math.cos(theta + math.pi / 6),
                      1.0 * math.sin(theta + math.pi / 6), -0.05])
    return np.array(verts, dtype=float)


# Shapes sourced inline
_INLINE_SHAPES = {
    "hex_prism": _hex_prism_verts,
    "planar_hex_sheet": _planar_hex_sheet_verts,
    "cube_antiprism_0": lambda: _cube_antiprism_verts(0.0),
    "cube_antiprism_40": lambda: _cube_antiprism_verts(40.0),
    "dipyramid_9fold": _dipyramid_9fold_verts,
}

# Shapes sourced from candidate verts JSON
_JSON_SHAPES = {"bicone", "prism_7fold", "prism_11fold", "prism_13fold"}


def get_shape(name):
    """Unified shape access. Returns (verts, faces) normalized to unit max-norm."""
    if name == "octahedron":
        return get_octahedron_faces()
    if name in _INLINE_SHAPES:
        verts = _INLINE_SHAPES[name]()
    elif name in _JSON_SHAPES:
        with open(CANDIDATE_VERTS_PATH) as f:
            sv = json.load(f)
        verts = np.array(sv[name], dtype=float)
    else:
        raise KeyError(f"Unknown shape: {name}")

    # Normalize to unit max-norm vertex
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm

    # Convex hull for faces
    if ConvexHull is None:
        raise RuntimeError("scipy.spatial.ConvexHull required for faces")
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        # Coplanar/degenerate — add tiny perturbation
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


# ============================================================================
# Coupling topology builders
# ============================================================================

def _compute_face_planes(verts, faces, R_cells, wall_cells):
    """Return (normals, dist_inner, dist_outer) for cavity face planes."""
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
    """Inner-volume + outer-shell masks for one cavity."""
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


def build_aperture_pair(sim, verts_A, faces_A, c_A, R_A,
                        verts_B, faces_B, c_B, R_B,
                        aperture_r_cells, septum_thickness=2, wall_cells=2):
    """Two cavities along x with PEC septum + circular aperture at midpoint.
    aperture_r=0 → fully sealed (control). aperture_r>0 → coupling through hole."""
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn_A, fdi_A, fdo_A = _compute_face_planes(verts_A, faces_A, R_A, wall_cells)
    fn_B, fdi_B, fdo_B = _compute_face_planes(verts_B, faces_B, R_B, wall_cells)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)

    inner_A, outer_A = _cavity_masks(coords, c_A, fn_A, fdi_A, fdo_A)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn_B, fdi_B, fdo_B)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B

    mid_x = (c_A[0] + c_B[0]) // 2
    half_t = max(1, septum_thickness // 2)
    septum = np.zeros((Nx, Ny, Nz), dtype=bool)
    x_lo, x_hi = max(0, mid_x - half_t), min(Nx, mid_x + half_t)
    septum[x_lo:x_hi, :, :] = True

    if aperture_r_cells > 0:
        cy = (c_A[1] + c_B[1]) // 2
        cz = (c_A[2] + c_B[2]) // 2
        ys = np.arange(Ny).reshape(1, Ny, 1)
        zs = np.arange(Nz).reshape(1, 1, Nz)
        in_aperture = ((ys - cy) ** 2 + (zs - cz) ** 2) < aperture_r_cells ** 2
        septum[x_lo:x_hi, :, :] &= ~in_aperture[0, :, :]

    septum &= ~(inner_A | inner_B)
    walls = (walls_A | walls_B | septum) & ~(inner_A | inner_B)
    sim.set_conductor(walls)
    return inner_A, inner_B, walls


def build_shared_wall_pair(sim, verts_A, faces_A, c_A, R_A,
                           verts_B, faces_B, c_B, R_B,
                           wall_thickness_cells, wall_cells_outer=2):
    """Two cavities placed with their walls touching (or overlapping into a
    shared wall of given thickness). Coupling proceeds via finite-conductivity
    tunneling through the shared wall.

    wall_thickness=0 → cavities merged (walls coincide → no PEC between)
    wall_thickness>0 → PEC shared wall of given thickness; coupling decreases
    with thickness.
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    # Use small outer wall so the SHARED region is the dominant interface
    fn_A, fdi_A, fdo_A = _compute_face_planes(verts_A, faces_A, R_A, wall_cells_outer)
    fn_B, fdi_B, fdo_B = _compute_face_planes(verts_B, faces_B, R_B, wall_cells_outer)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)

    inner_A, outer_A = _cavity_masks(coords, c_A, fn_A, fdi_A, fdo_A)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn_B, fdi_B, fdo_B)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B

    # Shared-wall region: overlap of A's outer shell and B's outer shell
    shared_region = outer_A & outer_B & ~(inner_A | inner_B)

    if wall_thickness_cells == 0:
        # Merged: remove the shared region from walls (cavities become a single
        # peanut-shaped volume)
        walls = (walls_A | walls_B) & ~shared_region & ~(inner_A | inner_B)
    else:
        # PEC shared wall thickness controls coupling
        walls = (walls_A | walls_B) & ~(inner_A | inner_B)

    sim.set_conductor(walls)
    return inner_A, inner_B, walls


def build_near_field_pair(sim, verts_A, faces_A, c_A, R_A,
                          verts_B, faces_B, c_B, R_B,
                          gap_cells, wall_cells_outer=1):
    """Two sealed cavities separated by vacuum gap. Both cavities have
    thin walls (wall_cells_outer=1) so finite-conductivity leakage through
    the back walls produces near-field coupling. Gap is just vacuum.
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn_A, fdi_A, fdo_A = _compute_face_planes(verts_A, faces_A, R_A, wall_cells_outer)
    fn_B, fdi_B, fdo_B = _compute_face_planes(verts_B, faces_B, R_B, wall_cells_outer)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)

    inner_A, outer_A = _cavity_masks(coords, c_A, fn_A, fdi_A, fdo_A)
    inner_B, outer_B = _cavity_masks(coords, c_B, fn_B, fdi_B, fdo_B)
    walls_A = outer_A & ~inner_A
    walls_B = outer_B & ~inner_B
    walls = (walls_A | walls_B) & ~(inner_A | inner_B)
    sim.set_conductor(walls)
    return inner_A, inner_B, walls


# ============================================================================
# Vertex sampling
# ============================================================================
def get_vertex_positions(verts, center_xyz, R_cells, frac=0.85):
    """Probe positions slightly inside each vertex (avoid wall-cell zeros)."""
    cx, cy, cz = center_xyz
    positions = []
    for i, v in enumerate(verts):
        n = np.linalg.norm(v)
        if n < 1e-10:
            positions.append((int(cx), int(cy), int(cz)))
            continue
        pos = v / n * R_cells * frac
        positions.append((int(cx + pos[0]), int(cy + pos[1]), int(cz + pos[2])))
    return positions


# ============================================================================
# Run a single pair sim
# ============================================================================
def run_pair_sim(shape_A, shape_B, topology, coupling_val,
                 f_A_hz, decoh_A, f_B_hz, decoh_B,
                 nx=NX, steps=None, sample_every=SAMPLE_EVERY, dx=DX,
                 sep_R=2.3, verbose=False):
    if steps is None:
        steps = steps_for_decoh(max(decoh_A, decoh_B))
    """Single pair simulation. Returns dict with all field probe spectra."""
    verts_A, faces_A = get_shape(shape_A)
    verts_B, faces_B = get_shape(shape_B)

    sim = EMFDTD3D(nx, nx, nx, dx)
    R = R_CELLS
    sep = sep_R * R
    c_A = (nx // 2 - int(sep / 2), nx // 2, nx // 2)
    c_B = (nx // 2 + int(sep / 2), nx // 2, nx // 2)

    if topology == "aperture":
        inner_A, inner_B, walls = build_aperture_pair(
            sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
            aperture_r_cells=int(coupling_val))
    elif topology == "shared_wall":
        inner_A, inner_B, walls = build_shared_wall_pair(
            sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
            wall_thickness_cells=int(coupling_val))
    elif topology == "near_field":
        # gap_cells controls cell separation; use sep_R variant
        # Note: gap is set via cell positions, not as wall param
        gap = int(coupling_val)
        sep_modified = (2 * R + gap) / R
        sep_m = sep_modified * R
        c_A = (nx // 2 - int(sep_m / 2), nx // 2, nx // 2)
        c_B = (nx // 2 + int(sep_m / 2), nx // 2, nx // 2)
        inner_A, inner_B, walls = build_near_field_pair(
            sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
            gap_cells=gap)
    else:
        raise ValueError(f"Unknown topology: {topology}")

    vert_pos_A = get_vertex_positions(verts_A, c_A, R)
    vert_pos_B = get_vertex_positions(verts_B, c_B, R)

    # Joint probe: midpoint between centers (in aperture / gap / wall)
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])
    # 6 global probes at grid-symmetric points
    global_probes = [
        (nx // 2, nx // 2, nx // 2),  # center
        (nx // 4, nx // 2, nx // 2), (3 * nx // 4, nx // 2, nx // 2),
        (nx // 2, nx // 4, nx // 2), (nx // 2, 3 * nx // 4, nx // 2),
        (nx // 2, nx // 2, nx // 4), (nx // 2, nx // 2, 3 * nx // 4),
    ]

    # F-2 injection: 3-source coherent in each cavity, but at independent (f, decoh)
    # Cell A: 3 source points around vertex 0 of A; Cell B: same for B
    inj_A = [vert_pos_A[0]] + (
        [vert_pos_A[1], vert_pos_A[2]] if len(vert_pos_A) >= 3 else [])
    inj_B = [vert_pos_B[0]] + (
        [vert_pos_B[1], vert_pos_B[2]] if len(vert_pos_B) >= 3 else [])

    # Time series storage.
    # 2026-05-14 producer-protocol fix: persist phase-preserving Ez vector
    # probe (signed), raw time-domain trace, AND complex FFT alongside the
    # legacy squared-magnitude |FFT|². Unblocks polarization (P1), bonding/
    # antibonding parity (Thread 18), and transfer entropy (P2) downstream
    # analyses. See engine_gaps.md gap #6.
    #   - Legacy `vert_field_*` (scalar |E|) preserved for backward compat
    #     with existing fingerprint extraction.
    #   - New `vert_field_*_ez` (signed Ez via field_component_at) preserves
    #     phase relationships needed for bonding/antibonding parity.
    #   - New raw traces persisted in return dict.
    #   - New complex FFTs persisted alongside squared-magnitude.
    n_samples = steps // sample_every
    vert_field_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)
    global_field = np.zeros((len(global_probes), n_samples), dtype=np.float32)
    # Phase-preserving Ez (signed, no DC artifact under FFT)
    vert_field_A_ez = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B_ez = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field_ez = np.zeros(n_samples, dtype=np.float32)
    global_field_ez = np.zeros((len(global_probes), n_samples), dtype=np.float32)
    # 2026-05-15 polarization extension (P1 in session checklist):
    # also record signed Ex and Ey traces. Together with Ez, this gives
    # the full electric field vector at each probe — Stokes parameters,
    # ellipticity, polarization orientation, Poincaré-sphere distribution
    # become computable. Memory cost: 2× the Ez storage. Adds ~150 MB to
    # a 750-config sweep.
    vert_field_A_ex = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B_ex = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field_ex = np.zeros(n_samples, dtype=np.float32)
    global_field_ex = np.zeros((len(global_probes), n_samples), dtype=np.float32)
    vert_field_A_ey = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B_ey = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field_ey = np.zeros(n_samples, dtype=np.float32)
    global_field_ey = np.zeros((len(global_probes), n_samples), dtype=np.float32)

    dt = sim.dt
    sample_idx = 0
    t_start = time.time()

    # Map decoherence to f|t duty cycle: duty = 1 - decoh (low decoh = long pulse-on)
    duty_A = 1.0 - decoh_A
    duty_B = 1.0 - decoh_B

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
                ex, ey, ez = sim.field_vector_at(ix, iy, iz)
                vert_field_A_ex[i, sample_idx] = ex
                vert_field_A_ey[i, sample_idx] = ey
                vert_field_A_ez[i, sample_idx] = ez
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_field_B[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
                ex, ey, ez = sim.field_vector_at(ix, iy, iz)
                vert_field_B_ex[i, sample_idx] = ex
                vert_field_B_ey[i, sample_idx] = ey
                vert_field_B_ez[i, sample_idx] = ez
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            ex, ey, ez = sim.field_vector_at(*mid)
            joint_field_ex[sample_idx] = ex
            joint_field_ey[sample_idx] = ey
            joint_field_ez[sample_idx] = ez
            for i, p in enumerate(global_probes):
                global_field[i, sample_idx] = sim.field_magnitude_at(*p)
                ex, ey, ez = sim.field_vector_at(*p)
                global_field_ex[i, sample_idx] = ex
                global_field_ey[i, sample_idx] = ey
                global_field_ez[i, sample_idx] = ez
            sample_idx += 1

    elapsed = time.time() - t_start
    if verbose:
        print(f"  sim: {elapsed:.1f}s ({n_samples} samples)")

    # FFT each probe
    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    def spec_complex(x):
        """Complex FFT — preserves phase. Squared magnitude derivable via
        |spec|². Use complex form for any phase-sensitive analysis
        (bonding/antibonding parity, polarization correlation)."""
        w = np.hanning(len(x))
        return np.fft.rfft(x * w)

    def spec(x):
        """Legacy squared-magnitude FFT — preserved for backward-compat
        with existing fingerprint extraction. New analyses should prefer
        the complex form above."""
        return np.abs(spec_complex(x)) ** 2

    vert_spec_A = np.array([spec(vert_field_A[i]) for i in range(len(vert_pos_A))])
    vert_spec_B = np.array([spec(vert_field_B[i]) for i in range(len(vert_pos_B))])
    joint_spec = spec(joint_field)
    global_spec = np.array([spec(global_field[i]) for i in range(len(global_probes))])
    # Complex FFT of the phase-preserving Ez traces — phase-sensitive analyses
    # use these (bonding/antibonding, polarization correlation, completion-latch)
    vert_spec_A_complex = np.array(
        [spec_complex(vert_field_A_ez[i]) for i in range(len(vert_pos_A))])
    vert_spec_B_complex = np.array(
        [spec_complex(vert_field_B_ez[i]) for i in range(len(vert_pos_B))])
    joint_spec_complex = spec_complex(joint_field_ez)
    global_spec_complex = np.array(
        [spec_complex(global_field_ez[i]) for i in range(len(global_probes))])
    # Complex FFTs for Ex, Ey (P1 polarization analysis enablement, 2026-05-15)
    vert_spec_A_ex_complex = np.array(
        [spec_complex(vert_field_A_ex[i]) for i in range(len(vert_pos_A))])
    vert_spec_A_ey_complex = np.array(
        [spec_complex(vert_field_A_ey[i]) for i in range(len(vert_pos_A))])
    vert_spec_B_ex_complex = np.array(
        [spec_complex(vert_field_B_ex[i]) for i in range(len(vert_pos_B))])
    vert_spec_B_ey_complex = np.array(
        [spec_complex(vert_field_B_ey[i]) for i in range(len(vert_pos_B))])
    joint_spec_ex_complex = spec_complex(joint_field_ex)
    joint_spec_ey_complex = spec_complex(joint_field_ey)
    global_spec_ex_complex = np.array(
        [spec_complex(global_field_ex[i]) for i in range(len(global_probes))])
    global_spec_ey_complex = np.array(
        [spec_complex(global_field_ey[i]) for i in range(len(global_probes))])

    return {
        # Legacy fields (scalar |E|, squared-magnitude FFT) — backward compat
        "freqs": freqs,
        "vert_spec_A": vert_spec_A,
        "vert_spec_B": vert_spec_B,
        "joint_spec": joint_spec,
        "global_spec": global_spec,
        "elapsed_s": elapsed,
        "n_samples": n_samples,
        # NEW 2026-05-14: phase-preserving Ez complex FFT (sign-preserved,
        # no DC-bin artifact, phase relationships intact)
        "vert_spec_A_complex": vert_spec_A_complex,
        "vert_spec_B_complex": vert_spec_B_complex,
        "joint_spec_complex": joint_spec_complex,
        "global_spec_complex": global_spec_complex,
        # NEW 2026-05-14: raw time-domain Ez traces (transfer entropy,
        # delayed-choice signature reorganization, DMD/PCA per-mode decomp)
        "vert_field_A_ez_trace": vert_field_A_ez,
        "vert_field_B_ez_trace": vert_field_B_ez,
        "joint_field_ez_trace": joint_field_ez,
        "global_field_ez_trace": global_field_ez,
        # NEW 2026-05-15: Ex/Ey traces + complex FFTs (P1 polarization
        # analysis: Stokes parameters, ellipticity, polarization orientation,
        # Poincaré-sphere distribution per probe per config).
        "vert_field_A_ex_trace": vert_field_A_ex,
        "vert_field_A_ey_trace": vert_field_A_ey,
        "vert_field_B_ex_trace": vert_field_B_ex,
        "vert_field_B_ey_trace": vert_field_B_ey,
        "joint_field_ex_trace": joint_field_ex,
        "joint_field_ey_trace": joint_field_ey,
        "global_field_ex_trace": global_field_ex,
        "global_field_ey_trace": global_field_ey,
        "vert_spec_A_ex_complex": vert_spec_A_ex_complex,
        "vert_spec_A_ey_complex": vert_spec_A_ey_complex,
        "vert_spec_B_ex_complex": vert_spec_B_ex_complex,
        "vert_spec_B_ey_complex": vert_spec_B_ey_complex,
        "joint_spec_ex_complex": joint_spec_ex_complex,
        "joint_spec_ey_complex": joint_spec_ey_complex,
        "global_spec_ex_complex": global_spec_ex_complex,
        "global_spec_ey_complex": global_spec_ey_complex,
        "dt_sample": float(sample_every * dt),  # sample period for traces
    }


def run_single_baseline(shape, f_hz, decoh, nx=NX, steps=None,
                        sample_every=SAMPLE_EVERY, dx=DX):
    if steps is None:
        steps = steps_for_decoh(decoh)
    """Isolated single-cavity baseline at same drive params. Used for
    R1_ADDITIVE comparison."""
    verts, faces = get_shape(shape)
    sim = EMFDTD3D(nx, nx, nx, dx)
    R = R_CELLS
    c = (nx // 2, nx // 2, nx // 2)

    # Single cavity, wall_cells=2
    fn, fdi, fdo = _compute_face_planes(verts, faces, R, 2)
    coords = np.mgrid[0:nx, 0:nx, 0:nx].astype(np.float32)
    inner, outer = _cavity_masks(coords, c, fn, fdi, fdo)
    walls = outer & ~inner
    sim.set_conductor(walls)

    vert_pos = get_vertex_positions(verts, c, R)
    inj = [vert_pos[0]] + (
        [vert_pos[1], vert_pos[2]] if len(vert_pos) >= 3 else [])
    mid = (nx // 2, nx // 2, nx // 2)

    # 2026-05-14 producer-protocol fix mirror — see run_pair() for full
    # rationale. Adds phase-preserving Ez vector probe, raw time-domain
    # trace persistence, and complex FFT alongside legacy |FFT|².
    n_samples = steps // sample_every
    vert_field = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)
    vert_field_ez = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    joint_field_ez = np.zeros(n_samples, dtype=np.float32)
    # 2026-05-15 polarization mirror — see run_pair() for rationale.
    vert_field_ex = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    vert_field_ey = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    joint_field_ex = np.zeros(n_samples, dtype=np.float32)
    joint_field_ey = np.zeros(n_samples, dtype=np.float32)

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
                ex, ey, ez = sim.field_vector_at(ix, iy, iz)
                vert_field_ex[i, sample_idx] = ex
                vert_field_ey[i, sample_idx] = ey
                vert_field_ez[i, sample_idx] = ez
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            ex, ey, ez = sim.field_vector_at(*mid)
            joint_field_ex[sample_idx] = ex
            joint_field_ey[sample_idx] = ey
            joint_field_ez[sample_idx] = ez
            sample_idx += 1

    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    def spec_complex(x):
        w = np.hanning(len(x))
        return np.fft.rfft(x * w)

    def spec(x):
        return np.abs(spec_complex(x)) ** 2

    vert_spec = np.array([spec(vert_field[i]) for i in range(len(vert_pos))])
    joint_spec = spec(joint_field)
    vert_spec_complex = np.array(
        [spec_complex(vert_field_ez[i]) for i in range(len(vert_pos))])
    joint_spec_complex = spec_complex(joint_field_ez)
    vert_spec_ex_complex = np.array(
        [spec_complex(vert_field_ex[i]) for i in range(len(vert_pos))])
    vert_spec_ey_complex = np.array(
        [spec_complex(vert_field_ey[i]) for i in range(len(vert_pos))])
    joint_spec_ex_complex = spec_complex(joint_field_ex)
    joint_spec_ey_complex = spec_complex(joint_field_ey)

    return {
        "freqs": freqs,
        "vert_spec": vert_spec,
        "joint_spec": joint_spec,
        # NEW 2026-05-14 fields
        "vert_spec_complex": vert_spec_complex,
        "joint_spec_complex": joint_spec_complex,
        "vert_field_ez_trace": vert_field_ez,
        "joint_field_ez_trace": joint_field_ez,
        # NEW 2026-05-15: Ex/Ey traces + complex FFTs (P1)
        "vert_field_ex_trace": vert_field_ex,
        "vert_field_ey_trace": vert_field_ey,
        "joint_field_ex_trace": joint_field_ex,
        "joint_field_ey_trace": joint_field_ey,
        "vert_spec_ex_complex": vert_spec_ex_complex,
        "vert_spec_ey_complex": vert_spec_ey_complex,
        "joint_spec_ex_complex": joint_spec_ex_complex,
        "joint_spec_ey_complex": joint_spec_ey_complex,
        "dt_sample": float(sample_every * dt),
    }


# ============================================================================
# Fingerprint derivation + R1_ADDITIVE comparison
# ============================================================================
def cos_distance(a, b):
    a = np.asarray(a, dtype=float).flatten()
    b = np.asarray(b, dtype=float).flatten()
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-30 or nb < 1e-30:
        return 1.0  # one is zero → maximally distant
    return 1.0 - float(np.dot(a, b) / (na * nb))


def normalize_spectrum(s):
    """L2-normalize a spectrum so cos-distance compares SHAPE not magnitude."""
    s = np.asarray(s, dtype=float)
    n = np.linalg.norm(s)
    return s / n if n > 1e-30 else s


def derive_fingerprint(result, baseline_A, baseline_B):
    """Compute the derived fingerprint metrics for emergence detection.

    Audit fixes applied:
    - A1.2: R1_ADDITIVE compared against per-cell VERTEX spectra
            (not the midpoint, which is undefined for isolated cavities).
    - A2.1: Add magnitude_ratio alongside cos-distance.
    - A5.1: explicit zero-field detection.
    - A5.2: NaN/inf detection.
    """
    joint = result["joint_spec"]
    vert_A = result["vert_spec_A"]
    vert_B = result["vert_spec_B"]

    # Diagnostics: invalid / diverged
    invalid_zero_field = bool(
        joint.sum() < 1e-30 or vert_A.sum() < 1e-30 or vert_B.sum() < 1e-30
    )
    diverged = bool(
        not np.isfinite(joint).all() or not np.isfinite(vert_A).all() or
        not np.isfinite(vert_B).all()
    )

    # Per-cell vs single baseline (CORRECTED per audit A1.2):
    #   Compare each cell's vertex-aggregated spectrum from the JOINT sim
    #   against the same cell's vertex-aggregated spectrum from its ISOLATED sim.
    cell_A_agg = vert_A.sum(axis=0)
    cell_B_agg = vert_B.sum(axis=0)
    baseline_A_agg = baseline_A["vert_spec"].sum(axis=0)
    baseline_B_agg = baseline_B["vert_spec"].sum(axis=0)

    cos_A_vs_singleA = cos_distance(normalize_spectrum(cell_A_agg),
                                     normalize_spectrum(baseline_A_agg))
    cos_B_vs_singleB = cos_distance(normalize_spectrum(cell_B_agg),
                                     normalize_spectrum(baseline_B_agg))

    # R1_ADDITIVE (CORRECTED): predicted joint per-cell spectra = singles unchanged.
    # The emergence signal is per-cell SHIFT under coupling. Combine the two
    # per-cell shifts into a single "joint-emergence" score = max of the two.
    cos_joint_vs_r1 = max(cos_A_vs_singleA, cos_B_vs_singleB)

    # Magnitude metric (A2.1): how much total energy changed
    joint_total_energy = float(vert_A.sum() + vert_B.sum())
    r1_total_energy = float(baseline_A["vert_spec"].sum() +
                            baseline_B["vert_spec"].sum())
    magnitude_ratio = (joint_total_energy / r1_total_energy
                       if r1_total_energy > 1e-30 else float("nan"))

    # Peak extraction — top 30 peaks plus full-spectrum summary statistics.
    # Top-30 future-proofs the JSON against needing to re-derive from .npy
    # for forensic / NMF / cluster re-analysis. Spectrum-summary fields
    # (centroid, entropy, peak-density-per-band) provide global signal
    # shape without storing the full 2000-bin array.
    def top_peaks(spec, freqs, top_n=30, noise_db=-40):
        spec = np.asarray(spec)
        if not np.isfinite(spec).all() or spec.max() <= 0:
            return []
        db = 10 * np.log10(spec / spec.max() + 1e-30)
        is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_db)
        cand = np.where(is_peak)[0] + 1
        cand = sorted(cand, key=lambda i: -spec[i])[:top_n]
        return [{"freq_hz": float(freqs[i]),
                 "amp": float(np.sqrt(spec[i]))} for i in cand]

    def spectrum_summary(spec, freqs):
        """Global signal-shape descriptors derived from full spectrum.
        Compact (5 floats + small histogram) but captures gross structure.
        """
        spec = np.asarray(spec, dtype=float)
        if not np.isfinite(spec).all() or spec.sum() <= 0:
            return {"centroid_hz": 0.0, "bandwidth_hz": 0.0,
                    "entropy_bits": 0.0, "peak_count_above_-30dB": 0,
                    "band_energy_fraction": [0.0] * 8}
        # Spectral centroid (frequency-weighted mean)
        total = spec.sum()
        centroid = float((freqs * spec).sum() / total)
        # Spectral bandwidth (RMS spread around centroid)
        bandwidth = float(np.sqrt(((freqs - centroid) ** 2 * spec).sum() / total))
        # Shannon entropy of normalized spectrum (bits)
        p = spec / total
        p_nz = p[p > 1e-30]
        entropy = float(-(p_nz * np.log2(p_nz)).sum())
        # Above-noise peak count for a coarse mode-count metric
        if spec.max() > 0:
            db = 10 * np.log10(spec / spec.max() + 1e-30)
            is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > -30)
            peak_count = int(is_peak.sum())
        else:
            peak_count = 0
        # Energy fraction in 8 log-spaced frequency bands across [0, fs/2]
        f_max = freqs.max() if freqs.max() > 0 else 1.0
        edges = np.linspace(0, f_max, 9)
        band_frac = []
        for i in range(8):
            mask = (freqs >= edges[i]) & (freqs < edges[i + 1])
            band_frac.append(float(spec[mask].sum() / total) if mask.any() else 0.0)
        return {
            "centroid_hz": centroid,
            "bandwidth_hz": bandwidth,
            "entropy_bits": entropy,
            "peak_count_above_-30dB": peak_count,
            "band_energy_fraction": band_frac,
        }

    freqs = result["freqs"]

    # Emergence flag: pre-registered threshold from test description P2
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
        # Top 30 peaks (bumped from 10 for future-proof re-analysis)
        "joint_top_peaks": top_peaks(joint, freqs),
        "singleA_top_peaks": top_peaks(baseline_A["joint_spec"], baseline_A["freqs"]),
        "singleB_top_peaks": top_peaks(baseline_B["joint_spec"], baseline_B["freqs"]),
        # Top-30 peaks for the per-cell aggregated vertex spectra
        "cell_A_top_peaks": top_peaks(cell_A_agg, freqs),
        "cell_B_top_peaks": top_peaks(cell_B_agg, freqs),
        # Spectrum-summary statistics — gross signal shape without storing raw
        "joint_spectrum_summary": spectrum_summary(joint, freqs),
        "cell_A_spectrum_summary": spectrum_summary(cell_A_agg, freqs),
        "cell_B_spectrum_summary": spectrum_summary(cell_B_agg, freqs),
        "singleA_spectrum_summary": spectrum_summary(baseline_A["joint_spec"], baseline_A["freqs"]),
        "singleB_spectrum_summary": spectrum_summary(baseline_B["joint_spec"], baseline_B["freqs"]),
    }


# ============================================================================
# Unit-of-work: one config = one pair sim + 2 baselines + save + summary append
# ============================================================================
def do_config(config):
    """Run one config end-to-end. Save outputs immediately on completion.
    Returns the fingerprint dict so a parallel pool can aggregate.

    config = {
      "config_id": str,
      "shape_A": str, "shape_B": str,
      "topology": str, "coupling_val": int,
      "f_A_hz": float, "decoh_A": float,
      "f_B_hz": float, "decoh_B": float,
    }
    """
    np.random.seed(42)  # audit A4.2 — deterministic ConvexHull perturbations
    config_id = config["config_id"]
    out_dir = os.path.join(OUT_DIR, config_id)

    # Skip if already done (re-runnable, idempotent)
    if os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
        return None

    t0 = time.time()
    try:
        # CRITICAL: all 3 sims in a config use the SAME steps so their FFT
        # spectra have the same bin count and can be directly compared.
        # Scale by max decoh across the three drive points (most demanding).
        max_decoh = max(config["decoh_A"], config["decoh_B"])
        steps_used = steps_for_decoh(max_decoh)

        result = run_pair_sim(
            config["shape_A"], config["shape_B"],
            config["topology"], config["coupling_val"],
            config["f_A_hz"], config["decoh_A"],
            config["f_B_hz"], config["decoh_B"],
            steps=steps_used)

        baseline_A = run_single_baseline(
            config["shape_A"], config["f_A_hz"], config["decoh_A"],
            steps=steps_used)
        baseline_B = run_single_baseline(
            config["shape_B"], config["f_B_hz"], config["decoh_B"],
            steps=steps_used)

        fingerprint = derive_fingerprint(result, baseline_A, baseline_B)

        elapsed = time.time() - t0
        meta = {
            **config,
            "nx": NX,
            "steps_used": steps_used,
            "elapsed_total_s": elapsed,
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            # source_snapshot is the path (relative to results_test_jj/) of the
            # archived test script + engine that generated this config. Allows
            # the website to provide a "view source" link for each result.
            "source_snapshot": config.get("source_snapshot", None),
        }

        save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta)

        append_summary({
            "timestamp": meta["run_timestamp"],
            "config_id": config_id,
            "shape_A": config["shape_A"], "shape_B": config["shape_B"],
            "topology": config["topology"],
            "coupling_val": config["coupling_val"],
            "f_A_ghz": config["f_A_hz"] / 1e9,
            "decoh_A": config["decoh_A"],
            "f_B_ghz": config["f_B_hz"] / 1e9,
            "decoh_B": config["decoh_B"],
            "steps_used": steps_used,
            "cos_joint_vs_r1": fingerprint["cos_joint_vs_r1_additive"],
            "cos_cellA_vs_singleA": fingerprint["cos_cell_A_vs_singleA"],
            "cos_cellB_vs_singleB": fingerprint["cos_cell_B_vs_singleB"],
            "joint_total_energy": fingerprint["joint_total_energy"],
            "r1_total_energy": fingerprint["r1_total_energy"],
            "magnitude_ratio": fingerprint["magnitude_ratio"],
            "n_joint_peaks": len(fingerprint["joint_top_peaks"]),
            "elapsed_s": elapsed,
            "emergence_flag": int(fingerprint["emergence_flag"]),
            "invalid_zero_field": int(fingerprint["invalid_zero_field"]),
            "diverged": int(fingerprint["diverged"]),
        })

        return fingerprint
    except Exception as exc:
        # Log failure as a row so it's visible in summary
        import traceback
        tb = traceback.format_exc()
        sys.stderr.write(f"\n[do_config FAILED for {config_id}]\n{tb}\n")
        sys.stderr.flush()
        # Save traceback to a per-config error file too
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "error.txt"), "w") as f:
                f.write(f"Exception: {exc}\n\n{tb}\n")
        except Exception:
            pass
        append_summary({
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "config_id": config_id,
            "shape_A": config.get("shape_A", ""),
            "shape_B": config.get("shape_B", ""),
            "topology": config.get("topology", ""),
            "diverged": 1,
        })
        return None


# ============================================================================
# Smoke test
# ============================================================================
def run_smoke():
    """One full pair config end-to-end via do_config. Validate the framework."""
    print("=" * 60)
    print("TEST JJ SMOKE TEST")
    print("Pair: octahedron + octahedron, aperture=4 cells")
    print("Drive: cell A (f=0.75 f0, decoh=0.10); cell B (f=0.75 f0, decoh=0.30)")
    print(f"Rolling summary at: {SUMMARY_CSV}")
    print("=" * 60)

    f0 = F_FUNDAMENTAL
    config = {
        "config_id": "smoke_octa_octa_aperture4_decohA10_decohB30",
        "shape_A": "octahedron", "shape_B": "octahedron",
        "topology": "aperture", "coupling_val": 4,
        "f_A_hz": 0.75 * f0, "decoh_A": 0.10,
        "f_B_hz": 0.75 * f0, "decoh_B": 0.30,
    }
    t0 = time.time()
    fp = do_config(config)
    if fp is None:
        print("SMOKE FAILED — see rolling_summary.csv for error row")
        return None

    print("\n" + "=" * 60)
    print(f"SMOKE TEST COMPLETE in {time.time() - t0:.1f}s")
    print(f"Output: {os.path.join(OUT_DIR, config['config_id'])}")
    print("Key metrics:")
    print(f"  cos(joint, R1_additive) = {fp['cos_joint_vs_r1_additive']:.4f}")
    print(f"    (>0.15 → emergence; <0.05 → trivial superposition)")
    print(f"  cos(cell_A, singleA)   = {fp['cos_cell_A_vs_singleA']:.4f}")
    print(f"  cos(cell_B, singleB)   = {fp['cos_cell_B_vs_singleB']:.4f}")
    print(f"  magnitude_ratio        = {fp['magnitude_ratio']:.4f}")
    print(f"  joint_total_energy     = {fp['joint_total_energy']:.4e}")
    print(f"  r1_total_energy        = {fp['r1_total_energy']:.4e}")
    print(f"  n_joint_top_peaks      = {len(fp['joint_top_peaks'])}")
    print(f"  emergence_flag         = {fp['emergence_flag']}")
    print(f"  invalid_zero_field     = {fp['invalid_zero_field']}")
    print(f"  diverged               = {fp['diverged']}")
    print("=" * 60)
    return fp


# ============================================================================
# Phase 1 sweep generator + multiprocessing driver
# ============================================================================
def _generate_phase1_configs(scope="initial_dense"):
    """Generate the Phase 1 config grid.

    scope='initial_dense': octa+octa, aperture only, full decoh × frequency
        mismatch sweep at strongest coupling. 25 configs. ~75 min wall on
        8-way parallel.

    scope='topology_compare': adds shared_wall and near_field at one
        coupling each. Adds 50 more configs.

    scope='full_phase1': all 9 cells × 3 topologies × full sweep. Multi-day.
    """
    configs = []
    f0 = F_FUNDAMENTAL

    # Decoh teeter-totter: 5 points sweep from 0.10/0.50 anti-balanced
    # through 0.30/0.30 balanced to 0.50/0.10 mirror anti-balanced.
    decoh_pairs = [
        (0.10, 0.50),
        (0.20, 0.40),
        (0.30, 0.30),
        (0.40, 0.20),
        (0.50, 0.10),
    ]

    # Frequency mismatch: 5 points. f_A fixed at 0.75·f₀; f_B sweeps.
    # Includes 1.0 (matched), φ-ratios, 1.707 (4D triality).
    f_A_factor = 0.75
    f_B_factors = [0.5, 0.618, 0.75, 1.0, 1.707]

    def add_topology(shape_pair, topology, coupling_vals):
        s_A, s_B = shape_pair
        for c in coupling_vals:
            for d_A, d_B in decoh_pairs:
                for f_B_factor in f_B_factors:
                    cid = (
                        f"{s_A}+{s_B}__{topology}_c{c}"
                        f"__dA{int(d_A*100):02d}_dB{int(d_B*100):02d}"
                        f"__fA{int(f_A_factor*1000):03d}_fB{int(f_B_factor*1000):04d}"
                    )
                    configs.append({
                        "config_id": cid,
                        "shape_A": s_A, "shape_B": s_B,
                        "topology": topology,
                        "coupling_val": c,
                        "f_A_hz": f_A_factor * f0,
                        "decoh_A": d_A,
                        "f_B_hz": f_B_factor * f0,
                        "decoh_B": d_B,
                    })

    if scope == "initial_dense":
        # octa+octa, aperture only, coupling=8 (strongest)
        add_topology(("octahedron", "octahedron"), "aperture", [8])
    elif scope == "topology_compare":
        add_topology(("octahedron", "octahedron"), "aperture", [8])
        add_topology(("octahedron", "octahedron"), "shared_wall", [0])
        add_topology(("octahedron", "octahedron"), "near_field", [4])
    elif scope == "full_phase1":
        # 5 same-shape pairs (known-working shapes)
        for shape in ["octahedron", "bicone", "prism_7fold", "prism_11fold", "prism_13fold"]:
            add_topology((shape, shape), "aperture", [4, 8])
            add_topology((shape, shape), "shared_wall", [0, 4])
            add_topology((shape, shape), "near_field", [2, 8])
    elif scope == "hetero_pair":
        # F1 — Hetero-pair JJ sweep (added 2026-05-14, session-checklist F1).
        # CMT v2 (finding doc 24) discovered: combine_with_te11 collapses to
        # a config-level constant on HOMO pairs (shape_A == shape_B), giving
        # IDENTICAL top-N rankings to v1. The cipher boundary factor can
        # only differentiate cavities, NOT modes within a cavity. To test
        # whether cipher BF actually adds discrimination we MUST have
        # hetero pairs (shape_A != shape_B). 5 unique shapes → C(5,2) = 10
        # ordered pairs (or 5×4 = 20 with both orderings, but we use
        # 10 unordered to avoid trivial symmetry duplicates) × 3 topologies
        # × subset of (f, decoh) sweep = ~150-300 configs. Targets the
        # MODE-CONVERSION classification path (added in v4 notation A2.1).
        shapes = ["octahedron", "bicone", "prism_7fold",
                  "prism_11fold", "prism_13fold"]
        # Reduced sweep to keep runtime ~3-6 hr at 16 workers
        decoh_subset = [(0.10, 0.50), (0.30, 0.30), (0.50, 0.10)]
        f_B_subset = [0.618, 1.0, 1.707]
        # Unordered pairs (10 total)
        for i, s_A in enumerate(shapes):
            for s_B in shapes[i+1:]:
                for topo, cval in [("aperture", 8), ("shared_wall", 4),
                                   ("near_field", 4)]:
                    for d_A, d_B in decoh_subset:
                        for f_B_factor in f_B_subset:
                            cid = (
                                f"{s_A}+{s_B}__{topo}_c{cval}"
                                f"__dA{int(d_A*100):02d}_dB{int(d_B*100):02d}"
                                f"__fA{int(f_A_factor*1000):03d}"
                                f"_fB{int(f_B_factor*1000):04d}"
                            )
                            configs.append({
                                "config_id": cid,
                                "shape_A": s_A, "shape_B": s_B,
                                "topology": topo, "coupling_val": cval,
                                "f_A_hz": f_A_factor * f0, "decoh_A": d_A,
                                "f_B_hz": f_B_factor * f0, "decoh_B": d_B,
                            })
    else:
        raise ValueError(f"Unknown Phase 1 scope: {scope}")

    return configs


def _snapshot_source_for_scope(scope):
    """Copy the running test script + engine into results_test_jj/_scripts/
    so every scope's data has its generating source archived alongside it.

    Returns the snapshot directory path (relative to OUT_DIR) for embedding
    in each config's meta.json — enables website 'view source' link.
    """
    import shutil, hashlib
    timestamp = time.strftime("%Y-%m-%dT%H-%M-%S")
    snap_rel = os.path.join("_scripts", f"{scope}_{timestamp}")
    snap_abs = os.path.join(OUT_DIR, snap_rel)
    os.makedirs(snap_abs, exist_ok=True)

    files_to_archive = [
        ("test_jj_fibonacci_stack.py", os.path.abspath(__file__)),
        ("tpu_resim_engine.py",
         os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "tpu_resim_engine.py")),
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

    return snap_rel  # e.g. "_scripts/initial_dense_2026-05-11T20-30-00"


def run_phase1(scope="initial_dense", n_workers=8):
    """Launch Phase 1 sweep. Uses multiprocessing.Pool for parallel execution.
    Each config is fully independent. Resume support via do_config's idempotent
    skip-if-already-done check."""
    import multiprocessing as mp

    np.random.seed(42)

    # Snapshot generating source files for this scope. Each meta.json in
    # the scope's configs will reference this path for full provenance.
    snap_rel = _snapshot_source_for_scope(scope)
    snap_abs = os.path.join(OUT_DIR, snap_rel)
    print(f"Source snapshot: {snap_abs}")

    configs = _generate_phase1_configs(scope=scope)
    # Attach snapshot path to every config so do_config can record it
    for c in configs:
        c["source_snapshot"] = snap_rel
    n_configs = len(configs)

    # Filter out already-done configs (resume support)
    pending = []
    for c in configs:
        out_dir = os.path.join(OUT_DIR, c["config_id"])
        if not os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
            pending.append(c)
    n_pending = len(pending)
    n_skip = n_configs - n_pending

    print("=" * 60)
    print(f"TEST JJ PHASE 1 — scope={scope}")
    print(f"  Total configs:   {n_configs}")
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
    print(f"PHASE 1 COMPLETE in {total_elapsed/60:.1f} min")
    print(f"  Configs completed: {completed}")
    print(f"  Failed:            {failed}")
    print(f"  Avg per config:    {total_elapsed/n_pending:.1f}s")
    print(f"  Summary CSV:       {SUMMARY_CSV}")
    print("=" * 60)


# ============================================================================
# Geometry audit dump
# ============================================================================
def run_geometry_audit():
    """Dump wall masks for visual audit of each topology."""
    audit_dir = os.path.join(OUT_DIR, "geometry_audit")
    os.makedirs(audit_dir, exist_ok=True)
    verts, faces = get_shape("octahedron")

    sep = 2.3 * R_CELLS
    c_A = (NX // 2 - int(sep / 2), NX // 2, NX // 2)
    c_B = (NX // 2 + int(sep / 2), NX // 2, NX // 2)

    for topo, cval in [("aperture", 4), ("shared_wall", 0), ("near_field", 4)]:
        sim = EMFDTD3D(NX, NY, NZ, DX)
        if topo == "aperture":
            inner_A, inner_B, walls = build_aperture_pair(
                sim, verts, faces, c_A, R_CELLS, verts, faces, c_B, R_CELLS,
                aperture_r_cells=cval)
        elif topo == "shared_wall":
            inner_A, inner_B, walls = build_shared_wall_pair(
                sim, verts, faces, c_A, R_CELLS, verts, faces, c_B, R_CELLS,
                wall_thickness_cells=cval)
        elif topo == "near_field":
            gap = cval
            sep_mod = (2 * R_CELLS + gap) / R_CELLS
            sep_m = sep_mod * R_CELLS
            c_A_n = (NX // 2 - int(sep_m / 2), NX // 2, NX // 2)
            c_B_n = (NX // 2 + int(sep_m / 2), NX // 2, NX // 2)
            inner_A, inner_B, walls = build_near_field_pair(
                sim, verts, faces, c_A_n, R_CELLS, verts, faces, c_B_n, R_CELLS,
                gap_cells=gap)

        # Save central slice
        slice_y = NX // 2
        wall_slice = walls[:, slice_y, :].astype(np.int8)
        inner_A_slice = inner_A[:, slice_y, :].astype(np.int8)
        inner_B_slice = inner_B[:, slice_y, :].astype(np.int8)
        composite = wall_slice + 2 * inner_A_slice + 3 * inner_B_slice

        out = os.path.join(audit_dir, f"{topo}_cval{cval}.npy")
        np.save(out, composite)
        print(f"  saved {out}: walls={wall_slice.sum()} innerA={inner_A_slice.sum()} innerB={inner_B_slice.sum()}")

        # Stats
        if topo == "aperture":
            mid_x = (c_A[0] + c_B[0]) // 2
            half = max(1, 2 // 2)
            septum_zone = walls[mid_x - half:mid_x + half, :, :]
            print(f"    septum cells={septum_zone.sum()} ; if aperture_r=4 expected ~aperture_r^2*pi removed")

    print(f"Geometry audit dumps at: {audit_dir}")


# ============================================================================
# CLI
# ============================================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="run smoke test (1 config)")
    ap.add_argument("--audit-geometry", action="store_true", help="dump wall masks")
    ap.add_argument("--phase1", type=str, default=None,
                    choices=["initial_dense", "topology_compare", "full_phase1"],
                    help="run Phase 1 sweep at given scope")
    ap.add_argument("--workers", type=int, default=8,
                    help="parallel worker count for Phase 1 (default 8)")
    args = ap.parse_args()

    if args.audit_geometry:
        run_geometry_audit()
    elif args.smoke:
        run_smoke()
    elif args.phase1:
        run_phase1(scope=args.phase1, n_workers=args.workers)
    else:
        ap.print_help()
        sys.exit(1)
