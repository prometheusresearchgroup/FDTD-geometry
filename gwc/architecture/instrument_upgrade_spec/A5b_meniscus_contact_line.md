# A5b — Meniscus + contact-line damping

**Status:** SPEC LOCKED 2026-05-23. Phase 1 of the upgrade pass.
**Scope:** Add the third damping channel to the modal free-surface
simulators (Substrate A torus is wall-less and excluded; Substrate C
liquid disk is the primary target). Replaces the pinned-asymptote
contact-line BC that the A1 Stokes-BL agent honestly flagged.

## Phase 2 amendments (2026-05-23)

Phase 2 research agent (`phase2_research/A5b_research_meniscus_contact_line.md`) corrected several specifics:

- **Miles 1991 citation correction.** The damping paper is **Miles 1991 *J. Fluid Mech.* 222, 197–205** ("The capillary boundary layer for standing waves") — NOT *Proc. R. Soc. Lond. A* 432 as the §"Validation gates" below writes. Phase 3 code docstrings + manifest citations must use the JFM 222 reference.
- **Hocking BC reframing — critical.** The master condition is `∂η/∂t|_wall = Λ · ∂η/∂r|_wall` (Hocking 1987 eq. H1). **Both pinned (Λ=0) and free (Λ→∞) limits are dissipationless** — all contact-line damping lives in the *finite* Λ regime. The spec's "free default" is correct in language but means **finite-large Λ, not Λ→∞**. Recommended default Λ ≈ 0.1 m/s for clean water on glass.
- **Closed-form Γ_contact** is a Lorentzian in Λ, peaking at Λ ≈ ω · L_n (mode length-scale). Working formula: `Γ_contact = h_cl · ψ_n(R)² / ∫ ψ_n²·r dr`.
- **Galinstan contact-angle uncertainty.** Liu-Sen-Kim 2012 gives 146.8°/121.5° on glass in N₂; **everything else for Galinstan is ±15–20°** because the oxide skin dominates apparent angles. **Galinstan-on-Cu deliberately excluded** from the contact-angle table — cross-referenced to `external_research/liquid_metal_receiver_materials_2026-05-22.md` corrosion documentation.
- **Anchor table values pending transcription.** Miles 1991 ℱ-table and Henderson-Miles 1994 Table 2 are not web-extractable; Phase 3 must obtain the printed JFM papers and transcribe before declaring self-tests pass.
- **Self-consistency confirmed:** A5b is "**recompute A1's Γ_BL_wall against η_0(r) AND add Γ_contact**" — not just "add Γ_contact on top."

## Why

Substrate C currently uses a pinned/clamped-equivalent contact-line BC
in its A1 Stokes boundary-layer damping. Real Faraday experiments show
contact-line damping is a **third significant dissipation channel**,
distinct from bulk viscosity and Stokes-layer wall/bottom losses —
especially important for thin layers and low μ (Henderson & Miles 1994
showed it dominates over the Stokes-layer terms at low μ in shallow water).

Two effects to model:

1. **Static meniscus** — the resting surface curves near the rim from the
   contact-angle boundary condition. This sets the equilibrium surface
   shape (not just damping) and the per-mode wall integrals.

2. **Dynamic contact-line damping** — when the contact line moves
   (the surface near the rim oscillates), additional dissipation comes
   from the visco-capillary stress at the contact line. Miles 1991
   gives the linearized analytical coefficient; Hocking distinguishes
   pinned vs free contact-line regimes.

## Physics

**Static meniscus (Young–Laplace):**
For an axisymmetric vessel of radius R, fluid depth h, contact angle θ_c,
the static surface shape η_0(r) near the rim satisfies the Young–Laplace
ODE:

  `σ · d/dr[ (r · η_0' ) / sqrt(1 + η_0'²) ] = ρ · g · r · η_0`

with BCs `η_0'(0) = 0` (axis symmetry; flat at center far from rim) and
`η_0'(R) = tan(π/2 − θ_c)` (contact angle at the wall). Solve as a 1D ODE
(scipy.solve_bvp or shooting).

Length scale: capillary length `λ_c = sqrt(σ / (ρ·g))`. The meniscus
extends ~λ_c into the interior; outside that band the surface is flat.

**Dynamic contact-line damping (Miles 1991 / Hocking):**
Linearized per-mode damping rate contribution:

  `Γ_contact ≈ h_cl · (mode's surface displacement at r=R)² / mode's energy`

where `h_cl` is a phenomenological contact-line damping coefficient
parameterized by contact angle, contact-line mobility, and ν. For the
pinned regime (small-amplitude / surfactant-stabilized): a different
analytical form (lower damping). Henderson & Miles 1994 Table 2 gives
measured h_cl for water on glass; Cocciaro–Faetti–Nobili 1991 gives
glycerin/silicone-oil values.

## Sub-tasks

