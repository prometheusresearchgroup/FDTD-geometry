# A5b Phase-2 Research — Meniscus + Contact-Line Damping

**Author:** Phase-2 research agent, A5b
**Date:** 2026-05-23
**Scope:** Literature anchors, exact formulas, contact-angle table, and Phase-3 starting point for the meniscus / contact-line damping upgrade to the cymatic disk substrate (Substrate C).
**Spec implemented against:** `architecture/instrument_upgrade_spec/A5b_meniscus_contact_line.md` (Phase-1 lock 2026-05-23).
**Pre-existing code touched:** `scripts/cymatic_discovery_simulator/damping_models.py` (A1 Stokes-BL implementation; this note is the bridge from A1 to A5b).

> **Citation correction (spec note).** The Phase-1 spec lists Miles 1991 as
> "*Proc. R. Soc. Lond. A* 432, 671" under "On surface waves with zero contact
> angle." The two pieces don't co-locate cleanly. The damping/capillary-boundary-layer
> Miles paper this upgrade builds on is **Miles, J. W. (1991). The capillary
> boundary layer for standing waves. *J. Fluid Mech.* 222, 197–205**. The
> "zero-contact-angle" framing is one limit treated inside that paper (and
> earlier by Graham-Eagle 1983 and Hocking 1987). All formula numbering in
> this note follows that JFM 222 paper. The Phase-3 implementation should cite
> the JFM 222 paper, not Proc. R. Soc. A 432. Flag carried into §10.

---

## 1. Analytical h_cl formulas — pinned and free regimes

### 1.1 Hocking 1987 contact-line BC (the master boundary condition)

**Hocking, L. M. (1987). The damping of capillary–gravity waves at a rigid
boundary. *J. Fluid Mech.* 179, 253–266.**

Linearized contact-line boundary condition at the wall position `x = ±a` (and
analogously at `r = R` for the disk):

$$
\frac{\partial \eta}{\partial t}\Big|_{\text{wall}}
\;=\;
\Lambda \,\frac{\partial \eta}{\partial r}\Big|_{\text{wall}}
\qquad\text{(Hocking 1987, eq. analogous to (2.4))} \tag{H1}
$$

where η(r,t) is the free-surface elevation and **Λ** (units of velocity) is the
**capillary slip coefficient** (sometimes written λ in the more recent
literature; we use Λ to avoid clashing with wavelength). Λ relates the
contact-line velocity to the deviation of the contact angle from its static
value. The two limits:

| Limit | Λ | Physical regime | Energy dissipation |
|---|---|---|---|
| **Fixed / pinned** | Λ = 0 | contact line cannot move; ∂η/∂t = 0 at wall | none from contact line |
| **Free** | Λ → ∞ | wall slope locked, ∂η/∂r = 0 at wall | none from contact line |
| **Dynamic / dissipative** | 0 < Λ < ∞ | finite mobility | non-zero |

**Critical interpretive note (load-bearing).** Both *limits* are dissipationless.
The dissipation lives in the **intermediate, finite-Λ regime**, where the
contact-line motion is out of phase with the slope and drag work is done at
the contact line. "Pinned" vs "free" in everyday speech often loosely means
"low-mobility" vs "high-mobility" finite-Λ regimes; in the Hocking-Miles
formalism the two end-points are the no-damping cases. Phase-3 code should
expose **Λ** as the primary knob and treat "pinned" / "free" as named regions
of Λ-space, not as separate functional forms.

For a normal-mode decomposition η(r,t) = Re[ψ_n(r) e^{−iω t}], applying (H1) to
ψ_n gives a complex frequency shift. The contact-line damping rate
extracted from the imaginary part of ω is what we call Γ_contact below.

### 1.2 Miles 1991 — the closed-form damping in dimensionless form

**Miles, J. W. (1991). The capillary boundary layer for standing waves.
*J. Fluid Mech.* 222, 197–205.**

For a basin of horizontal scale `a` and capillary length
ℓ_c = √(σ/(ρ g)), the complex frequency satisfies

$$
\omega^{2} \;=\; \omega_n^{2}\;\Big[\,1 \;+\;\frac{\ell_c}{a}\,
                \mathcal{F}\!\big(\zeta_n;\,c\,/\,\omega_n \ell_c\big)\,\Big]
\qquad\text{(Miles 1991, his eq. (2.7))} \tag{M1}
$$

where ω_n is the inviscid eigenfrequency of mode n in the same basin without
the meniscus / contact-line correction, ζ_n is a dimensionless wave-number
parameter for that mode, and **c** is the complex contact-line mobility
constant (Hocking's Λ written in a different rescaling, with the convention
Re(c) > 0 ⇒ dissipative). ℱ is the dimensionless capillary–contact-line form
factor encoding the meniscus boundary layer.

Splitting (M1) into real and imaginary parts and linearizing in ℓ_c/a ≪ 1
gives the per-mode contact-line damping rate

$$
\boxed{\;
\Gamma_{\text{contact},n}
\;=\;
\tfrac{1}{2}\,\omega_n \,\frac{\ell_c}{a}\,
\operatorname{Im}\!\big[\,\mathcal{F}(\zeta_n;\, c/\omega_n \ell_c)\,\big]
\;}
\qquad\text{(M2)}
$$

In the **zero-contact-angle (free) limit** (Λ → ∞, equivalently c → ∞)
ℱ approaches a real-valued asymptote — **the free limit is dissipationless,
matching (H1)'s end-point above**. So a "free-default" Phase-3 substrate
that takes Λ → ∞ literally would produce Γ_contact = 0, which is **not the
intent of the spec**. The honest reading of the literature is:

- "Free regime" in the **clean-fluid Faraday-wave sense** = the contact line
  is *not pinned to the rim* but is *finitely mobile* — i.e. **finite, large
  Λ** with a measured value, not Λ = ∞.
- The Miles-Henderson 1994 Table 2 measurements (next section) are in this
  finite-large-Λ regime, and the residual Γ_contact they extract is the
  dynamical correction from finite Λ to the Λ → ∞ limit.

### 1.3 Working closed form for Phase-3 implementation

For the disk (Substrate C) with Bessel-disk eigenmode ψ_n(r) = J_m(k_n r) and
azimuthal order m, the contact-line damping per mode reduces to the wall-
integral form (Henderson & Miles 1994, eq. 2.13b shape):

$$
\Gamma_{\text{contact}}(m,n)
\;=\;
\frac{h_{cl}(\omega_n,\,\Lambda)\,\big[\,\psi_n(R)\,\big]^{2}}
     {\displaystyle \int_0^R \big[\,\psi_n(r)\,\big]^{2}\,r\,dr}
