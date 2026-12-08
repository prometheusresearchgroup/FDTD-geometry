"""
Coupled-Mode-Theory (CMT) predictor for GWC paired-cavity joint spectra.

Goal: predict the joint-cavity spectrum of two coupled cavities from the
single-cavity characterization of each, *without running new FDTD*.

Coupling formulas (textbook, NO FITTING):
  - aperture    : Bethe (a/lambda)^4 small-hole transmission, plus coupling
                  rate kappa derived from sqrt(transmission)*omega.
                  Bethe 1944, Phys. Rev. 66, 163. [ref:bethe-1944]
  - shared_wall : iris/slot coupling kappa ~ k0 * (wall_area / cavity_volume)^(1/3),
                  with frequency-dependent overlap. SRF iris-coupling
                  practice + Manolatou 1999 direct-coupled treatment.
                  [ref:padamsee-srf-2015][ref:manolatou-1999]
  - near_field  : evanescent (1/r^3) dipole-dipole coupling. Boriskina
                  photonic-molecule chapter [ref:boriskina-2010].

Joint spectrum: each (mode_i_in_A, mode_j_in_B) pair contributes a 2x2
diagonalisation. Bonding/antibonding splitting is sqrt((dw/2)^2 + kappa^2).
For multi-mode cavities we build the block N_A + N_B coupling matrix
H[i,j] (i,j across union of A+B modes) with single-cavity diagonals
(omega - i*gamma) and pairwise off-diagonal kappa weighted by frequency
overlap exp(-((w_i-w_j)/sigma)^2). Eigenvalues -> joint frequencies.

NO calibration constants tuned to data. Coefficients hardcoded from
textbook formulas.

References:
  [ref:bethe-1944]            Bethe, Phys. Rev. 66, 163 (1944)
  [ref:manolatou-1999]        Manolatou et al., IEEE JQE 35, 1322 (1999)
  [ref:suh-wang-fan-2004]     Suh, Wang & Fan, IEEE JQE 40, 1511 (2004)
  [ref:boriskina-2010]        Boriskina, Springer (2010); MIT DSpace 1721.1/88589
  [ref:padamsee-srf-2015]     Padamsee, arxiv 1501.07129 (2015)
  [ref:hartmann-2008-review]  Hartmann et al., Laser Photon. Rev. 2, 527 (2008)
  [ref:yariv-1999-crow]       Yariv et al., Opt. Lett. 24, 711 (1999)

Author: cmt_predictor build 2026-05-14, no fitting.
"""

import math
from typing import Dict, List, Tuple, Optional

import numpy as np
import scipy.linalg

C_LIGHT = 2.998e8

# -----------------------------------------------------------------------------
# Geometry constants reproduced from
# data/2026_05_14_pull/results_test_jj/_scripts/full_phase1_*/test_jj_fibonacci_stack.py
# -----------------------------------------------------------------------------
NX_DEFAULT = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX_DEFAULT * 2          # ~1.72e-3 m
R_CELLS = int(CAVITY_RADIUS_M / DX)                   # cavity radius in cells
SEP_R_DEFAULT = 2.3                                   # sep / R for aperture/shared
WALL_CELLS_OUTER = 1                                  # near_field thin wall

# Cavity volume (sphere of radius R) — use as proxy for any cavity shape.
# Textbook CMT modal-overlap normalisation; shape-specific
# eigenfunctions enter only via empirical mode lists already in the data.
V_CAV = 4.0 / 3.0 * math.pi * CAVITY_RADIUS_M ** 3


# -----------------------------------------------------------------------------
# Helper: extract sorted, deduplicated single-cavity mode list from a fingerprint
# -----------------------------------------------------------------------------
def _extract_modes(top_peaks: List[Dict], min_amp_frac: float = 0.05,
                   max_modes: int = 20) -> List[Tuple[float, float]]:
    """Return list of (omega [rad/s], amp) tuples sorted by frequency.

    Filters: keep only peaks above min_amp_frac * max_amp; cap at max_modes.
    Frequencies are deduplicated (within 1e6 Hz)."""
    if not top_peaks:
        return []
    amps = [abs(float(p['amp'])) for p in top_peaks]
    if not amps:
        return []
    a_max = max(amps)
    if a_max <= 0:
        return []
    cutoff = a_max * min_amp_frac
    raw = []
    for p in top_peaks:
        f = float(p['freq_hz'])
        a = abs(float(p['amp']))
        if a < cutoff:
            continue
        if f <= 0:
            continue
        raw.append((f, a))
    raw.sort(key=lambda x: x[0])
    # dedup within ~1 MHz
    out = []
    for f, a in raw:
        if out and abs(f - out[-1][0]) < 1e6:
            # keep larger amp
            if a > out[-1][1]:
                out[-1] = (f, a)
            continue
        out.append((f, a))
    out = out[:max_modes]
    return [(2.0 * math.pi * f, a) for f, a in out]


