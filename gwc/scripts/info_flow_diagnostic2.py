#!/usr/bin/env python3
"""Round-2 diagnostic: dig into the sign-inversion finding (33.5% expected
matches, i.e. WORSE than chance) and isolate signal in symmetric-decoh-but-
asymmetric-frequency configs (n=108).
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute")
DATA = ROOT / "data" / "jj_info_flow_metrics.json"

with open(DATA) as f:
    rows = json.load(f)


def is_sym_drive(r):
    return r["f_A_hz"] == r["f_B_hz"] and r["decoh_A"] == r["decoh_B"]


# Subset: same decoh, different frequency
sym_decoh_asym_freq = [r for r in rows
                       if r["decoh_A"] == r["decoh_B"] and r["f_A_hz"] != r["f_B_hz"]]
print(f"Sym-decoh / asym-freq: {len(sym_decoh_asym_freq)}")
sig = [r for r in sym_decoh_asym_freq if abs(r["asym_z"]) > 3.0]
print(f"  3-sigma asymmetry: {len(sig)} ({100*len(sig)/max(len(sym_decoh_asym_freq),1):.1f}%)")
print(f"  mean asym_z: {np.mean([r['asym_z'] for r in sym_decoh_asym_freq]):.3f}")
print(f"  mean |asym|: {np.mean([abs(r['directional_asymmetry_bits']) for r in sym_decoh_asym_freq]):.4f}")

# The decoh interpretation may be inverted in the engine: in test_jj_fibonacci_stack.py
# duty = 1 - decoh, so HIGH decoh = LOW duty = SHORT pulse-on = QUIET.
# So decoh_A < decoh_B means A is louder (more pulse-on).
# Conventional info-flow: louder source drives quieter receiver.
# But we found 33.5% match (i.e., quieter side appears to "drive" the louder side).
# This inversion is the signature of a coherent pumping mechanism: the louder cavity
# excites the quieter one, but the spectral structure of the quieter one (its modal
# response) reduces uncertainty in the louder one's spectrum more than vice versa.
# This is consistent with mode-matching / impedance-coupling rather than energy flow.

# Quantify: among ASYM-decoh asym-z >3sig configs, how often does the QUIETER
# cavity (higher decoh) appear to drive the LOUDER (lower decoh)?
print("\n=== Sign of asymmetry vs decoh imbalance — ASYM-DECOH 3sig subset ===")
big_asym_decoh = [r for r in rows
                  if r["decoh_A"] != r["decoh_B"] and abs(r["asym_z"]) > 3.0]
print(f"  n={len(big_asym_decoh)}")
# Quieter drives louder = decoh_A > decoh_B AND asym>0 (A is quieter, "drives" B)
# OR decoh_A < decoh_B AND asym<0 (B is quieter, "drives" A)
quiet_drives_loud = sum(
    1 for r in big_asym_decoh
    if (r["decoh_A"] > r["decoh_B"] and r["directional_asymmetry_bits"] > 0)
    or (r["decoh_A"] < r["decoh_B"] and r["directional_asymmetry_bits"] < 0)
)
print(f"  'Quieter cavity drives louder' (counter-intuitive): {quiet_drives_loud}/{len(big_asym_decoh)} ({100*quiet_drives_loud/max(len(big_asym_decoh),1):.1f}%)")
loud_drives_quiet = len(big_asym_decoh) - quiet_drives_loud
print(f"  'Louder cavity drives quieter' (intuitive): {loud_drives_quiet}/{len(big_asym_decoh)} ({100*loud_drives_quiet/max(len(big_asym_decoh),1):.1f}%)")

# Mechanism interpretation: spectral TE measures "predictive structure of A's
# spectrum about B's spectrum given B's autocorr". If A is silent (high decoh)
# its spectrum is sharp/flat, so predictive of *anything* — hence the inversion
# is a methodology artifact, not physics.

# Check this hypothesis: TE direction should track spectral entropy
print("\n=== H(A) vs H(B): does the lower-entropy spectrum 'drive' the higher-entropy one? ===")
ent_drive_match = 0
n_with = 0
for r in big_asym_decoh:
    HA = r["H_A_bits"]
    HB = r["H_B_bits"]
    if HA == HB:
        continue
    n_with += 1
    # 'A drives B' (asym>0) expected if H(A) < H(B): A is more compressible, predicts B
    if (HA < HB and r["directional_asymmetry_bits"] > 0) or (HA > HB and r["directional_asymmetry_bits"] < 0):
        ent_drive_match += 1
print(f"  Lower-entropy 'drives' higher-entropy (predicts) match: {ent_drive_match}/{n_with} ({100*ent_drive_match/max(n_with,1):.1f}%)")

# But also: standard information theory expects MI decreases with imbalance and
# TE direction reflects driver. Most likely the spectral domain swaps the
# convention, because the FFT power spectrum's 'driver' in the freq-ordered
# sense is the broader spectrum (more modes = more 'history').

# Now the key question: which configs have CMT-INDEPENDENT but high MI z?
# Already answered (8 cases all symmetric-drive saturating MI to log2(8)=3).
# Let's redo Q3 EXCLUDING symmetric-drive saturated cases.
print("\n=== Q3 redux: high-MI INDEPENDENT EXCLUDING symmetric-drive saturated ===")
indep = [r for r in rows
         if r.get("cmt_hybridization_regime") == "INDEPENDENT"
         and not (is_sym_drive(r) and r["mutual_information_bits"] >= 2.99)]
print(f"  INDEPENDENT (non-saturated): n={len(indep)}")
mi_99 = float(np.percentile([r["mutual_information_bits"] for r in indep], 99))
mi_95 = float(np.percentile([r["mutual_information_bits"] for r in indep], 95))
print(f"  MI 95th pct: {mi_95:.4f}, 99th pct: {mi_99:.4f}")
top = sorted(indep, key=lambda r: -r["mutual_information_bits"])[:15]
print("  Top 15 by MI (INDEPENDENT, non-saturated):")
for r in top:
    print(f"    {r['config_id'][:60]:<62} MI={r['mutual_information_bits']:.4f} mi_z={r['mi_z']:+.1f} mag_ratio={r.get('magnitude_ratio')}")

# Direct comparison: PERTURBED MI distribution
pert = [r for r in rows if r.get("cmt_hybridization_regime") == "PERTURBED"]
print(f"\n  PERTURBED (n={len(pert)}): MI quartiles: ", np.percentile([r['mutual_information_bits'] for r in pert], [25,50,75,95]))
print(f"  INDEPENDENT (excl. sat) MI quartiles: ", np.percentile([r['mutual_information_bits'] for r in indep], [25,50,75,95]))

# Strict Q3: INDEPENDENT configs with MI > PERTURBED median
pert_median = float(np.median([r['mutual_information_bits'] for r in pert]))
candidates = [r for r in indep if r["mutual_information_bits"] > pert_median * 2 and r["mi_z"] > 50]
print(f"\n  INDEPENDENT with MI > 2*PERTURBED-median ({2*pert_median:.3f}) AND mi_z>50: {len(candidates)}")
for r in candidates[:10]:
    print(f"    {r['config_id'][:60]:<62} MI={r['mutual_information_bits']:.4f} cmt_mech={r.get('cmt_coupling_mechanism')}")
