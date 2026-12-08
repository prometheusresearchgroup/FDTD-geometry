# Geometric Wave Compute (GWC) — Home for Truth

This folder is the single source of truth for the Geometric Wave Compute substrate. The active sim directory (`/root/tpu_resim_2026_05_09/`), the 619-shape FDTD library (`project_prometheus/research_data_raw/cipher_v12/`), the patent portfolio, and the cipher v12 work all feed into this folder. Everything authoritative about the compute project lives here or is pointed to from here.

If you (or any future contributor or AI assistant) is picking up this project cold, read in this order:

0. **`SESSION_STATE.md`** — *read FIRST.* In-flight work (background agents, Hetzner sims), immediate next steps, direction. Updated continuously during active sessions. Tells you what's already happening so you don't duplicate it.
1. **`CANONICAL_STATE.md`** — what's true right now, what's open, what's next.
2. **`GLOSSARY.md`** — every term that needs precision (cell, cluster, region, device, fingerprint, decoh, dim_context, f+A|t, etc.).
3. **`PROGRAMMING_SURFACE.md`** — the full operator surface: `(shape, f, A, decoh, dim_context, drive_phase, drive_mode) → fingerprint`.
4. **`architecture/01_cell_layer.md`** — the foundation. Everything else builds on this.
5. **`architecture/02_cluster_layer.md`** — the live open question.
6. **`physics/`** — the operator framework, Fibonacci bands, frequency scaling, decoherence-as-selector, amplitude confound.
7. **`primitives/`** — what shapes are validated / marginal / falsified.
8. **`tests/INDEX.md`** — what each test established.
9. **`data/DATA_LOCATIONS.md`** — where the raw simulation data lives, both local and Hetzner.
10. **`data/master_json_audit_*.md`** — data-quality audit of the 619-shape fingerprint dictionary. Re-run when the library grows.
11. **`data/engine_gaps.md`** — FDTD engine limitations and required extensions (e.g., non-convex shape support).
12. **`decisions/`** — architectural decision records.
13. **`changelog.md`** — every state-touching change, dated.
14. **`RELATED_RESEARCH.md`** — bidirectional index of how GWC findings feed back into adjacent research (TLT, cipher v12, alchemical geometry, lattice/circuit, 4D, dimensional birth, geometric_compiler), and which theory claims GWC's working assumptions lean on.
15. **`COMPILER_INTERFACE.md`** — what the geometric_compiler project consumes from GWC. Bidirectional with `geometric_compiler/docs/gwc_interface.md`.
16. **`unrelated_insights/`** — ideas surfaced during GWC work that don't fit the substrate but deserve to be kept. Companion to `RELATED_RESEARCH.md` (which handles things that DO fit adjacent arcs).

## Maintenance discipline

- **`CANONICAL_STATE.md` is the only file that gets re-edited often.** Everything else under `architecture/`, `physics/`, `primitives/` is stable once written. New findings go in `changelog.md` first, then promoted into a numbered file.
- **Every claim cites a test, a sim result, or a specific cipher version.** If it can't be cited, it goes in `tests/pending.md` or is flagged in-line as `UNSOURCED`.
- **No file over ~300 lines.** Long content goes into a subfolder so the index stays browsable.
- **Stale-data tax.** When a state-touching finding lands, the cost of leaving stale claims in this folder is higher than the cost of editing. Update on landing or flag in `changelog.md` immediately.

## Project entity

- **Name:** Geometric Wave Compute (GWC). Older folder name `harmonic_parallel_compute` is deprecated for active work but its data is preserved.
- **Parent entity:** Project Prometheus Research Group LLC (Iowa, formed March 2026).
- **Owner:** Jonathan Shelton.
- **Project brain ID:** 38 (slug `geometric_wave_compute`, entity 349 Prometheus Research Group). Held distinct from brain id 3 (`harmonic_compute`) per Jonathan 2026-05-13 — they are SEPARATE research projects, not aliases. The compiler companion project is brain ID 35 (`geometric_compiler`).

## Adjacent projects (pointers, not duplicates)

- **Geometric Compiler** — `/root/rhetroiluso/prometheus_research_group/geometric_compiler/` — translates `nn.Module` to GWC drive schedules. Sibling project in the prometheus_research_group folder. Stage 1 paused, gated on cell-layer validation (this folder).
- **Cipher v12** — `/root/rhetroiluso/project_prometheus/cipher_v12/` and `research_data_raw/cipher_v12/` — provides the dim_context lens and the 619-shape fingerprint dictionary GWC indexes against.
- **Time Ledger Theory** — `/root/rhetroiluso/project_prometheus/time_ledger_theory/` — provides the f|t and f+A|t operator framework that GWC implements physically.
