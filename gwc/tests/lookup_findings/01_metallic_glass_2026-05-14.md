# Metallic Glass — Cipher / Circuit Framework Lookup

**Status:** Research exploration, NOT a design criterion.
**Date:** 2026-05-14
**Scope:** Map metallic glass onto the cipher v12 / circuit-language framework. Estimate feasibility, candidate metals, and gaps. No code or canonical state was modified.

---

# Question

Where does metallic glass appear in the cipher/circuit data, what does the framework predict about it, and could a "tuned crystalline metal" resonate more effectively than an amorphous glass?

---

# Prediction basis (what the framework already says)

The prediction is **explicit and pre-registered**, not invented for this lookup:

1. **Cipher Prediction #12 — Glass Formation and Eigenvalue Gap.**
   `/root/rhetroiluso/project_prometheus/sections/s09_predictions.txt`:
   > "Ease of glass formation should correlate with eigenvalue gap size computed by the cipher: larger gaps mean the system resists crystalline snap, staying amorphous more readily. ... Falsification: alloy systems with large cipher-derived eigenvalue gaps that readily crystallize under standard cooling rates."

2. **Pre-registered Test E (Predictions PE.1–PE.5).**
   `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/versions/v9/tests/REDLINE_PREDICTIONS_2026-04-02.txt`:
   - **PE.1** Glass formers have **large eigenvalue gaps** → cooling misses the resonance → glass.
   - **PE.2** Poor glass formers (pure metals) have **dense eigenvalue spectra** (BCC has 9 distinct eigenvalues — densest archetype, hardest to vitrify).
   - **PE.3** Bulk metallic glasses (Zr–Cu–Al–Ni) form by **mixing incompatible eigenvalue families** (HCP + FCC + FCC + FCC) so that **no single eigenvalue set satisfies all components** → frustrated crystallization.
   - **PE.4** T_g should track eigenvalue gap (SiO₂ huge gap → 1200 °C, BMG moderate → 400–600 °C, polymer small → ~100 °C).
   - **PE.5** Quasicrystals = intermediate cooling: the {3,5} (φ-family) local equilibrium beats the {2,3} global one before the latter can assert.

3. **Eigenvalue susceptibility framework (cipher v9 / `project_eigenvalue_susceptibility.md`).** Susceptibility hierarchy from Z alone: Diamond(1) < FCC(5) < HCP(7) < BCC(9). BCC's dense spectrum = "almost always finds a crystal", FCC = moderate GFA, Diamond = wide gap (matches SiO₂'s tetrahedral network in PE.1).

