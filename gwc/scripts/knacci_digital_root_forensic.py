"""Digital-root forensic on K-nacci sequences (Fibonacci, Tribonacci, Pentanacci, ...).

Per user 2026-05-20: "consider what happens to the Fibonacci when you use a
sequence of only single digits.  In other words, there are a number of
derivations of Fibonacci we haven't looked at in the binary sense.  When we
consider then what options are also available to us in the tribonacci and
penta-nacci, etc, we start seeing some really interesting options open up."

The digital-root reduction of an integer sequence reveals the modular
structure (mod 9) of the original sequence.  This is a Pisano-period
exploration.

Goal: find the period, look for structural cipher-relevant counts (24-cell
= 24 vertices, 600-cell = 120 vertices, etc.), and report what jumps out.

Output: analyses/knacci_digital_root/digital_roots.txt
        analyses/knacci_digital_root/digital_root_patterns.png
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List, Tuple

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import LIBRARY, apply_library_theme  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "knacci_digital_root"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def digital_root(n: int) -> int:
    """Standard digital root: 9 if n is a positive multiple of 9, else n mod 9."""
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


def knacci_sequence(k: int, length: int) -> List[int]:
    """K-nacci sequence: each term = sum of previous k terms.

    Initial conditions: k-1 zeros followed by a 1, then the recurrence.
    For k=2 (Fibonacci): 0, 1, 1, 2, 3, 5, 8, 13, ...
    For k=3 (Tribonacci): 0, 0, 1, 1, 2, 4, 7, 13, 24, 44, ...
    For k=5 (Pentanacci): 0, 0, 0, 0, 1, 1, 2, 4, 8, 16, 31, 61, 120, ...
    """
    seq = [0] * (k - 1) + [1]
    while len(seq) < length:
        seq.append(sum(seq[-k:]))
    return seq[:length]


def find_period(roots: List[int], k: int) -> int:
    """Find period of digital-root sequence.  Returns 0 if no period found.

    Drop leading zeros from initial-conditions, then look for the state
    [first k values after the zeros] to recur.
    """
    if len(roots) < 2 * k:
        return 0
    # Skip leading zeros (initial-condition artifacts)
    start = 0
    while start < len(roots) and roots[start] == 0:
        start += 1
    trimmed = roots[start:]
    if len(trimmed) < 2 * k:
        return 0
    initial_state = tuple(trimmed[:k])
    for i in range(1, len(trimmed) - k):
        if tuple(trimmed[i:i + k]) == initial_state:
            return i
    return 0


def analyze(k: int, sequence_name: str, max_length: int = 200) -> dict:
    """Compute K-nacci, its digital roots, period, and structural notes."""
    seq = knacci_sequence(k, max_length)
    roots = [digital_root(n) for n in seq]
    period = find_period(roots, k)
    one_period = roots[:period] if period > 0 else roots

    # Look for cipher-relevant features
    notable = []
    cipher_vocab = {2, 3, 5, 7, 11, 13}
    polytope_vertex_counts = {
        4: "tetrahedron / 5-cell",
        5: "5-cell faces",
        6: "octahedron",
        8: "cube",
        10: "5-orthoplex / decahedron",
        12: "icosahedron",
        20: "dodecahedron",
        24: "24-cell (4D regime)",
        30: "icosidodecahedron",
        48: "snub cube / Hopf bundle related",
        60: "truncated icosahedron / C60 fullerene",
        96: "24-cell edges",
        120: "600-cell vertices (4D)",
        144: "Fibonacci 12",
        240: "E8 root lattice",
        600: "120-cell vertices (4D)",
        720: "24-cell × 30",
        1080: "120-cell × icosahedron-half",
    }
    knacci_ladder = {2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987}

    cipher_primes = {2, 3, 5, 7, 11, 13}

    if period in polytope_vertex_counts:
        notable.append(f"PERIOD={period} matches {polytope_vertex_counts[period]}")
    if period > 0 and period % 24 == 0:
        notable.append(f"period {period} is multiple of 24 (24-cell)")
    if period > 0 and period in knacci_ladder:
        notable.append(f"period {period} is in K-nacci ladder")
    # Factor the period and check for cipher primes / K-nacci values
    if period > 0:
        factors = []
        remaining = period
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
            while remaining % p == 0:
                factors.append(p)
                remaining //= p
        if remaining > 1:
            factors.append(remaining)
        cipher_in_factors = [f for f in factors if f in cipher_primes]
        knacci_in_factors = [f for f in factors if f in knacci_ladder]
        if cipher_in_factors:
            notable.append(f"factors include cipher primes: {cipher_in_factors}")
        if knacci_in_factors:
            notable.append(f"factors include K-nacci values: {knacci_in_factors}")
        notable.append(f"period factorization: {' · '.join(map(str, factors))}")
    if period > 0 and sum(one_period) % 9 == 0:
        period_sum = sum(one_period)
        sum_quotient = period_sum // 9
        sum_note = f"sum of one period = {period_sum} = 9·{sum_quotient}"
        if sum_quotient in polytope_vertex_counts:
            sum_note += f" ({polytope_vertex_counts[sum_quotient]})"
        elif sum_quotient in knacci_ladder:
            sum_note += f" (K-nacci ladder value)"
        notable.append(sum_note)

    # Look at distribution of values 1-9 in one period
    if period > 0:
        from collections import Counter
        value_dist = Counter(one_period)
        notable.append(f"value distribution: {dict(sorted(value_dist.items()))}")
        if 9 in value_dist:
            notable.append(f"  9 appears {value_dist[9]} times (reset/anchor)")

    return {
        "k": k,
        "name": sequence_name,
        "sequence_first_20": seq[:20],
        "digital_roots": roots,
        "period": period,
        "one_period_roots": one_period,
        "period_sum": sum(one_period) if period > 0 else None,
        "notable": notable,
    }


def render_digital_root_patterns(results: List[dict], output_path: Path):
    apply_library_theme()
    n_seq = len(results)
    fig, axes = plt.subplots(n_seq, 1, figsize=(14, 2.6 * n_seq),
                              facecolor=LIBRARY["bg"])
    if n_seq == 1:
        axes = [axes]

    for ax, result in zip(axes, results):
        period = result["period"]
        roots = result["one_period_roots"] if period > 0 else result["digital_roots"][:50]
        ax.set_facecolor(LIBRARY["bg"])
        # Color values 1-9 by hue
        colors = plt.cm.viridis(np.array(roots) / 9.0)
        ax.bar(range(len(roots)), roots, color=colors,
               edgecolor=LIBRARY["text"], linewidth=0.3)
        ax.set_xlim(-0.5, len(roots) - 0.5)
        ax.set_ylim(0, 10)
        ax.set_yticks([1, 3, 5, 7, 9])
        ax.set_xticks(range(0, len(roots), max(1, len(roots) // 12)))
        ax.set_xlabel(f"index in period", color=LIBRARY["text"], fontsize=9)
        ax.set_ylabel("digital root", color=LIBRARY["text"], fontsize=9)
        title = f"{result['name']} (K={result['k']})  period={period}"
        if result["notable"]:
            title += "  ·  " + " · ".join(result["notable"][:2])
        ax.set_title(title, color=LIBRARY["text"], fontsize=10, loc="left")
        ax.tick_params(colors=LIBRARY["text"])
        for spine in ax.spines.values():
            spine.set_color(LIBRARY["border"])

    fig.suptitle("K-nacci digital-root patterns — Pisano-period structure",
                 color=LIBRARY["text"], fontsize=12)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("K-nacci digital-root forensic")
    print(f"Output: {OUTPUT_DIR}\n")

    results = []
    sequences_to_check = [
        (2, "Fibonacci"), (3, "Tribonacci"),
        (4, "Tetranacci"), (5, "Pentanacci"),
        (6, "Hexanacci"), (7, "Heptanacci"),
        (8, "Octanacci"), (9, "Nonanacci"),
        (10, "Decanacci"), (11, "Undecanacci"),
        (12, "Dodecanacci"), (13, "Tridecanacci"),
    ]
    for k, name in sequences_to_check:
        r = analyze(k, name, max_length=20000)
        results.append(r)
        print(f"{name} (K={k}): period={r['period']}, first 20 = {r['sequence_first_20']}")
        for note in r["notable"]:
            print(f"  → {note}")

    # Write summary table
    lines = []
    lines.append("K-NACCI DIGITAL-ROOT FORENSIC")
    lines.append("=" * 80)
    lines.append("")
    lines.append("Pisano-style period of K-nacci digital-root sequences (mod 9).")
    lines.append("Looking for cipher-relevant structural counts (polytope vertices).")
    lines.append("")
    for r in results:
        lines.append(f"{r['name']} (K={r['k']})")
        lines.append(f"  Sequence first 20: {r['sequence_first_20']}")
        lines.append(f"  Digital roots first 24: {r['digital_roots'][:24]}")
        lines.append(f"  Period: {r['period']}")
        if r["period"] > 0:
            lines.append(f"  One period: {r['one_period_roots']}")
            lines.append(f"  Period sum: {r['period_sum']}")
        for note in r["notable"]:
            lines.append(f"  ★ {note}")
        lines.append("")

    lines.append("Interpretation reference:")
    lines.append("  Polytope vertex counts of interest:")
    lines.append("    4 = tetrahedron / 5-cell")
    lines.append("    6 = octahedron")
    lines.append("    8 = cube")
    lines.append("    12 = icosahedron")
    lines.append("    20 = dodecahedron")
    lines.append("    24 = 24-cell (4D regime lock)")
    lines.append("    120 = 600-cell")
    lines.append("    600 = 120-cell")
    lines.append("")
    lines.append("Cipher's K-nacci ladder [2, 3, 5, 8, 13, 21, 34] = Fibonacci subset.")
    lines.append("If digital-root period of any K-nacci matches a polytope count,")
    lines.append("that's a candidate substrate-structure connection.")

    out_path = OUTPUT_DIR / "digital_roots.txt"
    out_path.write_text("\n".join(lines))
    print(f"\nForensic table: {out_path}")

    render_digital_root_patterns(results, OUTPUT_DIR / "digital_root_patterns.png")
    print(f"Pattern viz: {OUTPUT_DIR / 'digital_root_patterns.png'}")


if __name__ == "__main__":
    main()
