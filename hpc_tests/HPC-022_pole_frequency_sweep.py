#!/usr/bin/env python3
"""
HPC-022: Icosahedral Pole Frequency Sweep — Does Pole Output Track Input?
==========================================================================
Date: 2026-03-25
Test description: HPC-022_test_description.txt (pre-registered)

Follow-up to HPC-021A. HPC-021A C01 showed that an open icosahedral cavity
produces a clean 5-peak signal at its two polar vertices (the strongest,
simplest output) while equatorial vertices show 12-17 peaks. The dominant
pole peak appeared at ratio 2.545 x f0.

This test sweeps input frequency across 12 values (0.5x to 2.0x cavity
resonance) to determine whether pole output tracks input predictably.

Configurations C01-C12: same geometry, different input frequency.

Usage:
    python3 HPC-022_pole_frequency_sweep.py                    # Full sweep
    python3 HPC-022_pole_frequency_sweep.py --grid 200         # Higher resolution
    python3 HPC-022_pole_frequency_sweep.py --steps 15000      # Longer runs
    python3 HPC-022_pole_frequency_sweep.py --config C01       # Single config
"""

import argparse
import json
import math
import os
import sys
import time as time_mod
from datetime import datetime
from pathlib import Path

import numpy as np

# Add engine paths
_script_dir = Path(__file__).parent.resolve()
_reg_dir = _script_dir.parent.parent / "resonant_energy_generator"
sys.path.insert(0, str(_reg_dir))
sys.path.insert(0, str(_reg_dir / "lattice_sim"))

from lattice_sim.engine3d import PhononicFDTD3D
from lattice_sim.engine import CWSource, PulsedSource, PulsedHarmonicSource

RESULTS_DIR = _script_dir / "results_hpc022"
RESULTS_DIR.mkdir(exist_ok=True)

PHI = (1 + math.sqrt(5)) / 2


# ==============================================================================
# FREQUENCY SWEEP DEFINITION
# ==============================================================================

# 12 linearly spaced multipliers from 0.5 to 2.0
SWEEP_MULTIPLIERS = [
    0.500, 0.636, 0.773, 0.909, 1.045, 1.182,
    1.318, 1.455, 1.591, 1.727, 1.864, 2.000,
]

CONFIG_NAMES = [f"C{i+1:02d}" for i in range(12)]


# ==============================================================================
# ICOSAHEDRON GEOMETRY (reused from HPC-021A)
# ==============================================================================

def get_icosahedron_vertices():
    """6-orthoplex (12 vertices) projected to 3D via icosahedral mapping.
    Maps 6 antipodal pairs to 6 axes of an icosahedron -> icosahedral hull.
    {5} becomes structural at 6D; icosahedron IS the {5}-symmetric 3D shape."""
    verts = []

    # Top and bottom poles
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])

    # Upper ring of 5 vertices
    theta_upper = math.atan(0.5)  # ~26.57 deg, latitude of upper ring
    z_u = math.sin(theta_upper)
    r_u = math.cos(theta_upper)
    for k in range(5):
        angle = 2 * math.pi * k / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_u])

    # Lower ring of 5 vertices (rotated 36 deg = pi/5)
    z_l = -z_u
    for k in range(5):
        angle = 2 * math.pi * k / 5 + math.pi / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_l])

    return np.array(verts)


# ==============================================================================
# CONVEX HULL UTILITIES (reused from HPC-021A)
# ==============================================================================

def _point_in_convex_hull_approx(point, hull_verts, normals, offsets):
    """Check if point is inside convex hull using precomputed half-planes."""
    for n, d in zip(normals, offsets):
        if np.dot(point, n) > d + 1e-10:
            return False
    return True


def _compute_hull_planes(hull_verts):
    """Compute face normals and offsets for a convex hull."""
    try:
        from scipy.spatial import ConvexHull
        hull = ConvexHull(hull_verts)
        normals = hull.equations[:, :3]
        offsets = -hull.equations[:, 3]
        return normals, offsets
    except ImportError:
        centroid = hull_verts.mean(axis=0)
        normals = []
        offsets = []
        n = len(hull_verts)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    v0, v1, v2 = hull_verts[i], hull_verts[j], hull_verts[k]
                    normal = np.cross(v1 - v0, v2 - v0)
                    norm = np.linalg.norm(normal)
                    if norm < 1e-10:
                        continue
                    normal = normal / norm
                    d = np.dot(normal, v0)
                    if np.dot(normal, centroid) > d:
                        normal = -normal
                        d = -d
                    is_face = True
                    for m in range(n):
                        if m in (i, j, k):
                            continue
                        if np.dot(normal, hull_verts[m]) > d + 1e-8:
                            is_face = False
                            break
                    if is_face:
                        normals.append(normal)
                        offsets.append(d)
        return np.array(normals), np.array(offsets)


