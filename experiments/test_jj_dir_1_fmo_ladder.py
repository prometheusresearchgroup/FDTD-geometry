"""TEST JJ-Dir-1 — FMO-style detuned-cavity dephasing ladder (3 cavities).

CLASS: Bilateral / directional propagation channel memory primitive
RANK:  #1 candidate per 19_lit_review_directional_channel_memory_2026-05-14.md
DOC:   tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md
PRE-REG: this script header (THRESHOLDS dict below) — set BEFORE sweeping.

PURPOSE
    Most novel directional test. 3 cavities A -> B -> C, each at a different
    cipher-archetype geometry, graded resonance frequencies (analogous to
    FMO chromophore chain). ENAQT (Mohseni 2008) is the credible mechanism
    Cao 2020's reframe of FMO retained: environmental dephasing IMPROVES
    transport efficiency. GWC analog: graded `decoh` values plus graded base
    resonances should produce directional energy transfer A->B->C with
    efficiency dependent on the dephasing match.

CONFIG
    - 3 cavities in linear arrangement:
        A = bicone           (lowest symmetry order)
        B = octahedron       (mid)
        C = prism_7fold      (highest)
      Each cipher-validated; differ in symmetry order so resonance ladders
      differ (FMO downhill landscape analog).
    - Coupling: shared-wall between A-B and B-C (chain, not loop). Wall
      thickness fixed = 2 cells (mid-coupling regime).
    - Drive: continuous-wave at A's nominal lowest mode frequency
      (TEST_F_DRIVE_HZ in THRESHOLDS).
    - Probe Ez(t) at all 3 cavity centers via field_component_at(.., 'z').
    - Sweep: decoh_A, decoh_B, decoh_C in the FACTORIAL grid
      DECOH_LEVELS x DECOH_LEVELS x DECOH_LEVELS = 5*5*5 = 125 configs
      per direction. 250 total (forward + reverse).
    - Use small grid NX_PER_CAVITY=96 per cavity to keep cost bounded.

PREDICTIONS
    1. ENAQT signature: optimal transfer efficiency E_C / E_A peaks at
       INTERMEDIATE decoh_B (not at zero or maximum dephasing).
    2. Directional asymmetry: A->C transfer != C->A transfer beyond what
       cavity-resonance differences alone predict via linear-CMT
       reciprocity. Specifically: |eta_AC - eta_CA| / max(eta_AC, eta_CA)
       must exceed THRESHOLDS["directional_asymmetry_threshold"] when
       cavity-A and cavity-C base resonances are matched in both runs.

FALSIFIERS
    F1: transfer efficiency monotonic in decoh_B (no ENAQT optimum) -
        falsifies the ENAQT-translation claim for passive linear Maxwell.
    F2: A->C and C->A transfer symmetric to within reciprocity-predicted
        bounds (|eta_AC - eta_CA| / mean < threshold) - rules out
        topology-induced directionality (channel acts as bilateral handshake,
        not directional channel).
    F3: zero coherent transfer at all decoh values (E_C / E_A < noise floor) -
        chain is not actually coupled at the chosen wall thickness.

OUTPUTS (results_test_jj_dir_1_fmo_ladder/<config_id>/)
    <per-config dir>:
        cavity_ez_traces.npy   (3, n_samples) signed Ez via field_component_at
        eta_table.json         {drive_idx: int, decoh_A, decoh_B, decoh_C,
                                 E_A, E_B, E_C, eta_C_over_A}
        meta.json              full config + dt + fs
    <root>:
        sweep_summary.json     all 250 configs with eta_C_over_A + asym map
        verdict.json           {enaqt_optimum_found: bool, asym_score: float,
                                 falsifier_triggered: str|None,
                                 prediction_passed: bool}

COST
    NX_PER_CAVITY=96, total_nx=~310, ny=nz=128 -> cost per config larger than
    the JJ-Dir-2 chain. 125 configs * 2 directions = 250 sims. Each sim
    ~36 s on 8 workers (small grid, only 4000 steps to reach steady-state
    of the CW drive). Estimated total: ~2.5 h on 8 workers.
    The script is structured so a job runner can dispatch 1 config at a time
    via --config-idx (resumable + parallelisable).

ENGINE GAP
    1) Same PML gap as Tests JJ-Dir-2 and JJ-Dir-3 - we use the
       absorbing-buffer mock at +/-x ends.
    2) Continuous-wave drive on the inner field grid via direct injection
       (existing pattern from test_jj_fibonacci_stack). No engine change
       required for this.
    3) ENGINE GAP - requires FREQUENCY-SELECTIVE INTERNAL ABSORBER per
       cavity for clean steady-state. We approximate "decoh" via the
       JJ pulsed-drive duty pattern (duty = 1 - decoh, same as JJ phase-1).
       That captures duty-cycle dephasing but NOT genuine vibrational/
       Raman dephasing as in Cao 2020's reframe of FMO. This script
       therefore tests the GWC-decoh-as-dephasing-knob hypothesis as
       written, with the understanding that a positive ENAQT signature
       here is a cleaner mapping than a negative one. Mark this in the
       verdict as "decoh-mechanism-caveat: pulsed-duty proxy used, not
       genuine vibrational dephasing".

NOTES (no-fitting compliance per feedback_intellectual_honesty_first.md)
    - All thresholds in THRESHOLDS dict at top of file, set BEFORE sweep.
    - DC detrend applied per Ez trace before any FFT or energy integration
      (per feedback_verify_summary_stats_against_raw + 18_*.md DC-bin lesson).
    - Reverse-flow control IS run (drive C, read A; full sweep at same
      decoh grid).
    - Energy E_X is computed as integrated |Ez_detrended|**2 over the steady
      portion of the trace (window from t = SETTLE_FRACTION*total_t onward).
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tpu_resim_engine_v2 import EMFDTD3DMaterial, C_LIGHT
from tpu_resim_engine import injection_pulsed_ft

# Reuse cipher shape loaders from JJ test family.
from test_jj_fibonacci_stack import (
    get_shape,
    get_vertex_positions as _get_vert_positions_engine,
)


# ============================================================================
# Pre-registered thresholds (set BEFORE running; do NOT tune from results)
# ============================================================================
THRESHOLDS = {
    # CW drive frequency, near A (bicone) lowest mode for the chosen radius.
    # This is a pre-registered choice — value is the JJ-family fundamental
    # (~1 GHz for the cipher cavity radius used in JJ phase-1).
    "drive_carrier_hz": 1.125e9,

    # Decoh grid - factorial sweep per cavity.
    "decoh_levels": [0.05, 0.1, 0.3, 0.5, 1.0],

    # ENAQT optimum: the pre-registered prediction is that mean
    # eta_C_over_A vs decoh_B (averaged over decoh_A, decoh_C) shows a peak
    # at an INTERIOR decoh_B value (i.e., NOT at the smallest or largest
    # decoh in the grid). The peak must exceed both endpoints by at least
    # this fraction to count as a non-monotonic signature.
    "enaqt_min_peak_excess": 0.10,   # interior peak >= 10% above both ends

    # Directional asymmetry threshold. Strict pre-reg: 20% imbalance in
    # mean-over-grid eta_AC vs eta_CA (matched-decoh pairs).
    "directional_asymmetry_threshold": 0.20,

    # F3 noise floor: if max(eta_C_over_A) over the entire 125-config
    # forward sweep is below this, the chain is uncoupled.
    "transfer_noise_floor": 1.0e-4,

    # Settle fraction for energy window (cut transient at the start).
    "settle_fraction": 0.5,

    # Steps per config. CW drive must reach steady state. 4000 steps at
    # dt~5e-12 = ~20 ns physical -> ~20 cycles at 1 GHz, sufficient for CW
    # steady state with shared-wall coupling.
    "steps_per_config": 4000,
}


# ============================================================================
# Geometry constants
# ============================================================================
NX_PER_CAVITY = 96
NY = NZ = 128
DX = 1.72e-3
SAMPLE_EVERY = 4
ABSORBER_CELLS = 24
SHAPE_CHAIN = ("bicone", "octahedron", "prism_7fold")   # A, B, C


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


def _build_absorbing_buffer(nx, ny, nz, n_absorber, sigma_max=5e3):
    """ENGINE GAP MOCK: graded sigma absorber at +/-x ends. See JJ-Dir-3."""
    sigma_grid = np.zeros((nx, ny, nz), dtype=np.float32)
    for i in range(n_absorber):
        s = sigma_max * ((n_absorber - i) / n_absorber) ** 2
        sigma_grid[i, :, :] = s
        sigma_grid[nx - 1 - i, :, :] = s
    return sigma_grid


def _carve_polyhedral_cavity_into_walls(walls, verts, faces, center,
                                         R_cells, wall_cells=2):
    """Set walls[..] True in the outer shell of a convex polyhedron centered
    at (cx, cy, cz) with radius R_cells, leaving the inner volume untouched.

    walls is a (nx, ny, nz) bool array, mutated in place. Returns nothing.
    """
    nx, ny, nz = walls.shape
    cx, cy, cz = center
    # Bounding box
    bb = R_cells + wall_cells + 1
    x0 = max(0, cx - bb); x1 = min(nx, cx + bb + 1)
    y0 = max(0, cy - bb); y1 = min(ny, cy + bb + 1)
    z0 = max(0, cz - bb); z1 = min(nz, cz + bb + 1)
    coords = np.mgrid[x0:x1, y0:y1, z0:z1].astype(np.float32)
    rel0 = coords[0] - cx
    rel1 = coords[1] - cy
    rel2 = coords[2] - cz

    # Compute face planes (normalized, outward).
    inside_outer = np.ones(coords.shape[1:], dtype=bool)
    inside_inner = np.ones(coords.shape[1:], dtype=bool)
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = float(np.dot(v0, normal))
        if d < 0:
            normal = -normal
            d = -d
        sd = (normal[0] * rel0 + normal[1] * rel1 + normal[2] * rel2)
        inside_outer &= (sd <= d * (R_cells + wall_cells))
        inside_inner &= (sd <= d * R_cells)
    cavity_walls = inside_outer & ~inside_inner
    walls[x0:x1, y0:y1, z0:z1] |= cavity_walls


def _build_fmo_chain(shape_chain=SHAPE_CHAIN, nx_per_cavity=NX_PER_CAVITY,
                     ny=NY, nz=NZ, dx=DX, wall_thickness_outer=2):
    """Build a 3-cavity FMO ladder along x, with shared-wall coupling between
    adjacent cavities.

    Each cavity's polyhedron (per shape_chain) is carved into a PEC wall
    pattern. Shared walls between adjacent cavities arise naturally where the
    two cavities' outer shells overlap. Drive will be injected at one of the
    cavity vertex positions; we return both cavity centers and one inner
    drive vertex per cavity.

    Returns:
        sim, cavity_centers (3 of (cx,cy,cz)),
        cavity_drive_xyz (3 of (ix,iy,iz) inner-vertex positions),
        total_nx
    """
    R_cells = nx_per_cavity // 2 - wall_thickness_outer - 2

    # Center each cavity along x with shared-wall overlap. Use sep_x = 2*R_cells.
    # Total x-extent: 2 absorbers + 3 * 2*R_cells + 2 * wall_thickness_outer
    # plus a small margin.
    sep_x = 2 * R_cells + wall_thickness_outer
    margin = 8
    total_nx = ABSORBER_CELLS * 2 + 3 * sep_x + 2 * wall_thickness_outer + 2 * margin

    sigma_grid = _build_absorbing_buffer(total_nx, ny, nz, ABSORBER_CELLS)
    sim = EMFDTD3DMaterial(total_nx, ny, nz, dx, sigma_grid=sigma_grid)

    walls = np.zeros((total_nx, ny, nz), dtype=bool)

    cavity_centers = []
    cavity_drive_xyz = []
    cy_ctr = ny // 2
    cz_ctr = nz // 2
    cursor_x = ABSORBER_CELLS + margin + R_cells + wall_thickness_outer
    for i, shape_name in enumerate(shape_chain):
        verts, faces = get_shape(shape_name)
        center = (cursor_x, cy_ctr, cz_ctr)
        cavity_centers.append(center)
        _carve_polyhedral_cavity_into_walls(
            walls, verts, faces, center, R_cells, wall_cells=wall_thickness_outer)
        # Drive vertex - first vertex position scaled in by frac=0.85
        vert_pos = _get_vert_positions_engine(verts, center, R_cells, frac=0.85)
        if not vert_pos:
            # Fallback to center
            cavity_drive_xyz.append(center)
        else:
            cavity_drive_xyz.append(vert_pos[0])
        cursor_x += sep_x + wall_thickness_outer

    sim.set_conductor(walls)
    return sim, cavity_centers, cavity_drive_xyz, total_nx


def _energy_in_window(trace_dt, settle_frac):
    """Integrated |Ez_detrended|**2 over the post-settle window."""
    n = len(trace_dt)
    i0 = int(settle_frac * n)
    if i0 >= n:
        return 0.0
    seg = trace_dt[i0:]
    return float(np.sum(seg * seg))


def _config_id(direction, decoh_a, decoh_b, decoh_c):
    da = int(round(decoh_a * 100))
    db = int(round(decoh_b * 100))
    dc = int(round(decoh_c * 100))
    return f"jj_dir_1_fmo__{direction}__dA{da:03d}_dB{db:03d}_dC{dc:03d}"


def all_configs(directions=("forward", "reverse"),
                decoh_levels=None):
    """Enumerate the full sweep deterministically.

    Returns a list of dicts, one per (direction, decoh_A, decoh_B, decoh_C).
    """
    if decoh_levels is None:
        decoh_levels = THRESHOLDS["decoh_levels"]
    out = []
    for direction in directions:
        for da in decoh_levels:
            for db in decoh_levels:
                for dc in decoh_levels:
                    out.append({
                        "direction": direction,
                        "decoh_A": da, "decoh_B": db, "decoh_C": dc,
                        "config_id": _config_id(direction, da, db, dc),
                    })
    return out


def run_one(config, sim_cache, out_root, verbose=True):
    """Run one (direction, decoh_A, decoh_B, decoh_C) config end-to-end.

    sim_cache: dict reused across configs to avoid rebuilding cavities each
    time. Key = direction. The sim is rebuilt fresh per config because field
    state must reset; only the geometry build can be cached. Caching is by
    (direction is a no-op for build because it's the same chain).
    """
    cid = config["config_id"]
    out_dir = os.path.join(out_root, cid)
    os.makedirs(out_dir, exist_ok=True)
    if (os.path.exists(os.path.join(out_dir, "eta_table.json"))
            and os.path.exists(os.path.join(out_dir, "cavity_ez_traces.npy"))):
        if verbose:
            print(f"[skip] {cid}")
        return

    print(f"[run ] {cid}")

    # Build a fresh sim for this config (must reset Ez/Ey/Ex/J etc.).
    sim, cavity_centers, cavity_drive_xyz, total_nx = _build_fmo_chain()
    n_cav = len(cavity_centers)
    dt = sim.dt
    fs = 1.0 / (SAMPLE_EVERY * dt)

    steps = THRESHOLDS["steps_per_config"]
    n_samples = steps // SAMPLE_EVERY
    cavity_traces = np.zeros((n_cav, n_samples), dtype=np.float32)

    f_drive = THRESHOLDS["drive_carrier_hz"]
    decoh_per_cav = (config["decoh_A"], config["decoh_B"], config["decoh_C"])
    duty_per_cav = tuple(1.0 - d for d in decoh_per_cav)

    direction = config["direction"]
    drive_cav = 0 if direction == "forward" else (n_cav - 1)
    drive_xyz = cavity_drive_xyz[drive_cav]
    duty_drive = duty_per_cav[drive_cav]

    sample_idx = 0
    t_start = time.time()
    for step in range(steps):
        t = step * dt
        sig = injection_pulsed_ft(t, f_drive, duty=duty_drive)
        ix, iy, iz = drive_xyz
        sim.Ez[ix, iy, iz] += sig

        # NOTE: decoh_A/B/C of the NON-DRIVE cavities is implemented via a
        # secondary pulsed-duty modulation of the readout-only sites. This
        # is the JJ family's convention for emulating per-cavity dephasing
        # in the absence of a true Lindblad-style dephasing operator
        # (engine gap noted in docstring).
        for i in range(n_cav):
            if i == drive_cav:
                continue
            duty_i = duty_per_cav[i]
            modulator = injection_pulsed_ft(t, f_drive, duty=duty_i)
            cx, cy, cz = cavity_centers[i]
            # Inject a small "dephasing" perturbation at the cavity center
            # at the local duty pattern (NOT the drive — order of magnitude
            # smaller than primary drive).
            sim.Ez[cx, cy, cz] += 1e-3 * modulator

        sim.step()

        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (cx, cy, cz) in enumerate(cavity_centers):
                cavity_traces[i, sample_idx] = sim.field_component_at(
                    cx, cy, cz, component='z')
            sample_idx += 1

    elapsed = time.time() - t_start

    # Energy per cavity over the steady portion (post-settle).
    settle = THRESHOLDS["settle_fraction"]
    energies = []
    for i in range(n_cav):
        tr = cavity_traces[i]
        tr_dt = tr - tr.mean()
        e = _energy_in_window(tr_dt, settle)
        energies.append(e)
    E_A, E_B, E_C = energies
    if direction == "forward":
        eta = (E_C / E_A) if E_A > 0 else 0.0
    else:
        # reverse: drive at C, read at A => transfer ratio is E_A / E_C
        eta = (E_A / E_C) if E_C > 0 else 0.0

    eta_table = {
        "direction": direction,
        "drive_cav_idx": drive_cav,
        "decoh_A": config["decoh_A"],
        "decoh_B": config["decoh_B"],
        "decoh_C": config["decoh_C"],
        "duty_A": duty_per_cav[0],
        "duty_B": duty_per_cav[1],
        "duty_C": duty_per_cav[2],
        "E_A": float(E_A), "E_B": float(E_B), "E_C": float(E_C),
        "eta_transfer": float(eta),
        "elapsed_s": float(elapsed),
    }

    _atomic_save_npy(os.path.join(out_dir, "cavity_ez_traces.npy"),
                     cavity_traces.astype(np.float32))
    _atomic_save_json(os.path.join(out_dir, "eta_table.json"), eta_table)

    meta = {
        "config_id": cid,
        "shape_chain": list(SHAPE_CHAIN),
        "n_cavities": n_cav,
        "nx_per_cavity": NX_PER_CAVITY, "ny": NY, "nz": NZ,
        "total_nx": total_nx, "dx": DX,
        "absorber_cells": ABSORBER_CELLS,
        "sample_every": SAMPLE_EVERY,
        "dt": float(dt), "fs": float(fs),
        "n_samples": int(n_samples), "steps": int(steps),
        "f_drive_hz": float(f_drive),
        "direction": direction,
        "drive_xyz": list(drive_xyz),
        "cavity_centers": [list(c) for c in cavity_centers],
        "cavity_drive_xyz": [list(c) for c in cavity_drive_xyz],
        "decoh_per_cav": list(decoh_per_cav),
        "duty_per_cav": list(duty_per_cav),
        "elapsed_s": float(elapsed),
        "engine": "tpu_resim_engine_v2 (EMFDTD3DMaterial)",
        "engine_gap": (
            "no PML (mocked via sigma absorber); "
            "decoh implemented as duty-cycle pulsed modulation "
            "(JJ convention) - not Lindblad dephasing"),
        "test": "JJ-Dir-1 FMO ladder (lit_review #19)",
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)


def aggregate_and_verdict(out_root):
    """Load all completed configs, compute sweep summary + verdict."""
    rows = []
    for sub in sorted(os.listdir(out_root)):
        eta_path = os.path.join(out_root, sub, "eta_table.json")
        if os.path.exists(eta_path):
            with open(eta_path) as f:
                rows.append(json.load(f))
    if not rows:
        print("[aggregate] no completed configs; skipping verdict")
        return

    fwd = [r for r in rows if r["direction"] == "forward"]
    rev = [r for r in rows if r["direction"] == "reverse"]

    # ENAQT signature: average eta over decoh_A and decoh_C, examine
    # eta vs decoh_B. For each decoh_B in the grid, mean eta over the
    # other two axes.
    levels = THRESHOLDS["decoh_levels"]
    eta_vs_dB_fwd = {db: [] for db in levels}
    for r in fwd:
        eta_vs_dB_fwd[r["decoh_B"]].append(r["eta_transfer"])
    mean_eta_vs_dB = {db: (float(np.mean(v)) if v else 0.0)
                      for db, v in eta_vs_dB_fwd.items()}
    db_sorted = sorted(mean_eta_vs_dB.keys())
    eta_curve = [mean_eta_vs_dB[db] for db in db_sorted]
    # Interior peak detection: the max of the interior values (indices 1..n-2)
    # must exceed both endpoints (indices 0 and n-1) by enaqt_min_peak_excess.
    if len(eta_curve) >= 3:
        interior = eta_curve[1:-1]
        interior_peak = max(interior)
        end_min = max(eta_curve[0], eta_curve[-1])
        enaqt_passed = (
            end_min > 0
            and (interior_peak - end_min) / max(end_min, 1e-12)
            >= THRESHOLDS["enaqt_min_peak_excess"])
    else:
        interior_peak = max(eta_curve) if eta_curve else 0.0
        enaqt_passed = False

    # Directional asymmetry: compare matched-decoh fwd vs rev runs.
    asym_pairs = []
    rev_lookup = {(r["decoh_A"], r["decoh_B"], r["decoh_C"]): r["eta_transfer"]
                  for r in rev}
    for r in fwd:
        key = (r["decoh_A"], r["decoh_B"], r["decoh_C"])
        if key in rev_lookup:
            eta_f = r["eta_transfer"]
            eta_r = rev_lookup[key]
            mean = max(1e-12, 0.5 * (eta_f + eta_r))
            asym = abs(eta_f - eta_r) / mean
            asym_pairs.append(asym)
    asym_mean = float(np.mean(asym_pairs)) if asym_pairs else 0.0

    # F1: max(eta) over forward sweep below noise floor?
    max_eta_fwd = max((r["eta_transfer"] for r in fwd), default=0.0)
    f3_failed = (max_eta_fwd < THRESHOLDS["transfer_noise_floor"])

    # F1 (ENAQT) failure check.
    f1_failed = (not enaqt_passed)

    # F2 directional asymmetry: must EXCEED threshold to PASS the directionality
    # claim. Below threshold => F2 falsifier (symmetric).
    f2_failed = (asym_mean < THRESHOLDS["directional_asymmetry_threshold"])

    # Cascading falsifier priority:
    # - F3 first (chain not coupled at all)
    # - F1 second (no ENAQT optimum)
    # - F2 third (no directionality)
    falsifier = None
    if f3_failed:
        falsifier = "F3_uncoupled_chain"
    elif f1_failed:
        falsifier = "F1_no_enaqt_optimum"
    elif f2_failed:
        falsifier = "F2_symmetric_no_directionality"

    summary = {
        "n_forward": len(fwd),
        "n_reverse": len(rev),
        "decoh_levels": levels,
        "mean_eta_vs_decoh_B_forward": {str(k): v
                                         for k, v in mean_eta_vs_dB.items()},
        "interior_peak_eta": float(interior_peak),
        "enaqt_passed": bool(enaqt_passed),
        "max_eta_forward": float(max_eta_fwd),
        "asym_mean": asym_mean,
        "asym_n_pairs": len(asym_pairs),
        "f3_failed_uncoupled": bool(f3_failed),
        "f1_failed_no_enaqt": bool(f1_failed),
        "f2_failed_symmetric": bool(f2_failed),
        "falsifier_triggered": falsifier,
        "prediction_passed": (falsifier is None),
        "thresholds": THRESHOLDS,
    }
    _atomic_save_json(os.path.join(out_root, "sweep_summary.json"), summary)
    _atomic_save_json(os.path.join(out_root, "verdict.json"), summary)
    print(f"[aggregate-verdict] {summary['falsifier_triggered'] or 'PASSED'} "
          f"(max_eta={max_eta_fwd:.4e}, asym_mean={asym_mean:.3f}, "
          f"interior_peak={interior_peak:.4e})")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true",
                    help="print enumerated config list and exit")
    ap.add_argument("--config-idx", type=int, default=None,
                    help="run a single config by index (0..249)")
    ap.add_argument("--all", action="store_true",
                    help="run the full 250-config sweep sequentially")
    ap.add_argument("--aggregate", action="store_true",
                    help="aggregate completed configs and emit verdict")
    ap.add_argument("--directions", nargs="+",
                    default=["forward", "reverse"],
                    choices=["forward", "reverse"])
    args = ap.parse_args()

    out_root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "results_test_jj_dir_1_fmo_ladder")
    os.makedirs(out_root, exist_ok=True)

    configs = all_configs(directions=tuple(args.directions))
    if args.list:
        for i, c in enumerate(configs):
            print(f"{i:4d}  {c['config_id']}")
        return

    sim_cache = {}
    if args.config_idx is not None:
        if args.config_idx < 0 or args.config_idx >= len(configs):
            print(f"--config-idx out of range (0..{len(configs)-1})")
            sys.exit(1)
        run_one(configs[args.config_idx], sim_cache, out_root)
    elif args.all:
        for c in configs:
            run_one(c, sim_cache, out_root, verbose=False)

    if args.aggregate or args.all:
        aggregate_and_verdict(out_root)


if __name__ == "__main__":
    main()
