"""TEST JJ-Wall-FSS — Frequency-Selective-Surface Shared-Wall Coupling.

Pre-registered description:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
  test_jj_wall_fss_description.md
Engine API contract:
  /root/tpu_resim_2026_05_09/STRATEGY_wall_material_build_2026_05_12.md
Sibling harness:
  /root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py

Goal: replace the uniform-PEC shared wall between two octahedral cavities
with a split-ring-resonator (SRR) array sheet. Each SRR cell behaves as an
LC tank with f_FSS ≈ 1 / (2π·√(LC)) so the wall transmits ON-resonance
and reflects (PEC-like) OFF-resonance — a hardware-native passband.

CLI:
  python test_jj_wall_fss.py --smoke           # single design × single freq
  python test_jj_wall_fss.py --phase1          # 1.125 GHz design × 10-freq sweep
  python test_jj_wall_fss.py --phase2          # 3 designs × 10-freq sweep each
  python test_jj_wall_fss.py --phase3          # 3-zone mixed FSS × 10-freq sweep
  python test_jj_wall_fss.py --audit-geometry  # render FSS mask + cavity masks
  python test_jj_wall_fss.py --workers N       # parallelism (default 4)

Per-config output: results_test_jj_wall_fss/<config_id>/{
  meta.json, vert_spec_A.npy, vert_spec_B.npy,
  baselineA_vert.npy, baselineB_vert.npy, baselineA_joint.npy, baselineB_joint.npy,
  freqs.npy, joint_spectrum.npy, global_spec.npy, derived_fingerprint.json
}

Engine dependency: tpu_resim_engine_v2 (see STRATEGY doc). If not yet built,
all sim entry points raise RuntimeError with a clear message. Audit and
config-generation paths remain runnable so the harness wiring can be
validated before the engine lands.
"""

import argparse
import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    C_LIGHT,
    get_octahedron_faces,
    injection_pulsed_ft,
)

try:
    from tpu_resim_engine_v2 import (
        EMFDTD3DMaterial,
        build_two_cavity_pair_with_wall,
    )
    _ENGINE_V2 = True
except ImportError:
    EMFDTD3DMaterial = None
    build_two_cavity_pair_with_wall = None
    _ENGINE_V2 = False

try:
    from scipy.spatial import ConvexHull
except ImportError:
    ConvexHull = None


# ============================================================================
# Constants
# ============================================================================
PHI = (1 + math.sqrt(5)) / 2

# 256³ grid required to resolve mm-scale FSS features (cf. test description).
NX = NY = NZ = 256
CAVITY_RADIUS_M = 0.05
# Same physical extent rule as JJ: ~2.2 cavities of headroom across NX
DX = 2.2 * CAVITY_RADIUS_M / NX * 2  # ~8.6e-4 m at NX=256
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)  # ~1.5 GHz baseline
R_CELLS = int(CAVITY_RADIUS_M / DX)

# Slightly longer ringing than JJ to resolve FSS Q-factor (see description).
STEPS = 8000
SAMPLE_EVERY = 2

# Symmetric drive: both cavities run at the SAME swept frequency.
DECOH_A = 0.10
DECOH_B = 0.10

# Wall thickness (full PEC sheet; FSS aperture in conductor is the only window).
WALL_THICKNESS_M = 1.0e-3  # 1 mm

# Phase 1 / Phase 2 / Phase 3 design table (target f_FSS → SRR scaling).
# SRR LC scaling is approximate: r_srr ∝ 1/f_FSS at fixed gap/conductor
# geometry. We pin Phase 1 to (r=5 mm, g=0.1 mm) per the strategy doc and
# scale geometrically for the other targets. Calibration (Phase 1.5 in the
# pre-registration) will tighten these once the engine validation completes.
FSS_DESIGNS = {
    # design_id : (target_freq_hz, r_srr_m, gap_m, conductor_width_m,
    #              array_spacing_m, array_grid)
    "fss0750": (0.750e9, 7.5e-3,  1.5e-4, 5e-4, 1.6e-2, (4, 4)),
    "fss1125": (1.125e9, 5.0e-3,  1.0e-4, 5e-4, 1.2e-2, (6, 6)),
    "fss1500": (1.500e9, 3.75e-3, 0.75e-4, 5e-4, 0.9e-2, (8, 8)),
}

# Phase 1 single-design drive-freq sweep (Hz).
DRIVE_FREQ_SWEEP_GHZ = [0.50, 0.75, 1.00, 1.10, 1.125, 1.15, 1.25, 1.50, 2.00, 2.50]

# Common SRR fixed parameters
PEC_THICKNESS_M = 1.0e-3


OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results_test_jj_wall_fss")
os.makedirs(OUT_DIR, exist_ok=True)

SUMMARY_CSV = os.path.join(OUT_DIR, "rolling_summary.csv")
SUMMARY_COLS = [
    "timestamp", "config_id", "phase",
    "fss_design_freq_hz", "fss_r_srr_m", "fss_gap_m",
    "drive_freq_ghz", "decoh_A", "decoh_B",
    "cos_joint_vs_r1", "magnitude_ratio",
    "n_joint_peaks", "boundary_vertex_leakage_score",
    "novel_total_power", "transmission_db",
    "elapsed_s", "diverged",
]
if not os.path.exists(SUMMARY_CSV):
    with open(SUMMARY_CSV, "w") as f:
        f.write(",".join(SUMMARY_COLS) + "\n")