def build_enclosure_mask(N, hull_verts, cavity_radius_frac=0.35):
    """Build boolean mask for the convex hull of projected polytope vertices.

    Vectorized numpy for performance (128^3 = 2M cells).
    """
    center = N // 2
    R = cavity_radius_frac * N

    # Normalize hull vertices to unit sphere
    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r

    # Compute hull face equations
    normals, offsets = _compute_hull_planes(hull_norm)

    # Vectorized coordinate arrays
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] = (coords[0] - center) / R
    coords[1] = (coords[1] - center) / R
    coords[2] = (coords[2] - center) / R

    # For each face plane, check all points at once
    pts_flat = coords.reshape(3, -1).T  # (N^3, 3)
    dots = pts_flat @ normals.T  # (N^3, n_faces)
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)
    mask = inside.reshape(N, N, N)

    return mask, hull_norm


# ==============================================================================
# MATERIAL BUILDER (open icosahedron only — HPC-022 has one geometry)
# ==============================================================================

def build_materials(N, cavity_radius_frac=0.35):
    """Build materials for open icosahedron. Same as HPC-021A C01."""
    center = N // 2
    R = cavity_radius_frac * N

    hull_verts = get_icosahedron_vertices()
    print(f"  Building 6D icosahedron enclosure ({hull_verts.shape[0]} vertices)...")
    mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)
    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = int(mask.sum())
    print(f"  Icosahedron enclosure: {n_cavity:,} cavity cells "
          f"({100*n_cavity/N**3:.1f}% of grid)")
    print(f"  Interior: OPEN (no lattice)")

    info = {
        "enclosure": "icosahedron",
        "interior": "open",
        "lattice": "none",
        "hull_vertices": hull_verts.shape[0],
        "cavity_cells": n_cavity,
        "scatterer_cells": 0,
    }
    return rho, K, mask, hull_norm, info


# ==============================================================================
# SOURCE PLACEMENT: 3 x 120 deg ON EQUATORIAL PLANE (reused from HPC-021A)
# ==============================================================================

def get_source_positions(hull_norm):
    """Find 3 source positions at 120 deg on the icosahedron equatorial plane.
    Returns list of 3 normalized positions on the enclosure surface."""
    hull_normals, hull_offsets = _compute_hull_planes(hull_norm)

    source_positions = []
    for k in range(3):
        angle = 2 * math.pi * k / 3
        direction = np.array([math.cos(angle), math.sin(angle), 0.0])

        # Walk outward along direction until we leave the hull
        r_max = 0.0
        for r in np.linspace(0, 1.5, 300):
            pt = direction * r
            if _point_in_convex_hull_approx(pt, hull_norm,
                                            hull_normals, hull_offsets):
                r_max = r
            elif r_max > 0:
                break

        # Place source at 90% of max radius (on/near the wall surface)
        source_positions.append(direction * r_max * 0.90)

    return source_positions


# ==============================================================================
# DETECTOR PLACEMENT: 7 detectors (lean, fast)
# ==============================================================================

def get_detector_positions():
    """Detector positions for HPC-022: 2 poles + 4 equatorial + 1 center = 7.

    Poles: vertex_00 (top, [0,0,+1]) and vertex_01 (bottom, [0,0,-1]).
    Equatorial: vertex_02, vertex_05, vertex_07, vertex_10 (evenly sampled
    from upper and lower rings for angular coverage).
    Center: geometric center (0,0,0).
    """
    detectors = []

    ico_verts = get_icosahedron_vertices()
    max_r = np.max(np.linalg.norm(ico_verts, axis=1))
    ico_norm = ico_verts / max_r

    # 1. Both poles — PRIMARY measurement
    # vertex_00: top pole [0, 0, +1]
    # vertex_01: bottom pole [0, 0, -1]
    for idx in [0, 1]:
        det_pos = ico_norm[idx] * 0.95  # 95% of vertex radius (inside wall)
        detectors.append((det_pos.tolist(), f"vertex_{idx:02d}"))

    # 2. Four equatorial vertices — comparison
    # vertex_02, vertex_05 from upper ring; vertex_07, vertex_10 from lower ring
    # Evenly spaced across the ring structure
    for idx in [2, 5, 7, 10]:
        det_pos = ico_norm[idx] * 0.95
        detectors.append((det_pos.tolist(), f"vertex_{idx:02d}"))

    # 3. Geometric center — reference
    detectors.append(([0.0, 0.0, 0.0], "center"))

    return detectors


