#!/usr/bin/env python3
"""Per-element cipher visualization suite — publication quality.

User request 2026-05-18: take each periodic-table element and run it through
the cipher visualization suite developed this session (circles/spheres,
angle slicing, top-down topology, sphere descent, tomography, etc.).
Output per element: a folder of high-quality images + summary metadata.

Pilot scope (this run): 5 elements spanning blocks/periods —
  Z=1   H   (period 1, s-block)
  Z=6   C   (period 2, p-block)
  Z=26  Fe  (period 4, d-block)
  Z=92  U   (period 7, f-block actinide)
  Z=118 Og  (period 7, p-block, predicted configuration only)

Quality goals: publishable; able to withstand external scrutiny. So:
  - IUPAC-canonical electron configurations
  - cipher harmonic mapping derived from subshell capacity (s=2, p=6=2·3,
    d=10=2·5, f=14=2·7) which is the cipher's empirical anchor per
    [[project_cipher_v9_results]] (71.9% exact Z-from-alone match)
  - Predicted-vs-experimental clearly labeled (Og is theoretical)
  - Magic-number proximity (nuclear: 2,8,20,28,50,82,126)
  - Sources cited per image where applicable
  - Consistent palette (s/p/d/f color-coded), tight margins, 200 DPI

Output folder per element:
  analyses/elements/<Z:03d>_<Symbol>/
    01_overview_card.png          — element overview (trading-card style)
    02_shell_topology.png         — top-down concentric rings of filled shells
    03_subshell_plates.png        — per-subshell geometry plates
    04_bicone_descent.png         — side-view bicone with element's shells
    05_3d_sphere_trails.png       — 3D sphere trail per filled subshell
    06_tomography.png             — cipher-angle tomographic slices
    07_harmonic_dial.png          — active cipher harmonics dial
    08_magic_proximity.png        — Z position on magic-number axis
    09_aufbau_sequence.png        — Madelung filling order with this element's stop
    summary.json                  — machine-readable cipher reading
    summary.md                    — human-readable summary

Cross-refs:
  [[project_cipher_v9_results]]   71.9% Z-only match — empirical grounding
  [[project_cipher_blind_sweep_results]] 68.8% exact / 91.7% inclusive
  [[project_magic_numbers_dimensional_confirmation]] cipher derives magic nums
  [[project_distortion_is_identity]] 425-shape library = periodic-table circuit
"""
from __future__ import annotations
import json
import math
import os
from collections import OrderedDict
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Iterable

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge, Circle, Rectangle
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from scipy.spatial import ConvexHull

PHI = (1 + math.sqrt(5)) / 2
OUT_ROOT = Path('/root/rhetroiluso/prometheus_research_group/'
                'geometric_wave_compute/analyses/elements')

# ----------------------------------------------------------------------
# Palette — sourced from the Prometheus Research geometric-library
# (websites/prometheusresearch.tech/geometric-library/style.css).
# Same color tokens drive the circuit/shape library so on-site embeds
# read as a single visual system.
# ----------------------------------------------------------------------
LIBRARY = {
    'bg':            '#0a0a0a',
    'bg_card':       '#141414',
    'bg_surface':    '#111111',
    'border':        '#222222',
    'border_light':  '#333333',
    'text':          '#e8e8e8',
    'text_dim':      '#999999',
    'text_muted':    '#666666',
    'accent':        '#C41E3A',  # Prometheus red
    'accent_light':  '#E8384F',
    'blue':          '#2c5f7c',
    'blue_light':    '#3a7fa0',
    'gold':          '#c9a84c',
    'green':         '#3a8a5c',
    'purple':        '#7c5cbf',
}

SUBSHELL_COLORS = {
    's': LIBRARY['blue'],
    'p': LIBRARY['green'],
    'd': LIBRARY['gold'],
    'f': LIBRARY['purple'],
}

BLOCK_COLORS = SUBSHELL_COLORS

HARMONIC_COLORS = {
    2:  LIBRARY['blue'],
    3:  LIBRARY['green'],
    5:  LIBRARY['gold'],
    7:  LIBRARY['purple'],
    11: LIBRARY['text_muted'],
    13: LIBRARY['accent'],
}

NUCLEUS_COLOR = LIBRARY['accent']
MAGIC_COLOR = LIBRARY['accent']

# ----------------------------------------------------------------------
# Library-theme matplotlib defaults — dark canvas, light text, accents
# match the geometric-library design tokens above.
# ----------------------------------------------------------------------
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Helvetica Neue', 'Helvetica', 'DejaVu Sans', 'Arial'],
    'font.size': 9.5,
    'axes.labelsize': 10,
    'axes.titlesize': 11,
    'axes.titleweight': 'normal',
    'axes.titlecolor': LIBRARY['text'],
    'axes.labelcolor': LIBRARY['text_dim'],
    'figure.titlesize': 13,
    'figure.titleweight': 'bold',
    'figure.facecolor': LIBRARY['bg'],
    'savefig.dpi': 200,
    'savefig.bbox': 'tight',
    'savefig.facecolor': LIBRARY['bg'],
    'savefig.pad_inches': 0.15,
    'axes.facecolor': LIBRARY['bg'],
    'axes.edgecolor': LIBRARY['border_light'],
    'axes.linewidth': 0.8,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.spines.left': True,
    'axes.spines.bottom': True,
    'xtick.color': LIBRARY['text_dim'],
    'ytick.color': LIBRARY['text_dim'],
    'xtick.labelsize': 8.5,
    'ytick.labelsize': 8.5,
    'text.color': LIBRARY['text'],
    'grid.color': LIBRARY['border'],
})

# Semantic typography roles — every text call should resolve through these
# so re-theming is a one-line change.
TYPO = {
    'primary':   LIBRARY['text'],        # body / titles
    'secondary': LIBRARY['text_dim'],    # subtitles / axis labels
    'muted':     LIBRARY['text_muted'],  # captions / footers
    'accent':    LIBRARY['accent'],      # nucleus + magic-number callouts
}

CIPHER_VOCABULARY = [2, 3, 5, 7, 11, 13]
NUCLEAR_MAGIC_NUMBERS = [2, 8, 20, 28, 50, 82, 126]
SUBSHELL_CIPHER_HARMONICS = {
    's': {2},
    'p': {2, 3},
    'd': {5},
    'f': {7},
}
SUBSHELL_CAPACITY = {'s': 2, 'p': 6, 'd': 10, 'f': 14}


# ----------------------------------------------------------------------
# Element database (pilot set + structure for full table)
# ----------------------------------------------------------------------

@dataclass
class Subshell:
    n: int                # principal quantum number
    l_label: str          # 's', 'p', 'd', 'f'
    capacity: int
    occupancy: int
    cipher_harmonics: set[int] = field(default_factory=set)

    @property
    def label(self) -> str:
        return f'{self.n}{self.l_label}'

    @property
    def occupancy_label(self) -> str:
        # Unicode superscripts for occupancy
        sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
        return f'{self.label}{str(self.occupancy).translate(sup)}'


@dataclass
class Element:
    Z: int
    symbol: str
    name: str
    period: int
    group: int | None
    block: str
    atomic_mass: float
    config_str: str
    subshells: list[Subshell]
    predicted: bool = False
    notes: str = ''

    @property
    def cipher_harmonics(self) -> set[int]:
        out = set()
        for ss in self.subshells:
            if ss.occupancy > 0:
                out |= ss.cipher_harmonics
        return out

    @property
    def nearest_magic(self) -> tuple[int, int]:
        diffs = [(abs(self.Z - m), m) for m in NUCLEAR_MAGIC_NUMBERS]
        d, m = min(diffs)
        return m, d


def parse_config(cfg: str) -> list[Subshell]:
    """Parse '1s2 2s2 2p2' style string into Subshell list, ordered by
    (n, l_label) where l_label order is s<p<d<f."""
    l_order = {'s': 0, 'p': 1, 'd': 2, 'f': 3}
    out: list[Subshell] = []
    for tok in cfg.split():
        # Token like '1s2' or '5f14'
        i = 0
        while tok[i].isdigit():
            i += 1
        n = int(tok[:i])
        l = tok[i]
        occ = int(tok[i + 1:])
        cap = SUBSHELL_CAPACITY[l]
        out.append(Subshell(n=n, l_label=l, capacity=cap, occupancy=occ,
                            cipher_harmonics=set(SUBSHELL_CIPHER_HARMONICS[l])))
    out.sort(key=lambda s: (s.n, l_order[s.l_label]))
    return out


