---
name: t18b-noise-drive-resonant-integrator-test
description: "T-18B noise-drive test: replace coherent drive J(t)=J0·sin(2π f t) with bandlimited Gaussian noise J(t)=J0·η(t) (passband covering cavity F_TRUE ± 10%). Hypothesis: high-Q cavity acts as a noise-to-signal converter — steady-state output spectrum should peak at the cavity's geometric resonance, matching the coherent-drive fingerprint. If true, GWC substrate can compute by listening to ambient noise (passive compute primitive). 10 representative shapes × 3 noise amplitudes (weak / matched / strong) × 1 decoh = 30 configs."
metadata:
  type: simulation_validation
  status: PRE_REGISTERED
  related_test: T-18B
  parent_thread: ENAQT / noise-as-resource (questions.txt Discussion Log Turn 7)
  precursors: T-13 producer (engine + cavity-mask + probe placement), cavity_eigenfrequencies.json (F_TRUE per shape; gotcha_c_over_4r_heuristic_wrong)
  feeds_into: T-18C (common-noise sync, gated by T-18B result), paradigm-advantages catalog (passive-compute entry)
  pre_registered_before_launch: 2026-05-15
---

## Scope

Per `[Test Description First]` protocol: written BEFORE any sim launches. T-18B is the noise-drive arm of the noise-as-resource trio (T-18A analysis-only on T-13 pickle; T-18B noise-drive single-cavity; T-18C common-noise sync gated by T-18B result).

**Core hypothesis.** A high-Q cavity is a noise-to-signal converter:
- Ambient EM noise has spectral content at every frequency.
- The cavity selectively responds at its geometric resonance (F_TRUE per `cavity_eigenfrequencies.json`).
- Noise components at f_resonance are stored and build up over the cavity ringdown time.
- Off-resonance components decay in one cycle.
- Cavity acts as a resonant integrator of noise + rejecter of everything else.

**If T-18B passes:** GWC becomes a passive compute primitive — substrate computes by selectively listening to ambient noise. No coherent drive power required beyond ambient. This is the strongest energy-advantage realization to date (per `[[project_paradigm_advantages_to_formalize]]` candidate Entry 3) and a direct realization of the "nature's information paradigm" framing (`[[project_gwc_nature_information_paradigm]]`).

**If T-18B fails:** noise-driven steady-state spectrum does NOT match coherent fingerprint at the same resonance. The cavity is NOT acting as a resonant integrator under sub-saturation conditions in our regime, OR cavity Q is too low for noise-integration time to converge within the sim window.

## Parameters (reproducibility)

