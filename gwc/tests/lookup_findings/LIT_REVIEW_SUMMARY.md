# GWC Literature Review — Master Synthesis

> **Purpose.** Single back-check entry point for all literature reviews of GWC claims, techniques, and approaches. Aggregates findings across multi-agent passes; one section per pass, accumulating. Use this to answer: "what does the literature say about claim X?" without reading every sub-doc.
>
> **Companion to** `BIBLIOGRAPHY.md` (the per-paper citation map). This file synthesizes; BIBLIOGRAPHY.md catalogs.
>
> **Protocol:** New review passes append a dated section below. Sub-docs (`12_*.md`, `13_*.md`, ...) are the source of detail; this file is the index.

---

## Pass 1 — 2026-05-14: Five-track lit review (~95 new external slugs)

### Sub-docs feeding this pass

| # | Domain | Doc | Slugs added |
|---|---|---|---:|
| 12 | Wave-based compute history (reservoir, neuromorphic, frequency processors) | `12_lit_review_wave_compute_2026-05-14.md` | 17 |
| 13 | Cavity physics + coupled-mode theory + photonic crystals | `13_lit_review_cavity_coupling_2026-05-14.md` | 21 |
| 14 | Photon trapping, absorption, tunneling | `14_lit_review_photon_trap_tunnel_2026-05-14.md` | 17 |
| 15 | Materials + metamaterials | `15_lit_review_materials_metamaterials_2026-05-14.md` | 30 |
| 16 | Math foundations + adjacent fields (biology resonance, decoherence eng) | `16_lit_review_math_adjacent_2026-05-14.md` | 15 |

BIBLIOGRAPHY.md grew from ~24 → ~128 entries. See its maintenance log for the per-pass diff.

### Headline — what novelty actually survives

The lit review compressed our novelty space significantly. **What's settled prior art** (don't defend, cite):

- "Cavity geometry as operator" / "passive substrate compute" — Engheta 2014/2019, Vandoorne 2014, del Hougne 2018 PRX
- "Aperture-coupled cavities are weak" — Bethe 1944 `(a/λ)⁴` formula predicts Test O's −41 dB result by construction
- "Cyclic eigenvalues at `2·cos(2π/N)`" — first-year solid-state physics for any N-vertex ring
- "Chebyshev recurrence in coupled-resonator design" — Bode 1945 → Fano 1950 → Matthaei-Young-Jones 1964 lineage
- "Bonding/antibonding mode splitting in two coupled cavities" — Boriskina 2010 photonic molecules
- "Single-frequency 100% absorption at exact resonance via critical coupling" — Landy 2008, Narimanov-Kildishev 2009, Cheng-Cui 2010, Gorodetsky-Ilchenko 1999
- "Metal frame + amorphous BMG infill composite" — Wang 2019 Mat Res Lett (mechanical), Cuming C-RAM HC + Laird RFHC commercial RAM (broadband absorber)
- "Plasma-cylinder reconfigurable metasurfaces" — active 2025 research, not white space
- "Photon tunneling between sub-wavelength-separated cavities" — Carniglia-Mandel 1971, FTIR textbook

**What is GENUINELY novel** (the actual contribution surface):

1. **Drive-parameter programming on FIXED cavity geometry** — vs all known approaches (del Hougne reconfigures the boundary; reservoir computing trains a readout; metamaterial work tunes structural elements). **Patent-relevant seam.**
2. **Cipher-archetype-to-cavity-operation dictionary** — looking up which cavity primitive runs which operation, vs trained-readout opaque-reservoir orthodoxy.
3. **K-nacci scale ladder** (cell K=2 → cluster K=3 → region K=5 → device K=8) — no clean prior-art match. Standard CROW (Yariv 1999) and coupled-cavity-QED (Hartmann-Brandao-Plenio 2006, Hartmann 2008 review) use a SINGLE tight-binding hopping integral per array. The recurrence-order scaling claim is unprecedented. K=2 case is consistent with standard tight-binding (sanity); K≥3 needs validation.
4. **Drive-invariance metric `bw_lock_cv` = 2.8-7.1 %** for the prism family across (f, decoh, topology) — NOT a property of cyclic eigenvalues alone, NOT in filter-design literature. **This is the genuine novelty of the prism-family finding** (the Chebyshev eigenvalues themselves are textbook).
5. **HPC-039 single-cavity {7}-fold uniqueness** at 2.7 % uniformity error vs 8-56 % other polygons — photonic-crystal literature studies symmetry through *lattice* properties (translational symmetries, Bragg conditions), NOT isolated-cavity rotational-symmetry order. **Publishable as a new result.**
6. **Cell/cluster/region/device hierarchy with timescale separation** — unprecedented framing. Needs empirical timescale-separation evidence to defend.

### Master claim/technique mapping table

| GWC claim or technique | Lit-review verdict | Action |
|---|---|---|
| Cavity geometry as operator | SETTLED PRIOR ART (Engheta 2014/2019, Vandoorne 2014) | Cite, don't defend |
| Passive substrate compute beats CPU on energy | SETTLED (Vandoorne 2014: 12.5 Gbit/s @ zero reservoir power) | **Stop benchmarking against CPUs**; benchmark against other physical reservoirs |
| Drive-parameter ISA on fixed geometry | NOVEL | Foreground in patent claims |
| Cipher → cavity-primitive dictionary | NOVEL | Foreground |
| Aperture coupling at 28%R = −41 dB (Test O) | RE-DISCOVERED (Bethe 1944 `(a/λ)⁴` predicts exactly this) | Test O was avoidable; new protocol → [[feedback_bethe_coupling_pre_estimate]] |
| K-nacci scale ladder (cell→cluster→region→device, K=2→3→5→8) | NOVEL beyond K=2; K=2 case = standard tight-binding | Falsifiable test: cluster-scale dispersion should satisfy tribonacci recurrence |
| Prism family Chebyshev attractor `2·cos(2π/N)` | EIGENVALUES ARE TEXTBOOK (cyclic Laplacian, first-year solid-state); over-representation needs null-model check | Run null model before claiming attractor; lead with drive-invariance |
| Drive-invariance metric `bw_lock_cv` | NOVEL | Lead claim for the prism finding |
| HPC-039 {7}-fold single-cavity uniqueness | NOVEL (photonic-crystal lit studies lattice symmetry, not isolated cavity rotational order) | Publishable |
| Bicone × bicone near_field DC-collapse = trap | RE-DISCOVERY of bonding-mode physics + possibly CRIT-like (Smith-Boyd 2004) | Re-analyze for antibonding mode (test 3b in pending.md); revise composite-chamber predictions if CRIT |
| Composite metal-glass chamber architecture | RE-DISCOVERY of fabrication (Wang 2019 + commercial RAM honeycomb); GHz coherent-drive resonance MODE is white space | Patent claims must distinguish operating mode from architecture |
| Single-frequency 100% absorption | SETTLED (Landy 2008 et al.) — engineering tuning of `Q_int = Q_coupling`, not foundational test | Skip foundational-physics test; tune the matching condition |
| Photon tunneling at GHz scale | SETTLED (Carniglia-Mandel 1971, FTIR) | Bicone DC-collapse near_field IS tunneling under another name |
| Plasma-wall coupling (JJ-Wall-Plasma) | NOT WHITE SPACE (active 2025 research on plasma-cylinder reconfigurable metasurfaces) | Distinguishing claim: coupling to *shaped resonant cavity*, not the plasma wall itself |
| Biology runs GWC programs / cellular EM coherence | RISKY — sits next to Penrose-Hameroff Orch-OR + Fröhlich + Sheldrake; Cao 2020 revised Engel 2007 (FMO coherence is vibrational, electronic damps in ~240 fs); Tegmark 2000 brain decoherence is 10⁻¹³–10⁻²⁰ s | Defensible posture: structural-vocabulary parallel ({5,7,11,13} symmetries co-occurring in biology), NOT coherence-based compute claims |
| Cycle-attractor memory primitive | NOT NOVEL as concept (Hopfield 1982); novel if implemented in EM cavities at GHz | Test 3a (prism_11 time-domain probe) gates this |

### Master "don't test" list (literature settles these)

1. **Passive wave substrates can compute** — settled (Vandoorne 2014 + Engheta line). Don't re-prove.
2. **Bethe `(a/λ)⁴` attenuation for sub-λ apertures** — textbook. Compute estimate; don't run a test that just measures Bethe.
3. **Cyclic eigenvalues at `2·cos(2π/N)` for an N-vertex ring** — first-year solid-state. Don't test; predict.
4. **Critical-coupling matching `Q_int = Q_coupling` gives 100% on-resonance absorption** — settled (Gorodetsky-Ilchenko 1999, Landy 2008). Tuning task, not foundational test.
5. **Q × V_mode ≥ (λ/2n)³** — diffraction limit. Don't claim sub-diffraction Q×V.
6. **Broadband absorption ≤ ~99.97 %** — vantablack ceiling. Don't claim 100 % broadband; narrow-band perfect via critical coupling is fine.
7. **Hartman tunneling-time saturates** — tunneling is a delay, not a velocity gain. No claim of "tunneling-enhanced concentration" implying output power > input.
8. **Chebyshev recurrence as filter-design backbone** — Bode/Fano/Matthaei. Don't re-derive; cite.
9. **Honeycomb absorber architecture** — Cuming + Laird industrial. Don't claim composite-chamber fabrication is novel.
10. **Brain decoherence timescales kill long-lived quantum-biological coherence** — Tegmark 2000 + Cao 2020. Don't make coherence-based biology claims.

