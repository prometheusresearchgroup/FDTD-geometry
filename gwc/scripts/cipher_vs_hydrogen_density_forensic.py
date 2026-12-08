"""Forensic test: cipher vertex positions vs hydrogen-like orbital |ψ|² peaks.

Per user 2026-05-20: stop testing against synthetic |Y_ℓ^m|² and test against
the real-atomic-density target — hydrogen-like atomic orbitals have closed-form
wavefunctions, exact peak positions, and represent the QM prediction at
maximum cleanliness.  Whatever discrepancy or alignment we see is data, not
hypothesis.

Test setup:
  For each ℓ ∈ {1, 2, 3}:
    For each m ∈ {-ℓ, ..., +ℓ}:
      Compute |Re(Y_ℓ^m)|² (real spherical harmonic squared)
      Find local maxima positions on the unit sphere
    Combine peaks across all m's → "the orbital peak set"
    Get cipher canonical_pts(2(2ℓ+1)) — the cipher's prediction for full shell
    Compute angular distance from each cipher vertex to nearest QM peak
    Report:
      - Match count: cipher vertices within X° of a QM peak
      - Mean angular distance
      - Coverage: fraction of QM peaks covered by some cipher vertex

If cipher vertices land on QM peaks, that confirms cipher reads QM angular
antinodes.  If they don't, cipher reads something else — and we know exactly
HOW MUCH else, which is forensic data.

Output:
  - analyses/cipher_vs_hydrogen_forensic/forensic_table.txt
  - analyses/cipher_vs_hydrogen_forensic/shell_{ell}_peak_comparison.png
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from scipy.special import sph_harm_y as _sph_harm_y

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from _v13_common import (  # noqa: E402
    LIBRARY,
    apply_library_theme,
    canonical_pts,
)

REPO_ROOT = SCRIPTS_DIR.parent
OUTPUT_DIR = REPO_ROOT / "analyses" / "cipher_vs_hydrogen_forensic"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def real_sph_harm(ell, m, theta, phi):
    Y = _sph_harm_y(ell, abs(m), theta, phi)
    if m > 0:
        return math.sqrt(2.0) * np.real(Y)
    if m < 0:
        return math.sqrt(2.0) * np.imag(Y)
    return np.real(Y)


def find_angular_peaks(ell, m, n_theta=180, n_phi=360, min_relative=0.5):
    """Find positions of local maxima of |Re(Y_ℓ^m)|² on the unit sphere.

    Returns array of (theta, phi) for each peak.
    """
    theta = np.linspace(1e-4, np.pi - 1e-4, n_theta)
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    TH, PH = np.meshgrid(theta, phi, indexing="ij")
    Y = real_sph_harm(ell, m, TH, PH)
    intensity = Y ** 2
    field_max = intensity.max()
    if field_max < 1e-12:
        return np.empty((0, 2))

    # Find local maxima: pixels higher than all 8 neighbors AND above threshold
    peaks = []
    for i in range(1, n_theta - 1):
        for j in range(n_phi):
            val = intensity[i, j]
            if val < min_relative * field_max:
                continue
            jm1 = (j - 1) % n_phi
            jp1 = (j + 1) % n_phi
            neighbors = [
                intensity[i - 1, jm1], intensity[i - 1, j], intensity[i - 1, jp1],
                intensity[i, jm1], intensity[i, jp1],
                intensity[i + 1, jm1], intensity[i + 1, j], intensity[i + 1, jp1],
            ]
            if val >= max(neighbors):
                peaks.append((TH[i, j], PH[i, j]))
    return np.array(peaks) if peaks else np.empty((0, 2))


def angular_to_cartesian(theta, phi):
    return np.array([
        math.sin(theta) * math.cos(phi),
        math.sin(theta) * math.sin(phi),
        math.cos(theta),
    ])


def angular_distance(p1, p2):
    """Angular distance (in degrees) between two unit-sphere positions."""
    n1 = p1 / max(np.linalg.norm(p1), 1e-12)
    n2 = p2 / max(np.linalg.norm(p2), 1e-12)
    dot = max(-1.0, min(1.0, float(np.dot(n1, n2))))
    return math.degrees(math.acos(dot))


def project_to_sphere(pts):
    """Radial projection of cipher vertices to the unit sphere.

    Origin-coincident points are placed at +z by convention (only matters for
    nearest-neighbor distance lookup; n=1 case is reported separately).
    """
    radii = np.linalg.norm(pts, axis=1)
    out = np.zeros_like(pts)
    for i, (p, r) in enumerate(zip(pts, radii)):
        if r < 1e-9:
            out[i] = np.array([0, 0, 1])  # sentinel: at-origin marker
        else:
            out[i] = p / r
    return out, radii


def analyze_shell(ell):
    """Compute QM peak set for a full ℓ shell and compare to cipher vertices."""
    n_shell = 2 * (2 * ell + 1)
    cipher_pts = canonical_pts(n_shell, r=1.0)
    cipher_on_sphere, cipher_radii = project_to_sphere(cipher_pts)

    # Build QM peak set across all m
    all_peaks_cart = []
    per_m_counts = {}
    for m in range(-ell, ell + 1):
        peaks_angular = find_angular_peaks(ell, m)
        per_m_counts[m] = len(peaks_angular)
        for (th, ph) in peaks_angular:
            all_peaks_cart.append(angular_to_cartesian(th, ph))
    if len(all_peaks_cart) == 0:
        return None
    all_peaks_cart = np.array(all_peaks_cart)

    # Dedupe peaks closer than 5° of each other
    dedup_peaks = []
    for p in all_peaks_cart:
        if all(angular_distance(p, q) > 5.0 for q in dedup_peaks):
            dedup_peaks.append(p)
    dedup_peaks = np.array(dedup_peaks)

    # For each cipher vertex, find nearest QM peak
    cipher_distances = []
    cipher_origin_count = 0
    for i, c in enumerate(cipher_on_sphere):
        if cipher_radii[i] < 1e-9:
            cipher_origin_count += 1
            cipher_distances.append(float("nan"))  # at-nucleus, no angular distance
            continue
        dists = [angular_distance(c, p) for p in dedup_peaks]
        cipher_distances.append(min(dists))

    # For each QM peak, find nearest cipher vertex (coverage)
    qm_peak_distances = []
    nonorigin_cipher = cipher_on_sphere[cipher_radii > 1e-9]
    for p in dedup_peaks:
        if len(nonorigin_cipher) == 0:
            qm_peak_distances.append(float("nan"))
            continue
        dists = [angular_distance(p, c) for c in nonorigin_cipher]
        qm_peak_distances.append(min(dists))

    valid_cipher = [d for d in cipher_distances if not math.isnan(d)]
    mean_cipher_dist = float(np.mean(valid_cipher)) if valid_cipher else float("nan")
    mean_peak_dist = float(np.mean(qm_peak_distances)) if qm_peak_distances else float("nan")

    return {
        "ell": ell,
        "n_shell": n_shell,
        "cipher_pts": cipher_pts,
        "cipher_on_sphere": cipher_on_sphere,
        "cipher_radii": cipher_radii,
        "cipher_origin_count": cipher_origin_count,
        "cipher_distances_to_qm": cipher_distances,
        "qm_peaks_cartesian": dedup_peaks,
        "qm_peak_distances_to_cipher": qm_peak_distances,
        "per_m_peak_counts": per_m_counts,
        "mean_cipher_to_qm_deg": mean_cipher_dist,
        "mean_qm_to_cipher_deg": mean_peak_dist,
        "n_qm_peaks": len(dedup_peaks),
    }


def render_shell_comparison(result, output_path):
    apply_library_theme()
    ell = result["ell"]
    fig = plt.figure(figsize=(11, 5.5), facecolor=LIBRARY["bg"])
    ax = fig.add_subplot(1, 1, 1, projection="3d")
    ax.set_facecolor(LIBRARY["bg"])

    # Faint sphere
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(0, np.pi, 30)
    X = np.outer(np.cos(u), np.sin(v))
    Y = np.outer(np.sin(u), np.sin(v))
    Z = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_surface(X, Y, Z, color=LIBRARY["blue"], alpha=0.08,
                    edgecolor="none", shade=False)

    # QM peaks (red)
    qm = result["qm_peaks_cartesian"]
    if len(qm) > 0:
        ax.scatter(qm[:, 0] * 1.05, qm[:, 1] * 1.05, qm[:, 2] * 1.05,
                   c=LIBRARY["accent"], s=120, marker="o",
                   edgecolors=LIBRARY["text"], linewidths=0.6,
                   label=f"QM peaks (n={len(qm)})", zorder=10)

    # Cipher vertices (gold)
    cipher_pts = result["cipher_pts"]
    nonzero = result["cipher_radii"] > 1e-9
    ax.scatter(cipher_pts[nonzero, 0] * 1.12, cipher_pts[nonzero, 1] * 1.12,
               cipher_pts[nonzero, 2] * 1.12,
               c=LIBRARY["gold"], s=90, marker="^",
               edgecolors=LIBRARY["text"], linewidths=0.6,
               label=f"cipher vertices (n={int(nonzero.sum())})", zorder=11)

    # At-nucleus cipher vertices (yellow X at origin)
    if (~nonzero).any():
        ax.scatter([0], [0], [0], c=LIBRARY["gold"], s=200, marker="X",
                   edgecolors=LIBRARY["text"], linewidths=1.0,
                   label=f"cipher at origin ({(~nonzero).sum()})", zorder=12)

    # Nucleus marker
    ax.scatter([0], [0], [0], c=LIBRARY["accent"], s=50, marker="+",
               linewidths=2, zorder=13)

    ax.set_axis_off()
    rng = 1.3
    ax.set_xlim(-rng, rng); ax.set_ylim(-rng, rng); ax.set_zlim(-rng, rng)
    try: ax.set_box_aspect((1, 1, 1))
    except Exception: pass
    ax.legend(loc="upper left", fontsize=9,
              facecolor=LIBRARY["bg"], edgecolor=LIBRARY["border"],
              labelcolor=LIBRARY["text"])

    fig.suptitle(f"ℓ={ell} shell ({result['n_shell']} electrons)  —  "
                 f"cipher vs hydrogen orbital QM peaks\n"
                 f"mean cipher→QM: {result['mean_cipher_to_qm_deg']:.1f}°  ·  "
                 f"mean QM→cipher: {result['mean_qm_to_cipher_deg']:.1f}°  ·  "
                 f"QM peaks: {result['n_qm_peaks']}",
                 color=LIBRARY["text"], fontsize=11)
    fig.tight_layout()
    fig.savefig(output_path, dpi=130, facecolor=LIBRARY["bg"])
    plt.close(fig)


def main():
    print("Cipher vs hydrogen-orbital QM-peak forensic test")
    print(f"Output: {OUTPUT_DIR}\n")

    table_lines = []
    table_lines.append("FORENSIC: cipher vertices vs QM angular peaks (hydrogen orbitals)")
    table_lines.append("=" * 80)
    table_lines.append("")
    table_lines.append("Method: combine |Re(Y_ℓ^m)|² peaks across all m for ℓ shell; dedupe")
    table_lines.append("within 5°; compute angular distance cipher↔QM each direction.")
    table_lines.append("")
    table_lines.append(f"{'ℓ':>3} {'n_shell':>8} {'n_QM_peaks':>11} "
                       f"{'cipher@origin':>14} {'mean_c→qm':>11} {'mean_qm→c':>11}")
    table_lines.append("-" * 80)

    for ell in [1, 2, 3]:
        result = analyze_shell(ell)
        if result is None:
            continue
        print(f"Shell ℓ={ell} (n={result['n_shell']}): "
              f"QM peaks={result['n_qm_peaks']}, "
              f"cipher@origin={result['cipher_origin_count']}, "
              f"mean cipher→QM={result['mean_cipher_to_qm_deg']:.2f}°, "
              f"mean QM→cipher={result['mean_qm_to_cipher_deg']:.2f}°")
        table_lines.append(f"{ell:>3} {result['n_shell']:>8} "
                           f"{result['n_qm_peaks']:>11} "
                           f"{result['cipher_origin_count']:>14} "
                           f"{result['mean_cipher_to_qm_deg']:>10.2f}° "
                           f"{result['mean_qm_to_cipher_deg']:>10.2f}°")
        render_path = OUTPUT_DIR / f"shell_l{ell}_peak_comparison.png"
        render_shell_comparison(result, render_path)
        # Per-m breakdown
        for m, count in result["per_m_peak_counts"].items():
            table_lines.append(f"      m={m:+d}: {count} angular peaks")
        table_lines.append("")

    table_lines.append("")
    table_lines.append("Interpretation guide:")
    table_lines.append("  * mean cipher→QM < 5°: cipher vertices land on QM peaks → match")
    table_lines.append("  * mean cipher→QM > 20°: cipher vertices off QM peaks → cipher reads non-QM angular structure")
    table_lines.append("  * mean QM→cipher < 5°: every QM peak has a cipher vertex nearby → cipher covers QM")
    table_lines.append("  * mean QM→cipher > 20°: QM peaks have no cipher vertex nearby → cipher misses QM peaks")
    table_lines.append("  * cipher@origin > 0: cipher places n=1 single-electron at nucleus (s-shell behavior)")

    table_path = OUTPUT_DIR / "forensic_table.txt"
    table_path.write_text("\n".join(table_lines))
    print(f"\nForensic table written: {table_path}")


if __name__ == "__main__":
    main()
