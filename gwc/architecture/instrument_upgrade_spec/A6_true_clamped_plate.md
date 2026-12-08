# A6 — True clamped-plate FEM

**Status:** SPEC LOCKED 2026-05-23. Phase 1 of the upgrade pass.
Added to the roster based on today's Chladni-FEM upgrade agent's finding.
**Scope:** Fix the pre-existing −40% to −67% absolute-eigenvalue error in
Substrate 1's `formulation='plate_clamped'` path by implementing a *true*
clamped biharmonic — `w = 0` AND `∂w/∂n = 0` on the boundary, not just
`w = 0`.

## Phase 2 amendments (2026-05-23)

Phase 2 research agent (`phase2_research/A6_research_hct_clamped_plate.md`) confirmed and refined the HCT recommendation:

- **Reduced HCT (9 dofs/triangle)** confirmed as the primary path, using **Bernadou 1981 *IJNME* 17(5), 1149–1167** Tables I & II as the reference of record for the explicit basis-function formulas.
- **Argyris (21 dofs) held in reserve** — `scikit-fem` ships `ElementTriArgyris` which can serve as a cross-check in the validation harness.
- **Fully-mixed Ciarlet-Raviart REJECTED.** The boundary-condition subtlety on the auxiliary field `q = Δw` is a documented silent-failure mode; not worth the simplicity tradeoff for instrument-grade work.
- **Leissa NASA SP-160 Table 2.3 reproduced** in the research note; values already match `CLAMPED_PLATE_BETA` in `chladni_ngon_fem.py` (3.19622, 4.61090, 5.90568, 6.30644, 7.79927, 9.19688, 7.14353).
- **n=4 square conversion factor.** Codebase inscribes n-gons in R=1, so n=4 square has side `a=√2` (NOT 2). The biharmonic eigenvalue conversion factor when comparing to Leissa Table 4.5 clamped-square values is `λ²/4`, not `λ²/16`. Phase 3 must apply this.
- **Boundary conditions:** clamping enforced as Dirichlet on the 3 vertex dofs (`w = w_x = w_y = 0`) at every boundary vertex. Over-restrictive at non-corner boundary vertices — documented; optional normal/tangential decomposition variant noted.
- **8 implementation pitfalls** enumerated in the research note. Pitfall #1 is the affine-map Hessian transformation (the classic HCT bug). **Strong recommendation:** cross-check against `skfem.element.ElementTriArgyris` in the validation harness.

## Why

The existing `chladni_ngon_fem.py` clamped-plate solver uses the
Ciarlet–Raviart mixed formulation `K · M⁻¹ · K` with lumped mass. Today's
agent compared n=24 P1 clamped eigenvalues against Leissa (NASA SP-160
Table 2.3, the analytic clamped circular plate) and found errors of
**−40% to −67%**. Root cause: the existing solver enforces only `w = 0`
on the boundary, not also `∂w/∂n = 0`. True clamping requires both.

The F-CYM-1b "VALIDATED 3/3" verdict still stands — it was on **angular
peak positions**, which are symmetry-determined and robust to absolute-
frequency error. But for scientific-instrument-grade *absolute*
frequencies on a physical Chladni plate, A6 is required.

## Two valid paths — Phase-2 agent picks one with rationale

### Option A — C¹ element (Argyris or Hsieh–Clough–Tocher / HCT)

A C¹ element enforces continuity of `w` AND `∂w/∂n` across element
boundaries, so the clamping BC ( `w = ∂w/∂n = 0` on the polygon edge)
is a natural Dirichlet condition on the element dofs.
- **Argyris triangle:** 21 dofs (6 vertex dofs × 3 vertices + 1 normal-
  derivative dof × 3 mid-edge nodes), polynomial degree 5 per triangle.
  Mathematically clean; well-studied; reference: Ciarlet 1978 *FEM for
  Elliptic Problems*.
- **HCT (Hsieh–Clough–Tocher) macro-triangle:** 9 dofs (3 per vertex);
  the triangle is subdivided into 3 sub-triangles each cubic; matches
  C¹ across sub-triangle boundaries by construction. Fewer dofs than
  Argyris; standard in plate-bending FEM.

**Recommended within Option A: HCT** (lighter dof count; well-suited to
the existing Delaunay mesh).

### Option B — Fully-mixed Ciarlet–Raviart with auxiliary Δw variable

Introduce the auxiliary field `q = Δw` and solve the coupled system

  `Δw = q`,  `Δq = λ w`

with BCs `w = 0` AND `q + (∂w/∂n)·∇·n_term = 0` chosen so that `∂w/∂n = 0`
on the boundary is *also* enforced. Reference: Ciarlet & Raviart 1974;
Glowinski 1973. P1 elements on both `w` and `q`. Simpler implementation
than C¹; the proper BCs on `q` are the subtle part.

### Recommendation

**HCT (Option A) as the primary path.** Reasons:
- More straightforward proper BC enforcement (just Dirichlet on the
  C¹ dofs).