# ----------------------------------------------------------------------
# Full periodic table — IUPAC 2021 / NIST ASD canonical configurations.
# Z=1..103: ground-state configurations are experimentally established.
# Z=104..118: configurations are theoretical (predicted), flagged below.
# Standard Aufbau exceptions are encoded explicitly.
# ----------------------------------------------------------------------

# Noble-gas core shorthand
NOBLE_CORES = {
    'He': '1s2',
    'Ne': '1s2 2s2 2p6',
    'Ar': '1s2 2s2 2p6 3s2 3p6',
    'Kr': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6',
    'Xe': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6 4d10 5s2 5p6',
    'Rn': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6 4d10 4f14 5s2 5p6 5d10 6s2 6p6',
    'Og': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6 4d10 4f14 5s2 5p6 5d10 5f14 '
          '6s2 6p6 6d10 7s2 7p6',
}


def expand_config(short: str) -> str:
    """Expand a noble-gas shorthand like '[Ar] 3d6 4s2' to a full
    subshell string '1s2 2s2 2p6 3s2 3p6 3d6 4s2'."""
    s = short.strip()
    if s.startswith('['):
        idx = s.index(']')
        core_sym = s[1:idx]
        rest = s[idx + 1:].strip()
        return (NOBLE_CORES[core_sym] + ' ' + rest).strip()
    return s


# (Z, symbol, name, atomic_mass, config_shorthand)
# Sources: NIST Atomic Spectra Database, IUPAC 2021 Periodic Table.
# Aufbau exceptions (Cr, Cu, Nb, Mo, Ru, Rh, Pd, Ag, La, Ce, Gd, Pt, Au,
# Ac, Th, Pa, U, Np, Cm, Lr) are encoded with their canonical configs.
# Lr modern IUPAC: [Rn] 5f14 7s2 7p1 (older texts give 5f14 6d1 7s2).
ELEMENT_TABLE = [
    # (Z, sym, name, mass, config_shorthand)
    (1,   'H',  'Hydrogen',       1.008,   '1s1'),
    (2,   'He', 'Helium',         4.003,   '1s2'),
    (3,   'Li', 'Lithium',        6.94,    '[He] 2s1'),
    (4,   'Be', 'Beryllium',      9.012,   '[He] 2s2'),
    (5,   'B',  'Boron',         10.81,    '[He] 2s2 2p1'),
    (6,   'C',  'Carbon',        12.011,   '[He] 2s2 2p2'),
    (7,   'N',  'Nitrogen',      14.007,   '[He] 2s2 2p3'),
    (8,   'O',  'Oxygen',        15.999,   '[He] 2s2 2p4'),
    (9,   'F',  'Fluorine',      18.998,   '[He] 2s2 2p5'),
    (10,  'Ne', 'Neon',          20.180,   '[He] 2s2 2p6'),
    (11,  'Na', 'Sodium',        22.990,   '[Ne] 3s1'),
    (12,  'Mg', 'Magnesium',     24.305,   '[Ne] 3s2'),
    (13,  'Al', 'Aluminum',      26.982,   '[Ne] 3s2 3p1'),
    (14,  'Si', 'Silicon',       28.085,   '[Ne] 3s2 3p2'),
    (15,  'P',  'Phosphorus',    30.974,   '[Ne] 3s2 3p3'),
    (16,  'S',  'Sulfur',        32.06,    '[Ne] 3s2 3p4'),
    (17,  'Cl', 'Chlorine',      35.45,    '[Ne] 3s2 3p5'),
    (18,  'Ar', 'Argon',         39.948,   '[Ne] 3s2 3p6'),
    (19,  'K',  'Potassium',     39.098,   '[Ar] 4s1'),
    (20,  'Ca', 'Calcium',       40.078,   '[Ar] 4s2'),
    (21,  'Sc', 'Scandium',      44.956,   '[Ar] 3d1 4s2'),
    (22,  'Ti', 'Titanium',      47.867,   '[Ar] 3d2 4s2'),
    (23,  'V',  'Vanadium',      50.942,   '[Ar] 3d3 4s2'),
    (24,  'Cr', 'Chromium',      51.996,   '[Ar] 3d5 4s1'),   # exception
    (25,  'Mn', 'Manganese',     54.938,   '[Ar] 3d5 4s2'),
    (26,  'Fe', 'Iron',          55.845,   '[Ar] 3d6 4s2'),
    (27,  'Co', 'Cobalt',        58.933,   '[Ar] 3d7 4s2'),
    (28,  'Ni', 'Nickel',        58.693,   '[Ar] 3d8 4s2'),
    (29,  'Cu', 'Copper',        63.546,   '[Ar] 3d10 4s1'),  # exception
    (30,  'Zn', 'Zinc',          65.38,    '[Ar] 3d10 4s2'),
    (31,  'Ga', 'Gallium',       69.723,   '[Ar] 3d10 4s2 4p1'),
    (32,  'Ge', 'Germanium',     72.630,   '[Ar] 3d10 4s2 4p2'),
    (33,  'As', 'Arsenic',       74.922,   '[Ar] 3d10 4s2 4p3'),
    (34,  'Se', 'Selenium',      78.971,   '[Ar] 3d10 4s2 4p4'),
    (35,  'Br', 'Bromine',       79.904,   '[Ar] 3d10 4s2 4p5'),
    (36,  'Kr', 'Krypton',       83.798,   '[Ar] 3d10 4s2 4p6'),
    (37,  'Rb', 'Rubidium',      85.468,   '[Kr] 5s1'),
    (38,  'Sr', 'Strontium',     87.62,    '[Kr] 5s2'),
    (39,  'Y',  'Yttrium',       88.906,   '[Kr] 4d1 5s2'),
    (40,  'Zr', 'Zirconium',     91.224,   '[Kr] 4d2 5s2'),
    (41,  'Nb', 'Niobium',       92.906,   '[Kr] 4d4 5s1'),   # exception
    (42,  'Mo', 'Molybdenum',    95.95,    '[Kr] 4d5 5s1'),   # exception
    (43,  'Tc', 'Technetium',    98.0,     '[Kr] 4d5 5s2'),
    (44,  'Ru', 'Ruthenium',    101.07,    '[Kr] 4d7 5s1'),   # exception
    (45,  'Rh', 'Rhodium',      102.906,   '[Kr] 4d8 5s1'),   # exception
    (46,  'Pd', 'Palladium',    106.42,    '[Kr] 4d10'),       # exception (no 5s)
    (47,  'Ag', 'Silver',       107.868,   '[Kr] 4d10 5s1'),  # exception
    (48,  'Cd', 'Cadmium',      112.414,   '[Kr] 4d10 5s2'),
    (49,  'In', 'Indium',       114.818,   '[Kr] 4d10 5s2 5p1'),
    (50,  'Sn', 'Tin',          118.710,   '[Kr] 4d10 5s2 5p2'),
    (51,  'Sb', 'Antimony',     121.760,   '[Kr] 4d10 5s2 5p3'),
    (52,  'Te', 'Tellurium',    127.60,    '[Kr] 4d10 5s2 5p4'),
    (53,  'I',  'Iodine',       126.904,   '[Kr] 4d10 5s2 5p5'),
    (54,  'Xe', 'Xenon',        131.293,   '[Kr] 4d10 5s2 5p6'),
    (55,  'Cs', 'Cesium',       132.905,   '[Xe] 6s1'),
    (56,  'Ba', 'Barium',       137.327,   '[Xe] 6s2'),
    (57,  'La', 'Lanthanum',    138.905,   '[Xe] 5d1 6s2'),   # exception (no 4f)
    (58,  'Ce', 'Cerium',       140.116,   '[Xe] 4f1 5d1 6s2'),  # exception
    (59,  'Pr', 'Praseodymium', 140.908,   '[Xe] 4f3 6s2'),
    (60,  'Nd', 'Neodymium',    144.242,   '[Xe] 4f4 6s2'),
    (61,  'Pm', 'Promethium',   145.0,     '[Xe] 4f5 6s2'),
    (62,  'Sm', 'Samarium',     150.36,    '[Xe] 4f6 6s2'),
    (63,  'Eu', 'Europium',     151.964,   '[Xe] 4f7 6s2'),
    (64,  'Gd', 'Gadolinium',   157.25,    '[Xe] 4f7 5d1 6s2'),  # exception
    (65,  'Tb', 'Terbium',      158.925,   '[Xe] 4f9 6s2'),
    (66,  'Dy', 'Dysprosium',   162.500,   '[Xe] 4f10 6s2'),
    (67,  'Ho', 'Holmium',      164.930,   '[Xe] 4f11 6s2'),
    (68,  'Er', 'Erbium',       167.259,   '[Xe] 4f12 6s2'),
    (69,  'Tm', 'Thulium',      168.934,   '[Xe] 4f13 6s2'),
    (70,  'Yb', 'Ytterbium',    173.045,   '[Xe] 4f14 6s2'),
    (71,  'Lu', 'Lutetium',     174.967,   '[Xe] 4f14 5d1 6s2'),
    (72,  'Hf', 'Hafnium',      178.49,    '[Xe] 4f14 5d2 6s2'),
    (73,  'Ta', 'Tantalum',     180.948,   '[Xe] 4f14 5d3 6s2'),
    (74,  'W',  'Tungsten',     183.84,    '[Xe] 4f14 5d4 6s2'),
    (75,  'Re', 'Rhenium',      186.207,   '[Xe] 4f14 5d5 6s2'),
    (76,  'Os', 'Osmium',       190.23,    '[Xe] 4f14 5d6 6s2'),
    (77,  'Ir', 'Iridium',      192.217,   '[Xe] 4f14 5d7 6s2'),
    (78,  'Pt', 'Platinum',     195.084,   '[Xe] 4f14 5d9 6s1'),  # exception
    (79,  'Au', 'Gold',         196.967,   '[Xe] 4f14 5d10 6s1'), # exception
    (80,  'Hg', 'Mercury',      200.592,   '[Xe] 4f14 5d10 6s2'),
    (81,  'Tl', 'Thallium',     204.38,    '[Xe] 4f14 5d10 6s2 6p1'),
    (82,  'Pb', 'Lead',         207.2,     '[Xe] 4f14 5d10 6s2 6p2'),
    (83,  'Bi', 'Bismuth',      208.980,   '[Xe] 4f14 5d10 6s2 6p3'),
    (84,  'Po', 'Polonium',     209.0,     '[Xe] 4f14 5d10 6s2 6p4'),
    (85,  'At', 'Astatine',     210.0,     '[Xe] 4f14 5d10 6s2 6p5'),
    (86,  'Rn', 'Radon',        222.0,     '[Xe] 4f14 5d10 6s2 6p6'),
    (87,  'Fr', 'Francium',     223.0,     '[Rn] 7s1'),
    (88,  'Ra', 'Radium',       226.0,     '[Rn] 7s2'),
    (89,  'Ac', 'Actinium',     227.0,     '[Rn] 6d1 7s2'),   # exception
    (90,  'Th', 'Thorium',      232.038,   '[Rn] 6d2 7s2'),   # exception (no 5f)
    (91,  'Pa', 'Protactinium', 231.036,   '[Rn] 5f2 6d1 7s2'),  # exception
    (92,  'U',  'Uranium',      238.029,   '[Rn] 5f3 6d1 7s2'),  # exception
    (93,  'Np', 'Neptunium',    237.0,     '[Rn] 5f4 6d1 7s2'),  # exception
    (94,  'Pu', 'Plutonium',    244.0,     '[Rn] 5f6 7s2'),
    (95,  'Am', 'Americium',    243.0,     '[Rn] 5f7 7s2'),
    (96,  'Cm', 'Curium',       247.0,     '[Rn] 5f7 6d1 7s2'),  # exception
    (97,  'Bk', 'Berkelium',    247.0,     '[Rn] 5f9 7s2'),
    (98,  'Cf', 'Californium',  251.0,     '[Rn] 5f10 7s2'),
    (99,  'Es', 'Einsteinium',  252.0,     '[Rn] 5f11 7s2'),
    (100, 'Fm', 'Fermium',      257.0,     '[Rn] 5f12 7s2'),
    (101, 'Md', 'Mendelevium',  258.0,     '[Rn] 5f13 7s2'),
    (102, 'No', 'Nobelium',     259.0,     '[Rn] 5f14 7s2'),
    (103, 'Lr', 'Lawrencium',   266.0,     '[Rn] 5f14 7s2 7p1'),  # IUPAC modern
    # Z >= 104: configurations are theoretical (predicted).
    (104, 'Rf', 'Rutherfordium',267.0,     '[Rn] 5f14 6d2 7s2'),
    (105, 'Db', 'Dubnium',      268.0,     '[Rn] 5f14 6d3 7s2'),
    (106, 'Sg', 'Seaborgium',   269.0,     '[Rn] 5f14 6d4 7s2'),
    (107, 'Bh', 'Bohrium',      270.0,     '[Rn] 5f14 6d5 7s2'),
    (108, 'Hs', 'Hassium',      269.0,     '[Rn] 5f14 6d6 7s2'),
    (109, 'Mt', 'Meitnerium',   278.0,     '[Rn] 5f14 6d7 7s2'),
    (110, 'Ds', 'Darmstadtium', 281.0,     '[Rn] 5f14 6d8 7s2'),
    (111, 'Rg', 'Roentgenium',  282.0,     '[Rn] 5f14 6d9 7s2'),
    (112, 'Cn', 'Copernicium',  285.0,     '[Rn] 5f14 6d10 7s2'),
    (113, 'Nh', 'Nihonium',     286.0,     '[Rn] 5f14 6d10 7s2 7p1'),
    (114, 'Fl', 'Flerovium',    289.0,     '[Rn] 5f14 6d10 7s2 7p2'),
    (115, 'Mc', 'Moscovium',    290.0,     '[Rn] 5f14 6d10 7s2 7p3'),
    (116, 'Lv', 'Livermorium',  293.0,     '[Rn] 5f14 6d10 7s2 7p4'),
    (117, 'Ts', 'Tennessine',   294.0,     '[Rn] 5f14 6d10 7s2 7p5'),
    (118, 'Og', 'Oganesson',    294.0,     '[Rn] 5f14 6d10 7s2 7p6'),
]


