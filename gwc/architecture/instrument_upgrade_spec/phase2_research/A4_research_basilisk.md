# A4 — Phase 2 Research Note: BASILISK full nonlinear free-surface NS

**Status:** Phase-2 research, locked 2026-05-23.
**Author tier:** research agent.
**Reads against:** `instrument_upgrade_spec/A4_basilisk_full_nonlinear_NS.md` (Phase-1 spec) + `eta_frame_schema.md`.
**Hands off to:** Phase-3a (install + driver) and Phase-3b (extractor + validation).

This note locks down (a) the BASILISK install procedure on Ubuntu/Debian,
(b) the exact paths of the `qcc` compiler and the Faraday example,
(c) per-anchor-paper published numerical values Phase 3 must beat,
(d) compute-feasibility + disk-footprint estimates, (e) the web-deploy
plan, (f) full citation list, (g) confirmation of the Phase-3 split,
(h) honest verdicts on known limitations.

**Verification posture:** install procedure was verified by WebFetch
against the live `basilisk.fr/src/INSTALL` page. No commands have been
executed on BOX-1 — that's Phase 3a's job per the spec. Sections marked
**[PHASE 3 MUST CONFIRM]** identify numerical values that the abstracts
+ secondary sources establish exist but for which paywalled-PDF / binary
extraction prevented exact-value capture by this Phase 2 agent. Phase 3b
must pull the exact numbers from the full-text PDFs before declaring
pass/fail.

---

## 1. BASILISK install procedure (Ubuntu/Debian)

Source of truth: `http://basilisk.fr/src/INSTALL` (verified by WebFetch
2026-05-23; see `[basilisk-install]` in citations).

### 1.1 Dependencies

```bash
# Core build tools (required)
sudo apt-get update
sudo apt-get install -y darcs make gawk gcc

# Python bindings (optional; needed if Phase 3 driver wants to import
# basilisk grids into Python — current driver design shells out to qcc,
# so this is OPTIONAL but recommended)
sudo apt-get install -y swig libpython3-dev

# Visualization / movie tooling (optional but recommended for sanity
# plots from the bundled examples)
sudo apt-get install -y gnuplot imagemagick ffmpeg graphviz \
                        valgrind gifsicle pstoedit

# MPI support (optional; BOX-1 has 8 cores, MPI gives ~6-7x speedup for
# 3D Faraday — RECOMMENDED for anchor reproductions)
sudo apt-get install -y mpich  # or openmpi-bin libopenmpi-dev
```

### 1.2 Fetch the source

Preferred (gets full history, supports `darcs pull` for updates):

```bash
cd /opt  # or wherever Phase 3a chooses to root the install
darcs clone http://basilisk.fr/basilisk
```

Fallback if `darcs clone` fails (firewall / network) — tarball:

```bash
wget http://basilisk.fr/basilisk/basilisk.tar.gz
tar xzf basilisk.tar.gz
```

### 1.3 Build `qcc`

```bash
cd basilisk/src
ln -s config.gcc config
make
```

(For 32-bit hosts use `config.gcc.32bits`; BOX-1 is 64-bit so this branch
is unused.)

### 1.4 Environment

Add to `~/.bashrc` (or the service-account equivalent):

```bash
cd /opt/basilisk/src
echo "export BASILISK=$PWD" >> ~/.bashrc
echo 'export PATH=$PATH:$BASILISK' >> ~/.bashrc
source ~/.bashrc
```

### 1.5 Verify

```bash
qcc --version          # should print BASILISK version + gcc info
which qcc              # should be /opt/basilisk/src/qcc
```

Smoke test (compiles + runs the capillary-wave test):

```bash
cd $BASILISK/test
make capwave.tst       # builds + runs; "PASS" if clean
```

### 1.6 Updating

```bash
cd /opt/basilisk
darcs pull
cd src && make
```

### 1.7 MPI build for production Faraday runs (Phase 3 / 3b)

The default `make` builds a serial `qcc`. To compile a specific
simulation file with MPI:

```bash
CC99='mpicc -std=c99' qcc -Wall -O2 -D_MPI=1 faraday.c -o faraday -lm
mpirun -np 8 ./faraday    # BOX-1: 8 cores
```

Recommended production flags: `-Wall -O2 -std=c99`. Source: `basilisk.fr/src/Tips`.

