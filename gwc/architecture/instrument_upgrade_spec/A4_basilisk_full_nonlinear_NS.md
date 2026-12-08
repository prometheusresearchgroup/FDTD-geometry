# A4 — Full nonlinear free-surface NS via BASILISK

**Status:** SPEC LOCKED 2026-05-23. Phase 1 of the upgrade pass.
**Scope:** Adopt BASILISK (`http://basilisk.fr`) as the ground-truth full
nonlinear free-surface Navier–Stokes solver for cymatic experiments. Build
a Python driver + observable extractor so BASILISK runs emit the canonical
η-frame schema and are interchangeable with the modal substrates.

## Phase 2 amendments (2026-05-23)

Phase 2 research agent (`phase2_research/A4_research_basilisk.md`) verified the install procedure and locked the anchor DOIs. Several amendments for Phase 3:

- **No bundled Faraday example.** BASILISK's `examples/` and `test/` contain no Faraday case. The community reference is in the user sandbox: **`sandbox/acastillo/faraday_waves_mixing/faraday.c`**. Phase 3a should start from this OR build a minimal Faraday `.c` against BASILISK's two-phase/VOF idiom. Spec milestone "verify with the bundled Faraday example" is reworded accordingly.
- **Anchor 2 correction — Westra 2003 is monochromatic, not two-frequency.** The 12-fold composite-drive quasipattern is **Edwards-Fauve 1994** (also one of our anchors). Re-mapped validation roles:
  - Westra et al 2003 → monochromatic Faraday, ν=3.63×10⁻⁶ m²/s, 440 mm container, threshold 1–8 m/s² (Fig. 9), P₁ ∝ ε^{1/2}.
  - Edwards-Fauve 1994 → composite (two-frequency) drive, 12-fold quasipattern, damping Table 1.
- **Westra's 440 mm container reduced.** Full-size impractical; use 100 mm periodic patch; document in `simplifications_declared`.
- **JFM Table values pending transcription.** Périnet 2009 Table 1 (a_c, k_c), Edwards-Fauve 1994 Table 1 (damping) sit inside paywalled JFM PDFs that Phase 2 could not parse. **Phase 3b's first task is transcribing them** from printed papers before declaring any anchor pass.
- **Compute estimate:** ~620 CPU-h on BOX-1 8 cores (~3.3 wall-days) total for all anchors + cross-validation. Well within "compute time not a concern."
- **Disk:** ~1.3 GB total for 10 curated reference cases on the website. Under "a few GB."

## Why BASILISK over in-house

- **Peer-reviewed Faraday-wave references** already published using BASILISK
  (Périnet–Juric–Tuckerman 2009 family; the standard quasipattern numerical
  validations).
- **Octree-AMR + VOF + projection method** — production-grade free-surface
  CFD; auditable open-source C.
- **Server-side / Linux native; mature.** Days to integrate, not the
  multi-month effort of writing a free-surface CFD from scratch.
- **The user explicitly greenlit this** 2026-05-23 ("I'm good with Basilisk").

## Sub-tasks

| # | Task | Inputs | Outputs |
|---|---|---|---|
| A4.1 | Install BASILISK on a Hetzner box (preferred BOX-1: 8 cores, 173 GB free disk per earlier session). Verify with the bundled Faraday example. | Hetzner SSH access | working basilisk install + `qcc` (its compiler) + a passing example run |
| A4.2 | Build the Python driver: takes `MaterialProps(ρ, σ, μ)` + `VesselGeometry(R, h)` + `DriveSpec` + run parameters → emits a BASILISK `.c` source file → runs it → parses output. | the modal-substrate's existing config dataclasses | `scripts/basilisk_driver/run_faraday.py` |
| A4.3 | Observable extractor: read BASILISK's surface-snapshot output → emit the canonical η-frame schema. **This is the contract with the cipher v13 reading-grid downstream — every substrate emits the same schema.** | BASILISK outputs | η-frame NetCDF/HDF5 files matching `eta_frame_schema.md` |
| A4.4 | Reproduce 3 published Faraday validations (see below) — these are the validation gates. | BASILISK setups for each | per-case pass/fail report |
| A4.5 | Modal-vs-CFD cross-validation in the low-amplitude regime: the modal substrates and BASILISK must agree where modal is valid. Document the modal-validity envelope (amplitude / viscosity / wave-number range where the modal approximation diverges from CFD by >5%). | both substrates | "modal validity envelope" report |

