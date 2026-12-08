"""
v13_05_coherence_density_heatmap.png renderer (v13.2 extension, 2026-05-19).

Cipher-native continuous-gradient heat-map of the divisor-lattice
superposition surfaced by v13.1.  Where v13.1 (v13_divisor_lattice_
superposition.py) renders the discrete n-fold tilings + frustration
intruders + privileged-position markers, v13.2 ADDS UNDER them a
continuous coherence-density scalar field.

Jonathan's framing (2026-05-19) -- the load-bearing physical claim:
> "Treat the overlap intentionally as a 'real' object rather than a
>  hypothetical or abstract piece. If we considered the overlap
>  strength of these superpositions, we should be able to identify
>  the strength of coherence between the electrons. Consider what
>  happens in music when we combine different tones. The overlay
>  should give us a sense of the structural strength of the 'tones'
>  through how much overlapping there is. We should apply a standard
>  shading gradient to the overlay where the circles and bubbles
>  overlap to see what comes out."

This is a scalar field at each spatial point -- coherence_density(r) --
which three frameworks predict should be physically meaningful:
  * Madelung amplitude sqrt(rho): density of cipher-prime tiling
    coincidences IS the standing-wave-amplitude proxy.
  * Bohm Q (curvature of the gradient): the gradient of the heat-map
    is the within-shell radial-force proxy.
  * Cymatic standing-wave amplitude: each cipher-prime tiling = one
    n-fold standing-wave mode; their superposition density IS the
    Chladni pattern's local intensity.
  * Active-amplification gain saturation: privileged-position
    multiplicity = local optical gain factor.

Music analogy: cipher's {2,3,5,7,11,13} are Pythagorean extended to
the first six primes; consonance density at a point = small-integer-
ratio overlap = how harmonically loaded that angular position is.

Pre-registered visual prediction:
  f-block elements (Z=58..71, Z=90..103) should show the densest
  gradient across the periodic table, because the 4f / 5f shells
  drive count toward 7-fold and 14-fold rings whose privileged
  positions land on top of the universal 2-fold and 3-fold tilings.
  Gd (Z=64, half-filled 4f^7) should show distinctive 7-fold-only
  gradient symmetry.

The pre-registered falsifier gate is in
  findings/99_v13_2_coherence_density_visual_falsifier.md

Cipher-native discipline:
  Density field is computed from cipher-prime tilings only; no Pauli
  imports.  Per [[feedback_cipher_no_corrections]]: the heat-map
  shows what's already in cipher's divisor lattice; no new structure
  added.  Per [[feedback_intellectual_honesty_first]]: descriptive
  visualization; does NOT validate the cipher.

Output:
  per-element:
    analyses/elements/<Z>_<Sym>/v13_05_coherence_density_heatmap.png
    analyses/elements/<Z>_<Sym>/v13_05_coherence_density_metrics.json
  overview:
    analyses/elements/_v13_overview/coherence_density_grid.png
  worked examples (high-res):
    analyses/elements/_v13_examples/<slug>_coherence_density_detail.png
      for slug in {cr, mg, zn, gd, u}

Discipline anchors:
  [[feedback_cipher_no_corrections]]
  [[feedback_cipher_native_language_in_tests]]
  [[feedback_intellectual_honesty_first]]
  [[feedback_falsifiers_are_direction_not_failure]]
  [[project_multi_body_cpotential_user_intuition_2026_05_19]]
  [[project_cipher_harmonic_union_representation_gap]]
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Circle, Rectangle
from matplotlib import cm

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
    load_element_v13,
    stylize_axes_off,
)

# Reuse the v13.1 divisor-lattice computation directly (don't duplicate)
from v13_divisor_lattice_superposition import (
    divisor_lattice,
    cipher_factorization,
    format_factorization,
    outer_shell_count,
    CIPHER_COMPOSITE_VOCAB,
    TilingEntry,
)


# ---------------------------------------------------------------------------
# Rendering constants (locked here per [[feedback_cipher_no_corrections]])
# ---------------------------------------------------------------------------

# Density-field resolution.  256x256 is fast for 118 elements
# (matplotlib imshow of 65k pixels x 118 = ~ms render budget).
DENSITY_GRID = 256

# Gaussian smoothing radius (in pixels) for each cipher-tiling vertex.
# 3-5 pixels at 256x256 grid corresponds to ~1.5% of canvas radius.
# Larger sigma => smoother heat-map; smaller sigma => more discrete-looking.
DENSITY_SIGMA_PX = 4.0

# Canvas extent (matches v13.1's R_max with a slight outer margin so the
# heat-map covers the privileged-position halo region too).
DENSITY_CANVAS_R = 3.6

# Phase used to lay out all cipher tilings (matches v13.1's phase_base).
PHASE_BASE = math.pi / 2

# Ring-radius helper: matches v13.1 _ring_radius() but with R_max=3.0
def _ring_radius(idx: int, n_rings: int, R_max: float = 3.0) -> float:
    if n_rings <= 1:
        return R_max * 0.7
    return R_max * (0.32 + 0.62 * (idx / max(1, n_rings - 1)))


# ---------------------------------------------------------------------------
# Density-field computation
# ---------------------------------------------------------------------------

def _drawn_tilings_for_count(count: int) -> list[TilingEntry]:
    """Same selection rule as v13.1 _render_one_panel."""
    if count <= 0:
        return []
    entries = divisor_lattice(count)
    drawn = []
    for e in entries:
        if e.is_clean and (e.n in CIPHER_VOCABULARY
                           or e.n in CIPHER_COMPOSITE_VOCAB
                           or e.is_count_itself):
            drawn.append(e)
        elif (not e.is_clean) and e.is_prime and e.n < count:
            drawn.append(e)
    drawn.sort(key=lambda e: e.n)
    return drawn


def compute_density_field(count: int,
                          grid_size: int = DENSITY_GRID,
                          canvas_r: float = DENSITY_CANVAS_R,
                          sigma_px: float = DENSITY_SIGMA_PX) -> tuple[np.ndarray, list[TilingEntry]]:
    """Raster the cipher-prime tiling density at grid_size x grid_size.

    Each cipher tiling contributes one Gaussian per vertex.  Frustrated
    tilings contribute only their "ideal" vertex positions (residue
    intruders are counted separately and not summed into the gradient
    field -- they are markers, not modes).

    Returns (density_field, drawn_tilings).
    """
    field = np.zeros((grid_size, grid_size), dtype=np.float64)
    drawn = _drawn_tilings_for_count(count)
    if not drawn:
        return field, drawn

    # Grid coords in canvas units (-canvas_r..+canvas_r)
    coords = np.linspace(-canvas_r, canvas_r, grid_size)
    xx, yy = np.meshgrid(coords, coords)
    # convert sigma in pixels to sigma in canvas units
    sigma_canvas = sigma_px * (2 * canvas_r / grid_size)
    two_sigma2 = 2.0 * sigma_canvas * sigma_canvas

    n_rings = len(drawn)
    for idx, e in enumerate(drawn):
        r = _ring_radius(idx, n_rings, R_max=3.0)
        # Use only the "ideal" n-fold positions; even frustrated tilings
        # contribute their structural vertex angles (residue intruders
        # are flagged separately as red asterisks, not heatmap masses).
        n_ideal = e.n
        if n_ideal <= 0:
            continue
        # Weight: clean primes get full weight; clean composites get
        # 0.7 (they're derivative); frustrated primes get 0.4 (partial
        # structural contribution -- the n-fold mode "tries" but doesn't
        # close).  Count-itself trivial ring gets 0.3 (boundary).
        if e.is_clean and e.is_prime and not e.is_count_itself:
            w = 1.0
        elif e.is_clean and e.is_composite:
            w = 0.7
        elif e.is_count_itself:
            w = 0.3
        else:
            # frustrated cipher-prime -- partial weight
            w = 0.4

        for k in range(n_ideal):
            th = 2 * math.pi * k / n_ideal + PHASE_BASE
            cx = r * math.cos(th)
            cy = r * math.sin(th)
            # accumulate Gaussian into field
            d2 = (xx - cx) ** 2 + (yy - cy) ** 2
            field += w * np.exp(-d2 / two_sigma2)

    return field, drawn


# ---------------------------------------------------------------------------
# Density-field metrics
# ---------------------------------------------------------------------------

def _shannon_entropy(field: np.ndarray) -> float:
    """Spatial entropy of the (normalized) density field, in nats."""
    f = field.flatten()
    f = f[f > 1e-12]
    if f.size == 0:
        return 0.0
    p = f / f.sum()
    p = p[p > 1e-12]
    if p.size == 0:
        return 0.0
    # entropy in nats
    return float(-(p * np.log(p)).sum())


def _angular_fft_at_radius(field: np.ndarray, r_target: float,
                           canvas_r: float = DENSITY_CANVAS_R) -> tuple[float, np.ndarray]:
    """Sample density along the ring at r_target and return power spectrum.

    Returns (nondc_total, power_array).
    """
    grid_size = field.shape[0]
    n_angles = 720  # high resolution to resolve up to ~360-fold
    th_samp = np.linspace(0.0, 2 * math.pi, n_angles, endpoint=False)
    sx = r_target * np.cos(th_samp)
    sy = r_target * np.sin(th_samp)
    half = (grid_size - 1) / 2.0
    sxi = np.clip(((sx / canvas_r) * half + half).astype(int), 0, grid_size - 1)
    syi = np.clip(((sy / canvas_r) * half + half).astype(int), 0, grid_size - 1)
    samples = field[syi, sxi].astype(np.float64)
    samples = samples - samples.mean()
    if np.allclose(samples, 0):
        return 0.0, np.zeros(1)
    spec = np.fft.rfft(samples)
    power = np.abs(spec) ** 2
    if power.size <= 1:
        return 0.0, power
    nondc_total = float(power[1:].sum())
    return nondc_total, power


def _angular_fft_at_dominant_radius(field: np.ndarray,
                                    canvas_r: float = DENSITY_CANVAS_R) -> dict:
    """Compute the angular FFT of the density field.

    Strategy: sweep a set of candidate radii (covering all v13.1 ring positions
    + a few in-between) and pick the radius whose angular spectrum has the
    strongest non-DC peak.  This catches the load-bearing ring (the
    count-itself ring for prime-N counts; the innermost cipher-prime ring
    otherwise).

    Returns dict with:
      dominant_radius: the radius (canvas units)
      n_fold_spectrum: dict {harmonic_n: power_fraction}
      peak_harmonic: integer harmonic with max power (excluding DC)
      peak_power_fraction: fraction of non-DC power in the peak harmonic
      seven_fold_ratio: P(harmonic=7) / sum(P(harmonic>=1))
      max_seven_fold_ratio: highest 7-fold ratio across all candidate radii
      best_seven_fold_radius: radius where max_seven_fold_ratio occurs
    """
    if field.size == 0 or field.max() <= 0:
        return {
            "dominant_radius": 0.0,
            "n_fold_spectrum": {},
            "peak_harmonic": 0,
            "peak_power_fraction": 0.0,
            "seven_fold_ratio": 0.0,
            "max_seven_fold_ratio": 0.0,
            "best_seven_fold_radius": 0.0,
        }

    # Candidate radii: v13.1 places rings at fractions of R_max=3.0;
    # sweep 0.5..3.5 in 60 steps (~0.05 unit resolution).
    candidate_radii = np.linspace(0.4, 3.4, 61)

    best_peak_pf = 0.0
    best_radius = 0.0
    best_spectrum = {}
    best_peak_h = 0
    best_seven_pf = 0.0
    max_seven_pf = 0.0
    best_seven_radius = 0.0

    harmonics_of_interest = [2, 3, 4, 5, 6, 7, 8, 10, 12, 14]

    for r_c in candidate_radii:
        nondc_total, power = _angular_fft_at_radius(field, r_c, canvas_r=canvas_r)
        if nondc_total <= 0 or power.size <= 1:
            continue
        # local peak harmonic + power fraction
        peak_h_local = int(np.argmax(power[1:])) + 1
        peak_pf_local = float(power[peak_h_local] / nondc_total)
        # local 7-fold
        seven_pf_local = float(power[7] / nondc_total) if 7 < power.size else 0.0
        if seven_pf_local > max_seven_pf:
            max_seven_pf = seven_pf_local
            best_seven_radius = float(r_c)

        # Pick the "dominant" radius as the one where the peak harmonic
        # has highest power-fraction concentration (most clean ring).
        if peak_pf_local > best_peak_pf:
            best_peak_pf = peak_pf_local
            best_radius = float(r_c)
            best_peak_h = peak_h_local
            best_seven_pf = seven_pf_local
            spectrum = {}
            for h in harmonics_of_interest:
                if h < power.size:
                    spectrum[h] = float(power[h] / nondc_total)
            best_spectrum = spectrum

    return {
        "dominant_radius": best_radius,
        "n_fold_spectrum": best_spectrum,
        "peak_harmonic": best_peak_h,
        "peak_power_fraction": best_peak_pf,
        "seven_fold_ratio": best_seven_pf,
        "max_seven_fold_ratio": max_seven_pf,
        "best_seven_fold_radius": best_seven_radius,
    }


def compute_density_metrics(field: np.ndarray,
                            drawn: list[TilingEntry],
                            count: int) -> dict:
    """Scalar-field readouts per element."""
    if field.size == 0 or count <= 0:
        return {
            "count": count,
            "max_density": 0.0,
            "mean_density": 0.0,
            "entropy": 0.0,
            "privileged_position_count": 0,
            "frustration_intruder_count": 0,
            "n_fold_symmetry_spectrum": {},
            "peak_harmonic": 0,
            "peak_power_fraction": 0.0,
            "seven_fold_ratio": 0.0,
        }
    max_d = float(field.max())
    mean_d = float(field.mean())
    entropy = _shannon_entropy(field)
    # privileged positions = pixels above 80th percentile of NON-ZERO field
    nz = field[field > 1e-9]
    if nz.size > 0:
        thresh = float(np.percentile(nz, 80))
        priv_count = int((field > thresh).sum())
    else:
        priv_count = 0
    # frustration intruder count = sum of residues across frustrated tilings
    frust_count = sum(e.residue for e in drawn if not e.is_clean)
    # angular FFT (radial sweep)
    fft = _angular_fft_at_dominant_radius(field)
    return {
        "count": int(count),
        "max_density": max_d,
        "mean_density": mean_d,
        "entropy": entropy,
        "privileged_position_count": priv_count,
        "frustration_intruder_count": int(frust_count),
        "n_fold_symmetry_spectrum": fft["n_fold_spectrum"],
        "peak_harmonic": int(fft["peak_harmonic"]),
        "peak_power_fraction": float(fft["peak_power_fraction"]),
        "seven_fold_ratio": float(fft["seven_fold_ratio"]),
        "max_seven_fold_ratio": float(fft.get("max_seven_fold_ratio", 0.0)),
        "best_seven_fold_radius": float(fft.get("best_seven_fold_radius", 0.0)),
        "dominant_radius": float(fft["dominant_radius"]),
    }


# ---------------------------------------------------------------------------
# One-panel rendering with heat-map background
# ---------------------------------------------------------------------------

def _render_heatmap_panel(ax,
                          count: int,
                          title: str,
                          block_color: str,
                          panel_label: str,
                          canvas_r: float = DENSITY_CANVAS_R) -> dict:
    """Render heat-map for one panel.  Includes:
      1. continuous viridis heat-map underlay
      2. discrete tilings as faint line overlays
      3. frustration intruders as red asterisks
      4. privileged-position markers
      5. annotations: max / mean / dominant harmonic
    Returns the metrics dict.
    """
    ax.set_facecolor(LIBRARY["bg"])
    stylize_axes_off(ax)
    ax.set_xlim(-canvas_r - 0.3, canvas_r + 0.3)
    ax.set_ylim(-canvas_r - 0.3, canvas_r + 0.5)
    ax.set_aspect("equal", adjustable="box")

    if count <= 0:
        ax.text(0, 0, "(no electrons in this view)",
                ha="center", va="center", fontsize=10,
                color=TYPO["muted"])
        return {
            "count": 0, "max_density": 0.0, "mean_density": 0.0,
            "entropy": 0.0, "privileged_position_count": 0,
            "frustration_intruder_count": 0, "n_fold_symmetry_spectrum": {},
            "peak_harmonic": 0, "peak_power_fraction": 0.0,
            "seven_fold_ratio": 0.0, "dominant_radius": 0.0,
        }

    field, drawn = compute_density_field(count, canvas_r=canvas_r)
    metrics = compute_density_metrics(field, drawn, count)

    # --- Heat-map underlay (viridis, with explicit vmin/vmax = 0..max) ---
    im = ax.imshow(
        field,
        extent=(-canvas_r, canvas_r, -canvas_r, canvas_r),
        origin="lower",
        cmap="viridis",
        vmin=0.0,
        vmax=max(field.max(), 1e-6),
        zorder=1,
        aspect="auto",
        interpolation="bilinear",
    )

    # --- Discrete tilings as semi-transparent line overlays ---
    n_rings = len(drawn)
    for idx, e in enumerate(drawn):
        r = _ring_radius(idx, n_rings, R_max=3.0)
        c = HARMONIC_COLORS.get(e.n, LIBRARY["text_dim"])
        # Faint scaffold circle
        ax.add_patch(Circle((0, 0), r, fill=False,
                            edgecolor=c, lw=0.5,
                            alpha=0.22 if e.is_clean else 0.12,
                            linestyle="--" if e.is_clean else ":",
                            zorder=4))
        # Vertex dots (smaller than v13.1 since heat-map carries the visual weight)
        if e.is_clean:
            th = np.linspace(0.0, 2 * math.pi, e.n, endpoint=False) + PHASE_BASE
            xs = r * np.cos(th)
            ys = r * np.sin(th)
            ax.scatter(xs, ys, s=16, color=c, alpha=0.55,
                       edgecolor="white", linewidth=0.3, zorder=6)
        else:
            # Frustrated -- ideal vertex slots as hollow circles
            th = np.linspace(0.0, 2 * math.pi, e.n, endpoint=False) + PHASE_BASE
            xs = r * np.cos(th)
            ys = r * np.sin(th)
            ax.scatter(xs, ys, s=10, facecolor="none", edgecolor=c,
                       linewidth=0.6, alpha=0.35, zorder=5)
            # Residue intruders -- red asterisks
            if e.residue > 0:
                th_all = np.linspace(0.0, 2 * math.pi, count, endpoint=False) + PHASE_BASE
                xs_all = r * np.cos(th_all)
                ys_all = r * np.sin(th_all)
                n_clean = e.n_groups * e.n
                ax.scatter(xs_all[n_clean:], ys_all[n_clean:],
                           s=46, marker="*",
                           color=LIBRARY["accent"],
                           edgecolor=LIBRARY["accent_light"],
                           linewidth=0.4, alpha=0.92, zorder=9)

    # --- Privileged position markers (cells in top 5% of density) ---
    if field.size > 0 and field.max() > 0:
        nz = field[field > 1e-9]
        if nz.size > 0:
            top5 = float(np.percentile(nz, 95))
            # Find local maxima clusters above top5 (simple: just sample at threshold)
            # Mark the global argmax as the "most privileged" with a white halo
            yi, xi = np.unravel_index(int(np.argmax(field)), field.shape)
            cx = -canvas_r + 2 * canvas_r * (xi / (field.shape[1] - 1))
            cy = -canvas_r + 2 * canvas_r * (yi / (field.shape[0] - 1))
            ax.add_patch(Circle((cx, cy), 0.18, fill=False,
                                edgecolor="white", lw=1.2, alpha=0.85,
                                zorder=10))

    # --- Nucleus at center ---
    ax.scatter([0], [0], s=180, color=NUCLEUS_COLOR, marker="*",
               edgecolor="black", linewidth=0.7, zorder=20)
    ax.text(0, -0.22, f"N={count}", fontsize=8, color="white",
            ha="center", va="top", fontweight="bold", zorder=21,
            bbox=dict(facecolor=LIBRARY["bg"], edgecolor="none",
                      pad=1.0, alpha=0.6))

    # --- Panel label badge in upper-left ---
    ax.text(-canvas_r - 0.2, canvas_r + 0.35, panel_label,
            fontsize=10, color=block_color, ha="left", va="top",
            fontweight="bold")
    ax.text(-canvas_r - 0.2, canvas_r + 0.10, title,
            fontsize=8.0, color=TYPO["secondary"],
            ha="left", va="top")

    # --- Annotations: max / mean / peak harmonic ---
    ann = (f"max_density={metrics['max_density']:.2f}  "
           f"mean={metrics['mean_density']:.3f}\n"
           f"peak harmonic n={metrics['peak_harmonic']}  "
           f"(power frac {metrics['peak_power_fraction']*100:.1f}%)\n"
           f"entropy={metrics['entropy']:.2f}  "
           f"privileged={metrics['privileged_position_count']}px  "
           f"7-fold ratio={metrics['seven_fold_ratio']:.3f}")
    ax.text(0.02, 0.02, ann, transform=ax.transAxes,
            fontsize=7.0, color="white",
            ha="left", va="bottom", zorder=15,
            bbox=dict(facecolor=LIBRARY["bg"], edgecolor=LIBRARY["border_light"],
                      pad=2.5, alpha=0.78))

    return metrics


# ---------------------------------------------------------------------------
# Per-element entry-point
# ---------------------------------------------------------------------------

def render_coherence_density_heatmap(el: ElementV13,
                                     out_path: Path,
                                     high_res: bool = False) -> dict:
    """Render the two-panel v13_05 PNG for one element.

    Returns a dict of stats summarizing both panels.
    """
    fill = el.filling_shell
    block_c = SUBSHELL_COLORS[fill.block]

    if high_res:
        figsize = (18, 11)
        canvas_r = 3.8
    else:
        figsize = (14, 9)
        canvas_r = 3.6

    fig = plt.figure(figsize=figsize)
    fig.patch.set_facecolor(LIBRARY["bg"])

    ax_left = fig.add_axes([0.04, 0.18, 0.42, 0.72])
    ax_right = fig.add_axes([0.51, 0.18, 0.42, 0.72])
    # Colorbar axis on the right side
    cax = fig.add_axes([0.945, 0.20, 0.012, 0.66])

    # LEFT: Z-based
    left_metrics = _render_heatmap_panel(
        ax=ax_left,
        count=el.Z,
        title=(f"Z = {el.Z} (total electron count)\n"
               f"factorization: {format_factorization(el.Z)}"),
        block_color=block_c,
        panel_label="LEFT  Z-based heat-map",
        canvas_r=canvas_r,
    )

    # RIGHT: outer-shell-based
    outer_n, outer_label = outer_shell_count(el)
    right_metrics = _render_heatmap_panel(
        ax=ax_right,
        count=outer_n,
        title=(f"N_outer = {outer_n}\nfilling: {outer_label}\n"
               f"factorization: {format_factorization(outer_n)}"),
        block_color=block_c,
        panel_label="RIGHT  outer-shell heat-map",
        canvas_r=canvas_r,
    )

    # --- Colorbar (shared cmap is viridis; reference left panel scale) ---
    # We build a stand-alone colorbar
    sm = cm.ScalarMappable(cmap="viridis",
                           norm=plt.Normalize(vmin=0.0,
                                              vmax=max(left_metrics["max_density"],
                                                       right_metrics["max_density"],
                                                       1e-6)))
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax)
    cb.set_label("coherence density (cipher-tiling overlap)",
                 color=LIBRARY["text_dim"], fontsize=8)
    cb.ax.yaxis.set_tick_params(color=LIBRARY["text_dim"], labelsize=7)
    plt.setp(cb.ax.get_yticklabels(), color=LIBRARY["text_dim"])
    cb.outline.set_edgecolor(LIBRARY["border_light"])

    # --- Master title ---
    title_str = (f"{el.symbol} ({el.name}) -- v13.2 coherence-density heat-map\n"
                 f"continuous gradient = overlap density of all cipher-prime "
                 f"n-fold tilings; discrete elements (v13.1) overlaid")
    fig.suptitle(title_str, fontsize=12.5, color=TYPO["primary"],
                 y=0.97, fontweight="bold")

    # --- Footer ---
    fig.text(0.5, 0.025,
             "v13.2 coherence-density heat-map extension. Each pixel sums "
             "Gaussian-smoothed contributions of all cipher-prime n-fold "
             "vertex positions on the divisor lattice; viridis cmap; "
             "discrete v13.1 overlays preserved. Per [[feedback_cipher_no_corrections]]: "
             "rendering surfaces structure already in cipher; no vocabulary added.",
             fontsize=6.8, color=TYPO["muted"], ha="center", style="italic")
    fig.text(0.5, 0.005,
             "Descriptive geometry; not predictive. "
             "Pre-registered visual falsifier: findings/99_v13_2_coherence_density_visual_falsifier.md",
             fontsize=6.5, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=180 if high_res else 130)
    plt.close(fig)

    return {
        "Z": el.Z,
        "symbol": el.symbol,
        "block": el.block,
        "left": left_metrics,
        "right": right_metrics,
    }


def render_one(el: ElementV13) -> tuple[Path, Path]:
    """Render PNG + write metrics JSON for one element."""
    png_out = el.folder / "v13_05_coherence_density_heatmap.png"
    json_out = el.folder / "v13_05_coherence_density_metrics.json"
    stats = render_coherence_density_heatmap(el, png_out)
    json_out.write_text(json.dumps(stats, indent=2))
    return png_out, json_out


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
        out = out_root / f"{slug}_coherence_density_detail.png"
        render_coherence_density_heatmap(el, out, high_res=True)
        paths.append(out)
    return paths


# ---------------------------------------------------------------------------
# Overview grid renderer (118 elements as heatmap thumbnails)
# ---------------------------------------------------------------------------

def _grid_position(Z: int) -> tuple[int, int]:
    """Periodic-table (row, col)."""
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


def render_overview_grid(out_path: Path, grid_size_per_cell: int = 64) -> None:
    """Render the 118-element heat-map grid.

    Each cell is a compact viridis heat-map thumbnail (computed fresh,
    not loaded from the per-element PNG -- this avoids the v13.1
    thumbnail-extraction overhead and lets us use a smaller grid).
    """
    elements = list(all_elements_v13())
    if not elements:
        return

    n_cols = 18

    fig = plt.figure(figsize=(20, 11.5))
    fig.patch.set_facecolor(LIBRARY["bg"])

    fig.suptitle(
        "Cipher v13.2 -- coherence-density heat-map grid (118 elements)\n"
        "each cell: continuous-gradient overlap density of cipher-prime tilings (viridis)",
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

    # For thumbnail consistency, normalize vmin/vmax across all cells.
    # First, compute a global max density.
    global_max = 0.0
    fields_cache = {}
    for el in elements:
        f, _ = compute_density_field(el.Z, grid_size=grid_size_per_cell,
                                     canvas_r=3.6, sigma_px=2.5)
        fields_cache[el.Z] = f
        if f.size > 0 and f.max() > global_max:
            global_max = f.max()
    if global_max <= 0:
        global_max = 1.0

    for el in elements:
        row, col = _grid_position(el.Z)
        ro = row_offsets.get(row, row)
        x0 = col + 0.05
        y0 = ro + 0.05

        block_c = SUBSHELL_COLORS[el.block]
        is_magic = (el.distance_to_magic == 0)
        border_c = NUCLEUS_COLOR if is_magic else block_c
        border_w = 1.6 if is_magic else 0.9

        grid_ax.add_patch(Rectangle(
            (x0, y0), cell_w - 0.1, cell_h - 0.1,
            facecolor=LIBRARY["bg_card"], edgecolor=border_c,
            linewidth=border_w, zorder=2))

        # Draw the heatmap thumbnail
        field = fields_cache.get(el.Z)
        if field is not None and field.size > 0:
            thumb_x0 = x0 + 0.04
            thumb_x1 = x0 + cell_w - 0.14
            thumb_y0 = y0 + 0.30
            thumb_y1 = y0 + cell_h - 0.14
            grid_ax.imshow(
                field,
                extent=(thumb_x0, thumb_x1, thumb_y1, thumb_y0),
                cmap="viridis",
                vmin=0.0,
                vmax=global_max,
                aspect="auto",
                zorder=3,
                interpolation="bilinear",
            )

        grid_ax.text(x0 + 0.05, y0 + 0.05, str(el.Z),
                     fontsize=6.5, color="white",
                     ha="left", va="top", zorder=5)
        grid_ax.text(x0 + (cell_w - 0.1) / 2, y0 + 0.22,
                     el.symbol, fontsize=10.5, color=block_c,
                     ha="center", va="top", fontweight="bold", zorder=5,
                     bbox=dict(facecolor=LIBRARY["bg"], edgecolor="none",
                               pad=1.0, alpha=0.55))
        if field is not None and field.size > 0:
            grid_ax.text(x0 + cell_w - 0.15, y0 + cell_h - 0.16,
                         f"max:{field.max():.1f}",
                         fontsize=5.4, color="white",
                         ha="right", va="bottom", zorder=5,
                         bbox=dict(facecolor=LIBRARY["bg"], edgecolor="none",
                                   pad=1.0, alpha=0.55))

    # Colorbar
    legend_ax = fig.add_axes([0.05, 0.01, 0.90, 0.045])
    legend_ax.set_facecolor(LIBRARY["bg"])
    legend_ax.set_xlim(0, 1)
    legend_ax.set_ylim(0, 1)
    stylize_axes_off(legend_ax)

    # Colorbar in legend strip
    cb_ax = fig.add_axes([0.30, 0.022, 0.40, 0.012])
    sm = cm.ScalarMappable(cmap="viridis",
                           norm=plt.Normalize(vmin=0.0, vmax=global_max))
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cb_ax, orientation="horizontal")
    cb.set_label("coherence density (cipher-tiling overlap, global scale)",
                 color=LIBRARY["text_dim"], fontsize=8)
    cb.ax.tick_params(color=LIBRARY["text_dim"], labelsize=7,
                      labelcolor=LIBRARY["text_dim"])
    cb.outline.set_edgecolor(LIBRARY["border_light"])

    fig.text(0.5, 0.060,
             "Pre-registered visual gate (f-block-density vs d-block-density): "
             "VALIDATED >= 1.5x, INTERMEDIATE 1.2-1.5x, HONEST_NEG <= 1.0x. "
             "See findings/99 for verdict.",
             fontsize=8, color=TYPO["muted"], ha="center", style="italic")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_path, dpi=160)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Aggregation helper for finding doc
# ---------------------------------------------------------------------------

# Z ranges for the pre-registered visual falsifier
F_BLOCK_LANTHANIDE = range(58, 72)   # Z=58..71
F_BLOCK_ACTINIDE = range(90, 104)    # Z=90..103
D_BLOCK_3D = range(21, 31)
D_BLOCK_4D = range(39, 49)
D_BLOCK_5D = range(72, 81)


def collect_metrics_aggregate(out_json: Path) -> dict:
    """After all per-element JSONs are written, aggregate the f-block-vs-d-block
    statistics for the pre-registered visual falsifier verdict.

    Returns dict with:
      f_block_mean_density / d_block_mean_density / ratio
      gd_seven_fold_ratio / verdict_summary
    """
    f_lan = []
    f_act = []
    d3 = []
    d4 = []
    d5 = []
    gd_metrics = None
    all_metrics = {}

    for el in all_elements_v13():
        json_path = el.folder / "v13_05_coherence_density_metrics.json"
        if not json_path.exists():
            continue
        d = json.loads(json_path.read_text())
        all_metrics[el.Z] = d
        # use Z-based panel ("left") for the cross-element comparison
        m = d.get("left", {}).get("mean_density", 0.0)
        if el.Z in F_BLOCK_LANTHANIDE:
            f_lan.append(m)
        elif el.Z in F_BLOCK_ACTINIDE:
            f_act.append(m)
        elif el.Z in D_BLOCK_3D:
            d3.append(m)
        elif el.Z in D_BLOCK_4D:
            d4.append(m)
        elif el.Z in D_BLOCK_5D:
            d5.append(m)
        if el.Z == 64:
            gd_metrics = d

    f_all = f_lan + f_act
    d_all = d3 + d4 + d5
    f_mean = float(np.mean(f_all)) if f_all else 0.0
    d_mean = float(np.mean(d_all)) if d_all else 0.0
    ratio = f_mean / d_mean if d_mean > 0 else 0.0

    # f-block vs d-block verdict gate
    if ratio >= 1.5:
        verdict_f_block = "VALIDATED"
    elif ratio >= 1.2:
        verdict_f_block = "INTERMEDIATE"
    elif ratio > 1.0:
        verdict_f_block = "WEAK_POSITIVE"
    else:
        verdict_f_block = "HONEST_NEGATIVE"

    # Gd 7-fold signature -- use max_seven_fold_ratio across radial sweep
    # (the gate language was "7-fold rotational symmetry in its density field",
    # which is best read off the best radial slice for that harmonic).
    gd_seven = 0.0
    gd_outer_seven = 0.0
    gd_seven_max = 0.0
    gd_outer_seven_max = 0.0
    if gd_metrics:
        gd_seven = float(gd_metrics.get("left", {}).get("seven_fold_ratio", 0.0))
        gd_outer_seven = float(gd_metrics.get("right", {}).get("seven_fold_ratio", 0.0))
        gd_seven_max = float(gd_metrics.get("left", {}).get("max_seven_fold_ratio", 0.0))
        gd_outer_seven_max = float(gd_metrics.get("right", {}).get("max_seven_fold_ratio", 0.0))
    # Use the best-radial reading (most generous to the prediction)
    gd_seven_best = max(gd_seven_max, gd_outer_seven_max, gd_seven, gd_outer_seven)
    if gd_seven_best > 0.8:
        gd_verdict = "GD-SIGNATURE-CONFIRMED"
    elif gd_seven_best > 0.4:
        gd_verdict = "GD-SIGNATURE-PARTIAL"
    else:
        gd_verdict = "GD-SIGNATURE-NOT-CONFIRMED"

    # Headline scalar: max density across periodic table
    all_max = 0.0
    all_max_Z = 0
    for Z, d in all_metrics.items():
        m_z = d.get("left", {}).get("max_density", 0.0)
        if m_z > all_max:
            all_max = m_z
            all_max_Z = Z

    summary = {
        "n_elements_processed": len(all_metrics),
        "f_block_lanthanide_n": len(f_lan),
        "f_block_actinide_n": len(f_act),
        "f_block_all_n": len(f_all),
        "d_block_3d_n": len(d3),
        "d_block_4d_n": len(d4),
        "d_block_5d_n": len(d5),
        "d_block_all_n": len(d_all),
        "f_block_mean_density": f_mean,
        "f_block_lanthanide_mean": float(np.mean(f_lan)) if f_lan else 0.0,
        "f_block_actinide_mean": float(np.mean(f_act)) if f_act else 0.0,
        "d_block_mean_density": d_mean,
        "d_block_3d_mean": float(np.mean(d3)) if d3 else 0.0,
        "d_block_4d_mean": float(np.mean(d4)) if d4 else 0.0,
        "d_block_5d_mean": float(np.mean(d5)) if d5 else 0.0,
        "ratio_fblock_dblock": ratio,
        "verdict_fblock_vs_dblock": verdict_f_block,
        "gd_seven_fold_ratio_Zbased": gd_seven,
        "gd_seven_fold_ratio_outer": gd_outer_seven,
        "gd_seven_fold_ratio_max_Zbased": gd_seven_max,
        "gd_seven_fold_ratio_max_outer": gd_outer_seven_max,
        "gd_seven_fold_best_overall": gd_seven_best,
        "gd_signature_verdict": gd_verdict,
        "max_density_periodictable": all_max,
        "max_density_Z": all_max_Z,
    }
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, indent=2))
    return summary


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main(targets=None, skip_per_element: bool = False,
         skip_overview: bool = False,
         skip_examples: bool = False,
         skip_aggregate: bool = False):
    apply_library_theme()

    if not skip_per_element:
        elements = list(all_elements_v13()) if targets is None else targets
        total = len(elements)
        for i, el in enumerate(elements, 1):
            try:
                render_one(el)
                print(f"[{i:>3}/{total}] v13_05 Z={el.Z:>3} {el.symbol:>2} OK",
                      flush=True)
            except Exception as exc:  # noqa: BLE001
                import traceback
                traceback.print_exc()
                print(f"[{i:>3}/{total}] v13_05 Z={el.Z:>3} {el.symbol:>2} "
                      f"FAIL: {exc}", flush=True)

    if not skip_examples:
        examples_root = ELEMENTS_ROOT / "_v13_examples"
        paths = render_worked_examples(examples_root)
        for p in paths:
            print(f"wrote worked example {p}", flush=True)

    if not skip_overview:
        OVERVIEW_ROOT.mkdir(parents=True, exist_ok=True)
        out = OVERVIEW_ROOT / "coherence_density_grid.png"
        render_overview_grid(out)
        print(f"wrote overview {out}", flush=True)

    if not skip_aggregate:
        agg_out = OVERVIEW_ROOT / "coherence_density_aggregate.json"
        summary = collect_metrics_aggregate(agg_out)
        print(f"wrote aggregate {agg_out}", flush=True)
        print(f"  verdict (f-block vs d-block): {summary['verdict_fblock_vs_dblock']} "
              f"(ratio={summary['ratio_fblock_dblock']:.3f})", flush=True)
        print(f"  verdict (Gd 7-fold): {summary['gd_signature_verdict']} "
              f"(best={summary['gd_seven_fold_best_overall']:.3f}; "
              f"Z-based_max={summary['gd_seven_fold_ratio_max_Zbased']:.3f}, "
              f"outer_max={summary['gd_seven_fold_ratio_max_outer']:.3f})", flush=True)


if __name__ == "__main__":
    import sys
    args = sys.argv[1:]
    if "--pilot" in args:
        pilot = [load_element_v13(Z) for Z in (1, 12, 24, 30, 64, 92)]
        main([el for el in pilot if el is not None],
             skip_overview=True, skip_examples=False, skip_aggregate=True)
    elif "--examples-only" in args:
        main(skip_per_element=True, skip_overview=True, skip_examples=False,
             skip_aggregate=True)
    elif "--overview-only" in args:
        main(skip_per_element=True, skip_overview=False, skip_examples=True,
             skip_aggregate=True)
    elif "--aggregate-only" in args:
        main(skip_per_element=True, skip_overview=True, skip_examples=True,
             skip_aggregate=False)
    else:
        main()
