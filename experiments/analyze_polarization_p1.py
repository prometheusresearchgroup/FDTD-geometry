"""P1 — Polarization-resolved analysis of JJ vector-field traces.

Added 2026-05-15. Consumes a results dir produced by `test_jj_fibonacci_stack.py`
(post-2026-05-15 producer patch with Ex/Ey traces alongside Ez) and computes
per-config polarization summaries:

  Per probe (vertex_A[i], vertex_B[i], joint, global[i]):
    - Time-domain RMS per axis: <Ex²>, <Ey²>, <Ez²>
    - Time-domain energy fractions: f_x, f_y, f_z (sum to 1)
    - Cross-correlation Ex-Ey (sin of phase delay; ≈±1 → circular, 0 → linear)
    - Frequency-domain Stokes (at the dominant spectral peak):
        S_0 = |E_x|² + |E_y|²  (total transverse intensity)
        S_1 = |E_x|² - |E_y|²  (linear horizontal/vertical preference)
        S_2 = 2·Re(E_x·E_y*)   (linear diagonal preference)
        S_3 = -2·Im(E_x·E_y*)  (circular handedness)
        DOP = sqrt(S_1²+S_2²+S_3²) / S_0  (degree of polarization)
        χ = 0.5·arcsin(S_3/S_0)   (ellipticity angle, ±π/4 = circular)
        ψ = 0.5·atan2(S_2, S_1)   (orientation angle in x-y plane)
    - Longitudinal-vs-transverse fraction (Ez vs sqrt(Ex²+Ey²) at the peak)

  Per config aggregate:
    - Mean DOP across vertices
    - Mean ellipticity |χ|
    - Distribution: count(linear) + count(circular) + count(elliptical)
    - Cross-cavity comparison: A vs B polarization pattern similarity

  Cross-config aggregates:
    - By topology (near_field / aperture / antenna / vacuum)
    - By shape pair
    - Bilateral signature: A→B vs B→A polarization differences

Outputs:
  <out_dir>/p1_polarization_per_config.csv  — wide table, one row per config
  <out_dir>/p1_polarization_synthesis.json  — aggregate summaries
  <out_dir>/p1_polarization_per_probe.npz   — per-probe Stokes arrays

Usage:
  python3 analyze_polarization_p1.py <results_dir> [--out <out_dir>]

The results_dir should contain subdirectories like
  octahedron+octahedron__near_field_c4__dA40_dB20__fA750_fB1000/
each with the new Ex/Ey trace files.
"""
import argparse
import csv
import json
import os
import sys

import numpy as np


def stokes_from_complex(Ex_c, Ey_c):
    """Compute Stokes parameters from complex E_x, E_y phasors at one frequency.

    Args:
        Ex_c, Ey_c: complex scalars (or aligned arrays).

    Returns:
        (S0, S1, S2, S3) tuple, each same shape as inputs.
    """
    Ix = (Ex_c * np.conj(Ex_c)).real
    Iy = (Ey_c * np.conj(Ey_c)).real
    Ixy = Ex_c * np.conj(Ey_c)
    S0 = Ix + Iy
    S1 = Ix - Iy
    S2 = 2.0 * Ixy.real
    S3 = -2.0 * Ixy.imag
    return S0, S1, S2, S3


def stokes_summary(S0, S1, S2, S3):
    """Convert Stokes to (DOP, ellipticity_chi, orientation_psi) summary."""
    if S0 <= 0:
        return 0.0, 0.0, 0.0
    p = float(np.sqrt(S1*S1 + S2*S2 + S3*S3) / S0)
    p = min(p, 1.0)
    if p == 0.0 or S0 == 0.0:
        chi = 0.0
        psi = 0.0
    else:
        s3_over_s0 = float(S3 / S0)
        s3_over_s0 = max(-1.0, min(1.0, s3_over_s0))
        chi = 0.5 * float(np.arcsin(s3_over_s0))
        psi = 0.5 * float(np.arctan2(S2, S1))
    return p, chi, psi


def classify_polarization(dop, chi):
    """Coarse class: linear / circular / elliptical / unpolarized."""
    if dop < 0.3:
        return "unpolarized"
    abs_chi = abs(chi)
    if abs_chi < np.pi / 24:           # ≈ 7.5° → near-linear
        return "linear"
    if abs_chi > np.pi / 4 - np.pi / 24:  # ≈ near 45° → circular
        return "circular"
    return "elliptical"


