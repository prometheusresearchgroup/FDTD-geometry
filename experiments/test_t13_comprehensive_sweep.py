"""T-13 comprehensive Layer-1 single-shape saturation sweep.

Pre-registered description: see
    `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
     tests/test_t13_description.md`
(written 2026-05-15 before launch).

Scope:
  600 distinct meshes (geometric_master_database_extended_v2.json, id-keyed)
  x 4 drive contexts (3D base, 4D K=3, 5D K=5, 6D K=8)
  x 21 decoherence steps (0.10, 0.12, ..., 0.50)
  = 50,400 configs
  ~3.5 days BOX-1 + BOX-2 parallel (16 workers each).

Phase-preserving probes via tpu_resim_engine_v2.EMFDTD3DMaterial:
    field_vector_at  -> (Ex, Ey, Ez)
    field_h_vector_at -> (Hx, Hy, Hz)
    poynting_vector_at -> (Sx, Sy, Sz)

This producer SUPERSEDES test_polyhedral_5d_k5_drive.py and
test_polyhedral_6d_k8_drive.py for the T-13 single-shape sweep.
Cavity-mask + probe-placement logic is copied from those producers
(0.7 grid-radius normalization, Delaunay containment, 0.85 fractional
probe placement). Do NOT modify; if cavity logic needs to change,
land it in a separate test_t16_* producer.

CLI:
  python test_t13_comprehensive_sweep.py --smoke
        # 1 shape x 1 drive x 1 decoh (~30 s on tetrahedron, 128^3 grid)
  python test_t13_comprehensive_sweep.py --ids 0..299 --workers 16
        # BOX-1 slice (ids 0..299), 16 workers
  python test_t13_comprehensive_sweep.py --ids 300..599 --workers 16
        # BOX-2 slice
  python test_t13_comprehensive_sweep.py --drives 3D,4D
        # subset of drive contexts (any combination of {3D,4D,5D,6D})

Output (per-config):
  cipher_v12/fdtd_results_t13/
    fdtd_<id:04d>_<topology>_drive<D>_decoh<DC:02d>.json   -- meta
    npy_<id:04d>_d<D>_dc<DC:02d>/
        vert_field_E.npy            (N_verts, N_samples, 3)  float32
        vert_field_H.npy            (N_verts, N_samples, 3)  float32
        vert_spec_E_complex.npy     (N_verts, N_freq, 3)     complex64
        vert_spec_H_complex.npy     (N_verts, N_freq, 3)     complex64
        global_field_E_ez.npy       (N_samples,)             float32
        freqs.npy                   (N_freq,)                float32
    derived_fingerprint_<id:04d>_d<D>_dc<DC:02d>.json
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
except ImportError:
    Delaunay = None


# ============================================================================
# Constants -- T-13 sweep axes
# ============================================================================
# Drive context table per R-14 findings (knacci_rg_flow_results.json) and
# user 2026-05-15 directive: use K-nacci ladder for all 4 drive contexts.
# This makes the 4 drive contexts directly map to the K-nacci meta-cycle
# scale ladder (cell K=2, cluster K=3, region K=5, device K=8) and aligns
# with the spiral metric (R-12) and Test V K-nacci constant drive sweep.
#
# Previous 4D drive convention (ratio=1.500, empirical) DEPRECATED in
# favor of tau_3 per user 2026-05-15 confirmation.
DRIVE_CONTEXTS = {
    "3D": {
        "drive_idx": 0,
        "K": 2,
        "ratio": 1.000,
        "note": "K=2 baseline: natural cavity mode, no boost (also tau_2 = phi ratio not used here -- baseline is unit drive)",
    },
    "4D": {
        "drive_idx": 1,
        "K": 3,
        "ratio": 1.839286755214161,
        "note": "K=3 drive (tau_3, tribonacci, 16 digits from R-14)",
    },
    "5D": {
        "drive_idx": 2,
        "K": 5,
        "ratio": 1.965948236645485,
        "note": "K=5 drive (tau_5, pentanacci, 16 digits from R-14)",
    },
    "6D": {
        "drive_idx": 3,
        "K": 8,
        "ratio": 1.996031179735415,
        "note": "K=8 drive (tau_8, octonacci, 16 digits from R-14)",
    },
}

DECOH_STEPS = [round(0.10 + 0.02 * i, 2) for i in range(21)]
assert len(DECOH_STEPS) == 21
assert abs(DECOH_STEPS[-1] - 0.50) < 1e-9

# Grid / cavity per T-13 description
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2  # matches existing producer convention
F_FUNDAMENTAL_HEURISTIC = C_LIGHT / (4 * CAVITY_RADIUS_M)
# NOTE on F_FUNDAMENTAL: per gotcha_c_over_4r_heuristic_wrong, the c/(4R)
# heuristic underestimates the true closed-cavity TM010 by ~2.2x. The drive
# frequency we inject is heuristic * drive_ratio; downstream analysis should
# re-anchor to F_TRUE from cavity_eigenfrequencies.json when available.
# (We don't gate the producer on F_TRUE because the lookup is incomplete --
# only 5 shapes pre-tabulated. Heuristic drive still excites the cavity;
# spectrum analysis recovers true peaks.)

N_STEPS = 3000
SAMPLE_EVERY = 2  # 1500 samples per probe per config
# Per the T-13 description, storage budget = ~200KB/config. With 128^3 +
# 6 components x 1500 samples float32 x ~12 probes ~= 432KB raw. Downsample
# the time-domain arrays to N_STEPS/4 = 750 samples (every 4th step out of
# the 1500 already-sampled buffer) for storage. Full complex FFT is kept.
TIME_DOWNSAMPLE_TO = (N_STEPS // SAMPLE_EVERY) // 2  # 750 samples persisted

# Output dir
CIPHER_V12_ROOT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12"
)
OUTPUT_DIR_DEFAULT = os.path.join(CIPHER_V12_ROOT, "fdtd_results_t13")
DB_PATH_DEFAULT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/"
    "geometric_master_database_extended_v2.json"
)

# Non-convex topologies that the current convex-hull builder can NOT
# represent (would inscribe a convex hull around the spikes, destroying
# the star geometry). Listed in T-13 description P1; skip with explicit
# status "skip_non_convex" until T-16 non-convex builder lands.
NON_CONVEX_TOPOLOGIES = {
    "stellated_octahedron",
    "pentagrammic_star",
    "star_7fold",
    "star_9fold",
    "star_11fold",
    "star_13fold",
}


# ============================================================================
# Cavity mask construction -- copied from test_polyhedral_5d_k5_drive.py
# (so behaviour is byte-identical to the existing producers)
# ============================================================================

def make_cavity_mask(verts_raw, N=NX):
    """Build a 3D PEC wall mask from convex hull of vertices.

    Returns (inner_mask, wall_mask, was_coplanar).
    """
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
    """Map vertex positions to grid indices at 0.85 of cavity-radius."""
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


# ============================================================================
# Derived fingerprint -- peak detection + Stokes params + Poynting magnitude
# ============================================================================

def detect_peaks(spectrum_mag, freqs, n_peaks=5, min_separation_bins=3):
    """Simple local-max peak detection on a 1D magnitude spectrum."""
    mag = np.asarray(spectrum_mag, dtype=float)
    if len(mag) < 3:
        return []
    peaks = []
    for i in range(1, len(mag) - 1):
        if mag[i] > mag[i - 1] and mag[i] > mag[i + 1]:
            peaks.append((float(freqs[i]), float(mag[i]), i))
    # Sort descending by magnitude
    peaks.sort(key=lambda p: -p[1])
    # Enforce minimum separation
    kept = []
    for f, m, idx in peaks:
        if all(abs(idx - k[2]) >= min_separation_bins for k in kept):
            kept.append((f, m, idx))
        if len(kept) >= n_peaks:
            break
    return [{"freq_hz": f, "magnitude": m, "bin": idx} for f, m, idx in kept]


def compute_stokes(spec_E):
    """Compute per-bin Stokes S0..S3 from complex spectrum (N_freq, 3).

    Returns dict with arrays of len N_freq.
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


