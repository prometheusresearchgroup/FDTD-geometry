# Thermal Scaling — Room-Temp vs Cryogenic Progression Path

> The meta-cycle resolvability ceiling is Q-dependent, not absolute. That means thermal regime defines how deep into the meta-cycle ladder the substrate can usefully operate. Room-temp Al cavities unlock meta-cycles 1–3 (cell + cluster + region). Cryogenic operation unlocks meta-cycles 4–5 (device and beyond). This is a real progression path, not an afterthought.

## The physics

Cavity Q factor sets the linewidth of cavity modes: Δf ≈ f / Q. To resolve two modes whose center frequencies differ by δf, the cavity needs Q > f / δf.

For the K-nacci limit constants approaching 2:

| Meta-cycle close | K-nacci constant | Δ to next meta close | At 2 GHz drive, Δ in Hz | Q required to resolve |
|---|---|---|---|---|
| 1 (φ) | 1.61803 | 0.22126 | 4.42 × 10⁸ Hz | ~4.5 |
| 2 (τ₃) | 1.83929 | 0.12666 | 2.53 × 10⁸ Hz | ~7.9 |
| 3 (pentanacci) | 1.96595 | 0.02601 | 5.20 × 10⁷ Hz | ~38 |
| 4 (octonacci) | 1.99196 | 0.00779 | 1.56 × 10⁷ Hz | ~128 |
| 5 (tridecanacci) | 1.99975 | ε → 0 | — | → ∞ |

The Q thresholds are tiny — even a bad cavity (Q=10) can distinguish meta-cycles 1 vs 2. The resolvability ceiling is actually FAR above what any of these requires. So the meta-cycle close limit isn't where the resolvability ceiling actually bites.

**Where it bites instead**: not the limit constants but the WITHIN-meta-cycle dim ratios. Inside meta-cycle 4 (K=8 octonacci), the three dim ratios cluster near 1.992 with small spacings. Inside meta-cycle 5, those spacings become microscopic. That's where Q matters.

Concretely, the 14th vs 15th dim ratio in meta-cycle 5 might differ by ~10⁻⁵ × 2 GHz = 20 kHz at operating frequency. Room-temp Al cavity at Q=10⁴ has linewidth ~200 kHz; cannot resolve. Cryogenic superconducting cavity at Q=10⁹ has linewidth ~2 Hz; resolves easily.

## Q by temperature regime

**REVISED 2026-05-11** after the within-meta-cycle spacing analysis in `resolvability_ceiling.md`. The earlier "meta-cycle reach" claims were too coarse. The actual bottleneck at room temp is meta-cycle 3 (pentanacci within-cycle spacing ~0.001), not the higher meta-cycles. Meta-cycles 4 and 5 are surprisingly easy.

| Regime | Material | Temperature | Q | Linewidth at 2 GHz | Meta-cycle reach |
|---|---|---|---|---|---|
| Room temp Al | aluminum | 290 K | ~10⁴ | 200 kHz | 1, 2, 4, 5 cleanly; 3 MARGINAL (10× margin) |
| Liquid nitrogen | Cu, Al | 77 K | ~10⁵ | 20 kHz | 1–5 cleanly (100× margin even at meta-cycle 3) |
| Liquid helium | Cu | 4 K | ~10⁶ | 2 kHz | 1–5 with comfortable margin |
| Liquid helium superconducting | Nb, NbTi | 4 K (below Tc) | ~10⁸ to 10¹⁰ | Hz to mHz | 1–5 with massive margin (1000s× over) |

**Counterintuitive but real:** meta-cycle 3 is harder than meta-cycles 4-5 because pentanacci has tighter within-cycle spacing. At room temp Al, dim 8 and dim 9 (both ≈ 1.966) sit only 0.001 apart in ratio, requiring Q ≥ 1000 to resolve; Al at room temp delivers Q ≈ 10⁴ → 10× margin. Workable but not luxurious.

Full Q-required table for all 15 dims is in `physics/resolvability_ceiling.md`.

