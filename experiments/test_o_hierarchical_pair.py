"""TEST O — Septum-aperture-coupled cavity pair (Patent 7 backing).

Patent 7 ("Hierarchical multi-scale cavity composition / onion architecture")
currently has ZERO experimental support. The white paper §3.3 claims that
N cavities arranged in a polyhedral spatial pattern with aperture coupling
form a Level-1 meta-cavity that itself resonates and computes — but no
test demonstrates this. Test D (cipher chain) was actually the OPPOSITE
finding: chains don't propagate (14 orders-of-magnitude signal drop).

Geometry: two octahedra well-separated along x with an explicit PEC
septum (partitioning wall) between them, perpendicular to the axis.
A circular aperture is drilled through the septum. Closed control
(aperture=0) → septum intact → cavities fully isolated. Open aperture →
coupling proceeds through the hole. This matches the patent claim
language ("aperture in shared wall between cavities") cleanly.

Aperture sweep: r = 0 (closed control), 2, 4, 6, 8 cells. R_cells≈53
at 192³, so aperture_r/R goes 0% → 4% → 8% → 11% → 15%.

Pass criteria for hierarchical-composition claim:
  - Closed (r=0): cavity 2 / cavity 1 energy ratio at noise floor
    (verifies septum isolates)
  - Intermediate aperture (r ≈ 4–6 cells): cavity 2 receives ≥ 1% of
    cavity 1's energy → coupling propagates
  - Some peaks shared (Jaccard ≥ 0.2), some distinct (filtering by aperture)
  - Optionally: a meta-resonance peak at frequency below the base
    octahedron fundamental (signature of larger effective cavity)

Failure modes:
  - All apertures give cavity 2 / cavity 1 < 1e-6: no meaningful coupling,
    Patent 7 claim falsified at this geometry
  - Open aperture gives same spectrum in both: cavities merged, no
    hierarchical structure (just one big irregular cavity)

5 aperture levels × ~330s wall solo at 192³ → ~80 min under contention.
"""

import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    EMFDTD3D, C_LIGHT,
    get_octahedron_faces,
    injection_pulsed_ft,
)


NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2  # match F-2 DX so R_cells=29
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
R_CELLS = int(CAVITY_RADIUS_M / DX)
STEPS = 3500
SAMPLE_EVERY = 2

DRIVE_DECOH = 0.10
DRIVE_FREQ = 0.75 * F_FUNDAMENTAL
APERTURE_RADII_CELLS = [0, 2, 4, 6, 8]  # 0 = closed control

# Center separation 2.3 × R leaves ~9-cell gap between cavity boundaries
# (octa extends ±R along x; centers at ±33 cells from grid center → cavities
# from x=1 to x=126 with 9-cell gap centered on x=64 for the septum)
SEPARATION_R = 2.3
SEPTUM_THICKNESS_CELLS = 2

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_o")
os.makedirs(OUT_DIR, exist_ok=True)


def compute_polyhedron_face_data(verts, faces, R_cells, wall_cells=2):
    """Extract face normals, inner & outer plane distances. Reusable across cavities."""
    face_normals, face_dist_inner, face_dist_outer = [], [], []
    for f in faces:
        v0, v1, v2 = verts[f[0]], verts[f[1]], verts[f[2]]
        normal = np.cross(v1 - v0, v2 - v0)
        norm = np.linalg.norm(normal)
        if norm < 1e-10:
            continue
        normal = normal / norm
        d = np.dot(v0, normal)
        if d < 0:
            normal = -normal
            d = -d
        face_normals.append(normal)
        face_dist_inner.append(d * R_cells)
        face_dist_outer.append(d * (R_cells + wall_cells))
    return (np.array(face_normals),
            np.array(face_dist_inner),
            np.array(face_dist_outer))


def cavity_masks(coords, center_xyz, face_normals, face_dist_inner, face_dist_outer):
    """Compute (inside_inner, inside_outer) masks for one cavity at given center."""
    cx, cy, cz = center_xyz
    rel0 = coords[0] - cx
    rel1 = coords[1] - cy
    rel2 = coords[2] - cz
    inside_outer = np.ones(coords.shape[1:], dtype=bool)
    inside_inner = np.ones(coords.shape[1:], dtype=bool)
    for i in range(len(face_normals)):
        n = face_normals[i]
        sd = n[0] * rel0 + n[1] * rel1 + n[2] * rel2
        inside_outer &= (sd <= face_dist_outer[i])
        inside_inner &= (sd <= face_dist_inner[i])
    return inside_inner, inside_outer


