# 28 — Bridge: Geometric Phononic Generation (GPG) ↔ Geometric Wave Compute (GWC)

**Date:** 2026-05-14
**Type:** Integration / architecture cross-walk (per session-checklist L1.1, distinct from L1 cavity-optomechanics lit pass).
**Sister to:** `27_non_gate_logic_compute_paradigms_2026-05-14.md` (paradigm-landscape positioning) and the engine-extension blocking work flagged in CANONICAL_STATE 2026-05-14 (E_z probe, P1 polarization, P3 per-mode DMD).
**Time cap:** 90 min (used).
**Discipline:** [[feedback_intellectual_honesty_first]] — honest negatives ARE the deliverable if the bridge is mostly dead. [[feedback_findings_documentation_protocol]] — every claim cites the GPG/GWC document line it comes from. [[project_harmonic_compute_paradigm_clean_room]] — flag any GPG framing that imports gate-compute language; flag any GWC framing that would silently constrain GPG.

---

## Trigger

Session-checklist item L1.1 (`[[project_session_checklist_2026-05-14]]`): bridge the `geometric_phononic_generation` project INTO the GWC architecture. Distinct from L1 (cavity-optomechanics lit pass, queued but not yet executed). The user's framing was: cross-walk GPG primitives to GWC's Layer-1 NMF basis (the seven foundational expressions `CONCENTRATE / DISTRIBUTE / RADIATE / POLARIZE / TRIANGULATE / CUBIFY / FRUSTRATE` validated empirically by NMF on 27,830 fingerprint instances — see `physics/seven_expressions_basis.md`); identify which phononic modes naturally map to which NMF op; surface engine-extension overlap; flag honest mismatches.

---

## Investigation

### Methodology

Read GPG project end-to-end (12 docs: README, CANONICAL_STATE, SESSION_STATE, concept.txt, mechanism_inventory.txt (M001–M010), spitball_ideation.txt (S001–S005), GLOSSARY, RELATED_RESEARCH, architecture/01_concept.md, physics/photosynthesis_pathway_delta.md, physics/photosynthesis_comparative_analysis.md, changelog.md, mechanisms/README, tests/INDEX.md). Cross-walked against GWC `CANONICAL_STATE.md` (validated cell-layer primitives + memory-class audit), `physics/seven_expressions_basis.md` (the 7-NMF basis), `primitives/validated.md` (7 cell-layer shapes), `PROGRAMMING_SURFACE.md` (operator surface), `RELATED_RESEARCH.md`, and the FDTD engine v2 (`/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py`).

### Critical name-vs-content finding (READ THIS FIRST)

**The project named "Geometric Phononic Generation" is, on inspection of every document, NOT a phononic project.** It is an *electromagnetic / photonic* project investigating non-PV solar energy paths, with the word "phononic" in the project name appearing exactly twice: once in the title of `concept.txt` ("geometric phononic and photonic resonation") and once in the GLOSSARY entry for "Cold-plasma-glass enclosure" describing "switchable coupling node within a generation pipeline" with no acoustic-wave / mechanical-wave / phonon-mode treatment anywhere. Specifically:

- All ten mechanisms in `mechanism_inventory.txt` (M001 shape-driven solar **photon** capture, M002 cold-plasma-glass, M003 super-resonance massless-**photon** phase accumulation, M004 Casimir, M005 photosynthesis pathway delta, M006 hex-prism plasma device, M007 dual torus, M008 plasma element synthesis, M009 phi-closure frequency mixing, M010 DNA 4-letter ↔ 24-cell) are **photonic, plasma, or biological**. Zero treat acoustic / mechanical / elastic phonon modes as the load-bearing physics.
- The two physics drafts (`photosynthesis_pathway_delta.md` ~370 lines, `photosynthesis_comparative_analysis.md` ~250 lines) cover plant photosynthesis at the photon-channel layer (absorption, exciton transport, charge separation, OEC, ATP). The word "phonon" appears only twice in `pathway_delta.md` Section B.2 and Section I.1, both in the context of *vibronic coupling sustaining electronic coherence at 277 K* — i.e., phonons as a *bath* that the photonic transport survives, not as the substrate of compute.
- `tests/unaudited/` is empty. Zero phononic tests exist, planned, or pre-registered.
- `mechanisms/{proposed,validated,falsified,marginal}/` are all empty (only README scaffolds).

**Honest implication for the bridge.** The L1.1 task as framed ("cross-walk phononic primitives to GWC's NMF basis") cannot be executed against actual phononic primitives because none exist. The bridge that *can* be built is between GPG's photonic / plasma / photosynthesis mechanisms and GWC's electromagnetic compute substrate. That bridge is materially different from what the task framing assumed. This document delivers that bridge honestly and flags the naming inconsistency for resolution at the project level (rename, refocus, or commission actual phononic mechanism work).

### What GPG actually has (inventory)

Project state per `CANONICAL_STATE.md:1-10`: "CONCEPT KICKOFF. Project scaffolded 2026-05-13. No experiments run. No claims validated under GPG's audit." Two physics dossiers landed (`pathway_delta.md`, `comparative_analysis.md`); both are draft-1, awaiting internal contrarian audit. Brain id 38 (slug `geometric_phononic_generation`, entity 349). The only concrete next move on `SESSION_STATE.md` is M005a (cipher-archetype overlay on PSII pigment positions — geometric overlay analysis, no fab, no FDTD).

