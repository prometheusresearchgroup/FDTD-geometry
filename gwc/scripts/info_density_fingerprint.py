#!/usr/bin/env python3
"""R-7 / Finding 52: Information density of the NMF 7-vector fingerprint.

INPUT
    /root/rhetroiluso/websites/prometheusresearch.tech/circuit-language/data/letters/behaviors_by_identity.json
    -> per-instance mix_pct = {CONCENTRATE, DISTRIBUTE, RADIATE, POLARIZE, TRIANGULATE, CUBIFY, FRUSTRATE}
       per (shape_id, topology, dim, step, decoherence, c_potential_depth).

WHAT
    1. Shannon entropy of NMF coefficient distribution, per topology, at multiple
       quantization levels (2..16 bits).
    2. Channel capacity = max_per_instance bits (H(joint 7-vector at quantization q)
       reaches log2(N) when all instances are distinct; clipped by N_instances).
    3. Mutual information I(C_A; C_B) between coefficient distributions of every
       topology pair, at multiple quantizations.
    4. Compression ratio: NMF rank-7 vs the raw fingerprint dimensionality the NMF
       was trained on (~200 spectral bins x vertex count). The instance file
       carries the rank-7 output, not the residual; we therefore quote the
       compression ratio analytically per shape using vertex counts from
       /websites/prometheusresearch.tech/geometric-library/data/master.json when
       available, and leave reconstruction-error empirical measurement as a
       documented data-availability flag.

OUT
    /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/
        analyses/r7_info_density_fingerprint/
            summary.json
            per_topology.json
            mi_pairs.json
            compression.json
            run.log

Reproducible: no randomness, deterministic histogram bin edges.
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/root/rhetroiluso")
INSTANCE_FILE = ROOT / "websites/prometheusresearch.tech/circuit-language/data/letters/behaviors_by_identity.json"
MASTER_FILE = ROOT / "websites/prometheusresearch.tech/geometric-library/data/master.json"
OUT_DIR = ROOT / "prometheus_research_group/geometric_wave_compute/data/analyses/r7_info_density_fingerprint"

EXPRESSIONS = ["CONCENTRATE", "DISTRIBUTE", "RADIATE", "POLARIZE", "TRIANGULATE", "CUBIFY", "FRUSTRATE"]
QUANTIZATION_BITS = [2, 4, 6, 8, 10, 12, 16]
# CPU baseline: 64 bits/cycle * 5 GHz = 3.2e11 bits/sec/channel.
CPU_BITS_PER_CYCLE = 64
CPU_HZ = 5e9
# GWC readout rate (conservative): 1 fingerprint per 10 ns -> 1e8 readouts/sec/cell
GWC_READOUT_HZ = 1e8


def load_instances():
    with open(INSTANCE_FILE) as f:
        d = json.load(f)
    out = []
    for sig, sdata in d["by_identity"].items():
        for shape_entry in sdata["shapes"]:
            topology = shape_entry["topology"]
            for inst in shape_entry["instances"]:
                vec = [float(inst["mix_pct"].get(e, 0.0)) for e in EXPRESSIONS]
                # mix_pct entries are percentages summing to ~100
                s = sum(vec)
                if s <= 0:
                    continue
                norm = [v / s for v in vec]
                out.append({
                    "id": inst.get("id"),
                    "topology": topology,
                    "dim": inst.get("dim"),
                    "step": inst.get("step"),
                    "decoherence": inst.get("decoherence"),
                    "c_potential_depth": inst.get("c_potential_depth"),
                    "vec_pct": vec,
                    "vec_norm": norm,
                    "identity": sig,
                })
    return out


def quantize(values, bits):
    """Quantize values in [0,1] to a `bits`-bit index in [0, 2**bits - 1]."""
    levels = (1 << bits) - 1
    return [int(round(v * levels)) for v in values]


def shannon_entropy(samples):
    """Shannon entropy in bits of a sequence of hashable samples."""
    if not samples:
        return 0.0
    c = Counter(samples)
    n = len(samples)
    H = 0.0
    for v in c.values():
        p = v / n
        H -= p * math.log2(p)
    return H


def joint_entropy(coeff_arrays, bits):
    """H(C) over the quantized 7-vector treated as a joint discrete symbol."""
    samples = []
    for vec in coeff_arrays:
        q = quantize(vec, bits)
        samples.append(tuple(q))
    return shannon_entropy(samples)


def marginal_entropies(coeff_arrays, bits):
    """Per-component Shannon entropy of each of the 7 expressions, in bits."""
    if not coeff_arrays:
        return [0.0] * 7
    per = [[] for _ in range(7)]
    for vec in coeff_arrays:
        q = quantize(vec, bits)
        for i, val in enumerate(q):
            per[i].append(val)
    return [shannon_entropy(arr) for arr in per]


def mutual_information(samples_a, samples_b):
    """I(A; B) = H(A) + H(B) - H(A, B) given two equal-length lists of hashables."""
    if len(samples_a) != len(samples_b):
        raise ValueError("MI requires equal-length sample lists")
    H_a = shannon_entropy(samples_a)
    H_b = shannon_entropy(samples_b)
    joint = list(zip(samples_a, samples_b))
    H_ab = shannon_entropy(joint)
    return H_a + H_b - H_ab


def aligned_topology_samples(insts):
    """For MI between topologies we need paired draws. We sample pairs by drive
    fingerprint (decoherence, c_potential_depth, step). Returns dict
    topology -> {(dec, cpd, step): [vec_norm, ...]} so caller can intersect keys.
    """
    out = defaultdict(lambda: defaultdict(list))
    for inst in insts:
        key = (inst["decoherence"], inst["c_potential_depth"], inst["step"])
        out[inst["topology"]][key].append(inst["vec_norm"])
    return out


def load_master_vertex_counts():
    """Return {topology_name: vertex_count_estimate} where available."""
    try:
        with open(MASTER_FILE) as f:
            cat = json.load(f)
    except Exception:
        return {}
    counts = {}
    items = cat if isinstance(cat, list) else cat.get("entries") or cat.get("data") or []
    # master.json stores vertex count in `N` (id 0 = "Linear (Dimer)" with N=2).
    # Family name often matches the topology slug used in behaviors_by_identity (lowercase).
    for ent in items:
        if not isinstance(ent, dict):
            continue
        nv = ent.get("N") or ent.get("n_vertices") or ent.get("vertex_count")
        if isinstance(nv, list):
            nv = len(nv)
        if not (isinstance(nv, (int, float)) and nv > 0):
            continue
        for field in ("topology", "family", "name"):
            t = ent.get(field)
            if not t:
                continue
            # try multiple normalizations
            for key in (t, t.lower(), t.lower().replace(" ", "_"), t.lower().replace(" ", "")):
                counts.setdefault(key, int(nv))
    return counts


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log_lines = []

    def L(msg):
        print(msg)
        log_lines.append(msg)

    L(f"Loading instance file: {INSTANCE_FILE}")
    insts = load_instances()
    L(f"  total instances loaded with valid mix_pct: {len(insts)}")

    # Per-topology bucket counts
    by_topology = defaultdict(list)
    for inst in insts:
        by_topology[inst["topology"]].append(inst)
    topo_sizes = {t: len(v) for t, v in by_topology.items()}
    L(f"  distinct topologies: {len(by_topology)}")
    L(f"  topology size summary (top 10): {sorted(topo_sizes.items(), key=lambda x: -x[1])[:10]}")

    # ---- (1) Shannon entropy per topology, at every quantization level ----
    per_topology = {}
    for topo, entries in by_topology.items():
        vecs = [e["vec_norm"] for e in entries]
        record = {"n_instances": len(entries), "joint_H_bits": {}, "marginal_H_bits": {}, "log2_N": math.log2(len(entries)) if len(entries) else 0.0}
        for b in QUANTIZATION_BITS:
            record["joint_H_bits"][str(b)] = joint_entropy(vecs, b)
            record["marginal_H_bits"][str(b)] = marginal_entropies(vecs, b)
        per_topology[topo] = record

    # ---- (2) Channel capacity = max joint H over all topologies, all quants ----
    capacity_records = []
    for topo, rec in per_topology.items():
        for b, H in rec["joint_H_bits"].items():
            capacity_records.append((H, topo, int(b), rec["n_instances"]))
    capacity_records.sort(reverse=True)
    H_max, topo_max, b_max, n_max = capacity_records[0]

    # ---- Global pool: H over the entire 27,830-style pool (here all loaded) ----
    all_vecs = [inst["vec_norm"] for inst in insts]
    global_joint_H = {str(b): joint_entropy(all_vecs, b) for b in QUANTIZATION_BITS}
    global_marg_H = {str(b): marginal_entropies(all_vecs, b) for b in QUANTIZATION_BITS}
    n_total = len(all_vecs)
    log2_N_total = math.log2(n_total) if n_total else 0.0

    cpu_bits_per_sec = CPU_BITS_PER_CYCLE * CPU_HZ  # 3.2e11
    gwc_bits_per_sec_global = max(global_joint_H.values()) * GWC_READOUT_HZ
    gwc_bits_per_sec_max_shape = H_max * GWC_READOUT_HZ
    advantage_global = gwc_bits_per_sec_global / cpu_bits_per_sec
    advantage_max = gwc_bits_per_sec_max_shape / cpu_bits_per_sec

    # ---- (3) Mutual information per topology pair ----
    aligned = aligned_topology_samples(insts)
    topo_list = [t for t, _ in sorted(topo_sizes.items(), key=lambda x: -x[1])]
    mi_pairs = []
    # For each pair, find drive keys present in BOTH; for each shared key, pair by
    # index (taking min length). This yields paired draws under the same drive.
    for i in range(len(topo_list)):
        for j in range(i + 1, len(topo_list)):
            ta, tb = topo_list[i], topo_list[j]
            keys = set(aligned[ta].keys()) & set(aligned[tb].keys())
            if not keys:
                continue
            paired_a, paired_b = [], []
            for key in keys:
                va = aligned[ta][key]
                vb = aligned[tb][key]
                m = min(len(va), len(vb))
                paired_a.extend(va[:m])
                paired_b.extend(vb[:m])
            if len(paired_a) < 5:
                continue
            mi_at_q = {}
            for b in QUANTIZATION_BITS:
                sa = [tuple(quantize(v, b)) for v in paired_a]
                sb = [tuple(quantize(v, b)) for v in paired_b]
                mi_at_q[str(b)] = {
                    "I_bits": mutual_information(sa, sb),
                    "H_A_bits": shannon_entropy(sa),
                    "H_B_bits": shannon_entropy(sb),
                    "n_pairs": len(sa),
                }
            mi_pairs.append({"A": ta, "B": tb, "n_drive_keys": len(keys), "mi_at_q": mi_at_q})

    # ---- (4) Compression ratio (analytical; reconstruction error not in this file) ----
    vert_counts = load_master_vertex_counts()
    SPECTRAL_BINS = 200
    compression = {}
    for topo in by_topology:
        nv = vert_counts.get(topo)
        if nv:
            raw = SPECTRAL_BINS * nv  # floats per fingerprint
        else:
            raw = SPECTRAL_BINS * 1  # fallback: single-probe baseline
        compressed = 7
        compression[topo] = {
            "raw_floats_est": raw,
            "compressed_floats": compressed,
            "ratio": raw / compressed,
            "n_vertices": nv,
        }

    # ---- Output ----
    summary = {
        "input_file": str(INSTANCE_FILE),
        "n_instances_used": n_total,
        "n_topologies": len(by_topology),
        "expressions": EXPRESSIONS,
        "quantization_bits_swept": QUANTIZATION_BITS,
        "global_joint_H_bits": global_joint_H,
        "global_marginal_H_bits": global_marg_H,
        "log2_N_pool": log2_N_total,
        "max_topology_joint_H_bits": {"topology": topo_max, "quant_bits": b_max, "H_bits": H_max, "n_instances": n_max},
        "channel_capacity_global_bits_per_readout": max(global_joint_H.values()),
        "cpu_baseline_bits_per_sec": cpu_bits_per_sec,
        "gwc_readout_hz_assumed": GWC_READOUT_HZ,
        "gwc_bits_per_sec_global": gwc_bits_per_sec_global,
        "gwc_bits_per_sec_best_shape": gwc_bits_per_sec_max_shape,
        "advantage_factor_global_vs_cpu": advantage_global,
        "advantage_factor_best_shape_vs_cpu": advantage_max,
        "advantage_per_cell_per_readout_vs_cpu_per_cycle_64bit": max(global_joint_H.values()) / 64.0,
    }

    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
    (OUT_DIR / "per_topology.json").write_text(json.dumps(per_topology, indent=2))
    (OUT_DIR / "mi_pairs.json").write_text(json.dumps(mi_pairs, indent=2))
    (OUT_DIR / "compression.json").write_text(json.dumps(compression, indent=2))

    L(f"  global joint H (bits) by quant: {global_joint_H}")
    L(f"  global marginal H (bits) at 8-bit: {global_marg_H['8']}")
    L(f"  log2(N_pool) = {log2_N_total:.2f}")
    L(f"  max single-topology joint H = {H_max:.2f} bits at q={b_max} ({topo_max}, n={n_max})")
    L(f"  global channel capacity = {max(global_joint_H.values()):.2f} bits/readout")
    L(f"  cpu baseline = {cpu_bits_per_sec:.3e} bits/sec")
    L(f"  gwc throughput (global pool, 1e8 readouts/sec) = {gwc_bits_per_sec_global:.3e} bits/sec")
    L(f"  advantage factor (global) = {advantage_global:.4f} x CPU bits/sec")
    L(f"  advantage per-readout vs CPU per-cycle = {max(global_joint_H.values()) / 64.0:.4f}")
    L(f"  MI pairs computed: {len(mi_pairs)}")
    L(f"Outputs written to {OUT_DIR}")

    (OUT_DIR / "run.log").write_text("\n".join(log_lines))
    print(f"\nDONE. See {OUT_DIR}/summary.json")


if __name__ == "__main__":
    main()