- Plate-bending standard with extensive literature.
- The existing P1 / P2 infrastructure in `chladni_ngon_fem.py` is
  the membrane side; HCT slots in as a separate `formulation='plate_clamped_hct'`
  variant alongside, doesn't disturb the membrane / SS solvers.

Phase-2 agent confirms or overrides with rationale.

## Sub-tasks (HCT path)

| # | Task | Inputs | Outputs |
|---|---|---|---|
| A6.1 | HCT element-matrix code (3-sub-triangle, cubic per sub-triangle, C¹ across sub-triangle boundaries). Standard textbook material. | mesh + element-order = HCT | per-element stiffness + mass matrices |
| A6.2 | Global assembly + Dirichlet BC (`w = 0` AND `∂w/∂n = 0` on the boundary edges). | mesh, BC tags | global K, M |
| A6.3 | Integrate into `chladni_ngon_fem.py` as `element_order='HCT'` (in addition to existing `'P1'`, `'P2'`). Plumb through `solve_chladni_ngon` and `formulation='plate_clamped'`. | substrate 1 code | upgraded solver |
| A6.4 | Mesh convergence check for HCT (similar to existing P2 convergence). | reference cases | convergence ladder |
| A6.5 | Validation: re-run today's circular-limit cross-check (n=24, n=32 → disk) and match Leissa NASA SP-160 Table 2.3. | reference data | per-mode pass/fail |

## Validation gates (3 anchor cases)

1. **Leissa 1969 NASA SP-160 Table 2.3** — clamped circular plate.
   The agent's circular-limit cross-check today gave −40%/−67% errors
   on this table. Pass criterion: A6 (HCT clamped) recovers Leissa's
   `β²_{m,k}` values to within **≤ 2%** on the lowest 5 modes for
   n_sides = 24 → disk (and ≤ 1% for n_sides = 32).

2. **Clamped square plate (Leissa 1973** *Vibration of Plates*) —
   the n=4 (square) clamped plate has tabulated eigenfrequencies.
   Pass: lowest 5 modes within **≤ 2%**.

3. **F-CYM-1b angular-peak preservation.** Re-run the heptagon F-CYM-1b
   case under `element_order='HCT'`. The angular peak positions must
   still beat the Fibonacci/random nulls by orders of magnitude (the
   F-CYM-1b VALIDATED 3/3 verdict gate; agent showed today's edge-
   clamped P1 hits ~11000× margin). HCT must preserve that.

## Inputs / outputs

**Inputs:** existing `chladni_ngon_fem.py` mesh + BC tagging; new
`element_order='HCT'` selector for `formulation='plate_clamped'`.

**Outputs:** eigenfrequencies/eigenmodes for the true clamped biharmonic;
the `formulation='plate_clamped' + element_order='HCT'` combo is the
scientific-instrument-grade Chladni-plate solver.

## Risks / dependencies

- **HCT implementation correctness** is the load-bearing risk. The
  agent must validate against analytical clamped-plate eigenvalues
  (the n_sides → disk limit) — that's exactly validation gate 1.
- **The existing P1 / P2 / Ciarlet–Raviart path stays as a back-compat
  default.** A6 is an additive new `element_order` value, NOT a
  replacement of the existing default. The user might want to compare
  the old K·M⁻¹·K behavior side-by-side with the true clamped HCT.
- **Memory / compute:** HCT has more dofs per triangle than P1 (9 vs 3
  vertex dofs). At the same n_radial the global system is larger;
  documented.

## Cross-references

- **Chladni FEM upgrades (already landed today)** — A6 is additive on
  top of A5a (proper edge clamping) and B1 (P2 selectable for
  membrane/SS). All three coexist as `element_order` selections.
- **η-frame schema** — clamped-plate eigenmodes land as
  `eigenmode_basis = 'chladni_ngon_clamped_hct'` per the schema.

## Phase 2 research-agent deliverable

A literature note containing:
- HCT element formulation reference (Ciarlet 1978, or Bernadou & Boisserie
  1982 for the modern HCT description).
- Verified the HCT element-matrix expressions to copy into code.
- Tabulated Leissa NASA SP-160 Table 2.3 values for the Phase-3 agent
  to validate against.
- Honest verdict on whether HCT vs Argyris vs fully-mixed Ciarlet–Raviart
  is the right call given the existing codebase (Phase-2 agent can
  override the HCT recommendation with rationale).

## Phase 3 implementation-agent deliverable

- **Modified:** `scripts/chladni_ngon_fem.py` — `element_order='HCT'`
  added; plumbed through `formulation='plate_clamped'`.
- **New module (optional split):** `scripts/chladni_hct.py` for the
  HCT element matrices if it's cleaner to factor out.
- **Self-test:** all 3 validation gates with quoted Leissa values and
  the simulator's prediction side-by-side. Convergence ladder for
  HCT. Manifest with config hash, citation list, element-order tag.
