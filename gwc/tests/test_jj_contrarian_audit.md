# Test JJ — Contrarian Audit (pre-launch)

**Audit principle:** assume the test is wrong. Each item below is a SPECIFIC way the result could mislead us — either because the sim measures the wrong thing, the analysis manages the result toward a desired conclusion, or a hidden parameter dominates.

**Verdict legend:** ✅ resolved | ⚠️ partial (note caveat) | ❌ unresolved (blocker)

## Class 1 — Is the test measuring what we think it is?

### A1.1 — Is the "joint" probe actually a joint measurement?
The `joint_field` probe is a single point at `mid = ((c_A_x + c_B_x)//2, c_A_y, c_A_z)`. For aperture-coupling this is INSIDE THE APERTURE; for near-field this is in the vacuum gap; for shared-wall this is INSIDE THE SHARED WALL itself.

**Concern:** for shared-wall topology, the midpoint lies in the PEC wall and the E-field there is zero by construction. We'd be reading noise/leakage, not joint mode.

**Verdict:** ❌ unresolved — must reposition the joint probe per-topology.

**Fix:** For shared-wall, joint probe = a point slightly OUTSIDE the shared wall but inside one of the cavities' edge region. For aperture, midpoint is correct (inside aperture). For near-field, midpoint is correct (in gap).

Add a `joint_probe_for_topology(topology, c_A, c_B, walls_mask)` function that returns a valid probe coordinate (must be in vacuum / inside cavity, not in PEC).

### A1.2 — Is "R1_ADDITIVE prediction" computed in the same regime as the joint observation?
Currently: `r1_pred = baseline_A["joint_spec"] + baseline_B["joint_spec"]`. The baselines run with `mid = (NX//2, NX//2, NX//2)` — the GRID center, not the cavity center. So baseline_A's "joint_spec" is sampling outside the cavity (where no field is). Then we add two of these zero-ish spectra → tiny number → divide → bogus cos-distance.

**Concern:** the R1_ADDITIVE baseline is structurally meaningless because it samples a probe location that has no defined meaning for isolated cavities.

**Verdict:** ❌ unresolved blocker.

**Fix:** The R1_ADDITIVE prediction should compare the joint VERTEX SPECTRUM (vert_spec_A + vert_spec_B from joint sim) to the SINGLE VERTEX SPECTRUM (vert_spec from baseline). NOT the midpoint probe. Or alternatively: for each shape's baseline, compute the spectrum at the SAME relative position the joint probe samples — but for a single cavity, the joint probe is OUTSIDE the cavity entirely. Cannot meaningfully compare.

Correct R1 comparison: compare PER-CELL vertex spectrum from coupled sim (vert_spec_A from joint) vs single-cell vertex spectrum (vert_spec from baseline_A). If they differ by cos > threshold, cell A has been perturbed by cell B's presence. Sum perturbations across cells = the emergence signature.

### A1.3 — Is the F-2 injection actually F-2 in our pair geometry?
F-2 protocol = 3 source points coherent, located at 3 of the cavity's vertices. In `run_pair_sim`, we inject at `vert_pos_A[0], vert_pos_A[1], vert_pos_A[2]` (and same for B). But the vertex order in the verts array is arbitrary — for octahedron we may inject at (+x, -x, +y) (3 mutually orthogonal vertices) which IS the F-2 configuration. For other shapes (e.g., prism_7), the first 3 vertices may all be on the top heptagonal face — NOT orthogonal, NOT F-2.

**Concern:** F-2 protocol isn't consistent across cell types in this script. Each shape needs an F-2-compliant injection-vertex selection.

**Verdict:** ⚠️ partial — Test T accepted this same behavior because it ranks the shape's response under whatever drive geometry the vertex-order picks. For our purposes (extracting fingerprints), the inconsistency is acceptable IF we hold injection-vertex-selection constant across the pair joint vs the singles baseline. We do (vertex order is deterministic). So the comparison is fair even if the absolute drive geometry isn't canonical F-2 for all shapes.

**Action:** document in the audit note that "F-2-compliance" is per-shape determined by vertex order, and the comparison is internally consistent across joint vs baselines.

### A1.4 — Drive injection adds to `sim.Ez` only. What about Ex / Ey modes?
The injection only adds to `sim.Ez[ix, iy, iz] += sig`. This injects only Ez polarization. The cavity will respond preferentially to z-polarized modes; modes with E in xy may be undercoupled.

**Concern:** Fingerprints from Ez-only injection may differ from a true F-2 omnidirectional drive. Per-shape comparison is still valid (same drive geometry), but the absolute fingerprint character is biased toward Ez modes.

**Verdict:** ⚠️ partial — matches Test O / Test T convention. Acceptable for cross-config comparison; flag for the joint analysis that we're seeing the Ez-cavity response, not a fully isotropic cavity response.

## Class 2 — Is the analysis "managing" the result?

### A2.1 — Cosine distance is on UNNORMALIZED spectra unless explicitly normalized.
`cos_distance` does normalize internally (divides by norms). But `joint_n = normalize_spectrum(joint)` is called BEFORE `cos_distance(joint_n, r1_n)` — so it's normalized twice. That's redundant but not wrong.

