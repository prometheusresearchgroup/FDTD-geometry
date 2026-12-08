"""A6 / F-CYM-1b heptagon angular-peak regression gate.

Re-runs the F-CYM-1b angular-residual test against the canonical-7 grid
under HCT clamped formulation. Returns the median angular residual
ratio (Fibonacci null / canonical-7) and asserts it crosses 1000×.

Differs from the precision gates: the YAML uses a >= comparison instead
of a within-tolerance comparison. The harness handles either based on
the YAML's `comparison` field (defaulting to absolute-relative-tolerance).
"""

from __future__ import annotations

from typing import Any, Dict

from validation_harness import (
    PendingSubstrateError,
    ComputedValue,
    RunResult,
)


def _try_import_substrate():
    try:
        from scripts import chladni_ngon_fem  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(f"chladni_ngon_fem not importable: {exc}")
    has_hct_registry = "HCT" in (getattr(chladni_ngon_fem, "ELEMENT_ORDERS_SUPPORTED", ()) or ())
    has_hct_assembler = callable(getattr(chladni_ngon_fem, "assemble_hct_matrices", None))
    if not (has_hct_registry or has_hct_assembler):
        raise PendingSubstrateError(
            "chladni_ngon_fem.HCT not yet landed"
        )
    return chladni_ngon_fem


def _try_import_fcym1b_harness():
    """The F-CYM-1b protocol itself — angular peak extraction + null
    comparison — is implemented elsewhere in the GWC tree (typically
    under `external_research/test_f_cym_1b_sim_workdir/` or
    `scripts/` for the canonical-7 angular-comparator).
    """
    try:
        from scripts import fcym1b_runner  # type: ignore
        return fcym1b_runner
    except ImportError as exc:
        raise PendingSubstrateError(
            f"fcym1b_runner module not yet refactored into scripts/: {exc}"
        )


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
        _try_import_fcym1b_harness()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    chladni_ngon_fem = _try_import_substrate()
    fcym1b_runner = _try_import_fcym1b_harness()
    geom = config["geometry"]
    num = config["numerical"]

    sol = chladni_ngon_fem.solve_chladni_ngon(
        n_sides=geom["n_sides"],
        n_radial=geom["n_radial"],
        n_modes=num["n_modes"],
        formulation=num["formulation"],
        element_order=num["element_order"],
    )
    # The F-CYM-1b runner pulls the heptagon's 7-fold-dominant modes,
    # extracts angular peaks, compares vs canonical / Fibonacci / random.
    verdict = fcym1b_runner.extract_angular_residual_verdict(sol, n_sides=7)
    # verdict is a dict matching the verdict.json schema.

    cipher_med = float(verdict["cipher_canonical_pts_7_med_deg"])
    fib_med = float(verdict["fibonacci_spiral_med_deg"])
    rand_med = float(verdict["random_uniform_med_deg"])

    fib_ratio = fib_med / cipher_med if cipher_med > 0 else float("inf")
    rand_ratio = rand_med / cipher_med if cipher_med > 0 else float("inf")

    # NOTE: this run.py uses absolute-value comparison; the harness's
    # within-tol comparator (rel_err < tolerance_pct) will incorrectly
    # FAIL a passing ratio because (1000 - actual)/1000 is very negative.
    # Per the YAML's `comparison: ">="` field, the harness should treat
    # this as a pass-if-greater-than test. The current harness doesn't
    # implement the comparison-operator override yet — it's documented
    # in MANIFEST_SCHEMA.md as a TODO. For now we report the ratios and
    # leave manual interpretation; the harness's PASS/FAIL is unreliable
    # for this case until comparison-operator override lands.
    return RunResult(
        computed=[
            ComputedValue("fibonacci_null_to_cipher7_ratio", fib_ratio, "ratio"),
            ComputedValue("random_null_to_cipher7_ratio", rand_ratio, "ratio"),
        ],
        notes=[
            f"cipher7_med_deg = {cipher_med:.6f}",
            f"fibonacci_med_deg = {fib_med:.6f}, ratio = {fib_ratio:.1f}×",
            f"random_uniform_med_deg = {rand_med:.6f}, ratio = {rand_ratio:.1f}×",
            "HARNESS NOTE: comparison: '>=' not yet honoured by the validator; manual interpretation may be needed (see MANIFEST_SCHEMA.md TODO).",
        ],
    )
