"""F-MADELUNG-1 Stage B7: Polarizability magnitude with R_bicone scale correction.

PRE-REGISTERED at:
  prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md

Locked at pre-reg time (DO NOT change after data inspection):
  - R_bicone proxy: n_outer = max principal quantum number among occupied subshells
    (clearly tagged TEMPORARY PROXY pending cipher v13 implementation;
     proxy is Pauli-derived calibration, not cipher vocabulary;
     see [[feedback_cipher_native_vocabulary_no_pauli_imports]])
  - Correction formula: corrected_score = n_cipher_harmonics * sqrt(n_outer)
    physically justified: gain-curve width scales as eigenfrequency ~ 1/R for
    spherical-cavity standing-wave; band-integrated polarizability response
    scales as sqrt(R)
  - Spearman rho >= 0.60 VALIDATED; 0.40 < rho < 0.60 INTERMEDIATE;
    rho <= 0.40 HONEST_NEGATIVE; rho < 0.20 ANTI-DIRECTION
  - Permutation seed 20260519, 10000 permutations
  - Baseline from F-PHOT-2 P3 (finding 88): rho = 0.4007

Per [[feedback_cipher_no_corrections]]: if pre-registered formula fails, verdict
is HONEST_NEG; do NOT formula-shop. Class-by-class breakdown and lanthanide /
alkali subsets are descriptive only (not verdict-bearing).

Data:
  - data/atomic_polarizability/_table.csv (86 rows, F-PHOT-2 finding 88)
  - analyses/elements/<Z:03d>_<Sym>/summary.json (filled_subshells -> n_outer)
"""
import os
import sys
import csv
import json
import math
import random
from collections import defaultdict
from datetime import datetime

random.seed(20260519)

ROOT = '/root/rhetroiluso/prometheus_research_group/geometric_wave_compute'
EL_DIR = f'{ROOT}/analyses/elements'
DATA_CSV = f'{ROOT}/data/atomic_polarizability/_table.csv'
OUT_DIR = f'{ROOT}/analyses/f_madelung_1_stage_b7'
os.makedirs(OUT_DIR, exist_ok=True)

# ----------------------------------------------------------------------
# Logging
# ----------------------------------------------------------------------
log_lines = []
def log(msg):
    line = f'[{datetime.utcnow().isoformat()}Z] {msg}'
    log_lines.append(line)
    print(line)

log('F-MADELUNG-1 Stage B7 polarizability correction — start')
log(f'seed=20260519')
log(f'data csv: {DATA_CSV}')
log(f'elements dir: {EL_DIR}')
log(f'out dir: {OUT_DIR}')

# ----------------------------------------------------------------------
# Symbol map (must match analyses/elements/<Z:03d>_<Sym>/ naming)
# ----------------------------------------------------------------------
SYMS = ['H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar',
        'K','Ca','Sc','Ti','V','Cr','Mn','Fe','Co','Ni','Cu','Zn','Ga','Ge','As','Se','Br','Kr',
        'Rb','Sr','Y','Zr','Nb','Mo','Tc','Ru','Rh','Pd','Ag','Cd','In','Sn','Sb','Te','I','Xe',
        'Cs','Ba','La','Ce','Pr','Nd','Pm','Sm','Eu','Gd','Tb','Dy','Ho','Er','Tm','Yb','Lu',
        'Hf','Ta','W','Re','Os','Ir','Pt','Au','Hg','Tl','Pb','Bi','Po','At','Rn']

def symbol_for(Z):
    return SYMS[Z-1]

# ----------------------------------------------------------------------
# n_outer derivation (R_bicone PROXY — Pauli-derived calibration, clearly tagged)
# ----------------------------------------------------------------------
def n_outer_for(Z):
    """Return n_outer = max principal quantum number among occupied subshells.

    R_bicone PROXY — Pauli-derived calibration, not cipher vocabulary.
    Per [[feedback_cipher_native_vocabulary_no_pauli_imports]]: clearly tagged.
    """
    sym = symbol_for(Z)
    p = f'{EL_DIR}/{Z:03d}_{sym}/summary.json'
    s = json.load(open(p))
    occupied = [ss for ss in s['filled_subshells'] if ss['occupancy'] > 0]
    return max(int(ss['subshell'][0]) for ss in occupied)


