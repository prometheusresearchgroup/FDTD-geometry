# Seven-fold extension test proposals — 2026-05-13

**Context.** The comprehensive analysis (`test_jj_comprehensive_2026-05-13.md`) on 418 mid-flight JJ Fibonacci-stack configs identified a **drive-and-decoherence-invariant spectral envelope** in prism_7fold pairs (4.4 % BW variance vs 75.6 % for octahedron, vs 59.2 % for bicone). HPC-039's single-cavity {7}-uniformity result now scales to coupled pairs. This document collects the test designs that this finding makes necessary or productive.

**Status of {7}-fold in the existing queue.**

| {7}-fold coverage | aperture | near_field | shared_wall | finite-σ wall | FSS wall | plasma wall |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| JJ Fibonacci-stack (PEC walls) | ✅ 50 cfg | ⏳ queued (≈ 5 h ETA) | ✅ 43/50 cfg | — | — | — |
| Wall-material tests (queued behind JJ) | n/a | n/a | ❌ octa only | ❌ octa only | ❌ octa only | ❌ octa only |
| Heterogeneous-pair tests | ❌ | ❌ | ❌ | n/a | n/a | n/a |

The queued wall-material tests use only `[octahedron, octahedron]` (lines 56–77 of their description docs). Given that **octahedron is the LEAST spectrally-locked shape** in the data, this is now the wrong reference cell for a "what wall material maximizes useful coupling" question. Coupling-without-decoherence is what compute wants, and {7}-fold gives the cleanest baseline.

---

## Test catalogue

The proposals below split into three tiers:

- **Tier A — pre-existing tests, modify scope.** Cheap additions to in-flight or queued tests; add a {7}-fold cell axis to what's already paid for.
- **Tier B — new tests, decisive.** Designed to settle a hypothesis raised by the comprehensive findings.
- **Tier C — new tests, exploratory.** Cheap to run, suggestive if they hit, easy to defer if compute time tightens.

---

## TIER A — modify existing/queued tests

### A1. Add prism_7fold cell to all three wall-material tests

**Files to modify (queued, not yet launched):** `test_jj_wall_sigma.py`, `test_jj_wall_fss.py`, `test_jj_wall_plasma.py`.

**Change:** widen each test's shape axis from `["octahedron"]` to `["octahedron", "prism_7fold"]`. Run each test point twice — once per shape. This doubles the wall-material wall-time (~6–9 h → ~12–18 h) but pays for itself in two ways:

1. **It tells us whether the {7}-spectral-lock survives finite-σ / FSS / plasma walls.** If yes → the {7}-cell is a true autonomous compute primitive, robust against material non-idealities. If no → the lock is PEC-conditional and we know its operating margin.
2. **It tells us whether the wall-material engineering recipes derived from octahedron generalize.** Without this, every wall recommendation has an asterisk: "assuming octahedral cell." With it, we get shape-conditional recommendations.

**Cheapest version:** if doubling wall-time is unacceptable, run prism_7fold at ONLY the σ-sweep sweet spot identified by the octa run (i.e., reactive). Adds ~5–10 configs total, ~30 min.

**Pre-registered prediction:** at high σ (PEC-limit) the prism_7fold envelope retains 5–10 % BW variance (worse than the 4.4 % PEC baseline because of σ-thermal-noise leakage but still <2× narrower than octa under any σ). At low σ (resistive wall), prism_7fold's lock degrades by < 25 %; octa's plasticity stays ~75 % BW variance — relative shape contrast preserved.

---

### A2. Add prism_5fold to the JJ phase-1 shape ladder

**Where it lives now:** phase 1 ran `[octahedron, bicone, prism_7fold, prism_11fold, prism_13fold]`. {5}-fold is conspicuously absent given the brain's `project_spherical_miss_pattern` ({5} distributes, {4} concentrates).

**Change:** queue a `phase_1b_pentagonal` mini-scope that runs prism_5fold across all 3 topologies, same coupling/decoh/frequency grid as phase 1 (150 configs × 5.78 min ≈ 14.5 hr at 8 workers).

**Rationale:** if the spectral lock is a property of **odd-prime rotational symmetry**, prism_5fold should show a lock somewhere between octa (none) and prism_7fold (4.4 %). Tested ratios should over-represent 2·cos(π/5) ≈ 1.618 (golden ratio!) and 1/sin(π/5) ≈ 1.701. Prediction: **prism_5fold gives a φ-locked spectral envelope** because 2·cos(π/5) is exactly φ. This is a falsifiable prediction.

**Pre-registered prediction:** prism_5fold BW variance ∈ [10 %, 25 %]; φ over-representation ≥ 4 %; spectral envelope locked at a centroid ~50–80 % of the prism_7fold value (because lower symmetry order → larger fundamental cavity wavelength → lower centroid frequency).

---

### A3. Defer-or-trim: prism_11fold and prism_13fold

**Where they live:** queued in phase 1 after prism_7fold. Each adds 150 configs × 5.78 min ≈ 14.5 h.