| Parameter | Value | Source |
|---|---|---|
| Date | 2026-05-15 (pre-registration) | this session |
| Producer | `scripts/test_t18b_noise_drive.py` (sibling of T-13 producer) | this work |
| Engine | `tpu_resim_engine_v2.EMFDTD3DMaterial` | engine_v2 (2026-05-14), phase-preserving Ex/Ey/Ez + Hx/Hy/Hz probes |
| Shape database | `geometric_master_database_extended_v2.json` (600 entries, id-keyed) | task #10 |
| Pilot shape IDs | 3 Tetrahedron, 6 Octahedron, 8 Pentagonal Bipyramid, 11 Square Antiprism, 16 Icosahedron, 17 Cuboctahedron, 18 Heptagonal Prism, 397 16cell, 565 tetra_sp3_distorted, plus substitute for 450 bent_linear (N=2, fails <4 vertices gate) → use id=10 (Pentagonal Pyramid) | T-13 pilot list; user spec |
| Grid | 128³ (NX=128) | matches T-13 baseline |
| Cavity radius | 0.05 m | matches T-13 baseline |
| Time steps | 10,000 | per spec ("ideally 10000") — needed for ~Q×cycle settling |
| Transient skip | first 1000 steps discarded before spectrum FFT | per spec |
| Sample every | 2 (5000 samples in 10k steps; matches T-13 SAMPLE_EVERY) | T-13 convention |
| F_TRUE source | `cipher_v12/cavity_eigenfrequencies.json` (5 tabulated geoms) + heuristic discovery via short coherent pre-sweep for the rest | gotcha_c_over_4r_heuristic_wrong |
| F_TRUE fallback per shape | shape-family map: octahedron-class → 3.044 GHz; bicone-class → 2.799 GHz; prism-class → 3.044 GHz (7,11-fold) / 3.009 GHz (13-fold); UNKNOWN → run 500-step coherent F-discovery sweep at c/(4R)·2.2 first, then noise drive centered at discovered peak | this spec |
| Noise bandwidth | F_center ± 10% (bandpass) | per spec |
| Noise generator | numpy.random.normal seeded per-config, IIR butterworth bandpass order 4 | implementation choice |
| Noise amplitudes | weak (-10 dB), matched (=coherent J0), strong (+10 dB) — 3 levels | per spec |
| Reference coherent amplitude J0 | 1.0 (matches T-13 producer default amplitude) | T-13 convention |
| Decoh level | decoh_idx=10 → 0.30 (mid-range, matches T-13 smoke) | per spec |
| Coherent reference run | YES — additional 10 configs at the same shapes, matched amplitude, coherent drive at F_TRUE, same 10k steps, decoh=0.30. Provides side-by-side comparison without depending on T-13 pickle being available. | per spec ("run a quick coherent baseline on BOX-1 in the same sweep") |
| Total configs | 10 shapes × 3 noise amps + 10 shapes × 1 coherent ref = **40 configs** | sweep design |
| Workers | resource-dependent (see Resource constraint below) | this spec |
| Output dir | `cipher_v12/fdtd_results_t18b/` on BOX-1 (mirrors T-13 layout) | this spec |
| Comparison metric | spectral cross-correlation (Pearson r on global Ez magnitude spectra, post-transient) + peak-position match (|f_peak_noise - f_peak_coh| < 2 freq bins) | this spec |

## Resource constraint — BLOCKING at pre-registration time

At pre-registration (2026-05-15 22:57 UTC):
- BOX-1 (<BOX1_IP>) has **8 cores**, not 16 as user-spec assumed.
- All 8 cores are 100% saturated by `test_jj_wall_sigma.py --phase1 --workers 8` (PID 2763744-2763751, 7h37m elapsed, ETA ~12h remaining per rolling avg).
- Cannot launch a 16-worker sweep on BOX-1 now without overload + slowing wall_sigma.

**Launch gate:** T-18B will NOT launch on BOX-1 until wall_sigma completes OR user explicitly accepts oversubscription. Producer + this description are built and synced; sim is in a queued-ready state. Per the standing rule "DO NOT launch on BOX-2 (owned by other agents)", BOX-2 is not an alternative.

This is documented as F-case **F6 below** and is the reason the launch step is deferred at pre-registration close.

## Method — definitions

**Bandlimited Gaussian noise drive** J(t) = J0 · η_bandpass(t) where η is:
1. White Gaussian innovation: w[n] ~ N(0, 1), n = 0..N_STEPS-1, fixed seed per (shape_id, noise_amp_label) for reproducibility.
2. Filtered through a 4th-order Butterworth bandpass with cutoffs [0.9 · F_center, 1.1 · F_center] where F_center is the cavity F_TRUE.
3. Renormalized post-filter so RMS = J0 · amp_factor (amp_factor ∈ {10^(-10/20), 1, 10^(+10/20)} for weak / matched / strong).

This replaces the T-13 coherent line `sig = injection_pulsed_ft(t, f_drive, duty=duty)` with `sig = pre_generated_noise[step]`.

**F_TRUE per-shape discovery (for shapes not in cavity_eigenfrequencies.json):**
- Short coherent F-discovery pre-sweep: 800 timesteps, broadband Gaussian impulse (5-cycle width at c/(4R)·2 heuristic center), single-probe global Ez FFT, pick the dominant peak. Adds ~30 s/shape overhead.
- For the 10 pilot shapes: id=6 Octahedron → use 3.044 GHz tabulated; others → discovery pre-sweep.

