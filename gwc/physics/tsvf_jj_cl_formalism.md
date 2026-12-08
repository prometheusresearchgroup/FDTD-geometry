---
name: tsvf_jj_cl_formalism
description: Two-state vector formalism (TSVF) recast of the JJ-CL completion-latch primitive class. Distinguishes the spatial-asymmetric-absorption mechanism (FALSIFIED by Thread 20, finding doc 41) from the temporal-postselection mechanism (UNTESTED, JJ-CL-1 pre-registered). Establishes pre-registered observables and HONEST_NEGATIVE thresholds for Fink-mirror execution. Pure theory / formalism — no FDTD.
type: theory_formalism
status: PRE_REGISTERED
date: 2026-05-15
research_item: R-3
parent: [[project_completion_latch_primitive]]
sibling_research: R-12 (spiral-angle), R-15 (phase-vs-spiral-angle reconciliation), T-7 (JJ-CL-1 active test)
methodology: [[feedback_intellectual_honesty_first]], [[feedback_dont_dismiss_stigma_tagged_ideas]], [[feedback_findings_documentation_protocol]], [[feedback_analysis_documentation_protocol]]
---

# Two-State Vector Formalism (TSVF) Applied to the JJ-CL Completion-Latch Primitive Class

> Recast of Thread 20 ([[project_completion_latch_primitive]], finding doc 41) under the formal TSVF apparatus of Aharonov-Bergmann-Lebowitz 1964 + Aharonov-Vaidman 1990, with the Wheeler 1978 / Jacques 2007 delayed-choice operational scaffold and the Lerosey 2007 classical-EM existence proof as the load-bearing GWC-translatable instance. Built to satisfy the methodology rule that **falsifying one mechanism within a primitive class does not falsify the class itself** ([[project_completion_latch_primitive]], finding doc 20 lit review, finding doc 41 HONEST_NEGATIVE), and to enforce the discipline of distinguishing UNTESTED from FALSIFIED ([[feedback_intellectual_honesty_first]]).

---

## 1. Scope and motivation

### What TSVF is (operational definition)

The two-state vector formalism `[ref:aharonov-bergmann-lebowitz-1964]`, `[ref:aharonov-vaidman-1990]` represents a system between two measurements with **both** a forward-evolving state |ψ⟩ (prepared at the initial-time measurement, evolving by the standard Schrödinger equation in the +t direction) **and** a backward-evolving state ⟨φ| (prepared at the final-time post-selection measurement, evolving in the −t direction). The pair (⟨φ|, |ψ⟩) is the *two-state vector*. Standard QM predictions for the unconditional ensemble are recovered by summing over final states. The TSVF's predictive content is in the **conditional (pre- and post-selected) ensemble**, where the formalism produces sharp predictions for weak-value measurements that differ from the predictions of the forward-only formalism for the *same* conditional ensemble — though the unconditional empirical content is identical to standard QM by construction (`[ref:aharonov-vaidman-1990]`).

### Why TSVF applies to GWC's classical-EM regime

GWC operates in passive linear Maxwell, room-temperature, GHz, with no quantum coherence requirements. TSVF in its strict form is a QM construction. The applicable bridge to GWC is the **classical-EM analogue** of the TSVF apparatus established by three independent and well-cited literatures:

1. **Wheeler-Feynman absorber theory** `[ref:wheeler-feynman-1945]`, `[ref:wheeler-feynman-1949]` — classical Maxwell admits both retarded and advanced solutions; the observed retarded-only behavior is a boundary-condition consequence (perfect future absorber), not an equation-of-motion consequence. The destination's properties enter the dynamics through the boundary condition. This is the classical-EM scaffolding for treating destination as load-bearing in the system's evolution, without invoking quantum mechanics.
2. **Time-reversal mirror engineering** `[ref:fink-1992-time-reversal]`, `[ref:lerosey-2007-time-reversal]` — the Lerosey 2007 *Science* 315:1120 result demonstrates classical-EM sub-wavelength focusing at 2.45 GHz in chaotic cavities via record-and-rebroadcast. This is a **constructive existence proof** that destination-conditioned wave reconstruction is realizable in a passive, classical, room-temperature, GHz, cavity substrate — exactly the GWC regime.
3. **Delayed-choice experimental tradition** `[ref:wheeler-1978-delayed-choice]`, `[ref:jacques-2007-delayed-choice]` — operational protocol for arbitrarily timing the post-selection criterion. The protocol is regime-neutral; the *result* in QM is the closed-loophole non-classical correlation; the *protocol* (configure-readout-during-transit) is a classical experimental design that GWC's FDTD substrate can implement directly.