**Concern:** Cosine distance compares SHAPE not MAGNITUDE. Good for fingerprint comparison. But if the cavity Q changed (more / fewer modes excited) — we might miss a magnitude-only effect that's physically real.

**Verdict:** ⚠️ partial. The fingerprint metric `joint_total_energy` is also captured separately, so we can see magnitude shift. Good.

**Action:** Add a magnitude-only metric: `magnitude_ratio = joint_total_energy / r1_total_energy`. If ≠ 1, R1_ADDITIVE underpredicts/overpredicts the joint energy regardless of shape — that's its own signature.

### A2.2 — Peak-finding noise floor of -30 dB hides low-amplitude modes.
`find_top_peaks` uses `noise_floor_db=-30`. This means peaks at <0.1% of the dominant amplitude are dropped. For a heavily-coupled joint mode where the dominant peak shifts up but secondary peaks shift down by 20-30 dB, we'd miss the secondary peak shift entirely.

**Concern:** The peak-count fingerprint may be too coarse to detect subtle emergence.

**Verdict:** ⚠️ partial. The full spectrum is saved as `.npy` so we can re-derive fingerprints with finer peak-finding post-hoc. The on-line metric just shows the top peaks; the saved data is full-resolution.

### A2.3 — STEPS scaling has a 3× cap that may underservice decoh=0.5 sims.
`steps_for_decoh(decoh)` caps factor at 3.0. For decoh=0.50, factor would naively be 1/0.50 = 2.0, well under the cap. For decoh=0.40 → 1.67×. So the cap doesn't bite for our planned range (0.10 - 0.50).

**Verdict:** ✅ resolved (cap not active in our range).

### A2.4 — Hanning window in FFT biases against transients.
`spec()` applies a Hanning window before FFT. Steady-state ringing is well-preserved; transient signatures (early-cycle dynamics) are suppressed. For a coupled pair where one cell takes longer to reach steady-state (energy transferring from A → B), the early-cycle signature is exactly what we want to see.

**Concern:** Hanning may hide transfer dynamics.

**Verdict:** ⚠️ partial. Acceptable for fingerprint extraction (Test O / T precedent). Add a future enhancement: split the time series in halves and FFT each separately to capture transient vs steady-state.

### A2.5 — Single-point probes are noisy.
Each probe is one grid cell. For wave fields, single-cell readings can have substantial spatial-aliasing noise relative to a small-volume average.

**Concern:** Per-probe variance may inflate.

**Verdict:** ⚠️ partial. Multiple probes (vertex spectra + joint + 6 globals) provide redundancy. The aggregated vertex_spec (sum across all vertices) is much smoother.

**Action:** When deriving fingerprints, prefer aggregated/multi-probe spectra over single-probe.

## Class 3 — Are hidden parameters dominating?

### A3.1 — Cavity B grazes the +x grid edge at sep_R=2.3.
With c_B_x = 64 + 33 = 97 and R_CELLS=29, cavity B reaches x = 126 (1 cell from grid boundary at x=127). The wall extends to x=128 which clips into the grid edge.

**Concern:** Reflections from the grid boundary (zero-E boundary condition) directly into cavity B's volume could distort B's fingerprint.

**Verdict:** ⚠️ partial. Test O has the same geometry and worked. The PEC zero-E boundary condition is consistent with cavity walls being PEC. Effectively the grid boundary becomes an extension of the cavity wall.

**Action:** verify in audit-geometry dump that cavity B is fully enclosed by walls before touching the grid edge. Also consider sep_R=2.0 (slightly tighter) to give 3-cell breathing room.

### A3.2 — Aperture diameter at smallest setting (2 cells) is at the resolution limit.
At aperture_r=2 cells = 4 cells diameter, the aperture is on the edge of being resolved at all. The "coupling" through 2-cell radius may be dominated by FDTD discretization error.

**Concern:** Smallest-aperture configurations may not reflect physics, just numerics.

**Verdict:** ⚠️ partial. Aperture=0 (closed control) and aperture=4,6,8 are well-resolved. aperture=2 should be flagged as "marginal resolution" in results.

**Action:** drop aperture=2 from Phase 1 sweep; keep {0, 4, 6, 8} (4 levels). At 256³ promotion we can reintroduce aperture=2.

### A3.3 — Drive frequency at 0.75·f₀ is a Test O default, not specifically chosen for JJ.
Test O picked 0.75·f₀ because it's a sub-fundamental frequency that excites multiple cavity modes. For Test JJ where we sweep frequency in the teeter-totter, the f_A=f_B=0.75·f₀ smoke case is just one point.

**Verdict:** ✅ resolved — smoke is one point; full sweep covers Fibonacci ratios per the description.

### A3.4 — Each shape has a different `R_CELLS` if we don't normalize.
`R_CELLS` is hardcoded to one value, but the actual physical extent of e.g. prism_13 (after normalization to max-norm vertex) vs octahedron (max-norm vertex) differs. They both fit in the same R_CELLS = 29 sphere but their face-distances differ → effective cavity volumes differ.

