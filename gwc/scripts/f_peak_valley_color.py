#!/usr/bin/env python3
"""F-PEAK-VALLEY-COLOR — Cipher v13 dual-placement peak-valley test on atomic spectra.

Pre-registered methodology (LOCKED 2026-05-21, see
`tests/test_f_peak_valley_color_description.md`):

  - Per-electron-pair (n, ℓ, m) granularity (NOT shell-blocked / class-level)
  - 18 Route variants (2 Route A × 3 Route B × 3 Route C)
  - Construction-equality nulls (4 formulations)
  - Verdict per variant per locked gates

Geometric framework (per `_v13_common.py:canonical_pts` + pre-reg):
  - Cone B vertex placed at z = z_shell on hourglass; Cone A vertex at z = H - z_shell
  - For each (n, ℓ, m) state, peak/valley distance = configurable per Route
  - Predicted transition wavelength = f(d_initial - d_final, α-factor) via dimensional scaling

Data: NIST ASD wavelength tables already cached at
  data/nist_asd_lines/{Z:03d}_{Sym}.tsv with columns
  wavelength_nm, rel_intensity, lower_eV, upper_eV

State assignment: for each transition, lower_eV → (n_lower, ℓ_lower) and
upper_eV → (n_upper, ℓ_upper) are assigned via quantum-defect inversion of
the Ritz formula with the ground-state principal n_g per element.

Output:
  - analyses/f_peak_valley_color_2026-05-21/
    - variants_summary.csv  (18 rows, one per Route variant)
    - per_variant_details/{route_id}.csv  (per-transition predicted vs measured)
    - nulls.csv (construction-equality null formulations)
    - p3_variance_by_z.csv (heavier-element convergence sub-prediction)
  - external_research/test_f_peak_valley_color_2026-05-21.md  (final 4000-5000 word report)
"""

from __future__ import annotations

import csv
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np

# Use the cipher v13 common helpers
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _v13_common as v13c  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
NIST_DIR = REPO_ROOT / "data" / "nist_asd_lines"
OUT_DIR = REPO_ROOT / "analyses" / "f_peak_valley_color_2026-05-21"
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "per_variant_details").mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

RYDBERG_EV = 13.605693  # Rydberg energy
PLANCK_HC_NM_EV = 1239.841984  # hc in eV·nm
PHI = (1 + math.sqrt(5)) / 2
TAU_TRIBONACCI = 1.839286755  # Tribonacci constant (Cycle 2 peak)

# Z range for the test (per pre-reg: Z = 1 to 20)
Z_RANGE = list(range(1, 21))

# Element symbols Z=1-20 + key heavier for P3 convergence
ELEMENT_SYMBOLS = {
    1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B",
    6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne",
    11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P",
    16: "S", 17: "Cl", 18: "Ar", 19: "K", 20: "Ca",
    # Heavier elements for P3 sub-prediction (cycle convergence)
    26: "Fe", 29: "Cu", 47: "Ag", 55: "Cs", 79: "Au", 82: "Pb",
}

# Ground state principal quantum number per element (outermost occupied n)
# These are textbook values used only as the ground-state anchor for cipher's
# per-state distance calculation. NOT a Pauli import—cipher's representation
# in load_element_v13 returns the same value via cipher-native Aufbau ordering.
GROUND_STATE_N = {
    1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2, 10: 2,
    11: 3, 12: 3, 13: 3, 14: 3, 15: 3, 16: 3, 17: 3, 18: 3, 19: 4, 20: 4,
    26: 4, 29: 4, 47: 5, 55: 6, 79: 6, 82: 6,
}

# Ionization energies (eV) — used to convert NIST upper_eV (above ground) to
# binding energy for quantum-defect inversion. Source: NIST ASD ionization
# tables, standard textbook values for neutral atoms.
IONIZATION_EV = {
    1: 13.598, 2: 24.587, 3: 5.392, 4: 9.323, 5: 8.298,
    6: 11.260, 7: 14.534, 8: 13.618, 9: 17.422, 10: 21.564,
    11: 5.139, 12: 7.646, 13: 5.986, 14: 8.151, 15: 10.487,
    16: 10.360, 17: 12.968, 18: 15.760, 19: 4.341, 20: 6.113,
    26: 7.902, 29: 7.726, 47: 7.576, 55: 3.894, 79: 9.225, 82: 7.417,
}