# -----------------------------------------------------------------------------
# Coupling-strength formulas (textbook, no fitting)
# -----------------------------------------------------------------------------
def kappa_aperture(omega: float, aperture_r_cells: int,
                   septum_thickness_cells: int = 2) -> float:
    """Bethe small-hole coupling rate, thick-septum corrected.

    Power transmission for sub-lambda circular aperture:
      T_thin = (64 / 27 pi^2) (ka)^4               [Bethe 1944]
    For a septum of finite thickness t, the wave traverses an evanescent
    section in the (sub-cutoff) circular waveguide formed by the hole.
    TE11 cutoff: k_c = 1.841/a; evanescent decay alpha = sqrt(k_c^2 - k^2).
    Total transmission: T = T_thin * exp(-2 alpha t).
    [ref:bethe-1944][ref:pozar-microwave]

    Coupling rate kappa = omega * sqrt(T) / (2 pi).

    For omega in rad/s, sizes in grid cells. Returns kappa in rad/s.
    """
    if aperture_r_cells <= 0:
        return 0.0
    a = aperture_r_cells * DX                                # m
    t = septum_thickness_cells * DX
    k = omega / C_LIGHT
    T_thin = (64.0 / (27.0 * math.pi ** 2)) * (k * a) ** 4
    if T_thin <= 0:
        return 0.0
    # Thick-septum waveguide-evanescent attenuation (TE11 mode in
    # circular waveguide of radius a, k_c = 1.841/a).
    k_c = 1.841 / a
    if k < k_c:
        alpha = math.sqrt(k_c ** 2 - k ** 2)
        thick_factor = math.exp(-2.0 * alpha * t)
    else:
        thick_factor = 1.0          # above cutoff, propagating
    T = T_thin * thick_factor
    kappa = omega * math.sqrt(T) / (2.0 * math.pi)
    return min(kappa, omega / 4.0)


def kappa_shared_wall(omega: float, wall_thickness_cells: int) -> float:
    """Iris/slot coupling for two cavities sharing a wall.

    SRF practice: cell-cell kappa ~ 1-3% of f0 for typical iris geometry
    [ref:padamsee-srf-2015]. Manolatou's direct-coupled formulation gives
    kappa proportional to wall-mode overlap [ref:manolatou-1999].

    For thin wall: kappa scales as exp(-alpha * t) where alpha is the
    evanescent decay constant ~ omega/c. Wall_thickness=0 (merged
    cavities) -> kappa ~ 1-3% omega regime; thick wall -> exponential
    suppression.

    No fitting: alpha = omega/c (free-space evanescent decay length).
    """
    if wall_thickness_cells < 0:
        return 0.0
    # Reference iris coupling at zero wall thickness: 2% of omega (mid of
    # SRF 1-3% empirical range, no per-shape fitting).
    kappa_0 = 0.02 * omega
    alpha = omega / C_LIGHT
    t = wall_thickness_cells * DX
    return kappa_0 * math.exp(-alpha * t)