def build_aperture_pair(sim, c1, c2, R_cells, verts, faces, aperture_r_cells):
    """Build two octahedra separated by an explicit PEC septum, with a
    circular aperture drilled through it.

    Geometry assumes c1 and c2 are colinear along the x-axis with same
    y and z. The septum is a SEPTUM_THICKNESS_CELLS-thick PEC plane
    perpendicular to x at the midpoint. The aperture is a circular hole
    through the septum, centered on the y-z line connecting the two
    cavity centers.

    Closed (aperture=0): septum is intact, cavities fully isolated.
    Open (aperture>0): coupling proceeds through the hole only.
    """
    Nx, Ny, Nz = sim.Nx, sim.Ny, sim.Nz
    fn, fdi, fdo = compute_polyhedron_face_data(verts, faces, R_cells)
    coords = np.mgrid[0:Nx, 0:Ny, 0:Nz].astype(np.float32)

    inner1, outer1 = cavity_masks(coords, c1, fn, fdi, fdo)
    inner2, outer2 = cavity_masks(coords, c2, fn, fdi, fdo)
    walls1 = outer1 & ~inner1
    walls2 = outer2 & ~inner2

    # Build septum: SEPTUM_THICKNESS_CELLS-thick plane perpendicular to x at midpoint
    mid_x = (c1[0] + c2[0]) // 2
    half_t = SEPTUM_THICKNESS_CELLS // 2
    septum = np.zeros((Nx, Ny, Nz), dtype=bool)
    x_lo = max(0, mid_x - half_t)
    x_hi = min(Nx, mid_x + max(half_t, 1))
    septum[x_lo:x_hi, :, :] = True

    # Drill circular aperture through septum (centered on common y, z axis)
    if aperture_r_cells > 0:
        cy = (c1[1] + c2[1]) // 2
        cz = (c1[2] + c2[2]) // 2
        ys = np.arange(Ny).reshape(1, Ny, 1)
        zs = np.arange(Nz).reshape(1, 1, Nz)
        radial2 = (ys - cy) ** 2 + (zs - cz) ** 2
        in_aperture = radial2 < aperture_r_cells ** 2  # broadcast across x
        # Remove septum cells inside the aperture cylinder
        septum[x_lo:x_hi, :, :] &= ~in_aperture[0, :, :]

    # Clip septum to grid interior region only (don't poke into cavity interiors)
    septum &= ~(inner1 | inner2)

    walls = (walls1 | walls2 | septum) & ~(inner1 | inner2)

    sim.set_conductor(walls)
    return inner1, inner2, walls


def get_octa_vertex_positions(center, R_cells):
    """6 octahedron vertices at unit distance × 0.85 along ±x, ±y, ±z."""
    cx, cy, cz = center
    frac = 0.85
    positions = {}
    for i, v in enumerate([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]):
        pos = (int(cx + v[0] * R_cells * frac),
               int(cy + v[1] * R_cells * frac),
               int(cz + v[2] * R_cells * frac))
        positions[f"vtx_{i:02d}"] = pos
    return positions


def find_top_peaks(spec, freqs, top_n=10, noise_floor_db=-30, min_sep_hz=5e7):
    spec = np.asarray(spec)
    if spec.max() <= 0:
        return []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_floor_db)
    cand = np.where(is_peak)[0] + 1
    cand = sorted(cand, key=lambda i: -spec[i])
    accepted = []
    for c in cand:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
        if len(accepted) >= top_n:
            break
    return [{"freq_hz": float(freqs[i]), "amp": float(np.sqrt(spec[i]))} for i in accepted]