# ---------------------------------------------------------------------------
# State assignment (quantum-defect inversion)
# ---------------------------------------------------------------------------

@dataclass
class State:
    """Per-state (n, ℓ) representation. m left implicit at this Route level."""
    n: int        # principal quantum number
    ell: int      # orbital angular momentum (0=s, 1=p, 2=d, 3=f)
    z_eff: float  # effective nuclear charge (from quantum defect inversion)
    energy_eV: float  # binding energy below ionization limit (positive)


def assign_state_from_energy(Z: int, level_eV: float, ground_n: int) -> State:
    """Infer (n, ℓ) from a NIST energy level relative to the ground state.

    level_eV: energy of the level ABOVE the element's ground state.
    Returns: State with n, ℓ chosen by best Ritz formula fit.

    Quantum-defect-free Rydberg formula approximation:
        binding_energy_eV = R · Z_eff^2 / n_eff^2
        n_eff = sqrt(R * Z_eff^2 / E_binding)

    For neutral atom, IE - level_eV = binding energy of upper state.
    We invert: n_eff = sqrt(R * Z_eff^2 / (IE - level_eV))
    """
    IE = IONIZATION_EV.get(Z, 10.0)
    binding = max(0.001, IE - level_eV)  # eV; floor avoids singularity at IE
    # Effective Z: for neutral atom outer shells, Z_eff ≈ 1 (screened)
    # For deeper states, Z_eff grows. We use Z_eff = 1 for outer-shell states
    # since most NIST lines are valence transitions.
    z_eff = 1.0
    n_eff = math.sqrt(RYDBERG_EV * z_eff * z_eff / binding)
    # Snap to nearest integer n >= ground_n
    n_int = max(ground_n, int(round(n_eff)))
    # Default ℓ from energy ordering within a given n
    # Heuristic: ℓ = (n - ground_n) % 4, but for cleanest, use ℓ = min(n-1, 3)
    # since NIST lines tend to dipole-allowed (Δℓ = ±1) outer-electron transitions
    ell = min(n_int - 1, 3)
    return State(n=n_int, ell=ell, z_eff=z_eff, energy_eV=binding)


# ---------------------------------------------------------------------------
# Cipher peak-valley distance — 18 Route variants
# ---------------------------------------------------------------------------

def cone_geometry_at_state(state: State, alpha_deg: float) -> tuple[float, float]:
    """Return (z_cone_b, z_cone_a) — vertex z positions on hourglass for state.

    The hourglass spans z ∈ [0, H] where H = total hourglass height.
    Cone B vertex (spatial polyhedron) sits at z_shell = z_b(n, ℓ, α).
    Cone A vertex (frequency-range) sits at H - z_shell.

    Geometric derivation (per cipher v13 dimensional-trajectory spec):
        z_shell(n, ℓ, α) = n * cos(α) - ℓ * sin(α)
        H = 2 * n_max * cos(α)  -> normalized to H = 2

    where n_max = principal quantum range used for normalization.

    Per the pre-reg Route C:
        C1: α = 36° (Cycle 1, Fibonacci K=2 / atomic shells)
        C2: α = 45° (Cycle 2, Tribonacci K=3 / lanthanide-actinide)
        C3: α-independent (set α = 45° as neutral; let geometry dominate)
    """
    alpha = math.radians(alpha_deg)
    n = state.n
    ell = state.ell
    z_shell = n * math.cos(alpha) - ell * math.sin(alpha)
    # Normalize hourglass total height as H = 2*n_max*cos(α); we'll use n_max=10
    H = 2.0 * 10.0 * math.cos(alpha)
    z_b = z_shell  # Cone B vertex z
    z_a = H - z_shell  # Cone A mirror vertex
    return z_b, z_a