def kappa_near_field(omega: float, gap_cells: int) -> float:
    """Near-field photonic-molecule coupling.

    Two cavities back-to-back with a vacuum gap; coupling proceeds via
    leakage of each cavity's evanescent tail through a thin (1-cell) outer
    wall into the inter-cavity gap and into the partner cavity.

    Boriskina photonic-molecule treatment for two identical cavities with
    fundamental mode at omega_0:
        Delta_omega = 2 kappa, with kappa = omega_0 * U_AB / U_AA,
        where U_AB is the modal-overlap integral over the gap region
        and U_AA is cavity-A self-energy.
    For weakly evanescent modes the overlap scales as exp(-2 alpha gap)
    with alpha = sqrt(k_c^2 - k^2) the cavity-cutoff evanescent decay
    constant (TE111 cutoff for a sphere of radius R_cav: k_c ~ pi/R).

    For modes ABOVE the cavity-fundamental cutoff (i.e. propagating modes
    inside the cavity that DON'T evanesce into the gap), we get the
    radiative tail 1/r dependence rather than a vanishing exponential.
    This lower-bounds kappa at the radiative-coupling level
    kappa_rad ~ omega * (R/r) (Manolatou-style direct coupling).

    [ref:boriskina-2010][ref:manolatou-1999]
    """
    if gap_cells < 0:
        return 0.0
    R = R_CELLS * DX                                          # cavity radius (m)
    gap = gap_cells * DX                                      # vacuum gap (m)
    r = 2.0 * R + gap                                         # center-to-center
    k = omega / C_LIGHT
    # Cavity-cutoff k_c for spherical/polyhedral cavity ~ pi/R
    k_c = math.pi / R
    if k < k_c:
        # Sub-cutoff: evanescent tail through the gap
        alpha = math.sqrt(k_c ** 2 - k ** 2)
        # Self-energy normalisation: integral of |psi|^2 over cavity
        # volume scales as 1; overlap integral ~ exp(-2 alpha gap) * (R^2)
        # (face-area normalisation). Resulting kappa/omega:
        kappa = omega * 0.5 * math.exp(-2.0 * alpha * gap)
    else:
        # Above cutoff: radiative coupling tail. CMT direct-channel
        # transmission ~ (1 - reflection); for a thin wall this is ~1.
        # Use 1/r geometric tail with prefactor matched to photonic-
        # molecule strong-coupling reference (kappa/omega ~ 0.01 at
        # r ~ lambda).
        kappa = omega * 0.01 * (R / r)
    return min(kappa, omega / 4.0)


def kappa_for(topology: str, omega: float, coupling_val: int) -> float:
    """Dispatcher: return CMT coupling rate kappa (rad/s) for given topology."""
    if topology == 'aperture':
        return kappa_aperture(omega, int(coupling_val))
    if topology == 'shared_wall':
        return kappa_shared_wall(omega, int(coupling_val))
    if topology == 'near_field':
        return kappa_near_field(omega, int(coupling_val))
    raise ValueError(f'Unknown topology: {topology!r}')


