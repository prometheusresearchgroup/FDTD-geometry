"""T-19 v2 Stage 2.5-ter drive-frequency scan producer.

Pre-registered: tests/test_t19_v2_stage2_5_ter_description.md
Hypothesis: physics/frequency_drive_dimensional_lift_hypothesis.md
Lit basis: findings/74_frequency_drive_dimensional_lift_lit.md
            (esp. lines 236-299: Stage 2.5 / Stage 3 falsification test design)

PURPOSE
=======
Falsification test for the TLT frequency-drive-dimensional-lift hypothesis.
Orthodox synthetic-dim / Floquet predicts smooth crossover and (nN+/-1) HHG
selection; TLT real-dim-coupling predicts a sharp drive-frequency threshold
for cycle-crossing AND preferential {7, 9, 11, 13} harmonic locking distinct
from orthodox HHG selection rules.

TWO PREDICTION AXES (DISTINCT LADDERS)
======================================
Refined 2026-05-16: prior build conflated K-Fibonacci formal recurrence with
the frustration-prime operational ladder. They are DISTINCT:

  K-Fibonacci formal     -> {2, 3, 5, 8, 13, 21, 34}
      K = Fib(3..9); recurrence depth a_n = sum_{i=1..K} a_{n-i}.
      Cycle-2 formal access = K=8 (Drive D 8*f_0).

  Frustration-prime ops  -> {7, 9, 11, 13}
      2j of the cycle's intruder orbital (f_{7/2}, g_{9/2}, h_{11/2}, i_{13/2}).
      From magic-number derivation. Cycle-2 ops access = 7*f_0 (Drive C).

They only coincide at cycle-5 (K=34 / prime 13). Cycle-2 needs BOTH 7x AND 8x
probed; cycle-3 is probed at 13x (Drive E) for the coincidence.

DROPPED: Drive B = 2*f_0 (second harmonic; doesn't test either ladder; Stage 2
already covers the fundamental region). Compute reallocated to Drives C / D.

SUBSTRATE
=========
3 cipher v12 K=2 chambers spanning sphericity:
  id=8   Pentagonal Bipyramid    sph=0.900  CN=7   harm={2,5,7}
  id=584 tetra_sp3_distorted     sph=0.923  CN=4   harm={2}
  id=17  Cuboctahedron           sph=1.000  CN=12  harm={2,3}
Variant 2a (simple cavity, no PhC interior) -- apples-to-apples with Stage 2.

Excluded vs Stage 2: id=16 Icosahedron (also sph 1.000) -- removed to halve
high-sphericity compute since id=17 anchors that end. Stage 2 covers id=16
for cross-test reference at Drive A.

DRIVE CONDITIONS (5 drives; refined 2026-05-16)
================
For each shape, f_drive = N * f_0 where f_0 is the chamber's first eigenpeak
(via the same broadband-impulse F-discovery as Stage 2 -- the Stage 2 shapes
are NOT in cipher_v12/cavity_eigenfrequencies.json, per gotcha_c_over_4r_heuristic_wrong).

  Drive A: 1*f_0   baseline; replicates Stage 2 K=2 fundamental (ratio 1.000)
  Drive B: 4*f_0   NON-K, NON-PRIME CONTROL (load-bearing falsifier of cycle-locking)
                   Was "Drive C" in prior build; renamed to B per refined grid.
                   FULL MESH; primary control for orthodox-only verdict.
  Drive C: 7*f_0   FRUSTRATION-PRIME, CYCLE-2 OPERATIONAL ACCESS  (NEW)
                   Mesh-degraded; peak-rank + recurrence-structure readout.
  Drive D: 8*f_0   K-FIBONACCI, CYCLE-2 FORMAL ACCESS  (NEW)
                   Mesh-degraded; peak-rank + recurrence-structure readout
                   (cycle-promotion vs chi^(K) discrimination).
  Drive E: 13*f_0  K=13 / prime-13 coincidence; cycle-3 access
                   Was "Drive D" in prior build; renamed to E per refined grid.
                   Mesh-degraded; peak-rank + recurrence-structure readout.

NUMERICAL CAVEATS (LOAD-BEARING; SEE PRE-REGISTRATION)
======================================================
1. Mesh resolution at expected F_TRUE = 3-7 GHz (DX = 1.72 mm):
     Drive A (1x):  3-7  GHz, ~25-58 cells/lambda  -- excellent
     Drive B (4x): 12-28 GHz, ~6-15  cells/lambda  -- acceptable
     Drive C (7x): 21-49 GHz, ~3.6-8.3 cells/lambda -- DEGRADED, rank+structure only
     Drive D (8x): 24-56 GHz, ~3.1-7.3 cells/lambda -- DEGRADED, rank+structure only
     Drive E (13x):39-91 GHz, ~1.9-4.5 cells/lambda -- SEVERELY DEGRADED, rank+structure only

2. Nyquist: with SAMPLE_EVERY=1, post-sample fs ~ 305 GHz, Nyquist ~152 GHz.
   All drives stay safely below. Pre-flight skip-and-log if any (shape, drive)
   pair lands above Nyquist (defensive; F-discovery could yield outlier).

3. Drive-comb subtraction: built-in option. Default ON for Drives C/D/E
   (high-drive comb contamination probability); OFF for Drives A/B.
   Per project_drive_comb_subtraction_t18a_reversal.

4. Recurrence-structure SECONDARY readout (refined 2026-05-16). Peak rank
   alone can't distinguish ordinary chi^(K) nonlinear up-conversion (always
   yields some response at the drive multiplier) from K-nacci-recurrence
   cycle-promotion. Therefore for every drive (including the non-K control
   Drive B per [[feedback_intellectual_honesty_first]]) we additionally
   compute:
       (i) peak-spacing distribution in band [0.5*f_drive, 1.5*f_drive]
      (ii) consecutive-peak-ratio statistic vs predicted tau_K
                tau_8  ~= 1.9919   (dominant root of x^8  = sum_{i=1..7} x^{8-i})
                tau_13 ~= 1.99975  (dominant root of x^13 = sum_{i=1..12} x^{13-i})
                tau_7  ~= 1.98358  (dominant root of x^7  = sum_{i=1..6} x^{7-i})
                tau_4  ~= 1.92756  (dominant root of x^4  = sum_{i=1..3} x^{4-i})
     (iii) peak count in band (K-nacci predicts ~K modes)
   For Drive D: cycle-promotion signature = >=6 peaks, consecutive-ratio
       within +/-5% of tau_8.
   For Drive E: cycle-promotion signature = >=10 peaks, consecutive-ratio
       within +/-5% of tau_13.
   For Drive C: frustration-prime signature = abrupt structure at 7x (verdict
       comes from comparison vs Drive B baseline rather than tau_7 alone).
   For Drive B (4x, non-K control): expected NO clean recurrence ratio; peak
       spacing should be irregular or harmonic-comb-only. Establishes baseline.
   Verdict primary axis remains peak-rank; recurrence-structure is the
   cycle-promotion-vs-chi^(K) distinguishing secondary.

SWEEP GRID
==========
  3 shapes x 5 drives x 1 variant (2a) x 7 decoh = 105 configs.
  Decoh grid: [0.10, 0.14, 0.18, 0.22, 0.30, 0.38, 0.50] -- coarse-7 covering
  Stage 2's 21-point range. Sufficient for low/high-decoh majority classification.

  Expected wall: ~15-30 s/config (SAMPLE_EVERY=1, 2x of Stage 2's 7-15 s)
                 / 8 workers ~= 4-7 minutes total on BOX-1 (8 vCPU).

ENGINE
======
tpu_resim_engine_v2.EMFDTD3DMaterial -- byte-identical to Stage 2 / T-13 /
T-18B. Same cavity mask + noise drive + 3-port injection convention.

OUTPUT
======
Per-config files in OUTPUT_DIR (see DEFAULTS):
  fdtd_<id>_<topology>_drive<idx>_2a_decoh<dc>.json     config record
  derived_fingerprint_<id>_d<idx>_2a_dc<dc>.json        derived metrics
  npy_<id>_d<idx>_2a_dc<dc>/                            raw per-config bundle
      freqs.npy
      vert_field_E.npy   vert_field_H.npy
      vert_spec_E_complex.npy  vert_spec_H_complex.npy
      global_field_E_ez.npy   global_spec_E_ez_complex.npy
      stokes_S0.npy  stokes_S1.npy  stokes_S2.npy  stokes_S3.npy
      noise_drive.npy

PRE-REGISTERED VERDICTS (BINDING; refined 2026-05-16)
=====================================================
Non-K control Drive B (4*f_0) is the LOAD-BEARING falsifier of cycle-locking.
Signal at Drive B contaminates every other reading; document explicitly.

  V0. Orthodox-only / cycle-locking FALSIFIED.
        Mode-swap prevalence + harmonic-spectrum scale SMOOTHLY across
        1x -> 4x -> 7x -> 8x -> 13x; NO sharp threshold at K-Fibonacci or
        frustration-prime multipliers; harmonics follow (nN+/-1) per Neufeld
        2018; no recurrence-structure at K-multipliers above non-K controls.
        Synthetic-dim engineering may still be real; cycle-mapping fails.

  V1. Frustration-prime axis primary.
        Drive C (7x) shows abrupt structure; Drive D (8x) does NOT; Drive
        B (4x) does NOT. Frustration resolution is the operational axis;
        K-Fibonacci formalism is bookkeeping.

  V2. K-Fibonacci axis primary.
        Drive D (8x) shows abrupt structure WITH recurrence-structure
        signature (consecutive-ratio ~ tau_8 within +/-5%); Drive C (7x)
        does NOT; Drive B (4x) does NOT. K-formal is the operational
        axis; frustration primes are downstream consequence.

  V3. Both axes load-bearing  (STRONGEST TLT-supporting outcome).
        Drives C (7x) AND D (8x) both show abrupt structure; Drive B (4x)
        does NOT. Cycle-2 transition resolves BOTH operationally (prime 7)
        AND formally (K=8).

  V4. TLT empirically supported (combined).
        Drive E (13x) shows abrupt structure WITH recurrence-structure
        tau_13 signature AND one of the cycle-2 axes (C or D) shows signal
        AND Drive B (4x) does not. Frustration-prime locking {7,9,11,13}
        preferential vs orthodox (nN+/-1).

  V5. Counter / hypothesis falsified at this substrate.
        Drives C, D, E all show LESS response than Drives A, B (total field
        energy suppression). Off-resonance suppression dominates. Reroute
        to plasma-substrate Stage 2.5-bis.

  V6. Mixed / indeterminate.
        Outside V0-V5 decision regions. Open; document specific failure mode.

CLI
===
  python test_t19_v2_stage2_5_ter_drive_freq_scan.py --smoke
        # 1 config (id=8 Drive A decoh=0.30) ~ 15-30 s

  python test_t19_v2_stage2_5_ter_drive_freq_scan.py --workers 8
        # full 105-config sweep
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
from tpu_resim_engine_v2 import EMFDTD3DMaterial as EMFDTD3D  # noqa: F401

try:
    from scipy.spatial import Delaunay
    from scipy.signal import butter, lfilter
except ImportError as e:
    raise SystemExit(
        "Stage 2.5-ter requires scipy (Delaunay + signal.butter). Missing: "
        + repr(e))


# ============================================================================
# Scope -- 3 K=2 chambers spanning sphericity
# ============================================================================
PILOT_SHAPE_IDS = [8, 584, 17]
#   id=8    Pentagonal Bipyramid    sph=0.900  CN=7   harm={2,5,7}  (low-sph)
#   id=584  tetra_sp3_distorted     sph=0.923  CN=4   harm={2}      (mid-sph)
#   id=17   Cuboctahedron           sph=1.000  CN=12  harm={2,3}    (hi-sph)

# Drive conditions. drive_idx is preserved as the unique key in filenames so
# that any future merge with Stage 2 keeps cleanly separated drive contexts.
# (Stage 2's drive_idx 0/1/3 map to K=2/K=3/K=8 ratios; Stage 2.5-ter uses
# drive_idx 0/100/101/102/103 to avoid namespace collision.)
#
# Refined 2026-05-16: 5-drive grid (Drive B 2*f_0 from prior build dropped;
# Drives C 7x and D 8x added as the cycle-2 frustration-prime and K-Fibonacci
# probes respectively).
#
# kfib_target tells the recurrence-structure analyzer which tau_K to compare
# the consecutive-peak-ratio against (None = non-K control, no expected
# recurrence; expected NO clean ratio in baseline).
DRIVE_CONDITIONS = {
    "A": {
        "drive_idx": 0,
        "multiplier": 1.0,
        "comb_subtract_default": False,
        "kfib_target": None,
        "axis_role": "baseline_fundamental",
        "note": "Drive A = 1*f_0 (baseline; replicates Stage 2 K=2 fundamental)",
    },
    "B": {
        "drive_idx": 100,
        "multiplier": 4.0,
        "comb_subtract_default": False,
        "kfib_target": None,
        "axis_role": "non_K_non_prime_control",
        "note": ("Drive B = 4*f_0 (NON-K, NON-PRIME control; "
                 "load-bearing falsifier of cycle-locking)"),
    },
    "C": {
        "drive_idx": 101,
        "multiplier": 7.0,
        "comb_subtract_default": True,
        "kfib_target": 7,
        "axis_role": "frustration_prime_cycle2",
        "note": ("Drive C = 7*f_0 (frustration-prime, cycle-2 operational; "
                 "mesh DEGRADED -- rank+structure readout)"),
    },
    "D": {
        "drive_idx": 102,
        "multiplier": 8.0,
        "comb_subtract_default": True,
        "kfib_target": 8,
        "axis_role": "K_fibonacci_cycle2",
        "note": ("Drive D = 8*f_0 (K-Fibonacci formal, cycle-2 formal access; "
                 "mesh DEGRADED -- rank+structure readout)"),
    },
    "E": {
        "drive_idx": 103,
        "multiplier": 13.0,
        "comb_subtract_default": True,
        "kfib_target": 13,
        "axis_role": "kfib_prime_coincidence_cycle3",
        "note": ("Drive E = 13*f_0 (K=13 / prime-13 coincidence, cycle-3; "
                 "mesh SEVERELY DEGRADED -- rank+structure readout)"),
    },
}

VARIANTS = ["2a"]  # simple cavity only; Stage 2's 2b/2c out of scope

# 7-point coarse decoh grid covering Stage 2's [0.10, 0.50] range
DECOH_STEPS_FULL = [round(0.10 + 0.02 * i, 2) for i in range(21)]  # Stage 2 grid
# Coarse subset: indices [0, 2, 4, 6, 10, 14, 20] -> [0.10, 0.14, 0.18, 0.22, 0.30, 0.38, 0.50]
COARSE_DECOH_INDICES = [0, 2, 4, 6, 10, 14, 20]


# ============================================================================
# Grid / cavity constants (BYTE-IDENTICAL to Stage 2 except SAMPLE_EVERY)
# ============================================================================
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL_HEURISTIC = C_LIGHT / (4 * CAVITY_RADIUS_M)
F_DISCOVERY_CENTER = 2.2 * F_FUNDAMENTAL_HEURISTIC  # per gotcha_c_over_4r_heuristic_wrong

N_STEPS = 10000
TRANSIENT_SKIP = 1000
SAMPLE_EVERY = 1  # DIFFERS from Stage 2 (which uses 2) -- accommodates Drive D
N_DISCOVERY_STEPS = 800

# F_TRUE tabulated -- none of our 3 shapes are tabulated; F-discovery applies.
F_TRUE_TABULATED_HZ = {
    "Octahedron":   3.0442e9,
    "octahedron":   3.0442e9,
    "bicone":       2.7993e9,
    "prism_7fold":  3.0442e9,
    "prism_11fold": 3.0442e9,
    "prism_13fold": 3.0092e9,
}

# Output dirs
CIPHER_V12_ROOT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12"
)
OUTPUT_DIR_DEFAULT = os.path.join(CIPHER_V12_ROOT, "fdtd_results_t19_stage2_5_ter")
DB_PATH_DEFAULT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/"
    "geometric_master_database_extended_v2.json"
)


# ============================================================================
# Cavity outer-shell mask (BYTE-IDENTICAL to Stage 2 / T-13 / T-18B)
# ============================================================================

def make_cavity_mask(verts_raw, N=NX):
    if Delaunay is None:
        raise RuntimeError("scipy.spatial.Delaunay required")
    verts = np.asarray(verts_raw, dtype=float)
    if len(verts) < 4:
        return None, None, True
    norms = np.linalg.norm(verts, axis=1, keepdims=True)
    norms[norms < 1e-10] = 1.0
    verts_n = verts / norms.max() * 0.7
    centered = verts_n - verts_n.mean(axis=0)
    _, s, _ = np.linalg.svd(centered)
    coplanar = s[-1] < 1e-6
    try:
        if coplanar:
            rng = np.random.default_rng(42)
            verts_p = verts_n + rng.normal(0, 1e-3, verts_n.shape)
            d = Delaunay(verts_p)
        else:
            d = Delaunay(verts_n)
    except Exception:
        return None, None, coplanar
    axis = np.linspace(-1.0, 1.0, N, dtype=np.float32)
    X, Y, Z = np.meshgrid(axis, axis, axis, indexing='ij')
    pts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
    inside = d.find_simplex(pts) >= 0
    inner = inside.reshape(N, N, N)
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
    verts = np.asarray(verts_raw, dtype=float)
    norms = np.linalg.norm(verts, axis=1)
    nmax = norms.max() if len(norms) else 1.0
    if nmax < 1e-10:
        nmax = 1.0
    frac = 0.85
    c = N // 2
    positions = []
    for v in verts:
        pos = v / nmax * (N // 2) * 0.7 * frac
        ix = int(c + pos[0])
        iy = int(c + pos[1])
        iz = int(c + pos[2])
        ix = max(1, min(N - 2, ix))
        iy = max(1, min(N - 2, iy))
        iz = max(1, min(N - 2, iz))
        positions.append((ix, iy, iz))
    return positions


def outer_shell_drive_ports(verts_raw, N=NX):
    verts = np.asarray(verts_raw, dtype=float)
    if len(verts) == 0:
        c = N // 2
        return [(c, c, c)] * 3
    norms = np.linalg.norm(verts, axis=1)
    nmax = norms.max() if len(norms) else 1.0
    if nmax < 1e-10:
        nmax = 1.0
    frac = 0.95
    c = N // 2
    z_vals = verts[:, 2]
    apex_idx = int(np.argmax(z_vals))
    z_abs = np.abs(z_vals - np.median(z_vals))
    equatorial_order = np.argsort(z_abs)
    equatorial_order = [i for i in equatorial_order if i != apex_idx]
    if len(equatorial_order) >= 2:
        eq1 = equatorial_order[0]
        eq1_xy = verts[eq1, :2]
        best, best_d = equatorial_order[1], -1.0
        for i in equatorial_order[1:]:
            d = np.linalg.norm(verts[i, :2] - eq1_xy)
            if d > best_d:
                best_d = d
                best = i
        eq2 = best
        picks = [apex_idx, eq1, eq2]
    else:
        picks = [apex_idx]
        remaining = [i for i in range(len(verts)) if i != apex_idx]
        while len(picks) < 3 and remaining:
            best, best_d = remaining[0], -1.0
            for r in remaining:
                d = min(np.linalg.norm(verts[r] - verts[p]) for p in picks)
                if d > best_d:
                    best_d = d
                    best = r
            picks.append(best)
            remaining.remove(best)
        while len(picks) < 3:
            picks.append(picks[-1])
    ports = []
    for idx in picks:
        v = verts[idx]
        pos = v / nmax * (N // 2) * 0.7 * frac
        ix = int(c + pos[0])
        iy = int(c + pos[1])
        iz = int(c + pos[2])
        ix = max(1, min(N - 2, ix))
        iy = max(1, min(N - 2, iy))
        iz = max(1, min(N - 2, iz))
        ports.append((ix, iy, iz))
    return ports


def probe_positions_8(verts_raw, inner_mask, N=NX):
    c = N // 2
    probes = [(c, c, c)]
    vertex_probes = vertex_grid_positions(verts_raw, N=N)
    for vp in vertex_probes[:7]:
        if inner_mask is not None and 0 <= vp[0] < N and 0 <= vp[1] < N and 0 <= vp[2] < N:
            if inner_mask[vp]:
                probes.append(vp)
        else:
            probes.append(vp)
        if len(probes) >= 8:
            break
    fill_offsets = [
        (+8, 0, 0), (-8, 0, 0), (0, +8, 0), (0, -8, 0),
        (0, 0, +8), (0, 0, -8),
    ]
    for di, dj, dk in fill_offsets:
        if len(probes) >= 8:
            break
        p = (c + di, c + dj, c + dk)
        if inner_mask is None or inner_mask[p]:
            probes.append(p)
    while len(probes) < 8:
        probes.append((c, c, c))
    return probes[:8]


# ============================================================================
# Bandlimited noise drive (T-18B / Stage 2 pattern)
# ============================================================================

def make_bandlimited_noise(n_steps, dt, f_center_hz, bw_frac=0.10,
                           rms_amplitude=1.0, seed=0):
    rng = np.random.default_rng(seed)
    white = rng.normal(0.0, 1.0, size=n_steps).astype(np.float64)
    fs = 1.0 / dt
    f_lo = f_center_hz * (1.0 - bw_frac)
    f_hi = f_center_hz * (1.0 + bw_frac)
    nyq = 0.5 * fs
    wn = [f_lo / nyq, f_hi / nyq]
    if wn[1] >= 1.0 or wn[0] <= 0.0:
        raise ValueError(
            f"Bandpass cutoffs out of range: wn={wn}, fs={fs}, f_center={f_center_hz}")
    b, a = butter(4, wn, btype='bandpass')
    eta = lfilter(b, a, white)
    rms = float(np.sqrt(np.mean(eta ** 2)))
    if rms > 0:
        eta = eta * (rms_amplitude / rms)
    return eta.astype(np.float32)


# ============================================================================
# F_TRUE discovery
# ============================================================================

def discover_f_true_for_chamber(inner, wall, n_steps=N_DISCOVERY_STEPS):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    sim.set_conductor(wall)
    dt = sim.dt
    c = (NX // 2, NY // 2, NZ // 2)
    t0 = 20.0 * dt
    tau = 5.0 * dt
    n_samples = n_steps // SAMPLE_EVERY
    global_Ez = np.zeros(n_samples, dtype=np.float32)
    sample_idx = 0
    for step in range(n_steps):
        t = step * dt
        sig = math.exp(-((t - t0) ** 2) / (2.0 * tau ** 2))
        sim.Ez[c[0], c[1], c[2]] += sig
        sim.step()
        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            global_Ez[sample_idx] = sim.field_component_at(*c, component='z')
            sample_idx += 1
    fs = 1.0 / (SAMPLE_EVERY * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    spec = np.abs(np.fft.rfft(global_Ez * np.hanning(n_samples)))
    if len(spec) > 2:
        peak_idx = 1 + int(np.argmax(spec[1:]))
        return float(freqs[peak_idx]), float(spec[peak_idx])
    return float(F_DISCOVERY_CENTER), 0.0


def resolve_f_true_for_shape(entry, f_true_cache):
    topology = entry.get("topology", "")
    if topology in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[topology], "tabulated"
    name = entry.get("name", "")
    if name in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[name], "tabulated_by_name"
    shape_id = entry.get("id")
    if shape_id in f_true_cache:
        return f_true_cache[shape_id], "discovery_cached"
    vertices = entry.get("vertices", [])
    if len(vertices) < 4:
        return F_DISCOVERY_CENTER, "fallback_heuristic"
    inner, wall, _ = make_cavity_mask(vertices, N=NX)
    if inner is None or inner.sum() < 100:
        return F_DISCOVERY_CENTER, "fallback_heuristic"
    f_true, _ = discover_f_true_for_chamber(inner, wall)
    f_true_cache[shape_id] = f_true
    return f_true, "discovery_fresh"


# ============================================================================
# Spectrum / peak / Stokes helpers
# ============================================================================

def compute_stokes(spec_E):
    """Per-bin Stokes S0..S3 from complex spectrum (N_freq, 3).

    Identical to T-13 / Stage 1b consumer expectation:
      S0 = |Ex|^2 + |Ey|^2 + |Ez|^2
      S1 = |Ex|^2 - |Ey|^2
      S2 = 2 Re(Ex * conj(Ey))
      S3 = 2 Im(Ex * conj(Ey))
    """
    Ex = spec_E[:, 0]
    Ey = spec_E[:, 1]
    Ez = spec_E[:, 2]
    S0 = np.abs(Ex) ** 2 + np.abs(Ey) ** 2 + np.abs(Ez) ** 2
    S1 = np.abs(Ex) ** 2 - np.abs(Ey) ** 2
    S2 = 2.0 * np.real(Ex * np.conj(Ey))
    S3 = 2.0 * np.imag(Ex * np.conj(Ey))
    return {
        "S0": S0.astype(np.float32),
        "S1": S1.astype(np.float32),
        "S2": S2.astype(np.float32),
        "S3": S3.astype(np.float32),
    }


def build_drive_comb_mask(freqs, f_drive_hz, n_harmonics=20, half_width_bins=2):
    """Return BOOL mask where True = OFF-COMB (i.e., bin NOT near n*f_drive).

    Mirrors Stage 1b's drive-comb subtraction primitive.
    """
    if len(freqs) < 2:
        return np.ones_like(freqs, dtype=bool)
    bin_hz = float(freqs[1] - freqs[0])
    mask = np.ones_like(freqs, dtype=bool)
    for n in range(1, n_harmonics + 1):
        f_h = n * f_drive_hz
        if f_h > freqs[-1]:
            break
        b = int(round(f_h / bin_hz))
        lo = max(0, b - half_width_bins)
        hi = min(len(freqs), b + half_width_bins + 1)
        mask[lo:hi] = False
    return mask


def detect_peaks(spectrum_mag, freqs, n_peaks=10, min_separation_bins=3):
    mag = np.asarray(spectrum_mag, dtype=float)
    if len(mag) < 3:
        return []
    peaks = []
    for i in range(1, len(mag) - 1):
        if mag[i] > mag[i - 1] and mag[i] > mag[i + 1]:
            peaks.append((float(freqs[i]), float(mag[i]), i))
    peaks.sort(key=lambda p: -p[1])
    kept = []
    for f, m, idx in peaks:
        if all(abs(idx - k[2]) >= min_separation_bins for k in kept):
            kept.append((f, m, idx))
        if len(kept) >= n_peaks:
            break
    return [{"freq_hz": f, "magnitude": m, "bin": idx} for f, m, idx in kept]


def harmonic_orders_relative_to_f0(peaks, f_0_hz):
    """For each peak, compute its harmonic order = f_peak / f_0.

    Returns list of {peak_idx, freq_hz, order_real, order_int_nearest, magnitude}.
    The TLT vs orthodox discriminant is computed downstream from these orders.
    """
    if f_0_hz <= 0:
        return []
    out = []
    for pi, p in enumerate(peaks):
        order_real = p["freq_hz"] / f_0_hz
        order_int = int(round(order_real))
        out.append({
            "peak_rank": pi + 1,
            "freq_hz": p["freq_hz"],
            "bin": p["bin"],
            "magnitude": p["magnitude"],
            "order_real": float(order_real),
            "order_int_nearest": int(order_int),
            "abs_dev_from_int": float(abs(order_real - order_int)),
        })
    return out


def harmonic_locking_metrics(orders, tlt_set=(7, 9, 11, 13), tol=0.5):
    """Compute TLT vs orthodox harmonic-locking fractions.

    orders: output of harmonic_orders_relative_to_f0 (top-N peaks).
    tlt_set: frustration-prime orders {7,9,11,13} from the hypothesis.
    Orthodox set: ODD orders (linear-drive HHG selection -- the (nN+/-1)
    formulation collapses to "odd-only" for linear drive since N=2 axial
    symmetry under a linear drive). We compute fraction at each.

    A peak counts as "in set" if its nearest-int order is in the set AND
    abs_dev_from_int < tol.
    """
    if not orders:
        return {
            "tlt_set": list(tlt_set),
            "orthodox_set_label": "odd_integers",
            "n_peaks": 0,
            "frac_tlt": 0.0,
            "frac_orthodox_odd": 0.0,
            "frac_orthodox_3to13": 0.0,
            "tlt_minus_orthodox": 0.0,
            "peaks_in_tlt_set": [],
            "peaks_in_orthodox_set": [],
        }
    tlt_set_s = set(int(x) for x in tlt_set)
    in_tlt = []
    in_odd = []
    in_odd_3to13 = []  # restricted-comparison set (orders 3,5,7,9,11,13 only)
    for o in orders:
        if o["abs_dev_from_int"] >= tol:
            continue
        n = o["order_int_nearest"]
        if n in tlt_set_s:
            in_tlt.append(o["peak_rank"])
        if n >= 3 and n % 2 == 1:  # odd >= 3 (HHG ladder for linear drive)
            in_odd.append(o["peak_rank"])
        if n in (3, 5, 7, 9, 11, 13):
            in_odd_3to13.append(o["peak_rank"])
    n = len(orders)
    frac_tlt = len(in_tlt) / n
    frac_odd = len(in_odd) / n
    frac_odd_3to13 = len(in_odd_3to13) / n
    return {
        "tlt_set": list(tlt_set),
        "orthodox_set_label": "odd_integers_>=3 (HHG linear-drive ladder)",
        "n_peaks": n,
        "frac_tlt": frac_tlt,
        "frac_orthodox_odd": frac_odd,
        "frac_orthodox_3to13": frac_odd_3to13,
        "tlt_minus_orthodox": frac_tlt - frac_odd,
        "tlt_minus_orthodox_3to13": frac_tlt - frac_odd_3to13,
        "peaks_in_tlt_set": in_tlt,
        "peaks_in_orthodox_set": in_odd,
        "peaks_in_orthodox_3to13": in_odd_3to13,
    }


# ============================================================================
# K-nacci recurrence-structure secondary analysis (refined 2026-05-16)
# ============================================================================
#
# Distinguishes ordinary chi^(K) nonlinear up-conversion from K-nacci
# cycle-promotion. chi^(K) gives a single peak at the drive multiplier;
# cycle-promotion exhibits K-nacci recurrence structure -- a comb of peaks
# whose consecutive-frequency ratios approach the dominant root of
# x^K = sum_{i=1..K-1} x^{K-i}, denoted tau_K.

# Dominant K-nacci ratios (tau_K). Computed once.
#   tau_K = limit of a_{n+1}/a_n for a_n satisfying a_n = sum_{i=1..K} a_{n-i}.
TAU_K_TABLE = {
    2: 1.6180339887,   # golden ratio (Fibonacci)
    3: 1.8392867552,   # tribonacci
    4: 1.9275619754,   # tetranacci
    5: 1.9659482366,   # pentanacci
    6: 1.9835828435,   # hexanacci
    7: 1.9919641966,   # heptanacci
    8: 1.9960311598,   # octonacci
    9: 1.9980295875,
    10: 1.9990186327,
    11: 1.9995113187,
    12: 1.9997568856,
    13: 1.9998789214,
    14: 1.9999396930,
    15: 1.9999700452,
    20: 1.9999990463,
}


def recurrence_structure_metrics(freqs, spectrum_mag, f_drive_hz, kfib_target,
                                 band_lo_frac=0.5, band_hi_frac=1.5,
                                 min_separation_bins=2, ratio_tolerance=0.05):
    """Secondary recurrence-structure readout for K-nacci cycle-promotion.

    Per [[feedback_intellectual_honesty_first]] this analysis is applied to
    ALL drives (including the non-K control B) so the baseline noise floor
    is established alongside the K-multiplier signals; otherwise the test
    is biased.

    Parameters
    ----------
    freqs : 1d float array (Hz)
    spectrum_mag : 1d float array (same length)
        Drive-comb subtracted spectrum if comb_subtract_applied else raw.
    f_drive_hz : float
        The drive center frequency. Band of interest is [0.5 f_drive, 1.5 f_drive].
    kfib_target : int or None
        Expected K for the recurrence; None for non-K control drives
        (analysis still runs to establish baseline -- no expected ratio).
    band_lo_frac, band_hi_frac : float
        Band bounds as fractions of f_drive.
    min_separation_bins : int
        Local-maximum separation in bins.
    ratio_tolerance : float
        Relative tolerance for "consecutive-ratio matches tau_K".

    Returns
    -------
    dict with:
        - band_lo_hz, band_hi_hz
        - n_peaks_in_band
        - peak_freqs_hz (list)
        - peak_mags (list)
        - consecutive_ratios (list of f_{i+1}/f_i)
        - median_ratio (or None)
        - mean_ratio (or None)
        - tau_K_expected (or None)
        - ratio_match_to_tau_K (bool or None; median_ratio within +/-tol of tau_K)
        - ratio_residual_pct (or None)
        - cycle_promotion_signature (bool or None)
              True iff:
                kfib_target=8  : >=6 peaks AND ratio_match_to_tau_K
                kfib_target=13 : >=10 peaks AND ratio_match_to_tau_K
                kfib_target=7  : >=5 peaks AND ratio_match_to_tau_K
                kfib_target=4  : >=3 peaks AND ratio_match_to_tau_K
                None (control) : None
    """
    if f_drive_hz <= 0 or len(freqs) < 3 or len(spectrum_mag) != len(freqs):
        return {
            "band_lo_hz": 0.0, "band_hi_hz": 0.0,
            "n_peaks_in_band": 0,
            "peak_freqs_hz": [], "peak_mags": [],
            "consecutive_ratios": [],
            "median_ratio": None, "mean_ratio": None,
            "tau_K_expected": None,
            "ratio_match_to_tau_K": None,
            "ratio_residual_pct": None,
            "cycle_promotion_signature": None,
            "status": "skipped_invalid_input",
        }
    band_lo = band_lo_frac * f_drive_hz
    band_hi = band_hi_frac * f_drive_hz
    in_band = (freqs >= band_lo) & (freqs <= band_hi)
    band_idx = np.where(in_band)[0]
    if len(band_idx) < 3:
        return {
            "band_lo_hz": float(band_lo), "band_hi_hz": float(band_hi),
            "n_peaks_in_band": 0,
            "peak_freqs_hz": [], "peak_mags": [],
            "consecutive_ratios": [],
            "median_ratio": None, "mean_ratio": None,
            "tau_K_expected": (TAU_K_TABLE.get(kfib_target)
                               if kfib_target is not None else None),
            "ratio_match_to_tau_K": None,
            "ratio_residual_pct": None,
            "cycle_promotion_signature": None,
            "status": "band_too_narrow",
        }
    band_mag = spectrum_mag[band_idx]
    band_f = freqs[band_idx]
    # Local-max detection within the band
    peaks = []
    for i in range(1, len(band_mag) - 1):
        if band_mag[i] > band_mag[i - 1] and band_mag[i] > band_mag[i + 1]:
            peaks.append((float(band_f[i]), float(band_mag[i]), int(i)))
    peaks.sort(key=lambda p: p[0])  # sort by frequency for ratio calc
    # Apply min_separation_bins filter (in band-local index space)
    kept = []
    for p in peaks:
        if not kept or (p[2] - kept[-1][2]) >= min_separation_bins:
            kept.append(p)
    peak_freqs = [p[0] for p in kept]
    peak_mags = [p[1] for p in kept]
    n_pk = len(peak_freqs)
    # Consecutive-peak frequency ratios
    ratios = []
    for i in range(1, n_pk):
        if peak_freqs[i - 1] > 0:
            ratios.append(peak_freqs[i] / peak_freqs[i - 1])
    median_ratio = float(np.median(ratios)) if ratios else None
    mean_ratio = float(np.mean(ratios)) if ratios else None
    tau_expected = (TAU_K_TABLE.get(kfib_target)
                    if kfib_target is not None else None)
    ratio_match = None
    ratio_resid_pct = None
    if tau_expected is not None and median_ratio is not None:
        ratio_resid_pct = (median_ratio - tau_expected) / tau_expected * 100.0
        ratio_match = abs(ratio_resid_pct) <= ratio_tolerance * 100.0
    # Cycle-promotion gate
    promotion = None
    if kfib_target is not None:
        # K-specific peak-count threshold (~K modes; relaxed slightly)
        threshold = {7: 5, 8: 6, 13: 10, 4: 3}.get(kfib_target, max(3, kfib_target - 2))
        if ratio_match is True and n_pk >= threshold:
            promotion = True
        else:
            promotion = False
    return {
        "band_lo_hz": float(band_lo),
        "band_hi_hz": float(band_hi),
        "n_peaks_in_band": int(n_pk),
        "peak_freqs_hz": [float(x) for x in peak_freqs],
        "peak_mags": [float(x) for x in peak_mags],
        "consecutive_ratios": [float(r) for r in ratios],
        "median_ratio": median_ratio,
        "mean_ratio": mean_ratio,
        "tau_K_expected": tau_expected,
        "ratio_match_to_tau_K": ratio_match,
        "ratio_residual_pct": ratio_resid_pct,
        "ratio_tolerance_pct": float(ratio_tolerance * 100.0),
        "cycle_promotion_signature": promotion,
        "kfib_target": kfib_target,
        "status": "ok",
    }


def _atomic_save(path, arr):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.save(f, arr)
    os.rename(tmp, path)


def _atomic_write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.rename(tmp, path)


# ============================================================================
# Single-config FDTD run
# ============================================================================

def run_one(task):
    """task = (shape_id, entry, drive_label, drive_meta, variant,
              decoh_idx, decoh_value, f_true_hz, output_dir, seed,
              comb_subtract_flag)"""
    (shape_id, entry, drive_label, drive_meta, variant,
     decoh_idx, decoh_value, f_true_hz, output_dir, seed,
     comb_subtract_flag) = task

    name = entry.get("name", f"shape_{shape_id}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", len(entry.get("vertices", [])))
    vertices = entry.get("vertices", [])
    drive_idx = drive_meta["drive_idx"]

    fname = (f"fdtd_{shape_id:04d}_{topology}_"
             f"drive{drive_idx}_{variant}_decoh{decoh_idx:02d}.json")
    fpath = os.path.join(output_dir, fname)
    if os.path.exists(fpath):
        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "cached"}

    if len(vertices) < 4:
        result = {
            "id": shape_id, "name": name, "topology": topology,
            "drive_label": drive_label, "variant": variant,
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "status": "skip", "reason": "<4 vertices",
        }
        _atomic_write_json(fpath, result)
        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "skip"}

    t0 = time.time()
    try:
        inner, wall, was_coplanar = make_cavity_mask(vertices, N=NX)
        if inner is None or inner.sum() < 100:
            result = {
                "id": shape_id, "name": name, "topology": topology,
                "drive_label": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "decoh": decoh_value,
                "status": "skip", "reason": "cavity_too_small",
            }
            _atomic_write_json(fpath, result)
            return {"id": shape_id, "drive": drive_label, "variant": variant,
                    "decoh_idx": decoh_idx, "status": "skip"}

        # Variant 2a only: wall is the sole conductor mask.
        combined_conductor = wall
        inner_after_phc = inner

        sim = EMFDTD3D(NX, NY, NZ, DX)
        sim.set_conductor(combined_conductor)
        dt = sim.dt
        duty = 1.0 - decoh_value

        # Drive frequency = multiplier * F_TRUE
        f_drive = drive_meta["multiplier"] * f_true_hz

        # Pre-flight Nyquist check at the actual dt (per-shape because dt
        # depends on cavity but is constant across configs in practice).
        fs_post = 1.0 / (SAMPLE_EVERY * dt)
        f_nyq = 0.5 * fs_post
        if f_drive > f_nyq:
            # Drive itself above Nyquist -- legitimately blocking. Mark and skip.
            result = {
                "id": shape_id, "name": name, "topology": topology,
                "drive_label": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "decoh": decoh_value,
                "status": "skip", "reason": "drive_above_nyquist",
                "f_drive_hz": float(f_drive),
                "f_nyquist_hz": float(f_nyq),
                "f_true_hz": float(f_true_hz),
                "multiplier": float(drive_meta["multiplier"]),
            }
            _atomic_write_json(fpath, result)
            return {"id": shape_id, "drive": drive_label, "variant": variant,
                    "decoh_idx": decoh_idx, "status": "skip"}

        # Bandlimited noise drive at f_drive +/- 10%
        noise_drive = make_bandlimited_noise(
            N_STEPS, dt, f_center_hz=f_drive, bw_frac=0.10,
            rms_amplitude=1.0, seed=seed)

        # 3 photon entry ports + 8 sensor probes
        entry_ports = outer_shell_drive_ports(vertices, N=NX)
        probes = probe_positions_8(vertices, inner_after_phc, N=NX)
        n_probes = len(probes)

        n_samples = N_STEPS // SAMPLE_EVERY
        vert_E = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        vert_H = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        global_Ez = np.zeros(n_samples, dtype=np.float32)
        sample_idx = 0
        c_center = (NX // 2, NY // 2, NZ // 2)

        for step in range(N_STEPS):
            t = step * dt
            sig = noise_drive[step]
            if duty < 1.0:
                cycle_t = (t * f_drive) % 1.0
                if cycle_t > duty:
                    sig = 0.0
            for (px, py, pz) in entry_ports:
                sim.Ez[px, py, pz] += sig
                for di in range(-1, 2):
                    for dj in range(-1, 2):
                        for dk in range(-1, 2):
                            if di == 0 and dj == 0 and dk == 0:
                                continue
                            ii, jj, kk = px + di, py + dj, pz + dk
                            if 0 <= ii < NX and 0 <= jj < NY and 0 <= kk < NZ:
                                sim.Ez[ii, jj, kk] += sig * 0.5 * math.exp(
                                    -(di * di + dj * dj + dk * dk) / 2.0)
            sim.step()

            if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
                global_Ez[sample_idx] = sim.field_component_at(
                    *c_center, component='z')
                for i, p in enumerate(probes):
                    ex, ey, ez = sim.field_vector_at(*p)
                    hx, hy, hz = sim.field_h_vector_at(*p)
                    vert_E[i, sample_idx, 0] = ex
                    vert_E[i, sample_idx, 1] = ey
                    vert_E[i, sample_idx, 2] = ez
                    vert_H[i, sample_idx, 0] = hx
                    vert_H[i, sample_idx, 1] = hy
                    vert_H[i, sample_idx, 2] = hz
                sample_idx += 1

        # Transient skip
        transient_samples = TRANSIENT_SKIP // SAMPLE_EVERY
        post_global_Ez = global_Ez[transient_samples:]
        post_vert_E = vert_E[:, transient_samples:, :]
        post_vert_H = vert_H[:, transient_samples:, :]
        post_n = len(post_global_Ez)
        w = np.hanning(post_n).astype(np.float32)

        fs = 1.0 / (SAMPLE_EVERY * dt)
        freqs = np.fft.rfftfreq(post_n, d=1.0 / fs).astype(np.float32)
        n_freq = len(freqs)

        vert_spec_E = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        vert_spec_H = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        for i in range(n_probes):
            for k in range(3):
                vert_spec_E[i, :, k] = np.fft.rfft(post_vert_E[i, :, k] * w)
                vert_spec_H[i, :, k] = np.fft.rfft(post_vert_H[i, :, k] * w)
        global_spec_Ez = np.fft.rfft(post_global_Ez * w).astype(np.complex64)
        global_spec_mag = np.abs(global_spec_Ez).astype(np.float32)

        # Accumulated Stokes across probes (T-13 / Stage 1b convention)
        S_accum = {"S0": None, "S1": None, "S2": None, "S3": None}
        for i in range(n_probes):
            st = compute_stokes(vert_spec_E[i])
            for k in S_accum:
                if S_accum[k] is None:
                    S_accum[k] = st[k].copy()
                else:
                    S_accum[k] += st[k]

        # Settling diagnostic
        half = post_n // 2
        if half > 8:
            spec_h1 = np.abs(np.fft.rfft(
                post_global_Ez[:half] * np.hanning(half)))
            spec_h2 = np.abs(np.fft.rfft(
                post_global_Ez[half:] * np.hanning(post_n - half)))
            min_len = min(len(spec_h1), len(spec_h2))
            spec_h1 = spec_h1[:min_len]
            spec_h2 = spec_h2[:min_len]
            if spec_h1.std() > 0 and spec_h2.std() > 0:
                settling_r = float(np.corrcoef(spec_h1, spec_h2)[0, 1])
            else:
                settling_r = 0.0
        else:
            settling_r = 0.0

        # Top-10 peaks for harmonic-order analysis
        # Build comb mask (whether we apply it or not depends on comb_subtract_flag)
        comb_offcomb = build_drive_comb_mask(freqs, f_drive, n_harmonics=20,
                                             half_width_bins=2)
        if comb_subtract_flag:
            spec_for_peaks = global_spec_mag.copy()
            spec_for_peaks[~comb_offcomb] = 0.0
        else:
            spec_for_peaks = global_spec_mag

        peaks_top10 = detect_peaks(spec_for_peaks, freqs, n_peaks=10,
                                   min_separation_bins=3)
        orders = harmonic_orders_relative_to_f0(peaks_top10, f_true_hz)
        harm_locking = harmonic_locking_metrics(orders)

        # Secondary readout: K-nacci recurrence-structure (refined 2026-05-16).
        # Applied UNIFORMLY to every drive (including non-K control Drive B)
        # per [[feedback_intellectual_honesty_first]] so the baseline noise
        # is established alongside K-multiplier signals.
        kfib_target = drive_meta.get("kfib_target", None)
        recurrence_structure = recurrence_structure_metrics(
            freqs, spec_for_peaks, f_drive_hz=f_drive,
            kfib_target=kfib_target,
            band_lo_frac=0.5, band_hi_frac=1.5,
            min_separation_bins=2, ratio_tolerance=0.05)

        # Total field energy (proxy for Verdict V5 suppression check)
        total_field_energy = float(np.sum(post_global_Ez ** 2))

        # Persist npy bundle
        npy_dir = os.path.join(
            output_dir,
            f"npy_{shape_id:04d}_d{drive_idx}_{variant}_dc{decoh_idx:02d}")
        os.makedirs(npy_dir, exist_ok=True)
        _atomic_save(os.path.join(npy_dir, "freqs.npy"), freqs)
        _atomic_save(os.path.join(npy_dir, "vert_field_E.npy"),
                     post_vert_E.astype(np.float32))
        _atomic_save(os.path.join(npy_dir, "vert_field_H.npy"),
                     post_vert_H.astype(np.float32))
        _atomic_save(os.path.join(npy_dir, "vert_spec_E_complex.npy"),
                     vert_spec_E)
        _atomic_save(os.path.join(npy_dir, "vert_spec_H_complex.npy"),
                     vert_spec_H)
        _atomic_save(os.path.join(npy_dir, "global_field_E_ez.npy"),
                     post_global_Ez)
        _atomic_save(os.path.join(npy_dir, "global_spec_E_ez_complex.npy"),
                     global_spec_Ez)
        _atomic_save(os.path.join(npy_dir, "stokes_S0.npy"), S_accum["S0"])
        _atomic_save(os.path.join(npy_dir, "stokes_S1.npy"), S_accum["S1"])
        _atomic_save(os.path.join(npy_dir, "stokes_S2.npy"), S_accum["S2"])
        _atomic_save(os.path.join(npy_dir, "stokes_S3.npy"), S_accum["S3"])
        _atomic_save(os.path.join(npy_dir, "noise_drive.npy"), noise_drive)

        derived = {
            "id": shape_id, "topology": topology,
            "drive_label": drive_label, "drive_idx": drive_idx,
            "drive_multiplier": float(drive_meta["multiplier"]),
            "axis_role": drive_meta.get("axis_role"),
            "kfib_target": drive_meta.get("kfib_target"),
            "variant": variant,
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "f_true_hz": float(f_true_hz),
            "f_drive_hz": float(f_drive),
            "f_nyquist_hz": float(f_nyq),
            "comb_subtract_applied": bool(comb_subtract_flag),
            "n_entry_ports": len(entry_ports),
            "n_probes": n_probes,
            "n_rod_cells": 0,
            "settling_r_two_halves": settling_r,
            "peaks_top10": peaks_top10,
            "harmonic_orders": orders,
            "harmonic_locking_metrics": harm_locking,
            "recurrence_structure_metrics": recurrence_structure,
            "total_field_energy": total_field_energy,
            "n_freq": int(n_freq),
            "freq_resolution_hz": (float(freqs[1] - freqs[0])
                                   if len(freqs) > 1 else 0.0),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        }
        derived_path = os.path.join(
            output_dir,
            f"derived_fingerprint_{shape_id:04d}_d{drive_idx}_{variant}_dc{decoh_idx:02d}.json")
        _atomic_write_json(derived_path, derived)

        elapsed = time.time() - t0

        result = {
            "id": shape_id, "name": name, "topology": topology,
            "N_verts": int(N_verts),
            "family": entry.get("family"),
            "dimension": entry.get("dimension"),
            "sphericity": entry.get("sphericity"),
            "harmonics": entry.get("harmonics"),
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "drive_label": drive_label, "drive_idx": drive_idx,
            "drive_multiplier": float(drive_meta["multiplier"]),
            "axis_role": drive_meta.get("axis_role"),
            "kfib_target": drive_meta.get("kfib_target"),
            "variant": variant,
            "f_true_hz": float(f_true_hz),
            "f_drive_hz": float(f_drive),
            "f_nyquist_hz": float(f_nyq),
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "duty": float(duty),
            "grid": NX,
            "cavity_radius_m": CAVITY_RADIUS_M, "dx_m": DX,
            "dt_s": float(dt),
            "n_steps": N_STEPS,
            "transient_skip_steps": TRANSIENT_SKIP,
            "sample_every": SAMPLE_EVERY,
            "n_samples_post_transient": int(post_n),
            "coplanar_fix": bool(was_coplanar),
            "cavity_cells_total": int(inner.sum()),
            "comb_subtract_applied": bool(comb_subtract_flag),
            "n_entry_ports": len(entry_ports),
            "entry_ports": [list(p) for p in entry_ports],
            "n_probes": n_probes,
            "probe_positions": [list(p) for p in probes],
            "settling_r_two_halves": float(settling_r),
            "noise_seed": int(seed),
            "npy_bundle": os.path.basename(npy_dir),
            "derived_fingerprint": os.path.basename(derived_path),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "test_id": "T-19_v2_Stage2_5_ter",
            "axis_note": (
                "T-19 v2 Stage 2.5-ter (refined 2026-05-16): drive-frequency "
                "scan on K=2 simple cavities. 5 drives: "
                "A=1*f_0 / B=4*f_0 (non-K control) / C=7*f_0 (frust-prime "
                "cycle-2) / D=8*f_0 (K-Fib cycle-2) / E=13*f_0 (K=13/prime-13 "
                "cycle-3). Variant 2a only. SAMPLE_EVERY=1 so post-sample "
                "Nyquist ~152 GHz (all drives safe). Drives C/D/E mesh "
                "DEGRADED at high F_TRUE -- interpret on PEAK RANK + "
                "RECURRENCE-STRUCTURE (tau_K consecutive-ratio), not "
                "magnitude. Recurrence-structure also applied to non-K "
                "Drive B for baseline per intellectual-honesty-first. "
                "Pre-registered: tests/test_t19_v2_stage2_5_ter_description.md"),
        }
        _atomic_write_json(fpath, result)

        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "ok",
                "elapsed": round(elapsed, 1),
                "settling_r": round(settling_r, 3),
                "f_drive_GHz": round(f_drive / 1e9, 2),
                "n_tlt": int(harm_locking["frac_tlt"] * harm_locking["n_peaks"]),
                "n_odd": int(harm_locking["frac_orthodox_odd"] * harm_locking["n_peaks"]),
                "rec_npk": int(recurrence_structure.get("n_peaks_in_band", 0) or 0),
                "rec_promo": recurrence_structure.get("cycle_promotion_signature"),
                "cells": int(inner.sum()), "n_probes": n_probes}

    except Exception as e:
        import traceback
        err = {"id": shape_id, "name": name, "drive": drive_label,
               "variant": variant, "decoh_idx": decoh_idx,
               "status": "error", "reason": f"{e!r}",
               "traceback": traceback.format_exc()[:1200]}
        _atomic_write_json(fpath, {**err, "topology": topology})
        return err


# ============================================================================
# Driver
# ============================================================================

def load_database(path):
    with open(path) as f:
        return json.load(f)


def build_tasks(database, ids, drives, decoh_indices, output_dir, f_true_cache):
    tasks = []
    f_true_log = {}
    db_by_id = {d.get("id"): d for d in database}
    for shape_id in ids:
        if shape_id not in db_by_id:
            print(f"  WARN: shape_id {shape_id} not in DB; skipping",
                  flush=True)
            continue
        entry = db_by_id[shape_id]
        f_true, source = resolve_f_true_for_shape(entry, f_true_cache)
        f_true_log[shape_id] = {
            "topology": entry.get("topology"),
            "name": entry.get("name"),
            "sphericity": entry.get("sphericity"),
            "harmonics": entry.get("harmonics"),
            "f_true_hz": f_true,
            "source": source,
        }
        print(f"  shape_id={shape_id} topology={entry.get('topology')} "
              f"sph={entry.get('sphericity'):.3f} "
              f"f_true={f_true/1e9:.3f} GHz [{source}]", flush=True)
        for drive_label in drives:
            drive_meta = DRIVE_CONDITIONS[drive_label]
            for dc_idx in decoh_indices:
                seed = hash((shape_id, drive_label, dc_idx)) & 0x7FFFFFFF
                tasks.append((
                    shape_id, entry, drive_label, drive_meta, "2a",
                    dc_idx, DECOH_STEPS_FULL[dc_idx], f_true, output_dir, seed,
                    drive_meta["comb_subtract_default"],
                ))
    log_path = os.path.join(output_dir, "f_true_per_shape.json")
    _atomic_write_json(log_path, f_true_log)
    return tasks


def parse_ids(spec):
    if spec is None or spec == "all":
        return list(PILOT_SHAPE_IDS)
    out = []
    for tok in spec.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if ".." in tok:
            a, b = tok.split("..", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(tok))
    return out


def parse_drives(spec):
    if spec is None or spec == "all":
        return list(DRIVE_CONDITIONS.keys())
    parts = [s.strip() for s in spec.split(",") if s.strip()]
    for p in parts:
        if p not in DRIVE_CONDITIONS:
            raise SystemExit(
                f"unknown drive {p!r}; must be subset of {list(DRIVE_CONDITIONS)}")
    return parts


def main():
    ap = argparse.ArgumentParser(
        description="T-19 v2 Stage 2.5-ter drive-frequency scan producer")
    ap.add_argument("--db", default=DB_PATH_DEFAULT)
    ap.add_argument("--out", default=OUTPUT_DIR_DEFAULT)
    ap.add_argument("--workers", type=int, default=8,
                    help="parallel worker count (BOX-1: 8 cores)")
    ap.add_argument("--shapes", default=None,
                    help=f"comma/range ids (default: {PILOT_SHAPE_IDS})")
    ap.add_argument("--drives", default=None,
                    help=f"subset of {list(DRIVE_CONDITIONS)} (default: all)")
    ap.add_argument("--decoh-indices", default=None,
                    help=f"comma decoh indices (default: coarse-7 {COARSE_DECOH_INDICES})")
    ap.add_argument("--smoke", action="store_true",
                    help="1 config (shape=8, Drive A, decoh=0.30)")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    database = load_database(args.db)
    f_true_cache = {}

    ids = parse_ids(args.shapes)
    drives = parse_drives(args.drives)
    if args.decoh_indices is None:
        decoh_indices = list(COARSE_DECOH_INDICES)
    else:
        decoh_indices = [int(x) for x in args.decoh_indices.split(",")]

    if args.smoke:
        smoke_id = ids[0] if ids else 8
        db_by_id = {d.get("id"): d for d in database}
        if smoke_id not in db_by_id:
            raise SystemExit(f"smoke shape id {smoke_id} not in DB")
        entry = db_by_id[smoke_id]
        f_true, source = resolve_f_true_for_shape(entry, f_true_cache)
        smoke_drive = drives[0]
        smoke_dc_idx = 10  # decoh=0.30 (in the COARSE_DECOH_INDICES set)
        print(f"=== T-19 v2 Stage 2.5-ter SMOKE ===")
        print(f"  shape_id     : {smoke_id} ({entry.get('topology')})")
        print(f"  drive        : {smoke_drive} (mult={DRIVE_CONDITIONS[smoke_drive]['multiplier']})")
        print(f"  variant      : 2a")
        print(f"  f_true       : {f_true/1e9:.3f} GHz ({source})")
        f_drv = DRIVE_CONDITIONS[smoke_drive]['multiplier'] * f_true
        print(f"  f_drive      : {f_drv/1e9:.3f} GHz")
        print(f"  decoh_idx    : {smoke_dc_idx} (decoh={DECOH_STEPS_FULL[smoke_dc_idx]})")
        print(f"  grid         : {NX}^3, n_steps={N_STEPS}, sample_every={SAMPLE_EVERY}")
        print(f"  output_dir   : {args.out}")
        seed = hash((smoke_id, smoke_drive, smoke_dc_idx)) & 0x7FFFFFFF
        task = (smoke_id, entry, smoke_drive, DRIVE_CONDITIONS[smoke_drive],
                "2a", smoke_dc_idx, DECOH_STEPS_FULL[smoke_dc_idx],
                f_true, args.out, seed,
                DRIVE_CONDITIONS[smoke_drive]["comb_subtract_default"])
        t0 = time.time()
        r = run_one(task)
        el = time.time() - t0
        print(f"=== SMOKE RESULT ===")
        print(json.dumps(r, indent=2))
        print(f"  wall time: {el:.1f} s")
        if r.get("status") == "ok":
            total_configs = len(ids) * len(drives) * len(decoh_indices)
            est_total = el * total_configs / max(args.workers, 1)
            print(f"  est full sweep ({total_configs} configs, "
                  f"{args.workers} workers): {est_total/60:.1f} min "
                  f"({est_total/3600:.2f} h)")
        return

    print(f"=== T-19 v2 STAGE 2.5-ter SWEEP ===")
    print(f"  Database     : {args.db}")
    print(f"  Output dir   : {args.out}")
    print(f"  Shapes       : {ids}")
    print(f"  Drives       : {drives}")
    print(f"  Variants     : ['2a']  (simple cavity only)")
    print(f"  Decoh indices: {decoh_indices} "
          f"({[DECOH_STEPS_FULL[i] for i in decoh_indices]})")
    print(f"  Workers      : {args.workers}")
    print(f"  Engine       : tpu_resim_engine_v2.EMFDTD3DMaterial")
    print(f"  Grid         : {NX}^3, n_steps={N_STEPS}, "
          f"sample_every={SAMPLE_EVERY}, transient_skip={TRANSIENT_SKIP}")
    print(f"  Drive grid   : A=1x baseline | B=4x non-K control | "
          f"C=7x frust-prime cyc2 | D=8x K-Fib cyc2 | E=13x cyc3")
    print(f"  Caveat       : Drives C/D/E mesh DEGRADED -- verdict on PEAK "
          f"RANK + tau_K recurrence-structure (not magnitude)")
    print(f"\n  --- F_TRUE per shape ---", flush=True)

    tasks = build_tasks(database, ids, drives, decoh_indices, args.out,
                        f_true_cache)
    print(f"\n  Total tasks  : {len(tasks)}", flush=True)
    print()

    t0 = time.time()
    counts = {"ok": 0, "cached": 0, "skip": 0, "error": 0}
    if args.workers == 1:
        for r in map(run_one, tasks):
            s = r.get("status", "unknown")
            counts[s] = counts.get(s, 0) + 1
            print(f"  {r}", flush=True)
    else:
        with Pool(args.workers) as pool:
            for i, r in enumerate(pool.imap_unordered(run_one, tasks)):
                s = r.get("status", "unknown")
                counts[s] = counts.get(s, 0) + 1
                el = time.time() - t0
                eta_s = el / max(i + 1, 1) * (len(tasks) - i - 1)
                if (i + 1) % 4 == 0 or i < 4 or s == "error":
                    print(f"  [{i+1:3d}/{len(tasks)}] "
                          f"id={r.get('id','?')} "
                          f"drv={r.get('drive','?')} "
                          f"f_drv={r.get('f_drive_GHz','?')}GHz "
                          f"dc={r.get('decoh_idx','?')} "
                          f"status={s} "
                          f"el={r.get('elapsed','?')}s "
                          f"r={r.get('settling_r','?')} "
                          f"nTLT={r.get('n_tlt','?')} nOdd={r.get('n_odd','?')} "
                          f"rNPk={r.get('rec_npk','?')} "
                          f"rPromo={r.get('rec_promo','?')} "
                          f"eta~{eta_s/60:.1f}min", flush=True)

    el = time.time() - t0
    print()
    print(f"=== DONE in {el:.0f}s ({el/60:.1f}min)  counts={counts} ===")


if __name__ == "__main__":
    main()