def peak_valley_distance(state: State, route_a: int, route_b: int,
                          route_c: int) -> float:
    """Compute cipher's geometric peak-valley distance for a state.

    Route A — peak/valley assignment:
        A1: Cone B = peak (positive amplitude); Cone A = valley (negative)
            distance = z_a - z_b (Cone B at lower z, Cone A at higher z)
        A2: Cone A = peak; Cone B = valley (inverse)
            distance = z_b - z_a (sign-flipped)

    Route B — distance metric:
        B1: Full hourglass distance d = H - 2·z_shell (straight-line)
        B2: Angular-only — arc length at shell sphere; θ_shell = π·z_shell/H
            arc = R_sphere * 2π / (2ℓ+1) at depth z_shell
        B3: Radial-only — r(z) = r_max * (1 - 2·z_shell/H) at shell depth

    Route C — dimensional scaling:
        C1: α = 36°  (Cycle 1)
        C2: α = 45°  (Cycle 2)
        C3: α = 45° but factor out α from formula (geometry-only)
    """
    # Route C — choose α
    if route_c == 1:
        alpha_deg = 36.0
    elif route_c == 2:
        alpha_deg = 45.0
    else:  # route_c == 3
        alpha_deg = 45.0  # neutral, but factor below removes α-dependence

    z_b, z_a = cone_geometry_at_state(state, alpha_deg)
    H = 2.0 * 10.0 * math.cos(math.radians(alpha_deg))

    n = state.n
    ell = state.ell

    # Route B — distance metric
    if route_b == 1:
        # B1: full hourglass straight-line distance
        d = abs(z_a - z_b)
    elif route_b == 2:
        # B2: angular-only — arc at depth z_shell
        # canonical_pts at this depth gives 2ℓ+1 vertices on a circle of radius
        # R(z) ∝ (H/2 - z_shell) (hourglass radial profile)
        z_shell = z_b
        R_at_depth = max(0.01, (H / 2.0) - z_shell)
        arc = 2.0 * math.pi * R_at_depth / max(1, 2 * ell + 1)
        d = arc
    else:  # route_b == 3
        # B3: radial-only — r(z) range at shell depth
        z_shell = z_b
        r_range = max(0.01, (H / 2.0) - z_shell)
        d = r_range

    # Route A — peak/valley sign assignment
    if route_a == 1:
        # A1: Cone B = peak; positive distance from Cone B to Cone A
        signed_d = d  # natural positive
    else:  # route_a == 2
        signed_d = -d  # inverted: Cone A = peak

    # Route C dimensional scaling factor
    if route_c == 1:
        alpha_factor = math.cos(math.radians(36.0))  # PHI-related
    elif route_c == 2:
        alpha_factor = math.cos(math.radians(45.0))  # 1/sqrt(2)
    else:  # route_c == 3
        alpha_factor = 1.0  # no α scaling

    return signed_d * alpha_factor


def predict_wavelength(state_initial: State, state_final: State,
                        route_a: int, route_b: int, route_c: int,
                        calibration: float) -> float:
    """Predict transition wavelength in nm from cipher's peak-valley distances.

    Predicted λ = calibration / |d_initial - d_final|

    The calibration constant is fit ONCE per Route variant on a single
    anchor transition (H Lyman-α = 121.567 nm) so that all per-variant
    wavelength predictions are commensurable. This is a single-parameter
    overlay (same as Rydberg's R), allowing cipher's *structural* prediction
    of wavelength scaling to be tested.

    A cipher Route variant that "matches QM" (consilience win per pre-reg)
    will reproduce 1/(1/n_a² - 1/n_b²) scaling from the geometric distances.
    """
    d_i = peak_valley_distance(state_initial, route_a, route_b, route_c)
    d_f = peak_valley_distance(state_final, route_a, route_b, route_c)
    delta = abs(d_i - d_f)
    if delta < 1e-9:
        return float('inf')
    return calibration / delta


# ---------------------------------------------------------------------------
# Data loading + state assignment
# ---------------------------------------------------------------------------

def load_nist_transitions(Z: int) -> list[dict]:
    """Load NIST ASD transitions for element Z. Returns list of dicts with
    wavelength_nm, rel_intensity, lower_eV, upper_eV."""
    sym = ELEMENT_SYMBOLS.get(Z)
    if sym is None:
        return []
    path = NIST_DIR / f"{Z:03d}_{sym}.tsv"
    if not path.exists():
        return []
    out = []
    with open(path) as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            try:
                out.append({
                    "wavelength_nm": float(row["wavelength_nm"]),
                    "rel_intensity": float(row["rel_intensity"]),
                    "lower_eV": float(row["lower_eV"]),
                    "upper_eV": float(row["upper_eV"]),
                })
            except (ValueError, KeyError):
                continue
    return out