The 10-mechanism inventory rolls up into 4 candidate mechanism families (`architecture/01_concept.md:9-49`):

1. **Shape-driven solar photon capture** (M001 + sub-mechanisms M005a, M005c, M005e) — explicitly imports GWC's validated cell-layer primitives (bicone, octa, ico, C60, 24-cell-3Dproj) as the candidate absorber-geometry list. **Direct GWC dependency.**
2. **Cold-plasma-glass enclosure** (M002 + M006 + M007 + M008) — imports plasma_phasing's hex-prism device + ECR cavity proof + dual-torus pulsing. **Direct GWC cluster-layer dependency** (per `CANONICAL_STATE.md:46`, plasma-glass sandwich is the live cluster-coupling candidate after aperture coupling falsified).
3. **Super-resonance / coherent transport** (M003 split into M003a coherent-transport-efficiency + M003b amplification-beyond-input + M009 phi-closure pulse-ratio selector) — M003a STRONG MATCH to plant antenna coherence (Engel 2007, Panitchayangkoon 2010, Romero 2014); M003b stays in spitball pending conservation-physics doc.
4. **Casimir proximity channel** (M004) — orthogonal to all other mechanisms; isolated, no biology hook, no GWC hook.

Three concept-mechanism reframings emerged from the comparative analysis (`physics/photosynthesis_comparative_analysis.md` Section E):
- **M005a** — cipher-archetype overlay on PSII antenna pigment positions (Umena 2011 PDB 3ARC). Cheapest falsifier: geometric match score per archetype vs random baseline.
- **M005d** — cumulative-photon coupling cavity (OEC-equivalent for non-water chemistry) — overlaps with M002.
- **M005e** — kinetic-trap geometry (P680-equivalent: trap by irreversible downhill, not by energy minimum).

### Cross-walk to GWC's Layer-1 NMF basis

Per `physics/seven_expressions_basis.md:6-13`, the 7-NMF basis was empirically derived from NMF on 27,830 fingerprint instances and represents EM-field-pattern archetypes inside cavities driven at GHz under coherent F-2 drive. They describe **electromagnetic field organization patterns**, not mechanism families. Each cavity instance is a weighted mixture (typical: ~3 archetypes dominant, others residual).

Mapping GPG mechanism families onto these NMF ops requires asking: *if a GPG candidate mechanism were instantiated as a passive EM cavity at GHz with the GWC engine, which NMF expressions would the cavity's fingerprint mixture be dominated by?* This question is well-posed for shape-driven photon capture and (with caveats) for cold-plasma-glass; it is malformed for super-resonance and Casimir, which do not naturally live on a passive single-cavity-at-GHz substrate.

Confidence rubric: HIGH = direct overlap with validated GWC primitive's known mixture; MED = principle clean but GPG mechanism not yet localized to a specific GWC primitive; LOW = mapping requires assumption stack; NONE = the GPG mechanism does not live on the GWC substrate (no map possible without category error).

### Phononic-primitive ↔ GWC NMF op table (formal answer to L1.1)

Because the project contains zero validated or proposed phononic primitives, the table below uses GPG's *actual* mechanism families as rows and assesses NMF mapping for each. Rows tagged `[name-vs-content]` are listed because the project's name implies they should exist; the cell content is the honest "no candidate primitive in current GPG scope."

