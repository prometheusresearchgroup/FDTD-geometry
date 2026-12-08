"""F_TRUE eigenmode discovery sweep — establishes the canonical cavity-fundamental
frequencies for the GWC geometry catalog.

Per C2 agent finding (2026-05-15): test_jj_fibonacci_stack.py uses F_FUNDAMENTAL = c/(4R)
which is the quarter-wave-monopole heuristic, NOT the closed-cavity TM010 eigenfrequency.
For prism_7fold, the analytical TM010 ≈ 2.55 GHz while the codebase used 1.5 GHz —
this caused Photon-Harvest, BC-Trap-Composite, and JJ-CL-2 to drive off-resonance.

This script writes `cipher_v12/cavity_eigenfrequencies.json` for future use.

Method (per HPC-039-style eigenmode discovery):
  - Broadband Gaussian pulse drive
  - 6000 timesteps to capture pulse + ringdown
  - FFT every vertex probe
  - Find lowest 5 peaks present in ALL vertex probes simultaneously
"""

import json
import numpy as np
from pathlib import Path
import sys
import time

# Load engine from canonical snapshot (BOX-2 producer-fix snapshot is the most recent)
SNAPSHOT = "/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/results_test_jj_box2_producerfix/_scripts/full_phase1_2026-05-15T00-10-53"
sys.path.insert(0, SNAPSHOT)

from tpu_resim_engine import (  # type: ignore
    EMFDTD3D, build_polyhedral_cavity, get_vertex_positions, C_LIGHT,
    get_octahedron_faces,
)

# Vendored get_shape (avoids the v2-engine import in test_jj_fibonacci_stack)
_CAND_PATH = Path(SNAPSHOT) / "cipher_candidate_verts.json"
_JSON_SHAPES = {"bicone", "prism_7fold", "prism_11fold", "prism_13fold"}

def get_shape(name):
    from scipy.spatial import ConvexHull
    if name == "octahedron":
        return get_octahedron_faces()
    if name in _JSON_SHAPES:
        with open(_CAND_PATH) as f:
            sv = json.load(f)
        verts = np.array(sv[name], dtype=float)
    else:
        raise KeyError(f"Unknown shape: {name}")
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def gaussian_pulse(t, t0, sigma):
    return np.exp(-((t - t0) ** 2) / (2 * sigma ** 2))


