# Test JJ-Wall-Plasma — Shared-Wall Cluster Coupling via Glass-Plasma-Glass Dispersive Sandwich

**Status:** Pre-registered 2026-05-12 (revised same day to glass-sandwich implementation per user clarification). Not yet implemented. Pending FDTD engine extension to Drude dispersive walls (ADE or recursive-convolution scheme) plus multi-layer ε_r support.
**Predecessors:** Test JJ shared_wall (PEC baseline); Test JJ-Wall-σ (uniform finite σ); Test JJ-Wall-FSS (patterned PEC). Plasma sits one abstraction further out — the wall has an intrinsic frequency-dispersive response without patterning.
**Driver:** `tests/test_jj_leakage_findings_2026-05-12.md` §6 / Materials axis: "Plasma sheet wall transparent above ω_p, opaque below. Density-tunable in real time… the only known switchable wall mechanism in the literature that operates on microsecond timescales without moving parts." Also: existing project_plasma_phasing_geometric_nudging, project_framerate_resonance_chamber threads.

## Question

When the shared wall between two cavity primitives is modelled as a **glass-plasma-glass sandwich** with tunable plasma frequency ω_p in the middle layer, does coupling exhibit a **step-function switch** as ω_p crosses the drive frequency ω_drive — strong coupling when ω_p < ω_drive (plasma transparent, wall acts as a low-loss dielectric Fabry-Perot etalon), strong isolation when ω_p > ω_drive (plasma reflective)?

If yes, this gives the architecture a **real-time switchable cluster coupling channel** that neither static-σ walls nor passive FSS can provide. Plasma density is electrically, thermally, or optically controllable on microsecond timescales — the cluster-layer analog of `decoh` as a program selector, but with the program decision moved from the drive shaping to the substrate state.

**Why glass-plasma-glass and not free plasma:** the engineering reality (§ "Engineering reality" below, confirmed 2026-05-12) is that every viable plasma device in the literature has a solid containment. Plasma display panel architecture — two glass plates sandwiching gas-filled cells — is the production-scale precedent. The Drude FDTD model is identical, but the three-layer stack adds Fabry-Perot etalon structure that interacts with the plasma resonance. **This is a feature, not a bug:** the wall has an engineered passband structure tunable through plasma density alone, no geometry changes required.

## Background — known science

The cold-plasma Drude dielectric function:

```
ε(ω) = 1 − ω_p² / (ω(ω + iγ))
ω_p² = n e² / (m ε₀)
```

where n is electron number density, m is electron mass, γ is the electron-collision rate. Three regimes:

| Regime | ε(ω) | Behavior |
|---|---|---|
| ω < ω_p (overdense plasma) | Re(ε) < 0 | Evanescent decay in medium → reflective, skin depth δ_p ≈ c/ω_p |
| ω = ω_p | Re(ε) = 0 | Plasma resonance, strong absorption (loss-dependent) |
| ω > ω_p (underdense plasma) | 0 < Re(ε) < 1 | Propagating wave, transparent (weakly slower than vacuum) |

For ω_p tunable through the GHz range, the required plasma density is:

```
ω_p (GHz):    0.5    1.0    2.0    5.0    10.0
n (cm⁻³):     3.1e9  1.2e10 5.0e10 3.1e11 1.2e12
```

These are **modest plasma densities** by lab standards:
- Neon-lamp glow discharge: 10⁹-10¹² /cm³
- Fluorescent tube: 10¹¹ /cm³
- Microplasma devices (lithographed): up to 10¹⁴ /cm³
- ICP semiconductor etch tools: 10¹¹-10¹³ /cm³
- Surface-wave plasma (industrial coatings): 10¹⁰-10¹² /cm³

**Plasma collisionless skin depth** at the overdense limit (ω ≪ ω_p):

```
δ_p = c / ω_p
```

For ω_p = 2π × 2 GHz: δ_p ≈ 24 mm. For ω_p = 2π × 10 GHz: δ_p ≈ 4.8 mm.

This is a key engineering observation: plasma skin depths at GHz are **millimeters**, not micrometers. So a millimeter-thick plasma layer at ω_p ~ 5 GHz, driven at ω = 1.5 GHz, gives D/δ ≈ 1 — directly in the coupling sweet spot from JJ-Wall-σ without needing μm-precision fabrication. **The plasma wall is in the operating window by default**, which is the structural advantage over solid-conductor thin films.