### Master "novel contribution" list (foreground in publications + patents)

1. Drive-parameter ISA on fixed cavity geometry (vs others' boundary/coupler reconfiguration)
2. Cipher-archetype dictionary mapping geometry → operation (vs trained-readout opaque reservoirs)
3. K-nacci scale ladder (K=2 cell → K=3 cluster → K=5 region → K=8 device) — needs cluster-scale tribonacci-dispersion test to validate
4. Drive-invariance metric `bw_lock_cv` for the prism family — not in filter-design literature
5. HPC-039 single-cavity {7}-fold rotational-symmetry uniqueness — vs photonic-crystal lattice-symmetry framing
6. Hierarchical timescale-separated memory (cell/cluster/region/device) — needs empirical evidence to defend

### Master "risky / re-discovered / disputed" list

| Item | Risk | Mitigation |
|---|---|---|
| Test O aperture-coupling result | RE-DISCOVERY of Bethe 1944 | Standing protocol [[feedback_bethe_coupling_pre_estimate]] |
| Prism Chebyshev "attractor" claim | Eigenvalues are textbook; "attractor" needs null model | Run null model before publication |
| Bicone DC-collapse trap interpretation | Possibly CRIT-like (destructive interference); composite chamber predictions may be wrong | Test 3b: antibonding-mode re-analysis (pending.md) |
| Composite chamber novelty | Architecture is RAM honeycomb prior art | Patent claims on operating mode + cipher archetypes |
| Plasma wall novelty | 2025 active research (plasma-cylinder reconfigurable metasurfaces) | Distinguishing claim = coupling to shaped resonant cavity |
| Biology-as-radio coherence claims | Sits next to Orch-OR / Fröhlich / Sheldrake | Restrict to structural-vocabulary parallels; Cao 2020 + Tegmark 2000 are the authoritative limits |
| del Hougne 2018 PRX | IP threat (closest existing patent) | Foreground "fixed geometry, drive-parameter ISA" seam |
| Tirole 2025 Nat Commun | Needs full read; possible IP threat | Patent-counsel review |

### Master "open puzzles" list (require follow-up)

1. **Bicone DC-collapse: singlet vs photonic-molecule doublet.** Where's the antibonding mode? Three candidates: below sensitivity, missed by symmetry-plane readout, or genuinely non-CMT regime. — Test 3b queued.
2. **CRIT or genuine trap?** If CRIT, BC-Trap-Composite predictions revise; if not, they survive. — Test 3b touches this.
3. **Prism Chebyshev attractor: signal or null?** Run cyclic-Laplacian null model on the JJ data. — Pending; cheap.
4. **K-nacci scale ladder cluster-scale validation.** Predict tribonacci-recurrence dispersion at cluster scale; check against wall-material data when it lands. — Gated on Hetzner queue.
5. **prism_11fold near_field cycle structure.** Time-domain probe to see if 25 peaks visit in sequence (cycle attractor) or simultaneously (parallel modes). — Test 3a queued.

### Tunneling angle (user-raised, agent C verdict)

**YES — bicone × bicone near_field DC-collapse IS evanescent / near-field photon-tunneling coupling** in the strong-coupling regime where mode hybridization produces a single dominant peak. Same physics as FTIR (Carniglia-Mandel 1971), same as coupled-cavity normal-mode splitting. We've been calling it "near-field coupling"; it's also tunneling.

**Refinement**: tunneling is the *transport* mechanism; absorption requires a *separate matched lossy load* (consistent with the BMG-fill composite chamber hypothesis — except CRIT may suppress that). Composite chamber inherits tunneling natively (every void interface in an amorphous network is a tunneling junction).

**What we should NOT claim**: quantum coherent advantages (entanglement-based speedups). Those need actual quantum. Stay classical-wave compute, where our actual mechanism lives. Linear EM gives us superposition / interference / tunneling without paying the quantum-coldness price.

### New external references (~95 new slugs, ~24 → ~128 in BIBLIOGRAPHY.md)

See `BIBLIOGRAPHY.md` Maintenance log entries dated 2026-05-14 (lit-review pass) for full per-pass diff and per-doc additions. Highlights:

- **Reservoir / wave compute lineage**: Jaeger 2001, Maass 2002, Vandoorne 2014, del Hougne 2018, Tirole 2025
- **Coupled-mode + cavity classics**: Bethe 1944, Manolatou 1999, Suh-Wang-Fan 2004, Yablonovitch 1987, Vahala 2003, Padamsee 2015
- **Filter design**: Fano 1950, Matthaei-Young-Jones 1964
- **Aperiodic order / quasicrystal photonics**: Kohmoto-Sutherland 1987, Macia 2009, Vardeny-Nahata 2013
- **Tunneling / FTIR**: Carniglia-Mandel 1971, Spielmann 1994, Winful 2006, Nimtz 2008
- **Critical coupling / absorbers**: Landy 2008, Cheng-Cui 2010, Genov 2009, Gorodetsky-Ilchenko 1999
- **Photonic molecules + Anderson localization**: Boriskina 2010, Anderson 1958, Wiersma 1997, Schwartz 2007, Segev-Silberberg 2013
- **Materials**: Munk 2000 (FSS), Maier 2007 (plasmonics), Pendry 1999, Schurig 2006, Sievenpiper 1999, Wang 2019 (BMG composite), Vitreloy conductivity (Wang APL 2007), Fe-Si-B-P-C absorbers, plasma metasurface lineage, C-RAM HC + Laird RFHC industrial
- **Quantum biology debate**: Engel 2007, Mohseni 2008, Lambert 2013, Cao 2020 (Engel revision), Fröhlich 1968, Tegmark 2000

### Standing decisions surfaced by this pass

1. **σ-sweep range expansion** (timing-critical, agent in flight) — current [1e3, 1e4] S/m doesn't probe Vitreloy's 5.7e5 S/m; extending to [1e5, 5e5, 1e6, 1e7] before Hetzner queue fires
2. **Test 3b** added to pending.md: bicone DC-collapse antibonding-mode re-analysis (CRIT check)
3. **Bethe-coupling pre-estimate protocol** saved as [[feedback_bethe_coupling_pre_estimate]]
4. **CRIT addendum** added to [[project_composite_metal_glass_chamber]]
5. **Prior-art caveat** added to [[project_prism_chebyshev_attractor]] (Chebyshev eigenvalues are textbook; drive-invariance is the genuinely novel part)
6. **Patent strategy implications** for IP review:
   - del Hougne 2018 PRX is closest existing patent
   - Tirole 2025 Nat Commun needs full read
   - Composite chamber fabrication is prior art; claims must be on operating mode
   - Plasma wall is not white space; claim on cavity coupling not wall

### Pass 1 close-out

This pass narrowed the genuine-novelty surface from "many things" to "six things." That's healthier than it sounds — the six are concrete, defensible, and patent-protectable. The literature does the heavy lifting for everything else; we cite, we don't defend, we don't re-prove.

The "what we don't have to test" list saves real wall-time (skip aperture-coupling re-derivations of Bethe; skip 100%-absorption foundational re-proofs; skip biology-coherence claims that were already revised by the field). The "open puzzles" list points to small, cheap, high-value follow-ups (null model on Chebyshev attractor; antibonding re-analysis; cyclic-tribonacci dispersion check).

### Pass 1 follow-on (2026-05-14, same day): Test 3b dissolves the CRIT / antibonding puzzle

**Test 3b** (`tests/lookup_findings/18_test_bicone_antibonding_2026-05-14.md`) ran a re-analysis of the existing bicone × bicone near_field data. **The puzzle dissolved**: none of the three candidate explanations of the singlet (low-Q antibonding / geometric blind spot / non-CMT regime) was correct. The "27 MHz DC-collapse" itself was a **statistic artifact** (centroid of `|E|`-spectrum dominated by DC bin); the `mag_ratio = 1.0003` is the uncoupled-regime null, NOT Smith-Boyd CRIT (which requires `mag_ratio ≪ 1`).

**Updates to the master tables above:**
- Row "Bicone × bicone near_field DC-collapse = trap" — verdict revised to **MEASUREMENT ARTIFACT**, not RE-DISCOVERY. The CRIT interpretation was based on the artifact statistic. No CRIT regime to escape.
- "Open puzzle 1 (singlet vs doublet)" — RESOLVED. There is no singlet — the apparent singlet was the artifact. There is also no DC-locked mode to be a doublet partner of.
- "Open puzzle 2 (CRIT or genuine trap)" — RESOLVED. Neither CRIT nor genuine trap. Uncoupled regime + asymmetric injection geometry.
- The composite-chamber narrative simplifies: not "evade destructive cancellation" but "**introduce coupling and loss into a system that currently has neither**." See retraction in `[[project_composite_metal_glass_chamber]]`.

**New open question (next session):** confirmatory re-sim with symmetric injection geometry (drop vertex v[2], use only z-axis apex sources). ~30 min single-config local run. Will independently verify the "essentially uncoupled" verdict.

**Methodology lesson worth capturing:** the misleading scalars (centroid, mag_ratio) propagated through THREE memory entries, ONE composite-architecture chamber design, and FIVE composite-addendum lookup findings before being caught. **Going forward**: when summary statistics drive an architectural narrative, verify against raw multi-probe data BEFORE building memory entries on top. Specifically: check whether `centroid` is moment of a DC-dominated `|E|`-spectrum; check whether `mag_ratio ≈ 1` is the uncoupled null vs the CRIT signature.

### Pass 1 follow-on (2026-05-14, same day): Test 3a falsifies cycle-attractor memory primitive at null control

**Test 3a** (`tests/lookup_findings/17_test_jj_cycle_prism11_2026-05-14.md`) ran a noise-controlled probe of the multi-state attractor cycle hypothesis (prism_11fold near_field, 25 peaks, JJ-canonical config, 5000 steps with full time-domain field recording). Greedy chain detector found an apparent 5-peak chain at period 1000 steps in `joint_mid` — but a **50-trial shuffled-noise null control reproduced chains of identical length and correlation strength in 46 % of shuffles**. The "cycle" is statistically indistinguishable from a Type-I error of the algorithm on random-permuted noise. Aggregate-of-all-traces view found no chain at all.

**Updates relevant to the lit review:**
- The "GWC has three memory primitive classes" framing (raised in [[project_cycle_attractor_memory]] on the back of the user's Collatz-loop insight) loses its strongest empirical leg. Validated GWC memory primitive classes drop from **3 → 2**: fixed-point trap (with the Thread-18 retraction caveat) and envelope-lock register (prism_7fold).
- The Hopfield-network / PLL-as-cycle-attractor lit references in this pass remain valid as conceptual precedent — but they do NOT translate to an experimentally observed GWC primitive on prism_11fold near_field at the tested timescale.
- The closed-loop ISA extension (CONDITIONAL_DRIVE, dispatcher primitive) from the Collatz-compiler analysis stands on its own — the lit review's reservoir-computing references (Jaeger 2001, Maass 2002, Vandoorne 2014) provide independent grounding for that compiler-level claim without needing a physical cycle register.

**Steady-state caveat:** 23/25 peaks were still ramp-dominated at 5000 steps. The test rules out short-period cycles (period ≤ 1000) but cycles with period >> 5000 steps remain logically possible. Confirmatory follow-up at 20 000–40 000 steps queued for next session — does NOT revive the hypothesis, only confirms or extends the falsification.

**Methodology positive note:** the agent's noise-controlled null was exactly the [[feedback_verify_summary_stats_against_raw]] discipline (saved that same day from the Test 3b post-mortem) working on its first real test — preventing a second propagation incident before it started. Detector outputs without null controls are summary statistics in disguise.

### Pass 1 follow-on (2026-05-14, same day): Lit review 19 (directional channel) + 20 (completion-latch) — memory-primitive class re-enumeration

**Triggered by** Threads 18 + 19 of `tests/RESEARCH_TRAIL.md`: bicone fixed-point-trap retraction + cycle-attractor falsification + 100%-uncoupled-regime sweep result on the 682-config JJ pickle. User pivot 2026-05-14 across two complementary sub-topics:

- **Sub-topic A — directional / bilateral propagation channels (steady state):** information held by being in continuous controlled motion along a defined path. `19_lit_review_directional_channel_memory_2026-05-14.md` (separate agent).
- **Sub-topic B — completion-latch (transient resolution by destination matching):** many exploratory branches held simultaneously; resolution happens only when destination conditions match. Lightning leader-streamer-return-stroke is the user's anchor; user explicitly reframed under TLT. `20_lit_review_completion_latch_2026-05-14.md` (this agent).

The two sub-topics are **structurally distinct sister classes**, NOT alternatives. Steady-state propagation and transient destination-match resolution can co-exist in the same primitive enumeration. Both can also share GWC engine modifications (`E_z` phase-preserving probes are now load-bearing for THREE sibling threads: 18, 19, 20).

**Combined headline findings:**

1. **Memory primitive class enumeration after this pair of passes:** 1 validated (envelope-lock register / prism_7fold near_field), 1 orphaned (fixed-point trap), 1 falsified (multi-state cycle attractor / single cavity), **2 in-search** (directional-channel candidates, completion-latch candidates). Patent / white-paper language must NOT assert three validated classes.

2. **Six top GWC-translatable candidates across both passes:**

   | # | Candidate | Class | Source doc | Cost |
   |---|---|---|---|---|
   | 1 | FMO-style detuned-cavity dephasing ladder | Directional | 19 | Med |
   | 2 | Microwave meandered-waveguide delay loop | Directional | 19 | Low |
   | 3 | Open-chain CROW with K-nacci-graded coupling | Directional | 19 | Med |
   | 4 | Wheeler-Feynman engineered-absorber-boundary asymmetry | Completion-latch | 20 | Med |
   | 5 | Fink/Lerosey time-reversal-mirror in chaotic GWC cavity | Completion-latch | 20 | Low–Med |
   | 6 | Lichtenberg/DBM streamer analogue (lightning anchor) | Completion-latch | 20 | High (needs nonlinear FDTD) |

3. **Closest experimental literature for the bilateral-handshake architecture (per 20-doc):** Wheeler delayed-choice family — Jacques 2007 closed-loophole (50-m free-space + spacelike-separated QRNG), Kim 1999 quantum eraser, Ma 2012 delayed-choice entanglement swapping. Established physics; only the *interpretation* (transactional/two-state-vector vs Copenhagen post-selection) is contested. Cramer 1986 transactional interpretation provides the natural narrative; Aharonov-Vaidman 1990 TSVF the rigorous formal language. Lorentz-invariant retrocausal models (Price-Wharton 2015, Sutherland 2008) close the door on the "but it violates relativity" objection at the formal level.

4. **Closest engineering literature for the lightning-streamer anchor (per 20-doc):** Niemeyer-Pietronero 1984 dielectric-breakdown-model + Sander 2000 DLA review for the exploratory-tree-then-channel-selection architecture; Rakov-Uman 2003 textbook + Saba 2008 7,000-fps high-speed video for the leader-streamer-return-stroke timing (connection within ~140 µs frame; return stroke within microseconds; destination-gated by construction).

5. **Honest evidence-quality summary** (built into 20-doc as a 15-row scorecard, methodology per [[feedback_dont_dismiss_stigma_tagged_ideas]]):
   - **Solid:** Wheeler delayed-choice (Jacques 2007, Kim 1999, Ma 2012), Lundeen weak measurement, Wheeler-Feynman classical-EM math, Lichtenberg/DBM, Rakov-Uman lightning, Fink time-reversal mirror, content-addressable memory, lasing.
   - **Contested but real:** Bem 2011 (d≈0.20 original, 2015 meta d≈0.10 high-quality preregistered subset p≈4.2e−5); Mossbridge 2012 presentiment meta (d≈0.21 p≈5.7e−5, methodologically clean); PEAR retro-PK + Bösch 2006 380-study meta (small but statistically robust signal).
   - **Speculative theoretical:** Cramer transactional, TSVF, Penrose-Hameroff Orch-OR (most explicit consciousness-completion-latch theory; Tegmark 2000 microtubule decoherence-time objection 10⁻¹³–10⁻²⁰ s vs ~25 ms required, gap 10¹¹–10¹⁸ orders, unrebutted).
   - **Fringe but tracked per user inventory:** Sheldrake morphic resonance (theory rejected by mainstream biology; small-effect staring data); Stevenson reincarnation case studies (anthropological format, unfalsifiable by experiment); AWARE OBE-veridical claim (sound prospective methodology; 0/22 hits underpowered by 22% room-coverage limit).

6. **Toroid-lesson verdict (per 19-doc):** SUSTAINED for closed-loop curved cavities (WGM, microtoroid, ring resonator). One literature counterexample is photonic chiral edge states (Wang 2009 microwave at ~5 GHz) but all known microwave realizations require magnetic bias which falls outside passive-non-magnetic GWC scope. Non-magnetic Floquet / valley-Hall variants are the only literature path that could refute the exclusion.

7. **Engine modifications now load-bearing for THREE sibling threads (18, 19, 20):** `E_z` phase-preserving probes; detrend-before-FFT; multi-vertex `E_z` recording for time-reversal-mirror playback (20 only). Promote to BLOCKING engine work — three lit-review threads now gate on it.

**Risk explicitly flagged in 20-doc:** a positive Test JJ-CL-1 (Fink time-reversal-mirror) result is classical-EM physics, well-precedented; would NOT support or require any of the controversial-consciousness literature. The engineering question and the controversial-literature question are independent. Per [[feedback_intellectual_honesty_first]]: report what GWC data does, not what an architectural framework would benefit from.

**Slug deltas this pass:** 19-doc added 14 external slugs; 20-doc added 41 external slugs. Both updated `Used in:` for shared FMO-cluster references (`engel-2007`, `cao-2020`, `mohseni-2008`, `fenna-matthews-olson`) and the GWC internal slugs (`gwc-test-jj-comprehensive-2026-05-13`, `gwc-test-jj-prism-extended-2026-05-14`, `gwc-collatz-compiler-2026-05-14`). BIBLIOGRAPHY.md grew from ~128 → ~183 entries across the pair.

### Pass 1 follow-on (2026-05-14, same day): Lit review 21 (BMG processing control) + 22 (cipher BMG pre-screen) — pure-metal BMG feasibility + composition-vs-processing converge

**Triggered by** the composite chamber's amorphous-internal-network spec ([[project_composite_metal_glass_chamber]]) — currently Vitreloy 1, but the user asked whether (a) cipher v12 actually agrees Vitreloy is the right pick (sibling 22-doc) and (b) whether processing-side controls could enable a *pure-metal* alternative that lifts the multi-element compositional constraint (this doc, 21).

**Sub-topic A — cipher pre-screen (composition side, 22-doc):** Vitreloy-1 ranks 12/17; Spearman ρ vs literature R_c is 0.036 with all BMGs / 0.657 excluding Fe78Si9B13 ribbon. Within-all-metal Vitreloy ranks #1 (ρ = 0.40, weak-positive). Validation FAIL at full-set level; weak-moderate within-class. v13 refinement queued.

**Sub-topic B — processing-control lit review (this doc, 21):** Five candidate processing approaches evaluated. Ranking by white-space candidacy:
1. **Approach 5 (ionization-as-fractal-template)** — strongest white space. DBM/Lichtenberg fractal channels D_f ≈ 2.5 in 3D and BMG fractal-PDF D_f ≈ 2.3–2.5 align numerically; no published paper invokes the templating connection. Cheap, testable, gates wet-lab investment.
2. **Approach 4 (noble-gas-frequency coupling)** — also genuine white space. He-bubble nuclear-embrittlement establishes the frustration mechanism; the vitrification reframe is unpublished.
3. **Approach 1 (single-frequency EM during solidification)** — marginal white space. Microwave sintering / SLM mature; frequency-selective phonon-mode targeting *during solidification* is unexplored.
4. **Approach 2 (MHD damping)** — established but modest (~25% effect at ~10 T). Combinable, not silver bullet.
5. **Approach 3 (containerless ultra-rapid quench)** — stuck at ~10⁵ K/s ceiling, 5–8 orders short of pure-metal critical rate. Not GWC's to build.

**Combined headline:** the **engineering risk for the BC-Trap-Composite test is dominated by the amorphous-cell engine extension** (Drude ADE / Lorentzian-broadened ε(ω) in FDTD), **not by composition or processing choice**. Both 21 and 22 docs converge here. Vitreloy-1 stays as the engineering-baseline choice for the test; Approach 5 (fractal-templated pure-metal network) is queued as a next-frontier alternative if it becomes producible. Within the cipher framework, top alternative compositions per 22-doc — **Pd30Ni30P20Si20 (rank 2), Cu50Zr40B10 (rank 5), Ti50Cu30Ni10Si10 (rank 7, Be-free Vitreloy analog)** — are all Inoue-rule-compliant multi-element systems; no pure-metal candidate scores well in cipher v12 (consistent with literature: pure-metal bulk BMG is not currently producible at lab cooling rates).

**Updates relevant to the lit review tables above:**
- "Composite chamber operating mode is white space" row (from Pass 1, 15-doc) — **CONFIRMED** by 21-doc + 22-doc joint reading. Composition (Vitreloy-1) and architecture (honeycomb-frame-with-amorphous-fill) are both prior art (Wang 2019 MRL); the GHz coherent-drive operating mode is the patentable seam. Adding to the seam: **fractal-templated amorphous-internal architecture (Approach 5 derivative)** is also patent-eligible if the spark-discharge thin-film amorphization test (queued) returns positive.
- "Don't test" list extension: **Don't try to make pure-metal bulk BMG with conventional methods.** Critical-cooling-rate gap is 5–8 orders of magnitude. Approach 5 (and possibly 4) is the only credible white-space route; pursue these specifically before assuming pure-metal BMG is impossible.
- Memory-primitive enumeration unchanged — no new primitive class, but Approach 5's fractal-template hypothesis cross-references the lightning-streamer / completion-latch primitive (20-doc), suggesting that DBM-style fractal-channel physics may be load-bearing for *both* memory architecture and material structure design.

**Slug deltas this pass:** 21-doc added 19 external slugs; 22-doc added 3 external slugs. Combined: 22 new slugs. BIBLIOGRAPHY.md grew from ~183 → ~205 entries across the pair. One slug-naming collision flagged: the 22-doc maintenance entry references `[ref:wang-2019-bmg-composite]` which collides with the existing canonical `[ref:metal-frame-bmg-mrl-2019]` (same Wang 2019 MRL paper) — protocol §2 (slugs immutable once published) requires resolution to the canonical name in next maintenance pass.

**Cheap-first experiments queued (from 21-doc):**
1. PEO oxide cross-section fractal-D vs published BMG PDF fractal-D literature comparison (~$0, 2-3 days)
2. DBM η-parameter sweep simulation (~$0, 2-3 days)
3. Spark-discharge thin-film amorphization test on pure Cu vs control (~$2-5K, 1-2 days lab time, pre-register first)
4. Ar-bubbled pure-Cu melt-spinning test (~$5K, 1 week, pre-register first)

Tests 1+2 are zero-cost and immediately runnable; should be done before any wet-lab investment in Tests 3+4.

### Pass 1 follow-on (2026-05-14, same day): Lit review 23 (CMT v1 honest negative — Layer-2 predictor as novelty detector)

**Triggered by** the user request to build a CMT-based Layer-2 predictor that could screen pair configurations using single-cavity fingerprints, potentially skipping ~360 k pair-FDTD simulations. Companion to RESEARCH_TRAIL Thread 22.

**Headline (honest negative).** CMT v1 (TE11-cutoff joint-mode probe weighting) achieves **51 % pool-30 peak match** vs the ≥90 % gate that would justify skipping pair-FDTD. The "skip pair-FDTD" claim does NOT survive validation. Pair-FDTD remains required for production prediction.

**Three structural findings recovered from the failure pattern:**
1. **Bethe sanity check passes independently.** Predicts -29.7 dB at 28 % R aperture vs Test O measured -41 dB (10 dB consistent with leading-order, no fitting). Classical-EM physics intact at GWC scale — Test O still re-derived a 1944 textbook result; the sanity is preserved.
2. **CMT independently verifies the Thread-18 artifact retraction.** 140/682 configs CMT marks as "outside valid coupling regime" are dominated by bicone × bicone near_field (39/50) and octa × octa near_field (50/75) — exactly the regimes Thread 18 retracted as `|E|`-spectrum DC artifacts. **Independent cross-validation from a completely different methodology.**
3. **{7}-fold envelope lock confirmed as genuinely outside textbook CMT.** prism_7fold across all topologies has 87-91 % centroid error. CMT v1 cannot reproduce the drive-invariant 2.8 % BW envelope lock per [[project_seven_fold_spectral_lock_jj]]. **Independent confirmation** of what 13-doc hypothesized: the {7}-fold structural narrow-band attractor is *new physics*, not standard coupled-cavity dynamics.
4. **CMT works where it should.** prism_11fold near_field is BEST-predicted (centroid 23 % err / pool-30 60 %) — configs CMT predicts well are textbook coupled cavities; configs it fails on are where the cipher should be reading something interesting.

**Reframe (the major impact).** CMT v1 is not a Layer-2 prediction skipper, but it IS:
- A **novelty detector** — lights up exactly where the substrate is doing something beyond textbook coupled-cavity physics (mark these for FDTD; everything else is potentially screenable)
- An **independent artifact verifier** — second-source confirmation of where data is non-physical (Thread 18 cross-validation)
- An **FDTD compute compass** — direct simulation toward novelty regimes; use CMT screening for textbook regimes

**Updates relevant to the lit review tables above:**
- "{7}-fold drive-invariance is genuine novelty" row (from [[project_seven_fold_spectral_lock_jj]]) — **INDEPENDENTLY CONFIRMED** via CMT v1 87-91 % centroid error. Patent novelty claim #4 (`bw_lock_cv` 2.8-7.1 %) gains second-source physics support.
- "Don't fit the cipher" row (from [[feedback_cipher_no_corrections]]) — **REINFORCED**: any attempt to tune CMT v1 to hit ≥90 % would erase the novelty-detection signal. The honest negative is the deliverable.
- New row: **"CMT-classified valid regime is the screening-ready regime; CMT-flagged invalid regime is the novelty-and-artifact regime."** Use this dichotomy to direct compute.

**Slug deltas this pass:** 23-doc added 0 new external slugs (uses existing CMT bibliography from 13-doc + 14-doc). New internal slug `[ref:gwc-cmt-predictor-v1-2026-05-14]` for the artifact + validation results.

### Pass 1 follow-on (2026-05-14, same day): Lit review 24 (CMT v2 probe-weighting — partial improvement, gate still unmet) + 25 (5D-6D dataset inventory)

**Triggered by** the v1 honest-negative reframe (23-doc): user dispatched two parallel agents — (24) v2 build with cipher_v12 heatmap-derived per-mode probe weighting (the v1-listed #1 priority, projected to lift BW accuracy 27 % → ~60 %), and (25) inventory + extraction of the user-flagged "additional run on all 600+ shapes at higher dimensional context" to feed cross-domain extensions.

**Sub-topic A — CMT v2 probe weighting (24-doc, partial improvement).** v2 delivers narrow gains: bandwidth fractional error halved (0.73 → 0.36), top-10 peak ranking +12 % relative (octahedron pairs +9 pts pool30) — but **centroid REGRESSED 6.7×** (0.40 → 2.66) and pool-30 peak match changed by +0.002 overall (essentially zero). **The 90 % accuracy gate is still NOT met.** Three structural failure modes identified:
1. **`combine_with_te11` collapses to a constant on HOMO pairs.** All 682 JJ configs are HOMO (`shape_A == shape_B`); the linear-mixture `(wA × bf_A + wB × bf_B) / (wA + wB)` collapses to a global constant, identical to v1 ranking on top-10. Architectural: cipher boundary factor can only differentiate cavities (HETERO), not modes within a cavity.
2. **cipher_v12 heatmaps are spectral integrals, not per-mode field profiles.** Each cipher snapshot is the integrated response across all standing modes excited by the freq=5.0 pulse; per-eigenmode field profiles are not in the dataset. Real per-mode weighting requires either per-frequency cipher sweeps narrowed around eigenfrequencies, or eigen-decomposition (PCA / DMD) of the FDTD time series. Neither exists yet — added as **cipher v13 Gap C6** in [[project_cipher_v13_gap_inventory]].
3. **prism_13fold has no cipher_v12 entry.** 56/682 configs fall back to v1 TE11 (per Thread 24's note to Agent A in 25-doc).

**Sub-topic B — 5D-6D dataset inventory (25-doc, found and consolidated, partial coverage).** Located at `research_data_raw/atom_freq_sweep/{5D,6D}/`. Coverage: **102 / 151 atom-shape distortion variants (67.5 %)**. The full 619-shape cipher_v12 polyhedron library has **NO** 5D or 6D coverage — only the atom-archetype subset. Critical correction: the dim label is the **drive Fibonacci/k-nacci ratio** (~1.755 at 5D, ~1.928 at 6D), NOT a 4D/5D/6D *spatial polytope*. Cavity geometry remains 3D molecular shape; "5D" means the 3D cavity probed at the K=5 driving regime per `physics/fibonacci_bands.md`. Treat as drive-program axis, not coordinate-space axis.

**Combined headline.** v2 + 5D-6D landed an honest-positive *quality-of-life* improvement (CMT screening usable as a higher-fidelity novelty detector with bandwidth halved) and an honest-positive *dataset-availability* delta (102 atom variants ready for cross-domain extensions), but NOT the headline "skip pair-FDTD via Layer-2 prediction" the build was originally targeting. The honest reading: **CMT v2 in this form is still NOT a viable Layer-2 predictor; pair-FDTD remains required for production.** Cross-domain applications (protein folding, biometal stability, composite chamber predictions) appropriately remain HELD pending v3 — but the dataset substrate they need is now in place per 25-doc's USABLE-today inventory.

**Updates relevant to the lit review tables above:**
- "Cipher v13 development is GATED on user explicit open" row (from [[project_cipher_v13_gap_inventory]]) — **NEW Gap C6 added**: cipher_v12 spectral-integral data type cannot deliver per-mode probe weighting; v13 needs either per-frequency narrow-band cipher sweeps or eigen-decomposition of FDTD time series. Surfaces a concrete dataset requirement, not a fitting tweak.
- "Pair-FDTD remains the production prediction path" — **REINFORCED**. v2 doesn't change this; the architectural verdict from 23-doc holds.
- **New row: "5D-6D dataset is partial (atom-archetype subset only); the user phrasing 'all 600+ shapes' is not literal."** Affects how we frame cross-domain extensions: present them as enabled-on-the-atom-subset, not enabled-on-the-full-cipher.

**Slug deltas this pass:** 24-doc + 25-doc added internal slugs `[ref:gwc-cmt-predictor-v2-2026-05-14]`, `[ref:gwc-dataset-5d6d-inventory-2026-05-14]`. No new external slugs (both build on existing CMT + cipher bibliography).

### Pass 1 follow-on (2026-05-14, same day): Lit review 26 (L6 — photon tunneling AS A COMPUTE PRIMITIVE at GWC's specific regime)

**Triggered by** the user request to formalize the photon-tunneling architectural advantage flagged in [[project_paradigm_advantages_to_formalize]] Entry 1. The L6 question: at GHz / sub-wavelength / classical-EM / room-temp specifically, where does the literature stand on tunneling-as-compute (vs tunneling-as-transport / tunneling-as-switch)?

**Headline.** **WHITE SPACE in the GWC-specific framing, with three nearby occupied seams that we must distinguish from cleanly.**
1. **Quantum-coherent waveguide CNOT (Bristol Si platform, Politi 2008 *Science* `[ref:obrien-bristol-cnot]`)** — strongest "tunneling-as-gate" prior art, but ~800 nm optical, dual-rail single-photon Fock states, gate-paradigm framing. Wrong scale + wrong paradigm.
2. **FTIR-as-switch / optical transistor (Goodarzi-Ghanaatshoar 2016/2018 `[ref:goodarzi-ghanaatshoar-2016/2018]`, US6519382, US10466422)** — FTIR event load-bearing for gain mechanism, but THz/optical, transistor framing, switch-payload-elsewhere paradigm.
3. **Coupled-cavity Bose-Hubbard / Jaynes-Cummings-Hubbard simulators (Hartmann-Brandão-Plenio 2006 `[ref:hartmann-brandao-plenio-2006]`, Greentree 2006, Hartmann 2008 review)** — photon hopping IS the J-coupling kinetic term, BUT regime is overwhelmingly optical/superconducting-mK, compute target is *physics simulation* of a different system (not general fingerprint compute), framing imports many-body Hamiltonian language wholesale.

**Closest GHz/classical-EM/cavity-cavity sibling found:** Dembowski-Hofferbert-Stöckmann 2000 *PRL* `[ref:dembowski-2000-chaos-tunneling]` + Hofferbert 2005 *PRE* `[ref:hofferbert-2005-chaos-tunneling]` — superconducting microwave annular billiard at GHz, demonstrates whispering-gallery-mode chaos-assisted tunneling with measured quasi-doublet splittings. **Pure fundamental-physics framing; no compute primitive proposed; mechanism is intra-cavity (regular-region torus tunneling), not GWC's inter-cavity near-field coupling. Two decades unfollowed in a compute direction — that itself is a white-space signal.**

**Composite-chamber TLS framing flip (50-year literature inversion).** Lisenfeld 2017 *Sci. Rep.* `[ref:lisenfeld-2017-tls]`, Phillips 1972, Anderson-Halperin-Varma 1972: TLS in amorphous solids studied EXCLUSIVELY as parasitic loss for mK qubits. **Nobody has flipped the framing to "use the BMG TLS continuum as a compute resource at room temperature."** This is the architecture per [[project_composite_metal_glass_chamber]], inverted: room-temp TLS-as-resource is unambiguous white space. Patent-strategy implication landed in [[project_patent_strategy_2026-05-14]] §"Refined patent-claim language guidance" item 3 (dependent claim on "amorphous metallic glass infill providing tunneling-junction impedance continuum").

**Completion-latch tunneling-time mechanism story.** Steinberg 1993 single-photon tunneling-time `[ref:steinberg-1993-photon-tunneling-time]` + TSVF + Lundeen 2011 weak-measurement makes postselected tunneling time structurally identical to a completion-latch readout. Sister 20-doc's completion-latch primitive ([[project_completion_latch_primitive]]) gains a concrete pre-existing physics-result mechanism story; this is NOT a new physical hypothesis we invented. Three-or-four-paper thread, no consensus framing — sparse but published.

**Refined patent-claim language (delivered to [[project_patent_strategy_2026-05-14]]):**
- Use **"evanescent inter-cavity coupling"** in claim head, not "tunneling" (avoids overloaded FTIR-switch and waveguide-CNOT prior art)
- Stake **"passive room-temperature GHz cavity-cavity hybridization spectrum as compute fingerprint"** as the claim head
- Add dependent claim on **"amorphous metallic glass infill providing tunneling-junction impedance continuum"** (the 50-year inversion)
- Add dependent claim chaining drive-parameter ISA to spectral hybridization (connects to 12-doc novelty surface)
- Reserve "quantum-mechanical mechanism without quantum cooling" for **white-paper / marketing language ONLY** — not in claim head
- Volunteer prosecution-history defensive citations: Bristol O'Brien CNOT, Goodarzi 2018, US6519382, US10466422, Hartmann-Plenio BHM simulators

**Updates relevant to the lit review tables above:**
- "Composite chamber operating mode is white space" row (from Pass 1 15-doc) — **DEEPENED** by 26-doc: the more-specific frame is "GHz characterization *of the tunneling-junction continuum at every void interface*."
- "Don't try to claim tunneling-as-novel" — Bristol CNOT and Hartmann-Plenio BHM simulators establish tunneling-as-compute exists; novelty is the **regime + paradigm combination** (GHz + classical-EM + room-temp + fingerprint), not tunneling per se.
- New row: **"Dembowski 2000 / Hofferbert 2005 chaos-assisted-tunneling microwave billiards — the closest sibling that never crossed into compute. Cite to distinguish-not-invalidate; flag the two-decade unfollowed status as white-space evidence."**

**Slug deltas this pass:** 26-doc added ~12 new external slugs (Bristol-CNOT, Goodarzi 2016/2018, Hartmann-Plenio 2006, Greentree 2006, Hartmann 2008 review, Dembowski 2000, Hofferbert 2005, Longhi 2014 AB-cage, Yang 2016 quantum-dot bimodal, Lisenfeld 2017 TLS, Steinberg 1993 tunneling-time, Zhou 2014 spin-Hall photon tunneling). BIBLIOGRAPHY current.

### Pass 1 follow-on (2026-05-14, same day): Lit review 27 (L7 — non-gate-logic compute paradigms; GWC's place in the landscape)

**Triggered by** the user request to surface prior art on non-gate compute paradigms — specifically the fingerprint-as-compute approach distinct from binary/trinary/qubit, with attention to per-cycle information density. Companion to [[project_paradigm_advantages_to_formalize]] Entry 2 + [[project_harmonic_compute_paradigm_clean_room]].

**Categories surveyed:** reservoir computing (RC), neuromorphic / spiking NN hardware, reaction-diffusion (Adamatzky), cellular automata (CA), stochastic computing, DNA / molecular computing, optical neural networks with diffractive layers (D²NN), membrane / P-systems, memristive compute, quantum reservoir computing (QRC), wave-based logic (Caulfield-Solli-Engheta), and biological "fingerprint" substrates (cochlea, retina, olfactory).

**Headline (closest published competitor to "high-dimensional fingerprint as terminal compute output at substrate level"):** **NONE EXACTLY.**

Every engineering paradigm surveyed collapses to scalar/discrete somewhere in the substrate→readout→application pipeline:
- **RC** preserves high-dim *internal* state but trains a linear readout that outputs scalars/labels
- **Neuromorphic** preserves spike-timing internally but downstream classifiers consume scalar features
- **Memristive** uses analog conductance internally but compute output is digital classification
- **D²NN** preserves coherent fields through diffractive layers but the final intensity readout is discrete-class
- **QRC** maintains high-dim quantum state but the trained readout collapses it to scalar predictions
- **Silicon cochlea** (Lyon-Mead 1988 `[ref:lyon-mead-1988]`) preserved tonotopic structure but deployed as front-end to standard digital pipelines
- **Electronic noses** (Persaud-Dodd 1982 `[ref:persaud-dodd-1982]`) use receptor-array principle but readout is overwhelmingly classification

**Cleanest white-space pocket identified:** **No published engineering work treats the receptor / cochlear / cone fingerprint as the *terminal* compute output** — it's always a feature for downstream classification / regression. GWC's commitment to keep the fingerprint terminal is structurally unprecedented in the engineering literature.

**Closest philosophical alignment:** **Caulfield-Dolev 2010 *Nature Photonics*** `[ref:caulfield-dolev-2010]` — "the optical-gate-emulation approach is a category error; light's natural form (continuous, parallel, high-dimensional) should be preserved as the compute primitive." 15+ years old, sparsely followed. **Cite as precedent inoculating against the "optical compute has been tried and failed" reviewer reflex.**

**Closest substrate-failure-mode lineage to address honestly:** **Adamatzky reaction-diffusion line** (25 years, no commercial deployment). Failure modes: chemistry/slime-mold substrate (slow, uncontrollable), seconds-hours timescale, no operator-controllable knobs. **GWC's substrate (GHz photonic, drive-parameter ISA, controllable) breaks each of Adamatzky's specific failure modes** — but the comparison must be made explicitly to inoculate against "non-gate compute has been tried and failed" by association.

**Refined claim language (delivered to [[project_patent_strategy_2026-05-14]] §"Refined patent-claim language guidance" items 7-10):**
- Claim **"non-binary preservation across substrate + readout + application as a combined property"** — every other paradigm collapses to scalar/discrete at some layer; GWC's terminal-fingerprint commitment is structurally unprecedented.
- **Cite Caulfield-Dolev 2010** as prior philosophical alignment; inoculates the "optical compute has been tried" reflex.
- **Cite Adamatzky reaction-diffusion lineage to distinguish substrate failure modes** — name them explicitly; explain how GWC's substrate breaks each.
- **Honest-negative discipline:** non-binary preservation is a *paradigm choice*, not a *value proposition by itself*. Patent and publication must keep paradigm framing separate from energy-density / information-density / task-fit advantages, or it sounds like "we did it differently" without proving "we did it better."

**Updates relevant to the lit review tables above:**
- "Non-binary preservation through full pipeline" row — **NEW WHITE SPACE confirmed**. GWC is the first engineering paradigm explicitly committing to terminal-fingerprint preservation at substrate level.
- "Biological fingerprint substrates as compiler template" row (from [[project_biology_as_compiler_template]]) — **REINFORCED**. The cochlea/retina/olfactory architecture has a 1B-year track record; engineering has never imported the architecture wholesale. The convergence between V1→V2→V4→IT cortex hierarchy and the K-nacci scale ladder (cell K=2 → cluster K=3 → region K=5 → device K=8) gains philosophical-alignment grounding.
- "Optical compute as a category error" row — **NEW**: cite Caulfield-Dolev 2010 in any external publication as the philosophical precedent. Without this citation, reviewers default to "optical compute has been tried"; with it, the conversation moves to "this is the category-correct approach Caulfield argued for in 2010."

**Slug deltas this pass:** 27-doc added ~8 new external slugs (Caulfield-Dolev 2010, Lyon-Mead 1988 silicon cochlea, Persaud-Dodd 1982 electronic nose, Adamatzky reaction-diffusion review, photonic-RC review 2025, neuromorphic survey, memristive review, D²NN Lin 2018 *Science*). BIBLIOGRAPHY current.

### Pass 1 follow-on (2026-05-15): Lit review 37 (P1 phase-aware polarization on BOX-2 JJ pickle -- honest negative on the testable form)

**Triggered by** session task and antecedent finding 29 (honest-negative on BOX-1 pickle, no phase data). New BOX-2 pickle (results_test_jj_box2_producerfix/, 750 configs) ships vert_spec_*_complex.npy + vert_field_*_ez_trace.npy, partially unblocking polarization analysis -- but only on Ez (full Stokes still gated).

**Headline (negative -- the prediction does not survive the test as framed):** Across the 600 detuned configs (freq_ratio_AB != 1), the per-probe Ez phase distribution at the joint-mode peak and the inter-cavity delta-phi_AB at the same peak do NOT correlate with the cipher v12 / CMT v1 RESONANT-EXCHANGE coupling-mechanism prediction. Antibonding rate is **invariant** under coupling level (33-35% across c0/c2/c4/c8), **invariant** under topology (33-35% across near_field/aperture/shared_wall), and **invariant** under shape (33-35% across bicone / octahedron / prism_{7,11,13}). If RESONANT-EXCHANGE were dominant we would expect (a) antibonding to rise with coupling and (b) topology to discriminate -- neither shows.

**Confound resolved:** the headline 100% bonding rate at freq_ratio ~ 1 (150 of 150 configs) is a drive-degeneracy artifact -- all 150 configs share fA = fB = 1.125 GHz, so the joint peak IS the drive line and delta-phi_AB ~ 0 by construction. Median |delta-phi_AB| = 0.0000 rad in this subset.

**Scope of negative:** falsifies *Ez-only phase relation at the joint-mode peak discriminates RESONANT-EXCHANGE coupling*. Does **not** falsify CMT v1 RESONANT-EXCHANGE itself; the richer claim -- antibonding **Stokes-vector** correlation across paired cavities -- still requires Ex/Ey/Ez per-probe data and is gated on the next-gen producer fix (carried forward from 29 + 24). Per [[feedback_cipher_no_corrections]] and [[feedback_intellectual_honesty_first]]: do not weaken CMT v1 RESONANT-EXCHANGE on this evidence alone.

**New gotchas (4):**
- G-1: Probe count is **10**, not 14 as task brief stated. specA.shape = (10, 1945) confirmed across all five shapes.
- G-2: ratio_~1 ~ fA = fB drive is degenerate; exclude from bonding/antibonding analyses unless explicitly studying drive-locked response.
- G-3: detuned drive ratio (especially 1.214) sorts delta-phi_AB by drive geometry, not coupling. ratio_1.1-1.4 bucket has 0% bonding / 40% antibonding regardless of coupling/topology.
- G-4: per-probe phase std at peak (median 1.20 rad ~ 69 deg) is dominated by azimuthal-mode geometry, not polarization rotation. Ez probing conflates the two; Stokes separates them.

**Slug deltas this pass:** 37-doc added **0 new external slugs**. Pure internal data re-analysis. BIBLIOGRAPHY appended with the headline lump entry (no slug additions).

**Re-queues:** (1) full Stokes (Ex/Ey/Ez) analysis once next-gen producer lands vector probes; (2) free-decay-peak polarization re-run (pulse-then-decay protocol) rather than driven-response peak; (3) producer-side schema fix for G-1 probe count.

### Pass 1 follow-on (2026-05-15): Lit review 39 (Thread 18 closeout -- bonding/antibonding parity on BOX-2 phase-preserving pickle)

**Triggered by** session task and antecedent Thread 18 (18_test_bicone_antibonding_2026-05-14.md). Thread 18 flagged that phase-preserving probes were needed to definitively settle whether the bicone+bicone near_field DC-collapse (mag_ratio ~1.0003) hid an antibonding partner mode. The E_z probe landed in tpu_resim_engine_v2.py 2026-05-14; the 750-config phase-preserving pull completed; this is the closeout.

**Headline (bicone DC-collapse verdict, UPHELD):** Mid-plane spatial classification of bicone+bicone near_field (n=50) shows 34 BONDING_SPATIAL / 0 ANTIBONDING_SPATIAL / 16 MIXED. Phase data does NOT reveal a hidden antibonding partner. The bicone v[2] equatorial-vertex injection drives a midplane antinode at the cavity fundamental -- unique among the 5 shape pairs. Every other (shape, topology) combination in near_field (prism_7/11/13: 50/50 ANTIBONDING_SPATIAL; octa: drive-dependent split) confirms the bicone case is geometric-injection-asymmetry-driven, not photonic-molecule bonding. Thread 18 verdict (linear-superposition null) sealed.

**CMT v1 RESONANT-EXCHANGE BF on phase-aware data:** 4.65% match within +/-10% of FDTD doublet split (6/129). Far worse than CMT v2 pool-30 51% benchmark. CMT v1 remains a useful partitioner / novelty-detector but is not a quantitative coupling-strength predictor on phase-aware data. Consistent with antecedent 23 (Layer-2 honest-negative). Caveat: 2g vs g splitting-convention question outstanding; ordering (v1 << v2) robust.

**New gotcha (1):**
- G-5: Delta_phi_AB at probe_0 (inside-cavity vertex probe, near v[2] injection source) is determined entirely by drive parameters (dA, dB, fA, fB), not by inter-cavity mode hybridization. Distribution is identical across all 15 (shape, topology) cells (32 BOND / 8 ANTI / 10 MIX out of 50). 25/25 drive tuples are classification-homogeneous across shapes; 0/25 show shape variation. Single-probe interior-phase classifiers MUST be cross-checked against mid-gap (cavity-external) probes before any bonding/antibonding claim. Standing protocol [[feedback_verify_summary_stats_against_raw]] extended.

**Slug deltas this pass:** 0 new external slugs. Bibliography map updates appended for [ref:smith-boyd-2004], [ref:boriskina-2010], [ref:gwc-test-jj-comprehensive-2026-05-13], [ref:gwc-test-jj-thread18-2026-05-14], [ref:gwc-layer2-cmt-methodology-2026-05-14].

**Re-queues:** (1) Thread 18 follow-up #1 (symmetrize injection -- drop v[2], use only z-axis apex vertices) -- if BONDING_SPATIAL collapses to ~0, geometric-injection-asymmetry verdict is complete; (2) CMT v1 RE doublet-convention re-derivation; (3) drive-phase-injection model documentation into engine + CMT predictor methodology so the artifact is not re-discovered.

### Pass 1 follow-on (2026-05-15): Lit review 38 (P2 transfer entropy v2 -- classical Schreiber 2000 TE on raw Ez time series, 750-config box2 JJ pickle)

**Triggered by** the box2 producer-fix sweep (2026-05-15) finally persisting raw vert_field_*_ez_trace.npy probe traces, satisfying engine extension E11 that finding doc 30 (2026-05-14) had to defer around with a frequency-ordered Schreiber adapter. Direct re-run of P2 from [[project_session_checklist_2026-05-14]] using the LITERAL Schreiber 2000 estimator on the raw time series, per the task brief.

**Headline (positive on direction, null on architecture):** Of 750 configs:
- **31.7% show |asymmetry z-score| > 3 sigma** vs shuffled null (1.8x the doc-30 freq-ordered rate of 18%).
- **51.2% show |normalized asymmetry| > 0.3** -- the task brief clean-directionality criterion. 216 are A->B dominant; 168 are B->A dominant.
- **Normalized asymmetry ranges from -0.95 to +0.97** -- nearly the full [-1, +1] range, vs the +/-0.10 bits range the freq-ordered run could detect.

**Major methodology finding (settles a doc-30 self-flagged worry):** Across the 656 configs that appear in both runs, raw-TE vs freq-ordered-TE sign agreement is **301/656 = 45.9%** -- slightly BELOW chance baseline. The 5-config spot-check shows 2/5 agreement (3 explicit disagreements). The freq-ordered estimator was sign-INVERTED relative to physical flow direction, not just orthogonal to it -- confirming doc 30 theoretical prediction empirically. Doc 30 numbers and any downstream re-uses must note the sign-inversion explicitly.

**The dominant signal is drive-asymmetric, not architecture-asymmetric.** Topology, coupling, and shape are statistically silent at aggregate scale:
- aperture, near_field, shared_wall mean asym_norm: +0.033 / +0.042 / +0.034 (n=250 each)
- c=0, 2, 4, 8: +0.034 / +0.046 / +0.034 / +0.035
- 5 shape families: +0.028 to +0.055

In contrast, **decoh asymmetry (dB-dA) is dominant**: mean asym_norm = +0.71 at dB-dA=-0.2 (A louder), -0.71 at dB-dA=+0.2 (B louder). Sign convention recovers the **physical** energy-flow direction (louder cavity drives quieter), opposite to the freq-ordered estimator readout in doc 30.

**Implication for [[project_directional_channel_memory_pivot]]:** the directional flow IS recoverable with proper temporal data, but it is OPERATOR-IMPOSED via drive duty cycle, not GEOMETRY-IMPOSED. The 30 fully-symmetric homo-pair configs (dA=dB AND fA=fB) show ZERO 3-sigma directional hits. The homo-pair JJ pull lacks the architectural directional channel; the next lever is a hetero-pair sweep (shape_A != shape_B) where geometry asymmetry could compete with drive asymmetry. Carried as QUEUED-NEXT.

**A1 caveats addressed:** float32 -> float64 promotion done at np.load time to handle 1e-7 |max| noise floor. Octahedron 0.17% engine_v2 systematic offset preserved as flag in results but empirically invisible to TE (per-config equal-occupancy binning is translation-invariant within a trace; octa mean asym_norm +0.028 statistically identical to bicone +0.030 and overall +0.036).

**Slug deltas this pass:** 38-doc added **0 new external slugs**. Reuses [ref:schreiber-2000-te] (now a literal-application rather than freq-ordered-adapter citation) and [ref:cover-thomas-2006-info-theory]. BIBLIOGRAPHY appended with the [ref:schreiber-2000-te] usage update only.

**Re-queues:** (1) hetero-pair JJ sweep on Hetzner BOX-2 with raw probe persistence, to test geometry-vs-drive directional competition; (2) symmetric-drive sub-sweep (dA=dB, fA=fB, varying topology x coupling x shape) for tightened geometry-driven null; (3) per-probe scan across the 10 probes per cavity for spatial-mode-resolved TE; (4) k_history>1 sensitivity on a 50-config sub-sample. All carried to RESEARCH_TRAIL.

### Pass 1 follow-on (2026-05-15): Lit review 41 (Thread 20 / JJ-CL-3 -- postselection / delayed-choice phase-aware on 750-config BOX-2 pickle)

**Triggered by** the BOX-2 750-config phase-preserving JJ pickle finally landing (engine_v2 phase-preserving probe gap #2 RESOLVED 2026-05-14) and Thread 20 / Test JJ-CL-3 being pre-registered as the cheapest of three completion-latch primitive class tests ([[project_completion_latch_primitive]]). Companion to active tests JJ-CL-1 (Fink time-reversal-mirror, ~6 hr FDTD per shape, QUEUED-HETZNER) and JJ-CL-2 (engineered absorber asymmetry pair sim, finding doc D1 reported inconclusive due to float32 FFT noise floor at off-resonance drive; this passive analysis is the cheap alternative). Per [[feedback_intellectual_honesty_first]] and [[feedback_dont_dismiss_stigma_tagged_ideas]], honest-negative readiness baked in.

**Headline (HONEST_NEGATIVE):** No postselection-conditional substrate signature survives drive-protocol control AND multiple-comparison correction. The completion-latch primitive class is NOT killed; the spatial-asymmetric-absorption mechanism candidate within that class is constrained to at most marginal (single-bucket p ~ 0.02--0.07; Bonferroni alpha=0.0083 across 6 simultaneous tests; no bucket passes). 750/750 configs parsed in 3.3 s; analysis is reproducible (data/analyses/thread20_postselection/results.json + scripts/analyze_jj_completion_latch_existing.py).

**Two converging null evidences:**

1. **Time-reversed Ez(A)<->Ez(B) cross-correlation asymmetry** (forward vs reversed delta_peak_lag_ratio) is 8.96e-4 mean|.| across all 750 configs, IDENTICAL to 3 sig figs across all three topologies (aperture, near_field, shared_wall = 8.96e-4 each) AND across all five shape pairs (8.958e-4 to 8.965e-4). Grouping by (dA, dB, fA, fB) drive tuple: within-bucket std = 1e-6, 1000x smaller than the between-bucket signed-mean range (-4.4e-4 to +6.9e-3). The signal is **entirely a source-protocol artifact** -- cluster A and cluster B driven at different (f, decoh) inject time-reversal-asymmetric signals by construction. Classical Onsager reciprocity of the substrate is unviolated.

2. **Postselection-conditional per-probe phase asymmetry at joint-mode peak.** Naive postselection (top quartile of final-time vertex-A energy, no drive control) produces aperture kuiper_like_A = 0.466 (p < 0.001) -- but inspection reveals 100%% of dA50_dB10 configs are postselected as top-quartile in EVERY topology, so naive postselection is implicitly selecting on injection drive parameters. Drive-controlled postselection (top quartile within each (dA,dB,fA,fB) drive bucket) collapses aperture kA from 0.466 to 0.041 (p = 0.94). Remaining drive-controlled signals (shared_wall kB p = 0.025/0.028 depending on permutation seed, near_field kB p = 0.068, aperture kB p = 0.060) cluster near the null 95th and do NOT survive Bonferroni correction. Consistent with multi-comparison null tail.

**New gotcha (1):**
- G-6: BOX-2 750-config pickle has max |mag_ratio - 1| = 4.9e-4, BELOW the 1e-3 threshold the original BOX-1 682-config audit used to identify near_field as the only coupled topology. Any future analysis that ASSUMES near_field configs with > 1e-3 coupling exist in this pickle should pre-check. Re-split at 1e-4 captures the upper tail (100 of 250 near_field configs).

**New protocol (1):** Any future postselection-based analysis on this dataset MUST use drive-controlled permutation tests as null model, NOT uniform permutation. Both the naive uniform-shuffle null and the naive top-quartile split are confounded by drive parameters that control phase imprinting on probes by construction.

**Implication for [[project_completion_latch_primitive]]:** the primitive class survives this null. The Fink/Lerosey 2.45 GHz time-reversal-mirror classical-EM existence proof (Lerosey 2007 Science) remains valid. The active tests JJ-CL-1 (Fink mirror impulse-response broadcast and re-focus) and JJ-CL-2 (engineered absorber asymmetry pair sim, BOX-2 re-run queued at T-B2-9) test DIFFERENT mechanism candidates and are not preempted by this null. What this passive analysis falsifies is ONE specific mechanism candidate: SPATIAL-ASYMMETRIC-ABSORPTION as a passively-detectable Wheeler-Feynman-style absorber-boundary signature in symmetric-drive coupled-cavity simulations at substrate-coupling regimes |mag_ratio - 1| < 5e-4.

**Slug deltas this pass:** 41-doc added **0 new external slugs**. BIBLIOGRAPHY.md "Used in:" updates appended for [ref:fink-1992-time-reversal], [ref:lerosey-2007-time-reversal], [ref:aharonov-bergmann-lebowitz-1964], [ref:aharonov-vaidman-1990], [ref:wheeler-1978-delayed-choice], [ref:jacques-2007-delayed-choice], [ref:wheeler-feynman-1945] -- all slugs were locked in lit review 20 (2026-05-14).

**Re-queues:** (1) active test JJ-CL-1 Fink time-reversal-mirror still queued (cleanest classical-existence-proof test); (2) active test JJ-CL-2 absorber-asymmetry re-run on BOX-2 (T-B2-9, wave-2 slot 3/3); (3) IF user requests follow-up on alternative postselection criteria (spectral-envelope target match, final-energy-ratio rather than absolute final-A-energy), the analysis script is parameterizable and the drive-controlled permutation null protocol is now standing.

### Pass 1 follow-on (2026-05-15): Lit review 55 (R-6 — biology under TSVF lens, six-domain survey)

**Triggered by** R-6 task brief: does any biological system show post-selection signatures plausibly attributable to retrocausal information use under the Two-State-Vector Formalism? Six domains surveyed (glycolysis timing, phototransduction, neurotransmitter ISI, quantum biology candidates, anticipatory behavior, microtubule/Orch-OR). Honest-negative discipline per [[feedback_dont_dismiss_stigma_tagged_ideas]] + [[feedback_intellectual_honesty_first]] enforced upfront with three failure-mode-distinguishing protocols.

**Headline (HONEST-NEGATIVE):** **Zero of eleven cellular-biology mechanisms surveyed require retrocausation; eleven of eleven admit forward-time / standard explanations.** Per-domain table catalogues: glycolysis = multi-step gamma + allosteric feedback; phototransduction = enzymatic amplification cascade (Hecht 1942 / Baylor 1979); ISI = quantal release + refractory + network (Katz 1969); FMO = ENAQT post-Cao-2020 reframe (vibrational, not long-lived electronic coherence); cryptochrome = ordinary spin chemistry (Schulten 1976 / Steiner-Ulrich 1989) with optional Kominis 2009 quantum-measurement overlay; Turin olfaction = contested forward-time IET (Block 2015 refutation in mammalian receptors); enzyme tunneling = forward-time vibrationally-enhanced tunneling (Kohen-Klinman 1998); heliotropism = circadian clock (Atamian 2016); chemotaxis = past-gradient integration at Berg-Purcell physical limit (1977); Physarum = reinforcement-feedback transport network (Nakagaki 2000 / Tero 2010); Orch-OR = Tegmark 2000 decoherence-time gap of 10^11–10^18 orders unrebutted.

**Cleanest TSVF-COMPATIBLE candidate (with caveats):** **cryptochrome radical-pair magnetoreception.** Robust, replicated, mainstream mechanism (Maeda 2008 chemical-compass demonstration; Hore-Mouritsen 2016 canonical review). Kominis 2009 (*PRE* 80:056115) explicitly proposed a quantum-measurement / Zeno-effect reading that maps naturally to TSVF pre-and-post-selection language. **Honest caveat:** TSVF adds *interpretation*, not *new predictions*. All observed singlet/triplet yields are reproduced by ordinary forward-time spin Hamiltonians. Falls in category-(b) of the upfront scorecard ("compatible with TSVF but ALSO compatible with ordinary statistics"), NOT category-(c) ("inconsistent with all forward-time models").

**Cleanest empirical refutation:** **microtubule Orch-OR (Penrose-Hameroff).** The most explicit consciousness-as-completion-latch theory; the most empirically refuted candidate. Tegmark 2000 (*Phys. Rev. E* 61:4194) computed gross-magnitude decoherence times of 10^-13 to 10^-20 s for microtubule quantum-state candidates against the ~25 ms required by Orch-OR. Gap of 10^11–10^18 orders of magnitude unrebutted at the gross-magnitude level after 25 years. If the substrate cannot maintain coherence to required timescale, the question of whether the collapse is retro-time-symmetric is moot.

**Architecture verdict for GWC (load-bearing):** **GWC does NOT need to model retrocausation at the substrate level. DROP retrocausation from architecture roadmap.** Reasoning: (1) no biological mechanism requires it; (2) GWC's classical-EM substrate is empirically validated forward-time; (3) the completion-latch primitive class is structurally classical-EM (Fink/Lerosey 2.45 GHz time-reversal mirror is the existence proof); (4) Thread 20 / JJ-CL-3 lit review 41 (companion) showed no passively-detectable retrocausal signature in 750-config BOX-2 substrate data; (5) the math layer GWC actually needs is classical Maxwell + Drude + Onsager reciprocity + drive-controlled postselection statistics. **R-3 TSVF formalism retained as *interpretive* lens for delayed-choice / postselection experiments on the substrate, NOT as a structural extension of substrate physics.** R-3 may continue but the substrate-architecture question this lit review answers is decoupled.

**Slug deltas this pass:** 55-doc added **16 new external slugs** (`hecht-shlaer-pirenne-1942`, `baylor-lamb-yau-1979`, `katz-1969-quantal`, `ritz-adair-schulten-2000`, `maeda-2008-chemical-compass`, `hore-mouritsen-2016`, `kominis-2009-pre`, `schulten-werner-pedersen-1976`, `steiner-ulrich-1989`, `turin-1996`, `franco-2011`, `block-2015`, `atamian-2016-sunflower`, `berg-purcell-1977`, `kohen-klinman-1998`, `wagenmakers-2011-bem-critique`). Used-in updates for `[ref:engel-2007]`, `[ref:cao-2020]`, `[ref:hameroff-penrose-2014]`, both `[ref:tegmark-2000]` entries, `[ref:aharonov-bergmann-lebowitz-1964]`, `[ref:aharonov-vaidman-1990]`. All slugs abstract-verified per `[[feedback_findings_documentation_protocol]]`.

**Re-queues:** (1) None new from this lit review (architecture decision is final pending R-3). (2) Conditional re-opening: if R-3 TSVF formalism lands a result that *requires* substrate-level retrocausation to explain GWC simulation data, this verdict needs re-opening; currently the JJ-CL-3 honest-negative makes that conditional on a positive future test, not on existing data signature. (3) IF user requests follow-on on adjacent non-cellular biology literature (Bem 2011/2015 cognitive-anomaly with Wagenmakers 2011 critique, Mossbridge 2012 presentiment meta), the methodology of this lit review extends naturally — but that's R-3-adjacent rather than substrate-architecture-load-bearing.

