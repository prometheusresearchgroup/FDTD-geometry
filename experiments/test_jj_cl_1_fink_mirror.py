"""TEST JJ-CL-1 — Fink time-reversal mirror in single GWC cavity.

PURPOSE
    Existence proof for the *completion-latch* memory primitive class in GWC's
    classical-EM substrate. Lerosey et al. 2007 (Science 315:1120) demonstrated
    sub-wavelength focusing at 2.45 GHz in a chaotic cavity using a single
    transducer + time-reversal mirror; the focus is destination-defined. We
    repeat that protocol inside a validated GWC cavity per shape, and check
    whether the field re-converges at the original drive vertex V1.

    Positive (focus_score > 3) = classical-EM completion-latch confirmed at GHz
    in the same cavity class GWC actually uses; recovers the architectural
    surface area lost when fixed-point-trap was orphaned and cycle-attractor
    was falsified on prism_11fold.

    Negative (focus_score < 1.5 across all shapes) is itself a real result:
    GWC's polyhedral cavities are not chaotic enough / probes are too sparse /
    losses too high for time-reversal focusing in this implementation. Per
    [[feedback_intellectual_honesty_first]], a clean FALSIFIED verdict is
    written and the script does NOT auto-retry with different parameters.

PRE-REGISTRATION
    /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
        lookup_findings/20_lit_review_completion_latch_2026-05-14.md
    Project: [[project_completion_latch_primitive]]
    Sister:  [[project_directional_channel_memory_pivot]]

PROTOCOL  (per shape, two passes)

    Pass A — Forward run (record):
      1. Initialize EMFDTD3DMaterial cavity for the shape.
      2. Drive a sharp Gaussian impulse at one vertex V1.
      3. Record signed Ez(t) at K boundary probes (8 wall points + the other
         cavity vertices) for STEPS_FWD steps.
      4. Save the K time series.

    Pass B — Time-reverse playback (test):
      1. Re-initialize the same cavity (FRESH, all fields zero).
      2. NO drive at V1 (focus must form on its own).
      3. At step n in [0, STEPS_REV) inject the recorded probe traces into the
         boundary cells AT THE PROBE POSITIONS, but TIME-REVERSED — the value
         injected at probe k at step n is recorded_probe_k[STEPS_FWD - 1 - n].
         Injection mode is REPLACE (Fink hard source), not superpose.
      4. Record signed Ez(t) at V1 (the destination) and V_random (control).

QUANTITATIVE CRITERION (pre-registered, no tuning)
    focus_score = max(|Ez_at_V1|) / max(|Ez_at_V_random|)
        > 3    -> CONFIRMED FINK MIRROR (completion-latch real in this shape)
        1.5..3 -> WEAK SIGNAL
        < 1.5  -> FALSIFIED (no completion-latch via this mechanism in shape)

COST
    5 shapes x 2 passes x 5000 steps x 128^3 ~ 6 hours wall on 8 workers.
    Each pass on one shape ~ 35 min single-threaded (matches JJ-cycle profile).

OUTPUTS  (per shape -> results_test_jj_cl_1_fink_mirror/<shape>/)
    pass_a_recorded_probes.npy   (K, STEPS_FWD)  signed Ez traces
    pass_b_v1_trace.npy          (STEPS_REV,)    signed Ez at V1 (destination)
    pass_b_v_random_trace.npy    (STEPS_REV,)    signed Ez at control point
    meta.json                    parameters
    result.json                  focus_score, peak times, verdict
    + top-level results_test_jj_cl_1_fink_mirror/summary.json

FALSIFIER
    All shapes return focus_score < 1.5 -> completion-latch is NOT achievable
    in GWC's substrate via Fink time-reversal in single cavities at this NX/dx
    and probe density. This is a publishable negative result and bounds the
    architectural claim.

ENGINE GAP
    The standard JJ injection pattern is +=Ez at a small set of vertex cells
    (soft source, vertex-only). Fink protocol requires arbitrary-cell SIGNED
    REPLACE-mode injection at K boundary positions per timestep, where K may
    include non-vertex inner-edge cells. We implement this by writing
    sim.Ez[ix, iy, iz] = value AFTER each sim.step() call (so the override
    persists into the next H curl-E computation). The probe cells themselves
    must be inside the inner cavity volume (not in the PEC wall mask) for the
    overrides to propagate. Probe placement is done via _pick_boundary_probes
    which samples inner-volume cells closest to the cavity wall.
    -> If a future engine version exposes per-step source hooks at arbitrary
       Yee-component locations (e.g. sim.set_hard_source(idx, value)), this
       script can switch to that API at the marked TODO without changing the
       test logic.

METHODOLOGY CONSTRAINTS  (encoded; do not relax post-hoc)
    1. Phase-preserving probes ONLY (sim.field_component_at, component='z').
       NEVER field_magnitude_at -- time-reversal needs SIGNED values.
       (Engine gap #2 resolved 2026-05-14 in tpu_resim_engine_v2.py.)
    2. Hard-source REPLACE injection at probe cells in pass B.
    3. Pre-registered THRESHOLDS at top of file. No tuning after data lands.
    4. Honest negatives: FALSIFIED verdict written verbatim, no auto-retry.
    5. Probes saved as float32; inputs/outputs deterministic per shape.
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tpu_resim_engine import C_LIGHT
from tpu_resim_engine_v2 import EMFDTD3DMaterial

# Reuse JJ test geometry helpers (shape catalog, cavity build, vertex sampling)
from test_jj_fibonacci_stack import (
    get_shape as _jj_get_shape,
    get_vertex_positions,
    build_near_field_pair,  # not used directly; kept for parity import
    NX, DX, R_CELLS, SAMPLE_EVERY,
    _compute_face_planes,
    _cavity_masks,
)

# Local C60 vertex generator (the JJ get_shape catalog does not include C60).
from test_b1_k2_extended import get_C60_truncated_icos


# ============================================================================
# PRE-REGISTERED THRESHOLDS (do not tune post-hoc)
# ============================================================================
THRESHOLDS = {
    "focus_score_strong": 3.0,    # > this  -> CONFIRMED FINK MIRROR
    "focus_score_weak":   1.5,    # in [weak, strong] -> WEAK SIGNAL
                                  # < weak  -> FALSIFIED
    "noise_floor_v_random_quantile": 0.95,  # quantile used to characterize
                                            # baseline noise at control point
}


# ============================================================================
# Sweep configuration
# ============================================================================
VALIDATED_SHAPES = [
    "octahedron",
    "icosahedron",
    "C60",
    "bicone",
    "prism_7fold",
]

STEPS_FWD = 5000
STEPS_REV = 5000           # equal per spec
N_BOUNDARY_WALL_PROBES = 8 # K_walls; total K = K_walls + (n_vert - 1)
WALL_CELLS = 2             # outer wall thickness for single-cavity build
VERT_FRAC = 0.85           # vertex sampling fraction (matches JJ tests)
DRIVE_AMP = 1.0            # impulse amplitude at V1 in pass A
IMPULSE_T_WIDTH_STEPS = 8  # narrow Gaussian impulse (in steps), broadband

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results_test_jj_cl_1_fink_mirror")
os.makedirs(OUT_DIR, exist_ok=True)


# ============================================================================
# IO helpers (atomic writes)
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
# Shape access — extends JJ catalog with C60 fallback.
# ============================================================================
def get_shape_extended(name):
    """Return (verts, faces) for the test sweep, including C60.

    The JJ test_jj_fibonacci_stack.get_shape catalog does not include the
    truncated icosahedron (C60). We define it locally via test_b1_k2_extended.
    All other shapes route through the JJ helper for consistency.
    """
    if name == "C60":
        try:
            from scipy.spatial import ConvexHull
        except ImportError as exc:
            raise RuntimeError("scipy.spatial.ConvexHull required for C60") from exc
        verts = get_C60_truncated_icos()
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
    if name == "icosahedron":
        # JJ catalog does not include icosahedron either; fall through to v2's
        # engine helper via the engine API.
        from tpu_resim_engine import get_icosahedron_faces
        return get_icosahedron_faces()
    return _jj_get_shape(name)


# ============================================================================
# Cavity build — single-cavity centered in the grid.
# ============================================================================
def build_single_cavity(sim, verts, faces, center, R_cells, wall_cells=WALL_CELLS):
    """Build a single sealed polyhedral cavity inside `sim`.

    Mirrors the per-cavity build in build_near_field_pair but for ONE cavity.
    Returns (inner_mask, walls_mask).
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn, fdi, fdo = _compute_face_planes(verts, faces, R_cells, wall_cells)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)
    inner, outer = _cavity_masks(coords, center, fn, fdi, fdo)
    walls = outer & ~inner
    sim.set_conductor(walls)
    return inner, walls


