"""Cycle-vs-static analysis for the JJ-Cycle prism_11 trace.

Inputs:
  results_test_jj_cycle_prism11/<config_id>/
    vert_field_A.npy, vert_field_B.npy, joint_field.npy,
    vert_spec_A.npy, vert_spec_B.npy, joint_spec.npy,
    freqs.npy, meta.json

Method:
  1. Load each per-vertex E-field magnitude trace.
  2. STFT each trace (window ~200 samples, 50% overlap).
  3. Identify the 25 strongest spectral peaks (per-vertex aggregated spectrum).
  4. For each peak, extract amplitude-vs-time across STFT windows.
  5. Cycle-vs-static decision per peak:
        - amplitude CV across windows ≥ STATIC_CV_THRESHOLD => "cycling"
        - else                                              => "static"
  6. For cycling peaks, look for a coherent permutation cycle by cross-correlating
     amplitude traces. If ≥3 peaks form a chain (A→B→C→A) with consistent lag τ
     and total period T = N·τ in [10, 1000] STEPS (i.e., [5, 500] samples since
     sample_every=2), call it CYCLE CONFIRMED.

Outputs:
  results_test_jj_cycle_prism11/<config_id>/
    spectrogram_v<i>.png         (per-vertex spectrogram, top-25 peaks marked)
    peak_amplitude_traces.npy    (n_peaks × n_windows) amplitude trace per peak
    peak_amplitude_traces.png    overlay plot
    cycle_analysis.json          full verdict + per-peak stats
"""

import argparse
import json
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import stft

DATA_ROOT = "/root/tpu_resim_2026_05_09/results_test_jj_cycle_prism11"

# --- thresholds for cycle detection -----------------------------------------
N_TOP_PEAKS = 25                     # per-cell top peaks to track (pre-reg)
STFT_WINDOW = 200                    # samples (= 400 steps at sample_every=2)
STFT_OVERLAP = 100                   # samples
STATIC_CV_THRESHOLD = 0.20           # amplitude CV across windows; below = static
PERIOD_MIN_STEPS = 10                # pre-reg window for cycle period
PERIOD_MAX_STEPS = 1000
MIN_CHAIN_LEN = 3                    # ≥3 peaks must chain to confirm a cycle
CORR_LAG_TOL_FRAC = 0.30             # τ tolerance: 30% of dominant lag
CORR_PEAK_THRESHOLD = 0.40           # cross-corr peak required for "leads"


def find_top_peaks(spec, freqs, top_n=N_TOP_PEAKS, noise_db=-40, skip_dc_bins=3):
    """Return indices of the top-N spectral peaks in spec.

    skip_dc_bins: ignore the first N freq bins (DC dominates the per-vertex
    field-magnitude spectra; the 25-peak structure lives at higher freq).
    """
    spec = np.asarray(spec)
    if not np.isfinite(spec).all() or spec.max() <= 0:
        return np.array([], dtype=int)
    db = 10 * np.log10(spec / spec.max() + 1e-30)
    is_peak = (spec[1:-1] > spec[:-2]) & (spec[1:-1] > spec[2:]) & (db[1:-1] > noise_db)
    cand = np.where(is_peak)[0] + 1
    cand = [c for c in cand if c >= skip_dc_bins]
    if len(cand) == 0:
        return np.array([], dtype=int)
    cand = sorted(cand, key=lambda i: -spec[i])[:top_n]
    return np.array(cand, dtype=int)


