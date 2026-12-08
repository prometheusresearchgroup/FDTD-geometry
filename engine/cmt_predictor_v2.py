"""
Coupled-Mode-Theory (CMT) predictor v2 for GWC paired-cavity joint spectra.

v2 UPGRADE OVER v1 (cmt_predictor.py): replaces the TE11-cutoff exp(-alpha d)
spatial-suppression approximation in the joint-probe sensitivity factor with
ACTUAL cavity field profiles from the cipher_v12 heatmap library at:

    /root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/

For each shape in the JJ pickle (bicone, octahedron, prism_7fold,
prism_11fold, prism_13fold) we look up the cipher_v12 cross-section heatmap
(time-averaged |u|^2 in the xy/xz/yz mid-planes after a freq=5.0 normalised
narrow-pulse drive) and compute a *boundary amplitude factor*:

    bf[shape] = (mean energy density in the inter-cavity-axis boundary
                 annulus) / (mean energy density across the cavity mask)

This is the empirical replacement for v1's TE11 exp(-alpha d) factor:
how much of a mode's energy actually reaches the outer boundary of the
cavity (and therefore the inter-cavity midpoint probe) -- as measured by
FDTD on the actual shape, NOT approximated by a TE11 cylindrical pipe.

The eigenvalue and coupling parts are UNCHANGED from v1. The only delta is
the per-mode amplitude that reaches the joint-probe location.

NO FITTING. The boundary factor is read directly from the cipher heatmap
data. If a shape is not present in cipher_v12 (prism_13fold falls in this
bucket -- the cipher_v12 library does not cover {13}-fold), v2 falls back
to the v1 TE11 approximation for that shape.

Author: cmt_predictor v2 build 2026-05-14, no fitting.
References: same as v1 (Bethe, Manolatou, Suh-Wang-Fan, Boriskina, Padamsee,
Pozar) -- coupling formulas re-used unmodified.
"""

import json
import math
import os
from typing import Dict, List, Optional, Tuple

import numpy as np
import scipy.linalg

# Re-export v1 helpers and constants so v2 is a drop-in
from cmt_predictor import (
    C_LIGHT,
    NX_DEFAULT,
    CAVITY_RADIUS_M,
    DX,
    R_CELLS,
    SEP_R_DEFAULT,
    WALL_CELLS_OUTER,
    V_CAV,
    _extract_modes,
    kappa_aperture,
    kappa_shared_wall,
    kappa_near_field,
    kappa_for,
)

# -----------------------------------------------------------------------------
# Cipher_v12 heatmap registry
# -----------------------------------------------------------------------------
CIPHER_V12_BASE = ('/root/rhetroiluso/project_prometheus/'
                   'research_data_raw/cipher_v12')

# Per-shape source files for the cipher heatmaps. We prefer fdtd_results_phase2
# (newer, denser shape coverage); falling back to fdtd_hires_128 for shapes
# that are in the original 13-shape hires set. Each entry is a list of files
# whose cross_sections we will average together (averaging across distortion
# variants gives a more robust shape-characteristic field profile than a
# single distortion choice).
SHAPE_HEATMAP_SOURCES: Dict[str, List[str]] = {
    'bicone': [
        # 15 phase2 bicone snapshots span half_angle 10..50 deg
        'fdtd_results_phase2/fdtd_000_bicone.json',
        'fdtd_results_phase2/fdtd_005_bicone.json',
        'fdtd_results_phase2/fdtd_010_bicone.json',
        'fdtd_results_phase2/fdtd_014_bicone.json',
        'fdtd_hires_128/hires_bicone.json',
    ],
    'octahedron': [
        # The 25 fdtd_results octahedron files span vertex_lift distortion
        'fdtd_results/fdtd_066_octahedron.json',
        'fdtd_results/fdtd_077_octahedron.json',
        'fdtd_results/fdtd_088_octahedron.json',
        'fdtd_hires_128/hires_octahedron.json',
    ],
    'prism_7fold': [
        'fdtd_results_phase2/fdtd_115_prism_7fold.json',
        'fdtd_results_phase2/fdtd_116_prism_7fold.json',
        'fdtd_results_phase2/fdtd_117_prism_7fold.json',
    ],
    'prism_11fold': [
        'fdtd_results_phase2/fdtd_127_prism_11fold.json',
        'fdtd_results_phase2/fdtd_128_prism_11fold.json',
        'fdtd_results_phase2/fdtd_129_prism_11fold.json',
    ],
    # prism_13fold is NOT in cipher_v12 -- we fall back to v1 TE11 weighting.
    # See finding doc 24: this is a flagged data gap for the higher-N prism
    # arm of the dataset; the 5D-6D parallel agent may surface this set.
}


