# Circuit Language Layer 1 — review against the prism-family Chebyshev finding (2026-05-14)

# Question

The 2026-05-14 prism-extended JJ analysis ([ref:gwc-test-jj-prism-extended-2026-05-14]) shows the dominant ratio `2·cos(2π/7) = 1.247` over-represented in **every** prism (prism_7 7.86 %, prism_11 7.38 %, prism_13 7.46 %, vs octa 5.37 %, bicone 1.98 %). 5-13 framed this as {7}-special; 5-14 shows it is *prism-class generic*. The 1.247 value is the **second-order** Chebyshev `2·cos(2π/7)`, not the first-order `2·cos(π/7) = 1.802` the 5-13 doc claimed. **Does Layer 1 need updating?**

# Layer 1 current state (what it says now, with quotes)

Canonical: `/root/rhetroiluso/project_prometheus/time_ledger_theory/lattice_circuit_geometry/circuit_language_v3.txt`, lines 33-41:

> **Layer 1: COMPONENTS (Single Shapes — 13 foundational + 3 overtone)**
> Each shape × (f, decoh) → 7-vector mixture over the seven.
> A "dominant signal label" (11-type vocabulary: OSCILLATE, FOCUS, CHANNEL, DISTRIBUTE, POLARIZE, TWIST, LAYER, CONVERT, FRUSTRATE, TRAP, CIRCULATE) is assigned per shape based on the characteristic structure of its 7-vector across the sweep.

components.json has 16 entries; `prism_7fold`, `prism_11fold`, `prism_13fold` are all absent (verified). Closest: `dipyramid_7fold` / `dipyramid_9fold`, both OSCILLATE, "Awaiting sweep verification." `theory/LAYER_1_components.md` line 81: *"prism_11fold, prism_13fold, dipyramid_12fold — GWC-validated, not currently in Layer 1."*

The "Layer 1 SOLIDLY ESTABLISHED, 3-axis classification" line in `[[project_geometric_circuit_language]]` memory is **outdated** — that memory describes v1/v2; v3.txt lines 64-71 retire single-classification. Today's Layer 1 is a mixture-decomposition layer with derived dominant labels.

Question **D4** in `[ref:gwc-circuit-language-v3-questions-2026-05-11]` already flagged the gap: *"{7,11,13}-fold symmetry is NOT explicitly represented."* **A7** mapped FRUSTRATE → 5-fold via `rot_05, rot_10`. **No Layer -1 archetype keys on `rot_07, rot_11, rot_13`.** The {N≥7}-fold prisms have neither a Layer 1 entry nor an archetype distinguishing them from the {5}-fold FRUSTRATE basin.

# Five answers

**1. What does Layer 1 say about prisms?** Only `trigonal_prism` (N=6, LAYER) is in components.json. {7,11,13}-fold prisms are absent. Layer 1's FRUSTRATE label is the only landing zone, but its top features (`rot_05, rot_10`) don't individually distinguish {7,11,13}-fold. The symmetry axis collapses to ISOTROPIC / ANISOTROPIC (v3 line 70) and does not name N.

**2. Does the finding require a new classifier dimension?** **No new top-level axis.** The 3-axis frame and 7-vector mixture can absorb it, but neither carries the **drive-invariance** metric the JJ test measured. That is a **fourth descriptor** — "spectral lock CV" — distinguishing prism_{7,11,13} (2.8-7.1 % pooled) from octahedron (111.6 %) and bicone (59.2 %). Recommend adding `bw_lock_cv` as a per-shape sweep-aggregate field in components.json. The Chebyshev attractor is best captured as a **prism-class** metadata field, not as N-specific archetypes.

**3. Is there a layer-1 prediction the data confirms or refutes?** Layer 1 had no explicit prediction that prism_7 and prism_11 should share a signature. D4 predicted FRUSTRATE-dominance or new archetypes. Data shows a drive-invariant Chebyshev attractor **generic across N**. **Partially refuted:** FRUSTRATE-as-catch-all under-discriminates, and the Test Z path (Q-doc line 1003, proposing N-specific archetypes) is now wrong-headed — it would miss the cross-N generic attractor. Recognize **PRISM-CLASS** as a family with a shared spectral signature.

**4. Recommended edits to circuit_language_v3.txt** — *proposals only.* See below.

**5. Is the math correction load-bearing for Layer 1?** **No — labeling fix only.** v3.txt has no `2·cos` references (verified). Correction is load-bearing for: (a) the 5-13 JJ doc (annotated in BIBLIOGRAPHY), (b) the proposed memory rename `project_seven_fold_fibonacci_attractor` → `project_prism_chebyshev_attractor`, (c) `project_hpc039_heptagonal_resonance` memory's secondary-harmonic line. Layer 1 inherits only if/when prisms land in components.json with attractor as class metadata.