def stft_amplitude_at_peaks(field, fs, peak_freqs, window=STFT_WINDOW, overlap=STFT_OVERLAP,
                              dedup_bin_collision=True):
    """STFT the time-domain field, return amplitude at each peak frequency
    over each STFT window. Returns (n_peaks, n_windows) and the time axis.

    dedup_bin_collision: when multiple peaks land in the SAME STFT bin
    (because the joint-spec frequency resolution 61 MHz is finer than the
    STFT bin width 763 MHz), they read the same trace and produce spurious
    perfect correlations. Returns a `bin_assignment` array so the caller
    can de-duplicate. The amp values themselves are kept per-input-peak (we
    still need them for plotting), but the cycle-chain detector should
    skip pairs from the same bin.
    """
    f_stft, t_stft, Z = stft(field, fs=fs, nperseg=window, noverlap=overlap,
                              window="hann", return_onesided=True, scaling="psd")
    amp = np.abs(Z)  # shape (n_freq_bins, n_windows)
    peak_amp = np.zeros((len(peak_freqs), len(t_stft)), dtype=float)
    bin_assignment = np.zeros(len(peak_freqs), dtype=int)
    for i, pf in enumerate(peak_freqs):
        bin_idx = int(np.argmin(np.abs(f_stft - pf)))
        bin_assignment[i] = bin_idx
        # Average over a small bin neighborhood for robustness
        lo = max(0, bin_idx - 1)
        hi = min(len(f_stft), bin_idx + 2)
        peak_amp[i] = amp[lo:hi].mean(axis=0)
    return peak_amp, t_stft, f_stft, amp, bin_assignment


def cv(x):
    x = np.asarray(x, dtype=float)
    m = x.mean()
    if abs(m) < 1e-30:
        return 0.0
    return float(x.std() / abs(m))


