# A2 — Curved-torus Laplace–Beltrami eigenmodes

**Status:** SPEC LOCKED 2026-05-23. Phase 1 of the upgrade pass.
**Scope:** Replace the flat-torus eigenmode approximation in Substrate A
(`substrate_a_torus_faraday.py`) with the proper Laplace–Beltrami
eigenproblem on the curved torus surface. Provides exact eigenfunctions
to tighten Substrate A's surface dynamics AND the A3 Skeldon–Porter
coupling integrals.

## Phase 2 amendments (2026-05-23)

Phase 2 research agent (`phase2_research/A2_research_curved_torus.md`) verified the math and locked anchors. Apply in Phase 3:

- **ODE first-derivative sign correction.** The divergence-form derivation gives `+sin(v) / (r·(R+r·cos v))` on the `f'_n` term, NOT the `−` written in §"Mathematical structure" below. Independently confirmed via the standard toroidal-coordinate Laplacian and Encinosa-Etemadi 2002 eq. (17). **Phase 3 implementation MUST use the `+` sign.**
- **Published anchor locked:** Encinosa & Etemadi 2002 (arXiv quant-ph/0205001) — pure Laplace-Beltrami on torus; tabulated sample value `β = k²·r² = 1.122286` at (m=0, ground n, α=r/R=0.5). Phase 3 transcribes Tables 1–3 and validates ≤ 2% on the lowest 5 modes.
- **Documented non-anchor:** Encinosa-Etemadi-Mott 2003 PRA — includes the da Costa curvature potential `V_C = −½(H² − K)`, so it is NOT pure Laplace-Beltrami; excluded as primary.
- **N_v recommendation tightened:** N_v=64 default for r/R≤0.5; N_v=128 for 0.5–0.7; N_v=256 + per-case validation near horn limit. Fourier convergence rate σ = arccosh(R/r); at r/R=0.5 and N_v=64 the error bound is ~10⁻³⁷ (orders below the 0.1% target).

## Why

Current Substrate A uses `k² = (m_u/R)² + (m_v/r)²` — the flat-torus
approximation. The torus surface has Gaussian curvature
`cos(v)/(r·(R + r·cos(v)))` — varies with poloidal angle v — so the
flat-Cartesian-product approximation throws away curvature-induced (m_u, m_v)
coupling. Today's modal-substrate agent (Skeldon–Porter pass) reported
its radial-overlap WKB-Lorentzian approximation is ~30% accurate; A2's
exact eigenmodes are the route to tightening that floor.

## Mathematical structure

Torus parametrization `(u, v) ∈ [0, 2π)²`:
- Embedded coordinates: x = (R + r·cos v)·cos u, y = (R + r·cos v)·sin u, z = r·sin v.
- Surface metric: `g = diag( (R + r·cos v)², r² )` → metric determinant
  `|g|^{1/2} = r·(R + r·cos v)`.
- Laplace–Beltrami operator:
  `Δ_g ψ = (1/(r·(R + r·cos v))) · [ ∂_u( (r/(R + r·cos v)) ∂_u ψ )
                                   + ∂_v( ((R + r·cos v)/r) ∂_v ψ ) ]`.

u is cyclic ⇒ ψ_{m,n}(u, v) = e^{i·m·u} · f_n(v). Substituting and
multiplying through gives the per-m 1D eigenvalue ODE for `f_n(v)`:

  `−(1/r²)·f''_n − [sin v / (r·(R + r·cos v))]·f'_n
   + [m² / (R + r·cos v)²]·f_n = k²_{m,n}·f_n`

with periodic BC f_n(0) = f_n(2π), f'_n(0) = f'_n(2π). This is a 1D
Sturm–Liouville-type problem in v for each m. Eigenfunctions {f_n}_n are
orthonormal under the weight `(R + r·cos v)`.

## Numerical method — Chebyshev pseudospectral on v

User-greenlit recommendation. Implementation outline:
- Periodic v ∈ [0, 2π) ⇒ Fourier collocation grid is the natural fit (NOT
  Chebyshev — Chebyshev is for non-periodic endpoints; periodic problems
  use Fourier). **Correction adopted in this spec: Fourier collocation
  on v with `N_v` collocation points; FFT-based differentiation matrices.**
  (The "Chebyshev pseudospectral" in the initial framing was wrong for a
  periodic domain — Fourier is the correct method. Flagged for honesty.)
- Discretize f_n on the N_v Fourier grid; assemble the operator as an
  `N_v × N_v` matrix per m; solve with `scipy.linalg.eigh` (symmetric
  Sturm–Liouville is Hermitian under the proper weight).
- Convergence: N_v = 64 should give ≤ 0.1% on the lowest 10 modes for
  r/R ∈ [0.1, 0.5]; document.

## Sub-tasks

