#!/usr/bin/env python3
"""R-15 v2: cross-drive phase angle vs spiral angle reconciliation on T-13 pilot.

The original R-15 ran on a homo-pair pickle where every config had F_ratio=1
by construction (both cavities driven at same frequency) → ALL NULL.

The reconciliation requires F_ratio ≠ 1 to compute a non-trivial spiral angle.

T-13 pilot has FOUR drive contexts at the SAME shape:
    K=2 (drive_idx=0, ratio_drive=1.000  ↔ τ_2 unused → unit drive)
    K=3 (drive_idx=1, ratio_drive=1.839 ↔ τ_3)
    K=5 (drive_idx=2, ratio_drive=1.966 ↔ τ_5)
    K=8 (drive_idx=3, ratio_drive=1.996 ↔ τ_8)

For cross-drive analysis we treat (d0, dN) as a "pair" living on the SAME
geometric cavity but driven at different K-arity contexts.  The two angles:

    Phase angle Δφ_d0_dN
        Per-probe circular-mean phase difference between the dN run and the d0
        run, both evaluated at the dominant peak of EACH respective run.  This
        is the direct FDTD-measured analogue of the bonding/antibonding phase
        from prior pair work; here it measures *how the cavity's response phase
        shifts* when the drive context steps from K=2 → K=N.

    Spiral angle Δθ_spiral
        Δθ = 2π · log_{τ_K_dN}(F_TRUE_dN / F_TRUE_d0)
        where F_TRUE_d* is the dominant cavity peak for that drive context.
        Uses τ_K corresponding to the higher-K context (the spiral the dN run
        is sitting on).  Wrapped to (−π, π].

Hypothesis (R-15): for the C_potential metric (R-12) to be self-consistent,
these two angles should agree (Spearman ρ ≥ 0.7).  Partial agreement
(0.3 ≤ ρ < 0.7) → spiral metric needs a correction term.  ρ < 0.3 → R-15
falsified.

Inputs:
    /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/
        fdtd_results_t13_pilot/  (9 shape ids × 4 drive contexts × 21 decoh)

Outputs:
    /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/
        data/analyses/r15_cross_drive/correlation_summary.json
        data/analyses/r15_cross_drive/per_config_rows.json
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DATA_DIR = Path(
    '/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/'
    'fdtd_results_t13_pilot'
)
OUTPUT_DIR = Path(
    '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/'
    'data/analyses/r15_cross_drive'
)
KNACCI_PATH = Path(
    '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/'
    'physics/knacci_rg_flow_results.json'
)

# R-14 τ_K values per drive context.  Maps drive_idx → K and τ_K.
DRIVE_TO_K = {0: 2, 1: 3, 2: 5, 3: 8}

DECOH_STEPS = [round(0.10 + 0.02 * i, 2) for i in range(21)]

FINGERPRINT_RE = re.compile(
    r'derived_fingerprint_(?P<id>\d{4})_d(?P<drive>\d)_dc(?P<decoh>\d{2})\.json'
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def load_knacci_taus():
    """Return {K: float(τ_K)} from R-14 results."""
    j = json.loads(KNACCI_PATH.read_text())
    out = {}
    for K_str, entry in j['per_K'].items():
        out[int(K_str)] = float(entry['tau_K'])
    return out


def find_peak_idx(spec_complex, freqs):
    """Find the bin index of max |spec| summing across probes and components.

    Drops DC bin per [[feedback_verify_summary_stats_against_raw]] / the
    bicone DC-collapse artifact.

    spec_complex shape:  (n_probes, n_freq, n_components)
    Returns the integer freq bin index.
    """
    mag = np.abs(spec_complex)
    # Sum over probes (axis 0) and components (axis 2)
    if mag.ndim == 3:
        mag = mag.sum(axis=(0, 2))
    elif mag.ndim == 2:
        mag = mag.sum(axis=0)
    if len(mag) > 5:
        mag = mag.copy()
        mag[0] = 0  # drop DC
    return int(np.argmax(mag))


def circular_mean_phase(spec_complex, peak_idx):
    """Return circular-mean phase across probes & components at the peak bin.

    spec_complex shape:  (n_probes, n_freq, n_components)
    """
    arr = np.asarray(spec_complex)
    if arr.ndim == 3:
        col = arr[:, peak_idx, :].reshape(-1)
    elif arr.ndim == 2:
        col = arr[:, peak_idx]
    else:
        col = arr[peak_idx:peak_idx + 1]
    # Circular mean of the phases of the complex values
    return float(np.angle(np.mean(np.exp(1j * np.angle(col)))))


def wrap_pi(x):
    """Wrap to (−π, π]."""
    return ((x + math.pi) % (2 * math.pi)) - math.pi


def spearman_rho(x, y):
    """Manual Spearman ρ to avoid scipy import on remote box.

    Returns NaN if n < 3 or if rank vectors are constant.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    if n < 3:
        return float('nan')

    def rank(a):
        order = np.argsort(a, kind='mergesort')
        ranks = np.empty_like(order, dtype=float)
        ranks[order] = np.arange(n)
        # Handle ties by averaging ranks
        sorted_a = a[order]
        i = 0
        while i < n:
            j = i
            while j + 1 < n and sorted_a[j + 1] == sorted_a[i]:
                j += 1
            if j > i:
                avg = 0.5 * (i + j)
                ranks[order[i:j + 1]] = avg
            i = j + 1
        return ranks

    rx = rank(x)
    ry = rank(y)
    if np.std(rx) == 0 or np.std(ry) == 0:
        return float('nan')
    return float(np.corrcoef(rx, ry)[0, 1])


