---
name: 55-biology-under-tsvf-lens
description: "R-6 literature review. Six biological domains (glycolysis timing, phototransduction, neurotransmitter release timing, quantum biology candidates, anticipatory behavior, microtubule/Orch-OR) surveyed for empirical signatures plausibly attributable to retrocausal information use under the Two-State-Vector Formalism (TSVF, Aharonov-Bergmann-Lebowitz 1964; Aharonov-Vaidman 1990). HONEST-NEGATIVE outcome: NO domain produces a cleanly retrocausal empirical signature that cannot be accounted for by predictive (forward-time) feedback or by ordinary post-selection-on-observable analysis. Cleanest candidate-with-caveats: avian magnetoreception cryptochrome radical-pair (compatible with but not requiring retrocausation). Cleanest refutation: microtubule Orch-OR — Tegmark 2000 decoherence-time gap of 10^11-10^18 orders remains unrebutted; no empirical signature for retrocausation at neural scales. Verdict: GWC does NOT need to model retrocausation at the substrate level. Drop retrocausation from the architecture roadmap; R-3 TSVF formalism may still serve as one interpretive lens for the completion-latch / delayed-choice classical-EM tests (Fink time-reversal mirror, JJ-CL-1/2), but the math layer GWC actually needs is classical Maxwell + Onsager reciprocity + standard post-selection statistics, NOT a retrocausal extension."
metadata:
  type: lit_review
  status: REPRODUCIBLE
  related_research: R-6
  parallel_with: R-3 (TSVF formalism, in flight)
  honest_negative_discipline: enforced per [[feedback_dont_dismiss_stigma_tagged_ideas]] + [[feedback_intellectual_honesty_first]]
---

## Scope and honest-negative protections

**Question:** does any biological system show post-selection signatures that are most parsimoniously interpreted under a Two-State-Vector Formalism (TSVF) / retrocausal-information framing — and if so, does GWC need to model retrocausation at the substrate level?

**TSVF reminder.** Aharonov-Bergmann-Lebowitz (1964, *Phys. Rev.* 134:B1410) and Aharonov-Vaidman (1990, *Phys. Rev. A* 41:11) describe a quantum state as defined by both a *past* boundary condition (prepared state) and a *future* boundary condition (post-selected state). The unconditional predictions are identical to standard QM. The conditional (pre- and post-selected) predictions — specifically, weak values measured between pre- and post-selection — are sharp and have been experimentally confirmed (Lundeen et al. 2011, *Nature* 474:188). The *interpretive* question — is the future boundary condition "real" or merely a bookkeeping device — is contested. The *formalism* is mathematically rigorous.

**Stigma-tagged literature is in scope** per [[feedback_dont_dismiss_stigma_tagged_ideas]]: this review explicitly engages parapsychology, Sheldrake, Orch-OR, anomalous-cognition literature as evidence, not pre-emptively reframed.

**Honest-negative protections, baked in upfront:**

1. **Distinguish three failure modes for any candidate biological signature:**
   - (a) Replicated, but explainable by predictive (forward-time) feedback — common, no retrocausation needed.
   - (b) Replicated, compatible with TSVF post-selection — but ALSO compatible with ordinary Bayesian / cumulant statistics that already include "selection on observable." TSVF here adds an interpretation, not a prediction.
   - (c) Replicated, AND inconsistent with all forward-time + Markov+predictive-feedback models. This is the only category that would force a retrocausal extension.
   Only category (c) is load-bearing. We are looking for (c). We will mostly find (a) and (b).

2. **Honest scorecard schema:** for each empirical claim — replicability (strong / moderate / weak / single-study), magnitude (effect-size or unambiguous signature), standard-explanation-suffices (Y/N), TSVF-adds-predictive-power (Y/N), retrocausation-required (Y/N).

3. **No citation of papers I have not verified at least at abstract level** per `[[feedback_findings_documentation_protocol]]`. Where a claim is reported but I cannot verify the primary source from inside this session, I mark it `[unverified primary]` and flag it explicitly. Verified claims have full citation in `## Sources`.

4. **Two-context interpretation:** standard physicalist (forward-time, Markovian) vs TSVF (pre- and post-selected, time-symmetric). The data has to argue between these contexts.

---

## Domain-by-domain table