# ============================================================================
# Boundary-probe placement.
#
# ENGINE GAP: standard JJ probes sit at vertex positions (frac=0.85 inside
# vertex normal). Fink protocol calls for K evenly-spaced WALL points that
# act as the time-reversal mirror surface. We approximate "wall point" by
# selecting inner-volume cells whose distance to the cavity wall is minimal,
# spaced approximately uniformly over the cavity boundary by binning their
# unit-vector-from-center directions on a fixed angular grid.
# ============================================================================
def _pick_boundary_probes(inner_mask, center, n_probes):
    """Pick `n_probes` inner-volume cells close to the wall, angularly spread.

    Strategy:
      - Collect every cell that is inner AND has at least one non-inner
        6-neighbour (i.e. the wall-adjacent shell of the inner volume).
      - For each such cell compute its direction unit-vector from center.
      - Bucket directions by Fibonacci-sphere bins (n_probes targets); keep
        one cell per bin closest to that bin's direction.

    Falls back gracefully if the inner volume has fewer adjacent-shell cells
    than n_probes.
    """
    Nx, Ny, Nz = inner_mask.shape
    cx, cy, cz = center

    # Inner-shell adjacent to wall: inner cells with any non-inner 6-neighbour.
    pad = np.pad(inner_mask, 1, mode="constant", constant_values=False)
    has_wall_neighbour = (
        (~pad[2:, 1:-1, 1:-1]) | (~pad[:-2, 1:-1, 1:-1]) |
        (~pad[1:-1, 2:, 1:-1]) | (~pad[1:-1, :-2, 1:-1]) |
        (~pad[1:-1, 1:-1, 2:]) | (~pad[1:-1, 1:-1, :-2])
    )
    shell = inner_mask & has_wall_neighbour
    idxs = np.argwhere(shell)
    if len(idxs) == 0:
        return []

    rels = idxs - np.array([cx, cy, cz])
    norms = np.linalg.norm(rels, axis=1) + 1e-9
    dirs = rels / norms[:, None]

    # Fibonacci-sphere target directions
    target_dirs = []
    phi = (1 + math.sqrt(5)) / 2
    for k in range(n_probes):
        z = 1.0 - 2.0 * (k + 0.5) / n_probes
        r = math.sqrt(max(0.0, 1.0 - z * z))
        theta = 2.0 * math.pi * k / phi
        target_dirs.append((r * math.cos(theta), r * math.sin(theta), z))
    target_dirs = np.array(target_dirs)

    # For each target direction pick the shell cell with maximum cosine sim.
    chosen = []
    used = set()
    cos_mat = dirs @ target_dirs.T  # (n_shell, n_probes)
    for k in range(n_probes):
        order = np.argsort(-cos_mat[:, k])
        for cand in order:
            ci = int(cand)
            if ci in used:
                continue
            used.add(ci)
            ix, iy, iz = int(idxs[ci, 0]), int(idxs[ci, 1]), int(idxs[ci, 2])
            chosen.append((ix, iy, iz))
            break
    return chosen


