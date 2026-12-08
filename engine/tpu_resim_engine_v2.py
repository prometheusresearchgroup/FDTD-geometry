"""TPU re-sim engine v2 — extends EMFDTD3D with per-cell material support.

Created 2026-05-12. Subclasses v1 EMFDTD3D (in tpu_resim_engine.py) and adds:

  1. Per-cell relative permittivity (eps_r_grid)
  2. Per-cell ohmic conductivity (sigma_grid)
  3. Per-cell Drude dispersive medium via the auxiliary-differential-equation
     (ADE) method (drude_omega_p_grid, drude_gamma_grid)
  4. PEC mask (compat with v1's set_conductor which uses sigma=1e7)
  5. Phase-preserving field probes (added 2026-05-14): field_component_at
     returns signed Ex/Ey/Ez (no DC-bin artifact under FFT); field_vector_at
     returns the full (Ex, Ey, Ez) tuple. Resolves engine_gaps.md gap #2.
     v1's field_magnitude_at remains the default for backward-compat.
  6. H-field probes + Poynting vector (added 2026-05-14): field_h_component_at,
     field_h_vector_at, poynting_vector_at unlock magnonic / spin-wave
     analysis, mixed E-H mode characterization, and directional energy-flow
     measurements (S = E × H). Half the EM toolkit was previously sitting
     idle. Addresses session checklist E1-E3.

CONTRACT (binding — see STRATEGY_wall_material_build_2026_05_12.md):

  - With all material grids None, v2 reproduces v1 to <= 1e-10 relative error.
  - PEC cells: tangential E forced to zero (sigma=1e7 to match v1 set_conductor).
  - Lossy dielectric: standard semi-implicit Yee update with per-cell eps, sigma.
  - Drude cells: ADE update,
        J^{n+1} = ((2 - gamma*dt)/(2 + gamma*dt)) J^n
                + (2 eps0 omega_p^2 dt/(2 + gamma*dt)) E^n
        E^{n+1} = E^n + (dt/eps0)*(curl(H) - J^{n+1/2})
    where J^{n+1/2} = 0.5*(J^n + J^{n+1}).
  - Stability: raise ValueError if max(omega_p)*dt > 1.8 (10% margin under 2.0).

The v1 engine remains untouched. Running JJ sweep is unaffected.

DESIGN NOTES / CHOICES (documented per STRATEGY contract — flagged in report):

  * pec_mask interpretation. STRATEGY says "True where conductor is perfect"
    but the v1 engine itself uses sigma=1e7 (not literal PEC). To make
    backward compatibility exact (the binding test #1), v2's pec_mask path
    sets sigma=1e7 at those cells — identical to v1.set_conductor. True
    E_tangential=0 would change cavity Q slightly and break v1 equivalence.

  * J grid placement. Drude J has three components (Jx, Jy, Jz) co-located
    with the corresponding Yee E components. We sample drude_omega_p_grid
    and drude_gamma_grid as cell-centered properties (same as eps_r_grid in
    v1), reused for each E component. Sub-cell material variation is below
    Yee resolution anyway.

  * Update sequence per timestep:
        1. H update (standard Yee curl-E)
        2. E update via lossy semi-implicit form with curl(H) AND
           the Drude J contribution (treated as an additional current term).
           For Drude cells we use ADE: first compute J^{n+1} from J^n, E^n,
           then update E using curl(H) - 0.5*(J^n + J^{n+1}).
"""

from __future__ import annotations

import math
import numpy as np

# Import v1 engine — never modify it.
from tpu_resim_engine import (
    EMFDTD3D,
    C_LIGHT,
    MU_0,
    EPS_0,
    PHI,
    get_icosahedron_faces,
    get_octahedron_faces,
    get_tetrahedron_faces,
    build_polyhedral_cavity,
    get_vertex_positions,
    injection_continuous,
    injection_gaussian,
    injection_pulsed_ft,
)


# Sigma value used by v1's set_conductor — match it exactly for PEC compat.
V1_PEC_SIGMA = 1e7