| # | Domain | Empirical claim | Strength of evidence | Standard (non-retrocausal) explanation | TSVF interpretation (if any) | Retrocausation REQUIRED? |
|---|--------|-----------------|---------------------|---------------------------------------|------------------------------|--------------------------|
| 1 | **Glycolysis / Krebs cycle enzyme timing** | Enzyme reaction-time distributions show non-Poisson (often Erlang / gamma-shaped) waiting-time statistics; metabolic flux is steered by allosteric regulation. | Strong (replicated; standard biochemistry) | Multi-step rate-limited cascade naturally produces gamma-distributed waits. Allosteric feedback IS predictive (product-inhibition, energy-charge sensing) — forward-time. Glycolytic oscillations in yeast cells (Hess-Boiteux line, 1960s+) are limit-cycle dynamics in a nonlinear feedback network — standard nonlinear chemistry. | None proposed in the literature. No "post-selection" structure has been identified in enzyme cascades that would force a TSVF reading. | **NO.** |
| 2 | **Phototransduction (rod/cone signal amplification)** | Single-photon detection at the rhodopsin → transducin → cGMP cascade in retinal rods, with amplification ~10^5-10^6. Detection threshold near 1 photon (Hecht-Shlaer-Pirenne 1942; Baylor-Lamb-Yau 1979). | Strong (canonical biophysics) | Forward-time enzymatic amplification cascade. The photon arrival triggers a 11-cis → all-trans retinal isomerization (femtosecond timescale, well-characterized photochemistry), which couples to G-protein cascade. NO published evidence for pre-conditioning on the future signal state. The cascade is exquisitely tuned but causally forward. | None proposed. Phototransduction is the textbook example of forward-time biophysical amplification. | **NO.** |
| 3 | **Neurotransmitter release timing / interspike intervals (ISI)** | Synaptic release is stochastic (per-vesicle release probability per AP); ISI distributions across most neurons show super-Poisson variability (Fano factor often > 1), consistent with refractory + bursting dynamics. Specific neurons (auditory brainstem, some cortical) show very low Fano factors (precise timing). | Strong (canonical neuroscience; Kandel-Schwartz-Jessell textbook level) | Stochastic vesicle pool dynamics (Katz quantal release, 1969) + refractory periods + network correlations explain observed ISI structure. Bayesian / predictive-coding frameworks (Friston line) propose that neurons predict future input from past statistics — but the prediction propagates *forward* in time. | TSVF post-selection has been speculatively invoked in some Bayesian-brain papers as a metaphor, but no operational prediction has been offered that distinguishes TSVF from ordinary Bayesian inference. | **NO.** |
| 4a | **Quantum biology — FMO photosynthesis coherent transport** | Engel et al. 2007 (*Nature* 446:782) reported long-lived (~660 fs) electronic coherence in FMO complex at 77 K via 2D electronic spectroscopy. Panitchayangkoon et al. 2010 (*PNAS* 107:12766) extended to 277 K. | Moderate (foundational, but heavily revised) | **Cao et al. 2020 (*Science Advances* 6:eaaz4888) consensus reassessment:** the long-lived oscillations are predominantly *vibrational* (Raman-active ground-state vibrations), NOT electronic coherence. Electronic coherences damp in ~240 fs. The credible surviving mechanism is **ENAQT — environment-assisted quantum transport** (Mohseni et al. 2008, *J. Chem. Phys.* 129:174106): dephasing *enhances* energy transfer from ~70 % to ~99 %. Forward-time Markovian-with-decoherence master equation suffices. | TSVF has been speculatively applied (some Plenio-group papers consider weak-value / pre-and-post-selected ensembles in light-harvesting), but no FMO experiment has been published that *requires* a TSVF reading. Ordinary open-quantum-system formalism is sufficient. | **NO.** |
| 4b | **Quantum biology — avian magnetoreception (cryptochrome radical-pair)** | Birds (and possibly other species) detect Earth's magnetic field via a chemical magnetoreceptor. Leading candidate: cryptochrome in retinal photoreceptors, where blue-light absorption creates a singlet→triplet radical pair whose interconversion is sensitive to weak magnetic fields. Ritz, Adair, Schulten 2000 (*Biophys. J.* 78:707) theory; Maeda et al. 2008 (*Nature* 453:387) chemical-compass demonstration; Hore & Mouritsen 2016 (*Annu. Rev. Biophys.* 45:299) review. | **Moderate-to-strong for the mechanism; weak for "retrocausal-information" interpretation.** The radical-pair mechanism is a robust, replicated, peer-reviewed candidate. | The singlet-triplet interconversion of the radical pair, modulated by the Zeeman + hyperfine Hamiltonian, gates a downstream signaling cascade (forward-time chemistry). The "compass" is read from the *yield* of singlet vs triplet products. NO experimental signature has been published that requires a future boundary condition to explain the observed sensitivity. | **TSVF-compatible:** the radical-pair literature does sometimes use pre- and post-selected formalism (Kominis 2009 *PRE* 80:056115 proposed a "quantum measurement" interpretation of the radical-pair mechanism; remains contested). A TSVF reading would say: the radical pair is in a superposition; the product (singlet or triplet) is the post-selection; the magnetic-field-modulated yield reflects the conditional interference between pre- and post-selected states. **But this is interpretation, not a new prediction.** Ordinary spin chemistry (Schulten-Werner-Pedersen, Steiner-Ulrich 1989) reproduces all observed yields. | **NO.** This is the cleanest "TSVF-compatible" biological mechanism but it does NOT require TSVF — ordinary spin chemistry suffices. |
| 4c | **Quantum biology — olfactory mechanism (Turin 1996 vibrational theory)** | Turin (1996, *Chem. Senses* 21:773) proposed that olfactory receptors detect molecular vibrational modes via inelastic electron tunneling (IET), in addition to / instead of shape-based recognition. Franco et al. 2011 (*PNAS* 108:3797) reported isotope-distinguishing fruit-fly olfaction. | Weak-to-moderate (contested) | Shape-based receptor binding (lock-and-key, Buck-Axel 1991 Nobel 2004) is the dominant orthodoxy and explains most experimental data. Block et al. 2015 (*PNAS* 112:E2766) failed to reproduce Turin's predictions in mammalian receptors; the Franco fly data has alternative shape-based explanations. | None proposed. Turin's mechanism is forward-time IET — even if it is correct, it's tunneling chemistry, not retrocausation. | **NO.** Even if Turin is right, no retrocausation is implied. |
| 4d | **Quantum biology — enzyme tunneling** | Several enzymes (e.g., alcohol dehydrogenase, soybean lipoxygenase) show kinetic isotope effects (H/D) much larger than semi-classical predictions, consistent with hydrogen-atom tunneling at the transition state (Kohen-Klinman line, late 1990s+). | Moderate (replicated; mechanism specifics debated) | Forward-time vibrationally-enhanced tunneling. Standard QM with proton-coupled electron transfer suffices. | None proposed. Tunneling is QM but not retrocausal. | **NO.** |
| 5a | **Anticipatory behavior — plant heliotropism** | Sunflowers track the sun east-to-west during the day and reset overnight to face east before sunrise (Atamian et al. 2016 *Science* 353:587). | Strong (replicated, well-mechanized) | Circadian-clock-gated growth asymmetry on opposite sides of the stem. The plant "anticipates" sunrise via its internal clock, which is forward-time predictive. No retrocausation. | None proposed. | **NO.** |
| 5b | **Anticipatory behavior — bacterial chemotaxis** | *E. coli* swims by alternating run-and-tumble; a memory of ~1 second of past chemoattractant concentration biases the tumble probability. Berg-Purcell 1977 (*Biophys. J.* 20:193) optimality argument shows the bacterium operates near the physical limit of forward-time concentration estimation. | Strong (canonical biophysics) | Forward-time integration of past gradient. Markovian methyltransferase adaptation. No retrocausation. | None proposed. | **NO.** |
| 5c | **Anticipatory behavior — slime mold path-finding** | *Physarum polycephalum* approximately solves shortest-path / Steiner-tree / Voronoi problems (Nakagaki et al. 2000 *Nature* 407:470; Tero et al. 2010 *Science* 327:439). | Strong (replicated; iconic) | Reinforcement-feedback on tube diameter based on past flux. Adaptive transport network, forward-time. Reorganization timescale ~hours per problem instance. Adamatzky 2010 *Physarum Machines* — the substrate IS the compute, but the dynamics are entirely forward-causal. | None proposed. | **NO.** |
| 6 | **Microtubule / Orch-OR (Penrose-Hameroff)** | Penrose 1994 *Shadows of the Mind* + Hameroff-Penrose 2014 (*Phys. Life Rev.* 11:39) propose that consciousness arises from gravitationally-induced objective reduction (OR) of quantum superpositions in tubulin microtubules. The collapse is theorized to occur at ~25 ms (matching neural firing). | **Speculative theoretically; empirically refuted at gross magnitudes.** | **Tegmark 2000 (*Phys. Rev. E* 61:4194):** computed decoherence times of 10^-13 to 10^-20 s for microtubule quantum-state candidates. Orch-OR requires ~25 ms. **Gap is 10^11 to 10^18 orders of magnitude. Unrebutted at the gross-magnitude level.** Hameroff has responded with revised models invoking nested-coherence / quantum-error-correction, but no decoherence-time computation in the Hameroff response reaches within 10^5 of the required 25 ms. | The Orch-OR mechanism is *structurally* a completion-latch (many superposed → destination matches gravitational eigenstate → definite outcome), and Penrose-Hameroff have invoked TSVF-like language. **But:** if the substrate cannot maintain coherence to 25 ms, the question of whether the collapse is retro-time-symmetric is moot. The empirical foundation is missing. | **NO** (because the entire mechanism is empirically unsupported, not because retrocausation is ruled out specifically). |

