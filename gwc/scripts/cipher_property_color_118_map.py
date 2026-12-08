#!/usr/bin/env python3
"""Cipher property-color descriptive map — 118 elements x 3 properties.

User request 2026-05-18 (Jonathan Shelton, greenlit). This is a
PRE-TEST DESCRIPTIVE ANALYSIS, not a corrections/predictive test. Per
[[feedback_cipher_no_corrections]] we do NOT impose corrections on the
cipher here — we surface cluster structure visible in the published data.
Per [[feedback_cipher_native_language_in_tests]] we partition by cipher
class (cipher's native partition); we do NOT control for period/block.

Three panels:
  (a) cipher class vs electrical conductivity (sigma at 293 K, S/m)
  (b) cipher class vs magnetic moment per atom (mu_B)
  (c) cipher class vs superconducting Tc (K) at ambient pressure

Pre-registered (locked BEFORE plotting / running statistics) verdict gates
per panel using a non-parametric test of cipher class -> property bucket:
  VISIBLE-STRUCTURE  : Kruskal-Wallis or chi-square p < 0.01
  WEAK-STRUCTURE     : 0.01 <= p < 0.05
  CLEAN-NULL         : p >= 0.05

Three pre-registered descriptive hypotheses (none of these are corrections;
each names a CLUSTER PATTERN we look for):
  H1 (conductivity): d-block cipher classes (gold) cluster around metallic
     conductivity (sigma > 1e6 S/m); p-block (green) spans semiconductor
     range; f-block (purple) clusters at moderate-conductivity rare-earth
     metals. VISIBLE if eye-test cluster vs CLEAN-NULL if uniform.
  H2 (magnetism): 4f-cipher elements (Gd, Tb, Dy, Ho) cluster at high mu
     end; 3d-cipher (Fe, Co, Ni) at intermediate mu; non-magnetic elements
     at mu approx 0 dominate by count.
  H3 (Tc): conventional BCS Tc-bearing elements live in s/p + transition
     metal classes; lanthanides + actinides are mostly Tc=0 or
     low-Tc-under-pressure-only (excluded here). Pattern question: does
     cipher structure capture the BCS regime?

Outputs:
  analyses/cipher_property_color_118/main_3panel.png
  analyses/cipher_property_color_118/conductivity_pt.png
  analyses/cipher_property_color_118/magnetism_pt.png
  analyses/cipher_property_color_118/tc_pt.png
  analyses/cipher_property_color_118/element_property_table.csv
  analyses/cipher_property_color_118/statistics.json

Data sources (published only, no new simulations):
  - Electrical conductivity: CRC Handbook of Chemistry and Physics, 99th ed.
    (CRC Press, 2018), Table 12-41 "Electrical Resistivity of Pure Metals"
    plus elemental electrical-property compilations. Non-metallic /
    insulator values where applicable.
  - Magnetic moment: Kittel "Introduction to Solid State Physics" 8th ed.
    Table 11.1 (ferromagnetic m_s in mu_B/atom) + Stoner / Curie effective
    moments for paramagnetic lanthanides (Jensen-Mackintosh "Rare Earth
    Magnetism" 1991, Table 1.6).
  - Superconducting Tc: Webb-Marsiglio-Hirsch "Superconductivity at
    ambient pressure", Phil. Mag. 95:14 (2015); plus the Eliashberg /
    BCS textbook table (Tinkham 2004 "Introduction to Superconductivity"
    Table 2.1).
"""
from __future__ import annotations
import json
import math
import os
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# ----------------------------------------------------------------------
# Palette — geometric-library tokens (style.css)
# ----------------------------------------------------------------------
LIBRARY = {
    'bg':           '#0a0a0a',
    'bg_card':      '#141414',
    'bg_surface':   '#111111',
    'border':       '#222222',
    'border_light': '#333333',
    'text':         '#e8e8e8',
    'text_dim':     '#999999',
    'text_muted':   '#666666',
    'accent':       '#C41E3A',
    'accent_light': '#E8384F',
    'blue':         '#2c5f7c',
    'blue_light':   '#3a7fa0',
    'gold':         '#c9a84c',
    'green':        '#3a8a5c',
    'purple':       '#7c5cbf',
}
BLOCK_COLOR = {
    's': LIBRARY['blue'],
    'p': LIBRARY['green'],
    'd': LIBRARY['gold'],
    'f': LIBRARY['purple'],
}