def append_summary(row):
    line = ",".join(str(row.get(c, "")) for c in SUMMARY_COLS)
    with open(SUMMARY_CSV, "a") as f:
        f.write(line + "\n")
        f.flush()
        try:
            os.fsync(f.fileno())
        except OSError:
            pass


# ============================================================================
# Engine guard — fail loudly if v2 isn't on disk yet.
# ============================================================================
def _require_engine_v2():
    if not _ENGINE_V2:
        raise RuntimeError(
            "Engine v2 not yet built; see STRATEGY_wall_material_build_2026_05_12.md")


# ============================================================================
# Spectrum / FFT helpers — same conventions as test_jj_fibonacci_stack.
# ============================================================================
def _hann_spec(x):
    w = np.hanning(len(x))
    return np.abs(np.fft.rfft(x * w)) ** 2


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


# ============================================================================
# FSS pattern generator (used by both engine integration and audit)
# ============================================================================
def build_srr_array_mask(nx_plane, ny_plane, dx_m,
                         r_srr_m, gap_m, conductor_width_m,
                         array_spacing_m, array_grid):
    """Construct a 2D Boolean mask of conductor cells in the wall plane.

    Convention: True where PEC conductor sits, False where the FSS aperture
    (or surrounding wall absence) admits a non-PEC update. This is the
    fundamental pattern handed to engine v2 along the wall plane; v2 lifts
    it into a 3D PEC-override layer of pec_thickness_m thickness.

    The SRR element here is a single-gap split ring: an annulus of mean
    radius r_srr_m and radial width conductor_width_m, with a single
    azimuthal cut of arc-length gap_m at theta=0.

    Args:
      nx_plane, ny_plane: cells in the plane spanned by the wall
      dx_m: cell size in meters (same as engine's dx)
      r_srr_m, gap_m, conductor_width_m: SRR geometry (meters)
      array_spacing_m: center-to-center spacing of SRR elements
      array_grid: tuple (nu, nv) — element count in each in-plane direction

    Returns:
      mask: 2D Boolean array (nx_plane × ny_plane), True = PEC conductor
      n_elements: int — number of SRR elements actually fit in the array
      element_cells: int — average conductor cells per element
    """
    mask = np.zeros((nx_plane, ny_plane), dtype=bool)
    nu, nv = array_grid

    # In-plane spacing in cells
    spacing_cells = array_spacing_m / dx_m
    r_cells = r_srr_m / dx_m
    w_cells = max(1.0, conductor_width_m / dx_m)
    gap_arc_rad = gap_m / max(r_srr_m, 1e-12)  # gap arc-length / radius

    # Center the array on the plane
    cx_plane = nx_plane / 2.0
    cy_plane = ny_plane / 2.0
    u_start = cx_plane - (nu - 1) / 2.0 * spacing_cells
    v_start = cy_plane - (nv - 1) / 2.0 * spacing_cells

    yy, xx = np.indices((nx_plane, ny_plane)).astype(np.float64)

    n_elements = 0
    cells_per_elem = []
    for iu in range(nu):
        for iv in range(nv):
            cx = u_start + iu * spacing_cells
            cy = v_start + iv * spacing_cells
            if (cx - r_cells - w_cells < 0 or
                cx + r_cells + w_cells >= nx_plane or
                cy - r_cells - w_cells < 0 or
                cy + r_cells + w_cells >= ny_plane):
                continue
            r2 = (xx - cx) ** 2 + (yy - cy) ** 2
            inner = (r_cells - w_cells / 2.0) ** 2
            outer = (r_cells + w_cells / 2.0) ** 2
            annulus = (r2 >= inner) & (r2 <= outer)
            # Gap: remove a wedge at theta near 0
            theta = np.arctan2(yy - cy, xx - cx)
            gap_zone = np.abs(theta) < (gap_arc_rad / 2.0)
            elem = annulus & ~gap_zone
            cells_added = int((elem & ~mask).sum())
            mask |= elem
            n_elements += 1
            cells_per_elem.append(int(elem.sum()))

    avg_cells = int(np.mean(cells_per_elem)) if cells_per_elem else 0
    return mask, n_elements, avg_cells


def srr_analytic_freq(r_srr_m, gap_m, conductor_width_m, eps_r=1.0):
    """Crude analytic estimate of single-SRR resonance.

    L ≈ μ₀ π r (ln(8r/w) - 2)
    C ≈ ε₀ ε_r · g · (effective area / g)  — collapsed to ε₀·ε_r·t·r/g
    where t≈w. This is order-of-magnitude only; calibration via the
    actual FDTD response is required (test description Phase 1.5).
    """
    mu_0 = 4 * math.pi * 1e-7
    eps_0 = 8.854e-12
    L = mu_0 * math.pi * r_srr_m * max(0.1, math.log(8 * r_srr_m / conductor_width_m) - 2)
    C = eps_0 * eps_r * conductor_width_m * r_srr_m / max(gap_m, 1e-12)
    return 1.0 / (2 * math.pi * math.sqrt(max(L * C, 1e-30)))


# ============================================================================
# wall_material spec builders (for engine v2)
# ============================================================================
def fss_wall_spec(design_freq_hz, r_srr_m, gap_m, conductor_width_m,
                  array_spacing_m, array_grid):
    return {
        "type": "fss_srr",
        "r_srr_m": r_srr_m,
        "gap_m": gap_m,
        "conductor_width_m": conductor_width_m,
        "array_spacing_m": array_spacing_m,
        "array_grid": array_grid,
        "pec_thickness_m": PEC_THICKNESS_M,
        # passthrough metadata so audit hooks can label without re-deriving
        "design_freq_hz": design_freq_hz,
    }


