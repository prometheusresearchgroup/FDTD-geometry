# C1 — Cymatics-substrate validation harness

**Status:** Phase 3 infrastructure, locked 2026-05-23.
**Scope:** Cross-cutting audit instrument for the four upgrades A2 / A4 / A5b / A6.
**Reads against:** `../architecture/instrument_upgrade_spec/eta_frame_schema.md`
plus the four spec + research notes in `architecture/instrument_upgrade_spec/`
and `architecture/instrument_upgrade_spec/phase2_research/`.

The harness is the **single source of truth** on upgrade pass/fail.
The upgrades themselves are implemented in parallel by sibling agents;
this harness validates each one against published anchor cases.

## What's inside

```
validation/
├── README.md               (this file)
├── MANIFEST_SCHEMA.md      (output JSON schema; extends eta_frame schema)
├── validation_harness.py   (top-level runner)
├── _reports/               (output JSONs land here; latest.json is a symlink)
├── A2/
│   └── encinosa_etemadi_2002_torus_eigenvalues/
│       ├── pre_registered.yaml
│       ├── expected_values.md
│       └── run.py
├── A4/
│   ├── perinet_2009_pattern_transition/...
│   ├── edwards_fauve_1994_12fold/...
│   └── westra_2003_monochromatic/...
├── A5b/
│   ├── miles_1991_contact_line/...
│   ├── henderson_miles_1994_total_damping/...
│   └── cocciaro_1991_viscous_contact/...
└── A6/
    ├── leissa_1969_clamped_circular/...
    ├── leissa_1973_clamped_square/...
    └── fcym1b_heptagon_angular_peak/...
```

Each anchor case has three files:

| File | Purpose |
|---|---|
| `pre_registered.yaml` | The locked-in config + expected published values + pass criterion + reference paper/table/DOI. The harness reads this directly. |
| `expected_values.md` | Human-readable notes: which paper, which table, the exact transcribed numbers, what was paywalled (with the `pending_transcription` flag honestly carried), and any honesty caveats. |
| `run.py` | The substrate-invocation entry point. The harness calls `run.run(config)` and gets back a `RunResult`. Stubs to `PENDING_SUBSTRATE` until the substrate module lands. |

## How to run

From the `geometric_wave_compute` root:

```bash
# Dry-run (default): inventory all cases, mark PENDING / READY / etc.
python3 -m validation.validation_harness

# Live-run: actually execute substrate code for every READY case.
python3 -m validation.validation_harness --live

# Single case:
python3 -m validation.validation_harness --case A6/leissa_1969_clamped_circular

# Live single case:
python3 -m validation.validation_harness --case A2/encinosa_etemadi_2002_torus_eigenvalues --live
```

Output: `validation/_reports/<ISO-8601-timestamp>_report.json` and a
stable `validation/_reports/latest.json` symlink.

## Status values per case

- **`PENDING_SUBSTRATE`** — sibling agent's upgrade code not yet
  importable. Harness records the case, prints the status, moves on.
- **`PENDING_TRANSCRIPTION`** — substrate is there, but the published
  reference value is still locked behind a paywall and the harness has
  no number to compare against.
- **`READY_TO_RUN`** — dry-run mode skipped a runnable case; pass `--live`
  to execute.
- **`PASS`** / **`FAIL`** — substrate executed; computed value within /
  outside the per-case `tolerance_pct`.
- **`HARNESS_ERROR`** — bug in the harness or the substrate raised an
  unexpected exception.

See `MANIFEST_SCHEMA.md` for the full per-case record structure.

## How to add a new anchor case

1. Create the case folder: `validation/<upgrade>/<short_key>/`.
2. Write `expected_values.md` — paper title, full citation, DOI, the
   table/figure/equation, the verbatim transcribed numbers. If the
   reference is paywalled and you don't have access, write
   `pending_transcription: true` at the top and leave numbers blank
   (`null` in the YAML). **Do not invent values.**
3. Write `pre_registered.yaml` (see existing cases as template). Carries:
   - `upgrade:` which spec this validates (A2/A4/A5b/A6)
   - `substrate:` the eta_frame schema substrate enum
   - `config:` material/geometry/drive/numerical block
   - `expected:` list of {label, value, tolerance_pct, units}
   - `reference:` {citation, doi_or_url, table_or_figure,
     transcription_status}
   - `null_check:` (optional) {required: bool, regime_under_null: ...}
4. Write `run.py` — a 30–60 line invoker that imports the substrate and
   returns a `RunResult` with `computed_values` matching the
   `expected.label`s. Use `PendingSubstrateError` to signal that the
   upgrade isn't there yet (the harness catches and tags
   `PENDING_SUBSTRATE`).
5. Re-run the harness to confirm the case is picked up.

## Quality standards (from the README in `instrument_upgrade_spec/`)

- Every formula cited (paper + equation #) at the call site in code.
- Every parameter included in the run manifest.
- Construction-equality null check carried automatically per case where
  applicable.
- Canonical η-frame schema for every output.
- Code-version hash + parameter dump + citation list in every run's
  manifest.

## Honest pending-status discipline

- A case with `pending_transcription: true` is NEVER auto-passed.
- A case whose substrate isn't implemented is NEVER faked.
- The harness's `aggregate` block must sum exactly to `total_cases`.
- The harness reports its own `harness_git_commit = unknown` if the
  repo is not initialised — it never invents a hash.

## Cross-references

- η-frame schema: `../architecture/instrument_upgrade_spec/eta_frame_schema.md`
- Phase-1 upgrade specs:
  - `../architecture/instrument_upgrade_spec/A2_curved_torus_eigenmodes.md`
  - `../architecture/instrument_upgrade_spec/A4_basilisk_full_nonlinear_NS.md`
  - `../architecture/instrument_upgrade_spec/A5b_meniscus_contact_line.md`
  - `../architecture/instrument_upgrade_spec/A6_true_clamped_plate.md`
- Phase-2 research notes (anchor citations + transcribed values):
  - `../architecture/instrument_upgrade_spec/phase2_research/A2_research_curved_torus.md`
  - `../architecture/instrument_upgrade_spec/phase2_research/A4_research_basilisk.md`
  - `../architecture/instrument_upgrade_spec/phase2_research/A5b_research_meniscus_contact_line.md`
  - `../architecture/instrument_upgrade_spec/phase2_research/A6_research_hct_clamped_plate.md`