The TSVF apparatus in this document is therefore used in its **operational** form (pre-selection + post-selection + conditional readout) without committing to the QM interpretation of the result. Per [[feedback_dont_dismiss_stigma_tagged_ideas]]: we engage the formalism on its experimental and architectural merits; we do not collapse it into orthodox forward-time-only operations until the data argues for that collapse.

### What TSVF predicts for GWC

Given a classical-EM TSVF setup, three predictions follow:

- **(P1) Conditional fingerprint differs from unconditional fingerprint.** When the readout ensemble is sorted by a post-selection criterion C, the within-C-bucket fingerprint distribution can differ from the all-configurations distribution, even when the unconditional dynamics are exactly classical and reciprocal. The TSVF analogue does not require the dynamics to violate reciprocity; it requires the *statistics* of the conditional ensemble to differ from the marginal.
- **(P2) Drive-protocol confounds masquerade as TSVF effects.** When the post-selection criterion C is statistically correlated with input-side parameters (which is the case for any criterion derivable from the late-time field magnitude that is itself drive-determined), a drive-controlled permutation null is required to distinguish TSVF-class effects from drive-imprinted artifacts. **This is the load-bearing methodological point Thread 20 made empirically** — the naive (drive-uncontrolled) Kuiper-like signal of 0.466 collapsed to 0.041 under drive control.
- **(P3) Mechanism candidates within the completion-latch primitive class are SEPARABLE under TSVF.** Different mechanisms (spatial-asymmetric-absorption, temporal-postselection, phase-correlated coupling, etc.) correspond to different choices of post-selection projector ⟨φ|. Falsifying one ⟨φ| does not falsify the others; this is the rigorous formal version of the methodological rule [[project_completion_latch_primitive]] enforces.

---

## 2. Pre-selection vs post-selection vs weak measurement — three TSVF operations

| Operation | TSVF object | GWC translation | Observable | Status under Thread 20 |
|---|---|---|---|---|
| **Pre-selection** | Initial-time state \|ψ_i⟩ at t_0 | Drive injection at vertex A: amplitude E_0, frequency f_drive, decoh_A, phase ϕ_0, time-window t ∈ [0, t_drive] | Drive-tuple (decoh_A, decoh_B, f_A, f_B, ϕ_A, ϕ_B) | EXECUTED — 750 configs at distinct drive tuples. |
| **Post-selection** | Final-time projector ⟨φ_f\| at t_1 | A measurable criterion at the end-of-trial readout window. **Multiple distinct criteria possible** (see Mechanism Table §4). | Per-criterion post-selection projector | Thread 20 ran ONE criterion (top-quartile final-time vertex-A energy) → spatial-absorption ⟨φ_f\| FALSIFIED under drive control. Other ⟨φ_f\| projectors UNTESTED. |
| **Weak measurement / conditional readout** | Conditional expectation ⟨A_w⟩ = ⟨φ_f\| Â \|ψ_i⟩ / ⟨φ_f\|ψ_i⟩ (the weak value) | Phase distribution at joint-mode peak (per Thread 20 Result 2) OR time-reversed cross-correlation residual (per Thread 20 Result 1) OR group-delay phase derivative (per finding doc 26 + `[ref:steinberg-weak-meas]`) | Per-criterion conditional fingerprint | One observable (joint-mode-peak phase) tested under one criterion; null result. Multiple other observables × criteria pairings UNTESTED. |

**Operational distinction Thread 20 made.** The TSVF formalism is internally consistent only when post-selection is *not* statistically determined by the drive tuple. Thread 20 demonstrated empirically that for the top-quartile-final-A-energy criterion, post-selection is in fact 100% determined by the drive tuple (10/10 dA50_dB10 configs are postselected as top-quartile across all three coupling topologies). **A drive-controlled permutation null is therefore mandatory** for any future TSVF-class analysis on this dataset, per finding doc 41 standing protocol.

---

## 3. Distinction: what Thread 20 tested vs what TSVF leaves open

### What Thread 20 actually tested (mechanism (a))

**Mechanism (a) — Spatial-asymmetric-absorption.** Pre-selection: standard drive injection at vertex A. Post-selection projector: ⟨φ_f| = top quartile of (mean over last 5% samples of sum-over-probes Ez² at vertex A). Conditional readout: per-probe phase distribution at joint-mode peak; topology-resolved (aperture, near_field, shared_wall) and shape-resolved.