| # | Task | Inputs | Outputs |
|---|---|---|---|
| A2.1 | Derive the 1D ODE in v per m. Document equations + orthonormality weight. | torus (R, r) | math note |
| A2.2 | Implement the Fourier-pseudospectral solver. Returns (k²_{m,n}, f_n(v) on grid). | R, r, m, N_v | function `torus_eigenmodes(R, r, m_max, n_max, N_v)` |
| A2.3 | Build precomputed eigenmode catalog cached to NetCDF; keyed by (R, r, m_max, n_max, N_v). | geometry + truncation | `analyses/torus_eigenmode_cache/cache_R{}_r{}.nc` |
| A2.4 | Integrate into `substrate_a_torus_faraday.py`: add `geometry_model: 'flat' \| 'curved'` parameter (default 'flat' for back-compat). Curved path consumes the catalog. | substrate_a code | modified solver |
| A2.5 | Re-cache Skeldon–Porter coupling tensors using the curved eigenfunctions (replaces WKB radial approximation). | A3 code + curved eigenmodes | tightened coupling cache |
| A2.6 | Validation suite (see below). | reference cases | pass/fail per case + numerical table |

## Validation gates (3 anchor cases)

1. **Flat-limit recovery.** Set r/R = 0.01; the curved eigenvalues
   `k²_{m,n}` must reduce to the flat approximation `(m/R)² + (n/r)²`
   to within **≤ 1%** on the lowest 10 modes. Internal-consistency anchor.

2. **Curvature-shift quantification at the working r/R.** Compute the
   eigenvalue shift `Δk²/k²_flat` at r/R ∈ {0.1, 0.2, 0.3, 0.5} for the
   lowest 10 modes; report and explain the trend. No specific
   pass/fail; this *quantifies* the simplification A2 fixes.

3. **Published-data anchor — toroidal Helmholtz mode spectra.** Match
   eigenvalues to a published source — best candidates: toroidal-cavity
   EM resonator literature (Janaki & Dasgupta; toroidal Helmholtz
   eigenvalues from Janaki et al, or the toroidal acoustic-cavity
   literature). Phase-2 research agent identifies the precise reference
   and the exact published k² values. Pass criterion: ≤ 2% on the
   lowest 5 published modes.

## Inputs / outputs

**Inputs:** torus geometry (R, r), modal truncation (m_max, n_max),
Fourier grid size N_v.

**Outputs:** Eigenmode catalog (k²_{m,n}, f_n(v_grid)) cached as NetCDF;
consumed by `substrate_a_torus_faraday.py` under `geometry_model='curved'`
and by the Skeldon–Porter coupling-tensor builder.

## Risks / dependencies

- ODE numerical stiffness at extreme r/R (near horn-torus limit r→R).
  Mitigate with finer N_v; document valid r/R range.
- Catalog storage scales as `m_max × n_max × N_v` floats. At m_max=20,
  n_max=20, N_v=64: ~25 KB per (R, r) — modest.
- **Dependency ordering:** A2 must land BEFORE A3's coupling tensors
  are re-cached (A3's WKB approximation is what A2 tightens).
- The flat-domain quasipattern result from today's modal-substrate
  agent (Test 3) used disk Bessel modes, not torus — A2 doesn't change
  that result; it only sharpens the *torus* substrate.

## Cross-references

- **η-frame schema** — eigenmode catalog metadata follows the schema's
  numerical-method-tag convention.
- **A3 (already landed)** — coupling tensors get re-cached against A2.
- Substrate A self-test must still pass under `geometry_model='flat'`
  (back-compat is a hard requirement).

## Phase 2 research-agent deliverable

A literature note containing:
- 2–3 papers reporting toroidal Laplace–Beltrami / Helmholtz eigenvalues
  for the proper (R, r) torus with quantitative values.
- Recommended N_v for ~0.1% eigenvalue convergence at the working r/R range.
- The exact ODE coefficients (cross-checked against the derivation above).
- Honest verdict if the literature anchor doesn't exist at the required
  precision — fall back to the flat-limit-recovery test as the primary
  validation.

## Phase 3 implementation-agent deliverable

- **New file:** `scripts/cymatic_discovery_simulator/torus_eigenmodes.py`
  (the Fourier-pseudospectral solver + catalog builder).
- **Modified:** `substrate_a_torus_faraday.py` (add `geometry_model` knob;
  default 'flat'; 'curved' loads the catalog).
- **Modified:** `nonlinear_coupling.py` (coupling-tensor builder consumes
  curved eigenfunctions when available).
- **New cache:** `analyses/torus_eigenmode_cache/`
- **Self-test:** all 3 validation gates above with specific numerical
  output; manifest with config hash, citation list, numerical-method tags.
- **Audit:** declared simplifications + honest caveats.