# ----------------------------------------------------------------------
# Period / group / block derivation
# ----------------------------------------------------------------------

def _period_of(Z: int) -> int:
    if Z <= 2: return 1
    if Z <= 10: return 2
    if Z <= 18: return 3
    if Z <= 36: return 4
    if Z <= 54: return 5
    if Z <= 86: return 6
    return 7


def _block_of(Z: int, subshells: list[Subshell]) -> str:
    """Determine block from the differentiating subshell (highest n+l added).
    Convention: He goes in s-block (1s configuration);
    lanthanides 57-71 and actinides 89-103 are f-block by IUPAC convention."""
    if 57 <= Z <= 71 or 89 <= Z <= 103:
        return 'f'
    # Use the last filled subshell in Aufbau (n+l, n) order
    filled = [ss for ss in subshells if ss.occupancy > 0]
    if not filled:
        return 's'
    diff = max(filled, key=lambda s: (s.n + {'s': 0, 'p': 1, 'd': 2, 'f': 3}[s.l_label], s.n))
    return diff.l_label


# Group lookup — for s/p block, derived from period & valence; for d-block,
# derived from group columns 3..12; lanthanides/actinides have no group.
_GROUP_BY_Z = {}
# s-block groups (1, 2)
for Z, g in [(1,1),(3,1),(11,1),(19,1),(37,1),(55,1),(87,1),
             (4,2),(12,2),(20,2),(38,2),(56,2),(88,2)]:
    _GROUP_BY_Z[Z] = g
# He → group 18 (placed with noble gases)
_GROUP_BY_Z[2] = 18
# p-block groups 13..18 (period 2..7)
for period_start in (5, 13, 31, 49, 81, 113):
    for offset, group in enumerate(range(13, 19)):
        _GROUP_BY_Z[period_start + offset] = group
# d-block groups 3..12 (period 4..7)
for d_start in (21, 39, 71, 103):  # Lu and Lr begin the d-block per IUPAC '21
    for offset, group in enumerate(range(3, 13)):
        z = d_start + offset
        if z <= 118:
            _GROUP_BY_Z[z] = group


def _group_of(Z: int) -> int | None:
    return _GROUP_BY_Z.get(Z)


def _build_element(Z, sym, name, mass, config_short) -> Element:
    cfg_str = expand_config(config_short)
    subs = parse_config(cfg_str)
    return Element(
        Z=Z, symbol=sym, name=name,
        period=_period_of(Z),
        group=_group_of(Z),
        block=_block_of(Z, subs),
        atomic_mass=mass,
        config_str=cfg_str,
        subshells=subs,
        predicted=(Z >= 104),
        notes='',
    )


