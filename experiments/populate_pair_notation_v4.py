"""Populate Layer-2 PAIR notation (v4 late-session extension) for the
682-config JJ pickle using CMT v1 outputs.

For each config, computes the 5 new v4 fields:
  - cmt_predicted: bool
  - coupling_mechanism: one of 7 enum values
  - coupling_strength_hz: kappa from CMT predictor
  - cooperativity: C = kappa^2 / (gamma_A * gamma_B)
  - hybridization_regime: one of 5 enum values
  - epistemic_status: TIER_1_CMT / TIER_2_FDTD_OR_V2 / TIER_3_FDTD_REQUIRED

Output: data/pair_notation_v4_populated.json — list of dicts, one per config,
with the full v4 PAIR field set. Downstream consumers (compiler, future v5
notation, materials/biology applications) ingest from there.

Per session-checklist item A4. References:
  - circuit_language_v4.txt (the spec being populated)
  - cmt_predictor.py (v1 predictor)
  - tests/lookup_findings/23_*.md (CMT v1 finding doc)
  - results_cmt_validation/failure_modes.csv (config-level validity)

Run: python3 populate_pair_notation_v4.py
"""

from __future__ import annotations

import json
import math
import os
import pickle
import sys
from typing import Dict, Optional

import numpy as np
import pandas as pd

# Allow running from repo root or its parent.
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from cmt_predictor import predict_pair  # noqa: E402


# -----------------------------------------------------------------------------
# Pre-registered classification thresholds (per circuit_language_v4.txt spec).
# NO FITTING — these are textbook cQED criteria.
# -----------------------------------------------------------------------------

THRESHOLDS = {
    # Coupling mechanism boundaries (ratios of detuning to coupling)
    'detuning_resonant_max_ratio': 0.1,    # Δω/κ < 0.1 → RESONANT-EXCHANGE
    'detuning_detuned_max_ratio': 1.0,     # 0.1 < Δω/κ < 1.0 → DETUNED-PARTIAL
    'detuning_dispersive_min_ratio': 10.0,  # Δω/κ > 10 → DISPERSIVE-SHIFT

    # Parametric / Chebyshev-lock detection tolerances
    'parametric_int_tol': 0.05,   # |ω_B/ω_A - n_integer|/n < 0.05 → PARAMETRIC
    'chebyshev_lock_tol': 0.02,   # |ω_B/ω_A - 2cos(2π/N)|/value < 0.02 → CHEBYSHEV-LOCK
    'chebyshev_N_values': [5, 7, 11, 13],  # N candidates for prism family
    'mode_conversion_shape_mismatch': True,  # MODE-CONVERSION when shape_A ≠ shape_B AND mode-character differs

    # Viability-tier boundaries (κ vs γ vs ω)
    # Hybridization-regime thresholds (renamed 2026-05-14 from "viability_*" —
    # see project_harmonic_compute_paradigm_clean_room.md). The κ/γ and κ/ω
    # bounds are unchanged (textbook cQED) but the semantic meaning is
    # reframed for FINGERPRINT compute, NOT gate-compute viability.
    'hybridization_perturbed_min_ratio_kappa_over_gamma': 1.0,    # κ < γ → INDEPENDENT
    'hybridization_hybridized_min_ratio_kappa_over_gamma': 10.0,  # 1 < κ/γ < 10 → PERTURBED
    'hybridization_merged_max_ratio_kappa_over_omega': 1e-2,      # κ < ω/100 → HYBRIDIZED
    'hybridization_chaotic_max_ratio_kappa_over_omega': 1e-1,     # ω/100 < κ < ω/10 → MERGED
}


PICKLE_CANDIDATES = [
    '/root/tpu_resim_2026_05_09/data/2026_05_14_pull/jj_fingerprints.pkl',
    '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/'
    '2026_05_14_pull/jj_fingerprints.pkl',
]


def find_pickle() -> str:
    for p in PICKLE_CANDIDATES:
        if os.path.exists(p):
            return p
    raise FileNotFoundError(
        f"JJ fingerprints pickle not found at any of: {PICKLE_CANDIDATES}")