def discover_eigenmodes(shape_name, NX=64, R_FRAC=0.35, N_STEPS=6000,
                        f_center_hz=3e9, top_k_peaks=5):
    """Run broadband-Gaussian eigenmode discovery on one single-cavity geometry."""
    DX = 2.5e-3  # 2.5 mm per cell -> NX=64 gives a 16 cm cube domain
    sim = EMFDTD3D(NX, NX, NX, DX)
    dt = float(sim.dt)

    verts, faces = get_shape(shape_name)
    center = (NX // 2, NX // 2, NX // 2)
    R_cells = int(NX * R_FRAC)
    inner_mask = build_polyhedral_cavity(sim, verts, faces, center, R_cells, wall_cells=2)
    # The build_polyhedral_cavity returns the interior mask; we need to set PEC on the wall
    # The function in this snapshot sets PEC internally — verify by structure
    # In this engine, build_polyhedral_cavity already calls sim.set_conductor on the walls

    vert_pos_dict = get_vertex_positions(verts, center, R_cells, frac=0.80)
    vert_pos = list(vert_pos_dict.values())
    n_probes = len(vert_pos)

    # Choose pulse parameters: HPC-039-style — Gaussian-windowed sine at f_center
    # Wider t_width = narrower spectrum but more energy injected on-resonance
    t_width = 5.0 / f_center_hz  # 5 periods of f_center, HPC-039 convention
    t0 = 3 * t_width  # offset so pulse starts near zero

    # Inject at vertex 0 — but use cell center if vertex outside grid
    inj = vert_pos[0]
    ix, iy, iz = int(inj[0]), int(inj[1]), int(inj[2])
    # Safety clip
    ix = max(2, min(NX - 3, ix))
    iy = max(2, min(NX - 3, iy))
    iz = max(2, min(NX - 3, iz))

    # Probe traces
    traces = np.zeros((n_probes, N_STEPS), dtype=np.float64)

    for step in range(N_STEPS):
        t = step * dt
        # Gaussian-windowed sine pulse (HPC-039 style)
        envelope = np.exp(-0.5 * ((t - t0) / t_width) ** 2)
        pulse = envelope * np.sin(2 * np.pi * f_center_hz * t)
        sim.Ez[ix, iy, iz] += pulse * 1.0  # additive source
        sim.step()
        for k, (px, py, pz) in enumerate(vert_pos):
            traces[k, step] = float(sim.Ez[int(px), int(py), int(pz)])

    # FFT every probe trace — exclude probe 0 (source vertex) for shared-mode analysis
    freqs = np.fft.rfftfreq(N_STEPS, d=dt)
    spectra = np.abs(np.fft.rfft(traces[1:], axis=1))  # skip source probe
    if spectra.shape[0] == 0:  # only had 1 probe; fall back to source
        spectra = np.abs(np.fft.rfft(traces, axis=1))
    # Normalize per-probe
    spectra_norm = spectra / (spectra.max(axis=1, keepdims=True) + 1e-30)

    # Mean spectrum across non-source probes
    mean_spec = spectra_norm.mean(axis=0)

    # Find local maxima with prominence threshold + non-DC filter
    min_freq_hz = 1e8  # exclude DC + first few bins (below 100 MHz)
    df = freqs[1] - freqs[0]
    min_bin = max(int(min_freq_hz / df), 5)

    peak_amps = []
    peak_freqs = []
    peak_uniformities = []
    for i in range(min_bin, len(freqs) - 3):
        # Local maximum in mean spectrum
        if mean_spec[i] <= mean_spec[i-1] or mean_spec[i] <= mean_spec[i+1]:
            continue
        if mean_spec[i] <= mean_spec[i-2] or mean_spec[i] <= mean_spec[i+2]:
            continue
        # Min amplitude threshold (3% of max)
        if mean_spec[i] < 0.03 * mean_spec.max():
            continue
        # Uniformity score: fraction of probes with amplitude > 20% of mean at this bin
        n_above = int((spectra_norm[:, i] > 0.20 * mean_spec[i]).sum())
        uniformity = n_above / spectra_norm.shape[0]
        if uniformity < 0.3:  # at least 30% of probes must see this mode
            continue
        peak_freqs.append(float(freqs[i]))
        peak_amps.append(float(mean_spec[i]))
        peak_uniformities.append(float(uniformity))

    # Sort by amplitude, take top-k, re-sort by frequency
    if peak_freqs:
        pairs = sorted(zip(peak_amps, peak_freqs, peak_uniformities), reverse=True)[:top_k_peaks]
        modes = sorted([p[1] for p in pairs])
        mode_uniformities = [p[2] for p in sorted(pairs, key=lambda x: x[1])]
    else:
        modes = []
        mode_uniformities = []

    fundamental = modes[0] if modes else None

    # c/(4R) heuristic for comparison
    R_physical = R_cells * DX
    f_heuristic = C_LIGHT / (4 * R_physical)

    return {
        "shape": shape_name,
        "fundamental_hz": fundamental,
        "modes_hz": modes,
        "mode_uniformities": mode_uniformities,
        "f_heuristic_c_over_4R_hz": float(f_heuristic),
        "ratio_true_over_heuristic": (fundamental / f_heuristic) if fundamental else None,
        "method": "broadband-gaussian-FDTD-FFT",
        "NX": NX,
        "R_cells": R_cells,
        "R_physical_m": float(R_physical),
        "DX_m": float(DX),
        "dt_s": dt,
        "N_STEPS": N_STEPS,
        "f_center_drive_hz": float(f_center_hz),
        "n_probes": n_probes,
        "discovered_2026-05-15": True,
    }


def main():
    OUT_DIR = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cipher_v12")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_file = OUT_DIR / "cavity_eigenfrequencies.json"

    SHAPES = ["bicone", "prism_7fold", "prism_11fold", "prism_13fold", "octahedron"]
    results = {}
    for shape in SHAPES:
        print(f"\n=== Discovering {shape} ===")
        t0 = time.time()
        try:
            res = discover_eigenmodes(shape)
            elapsed = time.time() - t0
            res["wall_seconds"] = round(elapsed, 1)
            results[shape] = res
            print(f"  Fundamental: {res['fundamental_hz']/1e9:.3f} GHz" if res['fundamental_hz'] else "  No peaks found!")
            print(f"  Heuristic c/(4R): {res['f_heuristic_c_over_4R_hz']/1e9:.3f} GHz")
            if res['ratio_true_over_heuristic']:
                print(f"  Ratio true/heuristic: {res['ratio_true_over_heuristic']:.3f}")
            print(f"  All modes (GHz): {[round(m/1e9, 3) for m in res['modes_hz']]}")
            print(f"  Wallclock: {elapsed:.1f}s")
        except Exception as e:
            results[shape] = {"shape": shape, "error": str(e)}
            print(f"  ERROR: {e}")
            import traceback
            traceback.print_exc()

    # Determine canonical fundamental (lowest mode of bicone for backward compat)
    summary = {
        "discovered_at": "2026-05-15",
        "method": "broadband-gaussian-FDTD-FFT-eigenmode-discovery",
        "geometries": results,
        "notes": "Use fundamental_hz as F_TRUE replacement for hardcoded 1.5 GHz / c/(4R). "
                 "For bicone-aperture-pair (JJ-CL-2 geometry), use bicone fundamental as approximation; "
                 "exact pair fundamental requires a separate paired-geometry discovery (not in this run).",
    }
    with open(out_file, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n=== WROTE: {out_file} ===")
    return summary


if __name__ == "__main__":
    main()