ELEMENTS = [_build_element(*row) for row in ELEMENT_TABLE]
PILOT = [el for el in ELEMENTS if el.Z in (1, 6, 26, 92, 118)]


# ----------------------------------------------------------------------
# Geometry helpers (reuse from cipher_3d_sphere_descent + tomography scripts)
# ----------------------------------------------------------------------

def fibonacci_sphere_pts(n, r=1.0):
    indices = np.arange(0, n, dtype=float) + 0.5
    phi_arr = np.arccos(1 - 2 * indices / n)
    theta = math.pi * (1 + math.sqrt(5)) * indices
    x = np.cos(theta) * np.sin(phi_arr)
    y = np.sin(theta) * np.sin(phi_arr)
    z = np.cos(phi_arr)
    return r * np.column_stack([x, y, z])


def canonical_pts(n, r=1.0):
    """Canonical polyhedron points for small n; Fibonacci-sphere fallback."""
    if n == 1:
        return np.array([[0.0, 0.0, 0.0]])
    if n == 2:
        return np.array([[0, 0, r], [0, 0, -r]])
    if n == 3:
        th = np.linspace(0, 2 * math.pi, 3, endpoint=False) + math.pi / 2
        return np.column_stack([r * np.cos(th), r * np.sin(th), np.zeros(3)])
    if n == 4:  # tetrahedron
        a = 1.0 / math.sqrt(3)
        return r * np.array([[a, a, a], [a, -a, -a],
                             [-a, a, -a], [-a, -a, a]])
    if n == 6:  # octahedron
        return r * np.array([[1, 0, 0], [-1, 0, 0],
                             [0, 1, 0], [0, -1, 0],
                             [0, 0, 1], [0, 0, -1]])
    if n == 8:  # cube
        a = 1.0 / math.sqrt(3)
        return r * np.array([
            [a, a, a], [a, a, -a], [a, -a, a], [a, -a, -a],
            [-a, a, a], [-a, a, -a], [-a, -a, a], [-a, -a, -a]])
    if n == 12:  # icosahedron
        g = PHI
        raw = np.array([
            [0, 1, g], [0, -1, g], [0, 1, -g], [0, -1, -g],
            [1, g, 0], [-1, g, 0], [1, -g, 0], [-1, -g, 0],
            [g, 0, 1], [g, 0, -1], [-g, 0, 1], [-g, 0, -1]])
        return r * raw / np.linalg.norm(raw[0])
    if n == 20:  # dodecahedron
        g = PHI
        inv_g = 1.0 / g
        raw = []
        for sx, sy, sz in [(s1, s2, s3) for s1 in (-1, 1)
                           for s2 in (-1, 1) for s3 in (-1, 1)]:
            raw.append([sx, sy, sz])
        for sa in (-1, 1):
            for sb in (-1, 1):
                raw.append([0, sa * inv_g, sb * g])
                raw.append([sa * inv_g, sb * g, 0])
                raw.append([sa * g, 0, sb * inv_g])
        raw = np.array(raw)
        return r * raw / np.linalg.norm(raw[0])
    # Fall back to Fibonacci-sphere
    return fibonacci_sphere_pts(n, r)


def polyhedron_edges(points):
    """Convex-hull edges; empty for n<2."""
    if len(points) < 2:
        return []
    if len(points) < 4:
        return [(i, j) for i in range(len(points))
                for j in range(i + 1, len(points))]
    try:
        hull = ConvexHull(points)
        edges = set()
        for s in hull.simplices:
            for i in range(3):
                a, b = sorted((s[i], s[(i + 1) % 3]))
                edges.add((a, b))
        return list(edges)
    except Exception:
        return [(i, j) for i in range(len(points))
                for j in range(i + 1, len(points))]


def block_color(block: str) -> str:
    return BLOCK_COLORS.get(block, TYPO['secondary'])


def cite_footer(ax, text: str, y: float = -0.06):
    ax.text(0.5, y, text, transform=ax.transAxes, ha='center', va='top',
            fontsize=7, color=TYPO['muted'], style='italic')


# ----------------------------------------------------------------------
# Renderer 1: Element overview card
# ----------------------------------------------------------------------

def _wrap_config(cfg_tokens: list[str], max_per_line: int) -> list[str]:
    """Wrap an electron configuration into lines of at most `max_per_line` tokens."""
    lines = []
    for i in range(0, len(cfg_tokens), max_per_line):
        lines.append('  '.join(cfg_tokens[i:i + max_per_line]))
    return lines