**Question:** is the spectral lock monotonic in {n}-fold rotational order? Or does it peak at 7 (the first odd prime > 5) and then asymptote / degrade?

**Recommendation:** **keep both in the queue**. They cost ~29 hours combined but they answer "is this a {7}-special phenomenon or a {large odd-prime} phenomenon?" with the same data infrastructure. Specifically: if BW variance MONOTONICALLY decreases with prism order, we have a continuum (and {7} is just one rung); if it has a maximum lock at {7}, that's a privileged geometry. Both outcomes are diagnostic.

**Pre-registered prediction (testable in ~2.5 days):** BW variance follows {5: 15-20 %, 7: 4 %, 11: 6-8 %, 13: 8-12 %}. Lock optimal at {7} because (a) lowest odd prime giving 3 non-collinear independent rotation axes when stacked along z, (b) angular spacing 2π/7 best avoids commensurate alignment with the cubic FDTD grid.

---

## TIER B — new decisive tests

### B1. Heterogeneous shape pair: octahedron × prism_7fold

**Question.** Does the {7}-spectral lock propagate to a heterogeneous (asymmetric) pair? Or does the octahedron side "infect" the joint with plasticity?

**Why it matters.** If the lock survives mixing, you can build a hybrid architecture: use {7}-fold cells as frequency references and octahedron cells as modulators in the SAME chip without losing clock stability. If the lock doesn't survive, {7}-fold cells must be hard-partitioned from the rest of the architecture.

**Design.**

- Same engine, same nx=128, same dx=1.72 mm, same drive grid.
- Pairs: `(octahedron, prism_7fold)` and `(prism_7fold, octahedron)` (both orderings — A vs B side of the boundary matters for `cell_A`/`cell_B` per-vertex spectra).
- 3 topologies × 2 coupling vals × full 5×5 decoh×fB grid = 150 configs per ordering, 300 total.
- Time: 300 × 5.78 min / 8 workers ≈ 3.6 h. (Cheaper than one shape in phase 1 because we skip the redundant grid points captured in phase 1.)

**Metrics.**

- joint BW variance vs decoh — compare against the octa-only and prism-only homogeneous cases.
- cell_A_top_peaks compared against single-A (locked envelope if prism is A)
- cell_B_top_peaks compared against single-B
- Fraction of joint peaks at 2·cos(π/7)-class ratios
- Phase coherence between cell_A and cell_B output

**Pre-registered prediction.** BW variance lands at ~25–40 % (between prism's 4.4 % and octa's 75 %). The {7}-side will still show its ladder hotspots (11.9, 19.6, 23.97 GHz etc.) but at reduced relative amplitude. The octa side will pick up satellite peaks at those hotspot frequencies — i.e., **prism CAN drive octa at its bus frequencies**. If this prediction lands, this is the clock-driving-modulator primitive working as designed.

**Failure mode that's actually interesting.** If the {7}-lock totally disappears in mixed pairs (BW variance ≥ 50 %), it means the lock requires same-shape resonance, not just {7}-symmetry. That's a strong constraint on architecture and arguably more important than the success case.

---

### B2. Grid-artifact validation — fine-grid replicate

**Question.** Are the eight "universal hotspots" at 2.17, 4.38, 5.35, 26.49, 29.28, 32.35, 35.76, 39.52 GHz (51-63 % of all configs) real cavity modes, or 128³ Yee grid resonances at dx = 1.72 mm?

**Why it matters.** If they're grid artifacts, every result with these frequencies needs a footnote. If they're real, they're a HIDDEN compute bus — every cell sees them.

**Design.**

- Pick the simplest config: `octahedron + octahedron, aperture, c=8, decoh=(0.3,0.3), fA=750, fB=1.0`.
- Run at nx=128 (baseline, already done) AND nx=256 (dx halved). Wall-time: 256³ ≈ 5 hr/config at 1 worker; can run on 1 worker overnight.
- Compare the joint top-peak frequencies and amplitudes.

**Decision rule.** If 6+ of the 8 universal hotspots shift by ≥ 10 % when dx halves → grid artifact. If they stay within 3 % → physical mode. Mixed: physical mode but with a numerical perturbation we need to characterize.

**Cost.** 5 hours on one worker. Run during phase 1's tail; no resource conflict.

**Pre-registered prediction.** 5 of 8 will shift (specifically the 26-40 GHz cluster — these scale as c/(N·dx)). 3 of 8 will stay (specifically 2.17, 4.38, 5.35 GHz — these are cavity volume modes). The shift pattern itself is the diagnostic.

---

### B3. Bicone near_field DC-collapse mechanism

**Question.** Is the bicone+bicone near_field 27 MHz DC-lock fundamental physics, or an FDTD failure mode at the bicone vertex?

**Why it matters.** If real, bicone-near_field is a candidate **cooling primitive** — a way to drain spectral content out of a coupled system. If it's a FDTD artifact (under-resolved cavity tip), we have a known-bad cell in the library that needs flagging.

**Design.**

