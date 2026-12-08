# Finding — Polarization-Resolved Analysis on Existing JJ Pickle (Honest Negative: Data Not Present)

**Date:** 2026-05-14
**Author:** P1 polarization-analysis agent (session-checklist task)
**Status:** **Honest negative — terminated at Step 1 of 5.** The 682-config JJ pickle and its underlying per-config `.npy` artifacts contain **only scalar `|E|`-derived quantities** (squared-magnitude spectra). There is no Ex/Ey/Ez data, no signed-component data, and no time-domain field trace from which polarization can be reconstructed. Polarization analysis on this dataset is not just unsupported — it is **structurally impossible** without re-running FDTD. Per task instructions, no FDTD re-run was launched. Below: schema audit (what the pickle has vs what polarization needs), root cause in the producer script, and the minimum FDTD-output protocol change required to enable this analysis going forward.
**Code referenced:**
- Pickle: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_14_pull/jj_fingerprints.pkl`
- Per-config `.npy`: `/root/tpu_resim_2026_05_09/results_test_jj/<config_id>/{vert_spec_A,vert_spec_B,joint_spectrum,global_spec,baselineA_*,baselineB_*,freqs}.npy`
- Producer: `/root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` (the `full_phase1` scope, per pickle's `source_snapshot` field)
- Engine v2 (the new probes that this dataset pre-dates): `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py` `field_component_at`, `field_vector_at`

---

## Trigger

Session checklist (P1, `[[project_session_checklist_2026-05-14]]`): the phase-preserving E-vector probes (`field_component_at`, `field_vector_at`) landed in `tpu_resim_engine_v2.py` on 2026-05-14. Most prior JJ analysis used scalar `|E|` or assumed Ez-dominant. The hypothesis under test: **does the existing 682-config JJ dataset contain full E-vector data, and if so does polarization correlation between paired cavities sort joint configurations into structure that the scalar-only CMT-v1/v2 has been blind to?** Specifically of interest: a polarization fingerprint that distinguishes the prism_7fold drive-invariant lock (per `[[project_seven_fold_spectral_lock_jj]]`) from prism_11fold or other shapes.

Task spec also pre-authorized the honest-negative branch (its Step 4): "If Ex/Ey/Ez data is NOT present in pickle (only Ez or |E|): write a honest-negative finding doc … and stop. Do NOT re-run FDTD." Per `[[feedback_intellectual_honesty_first]]` the negative is the deliverable.

## Investigation

### Step 1: Locate the pickle and audit its schema

Two JJ pickles exist:

| Pickle | Configs | Top-level type |
|---|---:|---|
| `data/2026_05_13_pull/jj_fingerprints.pkl` | 419 | list of dict |
| `data/2026_05_14_pull/jj_fingerprints.pkl` | **682** | list of dict |

The 682-config one is the dataset referenced in the task. Its 53 unique keys per entry are exhaustively (full list verified by Python `set` of all keys across all 682 entries):

```
config_id, shape_A, shape_B, topology, coupling_val, f_A_hz, decoh_A, f_B_hz, decoh_B,
source_snapshot, nx, steps_used, elapsed_total_s, run_timestamp,
cos_joint_vs_r1_additive, cos_cell_A_vs_singleA, cos_cell_B_vs_singleB,
joint_total_energy, r1_total_energy, magnitude_ratio,
emergence_flag, invalid_zero_field, diverged,
joint__centroid_hz, joint__bandwidth_hz, joint__entropy_bits,
joint__peak_count_above_-30dB, joint__band_energy_fraction,
cell_A__{centroid_hz, bandwidth_hz, entropy_bits, peak_count_above_-30dB, band_energy_fraction},
cell_B__{centroid_hz, bandwidth_hz, entropy_bits, peak_count_above_-30dB, band_energy_fraction},
singleA__{...same five...},
singleB__{...same five...},
joint_top_peaks, singleA_top_peaks, singleB_top_peaks, cell_A_top_peaks, cell_B_top_peaks
```

`joint_top_peaks` (and the four other `*_top_peaks` lists) entries are dicts of exactly `{freq_hz, amp}` — no phase, no per-component amplitude, no polarization angle. Substring search across all 53 keys for `{ex, ey, ez, vec, pol, stokes, phase, direction}` returns **only** `topology` (matches "topo"), confirming zero polarization-relevant fields exist.

### Step 2: Audit the per-config `.npy` artifacts

The pickle holds only summary scalars / top-peaks lists. The fuller raw artifacts live per-config under `results_test_jj/<config_id>/` (101 directories sampled; structure is uniform). Each contains exactly nine `.npy` arrays:

| File | Shape | What it is |
|---|---|---|
| `freqs.npy` | (1945,) float64 | RFFT frequency axis |
| `joint_spectrum.npy` | (1945,) float64 | `|FFT(|E|_mid)|²` at midpoint probe (squared-magnitude spectrum) |
| `vert_spec_A.npy` | (6, 1945) float64 | Per-vertex squared-magnitude spectra, cavity A |
| `vert_spec_B.npy` | (6, 1945) float64 | Per-vertex squared-magnitude spectra, cavity B |
| `global_spec.npy` | (7, 1945) float64 | 7-point grid-symmetric squared-magnitude spectra |
| `baselineA_joint.npy`, `baselineA_vert.npy`, `baselineB_joint.npy`, `baselineB_vert.npy` | (1945,) and (6, 1945) | Same spectra recorded under R1 single-cavity baseline runs |

**Every persisted `.npy` is a squared-magnitude spectrum** — `|FFT(x)|²` where `x = |E|(t)`. There are **no time-domain traces saved**, **no signed-component spectra**, **no per-component (Ex/Ey/Ez) anything**. The phase information that polarization analysis fundamentally requires (the relative phase of Ex(t) vs Ey(t) at each frequency) is destroyed twice over: first by `|E| = sqrt(Ex² + Ey² + Ez²)` collapsing the vector to a positive scalar, then by `|FFT|²` discarding the FFT phase. Both operations are lossy and irreversible.

### Step 3: Root cause in the producer

The pickle's `source_snapshot` field points to `_scripts/full_phase1_2026-05-12T04-33-07/test_jj_fibonacci_stack.py`. Inspection of `/root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` (the local copy of that producer) confirms the data path:

```python
# lines 442–476 of test_jj_fibonacci_stack.py
vert_field_A = np.zeros((len(vert_pos_A), n_samples), dtype=np.float32)
vert_field_B = np.zeros((len(vert_pos_B), n_samples), dtype=np.float32)
joint_field  = np.zeros(n_samples, dtype=np.float32)
global_field = np.zeros((len(global_probes), n_samples), dtype=np.float32)
...
if step % sample_every == 0 and sample_idx < n_samples:
    for i, (ix, iy, iz) in enumerate(vert_pos_A):
        vert_field_A[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)   # |E|
    for i, (ix, iy, iz) in enumerate(vert_pos_B):
        vert_field_B[i, sample_idx] = sim.field_magnitude_at(ix, iy, iz)   # |E|
    joint_field[sample_idx]   = sim.field_magnitude_at(*mid)               # |E|
    for i, p in enumerate(global_probes):
        global_field[i, sample_idx] = sim.field_magnitude_at(*p)           # |E|
