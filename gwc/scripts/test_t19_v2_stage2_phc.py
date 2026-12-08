"""T-19 v2 Stage 2 photonic-crystal-interior producer.

Pre-registered: see `tests/test_t19_v2_description.md` (Stage 2 method block +
2026-05-16 scope-expansion NOTE adding the hetero-PhC arm 2c + 2026-05-16
second scope-expansion NOTE adding K=3 to the K-drive set). Stage 1 verdict
PARTIAL (`findings/63_t19_v2_stage1_mode_selection.md`); Stage 1b polarization
analysis (finding 64) revealed K=3 is active at 44.4% either-pol prevalence
(up from 11.1% unpolarized in Stage 1), so K=3 is added to the previously
narrowed {K=2, K=8} set. K=5 remains excluded at 22.2% either-pol prevalence.

Scope:
  4 shapes (Cuboctahedron id=17, Pentagonal Bipyramid id=8, Icosahedron id=16,
            tetra_sp3_distorted id=584)
  x 3 K-drives (K=2, K=3, K=8) -- the K-bands active under polarization
                                  (Stage 1 K=2/K=8 = 55.6%; Stage 1b K=3 = 44.4%)
  x 3 chamber variants:
      2a  simple cavity (no PhC interior)
      2b  homogeneous hexagonal honeycomb PhC interior
      2c  heterogeneous PhC interior (cipher v12 picks 2-3 lattice constituents
          based on the shape's catalog harmonics)
  x 21 decoh [0.10 .. 0.50]
  = 756 configs at 128^3, 10000 timesteps (189 per shape, 252 per K-drive).
  ~11-23 min wallclock on BOX-1 8 workers (~7-15 s/config).

Sibling of test_t13_comprehensive_sweep.py and test_t18b_noise_drive.py. Reuses
their cavity-mask + probe convention. Adds:
  - PhC interior mask (additional conductor rods OR'd with cavity wall mask)
  - 3 photon entry-port drive points on outer shell vertices (apex + 2 equatorial)
  - Common bandlimited Gaussian noise drive (T-18B pattern) at F_TRUE +/- 10%
  - 8 sensor probes: 1 center + N <= 7 shell vertices

Engine: tpu_resim_engine_v2.EMFDTD3DMaterial (phase-preserving E + H probes,
finite-sigma). PhC rods are PEC cells; the v2 engine treats them via the v1-
compatible set_conductor path (sigma=1e7).

T-16 integration note: the standalone non_convex_cavity_builder.py is NOT
required for Stage 2 because (a) all 4 chosen shapes are CONVEX outer shells
and (b) the PhC interior is added as ADDITIONAL conductor cells inside a
convex cavity, not as a non-convex outer surface. The hex-lattice rod stamp
is a simple distance-to-line test, no Moller-Trumbore needed.

CLI:
  python test_t19_v2_stage2_phc.py --smoke
        # 1 config (Cuboctahedron K=2 2a decoh=0.30) ~ 7-15 s
  python test_t19_v2_stage2_phc.py --workers 8
        # full 756-config sweep
  python test_t19_v2_stage2_phc.py --shapes 17 --variants 2a,2b
        # subset
"""

import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tpu_resim_engine import (
    C_LIGHT,
    injection_pulsed_ft,
)
from tpu_resim_engine_v2 import EMFDTD3DMaterial as EMFDTD3D  # noqa: F401

try:
    from scipy.spatial import Delaunay
    from scipy.signal import butter, lfilter
except ImportError as e:
    raise SystemExit(
        "T-19 v2 Stage 2 requires scipy (Delaunay + signal.butter). Missing: "
        + repr(e))


# ============================================================================
# Scope: Stage 1 top-4 mode-swap winners (per finding 63)
# ============================================================================
# Per finding 63 Top-5 cavities by mode-swap prevalence:
#   1. Cuboctahedron id=17 (75%, harm {2,3}, sph 1.0)
#   2-4 tied at 50%: Icosahedron id=16, Heptagonal Prism id=18, tetra_sp3 id=584
#   plus user-locked default: Pentagonal Bipyramid id=8 (25%, the architecture
#   doc-05 default v1 outer shell anchor; retained for P6 matched-shape compare)
#
# Selected 4: 17, 16, 584, 8 (drops Heptagonal Prism to keep the doc-05 default).
PILOT_SHAPE_IDS = [17, 16, 584, 8]

# K-band scope per user direction 2026-05-16: {K=2, K=3, K=8}. Initial narrowing
# kept only K=2 and K=8 (Stage 1 unpolarized mode-swap prevalence 55.6% each).
# Stage 1b polarization analysis (finding 64) revealed K=3 is active at 44.4%
# either-pol prevalence (up from 11.1% unpolarized), so K=3 is added back.
# K=5 remains excluded as still-passthrough at 22.2% either-pol prevalence.
# Label convention matches T-13 DRIVE_CONTEXTS (3D / 4D / 6D).
DRIVE_CONTEXTS = {
    "3D": {
        "drive_idx": 0,
        "K": 2,
        "ratio": 1.000,
        "note": "K=2 baseline (Stage 1 K=2 mode-swap prevalence 55.6%)",
    },
    "4D": {
        "drive_idx": 1,
        "K": 3,
        "ratio": 1.839286755214161,
        "note": "K=3 tau_3 tribonacci 16 digits (Stage 1b polarization prevalence 44.4%)",
    },
    "6D": {
        "drive_idx": 3,
        "K": 8,
        "ratio": 1.996031179735415,
        "note": "K=8 tau_8 octonacci 16 digits (Stage 1 K=8 prevalence 55.6%)",
    },
}

# Chamber variants
VARIANTS = ["2a", "2b", "2c"]

DECOH_STEPS = [round(0.10 + 0.02 * i, 2) for i in range(21)]
assert len(DECOH_STEPS) == 21