4. **Curved-space / 4D template — 600-cell / 120-cell.**
   `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (per-shape `found_in`):
   > "Sadoc–Mosseri 'Geometrical Frustration' (Cambridge 1999) uses **600-cell as the ideal curved-space template for metallic glasses and Frank-Kasper phases**." "Kleman–Sadoc disclination model of metallic glass."
   The 120-cell (its dual) is the only validated **4D-projected** primitive in GWC (`primitives/validated.md`, rank 34/56). The 600-cell template *is* the metallic-glass ground state in flat space — disclinations from curved → flat space produce the amorphous packing.

5. **Boundary of scope (s08_boundaries.txt).**
   `/root/rhetroiluso/project_prometheus/sections/s08_boundaries_expanded.txt`:
   > "Molecules in solution, gas-phase clusters, disordered glasses, and amorphous solids all sit outside the validation set. There is theoretical reason to believe the f|t mechanism may extend to some of these domains, but that belief is untested..."
   So the *prediction* exists; the *validation* does not. This is exactly an open arc, not a settled claim.

**Confidence level:** Prediction itself = HIGH (pre-registered, mechanism specified, falsifiable). Empirical cipher fit on amorphous matter = UNTESTED. Quantitative coupling to GWC compute (drive frequency, decoh, dim_context) = SPECULATIVE.

---

# Feasibility & process (how to make, expected properties)

**Manufacturing is mature** (no GWC-specific breakthrough required):
- **Splat quenching** at ~10⁶ K/s — Duwez 1960 (Au₇₅Si₂₅; Klement/Willens/Duwez Nature 187, 869).
- **Bulk metallic glass (BMG) casting** at ~1 K/s for Inoue/Johnson-era alloys — Vitreloy 1 (Zr₄₁Ti₁₄Cu₁₂.₅Ni₁₀Be₂₂.₅), Pd₄₀Ni₄₀P₂₀, Fe-based, Mo-based (T_g up to 1048 K, nano-hardness 17.1 GPa, E up to 260 GPa).
  `materials_science_research.txt` Topic 14.
- **Ultra-stable melt-state modulation** (2024, *Rare Metals*): +17–30 K in T_x for Cu-based.

Expected properties (literature, not cipher-derived):
- Elastic limit ~2 % (vs 0.2 % crystalline), yield approaching G/50.
- No dislocation plasticity → shear-band deformation, often brittle.
- High corrosion resistance (no grain boundaries).
- Fe-based: very low magnetic hysteresis → soft magnetics.

**Cipher-relevant expected property** (PE.4 + eigenvalue susceptibility): The eigenvalue gap is large enough that the system's natural resonant modes are *suppressed* relative to a clean crystalline lattice. In framework language: a metallic glass is a **resonance refuser**. It carries short/medium-range order (Frank-Kasper-like icosahedral clusters, 600-cell-derived) but the disclination defects scramble the long-range eigenvalue resonance the cipher reads.

---

# Tunable-metal-vs-glass — can a crystalline metal beat amorphous glass at this?

**Two completely different roles, and the framework predicts the answer depends on which role you want.**

**(a) For *suppressing* crystalline resonance (= "blanker", broadband absorber, decoherence sink):** glass wins by definition. Wide eigenvalue gap + disclination disorder = no clean mode at any drive frequency. This is what metallic glass *is* good for in our framing. GWC analog: a metallic glass would behave like a **broadband decoherence floor** — nowhere on the dim_context axis does it ring cleanly. Useful as a damping medium or compute *substrate that doesn't talk back*, not as a primitive.

**(b) For *concentrating* resonance (= primitive, gate, memory cell in GWC):** a tuned crystalline metal wins decisively. Every validated GWC primitive (`primitives/validated.md`) is a crystalline-grade ordered geometry — bicone, octahedron, prism_7/11/13, dipyramid_12, 120-cell. They achieve full rank under coherent drive specifically because they have a **clean eigenvalue spectrum**. Metallic glass has the *opposite* property by mechanism.

**However — the interesting middle case:** *icosahedral / Frank-Kasper / Mackay-cluster metallic glasses retain 600-cell-template local order at the cluster scale.* See `geometric-library/data/master.json` — Mackay Au₅₅, Pd₅₆₁, B₁₂H₁₂²⁻, α/β-rhombohedral B, Al-Pd-Mn quasicrystal clusters are all "600-cell approximants". The same paper cluster sits on the high-Tc fingerprint cluster ((2,3,5) triadic, z=+3.6 concentration, `cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q14). So a *quasicrystalline* or *Frank-Kasper crystalline* phase of the same metals that form BMGs would beat the BMG on cipher resonance criteria — and these phases already exist in nature (Al-Cu-Fe icosahedrite, Khatyrka meteorite).

**Conclusion (medium confidence):** Yes, a tuned crystalline metal can resonate more effectively than an amorphous glass — and the cipher predicts the tuning target is a **Frank-Kasper / icosahedral approximant** of the same composition, not a pure FCC/BCC. The metallic glass is the "missed resonance"; the icosahedral approximant is the "found resonance" of the same atoms.

---

# Candidate metals (ranked by cipher / circuit reasoning)

Selection criteria: (i) **moderate** eigenvalue spectrum (FCC/HCP, not BCC) per PE.2/eigenvalue susceptibility, (ii) appears in 600-cell / Mackay / Frank-Kasper context in master.json, (iii) framerate / dim_context plausible match, (iv) literature presence in BMG families.