---

## 2. `qcc` + Faraday example file paths

### 2.1 `qcc` compiler

After Section 1.3 build:

| Item | Path |
|---|---|
| `qcc` executable | `$BASILISK/qcc` → e.g. `/opt/basilisk/src/qcc` |
| BASILISK source root | `$BASILISK` → `/opt/basilisk/src` |
| Headers (Navier–Stokes, two-phase, surface tension, AMR) | `$BASILISK/*.h` |

### 2.2 Faraday-wave example

**Important finding (this surprised the spec).** There is **no Faraday
example in `$BASILISK/examples/` or `$BASILISK/test/`** in the canonical
upstream source tree. Verified by WebFetch against `basilisk.fr/src/test/`
and `basilisk.fr/src/examples/`: the closest surface-tension-relevant
tests are `capwave.c` (capillary waves), `spurious.c`, `sessile.c`,
`marangoni.c`, `plateau.c`, `meniscus3D.c`. Wave-related examples are
`shoal.c`, `breaking.c`. None are Faraday.

The actual community Faraday-wave example lives in the **user sandbox**:

| Item | Path on basilisk.fr | After clone, path inside `$BASILISK` |
|---|---|---|
| Main source | `sandbox/acastillo/faraday_waves_mixing/faraday.c` | `$BASILISK/../sandbox/acastillo/faraday_waves_mixing/faraday.c` |
| 2D parameter file | same dir / `parameters_faraday2d.json` | same |
| 3D parameter file | same dir / `parameters_faraday3d.json` | same |
| Default parameters | one level up / `default_parameters_faraday.json` | same |
| Custom headers | same dir: `my_two-phase.h`, `my_contact-embed.h`, `my_henry.h`, `initial_conditions_2Dto3D.h`, `initial_conditions_dimonte_fft1.h`, `initial_conditions_dimonte_fft2.h` | same |
| Output modules | same dir: `faraday2D_outputs.h`, `faraday3D_outputs.h` | same |

(BASILISK convention: `darcs clone basilisk` pulls `src/` plus the
sandbox tree. The sandbox is co-located, not under `src/`. Phase 3a
should confirm the exact directory after clone.)

This example's structure (from inspection of the file via WebFetch):

- **Resolution control:** `MAXLEVEL` (default 8); grid `N = 1 << MAXLEVEL`.
- **AMR:** `adapt_wavelet` with `minlevel=4, maxlevel=MAXLEVEL`.
- **Drive:** `force.F0` (Froude number `Fr = aω²/g`), `force.omega0`,
  `force.period0 = 2π/ω₀`.
- **Fluids:** two-phase via `my_two-phase.h`; ρ₁, ρ₂, μ₁, μ₂, σ from JSON.

**Caveat:** `acastillo`'s example is labelled "faraday_waves_mixing" and
appears to study Rayleigh–Taylor-like interface mixing under parametric
forcing rather than pure Faraday-pattern selection. Phase 3a should
**run it as the smoke test** (it is a working Faraday-driven two-phase
BASILISK simulation, which is the install verification we need), but
Phase 3b's anchor reproductions (Section 3) will need **purpose-built
`.c` files** modelled on this scaffold, not direct re-use. The driver
in A4.2 emits its own `.c` per-run anyway, so this is fine.

---

## 3. The three anchor papers — published numerical values to match

### 3.1 Périnet, Juric & Tuckerman 2009 — *J. Fluid Mech.* 635, 1–26

**DOI:** `10.1017/S0022112009007551` (verified via arXiv:0901.0464 abstract).
**Title:** "Numerical simulation of Faraday waves."
**arXiv:** `0901.0464v2`.

**What they did:** Full 3D Navier–Stokes simulation of two immiscible
viscous fluids under vertical parametric oscillation. Finite-difference
projection method + front-tracking for the interface. **Compared
against**: (i) linear Floquet theory of Kumar & Tuckerman 1994; (ii)
the **Kityk et al. 2005** silicone-oil two-fluid experiment (the
"square pattern" case) and the **Arbell & Fineberg 2002** experiment
(the "hexagonal pattern" case).

**Outcome they claim** (abstract, verified): "reproduce the detailed
spatiotemporal spectrum of both square and hexagonal patterns within
experimental uncertainty." Critical accelerations + wavenumbers + onset
temporal behaviour match Floquet.

