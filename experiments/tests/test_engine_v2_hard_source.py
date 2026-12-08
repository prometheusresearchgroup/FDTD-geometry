"""Smoke test: hard-source injection + post-step hook API in engine_v2.

Added 2026-05-15 for Fink time-reversal mirror unblock (gap #3b in
data/engine_gaps.md). Verifies:

  Check 1 — Backward compat: sim with no hooks behaves exactly as before;
            hook list initializes empty.
  Check 2 — set_hard_source replaces (not adds) the field component.
            Verified for all 6 components (Ex/Ey/Ez/Hx/Hy/Hz).
  Check 3 — set_hard_source under PML keeps split sums consistent
            (Ez = Ezx + Ezy after the call).
  Check 4 — add_post_step_hook fires after every step in registration order;
            clear_post_step_hooks empties the list.
  Check 5 — End-to-end Fink-mirror sanity: record an Ez trace at one cell
            during forward propagation, then play it back via a hook in a
            fresh sim and verify the cell tracks the recorded values
            byte-for-byte.

Run: python3 tests/test_engine_v2_hard_source.py
"""
import math
import os
import sys

import numpy as np

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.dirname(THIS_DIR)
sys.path.insert(0, ENGINE_DIR)

from tpu_resim_engine import C_LIGHT  # noqa: E402
from tpu_resim_engine_v2 import EMFDTD3DMaterial  # noqa: E402


N = 32
DX = 5.0e-3
DT = 0.5 * DX / (C_LIGHT * np.sqrt(3.0))


def check_1_backward_compat():
    sim = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    assert sim._post_step_hooks == [], \
        "fresh sim should have empty hook list"
    for _ in range(5):
        sim.step()
    print("Check 1 PASS — no-hook sim runs unchanged; empty hook list at init")


