"""T-18B noise-drive resonant-integrator test.

Pre-registered description: see
    `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
     tests/test_t18b_description.md`
(written 2026-05-15 before launch).

Scope:
  10 representative shapes (T-13 pilot list, id=450 substituted to id=10)
    x 3 noise amplitudes (weak -10 dB, matched 0 dB, strong +10 dB)
    + 10 coherent reference runs (matched amplitude, F_TRUE drive)
  = 40 configs at 128^3, 10000 timesteps.
  ~5-10 min wallclock on 8 workers @ ~10 s/config (estimated).

This producer is a SIBLING of test_t13_comprehensive_sweep.py. It reuses
T-13's cavity-mask + probe-placement convention so behaviour is comparable.
The ONLY substantive divergence: drive injection. T-13 injects
    sig = injection_pulsed_ft(t, f_drive, duty=duty)        # coherent
T-18B injects, for noise modes:
    sig = pre_generated_noise[step]                          # bandlimited Gaussian noise
and for the coherent reference run:
    sig = injection_pulsed_ft(t, f_TRUE, duty=duty)          # coherent at F_TRUE

CLI:
  python test_t18b_noise_drive.py --smoke
        # 1 shape x 1 mode (~30 s on tetrahedron)
  python test_t18b_noise_drive.py --workers 8
        # full 40-config sweep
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
        "T-18B requires scipy (Delaunay + signal.butter). Missing: " + repr(e))


# ============================================================================
# Pilot shape list + drive modes
# ============================================================================
# Per spec: T-13 pilot ids 3, 6, 8, 11, 16, 17, 18, 397, 450, 565.
# id=450 (bent_linear, N=2) fails T-13's <4-vertices gate -> substitute id=10
# (Pentagonal Pyramid, N=6, sphericity 0.9, convex, suitable).
PILOT_SHAPE_IDS = [3, 6, 8, 10, 11, 16, 17, 18, 397, 565]

# Amplitude factors in linear scale corresponding to -10 dB / 0 dB / +10 dB.
NOISE_AMPS = {
    "weak":    10 ** (-10.0 / 20.0),   # ~0.3162
    "matched": 1.0,
    "strong":  10 ** (+10.0 / 20.0),   # ~3.1623
}

# F_TRUE table from cipher_v12/cavity_eigenfrequencies.json (the 5 tabulated
# geometries). For non-tabulated shapes, we run a short F-discovery sweep.
F_TRUE_TABULATED_HZ = {
    "Octahedron":          3.0442e9,
    "octahedron":          3.0442e9,
    "bicone":              2.7993e9,
    "prism_7fold":         3.0442e9,
    "prism_11fold":        3.0442e9,
    "prism_13fold":        3.0092e9,
}

# Grid / cavity (match T-13 exactly)
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL_HEURISTIC = C_LIGHT / (4 * CAVITY_RADIUS_M)
# Per gotcha_c_over_4r_heuristic_wrong, F_TRUE ~ 2.2x heuristic. Use 2.2x
# heuristic as the F-discovery sweep center.
F_DISCOVERY_CENTER = 2.2 * F_FUNDAMENTAL_HEURISTIC

# Sweep timing
N_STEPS = 10000           # per spec ("ideally 10000")
TRANSIENT_SKIP = 1000     # discard before settled-spectrum FFT
SAMPLE_EVERY = 2          # 5000 samples persisted; matches T-13 SAMPLE_EVERY
N_DISCOVERY_STEPS = 800   # short F-discovery pre-sweep

# Output dir
CIPHER_V12_ROOT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12"
)
OUTPUT_DIR_DEFAULT = os.path.join(CIPHER_V12_ROOT, "fdtd_results_t18b")
DB_PATH_DEFAULT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/"
    "geometric_master_database_extended_v2.json"
)

# Decoh: matches T-13 decoh_idx=10 -> 0.30
DECOH_VALUE = 0.30
DECOH_IDX = 10


# ============================================================================
# Cavity mask construction (BYTE-IDENTICAL to T-13)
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


# ============================================================================
# Noise drive generation
# ============================================================================

def make_bandlimited_noise(n_steps, dt, f_center_hz, bw_frac=0.10,
                           rms_amplitude=1.0, seed=0):
    """Generate a bandlimited Gaussian noise time series of length n_steps.

    Filter: 4th-order Butterworth bandpass.
    Passband: [f_center * (1 - bw_frac), f_center * (1 + bw_frac)].
    Post-filter RMS is normalized to rms_amplitude.

    Returns:
        eta (n_steps,) float32
    """
    rng = np.random.default_rng(seed)
    white = rng.normal(0.0, 1.0, size=n_steps).astype(np.float64)

    fs = 1.0 / dt
    f_lo = f_center_hz * (1.0 - bw_frac)
    f_hi = f_center_hz * (1.0 + bw_frac)
    nyq = 0.5 * fs
    wn = [f_lo / nyq, f_hi / nyq]
    # Guard against fs being too low to express the band
    if wn[1] >= 1.0 or wn[0] <= 0.0:
        raise ValueError(
            f"Bandpass cutoffs out of range: wn={wn}, fs={fs}, f_lo={f_lo}, f_hi={f_hi}")
    b, a = butter(4, wn, btype='bandpass')
    eta = lfilter(b, a, white)

    rms = float(np.sqrt(np.mean(eta ** 2)))
    if rms > 0:
        eta = eta * (rms_amplitude / rms)
    return eta.astype(np.float32)


# ============================================================================
# Derived fingerprint helpers (peak detect copied from T-13)
# ============================================================================

def detect_peaks(spectrum_mag, freqs, n_peaks=5, min_separation_bins=3):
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
# F_TRUE discovery (short coherent sweep for non-tabulated shapes)
# ============================================================================

def discover_f_true(inner, wall, vert_pos, n_steps=N_DISCOVERY_STEPS):
    """Inject a broadband Gaussian impulse and return the dominant peak Hz.

    Used for shapes not in F_TRUE_TABULATED_HZ. ~30 s overhead per shape.
    """
    sim = EMFDTD3D(NX, NY, NZ, DX)
    sim.set_conductor(wall)
    dt = sim.dt

    c = (NX // 2, NY // 2, NZ // 2)
    # Broadband Gaussian-impulse drive: short pulse centered at t=20*dt with
    # width 5*dt -> wide spectrum covering DC ... ~1/(2*5*dt).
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
    # Skip DC bin
    if len(spec) > 2:
        peak_idx = 1 + int(np.argmax(spec[1:]))
        return float(freqs[peak_idx]), float(spec[peak_idx])
    return float(F_DISCOVERY_CENTER), 0.0


# ============================================================================
# Single-config FDTD run
# ============================================================================

def run_one(task):
    """Run noise-drive (or coherent-reference) FDTD for one config.

    task = (shape_id, entry, mode_label, amp_factor, f_center_hz, output_dir,
            seed)
    mode_label: one of {"weak", "matched", "strong", "coherent_ref"}.
    For "coherent_ref", amp_factor=1.0 and drive is coherent at f_center_hz.
    """
    (shape_id, entry, mode_label, amp_factor, f_center_hz, output_dir,
     seed) = task

    name = entry.get("name", f"shape_{shape_id}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", len(entry.get("vertices", [])))
    vertices = entry.get("vertices", [])

    fname = f"fdtd_{shape_id:04d}_{topology}_t18b_{mode_label}.json"
    fpath = os.path.join(output_dir, fname)
    if os.path.exists(fpath):
        return {"id": shape_id, "mode": mode_label, "status": "cached"}

    if len(vertices) < 4:
        result = {
            "id": shape_id, "name": name, "topology": topology,
            "mode": mode_label, "status": "skip", "reason": "<4 vertices",
        }
        _atomic_write_json(fpath, result)
        return {"id": shape_id, "mode": mode_label, "status": "skip"}

    t0 = time.time()
    try:
        inner, wall, was_coplanar = make_cavity_mask(vertices, N=NX)
        if inner is None or inner.sum() < 100:
            result = {
                "id": shape_id, "name": name, "topology": topology,
                "mode": mode_label, "status": "skip", "reason": "cavity_too_small",
            }
            _atomic_write_json(fpath, result)
            return {"id": shape_id, "mode": mode_label, "status": "skip"}

        sim = EMFDTD3D(NX, NY, NZ, DX)
        sim.set_conductor(wall)
        dt = sim.dt
        duty = 1.0 - DECOH_VALUE
        c = (NX // 2, NY // 2, NZ // 2)
        vert_pos = vertex_grid_positions(vertices, N=NX)
        n_probes = len(vert_pos)

        # Generate noise drive ONCE before the loop (cheap relative to FDTD).
        if mode_label != "coherent_ref":
            noise_drive = make_bandlimited_noise(
                N_STEPS, dt, f_center_hz=f_center_hz, bw_frac=0.10,
                rms_amplitude=amp_factor, seed=seed)
        else:
            noise_drive = None  # unused

        n_samples = N_STEPS // SAMPLE_EVERY
        vert_E = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        vert_H = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        global_Ez = np.zeros(n_samples, dtype=np.float32)
        sample_idx = 0

        for step in range(N_STEPS):
            t = step * dt
            if mode_label == "coherent_ref":
                sig = injection_pulsed_ft(t, f_center_hz, duty=duty)
            else:
                # Apply decoh "duty" gating to the noise drive too, for
                # apples-to-apples comparison with coherent ref.
                sig = noise_drive[step]
                if duty < 1.0:
                    # injection_pulsed_ft applies duty via a square-wave gate;
                    # mirror that gating shape for the noise drive.
                    cycle_t = (t * f_center_hz) % 1.0
                    if cycle_t > duty:
                        sig = 0.0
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

        fs = 1.0 / (SAMPLE_EVERY * dt)

        # Skip transient samples (TRANSIENT_SKIP timesteps -> TRANSIENT_SKIP/SAMPLE_EVERY samples)
        transient_samples = TRANSIENT_SKIP // SAMPLE_EVERY
        post_global_Ez = global_Ez[transient_samples:]
        post_n = len(post_global_Ez)
        w = np.hanning(post_n).astype(np.float32)

        # Full-window spectrum (post-transient)
        freqs = np.fft.rfftfreq(post_n, d=1.0 / fs).astype(np.float32)
        global_spec_Ez = np.fft.rfft(post_global_Ez * w).astype(np.complex64)
        global_spec_mag = np.abs(global_spec_Ez).astype(np.float32)

        # Settling diagnostic: two-halves Pearson r
        half = post_n // 2
        if half > 8:
            w_h1 = np.hanning(half).astype(np.float32)
            w_h2 = np.hanning(post_n - half).astype(np.float32)
            spec_h1 = np.abs(np.fft.rfft(post_global_Ez[:half] * w_h1))
            spec_h2 = np.abs(np.fft.rfft(post_global_Ez[half:] * w_h2))
            # Align lengths
            min_len = min(len(spec_h1), len(spec_h2))
            spec_h1 = spec_h1[:min_len]
            spec_h2 = spec_h2[:min_len]
            if spec_h1.std() > 0 and spec_h2.std() > 0:
                settling_r = float(np.corrcoef(spec_h1, spec_h2)[0, 1])
            else:
                settling_r = 0.0
        else:
            settling_r = 0.0

        # In-band power fraction (per P5)
        f_lo = f_center_hz * 0.9
        f_hi = f_center_hz * 1.1
        in_band = (freqs >= f_lo) & (freqs <= f_hi)
        power = global_spec_mag ** 2
        total_power = float(np.sum(power))
        in_band_power = float(np.sum(power[in_band]))
        in_band_fraction = in_band_power / max(total_power, 1e-30)

        # Peak detection (post-transient)
        peaks = detect_peaks(global_spec_mag, freqs, n_peaks=5)

        # Persist npy bundle (compact: global spectrum + freqs + post-transient Ez only)
        npy_dir = os.path.join(
            output_dir,
            f"npy_{shape_id:04d}_t18b_{mode_label}")
        os.makedirs(npy_dir, exist_ok=True)
        _atomic_save(os.path.join(npy_dir, "freqs.npy"), freqs)
        _atomic_save(os.path.join(npy_dir, "global_spec_E_ez_complex.npy"),
                     global_spec_Ez)
        _atomic_save(os.path.join(npy_dir, "global_spec_E_ez_mag.npy"),
                     global_spec_mag)
        _atomic_save(os.path.join(npy_dir, "global_field_E_ez_post_transient.npy"),
                     post_global_Ez)
        # Persist a coarsely-subsampled vert E spectrum for cross-checks (1 probe)
        if n_probes > 0:
            # Take just the first probe's Ez time series, post-transient, full FFT
            post_vert_Ez = vert_E[0, transient_samples:, 2]
            vert_spec_Ez = np.fft.rfft(post_vert_Ez * w).astype(np.complex64)
            _atomic_save(os.path.join(npy_dir, "vert0_spec_E_ez_complex.npy"),
                         vert_spec_Ez)

        # Persist the noise drive trace (for reproducibility / sanity)
        if noise_drive is not None:
            _atomic_save(os.path.join(npy_dir, "noise_drive.npy"),
                         noise_drive)

        # Derived fingerprint JSON
        derived = {
            "id": shape_id,
            "topology": topology,
            "mode_label": mode_label,
            "amp_factor": float(amp_factor),
            "f_center_hz": float(f_center_hz),
            "decoh_idx": DECOH_IDX,
            "decoh": DECOH_VALUE,
            "peaks_top5": peaks,
            "settling_r_two_halves": settling_r,
            "in_band_power_fraction": in_band_fraction,
            "in_band_f_lo_hz": float(f_lo),
            "in_band_f_hi_hz": float(f_hi),
            "n_freq": int(len(freqs)),
            "freq_resolution_hz": float(freqs[1] - freqs[0]) if len(freqs) > 1 else 0.0,
            "transient_skip_steps": TRANSIENT_SKIP,
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        }
        derived_path = os.path.join(
            output_dir,
            f"derived_fingerprint_{shape_id:04d}_t18b_{mode_label}.json")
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
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "mode_label": mode_label,
            "amp_factor": float(amp_factor),
            "f_center_hz": float(f_center_hz),
            "noise_bw_frac": 0.10 if mode_label != "coherent_ref" else None,
            "noise_seed": int(seed) if mode_label != "coherent_ref" else None,
            "decoh_idx": DECOH_IDX,
            "decoh": DECOH_VALUE,
            "duty": float(duty),
            "grid": NX,
            "cavity_radius_m": CAVITY_RADIUS_M,
            "dx_m": DX,
            "dt_s": float(dt),
            "n_steps": N_STEPS,
            "transient_skip_steps": TRANSIENT_SKIP,
            "sample_every": SAMPLE_EVERY,
            "n_samples_sim": n_samples,
            "n_samples_post_transient": int(post_n),
            "coplanar_fix": bool(was_coplanar),
            "cavity_cells": int(inner.sum()),
            "n_probes": n_probes,
            "npy_bundle": os.path.basename(npy_dir),
            "derived_fingerprint": os.path.basename(derived_path),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "test_id": "T-18B",
            "axis_note": (
                "T-18B noise-drive resonant-integrator test. "
                "Modes: weak (-10dB), matched (0dB), strong (+10dB), coherent_ref."),
        }
        _atomic_write_json(fpath, result)

        return {"id": shape_id, "name": name, "mode": mode_label,
                "status": "ok", "elapsed": round(elapsed, 1),
                "in_band_fraction": round(in_band_fraction, 3),
                "settling_r": round(settling_r, 3),
                "cells": int(inner.sum()), "n_probes": n_probes}

    except Exception as e:
        import traceback
        err = {"id": shape_id, "name": name, "mode": mode_label,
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


def resolve_f_true_for_shape(entry, output_dir, cache):
    """Return F_TRUE (Hz) for one shape.

    1. Tabulated lookup by topology.
    2. Cached F-discovery sweep result (if previously computed in this run).
    3. Fresh F-discovery sweep (writes to cache).
    """
    topology = entry.get("topology", "")
    if topology in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[topology], "tabulated"

    name = entry.get("name", "")
    if name in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[name], "tabulated_by_name"

    shape_id = entry.get("id")
    if shape_id in cache:
        return cache[shape_id], "discovery_cached"

    # F-discovery sweep
    vertices = entry.get("vertices", [])
    if len(vertices) < 4:
        return F_DISCOVERY_CENTER, "fallback_heuristic"

    inner, wall, _ = make_cavity_mask(vertices, N=NX)
    if inner is None or inner.sum() < 100:
        return F_DISCOVERY_CENTER, "fallback_heuristic"

    vert_pos = vertex_grid_positions(vertices, N=NX)
    f_true, peak_mag = discover_f_true(inner, wall, vert_pos)
    cache[shape_id] = f_true
    return f_true, "discovery_fresh"


def build_tasks(database, output_dir, f_true_cache):
    """Build the 40-config task list.

    Per shape:
      - weak / matched / strong noise modes at the shape's F_TRUE
      - 1 coherent_ref at the shape's F_TRUE
    """
    tasks = []
    f_true_log = {}
    for shape_id in PILOT_SHAPE_IDS:
        if shape_id < 0 or shape_id >= len(database):
            print(f"  WARN: shape_id {shape_id} out of range, skipping",
                  flush=True)
            continue
        entry = database[shape_id]
        actual_id = entry.get("id", shape_id)
        f_true, source = resolve_f_true_for_shape(entry, output_dir, f_true_cache)
        f_true_log[actual_id] = {
            "topology": entry.get("topology"),
            "f_true_hz": f_true,
            "source": source,
        }
        print(f"  shape_id={actual_id} topology={entry.get('topology')} "
              f"f_true={f_true/1e9:.3f} GHz [{source}]", flush=True)

        # Coherent reference run
        tasks.append((
            actual_id, entry, "coherent_ref", 1.0, f_true, output_dir, 0,
        ))
        # Three noise modes
        for amp_label, amp_factor in NOISE_AMPS.items():
            seed = hash((actual_id, amp_label)) & 0x7FFFFFFF
            tasks.append((
                actual_id, entry, amp_label, amp_factor, f_true,
                output_dir, seed,
            ))

    # Persist the f_true log for downstream analysis
    log_path = os.path.join(output_dir, "f_true_per_shape.json")
    _atomic_write_json(log_path, f_true_log)
    return tasks


def main():
    ap = argparse.ArgumentParser(description="T-18B noise-drive FDTD test")
    ap.add_argument("--db", default=DB_PATH_DEFAULT,
                    help=f"path to v2 master DB (default: {DB_PATH_DEFAULT})")
    ap.add_argument("--out", default=OUTPUT_DIR_DEFAULT,
                    help=f"output directory (default: {OUTPUT_DIR_DEFAULT})")
    ap.add_argument("--workers", type=int, default=8,
                    help="parallel worker count (default 8; BOX-1 has 8 cores)")
    ap.add_argument("--smoke", action="store_true",
                    help="run ONE config (shape=tetrahedron id=3, matched noise)")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    database = load_database(args.db)

    f_true_cache = {}

    if args.smoke:
        smoke_id = 3
        if smoke_id >= len(database):
            raise SystemExit(f"smoke shape id {smoke_id} not in DB")
        entry = database[smoke_id]
        f_true, source = resolve_f_true_for_shape(entry, args.out, f_true_cache)
        print(f"=== T-18B SMOKE ===")
        print(f"  shape_id     : {smoke_id}")
        print(f"  topology     : {entry.get('topology')}")
        print(f"  name         : {entry.get('name')}")
        print(f"  f_true       : {f_true/1e9:.3f} GHz ({source})")
        print(f"  mode         : matched noise (amp=1.0)")
        print(f"  grid         : {NX}^3, n_steps={N_STEPS}, transient_skip={TRANSIENT_SKIP}")
        print(f"  output_dir   : {args.out}")
        task = (smoke_id, entry, "matched", 1.0, f_true, args.out,
                hash((smoke_id, "matched")) & 0x7FFFFFFF)
        t0 = time.time()
        r = run_one(task)
        el = time.time() - t0
        print(f"=== SMOKE RESULT ===")
        print(json.dumps(r, indent=2))
        print(f"  wall time: {el:.1f} s")
        if r.get("status") == "ok":
            total_configs = len(PILOT_SHAPE_IDS) * (len(NOISE_AMPS) + 1)
            est_total = el * total_configs / max(args.workers, 1)
            print(f"  est full sweep ({total_configs} configs, "
                  f"{args.workers} workers): {est_total/60:.1f} min")
        return

    print(f"=== T-18B NOISE-DRIVE SWEEP ===")
    print(f"  Database     : {args.db}")
    print(f"  Output dir   : {args.out}")
    print(f"  Pilot shapes : {PILOT_SHAPE_IDS}")
    print(f"  Noise modes  : {list(NOISE_AMPS.keys())} + coherent_ref")
    print(f"  Workers      : {args.workers}")
    print(f"  Engine       : tpu_resim_engine_v2.EMFDTD3DMaterial")
    print(f"  Grid         : {NX}^3, n_steps={N_STEPS}, transient_skip={TRANSIENT_SKIP}")
    print(f"  Decoh        : idx={DECOH_IDX} value={DECOH_VALUE}")
    print(f"\n  --- F_TRUE per shape ---", flush=True)

    tasks = build_tasks(database, args.out, f_true_cache)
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
                print(f"  [{i+1:3d}/{len(tasks)}] "
                      f"id={r.get('id','?')} mode={r.get('mode','?')} "
                      f"status={s} elapsed={r.get('elapsed','?')}s "
                      f"in_band_frac={r.get('in_band_fraction','?')} "
                      f"settling_r={r.get('settling_r','?')} "
                      f"eta~{eta_s/60:.1f}min", flush=True)

    el = time.time() - t0
    print()
    print(f"=== DONE in {el:.0f}s ({el/60:.1f}min)  counts={counts} ===")


if __name__ == "__main__":
    main()