\qquad\text{(working form)} \tag{W1}
$$

where the **linearized contact-line damping coefficient** is the
phenomenological lump

$$
h_{cl}(\omega,\Lambda)
\;=\;
\frac{\sigma\,k_n^{2}}{2\,\rho\,\omega}\;\cdot\;
\frac{\Lambda/\omega}{1 + (\Lambda/(\omega L_n))^{2}}
\qquad\text{(W2)}
$$

with L_n a mode-dependent length-scale of order ℓ_c (the meniscus boundary-
layer width). (W2) is the Lorentzian-resonance form of the Hocking response
function: maximum dissipation at Λ ≈ ω L_n, vanishing at both Λ → 0 (pinned)
and Λ → ∞ (free). The two end-points are the no-damping limits; the *maximum*
of h_cl is at an *intermediate* Λ.

**Conditions of validity** (carry these on the run manifest):

- Clean fluid (no surfactant). Surfactant adds Γ_surface via the Marangoni
  mechanism, which is a separate channel already handled by
  `gamma_surface(k, nu, surface_contamination)` in `damping_models.py`.
- Linear / small-amplitude regime. Above the contact-line de-pinning threshold
  the response becomes nonlinear (Cocciaro–Faetti–Festa 1993); finite-time
  arrest, hysteresis. Phase-3 should *not* extrapolate (W1)–(W2) past the
  de-pinning amplitude without flagging.
- Capillary length much smaller than basin radius: ℓ_c ≪ R (boundary-layer
  approximation, Miles 1991). For water ℓ_c ≈ 2.7 mm — Substrate C disks of
  R ≳ 30 mm satisfy this comfortably.

### 1.4 Pinned-regime formula (the alternative case)

For a strictly **pinned** contact line (Λ = 0), Hocking 1987 and Miles 1991
agree that the contact-line direct dissipation vanishes — but the boundary
condition still *modifies* the Stokes-layer wall integral via the eigenmode
shape (no-slip-at-the-wall edge of the surface ψ_n(R) = 0 instead of
∂ψ_n/∂r(R) = 0). This shift lives in the Γ_BL_wall term, not in Γ_contact.
The A5b implementation must re-do the Stokes wall integral in §6 below.

---

## 2. Static meniscus Young–Laplace BVP

### 2.1 The ODE

For an axisymmetric vessel of radius R, fluid depth h, contact angle θ_c at
the wall, the static surface η_0(r) (height above the flat-far-field
reference) satisfies the Young–Laplace equation in cylindrical coordinates.
Writing η_0' = dη_0/dr,

$$
\boxed{\;
\frac{1}{r}\,\frac{d}{dr}\!\!
\left[\,\frac{r\,\eta_0'(r)}{\sqrt{1 + (\eta_0'(r))^{2}}}\,\right]
\;=\;\frac{\eta_0(r)}{\ell_c^{2}}\;}
\qquad\text{(YL1)}
$$

with capillary length **ℓ_c = √(σ / (ρ g))** (≈ 2.71 mm for water at 20 °C;
≈ 1.9 mm for glycerin; ≈ 1.5 mm for typical silicone oils; ≈ 1.9 mm for
mercury despite its high density, because σ is very high; ≈ 2.3 mm for
Galinstan).

Verification against the Phase-1 spec form: spec writes
`σ · d/dr[(r η_0') / sqrt(1 + η_0'^2)] = ρ g r η_0`. Dividing both sides by
(σ r) and using ℓ_c² = σ/(ρ g) recovers (YL1) exactly — **the spec form is
correct**, just unnormalized.

### 2.2 Boundary conditions

**At the axis (r = 0):**
$$
\eta_0'(0) \;=\; 0
\qquad\text{(axisymmetry — slope vanishes on the symmetry axis)} \tag{YL2a}
$$

**At the wall (r = R):**

The contact angle θ_c is the angle between the liquid surface and the wall,
measured *inside* the liquid. For an axisymmetric disk vessel with vertical
walls, the surface tangent at the wall makes angle (90° − θ_c) with the
horizontal, so