def time_domain_polarization(ex, ey, ez):
    """Return (f_x, f_y, f_z, xy_cos_corr) energy fractions and Ex-Ey
    correlation for time-domain traces.

    xy_cos_corr is normalized correlation of ex and ey traces — close to
    ±1 means linearly aligned in xy plane; close to 0 means uncorrelated
    (which is what circular/elliptical look like in the time domain when
    averaged).
    """
    e2x = float(np.sum(ex * ex))
    e2y = float(np.sum(ey * ey))
    e2z = float(np.sum(ez * ez))
    total = e2x + e2y + e2z
    if total <= 0:
        return 0.0, 0.0, 0.0, 0.0
    fx = e2x / total
    fy = e2y / total
    fz = e2z / total
    if e2x > 0 and e2y > 0:
        corr = float(np.dot(ex, ey) / np.sqrt(e2x * e2y))
    else:
        corr = 0.0
    return fx, fy, fz, corr


def analyze_probe(ex_trace, ey_trace, ez_trace,
                  ex_spec, ey_spec, ez_spec, freqs):
    """Per-probe polarization summary using time + frequency data.

    Picks the dominant spectral peak (in transverse intensity Ix+Iy) and
    reports Stokes/DOP/ellipticity at that peak. Also reports time-domain
    energy fractions per axis.
    """
    fx, fy, fz, xy_corr = time_domain_polarization(ex_trace, ey_trace, ez_trace)

    # Dominant transverse-intensity frequency bin (excluding DC).
    Ix = (ex_spec * np.conj(ex_spec)).real
    Iy = (ey_spec * np.conj(ey_spec)).real
    transverse = Ix + Iy
    if len(transverse) > 1:
        peak_idx = int(np.argmax(transverse[1:]) + 1)
    else:
        peak_idx = 0
    peak_freq = float(freqs[peak_idx]) if len(freqs) > peak_idx else 0.0

    Ex_peak = ex_spec[peak_idx]
    Ey_peak = ey_spec[peak_idx]
    Ez_peak = ez_spec[peak_idx]
    S0, S1, S2, S3 = stokes_from_complex(Ex_peak, Ey_peak)
    dop, chi, psi = stokes_summary(S0, S1, S2, S3)
    pol_class = classify_polarization(dop, chi)

    # Longitudinal vs transverse intensity at peak.
    Iz_peak = float((Ez_peak * np.conj(Ez_peak)).real)
    transverse_peak = float(S0)
    long_frac = (Iz_peak / (Iz_peak + transverse_peak)
                 if (Iz_peak + transverse_peak) > 0 else 0.0)

    return {
        "td_fx": fx, "td_fy": fy, "td_fz": fz, "td_xy_corr": xy_corr,
        "peak_freq_hz": peak_freq,
        "S0": float(S0), "S1": float(S1), "S2": float(S2), "S3": float(S3),
        "dop": dop, "chi_rad": chi, "psi_rad": psi,
        "long_frac": long_frac,
        "pol_class": pol_class,
    }