```

Only `field_magnitude_at` is invoked; the signed-component getters (`field_component_at`, `field_vector_at`) did not exist when this script ran (they were added 2026-05-14, two days after this pickle's `run_timestamp` of 2026-05-12). After collection, the time-domain `*_field` arrays are FFT'd and **only `|FFT|²` is returned** in the `result` dict (lines 495–503); the time-domain arrays themselves are then garbage-collected. Even if a parallel analysis tried to recover anything from those raw traces, **they no longer exist** anywhere on disk for the 682 configs.

Driving is done into `sim.Ez` only (lines 461, 464: `sim.Ez[ix, iy, iz] += sig_A`). This means the *injection* polarization is purely Ez-aligned, but a 3D Yee FDTD with arbitrary cavity geometry will spontaneously couple Ez-injected energy into Ex and Ey through the curl operators wherever cavity walls have non-axial normals. So the dataset *does* contain polarization-mixing physics in the live simulator state — but that state was never sampled with the vector probes and is now gone.

### Step 4: What polarization analysis would have required

For each (config, cavity-probe) Stokes-parameter computation, the minimum data is:

- **Time-domain Ex(t), Ey(t), Ez(t)** at each probe, sampled with the same `sample_every` cadence already used (1945-sample traces at the existing 16× decimation), OR
- **Complex (signed + phase) FFT of each component** — `FFT(Ex)`, `FFT(Ey)`, `FFT(Ez)` as complex arrays — from which Stokes parameters at the dominant peak frequencies can be computed as:
  - `S0(ω) = |Ẽx(ω)|² + |Ẽy(ω)|² + |Ẽz(ω)|²`
  - `S1(ω) = |Ẽx(ω)|² − |Ẽy(ω)|²` (along/across cavity-pair axis)
  - `S2(ω) = 2 Re[ Ẽx(ω) Ẽy*(ω) ]`
  - `S3(ω) = −2 Im[ Ẽx(ω) Ẽy*(ω) ]` (handedness)
- Polarization fraction P(ω) = √(S1² + S2² + S3²) / S0; linear angle ψ = ½ arctan(S2/S1); ellipticity χ = ½ arcsin(S3/(P·S0)).
- Cross-cavity polarization correlation: cosine similarity between cavity-A and cavity-B Stokes vectors at the joint-mode frequency ω_peak, i.e., `cos(θ_AB) = (S_A · S_B) / (|S_A| |S_B|)` taking the 3-vector (S1, S2, S3).

**None of these can be derived from `|FFT(|E|)|²`.** The squared-magnitude operation is not unitary in the components — `|E|² = Ex² + Ey² + Ez²` is a positive scalar that contains the same energy information as S0 but loses the *signed* off-diagonal cross-terms (`Re[Ẽx Ẽy*]`, `Im[Ẽx Ẽy*]`) that S2 and S3 are built from. The DFT of `|E|(t)` is not the magnitude of the DFT of any single component — there is no algebraic recovery path.

### Step 5: Sanity check on the negative

To make the "no path to polarization" verdict load-bearing per `[[feedback_verify_summary_stats_against_raw]]`, a counter-check: is there any *other* JJ-format dataset from after 2026-05-14 that *does* use the new vector probes? Grep across `/root/tpu_resim_2026_05_09/*.py` for callers of `field_component_at` or `field_vector_at`:

```
test_jj_cl_1_fink_mirror.py
test_jj_cycle_prism11_steadystate.py
test_jj_dir_2_knacci_crow.py
test_jj_bicone_resim_symmetric.py
test_jj_dir_1_fmo_ladder.py
test_jj_dir_3_delay_loop.py
tpu_resim_engine_v2.py
```

All seven scripts are present. The matching results directories (`results_test_jj_cl_1_fink_mirror/`, etc.) — the only one that exists, `results_test_jj_cl_1_fink_mirror/`, is **empty**. None of the new vector-aware test scripts have been *executed* yet. So there is no parallel JJ-class dataset, anywhere on the machine, that polarization analysis could fall back to.

## Finding

### Headline (honest negative)

The 682-config JJ pickle and its per-config `.npy` artifacts contain **zero polarization-relevant data**. The producer (`test_jj_fibonacci_stack.py` `full_phase1` scope) records only `field_magnitude_at` (|E|) at probes and persists only `|FFT(|E|)|²` spectra. Polarization analysis is structurally impossible on this dataset; it is not a missing-feature problem (compute fancier metrics on what we have) but a missing-dimensionality problem (the 2 of 3 component axes that polarization lives in were never recorded).

### What the data *can* report (and what it can't)

| Quantity | Recoverable from existing data? |
|---|---|
| Per-frequency total energy density per probe | Yes (`vert_spec_*`, `joint_spectrum`, `global_spec`) — but this is S0-only; no S1/S2/S3 |
| Polarization fraction P at any frequency | **No** — requires S1²+S2²+S3² which need signed component cross-terms |
| Linear polarization angle ψ | **No** — needs S1, S2 |
| Ellipticity χ / handedness | **No** — needs S3 (imaginary part of Ẽx Ẽy*) |
| Cross-cavity polarization correlation cos(θ_AB) | **No** — needs Stokes vectors per cavity |
| Whether prism_7fold has a polarization signature distinguishing it from prism_11fold | **Not testable** on this dataset |
| Whether topology (aperture / near_field / shared_wall) is polarization-discriminating | **Not testable** on this dataset |

### Why the dataset is the way it is (not a defect, just a generation gap)

The `full_phase1` JJ run completed 2026-05-12. The phase-preserving signed-component probes `field_component_at` / `field_vector_at` were added to the engine 2026-05-14 (two days after the JJ pickle was finalized) per the engine_gaps.md catalogue (`/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/engine_gaps.md`). The 682-config dataset pre-dates the toolchain that would let polarization analysis on it be even plausible. This is the same generation-gap dynamic identified in `[[feedback_verify_summary_stats_against_raw]]` (the bicone DC-collapse incident): summary scalars derived from a probe convention that the analysis later wants to walk back can lead to false interpretation, but in this case the producer chose `|E|` knowingly for spectral-magnitude analysis, and there is no false-positive risk — only a no-data wall.

### What would need to change in the FDTD output protocol to enable polarization analysis

Concrete delta to `test_jj_fibonacci_stack.py` (or any successor JJ-class producer) for future runs:

1. **Add three companion field arrays per probe**: `vert_field_A_x/y/z`, `vert_field_B_x/y/z`, `joint_field_x/y/z` of the same `(n_probes, n_samples)` shape, each populated by `sim.field_component_at(ix, iy, iz, component='x'/'y'/'z')` at each sample step. Memory cost: **3× the current time-domain footprint** (currently `(6 + 6 + 1 + 7) × 1945 × 4B ≈ 156 KB per config`; would become `~470 KB per config`). Negligible at 682 configs (~320 MB total).

2. **Persist the complex FFT, not just the squared-magnitude spectrum.** Replace `np.abs(np.fft.rfft(x * w)) ** 2` with `np.fft.rfft(x * w)` (complex). Doubles the spectral storage but unlocks all phase-dependent metrics. Alternatively, persist both — the squared magnitude as a quick-access array and the complex spectrum as a separate `.npy` file (numpy supports complex64/128 native).

3. **Probe `H` as well**, via `field_h_component_at` (also added 2026-05-14), if energy-flow-direction (Poynting vector S = E × H) becomes load-bearing for any directional-channel-memory or completion-latch follow-up. This is gratis given the producer is already iterating per probe per step.

4. **Drive consistency check**: the existing producer drives Ez only. For the polarization story to be physically rich (rather than dominated by the injection symmetry), an Ex- or Ey-injected sweep, or a circularly polarized injection (Ex and Ey sources 90° out of phase), would deliberately exercise the polarization-mixing physics. This is a separate experimental design choice, not a probe-protocol fix.

5. **Test scripts already adopted the new probes** for follow-up experiments (`test_jj_cl_1_fink_mirror.py`, `test_jj_dir_*`, `test_jj_cycle_prism11_steadystate.py`, `test_jj_bicone_resim_symmetric.py`); none have been *executed* yet. When they are, those output directories *will* contain polarization-amenable data and this analysis becomes feasible at that subset's scale (much smaller than 682, but possibly more diagnostic per config).

### What this finding does NOT claim

- It does **not** claim polarization is unimportant for GWC compute. The opposite: the Ez-only injection + scalar-magnitude probe is a recording artifact, not a physical statement; the live simulator state contained vector polarization that was discarded at sample time.
- It does **not** claim the 682-config dataset is wrong or compromised — it's exactly what its producer was designed to produce. The {7}-fold lock, CMT-v1/v2 validation, leakage analysis, completion-latch retro-analysis (`analyze_jj_completion_latch_existing.py`) all remain valid within the scalar-energy frame they were derived in.
- It does **not** recommend re-running the 682-config JJ sweep. That's a multi-day pair-FDTD effort and was explicitly cap-ruled out by the task spec. Polarization analysis should ride on the next round of JJ-class FDTD (the directional-channel and completion-latch tests already queued and already calling the vector probes).

## Impact on approach

### Architectural

Polarization is a **deferred** Layer-2 axis, not a dead one. The path is unblocked at the engine level (probes exist) and at the test-script level (six future test scripts already use them). The blocker is purely that no JJ-class dataset has yet been *generated* with the new probes. The first such dataset that completes — likely `results_test_jj_cl_1_fink_mirror/` (single-fingerprint Fink mirror) or one of the directional-channel tests — should be the place to first apply the polarization metrics described in Step 4 above. At small N that's feasible interactively in a notebook, no big-batch infra needed.

### CMT-v3 implication

`[[project_layer2_cmt_methodology]]` v2 honest-negative doc (`24_cmt_v2_probe_weighting_2026-05-14.md`) already lists "phase-preserving probe (E_z not |E|)" as carried-over priority #5, blocking sibling threads 18, 19, 20, 24. Polarization analysis is the *vector* generalization of that same blocker — once the new JJ runs land, both the Ez phase fix and the full polarization fingerprinting can be done in the same post-processing pass. They share the same data dependency.

### Methodology learning

The recurring lesson, restated: **`|·|` and `|·|²` operations are end-of-pipeline, not mid-pipeline.** The producer's choice to FFT-then-discard the time-domain trace was a 9× memory saving in 2026-05-12 that has now cost two distinct downstream analyses (this one + the bonding/antibonding parity analysis in finding 18). Going forward, persisting the time-domain trace + complex FFT of each component is the no-regret default; storage cost is small relative to FDTD compute cost.

### Cipher / paradigm coupling

Polarization is a natural axis for the harmonic-compute / fingerprint paradigm (`[[project_harmonic_compute_paradigm_clean_room]]`): the 3-vector (S1, S2, S3) at each peak frequency is a per-mode fingerprint orthogonal to the existing scalar amplitude/centroid/bandwidth descriptors. If polarization correlation between paired cavities turns out to be a clean discriminator, it would naturally extend the GWC fingerprint vector by 3 components per peak per cavity. Worth keeping the shape of the future dataset compatible with this — recommend the producer-protocol changes above land before the next JJ-class batch.

## Active pursuit

### Tagged for next JJ-class dataset

When *any* JJ-class FDTD dataset lands with vector probes (likely candidates: `results_test_jj_cl_1_fink_mirror/`, `results_test_jj_dir_1_fmo_ladder/`, `results_test_jj_cycle_prism11_steadystate/`, `results_test_jj_bicone_resim_symmetric/`), re-run this task's Steps 2–3 against that dataset. At small N (< 50 configs) the analysis is interactive notebook work, no infrastructure needed.

### Producer-protocol PR

Update `test_jj_fibonacci_stack.py` (or the next-generation JJ producer) with the four protocol changes in the "What would need to change" section above. Cost: ~1 hour. Storage delta: ~3× per-config time-domain data, ~2× per-config spectral data, both negligible at any plausible N.

### Drive-symmetry experiment

Separately from the protocol fix, run a *small* (5–10 config) JJ-class sweep with circularly polarized injection (Ex and Ey 90° out of phase, no Ez injection) on the prism_7fold drive-invariant lock case from `[[project_seven_fold_spectral_lock_jj]]`. If the lock survives a polarization swap of the drive, it's deeply structural (ring fingerprint independent of injection vector); if it doesn't, the lock is partially driving an Ez-injection coincidence. Either outcome is informative.

### Coordinate with related threads

- `[[project_completion_latch_primitive]]` Test JJ-CL-1 specifically depends on E_z probe (already landed); when that test's first batch finishes, it's the first polarization-analyzable JJ-class dataset.
- `[[project_directional_channel_memory_pivot]]` directional channel tests likewise depend on the vector probes; when their batches land, polarization analysis applies.
- `[[project_seven_fold_spectral_lock_jj]]`: the polarization signature of the {7}-fold lock is the most diagnostic single test — should be queued specifically once any prism_7 vector-probe data exists.

## Documentation links

- `[[project_session_checklist_2026-05-14]]` (P1 task; this finding closes it as honest-negative-data-not-present)
- `[[project_layer2_cmt_methodology]]` (sibling Layer-2 axis; same probe-protocol blocker)
- `[[feedback_intellectual_honesty_first]]` (honest-negative reported as a deliverable, not as a failure)
- `[[feedback_verify_summary_stats_against_raw]]` (the canonical incident; this finding adds a parallel "verify analysis dimensionality matches data dimensionality" lesson)
- `[[project_harmonic_compute_paradigm_clean_room]]` (paradigm framing; "threshold/criterion/cutoff" not "gate" — adhered to throughout)
- `[[project_completion_latch_primitive]]` (the dataset that will likely be the first polarization-analyzable JJ-class result)
- `[[project_seven_fold_spectral_lock_jj]]` (the most diagnostic single test for polarization signature)
- `[[project_directional_channel_memory_pivot]]` (sibling axis sharing the vector-probe data dependency)
- Companion finding `18_test_bicone_antibonding_2026-05-14.md` (the bicone DC-collapse precedent — same lesson at scalar-magnitude level)
- Companion finding `24_cmt_v2_probe_weighting_2026-05-14.md` (carries forward the E_z phase-preserving probe as a blocker; polarization is the vector generalization)
- CANONICAL_STATE entry to update: "Polarization-resolved JJ analysis (P1)" → blocked on next-generation FDTD output protocol; tagged for first vector-probe JJ batch

## Sources

### External

None. This is a pure data-availability audit on internal artifacts; no external references invoked or required.

### Internal

- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_14_pull/jj_fingerprints.pkl` — the 682-config pickle audited
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_13_pull/jj_fingerprints.pkl` — the 419-config earlier pickle (same schema; same scalar-only verdict)
- `/root/tpu_resim_2026_05_09/results_test_jj/` — 101 sampled per-config result directories (uniform 9-`.npy` schema; all squared-magnitude spectra)
- `/root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` — the producer; `full_phase1` scope; lines 442–503 are the load-bearing recording loop
- `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py` — engine v2 with `field_component_at` (lines 319–341) and `field_vector_at` (lines 343–353); both added 2026-05-14, post-dating the JJ run
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/engine_gaps.md` — the gap catalogue that motivated the new probes
- `/root/tpu_resim_2026_05_09/{test_jj_cl_1_fink_mirror.py, test_jj_dir_1_fmo_ladder.py, test_jj_dir_2_knacci_crow.py, test_jj_dir_3_delay_loop.py, test_jj_cycle_prism11_steadystate.py, test_jj_bicone_resim_symmetric.py}` — six follow-up scripts that already adopt the vector probes; none yet executed (results directories empty or absent)
- `/root/tpu_resim_2026_05_09/results_test_jj_cl_1_fink_mirror/` — empty directory (Fink mirror test queued, not yet run)
- Companion finding doc `tests/lookup_findings/24_cmt_v2_probe_weighting_2026-05-14.md` (carries the sibling probe-protocol blocker)
- Companion finding doc `tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md` (the |E|-vs-Ez precedent incident)

---

## Maintenance log entry (to append to BIBLIOGRAPHY.md)

```
- 2026-05-14 (polarization-resolved analysis on existing JJ pickle — honest negative, data not present): `29_polarization_resolved_analysis_2026-05-14.md` landed. **No new external slugs.** Pure internal data-availability audit. **Headline finding (honest negative):** the 682-config JJ pickle (`data/2026_05_14_pull/jj_fingerprints.pkl`) and its per-config `.npy` artifacts (`results_test_jj/<config_id>/{vert_spec_*, joint_spectrum, global_spec, baselineA/B_*}`) contain ONLY squared-magnitude spectra `|FFT(|E|)|²` derived from `field_magnitude_at` scalar probes. No Ex, no Ey, no Ez signed-component data anywhere. The producer (`test_jj_fibonacci_stack.py` `full_phase1` scope) ran 2026-05-12, two days BEFORE the phase-preserving `field_component_at` / `field_vector_at` probes were added to the engine (2026-05-14). Polarization analysis (Stokes parameters, polarization fraction, ellipticity, cross-cavity polarization correlation) is structurally impossible on this dataset — it's a missing-dimensionality problem, not a missing-feature problem. **No FDTD re-run launched** (per task time cap and the explicit Step 4 honest-negative branch). **What would unlock the analysis going forward:** (a) probe Ex/Ey/Ez (and ideally Hx/Hy/Hz for Poynting) per probe per sample; (b) persist complex FFT not just `|FFT|²`; (c) consider Ex/Ey-injection or circular drive sweeps to exercise polarization-mixing physics. Six follow-up scripts already use the vector probes (test_jj_cl_1_fink_mirror, test_jj_dir_1/2/3, test_jj_cycle_prism11_steadystate, test_jj_bicone_resim_symmetric); none yet executed. Polarization analysis re-queues at the first JJ-class batch that lands with vector-probe output. Sibling axis: this is the vector generalization of the E_z-vs-|E| phase-preserving-probe blocker carried forward from finding 24.
```
