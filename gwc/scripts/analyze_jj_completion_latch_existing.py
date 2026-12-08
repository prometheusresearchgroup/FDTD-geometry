#!/usr/bin/env python3
"""analyze_jj_completion_latch_existing.py -- Thread 20 / Test JJ-CL-3 (phase-aware).

Passive analysis on the 750-config BOX-2 phase-preserving JJ pickle for
delayed-choice / postselection-conditional fingerprint asymmetry, the
cheapest of three completion-latch primitive class tests. No new FDTD.

Hypotheses:
  H1: top-quartile final-A-energy configs differ systematically in per-probe
      phase distribution at the joint-mode peak from rejected bottom 3/4.
  H2: time-reversed Ez(A)<->Ez(B) cross-correlation differs from forward
      beyond float32 noise floor (~1e-7).
  H3: signal concentrates in near_field topology (the only one with
      measurable mag_ratio > 1e-3 in the original BOX-1 pickle).
  H4: null result narrows spatial-asymmetric-absorption mechanism candidate
      but does NOT kill the completion-latch primitive class.

Per [[feedback_intellectual_honesty_first]] +
[[feedback_dont_dismiss_stigma_tagged_ideas]] -- honest-negative readiness.

Output: data/analyses/thread20_postselection/results.json
See: tests/lookup_findings/39_thread20_postselection_phase_aware_2026-05-15.md
"""
import os, sys, json, time, math, re
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path("/root/rhetroiluso/prometheus_research_group/geometric_wave_compute")
PICKLE = ROOT / "data" / "results_test_jj_box2_producerfix"
OUT_DIR = ROOT / "data" / "analyses" / "thread20_postselection"
OUT_DIR.mkdir(parents=True, exist_ok=True)

FLOAT32_NF = 1e-7


def parse_name(name):
    parts = name.split("__")
    out = {"config_id": name, "shape_pair": parts[0]}
    if len(parts) >= 2:
        tf = parts[1]
        if "_c" in tf:
            topo, c = tf.rsplit("_c", 1)
            out["topology"] = topo
            try: out["coupling"] = int(c)
            except Exception: out["coupling"] = -1
        else:
            out["topology"] = tf
            out["coupling"] = -1
    return out


def parse_drive(name):
    m = re.search(r"dA(\d+)_dB(\d+)__fA(\d+)_fB(\d+)", name)
    return tuple(int(x) for x in m.groups()) if m else None


def cmean_std(angles):
    if len(angles) == 0: return 0.0, 0.0
    z = np.exp(1j * np.asarray(angles, dtype=np.float64))
    m = np.mean(z); R = min(float(np.abs(m)), 1.0)
    return float(np.angle(m)), float(math.sqrt(-2.0 * math.log(R + 1e-30)))


def trc(ezA, ezB):
    """Forward vs time-reversed cross-correlation between probe-0 of cluster
    A and cluster B. Returns (delta_zero_lag_ratio, delta_peak_lag_ratio,
    fz, rz, fp, rp, above_noise_floor)."""
    a = np.asarray(ezA, dtype=np.float64); b = np.asarray(ezB, dtype=np.float64)
    n = min(len(a), len(b))
    a = a[:n] - a[:n].mean(); b = b[:n] - b[:n].mean()
    na = float(np.linalg.norm(a)); nb = float(np.linalg.norm(b))
    if na < 1e-30 or nb < 1e-30: return 0.0,0.0,0.0,0.0,0.0,0.0,False
    fz = float(np.dot(a,b))/(na*nb)
    rz = float(np.dot(a,b[::-1]))/(na*nb)
    fa = np.fft.rfft(a); fb = np.fft.rfft(b); fbR = np.fft.rfft(b[::-1])
    cfwd = np.fft.irfft(fa*np.conj(fb), n)
    crev = np.fft.irfft(fa*np.conj(fbR), n)
    fp = float(np.max(np.abs(cfwd)))/(na*nb)
    rp = float(np.max(np.abs(crev)))/(na*nb)
    dz = fz - rz
    nz = max(abs(fz), abs(rz), 1e-30)
    dpr = (fp-rp)/max(abs(fp),abs(rp),1e-30)
    return float(dz/nz), float(dpr), fz, rz, fp, rp, bool(abs(dz/nz) > FLOAT32_NF)