def compute_poynting_magnitude_per_bin(spec_E, spec_H):
    """Per-bin <|S|> = | <E* x H> | from complex E and H spectra.

    spec_E, spec_H shape (N_freq, 3). Returns (N_freq,) float32.
    """
    Sx = spec_E[:, 1] * np.conj(spec_H[:, 2]) - spec_E[:, 2] * np.conj(spec_H[:, 1])
    Sy = spec_E[:, 2] * np.conj(spec_H[:, 0]) - spec_E[:, 0] * np.conj(spec_H[:, 2])
    Sz = spec_E[:, 0] * np.conj(spec_H[:, 1]) - spec_E[:, 1] * np.conj(spec_H[:, 0])
    mag = np.sqrt(np.abs(Sx) ** 2 + np.abs(Sy) ** 2 + np.abs(Sz) ** 2)
    return mag.astype(np.float32)


# ============================================================================
# Single-config FDTD run
# ============================================================================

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


def run_one(task):
    """Run FDTD for one (shape_id, drive_label, decoh_idx) triple.

    `task` is a tuple:
        (shape_id, entry, drive_label, drive_meta, decoh_idx, decoh_value, output_dir)
    """
    (shape_id, entry, drive_label, drive_meta,
     decoh_idx, decoh_value, output_dir) = task

    name = entry.get("name", f"shape_{shape_id}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", len(entry.get("vertices", [])))
    vertices = entry.get("vertices", [])
    drive_idx = drive_meta["drive_idx"]

    fname = (f"fdtd_{shape_id:04d}_{topology}_"
             f"drive{drive_idx}_decoh{decoh_idx:02d}.json")
    fpath = os.path.join(output_dir, fname)

    if os.path.exists(fpath):
        return {"id": shape_id, "drive": drive_label,
                "decoh_idx": decoh_idx, "status": "cached"}

    # Non-convex skip
    if topology in NON_CONVEX_TOPOLOGIES:
        result = {
            "id": shape_id,
            "name": name,
            "topology": topology,
            "drive_label": drive_label,
            "drive_idx": drive_idx,
            "decoh_idx": decoh_idx,
            "decoh": decoh_value,
            "status": "skip_non_convex",
            "reason": ("convex-hull builder cannot represent star/stella "
                       "topology; needs T-16 non-convex builder"),
        }
        _atomic_write_json(fpath, result)
        return {"id": shape_id, "drive": drive_label,
                "decoh_idx": decoh_idx, "status": "skip_non_convex"}

    if len(vertices) < 4:
        result = {
            "id": shape_id, "name": name, "topology": topology,
            "drive_label": drive_label, "drive_idx": drive_idx,
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "status": "skip", "reason": "<4 vertices",
        }
        _atomic_write_json(fpath, result)
        return {"id": shape_id, "drive": drive_label,
                "decoh_idx": decoh_idx, "status": "skip"}

    t0 = time.time()
    try:
        inner, wall, was_coplanar = make_cavity_mask(vertices, N=NX)
        if inner is None or inner.sum() < 100:
            result = {
                "id": shape_id, "name": name, "topology": topology,
                "drive_label": drive_label, "drive_idx": drive_idx,
                "decoh_idx": decoh_idx, "decoh": decoh_value,
                "status": "skip", "reason": "cavity_too_small",
            }
            _atomic_write_json(fpath, result)
            return {"id": shape_id, "drive": drive_label,
                    "decoh_idx": decoh_idx, "status": "skip"}

        sim = EMFDTD3D(NX, NY, NZ, DX)
        sim.set_conductor(wall)

        f_drive = drive_meta["ratio"] * F_FUNDAMENTAL_HEURISTIC

        c = (NX // 2, NY // 2, NZ // 2)
        vert_pos = vertex_grid_positions(vertices, N=NX)
        n_probes = len(vert_pos)

        n_samples = N_STEPS // SAMPLE_EVERY  # 1500
        # Raw per-probe (Ex, Ey, Ez) and (Hx, Hy, Hz) time series
        vert_E = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        vert_H = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        global_Ez = np.zeros(n_samples, dtype=np.float32)

        dt = sim.dt
        duty = 1.0 - decoh_value
        sample_idx = 0

        for step in range(N_STEPS):
            t = step * dt
            sig = injection_pulsed_ft(t, f_drive, duty=duty)
            # Inject at cavity center + 3x3x3 Gaussian spread (matches K=5 producer)
            sim.Ez[c[0], c[1], c[2]] += sig
            for di in range(-1, 2):
                for dj in range(-1, 2):
                    for dk in range(-1, 2):
                        if di == 0 and dj == 0 and dk == 0:
                            continue
                        ii, jj, kk = c[0] + di, c[1] + dj, c[2] + dk
                        sim.Ez[ii, jj, kk] += sig * 0.5 * math.exp(
                            -(di * di + dj * dj + dk * dk) / 2.0)
            sim.step()

            if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
                global_Ez[sample_idx] = sim.field_component_at(*c, component='z')
                for i, p in enumerate(vert_pos):
                    ex, ey, ez = sim.field_vector_at(*p)
                    hx, hy, hz = sim.field_h_vector_at(*p)
                    vert_E[i, sample_idx, 0] = ex
                    vert_E[i, sample_idx, 1] = ey
                    vert_E[i, sample_idx, 2] = ez
                    vert_H[i, sample_idx, 0] = hx
                    vert_H[i, sample_idx, 1] = hy
                    vert_H[i, sample_idx, 2] = hz
                sample_idx += 1

        # FFTs at full sample rate for spectra, time-domain downsampled
        fs = 1.0 / (SAMPLE_EVERY * dt)
        freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs).astype(np.float32)
        n_freq = len(freqs)
        w = np.hanning(n_samples).astype(np.float32)

        vert_spec_E = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        vert_spec_H = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        for i in range(n_probes):
            for k in range(3):
                vert_spec_E[i, :, k] = np.fft.rfft(vert_E[i, :, k] * w)
                vert_spec_H[i, :, k] = np.fft.rfft(vert_H[i, :, k] * w)
        global_spec_Ez = np.fft.rfft(global_Ez * w).astype(np.complex64)

        # Time-domain downsample for storage
        if TIME_DOWNSAMPLE_TO and TIME_DOWNSAMPLE_TO < n_samples:
            stride = n_samples // TIME_DOWNSAMPLE_TO
            vert_E_persisted = vert_E[:, ::stride, :]
            vert_H_persisted = vert_H[:, ::stride, :]
            global_Ez_persisted = global_Ez[::stride]
        else:
            vert_E_persisted = vert_E
            vert_H_persisted = vert_H
            global_Ez_persisted = global_Ez

        # Persist npy bundle (atomic)
        npy_dir = os.path.join(
            output_dir, f"npy_{shape_id:04d}_d{drive_idx}_dc{decoh_idx:02d}")
        os.makedirs(npy_dir, exist_ok=True)
        _atomic_save(os.path.join(npy_dir, "freqs.npy"), freqs)
        _atomic_save(os.path.join(npy_dir, "vert_field_E.npy"), vert_E_persisted)
        _atomic_save(os.path.join(npy_dir, "vert_field_H.npy"), vert_H_persisted)
        _atomic_save(os.path.join(npy_dir, "vert_spec_E_complex.npy"), vert_spec_E)
        _atomic_save(os.path.join(npy_dir, "vert_spec_H_complex.npy"), vert_spec_H)
        _atomic_save(os.path.join(npy_dir, "global_field_E_ez.npy"),
                     global_Ez_persisted)
        _atomic_save(os.path.join(npy_dir, "global_spec_E_ez_complex.npy"),
                     global_spec_Ez)

        # Derived fingerprint
        global_spec_mag = np.abs(global_spec_Ez)
        peaks = detect_peaks(global_spec_mag, freqs, n_peaks=5)
        # Average Stokes / Poynting across probes (compact fingerprint)
        S_accum = {"S0": None, "S1": None, "S2": None, "S3": None}
        P_accum = None
        for i in range(n_probes):
            st = compute_stokes(vert_spec_E[i])
            poy = compute_poynting_magnitude_per_bin(vert_spec_E[i], vert_spec_H[i])
            for k in S_accum:
                S_accum[k] = (st[k] if S_accum[k] is None
                              else S_accum[k] + st[k])
            P_accum = poy if P_accum is None else P_accum + poy
        if n_probes > 0:
            for k in S_accum:
                S_accum[k] = S_accum[k] / n_probes
            P_accum = P_accum / n_probes

        # Compact downsampled stokes for JSON (store full arrays in npy too)
        _atomic_save(os.path.join(npy_dir, "stokes_S0.npy"), S_accum["S0"])
        _atomic_save(os.path.join(npy_dir, "stokes_S1.npy"), S_accum["S1"])
        _atomic_save(os.path.join(npy_dir, "stokes_S2.npy"), S_accum["S2"])
        _atomic_save(os.path.join(npy_dir, "stokes_S3.npy"), S_accum["S3"])
        _atomic_save(os.path.join(npy_dir, "poynting_mag_per_bin.npy"), P_accum)

        # Summary scalars for derived_fingerprint.json
        S0_tot = float(np.sum(S_accum["S0"])) if n_probes > 0 else 0.0
        S1_frac = (float(np.sum(np.abs(S_accum["S1"]))) / max(S0_tot, 1e-30)
                   if n_probes > 0 else 0.0)
        S2_frac = (float(np.sum(np.abs(S_accum["S2"]))) / max(S0_tot, 1e-30)
                   if n_probes > 0 else 0.0)
        S3_frac = (float(np.sum(np.abs(S_accum["S3"]))) / max(S0_tot, 1e-30)
                   if n_probes > 0 else 0.0)
        P_peak = float(np.max(P_accum)) if P_accum is not None and len(P_accum) else 0.0

        derived = {
            "id": shape_id,
            "topology": topology,
            "drive_label": drive_label,
            "drive_idx": drive_idx,
            "decoh_idx": decoh_idx,
            "peaks_top5": peaks,
            "stokes_summary": {
                "S0_total": S0_tot,
                "S1_frac_of_S0": S1_frac,
                "S2_frac_of_S0": S2_frac,
                "S3_frac_of_S0_chirality": S3_frac,
            },
            "poynting_summary": {
                "peak_per_bin_magnitude": P_peak,
            },
            "n_probes": n_probes,
            "n_freq": n_freq,
            "f_drive_hz": float(f_drive),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        }
        derived_path = os.path.join(
            output_dir,
            f"derived_fingerprint_{shape_id:04d}_d{drive_idx}_dc{decoh_idx:02d}.json")
        _atomic_write_json(derived_path, derived)

        elapsed = time.time() - t0

        # Meta JSON
        result = {
            "id": shape_id,
            "name": name,
            "topology": topology,
            "N_verts": int(N_verts),
            "family": entry.get("family"),
            "dimension": entry.get("dimension"),
            "sphericity": entry.get("sphericity"),
            "characteristic_angles": entry.get("characteristic_angles"),
            "harmonics": entry.get("harmonics"),
            "distortion_param": entry.get("distortion_param", "none"),
            "distortion_value": entry.get("distortion_value", 0),
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "drive_label": drive_label,
            "drive_idx": drive_idx,
            "K_nacci": drive_meta["K"],
            "drive_ratio": drive_meta["ratio"],
            "drive_note": drive_meta["note"],
            "drive_freq_hz": float(f_drive),
            "f_fundamental_heuristic_hz": float(F_FUNDAMENTAL_HEURISTIC),
            "f_fundamental_note": (
                "c/(4R) heuristic; downstream re-anchor to F_TRUE from "
                "cavity_eigenfrequencies.json per "
                "gotcha_c_over_4r_heuristic_wrong"),
            "decoh_idx": decoh_idx,
            "decoh": decoh_value,
            "duty": float(duty),
            "grid": NX,
            "cavity_radius_m": CAVITY_RADIUS_M,
            "dx_m": DX,
            "dt_s": float(dt),
            "n_steps": N_STEPS,
            "sample_every": SAMPLE_EVERY,
            "n_samples_sim": n_samples,
            "n_samples_persisted": int(vert_E_persisted.shape[1]),
            "n_freq": int(n_freq),
            "coplanar_fix": bool(was_coplanar),
            "cavity_cells": int(inner.sum()),
            "n_probes": n_probes,
            "npy_bundle": os.path.basename(npy_dir),
            "derived_fingerprint": os.path.basename(derived_path),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "test_id": "T-13",
            "axis_note": (
                "T-13 single-shape saturation sweep. 4 drive contexts "
                "(3D base, 4D, 5D K=5, 6D K=8) x 21 decoh steps."),
        }
        _atomic_write_json(fpath, result)

        return {"id": shape_id, "name": name, "drive": drive_label,
                "decoh_idx": decoh_idx, "status": "ok",
                "elapsed": round(elapsed, 1), "cells": int(inner.sum()),
                "n_probes": n_probes, "json": fpath}

    except Exception as e:
        import traceback
        err = {"id": shape_id, "name": name, "drive": drive_label,
               "decoh_idx": decoh_idx, "status": "error",
               "reason": f"{e!r}",
               "traceback": traceback.format_exc()[:800]}
        # Persist error meta for post-mortem
        _atomic_write_json(fpath, {**err, "topology": topology})
        return err