def render_overview_card(el: Element, out_path: Path):
    # Card grid: x in [0,10], y in [0,7]; card border at [0.30,9.70] x [0.30,6.70].
    fig, ax = plt.subplots(figsize=(8.5, 6.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7)
    ax.set_aspect('auto')
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    c = block_color(el.block)

    # Card border
    card = FancyBboxPatch((0.30, 0.30), 9.40, 6.40,
                          boxstyle='round,pad=0.04,rounding_size=0.18',
                          linewidth=1.5, edgecolor=c, facecolor=LIBRARY['bg_card'])
    ax.add_patch(card)

    # ---- Header band (y ≈ 5.5–6.5): atomic number, symbol, atomic mass
    ax.text(0.80, 6.30, f'{el.Z}', fontsize=20, fontweight='bold',
            color=c, va='top', ha='left')
    ax.text(9.20, 6.30,
            f'{el.atomic_mass:.3f}' + ('\n(predicted)' if el.predicted else ''),
            fontsize=10, color=TYPO['secondary'], ha='right', va='top')

    # ---- Configuration layout (compute first so we can size the rest)
    cfg_tokens = [ss.occupancy_label for ss in el.subshells]
    n_tok = len(cfg_tokens)
    if n_tok <= 7:
        cfg_lines = [_wrap_config(cfg_tokens, n_tok)[0]]
        cfg_font = 12
    elif n_tok <= 11:
        cfg_lines = _wrap_config(cfg_tokens, (n_tok + 1) // 2)
        cfg_font = 11
    elif n_tok <= 15:
        cfg_lines = _wrap_config(cfg_tokens, (n_tok + 1) // 2)
        cfg_font = 10
    else:
        cfg_lines = _wrap_config(cfg_tokens, (n_tok + 2) // 3)
        cfg_font = 9.5
    cfg_text = '\n'.join(cfg_lines)
    n_lines = len(cfg_lines)

    # Vertical layout: pack the upper half tighter when config needs more lines.
    if n_lines >= 3:
        sym_y, name_y, period_y, cfg_y = 5.55, 4.30, 3.80, 2.85
    elif n_lines == 2:
        sym_y, name_y, period_y, cfg_y = 5.40, 4.00, 3.50, 2.60
    else:
        sym_y, name_y, period_y, cfg_y = 5.20, 3.70, 3.20, 2.40

    # ---- Symbol (center) - giant serif
    ax.text(5.0, sym_y, el.symbol, fontsize=68, fontweight='bold', color=c,
            ha='center', va='center', family='serif')

    # ---- Name + block/group line
    ax.text(5.0, name_y, el.name, fontsize=17, color=TYPO['primary'],
            ha='center', va='center', family='serif')
    grp = f'group {el.group}' if el.group else 'no group'
    ax.text(5.0, period_y,
            f'Period {el.period}   ·   {el.block}-block   ·   {grp}',
            fontsize=10, color=TYPO['secondary'], ha='center', va='center')

    ax.text(5.0, cfg_y, cfg_text, fontsize=cfg_font, color=TYPO['primary'],
            ha='center', va='center', family='monospace',
            linespacing=1.35)

    # ---- Bottom band: cipher dial (left) | magic proximity (right) | footer (very bottom)
    # Card bottom at y=0.30; footer at y≈0.50; widgets sit in y≈0.75..1.55.
    dial_cx, dial_cy, dial_r = 1.85, 1.15, 0.40
    ax.text(dial_cx, dial_cy + dial_r + 0.25, 'cipher harmonics',
            fontsize=8.5, ha='center', color=TYPO['secondary'], fontweight='bold')
    ax.add_patch(Circle((dial_cx, dial_cy), dial_r,
                        facecolor=LIBRARY['bg_surface'], edgecolor=TYPO['muted'], lw=0.7))
    for idx, h in enumerate(CIPHER_VOCABULARY):
        a = math.pi / 2 - idx * 2 * math.pi / len(CIPHER_VOCABULARY)
        px = dial_cx + dial_r * 0.72 * math.cos(a)
        py = dial_cy + dial_r * 0.72 * math.sin(a)
        active = h in el.cipher_harmonics
        # Larger nodes so the 2-digit labels (11, 13) fit comfortably
        ax.add_patch(Circle((px, py), 0.10,
                            facecolor=HARMONIC_COLORS[h] if active else LIBRARY['bg_card'],
                            edgecolor=HARMONIC_COLORS[h], lw=1.0))
        ax.text(px, py, str(h),
                fontsize=6.5 if h >= 10 else 7.5,
                color='white' if active else HARMONIC_COLORS[h],
                fontweight='bold' if active else 'normal',
                ha='center', va='center')

    # Magic-number proximity (bottom-right block, mirrors dial vertically)
    mn, dm = el.nearest_magic
    mag_cx = 7.85
    ax.text(mag_cx, dial_cy + dial_r + 0.25, 'nearest nuclear magic',
            fontsize=8.5, color=TYPO['secondary'], fontweight='bold', ha='center')
    ax.text(mag_cx, dial_cy + 0.10, str(mn),
            fontsize=22, fontweight='bold', color=MAGIC_COLOR,
            ha='center', va='center')
    ax.text(mag_cx, dial_cy - 0.40,
            f'|Z − {mn}| = {dm}' + ('  (magic)' if dm == 0 else ''),
            fontsize=10, fontweight='bold',
            color=MAGIC_COLOR if dm == 0 else TYPO['secondary'], ha='center')

    # Citation footer (just inside the card bottom edge)
    ax.text(5.0, 0.48,
            'Configuration: IUPAC 2021 / NIST ASD  ·  '
            'Cipher mapping (this work): s → {2}   p → {2, 3}   d → {5}   f → {7}',
            fontsize=7, color=TYPO['muted'], ha='center', va='center', style='italic')

    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 2: Shell topology (top-down concentric rings)
# ----------------------------------------------------------------------

def render_shell_topology(el: Element, out_path: Path):
    # Two-panel layout: rings on the left, cipher legend on the right.
    fig, (ax, lax) = plt.subplots(
        1, 2, figsize=(11, 8),
        gridspec_kw={'width_ratios': [3.2, 1.5], 'wspace': 0.05})
    ax.set_aspect('equal'); lax.set_aspect('auto')
    for s in ax.spines.values(): s.set_visible(False)
    for s in lax.spines.values(): s.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    lax.set_xticks([]); lax.set_yticks([])

    n_ss = len(el.subshells)
    if n_ss == 0:
        return
    r_max = 1.0
    r_min = 0.12
    radii = np.linspace(r_min, r_max, n_ss)

    # Rings + electron points (no in-panel labels — those go in the legend)
    for ss, r in zip(el.subshells, radii):
        c = SUBSHELL_COLORS[ss.l_label]
        theta = np.linspace(0, 2 * math.pi, 200)
        ax.plot(r * np.cos(theta), r * np.sin(theta),
                color=c, lw=0.8, alpha=0.50)
        if ss.occupancy > 0:
            angles = (math.pi / 2 +
                      np.linspace(0, 2 * math.pi, ss.occupancy, endpoint=False))
            xs = r * np.cos(angles); ys = r * np.sin(angles)
            ax.scatter(xs, ys, s=55, color=LIBRARY['bg'], edgecolor=c,
                       linewidth=1.4, zorder=10)

    # Nucleus marker at center — no in-panel text label
    ax.scatter([0], [0], s=150, color=MAGIC_COLOR, marker='*',
               edgecolor='black', linewidth=0.7, zorder=20)

    ax.set_xlim(-r_max - 0.05, r_max + 0.05)
    ax.set_ylim(-r_max - 0.10, r_max + 0.10)
    ax.set_title(
        f'{el.symbol} ({el.name}) — shell topology (top-down)\n'
        'concentric rings = subshells, inner → outer by (n, l) order',
        fontsize=11, pad=12)

    # ----- Cipher / legend panel on the right -----
    lax.set_xlim(0, 1); lax.set_ylim(0, 1)

    # Determine vertical spacing for all entries (nucleus + each subshell)
    n_entries = n_ss + 1
    top_y = 0.95
    bot_y = 0.10
    row_h = (top_y - bot_y) / max(n_entries, 1)

    # Header
    lax.text(0.05, 0.985, 'cipher / legend',
             fontsize=10, fontweight='bold', color=LIBRARY['border_light'],
             ha='left', va='top')

    # Nucleus entry (first)
    y0 = top_y - row_h * 0.5
    lax.scatter([0.10], [y0], s=150, marker='*',
                color=MAGIC_COLOR, edgecolor='black', linewidth=0.7,
                transform=lax.transData, zorder=10)
    lax.text(0.22, y0, f'nucleus (Z = {el.Z})',
             fontsize=10, color=MAGIC_COLOR, fontweight='bold',
             ha='left', va='center')

    # Subshell entries — inner → outer order to match the ring stack
    for i, ss in enumerate(el.subshells, start=1):
        y = top_y - row_h * (i + 0.5)
        c = SUBSHELL_COLORS[ss.l_label]
        # Small ring icon (concentric ring with electron dot)
        lax.add_patch(Circle((0.10, y), 0.025,
                             facecolor='none', edgecolor=c, lw=1.2,
                             transform=lax.transData))
        lax.scatter([0.10 + 0.025], [y], s=18, color=LIBRARY['bg'],
                    edgecolor=c, linewidth=1.0,
                    transform=lax.transData, zorder=11)
        # Label: subshell, occupancy/capacity, cipher harmonics
        harm = ','.join(str(h) for h in sorted(ss.cipher_harmonics))
        lax.text(0.22, y,
                 f'{ss.occupancy_label}   ({ss.occupancy}/{ss.capacity})   '
                 f'cipher {{{harm}}}',
                 fontsize=9, color=c, va='center',
                 fontweight='bold' if ss.occupancy > 0 else 'normal')

    # Subshell-type color key at the bottom of the legend
    key_y = 0.04
    lax.text(0.05, key_y + 0.025, 'subshell colors:',
             fontsize=8, color=TYPO['secondary'], ha='left')
    for i, l in enumerate(['s', 'p', 'd', 'f']):
        cx = 0.30 + i * 0.18
        lax.add_patch(Circle((cx, key_y), 0.016,
                             facecolor=SUBSHELL_COLORS[l],
                             edgecolor='none',
                             transform=lax.transData))
        lax.text(cx + 0.03, key_y,
                 f'{l} ({SUBSHELL_CAPACITY[l]})',
                 fontsize=8, color=SUBSHELL_COLORS[l], va='center')

    cite_footer(ax, 'Configuration: IUPAC 2021 / NIST ASD; '
                'cipher mapping: subshell-capacity rule '
                '(s → {2}, p → {2,3}, d → {5}, f → {7}).')
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 3: Per-subshell geometry plates
# ----------------------------------------------------------------------

def subshell_canonical_points(ss: Subshell) -> np.ndarray:
    """Choose canonical point distribution for this subshell's electrons."""
    n = ss.occupancy
    if n == 0:
        return np.empty((0, 3))
    return canonical_pts(n, r=1.0)


def render_subshell_plates(el: Element, out_path: Path):
    filled = [ss for ss in el.subshells if ss.occupancy > 0]
    if not filled:
        return
    n_ss = len(filled)
    cols = min(n_ss, 5)
    rows = (n_ss + cols - 1) // cols
    fig = plt.figure(figsize=(3.0 * cols, 3.3 * rows + 0.4))
    for idx, ss in enumerate(filled):
        ax = fig.add_subplot(rows, cols, idx + 1, projection='3d')
        pts = subshell_canonical_points(ss)
        c = SUBSHELL_COLORS[ss.l_label]
        if len(pts) > 0:
            # Translucent sphere
            u_arr = np.linspace(0, 2 * math.pi, 16)
            v_arr = np.linspace(0, math.pi, 9)
            sx = np.outer(np.cos(u_arr), np.sin(v_arr))
            sy = np.outer(np.sin(u_arr), np.sin(v_arr))
            sz = np.outer(np.ones_like(u_arr), np.cos(v_arr))
            ax.plot_wireframe(sx, sy, sz, color=LIBRARY['border'],
                              alpha=0.18, lw=0.3)
            # Edges
            for a, b in polyhedron_edges(pts):
                ax.plot(*zip(pts[a], pts[b]), color=c, alpha=0.75, lw=1.2)
            ax.scatter(pts[:, 0], pts[:, 1], pts[:, 2],
                       s=50, color=LIBRARY['bg'], edgecolor=c, linewidth=1.1,
                       zorder=10)
        ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.2, 1.2); ax.set_zlim(-1.2, 1.2)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=20, azim=-55)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
        harm = SUBSHELL_CIPHER_HARMONICS[ss.l_label]
        ax.set_title(
            f'{ss.occupancy_label}\n'
            f'{ss.occupancy}/{ss.capacity}  '
            f'cipher {{{",".join(str(h) for h in sorted(harm))}}}',
            fontsize=10, color=c, pad=6)
    fig.suptitle(
        f'{el.symbol} ({el.name}) — per-subshell geometry plates\n'
        'canonical point distributions per subshell occupancy',
        fontsize=12, y=0.995
    )
    fig.tight_layout(rect=(0, 0.02, 1, 0.94))
    fig.text(0.5, 0.005,
             'Points placed by canonical polyhedron when available '
             '(n∈{2,3,4,6,8,12,20}); else Fibonacci-spiral on unit sphere.',
             ha='center', fontsize=7, color=TYPO['muted'], style='italic')
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 4: Bicone descent side-view
# ----------------------------------------------------------------------

def render_bicone_descent(el: Element, out_path: Path):
    filled = [ss for ss in el.subshells if ss.occupancy > 0]
    if not filled:
        return
    fig, ax = plt.subplots(figsize=(9, 11))
    n_layers = len(filled)
    # Apex at top, base at bottom (= depth)
    z_apex = n_layers + 0.5
    z_base = 0.0
    r_base = 3.0

    # Cone walls (envelope)
    for sgn in (-1, 1):
        ax.plot([0, sgn * r_base], [z_apex, z_base],
                color=LIBRARY['blue_light'], lw=0.9, alpha=0.45, linestyle='--')
    # Base ring (top-down line)
    ax.plot([-r_base, r_base], [z_base, z_base],
            color=LIBRARY['blue_light'], lw=0.9, alpha=0.45, linestyle='--')

    # Nucleus marker at apex
    ax.scatter([0], [z_apex], s=180, color=MAGIC_COLOR, marker='*',
               edgecolor='black', linewidth=0.7, zorder=20)
    ax.text(0.15, z_apex + 0.05, f'nucleus (Z={el.Z})',
            fontsize=9, color=MAGIC_COLOR, fontweight='bold', va='bottom')

    # Each subshell as horizontal ring at its depth
    for i, ss in enumerate(filled):
        depth = i + 1
        depth_frac = depth / (n_layers + 0.5)
        z_center = z_apex - depth_frac * (z_apex - z_base)
        r_local = r_base * depth_frac
        c = SUBSHELL_COLORS[ss.l_label]
        # Horizontal line (the ring viewed edge-on)
        ax.plot([-r_local, r_local], [z_center, z_center],
                color=c, lw=2.2, alpha=0.85)
        # Electron markers along the ring
        if ss.occupancy <= 24:
            xs = np.linspace(-r_local, r_local, ss.occupancy)
            ax.scatter(xs, [z_center] * ss.occupancy, s=42,
                       color=LIBRARY['bg'], edgecolor=c, linewidth=1.1, zorder=10)
        else:
            ax.scatter([-r_local, 0, r_local], [z_center] * 3, s=32,
                       color=LIBRARY['bg'], edgecolor=c, linewidth=1.0, zorder=10)
            ax.text(0, z_center - 0.13, f'… ({ss.occupancy} e⁻)',
                    fontsize=7, color=c, ha='center', alpha=0.7)
        # Right-margin label
        ax.text(r_local + 0.15, z_center,
                f'{ss.occupancy_label}  ({ss.occupancy}/{ss.capacity})  '
                f'cipher {{{",".join(str(h) for h in sorted(ss.cipher_harmonics))}}}',
                fontsize=9, color=c, va='center')

    # Axial line through the cone (nucleus-targeting axis)
    ax.plot([0, 0], [z_base, z_apex], color=LIBRARY['border_light'],
            lw=0.9, linestyle=':', alpha=0.55, zorder=1)

    ax.set_xlim(-r_base - 0.8, r_base + 4.5)
    ax.set_ylim(z_base - 0.4, z_apex + 0.6)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title(
        f'{el.symbol} ({el.name}) — bicone descent (side view)\n'
        'apex (★) = nucleus position; each ring = one filled subshell',
        fontsize=11, pad=10)
    cite_footer(ax,
                'Bicone framing: nucleus at the apex of an inverted cone; '
                'each filled subshell occupies one depth band, ordered by (n, l).')
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 5: 3D sphere trails through the cone
# ----------------------------------------------------------------------

def render_3d_sphere_trails(el: Element, out_path: Path):
    filled = [ss for ss in el.subshells if ss.occupancy > 0]
    if not filled:
        return
    fig = plt.figure(figsize=(9, 11))
    ax = fig.add_subplot(111, projection='3d')
    n_layers = len(filled)
    z_apex = n_layers + 0.5
    z_base = 0.0
    r_base = 2.5

    # Cone outline
    theta = np.linspace(0, 2 * math.pi, 64)
    ax.plot(r_base * np.cos(theta), r_base * np.sin(theta),
            np.full_like(theta, z_base), color=LIBRARY['text_muted'],
            alpha=0.40, lw=0.8)
    for phi in np.linspace(0, 2 * math.pi, 8, endpoint=False):
        ax.plot([0, r_base * math.cos(phi)],
                [0, r_base * math.sin(phi)],
                [z_apex, z_base],
                color=LIBRARY['text_muted'], alpha=0.25, lw=0.5, linestyle='--')
    # Nucleus
    ax.scatter([0], [0], [z_apex], color=MAGIC_COLOR, s=100,
               marker='*', edgecolor='black', linewidth=0.7, zorder=20)

    # Axis
    ax.plot([0, 0], [0, 0], [z_base, z_apex],
            color=LIBRARY['border_light'], lw=0.7, linestyle=':', alpha=0.55)

    # Per filled subshell render its electrons as 3D points + polyhedron
    for i, ss in enumerate(filled):
        depth = i + 1
        depth_frac = depth / (n_layers + 0.5)
        z_center = z_apex - depth_frac * (z_apex - z_base)
        r_cone_local = r_base * depth_frac
        # Sphere size: scale with subshell capacity (s small, f large)
        size_factor = math.sqrt(ss.capacity / 8.0)
        r_sphere = min(r_cone_local * 0.78 * size_factor,
                       r_cone_local * 0.92)
        r_sphere = max(r_sphere, 0.06)
        c = SUBSHELL_COLORS[ss.l_label]
        # Translucent sphere shell
        u_arr = np.linspace(0, 2 * math.pi, 14)
        v_arr = np.linspace(0, math.pi, 8)
        sx = r_sphere * np.outer(np.cos(u_arr), np.sin(v_arr))
        sy = r_sphere * np.outer(np.sin(u_arr), np.sin(v_arr))
        sz = r_sphere * np.outer(np.ones_like(u_arr), np.cos(v_arr)) + z_center
        ax.plot_wireframe(sx, sy, sz, color=c, alpha=0.10, lw=0.3)
        # Electron positions
        pts = canonical_pts(ss.occupancy, r=r_sphere)
        pts_shifted = pts + np.array([0, 0, z_center])
        for a, b in polyhedron_edges(pts):
            ax.plot(*zip(pts_shifted[a], pts_shifted[b]),
                    color=c, alpha=0.65, lw=1.0)
        ax.scatter(pts_shifted[:, 0], pts_shifted[:, 1], pts_shifted[:, 2],
                   s=22, color=LIBRARY['bg'], edgecolor=c, linewidth=0.8, zorder=12)

    ax.set_xlim(-r_base - 0.5, r_base + 0.5)
    ax.set_ylim(-r_base - 0.5, r_base + 0.5)
    ax.set_zlim(z_base - 0.2, z_apex + 0.5)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([])
    ax.view_init(elev=14, azim=-42)
    ax.set_title(
        f'{el.symbol} ({el.name}) — 3D sphere trails through C_potential\n'
        'each filled subshell shown as polyhedron-on-sphere at its depth',
        fontsize=11, pad=10)
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 6: Angled-slice tomography on outer subshell
# ----------------------------------------------------------------------

DIM_TILT = {'3D': 1.618, '4D': 1.707}


def tilt_to_normal(tilt_slope, azimuth_rad):
    angle = math.atan(tilt_slope)
    n_z = math.cos(angle)
    n_h = math.sin(angle)
    return np.array([n_h * math.cos(azimuth_rad),
                     n_h * math.sin(azimuth_rad), n_z])


def capture_slice(pts, normal, slab_thickness):
    d = pts @ normal
    captured = np.abs(d) <= slab_thickness / 2
    world_z = np.array([0, 0, 1.0])
    u = np.cross(normal, world_z)
    if np.linalg.norm(u) < 1e-9:
        u = np.cross(normal, np.array([1.0, 0, 0]))
    u = u / np.linalg.norm(u)
    v = np.cross(normal, u)
    v = v / np.linalg.norm(v)
    pp = pts - np.outer(d, normal)
    return captured, np.column_stack([pp @ u, pp @ v])


def render_tomography(el: Element, out_path: Path):
    filled = [ss for ss in el.subshells if ss.occupancy > 0]
    # Outer (highest n) subshell with at least 4 electrons for a meaningful slice
    candidates = [ss for ss in filled if ss.occupancy >= 4]
    if not candidates:
        # fall back to outermost filled regardless of occupancy
        if not filled:
            return
        target_ss = filled[-1]
    else:
        target_ss = max(candidates, key=lambda s: (s.n, s.occupancy))

    pts = canonical_pts(target_ss.occupancy, r=1.0)
    if len(pts) < 3:
        # render a simple "all on axis" diagram for n<3
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.text(0.5, 0.5,
                f'{el.symbol} outer subshell {target_ss.occupancy_label} '
                f'has only {target_ss.occupancy} electron(s);\n'
                'tomographic slicing not informative for n<3.',
                ha='center', va='center', fontsize=11, color=TYPO['secondary'],
                transform=ax.transAxes)
        ax.axis('off')
        plt.savefig(out_path)
        plt.close(fig)
        return

    slab = 0.35
    azimuths = [0, 30, 60, 90, 120, 150]
    fig = plt.figure(figsize=(15, 7))
    for row_idx, (dim_label, tilt) in enumerate(DIM_TILT.items()):
        captured_counts = []
        for col, az_deg in enumerate(azimuths):
            normal = tilt_to_normal(tilt, math.radians(az_deg))
            captured, proj = capture_slice(pts, normal, slab)
            n_cap = int(captured.sum())
            captured_counts.append(n_cap)
            ax = fig.add_subplot(2, len(azimuths),
                                  row_idx * len(azimuths) + col + 1)
            ax.scatter(proj[~captured, 0], proj[~captured, 1],
                       s=22, color=LIBRARY['bg'], edgecolor=LIBRARY['text_muted'],
                       linewidth=0.5, alpha=0.5)
            ax.scatter(proj[captured, 0], proj[captured, 1],
                       s=60, color=MAGIC_COLOR, edgecolor='black',
                       linewidth=0.7, zorder=10)
            ax.scatter([0], [0], marker='+', s=70, color=LIBRARY['blue_light'],
                       linewidth=1.3)
            ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
            ax.set_aspect('equal')
            ax.set_xticks([]); ax.set_yticks([])
            ax.set_title(f'{dim_label} az={az_deg}° → {n_cap}/{target_ss.occupancy}',
                          fontsize=9)
        # Annotate row
        fig.text(0.005, 0.78 - row_idx * 0.46,
                 f'{dim_label}\ntilt={tilt}\n({math.degrees(math.atan(tilt)):.1f}°)',
                 fontsize=10, fontweight='bold', va='center',
                 color=HARMONIC_COLORS.get(7 if dim_label == '4D' else 5))
    fig.suptitle(
        f'{el.symbol} ({el.name}) — cipher angled-slice tomography on outer '
        f'subshell {target_ss.occupancy_label}\n'
        f'tilt slopes: 3D=1.618 (≈58.3°), 4D=1.707 (≈59.6°); '
        f'slab thickness 0.35',
        fontsize=11, y=0.995)
    fig.tight_layout(rect=(0.04, 0.02, 1, 0.93))
    fig.text(0.5, 0.005,
             'Each subplot: 2D projection through angled slice plane. '
             'Red = captured (within slab of plane); grey = outside slab.',
             ha='center', fontsize=7, color=TYPO['muted'], style='italic')
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 7: Cipher harmonic dial (large standalone version)
# ----------------------------------------------------------------------

def render_harmonic_dial(el: Element, out_path: Path):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal')
    ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=LIBRARY['bg_surface'],
                        edgecolor=TYPO['secondary'], lw=1.0))
    # Vocabulary positions
    for idx, h in enumerate(CIPHER_VOCABULARY):
        a = math.pi / 2 - idx * 2 * math.pi / len(CIPHER_VOCABULARY)
        px = R * 0.78 * math.cos(a); py = R * 0.78 * math.sin(a)
        active = h in el.cipher_harmonics
        col = HARMONIC_COLORS[h]
        ax.add_patch(Circle((px, py), 0.15,
                            facecolor=col if active else LIBRARY['bg_card'],
                            edgecolor=col, lw=1.3))
        ax.text(px, py, str(h), fontsize=14,
                color='white' if active else col,
                fontweight='bold', ha='center', va='center')
        # outer ring with class membership (per-subshell)
        outer_x = R * 1.10 * math.cos(a)
        outer_y = R * 1.10 * math.sin(a)
        class_name = {2: 's', 3: 'p', 5: 'd', 7: 'f',
                       11: 'frust', 13: 'frust'}[h]
        ax.text(outer_x, outer_y, class_name, fontsize=8.5,
                color=col, ha='center', va='center')
    ax.text(0, 0, 'cipher\nharmonics', fontsize=10,
            color=TYPO['secondary'], ha='center', va='center', fontweight='bold')
    ax.set_title(
        f'{el.symbol} ({el.name}) — active cipher harmonics: '
        f'{{{",".join(str(h) for h in sorted(el.cipher_harmonics))}}}',
        fontsize=11, pad=10)
    cite_footer(ax,
                'Cipher vocabulary {2,3,5,7,11,13}; '
                'active = element has filled subshell mapping to this harmonic.')
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 8: Magic-number proximity bar
# ----------------------------------------------------------------------