## Pre-registered predictions

**P1 (transparency switch):** Coupling vs ω_p at fixed ω_drive = 1.125 GHz will show a clear transition between ω_p ≈ 0.5 ω_drive (transparent, strong coupling) and ω_p ≈ 2 ω_drive (reflective, near-PEC coupling). The transition will not be a sharp step but a smooth crossover with width set by γ.

**P2 (absorption peak at resonance):** Near ω_p = ω_drive, coupling drops below the high-ω_p reflective baseline — energy is *absorbed* in the wall rather than reflected. Strong loss feature.

**P3 (skin-depth-controlled coupling in overdense limit):** For ω_p ≫ ω_drive, coupling follows the JJ-Wall-σ scaling with the substitution σ_eff ≈ ε₀ ω_p² / γ. Connects this test to JJ-Wall-σ quantitatively — the plasma in deep-overdense limit IS a finite-σ wall with σ_eff determined by ω_p and γ.

**P4 (modulation speed):** Sweeping ω_p in time (within a single FDTD run) at rate ω_mod << ω_drive will produce sideband content in the cavity-1 / cavity-2 spectrum at ω_drive ± ω_mod. This validates the wall as a **time-domain programming axis** — not just a static knob.

**P5 (boundary-vertex consistency):** Per Test JJ findings, leakage in the plasma-transparent regime should localize on boundary-facing vertices identical to JJ-Wall-σ in its strong-coupling regime. Plasma adds a *frequency filter* on top of the same spatial channel.

**P6 (no real intermodulation):** Linear plasma response → no novel-tone emergence beyond direct drive leakage and the time-modulation sidebands of P4. Confirms the system remains in the linear coupled-cavity regime.

**P7 (Fabry-Perot etalon structure of the glass-plasma-glass sandwich):** The three-layer stack has its own transmission spectrum independent of plasma state, determined by glass thickness × ε_r. For 200 μm glass at ε_r = 4.5, the etalon free spectral range is FSR = c / (2 n_eff d_total) where n_eff and d_total cover the full stack. At ω_drive = 1.125 GHz the wavelength in glass is ~70 mm, so the 1.4 mm total stack is deep sub-wavelength — etalon resonances will lie at much higher frequencies (~30-80 GHz, near the upper cavity modes seen in Test U). Below 5 GHz the stack behaves as a quasi-static dielectric with the plasma as the only tunable element. **Prediction:** the coupling-vs-ω_p curve at GHz drive frequencies will be dominated by the plasma response, not the etalon structure, *unless* the drive frequency is intentionally moved into the upper cavity-mode region where etalon and plasma effects compete.

## Test configuration

**Phase 1 — static plasma sweep (glass-plasma-glass sandwich):**

```yaml
shapes: [octahedron, octahedron]
topology: shared_wall_glass_plasma_glass
wall_stack:
  - layer: glass_outer_A
    thickness_m: 2.0e-4               # 200 μm borosilicate (PDP-standard)
    epsilon_r: 4.5
    tan_delta: 1e-4                   # low-loss dielectric
  - layer: plasma_middle
    thickness_m: 1.0e-3               # 1 mm plasma gap
    model: drude
    omega_p_ghz: <swept>
    gamma_ghz: 0.10
  - layer: glass_outer_B
    thickness_m: 2.0e-4
    epsilon_r: 4.5
    tan_delta: 1e-4
plasma_omega_p_ghz_sweep: [0.25, 0.50, 0.75, 1.00, 1.125, 1.25, 1.50, 2.00, 3.00, 5.00, 10.0]
drive_freq_A_ghz: 1.125
drive_freq_B_ghz: 1.125
decoh_A: 0.10
decoh_B: 0.10
grid: 256                              # higher resolution needed for 200 μm glass layers
steps: 8000
```

**Phase 1b — glass-only control:** identical configuration with the middle layer replaced by vacuum (or the plasma kept at ω_p = 0). Measures the pure dielectric Fabry-Perot etalon transmission of the glass-vacuum-glass stack, isolating it from the plasma contribution. Required to separately fit P7.

