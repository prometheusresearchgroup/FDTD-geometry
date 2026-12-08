"""A5b / Henderson-Miles 1994 total-damping anchor.

Drives the disk damping path (`damping_models.damping_for_disk_catalog`)
in pinned regime + clean water at the Henderson-Miles cylinder, sums
all five damping channels, returns per-mode Γ_total.
"""

from __future__ import annotations

from typing import Any, Dict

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
    # Per-mode Γ_total values are preliminary; report pending until
    # Table 2 is transcribed (even though some preliminary numbers are
    # in expected — the YAML's reference.transcription_status drives
    # the dry-run status).
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    if config.get("reference", {}).get("transcription_status") != "complete":
        raise PendingTranscriptionError(
            "Henderson-Miles 1994 Table 2 not yet transcribed verbatim; "
            "current expected values are preliminary."
        )

    damping_models = _try_import_substrate()
    mat = config["material"]
    geom = config["geometry"]
    num = config["numerical"]

    catalog = damping_models.disk_catalog(
        R=geom["R"], h=geom["h"], nu=mat["nu"],
        m_max=num["m_max"], n_max=num["n_max"],
    )
    result = damping_models.damping_for_disk_catalog(
        catalog,
        R=geom["R"], h=geom["h"], nu=mat["nu"],
        model="full_stokes_meniscus",
        meniscus_params={"rho": mat["rho"], "sigma": mat["sigma"],
                          "g": 9.81, "n_grid": num["meniscus_n_grid"]},
        wall_material=geom["wall_material"],
        regime=config["regime"],
        theta_c=config.get("theta_c_deg"),
        surface_contamination=mat["surface_contamination"],
    )

    label_map = {
        "gamma_total_m1_n1": (1, 1),
        "gamma_total_m2_n1": (2, 1),
        "gamma_total_m0_n1": (0, 1),
        "gamma_total_m3_n1": (3, 1),
        "gamma_total_m1_n2": (1, 2),
    }
    computed = [
        ComputedValue(label, float(result.gamma_total_per_mode[mn]), "1/s")
        for label, mn in label_map.items()
    ]
    return RunResult(computed=computed, notes=["Pinned regime; brimful sharp-edge config."])