# ----------------------------------------------------------------------
# Spearman + permutation (reused from F-PHOT-2 script; same algorithm,
# mid-rank for ties; permutation seed 20260519 per pre-reg)
# ----------------------------------------------------------------------
def spearman_rho(xs, ys):
    n = len(xs)
    if n == 0:
        return 0.0
    def ranks(vals):
        idx = sorted(range(n), key=lambda i: vals[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[idx[j+1]] == vals[idx[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j+1):
                r[idx[k]] = avg
            i = j + 1
        return r
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx)/n, sum(ry)/n
    num = sum((rx[i]-mx) * (ry[i]-my) for i in range(n))
    den = math.sqrt(sum((rx[i]-mx)**2 for i in range(n)) * sum((ry[i]-my)**2 for i in range(n)))
    return num / den if den > 0 else 0.0


def spearman_perm_p(rho_obs, xs, ys, n_perm=10000, seed=20260519):
    """Permutation null on (xs, ys) -> rho. Two-sided p.

    Per pre-reg: shuffle y-ranks against x-ranks; reuse exact same data points.
    Implementation: build ranks of xs and ys once, then permute the y-rank order.
    """
    n = len(xs)
    def ranks(vals):
        idx = sorted(range(n), key=lambda i: vals[i])
        r = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[idx[j+1]] == vals[idx[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j+1):
                r[idx[k]] = avg
            i = j + 1
        return r
    rx = ranks(xs)
    ry = ranks(ys)
    mx = sum(rx) / n
    my = sum(ry) / n
    sx = sum((rx[i]-mx)**2 for i in range(n))
    sy_const = sum((ry[i]-my)**2 for i in range(n))  # invariant under permutation
    den = math.sqrt(sx * sy_const) if sx > 0 and sy_const > 0 else 0.0
    if den == 0:
        return 1.0
    null = []
    rng = random.Random(seed)
    for _ in range(n_perm):
        shuf = ry[:]
        rng.shuffle(shuf)
        num = sum((rx[i]-mx) * (shuf[i]-my) for i in range(n))
        null.append(num / den)
    # two-sided p: count |rnull| >= |rho_obs|
    abs_obs = abs(rho_obs)
    cnt = sum(1 for r in null if abs(r) >= abs_obs)
    return cnt / n_perm


# ----------------------------------------------------------------------
# Load F-PHOT-2 P3 data
# ----------------------------------------------------------------------
log('loading F-PHOT-2 P3 data table')
rows = []
with open(DATA_CSV) as f:
    rdr = csv.DictReader(f)
    for r in rdr:
        rows.append({
            'Z': int(r['Z']),
            'symbol': r['symbol'],
            'period': int(r['period']),
            'block': r['block'],
            'cipher_class_str': r['cipher_class_str'],
            'n_cipher_harmonics': int(r['n_cipher_harmonics']),
            'alpha_au': float(r['alpha_au']),
            'log_alpha': float(r['log_alpha']),
            'ground_J': float(r['ground_J']),
            'anisotropy_class': r['anisotropy_class'],
        })
log(f'loaded {len(rows)} elements')
assert len(rows) == 86, f'expected 86 rows, got {len(rows)}'

# ----------------------------------------------------------------------
# Attach n_outer (R_bicone PROXY)
# ----------------------------------------------------------------------
log('attaching n_outer (R_bicone proxy, Pauli-derived calibration)')
for r in rows:
    r['n_outer_R_bicone_proxy'] = n_outer_for(r['Z'])

# ----------------------------------------------------------------------
# Compute corrected_score per pre-registered formula
# ----------------------------------------------------------------------
log('computing corrected_score = n_cipher_harmonics * sqrt(n_outer)')
for r in rows:
    r['corrected_score'] = r['n_cipher_harmonics'] * math.sqrt(r['n_outer_R_bicone_proxy'])

# ----------------------------------------------------------------------
# Main statistic: Spearman rho between corrected_score and log_alpha
# ----------------------------------------------------------------------
xs_corr = [r['corrected_score'] for r in rows]
ys = [r['log_alpha'] for r in rows]
rho_corr = spearman_rho(xs_corr, ys)
log(f'rho_corrected = {rho_corr:.6f}')

p_corr = spearman_perm_p(rho_corr, xs_corr, ys, n_perm=10000, seed=20260519)
log(f'permutation p (two-sided, 10000 shuffles, seed 20260519) = {p_corr:.6f}')

# Also recompute baseline (cipher-only) for sanity
xs_baseline = [r['n_cipher_harmonics'] for r in rows]
rho_baseline = spearman_rho(xs_baseline, ys)
log(f'rho_baseline (cipher-only, sanity check vs finding 88 = 0.4007) = {rho_baseline:.6f}')

# And n_outer-only Spearman (descriptive — how much of the signal is just scale?)
xs_scale = [r['n_outer_R_bicone_proxy'] for r in rows]
rho_scale_only = spearman_rho(xs_scale, ys)
log(f'rho_scale_only (n_outer alone) = {rho_scale_only:.6f}')

# ----------------------------------------------------------------------
# Verdict per pre-registered gates (locked)
# ----------------------------------------------------------------------
if rho_corr >= 0.60:
    verdict = 'VALIDATED'
elif rho_corr > 0.40:
    verdict = 'INTERMEDIATE'
elif rho_corr < 0.20:
    verdict = 'ANTI_DIRECTION'
else:
    verdict = 'HONEST_NEGATIVE'

log(f'VERDICT: {verdict}')

# ----------------------------------------------------------------------
# Descriptive class breakdown (NOT verdict-bearing; for two-context interp)
# ----------------------------------------------------------------------
by_cipher = defaultdict(list)
for r in rows:
    by_cipher[r['cipher_class_str']].append(r)

class_breakdown = []
for ck in sorted(by_cipher.keys(), key=lambda k: (len(k), k)):
    recs = by_cipher[ck]
    cscores = [r['corrected_score'] for r in recs]
    logs = [r['log_alpha'] for r in recs]
    n_outers = [r['n_outer_R_bicone_proxy'] for r in recs]
    # within-class Spearman: only valid if there's spread on x
    within_rho = spearman_rho(cscores, logs) if len(set(cscores)) > 1 and len(recs) >= 3 else None
    class_breakdown.append({
        'cipher_class': ck,
        'n': len(recs),
        'mean_corrected_score': sum(cscores) / len(cscores),
        'min_corrected_score': min(cscores),
        'max_corrected_score': max(cscores),
        'mean_log_alpha': sum(logs) / len(logs),
        'min_log_alpha': min(logs),
        'max_log_alpha': max(logs),
        'mean_n_outer': sum(n_outers) / len(n_outers),
        'within_class_spearman_corrected_vs_logalpha': within_rho,
    })

# Lanthanide subset (Z=58..70) — the R1 lanthanide-contraction anomaly
lan_rows = [r for r in rows if 58 <= r['Z'] <= 70]
lan_corr = [r['corrected_score'] for r in lan_rows]
lan_logs = [r['log_alpha'] for r in lan_rows]
lan_baseline = [r['n_cipher_harmonics'] for r in lan_rows]
lan_rho_corrected = spearman_rho(lan_corr, lan_logs)
lan_rho_baseline = spearman_rho(lan_baseline, lan_logs)

lan_summary = {
    'n_lanthanides': len(lan_rows),
    'Z_range': [58, 70],
    'rho_baseline_within_lanthanides': lan_rho_baseline,
    'rho_corrected_within_lanthanides': lan_rho_corrected,
    'note': ('Within lanthanide subset, ALL elements have cipher_class={2,3,5,7} '
             '(n_cipher_harmonics=4) AND ALL have n_outer=6 (period 6). '
             'corrected_score is constant within the subset, so the within-class '
             'Spearman is degenerate. This is the structural problem the test '
             'is surfacing: R_bicone proxy=n_outer cannot capture the '
             'lanthanide-contraction effect because n_outer is the same '
             'across all lanthanides.'),
}

# Alkali subset (Z = 3, 11, 19, 37, 55) — these are the "large polarizability" anchors
alk_Z = [3, 11, 19, 37, 55]
alk_rows = [r for r in rows if r['Z'] in alk_Z]
alk_corr = [r['corrected_score'] for r in alk_rows]
alk_logs = [r['log_alpha'] for r in alk_rows]
alk_baseline = [r['n_cipher_harmonics'] for r in alk_rows]
alk_rho_corrected = spearman_rho(alk_corr, alk_logs)
alk_rho_baseline = spearman_rho(alk_baseline, alk_logs)

alk_summary = {
    'n_alkalis': len(alk_rows),
    'Z': alk_Z,
    'rho_baseline_within_alkalis': alk_rho_baseline,
    'rho_corrected_within_alkalis': alk_rho_corrected,
    'detail': [
        {'Z': r['Z'], 'symbol': r['symbol'], 'n_cipher_harmonics': r['n_cipher_harmonics'],
         'n_outer': r['n_outer_R_bicone_proxy'], 'corrected_score': r['corrected_score'],
         'alpha_au': r['alpha_au'], 'log_alpha': r['log_alpha']}
        for r in sorted(alk_rows, key=lambda x: x['Z'])
    ],
}

# Within-period sub-tests (descriptive; F-PHOT-2 finding 88 limitation #4 mentioned
# this as a follow-up). Periods 4, 5, 6 are the most informative.
within_period = {}
for period in [2, 3, 4, 5, 6]:
    pr = [r for r in rows if r['period'] == period]
    if len(pr) < 5:
        continue
    xs_b = [r['n_cipher_harmonics'] for r in pr]
    xs_c = [r['corrected_score'] for r in pr]
    ys_p = [r['log_alpha'] for r in pr]
    # within a period n_outer may vary (d-block has n_outer != period sometimes)
    within_period[period] = {
        'n': len(pr),
        'rho_baseline': spearman_rho(xs_b, ys_p),
        'rho_corrected': spearman_rho(xs_c, ys_p),
        'n_outer_unique': sorted(set(r['n_outer_R_bicone_proxy'] for r in pr)),
    }

# ----------------------------------------------------------------------
# Write outputs
# ----------------------------------------------------------------------
per_element = [{
    'Z': r['Z'], 'symbol': r['symbol'], 'period': r['period'], 'block': r['block'],
    'cipher_class_str': r['cipher_class_str'],
    'n_cipher_harmonics': r['n_cipher_harmonics'],
    'n_outer_R_bicone_proxy': r['n_outer_R_bicone_proxy'],
    'corrected_score': r['corrected_score'],
    'alpha_au': r['alpha_au'],
    'log_alpha': r['log_alpha'],
} for r in rows]

with open(f'{OUT_DIR}/per_element_corrected.json', 'w') as f:
    json.dump(per_element, f, indent=2)
log(f'wrote {OUT_DIR}/per_element_corrected.json')

summary = {
    'test': 'F-MADELUNG-1 Stage B7 polarizability correction',
    'pre_registered_at': 'prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md',
    'date': '2026-05-19',
    'seed': 20260519,
    'n_elements': len(rows),
    'data_source': ('F-PHOT-2 P3 corpus: Schwerdtfeger & Nagle 2019 Mol. Phys. 117:1200, '
                    'DOI 10.1080/00268976.2018.1535143; values in atomic units. '
                    '86 elements Z=1..86.'),
    'R_bicone_proxy': {
        'name': 'n_outer',
        'definition': "max principal quantum number among occupied subshells, from analyses/elements/<Z:03d>_<Sym>/summary.json filled_subshells",
        'tag': 'TEMPORARY PROXY pending cipher v13 K_ladder_position implementation; Pauli-derived calibration, NOT cipher vocabulary',
        'discipline_ref': '[[feedback_cipher_native_vocabulary_no_pauli_imports]]',
        'range_in_dataset': [min(r['n_outer_R_bicone_proxy'] for r in rows),
                             max(r['n_outer_R_bicone_proxy'] for r in rows)],
    },
    'correction_formula': {
        'expression': 'corrected_score = n_cipher_harmonics * sqrt(n_outer)',
        'physical_justification': ('Gain-curve width scales as eigenfrequency ~ 1/R for '
                                   'spherical-cavity standing-wave; band-integrated '
                                   'polarizability response scales as sqrt(R); preserves '
                                   'cipher v12.5 complexity term as multiplicative factor.'),
        'pre_reg_lock_ref': '[[feedback_cipher_no_corrections]]',
    },
    'verdict_gates_locked': {
        'VALIDATED': 'rho >= 0.60',
        'INTERMEDIATE': '0.40 < rho < 0.60',
        'HONEST_NEGATIVE': 'rho <= 0.40',
        'ANTI_DIRECTION': 'rho < 0.20',
        'baseline_rho_from_finding_88': 0.4007,
    },
    'results': {
        'rho_corrected': rho_corr,
        'permutation_p_two_sided': p_corr,
        'rho_baseline_cipher_only_recomputed': rho_baseline,
        'rho_scale_only_n_outer': rho_scale_only,
        'delta_rho_corrected_minus_baseline': rho_corr - rho_baseline,
    },
    'verdict': verdict,
    'class_breakdown_descriptive': class_breakdown,
    'lanthanide_subset_descriptive': lan_summary,
    'alkali_subset_descriptive': alk_summary,
    'within_period_descriptive': within_period,
    'discipline_notes': {
        'no_formula_shopping': 'Pre-registered ONE formula (sqrt weighting). If failed, verdict stands; alternative formulas are limitation / follow-up only.',
        'proxy_clearly_tagged': 'n_outer is R_bicone_proxy, Pauli-derived calibration, not cipher v13 vocabulary. Per [[feedback_cipher_native_vocabulary_no_pauli_imports]].',
        'descriptive_subsets_not_verdict_bearing': 'Class breakdown, lanthanide, alkali, within-period are descriptive only; the verdict is the n=86 rho.',
    },
}
with open(f'{OUT_DIR}/summary.json', 'w') as f:
    json.dump(summary, f, indent=2)
log(f'wrote {OUT_DIR}/summary.json')

# Write run log
with open(f'{OUT_DIR}/run.log', 'w') as f:
    f.write('\n'.join(log_lines) + '\n')
print(f'wrote {OUT_DIR}/run.log')

# ----------------------------------------------------------------------
# Console summary
# ----------------------------------------------------------------------
print()
print('=' * 70)
print(f'F-MADELUNG-1 Stage B7 verdict: {verdict}')
print('=' * 70)
print(f'  rho_corrected = {rho_corr:.4f}  (p_perm = {p_corr:.4g}, n=86, seed=20260519)')
print(f'  rho_baseline  = {rho_baseline:.4f}  (cipher-only, finding 88 = 0.4007)')
print(f'  rho_scale_only = {rho_scale_only:.4f}  (n_outer alone — descriptive)')
print(f'  delta vs baseline: {rho_corr - rho_baseline:+.4f}')
print()
print('Class breakdown (descriptive):')
for cb in class_breakdown:
    wr = cb['within_class_spearman_corrected_vs_logalpha']
    wr_s = f'{wr:.3f}' if wr is not None else 'n/a'
    print(f"  {cb['cipher_class']:>13}  n={cb['n']:>2}  "
          f"mean_corr={cb['mean_corrected_score']:.2f}  "
          f"mean_log_a={cb['mean_log_alpha']:.2f}  "
          f"within_rho={wr_s}")
print()
print(f"Lanthanide subset (Z=58..70, n={lan_summary['n_lanthanides']}):")
print(f"  rho_baseline_within = {lan_summary['rho_baseline_within_lanthanides']:.4f}")
print(f"  rho_corrected_within = {lan_summary['rho_corrected_within_lanthanides']:.4f}")
print(f"  -> {lan_summary['note']}")
print()
print(f"Alkali subset (Z=3,11,19,37,55, n={alk_summary['n_alkalis']}):")
print(f"  rho_baseline_within = {alk_summary['rho_baseline_within_alkalis']:.4f}")
print(f"  rho_corrected_within = {alk_summary['rho_corrected_within_alkalis']:.4f}")
print()
print('Within-period (descriptive):')
for period, wp in sorted(within_period.items()):
    print(f"  period {period}: n={wp['n']:>2}  rho_base={wp['rho_baseline']:+.3f}  "
          f"rho_corr={wp['rho_corrected']:+.3f}  n_outer_unique={wp['n_outer_unique']}")
