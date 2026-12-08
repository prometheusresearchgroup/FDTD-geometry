# Photon Consumption Geometry — Findings

**Date:** 2026-05-14
**Source curiosity:** `interesting_lookup.txt` lines 36-38
**Cross-link:** photon-harvest thread (separate agent) handles energy *extraction*; this doc is scoped to *trap geometry* (zero-reflection, total internal absorption).
**Honesty caveat:** "100% capture" is the user's target. Nothing in our framework provably reaches 100%; we can argue for asymptotically high Q with mechanism, but lossless absorption requires both geometry AND material dissipation. Where we're speculating vs measuring, we say so.

---

## Question

What geometry consumes a photon — i.e. forces the field into an internal maze such that nothing bounces back out, and 100% is captured?

This is structurally distinct from photon *harvesting* (extraction), and distinct from photon *concentration* (HPC-027/028's 3428× bicone — that's amplification at a focus, not capture, see `project_hpc027_028_patent_data.md`).

---

## Geometric mechanisms for total photon trapping (from memory + GWC data)

### 1. Labyrinthine internal cavities (bicone DC-collapse as data point)

Our strongest empirical hit is the bicone × bicone near_field configuration:
- median centroid **27 MHz** (100× lower than any other shape×topology cell)
- median peak count **1**, median entropy **0.88 bits**, bandwidth **0.58 GHz**
- All neighboring topologies (aperture, shared_wall) are spectrally rich (13.5–14 peaks, 8–9 GHz bandwidth)

Source: `tests/test_jj_comprehensive_2026-05-13.md` §1, and memory `project_bicone_near_field_dc_collapse.md`.

The geometry didn't change between near_field and shared_wall — only the *topology* (the coupling channel). Topology drained the spectral content into the low-frequency mode. From a "consume the photon" viewpoint, this IS field-content disappearing from the spectrum and locking into a DC reservoir. Whether that's truly absorbed (in the heat sense) or just locked into evanescent storage is unresolved.

Bicone has the **most complex internal wiring** of any tested shape — 200 cold channels (`project_internal_geometry_discovery.md`). Two bicones in near-field proximity create coupled internal mazes whose cold-channel networks intersect at the proximity zone. That intersection is where the DC lock forms.

### 2. Fractal / self-similar boundary

Not directly tested by GWC. Mainstream physics support: vantablack (carbon nanotube forests, 99.965% absorption), Narimanov-Kildishev EM black holes (graded-index radial profile). Both rely on multi-scale boundary corrugation — a photon encounters a re-entrant geometry at every scale it tries to bounce. Our framework provides no first-principles improvement here, but our internal-geometry doc (`project_internal_geometry_discovery.md`) notes that bicone, pent-bipyramid, and truncated octahedron build internal structures at multiple radial shells — a discrete analogue of multi-scale corrugation. The 7-dim fingerprint includes "radial shells" as a measured axis.

### 3. {7}-fold uniform spectral envelope (drive-invariant, low-BW variance)

prism_7fold pair: **4.4% BW variance vs 75.6% octahedron** (`tests/test_jj_comprehensive_2026-05-13.md` §7; memory `project_hpc039_heptagonal_resonance.md` and `project_seven_fold_spectral_lock_jj.md`).

For a trap: drive-invariant means the cavity offers the *same* mode structure regardless of incoming frequency within band. A photon at frequency f lands on the locked envelope and is held in a near-fixed mode distribution. This is *opposite* of broadband absorption (which wants all f to dissipate); it argues prism_7fold is a **narrow-band perfect absorber candidate**, not a broadband one. Useful if we want to consume specific frequencies (e.g. solar peak).

### 4. Spiral topology (memory hypothesis, UNTESTED)

`project_spiral_topology_hypothesis.md` and `project_spiral_bulge_floor_derivation.md`: internal topology widens with depth; matter and antimatter spirals at 45° (24-cell isoclinic rotation). The relevant claim for photon-trapping: at the dimensional boundary, internal topology splits — a wave entering the spiral enters two interleaved channels. If those channels are 180° out of phase, the propagating field cancels itself on the way back out. Speculation, but mechanistically grounded.

### 5. Aperiodic / quasicrystal mode-localization

Not directly tested. Mainstream physics: Anderson localization in disordered or quasiperiodic media stops wave propagation. Our framework's hook: cipher's frustration overtones {5,7,9,11,13} are aperiodic on the rotational axis (no integer tiling). prism_7fold rotational geometry is a Fibonacci attractor (over-represents φ, 3/2, 5/3, 8/5 ratios at 2-4× baseline — `tests/test_jj_comprehensive_2026-05-13.md` §3). Pseudo-quasicrystal lattices of {5,7}-prism cells would be a candidate absorber geometry our framework specifically endorses.

---

## Candidate cavity architectures (specific)

### A. "Bicone-stack with near_field topology"