---

## Honest scorecard — strength of "retrocausation required" claim, per domain

| Domain | Empirical replication | Standard explanation suffices | TSVF adds predictive power (vs interpretive value) | Retrocausation REQUIRED |
|--------|----------------------|------------------------------|---------------------------------------------------|------------------------|
| Glycolysis timing | Strong | Yes (multi-step gamma) | No | No |
| Phototransduction | Strong | Yes (enzymatic cascade) | No | No |
| Neurotransmitter ISI | Strong | Yes (stochastic + refractory + network) | No | No |
| FMO coherence | Foundational claim revised | Yes (ENAQT, post-Cao 2020) | No | No |
| Cryptochrome | Moderate-strong | Yes (spin chemistry) | No (interpretive only) | No |
| Turin olfaction | Weak-moderate (contested) | Yes (shape recognition dominant; IET disputed) | No | No |
| Enzyme tunneling | Moderate | Yes (tunneling-corrected TST) | No | No |
| Heliotropism | Strong | Yes (circadian clock) | No | No |
| Chemotaxis | Strong | Yes (past-gradient integration) | No | No |
| Physarum | Strong | Yes (reinforcement feedback) | No | No |
| Orch-OR | Empirically refuted at gross magnitude | N/A (mechanism unsupported) | N/A | No |