# ==============================================================================
# ENGINE SETUP AND RUN
# ==============================================================================

def run_config(config_name, freq_multiplier, f0_base, rho, K, hull_norm,
               source_positions, det_positions, N=128, n_steps=10000):
    """Run a single frequency sweep point."""
    f0 = f0_base * freq_multiplier

    print(f"\n{'='*70}")
    print(f"  CONFIG {config_name}: f0 = {freq_multiplier:.3f} x f0_base "
          f"= {f0:.4f}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'='*70}")

    dx = 1.0 / N
    center = N // 2
    R = 0.35 * N

    # Create engine (fresh for each config)
    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho.copy(), bulk_mod=K.copy(),
        pml_width=15,
    )

    def pos_to_grid(pos_norm):
        """Convert normalized position to grid index."""
        return [int(center + p * R) for p in pos_norm]

    # -- Place 3 sources at 120 deg, all at the SAME swept frequency --
    n_sources = 0
    for i, spos in enumerate(source_positions):
        gpos = pos_to_grid(spos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]

        wf = PulsedSource(freq=f0, t_ratio=0.3)
        engine.add_source(gpos[0], gpos[1], gpos[2],
                         waveform=wf, amplitude=1.0)
        n_sources += 1

    print(f"  Sources placed: {n_sources} at 120 deg, freq={f0:.4f} "
          f"({freq_multiplier:.3f} x f0_base)")

    # -- Place detectors --
    for pos_norm, label in det_positions:
        if isinstance(pos_norm, list):
            pos = pos_norm
        else:
            pos = pos_norm.tolist()
        gpos = pos_to_grid(pos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)

    print(f"  Detectors placed: {len(det_positions)}")

    # -- Run simulation --
    t_start = time_mod.monotonic()

    for step in range(n_steps):
        engine.step()

        if step > 0 and step % (n_steps // 10) == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            ci, cj, ck = center, center, center
            p_center = float(engine.p[ci, cj, ck])
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, "
                  f"p_center={p_center:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed/60:.1f} min)")

    # -- Collect results --
    result = collect_results(engine, config_name, freq_multiplier, f0,
                            f0_base, elapsed, det_positions)

    return result


# ==============================================================================
# RESULTS COLLECTION AND ANALYSIS
# ==============================================================================

def analyze_detector(det, f0_input, f0_base):
    """Analyze a single detector's time series. Returns dict of metrics."""
    ts = np.array(det.history)
    if len(ts) < 10:
        return None

    # FFT analysis
    dt_sim = 1.0  # engine.dt is implicitly 1 in normalized units; see below
    n_samples = len(ts)

    # We need the actual dt from the engine; approximate from f0 and grid
    # Actually, use rfftfreq with d=1 (step index), then convert via engine dt
    # For consistency with HPC-021A, we use the engine's dt.
    # But we don't have engine here, so we pass dt externally.
    # For now, store raw and compute ratios.
    freqs = np.fft.rfftfreq(n_samples, d=1.0)  # placeholder; overridden below
    spectrum = np.abs(np.fft.rfft(ts))

    # Normalize spectrum
    spec_max = spectrum.max()
    if spec_max > 0:
        spec_norm = spectrum / spec_max
    else:
        spec_norm = spectrum

    # Find peaks (above 10% of max and local maxima)
    peaks = []
    for i in range(1, len(spec_norm) - 1):
        if (spec_norm[i] > spec_norm[i-1] and
            spec_norm[i] > spec_norm[i+1] and
            spec_norm[i] > 0.1):
            peaks.append({
                "freq": float(freqs[i]),
                "freq_ratio": float(freqs[i] / f0_input) if f0_input > 0 else 0,
                "magnitude": float(spec_norm[i]),
                "magnitude_dB": float(20 * np.log10(spec_norm[i] + 1e-30)),
            })

    # Spectral centroid
    if spectrum.sum() > 0:
        spectral_centroid = float(np.sum(freqs * spectrum) / np.sum(spectrum))
    else:
        spectral_centroid = 0.0

    # Coherence: autocorrelation at lag=1
    if np.std(ts) > 1e-20:
        autocorr = float(np.corrcoef(ts[:-1], ts[1:])[0, 1])
    else:
        autocorr = 0.0

    # Energy metrics
    rms_pressure = float(np.sqrt(np.mean(ts ** 2)))
    peak_intensity = float(np.max(ts ** 2))

    # Dominant peak (strongest peak)
    if peaks:
        dominant = max(peaks, key=lambda p: p["magnitude"])
        dominant_freq = dominant["freq"]
        dominant_ratio = dominant["freq_ratio"]
    else:
        dominant_freq = 0.0
        dominant_ratio = 0.0

    return {
        "label": det.label,
        "n_spectral_peaks": len(peaks),
        "coherence": autocorr,
        "spectral_centroid": spectral_centroid,
        "spectral_centroid_ratio": spectral_centroid / f0_input if f0_input > 0 else 0,
        "rms_pressure": rms_pressure,
        "peak_intensity": peak_intensity,
        "dominant_peak_freq": dominant_freq,
        "dominant_peak_ratio": dominant_ratio,
        "peak_frequencies": peaks[:30],
    }


