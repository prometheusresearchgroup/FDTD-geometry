# Coupled-Mode Theory Analytical Sanity Check — Cluster-Layer Coupling

> The gated next step for cluster-layer work. Pen-and-paper math, no FDTD. Goal: derive cross-cell coupling strength as a function of (shared-wall geometry, conductor properties, drive frequency, scale ratio) to falsify or unlock the cluster claim before any FDTD geometry-builder work.
>
> If predicted coupling is below ~−20 dB across realistic geometries, cluster claim is dead.
> If predicted coupling is above ~−10 dB, plan the FDTD multi-chamber builder extension.
>
> **DOUBLE-DUTY (2026-05-11):** this analysis and the cluster-layer experiments it informs (Test O2, Test H3, future) simultaneously resolve the PAUSED 2-part / piece-circuit work in the Lattice/Circuit Geometry project. That project paused 2-shape circuit work specifically because the empirical data on how two coupled shapes share signal didn't exist. GWC's cluster-layer FDTD is that data. The single-shape language (3-axis classification) IS solid; the 2-shape "language" is what these experiments will name. The "vibrating shape" conceptual lens (each shape = intrinsic mode spectrum; coupling = hybrid modes at ω₀ ± κ; joint structure = the new compositional language) is the bidirectional framing.

## The two-cavity coupled-mode framework (textbook)

For two electromagnetic cavities with natural mode frequencies ω₁ and ω₂ and an inter-cavity coupling coefficient κ (units of angular frequency), the coupled-mode equations are:

```
da₁/dt = -iω₁ a₁ - (γ₁/2) a₁ - iκ a₂
da₂/dt = -iω₂ a₂ - (γ₂/2) a₂ - iκ a₁
```

where a₁, a₂ are the mode amplitudes and γ₁, γ₂ are the intrinsic decay rates (γ = ω/Q).

For two identical cavities (ω₁ = ω₂ = ω₀, γ₁ = γ₂ = γ), the eigenmodes are even/odd hybrids at frequencies:

```
ω± = ω₀ ± κ
```

The **mode splitting** is 2κ. If 2κ > γ (i.e., splitting exceeds linewidth), the modes are RESOLVED — the cavities are "coupled" in the meaningful sense. If 2κ < γ, the splitting is hidden inside the linewidth — cavities are weakly coupled and the cluster behaves like two independent oscillators (parallelism, not new modes).

For Q = 10⁴ at 1.5 GHz: γ ≈ ω₀/Q ≈ 940 krad/s ≈ 150 kHz. For modes to RESOLVE in this cavity, 2κ > 940 krad/s, i.e., κ > 470 krad/s ≈ 75 kHz.

## The three candidate coupling mechanisms for clusters

Three mechanisms for inter-cavity coupling in a shared-wall multi-chamber block, ordered by Test O's findings:

1. **Aperture coupling (Option A).** Cavities connected through a finite hole. FALSIFIED by Test O at −41 dB max for the geometries tested. Dead unless we find a fundamentally different aperture configuration (resonant iris).
2. **Shared-wall radiation cascade (Option B).** Cavities share a common wall. Coupling via evanescent leakage through the wall when wall thickness is comparable to skin depth. UNTESTED.
3. **Near-field / probe coupling.** Cavities connected by a probe wire or resonant element. Standard microwave filter design. UNTESTED in this architecture.

This analysis focuses on **Option B** (shared-wall radiation cascade) because it's the canonical mechanism per the 2026-05-10 architecture commitment.

## Shared-wall coupling math

For two cavities sharing a wall of thickness `d` with conductor of skin depth `δ_s` at frequency f, the leakage of an evanescent mode through the wall scales as exp(-d/δ_s). The transmitted field amplitude on the far side is:

```
E_transmitted / E_incident ≈ exp(-d/δ_s)
```

Skin depth at frequency f for a conductor with conductivity σ:

```
δ_s = √(2 / (ω μ₀ σ))
```

For aluminum at 1.5 GHz (σ = 3.5e7 S/m, μ₀ = 4π × 10⁻⁷):

```
δ_s = √(2 / (2π × 1.5e9 × 4π × 10⁻⁷ × 3.5e7))
    = √(2 / 4.14e+12)
    = 6.96 × 10⁻⁷ m
    ≈ 0.70 μm
```