**Thread 20 result on mechanism (a):** drive-uncontrolled kA = 0.466 (apparent strong signal); drive-controlled kA = 0.041 (collapses); none of six drive-controlled tests survives Bonferroni-corrected α = 0.0083. **Status of mechanism (a): FALSIFIED at the at-most-marginal noise-floor level for this 750-config substrate regime.**

### What Thread 20 did *not* test (mechanisms (b) and others)

Thread 20 examined ONE post-selection projector. Under TSVF, the primitive class admits many distinct ⟨φ_f| choices, each corresponding to a different physical mechanism. The class is falsified only if *every* projector returns null; falsifying one says nothing about the others. This is the formal statement of [[project_completion_latch_primitive]]'s methodological survival argument.

---

## 4. Mechanism table — candidate ⟨φ_f| projectors and their data status

The following table enumerates candidate completion-latch mechanisms as distinct TSVF post-selection projectors. Each row is a separable hypothesis under the formalism.

| # | Mechanism | TSVF post-selection projector ⟨φ_f| | Predicted observable | Drive-controlled? | Current data status |
|---|---|---|---|---|---|
| (a) | **Spatial-asymmetric-absorption** | Top quartile of late-time energy density at vertex A (or B) | Joint-mode peak phase distribution differs between selected and rejected configs | Yes (Thread 20) | **FALSIFIED** at noise floor for 750-config BOX-2 pickle (finding doc 41 Results 1–2). |
| (b) | **Temporal-postselection / final-time vertex-energy joint-mode parity** | Joint quartile of (vertex-A final energy) × (vertex-B final energy) parity — the *joint* late-time end-state rather than single-vertex | Bonding-vs-antibonding ratio at joint-mode peak differs between selected and rejected configs | Required for any future test on existing data | **UNTESTED.** Distinct from (a) because the projector requires BOTH cavity end-states to lie in the matched quadrant, not just one. Under reciprocal linear Maxwell, the marginal distribution should still be drive-determined, but the *joint* distribution may carry the substrate signal Thread 20's marginal missed. |
| (c) | **Phase-correlated coupling / bonding-antibonding selection** | Phase difference φ_BA between vertex-A and vertex-B joint-mode-peak FFT bins falls within ±π/8 of 0 (BONDING) or ±π/8 of π (ANTIBONDING) | Magnitude ratio mag_ratio differs systematically between BONDING-selected and ANTIBONDING-selected sub-ensembles | Required | **UNTESTED.** Directly testable from the existing 750-config phase-preserving pickle. This is the projector that R-15 (`physics/coupling_angles_reconciliation.md`) sets up; **R-15 IS a TSVF mechanism-(c) test** when read through this formalism — see §7. |
| (d) | **Group-delay / weak-value tunneling-time** | Conditional readout of group delay τ_g = −dφ/dω at the cavity fundamental, sorted by completion-of-transit criterion | Group delay distribution differs between transit-completed and transit-incomplete configs; matches the Steinberg weak-value-of-tunneling-time prediction `[ref:steinberg-weak-meas]`, `[ref:steinberg-1993-photon-tunneling-time]` | Yes, if drive-tuple-controlled | **UNTESTED on JJ-CL pickle.** Lit review finding doc 26 establishes the Steinberg weak-value tunneling-time interpretation as a published TSVF precedent; the BC-Trap-Composite ARM-3 phase-aware extension (T-B2-7 step 6 in PRE_PLANNED_ANALYSES) is the closest queued GWC test of this mechanism on a different substrate. |
| (e) | **Active time-reversal-mirror focusing (Fink/Lerosey existence proof)** | Post-selection on temporal-window match: drive-then-record-then-time-reverse-then-rebroadcast; post-select on the rebroadcast-time-window | Field amplitude at the original injection vertex during the rebroadcast window exceeds the noise floor by a Fink-Lerosey fidelity metric | Yes by construction (the rebroadcast IS the active mechanism) | **UNTESTED on GWC substrate.** This is the JJ-CL-1 pre-registered test (T-7, T-B1-3 in PRE_PLANNED_ANALYSES) — see §5. The classical-EM existence proof (Lerosey 2007 at 2.45 GHz in chaotic cavities, `[ref:lerosey-2007-time-reversal]`) is the load-bearing precedent. |
| (f) | **Wheeler-Feynman absorber-boundary asymmetry** | Engineered absorber placed inside cavity B; post-select on whether the absorber's frequency matches the joint-mode peak | Drive-A-read-B mag_ratio differs between absorber-matched and absorber-mismatched configs, beyond what classical reciprocity allows for the symmetric (absorber-absent) baseline | Required | **UNTESTED.** Pre-registered as JJ-CL-2 (T-B2-9 in PRE_PLANNED_ANALYSES). Falsification target: if matched-absorber selective amplification is null, the destination-boundary completion-latch mechanism is not viable in linear Maxwell. |