class EMFDTD3DMaterial(EMFDTD3D):
    """v2 engine: EMFDTD3D + per-cell eps_r / sigma / Drude.

    Backward-compat path (all material grids None): falls through to v1
    update logic exactly. With material grids provided, uses extended
    update equations.
    """

    def __init__(
        self,
        Nx,
        Ny,
        Nz,
        dx,
        dt=None,
        pec_mask=None,
        eps_r_grid=None,
        sigma_grid=None,
        drude_omega_p_grid=None,
        drude_gamma_grid=None,
        lorentz_omega_0_grid=None,
        lorentz_omega_p_grid=None,
        lorentz_gamma_grid=None,
        pml_thickness=0,
        pml_m=4,
        pml_R0=1e-6,
    ):
        # Initialize v1 first (sets up Ex,Ey,Ez,Hx,Hy,Hz,eps_r,sigma,Ca,Cb,dt).
        super().__init__(Nx, Ny, Nz, dx, dt=dt)

        # Track whether ANY material extension is active.
        # When False, step() falls back to v1 logic for byte-equivalent output.
        self._material_active = False

        # Apply per-cell eps_r grid if provided.
        if eps_r_grid is not None:
            arr = np.asarray(eps_r_grid, dtype=np.float32)
            if arr.shape != (Nx, Ny, Nz):
                raise ValueError(f"eps_r_grid shape {arr.shape} != ({Nx},{Ny},{Nz})")
            self.eps_r[:] = arr
            self._material_active = True

        # Apply per-cell sigma grid if provided.
        if sigma_grid is not None:
            arr = np.asarray(sigma_grid, dtype=np.float32)
            if arr.shape != (Nx, Ny, Nz):
                raise ValueError(f"sigma_grid shape {arr.shape} != ({Nx},{Ny},{Nz})")
            self.sigma[:] = arr
            self._material_active = True

        # PEC mask -> sigma = V1_PEC_SIGMA at those cells (matches v1 set_conductor).
        if pec_mask is not None:
            mask = np.asarray(pec_mask, dtype=bool)
            if mask.shape != (Nx, Ny, Nz):
                raise ValueError(f"pec_mask shape {mask.shape} != ({Nx},{Ny},{Nz})")
            self.sigma[mask] = V1_PEC_SIGMA
            self._material_active = True

        # Drude state setup.
        self._drude_active = False
        if drude_omega_p_grid is not None:
            omp = np.asarray(drude_omega_p_grid, dtype=np.float64)
            if omp.shape != (Nx, Ny, Nz):
                raise ValueError(f"drude_omega_p_grid shape {omp.shape} != ({Nx},{Ny},{Nz})")
            if drude_gamma_grid is None:
                gam = np.zeros((Nx, Ny, Nz), dtype=np.float64)
            else:
                gam = np.asarray(drude_gamma_grid, dtype=np.float64)
                if gam.shape != (Nx, Ny, Nz):
                    raise ValueError(
                        f"drude_gamma_grid shape {gam.shape} != ({Nx},{Ny},{Nz})")

            # Stability check: omega_p * dt < 1.8 (10% under the 2.0 limit).
            max_omp_dt = float(np.max(omp) * self.dt)
            if max_omp_dt > 1.8:
                raise ValueError(
                    f"Drude stability violated: max(omega_p)*dt = {max_omp_dt:.3f} "
                    f"> 1.8 (CFL limit 2.0 with 10% margin). "
                    f"Reduce dt or omega_p. dt={self.dt:.3e}, max(omega_p)={np.max(omp):.3e}"
                )

            self._omp = omp.astype(np.float32)
            self._gam = gam.astype(np.float32)
            self._drude_mask = (self._omp > 0.0)
            # Pre-compute ADE coefficients per cell.
            #   J^{n+1} = aJ * J^n + bJ * E^n
            # with
            #   aJ = (2 - gamma*dt)/(2 + gamma*dt)
            #   bJ = (2 eps0 omega_p^2 dt)/(2 + gamma*dt)
            dt = self.dt
            denom = 2.0 + self._gam * dt
            self._aJ = ((2.0 - self._gam * dt) / denom).astype(np.float32)
            self._bJ = ((2.0 * EPS_0 * self._omp * self._omp * dt) / denom).astype(np.float32)
            # Zero coefficients where there is no Drude (so plain cells are
            # unaffected — though we also gate with _drude_mask).
            self._aJ[~self._drude_mask] = 0.0
            self._bJ[~self._drude_mask] = 0.0

            # Polarization current on the same staggered grid as E.
            self.Jx = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Jy = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Jz = np.zeros((Nx, Ny, Nz), dtype=np.float32)

            self._drude_active = True
            self._material_active = True

        # Lorentz state setup (added 2026-05-15 for amorphous-cell engine
        # extension, gap #3c in data/engine_gaps.md). Lorentz dispersion is the
        # bound-electron analogue of Drude: P obeys a second-order ODE with a
        # restoring-force term omega_0^2:
        #
        #   d^2P/dt^2 + gamma * dP/dt + omega_0^2 * P = eps_0 * omega_p^2 * E
        #
        # Drude is the special case omega_0 = 0. ADE discretization (centered
        # second-order, Joseph-Hagness 1991 form):
        #
        #   P^{n+1} = alpha * P^n + beta * P^{n-1} + xi * E^n
        #
        # with
        #   alpha = (2 - omega_0^2 * dt^2) / (1 + gamma * dt / 2)
        #   beta  = -(1 - gamma * dt / 2)  / (1 + gamma * dt / 2)
        #   xi    = (eps_0 * omega_p^2 * dt^2) / (1 + gamma * dt / 2)
        #
        # E update uses the equivalent polarization current
        #   J_lorentz^{n+1/2} = (P^{n+1} - P^{n-1}) / (2 dt)   (centered).
        #
        # Use cases:
        #   - Amorphous metallic glass (BMG) bound-electron resonance bands
        #   - Frequency-selective absorbers (Lorentz with single resonance)
        #   - Sellmeier-class transparent dielectrics (sum of Lorentz poles —
        #     this single-pole-per-cell version covers most BMG/glass needs;
        #     multi-pole would generalize to UV-visible if ever needed)
        #   - Composite chamber photon harvest / consumption with BMG infill
        self._lorentz_active = False
        if lorentz_omega_p_grid is not None:
            lomp = np.asarray(lorentz_omega_p_grid, dtype=np.float64)
            if lomp.shape != (Nx, Ny, Nz):
                raise ValueError(
                    f"lorentz_omega_p_grid shape {lomp.shape} != ({Nx},{Ny},{Nz})")
            if lorentz_omega_0_grid is None:
                raise ValueError(
                    "lorentz_omega_0_grid is required when lorentz_omega_p_grid is "
                    "provided. (Pass omega_0=0 explicitly to recover Drude — but "
                    "use drude_omega_p_grid for that case, not lorentz.)")
            lom0 = np.asarray(lorentz_omega_0_grid, dtype=np.float64)
            if lom0.shape != (Nx, Ny, Nz):
                raise ValueError(
                    f"lorentz_omega_0_grid shape {lom0.shape} != ({Nx},{Ny},{Nz})")
            if lorentz_gamma_grid is None:
                lgam = np.zeros((Nx, Ny, Nz), dtype=np.float64)
            else:
                lgam = np.asarray(lorentz_gamma_grid, dtype=np.float64)
                if lgam.shape != (Nx, Ny, Nz):
                    raise ValueError(
                        f"lorentz_gamma_grid shape {lgam.shape} != ({Nx},{Ny},{Nz})")

            # Stability checks. Lorentz needs:
            #   - omega_0 * dt < 2  (CFL-like for the second-order ODE)
            #   - omega_p * dt < 2  (same as Drude)
            #   - gamma   * dt < 2  (damping CFL)
            # Use 1.8 (10% margin) to match Drude's convention.
            max_lom0_dt = float(np.max(lom0) * self.dt)
            max_lomp_dt = float(np.max(lomp) * self.dt)
            max_lgam_dt = float(np.max(lgam) * self.dt)
            for label, val in (("omega_0", max_lom0_dt),
                               ("omega_p", max_lomp_dt),
                               ("gamma",   max_lgam_dt)):
                if val > 1.8:
                    raise ValueError(
                        f"Lorentz stability violated: max({label})*dt = {val:.3f} "
                        f"> 1.8 (CFL limit 2.0 with 10% margin). "
                        f"Reduce dt or {label}. dt={self.dt:.3e}.")

            self._lom0 = lom0.astype(np.float32)
            self._lomp = lomp.astype(np.float32)
            self._lgam = lgam.astype(np.float32)
            self._lorentz_mask = (self._lomp > 0.0)

            # Pre-compute ADE coefficients per cell.
            dt = self.dt
            denom = 1.0 + self._lgam * dt / 2.0
            self._alpha = ((2.0 - self._lom0 * self._lom0 * dt * dt) / denom).astype(np.float32)
            self._beta  = (-(1.0 - self._lgam * dt / 2.0) / denom).astype(np.float32)
            self._xi    = ((EPS_0 * self._lomp * self._lomp * dt * dt) / denom).astype(np.float32)
            # Zero coefficients on non-Lorentz cells.
            self._alpha[~self._lorentz_mask] = 0.0
            self._beta[~self._lorentz_mask]  = 0.0
            self._xi[~self._lorentz_mask]    = 0.0

            # Polarization state (P^n and P^{n-1}) on the same staggered
            # grid as E.
            self.Px = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Py = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Pz = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Px_prev = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Py_prev = np.zeros((Nx, Ny, Nz), dtype=np.float32)
            self.Pz_prev = np.zeros((Nx, Ny, Nz), dtype=np.float32)

            # Cache 1/(2*dt) for the J_lorentz half-step formula.
            self._half_inv_dt = np.float32(1.0 / (2.0 * dt))

            self._lorentz_active = True
            self._material_active = True

        # Post-step hook list (added 2026-05-15, gap #3b in data/engine_gaps.md).
        # Hooks are callables `fn(sim)` invoked at the end of each step(), AFTER
        # the dispatched update has run. Use case: Fink time-reversal mirror
        # injection — the recorded snapshot must be applied AFTER the step (or
        # the next H-curl-E would not see it). add_post_step_hook /
        # clear_post_step_hooks manage this list. Empty list short-circuits to
        # no overhead in the common no-hook case.
        self._post_step_hooks = []

        # Recompute Ca, Cb with possibly-updated eps_r and sigma.
        if self._material_active:
            self._compute_coefficients()

        # Berenger split-field PML setup (added 2026-05-15 for amorphous-cell
        # engine extension, gap #3a in data/engine_gaps.md).
        #
        # Berenger 1994 split-field formulation. Each E and H component is
        # split into two sub-components — one per transverse partial
        # derivative — and each sub-component absorbs along its own axis:
        #
        #   Ex = Exy + Exz     Hx = Hxy + Hxz
        #   Ey = Eyz + Eyx     Hy = Hyz + Hyx
        #   Ez = Ezx + Ezy     Hz = Hzx + Hzy
        #
        # In the interior (σ_pml = 0) the split fields satisfy the standard
        # Yee update; in the PML layers (σ_pml > 0) they decay exponentially.
        # The matching condition σ*/μ_0 = σ/ε_0 gives reflectionless transit
        # across the interior↔PML boundary at every angle and frequency
        # (continuous PML; the discrete grid introduces a small staircase
        # error, controlled by polynomial grading).
        #
        # Parameters:
        #   pml_thickness : int, # cells of PML layer per boundary (each axis)
        #   pml_m         : int, polynomial grading order (3-4 typical)
        #   pml_R0        : float, theoretical reflection coefficient at
        #                   normal incidence (1e-6 typical → σ_max derived)
        #
        # FIRST-CUT RESTRICTIONS (will be relaxed in v2 of PML):
        #   - PML mutually exclusive with Drude/Lorentz dispersive media on
        #     the same cells. Place dispersive media in the interior only.
        #   - PML cells should be vacuum (eps_r=1, sigma=0) for clean
        #     impedance matching; materials in PML cells will reflect.
        #
        # Memory cost per (Nx, Ny, Nz) grid:
        #   - 12 split-field arrays × 4 bytes = 48 bytes/cell
        #   - 6 E coefficient arrays (3D) × 4 bytes = 24 bytes/cell
        #   - 6 H coefficient arrays (1D-broadcast) ≈ 0
        #   Total: 72 bytes/cell extra.
        #   For 128³: ~150 MB. For 200³: ~575 MB.
        self._pml_active = False
        if pml_thickness > 0:
            pml_thickness = int(pml_thickness)
            if drude_omega_p_grid is not None:
                raise ValueError(
                    "First-cut PML is mutually exclusive with Drude. Place "
                    "Drude cells in the interior region only and rebuild without "
                    "drude_*_grid in PML cells (or use pml_thickness=0).")
            if lorentz_omega_p_grid is not None:
                raise ValueError(
                    "First-cut PML is mutually exclusive with Lorentz. Place "
                    "Lorentz cells in the interior region only and rebuild without "
                    "lorentz_*_grid in PML cells (or use pml_thickness=0).")
            if 2 * pml_thickness >= min(Nx, Ny, Nz):
                raise ValueError(
                    f"pml_thickness {pml_thickness} too large for grid "
                    f"({Nx},{Ny},{Nz}); must be < min/2.")

            self._pml_thickness = pml_thickness
            self._pml_m = int(pml_m)
            self._pml_R0 = float(pml_R0)

            d_phys = pml_thickness * dx
            sigma_max = (-(self._pml_m + 1) * EPS_0 * C_LIGHT *
                         math.log(self._pml_R0) / (2.0 * d_phys))

            # Per-axis electric conductivity profiles.
            self._pml_sig_x = self._make_pml_profile(
                Nx, pml_thickness, sigma_max, self._pml_m)
            self._pml_sig_y = self._make_pml_profile(
                Ny, pml_thickness, sigma_max, self._pml_m)
            self._pml_sig_z = self._make_pml_profile(
                Nz, pml_thickness, sigma_max, self._pml_m)

            # Magnetic conductivity by Berenger matching σ* = σ * (μ_0/ε_0).
            ratio = MU_0 / EPS_0
            self._pml_sigm_x = self._pml_sig_x * ratio
            self._pml_sigm_y = self._pml_sig_y * ratio
            self._pml_sigm_z = self._pml_sig_z * ratio

            # Build coefficient arrays (E: 3D, depend on eps_r; H: 1D, μ const).
            self._build_pml_coefficients()

            # Allocate split-field arrays. Initialize so split sums equal the
            # (possibly nonzero) starting field — split equally for first cut.
            self.Exy = (self.Ex * 0.5).astype(np.float32)
            self.Exz = (self.Ex * 0.5).astype(np.float32)
            self.Eyz = (self.Ey * 0.5).astype(np.float32)
            self.Eyx = (self.Ey * 0.5).astype(np.float32)
            self.Ezx = (self.Ez * 0.5).astype(np.float32)
            self.Ezy = (self.Ez * 0.5).astype(np.float32)
            self.Hxy = (self.Hx * 0.5).astype(np.float32)
            self.Hxz = (self.Hx * 0.5).astype(np.float32)
            self.Hyz = (self.Hy * 0.5).astype(np.float32)
            self.Hyx = (self.Hy * 0.5).astype(np.float32)
            self.Hzx = (self.Hz * 0.5).astype(np.float32)
            self.Hzy = (self.Hz * 0.5).astype(np.float32)

            self._pml_active = True
            self._material_active = True

    # ------------------------------------------------------------
    # PML helper builders.
    # ------------------------------------------------------------

    @staticmethod
    def _make_pml_profile(N, thickness, sigma_max, m):
        """Polynomial-graded conductivity profile along one axis.

        σ(d) = σ_max * (d/D)^m
        where d is depth into the PML (0 at interior interface, D=thickness*dx
        at the outermost cell). Cells [0, thickness) are the left PML; cells
        [N - thickness, N) are the right PML; interior cells have σ=0.

        The cell-centered position d_cell at index i in the LEFT PML is
        (thickness - i - 0.5) cells from the interior interface. We use
        (thickness - i) / thickness as a simple normalized depth — slightly
        conservative (cell at outermost has σ=σ_max).
        """
        sig = np.zeros(N, dtype=np.float64)
        if thickness <= 0:
            return sig
        for i in range(thickness):
            # Left layer: i=0 is outermost (fully absorbing), i=thickness-1
            # is innermost (just inside the interior).
            d_norm = (thickness - i) / thickness
            sig[i] = sigma_max * (d_norm ** m)
        for i in range(thickness):
            # Right layer: the i-th cell from the interior boundary into
            # the right PML; i=0 is innermost, i=thickness-1 is outermost.
            d_norm = (i + 1) / thickness
            sig[N - thickness + i] = sigma_max * (d_norm ** m)
        return sig

    def _build_pml_coefficients(self):
        """Pre-compute split-field update coefficients.

        E coefficients (Cax, Cay, Caz, Cbx, Cby, Cbz) are per-cell (3D)
        because they depend on eps_r AND material sigma AND the per-axis
        PML sigma. H coefficients (Dax, ..., Dbz) are 1D-broadcast-shape
        arrays because μ is constant — saves Nx*Ny*Nz floats per array.
        """
        Nx, Ny, Nz = self.Ex.shape
        dt, dx = self.dt, self.dx

        # 1D-broadcast PML sigma profiles.
        sig_x = self._pml_sig_x[:, None, None]   # (Nx, 1, 1)
        sig_y = self._pml_sig_y[None, :, None]   # (1, Ny, 1)
        sig_z = self._pml_sig_z[None, None, :]   # (1, 1, Nz)
        sigm_x = self._pml_sigm_x[:, None, None]
        sigm_y = self._pml_sigm_y[None, :, None]
        sigm_z = self._pml_sigm_z[None, None, :]

        eps = (self.eps_r * EPS_0).astype(np.float64)  # (Nx, Ny, Nz)
        sig_mat = self.sigma.astype(np.float64)         # (Nx, Ny, Nz)

        # Per-axis total electric conductivity (material + PML axis sigma).
        # Broadcasting: sig_mat (3D) + sig_a (1D-broadcast along axis a).
        sig_total_x = sig_mat + sig_x
        sig_total_y = sig_mat + sig_y
        sig_total_z = sig_mat + sig_z

        # E coefficients: semi-implicit form per Berenger.
        #   Ca_a = (1 - σ_a*dt/(2ε)) / (1 + σ_a*dt/(2ε))
        #   Cb_a = (dt/ε) / (1 + σ_a*dt/(2ε)) / dx
        denom_x = 1.0 + sig_total_x * dt / (2.0 * eps)
        denom_y = 1.0 + sig_total_y * dt / (2.0 * eps)
        denom_z = 1.0 + sig_total_z * dt / (2.0 * eps)
        self._Cax = ((1.0 - sig_total_x * dt / (2.0 * eps)) / denom_x).astype(np.float32)
        self._Cay = ((1.0 - sig_total_y * dt / (2.0 * eps)) / denom_y).astype(np.float32)
        self._Caz = ((1.0 - sig_total_z * dt / (2.0 * eps)) / denom_z).astype(np.float32)
        self._Cbx = ((dt / eps) / denom_x / dx).astype(np.float32)
        self._Cby = ((dt / eps) / denom_y / dx).astype(np.float32)
        self._Cbz = ((dt / eps) / denom_z / dx).astype(np.float32)

        # H coefficients: μ is constant.
        #   Da_a = (1 - σ*_a*dt/(2μ)) / (1 + σ*_a*dt/(2μ))
        #   Db_a = (dt/μ) / (1 + σ*_a*dt/(2μ)) / dx
        # Stored at 1D-broadcast shape (axis-only) — broadcast naturally.
        ddx = 1.0 + sigm_x * dt / (2.0 * MU_0)
        ddy = 1.0 + sigm_y * dt / (2.0 * MU_0)
        ddz = 1.0 + sigm_z * dt / (2.0 * MU_0)
        self._Dax = ((1.0 - sigm_x * dt / (2.0 * MU_0)) / ddx).astype(np.float32)
        self._Day = ((1.0 - sigm_y * dt / (2.0 * MU_0)) / ddy).astype(np.float32)
        self._Daz = ((1.0 - sigm_z * dt / (2.0 * MU_0)) / ddz).astype(np.float32)
        self._Dbx = ((dt / MU_0) / ddx / dx).astype(np.float32)
        self._Dby = ((dt / MU_0) / ddy / dx).astype(np.float32)
        self._Dbz = ((dt / MU_0) / ddz / dx).astype(np.float32)

    # ------------------------------------------------------------
    # Main stepping logic.
    # ------------------------------------------------------------

    def step(self):
        """Advance one timestep, then run any registered post-step hooks.

        Dispatch order (in `_dispatch_step`):
          1. No material extension active → v1 step (byte-identical).
          2. PML active → _step_with_pml (mutually exclusive with Drude/Lorentz
             on the same cells per first-cut restriction; PML wraps the whole
             grid so all updates go through the split-field path).
          3. Lossy dielectric only (no Drude, no Lorentz) → v1 step path
             (Ca/Cb already absorb per-cell eps_r + sigma).
          4. Drude only → _step_with_drude.
          5. Lorentz only → _step_with_lorentz.
          6. Both Drude and Lorentz → _step_with_drude_and_lorentz.

        After the dispatched update completes, post-step hooks run in
        registration order. Hooks are called as `hook(sim)`. Use these for
        Fink time-reversal mirror injection or any other "set field after
        the step has run" workflow — values applied here persist into the
        next step's H-curl-E (because H is updated from these E values
        first thing in the following step).
        """
        self._dispatch_step()
        if self._post_step_hooks:
            for hook in self._post_step_hooks:
                hook(self)

    def _dispatch_step(self):
        """Internal: route to the appropriate update path. No hook execution."""
        if not self._material_active:
            super().step()
            return

        if self._pml_active:
            self._step_with_pml()
            return

        if not (self._drude_active or self._lorentz_active):
            # Lossy-dielectric path: identical math to v1's step(), but Ca/Cb
            # already capture per-cell eps_r and sigma so the same code works.
            super().step()
            return

        if self._drude_active and self._lorentz_active:
            self._step_with_drude_and_lorentz()
            return

        if self._drude_active:
            self._step_with_drude()
            return

        # Lorentz only.
        self._step_with_lorentz()

    def _step_with_drude(self):
        """One Yee leapfrog step with Drude polarization-current update.

        Sequence:
          1. H^{n+1/2} update from E^n (same as v1).
          2. Save J^n.
          3. Compute J^{n+1} from J^n and E^n via ADE recursion.
          4. E^{n+1} update with curl(H^{n+1/2}) - J^{n+1/2}, where
             J^{n+1/2} = 0.5*(J^n + J^{n+1}).
        """
        dt, dx = self.dt, self.dx
        coeff_h = dt / (MU_0 * dx)

        # --- H update (identical to v1) ---
        self.Hx[:, :-1, :-1] -= coeff_h * (
            (self.Ez[:, 1:, :-1] - self.Ez[:, :-1, :-1]) -
            (self.Ey[:, :-1, 1:] - self.Ey[:, :-1, :-1]))
        self.Hy[:-1, :, :-1] -= coeff_h * (
            (self.Ex[:-1, :, 1:] - self.Ex[:-1, :, :-1]) -
            (self.Ez[1:, :, :-1] - self.Ez[:-1, :, :-1]))
        self.Hz[:-1, :-1, :] -= coeff_h * (
            (self.Ey[1:, :-1, :] - self.Ey[:-1, :-1, :]) -
            (self.Ex[:-1, 1:, :] - self.Ex[:-1, :-1, :]))

        # --- J update (ADE) ---
        # Need E^n BEFORE we overwrite it.  Use copies of E^n for J update.
        Ex_n = self.Ex
        Ey_n = self.Ey
        Ez_n = self.Ez

        # J^{n+1} = aJ * J^n + bJ * E^n
        Jx_new = self._aJ * self.Jx + self._bJ * Ex_n
        Jy_new = self._aJ * self.Jy + self._bJ * Ey_n
        Jz_new = self._aJ * self.Jz + self._bJ * Ez_n

        # J^{n+1/2} = average of n and n+1.
        Jx_half = 0.5 * (self.Jx + Jx_new)
        Jy_half = 0.5 * (self.Jy + Jy_new)
        Jz_half = 0.5 * (self.Jz + Jz_new)

        # --- E update with Drude current ---
        # Standard lossy form:  E^{n+1} = Ca*E^n + Cb * (curl(H) * dx - J_half * dx) ?
        # Care: Cb already absorbs (dt/eps)/dx. We need to subtract
        # (dt/eps) * J_half from the update — i.e. subtract dx*Cb*(J_half/...)?
        # Cleaner derivation:
        #
        #   E^{n+1} = Ca * E^n + Cb_dx * (curl(H) - J_half)
        #
        # where Cb_dx = (dt/eps)/(1+sigma*dt/(2*eps)).
        # But v1 stores Cb = Cb_dx / dx (the 1/dx is baked in because curl is
        # evaluated as raw finite differences without explicit /dx).  So:
        #
        #   E^{n+1} = Ca * E^n + Cb*(diff_H) - (Cb*dx)*J_half
        #
        # i.e. subtract Cb*dx*J_half.
        Ca, Cb = self.Ca, self.Cb
        Cb_dx = Cb * dx  # = (dt/eps)/(1+sigma*dt/(2*eps))

        # Ex update — depends on Hz and Hy curl, at indices [:, 1:, 1:].
        self.Ex[:, 1:, 1:] = (
            Ca[:, 1:, 1:] * self.Ex[:, 1:, 1:]
            + Cb[:, 1:, 1:] * (
                (self.Hz[:, 1:, 1:] - self.Hz[:, :-1, 1:])
                - (self.Hy[:, 1:, 1:] - self.Hy[:, 1:, :-1])
            )
            - Cb_dx[:, 1:, 1:] * Jx_half[:, 1:, 1:]
        )
        self.Ey[1:, :, 1:] = (
            Ca[1:, :, 1:] * self.Ey[1:, :, 1:]
            + Cb[1:, :, 1:] * (
                (self.Hx[1:, :, 1:] - self.Hx[1:, :, :-1])
                - (self.Hz[1:, :, 1:] - self.Hz[:-1, :, 1:])
            )
            - Cb_dx[1:, :, 1:] * Jy_half[1:, :, 1:]
        )
        self.Ez[1:, 1:, :] = (
            Ca[1:, 1:, :] * self.Ez[1:, 1:, :]
            + Cb[1:, 1:, :] * (
                (self.Hy[1:, 1:, :] - self.Hy[:-1, 1:, :])
                - (self.Hx[1:, 1:, :] - self.Hx[1:, :-1, :])
            )
            - Cb_dx[1:, 1:, :] * Jz_half[1:, 1:, :]
        )

        # Commit new J state.
        self.Jx = Jx_new
        self.Jy = Jy_new
        self.Jz = Jz_new

    # -----------------------------------------------------------------
    # Lorentz step methods (added 2026-05-15 for amorphous-cell engine
    # extension, gap #3c). The H update is identical to v1; the E update
    # adds the Lorentz polarization current J_L^{n+1/2} = (P^{n+1} - P^{n-1})
    # / (2 dt). The combined Drude+Lorentz path adds both currents.
    # -----------------------------------------------------------------

    def _h_update(self):
        """H^{n+1/2} update from E^n. Same as v1 step's H block — extracted
        for shared use across Drude / Lorentz / combined paths."""
        dt, dx = self.dt, self.dx
        coeff_h = dt / (MU_0 * dx)
        self.Hx[:, :-1, :-1] -= coeff_h * (
            (self.Ez[:, 1:, :-1] - self.Ez[:, :-1, :-1]) -
            (self.Ey[:, :-1, 1:] - self.Ey[:, :-1, :-1]))
        self.Hy[:-1, :, :-1] -= coeff_h * (
            (self.Ex[:-1, :, 1:] - self.Ex[:-1, :, :-1]) -
            (self.Ez[1:, :, :-1] - self.Ez[:-1, :, :-1]))
        self.Hz[:-1, :-1, :] -= coeff_h * (
            (self.Ey[1:, :-1, :] - self.Ey[:-1, :-1, :]) -
            (self.Ex[:-1, 1:, :] - self.Ex[:-1, :-1, :]))

    def _lorentz_polarization_update(self):
        """Advance Lorentz P from {P^{n-1}, P^n, E^n} to {P^n, P^{n+1}}.

        Returns the half-step current (P^{n+1} - P^{n-1}) / (2 dt) per
        component, ready to subtract from the E update.
        """
        # P^{n+1} = alpha * P^n + beta * P^{n-1} + xi * E^n
        Px_new = self._alpha * self.Px + self._beta * self.Px_prev + self._xi * self.Ex
        Py_new = self._alpha * self.Py + self._beta * self.Py_prev + self._xi * self.Ey
        Pz_new = self._alpha * self.Pz + self._beta * self.Pz_prev + self._xi * self.Ez

        # Half-step current J^{n+1/2} = (P^{n+1} - P^{n-1}) / (2 dt).
        # Centered difference is accurate to O(dt^2).
        Jx_l_half = (Px_new - self.Px_prev) * self._half_inv_dt
        Jy_l_half = (Py_new - self.Py_prev) * self._half_inv_dt
        Jz_l_half = (Pz_new - self.Pz_prev) * self._half_inv_dt

        # Roll P state forward: P^{n-1} ← P^n, P^n ← P^{n+1}.
        self.Px_prev, self.Px = self.Px, Px_new
        self.Py_prev, self.Py = self.Py, Py_new
        self.Pz_prev, self.Pz = self.Pz, Pz_new

        return Jx_l_half, Jy_l_half, Jz_l_half

    def _e_update_with_currents(self, Jx_half, Jy_half, Jz_half):
        """E update: E^{n+1} = Ca*E^n + Cb*curl(H) - Cb*dx * J_total_half.

        J_total_half is the SUM of all dispersive polarization currents at
        the half-step (Drude J^{n+1/2}, Lorentz J^{n+1/2}, etc.). Accepts
        already-summed half-step currents per component.
        """
        Ca, Cb = self.Ca, self.Cb
        Cb_dx = Cb * self.dx

        self.Ex[:, 1:, 1:] = (
            Ca[:, 1:, 1:] * self.Ex[:, 1:, 1:]
            + Cb[:, 1:, 1:] * (
                (self.Hz[:, 1:, 1:] - self.Hz[:, :-1, 1:])
                - (self.Hy[:, 1:, 1:] - self.Hy[:, 1:, :-1])
            )
            - Cb_dx[:, 1:, 1:] * Jx_half[:, 1:, 1:]
        )
        self.Ey[1:, :, 1:] = (
            Ca[1:, :, 1:] * self.Ey[1:, :, 1:]
            + Cb[1:, :, 1:] * (
                (self.Hx[1:, :, 1:] - self.Hx[1:, :, :-1])
                - (self.Hz[1:, :, 1:] - self.Hz[:-1, :, 1:])
            )
            - Cb_dx[1:, :, 1:] * Jy_half[1:, :, 1:]
        )
        self.Ez[1:, 1:, :] = (
            Ca[1:, 1:, :] * self.Ez[1:, 1:, :]
            + Cb[1:, 1:, :] * (
                (self.Hy[1:, 1:, :] - self.Hy[:-1, 1:, :])
                - (self.Hx[1:, 1:, :] - self.Hx[1:, :-1, :])
            )
            - Cb_dx[1:, 1:, :] * Jz_half[1:, 1:, :]
        )

    def _step_with_lorentz(self):
        """One Yee leapfrog step with Lorentz polarization-current update.

        Sequence:
          1. H^{n+1/2} update from E^n.
          2. Compute P^{n+1} from {P^{n-1}, P^n, E^n} via ADE recursion.
          3. E^{n+1} update with curl(H^{n+1/2}) - J_lorentz^{n+1/2}.
          4. Roll P state forward.
        """
        self._h_update()
        Jx_h, Jy_h, Jz_h = self._lorentz_polarization_update()
        self._e_update_with_currents(Jx_h, Jy_h, Jz_h)

    def _step_with_drude_and_lorentz(self):
        """One Yee leapfrog step with BOTH Drude and Lorentz currents.

        Sequence:
          1. H^{n+1/2} update from E^n.
          2. Compute J_drude^{n+1} from J_drude^n and E^n (Drude ADE).
          3. Compute P_lorentz^{n+1} from {P^{n-1}, P^n, E^n} (Lorentz ADE).
          4. Sum the half-step currents and run the unified E update.
          5. Commit Drude J state and roll Lorentz P state.

        Cells can be Drude-active, Lorentz-active, both, or neither.
        Per-cell coefficient masks (_aJ, _bJ, _alpha, _beta, _xi) are zero
        on inactive cells, so summing currents is safe everywhere.
        """
        self._h_update()

        # Drude J update (snapshot E^n before modification).
        Ex_n, Ey_n, Ez_n = self.Ex, self.Ey, self.Ez
        Jx_d_new = self._aJ * self.Jx + self._bJ * Ex_n
        Jy_d_new = self._aJ * self.Jy + self._bJ * Ey_n
        Jz_d_new = self._aJ * self.Jz + self._bJ * Ez_n
        Jx_d_half = 0.5 * (self.Jx + Jx_d_new)
        Jy_d_half = 0.5 * (self.Jy + Jy_d_new)
        Jz_d_half = 0.5 * (self.Jz + Jz_d_new)

        # Lorentz P update (also reads E^n, returns half-step current).
        Jx_l_half, Jy_l_half, Jz_l_half = self._lorentz_polarization_update()

        # Sum currents and run unified E update.
        self._e_update_with_currents(
            Jx_d_half + Jx_l_half,
            Jy_d_half + Jy_l_half,
            Jz_d_half + Jz_l_half,
        )

        # Commit Drude J state. (Lorentz P state already rolled inside
        # _lorentz_polarization_update.)
        self.Jx = Jx_d_new
        self.Jy = Jy_d_new
        self.Jz = Jz_d_new

    # -----------------------------------------------------------------
    # Berenger split-field PML step (added 2026-05-15, gap #3a).
    #
    # Each E and H component is split into two sub-components carrying
    # one transverse partial derivative each:
    #
    #   Hx = Hxy + Hxz   ← Hxy carries -∂Ez/∂y, Hxz carries +∂Ey/∂z
    #   Hy = Hyz + Hyx   ← Hyz carries -∂Ex/∂z, Hyx carries +∂Ez/∂x
    #   Hz = Hzx + Hzy   ← Hzx carries -∂Ey/∂x, Hzy carries +∂Ex/∂y
    #
    #   Ex = Exy + Exz   ← Exy carries +∂Hz/∂y, Exz carries -∂Hy/∂z
    #   Ey = Eyz + Eyx   ← Eyz carries +∂Hx/∂z, Eyx carries -∂Hz/∂x
    #   Ez = Ezx + Ezy   ← Ezx carries +∂Hy/∂x, Ezy carries -∂Hx/∂y
    #
    # Each sub-field has its own conductivity (the PML σ along the axis
    # of the partial derivative it carries), giving directional absorption.
    # In the interior (σ_pml=0) the two halves of each total reduce to the
    # standard Yee update.
    # -----------------------------------------------------------------

    def _step_with_pml(self):
        """One Yee leapfrog step with Berenger split-field PML.

        Update sequence:
          1. Six H sub-fields update from E^n (curl-E differences).
          2. Sum sub-fields into total Hx, Hy, Hz.
          3. Six E sub-fields update from H^{n+1/2} (curl-H differences).
          4. Sum sub-fields into total Ex, Ey, Ez.
        """
        Ex, Ey, Ez = self.Ex, self.Ey, self.Ez

        # ---- H sub-field updates from E^n ----
        # Hxy: ∂Ez/∂y → uses Day, Dby (absorbs along y).
        self.Hxy[:, :-1, :] = (
            self._Day[:, :-1, :] * self.Hxy[:, :-1, :]
            - self._Dby[:, :-1, :] * (Ez[:, 1:, :] - Ez[:, :-1, :])
        )
        # Hxz: ∂Ey/∂z → uses Daz, Dbz.
        self.Hxz[:, :, :-1] = (
            self._Daz[:, :, :-1] * self.Hxz[:, :, :-1]
            + self._Dbz[:, :, :-1] * (Ey[:, :, 1:] - Ey[:, :, :-1])
        )
        # Hyz: ∂Ex/∂z → uses Daz, Dbz.
        self.Hyz[:, :, :-1] = (
            self._Daz[:, :, :-1] * self.Hyz[:, :, :-1]
            - self._Dbz[:, :, :-1] * (Ex[:, :, 1:] - Ex[:, :, :-1])
        )
        # Hyx: ∂Ez/∂x → uses Dax, Dbx.
        self.Hyx[:-1, :, :] = (
            self._Dax[:-1, :, :] * self.Hyx[:-1, :, :]
            + self._Dbx[:-1, :, :] * (Ez[1:, :, :] - Ez[:-1, :, :])
        )
        # Hzx: ∂Ey/∂x → uses Dax, Dbx.
        self.Hzx[:-1, :, :] = (
            self._Dax[:-1, :, :] * self.Hzx[:-1, :, :]
            - self._Dbx[:-1, :, :] * (Ey[1:, :, :] - Ey[:-1, :, :])
        )
        # Hzy: ∂Ex/∂y → uses Day, Dby.
        self.Hzy[:, :-1, :] = (
            self._Day[:, :-1, :] * self.Hzy[:, :-1, :]
            + self._Dby[:, :-1, :] * (Ex[:, 1:, :] - Ex[:, :-1, :])
        )

        # Combine to total H. (np.add with out= avoids extra allocation.)
        np.add(self.Hxy, self.Hxz, out=self.Hx)
        np.add(self.Hyz, self.Hyx, out=self.Hy)
        np.add(self.Hzx, self.Hzy, out=self.Hz)

        Hx, Hy, Hz = self.Hx, self.Hy, self.Hz

        # ---- E sub-field updates from H^{n+1/2} ----
        # Exy: ∂Hz/∂y → uses Cay, Cby.
        self.Exy[:, 1:, :] = (
            self._Cay[:, 1:, :] * self.Exy[:, 1:, :]
            + self._Cby[:, 1:, :] * (Hz[:, 1:, :] - Hz[:, :-1, :])
        )
        # Exz: ∂Hy/∂z → uses Caz, Cbz.
        self.Exz[:, :, 1:] = (
            self._Caz[:, :, 1:] * self.Exz[:, :, 1:]
            - self._Cbz[:, :, 1:] * (Hy[:, :, 1:] - Hy[:, :, :-1])
        )
        # Eyz: ∂Hx/∂z → uses Caz, Cbz.
        self.Eyz[:, :, 1:] = (
            self._Caz[:, :, 1:] * self.Eyz[:, :, 1:]
            + self._Cbz[:, :, 1:] * (Hx[:, :, 1:] - Hx[:, :, :-1])
        )
        # Eyx: ∂Hz/∂x → uses Cax, Cbx.
        self.Eyx[1:, :, :] = (
            self._Cax[1:, :, :] * self.Eyx[1:, :, :]
            - self._Cbx[1:, :, :] * (Hz[1:, :, :] - Hz[:-1, :, :])
        )
        # Ezx: ∂Hy/∂x → uses Cax, Cbx.
        self.Ezx[1:, :, :] = (
            self._Cax[1:, :, :] * self.Ezx[1:, :, :]
            + self._Cbx[1:, :, :] * (Hy[1:, :, :] - Hy[:-1, :, :])
        )
        # Ezy: ∂Hx/∂y → uses Cay, Cby.
        self.Ezy[:, 1:, :] = (
            self._Cay[:, 1:, :] * self.Ezy[:, 1:, :]
            - self._Cby[:, 1:, :] * (Hx[:, 1:, :] - Hx[:, :-1, :])
        )

        # Combine to total E.
        np.add(self.Exy, self.Exz, out=self.Ex)
        np.add(self.Eyz, self.Eyx, out=self.Ey)
        np.add(self.Ezx, self.Ezy, out=self.Ez)

    # -----------------------------------------------------------------
    # Phase-preserving field probes (added 2026-05-14, gap #2 in
    # data/engine_gaps.md). v1's field_magnitude_at returns |E|, which
    # has a non-zero time-mean (creates spurious DC bin in FFT). For
    # spectral analysis without the DC artifact, and for any directional
    # / bilateral / completion-latch experiment where the field DIRECTION
    # itself encodes information, callers need access to the signed Yee
    # field components.
    #
    # Note: matches v1.field_magnitude_at sampling convention — raw grid
    # value at index (ix, iy, iz). Yee staggering means Ex, Ey, Ez are
    # at slightly different physical positions; sub-cell. If you need
    # interpolated co-located components, use field_vector_at and
    # average with neighbours yourself.
    # -----------------------------------------------------------------

    def field_component_at(self, ix, iy, iz, component='z'):
        """Return signed scalar field component at grid index (ix, iy, iz).

        Args:
            ix, iy, iz: grid indices.
            component: 'x', 'y', or 'z' (default 'z').

        Returns:
            float — signed value of the requested E-field component.

        Use case: phase-preserving probe. FFT of a long trace gives a
        clean spectrum without the |E|-time-mean DC artifact that
        propagated 9 docs of false cavity-mode interpretation in the
        bicone × bicone DC-collapse incident (see Thread 18,
        tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md).
        """
        if component == 'z':
            return float(self.Ez[ix, iy, iz])
        if component == 'y':
            return float(self.Ey[ix, iy, iz])
        if component == 'x':
            return float(self.Ex[ix, iy, iz])
        raise ValueError(f"component must be 'x', 'y', or 'z'; got {component!r}")

    def field_vector_at(self, ix, iy, iz):
        """Return full signed (Ex, Ey, Ez) tuple at grid index (ix, iy, iz).

        Use case: directional / bilateral / completion-latch experiments
        where the field direction encodes information. Operator selects
        the projection axis post-hoc; or computes Poynting vector S = E×H
        for energy-flow direction.
        """
        return (float(self.Ex[ix, iy, iz]),
                float(self.Ey[ix, iy, iz]),
                float(self.Ez[ix, iy, iz]))

    # -----------------------------------------------------------------
    # H-field probes + Poynting vector (added 2026-05-14, addresses
    # session-checklist E1-E3). The engine's H-field arrays are fully
    # simulated by every Yee step but were never probed — half the EM
    # toolkit was sitting idle. Adding these unlocks:
    #   - magnonic / spin-wave coupling analysis (H-field couples to
    #     magnetic susceptibility, paramagnetic / ferromagnetic media)
    #   - mixed E-H mode characterization (TE / TM / TEM / WGM
    #     distinction needs both fields)
    #   - energy-flow direction (Poynting vector S = E × H gives the
    #     directional signal the directional-channel and
    #     completion-latch primitives are defined in terms of)
    #
    # Sampling convention matches field_component_at / field_vector_at —
    # raw grid value at index (ix, iy, iz). Yee staggering means H is
    # at face centers (different from E's edge midpoints); sub-cell
    # offset, ignored same as E-field probes.
    # -----------------------------------------------------------------

    def field_h_component_at(self, ix, iy, iz, component='z'):
        """Return signed scalar H-field component at grid index (ix, iy, iz).

        Args:
            ix, iy, iz: grid indices.
            component: 'x', 'y', or 'z' (default 'z').

        Returns:
            float — signed value of the requested H-field component.

        Mirror of field_component_at for the magnetic field. Use for
        magnonic / spin-wave coupling analysis or as input to
        poynting_vector_at.
        """
        if component == 'z':
            return float(self.Hz[ix, iy, iz])
        if component == 'y':
            return float(self.Hy[ix, iy, iz])
        if component == 'x':
            return float(self.Hx[ix, iy, iz])
        raise ValueError(f"component must be 'x', 'y', or 'z'; got {component!r}")

    def field_h_vector_at(self, ix, iy, iz):
        """Return full signed (Hx, Hy, Hz) tuple at grid index (ix, iy, iz).

        Mirror of field_vector_at for the magnetic field.
        """
        return (float(self.Hx[ix, iy, iz]),
                float(self.Hy[ix, iy, iz]),
                float(self.Hz[ix, iy, iz]))

    def poynting_vector_at(self, ix, iy, iz):
        """Return Poynting vector S = E × H at grid index (ix, iy, iz).

        Returns:
            (Sx, Sy, Sz) tuple of floats — the local energy-flow vector.

        Sx = Ey * Hz - Ez * Hy
        Sy = Ez * Hx - Ex * Hz
        Sz = Ex * Hy - Ey * Hx

        Use case: directional / bilateral / completion-latch
        experiments need to know WHICH WAY energy is flowing, not just
        what the field amplitudes are. Spectral analysis erases this;
        Poynting preserves it.

        Caveat: Yee staggering puts E and H at slightly different
        physical positions, so this is a face-center approximation of
        the cross product. For sub-cell-precise Poynting, average each
        component to a common collocation point first; the additional
        precision is rarely needed for the directional signal.
        """
        ex = float(self.Ex[ix, iy, iz])
        ey = float(self.Ey[ix, iy, iz])
        ez = float(self.Ez[ix, iy, iz])
        hx = float(self.Hx[ix, iy, iz])
        hy = float(self.Hy[ix, iy, iz])
        hz = float(self.Hz[ix, iy, iz])
        return (ey * hz - ez * hy,
                ez * hx - ex * hz,
                ex * hy - ey * hx)

    # -----------------------------------------------------------------
    # Hard-source injection + post-step hook API (added 2026-05-15,
    # gap #3b in data/engine_gaps.md). Existing source-injection helpers
    # (`injection_continuous`, `injection_gaussian`, `injection_pulsed_ft`)
    # target vertex cells with soft (`+=`) summation. Fink time-reversal
    # mirror injection, hard sources from external solvers, and clean
    # boundary-value enforcement need REPLACE-mode injection at arbitrary
    # cells, applied AFTER the step (so the value persists into the next
    # H-curl-E). This API gives both pieces:
    #
    #   sim.set_hard_source(component, ix, iy, iz, value)
    #     → atomically replace the field component (NOT add). When PML is
    #       active, the split-field components are also adjusted so the
    #       running sum equals the requested value.
    #
    #   sim.add_post_step_hook(callable)
    #     → register a function called as fn(sim) after each step(). Hooks
    #       run in registration order. Typical use: closures over a recorded
    #       trace + step counter, calling sim.set_hard_source from inside.
    #
    #   sim.clear_post_step_hooks()
    #     → drop all registered hooks. (Cleanup after a Fink-mirror run.)
    # -----------------------------------------------------------------

    def set_hard_source(self, component, ix, iy, iz, value):
        """Replace-mode field injection at cell (ix, iy, iz).

        Args:
            component: 'ex', 'ey', 'ez', 'hx', 'hy', 'hz' (case-insensitive).
            ix, iy, iz: grid indices.
            value: float — the value to write into the field component.

        For E components: when PML is active, also writes value/2 to each of
        the two split sub-components (Exy, Exz for Ex; etc.) so the running
        sum at that cell equals the requested value. Without PML, writes
        directly to the unsplit field. H components are handled the same way.

        For Drude/Lorentz cells, the polarization-current state (J, P) is
        NOT modified — the next step will use the new E to advance J/P
        from their current values, which is the physically natural behavior
        for a hard-source override. Reset J/P explicitly if you want a
        clean start.

        Use as a one-shot or from inside a post-step hook for time-domain
        playback. Compare to existing `injection_*` helpers, which add
        rather than replace and target vertex cells only.
        """
        c = component.lower()
        v = float(value)
        if c == 'ex':
            self.Ex[ix, iy, iz] = v
            if self._pml_active:
                self.Exy[ix, iy, iz] = v * 0.5
                self.Exz[ix, iy, iz] = v * 0.5
        elif c == 'ey':
            self.Ey[ix, iy, iz] = v
            if self._pml_active:
                self.Eyz[ix, iy, iz] = v * 0.5
                self.Eyx[ix, iy, iz] = v * 0.5
        elif c == 'ez':
            self.Ez[ix, iy, iz] = v
            if self._pml_active:
                self.Ezx[ix, iy, iz] = v * 0.5
                self.Ezy[ix, iy, iz] = v * 0.5
        elif c == 'hx':
            self.Hx[ix, iy, iz] = v
            if self._pml_active:
                self.Hxy[ix, iy, iz] = v * 0.5
                self.Hxz[ix, iy, iz] = v * 0.5
        elif c == 'hy':
            self.Hy[ix, iy, iz] = v
            if self._pml_active:
                self.Hyz[ix, iy, iz] = v * 0.5
                self.Hyx[ix, iy, iz] = v * 0.5
        elif c == 'hz':
            self.Hz[ix, iy, iz] = v
            if self._pml_active:
                self.Hzx[ix, iy, iz] = v * 0.5
                self.Hzy[ix, iy, iz] = v * 0.5
        else:
            raise ValueError(
                f"component must be one of 'ex','ey','ez','hx','hy','hz' "
                f"(case-insensitive); got {component!r}")

    def add_post_step_hook(self, fn):
        """Register a callable to fire after each step().

        Args:
            fn: callable taking one argument (the sim), called as fn(sim)
                after the dispatched step update has completed.

        Hooks execute in registration order. Typical pattern:

            recorded = ...  # shape (n_steps,)
            counter = {'n': 0}
            def replay(sim):
                n = counter['n']
                if n < len(recorded):
                    sim.set_hard_source('ez', ix, iy, iz, recorded[n])
                counter['n'] += 1
            sim.add_post_step_hook(replay)

        Returns the callable (so it can be passed to `remove_post_step_hook`
        if you want to remove a specific hook later — or just call
        `clear_post_step_hooks()` for blanket cleanup).
        """
        if not callable(fn):
            raise TypeError(f"hook must be callable, got {type(fn).__name__}")
        self._post_step_hooks.append(fn)
        return fn

    def clear_post_step_hooks(self):
        """Drop all registered post-step hooks."""
        self._post_step_hooks.clear()