| GPG mechanism / candidate | GWC Layer-1 NMF op | Mapping confidence | Rationale (load-bearing) |
|---|---|---|---|
| **M001 Shape-driven photon capture (cipher-archetype absorber)** | **CONCENTRATE** primary; **TRIANGULATE** / **FRUSTRATE** as secondary mixture per archetype | **HIGH** | M001 explicitly inherits GWC's validated primitives (bicone, octa, ico, C60, 24-cell-3Dproj — `mechanism_inventory.txt:24-29`). Each of these primitives already has a characteristic 7-vector mixture from the lattice/circuit project's NMF run. Bicone in particular is suggested as ~"60% RADIATE + 25% POLARIZE + 15% OSCILLATE-via-CONCENTRATE-DISTRIBUTE cycling" per `seven_expressions_basis.md:33`. For absorber use the dominant op should shift toward CONCENTRATE (energy collects in localized regions = the chromophore-equivalent site). Cipher v12's CN≤6→{2,3} / CN≥7→{3,5} read maps onto TRIANGULATE/CUBIFY/FRUSTRATE selection per archetype. **This is the cleanest phototype-to-primitive bridge in the entire inventory.** |
| **M005a Cipher-archetype overlay on PSII** | **CONCENTRATE** + **TRIANGULATE** | **HIGH** (procedural) | The test produces a single number per archetype: geometric-match score vs random baseline. The match-score metric is geometry-only; no NMF op assignment is needed for the test itself. **But:** if the test passes (any archetype matches), the matched archetype's existing NMF mixture (bicone/octa/ico/C60/24-cell) is automatically the candidate fingerprint for engineered antenna design. **Bridge is operational without modification:** GWC's primitives table IS the candidate list; GWC's 7-vector table IS the design spec. |
| **M005c Substituent-tuned site-energy lattice** | **DISTRIBUTE** (across sites) + **POLARIZE** (per-site axis) | **MED** | Substituent tuning shifts site-energy by ~30 nm (Δ5 per `comparative_analysis.md:69`). At the EM-substrate level this is per-cavity eigenfrequency tuning — not directly a 7-vector mixture, but the resulting multi-cavity ensemble would distribute excitation across sites with axial preference. No GWC test currently exists for site-energy spread on a multi-cavity ensemble; this would be a new experiment class. |
| **M005e Kinetic-trap geometry (P680-equivalent)** | **CONCENTRATE** (asymmetric) + **POLARIZE** (irreversible direction) | **MED** | The plant trap is "irreversibly downhill in a specific direction, not energy minimum" (`comparative_analysis.md:175-179`). At GWC substrate this maps onto a directional-channel primitive — exactly the open primitive class flagged in CANONICAL_STATE 2026-05-14 ("Bilateral / directional propagation channel — OPEN"). **Direct intersection with GWC's [[project_directional_channel_memory_pivot]] thread.** Both projects need the E_z phase-preserving probe; GPG's kinetic-trap framing may seed GWC test design for the FMO-ladder candidate (Test JJ-Dir-1). |
| **M002 Cold-plasma-glass enclosure** | **CONCENTRATE** (cavity confinement) ⊕ time-modulation (NOT in 7-vector basis) | **LOW** | M002's role is "switchable / modulator / capacitor / amplifier coupling node" (`mechanism_inventory.txt:43-58`). The static cavity geometry maps onto NMF cleanly (it's a polyhedral / cylindrical / hex-prism cavity); the *switching* dimension is not in the 7-vector basis at all — the basis is per-instant fingerprint. To capture a switchable element the compiler needs a *sequence* of 7-vectors (per `seven_expressions_basis.md:45-46` "OSCILLATE = CONCENTRATE + DISTRIBUTE alternating in time"). M002 maps onto the *temporal compositions* of NMF ops, not a single NMF op. **Bridge lives at the dim_context / K-nacci recurrence layer (per `CANONICAL_STATE.md:80-87`), not the per-instant NMF basis.** |
| **M006 Hex-prism plasma device** | **TRIANGULATE** (hex = compatible with {3} / {2,3} band) ⊕ plasma-density structure (NOT in EM-only 7-vector basis) | **MED** | The hex-prism geometry maps cleanly to TRIANGULATE (hex symmetry) and may also activate FRUSTRATE if pumped at frequency mismatched with mode density. **But:** the plasma's *internal density structure* (the ECR cavity proof's load-bearing finding per Plasma Phasing) is a mass-loaded plasma response, not pure-EM. The 7-vector basis was derived from *empty-cavity* EM fingerprints. Plasma-loaded fingerprints are out-of-distribution for the existing NMF; they may decompose into the same 7 ops, or may require a basis extension. **This is open empirical work.** Engine extension required to even test (`tpu_resim_engine_v2.py` has Drude dispersive medium support added 2026-05-12 — see CONTRACT in engine header — so the empty-cavity NMF *can* be re-fit on plasma-filled cavities to test invariance, but no such run has been done). |
| **M007 Dual counter-rotating torus** | **NONE** (toroid excluded by GWC standing architectural rule) | **NONE** | Per `CANONICAL_STATE.md:104-106` "Standing architectural rule (added 2026-05-14)": curvature-imposed field-location (the toroid / WGM / ring failure mode) is **NOT** an acceptable answer for GWC primitive design. M007 is a closed-loop curved-geometry plasma device. **It is excluded from GWC primitive scope by the architectural rule.** This is a hard mismatch, not a soft one. GPG can pursue M007 on its own substrate (plasma physics, ion current, torus engineering) but it cannot inherit GWC primitive validation; the toroid lesson sustains. |
| **M003a Coherent-transport efficiency (vibronic-supported)** | (per-cycle would be DISTRIBUTE + POLARIZE; the *coherence-sustaining* mechanism is OFF the EM-only 7-vector basis) | **LOW** | M003a's load-bearing physics is *vibronic coupling sustaining a transport coherence at 277 K* — i.e., coupled photon ↔ phonon dynamics. The GWC engine v2 simulates Maxwell + Drude EM only; there is no acoustic / phonon co-simulation. The 7-vector basis describes the EM result of coherent transport but does not capture the vibrational substrate that maintains it. **This is the one place in GPG where actual phonon physics is load-bearing**, and it is exactly the place GWC's engine cannot represent. **HONEST ENGINE GAP — see §Engine sharing analysis.** |
| **M003b Super-resonance amplification beyond input** | **NONE** (claim contradicts engine physics) | **NONE** | M003b proposes phase build-up that yields more output than input, gated on a yet-undrafted conservation-physics doc (`mechanism_inventory.txt:80-85`, `spitball_ideation.txt:68-82`). The GWC FDTD engine is **linear Maxwell with no α·u² nonlinearity** (per `PROGRAMMING_SURFACE.md:14`), and the architecture's amplitude-as-gain finding (`CANONICAL_STATE.md:35` Test B3 cos=1.00000 across A=0.01 to 10) is structurally incompatible with input-exceeding amplification on the substrate. **Mapping NONE: M003b is, on the GWC substrate, equivalent to "claim more than the engine permits" and would require a different physics layer (nonlinear engine extension OR fundamentally non-EM physics).** This is an honest collision per `[[feedback_intellectual_honesty_first]]`. |
| **M004 Casimir proximity channel** | **NONE** (off-regime, off-substrate) | **NONE** | Casimir energy is a vacuum-mode rearrangement at sub-µm separation; GWC operates at GHz with cavity dimensions in cm. The energy density and length-scale separation make Casimir effectively zero on the GWC substrate. Even if M004 succeeds in its own regime, it does not inherit any GWC primitive validation and contributes nothing to the NMF basis. **Hard substrate mismatch; do not bridge.** |
| **M008 Plasma element synthesis (geometric recondensation)** | **NONE** (ablation / synthesis, not compute) | **NONE** | M008 is material-synthesis territory (cipher plasma engineering thread), not compute. No NMF mapping. Cross-references the BMG-fab work (`[[project_bmg_fab_pursue_candidates]]`) as a downstream consumer, but does not cross-walk to GWC NMF ops. |
| **M009 Phi-closure under frequency mixing (pulse-ratio selector)** | (per-cycle: NONE; this is a *drive-schedule* selector, not a fingerprint) | **NONE** | Phi-closure operates on the drive schedule — the path through the program surface, not the fingerprint. It would inform compiler design (drive_phase + dim_context selection) but is not a 7-vector op. Note: GWC's K-nacci recurrence per scale (cell K=2, cluster K=3, region K=5, device K=8 per `CANONICAL_STATE.md:81`) is the same family of math as phi-closure (phi is the K=2 limit constant). **Bridge lives at the K-nacci / Fibonacci-band layer**, not the NMF basis. |
| **M010 DNA 4-letter ↔ 24-cell** | **CUBIFY** (24-cell in 3D-projection) | **MED** (speculative) | If the DNA 4-letter pairing maps to 24-cell projection (S002 spitball + M010), the GWC validated primitive `24-cell-3Dproj` (`primitives/validated.md:21`) is the candidate substrate. NMF mixture for 24-cell is not separately published but inferred to weight CUBIFY (4D-projection origin). **Speculative bridge; load-bearing only if the DNA pitch-angle prediction holds, which is currently UNTESTED.** |
| `[name-vs-content]` Acoustic / elastic phonon modes in shaped cavity | (no candidate exists in GPG; cannot map) | **NONE** | The L1 lit-pass on cavity optomechanics (Aspelmeyer-Kippenberg-Marquardt 2014) is queued but not done; that pass is the prerequisite for any genuine phononic primitive in this project. |
| `[name-vs-content]` Mechanical resonator coupled to EM cavity | (no candidate exists in GPG) | **NONE** | Same — would need L1 first to even propose, then a full mechanism-inventory entry, then an audit pass. |