def mixed_fss_wall_spec():
    """Phase 3 — 3-zone wall with one SRR design per zone."""
    return {
        "type": "fss_srr_mixed",
        "zones": [
            fss_wall_spec(*FSS_DESIGNS["fss0750"]),
            fss_wall_spec(*FSS_DESIGNS["fss1125"]),
            fss_wall_spec(*FSS_DESIGNS["fss1500"]),
        ],
        "pec_thickness_m": PEC_THICKNESS_M,
    }


# ============================================================================
# Single-config simulation
# ============================================================================
def _setup_pair_sim(wall_material):
    """Construct the two-cavity-with-wall sim and return geom handles.

    Mirrors test_jj's pair-sim setup but routes through engine v2's
    build_two_cavity_pair_with_wall helper so the wall material treatment
    stays inside the engine.
    """
    _require_engine_v2()
    sim, vert_idx_A, vert_idx_B = build_two_cavity_pair_with_wall(
        shape="octahedron",
        R_cells=R_CELLS,
        separation_R=2.3,
        wall_thickness_m=WALL_THICKNESS_M,
        wall_material=wall_material,
        nx=NX, ny=NY, nz=NZ, dx=DX,
    )
    return sim, vert_idx_A, vert_idx_B


def _vertex_positions_from_indices(vert_idx, c_xyz, R_cells, frac=0.85):
    """Translate engine-returned unit-vertex array into integer probe cells."""
    cx, cy, cz = c_xyz
    out = []
    for v in vert_idx:
        v = np.asarray(v, dtype=float)
        n = np.linalg.norm(v)
        if n < 1e-12:
            out.append((int(cx), int(cy), int(cz)))
            continue
        p = v / n * R_cells * frac
        out.append((int(cx + p[0]), int(cy + p[1]), int(cz + p[2])))
    return out