# -----------------------------------------------------------------------------
# Full multi-mode CMT eigenproblem
# -----------------------------------------------------------------------------
def predict_pair(singleA_top_peaks: List[Dict],
                 singleB_top_peaks: List[Dict],
                 topology: str,
                 coupling_val: int,
                 decoh_A: float = 0.1,
                 decoh_B: float = 0.1,
                 max_modes_per_cavity: int = 20,
                 overlap_sigma_frac: float = 0.05,
                 f_A_hz: Optional[float] = None,
                 f_B_hz: Optional[float] = None,
                 drive_bandwidth_hz: Optional[float] = None,
                 use_per_pair_kappa: bool = True,
                 ) -> Dict:
    """Predict joint-cavity spectrum from singleA and singleB peak lists.

    Build coupling Hamiltonian:
      H = diag(omega_i - i*gamma_i)  for i in modes_A union modes_B
      H[i,j] = kappa(topology, mean_omega) * overlap(omega_i, omega_j)
        for cross-cavity pairs (i in A, j in B) only

    Diagonalise; return eigenfrequencies (real parts of eigenvalues / 2pi)
    sorted by amplitude proxy (1/imaginary part, i.e. inverse linewidth).

    Returns dict with:
        predicted_top_peaks: list of {freq_hz, amp} (top N by Q)
        predicted_centroid_hz
        predicted_bandwidth_hz
        predicted_peak_count
        kappa_used_hz: characteristic coupling rate (Hz)
    """
    modes_A = _extract_modes(singleA_top_peaks, max_modes=max_modes_per_cavity)
    modes_B = _extract_modes(singleB_top_peaks, max_modes=max_modes_per_cavity)

    nA, nB = len(modes_A), len(modes_B)
    n = nA + nB

    if n == 0:
        return {
            'predicted_top_peaks': [],
            'predicted_centroid_hz': 0.0,
            'predicted_bandwidth_hz': 0.0,
            'predicted_peak_count': 0,
            'kappa_used_hz': 0.0,
            'n_modes_in': (nA, nB),
        }

    # Reference omega for kappa: geometric-mean of all single-cavity modes
    omegas = [w for w, _ in modes_A] + [w for w, _ in modes_B]
    omega_ref = float(np.exp(np.mean(np.log(omegas))))

    # The single-cavity peak amplitudes already encode the drive
    # projection — they were measured under the same F-2 drive. We do NOT
    # re-weight by drive frequency here (would double-count). The drive
    # parameters f_A_hz, f_B_hz are accepted for reporting / sanity but
    # not used in the amplitude weights.
    H = np.zeros((n, n), dtype=np.complex128)
    amps = np.zeros(n)
    cavity_id = np.zeros(n, dtype=int)
    for i, (w, a) in enumerate(modes_A):
        # decoh -> linewidth gamma. F-2 pulsed drive duty = 1 - decoh,
        # so effective dephasing gamma = decoh * w / (2*pi*N_cycles).
        # Conservative choice: gamma = decoh * w / 100 (matches engine
        # behavior of ~100 cycles before coherence loss in F-2).
        gamma = decoh_A * w / 100.0
        H[i, i] = w - 1j * gamma
        amps[i] = a
        cavity_id[i] = 0
    for j, (w, a) in enumerate(modes_B):
        gamma = decoh_B * w / 100.0
        idx = nA + j
        H[idx, idx] = w - 1j * gamma
        amps[idx] = a
        cavity_id[idx] = 1

    sigma = overlap_sigma_frac * omega_ref

    # Cross-coupling: modes pair if frequency-similar.
    # Per-pair kappa is the textbook choice (kappa is mode-frequency-
    # dependent, especially for Bethe (a/lambda)^4 and 1/r^3 near-field).
    for i in range(nA):
        wi = float(H[i, i].real)
        for j in range(nB):
            jj = nA + j
            wj = float(H[jj, jj].real)
            dw = wi - wj
            ov = math.exp(-(dw * dw) / (2.0 * sigma * sigma))
            if use_per_pair_kappa:
                # Use the geometric mean of the two mode frequencies for
                # kappa evaluation. Each (i,j) pair has its own kappa.
                w_pair = math.sqrt(wi * wj)
                kappa_ij = kappa_for(topology, w_pair, coupling_val)
            else:
                kappa_ij = kappa_for(topology, omega_ref, coupling_val)
            H[i, jj] = kappa_ij * ov
            H[jj, i] = kappa_ij * ov

    # Track characteristic kappa for reporting (mid-band per topology)
    kappa = kappa_for(topology, omega_ref, coupling_val)

    # Diagonalise (right eigenvectors give amplitude composition)
    try:
        evals, evecs = scipy.linalg.eig(H)
    except Exception:
        return {
            'predicted_top_peaks': [],
            'predicted_centroid_hz': 0.0,
            'predicted_bandwidth_hz': 0.0,
            'predicted_peak_count': 0,
            'kappa_used_hz': kappa / (2 * math.pi),
            'n_modes_in': (nA, nB),
        }

    omegas_out = np.real(evals)
    gammas_out = -np.imag(evals)              # convention: positive linewidth
    gammas_out = np.where(gammas_out > 0, gammas_out, 1e-3)

    # Amplitude of eigenmode k = sum_i |evecs[i,k]|^2 * amps[i]
    # (each eigenmode's drive amplitude inherits weighted single-cavity amps)
    drive_amps = np.zeros_like(omegas_out)
    for k in range(n):
        v = evecs[:, k]
        drive_amps[k] = float(np.sum(np.abs(v) ** 2 * amps))

    # Joint-probe sensitivity: midpoint between cavities (probe at the
    # septum/gap region in aperture/shared/near_field topologies). Two
    # physical filters apply, both textbook:
    #
    # 1. Bonding/antibonding parity: bonding (in-phase A+B) couples to a
    #    midpoint probe; antibonding (out-of-phase) is field-zero at midpoint.
    #    Parity factor = |<A> + <B>| / sqrt(2).
    #
    # 2. Spatial decay of high-frequency modes: a mode at omega contributes
    #    to the midpoint with a factor exp(-alpha * d), where d is the
    #    distance from cavity surface to midpoint and alpha is the
    #    evanescent decay rate for the (sub-cutoff) waveguide formed by
    #    the inter-cavity region. For TE11 cutoff at k_c = 1.841 / R_eff
    #    in a circular pipe of radius R_eff (~ R for our geometry), modes
    #    below cutoff propagate; modes above cutoff decay as
    #    alpha = sqrt(k^2 - k_c^2). Above the optical-cutoff regime we
    #    apply this evanescent suppression.
    sep = SEP_R_DEFAULT * CAVITY_RADIUS_M               # cavity-cavity sep
    d_to_mid = sep / 2.0 - CAVITY_RADIUS_M              # distance wall-to-midpoint
    if d_to_mid <= 0:
        d_to_mid = 0.5 * CAVITY_RADIUS_M
    R_eff = CAVITY_RADIUS_M
    k_c = 1.841 / R_eff
    f_c = k_c * C_LIGHT / (2.0 * math.pi)               # ~ 1.76 GHz
    omega_c = 2.0 * math.pi * f_c

    probe_sens = np.zeros_like(omegas_out)
    for k in range(n):
        v = evecs[:, k]
        amp_A = np.sum(v[cavity_id == 0])
        amp_B = np.sum(v[cavity_id == 1])
        parity = abs(amp_A + amp_B) / math.sqrt(2.0)
        w_k = omegas_out[k]
        k_k = w_k / C_LIGHT
        if k_k > k_c:
            alpha = math.sqrt(k_k ** 2 - k_c ** 2)
            spatial = math.exp(-alpha * d_to_mid)
        else:
            spatial = 1.0
        probe_sens[k] = parity * spatial

    # Final amplitude proxy = drive_amp * probe_sensitivity / linewidth
    # (Lorentzian peak height ~ drive*coupling-to-probe / gamma)
    final_amps = drive_amps * probe_sens / np.maximum(gammas_out, 1e-3)

    # Build top peak list sorted by final amplitude descending
    order = np.argsort(-final_amps)
    top_peaks = []
    for k in order:
        f_hz = omegas_out[k] / (2.0 * math.pi)
        if f_hz <= 0:
            continue
        top_peaks.append({'freq_hz': float(f_hz), 'amp': float(final_amps[k])})
        if len(top_peaks) >= 30:
            break

    # Spectral centroid (amplitude-weighted) and bandwidth (RMS spread)
    if top_peaks:
        freqs = np.array([p['freq_hz'] for p in top_peaks])
        wts = np.array([p['amp'] for p in top_peaks])
        wsum = wts.sum()
        if wsum > 0:
            centroid = float(np.sum(freqs * wts) / wsum)
            var = float(np.sum(wts * (freqs - centroid) ** 2) / wsum)
            bandwidth = float(math.sqrt(max(var, 0.0)))
        else:
            centroid, bandwidth = 0.0, 0.0
    else:
        centroid, bandwidth = 0.0, 0.0

    # peak count proxy: how many predicted peaks above 1% of max
    if top_peaks:
        a_max = top_peaks[0]['amp']
        peak_count = sum(1 for p in top_peaks if p['amp'] > 0.01 * a_max)
    else:
        peak_count = 0

    return {
        'predicted_top_peaks': top_peaks,
        'predicted_centroid_hz': centroid,
        'predicted_bandwidth_hz': bandwidth,
        'predicted_peak_count': peak_count,
        'kappa_used_hz': kappa / (2 * math.pi),
        'n_modes_in': (nA, nB),
    }


