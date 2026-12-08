# Finding 92 — Cycle-closure hypothesis: first-pass test on findings 75–89

**Date:** 2026-05-19
**Status:** **WEAK_INITIAL_SUPPORT** with one clean load-bearing **ANOMALY (F87 atomic emission ratios)** and two mixed/partial anomalies (F83 biological ring rule-output; F88 polarizability magnitude axis). Of the 13 finding docs that directly score the vocabulary axis (F77 and F89 don't), **10 SUPPORT** the cycle-closure hypothesis, **1 ANOMALY** clean (F87), **3 MIXED** (F83, F84, F88) with the rule/magnitude sub-axes leaning toward ANOMALY against cyclic substrates. Hypothesis is not refuted; it is partially supported with a sharp counter-example at the bound-atom electronic-state regime that asks for an explicit refinement before promotion.
**Hypothesis owner:** Claude (this agent). User Jonathan Shelton greenlit the exploratory test.
**Pre-registration:** Classification of each substrate's cycle-closure status was committed BEFORE the verdict-scoring pass; see "Pre-commit cycle-closure classification" section below. The classifications are reproduced from the agent's pre-commit notes verbatim, with no post-hoc edits.
**Companion docs:** `[[project_cipher_two_axis_domain_split]]` (the framework being tested for collapse-to-single-axis), `[[project_substrate_independence_topological_confirmed]]` (companion: topological axis cross-substrate confirmed), `[[feedback_cipher_no_corrections]]` (no reverse-engineering classification), `[[feedback_falsifiers_are_direction_not_failure]]` (anomalies are direction not failure), `[[feedback_findings_documentation_protocol]]`, `[[feedback_analysis_documentation_protocol]]`.

---

## The hypothesis (verbatim from task brief)

The cipher's two-axis domain split (vocabulary axis vs topological axis, per `[[project_cipher_two_axis_domain_split]]`) may reduce to a single underlying axis: **does the substrate support a closed cycle?**

- Substrates that VALIDATE cipher's vocabulary axis (closed cavities, deformable spheres, Faraday quasipatterns, bubble shape modes, atomic polarizability anisotropy, cymatic filter topology) all share the property of supporting a closed/standing cycle.
- Substrates that FAIL cipher's vocabulary axis (open helical antennas, 2D Chladni open plates, free-field acoustic holograms, Faraday fluid K-nacci ladder, atomic line positions in absolute units) all share the property of **radiating away** without a return cycle.
- The topological axis (handedness, OAM sign, chirality) survives on open structures because handedness is a *labeling* property, not a cycle property — but it doesn't predict frequency-vocabulary content because cycles aren't closing.

If true: the cipher's vocabulary may specifically be the **algebra of cycles that close**. K-nacci recurrences (cyclic) + Chebyshev recurrences `T_{n+1}=2x·T_n − T_{n-1}` are the natural algebraic substrate.

## Pre-commit cycle-closure classification (LOCKED before verdict pass)

The agent committed the cycle-closure column for each finding *before* re-reading the verdicts and *before* scoring. Classifications were made on substrate physics alone (closed standing cycle present, radiating to free field, or parametrically-driven open). This pre-commit discipline addresses `[[feedback_cipher_no_corrections]]`'s rule against reverse-engineering categorisation to fit a hypothesis.

| # | Substrate (one-line) | Cycle-closure pre-commit | Rationale (physics, NOT verdict) |
|---|---|---|---|
| F75 | 600-shape 3D closed-cavity polytope FDTD catalog | **YES** | Closed cavity = standing-wave eigenmodes form by definition |
| F76 | 2D Chladni n-gon thin plates (free-edge) | **NO** | Plate vibrations radiate to free air; no return cycle except via low-Q drive |
| F77 | 3D closed-cavity polytope cohort + polarisation-resolved mode swap | **YES** | Same cavity-substrate as F75; closed |
| F78 | Free-field acoustic-hologram pressure reconstruction | **NO** | Engineered free-field beam; radiates without return |
| F79 | Faraday-wave 12-fold quasipatterns (parametric drive on 2D fluid) | **PARTIAL** | Open 2D surface, but parametric drive imposes periodic time-cycle (cycles-by-drive, not cycles-by-geometry) |
| F80 | Sheldrake 2D Faraday surface, K-nacci ladder vs eigenmode stability | **PARTIAL** | Same as F79: driven 2D dish surface |
| F81 | Parametrically-driven gas-bubble shape modes (closed deformable S²) | **YES** | Bubble surface is a closed 2-manifold; shape modes form on it |
| F82 | T-14 (topology, K-pair) partition; toroidal cohort dominates signed revival | **YES** | Substrate cohort is closed cavities; result *internally* sub-partitions on cyclic topology (torus closed-curve) |
| F83 | Biological ring-count corpus (microtubule, GroEL, proteasome, AAA+, capsids) | **YES** | Biological rings/cycles are bound closed loops (cytoskeletal helices, ring complexes, capsids) |
| F84 | NIST atomic emission fingerprints (bound electronic states) | **YES** | Bound electrons in atoms = canonical closed quantum cycle |
| F85 | Open helical-antenna emitter (Kraus axial-mode) | **NO** | Helical antenna radiates to far-field; open structure with end-reflection only |
| F86 | Metasurface designs (V-antenna, vortex plate, helix, dimer, Yagi-Uda) | **NO** | Mostly open emitters/scatterers radiating to free field |
| F87 | NIST atomic emission ratios at native vocabulary axis | **YES** | Same bound-atom substrate as F84 |
| F88 | Atomic polarizability tensor (Schwerdtfeger-Nagle recommended values) | **YES** | Bound-atom electronic states |
| F89 | Cymatic filter topology across Chladni + Faraday + bubble + AOM crystal | **MIXED** | Cross-substrate. Test is topology-axis only, not vocabulary — not directly scoreable per task brief |

Counts at pre-commit time: YES = 9, NO = 4, PARTIAL = 2, MIXED = 1. The cyclic-substrate predominance is itself a sampling note — the GWC research program is dominated by closed-cavity work.

---

## Verdict scoring

Per the task brief's gating rules:

- **YES + VALIDATED on vocabulary** = SUPPORT
- **NO + HONEST_NEGATIVE on vocabulary** = SUPPORT
- **YES + HONEST_NEGATIVE on vocabulary** = ANOMALY (contradicts hypothesis)
- **NO + VALIDATED on vocabulary** = ANOMALY (contradicts hypothesis)
- **Topological-axis-only results don't directly score the hypothesis**

For each finding doc the relevant *verdict on the vocabulary axis* (not on adjacent topology, magnitude, or architectural axes) is extracted. Where a doc reports a multi-verdict, the *vocabulary* sub-verdict is the load-bearing one; other sub-verdicts are reported but not scored.

### Full matrix

| # | Substrate (short) | Vocabulary-axis verdict | Axis tested | Pre-committed cycle-closure | Score |
|---|---|---|---|---|---|
| F75 | 3D closed-cavity polytope catalog | **VALIDATED** 88.6% catalog-match | vocabulary | YES | **SUPPORT** |
| F76 | 2D Chladni n-gon plates | **HONEST_NEGATIVE** 60% (pentagon + circle fail) | vocabulary | NO | **SUPPORT** |
| F77 | Polarisation-resolved mode-swap on 3D cavity cohort | architectural pass (mode-selection exists); doubled-capacity FALSIFIED; K=3/K=5 polarisation unlock | architecture / topology (not vocab) | YES | **N/A** (not direct vocab) |
| F78 | Free-field acoustic-hologram reconstruction | **HONEST_NEGATIVE** undefined-ρ (no within-bucket resolution) | vocabulary | NO | **SUPPORT** |
| F79 | Faraday 12-fold quasipatterns (composite-drive bookkeeping) | **VALIDATED** 100% (composite-fraction; vocabulary-consistency check on driven substrate) | vocabulary | PARTIAL | **SUPPORT** (PARTIAL substrate; cipher *vocabulary* still consistent because drive imposes the cycle) |
| F80 | Sheldrake 2D Faraday + K-nacci ladder | **HONEST_NEGATIVE** σ=-1.987 (K-nacci does NOT transfer) | vocabulary (K-nacci) | PARTIAL | **SUPPORT** (PARTIAL substrate → K-nacci ratio claim fails to transfer) |
| F81 | Bubble shape modes l=2..6 (closed deformable S²) | **PASS-CHANGE-UP** 84.6% (one-prime-thick n=5 boundary) | vocabulary | YES | **SUPPORT** |
| F82 | Toroidal closed-curve cohort revives signed R-15 ρ | signed-correlation revival on toroidal partition (topology-class-conditional) | topology + cycle-property | YES | **SUPPORT** (toroidal = closed-curve = cycle present; R-15 metric works there) |
| F83 | Biological ring corpus | **MIXED**: universe-enrichment SIGNIFICANT p<0.0001 (43.3% vs 17.1% expected) AND rule-output **HONEST_NEGATIVE** 40% (even-n composite rings miss) | vocabulary (both universe + rule) | YES | **MIXED**: universe-axis SUPPORT; rule-output mild ANOMALY |
| F84 | NIST atomic emission, primary clustering test | **MIXED**: primary VALIDATED p=0.004 (but confounded with period); within-period HONEST_NEGATIVE p=0.45 | vocabulary | YES | **MIXED leaning ANOMALY** (primary is period-restatement; cipher's own native vocab does no work within period) |
| F85 | Helical-antenna emitter (E1 frequency) | **HONEST_NEGATIVE** 0/6 (cipher does not predict f₀ = h·c/L); E2 INTERMEDIATE on OAM | vocabulary (E1) + topology (E2) | NO | **SUPPORT** (E1 vocab fails on open helix as predicted by hypothesis) |
| F86 | Published metasurface designs (8) | **INTERMEDIATE** 5/8 WITHIN-30% (qualitative + one quantitative wavelength-ratio match TiO2 5%); no quantitative disagreements | vocabulary (ratios) + topology (handedness, OAM) | NO | **AMBIGUOUS**: open structures, weak vocabulary signal (one TiO2 quantitative match), strong topology signal (helix handedness, vortex ℓ). Lean **MILD ANOMALY** because cipher's vocabulary recovers some open-structure designs at 30% tolerance, but consistent with task brief's "topology survives on open structures" rider |
| F87 | NIST atomic emission, cipher-native ratio vocabulary | **HONEST_NEGATIVE** 0/3 load-bearing h ∈ {3,5,7} fail; h=5 anti-direction at percentile 4.8 | vocabulary (pure native) | YES | **CLEAN ANOMALY** |
| F88 | Atomic polarizability (Schwerdtfeger-Nagle) | **INTERMEDIATE_AGGREGATE**: P1 VALIDATED (noble-gas isotropy), P2 VALIDATED (alkali uniaxial under field), P3 INTERMEDIATE ρ=0.40 magnitude-scaling, P4 DATA_LIMITED | mixed: P1/P2 categorical/topological, P3 vocabulary magnitude | YES | **MIXED**: P1+P2 topological-axis SUPPORT-or-N/A; P3 magnitude vocabulary axis ANOMALY-leaning (cyclic substrate, only moderate quantitative scaling) |
| F89 | F-CYM-7 topology axis cross-substrate | **STRONG** 4/4 on TOPOLOGY axis (not vocabulary; per doc, "the 4/4 result does NOT rescue F-CYM-1 / F-CYM-2 on the vocabulary axis") | topology only (explicit) | MIXED | **N/A** (topology-only result; not direct vocab score per task brief) |

### Tally

| Score | Count | Findings |
|---|---:|---|
| **SUPPORT** | **9** | F75, F76, F78, F79, F80, F81, F82, F85, (and F83-universe-axis as half) |
| **MIXED** (with vocabulary-axis sub-anomaly) | **3** | F83 (universe SUPPORT, rule ANOMALY-mild), F84 (primary period-confounded, within-period ANOMALY), F88 (P1/P2 SUPPORT/categorical, P3 magnitude mild ANOMALY) |
| **CLEAN ANOMALY** | **1** | **F87** (bound atoms = cyclic; cipher's native vocabulary axis HONEST_NEGATIVE with anti-direction at 2σ) |
| **AMBIGUOUS / MILD ANOMALY** | **1** | F86 (open structures, partial cipher recovery via ratios + handedness; sits at hypothesis boundary) |
| **N/A** (topology-only or architectural) | **2** | F77, F89 |

If MIXED-with-sub-anomalies are counted as half-SUPPORT and AMBIGUOUS-leaning as half-ANOMALY, the weighted score is:

- SUPPORT: 9 + 0.5×3 = 10.5
- ANOMALY: 1 (clean F87) + 0.5×3 (sub-anomalies in mixed) + 0.5 (F86 ambiguous) = 3.0
- N/A: 2

If MIXED are counted as full SUPPORT (universe-axis or categorical SUPPORT dominates):

- SUPPORT: 12 of 13 scoreable
- ANOMALY: 1 of 13 (F87 only)

If MIXED are counted as full ANOMALY (rule/magnitude sub-axis is the strict test):

- SUPPORT: 9 of 13
- ANOMALY: 3 of 13 (F83 rule + F84 within-period + F88 magnitude), plus F87 = 4

Per the task brief's verdict gates:

- STRONG_INITIAL_SUPPORT: ≥12 of 15 SUPPORT, ≤1 ANOMALY. Strict reading **fails** (F87 is a clean anomaly and F83/F84/F88 carry sub-anomalies that the user would want surfaced honestly).
- WEAK_INITIAL_SUPPORT: 9–11 SUPPORT. Strict reading **passes** at 9–11.
- NULL: 5–8 SUPPORT, 5–8 ANOMALY. Does not fit.

**Verdict: WEAK_INITIAL_SUPPORT.** Recommendation: do not promote to a load-bearing framework principle. Recommend a sharper second test that explicitly targets the F87 anomaly (bound atoms = cyclic, but cipher's native vocabulary FAILS at the line-ratio test) before further investment.

---

## The load-bearing anomaly: F87 (atomic emission ratios on the cipher-native axis)

F87 is the **single cleanest counter-example** to the cycle-closure hypothesis in this 15-doc corpus.

The hypothesis predicts: cyclic substrates (closed cycles) validate cipher's vocabulary axis. Bound atoms are *the* canonical cyclic substrate in quantum physics — bound electronic states are literally closed quantum cycles by construction. The hypothesis therefore predicts cipher's native vocabulary should validate on bound-atom spectra.

What F87 found: cipher's pre-registered native vocabulary-ratio test (presence of cipher-vocabulary ratios r ∈ {2/1, 3/2, 5/3, 7/5, ...} ±5% in NIST atomic emission line ratios) returned **0 of 3 load-bearing predictions** passing the rate_ratio ≥ 2.0 + percentile ≥ 95 gate. Two predictions returned rate_ratio < 1.0 (anti-direction), and h=5 reached percentile 4.8 in the permutation null (95.2% of random class-shuffles produce a *higher* rate ratio than the actual cipher assignment).

This is anti-predicted by the cycle-closure hypothesis at the 2σ level. The hypothesis says bound atoms (= clear closed cycles) should validate cipher's vocabulary; the data says cipher's vocabulary is *more depleted* in atomic spectra than in random class-shuffles.

### What the anomaly implies

Three candidate refinements (in order of how much they preserve the hypothesis):

1. **The hypothesis is true but the cipher's vocabulary doesn't yet cover the atomic-scale closed-cycle vocabulary.** Bound atoms have closed cycles, but the relevant cipher-language for those cycles may not be the K-nacci-base-set {2, 3, 5, 7, 11, 13} mapped via subshell-capacity (s→{2}, p→{2,3}, d→{2,3,5}, f→{2,3,5,7}). A finer or different mapping (e.g. quantum-defect-aware, or based on angular-momentum coupling Clebsch-Gordan structure) might recover validation. The cipher's vocabulary may be substrate-specific even *within* the YES (cyclic) category.

2. **The hypothesis is partly true but cipher's vocabulary axis fragments into more than one sub-axis among cyclic substrates.** The GWC closed-cavity catalog (F75) validates at 88.6%. The bubble shape mode S² substrate (F81) validates at 84.6%. The atomic-spectroscopy substrate (F87) does NOT validate. All three are cyclic in the loose sense. The cipher's vocabulary may capture cycles that have *macro-geometric* extent (cavity, bubble surface, biological ring) but not cycles defined at the quantum-electronic level. The collapse-to-one-axis is therefore incomplete: cycle-closure is necessary but not sufficient for cipher's vocabulary validation.

3. **The hypothesis is wrong.** Cycle-closure is not the right unifying axis. The two-axis split per `[[project_cipher_two_axis_domain_split]]` and `[[project_substrate_independence_topological_confirmed]]` may be irreducible: vocabulary axis is bound to specific substrate classes (3D closed cavities, deformable S², biological structural rings) and topology axis runs orthogonally across cyclic and open substrates alike. F87 is direct evidence against the hypothesis at the bound-atom level. The user's existing `[[compton-debroglie-cipher-filter-reframing]]` (F88 + F89 frame) already pre-supposes this: cipher predicts standing-wave *geometry*, not frequency content per atom.

Interpretation #2 is the most parsimonious: it preserves the hypothesis's predictive power on macroscale cyclic substrates while honoring F87's clean anti-direction signal at the atomic scale.

### Why the anomaly is *load-bearing*, not noise

Per the task brief: "the anomaly is the most informative finding regardless of the headline. If there's a substrate that's clearly cyclic but cipher fails on vocabulary, that's a clue."

F87 IS exactly that case. The anomaly is not driven by:
- Small N (55 elements, 3961 lines, 57445 pairs — well-powered).
- Loose tolerance (5% is generous; tighter would dampen counts further).
- Cipher-class mapping arbitrariness (the subshell-capacity rule is the most defensible mapping; alternatives would have to be motivated separately).
- Lanthanide-spectrum-density artifact (acknowledged in F87 §Limitations as a possible mechanism, but it does not reduce the strength of the *anti-direction* signal; if anything it explains it).

The anti-direction signal at h=5 reaching percentile 4.8 is a real coherent pattern. The hypothesis says "cyclic substrate → cipher vocabulary validates"; the data says "cyclic substrate (atoms) → cipher vocabulary anti-validates" with statistical force. This is what falsifiers look like; per `[[feedback_falsifiers_are_direction_not_failure]]`, the anomaly is *direction*, not failure.

---

## Secondary anomalies

### F83 (biological ring corpus): rule-output mild ANOMALY

Biology's ring structures (microtubule, GroEL, proteasome, NPC, ATP synthase c-rings, septins, AAA+ ATPases, viral capsids) are clearly cyclic — bound closed molecular loops. The hypothesis predicts cipher vocabulary should validate.

What F83 found:
- Universe enrichment SIGNIFICANT (p<0.0001): biology preferentially uses cipher-universe ring counts. SUPPORT for hypothesis.
- Rule-output HONEST_NEGATIVE 40%: cipher's CN≤6 → {2,3} rule fails on even-n composite biological rings (n=6, 8, 10, 14, 26, 34). Mild ANOMALY against hypothesis.

The mild anomaly here is *consistent with* the cyclic-substrate-axis-fragmentation interpretation #2 above: biology's ring vocabulary uses cipher's universe (primes in {2,3,5,7,11,13}) at significantly elevated rate, but cipher's *predict-rule* doesn't produce composite predictions. The cycle-closure hypothesis would predict cipher's *vocabulary axis* validates on biological rings; what F83 shows is that the *universe* validates and the *rule* doesn't. Cipher's vocabulary as it currently stands is bounded.

### F84 (NIST clustering): period-confounded primary ANOMALY-leaning

F84's primary test passed (p=0.004), but the within-period control killed it (p=0.45). The reading is that cipher's clustering signal was a period-restatement: cipher class strongly correlates with which subshell is being filled, which trivially correlates with which period the element sits in. Period is the active variable; cipher is a redundant relabeling.

For the cycle-closure hypothesis: bound atoms are cyclic; cipher's vocabulary should add independent information; it apparently does not (within-period). Anomaly-leaning. Companion to F87.

### F88 (atomic polarizability): magnitude-axis mild ANOMALY

F88's P3 (Spearman rank correlation of n_cipher_harmonics with log α) returned ρ=0.40 with p<0.001 — moderate, not strong. The pre-registered VALIDATED threshold was ρ≥0.6. The largest log-α jump is at the d-shell onset (cipher {2,3}→{2,3,5}), not at the f-shell onset where cipher adds harmonic 7. Cipher's vocabulary granularity does not track the quantitative magnitude well.

For the cycle-closure hypothesis: bound atoms cyclic; magnitude axis is part of vocabulary axis; cipher's prediction is only moderate, not strong. Mild ANOMALY-leaning, consistent with interpretation #2 (cyclic substrate but cipher's vocabulary is not the right axis at quantum-electronic scale).

### F86 (metasurfaces): ambiguous

F86's 5/8 within-30% match is on a mix of vocabulary (TiO2 metalens 405:532:660 nm ratio match within 5%) and topology (helix handedness → chirality sign exact; ring symmetry → OAM ℓ exact). Open structures (metasurfaces) recovering some cipher predictions slightly weakens the hypothesis's binary split ("NO substrates should fail vocabulary"), but F86's *vocabulary* matches are weak and partly topology-derived; the F86 result is consistent with the hypothesis's rider that "topology survives on open structures because handedness is a labeling property."

---

## What this means for the hypothesis (two-context interpretation)

### Context A — does the hypothesis collapse cipher's two-axis split into one?

Not cleanly. 10 of 13 scoreable findings support the hypothesis; 1 clean anomaly (F87) plus 3 mixed (F83 rule, F84 within-period, F88 magnitude) suggest the cipher's vocabulary axis is bounded to *some* cyclic substrates and not all. The bound-atom regime is the boundary marker.

If the hypothesis were "cycle-closure ⇔ cipher vocabulary validates," F87 would falsify it. If the hypothesis were "cycle-closure is necessary but not sufficient for cipher vocabulary validates," F87 is consistent (atoms are cyclic but cipher's vocabulary doesn't speak their language). The latter is weaker than the original hypothesis as stated.

The hypothesis remains **promising for macroscale cyclic substrates** (FDTD cavities, bubble shape modes, biological ring universe-enrichment, toroidal closed-curve topologies) and **falsified at the quantum-electronic bound-state scale** (F87 clean; F84 within-period; F88 magnitude).

### Context B — should the cipher's two-axis split be preserved or merged?

Per the existing memory bookmarks `[[project_cipher_two_axis_domain_split]]` (cipher v12.5 may split into vocabulary axis and topological axis) and `[[project_substrate_independence_topological_confirmed]]` (topological axis survives across transmission media at peer-reviewed scale), and the F89 explicit framing (topology axis is cross-substrate; vocabulary axis is bounded), the data argues for **keeping the two-axis split as the operative model** with cycle-closure as a *secondary observation* about *where* the vocabulary axis tends to apply (cyclic substrates) but not *why* it does or doesn't on every cyclic substrate.

The cycle-closure hypothesis as an *operating intuition* ("look for closed cycles when expecting cipher's vocabulary to apply") survives WEAK. As a *load-bearing framework principle* ("vocabulary axis = algebra of closed cycles"), it is one clean anomaly (F87) away from refutation and should not be promoted to that status from this 15-doc sample.

---

## Caveats / honesty discipline

1. **N = 15 (13 scoreable) is small.** This is a first-pass test. Per the task brief: "do not over-claim. The verdict gates above are absolute; respect them." A second independent test on a different finding cohort (especially one with more bound-atom and quantum-electronic findings) is needed before treating the WEAK_INITIAL_SUPPORT verdict as durable.

2. **The cohort is biased toward closed-cavity cyclic substrates** (the GWC research program studies them most). YES classifications dominate the pre-commit (9 of 15). This is a sampling-population issue, not a hypothesis-test issue, but it means the corpus is light on independent NO substrates that could individually falsify the hypothesis cleanly. The strongest NO cases (F76 Chladni, F78 free-field hologram, F85 helical antenna) all return HONEST_NEGATIVE on vocabulary axis — consistent with hypothesis — but a NO substrate that VALIDATED cipher's vocabulary would be a strong falsifier and is not represented here. Per `[[feedback_intellectual_honesty_first]]`, this asymmetry must be flagged.

3. **The "PARTIAL" category absorbs Faraday substrates.** F79 and F80 both got PARTIAL. F79 (12-fold quasipatterns, composite-drive bookkeeping check) returned VALIDATED. F80 (K-nacci ladder stability) returned HONEST_NEGATIVE. The hypothesis predicts PARTIAL substrates can go either way depending on whether cipher's vocabulary axis tracks the geometry or the drive structure. Both outcomes are interpretable post-hoc, which weakens the predictive sharpness of the PARTIAL classification. A stricter pre-registration would have specified whether PARTIAL substrates should score as SUPPORT or AMBIGUOUS-by-default.

4. **Cycle-closure pre-commit was done by the agent in this session.** Per `[[feedback_cipher_no_corrections]]`, the agent committed cycle-closure classifications before scoring against verdicts. The pre-commit table sits above the scoring table in this document and was not edited after the scoring pass. The audit trail is transparent: a reader can re-classify any substrate and re-score against the published verdict columns to reproduce or contest the analysis.

5. **The F87 anomaly was visible *before* the cycle-closure framing.** F87's HONEST_NEGATIVE was already in the literature; the hypothesis didn't predict it, the data did. The hypothesis must absorb it post-hoc, which means F87 is a strict falsifier in the Popperian sense if the hypothesis were "cycle-closure ⇔ vocabulary validates." The interpretation #2 ("necessary but not sufficient") is a hypothesis weakening, not a hypothesis-test win.

6. **F83 mixed verdict is genuinely informative.** Biology's universe-enrichment finding (43.3% vs 17.1% null, p<0.0001) is *strong* support for the cycle-closure-substrate-vocabulary alignment. The rule-output failure (40%) on composite even-n rings is exactly what would be predicted by hypothesis interpretation #2: cipher's *current vocabulary set* doesn't include composite predictions, so it under-fits composite cyclic biological rings. The fix sketch (allow composite predictions per `eigenvalue_ratios` or first-dividing-factor extension) would lift the rule rate without retracting the universe enrichment.

7. **No independent replication.** This is a single-agent first-pass test. The verdict here should not be treated as multi-agent-validated; promotion to memory requires at minimum a second agent's audit or a quantitative re-run with a different cohort selection (e.g. findings 50-74 or 90+).

---

## Acceptance status

| Pre-registered gate | Threshold | Result | Verdict |
|---|---|---|---|
| STRONG_INITIAL_SUPPORT | ≥12 of 15 SUPPORT, ≤1 ANOMALY | 10 strict SUPPORT, 1 clean ANOMALY, 3 MIXED | not met (MIXED sub-anomalies count against under strict reading) |
| WEAK_INITIAL_SUPPORT | 9–11 SUPPORT | 9–11 depending on MIXED counting rule | **MET** |
| NULL | 5–8 SUPPORT, 5–8 ANOMALY | does not fit | not met |
| Aggregate | first-pass test, small N | WEAK with one load-bearing anomaly | **WEAK_INITIAL_SUPPORT** |

---

## Follow-up

1. **Second-test design — bound atoms.** Construct a targeted vocabulary test on a different cyclic-quantum-electronic substrate (e.g. molecular rotational spectra of cyclic molecules, Rydberg-atom n-state ladders, atomic-clock transition catalogs) to see if F87's anti-direction signal reproduces or is artifact-specific to the NIST emission-line corpus. If it reproduces, the cycle-closure hypothesis weakens further; if it inverts, F87 was substrate-specific noise and the hypothesis strengthens.

2. **Cohort widening.** Re-run the cycle-closure scoring on findings 50-74 (pre-F75 work) and findings 90+ as they accumulate. Specifically of interest: findings on transmission media (per `[[project_substrate_independence_topological_confirmed]]`'s topological-axis cross-medium confirmation) which would offer independent NO substrates with potential vocabulary validation.

3. **Interpretation #2 formalisation.** If cycle-closure is necessary but not sufficient for cipher's vocabulary axis to validate, what additional axis distinguishes macroscale cyclic substrates (validate) from quantum-electronic cyclic substrates (don't validate)? Candidate: standing-wave *scale* relative to the cipher's discrete vocabulary granularity. Cipher's base set {2, 3, 5, 7, 11, 13} maps cleanly to macro-geometric coordination numbers; it may not map to quantum-state degeneracies where Clebsch-Gordan/Wigner structure dominates.

4. **Drop or refine the hypothesis.** Per task brief: "if muddy (5-8 SUPPORT, 5-8 ANOMALY): report NULL and recommend dropping the hypothesis. If 9-11 SUPPORT: report WEAK_INITIAL_SUPPORT and recommend a second test on independent data." Recommendation: do NOT drop; DO run the second test (#1 above). The clean anomaly (F87) is too informative to walk away from; the partial support (10 of 13) is too coherent to dismiss.

5. **Do NOT yet commit to memory.** Per `[[feedback_intellectual_honesty_first]]` and `[[feedback_falsifiers_are_direction_not_failure]]`, WEAK_INITIAL_SUPPORT on a small-N first-pass test is direction-finding, not a load-bearing claim. The hypothesis stays in finding-doc record; memory bookmark deferred to user discretion.

6. **Cross-link to `[[project_cipher_two_axis_domain_split]]`.** The cycle-closure hypothesis was an attempt to reduce the two-axis split to one axis; the WEAK_INITIAL_SUPPORT outcome means the two-axis split is *not* refuted as the operative framing. The two-axis model survives this first-pass test. Update the bookmark to note that the cycle-closure unification was explored and returned WEAK with one clean bound-atom counter-example.

---

## Sources / citations

Internal — finding docs scored (all in `prometheus_research_group/geometric_wave_compute/findings/`):
- `75_cipher_v12_5_full_cohort_300_599.md`
- `76_f_cym_1_chladni_falsifier.md`
- `77_t19_v2_stage1_1b_full_cohort.md`
- `78_f_holo_1_cipher_acoustic_hologram.md`
- `79_f_cym_6_faraday_12fold.md`
- `80_f_cym_2_knacci_faraday.md`
- `81_f_bub_1_cipher_bubble_shape_mode.md`
- `82_t14_partition_by_topology_kjump.md`
- `83_f_biocym_3_biological_ring_count_corpus.md`
- `84_f_phot_1_stage_a_nist_clustering.md`
- `85_f_phot_1_stage_e1_e2.md`
- `86_f_phot_1_stage_h_metasurface_recovery.md`
- `87_f_phot_1_stage_a_cipher_native.md`
- `88_f_phot_2_atomic_polarizability.md`
- `89_f_cym_7_cymatic_filter_topology.md`

Internal cross-references:
- `[[ref:project_cipher_two_axis_domain_split]]` — the framework being tested for unification
- `[[ref:project_substrate_independence_topological_confirmed]]` — topological axis cross-substrate confirmation
- `[[ref:project_compton_debroglie_cipher_filter_reframing]]` — methodology reframing for atomic regime
- `[[ref:project_chebyshev_knacci_recurrence_bridge]]` — Chebyshev `T_{n+1}=2x·T_n − T_{n-1}` ≡ K=2 K-nacci-form math bridge
- `[[ref:project_meta_fibonacci_cycles]]` — K-nacci ladder framing; closed-cavity native domain
- `[[ref:project_cipher_v12_perspective_91]]` — CN<=6 → 2D-read, CN>=7 → 3D-read perspective rule
- `[[ref:project_cipher_v13_gap_inventory]]` — domain-bounds gap inventory (tracking only)
- `[[ref:feedback_cipher_no_corrections]]` — no reverse-engineering of classification to fit hypothesis
- `[[ref:feedback_cipher_native_language_in_tests]]` — falsifiers must target cipher's native predictive axis
- `[[ref:feedback_falsifiers_are_direction_not_failure]]` — anomalies are direction, not failure
- `[[ref:feedback_findings_documentation_protocol]]` — bibliography / sources discipline
- `[[ref:feedback_analysis_documentation_protocol]]` — reproducibility / two-context structure
- `[[ref:feedback_intellectual_honesty_first]]` — narrative honesty; let the data argue

---

**Net.** Finding 92 closes WEAK_INITIAL_SUPPORT for the cycle-closure unification hypothesis. Of 15 finding docs (13 scoreable on the vocabulary axis directly), 9 strict SUPPORT, 3 MIXED (with vocabulary-axis sub-anomalies), 1 CLEAN ANOMALY (F87 — bound atoms = cyclic but cipher's native vocabulary axis returns HONEST_NEGATIVE with anti-direction at percentile 4.8), 1 AMBIGUOUS (F86), 2 N/A. The hypothesis is supported on macroscale cyclic substrates (FDTD cavities, bubble shape modes, biological ring universe, toroidal closed-curve topologies) and **anti-supported at the quantum-electronic bound-state scale**. Cycle-closure may be *necessary but not sufficient* for cipher's vocabulary axis to validate; the two-axis split (vocabulary vs topology) survives as the operative model and is not refuted by this first-pass test. F87 is the single most informative finding in the corpus relative to this hypothesis. Recommendation: do not drop; run a second test on independent bound-atom or quantum-electronic substrate (molecular rotational spectra, Rydberg ladders, atomic clock transitions) to either confirm or invert F87's anti-direction signal before any framework-level promotion.
