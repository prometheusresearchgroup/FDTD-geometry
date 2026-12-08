"""A4 / Périnet 2009 Faraday-wave pattern-transition anchor case.

Drives the BASILISK substrate via the Phase-3a driver
(`scripts/basilisk_driver/run_faraday.py`), extracts a_c and k_c via the
Phase-3b extractor (`scripts/basilisk_driver/extract_eta_frames.py`),
and returns the values for harness comparison.

Currently marks PENDING_TRANSCRIPTION until Périnet 2009 Table 1 values
are filled into pre_registered.yaml.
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
    """Import the BASILISK driver + extractor; check the case-runner API
    surface (``run_from_config`` / ``extract_onset_observables``) that
    this anchor case expects. If only the lower-level building blocks
    are present, this remains PENDING_SUBSTRATE at the integration layer.
    """
    try:
        from scripts.basilisk_driver import run_faraday  # type: ignore
        from scripts.basilisk_driver import extract_eta_frames  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(
            f"BASILISK driver/extractor not yet importable: {exc}"
        )
    if not callable(getattr(run_faraday, "run_from_config", None)):
        raise PendingSubstrateError(
            "scripts.basilisk_driver.run_faraday lacks run_from_config(config) wrapper "
            "(low-level building blocks exist; integration wrapper pending)"
        )
    if not callable(getattr(extract_eta_frames, "extract_onset_observables", None)):
        raise PendingSubstrateError(
            "extract_eta_frames lacks extract_onset_observables(sim_result)"
        )
    return run_faraday, extract_eta_frames


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    # If the substrate is there but the expected values aren't, the
    # harness still reports PENDING_TRANSCRIPTION via transcription_status.
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    """Live run: drive BASILISK, extract a_c, k_c, pattern type."""
    # Honest pending behaviour: if the YAML has null expected values, the
    # harness's transcription_status check already routes this to
    # PENDING_TRANSCRIPTION before run() is called. But we also defend in
    # depth — raise if anyone calls run() with null expected.
    expected = {e["label"]: e for e in config.get("expected", [])}
    if any(e["value"] is None for e in expected.values()):
        raise PendingTranscriptionError(
            "Périnet 2009 Table 1 values not yet transcribed; cannot run anchor."
        )

    run_faraday, extract_eta_frames = _try_import_substrate()

    # The driver builds + runs the BASILISK Faraday case from the
    # MaterialProps/VesselGeometry/DriveSpec triple per A4.2; the
    # extractor pulls surface eta and modal amplitudes per A4.3.
    sim_result = run_faraday.run_from_config(config)
    obs = extract_eta_frames.extract_onset_observables(sim_result)

    computed = [
        ComputedValue("a_c_m_per_s2", float(obs["a_c"]), "m/s^2"),
        ComputedValue("k_c_per_m", float(obs["k_c"]), "1/m"),
        ComputedValue("pattern_symmetry_at_kityk_config",
                      obs["pattern_kityk"], "categorical"),
        ComputedValue("pattern_symmetry_at_arbell_fineberg_config",
                      obs["pattern_af"], "categorical"),
    ]
    return RunResult(
        computed=computed,
        notes=[
            "Reduced-aspect 100 mm periodic patch (simplification declared in manifest).",
            "MPI -np 8 on BOX-1 per A4 research note §4.5.",
        ],
    )
