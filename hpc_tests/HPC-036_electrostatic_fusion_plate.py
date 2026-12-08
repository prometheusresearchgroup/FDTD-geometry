#!/usr/bin/env python3
"""
HPC-036: ELECTROSTATIC FUSION PLATE -- MINIATURIZED C5 WITH PULSED SOURCE
==========================================================================
Date: 2026-04-04
Depends on: HPC-035 (C5 winning geometry), HPC-027 (35 deg bicone optimal),
            HPC-033 (lattice resonance engine), Cipher v9 (material selection)
Protocol: [Test Description First] -- pre-registered before coding

QUESTION: Does the C5 torus+bicone chain geometry maintain its concentration
advantage at plate scale (~20cm) with a PULSED central source simulating
high-voltage electrostatic discharge?

12 CONFIGURATIONS:
  P1: C5 + single pulse + perfect walls
  P2: C5 + pulse train + perfect walls
  P3: C5 + pulse train + BCC-like walls
  P4: C5 + pulse train + diamond-like walls
  P5: C5 + chirped pulse + perfect walls
  P6: C5 + chirped pulse + BCC-like walls
  P7: C5 + convergence sphere + pulse train + perfect walls
  P8: C5 + convergence sphere + pulse train + BCC-like walls
  R1: Plain torus + pulse train + perfect walls
  R2: Plain sphere + pulse train + perfect walls
  R3: C5 + continuous + perfect walls
  R4: C5 + convergence sphere + continuous + perfect walls

Usage:
    python3 HPC-036_electrostatic_fusion_plate.py
    python3 HPC-036_electrostatic_fusion_plate.py --grid 128 --steps 8000
    python3 HPC-036_electrostatic_fusion_plate.py --grid 64 --steps 4000
"""

import argparse
import json
import math
import time as time_mod
import traceback
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy.ndimage import binary_dilation

# ==============================================================================
# IMPORT EMFDTD3D ENGINE FROM HPC-033 (same exec approach as HPC-035)
# ==============================================================================

SCRIPT_DIR = Path(__file__).parent
RESULTS_DIR = SCRIPT_DIR / "results_hpc036"
RESULTS_DIR.mkdir(exist_ok=True)

hpc033_path = SCRIPT_DIR / "HPC-033_lattice_resonance.py"
if not hpc033_path.exists():
    hpc033_path = Path("/root/HPC-033_lattice_resonance.py")
assert hpc033_path.exists(), f"Cannot find HPC-033 at {hpc033_path}"
with open(hpc033_path) as f:
    hpc033_source = f.read()

hpc033_defs = hpc033_source.split("if __name__")[0]
hpc033_defs = hpc033_defs.replace("Path(__file__).parent", f"Path('{SCRIPT_DIR}')")
hpc033_defs = hpc033_defs.replace("__file__", f"'{hpc033_path}'")

hpc033_ns = {"__name__": "hpc033_imported", "__builtins__": __builtins__}
exec(compile(hpc033_defs, str(hpc033_path), "exec"), hpc033_ns)

# Extract engine and analysis functions
EMFDTD3D = hpc033_ns["EMFDTD3D"]
C_LIGHT = hpc033_ns.get("C_LIGHT", 3.0e8)
MU_0 = hpc033_ns.get("MU_0", 4 * np.pi * 1e-7)
EPS_0 = hpc033_ns.get("EPS_0", 8.854e-12)
compute_fft_spectrum = hpc033_ns["compute_fft_spectrum"]
find_peaks = hpc033_ns["find_peaks"]
compute_q_factor = hpc033_ns["compute_q_factor"]
compute_phase_coherence = hpc033_ns["compute_phase_coherence"]
_sphere_mask = hpc033_ns["_sphere_mask"]


# ==============================================================================
# PHYSICAL SCALE
# ==============================================================================

PLATE_DIAMETER_M = 0.2  # 20 cm major diameter


# ==============================================================================
# GEOMETRY PRIMITIVES
# ==============================================================================

def _clamp(val, lo, hi):
    """Clamp integer to [lo, hi]."""
    return max(lo, min(hi, int(round(val))))


def _torus_interior_mask(N, major_frac=0.4, minor_frac=0.15):
    """Return boolean mask for torus interior (free space inside torus tube).

    The torus lies in the z=center plane, with the ring axis along z.
    major_frac, minor_frac are fractions of N.
    """
    center = N // 2
    R_major = major_frac * N
    R_minor = minor_frac * N

    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dx = x.astype(float) - center
    dy = y.astype(float) - center
    dz = z.astype(float) - center
    rho = np.sqrt(dx**2 + dy**2)

    d_torus = np.sqrt((rho - R_major)**2 + dz**2)
    interior = d_torus <= R_minor

    return interior, R_major, R_minor


def _torus_wall_mask(N, major_frac=0.4, minor_frac=0.15, wall_cells=2):
    """Return (wall_mask, interior_mask, R_major, R_minor)."""
    center = N // 2
    R_major = major_frac * N
    R_minor = minor_frac * N

    z, y, x = np.ogrid[0:N, 0:N, 0:N]
    dx = x.astype(float) - center
    dy = y.astype(float) - center
    dz = z.astype(float) - center
    rho = np.sqrt(dx**2 + dy**2)

    d_torus = np.sqrt((rho - R_major)**2 + dz**2)
    interior = d_torus <= R_minor
    outer = d_torus <= (R_minor + wall_cells)
    wall = outer & ~interior

    return wall, interior, R_major, R_minor