def transitions_with_states(Z: int) -> list[dict]:
    """Augment transitions with assigned (n, ℓ) for lower and upper states."""
    gnd_n = GROUND_STATE_N.get(Z, 1)
    transitions = load_nist_transitions(Z)
    out = []
    for t in transitions:
        s_lower = assign_state_from_energy(Z, t["lower_eV"], gnd_n)
        s_upper = assign_state_from_energy(Z, t["upper_eV"], gnd_n)
        if s_lower.n == s_upper.n:
            continue  # skip degenerate (same n) — predicted infinite λ
        t2 = dict(t)
        t2["lower_state"] = s_lower
        t2["upper_state"] = s_upper
        out.append(t2)
    return out


# ---------------------------------------------------------------------------
# Calibration: fit single-parameter scale on hydrogen Lyman-α
# ---------------------------------------------------------------------------

def calibrate_route(route_a: int, route_b: int, route_c: int) -> float:
    """Fit single calibration constant on H Lyman-α (121.567 nm, n=1→n=2)."""
    s_initial = State(n=2, ell=1, z_eff=1.0, energy_eV=3.4)
    s_final = State(n=1, ell=0, z_eff=1.0, energy_eV=13.6)
    d_i = peak_valley_distance(s_initial, route_a, route_b, route_c)
    d_f = peak_valley_distance(s_final, route_a, route_b, route_c)
    delta = abs(d_i - d_f)
    if delta < 1e-9:
        return float('nan')
    target_wavelength_nm = 121.567
    # λ = calibration / delta  →  calibration = λ * delta
    return target_wavelength_nm * delta


# ---------------------------------------------------------------------------
# Test runner: 18 Route variants
# ---------------------------------------------------------------------------