ROOT = Path('/root/rhetroiluso/prometheus_research_group/geometric_wave_compute')
EL_DIR = ROOT / 'analyses' / 'elements'
OUT_DIR = ROOT / 'analyses' / 'cipher_property_color_118'
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------
# Electrical conductivity at 293 K (S/m). For metals: 1/rho with rho from
# CRC Handbook 99th ed. Table 12-41. For non-metals: order-of-magnitude
# tabulated values from Kittel + CRC. Predicted/unmeasured elements left
# absent (treated NaN). Where multiple allotropes exist (e.g. C: graphite
# parallel/diamond) we use the most common bulk form noted in CRC.
# ----------------------------------------------------------------------
# Values in S/m. Sources cited in summary doc.
CONDUCTIVITY = {
    1: 1e-3,   # H (estimate, gas at STP; metallic-H not relevant)
    2: 1e-15,  # He (insulator gas)
    3: 1.08e7, # Li
    4: 2.5e7,  # Be
    5: 1e-12,  # B (semiconductor, ~1e-12 S/cm at RT)
    6: 1e5,    # C graphite in-plane (~3e5); pyrolytic; use 1e5 as bulk
    7: 1e-15,  # N (gas)
    8: 1e-15,  # O (gas)
    9: 1e-15,  # F (gas)
    10: 1e-15, # Ne (gas)
    11: 2.1e7, # Na
    12: 2.27e7, # Mg
    13: 3.77e7, # Al
    14: 4.35e-4, # Si (intrinsic semicond)
    15: 1e-9,  # P (white P)
    16: 5e-16, # S
    17: 1e-7,  # Cl (gas)
    18: 1e-15, # Ar (gas)
    19: 1.39e7, # K
    20: 2.98e7, # Ca
    21: 1.77e6, # Sc
    22: 2.5e6, # Ti
    23: 5.0e6, # V
    24: 7.9e6, # Cr
    25: 6.94e5, # Mn (alpha-Mn poor conductor for a metal)
    26: 1.0e7, # Fe
    27: 1.72e7, # Co
    28: 1.43e7, # Ni
    29: 5.96e7, # Cu
    30: 1.69e7, # Zn
    31: 7.1e6, # Ga
    32: 2.1e3, # Ge (semicond; intrinsic)
    33: 3.45e6, # As
    34: 1e-12, # Se (semicond)
    35: 1e-12, # Br (liquid)
    36: 1e-15, # Kr (gas)
    37: 7.79e6, # Rb
    38: 7.41e6, # Sr
    39: 1.66e6, # Y
    40: 2.36e6, # Zr
    41: 6.71e6, # Nb
    42: 1.87e7, # Mo
    43: 5e6,   # Tc (radioactive; estimate)
    44: 1.41e7, # Ru
    45: 2.34e7, # Rh
    46: 9.5e6, # Pd
    47: 6.30e7, # Ag (highest in periodic table)
    48: 1.46e7, # Cd
    49: 1.16e7, # In
    50: 9.17e6, # Sn (white)
    51: 2.6e6, # Sb
    52: 1.0e2, # Te (semicond)
    53: 1e-7,  # I (solid)
    54: 1e-15, # Xe (gas)
    55: 5.0e6, # Cs
    56: 2.94e6, # Ba
    57: 1.63e6, # La
    58: 1.41e6, # Ce
    59: 1.41e6, # Pr
    60: 1.57e6, # Nd
    61: 1.5e6, # Pm (radioactive; estimate)
    62: 1.12e6, # Sm
    63: 1.12e6, # Eu
    64: 7.69e5, # Gd
    65: 8.89e5, # Tb
    66: 1.08e6, # Dy
    67: 1.24e6, # Ho
    68: 1.17e6, # Er
    69: 1.5e6, # Tm
    70: 3.51e6, # Yb
    71: 1.85e6, # Lu
    72: 3.33e6, # Hf
    73: 7.61e6, # Ta
    74: 1.89e7, # W
    75: 5.42e6, # Re
    76: 1.23e7, # Os
    77: 1.97e7, # Ir
    78: 9.43e6, # Pt
    79: 4.10e7, # Au
    80: 1.04e6, # Hg (liquid)
    81: 6.17e6, # Tl
    82: 4.81e6, # Pb
    83: 7.69e5, # Bi
    84: 2.5e6, # Po (estimate)
    85: None,  # At
    86: 1e-15, # Rn (gas, radioactive)
    87: 3.0e6, # Fr (estimate from alkali trend)
    88: 1e6,   # Ra (estimate)
    89: 2.7e6, # Ac
    90: 6.67e6, # Th
    91: 5.6e6, # Pa
    92: 3.6e6, # U
    93: 7.0e5, # Np
    94: 6.7e5, # Pu
    95: 2e5,  # Am
    96: 2e5,  # Cm
    # Bk..Og: experimental data sparse / not measured at bulk scale
}

