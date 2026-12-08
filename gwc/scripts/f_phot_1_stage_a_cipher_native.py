"""F-PHOT-1 Stage A redesign: cipher-native vocabulary-ratio test on NIST atomic emission.

Pre-registered hypothesis (locked 2026-05-18 in finding 87 BEFORE any compute):
- For each of 55 elements, pull strongest 50 emission lines, compute pairwise
  wavelength ratios λ_j / λ_i (j > i, ratio >= 1.0).
- Count how many fall within ±5% of each cipher-vocabulary ratio in R.
- For h ∈ {3, 5, 7, 11, 13}, split elements into h-active (cipher class includes h)
  vs h-inactive, compare mean ratio-presence rate over R_h ⊂ R, report rate ratio
  and permutation null percentile (1000 shuffles, seed 20260518).
- VALIDATED if ≥3 of (h=3, 5, 7, 11, 13) pass rate_ratio≥2.0 AND percentile≥95.
- INTERMEDIATE if 1-2 pass. HONEST_NEGATIVE if 0 pass.

Methodology directive [[feedback_cipher_native_language_in_tests]]: no period/block
controls. Cipher class IS already a re-expression of subshell capacity (period/block).

NO RE-PULL of NIST data — uses 55 TSVs from Stage A pull.
"""
import json
import os
import glob
import math
import random
from collections import defaultdict
from fractions import Fraction

random.seed(20260518)  # frozen seed (matches finding 84 + locked in finding 87)

ROOT = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute'
EL_DIR = f'{ROOT}/analyses/elements'
NIST_DIR = f'{ROOT}/data/nist_asd_lines'

# Cipher vocabulary ratios (pre-registered, locked in finding 87)
CIPHER_RATIOS = [
    Fraction(2, 1), Fraction(3, 2), Fraction(3, 1),
    Fraction(5, 3), Fraction(5, 2), Fraction(5, 4),
    Fraction(7, 5), Fraction(7, 3), Fraction(7, 2), Fraction(7, 4),
    Fraction(8, 5), Fraction(8, 3),
    Fraction(11, 7), Fraction(13, 11), Fraction(13, 8),
]
RATIO_TOLERANCE = 0.05  # ±5% relative

# Per-h subsets of CIPHER_RATIOS where h appears as numerator or denominator
def ratios_involving(h):
    out = []
    for r in CIPHER_RATIOS:
        if r.numerator == h or r.denominator == h:
            out.append(r)
    return out

HARMONICS_TESTED = [3, 5, 7, 11, 13]  # h=2 skipped (universal)

# Load element metadata
elements = {}
for d in sorted(os.listdir(EL_DIR)):
    sp = os.path.join(EL_DIR, d, 'summary.json')
    if not os.path.exists(sp):
        continue
    s = json.load(open(sp))
    elements[s['Z']] = s


def load_lines_top_n(path, n=50):
    """Parse TSV, sort by rel_intensity desc, return top n wavelengths (nm)."""
    rows = []
    with open(path) as f:
        f.readline()  # header
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) < 2:
                continue
            try:
                wl = float(parts[0].strip())
            except ValueError:
                continue
            try:
                ri = float(parts[1].strip())
            except ValueError:
                continue  # skip non-numeric intensities (letter codes)
            rows.append((wl, ri))
    rows.sort(key=lambda x: -x[1])  # descending by intensity
    return [w for w, _ in rows[:n]]


def ratio_presence(wavelengths):
    """For one element, count how many pairwise ratios fall within ±5% of each
    target in CIPHER_RATIOS. Returns dict {Fraction: count}, plus total n_pairs."""
    counts = {r: 0 for r in CIPHER_RATIOS}
    n = len(wavelengths)
    n_pairs = 0
    # Pre-compute target ranges
    target_ranges = [(r, float(r) * (1 - RATIO_TOLERANCE), float(r) * (1 + RATIO_TOLERANCE))
                     for r in CIPHER_RATIOS]
    for i in range(n):
        for j in range(i + 1, n):
            a, b = wavelengths[i], wavelengths[j]
            if a <= 0 or b <= 0:
                continue
            ratio = max(a, b) / min(a, b)
            n_pairs += 1
            for r, lo, hi in target_ranges:
                if lo <= ratio <= hi:
                    counts[r] += 1
    return counts, n_pairs