### Engine sharing analysis

The user asked: *where could the GWC FDTD engine and a phononic-compute simulation share infrastructure, and where is honest divergence?*

**GWC engine current state (`tpu_resim_engine_v2.py` header, 2026-05-12):** linear Maxwell FDTD on Yee grid, with v2 additions: per-cell ε_r / σ / Drude dispersive medium (ADE method), PEC mask, and 2026-05-14 phase-preserving probes (E_z, E-vector, H-vector, Poynting vector). Time-step ≈ Courant-bounded by speed-of-light propagation; cavity dimensions cm; frequencies GHz; medium = vacuum / dielectric / lossy / Drude-plasma / PEC. **No mechanical-displacement field, no acoustic stress-strain field, no phonon dispersion, no coupled-mode opto-mechanical Hamiltonian.**

**Honest sharing matrix:**

| Infrastructure component | Shared with phononic? | Confidence | Notes |
|---|---|---|---|
| Yee-grid topology (rectilinear cells, half-integer field placement) | YES — same grid topology works for elastic FDTD (e.g., Virieux-Levander stress-velocity formulation) | HIGH | Standard practice in geophysics elastic FDTD. The grid layout and update-loop scaffolding are reusable. |
| Update-loop time-stepping + Courant condition | YES — same explicit leapfrog template, but **different speed and different Courant bound** (acoustic c_s ~ km/s vs EM c ~ 3×10⁸ m/s) → different dt → cavity-size sims need ~10⁵× more steps for same physical time | HIGH | The infrastructure scaffolding is reusable; the specific Courant numbers and step counts are not. |
| Cavity-geometry definition (`build_polyhedral_cavity`, `get_vertex_positions`, etc.) | YES — geometry is substrate-agnostic | HIGH | A bicone is a bicone regardless of which wave equation runs on it. **This is the genuinely shared layer.** |
| Material grids (eps_r_grid, sigma_grid, drude_*_grid) | NO — phononic needs density ρ, Lamé λ/µ, attenuation Q | HIGH | Honest divergence. Each new material model is its own grid. |
| Drive injection (`injection_continuous`, `injection_gaussian`, `injection_pulsed_ft`) | PARTIAL — drive shape is reusable; coupling mechanism is different (E-source vs body-force or surface-displacement source) | MED | Source-injection scaffolding can be templated; concrete source coupling differs. |
| Field-probe API (`field_component_at`, `field_vector_at`, `poynting_vector_at`) | PARTIAL — same probe-at-point API works; phononic equivalents would be displacement / velocity / stress probes | MED | Mirror the API, swap the underlying field arrays. |
| Shape registry (`get_icosahedron_faces`, etc.) | YES | HIGH | Geometry is geometry. |
| Cipher v12 fingerprint dictionary (619 shapes × multi-dim sweep, 48,699 files) | NO — fingerprints are EM-spectrum-specific (`master.json` heatmaps are EM mode count / band / archetype reads at 5.0 GHz pulsed drive) | HIGH | Honest divergence. A phononic version would be a parallel dictionary; cannot reuse. |
| FDTD pickle ingest / sweep-runner pipeline (`results_test_*/`, `data/2026_05_14_pull/`) | YES — pickle structure is generic | MED | Could share, but no phononic pipeline exists today. |
| 7-NMF basis (CONCENTRATE / DISTRIBUTE / RADIATE / POLARIZE / TRIANGULATE / CUBIFY / FRUSTRATE) | OPEN — basis was derived on EM fingerprints; whether the same 7 archetypes decompose elastic-wave fingerprints is empirical (likely yes for energy-pattern archetypes, since the basis is essentially geometric pattern classes; specific weights would differ) | LOW (open empirical question) | If GPG ever runs a phononic mechanism, the cleanest first-test would be: re-do the NMF on the phononic fingerprints and compare the resulting basis to the GWC one. If the basis is the same 7 ops with different mixtures, the bridge is exceptional. If a different basis emerges, the projects diverge at the compiler layer. |