def render_magic_proximity(el: Element, out_path: Path):
    fig, ax = plt.subplots(figsize=(11, 3.5))
    ax.set_xlim(-2, 130); ax.set_ylim(-1, 2)
    ax.set_yticks([])
    for s in ['top', 'right', 'left']: ax.spines[s].set_visible(False)
    # Axis
    ax.axhline(0, color=TYPO['secondary'], lw=0.7, zorder=1)

    # Magic-number markers
    for m in NUCLEAR_MAGIC_NUMBERS:
        ax.axvline(m, color=MAGIC_COLOR, lw=0.7, alpha=0.5,
                   linestyle='--', zorder=1)
        ax.scatter([m], [0], s=110, color=MAGIC_COLOR, marker='*',
                   edgecolor='black', linewidth=0.7, zorder=10)
        ax.text(m, 0.30, str(m), fontsize=9, color=MAGIC_COLOR,
                fontweight='bold', ha='center', va='bottom')

    # Z marker
    c = block_color(el.block)
    ax.scatter([el.Z], [0], s=180, color=c, marker='o',
               edgecolor='black', linewidth=0.9, zorder=15)
    ax.text(el.Z, -0.50, f'Z={el.Z}\n{el.symbol}',
            fontsize=10, color=c, fontweight='bold',
            ha='center', va='top')

    mn, dm = el.nearest_magic
    ax.set_title(
        f'{el.symbol} ({el.name}) — nuclear magic-number proximity\n'
        f'nearest magic: {mn} (|Z−{mn}| = {dm})',
        fontsize=11, pad=8)
    ax.set_xlabel('Z (atomic number)', fontsize=9)
    ax.set_xticks([0, 20, 40, 60, 80, 100, 120])
    # Place caption below the x-axis label (default y=-0.06 collides with tick labels)
    cite_footer(ax,
                'Magic numbers 2, 8, 20, 28, 50, 82, 126 — '
                'Mayer–Jensen nuclear shell-model closures.',
                y=-0.30)
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Renderer 9: Aufbau filling sequence
# ----------------------------------------------------------------------

