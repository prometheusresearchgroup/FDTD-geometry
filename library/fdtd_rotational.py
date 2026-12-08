#!/usr/bin/env python3
"""
FDTD ROTATIONAL HEAT MAP — Geometry spins at dimensional ratio
================================================================
Date: 2026-04-09

Each geometry rotates at the angular velocity corresponding to its
dimensional regime:
  2D shapes: omega = 1.500 (the {2,3} ratio)
  3D shapes: omega = 1.618 (phi, the {3,5} ratio)
  4D shapes: omega = 1.707 (the 4D ratio)

Frequency is PULSED: f|t rhythm (on-off-on-off).
The pulse duty cycle follows the 29% percolation threshold:
  29% ON, 71% OFF per cycle.

This shows what happens when geometry + rotation + pulse interact.
"""

import numpy as np
import json
import os
import sys
import time
from multiprocessing import Pool, cpu_count
from scipy.spatial import ConvexHull, Delaunay
import math


# Dimensional rotation rates
OMEGA_2D = 1.500
OMEGA_3D = 1.618034
OMEGA_4D = 1.707
PERCOLATION = 0.29  # pulse duty cycle


class RotationalFDTD:
    """3D FDTD with rotating cavity boundary and pulsed source."""

    def __init__(self, N=48, c=1.0, dt_factor=0.4):
        self.N = N
        self.c = c
        self.dx = 2.0 / N
        self.dt = dt_factor * self.dx / (c * np.sqrt(3))
        self.u = np.zeros((N, N, N), dtype=np.float32)
        self.u_prev = np.zeros((N, N, N), dtype=np.float32)
        self.mask = np.ones((N, N, N), dtype=np.float32)
        self.damping = np.ones((N, N, N), dtype=np.float32)
        self.energy_map = np.zeros((N, N, N), dtype=np.float32)
        self._add_damping_layer(width=3)

    def _add_damping_layer(self, width=3):
        N = self.N
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    dist = min(i, j, k, N-1-i, N-1-j, N-1-k)
                    if dist < width:
                        self.damping[i, j, k] = 0.5 + 0.5 * dist / width

    def _rotate_vertices(self, vertices, angle_rad):
        """Rotate vertices around z-axis by angle_rad."""
        c, s = math.cos(angle_rad), math.sin(angle_rad)
        rotated = []
        for v in vertices:
            x, y, z = v[0], v[1], v[2]
            rotated.append([c*x - s*y, s*x + c*y, z])
        return rotated

    def _build_mask_from_vertices(self, vertices):
        """Build cavity mask from vertices using Delaunay."""
        verts = np.array(vertices)
        N = self.N
        scale = 0.7
        try:
            delaunay = Delaunay(verts * scale)
        except:
            # Fallback sphere
            center = N / 2.0
            self.mask[:] = 0
            for i in range(N):
                for j in range(N):
                    for k in range(N):
                        r = np.sqrt((i-center)**2 + (j-center)**2 + (k-center)**2)
                        if r < 0.7 * N / 2.0:
                            self.mask[i, j, k] = 1.0
            return

        self.mask[:] = 0
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    x = -1.0 + 2.0 * i / N
                    y = -1.0 + 2.0 * j / N
                    z = -1.0 + 2.0 * k / N
                    if delaunay.find_simplex([x, y, z]) >= 0:
                        self.mask[i, j, k] = 1.0

    def _step(self):
        c2dt2_dx2 = (self.c * self.dt / self.dx) ** 2
        u_new = np.zeros_like(self.u)
        u_new[1:-1, 1:-1, 1:-1] = (
            2 * self.u[1:-1, 1:-1, 1:-1] - self.u_prev[1:-1, 1:-1, 1:-1] +
            c2dt2_dx2 * (
                self.u[2:, 1:-1, 1:-1] + self.u[:-2, 1:-1, 1:-1] +
                self.u[1:-1, 2:, 1:-1] + self.u[1:-1, :-2, 1:-1] +
                self.u[1:-1, 1:-1, 2:] + self.u[1:-1, 1:-1, :-2] -
                6 * self.u[1:-1, 1:-1, 1:-1]
            )
        )
        u_new *= self.mask
        u_new *= self.damping
        self.u_prev = self.u.copy()
        self.u = u_new

    def run_rotational(self, vertices, omega, n_steps=300, freq=5.0,
                       pulse_duty=0.29, accumulate_from=150):
        """Run with rotating cavity and pulsed source."""
        N = self.N
        center = N // 2
        sigma = 3

        for t in range(n_steps):
            time_val = t * self.dt
            rotation_angle = omega * time_val

            # Rebuild mask every 10 steps (rotating cavity)
            if t % 10 == 0:
                rotated_verts = self._rotate_vertices(vertices, rotation_angle)
                self._build_mask_from_vertices(rotated_verts)

            # Pulsed source: ON for duty% of each cycle
            cycle_phase = (time_val * freq) % 1.0
            pulse_on = 1.0 if cycle_phase < pulse_duty else 0.0

            # Inject source if pulse is ON
            if pulse_on > 0 and t < n_steps - 50:
                temporal = pulse_on * math.sin(2 * math.pi * freq * time_val) * 0.05
                for di in range(-2, 3):
                    for dj in range(-2, 3):
                        for dk in range(-2, 3):
                            ii, jj, kk = center+di, center+dj, center+dk
                            if 0 <= ii < N and 0 <= jj < N and 0 <= kk < N:
                                r2 = di**2 + dj**2 + dk**2
                                spatial = math.exp(-r2 / 2.0)
                                self.u[ii, jj, kk] += temporal * spatial

            self._step()

            if t >= accumulate_from:
                self.energy_map += self.u ** 2

        n_accum = n_steps - accumulate_from
        if n_accum > 0:
            self.energy_map /= n_accum

    def get_cross_sections(self):
        c = self.N // 2
        return {
            "xy": self.energy_map[:, :, c].tolist(),
            "xz": self.energy_map[:, c, :].tolist(),
            "yz": self.energy_map[c, :, :].tolist(),
        }

    def get_stats(self):
        e = self.energy_map[self.mask > 0.5]
        if len(e) == 0:
            return {"max": 0, "mean": 0, "std": 0, "concentration": 0}
        return {
            "max": float(np.max(e)),
            "mean": float(np.mean(e)),
            "std": float(np.std(e)),
            "concentration": float(np.max(e) / np.mean(e)) if np.mean(e) > 0 else 0,
        }


