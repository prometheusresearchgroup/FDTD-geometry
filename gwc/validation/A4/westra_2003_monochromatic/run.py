"""A4 / Westra 2003 monochromatic Faraday-wave threshold anchor.

Drives BASILISK at 25, 35, 50 Hz on water-on-100mm-patch at h=20mm.
Extracts onset acceleration + pattern symmetry per frequency.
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
    if not callable(getattr(extract_eta_frames, "extract_onset_and_pattern", None)):
        raise PendingSubstrateError(
            "extract_eta_frames lacks extract_onset_and_pattern(sim_result)"
        )
    return run_faraday, extract_eta_frames


def probe(config: Dict[str, Any]) -> str:
    try:
        _try_import_substrate()
    except PendingSubstrateError:
        return "PENDING_SUBSTRATE"
    return "READY_TO_RUN"


def run(config: Dict[str, Any]) -> RunResult:
    run_faraday, extract_eta_frames = _try_import_substrate()
    drive_fs = config["drive"]["drive_f_hz_list"]
    computed = []
    notes = []
    for f_hz in drive_fs:
        sim = run_faraday.run_from_config(config, override_drive_f_hz=f_hz)
        obs = extract_eta_frames.extract_onset_and_pattern(sim)
        computed.append(ComputedValue(
            f"a_c_at_{int(f_hz)}Hz", float(obs["a_c"]), "m/s^2"))
        computed.append(ComputedValue(
            f"pattern_at_{int(f_hz)}Hz", obs["pattern"], "categorical"))
        notes.append(f"f={f_hz}Hz: a_c={obs['a_c']:.3g}, pattern={obs['pattern']}")
    return RunResult(computed=computed, notes=notes)
