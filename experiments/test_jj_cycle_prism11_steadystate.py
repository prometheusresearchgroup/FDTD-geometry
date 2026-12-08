"""TEST JJ-Cycle Steady-State — extend prism_11 cycle test to 40 000 steps.

Pre-registration:
  /root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/
    pending.md § 3a (cycle-attractor primitive). Original 5000-step run was
  FALSIFIED_AT_NULL_CONTROL but with the caveat that 23/25 peaks were
  ramp-dominated (linear trend > 50% of mean), so the steady-state regime
  was not actually probed.

Purpose
-------
Close the long-period-cycle loophole. If the prism_11fold near_field
25-peak structure visits modes in a TIME-SEQUENCE (cycle attractor) at a
period longer than the original 2500-sample window allowed, we should now
see it: 40 000 steps / sample_every=4 => 10 000 samples; with the same
STFT window=200 / overlap=100, we get ~98 STFT windows (vs the ~23 in the
original run).

The target config matches the original Test 3a EXACTLY (shape, topology,
coupling, drive) so that comparisons are apples-to-apples. Only changes:
  - steps: 5 000 -> 40 000   (8x longer integration)
  - sample_every: 2 -> 4     (keep n_samples = 10 000 -> output ~ same size)
  - phase-preserving probe: sim.field_component_at(..., 'z')

Cost
----
Single config sim, NX=128, 40 000 steps. ~20 min wall. Single-process.

Outputs
-------
results_test_jj_cycle_prism11_steadystate/<config_id>/
  vert_field_ez_A.npy        (n_vert_A, n_samples) signed Ez at A vertex probes
  vert_field_ez_B.npy        (n_vert_B, n_samples) signed Ez at B vertex probes
  joint_field_ez.npy         (n_samples,) signed Ez at midpoint
  joint_spec_ez.npy          (n_samples//2 + 1,) Hann FFT of detrended joint
  freqs.npy                  frequency axis (Hz)
  spectrogram_joint_mid.png  STFT figure
  cycle_analysis.json        full chain-detector verdict + null control
  meta.json                  config, drive params, steps, dt, sample_every

Verdict (in cycle_analysis.json -> 'verdict'):
  - FALSIFIED_AT_NULL_CONTROL :  chain detected but matches shuffled-noise rate
  - CONFIRMED_LONG_PERIOD_CYCLE: chain detected, null rate < 5%, period within
                                  pre-reg window
  - INCONCLUSIVE_INSUFFICIENT_STEADY_STATE: not enough non-ramp-dominated peaks
                                  to attempt detection (i.e., still in transient)
  - FALSIFIED                  :  no chain found at all (no cycling peaks)

Run
---
python3 test_jj_cycle_prism11_steadystate.py
"""

import json
import os
import sys
import time

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import stft

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from tpu_resim_engine import C_LIGHT, injection_pulsed_ft  # noqa: F401
from tpu_resim_engine_v2 import EMFDTD3DMaterial

from test_jj_fibonacci_stack import (
    NX, DX, R_CELLS,
    get_shape, get_vertex_positions, build_near_field_pair,
)


# ============================================================================
# THRESHOLDS — pre-registered, hard-coded. Per
# [[feedback_intellectual_honesty_first]]: do not tune to outcome.
# Values mirror analyze_jj_cycle_prism11.py so chain-detector behaviour is
# directly comparable to the original run.
# ============================================================================
THRESHOLDS = {
    # Sampling / integration
    "steps": 40_000,
    "sample_every": 4,             # 40 000 / 4 = 10 000 samples
    # Spectrum / peaks
    "n_top_peaks": 25,
    "peak_db_floor": -40.0,
    "peak_skip_dc_bins": 3,
    # STFT
    "stft_window_samples": 200,
    "stft_overlap_samples": 100,
    # Cycle-vs-static
    "static_cv_threshold": 0.20,   # detrended residual CV cutoff
    "min_chain_len": 3,
    "corr_peak_threshold": 0.40,
    "corr_lag_tol_frac": 0.30,
    "min_lag_windows": 1,
    "drop_initial_windows": 2,
    # Pre-reg cycle-period window (in TIME STEPS — converted to STFT windows below)
    "period_min_steps": 10,
    "period_max_steps": 1000 * 8,  # 8x longer than the 5000-step original to
                                    # accommodate longer cycles the steady-state
                                    # regime might admit.
    # Null control
    "n_null_trials": 50,
    "null_rate_pval_cutoff": 0.05,
    # Steady-state gating
    "ramp_strength_cutoff": 0.50,  # |slope*span/mean| > 0.5 => ramp-dominated
    "min_steady_state_peaks": 3,   # require >=N non-ramp peaks to declare SS reached
}

