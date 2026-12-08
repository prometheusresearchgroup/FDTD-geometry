#!/usr/bin/env python3
"""
HPC-033B: HYPOTHETICAL FREQUENCIES — LATTICE RESONANCE AT NON-ELEMENT POSITIONS
================================================================================
Date: 2026-04-04
Status: CONTROL GROUP for HPC-033

50 Compton frequencies that fall between known elements on the cipher curve.
Same FDTD engine, same lattice templates, same metrics as HPC-033.
The known 118 elements are the signal. These hypotheticals are the gaps.

If the coherence curve is smooth between elements → the periodic table
plays specific notes on a continuous instrument.
If there are sharp transitions → specific atomic numbers are special.
================================================================================
"""

import argparse
import json
import math
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

# ==============================================================================
# Import the ENTIRE HPC-033 engine by reading and exec'ing it
# We strip the if __name__ block to prevent it from running
# ==============================================================================
SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc033b"
RESULTS_DIR.mkdir(exist_ok=True)
(RESULTS_DIR / "per_element").mkdir(exist_ok=True)

# Read HPC-033 source, replacing __file__ references
hpc033_path = SCRIPT_DIR / "HPC-033_lattice_resonance.py"
with open(hpc033_path) as f:
    hpc033_source = f.read()

# Split at if __name__ to get just the definitions
hpc033_defs = hpc033_source.split("if __name__")[0]

# Fix __file__ references
hpc033_defs = hpc033_defs.replace("Path(__file__).parent", f"Path('{SCRIPT_DIR}')")
hpc033_defs = hpc033_defs.replace("__file__", f"'{hpc033_path}'")

# Execute to get all functions and classes
hpc033_ns = {"__name__": "hpc033_imported", "__builtins__": __builtins__}
exec(compile(hpc033_defs, str(hpc033_path), "exec"), hpc033_ns)

# Extract what we need
EMFDTD3D = hpc033_ns["EMFDTD3D"]
run_element = hpc033_ns["run_element"]
build_bcc_lattice = hpc033_ns["build_bcc_lattice"]
build_fcc_lattice = hpc033_ns["build_fcc_lattice"]
build_hcp_lattice = hpc033_ns["build_hcp_lattice"]
build_diamond_lattice = hpc033_ns["build_diamond_lattice"]
build_a7_lattice = hpc033_ns["build_a7_lattice"]
compute_fft_spectrum = hpc033_ns["compute_fft_spectrum"]
find_peaks = hpc033_ns["find_peaks"]
compute_q_factor = hpc033_ns["compute_q_factor"]
compute_phase_coherence = hpc033_ns["compute_phase_coherence"]
C_LIGHT = hpc033_ns.get("C_LIGHT", 3.0e8)

LATTICE_BUILDERS = hpc033_ns.get("LATTICE_BUILDERS", {
    "BCC": build_bcc_lattice,
    "FCC": build_fcc_lattice,
    "HCP": build_hcp_lattice,
    "Diamond": build_diamond_lattice,
    "A7": build_a7_lattice,
})
atomic_radius_angstrom = hpc033_ns["atomic_radius_angstrom"]
lattice_constant_from_radius = hpc033_ns["lattice_constant_from_radius"]

