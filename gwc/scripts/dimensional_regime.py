"""Dimensional regime classification per element (3D vs 4D substrate).

Per user 2026-05-20 + project_4d_regime_classification_for_color_and_cymatic:
some elements sit in cipher's 4D regime (S³ / 24-cell structure) and should
be flagged distinctly from 3D regime elements.  This classification is needed
for the F-COLOR-8 meta-study cross-axis analysis.

Provisional classification (revisable per empirical signature):
  Z = 1..54:  3D regime
  Z = 55..70: 3D→4D edge (Cs, Ba: still 3D; La onward: 4D regime onset with 4f filling)
  Z = 71..86: mixed regime (Lu closed 4f; Hf-Hg 5d; Tl-Rn 6p relativistic)
  Z = 87..103: 4D regime (Fr, Ra heavy s + Ac-Lr 5f)
  Z = 104..118: 4D regime (superheavy 6d/7p)
"""
from __future__ import annotations

from typing import Literal

Regime = Literal["3D", "3D-4D-edge", "mixed", "4D"]


def element_dimensional_regime(Z: int) -> Regime:
    """Return the dimensional regime classification for element Z."""
    if 1 <= Z <= 54:
        return "3D"
    if 55 <= Z <= 56:
        return "3D"  # Cs, Ba — heavy but pre-lanthanide
    if 57 <= Z <= 70:
        return "4D"  # La through Yb — 4f filling, 4D regime
    if 71 <= Z <= 86:
        return "mixed"  # Lu (4f closed), Hf-Hg (5d), Tl-Rn (6p relativistic)
    if 87 <= Z <= 88:
        return "mixed"  # Fr, Ra — heavy alkali / alkaline-earth, pre-actinide
    if 89 <= Z <= 103:
        return "4D"  # Ac through Lr — 5f filling, 4D regime
    if 104 <= Z <= 118:
        return "4D"  # Superheavy — 6d/7p with strong relativistic
    return "unknown"


def regime_to_short_label(regime: Regime) -> str:
    return {
        "3D": "3D",
        "3D-4D-edge": "3D→4D",
        "mixed": "MIXED",
        "4D": "4D",
        "unknown": "?",
    }[regime]


def regime_color(regime: Regime) -> str:
    """Hex color for regime, for visualization."""
    return {
        "3D": "#3a8a5c",       # green
        "3D-4D-edge": "#c9a84c",  # gold
        "mixed": "#7c5cbf",     # purple
        "4D": "#C41E3A",        # red
        "unknown": "#666666",   # grey
    }[regime]


# Sanity check
if __name__ == "__main__":
    print("Element dimensional regime classification (118 elements):")
    print(f"  {'Z':>3} {'regime':>10}")
    for Z in range(1, 119):
        regime = element_dimensional_regime(Z)
        print(f"  {Z:>3} {regime:>10}")
