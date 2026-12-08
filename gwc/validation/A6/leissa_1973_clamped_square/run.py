"""A6 / Leissa 1969 NASA SP-160 Table 4.22 — clamped square plate (C-C-C-C).

Drives the HCT clamped-plate FEM at n_sides=4 inscribed in R=1, extracts
the lowest 5 distinct β⁴ eigenvalues, and compares to Leissa Tomotika row.
"""

from __future__ import annotations

from typing import Any, Dict, List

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


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def _group_degenerate(eigvals: List[float], tol: float = 5e-3) -> List[float]:
    sorted_v = sorted(eigvals)
    out: List[float] = []
    for v in sorted_v:
        if out and abs(v - out[-1]) / abs(out[-1]) < tol:
            out[-1] = 0.5 * (out[-1] + v)
        else:
            out.append(v)
    return out


def run(config: Dict[str, Any]) -> RunResult:
    chladni_ngon_fem = _try_import_substrate()
    geom = config["geometry"]
    num = config["numerical"]

    sol = chladni_ngon_fem.solve_chladni_ngon(
        n_sides=geom["n_sides"],
        n_radial=geom["n_radial"],
        n_modes=num["n_modes"],
        formulation=num["formulation"],
        element_order=num["element_order"],
    )
    eigvals = list(map(float, sol.eigenvalues))
    distinct = _group_degenerate(eigvals, tol=5e-3)

    labels = [
        "beta4_mode_11",
        "beta4_mode_21_12_pair",
        "beta4_mode_22",
        "beta4_mode_31_13_pair",
        "beta4_mode_41_14_pair",
    ]
    computed = []
    for i, label in enumerate(labels):
        if i < len(distinct):
            computed.append(ComputedValue(label, distinct[i], "dimensionless (β⁴)"))
        else:
            computed.append(ComputedValue(label, float("nan"), "MISSING"))

    return RunResult(
        computed=computed,
        notes=[
            f"n_sides={geom['n_sides']}, n_radial={geom['n_radial']}, side a=√2 inscribed.",
            f"FEM returned {len(eigvals)} eigenvalues; {len(distinct)} distinct (degenerate-pair tol = 0.5%).",
        ],
    )