def main():
    pulled_files = sorted(glob.glob(f'{NIST_DIR}/*.tsv'))

    # Step 1+2+3: per-element ratio presence counts
    per_element = []
    for p in pulled_files:
        z = int(os.path.basename(p)[:3])
        if z not in elements:
            print(f'WARNING: no summary.json for Z={z}, skipping')
            continue
        el = elements[z]
        wls = load_lines_top_n(p, n=50)
        if len(wls) < 5:
            print(f'WARNING: only {len(wls)} numeric-intensity lines for {el["symbol"]}; including')
        counts, n_pairs = ratio_presence(wls)
        per_element.append({
            'Z': z,
            'symbol': el['symbol'],
            'period': el['period'],
            'block': el['block'],
            'cipher_class': sorted(el['cipher_harmonics_union']),
            'n_lines_used': len(wls),
            'n_pairs': n_pairs,
            'ratio_counts': {str(r): counts[r] for r in CIPHER_RATIOS},
        })

    print(f'Loaded {len(per_element)} elements')

    # Step 4: per-h rate per element
    # h-rate = sum(counts over R_h) / (|R_h| * n_pairs)
    for rec in per_element:
        rec['h_rates'] = {}
        for h in HARMONICS_TESTED:
            r_h = ratios_involving(h)
            if not r_h or rec['n_pairs'] == 0:
                rec['h_rates'][h] = 0.0
                continue
            s = sum(rec['ratio_counts'][str(r)] for r in r_h)
            rec['h_rates'][h] = s / (len(r_h) * rec['n_pairs'])

    # Step 5: rate-ratio + permutation per h
    cipher_class_of = {rec['Z']: tuple(rec['cipher_class']) for rec in per_element}
    h_rate_of = {h: {rec['Z']: rec['h_rates'][h] for rec in per_element}
                 for h in HARMONICS_TESTED}

    def h_active(h, cls):
        return h in cls

    def compute_rate_ratio(h, class_assignment):
        """class_assignment: dict Z -> tuple(cipher_class). Returns (rate_active,
        rate_inactive, rate_ratio)."""
        active_vals, inactive_vals = [], []
        for z, rate in h_rate_of[h].items():
            if h_active(h, class_assignment[z]):
                active_vals.append(rate)
            else:
                inactive_vals.append(rate)
        if not active_vals or not inactive_vals:
            return None, None, None
        r_a = sum(active_vals) / len(active_vals)
        r_i = sum(inactive_vals) / len(inactive_vals)
        if r_i == 0:
            return r_a, r_i, float('inf') if r_a > 0 else 1.0
        return r_a, r_i, r_a / r_i

    # Permutation: shuffle class assignments preserving class-size distribution
    zs = sorted(cipher_class_of.keys())
    class_labels = [cipher_class_of[z] for z in zs]

    results_per_h = {}
    for h in HARMONICS_TESTED:
        r_a_obs, r_i_obs, rr_obs = compute_rate_ratio(h, cipher_class_of)
        null_ratios = []
        for it in range(1000):
            shuffled = class_labels[:]
            random.shuffle(shuffled)
            perm_assign = dict(zip(zs, shuffled))
            _, _, rr = compute_rate_ratio(h, perm_assign)
            null_ratios.append(rr if rr is not None and rr != float('inf') else 0.0)
        null_sorted = sorted(null_ratios)
        # percentile of observed
        if rr_obs is None:
            pct = float('nan')
            p = float('nan')
        elif rr_obs == float('inf'):
            pct = 100.0
            p = 0.0
        else:
            rank = sum(1 for x in null_ratios if x < rr_obs)
            pct = 100.0 * rank / 1000.0
            count_ge = sum(1 for x in null_ratios if x >= rr_obs)
            p = count_ge / 1000.0
        # count active vs inactive
        n_active = sum(1 for z in zs if h_active(h, cipher_class_of[z]))
        n_inactive = len(zs) - n_active
        results_per_h[h] = {
            'h': h,
            'ratios_involving_h': [str(r) for r in ratios_involving(h)],
            'rate_active': r_a_obs,
            'rate_inactive': r_i_obs,
            'rate_ratio': rr_obs,
            'n_active': n_active,
            'n_inactive': n_inactive,
            'permutation_percentile': pct,
            'permutation_p_value': p,
            'null_median': null_sorted[500] if null_sorted else None,
            'null_95': null_sorted[950] if null_sorted else None,
            'pass': bool(rr_obs is not None and rr_obs != float('inf') and rr_obs >= 2.0 and pct >= 95.0)
                    or (rr_obs == float('inf')),
        }

    # Aggregate verdict
    n_pass = sum(1 for h, r in results_per_h.items() if r['pass'])
    if n_pass >= 3:
        verdict = 'VALIDATED'
    elif n_pass >= 1:
        verdict = 'INTERMEDIATE'
    else:
        verdict = 'HONEST_NEGATIVE'

    # Print results
    print('\n=== F-PHOT-1 Stage A (cipher-native) results ===')
    print(f'{"h":>3} {"n_active":>9} {"n_inactive":>11} {"rate_active":>12} {"rate_inactive":>14} {"rate_ratio":>11} {"perc":>6} {"p":>7} {"PASS":>5}')
    for h in HARMONICS_TESTED:
        r = results_per_h[h]
        ra = r['rate_active']
        ri = r['rate_inactive']
        rr = r['rate_ratio']
        pct = r['permutation_percentile']
        pv = r['permutation_p_value']
        ra_s = f'{ra:.4e}' if ra is not None else 'NA'
        ri_s = f'{ri:.4e}' if ri is not None else 'NA'
        rr_s = f'{rr:.3f}' if rr is not None and rr != float('inf') else ('inf' if rr == float('inf') else 'NA')
        pct_s = f'{pct:.1f}' if not (isinstance(pct, float) and math.isnan(pct)) else 'NA'
        pv_s = f'{pv:.4f}' if not (isinstance(pv, float) and math.isnan(pv)) else 'NA'
        print(f'{h:>3} {r["n_active"]:>9} {r["n_inactive"]:>11} {ra_s:>12} {ri_s:>14} {rr_s:>11} {pct_s:>6} {pv_s:>7} {"YES" if r["pass"] else "no":>5}')
    print(f'\nAggregate verdict: {verdict} ({n_pass} of 5 harmonics pass; load-bearing h=3,5,7)')

    # Per-class breakdown for diagnostic
    cls_groups = defaultdict(list)
    for rec in per_element:
        cls_groups[tuple(rec['cipher_class'])].append(rec)
    print('\n=== Per-class mean h-rate ===')
    header_parts = [f'{"class":>16}', f'{"n":>4}']
    for h in HARMONICS_TESTED:
        header_parts.append(f'{"h="+str(h)+" rate":>16}')
    print(' '.join(header_parts))
    for cls in sorted(cls_groups.keys()):
        recs = cls_groups[cls]
        row = f'{str(cls):>16} {len(recs):>4} '
        for h in HARMONICS_TESTED:
            m = sum(r['h_rates'][h] for r in recs) / len(recs)
            row += f'{m:>16.4e} '
        print(row)

    # Save full per-element + results JSON
    out = {
        'seed': 20260518,
        'n_elements': len(per_element),
        'cipher_ratios': [str(r) for r in CIPHER_RATIOS],
        'ratio_tolerance': RATIO_TOLERANCE,
        'top_n_lines': 50,
        'harmonics_tested': HARMONICS_TESTED,
        'per_element': per_element,
        'results_per_h': {str(h): {k: (v if not isinstance(v, float) or math.isfinite(v) else str(v))
                                   for k, v in r.items()}
                          for h, r in results_per_h.items()},
        'n_pass': n_pass,
        'verdict': verdict,
    }
    out_path = f'{NIST_DIR}/_cipher_native_ratios.json'
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=2, default=str)
    print(f'\nWrote {out_path}')

    return verdict, results_per_h


if __name__ == '__main__':
    main()