# ============================================================================
# Grid / cavity / drive constants (match T-13 / T-18B exactly)
# ============================================================================
NX = NY = NZ = 128
CAVITY_RADIUS_M = 0.05
DX = 2.2 * CAVITY_RADIUS_M / NX * 2
F_FUNDAMENTAL_HEURISTIC = C_LIGHT / (4 * CAVITY_RADIUS_M)
F_DISCOVERY_CENTER = 2.2 * F_FUNDAMENTAL_HEURISTIC  # per gotcha_c_over_4r_heuristic_wrong

N_STEPS = 10000  # T-18B Q caveat: >= 10000 to resolve mode-swap cleanly
TRANSIENT_SKIP = 1000
SAMPLE_EVERY = 2
N_DISCOVERY_STEPS = 800

# F_TRUE table (cipher_v12/cavity_eigenfrequencies.json) -- none of our 4
# shapes are tabulated, so F-discovery runs per shape.
F_TRUE_TABULATED_HZ = {
    "Octahedron":   3.0442e9,
    "octahedron":   3.0442e9,
    "bicone":       2.7993e9,
    "prism_7fold":  3.0442e9,
    "prism_11fold": 3.0442e9,
    "prism_13fold": 3.0092e9,
}

# Output dir
CIPHER_V12_ROOT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12"
)
OUTPUT_DIR_DEFAULT = os.path.join(CIPHER_V12_ROOT, "fdtd_results_t19_stage2")
DB_PATH_DEFAULT = (
    "/root/rhetroiluso/project_prometheus/research_data_raw/hpc_results/"
    "geometric_master_database_extended_v2.json"
)


# ============================================================================
# Cavity outer-shell mask (BYTE-IDENTICAL to T-13 / T-18B)
# ============================================================================

def make_cavity_mask(verts_raw, N=NX):
    if Delaunay is None:
        raise RuntimeError("scipy.spatial.Delaunay required")
    verts = np.asarray(verts_raw, dtype=float)
    if len(verts) < 4:
        return None, None, True
    norms = np.linalg.norm(verts, axis=1, keepdims=True)
    norms[norms < 1e-10] = 1.0
    verts_n = verts / norms.max() * 0.7
    centered = verts_n - verts_n.mean(axis=0)
    _, s, _ = np.linalg.svd(centered)
    coplanar = s[-1] < 1e-6
    try:
        if coplanar:
            rng = np.random.default_rng(42)
            verts_p = verts_n + rng.normal(0, 1e-3, verts_n.shape)
            d = Delaunay(verts_p)
        else:
            d = Delaunay(verts_n)
    except Exception:
        return None, None, coplanar
    axis = np.linspace(-1.0, 1.0, N, dtype=np.float32)
    X, Y, Z = np.meshgrid(axis, axis, axis, indexing='ij')
    pts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
    inside = d.find_simplex(pts) >= 0
    inner = inside.reshape(N, N, N)
    dilated = np.zeros_like(inner)
    dilated[1:, :, :] |= inner[:-1, :, :]
    dilated[:-1, :, :] |= inner[1:, :, :]
    dilated[:, 1:, :] |= inner[:, :-1, :]
    dilated[:, :-1, :] |= inner[:, 1:, :]
    dilated[:, :, 1:] |= inner[:, :, :-1]
    dilated[:, :, :-1] |= inner[:, :, 1:]
    wall = dilated & ~inner
    return inner, wall, coplanar


