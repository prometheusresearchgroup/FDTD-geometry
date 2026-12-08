#!/usr/bin/env python3
"""
R-14: K-nacci Wilsonian RG-flow symbolic derivation.

Per `physics/knacci_rg_flow.md` (pre-registered description), this script:
  1. Constructs K-nacci companion matrix for K in {2, 3, 5, 8, 13, 21, 34}.
  2. Extracts dominant + subdominant eigenvalues symbolically (where possible)
     and numerically (mpmath, 50-digit precision).
  3. Computes spiral pitch ln(tau_K) / (2 pi) per K.
  4. Defines block-spin Wilson RG transformation B on the K-nacci ladder.
  5. Computes RG fixed-point scaling factor.
  6. Writes JSON output for downstream R-12 metric formalization.

NO FDTD compute. Pure symbolic / numerical math.
"""

import json
import math
from pathlib import Path

import sympy as sp
import mpmath as mp


PHYSICS_DIR = Path(__file__).parent
OUTPUT_JSON = PHYSICS_DIR / 'knacci_rg_flow_results.json'


def knacci_companion_matrix_symbolic(K):
    """K x K companion matrix for K-nacci recurrence.

    Top row all 1s; below: identity-shift for K-1 rows. Eigenvalue
    equation: lambda^K = lambda^(K-1) + ... + 1, equivalently
    lambda^K - sum(lambda^i for i in 0..K-1) = 0.
    """
    M = sp.zeros(K, K)
    for j in range(K):
        M[0, j] = 1
    for i in range(1, K):
        M[i, i - 1] = 1
    return M


def char_poly(K):
    """Characteristic polynomial: lambda^K - sum(lambda^i for i=0..K-1)."""
    x = sp.symbols('x')
    return x ** K - sum(x ** i for i in range(K))


def dominant_eigenvalue_numerical(K, dps=50):
    """Compute the K-nacci constant tau_K via mpmath to dps digits."""
    mp.mp.dps = dps
    coeffs = [-1] * K + [1]  # x^K - x^(K-1) - ... - x - 1, coeffs descending
    coeffs[0] = 1  # x^K coefficient
    coeffs[-1] = -1  # constant term
    # Actually: x^K - x^(K-1) - x^(K-2) - ... - x - 1
    # Coeffs from highest to lowest: 1, -1, -1, ..., -1
    coeffs = [1] + [-1] * K
    roots = mp.polyroots(coeffs, maxsteps=200, extraprec=200)
    real_roots = [r for r in roots if abs(mp.im(r)) < mp.mpf('1e-30')]
    real_positive = [mp.re(r) for r in real_roots if mp.re(r) > 0]
    if not real_positive:
        raise ValueError(f"No positive real root found for K={K}")
    return max(real_positive)


def all_eigenvalues_numerical(K, dps=50):
    """Return all K roots of the K-nacci characteristic polynomial."""
    mp.mp.dps = dps
    coeffs = [1] + [-1] * K
    return mp.polyroots(coeffs, maxsteps=200, extraprec=200)


def spiral_pitch(tau_K):
    """Logarithmic spiral pitch: angular advance per radial e-fold.

    For r(theta) = r_0 * tau^(theta / (2 pi)),
    one revolution multiplies r by tau, so pitch = ln(tau) / (2 pi).
    """
    return mp.log(tau_K) / (2 * mp.pi)


def block_spin_wilson_K2(n_iter=200):
    """Wilson RG block-spin for K=2 (Fibonacci recurrence).

    Block-spin B aggregates 2 consecutive states into 1:
      (x_n, x_{n-1}) -> x_n + x_{n-1} (Kadanoff's prescription for K=2)

    Starting from a random nonzero vector, applying B many times,
    the ratio x_{n+1} / x_n should converge to phi = tau_2.
    """
    mp.mp.dps = 50
    a, b = mp.mpf('1.0'), mp.mpf('1.0')
    history = []
    for i in range(n_iter):
        a, b = a + b, a
        if b > 0:
            history.append(a / b)
    return history[-1], history


def block_spin_wilson_general(K, n_iter=200):
    """Wilson RG block-spin for general K-arity.

    State vector of size K; recurrence advances by 1 step (top entry
    becomes sum of all entries; rest shifts down). After K applications,
    state has been block-spin-coarse-grained by factor K. We track the
    convergence of x_{n+1} / x_n to tau_K.
    """
    mp.mp.dps = 50
    state = [mp.mpf('1.0')] * K
    history = []
    for i in range(n_iter):
        new_top = sum(state)
        state = [new_top] + state[:-1]
        if state[1] > 0:
            history.append(state[0] / state[1])
    return history[-1], history