**Phase 2 — collision rate (Q) sweep:** at ω_p = 2 GHz (fully reflective regime), vary γ across [0.01, 0.05, 0.1, 0.5, 1.0] GHz. Tests P2 absorption strength vs collisionality, and how plasma Q affects the off-state isolation.

**Phase 3 — dynamic modulation (P4 test):** at ω_p baseline = 2 GHz, modulate as ω_p(t) = ω_p_base × (1 + 0.5 cos(ω_mod × t)) with ω_mod ∈ {1 MHz, 10 MHz, 50 MHz}. Look for sidebands at ω_drive ± ω_mod. Validates the wall as a programmable component.

## FDTD engine extension required

Two coupled engine extensions:

**1. Multi-layer dielectric ε_r support** (required for the glass layers; also benefits JJ-Wall-FSS Phase 1.5).
   - Per-cell ε_r 3D array; current PEC-or-vacuum logic in `tpu_resim_engine.py` becomes a special case (PEC cells flagged separately).
   - Yee update already vectorizes over ε; one-line patch.
   - Loss tangent of the glass implemented as effective σ_glass = ω × ε_0 × ε_r × tan_δ. At tan_δ = 10⁻⁴ this is small but nonzero — preserves the very weak glass absorption that distinguishes the realistic dielectric from a lossless one.

**2. Drude dispersive FDTD via Auxiliary Differential Equation (ADE) method** (Taflove & Hagness Ch. 9, or Joseph & Taflove 1997).
   - Plasma cells carry an additional state variable J (polarization current):
     ```
     J^(n+1) = ((2 - γΔt)/(2 + γΔt)) × J^n + (2ε₀ω_p² Δt / (2 + γΔt)) × E^n
     ```
   - E update in plasma cells subtracts J contribution:
     ```
     E^(n+1) = E^n + (Δt/ε₀) × (∇×H - J^(n+1/2))
     ```
   - Per-cell `omega_p_grid` and `gamma_grid` arrays let us spatially pattern plasma density (Phase 4 extension: heterogeneous plasma walls — combining PDP-style sub-cell patterning with the simulation).

Estimated effort: ~1 day for multi-layer ε_r extension (small patch, well-trodden FDTD pattern). ~3 days engine for Drude ADE (need stability analysis, time-step constraint reverification — Drude can violate CFL if ω_p × Δt is too large). ~2 days unit tests (verify each layer separately against Fresnel and Drude analytic transmission/reflection for planar-wave incidence; verify full three-layer stack against transfer-matrix-method analytic result). ~1 day Phase 3 dynamic-modulation harness (re-running ω_p_grid update inside the main time loop).

## Falsification criteria

- **P1 fails (no clear transition):** if coupling is flat across the entire ω_p sweep, either (a) plasma model implementation is wrong, (b) the wall is too thin for the plasma to matter (D ≪ δ_p across the whole sweep), or (c) cavity-bound modes dominate so completely that wall properties are irrelevant. Investigate by re-running at 5 mm thickness.

- **P2 fails (no absorption resonance):** the loss feature near ω_p = ω_drive is the textbook plasma physics signature; absence means γ is set wrong or the dispersive update has a sign error. Engine validation issue.

- **P4 fails (no sidebands):** time-modulating ω_p doesn't produce frequency-domain sidebands. Most likely cause: modulation is too slow (sub-bin in the FFT) or too fast (modulation period < sim resolution). Engineering tunable, not a science finding.

- **P5 fails (localization scrambled):** plasma wall distributes leakage uniformly across vertices. Would mean plasma walls couple via a *bulk* mechanism (volume polarization) rather than a *surface* one — which is plausible for very thick plasma layers and would be a real physical distinction from JJ-Wall-σ.

## Engineering reality — how do you actually maintain a "plasma wall"?

This is the load-bearing question. **Primary recommendation: glass-plasma-glass sandwich, plasma display panel (PDP) heritage architecture.** Two flat glass sheets seal a gas-filled gap with patterned electrodes on the inner surfaces; the gas ionizes when energized to form the plasma layer. This is the production-precedent technology that drove millions of plasma TV panels through the 2000s and is well-documented, fab-mature, and not patent-encumbered.