def analyze_config(config_dir):
    """Load one config's data and return per-probe + per-cavity summaries.

    Probes used:
      - vert_A[0..N_A-1]  : vertices of cavity A
      - vert_B[0..N_B-1]  : vertices of cavity B
      - joint             : midpoint between cavities
      - global[0..N_g-1]  : global probes

    Returns dict with per-probe summaries + per-cavity aggregates.
    """
    needed = ["vert_field_A_ex_trace.npy", "vert_field_A_ey_trace.npy",
              "vert_field_A_ez_trace.npy",
              "vert_field_B_ex_trace.npy", "vert_field_B_ey_trace.npy",
              "vert_field_B_ez_trace.npy",
              "joint_field_ex_trace.npy", "joint_field_ey_trace.npy",
              "joint_field_ez_trace.npy",
              "vert_spec_A_ex_complex.npy", "vert_spec_A_ey_complex.npy",
              "vert_spec_A_complex.npy",
              "vert_spec_B_ex_complex.npy", "vert_spec_B_ey_complex.npy",
              "vert_spec_B_complex.npy",
              "joint_spec_ex_complex.npy", "joint_spec_ey_complex.npy",
              "joint_spec_complex.npy",
              "freqs.npy", "meta.json"]
    for f in needed:
        if not os.path.exists(os.path.join(config_dir, f)):
            return None  # skip — not yet vector-extended

    def load(p):
        return np.load(os.path.join(config_dir, p), allow_pickle=False)

    vA_ex = load("vert_field_A_ex_trace.npy")
    vA_ey = load("vert_field_A_ey_trace.npy")
    vA_ez = load("vert_field_A_ez_trace.npy")
    vB_ex = load("vert_field_B_ex_trace.npy")
    vB_ey = load("vert_field_B_ey_trace.npy")
    vB_ez = load("vert_field_B_ez_trace.npy")
    j_ex = load("joint_field_ex_trace.npy")
    j_ey = load("joint_field_ey_trace.npy")
    j_ez = load("joint_field_ez_trace.npy")

    sA_ex = load("vert_spec_A_ex_complex.npy")
    sA_ey = load("vert_spec_A_ey_complex.npy")
    sA_ez = load("vert_spec_A_complex.npy")
    sB_ex = load("vert_spec_B_ex_complex.npy")
    sB_ey = load("vert_spec_B_ey_complex.npy")
    sB_ez = load("vert_spec_B_complex.npy")
    js_ex = load("joint_spec_ex_complex.npy")
    js_ey = load("joint_spec_ey_complex.npy")
    js_ez = load("joint_spec_complex.npy")
    freqs = load("freqs.npy")

    with open(os.path.join(config_dir, "meta.json")) as f:
        meta = json.load(f)

    probes = []
    for i in range(vA_ex.shape[0]):
        s = analyze_probe(vA_ex[i], vA_ey[i], vA_ez[i],
                          sA_ex[i], sA_ey[i], sA_ez[i], freqs)
        s["probe"] = f"vert_A[{i}]"
        probes.append(s)
    for i in range(vB_ex.shape[0]):
        s = analyze_probe(vB_ex[i], vB_ey[i], vB_ez[i],
                          sB_ex[i], sB_ey[i], sB_ez[i], freqs)
        s["probe"] = f"vert_B[{i}]"
        probes.append(s)
    s = analyze_probe(j_ex, j_ey, j_ez, js_ex, js_ey, js_ez, freqs)
    s["probe"] = "joint"
    probes.append(s)

    # Per-cavity aggregates: mean DOP, mean |chi|, class counts.
    def agg(prefix):
        ps = [p for p in probes if p["probe"].startswith(prefix)]
        if not ps:
            return {}
        dop_mean = float(np.mean([p["dop"] for p in ps]))
        chi_abs_mean = float(np.mean([abs(p["chi_rad"]) for p in ps]))
        long_frac_mean = float(np.mean([p["long_frac"] for p in ps]))
        from collections import Counter
        cls = Counter(p["pol_class"] for p in ps)
        return {
            "dop_mean": dop_mean,
            "chi_abs_mean": chi_abs_mean,
            "long_frac_mean": long_frac_mean,
            "n_linear": cls.get("linear", 0),
            "n_circular": cls.get("circular", 0),
            "n_elliptical": cls.get("elliptical", 0),
            "n_unpolarized": cls.get("unpolarized", 0),
        }

    cav_A = agg("vert_A")
    cav_B = agg("vert_B")
    joint = agg("joint")

    # Bilateral signature: cosine similarity of cavity-A vs cavity-B Stokes vectors.
    def stokes_arr(prefix):
        ps = [p for p in probes if p["probe"].startswith(prefix)]
        if not ps:
            return None
        return np.array([[p["S1"], p["S2"], p["S3"]] for p in ps]).flatten()

    sa = stokes_arr("vert_A")
    sb = stokes_arr("vert_B")
    bilateral_cos = None
    if sa is not None and sb is not None and sa.shape == sb.shape:
        na = float(np.linalg.norm(sa))
        nb = float(np.linalg.norm(sb))
        if na > 0 and nb > 0:
            bilateral_cos = float(np.dot(sa, sb) / (na * nb))

    return {
        "config_id": meta.get("config_id", os.path.basename(config_dir)),
        "shape_A": meta.get("shape_A"),
        "shape_B": meta.get("shape_B"),
        "topology": meta.get("topology"),
        "coupling_val": meta.get("coupling_val"),
        "f_A_hz": meta.get("f_A_hz"),
        "f_B_hz": meta.get("f_B_hz"),
        "decoh_A": meta.get("decoh_A"),
        "decoh_B": meta.get("decoh_B"),
        "cav_A": cav_A,
        "cav_B": cav_B,
        "joint": joint,
        "bilateral_stokes_cos": bilateral_cos,
        "probes": probes,
    }


def write_per_config_csv(configs, out_path):
    """Wide CSV: one row per config with cavity aggregates flattened."""
    fieldnames = [
        "config_id", "shape_A", "shape_B", "topology", "coupling_val",
        "f_A_hz", "f_B_hz", "decoh_A", "decoh_B",
    ]
    for cav in ("cav_A", "cav_B", "joint"):
        for k in ("dop_mean", "chi_abs_mean", "long_frac_mean",
                  "n_linear", "n_circular", "n_elliptical", "n_unpolarized"):
            fieldnames.append(f"{cav}__{k}")
    fieldnames.append("bilateral_stokes_cos")

    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for c in configs:
            row = {k: c.get(k) for k in
                   ("config_id", "shape_A", "shape_B", "topology",
                    "coupling_val", "f_A_hz", "f_B_hz", "decoh_A", "decoh_B")}
            for cav in ("cav_A", "cav_B", "joint"):
                for k, v in c[cav].items():
                    row[f"{cav}__{k}"] = v
            row["bilateral_stokes_cos"] = c["bilateral_stokes_cos"]
            w.writerow(row)