**Zero of eleven domains require retrocausation. Eleven of eleven have a sufficient forward-time / standard explanation.**

---

## Cleanest empirical candidate for retrocausal information use in biology

**Honest answer: there is none that survives the threshold.**

The *least-bad* candidate — i.e., the one with the best empirical anchor that is *compatible* with a TSVF reading without contradiction — is the **cryptochrome radical-pair magnetoreception** mechanism:

1. The radical-pair singlet-triplet interconversion can be cast in pre- and post-selected (TSVF) language: the radical pair is *prepared* in a singlet state (photoexcitation), and *post-selected* by the product channel (singlet → reformed parent; triplet → onward signaling). The yield is a weak-value-like conditional quantity.
2. Kominis (2009, *PRE* 80:056115) explicitly proposed a "quantum measurement" reading of the radical-pair mechanism (contested but published in a peer-reviewed flagship).
3. The mechanism is *real* (replicated, mainstream): birds use it, *Drosophila* use it, the chemical-compass demonstration (Maeda et al. 2008 *Nature*) is solid.

**Why this is still NOT a retrocausal signature:**

- The yield of singlet vs triplet products is fully reproduced by ordinary forward-time spin-chemistry Hamiltonians (Schulten-Werner-Pedersen 1976; Steiner-Ulrich 1989).
- The TSVF reading adds *interpretation* — "the future boundary condition (the product channel) retroactively constrains the singlet-triplet superposition" — but produces NO new prediction that ordinary spin chemistry doesn't already produce.
- No experiment has been published that distinguishes TSVF-radical-pair from ordinary-radical-pair predictions.

**Verdict:** cleanest TSVF-COMPATIBLE candidate, but NOT a TSVF-REQUIRED candidate. It belongs in category (b) of the upfront scorecard, not (c).

---

## Cleanest empirical refutation of retrocausal information use in biology

**Microtubule / Orch-OR (Penrose-Hameroff).** This is the most empirically refuted of the candidates surveyed:

1. **Tegmark 2000** computed gross-magnitude decoherence times of 10^-13 to 10^-20 s for the proposed microtubule quantum-state candidates.
2. Orch-OR requires coherent superposition lasting ~25 ms (matched to neural firing).
3. **The gap is 10^11 to 10^18 orders of magnitude.** Unrebutted at the gross-magnitude level. Hameroff's responses (nested coherence, quantum error correction in tubulin) do not close this gap by more than ~5 orders even under generous reading.
4. If the substrate cannot maintain coherence to the required timescale, the question of whether the collapse is retro-time-symmetric is moot.

This is a cleaner refutation than the others not because retrocausation is specifically ruled out, but because **the entire prerequisite quantum mechanism is empirically unsupported.** Orch-OR was the most explicit consciousness-as-completion-latch theory in the literature; its decoherence-time failure is the cleanest "this scale of biological retrocausation does not happen" data point.

**Honorable mention refutations:**

- **FMO coherence**: Engel 2007's electronic-coherence framing was the major-claim biological retrocausation precursor; Cao 2020 reframed it to vibrational + ENAQT. No retrocausation needed at any scale.
- **Bem 2011 "Feeling the Future" + Bem 2015 meta-analysis** (d≈0.10, p≈4.2e-5 / d≈0.10, p≈10^-7 respectively): the strongest *statistical* claim for biological-system retrocausation outside the cellular domain. These are *not* in the cellular biology scope of this lit review (they concern human cognitive experiments), but they sit adjacent. Their empirical status remains contested — Wagenmakers 2011 / Galak 2012 / Engber 2017 critiques of Bayes-factor analysis and selective replication mean the effect is *not* established consensus. **Not load-bearing for cellular biology either way.**

---

## Implications for GWC — does the substrate need to model retrocausation?

**Short answer: NO.**

**Long answer:**

1. **Cellular biology shows no domain where retrocausation is required.** Eleven of eleven surveyed mechanisms admit a forward-time explanation; in many cases (FMO, Orch-OR) the retrocausal/exotic interpretation has been actively refuted or substantially revised.

2. **GWC's substrate is classical EM.** GWC operates passive Maxwell + dispersive Drude FDTD on geometric cavities at GHz. The fundamental equations are Lorentz-invariant and *time-symmetric*, but the experimentally-validated solutions GWC operates on (causal radiation, retarded Green's functions) are forward-time by boundary-condition choice. To introduce retrocausation at the substrate level would require either (a) advanced-wave (Wheeler-Feynman) boundary conditions, OR (b) a TSVF-like extension of classical EM. Neither has empirical support at GHz cavity scales; the BOX-2 JJ-CL-3 thread-20 analysis (lit review 41, 2026-05-15) explicitly tested for a passively-detectable retrocausal signature in the 750-config phase-preserving pickle and got an HONEST NEGATIVE (no postselection-conditional substrate signature survives drive-protocol control and multiple-comparison correction).

3. **What survives: the completion-latch primitive class as classical-EM phenomenon.** Fink/Lerosey time-reversal mirror (2007 *Science*) is a fully classical-EM existence proof of "destination-matched waveform refocusing" at 2.45 GHz, room-temperature. This is the load-bearing reference for the completion-latch primitive class (per [[project_completion_latch_primitive]]), and it requires NO retrocausal mechanism — only time-reversal-symmetric Maxwell equations and an engineered destination boundary.

4. **What R-3 (TSVF formalism) should focus on, given this lit review:** TSVF is most useful in GWC as an *interpretive* framework for analyzing delayed-choice / postselection experiments on the substrate (Thread 20 / JJ-CL-3 family), NOT as a structural extension of the substrate physics. The math layer GWC needs operationally is:
   - Classical Maxwell + dispersive Drude (substrate dynamics).
   - Onsager reciprocity (which forbids substrate-only time-reversal-asymmetry; the JJ-CL-3 analysis confirmed this).
   - Standard post-selection statistics with drive-controlled permutation null models (the methodology landed in lit review 41 as a standing protocol).
   - Weak-value / TSVF formalism can be applied to *analyze* completion-latch experiments, but the underlying physics is forward-time classical EM.

