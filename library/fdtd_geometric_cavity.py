#!/usr/bin/env python3
"""
FDTD GEOMETRIC CAVITY SIMULATOR
=================================
Date: 2026-04-09

Takes arbitrary vertex geometry from the geometric library,
creates a 3D cavity boundary, injects a frequency pulse at center,
and captures the field distribution showing how energy concentrates
and diffuses through the shape.

Output per geometry:
  - 3D field snapshot at equilibrium (peak energy distribution)
  - 2D cross-section slices (xy, xz, yz through center)
  - Heat map data for visualization

Designed to run on Hetzner (8 cores, 30GB RAM).
Grid: 48x48x48 per geometry (~110K cells, ~30-60 sec each).
211 geometries × 8 parallel = ~25-45 min total.
"""

import numpy as np
import json
import os
import sys
import time
from multiprocessing import Pool, cpu_count
from itertools import combinations
from scipy.spatial import ConvexHull, Delaunay

# =========================================================================
# FDTD ENGINE — 3D scalar wave equation
# =========================================================================

class FDTDCavity:
    """3D FDTD solver for wave propagation inside a geometric cavity."""

    def __init__(self, N=48, c=1.0, dt_factor=0.4):
        self.N = N
        self.c = c
        self.dx = 2.0 / N  # domain is [-1, 1]^3
        self.dt = dt_factor * self.dx / (c * np.sqrt(3))  # CFL condition

        # Fields: u (current), u_prev (previous timestep)
        self.u = np.zeros((N, N, N), dtype=np.float32)
        self.u_prev = np.zeros((N, N, N), dtype=np.float32)

        # Cavity mask: 1 inside, 0 outside (boundary)
        self.mask = np.ones((N, N, N), dtype=np.float32)

        # Damping at boundaries (absorbing layer)
        self.damping = np.ones((N, N, N), dtype=np.float32)

        # Accumulated energy
        self.energy_map = np.zeros((N, N, N), dtype=np.float32)

    def set_cavity_from_vertices(self, vertices):
        """Create cavity boundary from convex hull of vertices."""
        verts = np.array(vertices)
        N = self.N

        # Scale vertices to grid coordinates
        # Vertices are on unit sphere, scale to fit in grid with margin
        scale = 0.7  # leave margin for boundary layer
        grid_verts = (verts * scale + 1.0) * N / 2.0

        try:
            hull = ConvexHull(verts * scale)
            delaunay = Delaunay(verts * scale)
        except:
            # Fallback: use sphere
            self._set_sphere_cavity(0.7)
            return

        # Test each grid point: inside or outside the convex hull
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    # Convert grid coords to physical coords [-1, 1]
                    x = -1.0 + 2.0 * i / N
                    y = -1.0 + 2.0 * j / N
                    z = -1.0 + 2.0 * k / N
                    point = np.array([x, y, z])

                    if delaunay.find_simplex(point) >= 0:
                        self.mask[i, j, k] = 1.0
                    else:
                        self.mask[i, j, k] = 0.0

        # Add thin absorbing layer just outside cavity
        self._add_damping_layer(width=3)

    def _set_sphere_cavity(self, radius):
        """Fallback: spherical cavity."""
        N = self.N
        center = N / 2.0
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    r = np.sqrt((i-center)**2 + (j-center)**2 + (k-center)**2)
                    if r < radius * N / 2.0:
                        self.mask[i, j, k] = 1.0
                    else:
                        self.mask[i, j, k] = 0.0

    def _add_damping_layer(self, width=3):
        """Add absorbing layer at edges of domain."""
        N = self.N
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    dist = min(i, j, k, N-1-i, N-1-j, N-1-k)
                    if dist < width:
                        self.damping[i, j, k] = 0.5 + 0.5 * dist / width

    def inject_pulse(self, freq=5.0, duration_steps=50):
        """Inject Gaussian-modulated sinusoidal pulse at center."""
        N = self.N
        center = N // 2
        sigma = 3  # spatial width of source

        for t in range(duration_steps):
            time_val = t * self.dt
            temporal = np.sin(2 * np.pi * freq * time_val) * \
                       np.exp(-0.5 * (time_val - duration_steps * self.dt / 2)**2 /
                              (duration_steps * self.dt / 6)**2)

            for di in range(-sigma, sigma+1):
                for dj in range(-sigma, sigma+1):
                    for dk in range(-sigma, sigma+1):
                        ii, jj, kk = center+di, center+dj, center+dk
                        if 0 <= ii < N and 0 <= jj < N and 0 <= kk < N:
                            r2 = di**2 + dj**2 + dk**2
                            spatial = np.exp(-r2 / (2 * sigma**2 / 4))
                            self.u[ii, jj, kk] += temporal * spatial * 0.1

            # One FDTD step
            self._step()

    def _step(self):
        """One FDTD timestep using leapfrog."""
        c2dt2_dx2 = (self.c * self.dt / self.dx) ** 2

        u_new = np.zeros_like(self.u)

        # Interior points: 3D wave equation
        u_new[1:-1, 1:-1, 1:-1] = (
            2 * self.u[1:-1, 1:-1, 1:-1] - self.u_prev[1:-1, 1:-1, 1:-1] +
            c2dt2_dx2 * (
                self.u[2:, 1:-1, 1:-1] + self.u[:-2, 1:-1, 1:-1] +
                self.u[1:-1, 2:, 1:-1] + self.u[1:-1, :-2, 1:-1] +
                self.u[1:-1, 1:-1, 2:] + self.u[1:-1, 1:-1, :-2] -
                6 * self.u[1:-1, 1:-1, 1:-1]
            )
        )

        # Apply cavity boundary (zero field outside)
        u_new *= self.mask

        # Apply damping
        u_new *= self.damping

        self.u_prev = self.u.copy()
        self.u = u_new

    def run(self, n_steps=200, accumulate_from=100):
        """Run simulation and accumulate energy map."""
        for t in range(n_steps):
            self._step()
            if t >= accumulate_from:
                self.energy_map += self.u ** 2

        # Normalize
        n_accum = n_steps - accumulate_from
        if n_accum > 0:
            self.energy_map /= n_accum

    def get_cross_sections(self):
        """Get 2D cross-sections through center."""
        c = self.N // 2
        return {
            "xy": self.energy_map[:, :, c].tolist(),
            "xz": self.energy_map[:, c, :].tolist(),
            "yz": self.energy_map[c, :, :].tolist(),
        }

    def get_peak_field(self):
        """Get the peak field snapshot."""
        c = self.N // 2
        return {
            "xy": (self.u[:, :, c] ** 2).tolist(),
            "xz": (self.u[:, c, :] ** 2).tolist(),
            "yz": (self.u[c, :, :] ** 2).tolist(),
        }

    def get_stats(self):
        """Energy distribution statistics."""
        e = self.energy_map[self.mask > 0.5]
        if len(e) == 0:
            return {"max": 0, "mean": 0, "std": 0, "concentration": 0}
        return {
            "max": float(np.max(e)),
            "mean": float(np.mean(e)),
            "std": float(np.std(e)),
            "concentration": float(np.max(e) / np.mean(e)) if np.mean(e) > 0 else 0,
        }