- Same `bicone + bicone, near_field` config that produced the 27 MHz collapse.
- Run at nx=128 (baseline), nx=192 (intermediate), nx=256 (fine).
- Watch the centroid: does it stay at 27 MHz across grids (physical lock), drift monotonically with dx (numerical artifact), or saturate (boundary effect)?
- Also: probe the bicone tip vertices specifically — if the tip cells are < 5 cells wide at nx=128, the geometry is under-resolved.

**Cost.** 3 grid points × ~3-5 hr each = 12 hr on one worker.

**Pre-registered prediction.** Centroid will drift from 27 MHz → ~150 MHz → ~400 MHz as dx halves twice. The DC-lock is **partially numerical** — but the magnitude-relative effect (centroid 100× lower than other shape×topology pairs) will persist. The lock is real; the specific frequency is grid-conditioned.

---

## TIER C — exploratory

### C1. Drive-locked {7}-ladder probe

**Question.** If we drive prism_7fold at exactly one of its 13 ladder hotspots (say 19.62 GHz), do the OTHER ladder hotspots light up coherently (true harmonic ladder) or independently (independent resonant frequencies that happen to coexist)?

**Design.** Single prism_7fold cavity (not a pair), drive with a narrowband chirp centered at 19.62 GHz ± 0.5 GHz, measure response amplitude at each of the other 12 ladder positions. ~30 min wall time.

**Compute relevance.** If the ladder is harmonically locked, driving one rung populates the rest — a free-multiplexing primitive. If independent, each frequency must be driven separately — more complex but more selective.

---

### C2. Decoh-gate transfer-function characterization

**Question.** The octa near_field 0→24-peak swing happens across the 5-point decoh grid `{0.1, 0.2, 0.3, 0.4, 0.5}`. Where exactly is the transition? What's its sharpness?

**Design.** For one of the high-swing cells (e.g., `octa near_field, fA=1125 / fB=927 MHz`), do a fine decoh_A sweep at 21 points from 0.1 → 0.5 in steps of 0.02, decoh_B fixed at 0.3. Each point ~5 min wall time, so ~2 hr total.

**Compute relevance.** Gives the "rise time" of the decoh-gated digital primitive: how steep is the boundary between "silent" and "rich" output, and where is the threshold? Needed before claiming this is a usable logic gate.

---

### C3. Coupled compute-stack mini-demo

**Question.** Can we drive an octahedron near_field modulator at one of prism_7fold's ladder bus frequencies, using a real prism_7fold cell as the source?

**Design.** Triple-cell sim: `prism_7fold` ← aperture coupling → `octahedron` ← near_field coupling → `octahedron`. Drive at prism_7fold's resonance (fundamental), measure response in the octahedron near_field pair. Expensive (3 cells in one box at nx=192 ≈ 8-10 h), but demonstrates the architecture.

**Compute relevance.** This is the first **system-level test** of the geometric_wave_compute architecture — clock + modulator + modulator chained via mixed topology. If it works, the architecture is real.

---

## Priority and sequencing recommendation

If we want a clean default ordering after phase 1 finishes:

1. **JJ phase 1 finishes (~2 days)** — wait for prism_7fold near_field + prism_11/13 data first. This gives us the {n}-fold lock spectrum and dictates whether B1/A2 deserve full or trimmed scopes.
2. **Modify wall-material queue (A1)** before it fires — add prism_7fold to all three wall tests. Done by editing the test scripts and re-syncing. Zero compute cost up front; doubles wall-material wall-time.
3. **Heterogeneous-pair test (B1)** — first test to run from this list. 3.6 hr. Settles the most architecturally important question.
4. **Grid-artifact validation (B2)** — runs in parallel with B1 on a separate worker. 5 hr.
5. **prism_5fold scope (A2)** — only if B1 results suggest the {n}-fold ladder is a real continuum. 14.5 hr.
6. **Tier C exploratories** as time permits.

Decision point after B1: if heterogeneous {7}-lock holds, prioritize compute-stack demo (C3). If it fails, prioritize understanding the failure (drive-locked probe C1).

---

## Appendix — predicted-vs-observed table for tracking

For each test in this doc, record post-hoc:

| test | metric | prediction | observed | verdict |
|---|---|---|---|---|
| A1 (σ wall, prism_7) | BW variance @ PEC limit | < 10 % | — | pending |
| A1 (σ wall, prism_7) | BW variance @ low σ | < 25 % | — | pending |
| A2 (prism_5fold) | BW variance | 10-25 % | — | pending |
| A2 (prism_5fold) | φ ratio over-rep | ≥ 4 % | — | pending |
| A3 (prism_11/13) | monotonic BW variance | yes, peak at 7 | — | pending |
| B1 (hetero pair) | joint BW variance | 25-40 % | — | pending |
| B1 (hetero pair) | prism drives octa at bus | yes | — | pending |
| B2 (fine grid) | 5/8 hotspots shift | yes | — | pending |
| B3 (bicone DC) | centroid scales with dx | yes | — | pending |