def run_variant(route_a: int, route_b: int, route_c: int,
                 z_list: list[int] = None) -> dict:
    """Run one Route variant across all transitions in z_list."""
    if z_list is None:
        z_list = Z_RANGE

    calibration = calibrate_route(route_a, route_b, route_c)
    if not math.isfinite(calibration) or math.isnan(calibration):
        return {"route_a": route_a, "route_b": route_b, "route_c": route_c,
                "calibration": calibration, "n_transitions": 0,
                "match_rate_5pct": 0.0, "match_rate_20pct": 0.0,
                "median_rel_error": float('inf'), "verdict": "DEGENERATE"}

    rows = []
    for Z in z_list:
        ts = transitions_with_states(Z)
        for t in ts:
            pred = predict_wavelength(t["upper_state"], t["lower_state"],
                                      route_a, route_b, route_c, calibration)
            measured = t["wavelength_nm"]
            if pred <= 0 or not math.isfinite(pred) or measured <= 0:
                continue
            rel_err = abs(pred - measured) / measured
            rows.append({
                "Z": Z,
                "n_lower": t["lower_state"].n,
                "ell_lower": t["lower_state"].ell,
                "n_upper": t["upper_state"].n,
                "ell_upper": t["upper_state"].ell,
                "measured_nm": measured,
                "predicted_nm": pred,
                "rel_error": rel_err,
                "lower_eV": t["lower_eV"],
                "upper_eV": t["upper_eV"],
                "intensity": t["rel_intensity"],
            })
    if not rows:
        return {"route_a": route_a, "route_b": route_b, "route_c": route_c,
                "calibration": calibration, "n_transitions": 0,
                "match_rate_5pct": 0.0, "match_rate_20pct": 0.0,
                "median_rel_error": float('inf'), "verdict": "EMPTY"}

    errs = [r["rel_error"] for r in rows]
    n = len(errs)
    rate_5 = sum(1 for e in errs if e < 0.05) / n
    rate_20 = sum(1 for e in errs if e < 0.20) / n
    median_err = float(np.median(errs))

    # Consilience signal: Spearman rank correlation of predicted vs measured
    from scipy.stats import spearmanr
    measured_arr = np.array([r["measured_nm"] for r in rows])
    predicted_arr = np.array([r["predicted_nm"] for r in rows])
    rank_corr, rank_p = spearmanr(measured_arr, predicted_arr)
    # Pearson on log-log (since wavelengths span orders of magnitude)
    from scipy.stats import pearsonr
    valid = (measured_arr > 0) & (predicted_arr > 0) & np.isfinite(predicted_arr)
    if valid.sum() > 5:
        log_corr, log_p = pearsonr(np.log(measured_arr[valid]), np.log(predicted_arr[valid]))
    else:
        log_corr, log_p = float('nan'), float('nan')

    # Verdict per pre-registered gates
    if rate_5 >= 0.80:
        verdict = "VALIDATED"
    elif rate_5 >= 0.50:
        verdict = "INTERMEDIATE"
    elif median_err > 1.0:  # systematic > 100% off
        verdict = "ANTI_DIRECTION"
    else:
        verdict = "HONEST_NEG"

    return {
        "route_a": route_a,
        "route_b": route_b,
        "route_c": route_c,
        "route_id": f"A{route_a}B{route_b}C{route_c}",
        "calibration": calibration,
        "n_transitions": n,
        "match_rate_5pct": rate_5,
        "match_rate_20pct": rate_20,
        "median_rel_error": median_err,
        "rank_corr_predicted_vs_measured": float(rank_corr) if not math.isnan(rank_corr) else None,
        "rank_corr_p": float(rank_p) if not math.isnan(rank_p) else None,
        "log_log_pearson_r": float(log_corr) if not math.isnan(log_corr) else None,
        "log_log_pearson_p": float(log_p) if not math.isnan(log_p) else None,
        "verdict": verdict,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Construction-equality nulls
# ---------------------------------------------------------------------------

def null_alternative_alpha(route_a: int, route_b: int,
                            alpha_list: list[float],
                            n_reps: int = 200, seed: int = 42) -> dict:
    """Null #1: alternative α (cone angles) — random or other angles."""
    rng = np.random.default_rng(seed)
    results = []
    for alpha in alpha_list:
        # Build a custom variant where Route C alpha is replaced with alpha
        rows_per_alpha = []
        # Use a quick check at 5 elements
        for Z in [1, 6, 11, 17, 20]:
            gnd_n = GROUND_STATE_N.get(Z, 1)
            for t in load_nist_transitions(Z)[:30]:
                s_l = assign_state_from_energy(Z, t["lower_eV"], gnd_n)
                s_u = assign_state_from_energy(Z, t["upper_eV"], gnd_n)
                if s_l.n == s_u.n:
                    continue
                # Compute distances using alpha override
                def dist_alpha(state):
                    a_rad = math.radians(alpha)
                    z_shell = state.n * math.cos(a_rad) - state.ell * math.sin(a_rad)
                    H = 2.0 * 10.0 * math.cos(a_rad)
                    d = abs(H - 2 * z_shell)
                    return d
                d_l = dist_alpha(s_l)
                d_u = dist_alpha(s_u)
                delta = abs(d_u - d_l)
                if delta < 1e-9:
                    continue
                # Same calibration approach
                # Anchor: H Lyman-α
                s_anchor_i = State(n=2, ell=1, z_eff=1, energy_eV=3.4)
                s_anchor_f = State(n=1, ell=0, z_eff=1, energy_eV=13.6)
                d_ai = dist_alpha(s_anchor_i)
                d_af = dist_alpha(s_anchor_f)
                anchor_delta = abs(d_ai - d_af)
                if anchor_delta < 1e-9:
                    continue
                cal = 121.567 * anchor_delta
                pred = cal / delta
                rel_err = abs(pred - t["wavelength_nm"]) / t["wavelength_nm"]
                rows_per_alpha.append(rel_err)
        if rows_per_alpha:
            rate_5 = sum(1 for e in rows_per_alpha if e < 0.05) / len(rows_per_alpha)
            results.append({"alpha_deg": alpha, "match_rate_5pct": rate_5,
                            "n": len(rows_per_alpha),
                            "median_err": float(np.median(rows_per_alpha))})
    return {"alternative_alphas": results}


def null_qm_baseline(z_list: list[int] = None) -> dict:
    """Null #2: standard QM Rydberg formula baseline.

    λ = R / (1/n_lower² - 1/n_upper²) where R = 91.176 nm (= hc/13.6 eV / 2.0)
    Predicts via the textbook Rydberg formula for comparison.
    """
    if z_list is None:
        z_list = Z_RANGE
    R = 91.176  # nm (Rydberg constant in wavelength units for hydrogenic limit)
    rows = []
    pred_arr = []
    meas_arr = []
    for Z in z_list:
        ts = transitions_with_states(Z)
        for t in ts:
            n_l = t["lower_state"].n
            n_u = t["upper_state"].n
            if n_l == n_u:
                continue
            denom = abs(1.0 / (n_l * n_l) - 1.0 / (n_u * n_u))
            if denom < 1e-9:
                continue
            pred = R / denom
            rel_err = abs(pred - t["wavelength_nm"]) / t["wavelength_nm"]
            rows.append(rel_err)
            pred_arr.append(pred)
            meas_arr.append(t["wavelength_nm"])
    if not rows:
        return {"n": 0, "match_rate_5pct": 0.0, "median_err": float('inf')}
    from scipy.stats import spearmanr, pearsonr
    meas_arr = np.array(meas_arr)
    pred_arr = np.array(pred_arr)
    rcorr, rp = spearmanr(meas_arr, pred_arr)
    valid = (meas_arr > 0) & (pred_arr > 0) & np.isfinite(pred_arr)
    if valid.sum() > 5:
        lcorr, lp = pearsonr(np.log(meas_arr[valid]), np.log(pred_arr[valid]))
    else:
        lcorr, lp = float('nan'), float('nan')
    return {
        "n": len(rows),
        "match_rate_5pct": sum(1 for e in rows if e < 0.05) / len(rows),
        "match_rate_20pct": sum(1 for e in rows if e < 0.20) / len(rows),
        "median_err": float(np.median(rows)),
        "rank_corr_predicted_vs_measured": float(rcorr) if not math.isnan(rcorr) else None,
        "rank_corr_p": float(rp) if not math.isnan(rp) else None,
        "log_log_pearson_r": float(lcorr) if not math.isnan(lcorr) else None,
        "log_log_pearson_p": float(lp) if not math.isnan(lp) else None,
    }


def null_random_assignment(route_a: int, route_b: int, route_c: int,
                             seed: int = 1, n_reps: int = 50) -> dict:
    """Null #3: shuffle state assignments randomly across transitions."""
    rng = np.random.default_rng(seed)
    calibration = calibrate_route(route_a, route_b, route_c)
    if not math.isfinite(calibration):
        return {"avg_match_rate": 0.0}

    # Build a big pool of (Z, transition) pairs and randomize n/ℓ assignment
    pool = []
    for Z in Z_RANGE[:10]:  # subset for speed
        for t in transitions_with_states(Z)[:30]:
            pool.append((Z, t))

    match_rates = []
    for rep in range(n_reps):
        rows_errs = []
        for Z, t in pool:
            # Randomize n in [ground_n, ground_n+5], ℓ in [0,3]
            gnd_n = GROUND_STATE_N.get(Z, 1)
            n_l = rng.integers(gnd_n, gnd_n + 5)
            n_u = rng.integers(gnd_n, gnd_n + 5)
            if n_l == n_u:
                continue
            ell_l = rng.integers(0, 4)
            ell_u = rng.integers(0, 4)
            s_l = State(n=int(n_l), ell=int(ell_l), z_eff=1, energy_eV=1.0)
            s_u = State(n=int(n_u), ell=int(ell_u), z_eff=1, energy_eV=1.0)
            pred = predict_wavelength(s_u, s_l, route_a, route_b, route_c, calibration)
            if not math.isfinite(pred) or pred <= 0:
                continue
            rel_err = abs(pred - t["wavelength_nm"]) / t["wavelength_nm"]
            rows_errs.append(rel_err)
        if rows_errs:
            match_rates.append(sum(1 for e in rows_errs if e < 0.05) / len(rows_errs))
    return {
        "n_reps": len(match_rates),
        "avg_match_rate_5pct": float(np.mean(match_rates)) if match_rates else 0.0,
        "std_match_rate": float(np.std(match_rates)) if match_rates else 0.0,
    }


def null_random_cycle_assignment(route_a: int, route_b: int,
                                   seed: int = 7) -> dict:
    """Null #4: assign cycle (Route C) randomly per element."""
    rng = np.random.default_rng(seed)
    rows = []
    cycle_choices = [1, 2, 3]
    for Z in Z_RANGE:
        # Random C assignment per element
        rc = int(rng.choice(cycle_choices))
        calibration = calibrate_route(route_a, route_b, rc)
        if not math.isfinite(calibration):
            continue
        for t in transitions_with_states(Z):
            pred = predict_wavelength(t["upper_state"], t["lower_state"],
                                       route_a, route_b, rc, calibration)
            if not math.isfinite(pred) or pred <= 0:
                continue
            rel_err = abs(pred - t["wavelength_nm"]) / t["wavelength_nm"]
            rows.append(rel_err)
    if not rows:
        return {"n": 0, "match_rate_5pct": 0.0, "median_err": float('inf')}
    return {
        "n": len(rows),
        "match_rate_5pct": sum(1 for e in rows if e < 0.05) / len(rows),
        "median_err": float(np.median(rows)),
    }


# ---------------------------------------------------------------------------
# P3 — heavier-element convergence
# ---------------------------------------------------------------------------

def p3_variance_by_z(route_a: int, route_b: int, route_c: int) -> dict:
    """Test whether variance(peak-valley range per state) decreases with Z."""
    calibration = calibrate_route(route_a, route_b, route_c)
    z_data = []
    z_extended = Z_RANGE + [26, 29, 47, 55, 79, 82]
    for Z in z_extended:
        ts = transitions_with_states(Z)
        if not ts:
            continue
        # Distance values per state in this element
        dists = []
        for t in ts:
            d_i = peak_valley_distance(t["upper_state"], route_a, route_b, route_c)
            d_f = peak_valley_distance(t["lower_state"], route_a, route_b, route_c)
            dists.append(abs(d_i - d_f))
        if dists:
            z_data.append({"Z": Z, "variance": float(np.var(dists)),
                           "std": float(np.std(dists)),
                           "n_transitions": len(dists)})
    # Correlation: does variance decrease with Z?
    if len(z_data) >= 5:
        zs = np.array([d["Z"] for d in z_data])
        vs = np.array([d["variance"] for d in z_data])
        # Spearman-style monotonicity check
        from scipy.stats import spearmanr
        corr, p_val = spearmanr(zs, vs)
    else:
        corr, p_val = float('nan'), float('nan')
    return {"by_z": z_data, "spearman_corr": float(corr) if not math.isnan(corr) else None,
            "spearman_p": float(p_val) if not math.isnan(p_val) else None}


# ---------------------------------------------------------------------------
# Main entry
# ---------------------------------------------------------------------------

def main():
    print(f"Loading NIST data from {NIST_DIR}")
    print(f"Z range: {Z_RANGE}")

    # ----- Run all 18 Route variants -----
    all_variants = []
    for ra in [1, 2]:
        for rb in [1, 2, 3]:
            for rc in [1, 2, 3]:
                result = run_variant(ra, rb, rc, z_list=Z_RANGE)
                all_variants.append(result)
                print(f"  Route A{ra}B{rb}C{rc}: "
                      f"n={result.get('n_transitions',0):4d} "
                      f"match5%={result.get('match_rate_5pct',0):.3f} "
                      f"match20%={result.get('match_rate_20pct',0):.3f} "
                      f"med_err={result.get('median_rel_error',float('inf')):.3f} "
                      f"verdict={result.get('verdict','?')}")
                # Save per-variant details
                rows = result.pop("rows", [])
                if rows:
                    fname = OUT_DIR / "per_variant_details" / f"{result['route_id']}.csv"
                    with open(fname, "w", newline="") as fout:
                        writer = csv.DictWriter(fout, fieldnames=list(rows[0].keys()))
                        writer.writeheader()
                        writer.writerows(rows)

    # Save variants summary
    summary_file = OUT_DIR / "variants_summary.csv"
    if all_variants:
        keys = [k for k in all_variants[0].keys() if k != "rows"]
        with open(summary_file, "w", newline="") as fout:
            writer = csv.DictWriter(fout, fieldnames=keys)
            writer.writeheader()
            for v in all_variants:
                writer.writerow({k: v.get(k) for k in keys})
    print(f"\nWrote {summary_file}")

    # ----- Run construction-equality nulls -----
    print("\n--- Construction-equality nulls ---")
    print("Null #1: alternative α (cone angles)")
    alt_alpha_results = null_alternative_alpha(1, 1, [15, 30, 60, 75])
    print(f"  {alt_alpha_results}")

    print("Null #2: standard QM Rydberg baseline")
    qm_baseline = null_qm_baseline(Z_RANGE)
    print(f"  {qm_baseline}")

    print("Null #3: random state assignment (50 reps, sample variants)")
    random_assign_results = {}
    for ra, rb, rc in [(1, 1, 1), (1, 1, 3), (2, 3, 2)]:
        random_assign_results[f"A{ra}B{rb}C{rc}"] = null_random_assignment(ra, rb, rc)
    print(f"  {random_assign_results}")

    print("Null #4: random cycle assignment per element")
    random_cycle_results = null_random_cycle_assignment(1, 1)
    print(f"  {random_cycle_results}")

    nulls = {
        "null_1_alt_alpha": alt_alpha_results,
        "null_2_qm_baseline": qm_baseline,
        "null_3_random_assignment": random_assign_results,
        "null_4_random_cycle": random_cycle_results,
    }
    with open(OUT_DIR / "nulls.json", "w") as fout:
        json.dump(nulls, fout, indent=2, default=str)

    # ----- P3 — heavier-element convergence -----
    print("\n--- P3: heavier-element convergence (all 18 variants) ---")
    p3_results = {}
    for ra in [1, 2]:
        for rb in [1, 2, 3]:
            for rc in [1, 2, 3]:
                rid = f"A{ra}B{rb}C{rc}"
                p3_results[rid] = p3_variance_by_z(ra, rb, rc)
                sc = p3_results[rid].get("spearman_corr")
                sp = p3_results[rid].get("spearman_p")
                print(f"  {rid}: spearman_corr={sc}, p={sp}")
    with open(OUT_DIR / "p3_variance_by_z.json", "w") as fout:
        json.dump(p3_results, fout, indent=2, default=str)

    # ----- Aggregate results -----
    print("\n--- Aggregate verdict ---")
    validated = [v for v in all_variants if v.get("verdict") == "VALIDATED"]
    intermediate = [v for v in all_variants if v.get("verdict") == "INTERMEDIATE"]
    anti = [v for v in all_variants if v.get("verdict") == "ANTI_DIRECTION"]
    honest = [v for v in all_variants if v.get("verdict") == "HONEST_NEG"]
    print(f"  VALIDATED: {len(validated)}/18")
    print(f"  INTERMEDIATE: {len(intermediate)}/18")
    print(f"  ANTI_DIRECTION: {len(anti)}/18")
    print(f"  HONEST_NEG: {len(honest)}/18")

    # Write aggregate report
    report = {
        "n_variants": len(all_variants),
        "verdicts": {
            "VALIDATED": [v["route_id"] for v in validated],
            "INTERMEDIATE": [v["route_id"] for v in intermediate],
            "ANTI_DIRECTION": [v["route_id"] for v in anti],
            "HONEST_NEG": [v["route_id"] for v in honest],
        },
        "best_match_rate_5pct": max((v.get("match_rate_5pct", 0) for v in all_variants), default=0),
        "best_route_id": max(all_variants, key=lambda v: v.get("match_rate_5pct", 0))["route_id"] if all_variants else None,
        "qm_baseline_match_rate_5pct": qm_baseline.get("match_rate_5pct", 0),
        "qm_baseline_median_err": qm_baseline.get("median_err"),
    }
    with open(OUT_DIR / "aggregate_report.json", "w") as fout:
        json.dump(report, fout, indent=2, default=str)
    print(f"\nWrote {OUT_DIR / 'aggregate_report.json'}")
    return report


if __name__ == "__main__":
    main()