# ---------------------------------------------------------------------------
# Geometry helper: two-cavity pair with configurable wall material.
# ---------------------------------------------------------------------------

import json
import os
from scipy.spatial import ConvexHull

_SHAPE_VERTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "cipher_candidate_verts.json")


def _load_shape_verts_faces(shape):
    """Load a candidate shape from the JSON file and convex-hull its faces.

    Special-cases 'octahedron' for direct from-engine geometry.
    """
    if shape == "octahedron":
        return get_octahedron_faces()
    if shape == "icosahedron":
        return get_icosahedron_faces()
    if shape == "tetrahedron":
        return get_tetrahedron_faces()
    with open(_SHAPE_VERTS_PATH) as f:
        sv = json.load(f)
    verts = np.array(sv[shape], dtype=float)
    max_norm = max(np.linalg.norm(v) for v in verts)
    if max_norm > 0:
        verts = verts / max_norm
    try:
        hull = ConvexHull(verts)
        faces = [tuple(s) for s in hull.simplices]
    except Exception:
        verts_p = verts + np.random.normal(0, 1e-6, verts.shape)
        hull = ConvexHull(verts_p)
        faces = [tuple(s) for s in hull.simplices]
    return verts, faces


def _make_srr_mask_in_slab(
    nx, ny, nz, slab_x_range, axis_y, axis_z,
    r_srr_cells, gap_cells, width_cells,
    array_spacing_cells, array_grid,
):
    """Generate an FSS mask of split-ring resonators inside an x-slab.

    Each SRR is a ring (annulus minus gap) lying in the y-z plane within
    the wall slab. The slab is the entire x-range; the conductor occupies
    the slab EVERYWHERE except inside the SRR apertures (the rings are
    transparency cuts in a PEC wall).

    Specifically: the wall is PEC. Inside each SRR we carve out an
    annular aperture (the ring opening) plus a gap that breaks the ring.
    This is one of the standard inverse-SRR (slot-SRR / complementary SRR)
    designs that achieves bandpass when integrated into an otherwise opaque
    conductor.

    Returns a 3D bool mask: True where conductor remains (PEC), False in
    aperture regions.
    """
    cond = np.zeros((nx, ny, nz), dtype=bool)
    x0, x1 = slab_x_range
    cond[x0:x1, :, :] = True

    # Build a y-z grid for aperture geometry.
    yy, zz = np.meshgrid(np.arange(ny), np.arange(nz), indexing='ij')
    n_rows, n_cols = array_grid

    for i_row in range(n_rows):
        for i_col in range(n_cols):
            cy = axis_y + (i_row - (n_rows - 1) / 2.0) * array_spacing_cells
            cz = axis_z + (i_col - (n_cols - 1) / 2.0) * array_spacing_cells
            dy = yy - cy
            dz = zz - cz
            r = np.sqrt(dy * dy + dz * dz)
            # Annular aperture: ring outer radius = r_srr+width/2, inner = r_srr-width/2
            # (we OPEN the annulus area to create a "slot ring").
            in_ring = (r >= (r_srr_cells - width_cells / 2.0)) & \
                      (r <= (r_srr_cells + width_cells / 2.0))
            # Gap: small angular slot at +y direction that breaks the metallic
            # bridge inside the ring (the "split" in the complementary SRR).
            # Actually for slot-SRR the GAP is a small metallic bridge across
            # the ring; we model the GAP as a thin metallic strip in the ring.
            theta = np.arctan2(dz, dy)
            gap_half_angle = gap_cells / max(1.0, r_srr_cells)
            in_gap = (np.abs(theta) < gap_half_angle) & in_ring
            # Aperture = ring minus gap.
            in_aperture = in_ring & ~in_gap

            # Carve aperture out of the wall slab.
            for ix in range(x0, x1):
                cond[ix, in_aperture] = False

    return cond


