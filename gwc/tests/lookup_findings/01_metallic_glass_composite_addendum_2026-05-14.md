# Addendum: composite-architecture reframe — crystalline frame + amorphous internal

**Status:** Second-pass research exploration. NOT a design criterion. No code or canonical state was modified.
**Date:** 2026-05-14
**Parent doc:** `01_metallic_glass_2026-05-14.md` (do not edit — comparison of unprompted-first vs prompted-second is the experiment).

---

# Reference to first-pass conclusion

The first pass concluded: cipher Prediction #12 + PE.1–PE.5 are written but unrun; metallic glass is the **resonance refuser** (broadband decoherence sink, no clean eigenmode anywhere on the dim_context axis); for **resonance concentration**, a Frank-Kasper / 600-cell-approximant *crystalline* phase of the same composition beats the BMG. Eckert's BMG composites ([ref:eckert-bmg-composites]) were flagged as the closest existing match for a "crystalline frame + amorphous internal architecture" hybrid, but the framing was not pursued.

# The user's composite framing

Borrowing directly from the glass-plasma-glass coupling node ([[project_glass_plasma_coupling_node]]) and the framerate resonance chamber ([[project_framerate_resonance_chamber]]): a **crystalline metal frame** (clean cipher archetype, locked dim_context, high-Q anchor) holds an **internal continuous network of metallic glass** (cipher-unresolved continuum, no competing archetype, broadband mode density). Drive it the same way the plasma chamber is driven (f, A, t). Solid-state, room-temperature analog of the glass-plasma sandwich.

# Five answers

**1. Does the composite framing change the first-pass conclusion?**
Partially. The first pass treated suppression and concentration as separate use-cases; the composite says *they are complementary in one chamber*. Argument for: the frame supplies the eigenvalue-clean primary mode; the internal BMG fabric has no archetype to defend, so it absorbs side-modes the frame would otherwise re-emit incoherently. Predicted result: cleaner Q at the anchor frequency AND broader rejection in the side-bands. Argument against: the BMG is a continuum with finite VDOS overlap with the frame's mode — it can leak the frame's resonance too, not just the side-bands. Net: composite plausibly beats monolithic crystalline at narrow-band Q-by-rejection, but only if the BMG's eigenvalue gap (PE.1) is *wider than* the frame's drive band. Empirical, untested, falsifiable. Confidence: medium.

