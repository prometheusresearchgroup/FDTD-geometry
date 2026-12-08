"""Test F-2 analysis: validate paradigm pivot to frequency-fingerprint compute.

Questions:
  Q1. Which shape produces the most distinguishable fingerprints?
  Q2. Per-shape: which decoh produces the most distinguishable fingerprints?
  Q3. Information density per cavity (entropy proxies).
  Q4. Decoh=0.5 dip pattern — real or artifact?
  Q5. Old metric (on/off ratio) vs new metric (peak count, distinguishability)
  Q6. Role assignments: sorter / mixer / amplifier per the candidate primitives.
"""

import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

D = json.loads(Path("/root/tpu_resim_2026_05_09/test_f2_results.json").read_text())
results = D["results"]
print(f"Loaded {len(results)} runs.\n")


# ─── Per-config aggregate metrics ────────────────────────────────────
def cfg_metrics(r: dict) -> dict:
    """Aggregate per-vertex fingerprint into per-cavity scalars."""
    fps = r["per_vertex_fingerprint"]
    rms = [v["rms_amplitude"] for v in fps.values()]
    npks = [v["n_significant_peaks"] for v in fps.values()]
    centr = [v["spectral_centroid_hz"] for v in fps.values()]
    power = [v["total_spectral_power"] for v in fps.values()]
    return {
        "shape": r["shape"],
        "decoh": r["decoh"],
        "freq_norm": r["freq_normalized"],
        "n_vertices": r["n_vertices"],
        "n_unique_peaks_100mhz": r["n_unique_peaks_100mhz_bins"],
        "on_off_legacy": r["on_off_ratio_legacy"],
        "rms_mean": np.mean(rms),
        "rms_std": np.std(rms),
        "rms_anisotropy": np.std(rms) / (np.mean(rms) + 1e-12),
        "peaks_mean": np.mean(npks),
        "peaks_max": max(npks),
        "centroid_mean_ghz": np.mean(centr) / 1e9,
        "centroid_std_ghz": np.std(centr) / 1e9,
        "centroid_anisotropy": np.std(centr) / (np.mean(centr) + 1e-12),
        "power_total": sum(power),
        "power_max_vertex": max(power),
        "power_concentration": max(power) / (sum(power) + 1e-12),
    }


M = [cfg_metrics(r) for r in results]


# ─── Q1. Per-shape distinguishability ────────────────────────────────
# Distinguishability = how spread-apart are this shape's 15 (decoh×freq) configs
# in the per-vertex fingerprint space?
print("─" * 72)
print("Q1. Distinguishability by shape (mean pairwise L2 across this shape's 15 configs)")
print("─" * 72)


def fp_vector(r: dict) -> np.ndarray:
    """Flatten per-vertex fingerprint to a comparable scalar vector.

    Use [rms, peaks, centroid, power] per vertex, sorted by vertex name for
    consistent indexing. Lengths differ across shapes (different vertex counts),
    so we compare WITHIN a shape only.
    """
    fps = r["per_vertex_fingerprint"]
    keys = sorted(fps)
    feats = []
    for k in keys:
        v = fps[k]
        feats.extend(
            [
                v["rms_amplitude"],
                v["n_significant_peaks"],
                v["spectral_centroid_hz"] / 1e10,  # normalize scale
                v["total_spectral_power"],
            ]
        )
    return np.array(feats, dtype=float)


by_shape = defaultdict(list)
for r in results:
    by_shape[r["shape"]].append(r)

shape_dist = {}
for shape, rs in by_shape.items():
    vecs = [fp_vector(r) for r in rs]
    n = len(vecs)
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            d = float(np.linalg.norm(vecs[i] - vecs[j]))
            pairs.append(d)
    shape_dist[shape] = {
        "n_configs": n,
        "n_vertices": rs[0]["n_vertices"],
        "median_dist": float(np.median(pairs)),
        "mean_dist": float(np.mean(pairs)),
        "min_dist": float(np.min(pairs)),
        "max_dist": float(np.max(pairs)),
        "spread_ratio": float(np.max(pairs) / (np.min(pairs) + 1e-12)),
    }

print(
    f"{'shape':<22} {'verts':>6} {'median_d':>12} {'mean_d':>12} {'spread':>10}"
)
for s in sorted(shape_dist, key=lambda x: -shape_dist[x]["median_dist"]):
    sd = shape_dist[s]
    print(
        f"{s:<22} {sd['n_vertices']:>6} {sd['median_dist']:>12.3f} "
        f"{sd['mean_dist']:>12.3f} {sd['spread_ratio']:>10.2f}"
    )


# ─── Q2. Decoh sweep per shape ───────────────────────────────────────
print()
print("─" * 72)
print("Q2. Per-shape decoh sweep (mean peaks across 3 freqs at each decoh)")
print("─" * 72)
print(f"{'shape':<22} {'d=0.1':>7} {'d=0.3':>7} {'d=0.5':>7} {'d=0.7':>7} {'d=0.9':>7}")
for shape in by_shape:
    row = [shape]
    for decoh in [0.1, 0.3, 0.5, 0.7, 0.9]:
        configs = [m for m in M if m["shape"] == shape and m["decoh"] == decoh]
        peaks = np.mean([c["peaks_mean"] for c in configs])
        row.append(f"{peaks:>7.1f}")
    print(" ".join([row[0].ljust(22)] + row[1:]))