def load_failure_modes() -> Optional[pd.DataFrame]:
    """Load CMT v1's per-config valid-regime classification if available."""
    p = '/root/tpu_resim_2026_05_09/results_cmt_validation/failure_modes.csv'
    if not os.path.exists(p):
        return None
    return pd.read_csv(p)


# -----------------------------------------------------------------------------
# Field-classification functions (each takes scalar inputs, returns enum string).
# -----------------------------------------------------------------------------

def classify_coupling_mechanism(omega_A_top: float, omega_B_top: float,
                                kappa: float, shape_A: Optional[str] = None,
                                shape_B: Optional[str] = None) -> str:
    """Classify which coupling regime the pair sits in.

    Per circuit_language_v4.txt Layer-2 PAIR spec (8-value enum after
    A2.1 added MODE-CONVERSION; preliminary until session-checklist A5
    NMF validates the basis).
    """
    if kappa <= 0 or omega_A_top <= 0 or omega_B_top <= 0:
        return 'DISPERSIVE-SHIFT'  # default for null/zero-coupling cases

    delta_omega = abs(omega_A_top - omega_B_top)
    ratio = delta_omega / kappa

    # MODE-CONVERSION (added 2026-05-14, A2.1): when shapes differ AND
    # symmetry orders are different (different cavity-mode characters
    # like TE vs TM vs WGM), the connection point performs mode
    # conversion. Indicator: shape_A ≠ shape_B AND mode characters
    # differ. Since we don't have explicit mode-character labels in the
    # pickle, use shape-family difference as the proxy: different shape
    # families (e.g. bicone vs prism vs octahedron) suggest different
    # mode characters.
    if (shape_A and shape_B and shape_A != shape_B
            and _shape_family(shape_A) != _shape_family(shape_B)):
        return 'MODE-CONVERSION'

    # Check Chebyshev-lock first (most specific): ω_B/ω_A ≈ 2cos(2π/N)
    omega_ratio = (max(omega_A_top, omega_B_top) /
                   min(omega_A_top, omega_B_top))
    for N in THRESHOLDS['chebyshev_N_values']:
        target = 2.0 * math.cos(2.0 * math.pi / N)
        if target <= 0:
            continue  # 2cos(2π/N) negative for N=2; skip
        rel_err = abs(omega_ratio - target) / target
        if rel_err < THRESHOLDS['chebyshev_lock_tol']:
            return 'CHEBYSHEV-LOCK'

    # Check Parametric: ω_B/ω_A ≈ small integer n
    for n_int in (2, 3, 4, 5):
        rel_err = abs(omega_ratio - n_int) / n_int
        if rel_err < THRESHOLDS['parametric_int_tol']:
            return 'PARAMETRIC'

    # Detuning-based regimes
    if ratio < THRESHOLDS['detuning_resonant_max_ratio']:
        return 'RESONANT-EXCHANGE'
    if ratio < THRESHOLDS['detuning_detuned_max_ratio']:
        return 'DETUNED-PARTIAL'
    if ratio > THRESHOLDS['detuning_dispersive_min_ratio']:
        return 'DISPERSIVE-SHIFT'
    # Intermediate (1 < Δω/κ < 10) — not strongly coupled, not strongly detuned
    return 'DETUNED-PARTIAL'


def _shape_family(shape: str) -> str:
    """Coarse mode-character family inference from shape name.

    Used for MODE-CONVERSION detection. NOT a rigorous classification —
    just enough to flag pairs where mode-character mismatch is plausible.
    Future v3 should derive this from actual eigenmode analysis (DMD/PCA
    on vert_spec_*.npy per session-checklist P3).
    """
    if not shape:
        return 'unknown'
    s = shape.lower()
    if 'prism' in s or 'antiprism' in s:
        return 'prism'
    if 'bicone' in s or 'pyramid' in s or 'dipyramid' in s:
        return 'bicone'
    if 'octahedron' in s or 'tetrahedron' in s or 'cuboctahedron' in s:
        return 'platonic'
    if 'icosahedron' in s or 'c60' in s or 'fullerene' in s:
        return 'sphere-approx'
    if '120cell' in s or '24cell' in s or 'tesseract' in s:
        return 'polychoron'
    return 'other'


