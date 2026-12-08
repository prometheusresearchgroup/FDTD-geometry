# Test B1 — K2 Rank Test on Additional Cell-Layer Candidates

**Status:** Designed 2026-05-11. Awaiting launch.
**Pre-registration per [Test Description First] protocol.**

## Question

Does the F-2 + K2 protocol (3-source coherent drive + SVD of [N × spectrum_bins] readout) qualify any of the high-priority high-symmetry candidate shapes — cuboctahedron, icosahedron, C60 (truncated icosahedron), 24-cell, stellated octahedron — for promotion to the validated primitive roster?

The roster today has 7 validated primitives (bicone, octahedron, trig_pyramidal, square_planar from K2; prism_7/11/13, antiprism_8, dipyramid_12 partials from Test T). Patent 5/7's vocabulary depends on this roster being broad enough to act as a real ISA. Expanding from 7 to ~12 with shapes that have *different* point-group symmetries (truncated icosahedral, icosahedral, octahedral, 24-cell) tests whether the protocol generalizes outside the prism/dipyramid/bicone family, or whether it preferentially passes shapes that already align with the F-2 3-source drive geometry.

## Distinction from Test K2 and Test T

- **K2** ran 4 shapes from the bicone/octahedron/trig_pyramidal/square_planar set. Establishes the protocol; gave full rank on bicone and octahedron.
- **T** ran 6 prism/dipyramid/120-cell shapes — same family lineage as the K2 ones (axial symmetry around a single axis).
- **B1** runs 5 high-symmetry polyhedra with NO single dominant axis (cuboctahedron, icosahedron, C60, 24-cell, stellated octahedron). These have multiple equivalent axes; the F-2 drive ring picks one arbitrarily. Tests whether the rank result is axis-degenerate or genuinely captures the cavity mode set.

## Predictions (pre-registered)

**P1 (strong):** Cuboctahedron and icosahedron (12-vertex Archimedean/Platonic, high uniformity) will land in the PARTIAL-to-GOOD bracket: effective_rank_5pct/N in [0.5, 0.85]. Their mode density is high; SVs should taper rather than cliff.

**P2 (load-bearing):** C60 (truncated icosahedron, 60 verts) will have effective_rank_5pct ≫ 10 but rank_ratio_5pct < 0.5. Many vertices, but the icosahedral symmetry collapses many into equivalent classes — the protocol should detect mode redundancy as rank-deficiency relative to N.

**P3 (architectural):** 24-cell (16 verts in 3D projection per shape_verts.json — see "Engine gap" below; ideally 24 verts) will show effective_rank in the 6–14 range with mean cosine similarity 0.4–0.7. The 4D-projected geometry deforms the F-2 drive symmetry; result should differ from cuboctahedron despite similar vertex count.

**P4 (potential gap):** Stellated octahedron is non-convex. The current `build_polyhedral_cavity` uses face normals from a `ConvexHull` and assumes inside ↔ all faces' signed distance ≤ d. For non-convex shapes, this yields the convex hull (a cube for stella octangula), not the star. **If B1 runs stella octangula without modification, the result is the cube — not the stellated octahedron.** Report this as an engine gap rather than mislabel cube data as stella.

## Falsification criteria

- All five shapes drop below rank_ratio_5pct = 0.25: protocol is mode-density-limited and doesn't distinguish geometry; needs revisit before claiming Patent 5 expansion.
- Cuboctahedron and icosahedron produce identical fingerprints (cosine > 0.95 between their spec matrices flattened): the 12-vertex high-symmetry class is degenerate under F-2.
- C60 fails to run (FDTD blows up, hull build fails) within 60 min: scale gap, not a science result.

## Configuration

- **Shapes:** cuboctahedron, icosahedron, C60 (truncated icosahedron — generated canonically from `(0, ±1, ±3φ), (±1, ±(2+φ), ±2φ), (±φ, ±2, ±(2φ+1))` and even perms; 60 verts), 24-cell (canonical 24 verts: ±e_i and ½(±1,±1,±1,±1) projected to 3D), stellated octahedron (8 verts of two interpenetrating tetrahedra). Sources:
  - cuboctahedron, icosahedron, stella octangula → existing `shape_verts.json` (`/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/shape_verts.json`) IDs 17, 16, 260.
  - C60 → generated in-script (master.json `id=397` has only 36 verts, mislabelled; the canonical truncated icosahedron has 60).
  - 24-cell → generated in-script (3D projection of canonical 4D 24-cell; `shape_verts.json` `id=20` has 16 verts which is a 16-cell not a 24-cell).
- **Drive:** F-2 protocol, decoh = 0.10, drive_freq = 0.75 × f₀ = 1.125 GHz, 3 source points on a circle at R*0.5, in-phase.
- **Grid:** 128³, R_cells = 29.
- **Steps:** 3000, SAMPLE_EVERY = 2.
- **Readout:** per-vertex E-field magnitude time series. FFT, bin into 200 log-spaced bins, SVD of [N_verts × 200] matrix.

**Total runs:** 5 shapes × 1 run = 5 simulations. Estimated wall ~15 min on idle Hetzner, ~30 min under contention. C60 (60 verts) is the slowest because the per-step sampling loop is O(N_verts).

## Engine gap (sourced)

Stella octangula is non-convex; `build_polyhedral_cavity` in `tpu_resim_engine.py` uses face normals from `ConvexHull`. For an 8-vertex compound-of-two-tetrahedra, the hull is a cube. Running stella's vertex list through the existing builder yields a **cube cavity**, not a stellated octahedron. Two options:

1. Skip stella octangula in B1; document as `engine gap: non-convex cavity unsupported`. Patent 5 expansion will need it eventually.
2. Add a non-convex cavity builder (signed-distance from a union of two tetrahedra, OR boolean union of face half-spaces from each tetrahedron). Out of scope for B1; deferred.

**B1 will run shapes 1–4 (cuboctahedron, icosahedron, C60, 24-cell) and skip stella with a documented gap.**

## Analysis steps (pre-registered)

1. For each shape, extract: n_vertices, n_interior_cells, top-10 SVs, effective_rank_1pct, effective_rank_5pct, mean abs off-diagonal cosine similarity, n_unique_peaks_100mhz_bins, RMS dynamic range across vertices, wall time.
2. Verdict per shape: INDEPENDENT (rank_ratio_5pct ≥ 0.75, mean_cos < 0.5), PARTIAL (0.5–0.75 / < 0.7), DEGENERATE (< 0.5 / ≥ 0.7).
3. Update `primitives/validated.md` or `primitives/marginal.md` per verdict.
4. If any shape produces rank ≥ N/2 with cosine < 0.5, add to `PROGRAMMING_SURFACE.md` primitive vocabulary.

## Outputs

- Script: `/root/tpu_resim_2026_05_09/test_b1_k2_extended.py`
- Results: `/root/tpu_resim_2026_05_09/results_test_b1/test_b1_results.json`
- Findings narrative (post-run): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/findings/test_b1_synthesis.md`

## Linked work

- Patent 5 (`distinguishable states per cavity per cycle`) vocabulary expansion.
- Patent 7 (`linear vertex-count scaling`) widens fit basis from 7 to 11 shapes if all pass.
- Cipher v12 archetype mapping: cuboctahedron is the canonical FCC-{3} cipher node; icosahedron is {5}-Mercury; C60 is the {5}+{6} hybrid. Validating these as GWC primitives ties the cipher archetypes to a wave-compute substrate.
