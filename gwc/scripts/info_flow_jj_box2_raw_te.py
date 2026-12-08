#!/usr/bin/env python3
import os, sys, json, re, time
from pathlib import Path
from collections import defaultdict
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BOX2_DIR = ROOT / "data" / "results_test_jj_box2_producerfix"
NOTATION_V4 = ROOT / "data" / "pair_notation_v4_populated.json"
OLD_FREQ_TE_JSON = ROOT / "data" / "jj_info_flow_metrics.json"
OUT_DIR = ROOT / "data" / "analyses" / "p2_transfer_entropy_v2"
OUT_RESULTS = OUT_DIR / "results.json"
OUT_SUMMARY = OUT_DIR / "summary.json"

N_BINS = 8
N_SHUF = 20
PROBE = 0
EPS = 1e-300
EPS_A = 1e-12
SEED = 20260515

def qbin(x, n=N_BINS):
    x = np.asarray(x, dtype=np.float64)
    qs = np.linspace(0.0, 1.0, n+1)
    edges = np.quantile(x, qs)
    for i in range(1, len(edges)):
        if edges[i] <= edges[i-1]:
            edges[i] = edges[i-1] + 1e-12 * (1.0 + abs(edges[i-1]))
    bins = np.digitize(x, edges[1:-1], right=False)
    return np.clip(bins, 0, n-1).astype(np.int8)


def te_schreiber(src, tgt, n=N_BINS):
    s = src.astype(np.int32); t = tgt.astype(np.int32)
    if len(s) < 3: return 0.0
    Tt = t[1:]; Ttm1 = t[:-1]; Stm1 = s[:-1]
    idx3 = Tt * (n*n) + Ttm1 * n + Stm1
    cnt3 = np.bincount(idx3, minlength=n**3).astype(np.float64)
    tot = cnt3.sum()
    if tot <= 0: return 0.0
    p3 = (cnt3 / tot).reshape(n, n, n)
    pTtTtm1 = p3.sum(axis=2)
    pTtm1Stm1 = p3.sum(axis=0)
    pTtm1 = p3.sum(axis=(0,2))
    te = 0.0
    for tt in range(n):
        for tm in range(n):
            for sm in range(n):
                p = p3[tt, tm, sm]
                if p <= 0: continue
                num = p * pTtm1[tm]
                den = pTtTtm1[tt, tm] * pTtm1Stm1[tm, sm]
                if den <= 0 or num <= 0: continue
                te += p * np.log2(num / den)
    return float(te)


def metrics_one_config(cfg_dir, probe=PROBE, n=N_BINS, n_shuf=N_SHUF):
    A_p = cfg_dir / "vert_field_A_ez_trace.npy"
    B_p = cfg_dir / "vert_field_B_ez_trace.npy"
    if not A_p.exists() or not B_p.exists():
        raise FileNotFoundError(cfg_dir.name)
    A = np.load(A_p).astype(np.float64)
    B = np.load(B_p).astype(np.float64)
    a = A[probe]; b = B[probe]
    a_max = float(np.max(np.abs(a))); b_max = float(np.max(np.abs(b)))
    ab = qbin(a, n); bb = qbin(b, n)
    te_AB = te_schreiber(ab, bb, n)
    te_BA = te_schreiber(bb, ab, n)
    asym_raw = te_AB - te_BA
    asym = (te_AB - te_BA) / (te_AB + te_BA + EPS_A)
    rng = np.random.default_rng(SEED + abs(hash(cfg_dir.name)) % (2**31))
    te_AB_null = np.empty(n_shuf); te_BA_null = np.empty(n_shuf)
    for k in range(n_shuf):
        b_sh = rng.permutation(bb)
        te_AB_null[k] = te_schreiber(ab, b_sh, n)
        a_sh = rng.permutation(ab)
        te_BA_null[k] = te_schreiber(b_sh, a_sh, n)
    asym_null = te_AB_null - te_BA_null
    te_AB_z = (te_AB - te_AB_null.mean()) / (te_AB_null.std() + EPS)
    te_BA_z = (te_BA - te_BA_null.mean()) / (te_BA_null.std() + EPS)
    asym_z = (asym_raw - asym_null.mean()) / (asym_null.std() + EPS)
    return dict(
        transfer_entropy_AB_bits=te_AB,
        transfer_entropy_BA_bits=te_BA,
        directional_asymmetry_bits=asym_raw,
        directional_asymmetry_normalized=asym,
        te_AB_null_mean=float(te_AB_null.mean()),
        te_AB_null_std=float(te_AB_null.std()),
        te_BA_null_mean=float(te_BA_null.mean()),
        te_BA_null_std=float(te_BA_null.std()),
        te_AB_z=float(te_AB_z), te_BA_z=float(te_BA_z),
        asym_null_mean=float(asym_null.mean()),
        asym_null_std=float(asym_null.std()),
        asym_z=float(asym_z),
        n_timesteps=int(len(a)), n_bins=int(n),
        n_shuffles=int(n_shuf), probe_idx=int(probe),
        a_abs_max=a_max, b_abs_max=b_max,
    )