def classify_hybridization_regime(kappa: float, gamma_A: float, gamma_B: float,
                                  omega_ref: float) -> str:
    """Classify the joint-fingerprint hybridization regime.

    Per circuit_language_v4.txt Layer-2 PAIR spec (5-value enum, renamed
    from viability_tier 2026-05-14 — see
    project_harmonic_compute_paradigm_clean_room.md).

    For FINGERPRINT compute (NOT gate compute):
      INDEPENDENT  — joint fingerprint ≈ sum of singles; preserves cavity
                     isolation; useful for parallel compute
      PERTURBED    — joint fingerprint differs from sum; carries pair-
                     specific info that single-cavity readout would miss
      HYBRIDIZED   — strong fingerprint mixing; rich joint structure with
                     operator-tunable hybridization
      MERGED       — pair behaves as one extended cavity (vacuum-Rabi-
                     splitting analog regime)
      CHAOTIC      — non-perturbative; CMT breaks; potentially still
                     informative for fingerprint compute, just unpredictable
    """
    if kappa <= 0 or omega_ref <= 0:
        return 'INDEPENDENT'

    gamma_min = max(min(gamma_A, gamma_B), 1.0)
    ratio_kg = kappa / gamma_min
    ratio_ko = kappa / omega_ref

    if ratio_kg < THRESHOLDS['hybridization_perturbed_min_ratio_kappa_over_gamma']:
        return 'INDEPENDENT'
    if ratio_kg < THRESHOLDS['hybridization_hybridized_min_ratio_kappa_over_gamma']:
        return 'PERTURBED'
    if ratio_ko < THRESHOLDS['hybridization_merged_max_ratio_kappa_over_omega']:
        return 'HYBRIDIZED'
    if ratio_ko < THRESHOLDS['hybridization_chaotic_max_ratio_kappa_over_omega']:
        return 'MERGED'
    return 'CHAOTIC'


def compute_cooperativity(kappa: float, gamma_A: float,
                          gamma_B: float) -> float:
    """C = κ² / (γ_A · γ_B). Standard cQED metric."""
    if gamma_A <= 0 or gamma_B <= 0:
        return 0.0
    return float(kappa * kappa / (gamma_A * gamma_B))


def estimate_gamma(top_peaks: list, omega_ref_fallback: float,
                   bw_hz: Optional[float] = None) -> float:
    """γ from actual single-cavity bandwidth if provided; else fallback.

    UPDATED 2026-05-14 (session-checklist A4.1): use the actual
    `single*__bandwidth_hz` from the JJ pickle when available. The
    original Q≈100 assumption (γ = ω_top/100) was too generous — real
    GWC cavity Q is ~1-10 for most modes (BW comparable to centroid),
    which gave us 0% HYBRIDIZED regime in v1's populator output.

    Bandwidth-to-γ relation: γ = π × FWHM = π × bw_hz (FWHM
    interpretation). For an aggregated multi-peak BW the relation
    is approximate; this is honest as a Q-proxy floor estimate.
    """
    if bw_hz is not None and bw_hz > 0:
        return float(math.pi * bw_hz)
    # Fallback for entries with missing bandwidth: use top-peak frequency,
    # but with Q=10 not Q=100 to better match observed GWC behavior.
    if not top_peaks:
        return omega_ref_fallback / 10.0
    peak0 = top_peaks[0]
    if isinstance(peak0, dict):
        omega_top = float(peak0.get('freq_hz', omega_ref_fallback))
    else:
        omega_top = float(peak0[0]) if hasattr(peak0, '__getitem__') else omega_ref_fallback
    return max(omega_top / 10.0, 1.0)


def top_omega(top_peaks: list, fallback: float) -> float:
    """Return the dominant peak frequency in Hz."""
    if not top_peaks:
        return fallback
    peak0 = top_peaks[0]
    if isinstance(peak0, dict):
        return float(peak0.get('freq_hz', fallback))
    if hasattr(peak0, '__getitem__'):
        return float(peak0[0])
    return fallback


