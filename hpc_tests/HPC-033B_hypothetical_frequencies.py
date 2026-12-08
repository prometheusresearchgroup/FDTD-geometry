#!/usr/bin/env python3
"""
HPC-033B: HYPOTHETICAL FREQUENCIES — 50 NON-ELEMENT COMPTON FREQUENCIES
================================================================================
Date: 2026-04-04
Status: CONTROL GROUP — frequencies between known elements

Same lattice resonance test as HPC-033, but at Compton frequencies that
do NOT correspond to any known element. These are the gaps between the
notes the periodic table plays.

The 50 hypothetical frequencies are:
  - 20 midpoints between consecutive elements (Z + 0.5)
  - 10 quarter-points (Z + 0.25, Z + 0.75)
  - 10 at random positions along the cipher curve
  - 5 below Hydrogen (sub-element)
  - 5 above Oganesson (super-element)

Each hypothetical gets a lattice based on which archetype its
interpolated position would predict.
================================================================================
"""

import argparse
import json
import math
import time as time_mod
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import sys

# Reuse the HPC-033 engine and lattice builders
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

# We'll import the lattice building and FDTD from HPC-033
# But first, let's define our hypothetical elements

C_LIGHT = 3.0e8
AMU_TO_KG = 1.6605e-27
H_PLANCK = 6.626e-34

def compton_freq(mass_amu):
    return mass_amu * AMU_TO_KG * C_LIGHT**2 / H_PLANCK

# Known atomic weights for interpolation
WEIGHTS = {
    1: 1.008, 2: 4.003, 3: 6.941, 4: 9.012, 5: 10.81, 6: 12.01, 7: 14.01,
    8: 16.00, 9: 19.00, 10: 20.18, 11: 22.99, 12: 24.31, 13: 26.98, 14: 28.09,
    15: 30.97, 16: 32.07, 17: 35.45, 18: 39.95, 19: 39.10, 20: 40.08,
    21: 44.96, 22: 47.87, 23: 50.94, 24: 52.00, 25: 54.94, 26: 55.85,
    27: 58.93, 28: 58.69, 29: 63.55, 30: 65.38, 31: 69.72, 32: 72.63,
    33: 74.92, 34: 78.97, 35: 79.90, 36: 83.80, 37: 85.47, 38: 87.62,
    39: 88.91, 40: 91.22, 41: 92.91, 42: 95.95, 43: 98.0, 44: 101.1,
    45: 102.9, 46: 106.4, 47: 107.9, 48: 112.4, 49: 114.8, 50: 118.7,
    55: 132.9, 56: 137.3, 72: 178.5, 73: 180.9, 74: 183.8, 75: 186.2,
    76: 190.2, 77: 192.2, 78: 195.1, 79: 197.0, 80: 200.6, 82: 207.2,
    92: 238.0, 118: 294.0,
}

# Archetype assignments for interpolated positions
# Use the nearest element's archetype, or interpolate
ARCHETYPE_MAP = {
    'BCC': ['Li', 'Na', 'K', 'V', 'Cr', 'Mn', 'Fe', 'Nb', 'Mo', 'Ba', 'Ta', 'W'],
    'FCC': ['Ne', 'Al', 'Ar', 'Ca', 'Ni', 'Cu', 'Kr', 'Sr', 'Rh', 'Pd', 'Ag', 'Xe',
            'Ir', 'Pt', 'Au', 'Pb', 'Th'],
    'HCP': ['Be', 'Mg', 'Sc', 'Ti', 'Co', 'Zn', 'Y', 'Zr', 'Tc', 'Ru', 'Cd',
            'Hf', 'Re', 'Os', 'Tl'],
    'Diamond': ['C', 'Si', 'Ge', 'Sn'],
    'A7': ['As', 'Sb', 'Bi', 'Hg'],
}