# ============================================================================
# Driver
# ============================================================================

def load_database(path):
    with open(path) as f:
        return json.load(f)


def parse_id_range(spec, n_total):
    """Parse '0..299' or '5' or 'all' or '3,6,8,11' into a list of ints.

    Supports comma-separated lists, ranges, and mixtures: '3,6,10..15,20'.
    """
    if spec is None or spec == "all":
        return list(range(n_total))
    out = []
    for token in spec.split(","):
        token = token.strip()
        if not token:
            continue
        if ".." in token:
            a, b = token.split("..", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(token))
    return out


def parse_drive_set(spec):
    """Parse '3D,5D' (default: all four)."""
    if spec is None or spec == "all":
        return ["3D", "4D", "5D", "6D"]
    parts = [s.strip() for s in spec.split(",") if s.strip()]
    for p in parts:
        if p not in DRIVE_CONTEXTS:
            raise SystemExit(
                f"unknown drive {p!r}; must be subset of {list(DRIVE_CONTEXTS)}")
    return parts


def build_tasks(database, ids, drives, decoh_indices, output_dir):
    tasks = []
    for shape_id in ids:
        if shape_id < 0 or shape_id >= len(database):
            continue
        entry = database[shape_id]
        # Re-key by master.json id field if available; otherwise position
        actual_id = entry.get("id", shape_id)
        for drive_label in drives:
            drive_meta = DRIVE_CONTEXTS[drive_label]
            for dc_idx in decoh_indices:
                tasks.append((
                    actual_id, entry, drive_label, drive_meta,
                    dc_idx, DECOH_STEPS[dc_idx], output_dir,
                ))
    return tasks