**Critical mechanism-survival observation.** Thread 20's HONEST_NEGATIVE on mechanism (a) is silent on mechanisms (b) through (f). Per [[feedback_intellectual_honesty_first]] and the explicit conclusion of finding doc 41 ("a null result on ONE candidate mechanism does not falsify the class"), the **completion-latch primitive class status is OPEN** as of 2026-05-15.

---

## 5. JJ-CL-1 Fink-mirror pre-registered TSVF observables

JJ-CL-1 (test_jj_cl_1_fink_mirror, ~6 hr FDTD per shape, QUEUED-HETZNER) is the classical-EM existence-proof test for mechanism (e). The Lerosey 2007 result establishes that the test *can* succeed in the regime; whether it does for the specific GWC cavity geometries is the empirical question.

### Pre-registered TSVF observables

| Observable | Symbol | Operational definition | HONEST_NEGATIVE threshold |
|---|---|---|---|
| **Focusing peak amplitude** | A_peak | Magnitude of the rebroadcast Ez field at the original injection vertex V_1, sampled in the rebroadcast time window [t_r, t_r + Δt_r] | A_peak / A_floor < 3 (where A_floor is the noise-floor amplitude at V_1 averaged over non-rebroadcast windows). |
| **Focusing spatial fidelity** | F_spat | (A_peak at V_1) / (max amplitude at any other vertex during [t_r, t_r + Δt_r]) | F_spat < 2 (the rebroadcast does not preferentially focus at the original vertex). |
| **Focusing temporal fidelity** | F_temp | FWHM of |E_z(V_1, t)| during the rebroadcast window, normalized by the original impulse FWHM | F_temp > 5 (the focus is dispersed beyond a 5× pulse-broadening cutoff). |
| **Substrate-reciprocity check** | R_check | Magnitude ratio of (drive-A-record-B-time-reverse-broadcast-to-A focusing peak) vs (drive-B-record-A-time-reverse-broadcast-to-B focusing peak) | R_check outside [0.5, 2.0] indicates substrate-side non-reciprocity (or numerical artifact). |
| **Weak-value tunneling-time** (secondary, mechanism-(d) sub-test) | τ_g(V_1) | Group delay at the cavity fundamental at vertex V_1 during the rebroadcast window, computed as −dφ/dω from the persisted complex FFT | If A_peak passes but τ_g matches the forward-transit-time exactly (no anomalous weak-value extension), mechanism (e) is confirmed but the Steinberg-style weak-value interpretation is not engaged. |

### HONEST_NEGATIVE composite flag

Per [[feedback_intellectual_honesty_first]] and finding doc 41's standing protocol, JJ-CL-1 is declared HONEST_NEGATIVE if **all four primary observables (A_peak, F_spat, F_temp, R_check) fall below their respective thresholds**. A pass on any one primary observable above its threshold opens follow-up; a composite null across all four falsifies mechanism (e) for this substrate at the executed shape.

### What HONEST_NEGATIVE on JJ-CL-1 would mean

The completion-latch primitive class would survive (mechanisms (b), (c), (d), (f) are independent), but the load-bearing Lerosey-2007 classical-EM existence proof would be empirically distinguished from the GWC substrate regime. This is a meaningful narrowing: either the GWC cavity geometries are too small / too lossy / too non-chaotic to host the time-reversal-mirror mechanism, or the FDTD numerical regime (float32, finite duration, discrete probes) doesn't reach the Fink-Lerosey fidelity floor. The retraction protocol per [[feedback_intellectual_honesty_first]] is: report the test as run, report the null with all four observable values, and explicitly state which mechanism in the table §4 the result has and has not constrained.

---

## 6. What Thread 20 falsified vs what remains open — explicit list

### Falsified by Thread 20 (mechanism (a), under specified conditions)

- **Spatial-asymmetric-absorption mechanism** (single-vertex late-time energy as post-selection criterion, joint-mode-peak phase as conditional readout, on the 750-config BOX-2 phase-preserving pickle, with drive-controlled permutation null and Bonferroni-corrected α = 0.0083 across six simultaneous tests).
- **Topology-resolved variants of (a)** at the same parameter set: aperture, near_field, shared_wall all return null after drive control.
- **Time-reversed correlation as a substrate signature** (delta_peak_lag_ratio is 100% drive-protocol-determined, identical to 3 sig figs across topologies and shape pairs — see finding doc 41 Result 1).
- **High-N-prism (11-fold, 13-fold) inflated naive kA signal** (apparent strong signal collapses under drive control to noise-floor levels — finding doc 41 Result 4).