# Recommended edits to circuit_language_v3.txt (precise — do NOT apply)

**Edit 1 — line 33:**
- From: `Layer 1: COMPONENTS (Single Shapes — 13 foundational + 3 overtone)`
- To: `Layer 1: COMPONENTS (Single Shapes — 13 foundational + 3 overtone + prism family pending: prism_7/11/13fold)`

**Edit 2 — new bullet after line 78** (end of "WHAT v3 SUPERSEDES IN v1/v2"):
> v1/v2 had no concept of drive-invariant spectral envelope. The prism family (prism_7/11/13fold) shows BW std/mean = 2.8-7.1 % across (f, decoh, topology) vs octahedron 111.6 %, bicone 59.2 %. This 'spectral lock CV' is a per-shape sweep-aggregate v3 should expose in components.json (proposed field: bw_lock_cv). Source: [ref:gwc-test-jj-prism-extended-2026-05-14].

**Edit 3 — new bullet after line 122** ("CURRENT WORK QUEUE → ACTIVE"):
> - Prism family characterization (prism_7/11/13fold): three GWC-validated primitives absent from components.json. JJ phase 1 (2026-05-14) shows a shared drive-invariant Chebyshev attractor at 2·cos(2π/7) = 1.247, generic across N (not {7}-special). Proposed Layer 1 signal label: LOCK. Pending: per-shape 7-vector extraction to decide whether one Layer -1 archetype covers all three or a new archetype is needed.

**Edit 4 — new item 6 in "KEY HOLDS"** (after line 112):
> 6. NEVER label a high-N rotational signature as {N}-special until tested against neighboring N. The 5-13 framing of '2·cos(π/7) is {7}-special' was wrong on two counts (Chebyshev order AND specificity); the actual signature is 2·cos(2π/7), generic across the prism family. Test on prism_{N-2} and prism_{N+2} before committing.

**Edit 5 — no math-label fix needed in v3.txt** (no `2·cos` references). Belongs in: (a) the 5-13 JJ doc (annotated in BIBLIOGRAPHY), (b) `project_hpc039_heptagonal_resonance` memory addendum, (c) renaming proposed memory `project_seven_fold_fibonacci_attractor` → `project_prism_chebyshev_attractor`.

# Sources

- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — `tests/test_jj_prism_extended_2026-05-14.md`. Prism-extended Chebyshev finding, drive-invariance metric, corrected ratio labels.
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — 5-13 mid-flight JJ analysis. Source of the {7}-special framing now corrected.
- `[ref:gwc-circuit-language-v3-questions-2026-05-11]` — `cross_project_analyses/circuit_language_v3_questions_2026-05-11.md`. D4 / A7 flag the {7,11,13}-fold gap; A1 notes the NMF rank elbow is unaudited (relevant if an 8th archetype is proposed); Test Z (line 1003) is now superseded.
- Canonical v3: `/root/rhetroiluso/project_prometheus/time_ledger_theory/lattice_circuit_geometry/circuit_language_v3.txt` (Layer 1 def lines 33-41, supersession 58-78, queue 115-130).
- Canonical theory: `theory/LAYER_1_components.md` (16-entry set, prism gap at line 81); `theory/LAYER_MINUS_1_seven_expressions.md` (FRUSTRATE at line 15).
- Canonical data: `websites/prometheusresearch.tech/circuit-language/data/components.json` (16 entries, no prism_7/11/13fold).
- Memory: `[[project_overtone_amplification_signal]]`; `[[project_geometric_circuit_language]]` (34 days old, describes v1/v2 — outdated for current Layer 1).

## To add to BIBLIOGRAPHY.md

- **`[ref:gwc-test-jj-prism-extended-2026-05-14]`** — `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_prism_extended_2026-05-14.md`. Internal (GWC test analysis). Status: internal / fully-read. Notes: 681-config full-sample analysis. § 1b drive-invariance ladder, § 3 corrected Chebyshev table (2·cos(2π/N) family), § 8 pre-reg scorecard (5 hits, 1 partial). Supersedes the {7}-special framing of `[ref:gwc-test-jj-comprehensive-2026-05-13]`.
- **`[ref:gwc-circuit-language-v3-questions-2026-05-11]`** — `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/circuit_language_v3_questions_2026-05-11.md`. Internal (cross-project Q catalog). Status: internal / fully-read. Notes: 80-question audit of v3. D4 / A7 / A8 / G6 flag the high-N rotational gap; Test Z (line 1003) proposed N-specific FRUSTRATE archetypes — the 5-14 finding refutes that path.

Update `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]` → append `07_circuit_language_layer1_chebyshev_review_2026-05-14.md`.