**Cavity output spectrum at full sim window after settling.** Discard first 1000 steps as transient. FFT remaining 9000 steps with Hann window. Take magnitude of global_Ez complex spectrum as the cavity's response signature.

**Comparison metric — noise-vs-coherent spectral overlap:**
1. **Pearson r** between |Spectrum_noise(f)| and |Spectrum_coherent(f)| on the full spectrum window. Range [-1, +1]; high r ⇒ noise drive reproduces coherent fingerprint shape.
2. **Peak-position match.** Detect top-5 peaks in each spectrum (same `detect_peaks` as T-13). For the dominant peak, compute |f_peak_noise − f_peak_coh| in frequency bins.
3. **In-band power fraction.** ∫|Spectrum_noise(f)|² df over [0.9·F_TRUE, 1.1·F_TRUE] / total spectrum power. Higher fraction ⇒ stronger resonant filtering of noise (the integrator hypothesis).

**Steady-state convergence diagnostic.** Compute spectrum on two halves of the post-transient window (steps 1000–5500 vs 5500–10000). If Pearson r between the two halves > 0.9, steady-state reached. If < 0.7, longer settling needed (will flag in derived_fingerprint as `settling_diagnostic`).

## Pre-registered predictions

**P1 (PASS criterion).** For ≥ 70% of pilot shapes at the **matched-amplitude** noise condition, Pearson r(noise spectrum, coherent reference spectrum) > 0.7 AND dominant-peak frequency match within ±2 freq bins. This is the strong claim: noise drive reproduces coherent fingerprint at the cavity's resonance.

**P2 (PARTIAL).** P1 is met for ≥ 50% but < 70% of shapes, OR P1 metrics are weaker (0.5 < r ≤ 0.7 with peak-match within ±4 bins). This indicates noise integration WORKS for high-Q geometries but is shape-dependent.

**P3 (FAIL).** P1 metrics held for < 30% of shapes OR mean Pearson r < 0.4 at matched amplitude. Resonant-integrator hypothesis falsified at this Q regime; T-18C (common-noise sync) does NOT launch.

**P4 (Amplitude-dependence prediction).** At **weak** (-10 dB) noise, fingerprint matching should be WEAKER than at matched amplitude (cavity ringdown buries weak-noise signal in numerical noise floor). At **strong** (+10 dB) noise, fingerprint matching should be APPROXIMATELY the same as matched (linear regime; in-band power scales with drive power but normalized shape preserved). If strong-amplitude r > matched r consistently, nonlinear effects are kicking in (note the Drude is technically linear; nonlinearity at strong drive would be a numerical artifact and a flag).

**P5 (In-band power fraction prediction).** At matched amplitude, in-band power fraction for the noise-driven spectrum should be ≥ 0.5 (i.e., majority of energy lives in the resonance band even though the drive was distributed across the full passband). This is the direct test of the integrator/rejecter claim.

**P6 (Settling diagnostic prediction).** Steady-state Pearson r between two halves of the post-transient window > 0.85 for ≥ 80% of configs. If < 60% reach steady-state in 10k steps, the test needs longer simulation (re-launch with 20k steps).

## Honest-negative discipline (F-cases)

**F1.** If completion ratio < 95% (i.e., > 2 of 40 configs fail), there's a producer bug. Halt + debug. Note id=450 substituted to id=10 to avoid the known `<4 vertices` failure.

**F2.** If P3 holds (Pearson r < 0.4 mean at matched amplitude), the resonant-integrator hypothesis is falsified in our substrate regime. This is a *legitimate honest-negative outcome*, not a producer bug. The cavity is too lossy / Q too low / settling time too long for noise integration. Note: this does NOT kill the noise-as-resource direction wholesale — it kills the specific "noise drive replaces coherent drive" claim. T-18A (ENAQT in existing data) is independent.

**F3.** If P5 fails (in-band fraction < 0.3), the cavity is NOT acting as a frequency-selective filter on the noise drive. Either F_TRUE is wrong for those shapes (discovery sweep gave the wrong peak), or the cavity is broadband-leaky at our chosen geometry.