def _bicone_mask(N, apex_pos, direction, half_angle_deg=35.0, height=None):
    """Build a bicone (double cone) mask.

    Parameters:
        N: grid size
        apex_pos: (x, y, z) position of the apex (tip) in grid coords
        direction: unit vector pointing FROM apex TOWARD the base
        half_angle_deg: half-angle of the cone
        height: total height of bicone along axis

    Returns: boolean mask (True = bicone interior)
    """
    if height is None:
        height = N / 8.0

    half_angle = math.radians(half_angle_deg)
    tan_ha = math.tan(half_angle)

    apex = np.array(apex_pos, dtype=float)
    d = np.array(direction, dtype=float)
    d = d / np.linalg.norm(d)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(float) - apex[0]
    py = yy.astype(float) - apex[1]
    pz = zz.astype(float) - apex[2]

    proj = px * d[0] + py * d[1] + pz * d[2]

    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    allowed_radius = np.abs(proj) * tan_ha
    inside = (perp_dist <= allowed_radius) & (np.abs(proj) <= height / 2.0)

    return inside


def _cylinder_mask(N, p1, p2, radius):
    """Build a cylinder mask between two points.

    Returns boolean mask (True = inside cylinder).
    """
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    axis = p2 - p1
    length = np.linalg.norm(axis)
    if length < 0.5:
        return np.zeros((N, N, N), dtype=bool)
    d = axis / length

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    px = xx.astype(float) - p1[0]
    py = yy.astype(float) - p1[1]
    pz = zz.astype(float) - p1[2]

    proj = px * d[0] + py * d[1] + pz * d[2]

    perp_x = px - proj * d[0]
    perp_y = py - proj * d[1]
    perp_z = pz - proj * d[2]
    perp_dist = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)

    inside = (perp_dist <= radius) & (proj >= 0) & (proj <= length)
    return inside


# ==============================================================================
# GEOMETRY BUILDERS
# ==============================================================================

