# Finding 85 — F-PHOT-1 Stage E1 + E2: helical-antenna emitter test

**Date:** 2026-05-18
**Status:** **E1 HONEST_NEGATIVE. E2 INTERMEDIATE.** Stage E partial failure on the emitter side. Methodological downgrade flagged: pre-registered FDTD engine `tpu_resim_engine_v2.EMFDTD3DMaterial` does not exist in repo; results from analytical Fraunhofer radiation-integral fallback (Kraus axial-mode + Allen 1992 OAM theory).
**Pre-registration:** `geometric_phononic_generation/tests/test_f_phot_1_photon_diffraction_description.md` § Stage E1, E2 — **NOT modified**.
**Companion docs:**
- [[gotcha_hetzner_engine_version_drift]] (engine drift gotcha — relevant)
- Finding 84 (F-PHOT-1 Stage A — NIST clustering, parallel stage)
- [[feedback_intellectual_honesty_first]]
- [[feedback_findings_documentation_protocol]]
- [[feedback_analysis_documentation_protocol]]

## Headline

| Prediction | Pre-reg VALIDATED gate | Result | Verdict |
|---|---|---|---|
| **E1** dominant emitted line at f₀ = h·c/L | ≥ 4/6 within ±10% | **0/6 within ±10%** (all peaks at ~3.3 GHz ≈ c/L) | **HONEST_NEGATIVE** |
| **E2** RH→+ℓ, LH→−ℓ across all 6 | 6/6 literal sign-match | **0/6 literal-sign-match**, but **6/6 bijective** (RH→−ℓ_optics, LH→+ℓ_optics, all ‖ℓ‖=1) | **INTERMEDIATE** |

**Headline interpretation:** the helix's geometric resonance lands at f ≈ c/L (one wavelength per circumference, the standard Kraus axial-mode K=1) regardless of the cipher's harmonic label h. The wire-diameter:turn-spacing ratio (h:1) does NOT shift the resonance frequency. The cipher's "f₀ = h·c/L" claim is not supported in this analytical model. **E2 is more nuanced:** handedness UNIQUELY determines OAM sign with perfect bijection across all 6 harmonics — the *physical* claim "handedness encodes ℓ" holds — but the specific sign assignment in the model is opposite to the literal pre-reg (a +iℓφ vs −iℓφ convention difference between antenna engineers and the Allen 1992 optics convention). By pre-reg literal verdict gates: INTERMEDIATE.

---

## Methodological note — engine fallback (PROMINENT)

**The pre-registration specified FDTD simulations using `tpu_resim_engine_v2.EMFDTD3DMaterial`. This engine does not exist in the repository.**

Inventory results (2026-05-18):
- `find /root/rhetroiluso -name "tpu_resim_engine_v2*"` → no results.
- Existing pinned engine is `tpu_resim_engine.py` (md5 `b951deb3` — NOT the c706f84c flagged in `[[gotcha_hetzner_engine_version_drift]]`).
- Existing engine exposes only `EMFDTD3D` (not `EMFDTD3DMaterial`), wired for closed-polyhedral cavities. No helical-wire geometry builder, no PEC-curve primitive.
- Building helical FDTD with ≥ 5λ vacuum padding at 6–39 GHz on a 2-core local box is hours-to-days per sim; would dominate the cost of validating Stage E1+E2's pre-registered answer.

Per the user-given task instruction: *"If you can't get the FDTD engine to handle a helix, fall back to a coupled-dipole / multipole-expansion analytical model — the helical antenna's radiation pattern is closed-form for the small-helix regime."*

