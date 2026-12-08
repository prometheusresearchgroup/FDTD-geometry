"""A5b / Miles 1991 contact-line damping anchor case.

Drives the meniscus + damping model (`scripts/cymatic_discovery_simulator/
meniscus.py` + `damping_models.py`) at the Henderson-Miles cylinder
geometry, extracts per-mode Γ_contact, and compares to Miles 1991
ℱ-table values.

Currently PENDING_TRANSCRIPTION until the ℱ-table is filled in.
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
        from scripts.cymatic_discovery_simulator import meniscus  # type: ignore
        from scripts.cymatic_discovery_simulator import damping_models  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(
            f"meniscus / damping_models not yet importable: {exc}"
        )
    # Probe deeper: damping_for_disk_catalog + a catalog-builder must exist.
    needs = [
        ("damping_for_disk_catalog", damping_models),
        ("disk_catalog", damping_models),
    ]
    missing = [name for name, mod in needs if not callable(getattr(mod, name, None))]
    if missing:
        raise PendingSubstrateError(
            f"damping_models is partially landed (missing: {missing}); "
            "A5b integration wrapper not yet present."
        )
    return meniscus, damping_models


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    expected = {e["label"]: e for e in config.get("expected", [])}
    if any(e["value"] is None for e in expected.values()):
        raise PendingTranscriptionError(
            "Miles 1991 ℱ-table not yet transcribed; cannot run Γ_contact comparison."
        )

    meniscus, damping_models = _try_import_substrate()
    mat = config["material"]
    geom = config["geometry"]
    num = config["numerical"]

    # Build the mode catalog for the disk Bessel-J basis (m, n) with
    # the labels matching pre_registered.yaml.
    catalog = damping_models.disk_catalog(
        R=geom["R"], h=geom["h"], nu=mat["nu"],
        m_max=num["m_max"], n_max=num["n_max"],
    )

    # Meniscus solve and per-mode damping with meniscus_params on.
    result = damping_models.damping_for_disk_catalog(
        catalog,
        R=geom["R"], h=geom["h"], nu=mat["nu"],
        model="full_stokes_meniscus",
        meniscus_params={"rho": mat["rho"], "sigma": mat["sigma"],
                          "g": 9.81, "n_grid": num["meniscus_n_grid"]},
        wall_material=geom["wall_material"],
        regime=config["regime"],
        theta_c=config.get("theta_c_deg"),
        surface_contamination=0.0,
    )

    label_map = {
        "gamma_contact_mode_n1_m1": (1, 1),
        "gamma_contact_mode_n1_m2": (2, 1),
        "gamma_contact_mode_n1_m0": (0, 1),
        "gamma_contact_mode_n1_m3": (3, 1),
        "gamma_contact_mode_n2_m1": (1, 2),
    }
    computed = []
    for label, (m, n) in label_map.items():
        gamma_c = float(result.gamma_contact_per_mode[(m, n)])
        computed.append(ComputedValue(label, gamma_c, "1/s"))

    # Construction-equality null: re-run with meniscus_params=None and
    # theta_c=90° and compare to A1's full_stokes path.
    null_verdict = "n/a"
    null_applied = False
    null_details = ""
    if config.get("null_check", {}).get("required"):
        a1_result = damping_models.damping_for_disk_catalog(
            catalog,
            R=geom["R"], h=geom["h"], nu=mat["nu"],
            model="full_stokes",
            meniscus_params=None,
            wall_material=None,
            regime="free",
            theta_c=90.0,
            surface_contamination=0.0,
        )
        # Compare bit-for-bit (within tight float tolerance).
        diffs = []
        for k in catalog:
            a = a1_result.gamma_total_per_mode[k]
            # Without meniscus + theta_c=90°, the meniscus solver must
            # yield A1's flat-surface answer to floating-point precision.
            b = damping_models.damping_for_disk_catalog(
                catalog,
                R=geom["R"], h=geom["h"], nu=mat["nu"],
                model="full_stokes_meniscus",
                meniscus_params=None,
                wall_material=None,
                regime="free",
                theta_c=90.0,
                surface_contamination=0.0,
            ).gamma_total_per_mode[k]
            diffs.append(abs(a - b))
        max_diff = max(diffs) if diffs else 0.0
        null_verdict = "PASS" if max_diff < 1e-12 else "FAIL"
        null_applied = True
        null_details = f"max |A1 - A5b(meniscus_disabled)| = {max_diff:.3e}"

    return RunResult(
        computed=computed,
        notes=[
            "Miles 1991 ℱ-table comparison; brimful pinned regime.",
        ],
        null_check={
            "applied": null_applied,
            "verdict": null_verdict,
            "details": null_details,
        },
    )