**Engine extension that would unlock the cleanest GPG-GWC bridge:** an opto-mechanical coupling layer (E-field ↔ displacement-field coupling via radiation pressure or piezoelectric / electrostrictive constitutive relations). This is queued in the GWC session checklist as L1 (cavity-optomechanics lit pass, Aspelmeyer-Kippenberg-Marquardt 2014 framework). **L1 is the gate for any genuine phononic primitive in GPG.** L1.1 (this doc) cannot deliver that without L1's lit-pass first; L1.1 surfaced the gap, did not close it.

### Paradigm-bridge integrity check

Per `[[project_harmonic_compute_paradigm_clean_room]]`, GWC enforces **harmonic-compute clean-room**: do not import gate-compute language, do not use binary viability tiers, do not model coupling as gate-equivalent. Did GPG import gate-compute framing that would conflict?

**Honest read of GPG docs:** GPG does NOT import gate-compute language. The mechanism vocabulary is "antenna," "transport," "trap," "modulator," "capacitor," "amplifier," "switchable coupling node" — these are *circuit-element* terms (continuous-signal RF / power-electronics tradition), not gate terms. M002's framing as "switchable coupling node, μs-class" (`mechanism_inventory.txt:53`) is the closest to a gate framing, but the discipline note in the same entry (`mechanism_inventory.txt:55-58`) explicitly defers commitment until the role is empirically pinned. **No paradigm collision detected; GPG's vocabulary is paradigm-compatible with GWC's clean-room.**

One soft import to flag: M001's "absorber geometry, not just material bandgap" framing (`mechanism_inventory.txt:21`) implicitly compares to silicon-PV's bandgap-based selection. This is fine for the comparative-analysis section but should not propagate into GPG's primary characterization protocols (because it would silently import the PV efficiency metric — Shockley-Queisser — as the success criterion, which is a single-channel-extraction frame that may not fit a fingerprint-compute substrate). **Soft flag; no rule violation; mention in audit.**

### Empirical predictions across projects

Per the L1.1 instruction to surface "where empirical results in one project predict failure in the other":

| GWC empirical result | GPG mechanism it predicts about | Prediction |
|---|---|---|
| Aperture coupling FALSIFIED at -41 dB (Test O, O2 — `CANONICAL_STATE.md:51-52`) | M002 / M006 / M007 cluster-coupling assumption | M002's plasma-glass cluster couples via shared-wall radiation cascade (Option B), not via apertures. **Constraint, not failure** — M002 design must use shared-wall, not aperture geometry. Already noted by GPG (`RELATED_RESEARCH.md:25`). |
| Toroid / WGM / closed-loop curved cavities EXCLUDED from GWC primitive scope (standing architectural rule, `CANONICAL_STATE.md:104-106`) | M007 dual counter-rotating torus | **Failure prediction:** M007 cannot inherit GWC primitive status. GPG must pursue it on plasma physics alone or accept that its compute role (if any) is non-GWC. |
| Linear Maxwell engine + amplitude-as-gain (Test B3, `CANONICAL_STATE.md:35`) | M003b super-resonance amplification beyond input | **Failure prediction:** M003b cannot be demonstrated on the GWC substrate. Either GPG develops a nonlinear engine extension OR M003b is not testable in this thread. |
| Fixed-point trap memory primitive ORPHANED 2026-05-14 (bicone DC-collapse retracted as `\|E\|` artifact, sweep of all 682 JJ configs = 100 % uncoupled-null per `CANONICAL_STATE.md:61`) | M005d cumulative-photon coupling cavity (OEC-equivalent) | **Constraint:** any "accumulate-and-release" candidate primitive proposed for GPG should be checked against the same artifact failure mode (DC-collapse under `\|E\|` magnitude probe). The E_z phase-preserving probe should be used from day one; do not repeat the artifact. |
| Cycle-attractor memory primitive FALSIFIED at noise control 2026-05-14 (`CANONICAL_STATE.md:62`) | M003a's "vibronic-coupling-sustained transport coherence" intuition | **Soft flag:** the GWC test design that falsified cycle-attractor (greedy chain detector against shuffled-noise null) is exactly the right baseline for any future GPG test that proposes vibronic-supported coherence as a multi-cycle pattern. Use the same noise-control discipline. |
| Drive-frequency-as-band-selector FAILS at cell layer (Test U, `CANONICAL_STATE.md:53`) | M009 phi-closure under frequency mixing | **Failure prediction at cell layer:** drive-frequency-ratio biasing of dim_context band fails for bicone + 120cell. M009 may still hold at cluster layer (open). GPG's super-resonance pulse-train design should not assume cell-layer band-selection works. |
| GPG's M005a (cipher-archetype overlay on PSII) | GWC primitives table | **Forward prediction:** if M005a passes (any archetype matches PSII pigment positions above random baseline), the matched archetype's GWC NMF mixture is the candidate antenna design spec. **Concrete cross-project deliverable opportunity:** GWC could host the design-spec generation step for M005a's downstream (post-test) work. |

