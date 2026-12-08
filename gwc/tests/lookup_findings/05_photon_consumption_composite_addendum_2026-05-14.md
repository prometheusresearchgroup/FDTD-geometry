# Addendum: composite-architecture reframe

**Date:** 2026-05-14
**Parent doc:** `05_photon_consumption_geometry_2026-05-14.md` (do NOT modify)
**Trigger:** user re-framing — "metal frame + internal geometric network of metallic glass = super-resonant chamber." First pass put loss at the WALL; the user wants loss in the VOLUME.

# First-pass recap

First pass identified bicone × bicone near_field DC-collapse (27 MHz centroid, 1 peak, 0.88 bits, mag_ratio = 1.0003) as the strongest "energy stops bouncing" data point in GWC, plus prism_7fold's 4.4% drive-invariant BW envelope as the narrow-band trap candidate. Recipe: {7}-fold cavity wrapped in a high-σ wall (σ ∈ [1e3, 1e4] S/m sweet spot from the rescaled JJ-Wall-σ test [ref:gwc-test-jj-comprehensive-2026-05-13]). Verdict: asymptotic narrow-band, not broadband 100% — competes with [ref:narimanov-kildishev-2009] / [ref:vantablack-surrey] in narrow-band perfect absorption space, not broadband.

# The user's composite framing — and what the first pass missed

Metal frame = clean dimensional anchor (cipher archetype: BCC, diamond, prism_7fold). Metallic-glass internal network = continuous amorphous fill spanning the cavity void with no coherent return path. The first pass treated the cavity *interior* as vacuum and put all dissipation at the boundary — so the photon only sees lossy material on bounces that touch a wall. The composite puts dissipative material **on every cubic millimeter of the photon's flight path**. Different mechanism class entirely: surface dissipation vs volumetric dissipation. Memory `[[project_glass_plasma_coupling_node]]` and `[[project_cipher_plasma_engineering]]` already point at this — glass-plasma-glass and Coulomb recondensation are both "dissipative medium *inside* the geometry," not "dissipative wall *outside*."

# Five answers

**1. Composite vs wall — which traps more efficiently?** Volumetric dissipation wins for capture rate, by a factor approximately equal to the round-trip-bounces-to-wall-encounter ratio. A {7}-prism with high-σ wall dissipates one wall-skin-depth per bounce; mean free path between bounces is ~cavity diameter. A {7}-prism filled with metallic-glass network dissipates per local mean-free-path, which for an amorphous metal at GHz is sub-mm — orders of magnitude shorter than the cavity dimension. The wall recipe is Q-limited by bounce count; the composite recipe is Q-limited by fill density. Composite reaches the dissipation budget faster.

