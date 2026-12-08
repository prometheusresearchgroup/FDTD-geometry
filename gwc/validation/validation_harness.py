"""C1 validation harness — top-level runner.

Reads each anchor case's ``pre_registered.yaml`` and ``run.py``, drives the
substrate (or stubs to PENDING_SUBSTRATE), compares computed values to
the published references, and emits a JSON report.

The report schema is documented in ``validation/MANIFEST_SCHEMA.md``. The
case-folder convention is documented in ``validation/README.md``.

USAGE:
    python3 -m validation.validation_harness            # dry-run, all cases
    python3 -m validation.validation_harness --live     # actually drive substrates
    python3 -m validation.validation_harness --case A2/encinosa_etemadi_2002_torus_eigenvalues
    python3 -m validation.validation_harness --case A2/... --live

Quality standards (cross-cut from instrument_upgrade_spec/README.md):
- Honest pending-status (no value-faking).
- Every case carries paper / table / DOI / pass-criterion in its YAML.
- Construction-equality null is carried per-case where declared.
- Output JSON is the audit single-source-of-truth.
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import os
import platform
import subprocess
import sys
import traceback
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml  # PyYAML 6.x — confirmed available


# ---------------------------------------------------------------------------
# Constants / metadata
# ---------------------------------------------------------------------------

HARNESS_VERSION = "1.0.0"
SCHEMA_VERSION = "1.0"
HARNESS_DIR = Path(__file__).resolve().parent                # .../validation/
GWC_ROOT = HARNESS_DIR.parent                                # geometric_wave_compute/
REPORTS_DIR = HARNESS_DIR / "_reports"

# Upgrade-folder roster (matches the spec set).
UPGRADE_DIRS = ("A2", "A4", "A5b", "A6")

# Mapping from case-folder upgrade tag to canonical upgrade-spec slug.
UPGRADE_SLUG = {
    "A2": "A2_curved_torus_eigenmodes",
    "A4": "A4_basilisk_full_nonlinear",
    "A5b": "A5b_meniscus_contact_line",
    "A6": "A6_true_clamped_plate",
}


# ---------------------------------------------------------------------------
# Exception types — case-runners raise these to signal status to the harness
# ---------------------------------------------------------------------------


class PendingSubstrateError(RuntimeError):
    """Raised by a case's ``run.py`` when the underlying upgrade module is
    not yet importable (e.g. ``torus_eigenmodes.py`` doesn't exist yet).

    The harness catches this and tags the case PENDING_SUBSTRATE.
    """


class PendingTranscriptionError(RuntimeError):
    """Raised by a case's ``run.py`` when the substrate is implemented but
    the expected published value has not been transcribed yet.

    Distinct from PendingSubstrateError so the report tracks which
    upgrades are blocked on paywalled-paper transcription vs. which are
    blocked on substrate implementation.
    """


# ---------------------------------------------------------------------------
# Data classes — what a case-runner returns
# ---------------------------------------------------------------------------


@dataclass
class ComputedValue:
    """One computed observable that matches a `pre_registered.yaml` expected entry."""
    label: str
    value: float
    units: Optional[str] = None


@dataclass
class RunResult:
    """What a case's ``run.py``'s ``run(config)`` returns.

    Each ``ComputedValue.label`` should match an ``expected.label`` in
    the case's ``pre_registered.yaml``.
    """
    computed: List[ComputedValue] = field(default_factory=list)
    elapsed_s: Optional[float] = None
    notes: List[str] = field(default_factory=list)
    # Optional: per-case construction-equality null result, if the case
    # opted in. Two fields: 'applied' (did we run the null?) and
    # 'verdict' (PASS/FAIL/n/a) and free-text 'details'.
    null_check: Optional[Dict[str, Any]] = None


# ---------------------------------------------------------------------------
# Harness internals
# ---------------------------------------------------------------------------


def _git_commit_or_unknown() -> str:
    """Try to read the parent rhetroiluso repo's commit. Honest fallback to
    'unknown' — never invents a hash.
    """
    try:
        out = subprocess.check_output(
            ["git", "-C", str(GWC_ROOT), "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            timeout=2.0,
        )
        return out.decode().strip()
    except Exception:
        # Walk up — the GWC tree may be inside a parent git repo even if
        # geometric_wave_compute itself isn't a repo root.
        try:
            out = subprocess.check_output(
                ["git", "-C", str(GWC_ROOT.parent.parent), "rev-parse", "--short", "HEAD"],
                stderr=subprocess.DEVNULL,
                timeout=2.0,
            )
            return out.decode().strip()
        except Exception:
            return "unknown"


def discover_cases() -> List[Path]:
    """Walk the validation/ tree, return every directory that contains a
    ``pre_registered.yaml`` file. Sorted for determinism.
    """
    cases: List[Path] = []
    for upgrade in UPGRADE_DIRS:
        upgrade_root = HARNESS_DIR / upgrade
        if not upgrade_root.exists():
            continue
        for case_dir in sorted(upgrade_root.iterdir()):
            if not case_dir.is_dir():
                continue
            if (case_dir / "pre_registered.yaml").exists():
                cases.append(case_dir)
    return cases


def load_case_config(case_dir: Path) -> Dict[str, Any]:
    """Read ``pre_registered.yaml`` from a case folder."""
    yaml_path = case_dir / "pre_registered.yaml"
    with yaml_path.open("r", encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)
    return cfg


def _import_case_runner(case_dir: Path):
    """Import ``run.py`` from the case folder by absolute path. Returns the
    module object (which must expose a ``run(config) -> RunResult``).
    """
    run_path = case_dir / "run.py"
    if not run_path.exists():
        raise FileNotFoundError(f"Case {case_dir} is missing run.py")
    # Use a deterministic module name to avoid clobbering sys.modules.
    rel = case_dir.relative_to(HARNESS_DIR)
    mod_name = "validation_case_" + str(rel).replace(os.sep, "_").replace("-", "_")
    spec = importlib.util.spec_from_file_location(mod_name, run_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not build import spec for {run_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    # Add the case folder + the GWC root to sys.path so the runner can
    # ``from validation.validation_harness import RunResult, ...`` and
    # also import the substrate modules from scripts/.
    for extra in (str(case_dir), str(HARNESS_DIR), str(GWC_ROOT)):
        if extra not in sys.path:
            sys.path.insert(0, extra)
    spec.loader.exec_module(module)
    return module


def _compare(computed: float, expected: float, tol_pct: float) -> Dict[str, Any]:
    """Compare a single value against expected within tolerance percentage."""
    if expected == 0.0:
        # Use absolute tolerance interpreted as a small number when
        # expected is exactly zero. Honest behaviour: flag.
        abs_err = abs(computed - expected)
        return {
            "rel_err_pct": None,
            "abs_err": abs_err,
            "within_tol": abs_err <= (tol_pct * 1e-3),  # tol_pct treated as permil for zero
            "note": "expected==0; used abs tolerance permil(tol_pct)",
        }
    rel = (computed - expected) / expected * 100.0
    return {
        "rel_err_pct": rel,
        "abs_err": computed - expected,
        "within_tol": abs(rel) <= tol_pct,
        "note": None,
    }


def evaluate_case(
    case_dir: Path,
    live: bool,
) -> Dict[str, Any]:
    """Run one case end-to-end and return a per-case record matching
    ``MANIFEST_SCHEMA.md``.
    """
    rel = case_dir.relative_to(HARNESS_DIR).as_posix()  # e.g. "A2/encinosa_..."
    upgrade_tag = rel.split("/", 1)[0]
    record: Dict[str, Any] = {
        "case_id": rel,
        "upgrade": UPGRADE_SLUG.get(upgrade_tag, upgrade_tag),
        "pre_registered_path": str((case_dir / "pre_registered.yaml").relative_to(GWC_ROOT)),
        "config": None,
        "reference": None,
        "substrate_status": "unknown",
        "transcription_status": "unknown",
        "status": "HARNESS_ERROR",
        "expected_values": [],
        "computed_values": [],
        "construction_equality_null": {
            "applicable": False,
            "applied": False,
            "verdict": "n/a",
            "details": "",
        },
        "elapsed_s": None,
        "notes": [],
    }

    # ---- Load YAML config ------------------------------------------------
    try:
        cfg = load_case_config(case_dir)
    except Exception as exc:
        record["status"] = "HARNESS_ERROR"
        record["notes"].append(f"Failed to load pre_registered.yaml: {exc!r}")
        return record
    record["config"] = cfg
    record["reference"] = cfg.get("reference")
    record["expected_values"] = cfg.get("expected", [])
    null_cfg = cfg.get("null_check") or {}
    if null_cfg.get("required"):
        record["construction_equality_null"]["applicable"] = True

    transcription_complete = (
        (cfg.get("reference") or {}).get("transcription_status") == "complete"
    )
    record["transcription_status"] = (
        "complete" if transcription_complete else "pending"
    )

    # ---- Import the case runner ------------------------------------------
    try:
        module = _import_case_runner(case_dir)
    except Exception as exc:
        record["status"] = "HARNESS_ERROR"
        record["notes"].append(f"Failed to import run.py: {exc!r}")
        record["notes"].append(traceback.format_exc())
        return record

    # ---- Dry-run handling ------------------------------------------------
    if not live:
        # Ask the runner what its status would be without actually
        # invoking the substrate (cheap probe).
        probe = getattr(module, "probe", None)
        if callable(probe):
            try:
                # Same convention as run(): pass the nested 'config' +
                # auxiliary keys, not the raw YAML dict.
                probe_cfg = dict(cfg.get("config") or {})
                for aux in ("reference", "null_check", "expected"):
                    probe_cfg[aux] = cfg.get(aux)
                status = probe(probe_cfg)  # expected: "READY" / "PENDING_SUBSTRATE" / ...
            except Exception as exc:
                status = "HARNESS_ERROR"
                record["notes"].append(f"probe() raised: {exc!r}")
        else:
            # Fall back: assume READY if transcription is complete, else
            # PENDING_TRANSCRIPTION.
            status = "READY_TO_RUN" if transcription_complete else "PENDING_TRANSCRIPTION"
        record["substrate_status"] = (
            "pending" if status == "PENDING_SUBSTRATE" else "unknown"
        )
        record["status"] = status if status != "READY" else "READY_TO_RUN"
        return record

    # ---- Live run --------------------------------------------------------
    run_fn = getattr(module, "run", None)
    if not callable(run_fn):
        record["status"] = "HARNESS_ERROR"
        record["notes"].append("Case run.py has no callable run(config).")
        return record
    # Per the convention documented in MANIFEST_SCHEMA.md, we pass the
    # nested 'config' block of the YAML (plus the top-level 'reference'
    # and 'null_check' as auxiliary fields) so the case runner doesn't
    # have to keep typing cfg["config"]["geometry"] everywhere. The
    # top-level keys 'reference' / 'null_check' / 'expected' are merged
    # in under their own names.
    invoked_cfg: Dict[str, Any] = dict(cfg.get("config") or {})
    for aux in ("reference", "null_check", "expected"):
        invoked_cfg[aux] = cfg.get(aux)
    try:
        t0 = dt.datetime.now()
        result: RunResult = run_fn(invoked_cfg)
        t1 = dt.datetime.now()
        record["elapsed_s"] = (t1 - t0).total_seconds()
    except PendingSubstrateError as exc:
        record["substrate_status"] = "pending"
        record["status"] = "PENDING_SUBSTRATE"
        record["notes"].append(f"PendingSubstrateError: {exc}")
        return record
    except PendingTranscriptionError as exc:
        record["status"] = "PENDING_TRANSCRIPTION"
        record["notes"].append(f"PendingTranscriptionError: {exc}")
        return record
    except Exception as exc:
        record["status"] = "HARNESS_ERROR"
        record["notes"].append(f"run() raised: {exc!r}")
        record["notes"].append(traceback.format_exc())
        return record

    record["substrate_status"] = "implemented"

    # ---- Compare computed vs. expected ----------------------------------
    if not transcription_complete:
        # We have computed values but nothing to compare against. Still
        # honest: record the computed values but tag PENDING_TRANSCRIPTION.
        record["status"] = "PENDING_TRANSCRIPTION"
        record["computed_values"] = [asdict(c) for c in result.computed]
        record["notes"].extend(result.notes)
        return record

    expected = {e["label"]: e for e in (cfg.get("expected") or [])}
    computed_list: List[Dict[str, Any]] = []
    all_pass = True
    any_compared = False
    for c in result.computed:
        cdict = {
            "label": c.label,
            "value": c.value,
            "units": c.units,
            "rel_err_pct": None,
            "within_tol": None,
        }
        if c.label in expected:
            tol = float(expected[c.label].get("tolerance_pct", 0.0))
            cmp = _compare(c.value, float(expected[c.label]["value"]), tol)
            cdict["rel_err_pct"] = cmp["rel_err_pct"]
            cdict["within_tol"] = cmp["within_tol"]
            cdict["abs_err"] = cmp["abs_err"]
            any_compared = True
            if not cmp["within_tol"]:
                all_pass = False
        computed_list.append(cdict)
    record["computed_values"] = computed_list

    if not any_compared:
        record["status"] = "HARNESS_ERROR"
        record["notes"].append(
            "run() returned computed values but none matched any expected label"
        )
        return record

    record["status"] = "PASS" if all_pass else "FAIL"
    record["notes"].extend(result.notes)

    # ---- Construction-equality null --------------------------------------
    if record["construction_equality_null"]["applicable"] and result.null_check:
        record["construction_equality_null"]["applied"] = bool(result.null_check.get("applied"))
        record["construction_equality_null"]["verdict"] = result.null_check.get("verdict", "n/a")
        record["construction_equality_null"]["details"] = result.null_check.get("details", "")

    return record


def aggregate(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Compute the report's aggregate-counts block."""
    counters = {
        "total_cases": len(records),
        "pending_substrate": 0,
        "pending_transcription": 0,
        "ready_to_run": 0,
        "pass": 0,
        "fail": 0,
        "error": 0,
    }
    for r in records:
        s = r["status"]
        if s == "PENDING_SUBSTRATE":
            counters["pending_substrate"] += 1
        elif s == "PENDING_TRANSCRIPTION":
            counters["pending_transcription"] += 1
        elif s == "READY_TO_RUN":
            counters["ready_to_run"] += 1
        elif s == "PASS":
            counters["pass"] += 1
        elif s == "FAIL":
            counters["fail"] += 1
        else:
            counters["error"] += 1
    # Sanity: must add up to total
    s = sum(v for k, v in counters.items() if k != "total_cases")
    if s != counters["total_cases"]:
        # This is a harness bug — surface it loudly rather than silently.
        counters["aggregate_consistency_error"] = (
            f"Counter sum {s} != total_cases {counters['total_cases']}"
        )
    return counters


def upgrade_status_summary(records: List[Dict[str, Any]]) -> Dict[str, str]:
    """Aggregate per-upgrade status: PENDING if any case is pending; PASS
    if all completed cases pass; FAIL if any FAIL; READY if all READY.
    """
    by_upgrade: Dict[str, List[str]] = {v: [] for v in UPGRADE_SLUG.values()}
    for r in records:
        slug = r["upgrade"]
        by_upgrade.setdefault(slug, []).append(r["status"])
    out: Dict[str, str] = {}
    for slug, statuses in by_upgrade.items():
        if not statuses:
            out[slug] = "NO_CASES"
            continue
        if "FAIL" in statuses or "HARNESS_ERROR" in statuses:
            out[slug] = "FAIL"
        elif all(s == "PASS" for s in statuses):
            out[slug] = "PASS"
        elif any(s == "PENDING_SUBSTRATE" for s in statuses):
            out[slug] = "PENDING"
        elif any(s == "PENDING_TRANSCRIPTION" for s in statuses):
            out[slug] = "PENDING_TRANSCRIPTION"
        elif all(s == "READY_TO_RUN" for s in statuses):
            out[slug] = "READY"
        else:
            out[slug] = "MIXED"
    return out


def write_report(report: Dict[str, Any]) -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    iso = report["run_iso"].replace(":", "-")
    out = REPORTS_DIR / f"{iso}_report.json"
    with out.open("w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2, sort_keys=False, default=str)
    # Update the stable latest.json symlink.
    latest = REPORTS_DIR / "latest.json"
    try:
        if latest.exists() or latest.is_symlink():
            latest.unlink()
        latest.symlink_to(out.name)
    except OSError:
        # On filesystems that don't support symlinks, fall back to copy.
        with latest.open("w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, sort_keys=False, default=str)
    return out


def parse_args(argv: Optional[List[str]] = None):
    p = argparse.ArgumentParser(
        prog="validation_harness",
        description="C1 cymatics-substrate validation harness — see validation/README.md",
    )
    p.add_argument("--live", action="store_true",
                   help="Actually execute substrate code (default is dry-run inventory).")
    p.add_argument("--case", default=None,
                   help="Run only one case (e.g. 'A2/encinosa_etemadi_2002_torus_eigenvalues').")
    p.add_argument("--no-report", action="store_true",
                   help="Skip writing the JSON report (still prints to stdout).")
    return p.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)

    cases = discover_cases()
    if args.case is not None:
        wanted = (HARNESS_DIR / args.case).resolve()
        cases = [c for c in cases if c.resolve() == wanted]
        if not cases:
            print(f"ERROR: No case matching '{args.case}'.", file=sys.stderr)
            return 2

    records: List[Dict[str, Any]] = []
    for case_dir in cases:
        rec = evaluate_case(case_dir, live=args.live)
        records.append(rec)
        print(f"  [{rec['status']:>22}]  {rec['case_id']}")

    report = {
        "schema_version": SCHEMA_VERSION,
        "report_kind": "live_run" if args.live else "dry_run",
        "run_iso": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "harness_version": HARNESS_VERSION,
        "harness_git_commit": _git_commit_or_unknown(),
        "platform": f"{platform.system().lower()}-{platform.machine()} / {platform.node()}",
        "python_version": sys.version.split()[0],
        "upgrade_status_summary": upgrade_status_summary(records),
        "cases": records,
        "aggregate": aggregate(records),
    }

    print()
    print("Aggregate:")
    for k, v in report["aggregate"].items():
        print(f"  {k}: {v}")
    print("Upgrade-status summary:")
    for k, v in report["upgrade_status_summary"].items():
        print(f"  {k}: {v}")

    if not args.no_report:
        out = write_report(report)
        print(f"\nReport written to {out}")
        print(f"Latest symlink:    {REPORTS_DIR / 'latest.json'}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