Current data already shows what this does: collapses spectrum to ~27 MHz. To turn this into a *trap*:
- Stack >=4 bicones in chained near_field proximity (existing data only tests pairs)
- Each adjacent pair forms one DC reservoir
- Sequential bicones drain successively lower-frequency residues
- Open question: does the lock survive scaling? At pairs, the 27 MHz centroid sits at 100× sub-GHz; serial stacking might walk it to DC.

This is the closest thing in current GWC data to an "internal maze" — the bicone has 200 cold channels per cavity, two coupled bicones intersect those mazes, and the topology evacuates spectral content out of the GHz range.

### B. Heterogeneous spiral chamber (theoretical)

Concentric {7}-fold prism shells, each rotated by a Fibonacci-derived angle relative to the next. Photon enters through a {3}-fold aperture (focuses field per HPC-027/028 bicone-at-35° geometry → 3428× concentration), then encounters successive {7}-fold layers each shifted by ~51.4°/φ ≈ 31.8°. Each layer locks a subset of the spectrum (per the drive-invariant envelope finding); the spiral nesting forces field to traverse all shells before any path back. Not tested. The framerate resonance chamber concept (`project_framerate_resonance_chamber.md`) is the closest existing design sketch.

### C. {7}-fold prism with absorbent wall

The wall-material queue (JJ-Wall-σ, JJ-Wall-FSS, JJ-Wall-Plasma — `SESSION_STATE.md`) is testing exactly this question for compute-coupling, but the inverse application — wall material chosen to *maximize* dissipation rather than to gate it — drops out for free from the same data. Pair a prism_7fold cavity (drive-invariant envelope) with a high-σ wall (skin-depth set by the test sweep, σ ∈ [1e3, 1e4] S/m operating sweet spot per the updated test). The {7}-envelope means the cavity offers no exit mode at the input frequency, and the lossy wall converts field to heat over the cavity's Q lifetime. This is *exactly* the "consume the photon" recipe with our current building blocks.

---

## The bicone DC-collapse memory — is this already the answer?

**Argument YES:** If the joint spectrum collapses to a single 27 MHz peak with bandwidth 0.58 GHz from a drive that had GHz-range content, ~99% of the spectral energy is gone from the readout. In a pure linear lossless FDTD that's impossible (energy is conserved by Maxwell); so either the missing energy lives in an unsampled spatial mode the readout can't see, OR the DC lock IS field stored in evanescent near-field. Either way the photon is no longer propagating — that's "consumed" in the practical sense of "not bouncing off."

**Argument NO (or, NOT YET):**
1. The pull happened mid-flight (341/700, schema gap on initial_dense). 256³ grid-convergence test was flagged as a follow-up (`test_jj_comprehensive_2026-05-13.md` §9 open question 1). The 27 MHz centroid is **below** the chosen dx Nyquist for the bicone tips. We don't yet know it's not a grid artifact, only that "sub-GHz at the chosen dx is not itself a Nyquist violation" (memory).
2. mag_ratio = 1.0003 across all near_field configs (§5 of the doc). Energy is conserved to better than 0.1%. So the energy hasn't been *absorbed* (it has to live somewhere); it's been *redistributed* to a single low-f mode. That's a trap, not a sink. Adding dissipation (lossy walls per JJ-Wall-σ) is what turns the trap into a consumer.
3. We tested coupling pairs, not multi-cell stacks. The mechanism that drained two bicones might saturate at a pair — adding a third might not deepen the lock.

**Honest reading:** the bicone DC-collapse is the strongest "energy stops bouncing" result we've measured. It is NOT proven to be photon absorption — it's spectral re-localization into a near-DC mode. Combining it with the wall-material work (whichever wall maximally dissipates at 27 MHz — likely the high-σ wall, since wavelength at 27 MHz is enormous and skin-depth is the relevant scale) is the natural next step.

---

## Material vs geometry — which is the primary lever?

**Geometry sets the trap; material sets the consumption rate.** Geometry alone, in a lossless linear medium, conserves energy — the photon may be localized in space and time, but it's still there. To *consume* it, the trapped field must couple to a dissipative degree of freedom (electronic loss, phononic loss, plasma absorption).

Our framework gives geometry a leg up that vantablack doesn't have: the cipher's {7}-fold and bicone primitives provide *mode-engineered* trapping, not random forest absorption. So we could match a high-σ or plasma-loaded wall to a {7}-locked envelope and only dissipate the field in the modes the cavity allows. Cleaner, narrower-band, potentially higher-Q than CNT forests.

For 100% capture: need both. The {5}-fold tunneling-suppression result (10⁹× per `project_fullerene_battery_breakthrough.md`) is a hint that pure geometry CAN approach the lossless-trap limit at specific symmetries — but C60 traps *electrons*, not photons. Photon analogue is unconfirmed.

---

## Comparison to mainstream literature