**F4.** If P6 fails (< 60% reach steady-state in 10k steps), result is INDETERMINATE — re-launch with 20k steps before drawing conclusions. Do not write the finding doc until steady-state is verified.

**F5.** If strong-amplitude (+10 dB) shows substantially different fingerprint than matched-amplitude, nonlinear coupling is occurring. The engine is technically linear Maxwell — flag as numerical artifact / drive saturation; report in finding doc but does NOT count toward P1.

**F6 (BLOCKING-at-launch).** BOX-1 is currently saturated by `test_jj_wall_sigma.py`. T-18B cannot launch until either (a) wall_sigma completes, (b) user explicitly accepts CPU oversubscription on BOX-1, or (c) user reroutes to BOX-2 (currently blocked by other-agent rule). At pre-registration: producer + description landed, launch deferred with this F6 noted as the open gate.

## Bethe / sanity pre-check

Not directly applicable — T-18B is a single-cavity test, no aperture coupling. The relevant pre-estimate is instead a back-of-envelope **cavity-Q ringdown integration time**:

For Q ~ 10⁴ at F_TRUE ~ 3 GHz, ringdown time ~ Q / (2π F) ~ 530 ns. At dt ~ 6 ps (engine_v2 typical for 128³ grid at 0.05 m cavity), this is ~ 88,000 timesteps. Our 10k timestep budget is ~ 0.1 × ringdown — **likely insufficient** for a full steady-state with Q=10⁴. The Drude-decoh=0.30 substrate has substantially lower effective Q (which is the design intent — that's why we picked decoh=0.30), but a "weak Drude" probe at decoh=0.10 might fail P6 (settling). Pre-registered: if P6 fails at decoh=0.30, F4 applies.

This Q-vs-window mismatch is the most likely failure mode. Documented now, not after.

## Dependencies

- T-13 producer pattern (cavity mask, probe placement, atomic save) — landed 2026-05-15.
- Engine v2 (E + H vector probes) — landed 2026-05-14.
- `cavity_eigenfrequencies.json` (5 tabulated geoms) — landed via `gotcha_c_over_4r_heuristic_wrong` audit 2026-05-15.
- Master DB v2 (geometric_master_database_extended_v2.json) — present on BOX-1 at `/root/geometric_fdtd/`.
- BOX-1 CPU availability — **OPEN** (F6).

## Sources

- ENAQT / noise-as-resource framing: `questions.txt` Discussion Log Turn 7 (2026-05-15).
- T-13 producer (template for shape iteration / cavity mask / probe placement): `scripts/test_t13_comprehensive_sweep.py` and BOX-1 mirror.
- F_TRUE table: `cipher_v12/cavity_eigenfrequencies.json`.
- Bandlimited Gaussian noise drive method: standard scipy.signal butterworth bandpass on numpy.random Gaussian innovation; no external reference needed.
- Comparison metric (Pearson r on spectra): standard practice in spectral analysis; consistent with how T-13 → T-10 NMF compares fingerprints.
- Plenio & Huelga 2008 New J. Phys. 10:113019 — ENAQT framework (context, not method).
- Wiesenfeld & Moss 1995 Nature 373:33 — stochastic resonance (parallel mechanism, NOT this test).

## Cross-references

`[[gotcha_c_over_4r_heuristic_wrong]]` (use F_TRUE), `[[project_hetzner_compute_boxes]]` (BOX-1 specs, parallel-run rule), `[[project_paradigm_advantages_to_formalize]]` (passive-compute Entry 3 candidate), `[[project_gwc_nature_information_paradigm]]` (noise-as-resource thesis), `[[project_harmonic_compute_paradigm_clean_room]]` (analog-purity alignment), `[[feedback_findings_documentation_protocol]]` (Sources + cross-refs structure used here).

## Status at pre-registration close

- Test description doc: WRITTEN (this file)
- Producer script: WRITTEN (`scripts/test_t18b_noise_drive.py`) and SYNCED to BOX-1
- Output directory: prepared on BOX-1 (`cipher_v12/fdtd_results_t18b/`)
- Launch: **DEFERRED PENDING F6 RESOLUTION** (BOX-1 CPU availability)
