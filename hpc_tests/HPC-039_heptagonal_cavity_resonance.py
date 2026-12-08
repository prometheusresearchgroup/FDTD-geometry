#!/usr/bin/env python3
"""
HPC-039: Heptagonal Cavity Resonance and Angular Coupling — 2D FDTD
====================================================================
Date: 2026-04-07
Depends on: HPC-032 (engine pattern), HPC-027 (bicone reference)

Tests whether {7}-fold (heptagonal) cavity geometry has unique resonance
properties and whether it couples preferentially to 45-degree two-source
intersection fields.

2D TM-mode FDTD: Ez, Hx, Hy on Yee grid with PEC cavity walls.

Usage:
    python3 HPC-039_heptagonal_cavity_resonance.py
"""

import json
import math
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from numpy.fft import fft, fftfreq

# ==============================================================================
# Constants and output
# ==============================================================================
C_LIGHT = 1.0  # normalized
RESULTS_DIR = Path(__file__).parent / "results_hpc039"
RESULTS_DIR.mkdir(exist_ok=True)


# ==============================================================================
# 2D TM-mode FDTD Engine (Ez, Hx, Hy)
# ==============================================================================
class FDTD2D_TM:
    """2D FDTD — TM polarization (Ez, Hx, Hy)."""

    def __init__(self, Nx, Ny, dx):
        self.Nx = Nx
        self.Ny = Ny
        self.dx = dx
        self.dt = 0.99 * dx / (C_LIGHT * math.sqrt(2.0))

        self.Ez = np.zeros((Nx, Ny), dtype=np.float64)
        self.Hx = np.zeros((Nx, Ny), dtype=np.float64)
        self.Hy = np.zeros((Nx, Ny), dtype=np.float64)

        # PEC mask: True = conductor (Ez forced to 0)
        self.pec = np.zeros((Nx, Ny), dtype=bool)

        # Mur ABC storage (1st order)
        self.Ez_prev_x0 = np.zeros(Ny, dtype=np.float64)
        self.Ez_prev_xN = np.zeros(Ny, dtype=np.float64)
        self.Ez_prev_y0 = np.zeros(Nx, dtype=np.float64)
        self.Ez_prev_yN = np.zeros(Nx, dtype=np.float64)

    def step(self):
        dt = self.dt
        dx = self.dx
        c = C_LIGHT

        # Update H fields (Yee staggering: H lives at half-steps)
        # Hx(i, j+1/2) -= dt/dx * (Ez(i, j+1) - Ez(i, j))
        self.Hx[:, :-1] -= (dt / dx) * (self.Ez[:, 1:] - self.Ez[:, :-1])
        # Hy(i+1/2, j) += dt/dx * (Ez(i+1, j) - Ez(i, j))
        self.Hy[:-1, :] += (dt / dx) * (self.Ez[1:, :] - self.Ez[:-1, :])

        # Update Ez(i, j) += dt/dx * (Hy(i+1/2,j) - Hy(i-1/2,j) - Hx(i,j+1/2) + Hx(i,j-1/2))
        self.Ez[1:-1, 1:-1] += (dt / dx) * (
            (self.Hy[1:-1, 1:-1] - self.Hy[:-2, 1:-1]) -
            (self.Hx[1:-1, 1:-1] - self.Hx[1:-1, :-2])
        )

        # Mur ABC (1st order) on all four boundaries
        coeff = (c * dt - dx) / (c * dt + dx)
        # x = 0
        self.Ez[0, :] = self.Ez_prev_x0 + coeff * (self.Ez[1, :] - self.Ez[0, :])
        # x = Nx-1
        self.Ez[-1, :] = self.Ez_prev_xN + coeff * (self.Ez[-2, :] - self.Ez[-1, :])
        # y = 0
        self.Ez[:, 0] = self.Ez_prev_y0 + coeff * (self.Ez[:, 1] - self.Ez[:, 0])
        # y = Ny-1
        self.Ez[:, -1] = self.Ez_prev_yN + coeff * (self.Ez[:, -2] - self.Ez[:, -1])

        # Store for next ABC step
        self.Ez_prev_x0 = self.Ez[1, :].copy()
        self.Ez_prev_xN = self.Ez[-2, :].copy()
        self.Ez_prev_y0 = self.Ez[:, 1].copy()
        self.Ez_prev_yN = self.Ez[:, -2].copy()

        # Enforce PEC
        self.Ez[self.pec] = 0.0

    def add_source_ez(self, ix, iy, value):
        if 0 <= ix < self.Nx and 0 <= iy < self.Ny and not self.pec[ix, iy]:
            self.Ez[ix, iy] += value


