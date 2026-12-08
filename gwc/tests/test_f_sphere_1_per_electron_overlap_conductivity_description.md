# F-SPHERE-1 — Per-electron sphere-overlap graph vs. electrical conductivity (Pre-registration)

**Status:** PRE-REGISTERED 2026-05-20. User sign-off received on Sections 2 through 7 as written. Sphere-sizing rule + conductivity reference + connectivity metric + verdict gates are LOCKED and CANNOT be changed after the first test run is initiated. Per `[Test Description First]`.

**Slug:** `f_sphere_1_per_electron_overlap_conductivity`
**Project:** Geometric Wave Compute / cipher v12.5-and-beyond
**Author:** GWC / cipher team
**Discipline anchors:**
`[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_per_electron_not_block_shell]]`, `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_findings_documentation_protocol]]`, `[[feedback_analysis_documentation_protocol]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_verify_summary_stats_against_raw]]`.

---

## 1. Hypothesis under test (one paragraph)

The cipher's per-electron position prediction implies a sphere-overlap network when each electron is given a fixed-radius QFT-derived sphere. For elements where this network has dense connectivity in the *surface* subgraph (electrons farthest from the nucleus), the element should be a better electrical conductor — surface electrons are the carriers, and surface connectivity is the analog of tight-binding hopping integral `t`. For elements where the surface subgraph is sparse (electrons mostly isolated, or only connected through paths that traverse the dense core), the element should be a worse conductor. Operationalized via Spearman rank correlation ρ between **surface-subgraph mean degree** (cipher prediction) and **log₁₀(electrical conductivity at 298 K)** (CRC Handbook reference). VALIDATED at ρ ≥ 0.60 AND surface-degree-ρ exceeding both `valence-electron-count-ρ` and `1/ionization-energy-ρ` baselines by ≥ 0.20. HONEST_NEGATIVE at ρ < 0.30. ANTI_DIRECTION at ρ < 0.00.

---

## 2. Cipher position extraction — LOCKED

Per `[[feedback_cipher_per_electron_not_block_shell]]`: extract **per-electron** 3D positions; do NOT aggregate at the subshell or block level when feeding the graph.

### 2.1 Position rule

For each element Z in {1, 2, ..., 92} (Z ≤ 92 limit so we restrict to non-superheavy and have CRC conductivity data):

1. Load `ElementV13` via `_v13_common.load_element_v13(Z)`. This gives the list of filled shells in Aufbau order.
2. For each shell `sh` in `el.shells`, with `K_ladder_position = sh.K_ladder_position`:
   - **Rung radius:** `R_rung = K_NACCI_LADDER[K_ladder_position]` (i.e., element of [2, 3, 5, 8, 13, 21, 34]; capped at last rung for K_pos ≥ 6)
   - **Per-electron positions:** `positions_in_shell = canonical_pts(sh.occupancy, r=R_rung)` — returns an `(occupancy × 3)` ndarray of 3D points on a sphere of radius R_rung, using cipher's polyhedral catalog (tetrahedron, octahedron, cube, icosahedron, Fibonacci fallback for n outside the catalog).
3. Concatenate all `positions_in_shell` arrays into a single `(N_electrons × 3)` array `P_Z` for element Z. **No shell labels carried forward into the graph.**

### 2.2 What this is and isn't

- ✓ Each electron is an independent 3D point. The graph is per-electron.
- ✓ The position scheme uses cipher's K-nacci ladder for radii and cipher's polyhedral catalog for azimuthal/altitudinal placement. No Pauli/IUPAC imports.
- ✗ Not real Ångströms. The K-nacci ladder is dimensionless cipher-native; conductivity correlation is on RANK, not absolute distance.
- ✗ No per-electron sphere-size variation. All spheres are the same radius (Section 3) — variation in overlap density comes from cipher positions only.

---

## 3. Sphere sizing — LOCKED

Per user 2026-05-20 morning: "QFT should give us an idea of how large the sphere should be." Translating: the QFT-natural per-electron length scale is the Compton wavelength λ_C = h/(mc). Crucially, λ_C is invariant per electron, which matches cipher's "Compton clock is invariant" carrier framing in `[[compton-debroglie-cipher-filter-reframing]]`. This pre-reg uses a **single fixed dimensionless sphere radius** for all electrons across all elements.

### 3.1 Radius rule

**Sphere radius `r_sphere = 1.0`** in cipher-native units.

Rationale (descriptive, not load-bearing for the verdict):
- The smallest K-nacci rung spacing is between rungs 0 (radius 2) and 1 (radius 3) = spacing 1. Setting `r_sphere = 1.0` means two electrons on adjacent rungs at the same azimuth would just touch at their sphere edges.
- This is the cipher-native analog of "Compton diameter equals minimum radial spacing." It commits the sphere size to a cipher primitive, NOT to a free parameter.
- One sphere radius for all electrons — no per-electron variation. Variation in graph topology comes entirely from position scheme.