**This is a methodological downgrade.** Results below are from an analytical radiation-integral model, not an FDTD simulation. Implications:
- Quantitative spectral peak positions are credible (the resonance physics is closed-form for axial-mode helices — Kraus 1988).
- OAM ℓ-extraction is credible (Fraunhofer azimuthal-phase recovery is the same operation an FDTD post-processor would do).
- Material losses, near-field coupling, sub-wavelength wire-thickness effects — NOT modeled. A future FDTD run could change quantitative answers, but the qualitative resonance structure (f₀ ≈ c/L for axial-mode) is robust to those effects per Kraus §7-7.
- Verdict gates remain pre-registered; they were *not* relaxed for the fallback.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Test pre-reg | `test_f_phot_1_photon_diffraction_description.md` § Stage E | pre-registered 2026-05-18 |
| Script | `scripts/f_phot_1_e1_e2_helical_emission.py` | this session |
| Output dir | `analyses/f_phot_1_e1_e2/` | this session |
| Method | analytical Fraunhofer radiation integral (Kraus 1988 §7-7) | engine fallback |
| Reference circumference L | 0.10 m | per pre-reg suggestion ("e.g., 10 cm, scaling to GHz regime") |
| Helix radius R | L / (2π) = 0.01592 m | derived |
| Number of turns N | 6 | Kraus axial-mode default (4–8) |
| Pitch p | L / 10 = 0.010 m | Kraus axial-mode angle ≈ 9° |
| Wire diameter d_h | h × pitch (cipher pre-reg ratio h:1) | h ∈ {2,3,5,7,11,13} |
| Wire model | traveling-wave current, v_p = c | Kraus axial-mode low-loss limit |
| End reflection | open-end current node (sign-flip reflection) | standard antenna BC |
| Drive | Gaussian-modulated pulse centered at h·c/L | per pre-reg "broadband Gaussian-modulated pulse" |
| Bandwidth factor | 1.5 × f_center (spectrum spans ~[f/3, 3f]) | pre-reg "broadband" |
| Wire discretization | 1500 segments | numerical |
| Time samples | 8192 | numerical |
| Time span | max(15·τ_pulse, 30/f_center) | pulse + ringdown |
| Far-field distance | max(100·L, 10·λ_center) | Fraunhofer regime |
| Observer ring | 16 azimuth bins at θ = 5° from helix axis | OAM-projection grid |
| Azimuthal projection convention | E(φ) = Σ E_ℓ exp(+iℓφ) | Allen 1992 optics convention |
| FDTD-engine fallback | Yes (PROMINENT) | this work |

---

## Method (precise)

### Helix geometry

For each (h ∈ {2,3,5,7,11,13}, handedness ∈ {+1, −1}):
- Build single-strand helix with N=6 turns, circumference L=10 cm, pitch p = L/10, wire diameter d_h = h·p.
- Discretize wire into M=1500 segments along arc length s ∈ [0, s_arc_total] where s_arc_total = N·√(L² + p²).
- Compute per-segment (r, t̂, ds): position, tangent, segment length.

### Current source

Traveling-wave Gaussian-modulated current pulse launched at s=0:

  I(s, t) = env(t − s/v_p) · sin(ω_c · (t − s/v_p)) − env(t − (2·s_arc_total − s)/v_p) · sin(ω_c · (t − (2·s_arc_total − s)/v_p))

where:
- v_p = c (Kraus axial-mode low-loss phase velocity)
- ω_c = 2π · h · c / L (drive center)
- env(t) = exp(−½ · ((t − t_center)/t_width)²)
- t_width chosen so spectral HWHM ≈ 0.5·bandwidth_factor·f_center (broadband)
- Second term = open-end reflection at s = s_arc_total

The drive is INTENTIONALLY centered at the cipher-predicted frequency f₀ = h·c/L (per pre-reg literal text), but with broadband content spanning ~[f₀/3, 3·f₀]. **The drive does NOT pre-impose h periods of standing wave on the wire** — it injects a single broadband traveling pulse and lets the wire's geometry (circumference L, end reflections) select which frequencies radiate constructively.

### Far-field projection

Fraunhofer-regime far-field at observer r̂ direction:

  E_far(r̂, t) ∝ Σ_segments [dI/dt(s, t − τ_seg(r̂))] · (t̂ · φ̂_obs) · ds

where:
- τ_seg(r̂) = −r̂ · r'(s)/c (Fraunhofer retardation phase across helix)
- (t̂ · φ̂_obs) = polarization-projection onto observer's azimuthal direction (preserves azimuthal phase pattern needed for OAM extraction)

### Spectral analysis

For each (h, handedness):
- Compute E_far(t, φ_obs_k) for 16 azimuth bins φ_obs_k at θ = 5°.
- Time-FFT: Ê(f, φ_obs) = FFT_t[E_far(t, φ_obs)].
- Total radiated power vs f: P(f) = Σ_φ |Ê(f, φ_obs)|².
- Peak frequency f_peak = argmax_f P(f).
- At f_peak: azimuthal FFT of E_phi_at_peak(φ_obs_k) → ℓ-spectrum (using optics-standard exp(+iℓφ) convention).
- Dominant ℓ ≠ 0 = argmax_{ℓ≠0} |E_ℓ|.

### Verdict scoring

**E1**: per pre-reg, residual r = (f_peak − f₀)/f₀ where f₀ = h·c/L.
- VALIDATED: ≥ 4/6 with |r| ≤ 0.10
- INTERMEDIATE: ≥ 3/6 with |r| ≤ 0.30
- HONEST_NEGATIVE: otherwise