def get_archetype_for_mass(mass_amu):
    """Determine archetype by finding nearest known element."""
    best_z = 1
    best_diff = float('inf')
    for z, w in WEIGHTS.items():
        diff = abs(w - mass_amu)
        if diff < best_diff:
            best_diff = diff
            best_z = z

    # Map Z to archetype
    z_to_arch = {}
    for arch, syms in ARCHETYPE_MAP.items():
        pass  # We need Z-based lookup

    # Simple Z-based archetype (from cipher rules)
    z = best_z
    if z in [3, 11, 19, 37, 55, 87]: return 'BCC'  # alkali
    if z in [2, 10, 18, 36, 54, 86]: return 'FCC'  # noble gas
    if z in [4, 12]: return 'HCP'
    if z in [20, 38]: return 'FCC'
    if z in [56, 88]: return 'BCC'
    if 21 <= z <= 22 or 39 <= z <= 40 or 72 <= z <= 72: return 'HCP'
    if 23 <= z <= 26 or 41 <= z <= 42 or 73 <= z <= 74: return 'BCC'
    if 27 <= z <= 27: return 'HCP'
    if 28 <= z <= 29 or 45 <= z <= 47 or 77 <= z <= 79: return 'FCC'
    if z == 30 or z == 48: return 'HCP'
    if z in [6, 14, 32, 50]: return 'Diamond'
    if z in [33, 51, 83]: return 'A7'
    if z == 80: return 'A7'
    if z in [13, 49, 82]: return 'FCC'
    return 'BCC'  # default


def generate_hypotheticals():
    """Generate 50 hypothetical mass values between known elements."""
    hypos = []

    # 20 midpoints between consecutive d-block elements
    d_block_z = list(range(21, 31)) + list(range(39, 49)) + list(range(72, 81))
    for i in range(min(20, len(d_block_z) - 1)):
        z1, z2 = d_block_z[i], d_block_z[i + 1]
        if z1 in WEIGHTS and z2 in WEIGHTS:
            mass = (WEIGHTS[z1] + WEIGHTS[z2]) / 2
            hypos.append({
                'id': f'MID_{z1}_{z2}',
                'mass_amu': mass,
                'type': 'midpoint',
                'between': f'Z={z1} and Z={z2}',
            })

    # 10 quarter-points at interesting transitions
    transitions = [(25, 26), (26, 27), (28, 29), (42, 43), (43, 44),
                   (74, 75), (75, 76), (77, 78), (79, 80), (29, 30)]
    for z1, z2 in transitions:
        if z1 in WEIGHTS and z2 in WEIGHTS:
            mass = WEIGHTS[z1] + 0.25 * (WEIGHTS[z2] - WEIGHTS[z1])
            hypos.append({
                'id': f'Q25_{z1}_{z2}',
                'mass_amu': mass,
                'type': 'quarter-point',
                'between': f'Z={z1}+0.25 toward Z={z2}',
            })

    # 5 sub-Hydrogen (lighter than any element)
    for i, frac in enumerate([0.1, 0.25, 0.5, 0.75, 0.9]):
        hypos.append({
            'id': f'SUB_H_{i+1}',
            'mass_amu': 1.008 * frac,
            'type': 'sub-element',
            'between': f'{frac}x Hydrogen mass',
        })

    # 5 super-Oganesson (heavier than any element)
    for i, mult in enumerate([1.1, 1.25, 1.5, 2.0, 3.0]):
        hypos.append({
            'id': f'SUPER_Og_{i+1}',
            'mass_amu': 294.0 * mult,
            'type': 'super-element',
            'between': f'{mult}x Oganesson mass',
        })

    # 10 random positions across the full range
    np.random.seed(42)  # reproducible
    for i in range(10):
        mass = np.random.uniform(2.0, 280.0)
        hypos.append({
            'id': f'RAND_{i+1}',
            'mass_amu': mass,
            'type': 'random',
            'between': f'random mass = {mass:.1f} amu',
        })

    return hypos[:50]  # cap at 50


