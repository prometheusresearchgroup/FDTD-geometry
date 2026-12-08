"""A4 / Edwards-Fauve 1994 12-fold quasipattern anchor case.

Drives BASILISK with two-frequency forcing at a Table-1 fluid/drive set
and verifies (a) damping rates within 15% of Table 1 and (b) 12-fold
quasipattern recovery.

Marks PENDING_TRANSCRIPTION until Table 1 values are filled in.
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
        from scripts.basilisk_driver import run_faraday  # type: ignore
        from scripts.basilisk_driver import extract_eta_frames  # type: ignore
    except ImportError as exc:
        raise PendingSubstrateError(
            f"BASILISK driver/extractor not yet importable: {exc}"
        )
    if not callable(getattr(run_faraday, "run_from_config", None)):
        raise PendingSubstrateError(
            "scripts.basilisk_driver.run_faraday lacks run_from_config wrapper"
        )
    if not callable(getattr(extract_eta_frames, "extract_damping_and_pattern", None)):
        raise PendingSubstrateError(
            "extract_eta_frames lacks extract_damping_and_pattern(sim_result)"
        )
    return run_faraday, extract_eta_frames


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
            "Edwards-Fauve 1994 Table 1 values not yet transcribed."
        )

    run_faraday, extract_eta_frames = _try_import_substrate()
    sim_result = run_faraday.run_from_config(config)
    obs = extract_eta_frames.extract_damping_and_pattern(sim_result)

    computed = [
        ComputedValue("damping_silicone_100cs_mode_n1",
                      float(obs["damping"][0]), "1/s"),
        ComputedValue("damping_silicone_100cs_mode_n2",
                      float(obs["damping"][1]), "1/s"),
        ComputedValue("damping_silicone_100cs_mode_n3",
                      float(obs["damping"][2]), "1/s"),
        ComputedValue("pattern_12fold_recovered",
                      obs["pattern_type"], "categorical"),
    ]
    return RunResult(computed=computed)