def run_pair(aperture_r_cells):
    sim = EMFDTD3D(NX, NY, NZ, DX)
    verts, faces = get_octahedron_faces()

    # Place two octahedra along x axis
    sep = SEPARATION_R * R_CELLS
    cx0 = NX // 2 - int(sep / 2)
    cx1 = NX // 2 + int(sep / 2)
    cy = NY // 2
    cz = NZ // 2
    c1 = (cx0, cy, cz)
    c2 = (cx1, cy, cz)

    inner1, inner2, walls = build_aperture_pair(sim, c1, c2, R_CELLS, verts, faces, aperture_r_cells)
    n_int1 = int(inner1.sum())
    n_int2 = int(inner2.sum())

    # Vertex positions for both cavities
    vp1 = get_octa_vertex_positions(c1, R_CELLS)
    vp2 = get_octa_vertex_positions(c2, R_CELLS)

    # F-2 drive: 3 source points on a circle inside cavity 1
    def drive_pts(c):
        pts = []
        for k in range(3):
            ang = 2 * math.pi * k / 3
            sx = int(c[0] + R_CELLS * 0.5 * math.cos(ang))
            sy = int(c[1] + R_CELLS * 0.5 * math.sin(ang))
            sz = c[2]
            sx = max(1, min(NX - 2, sx)); sy = max(1, min(NY - 2, sy))
            pts.append((sx, sy, sz))
        return pts
    src_pts = drive_pts(c1)

    series1 = {n: [] for n in vp1}
    series2 = {n: [] for n in vp2}
    duty = 1.0 - DRIVE_DECOH

    t0 = time.monotonic()
    for step in range(STEPS):
        t = step * sim.dt
        sa = injection_pulsed_ft(t, DRIVE_FREQ, duty=duty)
        for sx, sy, sz in src_pts:
            sim.Ez[sx, sy, sz] += sa
        sim.step()
        if step % SAMPLE_EVERY == 0:
            for name, (vx, vy, vz) in vp1.items():
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                series1[name].append(sim.field_magnitude_at(vx, vy, vz))
            for name, (vx, vy, vz) in vp2.items():
                vx = max(0, min(NX - 1, vx)); vy = max(0, min(NY - 1, vy)); vz = max(0, min(NZ - 1, vz))
                series2[name].append(sim.field_magnitude_at(vx, vy, vz))
    elapsed = time.monotonic() - t0

    sample_dt = sim.dt * SAMPLE_EVERY

    def analyze(series_dict, label):
        per_v = {}
        all_peaks = []
        rms_list = []
        for name, ts in series_dict.items():
            sig = np.array(ts, dtype=np.float64)
            skip = len(sig) // 2
            sig_post = sig[skip:]
            if len(sig_post) < 4:
                continue
            rms = float(np.sqrt(np.mean(sig_post ** 2)))
            rms_list.append(rms)
            sig_w = (sig_post - np.mean(sig_post)) * np.hanning(len(sig_post))
            spec = np.abs(np.fft.rfft(sig_w)) ** 2
            freqs = np.fft.rfftfreq(len(sig_w), d=sample_dt)
            peaks = find_top_peaks(spec, freqs, top_n=10)
            per_v[name] = {"rms": rms, "peaks": peaks}
            all_peaks.extend(p["freq_hz"] for p in peaks)
        n_unique = len(set(round(f / 1e8) for f in all_peaks))
        total_energy = sum(r ** 2 for r in rms_list)
        return {
            "label": label,
            "per_vertex": per_v,
            "n_unique_peaks": n_unique,
            "total_energy": total_energy,
            "rms_per_vertex": rms_list,
            "max_rms": max(rms_list) if rms_list else 0.0,
        }

    a1 = analyze(series1, "cavity_1_driven")
    a2 = analyze(series2, "cavity_2_distal")

    # Coupling metric: cavity 2 / cavity 1 energy ratio
    if a1["total_energy"] > 0:
        coupling_ratio = a2["total_energy"] / a1["total_energy"]
    else:
        coupling_ratio = 0.0

    # Spectrum overlap: do the two cavities share frequencies?
    peaks1 = set()
    for v in a1["per_vertex"].values():
        for p in v["peaks"]:
            peaks1.add(round(p["freq_hz"] / 1e8))
    peaks2 = set()
    for v in a2["per_vertex"].values():
        for p in v["peaks"]:
            peaks2.add(round(p["freq_hz"] / 1e8))
    if peaks1 and peaks2:
        jaccard = len(peaks1 & peaks2) / len(peaks1 | peaks2)
    else:
        jaccard = 0.0

    # Look for meta-resonance: lowest peak frequency in cavity 2 vs base octa fundamental
    octa_fund = F_FUNDAMENTAL  # rough — actual octa mode is geometry-dependent
    cavity2_peak_freqs = sorted(p["freq_hz"] for v in a2["per_vertex"].values() for p in v["peaks"])
    cavity1_peak_freqs = sorted(p["freq_hz"] for v in a1["per_vertex"].values() for p in v["peaks"])
    lowest_in_2 = cavity2_peak_freqs[0] if cavity2_peak_freqs else None
    lowest_in_1 = cavity1_peak_freqs[0] if cavity1_peak_freqs else None

    return {
        "aperture_r_cells": aperture_r_cells,
        "aperture_pct_of_R": 100 * aperture_r_cells / R_CELLS,
        "interior_cells_1": n_int1,
        "interior_cells_2": n_int2,
        "wall_time_s": elapsed,
        "cavity_1": {k: v for k, v in a1.items() if k != "per_vertex"},
        "cavity_2": {k: v for k, v in a2.items() if k != "per_vertex"},
        "per_vertex_1": {n: a1["per_vertex"][n] for n in a1["per_vertex"]},
        "per_vertex_2": {n: a2["per_vertex"][n] for n in a2["per_vertex"]},
        "coupling_energy_ratio": coupling_ratio,
        "jaccard_peak_overlap": jaccard,
        "lowest_peak_cavity_1_hz": lowest_in_1,
        "lowest_peak_cavity_2_hz": lowest_in_2,
    }