## Comparison to quantum compute cryogenics

Superconducting quantum compute (IBM, Google, Rigetti) operates at **20 mK** to maintain qubit coherence. The mixing-dilution refrigerator and shielding for that regime is the cost dominating the system: million-dollar fridges, kilowatt power draw, complicated thermal management.

**The GWC cryogenic option is 4 K**, two orders of magnitude warmer:
- 4 K is reachable with a closed-cycle pulse tube cryocooler — desktop-scale, ~$15-50K hardware, ~1.5 kW wall plug
- 20 mK requires dilution refrigerator — rack-scale, ~$500K-1M, plus liquid He supply
- 4 K cavity Q for Nb superconductor easily reaches 10⁸-10¹⁰; that's more than enough to resolve all 15 dims of all 5 meta-cycles

So the GWC cryogenic option is in a much friendlier thermal regime than quantum compute's:
- ~30× cheaper hardware
- ~10-100× less power for cooling
- Standardly available, no exotic isotopes
- Already in industrial use (MRI magnets, SC radio cavities at SLAC/CERN)

## Architectural progression path

The thermal step turns into a clean roadmap (revised per resolvability_ceiling.md analysis):

| Phase | Thermal regime | Target meta-cycles | Layer reach | Hardware |
|---|---|---|---|---|
| Bench prototype | Room-temp Al | 1, 2 (cell layer; meta-cycle 1 and 2 ops) | Cell layer validated | $200-500 |
| Multi-chamber prototype | Room-temp Al | 1, 2, 4, 5 (cluster ops; skip 3 if Q-bottlenecked) | Cluster layer test | $1-3K |
| Q-enhanced prototype | LN2-cooled Cu | 1-5 cleanly | Region layer | ~$10K |
| Cryogenic processor | 4K Nb SC | 1-5 with margin to spare | Device layer | ~$50-100K |

This is a progression, not a fork. The substrate has the SAME architecture at each phase; the thermal regime just unlocks how deep into the meta-cycle ladder it can operate. A room-temp processor running meta-cycles 1-3 is already a useful product (15 × 7 primitives × N drive × M decoh = thousands of operations per cell), comparable to or better than current analog AI accelerators.

## Why this matters more than just "we could cool it down"

Three reasons this is a real architectural axis, not an afterthought:

1. **It de-risks the funding ladder.** Room-temp bench prototype is what convinces a first investor / fab partner. Cryogenic processor is what convinces a strategic acquirer or government program. Each phase has a coherent product story; you don't have to claim Day 1 that you need a million-dollar fridge.

2. **It matches industry's existing thermal ladder.** RF circuit prototyping → cryogenic RF (radio astronomy, SC particle accelerator) → quantum compute is a known progression. Tooling, hires, supply chain all exist along this path.

3. **It separates the "is the architecture real" question from the "can we operate the full ladder" question.** If cluster-layer coupling works at room temp (Q=10⁴ resolves meta-cycles 1-3), the architectural claim is validated. Meta-cycles 4-5 then become a scaling story, not a stand-or-fall claim.

## Open questions

- **What's the actual Q of a machined Al bicone cavity at room temp?** The 10⁴ estimate is generic; measured Q for the specific geometry could be higher or lower. Bench prototype would establish this.
- **At Q=10⁴, do the within-meta-cycle dim ratios at meta-cycle 3 (pentanacci) actually resolve?** The math says ~38 Q required to resolve the close-to-close spacing; within-meta-cycle spacing is finer. Needs explicit calculation.
- **Does superconducting cavity Q hold under structured pulsed drive at meta-cycle 4 frequencies?** SC Q is measured under steady-state CW; pulsed drive at the meta-resonance has different dynamics.

## Where this came from

Surfaced 2026-05-11 in dialog: room-temp scaling unlocks the lower meta-cycles; cryogenic at processor scale is much friendlier than quantum-compute's millikelvin requirement; the substrate has a natural thermal-regime progression that maps onto the meta-cycle ladder.
