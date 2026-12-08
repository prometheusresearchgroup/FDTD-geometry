"""A6 / Leissa 1969 NASA SP-160 Table 2.1 — clamped circular plate.

Drives the HCT clamped-plate FEM via
``scripts.chladni_ngon_fem.solve_chladni_ngon`` with
``element_order='HCT'`` at n_sides=24 in the circular limit, extracts
the lowest 5 distinct β⁴ eigenvalues (grouping degenerate pairs), and
compares to Leissa Table 2.1.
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
        raise PendingSubstrateError(
            f"scripts.chladni_ngon_fem not importable: {exc}"
        )
    solver = getattr(chladni_ngon_fem, "solve_chladni_ngon", None)
    if solver is None:
        raise PendingSubstrateError("solve_chladni_ngon missing from chladni_ngon_fem")
    # HCT is the A6 deliverable: either an explicit element-order registry
    # entry, or an ``assemble_hct_matrices`` symbol (per A6 research-note
    # §6.1). If neither is present, A6 hasn't landed in this module.
    has_hct_registry = "HCT" in (getattr(chladni_ngon_fem, "ELEMENT_ORDERS_SUPPORTED", ()) or ())
    has_hct_assembler = callable(getattr(chladni_ngon_fem, "assemble_hct_matrices", None))
    if not (has_hct_registry or has_hct_assembler):
        raise PendingSubstrateError(
            "chladni_ngon_fem.HCT not yet landed (no ELEMENT_ORDERS_SUPPORTED entry "
            "and no assemble_hct_matrices symbol)."
        )
    return chladni_ngon_fem


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def _group_degenerate(eigvals: List[float], tol: float = 1e-3) -> List[float]:
    """Collapse near-equal eigenvalues into one representative (the mean).

    Used so the harness can compare the lowest 5 DISTINCT modes against
    Leissa rather than the lowest 5 raw eigenvalues (which include each
    degenerate pair separately).
    """
    sorted_v = sorted(eigvals)
    distinct: List[float] = []
    for v in sorted_v:
        if distinct and abs(v - distinct[-1]) / abs(distinct[-1]) < tol:
            # Merge into running mean
            distinct[-1] = 0.5 * (distinct[-1] + v)
        else:
            distinct.append(v)
    return distinct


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

    # The solver returns biharmonic eigenvalues β⁴ (per A6 research note
    # §4.1 + chladni_ngon_fem.solve_chladni_ngon docs).
    eigvals: List[float] = list(map(float, sol.eigenvalues))
    distinct = _group_degenerate(eigvals)

    labels = [
        "beta4_mode_n0_s0",
        "beta4_mode_n1_s0",
        "beta4_mode_n2_s0",
        "beta4_mode_n0_s1",
        "beta4_mode_n3_s0",
    ]
    computed = []
    for i, label in enumerate(labels):
        if i < len(distinct):
            computed.append(ComputedValue(label, distinct[i], "dimensionless (β⁴)"))
        else:
            # Honest: the FEM didn't return enough modes
            computed.append(ComputedValue(label, float("nan"), "dimensionless (β⁴) — MISSING"))

    return RunResult(
        computed=computed,
        notes=[
            f"n_sides={geom['n_sides']}, n_radial={geom['n_radial']}, element_order={num['element_order']}",
            f"FEM returned {len(eigvals)} eigenvalues; grouped into {len(distinct)} distinct modes (degenerate-pair tol = 0.1%).",
        ],
    )
