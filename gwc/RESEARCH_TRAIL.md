# GWC Research Trail — top-level pointer

> The canonical per-thread research trail lives at
> `tests/RESEARCH_TRAIL.md`. That file holds every research thread in
> chronological order with the same structure: **Trigger / Investigation /
> Finding / Impact on approach / Active pursuit / Documentation.**
>
> This top-level pointer exists because findings outside `tests/lookup_findings/`
> (e.g. `findings/57_t17_phase2_dim_speed_verdict.md`) need a project-root
> anchor for their trail entries. The latest trail entries always live in the
> canonical file.

## Latest entries (this session)

- 2026-05-16 — Threads 33+34 — Chained symmetry-group -> polarization-
  complementarity-class test. Step 1 (group label) PASS_WORKABLE on
  literal rule but STRUCTURALLY WEAK (Oh spans 3 classes). Step 2
  (eigenmode degeneracy) **NO** (0.40 match fraction). Step 3 (expanded
  shape sweep) NOT triggered -- chain closed. High degen necessary but
  not sufficient for complementary. See `findings/65_step1_symmetry_correlation.md`,
  `findings/66_step2_eigenmode_degeneracy.md` for details.
- 2026-05-15 — Thread 23 — T-17 Phase 2 verdict LANDED, **HONEST_NEGATIVE F1**
  (method bug); dim-c-ladder UNTESTED at substrate level. See
  `tests/RESEARCH_TRAIL.md` Thread 23 entry for the full trail and
  `findings/57_t17_phase2_dim_speed_verdict.md` for the finding doc.

## How to use

- Append new entries to the canonical file `tests/RESEARCH_TRAIL.md`, not here.
- This pointer lists only the most recent landings + the canonical file path.