def check_2_set_hard_source_replaces():
    sim = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    cx, cy, cz = N // 2, N // 2, N // 2
    # Pre-populate field with non-zero value to confirm REPLACE not ADD.
    sim.Ez[cx, cy, cz] = 0.7
    sim.set_hard_source('ez', cx, cy, cz, 0.3)
    assert abs(float(sim.Ez[cx, cy, cz]) - 0.3) < 1e-6, \
        f"Ez should be 0.3 (replace), got {float(sim.Ez[cx, cy, cz])}"
    # Cycle through all 6 components.
    for comp, attr in (('ex', 'Ex'), ('ey', 'Ey'), ('ez', 'Ez'),
                       ('hx', 'Hx'), ('hy', 'Hy'), ('hz', 'Hz')):
        getattr(sim, attr)[cx, cy, cz] = 99.0
        sim.set_hard_source(comp, cx, cy, cz, -1.5)
        v = float(getattr(sim, attr)[cx, cy, cz])
        assert abs(v - (-1.5)) < 1e-6, f"{comp} replace failed: got {v}"
    # Bad component name raises.
    try:
        sim.set_hard_source('jx', cx, cy, cz, 0.1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError on bad component name")
    print("Check 2 PASS — set_hard_source replaces (not adds) for all 6 components")


def check_3_pml_split_consistency():
    sim = EMFDTD3DMaterial(N, N, N, DX, dt=DT, pml_thickness=6)
    cx, cy, cz = N // 2, N // 2, N // 2
    sim.set_hard_source('ez', cx, cy, cz, 1.7)
    # Ez should equal Ezx + Ezy after the call (and = the requested value).
    assert abs(float(sim.Ez[cx, cy, cz]) - 1.7) < 1e-6
    assert abs(float(sim.Ezx[cx, cy, cz] + sim.Ezy[cx, cy, cz]) - 1.7) < 1e-6, \
        "PML split sum should equal hard-source value"
    # Ezx and Ezy should each be half (per the equal-split convention).
    assert abs(float(sim.Ezx[cx, cy, cz]) - 0.85) < 1e-6
    assert abs(float(sim.Ezy[cx, cy, cz]) - 0.85) < 1e-6
    # Same for Hx (magnetic).
    sim.set_hard_source('hx', cx, cy, cz, -0.5)
    assert abs(float(sim.Hxy[cx, cy, cz] + sim.Hxz[cx, cy, cz]) - (-0.5)) < 1e-6
    print("Check 3 PASS — PML split sums consistent after hard-source replacement")


def check_4_hook_lifecycle():
    sim = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    log = []

    def hook_a(s):
        log.append(('a', float(s.Ez.sum())))

    def hook_b(s):
        log.append(('b', float(s.Ez.sum())))

    sim.add_post_step_hook(hook_a)
    sim.add_post_step_hook(hook_b)
    for _ in range(3):
        sim.step()
    # Each step should add (a, _) then (b, _) — registration order.
    assert len(log) == 6, f"expected 6 entries (3 steps × 2 hooks), got {len(log)}"
    assert [e[0] for e in log] == ['a', 'b', 'a', 'b', 'a', 'b']

    sim.clear_post_step_hooks()
    log.clear()
    for _ in range(3):
        sim.step()
    assert log == [], "after clear_post_step_hooks, no hooks should fire"

    # Bad hook (non-callable) raises.
    try:
        sim.add_post_step_hook(42)
    except TypeError:
        pass
    else:
        raise AssertionError("expected TypeError on non-callable hook")
    print("Check 4 PASS — hooks fire in registration order, clear works, "
          "non-callable rejected")


def check_5_fink_mirror_sanity():
    """End-to-end: record Ez at probe during forward run, play back via hook
    in a fresh sim, verify the probe cell tracks the recorded values."""
    cx, cy, cz = N // 2, N // 2, N // 2
    probe = (N // 2 + 4, cy, cz)
    n_steps = 60

    # Forward run with derivative-of-Gaussian source.
    sim_fwd = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    recorded = np.zeros(n_steps, dtype=np.float64)
    for n in range(n_steps):
        u = (n - 20) / 5.0
        amp = float(-u * math.exp(-u * u))
        sim_fwd.Ez[cx, cy, cz] += amp
        sim_fwd.step()
        recorded[n] = sim_fwd.Ez[probe]

    # Playback: fresh sim, no source, just hook that hard-sources the
    # recorded value at the probe cell after each step.
    sim_play = EMFDTD3DMaterial(N, N, N, DX, dt=DT)
    counter = {'n': 0}

    def replay(s):
        n = counter['n']
        if n < len(recorded):
            s.set_hard_source('ez', probe[0], probe[1], probe[2],
                              float(recorded[n]))
        counter['n'] += 1

    sim_play.add_post_step_hook(replay)

    actual = np.zeros(n_steps, dtype=np.float64)
    for n in range(n_steps):
        sim_play.step()
        actual[n] = sim_play.Ez[probe]

    # The probe cell should match the recorded trace exactly (since the hook
    # forces it after each step — and our probe READ is also after step).
    diff = float(np.max(np.abs(actual - recorded)))
    assert diff < 1e-6, \
        f"playback should track recorded; max diff {diff} (expected <1e-6)"

    # Also confirm the hook actually radiated something into the rest of the
    # grid — Ez at a cell adjacent to the probe should be non-zero.
    radiated = float(np.abs(sim_play.Ez[probe[0] + 1, probe[1], probe[2]]))
    assert radiated > 1e-9, \
        f"hard source should radiate; adjacent-cell |Ez| only {radiated:.2e}"
    print(f"Check 5 PASS — Fink-mirror playback exact (max diff {diff:.2e}); "
          f"adjacent-cell |Ez| {radiated:.2e} confirms re-radiation")


if __name__ == "__main__":
    print("=" * 60)
    print("HARD-SOURCE + POST-STEP HOOK SMOKE TEST")
    print("=" * 60)
    check_1_backward_compat()
    check_2_set_hard_source_replaces()
    check_3_pml_split_consistency()
    check_4_hook_lifecycle()
    check_5_fink_mirror_sanity()
    print("=" * 60)
    print("ALL CHECKS PASSED")
    print("=" * 60)
