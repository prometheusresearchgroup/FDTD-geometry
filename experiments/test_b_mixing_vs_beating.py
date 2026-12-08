"""TEST B — Real mixing vs modal beating in the octahedron.

Tests whether the "13 spectral peaks from 3:2 input" claim represents true
intermodulation or modal beating (interference).

Method:
  Run #1: both sources on (f1, f2 with 3:2 ratio)
  Run #2: source 1 only
  Run #3: source 2 only
  Run #4: superposition test — sum of #2 and #3 spectra
  True mixing component = spectrum(#1) - spectrum(#4)
  Pure linear superposition would give zero residual.

Output: results_test_b/test_b_results.json
- FFT spectra (power) for each run
- peaks above noise floor for each
- residual mixing power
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
    build_polyhedral_cavity, get_vertex_positions,
    injection_gaussian, injection_pulsed_ft,
)


N = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / N * 2
R_CELLS = int(CAVITY_RADIUS_M / DX)
F_FUNDAMENTAL = C_LIGHT / (4 * CAVITY_RADIUS_M)
F1 = F_FUNDAMENTAL          # source A
F2 = F_FUNDAMENTAL * 1.5    # source B (3:2 ratio)
STEPS = 2000
SAMPLE_EVERY = 2

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_test_b")
os.makedirs(OUT_DIR, exist_ok=True)


def run_octa(label, source_fn_a, source_fn_b, freq_a, freq_b):
    """source_fn_a/_b can be None to disable that source."""
    print(f"\n=== Run: {label} (A={source_fn_a is not None}, B={source_fn_b is not None}) ===")
    sim = EMFDTD3D(N, N, N, DX)
    center = (N // 2, N // 2, N // 2)
    verts, faces = get_octahedron_faces()
    interior, walls, n_int = build_polyhedral_cavity(sim, verts, faces, center, R_CELLS)
    vtx_pos = get_vertex_positions(verts, center, R_CELLS)

    readout_series = []  # average of all vertex magnitudes per sample
    t0 = time.monotonic()

    for step in range(STEPS):
        t = step * sim.dt

        if source_fn_a is not None:
            sa = source_fn_a(t, freq_a)
            for k in range(3):
                angle = 2 * math.pi * k / 3
                sx = int(center[0] + R_CELLS * 0.4 * math.cos(angle))
                sy = int(center[1] + R_CELLS * 0.4 * math.sin(angle))
                sz = center[2] + 1
                sx = max(1, min(N-2, sx)); sy = max(1, min(N-2, sy))
                sim.Ez[sx, sy, sz] += sa

        if source_fn_b is not None:
            sb = source_fn_b(t, freq_b)
            for k in range(3):
                angle = 2 * math.pi * k / 3 + math.pi / 3
                sx = int(center[0] + R_CELLS * 0.4 * math.cos(angle))
                sy = int(center[1] + R_CELLS * 0.4 * math.sin(angle))
                sz = center[2] - 1
                sx = max(1, min(N-2, sx)); sy = max(1, min(N-2, sy))
                sim.Ez[sx, sy, sz] += sb

        sim.step()

        if step % SAMPLE_EVERY == 0:
            avg = 0.0
            for name, (vx, vy, vz) in vtx_pos.items():
                vx = max(0, min(N-1, vx)); vy = max(0, min(N-1, vy)); vz = max(0, min(N-1, vz))
                avg += sim.field_magnitude_at(vx, vy, vz)
            readout_series.append(avg / len(vtx_pos))

    elapsed = time.monotonic() - t0
    print(f"  Wall time: {elapsed:.1f}s, samples: {len(readout_series)}")

    sample_dt = sim.dt * SAMPLE_EVERY
    fs = 1.0 / sample_dt
    sig = np.array(readout_series, dtype=np.float64)
    sig = sig - np.mean(sig)
    sig = sig * np.hanning(len(sig))
    spec = np.abs(np.fft.rfft(sig)) ** 2
    freqs = np.fft.rfftfreq(len(sig), d=sample_dt)

    return {
        "label": label,
        "freq_a_hz": freq_a if source_fn_a else None,
        "freq_b_hz": freq_b if source_fn_b else None,
        "freqs_hz": freqs.tolist(),
        "power_spectrum": spec.tolist(),
        "sample_rate_hz": fs,
        "wall_time_s": elapsed,
    }


def count_peaks(freqs, spec, noise_floor_db=-40, min_sep_hz=2e8):
    """Count distinct peaks above noise_floor_db (relative to max), separated by min_sep_hz."""
    spec = np.asarray(spec)
    freqs = np.asarray(freqs)
    if spec.max() <= 0:
        return 0, []
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    above = db > noise_floor_db
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & above[1:-1]
    candidates = np.where(is_peak)[0] + 1
    candidates = sorted(candidates, key=lambda i: -spec[i])

    accepted = []
    for c in candidates:
        if all(abs(freqs[c] - freqs[a]) > min_sep_hz for a in accepted):
            accepted.append(c)
    accepted_freqs = sorted([float(freqs[i]) for i in accepted])
    return len(accepted), accepted_freqs


def main():
    print(f"TEST B — Mixing vs beating in octahedron, {N}^3 grid")
    print(f"  f1 = {F1/1e9:.3f} GHz, f2 = {F2/1e9:.3f} GHz (3:2 ratio)")

    runs = {}
    for inj_label, inj_fn in [("gaussian", injection_gaussian), ("pulsed_ft", injection_pulsed_ft)]:
        runs[inj_label] = {
            "both": run_octa(f"{inj_label}_both", inj_fn, inj_fn, F1, F2),
            "a_only": run_octa(f"{inj_label}_a_only", inj_fn, None, F1, F2),
            "b_only": run_octa(f"{inj_label}_b_only", None, inj_fn, F1, F2),
        }

    summary = {}
    for inj_label, group in runs.items():
        spec_both = np.array(group["both"]["power_spectrum"])
        spec_a = np.array(group["a_only"]["power_spectrum"])
        spec_b = np.array(group["b_only"]["power_spectrum"])
        freqs = np.array(group["both"]["freqs_hz"])

        spec_super = spec_a + spec_b
        spec_residual = np.maximum(spec_both - spec_super, 0)

        n_peaks_both, peaks_both = count_peaks(freqs, spec_both)
        n_peaks_super, peaks_super = count_peaks(freqs, spec_super)
        n_peaks_residual, peaks_residual = count_peaks(freqs, spec_residual)

        residual_power_frac = float(spec_residual.sum() / max(spec_both.sum(), 1e-30))

        summary[inj_label] = {
            "n_peaks_both_sources": n_peaks_both,
            "n_peaks_linear_superposition": n_peaks_super,
            "n_peaks_residual_after_subtract": n_peaks_residual,
            "residual_power_fraction": residual_power_frac,
            "peaks_both_hz": peaks_both,
            "peaks_super_hz": peaks_super,
            "peaks_residual_hz": peaks_residual,
        }
        print(f"\n[{inj_label}] both={n_peaks_both} peaks, super={n_peaks_super} peaks, "
              f"residual={n_peaks_residual} peaks, residual_power={residual_power_frac*100:.2f}%")

    out_path = os.path.join(OUT_DIR, "test_b_results.json")
    with open(out_path, 'w') as f:
        json.dump({
            "test": "B", "date": "2026-05-09",
            "config": {"N": N, "F1_hz": F1, "F2_hz": F2, "steps": STEPS},
            "summary": summary,
            "runs": runs,
        }, f, indent=2)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    main()