### Compiler / NMF basis: shared or divergent?

The 7-NMF basis was empirically derived on EM-cavity fingerprints. Three possibilities for GPG:

1. **Same basis works** (GPG mechanisms decompose into same 7 ops at different mixtures). This is the paradigm-bridge optimum. **Untested.**
2. **Same basis with extensions** (need extra ops for plasma density structure, vibrational-mode coupling, etc.). Possible.
3. **Different basis** (re-running NMF on phononic / opto-mechanical fingerprints yields a structurally different decomposition). Possible.

This is unresolved and *must* be empirical. The clean test would be: as soon as any GPG mechanism produces a fingerprint dataset (e.g., M005a if it goes beyond geometric overlay into actual EM simulation of the matched archetype), re-fit NMF and compare. **Action item queued, not blocking.**

---

## Finding

### Paradigm-bridge table (core deliverable per L1.1)

See §"Phononic-primitive ↔ GWC NMF op table" above. Summary: **2 HIGH-confidence mappings** (M001, M005a both into CONCENTRATE + TRIANGULATE/FRUSTRATE), **3 MED-confidence mappings** (M005c, M005e, M006 partial), **3 LOW-confidence mappings** (M002 lives at K-nacci layer not NMF, M003a needs phonon co-simulation, M010 speculative pending DNA-pitch test), **5 NONE mappings** (M007 toroid-excluded, M003b nonlinear-only, M004 off-substrate, M008 synthesis-not-compute, M009 drive-schedule-not-fingerprint).

The single cleanest cross-project deliverable available **today** is the M005a → GWC primitives bridge: GPG runs the cipher-archetype overlay on PSII; if any archetype matches, GWC's existing 7-vector mixture for that archetype is automatically the candidate antenna design spec. No new infrastructure required on either side; only the test result.

### Engine-sharing surface

Cavity-geometry layer (build, faces, vertices, registry) is **fully shareable**. Update-loop scaffolding and probe API are **shareable as templates**. Material grids, drive coupling, fingerprint dictionary, and 7-NMF basis are **not shareable** without empirical validation. **Net: ~30% engine reuse if a phononic FDTD ever stands up; ~70% needs re-implementation.**

### Honest assessment of the L1.1 task as framed

The task assumed an existing phononic project with phononic primitives. The actual project is concept-stage, photonic-focused, and contains zero phononic primitives. **The cross-walk that L1.1 requested is partially malformed against the source data.** What this doc delivered:

- Honest accounting of GPG's actual scope (photonic / plasma / photosynthesis, not phononic).
- Paradigm-bridge table for the mechanisms that *do* exist, with HONEST NONE entries where the bridge is structurally impossible.
- Engine-sharing analysis with the genuine sharable layers identified and the genuine divergent layers flagged.
- Cross-project failure predictions: 4 GWC results that constrain GPG mechanisms; 1 GPG mechanism (M005a) with a forward design-spec deliverable to GWC.
- Architectural-rule violations: 1 hard collision (M007 toroid is excluded). 0 paradigm-language violations (GPG does not import gate-compute framing).

### Honest negatives surfaced

1. **The project name is misleading.** "Geometric Phononic Generation" does not, in current form, contain phononic content. The deliverables are photonic and biological. **Recommend: rename or commission L1 (cavity-optomechanics lit pass) followed by a phononic-mechanism inventory pass to bring the name and content into alignment.**
2. **No phononic primitive exists to validate, falsify, or compose.** L1.1 cannot complete its original cross-walk; only a content-corrected cross-walk is possible.
3. **M003b (super-resonance amplification beyond input) is structurally incompatible with the GWC substrate.** GWC's amplitude-invariance (Test B3) directly forbids it. GPG can pursue M003b on its own physics framing (with a conservation-physics doc that has not yet been drafted), but it cannot be tested with shared engine infrastructure.
4. **M007 (dual torus) is excluded from GWC primitive scope by the standing architectural rule.** This is a hard collision; do not paper over.
5. **The 7-NMF basis is EM-derived and may not generalize to phononic fingerprints.** Until a phononic NMF is run, the basis-sharing claim is unproven. Treat it as an open empirical question, not an inherited fact.
6. **Casimir (M004) sits entirely outside both projects' substrates.** It is biology-independent AND GWC-substrate-independent. It should probably be split out into its own thread (or merged into a dedicated vacuum-energy harvesting project) rather than carried in a project that bridges biology + EM compute.

---

## Impact on approach

### Concrete changes to GWC project state