PDP heritage advantages for our use:
- **Sub-mm cell pitch** (200-500 μm typical) — well below GHz wavelengths, behaves as a continuous sheet to RF
- **Per-cell density addressable** if barrier ribs and electrode patterns are inherited from display design — gives spatially-programmable plasma walls (effectively a "plasma FSS")
- **μs switching speed** between on/off plasma states; fast enough to switch between compute operations but slow enough to hold a stable state during one operation
- **Glass dielectric strength** (~10 kV/mm fused silica) holds off the DC sustain voltage cleanly
- **Glass microwave transparency** (tan δ ~ 10⁻⁴) means the containment itself adds essentially zero loss

Eight known device strategies for context (PDP is row 1):

| Approach | Density | Form factor | Maturity | Notes |
|---|---|---|---|---|
| **Plasma display panel (PDP) heritage** | 10¹³-10¹⁴ /cm³ | Two-glass sandwich, 200-500 μm cell pitch | **Production-mature (1990s-2010s)** | **Primary recommendation.** ~30M panels manufactured; key patents largely expired; foundry skills available (Imaging Systems Technology Toledo, Eden Park Illumination, Asian fab surplus). Plasma between two glass plates is *the* established way to maintain a plasma wall. |
| Reconfigurable plasma metasurface | 10¹⁰-10¹² /cm³ | Glass-walled cell array on substrate | Lab-mature (Sakai, Kyoto 2007+; NRL, Drexel) | Direct RF/microwave repurposing of PDP-like tech. Used for tunable metamaterials and reconfigurable antennas. The closest existing-literature precedent for our use case. |
| **VO₂ phase-change thin film** | n/a (Mott IMT) | μm-thick film, photolithographically patternable | Commercial (THz modulators) | NOT plasma — switches σ by 10⁴× at 67°C or by voltage/optical pulse. *Functionally* equivalent to switchable plasma wall for FDTD purposes. Solid-state alternative to PDP. |
| **Microplasma array** | 10¹²-10¹⁴ /cm³ | Lithographed cell array in SiO₂/Si | Lab-mature (Eden group, U Illinois, 2010s) | Individual cells ~10-100 μm. Gas-filled (Xe, Ar). Self-sustaining at modest DC/RF drive. Density per-cell controllable. |
| **Surface-wave plasma (SWP)** | 10¹⁰-10¹² /cm³ | 1-10 mm thick sheet on a dielectric window | Industrial (plasma coatings) | 2.45 GHz microwave drive launches a surface wave along a dielectric/plasma interface. Plasma "wets" the window from one side. **Geometry matches our shared-wall use case directly.** |
| **Dielectric barrier discharge (DBD)** | 10⁹-10¹² /cm³ | Gas gap with dielectric on one side | Industrial (ozone, surface treat) | AC drive, atmospheric pressure compatible, self-limiting. Stable for long periods. |
| **Inductively-coupled plasma (ICP)** | 10¹¹-10¹³ /cm³ | Plasma inside a coil-wrapped tube | Industrial (semi etch) | High density, but geometry forces tube form factor. |
| **Capacitively-coupled plasma (CCP)** | 10⁹-10¹¹ /cm³ | Plasma in gap between parallel plates | Industrial (semi etch) | Lower density than ICP. Standard physics-lab setup. |
| **2DEG (GaAs/AlGaAs heterostructure)** | 10¹¹-10¹² /cm² (sheet) | Solid-state sheet at substrate interface | Lab (semiconductor physics) | Cryo-required for high mobility. Density gate-tunable. ω_p in THz at typical densities — but at lower density (gate depletion), shifts to GHz. **High-precision tuning possible.** |
| **Photoionized neutral gas** | 10⁹-10¹³ /cm³ | Any gas-filled volume + UV/laser | Lab | Transient unless continuously pumped. Used in fundamental plasma research. |

**Recommendation for first hardware prototype: glass-plasma-glass cell (PDP heritage architecture).**

