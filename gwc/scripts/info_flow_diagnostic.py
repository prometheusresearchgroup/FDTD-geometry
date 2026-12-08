#!/usr/bin/env python3
"""Diagnostic: confirm whether MI=3.0 saturated cases are drive-symmetry
artifacts and whether directional asymmetry tracks drive parameters
rather than topology.
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute")
DATA = ROOT / "data" / "jj_info_flow_metrics.json"

with open(DATA) as f:
    rows = json.load(f)
print(f"Loaded {len(rows)} rows")


def is_symmetric_drive(r):
    return (r["f_A_hz"] == r["f_B_hz"] and
            r["decoh_A"] == r["decoh_B"])


def is_symmetric_decoh(r):
    return r["decoh_A"] == r["decoh_B"]


# Question: are MI=3 (saturated) cases all symmetric-drive?
sat = [r for r in rows if r["mutual_information_bits"] >= 2.99]
print(f"\nMI saturated cases (>=2.99 bits): {len(sat)}")
sym_count = sum(1 for r in sat if is_symmetric_drive(r))
print(f"  of which symmetric-drive (f_A=f_B, decoh_A=decoh_B): {sym_count} / {len(sat)}")
asym_drive_sat = [r for r in sat if not is_symmetric_drive(r)]
print(f"  asymmetric-drive but still MI saturated: {len(asym_drive_sat)}")
for r in asym_drive_sat[:5]:
    print(f"    {r['config_id']} dA={r['decoh_A']} dB={r['decoh_B']} fA={r['f_A_hz']} fB={r['f_B_hz']}")


# Question: directional asymmetry vs decoherence asymmetry
print("\n=== Asymmetry vs (decoh_A - decoh_B) ===")
sym = [r for r in rows if is_symmetric_decoh(r)]
asym_decoh = [r for r in rows if not is_symmetric_decoh(r)]
print(f"  symmetric decoh (n={len(sym)}): asym_z mean={np.mean([r['asym_z'] for r in sym]):.3f}, std={np.std([r['asym_z'] for r in sym]):.3f}")
print(f"  asymmetric decoh (n={len(asym_decoh)}): asym_z mean={np.mean([r['asym_z'] for r in asym_decoh]):.3f}, std={np.std([r['asym_z'] for r in asym_decoh]):.3f}")
sig_sym = [r for r in sym if abs(r["asym_z"]) > 3.0]
sig_asym = [r for r in asym_decoh if abs(r["asym_z"]) > 3.0]
print(f"  3-sigma asym in symmetric-decoh: {len(sig_sym)} of {len(sym)} ({100*len(sig_sym)/max(len(sym),1):.1f}%)")
print(f"  3-sigma asym in asymmetric-decoh: {len(sig_asym)} of {len(asym_decoh)} ({100*len(sig_asym)/max(len(asym_decoh),1):.1f}%)")


# Question: does asymmetry SIGN track decoh_A - decoh_B?
print("\n=== Sign of asymmetry vs sign of (decoh_A - decoh_B) ===")
print("  (positive asymmetry means A drives B; if drive of A is 'louder' (lower decoh),")
print("   we'd expect A to drive B in causal sense.)")
both_present = [r for r in rows if r["decoh_A"] != r["decoh_B"]]
# decoh ASYM positive = A more decohered (less drive), so we'd expect B->A => asym negative
correct = sum(1 for r in both_present if np.sign(r["directional_asymmetry_bits"]) == -np.sign(r["decoh_A"] - r["decoh_B"]))
print(f"  decoh_A < decoh_B (A drives more) -> asym>0 expected: hits {correct}/{len(both_present)} ({100*correct/max(len(both_present),1):.1f}%)")

# Cross-tab: by topology AND by decoh-symmetry
print("\n=== Cross-tab: significant asymmetry by topology AND decoh-symmetry ===")
for topo in ["aperture", "near_field", "shared_wall"]:
    subset = [r for r in rows if r["topology"] == topo]
    sym_sub = [r for r in subset if is_symmetric_decoh(r)]
    asym_sub = [r for r in subset if not is_symmetric_decoh(r)]
    sig_in_sym = sum(1 for r in sym_sub if abs(r["asym_z"]) > 3.0)
    sig_in_asym = sum(1 for r in asym_sub if abs(r["asym_z"]) > 3.0)
    print(f"  {topo}: 3sig in sym-decoh {sig_in_sym}/{len(sym_sub)}; in asym-decoh {sig_in_asym}/{len(asym_sub)}")

# Are there ANY symmetric-drive configs (no info to break symmetry)
# that show non-trivial directional asymmetry?
print("\n=== Spurious directional asymmetry in fully-symmetric drive configs ===")
print("  (these SHOULD have zero directional flow if methodology is sound)")
fully_sym = [r for r in rows if is_symmetric_drive(r) and r["shape_A"] == r["shape_B"]]
print(f"  Fully symmetric configs: {len(fully_sym)}")
print(f"  Mean |asym|: {np.mean([abs(r['directional_asymmetry_bits']) for r in fully_sym]):.5f}")
print(f"  Mean |asym_z|: {np.mean([abs(r['asym_z']) for r in fully_sym]):.3f}")
print(f"  3-sigma cases: {sum(1 for r in fully_sym if abs(r['asym_z'])>3.0)}")

# Per-shape-pair x topology directional asymmetry magnitude
print("\n=== Per shape x topology (asymmetric-decoh subset only) ===")
print("  (this isolates the drive-induced channel from spurious effects)")
crosstab = defaultdict(lambda: {"n": 0, "sig": 0, "mean_asym_z": []})
for r in rows:
    if is_symmetric_decoh(r):
        continue
    key = (r["shape_A"], r["topology"])
    crosstab[key]["n"] += 1
    crosstab[key]["mean_asym_z"].append(r["asym_z"])
    if abs(r["asym_z"]) > 3.0:
        crosstab[key]["sig"] += 1
for key, v in sorted(crosstab.items()):
    if v["n"] == 0:
        continue
    print(f"  {key[0]:<14} {key[1]:<12} n={v['n']:>3} sig3={v['sig']:>3} ({100*v['sig']/v['n']:5.1f}%) mean asym_z={np.mean(v['mean_asym_z']):+.2f}")