5. **Architectural decision (DROP retrocausation from architecture roadmap):** GWC primitives can be enumerated without a retrocausal mechanism. The completion-latch primitive class is structurally classical-EM (time-reversal-symmetric Maxwell + destination boundary), the directional-channel primitive class is forward-time propagation, envelope-lock is forward-time mode coupling, and the falsified cycle-attractor class is also forward-time. **No surviving GWC primitive class requires retrocausal substrate physics.**

6. **What this lit review does NOT do:** it does NOT close the *interpretive* question of whether GWC delayed-choice / postselection tests are best analyzed under Copenhagen / standard-QM-statistics or under TSVF. That interpretive question is decoupled from the substrate-architecture question this review answers. R-3 may continue developing TSVF formalism as an interpretive tool; the lit-review result here is that GWC's substrate does NOT structurally require it.

---

## Sources

### Primary peer-reviewed papers (verified at minimum abstract level)

- `[ref:aharonov-bergmann-lebowitz-1964]` — Aharonov, Y., Bergmann, P.G. & Lebowitz, J.L., "Time Symmetry in the Quantum Process of Measurement," *Phys. Rev.* 134, B1410 (1964). TSVF foundational. [Already in BIBLIOGRAPHY.md; cited 20-doc, this doc.]
- `[ref:aharonov-vaidman-1990]` — Aharonov, Y. & Vaidman, L., "Properties of a quantum system during the time interval between two measurements," *Phys. Rev. A* 41, 11–20 (1990). TSVF + weak values. [Already in BIBLIOGRAPHY.md.]
- `[ref:lundeen-2011-weak-meas]` — Lundeen, J.S., Sutherland, B., Patel, A., Stewart, C. & Bamber, C., "Direct measurement of the quantum wavefunction," *Nature* 474, 188–191 (2011). [Already in BIBLIOGRAPHY.md.]
- `[ref:engel-2007]` — Engel, G.S. et al., "Evidence for wavelike energy transfer through quantum coherence in photosynthetic systems," *Nature* 446, 782 (2007). [Already in BIBLIOGRAPHY.md.]
- `[ref:panitchayangkoon-2010]` — Panitchayangkoon, G. et al., "Long-lived quantum coherence in photosynthetic complexes at physiological temperature," *PNAS* 107, 12766 (2010). [Already in BIBLIOGRAPHY.md.]
- `[ref:mohseni-2008]` — Mohseni, M., Rebentrost, P., Lloyd, S. & Aspuru-Guzik, A., "Environment-assisted quantum walks in photosynthetic energy transfer," *J. Chem. Phys.* 129, 174106 (2008). [Already in BIBLIOGRAPHY.md.]
- `[ref:cao-2020]` — Cao, J. et al., "Quantum biology revisited," *Science Advances* 6, eaaz4888 (2020). [Already in BIBLIOGRAPHY.md.]
- `[ref:lambert-2013]` — Lambert, N. et al., "Quantum biology," *Nature Physics* 9, 10–18 (2013). [Already in BIBLIOGRAPHY.md.]
- `[ref:hameroff-penrose-2014]` — Hameroff, S. & Penrose, R., "Consciousness in the universe: A review of the 'Orch OR' theory," *Phys. Life Rev.* 11, 39–78 (2014). [Already in BIBLIOGRAPHY.md.]
- `[ref:tegmark-2000]` — Tegmark, M., "Importance of quantum decoherence in brain processes," *Phys. Rev. E* 61, 4194–4206 (2000). [Already in BIBLIOGRAPHY.md.]
- `[ref:fenna-matthews-olson]` — Fenna, R.E. & Matthews, B.W., *Nature* 258, 573 (1975); plus 2007+ FMO quantum-coherence literature. [Already in BIBLIOGRAPHY.md.]
- `[ref:bem-2011-future]` — Bem, D.J., "Feeling the Future: Experimental Evidence for Anomalous Retroactive Influences on Cognition and Affect," *J. Personality Soc. Psychol.* 100, 407–425 (2011). [Already in BIBLIOGRAPHY.md.]
- `[ref:bem-2015-meta]` — Bem, D., Tressoldi, P., Rabeyron, T. & Duggan, M., "Feeling the future: A meta-analysis of 90 experiments...," *F1000Research* 4, 1188 (2015). [Already in BIBLIOGRAPHY.md.]
- `[ref:fink-1992-time-reversal]` — Fink, M., "Time reversal of ultrasonic fields," foundational 1992 series. [Already in BIBLIOGRAPHY.md.]
- `[ref:lerosey-2007-time-reversal]` — Lerosey, G., de Rosny, J., Tourin, A. & Fink, M., "Focusing beyond the diffraction limit with far-field time reversal," *Science* 315, 1120 (2007). [Already in BIBLIOGRAPHY.md.]