- Two glass sheets (borosilicate or fused silica, 200 μm) sandwich a 1 mm gas-filled gap.
- Electrodes patterned on the inner glass surfaces — Cr/Au or ITO, standard sputter-and-lithography.
- Gas fill: Ne-Xe mixture (PDP-standard) at ~500 Torr, or pure Ar for cleaner plasma physics.
- Drive: DC sustain + AC ignition pulse, ~100-300 V depending on cell geometry.
- Glass tan δ ≈ 10⁻⁴ at GHz → the containment is essentially invisible to the RF field.
- Optional: barrier-rib subdivisions for per-region density addressing (PDP-style).
- Plasma density tunable 10¹¹-10¹⁴ /cm³ via drive current, giving ω_p tunable 0.3-10 GHz. Spans the entire operating range of interest.
- Switching speed: μs for plasma on/off (PDP-standard data).
- Lab-prototype capex: $30-50K. MEMS-foundry custom chip: $3-10K per design iteration. Suppliers: Imaging Systems Technology (Toledo, OH), Eden Park Illumination (Champaign, IL), Micronit (NL), Stanford SNF, Cornell CNF.

**Backup options if PDP path is blocked (e.g., gas-handling complexity):**

- **VO₂ thin film** — solid-state, sputter-and-lithography on silicon/sapphire. Switches σ by 10⁴× thermally or electrically. Functionally equivalent to plasma switching for FDTD purposes. Suppliers: Teraview, Toptica, commercial THz modulator vendors.
- **Doped semiconductor (Si or Ge with controlled doping)** — solid-state Drude response in the mm-wave/microwave range. Density tunable by gate voltage. Standard CMOS process.
- **2DEG (GaAs/AlGaAs heterostructure)** — cryo-required for high mobility; density gate-tunable. Connects to `physics/thermal_scaling.md` cryo path.

**What you do NOT need:** a free-standing gas plasma "wall" without a container. The viable implementations all use solid containment (PDP glass, VO₂ substrate, semiconductor wafer). There is no need to "maintain" a plasma in free space.

**Implication for GWC architecture:** The shared-wall coupling node is implementable as a **glass-walled plasma cell** on the same fab line as the cell-layer primitives. The hardware story stays photolithographic and substrate-bound — same fab process as the 2D primitive_dim path in `architecture/01b_cell_layer_dimensional_axis.md`, plus the PDP-derived gas-fill and seal step. No vacuum chambers needed for operation (sealed cells are stable at sub-atmospheric Torr-range pressures indefinitely; PDP panels held vacuum/gas seal for 10+ years in consumer use). Optical access through the glass enables UV/laser auxiliary control of plasma density, separate from electrical drive. The plasma physics gives us the FDTD model; PDP manufacturing gives us the implementation path; both are mature.

## Production-precedent literature

For an audit trail when this becomes a patent/paper:

- **Plasma display panels:** Boeuf 2003 (J. Phys. D 36 R53, "Plasma display panels: physics, recent developments and key issues"); Slottow 1976 (original PDP design papers, Univ. Illinois); Pioneer/Panasonic technical archives.
- **Microplasma arrays:** Eden & Park 2005 (Plasma Sources Sci. Technol. 14 S22, "Microcavity plasma devices and arrays"); Iza et al. 2008 (Plasma Process. Polym. 5 322).
- **Reconfigurable plasma metasurfaces:** Sakai & Tachibana 2012 (Plasma Sources Sci. Technol. 21 013001, "Plasmas as metamaterials: a review"); Anderson et al. various (Drexel plasma antenna program).
- **Glass dielectric properties at microwave:** Pozar *Microwave Engineering* Appendix G; Krupka 2006 (Meas. Sci. Technol. 17 R55, "Frequency domain complex permittivity measurements at microwave frequencies").

## Cross-references

- Findings driver: `tests/test_jj_leakage_findings_2026-05-12.md`
- Sibling: `test_jj_wall_sigma_description.md` (static σ), `test_jj_wall_fss_description.md` (patterned PEC)
- Existing project threads: `project_plasma_phasing_geometric_nudging.md`, `project_framerate_resonance_chamber.md` (twin plasma tori device), `project_cipher_plasma_engineering.md` (laser + noble gas + shaped containment for materials work)
- Compiler interface: dynamic ω_p would become a new time-domain operator in the cluster IR (see Phase 3 + P4). May extend `COMPILER_INTERFACE.md` to 10 axes if plasma walls validate.
- Materials engineering: `unrelated_insights/` may want a VO₂ entry as the device-ready phase-change material for this path.