# ----------------------------------------------------------------------
# Magnetic moment per atom (mu_B). For ferromagnets at saturation, m_s.
# For Curie-paramagnetic lanthanides, mu_eff = g sqrt(J(J+1)). For all
# other elements with no significant ordered moment, set to 0.0 (these
# include diamagnetic and weak-Pauli-paramagnetic metals; not all
# strictly zero but << 1 mu_B/atom).
#
# Sources:
#   Kittel ISSP 8th ed. Table 11.1 (Fe, Co, Ni, Gd at saturation)
#   Jensen-Mackintosh 1991 Table 1.6 (rare-earth mu_eff)
#   Buschow-de Boer 2003 "Physics of Magnetism and Magnetic Materials"
# ----------------------------------------------------------------------
MAGNETIC_MOMENT = {
    # Ferromagnetic saturation moments (mu_B/atom)
    26: 2.22,  # Fe
    27: 1.72,  # Co
    28: 0.606, # Ni
    64: 7.63,  # Gd (ferromagnet below 292 K)
    # Heavy rare-earth ordered moments (per Jensen-Mackintosh ferromagnetic / helimag below T_N)
    65: 9.34,  # Tb
    66: 10.20, # Dy
    67: 10.34, # Ho
    68: 8.0,   # Er
    69: 3.4,   # Tm (helical)
    # Light rare-earth mu_eff (Curie paramagnetic above ordering)
    58: 2.54,  # Ce
    59: 3.58,  # Pr
    60: 3.62,  # Nd
    61: 2.7,   # Pm (estimate; radioactive)
    62: 0.84,  # Sm (Van Vleck case; small)
    63: 7.94,  # Eu (J=7/2)
    70: 4.5,   # Yb (mostly nonmagnetic; some Yb compounds carry moment)
    # 3d transition paramagnets with significant local moment
    24: 3.5,   # Cr (antiferromagnet, mu approx)
    25: 5.0,   # Mn (alpha-Mn complex AFM, local moment large)
    # 4d/5d transition: small Pauli para -> set 0 (Pd anomaly handled below)
    # 5f actinide moments
    92: 1.0,   # U (alpha-U, modest)
    93: 3.0,   # Np
    94: 0.0,   # Pu (alpha-Pu nominally non-magnetic in delta phase due to fluctuations)
    95: 6.0,   # Am (small mu, but report from texts)
    # Pd Stoner-near-ferromagnet
    46: 0.0,   # Pd (Pauli para enhanced; m_s = 0)
    # All else: 0.0 default (Pauli paramagnets, diamagnets, closed-shell)
}

# ----------------------------------------------------------------------
# Superconducting Tc at ambient pressure (K). Elements with no measured
# ambient-pressure SC: NaN. Elements only SC under high pressure: also
# excluded from this pass (per pre-reg, this is ambient-pressure only).
# Source: Webb-Marsiglio-Hirsch 2015 Table 1; Tinkham 2004 Table 2.1.
# ----------------------------------------------------------------------
TC_AMBIENT = {
    4: 0.026,  # Be
    13: 1.18,  # Al
    22: 0.40,  # Ti
    23: 5.40,  # V
    30: 0.85,  # Zn
    31: 1.083, # Ga
    40: 0.546, # Zr
    41: 9.25,  # Nb (highest elemental Tc at ambient)
    42: 0.92,  # Mo
    43: 7.80,  # Tc
    44: 0.49,  # Ru
    48: 0.517, # Cd
    49: 3.41,  # In
    50: 3.72,  # Sn
    57: 6.00,  # La (high-T allotrope)
    71: 0.10,  # Lu
    72: 0.128, # Hf
    73: 4.483, # Ta
    74: 0.0154, # W
    75: 1.70,  # Re
    76: 0.66,  # Os
    77: 0.11,  # Ir
    80: 4.154, # Hg
    81: 2.39,  # Tl
    82: 7.193, # Pb
    90: 1.37,  # Th
    91: 1.40,  # Pa
    92: 0.20,  # U (alpha-U)
}

# ----------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------
def load_element(z: int) -> dict | None:
    """Load summary.json for atomic number z; None if missing."""
    folders = list(EL_DIR.glob(f'{z:03d}_*'))
    if not folders:
        return None
    f = folders[0] / 'summary.json'
    if not f.exists():
        return None
    with open(f) as fh:
        return json.load(fh)


def cipher_class_label(cipher: list[int]) -> str:
    """Canonical label like {2,3,5,7}."""
    return '{' + ','.join(str(x) for x in sorted(cipher)) + '}'


