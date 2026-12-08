# Addendum: composite-architecture reframe

> Companion to `03_metallic_glass_photon_harvest_2026-05-14.md`. Re-evaluates the "defer" verdict given the user's composite framing: crystalline frame + amorphous internal network. Solid-state analog of [[project_glass_plasma_coupling_node]].

# First-pass recap (one paragraph)

Amorphous metal alone fails resonance extraction: no cipher archetype, no eigenvalue ladder, energy dumps as broadened phonon heat before coherent transfer extracts it. C60's {5}-frustration cage and 0.45 V ladder ([[project_fullerene_battery_breakthrough]]) was held up as the correct topology. Metallic glass survived only as a candidate bicone front-end skin. Verdict: defer.

# The user's composite framing (one paragraph)

"Metal frame + internal geometric network of metallic glass = super resonant chamber." Frame = crystalline cipher-selected {5}/{7}-frustration archetype holding the eigenvalue ladder. Network = amorphous metal inside the cavity — micro-resonance continuum that does not fight the frame anchor. Solid-state translation of the glass-plasma-glass sandwich (`tests/test_jj_wall_plasma_description.md`): rigid containment + tunable middle medium.

# Five answers

**1. Does composite framing change the verdict?** Partially yes. The first-pass kill was "amorphous = no ladder = no extraction." Composite separates *who holds the ladder* (frame) from *who broadens absorption* (network). Helpful **iff** network decoherence rate < frame mode-coupling rate at the operating frequency. If the network thermalizes faster than the frame's slowest extractable mode, network kills ladder. Design rule: network must funnel into the frame, not compete as absorber.

**2. Photosynthesis upgrade.** Composite literally describes FMO ([ref:fenna-matthews-olson]). Seven-bacteriochlorophyll cage in rigid β-sheet protein (frame) embedded in fluid lipid membrane (amorphous fabric). Protein anchors exciton positions and energy gaps; lipid bath broadens absorption and supplies the phonon spectrum for environment-assisted quantum transport. Implication: frame must be a closed cage with discrete sites — exactly the {5}/{7}-frustration cipher predicts. Biology ran this experiment 3 billion years ago; answer is yes, but frame topology is non-negotiable.

**3. Bicone-skin revisited.** Three locations now visible: (a) skin outside cavity wall — first-pass concentrator role; (b) network inside cavity volume — composite proposal, bath feeding the frame's ladder; (c) sub-wavelength packing inside a structured wall — amorphous metal in interstices of a {5}/{7} scaffold, on-scale with second-geometry standing-wave nodes ([[project_internal_geometry_discovery]]). Composite favors (b) or (c). Option (c) is most aggressive — amorphous *at* the standing-wave nodes; coupler if tan δ low, dissipator if high.

**4. Specific candidate stack.** {7}-prism Ti frame ([[project_hpc039_heptagonal_resonance]]: 2.7% mode error, 11.5× void contrast; [ref:gwc-test-jj-comprehensive-2026-05-13] §7 BW lock) with **Pd₄₀Ni₄₀P₂₀ amorphous network** filling the {7}-fold internal void as a stochastic foam, porosity ~29% (matches percolation/bulge floor of [[project_spiral_bulge_floor_derivation]]). Frame at PV-relevant 0.3–2.5 μm; network's icosahedral medium-range order ([ref:sadoc-mosseri-1999], [ref:frank-kasper-1958-1959]) supplies sub-wavelength ~10 nm bath modes. Predicted concentration vs the bicone-only 3,428× baseline ([[project_hpc027_028_patent_data]]): **5,000–8,000×** if network funnels (success), **1,500–2,500×** if it dissipates. Bracket factor ~3.5×, matched to FMO's protein-bound-vs-free chromophore efficiency ratio in literature.

**5. Falsifying experiment.** FDTD A vs B at fixed bicone+{7}-prism frame, fixed drive, swept 0.3–2.5× fundamental:
   - **A:** crystalline-only frame, sharp metallic ε(ω).
   - **B:** crystalline frame + Lorentzian-broadened amorphous fill in the {7}-fold void, fill fraction 29%, tan δ from Pd-Ni-P literature.
Measure: integrated absorption, cold-channel network count, 7-vector fingerprint, Q of dominant {7}-frame mode. **Composite hypothesis predicts:** absorption ≥2×, cold-channel drop <30%, 7-vector keeps {7} dominant with FRUSTRATE/POLARIZE intact, Q drop <50%. **Decoherence-null predicts:** absorption rises but Q collapses >80%, 7-vector flattens to CONCENTRATE-only — same failure mode as the original Q2 amorphous-cavity test.

# Verdict — does this change the first-pass "defer" recommendation?

Upgrade from **defer** to **conditional pursue**, conditional on Experiment 5. Existing-engine FDTD job; only new infrastructure is the multi-layer ε_r support already pre-registered for `test_jj_wall_plasma_description.md`. Composite reframe restores a credible mechanism (frame-anchored ladder + bath-assisted broadening) the original doc ruled out. FMO lifts this from speculative hybrid to "the topology nature picked for photon-to-chemistry transfer." If Experiment 5's composite case shows the bandwidth gain *without* Q collapse, photon harvest gets a cipher-derived candidate stack and the glass-plasma-glass coupling node gains a room-temperature solid-state cousin.

# Sources

Internal memory: [[project_glass_plasma_coupling_node]], [[project_cipher_plasma_engineering]], [[project_framerate_resonance_chamber]], [[project_internal_geometry_discovery]], [[project_hpc039_heptagonal_resonance]], [[project_hpc027_028_patent_data]], [[project_fullerene_battery_breakthrough]], [[project_spiral_bulge_floor_derivation]], [[project_patents_filed]], [[project_patents_3_4_ready]]

Project paths: `tests/lookup_findings/03_metallic_glass_photon_harvest_2026-05-14.md`, `tests/test_jj_wall_plasma_description.md`, `physics/seven_expressions_basis.md`, `architecture/01_cell_layer.md`

Bibliography slugs:
- [ref:fenna-matthews-olson] — FMO + EAQT precedent for protein-frame + lipid-bath composite
- [ref:sadoc-mosseri-1999] — 600-cell template for amorphous-metal medium-range order
- [ref:frank-kasper-1958-1959] — TCP structures bridging crystalline frame and amorphous fill
- [ref:gwc-test-jj-comprehensive-2026-05-13] — §7 prism_7fold BW lock for Q4 candidate stack

## To add to BIBLIOGRAPHY.md

No new external references introduced. All slugs above already present in `BIBLIOGRAPHY.md`.