def classify_tunneling_present(topology: str) -> bool:
    """A6: tunneling_present is true for near_field topology only.

    Per circuit_language_v4.txt late-session addition 2 + paradigm memory:
    near_field = sub-wavelength inter-cavity gaps where evanescent /
    tunneling coupling dominates. shared_wall and aperture topologies
    are dominated by mode overlap and Bethe radiative coupling
    respectively, NOT tunneling.
    """
    return topology == 'near_field'


def compute_evanescent_coupling_strength(topology: str, kappa: float) -> float:
    """A6: evanescent_coupling_strength is κ when tunneling_present, else 0.

    For near_field, the CMT v1+ κ IS the evanescent coupling strength
    (single-mechanism dominant). For other topologies, the field is 0
    (tunneling not the dominant coupling mechanism).
    """
    return float(kappa) if classify_tunneling_present(topology) else 0.0


def compute_fingerprint_information_density_upper_bound(
        top_peaks_A: list, top_peaks_B: list,
        n_probes_per_cavity: int = 10,
        amplitude_bits_per_probe: int = 10) -> float:
    """A7: substrate-level upper bound on bit-equivalents per single readout.

    Per project_paradigm_advantages_to_formalize Entry 2 + paradigm
    memory: each readout produces N peak frequencies × M spatial probes
    × signed amplitudes per cavity. UPPER BOUND, NOT a benchmark.

    Conservative defaults: 10 vertex probes per cavity (standard JJ
    probe count), 10 amplitude bits per probe (~1024 distinguishable
    levels). Real channel capacity will be a fraction of this — see
    the critical caveats in paradigm memory; quantification of the
    operator-controllable subset requires cipher v13 amplitude axis
    (Gap C2). DO NOT compare to CPU bandwidth benchmarks without
    citing the caveat.

    Returns the JOINT upper bound (cavity A + cavity B contributions).
    """
    n_peaks_A = len(top_peaks_A) if top_peaks_A else 0
    n_peaks_B = len(top_peaks_B) if top_peaks_B else 0
    bits_A = n_peaks_A * n_probes_per_cavity * amplitude_bits_per_probe
    bits_B = n_peaks_B * n_probes_per_cavity * amplitude_bits_per_probe
    return float(bits_A + bits_B)


def populate_one(entry: Dict, in_valid_regime: bool) -> Dict:
    """Compute the v4 PAIR fields for one config (5 core + 3 A6/A7)."""
    singleA_peaks = entry.get('singleA_top_peaks', []) or []
    singleB_peaks = entry.get('singleB_top_peaks', []) or []

    f_A = float(entry.get('f_A_hz', 1.0e9))
    f_B = float(entry.get('f_B_hz', 1.0e9))
    topology = entry.get('topology', 'shared_wall')
    coupling_val = int(entry.get('coupling_val', 4))
    decoh_A = float(entry.get('decoh_A', 0.1))
    decoh_B = float(entry.get('decoh_B', 0.1))

    # Run CMT v1 predictor for κ
    pred = predict_pair(
        singleA_top_peaks=singleA_peaks,
        singleB_top_peaks=singleB_peaks,
        topology=topology,
        coupling_val=coupling_val,
        decoh_A=decoh_A,
        decoh_B=decoh_B,
        f_A_hz=f_A,
        f_B_hz=f_B,
    )
    kappa = float(pred.get('kappa_used_hz', 0.0))

    omega_A = top_omega(singleA_peaks, f_A)
    omega_B = top_omega(singleB_peaks, f_B)
    omega_ref = float(np.sqrt(max(omega_A, 1.0) * max(omega_B, 1.0)))
    # Use actual single-cavity BW from pickle for γ when available
    # (session-checklist A4.1 fix; was Q=100 assumption in v1 populator)
    bw_A = entry.get('singleA__bandwidth_hz')
    bw_B = entry.get('singleB__bandwidth_hz')
    gamma_A = estimate_gamma(singleA_peaks, omega_A, bw_hz=bw_A)
    gamma_B = estimate_gamma(singleB_peaks, omega_B, bw_hz=bw_B)

    shape_A = entry.get('shape_A')
    shape_B = entry.get('shape_B')
    mechanism = classify_coupling_mechanism(
        omega_A, omega_B, kappa, shape_A=shape_A, shape_B=shape_B)
    coop = compute_cooperativity(kappa, gamma_A, gamma_B)
    viability = classify_hybridization_regime(kappa, gamma_A, gamma_B, omega_ref)

    if in_valid_regime:
        epistemic = 'TIER_1_CMT'
        cmt_predicted = True
    else:
        epistemic = 'TIER_3_FDTD_REQUIRED'
        cmt_predicted = False

    tunneling_present = classify_tunneling_present(topology)
    evanescent_coupling = compute_evanescent_coupling_strength(topology, kappa)
    fingerprint_info_density = compute_fingerprint_information_density_upper_bound(
        singleA_peaks, singleB_peaks)

    return {
        'config_id': entry.get('config_id', '<unknown>'),
        'shape_A': entry.get('shape_A'),
        'shape_B': entry.get('shape_B'),
        'topology': topology,
        'cmt_predicted': cmt_predicted,
        'coupling_mechanism': mechanism,
        'coupling_strength_hz': kappa,
        'cooperativity': coop,
        'hybridization_regime': viability,
        'epistemic_status': epistemic,
        'tunneling_present': tunneling_present,
        'evanescent_coupling_strength': evanescent_coupling,
        'fingerprint_information_density_upper_bound': fingerprint_info_density,
        'fingerprint_information_density_measured': None,
    }