| Rank | Element | Z | Cipher class | Why | Confidence |
|---|---|---|---|---|---|
| 1 | **Zr** | 40 | HCP, mid-d | HCP eigenvalues 7 (moderate gap), backbone of Vitreloy. Mid-d-block plateau-mid = the overtone-amplification zone (`project_overtone_amplification_signal.md`). 4d, near {7}-overtone | HIGH |
| 2 | **Pd** | 46 | FCC, d10 | FCC = 5 eigenvalues = moderate GFA per PE.2. Pd₄₀Ni₄₀P₂₀ is the classic BMG. Stable d10 also appears in Mackay Pd₅₆₁ → 600-cell approximant | HIGH |
| 3 | **Cu** | 29 | FCC, d10 | Vitreloy/Cu-Zr backbone. FCC moderate. Recent (2024) ultra-stable BMG work all Cu-based | HIGH |
| 4 | **Au** | 79 | FCC, d10 | First-ever metallic glass (Au₇₅Si₂₅, Duwez 1960). Mackay Au₅₅ = 600-cell approximant. Heavy enough to start exhibiting spiral / spin-orbit corrections | MEDIUM |
| 5 | **Fe** | 26 | BCC, mid-d | BCC = densest spectrum (PE.2 says hardest to vitrify), BUT mid-d screening + Fe-based BMG is a real industrial class (Metglas). Soft-magnetic application is the cleanest cipher↔property channel | MEDIUM |
| 6 | **Ti** | 22 | HCP, plateau-START | HCP eigenvalues 7. Plateau-start = ductile per `project_overtone_amplification_signal.md`. Found in Vitreloy. Bio-compatible (next lookup) | MEDIUM |
| 7 | **Al** | 13 | FCC | Light, ubiquitous in BMG; Al-Cu-Fe is the canonical natural quasicrystal (icosahedrite, Khatyrka). Bridge to icosahedral-approximant route | HIGH for QC route |
| 8 | **Be** | 4 | HCP, compressed c/a | In Vitreloy 1 (Be₂₂.₅). Brittle d-block HCP per `project_overtone_amplification_signal.md`. Useful as eigenvalue-gap broadener | MEDIUM |
| 9 | **Mo, W** | 42, 74 | BCC, d4 | Hold despite past-bulge (per eigenvalue susceptibility). Mo-based BMG has ultra-high T_g (1020–1048 K). Confirms eigenvalue framework when paired correctly | MEDIUM |
| 10 | **Ga** | 31 | CN=7 (only) | The "framerate exploit" (`project_gallium_framerate_exploit.md`). Already outside {2,3}. Ga-doped BMG is an underexplored arm — Ga's CN=7 + a Zr/Cu BMG matrix could push the eigenvalue mismatch further | LOW (speculative) |

**Hybrid reasoning:** PE.3 says BMG forms when you mix **incompatible eigenvalue families** (HCP+FCC+FCC+FCC for Vitreloy). The cipher prediction is therefore systematic — for any metal X that crystallizes in one eigenvalue family, look for 3+ other metals from a *different* eigenvalue family with overlapping atomic radii. This is essentially Inoue's empirical rules (atomic-radius difference >12 %, negative heat of mixing, three-or-more components) re-derived from eigenvalue spectra.

---

# External research to pull

**Authoritative authors / journals:**
- **Akihisa Inoue** (Tohoku Univ.) — empirical BMG rules. Acta Mater. 48, 279 (2000). Mater. Trans. 46, 2817 (2005, with Takeuchi).
- **William L. Johnson** (Caltech) — Vitreloy. MRS Bull. 24, 42 (1999).
- **A. Lindsay Greer** (Cambridge) — confusion principle. *Science* 267, 1947 (1995).
- **Jörg Sadoc, Rémy Mosseri** — *Geometrical Frustration* (Cambridge 1999) — **THE** 600-cell-template-for-metallic-glass reference. Direct framework alignment.
- **Maurice Kleman** — disclination model of metallic glass (Kleman-Sadoc).
- **Jan Schroers** (Yale) — thermoplastic forming of BMG.
- **Jürgen Eckert** (TU Dresden) — BMG composites.
- **Veit Elser, Neil Sloane** — *J. Phys. A* 20, L237 (1987), 4D quasicrystal = 600-cell.
- **An-Pang Tsai** — Tsai-type icosahedral (Cd-Yb).
- **Daniel Shechtman** — Nobel 2011, Al-Mn quasicrystal.
- **Charles Frank, John Kasper** — Frank-Kasper phases (Acta Cryst. 1958, 1959).
- **Levine & Steinhardt** — Phys. Rev. Lett. 53, 2477 (1984), quasicrystal coinage.

**Search terms for a literature pull:**
- "bulk metallic glass" + (Zr / Pd / Cu / Au / Ti / Fe)
- "icosahedral short-range order" + "metallic glass"
- "Frank-Kasper phase" + (eigenvalue OR vibrational density of states)
- "600-cell" + (metallic glass OR Frank-Kasper) — Sadoc-Mosseri literature
- "polytope model of metallic glass" / "polytope {3,3,5}"
- "vibrational density of states" + "metallic glass" + "boson peak" — direct eigenvalue-spectrum data
- "Inoue rules" + "atomic radius mismatch"
- "ε / a ratio" + "icosahedral quasicrystal" + "pseudo-Brillouin"
- "quasicrystal approximant" + (Zr-Cu-Al OR Al-Cu-Fe)
- "shear transformation zone" (Falk-Langer, Argon) — would test whether GWC's f|t snap correlates with STZ activation
- "ultrastable metallic glass" — recent (Ediger group; Cu-based 2024 Rare Metals work)