# ==============================================================================
# Geometry: Regular polygon cavity (PEC walls)
# ==============================================================================
def make_polygon_cavity(Nx, Ny, cx, cy, radius, n_sides, wall_thickness=2):
    """Create PEC mask for a regular polygon cavity centered at (cx, cy)."""
    pec = np.zeros((Nx, Ny), dtype=bool)
    angles = [2 * math.pi * k / n_sides for k in range(n_sides)]
    vertices = [(cx + radius * math.cos(a), cy + radius * math.sin(a)) for a in angles]

    for i in range(Nx):
        for j in range(Ny):
            # Point-in-polygon test (ray casting)
            inside = False
            n = len(vertices)
            px, py = float(i), float(j)
            for k in range(n):
                x1, y1 = vertices[k]
                x2, y2 = vertices[(k + 1) % n]
                if ((y1 > py) != (y2 > py)) and (px < (x2 - x1) * (py - y1) / (y2 - y1) + x1):
                    inside = not inside

            if not inside:
                continue

            # Check distance to each edge — if close to wall, mark PEC
            min_dist = float('inf')
            for k in range(n):
                x1, y1 = vertices[k]
                x2, y2 = vertices[(k + 1) % n]
                # Distance from point to line segment
                dx_e = x2 - x1
                dy_e = y2 - y1
                len_sq = dx_e * dx_e + dy_e * dy_e
                if len_sq == 0:
                    dist = math.sqrt((px - x1) ** 2 + (py - y1) ** 2)
                else:
                    t = max(0, min(1, ((px - x1) * dx_e + (py - y1) * dy_e) / len_sq))
                    proj_x = x1 + t * dx_e
                    proj_y = y1 + t * dy_e
                    dist = math.sqrt((px - proj_x) ** 2 + (py - proj_y) ** 2)
                min_dist = min(min_dist, dist)

            # Mark wall region
            if min_dist <= wall_thickness:
                pec[i, j] = True

    return pec, vertices


def make_polygon_cavity_fast(Nx, Ny, cx, cy, radius, n_sides, wall_thickness=2):
    """Vectorized polygon cavity construction."""
    angles = [2 * math.pi * k / n_sides for k in range(n_sides)]
    vertices = [(cx + radius * math.cos(a), cy + radius * math.sin(a)) for a in angles]

    yi, xi = np.meshgrid(np.arange(Ny), np.arange(Nx))
    px = xi.astype(np.float64)
    py = yi.astype(np.float64)

    # Vectorized point-in-polygon (ray casting)
    inside = np.zeros((Nx, Ny), dtype=bool)
    n = len(vertices)
    for k in range(n):
        x1, y1 = vertices[k]
        x2, y2 = vertices[(k + 1) % n]
        cond = ((y1 > py) != (y2 > py)) & (px < (x2 - x1) * (py - y1) / (y2 - y1 + 1e-30) + x1)
        inside ^= cond

    # Distance to nearest edge
    min_dist = np.full((Nx, Ny), 1e10, dtype=np.float64)
    for k in range(n):
        x1, y1 = vertices[k]
        x2, y2 = vertices[(k + 1) % n]
        dx_e = x2 - x1
        dy_e = y2 - y1
        len_sq = dx_e * dx_e + dy_e * dy_e
        if len_sq < 1e-10:
            continue
        t = np.clip(((px - x1) * dx_e + (py - y1) * dy_e) / len_sq, 0, 1)
        proj_x = x1 + t * dx_e
        proj_y = y1 + t * dy_e
        dist = np.sqrt((px - proj_x) ** 2 + (py - proj_y) ** 2)
        min_dist = np.minimum(min_dist, dist)

    pec = inside & (min_dist <= wall_thickness)

    # Also mark cells OUTSIDE polygon as available (not PEC) — cavity is inside
    # PEC = wall region only (inside polygon, near edges)
    return pec, vertices