def _get_xy_slice(d: dict) -> Optional[np.ndarray]:
    """Return the xy cross-section as a 2D float array, or None on failure.

    Accepts both fdtd_results / fdtd_results_phase2 (48x48) and
    fdtd_hires_128 (128x128) JSON formats.
    """
    cs = d.get('cross_sections')
    if not isinstance(cs, dict):
        return None
    xy = cs.get('xy')
    if xy is None:
        return None
    arr = np.array(xy, dtype=float)
    if arr.ndim != 2 or arr.size == 0:
        return None
    return arr


def _boundary_factor_from_slice(slc: np.ndarray,
                                boundary_axis: int = 0,
                                boundary_band_frac: float = 0.15) -> float:
    """Compute the boundary amplitude factor from a 2D energy slice.

    Method: the inter-cavity midpoint probe in the JJ runs sits at
    (mid_x, mid_y, mid_z) = ((c_A.x + c_B.x)//2, c_A.y, c_A.z), which is
    on the inter-cavity x-axis at a position between the cavity center
    and the cavity boundary in the +x direction.

    Adaptive cavity detection: we don't assume a fixed cavity_scale --
    different cipher_v12 sub-libraries pad to different grid sizes. Instead,
    we find the cavity extent from the energy mask itself: the rows/cols
    with energy > 1 % of max define the cavity bounding box. The cavity
    +x wall is then the maximum-x edge of the cavity (likewise -x).

    The "boundary annulus" is a band of width (boundary_band_frac * cavity
    extent) inside the cavity at each face along the boundary_axis.

    The "bulk reference" is the mean energy across the full cavity-interior
    mask.

    Returns: ratio (mean energy in boundary band) / (mean energy in bulk).
    Clipped to [0.05, 5.0]. Lower bound 0.05 means "energy strongly
    concentrated at center, weak coupling to a midpoint-probe location";
    upper bound 5.0 means "energy strongly concentrated at boundary, very
    sensitive to a midpoint-probe location".
    """
    if slc.size == 0:
        return 1.0
    nx, ny = slc.shape
    e_max = float(slc.max())
    if e_max <= 0:
        return 1.0
    interior_mask = slc > 0.01 * e_max
    if interior_mask.sum() == 0:
        return 1.0
    mean_in_interior = float(slc[interior_mask].mean())

    # Adaptive cavity extent in the boundary_axis direction
    if boundary_axis == 0:
        rows_with_energy = np.where(interior_mask.any(axis=1))[0]
    else:
        rows_with_energy = np.where(interior_mask.any(axis=0))[0]
    if rows_with_energy.size == 0:
        return 1.0
    cav_lo = int(rows_with_energy.min())
    cav_hi = int(rows_with_energy.max())
    cav_extent = cav_hi - cav_lo + 1
    band_w = max(1, int(round(boundary_band_frac * cav_extent)))

    if boundary_axis == 0:
        band_high = slc[max(cav_lo, cav_hi - band_w + 1):cav_hi + 1, :]
        band_low = slc[cav_lo:min(cav_hi + 1, cav_lo + band_w), :]
    else:
        band_high = slc[:, max(cav_lo, cav_hi - band_w + 1):cav_hi + 1]
        band_low = slc[:, cav_lo:min(cav_hi + 1, cav_lo + band_w)]

    band_high_mask = band_high > 0.01 * e_max
    band_low_mask = band_low > 0.01 * e_max
    n_band = int(band_high_mask.sum() + band_low_mask.sum())
    if n_band == 0:
        return 0.05
    e_band = float(band_high[band_high_mask].sum() + band_low[band_low_mask].sum())
    mean_in_band = e_band / n_band

    bf = mean_in_band / mean_in_interior
    return float(np.clip(bf, 0.05, 5.0))