### Untested and explicitly open

- **(b) Joint final-time vertex-energy parity post-selection** — directly computable from existing 750-config pickle with drive-controlled null protocol.
- **(c) Phase-correlated coupling / bonding-antibonding selection** — directly computable from existing pickle; this is the R-15 phase-vs-spiral-angle reconciliation hypothesis (`physics/coupling_angles_reconciliation.md`).
- **(d) Group-delay / weak-value tunneling-time** — testable on T-B2-7 BC-Trap-Composite ARM-3 phase-aware extension; not yet on JJ-CL pickle but the persisted complex FFT supports it.
- **(e) Active time-reversal-mirror (Fink-Lerosey)** — pre-registered as JJ-CL-1 (§5); ~6 hr FDTD per shape; QUEUED-HETZNER.
- **(f) Wheeler-Feynman engineered absorber-boundary asymmetry** — pre-registered as JJ-CL-2 (T-B2-9), BOX-2 wave-2 slot 3/3.
- **Alternative postselection criteria on JJ-CL pickle** beyond (b) and (c) — flagged in finding doc 41 §Active pursuit as gated on user direction.

### Not constrained either way

- Whether the small drive-controlled signals (shared_wall kB p = 0.025, near_field kB p = 0.068, aperture kB p = 0.060 in finding doc 41 Result 2) are tail observations of the multi-comparison null OR genuine small effects below the 750-config statistical sensitivity. A larger config count or a tighter post-selection projector could distinguish these.

---

## 7. Connection to R-12 (spiral angle) and R-15 (phase-vs-spiral angle)

### R-12 — the spiral-angle metric (`physics/c_potential_metric.md`)

R-12 defines the C_potential coordinate as a logarithmic spiral with K-arity-determined pitch, where each shape sits at radial coordinate r_shape = F_TRUE_shape / F_REF and angular coordinate θ_shape = 2π · log_τ_K(r_shape / r_0). Two shapes have an angular separation Δθ_AB along the K-nacci spiral. R-12 is a *single-cavity* metric — it characterizes where each shape is in C_potential independent of any coupling partner.

### R-15 — the phase-vs-spiral-angle reconciliation hypothesis (`physics/coupling_angles_reconciliation.md`)

R-15 asks whether the **phase angle φ_BA** between cavity-A and cavity-B at the joint-mode peak (a per-pair coupling observable directly extractable from the 750-config phase-preserving pickle) is the same object as the **spiral angle Δθ_AB** (a per-pair geometric prediction computed from single-cavity F_TRUE values). The hypothesis: there exists a topology-specific function f_topo such that φ_BA = f_topo(Δθ_AB, compat_freq_AB).

### Does TSVF predict R-15's reconciliation?

**Yes, conditionally.** Under TSVF mechanism (c) (phase-correlated coupling / bonding-antibonding selection), the joint-mode phase φ_BA serves directly as the post-selection projector ⟨φ_f|: a config is BONDING-selected if φ_BA ∈ [−π/8, +π/8] and ANTIBONDING-selected if φ_BA ∈ [π − π/8, π + π/8]. The post-selection ensemble is the set of (A, B) configurations that achieve the matching phase relationship at the joint mode. The TSVF-conditional observable is then the spatial / spectral fingerprint distribution within each phase bucket.

R-15's hypothesis says that φ_BA is (up to topology-specific sign) the same object as Δθ_AB. Under TSVF, this becomes a sharp prediction:

> **TSVF mechanism (c) hypothesis (R-15 reframing):** the post-selection projector "φ_BA falls in the BONDING window" selects exactly the (A, B) configurations whose spiral angle Δθ_AB satisfies the bonding criterion defined by R-12's f_topo function for the relevant topology. The conditional fingerprint within this bucket should then exhibit the *substrate-side completion-latch* signature that mechanism (a) failed to find under the single-vertex-energy projector.

**This makes R-15 a TSVF-class test in the technical sense.** Running R-15's correlation analysis between φ_BA and Δθ_AB (the `scripts/r15_reconcile_phase_spiral_angles.py` work pre-registered in `physics/coupling_angles_reconciliation.md`) provides exactly the post-selection mechanism that Thread 20 did not run, and it does so on existing data with no new FDTD.

**Predicted under TSVF mechanism (c) + R-12:** if the correlation φ_BA = f_topo(Δθ_AB) holds for aperture topology (single-path, predicted identity-like mapping per R-15) and inverts for near_field/shared_wall topologies (multi-path, predicted slope inversion per HPC-014), then:

1. The substrate IS hosting a completion-latch under mechanism (c) (phase-correlated coupling);
2. The Thread 20 null on mechanism (a) is *not* a class-level falsification but a wrong-projector falsification — consistent with the methodological reading we've already enforced;
3. The compiler primitive `LATCH_ON_MATCH` (per finding doc 20 §Compiler implications) becomes implementable using φ_BA as the match-detect operator and Δθ_AB as the precomputed match-target.

If the correlation is null: the two angles are independent (the R-12 + R-13 2-axis prediction surface is necessary, not redundant), AND mechanism (c) is added to the falsified list. The class still survives via mechanisms (b), (d), (e), (f).

---

## 8. Honest-negative protections — at least 3 failure modes and reporting protocol

Per [[feedback_findings_documentation_protocol]] and the discipline established in finding doc 41, this section enumerates pre-registered failure modes and what we report in each.

### Failure mode 1 — All TSVF mechanisms return null

**Definition:** JJ-CL-1 (mechanism (e)) HONEST_NEGATIVE per §5 thresholds AND JJ-CL-2 (mechanism (f)) HONEST_NEGATIVE per the queued T-B2-9 protocol AND the R-15 / mechanism (c) reconciliation analysis returns null correlation across all three topologies AND any future analyses on mechanisms (b) and (d) return null.

**What we report:** "The completion-latch primitive class is *empirically falsified* in the GWC linear-Maxwell substrate at the executed cavity / drive / probe configurations tested through 2026-XX-XX. The Lerosey 2007 classical-EM existence proof remains valid in its original substrate (2.45 GHz chaotic cavity, multi-element antenna array); the GWC cavity / driver / probe regime does not host the mechanism. Architectural impact: the primitive class is dropped from the GWC memory-primitive enumeration; the 4-class set ({fixed-point trap (orphaned), envelope-lock register (validated, prism_7fold near_field), multi-state cycle (falsified noise-control), directional channel (open)}) does not gain a fifth member through the completion-latch path."

Per [[feedback_intellectual_honesty_first]]: this is a clean negative; report it as such. No partial-survival language unless data supports it.

### Failure mode 2 — A single mechanism survives, others fail

**Definition:** Exactly one of {(b), (c), (d), (e), (f)} passes its pre-registered threshold; the others return null.

**What we report:** "Mechanism X within the completion-latch primitive class is empirically supported in the GWC substrate; mechanisms Y, Z return null at the executed configurations. The class is *narrowed*, not falsified; the architectural surface area is mechanism X only. Compiler primitive language for `LATCH_ON_MATCH` is constrained to mechanism X's operational regime; engineering implications for non-X mechanisms are dropped."

Critical discipline: the surviving mechanism's effect size, drive-controlled significance, and (per [[feedback_analysis_documentation_protocol]]) full per-parameter reproducibility table are reported alongside the null results for the failed mechanisms. No marginal-survival language.

### Failure mode 3 — JJ-CL-1 passes but R-15 / mechanism (c) returns null (mechanism mismatch)

**Definition:** The Fink-mirror focusing observables in §5 pass their thresholds (mechanism (e) confirmed) BUT the phase-vs-spiral-angle correlation in R-15 returns null across all three topologies (mechanism (c) falsified).

**What we report:** "Mechanism (e) — active time-reversal-mirror — is empirically supported in the GWC substrate (Lerosey 2007 ports cleanly). Mechanism (c) — phase-correlated coupling — is independently falsified at the existing 750-config pickle resolution. The two mechanisms are TSVF-separable; mechanism (e)'s success does not require mechanism (c) to also hold. The completion-latch primitive class is reduced to its active-mechanism subset; the passive-substrate-signature variant is empirically absent."

Architectural impact: the `LATCH_ON_MATCH` primitive requires the active record-and-rebroadcast protocol (not a passive single-cavity dynamic); GWC compiler ISA reflects this in the primitive's signature.

### Failure mode 4 — Statistical multi-comparison contamination

**Definition:** When mechanisms (b), (c), (d), (e), (f) are tested across multiple topologies, shapes, drive buckets, and observables, the simultaneous-test count grows. Apparent positive signals at p < 0.05 in any single bucket are unreliable without Bonferroni or analogous correction.

**What we report:** Every mechanism-positive claim must specify (i) the corrected α threshold (typically Bonferroni-corrected α / N_simultaneous_tests), (ii) the unconditional and conditional ensemble sizes, (iii) the drive-controlled permutation null result. Any apparent signal that passes uncorrected α = 0.05 but fails corrected α is reported as "consistent with multi-comparison-null tail" per the standing protocol from finding doc 41.