def run_pair_sim_fss(drive_freq_hz, wall_material,
                    steps=STEPS, sample_every=SAMPLE_EVERY, decoh=DECOH_A):
    """Symmetric-drive pair sim through the FSS wall. Returns spectra dict."""
    _require_engine_v2()
    sim, vert_idx_A, vert_idx_B = _setup_pair_sim(wall_material)

    # Recover cavity centers — same convention as JJ build_*_pair
    sep = 2.3 * R_CELLS
    c_A = (NX // 2 - int(sep / 2), NY // 2, NZ // 2)
    c_B = (NX // 2 + int(sep / 2), NY // 2, NZ // 2)
    vert_pos_A = _vertex_positions_from_indices(vert_idx_A, c_A, R_CELLS)
    vert_pos_B = _vertex_positions_from_indices(vert_idx_B, c_B, R_CELLS)

    # Global probes: 7 grid-symmetric points (same set as JJ)
    global_probes = [
        (NX // 2, NY // 2, NZ // 2),
        (NX // 4, NY // 2, NZ // 2), (3 * NX // 4, NY // 2, NZ // 2),
        (NX // 2, NY // 4, NZ // 2), (NX // 2, 3 * NY // 4, NZ // 2),
        (NX // 2, NY // 2, NZ // 4), (NX // 2, NY // 2, 3 * NZ // 4),
    ]
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])

    # Coherent F-2 injection within each cavity (3 sources at first 3 vertices)
    inj_A = [vert_pos_A[0]] + (vert_pos_A[1:3] if len(vert_pos_A) >= 3 else [])
    inj_B = [vert_pos_B[0]] + (vert_pos_B[1:3] if len(vert_pos_B) >= 3 else [])

    n_samples = steps // sample_every
    vert_field_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    vert_field_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)
    global_field = np.zeros((len(global_probes), n_samples), dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - decoh
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
                sim.Ez[ix, iy, iz] += sig
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
                sim.Ez[ix, iy, iz] += sig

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

    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    vert_spec_A = np.array([_hann_spec(vert_field_A[i]) for i in range(len(vert_pos_A))])
    vert_spec_B = np.array([_hann_spec(vert_field_B[i]) for i in range(len(vert_pos_B))])
    joint_spec = _hann_spec(joint_field)
    global_spec = np.array([_hann_spec(global_field[i]) for i in range(len(global_probes))])

    return {
        "freqs": freqs,
        "vert_spec_A": vert_spec_A,
        "vert_spec_B": vert_spec_B,
        "joint_spec": joint_spec,
        "global_spec": global_spec,
        "elapsed_s": elapsed,
        "n_samples": n_samples,
        "vert_idx_A": vert_idx_A,
        "vert_idx_B": vert_idx_B,
    }


def run_single_baseline_fss(drive_freq_hz, decoh=DECOH_A,
                             steps=STEPS, sample_every=SAMPLE_EVERY):
    """Isolated single octahedron at the same drive params. Closed PEC wall
    (no FSS pattern) — this is the 'cavity B sealed' reference used for the
    additive-baseline cosine and for novel-tone extraction."""
    _require_engine_v2()
    sim, vert_idx_A, vert_idx_B = build_two_cavity_pair_with_wall(
        shape="octahedron",
        R_cells=R_CELLS,
        separation_R=2.3,
        wall_thickness_m=WALL_THICKNESS_M,
        wall_material={"type": "pec"},  # closed-wall baseline
        nx=NX, ny=NY, nz=NZ, dx=DX,
    )
    sep = 2.3 * R_CELLS
    c_A = (NX // 2 - int(sep / 2), NY // 2, NZ // 2)
    vert_pos_A = _vertex_positions_from_indices(vert_idx_A, c_A, R_CELLS)
    inj_A = [vert_pos_A[0]] + (vert_pos_A[1:3] if len(vert_pos_A) >= 3 else [])
    mid = (NX // 2, NY // 2, NZ // 2)

    n_samples = steps // sample_every
    vert_field = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)
    dt = sim.dt
    duty = 1.0 - decoh
    sample_idx = 0
    for step in range(steps):
        t = step * dt
        sig = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < NX and 0 <= iy < NY and 0 <= iz < NZ:
                sim.Ez[ix, iy, iz] += sig
        sim.step()
        if step % sample_every == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_field[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)
            joint_field[sample_idx] = sim.field_magnitude_at(*mid)
            sample_idx += 1
    fs = 1.0 / (sample_every * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    vert_spec = np.array([_hann_spec(vert_field[i]) for i in range(len(vert_pos_A))])
    joint_spec = _hann_spec(joint_field)
    return {"freqs": freqs, "vert_spec": vert_spec, "joint_spec": joint_spec}


# ============================================================================
# Derived fingerprint — JJ baseline + FSS-specific extras
# ============================================================================
def _amplitude_at_freq(freqs, spec_per_vertex, f_target, half_window_hz=50e6):
    if spec_per_vertex is None or freqs is None:
        return float("nan")
    mask = (freqs >= f_target - half_window_hz) & (freqs <= f_target + half_window_hz)
    if not mask.any():
        return float("nan")
    band = spec_per_vertex[:, mask].sum(axis=1)
    return float(np.mean(band))


def _boundary_vertex_leakage_score(vert_pair, vert_solo, freqs, f_target,
                                   vert_idx, c_A, c_B):
    """Score the per-vertex leakage on the boundary-facing vertices.

    Boundary-facing vertices: those whose position lies in the half-space
    pointing toward the partner cavity. For two cavities placed along +x
    (A at smaller x, B at larger x), A's boundary vertex has vertex.x > 0.
    The score is mean(delta on boundary) / mean(delta on bulk) — large
    means leakage concentrates on the boundary, ~1 means uniform.
    """
    if vert_pair is None or vert_solo is None:
        return float("nan")
    if vert_idx is None or len(vert_idx) == 0:
        return float("nan")
    mask = (freqs >= f_target - 50e6) & (freqs <= f_target + 50e6)
    if not mask.any():
        return float("nan")
    p_pair = vert_pair[:, mask].sum(axis=1)
    p_solo = vert_solo[:, mask].sum(axis=1)
    delta = p_pair - p_solo

    # Partner direction is +x for cell A, -x for cell B (encoded via center diff)
    partner_dir = np.sign(c_B[0] - c_A[0])  # ±1
    boundary = []
    bulk = []
    for i, v in enumerate(vert_idx):
        vx = float(np.asarray(v)[0])
        is_boundary = (vx * partner_dir) > 0.05  # tolerance for equator vertices
        (boundary if is_boundary else bulk).append(delta[i])
    if not boundary or not bulk:
        return float("nan")
    mb = float(np.mean(boundary))
    mu = float(np.mean(bulk))
    if abs(mu) < 1e-30:
        return float("inf") if mb > 0 else float("nan")
    return mb / mu


def _peak_set(spec_per_vertex, freqs, top_n=20, noise_db=-40, bin_hz=1e8):
    """Coarse rounded-bin set of top peaks across all vertices (for Jaccard)."""
    agg = spec_per_vertex.sum(axis=0)
    peaks = top_peaks(agg, freqs, top_n=top_n, noise_db=noise_db)
    return set(round(p["freq_hz"] / bin_hz) for p in peaks)


def derive_fingerprint_fss(result, baseline_A, baseline_B,
                            f_drive_hz, fss_design_freq_hz):
    """JJ-style fingerprint + transmission_db, passband_match, passband_jaccard."""
    joint = result["joint_spec"]
    vert_A = result["vert_spec_A"]
    vert_B = result["vert_spec_B"]
    freqs = result["freqs"]

    invalid_zero_field = bool(
        joint.sum() < 1e-30 or vert_A.sum() < 1e-30 or vert_B.sum() < 1e-30)
    diverged = bool(
        not np.isfinite(joint).all() or not np.isfinite(vert_A).all() or
        not np.isfinite(vert_B).all())

    cell_A_agg = vert_A.sum(axis=0)
    cell_B_agg = vert_B.sum(axis=0)
    baseline_A_agg = baseline_A["vert_spec"].sum(axis=0)
    baseline_B_agg = baseline_B["vert_spec"].sum(axis=0)

    cos_A_vs_solo = cos_distance(normalize_spectrum(cell_A_agg),
                                  normalize_spectrum(baseline_A_agg))
    cos_B_vs_solo = cos_distance(normalize_spectrum(cell_B_agg),
                                  normalize_spectrum(baseline_B_agg))
    cos_joint_vs_r1 = max(cos_A_vs_solo, cos_B_vs_solo)

    joint_total_energy = float(vert_A.sum() + vert_B.sum())
    r1_total_energy = float(baseline_A["vert_spec"].sum() +
                            baseline_B["vert_spec"].sum())
    magnitude_ratio = (joint_total_energy / r1_total_energy
                       if r1_total_energy > 1e-30 else float("nan"))

    # Transmission: 10 log10(E_B / E_A) at the drive frequency band.
    # Cavity A is the source side (closer to its own driver in our symmetric
    # build — but with symmetric drive, both sides are driven. We compute
    # transmission as the cross-wall energy ratio in a band around drive_f.)
    # Convention (Test O): negative dB means cavity 2 is weaker than 1.
    E_A_band = _amplitude_at_freq(freqs, vert_A, f_drive_hz)
    E_B_band = _amplitude_at_freq(freqs, vert_B, f_drive_hz)
    if E_A_band > 0 and np.isfinite(E_A_band) and np.isfinite(E_B_band) and E_B_band > 0:
        transmission_db = 10.0 * math.log10(E_B_band / E_A_band)
    else:
        transmission_db = float("-inf")

    # Total-power transmission across the whole spectrum (Test O style)
    E_A_total = float(vert_A.sum())
    E_B_total = float(vert_B.sum())
    if E_A_total > 0 and E_B_total > 0:
        transmission_total_db = 10.0 * math.log10(E_B_total / E_A_total)
    else:
        transmission_total_db = float("-inf")

    # Passband match: drive within ±10% of designed FSS resonance
    if fss_design_freq_hz is None or fss_design_freq_hz <= 0:
        passband_match = False
    else:
        rel = abs(f_drive_hz - fss_design_freq_hz) / fss_design_freq_hz
        passband_match = bool(rel <= 0.10)

    # Passband Jaccard: cavity-1 peaks ∩ cavity-2 peaks / union (Test O2)
    peaks_A = _peak_set(vert_A, freqs)
    peaks_B = _peak_set(vert_B, freqs)
    if peaks_A and peaks_B:
        passband_jaccard = len(peaks_A & peaks_B) / len(peaks_A | peaks_B)
    else:
        passband_jaccard = 0.0

    # Novel-tone power (matches jj_leakage_analysis convention)
    agg_joint = cell_A_agg + cell_B_agg
    agg_solo = baseline_A_agg + baseline_B_agg
    novel = np.abs(agg_joint - agg_solo)
    bg_med = np.median(novel)
    bg_mad = np.median(np.abs(novel - bg_med)) + 1e-30
    threshold = bg_med + 5.0 * bg_mad
    above = novel > threshold
    if above.any():
        top_idx_local = np.argsort(novel[above])[-10:]
        novel_total_power = float(novel[above][top_idx_local].sum())
    else:
        novel_total_power = 0.0

    # Boundary-vertex leakage score (uses partner-side localization)
    # Centers must match _setup_pair_sim convention
    sep = 2.3 * R_CELLS
    c_A = (NX // 2 - int(sep / 2), NY // 2, NZ // 2)
    c_B = (NX // 2 + int(sep / 2), NY // 2, NZ // 2)
    boundary_score_A = _boundary_vertex_leakage_score(
        vert_A, baseline_A["vert_spec"], freqs, f_drive_hz,
        result.get("vert_idx_A"), c_A, c_B)
    boundary_score_B = _boundary_vertex_leakage_score(
        vert_B, baseline_B["vert_spec"], freqs, f_drive_hz,
        result.get("vert_idx_B"), c_B, c_A)

    # Combined: max localization across the two cells
    if np.isfinite(boundary_score_A) and np.isfinite(boundary_score_B):
        boundary_vertex_leakage_score = max(boundary_score_A, boundary_score_B)
    elif np.isfinite(boundary_score_A):
        boundary_vertex_leakage_score = boundary_score_A
    elif np.isfinite(boundary_score_B):
        boundary_vertex_leakage_score = boundary_score_B
    else:
        boundary_vertex_leakage_score = float("nan")

    return {
        "cos_joint_vs_r1_additive": float(cos_joint_vs_r1),
        "cos_cell_A_vs_singleA": float(cos_A_vs_solo),
        "cos_cell_B_vs_singleB": float(cos_B_vs_solo),
        "joint_total_energy": joint_total_energy,
        "r1_total_energy": r1_total_energy,
        "magnitude_ratio": magnitude_ratio,
        "invalid_zero_field": invalid_zero_field,
        "diverged": diverged,
        # Standard JJ peak inventory
        "joint_top_peaks": top_peaks(joint, freqs),
        "cell_A_top_peaks": top_peaks(cell_A_agg, freqs),
        "cell_B_top_peaks": top_peaks(cell_B_agg, freqs),
        "singleA_top_peaks": top_peaks(baseline_A["joint_spec"], baseline_A["freqs"]),
        "singleB_top_peaks": top_peaks(baseline_B["joint_spec"], baseline_B["freqs"]),
        # FSS-specific extras
        "transmission_db": float(transmission_db),
        "transmission_total_db": float(transmission_total_db),
        "passband_match": passband_match,
        "passband_jaccard": float(passband_jaccard),
        "boundary_vertex_leakage_score": float(boundary_vertex_leakage_score),
        "boundary_score_cell_A": float(boundary_score_A),
        "boundary_score_cell_B": float(boundary_score_B),
        "novel_total_power": novel_total_power,
        "drive_freq_hz": float(f_drive_hz),
        "fss_design_freq_hz": float(fss_design_freq_hz) if fss_design_freq_hz else None,
    }


# ============================================================================
# Atomic save helpers (lifted from JJ)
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


def save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta):
    os.makedirs(out_dir, exist_ok=True)
    _atomic_save_npy(os.path.join(out_dir, "joint_spectrum.npy"), result["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_A.npy"), result["vert_spec_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_B.npy"), result["vert_spec_B"])
    _atomic_save_npy(os.path.join(out_dir, "global_spec.npy"), result["global_spec"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), result["freqs"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_joint.npy"), baseline_A["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_vert.npy"), baseline_A["vert_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_joint.npy"), baseline_B["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_vert.npy"), baseline_B["vert_spec"])
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "derived_fingerprint.json"), fingerprint)


# ============================================================================
# Unit-of-work: one config = one pair sim + 2 baselines + save
# ============================================================================
def do_config(config):
    """Run one config end-to-end. Idempotent — skips if fingerprint exists."""
    np.random.seed(42)
    config_id = config["config_id"]
    out_dir = os.path.join(OUT_DIR, config_id)
    if os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
        return None

    t0 = time.time()
    try:
        wall_material = config["wall_material"]
        drive_f = config["drive_freq_hz"]
        result = run_pair_sim_fss(drive_f, wall_material,
                                  decoh=config.get("decoh_A", DECOH_A))
        baseline_A = run_single_baseline_fss(drive_f,
                                              decoh=config.get("decoh_A", DECOH_A))
        baseline_B = run_single_baseline_fss(drive_f,
                                              decoh=config.get("decoh_B", DECOH_B))
        fingerprint = derive_fingerprint_fss(
            result, baseline_A, baseline_B,
            drive_f, config.get("fss_design_freq_hz"))

        elapsed = time.time() - t0
        meta = {
            **{k: v for k, v in config.items() if k != "wall_material"},
            "wall_material": {k: (list(v) if isinstance(v, tuple) else v)
                              for k, v in wall_material.items()
                              if k != "zones"} | (
                {"zones": [{kk: (list(vv) if isinstance(vv, tuple) else vv)
                            for kk, vv in z.items()}
                           for z in wall_material.get("zones", [])]}
                if "zones" in wall_material else {}),
            "nx": NX, "ny": NY, "nz": NZ, "dx": DX,
            "wall_thickness_m": WALL_THICKNESS_M,
            "steps_used": STEPS,
            "sample_every": SAMPLE_EVERY,
            "elapsed_total_s": elapsed,
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta)

        append_summary({
            "timestamp": meta["run_timestamp"],
            "config_id": config_id,
            "phase": config.get("phase", ""),
            "fss_design_freq_hz": config.get("fss_design_freq_hz", ""),
            "fss_r_srr_m": wall_material.get("r_srr_m", ""),
            "fss_gap_m": wall_material.get("gap_m", ""),
            "drive_freq_ghz": drive_f / 1e9,
            "decoh_A": config.get("decoh_A", DECOH_A),
            "decoh_B": config.get("decoh_B", DECOH_B),
            "cos_joint_vs_r1": fingerprint["cos_joint_vs_r1_additive"],
            "magnitude_ratio": fingerprint["magnitude_ratio"],
            "n_joint_peaks": len(fingerprint["joint_top_peaks"]),
            "boundary_vertex_leakage_score": fingerprint["boundary_vertex_leakage_score"],
            "novel_total_power": fingerprint["novel_total_power"],
            "transmission_db": fingerprint["transmission_db"],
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
            "phase": config.get("phase", ""),
            "diverged": 1,
        })
        return None


# ============================================================================
# Config generators per phase
# ============================================================================
def _config_id(phase, design_id, drive_ghz):
    return f"{phase}__{design_id}__d{int(drive_ghz*1000):04d}MHz"


def configs_phase1():
    """Single FSS design (1.125 GHz target) × 10-freq drive sweep."""
    design_id = "fss1125"
    f_design, r_srr, gap, w, sp, grid = FSS_DESIGNS[design_id]
    wall = fss_wall_spec(f_design, r_srr, gap, w, sp, grid)
    out = []
    for f_ghz in DRIVE_FREQ_SWEEP_GHZ:
        out.append({
            "config_id": _config_id("phase1", design_id, f_ghz),
            "phase": "phase1",
            "fss_design_id": design_id,
            "fss_design_freq_hz": f_design,
            "drive_freq_hz": f_ghz * 1e9,
            "decoh_A": DECOH_A, "decoh_B": DECOH_B,
            "wall_material": wall,
        })
    return out


def configs_phase2():
    """Three FSS designs × 10-freq drive sweep each."""
    out = []
    for design_id, (f_design, r_srr, gap, w, sp, grid) in FSS_DESIGNS.items():
        wall = fss_wall_spec(f_design, r_srr, gap, w, sp, grid)
        for f_ghz in DRIVE_FREQ_SWEEP_GHZ:
            out.append({
                "config_id": _config_id("phase2", design_id, f_ghz),
                "phase": "phase2",
                "fss_design_id": design_id,
                "fss_design_freq_hz": f_design,
                "drive_freq_hz": f_ghz * 1e9,
                "decoh_A": DECOH_A, "decoh_B": DECOH_B,
                "wall_material": wall,
            })
    return out


def configs_phase3():
    """Mixed-element FSS (3 zones) × drive freq sweep."""
    wall = mixed_fss_wall_spec()
    # For passband_match in mixed wall: leave design_freq null (no single passband).
    out = []
    for f_ghz in DRIVE_FREQ_SWEEP_GHZ:
        out.append({
            "config_id": _config_id("phase3", "fssMIX", f_ghz),
            "phase": "phase3",
            "fss_design_id": "fssMIX",
            "fss_design_freq_hz": None,
            "drive_freq_hz": f_ghz * 1e9,
            "decoh_A": DECOH_A, "decoh_B": DECOH_B,
            "wall_material": wall,
        })
    return out


# ============================================================================
# Smoke / phase / audit runners
# ============================================================================
def run_smoke():
    print("=" * 60)
    print("TEST JJ-Wall-FSS SMOKE TEST")
    print("Pair: octahedron + octahedron, FSS wall @ 1.125 GHz design")
    print(f"Drive: f={DRIVE_FREQ_SWEEP_GHZ[4]:.3f} GHz (on-resonance)")
    print(f"Decoh: {DECOH_A} / {DECOH_B}  |  Grid: {NX}³ @ dx={DX:.3e} m")
    print(f"Rolling summary: {SUMMARY_CSV}")
    print("=" * 60)
    design_id = "fss1125"
    f_design, r_srr, gap, w, sp, grid = FSS_DESIGNS[design_id]
    wall = fss_wall_spec(f_design, r_srr, gap, w, sp, grid)
    config = {
        "config_id": _config_id("smoke", design_id, DRIVE_FREQ_SWEEP_GHZ[4]),
        "phase": "smoke",
        "fss_design_id": design_id,
        "fss_design_freq_hz": f_design,
        "drive_freq_hz": DRIVE_FREQ_SWEEP_GHZ[4] * 1e9,
        "decoh_A": DECOH_A, "decoh_B": DECOH_B,
        "wall_material": wall,
    }
    t0 = time.time()
    fp = do_config(config)
    if fp is None:
        print("SMOKE FAILED — see error.txt / rolling_summary.csv")
        return None
    print("\n" + "=" * 60)
    print(f"SMOKE COMPLETE in {time.time() - t0:.1f}s")
    print(f"  transmission_db        = {fp['transmission_db']:.2f}")
    print(f"  transmission_total_db  = {fp['transmission_total_db']:.2f}")
    print(f"  passband_match         = {fp['passband_match']}")
    print(f"  passband_jaccard       = {fp['passband_jaccard']:.3f}")
    print(f"  cos_joint_vs_r1        = {fp['cos_joint_vs_r1_additive']:.4f}")
    print(f"  magnitude_ratio        = {fp['magnitude_ratio']:.4f}")
    print(f"  boundary_leakage_score = {fp['boundary_vertex_leakage_score']:.3f}")
    print(f"  novel_total_power      = {fp['novel_total_power']:.3e}")
    print("=" * 60)
    return fp


def run_phase(phase, n_workers=4):
    import multiprocessing as mp
    np.random.seed(42)
    gen = {"phase1": configs_phase1, "phase2": configs_phase2, "phase3": configs_phase3}[phase]
    configs = gen()
    pending = [c for c in configs
               if not os.path.exists(os.path.join(OUT_DIR, c["config_id"],
                                                  "derived_fingerprint.json"))]
    n_done = len(configs) - len(pending)
    print("=" * 60)
    print(f"TEST JJ-Wall-FSS — {phase}")
    print(f"  Total configs:   {len(configs)}")
    print(f"  Already done:    {n_done}")
    print(f"  Pending:         {len(pending)}")
    print(f"  Workers:         {n_workers}")
    print(f"  Rolling summary: {SUMMARY_CSV}")
    print("=" * 60)
    if not pending:
        print("Nothing to do.")
        return
    t0 = time.time()
    done = 0
    failed = 0
    with mp.Pool(n_workers) as pool:
        for i, r in enumerate(pool.imap_unordered(do_config, pending)):
            elapsed = time.time() - t0
            if r is None:
                failed += 1
            else:
                done += 1
            eta_min = elapsed / max(1, i + 1) * (len(pending) - i - 1) / 60
            print(f"[{i+1}/{len(pending)}] done={done} failed={failed} "
                  f"eta~{eta_min:.1f}min", flush=True)
    total = time.time() - t0
    print()
    print("=" * 60)
    print(f"{phase} COMPLETE in {total/60:.1f} min  ({done} done, {failed} failed)")
    print("=" * 60)


def run_geometry_audit():
    """Render the FSS pattern + cavity masks as 2D arrays so a human can
    eyeball the conductor topology and per-element cell counts before any
    expensive sim launches."""
    audit_dir = os.path.join(OUT_DIR, "geometry_audit")
    os.makedirs(audit_dir, exist_ok=True)
    print("=" * 60)
    print("TEST JJ-Wall-FSS GEOMETRY AUDIT")
    print(f"Grid: {NX}³, dx = {DX:.3e} m, R_cells = {R_CELLS}")
    print(f"Wall plane size: {NY} × {NZ} cells = "
          f"{NY*DX*1000:.1f} × {NZ*DX*1000:.1f} mm")
    print("=" * 60)

    for design_id, (f_design, r_srr, gap, w, sp, grid) in FSS_DESIGNS.items():
        mask, n_elements, avg_cells = build_srr_array_mask(
            nx_plane=NY, ny_plane=NZ, dx_m=DX,
            r_srr_m=r_srr, gap_m=gap, conductor_width_m=w,
            array_spacing_m=sp, array_grid=grid)
        analytic = srr_analytic_freq(r_srr, gap, w)
        out_path = os.path.join(audit_dir, f"fss_mask_{design_id}.npy")
        np.save(out_path, mask.astype(np.int8))
        print(f"\n  design={design_id}  target={f_design/1e9:.3f} GHz")
        print(f"    r_srr={r_srr*1000:.3f} mm  gap={gap*1e3:.3f} mm  "
              f"w={w*1e3:.3f} mm  spacing={sp*1e3:.2f} mm  grid={grid}")
        print(f"    SRR radius in cells: {r_srr/DX:.2f}  "
              f"conductor width in cells: {w/DX:.2f}  "
              f"gap arc in cells: {gap/DX:.2f}")
        print(f"    elements fit:   {n_elements} (of {grid[0]*grid[1]} requested)")
        print(f"    PEC cells/elem: {avg_cells}")
        print(f"    total PEC cells in wall plane: {int(mask.sum())}")
        print(f"    plane PEC fraction: {mask.sum()/mask.size*100:.2f}%")
        print(f"    analytic SRR freq (crude LC): {analytic/1e9:.3f} GHz")
        print(f"    saved mask -> {out_path} (shape {mask.shape})")

    # Render cavity inner masks (octahedron, at center A and B) for context.
    # We do this without the engine — pure-geometry mask.
    verts, faces = get_octahedron_faces()
    sep = 2.3 * R_CELLS
    c_A = np.array([NX // 2 - int(sep / 2), NY // 2, NZ // 2])
    c_B = np.array([NX // 2 + int(sep / 2), NY // 2, NZ // 2])
    # Compute face planes
    fn, fdi = [], []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        n = np.linalg.norm(normal)
        if n < 1e-10:
            continue
        normal /= n
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        fn.append(normal)
        fdi.append(d * R_CELLS)
    fn = np.array(fn); fdi = np.array(fdi)

    def cavity_inner(c):
        coords = np.mgrid[0:NX, 0:NY, 0:NZ].astype(np.float32)
        coords[0] -= c[0]; coords[1] -= c[1]; coords[2] -= c[2]
        inside = np.ones((NX, NY, NZ), dtype=bool)
        for i in range(len(fn)):
            sd = fn[i, 0] * coords[0] + fn[i, 1] * coords[1] + fn[i, 2] * coords[2]
            inside &= (sd <= fdi[i])
        return inside

    inner_A = cavity_inner(c_A)
    inner_B = cavity_inner(c_B)
    mid_x = (c_A[0] + c_B[0]) // 2
    # Wall plane slice — show FSS at the midpoint along x
    print(f"\n  wall plane x-index: {mid_x}")
    print(f"  cavity A center: {tuple(c_A.tolist())}  inner cells: {int(inner_A.sum())}")
    print(f"  cavity B center: {tuple(c_B.tolist())}  inner cells: {int(inner_B.sum())}")

    # Composite y-z slice at the wall plane: 0=vacuum, 1=cavityA wall-adjacent,
    # 2=cavityB wall-adjacent, 3=PEC FSS conductor (using 1125 design as the
    # canonical render).
    canonical_mask, _, _ = build_srr_array_mask(
        nx_plane=NY, ny_plane=NZ, dx_m=DX,
        r_srr_m=FSS_DESIGNS["fss1125"][1], gap_m=FSS_DESIGNS["fss1125"][2],
        conductor_width_m=FSS_DESIGNS["fss1125"][3],
        array_spacing_m=FSS_DESIGNS["fss1125"][4],
        array_grid=FSS_DESIGNS["fss1125"][5])

    composite = np.zeros((NY, NZ), dtype=np.int8)
    # Mark which (y,z) cells fall inside cavity A or B at the wall plane
    # (those should be vacuum apertures regardless of FSS).
    composite[inner_A[mid_x]] = 1
    composite[inner_B[mid_x]] = 2
    composite[canonical_mask & ~(inner_A[mid_x] | inner_B[mid_x])] = 3
    composite_path = os.path.join(audit_dir, "composite_wall_plane.npy")
    np.save(composite_path, composite)
    print(f"\n  composite wall-plane slice saved -> {composite_path}")
    print(f"    shape {composite.shape}, codes: 0=vacuum, 1=cavityA-mouth, "
          f"2=cavityB-mouth, 3=FSS PEC")

    # Render a small ASCII preview centered on the wall (sampled every 8 cells)
    print("\n  ASCII preview of canonical FSS pattern (1125 design), "
          "subsampled 8× (':' empty, '#' PEC):")
    stride = max(1, NY // 64)
    for j in range(0, NY, stride):
        row = "    "
        for k in range(0, NZ, stride):
            row += "#" if canonical_mask[j, k] else ":"
        print(row)
    print("\n  Audit dumps complete -> {}".format(audit_dir))


# ============================================================================
# CLI
# ============================================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="run a single FSS×freq config end-to-end")
    ap.add_argument("--phase1", action="store_true",
                    help="single FSS design × 10-freq drive sweep")
    ap.add_argument("--phase2", action="store_true",
                    help="three FSS designs × 10-freq drive sweep each")
    ap.add_argument("--phase3", action="store_true",
                    help="mixed-element FSS × 10-freq drive sweep")
    ap.add_argument("--audit-geometry", action="store_true",
                    help="render FSS mask + cavity masks for visual inspection")
    ap.add_argument("--workers", type=int, default=4,
                    help="parallel worker count (default 4)")
    args = ap.parse_args()

    if args.audit_geometry:
        run_geometry_audit()
    elif args.smoke:
        run_smoke()
    elif args.phase1:
        run_phase("phase1", n_workers=args.workers)
    elif args.phase2:
        run_phase("phase2", n_workers=args.workers)
    elif args.phase3:
        run_phase("phase3", n_workers=args.workers)
    else:
        ap.print_help()
        sys.exit(1)