def derive_for_K(K, dps=50):
    """Run the full derivation for one K value."""
    result = {'K': K}

    # 1. Companion matrix (symbolic; may be huge for large K)
    M_sym = knacci_companion_matrix_symbolic(K)
    result['companion_matrix_shape'] = list(M_sym.shape)

    # 2. Characteristic polynomial
    p = char_poly(K)
    result['characteristic_polynomial'] = str(p)

    # 3. Dominant eigenvalue numerical
    tau_K = dominant_eigenvalue_numerical(K, dps=dps)
    result['tau_K'] = mp.nstr(tau_K, 16)
    result['tau_K_50dps'] = mp.nstr(tau_K, 50)

    # 4. All eigenvalues
    all_eigs = all_eigenvalues_numerical(K, dps=dps)
    result['all_eigenvalues'] = [
        {'re': mp.nstr(mp.re(e), 16), 'im': mp.nstr(mp.im(e), 16),
         'abs': mp.nstr(abs(e), 16)}
        for e in all_eigs
    ]

    # 5. Spiral pitch
    pitch = spiral_pitch(tau_K)
    result['spiral_pitch_rad_per_rev'] = mp.nstr(pitch, 16)
    result['spiral_pitch_50dps'] = mp.nstr(pitch, 50)

    # 6. Wilson block-spin convergence
    final, history = block_spin_wilson_general(K, n_iter=300)
    result['block_spin_final_ratio'] = mp.nstr(final, 16)
    result['block_spin_converges_to_tau'] = bool(
        abs(final - tau_K) < mp.mpf('1e-30')
    )
    result['block_spin_residual'] = mp.nstr(abs(final - tau_K), 16)

    return result


def main():
    mp.mp.dps = 50
    K_values = [2, 3, 5, 8, 13, 21, 34]
    results = {'K_values': K_values, 'per_K': {}}

    print("R-14 K-nacci RG-flow symbolic derivation")
    print("=" * 60)
    for K in K_values:
        print(f"\nK={K}: deriving...")
        r = derive_for_K(K, dps=50)
        results['per_K'][str(K)] = r
        print(f"  tau_{K}   = {r['tau_K']}")
        print(f"  pitch    = {r['spiral_pitch_rad_per_rev']} rad/rev")
        print(f"  Wilson converges to tau? "
              f"{r['block_spin_converges_to_tau']} "
              f"(residual={r['block_spin_residual']})")

    # Cross-check: pitch should monotone increase with K, approaching ln(2)/(2pi)
    limit_pitch = mp.log(2) / (2 * mp.pi)
    results['limit_pitch_K_infty'] = mp.nstr(limit_pitch, 16)
    print(f"\nLimit pitch as K -> infinity: {mp.nstr(limit_pitch, 16)} "
          f"rad/rev = ln(2)/(2 pi)")

    # P5 cross-check: pitch jump K=2 -> K=3
    pitch_2 = mp.log(dominant_eigenvalue_numerical(2)) / (2 * mp.pi)
    pitch_3 = mp.log(dominant_eigenvalue_numerical(3)) / (2 * mp.pi)
    results['P5_pitch_jump_K2_to_K3'] = {
        'pitch_K2': mp.nstr(pitch_2, 16),
        'pitch_K3': mp.nstr(pitch_3, 16),
        'ratio': mp.nstr(pitch_3 / pitch_2, 16),
    }
    print(f"\nP5: pitch K=2->K=3 ratio = "
          f"{results['P5_pitch_jump_K2_to_K3']['ratio']} "
          f"(predicted 1.266)")

    # P7 cross-check: spiral coupling rule angles
    # For two cavities with f_A, f_B on the K=2 spiral:
    # Delta theta = 2 pi log_tau(f_B / f_A)
    # Coupling pairs at Delta theta = 0 (mod 2 pi): f_B = f_A * tau^n for integer n
    results['P7_resonant_frequency_ratios_K2'] = [
        mp.nstr(dominant_eigenvalue_numerical(2) ** n, 6)
        for n in [-2, -1, 0, 1, 2]
    ]
    print(f"\nP7: resonant freq ratios on K=2 spiral "
          f"(f_B/f_A multiples of tau_2^n for n=-2..2):")
    for n, r in zip([-2, -1, 0, 1, 2],
                    results['P7_resonant_frequency_ratios_K2']):
        print(f"  n={n:+d}: ratio = {r}")

    OUTPUT_JSON.write_text(json.dumps(results, indent=2))
    print(f"\nWrote {OUTPUT_JSON}")


if __name__ == '__main__':
    main()
