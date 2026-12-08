# η-frame schema — canonical cymatic-data format

**Status:** SPEC LOCKED 2026-05-23. Phase 1 of the upgrade pass.
**Scope:** A single canonical data format every cymatic substrate emits.
This is the **contract** between the substrates and any downstream
consumer — the cipher v13 reading-grid (specified separately), the
web viewer, the validation harness, the audit trail.

**Design principle:** lossless and observable-agnostic — the schema records
the full surface dynamics + complete metadata, so any future reading-grid
design can consume it without rework.

## Why a canonical schema

- **Pristine data audit:** every run is reproducible from its manifest;
  every observable derives from the same underlying record.
- **Substrate-interchangeability:** the cipher v13 reading-grid (and any
  future analysis tool) reads one format, runs against output from any
  substrate (modal Substrates 1/A/B/C, BASILISK from A4, future).
- **Web-deployment:** the public website streams these files; the local
  experiment tier runs them; same format both tiers.

## File format

**Primary:** `NetCDF-4` (HDF5-based; ubiquitous, self-describing, lossless,
streamable). Each run produces one `.nc` file.

**Sidecar:** `manifest.json` — code/git hash, citation list, full
parameter dump, simplifications declared. Co-located with the `.nc`.

Versioned schema; current version is `v1`. The schema's `schema_version`
attribute is mandatory.

## Schema structure (v1)

### Global attributes
- `schema_version` — "1.0" (semver, increments on breaking changes)
- `substrate` — one of `chladni_ngon_p1` / `chladni_ngon_p2` / `chladni_ngon_hct` / `faraday_torus_flat` / `faraday_torus_curved` / `faraday_disk` / `liquid_disk` / `basilisk_full_ns` (extensible)
- `created_iso` — ISO-8601 UTC timestamp
- `code_version` — git commit hash (parent rhetroiluso repo)
- `solver_module` — module path + version
- `simplifications_declared` — string list of honest caveats (carries
  forward to the manifest)

### Dimensions
- `time` — number of frames (unlimited in NetCDF)
- `r_grid` / `theta_grid` — spatial grid for disk geometry (η on a
  polar grid)
- `u_grid` / `v_grid` — spatial grid for torus geometry
- `mode_idx` — modal-decomposition index (the (m, n) modal amplitudes)

### Variables
- `t[time]` — time samples (s) for each frame
- `eta_field[time, r_grid, theta_grid]` (disk) OR
  `eta_field[time, u_grid, v_grid]` (torus) — the surface displacement
  η(spatial, t). Float32 or float64; document.