1. **Add to `GWC/RELATED_RESEARCH.md`** a row pointing to GPG (currently absent — verified by grep on 2026-05-14). Use the row format already in place. Note specifically the M001 / M005a candidate consumer relationship and the toroid-architectural-rule collision with M007.
2. **Add to `GWC/CANONICAL_STATE.md` "What's open"** a pointer to GPG's M005a as a near-term cross-project test that could land a forward design-spec deliverable, no new GWC infrastructure required.
3. **Append `28_phononic_gwc_bridge_2026-05-14.md` as a `Used in:`** for any GWC bibliography slugs cited (per the protocol). External slugs added are minimal — see §To add to BIBLIOGRAPHY.md below.
4. **Optionally: file a `decisions/` ADR** noting that the GWC ↔ GPG bridge today is mostly conceptual (no shared FDTD pipeline exists; cavity geometry layer is shareable but not yet shared in code).

### Concrete changes recommended to GPG project state (do NOT execute from this doc; flag for GPG owner)

1. **Resolve the phononic-name-vs-photonic-content gap.** Either (a) rename project to `geometric_photonic_generation` to match content and queue phononic work as a sibling project gated on L1; or (b) keep the name and immediately commission the L1 cavity-optomechanics lit pass plus a phononic-mechanism inventory expansion. Recommended: (a), because the photonic content is the load-bearing work and is good standalone; rename is cheaper than waiting on phononic content to be invented.
2. **M007 (dual torus) needs a status update in `mechanism_inventory.txt`.** Note GWC's standing architectural rule (`CANONICAL_STATE.md:104-106`); decide whether GPG continues to pursue M007 on its own substrate (plasma physics only, no GWC primitive inheritance) or de-prioritises it.
3. **M003b should be flagged in `spitball_ideation.txt`** with the GWC substrate-incompatibility note. If M003b is to be pursued, the conservation-physics doc + a non-GWC simulation pathway must be specified. Do not assume GWC can carry the test.
4. **M005a pre-registration template (`tests/unaudited/01_cipher_psii_overlay.md` per `SESSION_STATE.md:13`) should explicitly cite the matched-archetype's GWC 7-vector mixture as the downstream deliverable** if the test passes. This makes the cross-project bridge contractual rather than implicit.
5. **The 7-NMF basis-portability question** should be a known-open in GPG's CANONICAL_STATE. If GPG ever produces a fingerprint dataset, an early NMF re-fit is the cleanest first comparison.

### What this doc does NOT change

- Cell-layer GWC primitive validation (unchanged).
- Cluster-layer gating on coupled-mode theory analytical work (unchanged; CMT v2 thread unchanged).
- E_z phase-preserving probe blocking 3 sibling threads (unchanged; this doc adds a 4th potential beneficiary if any GPG mechanism ever requires phase information).
- Patent strategy (unchanged at GWC layer; no GPG mechanism is mature enough to seed a new claim).
- The standing architectural rule on closed-loop curved cavities (unchanged; M007 collision documented but rule is not weakened).

---

## Active pursuit

- **A28.1** (DIRECT, ~10 min): add GPG row to `GWC/RELATED_RESEARCH.md` per §Impact item 1.
- **A28.2** (DIRECT, ~5 min): add GPG M005a pointer to `GWC/CANONICAL_STATE.md` "What's open" cross-project section.
- **A28.3** (HOLD, gates on user direction at GPG-project level): rename / scope-correct GPG per §Impact-to-GPG item 1. Not in this doc's scope to execute.
- **A28.4** (QUEUED-NEXT, AGENT, ~60 min if GPG owner agrees): if GPG keeps the phononic name, dispatch L1 cavity-optomechanics lit pass (Aspelmeyer-Kippenberg-Marquardt 2014 framework) — this is the gate for any honest phononic primitive in GPG. Already in session-checklist as L1.
- **A28.5** (HOLD, gates on M005a test result): if M005a passes for any cipher archetype, generate the 7-vector design-spec for the matched archetype as the GWC-side deliverable. Single-page artifact; ~30 min when triggered.
- **A28.6** (HOLD, gates on first GPG fingerprint dataset): re-fit NMF on the GPG fingerprint data and compare to the GWC 7-basis. Deliverable: basis-portability verdict (same / extended / different). Empirical.

---

## Documentation links

- `[[project_session_checklist_2026-05-14]]` — defines L1.1
- `[[project_harmonic_compute_paradigm_clean_room]]` — paradigm rule applied
- `[[project_layer2_cmt_methodology]]` — sibling thread on cluster-layer; the M002 plasma-glass cluster mechanism would land here if it ever validates
- `[[project_directional_channel_memory_pivot]]` — direct intersection with GPG's M005e kinetic-trap framing
- `[[project_completion_latch_primitive]]` — sibling memory-primitive class; no direct GPG hook but shares the E_z probe gate
- `[[project_paradigm_advantages_to_formalize]]` — includes the photon-tunneling-as-paradigm-element entry which GPG has no equivalent of yet
- `[[feedback_intellectual_honesty_first]]` — the discipline that requires this doc's "honest negatives" section
- `[[feedback_findings_documentation_protocol]]` — the discipline that produced this doc's structure
- `[[feedback_verify_summary_stats_against_raw]]` — relevant to the basis-portability open question
- `27_non_gate_logic_compute_paradigms_2026-05-14.md` — sibling lit pass; provides the paradigm-class context for "fingerprint compute" framing
- `26_photon_tunneling_as_compute_primitive_2026-05-14.md` — sibling; relevant if M002 plasma-glass coupling ever uses tunneling as primitive
- `19_lit_review_directional_channel_memory_2026-05-14.md` and `20_lit_review_completion_latch_2026-05-14.md` — sibling primitive-class lit passes; M005e ties to 19
- GPG: `README.md`, `CANONICAL_STATE.md`, `SESSION_STATE.md`, `concept.txt`, `mechanism_inventory.txt`, `spitball_ideation.txt`, `architecture/01_concept.md`, `physics/photosynthesis_pathway_delta.md`, `physics/photosynthesis_comparative_analysis.md`, `RELATED_RESEARCH.md`, `GLOSSARY.md`, `changelog.md`, `tests/INDEX.md`, `mechanisms/README.md`
- GWC: `CANONICAL_STATE.md`, `physics/seven_expressions_basis.md`, `primitives/validated.md`, `PROGRAMMING_SURFACE.md`, `RELATED_RESEARCH.md`
- Engine: `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py` (header + CONTRACT)