def build_two_cavity_pair_with_wall(
    shape='octahedron',
    R_cells=29,
    separation_R=2.3,
    wall_thickness_m=5.0e-5,
    wall_material=None,
    nx=128,
    ny=128,
    nz=128,
    dx=1.72e-3,
    dt=None,
):
    """Build a paired-cavity FDTD sim with a configurable wall between them.

    Wall plane is normal to the x-axis, placed midway between the two cavity
    centers. The two cavity centers are at +/- (separation_R * R_cells / 2)
    along x from the grid center.

    wall_material is a dict with 'type' in
        {'pec', 'finite_sigma', 'fss_srr', 'glass_plasma_glass'}.
    See STRATEGY_wall_material_build_2026_05_12.md for fields per type.

    Returns:
        (sim, vertex_indices_A, vertex_indices_B)
        where vertex_indices_* are dicts mapping vertex-name to (ix, iy, iz).
    """
    if wall_material is None:
        wall_material = {'type': 'pec'}
    mat = wall_material
    mtype = mat.get('type', 'pec')

    # ---- Cavity centers ----
    cx_grid = nx // 2
    cy_grid = ny // 2
    cz_grid = nz // 2
    half_sep_cells = separation_R * R_cells / 2.0
    centerA = (int(cx_grid - half_sep_cells), cy_grid, cz_grid)
    centerB = (int(cx_grid + half_sep_cells), cy_grid, cz_grid)

    # ---- Wall slab in cell coords ----
    wall_thickness_cells = max(1, int(round(wall_thickness_m / dx)))
    # FSS may need a thicker slab; fall through to the wall_material spec.
    if mtype == 'fss_srr':
        fss_thickness_m = mat.get('pec_thickness_m', wall_thickness_m)
        wall_thickness_cells = max(1, int(round(fss_thickness_m / dx)))
    # Glass-plasma-glass uses 3-layer stack; compute slab spans separately
    # below.
    wall_x0 = cx_grid - wall_thickness_cells // 2
    wall_x1 = wall_x0 + wall_thickness_cells

    # ---- Build material grids depending on wall type ----
    eps_r_grid = None
    sigma_grid = None
    drude_omega_p_grid = None
    drude_gamma_grid = None
    pec_mask = None

    if mtype == 'pec':
        # Wall is full PEC slab spanning the full y-z plane.
        pec_mask = np.zeros((nx, ny, nz), dtype=bool)
        pec_mask[wall_x0:wall_x1, :, :] = True

    elif mtype == 'finite_sigma':
        sigma_val = float(mat['sigma'])
        sigma_grid = np.zeros((nx, ny, nz), dtype=np.float32)
        sigma_grid[wall_x0:wall_x1, :, :] = sigma_val

    elif mtype == 'fss_srr':
        r_srr_cells = mat['r_srr_m'] / dx
        gap_cells = mat['gap_m'] / dx
        width_cells = mat['conductor_width_m'] / dx
        array_spacing_cells = mat['array_spacing_m'] / dx
        array_grid_tuple = tuple(mat['array_grid'])
        pec_mask = _make_srr_mask_in_slab(
            nx, ny, nz,
            (wall_x0, wall_x1),
            cy_grid, cz_grid,
            r_srr_cells, gap_cells, width_cells,
            array_spacing_cells, array_grid_tuple,
        )

    elif mtype == 'glass_plasma_glass':
        # Three-layer stack: glass | plasma | glass.
        gl_m = float(mat['glass_thickness_m'])
        gl_er = float(mat['glass_eps_r'])
        gl_tan = float(mat.get('glass_tan_delta', 0.0))
        pl_m = float(mat['plasma_thickness_m'])
        omega_p_hz = float(mat['plasma_omega_p_hz'])
        gamma_hz = float(mat.get('plasma_gamma_hz', 0.0))

        gl_cells = max(1, int(round(gl_m / dx)))
        pl_cells = max(1, int(round(pl_m / dx)))
        total_cells = 2 * gl_cells + pl_cells
        stack_x0 = cx_grid - total_cells // 2
        g1_x0 = stack_x0
        g1_x1 = stack_x0 + gl_cells
        pl_x0 = g1_x1
        pl_x1 = pl_x0 + pl_cells
        g2_x0 = pl_x1
        g2_x1 = g2_x0 + gl_cells

        # Glass layers — eps_r and small loss tangent ~ sigma_eff.
        eps_r_grid = np.ones((nx, ny, nz), dtype=np.float32)
        sigma_grid = np.zeros((nx, ny, nz), dtype=np.float32)
        eps_r_grid[g1_x0:g1_x1, :, :] = gl_er
        eps_r_grid[g2_x0:g2_x1, :, :] = gl_er
        # tan_delta -> effective sigma at angular plasma frequency for
        # consistency with description; use omega = 2pi*1GHz as the
        # nominal reference (chosen so loss tangent magnitude is preserved
        # near the design band; the slight frequency dependence is
        # acceptable for tan_delta << 1).
        omega_ref = 2 * math.pi * 1.0e9
        sigma_glass = omega_ref * EPS_0 * gl_er * gl_tan
        sigma_grid[g1_x0:g1_x1, :, :] = sigma_glass
        sigma_grid[g2_x0:g2_x1, :, :] = sigma_glass

        # Plasma layer — Drude (omega_p, gamma).
        drude_omega_p_grid = np.zeros((nx, ny, nz), dtype=np.float64)
        drude_gamma_grid = np.zeros((nx, ny, nz), dtype=np.float64)
        drude_omega_p_grid[pl_x0:pl_x1, :, :] = 2 * math.pi * omega_p_hz
        drude_gamma_grid[pl_x0:pl_x1, :, :] = 2 * math.pi * gamma_hz

    else:
        raise ValueError(f"Unknown wall_material type: {mtype!r}. "
                         f"Expected one of: pec, finite_sigma, fss_srr, "
                         f"glass_plasma_glass.")

    # ---- Build sim ----
    sim = EMFDTD3DMaterial(
        nx, ny, nz, dx, dt=dt,
        pec_mask=pec_mask,
        eps_r_grid=eps_r_grid,
        sigma_grid=sigma_grid,
        drude_omega_p_grid=drude_omega_p_grid,
        drude_gamma_grid=drude_gamma_grid,
    )

    # ---- Carve out the two cavities ----
    verts, faces = _load_shape_verts_faces(shape)
    build_polyhedral_cavity(sim, verts, faces, centerA, R_cells)
    build_polyhedral_cavity(sim, verts, faces, centerB, R_cells)

    # ---- Vertex indices for each cavity ----
    vtx_A = get_vertex_positions(verts, centerA, R_cells)
    vtx_B = get_vertex_positions(verts, centerB, R_cells)

    return sim, vtx_A, vtx_B


# Re-export helpful symbols.
__all__ = [
    "EMFDTD3DMaterial",
    "build_two_cavity_pair_with_wall",
    "C_LIGHT", "MU_0", "EPS_0", "PHI",
    "get_icosahedron_faces", "get_octahedron_faces", "get_tetrahedron_faces",
    "build_polyhedral_cavity", "get_vertex_positions",
    "injection_continuous", "injection_gaussian", "injection_pulsed_ft",
]