def _pick_random_control_in_cavity(inner_mask, center, exclude_positions,
                                   min_sep_cells=4, rng=None):
    """Pick a random inner-volume cell well-separated from V1 and probes."""
    if rng is None:
        rng = np.random.default_rng(seed=20260514)
    idxs = np.argwhere(inner_mask)
    if len(idxs) == 0:
        return None
    excl = np.array(exclude_positions, dtype=float) if exclude_positions else \
        np.zeros((0, 3))
    for _ in range(2000):
        pick = idxs[rng.integers(0, len(idxs))]
        if excl.shape[0] == 0:
            return tuple(int(x) for x in pick)
        d = np.min(np.linalg.norm(excl - pick[None, :], axis=1))
        if d >= min_sep_cells:
            return tuple(int(x) for x in pick)
    # Fallback: just take the first valid one.
    return tuple(int(x) for x in idxs[0])


# ============================================================================
# Drive: narrow Gaussian impulse at one source vertex.
# ============================================================================
def _impulse_amp(step_idx, center_step, t_width_steps, amp=DRIVE_AMP):
    """Narrow Gaussian impulse in step-time. Broadband by construction."""
    dx = (step_idx - center_step) / max(1.0, t_width_steps)
    return amp * math.exp(-0.5 * dx * dx)


