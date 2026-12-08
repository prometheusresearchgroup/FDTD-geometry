"""TEST JJ-Wall-Plasma — Glass-Plasma-Glass Shared-Wall Cluster Coupling.

Pre-registered description:
    /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
    tests/test_jj_wall_plasma_description.md

Engine API contract:
    /root/tpu_resim_2026_05_09/STRATEGY_wall_material_build_2026_05_12.md

Predecessor / leakage metric definitions:
    /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
    tests/test_jj_leakage_findings_2026-05-12.md

PDP-heritage three-layer wall stack:
    glass_outer_A (200 μm, ε_r=4.5, tan_δ=1e-4)
  + plasma_middle (1 mm, Drude with swept ω_p, γ=0.10 GHz baseline)
  + glass_outer_B (200 μm, ε_r=4.5, tan_δ=1e-4)

Pre-registered predictions tested here (full list P1-P7 in the description):
    P1  transparency switch around ω_p = ω_drive
    P2  absorption peak at ω_p = ω_drive
    P3  σ_eff = ε₀ ω_p² / γ in the deep-overdense limit
    P4  ω_p time-modulation produces drive±ω_mod sidebands (phase3 only)
    P5  leakage localizes on boundary-facing vertices (same as JJ-Wall-σ)
    P6  no real intermodulation (linear plasma → linear response)
    P7  glass-plasma-glass Fabry-Perot etalon contribution (phase1b control)

CLI:
  python test_jj_wall_plasma.py --smoke            # 1 config, ~10 min
  python test_jj_wall_plasma.py --phase1           # 11 ω_p × 1 γ × 1 drive
  python test_jj_wall_plasma.py --phase1b          # glass-only etalon control
  python test_jj_wall_plasma.py --phase2           # γ sweep at ω_p=2 GHz
  python test_jj_wall_plasma.py --phase3           # dynamic ω_p(t) modulation
  python test_jj_wall_plasma.py --audit-geometry   # dump wall stack masks

Engine dependency:
  Imports EMFDTD3DMaterial + build_two_cavity_pair_with_wall from
  tpu_resim_engine_v2. v2 is built per STRATEGY_wall_material_build_2026_05_12.md
  and is GATING for this script. If v2 is not importable the script raises
  RuntimeError immediately with the strategy doc path.
"""

import argparse
import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# --------------------------------------------------------------------------
# v1 engine — used only for shape/face helpers and injection function.
# Field updates exclusively go through v2 (EMFDTD3DMaterial).
# --------------------------------------------------------------------------
from tpu_resim_engine import (
    C_LIGHT,
    get_octahedron_faces,
    injection_pulsed_ft,
)

# --------------------------------------------------------------------------
# v2 engine — required. The whole script is unrunnable without it.
# --------------------------------------------------------------------------
try:
    from tpu_resim_engine_v2 import (  # noqa: F401
        EMFDTD3DMaterial,
        build_two_cavity_pair_with_wall,
    )
    HAS_ENGINE_V2 = True
except ImportError:
    HAS_ENGINE_V2 = False
    # Defer raise until any actual simulation entry point is invoked.
    # Audit-geometry can still introspect parameter math without v2 if we
    # add a degenerate fallback there; for now we surface the error there
    # too because the wall_material grid construction belongs to v2.

try:
    from scipy.spatial import ConvexHull
except ImportError:
    ConvexHull = None


# ============================================================================
# Resolution / geometry constants — Wall-Plasma trade-off
# ============================================================================
# 200 μm glass + 1 mm plasma + 200 μm glass = 1.4 mm total wall stack.
# To resolve each glass layer with ≥5 cells AND the plasma with ≥25 cells
# we need dx ≤ ~4e-5 m (40 μm). At 256³ that gives a physical box of
#   256 * 4e-5 = 10.24 mm
# which forces the cavity to scale down — cavity radius ~1.16 mm
# (R_cells = 29). Cavity fundamental rises accordingly:
#   F_fund = c / (4 R_phys) ≈ 64.7 GHz
# Drive at 1.125 GHz is then well below cavity fundamental — the pre-reg
# treats the GHz drive as a sub-cavity-fundamental regime where the wall
# (not the cavity mode structure) governs coupling. This matches P7's
# observation that the glass-plasma-glass stack is deep sub-wavelength
# at 1.125 GHz and its etalon resonances live in the 30-80 GHz cavity-mode
# region. The trade-off is consciously chosen and surfaced in this header.

NX = NY = NZ = 256
DX = 4.0e-5                          # 40 μm — resolves 200 μm glass in 5 cells
CAVITY_RADIUS_M = 1.16e-3            # ~1.16 mm; R_cells = 29
R_CELLS = int(round(CAVITY_RADIUS_M / DX))
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
STEPS = 8000
SAMPLE_EVERY = 2

# Wall stack — Phase 1 reference config
GLASS_THICKNESS_M = 2.0e-4
GLASS_EPS_R = 4.5
GLASS_TAN_DELTA = 1.0e-4
PLASMA_THICKNESS_M = 1.0e-3
PLASMA_GAMMA_DEFAULT_HZ = 0.10e9
DRIVE_FREQ_DEFAULT_HZ = 1.125e9
DECOH_DEFAULT = 0.10

# Cells-per-layer for the chosen dx — for the audit report
GLASS_CELLS = max(1, int(round(GLASS_THICKNESS_M / DX)))
PLASMA_CELLS = max(1, int(round(PLASMA_THICKNESS_M / DX)))
WALL_TOTAL_CELLS = 2 * GLASS_CELLS + PLASMA_CELLS

# Output dir
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "results_test_jj_wall_plasma")
os.makedirs(OUT_DIR, exist_ok=True)

SUMMARY_CSV = os.path.join(OUT_DIR, "rolling_summary.csv")
SUMMARY_COLS = [
    "timestamp", "config_id", "phase",
    "plasma_omega_p_hz", "plasma_gamma_hz",
    "glass_thickness_m", "glass_eps_r",
    "drive_freq_ghz",
    "cos_joint_vs_r1", "magnitude_ratio", "n_joint_peaks",
    "boundary_vertex_leakage_score",
    "transmission_db", "plasma_regime",
    "elapsed_s", "diverged",
]
if not os.path.exists(SUMMARY_CSV):
    with open(SUMMARY_CSV, "w") as f:
        f.write(",".join(SUMMARY_COLS) + "\n")