Critical reproducibility hook (per [[feedback_analysis_documentation_protocol]]): every analysis script in this family must persist the full permutation-null distribution as a JSON-array sidecar to the headline result, so re-analyses can re-derive corrected p-values without re-running the FDTD.

---

## 9. Sources

### External (already locked in `tests/lookup_findings/BIBLIOGRAPHY.md`)

- `[ref:aharonov-bergmann-lebowitz-1964]` Aharonov, Y., Bergmann, P. G. & Lebowitz, J. L., "Time Symmetry in the Quantum Process of Measurement," *Phys. Rev.* 134, B1410–B1416 (1964). **Load-bearing** for the two-state-vector apparatus definition in §1, §2.
- `[ref:aharonov-vaidman-1990]` Aharonov, Y. & Vaidman, L., "Properties of a quantum system during the time interval between two measurements," *Phys. Rev. A* 41, 11–20 (1990). **Load-bearing** for the conditional-ensemble formal apparatus and the construction of weak values in §2 row 3.
- `[ref:wheeler-1978-delayed-choice]` Wheeler, J. A., "The Past and the Delayed-Choice Double-Slit Experiment" (1978). **Load-bearing** for the operational scaffold (configure-readout-during-transit) in §1, §4 row (e).
- `[ref:jacques-2007-delayed-choice]` Jacques, V. et al., "Experimental Realization of Wheeler's Delayed-Choice Gedanken Experiment," *Science* 315, 966–968 (2007). **Load-bearing** for the closed-loophole experimental existence of delayed-choice protocols at room-temp optical regime; methodological model for the JJ-CL-1 pre-registration.
- `[ref:lerosey-2007-time-reversal]` Lerosey, G., de Rosny, J., Tourin, A. & Fink, M., "Focusing Beyond the Diffraction Limit with Far-Field Time Reversal," *Science* 315, 1120–1122 (2007). **Load-bearing** for the classical-EM existence proof in the GWC regime (2.45 GHz, chaotic cavities); pre-registered template for JJ-CL-1's primary observables in §5.
- `[ref:fink-1992-time-reversal]` Fink, M., "Time reversal of ultrasonic fields. I. Basic principles," *IEEE Trans. Ultrason. Ferroelectr. Freq. Control* 39, 555–566 (1992). Foundational time-reversal-mirror principle for §4 row (e).
- `[ref:wheeler-feynman-1945]` Wheeler & Feynman, "Interaction with the Absorber as the Mechanism of Radiation," *Rev. Mod. Phys.* 17, 157 (1945). Classical-EM scaffolding for the destination-as-load-bearing-boundary picture in §1, §4 row (f).
- `[ref:wheeler-feynman-1949]` Wheeler & Feynman, "Classical Electrodynamics in Terms of Direct Interparticle Action," *Rev. Mod. Phys.* 21, 425 (1949). Companion to `[ref:wheeler-feynman-1945]` for the half-retarded-plus-half-advanced apparatus.
- `[ref:cramer-1986]` Cramer, J. G., "The Transactional Interpretation of Quantum Mechanics," *Rev. Mod. Phys.* 58, 647 (1986). Transactional-interpretation framing of completion-latch (offer-wave + confirmation-wave handshake). Referenced for §1 motivation; not load-bearing for any specific prediction.
- `[ref:steinberg-weak-meas]` Steinberg's group, weak-measurement / anomalous-trajectory measurements. **Load-bearing** for §4 row (d) mechanism (group-delay / weak-value tunneling-time).
- `[ref:steinberg-1993-photon-tunneling-time]` Steinberg, Kwiat, Chiao, "Measurement of the single-photon tunneling time," *Phys. Rev. Lett.* 71, 708 (1993). Companion experimental result for §4 row (d) referenced via finding doc 26.

### Internal (GWC project documents)

- `tests/lookup_findings/41_thread20_postselection_phase_aware_2026-05-15.md` — Thread 20 HONEST_NEGATIVE on spatial-asymmetric-absorption mechanism (a). **Direct input to §3, §4 row (a), §6 (falsified list).**
- `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` — Completion-latch primitive class lit review and mechanism enumeration. **Direct input to §4 mechanism table and the class-survival argument.**
- `tests/lookup_findings/26_photon_tunneling_as_compute_primitive_2026-05-14.md` — Establishes Steinberg weak-value tunneling-time as published TSVF precedent (referenced in §4 row (d)).
- `physics/c_potential_metric.md` — R-12 spiral-angle metric definition. **Direct input to §7.**
- `physics/coupling_angles_reconciliation.md` — R-15 phase-vs-spiral-angle hypothesis. **Direct input to §7 reframing of R-15 as TSVF mechanism (c) test.**
- `tests/PRE_PLANNED_ANALYSES.md` rows T-B1-3, T-B2-9 — JJ-CL-1 (T-7) and JJ-CL-2 pre-registrations. **Direct input to §5 and §4 row (f).**