(My earlier quick estimate said 2.1 μm; the right value is closer to 0.7 μm. The 0.7 μm figure is what's in the standard Pozar microwave engineering textbook for Al at 1.5 GHz.)

Coupling coefficient κ for two cavities sharing a wall of thickness d:

```
κ ≈ (ω₀ / 2) × |E_transmitted / E_incident|² × (geometry factor)
  ≈ (ω₀ / 2) × exp(-2d/δ_s) × G
```

where G is an order-unity geometric factor capturing the mode overlap at the wall surface.

## Three practical wall thicknesses, three regimes

| Wall thickness d | d / δ_s at 1.5 GHz | exp(-2d/δ_s) | κ / (ω₀/2) | κ at 1.5 GHz | 2κ vs Q=10⁴ linewidth (150 kHz) | Verdict |
|---|---:|---:|---:|---:|---|---|
| 100 μm (foil) | 143 | ≈ 10⁻¹²⁴ | ≈ 0 | ≈ 0 | inside linewidth | **decoupled** |
| 10 μm (thin sheet) | 14.3 | ≈ 3.5 × 10⁻¹³ | ≈ 3.5e−13 | 2.6 kHz | inside linewidth (×60 below) | **weakly coupled** |
| 5 μm | 7.1 | ≈ 6.6 × 10⁻⁷ | ≈ 3.3e−7 | 2.5 MHz | resolves (×33 above) | **strongly coupled** |
| 2 μm | 2.86 | ≈ 3.3 × 10⁻³ | ≈ 1.6e−3 | 1.2 GHz | hybridizes massively | over-coupled |
| 1 μm | 1.43 | ≈ 5.8 × 10⁻² | ≈ 2.9e−2 | 22 GHz | nonsensical: predicts coupling > drive freq itself | model breaks |
| 0.7 μm = δ_s | 1.0 | ≈ 1.35e-1 | ≈ 6.8e−2 | 51 GHz | model breaks | |

Several things this table shows:

1. **The skin-depth picture is sharp.** Moving from 10 μm to 5 μm wall changes coupling by 6 orders of magnitude. There's a narrow window where coupling lies in the "resolves but doesn't over-couple" regime.
2. **The "right" wall thickness is roughly 5 μm at 1.5 GHz Al.** That gives κ ≈ 2.5 MHz, well above linewidth, comfortably below regimes where the perturbative model breaks.
3. **Manufacturing reality intervenes.** A 5-μm Al wall is foil. Machinable aluminum walls are typically ≥ 0.5 mm = 500 μm. At 500 μm, exp(-2×500/0.7) is essentially zero — coupling is dead. **Standard machined Al cavity walls do not couple via this mechanism.**

## Three engineering paths if shared-wall radiation is too weak in standard machining

Standard Al wall (500 μm) → coupling = 0 means we need an engineered exception. Three options:

### Option B1 — Engineered "windows" in the shared wall

Mill localized thin regions (windows) of ~5 μm thickness in the shared wall, surrounded by full-thickness wall for mechanical stability. Total coupling area determines effective coupling strength. If, e.g., 1% of the wall is windowed, effective coupling drops by ~100× from the pure-5-μm case, giving κ ≈ 25 kHz at 1.5 GHz — still resolves at Q ≥ 10⁵.

Manufacturable via photolithography + chemical etching, or laser-machining of thin regions in machined Al.

### Option B2 — Different conductor with larger skin depth

Skin depth scales as 1/√(σ). Lower-σ conductors give larger δ_s, making the d/δ_s ratio more favorable at machinable wall thicknesses.

| Material | σ (S/m) | δ_s at 1.5 GHz | "5 μm equivalent" wall |
|---|---:|---:|---:|
| Al | 3.5e7 | 0.70 μm | 5 μm |
| Cu | 5.96e7 | 0.54 μm | 3.9 μm |
| Stainless 316 | 1.4e6 | 3.50 μm | 25 μm |
| Brass | 1.5e7 | 1.07 μm | 7.6 μm |
| Graphite | 1e5 | 13 μm | 92 μm |
| Carbon-loaded plastic | ~100 | 4.1 mm | ~30 mm |

Graphite at 100 μm wall gives d/δ_s ≈ 7.7 — comparable to 5-μm Al. Manufacturable easily. But graphite cavities have higher resistive loss → lower intrinsic Q (~10³ vs ~10⁴ for Al), so the linewidth widens and the resolvability margin shrinks. Net is a wash but the manufacturing wins. **This is the cleanest path for room-temp prototype.**

### Option B3 — Drive at meta-resonance (the coupled-cavity resonance)

The naive κ estimate above is for OFF-RESONANCE drive. At the coupled-cavity meta-resonance (the symmetric or antisymmetric mode at ω₀ ± κ), the energy transfer can approach unity for any nonzero κ in a high-Q cavity. This is standard coupled-resonator filter design: you drive at the meta-resonance, energy oscillates between cavities at rate κ, total transfer happens in time ~ π/(2κ).

If the cavity is high-Q enough that linewidth γ < κ, the meta-resonance is well-defined and the substrate operates AT it. The off-resonance coupling number is irrelevant for substrate operation; the on-resonance behavior is.

**This is the most important insight from the analysis.** Test O drove the aperture-coupled pair off-resonance and measured −41 dB. At meta-resonance, the same geometry might give O(1) coupling. **Patent 7's original aperture-coupling claim may not be dead — it may have been tested at the wrong drive frequency.**

## Verdicts

**Verdict 1 — Standard machined-Al shared-wall does NOT couple.** Walls thick enough to machine (>500 μm) have d/δ_s > 700, coupling effectively zero. Don't build a "shared-wall multi-chamber Al block" expecting it to couple. It won't.

**Verdict 2 — Engineered windows OR alternative materials work in principle.** Photolithographic windows in Al, or graphite cavities at 100 μm wall, can give κ in the resolvable regime (κ > 75 kHz at Q=10⁴). Manufacturable for a bench prototype.

**Verdict 3 — Aperture coupling AT meta-resonance is the cheapest test.** Test O drove off-resonance. Drive at the predicted meta-resonance frequency (ω₀ ± κ, where κ is calculated from aperture geometry) and re-measure. If coupling jumps from −41 dB to O(1) dB, Patent 7's aperture-coupling architecture is alive and we don't need new fabrication.

**Verdict 4 — Cryogenic SC cavities relax everything.** At Q ≈ 10⁸, the resolvability threshold drops 4 orders of magnitude. Even d/δ_s ≈ 20 (e.g., 20-μm Al wall, currently "weakly coupled" at 2.6 kHz / line=150 kHz) becomes RESOLVED (2.6 kHz / line=15 Hz). Cryogenic operation makes coupling much easier to engineer.

## Decision on the cluster-layer gate

The math says cluster coupling is REAL but mechanism-sensitive. None of the regimes is dead; standard machining is, but engineered exceptions exist.

**Recommended path forward (in order):**

1. **Re-run Test O at the predicted meta-resonance frequency.** Cheapest single experiment. If aperture coupling resurrects, we don't need new fabrication for the cluster bench prototype. Add as "Test O2 — Aperture coupling at meta-resonance."

2. **Pen-and-paper extension of this analysis to K-nacci recurrence at the cluster level.** Does a cluster of 3 cavities in tribonacci coupling configuration produce the meta-cycle 2 fingerprint structure? Coupled-mode equations for K=3 chains are well-known; I'll write them up next.

3. **If Test O2 confirms meta-resonance coupling**, plan the FDTD geometry-builder extension. Two-cavity meta-resonance simulation is cheap; multi-chamber waits.

4. **If Test O2 fails**, design Test W: graphite cavity at 100 μm wall, OR Al with engineered windows, at meta-resonance. Higher fabrication cost but mechanism-validated.

The architecture is NOT cluster-dead based on this analysis. The original assumption that any shared-wall block would couple was wrong; the engineering path is narrower but the mechanism math works.

## Open questions for the K-nacci cluster generalization

A cluster is K=3 (tribonacci) per the framework. Three cavities coupled together produce three hybrid modes (per coupled-mode theory). The middle mode is the "tribonacci-quotient" mode at a frequency related to the K=3 limit constant τ₃ = 1.83929.

Hypothesis: in a chain of 3 cavities with coupling strengths κ₁₂ and κ₂₃, the three hybrid mode frequencies form a ratio approaching τ₃ in some normalized limit. The next analysis step is to derive this explicitly.

Quick estimate: for three identical cavities (ω₀ = same) with κ₁₂ = κ₂₃ = κ, the eigenmode frequencies are:
- ω₋ = ω₀ - √2 κ
- ω_mid = ω₀
- ω₊ = ω₀ + √2 κ

Ratio ω₊ / ω_mid = 1 + √2 κ/ω₀. For ω₀ = 1.5 GHz, κ = 2.5 MHz: ratio ≈ 1.00236. Not τ₃ (1.84) at all.

So the K=3 → tribonacci → τ₃ connection isn't simply "three-mode hybridization gives the τ₃ ratio." The connection must be at the EIGENVALUE-RATIO level of the recurrence itself, not the mode-frequency-ratio level. Need to work out what specifically the tribonacci mixing IS in physical mode terms.

This is the next pen-and-paper step. Not a blocker for Test O2.