def run_lattice_resonance(archetype, a_lattice, f_fundamental, N, steps):
    """Run lattice resonance for a hypothetical element at given lattice constant."""
    builder = LATTICE_BUILDERS.get(archetype)
    if builder is None:
        return None

    n_cells_approx = 3
    patch_physical_size = n_cells_approx * a_lattice * 2
    dx = patch_physical_size / N

    sim = EMFDTD3D(N, dx)

    # CRITICAL FIX: Scale steps to ensure enough oscillation cycles.
    # We need at least 20 full cycles at f_fundamental for resonance.
    # Physical time needed: 20 / f_fundamental
    # Steps needed: physical_time / dt
    min_cycles = 20
    physical_time_needed = min_cycles / f_fundamental
    min_steps = int(physical_time_needed / sim.dt) + 1
    actual_steps = max(steps, min_steps)
    # Cap at reasonable maximum to avoid infinite runs
    actual_steps = min(actual_steps, 50000)
    steps = actual_steps

    wall_mask, cell_centers = builder(N)

    if not cell_centers:
        return None

    # Count void and wall cells
    n_wall = int(wall_mask.sum())
    n_void = N**3 - n_wall

    # Apply PEC walls
    sim.sigma[wall_mask > 0.5] = 1.0e7

    # Source at center
    center = N // 2
    omega = 2 * np.pi * f_fundamental
    t_width = 5.0 / f_fundamental

    # Record at cell centers
    n_det = len(cell_centers)
    series = {k: [] for k in range(n_det)}

    for step in range(steps):
        t = step * sim.dt

        # Gaussian-enveloped source
        envelope = np.exp(-0.5 * ((t - 3*t_width) / t_width)**2)
        src_val = envelope * np.sin(omega * t) * 1.0

        # 3 sources at 120 degrees
        for angle_deg in [0, 120, 240]:
            angle = np.radians(angle_deg)
            sx = int(center + 3 * np.cos(angle))
            sy = int(center + 3 * np.sin(angle))
            sz = center
            if 0 < sx < N-1 and 0 < sy < N-1:
                sim.Ez[sx, sy, sz] += src_val * sim.dt

        sim.step()

        # Record at detectors every 4th step
        if step % 4 == 0:
            for k, (cx, cy, cz) in enumerate(cell_centers):
                series[k].append(float(sim.Ez[cx, cy, cz]))

    # Compute fingerprint
    dt_sample = sim.dt * 4
    all_spectra = []
    all_peaks = []
    q_factors = []

    for k in range(n_det):
        s = np.array(series[k])
        if len(s) < 10:
            continue
        freqs, amps = compute_fft_spectrum(s, dt_sample)
        peaks = find_peaks(freqs, amps)
        all_spectra.append((freqs, amps))
        all_peaks.extend(peaks)
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            if q > 0:
                q_factors.append(q)

    # Phase coherence
    series_arrays = [np.array(series[k]) for k in range(n_det) if len(series[k]) > 10]
    coherence = compute_phase_coherence(series_arrays) if series_arrays else 0

    # Mode count (unique peak frequencies)
    if all_peaks:
        peak_freqs = np.array([p[0] for p in all_peaks])
        peak_amps = np.array([p[1] for p in all_peaks])
        unique_peaks = []
        for pf in peak_freqs:
            if not any(abs(pf - uf) < f_fundamental * 0.05 for uf in unique_peaks):
                unique_peaks.append(pf)
        mode_count = len(unique_peaks)
    else:
        mode_count = 0
        peak_freqs = np.array([])
        peak_amps = np.array([])

    # Spectral density
    spectral_density = float(np.mean([np.mean(a**2) for _, a in all_spectra])) if all_spectra else 0

    # Spectral width
    if len(peak_freqs) > 1:
        spectral_width = float(np.max(peak_freqs) - np.min(peak_freqs))
    else:
        spectral_width = 0

    return {
        "n_void_cells": n_void,
        "n_wall_cells": n_wall,
        "n_cell_centers": n_det,
        "mode_count": mode_count,
        "Q_max": float(max(q_factors)) if q_factors else 0,
        "Q_mean": float(np.mean(q_factors)) if q_factors else 0,
        "phase_coherence": coherence,
        "spectral_density": spectral_density,
        "spectral_width": spectral_width,
        "f_fundamental": f_fundamental,
        "a_lattice": a_lattice,
    }