def cross_corr_peak_lag(a, b):
    """Lag τ at which b LEADS a is positive (b at t+τ correlates with a at t).
    Returns (max_corr_value, lag_in_windows). Both inputs zero-mean'd & normed."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    a = a - a.mean()
    b = b - b.mean()
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-30 or nb < 1e-30:
        return 0.0, 0
    a = a / na
    b = b / nb
    # full correlation; lag k means a[t] · b[t+k]
    corr = np.correlate(a, b, mode="full")
    lags = np.arange(-len(a) + 1, len(a))
    # Restrict to non-trivial lags (|lag| ≤ len/2)
    valid = (lags >= -len(a) // 2) & (lags <= len(a) // 2)
    corr_v = corr[valid]
    lags_v = lags[valid]
    idx = int(np.argmax(np.abs(corr_v)))
    return float(corr_v[idx]), int(lags_v[idx])


def detect_cycle_chain(peak_amp, period_min_windows, period_max_windows,
                        bin_assignment=None, min_lag=1, drop_initial_windows=2):
    """Look for a permutation chain: peak0 leads peak1 by τ, peak1 leads peak2
    by τ, ..., peakN leads peak0 by τ (within tolerance).

    bin_assignment: optional (n_peaks,) array mapping each peak to its STFT
      bin. If two peaks share a bin they trivially correlate at lag 0 — those
      pairs are excluded.
    min_lag: minimum lag (in STFT windows) required for a "leads" relationship.
      Set to ≥1 to exclude lag-0 correlations (which trivially co-occur during
      the drive turn-on transient).
    drop_initial_windows: drop the first N STFT windows from each amplitude
      trace before computing CV / cross-correlations. The pulsed F-2 drive
      ramps up over the first ~2 windows, producing a common ramp that
      cross-correlates everything at lag 0 — that's NOT a cycle, that's a
      shared transient.

    Returns dict with chain info (or empty if no chain).
    """
    if drop_initial_windows > 0 and peak_amp.shape[1] > drop_initial_windows + 5:
        peak_amp = peak_amp[:, drop_initial_windows:]
    n_peaks, n_windows = peak_amp.shape
    if n_peaks < MIN_CHAIN_LEN:
        return {"chain_found": False, "reason": f"too few peaks ({n_peaks})"}

    # Build pairwise lag matrix (positive lag = j leads i)
    lag_mat = np.zeros((n_peaks, n_peaks), dtype=int)
    corr_mat = np.zeros((n_peaks, n_peaks), dtype=float)
    bin_collision_mask = np.zeros((n_peaks, n_peaks), dtype=bool)
    for i in range(n_peaks):
        for j in range(n_peaks):
            if i == j:
                continue
            c, lag = cross_corr_peak_lag(peak_amp[i], peak_amp[j])
            corr_mat[i, j] = c
            lag_mat[i, j] = lag
            if bin_assignment is not None and bin_assignment[i] == bin_assignment[j]:
                bin_collision_mask[i, j] = True

    # Require: significant correlation AND non-trivial lag AND distinct STFT bin
    sig_mask = (np.abs(corr_mat) >= CORR_PEAK_THRESHOLD) & (~bin_collision_mask)
    sig_lags = lag_mat[sig_mask]
    sig_lags = sig_lags[sig_lags >= min_lag]  # j leads i by at least min_lag
    if len(sig_lags) == 0:
        return {"chain_found": False,
                "reason": f"no significant pairwise lags with lag>={min_lag} after bin-collision filter",
                "max_corr_offdiag_distinct_bin": float(np.abs(corr_mat[~bin_collision_mask]).max())
                    if (~bin_collision_mask).any() else 0.0,
                "n_significant_pairs_lag0_or_more": int((np.abs(corr_mat) >= CORR_PEAK_THRESHOLD).sum()),
                "n_significant_pairs_non_collision_min_lag": 0,
                "n_bin_collisions": int(bin_collision_mask.sum() // 2)}

    # Try each candidate τ
    candidate_taus = sorted(set(sig_lags.tolist()))
    best_chain = None
    for tau in candidate_taus:
        if tau < min_lag:
            continue
        tol = max(1, int(CORR_LAG_TOL_FRAC * tau))
        # Greedy chain construction: start from each peak; follow "j leads i by ~τ" links
        for start in range(n_peaks):
            visited = [start]
            cur = start
            while True:
                # Find a j (not yet visited or visited == start to close) where j leads cur by ~τ
                cands = []
                for j in range(n_peaks):
                    if j == cur:
                        continue
                    if bin_collision_mask[cur, j]:
                        continue  # skip same-STFT-bin pairs
                    if abs(lag_mat[cur, j] - tau) <= tol and abs(corr_mat[cur, j]) >= CORR_PEAK_THRESHOLD:
                        cands.append((j, abs(corr_mat[cur, j])))
                if not cands:
                    break
                # Pick highest-correlation candidate that isn't visited (to extend chain)
                # OR start (to close chain)
                cands.sort(key=lambda t: -t[1])
                next_node = None
                for j, _ in cands:
                    if j == start and len(visited) >= MIN_CHAIN_LEN:
                        # Closes the chain
                        next_node = j
                        break
                    if j not in visited:
                        next_node = j
                        break
                if next_node is None:
                    break
                if next_node == start:
                    # Closed
                    visited.append(start)
                    chain_period_windows = len(visited[:-1]) * tau
                    if (period_min_windows <= chain_period_windows <= period_max_windows and
                            len(visited) - 1 >= MIN_CHAIN_LEN):
                        if best_chain is None or len(visited) > len(best_chain["chain"]):
                            best_chain = {
                                "chain": visited,
                                "tau_windows": int(tau),
                                "period_windows": int(chain_period_windows),
                                "n_peaks_in_chain": len(visited) - 1,
                            }
                    break
                visited.append(next_node)
                cur = next_node
                if len(visited) > n_peaks + 1:
                    break  # safety

    if best_chain is None:
        return {
            "chain_found": False,
            "reason": "no closed chain in period window",
            "candidate_taus": candidate_taus[:10],
            "n_significant_pairs": int(sig_mask.sum()),
            "max_corr": float(np.abs(corr_mat).max()),
        }
    best_chain["chain_found"] = True
    best_chain["max_corr"] = float(np.abs(corr_mat).max())
    return best_chain


def analyze_one(out_dir, sample_every=2):
    """Run the full cycle-vs-static analysis on one config dir."""
    print(f"\n{'='*70}")
    print(f"ANALYSING: {out_dir}")
    print(f"{'='*70}")

    meta = json.load(open(os.path.join(out_dir, "meta.json")))
    fs = meta["fs"]
    dt = meta["dt"]
    n_samples = meta["n_samples"]

    # Load fields
    vert_field_A = np.load(os.path.join(out_dir, "vert_field_A.npy"))
    vert_field_B = np.load(os.path.join(out_dir, "vert_field_B.npy"))
    joint_field  = np.load(os.path.join(out_dir, "joint_field.npy"))
    freqs        = np.load(os.path.join(out_dir, "freqs.npy"))
    vert_spec_A  = np.load(os.path.join(out_dir, "vert_spec_A.npy"))
    vert_spec_B  = np.load(os.path.join(out_dir, "vert_spec_B.npy"))
    joint_spec   = np.load(os.path.join(out_dir, "joint_spec.npy"))

    n_vert_A = vert_field_A.shape[0]
    n_vert_B = vert_field_B.shape[0]
    print(f"  n_vert_A={n_vert_A}, n_vert_B={n_vert_B}, n_samples={n_samples}, fs={fs:.3e}")

    # JJ-style 25-peak structure lives in the JOINT (wall-midpoint) spectrum
    # at -40 dB threshold. The per-vertex E-field magnitude spectra are
    # DC-dominated (raw |E| has a non-zero mean) so picking top-25 from
    # vertex aggregates returns just the drive harmonics. The JJ schema
    # uses joint_top_peaks at -40 dB — we mirror that convention here so the
    # 25 peaks we test ARE the same 25 peaks the JJ extended-prism analysis
    # cited as the "0 → 25 peak swing" finding.
    top_idx = find_top_peaks(joint_spec, freqs, top_n=N_TOP_PEAKS, noise_db=-40)
    if len(top_idx) == 0:
        print("  NO PEAKS FOUND in joint_spec — falling back to aggregate vertex spec")
        agg_spec = vert_spec_A.sum(axis=0) + vert_spec_B.sum(axis=0)
        top_idx = find_top_peaks(agg_spec, freqs, top_n=N_TOP_PEAKS, noise_db=-40)
    if len(top_idx) == 0:
        print("  STILL NO PEAKS — aborting analysis")
        return None
    peak_freqs = freqs[top_idx]
    peak_powers = joint_spec[top_idx]
    print(f"  Top-{len(top_idx)} peaks (joint spec @ -40dB, skip DC): "
          f"{peak_freqs.min()/1e9:.2f}-{peak_freqs.max()/1e9:.2f} GHz, "
          f"power range {peak_powers.min():.2e}–{peak_powers.max():.2e}")

    # Time-domain views to STFT for cycle detection. The joint_field is the
    # readout where the 25-peak structure lives (cell A and cell B vertex
    # fields are dominated by their respective drive injections, so the
    # joint_field is the most informative for cycle-vs-static).
    all_traces = [joint_field] + list(vert_field_A) + list(vert_field_B)
    trace_labels = (
        ["joint_mid"] +
        [f"A_v{i}" for i in range(n_vert_A)] +
        [f"B_v{i}" for i in range(n_vert_B)]
    )

    period_min_windows = PERIOD_MIN_STEPS / sample_every / (STFT_WINDOW - STFT_OVERLAP)
    period_max_windows = PERIOD_MAX_STEPS / sample_every / (STFT_WINDOW - STFT_OVERLAP)
    # Convert: window-step is (STFT_WINDOW - STFT_OVERLAP) samples = 100 samples = 200 STEPS.
    # So 1 STFT-window-step = 200 steps.
    print(f"  STFT window-step = {(STFT_WINDOW - STFT_OVERLAP) * sample_every} steps")
    print(f"  Pre-reg cycle period window [{PERIOD_MIN_STEPS}, {PERIOD_MAX_STEPS}] steps")
    print(f"    → STFT window-counts [{period_min_windows:.2f}, {period_max_windows:.2f}]")

    # Two views (both should agree if a cycle is real):
    #   (a) JOINT_MID: the wall-midpoint readout where the 25-peak structure
    #       was identified by the JJ Prony analysis. This is the primary view.
    #   (b) AGGREGATE: sum across all vertices + joint, for SNR backup.
    agg_field = np.sum(np.array(all_traces, dtype=np.float64), axis=0)
    views = {
        "joint_mid": joint_field,
        "aggregate": agg_field,
    }

    verdict_per_view = {}
    DROP_INITIAL_WINDOWS = 2  # drop pulsed-drive ramp-up windows
    DETREND = True            # remove linear ramp before cycle / CV analysis
    for view_name, field in views.items():
        peak_amp, t_stft, f_stft, full_spectrogram, bin_assignment = stft_amplitude_at_peaks(
            field, fs, peak_freqs, window=STFT_WINDOW, overlap=STFT_OVERLAP)
        n_windows = peak_amp.shape[1]

        # Per-peak CV across windows — drop the first DROP_INITIAL_WINDOWS samples
        # from the steady-state CV calc, so the drive-ramp transient doesn't
        # inflate every CV indiscriminately. Also (DETREND) remove the linear
        # ramp: if the trace is just smoothly building up to steady state,
        # that's not "cycling", that's the drive turning on. A real cycle
        # produces oscillation around the trend.
        ss_amp = peak_amp[:, DROP_INITIAL_WINDOWS:] if peak_amp.shape[1] > DROP_INITIAL_WINDOWS + 5 else peak_amp
        if DETREND and ss_amp.shape[1] > 4:
            x = np.arange(ss_amp.shape[1])
            detr = np.zeros_like(ss_amp)
            ramp_strength = np.zeros(ss_amp.shape[0])
            for i in range(ss_amp.shape[0]):
                p = np.polyfit(x, ss_amp[i], 1)
                trend = np.polyval(p, x)
                detr[i] = ss_amp[i] - trend
                if ss_amp[i].mean() > 0:
                    # ramp_strength = |slope * span / mean|. >0.5 = ramp-dominated.
                    ramp_strength[i] = abs(p[0] * len(x) / ss_amp[i].mean())
            cvs_raw = np.array([cv(ss_amp[i]) for i in range(ss_amp.shape[0])])
            # Detrended CV = std(residual) / mean(raw); a "real cycle" stays
            # high here, while a pure ramp drops to near-zero.
            cvs = np.array([detr[i].std() / ss_amp[i].mean()
                            if ss_amp[i].mean() > 0 else 0.0
                            for i in range(ss_amp.shape[0])])
        else:
            cvs_raw = np.array([cv(ss_amp[i]) for i in range(ss_amp.shape[0])])
            cvs = cvs_raw
            ramp_strength = np.zeros(ss_amp.shape[0])
        n_static = int((cvs < STATIC_CV_THRESHOLD).sum())
        n_cycling = int((cvs >= STATIC_CV_THRESHOLD).sum())
        n_ramp_dominated = int((ramp_strength > 0.5).sum())

        # De-duplicate STFT-bin collisions for cycle-chain detection: when two
        # peaks share a bin they correlate trivially. Pick the highest-power
        # peak per bin.
        bins_seen = {}
        keep_mask = np.zeros(len(peak_freqs), dtype=bool)
        peak_powers_local = peak_powers
        for i in range(len(peak_freqs)):
            b = int(bin_assignment[i])
            if b not in bins_seen or peak_powers_local[i] > peak_powers_local[bins_seen[b]]:
                bins_seen[b] = i
        for i in bins_seen.values():
            keep_mask[i] = True
        deduped_peak_indices = np.where(keep_mask)[0]
        deduped_bins = bin_assignment[deduped_peak_indices]

        # Detrended amplitude for the cycle-chain analysis. Without detrending,
        # the linear ramp dominates correlations (every peak is growing, so
        # everything correlates at lag 0) — that's the drive transient, not a
        # cycle. A genuine attractor cycle survives detrending: the residual
        # oscillates with a period.
        deduped_amp_full = peak_amp[deduped_peak_indices]
        ss_dedup = deduped_amp_full[:, DROP_INITIAL_WINDOWS:] if deduped_amp_full.shape[1] > DROP_INITIAL_WINDOWS + 5 else deduped_amp_full
        if DETREND and ss_dedup.shape[1] > 4:
            x = np.arange(ss_dedup.shape[1])
            ss_dedup_detr = np.zeros_like(ss_dedup)
            for i in range(ss_dedup.shape[0]):
                p = np.polyfit(x, ss_dedup[i], 1)
                ss_dedup_detr[i] = ss_dedup[i] - np.polyval(p, x)
            cycle_input = ss_dedup_detr
        else:
            cycle_input = ss_dedup

        deduped_cvs = np.array([cv(ss_dedup[i]) for i in range(ss_dedup.shape[0])])  # raw CV (with ramp)
        deduped_resid_cvs = np.array(
            [cycle_input[i].std() / ss_dedup[i].mean() if ss_dedup[i].mean() > 0 else 0.0
             for i in range(cycle_input.shape[0])])
        # Cycling = significant residual oscillation after detrend
        deduped_cycling = np.where(deduped_resid_cvs >= STATIC_CV_THRESHOLD)[0]
        n_deduped_cycling = int(len(deduped_cycling))

        if n_deduped_cycling >= MIN_CHAIN_LEN:
            chain = detect_cycle_chain(
                cycle_input[deduped_cycling],
                period_min_windows=period_min_windows,
                period_max_windows=period_max_windows,
                bin_assignment=deduped_bins[deduped_cycling],
                min_lag=1,
                drop_initial_windows=0,  # already dropped + detrended
            )

            # NULL CONTROL: re-run detection on time-shuffled residuals.
            # If the same chain detector finds a comparably-strong chain in
            # white noise of the same shape, the "real" chain is artifact.
            null_chains_found = 0
            null_max_chain_len = 0
            n_null_trials = 50
            rng = np.random.default_rng(7)
            for _ in range(n_null_trials):
                shuf = np.array([rng.permutation(cycle_input[deduped_cycling][i])
                                 for i in range(n_deduped_cycling)])
                null = detect_cycle_chain(
                    shuf,
                    period_min_windows=period_min_windows,
                    period_max_windows=period_max_windows,
                    bin_assignment=deduped_bins[deduped_cycling],
                    min_lag=1,
                    drop_initial_windows=0,
                )
                if null.get("chain_found"):
                    null_chains_found += 1
                    null_max_chain_len = max(null_max_chain_len, null.get("n_peaks_in_chain", 0))
            chain["null_control"] = {
                "n_trials": n_null_trials,
                "n_null_chains_found": null_chains_found,
                "null_chain_rate": null_chains_found / n_null_trials,
                "null_max_chain_len": int(null_max_chain_len),
            }
        else:
            chain = {"chain_found": False,
                     "reason": (f"only {n_deduped_cycling} deduped peaks with residual "
                                f"CV >= {STATIC_CV_THRESHOLD} after detrend (<{MIN_CHAIN_LEN})")}

        # Spectrogram figure
        fig_path = os.path.join(out_dir, f"spectrogram_{view_name}.png")
        plt.figure(figsize=(11, 6))
        Sxx_db = 10 * np.log10(full_spectrogram ** 2 + 1e-30)
        # Limit y-axis to where peaks live for readability
        ymax = peak_freqs.max() * 2.0
        ymin = max(peak_freqs.min() * 0.5, freqs[1])
        plt.pcolormesh(t_stft, f_stft / 1e9, Sxx_db, shading="auto", cmap="viridis")
        plt.colorbar(label="Power (dB)")
        plt.scatter([t_stft[0]] * len(peak_freqs), peak_freqs / 1e9, marker=">", color="red", s=8, label="top peaks")
        plt.ylim(ymin / 1e9, ymax / 1e9)
        plt.xlabel("time (s)")
        plt.ylabel("freq (GHz)")
        plt.title(f"Spectrogram — {view_name} — {os.path.basename(out_dir)}")
        plt.tight_layout()
        plt.savefig(fig_path, dpi=110)
        plt.close()

        # Peak-amplitude trace figure (each row = one peak's amplitude over time)
        amp_path = os.path.join(out_dir, f"peak_amp_traces_{view_name}.png")
        n_show = min(25, peak_amp.shape[0])
        fig, axes = plt.subplots(n_show, 1, figsize=(10, 0.55 * n_show), sharex=True)
        if n_show == 1:
            axes = [axes]
        for i in range(n_show):
            axes[i].plot(t_stft, peak_amp[i], lw=1)
            axes[i].set_ylabel(f"{peak_freqs[i]/1e9:.2f}\n cv={cvs[i]:.2f}", fontsize=6, rotation=0, labelpad=24)
            axes[i].set_yticks([])
            if cvs[i] >= STATIC_CV_THRESHOLD:
                axes[i].set_facecolor((1, 0.95, 0.85))  # cycling = peach
        axes[-1].set_xlabel("time (s)")
        fig.suptitle(f"Peak amp vs time — {view_name} (peach = cycling)")
        plt.tight_layout()
        plt.savefig(amp_path, dpi=110)
        plt.close()

        verdict_per_view[view_name] = {
            "n_peaks_tracked": int(peak_amp.shape[0]),
            "n_windows": int(n_windows),
            "drop_initial_windows": DROP_INITIAL_WINDOWS,
            "detrend": bool(DETREND),
            "per_peak_cv_raw_after_drop": cvs_raw.tolist(),
            "per_peak_cv_residual_after_detrend": cvs.tolist(),
            "per_peak_ramp_strength": ramp_strength.tolist(),
            "n_static_peaks": n_static,
            "n_cycling_peaks_after_detrend": n_cycling,
            "n_ramp_dominated": n_ramp_dominated,
            "n_deduped_cycling_peaks_after_detrend": n_deduped_cycling,
            "n_unique_stft_bins": int(len(set(bin_assignment.tolist()))),
            "n_bin_collisions_in_top25": int(len(peak_freqs) - len(set(bin_assignment.tolist()))),
            "deduped_peak_indices": deduped_peak_indices.tolist(),
            "deduped_cycling_peak_indices": deduped_cycling.tolist(),
            "chain": chain,
            "spectrogram_png": fig_path,
            "peak_amp_traces_png": amp_path,
        }
        print(f"\n  [view: {view_name}]")
        print(f"    n_unique_stft_bins        = {len(set(bin_assignment.tolist()))} (out of {len(peak_freqs)} top peaks)")
        print(f"    n_ramp_dominated          = {n_ramp_dominated}/{len(peak_freqs)} "
              f"(linear trend > 50% of mean)")
        print(f"    n_static (resid_cv<{STATIC_CV_THRESHOLD}) = {n_static}, "
              f"n_cycling (resid_cv>={STATIC_CV_THRESHOLD}) = {n_cycling}")
        print(f"    n_deduped_cycling_peaks   = {n_deduped_cycling}")
        print(f"    chain: {chain.get('chain_found')}, reason/detail: "
              f"{chain.get('reason') or chain}")
        if chain.get("chain_found"):
            T_steps = chain["period_windows"] * (STFT_WINDOW - STFT_OVERLAP) * sample_every
            print(f"    cycle period (steps) ≈ {T_steps}")
            print(f"    n_peaks in chain     = {chain['n_peaks_in_chain']}")

    # Final verdict: CONFIRMED iff at least one view found a chain in the
    # pre-reg period window with ≥3 peaks AFTER detrending AND the same chain
    # detector fails on a shuffled-noise null at p < 0.05 (i.e., the null
    # control finds chains in <5% of shuffles).
    NULL_RATE_PVAL_CUTOFF = 0.05
    chain_real_anywhere = []
    for v in verdict_per_view.values():
        c = v["chain"]
        if c.get("chain_found"):
            null_rate = c.get("null_control", {}).get("null_chain_rate", 1.0)
            chain_real_anywhere.append(null_rate < NULL_RATE_PVAL_CUTOFF)
    confirmed = any(chain_real_anywhere) if chain_real_anywhere else False
    any_cycling = any(v.get("n_deduped_cycling_peaks_after_detrend", 0) >= MIN_CHAIN_LEN
                      for v in verdict_per_view.values())
    all_static = all(v.get("n_deduped_cycling_peaks_after_detrend", 0) == 0
                     for v in verdict_per_view.values())
    # Distinguish "chain detected but indistinguishable from noise" from "no chain at all"
    any_chain_at_all = any(v["chain"].get("chain_found") for v in verdict_per_view.values())
    if confirmed:
        verdict = "CONFIRMED"
    elif all_static:
        verdict = "FALSIFIED"
    elif any_chain_at_all and not confirmed:
        # A chain was detected but it occurs in shuffled noise at the same rate
        # — the chain is consistent with noise, not a real cycle.
        verdict = "FALSIFIED_AT_NULL_CONTROL"
    elif any_cycling:
        verdict = "MIXED_INCONCLUSIVE"  # cycling but no clean chain
    else:
        verdict = "FALSIFIED"

    summary = {
        "config_id": meta.get("config_id"),
        "verdict": verdict,
        "thresholds": {
            "STATIC_CV_THRESHOLD": STATIC_CV_THRESHOLD,
            "PERIOD_MIN_STEPS": PERIOD_MIN_STEPS,
            "PERIOD_MAX_STEPS": PERIOD_MAX_STEPS,
            "MIN_CHAIN_LEN": MIN_CHAIN_LEN,
            "CORR_PEAK_THRESHOLD": CORR_PEAK_THRESHOLD,
            "CORR_LAG_TOL_FRAC": CORR_LAG_TOL_FRAC,
            "STFT_WINDOW": STFT_WINDOW,
            "STFT_OVERLAP": STFT_OVERLAP,
        },
        "top_peak_freqs_hz": peak_freqs.tolist(),
        "top_peak_powers": peak_powers.tolist(),
        "agg_field_top25_freqs_ghz": [float(f / 1e9) for f in peak_freqs],
        "n_top_peaks": int(len(top_idx)),
        "views": verdict_per_view,
    }
    out_path = os.path.join(out_dir, "cycle_analysis.json")
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2, default=float)
    print(f"\n  VERDICT: {verdict}")
    print(f"  Wrote: {out_path}")
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true", help="analyze every config dir")
    ap.add_argument("--config", help="config_id to analyse (default: primary)")
    args = ap.parse_args()

    targets = []
    if args.all:
        for d in sorted(os.listdir(DATA_ROOT)):
            full = os.path.join(DATA_ROOT, d)
            if os.path.isdir(full) and os.path.exists(os.path.join(full, "meta.json")):
                targets.append(full)
    elif args.config:
        targets.append(os.path.join(DATA_ROOT, args.config))
    else:
        # Default: primary p1 trace
        targets.append(os.path.join(DATA_ROOT,
            "jj_cycle__prism_11fold__near_field_c2__dA30_dB30__fA1125_fB0750"))

    summaries = {}
    for t in targets:
        if not os.path.exists(t):
            print(f"SKIP: {t} not present yet")
            continue
        s = analyze_one(t)
        if s is not None:
            summaries[os.path.basename(t)] = s

    print(f"\n{'='*70}\nSUMMARY ACROSS {len(summaries)} CONFIG(S):")
    for name, s in summaries.items():
        print(f"  {name}: {s['verdict']}")


if __name__ == "__main__":
    main()
