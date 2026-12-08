---
name: 42-wave2-honest-negatives
description: "Wave-2 (BC-Trap-Composite + Photon-Harvest + JJ-CL-2 absorber) first-run results were three nulls. Diagnostics (C1+C2+D1) traced ALL three to ONE root cause: F_DRIVE = c/(4R) was 2.2× too low; cavities driven off-resonance. C4 retune partially recovered signal; framing not falsified but not yet confirmed. Honest report of the chain."
metadata:
  node_type: finding
  type: methodology
  status: WAVE_2_PHASE_1_PARTIAL
---

## Headline

**All three wave-2 tests on 2026-05-15 came back null at first run, and ALL THREE share one root cause: the drive frequency was wrong.** Diagnostic chain established this cleanly; first-pass retune (C4 BC-Trap) recovered partial signal. Wave-2 framings (composite chamber CRIT-evasion, photon-harvest amplification, completion-latch via spatial-asymmetric absorption) are NOT yet falsified — they are not yet decisively tested either.

## The three first-run nulls

### BC-Trap-Composite (T-B2-7)

| Arm | mag_ratio | decay_ratio | Interpretation |
|---|---|---|---|
| vacuum | 1.99e-17 | 10.242 | baseline |
| monolithic (eps_r=50) | 2.01e-17 | 10.248 | eps_r alone introduces no coupling — expected |
| **bmg (Lorentz)** | **2.01e-17** | **10.241** | **BMG arm IDENTICAL to vacuum on every metric** |

ARM 3 verdict at first run: zero measurable BMG signal at the tested Lorentz parameters (ω_p = 0.3·ω_0, Q=10, 10% fill).

### Photon-Harvest (T-B2-8)

| Arm | concentration | Q | uniformity_error_7fold | absorption_fraction |
|---|---|---|---|---|
| vacuum | 0.0355 | 6.55 | 3.60 | 0.0 |
| monolithic | 0.0187 | 3.93 | 3.60 | 0.0 |
| bmg | 0.0366 | 6.55 | 3.61 | 0.0 |

Q vacuum == Q bmg exactly (6.549317…). absorption_fraction = 0 in all arms. uniformity_error_7fold = 3.6 vs HPC-039 published 0.027. **The {7}-fold envelope-lock didn't form at all.** Concentration < 1 means de-concentration — cavity isn't ringing.

### JJ-CL-2 Absorber-Asymmetry (T-B2-9)

| Config | reciprocity_delta |
|---|---|
| C1 symmetric, no absorber | **0.364** (expected < 0.05 per Onsager) |
| C2 symmetric, both absorbers | 0.339 |
| C3 asymmetric, B only | 0.160 |
| C4 asymmetric, A only | 0.189 |

C1 baseline is 7× above Onsager floor; C3+C4 (which should detect asymmetric absorption) are SMALLER than the symmetric baseline. Per the pre-planned doc: "If C3 vs C4 deltas differ from C1+C2 noise floor inconsistently → likely a measurement / geometry artifact, not physics."

## Diagnostic chain — converged on one root cause

C1 (BC-Trap diag), C2 (Photon-Harvest diag), D1 (JJ-CL-2 diag) were dispatched as parallel agents. Each independently concluded:

**F_DRIVE = 1.5 GHz was wrong.** The codebase used `F_FUNDAMENTAL = c/(4R)` which is the *quarter-wave-monopole* heuristic, NOT the closed-cavity TM010 eigenfrequency. C2 derived analytically: prism_7fold TM010 ≈ 2.55 GHz (via j₀₁·c/(2π·R_apothem)). D1 found JJ-CL-2's cavity passband sits at 2.9-3.2 GHz, with the 1.5 GHz drive landing at bin 20 where |spec| ≈ 4e-10 = float32 FFT noise floor — the C1 = 0.364 was two independent noise samples differing by 36%.

This unified diagnosis prompted the E1 F_TRUE eigenmode sweep (broadband-Gaussian + FFT). Results (finding doc 41):

| Shape | F_TRUE | c/(4R) heuristic | Ratio |
|---|---|---|---|
| bicone | **2.799 GHz** | 1.364 GHz | 2.05× |
| prism_7fold | **3.044 GHz** | 1.364 GHz | 2.23× |
| prism_11fold | 3.044 GHz | 1.364 GHz | 2.23× |
| prism_13fold | 3.009 GHz | 1.364 GHz | 2.21× |
| octahedron | 3.044 GHz | 1.364 GHz | 2.23× |

