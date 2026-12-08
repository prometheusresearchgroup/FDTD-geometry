#!/usr/bin/env python3
"""
HPC-039b: Heptagonal Void Mapping — Directional Energy Distribution
====================================================================
Date: 2026-04-07
Depends on: HPC-039 (established {7} as directionally selective)

Follow-up test mapping the exact angular energy distribution in {7}-fold
cavity vs controls. Where are the hot spots, where are the voids, and
what is the contrast ratio as a function of angle?

Also tests: rotating source angle around each cavity to map the
directional response function — how does the energy landscape shift
as the source moves?

2D TM-mode FDTD.
"""

import json
import math
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from numpy.fft import fft, fftfreq

C_LIGHT = 1.0
RESULTS_DIR = Path(__file__).parent / "results_hpc039"
RESULTS_DIR.mkdir(exist_ok=True)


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
        self.pec = np.zeros((Nx, Ny), dtype=bool)
        self.Ez_prev_x0 = np.zeros(Ny, dtype=np.float64)
        self.Ez_prev_xN = np.zeros(Ny, dtype=np.float64)
        self.Ez_prev_y0 = np.zeros(Nx, dtype=np.float64)
        self.Ez_prev_yN = np.zeros(Nx, dtype=np.float64)

    def step(self):
        dt, dx, c = self.dt, self.dx, C_LIGHT
        self.Hx[:, :-1] -= (dt / dx) * (self.Ez[:, 1:] - self.Ez[:, :-1])
        self.Hy[:-1, :] += (dt / dx) * (self.Ez[1:, :] - self.Ez[:-1, :])
        self.Ez[1:-1, 1:-1] += (dt / dx) * (
            (self.Hy[1:-1, 1:-1] - self.Hy[:-2, 1:-1]) -
            (self.Hx[1:-1, 1:-1] - self.Hx[1:-1, :-2])
        )
        coeff = (c * dt - dx) / (c * dt + dx)
        self.Ez[0, :] = self.Ez_prev_x0 + coeff * (self.Ez[1, :] - self.Ez[0, :])
        self.Ez[-1, :] = self.Ez_prev_xN + coeff * (self.Ez[-2, :] - self.Ez[-1, :])
        self.Ez[:, 0] = self.Ez_prev_y0 + coeff * (self.Ez[:, 1] - self.Ez[:, 0])
        self.Ez[:, -1] = self.Ez_prev_yN + coeff * (self.Ez[:, -2] - self.Ez[:, -1])
        self.Ez_prev_x0 = self.Ez[1, :].copy()
        self.Ez_prev_xN = self.Ez[-2, :].copy()
        self.Ez_prev_y0 = self.Ez[:, 1].copy()
        self.Ez_prev_yN = self.Ez[:, -2].copy()
        self.Ez[self.pec] = 0.0

    def add_source_ez(self, ix, iy, value):
        if 0 <= ix < self.Nx and 0 <= iy < self.Ny and not self.pec[ix, iy]:
            self.Ez[ix, iy] += value


def make_polygon_cavity_fast(Nx, Ny, cx, cy, radius, n_sides, wall_thickness=2):
    """Vectorized polygon cavity construction."""
    angles = [2 * math.pi * k / n_sides for k in range(n_sides)]
    vertices = [(cx + radius * math.cos(a), cy + radius * math.sin(a)) for a in angles]
    yi, xi = np.meshgrid(np.arange(Ny), np.arange(Nx))
    px, py = xi.astype(np.float64), yi.astype(np.float64)

    inside = np.zeros((Nx, Ny), dtype=bool)
    n = len(vertices)
    for k in range(n):
        x1, y1 = vertices[k]
        x2, y2 = vertices[(k + 1) % n]
        cond = ((y1 > py) != (y2 > py)) & (px < (x2 - x1) * (py - y1) / (y2 - y1 + 1e-30) + x1)
        inside ^= cond

    min_dist = np.full((Nx, Ny), 1e10, dtype=np.float64)
    for k in range(n):
        x1, y1 = vertices[k]
        x2, y2 = vertices[(k + 1) % n]
        dx_e, dy_e = x2 - x1, y2 - y1
        len_sq = dx_e * dx_e + dy_e * dy_e
        if len_sq < 1e-10:
            continue
        t = np.clip(((px - x1) * dx_e + (py - y1) * dy_e) / len_sq, 0, 1)
        dist = np.sqrt((px - x1 - t * dx_e) ** 2 + (py - y1 - t * dy_e) ** 2)
        min_dist = np.minimum(min_dist, dist)

    pec = inside & (min_dist <= wall_thickness)
    return pec, vertices