# ==============================================================================
# Source: Broadband Gaussian pulse
# ==============================================================================
def gaussian_pulse(t, t0, sigma, f0):
    """Gaussian-enveloped sinusoidal pulse."""
    envelope = math.exp(-0.5 * ((t - t0) / sigma) ** 2)
    return envelope * math.sin(2 * math.pi * f0 * t)


# ==============================================================================
# Detector positions
# ==============================================================================
def get_detector_positions(cx, cy, radius, n_sides):
    """Detectors at center, vertices (85% radius), and wall midpoints (85% radius)."""
    detectors = {"center": (int(cx), int(cy))}
    r_det = 0.85 * radius

    for k in range(n_sides):
        angle = 2 * math.pi * k / n_sides
        x = int(cx + r_det * math.cos(angle))
        y = int(cy + r_det * math.sin(angle))
        detectors[f"vertex_{k}"] = (x, y)

    for k in range(n_sides):
        angle = 2 * math.pi * (k + 0.5) / n_sides
        x = int(cx + r_det * math.cos(angle))
        y = int(cy + r_det * math.sin(angle))
        detectors[f"mid_{k}"] = (x, y)

    return detectors


# ==============================================================================
# FFT Analysis
# ==============================================================================
def analyze_fft(time_series, dt, min_freq=0.01):
    """Compute FFT and extract peaks."""
    N = len(time_series)
    # Window to reduce spectral leakage
    window = np.hanning(N)
    windowed = time_series * window

    spectrum = np.abs(fft(windowed))[:N // 2]
    freqs = fftfreq(N, dt)[:N // 2]

    # Normalize
    spectrum /= (spectrum.max() + 1e-30)

    # Find peaks (local maxima above threshold)
    threshold = 0.05
    peaks = []
    for i in range(1, len(spectrum) - 1):
        if freqs[i] < min_freq:
            continue
        if spectrum[i] > spectrum[i - 1] and spectrum[i] > spectrum[i + 1] and spectrum[i] > threshold:
            peaks.append({
                "freq": float(freqs[i]),
                "amplitude": float(spectrum[i]),
                "index": int(i)
            })

    peaks.sort(key=lambda p: -p["amplitude"])
    return freqs, spectrum, peaks


# ==============================================================================
# PART A: Cavity Eigenfrequency Comparison
# ==============================================================================
def run_part_a(grid_size=512, cavity_radius=60, n_steps=4000):
    """Test each polygon cavity independently with broadband excitation."""
    print("\n" + "=" * 70)
    print("PART A: CAVITY EIGENFREQUENCY COMPARISON")
    print("=" * 70)

    dx = 1.0
    cx, cy = grid_size // 2, grid_size // 2
    f0 = 0.05  # normalized center frequency
    sigma_t = 30.0  # pulse width in timesteps
    t0 = 80.0  # pulse center time

    geometries = {
        "square_4": 4,
        "pentagon_5": 5,
        "hexagon_6": 6,
        "heptagon_7": 7,
        "octagon_8": 8,
    }

    # Normalize cavity area: all polygons have same internal area
    # Area of regular n-gon with circumradius R: A = (n/2) * R^2 * sin(2pi/n)
    # We want same area, so adjust R for each n
    target_area = 0.5 * 6 * cavity_radius ** 2 * math.sin(2 * math.pi / 6)  # hexagon reference

    results = {}

    for name, n_sides in geometries.items():
        print(f"\n--- {name} ({n_sides} sides) ---")
        t_start = time_mod.time()

        # Compute radius for equal area
        area_per_R2 = 0.5 * n_sides * math.sin(2 * math.pi / n_sides)
        R = math.sqrt(target_area / area_per_R2)
        print(f"  Radius (equal area): {R:.1f} cells, area: {target_area:.0f} sq cells")

        # Build cavity
        sim = FDTD2D_TM(grid_size, grid_size, dx)
        pec, vertices = make_polygon_cavity_fast(grid_size, grid_size, cx, cy, R, n_sides, wall_thickness=2)
        sim.pec = pec

        # Set up detectors
        detectors = get_detector_positions(cx, cy, R, n_sides)
        det_timeseries = {k: [] for k in detectors}

        # Run simulation with broadband source at center
        for step in range(n_steps):
            t = step * sim.dt
            src = gaussian_pulse(t, t0 * sim.dt, sigma_t * sim.dt, f0)
            sim.add_source_ez(cx, cy, src)
            sim.step()

            for k, (di, dj) in detectors.items():
                if 0 <= di < grid_size and 0 <= dj < grid_size:
                    det_timeseries[k].append(float(sim.Ez[di, dj]))

        elapsed = time_mod.time() - t_start
        print(f"  Completed in {elapsed:.1f}s")

        # FFT analysis at each detector
        det_results = {}
        all_peaks_freqs = []

        for k, ts in det_timeseries.items():
            freqs, spectrum, peaks = analyze_fft(np.array(ts), sim.dt)
            det_results[k] = {
                "n_peaks": len(peaks),
                "peaks": peaks[:10],  # top 10
                "total_energy": float(np.sum(np.array(ts) ** 2))
            }
            for p in peaks[:10]:
                all_peaks_freqs.append(p["freq"])

        # Compute summary metrics
        unique_freqs = []
        all_peaks_freqs.sort()
        for f in all_peaks_freqs:
            if not unique_freqs or abs(f - unique_freqs[-1]) > 0.002:
                unique_freqs.append(f)

        # Peak spacing ratios
        ratios = []
        if len(unique_freqs) >= 2 and unique_freqs[0] > 0:
            for i in range(1, min(len(unique_freqs), 8)):
                ratios.append(round(unique_freqs[i] / unique_freqs[0], 4))

        # Energy distribution across vertex detectors
        vertex_energies = [det_results[k]["total_energy"]
                          for k in det_results if k.startswith("vertex_")]
        if vertex_energies:
            e_arr = np.array(vertex_energies)
            uniformity = float(np.min(e_arr) / (np.max(e_arr) + 1e-30))
            diff_ratio = float(np.max(e_arr) / (np.min(e_arr) + 1e-30))
        else:
            uniformity = 0
            diff_ratio = 0

        center_peaks = det_results["center"]["peaks"]

        results[name] = {
            "n_sides": n_sides,
            "radius": round(R, 2),
            "area": round(target_area, 1),
            "n_unique_eigenfreqs": len(unique_freqs),
            "eigenfrequencies": [round(f, 5) for f in unique_freqs[:12]],
            "freq_ratios_to_fundamental": ratios,
            "center_peaks": center_peaks[:6],
            "vertex_uniformity": round(uniformity, 4),
            "vertex_diff_ratio": round(diff_ratio, 2),
            "elapsed_s": round(elapsed, 1),
        }

        print(f"  Eigenfrequencies: {len(unique_freqs)} found")
        print(f"  Ratios to fundamental: {ratios[:5]}")
        print(f"  Vertex uniformity: {uniformity:.4f}")
        print(f"  Diff ratio: {diff_ratio:.1f}")

    return results


# ==============================================================================
# PART B: Two-Source Angular Coupling
# ==============================================================================
def run_part_b(grid_size=512, cavity_radius=60, n_steps=4000):
    """Test coupling from two sources at various angles into each cavity."""
    print("\n" + "=" * 70)
    print("PART B: TWO-SOURCE ANGULAR COUPLING")
    print("=" * 70)

    dx = 1.0
    cx, cy = grid_size // 2, grid_size // 2
    f0 = 0.05
    sigma_t = 30.0
    t0 = 80.0

    source_distance = 140  # cells from center to each source

    geometries = {
        "square_4": 4,
        "pentagon_5": 5,
        "hexagon_6": 6,
        "heptagon_7": 7,
        "octagon_8": 8,
    }

    angles_deg = [30, 45, 60, 90, 120, 180]

    # Equal-area radii
    target_area = 0.5 * 6 * cavity_radius ** 2 * math.sin(2 * math.pi / 6)

    results = {}

    for name, n_sides in geometries.items():
        area_per_R2 = 0.5 * n_sides * math.sin(2 * math.pi / n_sides)
        R = math.sqrt(target_area / area_per_R2)

        results[name] = {"n_sides": n_sides, "angles": {}}

        for angle_deg in angles_deg:
            label = f"{name}_at_{angle_deg}deg"
            print(f"\n--- {name} ({n_sides}-fold) at {angle_deg}° ---")
            t_start = time_mod.time()

            # Build cavity
            sim = FDTD2D_TM(grid_size, grid_size, dx)
            pec, vertices = make_polygon_cavity_fast(grid_size, grid_size, cx, cy, R, n_sides, wall_thickness=2)
            sim.pec = pec

            # Two source positions: symmetric around the 0° axis
            half_angle = math.radians(angle_deg / 2.0)
            src1_x = int(cx + source_distance * math.cos(half_angle))
            src1_y = int(cy + source_distance * math.sin(half_angle))
            src2_x = int(cx + source_distance * math.cos(-half_angle))
            src2_y = int(cy + source_distance * math.sin(-half_angle))

            # Detectors: center + 4 cardinal points inside cavity
            det_r = 0.5 * R
            detectors = {
                "center": (cx, cy),
                "inner_0": (int(cx + det_r), cy),
                "inner_90": (cx, int(cy + det_r)),
                "inner_180": (int(cx - det_r), cy),
                "inner_270": (cx, int(cy - det_r)),
            }
            det_timeseries = {k: [] for k in detectors}

            # Track total energy inside cavity over time
            energy_inside = []

            for step in range(n_steps):
                t = step * sim.dt
                src = gaussian_pulse(t, t0 * sim.dt, sigma_t * sim.dt, f0)

                sim.add_source_ez(src1_x, src1_y, src)
                sim.add_source_ez(src2_x, src2_y, src)
                sim.step()

                for k, (di, dj) in detectors.items():
                    if 0 <= di < grid_size and 0 <= dj < grid_size:
                        det_timeseries[k].append(float(sim.Ez[di, dj]))

                # Sample energy inside cavity every 50 steps
                if step % 50 == 0:
                    cavity_mask = ~pec & (
                        (np.arange(grid_size)[:, None] - cx) ** 2 +
                        (np.arange(grid_size)[None, :] - cy) ** 2 < R ** 2
                    )
                    e = float(np.sum(sim.Ez[cavity_mask] ** 2))
                    energy_inside.append(e)

            elapsed = time_mod.time() - t_start

            # FFT at center
            center_ts = np.array(det_timeseries["center"])
            freqs, spectrum, peaks = analyze_fft(center_ts, sim.dt)

            # Coupling metrics
            total_coupled = float(np.sum(np.array(energy_inside)))
            peak_coupled = float(np.max(np.array(energy_inside))) if energy_inside else 0

            results[name]["angles"][str(angle_deg)] = {
                "total_coupled_energy": round(total_coupled, 4),
                "peak_coupled_energy": round(peak_coupled, 6),
                "n_peaks_excited": len(peaks),
                "top_peaks": peaks[:6],
                "elapsed_s": round(elapsed, 1),
            }

            print(f"  Coupled energy: {total_coupled:.4f}, peak: {peak_coupled:.6f}")
            print(f"  Peaks excited: {len(peaks)}, elapsed: {elapsed:.1f}s")

    return results


# ==============================================================================
# Main
# ==============================================================================
def main():
    print("=" * 70)
    print("HPC-039: HEPTAGONAL CAVITY RESONANCE AND ANGULAR COUPLING")
    print("2D FDTD — TM mode (Ez, Hx, Hy)")
    print(f"Date: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("=" * 70)

    total_start = time_mod.time()

    # Part A: Eigenfrequency comparison
    part_a = run_part_a(grid_size=512, cavity_radius=60, n_steps=4000)

    # Part B: Angular coupling
    part_b = run_part_b(grid_size=512, cavity_radius=60, n_steps=4000)

    total_elapsed = time_mod.time() - total_start

    # ==== Summary ====
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    # Part A summary
    print("\nPART A — EIGENFREQUENCY COMPARISON:")
    print(f"  {'Geometry':<16} {'Modes':>6} {'Ratios':>40} {'Uniformity':>12} {'DiffRatio':>10}")
    for name, data in part_a.items():
        ratios_str = ", ".join(f"{r:.3f}" for r in data["freq_ratios_to_fundamental"][:4])
        print(f"  {name:<16} {data['n_unique_eigenfreqs']:>6} {ratios_str:>40} "
              f"{data['vertex_uniformity']:>12.4f} {data['vertex_diff_ratio']:>10.1f}")

    # Part B summary — coupling by angle
    print("\nPART B — COUPLED ENERGY BY ANGLE:")
    header = f"  {'Geometry':<16}"
    for a in [30, 45, 60, 90, 120, 180]:
        header += f" {a:>8}°"
    print(header)

    for name, data in part_b.items():
        row = f"  {name:<16}"
        values = []
        for a in ["30", "45", "60", "90", "120", "180"]:
            v = data["angles"].get(a, {}).get("total_coupled_energy", 0)
            values.append(v)
            row += f" {v:>9.4f}"
        print(row)

        # Find peak angle
        peak_angle = ["30", "45", "60", "90", "120", "180"][np.argmax(values)]
        print(f"  {'':>16} Peak angle: {peak_angle}°")

    # Part B — normalized coupling (energy / mode count from Part A)
    print("\nPART B — NORMALIZED COUPLING (energy / mode_count) at 45°:")
    for name in part_b:
        n_modes = part_a.get(name, {}).get("n_unique_eigenfreqs", 1)
        coupled_45 = part_b[name]["angles"].get("45", {}).get("total_coupled_energy", 0)
        normalized = coupled_45 / max(n_modes, 1)
        print(f"  {name:<16} modes={n_modes:>3}, coupled_45={coupled_45:.4f}, "
              f"normalized={normalized:.6f}")

    print(f"\nTotal elapsed: {total_elapsed:.1f}s")

    # Save results
    output = {
        "test": "HPC-039",
        "date": datetime.now(timezone.utc).isoformat(),
        "parameters": {
            "grid_size": 512,
            "cavity_radius": 60,
            "n_steps": 4000,
            "source_freq": 0.05,
            "source_distance": 140,
        },
        "part_a_eigenfrequencies": part_a,
        "part_b_angular_coupling": part_b,
        "total_elapsed_s": round(total_elapsed, 1),
    }

    outfile = RESULTS_DIR / f"hpc039_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(outfile, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\nResults saved: {outfile}")
    print("Done.")


if __name__ == "__main__":
    main()