**The c/(4R) heuristic underestimates closed-cavity fundamentals by ~2.2× systematically.** Every wave-2 test drove at ~half resonance.

## C4 BC-Trap retune partial-success

Patched BC-Trap with: F_DRIVE = bicone F_TRUE (2.799 GHz), Lorentz ω_p/ω_0 1.0 (was 0.3), Q=15 (was 10), fill=0.20 (was 0.10), joint_mid probe moved off PEC inter-cavity wall to cavity-A interior bond-midpoint, traces float64 (was float32).

Retune results:

| Arm | mag_ratio (retune) | mag_ratio (original) | Improvement |
|---|---|---|---|
| vacuum | 9.1e-12 | 1.99e-17 | 5e5× larger signal |
| monolithic | 4.2e-11 | 2.01e-17 | 2e6× larger |
| bmg | 1.6e-11 | 2.01e-17 | 8e5× larger |

κ doublet splitting now measurable: ~150 MHz vacuum, ~115 MHz monolithic+bmg.
BMG vs vacuum mag_ratio = 1.75× (was 1.0× — identical). BMG is now showing a measurable difference, **but the magnitude is small**.

decay_ratio still ~10.7 across all arms — bulk-energy absorption signature still NOT visible. The drive is continuous (no drive-off-tail); ringdown analysis with drive-off-tail would be the next sensitivity-floor reduction.

## Verdict

**Three framings remain TESTABLE BUT UNTESTED, not falsified:**

1. **Composite chamber (BC-Trap-Composite) CRIT-evasion narrative** — C4 retune showed measurable BMG signature (1.75× over vacuum) but Lorentz still likely under-tuned for dramatic absorption. Next step: bump Lorentz to STRONG tier (ω_p × 1.5, fill=0.40) AND add drive-off-tail protocol for cleaner absorption metric.

2. **Photon-harvest 5000-8000× concentration prediction** — C5 retune pending; if vacuum {7}-fold uniformity recovers <0.1 at F_TRUE, that validates the methodology. Then BMG arm tests the harvest claim.

3. **Completion-latch via spatial-asymmetric absorption (JJ-CL-2)** — D2 retune pending. If C1+C2 baseline now < 0.05 at F_TRUE, the C3+C4 asymmetric configs become readable.

**Note on falsifications that DID happen this session (orthogonal to wave-2):**
- Thread 18 bicone DC-collapse UPHELD with phase data (genuine linear-superposition null, not CRIT-suppressed coupling) — `finding doc 39`
- Thread 20 postselection-conditional fingerprint asymmetry: 100% drive-protocol artifact — `finding doc 41`
- A3 Schreiber TE: directional flow is drive-imposed, not geometry-imposed in HOMO-pair pickle — `finding doc 38`

## Sources

- C1 agent diagnostic (this session, 2026-05-15) — BC-Trap Lorentz parameters too weak
- C2 agent diagnostic (this session) — prism_7fold TM010 ≈ 2.55 GHz analytical
- D1 agent diagnostic (this session) — JJ-CL-2 passband 2.9-3.2 GHz, float32 noise floor
- E1 F_TRUE eigenmode sweep (this session) — finding doc 41
- `metallic_glass/06_photon_harvest.md`, `07_photon_consumption.md` (pre-registered design docs)
- `tests/PRE_PLANNED_ANALYSES.md` §T-B2-7, §T-B2-8, §T-B2-9
- HPC-039 — broadband-Gaussian eigenmode discovery methodology (the right tool that wasn't used)
- `[[feedback_intellectual_honesty_first]]` (honest-negative discipline)
- `[[feedback_verify_summary_stats_against_raw]]` (would have caught C1 = 0.364 baseline anomaly earlier)

## Cross-references

`[[project_composite_metal_glass_chamber]]` (BC-Trap framing source), `[[project_seven_fold_spectral_lock_jj]]` (photon-harvest target geometry), `[[project_completion_latch_primitive]]` (JJ-CL-2 mechanism candidate), `[[feedback_intellectual_honesty_first]]`, finding docs 38 (P2 TE), 39 (Thread 18), 41 (F_TRUE).