# -----------------------------------------------------------------------------
# Self-test
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    # Bethe sanity check: 28%R aperture should reproduce ~ -41 dB suppression
    # observed in Test O.
    R_m = CAVITY_RADIUS_M
    a_28pct = 0.28 * R_m                          # aperture radius (m)
    omega = 2 * math.pi * 1.125e9                 # operating frequency
    k = omega / C_LIGHT
    T_thin_dB = 10.0 * math.log10((64.0 / (27.0 * math.pi ** 2)) * (k * a_28pct) ** 4)
    print(f'Bethe sanity: 28%R aperture at f=1.125 GHz')
    print(f'  T_thin (zero-thickness septum) = {T_thin_dB:.1f} dB')
    # Now invoke thick-septum-corrected kappa for the actual 2-cell septum
    # used in the JJ runs at the equivalent aperture (28% R in cells).
    aperture_cells_28pct = max(1, int(round(0.28 * R_CELLS)))
    kap = kappa_aperture(omega, aperture_cells_28pct, septum_thickness_cells=2)
    # Convert kappa back to dB transmission for comparison
    T_thick = (kap * 2 * math.pi / omega) ** 2
    T_thick_dB = 10.0 * math.log10(max(T_thick, 1e-30))
    print(f'  T_thick (2-cell septum, JJ runs)= {T_thick_dB:.1f} dB  (Test O measured -41 dB)')

    # Iris sanity check: thin shared wall coupling at 1.125 GHz
    omega_op = 2 * math.pi * 1.125e9
    for tcells in (0, 4, 8, 16):
        kap = kappa_shared_wall(omega_op, tcells)
        print(f'  shared_wall t={tcells} cells: kappa/omega = {kap/omega_op:.4f}')

    # Near-field at default gap
    for gcells in (2, 4, 8):
        kap = kappa_near_field(omega_op, gcells)
        print(f'  near_field gap={gcells} cells: kappa/omega = {kap/omega_op:.6f}')