**Concern:** When comparing pair fingerprints across shapes, the "cavity size" varies. Bigger effective volume = different mode density.

**Verdict:** ⚠️ partial. The `_compute_face_planes` extracts each face's distance individually, which is correct (each face properly placed at its scaled distance). What varies is the inscribed sphere radius — that's geometric and expected. Document it; don't fix.

### A3.5 — Random init state? Or zero init?
EMFDTD3D inits Ex/Ey/Ez/Hx/Hy/Hz to zeros. Drive provides energy. Reproducible.

**Verdict:** ✅ resolved.

### A3.6 — ConvexHull may fail on planar_hex_sheet.
planar_hex_sheet has 12 verts mostly at z≈0. `try ConvexHull → except → perturb` is in place. Will probably need the perturbation path. The perturbed hull faces may have non-physical face normals.

**Concern:** planar hex sheet may not produce a meaningful cavity in this FDTD framework.

**Verdict:** ❌ partial blocker for the 2D cell. Recommend: handle planar_hex_sheet specially — explicit cavity as a thin disc with hex outline, not via ConvexHull.

**Action:** Defer planar_hex_sheet to Phase 1b until we have a proper 2D-cavity builder. Run hex_prism in Phase 1.

## Class 4 — Is the test design pre-registering reproducible criteria?

### A4.1 — Pre-registration is in `test_jj_description.md` ✅
Predictions P1-P6 written before code, with explicit pass/fail thresholds.

### A4.2 — Are seeds set?
No RNG used in deterministic FDTD. ConvexHull perturbation uses `np.random.normal(0, 1e-6)` for degenerate cases — that's non-deterministic and could shift face normals slightly across runs.

**Verdict:** ⚠️ partial.

**Action:** seed numpy random at script entry: `np.random.seed(42)`.

### A4.3 — Are outputs versioned / dated?
Output dir is `results_test_jj/<config_id>/`. config_id encodes shape, topology, coupling, drive. No timestamp. If we rerun, files overwrite.

**Verdict:** ⚠️ partial.

**Action:** Add a `run_timestamp` field to meta.json. Optionally namespace results dir with a date suffix for production runs.

## Class 5 — Edge cases and failure modes

### A5.1 — What if joint_spec is all zeros?
`cos_distance` returns 1.0 for zero spectra. Output would show cos=1.0 → looks like "maximum emergence" — false positive.

**Concern:** Zero-field probe (e.g., joint probe inside a PEC wall) reports as "emergence."

**Verdict:** ❌ blocker once we add shared-wall topology.

**Action:** explicit check — if `joint_total_energy < epsilon`, mark fingerprint as `"invalid_zero_field": true` and exclude from emergence analysis.

### A5.2 — NaN / overflow in FFT.
If field magnitude explodes (numerical instability), spectrum has NaN. Cos-distance with NaN propagates NaN. Output reading would be NaN.

**Verdict:** ⚠️ partial.

**Action:** explicit NaN check before saving fingerprint; mark sim as `"diverged": true` for follow-up.

### A5.3 — File I/O collision in parallel execution.
If we launch 8 sims concurrently and they write to overlapping config_ids, files collide.

**Verdict:** ✅ each sim has unique config_id by construction (different shape, topology, drive). Parallel launch is safe.

### A5.4 — Memory blow-up at 256³ promotion.
Field arrays at 256³ = 256³ × 6 fields × 4 bytes = ~400 MB per sim. With 8 parallel sims = 3.2 GB. Likely fine on Hetzner.

**Verdict:** ✅ resolved.

## Summary of required fixes BEFORE Phase 1 launch

**Blockers (must fix):**
1. **A1.1 — joint probe topology-aware** (shared-wall probe must be outside PEC)
2. **A1.2 — R1_ADDITIVE compares PER-CELL VERTEX spectra (joint vs baseline), not midpoint** 
3. **A3.6 — planar_hex_sheet deferred** to Phase 1b
4. **A5.1 — explicit zero-field detection** flags invalid fingerprints

**Recommended (high-priority polish):**
5. A2.1 — add magnitude-ratio metric alongside cos-distance
6. A3.2 — drop aperture=2 from Phase 1; reintroduce at 256³ promotion
7. A4.2 — seed numpy random
8. A4.3 — add run_timestamp to meta.json
9. A5.2 — NaN guard

**Acceptable to defer:**
- A1.3 (F-2 per-shape vertex selection inconsistency)
- A1.4 (Ez-only injection — matches Test O/T convention)
- A2.4 (Hanning window)
- A3.1 (grid-edge grazing — matches Test O)
- A3.4 (per-shape volume difference — geometric, expected)

## Sign-off

This audit should be re-read after fixes are applied. The smoke test result will inform whether additional concerns surface from actual data behavior. After all blockers are fixed AND the smoke test produces sensible output, the test gets promoted from `unaudited/` to runnable Phase 1.