def gaussian_pulse(t, t0, sigma, f0):
    envelope = math.exp(-0.5 * ((t - t0) / sigma) ** 2)
    return envelope * math.sin(2 * math.pi * f0 * t)


# ==============================================================================
# TEST 1: Dense angular detector ring inside each cavity
# Single broadband source at center — map where energy goes
# ==============================================================================
def test_internal_energy_map(n_sides, name, grid_size=400, cavity_radius=50,
                              n_steps=3000, n_detectors=72):
    """Map energy distribution at n_detectors equally-spaced angular positions."""
    dx = 1.0
    cx, cy = grid_size // 2, grid_size // 2
    f0 = 0.05
    sigma_t = 25.0
    t0 = 60.0

    # Equal area normalization (hexagon reference)
    target_area = 0.5 * 6 * cavity_radius ** 2 * math.sin(2 * math.pi / 6)
    area_per_R2 = 0.5 * n_sides * math.sin(2 * math.pi / n_sides)
    R = math.sqrt(target_area / area_per_R2)

    sim = FDTD2D_TM(grid_size, grid_size, dx)
    pec, vertices = make_polygon_cavity_fast(grid_size, grid_size, cx, cy, R, n_sides, wall_thickness=2)
    sim.pec = pec

    # Dense detector ring at 75% radius
    det_r = 0.75 * R
    det_angles = [2 * math.pi * k / n_detectors for k in range(n_detectors)]
    det_positions = []
    for a in det_angles:
        di = int(cx + det_r * math.cos(a))
        dj = int(cy + det_r * math.sin(a))
        det_positions.append((di, dj))

    # Also ring at 50% radius for depth comparison
    det_r_inner = 0.50 * R
    det_inner = []
    for a in det_angles:
        di = int(cx + det_r_inner * math.cos(a))
        dj = int(cy + det_r_inner * math.sin(a))
        det_inner.append((di, dj))

    energy_outer = np.zeros(n_detectors)
    energy_inner = np.zeros(n_detectors)
    peak_field_outer = np.zeros(n_detectors)

    for step in range(n_steps):
        t = step * sim.dt
        src = gaussian_pulse(t, t0 * sim.dt, sigma_t * sim.dt, f0)
        sim.add_source_ez(cx, cy, src)
        sim.step()

        # Accumulate energy after source dies down
        if step > 300:
            for k in range(n_detectors):
                di, dj = det_positions[k]
                if 0 <= di < grid_size and 0 <= dj < grid_size:
                    val = sim.Ez[di, dj] ** 2
                    energy_outer[k] += val
                    if abs(sim.Ez[di, dj]) > peak_field_outer[k]:
                        peak_field_outer[k] = abs(sim.Ez[di, dj])

                di, dj = det_inner[k]
                if 0 <= di < grid_size and 0 <= dj < grid_size:
                    energy_inner[k] += sim.Ez[di, dj] ** 2

    # Normalize
    energy_outer /= (energy_outer.max() + 1e-30)
    energy_inner /= (energy_inner.max() + 1e-30)

    # Find hot spots and void spots
    angles_deg = [round(math.degrees(a), 1) for a in det_angles]

    hot_indices = np.argsort(-energy_outer)[:n_sides]  # top n_sides hottest
    void_indices = np.argsort(energy_outer)[:n_sides]  # coolest n_sides

    hot_spots = [(angles_deg[i], round(float(energy_outer[i]), 4)) for i in hot_indices]
    void_spots = [(angles_deg[i], round(float(energy_outer[i]), 4)) for i in void_indices]

    contrast = float(energy_outer.max() / (energy_outer.min() + 1e-30))
    std_dev = float(np.std(energy_outer))
    min_val = float(energy_outer.min())
    max_val = float(energy_outer.max())

    # Check if hot spots align with vertices or midpoints
    vertex_angles = [round(math.degrees(2 * math.pi * k / n_sides), 1) for k in range(n_sides)]
    mid_angles = [round(math.degrees(2 * math.pi * (k + 0.5) / n_sides), 1) for k in range(n_sides)]

    # Compute angular autocorrelation (periodicity check)
    autocorr = np.correlate(energy_outer - np.mean(energy_outer),
                            energy_outer - np.mean(energy_outer), mode='full')
    autocorr = autocorr[len(autocorr)//2:]
    autocorr /= (autocorr[0] + 1e-30)

    # Find period: first peak after origin
    period_samples = 0
    for i in range(2, len(autocorr) - 1):
        if autocorr[i] > autocorr[i-1] and autocorr[i] > autocorr[i+1] and autocorr[i] > 0.3:
            period_samples = i
            break
    period_deg = round(period_samples * (360.0 / n_detectors), 1) if period_samples > 0 else 0

    return {
        "name": name,
        "n_sides": n_sides,
        "radius": round(R, 1),
        "n_detectors": n_detectors,
        "contrast_ratio": round(contrast, 3),
        "std_dev": round(std_dev, 4),
        "min_energy": round(min_val, 4),
        "max_energy": round(max_val, 4),
        "hot_spots_deg": hot_spots,
        "void_spots_deg": void_spots,
        "vertex_angles": vertex_angles,
        "midpoint_angles": mid_angles,
        "periodicity_deg": period_deg,
        "expected_period_deg": round(360.0 / n_sides, 1),
        "energy_profile_outer": [round(float(e), 4) for e in energy_outer],
        "energy_profile_inner": [round(float(e), 4) for e in energy_inner],
        "angles_deg": angles_deg,
    }


# ==============================================================================
# TEST 2: Rotating single source — directional response function
# ==============================================================================
def test_directional_response(n_sides, name, grid_size=400, cavity_radius=50,
                                n_steps=2500, n_source_angles=36):
    """Rotate a single source around the cavity and measure coupling at center."""
    dx = 1.0
    cx, cy = grid_size // 2, grid_size // 2
    f0 = 0.05
    sigma_t = 25.0
    t0 = 60.0
    source_dist = 120

    target_area = 0.5 * 6 * cavity_radius ** 2 * math.sin(2 * math.pi / 6)
    area_per_R2 = 0.5 * n_sides * math.sin(2 * math.pi / n_sides)
    R = math.sqrt(target_area / area_per_R2)

    source_angles = [2 * math.pi * k / n_source_angles for k in range(n_source_angles)]
    center_energy = []

    for sa in source_angles:
        sim = FDTD2D_TM(grid_size, grid_size, dx)
        pec, _ = make_polygon_cavity_fast(grid_size, grid_size, cx, cy, R, n_sides, wall_thickness=2)
        sim.pec = pec

        sx = int(cx + source_dist * math.cos(sa))
        sy = int(cy + source_dist * math.sin(sa))

        total_e = 0.0
        for step in range(n_steps):
            t = step * sim.dt
            src = gaussian_pulse(t, t0 * sim.dt, sigma_t * sim.dt, f0)
            sim.add_source_ez(sx, sy, src)
            sim.step()

            if step > 300:
                total_e += sim.Ez[cx, cy] ** 2

        center_energy.append(total_e)

    center_energy = np.array(center_energy)
    center_energy /= (center_energy.max() + 1e-30)

    angles_deg = [round(math.degrees(a), 1) for a in source_angles]
    contrast = float(center_energy.max() / (center_energy.min() + 1e-30))

    peak_idx = np.argmax(center_energy)
    trough_idx = np.argmin(center_energy)

    # Periodicity
    autocorr = np.correlate(center_energy - np.mean(center_energy),
                            center_energy - np.mean(center_energy), mode='full')
    autocorr = autocorr[len(autocorr)//2:]
    autocorr /= (autocorr[0] + 1e-30)
    period_samples = 0
    for i in range(2, len(autocorr) - 1):
        if autocorr[i] > autocorr[i-1] and autocorr[i] > autocorr[i+1] and autocorr[i] > 0.3:
            period_samples = i
            break
    period_deg = round(period_samples * (360.0 / n_source_angles), 1) if period_samples > 0 else 0

    return {
        "name": name,
        "n_sides": n_sides,
        "contrast_ratio": round(contrast, 3),
        "peak_angle_deg": angles_deg[peak_idx],
        "peak_energy": round(float(center_energy[peak_idx]), 4),
        "trough_angle_deg": angles_deg[trough_idx],
        "trough_energy": round(float(center_energy[trough_idx]), 4),
        "periodicity_deg": period_deg,
        "expected_period_deg": round(360.0 / n_sides, 1),
        "response_profile": [round(float(e), 4) for e in center_energy],
        "angles_deg": angles_deg,
    }


# ==============================================================================
# Main
# ==============================================================================
def main():
    print("=" * 70)
    print("HPC-039b: HEPTAGONAL VOID MAPPING")
    print(f"Date: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print("=" * 70)

    total_start = time_mod.time()

    geometries = [
        (4, "square_4"),
        (5, "pentagon_5"),
        (6, "hexagon_6"),
        (7, "heptagon_7"),
        (8, "octagon_8"),
    ]

    # ---- TEST 1: Internal energy map ----
    print("\n" + "=" * 70)
    print("TEST 1: INTERNAL ENERGY DISTRIBUTION (72-detector ring)")
    print("=" * 70)

    internal_results = {}
    for n_sides, name in geometries:
        print(f"\n--- {name} ---")
        t0 = time_mod.time()
        result = test_internal_energy_map(n_sides, name)
        elapsed = time_mod.time() - t0
        internal_results[name] = result
        print(f"  Contrast ratio: {result['contrast_ratio']:.3f}")
        print(f"  Std dev: {result['std_dev']:.4f}")
        print(f"  Periodicity: {result['periodicity_deg']}° (expected {result['expected_period_deg']}°)")
        print(f"  Hot spots: {result['hot_spots_deg'][:3]}")
        print(f"  Void spots: {result['void_spots_deg'][:3]}")
        print(f"  Elapsed: {elapsed:.1f}s")

    # ---- TEST 2: Directional response ----
    print("\n" + "=" * 70)
    print("TEST 2: DIRECTIONAL RESPONSE (36 source angles)")
    print("=" * 70)

    response_results = {}
    for n_sides, name in geometries:
        print(f"\n--- {name} ---")
        t0 = time_mod.time()
        result = test_directional_response(n_sides, name)
        elapsed = time_mod.time() - t0
        response_results[name] = result
        print(f"  Contrast ratio: {result['contrast_ratio']:.3f}")
        print(f"  Peak: {result['peak_angle_deg']}° ({result['peak_energy']:.4f})")
        print(f"  Trough: {result['trough_angle_deg']}° ({result['trough_energy']:.4f})")
        print(f"  Periodicity: {result['periodicity_deg']}° (expected {result['expected_period_deg']}°)")
        print(f"  Elapsed: {elapsed:.1f}s")

    # ---- SUMMARY ----
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    print("\nTEST 1 — INTERNAL ENERGY DISTRIBUTION:")
    print(f"  {'Geometry':<16} {'Contrast':>10} {'StdDev':>10} {'Period':>10} {'Expected':>10}")
    for name, r in internal_results.items():
        print(f"  {name:<16} {r['contrast_ratio']:>10.3f} {r['std_dev']:>10.4f} "
              f"{r['periodicity_deg']:>9.1f}° {r['expected_period_deg']:>9.1f}°")

    print("\nTEST 2 — DIRECTIONAL RESPONSE (external source):")
    print(f"  {'Geometry':<16} {'Contrast':>10} {'Peak':>10} {'Trough':>10} {'Period':>10} {'Expected':>10}")
    for name, r in response_results.items():
        print(f"  {name:<16} {r['contrast_ratio']:>10.3f} {r['peak_angle_deg']:>9.1f}° "
              f"{r['trough_angle_deg']:>9.1f}° {r['periodicity_deg']:>9.1f}° "
              f"{r['expected_period_deg']:>9.1f}°")

    # ---- KEY COMPARISON: {7} void geography ----
    print("\n" + "=" * 70)
    print("{7}-FOLD VOID MAP DETAIL")
    print("=" * 70)
    h7 = internal_results["heptagon_7"]
    print(f"\nVertex angles: {h7['vertex_angles']}")
    print(f"Midpoint angles: {h7['midpoint_angles']}")
    print(f"\nHot spots (top 7): {h7['hot_spots_deg']}")
    print(f"Void spots (coolest 7): {h7['void_spots_deg']}")
    print(f"\nContrast ratio: {h7['contrast_ratio']:.3f}")
    print(f"Periodicity: {h7['periodicity_deg']}° (360/7 = {h7['expected_period_deg']}°)")

    # Print full angular profile in 10-degree bins
    print(f"\nFull angular energy profile (outer ring, 5° steps):")
    for i in range(0, len(h7['energy_profile_outer']), 1):
        angle = h7['angles_deg'][i]
        e_outer = h7['energy_profile_outer'][i]
        e_inner = h7['energy_profile_inner'][i]
        bar = "█" * int(e_outer * 40)
        print(f"  {angle:>6.1f}°  outer={e_outer:.4f}  inner={e_inner:.4f}  {bar}")

    total_elapsed = time_mod.time() - total_start
    print(f"\nTotal elapsed: {total_elapsed:.1f}s")

    # Save
    output = {
        "test": "HPC-039b",
        "date": datetime.now(timezone.utc).isoformat(),
        "test1_internal_energy": internal_results,
        "test2_directional_response": response_results,
        "total_elapsed_s": round(total_elapsed, 1),
    }
    outfile = RESULTS_DIR / f"hpc039b_void_mapping_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(outfile, "w") as f:
        json.dump(output, f, indent=2)
    print(f"Results saved: {outfile}")
    print("Done.")


if __name__ == "__main__":
    main()
