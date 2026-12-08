# Test JJ-Wall-FSS — Shared-Wall Cluster Coupling via Frequency-Selective Surface

**Status:** Pre-registered 2026-05-12. Not yet implemented. Pending FDTD engine extension to patterned-PEC walls (Boolean conductor mask).
**Predecessors:** Test JJ shared_wall (baseline PEC); Test JJ-Wall-σ (uniform finite σ). FSS sits at the next abstraction level — a PEC wall *with structure*.
**Driver:** `tests/test_jj_leakage_findings_2026-05-12.md` §6 / Materials axis: "An FSS shared wall would let each cluster cell select which frequency band couples to its neighbor while staying isolated at others. This maps onto the decoherence-as-selector architecture but moves the selector into hardware."

## Question

Can a frequency-selective surface (FSS) in the shared wall produce coupling that is (a) strong (≥ −15 dB) at a designed passband frequency and (b) weak (≤ −40 dB, PEC-baseline level) outside that band? If yes, the shared-wall topology gains a **per-edge programmable coupling channel** that pure-σ walls cannot provide.

## Background — known science

Frequency-selective surfaces are a 50+ year microwave engineering field (Munk, *Frequency Selective Surfaces*, Wiley 2000). Standard element types:

- **Slot FSS:** aperture array in a conducting sheet. Resonant at f when slot length ≈ λ/2. Behavior: bandpass.
- **Patch FSS:** isolated metal patches on dielectric. Resonant at f when patch length ≈ λ/2. Behavior: bandstop. (Babinet complement of slot.)
- **Loop FSS / square loop:** LC-like resonance, sub-wavelength element.
- **Split-ring resonator (SRR):** Pendry's metamaterial element. Strong LC resonance, λ/10 element size achievable. Originally for μ_eff < 0 designs.
- **Crossed-dipole:** dual-polarization variant.

At our scale (cavity radius 50 mm, target band 1.5 GHz ⇒ λ = 200 mm), λ/2 = 100 mm is larger than the cavity itself. So we cannot use a half-wave slot FSS — we need a **sub-wavelength resonant element**. SRR or loop-FSS is the right family.

For an SRR with mean radius r_SRR, gap g, conductor width w on a substrate of permittivity ε_r:

```
f_SRR ≈ (1/(2π)) × √(1 / (L × C))
L ≈ μ₀ × π × r_SRR × (ln(8r_SRR/w) - 2)
C ≈ ε₀ × ε_r × g × (effective area)
```

For a target of f₀ = 1.5 GHz with r_SRR = 5 mm, g = 0.1 mm, w = 0.5 mm:
- L ~ 1.0 × 10⁻⁸ H
- Needed C ≈ 1.1 × 10⁻¹² F to hit 1.5 GHz
- Achievable with appropriate gap geometry

Element size: ~10 mm — sub-wavelength, fits 5+ elements across our 100 mm × 100 mm wall.

## Pre-registered predictions

**P1 (bandpass character):** Coupling vs drive frequency curves of the FSS-wall pair will show a clear peak at the designed FSS resonance f_FSS, with off-band coupling at the PEC level (−40 dB or below). Bandwidth set by FSS Q-factor (~10-100 for simple SRR designs).

**P2 (passband peak height):** At f = f_FSS, coupling should reach −10 to −20 dB. This puts it in the "strong coupling" regime defined for Test O2 (≥ −15 dB strong, ≥ −10 dB unambiguous).

**P3 (designability):** Three FSS variants with f_FSS at 0.75, 1.125, and 1.500 GHz will each show their bandpass peak at the designed frequency, within ±5% accuracy. Verifies the FSS is **programmable in hardware** rather than accidentally resonant.

**P4 (off-band rejection):** Off-band coupling (|f − f_FSS| > 3 × bandwidth) ≤ −40 dB. Confirms the wall behaves as PEC outside the passband and that the FSS gives ON/OFF behavior, not just amplitude modulation.

**P5 (mode hybridization at passband):** Within the FSS bandwidth, the cavity-pair eigenmode spectrum should show a clear doublet (ω₀ − κ, ω₀ + κ) rather than a single resonance — the strong-coupling signature.

**P6 (boundary-vertex localization holds):** Per Test JJ findings, leakage at the FSS passband should still concentrate on boundary-facing vertices. FSS adds a *frequency filter* on top of the same spatial coupling channel; it does not redistribute the leakage geometrically. Localization index should match shared-wall-σ at equivalent coupling strength.

## Test configuration

**Phase 1 — single-FSS-design sweep:**