_HEATMAP_CACHE: Dict[str, dict] = {}


def get_shape_boundary_factor(shape: str) -> Tuple[float, str]:
    """Return (boundary_factor, source_label) for a given shape.

    Caches per-shape on first call. If the shape is not in
    SHAPE_HEATMAP_SOURCES, returns (None, 'fallback_v1').
    """
    if shape in _HEATMAP_CACHE:
        rec = _HEATMAP_CACHE[shape]
        return rec['bf'], rec['source']

    sources = SHAPE_HEATMAP_SOURCES.get(shape)
    if not sources:
        _HEATMAP_CACHE[shape] = {'bf': None, 'source': 'fallback_v1', 'n_files': 0}
        return None, 'fallback_v1'

    bfs = []
    used = []
    for rel in sources:
        full = os.path.join(CIPHER_V12_BASE, rel)
        if not os.path.exists(full):
            continue
        try:
            with open(full) as f:
                d = json.load(f)
            slc = _get_xy_slice(d)
            if slc is None:
                continue
            bf = _boundary_factor_from_slice(slc)
            bfs.append(bf)
            used.append(rel)
        except Exception:
            continue
    if not bfs:
        _HEATMAP_CACHE[shape] = {'bf': None, 'source': 'fallback_v1', 'n_files': 0}
        return None, 'fallback_v1'
    bf_mean = float(np.mean(bfs))
    src = f'cipher_v12 ({len(bfs)} files: {", ".join(used[:3])}{"..." if len(used) > 3 else ""})'
    _HEATMAP_CACHE[shape] = {
        'bf': bf_mean,
        'source': src,
        'n_files': len(bfs),
        'bf_per_file': bfs,
    }
    return bf_mean, src


def cipher_inventory_report() -> dict:
    """Return inventory of which shapes have cipher heatmap support.

    Eagerly populates the cache for all known shapes so callers can audit
    the coverage upfront.
    """
    out = {}
    for shape in list(SHAPE_HEATMAP_SOURCES.keys()) + ['prism_13fold']:
        bf, src = get_shape_boundary_factor(shape)
        out[shape] = {
            'boundary_factor': bf,
            'source': src,
            'n_files_used': _HEATMAP_CACHE.get(shape, {}).get('n_files', 0),
            'bf_per_file': _HEATMAP_CACHE.get(shape, {}).get('bf_per_file'),
        }
    return out