## Validation gates (3 anchor papers)

1. **Périnet, Juric & Tuckerman 2009** *J. Fluid Mech.* 635, 1–26 — "Numerical
   simulation of Faraday waves." Reproduces the square / hexagonal pattern
   transition; published quantitative thresholds. Pass criterion: threshold
   acceleration `a_c` matched to **≤ 5%**; pattern symmetry recovered.

2. **Westra, Binks & van de Water 2003** *J. Fluid Mech.* 496, 1–32 —
   "Patterns of Faraday waves." 12-fold quasipattern composite-drive
   experiments with measured surface profiles. Pass criterion: composite-
   drive threshold + 12-fold pattern reproduced; quantitative match to
   published mode-amplitude ratios within **~10%**.

3. **Edwards & Fauve 1994** *J. Fluid Mech.* 278, 123–148 — classical
   Faraday damping + pattern measurements (water, glycerin). Pass criterion:
   damping rates match the paper's Table 1 within **~15%**.

## Hybrid web-deployment plan (per user directive)

- **Full version (server-side / local):** runs arbitrary BASILISK setups
  for actual experiments. Stays on Hetzner / local. The "full version not
  the public" tier.
- **Public website:** ship **pre-computed reference frame sequences** for
  curated cases (the 3 validation cases + a small parameter sweep).
  Stream them as η-frame schema files; in-browser viewer reads them and
  plays back. Bridges modal in-browser with full-CFD on-demand reference.
- Live BASILISK runs from the browser are **not** in scope (BASILISK is
  Linux native C; WebAssembly compilation is heroic and unnecessary if
  pre-computed reference cases cover the public use cases).

## Inputs / outputs

**Inputs:** `MaterialProps(ρ, σ, μ)`, `VesselGeometry(R, h)`, `DriveSpec`
(parametric Faraday; single- or two-frequency), simulation duration,
output cadence.

**Outputs:** η-frame schema NetCDF files (the canonical format every
substrate emits) + a `manifest.json` per run (config, git hash, BASILISK
version, citation list).

## Risks / dependencies

- **BASILISK install:** generally smooth on Debian-style Linux; risk is
  low. Phase-2 research agent verifies the install procedure.
- **Compute time:** high-fidelity Faraday runs can be hours-to-days on
  8 cores. Per the user directive, compute time is not a concern — but
  document per-case timings for transparency.
- **CFD output disk usage:** BASILISK frame dumps can be GB-scale per
  run. Mitigate by emitting only the η surface snapshots at the cadence
  needed by the cipher v13 reading-grid (not full 3D field history) —
  the η-frame schema is the deliverable, not raw BASILISK dumps.
- **Modal validity envelope:** A4.5 will document where the modal solvers
  diverge — important for honest scientific-instrument claims.

## Cross-references

- **η-frame schema** — A4 emits it; that's the contract.
- **A2** — A2's curved eigenmodes tighten modal accuracy; A4 cross-
  validates modal in the low-amplitude regime where modal should be
  exact.
- **A5b** — meniscus / contact-line damping. BASILISK can include a
  contact-line model; the modal A5b implementation will calibrate
  against BASILISK runs.
- **Validation harness (C1)** — A4's 3 anchor cases land in the
  cross-cutting validation directory.

## Phase 2 research-agent deliverable

A literature + installation note containing:
- BASILISK install procedure on Hetzner / Ubuntu (verified by the agent).
- The exact BASILISK example file paths in the install for Faraday
  reference cases.
- A summary of each of the 3 anchor papers' published quantitative values
  (with figure/table refs) so Phase 3 has the exact numbers to beat.
- An honest verdict on whether Westra 2003 quasipattern thresholds are
  reachable with reasonable compute (< 1 week on 8 cores).

## Phase 3 implementation-agent deliverable(s)

Split into 2 parallel sub-agents:

**Agent 3a — Install + driver:**
- BASILISK installed on BOX-1; documented procedure.
- `scripts/basilisk_driver/run_faraday.py` Python driver.
- Smoke test: reproduces BASILISK's bundled Faraday example.

**Agent 3b — Observable extractor + validation:**
- `scripts/basilisk_driver/extract_eta_frames.py` (BASILISK output → η-frame schema).
- All 3 validation cases (A4.4) run with pass/fail reports.
- Modal-vs-CFD cross-validation (A4.5) report.
- Manifests per run; citation list for every formula.