# ---------------------------------------------------------------------------
# Per-config peak + phase extraction
# ---------------------------------------------------------------------------


def extract_per_config(shape_id, drive_idx, decoh_idx):
    """Load freqs + vert_spec_E, return (F_peak, phase_at_peak, n_freq).

    Returns None on missing data.
    """
    npy_dir = DATA_DIR / f'npy_{shape_id}_d{drive_idx}_dc{decoh_idx:02d}'
    if not npy_dir.exists():
        return None
    freqs_path = npy_dir / 'freqs.npy'
    spec_path = npy_dir / 'vert_spec_E_complex.npy'
    if not (freqs_path.exists() and spec_path.exists()):
        return None
    try:
        freqs = np.load(freqs_path)
        spec = np.load(spec_path)
    except Exception as e:
        return {'error': f'load_failed: {e!s}'}
    if spec.shape[0] == 0 or spec.shape[1] == 0:
        return None
    peak_idx = find_peak_idx(spec, freqs)
    F_peak = float(freqs[peak_idx])
    if F_peak <= 0:
        return None
    phase = circular_mean_phase(spec, peak_idx)
    return {
        'F_peak': F_peak,
        'phase': phase,
        'peak_idx': peak_idx,
    }


# ---------------------------------------------------------------------------
# Main analysis
# ---------------------------------------------------------------------------


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    taus = load_knacci_taus()
    print(f'Loaded K-nacci τ_K: {taus}')

    # Enumerate (shape_id, drive_idx, decoh_idx) from filenames
    by_shape_decoh = defaultdict(dict)  # (shape, decoh) → {drive_idx: extraction}
    n_files = 0
    for p in sorted(DATA_DIR.iterdir()):
        m = FINGERPRINT_RE.match(p.name)
        if not m:
            continue
        n_files += 1
        sid = m.group('id')
        d = int(m.group('drive'))
        dc = int(m.group('decoh'))
        result = extract_per_config(sid, d, dc)
        if result is None or 'error' in (result or {}):
            continue
        by_shape_decoh[(sid, dc)][d] = result

    print(f'Scanned {n_files} fingerprint files; '
          f'{len(by_shape_decoh)} (shape, decoh) groups with valid extractions')

    # For each (shape, decoh), build d0 vs dN pairs for N in {1, 2, 3}
    rows = []
    for (sid, dc), drives in sorted(by_shape_decoh.items()):
        if 0 not in drives:
            continue
        d0 = drives[0]
        F_A = d0['F_peak']
        phase_A = d0['phase']
        if F_A <= 0:
            continue
        for dN_idx in (1, 2, 3):
            if dN_idx not in drives:
                continue
            dN = drives[dN_idx]
            F_B = dN['F_peak']
            phase_B = dN['phase']
            if F_B <= 0 or F_A <= 0:
                continue
            K_N = DRIVE_TO_K[dN_idx]
            tau_K_N = taus.get(K_N)
            if tau_K_N is None or tau_K_N <= 1:
                continue
            # Spiral angle on the K=K_N spiral
            delta_theta = 2 * math.pi * math.log(F_B / F_A) / math.log(tau_K_N)
            delta_theta_wrapped = wrap_pi(delta_theta)
            # Phase angle: dN phase minus d0 phase, wrapped
            delta_phi = wrap_pi(phase_B - phase_A)
            rows.append({
                'shape_id': sid,
                'decoh_idx': dc,
                'decoh_value': DECOH_STEPS[dc] if dc < len(DECOH_STEPS) else None,
                'K_pair': f'2_vs_{K_N}',
                'K_N': K_N,
                'drive_idx_A': 0,
                'drive_idx_B': dN_idx,
                'F_A_hz': F_A,
                'F_B_hz': F_B,
                'F_ratio': F_B / F_A,
                'tau_K_N': tau_K_N,
                'phase_A_rad': phase_A,
                'phase_B_rad': phase_B,
                'delta_phi_rad': delta_phi,
                'delta_theta_spiral_rad': delta_theta_wrapped,
                'delta_theta_unwrapped_rad': delta_theta,
            })

    print(f'Built {len(rows)} (d0, dN) pair rows')

    # Save per-config rows
    rows_path = OUTPUT_DIR / 'per_config_rows.json'
    rows_path.write_text(json.dumps(rows, indent=2))
    print(f'Wrote {rows_path}')

    # ----- Correlation analysis -----
    def rho_block(subset, label):
        if len(subset) < 3:
            return {
                'label': label,
                'n': len(subset),
                'spearman_rho': None,
                'spearman_rho_neg': None,
                'spearman_rho_abs': None,
                'pearson_r': None,
                'mean_delta_phi': None,
                'mean_delta_theta': None,
                'std_delta_phi': None,
                'std_delta_theta': None,
            }
        dphi = np.array([r['delta_phi_rad'] for r in subset])
        dtheta = np.array([r['delta_theta_spiral_rad'] for r in subset])
        rho = spearman_rho(dphi, dtheta)
        rho_neg = spearman_rho(dphi, -dtheta)
        rho_abs = spearman_rho(np.abs(dphi), np.abs(dtheta))
        pearson = float(np.corrcoef(dphi, dtheta)[0, 1]) if np.std(dphi) > 0 and np.std(dtheta) > 0 else None
        return {
            'label': label,
            'n': len(subset),
            'spearman_rho': rho,
            'spearman_rho_neg': rho_neg,
            'spearman_rho_abs': rho_abs,
            'pearson_r': pearson,
            'mean_delta_phi': float(np.mean(dphi)),
            'std_delta_phi': float(np.std(dphi)),
            'mean_delta_theta': float(np.mean(dtheta)),
            'std_delta_theta': float(np.std(dtheta)),
        }

    overall = rho_block(rows, 'overall')

    # Per K-pair
    per_K = {}
    for K_N in (3, 5, 8):
        sub = [r for r in rows if r['K_N'] == K_N]
        per_K[f'2_vs_{K_N}'] = rho_block(sub, f'2_vs_{K_N}')

    # Per shape
    per_shape = {}
    shapes = sorted({r['shape_id'] for r in rows})
    for sid in shapes:
        sub = [r for r in rows if r['shape_id'] == sid]
        per_shape[sid] = rho_block(sub, f'shape_{sid}')

    # Per decoh slice (low: dc 0..6, mid: 7..13, high: 14..20)
    per_decoh = {}
    for slice_name, dc_lo, dc_hi in [
        ('low_decoh_0_6', 0, 6),
        ('mid_decoh_7_13', 7, 13),
        ('high_decoh_14_20', 14, 20),
    ]:
        sub = [r for r in rows if dc_lo <= r['decoh_idx'] <= dc_hi]
        per_decoh[slice_name] = rho_block(sub, slice_name)

    # Per (shape, K-pair) cross-tab
    per_shape_K = {}
    for sid in shapes:
        per_shape_K[sid] = {}
        for K_N in (3, 5, 8):
            sub = [r for r in rows
                   if r['shape_id'] == sid and r['K_N'] == K_N]
            per_shape_K[sid][f'2_vs_{K_N}'] = rho_block(
                sub, f'{sid}_2_vs_{K_N}')

    # Verdict
    def verdict(rho):
        if rho is None or not isinstance(rho, float) or math.isnan(rho):
            return 'INSUFFICIENT_DATA'
        if abs(rho) >= 0.7:
            return 'RECONCILED' if rho >= 0.7 else 'RECONCILED_NEGATIVE'
        if abs(rho) >= 0.3:
            return 'PARTIAL'
        return 'FALSIFIED'

    overall_verdict = verdict(overall['spearman_rho'])

    summary = {
        'date': '2026-05-15',
        'analysis': 'R-15 v2 cross-drive phase angle vs spiral angle reconciliation',
        'data_source': str(DATA_DIR),
        'n_rows': len(rows),
        'n_groups_with_d0': sum(1 for v in by_shape_decoh.values() if 0 in v),
        'drive_to_K': DRIVE_TO_K,
        'tau_K_used': {str(k): v for k, v in taus.items() if k in (2, 3, 5, 8)},
        'overall': overall,
        'overall_verdict': overall_verdict,
        'per_K_pair': per_K,
        'per_decoh_slice': per_decoh,
        'per_shape': per_shape,
        'per_shape_K_pair': per_shape_K,
        'verdict_thresholds': {
            'reconciled': '|ρ| ≥ 0.7',
            'partial':    '0.3 ≤ |ρ| < 0.7',
            'falsified':  '|ρ| < 0.3',
        },
        'method_notes': [
            'F_A from drive_idx=0 (K=2) peak of vert_spec_E_complex summed across probes/components, DC bin dropped.',
            'F_B from drive_idx=N peak (same procedure).',
            'phase_A, phase_B: circular-mean phase across probes (4) × components (3) at each respective peak bin.',
            'Δφ = wrap_pi(phase_B − phase_A).',
            'Δθ_spiral = 2π · log_{τ_K_N}(F_B / F_A), wrapped to (−π, π].',
            'τ_K_N from physics/knacci_rg_flow_results.json (R-14).',
        ],
    }

    summary_path = OUTPUT_DIR / 'correlation_summary.json'
    summary_path.write_text(json.dumps(summary, indent=2))
    print(f'Wrote {summary_path}')

    print('\n=== R-15 v2 verdict ===')
    rho_str = (f'{overall["spearman_rho"]:.4f}'
               if isinstance(overall['spearman_rho'], float) and not math.isnan(overall['spearman_rho'])
               else 'NaN')
    print(f'  Overall  n={overall["n"]}  ρ_spearman={rho_str}  → {overall_verdict}')
    for K_pair, block in per_K.items():
        r_val = block['spearman_rho']
        r_str = f'{r_val:.4f}' if isinstance(r_val, float) and not math.isnan(r_val) else 'NaN'
        v = verdict(r_val) if isinstance(r_val, float) else 'INSUFFICIENT_DATA'
        print(f'  {K_pair:>10s}  n={block["n"]:4d}  ρ={r_str}  → {v}')

    return summary


if __name__ == '__main__':
    main()