def main():
    print(f"TEST O — Hierarchical aperture-coupled octahedra")
    print(f"  Grid: {NX}^3, dx={DX:.3e} m, R_cells={R_CELLS}")
    print(f"  Cavity separation: {SEPARATION_R} × R = {int(SEPARATION_R * R_CELLS)} cells center-to-center")
    print(f"  Aperture radii: {APERTURE_RADII_CELLS} cells "
          f"(0%, {[f'{100*a/R_CELLS:.0f}%' for a in APERTURE_RADII_CELLS[1:]]} of R)")
    print(f"  Drive: F-2 protocol at cavity 1, decoh={DRIVE_DECOH}, freq={DRIVE_FREQ/1e9:.2f} GHz")
    print()

    results = []
    for ar in APERTURE_RADII_CELLS:
        print(f"  Aperture r={ar} cells ({100*ar/R_CELLS:.0f}% of R)...")
        r = run_pair(ar)
        results.append(r)
        ratio = r["coupling_energy_ratio"]
        if ratio > 0:
            ratio_db = 10 * math.log10(ratio)
        else:
            ratio_db = float("-inf")
        print(f"    interior_1={r['interior_cells_1']}, interior_2={r['interior_cells_2']}, "
              f"wall={r['wall_time_s']:.0f}s")
        print(f"    Cavity 1: {r['cavity_1']['n_unique_peaks']:>3} peaks  "
              f"max_rms={r['cavity_1']['max_rms']:.3e}")
        print(f"    Cavity 2: {r['cavity_2']['n_unique_peaks']:>3} peaks  "
              f"max_rms={r['cavity_2']['max_rms']:.3e}")
        print(f"    Coupling ratio E2/E1 = {ratio:.3e}  ({ratio_db:.1f} dB)")
        print(f"    Spectrum overlap (Jaccard): {r['jaccard_peak_overlap']:.2f}")

    # Verdict
    print(f"\n=== HIERARCHICAL COUPLING VERDICT ===")
    closed = next((r for r in results if r["aperture_r_cells"] == 0), None)
    open_4 = next((r for r in results if r["aperture_r_cells"] == 4), None)
    if closed and open_4:
        baseline = closed["coupling_energy_ratio"]
        coupled = open_4["coupling_energy_ratio"]
        gain = coupled / max(baseline, 1e-30)
        print(f"  Closed (r=0): E2/E1 = {baseline:.3e}")
        print(f"  Open (r=4 cells): E2/E1 = {coupled:.3e}")
        print(f"  Aperture gain: {gain:.1e}× over closed control")
        if coupled >= 1e-2 and open_4["jaccard_peak_overlap"] >= 0.2:
            verdict = "HIERARCHICAL COUPLING WORKS — Patent 7 backed"
        elif coupled >= 1e-3:
            verdict = "WEAK COUPLING — Patent 7 claim is marginal, may need different geometry"
        else:
            verdict = "NO MEANINGFUL COUPLING — Patent 7 hierarchical claim falsified at this geometry"
        print(f"  Verdict: {verdict}")
    else:
        verdict = "INDETERMINATE"

    out_path = os.path.join(OUT_DIR, "test_o_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "test": "O", "date": "2026-05-10",
            "config": {
                "grid": [NX, NY, NZ], "dx": DX, "R_cells": R_CELLS,
                "separation_R": SEPARATION_R,
                "aperture_radii_cells": APERTURE_RADII_CELLS,
                "drive_decoh": DRIVE_DECOH, "drive_freq_hz": DRIVE_FREQ,
                "shape": "octahedron",
            },
            "results": results,
            "verdict": verdict,
        }, f, indent=2, default=str)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