---

## Sources

Internal (read in full or in the relevant sections):
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/README.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/CANONICAL_STATE.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/SESSION_STATE.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/concept.txt`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/mechanism_inventory.txt`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/spitball_ideation.txt`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/architecture/01_concept.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/physics/photosynthesis_pathway_delta.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/physics/photosynthesis_comparative_analysis.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/GLOSSARY.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/RELATED_RESEARCH.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/changelog.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/tests/INDEX.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_phononic_generation/mechanisms/README.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/CANONICAL_STATE.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/physics/seven_expressions_basis.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/primitives/validated.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/PROGRAMMING_SURFACE.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/RELATED_RESEARCH.md`
- `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/tests/lookup_findings/27_non_gate_logic_compute_paradigms_2026-05-14.md`
- `/root/tpu_resim_2026_05_09/tpu_resim_engine_v2.py` (header + CONTRACT block)
- `/root/.claude/projects/-root/memory/project_session_checklist_2026-05-14.md`
- `/root/.claude/projects/-root/memory/project_harmonic_compute_paradigm_clean_room.md` (referenced via memory index)
- `/root/.claude/projects/-root/memory/project_layer2_cmt_methodology.md` (referenced via memory index)
- `/root/.claude/projects/-root/memory/project_directional_channel_memory_pivot.md` (referenced via memory index)

External (to add to BIBLIOGRAPHY.md):
- `[ref:umena-2011-psii]` — primary citation for the PSII PDB structure that M005a uses (already in GPG `pathway_delta.md` Section M; not yet slugged in GWC bibliography because GWC has not previously cited it)
- `[ref:aspelmeyer-kippenberg-marquardt-2014]` — gate citation for cavity-optomechanics; flagged as the L1 lit pass anchor
- `[ref:engel-2007]` — already in GWC bibliography (cited via 19/20 docs); add `28_*.md` to its `Used in:` line
- `[ref:panitchayangkoon-2010]` — room-temperature exciton coherence at 277 K; the M003a citation (not yet slugged in GWC; new external)
- `[ref:romero-2014-vibronic]` — vibronic coupling sustaining LHCII coherence; the M003a / M005b mechanism citation (not yet slugged in GWC; new external)

## To add to BIBLIOGRAPHY.md

5 new external slugs (3 in journal-papers section, 2 in journal-papers section). 1 `Used in:` append for an existing slug. See bibliography append batch below.

---

**Summary for caller (≤300 words):**

The L1.1 task assumed an existing phononic project with primitives to cross-walk. The actual `geometric_phononic_generation` project (kickoff 2026-05-13) is concept-stage and contains **zero phononic content** — its 10 mechanisms are photonic, plasma, and photosynthesis-related, with the word "phonon" appearing only as the bath that sustains photonic coherence. This name-vs-content gap is the most important finding and is flagged for GPG-owner resolution.

A content-corrected cross-walk was completed for GPG's actual mechanisms. **Two HIGH-confidence bridges:** M001 (shape-driven photon capture) and M005a (cipher-archetype-PSII overlay) both inherit GWC's validated cell-layer primitives directly and map cleanly onto CONCENTRATE + TRIANGULATE/FRUSTRATE in the 7-NMF basis. **One concrete cross-project deliverable available now:** if M005a passes, GWC's existing 7-vector mixture for the matched archetype is the antenna design spec, no new infrastructure on either side.

**Five HONEST NONE entries:** M007 (dual torus) collides with GWC's standing architectural rule excluding closed-loop curved cavities. M003b (super-resonance amplification beyond input) is structurally incompatible with GWC's linear-Maxwell engine + amplitude-invariance result. M004 (Casimir) is off-substrate. M008 (plasma synthesis) is not compute. M009 (phi-closure) lives at drive-schedule layer, not fingerprint.

**Engine sharing:** ~30% reuse possible (cavity-geometry layer + grid scaffolding + probe API templates). 70% requires re-implementation. The genuine GPG-GWC engine bridge (opto-mechanical coupling) requires the L1 cavity-optomechanics lit pass — not done; gated on user.

**Paradigm-language audit:** GPG does NOT import gate-compute framing. Clean-room compatible.

**Urgent issues:** (1) name-vs-content gap on GPG. (2) M007 toroid hard collision with GWC architectural rule. (3) M003b cannot be tested on GWC substrate. (4) The 7-NMF basis portability to phononic fingerprints is unproven and should not be assumed.