# ==============================================================================
# MAIN — Import HPC-033 engine and run hypotheticals
# ==============================================================================

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='HPC-033B: Hypothetical frequency lattice resonance')
    parser.add_argument('--grid', type=int, default=64)
    parser.add_argument('--steps', type=int, default=3000)
    args = parser.parse_args()

    # Import from HPC-033
    try:
        from importlib.util import spec_from_file_location, module_from_spec
        spec = spec_from_file_location("hpc033",
            str(SCRIPT_DIR / "HPC-033_lattice_resonance.py"))
        hpc033 = module_from_spec(spec)

        # We need to prevent HPC-033's main from running
        import types
        hpc033.__name__ = "hpc033_import"
        spec.loader.exec_module(hpc033)
    except Exception as e:
        print(f"Could not import HPC-033 engine: {e}")
        print("Falling back to standalone mode...")
        # If import fails, we'll need the engine inline
        # For now, exit with instructions
        print("Please ensure HPC-033_lattice_resonance.py is in the same directory.")
        sys.exit(1)

    RESULTS_DIR = Path(__file__).parent / "results_hpc033b"
    if not RESULTS_DIR.exists():
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / "per_element").mkdir(exist_ok=True)

    hypos = generate_hypotheticals()

    print("=" * 80)
    print("HPC-033B: HYPOTHETICAL FREQUENCIES — LATTICE RESONANCE")
    print(f"  Grid: {args.grid}^3")
    print(f"  Steps: {args.steps}")
    print(f"  Hypotheticals: {len(hypos)}")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print("=" * 80)

    # Show the hypotheticals
    for h in hypos:
        arch = get_archetype_for_mass(h['mass_amu'])
        nu = compton_freq(h['mass_amu'])
        print(f"  {h['id']:20s} mass={h['mass_amu']:8.2f} amu  "
              f"ν_C={nu:.3e} Hz  arch={arch:>7s}  ({h['type']})")

    results = []
    t_start = time_mod.time()

    for i, h in enumerate(hypos):
        arch = get_archetype_for_mass(h['mass_amu'])

        if arch in ['other', 'molecular']:
            print(f"  [{i+1:3d}/{len(hypos)}] {h['id']} — SKIPPED (no lattice)")
            results.append({**h, 'archetype': arch, 'status': 'skipped'})
            continue

        # Compute lattice constant
        r_atom = 0.25 + 1.2 * (h['mass_amu'] / 294.0) ** (1/3)  # Angstroms
        packing = {'BCC': 4/math.sqrt(3), 'FCC': 2*math.sqrt(2),
                    'HCP': 2.0, 'Diamond': 4/math.sqrt(3) * 1.2,
                    'A7': 2.5}
        a_lattice = 2 * r_atom * packing.get(arch, 2.0) * 1e-10  # meters

        try:
            result = hpc033.run_element_lattice(
                Z=0, symbol=h['id'], archetype=arch,
                a_lattice=a_lattice, N=args.grid, steps=args.steps
            )
            if result:
                result.update(h)
                results.append(result)
                elapsed = time_mod.time() - t_start
                per = elapsed / (i + 1)
                eta = per * (len(hypos) - i - 1)
                print(f"  [{i+1:3d}/{len(hypos)}] {h['id']:20s} ({arch}) "
                      f"modes={result.get('mode_count', '?')} "
                      f"coh={result.get('phase_coherence', 0):.3f} "
                      f"| {elapsed:.0f}s elapsed, ETA ~{eta/60:.0f}min")
            else:
                results.append({**h, 'archetype': arch, 'status': 'failed'})
        except Exception as e:
            print(f"  [{i+1:3d}/{len(hypos)}] {h['id']} — ERROR: {e}")
            results.append({**h, 'archetype': arch, 'status': 'error', 'error': str(e)})

    # Save results
    ts = datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')
    out_path = RESULTS_DIR / f"hpc033b_hypotheticals_{ts}.json"
    with open(out_path, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nResults saved: {out_path}")

    # Summary
    completed = [r for r in results if r.get('status') != 'skipped' and r.get('mode_count')]
    print(f"\nCompleted: {len(completed)}/{len(hypos)}")
    if completed:
        modes = [r['mode_count'] for r in completed]
        cohs = [r.get('phase_coherence', 0) for r in completed]
        print(f"  Mode count: {min(modes)}-{max(modes)} (avg {np.mean(modes):.1f})")
        print(f"  Coherence: {min(cohs):.3f}-{max(cohs):.3f} (avg {np.mean(cohs):.3f})")