CFG_RE = re.compile(
    r"(?P<shape_A>.+?)\+(?P<shape_B>.+?)__(?P<topology>[a-z_]+)_c(?P<coupling>\d+)"
    r"__dA(?P<decoh_A>\d+)_dB(?P<decoh_B>\d+)__fA(?P<f_A>\d+)_fB(?P<f_B>\d+)"
)


def parse_config(name):
    m = CFG_RE.match(name)
    if not m: return None
    d = m.groupdict()
    return dict(
        shape_A=d["shape_A"], shape_B=d["shape_B"], topology=d["topology"],
        coupling_val=int(d["coupling"]),
        decoh_A=int(d["decoh_A"]) / 100.0,
        decoh_B=int(d["decoh_B"]) / 100.0,
        f_A=int(d["f_A"]), f_B=int(d["f_B"]),
        freq_ratio=int(d["f_B"]) / max(int(d["f_A"]), 1),
    )


def load_notation_v4():
    try:
        with open(NOTATION_V4) as f:
            items = json.load(f)
        return {it["config_id"]: it for it in items}
    except FileNotFoundError:
        return {}


def _stat(vals):
    vals = [v for v in vals if v is not None and not (isinstance(v, float) and np.isnan(v))]
    if not vals: return None
    return dict(n=len(vals), mean=float(np.mean(vals)), std=float(np.std(vals)),
                min=float(min(vals)), max=float(max(vals)),
                median=float(np.median(vals)))


def summarize(rows):
    out = {"n_total": len(rows)}
    out["overall"] = {
        "TE_AB_bits": _stat([r["transfer_entropy_AB_bits"] for r in rows]),
        "TE_BA_bits": _stat([r["transfer_entropy_BA_bits"] for r in rows]),
        "asymmetry_bits": _stat([r["directional_asymmetry_bits"] for r in rows]),
        "asymmetry_normalized": _stat([r["directional_asymmetry_normalized"] for r in rows]),
        "asym_z": _stat([r["asym_z"] for r in rows]),
    }
    asym_3s = sum(1 for r in rows if abs(r["asym_z"]) > 3.0)
    asym_5s = sum(1 for r in rows if abs(r["asym_z"]) > 5.0)
    clean = [r for r in rows if abs(r["directional_asymmetry_normalized"]) > 0.3]
    cAB = [r for r in clean if r["directional_asymmetry_normalized"] > 0.3]
    cBA = [r for r in clean if r["directional_asymmetry_normalized"] < -0.3]
    out["significance"] = {
        "asym_z_gt_3": asym_3s, "asym_z_gt_3_pct": 100.0 * asym_3s / max(len(rows), 1),
        "asym_z_gt_5": asym_5s, "asym_z_gt_5_pct": 100.0 * asym_5s / max(len(rows), 1),
        "abs_norm_asym_gt_0p3": len(clean),
        "abs_norm_asym_gt_0p3_pct": 100.0 * len(clean) / max(len(rows), 1),
        "clean_AB_dominant": len(cAB), "clean_BA_dominant": len(cBA),
    }
    return out


