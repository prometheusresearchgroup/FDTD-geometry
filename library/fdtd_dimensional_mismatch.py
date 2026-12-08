#!/usr/bin/env python3
"""
FDTD DIMENSIONAL MISMATCH — Higher frequency into lower geometry
==================================================================
Date: 2026-04-09

Takes a geometry from one dimensional regime and drives it with the
frequency/rate of a HIGHER dimension.

  2D geometry + 3D frequency → 2D→3D overflow
  2D geometry + 4D frequency → 2D→4D extreme mismatch
  3D geometry + 4D frequency → 3D→4D overflow

This directly simulates the dimensional birth mechanism:
what happens when a lower-dimensional container receives
energy it can't hold?

The comparison baseline is the STATIC heat map (same geometry,
native frequency). If the mismatch maps look DIFFERENT, the
geometry cares about the frequency — and the DIFFERENCE is
the overflow signature.
"""

import numpy as np
import json
import os
import sys
import time
from multiprocessing import Pool, cpu_count
from scipy.spatial import Delaunay
import math

# Dimensional frequencies (driven as source oscillation rate)
FREQ_2D = 3.0   # base frequency for 2D geometries
FREQ_3D = 5.0   # base frequency scaled by phi ratio
FREQ_4D = 6.5   # base frequency scaled by 4D ratio

PERCOLATION = 0.29


class MismatchFDTD:
    """3D FDTD — static geometry, driven at mismatched frequency."""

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

    def set_cavity(self, vertices):
        verts = np.array(vertices)
        N = self.N
        scale = 0.7
        try:
            delaunay = Delaunay(verts * scale)
        except:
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

    def run_mismatched(self, drive_freq, n_steps=300, accumulate_from=150):
        """Run with continuous source at the mismatched frequency."""
        N = self.N
        center = N // 2

        for t in range(n_steps):
            time_val = t * self.dt

            # Continuous sinusoidal source at the DRIVE frequency
            if t < n_steps - 50:
                temporal = math.sin(2 * math.pi * drive_freq * time_val) * 0.05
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


def get_native_dim(dimension_str):
    """Determine the native dimension of a geometry."""
    d = dimension_str.lower()
    if '4d' in d:
        return '4D'
    elif '3d' in d or '{3,5}' in d or 'spiral' in d or 'ring' in d:
        return '3D'
    elif 'f|t' in d:
        return '3D'
    else:
        return '2D'


def get_mismatch_pairs(native_dim):
    """Return list of (drive_freq, label) pairs for mismatched driving."""
    if native_dim == '2D':
        return [
            (FREQ_3D, "2D_geom_3D_freq"),
            (FREQ_4D, "2D_geom_4D_freq"),
        ]
    elif native_dim == '3D':
        return [
            (FREQ_4D, "3D_geom_4D_freq"),
        ]
    elif native_dim == '4D':
        return []  # No higher dimension to drive at (yet)
    return []


def run_single(args):
    idx, entry, drive_freq, mismatch_label, output_dir = args
    name = entry.get("name", f"geom_{idx}")
    topology = entry.get("topology", "unknown")
    vertices = entry.get("vertices", [])
    native_dim = get_native_dim(entry.get("dimension", "3D"))

    if len(vertices) < 3:
        return {"idx": idx, "name": name, "status": "skip",
                "mismatch": mismatch_label}

    try:
        t0 = time.time()
        sim = MismatchFDTD(N=48, c=1.0, dt_factor=0.4)
        sim.set_cavity(vertices)
        sim.run_mismatched(drive_freq, n_steps=300, accumulate_from=150)

        cross = sim.get_cross_sections()
        stats = sim.get_stats()
        elapsed = time.time() - t0

        result = {
            "idx": idx, "name": name, "topology": topology,
            "N_verts": entry.get("N", 0),
            "status": "ok", "elapsed_sec": round(elapsed, 1),
            "native_dim": native_dim,
            "drive_freq": drive_freq,
            "mismatch": mismatch_label,
            "stats": stats, "cross_sections": cross,
            "distortion_param": entry.get("distortion_param", "none"),
            "distortion_value": entry.get("distortion_value", 0),
            "sphericity": entry.get("sphericity", 0),
            "characteristic_angles": entry.get("characteristic_angles", []),
        }

        fname = f"mismatch_{idx:03d}_{mismatch_label}_{topology}.json"
        with open(os.path.join(output_dir, fname), 'w') as f:
            json.dump(result, f)

        return {"idx": idx, "name": name, "status": "ok",
                "elapsed": round(elapsed, 1),
                "concentration": round(stats["concentration"], 2),
                "mismatch": mismatch_label}
    except Exception as e:
        return {"idx": idx, "name": name, "status": "error",
                "reason": str(e), "mismatch": mismatch_label}


def main():
    db_path = sys.argv[1] if len(sys.argv) > 1 else "geometric_master_database.json"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "mismatch_results"

    with open(db_path) as f:
        database = json.load(f)

    os.makedirs(output_dir, exist_ok=True)
    n_workers = min(cpu_count(), 8)

    # Build the work list: each geometry × each mismatch frequency
    work = []
    for idx, entry in enumerate(database):
        native_dim = get_native_dim(entry.get("dimension", "3D"))
        pairs = get_mismatch_pairs(native_dim)
        for drive_freq, label in pairs:
            work.append((idx, entry, drive_freq, label, output_dir))

    print(f"DIMENSIONAL MISMATCH FDTD")
    print(f"  Geometries: {len(database)}")
    print(f"  Mismatch jobs: {len(work)}")
    print(f"  2D→3D: freq={FREQ_3D}, 2D→4D: freq={FREQ_4D}, 3D→4D: freq={FREQ_4D}")
    print(f"  Workers: {n_workers}")

    t_start = time.time()

    with Pool(n_workers) as pool:
        results = []
        for i, result in enumerate(pool.imap_unordered(run_single, work)):
            results.append(result)
            if result["status"] == "ok" and ((i+1) % 20 == 0 or i < 5):
                print(f"  [{i+1:4d}/{len(work)}] {result['name'][:25]:25s} "
                      f"{result['mismatch']:20s} conc={result['concentration']:.1f}x")

    t_total = time.time() - t_start
    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n  COMPLETE: {ok}/{len(work)} in {t_total:.0f}s ({t_total/60:.1f}min)")

    summary = {"total_jobs": len(work), "total_geoms": len(database),
               "ok": ok, "elapsed_sec": round(t_total, 1), "results": results}
    with open(os.path.join(output_dir, "mismatch_summary.json"), 'w') as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