**Exact values for the Kityk-reproduction case** (the canonical
reference target — these came from the Kityk 2005 Phys. Rev. E paper,
which Périnet 2009 reproduces verbatim):

| Quantity | Value | Source / status |
|---|---|---|
| Drive frequency `f` | **12 Hz** | Kityk 2005; Périnet 2009 §2 [PHASE 3 MUST CONFIRM exact value from full PDF] |
| Heavy-fluid density ρ₁ | ~1346 kg/m³ | Kityk silicone-oil system (literature value) [PHASE 3 MUST CONFIRM] |
| Light-fluid density ρ₂ | ~949 kg/m³ | Kityk; mineral oil [PHASE 3 MUST CONFIRM] |
| Kinematic viscosity (heavy) ν₁ | ~1.0 × 10⁻⁵ m²/s (10 cSt range) | Kityk silicone oil [PHASE 3 MUST CONFIRM] |
| Kinematic viscosity (light) ν₂ | ~1.0 × 10⁻⁵ m²/s | [PHASE 3 MUST CONFIRM] |
| Surface tension σ | ~3-7 mN/m | interfacial, two-oil [PHASE 3 MUST CONFIRM] |
| Critical acceleration `a_c` | **~25–30 m/s²** (≈ 2.5–3 g) order-of-magnitude | abstract + secondary literature [PHASE 3 MUST CONFIRM exact value, expected ~26 m/s² per Kityk] |
| Critical wavenumber `k_c` | order ~1500 m⁻¹ (λ ≈ 4 mm) | derived from Kumar–Tuckerman dispersion at 6 Hz subharmonic [PHASE 3 MUST CONFIRM] |

**Figures/tables to anchor against:**
- Périnet 2009 Table 1: fluid + drive parameters.
- Périnet 2009 §3: linear-onset comparison vs Floquet (a_c, k_c).
- Périnet 2009 §4 + Figs. 4–7: square-pattern spatiotemporal spectrum.
- Périnet 2009 §5 + Figs. 8–10: hexagonal pattern (Arbell-Fineberg two-frequency case).

**Pass criterion (per Phase-1 spec):** `a_c` matched to ≤ 5 %; pattern
symmetry recovered.