# ============================================================================
# Target config — mirrors Test 3a.
# ============================================================================
TARGET_CONFIG = {
    "shape_A": "prism_11fold",
    "shape_B": "prism_11fold",
    "topology": "near_field",
    "coupling_val": 2,
    "f_A_hz": 1.125e9,
    "decoh_A": 0.3,
    "f_B_hz": 0.750e9,
    "decoh_B": 0.3,
    "steps": THRESHOLDS["steps"],
    "sample_every": THRESHOLDS["sample_every"],
    "config_id": (
        "jj_cycle_steadystate__prism_11fold__near_field_c2"
        "__dA30_dB30__fA1125_fB0750__steps40000"
    ),
}

OUT_DIR = os.path.join(HERE, "results_test_jj_cycle_prism11_steadystate")
os.makedirs(OUT_DIR, exist_ok=True)
LOG_DIR = os.path.join(HERE, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ----------------------------------------------------------------------------
# Atomic save helpers
# ----------------------------------------------------------------------------
def _atomic_save_npy(path, arr):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.save(f, arr)
    os.rename(tmp, path)


def _atomic_save_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=2, default=float)
    os.rename(tmp, path)


# ----------------------------------------------------------------------------
# Simulation: prism_11 + prism_11 near_field with phase-preserving Ez probe
# ----------------------------------------------------------------------------
def run_sim(config, verbose=True):
    shape_A = config["shape_A"]
    shape_B = config["shape_B"]
    coupling_val = int(config["coupling_val"])
    f_A_hz = float(config["f_A_hz"])
    f_B_hz = float(config["f_B_hz"])
    decoh_A = float(config["decoh_A"])
    decoh_B = float(config["decoh_B"])
    steps = int(config["steps"])
    sample_every = int(config["sample_every"])
    nx = NX

    verts_A, faces_A = get_shape(shape_A)
    verts_B, faces_B = get_shape(shape_B)

    sim = EMFDTD3DMaterial(Nx=nx, Ny=nx, Nz=nx, dx=DX)
    R = R_CELLS
    gap = coupling_val
    sep_modified = (2 * R + gap) / R
    sep_m = sep_modified * R
    c_A = (nx // 2 - int(sep_m / 2), nx // 2, nx // 2)
    c_B = (nx // 2 + int(sep_m / 2), nx // 2, nx // 2)

    inner_A, inner_B, walls = build_near_field_pair(
        sim, verts_A, faces_A, c_A, R, verts_B, faces_B, c_B, R,
        gap_cells=gap)

    vert_pos_A = get_vertex_positions(verts_A, c_A, R)
    vert_pos_B = get_vertex_positions(verts_B, c_B, R)
    mid = ((c_A[0] + c_B[0]) // 2, c_A[1], c_A[2])

    # F-2 injection (3-source coherent), MATCHES original Test 3a so the
    # results are directly comparable. We are not changing the drive geometry
    # here — only extending integration time.
    inj_A = [vert_pos_A[0]] + (
        [vert_pos_A[1], vert_pos_A[2]] if len(vert_pos_A) >= 3 else [])
    inj_B = [vert_pos_B[0]] + (
        [vert_pos_B[1], vert_pos_B[2]] if len(vert_pos_B) >= 3 else [])

    n_samples = steps // sample_every
    n_vert_A = len(vert_pos_A)
    n_vert_B = len(vert_pos_B)

    vert_field_ez_A = np.zeros((n_vert_A, n_samples), dtype=np.float32)
    vert_field_ez_B = np.zeros((n_vert_B, n_samples), dtype=np.float32)
    joint_field_ez  = np.zeros(n_samples, dtype=np.float32)

    dt = sim.dt
    duty_A = 1.0 - decoh_A
    duty_B = 1.0 - decoh_B
    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig_A = injection_pulsed_ft(t, f_A_hz, duty=duty_A)
        sig_B = injection_pulsed_ft(t, f_B_hz, duty=duty_B)
        for (ix, iy, iz) in inj_A:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_A
        for (ix, iy, iz) in inj_B:
            if 0 <= ix < nx and 0 <= iy < nx and 0 <= iz < nx:
                sim.Ez[ix, iy, iz] += sig_B
        sim.step()

        if step % sample_every == 0 and sample_idx < n_samples:
            for i, (ix, iy, iz) in enumerate(vert_pos_A):
                vert_field_ez_A[i, sample_idx] = sim.field_component_at(ix, iy, iz, component='z')
            for i, (ix, iy, iz) in enumerate(vert_pos_B):
                vert_field_ez_B[i, sample_idx] = sim.field_component_at(ix, iy, iz, component='z')
            joint_field_ez[sample_idx] = sim.field_component_at(*mid, component='z')
            sample_idx += 1

        if verbose and (step % max(1, steps // 20) == 0 or step == steps - 1):
            elapsed = time.time() - t_start
            print(f"  step {step+1}/{steps}  ({elapsed:.0f}s)", flush=True)

    elapsed = time.time() - t_start
    fs = 1.0 / (sample_every * dt)

    return {
        "vert_field_ez_A": vert_field_ez_A,
        "vert_field_ez_B": vert_field_ez_B,
        "joint_field_ez": joint_field_ez,
        "vert_pos_A": [list(p) for p in vert_pos_A],
        "vert_pos_B": [list(p) for p in vert_pos_B],
        "mid_probe": list(mid),
        "inj_A": [list(p) for p in inj_A],
        "inj_B": [list(p) for p in inj_B],
        "dt": float(dt),
        "fs": float(fs),
        "n_samples": int(n_samples),
        "elapsed_s": float(elapsed),
    }


# ----------------------------------------------------------------------------
# Cycle-vs-static analysis (mirrors analyze_jj_cycle_prism11.py logic)
# ----------------------------------------------------------------------------
def _find_top_peaks_in_spec(spec, top_n, db_floor, skip_dc_bins):
    spec = np.asarray(spec)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return np.array([], dtype=int)
    db = 10.0 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > db_floor)
    cand = np.where(is_peak)[0] + 1
    cand = [int(c) for c in cand if c >= skip_dc_bins]
    if not cand:
        return np.array([], dtype=int)
    cand.sort(key=lambda i: -spec[i])
    return np.array(cand[:top_n], dtype=int)


def _cv(x):
    x = np.asarray(x, dtype=float)
    m = x.mean()
    if abs(m) < 1e-30:
        return 0.0
    return float(x.std() / abs(m))


def _cross_corr_peak_lag(a, b):
    a = np.asarray(a, dtype=float); a = a - a.mean()
    b = np.asarray(b, dtype=float); b = b - b.mean()
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-30 or nb < 1e-30:
        return 0.0, 0
    a = a / na; b = b / nb
    corr = np.correlate(a, b, mode="full")
    lags = np.arange(-len(a) + 1, len(a))
    valid = (lags >= -len(a) // 2) & (lags <= len(a) // 2)
    corr_v = corr[valid]; lags_v = lags[valid]
    idx = int(np.argmax(np.abs(corr_v)))
    return float(corr_v[idx]), int(lags_v[idx])


def _detect_cycle_chain(peak_amp, period_min_windows, period_max_windows,
                        bin_assignment=None):
    """Same chain detector as analyze_jj_cycle_prism11.py.detect_cycle_chain
    but driven entirely off THRESHOLDS for this test."""
    n_peaks, n_windows = peak_amp.shape
    min_chain_len = THRESHOLDS["min_chain_len"]
    corr_thresh = THRESHOLDS["corr_peak_threshold"]
    lag_tol_frac = THRESHOLDS["corr_lag_tol_frac"]
    min_lag = THRESHOLDS["min_lag_windows"]

    if n_peaks < min_chain_len:
        return {"chain_found": False, "reason": f"too few peaks ({n_peaks})"}

    lag_mat = np.zeros((n_peaks, n_peaks), dtype=int)
    corr_mat = np.zeros((n_peaks, n_peaks), dtype=float)
    bin_collision_mask = np.zeros((n_peaks, n_peaks), dtype=bool)
    for i in range(n_peaks):
        for j in range(n_peaks):
            if i == j:
                continue
            c, lag = _cross_corr_peak_lag(peak_amp[i], peak_amp[j])
            corr_mat[i, j] = c
            lag_mat[i, j] = lag
            if bin_assignment is not None and bin_assignment[i] == bin_assignment[j]:
                bin_collision_mask[i, j] = True

    sig_mask = (np.abs(corr_mat) >= corr_thresh) & (~bin_collision_mask)
    sig_lags = lag_mat[sig_mask]
    sig_lags = sig_lags[sig_lags >= min_lag]
    if len(sig_lags) == 0:
        return {"chain_found": False,
                "reason": f"no significant pairwise lags >= {min_lag} after bin-collision filter"}

    candidate_taus = sorted(set(sig_lags.tolist()))
    best_chain = None
    for tau in candidate_taus:
        if tau < min_lag:
            continue
        tol = max(1, int(lag_tol_frac * tau))
        for start in range(n_peaks):
            visited = [start]
            cur = start
            while True:
                cands = []
                for j in range(n_peaks):
                    if j == cur:
                        continue
                    if bin_collision_mask[cur, j]:
                        continue
                    if abs(lag_mat[cur, j] - tau) <= tol and abs(corr_mat[cur, j]) >= corr_thresh:
                        cands.append((j, abs(corr_mat[cur, j])))
                if not cands:
                    break
                cands.sort(key=lambda t: -t[1])
                next_node = None
                for j, _ in cands:
                    if j == start and len(visited) >= min_chain_len:
                        next_node = j; break
                    if j not in visited:
                        next_node = j; break
                if next_node is None:
                    break
                if next_node == start:
                    visited.append(start)
                    period_w = len(visited[:-1]) * tau
                    if (period_min_windows <= period_w <= period_max_windows and
                            len(visited) - 1 >= min_chain_len):
                        if best_chain is None or len(visited) > len(best_chain["chain"]):
                            best_chain = {
                                "chain": visited,
                                "tau_windows": int(tau),
                                "period_windows": int(period_w),
                                "n_peaks_in_chain": len(visited) - 1,
                            }
                    break
                visited.append(next_node)
                cur = next_node
                if len(visited) > n_peaks + 1:
                    break

    if best_chain is None:
        return {"chain_found": False,
                "reason": "no closed chain in period window",
                "candidate_taus": candidate_taus[:10]}
    best_chain["chain_found"] = True
    return best_chain


def analyse_and_save(config, sim_result):
    cid = config["config_id"]
    out_dir = os.path.join(OUT_DIR, cid)
    os.makedirs(out_dir, exist_ok=True)

    n_samples = sim_result["n_samples"]
    fs = sim_result["fs"]
    dt = sim_result["dt"]
    sample_every = int(config["sample_every"])
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)

    j_ez = sim_result["joint_field_ez"]

    _atomic_save_npy(os.path.join(out_dir, "vert_field_ez_A.npy"),
                     sim_result["vert_field_ez_A"])
    _atomic_save_npy(os.path.join(out_dir, "vert_field_ez_B.npy"),
                     sim_result["vert_field_ez_B"])
    _atomic_save_npy(os.path.join(out_dir, "joint_field_ez.npy"), j_ez)
    _atomic_save_npy(os.path.join(out_dir, "freqs.npy"), freqs.astype(np.float32))

    # Hann FFT of DC-detrended signed Ez (the joint mid probe is where the
    # 25-peak structure was identified by the JJ Prony analysis).
    j_ez_det = j_ez - float(np.mean(j_ez))
    w = np.hanning(len(j_ez_det))
    spec_joint = np.abs(np.fft.rfft(j_ez_det * w)) ** 2
    _atomic_save_npy(os.path.join(out_dir, "joint_spec_ez.npy"), spec_joint)

    top_idx = _find_top_peaks_in_spec(
        spec_joint,
        top_n=THRESHOLDS["n_top_peaks"],
        db_floor=THRESHOLDS["peak_db_floor"],
        skip_dc_bins=THRESHOLDS["peak_skip_dc_bins"])
    if len(top_idx) == 0:
        verdict_pkg = {
            "verdict": "INCONCLUSIVE_INSUFFICIENT_STEADY_STATE",
            "reason": "no spectral peaks found in joint Ez above -40 dB after detrend",
            "config_id": cid,
            "thresholds": THRESHOLDS,
        }
        _atomic_save_json(os.path.join(out_dir, "cycle_analysis.json"), verdict_pkg)
        print(f"  VERDICT: {verdict_pkg['verdict']}")
        return verdict_pkg

    peak_freqs = freqs[top_idx]
    peak_powers = spec_joint[top_idx]

    # STFT the joint Ez for chain detection.
    f_stft, t_stft, Z = stft(j_ez, fs=fs,
                              nperseg=THRESHOLDS["stft_window_samples"],
                              noverlap=THRESHOLDS["stft_overlap_samples"],
                              window="hann", return_onesided=True, scaling="psd")
    full_spectrogram = np.abs(Z)
    n_windows = full_spectrogram.shape[1]

    # Per-peak amplitude trace + bin assignment
    peak_amp = np.zeros((len(peak_freqs), n_windows), dtype=float)
    bin_assignment = np.zeros(len(peak_freqs), dtype=int)
    for i, pf in enumerate(peak_freqs):
        bin_idx = int(np.argmin(np.abs(f_stft - pf)))
        bin_assignment[i] = bin_idx
        lo = max(0, bin_idx - 1); hi = min(len(f_stft), bin_idx + 2)
        peak_amp[i] = full_spectrogram[lo:hi].mean(axis=0)

    drop_n = THRESHOLDS["drop_initial_windows"]
    ss_amp = peak_amp[:, drop_n:] if peak_amp.shape[1] > drop_n + 5 else peak_amp

    # Detrend per-peak amplitude trace; compute ramp_strength + residual CV
    if ss_amp.shape[1] > 4:
        x = np.arange(ss_amp.shape[1])
        detr = np.zeros_like(ss_amp)
        ramp_strength = np.zeros(ss_amp.shape[0])
        for i in range(ss_amp.shape[0]):
            p = np.polyfit(x, ss_amp[i], 1)
            detr[i] = ss_amp[i] - np.polyval(p, x)
            if ss_amp[i].mean() > 0:
                ramp_strength[i] = abs(p[0] * len(x) / ss_amp[i].mean())
        resid_cvs = np.array([detr[i].std() / ss_amp[i].mean()
                              if ss_amp[i].mean() > 0 else 0.0
                              for i in range(ss_amp.shape[0])])
    else:
        detr = ss_amp
        ramp_strength = np.zeros(ss_amp.shape[0])
        resid_cvs = np.array([_cv(ss_amp[i]) for i in range(ss_amp.shape[0])])

    n_ramp_dominated = int((ramp_strength > THRESHOLDS["ramp_strength_cutoff"]).sum())
    n_steady_state = len(peak_freqs) - n_ramp_dominated

    # De-duplicate STFT-bin collisions (highest-power peak per bin wins)
    bins_seen = {}
    for i in range(len(peak_freqs)):
        b = int(bin_assignment[i])
        if b not in bins_seen or peak_powers[i] > peak_powers[bins_seen[b]]:
            bins_seen[b] = i
    deduped_idx = np.array(sorted(bins_seen.values()), dtype=int)

    cycling_in_dedup = np.array(
        [i for i in deduped_idx if resid_cvs[i] >= THRESHOLDS["static_cv_threshold"]],
        dtype=int)
    n_deduped_cycling = len(cycling_in_dedup)

    # Convert pre-reg cycle period window from steps to STFT windows.
    win_step_samples = (THRESHOLDS["stft_window_samples"] -
                        THRESHOLDS["stft_overlap_samples"])
    win_step_steps = win_step_samples * sample_every
    period_min_windows = THRESHOLDS["period_min_steps"] / win_step_steps
    period_max_windows = THRESHOLDS["period_max_steps"] / win_step_steps

    chain = None
    null = {"n_trials": 0, "n_null_chains_found": 0, "null_chain_rate": 0.0}
    if n_deduped_cycling >= THRESHOLDS["min_chain_len"]:
        cycle_input = detr[cycling_in_dedup]
        chain = _detect_cycle_chain(
            cycle_input,
            period_min_windows=period_min_windows,
            period_max_windows=period_max_windows,
            bin_assignment=bin_assignment[cycling_in_dedup])
        # Null control: shuffle each peak's trace independently
        rng = np.random.default_rng(7)
        n_null_chains_found = 0
        n_trials = THRESHOLDS["n_null_trials"]
        for _ in range(n_trials):
            shuf = np.array([rng.permutation(cycle_input[i])
                             for i in range(cycle_input.shape[0])])
            n_chain = _detect_cycle_chain(
                shuf,
                period_min_windows=period_min_windows,
                period_max_windows=period_max_windows,
                bin_assignment=bin_assignment[cycling_in_dedup])
            if n_chain.get("chain_found"):
                n_null_chains_found += 1
        null = {
            "n_trials": n_trials,
            "n_null_chains_found": n_null_chains_found,
            "null_chain_rate": n_null_chains_found / n_trials,
        }
    else:
        chain = {"chain_found": False,
                 "reason": (f"only {n_deduped_cycling} deduped peaks with residual CV "
                            f">= {THRESHOLDS['static_cv_threshold']} after detrend "
                            f"(< {THRESHOLDS['min_chain_len']})")}

    # Verdict
    if n_steady_state < THRESHOLDS["min_steady_state_peaks"]:
        verdict = "INCONCLUSIVE_INSUFFICIENT_STEADY_STATE"
        verdict_reason = (f"only {n_steady_state}/{len(peak_freqs)} peaks reached "
                          f"steady-state (ramp_strength <= "
                          f"{THRESHOLDS['ramp_strength_cutoff']}); need >= "
                          f"{THRESHOLDS['min_steady_state_peaks']}")
    elif chain.get("chain_found"):
        if null["null_chain_rate"] < THRESHOLDS["null_rate_pval_cutoff"]:
            verdict = "CONFIRMED_LONG_PERIOD_CYCLE"
            T_steps = chain["period_windows"] * win_step_steps
            verdict_reason = (f"chain of {chain['n_peaks_in_chain']} peaks, "
                              f"period {T_steps} steps, null rate "
                              f"{null['null_chain_rate']:.2f} < "
                              f"{THRESHOLDS['null_rate_pval_cutoff']}")
        else:
            verdict = "FALSIFIED_AT_NULL_CONTROL"
            verdict_reason = (f"chain found but null rate "
                              f"{null['null_chain_rate']:.2f} >= "
                              f"{THRESHOLDS['null_rate_pval_cutoff']}; chain "
                              f"indistinguishable from shuffled noise")
    else:
        verdict = "FALSIFIED"
        verdict_reason = chain.get("reason", "no chain found")

    # Spectrogram figure
    fig_path = os.path.join(out_dir, "spectrogram_joint_mid.png")
    plt.figure(figsize=(11, 6))
    Sxx_db = 10 * np.log10(full_spectrogram ** 2 + 1e-30)
    ymax = peak_freqs.max() * 2.0
    ymin = max(peak_freqs.min() * 0.5, freqs[1])
    plt.pcolormesh(t_stft, f_stft / 1e9, Sxx_db, shading="auto", cmap="viridis")
    plt.colorbar(label="Power (dB)")
    plt.scatter([t_stft[0]] * len(peak_freqs), peak_freqs / 1e9,
                marker=">", color="red", s=8, label="top peaks")
    plt.ylim(ymin / 1e9, ymax / 1e9)
    plt.xlabel("time (s)"); plt.ylabel("freq (GHz)")
    plt.title(f"Spectrogram steady-state — {cid}")
    plt.tight_layout(); plt.savefig(fig_path, dpi=110); plt.close()

    summary = {
        "config_id": cid,
        "verdict": verdict,
        "verdict_reason": verdict_reason,
        "thresholds": THRESHOLDS,
        "top_peak_freqs_hz": peak_freqs.tolist(),
        "top_peak_powers": peak_powers.tolist(),
        "n_top_peaks_found": int(len(top_idx)),
        "n_stft_windows": int(n_windows),
        "n_ramp_dominated_peaks": n_ramp_dominated,
        "n_steady_state_peaks": int(n_steady_state),
        "n_deduped_cycling_peaks_after_detrend": int(n_deduped_cycling),
        "per_peak_residual_cv_after_detrend": resid_cvs.tolist(),
        "per_peak_ramp_strength": ramp_strength.tolist(),
        "chain": chain,
        "null_control": null,
        "spectrogram_png": fig_path,
        "stft_window_step_steps": int(win_step_steps),
        "period_window_in_stft_windows":
            [period_min_windows, period_max_windows],
    }

    meta = {
        "config_id": cid,
        "config": {k: v for k, v in config.items() if k != "config_id"},
        "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        "engine_probe_used": "field_component_at(component='z')",
        "design_choices": [
            ("STEPS_EXTENDED: 5000 -> 40 000 to close the long-period-cycle "
             "loophole (original Test 3a left 23/25 peaks ramp-dominated)."),
            ("SAMPLE_EVERY: 4 (vs 2 in original) keeps n_samples = 10 000 — "
             "same memory/output size, double the time-resolution-per-step."),
            ("PHASE_PRESERVING: signed Ez(t), not |E(t)|. Avoids the DC-bin "
             "contamination flagged in Thread 18."),
            ("DRIVE_GEOMETRY: F-2 3-source injection — UNCHANGED from "
             "original Test 3a so verdict comparison is apples-to-apples."),
            ("NULL_CONTROL: 50-trial shuffled-noise null per "
             "analyze_jj_cycle_prism11 pattern; verdict requires null rate "
             "< 5%."),
        ],
        "nx": NX, "dx": DX, "r_cells": R_CELLS,
        "sample_every": sample_every,
        "dt": sim_result["dt"], "fs": sim_result["fs"],
        "n_samples": sim_result["n_samples"],
        "vert_pos_A": sim_result["vert_pos_A"],
        "vert_pos_B": sim_result["vert_pos_B"],
        "mid_probe": sim_result["mid_probe"],
        "inj_A": sim_result["inj_A"],
        "inj_B": sim_result["inj_B"],
        "elapsed_s": sim_result["elapsed_s"],
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)
    _atomic_save_json(os.path.join(out_dir, "cycle_analysis.json"), summary)

    print(f"  n_top_peaks            = {len(top_idx)}")
    print(f"  n_steady_state_peaks   = {n_steady_state} "
          f"(ramp_strength <= {THRESHOLDS['ramp_strength_cutoff']})")
    print(f"  n_deduped_cycling      = {n_deduped_cycling} "
          f"(residual CV >= {THRESHOLDS['static_cv_threshold']} after detrend)")
    print(f"  chain_found            = {chain.get('chain_found')}")
    print(f"  null_chain_rate        = {null.get('null_chain_rate')}")
    print(f"  VERDICT: {verdict}")
    print(f"  reason : {verdict_reason}")
    print(f"  saved  : {out_dir}")
    return summary


# ----------------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------------
def main():
    config = dict(TARGET_CONFIG)
    cid = config["config_id"]
    out_dir = os.path.join(OUT_DIR, cid)

    if (os.path.exists(os.path.join(out_dir, "cycle_analysis.json")) and
            os.path.exists(os.path.join(out_dir, "joint_field_ez.npy"))):
        print(f"[skip] {cid} already complete")
        return

    print("=" * 70)
    print("Cycle prism_11 STEADY-STATE re-run (Test 3a follow-up)")
    print("=" * 70)
    print(f"  config_id : {cid}")
    print(f"  shape     : {config['shape_A']} x {config['shape_B']}")
    print(f"  drive     : f_A={config['f_A_hz']/1e6:.0f} MHz, "
          f"f_B={config['f_B_hz']/1e6:.0f} MHz, decoh=0.3")
    print(f"  steps     : {config['steps']} (sample_every={config['sample_every']})")
    print("=" * 70)

    t0 = time.time()
    sim_result = run_sim(config, verbose=True)
    print(f"[done] sim in {time.time()-t0:.0f}s")
    analyse_and_save(config, sim_result)


if __name__ == "__main__":
    main()