| Approach | Mechanism | Best result | Where our framework adds |
|---|---|---|---|
| Vantablack (CNT forest) | Multi-scale boundary corrugation + bulk absorption | 99.965% | Engineered mode selection; replace random forest with cipher-derived primitives |
| Narimanov-Kildishev EM black hole | Graded-index radial profile (transformation optics) | ~100% theoretical | Cipher's radial-shell internal geometry (`project_internal_geometry_discovery.md`) is a discrete analogue |
| Photonic crystal cavity (Yablonovitch) | Bandgap mode-localization | Q > 10^6 measured | {7}-fold drive-invariant envelope = pre-built narrow-bandgap; aperiodic frustration sets give pseudo-quasicrystal Anderson localization |
| Anechoic chamber | Wedge corrugation + lossy material | -60 to -80 dB | Same geometry+material recipe, but at room scale not photon scale |

We are not claiming to beat any of these. We are claiming our framework provides a *design language* for trap geometries that competes with transformation optics for narrow-band perfect absorption.

---

## Concrete next test we could queue

**Test name candidate:** JJ-Trap (or BC-Trap for the bicone variant).

Reuse the wall-material FDTD path (engine v2 with finite-σ Drude — `SESSION_STATE.md`). Configuration:
1. **Geometry:** bicone × bicone × bicone serial near_field stack (3 cells in chain).
2. **Wall:** prism_7fold outer shell with σ ∈ {1e3, 1e4, 1e5} S/m (using JJ-Wall-σ engine path, ported small-cavity geometry).
3. **Drive:** broadband Gaussian centered at the cipher's bicone fundamental.
4. **Metric:**
   - return loss S₁₁ at the input aperture (must approach -∞ dB at the trap frequency)
   - integrated field energy inside the cavity volume vs time (must rise then *decay* — geometry alone won't decay it)
   - dissipated power in the lossy wall (must equal injected minus reflected)

If S₁₁ < -40 dB across ≥1 GHz of the input band AND wall dissipation reaches >99% of injected energy, that's the empirical confirmation. The test costs ~3-5 Hetzner days at small-cavity dx (re-using the wall-material grid). Queue it behind the wall-material sweep.

**Pre-registered alternative if bicone stack saturates:** swap the inner stack for a heterogeneous {5,7}-prism Fibonacci nest (B above) and re-run.

---

## Open questions

1. **Is the bicone DC-collapse a grid artifact?** Resolved by 256³ replicate (already flagged in `tests/test_jj_comprehensive_2026-05-13.md` §9 Q1 and `test_seven_fold_extension_proposals_2026-05-13.md` B2).
2. **Does the near_field DC lock persist when chained beyond pairs?** Untested. Required for the "bicone-stack" architecture.
3. **Is the 27 MHz lock truly spatially-distributed near-field, or is the readout missing a hot spot?** Need a spatial integration of |E|² across the cavity volume during the run, not just vertex readouts.
4. **Photon vs microwave scaling.** GWC operates at microwave drive frequencies (~1 GHz, λ ~5 cm). "Photon consumption" usually means optical (λ ~500 nm). The geometric mechanism is scale-invariant in linear Maxwell — IF we can fabricate a 50 nm prism_7fold or a 1 mm bicone. The fab question is separate from the physics question. Plasmonics literature would be the relevant prior art.
5. **Does the {5}-fold tunneling-suppression result for C60 (electrons) cross-apply to photons?** Open. Pent-bipyramid (8 hotspots, 176 cold channels, 3 radial shells — `project_internal_geometry_discovery.md`) is the natural photonic analogue to test.
6. **Wall-material thread cross-link:** the same JJ-Wall-σ engine that finds the compute-coupling sweet spot also tells us the dissipation-maximizing σ. Once those results land (gated on JJ auto-chain exit per `SESSION_STATE.md`), we can pick the σ and run the trap test against the bicone-stack hypothesis without new engine work.

---

## Pointers (every claim cited)

- `project_bicone_near_field_dc_collapse.md` — 27 MHz lock data
- `tests/test_jj_comprehensive_2026-05-13.md` §§1, 3, 5, 7, 9 — full JJ data
- `project_internal_geometry_discovery.md` — bicone 200 cold channels, 7-dim fingerprint, radial shells
- `project_hpc039_heptagonal_resonance.md` — {7}-fold self-resonance (2.7% error)
- `project_hpc027_028_patent_data.md` — bicone 35° concentrator (3428× EM)
- `project_framerate_resonance_chamber.md` — {7}-fold rotating shell device concept
- `project_spiral_topology_hypothesis.md` — internal topology splits at dimensional boundary
- `project_spiral_bulge_floor_derivation.md` — 29% percolation bulge derivation
- `project_wigner_seitz_internal_resonance.md` — atoms-as-walls, voids-as-cavities
- `project_fullerene_battery_breakthrough.md` — {5}-fold 10^9× tunneling suppression
- `project_ft_snap_tunneling.md` — pre-snap / post-snap percolation at 29%
- `tests/test_seven_fold_extension_proposals_2026-05-13.md` B2/B3 — grid replicate + DC-collapse mechanism
- `SESSION_STATE.md` — wall-material queue (σ, FSS, plasma) status
- `physics/decoherence_selector.md` — d=0.5 dip is source not cavity (constrains "trap by decoh" claims)
- `architecture/01_cell_layer.md` — F-2 protocol, readout limits (vertex sensors only)