# ============================================================================
# Pass A — forward run (record probes).
# ============================================================================
def _run_pass_a(shape, out_dir, verbose=True):
    print(f"[{shape}] Pass A — forward run (record), STEPS_FWD={STEPS_FWD}")
    verts, faces = get_shape_extended(shape)
    sim = EMFDTD3DMaterial(NX, NX, NX, DX)
    center = (NX // 2, NX // 2, NX // 2)
    inner, walls = build_single_cavity(sim, verts, faces, center, R_CELLS,
                                       WALL_CELLS)

    # NB: test_jj_fibonacci_stack.get_vertex_positions returns a LIST of
    # (ix,iy,iz) tuples (the engine-module same-named helper returns a dict —
    # we use the list form here for parity with the JJ tests).
    vert_pos = get_vertex_positions(verts, center, R_CELLS, frac=VERT_FRAC)
    if len(vert_pos) < 2:
        raise RuntimeError(f"shape {shape} has <2 vertices; cannot run")

    # Source vertex V1 = first vertex; remaining vertices are part of K.
    V1 = vert_pos[0]
    other_vert_probes = vert_pos[1:]

    wall_probes = _pick_boundary_probes(inner, center, N_BOUNDARY_WALL_PROBES)
    probe_positions = wall_probes + other_vert_probes
    K = len(probe_positions)
    if K == 0:
        raise RuntimeError(f"shape {shape}: no boundary probes available")

    print(f"[{shape}] V1={V1}, K={K} probes "
          f"({len(wall_probes)} wall + {len(other_vert_probes)} vertex)")

    recorded = np.zeros((K, STEPS_FWD), dtype=np.float32)
    impulse_center_step = max(2, IMPULSE_T_WIDTH_STEPS * 3)

    t0 = time.time()
    for n in range(STEPS_FWD):
        sig = _impulse_amp(n, impulse_center_step, IMPULSE_T_WIDTH_STEPS)
        if abs(sig) > 1e-12:
            ix, iy, iz = V1
            if 0 <= ix < NX and 0 <= iy < NX and 0 <= iz < NX:
                # Soft source for the impulse drive (matches JJ injection
                # convention; the impulse is finite-duration so soft vs hard
                # is irrelevant after step ~3*t_width).
                sim.Ez[ix, iy, iz] += sig
        sim.step()
        # Record signed Ez at every probe (phase-preserving).
        for k, (ix, iy, iz) in enumerate(probe_positions):
            recorded[k, n] = sim.field_component_at(ix, iy, iz, component='z')
        if verbose and (n % max(1, STEPS_FWD // 10) == 0 or n == STEPS_FWD - 1):
            print(f"  [{shape}] pass A step {n+1}/{STEPS_FWD} "
                  f"({time.time()-t0:.0f}s)", flush=True)

    elapsed_a = time.time() - t0
    print(f"[{shape}] Pass A done in {elapsed_a:.0f}s")

    _atomic_save_npy(os.path.join(out_dir, "pass_a_recorded_probes.npy"),
                     recorded)

    rng = np.random.default_rng(seed=hash(shape) & 0xFFFFFFFF)
    V_random = _pick_random_control_in_cavity(
        inner, center,
        exclude_positions=[V1] + probe_positions,
        min_sep_cells=max(3, R_CELLS // 4),
        rng=rng,
    )
    if V_random is None:
        # Last-ditch fallback: cavity center
        V_random = center

    geom_meta = {
        "shape": shape,
        "nx": NX, "dx": DX, "r_cells": R_CELLS, "wall_cells": WALL_CELLS,
        "vert_frac": VERT_FRAC,
        "n_vert_total": len(vert_pos),
        "n_wall_probes": len(wall_probes),
        "K_total_probes": K,
        "V1": list(V1),
        "V_random": list(V_random),
        "probe_positions": [list(p) for p in probe_positions],
        "steps_fwd": STEPS_FWD,
        "impulse_t_width_steps": IMPULSE_T_WIDTH_STEPS,
        "impulse_center_step": impulse_center_step,
        "drive_amp": DRIVE_AMP,
        "dt": float(sim.dt),
        "elapsed_pass_a_s": elapsed_a,
        "engine": "tpu_resim_engine_v2 (EMFDTD3DMaterial)",
        "test": "JJ-CL-1 Fink time-reversal mirror",
        "thresholds": THRESHOLDS,
    }
    return recorded, V1, V_random, probe_positions, geom_meta


# ============================================================================
# Pass B — time-reversed playback (test).
# ============================================================================
def _run_pass_b(shape, out_dir, recorded, V1, V_random, probe_positions,
                verbose=True):
    print(f"[{shape}] Pass B — time-reversed playback, STEPS_REV={STEPS_REV}")
    verts, faces = get_shape_extended(shape)
    # FRESH simulator state — all fields zero, walls re-applied.
    sim = EMFDTD3DMaterial(NX, NX, NX, DX)
    center = (NX // 2, NX // 2, NX // 2)
    build_single_cavity(sim, verts, faces, center, R_CELLS, WALL_CELLS)

    K = len(probe_positions)
    assert recorded.shape == (K, STEPS_FWD)

    v1_trace = np.zeros(STEPS_REV, dtype=np.float32)
    vr_trace = np.zeros(STEPS_REV, dtype=np.float32)

    t0 = time.time()
    for n in range(STEPS_REV):
        sim.step()
        # Hard-source REPLACE injection at every probe cell with the
        # time-reversed value. Override AFTER step() so the value persists
        # into the next H curl-E computation.
        # TODO: when an arbitrary-cell hard-source API lands in the engine
        # (e.g. sim.set_hard_source(idx, value, component='z')), switch this
        # block to use it. Current implementation: direct Ez override.
        rev_idx = STEPS_FWD - 1 - n
        if 0 <= rev_idx < STEPS_FWD:
            for k, (ix, iy, iz) in enumerate(probe_positions):
                if 0 <= ix < NX and 0 <= iy < NX and 0 <= iz < NX:
                    sim.Ez[ix, iy, iz] = float(recorded[k, rev_idx])
        # Probes (signed, phase-preserving) AFTER injection — captures the
        # focusing field at V1 / control as it evolves.
        ix, iy, iz = V1
        v1_trace[n] = sim.field_component_at(ix, iy, iz, component='z')
        ix, iy, iz = V_random
        vr_trace[n] = sim.field_component_at(ix, iy, iz, component='z')
        if verbose and (n % max(1, STEPS_REV // 10) == 0 or n == STEPS_REV - 1):
            print(f"  [{shape}] pass B step {n+1}/{STEPS_REV} "
                  f"({time.time()-t0:.0f}s)", flush=True)

    elapsed_b = time.time() - t0
    print(f"[{shape}] Pass B done in {elapsed_b:.0f}s")

    _atomic_save_npy(os.path.join(out_dir, "pass_b_v1_trace.npy"), v1_trace)
    _atomic_save_npy(os.path.join(out_dir, "pass_b_v_random_trace.npy"),
                     vr_trace)
    return v1_trace, vr_trace, elapsed_b


# ============================================================================
# Scoring — pre-registered, no tuning.
# ============================================================================
def _score(v1_trace, vr_trace):
    """Compute focus_score per the pre-registered criterion.

    Returns dict with peak-time info too (handy for sanity checking that the
    V1 peak lands near step ~ STEPS_FWD - epsilon).
    """
    abs_v1 = np.abs(v1_trace)
    abs_vr = np.abs(vr_trace)
    peak_v1 = float(np.max(abs_v1))
    peak_vr = float(np.max(abs_vr))
    # Robust noise floor at control point: high-quantile of |Ez|.
    q = THRESHOLDS["noise_floor_v_random_quantile"]
    vr_noise_floor = float(np.quantile(abs_vr, q))
    if peak_vr <= 0.0:
        # Degenerate: control point saw nothing. Score against noise floor
        # instead. If both are zero, score is 0.
        denom = max(vr_noise_floor, 1e-30)
    else:
        denom = peak_vr
    focus_score = peak_v1 / denom if denom > 0 else 0.0
    if focus_score > THRESHOLDS["focus_score_strong"]:
        verdict = "CONFIRMED"
    elif focus_score >= THRESHOLDS["focus_score_weak"]:
        verdict = "WEAK"
    else:
        verdict = "FALSIFIED"
    return {
        "focus_score": focus_score,
        "peak_v1": peak_v1,
        "peak_vr": peak_vr,
        "vr_noise_floor_q95": vr_noise_floor,
        "peak_step_v1": int(np.argmax(abs_v1)),
        "peak_step_vr": int(np.argmax(abs_vr)),
        "verdict": verdict,
    }


# ============================================================================
# Per-shape orchestration.
# ============================================================================
def run_shape(shape, force=False, verbose=True):
    """Run pass A + pass B for a single shape and persist outputs."""
    out_dir = os.path.join(OUT_DIR, shape)
    os.makedirs(out_dir, exist_ok=True)

    result_path = os.path.join(out_dir, "result.json")
    if os.path.exists(result_path) and not force:
        print(f"[{shape}] result.json exists, skipping (use --force to redo)")
        with open(result_path) as f:
            return json.load(f)

    print("=" * 72)
    print(f"TEST JJ-CL-1 Fink mirror — shape={shape}")
    print("=" * 72)

    t_start = time.time()
    recorded, V1, V_random, probe_positions, geom_meta = _run_pass_a(
        shape, out_dir, verbose=verbose)
    v1_trace, vr_trace, elapsed_b = _run_pass_b(
        shape, out_dir, recorded, V1, V_random, probe_positions,
        verbose=verbose)

    score = _score(v1_trace, vr_trace)
    elapsed_total = time.time() - t_start

    geom_meta["elapsed_pass_b_s"] = elapsed_b
    geom_meta["elapsed_total_s"] = elapsed_total
    geom_meta["run_timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%S")

    _atomic_save_json(os.path.join(out_dir, "meta.json"), geom_meta)

    result = {
        "shape": shape,
        "focus_score": score["focus_score"],
        "verdict": score["verdict"],
        "peak_v1": score["peak_v1"],
        "peak_vr": score["peak_vr"],
        "peak_step_v1": score["peak_step_v1"],
        "peak_step_vr": score["peak_step_vr"],
        "vr_noise_floor_q95": score["vr_noise_floor_q95"],
        "expected_focus_step": STEPS_FWD - 1,  # Fink prediction
        "thresholds": THRESHOLDS,
        "elapsed_total_s": elapsed_total,
    }
    _atomic_save_json(result_path, result)

    print(f"[{shape}] focus_score={score['focus_score']:.3f}  "
          f"verdict={score['verdict']}  "
          f"peak_step_v1={score['peak_step_v1']}  "
          f"(expected near {STEPS_FWD-1})")
    return result


# ============================================================================
# Top-level summary.
# ============================================================================
def write_summary():
    summary = {"thresholds": THRESHOLDS, "shapes": {}}
    for shape in VALIDATED_SHAPES:
        rp = os.path.join(OUT_DIR, shape, "result.json")
        if os.path.exists(rp):
            with open(rp) as f:
                summary["shapes"][shape] = json.load(f)
        else:
            summary["shapes"][shape] = {"verdict": "PENDING"}
    # Aggregate verdict
    verdicts = [v.get("verdict", "PENDING")
                for v in summary["shapes"].values()]
    if any(v == "CONFIRMED" for v in verdicts):
        agg = "CONFIRMED_AT_LEAST_ONE_SHAPE"
    elif any(v == "WEAK" for v in verdicts):
        agg = "WEAK_AT_LEAST_ONE_SHAPE"
    elif all(v == "FALSIFIED" for v in verdicts):
        agg = "FALSIFIED_ALL_SHAPES"
    else:
        agg = "INCOMPLETE"
    summary["aggregate_verdict"] = agg
    summary["timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    _atomic_save_json(os.path.join(OUT_DIR, "summary.json"), summary)
    print(f"[summary] aggregate_verdict={agg}")
    return summary


# ============================================================================
# CLI
# ============================================================================
def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument(
        "--shape", default=None,
        help=f"run only this shape (default: all of {VALIDATED_SHAPES})",
    )
    ap.add_argument(
        "--force", action="store_true",
        help="re-run even if result.json already exists",
    )
    ap.add_argument(
        "--quiet", action="store_true",
        help="suppress per-step progress prints",
    )
    args = ap.parse_args()

    shapes = [args.shape] if args.shape else VALIDATED_SHAPES
    for shape in shapes:
        if shape not in VALIDATED_SHAPES:
            print(f"WARNING: {shape} not in VALIDATED_SHAPES; running anyway")
        try:
            run_shape(shape, force=args.force, verbose=not args.quiet)
        except Exception as exc:
            # Persist the failure verbatim — do NOT auto-retry.
            err_path = os.path.join(OUT_DIR, shape, "error.json")
            os.makedirs(os.path.dirname(err_path), exist_ok=True)
            _atomic_save_json(err_path, {
                "shape": shape,
                "error": repr(exc),
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            })
            print(f"[{shape}] ERROR: {exc}")

    write_summary()


if __name__ == "__main__":
    main()
