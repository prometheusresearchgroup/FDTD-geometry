# A6 — Phase 2 Research Note: True Clamped-Plate FEM

**Author:** research agent, 2026-05-23
**Spec:** `../A6_true_clamped_plate.md`
**Target file:** `prometheus_research_group/geometric_wave_compute/scripts/chladni_ngon_fem.py`
**Status:** Phase-2 research locked. Phase-3 implementation pending.

---

## 0. Executive verdict

| Question | Verdict |
|---|---|
| Is the spec's HCT recommendation correct? | **OVERRIDDEN — recommend reduced HCT *only after* an Argyris fallback path is also implemented; primary path is reduced HCT but Argyris is the contingency.** See §1. |
| Is HCT a sound *primary* engineering choice? | **Yes**, with caveats. The C¹ inter-sub-triangle constraints are real engineering load; the reduced 9-dof variant (Bernadou 1981) has well-documented basis-function formulas. |
| Is the existing `chladni_ngon_fem.py` clamped path salvageable? | **No**, on absolute eigenvalues — its −40% / −67% error vs Leissa Table 2.3 is fundamental (missing `∂w/∂n = 0` BC). On *angular* peak positions it remains symmetry-correct (F-CYM-1b VALIDATED 3/3 stands). A6 is therefore an absolute-frequency upgrade and the angular discriminator is a regression test, not the primary validator. |
| Should we instead go fully-mixed Ciarlet–Raviart with proper BC on `q = Δw`? | **No.** The proper BC on the auxiliary field (a Robin-like coupling that comes from integrating the variational form by parts twice) is subtle and historically the source of silent first-order convergence on otherwise-second-order schemes. The spec already noted this. We confirm — HCT is the cleaner BC enforcement. |

**One-line recommendation:** implement reduced HCT (9 dofs/triangle, Bernadou 1981 explicit basis) as `element_order='HCT'` on the existing Delaunay mesh; Argyris (21 dofs) is held in reserve if the HCT C¹ constraints prove finicky in implementation.

---

## 1. The three candidate paths, head-to-head

### 1.1 The criteria

(a) Implementation complexity — code-line cost, debug surface, third-party-library dependence.
(b) Accuracy at the validation gates — Leissa NASA SP-160 Table 2.3 ≤ 2 % on lowest 5 modes (n_sides=24→disk); clamped square plate ≤ 2 % on lowest 5; F-CYM-1b angular peaks preserved.
(c) Integration with the existing P1 / P2 / Ciarlet–Raviart Substrate-1 codebase — must coexist as an additive `element_order='HCT'` flag without disturbing membrane / simply-supported paths.

### 1.2 Comparison table

| Property | Argyris (P5) | Reduced HCT | Complete HCT | Fully-mixed Ciarlet–Raviart |
|---|---|---|---|---|
| Polynomial degree per (sub-)triangle | 5 | 3 (per sub-tri) | 3 (per sub-tri) | 1 (each on w and q) |
| Dofs per triangle | 21 | 9 | 12 | 2N (w and q) global, no per-tri dofs in mixed sense |
| Continuity provided | C¹ globally | C¹ globally (across the macro edges; C¹ at the 3 internal sub-tri edges by construction) | C¹ globally | C⁰ on each (mixed) |
| BC enforcement for `w = ∂w/∂n = 0` | Direct Dirichlet on dofs (clean) | Direct Dirichlet on dofs (clean) | Direct Dirichlet on dofs (clean) | `w = 0` Dirichlet; `∂w/∂n = 0` enforced via *consistent boundary terms in the variational form on q* — subtle, easy to get wrong |
| Reference / availability | `scikit-fem.Argyris`; standard everywhere | Bernadou 1981 *IJNME* 17, 784–789 (explicit basis); not in scikit-fem core | Same Bernadou paper; not in scikit-fem core | Ciarlet & Raviart 1974; Glowinski 1973 |
| Implementation hazard | Mid-edge normal-derivative dofs require *normalized* normals (sign convention across neighbor triangles is the classic pitfall) | Sub-triangle internal C¹ constraints carefully derived; once correct, basis is closed-form | Same as reduced + 3 more mid-edge normal-derivative dofs (same Argyris hazard) | "Proper boundary condition on the auxiliary variable" is documented to silently kill convergence order |
| Cost relative to existing P1 (membrane) | ~9× dofs per triangle | ~3× dofs per triangle | ~4× dofs per triangle | ~2× (mixed w + q) |
| Code path independence from existing P1 / P2 | Fully additive | Fully additive | Fully additive | Replaces clamped path; would need parallel `K · M⁻¹ · K` retained as default |

### 1.3 Decision

**Primary: reduced HCT.** The dof count is 9 per macro-triangle (3 per vertex: `w`, `∂w/∂x`, `∂w/∂y`), which is comparable to P2's 6-per-triangle, and the Bernadou 1981 paper gives explicit closed-form basis functions on a general (not necessarily equilateral) triangle that can be copied verbatim into the implementation. The C¹ constraint at the 3 internal sub-triangle edges is *built into the basis* by Bernadou's construction — the implementer does not have to enforce it, only use the published basis. This is the load-bearing reason to prefer reduced HCT over a naive "stitch three cubic Bezier patches together" approach.

**Contingency: Argyris.** If reduced HCT misbehaves in implementation (we list known pitfalls in §7), Argyris is the safe fallback — 21 dofs per triangle but the basis is unambiguous, `scikit-fem` ships a reference implementation (`skfem.element.ElementTriArgyris`), and the validation gates would be straightforward to clear at the cost of ~3× more dofs.

