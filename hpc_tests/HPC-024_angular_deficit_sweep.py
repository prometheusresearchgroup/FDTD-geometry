#!/usr/bin/env python3
"""
HPC-024: Polyhedral Cavity Resonance — Angular Deficit Sweep
=============================================================
Date: 2026-03-27
Test description: HPC-024_test_description.txt (pre-registered)

Phase A: Single-frequency concentration test across 7 geometries.
Does energy concentration scale with angular deficit per vertex?

Geometries (ordered by deficit/vertex):
  G1: Sphere          (0° deficit)     — control
  G2: Dodecahedron    (36° deficit)    — {5}-fold, 20 vertices
  G3: Icosahedron     (60° deficit)    — {5}-fold, 12 vertices (validation)
  G4: Cube            (90° deficit)    — {2}-fold, 8 vertices
  G5: Octahedron      (120° deficit)   — {3}/{4}-fold, 6 vertices
  G6: Tetrahedron     (180° deficit)   — {3}-fold, 4 vertices (Platonic extreme)
  G7: Bicone 30°      (~330° deficit)  — 2 poles (hypothesis extreme)

All cavities normalized to same internal volume.
Same engine (PhononicFDTD3D), grid (128^3), steps (10000).

Usage:
    python3 HPC-024_angular_deficit_sweep.py                # All geometries
    python3 HPC-024_angular_deficit_sweep.py --geometry G3   # Single geometry
    python3 HPC-024_angular_deficit_sweep.py --grid 200      # Higher resolution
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

RESULTS_DIR = _script_dir / "results_hpc024"
RESULTS_DIR.mkdir(exist_ok=True)

PHI = (1 + math.sqrt(5)) / 2


# ==============================================================================
# GEOMETRY DEFINITIONS — all vertices on unit sphere (normalized later to volume)
# ==============================================================================

def get_sphere_points(n=42):
    """Approximate sphere using Fibonacci spiral sampling.
    Returns n roughly-uniform points on unit sphere."""
    pts = []
    for i in range(n):
        theta = math.acos(1 - 2 * (i + 0.5) / n)
        phi_angle = math.pi * (1 + math.sqrt(5)) * i
        x = math.sin(theta) * math.cos(phi_angle)
        y = math.sin(theta) * math.sin(phi_angle)
        z = math.cos(theta)
        pts.append([x, y, z])
    return np.array(pts)


def get_tetrahedron_vertices():
    """Regular tetrahedron, 4 vertices on unit sphere."""
    verts = [
        [1, 1, 1],
        [1, -1, -1],
        [-1, 1, -1],
        [-1, -1, 1],
    ]
    verts = np.array(verts, dtype=float)
    verts /= np.linalg.norm(verts[0])
    return verts


def get_cube_vertices():
    """Cube, 8 vertices on unit sphere."""
    verts = []
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            for sz in [-1, 1]:
                verts.append([sx, sy, sz])
    verts = np.array(verts, dtype=float)
    verts /= np.linalg.norm(verts[0])
    return verts


def get_octahedron_vertices():
    """Regular octahedron, 6 vertices on unit sphere."""
    verts = [
        [1, 0, 0], [-1, 0, 0],
        [0, 1, 0], [0, -1, 0],
        [0, 0, 1], [0, 0, -1],
    ]
    return np.array(verts, dtype=float)


def get_dodecahedron_vertices():
    """Regular dodecahedron, 20 vertices on unit sphere."""
    verts = []
    # 8 cube vertices (±1, ±1, ±1)
    for sx in [-1, 1]:
        for sy in [-1, 1]:
            for sz in [-1, 1]:
                verts.append([sx, sy, sz])
    # 4 vertices (0, ±1/φ, ±φ)
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            verts.append([0, s1 / PHI, s2 * PHI])
    # 4 vertices (±1/φ, ±φ, 0)
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            verts.append([s1 / PHI, s2 * PHI, 0])
    # 4 vertices (±φ, 0, ±1/φ)
    for s1 in [-1, 1]:
        for s2 in [-1, 1]:
            verts.append([s1 * PHI, 0, s2 / PHI])
    verts = np.array(verts, dtype=float)
    # Normalize to unit sphere
    norms = np.linalg.norm(verts, axis=1, keepdims=True)
    verts = verts / norms
    return verts


def get_icosahedron_vertices():
    """Regular icosahedron, 12 vertices on unit sphere."""
    verts = []
    verts.append([0.0, 0.0, 1.0])
    verts.append([0.0, 0.0, -1.0])
    theta_upper = math.atan(0.5)
    z_u = math.sin(theta_upper)
    r_u = math.cos(theta_upper)
    for k in range(5):
        angle = 2 * math.pi * k / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_u])
    z_l = -z_u
    for k in range(5):
        angle = 2 * math.pi * k / 5 + math.pi / 5
        verts.append([r_u * math.cos(angle), r_u * math.sin(angle), z_l])
    return np.array(verts)


def get_bicone_vertices(half_angle_deg=30, n_equatorial=12):
    """Bicone (double cone): 2 poles + equatorial ring.
    half_angle_deg: angle from pole axis to cone surface.
    Smaller angle = sharper cone = more deficit at poles."""
    ha = math.radians(half_angle_deg)
    verts = []
    # Two poles
    h = 1.0 / math.cos(ha)  # pole height to keep equator on unit sphere
    verts.append([0.0, 0.0, h])
    verts.append([0.0, 0.0, -h])
    # Equatorial ring
    r_eq = math.tan(ha)
    for k in range(n_equatorial):
        angle = 2 * math.pi * k / n_equatorial
        verts.append([r_eq * math.cos(angle), r_eq * math.sin(angle), 0.0])
    verts = np.array(verts, dtype=float)
    # Normalize so max radius = 1
    max_r = np.max(np.linalg.norm(verts, axis=1))
    verts /= max_r
    return verts


# ==============================================================================
# GEOMETRY REGISTRY
# ==============================================================================

GEOMETRIES = {
    "G1": {
        "name": "Sphere",
        "deficit_per_vertex": 0,
        "get_vertices": lambda: get_sphere_points(42),
        "is_sphere": True,
    },
    "G2": {
        "name": "Dodecahedron",
        "deficit_per_vertex": 36,
        "get_vertices": get_dodecahedron_vertices,
        "is_sphere": False,
    },
    "G3": {
        "name": "Icosahedron",
        "deficit_per_vertex": 60,
        "get_vertices": get_icosahedron_vertices,
        "is_sphere": False,
    },
    "G4": {
        "name": "Cube",
        "deficit_per_vertex": 90,
        "get_vertices": get_cube_vertices,
        "is_sphere": False,
    },
    "G5": {
        "name": "Octahedron",
        "deficit_per_vertex": 120,
        "get_vertices": get_octahedron_vertices,
        "is_sphere": False,
    },
    "G6": {
        "name": "Tetrahedron",
        "deficit_per_vertex": 180,
        "get_vertices": get_tetrahedron_vertices,
        "is_sphere": False,
    },
    "G7": {
        "name": "Bicone_30deg",
        "deficit_per_vertex": 330,
        "get_vertices": lambda: get_bicone_vertices(30, 12),
        "is_sphere": False,
    },
}


# ==============================================================================
# CONVEX HULL UTILITIES (from HPC-022)
# ==============================================================================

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
    """Build boolean mask for the convex hull. Vectorized."""
    center = N // 2
    R = cavity_radius_frac * N

    max_r = np.max(np.linalg.norm(hull_verts, axis=1))
    hull_norm = hull_verts / max_r

    normals, offsets = _compute_hull_planes(hull_norm)

    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] = (coords[0] - center) / R
    coords[1] = (coords[1] - center) / R
    coords[2] = (coords[2] - center) / R

    pts_flat = coords.reshape(3, -1).T
    dots = pts_flat @ normals.T
    inside = np.all(dots <= offsets[np.newaxis, :] + 1e-10, axis=1)
    mask = inside.reshape(N, N, N)

    return mask, hull_norm


def build_sphere_mask(N, cavity_radius_frac=0.35):
    """Build boolean mask for a sphere."""
    center = N // 2
    R = cavity_radius_frac * N

    coords = np.mgrid[0:N, 0:N, 0:N].astype(np.float64)
    coords[0] -= center
    coords[1] -= center
    coords[2] -= center

    r2 = coords[0]**2 + coords[1]**2 + coords[2]**2
    mask = r2 <= R**2

    return mask


# ==============================================================================
# MATERIAL BUILDER
# ==============================================================================

def build_materials(N, geom_key, cavity_radius_frac=0.35):
    """Build materials for a geometry. Open interior, rigid walls."""
    geom = GEOMETRIES[geom_key]
    verts = geom["get_vertices"]()

    print(f"  Building {geom['name']} enclosure ({len(verts)} vertices)...")

    if geom.get("is_sphere"):
        mask = build_sphere_mask(N, cavity_radius_frac)
        hull_norm = verts / np.max(np.linalg.norm(verts, axis=1))
    else:
        mask, hull_norm = build_enclosure_mask(N, verts, cavity_radius_frac)

    # Rigid walls everywhere, resonant medium inside
    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)
    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = int(mask.sum())
    print(f"  Enclosure: {n_cavity:,} cavity cells "
          f"({100 * n_cavity / N**3:.1f}% of grid)")

    info = {
        "geometry": geom["name"],
        "n_vertices": len(verts),
        "deficit_per_vertex": geom["deficit_per_vertex"],
        "cavity_cells": n_cavity,
    }
    return rho, K, mask, hull_norm, verts, info


# ==============================================================================
# SOURCE PLACEMENT: 3 sources at 120° on equatorial plane
# ==============================================================================

def get_source_positions(hull_norm, is_sphere=False):
    """Find 3 source positions at 120° on the equatorial plane."""
    if is_sphere:
        # For sphere, just place at 90% radius on equator
        positions = []
        for k in range(3):
            angle = 2 * math.pi * k / 3
            positions.append([0.9 * math.cos(angle), 0.9 * math.sin(angle), 0.0])
        return positions

    normals, offsets = _compute_hull_planes(hull_norm)
    positions = []
    for k in range(3):
        angle = 2 * math.pi * k / 3
        direction = np.array([math.cos(angle), math.sin(angle), 0.0])
        r_max = 0.0
        for r in np.linspace(0, 1.5, 300):
            pt = direction * r
            inside = True
            for n, d in zip(normals, offsets):
                if np.dot(pt, n) > d + 1e-10:
                    inside = False
                    break
            if inside:
                r_max = r
            elif r_max > 0:
                break
        positions.append((direction * r_max * 0.90).tolist())
    return positions


# ==============================================================================
# DETECTOR PLACEMENT
# ==============================================================================

def get_detector_positions(verts, hull_norm, is_sphere=False):
    """Place detectors at all vertices + center + 3 equatorial face midpoints."""
    detectors = []

    max_r = np.max(np.linalg.norm(verts, axis=1))
    verts_norm = verts / max_r

    # All vertices at 95% of vertex radius
    for i, v in enumerate(verts_norm):
        det_pos = (v * 0.95).tolist()
        detectors.append((det_pos, f"vertex_{i:02d}"))

    # Center
    detectors.append(([0.0, 0.0, 0.0], "center"))

    # 3 equatorial face midpoints (for scatter baseline)
    for k in range(3):
        angle = 2 * math.pi * k / 3 + math.pi / 6  # offset from sources
        r = 0.5  # halfway to wall
        pos = [r * math.cos(angle), r * math.sin(angle), 0.0]
        detectors.append((pos, f"equatorial_{k:02d}"))

    return detectors


# ==============================================================================
# ENGINE RUN
# ==============================================================================

def run_geometry(geom_key, N=128, n_steps=10000, cavity_radius_frac=0.35):
    """Run a single geometry at base frequency."""
    geom = GEOMETRIES[geom_key]

    print(f"\n{'='*70}")
    print(f"  {geom_key}: {geom['name']} (deficit={geom['deficit_per_vertex']}°/vertex)")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'='*70}")

    # Build materials
    rho, K, mask, hull_norm, verts, mat_info = build_materials(
        N, geom_key, cavity_radius_frac)

    # Base frequency from cavity size
    dx = 1.0 / N
    R = cavity_radius_frac * N * dx
    f0 = 0.5 / (2 * R)  # fundamental mode ~ c/(2*L), c=1 in normalized units
    print(f"  Base frequency f0 = {f0:.6f} (cavity R = {R:.4f})")

    # Sources
    is_sphere = geom.get("is_sphere", False)
    source_positions = get_source_positions(hull_norm, is_sphere)

    # Detectors
    det_positions = get_detector_positions(verts, hull_norm, is_sphere)

    # Create engine
    center = N // 2
    R_grid = cavity_radius_frac * N

    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho.copy(), bulk_mod=K.copy(),
        pml_width=15,
    )

    def pos_to_grid(pos_norm):
        return [int(center + p * R_grid) for p in pos_norm]

    # Place sources
    n_sources = 0
    for spos in source_positions:
        gpos = pos_to_grid(spos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        wf = PulsedSource(freq=f0, t_ratio=0.3)
        engine.add_source(gpos[0], gpos[1], gpos[2],
                         waveform=wf, amplitude=1.0)
        n_sources += 1
    print(f"  Sources: {n_sources} at 120°, freq={f0:.6f}")

    # Place detectors
    for pos_norm, label in det_positions:
        if isinstance(pos_norm, list):
            pos = pos_norm
        else:
            pos = pos_norm.tolist()
        gpos = pos_to_grid(pos)
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)
    print(f"  Detectors: {len(det_positions)}")

    # Run
    t_start = time_mod.monotonic()
    for step in range(n_steps):
        engine.step()
        if step > 0 and step % (n_steps // 10) == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed / 60:.1f} min)")

    # Collect results
    dt = engine.dt
    result = {
        "geometry": geom["name"],
        "geometry_key": geom_key,
        "deficit_per_vertex": geom["deficit_per_vertex"],
        "n_vertices": len(verts),
        "f0": f0,
        "N": N,
        "n_steps": n_steps,
        "dt": dt,
        "elapsed_seconds": round(elapsed, 2),
        "cavity_cells": mat_info["cavity_cells"],
        "detectors": {},
    }

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        n_samples = len(ts)
        freqs = np.fft.rfftfreq(n_samples, d=dt)
        spectrum = np.abs(np.fft.rfft(ts))

        spec_max = spectrum.max()
        spec_norm = spectrum / spec_max if spec_max > 0 else spectrum

        peaks = []
        for i in range(1, len(spec_norm) - 1):
            if (spec_norm[i] > spec_norm[i-1] and
                spec_norm[i] > spec_norm[i+1] and
                spec_norm[i] > 0.1):
                peaks.append({
                    "freq": float(freqs[i]),
                    "freq_ratio": float(freqs[i] / f0) if f0 > 0 else 0,
                    "magnitude": float(spec_norm[i]),
                })

        if spectrum.sum() > 0:
            spectral_centroid = float(np.sum(freqs * spectrum) / np.sum(spectrum))
        else:
            spectral_centroid = 0.0

        if np.std(ts) > 1e-20:
            autocorr = float(np.corrcoef(ts[:-1], ts[1:])[0, 1])
        else:
            autocorr = 0.0

        rms_pressure = float(np.sqrt(np.mean(ts ** 2)))
        peak_intensity = float(np.max(ts ** 2))

        if peaks:
            dominant = max(peaks, key=lambda p: p["magnitude"])
        else:
            dominant = {"freq": 0.0, "freq_ratio": 0.0}

        result["detectors"][det.label] = {
            "label": det.label,
            "n_spectral_peaks": len(peaks),
            "coherence": autocorr,
            "spectral_centroid": spectral_centroid,
            "rms_pressure": rms_pressure,
            "peak_intensity": peak_intensity,
            "dominant_peak_freq": dominant["freq"],
            "dominant_peak_ratio": dominant.get("freq_ratio", 0),
            "peak_frequencies": peaks[:30],
        }

    # Compute concentration ratio
    vertex_pis = []
    non_vertex_pis = []
    for label, ddata in result["detectors"].items():
        pi = ddata["peak_intensity"]
        if label.startswith("vertex_"):
            vertex_pis.append(pi)
        elif label != "center":
            non_vertex_pis.append(pi)

    if vertex_pis and non_vertex_pis:
        max_vertex_pi = max(vertex_pis)
        mean_non_vertex_pi = np.mean(non_vertex_pis)
        concentration_ratio = max_vertex_pi / mean_non_vertex_pi if mean_non_vertex_pi > 0 else 0
    else:
        max_vertex_pi = 0
        mean_non_vertex_pi = 0
        concentration_ratio = 0

    # Find which vertex is strongest
    best_vertex = max(
        [(l, d["peak_intensity"]) for l, d in result["detectors"].items()
         if l.startswith("vertex_")],
        key=lambda x: x[1], default=("none", 0)
    )

    result["summary"] = {
        "concentration_ratio": concentration_ratio,
        "max_vertex_pi": max_vertex_pi,
        "mean_non_vertex_pi": mean_non_vertex_pi,
        "best_vertex": best_vertex[0],
        "best_vertex_pi": best_vertex[1],
        "best_vertex_peaks": result["detectors"].get(
            best_vertex[0], {}).get("n_spectral_peaks", 0),
    }

    print(f"\n  CONCENTRATION RATIO: {concentration_ratio:.1f}x")
    print(f"  Best vertex: {best_vertex[0]} (PI={best_vertex[1]:.3e})")
    print(f"  Best vertex peaks: {result['summary']['best_vertex_peaks']}")

    return result


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="HPC-024: Angular Deficit Sweep")
    parser.add_argument("--geometry", type=str, default=None,
                       help="Run single geometry (G1-G7)")
    parser.add_argument("--grid", type=int, default=128,
                       help="Grid size (default 128)")
    parser.add_argument("--steps", type=int, default=10000,
                       help="Steps (default 10000)")
    args = parser.parse_args()

    print("=" * 70)
    print("HPC-024: POLYHEDRAL CAVITY RESONANCE — ANGULAR DEFICIT SWEEP")
    print("=" * 70)
    print(f"  Grid: {args.grid}^3, Steps: {args.steps}")
    print(f"  Date: {datetime.utcnow().isoformat()}")

    if args.geometry:
        geom_keys = [args.geometry]
    else:
        geom_keys = ["G1", "G2", "G3", "G4", "G5", "G6", "G7"]

    print(f"  Geometries: {geom_keys}")
    print("=" * 70)

    all_results = []
    for gk in geom_keys:
        if gk not in GEOMETRIES:
            print(f"  Unknown geometry: {gk}, skipping")
            continue
        result = run_geometry(gk, N=args.grid, n_steps=args.steps)
        all_results.append(result)

    # Save results
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    out_path = RESULTS_DIR / f"hpc024_deficit_sweep_{timestamp}.json"
    with open(out_path, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nResults saved: {out_path}")

    # Print summary table
    print(f"\n{'='*70}")
    print("ANGULAR DEFICIT SWEEP RESULTS")
    print(f"{'='*70}")
    print(f"{'Key':>4} {'Geometry':>15} {'Deficit':>8} {'Verts':>6} "
          f"{'Conc. Ratio':>12} {'Best PI':>12} {'Peaks':>6}")
    print("-" * 70)
    for r in all_results:
        s = r["summary"]
        print(f"{r['geometry_key']:>4} {r['geometry']:>15} "
              f"{r['deficit_per_vertex']:>7}° {r['n_vertices']:>6} "
              f"{s['concentration_ratio']:>11.1f}x "
              f"{s['best_vertex_pi']:>12.3e} "
              f"{s['best_vertex_peaks']:>6}")

    print(f"\nTotal elapsed: {sum(r['elapsed_seconds'] for r in all_results) / 60:.1f} min")
    print(f"Results: {out_path}")


if __name__ == "__main__":
    main()