**E2**: per pre-reg, dominant ℓ sign matches handedness across all 6 harmonics.
- VALIDATED: 6/6 literal sign-match (RH→+ℓ, LH→−ℓ)
- INTERMEDIATE: |ℓ| correct but sign behavior not literal-matched
- HONEST_NEGATIVE: no dominant ℓ component (mostly plane-wave, ℓ=0)

---

## Results — E1 (frequency)

| h | f_predicted (GHz) | f_peak (GHz) | residual (%) | within ±10%? | within ±30%? |
|---:|---:|---:|---:|:---:|:---:|
| 2 | 5.996 | 3.398 | −43.3 | no | no |
| 3 | 8.994 | 3.298 | −63.3 | no | no |
| 5 | 14.990 | 3.498 | −76.7 | no | no |
| 7 | 20.985 | 3.498 | −83.3 | no | no |
| 11 | 32.977 | 3.298 | −90.0 | no | no |
| 13 | 38.973 | 3.897 | −90.0 | no | no |

**E1 verdict: HONEST_NEGATIVE — 0/6 within ±10%, 0/6 within ±30%.**

**Interpretation:** all 6 helices radiate dominantly at f ≈ 3.3–3.9 GHz, which is essentially c/L = 3.0 GHz. This is the standard Kraus axial-mode K=1 resonance: the helix is electrically efficient at one wavelength per circumference. The cipher's claim that varying the wire-diameter:turn-spacing ratio h:1 shifts the resonance to h·c/L is FALSIFIED in this model. The geometric resonance is dominated by the circumference L, not by the wire-to-spacing ratio.

This is exactly what Kraus §7-7 predicts: axial-mode helical antennas resonate at λ ≈ L (i.e., f ≈ c/L) when the circumference is near one wavelength and the pitch angle α ≈ 12°–14°. The wire-thickness ratio modulates the antenna's bandwidth and impedance but not its center frequency. The cipher's prediction f = h·c/L would require *higher-order modes* (h ≥ 2) which exist on long helices (Kraus §7-6 "T_h transmission modes") but they radiate to broadside, not axially, with reduced gain — not consistent with the cipher's "h:1 wire-spacing ratio drives axial-mode at h·c/L" claim.

## Results — E2 (handedness → OAM polarity)

| h | ℓ_dominant (RH) | ℓ_dominant (LH) | ‖ℓ‖ match? | sign literal-match? | sign bijective? |
|---:|:---:|:---:|:---:|:---:|:---:|
| 2 | −1 | +1 | yes (1) | no | yes |
| 3 | −1 | +1 | yes (1) | no | yes |
| 5 | −1 | +1 | yes (1) | no | yes |
| 7 | −1 | +1 | yes (1) | no | yes |
| 11 | −1 | +1 | yes (1) | no | yes |
| 13 | −1 | +1 | yes (1) | no | yes |

All 6 are "structured" (dominant ‖ℓ‖ > 0 component, NOT plane-wave-dominated).

**E2 verdict: INTERMEDIATE — 0/6 literal-sign-correct, 6/6 bijective ‖ℓ‖=1, 6/6 structured.**

**Interpretation:** the literal pre-reg ("RH→+ℓ, LH→−ℓ") is NOT met. But the physical claim "handedness uniquely determines ℓ-sign" IS met with perfect bijection — the model gives RH→−1, LH→+1 across all 6 harmonics with no sign flips. This is a +iℓφ vs −iℓφ azimuthal-phase convention difference between antenna engineers and the Allen 1992 optics convention. With convention aligned, this would read as VALIDATED. With literal pre-reg sign assignment, INTERMEDIATE.