def summarize_buckets(rows):
    bk = {}
    by_topo = defaultdict(list)
    by_shape = defaultdict(list)
    by_coup = defaultdict(list)
    by_fb = defaultdict(list)
    by_da = defaultdict(list)
    for r in rows:
        by_topo[r.get("topology", "?")].append(r)
        by_shape[r.get("shape_A", "?")].append(r)
        by_coup[r.get("coupling_val", -1)].append(r)
        by_fb[r.get("f_B", -1)].append(r)
        da = r.get("decoh_A", 0.0); db = r.get("decoh_B", 0.0)
        by_da[round((db - da) * 10) / 10.0].append(r)

    def bsum(lst):
        return dict(
            n=len(lst),
            asymmetry_normalized_mean=float(np.mean([r["directional_asymmetry_normalized"] for r in lst])),
            asymmetry_normalized_std=float(np.std([r["directional_asymmetry_normalized"] for r in lst])),
            TE_AB_mean=float(np.mean([r["transfer_entropy_AB_bits"] for r in lst])),
            TE_BA_mean=float(np.mean([r["transfer_entropy_BA_bits"] for r in lst])),
            n_3sigma=sum(1 for r in lst if abs(r["asym_z"]) > 3.0),
            n_clean_dir=sum(1 for r in lst if abs(r["directional_asymmetry_normalized"]) > 0.3),
        )

    bk["by_topology"] = {t: bsum(lst) for t, lst in sorted(by_topo.items())}
    bk["by_shape"] = {s: bsum(lst) for s, lst in sorted(by_shape.items())}
    bk["by_coupling"] = {str(c): bsum(lst) for c, lst in sorted(by_coup.items())}
    bk["by_freq_B"] = {str(f): bsum(lst) for f, lst in sorted(by_fb.items())}
    bk["by_decoh_asym"] = {"%+.1f" % k: bsum(lst) for k, lst in sorted(by_da.items())}
    return bk


def top_and_octa(rows):
    top = sorted(rows, key=lambda r: -abs(r["directional_asymmetry_normalized"]))[:20]
    top20 = [
        dict(config_id=r["config_id"], shape_A=r.get("shape_A"),
             topology=r.get("topology"), coupling=r.get("coupling_val"),
             decoh_A=r.get("decoh_A"), decoh_B=r.get("decoh_B"), f_B=r.get("f_B"),
             TE_AB=r["transfer_entropy_AB_bits"],
             TE_BA=r["transfer_entropy_BA_bits"],
             asym_norm=r["directional_asymmetry_normalized"], asym_z=r["asym_z"])
        for r in top
    ]
    octa = [r for r in rows if r.get("shape_A") == "octahedron"]
    octa_flag = {
        "n_octahedron": len(octa),
        "asymmetry_normalized_mean": float(np.mean([r["directional_asymmetry_normalized"] for r in octa])) if octa else None,
        "asymmetry_normalized_std": float(np.std([r["directional_asymmetry_normalized"] for r in octa])) if octa else None,
        "note": ("Octahedron 150 configs carry a 0.17 percent engine_v2 systematic "
                 "offset per task brief A1 caveat. TE estimator uses per-config "
                 "equal-occupancy binning which is translation-invariant within a "
                 "trace, so the offset does not bias TE; flag preserved for audit."),
    }
    return top20, octa_flag