CANDIDATE_VERTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "cipher_candidate_verts.json")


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
# Engine v2 guard
# ============================================================================
def _require_engine_v2():
    if not HAS_ENGINE_V2:
        raise RuntimeError(
            "tpu_resim_engine_v2 not importable; cannot run test_jj_wall_plasma. "
            "Build the v2 engine per the contract in "
            "/root/tpu_resim_2026_05_09/STRATEGY_wall_material_build_2026_05_12.md "
            "(EMFDTD3DMaterial constructor + build_two_cavity_pair_with_wall helper "
            "with wall_material={'type': 'glass_plasma_glass', ...} support).")


# ============================================================================
# Save helpers (mirrors test_jj_fibonacci_stack)
# ============================================================================
def save_sim_outputs(out_dir, result, baseline_A, baseline_B, fingerprint, meta):
    os.makedirs(out_dir, exist_ok=True)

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

    _atomic_save_npy(os.path.join(out_dir, "joint_spectrum.npy"),
                     result["joint_spec"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_A.npy"),
                     result["vert_spec_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_spec_B.npy"),
                     result["vert_spec_B"])
    _atomic_save_npy(os.path.join(out_dir, "global_spec.npy"),
                     result["global_spec"])
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), result["freqs"])
    _atomic_save_npy(os.path.join(out_dir, "baselineA_vert.npy"),
                     baseline_A["vert_spec"])
    _atomic_save_npy(os.path.join(out_dir, "baselineB_vert.npy"),
                     baseline_B["vert_spec"])
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "derived_fingerprint.json"),
                      fingerprint)


# ============================================================================
# Shape access (octahedron only for this test — matches pre-reg config)
# ============================================================================
def get_shape(name):
    if name == "octahedron":
        return get_octahedron_faces()
    raise KeyError(f"Wall-Plasma test only uses octahedron; got {name}")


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


def boundary_facing_vertex_ids(verts, axis=0, top_n=2):
    """Return vertex indices most extreme along the coupling axis (default +x).
    Per JJ leakage findings §5, leakage concentrates on these boundary-facing
    vertices. Cell A's boundary side is +x; cell B's is -x."""
    proj = verts[:, axis]
    ranked = np.argsort(proj)  # ascending
    return {
        "A_boundary": [int(i) for i in ranked[-top_n:]],   # +x extreme
        "B_boundary": [int(i) for i in ranked[:top_n]],    # -x extreme
    }


