#!/usr/bin/env python3
"""
HPC-019: 4D Resonant Cavity Compute
====================================
Date: 2026-03-23
Test description: HPC-019_test_description.txt (pre-registered)

Tests whether a truncated-octahedron cavity driven by dual 24-cell
source arrays (Form A + Form B, 45-deg stagger) produces coherent
harmonics in the cavity.

Uses PhononicFDTD3D engine (real acoustic physics, not graph abstraction).

Usage:
    python3 HPC-019_4d_cavity_compute.py                      # Quick (128^3)
    python3 HPC-019_4d_cavity_compute.py --grid 200 --steps 20000  # Production
    python3 HPC-019_4d_cavity_compute.py --config C03          # Single config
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
from lattice_sim.engine import CWSource, PulsedSource, PulsedHarmonicSource

RESULTS_DIR = _script_dir / "results_hpc019"
RESULTS_DIR.mkdir(exist_ok=True)

SQRT2 = math.sqrt(2)
SQRT3 = math.sqrt(3)


class TimeOffsetSource:
    """Wraps any waveform callable with a time offset (phase shift).

    Used for alternating A/B drive: B sources start half a super-period later.
    The engine calls waveform(t); this shifts t before delegating.
    """

    def __init__(self, source, t_offset: float):
        self.source = source
        self.t_offset = t_offset

    def __call__(self, t: float) -> float:
        shifted = t - self.t_offset
        if shifted < 0:
            return 0.0
        return self.source(shifted)


# ══════════════════════════════════════════════════════════════════════════════
# 24-CELL VERTICES (4D → 3D PROJECTION)
# ══════════════════════════════════════════════════════════════════════════════

def get_form_a_3d():
    """24-cell Form A projected to 3D via drop-w.
    Returns (positions, shell_labels) excluding origin."""
    positions = []
    shells = []

    # Shell 1: r=sqrt(3)/2 ≈ 0.866 (from half-integer vertices)
    for s0 in [0.5, -0.5]:
        for s1 in [0.5, -0.5]:
            for s2 in [0.5, -0.5]:
                positions.append([s0, s1, s2])
                shells.append("A1")

    # Shell 2: r=1.0 (from axis-aligned vertices)
    for axis in range(3):
        for sign in [1.0, -1.0]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign
            positions.append(v)
            shells.append("A2")

    return np.array(positions), shells


def get_form_b_3d():
    """24-cell Form B projected to 3D via drop-w.
    Returns (positions, shell_labels)."""
    positions = []
    shells = []

    # Shell 1: r=1/sqrt(2) ≈ 0.707 (from face-diagonal vertices)
    r = 1.0 / SQRT2
    for axis in range(3):
        for sign in [1.0, -1.0]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * r
            positions.append(v)
            shells.append("B1")

    # Shell 2: r=1.0 (from edge-diagonal vertices)
    r = 1.0 / SQRT2
    for i in range(3):
        for j in range(i + 1, 3):
            for si in [1.0, -1.0]:
                for sj in [1.0, -1.0]:
                    v = [0.0, 0.0, 0.0]
                    v[i] = si * r
                    v[j] = sj * r
                    positions.append(v)
                    shells.append("B2")

    return np.array(positions), shells


# ══════════════════════════════════════════════════════════════════════════════
# TRUNCATED OCTAHEDRON CONTAINER
# ══════════════════════════════════════════════════════════════════════════════

def make_truncated_octahedron_mask(N, cavity_radius_frac=0.4):
    """Create a 3D boolean mask for a truncated octahedron cavity.

    The truncated octahedron is defined by the intersection of a cube
    and an octahedron: |x|+|y|+|z| <= sqrt(2) * R AND max(|x|,|y|,|z|) <= R.

    Scaled so it fits within the grid with PML clearance.
    """
    center = N // 2
    R = cavity_radius_frac * N

    mask = np.zeros((N, N, N), dtype=bool)
    for i in range(N):
        for j in range(N):
            for k in range(N):
                x = (i - center) / R
                y = (j - center) / R
                z = (k - center) / R
                # Truncated octahedron: intersection of cube and octahedron
                in_cube = max(abs(x), abs(y), abs(z)) <= 1.0
                in_octa = abs(x) + abs(y) + abs(z) <= SQRT2
                if in_cube and in_octa:
                    mask[i, j, k] = True

    return mask


def build_cavity_materials(N, dx, cavity_radius_frac=0.4):
    """Build rho and K arrays for truncated octahedron cavity.

    Inside: rho=1.0, K=1.0 (resonant medium, c=1.0)
    Outside: rho=10.0, K=100.0 (rigid walls, c=sqrt(10)≈3.16)
    """
    mask = make_truncated_octahedron_mask(N, cavity_radius_frac)

    rho = np.full((N, N, N), 10.0, dtype=np.float64)
    K = np.full((N, N, N), 100.0, dtype=np.float64)

    rho[mask] = 1.0
    K[mask] = 1.0

    n_cavity = mask.sum()
    n_total = N ** 3
    print(f"  Truncated octahedron cavity: {n_cavity:,} cells "
          f"({100*n_cavity/n_total:.1f}% of grid)")

    return rho, K, mask


# ══════════════════════════════════════════════════════════════════════════════
# DETECTOR PLACEMENT
# ══════════════════════════════════════════════════════════════════════════════

def get_detector_positions():
    """Detector positions inside the cavity (normalized coordinates).
    Will be scaled to grid coordinates by the engine setup."""
    detectors = []

    # Center
    detectors.append(([0.0, 0.0, 0.0], "center"))

    # 8 body-diagonal midpoints (between Form A shells)
    for sx in [1, -1]:
        for sy in [1, -1]:
            for sz in [1, -1]:
                detectors.append(([sx * 0.35, sy * 0.35, sz * 0.35],
                                 f"diag_{'+' if sx>0 else '-'}{'+' if sy>0 else '-'}{'+' if sz>0 else '-'}"))

    # 6 face-center detectors
    for axis in range(3):
        for sign in [1, -1]:
            v = [0.0, 0.0, 0.0]
            v[axis] = sign * 0.7
            label = f"face_{'xyz'[axis]}{'+' if sign>0 else '-'}"
            detectors.append((v, label))

    return detectors


# ══════════════════════════════════════════════════════════════════════════════
# CONFIGURATION DEFINITIONS
# ══════════════════════════════════════════════════════════════════════════════

def get_configs():
    """Define all 9 test configurations."""
    configs = {}

    # C01: Structural numbers, CW
    configs["C01"] = {
        "form_a_freqs": {"A1": [8], "A2": [12]},
        "form_b_freqs": {"B1": [6], "B2": [24]},
        "drive": "cw",
        "desc": "Structural numbers {8,12} vs {6,24}, CW drive",
    }

    # C02: Structural numbers, Pulsed
    configs["C02"] = {
        "form_a_freqs": {"A1": [8], "A2": [12]},
        "form_b_freqs": {"B1": [6], "B2": [24]},
        "drive": "pulsed",
        "desc": "Structural numbers {8,12} vs {6,24}, Pulsed drive",
    }

    # C03: {2}-family vs {3}-family, CW
    configs["C03"] = {
        "form_a_freqs": {"A1": [2, 4], "A2": [8]},
        "form_b_freqs": {"B1": [3, 6], "B2": [12]},
        "drive": "cw",
        "desc": "{2,4,8} vs {3,6,12}, CW drive",
    }

    # C04: {2}-family vs {3}-family, Pulsed
    configs["C04"] = {
        "form_a_freqs": {"A1": [2, 4], "A2": [8]},
        "form_b_freqs": {"B1": [3, 6], "B2": [12]},
        "drive": "pulsed",
        "desc": "{2,4,8} vs {3,6,12}, Pulsed drive",
    }

    # C05: Full 24-cell, CW
    configs["C05"] = {
        "form_a_freqs": {"A1": [8], "A2": [12]},
        "form_b_freqs": {"B1": [6], "B2": [24]},
        "drive": "cw",
        "all_sources": True,
        "desc": "Full 24-cell (all 33 sources), CW",
    }

    # C06: Full 24-cell, Pulsed
    configs["C06"] = {
        "form_a_freqs": {"A1": [8], "A2": [12]},
        "form_b_freqs": {"B1": [6], "B2": [24]},
        "drive": "pulsed",
        "all_sources": True,
        "desc": "Full 24-cell (all 33 sources), Pulsed",
    }

    # C07: Form A only (control)
    configs["C07"] = {
        "form_a_freqs": {"A1": [2, 4], "A2": [8]},
        "form_b_freqs": None,
        "drive": "cw",
        "desc": "CONTROL: Form A only {2,4,8}, CW",
    }

    # C08: Form B only (control)
    configs["C08"] = {
        "form_a_freqs": None,
        "form_b_freqs": {"B1": [3, 6], "B2": [12]},
        "drive": "cw",
        "desc": "CONTROL: Form B only {3,6,12}, CW",
    }

    # C09: Alternating drive
    configs["C09"] = {
        "form_a_freqs": {"A1": [2, 4], "A2": [8]},
        "form_b_freqs": {"B1": [3, 6], "B2": [12]},
        "drive": "alternating",
        "desc": "{2,4,8} vs {3,6,12}, Alternating A-then-B drive",
    }

    return configs


# ══════════════════════════════════════════════════════════════════════════════
# ENGINE SETUP AND RUN
# ══════════════════════════════════════════════════════════════════════════════

def run_config(config_name, config, N=128, n_steps=10000):
    """Run a single configuration."""
    print(f"\n{'='*60}")
    print(f"  CONFIG {config_name}: {config['desc']}")
    print(f"  Grid: {N}^3, Steps: {n_steps}")
    print(f"{'='*60}")

    dx = 1.0 / N
    cavity_frac = 0.35  # Truncated octahedron fills ~35% of grid radius

    # Build cavity
    rho, K, mask = build_cavity_materials(N, dx, cavity_frac)

    # Create engine
    engine = PhononicFDTD3D(
        nx=N, ny=N, nz=N, dx=dx,
        rho=rho, bulk_mod=K,
        pml_width=12,
    )

    center = N // 2
    R = cavity_frac * N  # Cavity radius in grid cells

    # Fundamental frequency of cavity
    c_sound = 1.0  # Speed in cavity medium
    L_cavity = 2 * R * dx
    f0 = c_sound / (2 * L_cavity)

    print(f"  Cavity radius: {R:.0f} cells, L={L_cavity:.4f}, f0={f0:.2f}")

    # ── Place sources ──
    def pos_to_grid(pos_norm):
        """Convert normalized position [-1,1] to grid index."""
        return [int(center + p * R * 0.85) for p in pos_norm]  # 85% of R for clearance

    n_sources = 0

    # Form A sources
    if config.get("form_a_freqs") is not None:
        form_a_pos, form_a_shells = get_form_a_3d()
        for pos, shell in zip(form_a_pos, form_a_shells):
            freqs = config["form_a_freqs"].get(shell, [])
            gpos = pos_to_grid(pos)
            for freq_mult in freqs:
                freq = freq_mult * f0
                if config["drive"] == "pulsed":
                    wf = PulsedSource(freq=freq, t_ratio=0.3)
                elif config["drive"] == "alternating":
                    # A sources: active first half of cycle
                    wf = PulsedSource(freq=freq, t_ratio=0.3)
                else:
                    wf = CWSource(freq=freq)

                engine.add_source(gpos[0], gpos[1], gpos[2],
                                 waveform=wf, amplitude=0.5)
                n_sources += 1

    # Form B sources
    if config.get("form_b_freqs") is not None:
        form_b_pos, form_b_shells = get_form_b_3d()
        for pos, shell in zip(form_b_pos, form_b_shells):
            freqs = config["form_b_freqs"].get(shell, [])
            gpos = pos_to_grid(pos)
            for freq_mult in freqs:
                freq = freq_mult * f0
                if config["drive"] == "pulsed":
                    wf = PulsedSource(freq=freq, t_ratio=0.3)
                elif config["drive"] == "alternating":
                    # B sources: active second half (phase-shifted)
                    # Offset by half the super-period so B fires after A rests
                    base_wf = PulsedSource(freq=freq, t_ratio=0.3)
                    t_offset = 0.5 * (1.0 / f0)  # Half of one fundamental period
                    wf = TimeOffsetSource(base_wf, t_offset)
                else:
                    wf = CWSource(freq=freq)

                engine.add_source(gpos[0], gpos[1], gpos[2],
                                 waveform=wf, amplitude=0.5)
                n_sources += 1

    print(f"  Sources placed: {n_sources}")

    # ── Place detectors ──
    det_positions = get_detector_positions()
    for pos_norm, label in det_positions:
        gpos = pos_to_grid(pos_norm)
        # Ensure inside grid
        gpos = [max(1, min(g, N - 2)) for g in gpos]
        engine.add_detector(gpos[0], gpos[1], gpos[2], label=label)

    print(f"  Detectors placed: {len(det_positions)}")

    # ── Run simulation ──
    t_start = time_mod.monotonic()

    for step in range(n_steps):
        engine.step()

        if step > 0 and step % (n_steps // 10) == 0:
            pct = 100 * step / n_steps
            elapsed = time_mod.monotonic() - t_start
            p_max = float(np.max(np.abs(engine.p)))
            print(f"    {pct:.0f}% (step {step}, p_max={p_max:.4e}, {elapsed:.1f}s)")

    elapsed = time_mod.monotonic() - t_start
    print(f"  Complete: {elapsed:.1f}s ({elapsed/60:.1f} min)")

    # ── Collect results ──
    result = collect_results(engine, config_name, config, f0, elapsed)

    return result


def collect_results(engine, config_name, config, f0, elapsed):
    """Collect and analyze detector data."""

    result = {
        "config": config_name,
        "description": config["desc"],
        "drive": config["drive"],
        "elapsed_seconds": round(elapsed, 2),
        "f0": f0,
        "detectors": {},
    }

    all_coherences = []
    all_peak_freqs = []

    for det in engine.detectors:
        ts = np.array(det.history)
        if len(ts) < 10:
            continue

        # FFT analysis
        dt = engine.dt
        n_samples = len(ts)
        freqs = np.fft.rfftfreq(n_samples, d=dt)
        spectrum = np.abs(np.fft.rfft(ts))

        # Normalize spectrum
        spec_max = spectrum.max()
        if spec_max > 0:
            spec_norm = spectrum / spec_max
        else:
            spec_norm = spectrum

        # Find peaks (above 10% of max and local maxima)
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

        # Coherence: autocorrelation of time series
        if np.std(ts) > 1e-20:
            autocorr = float(np.corrcoef(ts[:-1], ts[1:])[0, 1])
        else:
            autocorr = 0.0

        all_coherences.append(autocorr)

        # Check for {5}-family frequencies
        five_family_peaks = [p for p in peaks
                           if abs(round(p["freq_ratio"]) - p["freq_ratio"]) < 0.15
                           and int(round(p["freq_ratio"])) % 5 == 0
                           and p["freq_ratio"] > 0.5]

        det_result = {
            "label": det.label,
            "n_spectral_peaks": len(peaks),
            "coherence": autocorr,
            "peak_frequencies": peaks[:20],  # Top 20
            "five_family_peaks": five_family_peaks,
            "rms_pressure": float(np.sqrt(np.mean(ts**2))),
            "max_pressure": float(np.max(np.abs(ts))),
        }

        result["detectors"][det.label] = det_result
        all_peak_freqs.extend([p["freq_ratio"] for p in peaks])

    # Summary metrics
    result["summary"] = {
        "mean_coherence": float(np.mean(all_coherences)) if all_coherences else 0,
        "max_coherence": float(np.max(all_coherences)) if all_coherences else 0,
        "total_spectral_peaks": len(all_peak_freqs),
        "unique_freq_ratios": len(set(round(f, 1) for f in all_peak_freqs)),
        "has_five_family": any(
            len(d.get("five_family_peaks", [])) > 0
            for d in result["detectors"].values()
        ),
    }

    return result


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="HPC-019: 4D Resonant Cavity Compute")
    parser.add_argument("--grid", type=int, default=128, help="Grid size N (N^3)")
    parser.add_argument("--steps", type=int, default=10000, help="Simulation steps")
    parser.add_argument("--config", type=str, default=None,
                       help="Run single config (C01-C09)")
    args = parser.parse_args()

    configs = get_configs()

    if args.config:
        # Single config
        if args.config not in configs:
            print(f"Unknown config: {args.config}. Available: {list(configs.keys())}")
            sys.exit(1)
        result = run_config(args.config, configs[args.config],
                           N=args.grid, n_steps=args.steps)
        outfile = RESULTS_DIR / f"hpc019_{args.config}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(outfile, "w") as f:
            json.dump(result, f, indent=2)
        print(f"\nResult saved: {outfile}")
    else:
        # Full sweep
        all_results = []
        t_total = time_mod.monotonic()

        for cname in sorted(configs.keys()):
            try:
                result = run_config(cname, configs[cname],
                                   N=args.grid, n_steps=args.steps)
                all_results.append(result)
            except Exception as e:
                print(f"  FAILED: {e}")
                all_results.append({"config": cname, "error": str(e)})

        total_elapsed = time_mod.monotonic() - t_total

        # Save all results
        outfile = RESULTS_DIR / f"hpc019_sweep_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(outfile, "w") as f:
            json.dump(all_results, f, indent=2)

        # Print summary
        print(f"\n{'='*70}")
        print(f"HPC-019 SWEEP COMPLETE — {total_elapsed/60:.1f} minutes")
        print(f"{'='*70}")
        print(f"{'Config':>6} {'Coherence':>10} {'Peaks':>6} {'5-Family':>8} {'Time(s)':>8}")
        print("-" * 50)
        for r in all_results:
            if "error" in r:
                print(f"{r['config']:>6}  ERROR: {r['error'][:40]}")
            else:
                s = r["summary"]
                print(f"{r['config']:>6} {s['mean_coherence']:>10.4f} "
                      f"{s['total_spectral_peaks']:>6} "
                      f"{'YES' if s['has_five_family'] else 'no':>8} "
                      f"{r['elapsed_seconds']:>8.1f}")

        # Check predictions
        print(f"\n── PRE-REGISTERED PREDICTIONS ──")

        # P1: Mixing products
        dual_peaks = [r["summary"]["total_spectral_peaks"]
                     for r in all_results
                     if "error" not in r and r["config"] not in ("C07", "C08")]
        control_peaks = [r["summary"]["total_spectral_peaks"]
                        for r in all_results
                        if "error" not in r and r["config"] in ("C07", "C08")]
        if dual_peaks and control_peaks:
            print(f"  P1 (mixing): Dual avg={np.mean(dual_peaks):.1f} peaks "
                  f"vs Control avg={np.mean(control_peaks):.1f}")

        # P2: {5}-family
        has_five = [r for r in all_results
                   if "error" not in r and r["summary"].get("has_five_family")]
        print(f"  P2 ({{5}}-family): {len(has_five)} configs show {{5}}-family peaks")

        # P3: Coherence dual > single
        dual_coh = [r["summary"]["mean_coherence"]
                   for r in all_results
                   if "error" not in r and r["config"] not in ("C07", "C08")]
        ctrl_coh = [r["summary"]["mean_coherence"]
                   for r in all_results
                   if "error" not in r and r["config"] in ("C07", "C08")]
        if dual_coh and ctrl_coh:
            print(f"  P3 (coherence): Dual avg={np.mean(dual_coh):.4f} "
                  f"vs Control avg={np.mean(ctrl_coh):.4f} "
                  f"(ratio={np.mean(dual_coh)/np.mean(ctrl_coh):.2f}x)")

        print(f"\nResults saved: {outfile}")