def write_synthesis(configs, out_path):
    """Aggregate summaries: by topology, by shape pair, bilateral pattern."""
    by_topology = {}
    by_shape_pair = {}
    bilateral_by_topology = {}
    for c in configs:
        topo = c.get("topology", "?")
        by_topology.setdefault(topo, []).append(c)
        pair = f"{c.get('shape_A')}+{c.get('shape_B')}"
        by_shape_pair.setdefault(pair, []).append(c)

    def summarize_group(group):
        if not group:
            return None
        return {
            "n_configs": len(group),
            "cav_A_dop_mean": float(np.mean([g["cav_A"].get("dop_mean", 0)
                                             for g in group])),
            "cav_B_dop_mean": float(np.mean([g["cav_B"].get("dop_mean", 0)
                                             for g in group])),
            "cav_A_chi_abs_mean": float(np.mean([g["cav_A"].get("chi_abs_mean", 0)
                                                  for g in group])),
            "cav_B_chi_abs_mean": float(np.mean([g["cav_B"].get("chi_abs_mean", 0)
                                                  for g in group])),
            "cav_A_long_frac_mean": float(np.mean([g["cav_A"].get("long_frac_mean", 0)
                                                    for g in group])),
            "cav_B_long_frac_mean": float(np.mean([g["cav_B"].get("long_frac_mean", 0)
                                                    for g in group])),
            "bilateral_stokes_cos_mean": float(np.mean([
                g["bilateral_stokes_cos"] for g in group
                if g["bilateral_stokes_cos"] is not None
            ])) if any(g["bilateral_stokes_cos"] is not None for g in group) else None,
        }

    synthesis = {
        "n_configs_total": len(configs),
        "by_topology": {t: summarize_group(g) for t, g in by_topology.items()},
        "by_shape_pair": {p: summarize_group(g) for p, g in by_shape_pair.items()
                          if len(g) >= 3},  # only report pairs with ≥3 configs
    }
    with open(out_path, "w") as f:
        json.dump(synthesis, f, indent=2, default=float)


def write_per_probe_npz(configs, out_path):
    """Per-probe Stokes arrays for downstream visualization."""
    rows = []
    for c in configs:
        for p in c["probes"]:
            rows.append((c["config_id"], c["topology"], p["probe"],
                         p["S0"], p["S1"], p["S2"], p["S3"],
                         p["dop"], p["chi_rad"], p["psi_rad"],
                         p["long_frac"], p["pol_class"]))
    if not rows:
        return
    cfg_id = np.array([r[0] for r in rows])
    topo = np.array([r[1] for r in rows])
    probe = np.array([r[2] for r in rows])
    S = np.array([[r[3], r[4], r[5], r[6]] for r in rows], dtype=np.float64)
    dop = np.array([r[7] for r in rows], dtype=np.float64)
    chi = np.array([r[8] for r in rows], dtype=np.float64)
    psi = np.array([r[9] for r in rows], dtype=np.float64)
    long_frac = np.array([r[10] for r in rows], dtype=np.float64)
    pol_class = np.array([r[11] for r in rows])
    np.savez_compressed(
        out_path,
        config_id=cfg_id, topology=topo, probe=probe,
        Stokes=S, dop=dop, chi=chi, psi=psi,
        long_frac=long_frac, pol_class=pol_class,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_dir")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    out_dir = args.out or args.results_dir
    os.makedirs(out_dir, exist_ok=True)

    configs = []
    skipped = 0
    for entry in sorted(os.listdir(args.results_dir)):
        d = os.path.join(args.results_dir, entry)
        if not os.path.isdir(d):
            continue
        if entry.startswith("_"):
            continue
        c = analyze_config(d)
        if c is None:
            skipped += 1
            continue
        configs.append(c)

    print(f"Analyzed {len(configs)} configs, skipped {skipped} (no Ex/Ey data)")

    if not configs:
        print("No vector-extended configs found. Need Ex/Ey traces from "
              "post-2026-05-15 producer.")
        return 1

    csv_path = os.path.join(out_dir, "p1_polarization_per_config.csv")
    syn_path = os.path.join(out_dir, "p1_polarization_synthesis.json")
    npz_path = os.path.join(out_dir, "p1_polarization_per_probe.npz")
    write_per_config_csv(configs, csv_path)
    write_synthesis(configs, syn_path)
    write_per_probe_npz(configs, npz_path)
    print(f"Wrote: {csv_path}")
    print(f"Wrote: {syn_path}")
    print(f"Wrote: {npz_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