# Madelung-rule fill order
AUFBAU_ORDER = [
    ('1s', 2), ('2s', 2), ('2p', 6), ('3s', 2), ('3p', 6),
    ('4s', 2), ('3d', 10), ('4p', 6), ('5s', 2), ('4d', 10),
    ('5p', 6), ('6s', 2), ('4f', 14), ('5d', 10), ('6p', 6),
    ('7s', 2), ('5f', 14), ('6d', 10), ('7p', 6),
]


def render_aufbau_sequence(el: Element, out_path: Path):
    """Show the Madelung fill sequence with this element's stopping point."""
    fig, ax = plt.subplots(figsize=(13, 4))
    # Compute the element's filling stops
    filled_map = {ss.label: ss.occupancy for ss in el.subshells}
    cumulative = 0
    bars = []
    for i, (label, cap) in enumerate(AUFBAU_ORDER):
        occ = filled_map.get(label, 0)
        bars.append((i, label, cap, occ))
        cumulative += occ

    # Render as horizontal segments
    for i, label, cap, occ in bars:
        l = label[1]
        c = SUBSHELL_COLORS[l]
        # Background bar (full capacity)
        ax.add_patch(Rectangle((i - 0.4, 0.5), 0.8, 1.0,
                                facecolor=LIBRARY['bg_surface'], edgecolor=LIBRARY['text_muted'], lw=0.5))
        # Filled portion
        if occ > 0:
            frac = occ / cap
            ax.add_patch(Rectangle((i - 0.4, 0.5), 0.8 * frac, 1.0,
                                    facecolor=c, alpha=0.85,
                                    edgecolor=c, lw=0.5))
        # Label
        ax.text(i, 0.4, label, fontsize=9, color=c,
                fontweight='bold', ha='center', va='top')
        ax.text(i, 1.65, f'{occ}/{cap}', fontsize=7, color=TYPO['secondary'],
                ha='center', va='bottom')

    # Mark the element's stopping point (last filled or partial)
    last_idx = max([i for i, lbl, cap, occ in bars if occ > 0], default=-1)
    if last_idx >= 0:
        ax.axvline(last_idx + 0.45, color=block_color(el.block),
                   lw=1.5, linestyle='--', alpha=0.7)
        ax.text(last_idx + 0.55, 1.8,
                f'{el.symbol} stops here\n(Z={el.Z}, total {sum(o for _,_,_,o in bars)} e⁻)',
                fontsize=9, color=block_color(el.block),
                fontweight='bold', va='top')

    ax.set_xlim(-0.7, len(AUFBAU_ORDER))
    ax.set_ylim(0, 2.5)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title(
        f'{el.symbol} ({el.name}) — Madelung Aufbau filling sequence\n'
        'subshells filled in (n+l, n) priority order; this element stops at the dashed line',
        fontsize=11, pad=10)
    cite_footer(ax,
                'Aufbau / Madelung rule (1s→2s→2p→3s→3p→4s→3d→...); '
                'Fe and others have small exceptions to predicted order.',
                y=-0.10)
    plt.savefig(out_path)
    plt.close(fig)