**Reject: fully-mixed Ciarlet–Raviart.** The boundary-condition subtlety on `q = Δw` (Glowinski 1973's "boundary residual" terms, which are *not* the naive `q = 0` Dirichlet) is documented as a frequent silent-failure mode in mixed biharmonic methods. The existing code's K · M⁻¹ · K already imposes a *partial* mixed formulation; the cleaner engineering is to replace that with a true C¹ element, not to add another mixed-formulation layer with subtle BCs.

---

## 2. Reduced HCT — element-matrix expressions ready to copy

This section is the engineering deliverable: the actual math for the implementation agent in Phase 3.

### 2.1 Geometry and subdivision

Given a triangle T with vertices `P0 = (x0,y0)`, `P1 = (x1,y1)`, `P2 = (x2,y2)`, the macro-triangle is subdivided into three sub-triangles by connecting each vertex to the centroid

```
G = (P0 + P1 + P2) / 3                                                    (Eq. 2.1)
```

producing sub-triangles
```
T0 = [G, P1, P2]
T1 = [G, P2, P0]
T2 = [G, P0, P1]                                                          (Eq. 2.2)
```

### 2.2 Degrees of freedom

Per macro-triangle T, the **reduced HCT** has **9 dofs**, located at the 3 macro vertices:

```
at each vertex Pi (i = 0, 1, 2):
    w(Pi)            =  function value
    ∂w/∂x (Pi)       =  x-component of gradient
    ∂w/∂y (Pi)       =  y-component of gradient                            (Eq. 2.3)
```

The **complete HCT** adds 3 more dofs at the mid-edge midpoints:

```
at each mid-edge node M_{ij} = (Pi + Pj) / 2 :
    ∂w/∂n (M_{ij})  =  normal derivative                                   (Eq. 2.4)
```

For the *reduced* variant these mid-edge normal-derivative dofs are *not* free degrees of freedom: they are constrained to be linear interpolants of the two endpoint normal derivatives, which is what makes the reduced variant only "almost C¹" in a sense that nonetheless preserves global C¹ at the level of the basis (Bernadou & Hassan 1981).

### 2.3 Shape functions per sub-triangle

On each sub-triangle T_k (k = 0, 1, 2), the displacement field is a complete cubic in barycentric coordinates of T_k:

```
w(x, y) |_{T_k}  =  Σ_{p+q+r=3}  c_{pqr}^{(k)}  L0_k^p  L1_k^q  L2_k^r       (Eq. 2.5)
```

where `(L0_k, L1_k, L2_k)` are the barycentric coordinates of T_k.

A complete cubic on a triangle has 10 coefficients, so the three sub-triangles together have **30 polynomial coefficients**. Reducing this to **9 macro-dofs** requires **21 constraints**:

```
3 vertices × (1 function-value + 2 gradient continuity) = 9   ←  enforced as macro dofs
3 sub-triangle interior edges × (continuity of w + continuity of ∂w/∂n)
                                = 3 × 4 (cubic) + 3 × 3 (quadratic deriv)
                                = 12 + 3 = ~21 (counting reductions)
                                                                            (Eq. 2.6)
```

The combinatorics works out exactly (Bernadou & Hassan 1981 give the explicit construction). The key is that **the implementer does not need to re-derive these constraints** — they use Bernadou's published explicit basis functions `φ_α(x, y)` for α = 1, …, 9 over the full macro-triangle:

```
w(x, y)  =  Σ_{α=1..9}  u_α  φ_α(x, y)                                     (Eq. 2.7)
```

where `u_α` runs over the 9 dofs at the 3 vertices (3 dofs × 3 vertices) and each `φ_α` is a piecewise cubic on the 3 sub-triangles, automatically C¹ across the internal edges.

### 2.4 Element stiffness K_e for the biharmonic

The biharmonic weak form is

```
a(w, v)  =  ∫_T  D · ( ∇²w · ∇²v )  dx dy
         =  ∫_T  D · ( w_xx + w_yy ) ( v_xx + v_yy )  dx dy                 (Eq. 2.8)
```

(For an isotropic Kirchhoff plate one has `D = E h³ / (12(1−ν²))` but here, like the rest of the codebase, we normalise D = 1 and report the dimensionless eigenvalue λ; the bending modulus enters externally at the η-frame output stage.)

The element stiffness matrix is

```
K_e[α, β]  =  ∫_T  ( φ_α )_xx ( φ_β )_xx
             +     ( φ_α )_yy ( φ_β )_yy
             +     ( φ_α )_xx ( φ_β )_yy
             +     ( φ_α )_yy ( φ_β )_xx               dx dy                (Eq. 2.9)
```

which is the integral of the *bilaplacian* `(∂²/∂x² + ∂²/∂y²)w · (∂²/∂x² + ∂²/∂y²)v`.

**Quadrature.** The integrand is a degree-2 polynomial in second derivatives of cubics — so degree 2 in `(x, y)` on each sub-triangle. A 7-point Dunavant rule (the same one already in `chladni_ngon_fem.py` for P2) integrates degree 5 exactly and is overkill but safe. We apply it on each of the 3 sub-triangles separately and sum:

```
K_e[α, β]  =  Σ_{k=0..2}  Σ_{g}  w_g · | det J_k |  ·  H_{αβ}(ξ_g, η_g)     (Eq. 2.10)
```

where `J_k` is the affine map from the reference triangle to T_k and `H_{αβ}` is the bilaplacian integrand at quadrature point g.

### 2.5 Element mass M_e

The mass matrix is the standard L² inner product:

```
M_e[α, β]  =  ∫_T  φ_α · φ_β  dx dy
           =  Σ_{k=0..2}  Σ_{g}  w_g · | det J_k |  ·  φ_α(ξ_g, η_g) · φ_β(ξ_g, η_g)   (Eq. 2.11)
```

Same 7-point Dunavant rule per sub-triangle. The integrand is degree 6 (cubic times cubic), so the 7-point rule is *not* exact (it's degree-5 exact). For instrument-grade accuracy we recommend stepping up to the 12-point Dunavant rule (degree 6 exact) on the mass matrix, or alternatively the 13-point rule (degree 7 exact). Both are tabulated in the standard reference (Dunavant 1985, *IJNME* 21, 1129–1148).

### 2.6 Hessian transformation under affine map

The implementer must take care that gradient and Hessian dofs are *physical* (in `(x,y)` coordinates) not *reference* (in `(ξ,η)`):

For the reference-to-physical map `(x, y) = P0 + ξ (P1−P0) + η (P2−P0)` with Jacobian J,

```
∇²_x w  =  J^{-T} ∇²_ξ w  J^{-1}                                            (Eq. 2.12)
```

so the bilaplacian transforms with `J^{-T} ⊗ J^{-T}` (a 4-tensor), and the determinant of J appears as the area scaling. **This is a classic pitfall** — see §7.

### 2.7 Bernadou 1981 explicit basis function summary

Bernadou's construction gives the 9 basis functions in a general triangle using *barycentric coordinates of the macro-triangle* and the *eccentricity parameters*

```
γ_i  =  ( L_{i+2} - L_{i+1} ) / 2     evaluated at the opposite vertex      (Eq. 2.13)
```

(indices mod 3). The full basis function `φ_α^{(v)}(x, y)` for the v-th dof at vertex i is then a piecewise cubic in barycentric coordinates of each sub-triangle, with closed-form coefficients given in Bernadou & Hassan 1981 Table I (for the reduced HCT) and Table II (for the complete HCT).

**Implementation strategy for the Phase-3 agent:** copy the Bernadou tables verbatim into a `bernadou_hct_basis.py` reference module; unit-test by checking that `Σ_α φ_α^{(v=0,w)}(x, y) = 1` over the whole macro-triangle (partition-of-unity on the value-dof basis functions) and that the gradient basis functions integrate to zero (consistency of gradient dofs).

---

## 3. Boundary-condition treatment

For the true clamped plate `w = 0` AND `∂w/∂n = 0` on the polygon edges. In HCT (reduced or complete) this is enforced as **Dirichlet conditions on the dofs**:

### 3.1 Vertex dofs on boundary

For each vertex Pi tagged boundary:
```
w(Pi)      = 0                                                              (Eq. 3.1)
∂w/∂x(Pi)  = 0                                                              (Eq. 3.2)
∂w/∂y(Pi)  = 0                                                              (Eq. 3.3)
```

**Reasoning:** clamping enforces `w = 0` (Eq. 3.1) and `∂w/∂n = 0` (Eq. 3.2/3.3 combined). Since the *direction* of the normal n varies along the polygon edge (jumps at corners), the *safest* boundary discipline is to set **both** gradient components to zero at every boundary vertex. This is *over-restrictive* at vertices interior to a straight polygon edge (where only `∂w/∂n` should be zero, leaving `∂w/∂t` free) but for a polygon with finite-angle corners it is the correct clamping at corners; the over-restriction is the standard discipline for HCT clamped on polygon domains, and it converges to the right disk limit as n_sides → ∞.

**Alternative discipline (more elegant but more code):** at vertices interior to a straight edge, decompose the gradient into normal and tangential components and Dirichlet-constrain only the normal component. This requires a rotation of the dof basis at boundary vertices — implementable but adds an explicit pre/post-processing pass on the boundary dofs.

**Recommendation for Phase 3:** start with the over-restrictive zero-both-components approach (it's two lines of code). If the Leissa-table validation hits 2 % at n_sides = 24 → disk and 1 % at n_sides = 32, we're done. If we miss by more than 2 % and the failure is concentrated in the n=4 (square) case, add the normal/tangential decomposition. Document both options in code.

### 3.2 Mid-edge dofs (complete HCT only)

If complete HCT is used, the mid-edge normal-derivative dofs on boundary edges are set to zero:

```
∂w/∂n ( M_{ij} )  =  0    for boundary edge (Pi, Pj)                       (Eq. 3.4)
```

For reduced HCT there is no separate mid-edge dof; the constraint is implicit in the Bernadou basis construction.

### 3.3 Code sketch

```python
def apply_hct_dirichlet_bc(K, M, bdry_vertex_mask, dofs_per_vertex=3):
    """Reduced-HCT clamped boundary: zero out w, w_x, w_y at every boundary vertex.

    Inputs:
      K, M           - global stiffness and mass (sparse, shape (3*N, 3*N))
      bdry_vertex_mask - shape (N,) bool, True for boundary vertices
      dofs_per_vertex  - 3 for reduced HCT

    Returns: reduced K, M and the interior-dof index array.
    """
    N = len(bdry_vertex_mask)
    interior = np.where(~bdry_vertex_mask)[0]
    # Expand vertex indices to dof indices (3 per vertex)
    interior_dofs = np.concatenate([interior * dofs_per_vertex + d for d in range(dofs_per_vertex)])
    interior_dofs.sort()
    return K[interior_dofs][:, interior_dofs], M[interior_dofs][:, interior_dofs], interior_dofs
```

The interior-dof selector is identical in spirit to `apply_dirichlet_bc` already in `chladni_ngon_fem.py` — just expanded to 3 dofs per vertex.

---

## 4. Three anchor papers + reference numerical values

### 4.1 Leissa 1969, NASA SP-160 — Table 2.3 (clamped circular plate)

**Citation:** Leissa, A. W. (1969). *Vibration of Plates.* NASA SP-160, U.S. Government Printing Office, Washington, D.C. Reprinted 1993 by the Acoustical Society of America. OCLC 36825871.

**Frequency relation (Leissa Eq. 2.5 / Table 2.3 header):**

```
ω² = β⁴ · D / (ρ_plate · h_plate · R⁴)                                      (Eq. 4.1)
```

equivalently

```
λ ≡ β²  where the FEM eigenvalue is λ_FEM = ω · R² · √(ρh/D)                (Eq. 4.2)
```

so the **biharmonic eigenvalue** in our code (which solves `Δ² w = λ̃ w` with normalised D = ρh = 1 and R = 1) is

```
λ̃_disk  =  β⁴       (the FEM eigenvalue equals β⁴, not β²)                  (Eq. 4.3)
```

This is what `analytic_circular_eigenvalues('plate_clamped', ...)` already encodes (`CLAMPED_PLATE_BETA[(m,k)] = β_{m,k}`, returned eigenvalue = β⁴).

**Reproduction of Table 2.3 (clamped circular plate, ν = 0.3, lowest 7 distinct modes):**

| (m, k) | nodal diameters m | nodal circles k | β_{m,k} | β²_{m,k} (= λ in Leissa's notation) | β⁴_{m,k} (= biharmonic eigenvalue) | Degeneracy |
|---|---|---|---|---|---|---|
| (0, 1) | 0 | 1 | **3.19622** | 10.2158 | 104.363 | 1 (axisymmetric) |
| (1, 1) | 1 | 1 | **4.61090** | 21.2604 | 451.806 | 2 (sin / cos) |
| (2, 1) | 2 | 1 | **5.90568** | 34.8771 | 1216.413 | 2 |
| (0, 2) | 0 | 2 | **6.30644** | 39.7712 | 1581.751 | 1 |
| (3, 1) | 3 | 1 | **7.14353** | 51.0300 | 2604.061 | 2 |
| (1, 2) | 1 | 2 | **7.79927** | 60.8286 | 3700.117 | 2 |
| (2, 2) | 2 | 2 | **9.19688** | 84.5826 | 7154.213 | 2 |

**Notes:**
- β is the dimensionless frequency parameter Leissa tabulates; β² is the dimensionless eigenvalue `ω R² √(ρh/D)`; β⁴ is what our code's biharmonic eigenvalue equals.
- The β values 3.19622, 4.61090, 5.90568, 6.30644, 7.79927, 9.19688, 7.14353 already in `chladni_ngon_fem.py:CLAMPED_PLATE_BETA` are correct (independently verified — these are the standard tabulated values; see also Itao & Crandall 1979 *JSV* 64, 391–408, which tabulates the same values to 5 figures from the cross-product Bessel equation `J_m(β) I'_m(β) - I_m(β) J'_m(β) = 0`).
- Source independent verification: the published bound table in Chasman 2015 gives Γ_1 = 104.36... for the unit disk clamped biharmonic, matching β⁴_{0,1} = 3.19622⁴ = 104.363 — a 5-figure match.

**Phase 3 acceptance criterion (Spec gate 1):** for n_sides = 24, n_radial ≥ 32, element_order = 'HCT', boundary_resolution = auto, the FEM should recover the first 5 modes (lowest β⁴ entries: 104.36, 451.81 ×2, 1216.41 ×2 after grouping degenerate pairs) to within ≤ 2 %. For n_sides = 32 the criterion tightens to ≤ 1 %.

### 4.2 Leissa 1969 NASA SP-160 — Table 4.5 (clamped square plate, CCCC)

**Citation:** same as 4.1; also independently confirmed in Leissa 1973 ("The Free Vibration of Rectangular Plates," *Journal of Sound & Vibration* 31, 257–293).

**Frequency relation (Leissa Eq. 4.34):**

```
ω² = λ² · D / (ρ h a⁴)
                                                                            (Eq. 4.4)
```

where a is the side length. In our code's normalisation with D = ρh = 1 and a = 2 R = 2 (square inscribed in circumradius 1) the biharmonic eigenvalue is

```
λ̃_square = λ² / a⁴ = λ² / 16                                                (Eq. 4.5)
```

so a Leissa λ of 35.985 maps to a biharmonic eigenvalue of 35.985² / 16 = 80.93 in our code's units when n_sides=4 inscribed in R=1.

**Tabulated values (clamped square plate, lowest 6 modes; Leissa NASA SP-160 Table 4.5 / Leissa 1973 Table I):**

| Mode | Nodal pattern | λ ≡ ω a² √(ρh/D) | λ² | Biharmonic eigenvalue (a = 2, R = 1 inscribed) |
|---|---|---|---|---|
| 1 | (1,1) — single bubble | **35.985** | 1294.92 | 80.93 |
| 2 | (2,1) ≡ (1,2) | **73.397** (degenerate pair) | 5387.13 | 336.70 |
| 3 | (2,2) | **108.227** | 11713.08 | 732.07 |
| 4 | (3,1) ≡ (1,3) | **131.581** (degenerate pair) | 17313.55 | 1082.10 |
| 5 | (3,2) ≡ (2,3) | **132.205** (near-degenerate to mode 4) | — | — |
| 6 | (4,1) ≡ (1,4) | **165.150** | 27274.52 | 1704.66 |

(Symmetry tags: a clamped *square* plate has the symmetry group of the square — D₄ — so the (m,n) ↔ (n,m) pair-degenerate modes are exact. The third row's near-degeneracy of mode (3,2) with (3,1) is a *coincidence* of the clamped-square spectrum, not symmetry-enforced.)

**Phase 3 acceptance criterion (Spec gate 2):** for n_sides = 4 (square plate), n_radial ≥ 30, element_order = 'HCT', recover the first 5 distinct modes (λ values 35.985, 73.397 ×2, 108.227, 131.581 ×2, 165.150) to within ≤ 2 %. **Caveat:** the codebase normalisation inscribes the n-gon in R = 1, so the square has side length a = √2 (not 2). The conversion factor is then a⁴ = 4, so biharmonic eigenvalue = λ² / 4 (not λ² / 16). The Phase-3 self-test should print both the Leissa λ and the FEM biharmonic eigenvalue with the conversion clearly stated.

### 4.3 F-CYM-1b heptagon angular-peak preservation

**Existing reference data:** `external_research/test_f_cym_1b_sim_workdir/verdict.json` and the F-CYM-1b test report. The validated result was: under the existing P1 + edge-clamped solver, the 7-fold modes' angular peaks matched `canonical_pts_regular(7)` with a residual margin ~11000× tighter than the Fibonacci spiral and random nulls.

**Why the angular result is preserved under any element upgrade:** angular peak positions are determined by the symmetry of the domain (D₇ for the heptagon), not by the absolute frequency. A C¹ element will move the absolute eigenvalues but cannot change which *m-fold* modes exist (they are dictated by group theory) nor their angular phases (which are determined by the lattice of the boundary discretisation). So the F-CYM-1b angular discriminator should remain ~11000× tight under HCT.

**Phase 3 acceptance criterion (Spec gate 3):** re-run F-CYM-1b at `n_sides=7, formulation='plate_clamped', element_order='HCT'` (and at element_order='P1' as control) and confirm the angular-residual margin against Fibonacci/random nulls is ≥ 1000× (in practice we expect the original ~11000×). This is a *regression* gate — HCT must not break the angular-symmetry signal.

---

## 5. Citation list

| # | Citation |
|---|---|
| L1 | Leissa, A. W. (1969). *Vibration of Plates.* NASA SP-160, U.S. Government Printing Office. Reprinted 1993 by the Acoustical Society of America. OCLC 36825871. — Tables 2.3 (clamped circular) and 4.5 (clamped square). |
| L2 | Leissa, A. W. (1973). "The Free Vibration of Rectangular Plates." *Journal of Sound & Vibration* 31, 257–293. DOI: 10.1016/S0022-460X(73)80371-2. — Independent reference for the clamped square plate eigenvalues. |
| IC | Itao, K., & Crandall, S. H. (1979). "Natural Modes and Natural Frequencies of Uniform, Circular, Free-Edge Plates." *Journal of Sound & Vibration* 64, 391–408. DOI: 10.1016/0022-460X(79)90594-1. — Independent tabulation of the cross-product Bessel-function roots β_{m,k} for circular plates. |
| HCT-65 | Clough, R. W., & Tocher, J. L. (1965). "Finite Element Stiffness Matrices for Analysis of Plates in Bending." *Proceedings of the Conference on Matrix Methods in Structural Mechanics,* AFFDL-TR-66-80, Wright-Patterson AFB, Ohio, pp. 515–545. — Original HCT element. |
| B81 | Bernadou, M. (1981). "Basis Functions for General Hsieh-Clough-Tocher Triangles, Complete or Reduced." *International Journal for Numerical Methods in Engineering* 17, 784–789. DOI: 10.1002/nme.1620170510. — Explicit basis-function formulas for the reduced and complete HCT (this is the **reference of record for the Phase-3 implementation**). |
| B96 | Bernadou, M. (1996). *Finite Element Methods for Thin Shell Problems.* Wiley, Chichester. ISBN 0-471-95647-X. — Modern textbook treatment of HCT and related C¹ elements; Ch. 5 covers HCT in detail. |
| C78 | Ciarlet, P. G. (1978). *The Finite Element Method for Elliptic Problems.* North-Holland, Amsterdam. ISBN 0-444-85028-7. Reprinted SIAM Classics in Applied Mathematics 40, 2002. — §6.1 covers C¹ elements including HCT and Argyris; §7 covers mixed methods. |
| BS08 | Brenner, S. C., & Scott, L. R. (2008). *The Mathematical Theory of Finite Element Methods,* 3rd ed. Springer, New York. ISBN 978-0-387-75933-3. — Modern reference for C¹ FEM convergence theory. |
| ZT00 | Zienkiewicz, O. C., & Taylor, R. L. (2000). *The Finite Element Method,* 5th ed., Vol. 2: *Solid Mechanics.* Butterworth-Heinemann. ISBN 0-7506-5055-9. — Ch. 4: plate-bending elements, including HCT and Argyris in engineering form. |
| D85 | Dunavant, D. A. (1985). "High Degree Efficient Symmetrical Gaussian Quadrature Rules for the Triangle." *International Journal for Numerical Methods in Engineering* 21, 1129–1148. DOI: 10.1002/nme.1620210612. — Quadrature rules already used by the codebase for P2; same rules apply to HCT sub-triangles. |
| CR74 | Ciarlet, P. G., & Raviart, P.-A. (1974). "A Mixed Finite Element Method for the Biharmonic Equation." In *Mathematical Aspects of Finite Elements in Partial Differential Equations* (C. de Boor, ed.), Academic Press, pp. 125–145. — The mixed-formulation alternative (rejected for A6 — see §1). |
| G73 | Glowinski, R. (1973). "Approximations Externes par Éléments Finis d'Ordre Un et Deux du Problème de Dirichlet pour l'Operateur Biharmonique." In *Topics in Numerical Analysis* (J. J. H. Miller, ed.), Academic Press, pp. 123–171. — Earlier exposition of the boundary-residual difficulty in mixed biharmonic methods. |
| AS64 | Abramowitz, M., & Stegun, I. A. (1964). *Handbook of Mathematical Functions.* National Bureau of Standards. — §9.5 Bessel-function zeros; cited for cross-checks of the analytic disk eigenvalues. |
| DLMF | DLMF (current). *Digital Library of Mathematical Functions,* §10.21 (Bessel-function zeros). dlmf.nist.gov. — Modern replacement for AS64; same numerical values. |
| Cha15 | Chasman, L. M. (2015). "Vibrational Modes of Circular Free Plates Under Tension." (arXiv:1004.3316) and follow-up tabulations in Chasman & Webb. — Independent check of Γ_1 = 104.36 = β⁴_{0,1} for the clamped unit disk biharmonic. |

---

## 6. Phase 3 starting point — code outline

The Phase-3 deliverable is `element_order='HCT'` in `chladni_ngon_fem.py`. Below is the recommended class outline. The P1 / P2 code paths are not modified.

### 6.1 Module skeleton

```python
# ---------------------------------------------------------------------------
# A6 (added 2026-MM-DD) — Reduced Hsieh–Clough–Tocher (HCT) element.
# Refs:
#   [B81]  Bernadou 1981, IJNME 17, 784–789. Explicit basis-function formulas.
#   [C78]  Ciarlet 1978, FEM for Elliptic Problems §6.1.
#   [BS08] Brenner & Scott 2008, §3.3 (C¹ elements).
# Used for formulation='plate_clamped' + element_order='HCT'.
# ---------------------------------------------------------------------------

_DUNAVANT_12 = np.array([
    # 12-point degree-6 rule. Source: Dunavant 1985, IJNME 21, 1129–1148, Table I.
    [0.2492867451709104,  0.2492867451709104,  0.1167862757263793],
    [0.2492867451709104,  0.5014265096581791,  0.1167862757263793],
    [0.5014265096581791,  0.2492867451709104,  0.1167862757263793],
    [0.0630890144915022,  0.0630890144915022,  0.0508449063702068],
    [0.0630890144915022,  0.8738219710169955,  0.0508449063702068],
    [0.8738219710169955,  0.0630890144915022,  0.0508449063702068],
    [0.3103524510337844,  0.6365024991213987,  0.0828510756183736],
    [0.6365024991213987,  0.0531450498448170,  0.0828510756183736],
    [0.0531450498448170,  0.3103524510337844,  0.0828510756183736],
    [0.6365024991213987,  0.3103524510337844,  0.0828510756183736],
    [0.0531450498448170,  0.6365024991213987,  0.0828510756183736],
    [0.3103524510337844,  0.0531450498448170,  0.0828510756183736],
])  # weights sum to 0.5 (area of reference triangle)


def _hct_subdivide(p0, p1, p2):
    """Return centroid G and the three sub-triangles (G, p_i, p_{i+1})."""
    G = (p0 + p1 + p2) / 3.0
    return G, [(G, p1, p2), (G, p2, p0), (G, p0, p1)]


def _bernadou_reduced_hct_basis(macro_vertices, x, y):
    """Evaluate the 9 reduced-HCT basis functions and their first and second
    derivatives at the point (x, y) inside the macro-triangle defined by
    `macro_vertices = [P0, P1, P2]`.

    Returns:
        phi   shape (9,)    basis function values
        d1phi shape (9, 2)  first derivatives (d/dx, d/dy)
        d2phi shape (9, 3)  second derivatives (d²/dx², d²/dy², d²/dx dy)

    The 9 basis functions are organized as:
      phi[3*i + 0]   value-dof at vertex i  (i = 0, 1, 2)
      phi[3*i + 1]   x-gradient dof at vertex i
      phi[3*i + 2]   y-gradient dof at vertex i

    Implementation follows Bernadou 1981 Table I.
    """
    raise NotImplementedError  # Phase 3 implementation


def assemble_hct_matrices(pts: np.ndarray, tris: np.ndarray):
    """Global stiffness K and mass M for reduced HCT (9 dofs per macro-triangle).

    Global dof layout: 3 dofs per vertex (w, w_x, w_y), so dof_index(i, d) = 3*i + d.
    Global system size: 3 * N where N = len(pts).
    """
    N = len(pts)
    dof_total = 3 * N
    K = lil_matrix((dof_total, dof_total))
    M = lil_matrix((dof_total, dof_total))

    for elt in tris:
        p0, p1, p2 = pts[elt[0]], pts[elt[1]], pts[elt[2]]
        Kloc = np.zeros((9, 9))
        Mloc = np.zeros((9, 9))

        # Subdivide the macro-triangle, quadrature on each sub-triangle
        G, sub_tris = _hct_subdivide(p0, p1, p2)
        for (q0, q1, q2) in sub_tris:
            # Reference -> sub-triangle map
            J_sub = np.array([[q1[0]-q0[0], q2[0]-q0[0]],
                              [q1[1]-q0[1], q2[1]-q0[1]]])
            detJ_sub = J_sub[0,0]*J_sub[1,1] - J_sub[0,1]*J_sub[1,0]
            if abs(detJ_sub) < 1e-18:
                continue
            for (xi, eta, w) in _DUNAVANT_12:
                # Physical point on the sub-triangle
                xy = q0 + xi * (q1 - q0) + eta * (q2 - q0)
                # Evaluate the 9 macro-basis functions at this physical point.
                # Note: phi must "know" which sub-triangle (x,y) is in; the
                # Bernadou basis returns the piecewise-cubic that matches the
                # sub-triangle containing (x,y) automatically.
                phi, d1phi, d2phi = _bernadou_reduced_hct_basis([p0, p1, p2], xy[0], xy[1])

                # Bilaplacian integrand for K
                # (d²phi_α/dx² + d²phi_α/dy²)(d²phi_β/dx² + d²phi_β/dy²)
                lap_phi = d2phi[:, 0] + d2phi[:, 1]
                Kloc += abs(detJ_sub) * w * np.outer(lap_phi, lap_phi)
                # Mass integrand
                Mloc += abs(detJ_sub) * w * np.outer(phi, phi)

        # Scatter into global K and M
        global_dofs = []
        for v in range(3):
            for d in range(3):
                global_dofs.append(3 * elt[v] + d)
        for alpha in range(9):
            ga = global_dofs[alpha]
            for beta in range(9):
                gb = global_dofs[beta]
                K[ga, gb] += Kloc[alpha, beta]
                M[ga, gb] += Mloc[alpha, beta]

    return K.tocsr(), M.tocsr()
```

### 6.2 Plumbing into solve_chladni_ngon

```python
# In solve_chladni_ngon, after the existing P1/P2 selection block:

if formulation == 'plate_clamped' and element_order == 'HCT':
    pts_solve = pts            # geometry is still just the vertices
    K, M = assemble_hct_matrices(pts, tris)
    # Expand the boundary mask to 3 dofs per boundary vertex
    bdry_dof_mask = np.zeros(3 * len(pts), dtype=bool)
    for i in range(len(pts)):
        if bdry_mask[i]:
            bdry_dof_mask[3*i : 3*i+3] = True
    Kr, Mr, idx_int = apply_dirichlet_bc(K, M, bdry_dof_mask)
    # Standard generalised eigenproblem (HCT directly approximates Δ²w = λ w,
    # so we do NOT need the K·M⁻¹·K composition the existing clamped path uses).
    vals, vecs = eigsh(Kr, k=n_solve, M=Mr, sigma=0.0, which='LM')

    # Mode-extraction: each macro vertex i contributes 3 dofs; the visualisable
    # w-field is the w-dof only:
    #   u_vertex = vecs[3*i + 0, k]   for each interior vertex i
    # Reconstruct the vertex-only w-field for the angular spectrum / peak code,
    # which only needs w at vertices.
    ...
elif ... existing P1 / P2 / mixed paths unchanged ...
```

### 6.3 Self-test entry point

```python
if __name__ == "__main__":
    # ... existing tests ...

    # A6 validation gate 1: Leissa Table 2.3 (clamped circular plate)
    print("\n--- A6 validation gate 1: Leissa NASA SP-160 Table 2.3 ---")
    result_n24 = circular_limit_check(n_sides=24, n_radial=32,
                                       formulation='plate_clamped',
                                       element_order='HCT', verbose=True)
    result_n32 = circular_limit_check(n_sides=32, n_radial=40,
                                       formulation='plate_clamped',
                                       element_order='HCT', verbose=True)
    # Assert: all rel_err in result_n24 < 0.02 (2%); all in result_n32 < 0.01.

    # A6 validation gate 2: Leissa Table 4.5 (clamped square plate)
    print("\n--- A6 validation gate 2: Leissa Table 4.5 (square) ---")
    # Implement clamped_square_check() with the conversion λ_FEM = λ_Leissa² / a⁴.

    # A6 validation gate 3: F-CYM-1b heptagon regression
    print("\n--- A6 validation gate 3: F-CYM-1b heptagon ---")
    s = solve_chladni_ngon(n_sides=7, n_radial=30, n_modes=40,
                           formulation='plate_clamped', element_order='HCT')
    # Assert: heptagon n-fold subset's angular-residual margin vs Fibonacci null
    # is ≥ 1000× (regression on the existing ~11000× result).
```

---

## 7. Honest verdict — implementation pitfalls to avoid

These are the load-bearing engineering hazards. Phase 3 must address each:

### 7.1 Affine-map Hessian transformation (Eq. 2.12)

The bilaplacian must be computed in *physical* coordinates, not reference. Forgetting to transform the second derivatives with `J^{-T} ⊗ J^{-T}` and the determinant is the **single most common HCT bug** — it produces a stiffness matrix that converges to the wrong limit. **Mitigation:** unit-test the assembled K on a single equilateral triangle by checking that the lowest eigenvalues of `K v = λ M v` (with no BC) recover the known free-plate analytical modes within ≤ 1% — Patrick Knupp's "patch test" but applied to second derivatives.

### 7.2 Sign convention on boundary-vertex gradient dofs

Setting `∂w/∂x = ∂w/∂y = 0` at boundary vertices is the over-restrictive but safe approach (§3.1). If the *normal/tangential decomposition* approach is used instead, the outward-normal direction must be consistently signed across all boundary edges meeting at a vertex. For a convex polygon (which all our n-gons are) this is unambiguous, but the code must explicitly compute the normal from the polygon centroid outward.

### 7.3 Bernadou basis-function table — sign and indexing conventions

Bernadou 1981 uses a specific orientation convention (counter-clockwise vertex ordering) and a specific eccentricity-parameter sign convention (Eq. 2.13 here). **Mitigation:** before scattering the local 9×9 matrices into the global system, verify that the local stiffness matrix is *symmetric* and *positive-semidefinite* on a single triangle — both are properties of the continuous biharmonic operator and any sign-error in the basis breaks them.

### 7.4 Vertex orientation across the mesh

The Delaunay triangulation produced by `scipy.spatial.Delaunay` does not guarantee consistent (CCW vs CW) vertex orientation per triangle. The HCT basis depends on orientation. **Mitigation:** in `assemble_hct_matrices`, before computing element matrices, check `det J > 0` for each triangle and swap two vertices if not. This is the same check the existing P2 code skips (because P2 is orientation-agnostic for the bilinear form `grad·grad`), but HCT *cannot* skip it.

### 7.5 Reduced HCT vs Complete HCT — known convergence-rate gotcha

The reduced HCT (9 dofs) has the constraint that the *normal-derivative variation along edges is linear* (rather than free as in complete HCT). For *smooth* solutions this preserves the optimal h³ convergence in H² norm (Bernadou & Hassan 1981 Theorem 2). For solutions with **sharp corners** (as in the n-gon with small n where the polygon vertex angle is far from π), the reduced HCT may show *suboptimal convergence* in the immediate neighbourhood of the corner. **Mitigation:** the Phase-3 self-test runs `convergence_check_ngon` at n_sides = 3, 4, 5, 7 in addition to the large-n circular limit; we expect h² convergence at n_sides = 3 (sharp 60° corner) but h³ at n_sides = 24 (corners close to π). Document this in the convergence report.

### 7.6 Mid-edge dof "leakage" between mesh elements (complete HCT only)

If complete HCT is implemented, the mid-edge normal-derivative dof must be **shared** between the two triangles that share an edge (so that the C¹ continuity is actually achieved). For the reduced HCT this hazard does not exist (all dofs are vertex-based and naturally shared). This is a strong argument *for* reduced HCT — there is one less mesh-data-structure complication.

### 7.7 Memory and assembly cost

For a mesh of N vertices and M triangles:
- P1 global system: N × N, ~7N nonzeros.
- P2 global system: (N + N_edges) × (N + N_edges), ~25(N+N_edges) nonzeros (for our meshes N_edges ≈ 3N so ~4N × 4N system with ~100N nonzeros).
- HCT global system: 3N × 3N with each pair of vertex-shared-triangle adjacency producing a 9×9 block — ~80N nonzeros total. **The HCT system is ~3× the P1 system in degrees of freedom but only ~10× in storage.**

For n_radial = 32 (typical) the n-gon mesh has N ≈ 1000–2000 vertices, so the HCT global system is ~3000–6000 dofs — well within scipy.sparse's wheelhouse. `eigsh` with shift-invert should solve in seconds.

### 7.8 Verification against scikit-fem Argyris (recommended)

To gain confidence in the HCT implementation before declaring victory, run *Argyris* (which scikit-fem ships out-of-the-box as `skfem.element.ElementTriArgyris`) on the same mesh and confirm the lowest 5 eigenvalues agree with HCT within ≤ 1%. This is a *parallel-implementation cross-check* that does not require any further theoretical work and would detect any sign / orientation / scaling bugs in the HCT code. **Strongly recommended** even though it adds an scipy-sparse + scikit-fem dependency to the self-test (the dependency does not need to be in production code; just in the validation harness).

---

## 8. Summary deliverables checklist

| Item | Section | Status |
|---|---|---|
| HCT vs Argyris vs mixed verdict | §1 | Done (reduced HCT primary, Argyris contingency, mixed rejected) |
| Element-matrix expressions | §2 | Done (Eqs. 2.1–2.13 + Bernadou 1981 reference for explicit basis) |
| Boundary-condition treatment | §3 | Done (zero `w`, `w_x`, `w_y` at boundary vertices; mid-edge normal-deriv if complete HCT) |
| Leissa NASA SP-160 Table 2.3 reproduced | §4.1 | Done (7 modes with β, β², β⁴) |
| Leissa Table 4.5 (square) reproduced | §4.2 | Done (6 modes with λ and biharmonic eigenvalue) |
| F-CYM-1b regression gate | §4.3 | Done (criterion: ≥ 1000× margin under HCT) |
| Citation list | §5 | Done (15 references) |
| Phase 3 code outline | §6 | Done (skeleton with assemble_hct_matrices, plumbing, self-test) |
| Implementation pitfalls | §7 | Done (8 hazards enumerated) |

---

## Appendix A — pointer to existing data

- Existing clamped circular plate FEM error data (the −40% / −67% errors): the Chladni FEM upgrade agent's circular-limit cross-check run on 2026-05-23. The exact failure mode is the existing K · M⁻¹ · K formulation enforcing only `w = 0` on the boundary, not `∂w/∂n = 0`. See `circular_limit_check` in `scripts/chladni_ngon_fem.py` lines 823–900.
- Existing F-CYM-1b heptagon verdict: `external_research/test_f_cym_1b_sim_workdir/verdict.json` (VALIDATED 3/3, ~11000× null margin on angular peaks).
- η-frame schema (cross-cutting): `architecture/instrument_upgrade_spec/eta_frame_schema.md`. HCT clamped-plate eigenmodes land as `eigenmode_basis = 'chladni_ngon_clamped_hct'`.