# ==============================================================================
# GENERATE 50 HYPOTHETICAL FREQUENCIES
# ==============================================================================
def generate_hypotheticals():
    """
    50 hypothetical mass values between, below, and above known elements.
    Each gets an archetype from the nearest known element's cipher prediction.
    """
    # Load cipher v9 for archetype assignments
    cipher_path = SCRIPT_DIR / "CIPHER_V9_SWEEP_2026-04-04.json"
    if not cipher_path.exists():
        cipher_path = Path("/root/CIPHER_V9_SWEEP_2026-04-04.json")
    if not cipher_path.exists():
        cipher_path = SCRIPT_DIR.parent.parent / "time_ledger_theory" / "alchemical_geometry" / "results" / "unaudited" / "CIPHER_V9_SWEEP_2026-04-04.json"

    z_to_arch = {}
    z_to_mass = {}
    if cipher_path.exists():
        with open(cipher_path) as f:
            for e in json.load(f):
                z_to_arch[e["Z"]] = e["final_arch"]
                z_to_mass[e["Z"]] = e.get("mass_amu", e["Z"] * 2.5)
    else:
        print("WARNING: Cipher v9 not found. Using default archetypes.")
        # Minimal defaults
        for z in range(1, 119):
            z_to_arch[z] = "BCC"
            z_to_mass[z] = z * 2.5

    def nearest_arch(z_equiv):
        """Get archetype of nearest integer Z."""
        z_low = max(1, min(118, int(z_equiv)))
        z_high = min(118, z_low + 1)
        # Prefer the closer one
        if abs(z_equiv - z_low) <= abs(z_equiv - z_high):
            return z_to_arch.get(z_low, "BCC")
        return z_to_arch.get(z_high, "BCC")

    def interp_mass(z_equiv):
        """Interpolate mass from nearest elements."""
        z_low = max(1, min(118, int(z_equiv)))
        z_high = min(118, z_low + 1)
        frac = z_equiv - z_low
        m_low = z_to_mass.get(z_low, z_low * 2.5)
        m_high = z_to_mass.get(z_high, z_high * 2.5)
        return m_low + frac * (m_high - m_low)

    hypos = []

    # GROUP 1: 20 midpoints between consecutive d-block elements
    d_pairs = [
        (21,22), (22,23), (23,24), (24,25), (25,26),
        (26,27), (27,28), (28,29), (29,30), (30,31),
        (39,40), (40,41), (41,42), (42,43), (43,44),
        (72,73), (73,74), (74,75), (75,76), (76,77),
    ]
    for z1, z2 in d_pairs:
        z_mid = (z1 + z2) / 2.0
        hypos.append({
            "id": f"MID_{z1}_{z2}",
            "Z_equiv": z_mid,
            "mass_amu": interp_mass(z_mid),
            "archetype": nearest_arch(z_mid),
            "type": "midpoint",
            "desc": f"Between Z={z1} and Z={z2}",
        })

    # GROUP 2: 10 quarter-points at archetype transition boundaries
    transitions = [
        (22, 23),   # HCP→BCC boundary (Ti→V)
        (26, 27),   # BCC→HCP boundary (Fe→Co)
        (27, 28),   # HCP→FCC boundary (Co→Ni)
        (42, 43),   # BCC→HCP boundary (Mo→Tc, corrected)
        (44, 45),   # HCP→FCC boundary (Ru→Rh)
        (74, 75),   # BCC→HCP boundary (W→Re, corrected)
        (76, 77),   # HCP→FCC boundary (Os→Ir)
        (79, 80),   # FCC→A7 boundary (Au→Hg)
        (29, 30),   # FCC→HCP boundary (Cu→Zn)
        (48, 49),   # HCP→FCC boundary (Cd→In)
    ]
    for z1, z2 in transitions:
        z_q = z1 + 0.25
        hypos.append({
            "id": f"Q25_{z1}_{z2}",
            "Z_equiv": z_q,
            "mass_amu": interp_mass(z_q),
            "archetype": z_to_arch.get(z1, "BCC"),  # use the pre-boundary archetype
            "type": "quarter-boundary",
            "desc": f"25% from Z={z1} toward Z={z2} (archetype boundary)",
        })

    # GROUP 3: 5 sub-Hydrogen
    for i, frac in enumerate([0.2, 0.4, 0.6, 0.8, 0.95]):
        hypos.append({
            "id": f"SUB_H_{frac}",
            "Z_equiv": frac,
            "mass_amu": 1.008 * frac,
            "archetype": "other",  # sub-atomic
            "type": "sub-element",
            "desc": f"{frac}× Hydrogen mass ({1.008*frac:.3f} amu)",
        })

    # GROUP 4: 5 super-Oganesson
    for i, mult in enumerate([1.05, 1.1, 1.25, 1.5, 2.0]):
        z_eq = 118 * mult
        hypos.append({
            "id": f"SUPER_{mult}x",
            "Z_equiv": z_eq,
            "mass_amu": 294.0 * mult,
            "archetype": "BCC",  # prediction: superheavy = BCC (ground state cascade)
            "type": "super-element",
            "desc": f"{mult}× Oganesson ({294*mult:.0f} amu, Z_equiv={z_eq:.0f})",
        })

    # GROUP 5: 10 random positions along the curve
    rng = np.random.RandomState(42)
    for i in range(10):
        z_rand = rng.uniform(2.5, 117.5)
        hypos.append({
            "id": f"RAND_{i+1:02d}",
            "Z_equiv": z_rand,
            "mass_amu": interp_mass(z_rand),
            "archetype": nearest_arch(z_rand),
            "type": "random",
            "desc": f"Random Z_equiv={z_rand:.2f}",
        })

    return hypos[:50]