- `modal_amplitudes[time, mode_idx]` — complex modal amplitudes (cipher
  v13 reading-grid's primary observable for the angular/spectral channels)
- `mode_labels[mode_idx]` — (m_u, m_v) or (m, n) per modal index
- `eigenvalues[mode_idx]` — k²_{m,n} per mode (for traceability)
- `drive_signal[time]` — the drive amplitude g(t) (parametric Faraday
  vertical-vibration acceleration, or whatever the substrate's drive
  field was)

### Material + geometry metadata (variables or attributes)
- `material_rho` (kg/m³), `material_sigma` (N/m), `material_mu` (Pa·s)
- `geom_R` (m), `geom_h` (m), `geom_r` (m, if torus)
- `material_preset_name` (e.g. "water", "galinstan")
- `wall_material` + `theta_c_deg` (for A5b)
- `regime` ("pinned" / "free" — for A5b contact-line)

### Drive metadata (attributes)
- `drive_type` (`single_freq` / `broadband` / `two_freq` / `mhd_oam`)
- `drive_f_hz` (or `drive_f1_hz` / `drive_f2_hz` / etc.)
- `drive_amp` (and amp1, amp2, ratio for two-freq)
- `drive_decoh` (if applicable)

### Numerical-method tags (attributes)
- `damping_model` (`bulk_only` / `full_stokes` / `full_stokes_meniscus`)
- `nonlinear_model` (`cubic_per_mode` / `skeldon_porter_full` / `linear`)
- `geometry_model` (`flat` / `curved`, for torus)
- `element_order` (`P1` / `P2` / `HCT`, for Chladni)
- `m_max`, `n_max` — modal truncation
- `n_radial` — FEM mesh resolution (Chladni)
- `time_integrator` — e.g. `verlet_with_damping_v2`

### Validation tags (attributes, optional)
- `validation_case` — if this run is reproducing a published anchor,
  e.g. `"henderson_miles_1994_table_1"` / `"perinet_2009_fig_4"` /
  `"leissa_1969_table_2.3"`
- `expected_value` — the published number being matched
- `verdict` — pass/fail per the spec's criterion

## Manifest sidecar (per-run `manifest.json`)

```json
{
  "run_id": "uuid-or-timestamp",
  "schema_version": "1.0",
  "substrate": "...",
  "git_commit": "1427732d",
  "config": {
    "material": {"rho": 1000, "sigma": 0.073, "mu": 1e-3, "preset": "water"},
    "geometry": {"R": 0.05, "h": 0.01},
    "drive": {...},
    "numerical": {"damping_model": "...", "nonlinear_model": "...", ...}
  },
  "simplifications_declared": [
    "Stokes BL uses small-δ_s asymptote (~20% accuracy when δ_s/h ≪ 1)",
    "Resonance window ε = 5 rad/s; widening to ε = 30 shifts results 18-27%",
    ...
  ],
  "citations": [
    {"id": "henderson_miles_1994", "doi": "...", "used_for": "Stokes-BL damping (eq. 3.2)"},
    ...
  ],
  "validation_case": null,
  "elapsed_s": 42.3,
  "platform": "Hetzner BOX-1 / local"
}
```

The manifest is the **audit primitive** — anyone reading the data can
trace every formula to its source paper.

## Cross-cutting requirements all substrates must satisfy

1. **No silent approximations.** Every simplification appears in
   `simplifications_declared` AND in the corresponding code's docstring.
2. **Every formula cited** at the call site in code (paper + equation #).
3. **Reproducibility:** running with the same config + same code-commit
   yields bit-identical output.
4. **Lossless:** the `eta_field` and `modal_amplitudes` together are
   complete — anything the reading-grid (future v13 grid, or any other
   consumer) wants can be computed from them.
5. **Web-compatible:** NetCDF-4 reads natively in JavaScript via
   `netcdfjs` and in Python via `xarray` / `netCDF4` — same file serves
   both tiers.

## What is *deliberately* not in this schema (deferred)

- **Cipher v13 reading-grid outputs.** The grid is a *consumer* of this
  schema, not a *producer*. Its output format is its own spec, designed
  alongside the v13 engine itself (per the 2026-05-23 directive that
  the v13 reading-grid integration is a separate planning conversation).
- **3D bulk-field history.** Substrates A/B/C (modal) don't produce
  bulk fields; BASILISK can, but the schema records only the surface
  η + selected diagnostics, not full 3D velocity/pressure history
  (that would balloon storage; not needed for cymatic-pattern reading).
  If the user later wants 3D bulk available, that's a schema_version
  bump.

## Sub-tasks

| # | Task | Inputs | Outputs |
|---|---|---|---|
| η.1 | Implement `eta_frame_writer.py` — a Python helper that takes a substrate's run state + config + manifest data and emits a v1 schema-compliant `.nc` + sidecar `.json`. | run state, config | NetCDF + manifest writer |
| η.2 | Implement `eta_frame_reader.py` — the inverse; consumers (validation harness, future v13 reading-grid, web viewer) call this. | `.nc` file | structured Python object |
| η.3 | Adapt every existing substrate (Substrates 1, A, B, C) to write via η.1 at the end of each run. Replace any per-substrate ad-hoc output (the current `analyses/*/self_test_*.json` formats). | substrate code | upgraded run outputs |
| η.4 | BASILISK observable extractor (from A4.3) writes via η.1 — exact same format. | BASILISK output + η.1 | BASILISK runs interoperate |
| η.5 | Validation harness (C1) reads via η.2 to test pass/fail per published-case anchor. | validation cases | harness wired |
| η.6 | Web viewer (Phase 5) reads `.nc` directly via `netcdfjs` in-browser. | `.nc` files served | client-side viewer |

## Phase 2 research-agent deliverable

None — this is a design spec, not a research problem. Phase 3
implementation can begin directly.

## Phase 3 implementation-agent deliverable

- **New module:** `scripts/cymatic_discovery_simulator/eta_frame_io.py`
  (writer + reader).
- **Modified:** every substrate (Substrates 1, A, B, C + the BASILISK
  driver from A4) emits the canonical schema.
- **Migration note:** existing analyses outputs translate forward
  (write a one-shot converter); no historical data needs to be lost.
- **Self-test:** write a synthetic substrate run; read it back; verify
  round-trip identity. Validate against the schema JSON schema (an
  actual JSON Schema file in the spec directory once Phase 3 lands).

## Cross-references

- All four upgrades (A2, A4, A5b, A6) emit via this schema — that's
  what makes them interoperable.
- The cipher v13 reading-grid (separate plan) consumes via this schema.
- The validation harness (C1) consumes via this schema for all
  published-case comparisons.
- The website (Phase 5) serves these files; viewer reads them client-side.