def collect_results(engine, config_name, freq_multiplier, f0_input,
                   f0_base, elapsed, det_positions):
    """Collect and analyze detector data for one sweep point."""

    # Get actual dt from engine for correct FFT frequency axis
    dt = engine.dt

    result = {
        "config": config_name,
        "freq_multiplier": freq_multiplier,
        "f0_input": f0_input,
        "f0_base": f0_base,
        "elapsed_seconds": round(elapsed, 2),
        "dt": dt,
        "n_detectors": len(det_positions),
        "detectors": {},
    }

    pole_data = {}
    equatorial_data = {}
    center_data = None

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        # FFT with correct dt
        n_samples = len(ts)
        freqs = np.fft.rfftfreq(n_samples, d=dt)
        spectrum = np.abs(np.fft.rfft(ts))

        # Normalize spectrum
        spec_max = spectrum.max()
        if spec_max > 0:
            spec_norm = spectrum / spec_max
        else:
            spec_norm = spectrum

        # Find peaks (above 10% of max and local maxima)
        peaks = []
        for i in range(1, len(spec_norm) - 1):
            if (spec_norm[i] > spec_norm[i-1] and
                spec_norm[i] > spec_norm[i+1] and
                spec_norm[i] > 0.1):
                peaks.append({
                    "freq": float(freqs[i]),
                    "freq_ratio": float(freqs[i] / f0_input) if f0_input > 0 else 0,
                    "magnitude": float(spec_norm[i]),
                    "magnitude_dB": float(20 * np.log10(spec_norm[i] + 1e-30)),
                })

        # Spectral centroid
        if spectrum.sum() > 0:
            spectral_centroid = float(np.sum(freqs * spectrum) / np.sum(spectrum))
        else:
            spectral_centroid = 0.0

        # Coherence: autocorrelation at lag=1
        if np.std(ts) > 1e-20:
            autocorr = float(np.corrcoef(ts[:-1], ts[1:])[0, 1])
        else:
            autocorr = 0.0

        # Energy metrics
        rms_pressure = float(np.sqrt(np.mean(ts ** 2)))
        peak_intensity = float(np.max(ts ** 2))

        # Dominant peak (strongest peak)
        if peaks:
            dominant = max(peaks, key=lambda p: p["magnitude"])
            dominant_freq = dominant["freq"]
            dominant_ratio = dominant["freq_ratio"]
        else:
            dominant_freq = 0.0
            dominant_ratio = 0.0

        det_result = {
            "label": det.label,
            "n_spectral_peaks": len(peaks),
            "coherence": autocorr,
            "spectral_centroid": spectral_centroid,
            "spectral_centroid_ratio": spectral_centroid / f0_input if f0_input > 0 else 0,
            "rms_pressure": rms_pressure,
            "peak_intensity": peak_intensity,
            "dominant_peak_freq": dominant_freq,
            "dominant_peak_ratio": dominant_ratio,
            "peak_frequencies": peaks[:30],
        }

        result["detectors"][det.label] = det_result

        if det.label == "center":
            center_data = det_result

        # Classify detectors
        if det.label in ("vertex_00", "vertex_01"):
            pole_data[det.label] = det_result
        elif det.label.startswith("vertex_"):
            equatorial_data[det.label] = det_result

    # -- Pole summary --
    pole_00 = pole_data.get("vertex_00")
    pole_01 = pole_data.get("vertex_01")

    if pole_00 and pole_01:
        # Pole dominant ratios
        p00_ratio = pole_00["dominant_peak_ratio"]
        p01_ratio = pole_01["dominant_peak_ratio"]
        pole_ratio_avg = (p00_ratio + p01_ratio) / 2.0

        # Pole RMS
        p00_rms = pole_00["rms_pressure"]
        p01_rms = pole_01["rms_pressure"]
        pole_rms_avg = (p00_rms + p01_rms) / 2.0

        # Pole peak counts
        p00_peaks = pole_00["n_spectral_peaks"]
        p01_peaks = pole_01["n_spectral_peaks"]
        pole_peaks_avg = (p00_peaks + p01_peaks) / 2.0

        # Parity check: do both poles agree?
        if p00_ratio > 0 and p01_ratio > 0:
            ratio_diff_pct = abs(p00_ratio - p01_ratio) / max(p00_ratio, p01_ratio) * 100
        else:
            ratio_diff_pct = 0.0
        peak_count_diff = abs(p00_peaks - p01_peaks)
        parity = "MATCH" if (ratio_diff_pct < 5.0 and peak_count_diff <= 1) else "MISMATCH"

        pole_summary = {
            "pole_00_dominant_ratio": p00_ratio,
            "pole_01_dominant_ratio": p01_ratio,
            "pole_ratio_avg": pole_ratio_avg,
            "pole_ratio_diff_pct": ratio_diff_pct,
            "pole_00_rms": p00_rms,
            "pole_01_rms": p01_rms,
            "pole_rms_avg": pole_rms_avg,
            "pole_00_peak_count": p00_peaks,
            "pole_01_peak_count": p01_peaks,
            "pole_peaks_avg": pole_peaks_avg,
            "pole_parity": parity,
            "pole_peak_count_diff": peak_count_diff,
        }
    else:
        pole_summary = {
            "pole_ratio_avg": 0.0,
            "pole_rms_avg": 0.0,
            "pole_peaks_avg": 0.0,
            "pole_parity": "N/A",
        }

    # -- Equatorial summary --
    eq_ratios = [equatorial_data[k]["dominant_peak_ratio"]
                 for k in sorted(equatorial_data.keys())]
    eq_rms = [equatorial_data[k]["rms_pressure"]
              for k in sorted(equatorial_data.keys())]
    eq_peaks = [equatorial_data[k]["n_spectral_peaks"]
                for k in sorted(equatorial_data.keys())]

    eq_summary = {
        "equatorial_ratio_mean": float(np.mean(eq_ratios)) if eq_ratios else 0.0,
        "equatorial_ratio_std": float(np.std(eq_ratios)) if eq_ratios else 0.0,
        "equatorial_rms_mean": float(np.mean(eq_rms)) if eq_rms else 0.0,
        "equatorial_peak_count_mean": float(np.mean(eq_peaks)) if eq_peaks else 0.0,
        "equatorial_peak_count_range": (
            f"{min(eq_peaks)}-{max(eq_peaks)}" if eq_peaks else "N/A"),
    }

    # -- Center summary --
    center_rms = center_data["rms_pressure"] if center_data else 0.0

    result["pole_summary"] = pole_summary
    result["equatorial_summary"] = eq_summary
    result["center_rms"] = center_rms

    return result