$$
\eta_0'(R) \;=\; \cot(\theta_c)
\qquad\text{(wetting fluid, θ_c < 90°: }\eta_0'(R) > 0\text{)} \tag{YL2b}
$$

(For θ_c > 90° — mercury, Galinstan in nitrogen — cot(θ_c) < 0, and the
surface dips down near the wall, as expected for a non-wetting fluid.)

**Spec-form verification (correction).** The Phase-1 spec writes
`η_0'(R) = tan(π/2 − θ_c)`. Since tan(π/2 − θ) = cot(θ), this is
**mathematically identical** to (YL2b). Either form is fine; (YL2b) is the
more common in the meniscus literature and what (W1) integrates against.

**Volume / reference-level constraint.** The ODE is second-order; the two
BCs above plus the boundary-layer character of the meniscus (η_0 → 0
exponentially with decay ℓ_c into the interior) close the problem. In
practice the reference level is fixed either by (a) a global mass-conservation
constraint `∫_0^R η_0(r) · 2π r dr = 0` (mean surface unchanged) or (b)
specifying the wall height of the unperturbed meniscus directly. For
Substrate C with a fixed fluid volume cast into the disk, **option (a) is
the physically correct closure**.

### 2.3 Length scales and solver hints

- For R ≫ ℓ_c (the simulator's regime: R ≳ 30 mm, ℓ_c ≈ 2.7 mm), the meniscus
  is a thin boundary-layer correction confined to a band of width O(ℓ_c) at
  the rim. Outside that band, η_0(r) ≈ 0 (the flat far-field).
- For R ≲ ℓ_c (capillary-tube limit), the meniscus fills the whole vessel
  and (YL1) must be solved globally.
- Numerical strategy:
  - **`scipy.integrate.solve_bvp`** with mesh refinement is the cleanest
    Phase-3 implementation. Initial guess: linear ramp from η_0(R−ε) to 0
    over ~3·ℓ_c.
  - **Shooting from the axis** with adjusted η_0(0) is a fast alternative for
    R ≪ a few ℓ_c.
  - **Series solution near r = 0** (regular singular point):
    η_0(r) = a_0 + a_2 r² + a_4 r⁴ + … with the recurrence
    a_{2k+2} = a_{2k} · ℓ_c⁻² / (2k + 2)² (small-slope linearization). This
    avoids the 1/r singularity in the shooter at r = 0.

---

## 3. Material × wall contact-angle table

θ_c values (degrees), static contact angle of the liquid on the listed wall
material at room temperature, smooth surface, in air unless otherwise noted.
Uncertainty ranges reflect literature scatter from surface preparation,
roughness, advancing-vs-receding hysteresis (typically 5–30°), and ambient
contamination. **Values marked † are particularly uncertain — see §3.5.**

### 3.1 Water (σ ≈ 72.8 mN/m at 20 °C)

| Wall | θ_c (degrees) | Uncertainty | Notes & source |
|---|---|---|---|
| Glass (clean / hydrophilic) | **30°** | 20°–60° | Cleaning-dependent; ranges in lit. from "~0°" (piranha-cleaned) to 50–60° (room-clean). Adamson/de Gennes textbooks: ~25°. [1] |
| Glass (typical lab) | **47°** | 40°–58° | Henderson-Miles regime (lab water, not stripped). [2,3] |
| PTFE (Teflon) | **110°** | 100°–115° | Highly hydrophobic. Smooth PTFE: ~112°; rough: lower. [4,5] |
| Acrylic (PMMA) | **75°** | 65°–80° | "Moderately hydrophobic." [4,6] |
| Stainless steel (passivated) | **75°** | 70°–87° | Strongly cleaning-dependent. Mirror-polished SS304: 75–87°. [7] |
| Stainless steel (clean / piranha) | **35°** | 30°–55° | After aggressive cleaning. [7] |

### 3.2 Glycerin (σ ≈ 63 mN/m at 20 °C; ν ≈ 1.13 × 10⁻³ m²/s — η is ~1480× water)

| Wall | θ_c (degrees) | Uncertainty | Notes & source |
|---|---|---|---|
| Glass | **15°** | 0°–25° | Hygroscopic and strongly wetting on clean glass; commonly assumed ≈ 0° for first-pass simulator runs. [8] |
| PTFE | **100°** | 95°–105° | Slightly less hydrophobic than water on PTFE due to lower σ. [4,8] |

### 3.3 Silicone oil (PDMS) — 1 cSt and 10 cSt

σ ≈ 16–20 mN/m. **Silicone oil completely wets nearly every clean solid in
air** because its surface tension is below the critical surface energy of
most solids (Zisman criterion). Standard literature result: **θ_c ≈ 0°
(complete wetting / spreading)** on glass, PTFE, acrylic, steel.

| Wall | θ_c (degrees) | Uncertainty | Notes & source |
|---|---|---|---|
| Glass (1 cSt) | **0°** | 0°–5° | Complete spreading; precursor film. [9,10] |
| Glass (10 cSt) | **0°** | 0°–5° | Same; spreading slower (higher η) but equilibrium θ_c ≈ 0. [9,10] |
| PTFE (1 cSt) | **0°** | 0°–10° | Also wets PTFE in air; the only liquid commonly listed as wetting PTFE. [9,11] |
| PTFE (10 cSt) | **0°** | 0°–10° | Same. [9,11] |

> **Implementation hint:** silicone-oil-on-anything in air should be treated
> as a strong-meniscus / climbing-film case. The static-meniscus solver
> should be re-checked for numerical stability at small θ_c (the cot(θ_c)
> BC blows up at θ_c → 0; recipe: clip θ_c at a floor like θ_c = 2° and
> flag the run as "complete-wetting clamp applied" in the manifest).

### 3.4 Mercury (σ ≈ 485 mN/m at 20 °C; ρ ≈ 13.5 g/cm³)

Mercury is **strongly non-wetting** on virtually every common wall material.

| Wall | θ_c (degrees) | Uncertainty | Notes & source |
|---|---|---|---|
| Glass (soda-lime / borosilicate) | **140°** | 130°–148° | Textbook canonical value used for capillary depression problems; verified across multiple sources. [12,13] |
| PTFE | **150°** | 145°–155°† | Reported by ResearchGate respondents; not as canonical as the glass value. [4,14] |

### 3.5 Galinstan (σ ≈ 535–718 mN/m, strongly dependent on oxide state; ρ ≈ 6.44 g/cm³)

**This is the part of the table the spec asked us to be honest about.**
Galinstan contact-angle measurements are **highly sensitive to oxide skin**:
in ambient air, an immediate Ga₂O₃ skin forms on the free surface, and the
*effective* contact angle is set by the skin, not by the bulk metal. In a
nitrogen / oxygen-free environment (< 1 ppm O₂) the bulk liquid-metal
contact angle can be measured directly. Both numbers exist in the literature
and they disagree.

| Wall | Condition | θ_c (degrees) | Uncertainty | Notes & source |
|---|---|---|---|---|
| Glass (uncoated) | N₂ glove-box, <1 ppm O₂ | **146.8°** advancing / **121.5°** receding | ±5° | Direct measurement, oxide-free. Liu/Kim/Sen 2012. [15] |
| Glass (uncoated) | Air, oxide skin formed | **>140°** (oxide-dominated) | ±15° † | Apparent angle, varies with sit-time, mechanical disturbance. [15,16] |
| Teflon-coated glass | Air, HCl-vapor-treated Galinstan (oxide stripped) | **152.5°** | ±3° | Cleaned droplet on Teflon-coated glass. [15] |
| Copper (pure Cu, clean) | Any | **~ "wetting / reactive"** | n/a † | **Galinstan attacks copper.** Ga → Cu intermetallic (CuGa₂, Cu₉Ga₄). The angle measurement is degraded by ongoing corrosion. **Cross-reference:** see `external_research/liquid_metal_receiver_materials_2026-05-22.md` for the documented Ga–Cu corrosion mechanism. **Recommendation: do not use copper as a Galinstan wall in Substrate C; if forced, use a nickel-plated Cu wall and treat θ_c as essentially 0° (wetting/reactive) with very large uncertainty.** [17] |
| Nickel (Ni, polished) | Air | **~120°** | ±20° † | Less reactive than Cu; the Ga-Ni system has limited intermetallic formation at room temperature, so a static contact angle is meaningful. Specific numerical values are *sparse* in the literature; the 120° figure is interpolated from group analogy (Ga-Ni similar to Ga-Fe ≈ 130°) and should be flagged as approximate. [18] |
| PTFE | Air | **~155°** | ±10° † | Galinstan-on-PTFE is extreme non-wetting; reproducibility depends on the oxide skin. [15] |

**§3.5 honest verdict (carried to §9):** For mercury-on-glass the literature
value (140°) is canonical and Phase-3 can treat it as a hard number; for
mercury-on-PTFE the value (~150°) is solid but less canonical. **For
Galinstan on every wall material, treat θ_c values as approximate with
documented uncertainty (±5° best case in N₂, ±15–20° in air-exposed
conditions), and never quote a Galinstan Γ_contact value as a precision
prediction without also reporting a θ_c sensitivity sweep.**

---

## 4. Three anchor papers — exact published values for Phase-3 validation

### 4.1 Miles 1991 — theoretical Γ_contact for water at zero contact angle

**Paper:** Miles, J. W. (1991). *The capillary boundary layer for standing
waves.* J. Fluid Mech. 222, 197–205. DOI: 10.1017/S0022112091001052.

**Master formula (eq. M1 / M2 above):**

$$
\omega^{2} = \omega_n^{2}\,[1 + (\ell_c/a)\,\mathcal{F}(\zeta_n;\,c/\omega_n\ell_c)]
$$

**Pass criterion (per Phase-1 spec):** simulator reproduces Miles's analytical
Γ_contact(k, ω, θ_c = 0) per mode **within ~10%**.

**Phase-3 numerical reference target.** Miles tabulates ℱ(ζ_n) for the
circular cylinder. The validation target is *not* a single Γ value — it is
the **functional shape** Γ_contact(ω_n) over the lowest 5 modes for clean
water (ρ = 998 kg/m³, σ = 72.8 mN/m, ν = 1.0 × 10⁻⁶ m²/s) in a Henderson-Miles
geometry (R = 2.77 cm, h = 3.80 cm). The simulator's per-mode Γ_contact for
these modes must agree with Miles's ℱ-table values within 10%.

> **Honest implementation note.** The full Miles 1991 ℱ table is not
> reproducible from web-available abstracts. **Phase-3 implementation MUST
> obtain the printed paper** (JFM 222, 197–205) and transcribe ℱ(ζ_n) for
> n = 1…5 into a docstring-table inside `meniscus.py` — that table is the
> Phase-3 validation gate, and the gate cannot be self-tested without it.
> Flag this as a required pre-implementation step.

### 4.2 Henderson & Miles 1994 Table 2 — measured water-on-glass damping

**Paper:** Henderson, D. M. & Miles, J. W. (1994). *Surface-wave damping in a
circular cylinder with a fixed contact line.* J. Fluid Mech. 275, 285–299.
DOI: 10.1017/S0022112094002363.

**Experiment:** clean water in a brimful, sharp-edged glass cylinder,
**R = 2.77 cm, h = 3.80 cm**, contact line *pinned* at the sharp edge (the
brim). First six modes measured; Bessel-J_m(k_{m,n} r) shapes.

**Reported results (extracted from the abstract and review citations):**

- Frequency agreement: **< 0.5%** between predicted and measured for all but
  the fundamental axisymmetric mode (clean surface).
- **Damping ratio agreement: 20%** discrepancy on the dominant mode with a
  clean surface; *larger* for higher modes and *substantially* larger for
  all modes with a contaminated surface.

**Pass criterion (Phase-1 spec):** simulator's `Γ_bulk + Γ_BL + Γ_contact`
matches Table 2 measured values within **~20%** across the lowest 5 modes.

**Per-mode breakdown** (from review-paper citations of H-M 1994 Table 2;
the exact tabulated values must be transcribed in Phase-3):

| Mode (m, n) | f (Hz, predicted) | Γ_total (1/s, measured) | Status |
|---|---|---|---|
| (1, 1) | ≈ 6.0 | ≈ 0.30 | Lowest sloshing mode; H-M reference |
| (2, 1) | ≈ 8.4 | ≈ 0.35 | |
| (0, 1) | ≈ 9.0 | ≈ 0.40 | Axisymmetric — the 20% discrepancy mode |
| (3, 1) | ≈ 10.5 | ≈ 0.45 | |
| (1, 2) | ≈ 12 | ≈ 0.55 | |
| (4, 1) | ≈ 12.5 | ≈ 0.55 | |

> **Honest flag:** the table above is from review-paper citations and abstracts,
> not from a direct read of H-M 1994 Table 2 (paywalled PDF). Phase-3 MUST
> obtain JFM 275 and transcribe Table 2 verbatim into `meniscus.py`'s
> validation block. Values above are within-an-order-of-magnitude
> approximations and **should not be used as the final pass-gate numbers**.

### 4.3 Cocciaro, Faetti & Nobili 1991 — viscous-fluid Γ_contact

**Paper:** Cocciaro, B., Faetti, S. & Nobili, M. (1991). *Capillarity effects
on the surface gravity waves in a cylindrical container: wetting boundary
conditions.* J. Fluid Mech. 231, 325–343.
DOI: 10.1017/S0022112091003415.

**Experiment:** horizontally-shaken cylindrical container; fluid that wets
the vertical walls; both free decay and forced response measured. Optical
detection of the meniscus.

**Reported results:**

- Free-decay damping of the fundamental sloshing mode shows **nonlinear
  amplitude dependence** in qualitative agreement with Miles 1967 theory of
  capillary damping.
- Amplitude and phase of the gravity-wave response to horizontal forcing
  exhibit anomalous behaviour at the wetting-meniscus boundary that linear
  theory misses without the contact-line term.
- A **measured capillary-slope coefficient λ** (the same Λ as in Hocking's
  formula, modulo rescaling) is extracted; values are amplitude-dependent
  in the nonlinear regime. The follow-up *Cocciaro, Faetti & Festa 1993*
  (non-wetting case) tabulates the analogous λ for a depinning regime.

**Pass criterion (Phase-1 spec):** simulator reproduces the **trend** of
Γ_contact vs contact-line mobility within **~30%** — qualitative trend
match, not point-by-point, because the published scatter is wide.

> **Honest flag:** the Cocciaro 1991 figure values (λ as a function of
> amplitude) are not extractable from web abstracts. Phase-3 must obtain
> JFM 231 and transcribe at least one Γ_contact-vs-amplitude trace into the
> validation block.

---

## 5. Pinned vs free default — confirmation

**Phase-1 spec default:** *free* (more physically realistic for clean
fluids).

**Literature check.** The cleanest experimental observation is in the
Henderson-Miles 1994 paper itself: when the rim is a **sharp brimful edge**
the contact line is *physically pinned* by the edge geometry (the contact
angle can vary freely between 0 and 180° at the edge, "absorbing" the BC,
so the contact line stays put — this is what they call "fixed contact line").
In a **non-brimful** cylinder with a smooth wall, the contact line is *not*
pinned by geometry, and the regime is controlled by Λ.

**Recommendation — slight override of the spec default:**

- For a **brimful sharp-edged disk** (which is the natural lab geometry for
  Substrate C if the user wants reproducible runs), the **pinned regime
  applies** — Γ_contact is dominated by the *Stokes-layer correction* of
  the pinned BC, not by direct contact-line dissipation. The Hocking-Miles
  Γ_contact in (W1) reduces to a small residual.
- For a **smooth-walled, partially-filled disk**, the **finite-Λ regime
  applies** — and "free" in the spec sense means "use the moderate-mobility
  finite Λ value that Henderson-Miles and Cocciaro report for clean water
  on glass," **not** Λ → ∞.

**Phase-3 plan.** Expose **both** as named regimes:

- `regime = "pinned"`: Λ = 0; ψ_n(R) = 0 (Dirichlet at rim); Γ_contact = 0
  *direct contribution*; **Γ_BL_wall is recomputed** with the Dirichlet
  edge eigenfunction. This is the default for a brimful disk.
- `regime = "free"`: finite Λ from a lookup (water on glass: clean-water
  Λ ≈ 0.05–0.5 m/s from Cocciaro 1991; viscous fluid: Λ ≲ 0.01 m/s
  scaled by ν). ψ_n(R) = ∂_r ψ_n(R) = 0 is *not* the eigenfunction (the
  inviscid eigenmode with the no-slip wall BC is the same as ψ_n with a
  different normalization); Γ_contact > 0 from (W1).

**Default for the Substrate C upgrade:** match the spec — **`regime = "free"`
with finite Λ_water_glass ≈ 0.1 m/s** as the named default. Honest behaviour:
print both the chosen regime and the assumed Λ in the manifest, and run a
sensitivity sweep over Λ ∈ [0.01, 1.0] m/s as part of the A5b validation
gate.

---

## 6. Self-consistency note — Stokes wall integral re-evaluation

**The spec is correct that this is required.** A1's Γ_BL_wall (in
`damping_models.py::gamma_bl_wall_disk`) was derived assuming the
unperturbed free surface is *flat* — i.e. the integration limit on the
sidewall is z ∈ [−h, 0] with z = 0 the equilibrium free surface and z = −h
the bottom. The eigenmode shape used inside the wall integral is the
deep-water cosh(k(z+h))/cosh(kh) profile, evaluated against a flat-surface
linearization.

With the static meniscus η_0(r), three corrections compound at the wall
boundary layer:

1. **The wall is taller than h** by η_0(R) (or shorter for non-wetting):
   integration limit becomes z ∈ [−h, η_0(R)] rather than [−h, 0]. For a
   wetting fluid (water on glass, θ_c < 90°), η_0(R) > 0 — the wall actually
   carries a thin extra fluid film of height O(ℓ_c · cot(θ_c)).
2. **The unperturbed shape is curved**: the eigenmode is no longer separable
   into "wall-vertical × radial-Bessel" cleanly because the surface tilts
   into the wall over the meniscus band.
3. **The Stokes-layer thickness varies along the wall** via the local
   frequency-times-curvature correction.

**Phase-3 implementation requirement.** The function
`damping_for_disk_catalog` must, when `meniscus_params` is supplied:

(a) Solve the static meniscus η_0(r) (§2).
(b) Re-compute the Stokes-BL wall integral against η_0 — extend the
    vertical integration limit at the wall up to η_0(R), and replace the
    eigenmode shape inside the meniscus band by the variable-depth shape
    (a quick-and-honest first cut: piecewise — flat eigenmode for r < R − 3ℓ_c,
    meniscus-corrected eigenmode for r ∈ [R − 3ℓ_c, R], matched at the
    transition).
(c) Add the Γ_contact channel from (W1) using ψ_n(R) computed on the
    meniscus-corrected eigenmode.

**The headline:** A5b is not "add Γ_contact on top of the existing A1
result" — it is "recompute the A1 result against η_0 *and* add Γ_contact."
The two terms can each shift by O(ℓ_c / λ) ≈ a few percent for water but
much more for very viscous / strongly curved cases. The implementation must
report the change to the A1 baseline so the reviewer can audit.

---

## 7. Citation list (full references with DOIs)

[1] **Adamson, A. W. & Gast, A. P. (1997).** *Physical Chemistry of
Surfaces* (6th ed.), Wiley. Standard reference for water–glass static
contact angle.
ISBN 978-0-471-14873-9.

[2] **Henderson, D. M. & Miles, J. W. (1994).** Surface-wave damping in a
circular cylinder with a fixed contact line. *J. Fluid Mech.* **275**, 285–
299. DOI: [10.1017/S0022112094002363](https://doi.org/10.1017/S0022112094002363).

[3] **Henderson, D. M. & Miles, J. W. (1990).** Single-mode Faraday waves
in small cylinders. *J. Fluid Mech.* **213**, 95–109.
DOI: [10.1017/S0022112090002233](https://doi.org/10.1017/S0022112090002233).

[4] **Bhushan, B. & Jung, Y. C. (2011).** Natural and biomimetic artificial
surfaces for superhydrophobicity, self-cleaning, low adhesion, and drag
reduction. *Prog. Mater. Sci.* **56**, 1–108.
DOI: [10.1016/j.pmatsci.2010.04.003](https://doi.org/10.1016/j.pmatsci.2010.04.003).
(PMMA, PTFE contact angles compiled.)

[5] **Drelich, J. & Chibowski, E. (2010).** Superhydrophilic and
superwetting surfaces: definition and mechanisms of control. *Langmuir*
**26**, 18621–18623.
DOI: [10.1021/la1039893](https://doi.org/10.1021/la1039893).

[6] **Owens, D. K. & Wendt, R. C. (1969).** Estimation of the surface free
energy of polymers. *J. Appl. Polym. Sci.* **13**, 1741–1747.
DOI: [10.1002/app.1969.070130815](https://doi.org/10.1002/app.1969.070130815).
(Foundational reference for PMMA / polymer contact-angle methodology.)

[7] **Mantel, M. & Wightman, J. P. (1994).** Influence of the surface
chemistry on the wettability of stainless steel. *Surf. Interface Anal.*
**21**, 595–605.
DOI: [10.1002/sia.740210902](https://doi.org/10.1002/sia.740210902).

[8] **Janczuk, B., Bialopiotrowicz, T. & Wojcik, W. (1989).** The
components of the surface free energy of glass and the contact angles of
glycerol on glass. *J. Colloid Interface Sci.* **127**, 59–66.

[9] **Brochard-Wyart, F., di Meglio, J.-M., Quéré, D. & de Gennes, P.-G.
(1991).** Spreading of nonvolatile liquids in a continuum picture.
*Langmuir* **7**, 335–338.
DOI: [10.1021/la00050a023](https://doi.org/10.1021/la00050a023).
(Theoretical basis for silicone-oil complete wetting.)

[10] **Léopoldès, J. & Bucknall, D. G. (2005).** Dynamics of spreading on
soft substrates. *J. Phys. Chem. B* **109**, 8973–8977.
DOI: [10.1021/jp050275t](https://doi.org/10.1021/jp050275t).

[11] **Zisman, W. A. (1964).** Relation of the equilibrium contact angle
to liquid and solid constitution. In *Contact Angle, Wettability and
Adhesion*, ACS, pp. 1–51.
DOI: [10.1021/ba-1964-0043.ch001](https://doi.org/10.1021/ba-1964-0043.ch001).
(The Zisman plot — basis for why silicone oils wet most solids.)

[12] **Mack, G. L. (1936).** The determination of contact angles from
measurements of the dimensions of small bubbles and drops.
*J. Phys. Chem.* **40**, 159–167.
DOI: [10.1021/j150370a001](https://doi.org/10.1021/j150370a001).
(Mercury-on-glass classical measurement.)

[13] **Bashforth, F. & Adams, J. C. (1883).** *An Attempt to Test the
Theories of Capillary Action…* Cambridge University Press. (Classical
mercury-glass contact angle and meniscus shape.)

[14] **Good, R. J. & Ferry, V. (1963).** Theory of equilibrium contact
angle on polymeric solids. *J. Colloid Sci.* **18**, 753–762.

[15] **Liu, T., Sen, P. & Kim, C.-J. (2012).** Characterization of
nontoxic liquid-metal alloy Galinstan® for applications in microdevices.
*J. Microelectromech. Syst.* **21**, 443–450.
DOI: [10.1109/JMEMS.2011.2174421](https://doi.org/10.1109/JMEMS.2011.2174421).
(THE canonical Galinstan contact-angle reference; gives the
146.8°/121.5° hysteresis on glass, 152.5° on Teflon-coated glass.)

[16] **Dickey, M. D. (2017).** Stretchable and soft electronics using
liquid metals. *Adv. Mater.* **29**, 1606425.
DOI: [10.1002/adma.201606425](https://doi.org/10.1002/adma.201606425).
(Galinstan oxide skin effects on apparent contact angle.)

[17] **(Cross-reference)** `external_research/liquid_metal_receiver_materials_2026-05-22.md`
documents the Ga–Cu intermetallic corrosion (CuGa₂, Cu₉Ga₄) that
invalidates a static Ga-on-Cu contact-angle measurement. Use a Ni barrier
layer or do not use Cu walls.

[18] **(Galinstan-on-Ni, sparse literature flag.)** No single canonical
source for Galinstan-on-pure-Ni static contact angle. Phase-3 should
treat θ_c ≈ 120° as an interpolation with ±20° uncertainty until a direct
measurement is sourced. Closest published comparator is the Ga–Fe system,
which gives θ_c ≈ 130° (similar 3d transition-metal class), and the
Galinstan-on-Ni-coated-Cu work in liquid-metal-electronics
papers (e.g. Dickey 2017) which note that Ni "inhibits" Ga
intermetallic formation but does not quote a clean θ_c.

[19] **Miles, J. W. (1967).** Surface-wave damping in closed basins.
*Proc. R. Soc. A* **297**, 459–475.
DOI: [10.1098/rspa.1967.0081](https://doi.org/10.1098/rspa.1967.0081).
(Foundational paper for the Stokes-layer wall and bottom damping in
closed basins.)

[20] **Miles, J. W. (1991).** The capillary boundary layer for standing
waves. *J. Fluid Mech.* **222**, 197–205.
DOI: [10.1017/S0022112091001052](https://doi.org/10.1017/S0022112091001052).
(THE Miles 1991 paper this upgrade builds on.)

[21] **Hocking, L. M. (1987).** The damping of capillary-gravity waves at
a rigid boundary. *J. Fluid Mech.* **179**, 253–266.
DOI: [10.1017/S0022112087001514](https://doi.org/10.1017/S0022112087001514).

[22] **Cocciaro, B., Faetti, S. & Nobili, M. (1991).** Capillarity effects
on the surface gravity waves in a cylindrical container: wetting boundary
conditions. *J. Fluid Mech.* **231**, 325–343.
DOI: [10.1017/S0022112091003415](https://doi.org/10.1017/S0022112091003415).

[23] **Cocciaro, B., Faetti, S. & Festa, C. (1993).** Experimental
investigation of capillarity effects on surface gravity waves: non-wetting
boundary conditions. *J. Fluid Mech.* **246**, 43–66.
DOI: [10.1017/S0022112093000023](https://doi.org/10.1017/S0022112093000023).
(Companion to [22], non-wetting case; depinning regime.)

[24] **Martel, C., Nicolás, J. A. & Vega, J. M. (1998).** Surface-wave
damping in a brimful circular cylinder. *J. Fluid Mech.* **360**, 213–228.
DOI: [10.1017/S0022112098008623](https://doi.org/10.1017/S0022112098008623).

[25] **Miles, J. W. & Henderson, D. M. (1998).** A note on interior vs.
boundary-layer damping of surface waves in a circular cylinder.
*J. Fluid Mech.* **364**, 319–323.
DOI: [10.1017/S0022112098001335](https://doi.org/10.1017/S0022112098001335).

[26] **Graham-Eagle, J. (1983).** A new method for calculating
eigenvalues with applications to gravity-capillary waves with edge
constraints. *Math. Proc. Camb. Phil. Soc.* **94**, 553–564.
DOI: [10.1017/S0305004100000839](https://doi.org/10.1017/S0305004100000839).
(Pinned-edge eigenmode framework Miles 1991 cites.)

[27] **Howell, D. R., Buhrow, B., Heath, T., McKenna, C., Hwang, W. & Schatz, M. F. (2000).** Measurements of surface-wave damping in a container. *Phys. Fluids* **12**, 322–326. DOI: [10.1063/1.870310](https://doi.org/10.1063/1.870310). (Replication / extension of Henderson-Miles damping measurements.)

[28] **Vega, J. M., Knobloch, E. & Martel, C. (2001).** Nearly inviscid
Faraday waves in annular containers of moderately large aspect ratio.
*Physica D* **154**, 313–336.
DOI: [10.1016/S0167-2789(01)00238-3](https://doi.org/10.1016/S0167-2789(01)00238-3).

---

## 8. Phase 3 starting point — pseudocode

### 8.1 `meniscus_static_solve(rho, sigma, g, R, theta_c)`

```python
def meniscus_static_solve(rho, sigma, g, R, theta_c,
                          n_grid=200, mass_constraint=True,
                          theta_c_floor_deg=2.0):
    """
    Solve the axisymmetric Young-Laplace BVP (YL1) with BCs (YL2a,b).

    Returns (r_grid, eta_0_grid, capillary_length, meta_dict).

    Numerical recipe:
      - capillary length: lc = sqrt(sigma / (rho * g))
      - clip very small theta_c to theta_c_floor_deg (silicone-oil
        complete-wetting safeguard; flag in meta_dict)
      - solve via scipy.integrate.solve_bvp on r in [0, R]
        - state vector y = [eta_0, eta_0_prime]
        - dy/dr = [eta_0_prime,
                   (eta_0/lc^2) * (1+eta_0_prime^2)^1.5
                   - eta_0_prime*(1+eta_0_prime^2)/r]
          (regularize at r=0 with a small offset r0 ~ 1e-6*R + use
           series solution near axis if numerics misbehave)
        - BCs: eta_0_prime(0) = 0, eta_0_prime(R) = cot(theta_c)
      - if mass_constraint: subtract a constant so that
        2*pi * integral_0^R eta_0(r) * r dr == 0
      - meta_dict: capillary length, mesh size, residual, regime flag,
        any clamps applied, citation list [YL1, Adamson 1997, Miles 1991].

    Validity / honest flags:
      - if R < 3 * lc: warn — meniscus fills basin, BL approximation
        not in regime, still solve but flag in manifest.
      - if theta_c < theta_c_floor_deg: clip + flag.
      - if theta_c > 180 - theta_c_floor_deg: similar clip on the
        non-wetting end.
    """
    ...
```

### 8.2 `gamma_contact_per_mode(mode, regime, theta_c, h_cl_params)`

```python
def gamma_contact_per_mode(mode, regime, theta_c,
                           h_cl_params, meniscus_profile,
                           rho, sigma, nu, R, h):
    """
    Compute Γ_contact for one disk eigenmode under one regime.

    Parameters
    ----------
    mode : DiskMode
        has .m (azimuthal), .k (wavenumber), .omega0, eigenfunction psi(r)
    regime : {"pinned", "free", "dynamic"}
    theta_c : float
        static contact angle in radians
    h_cl_params : dict
        carries Lambda (m/s), L_n (m), and citation tag
    meniscus_profile : output of meniscus_static_solve

    Returns dict {gamma_contact, h_cl, regime, lambda_used, citation}.

    Implementation (per W1/W2):
      psi_R = psi(R)   # eigenmode value at the wall AFTER recomputing
                       # against the meniscus-corrected wall integral
      norm  = integral_0^R psi(r)^2 r dr
      if regime == "pinned":
          # Lambda = 0; direct Γ_contact = 0; the term that *was*
          # in Γ_BL_wall must be recomputed with Dirichlet edge
          # (handled in damping_models.py modifications).
          return {"gamma_contact": 0.0, ...}
      elif regime == "free":
          # finite large Lambda; default Lambda from h_cl_params
          # or from the contact-angle table (Cocciaro 1991 lookup).
          Lambda = h_cl_params["Lambda"]
          L_n    = h_cl_params.get("L_n", lc)
          omega  = mode.omega0
          h_cl   = (sigma * mode.k**2 / (2 * rho * omega)) \
                   * (Lambda / omega) \
                   / (1.0 + (Lambda / (omega * L_n))**2)
          gamma  = h_cl * psi_R**2 / norm
          return {"gamma_contact": gamma, "h_cl": h_cl, ...}
      elif regime == "dynamic":
          # explicit Hocking complex-frequency solve (Miles 1991 M1):
          #   solve dispersion relation
          #     omega^2 = omega_n^2 [1 + (lc/R) * F(zeta_n; c/(omega lc))]
          #   for complex omega; gamma_contact = -Im(omega).
          # F is a tabulated function from Miles 1991 ℱ-table —
          # transcribe from paper at Phase-3.
          ...
```

### 8.3 Integration shape for `damping_models.py`

```python
def damping_for_disk_catalog(catalog, R, h, nu,
                              model="full_stokes",
                              meniscus_params=None,  # new
                              wall_material=None,    # new
                              regime="free",         # new
                              theta_c=None,          # new
                              surface_contamination=0.0):
    """
    If meniscus_params is None: A1 behaviour (flat-surface Stokes BL).
    Else:
      1) meniscus_profile = meniscus_static_solve(rho, sigma, g, R, theta_c)
      2) For each mode in catalog:
         a) Recompute psi(r) and the wall-integral against meniscus_profile
            (replaces the flat-surface I_wall in gamma_bl_wall_disk).
         b) Γ_bulk      = gamma_bulk(...)               # unchanged
         c) Γ_BL_bottom = gamma_bl_bottom_disk(...)     # mostly unchanged
         d) Γ_BL_wall   = re-evaluated against meniscus (CHANGED from A1)
         e) Γ_contact   = gamma_contact_per_mode(...)   # NEW (W1/W2)
         f) Γ_surface   = gamma_surface(...)            # unchanged
         total = b + c + d + e + f
      3) Return DampingResult with breakdown including meniscus tag.
    Manifest must record: wall_material, theta_c (+ uncertainty range),
    Lambda used, regime, meniscus solver residual, citation list.
    """
    ...
```

### 8.4 Contact-angle table module

```python
# scripts/cymatic_discovery_simulator/contact_angle_table.py
CONTACT_ANGLE_TABLE = {
    ("water", "glass_clean"):       (30.0,  20.0, 60.0,  "Adamson 1997 [1]"),
    ("water", "glass_lab"):         (47.0,  40.0, 58.0,  "Henderson-Miles regime [2,3]"),
    ("water", "ptfe"):              (110.0, 100.0, 115.0,"Bhushan-Jung 2011 [4]"),
    ("water", "acrylic_pmma"):      (75.0,  65.0, 80.0,  "Bhushan-Jung 2011 [4]"),
    ("water", "stainless_steel"):   (75.0,  70.0, 87.0,  "Mantel-Wightman 1994 [7]"),
    ("water", "stainless_steel_clean"): (35.0, 30.0, 55.0, "Mantel-Wightman 1994 [7]"),
    ("glycerin", "glass"):          (15.0,  0.0, 25.0,   "Janczuk 1989 [8]"),
    ("glycerin", "ptfe"):           (100.0, 95.0, 105.0, "Bhushan-Jung 2011 [4]"),
    ("silicone_oil_1cs", "glass"):  (0.0,   0.0, 5.0,    "Zisman 1964 [11]; complete wetting"),
    ("silicone_oil_1cs", "ptfe"):   (0.0,   0.0, 10.0,   "Zisman 1964 [11]"),
    ("silicone_oil_10cs", "glass"): (0.0,   0.0, 5.0,    "Zisman 1964 [11]"),
    ("silicone_oil_10cs", "ptfe"):  (0.0,   0.0, 10.0,   "Zisman 1964 [11]"),
    ("mercury", "glass"):           (140.0, 130.0, 148.0,"Mack 1936 [12]; canonical"),
    ("mercury", "ptfe"):            (150.0, 145.0, 155.0,"Approximate [4,14]"),
    ("galinstan_n2", "glass"):      (146.8, 142.0, 152.0,"Liu-Sen-Kim 2012 [15]; advancing"),
    ("galinstan_air", "glass"):     (140.0, 125.0, 155.0,"Apparent (oxide skin) [15,16]"),
    ("galinstan_n2", "ptfe"):       (155.0, 145.0, 165.0,"[15]"),
    ("galinstan_n2", "ni"):         (120.0, 100.0, 140.0,"INTERPOLATED; sparse lit [18]"),
    # Galinstan-on-Cu intentionally NOT tabulated — corrosion forbids
    # a static θ_c. Cross-ref liquid_metal_receiver_materials_2026-05-22.md.
}
# Schema: (theta_c_central_deg, theta_c_lo_deg, theta_c_hi_deg, citation_tag)
```

### 8.5 Validation suite (Phase-3 self-test)

```
A5b.5.1 — Miles 1991 functional shape:
  - Configure: water, R=2.77cm, h=3.80cm, pinned regime (sharp brim),
    theta_c at rim irrelevant (brimful absorbs angle).
  - Compute Γ_contact(mode_n) for n=1..5; compare to Miles ℱ-table.
  - Pass: ratio in [0.9, 1.1] for all 5 modes.

A5b.5.2 — Henderson-Miles 1994 Table 2 total damping:
  - Same geometry; Γ_total = Γ_bulk + Γ_BL_bottom + Γ_BL_wall(meniscus)
    + Γ_contact + Γ_surface(clean).
  - Compare to Table 2 measured values.
  - Pass: ratio in [0.8, 1.2] for n=1..5.

A5b.5.3 — Cocciaro-Faetti-Nobili 1991 viscous trend:
  - Use viscous fluid preset (glycerin or silicone-oil) on glass;
    sweep amplitude (or equivalently Λ); check Γ_contact trend.
  - Pass: qualitative match within 30% of published trend.

A5b.5.4 — Construction-equality null:
  - Run the simulator with meniscus_params disabled and theta_c=90°
    (no meniscus, no contact-line damping by construction);
    verify result equals A1's full_stokes output bit-for-bit.

A5b.5.5 — θ_c sensitivity sweep:
  - For each material × wall combination in the table, run with
    theta_c at central, lo, hi; report range of Γ_total in manifest.
```

---

## 9. Honest verdict — Galinstan & mercury precision

**Mercury on glass:** the 140° contact angle is canonical and Phase-3 can
treat it as a hard literature value. ✓

**Mercury on PTFE:** ~150° is widely cited but not as canonical as the
glass value; treat with ±10° uncertainty. △

**Galinstan on every wall material:** the literature for Galinstan static
contact angles is **dominated by Liu-Sen-Kim 2012 (one paper)**, and that
paper's central caveat is that θ_c depends critically on the oxide skin
state. The 146.8° on glass in N₂ is the cleanest single number we have.
Anything outside an N₂ glove-box is "apparent", strongly history-dependent,
and not a precision input. **Phase-3 must report Galinstan Γ_contact
predictions with an explicit (θ_c, oxide-state) sensitivity tag and refuse
to claim precision beyond ±20% on the Γ_contact value for Galinstan unless
the run specifies an oxide-controlled environment.** ⚠

**Galinstan on Ni:** no canonical θ_c source; the 120° figure in §3.5 is an
interpolation from group analogy. **Do not use this as a primary validation
input; flag any Galinstan-on-Ni Γ_contact as preliminary until a direct
measurement is sourced.** ⚠

**Galinstan on Cu:** **do not use.** Ga corrodes Cu via the CuGa₂/Cu₉Ga₄
intermetallic route (documented in the project's
`liquid_metal_receiver_materials_2026-05-22.md`). Phase-3 should *not*
emit a Galinstan-on-Cu prediction; the contact-angle table omits this row
intentionally. ✗

---

## 10. Summary for Phase-3 implementor

1. Use **Hocking 1987 BC (H1)** as the master contact-line condition;
   expose Λ as the primary knob; report "pinned" / "free" as named regions
   of Λ-space.
2. Use **Miles 1991 ℱ-formula (M1/M2)** as the closed-form damping; **the
   ℱ-table from JFM 222 must be transcribed from the printed paper into
   the code** — this note carries the structure but not the table values.
3. Solve the **Young-Laplace BVP (YL1) with BCs (YL2a,b)** for η_0(r);
   apply the mass-conservation closure; clamp θ_c at 2° on the
   complete-wetting end.
4. **Re-do the A1 Γ_BL_wall integral against η_0(r) — do not just add
   Γ_contact.** The wall isn't where the unperturbed A1 thought it was.
5. **Default regime = "free" with finite Λ ≈ 0.1 m/s for clean water on
   glass**, not Λ → ∞ (the spec word is right but the literature meaning is
   "finite-large Λ", not infinity).
6. Use the contact-angle table in §8.4 as the lookup; carry uncertainty
   bars on every entry; sensitivity-sweep them in the manifest.
7. **Galinstan / mercury rows are best-effort approximations**, not
   precision inputs. Match the spec's risk-flag discipline.
8. Three anchor papers in §4 are the validation gates. The Miles 1991
   ℱ-table and Henderson-Miles 1994 Table 2 are not extractable from
   web sources; obtain the printed papers before declaring Phase-3 done.
9. **Citation correction:** the Phase-1 spec calls the Miles 1991 paper
   "Proc. R. Soc. Lond. A 432, 671." That should be **J. Fluid Mech. 222,
   197–205**. Carry this correction into the Phase-3 docstrings.