# ==============================================================================
# MAIN
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="HPC-033B: Hypothetical lattice resonance")
    parser.add_argument("--grid", type=int, default=64)
    parser.add_argument("--steps", type=int, default=3000)
    args = parser.parse_args()

    hypos = generate_hypotheticals()

    print("=" * 80)
    print("HPC-033B: HYPOTHETICAL FREQUENCIES — LATTICE RESONANCE")
    print(f"  Grid: {args.grid}^3 = {args.grid**3:,} cells")
    print(f"  Steps: {args.steps} per element")
    print(f"  Hypotheticals: {len(hypos)}")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print("=" * 80)

    # Count by type
    by_type = {}
    by_arch = {}
    for h in hypos:
        by_type[h["type"]] = by_type.get(h["type"], 0) + 1
        by_arch[h["archetype"]] = by_arch.get(h["archetype"], 0) + 1

    print(f"\n  By type: {by_type}")
    print(f"  By lattice geometry: {by_arch}")

    skip_count = sum(1 for h in hypos if h["archetype"] in ["other", "molecular"])
    run_count = len(hypos) - skip_count
    print(f"  Will run: {run_count}, Skip: {skip_count}")
    print(f"  Estimated runtime: {run_count} × ~12s ≈ {run_count * 12 / 60:.0f} min")
    print()

    results = []
    skipped = []
    t_start = time_mod.time()
    done = 0

    for i, h in enumerate(hypos):
        arch = h["archetype"]
        z_eq = h["Z_equiv"]

        if arch in ["other", "molecular"]:
            print(f"  [{i+1:3d}/50] {h['id']:20s} ({arch:>7s}) — SKIPPED ({h['type']})")
            skipped.append(h)
            continue

        # Compute lattice constant from mass
        r_atom = 0.25 + 1.2 * (h["mass_amu"] / 294.0) ** (1/3)  # Angstroms
        packing_factors = {
            "BCC": 4 / math.sqrt(3),
            "FCC": 2 * math.sqrt(2),
            "HCP": 2.0,
            "Diamond": 4 / math.sqrt(3) * 1.2,
            "A7": 2.5,
        }
        pf = packing_factors.get(arch, 2.0)
        a_lattice = 2 * r_atom * pf * 1e-10  # meters
        f_fund = C_LIGHT / (2 * a_lattice)

        try:
            result = run_lattice_resonance(
                archetype=arch,
                a_lattice=a_lattice,
                f_fundamental=f_fund,
                N=args.grid,
                steps=args.steps,
            )

            if result:
                result["id"] = h["id"]
                result["Z_equiv"] = z_eq
                result["type"] = h["type"]
                result["desc"] = h["desc"]
                result["archetype"] = arch
                result["mass_amu"] = h["mass_amu"]
                results.append(result)

                # Save per-element
                per_path = RESULTS_DIR / "per_element" / f"hypo_{h['id']}.json"
                with open(per_path, "w") as f:
                    json.dump(result, f, indent=2, default=str)

                done += 1
                elapsed = time_mod.time() - t_start
                eta = elapsed / done * (run_count - done) if done > 0 else 0
                mc = result.get("mode_count", 0)
                co = result.get("phase_coherence", 0)
                print(f"  [{i+1:3d}/50] {h['id']:20s} ({arch:>7s}) "
                      f"Z_eq={z_eq:6.2f} modes={mc} coh={co:.4f} "
                      f"| {elapsed:.0f}s, ETA ~{eta/60:.0f}min")
            else:
                skipped.append({**h, "status": "no_result"})

        except Exception as e:
            print(f"  [{i+1:3d}/50] {h['id']:20s} ERROR: {e}")
            skipped.append({**h, "status": "error", "error": str(e)})

    # Save master results
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    master = {
        "test": "HPC-033B",
        "description": "Hypothetical frequencies — lattice resonance at non-element positions",
        "date": datetime.now(timezone.utc).isoformat(),
        "parameters": {"grid": args.grid, "steps": args.steps},
        "total_hypotheticals": len(hypos),
        "completed": len(results),
        "skipped_count": len(skipped),
        "total_elapsed_s": time_mod.time() - t_start,
        "results": results,
        "skipped": skipped,
    }

    out_path = RESULTS_DIR / f"hpc033b_hypotheticals_{ts}.json"
    with open(out_path, "w") as f:
        json.dump(master, f, indent=2, default=str)

    print(f"\n{'='*80}")
    print(f"RESULTS: {len(results)} completed, {len(skipped)} skipped")
    print(f"Saved: {out_path}")

    # Summary table
    if results:
        print(f"\n{'ID':>20} {'Z_eq':>6} {'Arch':>7} {'Modes':>5} {'Coher':>7} {'Type':>15}")
        print("-" * 70)
        for r in sorted(results, key=lambda x: x["Z_equiv"]):
            print(f"{r['id']:>20} {r['Z_equiv']:6.2f} {r['archetype']:>7} "
                  f"{r.get('mode_count',0):5d} {r.get('phase_coherence',0):7.4f} "
                  f"{r['type']:>15}")

    print(f"\nHPC-033B COMPLETE. Output-agnostic. Data shows what it shows.")