**Two datasets worth ingesting into the project:**
1. **NIMS / MatNavi BMG database** — composition, T_g, T_x, ΔT, GFA index → directly testable against eigenvalue-gap prediction PE.1/PE.4.
2. **Boson-peak / VDOS catalog** for metallic glasses (e.g., Wang Wei-Hua group, Beijing; Samwer group, Göttingen) — the boson peak is literally the cipher's "missed eigenvalue mode" by another name.

---

# Bonus: relevance to GWC compute

Two channels worth flagging without overclaiming:

1. **Decoherence sink / damping medium.** A metallic glass coating on a GWC cell's outer wall would absorb at every frequency (no clean eigenmode) — could be a tunable Q-spoiler if we ever need controlled decoherence (cf. `physics/decoherence_selector.md` — decoh is a program selector). Speculative.
2. **Photon capture (Jonathan's "consume the photon" question, separate lookup).** Frank-Kasper / 600-cell-approximant phases have the field-concentration property (`cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q14: SC cluster z=+3.6) AND the disorder property (no clean re-emission channel) — a deliberately *icosahedral-approximant crystalline* phase, not a glass, may be the actual photon trap. This is on-axis with the geometric battery (`project_geometric_battery.md`, `project_fullerene_battery_breakthrough.md` — C60 is in the SC cluster, {5}-fold suppresses tunneling 10⁹×).

---

# Open questions / unknowns

1. **Has the eigenvalue-gap prediction (PE.1) actually been computed across the BMG database?** The prediction is written but the test does not appear to have been run. ACTION: pull NIMS BMG data, compute eigenvalue gap for each composition via the cipher v12 method, Spearman against measured GFA.
2. **Does an icosahedral-approximant crystalline phase of a known BMG composition outperform its glass at GWC-relevant field concentration?** Testable with FDTD: Al₆₃Cu₂₄Fe₁₃ icosahedrite cell vs amorphous-equivalent cell.
3. **Does the metallic glass behave as a clean broadband decoherence sink in F-2 sim?** Not yet asked of the engine. Would require an amorphous-cell builder (vertex randomization within radius bounds + statistical averaging).
4. **Where does the 600-cell ↔ 120-cell duality sit in the dimensional framework's matter/antimatter triality?** If 120-cell is the dual of the metallic-glass template, the GWC validation of 120-cell as the 4D-projected primitive is suggestive — but the link is currently theoretical, not measured.
5. **Confidence on Ga/{7} BMG arm:** LOW. Only one CN=7 element, and the framerate-exploit hypothesis is partially substantiated, not validated. Worth flagging as a future probe, not a near-term test.

---

# Citations summary

- Pre-registered prediction: `/root/rhetroiluso/project_prometheus/sections/s09_predictions.txt` (Prediction 12)
- Test E pre-registration (PE.1–PE.5): `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/versions/v9/tests/REDLINE_PREDICTIONS_2026-04-02.txt` (lines ~220–268)
- Eigenvalue susceptibility hierarchy: `/root/.claude/projects/-root/memory/project_eigenvalue_susceptibility.md`; cipher v9 results: `project_cipher_v9_results.md`
- Cipher v11/v12 state: `project_cipher_v11_complete.md`, `project_cipher_v12_clean_beats_v11.md`, `project_cipher_v12_perspective_91.md`
- Overtone amplification (d-block HCP plateau): `project_overtone_amplification_signal.md`
- Gallium {7} framerate exploit: `project_gallium_framerate_exploit.md`
- 600-cell / metallic-glass template (Sadoc-Mosseri): `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` (4D_600-cell, 4D_120-cell entries)
- High-Tc fingerprint cluster (2,3,5 triadic): `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/619_shape_data_questions_2026-05-11.md` Q13/Q14
- GWC validated primitives: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/primitives/validated.md`
- Materials-science topic 14 (BMG literature): `/root/rhetroiluso/project_prometheus/time_ledger_theory/tlt research/research_studies/materials_science_research.txt`
- Quasicrystal stability / Frank-Kasper: `/root/rhetroiluso/project_prometheus/time_ledger_theory/tlt research/research_studies/quasicrystal_stability_research.txt`
- Cipher boundary (amorphous out of validation set): `/root/rhetroiluso/project_prometheus/sections/s08_boundaries_expanded.txt`