```yaml
shapes: [octahedron, octahedron]
topology: shared_wall_fss
wall_thickness_m: 1.0e-3              # 1 mm thick PEC (opaque except for FSS pattern)
fss_design:
  element: split_ring_resonator
  mean_radius_mm: 5.0
  gap_mm: 0.1
  conductor_width_mm: 0.5
  array_spacing_mm: 12.0              # ~6 elements across wall
  array_grid: 6x6
  design_freq_ghz: 1.125
drive_freq_sweep_ghz: [0.50, 0.75, 1.00, 1.10, 1.125, 1.15, 1.25, 1.50, 2.00, 2.50]
drive_freq_A_ghz: equal_to_sweep      # symmetric drive
drive_freq_B_ghz: equal_to_sweep
decoh_A: 0.10
decoh_B: 0.10
grid: 256                              # higher resolution to resolve mm-scale FSS features
steps: 8000                           # longer for FSS Q-factor resolution
```

**Phase 2 — design-frequency sweep (P3 test):** repeat Phase 1 with FSS designs targeting 0.75, 1.125, 1.500 GHz. Each variant gets its full drive-freq sweep. Verifies that f_FSS is settable.

**Phase 3 — mixed-element FSS (programmability test):** wall has 3 zones, each with a different f_FSS. Confirms that *different parts of the same wall* can have different passbands — the path to spatially-distributed cluster topology programming.

## FDTD engine extension required

Two additions to `tpu_resim_engine.py`:

1. **Patterned-PEC mask:** the existing `build_polyhedral_cavity` Boolean conductor mask needs to be augmented with a per-cell PEC override that defines the FSS conductor pattern within the shared-wall region. Implementation: a `wall_fss_mask` 3D array, OR'd with the cavity wall mask. Cells inside FSS conductor stay PEC; cells in the FSS apertures (or substrate) allow field propagation.

2. **Substrate dielectric (optional Phase 1.5):** for realistic FSS the substrate has ε_r > 1 (alumina ε_r ≈ 9.8, FR-4 ε_r ≈ 4.4). Need per-cell ε override. The Yee scheme is already vectorized over ε, so this is a one-line patch to the update equation. Phase 1 can be ε_r = 1 (vacuum substrate) and still hit the bandpass; substrate just shifts f_FSS predictably.

Estimated effort: ~2 days engine, ~2 days FSS mask generator (parametric SRR/slot generator + visual audit hooks), ~1 day calibration (match Phase 1 FSS resonance to analytic prediction within ±10%).

## Falsification criteria

- **P1 fails (no bandpass):** the FSS pattern does not produce frequency-selective coupling. Either the SRR Q is too low (overdamped — Q_FSS < 5), or the cavity dominates the response (cavity Q × FSS Q product is wrong). Engine bug or wrong element family. Revisit with slot FSS at fundamental frequency.

- **P3 fails (f_FSS not settable):** FSS resonance is at a frequency unrelated to the designed one. Means we don't understand the SRR LC model in the cavity-wall context. Need analytic re-derivation including cavity loading.

- **P4 fails (poor off-band rejection):** off-band coupling stays at −20 dB or worse. Means the wall has parasitic transmission channels (edge diffraction, ground-current paths around the FSS region). May require larger wall area or absorbing boundary around the FSS zone.

- **P6 fails (localization scrambled):** FSS distributes leakage uniformly. Would be **surprising and interesting** — would mean the FSS introduces a *new* coupling channel that's not boundary-vertex-dominated. Spatial structure of the FSS pattern would then become a programming variable on its own.

## Implications by outcome

- **All predictions confirmed:** programmable, per-edge cluster coupling becomes hardware-native. Each edge in the cluster graph carries an FSS-defined passband; drive scheduling now has a "which neighbor sees which frequency band" dimension. This is qualitatively beyond what JJ-Wall-σ can deliver — it's a real new program-surface axis.

- **P1, P2 confirmed but P3 fails (designability is poor):** the architecture works for one fixed FSS resonance per build, but can't be tuned per device. Materials choice becomes a one-shot factory decision, not a programmable axis. Less attractive but still viable.

- **All P's fail:** rethink. Most likely FSS doesn't transfer cleanly from free-space (its original use case) to between-cavity coupling because the cavity loads the FSS. Would push toward Test JJ-Wall-Plasma (where the wall is intrinsically frequency-dispersive without patterning) or to engineered waveguide coupling (Test W).

## Cross-references

- Findings driver: `tests/test_jj_leakage_findings_2026-05-12.md`
- Hardware analog of: `physics/decoherence_selector.md` (decoh as program selector)
- Sibling: `test_jj_wall_sigma_description.md`, `test_jj_wall_plasma_description.md`
- Compiler interface: an FSS-defined per-edge passband would become a new field in the cluster-op IR, see `COMPILER_INTERFACE.md` (8-axis ISA may extend to 9 axes if FSS validates).