# ─── Q3. Information density per shape ───────────────────────────────
print()
print("─" * 72)
print("Q3. Information density per cavity (mean unique peaks per vertex)")
print("    Higher = more distinct frequency states a single cavity can express")
print("─" * 72)
info_density = {}
for shape, rs in by_shape.items():
    all_peaks = [c["peaks_mean"] for c in M if c["shape"] == shape]
    n_v = rs[0]["n_vertices"]
    info_density[shape] = {
        "n_vertices": n_v,
        "peaks_per_vertex": float(np.mean(all_peaks)),
        "total_peaks_per_cavity": float(np.mean(all_peaks) * n_v),
    }

for s in sorted(info_density, key=lambda x: -info_density[x]["total_peaks_per_cavity"]):
    d = info_density[s]
    print(
        f"  {s:<22} verts={d['n_vertices']:>2}  peaks/vtx={d['peaks_per_vertex']:>5.1f}  "
        f"total bits-of-state ≈ {d['total_peaks_per_cavity']:>6.1f}"
    )


# ─── Q4. Decoh=0.5 dip — does it hold? ──────────────────────────────
print()
print("─" * 72)
print("Q4. Decoh=0.5 dip pattern (n_unique_peaks_100mhz_bins, mean across 3 freqs)")
print("─" * 72)
print(f"{'shape':<22} {'d=0.1':>7} {'d=0.3':>7} {'d=0.5':>7} {'d=0.7':>7} {'d=0.9':>7} {'dip?':>6}")
for shape in by_shape:
    row = [shape]
    vals = []
    for decoh in [0.1, 0.3, 0.5, 0.7, 0.9]:
        configs = [
            m for m in M if m["shape"] == shape and m["decoh"] == decoh
        ]
        v = np.mean([c["n_unique_peaks_100mhz"] for c in configs])
        vals.append(v)
        row.append(f"{v:>7.1f}")
    # "dip" = decoh=0.5 < min(decoh=0.3, decoh=0.7) AND difference > 20%
    is_dip = vals[2] < min(vals[1], vals[3]) * 0.8
    row.append(f"{'YES':>6}" if is_dip else f"{'no':>6}")
    print(" ".join([row[0].ljust(22)] + row[1:]))


# ─── Q5. Legacy metric vs new metric ────────────────────────────────
print()
print("─" * 72)
print("Q5. Old (on/off legacy) vs new (peak distinguishability)")
print("    Per shape: max-on-off-ratio (legacy) vs median fingerprint distance (new)")
print("─" * 72)
print(f"{'shape':<22} {'max_on_off':>12} {'median_fp_d':>12} {'verdict':>30}")
for shape in by_shape:
    on_offs = [c["on_off_legacy"] for c in M if c["shape"] == shape]
    max_oo = max(on_offs)
    fp_d = shape_dist[shape]["median_dist"]
    # Verdict: if on/off says shape is "weak" (<5x) but fp distance says distinguishable, paradigm pivot wins
    if max_oo < 5 and fp_d > 1:
        verdict = "PIVOT WINS — fp salvages signal"
    elif max_oo > 100 and fp_d < 1:
        verdict = "old metric was right"
    else:
        verdict = "both agree"
    print(f"{shape:<22} {max_oo:>12.2f} {fp_d:>12.2f} {verdict:>30}")


# ─── Q6. Role assignments ────────────────────────────────────────────
print()
print("─" * 72)
print("Q6. Role assignments by shape strength")
print("    Sorter: high RMS anisotropy (vertices DIFFER) — distinguishes inputs")
print("    Mixer:  high peak count (rich spectrum) — combines/scrambles")
print("    Amp:    high power concentration (one vertex dominates) — gain stage")
print("─" * 72)
role_metrics = {}
for shape in by_shape:
    rs = [c for c in M if c["shape"] == shape]
    role_metrics[shape] = {
        "rms_anisotropy_max": max(c["rms_anisotropy"] for c in rs),
        "peaks_max": max(c["peaks_max"] for c in rs),
        "power_concentration_max": max(c["power_concentration"] for c in rs),
        "centroid_anisotropy_max": max(c["centroid_anisotropy"] for c in rs),
    }

print(f"{'shape':<22} {'rms_aniso':>10} {'peaks':>6} {'pwr_conc':>10} {'centr_aniso':>12}")
for s in by_shape:
    rm = role_metrics[s]
    print(
        f"{s:<22} {rm['rms_anisotropy_max']:>10.3f} {rm['peaks_max']:>6} "
        f"{rm['power_concentration_max']:>10.3f} {rm['centroid_anisotropy_max']:>12.4f}"
    )

print()
print("Best per role:")
best_sorter = max(role_metrics, key=lambda s: role_metrics[s]["rms_anisotropy_max"])
best_mixer = max(role_metrics, key=lambda s: role_metrics[s]["peaks_max"])
best_amp = max(role_metrics, key=lambda s: role_metrics[s]["power_concentration_max"])
best_aniso_centr = max(role_metrics, key=lambda s: role_metrics[s]["centroid_anisotropy_max"])
print(f"  Sorter (vertex differentiation):     {best_sorter}")
print(f"  Mixer  (spectral richness):          {best_mixer}")
print(f"  Amplifier (power concentration):     {best_amp}")
print(f"  Centroid sorter (freq-axis):         {best_aniso_centr}")