# ==============================================================================
# PREDICTION CHECKING
# ==============================================================================

def check_predictions(all_results):
    """Check pre-registered predictions against sweep results."""
    print(f"\n{'='*70}")
    print("  HPC-022 PRE-REGISTERED PREDICTION CHECK")
    print(f"{'='*70}")

    # Collect sweep data
    pole_ratios = []
    pole_rms_values = []
    pole_peak_counts = []
    parities = []
    eq_ratio_stds = []

    for r in all_results:
        if "error" in r:
            continue
        ps = r["pole_summary"]
        es = r["equatorial_summary"]
        pole_ratios.append(ps.get("pole_ratio_avg", 0.0))
        pole_rms_values.append(ps.get("pole_rms_avg", 0.0))
        pole_peak_counts.append(ps.get("pole_peaks_avg", 0.0))
        parities.append(ps.get("pole_parity", "N/A"))
        eq_ratio_stds.append(es.get("equatorial_ratio_std", 0.0))

    if not pole_ratios:
        print("  No valid results to check predictions.")
        return

    pole_ratios = np.array(pole_ratios)
    pole_rms_values = np.array(pole_rms_values)

    # ── P1: CONSTANT POLE RATIO (FIXED TRANSFER FUNCTION) ──
    print("\n  P1: CONSTANT POLE RATIO (FIXED TRANSFER FUNCTION)")
    print(f"      Expected: dominant pole ratio ~2.545, varies < 15%")
    ratio_mean = float(np.mean(pole_ratios))
    ratio_std = float(np.std(pole_ratios))
    ratio_range = float(np.max(pole_ratios) - np.min(pole_ratios))
    ratio_cv = ratio_std / ratio_mean if ratio_mean > 0 else 0
    ratio_range_pct = (ratio_range / ratio_mean * 100) if ratio_mean > 0 else 0

    if ratio_range_pct < 15:
        status_p1 = "PASS"
    elif ratio_range_pct < 30:
        status_p1 = "PARTIAL"
    else:
        status_p1 = "FAIL"

    print(f"      Pole ratio: mean={ratio_mean:.3f}, std={ratio_std:.3f}, "
          f"range={ratio_range:.3f} ({ratio_range_pct:.1f}%)")
    print(f"      CV (coefficient of variation): {ratio_cv:.4f}")
    print(f"      [{status_p1}]")

    for i, r in enumerate(all_results):
        if "error" not in r:
            ps = r["pole_summary"]
            print(f"        {r['config']}: mult={r['freq_multiplier']:.3f}, "
                  f"pole_ratio={ps.get('pole_ratio_avg', 0):.3f}")

    # ── P2: SMOOTH TRACKING (if P1 fails) ──
    print("\n  P2: SMOOTH TRACKING (if P1 fails)")
    if status_p1 == "FAIL":
        # Check adjacent sweep points for smooth transitions
        max_adjacent_jump = 0.0
        jumps = []
        for i in range(1, len(pole_ratios)):
            if pole_ratios[i-1] > 0:
                jump_pct = abs(pole_ratios[i] - pole_ratios[i-1]) / pole_ratios[i-1] * 100
            else:
                jump_pct = 0
            jumps.append(jump_pct)
            max_adjacent_jump = max(max_adjacent_jump, jump_pct)

        if max_adjacent_jump < 20:
            status_p2 = "PASS"
        elif max_adjacent_jump < 50:
            status_p2 = "PARTIAL"
        else:
            status_p2 = "FAIL"

        print(f"      Max adjacent jump: {max_adjacent_jump:.1f}%")
        print(f"      Adjacent jumps: {[f'{j:.1f}%' for j in jumps]}")
        print(f"      [{status_p2}]")
    else:
        print(f"      P1 passed — P2 not evaluated (not needed)")

    # ── P3: POLE PARITY MAINTAINED ──
    print("\n  P3: POLE PARITY MAINTAINED (both poles agree)")
    n_match = sum(1 for p in parities if p == "MATCH")
    n_total = len(parities)
    status_p3 = "PASS" if n_match == n_total else "FAIL"
    print(f"      Parity: {n_match}/{n_total} sweep points match")
    for i, r in enumerate(all_results):
        if "error" not in r:
            ps = r["pole_summary"]
            parity = ps.get("pole_parity", "N/A")
            diff = ps.get("pole_ratio_diff_pct", 0)
            marker = "" if parity == "MATCH" else " <-- DIVERGED"
            print(f"        {r['config']}: {parity} "
                  f"(ratio diff={diff:.1f}%, "
                  f"peak count diff={ps.get('pole_peak_count_diff', 0)})"
                  f"{marker}")
    print(f"      [{status_p3}]")

    # ── P4: EQUATORIAL MORE VARIABLE THAN POLES ──
    print("\n  P4: EQUATORIAL MORE VARIABLE THAN POLES")
    # Compare std of dominant ratio across the sweep for poles vs equatorial
    # For poles: we have pole_ratio_avg per sweep point
    pole_ratio_sweep_std = float(np.std(pole_ratios))

    # For equatorial: collect the mean equatorial ratio per sweep point
    eq_ratios_sweep = []
    for r in all_results:
        if "error" not in r:
            eq_ratios_sweep.append(r["equatorial_summary"]["equatorial_ratio_mean"])
    eq_ratio_sweep_std = float(np.std(eq_ratios_sweep)) if eq_ratios_sweep else 0.0

    variability_ratio = (eq_ratio_sweep_std / pole_ratio_sweep_std
                        if pole_ratio_sweep_std > 0 else 0)

    if variability_ratio > 1.5:
        status_p4 = "PASS"
    elif variability_ratio > 1.0:
        status_p4 = "PARTIAL"
    else:
        status_p4 = "FAIL"

    print(f"      Pole ratio std across sweep: {pole_ratio_sweep_std:.4f}")
    print(f"      Equatorial ratio std across sweep: {eq_ratio_sweep_std:.4f}")
    print(f"      Variability ratio (eq/pole): {variability_ratio:.2f}x")
    print(f"      [{status_p4}]")

    # ── P5: RESONANT MODE PEAKS ──
    print("\n  P5: RESONANT MODE PEAKS (sharp RMS peaks at specific f0)")
    rms_max = float(np.max(pole_rms_values))
    rms_min = float(np.min(pole_rms_values))
    rms_ratio = rms_max / rms_min if rms_min > 0 else 0

    # Find peaks in RMS vs frequency
    rms_peaks = []
    for i in range(1, len(pole_rms_values) - 1):
        if (pole_rms_values[i] > pole_rms_values[i-1] and
            pole_rms_values[i] > pole_rms_values[i+1]):
            rms_peaks.append(i)

    if len(rms_peaks) >= 2 and rms_ratio > 2.0:
        status_p5 = "PASS"
    elif len(rms_peaks) >= 1 and rms_ratio > 1.5:
        status_p5 = "PARTIAL"
    else:
        status_p5 = "FAIL"

    print(f"      RMS range: min={rms_min:.6f}, max={rms_max:.6f}, "
          f"ratio={rms_ratio:.2f}x")
    print(f"      RMS peaks found: {len(rms_peaks)}")
    if rms_peaks:
        for pi in rms_peaks:
            r = all_results[pi]
            if "error" not in r:
                print(f"        Peak at {r['config']}: "
                      f"mult={r['freq_multiplier']:.3f}, "
                      f"RMS={r['pole_summary']['pole_rms_avg']:.6f}")
    print(f"      [{status_p5}]")

    # ── OVERALL VERDICT ──
    print(f"\n  {'='*60}")
    print(f"  OVERALL VERDICT:")
    print(f"    P1 (constant ratio):      {status_p1}")
    if status_p1 == "FAIL":
        print(f"    P2 (smooth tracking):     {status_p2}")
    print(f"    P3 (pole parity):         {status_p3}")
    print(f"    P4 (eq > pole variation): {status_p4}")
    print(f"    P5 (resonant modes):      {status_p5}")
    print(f"  {'='*60}")


# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-022: Icosahedral Pole Frequency Sweep")
    parser.add_argument("--grid", type=int, default=128,
                       help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=10000,
                       help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                       help="Run single config (C01-C12)")
    args = parser.parse_args()

    N = args.grid
    n_steps = args.steps

    print(f"{'='*70}")
    print(f"  HPC-022: ICOSAHEDRAL POLE FREQUENCY SWEEP")
    print(f"  Testing whether pole output tracks input frequency")
    print(f"  Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"  Sweep: 12 frequencies, {SWEEP_MULTIPLIERS[0]:.3f}x to "
          f"{SWEEP_MULTIPLIERS[-1]:.3f}x f0_base")
    print(f"{'='*70}")

    # -- Build geometry ONCE (reused for all 12 configs) --
    print("\n  Building icosahedral cavity (shared across all configs)...")
    rho, K, mask, hull_norm, mat_info = build_materials(N)

    # Fundamental frequency of cavity
    dx = 1.0 / N
    R = 0.35 * N
    c_sound = 1.0
    L_cavity = 2 * R * dx
    f0_base = c_sound / (2 * L_cavity)
    print(f"  Cavity radius: {R:.0f} cells, L_eff={L_cavity:.4f}, "
          f"f0_base={f0_base:.4f}")

    # -- Source positions (geometry-dependent, shared) --
    source_positions = get_source_positions(hull_norm)
    print(f"  Source positions computed: 3 at 120 deg")

    # -- Detector positions (shared) --
    det_positions = get_detector_positions()
    print(f"  Detector positions computed: {len(det_positions)} "
          f"(2 poles + 4 equatorial + 1 center)")

    # -- Build config list --
    configs = {}
    for i, (cname, mult) in enumerate(zip(CONFIG_NAMES, SWEEP_MULTIPLIERS)):
        configs[cname] = mult

    # -- Determine which configs to run --
    if args.config:
        if args.config not in configs:
            print(f"Unknown config: {args.config}. "
                  f"Available: {list(configs.keys())}")
            sys.exit(1)
        run_list = [(args.config, configs[args.config])]
    else:
        run_list = list(configs.items())

    # -- Run sweep --
    all_results = []
    t_total = time_mod.monotonic()

    for cname, mult in run_list:
        try:
            result = run_config(cname, mult, f0_base, rho, K, hull_norm,
                               source_positions, det_positions,
                               N=N, n_steps=n_steps)
            all_results.append(result)
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"  FAILED: {e}")
            all_results.append({
                "config": cname,
                "freq_multiplier": mult,
                "f0_input": f0_base * mult,
                "f0_base": f0_base,
                "error": str(e),
            })

    total_elapsed = time_mod.monotonic() - t_total

    # -- Save results --
    outfile = (RESULTS_DIR /
               f"hpc022_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    with open(outfile, "w") as f:
        json.dump(all_results, f, indent=2)

    # ======================================================================
    # SUMMARY TABLE
    # ======================================================================
    print(f"\n{'='*70}")
    print(f"  HPC-022 POLE FREQUENCY SWEEP COMPLETE — {total_elapsed/60:.1f} minutes")
    print(f"{'='*70}")

    print(f"\n  SWEEP RESULTS:")
    print(f"  {'Config':>6} {'f0_mult':>8} {'f0_abs':>8} "
          f"{'PoleRatio':>10} {'PoleRMS':>10} {'PolePeaks':>10} "
          f"{'Parity':>8} {'CtrRMS':>10}")
    print(f"  {'-'*78}")

    for r in all_results:
        if "error" in r:
            print(f"  {r['config']:>6} {r['freq_multiplier']:>8.3f}  "
                  f"ERROR: {r['error'][:40]}")
        else:
            ps = r["pole_summary"]
            print(f"  {r['config']:>6} "
                  f"{r['freq_multiplier']:>8.3f} "
                  f"{r['f0_input']:>8.4f} "
                  f"{ps.get('pole_ratio_avg', 0):>10.3f} "
                  f"{ps.get('pole_rms_avg', 0):>10.6f} "
                  f"{ps.get('pole_peaks_avg', 0):>10.1f} "
                  f"{ps.get('pole_parity', 'N/A'):>8} "
                  f"{r.get('center_rms', 0):>10.6f}")

    # -- Pole detail per sweep point --
    print(f"\n  POLE DETAIL (vertex_00 vs vertex_01):")
    print(f"  {'Config':>6} {'P00_ratio':>10} {'P01_ratio':>10} "
          f"{'P00_peaks':>10} {'P01_peaks':>10} {'RatioDiff%':>10}")
    print(f"  {'-'*62}")

    for r in all_results:
        if "error" in r:
            continue
        ps = r["pole_summary"]
        print(f"  {r['config']:>6} "
              f"{ps.get('pole_00_dominant_ratio', 0):>10.3f} "
              f"{ps.get('pole_01_dominant_ratio', 0):>10.3f} "
              f"{ps.get('pole_00_peak_count', 0):>10} "
              f"{ps.get('pole_01_peak_count', 0):>10} "
              f"{ps.get('pole_ratio_diff_pct', 0):>10.1f}")

    # -- Equatorial comparison --
    print(f"\n  EQUATORIAL COMPARISON (4 sampled vertices):")
    print(f"  {'Config':>6} {'EqRatioMean':>12} {'EqRatioStd':>11} "
          f"{'EqRMS':>10} {'EqPeaks':>8}")
    print(f"  {'-'*52}")

    for r in all_results:
        if "error" in r:
            continue
        es = r["equatorial_summary"]
        print(f"  {r['config']:>6} "
              f"{es['equatorial_ratio_mean']:>12.3f} "
              f"{es['equatorial_ratio_std']:>11.3f} "
              f"{es['equatorial_rms_mean']:>10.6f} "
              f"{es['equatorial_peak_count_range']:>8}")

    # -- Check predictions --
    if len(all_results) > 1:
        check_predictions(all_results)

    print(f"\n  Results saved: {outfile}")
    print(f"  Total elapsed: {total_elapsed:.1f}s ({total_elapsed/60:.1f} min)")