def vertex_grid_positions(verts_raw, N=NX):
    """T-13 vertex probe positions (interior, frac=0.85). Returns ix,iy,iz tuples."""
    verts = np.asarray(verts_raw, dtype=float)
    norms = np.linalg.norm(verts, axis=1)
    nmax = norms.max() if len(norms) else 1.0
    if nmax < 1e-10:
        nmax = 1.0
    frac = 0.85
    c = N // 2
    positions = []
    for v in verts:
        pos = v / nmax * (N // 2) * 0.7 * frac
        ix = int(c + pos[0])
        iy = int(c + pos[1])
        iz = int(c + pos[2])
        ix = max(1, min(N - 2, ix))
        iy = max(1, min(N - 2, iy))
        iz = max(1, min(N - 2, iz))
        positions.append((ix, iy, iz))
    return positions


def outer_shell_drive_ports(verts_raw, N=NX):
    """Pick 3 entry-port positions ON the OUTER shell (frac=1.0 = touches wall).

    Strategy per T-19 v2 method (Pentagonal Bipyramid pattern): pick the
    +z apex (largest +z component) and 2 equatorial vertices at ~144 deg.
    For shapes without a clean apex (e.g. Icosahedron), substitute 3 mutually-
    distant shell vertices.

    Returns list of 3 (ix, iy, iz) tuples that land on the cavity wall layer.
    """
    verts = np.asarray(verts_raw, dtype=float)
    if len(verts) == 0:
        c = N // 2
        return [(c, c, c)] * 3
    norms = np.linalg.norm(verts, axis=1)
    nmax = norms.max() if len(norms) else 1.0
    if nmax < 1e-10:
        nmax = 1.0
    frac = 0.95  # near outer shell but inside (drive injects into the cavity)
    c = N // 2

    # Find apex = vertex with largest |z|.
    z_vals = verts[:, 2]
    apex_idx = int(np.argmax(z_vals))

    # Equatorial: vertices closest to z=0 plane.
    z_abs = np.abs(z_vals - np.median(z_vals))
    equatorial_order = np.argsort(z_abs)
    # Avoid picking apex
    equatorial_order = [i for i in equatorial_order if i != apex_idx]

    # Among equatorial, pick 2 with max angular separation in xy
    if len(equatorial_order) >= 2:
        # Greedy: first pick is the most equatorial; second is the equatorial
        # vertex whose xy is farthest from the first
        eq1 = equatorial_order[0]
        eq1_xy = verts[eq1, :2]
        best, best_d = equatorial_order[1], -1.0
        for i in equatorial_order[1:]:
            d = np.linalg.norm(verts[i, :2] - eq1_xy)
            if d > best_d:
                best_d = d
                best = i
        eq2 = best
        picks = [apex_idx, eq1, eq2]
    else:
        # Fallback: 3 mutually-distant vertices (greedy farthest-point)
        picks = [apex_idx]
        remaining = [i for i in range(len(verts)) if i != apex_idx]
        while len(picks) < 3 and remaining:
            best, best_d = remaining[0], -1.0
            for r in remaining:
                d = min(np.linalg.norm(verts[r] - verts[p]) for p in picks)
                if d > best_d:
                    best_d = d
                    best = r
            picks.append(best)
            remaining.remove(best)
        while len(picks) < 3:
            picks.append(picks[-1])

    ports = []
    for idx in picks:
        v = verts[idx]
        pos = v / nmax * (N // 2) * 0.7 * frac
        ix = int(c + pos[0])
        iy = int(c + pos[1])
        iz = int(c + pos[2])
        ix = max(1, min(N - 2, ix))
        iy = max(1, min(N - 2, iy))
        iz = max(1, min(N - 2, iz))
        ports.append((ix, iy, iz))
    return ports


def probe_positions_8(verts_raw, inner_mask, N=NX):
    """8 sensor probes: 1 center + up to 7 vertex probes + hex-lattice fills.

    Per T-19 v2 method: 1 center, then up to 7 shell-vertex probes, then top
    up to 8 with hex-lattice center positions (inside the cavity, not on a
    PhC rod). For Stage 2 we don't strictly need "hex-lattice probes" because
    the probes are just diagnostic; we top up with grid-center radial offsets.
    """
    c = N // 2
    probes = [(c, c, c)]  # center

    vertex_probes = vertex_grid_positions(verts_raw, N=N)
    # Use up to 7 vertex probes
    for vp in vertex_probes[:7]:
        # Ensure inside cavity; if not, skip
        if inner_mask is not None and 0 <= vp[0] < N and 0 <= vp[1] < N and 0 <= vp[2] < N:
            if inner_mask[vp]:
                probes.append(vp)
        else:
            probes.append(vp)
        if len(probes) >= 8:
            break

    # Top up with radial offsets if needed
    fill_offsets = [
        (+8, 0, 0), (-8, 0, 0), (0, +8, 0), (0, -8, 0),
        (0, 0, +8), (0, 0, -8),
    ]
    for di, dj, dk in fill_offsets:
        if len(probes) >= 8:
            break
        p = (c + di, c + dj, c + dk)
        if inner_mask is None or inner_mask[p]:
            probes.append(p)

    while len(probes) < 8:
        probes.append((c, c, c))
    return probes[:8]


# ============================================================================
# PhC interior mask construction (the Stage 2 novelty)
# ============================================================================

def _build_hex_lattice_rod_mask(inner_mask, rod_radius_cells, pitch_cells,
                                axis='z', N=NX):
    """Add a hexagonal-honeycomb lattice of cylindrical PEC rods INSIDE the
    cavity inner mask. Rods run along `axis` (default z). Lattice constant
    `pitch_cells`, rod radius `rod_radius_cells`.

    Returns boolean (N,N,N) rod_mask True where a PhC rod cell sits.

    Hex lattice geometry: rod center positions in the xy plane form a
    hexagonal close-packed array with row spacing pitch * sqrt(3)/2 and
    column spacing pitch.
    """
    c = N // 2
    rod_mask = np.zeros((N, N, N), dtype=bool)

    pitch = float(pitch_cells)
    row_dy = pitch * np.sqrt(3.0) / 2.0
    # Determine row index range that fits in the cavity bounding box
    # (cavity radius in cells ~ 0.7 * N/2 = 0.35 * N = 44.8 for N=128)
    max_extent = int(0.4 * N)
    n_rows = int(2 * max_extent / row_dy) + 2

    # Coords for axis cross-section. We build rods along z; cross-section is
    # xy plane. For non-z axes, swap accordingly.
    if axis != 'z':
        # For Stage 2 we only need z-axis rods.
        raise NotImplementedError("only z-axis rods supported in Stage 2 v1")

    # 2D rasterize the cross-section, then broadcast along z.
    xy_mask_2d = np.zeros((N, N), dtype=bool)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    yy -= c
    xx -= c
    rod_r2 = (float(rod_radius_cells)) ** 2

    for row in range(-n_rows, n_rows + 1):
        cy = row * row_dy
        # Staggered offset for odd rows
        x_off = (pitch / 2.0) if (row % 2 != 0) else 0.0
        n_cols = int(2 * max_extent / pitch) + 2
        for col in range(-n_cols, n_cols + 1):
            cx = col * pitch + x_off
            if cx * cx + cy * cy > (max_extent * 1.2) ** 2:
                continue
            d2 = (xx - cx) ** 2 + (yy - cy) ** 2
            xy_mask_2d |= (d2 <= rod_r2)

    # Broadcast across z, but only where the cavity is open (inside inner_mask).
    rod_3d = np.broadcast_to(xy_mask_2d[:, :, None], (N, N, N))
    if inner_mask is not None:
        rod_mask = rod_3d & inner_mask
    else:
        rod_mask = rod_3d.copy()
    return rod_mask


def _build_hex_lattice_heterogeneous(inner_mask, rod_radii_cells, pitch_cells,
                                     N=NX):
    """Heterogeneous hex PhC: cycle through `rod_radii_cells` per row.

    rod_radii_cells: list of 2 or 3 radii. Each row of the hex lattice uses
    the next radius (cyclically). Models cipher v12's harmonic-set picking
    multiple lattice constituents per chamber.

    Pre-registered in T-19 v2 description NOTE (2026-05-16).
    """
    c = N // 2
    pitch = float(pitch_cells)
    row_dy = pitch * np.sqrt(3.0) / 2.0
    max_extent = int(0.4 * N)
    n_rows = int(2 * max_extent / row_dy) + 2

    xy_mask_2d = np.zeros((N, N), dtype=bool)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    yy -= c
    xx -= c

    K = len(rod_radii_cells)
    for row in range(-n_rows, n_rows + 1):
        rod_r = float(rod_radii_cells[row % K])
        rod_r2 = rod_r ** 2
        cy = row * row_dy
        x_off = (pitch / 2.0) if (row % 2 != 0) else 0.0
        n_cols = int(2 * max_extent / pitch) + 2
        for col in range(-n_cols, n_cols + 1):
            cx = col * pitch + x_off
            if cx * cx + cy * cy > (max_extent * 1.2) ** 2:
                continue
            d2 = (xx - cx) ** 2 + (yy - cy) ** 2
            xy_mask_2d |= (d2 <= rod_r2)

    rod_3d = np.broadcast_to(xy_mask_2d[:, :, None], (N, N, N))
    if inner_mask is not None:
        rod_mask = rod_3d & inner_mask
    else:
        rod_mask = rod_3d.copy()
    return rod_mask


def build_chamber_mask(variant, inner_mask, wall_mask, entry, f_true_hz):
    """Build the full conductor mask for a chamber variant.

    Returns (combined_conductor_mask, inner_after_phc, n_rod_cells).
    inner_after_phc is the cavity-open mask AFTER subtracting PhC rod cells
    (the open space remaining for the field).

    Variant semantics:
      2a  no PhC rods.
      2b  homogeneous hex rod lattice, single rod radius, pitch sized so the
          PhC bandgap center sits near F_TRUE.
      2c  heterogeneous: 2-3 rod radii cycled per row, chosen from the
          cipher v12 harmonics catalog for the shape.

    PhC sizing rationale: for a hex lattice with dielectric/conductor rods,
    the lowest bandgap sits near a/lambda ~ 0.2-0.4 depending on filling
    fraction. We set pitch (a) and rod radius (r/a ~ 0.2) so that
    c/(a) ~ 2 * F_TRUE -> a ~ c / (2 * F_TRUE). At F_TRUE ~ 3 GHz this gives
    a ~ 0.05 m = full cavity, which is too coarse. For deep-subwavelength
    PEC-rod hex (the regime where PhC bandgaps become structured) we want
    a << lambda. Use a ~ lambda/10 = c / (10 * F_TRUE) ~ 1 cm at 3 GHz, or
    ~10 cells in the 128-cell grid (DX = 2.2 * 0.05 / 128 * 2 ~ 1.72 mm/cell;
    10 cells ~ 1.72 cm). That gives a/lambda ~ 0.17.
    """
    if variant == "2a":
        # No PhC; the PEC wall mask is the only conductor.
        return wall_mask.copy(), inner_mask.copy(), 0

    # PhC pitch (lattice constant) in cells, sized to ~ lambda/10 at F_TRUE
    # for sub-wavelength rod-lattice regime.
    lambda_true_m = C_LIGHT / max(f_true_hz, 1e6)
    pitch_m = lambda_true_m / 10.0
    pitch_cells = max(4.0, pitch_m / DX)  # min 4 cells to resolve rod-air alternation

    # Rod radius: r/a = 0.2 (standard PhC rod-in-air ratio for good bandgap)
    rod_radius_cells = max(1.0, 0.2 * pitch_cells)

    if variant == "2b":
        rod_mask = _build_hex_lattice_rod_mask(
            inner_mask, rod_radius_cells, pitch_cells, axis='z')
    elif variant == "2c":
        # Heterogeneous: pick 2-3 rod radii proportional to the shape's
        # cipher v12 harmonics catalog. Each harmonic h gets a rod radius
        # proportional to 1/h (smaller rod for higher harmonics, mimicking
        # the harmonic-derivative spacing).
        harmonics = entry.get("harmonics", [2, 3])
        # Clamp to 2-3 constituents
        if len(harmonics) > 3:
            harmonics = harmonics[:3]
        elif len(harmonics) < 2:
            harmonics = harmonics + [harmonics[-1] * 2 if harmonics else 4]
        # Normalize so largest rod ~ rod_radius_cells, others scale 1/h
        h_arr = np.array(harmonics, dtype=float)
        scale = h_arr.min() / h_arr  # smaller h -> closer to 1; larger h -> smaller scale
        rod_radii = [max(1.0, rod_radius_cells * s) for s in scale]
        rod_mask = _build_hex_lattice_heterogeneous(
            inner_mask, rod_radii, pitch_cells)
    else:
        raise ValueError(f"unknown variant {variant!r}")

    # Combined conductor: wall + rod cells.
    combined = wall_mask | rod_mask
    # Inner-after-PhC: cavity-open space minus rod cells
    inner_after_phc = inner_mask & ~rod_mask
    n_rod_cells = int(rod_mask.sum())
    return combined, inner_after_phc, n_rod_cells


# ============================================================================
# Noise drive (T-18B pattern, common across 3 ports)
# ============================================================================

def make_bandlimited_noise(n_steps, dt, f_center_hz, bw_frac=0.10,
                           rms_amplitude=1.0, seed=0):
    """Bandlimited Gaussian noise via 4th-order Butterworth bandpass."""
    rng = np.random.default_rng(seed)
    white = rng.normal(0.0, 1.0, size=n_steps).astype(np.float64)
    fs = 1.0 / dt
    f_lo = f_center_hz * (1.0 - bw_frac)
    f_hi = f_center_hz * (1.0 + bw_frac)
    nyq = 0.5 * fs
    wn = [f_lo / nyq, f_hi / nyq]
    if wn[1] >= 1.0 or wn[0] <= 0.0:
        raise ValueError(
            f"Bandpass cutoffs out of range: wn={wn}, fs={fs}")
    b, a = butter(4, wn, btype='bandpass')
    eta = lfilter(b, a, white)
    rms = float(np.sqrt(np.mean(eta ** 2)))
    if rms > 0:
        eta = eta * (rms_amplitude / rms)
    return eta.astype(np.float32)


# ============================================================================
# F_TRUE discovery (T-18B pattern)
# ============================================================================

def discover_f_true_for_chamber(inner, wall, n_steps=N_DISCOVERY_STEPS):
    """Broadband impulse + peak detect. ~30 s per shape on 128^3."""
    sim = EMFDTD3D(NX, NY, NZ, DX)
    sim.set_conductor(wall)
    dt = sim.dt
    c = (NX // 2, NY // 2, NZ // 2)
    t0 = 20.0 * dt
    tau = 5.0 * dt
    n_samples = n_steps // SAMPLE_EVERY
    global_Ez = np.zeros(n_samples, dtype=np.float32)
    sample_idx = 0
    for step in range(n_steps):
        t = step * dt
        sig = math.exp(-((t - t0) ** 2) / (2.0 * tau ** 2))
        sim.Ez[c[0], c[1], c[2]] += sig
        sim.step()
        if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
            global_Ez[sample_idx] = sim.field_component_at(*c, component='z')
            sample_idx += 1
    fs = 1.0 / (SAMPLE_EVERY * dt)
    freqs = np.fft.rfftfreq(n_samples, d=1.0 / fs)
    spec = np.abs(np.fft.rfft(global_Ez * np.hanning(n_samples)))
    if len(spec) > 2:
        peak_idx = 1 + int(np.argmax(spec[1:]))
        return float(freqs[peak_idx]), float(spec[peak_idx])
    return float(F_DISCOVERY_CENTER), 0.0


def resolve_f_true_for_shape(entry, f_true_cache):
    topology = entry.get("topology", "")
    if topology in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[topology], "tabulated"
    name = entry.get("name", "")
    if name in F_TRUE_TABULATED_HZ:
        return F_TRUE_TABULATED_HZ[name], "tabulated_by_name"
    shape_id = entry.get("id")
    if shape_id in f_true_cache:
        return f_true_cache[shape_id], "discovery_cached"
    vertices = entry.get("vertices", [])
    if len(vertices) < 4:
        return F_DISCOVERY_CENTER, "fallback_heuristic"
    inner, wall, _ = make_cavity_mask(vertices, N=NX)
    if inner is None or inner.sum() < 100:
        return F_DISCOVERY_CENTER, "fallback_heuristic"
    f_true, _ = discover_f_true_for_chamber(inner, wall)
    f_true_cache[shape_id] = f_true
    return f_true, "discovery_fresh"


# ============================================================================
# Spectrum / peak helpers (T-13 pattern)
# ============================================================================

def detect_peaks(spectrum_mag, freqs, n_peaks=5, min_separation_bins=3):
    mag = np.asarray(spectrum_mag, dtype=float)
    if len(mag) < 3:
        return []
    peaks = []
    for i in range(1, len(mag) - 1):
        if mag[i] > mag[i - 1] and mag[i] > mag[i + 1]:
            peaks.append((float(freqs[i]), float(mag[i]), i))
    peaks.sort(key=lambda p: -p[1])
    kept = []
    for f, m, idx in peaks:
        if all(abs(idx - k[2]) >= min_separation_bins for k in kept):
            kept.append((f, m, idx))
        if len(kept) >= n_peaks:
            break
    return [{"freq_hz": f, "magnitude": m, "bin": idx} for f, m, idx in kept]


def _atomic_save(path, arr):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        np.save(f, arr)
    os.rename(tmp, path)


def _atomic_write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.rename(tmp, path)


# ============================================================================
# Single-config FDTD run
# ============================================================================

def run_one(task):
    """task = (shape_id, entry, drive_label, drive_meta, variant,
              decoh_idx, decoh_value, f_true_hz, output_dir, seed)"""
    (shape_id, entry, drive_label, drive_meta, variant,
     decoh_idx, decoh_value, f_true_hz, output_dir, seed) = task

    name = entry.get("name", f"shape_{shape_id}")
    topology = entry.get("topology", "unknown")
    N_verts = entry.get("N", len(entry.get("vertices", [])))
    vertices = entry.get("vertices", [])
    drive_idx = drive_meta["drive_idx"]

    fname = (f"fdtd_{shape_id:04d}_{topology}_"
             f"drive{drive_idx}_{variant}_decoh{decoh_idx:02d}.json")
    fpath = os.path.join(output_dir, fname)
    if os.path.exists(fpath):
        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "cached"}

    if len(vertices) < 4:
        result = {
            "id": shape_id, "name": name, "topology": topology,
            "drive_label": drive_label, "variant": variant,
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "status": "skip", "reason": "<4 vertices",
        }
        _atomic_write_json(fpath, result)
        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "skip"}

    t0 = time.time()
    try:
        inner, wall, was_coplanar = make_cavity_mask(vertices, N=NX)
        if inner is None or inner.sum() < 100:
            result = {
                "id": shape_id, "name": name, "topology": topology,
                "drive_label": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "decoh": decoh_value,
                "status": "skip", "reason": "cavity_too_small",
            }
            _atomic_write_json(fpath, result)
            return {"id": shape_id, "drive": drive_label, "variant": variant,
                    "decoh_idx": decoh_idx, "status": "skip"}

        # Build chamber conductor mask: wall (PEC) + optional PhC rods.
        combined_conductor, inner_after_phc, n_rod_cells = build_chamber_mask(
            variant, inner, wall, entry, f_true_hz)

        sim = EMFDTD3D(NX, NY, NZ, DX)
        sim.set_conductor(combined_conductor)
        dt = sim.dt
        duty = 1.0 - decoh_value

        # Drive frequency = K-band ratio * F_TRUE (NOT heuristic; per
        # gotcha_c_over_4r_heuristic_wrong, use F_TRUE for the drive when
        # available. K-band drive convention: ratio * F_TRUE where ratio is
        # tau_K from R-14.)
        f_drive = drive_meta["ratio"] * f_true_hz

        # 3 photon entry ports on outer shell
        entry_ports = outer_shell_drive_ports(vertices, N=NX)

        # 8 sensor probes (1 center + up to 7 vertex)
        probes = probe_positions_8(vertices, inner_after_phc, N=NX)
        n_probes = len(probes)

        # Common bandlimited Gaussian noise drive (T-18B style) at f_drive
        # +/- 10%. SAME noise across all 3 ports (common-mode drive).
        noise_drive = make_bandlimited_noise(
            N_STEPS, dt, f_center_hz=f_drive, bw_frac=0.10,
            rms_amplitude=1.0, seed=seed)

        n_samples = N_STEPS // SAMPLE_EVERY
        vert_E = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        vert_H = np.zeros((n_probes, n_samples, 3), dtype=np.float32)
        global_Ez = np.zeros(n_samples, dtype=np.float32)
        sample_idx = 0
        c_center = (NX // 2, NY // 2, NZ // 2)

        for step in range(N_STEPS):
            t = step * dt
            sig = noise_drive[step]
            # Decoh duty gating (T-18B convention: mirror coherent-drive duty)
            if duty < 1.0:
                cycle_t = (t * f_drive) % 1.0
                if cycle_t > duty:
                    sig = 0.0
            # Inject at all 3 entry ports
            for (px, py, pz) in entry_ports:
                sim.Ez[px, py, pz] += sig
                # Small 3x3 spread (T-13/T-18B convention)
                for di in range(-1, 2):
                    for dj in range(-1, 2):
                        for dk in range(-1, 2):
                            if di == 0 and dj == 0 and dk == 0:
                                continue
                            ii, jj, kk = px + di, py + dj, pz + dk
                            if 0 <= ii < NX and 0 <= jj < NY and 0 <= kk < NZ:
                                sim.Ez[ii, jj, kk] += sig * 0.5 * math.exp(
                                    -(di * di + dj * dj + dk * dk) / 2.0)
            sim.step()

            if step % SAMPLE_EVERY == 0 and sample_idx < n_samples:
                global_Ez[sample_idx] = sim.field_component_at(
                    *c_center, component='z')
                for i, p in enumerate(probes):
                    ex, ey, ez = sim.field_vector_at(*p)
                    hx, hy, hz = sim.field_h_vector_at(*p)
                    vert_E[i, sample_idx, 0] = ex
                    vert_E[i, sample_idx, 1] = ey
                    vert_E[i, sample_idx, 2] = ez
                    vert_H[i, sample_idx, 0] = hx
                    vert_H[i, sample_idx, 1] = hy
                    vert_H[i, sample_idx, 2] = hz
                sample_idx += 1

        # Transient skip
        transient_samples = TRANSIENT_SKIP // SAMPLE_EVERY
        post_global_Ez = global_Ez[transient_samples:]
        post_vert_E = vert_E[:, transient_samples:, :]
        post_vert_H = vert_H[:, transient_samples:, :]
        post_n = len(post_global_Ez)
        w = np.hanning(post_n).astype(np.float32)

        fs = 1.0 / (SAMPLE_EVERY * dt)
        freqs = np.fft.rfftfreq(post_n, d=1.0 / fs).astype(np.float32)
        n_freq = len(freqs)

        # Full vertex spectra (T-13 output convention: vert_spec_E_complex.npy)
        vert_spec_E = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        vert_spec_H = np.zeros((n_probes, n_freq, 3), dtype=np.complex64)
        for i in range(n_probes):
            for k in range(3):
                vert_spec_E[i, :, k] = np.fft.rfft(post_vert_E[i, :, k] * w)
                vert_spec_H[i, :, k] = np.fft.rfft(post_vert_H[i, :, k] * w)
        global_spec_Ez = np.fft.rfft(post_global_Ez * w).astype(np.complex64)
        global_spec_mag = np.abs(global_spec_Ez).astype(np.float32)

        # Settling diagnostic (T-18B)
        half = post_n // 2
        if half > 8:
            spec_h1 = np.abs(np.fft.rfft(
                post_global_Ez[:half] * np.hanning(half)))
            spec_h2 = np.abs(np.fft.rfft(
                post_global_Ez[half:] * np.hanning(post_n - half)))
            min_len = min(len(spec_h1), len(spec_h2))
            spec_h1 = spec_h1[:min_len]
            spec_h2 = spec_h2[:min_len]
            if spec_h1.std() > 0 and spec_h2.std() > 0:
                settling_r = float(np.corrcoef(spec_h1, spec_h2)[0, 1])
            else:
                settling_r = 0.0
        else:
            settling_r = 0.0

        peaks = detect_peaks(global_spec_mag, freqs, n_peaks=5)

        # Persist npy bundle
        npy_dir = os.path.join(
            output_dir,
            f"npy_{shape_id:04d}_d{drive_idx}_{variant}_dc{decoh_idx:02d}")
        os.makedirs(npy_dir, exist_ok=True)
        _atomic_save(os.path.join(npy_dir, "freqs.npy"), freqs)
        _atomic_save(os.path.join(npy_dir, "vert_field_E.npy"),
                     post_vert_E.astype(np.float32))
        _atomic_save(os.path.join(npy_dir, "vert_field_H.npy"),
                     post_vert_H.astype(np.float32))
        _atomic_save(os.path.join(npy_dir, "vert_spec_E_complex.npy"),
                     vert_spec_E)
        _atomic_save(os.path.join(npy_dir, "vert_spec_H_complex.npy"),
                     vert_spec_H)
        _atomic_save(os.path.join(npy_dir, "global_field_E_ez.npy"),
                     post_global_Ez)
        _atomic_save(os.path.join(npy_dir, "global_spec_E_ez_complex.npy"),
                     global_spec_Ez)
        _atomic_save(os.path.join(npy_dir, "noise_drive.npy"), noise_drive)

        derived = {
            "id": shape_id, "topology": topology,
            "drive_label": drive_label, "drive_idx": drive_idx,
            "variant": variant,
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "f_true_hz": float(f_true_hz),
            "f_drive_hz": float(f_drive),
            "K_nacci": drive_meta["K"],
            "drive_ratio": drive_meta["ratio"],
            "n_entry_ports": len(entry_ports),
            "n_probes": n_probes,
            "n_rod_cells": int(n_rod_cells),
            "settling_r_two_halves": settling_r,
            "peaks_top5": peaks,
            "n_freq": int(n_freq),
            "freq_resolution_hz": (float(freqs[1] - freqs[0])
                                   if len(freqs) > 1 else 0.0),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
        }
        derived_path = os.path.join(
            output_dir,
            f"derived_fingerprint_{shape_id:04d}_d{drive_idx}_{variant}_dc{decoh_idx:02d}.json")
        _atomic_write_json(derived_path, derived)

        elapsed = time.time() - t0

        result = {
            "id": shape_id, "name": name, "topology": topology,
            "N_verts": int(N_verts),
            "family": entry.get("family"),
            "dimension": entry.get("dimension"),
            "sphericity": entry.get("sphericity"),
            "harmonics": entry.get("harmonics"),
            "status": "ok",
            "elapsed_sec": round(elapsed, 1),
            "drive_label": drive_label, "drive_idx": drive_idx,
            "K_nacci": drive_meta["K"], "drive_ratio": drive_meta["ratio"],
            "variant": variant,
            "f_true_hz": float(f_true_hz),
            "f_drive_hz": float(f_drive),
            "decoh_idx": decoh_idx, "decoh": decoh_value,
            "duty": float(duty),
            "grid": NX,
            "cavity_radius_m": CAVITY_RADIUS_M, "dx_m": DX,
            "dt_s": float(dt),
            "n_steps": N_STEPS,
            "transient_skip_steps": TRANSIENT_SKIP,
            "sample_every": SAMPLE_EVERY,
            "n_samples_post_transient": int(post_n),
            "coplanar_fix": bool(was_coplanar),
            "cavity_cells_total": int(inner.sum()),
            "cavity_cells_after_phc": int(inner_after_phc.sum()),
            "n_rod_cells": int(n_rod_cells),
            "rod_fill_fraction": float(n_rod_cells) / max(int(inner.sum()), 1),
            "n_entry_ports": len(entry_ports),
            "entry_ports": [list(p) for p in entry_ports],
            "n_probes": n_probes,
            "probe_positions": [list(p) for p in probes],
            "settling_r_two_halves": float(settling_r),
            "noise_seed": int(seed),
            "npy_bundle": os.path.basename(npy_dir),
            "derived_fingerprint": os.path.basename(derived_path),
            "engine": "tpu_resim_engine_v2.EMFDTD3DMaterial",
            "test_id": "T-19_v2_Stage2",
            "axis_note": (
                "T-19 v2 Stage 2: PhC-interior multi-mode chambers, "
                "K=2/K=3/K=8, 3 variants (2a simple / 2b homo-PhC / 2c hetero-PhC). "
                "Common bandlimited Gaussian noise drive across 3 entry ports."),
        }
        _atomic_write_json(fpath, result)

        return {"id": shape_id, "drive": drive_label, "variant": variant,
                "decoh_idx": decoh_idx, "status": "ok",
                "elapsed": round(elapsed, 1),
                "settling_r": round(settling_r, 3),
                "n_rod_cells": int(n_rod_cells),
                "cells": int(inner.sum()), "n_probes": n_probes}

    except Exception as e:
        import traceback
        err = {"id": shape_id, "name": name, "drive": drive_label,
               "variant": variant, "decoh_idx": decoh_idx,
               "status": "error", "reason": f"{e!r}",
               "traceback": traceback.format_exc()[:1200]}
        _atomic_write_json(fpath, {**err, "topology": topology})
        return err


# ============================================================================
# Driver
# ============================================================================

def load_database(path):
    with open(path) as f:
        return json.load(f)


def build_tasks(database, ids, drives, variants, decoh_indices, output_dir,
                f_true_cache):
    tasks = []
    f_true_log = {}
    db_by_id = {d.get("id"): d for d in database}
    for shape_id in ids:
        if shape_id not in db_by_id:
            print(f"  WARN: shape_id {shape_id} not in DB; skipping",
                  flush=True)
            continue
        entry = db_by_id[shape_id]
        f_true, source = resolve_f_true_for_shape(entry, f_true_cache)
        f_true_log[shape_id] = {
            "topology": entry.get("topology"),
            "name": entry.get("name"),
            "f_true_hz": f_true,
            "source": source,
        }
        print(f"  shape_id={shape_id} topology={entry.get('topology')} "
              f"f_true={f_true/1e9:.3f} GHz [{source}]", flush=True)
        for drive_label in drives:
            drive_meta = DRIVE_CONTEXTS[drive_label]
            for variant in variants:
                for dc_idx in decoh_indices:
                    seed = hash((shape_id, drive_label, variant, dc_idx)) & 0x7FFFFFFF
                    tasks.append((
                        shape_id, entry, drive_label, drive_meta, variant,
                        dc_idx, DECOH_STEPS[dc_idx], f_true, output_dir, seed,
                    ))
    log_path = os.path.join(output_dir, "f_true_per_shape.json")
    _atomic_write_json(log_path, f_true_log)
    return tasks


def parse_ids(spec):
    if spec is None or spec == "all":
        return list(PILOT_SHAPE_IDS)
    out = []
    for tok in spec.split(","):
        tok = tok.strip()
        if not tok:
            continue
        if ".." in tok:
            a, b = tok.split("..", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(tok))
    return out


def parse_drives(spec):
    if spec is None or spec == "all":
        return list(DRIVE_CONTEXTS.keys())
    parts = [s.strip() for s in spec.split(",") if s.strip()]
    for p in parts:
        if p not in DRIVE_CONTEXTS:
            raise SystemExit(
                f"unknown drive {p!r}; must be subset of {list(DRIVE_CONTEXTS)}")
    return parts


def parse_variants(spec):
    if spec is None or spec == "all":
        return list(VARIANTS)
    parts = [s.strip() for s in spec.split(",") if s.strip()]
    for p in parts:
        if p not in VARIANTS:
            raise SystemExit(
                f"unknown variant {p!r}; must be subset of {VARIANTS}")
    return parts


def main():
    ap = argparse.ArgumentParser(
        description="T-19 v2 Stage 2 PhC-interior FDTD producer")
    ap.add_argument("--db", default=DB_PATH_DEFAULT)
    ap.add_argument("--out", default=OUTPUT_DIR_DEFAULT)
    ap.add_argument("--workers", type=int, default=8,
                    help="parallel worker count (BOX-1: 8 cores)")
    ap.add_argument("--shapes", default=None,
                    help=f"comma/range ids (default: {PILOT_SHAPE_IDS})")
    ap.add_argument("--drives", default=None,
                    help=f"subset of {list(DRIVE_CONTEXTS)} (default: all)")
    ap.add_argument("--variants", default=None,
                    help=f"subset of {VARIANTS} (default: all)")
    ap.add_argument("--decoh-indices", default=None,
                    help="comma decoh indices 0..20 (default: all 21)")
    ap.add_argument("--smoke", action="store_true",
                    help="1 config (shape=17, K=2, 2a, decoh=0.30)")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    database = load_database(args.db)
    f_true_cache = {}

    ids = parse_ids(args.shapes)
    drives = parse_drives(args.drives)
    variants = parse_variants(args.variants)
    if args.decoh_indices is None:
        decoh_indices = list(range(21))
    else:
        decoh_indices = [int(x) for x in args.decoh_indices.split(",")]

    if args.smoke:
        smoke_id = ids[0] if ids else 17
        db_by_id = {d.get("id"): d for d in database}
        if smoke_id not in db_by_id:
            raise SystemExit(f"smoke shape id {smoke_id} not in DB")
        entry = db_by_id[smoke_id]
        f_true, source = resolve_f_true_for_shape(entry, f_true_cache)
        smoke_variant = variants[0]
        smoke_drive = drives[0]
        smoke_dc_idx = 10  # decoh=0.30
        print(f"=== T-19 v2 Stage 2 SMOKE ===")
        print(f"  shape_id     : {smoke_id} ({entry.get('topology')})")
        print(f"  drive        : {smoke_drive} K={DRIVE_CONTEXTS[smoke_drive]['K']}")
        print(f"  variant      : {smoke_variant}")
        print(f"  f_true       : {f_true/1e9:.3f} GHz ({source})")
        print(f"  decoh_idx    : {smoke_dc_idx} (decoh={DECOH_STEPS[smoke_dc_idx]})")
        print(f"  grid         : {NX}^3, n_steps={N_STEPS}")
        print(f"  output_dir   : {args.out}")
        seed = hash((smoke_id, smoke_drive, smoke_variant, smoke_dc_idx)) & 0x7FFFFFFF
        task = (smoke_id, entry, smoke_drive, DRIVE_CONTEXTS[smoke_drive],
                smoke_variant, smoke_dc_idx, DECOH_STEPS[smoke_dc_idx],
                f_true, args.out, seed)
        t0 = time.time()
        r = run_one(task)
        el = time.time() - t0
        print(f"=== SMOKE RESULT ===")
        print(json.dumps(r, indent=2))
        print(f"  wall time: {el:.1f} s")
        if r.get("status") == "ok":
            total_configs = len(ids) * len(drives) * len(variants) * len(decoh_indices)
            est_total = el * total_configs / max(args.workers, 1)
            print(f"  est full sweep ({total_configs} configs, "
                  f"{args.workers} workers): {est_total/60:.1f} min "
                  f"({est_total/3600:.2f} h)")
        return

    print(f"=== T-19 v2 STAGE 2 SWEEP ===")
    print(f"  Database     : {args.db}")
    print(f"  Output dir   : {args.out}")
    print(f"  Shapes       : {ids}")
    print(f"  Drives       : {drives}")
    print(f"  Variants     : {variants}")
    print(f"  Decoh indices: {len(decoh_indices)} levels "
          f"({[DECOH_STEPS[i] for i in decoh_indices[:5]]}...)")
    print(f"  Workers      : {args.workers}")
    print(f"  Engine       : tpu_resim_engine_v2.EMFDTD3DMaterial")
    print(f"  Grid         : {NX}^3, n_steps={N_STEPS}, transient_skip={TRANSIENT_SKIP}")
    print(f"\n  --- F_TRUE per shape ---", flush=True)

    tasks = build_tasks(
        database, ids, drives, variants, decoh_indices, args.out, f_true_cache)
    print(f"\n  Total tasks  : {len(tasks)}", flush=True)
    print()

    t0 = time.time()
    counts = {"ok": 0, "cached": 0, "skip": 0, "error": 0}
    if args.workers == 1:
        for r in map(run_one, tasks):
            s = r.get("status", "unknown")
            counts[s] = counts.get(s, 0) + 1
            print(f"  {r}", flush=True)
    else:
        with Pool(args.workers) as pool:
            for i, r in enumerate(pool.imap_unordered(run_one, tasks)):
                s = r.get("status", "unknown")
                counts[s] = counts.get(s, 0) + 1
                el = time.time() - t0
                eta_s = el / max(i + 1, 1) * (len(tasks) - i - 1)
                if (i + 1) % 8 == 0 or i < 4 or s == "error":
                    print(f"  [{i+1:4d}/{len(tasks)}] "
                          f"id={r.get('id','?')} "
                          f"drv={r.get('drive','?')} "
                          f"var={r.get('variant','?')} "
                          f"dc={r.get('decoh_idx','?')} "
                          f"status={s} "
                          f"el={r.get('elapsed','?')}s "
                          f"r={r.get('settling_r','?')} "
                          f"eta~{eta_s/60:.1f}min", flush=True)

    el = time.time() - t0
    print()
    print(f"=== DONE in {el:.0f}s ({el/60:.1f}min)  counts={counts} ===")


if __name__ == "__main__":
    main()