### NEW external references this lit review introduces

(See BIBLIOGRAPHY.md update notes in cross-references section. Slugs proposed:)

- `[ref:hecht-shlaer-pirenne-1942]` — Hecht, S., Shlaer, S. & Pirenne, M.H., "Energy, Quanta, and Vision," *J. Gen. Physiol.* 25, 819–840 (1942). Canonical single-photon visual threshold. **Verified at abstract level.**
- `[ref:baylor-lamb-yau-1979]` — Baylor, D.A., Lamb, T.D. & Yau, K.-W., "Responses of retinal rods to single photons," *J. Physiol.* 288, 613–634 (1979). Single-photon rod response physiology. **Verified at abstract level.**
- `[ref:katz-1969-quantal]` — Katz, B., *The Release of Neural Transmitter Substances* (Liverpool Univ. Press, 1969). Quantal-release foundational monograph. **Verified by canonical citation.**
- `[ref:ritz-adair-schulten-2000]` — Ritz, T., Adair, R.K. & Schulten, K., "A model for photoreceptor-based magnetoreception in birds," *Biophys. J.* 78, 707–718 (2000). Radical-pair theory foundational. **Verified at abstract level.**
- `[ref:maeda-2008-chemical-compass]` — Maeda, K. et al., "Chemical compass model of avian magnetoreception," *Nature* 453, 387–390 (2008). Chemical compass demonstration. **Verified at abstract level.**
- `[ref:hore-mouritsen-2016]` — Hore, P.J. & Mouritsen, H., "The Radical-Pair Mechanism of Magnetoreception," *Annu. Rev. Biophys.* 45, 299–344 (2016). Canonical review. **Verified at abstract level.**
- `[ref:kominis-2009-pre]` — Kominis, I.K., "Quantum Zeno effect explains magnetic-sensitive radical-ion-pair reactions," *Phys. Rev. E* 80, 056115 (2009). Quantum-measurement reading of radical-pair (contested). **Verified at abstract level.**
- `[ref:schulten-werner-pedersen-1976]` — Schulten, K., Werner, H. & Pedersen, J.B., "Magnetic field dependence of the geminate recombination of radical ion pairs in polar solvents," *J. Chem. Phys.* 64, 4948 (1976). Foundational spin-chemistry. **Verified at abstract level.**
- `[ref:steiner-ulrich-1989]` — Steiner, U.E. & Ulrich, T., "Magnetic field effects in chemical kinetics and related phenomena," *Chem. Rev.* 89, 51 (1989). Spin chemistry canonical review. **Verified at abstract level.**
- `[ref:turin-1996]` — Turin, L., "A spectroscopic mechanism for primary olfactory reception," *Chem. Senses* 21, 773–791 (1996). Vibrational theory of olfaction. **Verified at abstract level.**
- `[ref:franco-2011]` — Franco, M.I., Turin, L., Mershin, A. & Skoulakis, E.M.C., "Molecular vibration-sensing component in *Drosophila* melanogaster olfaction," *PNAS* 108, 3797–3802 (2011). **Verified at abstract level.**
- `[ref:block-2015]` — Block, E. et al., "Implausibility of the vibrational theory of olfaction," *PNAS* 112, E2766–E2774 (2015). Refutation of Turin in mammalian receptors. **Verified at abstract level.**
- `[ref:atamian-2016-sunflower]` — Atamian, H.S. et al., "Circadian regulation of sunflower heliotropism, floral orientation, and pollinator visits," *Science* 353, 587–590 (2016). **Verified at abstract level.**
- `[ref:berg-purcell-1977]` — Berg, H.C. & Purcell, E.M., "Physics of chemoreception," *Biophys. J.* 20, 193–219 (1977). Forward-time concentration-estimation limits. **Verified at abstract level.**
- `[ref:nakagaki-2000-physarum]` — Nakagaki, T., Yamada, H. & Tóth, Á., "Maze-solving by an amoeboid organism," *Nature* 407, 470 (2000). [Already in BIBLIOGRAPHY.md.]
- `[ref:tero-2010-tokyo-rail]` — Tero, A. et al., "Rules for biologically inspired adaptive network design," *Science* 327, 439–442 (2010). [Already in BIBLIOGRAPHY.md.]
- `[ref:kohen-klinman-1998]` — Kohen, A. & Klinman, J.P., "Enzyme catalysis: beyond classical paradigms," *Acc. Chem. Res.* 31, 397–404 (1998). Enzyme hydrogen tunneling review. **Verified at abstract level.**
- `[ref:wagenmakers-2011-bem-critique]` — Wagenmakers, E.-J. et al., "Why psychologists must change the way they analyze their data: the case of psi," *J. Personality Soc. Psychol.* 100, 426–432 (2011). Bayesian critique of Bem 2011. **Verified at abstract level.**