def get_omega(dimension_str):
    """Get rotation rate from dimension string."""
    d = dimension_str.lower()
    if '4d' in d:
        return OMEGA_4D
    elif '3d' in d or '{3,5}' in d or 'spiral' in d or 'ring' in d:
        return OMEGA_3D
    elif '2d' in d or 'bridge' in d:
        return OMEGA_2D
    elif 'f|t' in d:
        return OMEGA_3D  # bicone reads at 3D
    else:
        return OMEGA_3D  # default


def run_single(args):
    idx, entry, output_dir = args
    name = entry.get("name", f"geom_{idx}")
    topology = entry.get("topology", "unknown")
    vertices = entry.get("vertices", [])
    dimension = entry.get("dimension", "3D")

    if len(vertices) < 3:
        return {"idx": idx, "name": name, "status": "skip"}

    try:
        t0 = time.time()
        omega = get_omega(dimension)

        sim = RotationalFDTD(N=48, c=1.0, dt_factor=0.4)
        sim.run_rotational(vertices, omega, n_steps=300, freq=5.0,
                          pulse_duty=PERCOLATION, accumulate_from=150)

        cross = sim.get_cross_sections()
        stats = sim.get_stats()
        elapsed = time.time() - t0

        result = {
            "idx": idx, "name": name, "topology": topology,
            "N_verts": entry.get("N", 0),
            "status": "ok", "elapsed_sec": round(elapsed, 1),
            "omega": omega, "dimension": dimension,
            "stats": stats, "cross_sections": cross,
            "distortion_param": entry.get("distortion_param", "none"),
            "distortion_value": entry.get("distortion_value", 0),
            "sphericity": entry.get("sphericity", 0),
            "characteristic_angles": entry.get("characteristic_angles", []),
        }

        fname = f"rot_{idx:03d}_{topology}.json"
        with open(os.path.join(output_dir, fname), 'w') as f:
            json.dump(result, f)

        return {"idx": idx, "name": name, "status": "ok",
                "elapsed": round(elapsed, 1),
                "concentration": round(stats["concentration"], 2),
                "omega": omega}
    except Exception as e:
        return {"idx": idx, "name": name, "status": "error", "reason": str(e)}


def main():
    db_path = sys.argv[1] if len(sys.argv) > 1 else "geometric_distortion_database.json"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "rot_results"

    with open(db_path) as f:
        database = json.load(f)

    os.makedirs(output_dir, exist_ok=True)
    n_workers = min(cpu_count(), 8)

    print(f"ROTATIONAL FDTD — Geometry spins at dimensional ratio")
    print(f"  Geometries: {len(database)}")
    print(f"  2D omega: {OMEGA_2D}, 3D omega: {OMEGA_3D}, 4D omega: {OMEGA_4D}")
    print(f"  Pulse duty: {PERCOLATION*100:.0f}% (percolation threshold)")
    print(f"  Workers: {n_workers}")

    args = [(idx, entry, output_dir) for idx, entry in enumerate(database)]
    t_start = time.time()

    with Pool(n_workers) as pool:
        results = []
        for i, result in enumerate(pool.imap_unordered(run_single, args)):
            results.append(result)
            if result["status"] == "ok":
                if (i+1) % 10 == 0 or i < 5:
                    print(f"  [{i+1:3d}/{len(database)}] {result['name'][:30]:30s} "
                          f"{result['elapsed']:5.1f}s  conc={result['concentration']:.1f}x  "
                          f"omega={result.get('omega', 0)}")

    t_total = time.time() - t_start
    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n  COMPLETE: {ok}/{len(database)} in {t_total:.0f}s ({t_total/60:.1f}min)")

    summary = {"total": len(database), "ok": ok, "elapsed_sec": round(t_total, 1),
               "results": results}
    with open(os.path.join(output_dir, "rot_summary.json"), 'w') as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
