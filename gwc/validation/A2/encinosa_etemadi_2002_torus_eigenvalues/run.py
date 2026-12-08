"""A2 / Encinosa-Etemadi 2002 torus-eigenvalue anchor case.

Drives the A2 substrate (`scripts/cymatic_discovery_simulator/torus_eigenmodes.py`)
at alpha = r/R = 0.5, extracts the lowest β = k²r² for (m,n) pairs
{(0,1), (0,2), (0,3), (1,1), (5,1)}, and returns them tagged with the
label convention used in `pre_registered.yaml`.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict

# The harness puts the geometric_wave_compute root on sys.path; the
# substrate module lives at scripts/cymatic_discovery_simulator/.
from validation_harness import (
    PendingSubstrateError,
    ComputedValue,
    RunResult,
)


def _try_import_substrate():
    """Try to import the A2 substrate; raise PendingSubstrateError if absent.

    Requires both the module and the ``torus_eigenmodes`` callable on it
    (the function name from A2 research note §6 pseudocode).
    """
    try:
        from scripts.cymatic_discovery_simulator import torus_eigenmodes  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(
            "scripts.cymatic_discovery_simulator.torus_eigenmodes not importable: "
            f"{exc}"
        )
    if not callable(getattr(torus_eigenmodes, "torus_eigenmodes", None)):
        raise PendingSubstrateError(
            "torus_eigenmodes module imports but lacks .torus_eigenmodes(R,r,m_max,n_max,N_v)"
        )
    return torus_eigenmodes


def probe(config: Dict[str, Any]) -> str:
    """Dry-run probe — what status would this case report under --live?"""
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    """Live run: solve the curved-torus eigenproblem, return β values."""
    torus_eigenmodes = _try_import_substrate()
    geom = config["geometry"]
    num = config["numerical"]
    R = float(geom["R"])
    r = float(geom["r"])
    m_max = int(num["m_max"])
    n_max = int(num["n_max"])
    N_v = int(num["N_v"])

    # The substrate's API per the A2 research-note pseudocode (§6):
    #   k_sq, f_grid, v_grid = torus_eigenmodes.torus_eigenmodes(R, r, m_max, n_max, N_v)
    k_sq, _f_grid, _v_grid = torus_eigenmodes.torus_eigenmodes(
        R=R, r=r, m_max=m_max, n_max=n_max, N_v=N_v
    )
    # k_sq is shape (m_max+1, n_max); dimensional k^2 in 1/(length)^2.
    # Anchor wants beta = k^2 * r^2 (dimensionless per the paper).

    # The paper drops the (m=0, n=0) constant mode (k=0). The substrate's
    # output ordering for each m is lowest k^2 first; if it returns the
    # zero-mode at m=0 we drop it; otherwise we don't.
    # Per the substrate docstring, "(m=0, n=0) is k^2=0; substrate_a
    # excludes it; document". We probe by checking the smallest m=0
    # value: if it's ~0 we drop it; else we don't.
    import numpy as np
    m0 = k_sq[0]
    if abs(m0[0]) < 1e-10:
        m0_anchor = m0[1:]  # drop the zero
    else:
        m0_anchor = m0

    computed = [
        ComputedValue("beta_m0_n1", float(m0_anchor[0]) * r * r, "dimensionless"),
        ComputedValue("beta_m0_n2", float(m0_anchor[1]) * r * r, "dimensionless"),
        ComputedValue("beta_m0_n3", float(m0_anchor[2]) * r * r, "dimensionless"),
        ComputedValue("beta_m1_n1", float(k_sq[1, 0]) * r * r, "dimensionless"),
        ComputedValue("beta_m5_n1", float(k_sq[5, 0]) * r * r, "dimensionless"),
    ]

    return RunResult(
        computed=computed,
        notes=[
            f"alpha = r/R = {r/R:.6f}",
            f"N_v = {N_v}, m_max = {m_max}, n_max = {n_max}",
            "Anchor: Encinosa-Etemadi 2002 Tables 1-3 DE column.",
        ],
    )