### Citation map for this doc → external (append to BIBLIOGRAPHY `Used in:` lists on next maintenance pass)

Append `tsvf_jj_cl_formalism.md` to the `Used in:` lists of:

- `[ref:aharonov-bergmann-lebowitz-1964]`
- `[ref:aharonov-vaidman-1990]`
- `[ref:wheeler-1978-delayed-choice]`
- `[ref:jacques-2007-delayed-choice]`
- `[ref:lerosey-2007-time-reversal]`
- `[ref:fink-1992-time-reversal]`
- `[ref:wheeler-feynman-1945]`
- `[ref:wheeler-feynman-1949]`
- `[ref:cramer-1986]`
- `[ref:steinberg-weak-meas]`
- `[ref:steinberg-1993-photon-tunneling-time]`

No new external slugs introduced by this doc.

---

## 10. Cross-references

- `[[project_completion_latch_primitive]]` — primary project memory; this doc operationalizes its mechanism-class methodology in TSVF language.
- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — methodology rule licensing the TSVF engagement on architectural / experimental merits.
- `[[feedback_intellectual_honesty_first]]` — discipline for the FALSIFIED/UNTESTED distinction enforced throughout §3, §4, §6.
- `[[feedback_findings_documentation_protocol]]` + `[[feedback_analysis_documentation_protocol]]` — structural protocol for this doc and any downstream analysis docs that consume its mechanism table.
- R-12 → `physics/c_potential_metric.md` — spiral-angle metric; input to §7.
- R-15 → `physics/coupling_angles_reconciliation.md` — phase-vs-spiral-angle reconciliation; reframed as TSVF mechanism (c) test in §7.
- T-7 (JJ-CL-1 active test) → `tests/PRE_PLANNED_ANALYSES.md` T-B1-3, sub-test `test_jj_cl_1_fink_mirror` — Fink-mirror; mechanism (e) test pre-registered in §5.
- T-B2-9 (JJ-CL-2 absorber-asymmetry) → `tests/PRE_PLANNED_ANALYSES.md` T-B2-9 — Wheeler-Feynman absorber-boundary; mechanism (f) test.
- Finding doc 41 → `tests/lookup_findings/41_thread20_postselection_phase_aware_2026-05-15.md` — Thread 20 result; mechanism (a) FALSIFIED.
- Finding doc 20 → `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` — lit review establishing the class.
- Finding doc 26 → `tests/lookup_findings/26_photon_tunneling_as_compute_primitive_2026-05-14.md` — Steinberg TSVF precedent for mechanism (d).

---

## 11. Status summary (for downstream callers)

- **Surviving mechanism candidates** within the completion-latch primitive class as of 2026-05-15: (b) joint-vertex-parity postselection, (c) phase-correlated coupling / bonding-antibonding selection, (d) group-delay / weak-value tunneling-time, (e) active time-reversal-mirror (Fink/Lerosey), (f) Wheeler-Feynman absorber-boundary asymmetry. **Five mechanisms UNTESTED; class status OPEN.**
- **Killed mechanism candidate**: (a) spatial-asymmetric-absorption with single-vertex top-quartile postselection at the 750-config BOX-2 substrate regime, under drive-controlled Bonferroni-corrected α = 0.0083. **One mechanism FALSIFIED; class status OPEN (one falsification does not kill the class).**
- **JJ-CL-1 pre-registered TSVF observables (§5):** A_peak (focusing peak amplitude), F_spat (spatial fidelity), F_temp (temporal fidelity), R_check (substrate-reciprocity check), τ_g (weak-value group-delay; secondary). HONEST_NEGATIVE composite flag = all four primary observables below threshold.
- **R-15 reframing (§7):** R-15's phase-vs-spiral-angle correlation analysis is a TSVF mechanism-(c) test on existing data. Predicted positive: aperture topology has identity-like φ_BA ≈ Δθ_AB; multi-path topologies (near_field, shared_wall) have slope inversion. Predicted negative: null correlation → mechanism (c) falsified, class still open via (b)(d)(e)(f).
- **Honest-negative protections (§8):** four pre-registered failure modes, each with explicit reporting language and architectural impact statement.