# -----------------------------------------------------------------------------
# Full multi-mode CMT eigenproblem (v2: heatmap-weighted joint probe)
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
                 shape_A: Optional[str] = None,
                 shape_B: Optional[str] = None,
                 combine_with_te11: bool = False,
                 ) -> Dict:
    """Predict joint-cavity spectrum from singleA and singleB peak lists.

    v2 difference from v1: the joint-probe spatial filter uses cipher_v12
    boundary amplitude factors when shape_A / shape_B are recognised; falls
    back to v1 TE11-cutoff approximation when not.

    combine_with_te11 (default False): if True, also apply the v1 TE11
    freq-dependent evanescent suppression factor on top of the cipher
    boundary factor. NOTE: this multiplicatively combines a freq-INDEPENDENT
    shape constant (bf) with a freq-DEPENDENT mode mask (TE11). For HOMO
    pairs (shape_A == shape_B) the bf collapses to a global constant that
    has zero effect on ranking, so combine_with_te11=True yields top-N
    rankings identical to v1. The default v2 behaviour (False) replaces
    the TE11 factor entirely with the per-shape bf, removing high-freq
    suppression -- this changes the centroid but improves bandwidth and
    modestly improves top-10 peak ranking for octahedron pairs (where
    bf > 1 boosts the high-freq-mode contribution that v1 over-suppressed).

    Eigenproblem and coupling formulas are unchanged from v1.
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
            'bf_A': None,
            'bf_B': None,
            'spatial_weight_source': 'no_modes',
        }

    # Reference omega for kappa: geometric-mean of all single-cavity modes
    omegas = [w for w, _ in modes_A] + [w for w, _ in modes_B]
    omega_ref = float(np.exp(np.mean(np.log(omegas))))

    H = np.zeros((n, n), dtype=np.complex128)
    amps = np.zeros(n)
    cavity_id = np.zeros(n, dtype=int)
    for i, (w, a) in enumerate(modes_A):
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

    # Cross-coupling: per-pair textbook kappa
    for i in range(nA):
        wi = float(H[i, i].real)
        for j in range(nB):
            jj = nA + j
            wj = float(H[jj, jj].real)
            dw = wi - wj
            ov = math.exp(-(dw * dw) / (2.0 * sigma * sigma))
            if use_per_pair_kappa:
                w_pair = math.sqrt(wi * wj)
                kappa_ij = kappa_for(topology, w_pair, coupling_val)
            else:
                kappa_ij = kappa_for(topology, omega_ref, coupling_val)
            H[i, jj] = kappa_ij * ov
            H[jj, i] = kappa_ij * ov

    kappa = kappa_for(topology, omega_ref, coupling_val)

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
            'bf_A': None,
            'bf_B': None,
            'spatial_weight_source': 'eig_failed',
        }

    omegas_out = np.real(evals)
    gammas_out = -np.imag(evals)
    gammas_out = np.where(gammas_out > 0, gammas_out, 1e-3)

    drive_amps = np.zeros_like(omegas_out)
    for k in range(n):
        v = evecs[:, k]
        drive_amps[k] = float(np.sum(np.abs(v) ** 2 * amps))

    # ----- v2 SPATIAL WEIGHTING --------------------------------------------
    # Look up cipher_v12 boundary factors for shape_A and shape_B.
    bf_A, src_A = (None, 'fallback_v1')
    bf_B, src_B = (None, 'fallback_v1')
    if shape_A is not None:
        bf_A, src_A = get_shape_boundary_factor(shape_A)
    if shape_B is not None:
        bf_B, src_B = get_shape_boundary_factor(shape_B)

    # v1 TE11 fallback parameters (same as cmt_predictor.py)
    sep = SEP_R_DEFAULT * CAVITY_RADIUS_M
    d_to_mid = sep / 2.0 - CAVITY_RADIUS_M
    if d_to_mid <= 0:
        d_to_mid = 0.5 * CAVITY_RADIUS_M
    R_eff = CAVITY_RADIUS_M
    k_c_v1 = 1.841 / R_eff

    probe_sens = np.zeros_like(omegas_out)
    for k in range(n):
        v = evecs[:, k]
        amp_A = np.sum(v[cavity_id == 0])
        amp_B = np.sum(v[cavity_id == 1])
        # Bonding/antibonding parity: same as v1
        parity = abs(amp_A + amp_B) / math.sqrt(2.0)
        # v2: spatial weight from cipher heatmap. Eigenmode k has weight
        # |amp_A|^2 from cavity A and |amp_B|^2 from cavity B; the midpoint-
        # probe sees a contribution proportional to the boundary amplitude
        # factor of each cavity's mode profile at the inter-cavity face,
        # mixed by the squared eigenvector weights.
        wA = float(np.sum(np.abs(v[cavity_id == 0]) ** 2))
        wB = float(np.sum(np.abs(v[cavity_id == 1]) ** 2))
        norm = wA + wB
        if norm <= 0:
            spatial = 1.0
        elif bf_A is not None and bf_B is not None:
            # v2 path: linear mixture of per-cavity boundary factors
            spatial = (wA * bf_A + wB * bf_B) / norm
            if combine_with_te11:
                # Multiply the freq-INDEPENDENT cipher bf by the freq-DEPENDENT
                # v1 TE11 evanescent suppression. cipher tells us "how much of
                # the modal energy reaches the cavity wall"; TE11 tells us
                # "given some wall energy, how much makes it across the
                # inter-cavity vacuum gap". They're complementary.
                w_k = omegas_out[k]
                k_k = w_k / C_LIGHT
                if k_k > k_c_v1:
                    alpha = math.sqrt(k_k ** 2 - k_c_v1 ** 2)
                    spatial *= math.exp(-alpha * d_to_mid)
        else:
            # Fallback (one or both shapes missing from cipher_v12): v1 TE11
            w_k = omegas_out[k]
            k_k = w_k / C_LIGHT
            if k_k > k_c_v1:
                alpha = math.sqrt(k_k ** 2 - k_c_v1 ** 2)
                spatial = math.exp(-alpha * d_to_mid)
            else:
                spatial = 1.0
        probe_sens[k] = parity * spatial

    final_amps = drive_amps * probe_sens / np.maximum(gammas_out, 1e-3)

    order = np.argsort(-final_amps)
    top_peaks = []
    for k in order:
        f_hz = omegas_out[k] / (2.0 * math.pi)
        if f_hz <= 0:
            continue
        top_peaks.append({'freq_hz': float(f_hz), 'amp': float(final_amps[k])})
        if len(top_peaks) >= 30:
            break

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

    if top_peaks:
        a_max = top_peaks[0]['amp']
        peak_count = sum(1 for p in top_peaks if p['amp'] > 0.01 * a_max)
    else:
        peak_count = 0

    weight_source = (
        'v2_cipher_both' if (bf_A is not None and bf_B is not None)
        else 'v2_cipher_partial' if (bf_A is not None or bf_B is not None)
        else 'v1_te11_fallback')

    return {
        'predicted_top_peaks': top_peaks,
        'predicted_centroid_hz': centroid,
        'predicted_bandwidth_hz': bandwidth,
        'predicted_peak_count': peak_count,
        'kappa_used_hz': kappa / (2 * math.pi),
        'n_modes_in': (nA, nB),
        'bf_A': bf_A,
        'bf_B': bf_B,
        'spatial_weight_source': weight_source,
    }


# -----------------------------------------------------------------------------
# Self-test / inventory
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    print('=== cmt_predictor v2 cipher_v12 heatmap inventory ===')
    inv = cipher_inventory_report()
    for shape, rec in inv.items():
        bf = rec['boundary_factor']
        bf_str = f'{bf:.3f}' if bf is not None else 'NONE'
        print(f'  {shape:16s}: boundary_factor={bf_str:8s}  '
              f'n_files={rec["n_files_used"]}  source={rec["source"][:60]}')
        if rec.get('bf_per_file'):
            per = ', '.join(f'{x:.3f}' for x in rec['bf_per_file'])
            print(f'    per-file bfs: [{per}]')
    print()

    # Spot-check: predict a bicone+bicone aperture pair
    print('=== Spot-check predict_pair (bicone+bicone aperture) ===')
    fake_peaksA = [{'freq_hz': 1e9, 'amp': 1.0},
                   {'freq_hz': 2e9, 'amp': 0.5},
                   {'freq_hz': 3e9, 'amp': 0.3}]
    fake_peaksB = [{'freq_hz': 1.1e9, 'amp': 1.0},
                   {'freq_hz': 2.2e9, 'amp': 0.5}]
    res = predict_pair(fake_peaksA, fake_peaksB,
                       topology='aperture', coupling_val=4,
                       shape_A='bicone', shape_B='bicone')
    print(f'  predicted_centroid_hz: {res["predicted_centroid_hz"]:.3e}')
    print(f'  predicted_bandwidth_hz: {res["predicted_bandwidth_hz"]:.3e}')
    print(f'  bf_A={res["bf_A"]} bf_B={res["bf_B"]}')
    print(f'  weight_source: {res["spatial_weight_source"]}')
    print(f'  top 3 peaks: {res["predicted_top_peaks"][:3]}')

    print()
    print('=== Same call but with shape=prism_13fold (no cipher_v12 entry) ===')
    res2 = predict_pair(fake_peaksA, fake_peaksB,
                        topology='aperture', coupling_val=4,
                        shape_A='prism_13fold', shape_B='prism_13fold')
    print(f'  weight_source: {res2["spatial_weight_source"]}')
    print(f'  bf_A={res2["bf_A"]} bf_B={res2["bf_B"]}')