def analyse_config(cfg_dir):
    """Per-config metrics: final-A energy postselection metric, per-probe
    phase circular mean at joint peak, time-reversed cross-corr asymmetry."""
    name = cfg_dir.name
    info = parse_name(name)
    try:
        freqs = np.load(cfg_dir/"freqs.npy")
        vsAc = np.load(cfg_dir/"vert_spec_A_complex.npy")
        vsBc = np.load(cfg_dir/"vert_spec_B_complex.npy")
        jc = np.load(cfg_dir/"joint_spec_complex.npy")
        ezA = np.load(cfg_dir/"vert_field_A_ez_trace.npy")
        ezB = np.load(cfg_dir/"vert_field_B_ez_trace.npy")
        with open(cfg_dir/"derived_fingerprint.json") as f:
            dr = json.load(f)
    except Exception as e:
        return {**info, "ok": False, "error": str(e)}
    tail = max(1, ezA.shape[1] // 20)
    fA = float(np.mean(np.sum(ezA.astype(np.float64)[:, -tail:]**2, axis=0)))
    fB = float(np.mean(np.sum(ezB.astype(np.float64)[:, -tail:]**2, axis=0)))
    mag = np.abs(jc).copy(); mag[:5] = 0
    pb = int(np.argmax(mag)); pf = float(freqs[pb]); pa = float(mag[pb])
    phA = np.angle(vsAc[:, pb]); phB = np.angle(vsBc[:, pb])
    mA, sA = cmean_std(phA); mB, sB = cmean_std(phB)
    abo = float((mB - mA + np.pi) % (2*np.pi) - np.pi)
    dzlr, dplr, fz, rz, fp, rp, above = trc(ezA[0], ezB[0])
    return {**info, "ok": True, "final_A": fA, "final_B": fB,
            "peak_bin": pb, "peak_freq": pf, "peak_abs": pa,
            "mA": mA, "mB": mB, "sA": sA, "sB": sB, "abo": abo,
            "dzlr": dzlr, "dplr": dplr, "fz": fz, "rz": rz, "fp": fp, "rp": rp,
            "above": above, "mr": float(dr.get("magnitude_ratio", 1.0))}


def km(rs, key):
    return np.mean(np.exp(1j * np.array([r[key] for r in rs], dtype=np.float64)))


def cmp_phase(sl, rj):
    """Kuiper-like phase-distribution distance between two groups."""
    if not sl or not rj: return None
    vsA = km(sl,"mA"); vrA = km(rj,"mA")
    vsB = km(sl,"mB"); vrB = km(rj,"mB")
    return {"n_selected": len(sl), "n_rejected": len(rj),
            "sel_phase_meanA": float(np.angle(vsA)),
            "rej_phase_meanA": float(np.angle(vrA)),
            "sel_phase_meanB": float(np.angle(vsB)),
            "rej_phase_meanB": float(np.angle(vrB)),
            "delta_phase_meanA": float(np.angle(vsA/(vrA+1e-30))),
            "delta_phase_meanB": float(np.angle(vsB/(vrB+1e-30))),
            "kuiper_like_A": float(np.abs(vsA-vrA)),
            "kuiper_like_B": float(np.abs(vsB-vrB)),
            "sel_phase_stdA_mean": float(np.mean([r["sA"] for r in sl])),
            "rej_phase_stdA_mean": float(np.mean([r["sA"] for r in rj])),
            "sel_phase_stdB_mean": float(np.mean([r["sB"] for r in sl])),
            "rej_phase_stdB_mean": float(np.mean([r["sB"] for r in rj])),
            "sel_ab_phase_offset_mean": float(np.angle(km(sl,"abo"))),
            "rej_ab_phase_offset_mean": float(np.angle(km(rj,"abo")))}


def tr_agg(rs):
    """Time-reversed correlation aggregate."""
    if not rs: return None
    dzl = np.array([r["dzlr"] for r in rs], dtype=np.float64)
    dpl = np.array([r["dplr"] for r in rs], dtype=np.float64)
    ab = np.array([r["above"] for r in rs])
    return {"n": int(len(rs)),
            "delta_zero_lag_mean": float(np.mean(dzl)),
            "delta_zero_lag_median": float(np.median(dzl)),
            "delta_zero_lag_abs_mean": float(np.mean(np.abs(dzl))),
            "delta_zero_lag_max_abs": float(np.max(np.abs(dzl))),
            "delta_peak_lag_mean": float(np.mean(dpl)),
            "delta_peak_lag_median": float(np.median(dpl)),
            "delta_peak_lag_abs_mean": float(np.mean(np.abs(dpl))),
            "delta_peak_lag_max_abs": float(np.max(np.abs(dpl))),
            "frac_above_noise_floor": float(np.mean(ab))}


def split_q(rs, q=0.75):
    """Naive top-quartile split on final_A (uncontrolled)."""
    if len(rs) < 8: return [], rs, None
    v = np.array([r["final_A"] for r in rs], dtype=np.float64)
    thr = float(np.quantile(v, q))
    sel=[]; rej=[]
    for r,x in zip(rs, v): (sel if x >= thr else rej).append(r)
    return sel, rej, thr


def dc_split(grp):
    """Drive-controlled top-quartile split: top-quartile WITHIN each
    (dA,dB,fA,fB) drive bucket. Eliminates the drive-protocol confound."""
    g = defaultdict(list)
    for r in grp: g[parse_drive(r["config_id"])].append(r)
    s=[]; rj=[]
    for d, gr in g.items():
        v = np.array([x["final_A"] for x in gr], dtype=np.float64)
        thr = np.quantile(v, 0.75)
        for x, vx in zip(gr, v): (s if vx >= thr else rj).append(x)
    return s, rj


def perm_naive(grp, key, obs, nperm=400, seed=13):
    rng = np.random.default_rng(seed)
    arr = np.array([r[key] for r in grp], dtype=np.float64)
    n = len(grp); n_sel = max(1, n//4); null = []
    for _ in range(nperm):
        idx = rng.permutation(n)
        s = arr[idx[:n_sel]]; r = arr[idx[n_sel:]]
        null.append(np.abs(np.mean(np.exp(1j*s)) - np.mean(np.exp(1j*r))))
    null = np.array(null)
    return float(np.mean(null >= obs)), float(np.median(null)), float(np.quantile(null, 0.95))


def perm_drive_controlled(grp, key, obs, nperm=400, seed=13):
    """Drive-controlled permutation null: shuffle selection labels WITHIN
    each drive bucket, preserving the drive-parameter distribution across
    selected vs rejected."""
    rng = np.random.default_rng(seed); null = []
    for _ in range(nperm):
        gg = defaultdict(list)
        for r in grp: gg[parse_drive(r["config_id"])].append(r)
        s=[]; rj=[]
        for d, gr in gg.items():
            n = len(gr); n_sel = max(1, n//4)
            idx = rng.permutation(n)
            for i, x in enumerate(gr):
                (s if idx[i] < n_sel else rj).append(x)
        null.append(np.abs(km(s, key) - km(rj, key)))
    null = np.array(null)
    return float(np.mean(null >= obs)), float(np.median(null)), float(np.quantile(null, 0.95))


def main():
    t0 = time.time()
    cfg_dirs = sorted([d for d in PICKLE.iterdir() if d.is_dir() and not d.name.startswith("_")])
    print(f"Found {len(cfg_dirs)} config dirs", flush=True)
    rows = []; n_err = 0
    for i, d in enumerate(cfg_dirs):
        if i and i % 100 == 0:
            print(f"  [{i:4d}/{len(cfg_dirs)}] t={time.time()-t0:.1f}s", flush=True)
        try:
            r = analyse_config(d)
            if r.get("ok"): rows.append(r)
            else: n_err += 1
        except Exception as e:
            n_err += 1
            print(f"  ERR {d.name}: {e}", flush=True)
    stage1 = time.time() - t0
    print(f"  parsed {len(rows)} configs, {n_err} errors in {stage1:.1f}s", flush=True)

    # ALL configs
    sa, ra, thr_all = split_q(rows)
    all_phase = cmp_phase(sa, ra)
    all_tr = {"all_configs": tr_agg(rows),
              "selected_top_quartile": tr_agg(sa),
              "rejected_bottom_3q": tr_agg(ra)}

    # by topology -- naive + drive-controlled + perm p-values
    by_topo = {}
    for topo in ["aperture", "near_field", "shared_wall"]:
        grp = [r for r in rows if r["topology"] == topo]
        ns, nr, nthr = split_q(grp); ds, dr = dc_split(grp)
        np_phase = cmp_phase(ns, nr); dc_phase = cmp_phase(ds, dr)
        nkA = np_phase["kuiper_like_A"]; nkB = np_phase["kuiper_like_B"]
        dkA = dc_phase["kuiper_like_A"]; dkB = dc_phase["kuiper_like_B"]
        pNA, mNA, qNA = perm_naive(grp, "mA", nkA)
        pNB, mNB, qNB = perm_naive(grp, "mB", nkB)
        pDA, mDA, qDA = perm_drive_controlled(grp, "mA", dkA)
        pDB, mDB, qDB = perm_drive_controlled(grp, "mB", dkB)
        by_topo[topo] = {
            "n": len(grp), "naive_postselection_threshold_final_A_energy": nthr,
            "naive_phase_comparison": np_phase,
            "drive_controlled_phase_comparison": dc_phase,
            "naive_kA_pval": pNA, "naive_null_95_kA": qNA, "naive_null_median_kA": mNA,
            "naive_kB_pval": pNB, "naive_null_95_kB": qNB, "naive_null_median_kB": mNB,
            "dc_kA_pval": pDA, "dc_null_95_kA": qDA, "dc_null_median_kA": mDA,
            "dc_kB_pval": pDB, "dc_null_95_kB": qDB, "dc_null_median_kB": mDB,
            "time_reversed_all": tr_agg(grp),
            "time_reversed_selected_naive": tr_agg(ns),
            "time_reversed_rejected_naive": tr_agg(nr)}

    # by shape pair (naive only)
    by_shape = {}
    for sp in sorted(set(r["shape_pair"] for r in rows)):
        grp = [r for r in rows if r["shape_pair"] == sp]
        sl, rj, thr = split_q(grp)
        by_shape[sp] = {"n": len(grp), "naive_postselection_threshold": thr,
                        "naive_phase_comparison": cmp_phase(sl, rj),
                        "time_reversed_all": tr_agg(grp)}

    # near_field mag_ratio split: |mr-1|>=1e-4 since this pickle has
    # max |mr-1| ~ 5e-4 (below the original 1e-3 threshold).
    nf = [r for r in rows if r["topology"] == "near_field"]
    nfc = [r for r in nf if abs(r["mr"] - 1.0) >= 1e-4]
    nfu = [r for r in nf if abs(r["mr"] - 1.0) < 1e-4]
    def blk(grp):
        if len(grp) < 8: return None
        sl, rj, thr = split_q(grp)
        return {"n": len(grp), "naive_postselection_threshold": thr,
                "naive_phase_comparison": cmp_phase(sl, rj),
                "time_reversed_all": tr_agg(grp),
                "mag_ratio_min": float(min(r["mr"] for r in grp)),
                "mag_ratio_max": float(max(r["mr"] for r in grp))}
    nf_split = {"n_total": len(nf), "n_coupled_abs_mr_minus_1_geq_1e-4": len(nfc),
                "n_uncoupled": len(nfu),
                "coupled": blk(nfc), "uncoupled": blk(nfu)}

    # verdict assembly: ANY metric in ANY bucket above the Bonferroni-
    # corrected threshold? With 6 simultaneous tests (3 topologies x 2
    # phase metrics), alpha_corrected = 0.05/6 = 0.00833.
    BONFERRONI_ALPHA = 0.05 / 6
    signal_hits = []
    for topo, blk_ in by_topo.items():
        if blk_["dc_kA_pval"] < BONFERRONI_ALPHA:
            signal_hits.append({"where": f"topology={topo}", "metric": "dc_kA",
                                "value": blk_["drive_controlled_phase_comparison"]["kuiper_like_A"],
                                "p_value": blk_["dc_kA_pval"], "threshold": BONFERRONI_ALPHA})
        if blk_["dc_kB_pval"] < BONFERRONI_ALPHA:
            signal_hits.append({"where": f"topology={topo}", "metric": "dc_kB",
                                "value": blk_["drive_controlled_phase_comparison"]["kuiper_like_B"],
                                "p_value": blk_["dc_kB_pval"], "threshold": BONFERRONI_ALPHA})
    verdict_headline = "HONEST_NEGATIVE" if len(signal_hits) == 0 else "SIGNAL_DETECTED"

    result = {
        "_meta": {
            "analysis": "thread20_postselection_phase_aware",
            "pickle_dir": str(PICKLE),
            "n_configs_scanned": len(cfg_dirs),
            "n_configs_analysed_ok": len(rows),
            "n_errors": n_err,
            "stage1_elapsed_s": round(stage1, 2),
            "bonferroni_alpha": BONFERRONI_ALPHA,
            "protocol": {
                "postselection": "top quartile of final-time vertex-A energy (mean of last 5%% of samples of sum-over-probes Ez^2).",
                "drive_controlled_postselection": "top quartile within each (dA,dB,fA,fB) drive bucket.",
                "phase_metric": "kuiper_like = ||<exp(i*theta)>_sel - <exp(i*theta)>_rej|| over per-probe-phase-at-joint-peak distributions.",
                "time_reversed_metric": "forward vs reversed cross-corr of probe-0 cluster-A Ez vs probe-0 cluster-B Ez; delta_peak_lag_ratio is the substrate-meaningful one.",
                "permutation_null": "400 permutations; naive shuffles labels uniformly; drive-controlled shuffles within each (dA,dB,fA,fB) bucket."},
            "caveats": {
                "float32_traces": "Ez traces float32; promoted to float64 in correlation block.",
                "octahedron_offset": "octahedron configs (150/750) carry 0.17%% engine_v2 systematic offset; flagged not removed.",
                "complex_spec_windowed": "vert_spec_*_complex is producer-windowed (Hanning) FFT.",
                "mag_ratio_scale": "This pickle has max |mag_ratio-1|=4.9e-4; BELOW the 1e-3 threshold the task posed. Re-split at 1e-4 captures the upper tail."}},
        "verdict": {"headline": verdict_headline, "signal_hits": signal_hits},
        "aggregate_all": {
            "n": len(rows),
            "naive_postselection_threshold_final_A_energy": thr_all,
            "naive_phase_comparison_selected_vs_rejected": all_phase,
            "time_reversed_all_configs": all_tr["all_configs"],
            "time_reversed_selected_top_quartile": all_tr["selected_top_quartile"],
            "time_reversed_rejected_bottom_3q": all_tr["rejected_bottom_3q"]},
        "by_topology": by_topo,
        "by_shape_pair": by_shape,
        "near_field_mag_ratio_split_at_1e-4": nf_split}

    out_path = OUT_DIR / "results.json"
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2, default=str)
    print(f"wrote {out_path} verdict={verdict_headline} hits={len(signal_hits)} elapsed={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