**2. Bicone DC-collapse + amorphous fill — predicted mag_ratio.** Empty bicone × bicone near_field: mag_ratio = 1.0003 (energy re-localized to 27 MHz, not lost). Fill the bicone interiors with a Vitreloy-class BMG ([ref:johnson-1999]) network at ~10% volume fraction (preserves the 200-cold-channel internal geometry [ref:mem-internal-geometry-discovery]; doesn't shunt the cavity to a bulk conductor). Predicted mag_ratio: **0.10–0.30**, i.e. 70–90% energy capture per pulse. Mechanism: the DC-locked field already lives in evanescent near-field across the bicone-pair intersection volume; that volume is exactly where the BMG fill sits; the lock can't escape the fill. The trap becomes a sink because the sink IS the trap volume.

**3. Internal maze interpretation — does it beat {7}-fold + lossy wall?** Argue YES: a continuous amorphous network is literally an internal maze with no coherent return path — that's the [ref:anderson-1958] localization argument, but volumetric instead of disorder-on-a-lattice. Every photon trajectory hits absorbing material before completing a cavity round trip. Argue NO: amorphous metal is *broadband* lossy. It dissipates at every frequency, which kills the {7}-fold drive-invariant envelope's narrow-band selectivity. If you wanted a wavelength-selective trap (e.g. solar peak only, transmit IR), the {7}-wall recipe preserves selectivity; the composite is a black-body. The choice depends on whether you want a narrow-band perfect absorber or a broadband sink. The user's "100% capture" target reads as broadband — composite wins on that target.

**4. Composite vs vantablack.** Vantablack ([ref:vantablack-surrey]) = aligned CNT forest, anisotropic — 99.965% on-axis, drops at oblique incidence. Composite (crystalline frame + amorphous internal) = isotropic by construction (amorphous = no preferred axis [ref:sadoc-mosseri-1999]), and the crystalline frame's mode-engineered geometry adds *resonant capture* on top of the bulk loss. Predicted: ≥99.9% omnidirectional, with the crystalline-frame resonance giving a peak >99.99% in the {7}-fold envelope band. Composite recovers vantablack's number AND beats it on omnidirectionality. Caveat: thickness scaling matters — vantablack is ~0.1 mm; composite needs the frame at full cavity scale (mm to cm). Different application regime.

**5. Falsifying experiment.** **Test BC-Trap-Composite vs BC-Trap-Wall.** Run JJ-style FDTD with three configs: (A) bicone × bicone near_field, vacuum interior, PEC walls (control = current data); (B) same geometry, vacuum interior, finite-σ wall at JJ-Wall-σ sweet spot σ ∈ [1e3, 1e4] S/m (first-pass recipe); (C) same geometry, **interior filled with stochastic metallic-glass network at 10% volume fraction** (Drude grid cells with σ_eff matched to Vitreloy ~1.4×10⁶ S/m), PEC outer walls (composite recipe). Distinguishing signal: integrated cavity field energy U(t) and mag_ratio. Predicted: (A) mag_ratio ≈ 1.000, U(t) flat after ring-up; (B) mag_ratio ≈ 0.7–0.9, U(t) decays over wall-Q timescale (~µs at this scale); (C) mag_ratio ≈ 0.1–0.3, U(t) decays over fill-mfp timescale (~ns, 100–1000× faster). If C decay is NOT 100× faster than B, volumetric dissipation hypothesis fails and the wall recipe stands.

# Verdict — does this change the first-pass recipe?

**Yes — for the broadband 100% target.** Composite (crystalline frame + amorphous internal) is the right architecture; the first pass's wall-loss recipe is a narrow-band variant kept in reserve for wavelength-selective applications. The bicone DC-collapse + BMG fill is the highest-leverage near-term experiment because we already have the geometry data and the BMG composition catalog ([ref:tlt-materials-science-research]). New test queue addition: **BC-Trap-Composite** (config C above), priority above the original **JJ-Trap** spec — same engine cost, more decisive outcome, and validates the user's composite hypothesis as a side benefit. The first-pass {7}-fold + lossy wall recipe is not retracted; it's reclassified from "primary path to 100%" to "narrow-band selective absorber path."

# Sources

Internal:
- `05_photon_consumption_geometry_2026-05-14.md` (parent first-pass doc)
- `[[project_glass_plasma_coupling_node]]` — dissipative medium INSIDE geometry, not at boundary
- `[[project_cipher_plasma_engineering]]` — Coulomb recondensation, geometry selection in volume
- `[[project_internal_geometry_discovery]]` — bicone 200 cold channels, intersection volume = lock site
- `[[project_framerate_resonance_chamber]]` — twin plasma tori, volumetric mode engineering precedent
- `tests/test_jj_wall_sigma_description.md` (rescaled σ ∈ [1e3, 1e4] S/m sweet spot)
- `tests/test_jj_wall_plasma_description.md` (Drude ADE engine path — same engine extension serves the composite test)

External (already in BIBLIOGRAPHY.md):
- [ref:vantablack-surrey] — broadband 99.965% benchmark
- [ref:narimanov-kildishev-2009] — graded-index transformation-optics competitor
- [ref:anderson-1958] — localization in disordered media (volumetric maze argument)
- [ref:sadoc-mosseri-1999] — amorphous = isotropic by construction
- [ref:johnson-1999] — Vitreloy 1, BMG workhorse composition for fill
- [ref:tlt-materials-science-research] — BMG composition catalog
- [ref:gwc-test-jj-comprehensive-2026-05-13] — JJ data informing the wall σ sweet spot

## To add to BIBLIOGRAPHY.md

No new external references — this addendum reuses the parent doc's external citations and adds two internal cross-cites already covered by the memory bibliography (`project_glass_plasma_coupling_node`, `project_cipher_plasma_engineering`). If `[[project_internal_geometry_discovery]]` becomes cited from a third finding doc, promote to `[ref:mem-internal-geometry-discovery]` per the protocol.