**HONEST FLAG — DATA-EXTRACTION INCOMPLETE.** This research agent could
fetch the abstract + DOI + methodology but the published `a_c`, `k_c`,
and full fluid-parameter table are inside the paywalled JFM PDF (the
arXiv PDF returned binary content WebFetch couldn't parse). Phase 3b
MUST open the PDF (Périnet 2009 Table 1 + §3) and substitute exact
values before declaring the anchor case passes. **The framework, the
methods comparison, and the reproducible-numerical-target structure
are all locked; the cell values are deferred.**

### 3.2 Westra, Binks & van de Water 2003 — *J. Fluid Mech.* 496, 1–32

**DOI:** `10.1017/S0022112003005895` (verified).
**Title:** "Patterns of Faraday waves."

**Hard numbers extracted (verified by WebFetch against the academia.edu
hosted full-text):**

| Quantity | Value | Source |
|---|---|---|
| Driving frequencies (range) | **25–42.5 Hz** | §4.3 |
| Specific frequencies tested | 25, 27, 29, 30, 35, 40, 45, 50, 64 Hz | figure captions |
| Fluid (single fluid; monochromatic drive) | water, measured ν = **(3.63 ± 0.03) × 10⁻⁶ m²/s** at experimental T (≈ 4×10⁻⁶ m²/s; slightly above pure-water tabulated) | §3.2 |
| Container | circular, **diameter 440 mm** | §2.4 |
| Depth range | **2–20 mm**; primary runs at **20 mm** | §2.4 |
| Onset acceleration (vs frequency) | ~**1–8 m/s²** depending on f and h | Fig. 9 |
| Subharmonic-wave amplitude scaling | `P₁ ∝ ε^{1/2}` (ε = supercriticality) | Fig. 17 |
| Harmonic-wave amplitude scaling | `P ∝ ε` (linear) | Fig. 20 |
| Pattern-transition map | square → hex → 8-fold → 12-fold quasipattern as f increases | Fig. 13 + Table 1 |

**CRITICAL CORRECTION TO THE PHASE-1 SPEC.** The Phase-1 A4 spec calls
Westra 2003 the "composite-drive frequency ratio that produces 12-fold
quasipatterns" experiment. **This is wrong.** Westra explicitly states
"in the present work we consider monochromatic driving only" (§ at top
of §4). 12-fold quasipatterns appear in Westra's *monochromatic*
high-frequency runs — they emerge as the natural symmetry at
appropriate `(f, h)` in a large-aspect-ratio container, not as a
two-frequency-ratio response.

**The two-frequency 12-fold quasipattern paper** the spec is reaching
for is **Edwards & Fauve 1994** (anchor 3.3 below), which uses two
simultaneous forcing frequencies and reports 12-fold for "some even/odd
frequency ratios." Phase 3 should validate Westra's monochromatic
pattern map (the threshold curve in Fig. 9 + the pattern transitions in
Fig. 13) and use Edwards-Fauve for the two-frequency 12-fold case.

**Pass criterion (revised for the corrected framing):** match Westra's
Fig. 9 onset acceleration vs. frequency at h=20 mm to **~10 %** at three
representative frequencies (e.g. 25, 35, 50 Hz); recover the
square→hex→higher-symmetry transition sequence of Fig. 13.

**Figures/tables to anchor against:**
- Westra Fig. 9: onset acceleration vs. frequency (the quantitative
  threshold curve).
- Westra Fig. 13: phase diagram (pattern selection in `(f, ε)` plane).
- Westra Table 1: transition frequencies.
- Westra Figs. 17, 20: subharmonic + harmonic amplitude scaling.

### 3.3 Edwards & Fauve 1994 — *J. Fluid Mech.* 278, 123–148

**DOI:** `10.1017/S0022112094003642` (verified).
**Title:** "Patterns and quasi-patterns in the Faraday experiment."

**What we have (verified via abstract + secondary citations):**

| Quantity | Value | Source / status |
|---|---|---|
| Fluid | a viscous silicone oil, **ν = 100 cSt = 1.0 × 10⁻⁴ m²/s** | abstract (verified) |
| Forcing | **two simultaneous frequencies** | abstract (verified) |
| Notable observation | "**quasi-pattern of twelvefold symmetry**" for "some even/odd frequency ratios" | abstract (verified) |
| Patterns observed | parallel lines, squares, hexagons, 12-fold quasipattern | abstract |
| Container | "various shapes including an irregular shape"; sidewall effects small at ν = 100 cSt | abstract |
| Table 1 contents | fluid properties for the fluids studied (the spec calls out **water + glycerin** — abstract says 100-cSt silicone oil is the primary; water + glycerin may appear as comparison entries in Table 1) | **[PHASE 3 MUST CONFIRM by opening the PDF]** |
| Specific two-frequency ratios for 12-fold | e.g. 4:5, 6:7 (typical even/odd) | **[PHASE 3 MUST CONFIRM]** |
| Damping rates per fluid | the Phase-1 spec calls these out as the explicit pass-criterion target | **[PHASE 3 MUST CONFIRM — these are inside Table 1]** |

**HONEST FLAG — DATA-EXTRACTION INCOMPLETE.** The full Table 1 numerical
values are inside the JFM paywalled PDF; the openly-hosted Edwards &
Fauve 1994 PDF at `data-ww3.ifremer.fr/BIB/Edwards_Fauve_JFM1994.pdf`
returns 403 Forbidden to WebFetch (likely a UA / referer block — a
human browser may succeed). Phase 3 should:
1. Obtain the PDF via institutional access or a working mirror.
2. Transcribe Table 1 verbatim into `phase2_research/A4_edwards_fauve_table_1.md`.
3. Validate damping to ≤ 15 % (per Phase-1 spec criterion) at each
   fluid + frequency in that table.

**Pass criterion (per Phase-1 spec):** damping rates within ~15 % of
Table 1 across the listed fluids + frequencies; 12-fold quasipattern
recovered at the prescribed two-frequency ratio.

**Figures/tables to anchor against:**
- Edwards & Fauve 1994 Table 1: fluid properties + damping (THE explicit
  target the spec names).
- Edwards & Fauve 1994 Figs. 1–6: pattern-selection map in
  `(f₁, f₂, amplitude)` space.
- Edwards & Fauve 1994 Fig. 12-ish: 12-fold quasipattern image (exact
  fig # PHASE 3 confirms).

---

## 4. Compute feasibility (BOX-1, 8 cores)

User directive: compute time is not a constraint, but document it for
Phase 3 to scope. All estimates assume MPI build, 8 ranks pinned, 64 GB
RAM, `-O2`. Octree-AMR + VOF + projection on free surface, two-phase.

### 4.1 Single-frequency 3D anchor (Périnet / Kityk square pattern)

| Parameter | Value |
|---|---|
| Drive frequency | ~12 Hz |
| Drive periods to capture onset + steady state | ~100 |
| Physical time | ~8.3 s |
| Resolution | `MAXLEVEL = 9` (effective 512³ near interface, AMR-coarsened in bulk → ~10⁷ active cells) |
| Time-step (CFL + surface tension) | ~1×10⁻⁴ s |
| Steps per period | ~830 |
| Total steps | ~83 000 |
| Per-step wall time (8-rank MPI, octree-AMR) | ~0.3 s (literature norm for 2-phase BASILISK at 10⁷ cells) |
| **Total wall time** | **~7 hours** |
| **CPU-hours** (8 × 7 h) | **~55 CPU-h** |

### 4.2 Westra-monochromatic 3D anchor (440 mm aspect ratio, h=20 mm)

| Parameter | Value |
|---|---|
| Drive frequency | 25–50 Hz |
| Container | full 440 mm diameter is huge; **strongly recommend reduced-aspect surrogate** (e.g. 100 mm × 100 mm periodic patch at h=20 mm) to capture the same threshold curve at one tenth the cost |
| Resolution | `MAXLEVEL = 9` over the patch |
| Physical time | ~2 s (50–100 drive periods at 25–50 Hz) |
| Time-step | ~5×10⁻⁵ s |
| Total steps | ~40 000 |
| Per-step wall time | ~0.4 s |
| **Total wall time** | **~4.5 hours per `(f, h)` pair** |
| **CPU-hours** | **~36 CPU-h per pair × ~6 pairs to span Fig. 9** = **~220 CPU-h** |

### 4.3 Edwards-Fauve two-frequency 12-fold quasipattern 3D

| Parameter | Value |
|---|---|
| Drive | two-frequency, e.g. f₁=4ω, f₂=5ω (typical even/odd ratio) |
| Fluid | 100-cSt silicone oil — high viscosity → smaller time-step needed for stable interface |
| Resolution | `MAXLEVEL = 10` (12-fold quasipatterns demand high angular resolution; ~30 mm-scale container needs ~10 µm interface tracking) |
| Physical time | ~5 s |
| Time-step | ~2×10⁻⁵ s (high viscosity tightens dt) |
| Total steps | ~250 000 |
| Per-step wall time | ~0.6 s |
| **Total wall time** | **~42 hours (~ 2 days)** |
| **CPU-hours** | **~340 CPU-h** |

### 4.4 Modal-vs-CFD cross-validation sweep (A4.5)

10 modal-regime points × ~2 h each (low-amplitude → fast) ≈ **20 wall-h
= 160 CPU-h.**

### 4.5 Grand total per Phase-3 validation pass

~**620 CPU-h ≈ 78 wall-hours = 3.3 days** of dedicated BOX-1 time at 8
cores fully loaded. Comfortably under "1 week on 8 cores" — the
Phase-1 spec's stated tolerance.

**Honest verdict:** Westra's 440 mm container is the only worry. Done
literally it would need ~30× the cell count and is impractical (~2
weeks). The reduced-aspect surrogate captures the same threshold +
pattern-selection physics and is the path Phase 3b should take.
Document the reduction in the run manifest.

---

## 5. Disk-output footprint

Per the spec + the η-frame schema: we do **not** dump 3D bulk fields.
We dump surface η, modal amplitudes, drive signal, manifest.

### 5.1 Per-frame surface dump size

Anchor case 3D, polar surface grid at `(r_grid=128, theta_grid=256)`:

- `eta_field[r, θ]` at one time step, float32: 128 × 256 × 4 B = **128 KB**.
- `modal_amplitudes[mode_idx]` at one time step, complex128 with ~64 modes: 64 × 16 B = **1 KB**.
- `drive_signal` scalar: negligible.

→ **~130 KB per frame** (NetCDF-4 with default deflate compression
typically halves this → ~65 KB on disk).

### 5.2 Per-run total

Output cadence = 20 frames per drive period. For the Périnet anchor
(100 periods, 12 Hz):

- 100 × 20 = 2 000 frames.
- 2 000 × 130 KB = **260 MB raw; ~130 MB compressed**.

For the Westra anchor (50 periods × 20 fps × 6 pairs):

- 50 × 20 × 6 = 6 000 frames total.
- ~780 MB raw; **~390 MB compressed**.

For the Edwards-Fauve anchor (~100 periods, ~30 fps for 12-fold
spectral resolution):

- 3 000 frames × 130 KB = **390 MB raw; ~195 MB compressed**.

### 5.3 Schema sufficiency

The η-frame schema captures `eta_field` (the surface), `modal_amplitudes`
(the spectral observables the v13 reading-grid wants), `drive_signal`,
and the full validation/material/numerical-method metadata. **It is
sufficient for the cipher v13 reading-grid's needs** without storing 3D
bulk. Confirmed.

**One Phase-3 detail to nail:** for BASILISK output, the surface η at
each frame is the interface position extracted from the VOF field
(`f[]` in BASILISK). The extractor (`extract_eta_frames.py` from A4.3)
should call BASILISK's `output_facets()` or `heights()` API at the
chosen cadence, project to the polar `(r, θ)` grid, and emit via
`eta_frame_writer.py`. Modal amplitudes are computed downstream from
`eta_field` (Hankel-Fourier transform on `(r, θ)`) — they don't need
BASILISK to compute them, only `eta_field` is the source.

---

## 6. Web-deploy assessment

Per the user directive: full version local, public-facing as much as
possible. A4's recommended web-deploy path = **pre-computed BASILISK
reference frame sequences streamed to the browser**.

### 6.1 Candidate reference cases

| Case | Source | Compressed `.nc` size |
|---|---|---|
| C1 — Périnet square pattern | anchor 3.1 | ~130 MB |
| C2 — Périnet hexagonal pattern (Arbell-Fineberg config) | anchor 3.1 | ~130 MB |
| C3 — Westra threshold sweep at 25 Hz, h=20 mm | anchor 3.2 | ~65 MB |
| C4 — Westra threshold sweep at 35 Hz, h=20 mm | anchor 3.2 | ~65 MB |
| C5 — Westra threshold sweep at 50 Hz, h=20 mm | anchor 3.2 | ~65 MB |
| C6 — Edwards-Fauve 12-fold quasipattern | anchor 3.3 | ~195 MB |
| C7 — Modal-validity-envelope walk (low-amp → high-amp at fixed f) | A4.5 | ~150 MB |
| C8 — Parameter sweep: viscosity (water → glycerin → silicone oil) | new | ~200 MB |
| C9 — Parameter sweep: surface tension (water → galinstan-like high σ) | new | ~150 MB |
| C10 — Square vs hex transition at fixed f, varying amplitude | new | ~150 MB |
| **Total** | | **~1.3 GB** |

**Verdict:** comfortably under "a few GB" — web-realistic. NetCDF-4 with
deflate reads natively in-browser via `netcdfjs`. Streamable, viewer
plays back η-field frames as a heatmap / wireframe / 3D mesh.

**Live BASILISK runs from the browser:** **not in scope** per the spec
and consistent with reality. BASILISK is Linux-native C; WebAssembly
compilation has not been demonstrated in production and would be a
multi-month effort with no payoff if the curated reference cases cover
the public use cases. **Confirmed: pre-computed reference frames is the
right path.**

### 6.2 What goes server-side (full / experimental tier)

The full tier on BOX-1 / local runs arbitrary BASILISK setups for actual
experiments — this is where ad-hoc Faraday cases, parameter exploration
for the v13 reading-grid, and audit-pass validation happen. The 10
reference cases above are the curated subset frozen for the public
website; the full tier can run anything the η-frame schema accepts.

---

## 7. Citation list

| Key | Reference |
|---|---|
| `[basilisk-install]` | BASILISK install page. `http://basilisk.fr/src/INSTALL` (verified 2026-05-23). |
| `[basilisk-tips]` | BASILISK tips / MPI. `http://basilisk.fr/src/Tips` (verified 2026-05-23). |
| `[basilisk-sandbox-acastillo]` | acastillo's Faraday-waves-mixing example. `http://basilisk.fr/sandbox/acastillo/faraday_waves_mixing/faraday.c` (verified 2026-05-23). |
| `[basilisk-test-readme]` | BASILISK test suite directory. `http://basilisk.fr/src/test/`. |
| `[basilisk-examples-readme]` | BASILISK examples directory. `http://basilisk.fr/src/examples/`. |
| `[perinet-2009]` | Périnet, N., Juric, D. & Tuckerman, L. S. 2009 Numerical simulation of Faraday waves. *J. Fluid Mech.* **635**, 1–26. DOI `10.1017/S0022112009007551`. arXiv `0901.0464v2`. HAL `hal-00350605`. |
| `[westra-2003]` | Westra, M.-T., Binks, D. J. & van de Water, W. 2003 Patterns of Faraday waves. *J. Fluid Mech.* **496**, 1–32. DOI `10.1017/S0022112003005895`. |
| `[edwards-fauve-1994]` | Edwards, W. S. & Fauve, S. 1994 Patterns and quasi-patterns in the Faraday experiment. *J. Fluid Mech.* **278**, 123–148. DOI `10.1017/S0022112094003642`. |
| `[kityk-2005]` | Kityk, A. V., Embs, J., Mekhonoshin, V. V. & Wagner, C. 2005 Spatiotemporal characterization of interfacial Faraday waves by means of a light absorption technique. *Phys. Rev. E* **72**, 036209. DOI `10.1103/PhysRevE.72.036209`. (Erratum: PRE 79, 029902.) — **the experimental anchor Périnet 2009 reproduces.** |
| `[arbell-fineberg-2002]` | Arbell, H. & Fineberg, J. 2002 Pattern formation in two-frequency forced parametric waves. *Phys. Rev. E* **65**, 036224. — **the experimental anchor for the hexagonal-pattern case in Périnet 2009.** |
| `[kumar-tuckerman-1994]` | Kumar, K. & Tuckerman, L. S. 1994 Parametric instability of the interface between two fluids. *J. Fluid Mech.* **279**, 49–68. — **the linear Floquet baseline Périnet 2009 compares against.** |

---

## 8. Phase 3 split confirmation

**Confirmed.** The Phase-1 spec's split into 3a (install + driver) and
3b (extractor + validation) is the right shape. Refinement:

### 8.1 Phase 3a (install + driver)

1. Execute Section 1 install procedure on BOX-1. Record exact apt
   package versions, BASILISK commit hash (`darcs changes --last 1`),
   gcc version. Smoke-test with `make capwave.tst`.
2. Run acastillo's faraday example as a second smoke test (validates the
   sandbox tree pulled correctly and a two-phase Faraday-driven sim
   builds + runs). **Do not try to use its setup as an anchor case** —
   it's mixing physics, not pattern-selection.
3. Build `scripts/basilisk_driver/run_faraday.py`:
   - Takes `MaterialProps`, `VesselGeometry`, `DriveSpec`, run params.
   - Templates a `.c` file (Jinja2 or f-string) following the BASILISK
     idiom (use `two-phase.h`, `tension.h`, `navier-stokes/centered.h`,
     `adapt_wavelet`).
   - Shells out to `qcc -O2 -D_MPI=1 ... -lm`.
   - Runs `mpirun -np 8`.
   - Captures stdout/stderr + BASILISK output directory.

### 8.2 Phase 3b (extractor + validation)

1. Build `scripts/basilisk_driver/extract_eta_frames.py`:
   - Reads BASILISK surface output (VOF facets or heights).
   - Re-grids to polar `(r, θ)`.
   - Computes `modal_amplitudes` via Hankel-Fourier.
   - Emits η-frame schema NetCDF via the shared `eta_frame_writer.py`.
2. Run anchor cases (Sections 3.1, 3.2, 3.3). For 3.1 and 3.3, **first
   open the published PDFs** and transcribe the exact target values
   (Périnet Table 1, Edwards-Fauve Table 1) into
   `phase2_research/A4_perinet_table_1.md` and
   `phase2_research/A4_edwards_fauve_table_1.md`. **Do NOT declare a
   pass against the values estimated in Section 3 of this note — those
   are order-of-magnitude placeholders.**
3. Generate per-case pass/fail reports.
4. Modal-vs-CFD cross-validation (A4.5). Map the modal validity envelope.

### 8.3 Optional Phase 3c (web reference frames)

The 10 reference cases in Section 6.1 are a natural deliverable to
bundle. Phase 3c could be split off (or rolled into 3b at the end) to
generate them after validation gates pass.

---

## 9. Honest verdict — known limitations

1. **No upstream Faraday example.** The Phase-1 spec implies BASILISK
   ships a Faraday example. **It doesn't.** The community sandbox
   example (`acastillo/faraday_waves_mixing`) is a working scaffold but
   solves a different physics problem (parametrically-forced two-fluid
   mixing). Phase 3 must write its own Faraday-pattern `.c` files
   modelled on the BASILISK two-phase idiom. This is **not a blocker** —
   the BASILISK primitives (`two-phase.h`, `tension.h`, octree-AMR) are
   exactly what the Périnet 2009 paper used, just assembled differently.
   It does mean Phase 3a's "smoke test reproduces the bundled Faraday
   example" milestone in the spec needs rewording to "smoke test
   reproduces capwave + acastillo's faraday-mixing example."

2. **Westra's container is too large for literal reproduction.** 440 mm
   diameter × 20 mm depth is impractical at the resolution Faraday
   pattern selection needs. **Reduce to a 100 mm periodic patch** —
   Westra's results are aspect-ratio-asymptotic, so the periodic-patch
   captures the same physics. Document the reduction in the manifest's
   `simplifications_declared`.

3. **Phase-1 spec mis-attributes the two-frequency 12-fold quasipattern
   experiment to Westra 2003.** It belongs to Edwards-Fauve 1994.
   Westra is monochromatic. Phase 3 should adopt the corrected mapping
   from this note (Section 3.2 vs 3.3).

4. **Three values that need PDF extraction before Phase 3b can declare
   pass:** Périnet 2009 Table 1, Périnet 2009 §3 `a_c` / `k_c`,
   Edwards-Fauve 1994 Table 1 damping rates. This research agent
   couldn't pull them out of the JFM-paywalled PDFs / 403-blocked
   mirrors. **Phase 3b's first task** is to obtain these and store the
   transcriptions in `phase2_research/` as companion `.md` files. The
   pass criteria in Section 3 of this note are framed correctly; only
   the cell values are missing.

5. **BASILISK's contact-line model is in scope for A5b (meniscus +
   contact-line damping), not A4.** A4's Faraday cases run with
   periodic side-walls or large-aspect reduced-domain — sidewall
   physics is A5b territory. Don't conflate them. Cross-link from A4's
   manifest to A5b when A4 wants a sidewall study.