### 3.2 Anti-formula-shopping commitment

If F-SPHERE-1 returns HONEST_NEGATIVE or INTERMEDIATE at `r_sphere = 1.0`, **the verdict stands**. Alternative sphere-sizing schemes (varying with K_ladder_position, or scaled by atomic radius, or using λ_dB) are NOT explored within this pre-reg. They are catalogued for a future separate pre-reg (F-SPHERE-2 candidates). The 0.5 weight, the 1.0 radius, the K-nacci ladder rungs — all are locked.

---

## 4. Surface subgraph definition — LOCKED

Per the hypothesis (surface electrons are the conduction carriers):

1. Compute distance from nucleus for each electron `d_i = ‖P_Z[i] - (0,0,0)‖`.
2. **Surface set S_Z:** electrons with `d_i ≥ median(d_*)`. (Top 50% by distance.)
   - Rationale: "surface" defined cipher-natively as the *outer half* of the electron cloud — not as "valence subshell." A heavy element has its 4f core electrons at K_rung 4 (radius 13) and its 6s valence at K_rung 5 (radius 21); the cipher gives the radial ordering directly without needing Pauli labels.
   - Why median, not top-25%: median is robust to atoms with few electrons (H, He) where any percentile cut becomes noisy.
3. **Surface subgraph G_surf:** vertices = S_Z, edges = pairs (i, j) where i,j ∈ S_Z AND `‖P_Z[i] − P_Z[j]‖ ≤ 2·r_sphere = 2.0`.

### 4.1 Primary connectivity metric — LOCKED

**`mean_degree_surface = 2 · |E(G_surf)| / |V(G_surf)|`** — average number of overlap edges per surface electron.

### 4.2 Secondary metrics (descriptive, not load-bearing for verdict)

Computed and reported but the verdict reads from `mean_degree_surface` only:
- Largest connected component size as fraction of |S_Z|
- Clustering coefficient of G_surf
- Number of isolated electrons (degree 0 in G_surf)
- Mean degree of the FULL graph (not surface-restricted) — for comparison

---

## 5. Conductivity reference — LOCKED (single source)

**CRC Handbook of Chemistry and Physics, 95th Edition (2014), Table "Electrical Resistivity of Pure Metals" + "Electrical Properties of Elements" sections.** Use values at 298 K (or nearest tabulated temperature).

- Convert resistivity ρ_R in Ω·m to conductivity σ in S/m via `σ = 1/ρ_R`.
- Take log₁₀(σ) as the response variable.
- **For non-metals with no CRC σ value: exclude from primary analysis.** Their cipher prediction is still reported but rank correlation runs on the metal subset.
- Tabulated count expected: ~50-60 elements with clean CRC σ values across the periodic table (mostly metals; some metalloids; gases excluded).

### 5.1 Locked element corpus

Element corpus = {Z ∈ [1, 92] : `summary.json` exists in `analyses/elements/<Z>_<Symbol>/` AND CRC σ tabulated AND not radioactive-only}. Expected ~55-65 elements; final count locked by data availability and reported in the finding.

**No corpus tweaking after first run.** If 5 elements are excluded for CRC missing data, those exclusions are reported; if removing one would shift the verdict, that's a sensitivity comment, not a re-run.

---

## 6. Baselines — LOCKED (for the relative-skill clause of the gate)

Two baselines required by the verdict gate. Spearman ρ computed against same log₁₀(σ) on same corpus:

1. **valence-count baseline:** ρ(valence_count, log σ) where `valence_count` = outer-shell electron count from `summary.json["filled_subshells"]`. This is the textbook prediction.
2. **1/ionization-energy baseline:** ρ(1/IE₁, log σ) where IE₁ is the first ionization energy in eV from NIST atomic-properties database (or CRC if NIST gap). Inverse so direction is positive (lower IE → higher σ expected).

The verdict gate for VALIDATED requires `mean_degree_surface_ρ - max(baseline_ρ) ≥ 0.20`. Beating the textbook prediction is what makes the cipher prediction non-trivial.

---

## 7. Verdict gates — LOCKED

Let `ρ_cipher = ρ(mean_degree_surface, log₁₀(σ))` on the locked corpus.
Let `ρ_baseline = max(ρ_valence, ρ_inv_IE)`.

| Verdict | Conditions |
|---|---|
| **VALIDATED** | `ρ_cipher ≥ 0.60` AND `ρ_cipher − ρ_baseline ≥ 0.20` AND permutation p < 0.01 |
| **INTERMEDIATE** | `0.30 ≤ ρ_cipher < 0.60` OR (`ρ_cipher ≥ 0.60` but does not beat baseline by 0.20) |
| **HONEST_NEGATIVE** | `0.00 ≤ ρ_cipher < 0.30` |
| **ANTI_DIRECTION** | `ρ_cipher < 0.00` |
| **DEBUG** | `len(corpus) < 30` OR `mean_degree_surface` constant across corpus (graph extraction broken) OR CRC parsing failure |