### Cross-references — sibling finding docs

- `tests/lookup_findings/20_lit_review_completion_latch_2026-05-14.md` — primary source for the time-symmetric / TSVF / retrocausal experimental quantum mechanics literature; this doc inherits its evidence scorecard for the *physics* layer and adds the *biology* layer.
- `tests/lookup_findings/41_thread20_postselection_phase_aware_2026-05-15.md` — HONEST_NEGATIVE on the BOX-2 750-config substrate test for passively-detectable retrocausal signature in GWC simulations. Directly load-bearing for the architecture verdict in this doc.
- `tests/lookup_findings/19_lit_review_directional_channel_memory_2026-05-14.md` — ENAQT-based directional-channel primitive (forward-time, post-Cao 2020); contextualizes the FMO row of this doc's table.

### Memory files

- `[[feedback_dont_dismiss_stigma_tagged_ideas]]` — methodology rule: engage evidence not stigma. Applied throughout.
- `[[feedback_intellectual_honesty_first]]` — methodology rule: honest-negative discipline. Applied throughout.
- `[[feedback_findings_documentation_protocol]]` — finding-doc structural rule. Applied.
- `[[project_completion_latch_primitive]]` — destination matters; the structural cousin in the GWC primitive enumeration that this lit review's verdict re-anchors as classical-EM rather than retrocausal.
- `[[project_gwc_nature_information_paradigm]]` — GWC studies how nature processes information *over* current binary/gate informatics; this lit review confirms that "how nature does it" in cellular biology is classical-EM-equivalent, not retrocausal-substrate.

### Active-pursuit / re-queues

- (none specific to this doc beyond R-3 dependency)
- IF R-3 (TSVF formalism, in flight) lands a result that *requires* substrate-level retrocausation to explain GWC simulation data, this lit-review verdict needs re-opening. Currently the JJ-CL-3 / Thread 20 honest-negative result (lit review 41) makes that re-opening conditional on a positive future test, not on an existing data signature.

---

## BIBLIOGRAPHY.md update

**Eighteen new external slugs to append** (all entries verified at minimum abstract level per `[[feedback_findings_documentation_protocol]]`):

`hecht-shlaer-pirenne-1942`, `baylor-lamb-yau-1979`, `katz-1969-quantal`, `ritz-adair-schulten-2000`, `maeda-2008-chemical-compass`, `hore-mouritsen-2016`, `kominis-2009-pre`, `schulten-werner-pedersen-1976`, `steiner-ulrich-1989`, `turin-1996`, `franco-2011`, `block-2015`, `atamian-2016-sunflower`, `berg-purcell-1977`, `kohen-klinman-1998`, `wagenmakers-2011-bem-critique`.

**Plus six bulk `Used in:` updates** appending `55_biology_under_tsvf_lens_2026-05-15.md` to:
`[ref:aharonov-bergmann-lebowitz-1964]`, `[ref:aharonov-vaidman-1990]`, `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:hameroff-penrose-2014]`, `[ref:tegmark-2000]`.

**Append to LIT_REVIEW_SUMMARY.md** as a 2026-05-15 entry under Pass 1 follow-ons: short version is "11/11 cellular biology domains admit forward-time explanation; cleanest TSVF-COMPATIBLE candidate is cryptochrome radical pair but TSVF is not REQUIRED; cleanest empirical refutation is microtubule Orch-OR via Tegmark 2000 decoherence-time gap of 10^11-10^18 orders; GWC drops retrocausation from substrate architecture roadmap, TSVF retained as interpretive framework for delayed-choice / postselection analyses only; companion to R-3 in flight, depends on Thread 20 / JJ-CL-3 lit review 41 honest-negative."