**2. {2,3} mapping for this composite.**
Frame as {3} concentrator and network as {2} transport holds at first order — concentration at frame vertices, lateral relay through the amorphous fabric — but the cleaner reading uses [[project_factor3_concentrator_hypothesis]]: the frame's {3}-vertices supply mass-coupling sites and the BMG provides the {2}-cycle relay path between them, exactly the photon "consume" topology in `05_photon_consumption_geometry`. Caveat: a Frank-Kasper-template BMG (Mackay-cluster local order, [ref:sadoc-mosseri-1999]) carries residual {3,3,5}-icosahedral structure at the cluster scale, so it isn't purely {2} — it is **biased {2}** with a {3,5} undertone. That undertone may be a feature (matches the high-Tc 2,3,5 fingerprint cluster, `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q14) or a leak channel.

**3. Internal-network topology — pick the strongest 2.**
(a) **Mackay-cluster random close-pack network** (cipher-aligned): same {3,3,5}-derived clusters as ideal BMG, percolating disordered backbone, no long-range translation. Predicted behavior: high VDOS overlap with a {7}/{11}/{13}-prism frame because the {3,5} undertone supplies broadband {2}-relay between frame vertices without competing archetype. Strongest cipher pick.
(b) **Quasiperiodic Penrose-like {5}-fold tiled network** (Anderson-localizing, [ref:anderson-1958]): rotational long-range order, no translation, {5}-frustration overtone. Predicted behavior: confines side-modes by Anderson localization rather than absorbing them, narrowing the rejection band but raising frame Q. Riskier — the {5} order will compete with the frame archetype, especially if the frame is a {7}-prism (no harmonic relation, mismatched localization).
Mesh and pure-fractal topologies underperform both because mesh has artificial periodicity (re-introduces a side-mode) and fractals have no preferred scale to relay between frame vertices.

**4. Specific composite candidates ranked by cipher reasoning.**
(i) **{7}-fold Ti prism frame + Vitreloy 1 (Zr-Ti-Cu-Ni-Be) network** — Ti at HCP plateau-start ([[project_overtone_amplification_signal]]), {7}-prism is the BW-lock/drive-invariant primitive (`tests/test_jj_comprehensive_2026-05-13.md` §7), Vitreloy carries Ti as a network former so frame/network share an eigenvalue family without identity. Best cipher fit.
(ii) **120-cell-projected Au shell + Au-Si BMG (Duwez composition) network** — Au at FCC d10, 120-cell is the only validated 4D primitive, Au₇₅Si₂₅ is the field-origin BMG. Tests the 4D-projected anchor + amorphous interior pairing.
(iii) **Bicone-35° Pd frame + Pd-Ni-P network** — Pd-Ni-P is the Inoue-rule-clean BMG, bicone gives the 3428× concentration ([[project_hpc027_028_patent_data]]). Highest *concentration*, weakest eigenvalue clarity.
(iv) **{3,3,5} icosahedral Au frame + Pd-Ni-P** — most theoretically pure (frame and network share the 600-cell template) but icosahedral metal frames are not lab-mature; closest physical proxy is an Al-Cu-Fe icosahedrite shell.

**5. Falsifying FDTD experiment.**
Drive a {7}-fold prism frame at its BW-lock band with three internal fills: (a) vacuum, (b) monolithic crystalline same-element fill, (c) random-close-pack BMG-network fill (vertex randomization within radius bounds, statistically averaged). Measure (1) primary-mode Q at the prism's BW-lock frequency, (2) integrated side-band leakage in a defined ±20% window, (3) leakage localization (boundary vertices vs distributed). Composite hypothesis predicts: case (c) shows **higher Q than (a) and (b) AND lower side-band leakage than (b)** — the BMG fill quenches the frame's spurious crystalline-fill modes without eating the primary. Falsified if (c) Q ≤ (b) Q, or if side-band leakage in (c) ≥ 0.5 × (b). Engine extension required: the amorphous-cell builder flagged in first-pass open question #3 is the same patch needed for this test — it is a single FDTD test that decides between monolithic-crystalline and composite architectures.

# Verdict — does this change the first-pass recommendation?

Conditional yes. The first pass remained correct in isolation (BMG = suppressor, FK-approximant crystalline = concentrator), but the composite **collapses the either-or into a both-and** that the first pass did not consider. The Frank-Kasper-network-inside-{7}-prism-frame is the strongest predicted device, and its existence as a target is justified by direct analogy to the [[project_glass_plasma_coupling_node]] architecture already in the project memory. Recommended next step is the falsifying FDTD test in §5, gated on the amorphous-cell engine extension.

# Sources

- First-pass doc: `01_metallic_glass_2026-05-14.md`
- Composite-architecture analog: [[project_glass_plasma_coupling_node]]; `tests/test_jj_wall_plasma_description.md`
- Plasma engineering precedent: [[project_cipher_plasma_engineering]], [[project_framerate_resonance_chamber]]
- Cipher mechanics cited: [[project_eigenvalue_susceptibility]], [[project_overtone_amplification_signal]], [[project_factor3_concentrator_hypothesis]], [[project_hpc027_028_patent_data]]
- 600-cell template / BMG: [ref:sadoc-mosseri-1999], [ref:elser-sloane-1987], [ref:kleman-sadoc-disclination], [ref:eckert-bmg-composites], [ref:johnson-1999], [ref:klement-willens-duwez-1960]
- Localization route: [ref:anderson-1958]
- {7}-prism BW lock: `tests/test_jj_comprehensive_2026-05-13.md` §7 — slug `[ref:gwc-test-jj-comprehensive-2026-05-13]`
- High-Tc {2,3,5} fingerprint: `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q14 — slug `[ref:gwc-619-shape-questions]`

## To add to BIBLIOGRAPHY.md

No new external references introduced beyond those already slugged in `BIBLIOGRAPHY.md`. The `Used in:` field for the following slugs should be appended with `01_metallic_glass_composite_addendum_2026-05-14.md`:
- `[ref:sadoc-mosseri-1999]`
- `[ref:elser-sloane-1987]`
- `[ref:kleman-sadoc-disclination]`
- `[ref:eckert-bmg-composites]`
- `[ref:johnson-1999]`
- `[ref:klement-willens-duwez-1960]`
- `[ref:anderson-1958]`
- `[ref:gwc-test-jj-comprehensive-2026-05-13]`
- `[ref:gwc-619-shape-questions]`