# ============================================================================
# Pair / baseline simulators
# ============================================================================
def run_pair_sim(plasma_omega_p_hz, plasma_gamma_hz,
                 drive_freq_hz=DRIVE_FREQ_DEFAULT_HZ,
                 decoh=DECOH_DEFAULT,
                 plasma_omega_p_modulation=None,
                 steps=STEPS, sample_every=SAMPLE_EVERY,
                 nx=NX, dx=DX, verbose=False):
    """Two octahedral cavities, glass-plasma-glass shared wall.

    plasma_omega_p_modulation : None | dict
        If a dict {'mode': 'cos', 'omega_mod_hz': float, 'depth': float}
        the script attempts to call sim.update_drude_omega_p(...) each step
        with the time-varying grid. If engine v2 doesn't expose that hook
        a NotImplementedError is raised at first modulation step.
    """
    _require_engine_v2()
    verts, faces = get_shape("octahedron")

    plasma_omega_p_rad = 2 * math.pi * plasma_omega_p_hz
    plasma_gamma_rad = 2 * math.pi * plasma_gamma_hz

    sim, vert_idx_A, vert_idx_B = build_two_cavity_pair_with_wall(
        shape='octahedron',
        R_cells=R_CELLS,
        separation_R=2.3,
        wall_thickness_m=float(WALL_TOTAL_CELLS) * dx,
        wall_material={
            'type': 'glass_plasma_glass',
            'glass_thickness_m': GLASS_THICKNESS_M,
            'glass_eps_r': GLASS_EPS_R,
            'glass_tan_delta': GLASS_TAN_DELTA,
            'plasma_thickness_m': PLASMA_THICKNESS_M,
            'plasma_omega_p_hz': plasma_omega_p_hz,
            'plasma_gamma_hz': plasma_gamma_hz,
        },
        nx=nx, ny=nx, nz=nx, dx=dx,
    )

    # Compute centers and vertex positions for probe placement. The helper
    # returns vertex INDEX ordering of `verts`; we rebuild physical probe
    # positions identical to the JJ pattern (frac=0.85 inside vertex).
    sep_cells = int(2.3 * R_CELLS)
    c_A = (nx // 2 - sep_cells // 2, nx // 2, nx // 2)
    c_B = (nx // 2 + sep_cells // 2, nx // 2, nx // 2)
    vert_pos_A = get_vertex_positions(verts, c_A, R_CELLS)
    vert_pos_B = get_vertex_positions(verts, c_B, R_CELLS)

    # Joint probe = midpoint between centers (in the wall stack)
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])
    # 7 global probes
    global_probes = [
        (nx // 2, nx // 2, nx // 2),
        (nx // 4, nx // 2, nx // 2), (3 * nx // 4, nx // 2, nx // 2),
        (nx // 2, nx // 4, nx // 2), (nx // 2, 3 * nx // 4, nx // 2),
        (nx // 2, nx // 2, nx // 4), (nx // 2, nx // 2, 3 * nx // 4),
    ]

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
    duty = 1.0 - decoh
    sample_idx = 0
    t_start = time.time()

    # Dynamic modulation — Phase 3 — only triggered if requested
    modulating = plasma_omega_p_modulation is not None
    if modulating:
        if not hasattr(sim, 'update_drude_omega_p'):
            raise NotImplementedError(
                "Phase 3 requires sim.update_drude_omega_p(new_grid) to be "
                "exposed on EMFDTD3DMaterial. The current v2 build does not "
                "advertise this method. Extend the engine: each FDTD step "
                "must accept an updated drude_omega_p_grid that re-derives "
                "the per-cell ADE coefficient (2 ε₀ ω_p² Δt / (2 + γΔt)). "
                "See STRATEGY_wall_material_build_2026_05_12.md §1.")
        mod_mode = plasma_omega_p_modulation.get('mode', 'cos')
        omega_mod_hz = plasma_omega_p_modulation['omega_mod_hz']
        depth = plasma_omega_p_modulation.get('depth', 0.5)
        # Snapshot the original ω_p grid (only the wall cells are nonzero)
        base_grid = sim.drude_omega_p_grid.copy()

    for step in range(steps):
        t = step * dt
        sig_A = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
        sig_B = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_A
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_B

        if modulating:
            if mod_mode == 'cos':
                envelope = 1.0 + depth * math.cos(2 * math.pi * omega_mod_hz * t)
            else:
                envelope = 1.0
            sim.update_drude_omega_p(base_grid * envelope)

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
        print(f"  sim: {elapsed:.1f}s ({n_samples} samples)")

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
        "verts": verts,
        "vert_field_A": vert_field_A,
        "vert_field_B": vert_field_B,
        "elapsed_s": elapsed,
        "n_samples": n_samples,
        "dt": float(dt),
        "fs": float(fs),
    }


def run_single_baseline(drive_freq_hz=DRIVE_FREQ_DEFAULT_HZ,
                        decoh=DECOH_DEFAULT,
                        steps=STEPS, sample_every=SAMPLE_EVERY,
                        nx=NX, dx=DX):
    """Isolated single octahedron — no neighbor, no wall material — same
    drive params. Used as the per-cell R1_ADDITIVE reference."""
    _require_engine_v2()
    verts, faces = get_shape("octahedron")

    # PEC-only single cavity — v2 in 'pec' mode reproduces v1 (per the
    # backward-compat contract).
    sim, _, _ = build_two_cavity_pair_with_wall(
        shape='octahedron',
        R_cells=R_CELLS,
        separation_R=2.3,
        wall_thickness_m=float(WALL_TOTAL_CELLS) * dx,
        wall_material={'type': 'pec'},
        nx=nx, ny=nx, nz=nx, dx=dx,
    )
    # In the single-baseline, we only drive cell A and probe cell A.
    sep_cells = int(2.3 * R_CELLS)
    c_A = (nx // 2 - sep_cells // 2, nx // 2, nx // 2)
    vert_pos = get_vertex_positions(verts, c_A, R_CELLS)
    inj = [vert_pos[0]] + (
        [vert_pos[1], vert_pos[2]] if len(vert_pos) >= 3 else [])
    mid = c_A

    n_samples = steps // sample_every
    vert_field = np.zeros((len(vert_pos), n_samples), dtype=np.float32)
    joint_field = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty = 1.0 - decoh
    sample_idx = 0

    for step in range(steps):
        t = step * dt
        sig = injection_pulsed_ft(t, drive_freq_hz, duty=duty)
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
# Fingerprint derivation — JJ standard + plasma-specific extras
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
    spec = np.asarray(spec, dtype=float)
    if not np.isfinite(spec).all() or spec.sum() <= 0:
        return {"centroid_hz": 0.0, "bandwidth_hz": 0.0,
                "entropy_bits": 0.0, "peak_count_above_-30dB": 0,
                "band_energy_fraction": [0.0] * 8}
    total = spec.sum()
    centroid = float((freqs * spec).sum() / total)
    bandwidth = float(np.sqrt(((freqs - centroid) ** 2 * spec).sum() / total))
    p = spec / total
    p_nz = p[p > 1e-30]
    entropy = float(-(p_nz * np.log2(p_nz)).sum())
    if spec.max() > 0:
        db = 10 * np.log10(spec / spec.max() + 1e-30)
        is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > -30)
        peak_count = int(is_peak.sum())
    else:
        peak_count = 0
    f_max = freqs.max() if freqs.max() > 0 else 1.0
    edges = np.linspace(0, f_max, 9)
    band_frac = []
    for i in range(8):
        mask = (freqs >= edges[i]) & (freqs < edges[i + 1])
        band_frac.append(float(spec[mask].sum() / total) if mask.any() else 0.0)
    return {"centroid_hz": centroid, "bandwidth_hz": bandwidth,
            "entropy_bits": entropy, "peak_count_above_-30dB": peak_count,
            "band_energy_fraction": band_frac}


def amplitude_at_freq(spec, freqs, target_hz, half_bw_hz=50e6):
    """Mean amplitude in a ±half_bw_hz band around target_hz. Used for
    direct-leakage and transmission scoring per JJ leakage findings §1."""
    spec = np.asarray(spec)
    if not np.isfinite(spec).all() or spec.size == 0:
        return 0.0
    mask = (freqs >= target_hz - half_bw_hz) & (freqs <= target_hz + half_bw_hz)
    if not mask.any():
        return 0.0
    return float(np.sqrt(spec[mask]).mean())


def boundary_vertex_leakage_score(vert_spec_A, vert_spec_B, freqs,
                                  verts, drive_freq_hz,
                                  baseline_A_vert_spec):
    """Mean amplitude at drive_freq on the boundary-facing vertices of cell B
    (which receives leakage from cell A's drive), normalized by the same-freq
    amplitude in the SOLO baseline of an isolated cell. Score >> 1 means
    cell A's drive is being received by cell B's boundary vertices —
    direct-leakage signal per JJ leakage findings §1, §5.

    Symmetric: also score A receiving B (both cavities driven at the same
    freq in this test, so the score is the same either way; we average).
    """
    bf = boundary_facing_vertex_ids(verts, axis=0, top_n=2)
    # Cell B's boundary-facing vertices (those that look back at cell A)
    B_bv = bf["B_boundary"]
    A_bv = bf["A_boundary"]

    def mean_amp_at(specs_per_vert, vert_ids):
        amps = [amplitude_at_freq(specs_per_vert[i], freqs, drive_freq_hz)
                for i in vert_ids]
        return float(np.mean(amps)) if amps else 0.0

    # Baseline reference: same drive freq in isolated cavity. The solo
    # cell receives its OWN drive, so this is the "self-amplitude" baseline.
    # The leakage of partner drive into a cavity should be compared to the
    # solo cavity at the partner freq. In this test fA = fB so both
    # reduce to the same number — use the boundary-facing vertex of the
    # isolated cavity (probing the same vertex IDs).
    solo_amp_B = mean_amp_at(baseline_A_vert_spec, B_bv)
    solo_amp_A = mean_amp_at(baseline_A_vert_spec, A_bv)

    coupled_amp_B = mean_amp_at(vert_spec_B, B_bv)
    coupled_amp_A = mean_amp_at(vert_spec_A, A_bv)

    score_B = (coupled_amp_B / solo_amp_B) if solo_amp_B > 1e-30 else float("nan")
    score_A = (coupled_amp_A / solo_amp_A) if solo_amp_A > 1e-30 else float("nan")
    finite = [s for s in (score_A, score_B) if math.isfinite(s)]
    score = float(np.mean(finite)) if finite else float("nan")
    return {
        "score": score,
        "score_A": score_A,
        "score_B": score_B,
        "boundary_vertex_ids_A": A_bv,
        "boundary_vertex_ids_B": B_bv,
        "coupled_amp_A": coupled_amp_A,
        "coupled_amp_B": coupled_amp_B,
        "solo_amp_A_at_drive": solo_amp_A,
        "solo_amp_B_at_drive": solo_amp_B,
    }


def classify_plasma_regime(drive_freq_hz, plasma_omega_p_hz):
    """ω_drive / ω_p ratio classification per task spec."""
    if plasma_omega_p_hz <= 0:
        return "vacuum_control"
    ratio = drive_freq_hz / plasma_omega_p_hz
    if ratio < 0.5:
        return "reflective"
    if ratio <= 2.0:
        return "absorbing"
    return "transparent"


def transmission_db(vert_spec_A, vert_spec_B):
    """10 log10 (E_B_total / E_A_total) — receiving cavity over driving
    cavity. Both cavities are driven symmetrically, so this is a near-1
    quantity in vacuum-wall limit and drops sharply when the wall blocks
    cross-coupling. Reported in dB; null-safe on zero fields."""
    eA = float(np.asarray(vert_spec_A).sum())
    eB = float(np.asarray(vert_spec_B).sum())
    if eA <= 1e-30 or eB <= 1e-30:
        return float("nan")
    return 10.0 * math.log10(eB / eA)


def derive_fingerprint(result, baseline_A, baseline_B,
                       plasma_omega_p_hz, plasma_gamma_hz,
                       drive_freq_hz,
                       etalon_reference=None):
    joint = result["joint_spec"]
    vert_A = result["vert_spec_A"]
    vert_B = result["vert_spec_B"]
    freqs = result["freqs"]
    verts = result["verts"]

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

    # JJ leakage findings §1: boundary-vertex leakage at partner drive freq
    bv = boundary_vertex_leakage_score(
        vert_A, vert_B, freqs, verts, drive_freq_hz,
        baseline_A["vert_spec"])

    tx_db = transmission_db(vert_A, vert_B)
    regime = classify_plasma_regime(drive_freq_hz, plasma_omega_p_hz)

    # Etalon contribution: difference from the glass-only control at the
    # same drive freq. Null if the control hasn't been run yet.
    etalon_contribution = None
    if etalon_reference is not None and math.isfinite(tx_db):
        ref_tx = etalon_reference.get("transmission_db", None)
        if ref_tx is not None and math.isfinite(ref_tx):
            etalon_contribution = float(tx_db - ref_tx)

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
        # JJ leakage extras
        "boundary_vertex_leakage": bv,
        "boundary_vertex_leakage_score": bv["score"],
        # Plasma-specific extras
        "plasma_omega_p_hz": float(plasma_omega_p_hz),
        "plasma_gamma_hz": float(plasma_gamma_hz),
        "drive_freq_hz": float(drive_freq_hz),
        "plasma_regime": regime,
        "transmission_db": tx_db,
        "etalon_contribution": etalon_contribution,
        # Peaks + summary
        "joint_top_peaks": top_peaks(joint, freqs),
        "cell_A_top_peaks": top_peaks(cell_A_agg, freqs),
        "cell_B_top_peaks": top_peaks(cell_B_agg, freqs),
        "joint_spectrum_summary": spectrum_summary(joint, freqs),
        "cell_A_spectrum_summary": spectrum_summary(cell_A_agg, freqs),
        "cell_B_spectrum_summary": spectrum_summary(cell_B_agg, freqs),
    }


# ============================================================================
# Unit of work — one config end-to-end
# ============================================================================
def do_config(config):
    np.random.seed(42)
    config_id = config["config_id"]
    out_dir = os.path.join(OUT_DIR, config_id)

    if os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
        return None

    t0 = time.time()
    try:
        plasma_omega_p_hz = float(config["plasma_omega_p_hz"])
        plasma_gamma_hz = float(config["plasma_gamma_hz"])
        drive_freq_hz = float(config.get("drive_freq_hz",
                                         DRIVE_FREQ_DEFAULT_HZ))
        decoh = float(config.get("decoh", DECOH_DEFAULT))
        modulation = config.get("plasma_omega_p_modulation", None)

        result = run_pair_sim(
            plasma_omega_p_hz=plasma_omega_p_hz,
            plasma_gamma_hz=plasma_gamma_hz,
            drive_freq_hz=drive_freq_hz,
            decoh=decoh,
            plasma_omega_p_modulation=modulation,
        )
        baseline_A = run_single_baseline(
            drive_freq_hz=drive_freq_hz, decoh=decoh)
        baseline_B = run_single_baseline(
            drive_freq_hz=drive_freq_hz, decoh=decoh)

        # Etalon reference: look up the phase1b glass-only run at the same
        # drive freq (config_id 'phase1b_glass_only_drive1125'). Hot-load
        # the .json if it exists; None otherwise.
        etalon_ref = None
        etalon_id = config.get("etalon_reference_config_id", None)
        if etalon_id:
            etalon_path = os.path.join(OUT_DIR, etalon_id,
                                       "derived_fingerprint.json")
            if os.path.exists(etalon_path):
                with open(etalon_path) as f:
                    etalon_ref = json.load(f)

        fingerprint = derive_fingerprint(
            result, baseline_A, baseline_B,
            plasma_omega_p_hz, plasma_gamma_hz, drive_freq_hz,
            etalon_reference=etalon_ref,
        )

        elapsed = time.time() - t0
        meta = {
            **{k: v for k, v in config.items()
               if k != "plasma_omega_p_modulation"},
            "plasma_omega_p_modulation": modulation,
            "nx": NX, "dx": DX,
            "R_cells": R_CELLS,
            "cavity_radius_m": CAVITY_RADIUS_M,
            "glass_cells_per_layer": GLASS_CELLS,
            "plasma_cells": PLASMA_CELLS,
            "wall_total_cells": WALL_TOTAL_CELLS,
            "glass_thickness_m": GLASS_THICKNESS_M,
            "glass_eps_r": GLASS_EPS_R,
            "glass_tan_delta": GLASS_TAN_DELTA,
            "plasma_thickness_m": PLASMA_THICKNESS_M,
            "steps_used": STEPS,
            "sample_every": SAMPLE_EVERY,
            "f_fundamental_hz": F_FUNDAMENTAL,
            "elapsed_total_s": elapsed,
            "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "source_snapshot": config.get("source_snapshot", None),
        }

        save_sim_outputs(out_dir, result, baseline_A, baseline_B,
                         fingerprint, meta)

        append_summary({
            "timestamp": meta["run_timestamp"],
            "config_id": config_id,
            "phase": config.get("phase", ""),
            "plasma_omega_p_hz": plasma_omega_p_hz,
            "plasma_gamma_hz": plasma_gamma_hz,
            "glass_thickness_m": GLASS_THICKNESS_M,
            "glass_eps_r": GLASS_EPS_R,
            "drive_freq_ghz": drive_freq_hz / 1e9,
            "cos_joint_vs_r1": fingerprint["cos_joint_vs_r1_additive"],
            "magnitude_ratio": fingerprint["magnitude_ratio"],
            "n_joint_peaks": len(fingerprint["joint_top_peaks"]),
            "boundary_vertex_leakage_score":
                fingerprint["boundary_vertex_leakage_score"],
            "transmission_db": fingerprint["transmission_db"],
            "plasma_regime": fingerprint["plasma_regime"],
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
# Sweep generators
# ============================================================================
PLASMA_OMEGA_P_SWEEP_GHZ = [
    0.25, 0.50, 0.75, 1.00, 1.125, 1.25, 1.50, 2.00, 3.00, 5.00, 10.0
]
GAMMA_SWEEP_GHZ = [0.01, 0.05, 0.10, 0.50, 1.00]
PHASE3_OMEGA_MOD_MHZ = [1.0, 10.0, 50.0]


def _generate_phase1_configs():
    configs = []
    etalon_id = "phase1b_glass_only_drive1125"  # consumed if available
    for omega_p_ghz in PLASMA_OMEGA_P_SWEEP_GHZ:
        cid = (f"phase1_omegap{int(round(omega_p_ghz*1000)):05d}mhz"
               f"_gamma{int(round(PLASMA_GAMMA_DEFAULT_HZ/1e6)):04d}mhz"
               f"_drive{int(round(DRIVE_FREQ_DEFAULT_HZ/1e6)):04d}mhz")
        configs.append({
            "config_id": cid,
            "phase": "phase1",
            "plasma_omega_p_hz": omega_p_ghz * 1e9,
            "plasma_gamma_hz": PLASMA_GAMMA_DEFAULT_HZ,
            "drive_freq_hz": DRIVE_FREQ_DEFAULT_HZ,
            "decoh": DECOH_DEFAULT,
            "etalon_reference_config_id": etalon_id,
        })
    return configs


def _generate_phase1b_configs():
    cid = "phase1b_glass_only_drive1125"
    return [{
        "config_id": cid,
        "phase": "phase1b",
        "plasma_omega_p_hz": 0.0,           # vacuum middle layer
        "plasma_gamma_hz": PLASMA_GAMMA_DEFAULT_HZ,  # ignored when ω_p=0
        "drive_freq_hz": DRIVE_FREQ_DEFAULT_HZ,
        "decoh": DECOH_DEFAULT,
    }]


def _generate_phase2_configs():
    configs = []
    etalon_id = "phase1b_glass_only_drive1125"
    omega_p_fixed_hz = 2.0e9
    for gamma_ghz in GAMMA_SWEEP_GHZ:
        cid = (f"phase2_omegap{int(round(omega_p_fixed_hz/1e6)):05d}mhz"
               f"_gamma{int(round(gamma_ghz*1000)):04d}mhz"
               f"_drive{int(round(DRIVE_FREQ_DEFAULT_HZ/1e6)):04d}mhz")
        configs.append({
            "config_id": cid,
            "phase": "phase2",
            "plasma_omega_p_hz": omega_p_fixed_hz,
            "plasma_gamma_hz": gamma_ghz * 1e9,
            "drive_freq_hz": DRIVE_FREQ_DEFAULT_HZ,
            "decoh": DECOH_DEFAULT,
            "etalon_reference_config_id": etalon_id,
        })
    return configs


def _generate_phase3_configs():
    configs = []
    etalon_id = "phase1b_glass_only_drive1125"
    omega_p_base_hz = 2.0e9
    for omega_mod_mhz in PHASE3_OMEGA_MOD_MHZ:
        cid = (f"phase3_omegap{int(round(omega_p_base_hz/1e6)):05d}mhz"
               f"_modmhz{int(round(omega_mod_mhz)):04d}"
               f"_drive{int(round(DRIVE_FREQ_DEFAULT_HZ/1e6)):04d}mhz")
        configs.append({
            "config_id": cid,
            "phase": "phase3",
            "plasma_omega_p_hz": omega_p_base_hz,
            "plasma_gamma_hz": PLASMA_GAMMA_DEFAULT_HZ,
            "drive_freq_hz": DRIVE_FREQ_DEFAULT_HZ,
            "decoh": DECOH_DEFAULT,
            "plasma_omega_p_modulation": {
                "mode": "cos",
                "omega_mod_hz": omega_mod_mhz * 1e6,
                "depth": 0.5,
            },
            "etalon_reference_config_id": etalon_id,
        })
    return configs


def _snapshot_source(scope):
    import shutil, hashlib
    timestamp = time.strftime("%Y-%m-%dT%H-%M-%S")
    snap_rel = os.path.join("_scripts", f"{scope}_{timestamp}")
    snap_abs = os.path.join(OUT_DIR, snap_rel)
    os.makedirs(snap_abs, exist_ok=True)

    files_to_archive = [
        ("test_jj_wall_plasma.py", os.path.abspath(__file__)),
    ]
    engine_v2_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "tpu_resim_engine_v2.py")
    if os.path.exists(engine_v2_path):
        files_to_archive.append(("tpu_resim_engine_v2.py", engine_v2_path))
    engine_v1_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "tpu_resim_engine.py")
    if os.path.exists(engine_v1_path):
        files_to_archive.append(("tpu_resim_engine.py", engine_v1_path))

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
# Phase driver
# ============================================================================
def run_phase(phase_name, n_workers=3):
    _require_engine_v2()
    import multiprocessing as mp
    np.random.seed(42)

    if phase_name == "phase1":
        configs = _generate_phase1_configs()
    elif phase_name == "phase1b":
        configs = _generate_phase1b_configs()
    elif phase_name == "phase2":
        configs = _generate_phase2_configs()
    elif phase_name == "phase3":
        configs = _generate_phase3_configs()
    else:
        raise ValueError(f"Unknown phase: {phase_name}")

    snap_rel = _snapshot_source(phase_name)
    for c in configs:
        c["source_snapshot"] = snap_rel

    pending = []
    for c in configs:
        out_dir = os.path.join(OUT_DIR, c["config_id"])
        if not os.path.exists(os.path.join(out_dir, "derived_fingerprint.json")):
            pending.append(c)

    print("=" * 60)
    print(f"TEST JJ-Wall-Plasma — {phase_name}")
    print(f"  Total configs:   {len(configs)}")
    print(f"  Pending:         {len(pending)}")
    print(f"  Workers:         {n_workers}")
    print(f"  Rolling summary: {SUMMARY_CSV}")
    print("=" * 60)

    if not pending:
        print("Nothing to do — all configs complete.")
        return

    t0 = time.time()
    completed = failed = 0
    with mp.Pool(n_workers) as pool:
        for i, result in enumerate(pool.imap_unordered(do_config, pending)):
            elapsed = time.time() - t0
            if result is None:
                failed += 1
            else:
                completed += 1
            avg_per = elapsed / max(1, i + 1)
            eta_min = avg_per * (len(pending) - i - 1) / 60
            print(f"[{i+1}/{len(pending)}] done={completed} failed={failed} "
                  f"avg={avg_per:.1f}s/config eta~{eta_min:.1f}min", flush=True)

    print(f"\n{phase_name} complete in {(time.time()-t0)/60:.1f} min "
          f"(done={completed} failed={failed})")


# ============================================================================
# Smoke test — single config end-to-end
# ============================================================================
def run_smoke():
    _require_engine_v2()
    print("=" * 60)
    print("TEST JJ-Wall-Plasma SMOKE")
    print(f"  Grid: {NX}^3, dx={DX*1e6:.0f} μm")
    print(f"  Cavity R: {CAVITY_RADIUS_M*1e3:.2f} mm (R_cells={R_CELLS})")
    print(f"  Wall stack: {GLASS_CELLS} glass + {PLASMA_CELLS} plasma + "
          f"{GLASS_CELLS} glass = {WALL_TOTAL_CELLS} cells")
    print(f"  ω_p = 2.00 GHz, γ = 0.10 GHz, drive = 1.125 GHz")
    print(f"  Rolling summary at: {SUMMARY_CSV}")
    print("=" * 60)

    config = {
        "config_id": "smoke_omegap2000mhz_gamma0100mhz_drive1125mhz",
        "phase": "smoke",
        "plasma_omega_p_hz": 2.0e9,
        "plasma_gamma_hz": PLASMA_GAMMA_DEFAULT_HZ,
        "drive_freq_hz": DRIVE_FREQ_DEFAULT_HZ,
        "decoh": DECOH_DEFAULT,
    }
    t0 = time.time()
    fp = do_config(config)
    if fp is None:
        print("SMOKE FAILED — see rolling_summary.csv for error row")
        return None

    print("\n" + "=" * 60)
    print(f"SMOKE COMPLETE in {time.time()-t0:.1f}s")
    print(f"  plasma_regime           = {fp['plasma_regime']}")
    print(f"  transmission_db         = {fp['transmission_db']:.3f}")
    print(f"  boundary_vertex_leakage = {fp['boundary_vertex_leakage_score']:.4f}")
    print(f"  cos_joint_vs_r1         = {fp['cos_joint_vs_r1_additive']:.4e}")
    print(f"  magnitude_ratio         = {fp['magnitude_ratio']:.4f}")
    print(f"  n_joint_top_peaks       = {len(fp['joint_top_peaks'])}")
    print(f"  diverged                = {fp['diverged']}")
    print("=" * 60)
    return fp


# ============================================================================
# Geometry audit — dump wall-stack masks for visual inspection
# ============================================================================
def run_geometry_audit():
    """Dump the glass / plasma / glass layer assignments along the wall axis.
    Verifies layer cell counts at the chosen dx and reports the resolution
    trade-off explicitly. Works WITHOUT engine v2 — does the cell-count
    arithmetic from constants only — and ALSO produces a v2-built mask if
    v2 is available."""
    audit_dir = os.path.join(OUT_DIR, "geometry_audit")
    os.makedirs(audit_dir, exist_ok=True)

    drive_wavelength_vacuum_m = C_LIGHT / DRIVE_FREQ_DEFAULT_HZ
    drive_wavelength_glass_m = drive_wavelength_vacuum_m / math.sqrt(GLASS_EPS_R)
    box_extent_m = NX * DX
    sep_cells = int(2.3 * R_CELLS)
    cA_x = NX // 2 - sep_cells // 2
    cB_x = NX // 2 + sep_cells // 2
    wall_mid_x = (cA_x + cB_x) // 2
    half_wall = WALL_TOTAL_CELLS // 2

    print("=" * 70)
    print("TEST JJ-Wall-Plasma — GEOMETRY AUDIT")
    print("=" * 70)
    print(f"Grid:                          {NX}^3")
    print(f"dx:                            {DX*1e6:.1f} μm   ({DX:.2e} m)")
    print(f"Box extent:                    {box_extent_m*1e3:.2f} mm")
    print(f"Cavity radius (phys):          {CAVITY_RADIUS_M*1e3:.3f} mm")
    print(f"Cavity radius (cells):         R_cells = {R_CELLS}")
    print(f"F_fundamental:                 {F_FUNDAMENTAL/1e9:.2f} GHz")
    print(f"Drive freq:                    {DRIVE_FREQ_DEFAULT_HZ/1e9:.3f} GHz")
    print(f"  λ (vacuum) at drive:         {drive_wavelength_vacuum_m*1e3:.1f} mm")
    print(f"  λ (in glass, ε_r={GLASS_EPS_R}):        {drive_wavelength_glass_m*1e3:.1f} mm")
    print()
    print("Wall stack (glass + plasma + glass):")
    print(f"  glass layer A: {GLASS_THICKNESS_M*1e6:.0f} μm  →  "
          f"{GLASS_CELLS} cells  (target ≥5)  "
          f"{'OK' if GLASS_CELLS >= 5 else 'UNDER-RESOLVED'}")
    print(f"  plasma layer:  {PLASMA_THICKNESS_M*1e6:.0f} μm  →  "
          f"{PLASMA_CELLS} cells (target ≥25)  "
          f"{'OK' if PLASMA_CELLS >= 25 else 'UNDER-RESOLVED'}")
    print(f"  glass layer B: {GLASS_THICKNESS_M*1e6:.0f} μm  →  "
          f"{GLASS_CELLS} cells  (target ≥5)  "
          f"{'OK' if GLASS_CELLS >= 5 else 'UNDER-RESOLVED'}")
    print(f"  TOTAL:         {(GLASS_THICKNESS_M*2+PLASMA_THICKNESS_M)*1e6:.0f} μm  →  "
          f"{WALL_TOTAL_CELLS} cells")
    print()
    print(f"Cavity centers:                cA_x={cA_x}, cB_x={cB_x}, "
          f"wall mid x={wall_mid_x}")
    print(f"Wall x-range:                  "
          f"[{wall_mid_x-half_wall}, {wall_mid_x+half_wall}]  "
          f"width {WALL_TOTAL_CELLS} cells")
    print()
    print("Plasma skin depth at sample ω_p:")
    for omega_p_ghz in (0.5, 2.0, 5.0, 10.0):
        omega_p_rad = 2 * math.pi * omega_p_ghz * 1e9
        delta = C_LIGHT / omega_p_rad
        d_over_delta = PLASMA_THICKNESS_M / delta
        print(f"  ω_p = {omega_p_ghz:5.2f} GHz   δ_p = {delta*1e3:6.2f} mm   "
              f"D/δ = {d_over_delta:7.3f}")
    print()
    print("Plasma frequency vs drive — regime classification:")
    for omega_p_ghz in PLASMA_OMEGA_P_SWEEP_GHZ:
        regime = classify_plasma_regime(DRIVE_FREQ_DEFAULT_HZ,
                                        omega_p_ghz * 1e9)
        print(f"  ω_p = {omega_p_ghz:5.2f} GHz   "
              f"ratio drive/ω_p = {DRIVE_FREQ_DEFAULT_HZ/(omega_p_ghz*1e9):6.3f}   "
              f"→ {regime}")
    print()

    # 1-D layer-assignment dump along the coupling axis (x)
    # 0 = vacuum, 1 = cavity interior A, 2 = cavity interior B,
    # 3 = glass A, 4 = plasma, 5 = glass B, 9 = PEC outer wall (placeholder)
    layer_strip = np.zeros(NX, dtype=np.int8)
    g_a_start = wall_mid_x - half_wall
    g_a_end   = g_a_start + GLASS_CELLS
    p_start   = g_a_end
    p_end     = p_start + PLASMA_CELLS
    g_b_start = p_end
    g_b_end   = g_b_start + GLASS_CELLS
    layer_strip[g_a_start:g_a_end] = 3
    layer_strip[p_start:p_end]     = 4
    layer_strip[g_b_start:g_b_end] = 5
    # crude cavity interior markers on either side of the wall
    layer_strip[max(0, cA_x - R_CELLS):cA_x + R_CELLS] = np.where(
        layer_strip[max(0, cA_x - R_CELLS):cA_x + R_CELLS] == 0,
        1, layer_strip[max(0, cA_x - R_CELLS):cA_x + R_CELLS])
    layer_strip[max(0, cB_x - R_CELLS):cB_x + R_CELLS] = np.where(
        layer_strip[max(0, cB_x - R_CELLS):cB_x + R_CELLS] == 0,
        2, layer_strip[max(0, cB_x - R_CELLS):cB_x + R_CELLS])

    audit_arr_path = os.path.join(audit_dir, "wall_layer_strip_x.npy")
    np.save(audit_arr_path, layer_strip)
    print(f"Saved 1-D layer strip along coupling axis -> {audit_arr_path}")

    print()
    print("Cross-section near wall mid (x in [wall_mid-15, wall_mid+15]):")
    print("  legend: 0=vac 1=innerA 2=innerB 3=glassA 4=plasma 5=glassB")
    lo = max(0, wall_mid_x - 15)
    hi = min(NX, wall_mid_x + 16)
    for i in range(lo, hi):
        marker = " <- wall mid" if i == wall_mid_x else ""
        layer_name = {0: "vac", 1: "innerA", 2: "innerB",
                      3: "glassA", 4: "plasma", 5: "glassB"}.get(
                          int(layer_strip[i]), str(layer_strip[i]))
        print(f"   x={i:3d}: layer={int(layer_strip[i])} ({layer_name}){marker}")
    print()

    # If engine v2 is present, also build the real wall mask and save a 2-D
    # slice for confirmation.
    if HAS_ENGINE_V2:
        try:
            sim, _, _ = build_two_cavity_pair_with_wall(
                shape='octahedron',
                R_cells=R_CELLS,
                separation_R=2.3,
                wall_thickness_m=float(WALL_TOTAL_CELLS) * DX,
                wall_material={
                    'type': 'glass_plasma_glass',
                    'glass_thickness_m': GLASS_THICKNESS_M,
                    'glass_eps_r': GLASS_EPS_R,
                    'glass_tan_delta': GLASS_TAN_DELTA,
                    'plasma_thickness_m': PLASMA_THICKNESS_M,
                    'plasma_omega_p_hz': 2.0e9,
                    'plasma_gamma_hz': PLASMA_GAMMA_DEFAULT_HZ,
                },
                nx=NX, ny=NY, nz=NZ, dx=DX,
            )
            # Save 2-D y-mid slices of the per-cell grids that exist.
            # Engine v2 stores material state under multiple attribute
            # naming conventions; we probe both the STRATEGY-doc names
            # (pec_mask, eps_r_grid, ...) and the v2 implementation names
            # (eps_r, sigma, _omp, _gam, _drude_mask) so the audit works
            # regardless of which convention v2 ends up using.
            y_mid = NY // 2
            saved = []
            probe_names = [
                "pec_mask", "eps_r_grid", "sigma_grid",
                "drude_omega_p_grid", "drude_gamma_grid",
                "eps_r", "sigma", "_omp", "_gam", "_drude_mask",
            ]
            for grid_name in probe_names:
                grid = getattr(sim, grid_name, None)
                if grid is None:
                    continue
                arr = np.asarray(grid)
                if arr.ndim != 3:
                    continue
                slc = arr[:, y_mid, :].astype(np.float32)
                safe_name = grid_name.lstrip("_")
                p = os.path.join(audit_dir, f"{safe_name}_y{y_mid}.npy")
                np.save(p, slc)
                saved.append((grid_name, p, float(arr.sum())))
            print("Engine v2 grids saved (y-mid slices):")
            for name, p, total in saved:
                print(f"  {name:24s} -> {p}  (sum={total:.3e})")
            if not saved:
                print("  (engine v2 does not expose 3-D grid attributes — "
                      "audit relies on parametric cell-count math only)")
            # Cell-count audit against the actual built sim:
            if hasattr(sim, "_omp"):
                omp_arr = np.asarray(sim._omp)
                n_plasma_cells_actual = int((omp_arr > 0).sum())
                print(f"  Drude plasma cells (omega_p>0): {n_plasma_cells_actual} "
                      f"(slab volume expected ~ {PLASMA_CELLS}*{NY}*{NZ} = "
                      f"{PLASMA_CELLS*NY*NZ})")
            if hasattr(sim, "eps_r"):
                er_arr = np.asarray(sim.eps_r)
                n_glass_cells_actual = int((er_arr > 1.5).sum())
                print(f"  Glass cells (eps_r>1.5):       {n_glass_cells_actual} "
                      f"(slab volume expected ~ 2*{GLASS_CELLS}*{NY}*{NZ} = "
                      f"{2*GLASS_CELLS*NY*NZ})")
            if hasattr(sim, "sigma"):
                sigma_arr = np.asarray(sim.sigma)
                print(f"  sigma_grid:                    max={sigma_arr.max():.3e}  "
                      f"nonzero={int((sigma_arr>0).sum())}")
        except Exception as exc:
            print(f"Engine v2 wall build failed: {exc}")
    else:
        print("Engine v2 not importable — only the parametric cell-count "
              "report and 1-D layer strip were generated.")
        print("    Per STRATEGY_wall_material_build_2026_05_12.md, build "
              "tpu_resim_engine_v2 with EMFDTD3DMaterial + "
              "build_two_cavity_pair_with_wall before running this test.")

    print(f"\nGeometry audit dumps at: {audit_dir}")
    print("=" * 70)


# ============================================================================
# CLI
# ============================================================================
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true",
                    help="single ω_p × single drive freq smoke test")
    ap.add_argument("--phase1", action="store_true",
                    help="static ω_p sweep at γ=0.10 GHz, drive=1.125 GHz")
    ap.add_argument("--phase1b", action="store_true",
                    help="glass-only control (ω_p=0)")
    ap.add_argument("--phase2", action="store_true",
                    help="γ sweep at ω_p=2 GHz")
    ap.add_argument("--phase3", action="store_true",
                    help="dynamic ω_p(t) modulation (requires engine v2 hook)")
    ap.add_argument("--audit-geometry", action="store_true",
                    help="dump wall-stack masks + cell-count report")
    ap.add_argument("--workers", type=int, default=3,
                    help="parallel worker count (default 3 — Drude is "
                         "compute-intensive, leave headroom per worker)")
    args = ap.parse_args()

    if args.audit_geometry:
        run_geometry_audit()
    elif args.smoke:
        run_smoke()
    elif args.phase1:
        run_phase("phase1", n_workers=args.workers)
    elif args.phase1b:
        run_phase("phase1b", n_workers=args.workers)
    elif args.phase2:
        run_phase("phase2", n_workers=args.workers)
    elif args.phase3:
        run_phase("phase3", n_workers=args.workers)
    else:
        ap.print_help()
        sys.exit(1)
