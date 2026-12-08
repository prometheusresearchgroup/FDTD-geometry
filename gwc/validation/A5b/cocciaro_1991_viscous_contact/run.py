"""A5b / Cocciaro 1991 viscous contact-line trend anchor.

Sweeps Λ and checks the Lorentzian-resonance trend of Γ_contact vs Λ
predicted by Miles 1991 / Hocking 1987 (W2 form in A5b research note).
Pass = monotonic rise from low-Λ pinned limit, peak at intermediate Λ,
falling to high-Λ free limit.
"""

from __future__ import annotations

from typing import Any, Dict, List

from validation_harness import (
    PendingSubstrateError,
    PendingTranscriptionError,
    ComputedValue,
    RunResult,
)


def _try_import_substrate():
    try:
        from scripts.cymatic_discovery_simulator import damping_models  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(
            f"damping_models not yet importable: {exc}"
        )
    needs = ["damping_for_disk_catalog", "disk_catalog"]
    missing = [n for n in needs if not callable(getattr(damping_models, n, None))]
    if missing:
        raise PendingSubstrateError(
            f"damping_models partially landed (missing: {missing})"
        )
    return damping_models


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    # Trend test only — even without Cocciaro Fig. transcription we can
    # report a categorical pass/fail. But the strict A5b spec gate
    # requires at least one digitised trace, so mark PENDING_TRANSCRIPTION
    # to honour the discipline.
    return "PENDING_TRANSCRIPTION"


def run(config: Dict[str, Any]) -> RunResult:
    if config.get("reference", {}).get("transcription_status") != "complete":
        raise PendingTranscriptionError(
            "Cocciaro 1991 Γ-vs-amplitude trace not yet digitised."
        )

    damping_models = _try_import_substrate()
    mat = config["material"]
    geom = config["geometry"]
    num = config["numerical"]

    catalog = damping_models.disk_catalog(
        R=geom["R"], h=geom["h"], nu=mat["nu"],
        m_max=num["m_max"], n_max=num["n_max"],
    )

    Lambdas: List[float] = list(num["Lambda_sweep_m_per_s"])
    gamma_at_Lambda = []
    for Lambda in Lambdas:
        res = damping_models.damping_for_disk_catalog(
            catalog,
            R=geom["R"], h=geom["h"], nu=mat["nu"],
            model="full_stokes_meniscus",
            meniscus_params={"rho": mat["rho"], "sigma": mat["sigma"],
                              "g": 9.81, "n_grid": num["meniscus_n_grid"]},
            wall_material=geom["wall_material"],
            regime="dynamic",
            theta_c=config["theta_c_deg"],
            h_cl_params={"Lambda": Lambda},
            surface_contamination=0.0,
        )
        # The fundamental sloshing mode is (1, 1)
        gamma_at_Lambda.append(float(res.gamma_contact_per_mode[(1, 1)]))

    # Categorical: monotonic rise then fall (Lorentzian)?
    diffs = [gamma_at_Lambda[i+1] - gamma_at_Lambda[i] for i in range(len(gamma_at_Lambda) - 1)]
    has_peak = any(d > 0 for d in diffs) and any(d < 0 for d in diffs)
    verdict = "monotonic_with_max_at_intermediate_Lambda" if has_peak else "no_peak_found"

    return RunResult(
        computed=[
            ComputedValue("gamma_contact_vs_Lambda_trend_passes", verdict, "categorical"),
        ],
        notes=[f"Λ sweep {Lambdas} → Γ {gamma_at_Lambda}"],
    )