def main():
    pickle_path = find_pickle()
    print(f"Loading {pickle_path}")
    with open(pickle_path, 'rb') as f:
        data = pickle.load(f)
    print(f"Loaded {len(data)} configs")

    fm = load_failure_modes()
    if fm is not None:
        # Configs that CMT v1 marked as outside valid coupling regime get
        # TIER_3_FDTD_REQUIRED. The failure_modes CSV has a 'valid_regime'
        # column or similar; if not, fall back to all-tier-1.
        valid_set = set()
        if 'valid_regime' in fm.columns:
            valid_set = set(
                fm[fm['valid_regime'] == True]['config_id'].astype(str))
        elif 'config_id' in fm.columns:
            # Failure_modes is sorted by error; treat all listed configs
            # as TIER_1 unless explicitly flagged. Conservative.
            valid_set = set(fm['config_id'].astype(str))
        print(f"Valid-regime configs from CMT v1: {len(valid_set)}")
    else:
        valid_set = None
        print("No CMT v1 failure_modes.csv found; defaulting all to TIER_1_CMT.")

    populated = []
    for entry in data:
        cfg_id = str(entry.get('config_id', ''))
        in_valid = (valid_set is None) or (cfg_id in valid_set)
        try:
            populated.append(populate_one(entry, in_valid))
        except Exception as e:  # honest-failure: capture, don't crash
            populated.append({
                'config_id': cfg_id,
                'error': str(e),
                'cmt_predicted': False,
                'epistemic_status': 'TIER_3_FDTD_REQUIRED',
            })

    out_dir = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data'
    out_path = os.path.join(out_dir, 'pair_notation_v4_populated.json')
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, 'w') as f:
        json.dump(populated, f, indent=2)
    print(f"Wrote {len(populated)} populated PAIR entries to {out_path}")

    # Aggregate summary
    df = pd.DataFrame(populated)
    print("\n=== Populated PAIR notation summary ===")
    print(f"Total entries: {len(df)}")
    if 'coupling_mechanism' in df.columns:
        print("\nBy coupling_mechanism:")
        print(df['coupling_mechanism'].value_counts().to_string())
    if 'hybridization_regime' in df.columns:
        print("\nBy hybridization_regime:")
        print(df['hybridization_regime'].value_counts().to_string())
    if 'epistemic_status' in df.columns:
        print("\nBy epistemic_status:")
        print(df['epistemic_status'].value_counts().to_string())
    if 'tunneling_present' in df.columns:
        print("\nBy tunneling_present (A6):")
        print(df['tunneling_present'].value_counts().to_string())
    if 'fingerprint_information_density_upper_bound' in df.columns:
        s = df['fingerprint_information_density_upper_bound']
        print("\nfingerprint_information_density_upper_bound (A7, bit-equiv per readout):")
        print(f"  min={s.min():.0f}  median={s.median():.0f}  max={s.max():.0f}")


if __name__ == "__main__":
    main()