def main():
    ap = argparse.ArgumentParser(description="T-13 comprehensive single-shape FDTD sweep")
    ap.add_argument("--db", default=DB_PATH_DEFAULT,
                    help=f"path to v2 master DB (default: {DB_PATH_DEFAULT})")
    ap.add_argument("--out", default=OUTPUT_DIR_DEFAULT,
                    help=f"output directory (default: {OUTPUT_DIR_DEFAULT})")
    ap.add_argument("--workers", type=int, default=16,
                    help="parallel worker count (default 16)")
    ap.add_argument("--ids", default=None,
                    help="id range, e.g. '0..299' (default: all)")
    ap.add_argument("--drives", default=None,
                    help="comma-separated subset of {3D,4D,5D,6D} (default: all)")
    ap.add_argument("--decoh-indices", default=None,
                    help="comma-separated decoh indices 0..20 (default: all 21)")
    ap.add_argument("--smoke", action="store_true",
                    help="run ONE config (first id, first drive, decoh=0.30)")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    database = load_database(args.db)

    ids = parse_id_range(args.ids, len(database))
    drives = parse_drive_set(args.drives)

    if args.decoh_indices is None:
        decoh_indices = list(range(21))
    else:
        decoh_indices = [int(x) for x in args.decoh_indices.split(",")]

    if args.smoke:
        # Pick first id in range; first drive in set; decoh=0.30 -> idx=10
        # (DECOH_STEPS[10] = 0.10 + 0.02*10 = 0.30)
        smoke_id = ids[0]
        smoke_drive = drives[0]
        smoke_dc_idx = 10
        assert abs(DECOH_STEPS[smoke_dc_idx] - 0.30) < 1e-9, \
            f"decoh idx 10 should be 0.30, got {DECOH_STEPS[smoke_dc_idx]}"
        entry = database[smoke_id]
        # For a fast smoke, prefer a small low-vertex shape (tetrahedron-ish)
        # if available -- use id=3 (Tetrahedron) when --ids not user-set.
        if args.ids is None:
            smoke_id = 3
            entry = database[smoke_id]
        task = (smoke_id, entry, smoke_drive, DRIVE_CONTEXTS[smoke_drive],
                smoke_dc_idx, DECOH_STEPS[smoke_dc_idx], args.out)
        print(f"=== T-13 SMOKE ===")
        print(f"  shape_id     : {smoke_id}")
        print(f"  topology     : {entry.get('topology')}")
        print(f"  name         : {entry.get('name')}")
        print(f"  drive        : {smoke_drive} (ratio={DRIVE_CONTEXTS[smoke_drive]['ratio']})")
        print(f"  decoh_idx    : {smoke_dc_idx} (decoh={DECOH_STEPS[smoke_dc_idx]})")
        print(f"  grid         : {NX}^3, n_steps={N_STEPS}")
        print(f"  output_dir   : {args.out}")
        t0 = time.time()
        r = run_one(task)
        el = time.time() - t0
        print(f"=== SMOKE RESULT ===")
        print(json.dumps(r, indent=2))
        print(f"  wall time: {el:.1f} s")
        if r.get("status") == "ok":
            print(f"  meta json: {r['json']}")
            npy_dir = os.path.join(
                args.out,
                f"npy_{smoke_id:04d}_d{DRIVE_CONTEXTS[smoke_drive]['drive_idx']}_dc{smoke_dc_idx:02d}")
            print(f"  npy bundle: {npy_dir}")
            if os.path.isdir(npy_dir):
                print("  npy files:")
                for f in sorted(os.listdir(npy_dir)):
                    p = os.path.join(npy_dir, f)
                    print(f"    {f}  ({os.path.getsize(p)/1024:.1f} KB)")
            derived = os.path.join(
                args.out,
                f"derived_fingerprint_{smoke_id:04d}_d{DRIVE_CONTEXTS[smoke_drive]['drive_idx']}_dc{smoke_dc_idx:02d}.json")
            if os.path.exists(derived):
                print(f"  derived fingerprint: {derived}")
        # Estimated total wallclock
        if r.get("status") == "ok":
            per_config = el
            total_configs = len(ids) * len(drives) * len(decoh_indices)
            est_wallclock_s = per_config * total_configs / max(args.workers, 1)
            print(f"  est /config: {per_config:.1f} s")
            print(f"  est full sweep ({total_configs} configs, "
                  f"{args.workers} workers): "
                  f"{est_wallclock_s/3600:.1f} h ({est_wallclock_s/86400:.2f} d)")
        return

    # Full / partial sweep
    tasks = build_tasks(database, ids, drives, decoh_indices, args.out)

    print(f"=== T-13 COMPREHENSIVE SWEEP ===")
    print(f"  Database     : {args.db}")
    print(f"  Output dir   : {args.out}")
    print(f"  Shapes (ids) : {len(ids)} "
          f"({ids[0]}..{ids[-1]} if contiguous, {len(ids)} entries)")
    print(f"  Drive ctxs   : {drives}")
    print(f"  Decoh indices: {len(decoh_indices)} "
          f"({[DECOH_STEPS[i] for i in decoh_indices[:5]]}{'...' if len(decoh_indices) > 5 else ''})")
    print(f"  Total tasks  : {len(tasks)}  "
          f"= {len(ids)} ids x {len(drives)} drives x {len(decoh_indices)} decoh")
    print(f"  Workers      : {args.workers}")
    print(f"  Engine       : tpu_resim_engine_v2.EMFDTD3DMaterial "
          f"(phase-preserving E + H probes)")
    print(f"  Grid         : {NX}^3, n_steps={N_STEPS}")
    print()

    t0 = time.time()
    counts = {"ok": 0, "cached": 0, "skip": 0,
              "skip_non_convex": 0, "error": 0}

    if args.workers == 1:
        for r in map(run_one, tasks):
            s = r.get("status", "unknown")
            counts[s] = counts.get(s, 0) + 1
            print(f"  {r}")
    else:
        with Pool(args.workers) as pool:
            for i, r in enumerate(pool.imap_unordered(run_one, tasks)):
                s = r.get("status", "unknown")
                counts[s] = counts.get(s, 0) + 1
                if (i + 1) % 16 == 0 or i < 4 or s in ("error",):
                    el = time.time() - t0
                    eta_h = el / max(i + 1, 1) * (len(tasks) - i - 1) / 3600
                    print(f"  [{i+1:5d}/{len(tasks)}] "
                          f"id={r.get('id','?')} drive={r.get('drive','?')} "
                          f"dc={r.get('decoh_idx','?')} "
                          f"{s} eta~{eta_h:.1f}h", flush=True)

    el = time.time() - t0
    print()
    print(f"=== DONE in {el:.0f}s ({el/3600:.2f}h)  counts={counts} ===")


if __name__ == "__main__":
    main()
