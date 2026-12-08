# Cymatics Scientific-Instrument Upgrade — Specification Set

**Phase 1 of the upgrade pipeline. Locked 2026-05-23.**

Four physics upgrades plus the cross-cutting data schema, sized for parallel
implementation by multiple coding agents. Each spec is the **contract** for
its downstream research + implementation agents — terminology, sub-tasks,
validation gates, deliverables.

## The specs

- **A2** — Curved-torus Laplace–Beltrami eigenmodes (`A2_curved_torus_eigenmodes.md`)
- **A4** — Full nonlinear free-surface NS via BASILISK (`A4_basilisk_full_nonlinear_NS.md`)
- **A5b** — Meniscus + contact-line damping (`A5b_meniscus_contact_line.md`)
- **A6** — True clamped-plate FEM (`A6_true_clamped_plate.md`)
- **η-frame schema** (`eta_frame_schema.md`) — cross-cutting; the canonical
  data format every substrate emits and the cipher-v13 interface.

## Pipeline

1. **Phase 1 — Specifications** (this directory, complete).
2. **Phase 2 — Research agents** (parallel, one per upgrade): literature
   anchors, exact numerical reference values, implementation outline.
3. **Phase 3 — Implementation agents** (parallel sub-tasks per upgrade).
4. **Phase 4 — Validation & audit** (runs the harness; emits per-upgrade
   audit reports).
5. **Phase 5 — Web-deployment scoping** (hybrid: modal in-browser via
   Pyodide; CFD server-side with pre-computed frame sequences streamed to
   the website; full version local for actual experiments).

## Quality standards (audit discipline — non-negotiable)

- Every formula cited (paper + equation number) at the call site in code.
- Every parameter documented in code + included in the run manifest.
- Every upgrade validated against **≥ 3 anchor papers** (user spec).
- Construction-equality null carried on every upgraded run.
- Canonical η-frame schema for every output (no per-substrate ad-hoc formats).
- Code-version hash (git commit) + full parameter dump + citation list in
  every run's `manifest.json`.

## Cipher v13 reading-grid (deferred — separate plan)

The η-frame schema is the interface the cipher v13 reading-grid will
consume. The grid's design — which v13 reading modes (Cone A, Cone B,
helical chirality, K-cone overlay, frustration cascade, etc.) consume
which substrate observables, and how the multi-substrate combination layer
works — is a **separate planning conversation** per the 2026-05-23
directive. To be designed after the **cipher v13 engine** itself is
specified ("completely true to the cipher, no shortcuts, no assumptions,
full dynamics of reading"). The η-frame schema in this spec set is
designed to be **lossless and observable-agnostic** so it can serve any
reading-grid design without rework.

## Deployment-tier separation (per user directive 2026-05-23)

| Tier | What it runs | Where |
|---|---|---|
| **Full / experimental** | All substrates (Substrates 1, A, B, C upgraded + BASILISK full NS + cipher v13 engine) | Local + Hetzner box; for actual experiments, validation, audit |
| **Public website** | As much as feasible — modal substrates in-browser via Pyodide; BASILISK pre-computed reference frame sequences streamed; cipher v13 engine subset if compute permits | Public-facing |

The same canonical η-frame schema serves both tiers — local runs save full
frames; website serves curated reference cases.
