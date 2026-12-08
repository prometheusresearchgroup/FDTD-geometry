# C1 validation-harness output schema

**Status:** SPEC v1, locked 2026-05-23 with the validation-harness directory.
**Extends:** `architecture/instrument_upgrade_spec/eta_frame_schema.md`
**Producer:** `validation/validation_harness.py`
**Consumer:** the audit pipeline + the project brain.

The C1 harness's output JSON report is the **single source of truth** on
upgrade pass/fail. This file documents the schema.

---

## Top-level structure

The harness emits **one JSON file per dry-run** (and one per real run):
`validation/_reports/<ISO-8601-timestamp>_report.json` plus a stable
`validation/_reports/latest.json` symlink.

```jsonc
{
  "schema_version": "1.0",       // matches the eta_frame schema_version
  "report_kind": "dry_run" | "live_run",
  "run_iso": "2026-05-23T01:50:00Z",
  "harness_version": "1.0.0",
  "harness_git_commit": "<sha or unknown>",
  "platform": "linux-x86_64 / hostname",
  "python_version": "3.10.x",
  "upgrade_status_summary": {
    "A2_curved_torus_eigenmodes":   "PENDING" | "READY" | "PASS" | "FAIL",
    "A4_basilisk_full_nonlinear":   "PENDING" | "READY" | "PASS" | "FAIL",
    "A5b_meniscus_contact_line":    "PENDING" | "READY" | "PASS" | "FAIL",
    "A6_true_clamped_plate":        "PENDING" | "READY" | "PASS" | "FAIL"
  },
  "cases": [ <case_result>, ... ],
  "aggregate": {
    "total_cases":       int,
    "pending_substrate": int,    // upgrade not yet implemented
    "pending_transcription": int,// upgrade implemented but expected_value
                                 // still paywalled-pending
    "ready_to_run":      int,    // would run, but actual run requested only
                                 // via live_run mode
    "pass":              int,
    "fail":              int,
    "error":             int     // harness-itself errors (bug / io / etc.)
  }
}
```

## Per-case record (`<case_result>`)

```jsonc
{
  "case_id": "A6/leissa_1969_clamped_circular",
  "upgrade": "A6_true_clamped_plate",     // which spec upgrade this validates
  "reference": {
    "citation": "Leissa, A.W. (1969) NASA SP-160, Table 2.1",
    "doi_or_url": "https://ntrs.nasa.gov/citations/19700009156",
    "figure_or_table": "Table 2.1 (clamped) / and Table 4.22 for square",
    "transcription_status": "complete" | "pending"
  },
  "pre_registered_path": "validation/A6/leissa_1969_clamped_circular/pre_registered.yaml",
  "config": { <full pre_registered.yaml dump> },
  "substrate_status": "implemented" | "pending",
  "transcription_status": "complete" | "pending",
  "status": "PENDING_SUBSTRATE" |   // upgrade not yet implemented
            "PENDING_TRANSCRIPTION" | // values still paywalled
            "READY_TO_RUN" |        // dry-run only: would execute live
            "PASS" |
            "FAIL" |
            "HARNESS_ERROR",
  "expected_values": [ {
      "label": "beta_n=1_m=0",
      "value": 1.122286,
      "tolerance_pct": 2.0,
      "units": "dimensionless beta = k^2 r^2"
  }, ... ],
  "computed_values": [ {       // populated only for live PASS / FAIL
      "label": "beta_n=1_m=0",
      "value": 1.1232,
      "rel_err_pct": 0.085
  }, ... ],
  "construction_equality_null": {  // optional per-case
      "applicable": true,
      "applied": false,            // live: did the harness actually run it?
      "verdict": "n/a" | "PASS" | "FAIL",
      "details": "string"
  },
  "elapsed_s": null | float,
  "notes": [
    "honest caveat 1",
    "honest caveat 2"
  ]
}
```

## Status semantics

- **`PENDING_SUBSTRATE`** — the upgrade code (e.g. `torus_eigenmodes.py`,
  the `element_order='HCT'` path, `meniscus.py`) is not yet importable.
  The case is registered, the expected value is filled in, but the
  harness cannot drive a substrate. This is the expected status for most
  cases in the initial dry-run (sibling agents are implementing the
  substrates in parallel).
- **`PENDING_TRANSCRIPTION`** — the substrate exists but the expected
  published reference value is still paywalled / not transcribed. The
  case still does not produce a pass/fail; mark which paper + table is
  outstanding.
- **`READY_TO_RUN`** — substrate exists, expected value filled in, but
  the harness was invoked in `--dry-run` mode and did not execute the
  substrate.
- **`PASS`** / **`FAIL`** — substrate ran; computed value compared to
  expected within / outside the per-case `tolerance_pct`.
- **`HARNESS_ERROR`** — the harness itself crashed (import error, IO,
  uncaught exception). Distinct from a substrate-level failure.

## Construction-equality null check (carried automatically per case
where applicable)

Each case can declare in `pre_registered.yaml` whether a
construction-equality null is required (e.g. for A5b: running with
`meniscus_params=None, theta_c=90°` must recover the A1 baseline
bit-for-bit). The harness runs the null if `null_check.required: true`
and the substrate is implemented, and records the verdict in the
per-case record.

## Convention: what `run(config)` receives

The harness flattens the YAML before invoking each case's
`run(config)` (and `probe(config)`). The runner sees:

```python
config = {
    # The contents of the YAML's 'config:' block, verbatim:
    "material": {...},
    "geometry": {...},
    "drive": {...},
    "numerical": {...},
    # Plus the top-level auxiliary keys, hoisted up so the runner
    # doesn't need to know they were at top-level:
    "reference": {...},
    "null_check": {...},
    "expected": [...],
}
```

So a case's `run.py` writes `config["geometry"]`, `config["material"]`,
etc. directly — never `config["config"]["geometry"]`.

## How the report is produced

```bash
cd /root/rhetroiluso/prometheus_research_group/geometric_wave_compute
python3 -m validation.validation_harness --dry-run  # default
python3 -m validation.validation_harness --live      # real substrate runs
python3 -m validation.validation_harness --case A6/leissa_1969_clamped_circular
```

See `validation/README.md` for the full operational guide.

## Honesty discipline

- The harness MUST set `transcription_status` to `pending` for any case
  whose `pre_registered.yaml` carries `pending_transcription: true`. No
  silent value-faking.
- The harness MUST set `substrate_status` to `pending` if the substrate
  module import fails or raises `NotImplementedError`. No silent skips.
- The aggregate counts MUST sum to `total_cases` exactly.
- The report's `harness_git_commit` is `unknown` if not in a git repo;
  do not invent a value.
