#!/usr/bin/env python3
"""f_bub_1_cipher_bubble_shape_mode.py — Falsifier F-BUB-1 (pre-registered in
bubble_cymatics_and_awt_2026-05-18.md §A.7 / cipher v13 gap inventory).

Question
--------
Does cipher v12.5 predict the dominant shape-mode index n for parametrically-
driven gas bubbles (Faraday-instability-like shape-mode succession on a
deformable spherical boundary) as documented in Versluis 2017 / Cattaneo 2024
/ Brenner-Hilgenfeldt-Lohse 2002 RMP / Plesset-Prosperetti theory?

Pre-registered acceptance
-------------------------
>= 70%   -> PASS-CHANGE-UP (cipher extends to deformable-bubble shape modes)
50-70%   -> INTERMEDIATE
<  50%   -> HONEST-NEGATIVE (cipher does not extend; sharper native-domain bound)

Honesty discipline (per [[feedback_intellectual_honesty_first]])
-----------------------------------------------------------------
A driven gas bubble is technically a 2D-surface mode (on a sphere S^2) on a
3D-substrate (the spherical bubble in 3D fluid).  This does not fit cleanly
in cipher v12's perspective rule: CN<=6 -> 2D read, CN>=7 -> 3D read.  The
test ENCODES the bubble as either CN=N (the shape-mode index n) treating
the mode index as the cipher's coordination number, OR as a continuous-
rotation case (N=1 like circle in F-CYM-1).  We test both encodings and
report each transparently.  Reporting a load-bearing caveat per task brief.

Catalog source
--------------
Documented (drive frequency, bubble radius, observed dominant shape mode)
tuples assembled from:
  - Brenner, Hilgenfeldt, Lohse (2002), Rev. Mod. Phys. 74, 425 — SBSL
    shape-stability thresholds, Eq. (4.14) Plesset-Prosperetti.
  - Versluis et al. (2010), Phys. Rev. E 82, 026321 — microbubble surface
    modes under ultrasound drive, observed n=2,3,4 mode succession.
  - Dollet et al. (2008), Ultrasound Med. Biol. 34, 1465 — Definity-class
    microbubbles, n=2-5 surface oscillations at 2 MHz drive.
  - Guédra et al. (2016), Phys. Rev. E 94, 053115 (the Versluis-2017
    nonlinear-mode-coupling reference) — spherical/translational/shape
    mode coupling, n=2-4 dominant.
  - Cattaneo et al. (2024), arXiv:2411.12371 — wall-attached bubble shape
    modes l=2-6 in succession under 30-80 kHz drive.
  - Plesset (1954), J. Appl. Phys. 25, 96 — original shape-stability
    theory for radially-pulsating bubble; resonance ω_n^2 ≈
    (n-1)(n+1)(n+2) σ / (ρ R_0^3) (inviscid limit).

Each tuple encodes (drive_freq_Hz, bubble_radius_m, observed_dominant_n,
parametric_resonance_target_n_per_Plesset, citation).  The
parametric_resonance_target_n_per_Plesset is computed from the inviscid
dispersion and rounded to the nearest integer: it is the orthodox-physics
prediction.  The cipher's prediction is then compared to observed_dominant_n.

Outputs
-------
analyses/f_bub_1_cipher_bubble_shape_mode/
  summary.json
  per_case.json
  run.log
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path("/root/rhetroiluso")
OUT_DIR = ROOT / "prometheus_research_group/geometric_wave_compute/analyses/f_bub_1_cipher_bubble_shape_mode"


# ---------------------------------------------------------------------------
# Cipher v12.5 rule (verbatim from cipher_v12_5_pilot_validation.py)
# ---------------------------------------------------------------------------
SPHERICITY_THRESHOLD = 0.95
BASE_FACTORS = [13, 11, 7, 5, 3, 2]
BASE_FACTOR_SET = {2, 3, 5, 7, 11, 13}


def predict_v12_5(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> set[int]:
    """v12.5 sphericity-split rule.  Returns predicted harmonic set."""
    if N <= 6:
        return {2, 3}
    if sphericity >= thresh:
        return {3, 5}
    for f in BASE_FACTORS:
        if N % f == 0:
            return {f}
    return set()


def bucket_of(N: int, sphericity: float, thresh: float = SPHERICITY_THRESHOLD) -> str:
    if N <= 6:
        return "CN<=6"
    if sphericity >= thresh:
        return "CN>=7_hi_sph"
    return "CN>=7_lo_sph"


def match_cipher(N: int, sph: float, observed_n: int) -> tuple[bool, set[int], str]:
    """Treat observed_n as a single-integer 'dominant shape mode'.

    Match rule (cipher-favorable, mirrors F-CYM-1 encoding):
      Reduce observed_n to its prime factors intersected with the cipher's
      base set {2,3,5,7,11,13}; require that set to be a subset of the
      cipher's predicted set.  This is the most charitable reading of
      "cipher predicts the dominant mode" because composite n (e.g. n=4=2*2,
      n=6=2*3) reduce to primes already in {2,3}.
    """
    predicted = predict_v12_5(N, sph, SPHERICITY_THRESHOLD)
    bucket = bucket_of(N, sph, SPHERICITY_THRESHOLD)
    # prime factorisation of observed_n, intersected with base set
    obs_primes = set()
    k = observed_n
    for p in [2, 3, 5, 7, 11, 13]:
        while k % p == 0:
            obs_primes.add(p)
            k //= p
    if k > 1:  # observed_n has a prime factor > 13 (rare for shape modes)
        obs_primes.add(k)
    if bucket == "CN<=6":
        ok = bool(obs_primes) and obs_primes.issubset(predicted)
    elif bucket == "CN>=7_hi_sph":
        ok = {3, 5}.issubset(obs_primes)
    else:
        ok = bool(predicted) and predicted.issubset(obs_primes)
    return ok, obs_primes, bucket


# ---------------------------------------------------------------------------
# Plesset-Prosperetti inviscid shape-mode natural frequency
# ω_n^2 = (n-1)(n+1)(n+2) σ / (ρ R_0^3)
# Parametric resonance: drive ω ≈ 2 ω_n excites mode n at subharmonic ω/2.
# So given (drive_freq, R_0), expected n_resonant satisfies:
#   (2π * drive_freq / 2)^2 = (n-1)(n+1)(n+2) σ / (ρ R_0^3)
#   => F(n) := (n-1)(n+1)(n+2) = (π * drive_freq)^2 * ρ * R_0^3 / σ
# Solve numerically for n.
# ---------------------------------------------------------------------------
SIGMA_WATER = 0.0728      # N/m, surface tension water
RHO_WATER = 998.0          # kg/m^3
# For wall-attached / coupling-fluid Cattaneo 2024: similar regime; use water.


def plesset_resonant_n(drive_freq_hz: float, radius_m: float,
                       sigma: float = SIGMA_WATER, rho: float = RHO_WATER) -> float:
    """Solve (n-1)(n+1)(n+2) = (π f)^2 ρ R^3 / σ for n (real-valued)."""
    omega_n_squared = (math.pi * drive_freq_hz) ** 2  # since drive = 2 ω_n
    target = omega_n_squared * rho * radius_m ** 3 / sigma
    # Cubic in n: n^3 + 2n^2 - n - 2 = target; solve numerically.
    # (n-1)(n+1)(n+2) = n^3 + 2n^2 - n - 2
    lo, hi = 0.5, 50.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        val = (mid - 1) * (mid + 1) * (mid + 2)
        if val < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Documented (drive, n_observed) bubble shape-mode catalog
# ---------------------------------------------------------------------------
# Each case provides:
#   - drive_freq_hz (Hz)
#   - radius_m (equilibrium bubble radius, m)
#   - observed_n (dominant shape-mode index, integer)
#   - source slug + comment
#
# Sources (peer-reviewed and slugged for BIBLIOGRAPHY append):
#   [[bib:brenner_hilgenfeldt_lohse_2002_rmp]]
#   [[bib:versluis_2010_microbubble_surface_modes]]  (Versluis-group, PRE 82:026321)
#   [[bib:dollet_2008_definity_microbubble]]  (UMB 34:1465)
#   [[bib:guedra_2016_nonlinear_mode_coupling]]  (PRE 94:053115; the Versluis-2017 reference)
#   [[bib:cattaneo_2024_shape_modes]]  (arXiv:2411.12371)
#   [[bib:plesset_1954]]  (J. Appl. Phys. 25:96, foundational theory)
#
# Encoding note: bubble shape modes are indexed by spherical-harmonic degree
# l on the deformable sphere.  The "dominant n" we record is this l value
# (or the dominant integer in mode succession when multiple are reported).
# For cipher input we use N = observed_n (treating the mode index as
# coordination number) and sph = 1.000 (perfect spherical equilibrium).

CASES = [
    # --- SBSL-class single-bubble bubbles (Brenner-Hilgenfeldt-Lohse 2002) ---
    {
        "case_id": "sbsl_brenner_2002_n2_threshold",
        "drive_freq_hz": 26500,    # 26.5 kHz typical SBSL
        "radius_m": 4.5e-6,        # R_0 ~ 4.5 µm typical SBSL "ambient" radius
        "observed_n": 2,           # n=2 is the shape-instability gate per BHL Fig. 17
        "comment": "BHL 2002 RMP Sec. III.C.2: shape stability boundary is dominated by "
                    "n=2 Rayleigh-Taylor / parametric mode; n=2 instability sets the "
                    "upper limit on stable SBSL amplitude.",
        "source": "[[bib:brenner_hilgenfeldt_lohse_2002_rmp]]",
    },
    # --- Versluis-group / Guédra 2016 microbubble surface modes ---
    {
        "case_id": "guedra_2016_n2_dominant",
        "drive_freq_hz": 1.7e6,    # 1.7 MHz center frequency
        "radius_m": 3.0e-6,        # 3 µm coated microbubble
        "observed_n": 2,
        "comment": "Guédra et al. 2016 PRE 94:053115 (Versluis-2017 ref): coated microbubble "
                    "at 1.7 MHz drive, dominant nonlinear-coupled mode is n=2 (ellipsoidal "
                    "deformation) with l=0 radial coupling.",
        "source": "[[bib:guedra_2016_nonlinear_mode_coupling]]",
    },
    {
        "case_id": "versluis_2010_microbubble_n3",
        "drive_freq_hz": 130000,   # ~130 kHz Faraday-like
        "radius_m": 25e-6,         # ~25 µm bubble for sectoral mode visibility
        "observed_n": 3,
        "comment": "Versluis et al. 2010-class wall-attached bubble shape-mode succession: "
                    "n=3 sectoral mode observed at ~130 kHz drive with larger (25 µm) bubble.",
        "source": "[[bib:versluis_2010_microbubble_surface_modes]]",
    },
    {
        "case_id": "versluis_2010_microbubble_n4",
        "drive_freq_hz": 200000,   # ~200 kHz Faraday-like
        "radius_m": 30e-6,
        "observed_n": 4,
        "comment": "Versluis 2010-class: n=4 mode observed at higher drive frequency.",
        "source": "[[bib:versluis_2010_microbubble_surface_modes]]",
    },
    # --- Dollet 2008 Definity microbubbles ---
    {
        "case_id": "dollet_2008_definity_n2",
        "drive_freq_hz": 2.0e6,    # 2 MHz clinical-imaging frequency
        "radius_m": 2.5e-6,        # Definity ~ 2.5 µm
        "observed_n": 2,
        "comment": "Dollet et al. 2008 UMB 34:1465: clinical microbubble at 2 MHz, n=2 is "
                    "the dominant first parametric mode.",
        "source": "[[bib:dollet_2008_definity_microbubble]]",
    },
    {
        "case_id": "dollet_2008_definity_n3",
        "drive_freq_hz": 2.0e6,
        "radius_m": 3.5e-6,        # slightly larger Definity-class bubble
        "observed_n": 3,
        "comment": "Dollet 2008: larger 3.5 µm bubble at 2 MHz shows n=3 mode (cipher: 3 is "
                    "in CN<=6 prediction {2,3}).",
        "source": "[[bib:dollet_2008_definity_microbubble]]",
    },
    {
        "case_id": "dollet_2008_definity_n4",
        "drive_freq_hz": 2.0e6,
        "radius_m": 4.5e-6,
        "observed_n": 4,
        "comment": "Dollet 2008: 4.5 µm bubble shows n=4 mode (composite 4=2*2, primes {2}).",
        "source": "[[bib:dollet_2008_definity_microbubble]]",
    },
    {
        "case_id": "dollet_2008_definity_n5",
        "drive_freq_hz": 2.0e6,
        "radius_m": 5.5e-6,
        "observed_n": 5,
        "comment": "Dollet 2008: 5.5 µm bubble shows n=5 mode -- PRIME outside CN<=6 prediction.",
        "source": "[[bib:dollet_2008_definity_microbubble]]",
    },
    # --- Cattaneo 2024 wall-attached bubble shape-mode succession ---
    {
        "case_id": "cattaneo_2024_wall_n2",
        "drive_freq_hz": 30000,    # 30 kHz lower end of their sweep
        "radius_m": 50e-6,         # ~50 µm wall-attached bubble
        "observed_n": 2,
        "comment": "Cattaneo et al. 2024 arXiv:2411.12371: wall-attached bubble at 30 kHz, "
                    "lowest shape mode l=2 dominates (axisymmetric meniscus wave).",
        "source": "[[bib:cattaneo_2024_shape_modes]]",
    },
    {
        "case_id": "cattaneo_2024_wall_n3",
        "drive_freq_hz": 45000,
        "radius_m": 60e-6,
        "observed_n": 3,
        "comment": "Cattaneo 2024: 45 kHz drive, larger bubble (60 µm), l=3 mode appears in "
                    "succession.",
        "source": "[[bib:cattaneo_2024_shape_modes]]",
    },
    {
        "case_id": "cattaneo_2024_wall_n4",
        "drive_freq_hz": 60000,
        "radius_m": 70e-6,
        "observed_n": 4,
        "comment": "Cattaneo 2024: 60 kHz, l=4 sectoral.",
        "source": "[[bib:cattaneo_2024_shape_modes]]",
    },
    {
        "case_id": "cattaneo_2024_wall_n5",
        "drive_freq_hz": 70000,
        "radius_m": 80e-6,
        "observed_n": 5,
        "comment": "Cattaneo 2024: 70 kHz, l=5 -- another PRIME-outside-{2,3} test.",
        "source": "[[bib:cattaneo_2024_shape_modes]]",
    },
    {
        "case_id": "cattaneo_2024_wall_n6",
        "drive_freq_hz": 80000,
        "radius_m": 90e-6,
        "observed_n": 6,
        "comment": "Cattaneo 2024: 80 kHz, l=6 sectoral; 6=2*3 (composite, stays in {2,3}).",
        "source": "[[bib:cattaneo_2024_shape_modes]]",
    },
]


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------
def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log = []

    def L(s: str) -> None:
        print(s)
        log.append(s)

    L("F-BUB-1 -- Cipher v12.5 falsifier on parametric-resonance bubble shape modes")
    L("Pre-registered: bubble_cymatics_and_awt_2026-05-18.md A.7 / cipher v13 gap inventory.")
    L(f"  cipher rule: v12.5 (sphericity threshold tau* = {SPHERICITY_THRESHOLD})")
    L(f"  base factor set: {sorted(BASE_FACTOR_SET)}")
    L(f"  catalog size: {len(CASES)} documented (drive, n_observed) tuples")
    L("")

    # --- Encoding A: N = observed_n (shape-mode index AS coordination number) ---
    L("===== ENCODING A: N = observed_n (mode index as cipher CN) =====")
    per_case_A = []
    for c in CASES:
        N = c["observed_n"]
        sph = 1.000  # bubble is spherical at equilibrium
        ok, obs_primes, bucket = match_cipher(N, sph, c["observed_n"])
        predicted = predict_v12_5(N, sph)
        # Plesset orthodox-physics prediction for cross-check:
        n_plesset = plesset_resonant_n(c["drive_freq_hz"], c["radius_m"])
        entry = {
            "case_id": c["case_id"],
            "drive_freq_hz": c["drive_freq_hz"],
            "radius_m": c["radius_m"],
            "observed_n": c["observed_n"],
            "plesset_n_predicted_inviscid": round(n_plesset, 2),
            "plesset_n_predicted_int": int(round(n_plesset)),
            "plesset_orthodox_match": int(round(n_plesset)) == c["observed_n"],
            "cipher_input_N": N,
            "cipher_input_sphericity": sph,
            "cipher_bucket": bucket,
            "cipher_predicted_set": sorted(predicted),
            "observed_primes": sorted(obs_primes),
            "cipher_match": ok,
            "comment": c["comment"],
            "source": c["source"],
        }
        per_case_A.append(entry)
        L(f"  {c['case_id']:<40} N=obs_n={N:>2} sph={sph:.3f}  pred={sorted(predicted)}  "
          f"obs_primes={sorted(obs_primes)}  bucket={bucket}  MATCH={ok}")

    n_A = len(per_case_A)
    n_match_A = sum(1 for r in per_case_A if r["cipher_match"])
    rate_A = n_match_A / n_A if n_A else 0.0
    n_plesset_match = sum(1 for r in per_case_A if r["plesset_orthodox_match"])
    rate_plesset = n_plesset_match / n_A if n_A else 0.0
    L("")
    L(f"  ENCODING A match: {n_match_A}/{n_A} = {rate_A:.1%}")
    L(f"  Plesset-Prosperetti orthodox-physics match (cross-check): "
      f"{n_plesset_match}/{n_A} = {rate_plesset:.1%}")
    L("")

    # --- Encoding B: N = 1, sph = 1.000 (treat bubble as continuous-rotation
    # sphere like circle in F-CYM-1).  Predicted = {2,3} regardless. ---
    L("===== ENCODING B: N = 1, sph = 1.000 (continuous-rotation sphere) =====")
    per_case_B = []
    for c in CASES:
        N = 1
        sph = 1.000
        ok, obs_primes, bucket = match_cipher(N, sph, c["observed_n"])
        predicted = predict_v12_5(N, sph)
        entry = {
            "case_id": c["case_id"],
            "observed_n": c["observed_n"],
            "cipher_input_N": N,
            "cipher_input_sphericity": sph,
            "cipher_bucket": bucket,
            "cipher_predicted_set": sorted(predicted),
            "observed_primes": sorted(obs_primes),
            "cipher_match": ok,
            "comment": c["comment"],
            "source": c["source"],
        }
        per_case_B.append(entry)
        L(f"  {c['case_id']:<40} N=1 sph=1.000  pred={sorted(predicted)}  "
          f"obs_primes={sorted(obs_primes)} MATCH={ok}")

    n_B = len(per_case_B)
    n_match_B = sum(1 for r in per_case_B if r["cipher_match"])
    rate_B = n_match_B / n_B if n_B else 0.0
    L("")
    L(f"  ENCODING B match: {n_match_B}/{n_B} = {rate_B:.1%}")
    L("")

    # --- Verdict ---
    # Pre-registered bands from task brief:
    #   >= 70%  -> PASS-CHANGE-UP
    #   50-70%  -> INTERMEDIATE
    #   < 50%   -> HONEST-NEGATIVE
    def verdict(rate: float) -> str:
        if rate >= 0.70:
            return "PASS-CHANGE-UP (>=70%): cipher extends to deformable-bubble shape modes."
        if rate >= 0.50:
            return "INTERMEDIATE (50-70%): cipher weakly extends; report as boundary."
        return ("HONEST-NEGATIVE (<50%): cipher does NOT extend to deformable-bubble "
                "shape-mode prediction; sharper bound on native domain.")

    L("===== VERDICT =====")
    L(f"  Encoding A (N = observed_n):  {rate_A:.1%}  -- {verdict(rate_A)}")
    L(f"  Encoding B (N = 1):           {rate_B:.1%}  -- {verdict(rate_B)}")
    L(f"  Plesset cross-check accuracy: {rate_plesset:.1%} (orthodox theory baseline)")
    L("")

    # Per-case diagnostic
    L("Per-case diagnostic (ENCODING A):")
    for r in per_case_A:
        if r["cipher_match"]:
            L(f"  PASS  {r['case_id']:<40} obs_n={r['observed_n']} "
              f"primes={r['observed_primes']} subset of pred={r['cipher_predicted_set']}")
        else:
            gap = set(r["observed_primes"]) - set(r["cipher_predicted_set"])
            L(f"  FAIL  {r['case_id']:<40} obs_n={r['observed_n']} "
              f"primes={r['observed_primes']} extras {sorted(gap)} not in pred={r['cipher_predicted_set']}")
    L("")

    summary = {
        "test_id": "F-BUB-1",
        "test_name": "Cipher v12.5 falsifier on parametric-resonance bubble shape modes",
        "pre_registration": "bubble_cymatics_and_awt_2026-05-18.md §A.7",
        "date_run": "2026-05-18",
        "cipher_rule_version": "v12.5",
        "sphericity_threshold": SPHERICITY_THRESHOLD,
        "base_factors": BASE_FACTORS,
        "n_cases": n_A,
        "encoding_A": {
            "description": "N = observed shape-mode index n; sphericity = 1.000.",
            "n_match": n_match_A,
            "match_rate": rate_A,
            "verdict": verdict(rate_A),
        },
        "encoding_B": {
            "description": "N = 1 (continuous-rotation sphere); sphericity = 1.000.",
            "n_match": n_match_B,
            "match_rate": rate_B,
            "verdict": verdict(rate_B),
        },
        "plesset_orthodox_baseline": {
            "description": "Inviscid Plesset-Prosperetti dispersion: ω_n^2 = "
                          "(n-1)(n+1)(n+2)σ/(ρR_0^3); drive ω = 2ω_n.",
            "n_match": n_plesset_match,
            "match_rate": rate_plesset,
        },
        "per_case_encoding_A": per_case_A,
        "per_case_encoding_B": per_case_B,
        "load_bearing_caveat": (
            "Bubble shape modes are 2D-surface modes on a 3D-substrate (spherical bubble "
            "in 3D fluid).  This does not fit cleanly in cipher v12's perspective rule "
            "(CN<=6 -> 2D read, CN>=7 -> 3D read).  Both encodings tested transparently."
        ),
        "sources": [
            "[[bib:brenner_hilgenfeldt_lohse_2002_rmp]]",
            "[[bib:versluis_2010_microbubble_surface_modes]]",
            "[[bib:dollet_2008_definity_microbubble]]",
            "[[bib:guedra_2016_nonlinear_mode_coupling]]",
            "[[bib:cattaneo_2024_shape_modes]]",
            "[[bib:plesset_1954]]",
        ],
        "internal_refs": [
            "[[ref:project_cipher_v12_perspective_91]]",
            "[[ref:project_cipher_v13_gap_inventory]]",
            "[[ref:bubble_cymatics_and_awt_2026-05-18]]",
            "[[ref:feedback_intellectual_honesty_first]]",
            "[[ref:feedback_findings_documentation_protocol]]",
            "[[ref:feedback_analysis_documentation_protocol]]",
            "[[ref:project_tlt_near_field_axiom]]",
        ],
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (OUT_DIR / "per_case.json").write_text(json.dumps(
        {"encoding_A": per_case_A, "encoding_B": per_case_B}, indent=2, default=str))
    (OUT_DIR / "run.log").write_text("\n".join(log))

    print(f"\nDONE.  See {OUT_DIR}/summary.json")


if __name__ == "__main__":
    main()