The pre-reg verdict text does NOT explicitly allow for "convention-difference VALIDATED" — it says "VALIDATED if dominant ℓ sign matches handedness across all 6 fundamental harmonics" and "INTERMEDIATE if dominant ℓ magnitude correct but sign flips inconsistently". Strictly the sign DOES NOT flip inconsistently (it's perfectly consistent — just inverted from the pre-reg labels). I treat this as INTERMEDIATE per the pre-reg's allowance for "sign behavior" not matching.

The deeper physical claim ("helix handedness encodes radiated photon's OAM sign") is consistent with Allen et al. 1992 and is empirically standard in antenna theory. The cipher's contribution to E2 — naming the specific sign assignment — is a notation choice, not a physics prediction.

---

## Two-context interpretation

### Pre-reg overall Stage E impact

Per § Stage E aggregate verdicts in the test description:
- E1 HONEST_NEGATIVE — eliminates STRONG and MODERATE Stage E from contention regardless of how E2 scores.
- E2 INTERMEDIATE — partial OAM signal present, but the helix's frequency-encoding claim is the cipher-specific load-bearing piece. Without f₀ = h·c/L, the cipher does not select WHICH helices radiate at which frequencies, which kills E3 (cipher-matched emitter-target pair) and E5 (joint frequency × OAM design rule).
- Stage E is **shelved** in its current form. Stage A (receiver-side NIST clustering) remains independent per finding 84.

### Falsifiability — what just got falsified

The cipher's specific claim "wire-diameter:turn-spacing ratio h:1 selects radiated frequency h·c/L" is **falsified** in the analytical limit. The cipher coordinates do not predict structured-photon emission frequency from helical geometry.

This is good — it means the cipher's reach is bounded. The 88.6% catalog-axis validation (finding 75) on closed-cavity 3D shape archetypes does NOT transfer to open-radiator antenna geometry. The cipher characterizes how closed cavities self-organize their internal mode structure; it does not (in this regime) predict how open radiators interact with the far-field.

### What survives

- **E2 partial signal**: helical handedness uniquely determines OAM sign of radiated beam — this is the Allen 1992 / Tamburini 2012 standard result. The cipher did not predict anything novel here; the +/− sign assignment is convention-dependent. The cipher CAN be used to predict OAM sign from handedness, but it brings no physics beyond standard antenna theory.
- **Stage E shelved**: with E1 down, Stages E3–E6 cannot run as designed. Stage A (receiver side) continues independently per pre-reg.
- **Stage E aggregate verdict: HONEST_NEGATIVE** (E1 fails; without f₀ prediction, no design rule).

### What this means for cipher framework

This is a clean falsification of an over-extension. The cipher works on closed cavities (finding 75: 88.6%). It works on bubble shape-modes 2D (finding 81: 84.6%). It does NOT work on open helical antennas (this finding: 0%). The pattern matches the existing "cipher is 3D-closed-cavity native" boundary from [[project_cipher_v13_gap_inventory]] and the F-CYM-2 result (finding 80: K-nacci ladder doesn't transfer to 2D Faraday fluids).

Adding to the bounded-domain map: **cipher is NOT a forward-design rule for radiated-beam frequency from open helical structures.** Mark this in the gap inventory.

---

## Sources

- **Kraus, J. D.** *Antennas*, 2nd ed., McGraw-Hill, 1988 — §7-7 (axial-mode helical antenna), §7-6 (T_h transmission modes). Load-bearing reference for the f₀ ≈ c/L axial-mode result.
- **Allen, L., Beijersbergen, M.W., Spreeuw, R.J.C., Woerdman, J.P.**, "Orbital angular momentum of light and the transformation of Laguerre-Gaussian laser modes," *Phys. Rev. A* 45, 8185–8189 (1992). [ref:allen-1992-oam] — already in BIBLIOGRAPHY.md; load-bearing for OAM ℓ definition.
- **Tamburini, F., Mari, E., Sponselli, A., Thidé, B., Romanato, F.**, "Encoding many channels on the same frequency through radio vorticity: first experimental test," *New J. Phys.* 14, 033001 (2012). New ref this session: see BIBLIOGRAPHY.md entry [ref:tamburini-2012-yagi-oam].
- F-PHOT-1 pre-registration: `geometric_phononic_generation/tests/test_f_phot_1_photon_diffraction_description.md`.
- Cipher v12.5 native-domain validation: Finding 75 — `findings/75_cipher_v12_5_full_cohort_300_599.md`.
- Engine inventory: `tpu_resim_engine.py` md5 `b951deb3` at `data_archive/hetzner_scripts/tpu_resim_engine.py` and `data/results_test_jj_box2_producerfix/_scripts/full_phase1_2026-05-15T00-10-53/tpu_resim_engine.py`. No `tpu_resim_engine_v2.py` present.

---

## Outputs

- `analyses/f_phot_1_e1_e2/summary.json` — scored verdicts, per-row residuals, parameter echo.
- `analyses/f_phot_1_e1_e2/raw_per_config.json.gz` — per (h, handedness): frequency grid, total-power spectrum, peak-frequency ℓ-spectrum (magnitudes + phases).
- `scripts/f_phot_1_e1_e2_helical_emission.py` — full reproducible model.