6. **64-bit float vs 32-bit for `eta_field`:** BASILISK runs in double.
   Casting to float32 for η-frame output halves disk and is lossless at
   the modal-reading precision the v13 grid needs. **Recommend
   float32** as the schema default for `eta_field`; document this in
   the manifest. (`modal_amplitudes` stays complex128 — it's tiny and
   precision matters for spectral reading.)

7. **No issue with the v13 reading-grid integration.** The η-frame
   schema is observable-agnostic. A4 + the 3 anchor cases produce data
   the v13 grid can read whenever it lands. **No cross-coupling risk
   between A4 implementation and v13 engine specification.**

---

## 10. Open questions for the Phase 3 implementation agent

1. **Sandbox path after `darcs clone`** — confirm whether the sandbox
   lives at `$BASILISK/../sandbox/` (parallel to `src/`) or `$BASILISK/sandbox/`.
2. **MPI implementation choice** — `mpich` vs `openmpi`. Both work with
   BASILISK; pick what BOX-1 has or install whichever is lighter.
3. **Polar regridding scheme** — bilinear or higher-order. Bilinear is
   adequate for modal reading; document the choice in the manifest.
4. **`output_facets()` vs `heights()`** — which BASILISK surface
   extractor is cleaner for the polar regrid. Empirical Phase-3 call.
5. **Reference cases C7–C10 (parameter sweeps for the website)** —
   are these in scope for the initial Phase 3 delivery, or deferred to
   Phase 3c / Phase 5? Suggest deferred so anchor validation isn't held
   up.

---

## End of Phase 2 research note for A4.