def build_C5_torus_bicone_chain(N, add_convergence_sphere=False):
    """C5: Torus + 6 bicones with connecting channels between adjacent bases.

    Parameters:
        N: grid size
        add_convergence_sphere: if True, carve a small sphere at grid center
            and add 4 probes on its surface (for P7, P8, R4 configs).

    Returns: (wall, probes, probe_labels, total_interior)
    """
    center = N // 2
    major_frac = 0.4
    minor_frac = 0.15
    R_major = major_frac * N
    R_minor = minor_frac * N

    interior_torus, _, _ = _torus_interior_mask(N, major_frac, minor_frac)

    bicone_height = N / 8.0
    half_angle = 35.0
    channel_radius = max(2.0, N / 20.0)

    bicone_interiors = np.zeros((N, N, N), dtype=bool)
    channel_interiors = np.zeros((N, N, N), dtype=bool)

    probes = []
    probe_labels = []

    tip_positions = []
    base_positions = []
    inner_r = R_major - R_minor

    for k in range(6):
        angle = 2 * math.pi * k / 6

        # Bicone apex at inner torus wall
        tip_x = center + inner_r * math.cos(angle)
        tip_y = center + inner_r * math.sin(angle)
        tip_z = center

        direction = np.array([-math.cos(angle), -math.sin(angle), 0.0])

        tip_positions.append((tip_x, tip_y, tip_z))

        # Base center
        base_x = tip_x + direction[0] * bicone_height
        base_y = tip_y + direction[1] * bicone_height
        base_positions.append((base_x, base_y, tip_z))

        bc = _bicone_mask(N, (tip_x, tip_y, tip_z), direction,
                          half_angle_deg=half_angle, height=bicone_height)
        bicone_interiors |= bc

        # Probe at tip
        probes.append((_clamp(tip_x, 1, N - 2),
                       _clamp(tip_y, 1, N - 2),
                       _clamp(tip_z, 1, N - 2)))
        probe_labels.append(f"tip_{k}")

    # Connecting channels between adjacent bicone bases
    for k in range(6):
        k_next = (k + 1) % 6
        p1 = np.array(base_positions[k])
        p2 = np.array(base_positions[k_next])
        cyl = _cylinder_mask(N, p1, p2, channel_radius)
        channel_interiors |= cyl

        mid = (p1 + p2) / 2
        probes.append((_clamp(mid[0], 1, N - 2),
                       _clamp(mid[1], 1, N - 2),
                       _clamp(mid[2], 1, N - 2)))
        probe_labels.append(f"channel_{k}_{k_next}")

    total_interior = interior_torus | bicone_interiors | channel_interiors

    # Convergence sphere at center
    if add_convergence_sphere:
        sphere_r = max(3, N // 16)
        sphere = _sphere_mask((N, N, N), (center, center, center), sphere_r)
        total_interior |= sphere
        # 4 probes on sphere surface (cardinal directions in equatorial plane + z)
        offsets = [
            (sphere_r, 0, 0), (-sphere_r, 0, 0),
            (0, sphere_r, 0), (0, 0, sphere_r),
        ]
        for i, (ox, oy, oz) in enumerate(offsets):
            probes.append((_clamp(center + ox, 1, N - 2),
                           _clamp(center + oy, 1, N - 2),
                           _clamp(center + oz, 1, N - 2)))
            probe_labels.append(f"sphere_{i}")

    dilated = binary_dilation(total_interior, iterations=2)
    wall = dilated & ~total_interior

    # Center probe
    probes.append((center, center, center))
    probe_labels.append("torus_center")

    return wall, probes, probe_labels, total_interior


def build_plain_torus(N):
    """Reference R1: Plain torus, same dimensions as C5 outer torus."""
    wall, interior, R_major, R_minor = _torus_wall_mask(N, 0.4, 0.15, wall_cells=2)
    center = N // 2

    probes = []
    probe_labels = []

    for k in range(12):
        angle = 2 * math.pi * k / 12
        px = _clamp(center + R_major * math.cos(angle), 1, N - 2)
        py = _clamp(center + R_major * math.sin(angle), 1, N - 2)
        probes.append((px, py, center))
        probe_labels.append(f"ring_{k:02d}")

    probes.append((center, center, center))
    probe_labels.append("center")

    return wall, probes, probe_labels, interior


def build_plain_sphere(N):
    """Reference R2: Plain sphere."""
    center = N // 2
    R_cells = int(0.35 * N)

    zz, yy, xx = np.mgrid[0:N, 0:N, 0:N]
    r2 = ((xx.astype(float) - center)**2 +
          (yy.astype(float) - center)**2 +
          (zz.astype(float) - center)**2)
    interior = r2 <= R_cells**2
    outer = r2 <= (R_cells + 2)**2
    wall = outer & ~interior

    probes = []
    probe_labels = []
    n_pts = 18
    for i in range(n_pts):
        theta = math.acos(1 - 2 * (i + 0.5) / n_pts)
        phi = math.pi * (1 + math.sqrt(5)) * i
        px = _clamp(center + R_cells * 0.85 * math.sin(theta) * math.cos(phi), 1, N - 2)
        py = _clamp(center + R_cells * 0.85 * math.sin(theta) * math.sin(phi), 1, N - 2)
        pz = _clamp(center + R_cells * 0.85 * math.cos(theta), 1, N - 2)
        probes.append((px, py, pz))
        probe_labels.append(f"v{i:02d}")

    probes.append((center, center, center))
    probe_labels.append("center")

    return wall, probes, probe_labels, interior


# ==============================================================================
# WALL MATERIAL APPLICATION
# ==============================================================================

def apply_wall_material(sim, wall_mask, material):
    """Apply material properties to wall cells.

    Materials:
        'perfect'  : sigma=1e7 (PEC approximation)
        'bcc_like' : sigma=5e5 (broadband absorber, moderate loss)
        'diamond'  : eps_r=5.7, sigma=0 (lossless dielectric, frequency-selective)
    """
    if material == "perfect":
        sim.sigma[wall_mask] = 1e7
    elif material == "bcc_like":
        sim.sigma[wall_mask] = 5e5
    elif material == "diamond":
        sim.eps_r[wall_mask] = 5.7
        sim.sigma[wall_mask] = 0.0
    else:
        raise ValueError(f"Unknown material: {material}")
    sim._compute_coefficients()


# ==============================================================================
# PULSED SOURCE FUNCTIONS
# ==============================================================================

def source_single_pulse(step, dt, f0, pulse_width=20, peak_step=40):
    """Single Gaussian pulse modulated at f0.

    Parameters:
        step: current timestep
        dt: time per step (s)
        f0: carrier frequency (Hz)
        pulse_width: width in timesteps (sigma of Gaussian)
        peak_step: step at which pulse peaks

    Returns: source amplitude (float)
    """
    t = step * dt
    t_peak = peak_step * dt
    sigma_t = pulse_width * dt
    envelope = math.exp(-0.5 * ((t - t_peak) / sigma_t) ** 2)
    return envelope * math.sin(2 * math.pi * f0 * t)


def source_pulse_train(step, dt, f0, n_pulses=10, spacing=200,
                       pulse_width=20, first_peak=40):
    """Train of n_pulses Gaussian pulses, separated by spacing timesteps.

    Parameters:
        step: current timestep
        dt: time per step (s)
        f0: carrier frequency (Hz)
        n_pulses: number of pulses in the train
        spacing: steps between pulse peaks
        pulse_width: sigma of each pulse in timesteps
        first_peak: step of the first pulse peak

    Returns: source amplitude (float)
    """
    t = step * dt
    sigma_t = pulse_width * dt
    total = 0.0
    for p in range(n_pulses):
        t_peak = (first_peak + p * spacing) * dt
        envelope = math.exp(-0.5 * ((t - t_peak) / sigma_t) ** 2)
        total += envelope * math.sin(2 * math.pi * f0 * t)
    return total


def source_chirped_pulse(step, dt, f_start, total_chirp_steps=2000,
                         pulse_width=20, peak_step=40):
    """Chirped Gaussian pulse: frequency ramps from f_start to 3*f_start.

    The instantaneous frequency increases linearly over total_chirp_steps.
    The envelope is a broad Gaussian centered at half of total_chirp_steps.

    Parameters:
        step: current timestep
        dt: time per step (s)
        f_start: starting frequency (Hz)
        total_chirp_steps: total duration of chirp in steps
        pulse_width: not used directly (envelope spans total_chirp_steps)
        peak_step: center of the Gaussian envelope in steps

    Returns: source amplitude (float)
    """
    t = step * dt
    T_chirp = total_chirp_steps * dt
    t_center = (total_chirp_steps / 2.0) * dt
    sigma_t = T_chirp / 4.0  # envelope covers most of the chirp duration

    # Gaussian envelope centered on the chirp
    envelope = math.exp(-0.5 * ((t - t_center) / sigma_t) ** 2)

    # Linearly increasing frequency: f(t) = f_start + (f_end - f_start) * t / T_chirp
    f_end = 3.0 * f_start
    chirp_rate = (f_end - f_start) / T_chirp  # Hz per second
    # Phase integral: phi(t) = 2*pi * (f_start * t + 0.5 * chirp_rate * t^2)
    phase = 2 * math.pi * (f_start * t + 0.5 * chirp_rate * t ** 2)

    return envelope * math.sin(phase)


def source_continuous(step, dt, f0):
    """Continuous sinusoidal source at f0 with gradual ramp-up.

    Returns: source amplitude (float)
    """
    t = step * dt
    # Smooth ramp-up over first 200 steps
    ramp = min(1.0, step / 200.0)
    return ramp * math.sin(2 * math.pi * f0 * t)


# ==============================================================================
# CONFIGURATION DEFINITIONS
# ==============================================================================

# Each config: (name, geometry, material, source_type, has_convergence_sphere, group)
CONFIG_DEFS = [
    ("P1", "c5", "perfect",  "single_pulse", False, "Pulsed"),
    ("P2", "c5", "perfect",  "pulse_train",  False, "Pulsed"),
    ("P3", "c5", "bcc_like", "pulse_train",  False, "Pulsed"),
    ("P4", "c5", "diamond",  "pulse_train",  False, "Pulsed"),
    ("P5", "c5", "perfect",  "chirped",      False, "Pulsed"),
    ("P6", "c5", "bcc_like", "chirped",      False, "Pulsed"),
    ("P7", "c5", "perfect",  "pulse_train",  True,  "Convergence"),
    ("P8", "c5", "bcc_like", "pulse_train",  True,  "Convergence"),
    ("R1", "torus",  "perfect", "pulse_train", False, "Reference"),
    ("R2", "sphere", "perfect", "pulse_train", False, "Reference"),
    ("R3", "c5", "perfect",  "continuous",   False, "Reference"),
    ("R4", "c5", "perfect",  "continuous",   True,  "Reference"),
]


# ==============================================================================
# SIMULATION RUNNER -- PULSED MODE
# ==============================================================================

def run_pulsed_simulation(config_name, wall_mask, probes, probe_labels,
                          interior_mask, N, steps, source_type, material,
                          group=""):
    """Run EM FDTD with pulsed source on a pre-built geometry.

    Injects source at grid center. Measures time series, FFT, concentration,
    phase coherence, Q-factor, energy buildup, and accumulation ratio.

    Parameters:
        config_name: string label (e.g. 'P1')
        wall_mask: boolean (N,N,N) True = wall region
        probes: list of (ix, iy, iz) probe positions
        probe_labels: list of string labels
        interior_mask: boolean mask for interior free space
        N: grid size
        steps: total FDTD steps
        source_type: 'single_pulse', 'pulse_train', 'chirped', 'continuous'
        material: 'perfect', 'bcc_like', 'diamond'
        group: group label for output

    Returns: result dict or None on failure
    """
    print(f"\n  {config_name}: {source_type} / {material} "
          f"({len(probes)} probes, group={group})")

    # Physical scale
    dx = PLATE_DIAMETER_M / N  # ~1.56mm per cell at N=128
    f0 = C_LIGHT / (2 * PLATE_DIAMETER_M)  # fundamental ~ 750 MHz
    torus_major_diameter = 0.8 * PLATE_DIAMETER_M  # major_frac=0.4 of diameter

    sim = EMFDTD3D(N, dx)

    # Apply wall material
    apply_wall_material(sim, wall_mask, material)

    n_wall = int(np.sum(wall_mask))
    n_interior = int(np.sum(interior_mask)) if interior_mask is not None else 0
    print(f"    Interior: {n_interior:,} cells, Wall: {n_wall:,} cells")
    print(f"    dx={dx*1e3:.3f}mm, f0={f0/1e9:.3f}GHz, dt={sim.dt:.4e}s")

    if n_interior < 10:
        print(f"    SKIP: too few interior cells")
        return None

    center = N // 2

    # Pulse train spacing: matched to cavity round-trip time
    # Round trip ~ 2 * torus_major_diameter / c_light in steps
    round_trip_steps = int(2 * torus_major_diameter / (C_LIGHT * sim.dt))
    pulse_spacing = max(50, round_trip_steps)

    # Clamp probes
    clamped_probes = []
    for (px, py, pz) in probes:
        clamped_probes.append((_clamp(px, 1, N - 2),
                               _clamp(py, 1, N - 2),
                               _clamp(pz, 1, N - 2)))
    probes = clamped_probes

    # Recording arrays
    record_every = 10
    probe_series = [[] for _ in probes]
    energy_series = []
    dt_sample = sim.dt * record_every

    # Compute initial pulse energy for normalization
    # (we record energy at step 0 after first source injection)
    initial_energy = None

    t_start = time_mod.monotonic()

    for step in range(steps):
        # Source injection at grid center
        if source_type == "single_pulse":
            amp = source_single_pulse(step, sim.dt, f0)
        elif source_type == "pulse_train":
            amp = source_pulse_train(step, sim.dt, f0,
                                     n_pulses=10,
                                     spacing=pulse_spacing,
                                     pulse_width=20,
                                     first_peak=40)
        elif source_type == "chirped":
            amp = source_chirped_pulse(step, sim.dt, f0,
                                       total_chirp_steps=min(2000, steps // 2))
        elif source_type == "continuous":
            amp = source_continuous(step, sim.dt, f0)
        else:
            amp = 0.0

        # Inject at center (Ez component)
        sim.Ez[center, center, center] += amp

        sim.step()

        # Record
        if step % record_every == 0:
            for i, (px, py, pz) in enumerate(probes):
                probe_series[i].append(sim.field_at(px, py, pz))
            e_total = sim.total_energy()
            energy_series.append(e_total)

            # Capture initial energy after first pulse peak
            if initial_energy is None and step >= 50 and e_total > 0:
                initial_energy = e_total

        if step > 0 and step % (steps // 5) == 0:
            pct = 100 * step // steps
            print(f"    {pct}% E={sim.total_energy():.3e}")

    elapsed = time_mod.monotonic() - t_start

    # Fallback initial energy
    if initial_energy is None or initial_energy <= 0:
        initial_energy = max(energy_series[:10]) if len(energy_series) >= 10 else 1e-30

    # ==========================================================================
    # ANALYSIS
    # ==========================================================================
    transient_frac = 5  # skip first 20%

    # --- Probe RMS ---
    probe_rms = {}
    for i, label in enumerate(probe_labels):
        series = probe_series[i]
        arr = np.array(series[len(series) // transient_frac:])
        probe_rms[label] = float(np.sqrt(np.mean(arr**2))) if len(arr) > 0 else 0.0

    rms_vals = list(probe_rms.values())
    max_rms = max(rms_vals) if rms_vals else 0
    mean_rms = float(np.mean(rms_vals)) if rms_vals else 0

    # Separate tip probes from non-tip probes
    tip_labels = [l for l in probe_labels if any(
        k in l for k in ["tip", "apex"])]
    non_tip_labels = [l for l in probe_labels if l not in tip_labels]

    tip_rms_vals = [probe_rms[l] for l in tip_labels] if tip_labels else rms_vals
    non_tip_rms_vals = ([probe_rms[l] for l in non_tip_labels]
                        if non_tip_labels else rms_vals)

    max_tip_rms = max(tip_rms_vals) if tip_rms_vals else 0
    mean_non_tip_rms = (float(np.mean(non_tip_rms_vals))
                        if non_tip_rms_vals else 0)

    concentration = (max_tip_rms / mean_non_tip_rms
                     if mean_non_tip_rms > 0 else 0)

    # --- FFT / Spectral analysis ---
    all_peaks = []
    all_q_factors = []
    spectra_for_coherence = []

    for i, series in enumerate(probe_series):
        if len(series) < 10:
            continue
        transient_skip = len(series) // transient_frac
        series_clean = series[transient_skip:]
        spectra_for_coherence.append(series_clean)

        freqs, amps = compute_fft_spectrum(series_clean, dt_sample)
        if len(freqs) == 0:
            continue

        peaks = find_peaks(freqs, amps, threshold_frac=0.10)
        for pf, pa in peaks:
            q = compute_q_factor(freqs, amps, pf, pa)
            all_peaks.append((pf, pa))
            all_q_factors.append(q)

    # Phase coherence
    phase_coherence = compute_phase_coherence(spectra_for_coherence)

    # Deduplicate peaks (merge within 5%)
    unique_peaks = []
    used = set()
    for i, (pf, pa) in enumerate(all_peaks):
        if i in used:
            continue
        cluster_f = [pf]
        cluster_a = [pa]
        for j in range(i + 1, len(all_peaks)):
            if j in used:
                continue
            if abs(all_peaks[j][0] - pf) / max(pf, 1e-30) < 0.05:
                cluster_f.append(all_peaks[j][0])
                cluster_a.append(all_peaks[j][1])
                used.add(j)
        unique_peaks.append((float(np.mean(cluster_f)),
                             float(np.max(cluster_a))))
    unique_peaks.sort(key=lambda x: -x[1])

    mode_count = len(unique_peaks)

    peak_q_factors = [round(float(q), 2) for q in all_q_factors[:10]]
    q_max = max(peak_q_factors) if peak_q_factors else 0

    resonance_spectrum = [
        {"frequency": round(f, 4), "amplitude": round(a, 8)}
        for f, a in unique_peaks[:20]
    ]

    # --- Energy buildup ---
    energy_arr = np.array(energy_series)
    max_energy = float(np.max(energy_arr)) if len(energy_arr) > 0 else 0
    final_energy = float(energy_arr[-1]) if len(energy_arr) > 0 else 0
    energy_accumulation = max_energy / initial_energy if initial_energy > 0 else 0

    # Energy at 10 evenly spaced checkpoints for the buildup curve
    n_e = len(energy_arr)
    energy_checkpoints = []
    if n_e > 0:
        for cp in range(10):
            idx = min(int(cp * n_e / 10), n_e - 1)
            energy_checkpoints.append({
                "step": idx * record_every,
                "energy": float(energy_arr[idx]),
            })
        energy_checkpoints.append({
            "step": (n_e - 1) * record_every,
            "energy": float(energy_arr[-1]),
        })

    # --- Merit figure ---
    merit = concentration * phase_coherence * q_max

    result = {
        "config": config_name,
        "source_type": source_type,
        "material": material,
        "group": group,
        "n_probes": len(probes),
        "n_interior": n_interior,
        "n_wall": n_wall,
        "grid_N": N,
        "steps": steps,
        "dx_mm": round(dx * 1e3, 4),
        "f0_GHz": round(f0 / 1e9, 4),
        "pulse_spacing_steps": pulse_spacing if source_type == "pulse_train" else None,
        # Concentration
        "max_tip_rms": max_tip_rms,
        "mean_non_tip_rms": mean_non_tip_rms,
        "concentration_ratio": round(concentration, 4),
        "max_rms": max_rms,
        "mean_rms": mean_rms,
        # Spectral
        "resonance_spectrum": resonance_spectrum,
        "mode_count": mode_count,
        "peak_Q_factors": peak_q_factors,
        "Q_max": q_max,
        "phase_coherence": round(phase_coherence, 6),
        # Energy buildup
        "initial_energy": initial_energy,
        "max_energy": max_energy,
        "final_energy": final_energy,
        "energy_accumulation_ratio": round(energy_accumulation, 4),
        "energy_checkpoints": energy_checkpoints,
        # Merit
        "merit_figure": round(merit, 4),
        # Timing
        "elapsed_s": round(elapsed, 1),
        # Per-probe detail
        "per_probe_rms": {k: round(v, 8) for k, v in probe_rms.items()},
    }

    print(f"    Concentration: {concentration:.1f}x | Coherence: {phase_coherence:.3f}")
    print(f"    Modes: {mode_count} | Q_max: {q_max:.1f}")
    print(f"    Energy accum: {energy_accumulation:.2f}x "
          f"(max={max_energy:.3e}, initial={initial_energy:.3e})")
    print(f"    MERIT = {concentration:.1f} x {phase_coherence:.3f} "
          f"x {q_max:.1f} = {merit:.1f}")
    print(f"    {elapsed:.1f}s")

    return result


# ==============================================================================
# COMPARISON TABLE
# ==============================================================================

def print_comparison_table(results):
    """Print ranked comparison table."""
    print(f"\n{'=' * 160}")
    print("HPC-036: ELECTROSTATIC FUSION PLATE -- COMPARISON TABLE")
    print(f"{'=' * 160}")
    print(f"{'Rank':>4} {'Config':>6} {'Source':>14} {'Material':>10} "
          f"{'Group':>12} {'Probes':>6} {'Conc':>8} {'Coher':>7} "
          f"{'Qmax':>7} {'Modes':>6} {'E_accum':>9} "
          f"{'MERIT':>12} {'Time':>6}")
    print("-" * 160)

    ranked = sorted(results, key=lambda r: r.get("merit_figure", 0),
                    reverse=True)

    # Print by group
    for grp_name in ["Reference", "Pulsed", "Convergence"]:
        grp = [r for r in ranked if r.get("group") == grp_name]
        if grp:
            print(f"\n  --- {grp_name.upper()} ---")
            for i, r in enumerate(grp):
                _print_row(i + 1, r)

    # Overall ranking
    print(f"\n  --- OVERALL RANKING ---")
    for i, r in enumerate(ranked):
        _print_row(i + 1, r)

    if ranked:
        winner = ranked[0]
        print(f"\n  WINNER: {winner['config']} ({winner['source_type']}/{winner['material']}) "
              f"MERIT = {winner.get('merit_figure', 0):.1f}")


def _print_row(rank, r):
    """Print a single result row."""
    print(f"{rank:>4} {r['config']:>6} {r.get('source_type', ''):>14} "
          f"{r.get('material', ''):>10} {r.get('group', ''):>12} "
          f"{r.get('n_probes', 0):>6} "
          f"{r.get('concentration_ratio', 0):>7.1f}x "
          f"{r.get('phase_coherence', 0):>7.3f} "
          f"{r.get('Q_max', 0):>7.1f} "
          f"{r.get('mode_count', 0):>6} "
          f"{r.get('energy_accumulation_ratio', 0):>8.2f}x "
          f"{r.get('merit_figure', 0):>12.1f} "
          f"{r.get('elapsed_s', 0):>5.1f}s")


def print_pulsed_vs_continuous(results):
    """Compare pulsed configs against continuous baseline (R3)."""
    result_dict = {r["config"]: r for r in results}
    r3 = result_dict.get("R3")
    if not r3:
        print("\n  (R3 continuous baseline missing -- cannot compare)")
        return

    r3_merit = r3.get("merit_figure", 0)
    print(f"\n{'=' * 120}")
    print(f"PULSED vs CONTINUOUS BASELINE (R3: merit={r3_merit:.1f})")
    print(f"{'=' * 120}")
    print(f"{'Config':>6} {'Source':>14} {'Material':>10} "
          f"{'Merit':>10} {'vs R3':>8} {'E_accum':>9} {'Conc':>8}")
    print("-" * 120)

    pulsed = [r for r in results if r["config"] != "R3" and r["config"] != "R4"]
    for r in sorted(pulsed, key=lambda x: x.get("merit_figure", 0), reverse=True):
        m = r.get("merit_figure", 0)
        ratio = m / r3_merit if r3_merit > 0 else 0
        print(f"{r['config']:>6} {r.get('source_type', ''):>14} "
              f"{r.get('material', ''):>10} "
              f"{m:>10.1f} {ratio:>7.2f}x "
              f"{r.get('energy_accumulation_ratio', 0):>8.2f}x "
              f"{r.get('concentration_ratio', 0):>7.1f}x")

    # Check prediction 1: pulse train exceeds continuous?
    p2 = result_dict.get("P2")
    if p2 and r3:
        p2m = p2.get("merit_figure", 0)
        r3m = r3.get("merit_figure", 0)
        ratio = p2m / r3m if r3m > 0 else 0
        verdict = "CONFIRMED" if ratio > 1.0 else "FALSIFIED"
        print(f"\n  PREDICTION 1: Pulse train > continuous? "
              f"P2/R3 = {ratio:.2f}x --> {verdict}")

    # Check prediction 2: BCC-like retains more total energy?
    p2 = result_dict.get("P2")
    p3 = result_dict.get("P3")
    if p2 and p3:
        e_p2 = p2.get("energy_accumulation_ratio", 0)
        e_p3 = p3.get("energy_accumulation_ratio", 0)
        verdict = "CONFIRMED" if e_p3 > e_p2 else "FALSIFIED"
        print(f"  PREDICTION 2: BCC retains more energy? "
              f"P3={e_p3:.2f}x vs P2={e_p2:.2f}x --> {verdict}")

    # Check prediction 3: Diamond sharper peaks but lower Q?
    p2 = result_dict.get("P2")
    p4 = result_dict.get("P4")
    if p2 and p4:
        q_p2 = p2.get("Q_max", 0)
        q_p4 = p4.get("Q_max", 0)
        m_p4 = p4.get("mode_count", 0)
        m_p2 = p2.get("mode_count", 0)
        print(f"  PREDICTION 3: Diamond = fewer modes, different Q? "
              f"P4 modes={m_p4} Q={q_p4:.1f} vs P2 modes={m_p2} Q={q_p2:.1f}")

    # Check prediction 4: convergence sphere amplifies?
    p2 = result_dict.get("P2")
    p7 = result_dict.get("P7")
    if p2 and p7:
        c_p2 = p2.get("concentration_ratio", 0)
        c_p7 = p7.get("concentration_ratio", 0)
        verdict = "CONFIRMED" if c_p7 > c_p2 else "FALSIFIED"
        print(f"  PREDICTION 4: Convergence sphere amplifies? "
              f"P7={c_p7:.1f}x vs P2={c_p2:.1f}x --> {verdict}")

    # Check prediction 5: chirped self-tunes?
    p5 = result_dict.get("P5")
    if p5 and r3:
        m_p5 = p5.get("merit_figure", 0)
        ratio = m_p5 / r3m if r3m > 0 else 0
        print(f"  PREDICTION 5: Chirped self-tunes? "
              f"P5/R3 = {ratio:.2f}x")


def print_material_comparison(results):
    """Compare wall material effects."""
    result_dict = {r["config"]: r for r in results}

    print(f"\n{'=' * 120}")
    print("WALL MATERIAL COMPARISON")
    print(f"{'=' * 120}")

    pairs = [
        ("P2", "P3", "P4", "Pulse train: perfect vs BCC vs diamond"),
        ("P5", "P6", None, "Chirped: perfect vs BCC"),
        ("P7", "P8", None, "Convergence + pulse train: perfect vs BCC"),
    ]

    for a_key, b_key, c_key, desc in pairs:
        a = result_dict.get(a_key)
        b = result_dict.get(b_key)
        c = result_dict.get(c_key) if c_key else None
        if a and b:
            print(f"\n  {desc}:")
            print(f"    {a_key} ({a['material']:>8}): merit={a['merit_figure']:.1f}, "
                  f"conc={a['concentration_ratio']:.1f}x, "
                  f"Q={a['Q_max']:.1f}, E_accum={a['energy_accumulation_ratio']:.2f}x")
            print(f"    {b_key} ({b['material']:>8}): merit={b['merit_figure']:.1f}, "
                  f"conc={b['concentration_ratio']:.1f}x, "
                  f"Q={b['Q_max']:.1f}, E_accum={b['energy_accumulation_ratio']:.2f}x")
            if c:
                print(f"    {c_key} ({c['material']:>8}): merit={c['merit_figure']:.1f}, "
                      f"conc={c['concentration_ratio']:.1f}x, "
                      f"Q={c['Q_max']:.1f}, E_accum={c['energy_accumulation_ratio']:.2f}x")


# ==============================================================================
# MAIN
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="HPC-036: Electrostatic Fusion Plate -- "
                    "Miniaturized C5 with Pulsed Source")
    parser.add_argument("--grid", type=int, default=128,
                        help="Grid size N for NxNxN FDTD (default: 128)")
    parser.add_argument("--steps", type=int, default=8000,
                        help="FDTD time steps per config (default: 8000)")
    args = parser.parse_args()

    N = args.grid
    steps = args.steps

    print("=" * 80)
    print("HPC-036: ELECTROSTATIC FUSION PLATE")
    print("     Miniaturized C5 with Pulsed Source")
    print("=" * 80)
    print(f"  Grid: {N}^3 = {N**3:,} cells")
    print(f"  Steps: {steps} per configuration")
    print(f"  Date: {datetime.now(timezone.utc).isoformat()}")
    print(f"  Engine: EMFDTD3D (Yee algorithm, Maxwell's equations)")
    print(f"  Physical scale: {PLATE_DIAMETER_M*100:.0f}cm plate diameter, "
          f"dx={PLATE_DIAMETER_M/N*1e3:.3f}mm")
    dx_tmp = PLATE_DIAMETER_M / N
    f0_tmp = C_LIGHT / (2 * PLATE_DIAMETER_M)
    print(f"  Fundamental: f0 = {f0_tmp/1e9:.3f} GHz")
    print(f"  Configurations: {len(CONFIG_DEFS)} total "
          f"(8 pulsed/convergence + 4 reference)")
    print(f"  Merit: concentration x coherence x Q_max")
    print("=" * 80)

    est_per_config = 60 * (N / 64) ** 3 * (steps / 3000)
    n_configs = len(CONFIG_DEFS)
    print(f"  Estimated runtime: {n_configs} configs x ~{est_per_config:.0f}s "
          f"= ~{n_configs * est_per_config / 60:.0f} min")
    print()

    # Pre-build geometries (reuse masks across configs with same geometry)
    print("Building geometry masks...")
    t_build = time_mod.monotonic()

    geom_cache = {}

    # C5 without convergence sphere
    print("  C5 (no convergence sphere)...")
    wall_c5, probes_c5, labels_c5, interior_c5 = \
        build_C5_torus_bicone_chain(N, add_convergence_sphere=False)
    geom_cache["c5"] = (wall_c5, probes_c5, labels_c5, interior_c5)

    # C5 with convergence sphere
    print("  C5 + convergence sphere...")
    wall_c5s, probes_c5s, labels_c5s, interior_c5s = \
        build_C5_torus_bicone_chain(N, add_convergence_sphere=True)
    geom_cache["c5_sphere"] = (wall_c5s, probes_c5s, labels_c5s, interior_c5s)

    # Plain torus
    print("  Plain torus...")
    wall_tor, probes_tor, labels_tor, interior_tor = build_plain_torus(N)
    geom_cache["torus"] = (wall_tor, probes_tor, labels_tor, interior_tor)

    # Plain sphere
    print("  Plain sphere...")
    wall_sph, probes_sph, labels_sph, interior_sph = build_plain_sphere(N)
    geom_cache["sphere"] = (wall_sph, probes_sph, labels_sph, interior_sph)

    build_elapsed = time_mod.monotonic() - t_build
    print(f"  Geometry build: {build_elapsed:.1f}s\n")

    # =========================================================================
    # RUN CONFIGURATIONS
    # =========================================================================
    results = []
    total_start = time_mod.monotonic()

    for cfg_name, geom_key, material, src_type, has_sphere, group in CONFIG_DEFS:
        print(f"\n{'=' * 60}")
        print(f"CONFIG {cfg_name}: {geom_key} / {src_type} / {material}"
              f"{' + convergence sphere' if has_sphere else ''}")
        print(f"{'=' * 60}")

        # Select geometry
        if has_sphere:
            cache_key = "c5_sphere"
        else:
            cache_key = geom_key
        if cache_key not in geom_cache:
            print(f"  ERROR: unknown geometry key '{cache_key}'")
            continue

        wall, probes, labels, interior = geom_cache[cache_key]

        try:
            r = run_pulsed_simulation(
                config_name=cfg_name,
                wall_mask=wall.copy(),
                probes=list(probes),
                probe_labels=list(labels),
                interior_mask=interior,
                N=N,
                steps=steps,
                source_type=src_type,
                material=material,
                group=group,
            )
            if r:
                results.append(r)

                # Save per-config JSON immediately
                cfg_path = RESULTS_DIR / f"{cfg_name}_{geom_key}_{src_type}_{material}.json"
                with open(cfg_path, "w") as f:
                    json.dump(r, f, indent=2, default=str)
                print(f"    Saved: {cfg_path.name}")

        except Exception as e:
            print(f"    ERROR: {e}")
            traceback.print_exc()

    # =========================================================================
    # RESULTS
    # =========================================================================
    total_elapsed = time_mod.monotonic() - total_start

    print(f"\n{'=' * 80}")
    print(f"COMPLETED: {len(results)}/{len(CONFIG_DEFS)} configurations in "
          f"{total_elapsed / 60:.1f} min ({total_elapsed:.0f}s)")
    print(f"{'=' * 80}")

    if results:
        print_comparison_table(results)
        print_pulsed_vs_continuous(results)
        print_material_comparison(results)

    # =========================================================================
    # FALSIFICATION CHECK
    # =========================================================================
    result_dict = {r["config"]: r for r in results}
    r3 = result_dict.get("R3")
    p2 = result_dict.get("P2")

    if r3 and p2:
        ratio = (p2.get("merit_figure", 0) /
                 r3.get("merit_figure", 1) if r3.get("merit_figure", 0) > 0 else 0)
        if ratio < 0.5:
            print("\n  FALSIFICATION: Pulse train merit < 0.5x continuous. "
                  "Pulsing destroys resonance at this grid resolution.")

    # Material effect check
    p2 = result_dict.get("P2")
    p3 = result_dict.get("P3")
    p4 = result_dict.get("P4")
    if p2 and p3 and p4:
        merits = [p2.get("merit_figure", 0), p3.get("merit_figure", 0),
                  p4.get("merit_figure", 0)]
        if max(merits) > 0 and (max(merits) - min(merits)) / max(merits) < 0.05:
            print("\n  FALSIFICATION: Wall material has <5% effect on merit. "
                  "Simulation resolution may be insufficient for material modeling.")

    # =========================================================================
    # SAVE SUMMARY
    # =========================================================================
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    summary_path = RESULTS_DIR / f"hpc036_summary_{timestamp}.json"
    summary = {
        "test": "HPC-036",
        "description": "Electrostatic Fusion Plate -- "
                       "Miniaturized C5 with Pulsed Source",
        "date": datetime.now(timezone.utc).isoformat(),
        "parameters": {
            "grid": N,
            "steps": steps,
            "plate_diameter_m": PLATE_DIAMETER_M,
            "dx_mm": round(PLATE_DIAMETER_M / N * 1e3, 4),
            "f0_GHz": round(C_LIGHT / (2 * PLATE_DIAMETER_M) / 1e9, 4),
            "n_configurations": len(results),
        },
        "total_elapsed_s": round(total_elapsed, 1),
        "results": results,
    }
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2, default=str)
    print(f"\nSummary saved: {summary_path}")
    print(f"Per-config files: {RESULTS_DIR}/")
    print(f"\nOUTPUT-AGNOSTIC. DATA SHOWS WHAT IT SHOWS.")


if __name__ == "__main__":
    main()
