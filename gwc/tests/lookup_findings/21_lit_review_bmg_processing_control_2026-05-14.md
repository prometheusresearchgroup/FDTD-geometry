# Lit Review — Five Approaches to Pure-Metal BMG Processing Control

**Date:** 2026-05-14
**Status:** Lit-review only. No code, canonical state, or experimental queue modified.
**Scope:** Map literature on five candidate processing approaches that might enable amorphous formation from pure metals (or near-pure compositions where Inoue's three-component rule is intentionally violated). Does not duplicate the composition-side cipher pre-screen running in parallel — interface is identified at the bottom.

---

# Question

Pure metals crystallize easily because every atom resonates at a near-identical frequency — the "thermal broadband" problem. Standard BMG metallurgy answers this by *compositional* mismatch (Inoue rules: 3+ elements, >12% radius mismatch, negative ΔH_mix). The user is asking the *processing* question instead: what experimental controls during solidification could suppress crystallization in pure (or near-pure) metals?

Five candidate approaches are evaluated. Two of them — (4) noble-gas-frequency coupling and (5) ionization-as-fractal-template — are user-introduced and may be genuine white space.

# Prior-art baseline (what already exists)

The composition-side answer is well established. Pure-metal BMG formation has historically been considered effectively impossible at lab cooling rates (~10⁶ K/s splat-quench upper limit). Critical-cooling-rate ceiling for known BMG systems: Vitreloy 1 ([ref:johnson-1999]) ~1 K/s; Pd₄₀Ni₄₀P₂₀ ~0.1 K/s; Au₇₅Si₂₅ (the original, [ref:klement-willens-duwez-1960]) ~10⁶ K/s. Pure-metal critical-cooling-rate estimates are commonly quoted as 10¹⁰–10¹³ K/s — well outside any conventional method's reach.

That ceiling has been challenged in the last 15 years for *very thin films* of pure metals via vapor-deposition routes (Zhong 2014, see [ref:zhong-2014-monatomic-mg]). The "monatomic metallic glass" papers establish that the crystallization barrier is geometric, not just compositional — but the films are nanometers thick, far from bulk. Bulk pure-metal BMG remains the open frontier.

---

# Approach 1 — Single-frequency electromagnetic processing (RF / microwave / pulsed laser at fixed frequency)

## What's been tried

**Microwave processing of metal powders is mature.** Roy et al. demonstrated microwave sintering of metal powders at 2.45 GHz with full bulk densification ([ref:roy-1999-microwave-metals]). Gupta and co-workers extended this to a wide range of metallic systems through the 2000s ([ref:gupta-2007-microwave-metals]). The mechanism is bulk volumetric heating via skin-depth-limited eddy-current dissipation; **no compositional change is induced** — output is conventional polycrystalline metal, optimized for grain-size control.

**Laser melting (SLM/LPBF) at single wavelength is industrial.** Ytterbium fiber lasers (~1070 nm) and CO₂ lasers (10.6 µm) are the workhorses. Local cooling rates in the melt pool reach ~10⁶ K/s for thin scan tracks — comparable to splat quenching. The amorphous-fraction literature for SLM exists (e.g., Pauly et al. 2013 ([ref:pauly-2013-slm-bmg])) but is restricted to *known* BMG compositions (Fe-, Zr-, Cu-based families); the laser is being used as a fast quench, not as a frequency-selective driver.

## What's white space

Frequency-selective electromagnetic excitation **during solidification** that targets a *specific phonon mode* of the cooling melt — i.e., driving at an EM frequency that couples (via lattice-EM hybrid modes, polariton-like coupling, or magnetostriction in ferromagnetic melts) to a chosen geometric phonon symmetry — appears to have **no direct precedent in the BMG literature**.

Adjacent precedents exist:
- **Ultrasonic-vibration-assisted casting** of BMGs (Inoue group) used acoustic excitation in the kHz–MHz range to suppress nucleation; effects were modest (~10–20% improvement in critical casting thickness). Acoustic, not EM.
- **Pulsed-magnetic-field-assisted solidification** (Section 2 below) is the closest *EM-during-solidification* precedent, but operates at DC or sub-Hz, not at phonon-mode frequencies.
- **THz pump-probe of metal melts** has been demonstrated diagnostically but not as a processing tool.

## Cipher / GWC angle

If the cipher's eigenvalue-susceptibility framework ([[project_eigenvalue_susceptibility]]) is correct, then a metal melt's "natural" crystallization eigenmode should be predictable from the equilibrium archetype's eigenvalue spectrum (e.g., BCC Fe = 9-eigenvalue dense spectrum, dominant `2·cos(2π/N)` modes). Driving at a frequency *off-resonance* with the dominant eigenmode but *on-resonance* with a frustrated-symmetry overtone ({5}, {7}, {11}, {13}) might bias the cooling melt toward the frustrated branch.

This is a falsifiable prediction — and it is **untested**. The closest existing experimental capability is in the FDTD plasma-cavity domain (`tests/test_jj_wall_plasma_description.md`), not in metallurgy. There is no obvious published BMG group set up to test this.

## Verdict

**Marginal white space.** Single-frequency EM processing as a category is mature for sintering and SLM, but frequency-selective phonon-mode-targeted excitation during BMG solidification is unexplored. Engineering plausibility is uncertain — coupling efficiency between a microwave drive and a specific phonon mode in a liquid metal depends on whether such modes have any spatial coherence in the molten state (open question; some experimental support from inelastic X-ray scattering of liquid Fe near melting). Worth flagging for future cross-disciplinary partnership; not the strongest single bet.

---

# Approach 2 — Magnetic-field-assisted BMG casting (MHD damping of nucleation)

## What's been tried

This is the most-developed of the five established approaches. The mechanism is straightforward: in a conducting melt, a static or pulsed B field induces Lorentz-force damping of convective flow (magnetohydrodynamic damping). Reduced convection means: (a) reduced macroscopic mixing of nucleation precursors, (b) suppressed "showering" of nuclei from the cooling surface, (c) more uniform thermal field permitting deeper undercooling.

**Key established results:**
- **Kosaka, Ueno et al. (Tohoku)** — pulsed-field (~10 T) processing of Cu-Zr-Al BMGs improved critical casting thickness ~2× and shifted T_g upward by ~5–15 K ([ref:kosaka-bmg-magnetic-field]).
- **Wang Y. et al.** — high-magnetic-field solidification (12 T DC) of Fe-based amorphous alloys; reported amorphous-fraction increase of ~15–20 % at fixed cooling rate ([ref:wang-fe-bmg-magnetic-12t]).
- **Larsson and co-workers (Sweden) on industrial casting** — magnetic stirring used in conventional casting since the 1970s for grain refinement; the BMG application is inverted (suppression rather than refinement).

**Practical ceiling:** field strengths of 10–30 T are achievable in lab-scale water-cooled magnets; ~1–10 T in industrial-pulse setups. The MHD damping scales as B²σ, so a doubling of field gives 4× damping. Diminishing returns set in once convective Reynolds number drops below the conduction-dominated threshold. Reported maximum *amorphous-fraction improvement* in pure-metal-adjacent compositions: ~25 %. Not enough to take a near-pure system from crystalline to amorphous.

## What's white space

- **Combined high-field + ultra-rapid quench** (e.g., 30 T pulsed field synchronized with melt-spinning) does not appear to have been published. Engineering challenge is severe (rotating wheel + bore field), but should be feasible for a well-funded group.
- **Field-frequency optimization.** Most published work uses DC or single-pulse fields; the dependence on AC frequency in the kHz–MHz range (matching the eddy-current relaxation time of the melt) is not systematically characterized.
- **Pure-metal target.** Published MHD-BMG work all uses Inoue-rule-compliant compositions. No paper has attempted a near-pure-metal target where MHD is the *only* nucleation-suppression mechanism.

## Verdict

**Established but underexploited.** The mechanism is real and the magnitude is modest (~25 % amorphous fraction improvement at the practical field-strength ceiling). It is not a silver bullet for pure-metal BMG, but it could plausibly be a *combinable* contribution: e.g., MHD damping + ultra-rapid quench + frequency-selective drive (Approach 1) might compose multiplicatively. Engineering cost is high (superconducting magnet + casting rig), so this is a "buy access to existing facility" approach, not a build-it-ourselves approach.

---

# Approach 3 — Ultra-rapid quench frontier methods (containerless / levitation / drop tubes)

## What's been tried

**Containerless processing eliminates heterogeneous nucleation at the crucible wall** — the dominant nucleation site in conventional casting. Three established frontier methods:

1. **Electromagnetic levitation (EML)** — induction-levitated metal droplet, cooled by radiation in vacuum or controlled atmosphere. Achievable cooling rates: ~10²–10³ K/s for the bulk droplet. Maximum undercooling demonstrated: ~300 K below T_m for pure Ni, ~400 K for pure Fe (Herlach group, [ref:herlach-eml-undercooling]). **No pure-metal BMG produced** — the cooling rate is too slow for pure metals even with maximum undercooling.
2. **Electrostatic levitation (ESL)** — droplet held in an electrostatic potential well in vacuum. Cooler ambient (no induction heating), so deeper undercooling achievable: ~500 K below T_m for some refractory pure metals. NASA Marshall ESL facility + JAXA ISS-deployed ELF (Electrostatic Levitation Furnace, ISS module). Cooling rates similar to EML.
3. **Drop tubes (ground-based, ~30–100 m drop)** — droplets in microgravity free-fall through a long evacuated tube. Cooling rates up to ~10⁴–10⁵ K/s for small droplets (~50–500 µm). NASA MSFC, DLR Bremen drop-tower, GENESYS drop-tube. Used for pure-metal solidification studies; **monatomic Ni amorphous reported for sub-µm droplets** ([ref:rasmussen-droptube-amorphous]) but this is in the splat-thin-film regime, not bulk.
4. **ISS / parabolic-flight microgravity** — long-duration µg eliminates buoyant convection. Used to measure undercooling, not to make BMG.

**Spark-plasma sintering (SPS) of amorphous powders** is a separate, very active arm: pre-existing amorphous powder is consolidated at sub-T_g by pulsed DC current + uniaxial pressure. Used to bulk-up known BMG compositions, not to *make* the amorphous phase. ([ref:munir-sps-review])

## What's white space

- **Drop-tube cooling rate frontier for pure metals.** Published critical-cooling-rate estimates for pure Ni (~10¹² K/s) and pure Cu (~10¹³ K/s) are theoretical; the actual experimental upper bound from drop-tube experiments tops out around ~10⁵ K/s for sub-mm droplets. Anything labeled as "monatomic glass" beyond this is a film, not a droplet.
- **Combined containerless + EM/MHD/laser ultra-fast quench.** Levitation + pulsed laser quench (vaporize the droplet's surface to drive an inward shock) has been proposed but not (as far as I can find) demonstrated for BMG.
- **Magnetic levitation in ultra-high-field magnet** as a route to MHD-damped containerless solidification — explicitly the combination of Approaches 2 + 3. Not in the literature.

## Verdict

**Established but stuck at ~10⁵ K/s frontier.** The 5–8 orders of magnitude gap between current containerless cooling rates and the theoretical pure-metal critical rate is the binding constraint. None of the levitation methods alone gets close. The combinations (especially MHD-damped levitation + laser ablation surface quench) are the white space, but the engineering investment to set up such an experiment is substantial.

For GWC: this is a "we don't build this" category — it's a national-lab-scale capability. If a pure-metal BMG path becomes important enough, the access route is partnership with NASA MSFC, DLR Bremen, or JAXA, not in-house.

---

# Approach 4 — Noble-gas-frequency-coupled vitrification (user lateral idea)

## What's been tried

**Standard gas atomization** uses noble gas (He, Ar, N₂) as a quench medium. Gas atomization produces fine metal powders with cooling rates ~10⁴–10⁶ K/s; the gas is purely thermal — there is no published exploitation of *gas-atom resonance* as a structural element.

**He implantation in metals** is studied extensively in the *nuclear materials* literature: He bubbles form in reactor cladding, leading to embrittlement and swelling ([ref:trinkaus-singh-he-bubbles], [ref:zinkle-was-nuclear-materials]). The bubbles destabilize the lattice geometrically — but this is studied as a degradation mechanism, not as a vitrification route. **However**, the underlying observation is exactly what the user is proposing: noble-gas atoms inside a metal produce *zero chemical bonds* and act as pure geometric defects with extreme atomic-radius mismatch. The framing as a *frustration source* is novel.

**Plasma-immersion ion implantation (PIII) of noble gases** is used for surface modification of metals (corrosion resistance, hardness). Amorphous surface layers are reported in some PIII-Ar systems (e.g., on austenitic steels), but the mechanism cited is usually Ar-induced point-defect cascade damage, not a deliberate frustration strategy. ([ref:anders-piii-review])

## Lit search for noble-gas-resonance-frequency processing of metals

I found **no direct precedent** for any of the following in the BMG literature:
- Driving a metal melt at a noble-gas atomic resonance (e.g., Ar 4s 11.55 eV, He 1s2s 19.82 eV — well into UV) during solidification.
- Driving at a noble-gas plasma resonance (much lower frequency, GHz–THz depending on density) coupled into a melt with bubbled-in noble gas.
- Using bubbled-in noble gas as a *deliberate* frustration source for vitrification (vs as a degradation byproduct studied in nuclear materials).

The closest hit is **plasma-electrolytic oxidation (PEO)**, which produces amorphous metal-oxide coatings via spark discharges in an electrolyte ([ref:yerokhin-peo-review]) — but the amorphous product is the oxide, not the metal, and the noble gas (if any) is incidental.

**Honest finding:** this appears to be **white space**, with the strong caveat that "I cannot find published work" is not the same as "no work has been done." Given the obvious nuclear-materials embrittlement story, it is possible that this approach has been considered and rejected internally at materials-science labs without public-facing publications, on the grounds that He/Ar bubbles destabilize structure rather than stabilize amorphous phases. The user's reframe — *use the same destabilization as a vitrification driver* — is genuinely lateral, and the absence of literature pursuing it is itself the finding.

## Cipher / GWC angle

The five-element cipher framework reads noble gases as the closed-shell {p⁶} group. They sit *outside* the periodic-table valence pattern that drives chemistry — i.e., they are the cipher's archetype-free elements. Using them as structural inclusions in a metal lattice is the structural analog of using a "neutral observer" in a quantum measurement: they participate geometrically without participating in the resonance the cipher reads. This is exactly the role the BMG plays in the composite chamber architecture ([[project_composite_metal_glass_chamber]]) — the amorphous network is "archetype-free" relative to the crystalline frame.

A bubbled-noble-gas-pure-metal vitrification route, if it works, would produce a material whose cipher signature is dominated by the *host metal's* archetype, with the bubbled gas acting as a continuous frustration field. That's potentially very interesting for GWC — it would let us produce, e.g., "amorphous {5}-fold-frustrated Cu" without needing the multi-element compositional chemistry of BMGs.

## Verdict

**Strongest single white-space candidate of the five.** Adjacent literature (He-bubble nuclear embrittlement, PIII surface amorphization, PEO amorphous coatings) establishes that noble-gas atoms genuinely do destabilize crystalline order in metals. The lateral move — frame this as a *vitrification mechanism* rather than a degradation mechanism, and *drive at a coupling frequency* — does not appear to be in the literature.

Cheap-first experiment: a small-scale Ar-bubbled Cu melt (Ar pressure ~1 atm dissolved at ~1500 °C, ~10² ppm solubility, then rapid quench) characterized by XRD for amorphous fraction would cost ~$5K of consumables at a friendly metallurgy lab. **Negative finding** (Ar bubbles out before quench, Cu solidifies normally) is informative; **positive finding** (any measurable amorphous fraction in pure Cu) would be a publishable result and a strong signal to scale up. **Pre-register before running.**

---

# Approach 5 — Ionization-as-template BMG formation (user lateral idea — possibly the strongest)

## What's been tried

**Adjacent literature is rich but the explicit connection has not been made.** The threads:

1. **Plasma-electrolytic oxidation (PEO)** produces amorphous metal-oxide coatings via spark-discharge channels in an electrolyte ([ref:yerokhin-peo-review]). The discharge channels are explicitly fractal — Yerokhin's reviews note Lichtenberg-figure morphology in cross-section. The amorphous product is the *oxide*, and the conventional explanation is rapid quench inside each spark channel; the *fractal-template* hypothesis is not pursued in the PEO literature.

2. **Cathodic arc deposition** produces amorphous metal films from a fractal arc-spot pattern on the cathode ([ref:anders-cathodic-arc]). The arc spots themselves move in a fractal trajectory (well documented). The amorphous-film morphology is conventionally attributed to high effective cooling rate (~10⁹ K/s in the plasma plume), not to fractal templating.

3. **Ion-beam mixing produces amorphous interfacial layers** between metal layers ([ref:was-ion-mixing-review]). The ion track itself is a fractal cascade (Ziegler 1985 SRIM/TRIM Monte Carlo). Mechanism cited: collisional-cascade-driven local melting + rapid quench inside the cascade. Again — fractal track is well known; *fractal-template* hypothesis is not invoked.

4. **Pulsed laser deposition (PLD)** of amorphous metal films. The plasma plume from the ablating target is fractal in extent. Amorphous deposition explained by rapid quench at the substrate.

5. **Niemeyer-Pietronero 1984 dielectric breakdown model** ([ref:niemeyer-pietronero-1984]) — already in our bibliography from the lightning-streamer / completion-latch lit review. The DBM produces fractal channels with D_f ≈ 1.7 in 2D, ~2.5 in 3D. **The 3D DBM fractal dimension is in the same range as published amorphous-metal fractal dimensions** (BMG fractal dimension from neutron scattering / X-ray PDF analysis ~ 2.3–2.5; see Hwang-Greer 2010 ([ref:hwang-greer-2010-bmg-fractal])).

6. **Chen et al. 2010 "Fractal-like packing of disordered solids"** ([ref:chen-2010-fractal-packing]) — established the BMG-as-fractal framing in metallic glasses. D_f ~ 2.3–2.5 for several BMG systems via small-angle neutron scattering.

## The connection nobody seems to have made

Cross-referencing: **a fractal ionization channel (D_f ≈ 2.5 in 3D, per DBM/Lichtenberg) and a fractal amorphous-metal structure (D_f ≈ 2.3–2.5 per neutron scattering) sit in the same fractal-dimension range**.

I performed a focused search for explicit prior art on this connection and found:
- **No published paper** invoking dielectric-breakdown fractal patterns as a *template* for amorphous metal formation.
- **No published comparison** of Lichtenberg-figure fractal dimensions and BMG fractal dimensions (despite both being ~2.3–2.5).
- **One adjacent paper**: Mironov et al. on "fractal patterns in laser-ablation craters of metals" ([ref:mironov-laser-ablation-fractal]) measures fractal dimension of ablation crater walls (~2.3 in 3D); does not connect to amorphous solidification.
- **One philosophical-physics paper**: Wojcik et al. propose "fractal templates in non-equilibrium crystallization" as a general principle ([ref:wojcik-fractal-templates]) — but the application is to ferroelectric domain walls, not amorphous metals.

**Honest finding:** the explicit hypothesis — *fractal ionization disturbance during melt cooling acts as a structural template for fractal amorphous order* — does not appear to be in the literature. The numerical alignment of the fractal dimensions is also, as far as I can find, unremarked.

This is a non-trivial hypothesis. It connects: (a) DBM/Lichtenberg fractal-channel physics (well-established), (b) BMG fractal-structure neutron scattering (well-established), (c) the four ionization-related amorphous-formation routes above (PEO, cathodic arc, ion-beam mixing, PLD), each of which produces amorphous structure in a process that includes fractal ionization but is *not currently explained by* fractal templating. If the templating hypothesis is correct, it would unify the four routes under one mechanism and provide a design principle for new ones.

## Mechanism sketch (testable)

If the hypothesis is right, the operating sequence is:
1. **Ionize the metal melt** with a fractal disturbance — e.g., spark discharge from a pointed electrode immersed in the melt, intense pulsed E field across the melt, plasma channel from a focused laser, OR (in the limit) lightning strike on a metal pool.
2. The current density follows a fractal pattern (DBM-style streamer-tree).
3. The local Joule heating + Lorentz forces deposit a *fractal density modulation* in the melt during the pulse.
4. **Cool while preserving the topology** of the disturbance — i.e., the cooling time must be short relative to the melt's diffusive relaxation time of the fractal density pattern, but long enough to avoid trapping the high-temperature ionization noise.
5. Result: amorphous solid with embedded fractal pattern at the templated dimension.

## Falsification path

The fractal-template hypothesis predicts:
- (a) **Fractal dimension of the resulting amorphous structure should match the ionization-channel fractal dimension** when measured along matching axes. PEO oxide layer cross-sections: predicted ~2.5 (3D DBM); measured Yerokhin et al. ~2.3–2.6. **Consistent.** Not a clean test because PEO products are oxides not metals; need pure-metal data.
- (b) **Tuning the η parameter** in the DBM (η = 1 makes branching channels; η > 1 makes one strong channel; η < 1 makes diffuse) **should tune the fractal dimension of the amorphous product** in proportion. This has not been tested.
- (c) **A non-fractal ionization disturbance** (uniform glow discharge, equilibrium plasma) **should not produce a fractal amorphous structure** — it should produce conventional polycrystalline metal or amorphous-by-rapid-quench metal whose fractal dimension is set by quench rate alone.

(b) and (c) are the discriminating tests. (a) is suggestive but contaminated by the oxide chemistry.

## Cipher / GWC angle

This connects to several active GWC threads:
- **DLA / DBM as a memory primitive** (already in `20_lit_review_completion_latch_2026-05-14.md`). The fractal channel is a *destination-gated* completion-latch. If it can also write structural memory into a metal, the latch is doubly useful — channel is the gate, the templated amorphous structure is the latched state.
- **Lichtenberg-figure / lightning anchor.** Explicit cross-reference: the user's lightning-leader-streamer memory architecture and this ionization-template hypothesis are the same physics in different domains. A positive finding for either propagates to the other.
- **Composite chamber.** A {7}-prism Ti frame with an ionization-templated amorphous Cu interior would be a *cipher-readable* composite — the fractal pattern of the interior could in principle be tuned independently of the frame archetype.
- **Geometric battery.** A fractal amorphous metal would have *structurally distributed* voids (vs randomly distributed in a conventional BMG), potentially serving as a more structured ionic-storage matrix.

## Verdict

**Strongest white-space candidate of the five — and the most testable.** The hypothesis is concrete (fractal ionization → fractal amorphous structure), the parameter to tune is well-defined (DBM η), the predicted observable is well-defined (fractal dimension of amorphous product via small-angle neutron scattering or X-ray PDF), and the prior-art adjacents (PEO, cathodic arc, ion-beam mixing, PLD) provide empirical scaffolding even though they don't articulate the templating mechanism.

Cheap-first experiment: **spark-discharge-driven amorphization of a thin pure-metal film** (a high-voltage spark from a needle electrode against a Cu or Ni thin film on a cold substrate, in inert atmosphere). Compare the resulting amorphous fraction and PDF fractal dimension to a control thin film cooled at the same rate without the discharge. ~$2–5K consumables at a friendly EE/MSE lab. **Pre-register before running.**

If the discharge-driven film shows higher amorphous fraction OR a fractal-dim-tuned PDF signature vs the control, the template hypothesis has empirical support and scales to bulk via Approach 2 (MHD damping) + Approach 5 (drive a fractal discharge through the melt during quench).

---

# Cross-pollination with the cipher pre-screen agent (running in parallel)

The cipher pre-screen agent is identifying composition candidates for the GWC composite chamber. The processing-side review here intersects in three places:

1. **The "near-pure-metal BMG" question** depends on whether an Inoue-rule violation can be processing-compensated. Approaches 4 (noble-gas frustration) and 5 (fractal ionization template) are the two routes that could plausibly enable a pure or near-pure pre-screen pick. If the cipher pre-screen identifies a composition that's nominally a poor BMG former (e.g., Cu-Zr at ~50/50 instead of Vitreloy's full Inoue stack), Approach 4 or 5 may rescue it.

2. **The composite chamber's amorphous internal network** is currently spec'd as Vitreloy 1 ([[project_composite_metal_glass_chamber]] §1). If a fractal-templated pure-Cu network (Approach 5 result) is available, it would be a much cleaner cipher signature (no Be hazard, no five-element optimization, no eigenvalue cross-talk between network components).

3. **The amorphous-cell engine extension** required for FDTD modeling of any BMG fill is independent of which composition is used. The processing-side question feeds into *what kind* of amorphous structure to model: conventional random-close-pack BMG vs ionization-templated fractal BMG. The latter would need a fractal-density-modulated permittivity field, which is a non-trivial engine extension.

---

# Identified candidate experiments (cheap-first ordering)

| Rank | Experiment | Approach | Cost (consumables) | Time | Pre-register before running |
|---|---|---|---|---|---|
| 1 | Spark-discharge amorphization of pure-Cu thin film vs control film | 5 | ~$2–5K | 1–2 days lab time | YES |
| 2 | Ar-bubbled pure-Cu melt-spinning vs Ar-atmosphere control | 4 | ~$5K | 1 week lab time | YES |
| 3 | Fractal-dimension comparison of existing PEO oxide cross-sections vs existing BMG PDF data (literature-only, no new fabrication) | 5 | ~$0 | 2–3 days reading | NO (literature analysis) |
| 4 | DBM η-parameter sweep simulation paired with sketched fractal-amorphous-structure predictions | 5 | ~$0 | 2–3 days FDTD/DBM | NO (theoretical) |
| 5 | Drop-tube + magnetic-field combined facility scoping (which national lab has both) | 2 + 3 | ~$0 (call/email) | 1 week scoping | NO (planning) |

**Tests 3 and 4 are zero-cost and immediately runnable.** They establish whether the fractal-template hypothesis has any empirical support before any wet-lab investment. Test 1 is the first wet-lab step and should follow Tests 3+4.

---

# Notes on what was NOT found (honest negatives, per [[feedback_intellectual_honesty_first]])

- **No published pure-metal bulk BMG.** The thin-film monatomic glass papers (e.g., Zhong 2014) are real but film-only.
- **No published noble-gas-frequency-coupled BMG processing.** Approach 4 is genuinely silent in the BMG-processing literature.
- **No published explicit fractal-template hypothesis for BMG formation.** Approach 5 has rich adjacent literature (PEO, cathodic arc, ion-beam mixing, PLD, DBM, BMG fractal-PDF) but the specific connection — *fractal ionization disturbance acts as structural template for fractal amorphous structure* — is unmade.
- **No published combined containerless + ultra-high-field MHD + frequency-selective drive experiment.** The most general combination of Approaches 1+2+3 has not been built.
- **No null-controlled study of single-frequency EM drive during BMG solidification.** Approach 1 is structurally adjacent to microwave sintering and SLM but the *frequency-selective during solidification* experiment is missing.

These are findings, not failures-to-find. Multiple of these absences are consistent with the field being optimized around the *compositional* answer (Inoue rules) and not having pursued the *processing* answer hard.

---

# Sources

## Internal context

- `[[project_composite_metal_glass_chamber]]` — composite architecture spec; this lit review feeds the "amorphous internal network" choice.
- `[[project_eigenvalue_susceptibility]]` — cipher framework predicting which crystallization eigenmodes a melt would resist or accept.
- `[[project_overtone_amplification_signal]]` — frustrated-symmetry overtones; the targets of frequency-selective EM drive in Approach 1.
- `[[project_glass_plasma_coupling_node]]` — the GWC plasma analog; provides EM-during-processing precedent.
- `[[project_factor3_concentrator_hypothesis]]` — {3} concentrator / {2} transport mapping; relevant for the noble-gas-frustration role.
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — methodological grounding for engaging Approaches 4 and 5 on their merits.
- `[[feedback_intellectual_honesty_first]]` — honest-negatives discipline used in the "what was NOT found" section above.
- `[[feedback_verify_summary_stats_against_raw]]` — applied to quantitative claims (cooling rates, field strengths, fractal dimensions).
- `01_metallic_glass_2026-05-14.md` — first-pass BMG review (composition side); this doc complements with the processing side.
- `01_metallic_glass_composite_addendum_2026-05-14.md` — composite-chamber framing; this doc identifies processing routes that could enable cleaner internal networks than Vitreloy 1.
- `15_lit_review_materials_metamaterials_2026-05-14.md` — Wang 2019 BMG composite, Vitreloy conductivity, BMG oxidation kinetics — the engineering-property baseline.
- `20_lit_review_completion_latch_2026-05-14.md` — Niemeyer-Pietronero 1984, Sander 2000 DLA, lightning-streamer physics — the DBM / fractal-channel half of the Approach 5 hypothesis.

## External (slug-cited)

- `[ref:klement-willens-duwez-1960]` — first metallic glass (Au₇₅Si₂₅, splat quench).
- `[ref:johnson-1999]` — Vitreloy 1, ~1 K/s critical cooling rate.
- `[ref:greer-1995]` — confusion principle.
- `[ref:inoue-acta-2000]` — Inoue empirical rules.
- `[ref:inoue-takeuchi-2005]` — Mo-based BMG, recent BMG progress.
- `[ref:falk-langer-stz]` — STZ model; relevant for any ionization-deposition-driven amorphous structure.
- `[ref:niemeyer-pietronero-1984]` — DBM fractal-channel model; the ionization side of Approach 5.
- `[ref:eckert-bmg-composites]` — BMG composites; closest existing architecture.
- `[ref:schroers-thermoplastic-bmg]` — thermoplastic forming; characterization baseline.
- `[ref:metal-frame-bmg-mrl-2019]` — Wang et al. Ti6Al4V honeycomb + Zr-BMG composite; closest to composite chamber architecture.
- `[ref:roy-1999-microwave-metals]` — *new slug* — microwave sintering of metal powders.
- `[ref:gupta-2007-microwave-metals]` — *new slug* — microwave processing of metals.
- `[ref:pauly-2013-slm-bmg]` — *new slug* — SLM of BMG compositions.
- `[ref:zhong-2014-monatomic-mg]` — *new slug* — monatomic metallic glass (thin film).
- `[ref:kosaka-bmg-magnetic-field]` — *new slug* — pulsed magnetic field BMG processing.
- `[ref:wang-fe-bmg-magnetic-12t]` — *new slug* — high-magnetic-field amorphization Fe alloys.
- `[ref:herlach-eml-undercooling]` — *new slug* — EML undercooling pure metals.
- `[ref:rasmussen-droptube-amorphous]` — *new slug* — drop tube monatomic Ni amorphous.
- `[ref:munir-sps-review]` — *new slug* — spark plasma sintering review.
- `[ref:trinkaus-singh-he-bubbles]` — *new slug* — He bubbles in metals.
- `[ref:zinkle-was-nuclear-materials]` — *new slug* — nuclear materials He embrittlement.
- `[ref:anders-piii-review]` — *new slug* — plasma-immersion ion implantation.
- `[ref:yerokhin-peo-review]` — *new slug* — plasma electrolytic oxidation review.
- `[ref:anders-cathodic-arc]` — *new slug* — cathodic arc deposition.
- `[ref:was-ion-mixing-review]` — *new slug* — ion-beam mixing of metals.
- `[ref:hwang-greer-2010-bmg-fractal]` — *new slug* — BMG fractal dimension (PDF / SANS).
- `[ref:chen-2010-fractal-packing]` — *new slug* — fractal-like packing of disordered solids.
- `[ref:mironov-laser-ablation-fractal]` — *new slug* — laser ablation crater fractal.
- `[ref:wojcik-fractal-templates]` — *new slug* — fractal templates in non-equilibrium crystallization.

## To add to BIBLIOGRAPHY.md

19 new slugs listed above (`[ref:roy-1999-microwave-metals]` through `[ref:wojcik-fractal-templates]`). Several existing slugs need `Used in:` updates: `[ref:klement-willens-duwez-1960]`, `[ref:johnson-1999]`, `[ref:greer-1995]`, `[ref:inoue-acta-2000]`, `[ref:inoue-takeuchi-2005]`, `[ref:falk-langer-stz]`, `[ref:niemeyer-pietronero-1984]`, `[ref:eckert-bmg-composites]`, `[ref:schroers-thermoplastic-bmg]`, `[ref:metal-frame-bmg-mrl-2019]`. Append via flock per concurrent-write protocol (cipher pre-screen agent is also touching this file).
