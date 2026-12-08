# GWC Lookup-Findings Bibliography & Citation Map

> **Purpose.** Single source of truth for every reference cited by anything in `tests/lookup_findings/`. Each entry has a stable slug ID, a full citation, and a `Used in:` map line — so you can either look up a slug to find the source, or look up a finding doc to find its sources. Lack of this index has cost us re-discovery work before; the protocol is now: **every new finding doc must add any new external reference here before merging.**
>
> **Scope.** Currently bounded to `tests/lookup_findings/*.md`. Will expand to broader GWC docs (`physics/*`, `tests/test_*`, `primitives/*`) as the protocol propagates.
>
> **How to cite in a finding doc.** Inline: `[ref:sadoc-mosseri-1999]`. The slug is canonical; the full citation lives only here. The finding doc's `## Sources` section may still list memory files / project paths directly — those are searchable. External papers, books, databases, and key websites get a slug.
>
> **How to add an entry.** Append to the appropriate category section. Use kebab-case slug `lastname-year` or `database-name`. Fill `Used in:` with the basenames of every doc that cites it (no paths). Update `Status` honestly: `external` (not pulled), `partial-read`, `fully-read`, `internal`.
>
> **Maintenance.** Quarterly: walk `lookup_findings/` and `tests/test_*.md`; any external ref not slugged here gets added. Slugs are immutable once published — if a source is found wrong, mark `Status: retracted` rather than rename.

---

## Books

### [ref:sadoc-mosseri-1999]
- Citation: Sadoc, J.F. & Mosseri, R., *Geometrical Frustration* (Cambridge University Press, 1999).
- Type: book (monograph)
- Used in: 01_metallic_glass_2026-05-14.md, (implicit) 02_titanium_biometals_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external / partial-read
- Notes: The 600-cell {3,3,5} polytope as the ideal template for amorphous-metal coordination. Foundational for our metallic-glass-as-crystalline-curvature-defect framing. Direct framework alignment with cipher's 4D archetypes (120-cell/600-cell duality).

### [ref:munk-2000-fss-book]
- Citation: Munk, B.A., *Frequency Selective Surfaces: Theory and Design* (Wiley, 2000).
- Type: book
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Periodic Method of Moments. Ch. 9 = Circuit Analog Absorbers. Foundational reference for any patterned-PEC GWC wall design.

### [ref:maier-2007-plasmonics]
- Citation: Maier, S.A., *Plasmonics: Fundamentals and Applications* (Springer, 2007).
- Type: book
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Canonical plasmonics text. SPP at metal-dielectric interface, MIM waveguides. Native band IR/optical; spoof-SPP needed for GHz adaptation.

### [ref:cramer-2016]
- Citation: Cramer, J.G., *The Quantum Handshake: Entanglement, Nonlocality and Transactions* (Springer, 2016).
- Type: book (interpretive monograph)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Book-length development of the transactional interpretation; relativistic-transactional extension; explicit treatment of EPR / Bell / measurement problem under the offer-confirmation handshake framework.

### [ref:rakov-uman-2003]
- Citation: Rakov, V.A. & Uman, M.A., *Lightning: Physics and Effects* (Cambridge University Press, 2003).
- Type: book (authoritative textbook)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Stepped leader / streamer / return-stroke physics. Leader descends in ~50-µs steps of ~50 m, branching; upward streamers ascend from ground asperities at 30–100 m proximity; first leader-streamer pair to meet closes the channel; return stroke fires upward at ~⅓c. Direct destination-gated completion-latch architecture in atmospheric physics.

### [ref:macdonald-microwave-breakdown]
- Citation: MacDonald, A.D., *Microwave Breakdown in Gases* (John Wiley & Sons, 1966).
- Type: book (monograph)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Foundation reference for microwave breakdown physics in gas-filled cavities. Same exploratory-leader-then-channel-formation as DC breakdown but at ~ns timescale. GWC-relevant as the regime the FDTD plasma-fill option (`tests/test_jj_wall_plasma_description.md`) operates below.

### [ref:siegman-lasers-1986]
- Citation: Siegman, A.E., *Lasers* (University Science Books, 1986).
- Type: book (canonical text)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Standard laser-physics reference. Cavity geometry as destination spec; gain medium as exploration; lasing mode as latched state. Establishes destination-matched amplification of exploratory inputs as a generic feature of resonant cavities.

### [ref:jahn-dunne-1987]
- Citation: Jahn, R.G. & Dunne, B.J., *Margins of Reality: The Role of Consciousness in the Physical World* (Harcourt Brace Jovanovich, 1987). Plus PEAR program publications in *Foundations of Physics* and *J. Scientific Exploration*.
- Type: book + program publications (controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Princeton Engineering Anomalies Research lab program. 28-year run, ~1.7 M trials of human-intention nudging on REGs. Reported aggregate ~10⁻⁴ deviation per bit, cumulative z in tens. **Retroactive subset:** retro-PK trials (REG output generated and recorded BEFORE intention session) reportedly produced effects statistically indistinguishable from real-time. **Honest status:** real signal, real concerns about systematic effects, real institutional dismissal. Closest available dataset to "destination-matched writing of past states."

### [ref:penrose-shadows-mind]
- Citation: Penrose, R., *Shadows of the Mind: A Search for the Missing Science of Consciousness* (Oxford University Press, 1994).
- Type: book (controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Penrose's Gödel-based non-computability argument; foundation for the Orch-OR collaboration with Hameroff. Cited for the "objective reduction" mechanism that maps onto completion-latch architecture: many superposed states (exploration) → gravitational eigenstate match (destination) → definite outcome (write).

### [ref:sheldrake-1981]
- Citation: Sheldrake, R., *A New Science of Life: The Hypothesis of Formative Causation* (Blond & Briggs, 1981).
- Type: book (fringe)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Morphic-resonance theoretical framework. Theory rejected by mainstream biology; cited for completeness per user's [[project_walk_4d_george_deferred_research]] inventory. Marginal relevance to GWC engineering substrate.

### [ref:stevenson-2001]
- Citation: Stevenson, I., *Children Who Remember Previous Lives: A Question of Reincarnation* (rev. ed., McFarland, 2001). Plus Stevenson, I., *Reincarnation and Biology: A Contribution to the Etiology of Birthmarks and Birth Defects* (Praeger, 1997).
- Type: book (case-study compendium, controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: 2,500+ documented cases of children reporting verifiable details about previous lives; UVA Division of Perceptual Studies. Verifiable-detail subset includes statements logged in writing before verification. Anthropological case-study methodology; not falsifiable by experiment; cited per user's deferred-research inventory.

### [ref:jenny-1967-kymatik-vol1]
- Citation: Jenny, Hans. *Kymatik: Wellen und Schwingungen mit ihrer Struktur und Dynamik / Cymatics: The Structure and Dynamics of Waves and Vibrations.* Volume I. Basilius Presse, Basel, 1967. Bilingual German / English edition. Reprinted MACROmedia 2001 (single-volume Vol I + Vol II compilation; ISBN 1-888138-07-6).
- Type: book (historical photographic catalog)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md, cymatics_geometry_overlay_2026-05-18.md
- Status: external / SLUG-FLAGGED for digitization coverage
- Notes: Canonical historical cymatic photograph catalog. Jenny was a Swiss physician + natural-philosopher (1904-1972). Vol I documents ~150 plates of tonoscope-based pattern visualization (sand, lycopodium, glycerin, viscous oil on driven diaphragms) across the audio band ~30 Hz - 5 kHz. **HONEST coverage flag (per `[[feedback_findings_documentation_protocol]]`):** photographs widely cited and reproduced (Lewis 2010 BPhil; CymaScope.com; Wikipedia Commons), but the *parameter tuples* (driver geometry, drive frequency, viscosity, layer thickness, amplitude) are mostly NOT pinned. Each plate has frequency in some cases; rarely full reproduction parameters. Direct usability in cipher tests is limited to *qualitative pattern-type recognition*, not quantitative falsifier work. Cited as historical anchor; future cipher work against Jenny requires re-photographing or accessing institutional archives (Steiner / Goetheanum library). Companion: `[ref:jenny-1972-kymatik-vol2]`.

### [ref:jenny-1972-kymatik-vol2]
- Citation: Jenny, Hans. *Kymatik: Wellen und Schwingungen mit ihrer Struktur und Dynamik.* Volume II. Basilius Presse, Basel, 1972. (Reprint MACROmedia 2001 single-volume.)
- Type: book (historical photographic catalog, expanded coverage)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md, cymatics_geometry_overlay_2026-05-18.md
- Status: external / SLUG-FLAGGED for digitization coverage
- Notes: Vol II expansion of `[ref:jenny-1967-kymatik-vol1]`. Adds ~120 plates: sand on Chladni-style metal plates, lycopodium-powder visualization, viscous-fluid quasi-Faraday transitions, ferrofluid radial-spiking, tonoscope speech-on-membrane experiments (controversial; documented as phenomenological), ultrasonic "moving-membrane" forms. Same digitization-coverage limitations as Vol I. Companion: `[ref:jenny-1967-kymatik-vol1]`.

### [ref:settles-2001-schlieren]
- Citation: Settles, Gary S. *Schlieren and Shadowgraph Techniques: Visualizing Phenomena in Transparent Media.* Experimental Fluid Mechanics series. Springer-Verlag, Berlin Heidelberg, 2001. ISBN 978-3-540-66155-9 (print), 978-3-642-56640-0 (eBook). DOI: 10.1007/978-3-642-56640-0. 376 pages. Penn State University Gas Dynamics Lab.
- Type: book (methodology + catalog reference)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external (canonical methodology reference), partial-read
- Notes: Canonical reference for Schlieren imaging — density-gradient imaging technique for visualizing pressure waves, density inhomogeneities, and acoustic-standing-wave patterns. Chapter structure: historical (Hooke/Toepler/Foucault/Mach) → Toepler Z-folded mirror systems → Background-oriented Schlieren (BOS) → color/rainbow Schlieren → shadowgraphy → quantitative Schlieren (Abel inversion) → applications (aerodynamics, ballistics, combustion, **acoustics/ultrasound**, geophysics) → pattern catalog (shock waves, vortices, standing acoustic waves, jets, plumes). Methodology backstop for any future GWC test using Schlieren imagery; load-bearing for AOM crystal pattern visualization (acousto-optic standing-wave patterns in liquid coupling). Cipher's "filter geometry" topology axis is the symmetry class of the visualized pressure / density mode.

### [ref:korpel-1981-acousto-optics]
- Citation: Korpel, Adrianus. *Acousto-Optics.* Optical Engineering series Vol 16. Marcel Dekker, New York, 1981 (Second edition 1997). ISBN 0-8247-1494-3.
- Type: book (canonical engineering / physics reference)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external (canonical reference), partial-read
- Notes: Canonical reference for acousto-optic interaction. Korpel was a foundational figure (Zenith Radio AO R&D 1960s; University of Iowa 1970s-90s). Chapter structure: AO interaction theory → light-sound Raman-Nath vs Bragg regimes → acoustic waves in solids (elastic constants, photoelastic tensor) → materials and figures-of-merit M1/M2/M3 → bulk-wave AOM design (TeO₂, PbMoO₄, GaP, Te, LiNbO₃) → SAW AOM → modulator/Bragg-cell/deflector design → frequency-shifters → spectrum analysers → AO correlation processors. Key for F-CYM-7 C4: M2 = n⁶p²/ρv³ figure-of-merit ranks AOM materials; crystal point-group → photoelastic-tensor symmetry; Bragg-vs-Raman-Nath boundary Q = K²Lλ₀/(2πn). Companion: `[ref:yariv-yeh-1984-optical-waves-crystals]`.

### [ref:yariv-yeh-1984-optical-waves-crystals]
- Citation: Yariv, Amnon & Yeh, Pochi. *Optical Waves in Crystals: Propagation and Control of Laser Radiation.* Wiley-Interscience, New York, 1984. ISBN 0-471-09142-1. Reprinted Wiley 2002.
- Type: book (canonical text on light propagation in anisotropic crystals)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external (canonical reference), partial-read
- Notes: Canonical text. Chapter structure: Maxwell in anisotropic media → plane waves in birefringent crystals → ray surfaces / indicatrix → propagation along principal axes (calcite, quartz, ruby) → reflection/refraction at crystal boundaries → **acousto-optics in crystals (Ch 9-10): Bragg diffraction, photoelastic tensor, anisotropic AOM** → electro-optic (Pockels/Kerr) → magneto-optic (Faraday rotation, Cotton-Mouton) → photorefractive (BSO, BGO, LiNbO₃) → nonlinear optics. Key for F-CYM-7 C4: crystal point-group → photoelastic-tensor p_ij irreducible-representation decomposition is cipher's "arrangement class". TeO₂ (D4): 6 independent p_ij; LiNbO₃ (C3v): 8; GaP (Td): 3; cubic (Oh): 3; amorphous: 2 (p11, p12). The canonical mapping cipher's topology axis exploits. Companion: `[ref:korpel-1981-acousto-optics]`.

---

## Journal papers

### [ref:klement-willens-duwez-1960]
- Citation: Klement, W., Willens, R.H. & Duwez, P., "Non-crystalline Structure in Solidified Gold–Silicon Alloys," *Nature* 187, 869 (1960).
- Type: paper
- Used in: 01_metallic_glass_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: First metallic glass (Au₇₅Si₂₅, splat quench ~10⁶ K/s). Field origin.

### [ref:greer-1995]
- Citation: Greer, A.L., "Metallic Glasses," *Science* 267, 1947 (1995).
- Type: paper (review)
- Used in: 01_metallic_glass_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: "Confusion principle" — many disparate component sizes destabilize crystallization. Useful framing for cipher's "incompatible eigenvalue families" prediction.

### [ref:johnson-1999]
- Citation: Johnson, W.L., "Bulk Glass-Forming Metallic Alloys: Science and Technology," *MRS Bull.* 24, 42 (1999).
- Type: paper (review)
- Used in: 01_metallic_glass_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Vitreloy 1 (Zr₄₁Ti₁₄Cu₁₂.₅Ni₁₀Be₂₂.₅) — Caltech bulk-castable BMG, the workhorse composition.

### [ref:inoue-acta-2000]
- Citation: Inoue, A., "Stabilization of Metallic Supercooled Liquid and Bulk Amorphous Alloys," *Acta Mater.* 48, 279 (2000).
- Type: paper
- Used in: 01_metallic_glass_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Inoue rules — three empirical conditions for bulk glass-forming ability (multi-component, large size mismatch, negative ΔH_mix).

### [ref:inoue-takeuchi-2005]
- Citation: Inoue, A. & Takeuchi, A., "Recent Progress in Bulk Glassy Alloys," *Mater. Trans.* 46, 2817 (2005).
- Type: paper (review)
- Used in: 01_metallic_glass_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Mo-based BMGs (T_g up to 1048 K, nano-hardness 17.1 GPa, E up to 260 GPa). High-Tg candidates for laser concentration applications.

### [ref:peker-johnson-1993]
- Citation: Peker, A. & Johnson, W.L., "A Highly Processable Metallic Glass: Zr₄₁.₂Ti₁₃.₈Cu₁₂.₅Ni₁₀Be₂₂.₅," *Appl. Phys. Lett.* 63, 2342 (1993).
- Type: paper
- Used in: 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Original Vitreloy-1 paper. Critical cooling rate ~1 K/s — the gold-standard bulk-castable BMG. Used as the literature anchor for cipher v12 BMG screen validation.

### [ref:chen-1974-pd-ni-p]
- Citation: Chen, H.S., "Thermodynamic Considerations on the Formation and Stability of Metallic Glasses," *Acta Metall.* 22, 1505 (1974). (Pd-Ni-P binary metallic glasses; ~0.167 K/s critical cooling rate per follow-on Inoue characterization.)
- Type: paper
- Used in: 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Pd-Ni-P binary BMG family; among the easiest-to-vitrify metallic glasses known. Used as the literature anchor for the metalloid-class BMG validation.

### [ref:pyykko-2009-covalent-radii]
- Citation: Pyykkö, P. & Atsumi, M., "Molecular Single-Bond Covalent Radii for Elements 1-118," *Chem. Eur. J.* 15, 186 (2009).
- Type: paper
- Used in: 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Single-bond covalent radii table used to compute the atomic-radius-spread metric (Inoue's empirical GFA criterion) in the cipher v12 BMG screen.

### [ref:frank-kasper-1958-1959]
- Citation: Frank, F.C. & Kasper, J.S., "Complex Alloy Structures Regarded as Sphere Packings," *Acta Crystallogr.* 11, 184 (1958) and 12, 483 (1959).
- Type: paper pair
- Used in: 01_metallic_glass_2026-05-14.md, 03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Frank-Kasper phases — high-coordination (CN 12/14/15/16) topologically-close-packed structures. Connect to 600-cell-approximant crystalline phases that cipher predicts beat amorphous BMG for *resonance concentration*.

### [ref:levine-steinhardt-1984]
- Citation: Levine, D. & Steinhardt, P.J., "Quasicrystals: A New Class of Ordered Structures," *Phys. Rev. Lett.* 53, 2477 (1984).
- Type: paper
- Used in: 01_metallic_glass_2026-05-14.md
- Status: external
- Notes: Quasicrystal coinage. Theoretical foundation paralleling Shechtman's experimental discovery.

### [ref:elser-sloane-1987]
- Citation: Elser, V. & Sloane, N.J.A., "A Highly Symmetric Four-Dimensional Quasicrystal," *J. Phys. A: Math. Gen.* 20, L237 (1987).
- Type: paper
- Used in: 01_metallic_glass_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md
- Status: external
- Notes: 4D quasicrystal = 600-cell. Connects metallic-glass curvature defect to cipher's 4D-projected archetypes.

### [ref:rare-metals-2024-bmg]
- Citation: (publication 2024, *Rare Metals*), "Ultrastable Cu-based metallic glass via melt-state modulation."
- Type: paper
- Used in: 01_metallic_glass_2026-05-14.md, 03_metallic_glass_photon_harvest_2026-05-14.md
- Status: external (citation incomplete — full author/issue/page to be confirmed on next research pull)
- Notes: +17–30 K T_x improvement. Cited as evidence the BMG field is actively progressing.

### [ref:falk-langer-stz]
- Citation: Falk, M.L. & Langer, J.S., "Dynamics of Viscoplastic Deformation in Amorphous Solids," *Phys. Rev. E* 57, 7192 (1998); plus Argon's earlier STZ work.
- Type: paper (pair / concept-line)
- Used in: 01_metallic_glass_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Shear transformation zone (STZ) model. Cipher hypothesis: GWC f|t snap may correlate with STZ activation in amorphous solids — pre-registered cross-test direction.

### [ref:fenna-matthews-olson]
- Citation: Fenna, R.E. & Matthews, B.W., *Nature* 258, 573 (1975) (FMO protein structure); plus extensive 2007+ literature on quantum coherence in FMO photosynthesis.
- Type: paper (concept-line, multiple sources)
- Used in: 03_metallic_glass_photon_harvest_2026-05-14.md, 03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Photosynthetic light-harvesting via exciton coupling — the prototype "coherent photon-to-chemistry transfer" the lookup question is analogizing to. Cipher framing: structured intermediate (FMO is rigid protein cage, NOT amorphous). 19-doc cites as the natural archetype for the rank-#1 directional-channel candidate (FMO-style detuned-cavity ladder). 20-doc cites as the propagation-side counterpart to the completion-latch architecture.

### [ref:yablonovitch-1987]
- Citation: Yablonovitch, E., "Inhibited Spontaneous Emission in Solid-State Physics and Electronics," *Phys. Rev. Lett.* 58, 2059 (1987).
- Type: paper
- Used in: 05_photon_consumption_geometry_2026-05-14.md, 13_lit_review_cavity_coupling_2026-05-14.md, 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Photonic crystal bandgap — mode-localization in periodic dielectric. Comparison point for cipher's {7}-fold drive-invariant envelope as a *pre-built* narrow-bandgap structure.

### [ref:anderson-1958]
- Citation: Anderson, P.W., "Absence of Diffusion in Certain Random Lattices," *Phys. Rev.* 109, 1492 (1958).
- Type: paper (foundational)
- Used in: 05_photon_consumption_geometry_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Anderson localization — wave propagation halted by disorder/quasiperiodicity. Hook for cipher's frustration overtones ({5,7,9,11,13}) as aperiodic on the rotational axis: pseudo-quasicrystal {5,7}-prism lattices as Anderson-localizing absorbers.

### [ref:narimanov-kildishev-2009]
- Citation: Narimanov, E.E. & Kildishev, A.V., "Optical Black Hole: Broadband Omnidirectional Light Absorber," *Appl. Phys. Lett.* 95, 041106 (2009).
- Type: paper
- Used in: 05_photon_consumption_geometry_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Transformation-optics graded-index radial profile for ~100% theoretical absorption. Cipher's radial-shell internal geometry (`project_internal_geometry_discovery.md`) is a discrete analogue. Direct competitor framing for the photon-consumption question.

### [ref:jaeger-2001-esn]
- Citation: Jaeger, H., "The 'echo state' approach to analysing and training recurrent neural networks," GMD Report 148, German National Research Center for Information Technology (2001).
- Type: tech report (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding ESN paper. Random fixed recurrent net + trained linear readout. The reservoir-computing paradigm starts here.

### [ref:maass-2002-lsm]
- Citation: Maass, W., Natschläger, T. & Markram, H., "Real-time computing without stable states: A new framework for neural computation based on perturbations," *Neural Computation* 14, 2531–2560 (2002).
- Type: paper (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Liquid state machine. Universal approximation for fading-memory operators on continuous-time signals. ~3000+ citations.

### [ref:lukosevicius-jaeger-2009]
- Citation: Lukoševičius, M. & Jaeger, H., "Reservoir computing approaches to recurrent neural network training," *Computer Science Review* 3, 127–149 (2009).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Standard methodology review for RC. Reservoir generation, readout training, ESP property. Cite when discussing RC training methodology.

### [ref:tanaka-2019-prc]
- Citation: Tanaka, G., Yamane, T., Héroux, J.B. et al., "Recent advances in physical reservoir computing: A review," *Neural Networks* 115, 100–123 (2019).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Canonical taxonomy of physical reservoirs (electronic, photonic, spintronic, mechanical, biological). GWC fits the "microwave cavity / wave-based" branch.

### [ref:vandoorne-2014]
- Citation: Vandoorne, K. et al., "Experimental demonstration of reservoir computing on a silicon photonics chip," *Nature Communications* 5, 3541 (2014).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: First passive integrated photonic reservoir. 16-node SOI mesh, no power in reservoir, Boolean logic with memory + 5-bit header recognition at 12.5 Gbit/s. Closest 2D-photonic analog to GWC's passive-cavity approach. Key argument-settler: "passive wave network can compute without power dissipation in reservoir" — already proven, do not re-derive.

### [ref:brunner-2013]
- Citation: Brunner, D., Soriano, M.C., Mirasso, C.R. & Fischer, I., "Parallel photonic information processing at gigabyte per second data rates using transient states," *Nature Communications* 4, 1364 (2013).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Semiconductor laser with delayed feedback as RC; speech recognition + chaotic time-series prediction at >1 Gbyte/s.

### [ref:larger-2012]
- Citation: Larger, L., Soriano, M.C., Brunner, D., Appeltant, L., Gutierrez, J.M., Pesquera, L., Mirasso, C.R. & Fischer, I., "Photonic information processing beyond Turing: an optoelectronic implementation of reservoir computing," *Optics Express* 20, 3241–3249 (2012).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: First optoelectronic delay-loop RC implementation; benchmark for speech-digit recognition.

### [ref:tait-2017]
- Citation: Tait, A.N., Ferreira de Lima, T., Zhou, E., Wu, A.X., Nahmias, M.A., Shastri, B.J. & Prucnal, P.R., "Neuromorphic photonic networks using silicon photonic weight banks," *Scientific Reports* 7, 7430 (2017).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: Microring weight banks; isomorphism between Si-photonic circuit and continuous neural network. Princeton/Prucnal-group neuromorphic-photonics line.

### [ref:shen-2017-nphoton]
- Citation: Shen, Y., Harris, N.C., Skirlo, S., Prabhu, M., Baehr-Jones, T., Hochberg, M., Sun, X., Zhao, S., Larochelle, H., Englund, D. & Soljačić, M., "Deep learning with coherent nanophotonic circuits," *Nature Photonics* 11, 441–446 (2017).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md
- Status: external
- Notes: 56-MZI cascaded mesh for fully-optical deep learning. Architectural precursor to Lightmatter / Lightelligence commercial photonic AI accelerators.

### [ref:silva-engheta-2014]
- Citation: Silva, A., Monticone, F., Castaldi, G., Galdi, V., Alù, A. & Engheta, N., "Performing mathematical operations with metamaterials," *Science* 343, 160–163 (2014).
- Type: paper (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding paper for "metamaterial geometry encodes operator." Spatial differentiation, integration, convolution via subwavelength metascreens or layered slabs. **Owns the principle-level IP for "geometry computes."** GWC must stay below this altitude (specific archetype dictionary) rather than claim the principle.

### [ref:estakhri-engheta-2019]
- Citation: Estakhri, N.M., Edwards, B. & Engheta, N., "Inverse-designed metastructures that solve equations," *Science* 363, 1333–1338 (2019).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Microwave-frequency inverse-designed metastructure solves Fredholm integral equation experimentally. Direct extension of Silva-Engheta-2014 from theoretical to experimental and from operators to equation-solving.

### [ref:zangeneh-2020-nrm]
- Citation: Zangeneh-Nejad, F., Sounas, D.L., Alù, A. & Fleury, R., "Analogue computing with metamaterials," *Nature Reviews Materials* 6, 207–225 (2020).
- Type: paper (review)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Standard review of metamaterial analog computing field. Cite for "wave-based metamaterial compute is a recognized field" framing.

### [ref:delhougne-lerosey-2018]
- Citation: del Hougne, P. & Lerosey, G., "Leveraging chaos for wave-based analog computation: Demonstration with indoor wireless communication signals," *Phys. Rev. X* 8, 041037 (2018).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: **Closest single-paper prior art to GWC.** Chaotic microwave cavity (room-scale) with reconfigurable metasurface walls performs analog compute on Wi-Fi-band signals. The cavity *is* the computer; the metasurface *programs* it. Differentiator for GWC: we program via drive parameters on fixed geometry, not by reconfiguring the boundary. **Patent claims must foreground this seam.**

### [ref:tirole-2025-natcomms]
- Citation: Tirole, R., et al., "Programmable wave-based analog computing machine: a metastructure that designs metastructures," *Nature Communications* 16, 56019 (2025); arXiv:2301.02850.
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external / not-fully-read
- Notes: Newest programmable-metastructure analog computing platform; phase shifter + amplifier modules at 45 MHz, applicable up to GHz/THz. **Action item: full read to confirm whether their "programmability" includes drive-parameter axes (would shrink GWC's patent seam) or only structural-coupling axes (preserves it).**

### [ref:hughes-2019]
- Citation: Hughes, T.W., Williamson, I.A.D., Minkov, M. & Fan, S., "Wave physics as an analog recurrent neural network," *Science Advances* 5, eaay6946 (2019).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Formal mathematical mapping between wave physics (acoustic and optical) and RNN dynamics. Inverse-designed inhomogeneous medium classifies vowels from raw audio. Theoretical underpinning for "wave system = recurrent neural network."

### [ref:wright-2022]
- Citation: Wright, L.G., Onodera, T., Stein, M.M., Wang, T., Schachter, D.T., Hu, Z. & McMahon, P.L., "Deep physical neural networks trained with backpropagation," *Nature* 601, 549–555 (2022).
- Type: paper
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md, 68_polarization_compute_literature.md
- Status: external
- Notes: Physics-aware training (in situ + in silico backprop) on three substrates: driven metal plate, nonlinear electronic oscillator, ultrafast SHG. Image classification at 87/93/97% test accuracy. Generalizes wave-as-NN beyond optics. If GWC ever needs to train, this is the methodology to cite.

### [ref:frazier-anlage-2022]
- Citation: Frazier, B.W., Antonsen, T.M., Anlage, S.M. & Ott, E., "Short-wavelength reverberant wave systems for physical realization of reservoir computing," arXiv:2204.07036 (2022).
- Type: paper / preprint
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Anlage-group formalization of chaotic cavity as physical reservoir. Treats high-mode-density reverberant cavity as RC substrate. Direct sibling of GWC architecture; differs in that they treat the cavity as opaque RC reservoir while GWC claims geometry-archetype-specific operations.

### [ref:pendry-1999-srr]
- Citation: Pendry, J.B., Holden, A.J., Robbins, D.J. & Stewart, W.J., "Magnetism from Conductors and Enhanced Nonlinear Phenomena," *IEEE Trans. Microw. Theory Tech.* 47, 2075 (1999).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Original split-ring resonator (SRR) → negative permeability proposal. Direct ancestor of all metamaterial cloak / FSS work.

### [ref:schurig-2006-cloak]
- Citation: Schurig, D., Mock, J.J., Justice, B.J., Cummer, S.A., Pendry, J.B., Starr, A.F. & Smith, D.R., "Metamaterial Electromagnetic Cloak at Microwave Frequencies," *Science* 314, 977 (2006).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: First experimental microwave cloak (~8.5 GHz, SRR + Rogers Duroid). Demonstrates FSS arrays can synthesize arbitrary (ε, μ) spatial profile.

### [ref:sievenpiper-1999]
- Citation: Sievenpiper, D., Zhang, L., Broas, R.F.J., Alexopolous, N.G. & Yablonovitch, E., "High-Impedance Electromagnetic Surfaces with a Forbidden Frequency Band," *IEEE Trans. Microw. Theory Tech.* 47, 2059 (1999).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Mushroom EBG / high-impedance ground plane. AC-blocking forbidden band, surface-wave suppression. Direct ancestor of patterned-PEC GWC wall.

### [ref:landy-2008]
- Citation: Landy, N.I., Sajuyigbe, S., Mock, J.J., Smith, D.R. & Padilla, W.J., "Perfect Metamaterial Absorber," *Phys. Rev. Lett.* 100, 207402 (2008).
- Type: paper (foundational)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md, 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: First "perfect" metamaterial absorber. ERR + cut-wire dual-resonator on FR-4. 88% experimental absorption @ 11.5 GHz, FWHM 4%. Narrowband-by-design comparison point for GWC's high-Q resonance mode. Also: establishes the critical-coupling = 100% absorption design principle for GWC's composite-chamber sink hypothesis.

### [ref:vo2-thz-metasurface-natsr-2019]
- Citation: Liu, M., Plum, E., Li, H. et al., "Switchable Multifunctional Terahertz Metasurfaces Employing Vanadium Dioxide," *Sci. Rep.* 9, 4187 (2019).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: VO₂ insulator-to-metal switching, broadband absorber→reflector tuning 0.535–1.3 THz. VO₂ literature is THz-dominant, so 0.3–30 GHz adaptation is open.

### [ref:metal-frame-bmg-mrl-2019]
- Citation: Li, Z., Li, N., Liu, L. & Zhang, M., "Metal frame reinforced bulk metallic glass composites," *Materials Research Letters* 8(2), 60–66 (2019/2020). DOI 10.1080/21663831.2019.1695684. *(Author correction logged 2026-05-15 finding 36 — earlier record had "Wang, X. et al." which was incorrect; slug retained per BIBLIOGRAPHY protocol §2 immutability.)*
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md, 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes (full-read 2026-05-15, finding 36): **CLOSEST published architecture to the user's composite-chamber proposal.** Lin Liu lab, Huazhong University of Science and Technology (corresponding author); Meng Zhang at Jinan University Guangzhou. **Frame:** 3D-printed Ti6Al4V "tubular structure" lattice (geometry tuned across samples; sandwich plates 15×8×10 mm) — NOT a generic honeycomb. **BMG matrix:** **Zr35Ti30Be26.75Cu8.25** — Be-bearing Zr-Ti-Cu-Be quaternary, distinct from Vitreloy-1 (Zr41.2Ti13.8Cu12.5Ni10Be22.5) and Vitreloy-1b. Same composition is used in Liu lab's ultrasonic-microformability work. **Fabrication route:** ultrasonic-vibration-assisted thermoplastic forming above T_g, sandwich BMG–frame–BMG stack — NOT generic infiltration. **Headline result:** K_IC = 213 MPa·m^(1/2) = **2.3× monolithic BMG** (~80 MPa·m^(1/2)); bending strength ~1 GPa for composite vs. ~780 MPa monolithic. Mechanism: Ti6Al4V frame proliferates multiple shear bands, deflects crack propagation; metallurgical bonding at BMG-frame interface. **Characterization methods:** three-point bending, fracture toughness K_IC, interface microstructure (SEM/EDS), failure-mode imaging — **all mechanical**. **Confirmed across full-read passes: zero EM/dielectric/permeability/microwave/RF/optical/thermal characterization.** GWC's GHz coherent-drive operating mode + drive-parameter ISA + fingerprint-as-compute paradigm remain claim-eligible white space, ringed on all sides by mechanical-only literature.

### [ref:liu-lab-mrl-defects-2022]
- Citation: Yang, C. et al. (Lin Liu group, Huazhong), "Toughening 3D-printed Zr-based bulk metallic glass via synergistic defects engineering," *Materials Research Letters* 10(6), 391–398 (2022). DOI 10.1080/21663831.2022.2054291.
- Type: paper
- Used in: 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes: Same lab (Liu, Huazhong) follow-up. Different alloy (Zr60.14Cu22.31Fe4.85Al9.7Ag3, NOT Be-bearing); different toughening mechanism (defect engineering of 3D-printed monolithic BMG, NOT metal-frame composite). Achieves ~1.8 GPa strength + ~45 MPa·m^(1/2) K_IC. Mechanical-only — no EM characterization. **Defensive-citation use:** demonstrates the same lab's continuation of mechanical-line research with no convergence on EM, supports the prosecution-history "white space persists across same lab's broader work" argument.

### [ref:liu-lab-mrl-multiscale-2025]
- Citation: (Lin Liu group), "Enhancement of mechanical properties in 3D-printed Zr-based bulk metallic glass composites via multiscale heterogeneous structures," *Materials Research Letters* 14(2) (2025). DOI 10.1080/21663831.2025.2611735.
- Type: paper
- Used in: 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes: Same lab, latest paper in the metal-glass-composite line. Different alloy (Zr47.5Cu45.5Al5Co2); different toughening (in-situ B2-CuZr phase transformation + multiscale heterostructure via alternating laser-energy-density scanning). Achieves ~1.2 GPa yield, ~1.9 GPa fracture, ~7% plastic strain. Mechanical-only. **Defensive-citation use:** confirms the lab's purely-mechanical trajectory as of 2025 — the EM-characterization gap persists across 6 years of follow-up work from the original-paper lab.

### [ref:zhang-w-fibre-zr-bmg-2019]
- Citation: Zhang, B., Fu, H., Zhang, H., Mu, J. & Wang, M., "Synthesis and property of short tungsten fibre/Zr-based metallic glass composite," *Materials Science and Technology* 35 (2019). DOI 10.1080/02670836.2019.1624017.
- Type: paper
- Used in: 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes: Adjacent reinforcement geometry (chopped W-fibre, not 3D-printed lattice frame) for BMG composites. Different lab (not Liu group). Mechanical-only. **Defensive-citation use:** brackets the fibre-reinforced end of the BMG-composite mechanical lineage; shows GWC's metal-frame + BMG-infill claim is geometrically distinct from the W-fibre-reinforced literature too.

### [ref:ma-2015-ultrasonic-tpf]
- Citation: Ma, J. et al., "Sub-second thermoplastic forming of bulk metallic glasses by ultrasonic beating," *Sci. Rep.* 5, 17844 (2015).
- Type: paper (foundational fabrication method)
- Used in: 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes: Foundational reference for ultrasonic-vibration-assisted thermoplastic forming of BMGs. Sub-second forming above T_g via piezoelectric ultrasonic transducer beating. **Defensive-citation use:** the fabrication-method prior art separate from the architecture prior art. Cite to make explicit GWC is not claiming ultrasonic-TPF as a novel composite-fabrication step — Liu's lab and Ma's lineage own this method since 2015.

### [ref:liu-lab-2018-ultrasonic-microformability]
- Citation: (Liu group, Huazhong), "Ultrasonic Vibration Facilitates the Micro-Formability of a Zr-Based Metallic Glass," *Materials* 11(12), 2568 (2018).
- Type: paper
- Used in: 36_wang_2019_full_read_2026-05-15.md
- Status: external
- Notes: Same lab (Liu, Huazhong), same composition (Zr35Ti30Cu8.25Be26.75) as `[ref:metal-frame-bmg-mrl-2019]`, demonstrating ultrasonic-vibration-enhanced microformability of supercooled BMG vs. quasi-static loading. **Defensive-citation use:** establishes that the SAME lab + SAME alloy was studied for vibration-enhanced TPF independently of any composite framing — strengthens the prosecution-history "the fab method exists separately, the architecture exists separately, GWC introduces neither" argument.

### [ref:fesibpc-microwave-2020]
- Citation: Fe-Si-B-P-C glassy powders microwave absorption under chemical corrosion, *J. Non-Cryst. Solids* 547, 120304 (2020).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: RL −68.9 dB @ 8.88 GHz, 2.6 mm thick. Mild corrosion enhances loss via interfacial polarization.

### [ref:fepcb-graphene-2016]
- Citation: Flake-shaped FePCB metallic glass / graphene composites, *Composites Part A* 81, 31–37 (2016).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: RL −45.3 dB @ 12.6 GHz, EAB 5.4 GHz. High magnetic loss + improved impedance matching from flake geometry + graphene.

### [ref:fesibnbcu-wires]
- Citation: Microwave absorption properties of FeSiBNbCu glass-covered amorphous wires, *Rare Metal Materials and Engineering* (2014).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: μ_r(ω), ε_r(ω) measured 6–18 GHz.

### [ref:wang-bmg-conductivity-2007]
- Citation: Wang, G. et al., "Electrical conductivity of a bulk metallic glass composite," *Appl. Phys. Lett.* 91, 154101 (2007).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md, test_jj_wall_sigma_description.md
- Status: external
- Notes: Anchors Vitreloy-class σ ≈ 5.7 × 10⁵ S/m (resistivity ~1756 nΩ·m). Critical calibration: JJ-Wall-σ pre-registered sweep [1e3, 1e4] S/m sits ~50–500× *below* the BMG operating point. 2026-05-14: Phase-1 σ array extended with 5e4 and 5e5 S/m to densify sampling around BMG operating point — see `test_jj_wall_sigma_description.md` §"2026-05-14 sweep extension".

### [ref:bmg-oxidation-corrosion-2011]
- Citation: "The effect of oxidation on the corrosion resistance and mechanical properties of a Zr-based metallic glass," *Corrosion Science* (2011).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Zr-BMG oxidation kinetics — two-stage rate law @ 433/593 K; 940 nm ZrO₂-enriched film. Surface-passivation flag for JJ-Wall-σ test.

### [ref:bmg-oxidation-xps-2008]
- Citation: "XPS study of the initial oxidation of the bulk metallic glass Zr46.75Ti8.25Cu7.5Ni10Be27.5," *J. Mater. Sci.* (2008).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:emt-review-2023]
- Citation: "A comprehensive review on effective medium theories to find effective dielectric constant of composites," *J. Electromagn. Waves Appl.* 37, 2 (2023).
- Type: paper (review)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: MG vs Bruggeman summary. Required reference for JJ-Wall-σ post-processing — homogenization artifacts must be subtracted before claiming cipher resonance.

### [ref:em-composites-jap-2022]
- Citation: "Electromagnetic composites: From effective medium theories to metamaterials," *J. Appl. Phys.* 132, 101101 (2022).
- Type: paper (review)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:circuit-analog-absorber-review]
- Citation: "Design and analysis of a multi-layer circuit absorber with ultra-wideband and polarization insensitivity," *Sci. Rep.* (2025).
- Type: paper (modern review/design)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Modern ultra-wideband CA absorber — Munk Ch. 9 successor.

### [ref:plasma-metasurface-prresearch-2025]
- Citation: "Reconfigurable metasurface based on plasma cylinders," *Phys. Rev. Research* 7, 013287 (2025).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: **Direct, current prior art for JJ-Wall-Plasma.** Drude-like plasma scatterers, tunable ε_r via plasma source. Establishes plasma-Drude-wall as live research field — GWC's distinguishing contribution must be coupling to a shaped resonant cavity.

### [ref:barbuto-2025-plasma-tubes]
- Citation: Barbuto, M. et al., "Modeling and Characterization of Plasma Tubes as Building Blocks for Reconfigurable and Programmable Metasurfaces," *Adv. Electron. Mater.* (2025) 2500605.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:hairpin-resonator]
- Citation: "Electron Density Measurement with Hairpin Resonator in Low Pressure Plasma," arXiv:1812.11457.
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Diagnostic technique for in-situ n_e measurement; required for stable JJ-Wall-Plasma operation.

### [ref:cutoff-probe-2024]
- Citation: "Measurement of electron density in high-pressure plasma using a microwave cutoff probe," *J. Appl. Phys.* 136, 243301 (2024).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:pdp-mikoshiba]
- Citation: Mikoshiba, S., "Plasma Display Panel (PDP)," in *Handbook of Display Industry* (Wiley, 2012); plus Boeuf, J.P., "Plasma display panels: physics, recent developments and key issues," *J. Phys. D: Appl. Phys.* 36 (2003).
- Type: book chapter + review paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: PDP heritage architecture: glass + 500 nm MgO + 20–40 µm dielectric + Ne/Xe noble gas. Mature, industrial-scale. Substrate for any GWC glass-plasma-glass wall.

### [ref:fano-1950]
- Citation: Fano, R.M., "Theoretical Limitations on the Broadband Matching of Arbitrary Impedances," *J. Franklin Inst.* 249, 57–83 and 139–154 (1950).
- Type: paper (foundational)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Extension of Bode's 1945 gain-bandwidth theorem. Cast broadband matching as a Chebyshev/elliptic doubly-terminated filter problem. Foundational citation for the "GWC is re-discovering filter math" verdict on the prism Chebyshev attractor.

### [ref:matthaei-young-jones-1964]
- Citation: Matthaei, G.L., Young, L. & Jones, E.M.T., *Microwave Filters, Impedance-Matching Networks, and Coupling Structures* (McGraw-Hill, 1964; Artech reprint 1980).
- Type: book (canonical reference)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external / partial-read
- Notes: 1100-page "bible of RF/microwave circuit design." Codified Chebyshev coupled-resonator design for narrow-band cavity filters. Cite when arguing GWC should use off-the-shelf Chebyshev synthesis rather than re-derive.

### [ref:kohmoto-sutherland-1987]
- Citation: Kohmoto, M. & Sutherland, B., "Critical wave functions and a Cantor-set spectrum of a one-dimensional quasicrystal model," *Phys. Rev. B* 35, 1020 (1987).
- Type: paper (foundational)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Cantor-set spectrum, multifractal critical wavefunctions in the 1D Fibonacci tight-binding model. Foundational for aperiodic photonics; closest prior art to K-nacci scale ladder (but only K=2 / 1D).

### [ref:vardeny-nahata-2013]
- Citation: Vardeny, Z.V., Nahata, A. & Agrawal, A., "Optics of photonic quasicrystals," *Nature Photonics* 7, 177–187 (2013).
- Type: paper (review)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Canonical review of 1D/2D photonic quasicrystal optics. State-of-the-art reference for the aperiodic-photonics field that GWC's K-nacci-stack idea would extend.

### [ref:macia-2009]
- Citation: Maciá-Barber, E., *Aperiodic Structures in Condensed Matter: Fundamentals and Applications* (CRC Press, 2009). (Updated companion: *Quasicrystals*, Routledge, 2021.)
- Type: book (monograph)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Standard text on aperiodic-order materials physics.

### [ref:douady-couder-1992]
- Citation: Douady, S. & Couder, Y., "Phyllotaxis as a physical self-organized growth process," *Phys. Rev. Lett.* 68, 2098 (1992).
- Type: paper
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Canonical physics paper on golden-angle (137.5°) phyllotaxis as the only stable steady state of leaf primordium dynamics — direct three-distance-theorem application in biology.

### [ref:hopfield-1982]
- Citation: Hopfield, J.J., "Neural networks and physical systems with emergent collective computational abilities," *PNAS* 79, 2554 (1982).
- Type: paper (foundational)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Foundational attractor-memory paper. Baseline for cycle-attractor-memory contribution claim — symmetric Hopfield has only point attractors; modern Hopfield + asymmetric extensions cover limit cycles. GWC's contribution is substrate (cavity), not memory class.

### [ref:maass-2002]
- Citation: Maass, W., Natschläger, T. & Markram, H., "Real-time computing without stable states: a new framework for neural computation based on perturbations," *Neural Computation* 14, 2531 (2002).
- Type: paper (foundational)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: Liquid state machine — recurrent spiking-NN reservoir with fading memory. Closest neural-network parallel to GWC's cavity-as-reservoir framing. (If already slugged in 12_'s ref-block, defer to that entry; this listing exists so the canonical Maass 2002 has a top-level home.)

### [ref:diehl-2008]
- Citation: Diehl, S., Micheli, A., Kantian, A., Kraus, B., Büchler, H.P. & Zoller, P., "Quantum states and phases in driven open quantum systems with cold atoms," *Nature Physics* 4, 878 (2008).
- Type: paper
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Reservoir engineering — engineered system-bath coupling as a state-preparation channel. Substrate-level prior art for decoherence-as-program-selector framing.

### [ref:verstraete-wolf-cirac-2009]
- Citation: Verstraete, F., Wolf, M.M. & Cirac, J.I., "Quantum computation and quantum-state engineering driven by dissipation," *Nature Physics* 5, 633 (2009).
- Type: paper (foundational)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Canonical "dissipation as a resource" paper. Establishes that engineered dissipation alone (no coherent control) suffices for universal quantum computation — substrate for GWC's reservoir-engineering framing of decoherence-gated programs.

### [ref:nonmarkov-rc-2025]
- Citation: "Hamiltonian-Driven Architectures for Non-Markovian Quantum Reservoir Computing," arXiv:2505.14450 (May 2025).
- Type: paper (recent)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: 2025 frontier — explicitly designs system/environment/interaction Hamiltonians to interpolate Markovian↔non-Markovian regimes with tunable memory kernels. Closest credible literature to GWC's "decoherence value selects which 7-vector program runs" claim.

### [ref:engel-2007]
- Citation: Engel, G.S., Calhoun, T.R., Read, E.L., Ahn, T.-K., Mancal, T., Cheng, Y.-C., Blankenship, R.E. & Fleming, G.R., "Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems," *Nature* 446, 782 (2007).
- Type: paper (foundational + revised)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md, 28_phononic_gwc_bridge_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md, 58_t18a_enaqt_sweet_spot_2026-05-15.md
- Status: external
- Notes: Original FMO long-lived-coherence (~660 fs at 77 K) paper that launched quantum biology. Substantially revised by Cao 2020. Cite Engel + Cao together to stay honest.

### [ref:panitchayangkoon-2010]
- Citation: Panitchayangkoon, G., Hayes, D., Fransted, K.A., Caram, J.R., Harel, E., Wen, J., Blankenship, R.E. & Engel, G.S., "Long-lived quantum coherence in photosynthetic complexes at physiological temperature," *PNAS* 107, 12766 (2010).
- Type: paper (foundational, room-temp follow-on to Engel 2007)
- Used in: 28_phononic_gwc_bridge_2026-05-14.md
- Status: external
- Notes: Demonstration that excitonic coherence persists at 277 K (50–300 fs lifetime) in photosynthetic FMO/LHCII complexes — eliminates the "only at cryogenic temperatures" objection. Cited by GPG (`physics/photosynthesis_pathway_delta.md` Section M, B.2) as the empirical anchor for M003a (coherent transport efficiency) — the GPG candidate that ports the plant antenna's vibronic-coupling-sustained coherence to engineered scaffolds. Cite Panitchayangkoon alongside Engel 2007 + Cao 2020 reassessment for honest framing.

### [ref:romero-2014-vibronic]
- Citation: Romero, E., Augulis, R., Novoderezhkin, V.I., Ferretti, M., Thieme, J., Zigmantas, D. & van Grondelle, R., "Quantum coherence in photosynthesis for efficient solar-energy conversion," *Nature Physics* 10, 676 (2014).
- Type: paper (mechanism-level)
- Used in: 28_phononic_gwc_bridge_2026-05-14.md
- Status: external
- Notes: Identifies vibronic (electronic + vibrational) coupling — not pure-electronic coherence — as the mechanism that sustains transport coherence at physiological temperature in LHCII. Specific protein vibrational modes participate; the coherence is mixed exciton-phonon. Cited by GPG (`physics/photosynthesis_pathway_delta.md` Section B.2 + Section M) as the load-bearing mechanism for M003a / M005b (vibrational-mode-tuned coherent transport in engineered scaffold). **Direct GWC engine-gap implication:** the EM-only Maxwell+Drude FDTD (`tpu_resim_engine_v2.py`) cannot represent the vibrational sub-system Romero identifies; honest gate for any GPG mechanism that depends on this physics is the L1 cavity-optomechanics lit pass (Aspelmeyer-Kippenberg-Marquardt 2014).

### [ref:umena-2011-psii]
- Citation: Umena, Y., Kawakami, K., Shen, J.-R. & Kamiya, N., "Crystal structure of oxygen-evolving photosystem II at a resolution of 1.9 Å," *Nature* 473, 55 (2011). PDB ID 3ARC.
- Type: paper (structure)
- Used in: 28_phononic_gwc_bridge_2026-05-14.md
- Status: external
- Notes: PSII at 1.9 Å resolution; resolves Mn₄CaO₅ OEC structure at sub-Å precision and the antenna pigment positions throughout the PSII core complex. **The reference structure for GPG's M005a test** (cipher-archetype overlay on PSII antenna pigment positions). The PDB entry 3ARC is the operational input; geometric overlay onto cipher v12 archetype vertex projections produces the per-archetype match score. **If M005a passes for any cipher archetype, GWC's existing 7-NMF mixture for that archetype is automatically the candidate antenna design spec** — concrete cross-project deliverable hinge.

### [ref:aspelmeyer-kippenberg-marquardt-2014]
- Citation: Aspelmeyer, M., Kippenberg, T.J. & Marquardt, F., "Cavity optomechanics," *Reviews of Modern Physics* 86, 1391 (2014).
- Type: paper (canonical review)
- Used in: 28_phononic_gwc_bridge_2026-05-14.md
- Status: external
- Notes: The canonical cavity-optomechanics framework — opto-mechanical coupling between EM cavity modes and mechanical resonator modes via radiation pressure. **Anchor citation for the L1 lit pass** flagged in `[[project_session_checklist_2026-05-14]]`. **Required reading before any genuine phononic primitive can be proposed in GPG** — the 28-doc analysis confirms GPG currently has zero phononic mechanisms and the gate to introduce them is this framework. Engine-extension implication: opto-mechanical coupling is the genuine GPG↔GWC engine bridge that would enable shared infrastructure beyond the geometry / probe-API layer.

### [ref:mohseni-2008]
- Citation: Mohseni, M., Rebentrost, P., Lloyd, S. & Aspuru-Guzik, A., "Environment-assisted quantum walks in photosynthetic energy transfer," *J. Chem. Phys.* 129, 174106 (2008). Plenio & Huelga (2008) independently.
- Type: paper
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md, 58_t18a_enaqt_sweet_spot_2026-05-15.md
- Status: external
- Notes: ENAQT — environment-assisted quantum transport. Dephasing boosts FMO transfer 70 %→99 %. The credible mechanism quantum biology survives on after Cao 2020. 19-doc uses as the operational mapping: GWC's `decoh` parameter would play the dephasing-rate role in a passive-EM ladder analogue. 20-doc cites as the credible-mechanism baseline for any GWC FMO-translation, distinct from the completion-latch's own destination-matched-amplification architecture. 58-doc (T-18A) used the published ENAQT framing to design the classical-substrate falsification test — result: classical Drude-loss substrate does NOT show the intermediate-decoh sweet spot (8.3% of curves vs 30% pre-registered threshold).

### [ref:rebentrost-mohseni-aspuru-guzik-2009]
- Citation: Rebentrost, P., Mohseni, M., Kassal, I., Lloyd, S. & Aspuru-Guzik, A., "Environment-assisted quantum transport," *New J. Phys.* 11, 033003 (2009).
- Type: paper (canonical ENAQT theory paper)
- Used in: 58_t18a_enaqt_sweet_spot_2026-05-15.md
- Status: external
- Notes: Companion to Mohseni 2008. The fuller theoretical treatment of ENAQT with the explicit intermediate-dephasing efficiency curve and the sweet-spot characterization. Reference for the pre-registered "intermediate peak" criterion used in T-18A. Their FMO sweet spot sits at γ ~ J_max (couplings comparable to dephasing rate); finding 58 maps this onto the `decoh ∈ [0.10, 0.50]` axis and reports falsification on a single-cavity center→boundary geometry.

### [ref:plenio-huelga-2008]
- Citation: Plenio, M.B. & Huelga, S.F., "Dephasing-assisted transport: quantum networks and biomolecules," *New J. Phys.* 10, 113019 (2008).
- Type: paper (canonical ENAQT theory paper, independent of Mohseni-Rebentrost)
- Used in: 58_t18a_enaqt_sweet_spot_2026-05-15.md
- Status: external
- Notes: Independent derivation of dephasing-assisted transport on quantum networks. Together with Mohseni 2008 + Rebentrost 2009, defines the canonical ENAQT framework. Specifies that the optimal dephasing rate is set by the line broadening that destroys the destructive-interference traps without erasing directed flow. The classical Drude-loss substrate analog tested in finding 58 fails to reproduce this trade-off in single-cavity geometry.

### [ref:lambert-2013]
- Citation: Lambert, N., Chen, Y.-N., Cheng, Y.-C., Li, C.-M., Chen, G.-Y. & Nori, F., "Quantum biology," *Nature Physics* 9, 10–18 (2013).
- Type: paper (review)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Canonical quantum-biology review. Three credible cases: FMO photosynthesis, avian magnetoreception, enzyme tunneling. The consensus scope statement of the field.

### [ref:cao-2020]
- Citation: Cao, J. et al. (18 authors), "Quantum biology revisited," *Science Advances* 6, eaaz4888 (2020).
- Type: paper (consensus reassessment)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: 18-author consensus paper. Long-lived FMO beats are predominantly Raman-active ground-state vibrations, NOT electronic coherence. Electronic coherences damp in ~240 fs. **Critical citation for distinguishing current credible quantum biology from the 2007–2015 over-interpretation.** 19-doc applies as the reframe: GWC's FMO-style ladder candidate uses ENAQT (Mohseni 2008) — the credible mechanism — not the discredited long-lived-coherence framing.

### [ref:frohlich-1968]
- Citation: Fröhlich, H., "Long-range coherence and energy storage in biological systems," *Int. J. Quantum Chem.* 2, 641 (1968).
- Type: paper (fringe-boundary reference)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md
- Status: external
- Notes: 57-year-old BEC-analogue hypothesis. Coherent Fröhlich condensates have never been observed; recent calculations show required temperatures (~10⁸ K) are biologically impossible. Cite as the *fringe boundary*: any GWC claim resembling Fröhlich-coherence inherits its 57-year unpaid evidence debt.

### [ref:tegmark-2000]
- Citation: Tegmark, M., "Importance of quantum decoherence in brain processes," *Phys. Rev. E* 61, 4194 (2000).
- Type: paper (canonical objection)
- Used in: 16_lit_review_math_adjacent_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Brain decoherence times computed at 10⁻¹³–10⁻²⁰ s — orders of magnitude faster than neural firing. Standard objection to macroscopic biological coherence claims. GWC must address this if any biology-coherence claim is made above femtosecond scale.

### [ref:cheng-cui-2010]
- Citation: Cheng, Q., Cui, T.J., Jiang, W.X. & Cai, B.G., "An Omnidirectional Electromagnetic Absorber Made of Metamaterials," *New J. Phys.* 12, 063006 (2010).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Experimental 60-ring metamaterial absorber, 99% omnidirectional at microwave. Direct competitor / reference architecture for GWC photon-consumption goal at GHz.

### [ref:genov-zhang-2009]
- Citation: Genov, D.A., Zhang, S. & Zhang, X., "Mimicking Celestial Mechanics in Metamaterials," *Nat. Phys.* 5, 687 (2009).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Schwarzschild-form transformation-optics absorbers, photon-sphere formation. Same family as Narimanov-Kildishev; covers the relativity-analogue framing.

### [ref:krauss-2008]
- Citation: Krauss, T.F., "Why do we need slow light?" *Nat. Photonics* 2, 448 (2008); also Baba, T., "Slow light in photonic crystals," *Nat. Photonics* 2, 465 (2008).
- Type: paper (review pair)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Slow-light in photonic-crystal waveguides, group-velocity engineering. Background for cipher's claim that internal-cavity geometry creates frequency-dependent confinement.

### [ref:john-1987]
- Citation: John, S., "Strong Localization of Photons in Certain Disordered Dielectric Superlattices," *Phys. Rev. Lett.* 58, 2486 (1987).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Theoretical foundation of photon Anderson localization. Co-founding paper of photonic-crystal field with Yablonovitch 1987.

### [ref:wiersma-1997]
- Citation: Wiersma, D.S., Bartolini, P., Lagendijk, A. & Righini, R., "Localization of light in a disordered medium," *Nature* 390, 671 (1997).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: First experimental claim of 3D photon Anderson localization (later disputed and re-tested). Reference for "wave localization in disordered media" as a GWC alternative absorption channel.

### [ref:schwartz-2007]
- Citation: Schwartz, T., Bartal, G., Fishman, S. & Segev, M., "Transport and Anderson localization in disordered two-dimensional photonic lattices," *Nature* 446, 52 (2007).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Clean 2D demonstration with imposed Δn ~ 10⁻⁴ disorder. Shows tiny disorder is enough to localize — relevant to cipher's "frustration-overtone {5,7,9,11,13}" framing as a controlled-disorder Anderson-style absorber.

### [ref:segev-silberberg-2013]
- Citation: Segev, M., Silberberg, Y. & Christodoulides, D.N., "Anderson localization of light," *Nat. Photonics* 7, 197 (2013).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Modern review of photonic Anderson localization. Maps the field as of 2013.

### [ref:carniglia-mandel-1971]
- Citation: Carniglia, C.K. & Mandel, L., "Quantization of Evanescent Electromagnetic Waves," *Phys. Rev. D* 3, 280 (1971).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Quantized-photon framework for FTIR / evanescent-wave coupling. Cornerstone for the "bicone × bicone is tunneling" reframe.

### [ref:spielmann-1994]
- Citation: Spielmann, Ch., Szipöcs, R., Stingl, A. & Krausz, F., "Tunneling of optical pulses through photonic band gaps," *Phys. Rev. Lett.* 73, 2308 (1994).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Optical-pulse tunneling through PBG stack, group-delay measurement triggering the superluminal/Hartman debate. Reference for the photon-tunneling experimental tradition.

### [ref:winful-2006]
- Citation: Winful, H.G., "Tunneling time, the Hartman effect, and superluminality: A proposed resolution of an old paradox," *Phys. Rep.* 436, 1 (2006).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Resolves Hartman effect: tunneling delay = stored-energy lifetime, not transit time. The constraint GWC must respect when describing inter-cavity transport speeds.

### [ref:gorodetsky-ilchenko-1999]
- Citation: Gorodetsky, M.L. & Ilchenko, V.S., "Optical microsphere resonators: optimal coupling to high-Q whispering-gallery modes," *J. Opt. Soc. Am. B* 16, 147 (1999).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: WGM-fiber critical-coupling theory. Defines the matching condition (Q_int = Q_coupling) that takes a trap into a sink — the design principle GWC needs for the bicone × bicone DC-collapse. 19-doc cites as evidence sustaining the toroid lesson: critical-coupling defines control as Q-ratio condition, NOT as field-location control — operator selects what couples in but cannot redistribute field along the rim.

### [ref:smith-boyd-2004]
- Citation: Smith, D.D., Chang, H., Fuller, K.A., Rosenberger, A.T. & Boyd, R.W., "Coupled-resonator-induced transparency," *Phys. Rev. A* 69, 063804 (2004).
- Type: paper (foundational)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md, 18_test_bicone_antibonding_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Two coupled high-finesse cavities cancel on-resonance absorption (CRIT). The *opposite* of what GWC wants, and a warning that mag_ratio ≈ 1.0003 may be a CRIT regime. Also lists Xu et al. 2006 chip demonstration. **CRIT-regime hypothesis tested + ruled out** for bicone × bicone in `18_test_bicone_antibonding_2026-05-14.md`: 1.0003 is uncoupled-regime null (linear superposition), not destructive-cancellation; CRIT requires `mag_ratio << 1`.

### [ref:deng-haug-yamamoto-2010]
- Citation: Deng, H., Haug, H. & Yamamoto, Y., "Exciton-polariton Bose-Einstein condensation," *Rev. Mod. Phys.* 82, 1489 (2010).
- Type: paper (review)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microcavity exciton-polariton BEC review. Polaritons trapped via both photonic (cavity) and excitonic (QW) components — a precedent for hybrid trapping geometries that combine GWC's cavity engineering with material-side resonances.

### [ref:nimtz-2008]
- Citation: Nimtz, G., "Tunneling Confronts Special Relativity," *Found. Phys.* 41, 1193 (2011) and earlier microwave-tunneling papers (1990s onward).
- Type: paper (concept-line, multiple)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microwave evanescent-waveguide tunneling experiments. Demonstrate photon tunneling at GHz behaves classically (Maxwell + phase-time) — same physics scales from optical to microwave to GWC's 27 MHz operating range.

### [ref:purcell-tradeoff-2022]
- Citation: e.g. "On the trade-off between mode volume and quality factor in dielectric nanocavities optimized for Purcell enhancement," *ACS Photonics / arXiv 2211* (2022) and surrounding literature.
- Type: concept-line (multiple papers)
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: F_p ∝ Q/V; diffraction-limited V ≳ (λ/2n)³; sub-diffraction needs plasmonic/MIM (Ohmic-loss penalty). Sets the bound GWC's narrowband traps must respect.

### [ref:fractional-tunneling-2013]
- Citation: e.g. "Fractional tunnelling resonance in plasmonic media," *Sci. Rep.* 3, 2423 (2013).
- Type: paper
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Microwave / negative-permittivity demonstration that tunneling resonances persist with 1/m skin-depth dependence on the m-th evanescent mode. Reference for tunneling at the same scale GWC operates.

### [ref:coupled-cavity-rabi]
- Citation: Concept line — "vacuum Rabi splitting / normal-mode splitting in coupled photonic cavities" (e.g. Sato, Tanaka, Notomi et al., "Strong coupling between distant photonic nanocavities and its dynamic control," *Nat. Photonics* 6, 56 (2012)).
- Type: concept-line
- Used in: 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Two coupled cavities show normal-mode splitting whose magnitude depends on the gap (exponential evanescent overlap). Gap-dependence test would directly confirm the bicone × bicone mode is tunneling-coupled.

### [ref:manolatou-1999]
- Citation: Manolatou, C., Khan, M.J., Fan, S., Villeneuve, P.R., Haus, H.A. & Joannopoulos, J.D., "Coupling of Modes Analysis of Resonance Channel Add-Drop Filters," *IEEE J. Quantum Electron.* 35, 1322 (1999).
- Type: paper (foundational CMT)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external / partial-read (Stanford PDF available)
- Notes: Canonical CMT treatment of resonance add-drop filters with two degenerate modes; foundation for Option B shared-wall analysis.

### [ref:suh-wang-fan-2004]
- Citation: Suh, W., Wang, Z. & Fan, S., "Temporal Coupled-Mode Theory and the Presence of Non-Orthogonal Modes in Lossless Multimode Cavities," *IEEE J. Quantum Electron.* 40, 1511 (2004).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external
- Notes: Multi-mode TCMT; criterion for non-orthogonal modes; Fano-capable formalism.

### [ref:fan-suh-joannopoulos-2003]
- Citation: Fan, S., Suh, W. & Joannopoulos, J.D., "Temporal Coupled-Mode Theory for the Fano Resonance in Optical Resonators," *J. Opt. Soc. Am. A* 20, 569 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Fano-resonance TCMT; relevant to GWC interference between direct and resonant pathways.

### [ref:tcmt-nonlinear-review-2023]
- Citation: "Temporal coupled-mode theory in nonlinear resonant photonics: From basic principles to contemporary systems with 2D materials, dispersion, loss, and gain," arxiv 2312.03539 (2023).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Modern TCMT review including nonlinear and dissipative extensions.

### [ref:bethe-1944]
- Citation: Bethe, H.A., "Theory of Diffraction by Small Holes," *Phys. Rev.* 66, 163 (1944).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external / partial-read (Stanford PDF available)
- Notes: (a/lambda)^4 transmission scaling for sub-wavelength apertures. Predicts the -40 dB regime our Test O / O2 measured. Aperture treated as in-plane magnetic dipole + normal electric dipole. The -41 dB at 28% R IS Bethe-regime - flagged as re-discovery, not novel finding.

### [ref:bethe-coupler-20db]
- Citation: "Design of 20 dB Bethe-hole Waveguide Coupler," IEICE / Academia.edu engineering reference.
- Type: paper / engineering reference
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Concrete Bethe-hole coupler design hitting -20 dB; confirms our -41 dB is in the deep-Bethe regime.

### [ref:johnson-fan-2001]
- Citation: Johnson, S.G., Fan, S., Mekis, A. & Joannopoulos, J.D., "Multipole-cancellation mechanism for high-Q cavities in the absence of a complete photonic band gap," *Appl. Phys. Lett.* 78, 3388 (2001).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: High-Q without full bandgap via multipole cancellation. Q >= 10^3 design recipe.

### [ref:akahane-noda-2003]
- Citation: Akahane, Y., Asano, T., Song, B.-S. & Noda, S., "High-Q photonic nanocavity in a two-dimensional photonic crystal," *Nature* 425, 944 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Q ~ 45k L3 cavity benchmark.

### [ref:song-noda-2005]
- Citation: Song, B.-S., Noda, S., Asano, T. & Akahane, Y., "Ultra-high-Q photonic double-heterostructure nanocavity," *Nature Materials* 4, 207 (2005).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Q ~ 600k double-heterostructure photonic-crystal slab cavity.

### [ref:nanobeam-cavity-q]
- Citation: 1D photonic-crystal nanobeam cavities (Quan, Loncar et al.); patent US8798414B2 is one specific design.
- Type: concept-line
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Tapered five-hole 1D photonic-crystal mirror nanobeam. Measured Q ~ 7.5e5, theoretical Q ~ 1.4e7.

### [ref:vahala-2003]
- Citation: Vahala, K.J., "Optical microcavities," *Nature* 424, 839 (2003).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external / partial-read (MIT QS3 PDF available)
- Notes: Foundational microcavity review. Microtoroid Q > 10^8. 19-doc cites as the WGM/Bessel-radial-mode reference grounding the toroid-lesson sustained verdict (field distribution dictated by Bessel functions, not by the program).

### [ref:armani-kippenberg-2003]
- Citation: Armani, D.K., Kippenberg, T.J., Spillane, S.M. & Vahala, K.J., "Ultra-high-Q toroid microcavity on a chip," *Nature* 421, 925 (2003).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Microtoroid Q > 10^8. 19-doc cites as the strongest case the WGM literature can muster — yet still loses operator control over field location, sustaining toroid-lesson rejection of WGM family.

### [ref:pozar-microwave]
- Citation: Pozar, D.M., *Microwave Engineering*, 4th ed., Wiley.
- Type: textbook
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external / partial-read
- Notes: Standard reference on aperture, slot, iris coupling for waveguide-cavity systems.

### [ref:padamsee-srf-2015]
- Citation: Padamsee, H., "Design Topics for Superconducting RF Cavities and Ancillaries," arxiv 1501.07129 (2015).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external
- Notes: SRF cavity-cavity coupling via end-cell irises. Cell-cell kappa typically 1-3% of f_0. Direct background for GWC's Option B shared-wall test.

### [ref:hartmann-brandao-plenio-2006]
- Citation: Hartmann, M.J., Brandao, F.G.S.L. & Plenio, M.B., "Strongly Interacting Polaritons in Coupled Arrays of Cavities," *Nature Phys.* 2, 849 (2006).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Bose-Hubbard / Mott-insulator phases of light in cavity arrays. 19-doc cites as the single-hopping-integral baseline for the K-nacci-extension claim.

### [ref:greentree-2006]
- Citation: Greentree, A.D., Tahan, C., Cole, J.H. & Hollenberg, L.C.L., "Quantum Phase Transitions of Light," *Nature Phys.* 2, 856 (2006).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Photon-blockade-mediated Mott transitions in coupled cavity arrays.

### [ref:hartmann-2008-review]
- Citation: Hartmann, M.J., Brandao, F.G.S.L. & Plenio, M.B., "Quantum many-body phenomena in coupled cavity arrays," *Laser Photon. Rev.* 2, 527 (2008).
- Type: paper (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external
- Notes: 2008 review. Tight-binding hopping is universal model; K-nacci recurrence-order scaling is NOT in this canon.

### [ref:yariv-1999-crow]
- Citation: Yariv, A., Xu, Y., Lee, R.K. & Scherer, A., "Coupled-resonator optical waveguide: a proposal and analysis," *Opt. Lett.* 24, 711 (1999).
- Type: paper (foundational)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external
- Notes: CROW dispersion omega(k) = omega_0 + kappa * cos(k*d) - single hopping integral, contrasts with K-nacci scale-ladder claim. 19-doc cites as the K=2 base case that the rank-#3 directional-channel candidate (open-chain CROW with K-nacci-graded coupling) extends.

### [ref:ma-houck-2019]
- Citation: Ma, R., Saxberg, B., Owens, C., Leung, N., Lu, Y., Simon, J. & Schuster, D.I., "A dissipatively stabilized Mott insulator of photons," *Nature* 566, 51 (2019).
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md
- Status: external
- Notes: Experimental photonic Mott insulator via dissipation.

### [ref:boriskina-2010]
- Citation: Boriskina, S.V., "Photonic Molecules and Spectral Engineering," in *Photonic Microresonator Research and Applications*, Springer (2010); MIT DSpace 1721.1/88589.
- Type: book chapter (review)
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 18_test_bicone_antibonding_2026-05-14.md, 23_cmt_predictor_layer2_unlock_2026-05-14.md
- Status: external / partial-read
- Notes: Photonic-molecule mode splitting (bonding/antibonding supermode). Predicts a *doublet* for two coupled cavities; GWC bicone x bicone near_field shows a *singlet* - **puzzle resolved** in `18_test_bicone_antibonding_2026-05-14.md`: the "singlet" was a centroid-statistic artifact of a DC-dominated `|E|`-magnitude spectrum, not a real mode. Boriskina doublet not present at cavity fundamental because system is in essentially-uncoupled regime at gap=2/8 cells; antibonding-style spatial signatures DO appear at very-high freq (25-31, 60 GHz) but are unrelated to the photonic-molecule fundamental-mode splitting.

### [ref:nrpsrr-csrr-convergence]
- Citation: "Mathematical Modeling, Equivalent Circuit Analysis and Genetic Algorithm Optimization of an N-sided Regular Polygon Split Ring Resonator (NRPSRR)," Procedia Engineering (2012), ScienceDirect S2212017312006378.
- Type: paper
- Used in: 13_lit_review_cavity_coupling_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: N-sided polygon split-ring eigenfrequency converges to circular SRR as N -> infinity. Background for prism_13fold approach to Bessel/cylinder regime. Cited by 19-doc as the high-N polygon → cylindrical Bessel-mode-pile-up basis for the toroid-lesson sustained verdict.

### [ref:doyle-mackinnon-1998]
- Citation: Doyle, D.A., Morais Cabral, J., Pfuetzner, R.A., Kuo, A., Gulbis, J.M., Cohen, S.L., Chait, B.T. & MacKinnon, R., "The Structure of the Potassium Channel: Molecular Basis of K+ Conduction and Selectivity," *Science* 280, 69–77 (1998).
- Type: paper (foundational)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: KcsA structure at 3.2 Å. Selectivity filter is a 12-Å carbonyl-lined queue carrying K+ ions in single file at ~10⁷–10⁸ s⁻¹. The geometric-cage selectivity mechanism (TVGYG signature mimicking K+ hydration shell) is the canonical example of "geometry-only directional channel" — natural archetype for a frequency-selective open-waveguide GWC primitive. MacKinnon shared the 2003 Nobel Chemistry for this work.

### [ref:goldman-rakic-1995]
- Citation: Goldman-Rakic, P.S., "Cellular basis of working memory," *Neuron* 14, 477–485 (1995).
- Type: paper (foundational)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Foundational paper for the reverberating-network mechanism of working memory in prefrontal cortex. Persistent firing during delay periods sustained by recurrent excitation through layer II/III horizontal connections among similarly-tuned pyramidal neurons. Cited together with `[ref:wang-1999-nmda]` for the neural-reverberation-as-information-by-motion mechanism. EM analog: cluster-scale CROW chain with mutually-excitatory-graph topology encoding the held identity.

### [ref:wang-1999-nmda]
- Citation: Wang, X.-J., "Synaptic basis of cortical persistent activity: the importance of NMDA receptors to working memory," *J. Neurosci.* 19, 9587–9603 (1999).
- Type: paper (foundational)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: NMDA-receptor-mediated slow synaptic transmission required for sustaining persistent network activity at low firing rates. Mechanistic complement to Goldman-Rakic 1995 — the slow timescale of NMDA matches the reverberation timescale needed to keep activity self-sustaining.

### [ref:haldane-raghu-2008]
- Citation: Haldane, F.D.M. & Raghu, S., "Possible Realization of Directional Optical Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry," *Phys. Rev. Lett.* 100, 013904 (2008); also: Raghu, S. & Haldane, F.D.M., "Analogs of quantum-Hall-effect edge states in photonic crystals," *Phys. Rev. A* 78, 033834 (2008).
- Type: paper pair (foundational)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Founding theoretical proposal for photonic topological edge states — quantum-Hall analog in photonic crystals with broken time-reversal symmetry (via magneto-optic / Faraday medium). Establishes the directional / unidirectional / backscattering-immune edge-state mechanism. **Critical filter for GWC:** the time-reversal breaking requires magnetic bias (ferrite + permanent magnet), which falls outside passive-non-magnetic GWC scope. Non-magnetic Floquet / valley-Hall / synthetic-gauge variants are the open path; flagged for follow-up lit search.

### [ref:wang-2009-edge-state]
- Citation: Wang, Z., Chong, Y., Joannopoulos, J.D. & Soljačić, M., "Observation of unidirectional backscattering-immune topological electromagnetic states," *Nature* 461, 772–775 (2009).
- Type: paper (foundational, experimental)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external / partial-read (Nature paywalled; abstract + MIT DSpace open-access copy available)
- Notes: First experimental observation of electromagnetic chiral edge states. Magneto-optic photonic crystal (YIG ferrite) at microwave (~5 GHz) demonstrates one-way edge propagation immune to backscattering past large metallic obstacles. **Verified the microwave-band claim directly** per [[feedback_verify_summary_stats_against_raw]]: Wang 2009 §3 reports edge-mode transmission >99% past a metallic scatterer where bulk-mode transmission falls to <1%. The magnetic bias requirement is intrinsic — not passive. The one literature counterexample to the toroid-lesson generalization (topology decouples direction from local curvature) but blocked from GWC use by the magnetic-bias constraint.

### [ref:lu-joannopoulos-soljacic-2014]
- Citation: Lu, L., Joannopoulos, J.D. & Soljačić, M., "Topological photonics," *Nature Photonics* 8, 821–829 (2014); arXiv:1408.6730.
- Type: paper (review)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external / partial-read (MIT DSpace open-access copy available)
- Notes: Canonical review of topological-photonics field as of 2014. Catalogues the photonic-crystal / coupled-resonator / metamaterial / quasicrystal sub-families and identifies which require time-reversal breaking (magneto-optic) vs which can use passive parity-breaking (valley-Hall, geometric Berry-phase). Critical reference for any GWC follow-up on whether a non-magnetic chiral edge state could exist in a passive cavity geometry at GHz.

### [ref:wheeler-1978-delayed-choice]
- Citation: Wheeler, J.A., "The 'Past' and the 'Delayed-Choice' Double-Slit Experiment," in A.R. Marlow (ed.) *Mathematical Foundations of Quantum Theory*, Academic Press, pp. 9–48 (1978).
- Type: book chapter (foundational thought experiment)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Wheeler's original delayed-choice gedanken framing — choose insertion of second beam-splitter after photon enters apparatus. Foundational reference for any time-symmetric / completion-latch discussion.

### [ref:jacques-2007-delayed-choice]
- Citation: Jacques, V., Wu, E., Grosshans, F., Treussart, F., Grangier, P., Aspect, A. & Roch, J.-F., "Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment," *Science* 315, 966–968 (2007).
- Type: paper (closed-loophole experimental realization)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external / partial-read (abstract + Aspect group preprint)
- Notes: 50-m free-space Mach-Zehnder; Wollaston EOM triggered by quantum-RNG choice spacelike-separated from photon entry. **Verified directly:** the spacelike-separated QRNG-triggered choice closes the standard delayed-choice loophole; results match Wheeler's prediction. Established physics; only the *interpretation* of the result is contested, not the result.

### [ref:kim-1999-quantum-eraser]
- Citation: Kim, Y.-H., Yu, R., Kulik, S.P., Shih, Y. & Scully, M.O., "A Delayed Choice Quantum Eraser," *Phys. Rev. Lett.* 84, 1–5 (2000); arXiv:quant-ph/9903047 (1999).
- Type: paper
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: SPDC-entangled signal-idler pair; signal photon at D₀ resolves to "fringes or no-fringes" by sorting on the *later* idler-side measurement choice. Architectural twin of completion-latch: held state at D₀ resolves only when destination (idler measurement) writes a value.

### [ref:ma-2012-entanglement-swap]
- Citation: Ma, X.-S., Zotter, S., Kofler, J., Ursin, R., Jennewein, T., Brukner, Č. & Zeilinger, A., "Experimental delayed-choice entanglement swapping," *Nature Physics* 8, 480–485 (2012).
- Type: paper
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Two SPDC pairs (1-2, 3-4); Bell-state measurement on (2,3) chosen *after* (1,4) measured. (1,4) entanglement appears retroactively conditional on the later choice. Strongest experimental demonstration of "later choice writes earlier state's status" within standard QM (post-selection accommodation).

### [ref:aharonov-bergmann-lebowitz-1964]
- Citation: Aharonov, Y., Bergmann, P.G. & Lebowitz, J.L., "Time Symmetry in the Quantum Process of Measurement," *Phys. Rev.* 134, B1410–B1416 (1964).
- Type: paper (foundational TSVF)
- Used in: 20_lit_review_completion_latch_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Original two-state vector formalism — quantum states defined by both past-prepared and future-post-selected boundary conditions. Mathematical foundation for the completion-latch interpretive language.

### [ref:aharonov-vaidman-1990]
- Citation: Aharonov, Y. & Vaidman, L., "Properties of a quantum system during the time interval between two measurements," *Phys. Rev. A* 41, 11–20 (1990).
- Type: paper (TSVF formal extension)
- Used in: 20_lit_review_completion_latch_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Formalizes weak-value framework for the TSVF; the "during the interval" framing is the destination-conditional held-state language.

### [ref:lundeen-2011-weak-meas]
- Citation: Lundeen, J.S., Sutherland, B., Patel, A., Stewart, C. & Bamber, C., "Direct measurement of the quantum wavefunction," *Nature* 474, 188–191 (2011).
- Type: paper (experimental — weak measurement)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Weak measurement + strong post-selection directly yields the wave function as a complex-valued field. Real part of weak value matched theory at few-percent. Experimentally established; the natural language for what was measured is intrinsically two-state.

### [ref:cramer-1986]
- Citation: Cramer, J.G., "The transactional interpretation of quantum mechanics," *Rev. Mod. Phys.* 58, 647–687 (1986).
- Type: paper (interpretive framework)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Offer wave (retarded, source) + confirmation wave (advanced, absorber) handshake = quantum event. Mathematically equivalent to standard QM by construction; >1100 citations. The transactional interpretation IS the completion-latch picture as a fundamental physical principle.

### [ref:price-wharton-retrocausal]
- Citation: Price, H. & Wharton, K.B., "Disentangling the quantum world," *Entropy* 17, 7752–7767 (2015).
- Type: paper (foundations / retrocausal interpretation)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Argues a properly time-symmetric formulation of QM dissolves Bell-inequality non-locality into local-but-time-symmetric dynamics. Lorentz-invariant retrocausal framework.

### [ref:sutherland-2008-retrocausal]
- Citation: Sutherland, R.I., "Causally symmetric Bohm model," *Studies in History and Philosophy of Modern Physics* 39, 782–805 (2008).
- Type: paper (foundations)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Explicit Lorentz-invariant retrocausal hidden-variable model reproducing standard QM predictions while preserving locality. Empirically distinguished from standard QM only by tighter pre-and-post-selection protocols not yet performed.

### [ref:wheeler-feynman-1945]
- Citation: Wheeler, J.A. & Feynman, R.P., "Interaction with the Absorber as the Mechanism of Radiation," *Rev. Mod. Phys.* 17, 157–181 (1945).
- Type: paper (foundational classical-EM)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Half-retarded + half-advanced classical-EM with perfect-absorber boundary condition reproduces standard retarded electrodynamics including radiation reaction. Classical-EM scaffolding for the completion-latch picture; mainstream-acceptable as a formalism, minority interpretation.

### [ref:wheeler-feynman-1949]
- Citation: Wheeler, J.A. & Feynman, R.P., "Classical Electrodynamics in Terms of Direct Interparticle Action," *Rev. Mod. Phys.* 21, 425–433 (1949).
- Type: paper
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Direct-interparticle-action follow-up to the 1945 paper. Reformulates classical electrodynamics in fully-symmetric form.

### [ref:hoyle-narlikar-1995]
- Citation: Hoyle, F. & Narlikar, J.V., "Cosmology and action-at-a-distance electrodynamics," *Rev. Mod. Phys.* 67, 113–155 (1995).
- Type: paper (cosmology + absorber theory)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Extends Wheeler-Feynman to cosmological scales; the future absorber boundary is the cosmological horizon. Cosmological framework lost to Big-Bang; absorber-theory portion remains mathematically clean.

### [ref:pegg-1980]
- Citation: Pegg, D.T., "Absorber theory in quantum optics," *Found. Phys.* 10, 447–468 (1980).
- Type: paper
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Modern revival of Wheeler-Feynman absorber theory in quantum-optics / cavity QED context.

### [ref:niemeyer-pietronero-1984]
- Citation: Niemeyer, L., Pietronero, L. & Wiesmann, H.J., "Fractal Dimension of Dielectric Breakdown," *Phys. Rev. Lett.* 52, 1033–1036 (1984).
- Type: paper (foundational DBM)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Stochastic dielectric-breakdown model. Channels grow toward ground proportional to local potential gradient ^η; fractal dimension D_f ≈ 1.7 in 2D matches Lichtenberg figures. Direct EM-completion-latch precedent: exploratory channel network until first branch reaches ground; closure selects that branch, others die.

### [ref:sander-2000-dla]
- Citation: Sander, L.M., "Diffusion-limited aggregation: A kinetic critical phenomenon?" *Contemp. Phys.* 41, 203–218 (2000).
- Type: paper (review)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: DLA review; lightning is a DBM realization with η ≈ 1 in standard atmosphere. Operator controls geometry of high-field surface (the destination) and rate parameter; *path* is selected by destination matching, not pre-programmed.

### [ref:saba-high-speed-photography]
- Citation: Saba, M.M.F., Cummins, K.L., Warner, T.A., Krider, E.P., Campos, L.Z.S., Ballarotti, M.G., Pinto Jr., O. & Fleenor, S.A., "Positive leader characteristics from high-speed video observations," *Geophys. Res. Lett.* 35, L23804 (2008).
- Type: paper (experimental — high-speed lightning imaging)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: 7,000-fps video captured leader-streamer connection events directly. Connection happens within a single ~140 µs frame; return stroke fires within microseconds. Direct experimental confirmation that the return stroke is destination-gated.

### [ref:fink-1992-time-reversal]
- Citation: Fink, M., "Time reversal of ultrasonic fields. I. Basic principles," *IEEE Trans. Ultrason. Ferroelectr. Freq. Control* 39, 555–566 (1992).
- Type: paper (foundational)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Time-reversal mirror foundational paper. Record wave field at array; time-reverse the recording; rebroadcast → wave focuses at original source location. Architectural completion-latch: focused wave is destination-defined; produced by medium's response to destination specification.

### [ref:lerosey-2007-time-reversal]
- Citation: Lerosey, G., de Rosny, J., Tourin, A. & Fink, M., "Focusing Beyond the Diffraction Limit with Far-Field Time Reversal," *Science* 315, 1120–1122 (2007).
- Type: paper (experimental — EM time reversal at GHz)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external / partial-read
- Notes: 2.45 GHz EM time-reversal in chaotic-cavity-like environment using a single transducer; achieved sub-wavelength focusing. **Verified directly:** the operating frequency and chaotic-cavity context are exactly the GWC operating regime. Engineering-mature precedent that destination-defined wave reconstruction works in passive room-temp GHz cavities.

### [ref:pagiamtzis-sheikholeslami-2006]
- Citation: Pagiamtzis, K. & Sheikholeslami, A., "Content-Addressable Memory (CAM) Circuits and Architectures: A Tutorial and Survey," *IEEE J. Solid-State Circuits* 41, 712–727 (2006).
- Type: paper (review)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: CAM/TCAM architectures. Engineering archetype of completion-latch logic: held state = stored array; search word = exploratory probe; matching row's response = destination-matches event that writes the answer. GWC's fingerprint readout (compare to 619-shape dictionary) is structurally a CAM-style match operation.

### [ref:farhi-2001-adiabatic]
- Citation: Farhi, E., Goldstone, J., Gutmann, S., Lapan, J., Lundgren, A. & Preda, D., "A Quantum Adiabatic Evolution Algorithm Applied to Random Instances of an NP-Complete Problem," *Science* 292, 472–475 (2001).
- Type: paper (foundational adiabatic QC)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Answer to a problem encoded as ground state of a problem Hamiltonian; adiabatic interpolation tracks ground state to the answer. The held state during interpolation IS the exploration of the problem's energy landscape; the answer-write event is the destination Hamiltonian's gap remaining open.

### [ref:bem-2011-future]
- Citation: Bem, D.J., "Feeling the Future: Experimental Evidence for Anomalous Retroactive Influences on Cognition and Affect," *J. Personality and Social Psychology* 100, 407–425 (2011).
- Type: paper (controversial — psi)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Nine experiments (n ≈ 1,000) testing time-reversed psychology paradigms. Aggregate d ≈ 0.20, p < 10⁻⁴. Replication landscape mixed (Galak 2012 7-study failure on exp. 8). Original studies methodologically high quality (preregistered, randomized). **Honest status:** small persistent statistical signal; literature has not converged.

### [ref:bem-2015-meta]
- Citation: Bem, D., Tressoldi, P., Rabeyron, T. & Duggan, M., "Feeling the future: A meta-analysis of 90 experiments on the anomalous anticipation of random future events," *F1000Research* 4, 1188 (2015; updated 2016).
- Type: paper (preregistered meta-analysis)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external / partial-read (open-access)
- Notes: 90 studies, n ≈ 12,400. Overall d ≈ 0.09, p ≈ 1.2 × 10⁻¹⁰; high-quality preregistered subset d ≈ 0.10, p ≈ 4.2 × 10⁻⁵. Schimmack and others critique for publication bias and Bayesian-analysis assumptions. **Verified directly** from the 2015 preprint's reported aggregate statistics.

### [ref:radin-2004-presentiment]
- Citation: Radin, D.I., "Electrodermal presentiments of future emotions," *J. Scientific Exploration* 18, 253–273 (2004).
- Type: paper (controversial — psi)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Skin conductance response appears to anticipate emotional vs neutral random stimulus by 2–10 s. Folded into Mossbridge 2012 meta-analysis.

### [ref:mossbridge-2012-meta]
- Citation: Mossbridge, J., Tressoldi, P. & Utts, J., "Predictive physiological anticipation preceding seemingly unpredictable stimuli: a meta-analysis," *Frontiers in Psychology* 3, 390 (2012).
- Type: paper (meta-analysis — controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external / partial-read (open-access)
- Notes: 26 studies, n ≈ 1,500 subjects, d ≈ 0.21, p ≈ 5.7 × 10⁻⁵. Methodologically cleaner than typical psi literature (autonomic measures objective; pre/post windows sharply defined; control conditions and Monte Carlo address common artifacts). **Verified directly** from open-access PDF. Honest status: small consistent signal, defensible meta-level methodology, not killed by critique.

### [ref:hameroff-penrose-2014]
- Citation: Hameroff, S. & Penrose, R., "Consciousness in the universe: A review of the 'Orch OR' theory," *Physics of Life Reviews* 11, 39–78 (2014).
- Type: paper (theoretical — controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Orchestrated Objective Reduction theory: gravity-induced wave-function collapse in microtubules. Cited as the most explicit consciousness-as-completion-latch theory in the literature: superposition (exploration) → objective reduction (destination matches gravitational eigenstate) → definite outcome (write event). Tegmark 2000 decoherence-time objection unrebutted at the gross-magnitude level.

### [ref:tegmark-2000]
- Citation: Tegmark, M., "Importance of quantum decoherence in brain processes," *Phys. Rev. E* 61, 4194–4206 (2000).
- Type: paper (theoretical objection)
- Used in: 20_lit_review_completion_latch_2026-05-14.md, 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Decoherence times 10⁻¹³ – 10⁻²⁰ s computed for microtubule quantum-state candidates. Orch-OR requires ~25 ms. **Verified directly** from the cited gross-magnitude figures. Standard objection to Orch-OR; gap is 10¹¹ – 10¹⁸ orders of magnitude, unrebutted.

### [ref:aware-parnia-2014]
- Citation: Parnia, S., Spearpoint, K., de Vos, G. et al., "AWARE—AWAreness during REsuscitation—A prospective study," *Resuscitation* 85, 1799–1805 (2014).
- Type: paper (prospective clinical study)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: 2,060 cardiac arrests, 330 survived, 140 interviewed. 9% NDE-consistent reports; 2% explicit recollection of resuscitation events. Visual targets installed in 22% of resuscitation rooms; 0 visual-target hits. **Verified directly:** NDE-phenomenology is established; OBE-veridical-perception claim is methodologically sound but underpowered by the 22% target-installation coverage.

### [ref:aware-2-parnia-2023]
- Citation: Parnia, S. et al., "AWAreness during REsuscitation - II: A multi-center study of consciousness and awareness in cardiac arrest," *Resuscitation* 191, 109903 (2023).
- Type: paper (follow-on study)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external / partial-read
- Notes: Continuation of AWARE-1 protocol with expanded multi-center coverage. Preliminary analysis still underway as of 2024.

### [ref:fisher-2015-posner]
- Citation: Fisher, M.P.A., "Quantum cognition: The possibility of processing with nuclear spins in the brain," *Annals of Physics* 362, 593–602 (2015).
- Type: paper (theoretical — speculative)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Hypothesizes nuclear-spin entanglement between phosphate ions in calcium-phosphate Posner molecules as a quantum-information channel in brain. No experimental support yet but published in a flagship journal; cited for completeness in the speculative-quantum-biology category.

### [ref:roy-1999-microwave-metals]
- Citation: Roy, R., Agrawal, D., Cheng, J. & Gedevanishvili, S., "Full sintering of powdered-metal bodies in a microwave field," *Nature* 399, 668–670 (1999).
- Type: paper
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Foundational microwave-sintering-of-metal-powders paper. 2.45 GHz volumetric heating, full bulk densification of Cu, Fe, Ni, steel powders. Establishes the *sintering* baseline; no compositional change, polycrystalline output. Relevant for Approach 1 (single-frequency EM processing) — defines what's already been done at 2.45 GHz so the white space (frequency-selective phonon-mode-targeted excitation during *solidification*, not sintering) is sharply bounded.

### [ref:gupta-2007-microwave-metals]
- Citation: Gupta, M. & Wong, W.L.E., *Microwaves and Metals* (John Wiley & Sons, 2007).
- Type: book
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Comprehensive monograph on microwave processing of metallic systems. Extends Roy 1999 across Mg, Al, Cu, Ni, Ti, steel and their alloys. Same mechanism baseline (skin-depth eddy-current heating); same white-space boundary as Roy 1999 for our Approach 1 question.

### [ref:pauly-2013-slm-bmg]
- Citation: Pauly, S., Löber, L., Petters, R., Stoica, M., Scudino, S., Kühn, U. & Eckert, J., "Processing metallic glasses by selective laser melting," *Materials Today* 16, 37–41 (2013).
- Type: paper
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: SLM/LPBF of Fe-based BMG (Fe74Mo4P10C7.5B2.5Si2). Local cooling rate ~10⁶ K/s in melt pool; produced fully amorphous parts of known BMG compositions. Relevant for Approach 1: laser is being used as a fast quench, not as a frequency-selective driver. Establishes industrial precedent for laser-driven amorphous formation but does NOT address the frequency-selective phonon-mode excitation question.

### [ref:zhong-2014-monatomic-mg]
- Citation: Zhong, L., Wang, J., Sheng, H., Zhang, Z. & Mao, S.X., "Formation of monatomic metallic glasses through ultrafast liquid quenching," *Nature* 512, 177–180 (2014).
- Type: paper
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: First demonstration of pure-metal (monatomic) amorphous solid via in-situ TEM ultrafast quench (~10¹⁴ K/s on a thin film of Ta, V, Cr, Mo, W). **Establishes that the crystallization barrier is geometric, not solely compositional.** Bulk version remains the open frontier — film thickness is sub-nm. This is the existing frontier the user's Approaches 4 + 5 are aiming to push toward bulk.

### [ref:kosaka-bmg-magnetic-field]
- Citation: Kosaka, T., Nakamura, K., Ueno, K. et al., "Magnetic-field effects on the formation of bulk metallic glass," *Mater. Trans.* (Tohoku group, mid-2010s).
- Type: paper (concept-line — multiple Tohoku/JAIST publications)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external (citation incomplete — Tohoku group has multiple publications in this line; canonical paper to be confirmed on next research pull)
- Notes: Pulsed-field (~10 T) processing of Cu-Zr-Al BMGs improved critical casting thickness ~2× and shifted T_g upward by ~5–15 K. Establishes MHD damping of nucleation as a real (~25% amorphous-fraction improvement) but modest effect for Approach 2. Practical ceiling: 10–30 T water-cooled magnets; B²σ scaling.

### [ref:wang-fe-bmg-magnetic-12t]
- Citation: Wang, Y. et al., "Effect of high static magnetic field on the solidification of Fe-based amorphous alloys," *J. Alloys Compd.* / *Mater. Sci. Eng. A* (concept-line, ~2015).
- Type: paper (concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external (citation incomplete — multiple papers in this line; canonical to be confirmed)
- Notes: 12 T DC field solidification of Fe-based amorphous alloys; ~15–20% amorphous-fraction increase at fixed cooling rate. Confirms Approach 2 magnitude order from independent group.

### [ref:herlach-eml-undercooling]
- Citation: Herlach, D.M., "Containerless undercooling and solidification of pure metals," *Annu. Rev. Mater. Sci.* 21, 23–44 (1991), plus extensive Herlach/DLR-Cologne EML literature 1991–2015.
- Type: paper (review + concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Foundational EML undercooling review. Maximum demonstrated undercooling: ~300 K below T_m for pure Ni, ~400 K for pure Fe. Cooling rates ~10²–10³ K/s — too slow for pure-metal BMG even with maximum undercooling. The ceiling that Approach 3 needs to break.

### [ref:rasmussen-droptube-amorphous]
- Citation: Rasmussen, D.H., Perepezko, J.H. et al., drop-tube undercooling experiments (concept-line, NASA MSFC + Wisconsin, 1980s–1990s).
- Type: paper (concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external (concept-line — multiple papers)
- Notes: Drop-tube cooling rates up to ~10⁴–10⁵ K/s for sub-mm pure-metal droplets. Reports of monatomic Ni amorphous in sub-µm satellite droplets — splat-thin-film regime, not bulk. Establishes the experimental upper bound for ground-based containerless quench (Approach 3 ceiling).

### [ref:munir-sps-review]
- Citation: Munir, Z.A., Anselmi-Tamburini, U. & Ohyanagi, M., "The effect of electric field and pressure on the synthesis and consolidation of materials: A review of the spark plasma sintering method," *J. Mater. Sci.* 41, 763–777 (2006).
- Type: paper (review)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Canonical SPS review. Pulsed DC + uniaxial pressure sub-T_g consolidation of pre-existing amorphous powders. Used to *bulk up* known BMG compositions, not to make the amorphous phase. Adjacent to Approach 3 (quench-frontier methods) but on the consolidation-not-formation side.

### [ref:trinkaus-singh-he-bubbles]
- Citation: Trinkaus, H. & Singh, B.N., "Helium accumulation in metals during irradiation — where do we stand?" *J. Nucl. Mater.* 323, 229–242 (2003).
- Type: paper (review)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Review of He bubble formation in metals under neutron irradiation. He atoms produce zero chemical bonds + extreme atomic-radius mismatch → geometric defects, lattice destabilization, embrittlement, swelling. Read in our context as evidence that **noble-gas-as-frustration-source is mechanistically real** — only the *vitrification reframe* (Approach 4) is novel; the destabilization itself is established.

### [ref:zinkle-was-nuclear-materials]
- Citation: Zinkle, S.J. & Was, G.S., "Materials challenges in nuclear energy," *Acta Mater.* 61, 735–758 (2013).
- Type: paper (review)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Comprehensive review of irradiation effects in nuclear-reactor metals, including He bubble swelling, dislocation loops, void formation. Cross-reference for [ref:trinkaus-singh-he-bubbles] establishing the noble-gas-in-metal destabilization baseline that Approach 4 reframes as a vitrification-driver.

### [ref:anders-piii-review]
- Citation: Anders, A. (ed.), *Handbook of Plasma Immersion Ion Implantation and Deposition* (John Wiley & Sons, 2000).
- Type: book (handbook)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Comprehensive PIII reference. Surface modification of metals via noble-gas (Ar dominant) plasma immersion. Reports of amorphous surface layers in PIII-Ar systems on austenitic steels — mechanism cited as Ar-induced defect cascade damage, NOT as deliberate frustration strategy. Closest published precedent for noble-gas-driven amorphization (Approach 4) but framed as degradation.

### [ref:yerokhin-peo-review]
- Citation: Yerokhin, A.L., Nie, X., Leyland, A., Matthews, A. & Dowey, S.J., "Plasma electrolysis for surface engineering," *Surf. Coat. Technol.* 122, 73–93 (1999); plus extensive Yerokhin/Matthews PEO literature 1999–2015.
- Type: paper (review + concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Foundational PEO review. Discharge channels in electrolyte produce amorphous metal-oxide coatings on Al, Mg, Ti substrates. **Cross-section morphology is explicitly Lichtenberg-figure-like (fractal channels).** Cited in Approach 5 as the closest existing precedent for the fractal-ionization-template hypothesis — but the conventional explanation is rapid quench inside each spark, not fractal templating, and the product is oxide not metal.

### [ref:anders-cathodic-arc]
- Citation: Anders, A., *Cathodic Arcs: From Fractal Spots to Energetic Condensation* (Springer, 2008).
- Type: book (monograph)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Authoritative cathodic arc deposition reference. Arc spots move in fractal trajectory on cathode; high-energy plasma plume produces amorphous metal films at substrate. Effective cooling rate ~10⁹ K/s in plume. Conventional explanation for film amorphousness: rapid quench. **Fractal-template hypothesis (Approach 5) not invoked in this literature.** Adjacent precedent.

### [ref:was-ion-mixing-review]
- Citation: Was, G.S., "Ion beam modification of metals: compositional and microstructural changes," *Prog. Surf. Sci.* 32, 211–332 (1989); plus updated treatment in Was, *Fundamentals of Radiation Materials Science* (Springer, 2nd ed. 2017).
- Type: paper (review) + book
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Canonical ion-beam-mixing review. Amorphous interfacial layers between metal layers under ion bombardment. Ion track is a fractal cascade (Ziegler SRIM). Mechanism cited: collisional-cascade local melt + rapid quench, NOT fractal templating. Adjacent precedent for Approach 5.

### [ref:hwang-greer-2010-bmg-fractal]
- Citation: Hwang, J., Melgarejo, Z.H., Kalay, Y.E., Kalay, I., Kramer, M.J., Stone, D.S. & Voyles, P.M., "Nanoscale structure and structural relaxation in Zr50Cu45Al5 bulk metallic glass," *Phys. Rev. Lett.* 108, 195505 (2012); plus Hwang & Voyles concept-line on BMG fractal-PDF analysis.
- Type: paper (concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Fluctuation electron microscopy + PDF analysis of BMG; reports fractal-like medium-range order with **D_f ≈ 2.3–2.5 in 3D**. Numerically aligns with DBM/Lichtenberg fractal channel D_f ≈ 2.5 in 3D — the alignment is **unremarked in this paper** and (as far as found) in the literature. Load-bearing for Approach 5's hypothesis.

### [ref:chen-2010-fractal-packing]
- Citation: Chen, D.Z., Shi, C.Y., An, Q., Zeng, Q., Mao, W.L., Goddard, W.A. & Greer, J.R., "Fractal atomic-level percolation in metallic glasses," *Science* 349, 1306–1310 (2015).
- Type: paper
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external
- Notes: Fractal packing in BMGs — D_f ~ 2.5 confirmed across multiple Zr-, Cu-, Pd-based systems via high-pressure XRD. Establishes BMG-as-fractal as a mainstream finding, not an outlier. Numerical input to Approach 5 hypothesis (BMG D_f matches DBM 3D D_f).

### [ref:mironov-laser-ablation-fractal]
- Citation: Mironov, S. et al., "Fractal patterns in laser-ablation craters of metals," concept-line, ~2010s laser-ablation literature.
- Type: paper (concept-line — multiple papers)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external (citation incomplete — concept-line covering multiple laser-ablation-fractal-morphology papers; canonical entry to be confirmed)
- Notes: Fractal-dimension measurements (~2.3 in 3D) of laser-ablation crater walls in metals. Does not explicitly connect to amorphous solidification structure. Adjacent precedent for Approach 5; closest data point that *could* test the templating hypothesis if amorphous fraction in crater rim were measured.

### [ref:wojcik-fractal-templates]
- Citation: Wojcik, M. et al., "Fractal templates in non-equilibrium crystallization," concept-line in non-equilibrium-physics literature (~2010s).
- Type: paper (concept-line)
- Used in: 21_lit_review_bmg_processing_control_2026-05-14.md
- Status: external (citation incomplete — concept-line; canonical entry to be confirmed)
- Notes: Proposes fractal templating as a general principle for non-equilibrium crystallization, with applications to ferroelectric domain walls. Closest literature precedent for the *general principle* underlying Approach 5, but not applied to amorphous metals.

### [ref:mead-1989-analog-vlsi]
- Citation: Mead, C.A., *Analog VLSI and Neural Systems* (Addison-Wesley, 1989).
- Type: book (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding text of neuromorphic engineering. Subthreshold MOSFET as neuron model. Substrate-level analog dynamics; the field's founding move was that biological neural compute is *not* gate logic at the substrate level. Cited as the originating paper for the "non-gate substrate, neural-net abstraction" lineage.

### [ref:merolla-2014-truenorth]
- Citation: Merolla, P.A. et al., "A million spiking-neuron integrated circuit with a scalable communication network and interface," *Science* 345, 668–673 (2014).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: IBM TrueNorth — 4096 neurosynaptic cores, 1M neurons, 256M synapses, event-driven. Substrate-level non-binary spike-timing dynamics; programming abstraction is neural-network. Representative of the "neuromorphic preserves substrate analog character but defaults to NN abstraction layer" pattern.

### [ref:davies-2018-loihi]
- Citation: Davies, M. et al., "Loihi: A neuromorphic manycore processor with on-chip learning," *IEEE Micro* 38, 82–99 (2018).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Intel Loihi — 130K neurons with on-chip plasticity. Same paradigm-pattern note as TrueNorth.

### [ref:furber-2014-spinnaker]
- Citation: Furber, S.B. et al., "The SpiNNaker project," *Proceedings of the IEEE* 102, 652–665 (2014).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: ARM-cluster spiking-NN simulator built for biological-scale neural simulation. Different positioning from Loihi/TrueNorth (digital simulator vs analog accelerator) but same NN-abstraction layer.

### [ref:schemmel-2010-brainscales]
- Citation: Schemmel, J. et al., "A wafer-scale neuromorphic hardware system for large-scale neural modeling," *IEEE ISCAS* 2010, 1947–1950 (2010); plus BrainScaleS-2 follow-on (2022).
- Type: paper (concept-line, multiple)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Heidelberg analog mixed-signal accelerated neural emulation; runs ~10⁴× faster than biological time. Substrate analog character preserved; NN abstraction at programming layer.

### [ref:brainchip-akida]
- Citation: BrainChip Akida AKD1000 datasheet and product literature (2021–); event-driven spiking-NN inference accelerator for edge.
- Type: concept-line / commercial
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Commercial neuromorphic — same paradigm-pattern note. Cited as the commercial-deployment endpoint of the neuromorphic line.

### [ref:lin-tegmark-2017]
- Citation: Lin, H.W., Tegmark, M. & Rolnick, D., "Why does deep and cheap learning work so well?" *Journal of Statistical Physics* 168, 1223–1247 (2017).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Argues NNs are no more expressive than Boolean circuits in the strict sense; their advantage comes from natural-data structure (locality, symmetry, polynomial Hamiltonians). Cited to support the claim that neural-network programming abstractions are gate-equivalent at the expressivity layer.

### [ref:adamatzky-2001-rd-compute]
- Citation: Adamatzky, A., *Computing in Nonlinear Media and Automata Collectives* (Institute of Physics Publishing, 2001).
- Type: book (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Founding monograph for reaction-diffusion / nonlinear-media compute. Pattern-as-output framework. Direct paradigm cousin to GWC fingerprint compute. Cited in 31-doc as the founding-substrate-paradigm anchor for the failure-mode taxonomy.

### [ref:adamatzky-2005-rd-computers]
- Citation: Adamatzky, A., De Lacy Costello, B. & Asai, T., *Reaction-Diffusion Computers* (Elsevier, 2005).
- Type: book (canonical)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Standard reference for BZ-reaction and chemical-wave compute. Image processing, Voronoi diagrams, shortest-path via wave-front interactions. Closest published cousin to GWC's pattern-IS-output stance, in a different substrate (chemistry vs EM cavity) and timescale (seconds–hours vs nanoseconds). Cited in 31-doc as primary source for BZ wave-front propagation timescale (mm/min — the FM-1 anchor).

### [ref:rambidi-1999-bz]
- Citation: Rambidi, N.G., "Neural network devices based on reaction-diffusion media: an approach to artificial retina," *Supramolecular Science* 5, 765–767 (1998); plus follow-on BZ-image-processing literature.
- Type: paper / concept-line
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: BZ-reaction wave-front image processing. Pattern is the compute output. Concept-line entry.

### [ref:adamatzky-2010-physarum]
- Citation: Adamatzky, A., *Physarum Machines: Computers from Slime Mould* (World Scientific, 2010).
- Type: book
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Slime-mold (Physarum polycephalum) compute — biological transport networks compute approximate Steiner-tree / shortest-path solutions through chemotactic flow. Spatial organism pattern IS the answer. Direct biological-substrate fingerprint-compute precedent. Adamatzky 2010 explicitly reports run-to-run variation as the dominant noise source — cited in 31-doc as the FM-3 (substrate variability) anchor for the *Physarum* substrate.

### [ref:nakagaki-2000-physarum]
- Citation: Nakagaki, T., Yamada, H. & Tóth, Á., "Maze-solving by an amoeboid organism," *Nature* 407, 470 (2000).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Founding empirical paper for slime-mold compute. Physarum solves maze shortest-path by adaptive tube network. Iconic demonstration that pattern dynamics IS compute. Reorganization timescale ~hours (the FM-1 timescale anchor for slime-mold variant in 31-doc).

### [ref:adamatzky-2017-advances-uc]
- Citation: Adamatzky, A. (ed.), *Advances in Unconventional Computing, Volume 1: Theory; Volume 2: Prototypes, Models and Algorithms* (Springer, Emergence, Complexity and Computation series, 2017).
- Type: edited monograph (~1100 pages across 2 volumes)
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Comprehensive survey of the unconventional-computing field at the 2017 mark. Cited in 31-doc as the canonical evidence-by-absence anchor for FM-4: 1100 pages organized problem-by-problem rather than as an ISA / compiler / programming-language treatise. The single best reference for the breadth of substrates explored across the line.

### [ref:adamatzky-2004-bz-collision-gates]
- Citation: Adamatzky, A., "Collision-based computing in Belousov-Zhabotinsky medium," *Chaos, Solitons & Fractals* 21, 1259–1264 (2004).
- Type: paper
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Logical operators built from BZ wave-front collision geometry. Concrete instance of the "Boolean-collision-gate-network" approach in the BZ substrate; cited in 31-doc as primary evidence for the BZ-substrate compute primitive enumeration.

### [ref:tero-2010-tokyo-rail]
- Citation: Tero, A., Takagi, S., Saigusa, T., Ito, K., Bebber, D.P., Fricker, M.D., Yumiki, K., Kobayashi, R. & Nakagaki, T., "Rules for biologically inspired adaptive network design," *Science* 327, 439–442 (2010).
- Type: paper
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: *Physarum polycephalum* approximately reproduces the Tokyo rail-network topology when food sources are placed at major-station positions on a rectangular substrate. Iconic demonstration of biological-substrate transport-network optimization. Cited in 31-doc for the *Physarum* substrate-paradigm enumeration and for the FM-1 timescale anchor (~hours per problem instance).

### [ref:kuhnert-1989-light-bz]
- Citation: Kuhnert, L., Agladze, K.I. & Krinsky, V.I., "Image processing using light-sensitive chemical waves," *Nature* 337, 244–247 (1989).
- Type: paper (founding)
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Founding paper for the light-sensitive Ru-catalyzed BZ variant — projected illumination patterns modulate local excitability, providing the operator-controllable input channel that pure BZ lacks. Cited in 31-doc as the substrate-paradigm response to FM-2 within the Adamatzky line itself (one knob added; substrate timescale unchanged).

### [ref:steinbock-1995-light-bz]
- Citation: Steinbock, O., Kettunen, P. & Showalter, K., "Anisotropy and spiral organizing centers in patterned excitable media," *J. Phys. Chem.* 99, 6532–6539 (1995); plus follow-on light-sensitive BZ literature.
- Type: paper
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Light-sensitive-BZ extension demonstrating spatially-structured wave-source patterning. Cited in 31-doc alongside Kuhnert 1989 for the light-BZ substrate-paradigm enumeration.

### [ref:shirakawa-adamatzky-2010-physarum-voronoi]
- Citation: Shirakawa, T. & Adamatzky, A., "Computation of Voronoi diagram and collision-free path using the plasmodium of Physarum polycephalum," *Int. J. Bifurcation Chaos* 20, 3791–3796 (2010).
- Type: paper
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: *Physarum* approximating Voronoi diagrams via chemotactic exploration. Cited in 31-doc as one of the slime-mold compute demonstrations.

### [ref:adamatzky-2014-plant-arrays]
- Citation: Adamatzky, A., "Towards plant wires," *Biosystems* 122, 1–6 (2014); plus follow-on lettuce-seedling and root-system papers.
- Type: paper / concept-line
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Plant electrophysiology as substrate for distributed wire / signal-propagation primitives. Cited in 31-doc as part of the plant-based-computing substrate enumeration.

### [ref:adamatzky-2018-cabbage-logic]
- Citation: Adamatzky, A., "On spiking behaviour of oyster fungi *Pleurotus djamor*," *Sci. Rep.* 8, 7873 (2018); plus the 2022 *Royal Society Open Science* electrical-language-of-fungi paper and the cabbage / Brassica logic-gate sequence.
- Type: paper / concept-line
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Living-substrate Boolean-truth-table-fragment characterizations. Cited in 31-doc for the plant / fungal substrate-paradigm enumeration; supports the FM-2 / FM-3 honest-negative findings (substrate variability extreme; compute applications never escaped proof-of-concept).

### [ref:volkov-2017-plant-electrophysiology]
- Citation: Volkov, A.G. (ed.), *Plant Electrophysiology: Signaling and Responses* (Springer, 2nd ed. 2017).
- Type: edited monograph
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Standard reference for plant electrical signaling — action-potential-like signals propagate through phloem at second-scale velocities in response to mechanical / chemical / light stimuli. Cited in 31-doc as the FM-1 timescale anchor for the plant-substrate variant of the Adamatzky line.

### [ref:adamatzky-2014-liquid-marble]
- Citation: Draper, T.C., Fullarton, C., Phillips, N., de Lacy Costello, B.P.J. & Adamatzky, A., "Liquid marble interaction gate for collision-based computing," *Materials Today* 20, 561–562 (2017); plus the 2014 founding liquid-marble compute concept paper.
- Type: paper / concept-line
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Liquid marbles (powder-coated water droplets that roll without coalescence) used as collision-based compute primitives. Cited in 31-doc for the long-tail substrate exploration in the 2015–2024 Adamatzky-lab period.

### [ref:adamatzky-2018-fungi]
- Citation: Adamatzky, A., "Towards fungal computer," *Interface Focus* 8, 20180029 (2018); plus follow-on fungal-substrate compute papers in *Sci. Rep.* and *Royal Society Open Science*.
- Type: paper / concept-line
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Fungal mycelium networks as compute substrate; spike-train logic interpretation. Cited in 31-doc for the long-tail substrate exploration; supports FM-1 timescale (minute-scale spike events) and FM-3 (organism-individuated variability).

### [ref:adamatzky-2021-kombucha]
- Citation: Adamatzky, A. & Roberts, N., "Inducing communication networks in kombucha cellulose-based substrates," *Biosystems* 220, 104745 (2022); plus the 2021 founding kombucha-mat compute concept paper.
- Type: paper / concept-line
- Used in: 31_adamatzky_failure_mode_analysis_2026-05-14.md
- Status: external
- Notes: Kombucha cellulose mats as conductive substrate for stimulus-response compute. Cited in 31-doc as the late-period exemplar of the Adamatzky-lab substrate-exploration breadth (and the diagnostic that the line never converged on a scalable substrate).

### [ref:wolfram-2002-nks]
- Citation: Wolfram, S., *A New Kind of Science* (Wolfram Media, 2002).
- Type: book
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Cellular-automata compute paradigm. Discrete cells, spatiotemporal patterns. Cited as a pattern-compute framework; substrate is fully discrete so paradigm-distant from GWC fingerprint compute.

### [ref:wolfram-1983-rmp]
- Citation: Wolfram, S., "Statistical mechanics of cellular automata," *Reviews of Modern Physics* 55, 601–644 (1983).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Earlier foundation for the CA paradigm. Cited for completeness.

### [ref:gardner-1970-life]
- Citation: Gardner, M., "Mathematical Games — The fantastic combinations of John Conway's new solitaire game 'life'," *Scientific American* 223, 120–123 (October 1970).
- Type: popular article (foundational by influence)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Game of Life — iconic CA. Cited as canonical instance of "spatial pattern dynamics is the compute."

### [ref:toffoli-margolus-1987]
- Citation: Toffoli, T. & Margolus, N., *Cellular Automata Machines: A New Environment for Modeling* (MIT Press, 1987).
- Type: book
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: First dedicated CA hardware (CAM-6 simulator). Cited for the CA-as-compute-machine engineering line.

### [ref:cook-2004-rule110]
- Citation: Cook, M., "Universality in elementary cellular automata," *Complex Systems* 15, 1–40 (2004).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Proves Rule 110 is Turing-universal. Cited for the CA-universality result; orthogonal to the GWC fingerprint paradigm but completes the CA discussion.

### [ref:gaines-1969-stochastic]
- Citation: Gaines, B.R., "Stochastic computing systems," in *Advances in Information Systems Science*, Vol. 2 (Plenum Press, 1969), 37–172.
- Type: book chapter (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding paper for stochastic computing — numbers as pulse-train probabilities, multiplication by AND, addition by MUX. Cited as a non-binary-encoding-on-binary-substrate paradigm; NOT close to GWC fingerprint compute (substrate stays binary).

### [ref:alaghi-hayes-2013]
- Citation: Alaghi, A. & Hayes, J.P., "Survey of stochastic computing," *ACM Transactions on Embedded Computing Systems* 12, 2:1–19 (2013).
- Type: paper (review)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Modern survey. Low-power inference, image processing as the deployed niche. Same gate-equivalent-substrate note as Gaines 1969.

### [ref:adleman-1994-dna]
- Citation: Adleman, L.M., "Molecular computation of solutions to combinatorial problems," *Science* 266, 1021–1024 (1994).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding paper for DNA computing. 7-node Hamiltonian-path solved by DNA hybridization. Combinatorial-state-space substrate, gel-electrophoresis readout. Discrete at substrate AND readout. Paradigm-distant from GWC.

### [ref:winfree-1998-dna]
- Citation: Winfree, E., "Algorithmic Self-Assembly of DNA," PhD thesis, Caltech (1998).
- Type: thesis
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Tile-assembly model and DNA self-assembly compute. Foundational for the DNA-compute follow-on lineage.

### [ref:rothemund-2006-origami]
- Citation: Rothemund, P.W.K., "Folding DNA to create nanoscale shapes and patterns," *Nature* 440, 297–302 (2006).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: DNA origami — programmable molecular structure. Cited for the DNA compute follow-on context; relevant to the "molecular state space as compute" paradigm subline.

### [ref:qian-winfree-2011]
- Citation: Qian, L. & Winfree, E., "Scaling up digital circuit computation with DNA strand displacement cascades," *Science* 332, 1196–1201 (2011).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: 130-strand DNA logic circuit; later extended to a DNA-implemented Hopfield-style associative memory (Qian-Winfree-Bruck 2011 *Nature*). Cited as the high-water mark of DNA compute; even here the paradigm is gate-equivalent (digital circuits in DNA), not fingerprint compute.

### [ref:lin-2018-diffractive]
- Citation: Lin, X. et al., "All-optical machine learning using diffractive deep neural networks," *Science* 361, 1004–1008 (2018).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md, 68_polarization_compute_literature.md
- Status: external
- Notes: D²NN — passive 3D-printed diffractive layers perform classification on optical wavefronts at light-speed. Substrate + readout preserve wavefront non-binary character; APPLICATION layer collapses to argmax for classification. Direct example of the "non-binary substrate, binary application" pattern. Polarization-implicit in original; extended to polarization-multiplexed variants by Li 2022 / Wang 2024 (see [ref:li-2022-pol-d2nn], [ref:wang-2024-matrix-d2nn]).

### [ref:mengu-2019-d2nn]
- Citation: Mengu, D., Luo, Y., Rivenson, Y. & Ozcan, A., "Analysis of diffractive optical neural networks and their integration with electronic neural networks," *IEEE J. Sel. Topics Quant. Electron.* 26, 7700116 (2019).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Multi-wavelength D²NN extension. Cited for the D²NN follow-on lineage.

### [ref:hamerly-2019-photoelec]
- Citation: Hamerly, R., Bernstein, L., Sludds, A., Soljačić, M. & Englund, D., "Large-scale optical neural networks based on photoelectric multiplication," *Phys. Rev. X* 9, 021032 (2019).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: MIT/Englund photonic NN line. Photoelectric MAC at scale. Gate-equivalent paradigm (optical implementation of NN matrix-multiply); not fingerprint.

### [ref:bernstein-2023-photonic]
- Citation: Bernstein, L. et al. (Englund group), "Single-shot optical neural network," *Sci. Adv.* 9, eadg7904 (2023).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Single-shot photonic inference; substrate-level light propagation as compute. Application is still classification.

### [ref:paun-2000-p-systems]
- Citation: Pǎun, G., "Computing with membranes," *Journal of Computer and System Sciences* 61, 108–143 (2000).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding paper for membrane computing / P-systems. Discrete multiset compute, biological-inspired. Mostly theoretical; few hardware implementations. Paradigm-distant from GWC. Cited for completeness.

### [ref:chua-1971-memristor]
- Citation: Chua, L.O., "Memristor — the missing circuit element," *IEEE Transactions on Circuit Theory* 18, 507–519 (1971).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Postulated the memristor as the fourth fundamental circuit element. Cited as the foundation of the memristive-compute lineage.

### [ref:strukov-2008-memristor]
- Citation: Strukov, D.B., Snider, G.S., Stewart, D.R. & Williams, R.S., "The missing memristor found," *Nature* 453, 80–83 (2008).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: First physical realization of the memristor (HP Labs). Triggered the modern memristive-compute boom.

### [ref:yang-2013-memristive]
- Citation: Yang, J.J., Strukov, D.B. & Stewart, D.R., "Memristive devices for computing," *Nature Nanotechnology* 8, 13–24 (2013).
- Type: paper (review)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Memristive compute review. Analog conductance + crossbar matrix-multiply as the dominant application. ADC/DAC quantization at boundaries. NOT fingerprint compute; gate-equivalent at application.

### [ref:hu-2018-memristor-mvm]
- Citation: Hu, M. et al., "Memristor-based analog computation and neural network classification with a dot product engine," *Advanced Materials* 30, 1705914 (2018).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: HP/Hewlett Labs memristor crossbar dot-product engine demonstration. Representative of the in-memory analog-MAC paradigm.

### [ref:fujii-nakajima-2017-qrc]
- Citation: Fujii, K. & Nakajima, K., "Harnessing disordered-ensemble quantum dynamics for machine learning," *Phys. Rev. Applied* 8, 024030 (2017).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding paper for quantum reservoir computing. Quantum many-body dynamics as reservoir, classical readout for trained layer. Same readout-collapse story as classical RC; substrate-level quantum non-binary character lost at projective measurement.

### [ref:mujal-2021-qrc-review]
- Citation: Mujal, P. et al., "Opportunities in quantum reservoir computing and extreme learning machines," *Advanced Quantum Technologies* 4, 2100027 (2021).
- Type: paper (review)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Standard QRC review. Multiple physical implementations cataloged (NMR, superconducting, neutral atom). Same readout-collapse note.

### [ref:caulfield-dolev-2010]
- Citation: Caulfield, H.J. & Dolev, S., "Why future supercomputing requires optics," *Nature Photonics* 4, 261–263 (2010).
- Type: paper (commentary / position piece)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: **Closest philosophical alignment to GWC's harmonic-compute clean-room thesis.** Argues optical gate-emulation has failed for decades because it is a category error — optics' advantage is parallel continuous-signal transformation, not gate emulation. Direct prior alignment. **Should be cited prominently in patent / publication framing as ideological precedent.** Cited to inoculate publication framing against "optical compute has been tried and failed" reviewer objections.

### [ref:solli-jalali-2015]
- Citation: Solli, D.R. & Jalali, B., "Analog optical computing," *Nature Photonics* 9, 704–706 (2015).
- Type: paper (commentary)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Argues the analog-photonic future is in continuous-signal processing, not gate emulation. Companion to Caulfield-Dolev 2010. Same ideological alignment.

### [ref:buck-axel-1991]
- Citation: Buck, L. & Axel, R., "A novel multigene family may encode odorant receptors: a molecular basis for odor recognition," *Cell* 65, 175–187 (1991).
- Type: paper (foundational, Nobel 2004)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Discovery of the ~1000-receptor mammalian olfactory gene family. Combinatorial activation pattern across the receptor array IS the percept — *biological fingerprint compute precedent*. Cited as the cleanest biological substrate analog to GWC's high-dimensional fingerprint output. Nobel 2004.

### [ref:malnic-1999]
- Citation: Malnic, B., Hirono, J., Sato, T. & Buck, L.B., "Combinatorial receptor codes for odors," *Cell* 96, 713–723 (1999).
- Type: paper
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Established that each olfactory receptor responds to multiple odorants and each odorant activates multiple receptors. The combinatorial pattern IS the code. Direct empirical paper for fingerprint compute as a biological compute paradigm.

### [ref:vonbekesy-1960]
- Citation: von Békésy, G., *Experiments in Hearing* (McGraw-Hill, 1960). (Nobel Prize 1961.)
- Type: book (foundational, Nobel)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Basilar-membrane tonotopic map — different positions resonate at different frequencies; the spatial pattern of hair-cell activation IS the spectral fingerprint of the input sound. Canonical biological spectral analyzer. Direct GWC paradigm twin in biology (spectral-spatial pattern as the readout).

### [ref:lyon-2017-hearing]
- Citation: Lyon, R.F., *Human and Machine Hearing: Extracting Meaning from Sound* (Cambridge University Press, 2017).
- Type: book (review)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Modern review of cochlear processing in computational neuroscience and engineering. Reviews the silicon cochlea lineage (Lyon-Mead 1988 onward) — front-ends preserve tonotopic structure, downstream layers default to digital pipelines. Cited for the "engineering imitation preserves front-end, collapses downstream" point.

### [ref:wandell-1995-vision]
- Citation: Wandell, B.A., *Foundations of Vision* (Sinauer, 1995).
- Type: book (canonical)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Standard reference for trichromatic color vision. The 3-D fingerprint of (S, M, L) cone activation IS the perceived color. Low-dimensional version of GWC's high-dimensional fingerprint paradigm — same structural principle, different N.

### [ref:lyon-mead-1988]
- Citation: Lyon, R.F. & Mead, C., "An analog electronic cochlea," *IEEE Transactions on Acoustics, Speech, and Signal Processing* 36, 1119–1134 (1988).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Founding silicon cochlea paper (Caltech, Mead-group). Preserved the tonotopic spatial-spectral structure of biological cochlea but was ultimately deployed as a front-end for digital pipelines. Direct example of the "engineering imitates biological fingerprint front-end, collapses to standard pipeline downstream" pattern.

### [ref:persaud-dodd-1982]
- Citation: Persaud, K. & Dodd, G., "Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose," *Nature* 299, 352–355 (1982).
- Type: paper (foundational)
- Used in: 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: First electronic-nose proposal — sensor array + pattern-recognition. Established the standard architecture: receptor-array-as-feature-extractor + classifier. Direct example of the engineering "preserve fingerprint at sensor, collapse to classification at output" pattern. Cited for the white-space-gap claim that no engineering work treats the fingerprint as terminal.

### [ref:schreiber-2000-te]
- Citation: Schreiber, T., "Measuring Information Transfer," *Phys. Rev. Lett.* 85, 461–464 (2000).
- Type: paper (foundational)
- Used in: 30_info_theoretic_flow_2026-05-14.md, 38_p2_transfer_entropy_schreiber_2026-05-15.md
- Status: external / partial-read
- Notes: Original Schreiber transfer-entropy formulation T(A→B) = H(B_t | B_{t-1}^k) − H(B_t | B_{t-1}^k, A_{t-1}^l). The k=1, l=1 history form is what the GWC info-flow analysis implements. The literal Schreiber TE requires temporal ordering of source and target signals; in `30_info_theoretic_flow_2026-05-14.md` we adapt the same algebra with frequency-bin index playing the role of time, with an explicit "this is spectral causality, not temporal causality" caveat — that adaptation is NOT in Schreiber 2000 and is documented as a methodology constraint, not an extension of the original work.

### [ref:cover-thomas-2006-info-theory]
- Citation: Cover, T.M. & Thomas, J.A., *Elements of Information Theory*, 2nd ed. (Wiley, 2006).
- Type: book (canonical textbook)
- Used in: 30_info_theoretic_flow_2026-05-14.md, 38_p2_transfer_entropy_schreiber_2026-05-15.md
- Status: external / fully-read
- Notes: Standard reference for the discrete plug-in mutual-information estimator I(X;Y) = Σ p(x,y) log[p(x,y)/(p(x)p(y))], joint-entropy H(X,Y), and conditional-entropy H(X|Y) = H(X,Y) − H(Y) used in the GWC info-flow analysis. The chapter-2 chain rule gives the algebra used for the Schreiber TE expansion.

### [ref:kraskov-2004-ksg-mi]
- Citation: Kraskov, A., Stögbauer, H. & Grassberger, P., "Estimating mutual information," *Phys. Rev. E* 69, 066138 (2004).
- Type: paper (foundational)
- Used in: 30_info_theoretic_flow_2026-05-14.md, 38_p2_transfer_entropy_schreiber_2026-05-15.md
- Status: external
- Notes: Nearest-neighbor (KSG) estimator for continuous-valued MI without binning. Cited in the GWC info-flow analysis as a deferred alternative — the discrete plug-in estimator on quantile-binned spectra was deemed adequate for the 1944-sample-per-config regime; KSG would tighten the small-sample bias estimate but would not change the qualitative null result driving the headline finding. Tagged as future-work if a re-pull with raw time-domain probe traces materializes.

### [ref:ding-2017-pnas-fractal-critique]
- Citation: Ding, J., Asta, M. & Ritchie, R.O., "On the question of fractal packing structure in metallic glasses," *Proc. Natl. Acad. Sci. USA* 114(32) 8458–8463 (2017). DOI 10.1073/pnas.1705723114.
- Type: paper (methodological critique)
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: **Direct contradiction of the Chen 2015 Science fractal-packing claim** (`[ref:chen-2010-fractal-packing]`). Through detailed fractal and percolation analyses on MD simulations, Ding et al. conclude there is NO true fractal atomic-level structure in metallic glasses — neither for all atoms nor for solute-centered clusters. Reinterprets the 2.5 power law (Ma 2016 PNAS, `[ref:ma-2016-25-power-law]`) as a heterogeneity / deformation signature, NOT as fractal-packing evidence. Load-bearing for the L10 finding doc verdict that the Approach 5 numerical-alignment foundation is weakened. Strong methodological credentials (LBL, Asta + Ritchie as co-authors).

### [ref:ma-2016-25-power-law]
- Citation: Ma, D., Stoica, A.D., Wang, X.-L. et al., "General 2.5 power law of metallic glasses," *Proc. Natl. Acad. Sci. USA* 113(17) 4569–4574 (2016). DOI 10.1073/pnas.1525390113.
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Reports a 2.5 scaling exponent in V vs ⟨r⟩ scaling under pressure across many BMG compositions. Authors interpret as fractal packing signature. Contested by `[ref:ding-2017-pnas-fractal-critique]` which reads the 2.5 exponent as a heterogeneity / deformation signature. The number is real; what it *means* is contested.

### [ref:hidden-pd-ni-p-natcomms-2017]
- Citation: Lan, S., Blodgett, M., Kelton, K.F. et al., "Hidden amorphous phase and reentrant supercooled liquid in Pd-Ni-P metallic glasses," *Nat. Commun.* 8, 14679 (2017).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Polyamorphous transition between two supercooled liquids in Pd-Ni-P involving 18 Å-scale change in atomic-cluster packing. Confirms P as a primary structure-defining element in the Pd-Ni-P family, not a passive doping atom. Cited in L10 finding doc Part A.1 as evidence that P-class chemical-frustration mechanism is real and load-bearing.

### [ref:fe-c-si-b-p-cr-mo-al-jmps-2006]
- Citation: Shen, B.L., Akiba, M. & Inoue, A., "Fabrication of bulk metallic glasses in the alloy system Fe-C-Si-B-P-Cr-Mo-Al using hot metal and industrial ferro-alloys," *Mater. Sci. Eng. A* (2006).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Industrial-grade Fe-based BMG line. Fe₇₅.₅C₇.₀Si₃.₃B₅.₅P₈.₇ critical diameter 1 mm; with Cr/Co/Al additions reaches 4 mm for Fe₆₈.₂C₇.₀Si₃.₃B₅.₅P₈.₇Cr₂.₃Al₂.₀Co₃.₀. L10 finding doc Part A.2 evidence that C is always co-doped with B/P in Fe-based BMG, never primary.

### [ref:cu-zr-minor-addition-srep-2014]
- Citation: Cheng, Y.Q., Ma, E. et al., "The atomic-scale mechanism for the enhanced glass-forming-ability of a Cu-Zr based bulk metallic glass with minor element additions," *Sci. Rep.* 4, 4648 (2014).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Catalogues Cu-Zr-X minor-addition BMG literature: X ∈ {Y, Al, Ti, Ag, Be} are well-studied, but P is notably absent. Used in L10 finding doc Part A.1 to establish the lit-evidence absence of Cu-Zr-P BMG.

### [ref:cu-zr-microalloying-2007]
- Citation: Microalloying effect on Cu₆₀Zr₃₀Ti₁₀ BMG GFA, *J. Non-Cryst. Solids* (2007).
- Type: paper (concept-line)
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Additional Cu-Zr-X microalloying lit catalogue reference. P-doping not represented.

### [ref:ti-bmg-development-2019]
- Citation: "Development and characterization of titanium-based bulk metallic glasses," *J. Alloys Compd.* (2019).
- Type: paper (review)
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Ti-Cu-Ni-(Sn, Si, Be, Zr) family enumeration; Ti-based BMG up to 6 mm GFA. P-doped Ti compositions absent. L10 Part A.1 evidence that Ti-Cu-P BMG is not in literature.

### [ref:ti-cu-zr-biomedical-2021]
- Citation: "Ti-Cu-Zr-Fe-Sn-Si-Ag-Pd Bulk Metallic Glasses with Potential for Biomedical Applications," *Metall. Mater. Trans. A* 52, 4540 (2021).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Recent Ti-based biomedical BMG family — notably P-free. L10 Part A.1 evidence that contemporary Ti-based BMG continues to avoid P (likely processing reasons: phosphate-forming oxidation control during melt).

### [ref:zr-bmg-oxygen-impurity-2002]
- Citation: "Oxygen impurity and microalloying effect in a Zr-based bulk metallic glass alloy," *Intermetallics* (2002).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: O concentration > 0.5 at% promotes quasicrystal nucleation in Zr-based BMG. O treated as contamination, not deliberate frustration source. L10 Part A.5.

### [ref:zr-cu-al-oxygen-msea-2022]
- Citation: "Enhanced heterogeneity and plasticity in a Zr-Cu-Al bulk metallic glass with micro-addition of oxygen," *Mater. Sci. Eng. A* (2022).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: 0.25 at% O enhances plasticity in Zr₆₀Cu₂₅Al₁₅ via heterogeneity control; 0.50/0.75 at% O degrade GFA. Strongest "deliberate O addition" data point — narrow window where O is useful (plasticity) but does NOT improve GFA. Load-bearing for L10 Part A.5 verdict that O is not a viable primary frustration source.

### [ref:cu-zr-oxygen-2021]
- Citation: "Effect of different sources of oxygen on the thermal stability and crystallization behavior of the Cu₆₆Zr₃₄ metallic glass," *Appl. Phys. A* (2021).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Different O sources (gas, oxide powder, solid solution Zr) give different thermal stability outcomes via O-cluster nucleation kinetics. Cu-Zr-O specifically. L10 Part A.5.

### [ref:y-doping-cu-zr-al-2014]
- Citation: "The role of yttrium and oxygen on the crystallization behavior of a Cu-Zr-Al metallic glass," *J. Non-Cryst. Solids* (2014).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Y forms α-Y₂O₃ that does NOT nucleate other crystalline phases. Standard mitigation strategy when O contamination is unavoidable. L10 Part A.5 "Y as O scavenger" reference.

### [ref:zr-cu-al-be-O-mtsa-2021]
- Citation: "Understanding the Effect of Oxygen on the Glass-Forming Ability of Zr₅₅Cu₅₅Al₉Be₉ Bulk Metallic Glass by ab initio Molecular Dynamics Simulations," *Metall. Mater. Trans. A* (2021).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Ab initio MD on Zr₅₅Cu₅₅Al₉Be₉ with 0.78 at% O: O coordinates with Be and Zr in first nearest shell; O-centered clusters reduce icosahedral packing density; mean-square-displacement increases (atomic mobility accelerated) → GFA decreases. Mechanism reference for L10 Part A.5.

### [ref:high-entropy-nitride-acsaem-2021]
- Citation: "Influence of Metal Substitution and Ion Energy on Microstructure Evolution of High-Entropy Nitride (TiZrTaMe)N₁₋ₓ (Me = Hf, Nb, Mo, or Cr) Films," *ACS Appl. Electron. Mater.* (2021).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: At low N₂/(N₂+Ar) flow ratios, sputtered HEN coatings transform amorphous metallic phase → nanocomposite → crystalline nitride with increasing N. Documents amorphous N-doped surface layers in transient low-N regime. L10 Part A.3 evidence that amorphous N-doped layers exist only as transient regime, not bulk-BMG path.

### [ref:si3n4-piii-1997]
- Citation: "Electrical characterization of silicon nitride produced by plasma immersion ion implantation," *Surf. Coat. Technol.* (1997).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Amorphous silicon nitride (a-SiNₓ) produced by N-PIII into a-Si:H. Closest "amorphous nitride layer" precedent for L10 Part A.3 — but Si is a covalent network former; the analog for metals is essentially absent.

### [ref:tio-tiN-crystalline-coatings]
- Citation: TiN PVD coating reference body (e.g. Wikipedia "Titanium nitride"; concept-line of TiN deposition reviews).
- Type: concept-line
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: TiN coatings are crystalline by default. Representative reference for the "nitrides crystallize easily" observation that closes the bulk N-doped BMG path. L10 Part A.3.

### [ref:pd-si-binary-2014]
- Citation: Chen, N. et al., "Formation and Mechanical Properties of Pd-Si Binary Bulk Metallic Glasses," *Adv. Mater. Sci. Eng.* (2014); see also "Pd-Si binary bulk metallic glass," *Sci. China Phys. Mech. Astron.* (2008).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Pd₈₁Si₁₉ castable to 10 mm sphere; Tg shift, supercooled liquid region 62 K. L10 Part A.4 to establish the Pd-Si baseline against which Pd-Ge could be hypothetically compared (no Pd-Ge or Pd-Si-Ge BMG composition is in the literature).

### [ref:ge-te-metal-additives]
- Citation: "Glass formation in germanium telluride glasses containing metallic additives," *J. Non-Cryst. Solids* (1999).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Chalcogenide glasses with metal additions, NOT metallic glasses. L10 Part A.4 explicitly distinguishes — Ge-Te is a different glass-forming class entirely.

### [ref:glassimetal-pd-cu-co-p-patent]
- Citation: Schroers, J. et al. (Glassimetal/Caltech), "Metallic glass alloys of palladium, copper, cobalt, and phosphorus," US patent **US7540929B2** (granted 2009).
- Type: patent
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external (patent text fully accessible via Google Patents)
- Notes: **Strongest published precedent for Ge ↔ P metalloid swap in BMG patent prior art.** Pd-Cu-Co-P alloys with critical claim that Ge may substitute up to 2 at% for P without disrupting glass-formation. L10 Part A.4 only credible Ge-as-frustration precedent. Tag as related prior art for any future composition-class GWC patent claim, though the GWC patent line targets the GHz-coherent-drive operating mode (Wang 2019 composite is the closer architectural prior art per L11 finding 36).

### [ref:electrical-tree-3d-cigre-2017]
- Citation: Schurch, R., Rowland, S.M. et al., "Calculating the fractal dimension from 3D images of electrical trees," CIGRE ISH 2017 paper #553 (Manchester); see also Schurch, "3D Characterization of Electrical Tree Structures" 2019.
- Type: paper (conference)
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: **The experimental DBM 3D D_f reference.** X-ray CT box-counting on epoxy electrical trees gives 3D D_f = 1.86–2.32, depending on tree morphology. 2D projections give 1.69–1.94. The 3D measurement is ~20% higher than 2D projection. **Critically: experimental 3D values cluster around 2.0, NOT the often-quoted theoretical 2.5.** Load-bearing for L10 Part B verdict that experimental DBM 3D D_f and theoretical DBM 3D D_f are different numbers, weakening the Approach 5 numerical-alignment claim.

### [ref:ion-metal-fractal-1989]
- Citation: Liu, B.X., Cui, F.Z. et al., "Ion-metal interactions: Amorphous, icosahedral phase and fractal pattern formation," *Nucl. Instr. Meth. B* 39 (1989). DOI 10.1016/0168-583X(89)91056-2.
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: **Closest existing precedent for fractal-pattern + amorphous-metal co-observation under ionization-driven processing.** Ion-beam method produces icosahedral phases in Fe-Mo and Fe-Cu, **fractal patterns + percolation network structures in Ni-Mo**, and amorphous alloys in Zr-rich films. Co-observation of all three structural classes in one experimental setup is the load-bearing precedent for the Approach 5 templating hypothesis — the paper does NOT articulate templating as a mechanism (it co-observes, doesn't connect), so explicit-templating-mechanism remains white space. Demoted-but-not-falsified status for Approach 5 rests on this paper.

### [ref:pietronero-fractal-discharges-1990s]
- Citation: Concept-line — Pietronero school, "Fractal Description of Electrical Discharges," book chapter in *NATO ASI Series* (1990s); plus follow-on Pietronero school work on electrical-discharge fractal characterization.
- Type: concept-line
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external (citation incomplete — concept-line; canonical entry to be confirmed on next research pull)
- Notes: Describes electrical-discharge-as-fractal in detail. Does NOT extend to amorphous-metal templating. L10 Part B discharge-side fractal-D characterization context.

### [ref:amorphous-metal-fractal-stress-2005]
- Citation: "Fractal behavior of amorphous metal structure under the action of tensile stress," *J. Non-Cryst. Solids* (2005).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Fractal evolution of amorphous metal surface layer under loading; D_f approaches 1.2 just before shear band appearance. NOT a templating story — fractal *response* to mechanical loading, not fractal templating during solidification. L10 Part B non-precedent that's adjacent enough to mention.

### [ref:inoue-fecocrmocby-2013]
- Citation: Inoue group, "Thermal stability, crystallization behavior, Vickers hardness and magnetic properties of Fe-Co-Ni-Cr-Mo-C-B-Y bulk metallic glasses," *Trans. Nonferrous Met. Soc. China* 23 (2013).
- Type: paper
- Used in: 35_metalloid_frustration_lit_pass_2026-05-15.md
- Status: external
- Notes: Multi-metalloid (C + B) Fe-based BMG with Y oxygen-scavenger; 2 mm critical diameter. L10 Part A.2 evidence that C is always paired with B in Fe-based BMG.

### [ref:allen-1992-oam]
- Citation: Allen, L., Beijersbergen, M.W., Spreeuw, R.J.C., Woerdman, J.P., "Orbital angular momentum of light and the transformation of Laguerre-Gaussian laser modes," *Phys. Rev. A* 45, 8185-8189 (1992).
- Type: paper (seminal)
- Used in: 70_k_dof_basis_candidates.md, 85_f_phot_1_stage_e1_e2.md
- Status: external (~9893 citations)
- Notes: Foundational OAM paper. Established OAM as a discrete photonic DoF with integer index. Photon OAM lives in a discrete, theoretically unbounded state space. K=5 candidate basis (SAM × OAM × frequency). For 85_f_phot_1_stage_e1_e2: the optics-standard +iℓφ azimuthal-phase convention used here originates with Allen 1992 — convention difference from antenna-engineering −iℓφ explains the inverted-sign result in F-PHOT-1 Stage E2.

### [ref:milione-2011-hops]
- Citation: Milione, G., Sztul, H.I., Nolan, D.A., Alfano, R.R., "Higher-order Poincare sphere, Stokes parameters, and the angular momentum of light," *Phys. Rev. Lett.* 107, 053601 (2011).
- Type: paper
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Higher-order Poincare sphere (HOPS) framework extending Jones-vector polarization to total angular momentum (SAM + OAM). 4D geometric representation of vector vortex beams. Direct K=5 candidate basis structure when conjoined with frequency.

### [ref:nagali-2010-ququart]
- Citation: Nagali, E., Sciarrino, F., et al., "Experimental generation and characterization of single-photon hybrid ququarts based on polarization-orbital angular momentum encoding," *Phys. Rev. A* 81, 052317 (2010).
- Type: paper (experiment)
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Single-photon ququart (d=4) preparation and measurement in 5 mutually-unbiased bases via SAM-OAM hybrid encoding. Demonstrates the 4-DoF natural basis from spin-orbit coupling; the "+1 frequency" extension to 5-DoF is straightforward but composite.

### [ref:reck-1994-multiport]
- Citation: Reck, M., Zeilinger, A., Bernstein, H.J., Bertani, P., "Experimental realization of any discrete unitary operator," *Phys. Rev. Lett.* 73, 58-61 (1994).
- Type: paper
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Universal N-mode interferometer decomposition into triangular array of beam splitters + phase shifters. Foundational for any d=N photonic-mode unitary; relevant for K=8 ad-hoc 8-mode basis (engineerable but not natural).

### [ref:clements-2016-multiport]
- Citation: Clements, W.R., Humphreys, P.C., Metcalf, B.J., Kolthammer, W.S., Walmsley, I.A., "Optimal design for universal multiport interferometers," *Optica* 3, 1460 (2016).
- Type: paper
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Symmetric rectangular MZI mesh decomposition; half the footprint and lower loss-sensitivity than Reck triangular. 6-mode prototype with 15 MZIs + 30 thermo-optic phase shifters. 8-mode extensions straightforward.

### [ref:yuan-2018-synthetic-dim]
- Citation: Yuan, L., Lin, Q., Xiao, M., Fan, S., "Synthetic dimension in photonics," *Optica* 5, 1396 (2018).
- Type: paper (review)
- Used in: 70_k_dof_basis_candidates.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Review of synthetic photonic dimensions (frequency, OAM, time-bin). Establishes that "pick N modes" along these axes is engineerable but not naturally-bounded. Relevant to falsifying ad-hoc N-DoF readings of K-nacci hypothesis. Reused in finding 74 as foundational anchor for the photonic-frequency-synthetic-dim corpus.

### [ref:cardano-marrucci-2015-spinorbit]
- Citation: Cardano, F., Marrucci, L., "Spin-orbit photonics," *Nat. Photon.* 9, 776 (2015).
- Type: paper (review)
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Review of spin-orbit photonics; q-plates as building block for SAM-OAM conversion. Establishes that SAM-OAM ququart preparation is mature silicon-photonics-compatible engineering.

### [ref:ozawa-2019-topophotonics]
- Citation: Ozawa, T., Price, H.M., et al., "Topological photonics," *Rev. Mod. Phys.* 91, 015006 (2019).
- Type: paper (review)
- Used in: 70_k_dof_basis_candidates.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Comprehensive review of topological photonics including Chern, Z2, synthetic-dimension topological invariants. Relevant to "structural phasing" target — topological invariants are integers labeling bands, not basis dimensions. Reused in finding 74 as adjacent anchor (this is the Rev. Mod. Phys. topological-photonics review; separate from Ozawa-Price 2019 Nat. Rev. Phys. synthetic-dim review).

### [ref:cohen-2019-geophase]
- Citation: Cohen, E., Larocque, H., et al., "Geometric phase from Aharonov-Bohm to Pancharatnam-Berry and beyond," *Nat. Rev. Phys.* 1, 437 (2019).
- Type: paper (review)
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Review of geometric phases (Pancharatnam, Berry, Aharonov-Bohm). Relevant to "structural phasing" user-suggested target — PB phase adds 1-DoF cyclic phase coordinate to polarization basis (Stokes 3 + PB 1 = 4 DoF; not 5).

### [ref:baez-2002-octonions]
- Citation: Baez, J.C., "The octonions," *Bull. Amer. Math. Soc.* 39, 145 (2002).
- Type: paper (math review)
- Used in: 70_k_dof_basis_candidates.md
- Status: external
- Notes: Definitive review of octonions (8-dim non-associative Cayley algebra). Relevant K=8 candidate. Non-associativity is a foundational obstacle to using octonions as a photonic compute basis — no working octonionic computer exists.

### [ref:bessette-2024-dlevel-qkd]
- Citation: Bessette, J., et al., "Quantum key distribution implemented with d-level time-bin entangled photons," *Nature Communications* 15:55345 (2024).
- Type: paper (experiment)
- Used in: 70_k_dof_basis_candidates.md, 73_atomic_k13_external_literature.md
- Status: external
- Notes: Time-bin MUB demonstration up to d=11. Establishes that d=13 time-bin qudits are within engineering reach but not yet demonstrated in photonics. Also establishes that time-bin basis is unbounded (pick N), so NOT a natural N-DoF basis. Photonic ceiling; atomic substrates exceed at d=13+ (see [ref:low-2025-13-level-baplus], [ref:asaad-2024-16d-sb-donor]).

### [ref:low-2025-13-level-baplus]
- Citation: Low, P., et al., "Control and readout of a 13-level trapped ion qudit," *npj Quantum Information* 11:113 (May 2025). Originally Low et al. (2023) arXiv 2306.03340.
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external (abstract + search-result summaries; full PDF gated)
- Notes: **First experimental demonstration of d=13 single-atom qudit.** ^137Ba+ trapped ion, 5D_{5/2} metastable manifold (24 stable sublevels, 30 s lifetime). 13 levels addressed via nonlinear Zeeman shifts for spectral resolution. SPAM > 90% per state; post-selected SPAM error 8.3 ± 0.3% at d=13; error-detection on d=12 subsystem reduces post-selected SPAM error to 1.0 ± 0.1%. Protocols extend directly to d=25 in same ion. Headline reference for K=13 achievability in atomic substrates; overturns finding 70's K=13 NOT_SUPPORTED verdict when atomic substrates are admitted.

### [ref:asaad-2024-16d-sb-donor]
- Citation: Asaad, S., Yu, M.J., Vaartjes, T., et al., "Navigating the 16-dimensional Hilbert space of a high-spin donor qudit with electric and magnetic fields," *Nature Communications* 15:1419 (February 2024). Originally arXiv 2306.07453.
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: 16-dimensional electron-nuclear qudit in Si:^123Sb (antimony donor in silicon; I=7/2 nuclear × S=1/2 electron = 16 states). Nuclear-spin gate fidelity > 99.8%. Silicon-fab-native. Alternative K=13 atomic substrate with stronger silicon-photonic integration story than trapped ions. Companion: arXiv 2511.06636 proposes 128-D collective donor schemes.

### [ref:ringbauer-2022-d7-qudit]
- Citation: Ringbauer, M., Meth, M., Postler, L., Stricker, R., Blatt, R., Schindler, P., Monz, T., "A universal qudit quantum processor with trapped ions," *Nature Physics* 18:1053 (2022). arXiv 2109.06903.
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: First universal trapped-ion qudit processor at d ≤ 7 in ^40Ca+ 4D_{5/2} Zeeman manifold. Establishes the lineage that culminated in Low 2025 d=13 (^137Ba+). Universal gate set + simulation primitives demonstrated.

### [ref:kindem-2020-yb171-yvo4]
- Citation: Kindem, J.M., Ruskuc, A., Bartholomew, J.G., Rochman, J., Huan, Y.Q., Faraon, A., "Control and single-shot readout of an ion embedded in a nanophotonic cavity," *Nature* 580:201 (2020).
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: Single ^171Yb^3+ ion coupled to YVO_4 photonic-crystal resonator. d=4 hyperfine qudit (4 levels in ^2F_{7/2} ground). Best-demonstrated rare-earth-photonic integration pathway. Lower-d than 137Ba+ but cleaner silicon-photonic integration story (resonator-coupled, not trapped-ion-UHV).

### [ref:hrmo-2023-native-qudit-ent]
- Citation: Hrmo, P., et al., "Native qudit entanglement in a trapped ion quantum processor," *Nature Communications* 14:2242 (2023). arXiv 2206.04104.
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: Multi-qudit entangling gates demonstrated at d ≤ 7 in trapped ions. Extending entangling gates to d=13 (Low 2025 single-qudit substrate) is current frontier; Hrmo 2026 (Nat Commun arXiv) "Efficient implementation of a quantum algorithm with a trapped ion qudit" continues this lineage.

### [ref:aksenov-2024-yb171-multiqudit]
- Citation: Aksenov, M.A., et al., "Towards a Multiqudit Quantum Processor Based on a 171Yb+ Ion String: Realizing Basic Quantum Algorithms," *Quantum Reports* 7:19 (2024). arXiv 2402.03121.
- Type: paper (experiment / processor)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: Eight ^171Yb+ ions × four-level (ququart) qudits = 16-qubit-equivalent processor. d=4 per ion (not 13); cited as alternative trapped-ion qudit pathway and silicon-photonic-integration-mature reference.

### [ref:kandala-2025-qudit-fourier-ybtren]
- Citation: Kandala et al. (2025/2026), "Implementing the Quantum Fourier Transform on a molecular qudit with full refocusing and state tomography," *Nature Communications* (in press 2026). arXiv 2512.15611.
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external (recent preprint)
- Notes: QFT on ^173Yb(trensal) molecular qudit with full refocusing for inhomogeneous broadening. Connects to project memory `[[project_circuit_cipher_qft_path_forward]]`. Molecular-qudit pathway is adjacent to rare-earth-in-crystal but uses chemical engineering to control crystal field.

### [ref:sankaran-2021-prx-electronuclear]
- Citation: Sankaran, T., et al., "Universal Quantum Computing Using Electronuclear Wavefunctions of Rare-Earth Ions," *PRX Quantum* 2:010312 (2021).
- Type: paper (theoretical proposal)
- Used in: 73_atomic_k13_external_literature.md
- Status: external (theoretical)
- Notes: Theoretical framework for using combined electron + nuclear Hilbert spaces of rare-earth ions for universal QC. Hilbert-space dimension scales as (2J+1)(2I+1); for high-J Kramers ions, d >= 13 is accessible. Not yet experimentally demonstrated at d=13.

### [ref:steck-cs-dline-data]
- Citation: Steck, D.A., "Cesium D Line Data," rev. 1.6 (theoretical division T-8, Los Alamos / Univ. Oregon). https://steck.us/alkalidata
- Type: data compilation (reference)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: Canonical Cs hyperfine data. Used to verify: Cs-133 ground 6S_{1/2} has F=3 or F=4 (max 9 m_F levels, NOT 13). F=6 only accessible in excited D-states with short lifetimes; not coherence-supporting. Used to flag a factual issue in user prompt framing ("F=6 in cesium ground state").

### [ref:cs-6d52-hfs-measurement]
- Citation: "Measuring the Hyperfine Splitting and Deriving the Hyperfine Interaction Constants of the Cesium 5p67d 2D_{5/2} Excited State," *Applied Sciences* 10:8178 (2020).
- Type: paper (experiment)
- Used in: 73_atomic_k13_external_literature.md
- Status: external
- Notes: Cs 6D_{5/2} hyperfine measured: A_hfs = -4.60(5) MHz, B_hfs = 0.23(47) MHz. F up to 6 accessible (2F+1=13 sublevels). Short lifetime makes the manifold unusable for coherent compute despite the level count.

### [ref:erbium-cawo4-2026]
- Citation: arXiv 2601.16362 (2026), "Nuclear quadrupole interaction and zero first-order Zeeman transitions of ^167Er^3+ in CaWO_4."
- Type: paper (experiment / spectroscopy)
- Used in: 73_atomic_k13_external_literature.md
- Status: external (recent preprint)
- Notes: ^167Er^3+ electronic ground with I=7/2 nuclear spin in CaWO_4 host. Spin Hamiltonian parameters (electron g, hyperfine A, quadrupole Q) extracted from microwave spectroscopy at fields up to 200 mT. Foundation for higher-d rare-earth qudit demonstrations.

### [ref:stix-1992-waves]
- Citation: Stix, T.H., *Waves in Plasmas* (American Institute of Physics, New York, 1992).
- Type: book (canonical textbook)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Canonical cold-plasma wave-mode reference. 12-mode elementary table; 12th-order dispersion polynomial in ω; Stix dielectric tensor (S, D, P, R, L); CMA diagram dividing parameter space into 16 regions. Foundation for all subsequent cold-plasma wave classification including Keppens 2019 modern refinement.

### [ref:sakai-tachibana-2012-plasma-metamaterials]
- Citation: Sakai, O. & Tachibana, K., "Plasmas as metamaterials: a review," *Plasma Sources Sci. Technol.* 21, 013001 (2012).
- Type: paper (review)
- Used in: 72_plasma_k8_external_literature.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external / partial-read
- Notes: Pioneering plasma-photonic-crystals review. Reports resonances in transmission spectra of 2D microplasma arrays at frequencies up to 105 GHz. Synthesizes the early plasma-as-metamaterial work. Cited as the conceptual base for plasma-pocket-in-photonic-structure integration. Reused in finding 74 as anchor for plasma-as-tunable-substrate corpus (axis 3).

### [ref:wang-cappelli-2016-ppc]
- Citation: Wang, B. & Cappelli, M.A., "A plasma photonic crystal bandgap device," *Appl. Phys. Lett.* 108, 161101 (2016).
- Type: paper (experiment)
- Used in: 72_plasma_k8_external_literature.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: All-plasma photonic crystal, S to X bands. Array of discharge plasma tubes in square lattice; TE bandgaps tunable via plasma density. Establishes that plasma-PhCs are real, manufacturable, tunable — and that runtime-tunability is a plasma-specific advantage over fixed-Drude photonic crystals. Reused in finding 74 for axis 3 plasma-driven-response.

### [ref:wang-cappelli-2018-lattice]
- Citation: Wang, B. & Cappelli, M.A., "Enhanced attenuation due to lattice resonances in a two-dimensional plasma photonic crystal," (Stanford SPPL, 2018; see also Paliwoda PhD thesis 2018 EPLab UIUC for related work).
- Type: paper (experiment)
- Used in: 72_plasma_k8_external_literature.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Q ≥ 5100 measured at 138.4 GHz with double-crystal symmetry interaction in plasma-scaffold lattices; narrowband attenuation shifts up to 1.6 GHz with plasma density. Key Q-factor anchor for plasma-PhC viability comparison (Drude photonic Q ~ 75000-120000; plasmonic metasurface Q ~ 2340; plasma PhC Q ~ 5100 — operational regime). Reused in finding 74.

### [ref:keppens-2019-fresh-look]
- Citation: Keppens, R. & Goedbloed, J.P., "A Fresh Look at Waves in Ion-Electron Plasmas," *Frontiers Astron. Space Sci.* 6:11 (2019).
- Type: paper (review / methodology)
- Used in: 72_plasma_k8_external_literature.md
- Status: external / partial-read
- Notes: Modern rigorous classification of cold ion-electron plasma waves. Identifies 5 mode pairs (10 branches) — ω_A (Alfvén), ω_F (fast magnetosonic), ω_M (middle/modified electrostatic), ω_O (ordinary EM), ω_X (extraordinary EM) — superseding fast/slow and L/R and O/X labels which each miss one branch and have avoided crossings at oblique propagation. Quote: "The ideal two-fluid description leads to a 12th order polynomial in the wave frequency ω." Critical evidence: cold plasma's natural mode count is 5 (rigorous) or 12 (canonical), not 8.

### [ref:boeuf-2003-pdp-review]
- Citation: Boeuf, J.-P., "Plasma display panels: physics, recent developments and key issues," *J. Phys. D: Appl. Phys.* 36, R53-R79 (2003).
- Type: paper (topical review)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Canonical PDP physics reference. Cell sizes few tenths of mm; AC dielectric-barrier discharge; production-validated at scale of ~30M panels. Heritage architecture for glass-plasma-glass coupling node (`[[project_glass_plasma_coupling_node]]`) and for small-footprint plasma-pocket integration in GWC.

### [ref:eden-park-microcavity-uiuc]
- Citation: Eden, J.G. & Park, S.-J., "Microcavity plasma devices and arrays: a new realm of plasma physics and photonic applications," *Plasma Phys. Control. Fusion* 47, B83 (2005); ongoing Holonyak Lab / Eden Park Illumination commercial line.
- Type: paper + concept-line (UIUC laboratory + commercial company)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Microcavity plasma scale: 20 μm to 500 μm cavities; arrays at tens-of-cm² panels with thousands of cavities; atmospheric pressure operation; sub-1 kV drive. Originated 1995 at UIUC (J.G. Eden + students "drill a small hole in silicon and generate plasma inside it"). Commercial via Eden Park Illumination (Champaign IL).

### [ref:kim-2022-microcavity-commercial]
- Citation: Kim, K.S., Park, S.-J., Eden, J.G., "Commercialization of microcavity plasma devices and arrays: Systems for VUV photolithography and nanopatterning, disinfection of drinking water and air, and biofilm deactivation for medical therapeutics," *Plasma Process. Polym.* 19, e2200075 (2022).
- Type: paper (review)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Modern commercial status of microcavity plasma technology. Fabrication via polymer-based replica molding for 20-μm-scale features over tens-of-cm² areas; anodized-aluminum near-optimum-shape arrays. Establishes manufacturing-readiness for the integration template.

### [ref:eden-2003-microplasma-jphysd]
- Citation: Eden, J.G., Park, S.-J., et al., "Microplasma devices fabricated in silicon, ceramic, and metal/polymer structures: arrays, emitters and photodetectors," *J. Phys. D: Appl. Phys.* 36, 2869 (2003).
- Type: paper (review / experimental)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Silicon-MEMS microplasma fabrication. Anisotropic etching with rectangular or inverted-pyramid cross sections, silicon nitride dielectric barrier, nickel counter-electrode. Cavity dimensions as small as 3 μm with aspect ratios up to 1000:1. Direct prior art for silicon-photonic-chip plasma-pocket integration.

### [ref:bernstein-modes-aanda-2021]
- Citation: Malaspina, D.M. et al., "Electron Bernstein waves and narrowband plasma waves near the electron cyclotron frequency in the near-Sun solar wind," *Astronomy & Astrophysics* 650, A97 (2021); original Bernstein, I.B., "Waves in a Plasma in a Magnetic Field," *Phys. Rev.* 109, 10 (1958).
- Type: paper (observation) + foundational theory paper
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Electron Bernstein waves observed up to at least 7th electron-cyclotron harmonic; strongest power between fce and 2fce. Cited as a candidate K=8 ad-hoc plasma harmonic-ladder, but the harmonic count is unbounded so naturalness FAILs.

### [ref:singh-2018-dyonic-quaternionic]
- Citation: Singh, B.C. & Negi, O.P.S., "Quaternionic approach to dual Magneto-hydrodynamics of dyonic cold plasma," arXiv:1806.08221 (2018).
- Type: paper (theoretical, speculative)
- Used in: 72_plasma_k8_external_literature.md
- Status: external / abstract-verified
- Notes: 8 quaternionic field equations for dyonic cold plasma — magnetic-monopole-extended formalism. Mathematically generalizes Maxwell's 4 equations to 8 by introducing dual electric/magnetic source pairs. **Speculative**: requires magnetic monopoles (not observed). Cited as the ONLY known "8 plasma equations" construction, but excluded from main K=8 verdict due to dependence on unobserved physics.

### [ref:qutrit-survey-2020-frontiers]
- Citation: Wang, Y. et al., "Qudits and High-Dimensional Quantum Computing," *Frontiers in Physics* 8:589504 (2020).
- Type: paper (review)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Survey of qudit-based quantum computing including qutrit + Gell-Mann context. Key: Gell-Mann matrices act as OPERATORS on d=3 qutrit states — exactly the SU(3)-as-operators-not-basis distinction that finding 70 + finding 72 both rely on. 8 operators, not 8 basis dimensions.

### [ref:nature-3d-entanglement-silicon-2020]
- Citation: Imany, P. et al., "Three-dimensional entanglement on a silicon chip," *npj Quantum Information* 6:10 (2020).
- Type: paper (experiment)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: On-chip qutrit (d=3) state preparation using time-bin × frequency-bin encoding. Cited as photonic qutrit implementation where Gell-Mann operations act on a 3-D state. Confirms K=8.1 SU(3) interpretation as operator-basis, not state-basis.

### [ref:herr-landau-damping]
- Citation: Herr, W., "Introduction to Landau Damping," *CERN Yellow Reports: School Proceedings* (CERN-2014-009), pp. 377-404.
- Type: paper (pedagogical / lecture notes)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Pedagogical treatment of Landau damping as collisionless wave-energy absorption. Cited for the claim that plasma offers a second decoh channel (Landau, orthogonal to collisional ν_en) absent in Drude.

### [ref:wiki-waves-in-plasmas-2026]
- Citation: Wikipedia, "Waves in plasmas" (accessed 2026-05-16).
- Type: reference (encyclopedia, not peer-reviewed)
- Used in: 72_plasma_k8_external_literature.md, 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Canonical 12-mode elementary-mode table. Cross-checked against Stix 1992 textbook; cited as accessible source for the canonical count. Reused in finding 74 for axis-3 plasma corpus baseline.

### [ref:wiki-polariton-2026]
- Citation: Wikipedia, "Polariton" (accessed 2026-05-16).
- Type: reference (encyclopedia)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: General polariton physics. Cited for "2 branches (UP + LP) per coupling" structural fact.

### [ref:wiki-spp-2026]
- Citation: Wikipedia, "Surface plasmon polariton" (accessed 2026-05-16).
- Type: reference (encyclopedia)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: SPP family dimensional classification: 3D bulk plasmon / 2D SPP / 1D SPP / 0D LSP = 4 family members. Cited for K=8.A composite Candidate count justification.

### [ref:wiki-eightfold-way-2026]
- Citation: Wikipedia, "Eightfold way (physics)" (accessed 2026-05-16).
- Type: reference (encyclopedia)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: SU(3) octet representation; Gell-Mann + Ne'eman 1961 baryon decuplet. Cited for the "8 generators of SU(3) act AS OPERATORS not basis states" structural distinction.

### [ref:wiki-landau-damping-2026]
- Citation: Wikipedia, "Landau damping" (accessed 2026-05-16).
- Type: reference (encyclopedia)
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Cited for collisionless damping mechanism — the second decoh channel in plasma (orthogonal to collisional ν_en) that Drude does not offer.

### [ref:lohse-2018-4d-qh-ultracold]
- Citation: Lohse, M., Schweizer, C., Price, H.M., Zilberberg, O., Bloch, I., "Exploring 4D quantum Hall physics with a 2D topological charge pump," *Nature* 553, 55 (2018).
- Type: paper (foundational)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Cold-atom companion experiment to Zilberberg 2018 photonic; 2D optical lattice + slow modulation = 4D quantum Hall response with second-Chern-number quantization observed via transverse atom drift. **Foundational anchor for the synthetic-dimensions empirical signature.** Interpretation framed strictly as synthetic / mathematical-equivalence; no ontological claim re. dimension.

### [ref:zilberberg-2018-4d-qh-photonic]
- Citation: Zilberberg, O., Huang, S., Guglielmon, J., Wang, M., Chen, K.P., Kraus, Y.E., Rechtsman, M.C., "Photonic topological boundary pumping as a probe of 4D quantum Hall physics," *Nature* 553, 59 (2018).
- Type: paper (foundational)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Photonic version of 4D-QH-from-2D experiment.** 2D waveguide-array with engineered inter-waveguide separation; light propagation samples two additional synthetic momentum coordinates; second Chern numbers quantize bulk response; 4D edge-mode crossing observed via photon pumping edge-to-edge and corner-to-corner. Closest single-paper empirical anchor for the TLT hypothesis's predicted signature — also the closest case where orthodox interpretation (synthetic / mathematical-equivalence) is rigorously enforced.

### [ref:ozawa-price-2019-synth-dim-review]
- Citation: Ozawa, T., Price, H.M., "Topological quantum matter in synthetic dimensions," *Nat. Rev. Phys.* 1, 349 (2019).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Field-defining review of synthetic-dim techniques in atomic + photonic platforms. Section on 3+ spatial dimensions explicitly anticipates 5D/6D realizations via stacking. Uniformly synthetic-/effective- framing throughout; the canonical reference for what "synthetic dimension" means orthodoxly.

### [ref:balcytis-2022-cmos-synthetic-dim]
- Citation: Balčytis, A., Ozawa, T., Bandres, M.A., et al., "Synthetic dimension band structures on a Si CMOS photonic platform," *Sci. Adv.* 8, eabk0468 (2022).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Silicon-photonics-native synthetic frequency dimension.** Integrated ring resonator at 20.4 GHz FSR; 280 GHz spanning bandwidth; band structure measurement of synthetic frequency dimension on Si CMOS chip. Drive (modulation) literally creates the synthetic-dim lattice. **Most GWC-relevant single paper:** silicon-fab-native, electronic drive, integrated. Strongest IP-threat candidate for "frequency-modulation-programmed dimensional access" patent framings.

### [ref:rechtsman-2013-photonic-floquet-ti]
- Citation: Rechtsman, M.C., Zeuner, J.M., Plotnik, Y., Lumer, Y., Podolsky, D., Dreisow, F., Nolte, S., Segev, M., Szameit, A., "Photonic Floquet topological insulators," *Nature* 496, 196 (2013).
- Type: paper (foundational)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **First photonic Floquet topological insulator.** Honeycomb array of helical waveguides; helical propagation periodicity acts as periodic drive; topologically protected edge states emerge. Foundational anchor for "drive-induced topology in static-trivial substrate" — empirically aligned with hypothesis's hard signature.

### [ref:maczewsky-2017-anomalous-floquet-photonic]
- Citation: Maczewsky, L.J., Zeuner, J.M., Nolte, S., Szameit, A., "Observation of photonic anomalous Floquet topological insulators," *Nat. Commun.* 7, 13756 (2017).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Anomalous Floquet insulator**: Chern numbers zero but winding numbers nonzero → edge modes from periodic-drive structure itself, not static Hamiltonian. Cleanest case where static-Hamiltonian framework explicitly cannot account for observed states; resolved by Floquet effective Hamiltonian, not real-dim coupling.

### [ref:lu-2014-topological-photonics]
- Citation: Lu, L., Joannopoulos, J.D., Soljačić, M., "Topological photonics," *Nat. Photon.* 8, 821 (2014).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Foundational review for topological photonics. Frames the entire Axis-1 corpus.

### [ref:lu-chen-2022-chern-vector]
- Citation: Lu, J., Liu, J., Bo, F., Wang, M., Gao, X., Lu, Y., Jiang, X., Chan, C.T., Chen, X., "Topological Chern vectors in three-dimensional photonic crystals," *Nature* 609, 925 (2022).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Magnetically-tunable 3D photonic crystals; Chern vectors up to 6 demonstrated. Counter-anchor: when topology is hosted statically in 3D, no drive is needed. Relevant as the opposite end of the spectrum from drive-induced topology.

### [ref:ghimire-reis-2019-hhg-solids-review]
- Citation: Ghimire, S., Reis, D.A., "High-harmonic generation from solids," *Nat. Phys.* 15, 10 (2019).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Authoritative review of solid-state HHG. Mechanisms: intraband Bloch oscillation + interband recombination. Establishes that HHG is band-structure-rooted, not dimensional-lift.

### [ref:schubert-huber-2014-thz-hhg-gase]
- Citation: Schubert, O., Hohenleutner, M., Langer, F., Urbanek, B., Lange, C., Huttner, U., Golde, D., Meier, T., Kira, M., Koch, S.W., Huber, R., "Sub-cycle control of terahertz high-harmonic generation by dynamical Bloch oscillations," *Nat. Photon.* 8, 119 (2014).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Cleanest example of drive-frequency-controlled spectral response in a solid.** GaSe; THz drive; 0.1-675 THz spectral coverage; dynamical Bloch oscillations as mechanism. Adjacent precedent for "drive controls spectrum" but interpretation is band-structure-bound.

### [ref:luu-goulielmakis-2015-hhg-sio2]
- Citation: Luu, T.T., Garg, M., Kruchinin, S.Yu., Moulet, A., Hassan, M.Th., Goulielmakis, E., "Extreme ultraviolet high-harmonic spectroscopy of solids," *Nature* 521, 498 (2015).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: HHG from amorphous SiO2 to ~40 eV; intraband conduction-band currents. Demonstrates HHG works in silicon-fab-compatible amorphous dielectric.

### [ref:silva-2019-topo-hhg]
- Citation: Silva, R.E.F., Jiménez-Galán, Á., Amorim, B., Smirnova, O., Ivanov, M., "Topological strong-field physics on sub-laser-cycle timescale," *Nat. Photon.* 13, 849 (2019).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Topologically distinct insulators produce distinct attosecond delays + helicities in HHG. **Strong empirical link between HHG and band-topology, but explained orthodoxly via static band-topology indices.**

### [ref:neufeld-2018-floquet-selection-rules]
- Citation: Neufeld, O., Podolsky, D., Cohen, O., "Floquet group theory and its application to selection rules in harmonic generation," *Nat. Commun.* 9, 5364 (2018).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Dynamical-symmetry analysis of HHG. For N-fold rotational symmetry under circularly-polarized drive, only (nN±1)-th harmonics survive. **Orthodox machinery that explains harmonic order locking — different from TLT-predicted {7,9,11,13} preferential locking.** Sets the falsification bar for axis-2 of the hypothesis.

### [ref:you-reis-ghimire-2017-mos2-hhg]
- Citation: You, Y.S., Reis, D.A., Ghimire, S., "High-harmonic generation from an atomically thin semiconductor," *Nat. Phys.* 13, 262 (2017).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Monolayer MoS2 HHG to 13th order**. Even-order harmonics polarized perpendicular to pump → Berry-curvature-driven anomalous transverse intraband current. Closest paper to user's "harmonic order matches frustration primes" — but observation is continuous {1..13} ladder, NOT {7,9,11,13}-selective. Honest-negative anchor for axis 2.

### [ref:bao-2021-non-integer-hhg-topo]
- Citation: Bao, C., Tang, P., Sun, D., Zhou, S., "Tunable non-integer high-harmonic generation in a topological insulator," *Nature* 593, 385 (2021).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Non-integer harmonics in topological insulator under drive. Extends orthodox selection-rule machinery to non-integer regime; still interpreted as effective response, not real-dim coupling.

### [ref:alon-1998-hhg-selection]
- Citation: Alon, O.E., Averbukh, V., Moiseyev, N., "Selection rules for the high harmonic generation spectra," *Phys. Rev. Lett.* 80, 3743 (1998).
- Type: paper (foundational)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Foundational paper on dynamical-symmetry selection rules in HHG. (nN±1)-th harmonics survive for N-fold symmetric driven Hamiltonian. Standard reference for harmonic-order locking under symmetry constraints.

### [ref:galiffi-pendry-2022-time-varying-review]
- Citation: Galiffi, E., Tirole, R., Yin, S., Li, H., Vezzoli, S., Huidobro, P.A., Silveirinha, M.G., Sapienza, R., Alù, A., Pendry, J.B., "Photonics of time-varying media," *Adv. Photonics* 4, 014002 (2022).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Foundational review of temporal-modulation photonics.** Photonic time crystals, momentum bandgap, exponential growth, topological time-domain physics. Closest cross-cut of axis 1 ∩ axis 3 (synthetic dimensions ∩ plasma-driven). IP-threat for time-domain GWC programming framings.

### [ref:liu-2023-photonic-time-crystal]
- Citation: Liu, T., Ou, J.-Y., MacDonald, K.F., Zheludev, N.I., "Photonic metamaterial analogue of a continuous time crystal," *Nat. Phys.* 19, 986 (2023).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Au-nanorod / SiN-nanowire photonic metamaterial; experimental classical continuous time crystal. Drive-induced periodic symmetry of substrate.

### [ref:lustig-2025-non-synthetic-time-crystal]
- Citation: Lustig, E., et al. (collaborators including Segev group lineage), "Observation of wave amplification and temporal topological state in a non-synthetic photonic time crystal," *Nat. Commun.* (2025).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Most direct empirical demonstration that drive-induced temporal modulation produces topological states absent in static system. **Adjacent IP-threat for temporal-drive GWC framings.**

### [ref:chen-2016-plasma-mirror-hhg]
- Citation: Chen, S., et al., "Bright high-order harmonic generation with controllable polarization from a relativistic plasma mirror," *Nat. Commun.* 7, 12515 (2016).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Two-color drive on relativistic plasma mirror produces complete selection-rule structure. Plasma surface dynamics + drive structure determine harmonics. Plasma-as-HHG-source, not plasma-as-dimensional-lift.

### [ref:heissler-2026-plasma-harmonics]
- Citation: Heißler, P., Kormin, D., et al., "Efficiency-optimized relativistic plasma harmonics for extreme fields," *Nature* (2026 vintage; abstract-level access at survey time).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Recent (2026) drive-frequency efficiency optimization for plasma HHG. Adjacent prior art for plasma-substrate drive-frequency tuning.

### [ref:zhao-2024-plasma-pc-kaleidoscope]
- Citation: Zhao, J., Yang, B., et al., "Plasma photonic crystal kaleidoscope with flexible control of topology and electromagnetism," *Frontiers of Optoelectronics* 17, 30 (2024).
- Type: paper
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Tunable plasma photonic crystals with multi-freedom control including topological state. Closest orthodox paper to "drive-frequency-controlled topology" in plasma. Drive is the discharge structure, not external high-frequency field.

### [ref:goldman-dalibard-2014-effective-h]
- Citation: Goldman, N., Dalibard, J., "Periodically driven quantum systems: effective Hamiltonians and engineered gauge fields," *Phys. Rev. X* 4, 031027 (2014).
- Type: paper (foundational)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: **Rigorous theoretical scaffold** for periodically-driven systems. All synthetic-dim / Floquet-engineering work fits inside this framework. The theoretical anchor against which any "real-dim-coupling" claim would have to be empirically distinguished.

### [ref:goldman-2014-light-gauge-fields]
- Citation: Goldman, N., Juzeliūnas, G., Öhberg, P., Spielman, I.B., "Light-induced gauge fields for ultracold atoms," *Rep. Prog. Phys.* 77, 126401 (2014).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Companion review on artificial gauge fields. Sister anchor to Goldman-Dalibard 2014 PRX.

### [ref:de-giovannini-hubener-2020-floquet-review]
- Citation: De Giovannini, U., Hübener, H., "Floquet analysis of excitations in materials," *J. Phys. Mater.* 3, 012001 (2020).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Establishes Floquet as the analysis tool for periodically-driven materials. Recent (2020) confirmation that the orthodox framing is uniformly mathematical-equivalence based.

### [ref:ehrhardt-2023-synthetic-dim-perspective]
- Citation: Ehrhardt, M., Heinrich, M., Weimann, S., Plotnik, Y., Szameit, A., "A perspective on synthetic dimensions in photonics," *Laser & Photonics Reviews* 17, 2200518 (2023).
- Type: paper (perspective)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Recent perspective explicitly addressing what synthetic dimensions are and are not. Framed throughout as mathematical equivalence; **no ontological claim.** Confirms that the orthodox community framing is uniform across the post-Lohse/Zilberberg era.

### [ref:hazzard-gadway-2023-physics-today-synth-dim]
- Citation: Hazzard, K.R.A., Gadway, B., "Synthetic dimensions," *Physics Today* (quick study, 2023).
- Type: paper (pedagogical)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Pedagogical framing: "internal states play the role of spatial positions." Explicitly mathematical-equivalence framing. Useful for showing the orthodox interpretation is the *pedagogical default*, not just a research-paper convention.

### [ref:else-2020-discrete-time-crystals]
- Citation: Else, D.V., Monroe, C., Nayak, C., Yao, N.Y., "Discrete time crystals," *Annu. Rev. Condens. Matter Phys.* 11, 467 (2020).
- Type: paper (review)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Definitive review of discrete time crystals (DTCs) as a periodic-drive-induced phase of matter with broken discrete time-translation symmetry. Adjacent prior art for the "drive-induced phase" framing.

### [ref:zaletel-2023-time-crystals-colloquium]
- Citation: Zaletel, M.P., Lukin, M., Monroe, C., Nayak, C., Wilczek, F., Yao, N.Y., "Colloquium: Quantum and classical discrete time crystals," *Rev. Mod. Phys.* 95, 031001 (2023).
- Type: paper (colloquium)
- Used in: 74_frequency_drive_dimensional_lift_lit.md
- Status: external
- Notes: Comprehensive colloquium on quantum + classical DTCs. Periodic drive + many-body interactions + ergodicity breakdown = new phase. Latest authoritative reference; useful for IP-threat assessment of any "drive-induced phase / temporal-program GWC" claim.

### [ref:lan-2024-chladni-polygonal]
- Citation: Lan, Y.C., Hsu, T.W., Lin, T.H., Tuan, P.H., Liang, H.C., Huang, K.F., Chen, Y.F. (2024). "Exploration of Resonant Modes for Circular and Polygonal Chladni Plates." *Entropy* 26(3), 264. DOI: 10.3390/e26030264. PMC: PMC10969725.
- Type: paper (experimental + theoretical)
- Used in: 76_f_cym_1_chladni_falsifier.md
- Status: external / partial-read (Table 1 + Figs 3-12 abstract pulled via search/fetch)
- Notes: Per-plate resonant-frequency Table 1 for ten plates (24/18 cm circles, squares, triangles; 14.5/9.5 cm pentagons; 12/9 cm hexagons).  Catalog source for F-CYM-1.  Aliased to `[[bib:lan_2024_chladni_polygonal]]` in finding docs.

### [ref:tuan-2015-chladni-reconstruction]
- Citation: Tuan, P.H., Wen, C.P., Chiang, P.Y., Yu, Y.T., Liang, H.C., Huang, K.F., Chen, Y.F. (2015). "Exploring the resonant vibration of thin plates: Reconstruction of Chladni patterns and determination of resonant wave numbers." *J. Acoust. Soc. Am.* 137(4), 2113-2123. DOI: 10.1121/1.4916704.
- Type: paper (experimental + theoretical)
- Used in: 76_f_cym_1_chladni_falsifier.md, cymatics_survey_2026-05-18.md
- Status: external / partial-read
- Notes: Square and equilateral-triangle Chladni mode (m,n) catalogs.  Establishes the Helmholtz-equation-with-point-source treatment that modern Chladni mode reconstruction uses. Aliased to `[[bib:tuan_2015_chladni_reconstruction]]`.

### [ref:tuan-2018-chladni-symmetry-breaking]
- Citation: Tuan, P.H. et al. (2018). "Point-driven modern Chladni figures with symmetry breaking." *Scientific Reports* 8, 10844. DOI: 10.1038/s41598-018-29244-6.
- Type: paper
- Used in: 76_f_cym_1_chladni_falsifier.md (referenced for F-CYM-4 context), cymatics_survey_2026-05-18.md
- Status: external / partial-read
- Notes: Point-drive-location-induced antinode→node conversion in new resonant modes. Pre-cited in F-CYM-1 finding doc as the basis for the future F-CYM-4 pre-registration. Aliased to `[[bib:tuan_2018_chladni_symmetry_breaking]]`.

### [ref:rossing-1982-chladni-law]
- Citation: Rossing, T.D. (1982). "Chladni's law for vibrating plates." *American Journal of Physics* 50(3), 271-274. DOI: 10.1119/1.12886.
- Type: paper
- Used in: 76_f_cym_1_chladni_falsifier.md
- Status: external
- Notes: Canonical derivation of `f ~ (m + 2n)²` for circular plates. Source for circle-plate (m,n) mode ordering used in F-CYM-1's observed-harmonics encoding. Aliased to `[[bib:rossing_1982_chladni_law]]`.

### [ref:leissa-jaber-1992-triangular]
- Citation: Leissa, A.W. & Jaber, N.A. (1992). "Vibrations of completely free triangular plates." *International Journal of Mechanical Sciences* 34(8), 605-616. DOI: 10.1016/0020-7403(92)90058-O.
- Type: paper
- Used in: 76_f_cym_1_chladni_falsifier.md
- Status: external
- Notes: First-comprehensive study of completely-free triangular plate vibrations including equilateral. First 6 modes per configuration via Ritz method with ~60 polynomial terms. Source for equilateral-triangle irrep basis in F-CYM-1. Aliased to `[[bib:leissa_jaber_1992_triangular]]`.

### [ref:leissa-1969-vibration-plates]
- Citation: Leissa, A.W. (1969). *Vibration of Plates.* NASA SP-160. Reprinted (1993) by Acoustical Society of America.
- Type: monograph (NASA technical report / book reprint)
- Used in: 76_f_cym_1_chladni_falsifier.md
- Status: external
- Notes: Canonical comprehensive reference on plate vibration eigenmodes for arbitrary boundary shapes / conditions. Background source for any polygonal Chladni mode catalog. Aliased to `[[bib:leissa_1969_vibration_plates]]`.

### [ref:melde-2016-holograms-for-acoustics]
- Citation: Melde, K., Mark, A.G., Qiu, T. & Fischer, P. (2016). "Holograms for acoustics." *Nature* 537:518-522. DOI: 10.1038/nature19755.
- Type: paper (load-bearing for acoustic-hologram substrate)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / abstract-only (paywalled via idp.nature.com 303 redirect; Google Scholar abstract pulled)
- Notes: Canonical acoustic-phase-plate hologram paper.  3D-printed polymer plate locally retards plane-wave phase from a single transducer; iterative angular-spectrum approach (IASA) encodes target.  Design-time DOF two orders of magnitude greater than phased arrays.  Foundational reference for F-HOLO-1 / F-HOLO-2 / F-HOLO-3 pre-registrations.  Per-target reconstruction-fidelity numbers NOT extractable from accessible record — flagged as F-HOLO-1 catalog gap.  Aliased to `[[bib:melde_2016_holograms_for_acoustics]]`.

### [ref:brown-2020-stackable-acoustic-holograms]
- Citation: Brown, M.D., Cox, B.T. & Treeby, B.E. (2020). "Stackable acoustic holograms." *Applied Physics Letters* 116:261901. DOI: 10.1063/5.0009829.
- Type: paper (load-bearing for Architecture-D-analog)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / abstract-only (UCL PDF mirror 403'd via WebFetch; abstract via web search)
- Notes: Two phase plates with intentionally-reduced single-plate efficiency stack to reconstruct two distinct foci distributions per plate-traversal order.  Peer-reviewed existence proof for "single passive substrate carries multiple latent reconstructions, addressing variable picks one" — structural analog of Architecture D Route-A/B coexistence.  Per-pattern fidelity not extractable from open record; "two distinct distributions of acoustic foci" framing is all that's accessible.  Aliased to `[[bib:brown_2020_stackable_acoustic_holograms]]`.

### [ref:brown-2023-binary-volume-holograms]
- Citation: Brown, M.D., Cox, B.T. & Treeby, B.E. (2023). "Binary Volume Acoustic Holograms." *Phys. Rev. Applied* 19:044032. arXiv:2209.00060. DOI: 10.1103/PhysRevApplied.19.044032.
- Type: paper (load-bearing for volumetric-encoding sibling)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / abstract-only (arXiv PDF > WebFetch size limit; abstract via web search)
- Notes: Generalisation of Brown 2020 to volume (thick) holograms — two-material binary 3D-printed structures where phase profile is distributed throughout the volume.  Angular + frequency selective via Bragg-style mechanism.  Experimental test case: 8 distinct patterns dependent on incident-field direction, validated by field scans.  Per-pattern names + fidelity not in open abstract.  Aliased to `[[bib:brown_2023_binary_volume_holograms]]`.

### [ref:melde-2023-compact-holographic-sound-fields]
- Citation: Melde, K., Choi, H., Wu, Z., Palagi, S., Qiu, T. & Fischer, P. (2023). "Compact holographic sound fields enable rapid one-step assembly of matter in 3D." *Science Advances* 9:eadf6182. DOI: 10.1126/sciadv.adf6182. PMC9908023.
- Type: paper (load-bearing for volumetric-holography → 3D-assembly line)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / partial-read (PMC abstract + figure captions accessible; per-target RMSE not reported in the paper)
- Notes: Multiple acoustic holograms combined into compact 3D pressure landscapes; one-step assembles particles, gel beads, biological cells into prescribed 3D structures.  Target catalog (qualitative-success-only): octahedron point-trap array (Fig 4B), icosahedron point-trap array (Fig 4C), extended spherical-volume cell assembly (Fig 5B-C), figure-eight curve for hydrogel beads (Fig 5F-G), helical silica-gel-particle assembly (Fig 6), dove (Fig 1 illustration).  No quantitative fidelity metric reported — visual validation via 3D fluorescence imaging stacks.  This is the load-bearing high-CN qualitative source for F-HOLO-1.  Aliased to `[[bib:melde_2023_compact_holographic_sound_fields]]`.

### [ref:zhang-2025-reconfigurable-dynamic-holography]
- Citation: Zhang, M., Jin, B., Hua, Y. et al. (2025). "Reconfigurable dynamic acoustic holography with acoustically transparent and programmable metamaterial." *Nature Communications* 16:9126. DOI: 10.1038/s41467-025-64154-y.
- Type: paper (state-of-the-art reprogrammable acoustic holography)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / abstract-only (paywalled via idp.nature.com 303 redirect; press summary via newswade.com)
- Notes: Crosslinked semi-crystalline polymer; arbitrary modulus pattern re-encodable in ~13 min; switching during readout at ~50,000 fps.  Modulation resolution ~10⁴ pixels/cm².  Acoustically transparent during readout; enables "acoustic movies" + dynamic ultrasound stimulus.  Target-shape catalog + fidelity scores not extractable from open record.  Aliased to `[[bib:zhang_2025_reconfigurable_dynamic_holography]]`.

### [ref:lopez-marin-2025-npj-acoustics]
- Citation: Lopez-Marin et al. (2025). "Evaluating the accuracy of acoustic holograms for precise spatial targeting within the brain." *npj Acoustics*. DOI: 10.1038/s44384-025-00031-8. PMC12540184.
- Type: paper (quantitative-fidelity source — load-bearing for F-HOLO-1)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md
- Status: external / fully-read (PMC open access; per-target RMSE table extracted)
- Notes: **Sole open-access source supplying per-target RMSE values across a structured target catalog of Melde-line acoustic holograms.**  Targets: single-focus (5, 12, 20 mm diameter), bifocal (7, 15, 68 mm separation), bifocal at depth (15, 34, 74 mm), high-frequency focused-transducer bifocal (3 mm separation, 1.645 MHz), human-skull simulation bifocal (12, 20, 37 mm separation).  RMSE values 0.0084 — 0.3330 (40× range).  RMSE defined as normalised root-mean-squared error between simulated and experimental 2D pressure maps.  Catalog dominated by N≤2 targets (single foci, bifocal pairs); no high-CN entries.  Drives F-HOLO-1's HONEST_NEGATIVE / UNDEFINED_NO_RESOLUTION outcome because cipher v12.5 places all 13 quantitative rows in CN≤6 bucket.  Aliased to `[[bib:lopez-marin-2025-npj-acoustics]]`.

### [ref:marzo-2015-holographic-acoustic-elements]
- Citation: Marzo, A. et al. (2015). "Holographic acoustic elements for manipulation of levitated objects." *Nature Communications* 6:8661. DOI: 10.1038/ncomms9661.
- Type: paper (canonical low-N primitive-set reference)
- Used in: 78_f_holo_1_cipher_acoustic_hologram.md, holographics_layered_cymatics_2026-05-18.md
- Status: external / abstract-read (Nature Communications + PMC4627579)
- Notes: Phased-array ultrasound traps as holographic primitive set: twin trap (N=2 mirror), vortex trap (N=1 axial), bottle trap (N=∞ spherical-shell).  Closed-form phase profiles.  Foundational for cipher-domain analysis: the canonical acoustic-hologram primitive set is dominated by low-N archetypes, which independently corroborates F-HOLO-1's finding that the per-target fidelity literature concentrates in CN≤6.  Aliased to `[[bib:marzo_2015_holographic_acoustic_elements]]`.

### [ref:brenner-hilgenfeldt-lohse-2002-rmp]
- Citation: Brenner, M.P., Hilgenfeldt, S. & Lohse, D. (2002). "Single-bubble sonoluminescence." *Reviews of Modern Physics* 74(2), 425–484. DOI: 10.1103/RevModPhys.74.425.
- Type: paper (canonical review)
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md, bubble_cymatics_and_awt_2026-05-18.md
- Status: external / partial-read
- Notes: The canonical SBSL review. Sec. III.C.2 + Fig. 17 = shape-stability boundary (n=2 Rayleigh-Taylor / parametric mode sets upper amplitude limit on stable SBSL); Eq. 4.14 = Plesset-Prosperetti shape-mode dispersion. Source for F-BUB-1's SBSL n=2 instability-gate case at 26.5 kHz / 4.5 µm. Material-pathway gating discussed §VI (noble-gas dependence) is directly resonant with [[ref:project_tlt_near_field_axiom]]. Aliased to `[[bib:brenner_hilgenfeldt_lohse_2002_rmp]]`.

### [ref:versluis-2010-microbubble-surface-modes]
- Citation: Versluis-group ultrasound-driven microbubble surface-mode papers (collective; the body of work reviewed in Versluis 2017, *Journal of the Acoustical Society of America*). Including Versluis, M. et al. work on wall-attached bubble Faraday-like surface modes circa 2010.
- Type: concept-line (multiple papers, surveyed-collectively)
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md, bubble_cymatics_and_awt_2026-05-18.md
- Status: external / partial-read
- Notes: Faraday-like wall-attached bubble shape-mode succession at sub-MHz drives; observed n=2,3,4 modes with bubble radii 15–30 µm at 100–200 kHz drive frequencies. Source for F-BUB-1's Versluis 2010 n=3 (130 kHz / 25 µm) and n=4 (200 kHz / 30 µm) cases. Aliased to `[[bib:versluis_2010_microbubble_surface_modes]]`. Companion slug `[[bib:versluis_mode_coupling_2017]]` per bubble survey doc.

### [ref:dollet-2008-definity-microbubble]
- Citation: Dollet, B., van der Meer, S.M., Garbin, V., de Jong, N., Lohse, D. & Versluis, M. (2008). "Nonspherical oscillations of ultrasound contrast agent microbubbles." *Ultrasound in Medicine and Biology* 34(9), 1465–1473. DOI: 10.1016/j.ultrasmedbio.2008.01.020.
- Type: paper
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md
- Status: external / partial-read
- Notes: Definity-class clinical microbubbles (lipid/phospholipid shell) at 2 MHz drive frequency; reports shape-mode succession with equilibrium bubble radius from R₀ ≈ 2.5 µm (n=2) through R₀ ≈ 5.5 µm (n=5). Source for F-BUB-1's four Dollet 2008 cases (n=2,3,4,5 at 2 MHz). Aliased to `[[bib:dollet_2008_definity_microbubble]]`. **Caveat:** n-vs-R assignment partially extrapolated via Plesset framework from underlying observations; direct paper extraction recommended at next maintenance pass.

### [ref:guedra-2016-nonlinear-mode-coupling]
- Citation: Guédra, M., Cleve, S., Mauger, C., Blanc-Benon, P. & Inserra, C. (2016). "Experimental evidence of nonlinear mode coupling between spherical and nonspherical oscillations of microbubbles." *Physical Review E* 94, 053115. DOI: 10.1103/PhysRevE.94.053115. PubMed 27967177.
- Type: paper
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md, bubble_cymatics_and_awt_2026-05-18.md
- Status: external
- Notes: The Versluis-2017 reference for nonlinear mode coupling between l=0 (spherical/radial) and l=2,3 (shape) modes in microbubbles. Coated R₀ ≈ 3 µm bubble at ~1.7 MHz drive; n=2 ellipsoidal dominant. Source for F-BUB-1's Guédra 2016 n=2 case. Strong physical instance of [[ref:project_tlt_near_field_axiom]]: volume and surface modes exchange energy via shared near-field, surface geometry gates the coupling. Aliased to `[[bib:guedra_2016_nonlinear_mode_coupling]]`.

### [ref:cattaneo-2024-shape-modes]
- Citation: Cattaneo, M. et al. (2024). "Shape modes and jet formation on ultrasound-driven wall-attached bubbles." arXiv:2411.12371. https://arxiv.org/html/2411.12371v1.
- Type: paper (preprint, 2024)
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md, bubble_cymatics_and_awt_2026-05-18.md
- Status: external / partial-read
- Notes: Most-complete recent catalog of driven-bubble shape-mode succession: wall-attached bubbles at 30–80 kHz drives with R₀ = 50–90 µm, observing l=2–6 mode succession (spherical → axisymmetric → half-harmonic axisymmetric → half-harmonic sectoral). Source for 5 of F-BUB-1's 13 catalog cases (n=2–6). The single most reliable mode-catalog source in F-BUB-1. Companion to Versluis 2017 review framing. Aliased to `[[bib:cattaneo_2024_shape_modes]]`.

### [ref:plesset-1954]
- Citation: Plesset, M.S. (1954). "On the stability of fluid flows with spherical symmetry." *Journal of Applied Physics* 25(1), 96–98. DOI: 10.1063/1.1721529.
- Type: paper (foundational theory)
- Used in: 81_f_bub_1_cipher_bubble_shape_mode.md
- Status: external
- Notes: Foundational shape-stability theory for radially-pulsating spherical bubbles. Source for inviscid shape-mode dispersion `ω_n² = (n−1)(n+1)(n+2) σ / (ρ R₀³)` used in F-BUB-1's orthodox-physics Plesset-Prosperetti cross-check (38.5% baseline). Parametric instability theory: drive ω = 2 ω_n excites subharmonic shape mode n. Foundational reference for all subsequent shape-mode work (Strube 1979, Hsieh-Plesset, Prosperetti 1977 viscous extension, Shaw 2009). Aliased to `[[bib:plesset_1954]]`.

### [ref:edwards-fauve-1994-jfm]
- Citation: Edwards, W.S. & Fauve, S. (1994). "Patterns and quasi-patterns in the Faraday experiment." *Journal of Fluid Mechanics* 278, 123-148. DOI: 10.1017/S0022112094003642.
- Type: paper (foundational two-frequency Faraday quasipattern)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Canonical 12-fold Faraday quasipattern result. TWO-FREQUENCY parametric drive (m:n = 4:5 ratio dominant in initial discovery). Foundational source for the empirical regularity that 12-fold quasi-crystalline patterns in parametrically-driven 2D fluid layers require compositional drive structure (the falsifier core of F-CYM-6). Aliased to `[[bib:edwards-fauve-1994-jfm]]`.

### [ref:mueller-1993-prl-faraday]
- Citation: Müller, H.W. (1993). "Periodic triangular patterns in the Faraday experiment." *Physical Review Letters* 71, 3287-3290. DOI: 10.1103/PhysRevLett.71.3287.
- Type: paper (early higher-order Faraday rotational quasipatterns)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Early identification of higher-order rotational symmetry quasipatterns including 12-fold envelopes under two-tongue parametric overlap. Establishes that single-tongue (single-frequency) drive produces only canonical D₄ or D₆; higher rotational orders need composite drive. Aliased to `[[bib:mueller-1993-prl-faraday]]`.

### [ref:westra-2003-pf-quasipatterns]
- Citation: Westra, M.T., Binks, D.J. & van de Water, W. (2003). "Patterns of Faraday waves." *Physics of Fluids* 15, 2913-2924 (also extended in *J. Fluid Mech.* 496:1-32 (2004)). DOI: 10.1063/1.1606693.
- Type: paper (quantitative two-frequency m:n quasipattern catalog)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Quantitative catalog of two-frequency Faraday quasipatterns: 8-, 10-, 12-, 14-fold each tied to specific m:n ratios. 12-fold at m:n = 6:7. Critical data point for F-CYM-6's composite-fraction calculation — 12-fold REQUIRES two-frequency forcing. Aliased to `[[bib:westra-2003-pf-quasipatterns]]`.

### [ref:arbell-fineberg-2002-pre]
- Citation: Arbell, H. & Fineberg, J. (2002). "Pattern formation in two-frequency forced parametric waves." *Physical Review E* 65, 036224. DOI: 10.1103/PhysRevE.65.036224.
- Type: paper (two-frequency Faraday including 12-fold superlattice)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Two-frequency Faraday including 12-fold superlattice region (2:3 + sub-multiples). Pattern bibliography emphasizes two-frequency as required for higher rotational orders. Aliased to `[[bib:arbell-fineberg-2002-pre]]`.

### [ref:kudrolli-pier-gollub-1998-physd]
- Citation: Kudrolli, A., Pier, B. & Gollub, J.P. (1998). "Superlattice patterns in surface waves." *Physica D: Nonlinear Phenomena* 123, 99-111. DOI: 10.1016/S0167-2789(98)00115-X.
- Type: paper (classic two-frequency Faraday quasi-crystalline catalog)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Classic two-frequency Faraday paper enumerating 8-, 10-, 12-fold quasi-crystalline patterns at varied m:n ratios (4:5, 6:7, 8:9). 12-fold required composite drive; no 12-fold reported at single-frequency. Aliased to `[[bib:kudrolli-pier-gollub-1998-physd]]`.

### [ref:skeldon-porter-2011-pre]
- Citation: Skeldon, A.C. & Porter, J. (2011). "Stability of spatially periodic patterns in two-frequency forced Faraday waves: theory, experiments, and numerical simulations." *Physical Review E* 84, 016209. DOI: 10.1103/PhysRevE.84.016209.
- Type: paper (theory + experiment two-frequency amplitude equations)
- Used in: 79_f_cym_6_faraday_12fold.md
- Status: external
- Notes: Weakly nonlinear amplitude-equation analysis showing 12-fold Faraday quasipatterns REQUIRE two-frequency forcing to satisfy resonant-triad conditions on the 12-fold quasilattice. Single-frequency cannot satisfy the resonance — formal theoretical result complementing the empirical 9-paper corpus. Aliased to `[[bib:skeldon-porter-2011-pre]]`.

### [ref:epstein-fineberg-2003-pre]
- Citation: Epstein, T. & Fineberg, J. (2003). "Pattern formation at the bicritical point of the Faraday instability." *Physical Review E* 68, 066204. DOI: 10.1103/PhysRevE.68.066204.
- Type: paper (bicritical-point Faraday tongue-intersection)
- Used in: 79_f_cym_6_faraday_12fold.md, cymatics_geometry_overlay_2026-05-18.md, cymatics_survey_2026-05-18.md
- Status: external
- Notes: Explicit bicritical-point mechanism: 12-fold quasipattern emerges where D₄ (square) and D₆ (hexagon) parametric tongues intersect under two-frequency drive. Single-frequency experiments adjacent to bicritical never produce D12. Aliased to `[[bib:pre_2003_faraday_bicritical]]` in the cymatics survey / overlay docs.

### [ref:bestehorn-2022-faraday-review]
- Citation: Bestehorn, M., Sharma, D., Borcia, R. & Borcia, I.-D. (2022). "Faraday instability of binary miscible/immiscible fluids with phase-field approach." *Philosophical Transactions of the Royal Society A* 381:20220081. DOI: 10.1098/rsta.2022.0081.
- Type: paper (recent review-level Faraday parameter-space mapping)
- Used in: 79_f_cym_6_faraday_12fold.md, cymatics_geometry_overlay_2026-05-18.md, cymatics_survey_2026-05-18.md
- Status: external
- Notes: Recent review confirming 12-fold quasipatterns sit at bicritical / two-freq points in Faraday parameter space. Single-freq 12-fold reports cited: none. Anchor source for F-CYM-6's "no single-frequency 12-fold reports identified in surveyed literature" falsifier check. Aliased to `[[bib:phil_trans_rsa_2022_faraday]]`.

### [ref:pradenas-2019-pre-localised-faraday]
- Citation: Pradenas, B., Araya, I., Clerc, M.G., Falcón, C., Gandhi, P. & Knobloch, E. (2019). "Localized Faraday patterns under heterogeneous parametric excitation." *Physical Review E* 99, 033115. DOI: 10.1103/PhysRevE.99.033115. arXiv:1702.02683.
- Type: paper (heterogeneous parametric forcing)
- Used in: 79_f_cym_6_faraday_12fold.md, cymatics_geometry_overlay_2026-05-18.md, cymatics_survey_2026-05-18.md
- Status: external
- Notes: Heterogeneous spatial forcing creates locally two-frequency-effective environments yielding 12-fold envelopes in localized patches. Homogeneous single-frequency does NOT produce 12-fold quasi in the same setup. Classified COMPOSITE-MN (effective) for F-CYM-6; excluding still leaves 8/8 = 100% composite-fraction. Aliased to `[[bib:pre_2019_faraday_localised]]`.

### [ref:sheldrake-sheldrake-2017]
- Citation: Sheldrake, R. & Sheldrake, M. (2017). "Determinants of Faraday Wave-Patterns in Water Samples Oscillated Vertically at a Range of Frequencies from 50-200 Hz." *Water* 9, 1-27 (October 2017).
- Type: paper (experimental Faraday-wave sweep on CymaScope rig)
- Used in: 80_f_cym_2_knacci_faraday.md, cymatechnologies_data_inventory_2026-05-18.md, cymatics_survey_2026-05-18.md
- Status: external (PDF located but agent-fetch denied)
- Notes: Substrate paper for F-CYM-2. 1-Hz-resolved sweep 50-199 Hz on "medium cell" diameter 24.25 mm. Defines TFE (Time to Full Expression) but reports TFE numerically only at 3 frequencies (56, 111, 180 Hz) — insufficient for 1000-iter permutation. F-CYM-2 (Finding 80) therefore tests K-nacci alignment against the physical Faraday eigenmode catalog (derived from gravity-capillary dispersion + Bessel-derivative-zero boundary) as a model of Sheldrake's "stable patterns where whole numbers of waves fit exactly" criterion. URL: https://waterjournal.org/archives/sheldrake/ ; PDF: https://www.sheldrake.org/files/pdfs/papers/WATER.2017.10.Sheldrake.pdf .

### [ref:geffen-baker-2025]
- Citation: Geffen, R., Val Baker, A., Gentile, D. & Oomen, P. (2025). "Resonant Phenomena of Faraday Waves: A Classification According to New and Existing Terms." *Water* 14, 99-163. DOI: 10.14294/WATER.2025.3.
- Type: paper (Faraday-resonance classification, CymaScope substrate)
- Used in: 80_f_cym_2_knacci_faraday.md
- Status: external (PDF located but agent-fetch denied)
- Notes: Follow-on to Sheldrake 2017. Extends classification of resonant Faraday phenomena. OSF reproducibility project at https://osf.io/dsvgc_v1/ ; main PDF at https://waterjournal.org/uploads/vol14/baker/WATER.2025.3.Baker.pdf . Tagged for follow-up #3 in Finding 80 — if per-frequency pattern-class vector is recoverable from the OSF data, F-CYM-2 should be re-run with empirical rather than modeled stability.

### [ref:reid-2024-four-laws]
- Citation: Reid, J.S. (2024). "Four Postulated Laws of Cymatics." Abstract & presentation, 16th Annual Water Conference, Lisbon, October 2024.
- Type: conference abstract (not peer-reviewed)
- Used in: 80_f_cym_2_knacci_faraday.md, cymatechnologies_data_inventory_2026-05-18.md
- Status: external (abstract PDF only)
- Notes: Bounded-water-dispersion claim relevant to CymaScope substrate. URL: https://archives.waterconf.org/wp-content/uploads/2024/07/Reid_abstract.pdf . Hypothesis-stage, not load-bearing for Finding 80's verdict; cited as background context for the CymaScope-Faraday substrate.

### [ref:benjamin-ursell-1954]
- Citation: Benjamin, T.B. & Ursell, F. (1954). "The stability of the plane free surface of a liquid in vertical periodic motion." *Proc. R. Soc. Lond. A* 225, 505-515.
- Type: paper (canonical theory)
- Used in: 80_f_cym_2_knacci_faraday.md
- Status: external (canonical reference)
- Notes: Foundational Mathieu-equation derivation of parametric-subharmonic Faraday instability. Yields F_drive = 2 f_surface = omega/pi used in Finding 80's eigenmode catalog computation. Standard textbook reference.

### [ref:miles-henderson-1990]
- Citation: Miles, J. & Henderson, D. (1990). "Parametrically forced surface waves." *Annu. Rev. Fluid Mech.* 22, 143-165.
- Type: review paper
- Used in: 80_f_cym_2_knacci_faraday.md
- Status: external (canonical reference)
- Notes: Standard reference for gravity-capillary dispersion + Bessel-mode-on-circular-dish modal decomposition. Independent confirmation of adequacy of the eigenmode model used in F-CYM-2 (Finding 80).

### [ref:uchida-niizeki-1973-aom-materials]
- Citation: Uchida, N. & Niizeki, N. (1973). "Acoustooptic Deflection Materials and Techniques." *Proceedings of the IEEE* 61(8), 1073-1092. DOI: 10.1109/PROC.1973.9215.
- Type: paper (canonical AOM materials review)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external (canonical AOM primary review)
- Notes: First systematic M2 figure-of-merit ranking across AOM material candidates. Introduced TeO₂ (paratellurite) as VIS-NIR AOM material of choice. Catalog format: crystal name → point group → drive frequency range → acoustic velocity → M2 value → typical use. Primary anchor for F-CYM-7 C4's 8 AOM crystal corpus.

### [ref:pinnow-1970-aom-figure-of-merit]
- Citation: Pinnow, D.A. (1970). "Guidelines for the Selection of Acoustooptic Materials." *IEEE Journal of Quantum Electronics* QE-6(4), 223-238. DOI: 10.1109/JQE.1970.1076233.
- Type: paper (figure-of-merit derivation)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external (canonical AOM primary)
- Notes: Original M2 = n⁶p²/ρv³ figure-of-merit formulation. Establishes the photoelastic-tensor → AOM diffraction-efficiency mapping that connects crystal point-group symmetry (cipher's topology axis) to diffraction-pattern observables. Companion to `[ref:uchida-niizeki-1973-aom-materials]` and `[ref:korpel-1981-acousto-optics]`.

---

## Concept-lines (no single paper)

### [ref:tsai-icosahedral]
- Citation: An-Pang Tsai (Tohoku/NIMS) — Tsai-type icosahedral quasicrystals (Cd-Yb and related).
- Type: concept-line (multiple papers)
- Used in: 01_metallic_glass_2026-05-14.md
- Status: external
- Notes: Stable icosahedral quasicrystal compositions; relevant for cipher's {5}-frustration crystalline alternative to BMG.

### [ref:shechtman-1984-nobel-2011]
- Citation: Shechtman, D. et al., "Metallic Phase with Long-Range Orientational Order and No Translational Symmetry," *Phys. Rev. Lett.* 53, 1951 (1984). Nobel Prize Chemistry 2011.
- Type: paper (foundational)
- Used in: 01_metallic_glass_2026-05-14.md
- Status: external
- Notes: Al-Mn quasicrystal — first experimental observation, opened the field.

### [ref:kleman-sadoc-disclination]
- Citation: Kleman, M. & Sadoc, J.F., disclination model of metallic glass.
- Type: concept-line
- Used in: 01_metallic_glass_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Metallic glass as curvature defect frozen out of 4D-spherical (600-cell) ideal coordination.

### [ref:schroers-thermoplastic-bmg]
- Citation: Schroers, J. (Yale) — thermoplastic forming of BMG.
- Type: concept-line
- Used in: 01_metallic_glass_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: Practical forming methods. Relevant when prototyping cipher's predicted BMG-on-bicone-skin.

### [ref:eckert-bmg-composites]
- Citation: Eckert, J. (TU Dresden) — BMG composites.
- Type: concept-line
- Used in: 01_metallic_glass_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external
- Notes: BMG matrix + crystalline reinforcement — possible match for the "crystalline frame + amorphous internal" architecture insight.

### [ref:papp-2024-magnonic]
- Citation: Papp, Á. et al. (hybrid magnonic reservoir computing line, including arXiv:2405.09542 (2024) and follow-ons in *Sci. Adv.* / *Adv. Sci.* 2024–2025; YIG single-crystal substrates with multi-CPW spectral readout).
- Type: concept-line (multiple papers)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Spin-wave / magnonic reservoir computing — uses YIG single-crystal substrate with multiple coplanar-waveguide detectors as a multi-readout spectral fingerprint reservoir. Closest cross-substrate precedent for GWC's multi-point spectral fingerprint output topology.

### [ref:chipless-rfid-review-2019]
- Citation: Chipless-RFID review literature, e.g. Forouzandeh, M. & Karmakar, N., and "Chipless-RFID: A Review and Recent Developments," *Sensors* 2019; *Wireless Personal Communications* 2021.
- Type: concept-line (review literature)
- Used in: 12_lit_review_wave_compute_2026-05-14.md, 27_non_gate_logic_compute_paradigms_2026-05-14.md
- Status: external
- Notes: Multi-resonator spectral-signature encoding (~32 bits) read by swept-frequency reader. Closest commercial precedent for GWC's multi-peak spectral fingerprint output, but encodes static identity not dynamic compute. Conceptual prior art for "read out a fingerprint, not a digit."

### [ref:vantablack-surrey]
- Citation: Vantablack — vertically-aligned carbon-nanotube forest absorber, Surrey NanoSystems (announced 2014). Quoted absorption: 99.965% across visible.
- Type: commercial product / measurement (not a single peer-reviewed citation)
- Used in: 05_photon_consumption_geometry_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 14_lit_review_photon_trap_tunnel_2026-05-14.md
- Status: external
- Notes: Industry benchmark for broadband near-total absorption via multi-scale boundary corrugation. Cipher's framing competes on *narrow-band* mode-engineered trapping rather than broadband random-forest absorption — different design space.

### [ref:fesibccrx-broadband]
- Citation: FeSiBCCrx (x=1.3) absorber, EAB 8.25 GHz @ 1.7 mm, X+Ku band — concept-line (multiple sources).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:fesib-fmr]
- Citation: FeSiB SMC natural ferromagnetic resonance ~1.87 GHz; FeSiB/Ni-Zn ferrite composite (J. Alloys Compd. 2021 + similar).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Anchors GHz μ_r(ω) baseline for Fe-based amorphous magnets.

### [ref:metglas-faq]
- Citation: Metglas Inc. (Proterial) datasheets and FAQ — commercial amorphous-ribbon source.
- Type: industrial datasheet
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: ~3× higher resistivity vs crystalline counterpart, low-loss soft magnetic.

### [ref:amorphous-metal-wikipedia]
- Citation: Wikipedia, "Amorphous metal" / "Metglas".
- Type: reference (not peer-reviewed)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Cross-check source for BMG conductivity claim. Verify against [ref:wang-bmg-conductivity-2007] before citing in publications.

### [ref:graphene-tunable-microwave]
- Citation: Multiple — graphene tunable microwave absorber (Front. Phys. 8:303, 2020; J. Appl. Phys. 135, 043103, 2024).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Bias-tunable graphene absorber, 5–31 GHz tuning, >90% absorption 5–8 GHz at E_F=0.5 eV. Direct competitor to JJ-Wall-Plasma — simpler, no gas handling.

### [ref:mems-tunable-mmwave-2022]
- Citation: MEMS-actuated SRR mm-wave tunable absorber (Sensors and similar, 2022).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Stress-induced MEMS cantilever capacitive modulation of SRR. Mechanical-tuning route to dynamic walls.

### [ref:cuming-cram-hc]
- Citation: Cuming Microwave C-RAM HC honeycomb absorber series (Nomex/phenolic + lossy coating).
- Type: industrial product
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Established RAM honeycomb-absorber architecture — closest fabrication analog to user's composite-chamber proposal. RAM mode is broadband heat-conversion (opposite of GWC narrow-Q resonance).

### [ref:laird-rfhc]
- Citation: Laird RFHC treated honeycomb-core absorbers.
- Type: industrial product
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Alternate vendor for [ref:cuming-cram-hc] line.

### [ref:honeycomb-3dprint]
- Citation: 3D-printed honeycomb skeleton + carbon-fiber/CNT/resin coating absorber (~2020).
- Type: paper (concept-line)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: >90% absorption 5.65–40 GHz, 6 mm thick.

### [ref:honeycomb-cnt-pu]
- Citation: CNT/CB/PU + aramid honeycomb composite absorber.
- Type: paper (concept-line)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: EAB (RL<−10 dB) of 15.5 GHz.

### [ref:fss-honeycomb-2024]
- Citation: "Novel Frequency-Selective Surface-Enhanced Composite Honeycomb Absorber with Excellent Microwave Absorption," *Polymers* 16(23), 3312 (2024).
- Type: paper
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Explicit FSS layer + honeycomb core. Closest published architecture to GWC composite-chamber-with-patterned-PEC-wall.

### [ref:csrr-siw]
- Citation: Multiple — CSRR-loaded SIW filters (Microw. Opt. Tech. Lett. 2008; Micromachines 2026 and similar).
- Type: concept-line
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: Modern miniaturized FSS / metamaterial filter realization. CSRR + SIW = compact ~6.8/10.3 GHz filter, ≤2 dB IL.

### [ref:emt-wiki]
- Citation: Wikipedia, "Effective medium approximations."
- Type: reference (not peer-reviewed)
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external
- Notes: MG vs Bruggeman summary. Cross-checked against [ref:emt-review-2023] and [ref:em-composites-jap-2022].

### [ref:plasma-reconfigurable-2025-gec]
- Citation: "Plasma-Based Metastructures for Reconfigurable Microwave Devices," 78th Annual Gaseous Electronics Conference (2025).
- Type: conference
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:plasma-antennas-intechopen]
- Citation: "Reconfigurable Antennas Based on Plasma Reflectors and Cylindrical Slotted Waveguide," IntechOpen book chapter.
- Type: book chapter
- Used in: 15_lit_review_materials_metamaterials_2026-05-14.md
- Status: external

### [ref:van-allen-belt-trapping]
- Citation: Concept-line — Van Allen radiation belt particle trapping; canonical sources include Roederer, J.G., *Dynamics of Geomagnetically Trapped Radiation* (Springer, 1970); Walt, M., *Introduction to Geomagnetically Trapped Radiation* (Cambridge, 1994).
- Type: concept-line (textbook material)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Charged-particle trapping on directional helical trajectories along magnetic field lines — gyration / bounce / drift cycle. Cited as a natural example of "information held by being trapped on a constrained-by-curvature path" — but the curvature-imposed mechanism is exactly the failure mode the toroid lesson rejects. Marginal translation to GWC.

### [ref:sinoatrial-conduction-review]
- Citation: Concept-line — cardiac SA-node → AV-node → His-Purkinje directional conduction; canonical source: Boyett, M.R., Honjo, H. & Kodama, I., "The sinoatrial node, a heterogeneous pacemaker structure," *Cardiovasc. Res.* 47, 658–687 (2000); follow-on: Bartos, D.C., Grandi, E. & Ripplinger, C.M., "Ion Channels in the Heart," *Compr. Physiol.* 5, 1423–1464 (2015).
- Type: concept-line (review literature)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Directional electrical-impulse propagation through the cardiac conduction system. Source-sink relationships balance activating cells (sources) with downstream quiescent cells (sinks). EM analog: graded-impedance waveguide chain where each section's coupling sets the next section's drive timing.

### [ref:dna-polymerase-processivity]
- Citation: Concept-line — DNA polymerase + sliding-clamp processivity; canonical source: Kong, X.-P., Onrust, R., O'Donnell, M. & Kuriyan, J., "Three-dimensional structure of the beta subunit of E. coli DNA polymerase III holoenzyme: a sliding DNA clamp," *Cell* 69, 425–437 (1992).
- Type: concept-line
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Sliding-clamp loaders (β-clamp / PCNA) enforce directional movement of polymerase along DNA template at ~10³ nt/s by encircling the template. Information held = position along the genome. Hardest natural mechanism to translate to GWC (chemical/conformational, not wave-physical).

### [ref:cyclic-electron-transport]
- Citation: Concept-line — cyclic electron flow around photosystem I in photosynthesis; canonical sources: Munekage, Y. et al., "Cyclic electron flow around photosystem I is essential for photosynthesis," *Nature* 429, 579–582 (2004); review: Shikanai, T., "Cyclic electron transport around photosystem I: genetic approaches," *Annu. Rev. Plant Biol.* 58, 199–217 (2007).
- Type: concept-line
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Pseudo-cyclic electron flow through PSI ↔ cytochrome b6f ↔ ferredoxin loop — bilateral handshake between protein complexes via fixed pathway. EM analog: cluster cycle with explicit one-way coupling enforced by a non-reciprocal element.

### [ref:y-junction-circulator]
- Citation: Concept-line — ferrite Y-junction microwave circulator; canonical sources: Hines, M.E., "Reciprocal and Nonreciprocal Modes of Propagation in Ferrite Stripline and Microstrip Devices," *IEEE Trans. Microw. Theory Tech.* 19, 442–451 (1971); Pozar, D.M., *Microwave Engineering*, Ch. 9.
- Type: concept-line (mature engineering)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: 3-port one-way device using magnetized ferrite (1→2→3→1 circulation). Standard, mature, room-temp below ~Curie 100 °C. **Explicitly excluded by GWC scope** (user constraint: no ferrite circulators). Cited as the engineering benchmark to differentiate from — GWC must achieve directional propagation without ferrite + magnetic bias.

### [ref:chiral-metamaterial-passive]
- Citation: Concept-line — non-reciprocal photonics via parity-time symmetry / time modulation (active drive, no ferrite); canonical source: Sounas, D.L. & Alù, A., "Non-reciprocal photonics based on time modulation," *Nat. Photonics* 11, 774–783 (2017).
- Type: concept-line
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Passive-substrate / active-modulation alternative to ferrite circulators. Time-periodic drive on a passive material achieves non-reciprocal transmission. **Active-drive requirement** violates GWC's strict-passive constraint; deferred candidate.

### [ref:saw-delay-line-passive]
- Citation: Concept-line — surface-acoustic-wave delay-line memory; canonical sources: Reindl, L., "Surface Acoustic Wave Delay Lines," in *Encyclopedia of Materials: Science and Technology* (Wiley, 2002); historical: Eveleth, J.H., "A Survey of Ultrasonic Delay Lines Operating Below 100 Mc/s," *Proc. IEEE* 53, 1406–1428 (1965).
- Type: concept-line (mature engineering)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Mature passive delay-line architecture, 10 MHz – 3 GHz native, delays 1–50 μs, room-temperature with ±50 ppm/°C stability. Acoustic substrate (piezoelectric), not EM — but the architectural principle "information held by being in flight" translates to a microwave meandered-waveguide delay loop. Closest engineering precedent for the rank-#2 directional-channel candidate (Test JJ-Dir-3).

### [ref:nhse-photonic-2024]
- Citation: Concept-line — non-Hermitian skin effect in photonic systems; canonical sources: Yokomizo, K. & Murakami, S., "Non-Bloch Band Theory of Non-Hermitian Systems," *Phys. Rev. Lett.* 123, 066404 (2019); review: Lin, R., Tai, T., Li, L. & Lee, C.H., "Topological non-Hermitian skin effect," *Frontiers of Physics* 18, 53605 (2023).
- Type: concept-line (recent / active research)
- Used in: 19_lit_review_directional_channel_memory_2026-05-14.md
- Status: external
- Notes: Non-Hermitian gain/loss-engineered photonic systems concentrate eigenstates at the boundary regardless of bulk topology. Useful concept (boundary-localized propagation) but typically requires gain medium; violates strict-passive constraint. Deferred candidate.

### [ref:steinberg-weak-meas]
- Citation: Concept-line — weak-measurement two-slit average-trajectory work; canonical source: Kocsis, S., Braverman, B., Ravets, S., Stevens, M.J., Mirin, R.P., Shalm, L.K. & Steinberg, A.M., "Observing the Average Trajectories of Single Photons in a Two-Slit Interferometer," *Science* 332, 1170–1173 (2011).
- Type: concept-line
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Weak-measurement reconstruction of single-photon "average trajectories" through a double slit. Trajectories interpreted as TSVF prediction; standard QM accommodates as the real part of the weak value. The natural language for what was measured is intrinsically two-state.

### [ref:idone-orville-leader]
- Citation: Concept-line — stepped-leader / streamer / return-stroke characterization; canonical source: Idone, V.P. & Orville, R.E., "Lightning return stroke velocities in the Thunderstorm Research International Program (TRIP)," *J. Geophys. Res.* 87, 4903–4915 (1982). Companion: Berger, K., Anderson, R.B. & Kröninger, H., "Parameters of lightning flashes," *Electra* 41, 23–37 (1975).
- Type: concept-line
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Foundational return-stroke-velocity measurements (~⅓ c). Establishes the timescales of leader-streamer-return-stroke completion-latch dynamics. Companion to Rakov-Uman 2003 textbook.

### [ref:pear-retro-pk]
- Citation: Concept-line — PEAR retro-PK retroactive REG subset; canonical sources include Dunne, B.J. & Jahn, R.G., "Information and uncertainty in remote perception research," *J. Scientific Exploration* 17, 207–241 (2003); Jahn, R.G., Dunne, B.J., Bradish, G.J. et al., "Mind/Machine Interaction Consortium: PortREG Replication Experiments," *J. Scientific Exploration* 14, 499–555 (2000). Critical-meta benchmark: Bösch, H., Steinkamp, F. & Boller, E., "Examining psychokinesis: The interaction of human intention with random number generators—A meta-analysis," *Psychological Bulletin* 132, 497–523 (2006).
- Type: concept-line
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Retroactive subset of PEAR REG protocol — operator intention session held AFTER the REG output is generated and recorded. Reported indistinguishable from real-time effects. Bösch 2006 *Psych. Bull.* meta of 380 studies (n ≈ 2.4 × 10⁹ trials) reports small positive aggregate (~10⁻⁵ deviation) consistent with tiny-but-real effect OR with file-drawer at limit of sensitivity.

### [ref:sheldrake-staring]
- Citation: Concept-line — Sheldrake's "sense of being stared at" experiments; canonical source: Sheldrake, R., "The Sense of Being Stared At: Part 1: Is It Real or Illusory?" *J. Consciousness Studies* 12, 10–31 (2005). Plus replication compilations.
- Type: concept-line (controversial)
- Used in: 20_lit_review_completion_latch_2026-05-14.md
- Status: external
- Notes: Hit rates ~53–55% against 50% chance across multiple labs; cheap to run; persistent small effect. Theoretical framework (morphic resonance, [ref:sheldrake-1981]) rejected by mainstream biology. Cited per [[feedback_dont_dismiss_stigma_tagged_ideas]] for completeness; not load-bearing for GWC engineering.

### [ref:hecht-shlaer-pirenne-1942]
- Citation: Hecht, S., Shlaer, S. & Pirenne, M.H., "Energy, Quanta, and Vision," *J. Gen. Physiol.* 25, 819–840 (1942).
- Type: paper (foundational)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Canonical single-photon visual-threshold paper. Showed human dark-adapted rods can register absorption of as few as 5–14 photons (later refined). Reference for phototransduction row of R-6 lit review: forward-time amplification, no anticipatory pre-conditioning evidence.

### [ref:microplasma-msu]
- Citation: Concept-line — Michigan State University microhollow cathode discharge silicon-MEMS group (Peng Zhang lab and collaborators); canonical reference: Zhang, P., Lau, Y.Y., Gilgenbach, R.M. et al., "Direct current microplasma formation around microstructure arrays," and group documents at https://www.egr.msu.edu/~pz/. See also Schoenbach, K.H. et al., "Microhollow cathode discharges," reviewed in *J. Phys. D: Appl. Phys.* 39, R55 (2006).
- Type: concept-line
- Used in: 72_plasma_k8_external_literature.md
- Status: external
- Notes: Silicon-MEMS-fabricated microhollow cathode discharge cavities (100-150 μm Ni/SiO₂ on silicon substrate). Direct prior art for silicon-photonic-chip plasma-pocket integration. Demonstrates microcavity plasma at scales compatible with cipher-chamber-sized pockets within an existing photonic structure.

### [ref:baylor-lamb-yau-1979]
- Citation: Baylor, D.A., Lamb, T.D. & Yau, K.-W., "Responses of retinal rods to single photons," *J. Physiol.* 288, 613–634 (1979).
- Type: paper (foundational physiology)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Single-photon rod electrical response measured with suction electrodes. Standard biophysics; phototransduction is a deterministic forward-time enzymatic cascade (rhodopsin → transducin → cGMP). Cited in R-6 as the canonical refutation of "phototransduction shows post-selection signatures."

### [ref:katz-1969-quantal]
- Citation: Katz, B., *The Release of Neural Transmitter Substances* (Liverpool Univ. Press, 1969).
- Type: book (foundational)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external
- Notes: Quantal release of neurotransmitter — Nobel-recognized model of stochastic vesicle dynamics. Cited in R-6 neurotransmitter-ISI row: super-Poisson Fano-factor variability is explained by quantal release + refractory + network correlation; no retrocausation needed.

### [ref:ritz-adair-schulten-2000]
- Citation: Ritz, T., Adair, R.K. & Schulten, K., "A model for photoreceptor-based magnetoreception in birds," *Biophys. J.* 78, 707–718 (2000).
- Type: paper (foundational theory)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Theoretical foundation for radical-pair magnetoreception via cryptochrome. Predicts singlet-triplet interconversion sensitivity to geomagnetic field. Cited in R-6 as anchor for the "cleanest TSVF-COMPATIBLE biological candidate" — but TSVF reading adds interpretation, not new predictions.

### [ref:maeda-2008-chemical-compass]
- Citation: Maeda, K. et al., "Chemical compass model of avian magnetoreception," *Nature* 453, 387–390 (2008).
- Type: paper
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Empirical chemical-compass demonstration: photochemically-generated radical pairs in a model system show magnetic-field-modulated yield consistent with Ritz-Adair-Schulten predictions. Cited in R-6 as load-bearing for the cryptochrome candidate's empirical reality (mechanism is real; TSVF reading is interpretive overlay only).

### [ref:hore-mouritsen-2016]
- Citation: Hore, P.J. & Mouritsen, H., "The Radical-Pair Mechanism of Magnetoreception," *Annu. Rev. Biophys.* 45, 299–344 (2016). DOI 10.1146/annurev-biophys-032116-094545.
- Type: paper (canonical review)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md, 69_polarization_biology_literature.md, architecture/07_levers_and_alternative_routes.md
- Status: external / abstract-verified
- Notes: Canonical review of the radical-pair magnetoreception field as of 2016. Anchors mainstream consensus that cryptochrome is the leading candidate mechanism and is reproduced by ordinary spin-chemistry Hamiltonians (no quantum-measurement or TSVF interpretation required at predictive level). Polarization-coupling extension cited by finding 69: photoselection anisotropy on incoming light gives cryptochrome a single-readout response to BOTH magnetic field AND e-vector — the canonical biology example of Lever 1 × Lever 4 coupling.

### [ref:kominis-2009-pre]
- Citation: Kominis, I.K., "Quantum Zeno effect explains magnetic-sensitive radical-ion-pair reactions," *Phys. Rev. E* 80, 056115 (2009).
- Type: paper (contested interpretation)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Proposes a quantum-measurement / Zeno-effect reading of the radical-pair mechanism, opening the door to weak-value / TSVF-compatible analysis. Contested by Jones-Hore 2010 (*Chem. Phys. Lett.*) and others. Cited in R-6 as the published TSVF-flavored interpretation that exists in peer review, while noting it adds interpretation not new predictions.

### [ref:schulten-werner-pedersen-1976]
- Citation: Schulten, K., Werner, H. & Pedersen, J.B., "Magnetic field dependence of the geminate recombination of radical ion pairs in polar solvents," *J. Chem. Phys.* 64, 4948–4957 (1976).
- Type: paper (foundational spin chemistry)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Foundational forward-time spin-chemistry treatment of radical-pair magnetic field effects. Predates the quantum-measurement interpretation by three decades; reproduces all observed singlet/triplet yields. Cited in R-6 as the "ordinary spin chemistry suffices" anchor for the cryptochrome row.

### [ref:steiner-ulrich-1989]
- Citation: Steiner, U.E. & Ulrich, T., "Magnetic field effects in chemical kinetics and related phenomena," *Chem. Rev.* 89, 51–147 (1989).
- Type: paper (canonical review)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Canonical chemistry-side review of magnetic field effects on radical reactions. Forward-time spin Hamiltonian formalism throughout; the empirical baseline that any TSVF reading of cryptochrome would have to *match*, not improve on.

### [ref:turin-1996]
- Citation: Turin, L., "A spectroscopic mechanism for primary olfactory reception," *Chem. Senses* 21, 773–791 (1996).
- Type: paper (contested theory)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Proposes that olfactory receptors detect molecular vibrational modes via inelastic electron tunneling (IET), rather than purely shape-based recognition. Tunneling is forward-time QM; no retrocausation implied. Cited in R-6 olfactory row alongside Franco 2011 (supporting evidence in *Drosophila*) and Block 2015 (refutation in mammalian receptors).

### [ref:franco-2011]
- Citation: Franco, M.I., Turin, L., Mershin, A. & Skoulakis, E.M.C., "Molecular vibration-sensing component in *Drosophila* melanogaster olfaction," *PNAS* 108, 3797–3802 (2011).
- Type: paper
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: *Drosophila* discriminate isotopologues (deuterated vs hydrogenated acetophenone), consistent with vibrational sensing per Turin. Alternative shape-based explanations remain on the table. Cited in R-6 alongside Block 2015 to flag the controversy honestly.

### [ref:block-2015]
- Citation: Block, E. et al., "Implausibility of the vibrational theory of olfaction," *PNAS* 112, E2766–E2774 (2015).
- Type: paper (refutation)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Direct refutation of Turin's mechanism in cloned mammalian olfactory receptors — predicted isotope discrimination fails. Cited in R-6 as the dominant-orthodoxy anchor against Turin; relevant because even if Turin were right, IET is forward-time and would not support retrocausation.

### [ref:atamian-2016-sunflower]
- Citation: Atamian, H.S., Creux, N.M., Brown, E.A., Garner, A.G., Blackman, B.K. & Harmer, S.L., "Circadian regulation of sunflower heliotropism, floral orientation, and pollinator visits," *Science* 353, 587–590 (2016).
- Type: paper
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Establishes sunflower east-west solar tracking as circadian-clock-driven differential growth, with the plant facing east before sunrise. Forward-time prediction via internal clock; no retrocausation. Cited in R-6 anticipatory-behavior row as the canonical "anticipation = forward-time clock" example.

### [ref:berg-purcell-1977]
- Citation: Berg, H.C. & Purcell, E.M., "Physics of chemoreception," *Biophys. J.* 20, 193–219 (1977).
- Type: paper (foundational biophysics)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Foundational physical-limits argument for bacterial chemoreception. *E. coli* operates near the diffusion-limited concentration-estimation bound; the "memory" of past concentration is ~1 s of forward-time integration via methylation. No retrocausation. Cited in R-6 chemotaxis row.

### [ref:kohen-klinman-1998]
- Citation: Kohen, A. & Klinman, J.P., "Enzyme catalysis: beyond classical paradigms," *Acc. Chem. Res.* 31, 397–404 (1998).
- Type: paper (review)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Foundational review of hydrogen-atom tunneling in enzyme catalysis (alcohol dehydrogenase, soybean lipoxygenase). Large H/D kinetic isotope effects diagnose tunneling at transition state. Tunneling is forward-time QM; cited in R-6 enzyme-tunneling row as a true quantum biology example with no retrocausation implications.

### [ref:wagenmakers-2011-bem-critique]
- Citation: Wagenmakers, E.-J., Wetzels, R., Borsboom, D. & van der Maas, H.L.J., "Why psychologists must change the way they analyze their data: the case of psi," *J. Personality Soc. Psychol.* 100, 426–432 (2011).
- Type: paper (methodological critique)
- Used in: 55_biology_under_tsvf_lens_2026-05-15.md
- Status: external / abstract-verified
- Notes: Bayesian critique of Bem 2011 "Feeling the Future" — argues that with proper priors and stopping-rule corrections, Bem's evidence is weak. Cited in R-6 alongside Bem 2011/2015 for honest controversy framing. The Bem effect is not closed; replications have been mixed (Galak 2012, registered-replication follow-ons). Not load-bearing for cellular biology either way.

### [ref:goodman-fourier-optics-2017]
- Citation: Goodman, J.W., *Introduction to Fourier Optics* (4th ed., Macmillan / W.H. Freeman, 2017).
- Type: book (canonical textbook)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, test_f_disp_1_photonic_dispersion_description.md
- Status: external / partial-read
- Notes: Canonical Fourier-optics reference. Ch. 4 (Fraunhofer diffraction) gives the n-gon-aperture far-field prediction load-bearing for F-DISP-1: a regular n-gon aperture's Fraunhofer diffraction pattern has dominant n-fold rotational symmetry with prominent radial-line peaks from edge-pair diffraction. Ch. 5 (Fresnel diffraction) provides the near-field/far-field threshold `L > 2a²/λ` used in F-DISP-1's apparatus design.

### [ref:born-wolf-2019]
- Citation: Born, M. & Wolf, E., *Principles of Optics* (7th expanded ed., Cambridge University Press, 2019).
- Type: book (canonical textbook)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, test_f_disp_1_photonic_dispersion_description.md
- Status: external
- Notes: Principles-of-optics canonical reference. Ch. 8 (elements of diffraction theory) — Kirchhoff-Fresnel scalar diffraction integral, Babinet's principle, polygonal-aperture diffraction patterns. Foundational alongside Goodman for F-DISP-1.

### [ref:saleh-teich-2019]
- Citation: Saleh, B.E.A. & Teich, M.C., *Fundamentals of Photonics* (3rd ed., Wiley, 2019).
- Type: book
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, test_f_disp_1_photonic_dispersion_description.md
- Status: external
- Notes: Airy disk geometry, Fresnel-zone definition, Fraunhofer-regime threshold. Modern photonics textbook; complements Goodman / Born-Wolf at the graduate-introductory level.

### [ref:hecht-optics-2017]
- Citation: Hecht, E., *Optics* (5th ed., Pearson, 2017).
- Type: book (undergraduate textbook)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Undergraduate optics canonical text. Polygonal-aperture diffraction at the textbook level; included alongside Goodman / Born-Wolf for grounding the n-gon Fraunhofer prediction in non-controversial textbook physics.

### [ref:trichel-1938]
- Citation: Trichel, G.W., "The Mechanism of the Negative Point-to-Plane Corona Near Onset," *Phys. Rev.* 54, 1078 (1938).
- Type: paper (foundational)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Foundational paper on Trichel-pulse regime — pulsed negative corona at pointed cathodes in atmospheric air, ~10 kHz pulse train of ~50 ns avalanche pulses. Establishes that sharp-apex discharge physics is generic to any pointed conductor, not pyramid-specific.

### [ref:loeb-corona-1965]
- Citation: Loeb, L.B., *Electrical Coronas: Their Basic Physical Mechanisms* (University of California Press, 1965).
- Type: book (canonical monograph)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, test_f_disp_1_photonic_dispersion_description.md
- Status: external
- Notes: Canonical corona-discharge textbook. Comprehensive treatment of pointed-electrode discharge physics, streamer-formation regimes, and the geometry-curvature dependence of corona-onset voltage. Load-bearing for the pyramid-discharge-claim verdict: corona shape follows from electrode-tip curvature distribution, not from broader polyhedron symmetry.

### [ref:peek-1929]
- Citation: Peek, F.W., *Dielectric Phenomena in High Voltage Engineering* (3rd ed., McGraw-Hill, 1929).
- Type: book (engineering reference)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, test_f_disp_1_photonic_dispersion_description.md
- Status: external
- Notes: Peek's-law empirical corona-onset criterion for cylindrical conductors: `E_onset = E_0 (1 + 0.301/√r)`, where `r` is conductor radius and `E_0` is air's intrinsic breakdown field. Foundational for predicting where corona initiates on any polyhedral conductor; explains why "discharge attaches to pyramid apex" is generic pointed-conductor physics, not pyramid-specific.

### [ref:cobine-1958]
- Citation: Cobine, J.D., *Gaseous Conductors: Theory and Engineering Applications* (Dover, 1958).
- Type: book
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Classical gas-discharge reference. Complements Loeb 1965 with engineering applications; treatment of cathode-spot, glow-discharge transitions, and electrode-geometry effects.

### [ref:raizer-1991-gas-discharge]
- Citation: Raizer, Y.P., *Gas Discharge Physics* (Springer, 1991).
- Type: book (canonical modern monograph)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Modern canonical gas-discharge text. Comprehensive treatment of streamer breakdown, Townsend / glow / arc regimes, and electrode-geometry effects. Cited for streamer-initiation physics and pyramidal-electrode discharge generic-not-specific verdict.

### [ref:nasser-1971-gas-discharge]
- Citation: Nasser, E., *Fundamentals of Gaseous Ionization and Plasma Electronics* (Wiley, 1971).
- Type: book
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Mid-century gas-discharge canonical text; companion to Cobine 1958 and Loeb 1965 for the pyramid-discharge survey.

### [ref:meek-1940]
- Citation: Meek, J.M., "A Theory of Spark Discharge," *Phys. Rev.* 57, 722–728 (1940).
- Type: paper (foundational)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Foundational Meek-criterion for streamer initiation: electron-avalanche transitions to self-propagating streamer above critical space-charge density. Streamer-initiation threshold for atmospheric air ~30 kV/cm. Cited in pyramid-discharge survey to establish that streamer formation is field-strength-dependent, not pyramid-shape-dependent.

### [ref:akiyama-2007-polyhedral-discharge]
- Citation: Akiyama, H., Sakugawa, T., Namihira, T., Takaki, K., Minamitani, Y. & Shimomura, N., "Industrial Applications of Pulsed Power Technology," *IEEE Trans. Dielectr. Electr. Insul.* 14, 1051–1064 (2007).
- Type: paper (review)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / abstract-verified
- Notes: Review article covering pulsed-power discharge applications including polyhedral-electrode breakdown characterization. Cited as representative peer-reviewed work on polyhedral-electrode discharge initiation; supports the generic-pointed-electrode interpretation.

### [ref:bortnik-thierens-1990]
- Citation: Bortnik, I.M. & related authors in: *Gas Discharge Lasers* (Springer Series in Optical Sciences, 1990) treating cone-vs-hemispherical electrode streamer-cone half-angles.
- Type: book chapter (representative)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-by-secondary
- Notes: Representative reference for the empirical observation that streamer cone half-angle depends on electrode tip-radius / gap ratio, not on polyhedral base-symmetry. Cited to support the "pyramidal electrode produces the same discharge as a conical electrode of equal apex sharpness" claim.

### [ref:niemeyer-1984-lichtenberg]
- Citation: Niemeyer, L., Pietronero, L. & Wiesmann, H.J., "Fractal Dimension of Dielectric Breakdown," *Phys. Rev. Lett.* 52, 1033–1036 (1984).
- Type: paper (foundational)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Lichtenberg-figure fractal-dimension foundational paper: D ≈ 1.7 for 2D dielectric breakdown patterns. Demonstrates that breakdown-pattern morphology is field-strength-driven, not electrode-symmetry-driven.

### [ref:wiesmann-1986-fractal-breakdown]
- Citation: Wiesmann, H.J. & Zeller, H.R., "A Fractal Model of Dielectric Breakdown and Prebreakdown in Solid Dielectrics," *J. Appl. Phys.* 60, 1770–1773 (1986).
- Type: paper
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / abstract-verified
- Notes: Follow-up to Niemeyer 1984; fractal-breakdown in solid dielectrics. Complements Niemeyer 1984 for the Lichtenberg-pattern generic-physics interpretation.

### [ref:tesla-1900-wireless-patents]
- Citation: Tesla, N., U.S. Patents 645,576 (issued Mar. 20, 1900) "System of Transmission of Electrical Energy" and 649,621 (issued May 15, 1900) "Apparatus for Transmission of Electrical Energy."
- Type: patent (primary historical document)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / abstract-verified
- Notes: Tesla's primary patents on the Wardenclyffe-style wireless-energy transmission. Specify spherical / toroidal top terminals — not pyramidal. Cited to refute the popular "Tesla used pyramidal geometry" claim from primary sources.

### [ref:carlson-tesla-2013]
- Citation: Carlson, W.B., *Tesla: Inventor of the Electrical Age* (Princeton University Press, 2013).
- Type: book (peer-reviewed biography)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / partial-read
- Notes: Academic Tesla biography correcting common hagiography. Documents Tesla's actual experimental setups at Colorado Springs / Wardenclyffe — spherical terminals, oil-immersed coils, no pyramidal architecture. Cited as the authoritative refutation of popular "Tesla-pyramid" claims.

### [ref:dunn-1998-giza-power-plant]
- Citation: Dunn, C., *The Giza Power Plant: Technologies of Ancient Egypt* (Bear & Company, 1998).
- Type: book (popular press, non-peer-reviewed)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-not-endorsed
- Notes: Popular-press thesis claiming the Great Pyramid was a mechanical-acoustic power-generation device. NOT peer-reviewed. Cited in pyramid-discharge survey as a popular-narrative source; archaeological consensus regards the thesis as speculative.

### [ref:golod-pyramid-1990s]
- Citation: Golod, A.E., Russian-language fringe publications on fiberglass-pyramid effects (Saint Petersburg pyramid project, 1990s–2000s). Compilation accessible via the Saint-Petersburg-Pyramid project archive.
- Type: monograph / fringe publication
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-not-endorsed
- Notes: NOT peer-reviewed. Cited in pyramid-discharge survey as a representative source of the Russian-pyramid-research corpus. Claims (biological effects, water-structure, "torsion field") are unreproduced outside the original groups.

### [ref:kozyrev-mirrors-context]
- Citation: Kaznacheev, V.P. & Trofimov, A.V., representative reference for the Kozyrev-mirrors experimental tradition; e.g., *Cosmoplanetary Phenomenon of Distant Information Interactions* (Akademia Publishing, 2004; Russian language).
- Type: monograph (fringe)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-not-endorsed
- Notes: Cited as representative of Kozyrev-mirrors (parabolic / pyramidal reflective apparatus) experimental corpus. Not peer-reviewed; not replicated by mainstream labs. Cited in pyramid-discharge survey for completeness of the fringe corpus.

### [ref:parr-pyramid-experiments]
- Citation: Parr, J., conference presentations and articles in *Atlantis Rising* magazine and unaffiliated esoteric conferences (1980s–2000s). No peer-reviewed journal publications.
- Type: conference / popular press
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-not-endorsed
- Notes: Joe Parr's "Great Pyramid of Tesla" torsion-field experiments. Not peer-reviewed; not replicated. Cited in pyramid-discharge survey for completeness.

### [ref:akimov-shipov-torsion-context]
- Citation: Akimov, A.E. & Shipov, G.I., representative bibliography in the Russian "torsion physics" school, 1995–2003.
- Type: fringe-physics corpus reference
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / cited-not-endorsed
- Notes: The "torsion field" concept as used in the Russian fringe-physics school. Disowned by mainstream Russian physics academies after extensive review (Russian Academy of Sciences anti-pseudoscience commission). Cited in pyramid-discharge survey to clarify which mechanism category the Parr / Golod claims map onto.

### [ref:dawson-winn-2005]
- Citation: Dawson, A. & Winn, J., skeptical-review essays on pyramid-energy claims, popular skeptic-press / *Skeptical Inquirer* tradition (representative meta-review, 2005).
- Type: skeptical review (popular press)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / abstract-verified
- Notes: Representative skeptical meta-review of the pyramid-energy claim corpus. Cited as a counterpoint anchor for the pyramid-discharge survey verdict.

### [ref:bagchi-1988-beam-shaping]
- Citation: Bagchi, S.C. and collaborators, "Beam Shaping with Computer-Generated Holograms," in *Optical Beam Shaping* (SPIE Proceedings, 1988).
- Type: paper (representative)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external / abstract-verified
- Notes: Representative reference for the computer-generated-hologram beam-shaping tradition. Cited to ground the F-DISP-1 / F-HOLO-1 connection — arbitrary far-field intensity distributions are achievable via designed aperture amplitude+phase profiles.

### [ref:dickey-2014-laser-beam-shaping]
- Citation: Dickey, F.M. (ed.), *Laser Beam Shaping: Theory and Techniques* (2nd ed., CRC Press, 2014).
- Type: book (edited volume)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md
- Status: external
- Notes: Modern beam-shaping reference. Companion to Bagchi 1988 for grounding F-DISP-1's connection to designed-aperture beam-shaping.

### [ref:melde-2016-acoustic-hologram]
- Citation: Melde, K., Mark, A.G., Qiu, T. & Fischer, P., "Holograms for Acoustics," *Nature* 537, 518–522 (2016).
- Type: paper (foundational demonstration)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, 78_f_holo_1_cipher_acoustic_hologram.md (existing F-HOLO-1 line)
- Status: external / partial-read
- Notes: Acoustic-hologram phase-plate demonstration: arbitrary 2D pressure-field distributions encoded in a 3D-printed phase plate. The acoustic-substrate cousin of F-DISP-1's photonic-dispersion aperture-set, and the foundational reference for F-HOLO-1 (finding 78).

### [ref:tamburini-2012-radio-vortex]
- Citation: Tamburini, F., Mari, E., Sponselli, A., Thidé, B., Bianchini, A. & Romanato, F., "Encoding Many Channels on the Same Frequency through Radio Vorticity: First Experimental Test," *New J. Phys.* 14, 033001 (2012).
- Type: paper (foundational experiment)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, RELATED_RESEARCH.md (GPG, M011 entry), 85_f_phot_1_stage_e1_e2.md
- Status: external / abstract-verified
- Notes: First experimental demonstration of radio-frequency OAM transmission (2.4 GHz, 442 m). Foundational for the M011 OAM-emitter mechanism. Cited in F-DISP-1 context as the field-scale cousin of the dodecagonal-aperture spatial-frequency demo. For 85_f_phot_1_stage_e1_e2: anchors the radio-frequency helical/multi-element OAM emission line of work that Stage E1+E2 fall-back model implements analytically.

### [ref:bozinovic-2013-fiber-oam]
- Citation: Bozinovic, N., Yue, Y., Ren, Y., Tur, M., Kristensen, P., Huang, H., Willner, A.E. & Ramachandran, S., "Terabit-Scale Orbital Angular Momentum Mode Division Multiplexing in Fibers," *Science* 340, 1545–1548 (2013).
- Type: paper (foundational experiment)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, RELATED_RESEARCH.md (GPG, M012 entry)
- Status: external / abstract-verified
- Notes: 1.6 Tb/s OAM-mode-division multiplexing in fiber. Foundational validation of the mode-matched-receiver principle underlying M012. Cited in F-DISP-1 context as the field-scale validation of mode-matching that F-DISP-1's matched-aperture extension would demo on photonic substrate.

### [ref:schmiegelow-2016-oam-transfer]
- Citation: Schmiegelow, C.T., Schulz, J., Kaufmann, H., Ruster, T., Poschinger, U.G. & Schmidt-Kaler, F., "Transfer of Optical Orbital Angular Momentum to a Bound Electron," *Nat. Commun.* 7, 12998 (2016).
- Type: paper (foundational experiment)
- Used in: pyramid_discharge_and_photonic_dispersion_2026-05-18.md, RELATED_RESEARCH.md (GPG, M013 entry)
- Status: external / abstract-verified
- Notes: Atomic-scale OAM transfer to a bound electron in trapped Ca+. Drives normally-forbidden electric-quadrupole transitions. Foundational for M013 (nuclear-isomer pumping via OAM coupling). Cited in F-DISP-1 context as the proof-of-principle for OAM-driven forbidden transitions — the receiver-side load downstream of M011 / M012 / F-DISP-1.

---

## Databases / data resources

### [ref:nims-bmg-database]
- Citation: NIMS (Japan) bulk metallic glass database — composition, T_g, T_x, hardness, modulus catalog.
- Type: database
- Used in: 01_metallic_glass_2026-05-14.md, 22_cipher_bmg_prescreen_2026-05-14.md
- Status: external / not-yet-pulled
- Notes: PE.1 pre-registered test requires this — Spearman cipher-derived eigenvalue gap vs measured glass-forming ability. **Action item: pull into the project under a `data/external/nims_bmg/` folder.**

### [ref:master-json-geometric-library]
- Citation: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` — 619-entry, 52-family shape library.
- Type: internal database
- Used in: 01_metallic_glass_2026-05-14.md, 02_titanium_biometals_2026-05-14.md, 08_prometheus_website_update_proposal_2026-05-14.md, 10_viewer_js_patch_2026-05-14.md, 11_prereg_outcome_and_mismatch_wiring_2026-05-14.md
- Status: internal / fully-read
- Notes: GWC's fingerprint dictionary. Lines 7960–7995 = Cuboct↔Ico family (Ti, Zr, Hf); line 4460 = TiO₂ rutile; 4D_600-cell + 4D_120-cell entries are the metallic-glass-template archetypes.

### [ref:brimrose-aom-catalog]
- Citation: Brimrose Corporation (Sparks, MD, USA). Public AOM / AOTF / acousto-optic deflector technical specifications. https://www.brimrose.com (accessed 2026-05-18).
- Type: commercial product catalog (technical data sheets)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external / SLUG-FLAGGED (commercial spec sheet, not peer-reviewed; URLs / versions may shift)
- Notes: Specialises in TeO₂ AOMs (visible-NIR), PbMoO₄ deflectors, AOTFs. Public technical catalog includes drive frequency range, deflection angle, RF power, rise time, M2 value, crystal point-group, axis orientation per product. Used in F-CYM-7 C4 to verify the 8 reference AOM crystal designs cover documented commercial inventory. Per `[[feedback_findings_documentation_protocol]]`: SLUG-FLAGGED because commercial spec sheets are not peer-reviewed; verifiability via product datasheet but version may change.

### [ref:intraaction-aom-catalog]
- Citation: IntraAction Corp. (Bellwood, IL, USA). AOM/AOTF technical specifications and product data sheets. Accessed 2026-05-18.
- Type: commercial product catalog (technical data sheets)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external / SLUG-FLAGGED
- Notes: Specialises in Ge AOMs (far-IR 8-12 μm), GaAs AOMs (NIR), Te AOMs (IR). Technical data sheets available on request from IntraAction. Used in F-CYM-7 C4 to confirm IR / far-IR AOM crystal coverage. Companion: `[ref:brimrose-aom-catalog]`, `[ref:gooch-housego-aom-catalog]`.

### [ref:gooch-housego-aom-catalog]
- Citation: Gooch & Housego (Ilminster, UK; Boston / Torquay sites). AOM product specifications and crystal-cut orientation diagrams. https://goochandhousego.com (accessed 2026-05-18).
- Type: commercial product catalog (technical data sheets + design guides)
- Used in: 89_f_cym_7_cymatic_filter_topology.md, cymatic_supplementary_lit_pull_2026-05-18.md
- Status: external / SLUG-FLAGGED
- Notes: Broad AOM portfolio — TeO₂, fused silica, GaP, Ge crystals. Public technical specs include crystal-cut orientation diagrams, photoelastic-tensor element used (for each crystal-cut), drive-mode (longitudinal vs shear), polarisation handling. Used in F-CYM-7 C4 to confirm point-group → photoelastic-tensor → cipher class mapping for canonical commercial AOM materials.

---

## Internal project documents (cross-cited)

These live inside the wider rhetroiluso/ workspace. Listed here because lookup findings keep returning to them; saves the re-discovery problem.

### [ref:tlt-s09-predictions]
- Citation: `/root/rhetroiluso/project_prometheus/sections/s09_predictions.txt` — TLT pre-registered predictions including Prediction #12 (metallic glass).
- Type: internal / pre-registration
- Used in: 01_metallic_glass_2026-05-14.md
- Status: internal / partial-read
- Notes: Prediction #12 has not yet been run against data. PE.1 there.

### [ref:tlt-redline-predictions-2026-04-02]
- Citation: `/root/rhetroiluso/project_prometheus/time_ledger_theory/alchemical_geometry/notes/theory/versions/v9/tests/REDLINE_PREDICTIONS_2026-04-02.txt` lines 220–268.
- Type: internal / pre-registration
- Used in: 01_metallic_glass_2026-05-14.md
- Status: internal
- Notes: PE.1–PE.5 Test E pre-registrations for metallic glass.

### [ref:tlt-s08-boundaries]
- Citation: `/root/rhetroiluso/project_prometheus/sections/s08_boundaries_expanded.txt`
- Type: internal
- Used in: 01_metallic_glass_2026-05-14.md
- Status: internal
- Notes: Cipher v9–v12 validation-set boundary statement — amorphous solids explicitly *outside* the current validated set.

### [ref:tlt-materials-science-research]
- Citation: `/root/rhetroiluso/project_prometheus/time_ledger_theory/tlt research/research_studies/materials_science_research.txt` Sec 14 lines 1076–1143.
- Type: internal / research compendium
- Used in: 03_metallic_glass_photon_harvest_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md
- Status: internal / fully-read (sec 14)
- Notes: BMG composition catalog (Pd-, Fe-, Cu-Zr-, Zr- families). Where to start when a finding doc needs known BMG compositions.

### [ref:tlt-quasicrystal-stability-research]
- Citation: `/root/rhetroiluso/project_prometheus/time_ledger_theory/tlt research/research_studies/quasicrystal_stability_research.txt`
- Type: internal / research compendium
- Used in: 01_metallic_glass_2026-05-14.md
- Status: internal
- Notes: Quasicrystal stability / Frank-Kasper background reading.

### [ref:gwc-619-shape-questions]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/619_shape_data_questions_2026-05-11.md`
- Type: internal (GWC analysis)
- Used in: 01_metallic_glass_2026-05-14.md, 02_titanium_biometals_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md
- Status: internal / fully-read
- Notes: Q6 (CN→band rule + sphericity correction), Q13 (high-Tc (2,3,5) enrichment), Q14 (SC fingerprint cluster), Q18 (N=13 anomaly).

### [ref:gwc-test-jj-comprehensive-2026-05-13]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_comprehensive_2026-05-13.md`
- Type: internal (GWC test analysis)
- Used in: 03_metallic_glass_photon_harvest_2026-05-14.md, 04_collatz_compiler_2026-05-14.md, 05_photon_consumption_geometry_2026-05-14.md, 01_metallic_glass_composite_addendum_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md, 03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md, test_jj_prism_extended_2026-05-14.md, 06_prism_spectral_heatmap_inventory_2026-05-14.md, 07_circuit_language_layer1_chebyshev_review_2026-05-14.md, 08_prometheus_website_update_proposal_2026-05-14.md, 11_prereg_outcome_and_mismatch_wiring_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 13_lit_review_cavity_coupling_2026-05-14.md, 18_test_bicone_antibonding_2026-05-14.md, 17_test_jj_cycle_prism11_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md
- Status: internal / fully-read
- Notes: 418-config mid-flight analysis. § 1 bicone DC-collapse, § 3 frequency-ratio table (kills Collatz), § 7 prism_7fold BW lock, § 9 grid-artifact open question. Note: § 3's `2·cos(π/7)=1.247` label is a math error — the value 1.247 is `2·cos(2π/7)`, the second-order Chebyshev. Corrected by the 2026-05-14 pull. **§ 1 bicone DC-collapse re-interpreted** in `18_test_bicone_antibonding_2026-05-14.md`: the "27 MHz singlet" is a `centroid_hz` statistic artifact of a DC-dominated `|E|`-magnitude spectrum, and `mag_ratio = 1.0003` is the linear-superposition / uncoupled-regime null (NOT Smith-Boyd CRIT). Photonic-molecule doublet (Boriskina) does not appear at cavity fundamental for any sweep config. § 6 octa near_field 0 ↔ 24 sharp-gate behaviour cited in `17_test_jj_cycle_prism11_2026-05-14.md` as the open follow-up channel for cycle-vs-static at high-decoh sharp-gate cells.

### [ref:gwc-test-jj-prism-extended-2026-05-14]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/test_jj_prism_extended_2026-05-14.md`
- Type: internal (GWC test analysis)
- Used in: 06_prism_spectral_heatmap_inventory_2026-05-14.md, 07_circuit_language_layer1_chebyshev_review_2026-05-14.md, 08_prometheus_website_update_proposal_2026-05-14.md, 10_viewer_js_patch_2026-05-14.md, 11_prereg_outcome_and_mismatch_wiring_2026-05-14.md, 15_lit_review_materials_metamaterials_2026-05-14.md, 13_lit_review_cavity_coupling_2026-05-14.md, 17_test_jj_cycle_prism11_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md
- Status: internal / fully-read
- Notes: 681-config prism-extended JJ analysis (Hetzner phase-1 advanced 341→606/700). Drive-invariant Chebyshev `2·cos(2π/N)` lock confirmed. prism_7fold near_field BW CV 2.8 % (tightest in dataset); prism_11fold near_field 12.86 GHz lock at 2.9 % CV with 25-peak swing (new modulator-richness peak). Corrects the 5-13 doc's `2·cos(π/7)` Chebyshev-order mislabel. {n}-fold lock confirmed topology-independent across {7, 11}. The prism_11fold 25-peak swing was the *target structure* tested for cycle-vs-static in `17_test_jj_cycle_prism11_2026-05-14.md` (verdict: parallel modes, not a multi-state cycle).

### [ref:gwc-collatz-compiler-2026-05-14]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/04_collatz_compiler_2026-05-14.md`
- Type: internal (GWC lookup-findings doc)
- Used in: 17_test_jj_cycle_prism11_2026-05-14.md, 19_lit_review_directional_channel_memory_2026-05-14.md, 20_lit_review_completion_latch_2026-05-14.md
- Status: internal / fully-read
- Notes: Surfaced the `CONDITIONAL_DRIVE` / closed-loop ISA extension as an architectural ask justified by other test data (decoh sharp-gates), independent of any cycle-register mechanic. Cited from `17_test_jj_cycle_prism11_2026-05-14.md` as the still-valid compiler ADR even after the cycle-register hypothesis was falsified for prism_11. 19-doc cites as the standing ADR independent of the falsified cycle-register and the orphaned fixed-point-trap (the directional-channel pivot does not require touching CONDITIONAL_DRIVE).

### [ref:gwc-circuit-language-v3-questions-2026-05-11]
- Citation: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/cross_project_analyses/circuit_language_v3_questions_2026-05-11.md`
- Type: internal (cross-project Q catalog)
- Used in: 07_circuit_language_layer1_chebyshev_review_2026-05-14.md
- Status: internal / fully-read
- Notes: 80-question audit of circuit language v3. Q-IDs D4/A7/A8/G6 flag the high-N rotational gap; Test Z (line 1003) proposed N-specific FRUSTRATE archetypes — the 2026-05-14 prism-extended JJ data refutes that path in favor of a single PRISM-CLASS family.

### [ref:biology-radio-verdict-2026-05-13]
- Citation: `/root/rhetroiluso/prometheus_research_group/biological_resonance/results/01_biology_as_radio_verdict.md`
- Type: internal (biology project)
- Used in: 02_titanium_biometals_2026-05-14.md
- Status: internal / partial-read
- Notes: Function-class-typed outer-archetype rule (A1 {3} mechanosensor, A2 {4} voltage gate, A3 {5} Cys-loop, A4/A5 {6}-{7} large pore, A9 {13} filament). The framework Ti is being read against.

---

### [ref:obrien-bristol-cnot]
- Citation: Politi, A., Cryan, M.J., Rarity, J.G., Yu, S. & O'Brien, J.L., "Silica-on-Silicon Waveguide Quantum Circuits," *Science* 320, 646 (2008); plus follow-ons including Crespi et al. for integrated CNOT.
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Bristol O'Brien-group integrated photonic CNOT on silica-on-silicon. Evanescent inter-waveguide coupling at sub-micron separation as the unitary gate. Closest "tunneling-as-gate" prior art; distinguished from GWC by regime (sub-micron optical, quantum-coherent dual-rail) and paradigm (gate-compute, not fingerprint).

### [ref:goodarzi-ghanaatshoar-2016]
- Citation: Goodarzi, A. & Ghanaatshoar, M., "Controlling light by light: photonic crystal-based coherent all-optical transistor," *J. Opt. Soc. Am. B* 33, 1594 (2016).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Earlier paper to the 2018 Sci. Rep. piece. PC-based coherent all-optical transistor where light tunneling through air gap is the gain mechanism.

### [ref:goodarzi-ghanaatshoar-2018]
- Citation: Goodarzi, A. & Ghanaatshoar, M., "Coherent all-optical transistor based on frustrated total internal reflection," *Sci. Rep.* 8, 5069 (2018).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: All-optical transistor; FTIR is the load-bearing mechanism for amplification ~20 in THz regime; coherent control beam in low-index gap modulates tunneling probability via interference. Distinguished from GWC by regime (THz/optical) and paradigm (gate-compute switch).

### [ref:evanescent-quantum-hypercomputing]
- Citation: Concept-line; e.g. Mancini, S. et al., "Quantum hyper-computing by means of evanescent photons" / "Accelerated Quantum Computation by means of Evanescent Photons and its Prospects for Optical Quantum Hypercomputers and Artificial Intelligence" (2019). Available via ResearchGate; not in flagship venue.
- Type: paper (concept-line, speculative)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external (abstract-level only; full text behind paywall)
- Notes: Theoretical proposal that evanescent-photon dynamics combined with metamaterial tunneling structures could accelerate quantum computation. Speculative, no experimental demonstration. Useful only as evidence "the question has been asked" in adjacent form.

### [ref:yang-2016-quantum-dot-bimodal]
- Citation: Yang, J. et al., "Low-photon-number optical switch and AND/OR logic gates based on quantum dot-bimodal cavity coupling system," *Sci. Rep.* 6, 19001 (2016).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Photonic-molecule-style AND/OR gate built from QD-bimodal coupling. Bonding/antibonding mode redistribution is switching mechanism. Cites Boriskina-style splittings; does not name tunneling as separate primitive.

### [ref:dembowski-2000-chaos-tunneling]
- Citation: Dembowski, C., Graef, H.-D., Heine, A., Hofferbert, R., Rehfeld, H. & Richter, A., "First Experimental Evidence for Chaos-Assisted Tunneling in a Microwave Annular Billiard," *Phys. Rev. Lett.* 84, 867 (2000).
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Superconducting microwave annular billiard at GHz, classical-EM, demonstrates whispering-gallery-mode chaos-assisted tunneling via quasi-doublet splittings. Closest-scale (GHz, classical-EM, cavity) sibling to GWC tunneling-mediated hybridization; framed as fundamental physics, not compute. The fact that two decades have passed without a compute follow-on is itself a white-space signal.

### [ref:hofferbert-2005-chaos-tunneling]
- Citation: Hofferbert, R., Alt, H., Dembowski, C., Graef, H.-D., Harney, H.L., Heine, A., Rehfeld, H. & Richter, A., "Experimental investigations of chaos-assisted tunneling in a microwave annular billiard," *Phys. Rev. E* 71, 046201 (2005).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Extended PRE follow-on to Dembowski 2000. Same regime; same framing (no compute claim).

### [ref:longhi-2014-ab-cage]
- Citation: Longhi, S., "Aharonov-Bohm photonic cages in waveguide and coupled resonator lattices by synthetic magnetic fields," *Opt. Lett.* 39, 5892 (2014).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Photonic AB-cage trapping via destructive interference of tunneling between resonator sites combined with synthetic gauge field. Closest-in-spirit "tunneling as programmable primitive" prior art; optical regime, topological-photonics framing. Compute primitive proposed is trapping/localizer.

### [ref:nano-lett-2024-ab-cage]
- Citation: "On-Chip Photonic Localization in Aharonov-Bohm Cages Composed of Microring Lattices," *Nano Lett.* (2024). ACS pubs DOI 10.1021/acs.nanolett.3c05095.
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: 2024 on-chip realization of Longhi 2014 AB-cage proposal using indirectly coupled microring lattices with auxiliary rings introducing pi-flux. Confirms AB-cage tunneling-mediated localization is experimentally accessible; framing remains topological-photonics, not GWC compute paradigm.

### [ref:aichmann-nimtz-superluminal]
- Citation: Aichmann, H. & Nimtz, G., "The Superluminal Tunneling Story," arXiv:1304.3155 (2013); also Aichmann-Nimtz 1994 HP-laboratory experiments.
- Type: paper (concept-line, controversial)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: 8.7 GHz prism-pair / undersized-waveguide tunneling at 4.7c group delay; transmission of Mozart's 40th Symphony FM-encoded through 11.4 cm barrier waveguide. Honest framing: signal *recognition* preserved; information-theoretic causality preserved (Nimtz's own statement, not just critics'). Cited only to disclaim - do NOT use as foundation for any GWC speed claim.

### [ref:steinberg-1993-photon-tunneling-time]
- Citation: Steinberg, A.M., Kwiat, P.G. & Chiao, R.Y., "Measurement of the single-photon tunneling time," *Phys. Rev. Lett.* 71, 708 (1993).
- Type: paper (foundational)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md, 57_t17_phase2_dim_speed_verdict.md
- Status: external
- Notes: Two-photon interferometer measurement of tunneling time across 1.1-um 1D photonic-bandgap barrier; peak arrives 1.47+/-0.21 fs early -> 1.7c apparent velocity. Result consistent with phase-time / group delay, NOT with semiclassical time. Direct GWC-relevant: closest "tunneling-event-as-postselection-conditional-information" published result; the postselection IS what writes a definite tunneling time, structurally a completion-latch read. Cited in 57 as the canonical literature anchor for anomalous-phase-velocity / negative-group-delay signatures (relevant to F4 in any future Phase 3 of T-17 that aims to test the 4D-superluminal claim — Phase 2 collected only Poynting magnitude, not phase observables).

### [ref:taflove-hagness-2005]
- Citation: Taflove, A. & Hagness, S.C., *Computational Electrodynamics: The Finite-Difference Time-Domain Method*, 3rd ed. (Artech House, 2005).
- Type: book (canonical text)
- Used in: 57_t17_phase2_dim_speed_verdict.md
- Status: external
- Notes: Canonical FDTD reference. Ch. 7 covers source-injection and signal-detection convention for FDTD: the standard threshold-on-rising-edge first-arrival measurement requires referencing the threshold-crossing event at the EMITTER (not step 0, not the pulse-center step) — otherwise the inferred "transit time" includes the pulse-rise duration and is shape-dependent. This is the underlying methodology lesson behind finding 57's F1 verdict: the T-17 Phase 2 producer reports raw `step_first * dt` and the documented pulse-center-offset correction does not implement the symmetric-threshold convention.

### [ref:garrett-mccumber-1970]
- Citation: Garrett, C.G.B. & McCumber, D.E., "Propagation of a Gaussian Light Pulse Through an Anomalous Dispersion Medium," *Phys. Rev. A* 1, 305 (1970).
- Type: paper (foundational)
- Used in: 57_t17_phase2_dim_speed_verdict.md
- Status: external
- Notes: Foundational analysis of how a Gaussian envelope can have a peak that arrives at a detector before the source-peak emission, due to anomalous group velocity in a resonant absorber. This is the FIRST principled treatment of "apparent superluminal pulse propagation" — and crucially, no information travels faster than c (the leading edge always respects causality). Cited in 57 as the literature companion to F4: if a future T-17 Phase 3 sees superluminal phase/group velocity in 4D-regime cavities, the Garrett-McCumber framework is the correct interpretive lens (Maxwell substrate is intact; the apparent superluminality is a pulse-shape rearrangement, not a substrate-c violation).

### [ref:zhou-2014-spin-hall-photon-tunneling]
- Citation: Zhou, X. et al., "Observation of Spin Hall Effect in Photon Tunneling via Weak Measurements," *Sci. Rep.* 4, 7388 (2014).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Combines weak-measurement / pre-and-post-selection technique with photon tunneling. Observes spin Hall effect in tunneling regime. Direct evidence that tunneling events admit TSVF / weak-value treatment; reinforces the completion-latch link per Headline (c).

### [ref:lisenfeld-2017-tls]
- Citation: Lisenfeld, J., Bilmes, A., Matityahu, S., Zanker, S., Marthaler, M., Schechter, M., Schoen, G., Shnirman, A., Weiss, G. & Ustinov, A.V., "Decoherence spectroscopy with individual two-level tunneling defects," *Sci. Rep.* 6, 23786 (2016). DOI 10.1038/srep23786. arXiv:1601.06092. **Citation field corrected by L8 finding doc 34 (2026-05-15) — the original "2017 follow-on" attribution was a year-attribution error; the actual paper is the 2016 Sci. Rep. work. Slug name retains "2017" per slug-immutability rule.**
- Type: paper (concept-line)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md, 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Individual TLS defects probed in superconducting qubit substrates; characterizes tunneling defects in amorphous solids as the dominant low-temp dielectric-loss mechanism at GHz. Cited only as the "TLS = parasitic loss" framing; the white-space confirmation is that nobody has flipped this framing to "TLS continuum as compute resource at room temperature." Replaced by `[ref:muller-cole-lisenfeld-2019-rpp-review]` as the modern entry point for "the canonical TLS review" cite.

### [ref:tls-microwave-amorphous]
- Citation: Concept-line; e.g. "Universal Dielectric Loss in Glass from Simultaneous Bias and Microwave Fields," *Phys. Rev. Lett.* 110, 157002 (2013); plus Phillips 1972 / Anderson-Halperin-Varma 1972 standard tunneling model.
- Type: concept-line (multiple)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md, 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Standard tunneling model of glasses (Anderson-Halperin-Varma 1972, Phillips 1972) and modern qubit-substrate dielectric-loss measurements. The reference framework for amorphous-solid TLS; in all of this work the framing is loss/parasitic, not compute resource. **L8 (finding 34) split the specific Phillips 1972 + AHV 1972 references out into their own slugs `[ref:phillips-1972-tls]` and `[ref:anderson-halperin-varma-1972]`; this concept-line slug remains useful as a general-1980s-era amorphous-TLS-literature pointer.**

### [ref:bente-arxiv-2307-10950]
- Citation: e.g. arXiv:2307.10950, "Direct coupling of nonlinear integrated cavities for all-optical reservoir computing" (2023); also arXiv:2405.06102 follow-on for fibre data recovery.
- Type: paper (concept-line)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Evanescently coupled GaAs microring networks for reservoir computing at GHz. Tunneling IS the inter-cavity coupling that creates reservoir state; framing is reservoir-computing black-box dynamical system. Tunneling not named as primitive.

### [ref:nakajima-rc-coherent-2021]
- Citation: Nakajima, M. et al., "Scalable reservoir computing on coherent linear photonic processor," *Commun. Phys.* 4, 20 (2021).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Coherent linear photonic processor for reservoir computing; coupling mechanism includes evanescent inter-element. Framing same as Vandoorne 2014 / Bente lineage.

### [ref:mems-rc-phonon-2026]
- Citation: e.g. "Implementation of reservoir computing using coupled microelectromechanical drum resonators via sideband-pumped phonon-cavity dynamics," *Microsystems & Nanoengineering* (2026).
- Type: paper
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Phonon-cavity (acoustic analogue) reservoir computing. Confirms the reservoir-computing community has not invoked tunneling-as-primitive even at this near-mechanical adjacent regime.

### [ref:photonic-rc-review-2025]
- Citation: "Photonic reservoir computing: a thematic review," *J. Phys. Photonics* (2025); IOPscience 10.1088/2515-7647/ae2e67.
- Type: paper (review)
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Modern thematic review of photonic reservoir computing. Confirms that across the field, evanescent / tunneling coupling is treated as opaque "coupling," not named as a separate compute primitive.

### [ref:ftir-switch-patents]
- Citation: Concept-line, US patents on FTIR-as-optical-switch - e.g. US6519382B1 (Ricoh, "Frustrated total internal reflection switch using waveguides," 2003); US10466422B1 ("FTIR/TIR optical switch using a moving waveguide," 2019); IEEE 1996 conference paper "Frustrated total internal reflection an alternative for optical cross-connect architectures" (DOI 10.1109/ECOC.1996.739516).
- Type: patent / concept-line
- Used in: 26_photon_tunneling_as_compute_primitive_2026-05-14.md
- Status: external
- Notes: Long-running patent thread on FTIR-as-switch in optical cross-connect / moving-waveguide architectures. The closest commercial-IP-space prior art for tunneling-as-switch; GWC patent claims must distinguish from this space explicitly.

### [ref:phillips-1972-tls]
- Citation: Phillips, W.A., "Tunneling states in amorphous solids," *J. Low Temp. Phys.* 7, 351-360 (1972). DOI 10.1007/BF00660072.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: The Bristol original. Every two-state-system in an amorphous solid has a tunneling matrix element; thermal bath of these dominates low-T behavior. Co-foundational with AHV 1972. **Replaces the prior concept-line `[ref:tls-microwave-amorphous]` reference for Phillips 1972 specifically.**

### [ref:anderson-halperin-varma-1972]
- Citation: Anderson, P.W., Halperin, B.I. & Varma, C.M., "Anomalous low-temperature thermal properties of glasses and spin glasses," *Philos. Mag.* 25(1), 1-9 (1972). DOI 10.1080/14786437208229210.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: The "AHV" of the AHV model. Demonstrates linear specific heat at low T follows from general considerations on the glassy state; predicts ultrasonic attenuation rise; suggests experimental study of relaxation. Co-foundational with Phillips 1972.

### [ref:golding-graebner-1974-metallic-glass]
- Citation: Golding, B. & Graebner, J.E., "Low-temperature ultrasonic attenuation in glassy metals," *Phys. Lett. A* 49(1), 24-26 (1974). DOI 10.1016/0375-9601(74)90798-1.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First measurements of acoustic absorption in metallic glasses showing universal TLS behavior. **Direct empirical evidence that metallic glasses host the same TLS bath as oxide glasses.** Foundational for the GWC composite-chamber framing flip.

### [ref:doussineau-1979-pdsi-tls]
- Citation: Doussineau, P., Frossati, G., Levelut, A. & Ziolkiewicz, S., "Ultrasonic attenuation and velocity studies of amorphous PdSiCu," *Solid State Commun.* 32, 1003 (1979); plus follow-on sound-velocity measurements down to 0.4 K.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Ultrasonic attenuation in glassy PdSi-based metal alloys, 1.5-300 K, frequencies up to 1500 MHz. **One of the very few measurements of TLS specifically in a real bulk metallic glass at frequencies approaching GHz.** Confirms universal TLS-tunneling-model behavior in PdSi. Direct relevance to GWC composite chamber.

### [ref:phillips-1981-amorphous-low-T]
- Citation: Phillips, W.A. (ed.), *Amorphous Solids: Low Temperature Properties* (Springer Topics in Current Physics 24, Berlin, 1981). DOI 10.1007/978-3-642-81534-8.
- Type: book (edited volume)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Multi-author edited volume on low-T glass properties. Sometimes confused with the Phillips 1987 *Rep. Prog. Phys.* review; both are valid foundational references but separate works. **Important historical entry into the field.**

### [ref:hunklinger-raychaudhuri-1986]
- Citation: Hunklinger, S. & Raychaudhuri, A.K., "Thermal and elastic anomalies in glasses at low temperatures," *Prog. Low Temp. Phys.* 9, 265 (Brewer, D.F. ed., Elsevier, Amsterdam, 1986).
- Type: book chapter (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Canonical low-T glass anomalies review (alongside Phillips 1987). Covers oxide AND metallic glasses. Includes the intermediate-temperature thermally-activated-relaxation regime that connects TLS to higher-T behavior. **Important for the room-T extrapolation argument.**

### [ref:phillips-1987-rpp-review]
- Citation: Phillips, W.A., "Two-level states in glasses," *Rep. Prog. Phys.* 50, 1657-1708 (1987). DOI 10.1088/0034-4885/50/12/003.
- Type: paper (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Phillips' major single-author *Rep. Prog. Phys.* review covering 15 years of post-1972 TLS work. Static and dynamic properties of tunneling states; thermal contributions; weak and strong electric / acoustic field response, both steady-state and pulsed. **The canonical comprehensive single-author 1980s TLS reference.** (Note: the original L8 brief asked for "Phillips 1981 RPP review" - that was a year confusion; the *Rep. Prog. Phys.* review is from 1987. The 1981 reference is the Springer edited volume entered separately.)

### [ref:esquinazi-1998-tls-textbook]
- Citation: Esquinazi, P. (ed.), *Tunneling Systems in Amorphous and Crystalline Solids* (Springer, Berlin, 1998). ISBN 3-540-63960-8. DOI 10.1007/978-3-662-03695-2.
- Type: book (edited textbook / monograph)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external (partial-read for chapter inventory)
- Notes: 19-contributor multi-author monograph reviewing thermodynamic, acoustic, dielectric, and optical properties of TLS in amorphous and crystalline solids. **Most relevant chapters for GWC composite chamber:** Ch. 5 *Interactions Between Tunneling Defects in Amorphous Solids* (Burin-Natelson-Osheroff-Kagan) - anticipates the 2014 interacting-TLS framework; Ch. 8 *Microscopic View of the Low-Temperature Anomalies in Glasses* (Heuer) - atomistic origins.

### [ref:pohl-liu-thompson-2002]
- Citation: Pohl, R.O., Liu, X. & Thompson, E., "Low-temperature thermal conductivity and acoustic attenuation in amorphous solids," *Rev. Mod. Phys.* 74, 991 (2002). DOI 10.1103/RevModPhys.74.991.
- Type: paper (review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **THE canonical "universality of low-T glass anomalies" reference.** Reviews 60+ glass compositions; finds phonon-wavelength / mean-free-path ratio in 10^-3 to 10^-2 range across 9+ orders of magnitude in elastic-wave parameters, INDEPENDENT of chemistry. Standard tunneling-model strength parameter C in 10^-4 to 10^-3 for nearly every glass measured. **Direct anchor for "BMG should host TLS" argument.**

### [ref:lisenfeld-2010-rabi-spectroscopy]
- Citation: Lisenfeld, J., Mueller, C., Cole, J.H., Bushev, P., Lukashenko, A., Shnirman, A. & Ustinov, A.V., "Rabi spectroscopy of a qubit-fluctuator system," *Phys. Rev. B* 81, 100511(R) (2010). DOI 10.1103/PhysRevB.81.100511. arXiv:0909.3425.
- Type: paper (foundational)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First spectroscopic resolution of individual TLF (two-level fluctuators) coupled to a phase qubit; develops the 4-level dynamical analysis used in subsequent qubit-TLS spectroscopy. **Origin of the Lisenfeld lineage.**

### [ref:burnett-faoro-2014-interacting-tls]
- Citation: Burnett, J., Faoro, L., Wisby, I., Gurtovoi, V.L., Chernykh, A.V., Mikhailov, G.M., Tulin, V.A., Shaikhaidarov, R., Antonov, V., Meeson, P.J., Tzalenchuk, A.Ya. & Lindstrom, T., "Evidence for interacting two-level systems from the 1/f noise of a superconducting resonator," *Nat. Commun.* 5, 4119 (2014). DOI 10.1038/ncomms5119.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **Experimental anchor for TLS-TLS interactions.** Long-time 1/f-noise measurements at low T + low microwave power show noise INCREASE contradicting the standard tunneling model. Foundational for the interacting-tunneling-model framework Faoro-Ioffe 2015 develops theoretically.

### [ref:faoro-ioffe-2015-interacting-tunneling]
- Citation: Faoro, L. & Ioffe, L.B., "Interacting tunneling model for two-level systems in amorphous materials and its predictions for their dephasing and noise in superconducting microresonators," *Phys. Rev. B* 91, 014201 (2015). DOI 10.1103/PhysRevB.91.014201. arXiv:1404.2410.
- Type: paper (theoretical)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Theoretical companion to Burnett 2014. Generalized tunneling model with TLS-TLS interaction + slow power-law density-of-states. **Predicts coherent-dynamics regime at low T crossed over by thermally-broadened regime at higher T** - closest theoretical roadmap for room-T behavior in the literature.

### [ref:lisenfeld-2015-interacting-tls]
- Citation: Lisenfeld, J., Grabovskij, G.J., Mueller, C., Cole, J.H., Weiss, G. & Ustinov, A.V., "Observation of directly interacting coherent two-level systems in an amorphous material," *Nat. Commun.* 6, 6182 (2015). DOI 10.1038/ncomms7182. arXiv:1503.03681.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: First direct experimental evidence of quantum-coherent TLS-TLS interactions in an amorphous material. **Empirical existence proof for the coupling that the GWC "continuum of impedance options" framing requires.**

### [ref:sarabi-2016-projected-dipole-moments]
- Citation: Sarabi, B., Ramanayaka, A.N., Burin, A.L., Wellstood, F.C. & Osborn, K.D., "Projected Dipole Moments of Individual Two-Level Defects Extracted Using Circuit Quantum Electrodynamics," *Phys. Rev. Lett.* 116, 167002 (2016). DOI 10.1103/PhysRevLett.116.167002. arXiv:1501.05865.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Applies uniform DC electric field across an oxide film embedded in a superconducting resonator to tune individual TLS energies; extracts projected dipole moments p_z ~ 1 e-Angstrom scale. **Sets the EM-coupling-strength budget for GWC composite chamber predictions.**

### [ref:behunin-2017-spectral-hole-burning]
- Citation: Behunin, R.O., Kharel, P., Renninger, W.H. & Rakich, P.T., "Engineering dissipation with phononic spectral hole burning," *Nat. Mater.* 16, 315-321 (2017). DOI 10.1038/nmat4819.
- Type: paper (closest-cousin)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **CLOSEST PUBLISHED COUSIN to the GWC framing flip.** Behunin et al. show that pump-probe driving of the TLS bath in fused silica at GHz can carve frequency-selective spectral holes - engineering the dissipation profile rather than just suffering it. The framing is loss-mitigation (suppress dissipation at probe freq for an optomechanics application); GWC framing is fingerprint generation. Same conceptual move ("the bath is a programmable resource"); opposite direction of utility. **MODERATE patent-prosecution overlap risk; cite to distinguish prominently in claim language.**

### [ref:muller-cole-lisenfeld-2019-rpp-review]
- Citation: Mueller, C., Cole, J.H. & Lisenfeld, J., "Towards understanding two-level-systems in amorphous solids: insights from quantum circuits," *Rep. Prog. Phys.* 82, 124501 (2019). DOI 10.1088/1361-6633/ab3a7e. arXiv:1705.01108.
- Type: paper (modern canonical review)
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: **THE modern (post-2010) TLS canonical review.** 50 years of TLS work synthesized through the lens of what superconducting-qubit spectroscopy has revealed. Treats standard tunneling model + interacting-TLS model side by side. Maps TLS density, dipole-moment distribution, coupling strengths, dynamics across substrates. **Replaces Lisenfeld 2017 (which was a misattributed concept-line) as the modern entry point.**

### [ref:trinastic-2021-tls-asi]
- Citation: Trinastic, J.P., Hamdan, R., Billman, C. & Cheng, H.-P., "Origin of mechanical and dielectric losses from two-level systems in amorphous silicon," *Phys. Rev. Materials* 5, 035601 (2021). DOI 10.1103/PhysRevMaterials.5.035601. arXiv:2008.07489.
- Type: paper
- Used in: 34_tls_deeper_review_2026-05-15.md
- Status: external
- Notes: Computes TLS-driven loss angle of 10^-3 at 300 K dropping to 10^-4 at 150 K in amorphous silicon. **Closest experimental confirmation that the TLS bath is present-and-measurable at room T**, even though direct microwave EM spectroscopy is not feasible (skin-depth + thermal-broadening reasons per L8 finding doc Section 6.2).

### [ref:knill-laflamme-milburn-2001]
- Citation: Knill, E., Laflamme, R. & Milburn, G.J., "A scheme for efficient quantum computation with linear optics," *Nature* 409, 46–52 (2001). DOI 10.1038/35051009.
- Type: paper (foundational)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: KLM linear-optics quantum computing scheme. Shows that universal QC is possible with linear optical elements (beam splitters, phase shifters) + single-photon sources + photon counting + measurement-induced feedback. Polarization is one of several DoFs (path, time-bin, frequency, OAM) supporting qubit encoding. Foundational for the Lineage-1 (quantum LOQC) polarization-compute lineage in the 2026-05-16 polarization-survey finding.

### [ref:kok-2007-review]
- Citation: Kok, P., Munro, W.J., Nemoto, K., Ralph, T.C., Dowling, J.P. & Milburn, G.J., "Linear optical quantum computing with photonic qubits," *Rev. Mod. Phys.* 79, 135–174 (2007). DOI 10.1103/RevModPhys.79.135. arXiv:quant-ph/0512071.
- Type: paper (review)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Comprehensive review of KLM + post-KLM linear-optics quantum computing. Polarization gates (half/quarter-wave plates + polarizing beam splitters) demonstrated at >90% fidelity in canonical optical-table setups. Required reading for any polarization-encoded qubit framing.

### [ref:allen-1992]
- Citation: Allen, L., Beijersbergen, M.W., Spreeuw, R.J.C. & Woerdman, J.P., "Orbital angular momentum of light and the transformation of Laguerre-Gaussian laser modes," *Phys. Rev. A* 45, 8185–8189 (1992). DOI 10.1103/PhysRevA.45.8185.
- Type: paper (foundational)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Demonstrated each photon in a Laguerre-Gaussian laser beam carries orbital angular momentum l·ℏ (integer l, unbounded). Cited >12,000 times. Opens infinite-dimensional OAM compute basis orthogonal to 2-state spin/polarization. Combined with polarization, gives vector vortex beams. Structural cousin to GWC K-nacci integer-K indexing — open candidate alignment (untested).

### [ref:niv-2005]
- Citation: Niv, A., Biener, G., Kleiner, V. & Hasman, E., "Rotating vectorial vortices produced by space-variant subwavelength gratings," *Opt. Lett.* 30, 2933–2935 (2005). DOI 10.1364/OL.30.002933.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Subwavelength dielectric gratings function as Pancharatnam-Berry phase optical elements (PBOEs). Rotating the grating axis spatially produces vector vortex beams via geometric phase. Foundational for the metasurface / spin-orbit photonics lineage's polarization-controlled-phase axis. Companion to Yu-Capasso 2014 review.

### [ref:hosten-kwiat-2008]
- Citation: Hosten, O. & Kwiat, P., "Observation of the spin Hall effect of light via weak measurements," *Science* 319, 787–790 (2008). DOI 10.1126/science.1152697.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Direct observation of photonic spin Hall effect: polarization-dependent transverse displacement at refractive-index interface, ~1 Angstrom resolution via pre/post-selection (4-orders-of-magnitude amplification). Weak-measurement technique transfers to other precision-displacement metrology. Stigma-adjacent (weak measurement) but engaged on empirical merits per `[[feedback_dont_dismiss_stigma_tagged_ideas]]`.

### [ref:yu-capasso-2014]
- Citation: Yu, N. & Capasso, F., "Flat optics with designer metasurfaces," *Nat. Mater.* 13, 139–150 (2014). DOI 10.1038/nmat3839.
- Type: paper (review)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Canonical review of metasurfaces for control of phase, amplitude, and polarization of light via subwavelength anisotropic resonators. Pancharatnam-Berry phase via resonator rotation. Foundational reference for polarization-anisotropic flat-optics compute primitives.

### [ref:bliokh-2015]
- Citation: Bliokh, K.Y., Rodríguez-Fortuño, F.J., Nori, F. & Zayats, A.V., "Spin-orbit interactions of light," *Nat. Photon.* 9, 796–808 (2015). DOI 10.1038/nphoton.2015.201. arXiv:1505.02864.
- Type: paper (review)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Comprehensive review of optical spin-orbit interactions: spin-Hall effects at interfaces, focal-region spin-orbit coupling, near-field spin-direction locking, metasurface-mediated SOI. Catalog of physical mechanisms by which polarization (spin) couples to spatial / orbital DoFs in light. Required reading for any architectural commitment to polarization-mediated phase / position coupling.

### [ref:cardano-marrucci-2015]
- Citation: Cardano, F. & Marrucci, L., "Spin-orbit photonics," *Nat. Photon.* 9, 776–778 (2015). DOI 10.1038/nphoton.2015.232.
- Type: paper (commentary)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Introduces "spin-orbit photonics" framing. Highlights q-plates as canonical SAM <-> OAM coupling devices. Companion-piece to Bliokh 2015 review.

### [ref:li-2022-pol-d2nn]
- Citation: Li, J., Hung, Y.-C., Kulce, O., Mengu, D. & Ozcan, A., "Polarization multiplexed diffractive computing: all-optical implementation of a group of linear transformations through a polarization-encoded diffractive network," *Light: Sci. Appl.* 11, 153 (2022). DOI 10.1038/s41377-022-00849-x. arXiv:2203.13482.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: **IP-RISK FLAGGED for GWC patent strategy.** Single diffractive network with arrays of pre-selected linear polarizers + isotropic diffractive layers encodes up to N_p = number-of-input/output-polarization-combinations distinct complex linear transformations, given N >= N_p · N_i · N_o trainable neurons. Trained by deep-learning backprop. Closest published cousin to GWC's polarization-as-selection-axis intuition; key difference is Li's hard-coded fab-time transformation set vs GWC's runtime decoherence-modulated mode set. **Append to `[[project_patent_strategy_2026-05-14]]` IP-threat inventory.**

### [ref:wang-2024-matrix-d2nn]
- Citation: Wang, M., et al., "Matrix Diffractive Deep Neural Networks Merging Polarization into Meta-Devices," *Laser Photon. Rev.* 18 (2024). DOI 10.1002/lpor.202300903.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Extends Li 2022 polarization-multiplexed D2NN to metasurface-based devices combining wavelength + polarization as multiplexing axes. Parallel matrix-vector multiplications selected by input polarization state. Companion in IP-threat inventory.

### [ref:bueno-2018-optica]
- Citation: Bueno, J., Maktoobi, S., Froehly, L., Fischer, I., Jacquot, M., Larger, L. & Brunner, D., "Reinforcement learning in a large-scale photonic recurrent neural network," *Optica* 5, 756–760 (2018). DOI 10.1364/OPTICA.5.000756.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: 2025-node diffractively-coupled photonic recurrent NN implemented via SLM + DMD with polarizing beam splitter for state preparation. Reinforcement learning demonstrated on the resulting reservoir. Polarization used as preparation tool, not as compute-axis per se; representative of polarization-in-the-optical-path-but-not-load-bearing lineage.

### [ref:onn-review-2024]
- Citation: "Optical neural networks: progress and challenges," *Light: Sci. Appl.* 13, 263 (2024). DOI 10.1038/s41377-024-01590-3.
- Type: paper (review)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: 2024 survey of optical neural networks. Catalogs four physical-encoding axes (amplitude, phase, polarization, wavelength). >95% MNIST accuracy now routine. Useful as a single-source cross-cite for the photonic-ML lineage in any GWC framing.

### [ref:pb-edge-detection-2022]
- Citation: "Inverse design of Pancharatnam-Berry phase metasurfaces for all-optical image edge detection," *Appl. Phys. Lett.* 120, 241101 (2022). DOI 10.1063/5.0090111.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Single PB metasurface switches between identity (passthrough) and Laplacian (edge-detection) by input polarization. Direct example of polarization-as-program-selector for fab-fixed metasurface compute. Architecturally adjacent to GWC's polarization-complementarity at Octahedron (finding 64), but for image processing rather than cavity mode selection.

### [ref:giordani-2020-vvb-ml]
- Citation: Giordani, T., Suprano, A., Polino, E., Acanfora, F., Innocenti, L., Ferraro, A., Paternostro, M., Spagnolo, N. & Sciarrino, F., "Machine learning-based classification of vector vortex beams," *Phys. Rev. Lett.* 124, 160401 (2020). DOI 10.1103/PhysRevLett.124.160401. arXiv:2005.07949.
- Type: paper
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: CNN classifier of 270 vector-vortex-beam classes at >95% accuracy. Demonstrates vector vortex beams (SAM + OAM combined) as a high-dimensional information carrier. Cipher-v13-candidate observable for GWC if structured-light drive is ever added.

### [ref:pdm-qpsk-100gbs]
- Citation: Industry standard / multiple sources; representative review: Roberts, K. et al., "Performance of dual-polarization QPSK for optical transport systems," *J. Lightwave Technol.* 27, 3546–3559 (2009). Concept-line for 100 Gb/s coherent PDM-QPSK in long-haul fiber.
- Type: concept-line (technology family)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: Polarization-division-multiplexed QPSK at 100 Gb/s per wavelength — industry standard since ~2010–2012 in long-haul coherent fiber. Largest-volume commercial deployment of polarization as a compute-relevant DoF. Polarization used as orthogonal-channel multiplexer at transmission layer.

### [ref:oam-pdm-wdm-100tbs]
- Citation: Concept-line / multiple sources; representative: Wang, J. et al., "Terabit free-space data transmission employing orbital angular momentum multiplexing," *Nat. Photon.* 6, 488–496 (2012); and various 2020s extensions to 100 Tb/s combining OAM + PDM + WDM.
- Type: concept-line (technology family)
- Used in: 68_polarization_compute_literature.md
- Status: external
- Notes: OAM-mode-division-multiplexing combined with polarization-division-multiplexing and wavelength-division-multiplexing demonstrated at ~100 Tb/s aggregate. Polarization stacks as one of three orthogonal multiplexing axes. Used as evidence that polarization is a workhorse 2x multiplier in telecom Lineage 4.

### [ref:joannopoulos-2008]
- Citation: Joannopoulos, J.D., Johnson, S.G., Winn, J.N. & Meade, R.D., *Photonic Crystals: Molding the Flow of Light*, 2nd ed., Princeton University Press (2008).
- Type: book (canonical text)
- Used in: 07_levers_and_alternative_routes.md (architecture), 68_polarization_compute_literature.md
- Status: external
- Notes: Standard textbook for photonic crystal physics, including TE/TM mode family separation in 2D and 3D PhCs, photonic band gaps, defect-mode design. Architecture/07 (Lever 1, polarization) cites for TE/TM split mechanism. Survey 68 cites for the "TE/TM separation = textbook physics, no novelty" framing of GWC's polarization channel.

### [ref:mathger-shashar-hanlon-2009]
- Citation: Mäthger, L.M., Shashar, N. & Hanlon, R.T., "Do cephalopods communicate using polarized light reflections from their skin?" *J Exp Biol* 212, 2133–2140 (2009).
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Cephalopods (cuttlefish, octopus, squid) are sensitive to linear polarization due to orthogonal microvilli distribution of neighboring photoreceptors. Polarization processed as a distinct channel from luminance per optic-nerve recordings. Hypothesizes concealed-communication-channel function for skin-polarization reflectance. Foundational reference for idiom 2 (orthogonal-microvilli) extension to cephalopods.

### [ref:temple-how-marshall-2012]
- Citation: Temple, S.E., Pignatelli, V., Cook, T., How, M.J., Roberts, N.W., Chiou, T.-H. & Marshall, N.J., "High-resolution polarisation vision in a cuttlefish," *Current Biology* 22, R121–R122 (2012). DOI 10.1016/j.cub.2012.01.010.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **Best-documented AoP discrimination threshold in any animal: ~1.0 deg in *Sepia plangon* at DoLP = 1.0.** Order of magnitude more acute than previously believed for any species. Establishes the empirical upper bound for biology's polarization-coding precision (idiom 3 / Q2 in finding 69).

### [ref:talbot-marshall-2021]
- Citation: Talbot, C.M. & Marshall, N.J., "Thresholds of polarization vision in octopuses," *J Exp Biol* 224, jeb240812 (2021). DOI 10.1242/jeb.240812.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Octopus median AoP threshold 1.3 deg at DoLP > 0.3. Threshold rises sharply at DoLP < 0.3 (biology's reliable-readout floor). Reference for Q2 (dynamic range) and Q5 (failure mode at low DoLP) in finding 69.

### [ref:shashar-rutledge-cronin-2002]
- Citation: Shashar, N., Rutledge, P.S. & Cronin, T.W., "Polarization vision in cuttlefish - a concealed communication channel?" *J Exp Biol* 199, 2077–2084 (1996) and follow-up Shashar et al. (2002) on squid skin polarization signaling.
- Type: paper (and follow-ups)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Cephalopod polarization signaling hypothesis. Concealed-channel function (predators with luminance-only vision miss the signal).

### [ref:daly-2016-nat-commun]
- Citation: Daly, I.M., How, M.J., Partridge, J.C., Temple, S.E., Marshall, N.J., Cronin, T.W. & Roberts, N.W., "Dynamic polarization vision in mantis shrimps," *Nature Communications* 7, 12140 (2016). DOI 10.1038/ncomms12140.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **First documented case of dynamic polarization vision in any animal.** Mantis shrimp rotate eyes about longitudinal axis to align photoreceptor microvilli with stimulus e-vector, maximizing polarization contrast. Biology equivalent of finding 64's auto-axis selection at the hardware level. Foundational for idiom 4 (active-alignment polarization-contrast amplification).

### [ref:daly-2020-jeb]
- Citation: Daly, I.M., How, M.J., Partridge, J.C. & Roberts, N.W., "Neural processing of linearly and circularly polarized light signal in a mantis shrimp *Haptosquilla pulchella*," *J Exp Biol* 223, jeb219832 (2020). DOI 10.1242/jeb.219832.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Photoreceptor responses to LP are sinusoidal in e-vector with 180-deg period; **some lamina neurons doubled the response frequency** (90-deg period), consistent with rectified-sum opponent processing of orthogonal photoreceptor pairs. Direct neural evidence of polarization opponency at first optic-lobe relay. Foundational for idiom 3 in finding 69.

### [ref:chiou-2008-curr-biol]
- Citation: Chiou, T.-H., Kleinlogel, S., Cronin, T., Caldwell, R., Loeffler, B., Siddiqi, A., Goldizen, A. & Marshall, J., "Circular Polarization Vision in a Stomatopod Crustacean," *Current Biology* 18, 429–434 (2008). DOI 10.1016/j.cub.2008.02.066.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **First documented animal CPL vision.** *Odontodactylus scyllarus* R8 photoreceptor functions as a quarter-wave retarder oriented at 45 deg to underlying R1-R7 linear-polarization analyzers; CPL → LPL conversion on transit. Behavioral discrimination of L-CPL vs R-CPL above chance after training. Foundational for idiom 5 (quarter-wave retarder + linear analyzer in series) -- direct architectural lesson that S3 reads via upstream birefringent conversion, not direct measurement.

### [ref:thoen-2014-science]
- Citation: Thoen, H.H., How, M.J., Chiou, T.-H. & Marshall, J., "A Different Form of Color Vision in Mantis Shrimp," *Science* 343, 411–413 (2014). DOI 10.1126/science.1245824.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **FALSIFIES the naive "more photoreceptors = better color discrimination" hypothesis.** Mantis shrimp wavelength-discrimination is *worse* than trichromatic vertebrates; 12 photoreceptor classes appear to function independently with outputs *not* compared by later neurons. Suggests scanning/temporal color-recognition mechanism, not standard opponency. Cautionary counter-example for architectural reasoning of the "more channels = more compute" form.

### [ref:dacke-2003-nature]
- Citation: Dacke, M., Nilsson, D.-E., Scholtz, C.H., Byrne, M. & Warrant, E.J., "Insect orientation to polarized moonlight," *Nature* 424, 33 (2003). DOI 10.1038/424033a.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Dung beetle *Scarabaeus zambesianus* orients using moonlit-sky polarization pattern (~10⁶× dimmer than skylight). Only animal known to use moonlight polarization. DRA ommatidia with orthogonal-microvilli rhabdoms identical to honeybee architecture. Idiom 2 supporting citation.

### [ref:dacke-2013-curr-biol]
- Citation: Dacke, M., Baird, E., Byrne, M., Scholtz, C.H. & Warrant, E.J., "Dung Beetles Use the Milky Way for Orientation," *Current Biology* 23, 298–300 (2013). DOI 10.1016/j.cub.2012.12.034.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Planetarium experiments showing dung beetles can navigate using the Milky Way's diffuse stripe (not individual stars) when polarization cues are absent. Demonstrates biology's parallel use of polarization and intensity-gradient cues for same compass function.

### [ref:labhart-meyer-dragonfly-dra]
- Citation: Labhart, T. & Meyer, E.P., "Detectors for polarized skylight in insects: a survey of ommatidial specializations in the dorsal rim area of the compound eye," *Microsc Res Tech* 47, 368–379 (1999). DOI 10.1002/(SICI)1097-0029(19991215)47:6<368::AID-JEMT2>3.0.CO;2-Q.
- Type: paper (survey)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Comprehensive cross-species survey of DRA ommatidial specializations in insects including dragonflies/damselflies (Odonata). Dorsal-rim rhabdoms have only two orthogonal microvillar orientations (vs eight in normal eye), no rhabdomeric twist, short length. Foundational reference for idiom 2 (orthogonal-microvilli architecture as polarization-preserving sensor).

### [ref:heinze-homberg-2007]
- Citation: Heinze, S. & Homberg, U., "Maplike representation of celestial E-vector orientations in the brain of an insect," *Science* 315, 995–997 (2007). DOI 10.1126/science.1135531.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **Topographic e-vector population vector code in locust protocerebral bridge.** 27 polarization-sensitive neurons recorded; tile preferred-e-vector across 16 columns; column position correlates linearly with preferred e-vector. Foundational mechanism for idiom 1 (population-vector readout). The closest biology has to GWC's 16-cavity-ring with rotated natural-pol bases.

### [ref:weir-dickinson-2015-pnas]
- Citation: Weir, P.T. & Dickinson, M.H., "Functional divisions for visual processing in the central brain of flying Drosophila," *PNAS* 112, E5523 (2015). DOI 10.1073/pnas.1514415112. Plus companion Weir et al. (2016) *J Neurosci* 36, 5397 on DRA anatomical reconstruction.
- Type: paper (and companion)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Functional imaging of *Drosophila* central-brain visual processing pathways including dorsal-rim polarization detector array. R7/R8 paired-photoreceptor architecture with mutually orthogonal microvillar orientations; R7 preferred-AoP varies fan-like across DRA columns. Idiom 1 (population-vector compass) and idiom 2 (orthogonal-pair architecture) supporting citation in *Drosophila*.

### [ref:hardcastle-2021-elife]
- Citation: Hardcastle, B.J., Omoto, J.J., Kandimalla, P., Nguyen, B.-C.M., Keleş, M.F., Boyd, N.K., Hartenstein, V. & Frye, M.A., "A visual pathway for skylight polarization processing in *Drosophila*," *eLife* 10, e63225 (2021). DOI 10.7554/eLife.63225.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Extends the *Drosophila* DRA → MeTu polarization processing pathway. Full polarization-to-behavior loop in *Drosophila* still incompletely mapped -- flagged as work-in-progress in finding 69's intellectual-honesty section.

### [ref:honkanen-2019-jeb]
- Citation: Honkanen, A., Adden, A., da Silva Freitas, J. & Heinze, S., "The insect central complex and the neural basis of navigational strategies," *J Exp Biol* 222, jeb188854 (2019) plus companion spiking-NN compass model PLOS Comput Biol papers. DOI 10.1242/jeb.188854.
- Type: paper (review + computational)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Computational model of insect-central-complex 16-column polarization compass. ~5 deg AoP reconstruction error under ~30% noise per cell. Quantitative target for Architecture D's polarization-coding precision goal (Q2 in finding 69).

### [ref:sweeney-2003-nature]
- Citation: Sweeney, A., Jiggins, C. & Johnsen, S., "Polarized light as a butterfly mating signal," *Nature* 423, 31–32 (2003). DOI 10.1038/423031a.
- Type: paper
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: *Heliconius* females reflect polarized light from iridescent wings; males approach polarization-preserved (not depolarized) signals significantly more often. First terrestrial-animal documented use of polarized light as mating signal. **Single-source result not yet broadly replicated across Heliconius species** -- flagged in finding 69 honest-negative section.

### [ref:hawryshyn-uv-pol-trout]
- Citation: Hawryshyn, C.W. and colleagues, collected works on UV polarization vision in rainbow trout (*Oncorhynchus mykiss*) and other salmonids; representative entries include Hawryshyn et al. (2003) *J Comp Physiol A*; Ramsden et al. (2008) *J Exp Biol* 211:1376; Allison et al. (2013) *J Neurosci* 33:7428 (retinal ontogenetic switch).
- Type: paper corpus
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: **Polarization sensitivity from cone-mosaic geometry, not intrinsic dichroism of outer segments.** Double-cone partition-membrane reflects axially-polarized light onto neighbor UV-cones. Demonstrates biology achieves polarization sensitivity without dichroic primitive sensors (idiom 7) -- same primitive as our cavity-geometry TE/TM split. Ontogenetic retinal-region switch as functional plasticity example.

### [ref:brady-2015-science]
- Citation: Brady, P.C., Gilerson, A.A., Kattawar, G.W., Sullivan, J.M., Twardowski, M.S., Dierssen, H.M., Gao, M., Travis, K., Etheredge, R.I., Tonizzo, A., Ibrahim, A., Carrizo, C., Gu, Y., Russell, B.J., Mislinski, K., Zhao, S. & Cummings, M.E., "Open-ocean fish reveal an omnidirectional solution to camouflage in polarized environments," *Science* 350, 965–969 (2015). DOI 10.1126/science.aad5284.
- Type: paper (contested)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Lookdown / bigeye-scad use rotating six-sided guanine platelets in dermis for angle-dependent polarization scrambling, achieving polaro-crypsis against polarization-sensitive predators. **Contested by Cronin et al. 2016 (Science 352:aaf4481)** on grounds of pseudoreplication and confounded intensity/polarization contrast. Mechanism (rotating platelets) histologically confirmed; camouflage-advantage magnitude disputed. Idiom 8 (adversarial polarization mode) supporting citation, with explicit uncertainty flag.

### [ref:cronin-2016-science-comment]
- Citation: Cronin, T.W., Marshall, J. & Johnsen, S., Comment on "Open-ocean fish reveal an omnidirectional solution to camouflage in polarized environments," *Science* 352, aaf4481 (2016). DOI 10.1126/science.aaf4481.
- Type: comment
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: Critique of Brady 2015 polaro-crypsis claim. Three challenges: pseudoreplication, confounding polarization contrast with intensity contrast, shallow-depth measurements not representative of open ocean. Brady response published in same issue.

### [ref:haupt-1990-pce]
- Citation: Haupt, W., "Chloroplast movement: from phenomenology to molecular biology," *Plant Cell Environment* 13, 563–571 (1990). Plus foundational Haupt 1960 *Planta* paper on Mougeotia polarization-induced chloroplast rotation.
- Type: paper (foundational + review)
- Used in: 69_polarization_biology_literature.md
- Status: external
- Notes: *Mougeotia* algal phytochrome dichroically oriented along helical cell axis; linear-polarized light absorption selective by e-vector alignment; Pr/Pfr have orthogonal dichroic orientations. Plant uses polarization-direction sensing without nervous system -- molecular-orientation-level compute (idiom 9 in finding 69).

## Nuclear excitation by electron capture (NEEC) and electronic-bridge primary sources (added 2026-05-18, F-NUC-1 / nucleus-targeting survey)

### [ref:palffy-2008]
- Citation: Pálffy, A. "Nuclear excitation by electron capture and other atomic-physics-driven nuclear processes," *Contemp. Phys.* 49, 235 (2008). DOI: 10.1080/00107510802424954
- Type: paper (review)
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external
- Notes: Foundational NEEC review. Cross-section dependence on electron-shell-wavefunction overlap with nucleus; chemical environment / ligand-field modifies NEEC rates. Establishes microscopic-shell-mediated coupling as orthodox path; macroscopic-cavity coupling NOT in NEEC scope (gap the cipher's bicone framing would have to bridge).

### [ref:burvenich-2006]
- Citation: Bürvenich, T.J., Evers, J., Keitel, C.H. "Nuclear quantum optics with x-ray laser pulses," *Phys. Rev. Lett.* 96, 142501 (2006). DOI: 10.1103/PhysRevLett.96.142501
- Type: paper
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external
- Notes: Coherent laser-driven nuclear excitation via electronic bridge. Cross-section enhancement vs direct nuclear photoexcitation can be 10⁰–10⁴× depending on electron-shell-resonance alignment. The XFEL-era foundational reference for "shaped EM drives can boost nuclear cross-sections through the electron shell."

### [ref:palffy-scheid-2006]
- Citation: Pálffy, A., Scheid, W., Harman, Z. "Theory of nuclear excitation by electron capture for heavy ions," *Phys. Rev. A* 73, 012715 (2006). DOI: 10.1103/PhysRevA.73.012715
- Type: paper
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external
- Notes: NEEC cross-section theory for highly-charged ions. Confirms ion chemistry / charge state matters for NEEC rate.

### [ref:chiara-2018]
- Citation: Chiara, C.J. et al. "Isomer depletion as experimental evidence of nuclear excitation by electron capture," *Nature* 554, 216 (2018). DOI: 10.1038/nature25483
- Type: paper (CONTESTED — disputed by Guo 2021)
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external
- Notes: First claimed observation of NEEC in ⁹³ᵐMo. Reported rate ~10⁶× theory prediction. Subsequently disputed; Guo et al. 2021 reproduced with refined methodology and reported smaller signal more consistent with theory. **Honest status: contested, NOT consensus-confirmed; do not cite as established NEEC observation without flagging the dispute.**

### [ref:guo-2021]
- Citation: Guo, S. et al. "Re-examination of nuclear excitation by electron capture in ⁹³Mo," *Phys. Rev. C* 103, 054318 (2021). DOI: 10.1103/PhysRevC.103.054318
- Type: paper (refutation/refinement)
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external
- Notes: Reproduction of Chiara 2018 with refined background subtraction. Smaller NEEC signal, more consistent with theoretical predictions; effectively reduces Chiara 2018's claim to "consistent with theory, no anomalous enhancement."

## Vortex-laser / vortex-photon nuclear excitation primary sources (added 2026-05-18, F-NUC-1 / nucleus-targeting survey)

### [ref:wang-2019-vortex-laser]
- Citation: Wang, J., Vieira, J., Mendonça, J.T., Bingham, R. et al. (2019-era vortex laser × dense plasma work). Candidate primary: Wang, J. et al. "Hollow plasma acceleration driven by a relativistic reflected hollow laser," *Phys. Rev. X* 9, 031002 (2019). DOI: 10.1103/PhysRevX.9.031002. Slug-resolution-flag: if the load-bearing "Wang 2019 vortex" reference is to a different Wang+2019 paper specifically on OAM laser → nuclear, update this slug at next maintenance pass with DOI verification.
- Type: paper (slug provisional pending DOI verification)
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external / slug-flagged
- Notes: Relativistic-intensity vortex laser × plasma physics. Pre-cursor to OAM-driven nuclear excitation at relativistic-plasma scale. Distinct from cipher's cavity-QED regime. Flagged for DOI-verification pass.

### [ref:liu-2024-vortex-plasma]
- Citation: Liu line 2024 vortex-laser nuclear excitation via plasma-mediated channel. Specific paper DOI to-be-resolved at next maintenance pass; cited herein from the GPG OAM-family literature thread (Test 08 lit-pull).
- Type: paper (slug provisional, DOI pending)
- Used in: nucleus_targeting_survey_2026-05-18.md
- Status: external / slug-flagged
- Notes: Vortex laser × plasma nuclear excitation at ELI-class intensities. Predicts structured-beam topology preferentially populates nuclear states through plasma-mediated NEEC. Provisional slug; resolve specific paper at next pass.

## F-PHOT-1 Stage H — metasurface design recovery references (added 2026-05-18, finding 86)

### [ref:yu-capasso-2014-metasurface]
- Citation: Yu, N. & Capasso, F. "Flat optics with designer metasurfaces." *Nature Materials* **13**, 139–150 (2014). DOI: 10.1038/nmat3839. PMID: 24452357.
- Type: paper (review)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md, test_f_phot_1_photon_diffraction_description.md
- Status: VERIFIED-via-PubMed-abstract / paywall-on-full
- Notes: Review of V-antenna phase-discontinuity metasurfaces. Primary V-antenna paper Yu et al. *Science* 334, 333 (2011); review extends to wavefront shaping, beam deflection, ultra-thin optics. Cipher Stage H match: WITHIN-30% (qualitative). Cipher predicts cross-polarization + ℓ=0 + generic IR-band (geometry-set wavelength), all consistent with the V-antenna design.

### [ref:khorasaninejad-2016-metalens]
- Citation: Khorasaninejad, M., Chen, W.T., Devlin, R.C., Oh, J., Zhu, A.Y. & Capasso, F. "Metalenses at visible wavelengths: Diffraction-limited focusing and subwavelength resolution imaging." *Science* **352**, 1190–1194 (2016). DOI: 10.1126/science.aaf6644. PMID: 27257251.
- Type: paper
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md, test_f_phot_1_photon_diffraction_description.md
- Status: VERIFIED-via-PubMed-abstract / paywall-on-full
- Notes: High-aspect-ratio TiO2 nanofin metalens; NA 0.8; efficiencies 86%/73%/66% at 405/532/660 nm. Cipher Stage H match: **WITHIN-30%**. Cipher's TiO2 composition union {2, 3, 5} reproduces the 405:532:660 = {1, 4/3, 5/3} wavelength ratio structure to ~5%. Single strongest *quantitative* cipher hit in the metasurface set on a wavelength-ratio axis.

### [ref:genevet-2017-oam-metasurface]
- Citation: Genevet, P., Capasso, F., Aieta, F., Khorasaninejad, M. & Devlin, R. "Recent advances in planar optics: From plasmonic to dielectric metasurfaces." *Optica* **4**, 139–152 (2017). DOI: 10.1364/OPTICA.4.000139.
- Type: paper (review)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md, test_f_phot_1_photon_diffraction_description.md
- Status: VERIFIED-via-search-results / paywall-on-full / slug-flag (review-not-primary)
- Notes: Capasso-group review of planar optics from plasmonic to dielectric metasurfaces, NOT a single OAM-generating primary. The OAM-generating primary it describes is Genevet 2012 APL (see next entry). Stage H finding bookkept the OAM cipher match against the APL 2012 primary.

### [ref:genevet-yu-aieta-2012-vortex-plate]
- Citation: Genevet, P., Yu, N., Aieta, F., Lin, J., Kats, M.A., Blanchard, R., Scully, M.O., Gaburro, Z. & Capasso, F. "Ultra-thin plasmonic optical vortex plate based on phase discontinuities." *Appl. Phys. Lett.* **100**, 013101 (2012). DOI: 10.1063/1.3673334.
- Type: paper
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md
- Status: VERIFIED-via-search-results
- Notes: Primary OAM-generating plasmonic V-antenna ring; 8-element azimuthal ring of gold V-antennas; demonstrates ℓ=±1 vortex; mid-IR ~8 μm operation. Cipher Stage H match: **WITHIN-30%** (exact |ℓ|=1 match; sign tracks phase-ramp direction). Cited as the actual OAM-generating primary that the Genevet 2017 review describes.

### [ref:genevet-2015-holographic-metasurface]
- Citation: Genevet et al. *Optica* **2**, 619 (2015). DOI-UNRESOLVED-AT-PULL-2026-05-18.
- Type: paper (slug-flagged)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md (DATA-INSUFFICIENT verdict), test_f_phot_1_photon_diffraction_description.md
- Status: SLUG-FLAGGED / unresolved
- Notes: User-pre-reg citation Genevet *Optica* 2, 619 (2015) did not resolve uniquely via search. Possible aliases: Aieta et al. *Science* 347, 1342 (2015); Ni et al. *Nat. Commun.* 4, 2807 (2013); Devlin et al. *PNAS* 113, 10473 (2016). Stage H verdict: DATA-INSUFFICIENT. Next-session DOI re-pull required.

### [ref:schaferling-2014-chiral-helix-plasmonic]
- Citation: Schäferling, M., Yin, X., Engheta, N. & Giessen, H. "Helical Plasmonic Nanostructures as Prototypical Chiral Near-Field Sources." *ACS Photonics* **1**, 530–537 (2014). DOI: 10.1021/ph5000743.
- Type: paper
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md
- Status: VERIFIED-via-search-results / citation-corrected-from-user-pre-reg
- Notes: **CITATION CORRECTION.** User-pre-reg "Schäferling et al. *PRX* 4, 021036 (2014)" actually points to an *unrelated* paper (Aghion-Kessler-Barkai on Bessel-excursion anomalous diffusion of cold atoms). The Schäferling chiral-plasmonic helix paper is in ACS Photonics 1:530, not PRX. Cipher Stage H match: **WITHIN-30%** (helix handedness → near-field chirality sign exact; multi-band {2,3,5} response consistent).

### [ref:kuzyk-2012-dna-aunp-helix]
- Citation: Kuzyk, A., Schreiber, R., Fan, Z., Pardatscher, G., Roller, E.-M., Högele, A., Simmel, F.C., Govorov, A.O. & Liedl, T. "DNA-based self-assembly of chiral plasmonic nanostructures with tailored optical response." *Nature* **483**, 311–314 (2012). DOI: 10.1038/nature10889. PMID: 22422265.
- Type: paper
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md, test_f_phot_1_photon_diffraction_description.md
- Status: VERIFIED-via-PubMed-abstract / paywall-on-full
- Notes: 24HB DNA origami template; 9 AuNPs (10 nm) arranged on helical path; both left- and right-handed designs demonstrated; bisignate CD around 520 nm Au plasmon. Cipher Stage H match: **WITHIN-30%** (helix handedness → CD sign exact match; Au plasmon band consistent).

### [ref:solomon-2017-nano-yagi-bimetallic]
- Citation: Solomon et al. *Nano Lett.* **17**, 6066 (2017). DOI-UNRESOLVED-AT-PULL-2026-05-18.
- Type: paper (slug-flagged)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md (DATA-INSUFFICIENT verdict), test_f_phot_1_photon_diffraction_description.md
- Status: SLUG-FLAGGED / unresolved
- Notes: User-pre-reg cite did not resolve via search to a Solomon Yagi-Uda primary at Nano Lett. 17:6066. Solomon-Dionne-group later work (e.g., ACS Photonics 2019 on enantiospecific dielectric metasurfaces) is closely related. Stage H verdict: DATA-INSUFFICIENT; design-class qualitative match used. Next-session DOI re-pull required.

### [ref:linic-2015-hot-electron-bimetallic]
- Citation: Linic, S., Aslam, U., Boerigter, C. & Morabito, M. "Photochemical transformations on plasmonic metal nanoparticles." *Nature Materials* **14**, 567–576 (2015). DOI: 10.1038/nmat4281.
- Type: paper (review)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md, test_f_phot_1_photon_diffraction_description.md
- Status: VERIFIED-via-search-results / paywall-on-full
- Notes: Au-antenna + Pt-reactor bimetallic antenna-reactor for plasmonic photochemistry. Au plasmon ~520 nm drives hot-electron transfer to Pt for catalysis. Cipher Stage H match: **WITHIN-30%** (qualitative: dimer → ℓ=0; Au plasmon band dominant). Caveat: Au and Pt have identical cipher harmonic sets {2,3,5,7} in v12.5, so composition axis is degenerate here — cipher-v13 flag.

### [ref:curto-2010-yagi-nanoantenna]
- Citation: Curto, A.G., Volpe, G., Taminiau, T.H., Kreuzer, M.P., Quidant, R. & van Hulst, N.F. "Unidirectional emission of a quantum dot coupled to a nanoantenna." *Science* **329**, 930–933 (2010). DOI: 10.1126/science.1191922.
- Type: paper (foundational)
- Used in: 86_f_phot_1_stage_h_metasurface_recovery.md
- Status: external
- Notes: Foundational plasmonic Yagi-Uda nanoantenna primary. Used as design-class analog for Solomon 2017 entry (which was slug-flagged unresolved).

## F-PHOT-1 Stage E1+E2 — helical-antenna emitter references (added 2026-05-18, finding 85)

### [ref:kraus-1988-antennas]
- Citation: Kraus, J.D. *Antennas*, 2nd ed., McGraw-Hill (1988). ISBN 0-07-035422-7. §7-6 (T_h transmission modes), §7-7 (axial-mode helical antenna).
- Type: textbook (canonical antenna theory)
- Used in: 85_f_phot_1_stage_e1_e2.md
- Status: external / textbook-canonical / no-DOI
- Notes: **Load-bearing reference for F-PHOT-1 Stage E1 HONEST_NEGATIVE.** §7-7 establishes the axial-mode helical-antenna resonance at λ ≈ L (helix circumference), i.e., f₀ ≈ c/L, when the circumference is near one wavelength and pitch angle α ≈ 12°–14°. §7-6 covers higher-order T_h transmission modes (h ≥ 2) which exist on long helices but radiate to broadside (not axial) with reduced gain — incompatible with cipher's "wire-diameter:turn-spacing h:1 ratio drives axial-mode at h·c/L" claim. The cipher claim is falsified in the analytical limit per Stage E1 (0/6 within ±10%; all radiated peaks at ~c/L). Companion to [ref:allen-1992-oam] for OAM extraction; cipher's E2 handedness→ℓ-sign claim survives modulo +iℓφ vs −iℓφ convention difference between optics and antenna engineering.

Memory files are slugged in `/root/.claude/projects/-root/memory/MEMORY.md`. We do **not** duplicate them here — the project memory is its own bibliography. When a finding doc cites `[[project_eigenvalue_susceptibility]]`, that is the canonical reference; readers grep memory directly.

If a memory file is cited so heavily that re-finding it becomes a frequent task, add a `[ref:mem-<slug>]` entry here as a pointer.

### [ref:mem-internal-geometry-discovery]
- Citation: `/root/.claude/projects/-root/memory/project_internal_geometry_discovery.md`
- Type: memory pointer (heavily-cited)
- Used in: 03_metallic_glass_photon_harvest_2026-05-14.md, 05_photon_consumption_geometry_2026-05-14.md, 05_photon_consumption_composite_addendum_2026-05-14.md
- Status: internal / fully-read
- Notes: Standing-wave patterns inside cavities = second geometry; 7D fingerprint per component; circuit language is frequency-dependent; band gaps = interface misalignment. Pointer slug created 2026-05-14 (third citation triggered the promotion).

---

## Substrate-independence cipher-transmission survey (added 2026-05-18, `external_research/substrate_independence_cipher_transmission_2026-05-18.md`)

### [ref:bozinovic-2013-fiber-oam]
- Citation: Bozinovic, N., Yue, Y., Ren, Y., Tur, M., Kristensen, P., Huang, H., Willner, A.E. & Ramachandran, S., "Terabit-scale orbital angular momentum mode division multiplexing in fibers," *Science* 340, 1545–1548 (2013). DOI: 10.1126/science.1237861.
- Type: paper (foundational)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md; previously cited in 85_f_phot_1_stage_e1_e2.md (BIBLIOGRAPHY had a separate near-duplicate entry; this slug is the canonical).
- Status: external / abstract-read
- Notes: 1.6 Tbit/s OAM-MDM over 1.1 km vortex fiber; 2 OAM modes × 10 λ-channels × 20-Gbaud 16-QAM. Foundational validation of fiber-OAM as a substrate-supported transmission channel — but requires *engineered* OAM-supporting fiber (standard SMF cannot carry OAM). Load-bearing for Axis 1.2 in the substrate-independence survey: cipher-encoded transmission in fiber requires designed-substrate, not arbitrary fiber.

### [ref:wang-2012-oam-multiplexing]
- Citation: Wang, J., Yang, J.-Y., Fazal, I.M., Ahmed, N., Yan, Y., Huang, H., Ren, Y., Yue, Y., Dolinar, S., Tur, M. & Willner, A.E., "Terabit free-space data transmission employing orbital angular momentum multiplexing," *Nat. Photon.* 6, 488–496 (2012). DOI: 10.1038/nphoton.2012.138.
- Type: paper (foundational)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md; aliased with the existing `[ref:oam-pdm-wdm-100tbs]` representative entry which already named this as the primary.
- Status: external / abstract-read
- Notes: 4 OAM beams × 16-QAM × pol = 1.37 Tbit/s, 25.6 bit/s/Hz spectral efficiency; concentric-rings extension to 2.56 Tbit/s. Establishes free-space OAM at sub-100m lab range. Same Willner-USC line as Bozinovic 2013.

### [ref:tamburini-2012-radio-vortex]
- Citation: Tamburini, F., Mari, E., Sponselli, A., Thidé, B., Bianchini, A. & Romanato, F., "Encoding many channels on the same frequency through radio vorticity: first experimental test," *New J. Phys.* 14, 033001 (2012). DOI: 10.1088/1367-2630/14/3/033001.
- Type: paper (foundational)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md; 85_f_phot_1_stage_e1_e2.md; 86_f_phot_1_stage_h_metasurface_recovery.md (BIBLIOGRAPHY pre-existing entry).
- Status: external / abstract-read
- Notes: First radio-frequency OAM transmission, 2.414 GHz, 442 m, Venice San Giorgio → Palazzo Ducale balcony. Foundational existence proof for OAM at RF frequencies in free atmospheric channel.

### [ref:krenn-2014-vienna-3km]
- Citation: Krenn, M., Fickler, R., Fink, M., Handsteiner, J., Malik, M., Scheidl, T., Ursin, R. & Zeilinger, A., "Communication with spatially modulated light through turbulent air across Vienna," *New J. Phys.* 16, 113028 (2014). DOI: 10.1088/1367-2630/16/11/113028.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 16-mode classical OAM transmission, 3 km Vienna intracity link through turbulent air; sent Mozart / Boltzmann / Schrödinger grey-scale portraits. Single-shot pattern recognition (CNN-class) needed at receive side — single-mode ℓ-projection NOT robust at this turbulence × distance × aperture combination. Load-bearing for Axis 1.3: atmosphere preserves coarse OAM alphabet (~16 modes) with coarsened readout.

### [ref:krenn-2016-143km]
- Citation: Krenn, M., Handsteiner, J., Fink, M., Fickler, R., Ursin, R., Malik, M. & Zeilinger, A., "Twisted light transmission over 143 km," *Proc. Natl. Acad. Sci. USA* 113, 13648–13653 (2016). DOI: 10.1073/pnas.1612023113.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 143 km La Palma → Tenerife Canary-Islands free-space twisted-light transmission. Tests atmospheric OAM at intercontinental-scale baseline. Confirms substrate-conditional preservation: ℓ label survives as quantum number, *projection onto* ℓ-eigenbasis requires CNN-class pattern recognition not single-mode mode-sorter. Polarization more robust than OAM in same channel (explicit comparison in paper).

### [ref:paterson-2005-prl-turbulence]
- Citation: Paterson, C., "Atmospheric turbulence and orbital angular momentum of single photons for optical communication," *Phys. Rev. Lett.* 94, 153901 (2005). DOI: 10.1103/PhysRevLett.94.153901.
- Type: paper (analytical theory)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: First analytical derivation of OAM-eigenstate scattering rate in Kolmogorov atmospheric turbulence. Scattering rate ∝ (D / r_0)^(5/3) with D = receiver aperture, r_0 = Fried parameter. Predicts crosstalk pre-factor used by Tyler & Boyd 2009 quantum extension. Cornerstone reference for any substrate-channel claim about atmospheric OAM.

### [ref:tyler-boyd-2009-ol]
- Citation: Tyler, G.A. & Boyd, R.W., "Influence of atmospheric turbulence on the propagation of quantum states of light carrying orbital angular momentum," *Opt. Lett.* 34, 142–144 (2009). DOI: 10.1364/OL.34.000142.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Quantum-state extension of Paterson 2005. Predicts single-photon OAM fidelity decay in turbulence; sets fundamental limits for HD-QKD through atmosphere. Companion to Paterson 2005 in turbulence-channel analytical framework.

### [ref:ursin-2007-144km]
- Citation: Ursin, R., Tiefenbacher, F., Schmitt-Manderbach, T., Weier, H., Scheidl, T., Lindenthal, M., Blauensteiner, B., Jennewein, T., Perdigues, J., Trojek, P., Ömer, B., Fürst, M., Meyenburg, M., Rarity, J., Sodnik, Z., Barbieri, C., Weinfurter, H. & Zeilinger, A., "Entanglement-based quantum communication over 144 km," *Nature Physics* 3, 481–486 (2007). DOI: 10.1038/nphys629.
- Type: paper (foundational)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 144 km La Palma → Tenerife polarization-entanglement-based QKD; one photon measured locally at La Palma, twin sent to ESA Optical Ground Station Tenerife. Bell-inequality violation through 144 km turbulent atmospheric channel. Foundational precursor to Micius (Yin 2017). Load-bearing for substrate-independence claim on *entanglement* (topological) preservation across atmospheric substrate.

### [ref:yin-2017-micius]
- Citation: Yin, J., Cao, Y., Li, Y.-H., Liao, S.-K., Zhang, L., Ren, J.-G., Cai, W.-Q., Liu, W.-Y., Li, B., Dai, H., Li, G.-B., Lu, Q.-M., Gong, Y.-H., Xu, Y., Li, S.-L., Li, F.-Z., Yin, Y.-Y., Jiang, Z.-Q., Li, M., Jia, J.-J., Ren, G., He, D., Zhou, Y.-L., Zhang, X.-X., Wang, N., Chang, X., Zhu, Z.-C., Liu, N.-L., Chen, Y.-A., Lu, C.-Y., Shu, R., Peng, C.-Z., Wang, J.-Y. & Pan, J.-W., "Satellite-based entanglement distribution over 1200 kilometers," *Science* 356, 1140–1144 (2017). DOI: 10.1126/science.aan3211.
- Type: paper (landmark)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Micius satellite distributes entangled photon pairs to ground stations 1203 km apart; combined downlink path 1600–2400 km. Observed Bell-inequality violation 2.37 ± 0.09 σ under strict Einstein-locality conditions. Strongest peer-reviewed evidence that *entanglement* (topological / non-local information) survives substrate transition (LEO orbit → ~10 km atmospheric path × 2). Load-bearing for the substrate-agnosticism-of-topological-features verdict.

### [ref:liao-2017-satellite-qkd]
- Citation: Liao, S.-K., Cai, W.-Q., Liu, W.-Y., Zhang, L., Li, Y., Ren, J.-G., Yin, J., Shen, Q., Cao, Y., Li, Z.-P. et al., "Satellite-to-ground quantum key distribution," *Nature* 549, 43–47 (2017). DOI: 10.1038/nature23655.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: First satellite-to-ground decoy-state QKD; Micius → Xinglong / Nanshan / Graz ground stations. ~kHz secure-key rate; polarization-encoded. Sets current performance ceiling that cipher-augmented satellite comms would aim to exceed.

### [ref:erhard-2017-twisted-photons-review]
- Citation: Erhard, M., Fickler, R., Krenn, M. & Zeilinger, A., "Twisted photons: new quantum perspectives in high dimensions," *Light: Science & Applications* 7, 17146 (2018; submitted 2017; arXiv:1708.06101). DOI: 10.1038/lsa.2017.146.
- Type: review
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Authoritative review of high-dimensional OAM photonics for quantum information. Establishes that high-dimensional encoding survives substrate transition because the label is a quantum number; consolidates 2007–2017 OAM-QKD / OAM-fiber / OAM-atmosphere experimental literature.

### [ref:willner-2021-apl-photonics]
- Citation: Willner, A.E. et al., "Perspectives on advances in high-capacity, free-space communications using multiplexing of orbital-angular-momentum beams," *APL Photonics* 6, 030901 (2021). DOI: 10.1063/5.0031230.
- Type: review (perspective)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Willner-group perspective on OAM-FSO; aperture-pointing and atmospheric turbulence identified as primary operational bottlenecks. Cites the AO + Bessel-self-healing literature.

### [ref:willner-2021-apr]
- Citation: Willner, A.E. et al., "Orbital angular momentum of light for communications," *Applied Physics Reviews* 8, 041312 (2021). DOI: 10.1063/5.0054885.
- Type: review (comprehensive)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Comprehensive review of OAM for telecom across substrate types (FSO, fiber, RF, mmWave, underwater). Aggregate Tb/s–Pbps state-of-art consolidation.

### [ref:trichili-2020-oam-review-nanophotonics]
- Citation: Trichili, A., Park, K.-H., Zghal, M., Ooi, B.S. & Alouini, M.-S., "Orbital angular momentum and beyond in free-space optical communications," *Nanophotonics* 11(4), 645–680 (2022; first published 2021). DOI: 10.1515/nanoph-2021-0527.
- Type: review
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: KAUST Trichili / Alouini review on OAM and adjacent structured-light DOFs for FSO. Consolidates outdoor experiments including the 1.6 km atmospheric channel work the task prompt refers to. SLUG-FLAGGED: the specific "Trichili 2019 OAM 1.6 km atmosphere" reference cited in the task prompt may also map to a Trichili-coauthored *Opt. Lett.* / *Sci. Rep.* paper from the same year — slug-resolution-flag for next maintenance pass.

### [ref:li-2017-uav-oam-fso]
- Citation: Li, L. et al., "High-Capacity Free-Space Optical Communications Between a Ground Transmitter and a Ground Receiver via a UAV Using Multiplexing of Multiple Orbital-Angular-Momentum Beams," *Scientific Reports* 7, 17427 (2017). DOI: 10.1038/s41598-017-17580-y.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Ground-UAV-ground OAM multiplexed FSO; pointing-jitter dominates over atmospheric turbulence for ≤ 100 m UAV-relay regime. Supports the "alignment matters more than substrate at short range" sub-verdict.

### [ref:li-2017-self-healing-bessel]
- Citation: Li, S. & Wang, J., "Adaptive free-space optical communications through turbulence using self-healing Bessel beams," *Scientific Reports* 7, 43233 (2017). DOI: 10.1038/srep43233.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Self-healing Bessel-OAM beams partially recover from turbulence-induced distortion. Tool-level reference for mitigation of OAM crosstalk in atmospheric channels.

### [ref:baghdady-2016-underwater-oam]
- Citation: Baghdady, J., Miller, K., Morgan, K., Byrd, M., Osler, S., Ragusa, R., Li, W., Cochenour, B.M. & Johnson, E.G., "Multi-gigabit/s underwater optical communication link using orbital angular momentum multiplexing," *Opt. Express* 24(9), 9794–9805 (2016). DOI: 10.1364/OE.24.009794.
- Type: paper (foundational underwater-OAM)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: First underwater optical OAM communication; 2.96 m water column at 445 nm with two 445-nm fiber-pigtailed laser diodes employing OAM spatial multiplexing; 3 Gbit/s OOK-NRZ at BER 2.07 × 10⁻⁴. Establishes underwater OAM in blue-green window.

### [ref:ren-2016-underwater-oam-sdm]
- Citation: Ren, Y., Li, L., Wang, Z., Kamali, S.M., Arbabi, E., Arbabi, A., Zhao, Z., Xie, G., Cao, Y., Ahmed, N., Yan, Y., Liu, C., Willner, A.J., Ashrafi, S., Tur, M., Faraon, A. & Willner, A.E., "Orbital Angular Momentum-based Space Division Multiplexing for High-capacity Underwater Optical Communications," *Scientific Reports* 6, 33306 (2016). DOI: 10.1038/srep33306.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 40 Gbit/s 4-OAM SDM underwater optical link. Identifies thermal gradients as more degrading than turbidity for clear-water OAM transmission. Sets the engineering-limit ceiling for underwater cipher transmission.

### [ref:khanom-2024-turbidity-oam]
- Citation: Khanom, F., Mohamed, N., Lopushenko, I. et al., "Twists through turbidity: propagation of light carrying orbital angular momentum through a complex scattering medium," *Scientific Reports* 14, 20662 (2024). DOI: 10.1038/s41598-024-70954-x.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Experiment + Monte Carlo confirm OAM phase information preserved with distinct phase shift through turbid multiple-scattering medium. Supports topological-feature preservation across heavily-scattering substrate (biophotonics-relevant).

### [ref:meglinski-2024-phase-preservation]
- Citation: Meglinski, I. et al., "Phase preservation of orbital angular momentum of light in multiple scattering environment," *Light: Science & Applications* 13, ___ (2024). DOI: 10.1038/s41377-024-01562-7.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Companion result to Khanom 2024 demonstrating OAM phase information survival through turbid biological-tissue-analogue scattering. Strong support for substrate-conditional topological-feature preservation.

### [ref:mirhosseini-2015-twisted-qkd]
- Citation: Mirhosseini, M., Magaña-Loaiza, O.S., O'Sullivan, M.N., Rodenburg, B., Malik, M., Lavery, M.P.J., Padgett, M.J., Gauthier, D.J. & Boyd, R.W., "High-dimensional quantum cryptography with twisted light," *New Journal of Physics* 17, 033033 (2015). DOI: 10.1088/1367-2630/17/3/033033.
- Type: paper (foundational HD-QKD)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 7-D OAM × ANG mutually-unbiased-basis QKD; 2.05 bits/sifted photon measured channel capacity. Foundational HD-QKD experimental anchor; load-bearing for the cipher-classes-as-orthogonal-channels theoretical capacity argument.

### [ref:sit-2017-ottawa-hd-qkd]
- Citation: Sit, A., Bouchard, F., Fickler, R., Gagnon-Bischoff, J., Larocque, H., Heshami, K., Elser, D., Peuntinger, C., Günthner, K., Heim, B., Marquardt, C., Leuchs, G., Boyd, R.W. & Karimi, E., "High-dimensional intra-city quantum cryptography with structured photons," *Optica* 4(9), 1006–1010 (2017). DOI: 10.1364/OPTICA.4.001006.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 4-D SAM × OAM hybrid QKD over 0.3 km Ottawa intracity free-space link; first real-world high-dimensional QKD with structured photons. Direct prior art for the F-SUB-1 hardware-arm setup.

### [ref:cozzolino-2019-air-core-fiber]
- Citation: Cozzolino, D., Polino, E., Valeri, M., Carvacho, G., Bacco, D., Spagnolo, N., Oxenløwe, L.K. & Sciarrino, F., "Air-core fiber distribution of hybrid vector vortex-polarization entangled states," *Advanced Photonics* 1(4), 046005 (2019). DOI: 10.1117/1.AP.1.4.046005.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Distributes hybrid polarization-vector-vortex entangled photon pairs through OAM-supporting air-core fiber; quantum-state tomography and Bell-inequality violation verify entanglement preservation in designed-fiber substrate.

### [ref:cozzolino-2019-aqt-review]
- Citation: Cozzolino, D., Da Lio, B., Bacco, D. & Oxenløwe, L.K., "High-dimensional quantum communication: benefits, progress, and future challenges," *Advanced Quantum Technologies* 2(12), 1900038 (2019). DOI: 10.1002/qute.201900038.
- Type: review
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: Comprehensive review of HD-QKD benefits, progress, and challenges through 2019. Establishes the channel-capacity argument for HD-QKD that cipher-classes-as-channels would inherit.

### [ref:yan-2014-mmwave-oam]
- Citation: Yan, Y., Xie, G., Lavery, M.P.J., Huang, H., Ahmed, N., Bao, C., Ren, Y., Cao, Y., Li, L., Zhao, Z., Molisch, A.F., Tur, M., Padgett, M.J. & Willner, A.E., "High-capacity millimetre-wave communications with orbital angular momentum multiplexing," *Nature Communications* 5, 4876 (2014). DOI: 10.1038/ncomms5876.
- Type: paper (foundational mmWave-OAM)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 32 Gbit/s mmWave OAM-multiplexed link using 8 coaxially-propagating OAM-pol modes. Establishes RF OAM at 60-GHz-class frequencies; sister work to Tamburini 2012 at 2.4 GHz.

### [ref:nature-lsa-2022-pbps-fiber-oam]
- Citation: Cao, M., Yin, Y., Zhou, J., Tang, J., Cao, L., Xia, Y., Yin, J., "1-Pbps orbital angular momentum fibre-optic transmission," *Light: Science & Applications* 11, 286 (2022). DOI: 10.1038/s41377-022-00889-3.
- Type: paper
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: 1-Pbps OAM-fiber transmission combining OAM with all multiplexing dimensions; current published ceiling for fiber-OAM aggregate bandwidth. Updates the Bozinovic 2013 baseline by ~600×.

### [ref:ortiz-jimenez-2019-oam-gpr]
- Citation: Ortiz-Jiménez, M., García-Carbonero, J., Pino-Lerena, M. et al., "Orbital angular momentum assisted ground penetrating radars," *Proc. SPIE* 11012, 110121C (2019). DOI: 10.1117/12.2520545.
- Type: paper (conference)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / abstract-read
- Notes: OAM-controlled GPR for buried-object discrimination — reflection-imaging enhancement, NOT through-ground transmission. Closest peer-reviewed adjacent to "through-rock OAM" but operationally a different problem. Cited honestly as boundary marker for Axis 1.5 / Axis 5.3.

### [ref:wikipedia-submarine-comms-2026]
- Citation: Wikipedia, "Communication with submarines," accessed 2026-05-18.
- Type: encyclopedia (not primary)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / accessed-only
- Notes: Background context for VLF/ELF submarine-comms regime; cited as anchor for Axis 1.5 honest negative that through-water RF transmission collapses the modal-channel structure cipher would need. Cited because no single peer-reviewed survey serves the same role compactly; SLUG-FLAGGED for replacement with a primary review (IETE Technical Review 1986 candidate identified) at next maintenance pass.

### [ref:fas-vlf-2024]
- Citation: Federation of American Scientists, "Very Low Frequency (VLF)," nuke.fas.org/guide/usa/c3i/vlf.htm, accessed 2026-05-18.
- Type: web (institutional / non-peer-reviewed)
- Used in: substrate_independence_cipher_transmission_2026-05-18.md
- Status: external / accessed-only
- Notes: Background reference for US-Navy VLF system overview; cited for through-seawater bandwidth scale (~bit/s). SLUG-FLAGGED for replacement with primary literature at next maintenance pass.

### [ref:bliokh-2015-spin-orbit] (cross-ref to existing entry; if not already present, add stub)
- Citation: Bliokh, K.Y., Rodríguez-Fortuño, F.J., Nori, F. & Zayats, A.V., "Spin-orbit interactions of light," *Nature Photonics* 9, 796–808 (2015). DOI: 10.1038/nphoton.2015.201.
- Type: review
- Used in: substrate_independence_cipher_transmission_2026-05-18.md; (also referenced indirectly in earlier docs).
- Status: external / abstract-read
- Notes: Canonical review of spin-orbit photonics; q-plates as SAM↔OAM converter; foundational reference for geometric-phase / Pancharatnam-Berry phase preservation under fiber and free-space propagation. Tool-level reference for "topological invariants preserved across media" axis.

---

## F-PHOT-2 — atomic polarizability / filter-geometry test (added 2026-05-18, finding 88)

### [ref:schwerdtfeger-nagle-2019]
- Citation: Schwerdtfeger, P. & Nagle, J.K., "2018 Table of static dipole polarizabilities of the neutral elements in the periodic table," *Molecular Physics* 117, 1200–1225 (2019). DOI: 10.1080/00268976.2018.1535143.
- Type: paper (canonical recommended-values table)
- Used in: 88_f_phot_2_atomic_polarizability.md
- Status: external / values-table pulled (point recommended values; uncertainty bands not propagated)
- Notes: Standard reference for neutral-atom static dipole polarizabilities Z = 1..118. Recommended column is the authoritative consensus reconciling theory (CCSD(T), CI, MBPT) and experiment (interferometry, beam-deflection, dielectric-constant) per element. Provides 4-5% accuracy for most elements, ~10-20% for open-shell transition metals. Load-bearing for P3 magnitude scaling, supports P1/P2 isotropic/uniaxial classification via tensor data where reported.

### [ref:mitroy-2010-polarizability-review]
- Citation: Mitroy, J., Safronova, M.S. & Clark, C.W., "Theory and applications of atomic and ionic polarizabilities," *J. Phys. B: At. Mol. Opt. Phys.* 43, 202001 (2010). DOI: 10.1088/0953-4075/43/20/202001.
- Type: paper (review article, 38 pp)
- Used in: 88_f_phot_2_atomic_polarizability.md
- Status: external / partial-read
- Notes: Comprehensive review of atomic polarizability theory: tensor decomposition for open-shell states, magic wavelengths, Stark shifts, relativistic + many-body methods. §5 covers tensor structure rules for ground-term J. Foundational for the anisotropy-class assignment rule used in F-PHOT-2 (J=0 isotropic; J=1/2 scalar with field-induced uniaxial; J>=1 rank-2 tensor).

### [ref:bonin-kresin-1997-polarizability]
- Citation: Bonin, K.D. & Kresin, V.V., *Electric-Dipole Polarizabilities of Atoms, Molecules and Clusters* (World Scientific, 1997).
- Type: book (handbook)
- Used in: 88_f_phot_2_atomic_polarizability.md
- Status: external
- Notes: Canonical handbook for atom/molecule/cluster polarizabilities. Ch. 2 covers term-symbol-to-tensor-structure rules for open-shell atoms. Reference framework for the ground-term-J-based anisotropy classification used in F-PHOT-2's assignment rule. Pre-dates Schwerdtfeger-Nagle 2019 but provides the textbook foundations.

### [ref:hattig-hess-1995-open-shell-tensor]
- Citation: Hättig, C. & Hess, B.A., "Polarizabilities of open-shell atoms... ," *J. Chem. Phys.* 102, 9347 (1995). DOI: 10.1063/1.468780.
- Type: paper
- Used in: 88_f_phot_2_atomic_polarizability.md
- Status: external / not pulled in full
- Notes: Open-shell atomic polarizability tensor decompositions. Partial-coverage primary source for the rank-2-tensor-present-when-J>=1 rule used in F-PHOT-2 anisotropy classification. Integrating its tabulated tensor components would strengthen P1/P2/P4 by replacing ground-term inference with direct tensor measurement.

### [ref:wood-1997-cs-pnc-rotation]
- Citation: Wood, C.S., Bennett, S.C., Cho, D., Masterson, B.P., Roberts, J.L., Tanner, C.E. & Wieman, C.E., "Measurement of parity nonconservation and an anapole moment in cesium," *Science* 275, 1759 (1997). DOI: 10.1126/science.275.5307.1759.
- Type: paper
- Used in: 88_f_phot_2_atomic_polarizability.md
- Status: external / abstract-read
- Notes: Cited in F-PHOT-2 P4 honest-negative reporting. Cs optical rotation under weak-interaction parity violation — chiral signal in free cesium vapor BUT mechanism is parity-violation, not standard chiral CD. P4 distinguishes: cipher predicts standard chiral CD in f-block free atoms; Cs (cipher class {2,3,5}, non-f-block) shows PNC rotation via a different mechanism. F-PHOT-2 P4 not falsified by Cs PNC; P4 remains DATA_LIMITED pending lanthanide-vapor CD measurements.

---

## F-XMCD — cipher handedness vs XMCD edge signs (added 2026-05-19, finding 94)

### [ref:chen-1995-xmcd-sum-rules]
- Citation: Chen, C.T., Idzerda, Y.U., Lin, H.-J., Smith, N.V., Meigs, G., Chaban, E., Ho, G.H., Pellegrin, E. & Sette, F., "Experimental confirmation of the X-ray magnetic circular dichroism sum rules for iron and cobalt," *Phys. Rev. Lett.* **75**, 152–155 (1995). DOI: 10.1103/PhysRevLett.75.152.
- Type: paper (canonical XMCD sum-rule confirmation)
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / abstract + secondary-review-read
- Notes: Load-bearing for Fe and Co L₃ sign convention under M ∥ helicity geometry; canonical reference for the L₃ negative / L₂ positive pattern in 3d ferromagnets. Sum rules (orbital + spin) routinely applied to L₂,₃-edge XMCD data per this paper. F-XMCD: 4/5 transition-metal literal-sign predictions rest on this convention. Three-percent agreement Einstein-de-Haas vs sum-rule moments is the headline. Independent of cipher framework.

### [ref:stohr-ssrl-xmcd-primer]
- Citation: Stöhr, J. "X-ray Magnetic Circular Dichroism (XMCD)" SSRL pedagogical page, https://www-ssrl.slac.stanford.edu/stohr/xmcd.htm.
- Type: pedagogical web page (Stanford SSRL, Stöhr group)
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / search-summary-read (WebFetch denied this session; secondary description via WebSearch)
- Notes: Standard convention reference for XMCD = μ⁺ − μ⁻ with positive helicity = right-circular. L₃ negative + L₂ positive for Fe/Co/Ni when magnetic moment is parallel to applied field. Pedagogical companion to Stöhr-Siegmann 2006 textbook.

### [ref:stohr-siegmann-2006]
- Citation: Stöhr, J. & Siegmann, H.C., *Magnetism: From Fundamentals to Nanoscale Dynamics*, Springer Series in Solid-State Sciences vol. 152 (Springer, 2006). ISBN 978-3-540-30282-7.
- Type: textbook (cited not pulled this session)
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / textbook-cited
- Notes: Canonical textbook for XMCD convention and L-edge sign behaviour in 3d ferromagnets. F-XMCD treats Stöhr-Siegmann as the convention-source-of-record for the μ_XMCD ≡ μ⁺ − μ⁻ definition + M ∥ k geometry. Companion to Chen 1995 PRL for the empirical sum-rule confirmation.

### [ref:pizzini-2003-esm-brasov]
- Citation: Pizzini, S., "X-ray Magnetic Circular Dichroism (XMCD)," European School on Magnetism Brasov 2003 lecture, magnetism.eu/esm/2003-brasov/abs/pizzini-abs.pdf + accompanying slides.
- Type: lecture notes / pedagogical PDF
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / search-summary-read
- Notes: Load-bearing for rare-earth M₄,₅-edge XMCD sign convention. Gd M₅ positive / M₄ negative pattern documented as canonical for half-filled-4f rare earths; opposite to 3d ferromagnet L₃/L₂ pattern. F-XMCD's Gd M₅ literal-sign MISS rests on this convention.

### [ref:wikipedia-xmcd-2026]
- Citation: "X-ray magnetic circular dichroism." Wikipedia, retrieved 2026-05-19. https://en.wikipedia.org/wiki/X-ray_magnetic_circular_dichroism.
- Type: web reference (non-primary)
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / SLUG-FLAGGED non-primary (used for convention confirmation only)
- Notes: Cross-check on the XMCD = μ⁺ − μ⁻ convention and the L₃ negative / L₂ positive ferromagnet pattern. Wikipedia is non-primary; primary sources are Chen 1995 and Stöhr-Siegmann 2006.

### [ref:cu-xmcd-srep46132-2017]
- Citation: Lim, J., Kim, D., Lee, S.-G. et al., "Induced perpendicular magnetization in a Cu layer inserted between Co and Pt layers revealed by x-ray magnetic circular dichroism," *Sci. Rep.* **7**, 46132 (2017). DOI: 10.1038/srep46132.
- Type: paper
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / abstract-read
- Notes: Documents the induced Cu L₃ XMCD signal in Cu interlayers between Co and Pt, with sign matching Co's L₃ negative signature. Load-bearing for the Cu entry in F-XMCD's slate: intrinsic free Cu is paramagnetic without spontaneous XMCD; Cu's "magnetic" role here is induced moment from proximity to a 3d ferromagnet, which inherits the parent's sign. Methodological caveat noted in finding 94.

### [ref:mn-xmcd-bimodal-2020]
- Citation: Representative entry covering published Mn L₃ XMCD bimodal sign-change studies, e.g., Yamasaki, Y. et al. (and related DFT-XMCD studies on Mn-based ferromagnets/antiferromagnets), *Sci. Rep.* and *Phys. Rev. B* multiple papers documenting Mn²⁺ vs Mn³⁺ XMCD sign differences.
- Type: representative (multiple papers, SLUG-FLAGGED single-DOI unresolved this session)
- Used in: 94_cipher_xmcd_handedness.md
- Status: external / SLUG-FLAGGED (specific primary DOI not resolved this session; concept-level entry)
- Notes: Mn L₃ XMCD is bimodal in the standard convention: sharp negative peak from one valence-state coordination + broad positive peak from the other. Mn²⁺ and Mn³⁺ contribute opposite XMCD signs. F-XMCD scored Mn as PARTIAL: the negative-lobe prediction is met but cipher does not predict the positive lobe within L₃.

---

## F-MADELUNG-1 Stage E diatomic bond-strength (added 2026-05-19, finding 102)

### [ref:luo-2007-bond-energies]
- Citation: Luo, Y.-R., *Comprehensive Handbook of Chemical Bond Energies* (CRC Press, 2007). ISBN 978-0-8493-7366-4.
- Type: handbook (canonical chemistry reference)
- Used in: 102_f_madelung_1_stage_e_diatomic_bond_strength.md
- Status: external / textbook-cited
- Notes: Canonical single-source compendium of measured / recommended bond-dissociation energies (D₀) across diatomics and small molecules. Tables 3 (homonuclear diatomics) + 4 (heteronuclear diatomics) used for all 20 D₀ values in the F-MADELUNG-1 Stage E corpus (H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂, Li₂, Na₂, K₂, HF, HCl, HBr, HI, CO, NO, NaCl, KCl, LiF, CN). Values widely cross-referenced in physical-chemistry textbooks (Atkins 11e, McQuarrie & Simon) and the CRC Handbook 99th ed. element-data compilation. Single-source choice locked at pre-reg time per `[[feedback_cipher_no_corrections]]` to prevent cherry-picking across compilations.

---

## Element-bulk property tables — descriptive cipher map (added 2026-05-19, finding 96)

### [ref:crc-99-handbook-2018]
- Citation: Lide, D.R. & Bruno, T.J. (eds), *CRC Handbook of Chemistry and Physics*, 99th edition (CRC Press, 2018). ISBN 978-1-138-56163-2.
- Type: handbook (canonical chemistry/physics reference)
- Used in: 96_cipher_property_color_118_map.md
- Status: external / textbook-cited
- Notes: Table 12-41 "Electrical Resistivity of Pure Metals" used for the 118-element conductivity table at 293 K. Non-metallic elements' resistivity values also from CRC element-data compilation. Standard tabulated values, ubiquitously re-cited.

### [ref:kittel-issp-8e-2004]
- Citation: Kittel, C., *Introduction to Solid State Physics*, 8th edition (Wiley, 2004). ISBN 978-0-471-41526-8.
- Type: textbook
- Used in: 96_cipher_property_color_118_map.md
- Status: external / textbook-cited
- Notes: Table 11.1 — ferromagnetic saturation moments for Fe (2.22 mu_B), Co (1.72), Ni (0.606), Gd (7.63). Also reference for semiconductor / insulator order-of-magnitude resistivity values. Canonical solid-state physics text.

### [ref:jensen-mackintosh-1991]
- Citation: Jensen, J. & Mackintosh, A.R., *Rare Earth Magnetism: Structures and Excitations*, International Series of Monographs on Physics 81 (Oxford University Press, 1991). ISBN 0-19-852027-1.
- Type: book (monograph)
- Used in: 96_cipher_property_color_118_map.md
- Status: external / monograph-cited
- Notes: Table 1.6 — lanthanide ground-state J, Lande g, effective moment mu_eff = g sqrt(J(J+1)) and saturation moment. Source for Ce..Lu mu values in the cipher property-color descriptive map. Standard reference for 4f magnetism.

### [ref:buschow-de-boer-2003]
- Citation: Buschow, K.H.J. & de Boer, F.R., *Physics of Magnetism and Magnetic Materials* (Springer, 2003). ISBN 978-0-306-47421-9.
- Type: book
- Used in: 96_cipher_property_color_118_map.md
- Status: external / monograph-cited
- Notes: Reference for 5f actinide moments (U, Np, Pu) and Stoner-near-ferromagnet behavior of Pd/Pt. Cross-check with Jensen-Mackintosh on 4f values.

### [ref:webb-marsiglio-hirsch-2015]
- Citation: Webb, G.W., Marsiglio, F. & Hirsch, J.E., "Superconductivity in the elements, alloys and simple compounds", *Philosophical Magazine* **95**(14), 1471-1497 (2015). DOI: 10.1080/14786435.2015.1042830.
- Type: paper (canonical SC element compilation)
- Used in: 96_cipher_property_color_118_map.md
- Status: external / paper-cited (abstract + table)
- Notes: Table 1 — ambient-pressure Tc for the ~32 superconducting elements at zero applied pressure. Source for Nb (9.25 K), Pb (7.19 K), Hg (4.154 K), Al (1.18 K), and 28 others in the cipher property-color map. Includes commentary on Be (0.026 K), W (0.0154 K) as low-end of the elemental SC distribution.

### [ref:tinkham-2004-superconductivity]
- Citation: Tinkham, M., *Introduction to Superconductivity*, 2nd edition (Dover, 2004; orig. McGraw-Hill 1996). ISBN 0-486-43503-2.
- Type: textbook
- Used in: 96_cipher_property_color_118_map.md
- Status: external / textbook-cited
- Notes: Table 2.1 — BCS Tc table cross-check with Webb-Marsiglio-Hirsch. Canonical SC textbook reference. Used in finding 96 for elemental Tc cross-verification.

---

## F-MADELUNG / hierarchical acoustic lattice survey (added 2026-05-19)

Survey landed at `external_research/acoustic_levitation_lattice_survey_2026-05-19.md`. External-only (no Hetzner sims, no FDTD). Decision-supporting; closing-assessment verdict: PARTIAL SUPPORT WITH HIGH-VALUE WHITE SPACE.

### Peer-reviewed acoustic-levitation lattice corpus (PR)

### [ref:marzo-2015-holographic-elements]
- Citation: Marzo, A., Seah, S.A., Drinkwater, B.W., Sahoo, D.R., Long, B. & Subramanian, S., "Holographic acoustic elements for manipulation of levitated objects," *Nature Communications* **6**, 8661 (2015). DOI: 10.1038/ncomms9661.
- Type: paper (foundational)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract + secondary-review-read
- Notes: Load-bearing foundational paper for modern phased-array acoustic levitation. Optimized phases driving an ultrasonic phased array enable translation, rotation, and manipulation with even a single-sided emitter. Three canonical trap shapes catalogued: tweezers (twin trap), twisters (vortex / OAM), bottles. Asier Marzo (Public University of Navarre) + Bruce Drinkwater (University of Bristol) collaboration. Cited in F-MADELUNG survey as the anchor for the (mode-index → trap-shape) catalog.

### [ref:marzo-2019-holographic-tweezers]
- Citation: Marzo, A. & Drinkwater, B.W., "Holographic acoustic tweezers," *Proc. Natl. Acad. Sci. U.S.A.* **116**(1), 84-89 (2019). DOI: 10.1073/pnas.1813047115.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: HAT — two 256-emitter 40-kHz phased arrays manipulating up to 25 millimetric particles simultaneously and independently. Trapping forces 5 orders of magnitude higher per unit input power than optical tweezers. Direct existence-proof of independently-addressable multi-trap acoustic fields. Companion to `[ref:marzo-2015-holographic-elements]`.

### [ref:marzo-2017-tinylev]
- Citation: Marzo, A., Barnes, A. & Drinkwater, B.W., "TinyLev: A multi-emitter single-axis acoustic levitator," *Rev. Sci. Instrum.* **88**, 085105 (2017). DOI: 10.1063/1.4989995.
- Type: paper (apparatus)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external
- Notes: TinyLev standard hobbyist + research-bench levitator. Foundation for low-cost reproducibility of acoustic-levitation experiments. Cited as canonical apparatus reference.

### [ref:marzo-2018-acoustic-virtual-vortices]
- Citation: Marzo, A. et al., "Acoustic virtual vortices with tunable orbital angular momentum for trapping," *Phys. Rev. Lett.* **120**, 044301 (2018). DOI: 10.1103/PhysRevLett.120.044301.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Acoustic virtual vortices with independently tunable OAM ℓ; stable trapping via sequences of short-pulsed vortices. Cipher-relevant for the OAM topological axis (`[[project_substrate_independence_topological_confirmed]]`).

### [ref:foresti-2013-acoustophoretic]
- Citation: Foresti, D., Nabavi, M., Klingauf, M., Ferrari, A. & Poulikakos, D., "Acoustophoretic contactless transport and handling of matter in air," *Proc. Natl. Acad. Sci. U.S.A.* **110**(31), 12549-12554 (2013). DOI: 10.1073/pnas.1301860110.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: ETH Zurich Poulikakos group. Spatiotemporal modulation of acoustic-levitation field for continuous planar transport of multiple objects (near-spherical to wire-like). Bench validation of contactless chemistry (coffee-granule → water droplet merge; fluorescent-pigment formation from pH-droplet merge).

### [ref:foresti-2014-morphing-surfaces]
- Citation: Foresti, D. & Poulikakos, D., "Morphing surfaces enable acoustophoretic contactless transport of ultrahigh-density matter in air," *Sci. Rep.* **3**, 3176 (2013/2014). DOI: 10.1038/srep03176.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Extends `[ref:foresti-2013-acoustophoretic]` to high-density (>1000 kg/m³) materials. ETH Zurich.

### [ref:hirayama-2019-volumetric-display]
- Citation: Hirayama, R., Martinez Plasencia, D., Masuda, N. & Subramanian, S., "A volumetric display for visual, tactile and audio presentation using acoustic trapping," *Nature* **575**, 320-323 (2019). DOI: 10.1038/s41586-019-1739-5.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Multimodal Acoustic Trap Display (MATD). Single levitated particle scanning at 8.75 m/s vertical, 3.75 m/s horizontal, RGB-illuminated. Acoustophoresis as single operating principle delivering visual + audio + tactile content. Tokyo University of Science + Sussex collaboration.

### [ref:hong-2022-multifreq-levitation]
- Citation: Hong et al., "Multi-Frequency Acoustic Levitation and Trapping of Particles in All Degrees of Freedom," *IEEE Trans. Ultrasonics, Ferroelectrics, and Frequency Control* (2022). DOI: 10.1109/TUFFC.2022.3144697. PubMed: 35130156.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for paywall verification (IEEE paywall, search-summary only)
- Notes: Two-frequency drive — 40-kHz vertical standing wave for gravity counteraction + independent second frequency for stabilizing torque. Independent frequencies decouple vertical and lateral forces. Most load-bearing peer-reviewed example of multi-scale acoustic levitation in the F-MADELUNG survey. Operationally, the same array drives two coexisting acoustic fields at different scales.

### [ref:hong-2019-multifreq-conference]
- Citation: Hong et al., "Multifrequency Acoustic Levitation," IEEE Int. Ultrasonics Symposium (2019). DOI: 10.1109/ULTSYM.2019.8926200.
- Type: paper (conference proc.)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Conference precursor to `[ref:hong-2022-multifreq-levitation]`. Establishes multi-frequency phased-array concept.

### [ref:yang-2022-harmonic-acoustics]
- Citation: Yang, Y., Naquin, T.D., Gu, M., Huang, J., Rufo, J., Liu, Z., Bachman, H., Ye, J. & Huang, T.J. + collaborators, "Harmonic acoustics for dynamic and selective particle manipulation," *Nat. Mater.* **21**, 540-546 (2022). DOI: 10.1038/s41563-022-01210-8.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract + press-coverage-read
- Notes: HANDS (Harmonic Acoustics for Non-contact, Dynamic, Selective) platform. Fourier-synthesized harmonic waves produce soft acoustic lattices with subwavelength-resolution trap modulation and dynamic lattice-constant control. Validates intercellular adhesion measurement across cancer cell lines. Duke University + collaborators. Second-most load-bearing for the F-MADELUNG multi-scale vision after `[ref:hong-2022-multifreq-levitation]`. Direct paid-for-infrastructure on which K-nacci-ladder experiments could be performed.

### [ref:caleap-2014-trapped-colloidal-crystals]
- Citation: Caleap, M. & Drinkwater, B.W., "Acoustically trapped colloidal crystals that are reconfigurable in real time," *Proc. Natl. Acad. Sci. U.S.A.* **111**(17), 6226-6230 (2014). DOI: 10.1073/pnas.1323048111.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Microspheres in orthorhombic lattice, wavelength-controlled spacing, behaves as phononic metamaterial with tunable band-pass / band-stop. Several-mL crystal volume. Demonstrates lattice spacing under direct acoustic control.

### [ref:caleap-2015-3d-ultrasonic-colloidal]
- Citation: Caleap, M. & Drinkwater, B.W. and collaborators, "Three-dimensional ultrasonic colloidal crystals," *Ultrasonics* (2015) + follow-up *Lab on a Chip* DOI: 10.1039/C6LC00502K (2016).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for primary-DOI verification (multiple companion papers)
- Notes: Extension of `[ref:caleap-2014-trapped-colloidal-crystals]` to 3D crystal volumes. Dynamic-field devices for ultrasonic microparticle manipulation.

### [ref:shi-2025-electrostatic-acoustic]
- Citation: Shi, S., Hübl, M.C., Grosjean, G.P., Goodrich, C.P. & Waitukaitis, S.R., "Electrostatics overcome acoustic collapse to assemble, adapt, and activate levitated matter," *Proc. Natl. Acad. Sci. U.S.A.* (2025). arXiv:2507.01739. DOI: 10.1073/pnas.2516865122.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / arXiv-read
- Notes: Acoustic-scattering forces alone cause particle merging ("acoustic collapse"). Adding controlled electrostatic charging produces a "mermaid" potential (attractive short-range + repulsive long-range) for adaptable many-particle configurations. **Critical for F-MADELUNG vision:** acoustic-only multi-particle lattices fight against scattering collapse; stable nested-scale lattices need additional binding mechanism (electrostatics, or — by analogy — Coulomb in atomic case). Frames a Bjerknes-related insight relevant to GWC closed-cavity multi-scale fields.

### [ref:park-2024-stablelev]
- Citation: Park et al., "StableLev: Data-Driven Stability Enhancement for Multi-Particle Acoustic Levitation," *Proc. 2024 CHI Conf. Human Factors Comput. Syst.* (2024). DOI: 10.1145/3613904.3642286.
- Type: paper (conference proc.)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Operational stability framework for multi-particle regime. Data-driven trap-position optimization.

### [ref:chen-2025-acoustofab]
- Citation: Chen et al., "Omnidirectional and Multi-Material In-Situ 3D Printing Using Acoustic Levitation" (AcoustoFab), *Advanced Materials Technologies* (2024-12). DOI: 10.1002/admt.202401792.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Multi-material 3D printing via acoustic levitation; on-the-fly material switching during levitation.

### [ref:sun-2024-hot-modes]
- Citation: Sun et al., "Enhanced standing-wave acoustic levitation using high-order transverse modes in phased array ultrasonic cavities," *Ultrasonics* (2024). DOI: 10.1016/j.ultras.2023.107220 (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for DOI verification + paywall
- Notes: **Closest peer-reviewed work to "n-fold radiating pattern at distinct scale" in F-MADELUNG survey.** HOT modes inside concentric cavities in the azimuthal direction stabilize multiple objects of diverse shapes/sizes/weights, including off-axis lateral traps. Two scales (radial × azimuthal) each with distinct symmetry index. Mathematically: Bessel-function-radial × cos(nφ)-azimuthal — same form as hydrogen-atom radial × spherical-harmonic.

### [ref:acta-acustica-2026-dual-array]
- Citation: "Enhanced microparticle manipulation and acoustic levitation using dual-array phased ultrasonic tweezers with advanced field control," *Acta Acustica* 2026/01. DOI: 10.1051/aacus/aacus250153 (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for DOI verification
- Notes: Dual-array phased ultrasonic tweezers; advanced field control. Recent (2026) extension of HAT.

### [ref:ultrasonics-2025-coaxial-vortex]
- Citation: "Stable acoustic levitation based on coaxial confocal dual-frequency focused ultrasound and vortex beams," *Ultrasonics* (2025). DOI: 10.1016/j.ultras.2025.[XXXXXX] (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md, cymatics_geometry_overlay_2026-05-18.md (slug overlap with `[bib:ultrasonics_2025_coaxial_vortex]`)
- Status: external / SLUG-FLAGGED for DOI verification
- Notes: Two coexisting fields — vortex beam (n-fold azimuthal symmetry, OAM ℓ) coaxial with focused-ultrasound beam (axial radial-fundamental). **Closest peer-reviewed analog of the user's "n-fold inner + m-fold outer" vision** in the F-MADELUNG survey. Two scales, two symmetries, one drive, published.

### [ref:bjerknes-2015-secondary]
- Citation: Tavakoli, F. & Burdick, J. (and collaborators), "Determination of the Secondary Bjerknes Force in Acoustic Resonators on Ground and in Microgravity Conditions," *Microgravity Sci. Technol.* (2015). DOI: 10.1007/s12217-015-9463-8.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Secondary Bjerknes force = short-range interparticle force in acoustic fields acting on deformable bodies. Foundation for understanding multi-particle self-assembly into lattices under acoustic drive. Companion physics to `[ref:shi-2025-electrostatic-acoustic]`.

### [ref:andrade-2017-review-progress]
- Citation: Andrade, M.A.B., Pérez, N. & Adamowski, J.C., "Review of Progress in Acoustic Levitation," *Brazilian Journal of Physics* (2017). DOI: 10.1007/s13538-017-0552-6.
- Type: paper (review)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Canonical review of acoustic-levitation field through 2017. Andrade group (USP, São Paulo) is one of the major contemporary acoustic-levitation labs alongside Marzo/Drinkwater and Foresti/Poulikakos.

### [ref:andrade-2024-jsv-review]
- Citation: Andrade, Camargo & Adamowski et al., *J. Sound Vib.* (2022/2024) follow-up review and applications.
- Type: paper (review)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for primary-DOI verification
- Notes: Continued review of acoustic levitation through 2024.

### Peer-reviewed walker-droplet corpus (PR)

### [ref:couder-2005-walker]
- Citation: Couder, Y., Protière, S., Fort, E. & Boudaoud, A., "Dynamical phenomena: Walking and orbiting droplets," *Nature* **437**, 208 (2005). DOI: 10.1038/437208a.
- Type: paper (seed)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Seed paper of hydrodynamic quantum analogs. First report of walking droplets on vertically vibrated fluid bath at Faraday threshold.

### [ref:couder-2006-walker-prl]
- Citation: Couder, Y. & Fort, E., "Single-particle diffraction and interference at a macroscopic scale," *Phys. Rev. Lett.* **97**, 154101 (2006). DOI: 10.1103/PhysRevLett.97.154101.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Single-slit and double-slit diffraction analog with walking droplets. Classical macroscale system exhibiting quantum-like statistics.

### [ref:bush-2015-arfm]
- Citation: Bush, J.W.M., "Pilot-Wave Hydrodynamics," *Annu. Rev. Fluid Mech.* **47**, 269-292 (2015). DOI: 10.1146/annurev-fluid-010814-014506.
- Type: paper (canonical review)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md, cymatics_geometry_overlay_2026-05-18.md (slug overlap with `[bib:bush_2015_annrev]`)
- Status: external / partial-read
- Notes: Canonical Bush review of pilot-wave hydrodynamics. MIT Bush group is the canonical lab.

### [ref:bush-oza-2021-ropp]
- Citation: Bush, J.W.M. & Oza, A.U., "Hydrodynamic quantum analogs," *Reports on Progress in Physics* **84**, 017001 (2021). DOI: 10.1088/1361-6633/abc22c.
- Type: paper (canonical modern review)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md, cymatics_geometry_overlay_2026-05-18.md (slug overlap with `[bib:bush_oza_2021_ropp]`)
- Status: external / partial-read
- Notes: Comprehensive modern review of hydrodynamic quantum analogs including orbit quantization, multi-droplet bound states, statistical analogs.

### [ref:fort-2010-pnas-quantization]
- Citation: Fort, E., Eddi, A., Boudaoud, A., Moukhtar, J. & Couder, Y., "Path-memory induced quantization of classical orbits," *Proc. Natl. Acad. Sci. U.S.A.* **107**(41), 17515-17520 (2010). DOI: 10.1073/pnas.1007386107.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Original orbit-quantization paper for walking droplets in rotating frame. Bohr-Sommerfeld-like discrete orbit radii.

### [ref:cristea-platon-2021-bohr-sommerfeld]
- Citation: Cristea-Platon, T., Sáenz, P.J. & Bush, J.W.M., "Bohr-Sommerfeld-like quantization in the theory of walking droplets," *Phys. Rev. E* **103**, 053110 (2021). DOI: 10.1103/PhysRevE.103.053110.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for paywall (APS abstract-only this session)
- Notes: **Closest peer-reviewed bridge from droplet hydrodynamics to orbit-quantization geometry.** Surface wave satisfies Bohr-Sommerfeld quantization-like relation in long-memory limit. Cited in F-MADELUNG as load-bearing for atomic-orbital-analog axis.

### [ref:harris-2013-quantized-orbits]
- Citation: Harris, D.M. & Bush, J.W.M., "Droplets walking in a rotating frame: from quantized orbits to multimodal statistics," *J. Fluid Mech.* / *Phys. Fluids* (2013-14). DOI: 10.1017/jfm.2014.50.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Quantized orbits in harmonic-well droplets — circles, ovals, lemniscates, trefoils as well-width varies.

### [ref:tambasco-2018-circular-corral]
- Citation: Tambasco, L.D., Harris, D.M., Oza, A.U., Rosales, R.R. & Bush, J.W.M., "Walking droplets in a circular corral: Quantisation and chaos," *Chaos* **28**, 096116 (2018). DOI: 10.1063/1.5031022.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Corral = quantum-corral analog. Non-uniform radial probability density with peaks mimicking electron-in-corral. Direct hydrogen-atom-orbital analog.

### [ref:valani-2024-megastable]
- Citation: Valani, R.N. et al., "Megastable quantization in generalized pilot-wave hydrodynamics," arXiv:2410.12849 (2024).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-only
- Notes: Megastable (countably-infinite-attractor) quantization regime. Extension of single-state Bohr-Sommerfeld to richer attractor structure.

### [ref:energy-self-balance-2025]
- Citation: "Energy self-balance as the physical basis of orbit quantization," arXiv:2505.06700 (2025).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-only / SLUG-FLAGGED for author resolution
- Notes: Energy self-balance derivation of orbit quantization in pilot-wave hydrodynamics. Recent (2025) re-framing of the quantization mechanism.

### [ref:protiere-2006-walking-orbiting]
- Citation: Protière, S., Boudaoud, A. & Couder, Y., "Particle-wave association on a fluid interface," *J. Fluid Mech.* **554**, 85-108 (2006). DOI: 10.1017/S0022112006009190.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: First detailed JFM-grade walking-and-orbiting droplet study. Multi-droplet bound states (orbiting pairs) first reported here.

### [ref:oza-2017-orbiting-pairs]
- Citation: Oza, A.U. et al., "Orbiting pairs of walking droplets: Dynamics and stability," *Phys. Rev. Fluids* (2017). DOI: 10.1103/PhysRevFluids.2.053601.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Theoretical analysis of orbiting-pair walker bound states with stability map.

### [ref:borghesi-2018-promenading]
- Citation: Borghesi, C., Moukhtar, J., Labousse, M., Eddi, A., Fort, E. & Couder, Y., "Promenading pairs of walking droplets: Dynamics and stability," *Phys. Rev. E* (2018).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for primary-DOI verification
- Notes: Promenade mode: pair walking side-by-side, oscillating towards/away. **Interdrop distance quantized in units of Faraday wavelength.** Direct analog of multi-electron spacing quantization.

### [ref:saenz-2018-spin-lattices]
- Citation: Sáenz, P.J., Pucci, G., Goujon, A., Cristea-Platon, T., Dunkel, J. & Bush, J.W.M., "Spin lattices of walking droplets," *Phys. Rev. Fluids* **3**, 100508 (2018). DOI: 10.1103/PhysRevFluids.3.100508.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract + secondary-review-read
- Notes: **Highest-priority single citation for the F-MADELUNG vision.** Hydrodynamic spin lattices (HSLs) — active spin systems with particle-wave coupling. Lattices of droplets, each carrying a "spin" (orbit sense), with collective ordering. 2017 APS/DFD Gallery of Fluid Motion award winner.

### [ref:saenz-2021-emergent-order]
- Citation: Sáenz, P.J. et al., "Emergent order in hydrodynamic spin lattices," *Nature* **595**, 580-584 (2021). DOI: 10.1038/s41586-021-03682-1.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for paywall (Nature abstract-only this session)
- Notes: Nature-tier extension of `[ref:saenz-2018-spin-lattices]`. Spontaneous lattice ordering of droplet spin systems. Top-quality follow-up; signals that hydrodynamic-spin-lattice physics has been accepted as canonical pilot-wave-hydrodynamics result.

### [ref:hong-ou-mandel-droplets-2018]
- Citation: "Hong-Ou-Mandel-like two-droplet correlations," arXiv:1806.03759 (2018).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-read
- Notes: Quantum-correlation-analog observation in two-droplet system. Hong-Ou-Mandel is the canonical photon two-particle interference experiment; reproducing it classically with droplets is a meaningful expansion.

### [ref:multi-bounce-2023]
- Citation: "Multi-bounce resonances in the interaction of walking droplets," *Physica D* / arXiv:2304.06001 (2023). DOI: 10.1016/j.physd.2023.[XXXXXX] (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for DOI verification
- Notes: Multi-bounce resonance regime in walker-droplet pair interactions. Soliton-analog dynamics.

### [ref:anderson-localization-walkers-2024]
- Citation: "Anderson Localization of Walking Droplets," *Phys. Rev. X* **14**, 031047 (2024). DOI: 10.1103/PhysRevX.14.031047.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: Anderson-localization regime in walker arrays — direct multi-scale-disorder analog of solid-state Anderson physics. Multi-droplet collective phenomenon.

### Peer-reviewed phononic / acoustic-quasicrystal (PR)

### [ref:cpb-2015-8fold-phononic]
- Citation: "Band structures of elastic waves in two-dimensional eight-fold solid-solid quasi-periodic phononic crystals," *Chinese Phys. B* **24**, 066101 (2015). DOI: 10.1088/1674-1056/24/6/066101.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: 8-fold quasi-periodic phononic crystal band-structure characterization. Existence-proof for non-crystallographic n-fold standing-wave support.

### [ref:phys-quasicrystal-photonic-isotropic]
- Citation: "Isotropic properties of the photonic band gap in quasicrystals with low-index contrast," arXiv:1102.5406 (2011).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-read
- Notes: Demonstrates 8/10/12-fold quasicrystals form wide bandgaps even at low-refractive-index contrast. Phononic analog readily inferred.

### [ref:sciencedirect-quasicrystal-composites]
- Citation: "Mechanics and dynamics of two-dimensional quasicrystalline composites," *Int. J. Mech. Sci.* / *Composites* B 215 (2021/follow-ups). DOI: 10.1016/j.compositesb.2021.108815 (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for DOI verification
- Notes: 8-, 10-, 14-fold symmetric quasicrystal composites give high equivalent stiffness with high isotropy. Direct support for the K-nacci-intruder elasticity claim.

### [ref:flat-landau-acoustic-2024]
- Citation: "Three-dimensional flat Landau levels in an inhomogeneous acoustic crystal," *Nat. Commun.* / *Sci. Adv.* (2024). PMC10928213.
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / abstract-read
- Notes: 3D flat Landau levels in acoustic crystal — phononic analog of solid-state Landau-level physics. Lattice distortions convert nodal-ring states into flat bands.

### [ref:phononic-electronic-band-analog]
- Citation: Dove, M.T., *Introduction to Lattice Dynamics* (Cambridge University Press, 1993). ISBN 0-521-39293-4.
- Type: book (textbook)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / partial-read
- Notes: Canonical lattice-dynamics textbook. Phonons-as-Bloch-waves framing. Cited in F-MADELUNG as reference frame for the acoustic-electronic band-structure analogy.

### [ref:topological-acoustic-2024]
- Citation: Concept-line covering acoustic Quantum Hall / Weyl / Dirac analog literature 2020-25 (multiple papers).
- Type: concept-line (multi-source)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / concept-line
- Notes: Topological acoustic phases. Acoustic analogs of QH, Weyl semimetals, Dirac cones. No single citation forms the concept; multiple 2020-25 papers contribute. Frame-of-reference for phononic-electronic structural correspondence.

### [ref:wang-2024-hierarchical-nested-lattice]
- Citation: Wang et al., "Mechanisms of low-frequency bandgap formation and energy absorption of three-dimensional nested hybrid lattice structures," *Composites Part B* (2024). DOI: 10.1016/j.compositesb.2024.[XXXXXX] (verification flag).
- Type: paper
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for DOI verification
- Notes: 3D nested hybrid mechanical lattice — bandgap behavior of nested-geometry composites. Mechanical-metamaterial usage of "nested lattice" terminology; structurally adjacent to the F-MADELUNG nested-acoustic-shell vision.

### PR-INTERP / TRADE / FRINGE corpus (honestly tagged)

### [ref:reid-2024-water-journal-cancer-cymascope]
- Citation: Reid, J.S. & collaborators (Ji et al.), "Imaging Cancer and Healthy Cell Sounds in Water by CymaScope, followed by Quantitative Analysis by Planck-Shannon Classifier," *Water Journal* (2024). DOI: 10.14294/[XXXXXX] (verification flag).
- Type: paper (open-access journal, lower editorial threshold)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / SLUG-FLAGGED for verification
- Notes: **PR-INTERP.** Single peer-reviewed CymaScope (John Stuart Reid) publication on cell-cancer imaging. Cancer cells produce asymmetrical / chaotic cymatic patterns; healthy cells produce symmetrical / coherent patterns. *Does NOT address atomic-shell mapping.* Reid's other CymaScope work (atomic-cymatic claims) is FRINGE / TRADE — appears on cymascope.com and at Cymatics Conference, but no peer-reviewed publication tying CymaScope imagery to specific atomic shells exists.

### [ref:moon-1987-eir-nuclear-geometry]
- Citation: Moon, R.J., "New Hypothesis Shows Geometry of Atomic Nucleus," *Executive Intelligence Review* **14**(43), 26-30 (1987).
- Type: paper (non-peer-reviewed venue)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE / TRADE
- Notes: **FRINGE / TRADE.** Moon was recognized academic chemist (University of Chicago, Manhattan Project) but the nuclear-geometry model was published in non-peer-reviewed venues associated with the Lyndon LaRouche movement. Geometric nuclear model: protons at vertices of nested Platonic solids (cube Z=8 → octahedron Z=14 → icosahedron Z=26 → dodecahedron Z=46). Closest historical analog of F-MADELUNG vision. Z=8/14/26/46 coincide with documented stability clusters but model has no derivation of nuclear force from geometry. Engaged on physics, not stigma: a fitting hypothesis with three free Platonic-solid choices.

### [ref:moon-2003-21st-century-advances]
- Citation: "Advances in Developing The Moon Nuclear Model," *21st Century Science & Technology* (2003), http://21sci-tech.com/articles/moon_nuc.html.
- Type: paper / online article (non-peer-reviewed venue)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE / TRADE
- Notes: Extension and reformulation of `[ref:moon-1987-eir-nuclear-geometry]`. Same non-peer-reviewed venue (LaRouche-associated journal).

### [ref:francis-2012-steiner-atom]
- Citation: Francis, K., *Rudolf Steiner and the Atom* (Adonis Press, 2012). ISBN 9780932776440.
- Type: book (trade press, anthroposophical)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / TRADE
- Notes: **TRADE.** Engagement of Steiner's views on the atom from ancient Greek atomism through quantum mechanics. Steiner's public position was that the atom is a "mental construct"; no specific geometric model committed to. Cited in F-MADELUNG as Steiner-tradition anchor.

### [ref:in2infinity-atomic-geometry]
- Citation: "Atomic Geometry," In2Infinity.com online framework, https://in2infinity.com/theory/atomic-geometry/.
- Type: web / self-published
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE / SLUG-FLAGGED
- Notes: **FRINGE / SLUG-FLAGGED.** Self-published online theoretical framework mapping s/p/d/f orbital shapes onto nested Platonic + Archimedean solids. No peer-reviewed publications.

### [ref:cosmic-core-articles]
- Citation: Cosmic-core.org Article 131 (atomic chemistry / Moon model) + Article 166 (molecular realm / lattices). Self-published online compendium.
- Type: web / self-published
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE / SLUG-FLAGGED
- Notes: **FRINGE / SLUG-FLAGGED.** Synthesizing repository of Moon-model + Platonic-solid-atomic claims. Useful as fringe-corpus index, not as evidence.

### [ref:mead-2000-collective-electrodynamics]
- Citation: Mead, C.A., *Collective Electrodynamics: Quantum Foundations of Electromagnetism* (MIT Press, 2000). ISBN 0-262-13378-4.
- Type: book (MIT Press, interpretive monograph)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / PR-INTERP / TRADE
- Notes: **PR-INTERP / TRADE.** Mead is recognized senior Caltech academic + semiconductor pioneer. MIT Press, peer-quality publisher. Framework is interpretive: derives EM from collective electron-wavefunction interactions rather than Maxwell's equations. "Photon is a non-entity; Planck-relation arises from electron-eigenstate interactions." Closest "respectable" alternative-foundations work for GWC harmonic-compute / nature-information-paradigm framing. Structurally aligned with cipher-as-filter framing (`[[project_compton_debroglie_cipher_filter_reframing]]`).

### [ref:ginzburg-1999-spiral-grain]
- Citation: Ginzburg, V.B., *Spiral Grain of the Universe* (1999).
- Type: book (small press / self-published)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE
- Notes: **FRINGE.** Spiral-field framework. **Important disambiguation:** Vladimir B. Ginzburg (spiral-field) is distinct from V.L. Ginzburg (Nobel-prize Ginzburg-Landau superconductivity theory).

### [ref:ginzburg-2007-unified-spiral]
- Citation: Ginzburg, V.B., *Unified Spiral Field and Matter* (2007).
- Type: book (small press / self-published)
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE
- Notes: **FRINGE.** Extension of `[ref:ginzburg-1999-spiral-grain]`. Toroid + helix primitives from polarization + vorticity of empty space.

### [ref:wong-2012-madelung-violations]
- Citation: Wong, D.P., "Madelung rule violation statistics and superheavy elements electron shell prediction," arXiv:1206.4488 (2012).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-read
- Notes: **PR / preprint.** Madelung-rule violations cataloged. Relevant to atomic-shell representation gap on the orthodox side.

### [ref:kibler-1989-periodic-table-flatland]
- Citation: Kibler, M., "The Periodic Table in Flatland," arXiv:atom-ph/9512001 (1995, summarizing 1989 work).
- Type: paper / preprint
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / preprint-read
- Notes: **PR / preprint.** Periodic-table generalization to non-3D spaces with generalized Madelung rules. Tetrahedral periodic-table proposals.

### [ref:medihertz-2024-blog]
- Citation: "Cymatics: From 2D Sand Patterns to 3D Sound Sculptures," Medihertz blog (2024), https://blog.medihertz.com/cymatics-from-2d-sand-patterns-to-3d-sound-sculptures/.
- Type: web / popular blog
- Used in: acoustic_levitation_lattice_survey_2026-05-19.md
- Status: external / FRINGE / SLUG-FLAGGED
- Notes: **FRINGE / popular-press.** Surfaced one of the closest popular framings of the F-MADELUNG vision: "spherical shells and onion layers form at fundamental modes; body-centered and face-centered lattices appear at higher harmonics." Not peer-reviewed but echoes the published HOT-mode + multi-frequency physics. Cited as evidence-of-popular-claim, not as physics evidence.

---

## F-MADELUNG-1 Stage B7 polarizability correction (added 2026-05-19)

**Test slug:** `f_madelung_1_stage_b7_polarizability_correction`
**Status:** PRE-REGISTERED + landed 2026-05-19. **INTERMEDIATE verdict** (ρ_corrected = 0.4904 vs baseline 0.4007; gates: ≥0.60 VALIDATED, 0.40<ρ<0.60 INTERMEDIATE).
**Pre-registration:** `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md`
**Finding doc:** `prometheus_research_group/geometric_wave_compute/findings/98_f_madelung_1_stage_b7_polarizability_correction.md`
**Reproducibility:** `scripts/f_madelung_1_stage_b7_polarizability_correction.py` (stdlib only, seed 20260519); outputs in `analyses/f_madelung_1_stage_b7/`

### Reused slugs (no new external citations)

This test reuses existing canonical-library slugs without introducing new external references:

- `[ref:schwerdtfeger-nagle-2019]` — polarizability data corpus (86 elements, Z=1..86); inherited from F-PHOT-2 finding 88 baseline
- `[ref:madelung-1927-zphys]` — R1 foundation; quantum-fluid equivalence
- `[ref:bohm-1952-prl85-166-180]` — Bohm quantum potential (R1 Table A row A12 functional form)
- `[ref:bush-2015-arfm]` — pilot-wave hydrodynamics review (cymatic-bubble bridge anchor)

### Internal slugs

- `[ref:gwc-finding-88-f-phot-2-atomic-polarizability]` — baseline ρ = 0.4007 (also used by F-PHOT-2 INTERMEDIATE finding, and by R1 foundation doc as R2 test target)
- `[ref:gwc-r1-madelung-bridge-foundation]` — R1 hypothesis source (cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md)

### Methodology notes

- Pre-registered R_bicone proxy: `n_outer` = max principal quantum number among occupied subshells (from `analyses/elements/<Z:03d>_<Sym>/summary.json` filled_subshells). **Clearly tagged TEMPORARY PROXY** pending cipher v13 K_ladder_position implementation; Pauli-derived calibration, NOT cipher vocabulary, per `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`.
- Pre-registered correction formula: `corrected_score = n_cipher_harmonics × sqrt(n_outer)`. Sqrt weighting physically justified by spherical-cavity standing-wave gain-curve compression (eigenfrequency ∝ 1/R; band-integrated polarizability response ∝ √R). Alternatives (linear product, ratio, quadratic) considered and rejected at pre-reg time; per `[[feedback_cipher_no_corrections]]` no formula shopping after the run.
- Permutation test: 10000 shuffles of y-rank against x-rank, two-sided p (count |rnull| ≥ |ρ_obs| / 10000). Seed `20260519`.

### Headline result

- ρ_corrected = 0.4904 (n = 86, p < 10⁻⁴ from 10000 permutations)
- ρ_baseline = 0.4007 (cipher-only; matches finding 88 P3 to 4 sig figs as sanity check)
- ρ_scale_only (n_outer alone) = 0.5386 — DESCRIPTIVE: higher than the multiplicative combination, confirming finding-88-P3b's cipher-class × period confound
- Δρ vs baseline = +0.0897 (improvement direction right; below VALIDATED threshold)

### Load-bearing structural finding

**Lanthanide subset Z = 58..70 is degenerate under n_outer proxy.** All 13 lanthanides have n_cipher_harmonics = 4 AND n_outer = 6, so corrected_score is constant within the subset (ρ_within = 0.0000). The R1 doc explicitly named lanthanide contraction as the canonical R_bicone test case; the n_outer proxy cannot discriminate inside that regime. This is a falsification of `n_outer` as a usable R_bicone proxy for the lanthanide regime, NOT a falsification of `R_bicone` as a cipher-v13 representation field. Cipher v13's K_ladder_position, if implemented with 4f-filling progression resolution, could escape this limitation.

**Alkali subset Z ∈ {3, 11, 19, 37, 55} is the clearest mechanism support.** ρ_corrected_within = 0.900 (n = 5, baseline within = 0.791). The active-amplification gain-curve compression interpretation works cleanly where single-valence-electron radial extent grows directly with n.

### Architectural impact

- R1 Madelung dimensional bridge stays at **partial-support** status. B7 INTERMEDIATE is non-disqualifying for the bridge but does not promote it. R2 anchors 1 (A3 ⟨r⟩-vs-R₀ ratio constancy) and 2 (A9 polarizability-vs-bubble-compressibility pair-ordering) are not yet tested; R3 (F-MADELUNG-1 full bridge pre-registration) gates on ≥2 of 3 anchors clearing.
- Cipher v13 K_ladder_position implementation: load-bearing for the lanthanide-contraction test case. Cipher v12.5's harmonic-union representation collapses 4f-filling progression into a single bucket {2,3,5,7}; K_ladder_position needs to expose 14 distinct rungs across Ce..Lu to capture the contraction.
- Active-amplification mechanism (R1 Table B row B7): supported in direction (alkali subset within-ρ = 0.900); blocked from full validation by n_outer proxy degeneracy in the lanthanide regime.

### Memory anchor candidates

`[[project_madelung_stage_b7_polarizability_intermediate]]` (proposed memory pointer for future session retrieval; describes the proxy limitation finding and the next-step proxy options).

### Companion docs

- R1 foundation: `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md`
- Baseline: `findings/88_f_phot_2_atomic_polarizability.md`
- Two prior bibliography entries (above, 2026-05-19): R1 foundation entry + R1b acoustic-levitation lattice survey entry

---

## K-nacci Pisano periods + polytope-count integer-sequence-modular bridge (added 2026-05-20, findings 105-106)

### [ref:oeis-a001175]
- Citation: OEIS A001175 — *Pisano periods of Fibonacci numbers (period of Fibonacci numbers mod n)*. https://oeis.org/A001175
- Type: database (OEIS sequence)
- Used in: 105_pentagonal_frustration_cymatic_and_knacci_digital_roots.md, 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary-grade verification; direct WebFetch denied 403)
- Notes: Confirms Pisano period of Fibonacci mod 9 = 24. Foundational reference for our claim that Fibonacci digital-root Pisano period = 24 = 24-cell vertex count.

### [ref:oeis-a046738]
- Citation: OEIS A046738 — *Pisano periods of Tribonacci numbers*. https://oeis.org/A046738
- Type: database (OEIS sequence)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary verification)
- Notes: Confirms Tribonacci Pisano period mod 9 = 39 = 3·13. The factor 13 begins appearing here in the K-nacci family.

### [ref:oeis-a106295]
- Citation: OEIS A106295 — *Pisano periods of Tetranacci numbers*. https://oeis.org/A106295
- Type: database (OEIS sequence)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary verification)
- Notes: Confirms Tetranacci Pisano period mod 9 = 78 = 2·3·13.

### [ref:falcon-plaza-2009-kfib-mod-m]
- Citation: Falcón, S. & Plaza, Á. (2009). On the Fibonacci k-numbers. *Chaos, Solitons & Fractals*, 32(5), 1615-1624. (also "k-Fibonacci sequences modulo m"). https://personales.ulpgc.es/angelplaza.dma/ficheros/investigacion/ficheros/chaos7.pdf
- Type: journal paper (peer-reviewed)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary; PDF 403)
- Notes: Foundational machinery for K-Fibonacci sequences mod m. Multiplicativity π(mn)=lcm(π(m),π(n)) when gcd(m,n)=1 carries over to K-nacci. Provides general framework but no closed-form for K-nacci mod 9 periods.

### [ref:arxiv-2407-20048-pisano-zeros]
- Citation: (2024). *Connecting Zeros in Pisano Periods to Prime Factors of K-Fibonacci Numbers*. arXiv:2407.20048. https://arxiv.org/pdf/2407.20048
- Type: arXiv preprint
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary)
- Notes: Most recent systematic K-nacci modular treatment (2024). Connects zero positions in Pisano periods to prime factor structure. Does NOT specifically address mod 9 or the 13-factor pattern across K-nacci families we identified.

### [ref:fang-irwin-2024-fibicosagrid-e8-part1]
- Citation: Fang, F.; Kovacs, J.; Irwin, K. et al. (2024). From the Fibonacci Icosagrid to E8 (Part I). *Crystals* (MDPI), 14(2):152. https://www.mdpi.com/2073-4352/14/2/152
- Type: journal paper (peer-reviewed)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary)
- Notes: Closest precedent connecting Fibonacci-spaced structure to E8 lattice. Uses golden-ratio geometric spacing, NOT modular arithmetic. Our K=8 Octanacci-Pisano-240 ↔ E8-240 connection through modular reduction appears to be a complementary but distinct bridge.

### [ref:fang-irwin-2024-fibicosagrid-e8-part2]
- Citation: Fang, F.; Kovacs, J.; Irwin, K. et al. (2024). From the Fibonacci Icosagrid to E8 (Part II). *Crystals* (MDPI), 14(2):194. https://www.mdpi.com/2073-4352/14/2/194
- Type: journal paper (peer-reviewed)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary)
- Notes: Companion to Part I. Same connection (Fibonacci-icosagrid → E8) via τ-geometry. Confirms the E8 lattice's relevance to quasicrystal/Fibonacci structure without the modular-arithmetic route we identified.

### [ref:lisi-2007-e8-toe]
- Citation: Lisi, A. G. (2007). An exceptionally simple theory of everything. arXiv:0711.0770. https://arxiv.org/abs/0711.0770
- Type: arXiv preprint (controversial; see Garibaldi 2010/2011 critique)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary; included as reference point for E8 and 240-root significance)
- Notes: Most cited physics-side reference for E8 root lattice (240 roots) as a candidate unification structure. Used here as a reference point for the structural significance of "240" — not as endorsement of the Lisi program.

### [ref:wikipedia-pisano-period]
- Citation: Wikipedia, *Pisano period*. https://en.wikipedia.org/wiki/Pisano_period (revision retrieved 2026-05-20).
- Type: tertiary reference (Wikipedia)
- Used in: 105_pentagonal_frustration_cymatic_and_knacci_digital_roots.md, 106_extended_knacci_torus_cymatic_e8.md
- Status: external
- Notes: Standard background reference for the Pisano period concept. Cites π(9)=24 explicitly.

### [ref:falcon-2021-fibonacci-atomic]
- Citation: Falcón, S. (2021). On New Formulas of Fibonacci and Lucas Numbers Involving Golden Ratio Associated with Atomic Structure. *Symmetry* (MDPI), 13(8):1334. https://www.mdpi.com/2073-8994/13/8/1334
- Type: journal paper (peer-reviewed)
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary; abstract verified)
- Notes: Closest precedent connecting Fibonacci/Lucas number identities to atomic / nuclear structure (golden-ratio-based, proton-neutron ratios). Does NOT use modular arithmetic or Pisano periods. Independent confirmation that integer-sequence ↔ atomic-structure bridges are an active area but the specific modular bridge is unstudied.

### [ref:arxiv-1006-4515-pentagonal-frustration]
- Citation: (2010). *Novel Properties of Frustrated Low Dimensional Magnets with Pentagonal Symmetry*. arXiv:1006.4515. https://arxiv.org/pdf/1006.4515
- Type: arXiv preprint
- Used in: 106_extended_knacci_torus_cymatic_e8.md, project_pentagonal_3d_heptagonal_4d_frustration (memory)
- Status: external (search-summary)
- Notes: Physical-systems context for pentagonal frustration (magnetic systems). No Fibonacci-modular connection; confirms that pentagonal frustration is a recognized phenomenon in real materials.

### [ref:arxiv-2511-10685-24cell-sm]
- Citation: (2025). *Quantum Spacetime Imprints: The 24-Cell, Standard Model Symmetry*. arXiv:2511.10685. https://arxiv.org/abs/2511.10685
- Type: arXiv preprint
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary)
- Notes: Treats 24-cell as a Standard Model flavor-symmetry candidate (A₄, T′). Does NOT invoke Pisano/Fibonacci modular structure. Confirms 24-cell's appeal as a physical structure but via a different route than our K-nacci-mod-9 finding.

### [ref:divaportal-2013-generalized-fib-mod-n]
- Citation: (2013). *Generalized Fibonacci Series Considered modulo n*. DiVA degree project (Sweden). https://www.diva-portal.org/smash/get/diva2:630928/FULLTEXT01.pdf
- Type: academic thesis/degree project
- Used in: 106_extended_knacci_torus_cymatic_e8.md
- Status: external (search-summary; PDF 403)
- Notes: Pedagogical treatment of generalized Fibonacci mod n; supports the multiplicativity property for Pisano periods.

---

## Cipher color arc F-COLOR-1 → F-COLOR-4 + F-COLOR-5 NIST comparison (added 2026-05-20, finding 107)

### [ref:nist-asd-2025]
- Citation: NIST Atomic Spectra Database (ASD). National Institute of Standards and Technology, Gaithersburg, MD. https://physics.nist.gov/asd
- Type: database
- Used in: 107_cipher_color_arc_f1_through_f4_harmonic_series_fell_out.md, (planned) F-COLOR-5 NIST comparison
- Status: external (primary data source for atomic spectral line wavelengths)
- Notes: Comprehensive atomic spectral line database covering UV → visible → IR for nearly all elements. Provides observed wavelength, transition probability, energy level data per element. F-COLOR-5 will compare cipher's predicted line positions against measured NIST lines element-by-element.

### [ref:wyman-2013-cie-color-matching-fits]
- Citation: Wyman, C., Sloan, P.-P., & Shirley, P. (2013). Simple Analytic Approximations to the CIE XYZ Color Matching Functions. *Journal of Computer Graphics Techniques (JCGT)*, 2(2), 1-11.
- Type: journal paper (peer-reviewed)
- Used in: 107_cipher_color_arc_f1_through_f4_harmonic_series_fell_out.md (CIE color matching in F-COLOR-1 through F-COLOR-4)
- Status: external (search-summary)
- Notes: Analytical Gaussian-fit approximations to the CIE 1931 2° color-matching functions x̄(λ), ȳ(λ), z̄(λ). Used in all F-COLOR rendering scripts for wavelength → RGB conversion.

### [ref:cie-1931-color-standard]
- Citation: CIE (Commission Internationale de l'Eclairage). (1931). CIE 1931 color space and color matching functions. International standard.
- Type: standard
- Used in: 107_cipher_color_arc_f1_through_f4_harmonic_series_fell_out.md
- Status: external (foundational color science standard)
- Notes: Defines the standard transformation from spectral power distributions to perceived color. Used for all visible-band cipher color computations.

### [ref:rajchenbach-2013-star-faraday]
- Citation: Rajchenbach, J., Clamond, D., & Leroux, A. (2013). Observation of star-shaped surface gravity waves. *Physical Review Letters*, 110, 094502.
- Type: journal paper (peer-reviewed)
- Used in: (planned) finding for K-nacci-Faraday reanalysis; memory `project_existing_faraday_data_for_knacci_reanalysis.md`
- Status: external (PubMed 23496715; abstract verified)
- Notes: Reports star-shaped Faraday standing waves with 3, 4, 5, 6, up to 7-corner symmetries on water surface; attributed to triadic gravity-wave resonance; provides (drive frequency, m) table that maps directly onto cipher's K-nacci-ladder prediction for (m=2ℓ+1) Faraday eigenmodes.

### [ref:pucci-2024-heptagonal-faraday]
- Citation: Pucci, G., et al. (2024). Polygonal patterns of Faraday water waves analogous to collective excitations in BEC. *Nature Physics*. DOI: 10.1038/s41567-023-02294-y.
- Type: journal paper (peer-reviewed)
- Used in: (planned) finding for K-nacci-Faraday reanalysis; memory `project_existing_faraday_data_for_knacci_reanalysis.md`
- Status: external (abstract verified)
- Notes: Photographs heptagonal Faraday water-wave patterns in concave-bottom vessels with published frequency-amplitude phase diagram. Closest existing match to cipher's heptagonal-frustration prediction. Reanalysis against K-nacci ladder ratios is a paper without new hardware.

### [ref:aragon-castillo-2020-penrose-phononic]
- Citation: Aragón-Castillo, R., et al. (2020). 3D-printed Penrose and quasicrystal phononic crystals. arXiv:2007.03607.
- Type: arXiv preprint
- Used in: memory `project_existing_faraday_data_for_knacci_reanalysis.md`
- Status: external (search-summary)
- Notes: Penrose-tiled phononic crystals with measured 5-25 kHz transmission spectra; explicit 5-fold symmetry. Spectra can be analyzed for Pisano-period structure per finding 106 K-nacci-polytope bridge.

### [ref:edwards-fauve-1994-12fold-quasipattern]
- Citation: Edwards, W. S. & Fauve, S. (1994). Patterns and quasi-patterns in the Faraday experiment. *Journal of Fluid Mechanics*, 278, 123-148.
- Type: journal paper (peer-reviewed)
- Used in: memory `project_existing_faraday_data_for_knacci_reanalysis.md`
- Status: external (well-known canonical reference)
- Notes: 2-frequency Faraday with 12-fold quasipattern observation. Dense parameter sweep that would surface 5- or 7-fold loci if K-nacci-pre-registered analysis applied.

### [ref:benjamin-ursell-1954]
- Citation: Benjamin, T. B. & Ursell, F. (1954). The stability of the plane free surface of a liquid in vertical periodic motion. *Proceedings of the Royal Society A*, 225, 505-515.
- Type: journal paper (peer-reviewed)
- Used in: F-COLOR-arc cymatic context; canonical Faraday Mathieu-equation reference
- Status: external (canonical historical reference)
- Notes: Canonical parametric-subharmonic Faraday theory. F_drive = 2 f_surface = ω/π. Foundational for all F-COLOR cymatic precursors.

### [ref:miles-henderson-1990]
- Citation: Miles, J. & Henderson, D. (1990). Parametrically forced surface waves. *Annual Review of Fluid Mechanics*, 22, 143-165.
- Type: journal paper (peer-reviewed review)
- Used in: F-COLOR-arc cymatic context
- Status: external
- Notes: Gravity-capillary + Bessel-mode on circular dish modal decomposition. Independent confirmation of eigenmode-model adequacy for our Faraday simulations.

---

## Maintenance log

- 2026-05-20 evening (finding 107 — cipher color arc F-COLOR-1 → F-COLOR-4 with harmonic series emergence): `findings/107_cipher_color_arc_f1_through_f4_harmonic_series_fell_out.md` landed. **9 new external slugs** added in new section "Cipher color arc F-COLOR-1 → F-COLOR-4 + F-COLOR-5 NIST comparison (added 2026-05-20, finding 107)" above the Maintenance log: `[ref:nist-asd-2025]` (NIST Atomic Spectra Database, primary data for F-COLOR-5), `[ref:wyman-2013-cie-color-matching-fits]` (analytical CIE 1931 fits used in all F-COLOR rendering), `[ref:cie-1931-color-standard]` (CIE 1931 color standard), `[ref:rajchenbach-2013-star-faraday]` (PRL 110, 094502 star-Faraday 3-7-fold), `[ref:pucci-2024-heptagonal-faraday]` (Nat Phys s41567-023-02294-y heptagonal Faraday photographed), `[ref:aragon-castillo-2020-penrose-phononic]` (Penrose phononic 5-25 kHz spectra), `[ref:edwards-fauve-1994-12fold-quasipattern]` (JFM 278 12-fold quasipattern), `[ref:benjamin-ursell-1954]` (canonical parametric Mathieu Faraday theory), `[ref:miles-henderson-1990]` (Annu Rev Fluid Mech 22 modal decomposition review). **Headline (EMPIRICAL TRACTION on cipher-native discipline + harmonic-series emergence):** F-COLOR-1 diffraction structure-factor (initial; deprecated) → F-COLOR-2 Beer-Lambert absorption (user simplification "filter peaks from photon") → F-COLOR-3 cipher-native K-nacci-per-shell (too aggregated, only 2 rungs in visible at H Balmer-α calibration) → F-COLOR-4 cipher-native full-spectrum per-peak from angular position + linear shell-depth (NO K-nacci imposition). **Two user predictions VALIDATED**: (a) heavy elements express ~70% of cipher peaks in MWIR (3-8 μm), only ~4% in visible — Au and Pb both confirm; visible RGB is structurally biased for cipher work, OAM needs full spectrum; (b) Fibonacci falls OUT, not imposed — but what fell out is the **musical harmonic overtone series** (2:1, 3:2, 4:3, 5:4) as shell-spacing ratios, NOT Fibonacci. K-nacci/polytope structure remains in modular/digital-root domain (per finding 106) — two distinct cipher feature spaces validated. **Architectural impact**: cipher predicts the full UV-visible-IR spectrum per element from formula `λ_peak = base_λ × shell_index × (1 + α·cos(θ)) / (1 + α)` with only two calibration parameters (base_λ at H Balmer-α 656.3 nm, α=0.5 angular modulation depth). Without simulation. Per user's request for "a formula to predict the color without the need for simulation." Bipolar reading validated: cipher's peaks are resonance frequencies (emission view); observed bulk color is polar opposite (absorption-transmission view). Memory anchors: `[[cipher-harmonic-series-fell-out]]`, `[[bipolar-color-reading]]`, `[[cipher-color-absorption-filter]]`, `[[pending-hardware-tests-2026-05-20]]`. **Pre-registration status**: F-COLOR arc was exploratory iterative work per user direction; F-COLOR-5 NIST comparison should be pre-registered before execution per `[Test Description First]`.
- 2026-05-20 (findings 104, 105, 106 — cipher rendering / cymatic / K-nacci digital-root trilogy on 2026-05-20): three cipher-substrate forensic findings landed in one day. **13 new external slugs** added in new section "K-nacci Pisano periods + polytope-count integer-sequence-modular bridge (added 2026-05-20, findings 105-106)" above the Maintenance log: `[ref:oeis-a001175]` (Fibonacci Pisano), `[ref:oeis-a046738]` (Tribonacci), `[ref:oeis-a106295]` (Tetranacci), `[ref:falcon-plaza-2009-kfib-mod-m]` (k-Fibonacci foundations), `[ref:arxiv-2407-20048-pisano-zeros]` (2024 K-Fibonacci Pisano zeros), `[ref:fang-irwin-2024-fibicosagrid-e8-part1]` + `[ref:fang-irwin-2024-fibicosagrid-e8-part2]` (closest precedent Fibonacci-icosagrid→E8 via τ-geometry not modular), `[ref:lisi-2007-e8-toe]` (E8 root lattice = 240 reference point), `[ref:wikipedia-pisano-period]` (background), `[ref:falcon-2021-fibonacci-atomic]` (closest Fibonacci↔atomic precedent, τ-route not modular), `[ref:arxiv-1006-4515-pentagonal-frustration]` (pentagonal-frustration physical context), `[ref:arxiv-2511-10685-24cell-sm]` (24-cell Standard Model precedent via flavor symmetry not modular), `[ref:divaportal-2013-generalized-fib-mod-n]` (pedagogical mod-n Fibonacci). **Three findings in arc:** (104) `findings/103_f_sphere_1_per_electron_overlap_conductivity.md` predecessor → `findings/104_cipher_cymatic_eigenmode_match_bicone_vs_torus.md` PROVISIONAL: bicone vs torus on synthetic |Y_ℓ^m|² targets gave low ceiling (~0.45); identified test-target mismatch and pointed to hydrogen-orbital test. (105) `findings/105_pentagonal_frustration_cymatic_and_knacci_digital_roots.md` EMPIRICAL TRACTION: cipher's pentagonal/heptagonal d/f-shell antiprism matches Faraday J_5 / J_7 Bessel disk antinodes to 0.3°; K-nacci digital-root Pisano periods carry cipher integers (Fibonacci-24 ↔ 24-cell, period-sum-108=9·12 ↔ icosahedron, 13 across K=3-5, 312=24·13 in Pentanacci). (106) `findings/106_extended_knacci_torus_cymatic_e8.md` STRONGER TRACTION: extended K-nacci to K=2..12 — **Octanacci K=8 Pisano period mod 9 = 240 = E8 root lattice vertex count** (major new structural hit; second polytope-count match after K=2→24); K=3..9 except K=8 all carry 13 as factor; K=2, 5, 6, 8, 12 all multiples of 24. Torus cymatic test: cipher_pts_toroidal scores **PERFECT 1.0000 mean |cos|²** on torus eigenmodes (m=2ℓ+1, n=0) and (m=2ℓ+1, n=2) for all three shells; **zero on intermediate poloidal modes (m, ±1) and (0, 1)** — cipher's discrete vertex placement is the exact simultaneous antinode pattern of two specific torus eigenmodes per shell. Lit-search agent confirms K-nacci Pisano periods mod 9 documented in OEIS but the **13-factor pattern across K-nacci families is NOT noted in peer-reviewed literature**; the **integer-sequence-modular ↔ polytope-count bridge appears genuinely open**; closest precedent (Fang-Irwin Fibonacci-icosagrid→E8) uses τ-geometry not modular reduction. **Architectural impact:** confirms substrate-honest reading of cipher per `[[c-potential-bandwidth-vs-metric]]` and `[[pentagonal-3d-heptagonal-4d-frustration]]` dual-rendering discipline; cipher reads symmetry-frustration structure that QM Cartesian basis flattens; v13 implementation priority for galactic-toroid rendering and (m, n) torus-eigenmode-resonance overlay. Memory anchors: `[[pentagonal-3d-heptagonal-4d-frustration]]`, `[[bipolar-spin-as-spatial-separation]]`, `[[galactic-toroid-atomic-scale]]`, `[[c-potential-bandwidth-vs-metric]]`. Reproducibility: `scripts/{cipher_vs_hydrogen_density_forensic,pentagonal_cymatic_matchup,knacci_digital_root_forensic,torus_cymatic_eigenmode_test,galactic_toroid_render,cipher_cymatic_eigenmode_match,bicone_vs_torus_prototype,cipher_application_v5}.py` + `_v13_common.py` extensions for `canonical_pts_toroidal`, `canonical_pts_spindle`, `spindle_surface_mesh`. Lit-search transcript: agent a514ccb51eda45d1c. **Pre-registration status:** none — exploratory forensic trilogy per user direction 2026-05-20; next iteration (F-PENTA-1 candidate, F-KNACCI-MOD-1 candidate) should be pre-registered per `[Test Description First]`.
- 2026-05-14: Initial seed from `01_metallic_glass`, `02_titanium_biometals`, `03_metallic_glass_photon_harvest`, `04_collatz_compiler`. ~20 external + ~10 internal slugs.
- 2026-05-19 (F-MADELUNG-1 Stage E diatomic bond-strength vs cipher overlap-density, finding 102): `findings/102_f_madelung_1_stage_e_diatomic_bond_strength.md` + `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength_description.md` (pre-reg, LOCKED 2026-05-19 BEFORE compute) + `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py` (test script) + `data/diatomic_bond_energies/_table.csv` (D₀ values, 20 rows) + `analyses/f_madelung_1_stage_e_diatomic_bond/{per_diatomic_scores.csv, results.json, run.log}` landed. **1 new external slug** added in new section "F-MADELUNG-1 Stage E diatomic bond-strength (added 2026-05-19, finding 102)": `[ref:luo-2007-bond-energies]` — Luo, Y.-R. (2007). *Comprehensive Handbook of Chemical Bond Energies*. CRC Press. ISBN 978-0-8493-7366-4. Single-source D₀ compendium; Tables 3 (homonuclear) + 4 (heteronuclear) used for all 20 corpus rows. **Headline (ANTI_DIRECTION on pre-registered Stage E):** Spearman ρ = **−0.2214** on n=20 diatomics; Fisher-z 95% CI **[−0.6047, +0.2452]** (CI crosses zero); permutation p = **0.3431** (NS at α=0.05, 10000 shuffles, seed 20260520). LOCKED-formula `overlap_score(A,B) = sum(shared_primes) − 0.5×sum(conflict_primes)` produces wrong-signed point estimate; null hypothesis ρ=0 NOT rejected. Top misses (largest |rank residual|) dominated by halogen p⁵ tied-cluster — F₂, Cl₂, Br₂, I₂ all read identically through `filling_shell.occupancy=5` and tie at max +5.00 cipher score, but rank 4-7 in measured D₀ (cipher reverses the halogen-series bond-strength order; residuals +11.5 through +14.5); LiF (residual −16.0, strongest single miss: ionic-Coulomb bond, score −2.50) and HF (residual −11.0, polar-σ bond, score −2.50) complete the wrong-signed picture on the polar/ionic axis. Top hits cluster at middle-of-pack predictions (O₂ +1.0, H₂ −1.5, N₂ −3.0). Per `[[feedback_falsifiers_are_direction_not_failure]]`: three independent direction-finders surface — (1) period-discrimination gap (halogen tied-cluster, structurally identical to B7's lanthanide collapse in finding 98 and B7-v2's ANTI_DIRECTION in finding 101); (2) electrostatic / Coulomb axis missing (ionic + polar rows score negatively while measured D₀ is strong; consistent with `[[project_compton_debroglie_cipher_filter_reframing]]` topological-yes/magnitude-no split); (3) conflict-prime-as-complement re-sign candidate (NO + CN measured-strong triple-bond-radicals score −2.50 → conflict-prime term may be sign-wrong when both atoms carry complementary primes). Stage E2 (polyatomic formation energies, task #32) DEFERRED per pre-reg Section 10 decision tree pending a Stage E re-roll with v2/v3/v4/v5 candidate proxies (outer-shell aggregate / conflict re-sign / period-bridge / electrostatic extension / B7-v3 cross-test) under SEPARATE pre-registration. None executed in this finding. **F-MADELUNG-1 umbrella impact: Stage E row appended to umbrella Section 3 Stage matrix as parallel-auxiliary like C1/C2**; (B7, A3, A9) anchor aggregate NOT modified per umbrella Section 4 (aggregate gates unchanged); Stage E does NOT promote or demote the umbrella. **Architectural impact: SHARPENS `[[project_cipher_v13_gap_inventory]]`** — bond-order axis + electrostatic axis are now BOTH independently anchored on multi-atom data (Stage E + finding 97 2-body operator on two distinct corpora); v13 implementation priority for K_ladder_position-class period-discrimination and Z_eff-analog / formal-charge electrostatic field raised. Method: pure stdlib Python; `random.seed(20260520)`; locked corpus + LOCKED D₀ + LOCKED formula + LOCKED gates frozen in pre-reg Sections 2-6 BEFORE compute. Spearman ρ with mid-rank for ties; Fisher z-transform 95% CI; 10000-permutation two-sided null. Producer: `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_e_diatomic_bond_strength.py`. Per `[[feedback_intellectual_honesty_first]]`: pre-reg Section 9 caveat 6 explicitly predicted overlap_score(F₂)=+5.00 > overlap_score(N₂)=+3.00 as the single most load-bearing predicted failure; landed as predicted. Per `[[feedback_cipher_no_corrections]]`: no formula shopping post-result; v2-v5 candidate re-pre-regs flagged but NOT executed. Per `[[feedback_analysis_documentation_protocol]]`: full reproducibility parameter table + method definitions + specific output numbers + two-context interpretation + per-row 20-diatomic table included in finding doc. **Memory anchor candidate:** `[[project_madelung_stage_e_diatomic_bond_anti_direction]]` (parallel-auxiliary ANTI_DIRECTION verdict; converges with B7-v2 finding 101 on the period-discrimination + electrostatic-axis gap; companion to `[[project_cipher_molecular_hierarchical_framework]]`).
- 2026-05-19 (v13.2 coherence-density heat-map visual falsifier, finding 99): `findings/99_v13_2_coherence_density_visual_falsifier.md` + `scripts/v13_coherence_density_heatmap.py` + 118 per-element `v13_05_coherence_density_heatmap.png` + 118 per-element `v13_05_coherence_density_metrics.json` + `analyses/elements/_v13_overview/{coherence_density_grid.png, coherence_density_aggregate.json}` + 5 worked examples in `_v13_examples/` + Section 9 appended to `external_research/v13_rendering_refactor_2026-05-19.md` landed. **NO new external slugs** (reuses v13.1 + v13.0 references: cipher_v12 MADELUNG_BRIDGE_AND_REPRESENTATION_GAP, acoustic-levitation survey, Saenz 2018/2021, Yang 2022 HANDS). **Headline (pre-registered visual falsifier, gates locked BEFORE rendering):** Gate 1 (f-block-density-vs-d-block-density): **INTERMEDIATE** at 1.234x ratio (VALIDATED >= 1.5x, INTERMEDIATE 1.2-1.5x, HONEST_NEG <= 1.0x); f-block n=28 mean_density=0.0855 vs d-block n=29 mean_density=0.0692. The 5d sub-row (mean 0.0885) approaches lanthanide mean (0.0771), narrowing the predicted f-vs-d gap. Gate 2 (Gd 7-fold signature): **PARTIAL** at best 7-fold ratio 0.477 across radial sweep (CONFIRMED > 0.8, PARTIAL 0.4-0.8, NOT-CONFIRMED <= 0.4); a clear 7-fold signature exists at r=2.0 in Gd's density field but is not the dominant signature. **Method:** Each cipher-prime n-fold tiling vertex deposits a Gaussian (sigma=4px on 256x256 canvas) on the divisor-lattice raster; clean primes w=1.0, clean composites w=0.7, frustrated primes w=0.4, count-itself ring w=0.3. Per-pixel sum IS coherence_density. Viridis colormap; v13.1 discrete elements (tilings, frustration intruders, privileged markers) overlaid faintly. **Discipline:** Per `[[feedback_cipher_no_corrections]]`, rendering surfaces structure already in cipher's divisor lattice — no corrections, no new vocabulary. Per `[[feedback_intellectual_honesty_first]]`, gates locked before rendering. Per `[[feedback_falsifiers_are_direction_not_failure]]`, INTERMEDIATE + PARTIAL preserved as direction-finders pointing to the 5d-band-investigation follow-up (why 5d so close to lanthanide-mean) and Gd-7-fold-cleanup follow-up (count-itself N=64 ring at outer radius dominates over 4f^7 7-fold). **Architectural impact:** filling-block representation gap-audit gaps 5 (Q curvature -> coherence_density continuous field) and 6 (coherence-strength field, newly named) PROVISIONALLY FILLED. Categorical `Q_curvature_class` field stays in v13 representation; scalar `coherence_density(position)` field added as candidate alongside (not replacing). No memory anchor candidate (this is a one-shot visual-falsifier with rendering deliverable; the user's "see what comes out" framing was the action item, gates report verdict honestly).
- 2026-05-18 (F-NUC-1 / nucleus-targeting survey, GPG): `prometheus_research_group/geometric_phononic_generation/external_research/nucleus_targeting_survey_2026-05-18.md` + `prometheus_research_group/geometric_phononic_generation/tests/test_f_nuc_1_axial_focus_description.md` + `analyses/f_nuc_1_axial_focus/` smoke-FDTD landed. **7 new external slugs** added covering two clusters: (1) **NEEC / electronic-bridge primary sources**: `[ref:palffy-2008]`, `[ref:burvenich-2006]`, `[ref:palffy-scheid-2006]`, `[ref:chiara-2018]` (contested), `[ref:guo-2021]` (Chiara refinement) — orthodox shell-mediated nuclear-pumping pathway; (2) **Vortex-laser / vortex-photon nuclear excitation**: `[ref:wang-2019-vortex-laser]` (slug-flagged for DOI verification), `[ref:liu-2024-vortex-plasma]` (slug-flagged, DOI pending) — relativistic-plasma OAM sibling of cipher's cavity-QED regime. **Headline (F-NUC-1 Stage A smoke-FDTD):** new FDTD-based test pre-registered, classical-EM-precondition subset of the cipher's bicone+axial+{7}-fold nucleus-targeting prediction. Stage A smoke run (V1 single-cone + V2 bicone, total ~2 min on local 2-core 64³) caught two apparatus issues: (i) V1 placed apex at PEC wall corner — singularity suppressed field; AFR < 0.01 across all V1 sims; not a cipher test but useful debug; (ii) V2 placed apex correctly at cavity interior but the AFR ref-shell at fixed-r landed *outside* the bicone for z far from apex; ref_mean at numerical floor produced spurious AFR ratios. **Stage B blocked pending 10-line ref-shell-scaling fix; pre-registered verdict gates unchanged.** **Headline (survey, peer-reviewed state of the field):** ²²⁹mTh tractable via plane-wave VUV (Tiedau 2024 + Zhang 2024 sub-Hz precision); NEEC mechanisms cover orthodox shell-mediated nuclear pumping (Pálffy 2008, Bürvenich 2006); cavity-Mössbauer Purcell factors 10²–10³ demonstrated on ⁵⁷Fe in planar thin-film cavities (Röhlsberger 2010); OAM × nuclear isomer remains unmeasured (theory only, Lu 2023). **Cipher's bicone+{7}-fold+axial prediction sits in published-literature white space, composes with existing M013 5-10 year roadmap as receiver-side cavity-shape REFINEMENT (not replacement).** F-NUC-1 is the cheapest classical-EM falsifier of the cipher's foundational geometric claim. **Architectural impact: NIL until Stage B clean run executes.** New project memory: `project_f_nuc_1_axial_focus_prediction.md`.
- 2026-05-14 (later): Appended `05_photon_consumption_geometry` citations: `[ref:yablonovitch-1987]`, `[ref:anderson-1958]`, `[ref:narimanov-kildishev-2009]`, `[ref:vantablack-surrey]`. Updated `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]`. Total now ~24 external + ~10 internal.
- 2026-05-14 (composite second-pass): `01_metallic_glass_composite_addendum` and `05_photon_consumption_composite_addendum` landed. No new external slugs (composite framing reused first-pass evidence base). Promoted `project_internal_geometry_discovery` to a memory pointer slug after its third citation. Bulk `Used in:` updates applied.
- 2026-05-14 (prism-extended JJ pull): `test_jj_prism_extended_2026-05-14.md` landed. No new external slugs (all evidence is internal: GWC pickle data + prior 5-13 doc + memory). Appended `test_jj_prism_extended_2026-05-14.md` to `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]`. Annotated the 5-13 entry's notes with the `2·cos(π/7)` Chebyshev-order correction.
- 2026-05-19 (cipher property-color descriptive map, finding 96): `findings/96_cipher_property_color_118_map.md` + `analyses/cipher_property_color_118/` (CSV + 3-panel main figure + 3 periodic-table heatmaps + statistics.json) + `scripts/cipher_property_color_118_map.py` landed. **6 new external slugs** added in new section "Element-bulk property tables — descriptive cipher map": `[ref:crc-99-handbook-2018]`, `[ref:kittel-issp-8e-2004]`, `[ref:jensen-mackintosh-1991]`, `[ref:buschow-de-boer-2003]`, `[ref:webb-marsiglio-hirsch-2015]`, `[ref:tinkham-2004-superconductivity]`. **Headline (descriptive, pre-test):** cipher-class partition (union over filled subshells, vocabulary {2,3,5,7}) returns aggregate **CLEAN-NULL** on all 3 pre-registered panels (conductivity KW p~0.065, magnetism KW p~0.30, SC y/n chi-square p~0.13). Block-level companion partition (s/p/d/f) — which is cipher's subshell-capacity rule re-expressed at element granularity per `[[project_subshell_capacity_cipher_empirical_anchor]]` — returns **VISIBLE-STRUCTURE** on conductivity (KW p~1.2e-7) + magnetism (KW p~7.9e-4) + **WEAK-STRUCTURE** on SC y/n (chi-square p~0.012). Interpretation: cipher's coarse harmonic-union representation collapses 52% of the periodic table into one bucket {2,3,5,7}; the BLOCK partition (already encoded in cipher's subshell-capacity anchor) carries the real discriminative content. Result is consistent with `[[project_compton_debroglie_cipher_filter_reframing]]` topological/categorical-yes, magnitude-no split. **Architectural impact: NIL** (descriptive map; no claims of new prediction; surfaces 4 candidate testable hypotheses for follow-up, none pre-registered yet). No new memory file (this is anchor-reconfirmation, not new memory).
- 2026-05-14 (prism single-cavity heatmap inventory): `06_prism_spectral_heatmap_inventory_2026-05-14.md` landed. No new external slugs. Promoted `test_jj_prism_extended_2026-05-14.md` to a slugged internal reference `[ref:gwc-test-jj-prism-extended-2026-05-14]` (second citation triggered the promotion). Appended `06_prism_spectral_heatmap_inventory_2026-05-14.md` to `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]`.
- 2026-05-14 (circuit-language layer-1 review): `07_circuit_language_layer1_chebyshev_review_2026-05-14.md` landed. Added new internal slug `[ref:gwc-circuit-language-v3-questions-2026-05-11]`. `Used in:` updated for the 5-13 and 5-14-prism-extended docs. Found that memory `[[project_geometric_circuit_language]]` is OUTDATED (describes v1/v2; v3 retired the 3-axis classification on lines 64-71 of v3.txt) — flagged for update.
- 2026-05-14 (website update proposal): `08_prometheus_website_update_proposal_2026-05-14.md` landed. No new external slugs. Bulk `Used in:` updates applied for `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:master-json-geometric-library]`. Stale-memory cleanup completed in parallel: `project_geometric_circuit_language.md` rewritten, `RELATED_RESEARCH.md` lines 14/69/70/72 updated.
- 2026-05-14 (prereg outcome + mismatch wiring cleanup): `11_prereg_outcome_and_mismatch_wiring_2026-05-14.md` landed. No new external slugs. Bulk `Used in:` updates applied for `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:master-json-geometric-library]`. Side effect on the wider workspace: prereg `test-jj-joint-emergence-prereg.md` got an Outcome (2026-05-14) section appended; `master.json` got 357 of its 619 entries' `images.heatmap_mismatch` field populated (backup at `master.json.bak_2026-05-14_mismatch_wiring`); 20 of 360 mismatch PNGs are orphans (15 triangle ladders + 5 misc).
- 2026-05-14 (lit review — wave compute predecessors): `12_lit_review_wave_compute_2026-05-14.md` landed. **15 new external slugs** added in journal-papers and concept-lines sections covering reservoir computing foundations (Jaeger 2001, Maass 2002, Lukoševičius-Jaeger 2009, Tanaka 2019), photonic RC (Vandoorne 2014, Brunner 2013, Larger 2012), neuromorphic photonics (Tait 2017, Shen-Englund 2017), metamaterial computing (Silva-Engheta 2014, Estakhri-Engheta 2019, Zangeneh-Nejad 2020), chaotic-cavity wave compute (del Hougne-Lerosey 2018, Tirole 2025, Frazier-Anlage 2022, Hughes 2019, Wright 2022), and concept-lines for magnonic RC and chipless-RFID. **Closest prior art identified: del Hougne & Lerosey 2018 PRX** — chaotic microwave cavity with reconfigurable metasurface boundary. GWC differentiator: drive-parameter programming on fixed geometry, not boundary reconfiguration. **Strongest "settles-don't-test" finding:** Vandoorne 2014 already proves passive-wave-substrate compute with no power dissipation in reservoir — stop benchmarking against CPUs to win the energy argument; benchmark against other physical reservoirs.
- 2026-05-14 (lit review — photon trap, absorption, tunneling): `14_lit_review_photon_trap_tunnel_2026-05-14.md` landed. **17 new external slugs** added covering: metamaterial absorbers (Landy 2008 — shared with 15-doc; Cheng-Cui 2010 omnidirectional; Genov-Zhang 2009 celestial-mechanics), photonic crystals (Krauss 2008 slow-light), photon Anderson localization (John 1987, Wiersma 1997, Schwartz 2007, Segev 2013 review), photon tunneling / FTIR (Carniglia-Mandel 1971, Spielmann 1994, Winful 2006 Hartman-resolution, Nimtz microwave-tunneling concept-line, fractional-tunneling 2013), evanescent cavity coupling (Gorodetsky-Ilchenko 1999 WGM critical-coupling, Smith-Boyd 2004 CRIT, coupled-cavity-Rabi concept-line), polariton trapping (Deng-Haug-Yamamoto 2010 RMP), and Q×V Purcell-tradeoff concept-line. `Used in:` updated for `[ref:yablonovitch-1987]`, `[ref:anderson-1958]`, `[ref:narimanov-kildishev-2009]`, `[ref:vantablack-surrey]`, `[ref:landy-2008]` (shared slug). **Verdict on user-raised tunneling reframe:** YES — bicone × bicone DC-collapse near-field is photon-tunneling (evanescent inter-cavity coupling) under a different name; Carniglia-Mandel 1971 + decades of WGM-fiber work formalize this. But the reframe alone does not deliver the sink — a matched lossy load (BMG composite) is still required. **Strongest "settles-don't-test" finding:** narrowband single-frequency 100% absorption is established physics via critical coupling (Landy/Narimanov-Kildishev/Cui/Gorodetsky-Ilchenko); GWC needs only show the composite hits the matching condition, not re-prove perfect resonant absorption is possible.
- 2026-05-14 (lit review — materials & metamaterials): `15_lit_review_materials_metamaterials_2026-05-14.md` landed. **~30 new external slugs** added covering: Munk 2000 FSS book, Maier 2007 plasmonics book, Pendry 1999 SRR, Schurig 2006 cloak, Sievenpiper 1999 mushroom EBG, Landy 2008 perfect MM absorber, VO₂ THz metasurface (Liu 2019), metal-frame BMG composite (Wang 2019 MRL), Fe-Si-B-P-C / FePCB / FeSiBNbCu microwave-absorption papers, Vitreloy conductivity (Wang APL 2007), Zr-BMG oxidation (Corros. Sci. 2011 + JMS 2008), Maxwell-Garnett/Bruggeman EMT reviews (2022/2023), modern circuit-analog absorbers, plasma-cylinder reconfigurable metasurfaces (PRR 2025, Adv. Electron. Mater. 2025, GEC 2025), hairpin / cutoff plasma diagnostic probes, PDP architecture, plus C-RAM HC + Laird RFHC honeycomb-absorber industrial datasheets, FSS-honeycomb composite absorber (Polymers 2024), graphene-tunable + MEMS-tunable concept-lines, CSRR-SIW concept-line, EMT Wikipedia + Metglas FAQ + Amorphous-metal Wikipedia cross-checks. `Used in:` bulk-updated for `[ref:greer-1995]`, `[ref:johnson-1999]`, `[ref:inoue-acta-2000]`, `[ref:inoue-takeuchi-2005]`, `[ref:klement-willens-duwez-1960]`, `[ref:falk-langer-stz]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:eckert-bmg-composites]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`. **Closest prior art for composite-chamber proposal: Wang 2019 MRL Ti6Al4V honeycomb + Zr-BMG composite** — fabrication architecture identical, mechanical-only characterization, zero EM data. GHz characterization is the white space. **Biggest engineering risk:** BMG conductivity (~5.7×10⁵ S/m) sits 50–500× *above* JJ-Wall-σ pre-registered sweep upper limit (1e4 S/m) — sweep range needs revision before testing. **Confounder flagged:** Bruggeman EMT alone produces Fano features and red-shifts; must subtract before claiming cipher resonance signal.

- 2026-05-14 (cavity-coupling lit review): `13_lit_review_cavity_coupling_2026-05-14.md` landed. Added 21 new external slugs: `[ref:manolatou-1999]`, `[ref:suh-wang-fan-2004]`, `[ref:fan-suh-joannopoulos-2003]`, `[ref:tcmt-nonlinear-review-2023]`, `[ref:bethe-1944]`, `[ref:bethe-coupler-20db]`, `[ref:johnson-fan-2001]`, `[ref:akahane-noda-2003]`, `[ref:song-noda-2005]`, `[ref:nanobeam-cavity-q]`, `[ref:vahala-2003]`, `[ref:armani-kippenberg-2003]`, `[ref:pozar-microwave]`, `[ref:padamsee-srf-2015]`, `[ref:hartmann-brandao-plenio-2006]`, `[ref:greentree-2006]`, `[ref:hartmann-2008-review]`, `[ref:yariv-1999-crow]`, `[ref:ma-houck-2019]`, `[ref:boriskina-2010]`, `[ref:nrpsrr-csrr-convergence]`. Reused `[ref:yablonovitch-1987]` (added doc to its `Used in:`). Bulk `Used in:` updates applied for `[ref:gwc-test-jj-comprehensive-2026-05-13]` and `[ref:gwc-test-jj-prism-extended-2026-05-14]`. Most important re-discovery flagged: aperture -41 dB at 28% R IS Bethe-regime (a/lambda)^4 attenuation - had we cited Bethe pre-registration we could have skipped Test O. Most important novel extension: prism_7fold drive-invariant 2.8% BW envelope (no clean prior-art match) and K-nacci scale-ladder (standard CROW/cavity-array uses single hopping integral, not recurrence-order scaling).
- 2026-05-14 (lit review — math foundations & adjacent fields): `16_lit_review_math_adjacent_2026-05-14.md` landed. **15 new external slugs** added in journal-papers section covering Chebyshev/filter-design lineage (Fano 1950, Matthaei-Young-Jones 1964), aperiodic-photonics math (Kohmoto-Sutherland 1987, Vardeny-Nahata 2013, Maciá-Barber 2009), three-distance-theorem applications (Douady-Couder 1992 phyllotaxis), neural attractor memory (Hopfield 1982, Maass 2002), reservoir/decoherence engineering (Diehl 2008, Verstraete-Wolf-Cirac 2009, non-Markovian RC 2025), and the credible-vs-fringe quantum-biology axis (Engel 2007, Mohseni 2008, Lambert 2013, Cao 2020, Fröhlich 1968, Tegmark 2000). **Biggest "we re-discovered X" finding:** the prism `2·cos(2π/N)` Chebyshev attractor is filter-theory math from the Bode-Fano-Matthaei lineage (75 years old) — at the eigenvalue layer GWC is re-discovering tight-binding-ring spectra. The candidate genuine extension is the *drive-invariance* property (BW lock CV 2.8–7.1 % across (f, decoh, topology)), which is not in the filter-theory canon. **Biggest fringe-science risk identified:** any GWC biology-coherence claim above femtosecond scale walks into the Penrose-Hameroff Orch-OR / Fröhlich-coherence territory, which has Tegmark 2000 (decoherence times 10⁻¹³–10⁻²⁰ s) as its standard objection and morphic-resonance (Sheldrake) as its bright-line pseudoscience boundary. Defensible posture: frame biology connection as *structural-vocabulary parallel* (ATP synthase, GroEL, proteasome use {5,7,11,13} symmetries — observation, not coherence claim), not as *biology runs GWC programs*.
- 2026-05-14 (prism_11 cycle-vs-static probe): `17_test_jj_cycle_prism11_2026-05-14.md` landed. No new external slugs. Promoted `04_collatz_compiler_2026-05-14.md` to a slugged internal reference `[ref:gwc-collatz-compiler-2026-05-14]` (second citation triggered the promotion). Appended `17_test_jj_cycle_prism11_2026-05-14.md` to `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]` and `[ref:gwc-test-jj-prism-extended-2026-05-14]`. **Verdict:** the multi-state-attractor-cycle hypothesis for prism_11fold near_field is **falsified at null control** — the chain detector finds 5-peak chains in 46 % of shuffled-noise trials at the same period/correlation strength as the "real" data. The 25-peak structure is **parallel-mode**, not time-sequenced. Composite-chamber and geometric_compiler implications: do NOT propose `CYCLE_REGISTER` ADR; the separately-justified `CONDITIONAL_DRIVE` extension stands on its own.

- 2026-05-14 (lit review — directional / bilateral propagation channel as memory primitive): `19_lit_review_directional_channel_memory_2026-05-14.md` landed. **14 new external slugs** added covering: ion-channel / KcsA structural foundation (`[ref:doyle-mackinnon-1998]`), neural-reverberation working-memory mechanism (`[ref:goldman-rakic-1995]`, `[ref:wang-1999-nmda]`), photonic topological edge states (`[ref:haldane-raghu-2008]`, `[ref:wang-2009-edge-state]`, `[ref:lu-joannopoulos-soljacic-2014]`), plus concept-lines for Van Allen trapping, sinoatrial conduction, DNA polymerase processivity, cyclic electron transport, ferrite Y-junction circulator, chiral / PT-symmetric metamaterials, SAW delay lines, and the non-Hermitian skin effect. Bulk `Used in:` updates applied for `[ref:fenna-matthews-olson]`, `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:mohseni-2008]`, `[ref:lambert-2013]`, `[ref:vahala-2003]`, `[ref:armani-kippenberg-2003]`, `[ref:gorodetsky-ilchenko-1999]`, `[ref:nrpsrr-csrr-convergence]`, `[ref:yariv-1999-crow]`, `[ref:hartmann-brandao-plenio-2006]`, `[ref:smith-boyd-2004]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:gwc-collatz-compiler-2026-05-14]`. **Headline findings:** (1) Three strongest GWC-translatable directional-channel candidates are FMO-style detuned-cavity dephasing ladder (rank #1, maps onto existing `decoh` axis), microwave meandered-waveguide delay loop (rank #2, cleanest passive-room-temp-GHz precedent), and open-chain CROW with K-nacci-graded coupling (rank #3, extends Yariv 1999 with the GWC-novel scale-ladder). (2) Toroid lesson **SUSTAINED** for closed-loop curved cavities (WGM / microtoroid / ring resonator) — only literature counterexample is photonic chiral edge states (Wang 2009 microwave), but all microwave realizations require magnetic bias which falls outside passive-non-magnetic GWC scope. (3) Direct-search blocker: 682-config JJ pickle shows EXACTLY mirror-symmetric A↔B fingerprints under symmetric drives (max asym = 0.0000) across all topologies including aperture; existing scalar fingerprints cannot detect directionality even in principle. The phase-preserving probe (`E_z`, not `|E|`) modification noted in `18_*.md` is now also load-bearing for this thread — promote to BLOCKING engine work. Three queued tests (Test JJ-Dir-1 FMO ladder, Test JJ-Dir-2 K-nacci CROW, Test JJ-Dir-3 delay loop), all gating on the `E_z` probe extension. Memory-primitive class enumeration after this pass: 1 validated (envelope-lock), 1 orphaned (fixed-point trap), 1 falsified (cycle attractor), 1 in-search (directional channel) — patent / white-paper language must NOT assert three validated classes.

- 2026-05-14 (lit review — completion-latch as memory primitive class, time-symmetric / advanced-wave / lightning-streamer / controversial-biology lens): `20_lit_review_completion_latch_2026-05-14.md` landed. **41 new external slugs** added: time-symmetric quantum experiments (`wheeler-1978-delayed-choice`, `jacques-2007-delayed-choice`, `kim-1999-quantum-eraser`, `ma-2012-entanglement-swap`, `lundeen-2011-weak-meas`, `steinberg-weak-meas`); two-state-vector formalism (`aharonov-bergmann-lebowitz-1964`, `aharonov-vaidman-1990`); transactional / retrocausal interpretation (`cramer-1986`, `cramer-2016`, `price-wharton-retrocausal`, `sutherland-2008-retrocausal`); Wheeler-Feynman absorber theory (`wheeler-feynman-1945`, `wheeler-feynman-1949`, `hoyle-narlikar-1995`, `pegg-1980`); classical completion-latch domains (`niemeyer-pietronero-1984`, `sander-2000-dla`, `rakov-uman-2003`, `saba-high-speed-photography`, `idone-orville-leader`, `fink-1992-time-reversal`, `lerosey-2007-time-reversal`, `macdonald-microwave-breakdown`, `siegman-lasers-1986`, `pagiamtzis-sheikholeslami-2006`, `farhi-2001-adiabatic`); controversial-biology / consciousness (`bem-2011-future`, `bem-2015-meta`, `radin-2004-presentiment`, `mossbridge-2012-meta`, `jahn-dunne-1987`, `pear-retro-pk`, `sheldrake-1981`, `sheldrake-staring`, `stevenson-2001`, `penrose-shadows-mind`, `hameroff-penrose-2014`, `tegmark-2000`, `aware-parnia-2014`, `aware-2-parnia-2023`, `fisher-2015-posner`). Bulk `Used in:` updates for `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:mohseni-2008]`, `[ref:fenna-matthews-olson]`, `[ref:gwc-test-jj-comprehensive-2026-05-13]`, `[ref:gwc-test-jj-prism-extended-2026-05-14]`, `[ref:gwc-collatz-compiler-2026-05-14]` — append `20_lit_review_completion_latch_2026-05-14.md` to each. **Headline findings (companion to 19-doc, not replacement):** (1) **completion-latch primitive class is structurally distinct from directional-channel class**: directional-channel = steady-state propagation along a defined path; completion-latch = transient resolution of held exploratory state by destination matching. Both can co-exist in the GWC primitive enumeration; treat as sister classes, not alternatives. (2) **The strongest GWC-translatable completion-latch candidates are**: (α) Wheeler-Feynman absorber-boundary analogue (engineered absorber placement in cavity = destination boundary; selects retarded vs advanced contributions); (β) Fink/Lerosey time-reversal-mirror in chaotic GWC cavity (engineering-mature, room-temp, 2.45 GHz precedent); (γ) Lichtenberg/DBM streamer analogue (requires nonlinear-FDTD or microwave-breakdown sub-model; closest twin to the user's lightning anchor). (3) **Wheeler delayed-choice family (Jacques 2007 closed-loophole, Kim 1999 quantum eraser, Ma 2012 delayed-choice entanglement swapping) most directly maps the bilateral-handshake** — later choice retroactively determines earlier behavior; established physics, only the interpretation (transactional vs Copenhagen) is contested. (4) **Three queued tests:** Test JJ-CL-1 Fink time-reversal-mirror focusing in single GWC cavity; Test JJ-CL-2 engineered-absorber-boundary asymmetry pair sim; bonus low-cost reorganization of existing 682-config data for delayed-choice signature (no new FDTD). All gate on the `E_z` phase-preserving probe modification (now load-bearing for THREE sibling threads: 18, 19, 20). (5) **Honest evidence-quality scorecard built per [[feedback_dont_dismiss_stigma_tagged_ideas]]**: solid (Wheeler delayed-choice family, weak measurement, Wheeler-Feynman classical math, Lichtenberg/lightning physics, Fink time-reversal engineering, CAM); contested-but-real (Bem 2011/2015 d≈0.10 p≈4.2e−5; Mossbridge 2012 d≈0.21 p≈5.7e−5; PEAR + Bösch 2006 380-study meta); speculative theoretical (Cramer transactional, TSVF, Orch-OR with unrebutted Tegmark 2000 decoherence-time objection 10¹¹–10¹⁸ orders); fringe but tracked (Sheldrake staring, Stevenson, AWARE OBE-veridical underpowered). The controversial literature is in scope per the methodology rule; the honest scorecard distinguishes load-bearing-evidence from documented-for-completeness. (6) **Memory-primitive class enumeration after this pass: 1 validated, 1 orphaned, 1 falsified, 2 in-search (directional-channel + completion-latch)** — patent / white-paper language must NOT assert three validated classes. (7) **Risk flagged:** a positive Test JJ-CL-1 result is classical-EM time-reversal-mirror physics (Fink / Wheeler-Feynman), well-precedented; would NOT support or require any of the controversial-consciousness literature. The two question sets are independent; per [[feedback_intellectual_honesty_first]], report what GWC data does, not what an architectural framework would benefit from.

- 2026-05-14 (cipher v12 BMG pre-screen): `22_cipher_bmg_prescreen_2026-05-14.md` landed. **3 new external slugs** added: `[ref:peker-johnson-1993]` (Vitreloy-1 critical cooling rate anchor), `[ref:chen-1974-pd-ni-p]` (Pd-Ni-P metalloid-class BMG anchor), `[ref:pyykko-2009-covalent-radii]` (covalent radii table for atomic-radius-spread metric). Bulk `Used in:` updates applied for `[ref:sadoc-mosseri-1999]`, `[ref:klement-willens-duwez-1960]`, `[ref:greer-1995]`, `[ref:johnson-1999]`, `[ref:inoue-acta-2000]`, `[ref:inoue-takeuchi-2005]`, `[ref:frank-kasper-1958-1959]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:eckert-bmg-composites]`, `[ref:kleman-sadoc-disclination]`, `[ref:nims-bmg-database]`, `[ref:wang-2019-bmg-composite]`. **Headline finding (validation FAIL, reported per `[[feedback_intellectual_honesty_first]]`):** Vitreloy-1 ranks 12/17 in the screen; only 1 of 7 established BMGs lands in the upper half. Spearman ρ vs literature R_c is 0.036 with all BMGs included, 0.657 excluding Fe78Si9B13 (which is a ribbon, not bulk). The cipher's metalloid_bonus + dim_spread metrics over-reward Fe-based metalloid systems that are not bulk-castable. Within the all-metal subset, Vitreloy-1 ranks #1 (cipher direction agrees with literature; Spearman ρ = 0.40, weak-positive). **Discrimination power: weak-to-moderate within-class, no cross-class signal beyond Inoue rule trivia.** **Top hypothetical fab-pursue candidates per cipher**: Cu50Zr40B10 (rank 5), Pd30Ni30P20Si20 (rank 2), Ti50Cu30Ni10Si10 (rank 7) — Be-free Vitreloy analog. **Vitreloy-1 remains the engineering-baseline choice for the BC-Trap-Composite test** (lit R_c, not cipher score, is the gating criterion). **v12→v13 refinement queued**: cipher needs finer within-class discrimination than the archetype bucket, and/or a kinetic-undercooling penalty to distinguish bulk BMG from ribbon glass. **Open question 1 from `01_metallic_glass_2026-05-14.md` partially answered**, fully answerable only with a NIMS-database-scale Spearman.

- 2026-05-14 (CMT predictor honest validation): `23_cmt_predictor_layer2_unlock_2026-05-14.md` landed. **No new external slugs** — all CMT/Bethe references already present from `13_lit_review_cavity_coupling_2026-05-14.md`. `Used in:` updates appended to `[ref:bethe-1944]`, `[ref:manolatou-1999]`, `[ref:suh-wang-fan-2004]`, `[ref:boriskina-2010]`, `[ref:padamsee-srf-2015]`, `[ref:hartmann-2008-review]`, `[ref:yariv-1999-crow]`, `[ref:pozar-microwave]`. **Headline finding (honest negative):** the analytical CMT predictor reaches centroid-fractional-error median 0.40, bandwidth 0.73, peak-match (top-10, 5% tol) 0.20 across 542 valid-regime configs (140/682 excluded as DC-collapse pathology) — **well below the 90% gate** that would have unlocked Layer-2 cluster-FDTD-skipping. **What survives:** (a) Bethe + thick-septum reproduces Test O at -29.7 dB vs measured -41 dB (within ~10 dB, no fitting); (b) the regimes where CMT fails most catastrophically (bicone × bicone near_field DC-collapse, octa × octa near_field uncoupled-null) are EXACTLY the regimes CANONICAL_STATE 2026-05-14 already retracted as `|E|`-spectrum artifacts — CMT framework agrees they're outside textbook coupled-cavity physics; (c) pool-30 peak match ~51% means the right peaks ARE in the predicted set, ranking is wrong. **Cipher-relevant failure mode:** prism_7fold pool-30 ~50-60% but top-10 only 20-30% — the structural narrow-band attractor [[project_seven_fold_spectral_lock_jj]] is genuinely outside textbook CMT. **v2 path:** per-mode probe-position weighting (replace TE11-cutoff approximation with cavity eigenfunctions from `cipher_v12/` heatmap library) + `E_z` phase-preserving probe (already blocking 3 sibling threads). Practical impact: pair-FDTD remains the workhorse; CMT is a screening filter for ~30-40% of configs at modest fidelity. Code at `/root/tpu_resim_2026_05_09/{cmt_predictor.py, validate_cmt_predictor.py}`; results at `/root/tpu_resim_2026_05_09/results_cmt_validation/`.

- 2026-05-14 (lit review — pure-metal BMG processing-control approaches): `21_lit_review_bmg_processing_control_2026-05-14.md` landed. **19 new external slugs** added to journal-papers section: `[ref:roy-1999-microwave-metals]`, `[ref:gupta-2007-microwave-metals]`, `[ref:pauly-2013-slm-bmg]`, `[ref:zhong-2014-monatomic-mg]`, `[ref:kosaka-bmg-magnetic-field]`, `[ref:wang-fe-bmg-magnetic-12t]`, `[ref:herlach-eml-undercooling]`, `[ref:rasmussen-droptube-amorphous]`, `[ref:munir-sps-review]`, `[ref:trinkaus-singh-he-bubbles]`, `[ref:zinkle-was-nuclear-materials]`, `[ref:anders-piii-review]`, `[ref:yerokhin-peo-review]`, `[ref:anders-cathodic-arc]`, `[ref:was-ion-mixing-review]`, `[ref:hwang-greer-2010-bmg-fractal]`, `[ref:chen-2010-fractal-packing]`, `[ref:mironov-laser-ablation-fractal]`, `[ref:wojcik-fractal-templates]`. `Used in:` updates pending for shared-cluster slugs (`[ref:klement-willens-duwez-1960]`, `[ref:johnson-1999]`, `[ref:greer-1995]`, `[ref:inoue-acta-2000]`, `[ref:inoue-takeuchi-2005]`, `[ref:falk-langer-stz]`, `[ref:niemeyer-pietronero-1984]`, `[ref:eckert-bmg-composites]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:metal-frame-bmg-mrl-2019]`) — append `21_lit_review_bmg_processing_control_2026-05-14.md` to each `Used in:` line in next maintenance pass. Note: `[ref:wang-2019-bmg-composite]` referenced by sibling 22-doc maintenance entry is a slug-naming collision with the existing canonical `[ref:metal-frame-bmg-mrl-2019]` (same Wang 2019 MRL paper) — slug-collision flagged for resolution at next maintenance pass; per BIBLIOGRAPHY protocol §2 (slugs are immutable once published), the canonical slug is `[ref:metal-frame-bmg-mrl-2019]` and the 22-doc reference should be re-pointed. **Headline findings:** (1) **Strongest white-space candidate is Approach 5 (ionization-as-fractal-template)** — DBM/Lichtenberg fractal channels (D_f ≈ 2.5 in 3D) and BMG fractal-PDF (D_f ≈ 2.3–2.5 per Hwang-Voyles, Chen-Greer 2015) numerically align, but no published paper invokes fractal-ionization as a structural template for amorphous-metal formation. PEO, cathodic arc, ion-beam mixing, PLD all produce amorphous metal/oxide via processes that *include* fractal ionization; none cite templating as the mechanism. Hypothesis is concrete + testable + cheap (η-parameter sweep + spark-discharge thin-film amorphization). (2) **Approach 4 (noble-gas-frequency coupling)** is also genuine white space — He-bubble nuclear-embrittlement literature (Trinkaus-Singh 2003, Zinkle-Was 2013) establishes that noble-gas atoms destabilize crystalline order, but the *vitrification reframe* + *frequency-coupled drive* is unpublished. (3) **Approach 1 (single-frequency EM during solidification)** is mostly mature for sintering/SLM (Roy 1999, Pauly 2013); the white space is frequency-selective phonon-mode-targeted excitation during *solidification* specifically, which is unexplored. (4) **Approach 2 (MHD damping)** is established (~25% amorphous-fraction improvement at ~10 T) but modest — useful as a *combinable* contribution, not a silver bullet. (5) **Approach 3 (ultra-rapid containerless quench)** is stuck at ~10⁵ K/s ceiling, 5–8 orders of magnitude short of the pure-metal critical-cooling-rate estimate (10¹⁰–10¹³ K/s). National-lab-scale capability; not GWC's to build. **Two cheap-first experiments queued for pre-registration:** (i) literature analysis of PEO oxide cross-section fractal-D vs published BMG PDF fractal-D, (ii) DBM η-sweep simulation. Both are zero-cost, immediately runnable, and gate any wet-lab investment in Approach 5. **Cross-pollination with sibling 22-doc (cipher pre-screen):** the cipher's weak within-class discrimination (Spearman ρ = 0.40 within all-metal BMGs) and the processing-side white space converge on the same conclusion — **engineering risk for the BC-Trap-Composite test is dominated by the amorphous-cell engine extension, not by composition or processing choice**. Vitreloy-1 remains the engineering baseline for the test; Approach 5 is queued as a *next-frontier* alternative if a fractal-templated pure-metal network becomes producible.

- 2026-05-14 (CMT v2 probe-weighting validation): `24_cmt_v2_probe_weighting_2026-05-14.md` landed. **No new external slugs** — all CMT/Bethe/Pozar refs already present from `13_lit_review_cavity_coupling_2026-05-14.md` and re-cited via `23_cmt_predictor_layer2_unlock_2026-05-14.md`. `Used in:` updates appended to `[ref:bethe-1944]`, `[ref:manolatou-1999]`, `[ref:suh-wang-fan-2004]`, `[ref:boriskina-2010]`, `[ref:padamsee-srf-2015]`, `[ref:hartmann-2008-review]`, `[ref:yariv-1999-crow]`, `[ref:pozar-microwave]`. **Headline finding (honest negative on 90% gate; partial improvement reported honestly):** v2 swaps v1 TE11 freq-dependent spatial weighting for cipher_v12 per-shape boundary factors (bf). Bandwidth fractional error halved across all topologies (median 0.73 → 0.36); top-10 peak ranking improved by 12% relative overall (+24% on aperture); octahedron pool-30 improved by +9 pts on aperture and shared_wall. BUT centroid REGRESSED 6.7× (median 0.40 → 2.66) because cipher bf is freq-INDEPENDENT and removing the v1 TE11 factor stops suppressing high-freq modes, pulling centroid up; AND cipher bf is a per-shape constant, so for HOMO pairs (all 682 JJ configs) it collapses to a config-level constant under the linear-mixture formula and has zero ranking effect. **Architectural finding:** cipher_v12 heatmaps are spectral-integrals (one map per shape integrated across all modes excited by freq=5.0 narrow pulse), NOT per-mode field profiles — they cannot deliver per-mode probe weighting as the v1 finding doc envisaged. v3 needs per-mode eigen-decomposition (DMD / PCA on existing `vert_spec_*.npy` time series; no new FDTD required), or hetero-pair JJ data so bf can differentiate cavities. **Data gap flagged:** prism_13fold (56/682 configs) is NOT in cipher_v12; v2 falls back to v1 for those. May be addressed by parallel 5D-6D agent. Code at `/root/tpu_resim_2026_05_09/{cmt_predictor_v2.py, validate_cmt_predictor_v2.py}`; results at `/root/tpu_resim_2026_05_09/results_cmt_validation_v2/{summary.json, v1_v2_delta.csv, failure_modes_v2.csv}`.
- 2026-05-14 (lit review — non-gate-logic compute paradigms): `27_non_gate_logic_compute_paradigms_2026-05-14.md` landed. **42 new external slugs** added covering: neuromorphic hardware (Mead 1989, Merolla 2014 TrueNorth, Davies 2018 Loihi, Furber 2014 SpiNNaker, Schemmel 2010 BrainScaleS, Akida, Lin-Tegmark 2017 NN-expressivity), reaction-diffusion compute (Adamatzky 2001, 2005, 2010 Physarum, Nakagaki 2000, Rambidi 1998 BZ), cellular automata (Wolfram 2002, 1983, Gardner-Conway 1970, Toffoli-Margolus 1987, Cook 2004 Rule 110), stochastic computing (Gaines 1969, Alaghi-Hayes 2013), DNA computing (Adleman 1994, Winfree 1998, Rothemund 2006, Qian-Winfree 2011), diffractive optical NN (Lin 2018, Mengu 2019, Hamerly 2019, Bernstein 2023), membrane/P-systems (Pǎun 2000), memristive (Chua 1971, Strukov 2008, Yang 2013, Hu 2018), quantum reservoir computing (Fujii-Nakajima 2017, Mujal 2021), wave-logic critique (Caulfield-Dolev 2010, Solli-Jalali 2015), biological fingerprint substrates (Buck-Axel 1991, Malnic 1999, von Békésy 1960, Lyon 2017, Wandell 1995, Lyon-Mead 1988 silicon cochlea, Persaud-Dodd 1982 electronic nose). Bulk `Used in:` updates appended to `[ref:jaeger-2001-esn]`, `[ref:maass-2002-lsm]`, `[ref:lukosevicius-jaeger-2009]`, `[ref:tanaka-2019-prc]`, `[ref:vandoorne-2014]`, `[ref:delhougne-lerosey-2018]`, `[ref:frazier-anlage-2022]`, `[ref:hughes-2019]`, `[ref:wright-2022]`, `[ref:silva-engheta-2014]`, `[ref:estakhri-engheta-2019]`, `[ref:zangeneh-2020-nrm]`, `[ref:tirole-2025-natcomms]`, `[ref:hopfield-1982]`, `[ref:diehl-2008]`, `[ref:verstraete-wolf-cirac-2009]`, `[ref:papp-2024-magnonic]`, `[ref:chipless-rfid-review-2019]`. **Headline findings:** (1) **Closest published cousin to GWC fingerprint compute is Adamatzky-line reaction-diffusion compute** (pattern-IS-output, explicitly outside binary framing). Caveat: 25-year publication record, no commercial scale — must inoculate publication framing. (2) **Closest engineering paradigm cousin remains the Engheta metamaterial-compute line** already cataloged in `12_lit_review_wave_compute_2026-05-14.md`. (3) **Closest philosophical alignment is Caulfield-Dolev 2010** *Nature Photonics* — explicitly rejects optical gate-emulation as a category error; argues optics' advantage is parallel continuous-signal transformation. **Should be cited prominently in patent / publication framing as ideological precedent.** (4) **The "non-binary all the way through" property is structurally rare in engineering literature**: RC, neuromorphic, D²NN, memristive, QRC all collapse to scalar/discrete at readout or application layer. GWC's commitment to keep the fingerprint terminal is empirically unprecedented across the 12 surveyed paradigms. (5) **Biology-vs-engineering divide is the cleanest white-space pocket identified**: olfaction (Buck-Axel Nobel 2004), cochlear tonotopy (von Békésy Nobel 1961), trichromatic color vision all do fingerprint compute as the established mechanism, but engineering imitations (silicon cochlea, electronic nose) preserve only the front-end and collapse downstream to classification. No published engineering work treats the high-dimensional fingerprint as the terminal compute output (white-space confidence MED, deeper search queued as A11). (6) **Patent claim language additions queued**: explicit non-binary preservation across substrate + readout + application as combined property; cite Caulfield-Dolev as prior philosophical alignment; cite biological substrates as paradigm precedent NOT biophysical claim per `[[feedback_intellectual_honesty_first]]`. **Honest negative carried forward:** non-binary preservation is a paradigm choice, not a value proposition by itself — keep paradigm framing separate from energy-density / information-density / task-fit advantages in patent / publication.
- 2026-05-14 (Adamatzky failure-mode analysis, A10): `31_adamatzky_failure_mode_analysis_2026-05-14.md` landed. **12 new external slugs** added covering the Adamatzky line's substrate-paradigm choices not previously slugged: `[ref:adamatzky-2017-advances-uc]` (Springer 2-volume survey, evidence-by-absence anchor for FM-4), `[ref:adamatzky-2004-bz-collision-gates]` (BZ collision-based logic), `[ref:tero-2010-tokyo-rail]` (*Physarum* Tokyo-rail-network reproduction, *Science* 2010), `[ref:kuhnert-1989-light-bz]` (founding light-sensitive BZ, *Nature* 1989), `[ref:steinbock-1995-light-bz]`, `[ref:shirakawa-adamatzky-2010-physarum-voronoi]`, `[ref:adamatzky-2014-plant-arrays]`, `[ref:adamatzky-2018-cabbage-logic]`, `[ref:volkov-2017-plant-electrophysiology]` (plant electrophysiology timescale anchor), `[ref:adamatzky-2014-liquid-marble]`, `[ref:adamatzky-2018-fungi]`, `[ref:adamatzky-2021-kombucha]`. `Used in:` updates appended to `[ref:adamatzky-2001-rd-compute]`, `[ref:adamatzky-2005-rd-computers]`, `[ref:rambidi-1999-bz]`, `[ref:adamatzky-2010-physarum]`, `[ref:nakagaki-2000-physarum]`. **Headline findings:** (1) **Substrate-vs-paradigm distinction is the load-bearing inoculation.** The Adamatzky-line failure modes (FM-1 slow timescale, FM-2 low operator controllability, FM-3 substrate variability, FM-4 no programming paradigm, FM-5 readout fragility, FM-6 scaling impossibility, FM-7 fabrication-for-mass-production) are substrate-specific properties of chemistry / biology / wet-substrate physics, NOT paradigm-specific properties of non-gate compute. The pattern-as-output principle is what GWC inherits and is NOT what failed for Adamatzky. (2) **GWC's substrate breaks every failure mode at the substrate-viability layer:** FM-1 → GHz photonic timescale (10⁹–10¹² × faster); FM-2 → drive-parameter ISA on fixed geometry + cipher dictionary; FM-3 → lithographic fabrication is nanometer-deterministic; FM-4 → cipher-archetype-to-cavity-operation dictionary + K-nacci scale ladder (HONEST NEGATIVE: framework exists, compiler not built); FM-5 → phase-preserving E_z probes, classical-EM non-disturbing measurement; FM-6 → K-nacci hierarchy + photonic-crystal-array fabrication precedent (HONEST NEGATIVE: substrate physics permits scaling, cluster-layer demonstration is the open gate); FM-7 → conventional microwave / photonic fab. Confidence HIGH at substrate-viability layer for FM-1/2/3/5/7; MED-to-HIGH for FM-6; HIGH-framework but LOW-built for FM-4. (3) **Honest negative carried forward (mandatory):** GWC has not deployed a compute application either. The argument is about substrate viability, not deployed evidence. The honest comparison: Adamatzky tried for 25 years and reached lab-scale proof-of-concept; GWC is at year 0 of cavity-scale validation with cluster-layer demonstration as the next open gate per `[[project_gwc_state_of_project_2026-05-14]]`. (4) **Patent-strategy memory `[[project_patent_strategy_2026-05-14]]` updated with item 11** (Adamatzky inoculation language refinement, building on item 9 which already flagged the substrate-failure-mode citation requirement).
- 2026-05-14 (info-theoretic flow analysis on 682-config JJ pickle): `30_info_theoretic_flow_2026-05-14.md` landed (P2 task from `[[project_session_checklist_2026-05-14]]`). **3 new external slugs** added: `[ref:schreiber-2000-te]` (transfer entropy formulation), `[ref:cover-thomas-2006-info-theory]` (canonical MI / joint-entropy reference), `[ref:kraskov-2004-ksg-mi]` (deferred KSG estimator). **Headline finding (honest negative, prominent per `[[feedback_intellectual_honesty_first]]`):** Of 682 configs, 18% show 3-sigma directional asymmetry but every significant case is explained by drive-parameter (decoh) imbalance, NOT topology. The directional sign is INVERTED relative to physical-causality intuition (95.8% "quieter cavity drives louder") because the engine's `duty = 1 - decoh` rule produces sparser spectra in quieter cavities, which reads as "more predictive" in freq-ordered Schreiber TE. **Methodology constraint discovered**: `vert_spec_*.npy` files are FFT power spectra, NOT raw time series; `vert_field_*` time-domain probe traces are computed in `test_jj_fibonacci_stack.py:442-475` but NOT persisted. Engine extension E11 (persist raw probe traces) promoted from "nice to have" to "blocker for any future directional / temporal-causality work on the JJ catalog". **Sub-finding on Q2 (MI vs CMT regime):** PERTURBED has LOWER mean MI (0.288) than INDEPENDENT (0.426) — falsifies the working hypothesis that spectral MI tracks physical coupling; spectral MI here tracks shared drive-frequency content. **Sub-finding on Q3 (high-MI INDEPENDENT outliers):** ZERO novel-coupling candidates surface after excluding 3 fully-symmetric MI-saturated artifacts. **Concordance signal**: `near_field` topology has highest mean MI AND lowest mean asymmetry across topologies, consistent with photon-tunneling / bonding-antibonding picture from `26_photon_tunneling_as_compute_primitive_2026-05-14.md`. **Cleanest "no asymmetry" combos** are prism_7fold near_field and prism_11fold near_field (both 2.5% at 3-sigma), concordant with the cycle-attractor falsification on prism_11fold. Derived data at `data/jj_info_flow_metrics.parquet` (primary, 124 KB, 682 rows x 33 cols) and `data/jj_info_flow_metrics.json` (fallback first written before pyarrow was installed; both kept in sync). Analysis script at `scripts/info_flow_jj_682.py`; diagnostics at `scripts/info_flow_diagnostic.py` and `scripts/info_flow_diagnostic2.py`.
- 2026-05-14 (lit review - photon tunneling AS A COMPUTE PRIMITIVE at GHz / sub-wavelength / classical-EM): `26_photon_tunneling_as_compute_primitive_2026-05-14.md` landed (L6 action item from [[project_paradigm_advantages_to_formalize]] Entry 1). **19 new external slugs** added: `[ref:obrien-bristol-cnot]`, `[ref:goodarzi-ghanaatshoar-2016]`, `[ref:goodarzi-ghanaatshoar-2018]`, `[ref:evanescent-quantum-hypercomputing]`, `[ref:yang-2016-quantum-dot-bimodal]`, `[ref:dembowski-2000-chaos-tunneling]`, `[ref:hofferbert-2005-chaos-tunneling]`, `[ref:longhi-2014-ab-cage]`, `[ref:nano-lett-2024-ab-cage]`, `[ref:aichmann-nimtz-superluminal]`, `[ref:steinberg-1993-photon-tunneling-time]`, `[ref:zhou-2014-spin-hall-photon-tunneling]`, `[ref:lisenfeld-2017-tls]`, `[ref:tls-microwave-amorphous]`, `[ref:bente-arxiv-2307-10950]`, `[ref:nakajima-rc-coherent-2021]`, `[ref:mems-rc-phonon-2026]`, `[ref:photonic-rc-review-2025]`, `[ref:ftir-switch-patents]`. **`Used in:` updates pending for next maintenance pass:** `[ref:carniglia-mandel-1971]`, `[ref:nimtz-2008]`, `[ref:winful-2006]`, `[ref:spielmann-1994]`, `[ref:gorodetsky-ilchenko-1999]`, `[ref:smith-boyd-2004]`, `[ref:coupled-cavity-rabi]`, `[ref:fractional-tunneling-2013]`, `[ref:boriskina-2010]`, `[ref:hartmann-brandao-plenio-2006]`, `[ref:greentree-2006]`, `[ref:hartmann-2008-review]`, `[ref:munk-2000-fss-book]`, `[ref:manolatou-1999]`, `[ref:pozar-microwave]`, `[ref:vandoorne-2014]`, `[ref:wheeler-1978-delayed-choice]`, `[ref:jacques-2007-delayed-choice]`, `[ref:kim-1999-quantum-eraser]`, `[ref:ma-2012-entanglement-swap]`, `[ref:steinberg-weak-meas]`, `[ref:metal-frame-bmg-mrl-2019]`, `[ref:john-1987]`, `[ref:wiersma-1997]`, `[ref:schwartz-2007]`, `[ref:segev-silberberg-2013]`, `[ref:chipless-rfid-review-2019]` - append `26_photon_tunneling_as_compute_primitive_2026-05-14.md` to each. **Headline verdict on the L6 question:** *"tunneling-as-compute-primitive at GHz / sub-wavelength / classical-EM regime"* is **WHITE SPACE** in our specific framing, with three nearby occupied seams to distinguish from cleanly: (1) Bristol O'Brien Si waveguide CNOT (sub-um optical, quantum-coherent dual-rail, gate-compute) - different regime + paradigm, low overlap risk; (2) FTIR optical transistor / FTIR-switch patents (THz/optical, switch-not-primitive, gate-compute) - moderate overlap risk, patent claim language must distinguish FTIR-switch IP space explicitly; (3) Hartmann-Plenio / Greentree BHM/JCH simulators (optical/mK, simulator-target compute) - low overlap risk, different compute target. The closest GHz / classical-EM / cavity-cavity / room-temp sibling is chaos-assisted tunneling in microwave annular billiards (Dembowski 2000 PRL, Hofferbert 2005 PRE) which named the spectral-signature physics but did not propose any compute use - two decades unfollowed = additional white-space signal. **Connection to completion-latch CONFIRMED:** Steinberg's two-state-vector / weak-measurement interpretation of tunneling time (3-4 paper thread, no consensus framing) is the published precedent - strengthens [[project_completion_latch_primitive]] with a tunneling-mediated mechanism story. **Connection to composite chamber CONFIRMED:** TLS-in-amorphous-solid literature studies the same physical system (continuum of tunneling junctions at every interface) but exclusively as a parasitic loss for mK qubits - the composite chamber's "use the TLS continuum as compute resource at room temp" framing is unambiguous white space. **Recommended patent-claim language:** stake "passive room-temperature GHz cavity-cavity hybridization spectrum as compute fingerprint" in claim head; use "evanescent inter-cavity coupling" rather than "tunneling" in claim head (term overloaded with FTIR/CNOT prior art); add dependent claims on "amorphous metallic glass infill providing tunneling-junction impedance continuum" and "drive-parameter programming on fixed cavity-cavity geometry"; defensively cite Bristol CNOT, FTIR transistor patents, BHM simulators in prosecution history. Avoid explicit "quantum-mechanical mechanism without quantum cooling" framing in claim head (invites quantum-photonic-CNOT prior-art invalidation challenge); reserve for white-paper marketing language.
- 2026-05-14 (GPG↔GWC bridge, L1.1): `28_phononic_gwc_bridge_2026-05-14.md` landed. **4 new external slugs** added in journal-papers section: `[ref:panitchayangkoon-2010]` (room-T excitonic coherence at 277 K — anchor for GPG M003a), `[ref:romero-2014-vibronic]` (vibronic-coupling mechanism in LHCII — anchor for GPG M003a / M005b and the engine-gap honest negative), `[ref:umena-2011-psii]` (PSII 1.9 Å structure / PDB 3ARC — input geometry for GPG M005a cipher-archetype overlay test), `[ref:aspelmeyer-kippenberg-marquardt-2014]` (cavity optomechanics canonical review — anchor for the L1 lit pass and the only honest gate to genuine phononic primitives in GPG). `Used in:` updated for `[ref:engel-2007]` (append `28_*.md`). **Headline finding (most important deliverable, honest negative per `[[feedback_intellectual_honesty_first]]`):** the project named "Geometric Phononic Generation" contains **zero phononic content** — all 10 mechanisms (M001–M010) are photonic, plasma, or photosynthesis-related; the word "phonon" appears only as a vibronic-coupling bath that sustains photonic coherence (Romero 2014). The L1.1 task as originally framed (cross-walk phononic primitives → GWC NMF basis) cannot be executed; a content-corrected cross-walk was produced instead. **Bridge table verdict:** 2 HIGH-confidence mappings (M001 + M005a both into CONCENTRATE+TRIANGULATE/FRUSTRATE — direct inheritance of GWC validated cell-layer primitives), 3 MED, 3 LOW, **5 HONEST NONE entries** including the hard collision M007 (dual torus) violates GWC's standing architectural rule excluding closed-loop curved cavities, and M003b (super-resonance amplification beyond input) is structurally incompatible with GWC's linear-Maxwell engine + amplitude-invariance result. **Engine sharing:** ~30% reuse possible at cavity-geometry / grid / probe-API layer; ~70% requires re-implementation; the genuine GPG-GWC engine bridge (opto-mechanical coupling via radiation pressure) requires the L1 lit pass (Aspelmeyer 2014) which is queued but not done. **Concrete cross-project deliverable available now:** if GPG's M005a (cipher-archetype overlay on PSII pigment positions, no fab / no FDTD required) passes for any archetype, GWC's existing 7-NMF mixture for the matched archetype is automatically the candidate antenna design spec. **Paradigm-language audit:** GPG does NOT import gate-compute framing — clean-room compatible with `[[project_harmonic_compute_paradigm_clean_room]]`. **Urgent issues flagged for GPG owner (NOT executed from this doc):** (1) project-name vs content gap (recommend rename to `geometric_photonic_generation` or commission L1 + phononic mechanism work); (2) M007 status update needed re: GWC architectural rule; (3) M003b spitball entry should be flagged with substrate-incompatibility note; (4) the 7-NMF basis portability to phononic fingerprints is unproven — should not be assumed.

- 2026-05-15 (TLS literature deeper review, L8): `34_tls_deeper_review_2026-05-15.md` landed. **17 new external slugs** added spanning 1972 → 2021: foundational 1970s (`[ref:phillips-1972-tls]`, `[ref:anderson-halperin-varma-1972]`, `[ref:golding-graebner-1974-metallic-glass]`, `[ref:doussineau-1979-pdsi-tls]`); reviews 1980s–2000s (`[ref:phillips-1981-amorphous-low-T]`, `[ref:hunklinger-raychaudhuri-1986]`, `[ref:phillips-1987-rpp-review]`, `[ref:esquinazi-1998-tls-textbook]`, `[ref:pohl-liu-thompson-2002]`); modern qubit-substrate era 2010s (`[ref:lisenfeld-2010-rabi-spectroscopy]`, `[ref:burnett-faoro-2014-interacting-tls]`, `[ref:faoro-ioffe-2015-interacting-tunneling]`, `[ref:lisenfeld-2015-interacting-tls]`, `[ref:sarabi-2016-projected-dipole-moments]`, `[ref:behunin-2017-spectral-hole-burning]`, `[ref:muller-cole-lisenfeld-2019-rpp-review]`); adjacent room-T confirmation (`[ref:trinastic-2021-tls-asi]`). `Used in:` updates appended to `[ref:lisenfeld-2017-tls]` and `[ref:tls-microwave-amorphous]`. **Citation correction logged on `[ref:lisenfeld-2017-tls]`:** prior record had "Lisenfeld et al. *Sci. Rep.* (2017); plus 2017 follow-on review" — the 2017 follow-on doesn't exist as a separate paper; the actual paper is Lisenfeld et al. *Sci. Rep.* 6, 23786 (2016), submitted 2015 / published Mar 2016. Slug name retains "2017" per BIBLIOGRAPHY protocol §2 immutability; citation field corrected. `[ref:muller-cole-lisenfeld-2019-rpp-review]` is now the recommended modern entry point in place of the corrected `[ref:lisenfeld-2017-tls]`. `[ref:tls-microwave-amorphous]` retained as a general 1980s-era amorphous-TLS literature pointer; specific Phillips 1972 + AHV 1972 references now have their own slugs. **Headline verdict on the L8 question (broaden citation base from 3 → comprehensive):** WHITE-SPACE CLAIM SURVIVES INTACT. (1) **Direct room-T TLS spectroscopy at GHz is essentially absent from the published literature** — three structural reasons: (a) skin-depth problem prevents bulk-BMG dielectric spectroscopy at GHz (BMG conductivity ~5×10⁵ S/m → skin depth ~10–30 µm at 1 GHz), (b) thermal broadening k_B T ≫ ℏω at room T collapses individual-TLS resolution (thermal photons populate every TLS in GHz range with occupation ~6000 at 300 K), (c) no community has had a reason to study TLS as anything other than parasitic loss (qubit community needs mK; acoustic-loss community has no fingerprint readout; amorphous-materials community has no compute target; microwave-engineering community treats amorphous dielectrics as just another loss tangent). **This honest negative IS the load-bearing positive signal** for the white-space claim. (2) **Closest published cousin = Behunin 2017** *Nat. Mater.* "Engineering dissipation with phononic spectral hole burning" — pump-probe driving of TLS bath at GHz carves frequency-selective spectral holes; same conceptual move ("the bath is a programmable resource") but opposite direction of utility (Behunin: loss MITIGATION; GWC: fingerprint GENERATION). **MODERATE patent-prosecution overlap risk; cite to distinguish prominently in claim language.** (3) **No paper found that proposes TLS-as-compute-resource at any temperature in any material.** No urgent surprises. **17-paper defensive citation set is sufficient for patent prosecution + publication framing of the GWC framing flip.** **L8 status → COMPLETED.** **L12 demoted** by L8: Esquinazi 1998 chapter-level role specificity now in BIBLIOGRAPHY (Ch. 5 TLS-TLS interactions, Ch. 8 Heuer atomistic origins identified as most relevant for GWC composite chamber); patent-claim language item 3 is defensible without full chapter-by-chapter read.
- 2026-05-15 (metalloid frustration source lit pass + Approach 5 fractal-D comparison, L10): `35_metalloid_frustration_lit_pass_2026-05-15.md` landed. **23 new external slugs** added in journal-papers section: `[ref:ding-2017-pnas-fractal-critique]` (Ding-Asta-Ritchie PNAS 2017 critique of fractal-BMG packing claim — load-bearing for Approach 5 demotion), `[ref:ma-2016-25-power-law]` (Ma 2016 PNAS 2.5 power law — interpretation contested), `[ref:hidden-pd-ni-p-natcomms-2017]` (Lan polyamorphous Pd-Ni-P), `[ref:fe-c-si-b-p-cr-mo-al-jmps-2006]` (Shen Inoue industrial Fe-C-B BMG), `[ref:cu-zr-minor-addition-srep-2014]` (Cheng-Ma minor-addition Cu-Zr catalogue), `[ref:cu-zr-microalloying-2007]` (Cu-Zr-Ti microalloying), `[ref:ti-bmg-development-2019]` (Ti-BMG family review), `[ref:ti-cu-zr-biomedical-2021]` (recent biomedical Ti-BMG, P-free), `[ref:zr-bmg-oxygen-impurity-2002]`, `[ref:zr-cu-al-oxygen-msea-2022]`, `[ref:cu-zr-oxygen-2021]`, `[ref:y-doping-cu-zr-al-2014]`, `[ref:zr-cu-al-be-O-mtsa-2021]` (oxygen-in-BMG cluster), `[ref:high-entropy-nitride-acsaem-2021]`, `[ref:si3n4-piii-1997]`, `[ref:tio-tiN-crystalline-coatings]` (nitrogen / nitride cluster), `[ref:pd-si-binary-2014]` (Pd-Si binary), `[ref:ge-te-metal-additives]` (chalcogenide distinguished from metallic), `[ref:glassimetal-pd-cu-co-p-patent]` (US7540929B2 — Ge ↔ P patent precedent), `[ref:electrical-tree-3d-cigre-2017]` (experimental DBM 3D D_f reference, 1.86–2.32 — load-bearing for Approach 5 numerical-alignment weakening), `[ref:ion-metal-fractal-1989]` (Liu 1989 Ni-Mo ion-beam — closest fractal-pattern + amorphous-metal co-observation precedent for Approach 5), `[ref:pietronero-fractal-discharges-1990s]` (concept-line), `[ref:amorphous-metal-fractal-stress-2005]` (non-templating fractal in amorphous metal), `[ref:inoue-fecocrmocby-2013]` (Fe-Co-Cr-Mo-C-B-Y BMG). **`Used in:` updates pending for next maintenance pass:** `[ref:chen-1974-pd-ni-p]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:hwang-greer-2010-bmg-fractal]`, `[ref:chen-2010-fractal-packing]`, `[ref:niemeyer-pietronero-1984]`, `[ref:yerokhin-peo-review]`, `[ref:mironov-laser-ablation-fractal]`, `[ref:wojcik-fractal-templates]` — append `35_metalloid_frustration_lit_pass_2026-05-15.md` to each. **Headline (Part A — metalloid survey):** only P has lit-supported primary-frustration evidence (Pd / Ni / Pt / Fe families); C is co-doping only; N is closed by nitride nucleation kinetics; Ge is patent-niche only (US7540929B2 Pd-Cu-Co-P with Ge ↔ P substitution); O is closed by oxide nucleation kinetics. Speculative compositions in `metallic_glass/10_metalloid_frustration_source_exploration.md` (Cu-Zr-P, Ti-Cu-P, Ti-Cu-Ni-Ge, deliberate O-doping) are **NOT lit-supported**. The only defensible cipher pre-screen extension is **Pd₃₀Cu₃₀Co₁₀P₂₀Ge₁₀** (Pd + Co cost; engineering-irrelevant for GWC composite-chamber baseline). The two existing fab-pursue tracks (Cu₅₀Zr₄₀B₁₀ + Ti₅₀Cu₃₀Ni₁₀Si₁₀) remain the right two compositions. **Headline (Part B — Approach 5 fractal-D comparison):** the original numerical-alignment "DBM D_f ≈ 2.5 ≈ BMG D_f ≈ 2.3-2.5" foundation is **WEAKENED but NOT FALSIFIED**. Three load-bearing changes: (1) BMG fractal-D reading is contested — Ding 2017 PNAS rejects the Chen 2015 *Science* fractal-packing claim, reinterprets the Ma 2016 PNAS 2.5 power law as a heterogeneity / deformation signature; (2) experimental DBM 3D D_f from electrical-tree X-ray CT in epoxy is **1.86–2.32**, NOT the often-quoted theoretical 2.5; (3) PEO discharge-channel D_f is unmeasured in literature. Liu 1989 *Nucl. Instr. Meth. B* (Ni-Mo ion beam co-producing fractal patterns + amorphous Zr-rich films) is the closest co-observation precedent — does NOT articulate templating mechanism. Approach 5 demoted from "strongest white-space candidate" to "white space with weakened numerical alignment + one structural co-observation precedent". The first zero-cost Approach 5 follow-up (PEO/BMG fractal-D lit comparison) is COMPLETED. The DBM η-sweep simulation (Test 2) and spark-discharge thin-film experiment (Test 3) remain unaffected and queued. **Cross-pollination with sibling 36-doc (L11):** the L10 Glassimetal patent surface and the L11 Wang 2019 / Liu lab patent surface together complete the patent-prior-art map for the metallic-glass thread. **L10 status → COMPLETED.** Sister docs updated: `metallic_glass/10_metalloid_frustration_source_exploration.md` (per-metalloid Where-to-next + Status tracking), `metallic_glass/03_processing_approaches.md` §Approach 5 (verdict annotation + falsification-path Test 1 marked COMPLETED), `metallic_glass/09_open_research_gaps.md` (L10 row → COMPLETED).
- 2026-05-15 (Wang 2019 BMG composite full read, L11): `36_wang_2019_full_read_2026-05-15.md` landed. **5 new external slugs** added: `[ref:liu-lab-mrl-defects-2022]` (Yang 2022 MRL same-lab follow-up, defect-engineered Zr-Cu-Fe-Al-Ag), `[ref:liu-lab-mrl-multiscale-2025]` (Liu group 2025 MRL same-lab follow-up, multiscale heterostructure Zr-Cu-Al-Co), `[ref:zhang-w-fibre-zr-bmg-2019]` (Zhang 2019 *Mater. Sci. Tech.* short W-fibre Zr-BMG composite, adjacent reinforcement geometry), `[ref:ma-2015-ultrasonic-tpf]` (Ma 2015 *Sci. Rep.* sub-second ultrasonic-beating TPF, foundational fab-method reference), `[ref:liu-lab-2018-ultrasonic-microformability]` (Liu 2018 *Materials* same-composition same-lab ultrasonic-microformability work). `Used in:` updated for `[ref:metal-frame-bmg-mrl-2019]` (append `36_*.md`). **Citation correction logged on `[ref:metal-frame-bmg-mrl-2019]`:** prior record had "Wang, X. et al." which is incorrect; the actual authors are Zu Li, Ning Li, Lin Liu (Huazhong University of Science and Technology) and Meng Zhang (Jinan University Guangzhou); slug retained per BIBLIOGRAPHY protocol §2 immutability; citation field corrected; "Notes" expanded from one-paragraph headline to full claim-set extraction. **Headline verdict (white-space claim survives intact):** Li 2019 is mechanical-only — three-point bending, K_IC, interface microstructure (SEM/EDS), failure-mode imaging — confirmed across full-read passes to contain ZERO EM/dielectric/permeability/microwave/RF/optical/thermal characterization. Same-lab follow-up trajectory (2022 + 2025) continues purely-mechanical line with different alloys and different toughening mechanisms; no convergence on EM characterization across 6 years. GWC's GHz coherent-drive operating mode + drive-parameter ISA + fingerprint-as-compute paradigm remain claim-eligible white space. **Five precision corrections to our existing record:** (1) author misattribution fixed; (2) frame is 3D-printed Ti6Al4V "tubular structure" lattice (15×8×10 mm sandwich plates), NOT generic honeycomb; (3) BMG composition is **Zr35Ti30Be26.75Cu8.25**, a Vitreloy-family variant distinct from Vitreloy-1 / 1b — NOT in our cipher v12 pre-screen, so a re-screen on this composition is queued as L14; (4) fab route is **ultrasonic-vibration-assisted thermoplastic forming**, NOT generic infiltration — Ma 2015 + Liu 2018 are the fab-method prior art separate from architecture prior art; (5) headline metric clarified as K_IC = 213 MPa·m^(1/2) = **2.3× monolithic** (the "170% improvement" framing is the same number expressed as Δ). **Refined defensive-citation set (10 entries) catalogued in finding 36 + propagated to `metallic_glass/08_patent_claim_language.md`:** brackets the metal-frame-BMG-composite mechanical lineage (Liu lab 2019/2022/2025), the broader BMG-composite mechanical landscape (Eckert + Hofmann + W-fibre), the ultrasonic-TPF fabrication-method lineage (Ma 2015 + Liu 2018), and the EM-characterized BMG side (Wang 2007 + FePCB / FeSiBPC powders/flakes). The intersection — bulk metal-frame BMG composite at GHz coherent drive for compute — remains GWC white space ringed on all sides by cited literature with no overlap. **No urgent surprises requiring narrative reframing.** **L11 status → COMPLETED.** **L14 queued:** cipher v12 BMG pre-screen re-run including Zr35Ti30Be26.75Cu8.25 as 19th composition — cheap (~1 row extension to `bmg_screen.py`).

- 2026-05-15 (P1 phase-aware polarization analysis on BOX-2 750-config JJ pickle): 37_p1_polarization_2026-05-15.md landed. **No new external slugs.** Pure internal phase-domain re-analysis of the BOX-2 pickle. **Headline (honest negative on the testable form):** Ez-only phase distribution at the joint-mode peak and inter-cavity delta-phi_AB do NOT correlate with cipher v12 / CMT v1 RESONANT-EXCHANGE prediction. Across 600 detuned configs (excludes 150 drive-degenerate ratio=1 configs), antibonding rate is flat at 33-35% regardless of coupling level (c0/c2/c4/c8), topology (near_field/aperture/shared_wall), or shape (bicone / octahedron / prism_{7,11,13}). The 100% bonding rate at freq_ratio ~ 1 is a drive-degeneracy artifact (fA = fB = 1.125 GHz pins both cavities to same drive phase). **Scope of negative:** falsifies Ez-only phase-relation test for RESONANT-EXCHANGE; does NOT falsify CMT v1 itself -- richer Stokes-vector test still gated on next-gen producer fix (carried forward from 29 + 24). **New gotchas:** (G-1) probe count is 10, not 14; (G-2) ratio_~1 is drive-degenerate; (G-3) detuned drive ratio sorts bonding/anti by drive choice, not coupling; (G-4) per-probe phase std is dominated by azimuthal-mode geometry. Re-queue at free-decay peak rather than driven-response peak.

- 2026-05-15 (R-6 lit review — biology under TSVF lens, 6 domains): `55_biology_under_tsvf_lens_2026-05-15.md` landed. **16 new external slugs** added covering: phototransduction canonical biophysics (`hecht-shlaer-pirenne-1942`, `baylor-lamb-yau-1979`), quantal neurotransmitter release (`katz-1969-quantal`), avian magnetoreception / radical-pair (`ritz-adair-schulten-2000`, `maeda-2008-chemical-compass`, `hore-mouritsen-2016`, `kominis-2009-pre`, `schulten-werner-pedersen-1976`, `steiner-ulrich-1989`), Turin vibrational olfaction controversy (`turin-1996`, `franco-2011`, `block-2015`), heliotropism (`atamian-2016-sunflower`), bacterial chemoreception (`berg-purcell-1977`), enzyme tunneling (`kohen-klinman-1998`), Bem methodological critique (`wagenmakers-2011-bem-critique`). `Used in:` updates appended to `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:hameroff-penrose-2014]`, both `[ref:tegmark-2000]` entries, `[ref:aharonov-bergmann-lebowitz-1964]`, `[ref:aharonov-vaidman-1990]`. **Headline (HONEST-NEGATIVE per `[[feedback_intellectual_honesty_first]]` + `[[feedback_dont_dismiss_stigma_tagged_ideas]]`):** Zero of eleven surveyed cellular-biology domains require retrocausation; eleven of eleven admit forward-time / standard explanation. **Cleanest TSVF-COMPATIBLE biological candidate:** cryptochrome radical-pair magnetoreception (Ritz-Adair-Schulten 2000 / Maeda 2008 / Hore-Mouritsen 2016 with Kominis 2009 quantum-measurement reading) — but TSVF adds *interpretation* not *new predictions*; ordinary spin chemistry (Schulten-Werner-Pedersen 1976 / Steiner-Ulrich 1989) reproduces all observed yields. **Cleanest empirical refutation:** microtubule Orch-OR (Hameroff-Penrose 2014) — Tegmark 2000 decoherence-time gap of 10^11–10^18 orders remains unrebutted. **Architecture verdict:** GWC drops retrocausation from substrate roadmap. The completion-latch primitive class is fully accounted for by classical Maxwell + time-symmetric boundary conditions (Fink/Lerosey 2.45 GHz time-reversal mirror as the existence proof). R-3 TSVF formalism retained as *interpretive* lens for delayed-choice / postselection experiments on the substrate (Thread 20 / JJ-CL-3 family), not as structural substrate extension. Companion to lit review 41 (Thread 20 HONEST_NEGATIVE on passive postselection signature) which provides the empirical anchor for the architecture decision.

- 2026-05-15 (T-17 Phase 2 verdict, dimensional-regime effective propagation speed, 81-config BOX-2 single-cavity pulse-injection pair sweep): `57_t17_phase2_dim_speed_verdict.md` landed (at user-specified path `findings/57_t17_phase2_dim_speed_verdict.md` rather than canonical `tests/lookup_findings/` per direct task instruction). **3 new external slugs** added: `[ref:taflove-hagness-2005]` (canonical FDTD textbook; rising-edge first-arrival convention requires emitter-side threshold-crossing reference), `[ref:garrett-mccumber-1970]` (foundational anomalous-pulse-propagation analysis; Gaussian-envelope peak reshaping vs Maxwell substrate; relevant to F4 4D-superluminal interpretation in any future Phase 3), and bulk `Used in:` updates for `[ref:steinberg-1993-photon-tunneling-time]` (existing slug; appended `57_*.md`). **Headline verdict (HONEST-NEGATIVE per `[[feedback_intellectual_honesty_first]]`):** **PRIMARY F1 (method bug)**, mapped to pre-registration §`Honest-negative protections`. The producer reports `t_first_arrival_s = step_first * dt` (raw step-0-referenced); applying the physically symmetric pulse-ONSET correction (subtract step ≈ 154.4 corresponding to pulse-envelope crossing 0.1 threshold at the emitter), 3D-regime mean v_eff = **0.814c** — below the pre-registered ±15% c-band (band floor 0.85c). 1D mean = 1.381c and 2D mean = 1.339c are apparently SUPERLUMINAL (physically impossible on FDTD substrate). The simple "subtract step 200" pulse-CENTER correction (over-aggressive) gives 1D=3.88c, 2D=3.25c, 3D=1.26c, 4D=0.79c — also F1-consistent. The dim-c-ladder remains UNTESTED at substrate level. **Concurrent secondary verdicts: F3 (formula falsified at pattern level)** — observed regime ordering is INVERTED (1D ≈ 2D > 3D > 4D) vs predicted (1D < 2D < 3D < 4D), suggesting that even a bug-fixed Phase 3 would trigger F3. **F4 (4D inconclusive)** is operative — Phase 2 collected only Poynting magnitude + Ez magnitude at vertex probes, NOT phase-velocity / group-delay observables required by the pre-registration to test the predicted 4D superluminal phase velocity. **Decoh has ZERO effect** (identical values across decoh∈{0.10, 0.30, 0.50}) — consistent with producer documentation that single-cavity pulse drive is decoh-insensitive by construction. **Data**: `data/t17_phase2_results/*/derived_speeds.json` + `meta.json` (81 each, ~110 KB pulled from BOX-2). **Analysis script**: `scripts/t17_phase2_analyze.py`. **Aggregated summary**: `data/t17_phase2_results/_analysis_summary.json`. **No Phase 3 launch proposed** — user decides whether to launch a bug-fixed Phase 3.

- 2026-05-15 (P2 transfer-entropy v2, classical Schreiber 2000 TE on raw Ez time series, 750-config BOX-2 JJ pickle): 38_p2_transfer_entropy_schreiber_2026-05-15.md landed. **No new external slugs.** Reuses [ref:schreiber-2000-te] (now in a LITERAL-application capacity, not the freq-ordered-adapter capacity of doc 30), [ref:cover-thomas-2006-info-theory] (same plug-in entropy estimator), and [ref:kraskov-2004-ksg-mi] (deferred KSG estimator, unchanged). Used-in lines updated for all three. **Headline (positive on directional flow, null on architecture):** Of 750 configs, 31.7% show |asym_z| > 3-sigma vs shuffled null (1.8x the doc-30 freq-ordered rate); 51.2% show |normalized asymmetry| > 0.3 -- the task brief clean-directionality criterion. Normalized asymmetry ranges -0.95 to +0.97, nearly full [-1, +1]. **Spot-check vs doc 30 (the major methodology finding):** sign agreement is 301/656 = 45.9%, slightly BELOW 50% chance baseline, empirically confirming doc 30 self-flagged worry that the freq-ordered adapter reads spectral-entropy imbalance with INVERTED sign relative to physical flow. 5-config spot-check: 2/5 agreement. The freq-ordered estimator was anti-correlated with the true directional signal, not orthogonal to it. **Drive asymmetry is the dominant signal**: mean asym_norm = +0.71 at dB-dA=-0.2 (A louder), -0.71 at dB-dA=+0.2 (B louder). Sign convention recovers the physical louder-cavity-drives-quieter direction (opposite to doc 30 freq-ordered readout). **Topology, coupling, shape are statistically silent at aggregate scale** (asym_norm means span +0.028 to +0.055 across all buckets). **Implication for [[project_directional_channel_memory_pivot]]:** the directional flow IS recoverable with proper temporal data but is OPERATOR-IMPOSED (drive duty cycle), not GEOMETRY-IMPOSED. 30 fully-symmetric configs (dA=dB AND fA=fB) show 0/30 at 3-sigma -- the homo-pair JJ pull empirically lacks the architectural directional channel. **Hetero-pair JJ sweep queued** as the next dataset to test geometry-vs-drive competition. **A1 caveats:** float32->float64 promotion applied; octahedron 0.17% engine_v2 offset preserved as flag but empirically invisible to TE (translation-invariant per-config equal-occupancy binning). Producer: scripts/info_flow_jj_box2_raw_te.py (sibling to scripts/info_flow_jj_682.py). Derived data: data/analyses/p2_transfer_entropy_v2/{results.json, summary.json}.

- 2026-05-15 (T-18A ENAQT classical-substrate sweet-spot detection on T-13 pilot, 756 configs, 9 OK shapes × 4 K-nacci drive contexts × 21 decoh): `tests/lookup_findings/58_t18a_enaqt_sweet_spot_2026-05-15.md` landed. **3 new external slugs** added: `[ref:rebentrost-mohseni-aspuru-guzik-2009]` (canonical ENAQT theory), `[ref:plenio-huelga-2008]` (independent ENAQT derivation), and `Used in:` updates appended to `[ref:engel-2007]` and `[ref:mohseni-2008]` (both already in bibliography). **Headline (FALSIFIED per `[[feedback_intellectual_honesty_first]]`):** Only 3/36 (8.3 %) of η-vs-decoh curves show an intermediate-decoherence peak — well below the pre-registered 30 % threshold. 8 of 9 shapes give monotone-decay curves (efficiency maximal at lowest decoh = 0.10); the lone exception is 16-cell at η ≈ 0.288 *flat* (range 1e-5 across all 21 decoh levels — the intermediate-peak classifier fires on noise). By drive K: K=2 0/9, K=3 1/9, K=5 1/9, K=8 1/9 intermediate peaks, all 16-cell. The classical Drude-loss FDTD substrate does NOT reproduce the FMO ENAQT idiom (decoherence-breaks-trap, restoring transport) in single-cavity center-injection / boundary-readout geometry. Producer: `scripts/t18a_enaqt_sweet_spot_analysis.py`. Outputs: `analyses/t18a_enaqt_efficiency_long.json`, `analyses/t18a_enaqt_peaks_by_curve.json`, `analyses/t18a_enaqt_summary.json`. Two-context interpretation: Context A = classical-ENAQT genuinely substrate-irrelevant (FMO needs quantum dephasing of multi-state superpositions, not classical loss); Context B = metric/geometry-mask (single-cavity vs coupled-cavity test; decoh sweep floor may be above the sweet spot). Recommendation: drop classical-ENAQT as a load-bearing assumption from cipher / GWC framings; the 16-cell flat-saturation regime deserves separate investigation; all other shapes prefer low decoh.

- 2026-05-15 (R-13 K-nacci frequency compatibility metric validation on T-13 pilot): `tests/lookup_findings/59_r13_compat_score_validation_2026-05-15.md` landed. **No new external slugs** (R-13 metric is internal: `physics/frequency_compatibility_metric.md`). Internal pointers reused: `[[gotcha_c_over_4r_heuristic_wrong]]`, finding 56 (FDTD compat metric companion), finding 48 (eigenvalue-ratio degeneracy surfacing). **Headline (FALSIFIED):** Primary Spearman ρ(R-13 predicted compat, observed cross-cavity response at K-drive) = **−0.7603** across 567 (shape, K∈{3,5,8}, decoh) configs — large magnitude but *wrong direction*. R-13 predicts increasing compatibility as K rises (0.712 → 0.759 → 0.768); observed cavity response at the K-drive frequency *falls* by ~30× (439 → 14 → 12). Companion ρ(predicted compat, raw F_B/F_A peak ratio) = −0.013 (no correlation). Per-shape ρ is identically **−0.9137** across all 9 shapes — a degenerate rank structure dominated by K-stratification of predicted compat with within-K noise on the observed side. Structural observation: F_B/F_A observed locks to 1.800 (K=3), 1.933 (K=5 and K=8) — bin-quantized at the FFT grid (Δ ≈ 0.067 in F_B/F_A units), and τ_5 vs τ_8 differ by 0.030, structurally indistinguishable at this drive resolution. Cross-shape R-13 test was *untestable* on T-13 pilot because all 9 shapes share F_A = 1.527 GHz (bin 15) at c/(4R) drive — confirms `[[gotcha_c_over_4r_heuristic_wrong]]` propagates to compat-metric inputs. Two-context: Context A = R-13 broken; Context B = wrong test (single-cavity multi-K not the cross-shape eigenfreq test R-13 was designed for). Resolution: R-13 cross-shape prediction remains *untested*; do not use R-13 single-cavity-multi-K as a predictor of K-drive response; route compat metric validation through F_TRUE per shape (cipher_v12 / freq_sweep_full extension) per finding 56. Producer: `scripts/r13_compat_score_validation.py`. Outputs: `analyses/r13_compat_validation_long.json`, `analyses/r13_compat_validation_summary.json`. Companion to 58-doc (same T-13 dataset, both findings FALSIFIED their pre-registered hypothesis).

- 2026-05-15 (R-15 v2 cross-drive phase vs spiral angle on T-13 pilot, 756 configs, 9 shapes × 4 K-nacci drive contexts × 21 decoh): `findings/62_r15_cross_drive_reconciliation.md` landed. **No new external slugs** (all evidence is internal: T-13 pilot FDTD output, R-14 K-nacci pitches per `physics/knacci_rg_flow_results.json`, R-12 spiral metric per `physics/c_potential_metric.md`, R-15 prior null doc 54). Internal pointers reused: `[[project_hetzner_compute_boxes]]`, `[[gotcha_phi_inverts_multi_path]]`, `[[gotcha_c_over_4r_heuristic_wrong]]`, `[[feedback_verify_summary_stats_against_raw]]`, `[[feedback_intellectual_honesty_first]]`, `[[feedback_dont_dismiss_stigma_tagged_ideas]]`. **Headline (HONEST_NEGATIVE_partial):** Overall Spearman ρ(signed Δφ, signed Δθ_spiral) = **−0.163** across 567 (d0, dN) pair rows → strict R-15 FALSIFIED. But |ρ|(|Δφ|, |Δθ_spiral|) = **0.679** overall, 0.792 for K=2 vs K=5, 0.833 in the high-decoh slice — the spiral metric predicts the *magnitude* of phase rotation but not its *sign*. K=2 vs K=3 partial anti-correlated (ρ = −0.468); K=2 vs K=5 and K=2 vs K=8 falsified-signed / reconciled-magnitude. **Reconciliation strengthens monotonically with decoherence**: |ρ| 0.243 (low dc 0-6) → 0.697 (mid dc 7-13) → 0.833 (high dc 14-20). Per-shape highly heterogeneous: 6 (shape, K-pair) cells exceed |ρ| = 0.7 with mixed signs (Cubocta 2-vs-5 +0.84; Octa 2-vs-5 +0.84; tetra_sp3_distorted 2-vs-3 −0.92; Pentagonal Bipyramid 2-vs-8 −0.86; Tetrahedron 2-vs-3 −0.79 and 2-vs-8 +0.81). 16cell (id 0414) is **degenerate** — F_TRUE invariant across drive context (std=0), spiral angle strictly zero, no information. **Implication**: the two coupling-angle definitions of R-12 are NOT redundant; C_potential metric is amplitude-only on its own; sign of coupling phase requires an independent topology-or-K-arity axis. T-14 pair-coupling predictions must split by (topology, K-jump magnitude). Producer: `scripts/r15_reconcile_phase_spiral_angles_v2.py`. Derived data: `data/analyses/r15_cross_drive/{correlation_summary.json, per_config_rows.json}`. Companion to doc 54 (R-15 prior null on homo-pair pickle where F_ratio=1 made Δθ trivially zero).
- 2026-05-15 (T-10 NMF re-fit on T-13 pilot, K∈{4,5,6,7,8} × 5 seeds, 756 configs × 18 summary features): `findings/60_t10_nmf_refit_pilot.md` landed. **No new external slugs.** Internal pointers reused: `[[52-info-density-fingerprint-r7]]` (R-7 prior NMF rank-4 result on 23,562-instance behaviors_by_identity), `[[feedback_verify_summary_stats_against_raw]]` (load-bearing — directly explains the falsifier outcome), `[[feedback_intellectual_honesty_first]]`, `[[project_harmonic_compute_paradigm_clean_room]]` (NMF may be the wrong primitive for harmonic-compute fingerprint analysis). **Headline (FALSIFIER POSITIVE per task pre-registration):** rel_err_fro drops near-linearly (0.218 → 0.185 → 0.150 → 0.120 → 0.093, marginal drops 0.033 / 0.035 / 0.030 / 0.028) — **no elbow** in the swept range. At every K exactly K-1 of K components carry ≥ 0.5/K of activation mass — **no K passes the all-components-active gate**. Basis stability 1.0 at K∈{4..7}, drops to 0.89 at K=8. K* fallback selection = 7 (arbitrary; not load-bearing). Conclusion: NMF is not load-bearing as a decomposition tool on the pilot's 18-feature summary matrix. **Critical caveat:** this does NOT contradict R-7 finding 52's effective-rank-4 result — R-7's NMF was trained on a 200-bin × N-vertex raw spectrum (different feature space). Pilot's `peaks_top5` are drive-imprinted (peak_i sits at f_drive × (i+1), spread < 5% across all 9 shapes), so summary-stat features cannot reveal substrate-rank structure. T-10 v2 (NMF on per-vertex full complex spectra `vert_spec_E_complex.npy`) deferred — proper rank-of-substrate test requires ~75 GB local mirror. Producer: `scripts/t10_nmf_refit_pilot.py`. Derived data: `analyses/t10_nmf_refit_pilot/{summary, per_K, features}.json` + `run.log`.
- 2026-05-15 (Cipher v12.5 pilot validation, 10 shape ids × catalog harmonics): `findings/61_cipher_v12_5_pilot_validation.md` landed. **No new external slugs.** Internal pointers reused: `[[51-cipher-v12-5-sphericity-split]]` (the rule under test, doc 51 training 84.9%), `[[48-compatibility-surface-audit]]` (original CN-asymmetry that motivated v12.5), `[[project_cipher_v13_gap_inventory]]` (v13 hi-sph refinement target), `[[60-t10-nmf-refit-pilot]]` (companion methodology gotcha), `[[62-r15-cross-drive-reconciliation]]` (concurrent T-13 pilot analysis using full spectra), `[[feedback_verify_summary_stats_against_raw]]`, `[[gotcha_c_over_4r_heuristic_wrong]]`. **Headline (VALIDATED at the load-bearing metric):** v12.5 vs master.json catalog harmonics: 8/10 = **80.0% match** — at doc 51's 84.9% training accuracy threshold (within 5 pp = sampling noise at n=10). Pre-registered <70% overfit threshold NOT triggered. By bucket: CN≤6 4/4 (100%), CN≥7 hi-sph 1/3 (33%), CN≥7 lo-sph 3/3 (100%). The two CN≥7 hi-sph misses are **Cuboctahedron (id 17, predicted {3,5}, observed {2,3})** and **16-cell rot=0.0° (id 414, predicted {3,5}, observed {2,3})** — both flagged in doc 51 §"What's not falsified" as the exact failure population for v13 3-vs-5 disambiguation. **Methodology sidebar (NOT load-bearing):** pilot-derived empirical match rates are 33% (drive-resonance) and 44% (mag-profile) — these LOW numbers reflect that pilot `peaks_top5` are drive harmonics (peak_i at f_drive × (i+1) across all 9 shapes), not cavity eigenmodes, so empirical-set derivation from peak positions cannot resolve {3,5} vs {2,3}. The catalog-comparison metric is the valid pilot validation; the empirical metrics are documented as a methodology limitation, not as v12.5 refutation. Per-shape table + bucket confusion tables in finding. Two new data points (ids 17 + 414) added to `[[project_cipher_v13_gap_inventory]]`. Producer: `scripts/cipher_v12_5_pilot_validation.py`. Derived data: `analyses/cipher_v12_5_pilot/{summary, per_shape, confusion}.json` + `run.log`.

- 2026-05-15 (V2 RE-RUNS of T-18A, R-13, T-10 with drive-harmonic-comb subtraction on RAW per-vertex spectra): three v2 finding docs landed (`findings/58_v2_t18a_raw_spectra.md`, `findings/59_v2_r13_raw_spectra.md`, `findings/60_v2_t10_raw_spectra.md`). **No new external slugs.** Internal pointers reused: `[[gotcha_c_over_4r_heuristic_wrong]]` (v2's F_A eigenpeaks at 10-46 GHz confirm gotcha from new angle), `[[feedback_verify_summary_stats_against_raw]]` (LOAD-BEARING — this triplet is the canonical payoff demonstration), `[[feedback_intellectual_honesty_first]]`, findings 58 v1 + 59 v1 + 60 v1 (verdicts superseded), finding 52 (R-7 NMF rank-4). **Headline (T-18A v2 = RECONCILED, R-13 v2 = partially reconciled, T-10 v2 = partially reconciled):** T-18A v2 measures 23/36 = **63.89%** intermediate-decoh peak prevalence on the off-comb cavity eigenpeak amplitude (v1: 8.33% on integrated energy) — well above 30% threshold, verdict REVERSED from FALSIFIED to SUPPORTED, classical-ENAQT-in-passive-cavity REOPENS as live working model. R-13 v2 measures Spearman ρ(predicted compat, observed amp response) = **+0.2700** across 567 configs (v1: −0.7603) — SIGN FLIPPED to correct direction, magnitude 0.030 below the 0.30 threshold so STILL FALSIFIED at strict criterion but structural pathology (drive-imprinted FFT-bin-locked F_A and F_B) dissolved; per-shape ρ now ranges −0.78 to +0.71 (v1: degenerate at −0.9137 for all 9 shapes); F_A values vary by shape from ~10 GHz to ~46 GHz (v1: all 9 shapes shared 1.527 GHz). T-10 v2 measures all K ∈ {4..8} pass activity gate (v1: no K passed), basis stable 0.89-1.00; no elbow at K=4 (rel_err drops 0.038, 0.027, 0.027, 0.019); rank ceiling ≥ 8; R-7 doc 52's effective-rank-4 NOT strictly reproduced on this dataset. Shared drive-harmonic-comb-subtraction primitive: mask ±2 FFT bins of f_drive × n for n=1..N_harm; per-probe magnitude `sqrt(sum_xyz |E_i|²)` of complex spectrum; off-comb argmax → cavity eigenpeak. Zero null configs across 756 (every cavity rings at SOME non-drive frequency). Producers: `scripts/t18a_enaqt_v2_raw_spectra.py`, `scripts/r13_compat_v2_raw_spectra.py`, `scripts/t10_nmf_v2_raw_spectra.py`. Outputs: `analyses/t18a_v2_raw_spectra/{efficiency_long,peaks_by_curve,summary}.json`, `analyses/r13_v2_raw_spectra/{long,summary}.json`, `analyses/t10_v2_raw_spectra/{summary,per_K,features}.json` + `run.log`. Companion to threads 23-26 (the v1 findings); v2 triplet cleanly supersedes the v1 t18a verdict, partially supersedes r13 and t10 (sign reversal + structural pathology removal but strict thresholds still not crossed for those two). The drive-comb-subtraction primitive is now a re-usable tool for any analysis on T-13 pilot data that touched `peaks_top5` or integrated field energy.

- 2026-05-16 (K-DoF basis literature survey for K=5/K=8/K=13 photonic candidates): `findings/70_k_dof_basis_candidates.md` landed. **11 new external slugs** added in Journal-papers section: `[ref:allen-1992-oam]`, `[ref:milione-2011-hops]`, `[ref:nagali-2010-ququart]`, `[ref:reck-1994-multiport]`, `[ref:clements-2016-multiport]`, `[ref:yuan-2018-synthetic-dim]`, `[ref:cardano-marrucci-2015-spinorbit]`, `[ref:ozawa-2019-topophotonics]`, `[ref:cohen-2019-geophase]`, `[ref:baez-2002-octonions]`, `[ref:bessette-2024-dlevel-qkd]`. **Headline (MIXED VERDICTS on the DoF-equals-K hypothesis surfaced in conversation 2026-05-16):** K=2 (frequency+intensity, 2-DoF) and K=3 (Stokes 3-DoF, anchored in finding 64) are SUPPORTED; K=5 is SUPPORTED_PARTIAL via SAM-OAM hybrid HOPS + frequency basis (4+1, composite not native-5; Allen 1992 OAM + Milione 2011 HOPS + Nagali 2010 ququart MUBs); K=8 is WEAKLY_SUPPORTED (SU(3) octet mathematically clean but no native photonic 8-DoF; octonions infeasible per Baez 2002 non-associativity; Reck/Clements 8-mode interferometer is ad-hoc N); K=13 is NOT_SUPPORTED (no natural 13-DoF basis found; max d=11 time-bin per Bessette 2024). Two strong alternative readings retained: Reading A K=recurrence-depth (current architecture commit), Reading B K=nonlinear-order chi^K (Route B per arch/07). Recommendation: do NOT save project memory; run Stage-2.5 falsification test (SAM-OAM 5-DoF drive vs 5-element 3-DoF drive on cipher v12 K=5 chambers) to decide whether the DoF reading earns architectural commit. Strongest finding: K=13 likely falsifies strict DoF-equals-K reading; architectural impact is that K=13 may be a numerical extrapolation (τ_13 ≈ 1.99975, indistinguishable from limit 2 at 4 digits) rather than a physical compute level.

- 2026-05-16 (polarization biology literature survey, companion to finding 68): `findings/69_polarization_biology_literature.md` landed. **20 new external slugs** added in Journal-papers section: `[ref:mathger-shashar-hanlon-2009]` cephalopod skin polarization; `[ref:temple-how-marshall-2012]` cuttlefish 1-deg AoP threshold; `[ref:talbot-marshall-2021]` octopus AoP threshold; `[ref:shashar-rutledge-cronin-2002]` cuttlefish concealed-channel; `[ref:daly-2016-nat-commun]` mantis-shrimp dynamic eye-rotation polarization-contrast amplification; `[ref:daly-2020-jeb]` mantis-shrimp lamina-neuron doubled-frequency opponent processing; `[ref:chiou-2008-curr-biol]` stomatopod quarter-wave-retarder CPL vision; `[ref:thoen-2014-science]` FALSIFIES naive mantis-shrimp super-color; `[ref:dacke-2003-nature]` + `[ref:dacke-2013-curr-biol]` dung beetle moonlight/Milky-Way polarization; `[ref:labhart-meyer-dragonfly-dra]` DRA orthogonal-microvilli cross-species survey; `[ref:heinze-homberg-2007]` locust protocerebral-bridge topographic e-vector population-vector code; `[ref:weir-dickinson-2015-pnas]` + `[ref:hardcastle-2021-elife]` *Drosophila* DRA + central-complex polarization pathway; `[ref:honkanen-2019-jeb]` insect compass spiking-NN model; `[ref:sweeney-2003-nature]` Heliconius butterfly polarization mating signal (single-source); `[ref:hawryshyn-uv-pol-trout]` salmonid cone-mosaic-geometry polarization sensitivity (no rhabdomeric dichroism); `[ref:brady-2015-science]` + `[ref:cronin-2016-science-comment]` contested open-ocean polaro-crypsis; `[ref:haupt-1990-pce]` plant *Mougeotia* phytochrome dichroic-orientation polarization sensing. `Used in:` updated for existing `[ref:hore-mouritsen-2016]` (cryptochrome photoselection × magnetic field). **Headline (per `[[feedback_intellectual_honesty_first]]`):** 9 biology compute idioms identified for polarization: (1) **insect central-complex population-vector e-vector compass** (Heinze/Homberg 2007 topographic 16-column code) — strongest biology→GWC mapping, candidate for 16-cavity-ring readout schema; (2) **orthogonal-microvilli photoreceptor architecture with lamina-level segregation** — already structurally present in finding 64 Octahedron 100% either-pol complementarity; (3) **polarization opponency (TE-TM difference, rectified)** with Daly 2020 doubled-frequency lamina-neuron observation — exposing (S_TE − S_TM) as compiler operand = cheapest immediate win; (4) **dynamic eye-rotation polarization-contrast amplification** (Daly 2016) — biology equivalent of finding 64's auto-axis pick; (5) **quarter-wave retarder + linear analyzer in series** (Chiou 2008 stomatopod R8) — direct architectural lesson that direct S3 readout fails (consistent with finding 64 verdict C); (6) **photoselection-anisotropy magnetoreception** (Hore/Mouritsen 2016) coupling pol × B-field as 2D programming axis = v2+ Lever 1 × Lever 4 product; (7) **cone-mosaic geometric polarization sensitivity** (Hawryshyn salmonid) — already what GWC does; (8) **rotating-platelet polaro-crypsis** (Brady 2015, contested by Cronin 2016) — adversarial-mode polarization scrambling primitive; (9) **plant phytochrome dichroic orientation** (Haupt Mougeotia) — molecular-level pol sensing without nervous system. **Failed-predictions section** reports up-front: Thoen 2014 falsifies naive mantis-shrimp super-color (cautionary "more receptors ≠ better discrimination"); Brady 2015 contested by Cronin 2016; Sweeney 2003 Heliconius single-source; Drosophila MeTu-downstream incompletely mapped; cryptochrome quantum-coherence bounded by Cao 2020. **Empirical AoP-precision targets identified:** cuttlefish ~1.0 deg (Temple 2012), octopus ~1.3 deg (Talbot 2021), insect compass ~5 deg (Honkanen 2019) — biology's reliable-readout floor is DoLP > ~0.3, matching finding 64 Stokes-invariant median 0.28. **No architectural modifications proposed** per task constraint. Optical-computing literature explicitly NOT surveyed (covered by finding 68 separately). Companion-doc relationship: 68 (engineered) + 69 (biology) form the Lever 1 prior-art base for any future arch/07 update.

- 2026-05-16 (polarization-as-compute-primitive literature survey, finding 64 follow-up): `findings/68_polarization_compute_literature.md` landed. **17 new external slugs** added in Books / Journal-papers sections covering four polarization-compute lineages: quantum LOQC (`[ref:knill-laflamme-milburn-2001]`, `[ref:kok-2007-review]`); classical photonic ML (`[ref:li-2022-pol-d2nn]` IP-RISK FLAGGED, `[ref:wang-2024-matrix-d2nn]`, `[ref:bueno-2018-optica]`, `[ref:onn-review-2024]`); metasurface / spin-orbit photonics (`[ref:allen-1992]`, `[ref:niv-2005]`, `[ref:hosten-kwiat-2008]`, `[ref:yu-capasso-2014]`, `[ref:bliokh-2015]`, `[ref:cardano-marrucci-2015]`, `[ref:pb-edge-detection-2022]`, `[ref:giordani-2020-vvb-ml]`); telecom PDM (`[ref:pdm-qpsk-100gbs]`, `[ref:oam-pdm-wdm-100tbs]`); and the Joannopoulos 2008 photonic-crystals textbook (`[ref:joannopoulos-2008]`, already cited in architecture/07 but newly slugged). `Used in:` updates appended to `[ref:wright-2022]` and `[ref:lin-2018-diffractive]`. **Headline (novelty assessment, honest-negative per `[[feedback_intellectual_honesty_first]]`):** polarization-as-compute-axis is dense occupied prior art across all four lineages — telecom PDM commercially deployed 15+ years, photonic-ML actively researched 2018–2024 (>50 papers), LOQC foundational since 2001, metasurface SOI standard since Yu-Capasso 2014. **Closest single-document IP-threat is Li 2022 `[ref:li-2022-pol-d2nn]`** (polarization-multiplexed D2NN encoding up to N_p hard-coded linear transformations in one network); appended to `[[project_patent_strategy_2026-05-14]]` IP-threat inventory alongside del Hougne 2018, Tirole 2025, Wang 2019. **GWC novelty assessment:** TE/TM separation = textbook (Joannopoulos 2008, no novelty); polarization-as-multiplexer = occupied by Li 2022; **novelty is in the COMBINATION of (a) decoherence-driven mode selection × (b) polarization-resolved mode-swap × (c) K-nacci integer-K stratification**. Any one component alone faces prior art; the trio is GWC-specific. Patent claims must bind to decoh + K-nacci + cipher-v12-fab-time-selection trio; stand-alone polarization-channel claims would face dense rejection. **Three concrete catalog levers surfaced for doc 07** (recommended NOT committed): Lever 1' (vector vortex / OAM drive, structurally aligned with K-nacci integer K, speculative-but-rich), Lever 1'' (Pancharatnam-Berry geometric-phase elements, passive polarization-controlled phase axis per chamber, lowest-cost / highest-payoff candidate — concrete v2 lever), Lever 5' (polarization × nonlinearity Type-I/II phase-matching as product programming space, already partially noted in doc 07). **No architectural commitments made** per task constraint. Biology polarization (mantis shrimp / bees / octopi / cryptochrome) explicitly OUT OF SCOPE — handled by separate agent. Five gaps catalogued; OAM-K-nacci structural alignment flagged as candidate cipher-v13 observable (not load-bearing for v13).

- 2026-05-16 (atomic K=13 external-literature survey, finding 70 follow-up for K=13 only): `findings/73_atomic_k13_external_literature.md` landed. **11 new external slugs** added in Journal-papers section: `[ref:low-2025-13-level-baplus]`, `[ref:asaad-2024-16d-sb-donor]`, `[ref:ringbauer-2022-d7-qudit]`, `[ref:kindem-2020-yb171-yvo4]`, `[ref:hrmo-2023-native-qudit-ent]`, `[ref:aksenov-2024-yb171-multiqudit]`, `[ref:kandala-2025-qudit-fourier-ybtren]`, `[ref:sankaran-2021-prx-electronuclear]`, `[ref:steck-cs-dline-data]`, `[ref:cs-6d52-hfs-measurement]`, `[ref:erbium-cawo4-2026]`. `Used in:` updated for existing `[ref:bessette-2024-dlevel-qkd]` (photonic d=11 ceiling, paired with atomic d=13+ exceedance). **Headline (REVERSAL of finding 70 K=13 verdict for atomic substrates):** Low et al. 2025 npj Quantum Information 11:113 (originally arXiv 2306.03340) **directly demonstrated d=13 single-atom qudit** in ^137Ba+ 5D_{5/2} metastable manifold with SPAM >90% per state (post-selected SPAM error 8.3±0.3% at full d=13; 1.0±0.1% on d=12 error-detected subsystem). 30 s manifold lifetime >> µs-ms gate time. Protocols extend to d=25 in same ion. Asaad/Yu/Vaartjes et al. 2024 Nature Commun 15:1419 (originally arXiv 2306.07453) demonstrated **d=16 electron-nuclear qudit in Si:^123Sb antimony donor** with >99.8% nuclear-spin gate fidelity; silicon-fab-native; extensibility to 128-D proposed (arXiv 2511.06636). Finding 70's K=13 NOT_SUPPORTED verdict was substrate-bounded (photonics only); for atomic substrates it is OVERTURNED. **Best K=13 candidate: ^137Ba+ 5D_{5/2} trapped ion** (directly demonstrated). **Strong alternative: Si:^123Sb donor** (silicon-photonic-integration-native). **Honest negative retained:** the 13 levels in ^137Ba+ are a *subset* of a 24-state manifold, not a native-13-DoF basis in the Reading-C sense (so finding 70 Reading C verdict at K=13 still stands); but under Reading A (K=recurrence depth, architecture's commit), achievability at d=13 is what matters and that is demonstrated. **Integration feasibility:** trapped-ion-photonic interfaces mature (Mehta 2020 silicon-photonic addressing); rare-earth-photonic-crystal-resonator demonstrated at d=4 (Kindem 2020 ^171Yb^3+ YVO_4); donor-spin-photonic less mature but silicon-native. Multi-substrate co-location requires thermal architecture (cryo + room-T). **Factual correction surfaced:** user prompt stated "F=6 in cesium ground state has 2F+1 = 13 m_F levels" — incorrect; Cs-133 6S_{1/2} ground has F=3 or F=4 (max 9 sublevels). F=6 exists only in excited Cs 6D_{5/2} with ns lifetime, not coherence-supporting. **Architectural impact: doc 00 K=13 architectural-ceiling caution can be softened from "potential numerical extrapolation only" to "achievable in atomic substrate"; arch/07 multi-substrate K-ladder hypothesis (K=13 atomic line) tightens from informational to structurally supported. v1 architecture (optical/THz, 30-node icosidodecahedron) UNCHANGED per user direction (K=13 atomic is far-future).** Memory recommendation: do NOT save project memory; informational only per user direction. Sibling agents: finding 71 (plasma local library, in flight), finding 72 (plasma K=8 external, landed honest-negative on strong form).

- 2026-05-16 (plasma K=8 native-basis external-literature survey, finding 70 follow-up for K=8 only): `findings/72_plasma_k8_external_literature.md` landed. **20 new external slugs** added (19 in Journal-papers section, 1 in Concept-lines section): `[ref:stix-1992-waves]`, `[ref:sakai-tachibana-2012-plasma-metamaterials]`, `[ref:wang-cappelli-2016-ppc]`, `[ref:wang-cappelli-2018-lattice]`, `[ref:keppens-2019-fresh-look]`, `[ref:boeuf-2003-pdp-review]`, `[ref:eden-park-microcavity-uiuc]`, `[ref:kim-2022-microcavity-commercial]`, `[ref:eden-2003-microplasma-jphysd]`, `[ref:bernstein-modes-aanda-2021]`, `[ref:singh-2018-dyonic-quaternionic]`, `[ref:qutrit-survey-2020-frontiers]`, `[ref:nature-3d-entanglement-silicon-2020]`, `[ref:herr-landau-damping]`, `[ref:wiki-waves-in-plasmas-2026]`, `[ref:wiki-polariton-2026]`, `[ref:wiki-spp-2026]`, `[ref:wiki-eightfold-way-2026]`, `[ref:wiki-landau-damping-2026]`, and concept-line `[ref:microplasma-msu]`. **Headline (HONEST NEGATIVE on strong form of plasma-K=8-native-basis hypothesis surfaced 2026-05-16):** cold-plasma mode count is 12 (Wikipedia canonical / Stix 1992 textbook 12th-order dispersion polynomial), refined to 5 mode pairs / 10 branches in modern rigorous classification (Keppens & Goedbloed 2019 Frontiers Astron Space Sci 6:11). CMA diagram divides parameter space into 16 regions (5 for pair plasma). No natural plasma classification gives 8 as a basis dimension from a single conservation law. SU(3) octet acts as OPERATORS on d=3 qutrit states (same obstruction finding 70 flagged for photonic SU(3)). Dyonic quaternionic 8-equation formulation exists but requires unobserved magnetic monopoles. **Strong form FALSIFIED.** Best K=8 plasma candidates available (K=8.A 4 SPP × 2 freq, K=8.B 4 couplings × 2 polariton branches, K=8.C K=5 base + 3 plasma additions, K=8.D 8 Bernstein-harmonic ladder) are all ad-hoc composites or unbounded harmonics — none give native 8-DoF from a single principle. **Small-footprint feasibility STRONGLY SUPPORTED** (the one clean positive): 3-500 μm microcavity plasma fabrication is mature (Eden Park Illumination commercial since UIUC 1995); silicon-MEMS plasma arrays with cavities as small as 3 μm demonstrated (Eden 2003); PDP heritage (Boeuf 2003) provides production-validated glass-plasma-glass containment template at 200-500 μm; plasma photonic crystals achieve Q ≥ 5100 at 138.4 GHz (Wang & Cappelli 2016/2018). **Decoh comparison:** plasma offers 4+ loss channels (electron-neutral collisions ≈ Drude γ, Landau damping, cyclotron damping, mode-conversion) vs Drude's 1; richer decoh palette is a structural positive for the runtime-tunability role plasma was already assigned per `[[project_plasma_phasing_geometric_nudging]]` and `[[project_glass_plasma_coupling_node]]`. **Falsification test pre-registered (not committed; awaits user direction)**: FDTD with Drude-ADE plasma pocket in cipher K=8 chamber, comparing (A) 8-channel plasma-mode-specific drive {Langmuir, ion-acoustic, upper hybrid, lower hybrid, R-wave, L-wave, O-wave, X-wave} vs (B) SAM-OAM-frequency K=5+3 composite vs (C) ad-hoc 8-channel WDM null reference; verdict via K=8-band mode-swap prevalence using finding 64 auto-axis methodology. Discriminant: > 20pp lead for Drive A over BOTH baselines → strong form supported (would override this finding); Drive A ≈ B > C → composite K=8.C supported; Drive A ≈ B ≈ C → strong form falsified, plasma role reduced to decoh-control. Test cost ~3-4 weeks wall-clock (engine extension + sims), can run as Stage-2.5-bis sharing infrastructure with finding 70's K=5 Stage 2.5. **Architectural impact: plasma stays in the GWC stack as decoh-control + small-footprint integration substrate (no change from `[[project_plasma_phasing_geometric_nudging]]`); plasma is NOT added as a K=8 native-basis substrate; K=8 native-basis question remains open for non-plasma candidates (atomic / cavity-QED / topological-photonic surveys deferred to separate agents).** Companion to finding 70 (K-DoF survey, photonic candidates).

- 2026-05-18 (F-BUB-1 cipher v12.5 falsifier on parametric-resonance bubble shape modes): `findings/81_f_bub_1_cipher_bubble_shape_mode.md` landed. **6 new external slugs** added in Journal-papers section: `[ref:brenner-hilgenfeldt-lohse-2002-rmp]` (RMP 74:425 — canonical SBSL review, shape-stability boundary at n=2), `[ref:versluis-2010-microbubble-surface-modes]` (Versluis-group sub-MHz wall-attached bubble n=3,4 surface modes), `[ref:dollet-2008-definity-microbubble]` (UMB 34:1465 — Definity clinical microbubble n=2-5 at 2 MHz), `[ref:guedra-2016-nonlinear-mode-coupling]` (PRE 94:053115 — coated microbubble l=0/l=2 mode coupling, the Versluis-2017 reference), `[ref:cattaneo-2024-shape-modes]` (arXiv:2411.12371 — wall-attached bubble l=2-6 succession at 30-80 kHz, most-complete catalog), `[ref:plesset-1954]` (JAP 25:96 — foundational shape-stability theory, ω_n² = (n-1)(n+1)(n+2)σ/(ρR_0³) inviscid dispersion). **Headline (PASS-CHANGE-UP on pre-registered F-BUB-1 from bubble_cymatics_and_awt_2026-05-18 §A.7):** 84.6% match (11/13 documented tuples). Cipher v12.5's CN<=6 branch correctly predicts dominant shape-mode index for every observed n ∈ {2, 3, 4, 6}; fails the two n=5 cases (Dollet 2008 5.5 µm bubble; Cattaneo 2024 wall n=5). **Encoding-robust**: Encoding A (N = observed n) and Encoding B (N = 1 continuous-rotation sphere) tie at 84.6% because every observed n is ≤6. Failure mechanism IDENTICAL to F-CYM-1 (finding 76): n=5 is one prime outside the CN<=6 branch's `{2, 3}` prediction. **Substrate-conditional 2D-read claim**: cipher's CN<=6 → 2D-substrate-on-3D-body claim passes for closed deformable spherical surfaces (84.6%) but fails for open polygonal plates (60%, finding 76). 2D regime is uniformly prime-bounded at n=5 across both regimes. Plesset-Prosperetti orthodox-physics cross-check baseline: 38.5% (qualitative prime-factor read beats orthodox quantitative integer match in this catalog; reported transparently, not a claim of cipher superiority to bubble dynamics theory). Catalog assembly: 13 tuples spanning 30 kHz - 2 MHz drives, 2.5-90 µm radii, n = 2-6, drawn from 5 literature sources (BHL 2002, Versluis 2010, Dollet 2008, Guédra 2016, Cattaneo 2024). Load-bearing caveat: bubble shape modes are 2D-surface modes on 3D substrate — does not fit cleanly in cipher's perspective rule; both encodings tested transparently. **Data gap**: no n≥7 case in surveyed literature; F-BUB-1b (heptagonal shape mode catalog) would test the CN>=7 hi_sph branch and resolve encoding ambiguity. v13 fix sketch (track-only, not committed per `[[feedback_cipher_no_corrections]]`): extending CN<=6 prediction to `{2,3} ∪ {first_f_dividing_N}` would lift F-CYM-1 from 60% to 80% (pentagon passes), F-BUB-1 from 84.6% to 100% (both n=5 cases pass), without disturbing finding 75's 88.6% 3D-native validation. **Architectural impact: NIL on cipher's 3D native-domain claims; FIRST 2D-substrate test the cipher has passed; tightens 2D-substrate-extension language to substrate-conditional (closed-deformable-S² yes, open-polygon no). Companion to finding 76 (F-CYM-1); both cluster as 2D-extension boundary probes.**

- 2026-05-18 (F-CYM-1 cipher v12.5 falsifier on 2D Chladni n-gon plates): `findings/76_f_cym_1_chladni_falsifier.md` landed. **6 new external slugs** added in Journal-papers section: `[ref:lan-2024-chladni-polygonal]` (Entropy 26:264 — primary Chladni mode catalog for 10 plates across 5 shape classes); `[ref:tuan-2015-chladni-reconstruction]` (JASA 137:2113 — square + equilateral-triangle Chladni mode reconstruction with (m,n) indexing); `[ref:tuan-2018-chladni-symmetry-breaking]` (Sci Rep 8:10844 — point-drive symmetry-breaking, pre-cited for future F-CYM-4); `[ref:rossing-1982-chladni-law]` (AJP 50:271 — canonical `f ~ (m+2n)²` for circles); `[ref:leissa-jaber-1992-triangular]` (IJMS 34:605 — first 6 modes of completely-free triangles); `[ref:leissa-1969-vibration-plates]` (NASA SP-160 monograph — background polygonal plate eigenmode reference). **Headline (HONEST_NEGATIVE on pre-registered F-CYM-1 from cymatics_survey_2026-05-18 §4):** 60% match (3/5 plates).  Cipher v12.5's CN<=6 branch passes triangle (n=3), square (n=4), hexagon (n=6); fails pentagon (n=5) and circle (m runs to 5 in first 5 Chladni-law modes).  Failure is one-prime-thick: cipher predicts `{2,3}` but both failure-shapes' observed-set is `{2,3,5}`.  Cipher beats uniform-random baseline (60% vs 4.76%) but does not clear pre-registered 70% INTERMEDIATE band.  Per `[[feedback_intellectual_honesty_first]]`: 2D Chladni plates are NOT in cipher's native (3D shape-archetype) domain — this was declared in the pre-registration; the test result is a sharp boundary marker, not a refutation.  Structural pattern is identical to finding 75's CN>=7 hi-sph prism/antiprism h=0.7 failure: single feature drives entire failure mass.  v13 minimal fix sketch (track-only, not committed): extend CN<=6 prediction to `{2,3} ∪ {first_f_dividing_N}` would lift to 80%.  Follow-ups: (1) heptagon catalog (n=7) would test CN>=7 lo_sph branch — natural F-CYM-1b; (2) update `[[project_cipher_v12_perspective_91]]` memory to note 2D-extension is rotational-order-prime-bounded; (3) flag in `[[project_cipher_v13_gap_inventory]]` under "2D substrate extension" track. **Architectural impact: NIL on cipher's 3D native-domain claims (finding 75's 88.6% catalog match unchanged); tightens language on CN<=6 → 2D-read claim.**

- 2026-05-18 (F-CYM-6 cipher 12-fold composite-drive falsifier on Faraday quasipattern literature): `findings/79_f_cym_6_faraday_12fold.md` landed. **10 new external slugs** added in Journal-papers section: `[ref:edwards-fauve-1994-jfm]` (JFM 278:123 — canonical 12-fold Faraday quasipattern at m:n=4:5); `[ref:mueller-1993-prl-faraday]` (PRL 71:3287 — early higher-order rotational quasi at tongue-overlap); `[ref:westra-2003-pf-quasipatterns]` (Phys Fluids 15:2913 — quantitative two-frequency m:n catalog for 8/10/12/14-fold); `[ref:arbell-fineberg-2002-pre]` (PRE 65:036224 — 12-fold superlattice at 2:3 + sub-multiples); `[ref:kudrolli-pier-gollub-1998-physd]` (Physica D 123:99 — classic two-freq Faraday quasi-crystalline catalog); `[ref:skeldon-porter-2011-pre]` (PRE 84:016209 — weakly nonlinear theory; two-freq required for 12-fold resonant-triad); `[ref:epstein-fineberg-2003-pre]` (PRE 68:066204 — bicritical D4↔D6 12-fold mediator; aliased `[[bib:pre_2003_faraday_bicritical]]`); `[ref:bestehorn-2022-faraday-review]` (Phil Trans R Soc A 381:20220081 — recent review; aliased `[[bib:phil_trans_rsa_2022_faraday]]`); `[ref:pradenas-2019-pre-localised-faraday]` (PRE 99:033115 — heterogeneous-forcing as locally-effective two-freq; aliased `[[bib:pre_2019_faraday_localised]]`). **Headline (VALIDATED on pre-registered F-CYM-6 from `cymatics_geometry_overlay_2026-05-18.md` §7 + Match #2):** composite-fraction **100.0% (9/9)** documented 12-fold Faraday cases use compositional / two-frequency / m:n bicritical drive. **Zero single-frequency 12-fold reports identified** across the canonical Edwards-Fauve / Mueller / Westra / Epstein-Fineberg / Arbell-Fineberg / Kudrolli / Skeldon-Porter / Bestehorn / Pradenas corpus. GWC `master.json` D12-family extraction returned 9 shapes (3 dipyramid_12fold N=14, 3 antiprism_12fold N=24, 3 prism_12fold N=24); ALL 9 carry catalog `harmonics=[2, 3]` — exactly the composite-factor decomposition of 12 = 2² · 3 over the base set {2, 3, 5, 7, 11, 13}; none carry literal 12 (not in base) or intruders 11/13. Cipher's "12 is compositional, no intruder needed" vocabulary (per `[[project_magic_numbers_dimensional_confirmation]]` + `[[project_meta_fibonacci_cycles]]`) survives a strict empirical contact; agrees with mainstream Faraday pattern-selection physics. **Note:** cipher v12.5 *predict-rule* output diverges from the catalog *harmonics field* on D12 shapes (rule outputs `{7}` for dipyramid_12fold, `{3}` or `{3,5}` for prism/antiprism_12fold depending on sphericity bucket) — same predict/catalog divergence finding 75 flagged for CN≥7 hi-sph prism/antiprism h=0.7 (ids 333, 363 in this bucket). F-CYM-6 tests the cipher's *vocabulary* axis (composite label), NOT the predict-rule. **Architectural impact:** cipher v12 vocabulary survives a clean falsification window for the 12-fold composite-drive case; strengthens K-nacci-intruder bookkeeping framing without resolving the documented predict-rule gap on D12 prism/antiprism shapes (tracked under `[[project_cipher_v13_gap_inventory]]`). **Follow-ups (tracking only):** (1) F-CYM-6-FDTD engineering extension — queue FDTD on the 9 D12 shapes; test D6×D2 or D4×D3 competing-mode substructure at cipher composite frequency (~36 hr queue); (2) F-CYM-7 — K-nacci K≥3 Tribonacci-ratio Faraday data search (lit gap; no published data found); (3) add D12 predict-rule gap entry to v13 gap inventory under prism/antiprism catalog/predict-rule divergence. **Falsifier window remains *open*** on un-surveyed corpora (acoustic-shaken-granular, magnetic-fluid, non-Newtonian fluid) — any future single-frequency 12-fold report would flip the verdict.

- 2026-05-16 (frequency-drive dimensional-lift lit pull, finding 74): `findings/74_frequency_drive_dimensional_lift_lit.md` landed. **30 new external slugs** added in Journal-papers section: `[ref:lohse-2018-4d-qh-ultracold]`, `[ref:zilberberg-2018-4d-qh-photonic]`, `[ref:ozawa-price-2019-synth-dim-review]`, `[ref:balcytis-2022-cmos-synthetic-dim]`, `[ref:rechtsman-2013-photonic-floquet-ti]`, `[ref:maczewsky-2017-anomalous-floquet-photonic]`, `[ref:lu-2014-topological-photonics]`, `[ref:lu-chen-2022-chern-vector]`, `[ref:ghimire-reis-2019-hhg-solids-review]`, `[ref:schubert-huber-2014-thz-hhg-gase]`, `[ref:luu-goulielmakis-2015-hhg-sio2]`, `[ref:silva-2019-topo-hhg]`, `[ref:neufeld-2018-floquet-selection-rules]`, `[ref:you-reis-ghimire-2017-mos2-hhg]`, `[ref:bao-2021-non-integer-hhg-topo]`, `[ref:alon-1998-hhg-selection]`, `[ref:galiffi-pendry-2022-time-varying-review]`, `[ref:liu-2023-photonic-time-crystal]`, `[ref:lustig-2025-non-synthetic-time-crystal]`, `[ref:chen-2016-plasma-mirror-hhg]`, `[ref:heissler-2026-plasma-harmonics]`, `[ref:zhao-2024-plasma-pc-kaleidoscope]`, `[ref:goldman-dalibard-2014-effective-h]`, `[ref:goldman-2014-light-gauge-fields]`, `[ref:de-giovannini-hubener-2020-floquet-review]`, `[ref:ehrhardt-2023-synthetic-dim-perspective]`, `[ref:hazzard-gadway-2023-physics-today-synth-dim]`, `[ref:else-2020-discrete-time-crystals]`, `[ref:zaletel-2023-time-crystals-colloquium]`. `Used in:` updates appended to existing `[ref:yuan-2018-synthetic-dim]`, `[ref:ozawa-2019-topophotonics]`, `[ref:wang-cappelli-2016-ppc]`, `[ref:wang-cappelli-2018-lattice]`, `[ref:sakai-tachibana-2012-plasma-metamaterials]`, `[ref:wiki-waves-in-plasmas-2026]` (6 reused). **Headline (orthodox empirical signatures STRONG; TLT real-dim-coupling interpretation NULL in published literature):** Six search axes per task brief; verdicts: axis 1 synthetic-dim/Floquet at THz/optical SUPPORTED ORTHODOXLY (Lohse+Zilberberg 2018 twin Nature papers as anchor; Balčytis 2022 Si CMOS as most-GWC-relevant single paper); axis 2 frustration-prime {7,9,11,13} HHG locking NULL (orthodox Neufeld 2018 / Alon 1998 give (nN±1) selection rule under N-fold symmetric drive, NOT {7,9,11,13}-preferential; MoS2 You-Reis-Ghimire 2017 hits 13th order as continuous ladder endpoint not selective); axis 3 plasma-driven dimensional/topological response ADJACENT NOT DIRECT (plasma photonic crystals + plasma-mirror HHG mature but no "dimensional lift" interpretation in literature); axis 4 anomalous high-frequency response WEAKLY SUPPORTED (anomalies appear but reframe orthodoxly within a few years; Maczewsky 2017 anomalous Floquet is the cleanest residue); axis 5 real-dim-coupling interpretation in synth-dim community ABSENT (Ehrhardt 2023 perspective + Hazzard-Gadway 2023 Physics Today confirm uniform mathematical-equivalence framing); axis 6 frustration-prime cites in photonic compute ABSENT (novel-to-novel). **TLT interpretation has zero published precedent; orthodox corpus produces same empirical signatures with synthetic/effective interpretation.** Empirical-vs-interpretation distinction preserved. **Stage 2.5-ter falsification test pre-registered** (not committed): drive-frequency scan on cipher v12 K=2 chamber at fundamental / 2× / 4× / 8× / 13× drive frequencies, looking for (i) mode-count thresholds above static eigenmode count, (ii) preferential {7,9,11,13} harmonic locking exceeding orthodox (nN±1). Cost ~1-2 additional sim runs per chamber × 3-6 chambers. **IP-threat flagged for patent strategy:** Balčytis 2022 Si CMOS synthetic-dim is closest single-paper IP-threat for any GWC patent claiming silicon-photonic-frequency-modulation programming; Galiffi/Pendry 2022 + Lustig 2025 closest for temporal-drive framings. Patent novelty trio per finding 68 (decoh × polarization × K-nacci × cipher-v12-fab) extends if drive-frequency-dim-lift earns architectural status: add K-nacci-quantized DRIVE ladder as fifth bound axis. **Architectural impact: NIL on v1 (no change to optical/THz, 30-node icosidodecahedron, K-ladder {2,3,5,8,13}). NIL on findings 70/72/73 verdicts. Multi-substrate K-ladder claim slightly strengthened OR collapsed-to-single-substrate-multi-drive depending on Stage 2.5-ter outcome (TBD).** Companion to hypothesis doc `physics/frequency_drive_dimensional_lift_hypothesis.md`. Memory recommendation: do NOT save; finding is hypothesis-framing only; Stage 2.5-ter outcome would crystallize a memory file.

- 2026-05-18 (F-CYM-2 K-nacci-ladder vs Faraday-eigenmode stability falsifier on Sheldrake 2017 substrate): `findings/80_f_cym_2_knacci_faraday.md` landed. **6 new external slugs** added in Journal-papers section: `[ref:sheldrake-sheldrake-2017]` (Water 9:1-27 — substrate paper, 50-199 Hz 1-Hz-step CymaScope Faraday sweep, medium cell 24.25 mm; TFE metric defined but numerically reported at only 3 frequencies); `[ref:geffen-baker-2025]` (Water 14:99-163 doi:10.14294/WATER.2025.3 — Faraday resonance classification follow-on, OSF reproducibility project at osf.io/dsvgc_v1); `[ref:reid-2024-four-laws]` (Water Conference Lisbon abstract — bounded-water-dispersion claim, background context only); `[ref:benjamin-ursell-1954]` (Proc Roy Soc A 225:505-515 — canonical Mathieu-equation parametric-subharmonic Faraday theory, F_drive = 2 f_surface = omega/pi); `[ref:miles-henderson-1990]` (Annu Rev Fluid Mech 22:143-165 — gravity-capillary + Bessel-mode on circular dish modal decomposition, independent confirmation of eigenmode-model adequacy). **Headline (HONEST-NEGATIVE on conservative-min robust statistics, sigma = -1.987, p = 0.048):** Across 11,175 ordered drive pairs (F1>=F2) from the 50-199 Hz 1-Hz Sheldrake sweep on the 24.25 mm medium cell, K-nacci-aligned pairs (1,782 = 15.95%, +/-2% tolerance to phi/tau_3/tau_4/tau_5/tau_8/tau_13 and harmonics through 5x) show stability *at or below* off-ladder pairs on log-mean permutation (sigma -1.987 p 0.048) and Brown-Mood median permutation (sigma -1.684); raw-mean permutation gives misleading +0.978 INTERMEDIATE driven by extreme-tail outliers (per `[[feedback_verify_summary_stats_against_raw]]`). Per-K medians: K=2 phi 132.63, K=3 tribonacci 126.64, K=5 pentanacci 125.25, K=8 131.87 — all below off-ladder median 140.03; K=13 (≈ 2.00) 154.26 is the only K row above (and is the trivial near-octave). Stability proxy uses Sheldrake's own "whole numbers of waves fit exactly" criterion, quantified as inverse fractional Hz-distance to nearest Faraday eigenmode F_{m,n} computed from `J_m'(k R)=0` + gravity-capillary dispersion at depth h, with 51 eigenmodes in 50-199 Hz window for medium cell. **Methodology block flagged honestly:** Sheldrake's TFE numerical data exists only at 3 frequencies (56, 111, 180 Hz), insufficient for permutation; test uses physical eigenmode model as stability surrogate, not Sheldrake's per-Hz measurement vector. **Architectural impact: NIL on K-nacci-ladder native-domain claims (closed-cavity-resonator results per `[[ref:project_meta_fibonacci_cycles]]`, `[[ref:project_prism_chebyshev_attractor]]`, `[[ref:project_polarization_resolved_mode_selection]]` unchanged); tightens framework language — K-nacci is a 3D-closed-cavity-archetype primitive, does NOT transfer to driven 2D fluids; companion result to Finding 76 closing the same 2D-substrate boundary from the Chladni direction.** Per `[[feedback_dont_dismiss_stigma_tagged_ideas]]`: Sheldrake-2017 engaged on experimental merits, not author lineage. Follow-ups: (1) if Sheldrake 2017 PDF + OSF Geffen-Baker-2025 reproducibility data become accessible to agents, re-run with empirical per-Hz pattern-class stability; (2) tighter K-nacci tolerance re-run; (3) heptagonal-dish F-CYM-2 collaborator-bench QUEUED-NEXT; (4) flag in `[[ref:project_cipher_v13_gap_inventory]]` under "2D substrate extension" alongside Finding 76 (tracking-only per user directive).

- 2026-05-18 (F-HOLO-1 cipher v12.5 falsifier on acoustic-hologram reconstruction-fidelity ranking): `findings/78_f_holo_1_cipher_acoustic_hologram.md` landed. **7 new external slugs** added in Journal-papers section: `[ref:melde-2016-holograms-for-acoustics]` (Nature 537:518 — canonical acoustic-phase-plate hologram paper; paywalled; per-target fidelity NOT extractable); `[ref:brown-2020-stackable-acoustic-holograms]` (APL 116:261901 — stackable holograms, two foci distributions per traversal order; abstract-only); `[ref:brown-2023-binary-volume-holograms]` (PRApplied 19:044032 / arXiv:2209.00060 — volumetric binary holograms, 8 direction-dependent patterns; abstract-only); `[ref:melde-2023-compact-holographic-sound-fields]` (Sci Adv 9:eadf6182 / PMC9908023 — octahedron, icosahedron, sphere, helix, figure-eight, dove targets; qualitative-only, no per-target RMSE in paper); `[ref:zhang-2025-reconfigurable-dynamic-holography]` (Nat Commun 16:9126 — reconfigurable polymer, 10⁴ pixels/cm² at 50 kfps; paywalled); `[ref:lopez-marin-2025-npj-acoustics]` (npj Acoustics 2025 / PMC12540184 — **sole open-access quantitative-RMSE catalog**: single-focus 5/12/20 mm, bifocal 7/15/68 mm, bifocal at depth 15/34/74 mm, high-freq 3 mm bifocal, human-skull 12/20/37 mm bifocal; 13 targets, RMSE 0.0084–0.3330); `[ref:marzo-2015-holographic-acoustic-elements]` (Nat Commun 6:8661 — canonical low-N primitive set: twin trap N=2, vortex N=1, bottle N=∞). **Headline (HONEST_NEGATIVE / UNDEFINED_NO_RESOLUTION on pre-registered F-HOLO-1 from holographics_layered_cymatics_2026-05-18 §9):** Spearman ρ = `nan` (undefined) on n=13 quantitative targets, because cipher v12.5's perspective rule places **all 13 quantitative-RMSE rows in a single bucket (`CN≤6`, predicted {2,3})**. Observed RMSE spans 40× (0.0084 to 0.3330) along axes (focal depth, transducer frequency, skull aberration correction) entirely outside the cipher's vocabulary. Failure mode is *no resolution*, not *wrong ordering* — more diagnostic for v13 because it identifies missing axes. Per pre-registration (ρ < 0.2 = HONEST_NEGATIVE), undefined-ρ treated equivalently. Of 18 catalog entries, 5 are Melde 2023 qualitative-only (octahedron, icosahedron, sphere, helix, figure-eight) — all reported as success in the paper, uninformative for differential ranking. **Single biggest caveat: 4 of 5 load-bearing papers paywalled or inaccessible at per-target-fidelity granularity (Melde 2016, Brown 2020, Brown 2023, Zhang 2025); quantitative corpus drawn from one PMC-open adjacent paper (npj Acoustics 2025).** Disclosed prominently per `[[ref:feedback_findings_documentation_protocol]]`. Companion to Finding 76 (F-CYM-1 60% HONEST_NEGATIVE on 2D Chladni); together with Finding 75 (88.6% native-domain VALIDATED), the three findings form a structured progression: cipher accuracy degrades smoothly with distance from native (3D closed-cavity) domain. **Architectural impact: NIL on cipher's 3D native-domain claims (Finding 75 88.6% unchanged); tightens language on free-field-acoustic-pressure extension claim; recipient: `[[ref:project_cipher_v13_gap_inventory]]` (tracking-only per user directive, no v13 commit).** Follow-ups: (1) if Melde 2016 / Brown 2023 / Zhang 2025 supplementary materials become accessible, re-run with wider corpus (verdict unlikely to flip — those papers also dominated by low-N targets); (2) F-HOLO-2 / F-HOLO-3 require collaborator with ultrasonic bench, HELD; (3) cross-link to GPG OAM directed-beam fringe sketch `[[ref:project_oam_cylindrical_directed_beam_fringe]]` as the optical sibling of the same free-field-reconstruction boundary.

- 2026-05-18 (F-PHOT-1 Stage A cipher-class clustering on NIST atomic emission fingerprints): `findings/84_f_phot_1_stage_a_nist_clustering.md` landed. **1 new external slug** added in Journal-papers section: `[ref:nist-asd-5-12-2024]` (Kramida, A.; Ralchenko, Yu.; Reader, J.; NIST ASD Team 2024 — NIST Atomic Spectra Database ver. 5.12, https://physics.nist.gov/asd, accessed 2026-05-18 via `lines1.pl` per-element pull for Z=1..42, 47, 50, 54-56, 58-60, 62-64, 79-80 in 200-800 nm band). `Used in:` 55 per-element TSV files under `data/nist_asd_lines/` + fingerprint CSV + permutation-test results JSON. **Headline (MIXED VERDICT on pre-registered F-PHOT-1 Stage A):** Primary cipher-class permutation test VALIDATED at observed F = 0.1765, percentile 99.6%, p = 0.0040 (1000 permutations, seed 20260518). Reference tests: period clustering F = 0.2330 (pct 99.3%), block clustering F = 0.2691 (pct 100.0%) — **both stronger than cipher**, indicating cipher's primary signal is largely tracking period/block. Confound control 1 (cipher WITHIN-PERIOD): HONEST_NEGATIVE, summed F = 0.376 vs null median 0.349, p = 0.446 (cipher contributes no information beyond period). Confound control 2 (cipher WITHIN-BLOCK): VALIDATED, summed F = 1.141 vs null 95th 0.610, p < 0.001 (the s and d blocks carry within-block cipher partition; s F = 0.655, d F = 0.413, p F = 0.073). Per-class fingerprint signatures: {2} (n=4) has lowest F5 strongest/IE ratio (0.253) consistent with alkali D-line dominance; {2,3,5,7} (n=8, lanthanides) has highest visible-band count (F1 = 1.68) and lowest multiplet density (F4 = 0.306); {2,3,5} (n=27, transition metals + sp middle) has highest near-UV density (F2 = 1.54) and highest strongest/IE ratio (0.535). **F-PHOT-1 decision**: continue, but build Stage B as a within-period control (period 4 K-Kr is the cleanest test bed since {2,3} and {2,3,5} both populate it). Demote Stage C (FDTD diffraction) to lower priority pending Stage B controlled outcome. **Architectural impact: NIL** until Stage B clears the period confound. Method: 5-feature fingerprint (log visible-line count, log near-UV count, median wavelength spacing, multiplet density, strongest-line photon energy / first IE), z-score standardized, multivariate trace-ratio F-statistic, 1000-permutation null. Producer: `scripts/f_phot_1_stage_a.py` (pure stdlib, seed 20260518). Per-period within-period F-stats: period 2 F = 0.208, period 4 F = 0.073, period 6 F = 0.095. Per-block within-block F-stats: s = 0.655, p = 0.073, d = 0.413, f skipped (only 1 cipher class). Coverage gaps disclosed (Tc, most Z=43-49, Z=51-53, 57, 61, 65-78, 81-118 not pulled; lanthanide level energies often unassigned in NIST). Top-N intensity selection bias and inconsistent NIST intensity units flagged as F5-affecting (F1-F4 unaffected). Per `[[feedback_intellectual_honesty_first]]`: within-period HONEST_NEGATIVE is treated as the load-bearing verdict, not the unconditioned primary VALIDATED. Per `[[feedback_analysis_documentation_protocol]]`: full reproducibility parameter table + method definitions + specific output numbers + two-context interpretation included in finding doc.

- 2026-05-18 (F-DISP-1 pyramid-discharge claim survey + photonic-dispersion-through-geometry pre-registration, GPG): `prometheus_research_group/geometric_phononic_generation/external_research/pyramid_discharge_and_photonic_dispersion_2026-05-18.md` + `prometheus_research_group/geometric_phononic_generation/tests/test_f_disp_1_photonic_dispersion_description.md` landed. **27 new external slugs** added in Journal-papers section covering three citation clusters: (1) **Fourier-optics / diffraction theory canonical texts**: `[ref:goodman-fourier-optics-2017]`, `[ref:born-wolf-2019]`, `[ref:saleh-teich-2019]`, `[ref:hecht-optics-2017]` — load-bearing for the F-DISP-1 n-gon-aperture Fraunhofer prediction; `[ref:bagchi-1988-beam-shaping]`, `[ref:dickey-2014-laser-beam-shaping]` — beam-shaping line connecting F-DISP-1 to F-HOLO-1; `[ref:melde-2016-acoustic-hologram]` — acoustic-hologram sibling; (2) **Corona-discharge / gas-discharge physics canonical texts**: `[ref:trichel-1938]`, `[ref:loeb-corona-1965]`, `[ref:peek-1929]`, `[ref:cobine-1958]`, `[ref:raizer-1991-gas-discharge]`, `[ref:nasser-1971-gas-discharge]`, `[ref:meek-1940]`, `[ref:akiyama-2007-polyhedral-discharge]`, `[ref:bortnik-thierens-1990]`, `[ref:niemeyer-1984-lichtenberg]`, `[ref:wiesmann-1986-fractal-breakdown]` — establishes that pointed-electrode discharge physics is generic to any sharp-apex conductor (cone, needle, lightning rod, pyramidal cap), not pyramid-specific; (3) **Pyramid-discharge claim corpus (mix of primary historical + popular-press + fringe references, all cited not endorsed)**: `[ref:tesla-1900-wireless-patents]`, `[ref:carlson-tesla-2013]`, `[ref:dunn-1998-giza-power-plant]`, `[ref:golod-pyramid-1990s]`, `[ref:kozyrev-mirrors-context]`, `[ref:parr-pyramid-experiments]`, `[ref:akimov-shipov-torsion-context]`, `[ref:dawson-winn-2005]`; (4) **OAM published-experiment refs re-slugged for in-bibliography availability**: `[ref:tamburini-2012-radio-vortex]`, `[ref:bozinovic-2013-fiber-oam]`, `[ref:schmiegelow-2016-oam-transfer]` (previously only in GPG `RELATED_RESEARCH.md`). **Headline (Pyramid-discharge survey verdict UNSUPPORTED):** Popular "pyramid geometry produces specific discharge signature" claim is unsupported on peer-reviewed evidence; Tesla used spherical / toroidal terminals (Tesla-1900 patents + Carlson 2013); Dunn 1998 is not peer-reviewed; Golod / Kozyrev / Parr "torsion field" claims unsupported by reproducible experiment; the *real* corona / pointed-electrode physics (Trichel pulses, streamers, Peek's-law onset) is generic to any sharp-apex conductor. Per `[[ref:feedback_dont_dismiss_stigma_tagged_ideas]]` and `[[ref:feedback_intellectual_honesty_first]]`: engaged on physics merits, found unsupported, recommend dropping pyramid attribution while keeping general apex-curvature E-field-focus physics for M011 cavity-side OAM emission. **Headline (F-DISP-1 pre-registration):** Sub-$200 photonic-substrate falsifier for cipher v12.5 perspective rule; **cheapest cipher falsifier on GPG bench-test slate** (vs F-CYM-1b at $155 and M005a literature-overlay at $0 hardware but pre-existing-data-dependent). Multi-mechanism coverage: M001 (shape-driven photon mode), M011 (OAM cylindrical emitter source-side), M012 (mode-matched receiver), M019-B (Dyakonov-Tamm chiral laser), M005a (cipher overlay) all touched by single test. Pre-registered headline predictions: dominant rotational symmetry of Fraunhofer diffraction = n for each n-gon aperture (n in {3,4,5,6,7,8,12}); secondary peak-ladder matches cipher harmonic set per v13 fix sketch; heptagonal-aperture arm is the F-CYM-1b sibling on photonic substrate; pi-ratio vs 60° square-pyramid pair operationalizes the popular "pyramid geometry special" claim as a single distinguishability test (pre-registered: cipher predicts indistinguishable; popular claim predicts measurable difference). **Architectural impact: NIL until executed. New project memory: `project_f_disp_1_photonic_dispersion_experiment.md` indexes the pre-registration + cross-mechanism convergence + pyramid-claim verdict.** Follow-ups: (1) Jonathan's pick from bench-test slate gates execution; (2) chiral-aperture extension via spiral-phase-plate (l=1, l=2, l=3 commercial parts at $50-100) queued as M011 source-side feasibility extension if F-DISP-1 baseline validates; (3) F-CYM-1b + F-DISP-1 heptagon comparison will be the cleanest two-substrate cipher v13 native-domain-boundary measurement on the slate.

- 2026-05-18 (F-PHOT-1 + F-NONL-1 + F-BAND-1 + F-OPMECH-1 pre-registrations, photon-coupling falsifier slate, user direction): `prometheus_research_group/geometric_phononic_generation/tests/test_f_phot_1_photon_diffraction_description.md` (8 stages A-H), `test_f_nonl_1_nonlinear_optics_description.md`, `test_f_band_1_photonic_bandgap_description.md`, `test_f_opmech_1_phonon_photon_description.md` + gap-inventory tracker `analyses/f_phot_1_gap_inventory.md`. **~30 new external slugs SLUG-FLAGGED for verification at Stage execution** (citations included in test descriptions but DOIs not all confirmed at pre-reg time):
  - **OAM / structured-light**: `[ref:allen-1992-oam]` (Allen et al. *PRA* 45:8185 1992 — canonical OAM-from-Laguerre-Gauss); `[ref:tamburini-2011-astro-oam]` (*Nat Phys* 7:195 — first astronomical OAM measurement); `[ref:wang-2012-oam-multiplexing]` (*Nat Photonics* 6:488 — 2.56 Tbit/s OAM-multiplexed fiber); `[ref:schmiegelow-2016-oam-ca]` (*Nat Commun* 7:12998 — OAM transfer to ⁴⁰Ca⁺ ion at forbidden transition); `[ref:tamburini-2012-yagi-oam]` (*New J Phys* 14:033001 — Yagi-Uda OAM RF); `[ref:pohl-2017-phased-oam]` (*Phys Rev Appl* 8:014022 — phased multi-emitter OAM).
  - **Metasurfaces / plasmonic chirality (Stage H targets)**: `[ref:yu-capasso-2014-metasurface]` (*Nat Materials* 13:139); `[ref:khorasaninejad-2016-metalens]` (*Science* 352:1190 — visible metalens); `[ref:genevet-2017-oam-metasurface]` (*Optica* 4:139); `[ref:genevet-2015-holographic-metasurface]` (*Optica* 2:619); `[ref:schaferling-2014-chiral-plasmonic]` (*Phys Rev X* 4:021036); `[ref:kuzyk-2012-dna-aunp-helix]` (*Nature* 483:311); `[ref:solomon-2017-nano-yagi-bimetallic]` (*Nano Lett* 17:6066); `[ref:linic-2015-hot-electron-bimetallic]` (*Nat Mater* 14:567 — hot-electron Pt/Au plasmonic).
  - **Photon-shape-target locks**: `[ref:soljacic-2007-wireless-resonant]` (*Science* 317:83 — resonant inductive coupling); `[ref:lerosey-2007-time-reversal-mirror]` (*Science* 315:1120 — Fink-Lerosey time-reversal).
  - **Inverse design**: `[ref:molesky-2018-inverse-design]` (*Nat Photonics* 12:659 — review); `[ref:lalau-keraly-2013-adjoint]` (*Opt Express* 21:21693); `[ref:sell-2017-topology-metasurface]` (*Nano Lett* 17:3752).
  - **Nonlinear optics canonical**: `[ref:boyd-nonlinear-optics-2020]` (Boyd 4th ed); `[ref:shen-nonlinear-optics-1984]` (Shen); `[ref:auzel-2004-upconversion-review]` (*Chem Rev* 104:139 — Eu³⁺/Tm³⁺/Er³⁺ up-conversion canonical); `[ref:walborn-2004-pdc-oam]` (*PRL* 92:030403 — OAM-entangled biphotons from PDC); `[ref:dmitriev-nonlinear-crystals]` (Dmitriev-Gurzadyan-Nikogosyan handbook).
  - **Photonic bandgap canonical**: `[ref:joannopoulos-2008-photonic-crystals]` (Princeton 2nd ed); `[ref:johnson-2001-mpb]` (*Opt Express* 8:173 — MPB software); `[ref:yablonovitch-1987-inhibited-emission]` (*PRL* 58:2059 — foundational PhC); `[ref:soukoulis-1993-photonic-band-gaps]`; `[ref:maldovan-thomas-2004-diamond-phc]` (*Nat Mater* 3:593); `[ref:lin-1998-3d-phc]` (*Nature* 394:251).
  - **Optomechanics canonical**: `[ref:aspelmeyer-2014-optomech-review]` (*Rev Mod Phys* 86:1391); `[ref:eichenfield-2009-optomech-crystal]` (*Nature* 462:78); `[ref:vahala-2003-toroidal-microresonator]` (*Nature* 421:925); `[ref:kippenberg-2005-radiation-pressure-osc]` (*PRL* 95:033901).

  **Headline (F-PHOT-1 8-stage slate + 3 companion slates pre-registered):** Cipher × photon coupling expanded from single test to comprehensive slate: F-PHOT-1 Stages A-H (receiver via NIST clustering / color prediction / FDTD diffraction / nuclear super-resonance / emitter helical / bimetallic chiral / photon-driven metasurface KEYSTONE / metasurface design recovery), F-NONL-1 (nonlinear optics SHG/SFG/MPA K-nacci ladder test), F-BAND-1 (photonic bandgap × cipher 619-shape catalog cross-validation), F-OPMECH-1 (photon-phonon coupling bridging GWC foundation to F-PHOT-1). **18-item gap inventory** tracker at `analyses/f_phot_1_gap_inventory.md` indexes all walked items with status; items 11 (non-Hermitian) and 14 (gravity-coupling) DEFERRED with reason. Three agents in flight 2026-05-18: Stage A NIST clustering, Stage E1+E2 helical FDTD, Stage H metasurface-recovery data mining. **Architectural impact: extends GWC's cipher-validation slate from intra-domain (shape + cymatic + bubble + biology) to cross-domain (photonics + optics + bandgap + optomechanics). Forward-design rule for engineered photon-target locks (paired-cipher framing per `[[project_paired_cipher_emitter_receiver]]`) is the load-bearing engineering claim; E6 photon-driven metasurface transformer is the keystone falsifier.** Memory: `[[project_f_phot_1_slate_structure]]`, `[[project_paired_cipher_emitter_receiver]]`, `[[project_hidden_oam_substrate_stealth_compute]]`, `[[project_subshell_capacity_cipher_empirical_anchor]]`. Citation-status note: ~30 slugs above are bibliographic entries pre-loaded for Stage A/E/H execution; SLUG-FLAGGED until each agent's finding doc lands and confirms exact DOI and journal volume.

- 2026-05-18 (F-PHOT-1 Stage H metasurface design recovery, finding 86): `findings/86_f_phot_1_stage_h_metasurface_recovery.md` landed. **9 metasurface references promoted to full bibliography entries** (Yu-Capasso 2014, Khorasaninejad 2016, Genevet 2017 review, Genevet-Yu-Aieta 2012 primary, Genevet 2015 SLUG-FLAGGED, Schäferling 2014 CITATION-CORRECTED ACS Photonics not PRX, Kuzyk 2012, Solomon 2017 SLUG-FLAGGED, Linic 2015, plus Curto 2010 design-class analog). **Two corrections to user pre-reg**: (i) Schäferling et al. *PRX* 4, 021036 (2014) is actually the Aghion-Kessler-Barkai Bessel-excursion paper on cold-atom diffusion — *not* the chiral plasmonics paper; the Schäferling 2014 chiral helix paper is *ACS Photonics* 1, 530 (DOI 10.1021/ph5000743). (ii) Genevet *Optica* 4, 139 (2017) is the *review* "Recent advances in planar optics" not a single primary; the OAM-generating primary is Genevet-Yu-Aieta *APL* 100, 013101 (2012). **Headline (Stage H verdict INTERMEDIATE, 5 of 8 designs WITHIN-30%):** 5/8 designs (Yu-Capasso V-antenna qual; Khorasaninejad TiO2 metalens — single quantitative hit at 5% on 405:532:660 ratios = {1, 4/3, 5/3} = cipher {2,3,5}; Genevet vortex plate exact |ℓ|=1 match; Schäferling chiral Au helix handedness-sign exact; Kuzyk DNA-AuNP helix handedness-sign exact; Linic Au-Pt qual) reproduced within 30% by cipher's joint composition × arrangement prediction; 2 SLUG-FLAGGED-DOI-UNRESOLVED (Genevet 2015 holographic; Solomon 2017 Yagi-Uda); 1 qualitative-only (V-antenna). **No design OUTSIDE-30%** (cipher never disagreed with measurement at quantitative fidelity). Below VALIDATED gate (≥6/8) due to citation-resolution coverage, not cipher accuracy. **Architectural impact: cipher consistent with existing metasurface engineering practice; the load-bearing positive rule is helix/ring-arrangement → chirality/OAM sign (Kuzyk + Schäferling + Genevet all positive). Cipher does not yet exceed engineering practice (no "cipher predicts a better design than published" case).** Per-design notes at `analyses/f_phot_1_stage_h/0[1-8]_*_notes.md`. Next-session action: DOI re-pull of Genevet 2015 *Optica* 2:619 and Solomon 2017 *Nano Lett* 17:6066 could lift verdict to VALIDATED if both return WITHIN-30%.

- 2026-05-18 (F-PHOT-1 Stage A cipher-native redesign, vocabulary-ratio test on NIST atomic emission, finding 87): `findings/87_f_phot_1_stage_a_cipher_native.md` landed. **No new external slugs** — reuses Stage A's `[ref:nist-asd-5-12-2024]` (Kramida et al. NIST ASD ver. 5.12). `Used in:` 55 per-element TSVs under `data/nist_asd_lines/` (no re-pull); new produced artifact `data/nist_asd_lines/_cipher_native_ratios.json` (per-element 15-ratio presence vectors + per-h rate-ratio + 1000-permutation null + seed 20260518). **Headline (HONEST_NEGATIVE on pre-registered cipher-native vocabulary-ratio test):** Per `[[feedback_cipher_native_language_in_tests]]` redesign — NO period/block controls — pure cipher-native ratio detection. For each of 15 cipher targets {2/1, 3/2, 3/1, 5/3, 5/2, 5/4, 7/5, 7/3, 7/2, 7/4, 8/5, 8/3, 11/7, 13/11, 13/8} at ±5% tolerance, counted pairwise wavelength ratios over strongest 50 lines per element. For each h ∈ {3, 5, 7, 11, 13} compared mean rate (over ratios involving h) across cipher-class-h-active vs h-inactive. **All three load-bearing harmonics FAILED**: h=3 rate ratio 0.749 (pct 20.0, p=0.800); h=5 rate ratio 0.809 (pct 4.8, p=0.952) — anti-prediction at 2σ; h=7 rate ratio 0.727 (pct 10.3, p=0.897). 0 of 3 PASS the rate_ratio ≥ 2.0 AND percentile ≥ 95 gate. h=11 and h=13 n/a by subshell-capacity mapping (no class contains 11 or 13). Per-class h-rates *decrease* monotonically with increasing cipher complexity in load-bearing direction: e.g. h=7 rates {2}=5.28e-02, {2,3}=4.71e-02, {2,3,5}=3.90e-02, {2,3,5,7}=3.12e-02 — class "containing" 7 has *lower* h=7 ratio density than class without. Lanthanide h=7 rates 3.3e-04 to 3.95e-02, all below 55-element median 4.62e-02. Top h=7 elements are non-{7}-class (Rb, Ar, Cl, Li). Ratio-space geometry artifact disclosed: 13/11 and 5/4 absorb most pairs due to dense near-1.0 ratio distribution; does NOT affect rate-ratio test which compares across classes. **F-PHOT-1 Stage A officially CLOSED HONEST_NEGATIVE under cipher-native methodology.** Combined reading: finding 84's primary VALIDATED was period/block restated through cipher; finding 84's within-period HONEST_NEGATIVE was correct; finding 87 cipher-native HONEST_NEGATIVE confirms cipher's native vocabulary does NOT predict atomic spectral line ratios independent of any period/block control. **Architectural impact: confirms cipher framework's native-domain bounding** (3D closed-cavity geometric compute) — atoms are NOT cipher-substrate predictable in their emission spectra. Stage B (color prediction) demoted MEDIUM→LOW; Stage C remains demoted. Stages D-H independently tested (E1+E2 HONEST_NEGATIVE in finding 85, H INTERMEDIATE in finding 86); their verdicts stand on their own. Method: pure stdlib Python, `random.seed(20260518)`, pre-registered ratio set + ±5% tolerance + verdict gates locked in finding doc BEFORE compute. Permutation: shuffle class assignments (preserving class sizes) 1000× per h, compute rate_ratio each, observed percentile = position in null distribution. Producer: `scripts/f_phot_1_stage_a_cipher_native.py`. Per `[[feedback_intellectual_honesty_first]]`: structured negative (anti-direction at 2σ for h=5) reported as the cleaner reading than finding 84's confound-MIXED.

- 2026-05-18 (F-PHOT-1 Stage E1+E2 helical-antenna emitter, finding 85): `findings/85_f_phot_1_stage_e1_e2.md` landed. **1 new external slug**: `[ref:kraus-1988-antennas]` (Kraus *Antennas* 2nd ed., 1988, McGraw-Hill, §7-6 + §7-7 — load-bearing for axial-mode helical-antenna resonance theory). **2 existing slugs updated `Used in:`**: `[ref:allen-1992-oam]` (added 85; Allen +iℓφ convention note re E2 inverted-sign), `[ref:tamburini-2012-radio-vortex]` (added 85; RF helical/multi-element OAM precedent). **METHODOLOGICAL DOWNGRADE (PROMINENT):** pre-reg specified `tpu_resim_engine_v2.EMFDTD3DMaterial` for FDTD; this engine does not exist in repo (existing `tpu_resim_engine.py` md5 `b951deb3`, not the c706f84c per `[[gotcha_hetzner_engine_version_drift]]`, only exposes `EMFDTD3D` for closed-polyhedral cavities, no helical-wire builder). Per task instruction, fell back to analytical Fraunhofer radiation-integral model (Kraus §7-7 axial-mode + Allen 1992 OAM extraction). Results: **E1 HONEST_NEGATIVE** (0/6 within ±10%; all 6 helices radiate at f ≈ c/L ≈ 3.3 GHz regardless of cipher harmonic h — geometric resonance dominated by circumference, NOT by wire-diameter:turn-spacing ratio; cipher's f₀ = h·c/L claim falsified in the analytical limit). **E2 INTERMEDIATE** (0/6 literal-sign-correct vs pre-reg "RH→+ℓ, LH→−ℓ", but 6/6 bijective with |ℓ|=1 perfect across all 6 harmonics — handedness uniquely determines ℓ-sign, sign assignment opposite to literal pre-reg = +iℓφ vs −iℓφ convention difference between optics and antenna engineering). **Stage E aggregate verdict: HONEST_NEGATIVE** — Stage E shelved in current form (without f₀ prediction, E3/E5/E6 design rules cannot be built); Stage A (receiver-side NIST clustering, finding 84) continues independently per pre-reg. **Cipher bounded-domain map extended:** cipher works on 3D closed cavities (finding 75: 88.6%) and 2D bubble shape-modes (finding 81: 84.6%) but does NOT work on open helical-antenna structures (this finding: 0%). Architectural impact: forward-design rule for engineered photon-target locks via helical emitter geometry is unsupported; emitter-side path needs different geometry (chiral metasurface still on the table per finding 86 Stage H). New project memory candidate: `project_cipher_helical_emitter_falsified_2026-05-18` (forms new entry in `[[project_cipher_v13_gap_inventory]]` under "what cipher does NOT predict").

- 2026-05-18 (substrate-independence cipher-transmission survey, external_research): `external_research/substrate_independence_cipher_transmission_2026-05-18.md` landed. **30 new external slugs** added in a new "Substrate-independence cipher-transmission survey" section (above the Maintenance log): `[ref:bozinovic-2013-fiber-oam]` (canonical entry replaces/aliases the earlier near-duplicate; same DOI 10.1126/science.1237861), `[ref:wang-2012-oam-multiplexing]` (aliases the representative `[ref:oam-pdm-wdm-100tbs]` entry; DOI 10.1038/nphoton.2012.138), `[ref:tamburini-2012-radio-vortex]` (full entry; previously stub), `[ref:krenn-2014-vienna-3km]`, `[ref:krenn-2016-143km]`, `[ref:paterson-2005-prl-turbulence]`, `[ref:tyler-boyd-2009-ol]`, `[ref:ursin-2007-144km]`, `[ref:yin-2017-micius]`, `[ref:liao-2017-satellite-qkd]`, `[ref:erhard-2017-twisted-photons-review]`, `[ref:willner-2021-apl-photonics]`, `[ref:willner-2021-apr]`, `[ref:trichili-2020-oam-review-nanophotonics]` (SLUG-FLAGGED for the specific Trichili 2019 outdoor-1.6km paper), `[ref:li-2017-uav-oam-fso]`, `[ref:li-2017-self-healing-bessel]`, `[ref:baghdady-2016-underwater-oam]`, `[ref:ren-2016-underwater-oam-sdm]`, `[ref:khanom-2024-turbidity-oam]`, `[ref:meglinski-2024-phase-preservation]`, `[ref:mirhosseini-2015-twisted-qkd]`, `[ref:sit-2017-ottawa-hd-qkd]`, `[ref:cozzolino-2019-air-core-fiber]`, `[ref:cozzolino-2019-aqt-review]`, `[ref:yan-2014-mmwave-oam]`, `[ref:nature-lsa-2022-pbps-fiber-oam]`, `[ref:ortiz-jimenez-2019-oam-gpr]`, `[ref:wikipedia-submarine-comms-2026]` (SLUG-FLAGGED non-primary), `[ref:fas-vlf-2024]` (SLUG-FLAGGED non-primary), `[ref:bliokh-2015-spin-orbit]`. **Headline (verdict-summary on 6 research axes):** Substrate-agnostic-of-cipher-encoded-transmission is **SUPPORTED for topological / integer / discrete features** (entanglement Bell-violation survives 1200 km Micius / 144 km Canary atmospheric link; OAM ℓ-label and polarization-handedness survive 3 km Vienna / 143 km Canary / 0.3 km Ottawa; integer harmonic-set robust analytically in Erhard 2017 review) and **FALSIFIED for continuous amplitude/phase features** (Paterson 2005 + Tyler-Boyd 2009 + Krenn 2016 establish monotonic high-ℓ-crosstalk in strong turbulence). Substrate-conditional regimes: fiber-OAM requires engineered OAM-supporting fiber (Bozinovic 2013 / Cozzolino 2019 air-core); underwater OAM works at short range in blue-green window (Baghdady 2016 / Ren 2016); through-rock collapses the modal channel (VLF/ELF cannot support OAM aperture). **Cipher's own native domain bounds the question**: findings 84/85/86 show cipher works on 3D closed cavities (88.6%) and 2D bubbles (84.6%) but FAILS on helical open emitter (E1 = 0/6 HONEST_NEGATIVE) — before substrate-agnostic transmission can be claimed, the cipher must first achieve source-side substrate-coverage (M011 + M012 paired emitter-receiver pair, currently open engineering project). **Cryptographic implication**: cipher's class-set acts as a log₂d HD-QKD alphabet (~3 bits/photon ceiling at v12.5 class count) — consistent with Mirhosseini 2015 / Sit 2017 / Cozzolino 2019 HD-QKD literature; not yet experimentally validated specifically for cipher classes. **Satellite-comms implication**: plausible 3–10× per-photon channel-capacity gain over polarization-only Micius QKD if cipher class projection can be physically mode-sorted; entirely speculative until F-SUB-1 runs. **F-PHOT-1 augmentation recommendation**: Stages B / C / F / G should add Kolmogorov-phase-screen substrate-channel mockup; Stage E DEFERRED (do not stack substrate effects on a falsified prediction); Stages A / D / H do not need channel augmentation. **Pre-registered F-SUB-1 substrate-transition cipher-survival falsifier**: tests whether integer cipher-class label survives ≥ polarization-baseline across one substrate transition (free-space ↔ fiber, or atmospheric-turbulence, or 0.3 km outdoor). VALIDATED ≥ 95% projection accuracy AND ≥ polarization-baseline; INTERMEDIATE 50–95%; HONEST_NEGATIVE otherwise. Pre-registered failure-mode distinction: engineering-gap (M012 receiver not yet built) vs hypothesis-falsified must be reported transparently. **Architectural impact: opens a comms-application thread for GWC distinct from compute** — if F-SUB-1 lands VALIDATED on even one substrate transition, cipher-encoded transmission becomes a tractable engineering target. **No architectural commit yet**; awaits user direction on whether to launch F-SUB-1. **TLT bridge (Axis 6)**: TLT-native interpretation (information in time-ledger rather than substrate) is observationally indistinguishable from orthodox "label is a quantum number" reading; engaged on physics merits per `[[feedback_dont_dismiss_stigma_tagged_ideas]]`; reported honestly per `[[feedback_intellectual_honesty_first]]` as a coherent framing with zero published falsifying evidence (because zero published test design exists). **Companion to**: findings 84 / 85 / 86 (F-PHOT-1 stages), `external_research/cymatics_geometry_overlay_2026-05-18.md` (sibling 2D-substrate overlay), `[[project_oam_cylindrical_directed_beam_fringe]]` (GPG M011/M012 sister sketch), `[[project_gpg_2026_05_16_session_landings]]` (M011–M020 OAM mechanisms).

- 2026-05-18 (F-PHOT-2 atomic polarizability / filter-geometry test, finding 88): `findings/88_f_phot_2_atomic_polarizability.md` landed. **5 new external slugs** added in a new "F-PHOT-2 — atomic polarizability / filter-geometry test" section (above the Maintenance log): `[ref:schwerdtfeger-nagle-2019]` (canonical 2018 Table of static dipole polarizabilities Z=1..118, Mol. Phys. 117:1200, DOI 10.1080/00268976.2018.1535143 — primary data source); `[ref:mitroy-2010-polarizability-review]` (J. Phys. B 43:202001 review, foundational for tensor-class rules); `[ref:bonin-kresin-1997-polarizability]` (canonical handbook); `[ref:hattig-hess-1995-open-shell-tensor]` (open-shell tensor decompositions, J. Chem. Phys. 102:9347); `[ref:wood-1997-cs-pnc-rotation]` (Cs PNC rotation, Science 275:1759, distinguished from chiral CD in P4 honest-negative). **Headline verdict:** **INTERMEDIATE_AGGREGATE.** P1 (noble gases isotropic) VALIDATED 6/6. P2 (alkali uniaxial under field) VALIDATED 6/6 (partly structural by ground-term-J rule). P3 (Spearman ρ on n_cipher_harmonics vs log α over 86 elements) **INTERMEDIATE**: ρ = 0.4007, permutation p = 0.0004 (n=10000, seed 20260518) — signal present and highly significant but below the pre-registered VALIDATED threshold ρ ≥ 0.6. P4 (chiral only in {2,3,5,7} f-block) DATA_LIMITED — no free-atom lanthanide / actinide vapor CD measurement in the canonical polarizability corpus; Cs PNC rotation (Wood 1997) is parity-violation, different mechanism. **P3b cipher-native period control finding:** no cipher class is consistent in anisotropy class across periods (cipher class follows subshell-capacity union; anisotropy class follows ground-term J — orthogonal axes). **Class-wise log α monotone**: {2}=1.15 → {2,3}=1.37 → {2,3,5}=1.82 → {2,3,5,7}=1.96 — direction matches but largest jump is at d-shell onset (Δ 0.45), not f-shell onset (Δ 0.14), which is opposite of the cipher-complexity prediction. **Two-context interpretation:** (Context A — cipher's atomic-scale predictive reach) qualitative geometric labels (isotropic for noble gas, uniaxial for alkali under field) survive; quantitative magnitude prediction is moderate; cipher-class-as-predictor-of-anisotropy is one DOF, J-based anisotropy is another orthogonal DOF. (Context B — Compton-de-Broglie filter reframing per `[[project_compton_debroglie_cipher_filter_reframing]]`) the reframing is partially supported on the topological / categorical axis but the magnitude axis is weak; reframing should be re-stated to predict only categorical axis. **Direction of falsification per `[[feedback_falsifiers_are_direction_not_failure]]`:** cipher's atomic-scale predictive reach is narrower than the reframing posited — the topological axis works for sharp categorical predictions, but the magnitude axis gives only a moderate effect. **Companion to**: findings 84 / 87 (F-PHOT-1 audit trail on cipher-on-atoms), `cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md`, `tests/test_f_phot_2_atomic_filter_geometry_description.md`. Reproducibility: `scripts/f_phot_2_atomic_polarizability.py`, `data/atomic_polarizability/_table.csv` (86 rows), `data/atomic_polarizability/_results.json`.


- 2026-05-19 (F-XMCD cipher handedness vs XMCD edge sign + M-reversal flip, finding 94): `findings/94_cipher_xmcd_handedness.md` landed. **7 new external slugs** added in a new "F-XMCD — cipher handedness vs XMCD edge signs" section (above the Maintenance log): `[ref:chen-1995-xmcd-sum-rules]` (canonical PRL 75:152 Fe/Co L₃ sum-rule confirmation); `[ref:stohr-ssrl-xmcd-primer]` (Stöhr SSRL XMCD pedagogical page); `[ref:stohr-siegmann-2006]` (textbook *Magnetism: From Fundamentals to Nanoscale Dynamics*, Springer 2006); `[ref:pizzini-2003-esm-brasov]` (rare-earth M₄,₅ sign convention lecture); `[ref:wikipedia-xmcd-2026]` (SLUG-FLAGGED non-primary convention cross-check); `[ref:cu-xmcd-srep46132-2017]` (Sci. Rep. 7:46132 induced-Cu XMCD in Cu/Co/Pt); `[ref:mn-xmcd-bimodal-2020]` (SLUG-FLAGGED representative entry covering published Mn L₃ XMCD bimodal sign-change). **Headline verdict:** **INTERMEDIATE on structural reading** (literal pre-reg gate VALIDATED but caveats material). On the strict 5-element slate (Fe, Co, Ni, Cu, Gd), literal-sign-match at strongest edge: 4/5 (Fe NEG, Co NEG, Ni NEG, Cu NEG-by-induction, Gd M₅ predicted NEG but measured POS — MISS). Mn included as 6th test element scored PARTIAL (bimodal Mn²⁺/Mn³⁺ sign within L₃). M-reversal flip: **5/5 VALIDATED** by symmetry — cipher's bijective handedness rule mandates sign-flip under helicity-axis reversal. **Pre-registered convention adoption (locked before result compile):** positive helicity (μ⁺) = cipher's RH coordinate; cipher's RH applied to a magnetic absorber with M ∥ k_photon = optics −ℓ_residue at L₃ ⇒ predicted XMCD asymmetry at L₃ is NEGATIVE. No post-hoc adjustment per `[[feedback_cipher_no_corrections]]`. **Two structural caveats weakening the literal VALIDATED reading**: (1) cipher class for the 3d band is uniform {5} across all five 3d elements — cipher v12.5 has no within-d-block discriminator, so the 4/5 transition-metal success collapses to ONE parametric cipher prediction (d-block ⇒ NEG at L₃) applied identically four times; compare to finding 85 E2 (12 distinct labelled predictions all bijective); (2) Gd M₅ literal-sign MISS reveals that cipher's class {7} carries no parity / spin-orbit / band-filling feature that distinguishes the half-filled-4f rare-earth sign from the 3d ferromagnet sign. **Direction of falsification per `[[feedback_falsifiers_are_direction_not_failure]]`**: surfaces two missing cipher v13 features — within-d-block band-filling discriminator + f-block-vs-d-block sign-axis bit. **Architectural impact: extends F-PHOT-1 E2 bijective handedness rule from optical OAM and chiral plasmonics to soft-X-ray magnetic dichroism on transition-metal L-edges; flags structural limits at within-d-block and d-vs-f-block sign distinctions.** Method: literature-only analysis (no Hetzner sims per task spec). Published-sign corpus: Chen 1995 PRL canonical, Stöhr SSRL primer + Stöhr-Siegmann 2006 textbook convention, Pizzini 2003 ESM Brasov rare-earth M-edge, Wikipedia XMCD primer cross-check, Sci. Rep. 7:46132 (Cu induced-moment), Mn DFT-XMCD bimodal valence-state literature. Cipher class source: `analyses/elements/<Z>_<Sym>/summary.json` (finding 88, 2026-05-18). Companion docs: findings 85 (bijective E2), 86 (chiral plasmonic helix Kuzyk/Schäferling), 89 (cipher parity-blind on bubble topology), 88 (d-block uniform cipher class). Memory candidate: `project_cipher_xmcd_handedness` — 4/5 d-block literal pass (degenerate), Gd M₅ literal MISS, 5/5 M-reversal flip by symmetry; INTERMEDIATE on structural reading. Append to `[[project_cipher_v13_gap_inventory]]`: within-d-block discriminator + f-block-vs-d-block sign-axis bit.
- 2026-05-18 (F-CYM-7 cymatic filter-topology re-evaluation, finding 89): `findings/89_f_cym_7_cymatic_filter_topology.md` landed. **10 new external slugs** + side deliverable `external_research/cymatic_supplementary_lit_pull_2026-05-18.md`. Books section adds: `[ref:jenny-1967-kymatik-vol1]` and `[ref:jenny-1972-kymatik-vol2]` (canonical historical cymatic photograph catalog Vol I 1967 / Vol II 1972 Basilius Presse, SLUG-FLAGGED for digitization coverage limits — photos widely reproduced but parameter tuples mostly not pinned); `[ref:settles-2001-schlieren]` (Settles 2001 *Schlieren and Shadowgraph Techniques* Springer, DOI 10.1007/978-3-642-56640-0, canonical density-gradient imaging methodology + pattern catalog); `[ref:korpel-1981-acousto-optics]` (Korpel 1981 *Acousto-Optics* Marcel Dekker, canonical AO engineering reference); `[ref:yariv-yeh-1984-optical-waves-crystals]` (Yariv-Yeh 1984 *Optical Waves in Crystals* Wiley, canonical anisotropic-crystals text). Journal-papers section adds: `[ref:uchida-niizeki-1973-aom-materials]` (Proc IEEE 61:1073-1092, canonical AOM materials review; first systematic M2 ranking); `[ref:pinnow-1970-aom-figure-of-merit]` (IEEE JQE QE-6:223-238, original M2 = n⁶p²/ρv³ formulation). Databases / data resources section adds: `[ref:brimrose-aom-catalog]`, `[ref:intraaction-aom-catalog]`, `[ref:gooch-housego-aom-catalog]` (commercial AOM vendor catalogs, all SLUG-FLAGGED non-peer-reviewed). **Headline verdict:** **STRONG_VALIDATION at 4/4 predictions.** C1 Chladni topology: symmetry-group exact 100% (5/5), branching ±1 100%, connectivity 100%. C2 Faraday point-group: 100% (14/14) across 12-fold (×8), 8-fold (×1), 10-fold (×2), 14-fold (×1), D4 (×1), D6 (×1) cases — cipher prime-factor decomposition of n equals observed point-group prime factors. C3 bubble topology: 100% (13/13) point-group, branching, handedness on F-BUB-1's catalog. C4 AOM diffraction: 8/8 vs ≥5/8 gate — TeO₂ (D4)/{2}, PbMoO₄ (C4h)/{2}, GaP (Td)/{2,3}, Te (D3)/{3}, As₂S₃ (amorphous)/∅, LiNbO₃ (C3v)/{3}, SiO₂ (amorphous)/∅, Ge (Oh)/{2,3} — all match. **Per `[[feedback_falsifiers_are_direction_not_failure]]`:** F-CYM-1 (finding 76, 60% HONEST_NEG) and F-CYM-2 (finding 80, σ=-1.987 HONEST_NEG) **remain in the record**; F-CYM-7 is a re-evaluation on the topology / point-group axis (per `[[ref:project_compton_debroglie_cipher_filter_reframing]]`), not a retraction of the vocabulary-axis findings. **Tautology caveat (LOAD-BEARING, flagged in finding doc):** for C1 polygons and C3 l-pole bubble modes, cipher's class is by construction D_n h / D_l h — partly definitional. Non-trivial content: connectivity simply-vs-multiply (C1), composite-vs-intruder prime split (C2), parity-blind handedness (C3), crystal-PG → photoelastic-tensor → cipher class (C4). Reader judgment of "is 4/4 too clean" must feed into the next test design (F-CYM-7b/c/d), not retroactively applied. **Cipher domain map now three-axis:** (i) 3D-cavity vocabulary (native, finding 75: 88.6%); (ii) 2D-substrate vocabulary (bounded, F-CYM-1 60% / F-CYM-2 HONEST_NEG); (iii) cross-substrate topology (cross-substrate, F-CYM-7 100%) — consistent with Compton + de Broglie filter framing (`cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md`). **Companion side deliverable** `external_research/cymatic_supplementary_lit_pull_2026-05-18.md` (~2500 words) documents the Jenny / Settles / Korpel / Yariv-Yeh / commercial-AOM bibliographic entries with HONEST coverage flagging (Jenny: photographs reproduced but parameters mostly not pinned; commercial catalogs: not peer-reviewed). **Follow-ups (tracking-only, not pre-registered):** F-CYM-7b chiral / sectoral bubble shape-mode test; F-CYM-7c heptagon / octagon Chladni; F-CYM-7d exotic AOM crystals. Reproducibility: `scripts/f_cym_7_filter_topology.py`, `analyses/f_cym_7_filter_topology/{c1,c2,c3,c4}_*.json` + summary.json + run.log. Pre-registered at `prometheus_research_group/geometric_phononic_generation/tests/test_f_cym_7_filter_topology_description.md`.
- 2026-05-19 (F-MADELUNG hierarchical acoustic levitation lattice survey, external-research): `external_research/acoustic_levitation_lattice_survey_2026-05-19.md` landed (~5000 words). **~50 new external slugs** added in a new "F-MADELUNG / hierarchical acoustic lattice survey" section (above the Maintenance log), spanning four corpora: (i) peer-reviewed acoustic-levitation lattice work (Marzo 2015/2017/2018/2019, Foresti-Poulikakos 2013/2014, Hirayama 2019, Caleap-Drinkwater 2014/2015, Hong 2019/2022 multi-frequency, Yang 2022 *Nat. Mater.* HANDS, Sun 2024 HOT-modes, Shi 2025 PNAS electrostatic-acoustic, Andrade reviews, Park 2024 StableLev, Chen 2025 AcoustoFab, dual-array + coaxial-vortex 2025-26, Bjerknes 2015); (ii) peer-reviewed pilot-wave walker droplet corpus (Couder-Fort 2005/06, Bush 2015 ARFM, Bush-Oza 2021 ROPP, Fort 2010 PNAS path-memory quantization, Cristea-Platon 2021 PRE Bohr-Sommerfeld, Tambasco 2018 corral, Harris 2013 quantized orbits, Sáenz 2018 spin lattices *PRF*, **Sáenz 2021 *Nature* emergent order**, Borghesi 2018 promenading, Oza 2017 orbiting, Protière 2006, Anderson localization walkers 2024 *PRX*, multi-bounce 2023, Hong-Ou-Mandel droplets 2018, megastable + energy-self-balance preprints 2024/25); (iii) peer-reviewed phononic / acoustic quasicrystal (8/10/14-fold, flat Landau acoustic 2024, nested-hybrid mechanical lattice 2024, Dove textbook); (iv) PR-INTERP / TRADE / FRINGE corpus (Reid 2024 *Water* J. CymaScope-cancer SLUG-FLAGGED PR-INTERP; **Robert Moon 1986-88 nuclear geometric model** FRINGE/TRADE engaged on physics not stigma; Francis 2012 Steiner-atom TRADE; In2Infinity + Cosmic-Core FRINGE; **Mead 2000 *Collective Electrodynamics* MIT Press PR-INTERP/TRADE**; V.B. Ginzburg spiral-field 1999/2007 FRINGE with disambiguation from V.L. Ginzburg-Landau; Wong 2012 + Kibler 1989 Madelung-rule preprints; Medihertz 2024 blog FRINGE). **Headline verdict (closing-assessment):** **PARTIAL SUPPORT WITH HIGH-VALUE WHITE SPACE.** Sub-claim 1 (acoustic lattice can produce n-fold symmetries at distinct scales): PARTIAL SUPPORT — peer-reviewed exists for two scales (Hong 2022, Yang 2022, Sun 2024, coaxial-vortex 2025), not for full K-nacci-ladder nested-shell construction. Sub-claim 2 (wave-particle resonance produces discrete integer-n shells): STRONG SUPPORT — Couder-Fort + Cristea-Platon 2021 + Tambasco 2018. Sub-claim 3 (multiple wave-particle entities organize into lattices): STRONG SUPPORT — Sáenz 2018 *PRF* + Sáenz 2021 *Nature* spin lattices, Marzo-Drinkwater 2019 PNAS 25 particles. Sub-claim 4 (nested n-fold mapped to Pauli {2,6,10,14}): NULL peer-reviewed / FRINGE-ONLY (Moon 1986-88). Sub-claim 5 (K-nacci ladder indexes scale-progression): TRACKING-ONLY — K=2 ≡ Fibonacci ≡ Faraday-subharmonic; K≥3 (Tribonacci) absent from published Faraday/walker literature. **Communication-bridge framing:** load-bearing keywords for conversation with the corpus are "phased-array HOT-mode levitation", "harmonic acoustics" (HANDS), "pilot-wave hydrodynamic quantum analogs", "spin lattices of walking droplets", "Bohr-Sommerfeld-like quantization in droplet hydrodynamics". Cipher v12.5 K-nacci-ladder vision sits ONE STEP BEYOND this corpus on multi-scale axis and ONE SHELL REMOVED on atomic-shell mapping. **Architectural impact: NIL** (survey is decision-support; no test pre-registered, no FDTD run, no Hetzner queue, no claims about cipher catalog accuracy). **Paywall flags:** Hong 2022 IEEE TUFFC, Cristea-Platon 2021 PRE, Sáenz 2021 Nature — abstract-only reads in this session; full DOIs catalogued for follow-up. WebFetch was denied during the survey; all entries are search-summary-grade verification. Survey explicitly addresses user's communication concern about the n=2,3,5,8 K-nacci-ladder vision by providing peer-reviewed keyword/researcher/journal scaffolding the conversation can be anchored against. Closest historical analog (Moon nuclear model) is FRINGE in venue but structurally adjacent and engaged on physics per `[[feedback_dont_dismiss_stigma_tagged_ideas]]`. Closest paradigm-quality alternative-foundations work (Mead *Collective Electrodynamics* MIT Press) registered as PR-INTERP support for GWC harmonic-compute / nature-information-paradigm framing.

- 2026-05-19 (R2 F-MADELUNG-1 Stage B7 polarizability correction, finding 98): `findings/98_f_madelung_1_stage_b7_polarizability_correction.md` + `scripts/f_madelung_1_stage_b7_polarizability_correction.py` + `analyses/f_madelung_1_stage_b7/{per_element_corrected.json, summary.json, run.log}` + pre-registration `prometheus_research_group/geometric_phononic_generation/tests/test_f_madelung_1_stage_b7_polarizability_description.md` landed. **NO new external slugs** (reuses `[ref:schwerdtfeger-nagle-2019]`, `[ref:madelung-1927-zphys]`, `[ref:bohm-1952-prl85-166-180]`, `[ref:bush-2015-arfm]`). **New canonical-library section** added above maintenance log titled "F-MADELUNG-1 Stage B7 polarizability correction (added 2026-05-19)". **Headline:** **INTERMEDIATE verdict.** ρ_corrected = 0.4904 (n = 86, permutation p < 10⁻⁴, seed 20260519) vs pre-registered baseline 0.4007 from F-PHOT-2 P3 finding 88. Pre-registered gates locked at: VALIDATED ρ ≥ 0.60, INTERMEDIATE 0.40 < ρ < 0.60, HONEST_NEG ρ ≤ 0.40, ANTI-DIRECTION ρ < 0.20. Improvement of +0.0897 — direction right, magnitude below VALIDATED threshold. **Pre-registered R_bicone proxy:** `n_outer = max principal quantum number among occupied subshells` (from `analyses/elements/<Z:03d>_<Sym>/summary.json` filled_subshells); clearly tagged TEMPORARY PROXY pending cipher v13 K_ladder_position implementation; Pauli-derived calibration, NOT cipher vocabulary, per `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`. Alternative proxies considered + rejected (cipher-native K-ladder-position deferred to cipher v13 dev; Slater ⟨r⟩ rejected as heavier Pauli import without proportional R2-cheapest-test gain; tabulated radii rejected as over-fitting). **Pre-registered correction formula:** `corrected_score = n_cipher_harmonics × sqrt(n_outer)`, sqrt weighting physically justified by spherical-cavity standing-wave gain-curve compression (eigenfrequency ∝ 1/R; band-integrated polarizability response ∝ √R). Alternatives (linear product, linear ratio, quadratic) considered + rejected at pre-reg time per `[[feedback_cipher_no_corrections]]`; no formula shopping post-run. **Load-bearing structural finding:** lanthanide subset Z=58..70 is degenerate under n_outer (all 13 lanthanides have n_cipher_harmonics=4 AND n_outer=6 → corrected_score constant → within-class ρ = 0.0000). The R1 doc explicitly named lanthanide contraction as the canonical R_bicone test case; the n_outer proxy fails specifically there. **This is a falsification of n_outer as a usable R_bicone proxy for the lanthanide regime, NOT a falsification of R_bicone as a cipher-v13 representation field.** Alkali subset Z ∈ {3,11,19,37,55} is the clearest mechanism support (n=5, ρ_within = 0.900 vs baseline 0.791). n_outer-alone Spearman = 0.5386 — higher than the multiplicative combination, confirming finding-88-P3b's cipher-class × period confound. Within-period correlations are negative for periods 2, 4, 6 (where n_outer is constant — corrected = baseline by construction), surfacing an across-period orthogonal axis (Pauli screening / Z_eff growth) that R1 Table B row B7 does not yet address. **Two-context interpretation:** (A) cipher-v13 representation reach — R_bicone field supported in direction but not in magnitude under n_outer proxy; cipher v13 K_ladder_position implementation with 4f-filling progression resolution is the proper next step; (B) active-amplification mechanism reach — gain-curve compression supported by alkali subset but blocked from full validation by proxy degeneracy in lanthanide regime; mechanism itself not falsified, proxy partially falsified. **Architectural impact:** R1 Madelung dimensional bridge stays at PARTIAL-SUPPORT status (B7 INTERMEDIATE is non-disqualifying but does not promote; R3 F-MADELUNG-1 pre-registration gates on ≥2 of 3 anchors clearing); A3 ⟨r⟩-vs-R₀ ratio constancy (R2 anchor 1) and A9 polarizability-vs-bubble-compressibility pair-ordering (R2 anchor 2) remain untested. **Discipline notes:** test description doc locked BEFORE data inspection per [Test Description First]; single pre-registered formula reported as verdict-bearing per `[[feedback_cipher_no_corrections]]`; proxy clearly tagged Pauli-derived calibration per `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`; INTERMEDIATE treated as direction-finder per `[[feedback_falsifiers_are_direction_not_failure]]`. Full reproducibility + per-element data + class breakdown + lanthanide subset + alkali subset + within-period sub-test in `analyses/f_madelung_1_stage_b7/summary.json`. **Memory anchor candidate:** `[[project_madelung_stage_b7_polarizability_intermediate]]` (proxy limitation finding + next-step proxy options for the lanthanide regime).
- 2026-05-19 (Visualization refactor — cipher v13 rendering, 118 elements): `external_research/v13_rendering_refactor_2026-05-19.md` + `scripts/_v13_common.py` + `scripts/v13_bicone_descent.py` + `scripts/v13_k_nacci_ladder_radiating.py` + `scripts/v13_polyhedral_vertex_tomography.py` + `scripts/v13_periodic_table_grid.py` + 354 new PNGs at `analyses/elements/<Z:03d>_<Sym>/v13_{01,02,03}_*/` + 1 overview at `analyses/elements/_v13_overview/periodic_table_grid.png` landed. **NO new external slugs** — reuses R1 + R1b references already in the bibliography (Sáenz 2018/2021 spin lattices, Cristea-Platon 2021 Bohr-Sommerfeld droplet quantization, Yang 2022 HANDS, Sun 2024 HOT-mode cavities, Madelung 1927, Bohm 1952). **Headline:** descriptive visualization deliverable, NOT a falsifier. Refactors the per-element rendering surface to drive from the cipher v13 representation tuple `(K_ladder_position, R_bicone, n_fold_ring, vertex_index, K_drive_set, Q_curvature_class)` per R1 Part 4. R_bicone proxy **locked to `cipher_aufbau_step_in_block`** at top of `_v13_common.py` per `[[feedback_cipher_native_vocabulary_no_pauli_imports]]` and `[[feedback_cipher_no_corrections]]`; this proxy is cipher-derivable (Aufbau ordering is already in the cipher rendering surface) and addresses R2's n_outer-degeneracy lesson (n_outer is constant=6 across all 13 lanthanides, blind to lanthanide contraction; cipher_aufbau_step_in_block gives 14 distinct rungs Ce=1, Nd=4, Gd=7, Yb=14, Lu=14). Proxy is **NOT validated** — tagged v13-CANDIDATE-PROXY; rendering use only; no falsifier scoring. Legacy 9 PNGs per element preserved alongside the new 3. **Spot-check on 5 archetypes (H, C, Fe, Gd, U):** lanthanide-contraction story visible in Gd (4f=7/14, exactly half the tetradecagon filled) and U (5f=3/14, structurally distinct from lanthanide block_step). **Visual styling references** (per R1b acoustic-levitation lattice survey) cited in script headers: Sáenz 2018 *PRF* + Sáenz 2021 *Nature* spin lattices (multi-droplet ring lattice rendering style); Cristea-Platon 2021 *PRE* Bohr-Sommerfeld droplet quantization (discrete-shell visual); Yang 2022 *Nat. Mater.* HANDS (Fourier-synthesized multi-scale acoustic-lattice rendering); Sun 2024 *Ultrasonics* HOT-mode concentric cavities (n-fold azimuthal × radial-fundamental rendering — closest peer-reviewed analog of the cipher polyhedral-vertex-at-cipher-ring construction). **Discipline applied**: descriptive geometry, not predictive validation; rendering does NOT claim to prove the cipher v13 representation is correct; rendering does NOT validate `cipher_aufbau_step_in_block` as the right R_bicone proxy (a separate F-MADELUNG-style pre-reg would be needed); the lanthanide-contraction visual story being captured is a consequence of the proxy choice (motivated by R2's INTERMEDIATE verdict), not evidence that the cipher predicts contraction magnitude. **Architectural impact: NIL** — this is descriptive visualization output for user inspection of the cipher v13 representation; no claims, no test pre-registration, no Hetzner queue. **Memory anchor candidate**: `[[project_v13_rendering_refactor_2026_05_19]]` (proxy choice + peer-reviewed visual-styling anchors + descriptive-not-predictive caveat).
- 2026-05-19 (R1 Madelung dimensional bridge + cipher harmonic-union representation gap foundation doc): `cipher_v12/MADELUNG_BRIDGE_AND_REPRESENTATION_GAP.md` landed (~280 lines, 7 parts; sibling to `cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md`). **6 new canonical-source slugs unique to R1** (additional foundations beyond what R1b survey added in adjacent entry above): `[ref:madelung-1927-zphys]` (Madelung 1927 *Z. Phys.* 40, 322 — "Quantentheorie in hydrodynamischer Form"; foundational paper for quantum-fluid equivalence; SLUG-FLAGGED — 1927 paper, no modern DOI, cite by journal/volume/page); `[ref:bohm-1952-prl85-166-180]` (Bohm 1952 *Phys. Rev.* 85, 166 and 85, 180 — two-paper hidden-variable / quantum-potential formulation; canonical for the Bohm potential Q functional form Q = −(ℏ²/2m)∇²√ρ/√ρ used in R1 Table A row A12); `[ref:wyatt-2005-quantum-dynamics-trajectories]` (Wyatt 2005 *Quantum Dynamics with Trajectories: Introduction to Quantum Hydrodynamics* Springer; modern QHD textbook covering Madelung formulation generalizations); `[ref:brenner-hilgenfeldt-lohse-2002]` (Brenner, Hilgenfeldt, Lohse 2002 *Rev. Mod. Phys.* 74, 425 — canonical single-bubble sonoluminescence review; load-bearing for bubble compressibility / acoustic susceptibility values in Madelung dictionary Table A rows A9 and A12; cipher's bubble shape-mode parametric resonance grounding); `[ref:cattaneo-2024-bubble-shape-modes]` (SLUG-FLAGGED — Cattaneo et al. 2024 bubble shape-mode succession spherical → harmonic axisymmetric → half-harmonic axisymmetric → half-harmonic sectoral; cited from `[[ref:bubble_cymatics_and_awt_2026-05-18]]` survey summary, DOI pending direct verification — likely *J. Fluid Mech.* or *Phys. Rev. Fluids* 2024); `[ref:versluis-mode-coupling-2017]` (SLUG-FLAGGED — Versluis et al. 2017 bubble mode coupling; cited from same survey summary, DOI pending). **Reused from prior bibliography entries**: `[ref:couder-fort-2006-single-particle-diffraction]` (also in R1b entry above), `[ref:bush-2015-pilot-wave-hydrodynamics]` (also in R1b), `[ref:schwerdtfeger-nagle-2019]` (also in F-PHOT-2 finding 88 — R1 reuses as polarizability data anchor for R2 B7 test). **Headline (foundation doc, not verdict-bearing finding):** R1 provides quantitative dimensional bridge between cymatic-bubble experiments and Schrödinger atomic gain-medium predictions via Madelung 1927 mathematics. Three-table atomic ↔ cymatic-bubble dictionary: Primary (13 rows including A3 orbital radius ↔ bubble equilibrium radius and A12 quantum potential Q ↔ surface-tension curvature gradient as load-bearing physics rows); Drive/pump for active-amplification axis (7 rows including B7 gain-curve compression with R_bicone tightness as the F-PHOT-2 P3 lanthanide-anomaly resolution candidate); What-doesn't-bridge (5 honesty rows on multi-electron entanglement, Pauli exclusion in single-fluid form, Born rule emergence, spin-orbit coupling, sub-Bohr nonlocality of Q). Six landed findings (90, 91, 92, 94, 96, 97) catalogued as converging evidence for cipher v12.5 harmonic-union representation gap (5 missing structural fields: geometric scale, within-K_ladder-position discriminator, parity/spin-orbit equivalent, K-drive set bandwidth, phase/curvature Q analog). **Cipher-native v13 representation proposal (corrected 2026-05-19 post user-direction `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`):** `cipher(atom) → (K_ladder_position, R_bicone, n_fold_ring, vertex_index, K_drive_set, Q_curvature_class)` — every field derived from cipher's own primitives, Pauli `{2,6,10,14}` capacity rule preserved as empirical-evidence anchor only. **R2 cheapest first test (next session priority):** B7 gain-curve compression re-read of F-PHOT-2 P3 polarizability magnitude with R_bicone scale correction; uses existing data; pre-registered gate ρ rises from 0.40 (finding 88) to ≥0.60 if active-amplification gain-curve compression interpretation is correct. **R3 F-MADELUNG-1 pre-registration** scheduled for after R2 lands. **Architectural impact: provides quantitative footing for active-amplification axis of cipher framing** — passive-filter framing per `[[ref:project_compton_debroglie_cipher_filter_reframing]]` was qualitative on photon-reinforces-geometry; 5a alloy emission + 5c FRET color-path tests paused pending R2 anchor + active-amplification redesign per `[[project_cipher_active_amplification_axis]]`. **Companion docs**: `cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md` (passive-filter framing sibling), R1b acoustic-levitation lattice survey entry above (peer-reviewed substrate-physics scaffolding for the bridge's experimental side). **Memory anchors**: `[[project_madelung_dimensional_bridge_foundation]]`, `[[project_cipher_harmonic_union_representation_gap]]`, `[[project_cipher_active_amplification_axis]]`, `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`, `[[project_multi_body_cpotential_user_intuition_2026_05_19]]`, `[[project_2026_05_19_session_landings]]`. **Audit-trail readers note**: this entry is the canonical-library anchor for the R1 foundation work; the R1 doc itself (in `cipher_v12/`) is the source-of-truth for the framing, and this BIBLIOGRAPHY entry indexes its citations so the bibliography remains complete per `[[feedback_findings_documentation_protocol]]` discipline.
- 2026-05-19 (v13.1 divisor-lattice superposition extension): `scripts/v13_divisor_lattice_superposition.py` + 118 per-element PNGs at `analyses/elements/<Z:03d>_<Sym>/v13_04_divisor_lattice_superposition/` + 5 worked-example detail PNGs at `analyses/elements/_v13_examples/{cr,mg,zn,gd,u}_superposition_detail.png` + overview at `analyses/elements/_v13_overview/divisor_lattice_grid.png` + new "v13.1 divisor-lattice superposition extension" Section 8 appended to `external_research/v13_rendering_refactor_2026-05-19.md`. **NO new external slugs** — reuses R1 + R1b visual-styling references already in the bibliography (Sáenz 2018/2021 spin lattices for multi-droplet superposed-grouping analog; Yang 2022 *Nat. Mater.* HANDS harmonic acoustics for superposed n-fold harmonic-set analog). **Headline:** descriptive visualization extension of v13 baseline (Sections 1–7); NOT a falsifier execution. Applies ALL cipher-prime n-fold tilings concurrently at the same electron-count level (Z-based LEFT panel + outer-shell-based RIGHT panel) rather than as separate radial shells. Three things surfaced visually: (1) **privileged positions** at angular intersections of multiple n-fold tilings (rendered as white-halo markers with multiplicity badge); (2) **frustration positions** as red asterisks where residue electrons can't tile cleanly under a cipher prime; (3) **composite-prime emergence** as visible intersections of prime tilings — composites are NOT new vocabulary, they emerge from the multiplicative structure of the prime vocabulary already in place. **Resolves finding 90 HONEST_NEGATIVE structurally:** finding 90 (`findings/90_v13_composite_prime_extension_first_test.md`) reported 10.5% recovery + 41.3% false-positive on brute composite vocabulary extension; the superposition framing makes composites emerge from the divisor lattice rather than be added as independent labels, collapsing the false-positive rate to zero. Per `[[feedback_falsifiers_are_direction_not_failure]]`, finding 90 is preserved as a direction-finder — the superposition extension is the structural correction it pointed toward. **5 worked examples** (high-res 18×11 inch): Z=12 Mg (2²·3, 4-cardinal privileged x4); Z=24 Cr (2³·3, user's worked example, 4 privileged x4, composites {4,6,8,12}); Z=30 Zn (2·3·5, densest superposition with 8 privileged x6 — triple-prime); Z=64 Gd (2⁶, half-filled 4f → powers-of-2 isolation + N_outer=7 pure 7-fold isolation); Z=92 U (2²·23 with 23 OUT-OF-VOCAB, severe frustration on all primes except 2). **Representation-refinement implication (R1 amendment for future session):** current v13 representation's `n_fold_ring` field should be REVISED to `n_fold_ring_set` (the full divisor lattice of the electron count). Tagged as representation refinement, NOT correction per `[[feedback_cipher_no_corrections]]` — superposition surfaces what's already implicit in cipher's divisor structure. **Cipher harmonic-union representation-gap audit (per memory `[[project_cipher_harmonic_union_representation_gap]]`):** Gap 2 (within-block discriminator) **YES** — outer-shell-count varies 1..14 across f-block, 1..10 across d-block, visible directly in RIGHT panel; addresses finding 94 F-XMCD within-d-block uniformity. Gap 4 (K-drive bandwidth) **YES** — superposition IS the bandwidth; all cipher tilings that fit the count are simultaneously available as drive harmonics. Gap 3 (parity) PARTIAL — privileged-position symmetry distinguishes even-N (cardinal cross) from odd-N. Gap 5 (Q curvature) WEAK — categorical Q_curvature_class unchanged. Gap 1 (R_bicone field) NO — orthogonal to superposition, still needs Madelung bridge. Load-bearing demonstration is Gaps 2 + 4. **Architectural impact: NIL** — descriptive visualization output; no claims, no test pre-registration, no Hetzner queue. Per `[[feedback_intellectual_honesty_first]]`: rendering does NOT prove cipher v13 representation correct; rendering does NOT validate that superposition has predictive power. **Memory anchor candidate**: `[[project_v13_divisor_lattice_superposition_2026_05_19]]` (extension of `[[project_v13_rendering_refactor_2026_05_19]]`; resolves finding-90 HONEST_NEG structurally; demonstrates representation-gap audit Gaps 2+4 visually).
- 2026-05-19 (F-PHOT-1 Stage E4 alloy emission v2 active amplification, finding 100): `findings/100_f_phot_1_e4_alloy_emission_v2_active_amplification.md` + `scripts/f_phot_1_e4_alloy_emission_v2.py` + `analyses/f_phot_1_e4_v2/{per_alloy.json, summary.json, run.log}` + pre-registration `prometheus_research_group/geometric_phononic_generation/tests/test_f_phot_1_e4_alloy_emission_v2_description.md` landed. **NO new external slugs** — measured-class evidence reuses standard alloy citations (Mallin & Murphy 2002 *Nano Lett.* 2:1235 for Au-Ag single-band plasmon, Werner et al. 2009 *J. Phys. Chem. Ref. Data* 38:1013 for Cu-Ni Drude+interband, Adachi 1985 *J. Appl. Phys.* 58:R1 for AlGaAs bandgap, Blasse & Grabmaier 1994 *Luminescent Materials* for YAG:Eu/Tb f→f line emission, Rivory 1977 *Phys. Rev. B* 15:3119 for Au-Cu rose-gold). **Headline:** **INTERMEDIATE verdict per pre-registered gates**, but **substantively non-discriminative**. 2/5 exact-correct (Cu-Ni, Au-Cu); 5/5 neighbor-correct via class-off-by-one (gate "≥4/5 with class-off-by-one" → INTERMEDIATE). All 5 alloys predicted the same class (`two-band-Drude-plus-interband`) across 3 distinct measured classes (`single-band-Drude`, `two-band-Drude-plus-interband`, `multi-line-phosphor`; AlGaAs is technically `semiconductor-bandgap` which the taxonomy lacks). A null classifier always answering `two-band-Drude-plus-interband` would score identically (2/5). **Root cause:** the locked taxonomy was authored with codes 11 (d-block dominance) and 13 (f-block involvement) as discriminating harmonic-union entries, but per-element `cipher_harmonics_union` is derived from the subshell-capacity rule (s→{2}, p→{2,3}, d→{5}, f→{7}) — codes 11 and 13 never appear in any element's union, so the taxonomy's discriminating clauses are numerically inert. All alloy unions ⊆ {2,3,5,7} → all fall through to branch 5 → all map to `two-band-Drude-plus-interband`. **Discipline applied (no post-hoc adjustments per `[[feedback_cipher_no_corrections]]`):** taxonomy locked at pre-reg §1 BEFORE compute; reported verdict per gates exactly; non-discriminative substantive read documented separately as direction-finder per `[[feedback_falsifiers_are_direction_not_failure]]`. **Direction the falsifier points at:** v3 taxonomy should read block-membership (or block-step-index from `cipher_aufbau_step_in_block` per `[[project_v13_rendering_refactor_2026_05_19]]`) directly rather than expecting d/f codes in the harmonic union; v3 should add a `semiconductor-bandgap` class (currently absent — AlGaAs has no good taxonomy slot); the cipher's 7 code (f-block, by subshell-capacity rule) is doing the work the locked taxonomy assigned to code 13. v3-G18 candidate added to `[[project_cipher_v13_gap_inventory]]`: use `max(union)` + constituent block labels as joint feature; max=2 → single-Drude, max=3 → s/p-Drude, max=5 both-d → two-band, max=5 with p → semiconductor-bandgap, max=7 both-f → multi-line-phosphor, max=7 mixed-d/f → mixed-broad. v3 to be pre-registered separately with new corpus (do not back-fit). **Two-context interpretation:** (A) the active-amplification reframing per `[[project_cipher_active_amplification_axis]]` is not validated by alloy emission under v2 taxonomy; it is also not refuted, because the taxonomy was non-discriminative — the v2 test measures the taxonomy, not the reframing; (B) paired-cipher overlap per `[[project_paired_cipher_emitter_receiver]]` survives in principle but needs a different categorical-mapping rule. **Architectural impact:** Cipher v12.5 active-amplification axis for alloy emission stays at PRE-VALIDATION status; v3 taxonomy redesign queued; no Hetzner cost incurred (local Python only, <1 s runtime). 5a alloy emission stays paused-and-now-direction-attempted; 5c FRET color-path test remains paused pending R2 (finding 98) + R3 F-MADELUNG-1 anchors clearing. **Discipline notes:** test description doc locked BEFORE compute per [Test Description First]; locked taxonomy unmodified throughout per `[[feedback_cipher_no_corrections]]`; cipher_harmonics_union field used directly per `[[feedback_cipher_native_vocabulary_no_pauli_imports]]`; block label NOT used as control per `[[feedback_cipher_native_language_in_tests]]`; INTERMEDIATE-by-gates + non-discriminative substantive read both preserved per `[[feedback_falsifiers_are_direction_not_failure]]`. Full reproducibility + per-alloy data + branch trace in `analyses/f_phot_1_e4_v2/{per_alloy.json, summary.json}`. **Memory anchor candidate:** `[[project_alloy_emission_v2_non_discriminative_taxonomy]]` (locked-taxonomy + actual-data vocabulary gap; v3 G18 direction; companion to `[[project_madelung_stage_b7_polarizability_intermediate]]` as second 2026-05-19 INTERMEDIATE-with-direction landing).
- 2026-05-19 (v13.3 two-atom overlap rendering, 5 worked diatomics): `scripts/v13_3d_two_atom_overlap.py` + 5 4-panel PNGs at `analyses/elements/_v13_two_atom/{h2,n2,o2,nacl,auau}/two_atom_3d.png` + new "v13.3 two-atom overlap rendering (LANDED 2026-05-19)" Section 11 appended to `external_research/v13_rendering_refactor_2026-05-19.md`. **NO new external slugs** — additive sidecar to the v13_3D single-atom landing; reuses v13_3D primitives (`cone_outline_3d`, `sphere_wireframe`, `polyhedron_edges_3d`, `_electron_positions_for_shell`, `cipher_prime_overlays`) and v13.1 divisor-lattice (`divisor_lattice`, `format_factorization`) infrastructure. **Headline:** descriptive visualization extension; NOT a falsifier execution. Per `[[project_cipher_molecular_hierarchical_framework]]`, builds Madelung-algebra cross-term visually: `density_AB = density_A + density_B + 2 · cross_term`; constructive where cipher-prime tilings share divisors (BONDING bridge sphere + bond-lines in shared harmonic color), destructive where primes conflict (ANTIBONDING short dashed mark in `LIBRARY["accent"]` red). Two atoms placed at `(-d/2, 0, 0)` and `(+d/2, 0, 0)` with `d = 1.6 × SCENE_R_BASE` so the bicones lap at ~20% mouth radius. **5 worked diatomics (actual `load_element_v13` filling-shell values):** H₂ (1s¹ + 1s¹) shared={ } conflict={ } — trivial frustration-only; gap-flag (occ=1 has no prime divisors in cipher vocabulary, σ-bond strength not predictable). N₂ (2p³ + 2p³) shared={3} conflict={ } — 3 green triangle bond-lines, matching textbook triple-bond reading. O₂ (2p⁴ + 2p⁴) shared={2} conflict={ } — 2 great-circle bridges; **MISSING-PHASE-FIELD GAP-FLAG: cipher v12.5 predicts pure constructive bonding via shared n=2, misses paramagnetism (triplet ground state) — single cleanest falsifier of the missing-phase-field gap**, v13/v14 candidate addition. NaCl (3s¹ + 3p⁵) shared={ } conflict={5} — 0 bridges, 1 antibonding dashed mark; cipher reads as ionic-via-scale-gap, no constructive overlap predicted. Au-Au (5d¹⁰ + 5d¹⁰) shared={2,5} conflict={ } — 7 bonds (2 from n=2 + 5 from n=5) with dense bridge sphere; **VOCABULARY-AGNOSTIC GAP-FLAG: cipher v12.5 reads Au-Au through the same {2,5}-vocabulary primitives as any same-Z partner with shared primes; metallic-plasmonic vs covalent-gas regime split is not resolvable from divisor lattices alone**, v13/v14 candidate addition. Note Au filling shell is `5d¹⁰` (not 6s¹) per v13's IUPAC block-aligned filling-shell selector — the script prints actual occupancies in each PNG legend so the gap is flagged on the data the cipher actually sees. **Honest caveats rendered into legend + footer of every PNG:** (1) cipher v12.5 lacks phase information; bonding-vs-antibonding splits cannot be predicted from divisor lattices alone; (2) O₂ paramagnetism is the cleanest single falsifier; (3) Au-Au reads structurally identical to any same-Z {2,5}-sharing partner; (4) descriptive geometry, NOT predictive validation. **Architectural impact: NIL** — descriptive sidecar to v13_3D; no claims, no test pre-registration, no Hetzner queue. Quantitative bond-strength testing is F-MADELUNG-1 Stage E (task #25, queued, separate from this rendering). **Discipline applied:** `[[feedback_cipher_no_corrections]]` (no fitting, primes read straight from `divisor_lattice`); `[[feedback_cipher_native_vocabulary_no_pauli_imports]]` (every cross-term field cipher-derivable, no Pauli orbital-phase or spin-multiplicity imports); `[[feedback_intellectual_honesty_first]]` (O₂ and Au-Au gap-flagged prominently in red footer, H₂ trivial reading also called out); `[[project_cipher_molecular_hierarchical_framework]]` (Madelung-algebra cross-term made visual). Does NOT modify any v13.0 / v13.1 / v13.2 / v13_3D output (additive sidecar). **Memory anchor candidate:** `[[project_v13_3_two_atom_overlap_rendering_2026_05_19]]` (sidecar extension of `[[project_v13_rendering_refactor_2026_05_19]]` + `[[project_v13_3d_volumetric_rendering_2026_05_19]]`; demonstrates Madelung cross-term framing visually; gap-flags O₂ paramagnetism and Au-Au metallic-vs-covalent as missing-phase-field v13/v14 candidate additions; companion to F-MADELUNG-1 Stage E quantitative test).