# Spearman / Kruskal / chi-square: implement without scipy dependency to
# match the lighter-touch convention used in f_phot_2.
def rank(values: list[float]) -> list[float]:
    """Mid-rank for ties."""
    n = len(values)
    idx = sorted(range(n), key=lambda i: values[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and values[idx[j + 1]] == values[idx[i]]:
            j += 1
        mid = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[idx[k]] = mid
        i = j + 1
    return out


def kruskal_wallis(groups: list[list[float]]) -> tuple[float, float]:
    """Kruskal-Wallis H test. Returns (H, p-value approx using chi-sq, df=k-1).
    p computed via Wilson-Hilferty chi-square approximation (no scipy).
    """
    all_vals = []
    group_ids = []
    for i, g in enumerate(groups):
        for v in g:
            all_vals.append(v)
            group_ids.append(i)
    n = len(all_vals)
    k = len(groups)
    if k < 2 or n < 3:
        return float('nan'), float('nan')
    ranks = rank(all_vals)
    rsum = [0.0] * k
    for i, gid in enumerate(group_ids):
        rsum[gid] += ranks[i]
    H = 0.0
    for j in range(k):
        nj = len(groups[j])
        if nj == 0:
            continue
        H += (rsum[j] ** 2) / nj
    H = 12.0 / (n * (n + 1)) * H - 3.0 * (n + 1)
    # Wilson-Hilferty: ((H/df)**(1/3) - (1 - 2/(9*df))) / sqrt(2/(9*df)) ~ N(0,1)
    df = k - 1
    a = (H / df) ** (1.0 / 3.0)
    b = 1.0 - 2.0 / (9.0 * df)
    c = math.sqrt(2.0 / (9.0 * df))
    z = (a - b) / c
    # Upper-tail normal -> p
    p = 0.5 * math.erfc(z / math.sqrt(2.0))
    return H, p


def chi_square(table: list[list[int]]) -> tuple[float, int, float]:
    """Chi-square test of independence. Returns (chi2, df, p)."""
    R = len(table)
    C = len(table[0])
    row_tot = [sum(table[i]) for i in range(R)]
    col_tot = [sum(table[i][j] for i in range(R)) for j in range(C)]
    n = sum(row_tot)
    chi2 = 0.0
    for i in range(R):
        for j in range(C):
            e = row_tot[i] * col_tot[j] / n if n > 0 else 0.0
            if e > 0:
                chi2 += (table[i][j] - e) ** 2 / e
    df = (R - 1) * (C - 1)
    if df <= 0:
        return chi2, df, float('nan')
    # Wilson-Hilferty
    a = (chi2 / df) ** (1.0 / 3.0)
    b = 1.0 - 2.0 / (9.0 * df)
    c = math.sqrt(2.0 / (9.0 * df))
    z = (a - b) / c
    p = 0.5 * math.erfc(z / math.sqrt(2.0))
    return chi2, df, p


# ----------------------------------------------------------------------
# Build per-element record
# ----------------------------------------------------------------------
records = []
for z in range(1, 119):
    rec_path = load_element(z)
    if rec_path is None:
        continue
    el = rec_path
    cipher = sorted(el.get('cipher_harmonics_union') or [])
    block = el.get('block')
    rec = {
        'Z': z,
        'symbol': el.get('symbol'),
        'name': el.get('name'),
        'period': el.get('period'),
        'group': el.get('group'),
        'block': block,
        'cipher_class': cipher_class_label(cipher),
        'n_cipher_harmonics': len(cipher),
        'configuration': el.get('configuration'),
        'predicted_config': el.get('configuration_predicted', False),
        'sigma_S_per_m': CONDUCTIVITY.get(z),
        'mu_per_atom_muB': MAGNETIC_MOMENT.get(z, 0.0),
        'Tc_ambient_K': TC_AMBIENT.get(z),  # None == not SC at ambient
    }
    records.append(rec)

# CSV
import csv
csv_path = OUT_DIR / 'element_property_table.csv'
with open(csv_path, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(records[0].keys()))
    w.writeheader()
    for r in records:
        w.writerow(r)

# ----------------------------------------------------------------------
# Pre-registered statistics
# ----------------------------------------------------------------------
stats = {}

# Panel (a) conductivity: Kruskal-Wallis over cipher classes
# Use log10(sigma) for fairness across orders of magnitude. Exclude None.
classes = sorted({r['cipher_class'] for r in records})
groups_sigma = {c: [] for c in classes}
for r in records:
    if r['sigma_S_per_m'] is None or r['sigma_S_per_m'] <= 0:
        continue
    groups_sigma[r['cipher_class']].append(math.log10(r['sigma_S_per_m']))
H_sigma, p_sigma = kruskal_wallis([groups_sigma[c] for c in classes if groups_sigma[c]])

# Panel (b) magnetism: Kruskal-Wallis on |mu| (use mu, not log; zeros present)
groups_mu = {c: [] for c in classes}
for r in records:
    groups_mu[r['cipher_class']].append(abs(r['mu_per_atom_muB']))
H_mu, p_mu = kruskal_wallis([groups_mu[c] for c in classes if groups_mu[c]])

# Panel (c) Tc: chi-square on cipher class vs SC-yes/no.
# Build contingency: rows = cipher classes, cols = [SC@ambient yes, no]
table = []
class_order = sorted(classes)
for c in class_order:
    yes = sum(1 for r in records if r['cipher_class'] == c and r['Tc_ambient_K'] is not None)
    no = sum(1 for r in records if r['cipher_class'] == c and r['Tc_ambient_K'] is None)
    table.append([yes, no])
chi2_tc, df_tc, p_tc = chi_square(table)
# Also Kruskal-Wallis on Tc values within SC subset
groups_tc = {c: [] for c in classes}
for r in records:
    if r['Tc_ambient_K'] is not None:
        groups_tc[r['cipher_class']].append(r['Tc_ambient_K'])
H_tc, p_tc_kw = kruskal_wallis([groups_tc[c] for c in classes if groups_tc[c]])


def verdict(p):
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return 'INDETERMINATE'
    if p < 0.01:
        return 'VISIBLE-STRUCTURE'
    if p < 0.05:
        return 'WEAK-STRUCTURE'
    return 'CLEAN-NULL'


stats['n_elements_total'] = len(records)
stats['cipher_classes'] = {c: sum(1 for r in records if r['cipher_class'] == c) for c in classes}
stats['conductivity'] = {
    'n_with_data': sum(1 for r in records if r['sigma_S_per_m'] is not None and r['sigma_S_per_m'] > 0),
    'test': 'Kruskal-Wallis on log10(sigma) across cipher classes',
    'H': H_sigma,
    'p_approx': p_sigma,
    'verdict': verdict(p_sigma),
    'group_medians_log10': {c: (sorted(groups_sigma[c])[len(groups_sigma[c]) // 2]
                                if groups_sigma[c] else None) for c in classes},
    'group_n': {c: len(groups_sigma[c]) for c in classes},
}
stats['magnetism'] = {
    'n_elements': len(records),
    'test': 'Kruskal-Wallis on |mu_per_atom_muB| across cipher classes',
    'H': H_mu,
    'p_approx': p_mu,
    'verdict': verdict(p_mu),
    'group_max_mu': {c: (max(groups_mu[c]) if groups_mu[c] else None) for c in classes},
    'group_n': {c: len(groups_mu[c]) for c in classes},
}
stats['superconductivity_categorical'] = {
    'test': 'Chi-square independence: cipher class vs SC@ambient yes/no',
    'table': dict(zip(class_order, table)),
    'chi2': chi2_tc,
    'df': df_tc,
    'p_approx': p_tc,
    'verdict': verdict(p_tc),
}
stats['superconductivity_tc_continuous'] = {
    'note': 'Within-SC subset only; Kruskal-Wallis on Tc across cipher classes',
    'n_SC_elements': sum(1 for r in records if r['Tc_ambient_K'] is not None),
    'H': H_tc,
    'p_approx': p_tc_kw,
    'verdict': verdict(p_tc_kw),
    'group_median_Tc': {c: (sorted(groups_tc[c])[len(groups_tc[c]) // 2]
                            if groups_tc[c] else None) for c in classes},
}

with open(OUT_DIR / 'statistics.json', 'w') as fh:
    json.dump(stats, fh, indent=2, default=str)

# ----------------------------------------------------------------------
# Build main 3-panel figure
# ----------------------------------------------------------------------
plt.rcParams['font.family'] = 'sans-serif'

fig = plt.figure(figsize=(18, 6), dpi=200, facecolor=LIBRARY['bg'])
gs = fig.add_gridspec(1, 3, wspace=0.32, left=0.06, right=0.98, top=0.86, bottom=0.18)

# Map cipher class -> jitter x position
class_x = {c: i for i, c in enumerate(class_order)}
np.random.seed(20260518)


def jitter(n, w=0.30):
    return (np.random.rand(n) - 0.5) * w


def style_axis(ax, title, ylab):
    ax.set_facecolor(LIBRARY['bg_card'])
    for spine in ax.spines.values():
        spine.set_color(LIBRARY['border_light'])
    ax.tick_params(colors=LIBRARY['text_dim'], labelsize=9)
    ax.set_title(title, color=LIBRARY['text'], fontsize=12, pad=10)
    ax.set_ylabel(ylab, color=LIBRARY['text'], fontsize=10)
    ax.set_xticks(list(class_x.values()))
    ax.set_xticklabels(list(class_x.keys()), color=LIBRARY['text'], fontsize=9, rotation=0)
    ax.set_xlabel('cipher class (subshell union)', color=LIBRARY['text_dim'], fontsize=9)
    ax.grid(True, axis='y', color=LIBRARY['border'], lw=0.5, alpha=0.5)


# Panel A: conductivity
axA = fig.add_subplot(gs[0, 0])
style_axis(axA, '(a) electrical conductivity', r'$\log_{10}\,\sigma$ [S/m]')
for r in records:
    if r['sigma_S_per_m'] is None or r['sigma_S_per_m'] <= 0:
        continue
    x = class_x[r['cipher_class']] + jitter(1)[0]
    y = math.log10(r['sigma_S_per_m'])
    axA.scatter(x, y, s=22, c=BLOCK_COLOR[r['block']], edgecolors=LIBRARY['border_light'],
                linewidths=0.4, alpha=0.92, zorder=3)
    # Label callouts
    if r['symbol'] in ('Ag', 'Cu', 'Au', 'Fe', 'Si', 'C', 'Gd', 'U', 'Hg', 'Pb'):
        axA.annotate(r['symbol'], (x, y), xytext=(4, 3), textcoords='offset points',
                     color=LIBRARY['text'], fontsize=7.5)
# Medians per class
for c in class_order:
    if groups_sigma[c]:
        med = sorted(groups_sigma[c])[len(groups_sigma[c]) // 2]
        axA.plot([class_x[c] - 0.18, class_x[c] + 0.18], [med, med],
                 color=LIBRARY['accent_light'], lw=1.8, alpha=0.85, zorder=5)
axA.text(0.02, 0.97, f"KW H = {H_sigma:.2f},  p $\\approx$ {p_sigma:.3g}\n[{verdict(p_sigma)}]",
         transform=axA.transAxes, color=LIBRARY['accent_light'], fontsize=8.5, va='top',
         bbox=dict(facecolor=LIBRARY['bg_surface'], edgecolor=LIBRARY['border_light'], pad=4))

# Panel B: magnetism (use linear; cap to keep visible)
axB = fig.add_subplot(gs[0, 1])
style_axis(axB, '(b) atomic magnetic moment', r'$|\mu|$ [$\mu_B$/atom]')
for r in records:
    x = class_x[r['cipher_class']] + jitter(1)[0]
    y = abs(r['mu_per_atom_muB'])
    axB.scatter(x, y, s=22, c=BLOCK_COLOR[r['block']], edgecolors=LIBRARY['border_light'],
                linewidths=0.4, alpha=0.92, zorder=3)
    if r['symbol'] in ('Fe', 'Co', 'Ni', 'Gd', 'Tb', 'Dy', 'Ho', 'Eu', 'Mn', 'Cr', 'U', 'Np'):
        axB.annotate(r['symbol'], (x, y), xytext=(4, 3), textcoords='offset points',
                     color=LIBRARY['text'], fontsize=7.5)
for c in class_order:
    g = groups_mu[c]
    if g:
        med = sorted(g)[len(g) // 2]
        axB.plot([class_x[c] - 0.18, class_x[c] + 0.18], [med, med],
                 color=LIBRARY['accent_light'], lw=1.8, alpha=0.85, zorder=5)
axB.text(0.02, 0.97, f"KW H = {H_mu:.2f},  p $\\approx$ {p_mu:.3g}\n[{verdict(p_mu)}]",
         transform=axB.transAxes, color=LIBRARY['accent_light'], fontsize=8.5, va='top',
         bbox=dict(facecolor=LIBRARY['bg_surface'], edgecolor=LIBRARY['border_light'], pad=4))

# Panel C: Tc (continuous + categorical badge)
axC = fig.add_subplot(gs[0, 2])
style_axis(axC, '(c) superconducting $T_c$ (ambient)', r'$T_c$ [K]')
# Non-SC elements at y=0 baseline (semi-transparent)
for r in records:
    x = class_x[r['cipher_class']] + jitter(1)[0]
    if r['Tc_ambient_K'] is None:
        axC.scatter(x, 0, s=14, c=BLOCK_COLOR[r['block']], edgecolors='none',
                    alpha=0.25, zorder=2)
    else:
        axC.scatter(x, r['Tc_ambient_K'], s=28, c=BLOCK_COLOR[r['block']],
                    edgecolors=LIBRARY['accent'], linewidths=0.6, alpha=0.95, zorder=4)
        if r['Tc_ambient_K'] > 2.0:
            axC.annotate(r['symbol'], (x, r['Tc_ambient_K']), xytext=(4, 3),
                         textcoords='offset points', color=LIBRARY['text'], fontsize=7.5)
axC.text(0.02, 0.97,
         f"$\\chi^2$ = {chi2_tc:.2f}, p $\\approx$ {p_tc:.3g}\n[{verdict(p_tc)}] (SC y/n)\n"
         f"KW Tc | SC: p $\\approx$ {p_tc_kw:.3g}",
         transform=axC.transAxes, color=LIBRARY['accent_light'], fontsize=8.5, va='top',
         bbox=dict(facecolor=LIBRARY['bg_surface'], edgecolor=LIBRARY['border_light'], pad=4))

# Suptitle + legend
fig.suptitle('Cipher property-color map — 118 elements (descriptive, pre-test)',
             color=LIBRARY['text'], fontsize=14, y=0.97)

# Legend across blocks
from matplotlib.lines import Line2D
handles = [Line2D([0], [0], marker='o', linestyle='', color=BLOCK_COLOR[b],
                  markeredgecolor=LIBRARY['border_light'], markersize=7,
                  label=f'{b}-block')
           for b in ('s', 'p', 'd', 'f')]
handles.append(Line2D([0], [0], color=LIBRARY['accent_light'], lw=2, label='class median'))
leg = fig.legend(handles=handles, ncol=5, loc='lower center', frameon=False,
                 labelcolor=LIBRARY['text'], fontsize=9, bbox_to_anchor=(0.5, 0.04))

fig.savefig(OUT_DIR / 'main_3panel.png', dpi=300, facecolor=LIBRARY['bg'])
plt.close(fig)


# ----------------------------------------------------------------------
# Periodic-table heatmaps per property
# ----------------------------------------------------------------------
# Periodic-table layout: (period, group) -> Z
PT_LAYOUT = {}
# Standard layout (period, group), including lanthanide/actinide as periods 8,9
for r in records:
    z = r['Z']
    p = r['period']
    g = r['group']
    if g is None:
        # Lanthanide (57-71) -> period 8 (row), group from 3..17
        if 57 <= z <= 71:
            PT_LAYOUT[z] = (8, z - 57 + 3)
        elif 89 <= z <= 103:
            PT_LAYOUT[z] = (9, z - 89 + 3)
        continue
    if 57 <= z <= 71:
        PT_LAYOUT[z] = (8, z - 57 + 3)
    elif 89 <= z <= 103:
        PT_LAYOUT[z] = (9, z - 89 + 3)
    else:
        PT_LAYOUT[z] = (p, g)


def draw_pt_heatmap(prop_key, transform, label, units, out_name,
                    cmap_lo, cmap_hi, value_for_none=None):
    fig, ax = plt.subplots(figsize=(16, 8), dpi=200, facecolor=LIBRARY['bg'])
    ax.set_facecolor(LIBRARY['bg'])
    ax.set_aspect('equal')
    ax.set_xlim(0, 19)
    ax.set_ylim(10, 0)
    ax.axis('off')

    # Gather all transformed values to set range
    vals = []
    for r in records:
        v = r.get(prop_key)
        if v is None:
            continue
        try:
            tv = transform(v)
        except Exception:
            continue
        if tv is None or (isinstance(tv, float) and math.isnan(tv)):
            continue
        vals.append(tv)
    vmin = min(vals) if vals else 0
    vmax = max(vals) if vals else 1

    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        'cipher_heat', [cmap_lo, cmap_hi])

    for r in records:
        z = r['Z']
        if z not in PT_LAYOUT:
            continue
        py, px = PT_LAYOUT[z]
        v = r.get(prop_key)
        if v is None:
            color = LIBRARY['bg_surface']
            txt_color = LIBRARY['text_muted']
        else:
            try:
                tv = transform(v)
                norm = (tv - vmin) / (vmax - vmin) if vmax > vmin else 0.5
                norm = max(0.0, min(1.0, norm))
                color = cmap(norm)
                txt_color = LIBRARY['text']
            except Exception:
                color = LIBRARY['bg_surface']
                txt_color = LIBRARY['text_muted']
        rect = Rectangle((px, py), 0.92, 0.92, facecolor=color,
                         edgecolor=BLOCK_COLOR[r['block']], linewidth=1.6)
        ax.add_patch(rect)
        ax.text(px + 0.46, py + 0.32, r['symbol'], ha='center', va='center',
                color=txt_color, fontsize=8.5, fontweight='bold')
        ax.text(px + 0.46, py + 0.66, str(z), ha='center', va='center',
                color=txt_color, fontsize=6, alpha=0.7)

    # Title + legend
    ax.text(9.5, -0.4, f'Cipher property color map — {label}',
            ha='center', color=LIBRARY['text'], fontsize=14, transform=ax.transData)
    ax.text(9.5, 9.6, f'units: {units}; block-color border (s blue / p green / d gold / f purple)',
            ha='center', color=LIBRARY['text_dim'], fontsize=9, transform=ax.transData)

    # Colorbar
    cax = fig.add_axes([0.84, 0.18, 0.014, 0.66])
    sm = matplotlib.cm.ScalarMappable(cmap=cmap, norm=matplotlib.colors.Normalize(vmin, vmax))
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax)
    cb.outline.set_edgecolor(LIBRARY['border_light'])
    cax.tick_params(colors=LIBRARY['text_dim'], labelsize=8)

    fig.savefig(OUT_DIR / out_name, dpi=300, facecolor=LIBRARY['bg'], bbox_inches='tight')
    plt.close(fig)


draw_pt_heatmap('sigma_S_per_m', lambda v: math.log10(v) if v and v > 0 else None,
                'electrical conductivity', 'log10 S/m', 'conductivity_pt.png',
                LIBRARY['bg_card'], LIBRARY['gold'])
draw_pt_heatmap('mu_per_atom_muB', lambda v: v, 'atomic magnetic moment',
                'mu_B/atom', 'magnetism_pt.png',
                LIBRARY['bg_card'], LIBRARY['purple'])
draw_pt_heatmap('Tc_ambient_K', lambda v: v, 'superconducting Tc (ambient)',
                'K', 'tc_pt.png', LIBRARY['bg_card'], LIBRARY['accent_light'])


# ----------------------------------------------------------------------
# Stdout summary
# ----------------------------------------------------------------------
print('=' * 78)
print('Cipher property-color descriptive map — 118 elements')
print('=' * 78)
print(f"Total elements scored: {len(records)}")
print(f"Cipher class counts: {stats['cipher_classes']}")
print()
print('(a) conductivity (log10 sigma) KW:')
print(f"   H = {H_sigma:.3f}, p ~ {p_sigma:.4g}  ->  {verdict(p_sigma)}")
print(f"   group n = {stats['conductivity']['group_n']}")
print('(b) magnetism (|mu|) KW:')
print(f"   H = {H_mu:.3f}, p ~ {p_mu:.4g}  ->  {verdict(p_mu)}")
print('(c) superconductivity y/n chi-square:')
print(f"   chi2 = {chi2_tc:.3f}, df = {df_tc}, p ~ {p_tc:.4g}  ->  {verdict(p_tc)}")
sc_table = {class_order[i]: table[i] for i in range(len(class_order))}
print(f"   SC counts by class (yes/no): {sc_table}")
print(f"   Within-SC Tc KW: H = {H_tc:.3f}, p ~ {p_tc_kw:.4g}  ->  {verdict(p_tc_kw)}")
print()

# ----------------------------------------------------------------------
# Companion block-level analysis (descriptive, not corrections).
# Cipher class = union over filled subshells -> 88 of 118 elements collapse to
# {2,3,5,7}. Reporting the block-level partition surfaces the qualitative
# patterns visible to the eye in the data.
# ----------------------------------------------------------------------
block_groups_sigma = {b: [] for b in 'spdf'}
block_groups_mu = {b: [] for b in 'spdf'}
block_sc_yes = {b: 0 for b in 'spdf'}
block_sc_no = {b: 0 for b in 'spdf'}
for r in records:
    b = r['block']
    if b not in block_groups_sigma:
        continue
    if r['sigma_S_per_m'] is not None and r['sigma_S_per_m'] > 0:
        block_groups_sigma[b].append(math.log10(r['sigma_S_per_m']))
    block_groups_mu[b].append(abs(r['mu_per_atom_muB']))
    if r['Tc_ambient_K'] is not None:
        block_sc_yes[b] += 1
    else:
        block_sc_no[b] += 1

H_b_sigma, p_b_sigma = kruskal_wallis([block_groups_sigma[b] for b in 'spdf'
                                       if block_groups_sigma[b]])
H_b_mu, p_b_mu = kruskal_wallis([block_groups_mu[b] for b in 'spdf'
                                 if block_groups_mu[b]])
chi2_b_tc, df_b_tc, p_b_tc = chi_square([[block_sc_yes[b], block_sc_no[b]] for b in 'spdf'])

stats['block_companion'] = {
    'note': 'Block partition surfaces native-block structure (cipher class union '
            'collapses 88/118 to {2,3,5,7}; block partition keeps s/p/d/f distinct).',
    'conductivity_KW': {'H': H_b_sigma, 'p_approx': p_b_sigma, 'verdict': verdict(p_b_sigma),
                        'group_n': {b: len(block_groups_sigma[b]) for b in 'spdf'},
                        'group_median_log10': {b: (sorted(block_groups_sigma[b])
                                                   [len(block_groups_sigma[b]) // 2]
                                                   if block_groups_sigma[b] else None)
                                               for b in 'spdf'}},
    'magnetism_KW': {'H': H_b_mu, 'p_approx': p_b_mu, 'verdict': verdict(p_b_mu),
                     'group_n': {b: len(block_groups_mu[b]) for b in 'spdf'},
                     'group_max_mu': {b: (max(block_groups_mu[b]) if block_groups_mu[b] else None)
                                      for b in 'spdf'}},
    'sc_chi2': {'chi2': chi2_b_tc, 'df': df_b_tc, 'p_approx': p_b_tc, 'verdict': verdict(p_b_tc),
                'sc_yes_per_block': dict(block_sc_yes), 'sc_no_per_block': dict(block_sc_no)},
}
with open(OUT_DIR / 'statistics.json', 'w') as fh:
    json.dump(stats, fh, indent=2, default=str)

print('Block-partition companion (descriptive, not pre-registered):')
print(f"  conductivity KW (s/p/d/f):  H = {H_b_sigma:.3f}, p ~ {p_b_sigma:.4g}  ->  {verdict(p_b_sigma)}")
print(f"  magnetism KW (s/p/d/f):     H = {H_b_mu:.3f}, p ~ {p_b_mu:.4g}  ->  {verdict(p_b_mu)}")
print(f"  SC yes/no chi2 (s/p/d/f):   chi2 = {chi2_b_tc:.3f}, df = {df_b_tc}, p ~ {p_b_tc:.4g}  ->  {verdict(p_b_tc)}")
print(f"  SC counts per block (yes/no): s={block_sc_yes['s']}/{block_sc_no['s']}, "
      f"p={block_sc_yes['p']}/{block_sc_no['p']}, d={block_sc_yes['d']}/{block_sc_no['d']}, "
      f"f={block_sc_yes['f']}/{block_sc_no['f']}")
print()
print(f"Outputs written to {OUT_DIR}")
