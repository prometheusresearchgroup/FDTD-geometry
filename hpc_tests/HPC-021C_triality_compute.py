#!/usr/bin/env python3
"""
HPC-021C: 4D Triality Compute Test — Drive Two Channels, Read the Hidden Third
===============================================================================
Date: 2026-03-25
Test description: HPC-021C_test_description.txt (pre-registered)

Exploits D4 triality: the 24-cell decomposes into 3 identical tesseracts.
In the 3D projection, these appear as:
  - Form A: 8 vertices at (±0.5, ±0.5, ±0.5) — cube corners
  - Form B: 6 vertices at (±1,0,0), (0,±1,0), (0,0,±1) — octahedron corners
  - Form C: Interstitial midpoints between nearest A-B pairs — the HIDDEN channel

Drive two channels, read where the third MUST appear geometrically.

9 configurations testing triality coupling, frequency differentiation,
and temporal alternation.

Uses PhononicFDTD3D engine (real acoustic physics).

Usage:
    python3 HPC-021C_triality_compute.py                    # Quick (128^3)
    python3 HPC-021C_triality_compute.py --grid 200 --steps 30000  # Production
    python3 HPC-021C_triality_compute.py --config C03       # Single config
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
from lattice_sim.engine import PulsedSource

RESULTS_DIR = _script_dir / "results_hpc021c"
RESULTS_DIR.mkdir(exist_ok=True)


# ══════════════════════════════════════════════════════════════════════════════
# 24-CELL GEOMETRY: FORM A, FORM B, FORM C VERTICES
# ══════════════════════════════════════════════════════════════════════════════

def get_form_a_vertices():
    """Form A: 8 cube-corner vertices from the 24-cell 3D projection.
    These are the (±0.5, ±0.5, ±0.5) shell — first tesseract decomposition."""
    verts = []
    for sx in [-0.5, 0.5]:
        for sy in [-0.5, 0.5]:
            for sz in [-0.5, 0.5]:
                verts.append([sx, sy, sz])
    return np.array(verts)


def get_form_b_vertices():
    """Form B: 6 octahedron-corner vertices from the 24-cell 3D projection.
    These are the (±1,0,0), (0,±1,0), (0,0,±1) shell — second decomposition."""
    verts = []
    for axis in range(3):
        for sign in [-1.0, 1.0]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * 1.0
            verts.append(v)
    return np.array(verts)


def get_form_c_vertices(form_a, form_b, dedup_tol=0.01):
    """Form C: Interstitial (hidden channel) positions.

    For each Form B vertex, find the 4 nearest Form A vertices.
    The midpoint of each B-A pair is a Form C position.
    Deduplicate within tolerance.

    Returns unique Form C positions — the hidden third channel.
    """
    midpoints = []
    for b_vert in form_b:
        # Distances from this B vertex to all A vertices
        dists = np.linalg.norm(form_a - b_vert, axis=1)
        # Sort and take 4 nearest
        nearest_idx = np.argsort(dists)[:4]
        for idx in nearest_idx:
            mid = (b_vert + form_a[idx]) / 2.0
            midpoints.append(mid)

    midpoints = np.array(midpoints)

    # Deduplicate: merge points within tolerance
    unique = [midpoints[0]]
    for mp in midpoints[1:]:
        dists_to_unique = np.linalg.norm(np.array(unique) - mp, axis=1)
        if np.min(dists_to_unique) > dedup_tol:
            unique.append(mp)

    return np.array(unique)


def get_24cell_hull_vertices():
    """All 14 vertices of the 24-cell 3D projection (Form A + Form B)."""
    return np.vstack([get_form_a_vertices(), get_form_b_vertices()])


# ══════════════════════════════════════════════════════════════════════════════
# ENCLOSURE: CUBOCTAHEDRON (CONVEX HULL OF 24-CELL PROJECTION)
# ══════════════════════════════════════════════════════════════════════════════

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


def _point_in_convex_hull(point, normals, offsets):
    """Check if point is inside convex hull using precomputed half-planes."""
    for n, d in zip(normals, offsets):
        if np.dot(point, n) > d + 1e-10:
            return False
    return True


def build_enclosure_mask(N, hull_verts, cavity_radius_frac=0.35):
    """Build boolean mask for the cuboctahedron (24-cell convex hull).
    OPEN interior (no lattice scatterers). Rigid walls."""
    center = N // 2
    R = cavity_radius_frac * N

    # Normalize hull vertices to unit sphere
    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r

    # Compute hull face equations
    normals, offsets = _compute_hull_planes(hull_norm)

    # Vectorized: build coordinate arrays
    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] = (coords[0] - center) / R
    coords[1] = (coords[1] - center) / R
    coords[2] = (coords[2] - center) / R

    pts_flat = coords.reshape(3, -1).T  # (N^3, 3)
    dots = pts_flat @ normals.T  # (N^3, n_faces)
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)
    mask = inside.reshape(N, N, N)

    return mask, hull_norm


def build_materials(N, dx, cavity_radius_frac=0.35):
    """Build rho and K arrays for the cuboctahedron enclosure.
    OPEN interior — no crystal lattice. Rigid walls.

    Returns: rho, K, mask
    """
    center = N // 2
    R = cavity_radius_frac * N

    hull_verts = get_24cell_hull_vertices()
    print("  Building cuboctahedron enclosure (24-cell hull, 14 vertices)...")
    mask, hull_norm = build_enclosure_mask(N, hull_verts, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)

    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = int(mask.sum())
    n_total = N ** 3
    print(f"  Enclosure: {n_cavity:,} cavity cells "
          f"({100 * n_cavity / n_total:.1f}% of grid)")
    print(f"  Interior: OPEN (no lattice scatterers)")

    return rho, K, mask


# ══════════════════════════════════════════════════════════════════════════════
# VERTEX POSITIONS → GRID COORDINATES
# ══════════════════════════════════════════════════════════════════════════════

def normalize_vertices(verts):
    """Normalize vertex positions to unit sphere for consistent scaling."""
    max_r = np.max(np.linalg.norm(verts, axis=1))
    if max_r > 0:
        return verts / max_r
    return verts


def pos_to_grid(pos_norm, center, R):
    """Convert normalized position [-1, 1] to grid index."""
    return [int(center + p * R) for p in pos_norm]


def clamp_grid(gpos, N):
    """Clamp grid position to valid range."""
    return [max(1, min(g, N - 2)) for g in gpos]


# ══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION DEFINITIONS
# ══════════════════════════════════════════════════════════════════════════════

def get_configs():
    """Define all 9 test configurations for triality compute.

    Triality drive patterns:
      C01: Drive Form A, read B+C+center
      C02: Drive Form B, read A+C+center
      C03: Drive A+B simultaneously, read C+center
      C04: Drive A only, read all (self-monitor + cross)
      C05: Drive B only, read all (self-monitor + cross)

    Frequency-differentiated drive:
      C06: A at f0, B at (3/2)×f0 — perfect fifth
      C07: A at f0, B at 2×f0 — octave

    Alternating drive:
      C08: A first half, B second half
      C09: Phase 1: A on/B off, Phase 2: B on/A off (sequential)
    """
    configs = {}

    # ── Triality drive patterns ──
    configs["C01"] = {
        "sources": "A",
        "detectors": "B+C+center",
        "drive_mode": "single_freq",
        "desc": "Drive Form A (8 sources), read Form B + Form C + center",
    }
    configs["C02"] = {
        "sources": "B",
        "detectors": "A+C+center",
        "drive_mode": "single_freq",
        "desc": "Drive Form B (6 sources), read Form A + Form C + center",
    }
    configs["C03"] = {
        "sources": "A+B",
        "detectors": "C+center",
        "drive_mode": "single_freq",
        "desc": "Drive Form A+B (14 sources), read Form C + center",
    }
    configs["C04"] = {
        "sources": "A",
        "detectors": "A+B+C+center",
        "drive_mode": "single_freq",
        "desc": "Drive Form A (8), read all channels (self-monitor + cross)",
    }
    configs["C05"] = {
        "sources": "B",
        "detectors": "A+B+C+center",
        "drive_mode": "single_freq",
        "desc": "Drive Form B (6), read all channels (self-monitor + cross)",
    }

    # ── Frequency-differentiated ──
    configs["C06"] = {
        "sources": "A+B",
        "detectors": "C+center",
        "drive_mode": "freq_diff_fifth",
        "desc": "Form A @ f0, Form B @ (3/2)×f0, read Form C + center",
    }
    configs["C07"] = {
        "sources": "A+B",
        "detectors": "C+center",
        "drive_mode": "freq_diff_octave",
        "desc": "Form A @ f0, Form B @ 2×f0, read Form C + center",
    }

    # ── Alternating drive ──
    configs["C08"] = {
        "sources": "A+B",
        "detectors": "C+center",
        "drive_mode": "alternating",
        "desc": "Alternating: A first half, B second half, read Form C + center",
    }
    configs["C09"] = {
        "sources": "A+B",
        "detectors": "C+center",
        "drive_mode": "sequential",
        "desc": "Sequential: Phase 1 A on/B off, Phase 2 B on/A off, read Form C + center",
    }

    return configs


# ══════════════════════════════════════════════════════════════════════════════
# CUSTOM WAVEFORM CLASSES FOR ALTERNATING/SEQUENTIAL DRIVES
# ══════════════════════════════════════════════════════════════════════════════

class GatedPulsedSource:
    """PulsedSource that only fires within a specified step range [start, end).
    Outside that range, outputs zero.

    Uses the same __call__(t) interface as PulsedSource.
    The gate is implemented via time thresholds derived from the step range
    and the engine's dt (computed from dx and material properties).
    """

    def __init__(self, freq, t_ratio=0.3, step_start=0, step_end=None, dx=None, N=None):
        self.inner = PulsedSource(freq=freq, t_ratio=t_ratio)
        self.step_start = step_start
        self.step_end = step_end
        # Pre-compute time thresholds if dx/N provided, otherwise use step counter
        if dx is not None:
            # dt = dx * CFL / c_max; for rho=1, K=1: c=1, CFL~0.3 in 3D
            # The engine computes dt internally; approximate here
            self._dt_approx = dx * 0.28  # conservative CFL for 3D
            self.t_start = step_start * self._dt_approx
            self.t_end = step_end * self._dt_approx if step_end is not None else None
        else:
            self._dt_approx = None
            self.t_start = None
            self.t_end = None
        self._call_count = 0

    def __call__(self, t):
        # Gate based on call count (most reliable — one call per step)
        self._call_count += 1
        step = self._call_count - 1  # 0-indexed

        if step < self.step_start:
            return 0.0
        if self.step_end is not None and step >= self.step_end:
            return 0.0

        return self.inner(t)


# ══════════════════════════════════════════════════════════════════════════════
# ENGINE SETUP AND RUN
# ══════════════════════════════════════════════════════════════════════════════

def run_config(config_name, config, N=128, n_steps=15000):
    """Run a single triality configuration."""
    print(f"\n{'=' * 70}")
    print(f"  CONFIG {config_name}: {config['desc']}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'=' * 70}")

    dx = 1.0 / N
    cavity_frac = 0.35

    # ── Build enclosure (same for all configs) ──
    rho, K, mask = build_materials(N, dx, cavity_frac)

    # ── Create engine ──
    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho, bulk_mod=K,
        pml_width=15,
    )

    center = N // 2
    R = cavity_frac * N

    # Fundamental frequency
    c_sound = 1.0
    L_cavity = 2 * R * dx
    f0 = c_sound / (2 * L_cavity)
    print(f"  Cavity radius: {R:.0f} cells, L={L_cavity:.4f}, f0={f0:.2f}")

    # ── Get vertex sets ──
    form_a_raw = get_form_a_vertices()
    form_b_raw = get_form_b_vertices()
    form_c_raw = get_form_c_vertices(form_a_raw, form_b_raw)

    # Normalize to unit sphere (max radius = 1.0)
    all_verts = np.vstack([form_a_raw, form_b_raw])
    max_r = np.max(np.linalg.norm(all_verts, axis=1))
    form_a = form_a_raw / max_r
    form_b = form_b_raw / max_r
    form_c = form_c_raw / max_r

    print(f"  Form A: {len(form_a)} vertices (cube corners)")
    print(f"  Form B: {len(form_b)} vertices (octahedron corners)")
    print(f"  Form C: {len(form_c)} vertices (interstitial/hidden)")

    # ── Place sources ──
    drive_mode = config["drive_mode"]
    source_spec = config["sources"]
    n_sources = 0

    def place_source_set(vertex_set, label, freq, step_start=0, step_end=None):
        """Place sources at a vertex set."""
        nonlocal n_sources
        placed = []
        for i, v in enumerate(vertex_set):
            gpos = clamp_grid(pos_to_grid(v, center, R), N)
            if drive_mode == "alternating" or drive_mode == "sequential":
                wf = GatedPulsedSource(freq=freq, t_ratio=0.3,
                                       step_start=step_start, step_end=step_end)
            else:
                wf = PulsedSource(freq=freq, t_ratio=0.3)
            engine.add_source(gpos[0], gpos[1], gpos[2],
                              waveform=wf, amplitude=1.0)
            placed.append(gpos)
            n_sources += 1
        return placed

    half_steps = n_steps // 2

    if drive_mode == "single_freq":
        # Same frequency on all active sources
        if source_spec in ("A", "A+B"):
            a_placed = place_source_set(form_a, "A", f0)
            print(f"  Placed {len(a_placed)} Form A sources at f0={f0:.2f}")
        if source_spec in ("B", "A+B"):
            b_placed = place_source_set(form_b, "B", f0)
            print(f"  Placed {len(b_placed)} Form B sources at f0={f0:.2f}")

    elif drive_mode == "freq_diff_fifth":
        # Form A at f0, Form B at (3/2) × f0
        a_placed = place_source_set(form_a, "A", f0)
        b_placed = place_source_set(form_b, "B", 1.5 * f0)
        print(f"  Placed {len(a_placed)} Form A sources at f0={f0:.2f}")
        print(f"  Placed {len(b_placed)} Form B sources at (3/2)×f0={1.5 * f0:.2f}")

    elif drive_mode == "freq_diff_octave":
        # Form A at f0, Form B at 2 × f0
        a_placed = place_source_set(form_a, "A", f0)
        b_placed = place_source_set(form_b, "B", 2.0 * f0)
        print(f"  Placed {len(a_placed)} Form A sources at f0={f0:.2f}")
        print(f"  Placed {len(b_placed)} Form B sources at 2×f0={2.0 * f0:.2f}")

    elif drive_mode == "alternating":
        # Form A fires first half, Form B fires second half
        a_placed = place_source_set(form_a, "A", f0,
                                    step_start=0, step_end=half_steps)
        b_placed = place_source_set(form_b, "B", f0,
                                    step_start=half_steps, step_end=n_steps)
        print(f"  Placed {len(a_placed)} Form A sources (steps 0-{half_steps})")
        print(f"  Placed {len(b_placed)} Form B sources (steps {half_steps}-{n_steps})")

    elif drive_mode == "sequential":
        # Phase 1: A on, B off (first half)
        # Phase 2: A off, B on (second half)
        a_placed = place_source_set(form_a, "A", f0,
                                    step_start=0, step_end=half_steps)
        b_placed = place_source_set(form_b, "B", f0,
                                    step_start=half_steps, step_end=n_steps)
        print(f"  Placed {len(a_placed)} Form A sources (phase 1: steps 0-{half_steps})")
        print(f"  Placed {len(b_placed)} Form B sources (phase 2: steps {half_steps}-{n_steps})")

    print(f"  Total sources: {n_sources}")

    # ── Place detectors ──
    det_spec = config["detectors"]
    n_detectors = 0

    def place_detector_set(vertex_set, prefix):
        """Place detectors at a vertex set."""
        nonlocal n_detectors
        for i, v in enumerate(vertex_set):
            gpos = clamp_grid(pos_to_grid(v, center, R), N)
            label = f"{prefix}_{i:02d}"
            engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)
            n_detectors += 1

    if "A" in det_spec:
        place_detector_set(form_a, "formA")
    if "B" in det_spec:
        place_detector_set(form_b, "formB")
    if "C" in det_spec:
        place_detector_set(form_c, "formC")
    if "center" in det_spec:
        gpos = clamp_grid(pos_to_grid([0.0, 0.0, 0.0], center, R), N)
        engine.add_detector(gpos[0], gpos[1], gpos[2], label="center")
        n_detectors += 1

    print(f"  Total detectors: {n_detectors}")

    # ── Run simulation ──
    t_start = time_mod.monotonic()
    report_interval = max(1, n_steps // 10)

    for step in range(n_steps):
        engine.step()

        if step > 0 and step % report_interval == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            ci, cj, ck = center, center, center
            p_center = float(engine.p[ci, cj, ck])
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, "
                  f"p_center={p_center:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed / 60:.1f} min)")

    # ── Collect results ──
    result = collect_results(engine, config_name, config, f0, elapsed,
                             form_a, form_b, form_c, n_steps)

    return result


# ══════════════════════════════════════════════════════════════════════════════
# RESULTS COLLECTION AND ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

def collect_results(engine, config_name, config, f0, elapsed,
                    form_a, form_b, form_c, n_steps):
    """Collect and analyze detector data with focus on triality channels."""

    result = {
        "config": config_name,
        "description": config["desc"],
        "sources": config["sources"],
        "drive_mode": config["drive_mode"],
        "elapsed_seconds": round(elapsed, 2),
        "f0": f0,
        "n_form_a": len(form_a),
        "n_form_b": len(form_b),
        "n_form_c": len(form_c),
        "n_steps": n_steps,
        "detectors": {},
    }

    # Channel-level aggregation
    channel_rms = {"A": [], "B": [], "C": [], "center": []}
    channel_coherence = {"A": [], "B": [], "C": [], "center": []}
    channel_peak_counts = {"A": [], "B": [], "C": [], "center": []}
    channel_spectra = {"A": [], "B": [], "C": [], "center": []}

    center_data = None

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        # Determine which channel this detector belongs to
        if det.label.startswith("formA"):
            channel = "A"
        elif det.label.startswith("formB"):
            channel = "B"
        elif det.label.startswith("formC"):
            channel = "C"
        elif det.label == "center":
            channel = "center"
        else:
            channel = "other"

        # FFT analysis
        dt = engine.dt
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
            if (spec_norm[i] > spec_norm[i - 1] and
                    spec_norm[i] > spec_norm[i + 1] and
                    spec_norm[i] > 0.1):
                peaks.append({
                    "freq": float(freqs[i]),
                    "freq_ratio": float(freqs[i] / f0) if f0 > 0 else 0,
                    "magnitude": float(spec_norm[i]),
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

        # Phase relative to center (if center exists, computed later)
        # Store raw time series tail for phase analysis
        ts_tail = ts[-min(2000, len(ts)):]

        det_result = {
            "label": det.label,
            "channel": channel,
            "n_spectral_peaks": len(peaks),
            "coherence": autocorr,
            "spectral_centroid": spectral_centroid,
            "spectral_centroid_ratio": spectral_centroid / f0 if f0 > 0 else 0,
            "rms_pressure": rms_pressure,
            "peak_intensity": peak_intensity,
            "peak_frequencies": peaks[:30],
        }

        result["detectors"][det.label] = det_result

        if channel in channel_rms:
            channel_rms[channel].append(rms_pressure)
            channel_coherence[channel].append(autocorr)
            channel_peak_counts[channel].append(len(peaks))
            channel_spectra[channel].append(spectrum.tolist()[:500])

        if det.label == "center":
            center_data = det_result

    # ── Mixing product analysis for frequency-differentiated configs ──
    mixing_products = []
    if config["drive_mode"] in ("freq_diff_fifth", "freq_diff_octave"):
        if config["drive_mode"] == "freq_diff_fifth":
            f_a, f_b = f0, 1.5 * f0
        else:
            f_a, f_b = f0, 2.0 * f0

        input_freqs = {f_a, f_b}
        input_harmonics = set()
        for f_in in [f_a, f_b]:
            for h in range(1, 6):
                input_harmonics.add(h * f_in)

        # Check Form C detectors for non-input frequencies
        for label, det_data in result["detectors"].items():
            if det_data["channel"] != "C":
                continue
            for pk in det_data["peak_frequencies"]:
                freq = pk["freq"]
                # Is this frequency a simple harmonic of either input?
                is_input = False
                for f_in in input_harmonics:
                    if abs(freq - f_in) < 0.5 * f0:
                        is_input = True
                        break
                if not is_input and pk["magnitude"] > 0.15:
                    # Check if it's a sum/difference combination
                    combo_type = "unknown"
                    for n1 in range(-3, 4):
                        for n2 in range(-3, 4):
                            if n1 == 0 and n2 == 0:
                                continue
                            combo = n1 * f_a + n2 * f_b
                            if combo > 0 and abs(freq - combo) < 0.3 * f0:
                                combo_type = f"{n1}*f_a + {n2}*f_b"
                                break
                        if combo_type != "unknown":
                            break
                    mixing_products.append({
                        "detector": label,
                        "freq": freq,
                        "freq_ratio": freq / f0,
                        "magnitude": pk["magnitude"],
                        "type": combo_type,
                    })

    # ── Cross-correlation between Form C detectors ──
    form_c_cross_corr = 0.0
    form_c_labels = [l for l, d in result["detectors"].items()
                     if d["channel"] == "C"]
    if len(form_c_labels) >= 2:
        corrs = []
        for i in range(len(form_c_labels)):
            for j in range(i + 1, min(len(form_c_labels), i + 5)):
                det_i = engine.detectors[[d.label for d in engine.detectors].index(form_c_labels[i])]
                det_j = engine.detectors[[d.label for d in engine.detectors].index(form_c_labels[j])]
                ts_i = np.array(det_i.history)
                ts_j = np.array(det_j.history)
                if len(ts_i) > 10 and len(ts_j) > 10:
                    min_len = min(len(ts_i), len(ts_j))
                    if np.std(ts_i[:min_len]) > 1e-20 and np.std(ts_j[:min_len]) > 1e-20:
                        corrs.append(float(np.corrcoef(
                            ts_i[:min_len], ts_j[:min_len])[0, 1]))
        if corrs:
            form_c_cross_corr = float(np.mean(corrs))

    # ── Temporal analysis for alternating/sequential configs ──
    temporal_memory = {}
    if config["drive_mode"] in ("alternating", "sequential"):
        half = n_steps // 2
        for label, det_data in result["detectors"].items():
            if det_data["channel"] != "C" and label != "center":
                continue
            idx = [d.label for d in engine.detectors].index(label)
            ts = np.array(engine.detectors[idx].history)
            if len(ts) < half + 100:
                continue
            rms_first = float(np.sqrt(np.mean(ts[:half] ** 2)))
            rms_second = float(np.sqrt(np.mean(ts[half:] ** 2)))
            # Cross-correlation between first half and second half
            len1 = min(half, len(ts) - half)
            ts1 = ts[:len1]
            ts2 = ts[half:half + len1]
            if np.std(ts1) > 1e-20 and np.std(ts2) > 1e-20:
                xcorr = float(np.corrcoef(ts1, ts2)[0, 1])
            else:
                xcorr = 0.0
            temporal_memory[label] = {
                "rms_first_half": rms_first,
                "rms_second_half": rms_second,
                "cross_corr_halves": xcorr,
            }

    # ── Spectral distance between channels ──
    def mean_spectral_vector(channel_name, max_len=500):
        """Compute mean spectrum vector for a channel."""
        specs = channel_spectra.get(channel_name, [])
        if not specs:
            return np.zeros(max_len)
        # Pad/truncate to same length
        padded = []
        for s in specs:
            arr = np.array(s[:max_len])
            if len(arr) < max_len:
                arr = np.pad(arr, (0, max_len - len(arr)))
            padded.append(arr)
        return np.mean(padded, axis=0)

    spec_a = mean_spectral_vector("A")
    spec_b = mean_spectral_vector("B")
    spec_c = mean_spectral_vector("C")

    dist_ca = float(np.linalg.norm(spec_c - spec_a)) if np.any(spec_c) else 0.0
    dist_cb = float(np.linalg.norm(spec_c - spec_b)) if np.any(spec_c) else 0.0
    dist_ab = float(np.linalg.norm(spec_a - spec_b)) if np.any(spec_a) and np.any(spec_b) else 0.0
    # Is C the midpoint of A and B?
    midpoint_ab = (spec_a + spec_b) / 2.0
    dist_c_mid = float(np.linalg.norm(spec_c - midpoint_ab)) if np.any(spec_c) else 0.0

    # ── Summary ──
    def safe_mean(lst):
        return float(np.mean(lst)) if lst else 0.0

    result["summary"] = {
        "config": config_name,
        "drive_mode": config["drive_mode"],
        "sources": config["sources"],

        # Per-channel RMS
        "formA_mean_rms": safe_mean(channel_rms["A"]),
        "formB_mean_rms": safe_mean(channel_rms["B"]),
        "formC_mean_rms": safe_mean(channel_rms["C"]),
        "center_rms": safe_mean(channel_rms["center"]),

        # Per-channel coherence
        "formA_mean_coherence": safe_mean(channel_coherence["A"]),
        "formB_mean_coherence": safe_mean(channel_coherence["B"]),
        "formC_mean_coherence": safe_mean(channel_coherence["C"]),
        "center_coherence": safe_mean(channel_coherence["center"]),

        # Per-channel peak counts
        "formA_mean_peaks": safe_mean(channel_peak_counts["A"]),
        "formB_mean_peaks": safe_mean(channel_peak_counts["B"]),
        "formC_mean_peaks": safe_mean(channel_peak_counts["C"]),
        "center_peaks": (center_data["n_spectral_peaks"]
                         if center_data else 0),

        # Form C cross-correlation
        "formC_cross_corr": form_c_cross_corr,

        # Spectral distances
        "spectral_dist_C_A": dist_ca,
        "spectral_dist_C_B": dist_cb,
        "spectral_dist_A_B": dist_ab,
        "spectral_dist_C_midAB": dist_c_mid,

        # Mixing products (freq-diff configs only)
        "n_mixing_products": len(mixing_products),
        "mixing_products": mixing_products[:20],

        # Temporal memory (alternating/sequential only)
        "temporal_memory": temporal_memory,
    }

    return result


# ══════════════════════════════════════════════════════════════════════════════
# PREDICTION CHECKING
# ══════════════════════════════════════════════════════════════════════════════

def check_predictions(all_results):
    """Check pre-registered predictions against results."""
    print(f"\n{'=' * 70}")
    print("  HPC-021C PRE-REGISTERED PREDICTION CHECK")
    print(f"{'=' * 70}")

    by_config = {}
    for r in all_results:
        if "error" not in r:
            by_config[r["config"]] = r["summary"]

    # ── P1: Dual drive activates hidden channel ──
    print("\n  P1: DUAL DRIVE ACTIVATES HIDDEN CHANNEL")
    print("      C03 (A+B) should produce higher Form C energy than C01 (A) or C02 (B)")
    if all(c in by_config for c in ["C01", "C02", "C03"]):
        c01_c = by_config["C01"]["formC_mean_rms"]
        c02_c = by_config["C02"]["formC_mean_rms"]
        c03_c = by_config["C03"]["formC_mean_rms"]
        p1_pass = c03_c > c01_c and c03_c > c02_c
        status = "PASS" if p1_pass else "FAIL"
        print(f"    C01 (A only) Form C RMS: {c01_c:.8f}")
        print(f"    C02 (B only) Form C RMS: {c02_c:.8f}")
        print(f"    C03 (A+B)   Form C RMS: {c03_c:.8f}")
        if c01_c > 0:
            print(f"    C03/C01 ratio: {c03_c / c01_c:.2f}x")
        if c02_c > 0:
            print(f"    C03/C02 ratio: {c03_c / c02_c:.2f}x")
        print(f"    [{status}]")
    else:
        print("    SKIPPED — missing configs")

    # ── P2: Genuine mixing products at Form C ──
    print("\n  P2: GENUINE MIXING PRODUCTS AT FORM C")
    print("      C06/C07 should show non-input frequencies at Form C")
    for cfg in ["C06", "C07"]:
        if cfg in by_config:
            n_mix = by_config[cfg]["n_mixing_products"]
            status = "PASS" if n_mix > 0 else "FAIL"
            print(f"    {cfg}: {n_mix} mixing products detected [{status}]")
            for mp in by_config[cfg].get("mixing_products", [])[:5]:
                print(f"      f/f0={mp['freq_ratio']:.2f} mag={mp['magnitude']:.3f} "
                      f"type={mp['type']}")
        else:
            print(f"    {cfg}: SKIPPED — missing config")

    # ── P3: Frequency-differentiated strongest mixing ──
    print("\n  P3: FREQ-DIFFERENTIATED DRIVE → STRONGEST MIXING")
    print("      C06/C07 should have more spectral content at Form C than C01-C05")
    freq_diff_peaks = []
    single_freq_peaks = []
    for cfg in ["C06", "C07"]:
        if cfg in by_config:
            freq_diff_peaks.append(by_config[cfg]["formC_mean_peaks"])
    for cfg in ["C01", "C02", "C03", "C04", "C05"]:
        if cfg in by_config:
            single_freq_peaks.append(by_config[cfg]["formC_mean_peaks"])
    if freq_diff_peaks and single_freq_peaks:
        fd_mean = np.mean(freq_diff_peaks)
        sf_mean = np.mean(single_freq_peaks)
        status = "PASS" if fd_mean > sf_mean else "FAIL"
        print(f"    Freq-diff mean Form C peaks: {fd_mean:.1f}")
        print(f"    Single-freq mean Form C peaks: {sf_mean:.1f}")
        print(f"    [{status}]")
    else:
        print("    SKIPPED — insufficient data")

    # ── P4: Form C is genuinely third channel ──
    print("\n  P4: FORM C IS GENUINELY THIRD CHANNEL (not blend of A+B)")
    for cfg in ["C03", "C04", "C05"]:
        if cfg in by_config:
            s = by_config[cfg]
            dist_ca = s["spectral_dist_C_A"]
            dist_cb = s["spectral_dist_C_B"]
            dist_mid = s["spectral_dist_C_midAB"]
            distinct = dist_ca > 0 and dist_cb > 0 and dist_mid > 0
            status = "PASS" if distinct else "FAIL"
            print(f"    {cfg}: dist(C,A)={dist_ca:.4f} dist(C,B)={dist_cb:.4f} "
                  f"dist(C,midAB)={dist_mid:.4f} [{status}]")

    # ── P5: Cavity memory across alternation ──
    print("\n  P5: CAVITY MEMORY ACROSS ALTERNATION")
    print("      C08 Form C should show cross-correlation between halves")
    if "C08" in by_config:
        tm = by_config["C08"].get("temporal_memory", {})
        if tm:
            xcorrs = [v["cross_corr_halves"] for v in tm.values()]
            mean_xcorr = float(np.mean(xcorrs)) if xcorrs else 0.0
            status = "PASS" if abs(mean_xcorr) > 0.05 else "FAIL"
            print(f"    C08 mean cross-correlation (first vs second half): {mean_xcorr:.4f}")
            for label, v in list(tm.items())[:5]:
                print(f"      {label}: rms1={v['rms_first_half']:.6f} "
                      f"rms2={v['rms_second_half']:.6f} "
                      f"xcorr={v['cross_corr_halves']:.4f}")
            print(f"    [{status}]")
        else:
            print("    No temporal memory data collected")
    else:
        print("    SKIPPED — C08 missing")

    # ── P6: Single-channel drives show weak Form C ──
    print("\n  P6: SINGLE-CHANNEL DRIVES → WEAK FORM C")
    print("      C04/C05 Form C < 50% of C03 Form C")
    if all(c in by_config for c in ["C03", "C04", "C05"]):
        c03_c = by_config["C03"]["formC_mean_rms"]
        c04_c = by_config["C04"]["formC_mean_rms"]
        c05_c = by_config["C05"]["formC_mean_rms"]
        single_mean = (c04_c + c05_c) / 2.0
        ratio = single_mean / c03_c if c03_c > 0 else float('inf')
        status = "PASS" if ratio < 0.5 else "FAIL"
        print(f"    C03 (dual)   Form C RMS: {c03_c:.8f}")
        print(f"    C04 (A only) Form C RMS: {c04_c:.8f}")
        print(f"    C05 (B only) Form C RMS: {c05_c:.8f}")
        print(f"    Single-drive mean / dual-drive: {ratio:.2f}")
        print(f"    [{status}]")
    else:
        print("    SKIPPED — missing configs")

    # ── Extra: Form C coherence across configs ──
    print(f"\n  EXTRA: FORM C COHERENCE ACROSS CONFIGS")
    for cfg in sorted(by_config.keys()):
        s = by_config[cfg]
        fc_coh = s["formC_mean_coherence"]
        fc_rms = s["formC_mean_rms"]
        fc_xcorr = s["formC_cross_corr"]
        print(f"    {cfg}: FormC_RMS={fc_rms:.8f}  "
              f"FormC_coh={fc_coh:.4f}  FormC_xcorr={fc_xcorr:.4f}")


# ══════════════════════════════════════════════════════════════════════════════
# SUMMARY TABLE
# ══════════════════════════════════════════════════════════════════════════════

def print_summary_table(all_results, total_elapsed):
    """Print a summary table of all results."""
    print(f"\n{'=' * 90}")
    print(f"HPC-021C TRIALITY COMPUTE SWEEP — {total_elapsed / 60:.1f} minutes total")
    print(f"{'=' * 90}")

    header = (f"{'Cfg':>4} {'Sources':>6} {'Drive':>14} "
              f"{'A_RMS':>10} {'B_RMS':>10} {'C_RMS':>10} "
              f"{'Ctr_RMS':>10} {'C_coh':>7} {'C_xcorr':>8} {'Time':>7}")
    print(header)
    print("-" * len(header))

    for r in all_results:
        if "error" in r:
            print(f"{r['config']:>4}  ERROR: {r['error'][:50]}")
            continue
        s = r["summary"]
        print(f"{r['config']:>4} {s['sources']:>6} {s['drive_mode']:>14} "
              f"{s['formA_mean_rms']:>10.6f} {s['formB_mean_rms']:>10.6f} "
              f"{s['formC_mean_rms']:>10.6f} {s['center_rms']:>10.6f} "
              f"{s['formC_mean_coherence']:>7.4f} "
              f"{s['formC_cross_corr']:>8.4f} "
              f"{r['elapsed_seconds']:>7.1f}")

    # Channel comparison table
    print(f"\n  CHANNEL ENERGY COMPARISON (Form C / Form A ratio):")
    for r in all_results:
        if "error" in r:
            continue
        s = r["summary"]
        ratio_ca = (s["formC_mean_rms"] / s["formA_mean_rms"]
                    if s["formA_mean_rms"] > 0 else 0)
        ratio_cb = (s["formC_mean_rms"] / s["formB_mean_rms"]
                    if s["formB_mean_rms"] > 0 else 0)
        print(f"    {r['config']}: C/A={ratio_ca:.4f}  C/B={ratio_cb:.4f}  "
              f"C_dist_midAB={s['spectral_dist_C_midAB']:.4f}")


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="HPC-021C: 4D Triality Compute Test — "
                    "Drive Two Channels, Read the Hidden Third")
    parser.add_argument("--grid", type=int, default=128,
                        help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=15000,
                        help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                        help="Run single config (C01-C09)")
    args = parser.parse_args()

    configs = get_configs()

    print(f"HPC-021C: 4D TRIALITY COMPUTE TEST")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Grid: {args.grid}^3, Steps: {args.steps}")

    # ── Report geometry ──
    form_a = get_form_a_vertices()
    form_b = get_form_b_vertices()
    form_c = get_form_c_vertices(form_a, form_b)
    print(f"\n  24-cell projection vertex sets:")
    print(f"    Form A (cube corners):     {len(form_a)} vertices")
    print(f"    Form B (octahedron):        {len(form_b)} vertices")
    print(f"    Form C (interstitial):      {len(form_c)} vertices")
    print(f"    Total detector positions:   {len(form_a) + len(form_b) + len(form_c) + 1}")

    if args.config:
        # ── Single config ──
        if args.config not in configs:
            print(f"Unknown config: {args.config}. "
                  f"Available: {list(configs.keys())}")
            sys.exit(1)
        result = run_config(args.config, configs[args.config],
                            N=args.grid, n_steps=args.steps)
        outfile = (RESULTS_DIR /
                   f"hpc021c_{args.config}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\nResult saved: {outfile}")
    else:
        # ── Full sweep ──
        all_results = []
        t_total = time_mod.monotonic()

        for cname in sorted(configs.keys()):
            try:
                result = run_config(cname, configs[cname],
                                    N=args.grid, n_steps=args.steps)
                all_results.append(result)
            except Exception as e:
                import traceback
                traceback.print_exc()
                print(f"  FAILED: {e}")
                all_results.append({
                    "config": cname,
                    "sources": configs[cname]["sources"],
                    "drive_mode": configs[cname]["drive_mode"],
                    "error": str(e),
                })

        total_elapsed = time_mod.monotonic() - t_total

        # Save all results
        outfile = (RESULTS_DIR /
                   f"hpc021c_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        with open(outfile, "w") as f:
            json.dump(all_results, f, indent=2)

        # Print summary
        print_summary_table(all_results, total_elapsed)

        # Check predictions
        check_predictions(all_results)

        print(f"\nResults saved: {outfile}")