# =========================================================================
# BATCH RUNNER
# =========================================================================

def run_single_geometry(args):
    """Run FDTD for one geometry entry. Used by multiprocessing pool."""
    idx, entry, output_dir = args
    name = entry.get("name", f"geom_{idx}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", 0)
    vertices = entry.get("vertices", [])

    if len(vertices) < 3:
        return {"idx": idx, "name": name, "status": "skip", "reason": "< 3 vertices"}

    try:
        t0 = time.time()

        # Create FDTD cavity
        sim = FDTDCavity(N=48, c=1.0, dt_factor=0.4)
        sim.set_cavity_from_vertices(vertices)

        # Inject pulse and run
        sim.inject_pulse(freq=5.0, duration_steps=60)
        sim.run(n_steps=250, accumulate_from=120)

        # Collect results
        cross_sections = sim.get_cross_sections()
        peak_field = sim.get_peak_field()
        stats = sim.get_stats()

        elapsed = time.time() - t0

        result = {
            "idx": idx,
            "name": name,
            "topology": topology,
            "N_verts": N_verts,
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "stats": stats,
            "cross_sections": cross_sections,
            "peak_field": peak_field,
            "distortion_param": entry.get("distortion_param", "none"),
            "distortion_value": entry.get("distortion_value", 0),
            "sphericity": entry.get("sphericity", 0),
            "characteristic_angles": entry.get("characteristic_angles", []),
        }

        # Save individual result
        fname = f"fdtd_{idx:03d}_{topology}.json"
        outpath = os.path.join(output_dir, fname)
        with open(outpath, 'w') as f:
            json.dump(result, f)

        return {"idx": idx, "name": name, "status": "ok",
                "elapsed": round(elapsed, 1),
                "concentration": round(stats["concentration"], 2)}

    except Exception as e:
        return {"idx": idx, "name": name, "status": "error", "reason": str(e)}


def main():
    # Load geometry database
    db_path = sys.argv[1] if len(sys.argv) > 1 else "geometric_distortion_database.json"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "fdtd_results"

    with open(db_path) as f:
        database = json.load(f)

    os.makedirs(output_dir, exist_ok=True)

    print(f"FDTD GEOMETRIC CAVITY SWEEP")
    print(f"=" * 60)
    print(f"  Geometries: {len(database)}")
    print(f"  Grid: 48³ ({48**3:,} cells)")
    print(f"  Output: {output_dir}/")
    print(f"  CPUs: {cpu_count()}")
    print(f"  Parallel workers: {min(cpu_count(), 8)}")
    print(f"=" * 60)

    # Prepare arguments
    args = [(idx, entry, output_dir) for idx, entry in enumerate(database)]

    # Run in parallel
    n_workers = min(cpu_count(), 8)
    t_start = time.time()

    with Pool(n_workers) as pool:
        results = []
        for i, result in enumerate(pool.imap_unordered(run_single_geometry, args)):
            results.append(result)
            status = result["status"]
            name = result["name"][:30]
            if status == "ok":
                print(f"  [{i+1:3d}/{len(database)}] {name:30s} "
                      f"{result['elapsed']:5.1f}s  conc={result['concentration']:.1f}x")
            else:
                print(f"  [{i+1:3d}/{len(database)}] {name:30s} {status}: {result.get('reason','')}")

    t_total = time.time() - t_start

    # Summary
    ok = sum(1 for r in results if r["status"] == "ok")
    skip = sum(1 for r in results if r["status"] == "skip")
    err = sum(1 for r in results if r["status"] == "error")

    print(f"\n{'=' * 60}")
    print(f"  COMPLETE in {t_total:.0f} seconds ({t_total/60:.1f} min)")
    print(f"  OK: {ok}  Skip: {skip}  Error: {err}")
    print(f"  Results in: {output_dir}/")
    print(f"{'=' * 60}")

    # Save summary
    summary_path = os.path.join(output_dir, "fdtd_summary.json")
    with open(summary_path, 'w') as f:
        json.dump({"total": len(database), "ok": ok, "skip": skip, "error": err,
                   "elapsed_sec": round(t_total, 1), "results": results}, f, indent=2)
    print(f"  Summary: {summary_path}")


if __name__ == "__main__":
    main()