Permutation p computed via 10,000 shuffles of the conductivity column against fixed cipher predictions; report p_two-sided.

---

## 8. Output schema — LOCKED

Per `[[feedback_analysis_documentation_protocol]]`:

- `analyses/f_sphere_1_per_electron_overlap_conductivity/per_element_table.csv` — one row per element: Z, symbol, N_electrons, |S_Z|, mean_degree_surface, log σ_298K, valence_count, IE₁, secondary metrics
- `analyses/f_sphere_1_per_electron_overlap_conductivity/results.json` — ρ_cipher, ρ_valence, ρ_inv_IE, permutation p, verdict, corpus size, missing/excluded element list with reasons
- `analyses/f_sphere_1_per_electron_overlap_conductivity/scatter_cipher_vs_sigma.png` — scatter, locked corpus, no smoothing
- `analyses/f_sphere_1_per_electron_overlap_conductivity/run.log` — full reproducibility log
- `findings/<NN>_f_sphere_1_per_electron_overlap_conductivity.md` — finding doc per `[[feedback_findings_documentation_protocol]]` after verdict locks

---

## 9. Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Element corpus | Z ∈ [1, 92] with summary.json + CRC σ | locked Section 5 |
| Position extraction | `canonical_pts(sh.occupancy, r=K_NACCI_LADDER[sh.K_ladder_position])` stacked per shell | `_v13_common.py` |
| K-nacci ladder | [2, 3, 5, 8, 13, 21, 34], capped at index 6 | `_v13_common.py` |
| Sphere radius `r_sphere` | 1.0 (cipher-native units) | locked Section 3 |
| Edge rule | `‖p_i − p_j‖ ≤ 2 · r_sphere = 2.0` | locked Section 4 |
| Surface set rule | `d_i ≥ median(d_*)` | locked Section 4 |
| Primary metric | `2 · |E_surf| / |V_surf|` | locked Section 4 |
| Conductivity source | CRC Handbook 95th ed, 298 K | locked Section 5 |
| Baselines | valence_count from summary.json; 1/IE₁ from NIST | locked Section 6 |
| Permutation count | 10,000 | locked Section 7 |
| Random seed | 20260520 (date stamp) | locked Section 7 |

---

## 10. Two-context interpretation

Per `[[feedback_analysis_documentation_protocol]]`:

**Context 1 — within cipher-native framing.** F-SPHERE-1 tests whether the per-electron position scheme + fixed-radius sphere overlap captures real conductivity ordering. VALIDATED means cipher's geometric prediction independently outperforms the textbook valence/IE story. HONEST_NEG means the per-electron geometry doesn't track conductivity at the rank level — direction-finder per `[[feedback_falsifiers_are_direction_not_failure]]` for what cipher's electron positions DO predict.

**Context 2 — within the magnitude-axis-cluster reading.** This is the FIRST cipher test on the per-electron mapping axis after 3 F-MADELUNG-1 magnitude-axis failures. If F-SPHERE-1 also lands HONEST_NEG or ANTI, the per-electron mapping is on the wrong axis — direction redirects toward `[[fluid-band-photon-interaction]]` Track B (cymatic-fluid pump-probe) as the substrate where cipher's active-axis lives. If F-SPHERE-1 lands VALIDATED, the per-electron mapping rescues the cipher's prediction at atomic scale — direction redirects toward extending F-SPHERE-2/3 (varying sphere-sizing rules), bond-network molecular prediction, and the active-amplification follow-up.

---

## 11. Sign-off requirement

Per user 2026-05-20: "before we design any tests, I want to talk through these items to make sure we are cleanly and clearly capturing the ideas."

This pre-reg is DRAFT until user confirms Sections 2–7 specifically:
- §2 position extraction rule
- §3 sphere radius rule (r_sphere = 1.0 dimensionless)
- §4 surface set + connectivity metric
- §5 conductivity source (CRC 95th ed)
- §6 baselines (valence count, 1/IE₁)
- §7 verdict gates

Once user signs off, the doc moves from DRAFT to PRE-REGISTERED and execution proceeds with code that reads ONLY the locked rules.

---

## 12. Out of scope (separate pre-regs if pursued)

- F-SPHERE-2: varying sphere radii (λ_dB scaled by position, or Voronoi-derived)
- F-SPHERE-3: real atomic-radius scaling (imports periodic-table radii, separate epistemic axis)
- F-SPHERE-BOND: multi-atom sphere overlap → bond-strength prediction
- F-SPHERE-FLUID: cymatic-fluid substrate empirical anchor

These are catalogued for future work, NOT executed under F-SPHERE-1.
