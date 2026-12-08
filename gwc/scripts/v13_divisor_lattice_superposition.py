"""
v13_04_divisor_lattice_superposition.png renderer (v13.1 extension, 2026-05-19).

Cipher-native rendering of the divisor-lattice superposition view of an
atom's electron count.  Where v13_01 / v13_02 / v13_03 render the cipher
v13 representation as radial-K-nacci shells, this view renders ALL cipher-
prime n-fold tilings SIMULTANEOUSLY at the same electron-count level --
the "superposition" view Jonathan raised 2026-05-19.

Worked example (Z=24 Cr, factorization 2^3 * 3):
    n=2  (pairs)    -> 12 pairs    -> clean tiling (2 divides 24)
    n=3  (triplets) ->  8 triplets -> clean tiling (3 divides 24)
    n=4  (quartets) ->  6 quartets -> clean tiling (4 = 2^2 divides 24)
    n=5             -> frustrated (5 does NOT divide 24; residue 4)
    n=6  (hexads)   ->  4 hexads   -> clean composite (6 = 2*3 divides 24)
    n=7             -> frustrated (residue 3)
    n=8             ->  3 octads   -> clean (8 = 2^3 divides 24)
    n=11            -> frustrated (residue 2)
    n=12            ->  2 dozens   -> clean (12 = 2^2*3 divides 24)
    n=13            -> frustrated (residue 11)
    n=24            ->  1 ring     -> full single tiling

Three things are surfaced visually:
  1. **Privileged positions** -- vertices at angular intersection of
     multiple n-fold tilings (most geometrically loaded sites)
  2. **Frustration positions** -- residue electrons that don't tile
     cleanly under a cipher prime; rendered as red asterisks
  3. **Composite-prime emergence** -- composites (6, 12, 24, ...) are
     visible as intersections of prime tilings.  They are NOT new
     vocabulary; they are emergent from the divisor lattice.  This
     resolves finding 90's HONEST_NEGATIVE: composites don't need to
     be added to the cipher's vocabulary; they emerge from the
     multiplicative structure of the prime vocabulary already in place.

Layout: TWO panels side-by-side
  LEFT  -- Z-based superposition (total electron count = Z)
  RIGHT -- outer-shell-based superposition
           (filling-block occupancy; d-count for transition metals,
            f-count for lanthanides/actinides, outer s+p for main-group)

R_bicone proxy stays `cipher_aufbau_step_in_block` per _v13_common.py.

Cipher-native discipline:
  Divisors of integer counts are derivable from cipher's K-nacci ladder +
  n-fold ring vocabulary -- fully cipher-native, no Pauli imports.
  Per [[feedback_cipher_no_corrections]]: surfaces what's already in
  the cipher's divisor structure; does NOT add vocabulary.
  Per [[feedback_intellectual_honesty_first]]: descriptive visualization;
  does NOT prove the cipher representation correct.

Representation refinement implication (R1 v13 amendment, future session):
  Current v13 representation has `n_fold_ring` as a small list.  This
  rendering implies it should be REVISED to `n_fold_ring_set` (the full
  divisor lattice of the count).  Flagged in the v13_rendering_refactor
  doc as a representation refinement, not a correction.

Refs:
  cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md Part 4
  external_research/v13_rendering_refactor_2026-05-19.md
  findings/90_v13_composite_prime_extension_first_test.md (HONEST_NEG
    resolved structurally by superposition: divisor lattice, not vocab)
  external_research/acoustic_levitation_lattice_survey_2026-05-19.md
    (Saenz 2018/2021 spin lattices: multi-droplet superposed-grouping
     visual analog; Yang 2022 HANDS harmonic acoustics: superposed-
     n-fold harmonic-set analog)

Discipline anchors:
  [[feedback_cipher_no_corrections]]
  [[feedback_cipher_native_language_in_tests]]
  [[feedback_intellectual_honesty_first]]
  [[project_multi_body_cpotential_user_intuition_2026_05_19]]
  [[project_cipher_harmonic_union_representation_gap]]
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Circle, Rectangle

from _v13_common import (
    LIBRARY,
    SUBSHELL_COLORS,
    HARMONIC_COLORS,
    TYPO,
    NUCLEUS_COLOR,
    CIPHER_VOCABULARY,
    OVERVIEW_ROOT,
    ELEMENTS_ROOT,
    ElementV13,
    all_elements_v13,
    apply_library_theme,
    cite_footer,
    load_element_v13,
    stylize_axes_off,
)


# ---------------------------------------------------------------------------
# Divisor-lattice helpers
# ---------------------------------------------------------------------------

# Composite vocabulary considered: 2-prime products of CIPHER_VOCABULARY.
# These are NOT new vocabulary entries -- they are composites that
# emerge as intersections of prime tilings.  We surface them visually
# to demonstrate the divisor lattice; they are derivable from the
# primary cipher vocabulary already in place.
def _cipher_composite_vocabulary() -> list[int]:
    seen = set()
    composites = []
    for p in CIPHER_VOCABULARY:
        for q in CIPHER_VOCABULARY:
            c = p * q
            if c in CIPHER_VOCABULARY:
                continue
            if c in seen:
                continue
            seen.add(c)
            composites.append(c)
    return sorted(composites)


CIPHER_COMPOSITE_VOCAB = _cipher_composite_vocabulary()
# {4, 6, 9, 10, 14, 15, 21, 22, 25, 26, 33, 35, 39, 49, 55, 65, 77, 91, 121, 143, 169}


@dataclass
class TilingEntry:
    """One n-fold tiling at the divisor lattice."""
    n: int                # the ring symmetry (cipher-prime or composite)
    is_prime: bool        # cipher-prime in vocabulary?
    is_composite: bool    # composite of two cipher primes?
    is_count_itself: bool # n == count (the trivial full-ring tiling)
    is_clean: bool        # n divides count?
    n_groups: int         # how many full groups of n fit in count
    residue: int          # count mod n -- intruder positions if not clean


def divisor_lattice(count: int) -> list[TilingEntry]:
    """Enumerate the cipher-relevant divisor lattice for an integer count.

    Returns one TilingEntry for every n in CIPHER_VOCABULARY plus every
    composite c in CIPHER_COMPOSITE_VOCAB plus count itself.  Ordered
    by n ascending.  Each entry flags clean vs frustrated.
    """
    if count <= 0:
        return []
    entries: dict[int, TilingEntry] = {}
    for n in CIPHER_VOCABULARY:
        is_clean = (count % n == 0)
        entries[n] = TilingEntry(
            n=n,
            is_prime=True,
            is_composite=False,
            is_count_itself=(n == count),
            is_clean=is_clean,
            n_groups=count // n if is_clean else count // n,
            residue=count % n,
        )
    for c in CIPHER_COMPOSITE_VOCAB:
        if c > count:
            continue
        is_clean = (count % c == 0)
        # only display composite tilings that are clean -- composites
        # only meaningfully appear when both prime factors divide the
        # count.  frustrated composites add visual noise without
        # carrying additional information.
        if not is_clean:
            continue
        entries[c] = TilingEntry(
            n=c,
            is_prime=False,
            is_composite=True,
            is_count_itself=(c == count),
            is_clean=True,
            n_groups=count // c,
            residue=0,
        )
    # Always add the "count itself" full-ring tiling (1 group of count)
    if count not in entries:
        entries[count] = TilingEntry(
            n=count,
            is_prime=(count in CIPHER_VOCABULARY),
            is_composite=(count in CIPHER_COMPOSITE_VOCAB),
            is_count_itself=True,
            is_clean=True,
            n_groups=1,
            residue=0,
        )
    return sorted(entries.values(), key=lambda e: e.n)


def cipher_factorization(count: int) -> dict[int, int]:
    """Decompose count into cipher-prime factors.

    Returns dict {prime: exponent} for primes in CIPHER_VOCABULARY.
    Non-cipher-prime residual is stored under key -1.
    """
    if count <= 1:
        return {}
    result: dict[int, int] = {}
    remaining = count
    for p in CIPHER_VOCABULARY:
        while remaining % p == 0:
            result[p] = result.get(p, 0) + 1
            remaining //= p
        if remaining == 1:
            break
    if remaining > 1:
        result[-1] = remaining
    return result


def format_factorization(count: int) -> str:
    """Render the cipher-prime factorization as a string."""
    fac = cipher_factorization(count)
    if not fac:
        return str(count)
    parts = []
    for p in sorted([k for k in fac.keys() if k > 0]):
        e = fac[p]
        parts.append(f"{p}" if e == 1 else f"{p}^{e}")
    if -1 in fac:
        parts.append(f"({fac[-1]} non-cipher)")
    return " * ".join(parts) if parts else str(count)


# ---------------------------------------------------------------------------
# Outer-shell count derivation
# ---------------------------------------------------------------------------

def outer_shell_count(el: ElementV13) -> tuple[int, str]:
    """The Aufbau-active electron count used for the right panel.

    Discrimination axis from F-XMCD finding 94: cipher v12.5 is uniform
    across the d-block; superposition on the outer-shell count
    re-introduces within-block discrimination -- this is exactly the
    Gap-2 demonstration.

    Rules:
      * lanthanides (Z=57..71): 4f occupancy (1..14)
      * actinides   (Z=89..103): 5f occupancy (1..14)
      * d-block transition metals: nd occupancy (1..10)
      * main-group / s-block / p-block: outer (n)s + (n)p occupancy
      * fallback: occupancy of the filling shell
    """
    fill = el.filling_shell
    block = fill.block
    if block == "f":
        return fill.occupancy, f"{fill.subshell} (f-block, {fill.occupancy}/{fill.capacity})"
    if block == "d":
        return fill.occupancy, f"{fill.subshell} (d-block, {fill.occupancy}/{fill.capacity})"
    # s / p block: sum the outer s + p in the highest n
    n_max = max(sh.n_pauli for sh in el.shells)
    outer_s = sum(sh.occupancy for sh in el.shells
                  if sh.n_pauli == n_max and sh.block == "s")
    outer_p = sum(sh.occupancy for sh in el.shells
                  if sh.n_pauli == n_max and sh.block == "p")
    n_outer_sp = outer_s + outer_p
    return n_outer_sp, f"{n_max}s+{n_max}p (main-group, {n_outer_sp} valence e-)"


# ---------------------------------------------------------------------------
# Drawing primitives
# ---------------------------------------------------------------------------

# Color per cipher prime (and composites take from the smaller factor).
def _color_for(n: int) -> str:
    if n in HARMONIC_COLORS:
        return HARMONIC_COLORS[n]
    # composite -> use the smaller cipher-prime factor's color, slightly muted.
    for p in CIPHER_VOCABULARY:
        if n % p == 0:
            return HARMONIC_COLORS[p]
    return LIBRARY["text_dim"]


def _ring_radius(idx: int, n_rings: int, R_max: float = 3.0) -> float:
    """Concentric ring radius for the idx-th tiling (idx=0 = innermost)."""
    if n_rings <= 1:
        return R_max * 0.7
    return R_max * (0.32 + 0.62 * (idx / max(1, n_rings - 1)))


def _ring_pts_with_phase(n: int, r: float, phase: float = 0.0) -> np.ndarray:
    th = np.linspace(0.0, 2 * math.pi, n, endpoint=False) + phase
    return np.column_stack([r * np.cos(th), r * np.sin(th)])


def _detect_privileged_angles(entries: list[TilingEntry],
                              count: int,
                              phase: float = math.pi / 2,
                              tol_deg: float = 4.5) -> dict[float, int]:
    """Find angular positions where multiple n-fold tilings agree.

    Returns dict {angle_canonical_rad: tilings_count} -- the angle 0..2pi
    (with first-decimal precision) and how many cipher-tilings have a
    vertex there.  Privileged positions are angles where >= 2 tilings
    coincide.

    Implementation: bucket angles into tol_deg degrees, count occurrences.
    """
    tol_rad = math.radians(tol_deg)
    buckets: dict[int, int] = {}
    for e in entries:
        if not e.is_clean:
            # frustrated tilings still contribute their "first n_groups*n"
            # clean positions to the privileged-angle counting; the
            # residue positions are intruders and counted separately.
            n_clean_pts = e.n_groups * e.n
        else:
            n_clean_pts = e.n
        if n_clean_pts <= 0:
            continue
        # Use the "true n" (the ring symmetry that would tile clean),
        # not the truncated count.
        for k in range(e.n):
            th = (2 * math.pi * k / e.n + phase) % (2 * math.pi)
            bucket_key = int(round(th / tol_rad))
            buckets[bucket_key] = buckets.get(bucket_key, 0) + 1
    # Convert back to {angle: count}
    return {(b * tol_rad) % (2 * math.pi): c for b, c in buckets.items()
            if c >= 2}


# ---------------------------------------------------------------------------
# One-panel renderer
# ---------------------------------------------------------------------------

def _render_one_panel(ax,
                      count: int,
                      title: str,
                      block_color: str,
                      panel_label: str,
                      R_max: float = 3.2) -> dict:
    """Render one superposition panel.  Returns a stats dict for the legend."""
    ax.set_facecolor(LIBRARY["bg"])
    stylize_axes_off(ax)

    if count <= 0:
        ax.text(0, 0, "(no electrons in this view)",
                ha="center", va="center", fontsize=10,
                color=TYPO["muted"])
        ax.set_xlim(-R_max - 1, R_max + 1)
        ax.set_ylim(-R_max - 1, R_max + 1)
        ax.set_aspect("equal", adjustable="box")
        return {"clean_primes": [], "frustrated_primes": [],
                "clean_composites": [], "privileged_count": 0}

    entries = divisor_lattice(count)
    phase_base = math.pi / 2

    # Decide which tilings to draw:
    #   * all clean cipher-primes and composite intersections
    #   * the count-itself trivial full-ring (if not already in cipher vocab)
    #   * frustrated cipher-primes only if n < count (so n=13 doesn't render
    #     a meaningless "13 ideal slots, all-residue" ring for count=5)
    drawn = []
    for e in entries:
        if e.is_clean and (e.n in CIPHER_VOCABULARY
                           or e.n in CIPHER_COMPOSITE_VOCAB
                           or e.is_count_itself):
            drawn.append(e)
        elif (not e.is_clean) and e.is_prime and e.n < count:
            drawn.append(e)
    drawn.sort(key=lambda e: e.n)
    n_rings = len(drawn)

    # --- Detect privileged angles across ALL clean tilings
    # (primes and composites) -- privileged positions are angular
    # intersections where >= 2 cipher tilings agree. ---
    clean_for_priv = [e for e in drawn if e.is_clean and not e.is_count_itself]
    privileged = _detect_privileged_angles(clean_for_priv, count,
                                           phase=phase_base, tol_deg=4.0)

    # --- Concentric rings ---
    for idx, e in enumerate(drawn):
        r = _ring_radius(idx, n_rings, R_max=R_max)
        c = _color_for(e.n)

        # Ring scaffold (faint dashed circle)
        scaffold_alpha = 0.18 if e.is_clean else 0.10
        ax.add_patch(Circle((0, 0), r, fill=False,
                            edgecolor=c, lw=0.6, alpha=scaffold_alpha,
                            linestyle=":" if not e.is_clean else "--",
                            zorder=2))

        # Vertex dots: clean tiling -> all n positions; frustrated -> first
        # (n_groups * n) clean positions, then mark residue as red intruders.
        if e.is_clean:
            pts = _ring_pts_with_phase(e.n, r, phase=phase_base)
            # base alpha decreases for larger n so the inner rings stay
            # readable.
            base_alpha = 0.45 if e.is_prime else 0.32
            ax.scatter(pts[:, 0], pts[:, 1],
                       s=46 if e.is_prime else 32,
                       color=c, alpha=base_alpha,
                       edgecolor=c, linewidth=0.7, zorder=4)
        else:
            # Frustrated: render the n_groups full groups as ideal n-fold
            # slot positions (faint), then mark `residue` intruder positions
            # as red asterisks placed at angles where they would HAVE to
            # sit if the ring continued -- between the last group's
            # n-th slot and the wrap-around.  Concretely:
            #   ideal angles: 2*pi*k/n + phase_base for k=0..n-1
            #   intruder angles: 2*pi*(n_groups*n + j)/count + phase_base
            #                    for j=0..residue-1 (i.e. fitting the
            #                    full count positions evenly, the
            #                    trailing residue land between ideal slots)
            ideal_pts = _ring_pts_with_phase(e.n, r, phase=phase_base)
            ax.scatter(ideal_pts[:, 0], ideal_pts[:, 1],
                       s=22, facecolor="none", edgecolor=c,
                       linewidth=0.7, alpha=0.30, zorder=3)
            # Intruder positions: evenly distribute count on ring, then
            # take only the trailing `residue` marks.  This makes the
            # frustration visible (residue marks land between ideal
            # n-fold slots).
            if e.residue > 0:
                all_pts = _ring_pts_with_phase(count, r, phase=phase_base)
                n_actual_clean = e.n_groups * e.n
                intruder_pts = all_pts[n_actual_clean:]
                ax.scatter(intruder_pts[:, 0], intruder_pts[:, 1],
                           s=42, marker="*",
                           color=LIBRARY["accent"],
                           edgecolor=LIBRARY["accent_light"],
                           linewidth=0.4, alpha=0.85, zorder=8)

        # Ring label (just outside the ring, at angle ~ 25 degrees)
        label_th = math.radians(25) + (idx % 3) * math.radians(7)
        lx = (r + 0.18) * math.cos(label_th)
        ly = (r + 0.18) * math.sin(label_th)
        if e.is_clean:
            tag = (f"n={e.n} clean"
                   if not e.is_count_itself else f"n={e.n} (full ring)")
        else:
            tag = f"n={e.n} FRUST (res {e.residue})"
        # Composites get a marker
        if e.is_composite:
            tag += " *"
        ax.text(lx, ly, tag, fontsize=6.6, color=c,
                ha="left", va="center",
                fontweight="bold" if e.is_prime else "normal",
                alpha=0.92)

    # --- Privileged-position markers: white halos at angular
    # coincidences across multiple cipher-prime clean tilings.  Drawn
    # at R_max + 0.5 so they are visible without obscuring rings.
    # Also draw radial spokes from center to each privileged angle. ---
    if privileged:
        halo_r = R_max + 0.42
        ax.add_patch(Circle((0, 0), halo_r, fill=False,
                            edgecolor=LIBRARY["text"], lw=0.5,
                            alpha=0.40, linestyle="-.", zorder=1))
        for angle, count_at in privileged.items():
            x = halo_r * math.cos(angle)
            y = halo_r * math.sin(angle)
            # Radial spoke (yellow): visualizes the angular coincidence
            # crossing all the rings at this angle.
            spoke_x = halo_r * math.cos(angle)
            spoke_y = halo_r * math.sin(angle)
            ax.plot([0, spoke_x], [0, spoke_y],
                    color=LIBRARY["text"], lw=0.5,
                    alpha=0.18 + 0.10 * min(count_at, 4),
                    zorder=1)
            # Size grows with multiplicity
            size = 50 + 26 * count_at
            ax.scatter([x], [y], s=size, marker="o",
                       facecolor=LIBRARY["text"],
                       edgecolor=block_color,
                       linewidth=0.9, alpha=0.92, zorder=12)
            ax.text(x, y, str(count_at),
                    fontsize=7.0, color=LIBRARY["bg"],
                    ha="center", va="center",
                    fontweight="bold", zorder=13)

    # --- Nucleus at center ---
    ax.scatter([0], [0], s=200, color=NUCLEUS_COLOR, marker="*",
               edgecolor="black", linewidth=0.7, zorder=30)
    ax.text(0, -0.18, f"N={count}", fontsize=8, color=NUCLEUS_COLOR,
            ha="center", va="top", fontweight="bold", zorder=31)

    # --- Panel label badge in upper-left ---
    ax.text(-R_max - 0.6, R_max + 0.95, panel_label,
            fontsize=10, color=block_color, ha="left", va="top",
            fontweight="bold")
    ax.text(-R_max - 0.6, R_max + 0.65, title,
            fontsize=8.5, color=TYPO["secondary"],
            ha="left", va="top")

    # --- Canvas extents ---
    canvas = R_max + 1.15
    ax.set_xlim(-canvas - 0.4, canvas + 0.4)
    ax.set_ylim(-canvas - 0.4, canvas + 0.6)
    ax.set_aspect("equal", adjustable="box")

    # --- Stats for legend ---
    # Only list cipher-prime frustration entries that we actually drew
    # (n < count); for tiny counts we'd otherwise list every cipher prime
    # which is noise.
    return {
        "count": count,
        "factorization": format_factorization(count),
        "clean_primes":      [e.n for e in entries if e.is_prime    and e.is_clean],
        "frustrated_primes": [(e.n, e.residue) for e in entries
                              if e.is_prime and not e.is_clean and e.n < count],
        "clean_composites":  [e.n for e in entries if e.is_composite and e.is_clean],
        "privileged_count":  len(privileged),
        "max_privileged_multiplicity": (max(privileged.values())
                                        if privileged else 0),
    }


# ---------------------------------------------------------------------------
# Per-element entry-point
# ---------------------------------------------------------------------------

def render_divisor_lattice_superposition(el: ElementV13, out_path: Path,
                                         high_res: bool = False) -> dict:
    """Render the two-panel v13_04 PNG for one element.

    Returns a dict of stats summarizing what was drawn.
    """
    fill = el.filling_shell
    block_c = SUBSHELL_COLORS[fill.block]

    if high_res:
        figsize = (18, 11)
        R_max = 3.4
    else:
        figsize = (14, 9)
        R_max = 3.0

    fig = plt.figure(figsize=figsize)
    fig.patch.set_facecolor(LIBRARY["bg"])

    # Two panels left + right
    ax_left  = fig.add_axes([0.04, 0.18, 0.43, 0.74])
    ax_right = fig.add_axes([0.53, 0.18, 0.43, 0.74])

    # LEFT: Z-based
    left_stats = _render_one_panel(
        ax=ax_left,
        count=el.Z,
        title=f"Z = {el.Z} (total electron count)\nfactorization: {format_factorization(el.Z)}",
        block_color=block_c,
        panel_label="LEFT  Z-based superposition",
        R_max=R_max,
    )

    # RIGHT: outer-shell-based
    outer_n, outer_label = outer_shell_count(el)
    right_stats = _render_one_panel(
        ax=ax_right,
        count=outer_n,
        title=f"N_outer = {outer_n}\nfilling: {outer_label}\nfactorization: {format_factorization(outer_n)}",
        block_color=block_c,
        panel_label="RIGHT  outer-shell superposition",
        R_max=R_max,
    )

    # --- Master title ---
    title_str = (f"{el.symbol} ({el.name}) -- v13.1 divisor-lattice superposition\n"
                 f"cipher-prime n-fold tilings overlaid simultaneously; "
                 f"composites = prime intersections (NOT new vocabulary)")
    fig.suptitle(title_str, fontsize=12.5, color=TYPO["primary"],
                 y=0.97, fontweight="bold")

    # --- Tabular legend below panels ---
    legend_y_top = 0.13
    legend_ax = fig.add_axes([0.04, 0.02, 0.92, legend_y_top - 0.005])
    legend_ax.set_facecolor(LIBRARY["bg"])
    stylize_axes_off(legend_ax)
    legend_ax.set_xlim(0, 1)
    legend_ax.set_ylim(0, 1)

    def _fmt_primes(prime_list, frust_list):
        clean_str = ",".join(str(p) for p in prime_list) or "-"
        frust_str = ", ".join(f"{p}(r{r})" for p, r in frust_list) or "-"
        return clean_str, frust_str

    L_clean, L_frust = _fmt_primes(left_stats["clean_primes"],
                                   left_stats["frustrated_primes"])
    R_clean, R_frust = _fmt_primes(right_stats["clean_primes"],
                                   right_stats["frustrated_primes"])
    L_comp = ",".join(str(c) for c in left_stats["clean_composites"]) or "-"
    R_comp = ",".join(str(c) for c in right_stats["clean_composites"]) or "-"

    rows = [
        (f"LEFT  Z={el.Z}  [{left_stats['factorization']}]",
         f"clean primes: {{{L_clean}}}",
         f"frustrated: {{{L_frust}}}",
         f"composite intersections: {{{L_comp}}}",
         f"privileged-position angles: {left_stats['privileged_count']} "
         f"(max multiplicity x{left_stats['max_privileged_multiplicity']})"),
        (f"RIGHT N={right_stats['count']}  [{right_stats['factorization']}]",
         f"clean primes: {{{R_clean}}}",
         f"frustrated: {{{R_frust}}}",
         f"composite intersections: {{{R_comp}}}",
         f"privileged-position angles: {right_stats['privileged_count']} "
         f"(max multiplicity x{right_stats['max_privileged_multiplicity']})"),
    ]
    for r_idx, row in enumerate(rows):
        y = 0.78 - r_idx * 0.42
        col_xs = [0.005, 0.18, 0.38, 0.56, 0.78]
        legend_ax.text(col_xs[0], y, row[0], fontsize=7.8,
                       color=block_c, fontweight="bold",
                       ha="left", va="center")
        for ci, txt in enumerate(row[1:]):
            legend_ax.text(col_xs[ci + 1], y, txt, fontsize=7.2,
                           color=TYPO["primary"], ha="left", va="center")

    # --- Footer ---
    fig.text(0.5, 0.005,
             "v13.1 superposition extension. Divisors derivable from cipher K-nacci "
             "ladder + n-fold ring vocabulary; composites emerge as prime "
             "intersections, NOT new vocabulary. Resolves finding 90 HONEST_NEG. "
             "Visual styling: Saenz 2018/2021 spin lattices + Yang 2022 HANDS "
             "harmonic acoustics (R1b survey). Descriptive geometry; NOT predictive.",
             fontsize=6.8, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=180 if high_res else 130)
    plt.close(fig)

    return {
        "left": left_stats,
        "right": right_stats,
        "Z": el.Z,
        "symbol": el.symbol,
    }


def render_one(el: ElementV13) -> Path:
    sub = el.folder / "v13_04_divisor_lattice_superposition"
    sub.mkdir(parents=True, exist_ok=True)
    out = sub / "v13_04_divisor_lattice_superposition.png"
    render_divisor_lattice_superposition(el, out)
    return out


# ---------------------------------------------------------------------------
# Overview grid renderer (118 elements)
# ---------------------------------------------------------------------------

def _grid_position(Z: int) -> tuple[int, int]:
    """Periodic-table (row, col) -- duplicated from v13_periodic_table_grid.py."""
    if 57 <= Z <= 71:
        return 9, 3 + (Z - 57)
    if 89 <= Z <= 103:
        return 10, 3 + (Z - 89)
    if Z == 1: return 1, 1
    if Z == 2: return 1, 18
    if 3 <= Z <= 4: return 2, Z - 2
    if 5 <= Z <= 10: return 2, Z + 8
    if 11 <= Z <= 12: return 3, Z - 10
    if 13 <= Z <= 18: return 3, Z
    if 19 <= Z <= 36: return 4, Z - 18
    if 37 <= Z <= 54: return 5, Z - 36
    if Z == 55: return 6, 1
    if Z == 56: return 6, 2
    if 72 <= Z <= 86: return 6, Z - 68
    if Z == 87: return 7, 1
    if Z == 88: return 7, 2
    if 104 <= Z <= 118: return 7, Z - 100
    return 11, 1


def render_overview_grid(out_path: Path, embed_thumbnails: bool = True) -> None:
    """Render the 118-element divisor-lattice grid."""
    elements = list(all_elements_v13())
    if not elements:
        return

    n_cols = 18

    fig = plt.figure(figsize=(20, 11.5))
    fig.patch.set_facecolor(LIBRARY["bg"])

    fig.suptitle(
        "Cipher v13.1 -- divisor-lattice superposition (118 elements)\n"
        "each cell: superposed n-fold prime tilings + frustration intruders + composite intersections",
        fontsize=15, color=TYPO["primary"], y=0.985, fontweight="bold")

    grid_ax = fig.add_axes([0.03, 0.06, 0.94, 0.86])
    grid_ax.set_facecolor(LIBRARY["bg"])
    stylize_axes_off(grid_ax)

    cell_w = 1.0
    cell_h = 1.0
    row_offsets = {r: r for r in range(1, 8)}
    row_offsets[9] = 8.4
    row_offsets[10] = 9.4
    max_row = 10.5

    grid_ax.set_xlim(0.4, n_cols + 1.0)
    grid_ax.set_ylim(max_row + 0.3, 0.3)
    grid_ax.set_aspect("equal", adjustable="box")

    for p, ro in row_offsets.items():
        label = ("La" if p == 9 else "Ac" if p == 10 else f"P{p}")
        grid_ax.text(0.7, ro + 0.55, label, fontsize=8, color=TYPO["muted"],
                     ha="right", va="center")
    for g in range(1, 19):
        grid_ax.text(g + 0.5, 0.55, f"{g}", fontsize=8, color=TYPO["muted"],
                     ha="center", va="center")

    for el in elements:
        row, col = _grid_position(el.Z)
        ro = row_offsets.get(row, row)
        x0 = col + 0.05
        y0 = ro + 0.05

        block_c = SUBSHELL_COLORS[el.block]
        is_magic = (el.distance_to_magic == 0)
        border_c = NUCLEUS_COLOR if is_magic else block_c
        border_w = 1.5 if is_magic else 0.9

        grid_ax.add_patch(Rectangle(
            (x0, y0), cell_w - 0.1, cell_h - 0.1,
            facecolor=LIBRARY["bg_card"], edgecolor=border_c,
            linewidth=border_w, zorder=2))

        thumb_path = (el.folder / "v13_04_divisor_lattice_superposition"
                      / "v13_04_divisor_lattice_superposition.png")
        if embed_thumbnails and thumb_path.exists():
            try:
                img = mpimg.imread(str(thumb_path))
                step = max(1, max(img.shape[:2]) // 80)
                img_small = img[::step, ::step]
                grid_ax.imshow(
                    img_small,
                    extent=(x0 + 0.04, x0 + cell_w - 0.14,
                            y0 + cell_h - 0.14, y0 + 0.30),
                    aspect="auto",
                    zorder=3,
                    interpolation="bilinear",
                )
                del img, img_small
            except Exception:
                pass

        grid_ax.text(x0 + 0.05, y0 + 0.05, str(el.Z),
                     fontsize=6.5, color=TYPO["muted"],
                     ha="left", va="top", zorder=5)
        grid_ax.text(x0 + (cell_w - 0.1) / 2, y0 + 0.20,
                     el.symbol, fontsize=11, color=block_c,
                     ha="center", va="top", fontweight="bold", zorder=5)
        # Bottom badge: factorization shorthand (Z-based primes that divide)
        clean_str = "".join(str(p) for p in CIPHER_VOCABULARY if el.Z % p == 0)
        if not clean_str:
            clean_str = "-"
        grid_ax.text(x0 + cell_w - 0.15, y0 + cell_h - 0.16,
                     f"div:{clean_str}",
                     fontsize=5.4, color=TYPO["secondary"],
                     ha="right", va="bottom", zorder=5)

    # Legend
    legend_ax = fig.add_axes([0.05, 0.01, 0.90, 0.045])
    legend_ax.set_facecolor(LIBRARY["bg"])
    legend_ax.set_xlim(0, 1)
    legend_ax.set_ylim(0, 1)
    stylize_axes_off(legend_ax)
    items = [
        ("clean tile (p|Z)",   LIBRARY["green"]),
        ("frustration intruder", LIBRARY["accent"]),
        ("composite intersection (p*q|Z)", LIBRARY["gold"]),
        ("privileged position (>=2 tilings agree)", LIBRARY["text"]),
        ("nuclear magic Z (border)", NUCLEUS_COLOR),
    ]
    for i, (label, c) in enumerate(items):
        x = 0.05 + i * 0.18
        legend_ax.add_patch(Rectangle((x, 0.30), 0.025, 0.45,
                                      facecolor=LIBRARY["bg_card"],
                                      edgecolor=c, linewidth=1.4))
        legend_ax.text(x + 0.032, 0.52, label, fontsize=9,
                       color=TYPO["primary"], ha="left", va="center")

    fig.text(0.5, 0.052,
             "Bottom-right of each cell: cipher-primes p in {2,3,5,7,11,13} that divide Z. "
             "Highly-divisible Z (factorial-like 12,24,60,...) show rich superposition; "
             "prime-Z elements show minimal structure; half-shells (Mn,Gd,Cm) show 5/7-fold isolation.",
             fontsize=9, color=TYPO["muted"], ha="center", style="italic")
    fig.text(0.5, 0.030,
             "v13.1 divisor-lattice superposition extension. Generated 2026-05-19 "
             "by v13_divisor_lattice_superposition.py. "
             "Descriptive geometry; not predictive.",
             fontsize=7, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=160)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Worked-example renderer (5 elements at higher resolution)
# ---------------------------------------------------------------------------

WORKED_EXAMPLES = [
    (24, "cr",  "user worked example: Z=24 Cr (2^3 * 3)"),
    (12, "mg",  "simple composite: Z=12 Mg (2^2 * 3)"),
    (30, "zn",  "triple-prime: Z=30 Zn (2 * 3 * 5)"),
    (64, "gd",  "half-filled 4f: Z=64 Gd (2^6 -- powers-of-2 only)"),
    (92, "u",   "heavy actinide: Z=92 U (2^2 * 23 -- 23 OUT-OF-VOCAB)"),
]


def render_worked_examples(out_root: Path) -> list[Path]:
    out_root.mkdir(parents=True, exist_ok=True)
    paths = []
    for Z, slug, _desc in WORKED_EXAMPLES:
        el = load_element_v13(Z)
        if el is None:
            print(f"  worked example Z={Z} {slug} -- element data missing",
                  flush=True)
            continue
        out = out_root / f"{slug}_superposition_detail.png"
        render_divisor_lattice_superposition(el, out, high_res=True)
        paths.append(out)
    return paths


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main(targets=None, skip_per_element: bool = False,
         skip_overview: bool = False,
         skip_examples: bool = False):
    apply_library_theme()

    if not skip_per_element:
        elements = list(all_elements_v13()) if targets is None else targets
        total = len(elements)
        for i, el in enumerate(elements, 1):
            try:
                render_one(el)
                print(f"[{i:>3}/{total}] v13_04 Z={el.Z:>3} {el.symbol:>2} OK",
                      flush=True)
            except Exception as exc:  # noqa: BLE001
                print(f"[{i:>3}/{total}] v13_04 Z={el.Z:>3} {el.symbol:>2} "
                      f"FAIL: {exc}", flush=True)

    if not skip_examples:
        examples_root = ELEMENTS_ROOT / "_v13_examples"
        paths = render_worked_examples(examples_root)
        for p in paths:
            print(f"wrote worked example {p}", flush=True)

    if not skip_overview:
        OVERVIEW_ROOT.mkdir(parents=True, exist_ok=True)
        out = OVERVIEW_ROOT / "divisor_lattice_grid.png"
        render_overview_grid(out)
        print(f"wrote overview {out}", flush=True)


if __name__ == "__main__":
    import sys
    args = sys.argv[1:]
    if "--pilot" in args:
        pilot = [load_element_v13(Z) for Z in (1, 12, 24, 30, 64, 92)]
        main([el for el in pilot if el is not None],
             skip_overview=True, skip_examples=False)
    elif "--examples-only" in args:
        main(skip_per_element=True, skip_overview=True, skip_examples=False)
    elif "--overview-only" in args:
        main(skip_per_element=True, skip_overview=False, skip_examples=True)
    else:
        main()
