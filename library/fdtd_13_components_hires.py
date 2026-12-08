#!/usr/bin/env python3
"""
HIGH-FIDELITY FDTD — 13 COMPONENT GEOMETRIES
==============================================
Date: 2026-04-10

Run each of the 13 circuit components at higher resolution (96³)
with pulsed injection (29% duty) to get definitive specs.

Standardized measurements:
  - Concentration: max/mean in cavity
  - Axis/diagonal: computed identically for all 3 views
  - View anisotropy: max - min of axis/diagonal across 3 views
  - Wall fraction: outer 20% of each dimension
  - Center fraction: inner 10% of each dimension (STANDARDIZED)
  - Radial profile: energy density at each ring from center

Grid: 96³ (8x the cells of 48³, much better resolution)
Steps: 500 (longer for better convergence)
Accumulate from: 250 (discard first half)
"""

import numpy as np
import json
import os
import sys
import time
import math
from multiprocessing import Pool, cpu_count
from scipy.spatial import Delaunay

PERCOLATION = 0.29


# The 13 component geometries — exact vertices
def make_vertices(topo):
    """Generate exact vertices for each topology."""

    if topo == "tetrahedron":
        return [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]

    elif topo == "octahedron":
        return [[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]

    elif topo == "trigonal_prism":
        v = []
        for z in [0.6, -0.6]:
            for i in range(3):
                a = 2*math.pi*i/3 + (math.pi/6 if z < 0 else 0)
                v.append([math.cos(a), math.sin(a), z])
        return v

    elif topo == "cube":
        return [[s1,s2,s3] for s1 in [1,-1] for s2 in [1,-1] for s3 in [1,-1]]

    elif topo == "square_antiprism":
        v = []
        for i in range(4):
            a = 2*math.pi*i/4
            v.append([math.cos(a), math.sin(a), 0.5])
        for i in range(4):
            a = 2*math.pi*(i+0.5)/4
            v.append([math.cos(a), math.sin(a), -0.5])
        return v

    elif topo == "pentagonal_bipyramid":
        v = [[0,0,1],[0,0,-1]]
        for i in range(5):
            a = 2*math.pi*i/5
            v.append([math.cos(a), math.sin(a), 0])
        return v

    elif topo == "cuboctahedron":
        v = []
        for s1 in [1,-1]:
            for s2 in [1,-1]:
                v.append([s1,s2,0])
                v.append([s1,0,s2])
                v.append([0,s1,s2])
        return v

    elif topo == "icosahedron":
        phi = (1+math.sqrt(5))/2
        v = []
        for s1 in [1,-1]:
            for s2 in [1,-1]:
                v.append([0,s1,s2*phi])
                v.append([s1,s2*phi,0])
                v.append([s2*phi,0,s1])
        return v

    elif topo == "stellated_octahedron":
        v1 = [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]
        v2 = [[-1,-1,-1],[-1,1,1],[1,-1,1],[1,1,-1]]
        return v1 + v2

    elif topo == "bicone":
        v = [[0,0,1],[0,0,-1]]
        for i in range(8):
            a = 2*math.pi*i/8
            v.append([0.7*math.cos(a), 0.7*math.sin(a), 0])
        return v

    elif topo == "hexagonal_prism":
        v = []
        for z in [0.5, -0.5]:
            for i in range(6):
                a = 2*math.pi*i/6
                v.append([math.cos(a), math.sin(a), z])
        return v

    elif topo == "dodecahedron":
        phi = (1+math.sqrt(5))/2
        iphi = 1/phi
        v = []
        for s1 in [1,-1]:
            for s2 in [1,-1]:
                for s3 in [1,-1]:
                    v.append([s1,s2,s3])
        for s1 in [1,-1]:
            for s2 in [1,-1]:
                v.append([0,s1*iphi,s2*phi])
                v.append([s1*iphi,s2*phi,0])
                v.append([s2*phi,0,s1*iphi])
        return v

    elif topo == "truncated_octahedron":
        v = set()
        for p in [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]:
            for s1 in [1,-1]:
                for s2 in [1,-1]:
                    pt = [0,0,0]
                    pt[p[0]] = 0
                    pt[p[1]] = s1*1
                    pt[p[2]] = s2*2
                    v.add(tuple(pt))
        return [list(x) for x in v]

    return []


def normalize_sphere(verts, R=1.0):
    result = []
    for v in verts:
        v = np.array(v, dtype=float)
        n = np.linalg.norm(v)
        if n > 1e-10:
            result.append((v * R / n).tolist())
        else:
            result.append(v.tolist())
    return result


class HiResFDTD:
    """High-resolution 3D FDTD for component characterization."""

    def __init__(self, N=96, c=1.0, dt_factor=0.4):
        self.N = N
        self.c = c
        self.dx = 2.0 / N
        self.dt = dt_factor * self.dx / (c * math.sqrt(3))
        self.u = np.zeros((N,N,N), dtype=np.float32)
        self.u_prev = np.zeros((N,N,N), dtype=np.float32)
        self.mask = np.ones((N,N,N), dtype=np.float32)
        self.damping = np.ones((N,N,N), dtype=np.float32)
        self.energy_map = np.zeros((N,N,N), dtype=np.float32)
        self._add_damping(4)

    def _add_damping(self, w):
        N = self.N
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    d = min(i,j,k,N-1-i,N-1-j,N-1-k)
                    if d < w:
                        self.damping[i,j,k] = 0.5 + 0.5*d/w

    def set_cavity(self, vertices):
        verts = np.array(vertices)
        N = self.N
        scale = 0.7
        try:
            delaunay = Delaunay(verts * scale)
        except:
            center = N/2.0
            self.mask[:] = 0
            for i in range(N):
                for j in range(N):
                    for k in range(N):
                        r = math.sqrt((i-center)**2+(j-center)**2+(k-center)**2)
                        if r < 0.7*N/2:
                            self.mask[i,j,k] = 1.0
            return
        self.mask[:] = 0
        for i in range(N):
            for j in range(N):
                for k in range(N):
                    x = -1.0 + 2.0*i/N
                    y = -1.0 + 2.0*j/N
                    z = -1.0 + 2.0*k/N
                    if delaunay.find_simplex([x,y,z]) >= 0:
                        self.mask[i,j,k] = 1.0

    def _step(self):
        c2 = (self.c*self.dt/self.dx)**2
        u = self.u; up = self.u_prev
        un = np.zeros_like(u)
        un[1:-1,1:-1,1:-1] = (
            2*u[1:-1,1:-1,1:-1] - up[1:-1,1:-1,1:-1] +
            c2*(u[2:,1:-1,1:-1]+u[:-2,1:-1,1:-1]+
                u[1:-1,2:,1:-1]+u[1:-1,:-2,1:-1]+
                u[1:-1,1:-1,2:]+u[1:-1,1:-1,:-2]-
                6*u[1:-1,1:-1,1:-1])
        )
        un *= self.mask * self.damping
        self.u_prev = u.copy()
        self.u = un

    def run_pulsed(self, n_steps=500, freq=5.0, duty=0.29, acc_from=250):
        N = self.N; c = N//2
        for t in range(n_steps):
            tv = t*self.dt
            phase = (tv*freq) % 1.0
            pulse = 1.0 if phase < duty else 0.0
            if pulse > 0 and t < n_steps-80:
                temporal = pulse * math.sin(2*math.pi*freq*tv) * 0.05
                for di in range(-2,3):
                    for dj in range(-2,3):
                        for dk in range(-2,3):
                            ii,jj,kk = c+di,c+dj,c+dk
                            if 0<=ii<N and 0<=jj<N and 0<=kk<N:
                                r2 = di*di+dj*dj+dk*dk
                                self.u[ii,jj,kk] += temporal*math.exp(-r2/2.0)
            self._step()
            if t >= acc_from:
                self.energy_map += self.u**2
        n_acc = n_steps - acc_from
        if n_acc > 0:
            self.energy_map /= n_acc

    def get_full_analysis(self):
        """Standardized analysis of the energy map."""
        N = self.N; c = N//2
        e = self.energy_map

        # Stats
        e_in = e[self.mask > 0.5]
        stats = {
            "max": float(np.max(e_in)) if len(e_in) else 0,
            "mean": float(np.mean(e_in)) if len(e_in) else 0,
            "std": float(np.std(e_in)) if len(e_in) else 0,
            "concentration": float(np.max(e_in)/np.mean(e_in)) if len(e_in) and np.mean(e_in)>0 else 0,
        }

        # Cross sections
        cross = {
            "xy": e[:,:,c].tolist(),
            "xz": e[:,c,:].tolist(),
            "yz": e[c,:,:].tolist(),
        }

        # Standardized metrics for each plane
        metrics = {}
        for plane_name, arr_2d in [("xy",e[:,:,c]),("xz",e[:,c,:]),("yz",e[c,:,:])]:
            arr = arr_2d
            total = np.sum(arr)
            if total < 1e-15:
                metrics[plane_name] = {"axis_diag":0,"center_frac":0,"wall_frac":0}
                continue

            # Axis/diagonal
            row = np.sum(arr[c-1:c+2,:])
            col = np.sum(arr[:,c-1:c+2])
            axis = (row+col)/2
            diag = sum(arr[i,i]+arr[i,N-1-i] for i in range(N))
            ad = axis/(diag+1e-15)

            # Center fraction: STANDARDIZED as inner 10% radius
            center_r = max(2, N//10)
            center_mask = np.zeros_like(arr, dtype=bool)
            for i in range(N):
                for j in range(N):
                    if math.sqrt((i-c)**2+(j-c)**2) <= center_r:
                        center_mask[i,j] = True
            cf = np.sum(arr[center_mask])/total

            # Wall fraction: outer 20%
            margin = max(2, N//5)
            wall_mask = np.zeros_like(arr, dtype=bool)
            wall_mask[:margin,:] = True; wall_mask[-margin:,:] = True
            wall_mask[:,:margin] = True; wall_mask[:,-margin:] = True
            wf = np.sum(arr[wall_mask])/total

            # Mid fraction
            mf = 1.0 - cf - wf

            metrics[plane_name] = {
                "axis_diag": round(float(ad),4),
                "center_frac": round(float(cf),4),
                "wall_frac": round(float(wf),4),
                "mid_frac": round(float(mf),4),
            }

        # View anisotropy
        ad_vals = [m["axis_diag"] for m in metrics.values()]
        view_aniso = max(ad_vals) - min(ad_vals) if ad_vals else 0

        # Radial profile (standardized)
        radial = []
        for r in range(0, N//2):
            ring_sum = 0; ring_count = 0
            for i in range(N):
                for j in range(N):
                    dist = math.sqrt((i-c)**2+(j-c)**2)
                    if r <= dist < r+1:
                        ring_sum += e[i,c,j]  # use XZ plane
                        ring_count += 1
            if ring_count > 0:
                radial.append(round(float(ring_sum/ring_count),8))
            else:
                radial.append(0)

        return {
            "stats": stats,
            "cross_sections": cross,
            "metrics_per_plane": metrics,
            "view_anisotropy": round(float(view_aniso),4),
            "radial_profile": radial,
        }


def run_component(args):
    topo, output_dir = args
    t0 = time.time()

    verts = normalize_sphere(make_vertices(topo))
    if len(verts) < 3:
        return {"topo": topo, "status": "skip", "reason": "< 3 vertices"}

    try:
        sim = HiResFDTD(N=96, c=1.0, dt_factor=0.4)
        sim.set_cavity(verts)
        sim.run_pulsed(n_steps=500, freq=5.0, duty=0.29, acc_from=250)
        analysis = sim.get_full_analysis()
        elapsed = time.time() - t0

        result = {
            "topology": topo,
            "N_vertices": len(verts),
            "grid": 96,
            "steps": 500,
            "pulse_duty": 0.29,
            "status": "ok",
            "elapsed_sec": round(elapsed,1),
            **analysis,
        }

        outpath = os.path.join(output_dir, f"hires_{topo}.json")
        with open(outpath, 'w') as f:
            json.dump(result, f, indent=2)

        conc = analysis["stats"]["concentration"]
        aniso = analysis["view_anisotropy"]
        print(f"  {topo:30s} {elapsed:6.1f}s  conc={conc:.1f}x  aniso={aniso:.3f}")
        return {"topo": topo, "status": "ok", "elapsed": round(elapsed,1), "conc": round(conc,1)}

    except Exception as e:
        return {"topo": topo, "status": "error", "reason": str(e)}


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "hires_results"
    os.makedirs(output_dir, exist_ok=True)

    topos = [
        "tetrahedron", "octahedron", "trigonal_prism", "cube",
        "square_antiprism", "pentagonal_bipyramid", "cuboctahedron",
        "icosahedron", "stellated_octahedron", "bicone",
        "hexagonal_prism", "dodecahedron", "truncated_octahedron",
    ]

    n_workers = min(cpu_count(), 8)
    print(f"HIGH-FIDELITY FDTD — 13 COMPONENTS")
    print(f"  Grid: 96³ ({96**3:,} cells)")
    print(f"  Steps: 500, pulse duty: 29%")
    print(f"  Workers: {n_workers}")
    print(f"=" * 60)

    args = [(t, output_dir) for t in topos]
    t_start = time.time()

    with Pool(n_workers) as pool:
        results = list(pool.imap_unordered(run_component, args))

    t_total = time.time() - t_start
    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n  COMPLETE: {ok}/13 in {t_total:.0f}s ({t_total/60:.1f}min)")

    summary = {"total": 13, "ok": ok, "elapsed": round(t_total,1), "results": results}
    with open(os.path.join(output_dir, "hires_summary.json"), 'w') as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
