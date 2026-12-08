# FDTD-geometry

Finite-difference time-domain (FDTD) simulation of electromagnetic resonance in **geometric
cavities** — polyhedra, prisms, bicones, 4D-polytope projections — and the research program built
on it: can a cavity's *shape* be used as a passive compute element?

This is independent research by [Prometheus Research Group](https://prometheusresearch.tech).
It is simulation work, **pre-prototype**: nothing here has been fabricated or measured on a bench.
Negative and falsified results are kept alongside the positive ones on purpose.

## The question

Every cavity rings at its own set of resonant modes. If you drive a cavity with structured signals
(frequency, pulse duty cycle, drive pattern), the response is a spectral-spatial **fingerprint**.
Geometric Wave Compute (GWC) asks whether those fingerprints are distinct, stable and controllable
enough to act as a passive substrate where geometry encodes the operation and the drive selects it.
The physics is standard Maxwell + boundary conditions; the open question is the architecture.

## What's in the repo

| Folder | Contents |
|---|---|
| `engine/` | The 3D Yee FDTD engine. `tpu_resim_engine.py` (v1, frozen for reproducibility), `_f64` (double precision), `_v2` (per-cell ε/σ, Drude ADE dispersion, Berenger PML, phase/H-field/Poynting probes, two-cavity pair builder). Coupled-mode-theory predictors and a non-convex cavity builder. |
| `library/` | The geometry library generators — 3D polyhedra, 4D polytopes, distortion sweeps, family tree — plus the original cavity FDTD scripts and their JSON databases. The full ~600-geometry library is browsable at [prometheusresearch.tech/geometric-library](https://prometheusresearch.tech/geometric-library/). |
| `experiments/` | Test scripts (A–U, JJ series, wall materials, CMT validation), queue/launch scripts, and result summaries (JSON/CSV). Raw field arrays are excluded — they regenerate from the scripts. |
| `hpc_tests/` | HPC-001 → HPC-039 test scripts behind the [published test pages](https://prometheusresearch.tech/research/tests/). |
| `gwc/` | The research record: canonical state, glossary, programming surface, architecture, physics notes, primitives, ~80 findings, test write-ups, decisions, changelog. **Start with `gwc/CANONICAL_STATE.md`.** |
| `docs/` | Engine build strategy, dictionary manifest, master checklist. |

## Where it stands (from `gwc/CANONICAL_STATE.md`)

**Holds up in simulation (cell layer):**
- Polyhedral cavities expose independent vertex channels: octahedron 6/6, icosahedron 12, bicone 10/10, 24-cell projection 15; C60 rank 49/60.
- Fingerprints are replicable (~3% CV under perturbation) and converge with grid resolution (~80–81 peaks by 192–256³).
- Pulse duty cycle ("decoherence") acts as a program selector — ~70% peak turnover between adjacent settings.
- Amplitude is only a gain knob: fingerprint shape is invariant from A = 0.01 to 10.
- The engine reproduces analytic cubic-cavity modes to within 2%.

**Falsified or dropped:**
- Aperture-coupled cavities forming a "meta-cavity" (−41 dB coupling; the rescue attempt failed too).
- A proposed multi-state attractor-cycle memory (did not survive a noise control).
- An earlier bicone fixed-point trap (retracted as a simulation artifact).

**Open:** the cluster layer — how cells couple into larger compute units — is the live question.
Near-field coupling is the current candidate; a multi-chamber (N ≥ 3) builder doesn't exist yet.

## Running it

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python experiments/test_b3_amplitude_linearity.py   # small, fast example
```

Larger sweeps (128³–256³ grids) were run on a dedicated compute box and can take hours. Many
scripts carry absolute paths from the original server; adjust paths for your machine.

## Notes on honesty

- I have no formal physics or engineering degree. This is self-directed research, done with AI
  coding assistants (Claude) writing much of the code under my direction and review.
- Claims in `gwc/` cite the test that produced them; anything uncited is flagged in place.
- Comments in some scripts refer to "Patent N" claims — those are the hypotheses each test was
  designed to check, and several were falsified (see above).

## License

Apache License 2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE). Copyright 2026 Jonathan Shelton.