def spot_check(rows):
    if not OLD_FREQ_TE_JSON.exists():
        print("[spot-check] old freq-TE JSON not found; skipping")
        return {}
    with open(OLD_FREQ_TE_JSON) as f:
        old_rows = {r["config_id"]: r for r in json.load(f)}
    new_rows = {r["config_id"]: r for r in rows}
    common = sorted(set(old_rows) & set(new_rows))
    print("=== SPOT-CHECK vs finding doc 30 freq-ordered TE ===")
    print("  configs in both runs: %d" % len(common))
    if not common: return {}
    common_sorted = sorted(common, key=lambda c: old_rows[c]["directional_asymmetry_bits"])
    n = len(common_sorted)
    idxs = [0, n//4, n//2, 3*n//4, n-1]
    sample = [common_sorted[i] for i in idxs]
    n_ag = 0
    samples_log = []
    for cid in sample:
        old_a = old_rows[cid]["directional_asymmetry_bits"]
        new_a = new_rows[cid]["directional_asymmetry_bits"]
        new_norm = new_rows[cid]["directional_asymmetry_normalized"]
        new_z = new_rows[cid]["asym_z"]
        agree = (old_a >= 0) == (new_a >= 0)
        if agree: n_ag += 1
        samples_log.append(dict(
            config_id=cid, old_asym_bits=old_a, new_asym_bits=new_a,
            new_asym_norm=new_norm, new_asym_z=new_z, sign_agree=bool(agree),
        ))
        print("  %s | OLD=%+0.4f NEW=%+0.4f NORM=%+0.4f Z=%+0.2f %s" %
              (cid[:55], old_a, new_a, new_norm, new_z, "AGREE" if agree else "DISAGREE"))
    n_ag_all = sum(1 for c in common
                   if (old_rows[c]["directional_asymmetry_bits"] >= 0)
                   == (new_rows[c]["directional_asymmetry_bits"] >= 0))
    pct = 100.0 * n_ag_all / max(len(common), 1)
    print("  spot-check sign agreement: %d/5" % n_ag)
    print("  full-overlap sign agreement: %d/%d (%.1f%%)" % (n_ag_all, len(common), pct))
    return dict(n_common=len(common), n_agree_spot=n_ag, n_total_spot=5,
                n_agree_all=n_ag_all, pct_agree_all=pct, samples=samples_log)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cfgs = sorted(n for n in os.listdir(BOX2_DIR)
                  if (BOX2_DIR / n).is_dir() and not n.startswith("_"))
    print("Discovered %d configs in %s" % (len(cfgs), BOX2_DIR))
    notation = load_notation_v4()
    print("Loaded %d v4-notation entries" % len(notation))

    print("=== VALIDATION PASS (5 configs) ===")
    val_t0 = time.time()
    for c in cfgs[:5]:
        _ = metrics_one_config(BOX2_DIR / c)
    val_dt = time.time() - val_t0
    per_cfg = val_dt / 5.0
    print("  per-config wall: %.3fs; full %d-cfg projection: %.0fs (%.1f min)" %
          (per_cfg, len(cfgs), per_cfg * len(cfgs), per_cfg * len(cfgs) / 60))

    print("=== FULL SWEEP ===")
    t0 = time.time()
    rows = []; n_fail = 0
    for i, c in enumerate(cfgs):
        try:
            m = metrics_one_config(BOX2_DIR / c)
        except Exception as e:
            print("  FAIL %s: %s" % (c, e)); n_fail += 1; continue
        parsed = parse_config(c) or {}
        nv = notation.get(c, {})
        rows.append(dict(
            config_id=c, **parsed,
            cmt_hybridization_regime=nv.get("hybridization_regime"),
            cmt_coupling_mechanism=nv.get("coupling_mechanism"),
            cmt_cooperativity=nv.get("cooperativity"),
            **m,
        ))
        if (i + 1) % 100 == 0:
            print("  ...%d/%d done (%.0fs elapsed)" % (i + 1, len(cfgs), time.time() - t0))
    elapsed = time.time() - t0
    print("Completed %d configs, %d failures, wall %.0fs (%.1f min)" %
          (len(rows), n_fail, elapsed, elapsed / 60))

    with open(OUT_RESULTS, "w") as f:
        json.dump(rows, f, indent=2, default=float)
    print("Wrote %s (%.1f KB)" % (OUT_RESULTS, OUT_RESULTS.stat().st_size / 1024))

    summary = summarize(rows)
    summary.update(summarize_buckets(rows))
    top20, octa = top_and_octa(rows)
    summary["top20_by_abs_norm_asym"] = top20
    summary["octahedron_a1_caveat_flag"] = octa
    summary["spot_check_vs_finding30"] = spot_check(rows)
    with open(OUT_SUMMARY, "w") as f:
        json.dump(summary, f, indent=2, default=float)
    print("Wrote %s" % OUT_SUMMARY)


if __name__ == "__main__":
    main()
