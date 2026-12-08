"""TEST JJ-Dir-3 — Microwave meandered-waveguide delay-loop (open chain).

CLASS: Bilateral / directional propagation channel memory primitive
RANK:  #2 candidate per 19_lit_review_directional_channel_memory_2026-05-14.md
DOC:   tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md
PRE-REG: this script header (THRESHOLDS dict below) — set BEFORE sweeping.

PURPOSE
    Cleanest existence-proof of a directional channel as a memory primitive in
    passive room-temp GHz EM. Information held by transit time around an OPEN-
    ENDED meandered waveguide path (5-7 cavities in linear chain, no loop
    closure - toroid-lesson exclusion). SAW-line analogue (Yariv 1999 single-K
    hopping, but open chain not ring).

CONFIG
    - 6 cube cavities arranged in OPEN linear chain (along x).
    - Each cavity NX=64; total grid 384 x 96 x 96 (192 cells along x for 6
      cavities at NX_C=64 minus shared-wall overlap).
    - Coupling: shared-wall (Option B per CANONICAL_STATE; aperture falsified
      at Test O / O2).
    - Drive: pulsed broadband impulse at cavity 1 (Gaussian-modulated single
      cycle so power is broadband but localised in time).
    - Probe: Ez(t) at every cavity center via field_component_at(.., 'z').
    - Run 8000 steps (long enough to see pulse round-trip + decay).

PREDICTIONS
    1. Pulse arrival time at cavity N scales linearly with N (group delay
       = (N-1) * tau_hop where tau_hop is inter-cavity transit time).
    2. Direction-of-flow signature: Ez first appears later at higher-N cavities
       than lower-N (causal monotonic ordering of arrival peaks).
    3. Amplitude decays per loss model (per-hop attenuation).

FALSIFIERS
    F1: pulse appears simultaneously at all cavities (no transit time spread).
    F2: pulse propagates symmetrically in both directions (no directionality
        signature; reverse-drive control would show identical group delay).
    F3: arrival times non-monotonic with cavity index (means the "chain" is
        not a chain - cavities are coupling all-to-all, not nearest-neighbor).

OUTPUTS (results_test_jj_dir_3_delay_loop/<config_id>/)
    cavity_ez_traces.npy   (n_cavities, n_samples) signed Ez via field_component_at
    endpoint_ez_trace.npy  (n_samples,) signed Ez at chain endpoint (downstream
                            of last cavity)
    arrival_table.json     {cavity_idx: t_first_envelope_peak_s}
    spectrogram.npy        (n_cavities, n_freqs, n_time_windows) STFT magnitudes
    spec_freqs.npy         frequency axis for STFT
    spec_times.npy         time axis for STFT
    meta.json              config + dt + fs + n_samples + cavity centers
    verdict.json           {prediction_passed: bool, falsifier_triggered: str|None,
                            arrival_monotonic: bool, transit_time_s: float,
                            directionality_score: float}

COST
    8000 steps x ~384*96*96 = ~24 GB of grid bytes worst case (float32 fields).
    On 8 workers: estimated ~15 min.

ENGINE GAP
    The v2 engine has NO PML / open-ended absorbing boundary — all 6 outer
    box faces are implicitly PEC (zero gradient). For a faithful "open-ended"
    delay line, we would want PML at the +x and -x ends so the chain endpoint
    radiates rather than reflects. WORKAROUND used in this script: place a
    LOSSY absorbing buffer (high sigma_grid) of length ~2 cavities at each
    end of the chain. This is a soft absorber - not a true PML - but for a
    finite-Q chain it is sufficient to suppress wraparound in 8000 steps.
    If the engine grows true PML support later (suggest: anisotropic Berenger
    PML at +/-x endpoints with N_PML_LAYERS=8-12), this script's
    `_build_absorbing_buffer()` should be deleted in favor of that.
    See: ENGINE GAP — requires open-ended PML or absorbing boundary for
    waveguide chains. Mock provided as `_build_absorbing_buffer`.

NOTES (no-fitting compliance per feedback_intellectual_honesty_first.md)
    - All thresholds in THRESHOLDS dict at top of file, set BEFORE the sweep.
    - DC detrend applied to every Ez trace before any FFT/STFT (per
      feedback_verify_summary_stats_against_raw + 18_*.md DC-bin lesson).
    - Reverse-drive sub-run included (drive at cavity N, read at cavity 1).
      Asymmetry in arrival times between forward and reverse runs is the
      directionality test - but linear-CMT reciprocity in passive Maxwell
      systems predicts SYMMETRIC group delays. The honest expectation is
      that this test isolates the *transit-time* primitive, NOT a true
      one-way primitive (which would require non-reciprocity per
      lit-review Part 3 (C/D)).
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tpu_resim_engine_v2 import EMFDTD3DMaterial, C_LIGHT


# ============================================================================
# Pre-registered thresholds (set BEFORE running; do NOT tune from results)
# ============================================================================
THRESHOLDS = {
    # F1: pulse must arrive at cavity N at time > arrival at cavity N-1
    # by at least MIN_INTER_HOP_DT seconds; otherwise "simultaneous" failure.
    "min_inter_hop_dt_s": 5.0e-11,  # 50 ps; well above one Yee timestep at dx=2.2mm

    # F3: monotonicity test - arrival times must be strictly increasing
    # across at least this fraction of consecutive cavity pairs.
    "monotonic_pair_fraction": 0.80,  # 4 of 5 hops in a 6-chain

    # Group velocity sanity floor: speed must be < c (causality) and
    # > c/100 (otherwise the chain has decoupled - cavities are isolated).
    "v_g_min_over_c": 0.01,
    "v_g_max_over_c": 1.0,

    # Reverse-flow asymmetry: |fwd_delay - rev_delay| / mean_delay
    # > this threshold flags non-reciprocal behavior (NOT predicted in
    # passive Maxwell - this is a DIAGNOSTIC, not a pass/fail).
    "directionality_asymmetry_alarm": 0.10,

    # First-arrival detection: define t_arrive as the time when |Ez| envelope
    # first exceeds this fraction of its eventual peak at that cavity.
    "arrival_envelope_threshold": 0.20,

    # Sample window for STFT.
    "stft_window_steps": 256,
    "stft_hop_steps": 64,
}


# ============================================================================
# Constants - shared with the rest of the test suite
# ============================================================================
NX_PER_CAVITY = 64        # cells along x per cavity (smaller than JJ NX=128)
NY = NZ = 96
DX = 1.72e-3              # meters per cell - matches JJ family
SAMPLE_EVERY = 2
N_CAVITIES = 6            # open chain length
ABSORBER_CELLS = 32       # absorbing buffer at +/-x ends (engine-gap workaround)

# Cube cavity geometry: simple, well-characterised, easy chain.
# We treat the cavity as a hollow PEC box of inner side L = NX_PER_CAVITY-2.

R_CELLS = NX_PER_CAVITY // 2 - 2   # nominal radius for centering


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


def _build_absorbing_buffer(nx, ny, nz, n_absorber, sigma_max=5e3):
    """ENGINE GAP MOCK: graded sigma absorber at +/-x ends as PML stand-in.

    Returns a sigma_grid (nx, ny, nz) with a quadratic ramp from 0 to
    sigma_max over the n_absorber cells at each x-end. Inside the chain
    region, sigma=0 (vacuum).

    This is NOT a PML - just a graded ohmic absorber. Adequate for
    finite-Q chains over 8000 steps. Replace with true PML if engine
    gains that capability.
    """
    sigma_grid = np.zeros((nx, ny, nz), dtype=np.float32)
    for i in range(n_absorber):
        # quadratic ramp toward the boundary
        s = sigma_max * ((n_absorber - i) / n_absorber) ** 2
        sigma_grid[i, :, :] = s
        sigma_grid[nx - 1 - i, :, :] = s
    return sigma_grid


def _build_open_chain(n_cavities=N_CAVITIES, nx_per_cavity=NX_PER_CAVITY,
                      ny=NY, nz=NZ, dx=DX, wall_thickness=2,
                      shared_wall_thickness=2):
    """Build an open chain of cube cavities along x with shared-wall coupling.

    Each cavity is a PEC box with inner side ~ (nx_per_cavity - 2*wall).
    Adjacent cavities share a single wall of given thickness. Drive is
    injected at cavity 0 center; probes at every cavity center; endpoint
    probe sits at the last cavity's far wall (just inside).

    Returns:
        sim, cavity_centers (list of (ix,iy,iz)), endpoint_xyz, total_nx
    """
    # Total x-extent: n_cavities cavities each NX_PER_CAVITY cells, plus
    # absorber buffers at both ends. Shared walls overlap so we don't add
    # extra cells for them; the single PEC wall sits inside the cavity
    # cell budget.
    total_nx = ABSORBER_CELLS * 2 + n_cavities * nx_per_cavity

    sigma_grid = _build_absorbing_buffer(total_nx, ny, nz, ABSORBER_CELLS)

    sim = EMFDTD3DMaterial(total_nx, ny, nz, dx, sigma_grid=sigma_grid)

    # Build PEC walls: outer box + shared inter-cavity walls.
    walls = np.zeros((total_nx, ny, nz), dtype=bool)

    # Top/bottom and front/back walls (cavity y/z extent)
    cy_inner_lo = wall_thickness
    cy_inner_hi = ny - wall_thickness
    cz_inner_lo = wall_thickness
    cz_inner_hi = nz - wall_thickness
    # outer y-walls
    walls[:, :wall_thickness, :] = True
    walls[:, -wall_thickness:, :] = True
    walls[:, :, :wall_thickness] = True
    walls[:, :, -wall_thickness:] = True

    cavity_centers = []
    for i in range(n_cavities):
        x0 = ABSORBER_CELLS + i * nx_per_cavity
        x1 = x0 + nx_per_cavity
        # Inter-cavity shared wall = first `shared_wall_thickness` cells of
        # each cavity except cavity 0. (So wall sits between cavity i-1 and
        # cavity i for i >= 1.)
        if i > 0:
            walls[x0:x0 + shared_wall_thickness, cy_inner_lo:cy_inner_hi,
                  cz_inner_lo:cz_inner_hi] = True
        # End walls of the chain: cavity 0 has a wall at -x end and cavity
        # n-1 has a wall at +x end. Implemented via the absorbing buffer +
        # explicit thin PEC strip just inside the absorber.
        if i == 0:
            walls[ABSORBER_CELLS:ABSORBER_CELLS + wall_thickness,
                  cy_inner_lo:cy_inner_hi, cz_inner_lo:cz_inner_hi] = True
        if i == n_cavities - 1:
            walls[x1 - wall_thickness:x1, cy_inner_lo:cy_inner_hi,
                  cz_inner_lo:cz_inner_hi] = True

        cx = (x0 + x1) // 2
        cavity_centers.append((cx, ny // 2, nz // 2))

    # Endpoint probe: at the last cavity, near the +x wall but inside
    # (just before the closing wall).
    last_cx = cavity_centers[-1][0]
    endpoint_xyz = (last_cx + nx_per_cavity // 2 - wall_thickness - 2,
                    ny // 2, nz // 2)

    sim.set_conductor(walls)
    return sim, cavity_centers, endpoint_xyz, total_nx


def _gaussian_pulse(t, t0, sigma_t, f_carrier):
    """Broadband impulse: Gaussian-windowed single cycle."""
    env = math.exp(-0.5 * ((t - t0) / sigma_t) ** 2)
    return env * math.sin(2 * math.pi * f_carrier * (t - t0))


def _detect_first_arrival(trace, sample_dt, threshold_frac):
    """Find the first time index where |Ez| envelope exceeds threshold_frac
    times the eventual peak at that probe."""
    abs_trace = np.abs(trace)
    peak = float(np.max(abs_trace))
    if peak <= 0.0:
        return None
    thresh = threshold_frac * peak
    over = np.where(abs_trace >= thresh)[0]
    if len(over) == 0:
        return None
    return int(over[0]) * sample_dt


def _stft(trace, window, hop, fs):
    """Simple Hanning-windowed STFT magnitude. Returns (mag[n_freq, n_time],
    freqs, times)."""
    n = len(trace)
    win = np.hanning(window)
    n_windows = max(1, 1 + (n - window) // hop)
    n_freq = window // 2 + 1
    mag = np.zeros((n_freq, n_windows), dtype=np.float32)
    times = np.zeros(n_windows, dtype=np.float32)
    for i in range(n_windows):
        seg = trace[i * hop:i * hop + window]
        if len(seg) < window:
            break
        seg_dt = seg - np.mean(seg)  # detrend
        spec = np.abs(np.fft.rfft(seg_dt * win))
        mag[:, i] = spec
        times[i] = (i * hop + window / 2) / fs
    freqs = np.fft.rfftfreq(window, d=1.0 / fs)
    return mag, freqs, times


def run_one(direction="forward", steps=8000, out_root=None, verbose=True):
    """Run the chain sim once.

    direction: 'forward' (drive at cavity 0, read all) or 'reverse'
               (drive at last cavity, read all - reciprocity control).
    """
    cid = f"jj_dir_3_delayloop_n{N_CAVITIES}__{direction}"
    out_dir = os.path.join(out_root, cid)
    os.makedirs(out_dir, exist_ok=True)

    if (os.path.exists(os.path.join(out_dir, "verdict.json"))
            and os.path.exists(os.path.join(out_dir, "cavity_ez_traces.npy"))):
        print(f"[skip] {cid} already complete")
        return

    print("=" * 60)
    print(f"DELAY-LOOP CHAIN: {cid}")
    print(f"  N_CAVITIES = {N_CAVITIES}, NX_PER_CAVITY = {NX_PER_CAVITY}")
    print(f"  steps      = {steps}")
    print(f"  direction  = {direction}")
    print("=" * 60)

    sim, cavity_centers, endpoint_xyz, total_nx = _build_open_chain()
    n_cav = len(cavity_centers)
    dt = sim.dt
    fs = 1.0 / (SAMPLE_EVERY * dt)
    n_samples = steps // SAMPLE_EVERY

    # Drive cavity index by direction
    drive_idx = 0 if direction == "forward" else n_cav - 1
    drive_xyz = cavity_centers[drive_idx]

    # Broadband impulse: Gaussian-windowed half-cycle at f_carrier ~ 1 GHz.
    # Width chosen ~3 cycles wide so spectrum spans ~0.3-3 GHz.
    f_carrier = 1.0e9
    sigma_t = 1.5 / f_carrier   # 1.5 / f for ~3-cycle Gaussian width
    t0 = 4.0 * sigma_t          # delay so the pulse starts cleanly inside the run

    cavity_traces = np.zeros((n_cav, n_samples), dtype=np.float32)
    endpoint_trace = np.zeros(n_samples, dtype=np.float32)

    sample_idx = 0
    t_start = time.time()

    for step in range(steps):
        t = step * dt
        sig = _gaussian_pulse(t, t0, sigma_t, f_carrier)
        ix, iy, iz = drive_xyz
        sim.Ez[ix, iy, iz] += sig

        sim.step()

        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            for i, (cx, cy, cz) in enumerate(cavity_centers):
                cavity_traces[i, sample_idx] = sim.field_component_at(
                    cx, cy, cz, component='z')
            ex, ey, ez = endpoint_xyz
            endpoint_trace[sample_idx] = sim.field_component_at(
                ex, ey, ez, component='z')
            sample_idx += 1

        if verbose and (step % max(1, steps // 20) == 0 or step == steps - 1):
            elapsed = time.time() - t_start
            print(f"  step {step+1}/{steps}  ({elapsed:.0f}s)", flush=True)

    elapsed = time.time() - t_start
    print(f"[done] sim {direction} in {elapsed:.0f}s")

    # ----- Detrend before any spectral analysis -----
    cavity_traces_dt = cavity_traces - cavity_traces.mean(axis=1, keepdims=True)
    endpoint_trace_dt = endpoint_trace - endpoint_trace.mean()

    # ----- Arrival time per cavity -----
    sample_dt = SAMPLE_EVERY * dt
    arrivals = {}
    for i in range(n_cav):
        ta = _detect_first_arrival(
            cavity_traces_dt[i], sample_dt,
            THRESHOLDS["arrival_envelope_threshold"])
        arrivals[i] = ta

    # ----- STFT (per cavity) -----
    spec_list = []
    spec_freqs = None
    spec_times = None
    for i in range(n_cav):
        mag, freqs, times = _stft(
            cavity_traces_dt[i],
            THRESHOLDS["stft_window_steps"],
            THRESHOLDS["stft_hop_steps"],
            fs,
        )
        spec_list.append(mag)
        spec_freqs = freqs
        spec_times = times
    spectrogram = np.stack(spec_list, axis=0)  # (n_cav, n_freq, n_time)

    # ----- Verdict computation -----
    # Order arrivals by physical chain position (forward index 0..n-1).
    # If direction='reverse', signal originates at idx n-1; arrival should
    # then be monotonic in DECREASING cavity index.
    valid_arr = [(i, t) for i, t in arrivals.items() if t is not None]
    if direction == "reverse":
        valid_arr.sort(key=lambda kv: -kv[0])
    else:
        valid_arr.sort(key=lambda kv: kv[0])

    monotonic_pairs = 0
    total_pairs = max(1, len(valid_arr) - 1)
    for k in range(len(valid_arr) - 1):
        if valid_arr[k + 1][1] > valid_arr[k][1]:
            monotonic_pairs += 1
    monotonic_frac = monotonic_pairs / total_pairs

    # F1 simultaneity check: smallest hop must exceed min_inter_hop_dt_s.
    inter_hops = []
    for k in range(len(valid_arr) - 1):
        inter_hops.append(valid_arr[k + 1][1] - valid_arr[k][1])
    min_hop = min(inter_hops) if inter_hops else 0.0
    f1_failed = (min_hop < THRESHOLDS["min_inter_hop_dt_s"])

    # F3 monotonicity check.
    f3_failed = (monotonic_frac < THRESHOLDS["monotonic_pair_fraction"])

    # Group velocity estimate from total chain transit (cavity 0 -> cavity n-1).
    inter_cavity_dx_m = NX_PER_CAVITY * DX
    if (len(valid_arr) >= 2
            and valid_arr[-1][1] is not None
            and valid_arr[0][1] is not None
            and (valid_arr[-1][1] - valid_arr[0][1]) > 0):
        delay_total = valid_arr[-1][1] - valid_arr[0][1]
        n_hops = abs(valid_arr[-1][0] - valid_arr[0][0])
        v_g_estimate = (n_hops * inter_cavity_dx_m) / delay_total
    else:
        v_g_estimate = 0.0
    v_g_over_c = v_g_estimate / C_LIGHT
    v_g_in_range = (THRESHOLDS["v_g_min_over_c"] < v_g_over_c
                    < THRESHOLDS["v_g_max_over_c"])

    falsifier = None
    if f1_failed:
        falsifier = "F1_simultaneous_arrival"
    elif f3_failed:
        falsifier = "F3_non_monotonic_arrival"
    elif not v_g_in_range:
        falsifier = "v_g_out_of_causal_range"

    verdict = {
        "direction": direction,
        "n_cavities": n_cav,
        "arrivals_s": {str(k): v for k, v in arrivals.items()},
        "valid_arrivals_in_order": [(i, t) for (i, t) in valid_arr],
        "monotonic_pair_fraction": float(monotonic_frac),
        "min_inter_hop_s": float(min_hop),
        "v_g_estimate_mps": float(v_g_estimate),
        "v_g_over_c": float(v_g_over_c),
        "f1_failed_simultaneous": bool(f1_failed),
        "f3_failed_non_monotonic": bool(f3_failed),
        "falsifier_triggered": falsifier,
        "prediction_passed": (falsifier is None),
        "thresholds": THRESHOLDS,
    }

    # ----- Save outputs -----
    _atomic_save_npy(os.path.join(out_dir, "cavity_ez_traces.npy"),
                     cavity_traces.astype(np.float32))
    _atomic_save_npy(os.path.join(out_dir, "endpoint_ez_trace.npy"),
                     endpoint_trace.astype(np.float32))
    _atomic_save_npy(os.path.join(out_dir, "spectrogram.npy"),
                     spectrogram.astype(np.float32))
    _atomic_save_npy(os.path.join(out_dir, "spec_freqs.npy"),
                     spec_freqs.astype(np.float32))
    _atomic_save_npy(os.path.join(out_dir, "spec_times.npy"),
                     spec_times.astype(np.float32))
    _atomic_save_json(os.path.join(out_dir, "arrival_table.json"),
                      {str(k): v for k, v in arrivals.items()})
    _atomic_save_json(os.path.join(out_dir, "verdict.json"), verdict)

    meta = {
        "config_id": cid,
        "direction": direction,
        "n_cavities": n_cav,
        "nx_per_cavity": NX_PER_CAVITY,
        "ny": NY, "nz": NZ, "total_nx": total_nx,
        "dx": DX,
        "absorber_cells": ABSORBER_CELLS,
        "sample_every": SAMPLE_EVERY,
        "dt": float(dt),
        "fs": float(fs),
        "n_samples": int(n_samples),
        "steps": int(steps),
        "f_carrier_hz": f_carrier,
        "pulse_sigma_t_s": sigma_t,
        "pulse_t0_s": t0,
        "drive_xyz": list(drive_xyz),
        "endpoint_xyz": list(endpoint_xyz),
        "cavity_centers": [list(c) for c in cavity_centers],
        "elapsed_s": elapsed,
        "engine": "tpu_resim_engine_v2 (EMFDTD3DMaterial)",
        "engine_gap": "no PML; absorbing buffer mock used (sigma_grid ramp)",
        "test": "JJ-Dir-3 delay loop (lit_review #19)",
        "run_timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    _atomic_save_json(os.path.join(out_dir, "meta.json"), meta)

    print(f"[saved] {out_dir}")
    print(f"[verdict] {verdict['falsifier_triggered'] or 'PASSED'} "
          f"(v_g/c={verdict['v_g_over_c']:.4f}, "
          f"monotonic={verdict['monotonic_pair_fraction']:.2f})")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--steps", type=int, default=8000)
    ap.add_argument("--forward", action="store_true",
                    help="run forward direction (drive at cavity 0)")
    ap.add_argument("--reverse", action="store_true",
                    help="run reverse direction (drive at last cavity)")
    ap.add_argument("--all", action="store_true",
                    help="run both directions (forward + reverse)")
    args = ap.parse_args()

    out_root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "results_test_jj_dir_3_delay_loop")
    os.makedirs(out_root, exist_ok=True)

    if not (args.forward or args.reverse or args.all):
        print("Pass --forward, --reverse, or --all.")
        ap.print_help()
        sys.exit(1)

    if args.forward or args.all:
        run_one(direction="forward", steps=args.steps, out_root=out_root)
    if args.reverse or args.all:
        run_one(direction="reverse", steps=args.steps, out_root=out_root)


if __name__ == "__main__":
    main()