# ----------------------------------------------------------------------
# Summary writers
# ----------------------------------------------------------------------

def write_summary_json(el: Element, out_path: Path):
    filled = [{'subshell': ss.label, 'occupancy': ss.occupancy,
               'capacity': ss.capacity,
               'cipher_harmonics': sorted(ss.cipher_harmonics)}
              for ss in el.subshells if ss.occupancy > 0]
    mn, dm = el.nearest_magic
    data = {
        'Z': el.Z, 'symbol': el.symbol, 'name': el.name,
        'period': el.period, 'group': el.group, 'block': el.block,
        'atomic_mass': el.atomic_mass,
        'configuration': el.config_str,
        'configuration_predicted': el.predicted,
        'cipher_harmonics_union': sorted(el.cipher_harmonics),
        'nearest_magic': mn,
        'distance_to_magic': dm,
        'is_magic_number': dm == 0,
        'filled_subshells': filled,
        'notes': el.notes,
        'sources': {
            'configuration': 'IUPAC 2021 Periodic Table / NIST ASD',
            'cipher_mapping': 'subshell-capacity rule (s→{2}, p→{2,3}, d→{5}, f→{7})',
            'magic_numbers': 'nuclear-shell-model magic numbers; cipher derivation per [[project_magic_numbers_dimensional_confirmation]]',
        },
        'generated_by': 'elements_cipher_visualization.py',
        'generated_at': '2026-05-18',
    }
    out_path.write_text(json.dumps(data, indent=2))


def write_summary_md(el: Element, out_path: Path):
    filled = [ss for ss in el.subshells if ss.occupancy > 0]
    cfg_pretty = ' '.join([ss.occupancy_label for ss in el.subshells])
    mn, dm = el.nearest_magic
    md = f"""# {el.symbol} — {el.name} (Z={el.Z})

**Block:** {el.block} | **Period:** {el.period} | **Group:** {el.group or 'n/a'} | **Atomic mass:** {el.atomic_mass:g}{' (predicted)' if el.predicted else ''}

## Electron configuration

`{cfg_pretty}`

({el.config_str})

## Cipher reading

- **Active cipher harmonics:** {{{', '.join(str(h) for h in sorted(el.cipher_harmonics))}}}
- **Filled subshell breakdown:**
"""
    for ss in filled:
        md += (f'  - `{ss.occupancy_label}`: {ss.occupancy}/{ss.capacity} '
               f'electrons → cipher {{{",".join(str(h) for h in sorted(ss.cipher_harmonics))}}}\n')
    md += f"""
- **Nearest nuclear magic number:** {mn} (|Z − {mn}| = {dm})
- **Is magic-number element:** {'YES' if dm == 0 else 'no'}

## Notes

{el.notes or 'n/a'}

## Sources

- **Electron configuration:** IUPAC 2021 Periodic Table / NIST Atomic Spectra Database.{' Configuration for this element is PREDICTED, not experimentally verified at full precision.' if el.predicted else ''}
- **Cipher harmonic mapping:** subshell-capacity rule (s-subshell carries 2 electrons → cipher {{2}}; p carries 6 = 2·3 → cipher {{2,3}}; d carries 10 = 2·5 → cipher {{5}}; f carries 14 = 2·7 → cipher {{7}}). Empirical grounding: 71.9% exact match on full 118-element sweep per `[[project_cipher_v9_results]]`.
- **Magic numbers:** nuclear-shell-model closures at 2, 8, 20, 28, 50, 82, 126. Cipher derivation per `[[project_magic_numbers_dimensional_confirmation]]`.

## Image files in this folder

1. `01_overview_card.png` — element trading-card overview
2. `02_shell_topology.png` — top-down concentric subshell rings
3. `03_subshell_plates.png` — per-subshell 3D geometry plates
4. `04_bicone_descent.png` — side-view C_potential bicone with each subshell as a horizontal ring
5. `05_3d_sphere_trails.png` — 3D sphere descent through C_potential cone
6. `06_tomography.png` — cipher-tilt angled-slice projections on the outer subshell
7. `07_harmonic_dial.png` — active cipher harmonic dial (vocabulary {{2,3,5,7,11,13}})
8. `08_magic_proximity.png` — Z position relative to nuclear magic numbers
9. `09_aufbau_sequence.png` — Madelung filling sequence with this element's stop

Companion machine-readable summary: `summary.json`.

---
Generated 2026-05-18 by `scripts/elements_cipher_visualization.py` as part of the cipher-derived per-element visualization series.
"""
    out_path.write_text(md)


# ----------------------------------------------------------------------
# Main driver
# ----------------------------------------------------------------------

def render_element(el: Element) -> Path:
    folder_name = f'{el.Z:03d}_{el.symbol}'
    folder = OUT_ROOT / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    render_overview_card(el,   folder / '01_overview_card.png')
    render_shell_topology(el,  folder / '02_shell_topology.png')
    render_subshell_plates(el, folder / '03_subshell_plates.png')
    render_bicone_descent(el,  folder / '04_bicone_descent.png')
    render_3d_sphere_trails(el, folder / '05_3d_sphere_trails.png')
    render_tomography(el,      folder / '06_tomography.png')
    render_harmonic_dial(el,   folder / '07_harmonic_dial.png')
    render_magic_proximity(el, folder / '08_magic_proximity.png')
    render_aufbau_sequence(el, folder / '09_aufbau_sequence.png')
    write_summary_json(el,     folder / 'summary.json')
    write_summary_md(el,       folder / 'summary.md')
    return folder


def main(targets=None):
    """Render the requested elements (default: full 118-element table)."""
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    targets = targets or ELEMENTS
    total = len(targets)
    for i, el in enumerate(targets, 1):
        print(f'[{i:>3}/{total}] Z={el.Z:>3} {el.symbol:>2} ({el.name}) ...',
              flush=True)
        render_element(el)
    print(f'\nrender complete — {total} elements.')


if __name__ == '__main__':
    import sys
    if '--pilot' in sys.argv:
        main(PILOT)
    else:
        main()