| # | Task | Inputs | Outputs |
|---|---|---|---|
| A5b.1 | Static-meniscus solver (Young–Laplace BVP). | (ρ, σ, g, R, θ_c) | η_0(r) static profile |
| A5b.2 | Dynamic contact-line damping coefficient: analytical formula per mode + wall-integral evaluator. Handle both pinned and free regimes; default to free (more physically realistic for clean fluids). | mode eigenfunction at r=R, h_cl | Γ_contact per mode |
| A5b.3 | Material × wall contact-angle table: per-material-preset + per-wall-material θ_c values from the literature. Span the user's interest range: water/glycerin/silicone-oil on glass / PTFE / steel; mercury on glass / PTFE; Galinstan on glass / Cu / Ni. | literature | `MeniscusParams(θ_c, h_cl)` data tables |
| A5b.4 | Integrate into Substrate C's `damping_model='full_stokes'` path as an additive `Γ_contact` term. The static meniscus shape modifies the eigenmode wall integrals in the existing Stokes-BL terms — re-compute those self-consistently with the new η_0. | substrate_c code + meniscus solver | upgraded `damping_for_disk_catalog` |
| A5b.5 | Validation suite (see below). | reference data | pass/fail per case |

## Validation gates (3 anchor papers)

1. **Miles 1991** *Proc. R. Soc. Lond. A* 432, 671–678 — "On surface waves
   with zero contact angle." Pure-water-on-glass theoretical contact-line
   damping coefficient. Pass: simulator reproduces Miles's analytical
   `Γ_contact(k, ω, θ_c=0)` per mode within **~10%**.

2. **Henderson & Miles 1994** *J. Fluid Mech.* 275, 285–299 — measured
   total damping for water on glass, multiple modes, multiple depths.
   Pass: simulator's `Γ_bulk + Γ_BL + Γ_contact` matches the paper's
   Table 2 measured values within **~20%** across the lowest 5 modes.
   (Henderson & Miles already validated A1; A5b extends to include the
   contact-line term that A1 left out.)

3. **Cocciaro, Faetti & Nobili 1991** *J. Fluid Mech.* 231, 325–343 —
   experimental contact-line damping in viscous fluids (silicone oil,
   glycerin). Pass: simulator reproduces the trend of `Γ_contact` vs
   contact-line mobility within **~30%** (this paper has more scatter
   in published values — qualitative trend match is what we ask of it).

## Inputs / outputs

**Inputs:** material preset (ρ, σ, μ), wall material → contact angle θ_c,
vessel geometry (R, h), regime (pinned / free).

**Outputs:** static meniscus η_0(r); per-mode Γ_contact; updated
`damping_for_disk_catalog` that includes the contact-line channel.

## Risks / dependencies

- **Contact-angle literature scatter** — measured θ_c values vary by
  technique and surface preparation. Mitigate: per-material preset
  range (θ_c ± uncertainty) with a sensitivity analysis on the run
  manifest.
- **Pinned-vs-free regime ambiguity** — for clean Faraday experiments
  the free regime is the default; surfactant contamination drives toward
  pinned. Document the choice; allow override.
- **Self-consistency with the static meniscus:** A1's Stokes-BL wall
  integrals assume a flat surface; with the meniscus, the wall integrals
  use η_0(r). A5b.4 must re-run those integrals self-consistently —
  this is not just "add Γ_contact"; it's "recompute Γ_BL_wall against
  the curved static surface AND add Γ_contact." Honest implementation
  flag.

## Cross-references

- **A1** (already landed) — A5b extends `damping_model='full_stokes'`
  with the contact-line channel and re-integrates wall terms against
  the static meniscus.
- **A4 (BASILISK)** — BASILISK can include a contact-line model;
  cross-calibrate A5b's analytical Γ_contact against BASILISK runs in
  matched configurations.
- **η-frame schema** — meniscus + contact-line parameters land in
  the per-run manifest.

## Phase 2 research-agent deliverable

A literature note containing:
- Exact analytical formulas for h_cl in pinned and free regimes
  (Miles 1991, Hocking 1987).
- Compiled contact-angle table (material × wall) with citations.
- The exact published Γ_contact / total damping values from each of the
  3 anchor papers (with table refs).
- Honest note on the pinned-vs-free default for clean experiments.

## Phase 3 implementation-agent deliverable

- **New file:** `scripts/cymatic_discovery_simulator/meniscus.py` —
  static meniscus BVP solver + dynamic contact-line damping module.
- **New data:** `scripts/cymatic_discovery_simulator/contact_angle_table.py`
  with material × wall θ_c values + citations.
- **Modified:** `damping_models.py` — `damping_for_disk_catalog` accepts
  `meniscus_params` and emits `Γ_total` including contact-line.
- **Modified:** `substrate_c_liquid_cymatic.py` — `LiquidSimConfig` adds
  `wall_material` + `regime`; threading through to the meniscus call.
- **Self-test:** all 3 validation gates with quoted published values
  and the simulator's prediction side-by-side; manifest with config
  hash, citation list, regime.
