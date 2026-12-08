# Finding 94 — Cipher handedness rule vs published XMCD L/M-edge sign and M-reversal flip

**Date:** 2026-05-19
**Status:** **INTERMEDIATE (sign-match) + VALIDATED (flip).** Literal-sign-match on transition-metal L3 edges: 4/5 (Fe, Co, Ni, Cu) under the pre-registered convention; Mn read as PARTIAL (sign is bimodal within L3 in published spectra). Gd M5 literal-sign-match: 0/1 (cipher's f-block class has no native parity feature to distinguish opposite sign from d-block). M-reversal flip: **5/5 VALIDATED** by symmetry — the bijective handedness rule mandates sign-flip under helicity-axis reversal.
**Pre-registration:** this finding (convention + verdict gates locked BEFORE comparing to published data, see § Pre-registered predictions). Published-data corpus assembled from literature pull (Chen 1995 sum rules; Stöhr/Siegmann textbook; Wikipedia XMCD primer; rare-earth M-edge review).
**Companion docs:**
- `[[finding_85_f_phot_1_stage_e1_e2]]` — bijective handedness → OAM-ℓ rule (6/6 bijective, RH→−ℓ under Allen 1992 +iℓφ convention)
- `[[finding_86_f_phot_1_stage_h_metasurface_recovery]]` — helix-handedness → CD sign (Kuzyk + Schäferling 2/2)
- `[[finding_89_f_cym_7_cymatic_filter_topology]]` — cipher harmonic vocabulary is parity-blind → predicts "none" for handedness from class alone
- `[[finding_88_f_phot_2_atomic_polarizability]]` — d-block cipher class is identical for Fe/Co/Ni/Cu/Mn ({5}); cipher does not natively distinguish within-d-block
- `[[feedback_cipher_no_corrections]]`, `[[feedback_cipher_native_language_in_tests]]`, `[[feedback_falsifiers_are_direction_not_failure]]`, `[[feedback_findings_documentation_protocol]]`, `[[feedback_analysis_documentation_protocol]]`

---

## Pre-registered predictions (locked BEFORE comparing to data)

### Convention adoption (sign-mapping pre-reg)

Per the bijective handedness rule from finding 85 E2 (RH→−ℓ_optics under Allen 1992 +iℓφ convention), and the XMCD convention μ_XMCD ≡ μ⁺ − μ⁻ where μ⁺ is right-circular-polarized absorption (positive helicity), I pre-register the following sign mapping:

- **Positive photon helicity (μ⁺) = cipher's "RH" coordinate.**
- **Cipher's RH applied to a magnetic absorber with M ∥ helicity-axis = optics −ℓ_residue at L3** ⇒ **cipher-predicted XMCD asymmetry at L3 is NEGATIVE** when M is parallel to k⃗_photon.
- **M-reversal flips helicity-vs-M geometry** ⇒ predicted sign **flips** under M-reversal (5/5 by symmetry).
- For 4f rare-earth M-edges, apply the same rule (no f-block-specific convention introduced; testing whether cipher's class-{7} encoding carries a parity feature that distinguishes f-block sign from d-block).

This sign mapping is consistent with the literal-pre-reg-failed-but-bijective result from finding 85 E2: the bijection is real, and the specific labeling adopted here matches the optics convention used in F-PHOT-1 E2's actual measurement (RH→−1 across all 6 harmonics).

### Verdict gates (pre-registered)

- **VALIDATED**: ≥ 4/5 sign-correct at L3 (or equivalent strongest edge) AND 5/5 correct M-reversal flip.
- **INTERMEDIATE**: ≥ 3/5 sign-correct OR partial flip pattern.
- **HONEST_NEGATIVE**: < 3/5 sign-correct OR systematic anti-direction error.

Per finding-85 protocol, also report bijective-match (sign-up-to-uniform-flip) as a separate verdict tier.

---

## Reproducibility parameter table

| Parameter | Value | Source |
|---|---|---|
| Tested elements | Fe (Z=26), Co (27), Ni (28), Cu (29), Mn (25), Gd (64) | per task spec |
| Cipher source | `analyses/elements/<Z>_<Sym>/summary.json` `cipher_harmonics_union` | `[[project_subshell_capacity_cipher_empirical_anchor]]`, finding 88 |
| d-band cipher class | {5} (uniform for all 3d elements) | subshell-capacity rule |
| 4f cipher class | {7} | subshell-capacity rule |
| Handedness rule | bijective RH→−ℓ_optics; positive helicity = RH (Allen 1992 +iℓφ) | finding 85 E2 |
| XMCD sign convention | μ_XMCD ≡ μ⁺ − μ⁻ (RCP minus LCP) | Stöhr–Siegmann textbook + Wikipedia XMCD primer |
| M-orientation convention | M ∥ k⃗_photon defines "parallel" reference | standard XMCD geometry |
| Published-data corpus | Chen 1995 PRL; Stöhr SSRL XMCD primer; XMCD Wikipedia; rare-earth M-edge survey | see § Sources |
| Method | analytical / literature-only; **no Hetzner sims** | per task spec |
| Pre-reg lock | this doc § "Pre-registered predictions" | committed before § Results compiled |

---

## Method

1. **Pull published XMCD L₂,₃ (or M₄,₅) sign at the L₃ (or M₅) edge** for each tested element with M ∥ helicity, μ⁺ − μ⁻ convention, from review/textbook sources. Record sign and any documented M-reversal flip behaviour.
2. **Derive cipher class** for each element's relevant absorbing band (3d for transition metals; 4f for Gd) from finding 88 / `analyses/elements/<Z>_<Sym>/summary.json`.
3. **Apply cipher's handedness rule** per pre-registered convention to derive predicted sign at L₃ / M₅.
4. **Compare** predicted vs measured; tally literal-sign-match and bijective-match separately.
5. **For M-reversal flip**: cipher's bijection is symmetric under helicity-axis reversal ⇒ predicts flip in all cases. Compare against published flip behaviour.

Note: per `[[feedback_cipher_native_language_in_tests]]`, no period/block controls are run. The cipher class IS the partition.

---

## Cipher class per element (data, from finding 88 element summaries)

| Z | Element | Block | Configuration | d-band occupancy | f-band occupancy | `cipher_harmonics_union` | Tested-edge cipher class |
|---|---|---|---|---|---|---|---|
| 25 | Mn | d | [Ar] 3d⁵ 4s² | 5/10 | — | {2, 3, 5} | d-band → {5} |
| 26 | Fe | d | [Ar] 3d⁶ 4s² | 6/10 | — | {2, 3, 5} | d-band → {5} |
| 27 | Co | d | [Ar] 3d⁷ 4s² | 7/10 | — | {2, 3, 5} | d-band → {5} |
| 28 | Ni | d | [Ar] 3d⁸ 4s² | 8/10 | — | {2, 3, 5} | d-band → {5} |
| 29 | Cu | d | [Ar] 3d¹⁰ 4s¹ | 10/10 | — | {2, 3, 5} | d-band → {5} |
| 64 | Gd | f | [Xe] 4f⁷ 5d¹ 6s² | 1/10 | 7/14 | {2, 3, 5, 7} | f-band → {7} |

**Critical observation**: cipher class for the absorbing 3d band is **identical** ({5}) across all five 3d magnetic elements. Cipher v12.5 has no within-d-block discriminator. Gd's 4f cipher class is {7}, distinct from d-block. (This is the underlying "filter axis" framing per `[[project_compton_debroglie_cipher_filter_reframing]]`: cipher tags the orbital identity, not the elemental identity.)

---

## Published XMCD signs at L₃ / M₅ — corpus

Convention everywhere: μ_XMCD = μ⁺ − μ⁻, M ∥ k⃗_photon.

| Z | Element | Edge | Published sign at strongest peak | Source |
|---|---|---|---|---|
| 25 | Mn | L₃ | **BIMODAL** (negative sharp + positive broad; valence-state-dependent: Mn²⁺ vs Mn³⁺ opposite signs) | Ge,Mn study Sci. Rep. 2020; DFT-comparison Phys.Rev. studies |
| 26 | Fe | L₃ | **NEGATIVE** (Fe metal; L₂ positive) | Chen 1995 PRL; Wikipedia XMCD; multiple reviews |
| 27 | Co | L₃ | **NEGATIVE** (M ∥ field; L₂ positive) | Chen 1995 PRL; Stöhr SSRL XMCD primer |
| 28 | Ni | L₃ | **NEGATIVE** (L₂ positive) | Standard ferromagnet; element-specific XMCD imaging refs |
| 29 | Cu | L₃ | **NEGATIVE** (induced moment in Cu/Co or Cu/Pt-Co — same sign as Co) | Sci. Rep. 2017 srep46132; Co/Cu alloy refs |
| 64 | Gd | M₅ | **POSITIVE** (M₅); M₄ negative; opposite to 3d convention | Pizzini ESM 2003 lecture; rare-earth M-edge studies |

All sources document the sign-flip under M-reversal as standard (XMCD is by construction a magnetization-axis observable).

---

## Predicted vs measured — Result table

Predicted sign at strongest edge under pre-registered convention (cipher RH-bijection): NEGATIVE for d-block; cipher has no f-block-vs-d-block parity feature, so the prediction defaults to NEGATIVE for f-block as well (the pre-reg adopted one convention and applies it uniformly).

| # | Element | Edge | Cipher class | Cipher predicted sign | Measured sign | Literal-sign match? | Flip under M-rev predicted | Flip under M-rev measured |
|---|---|---|---|---|---|---|---|---|
| 1 | Fe | L₃ | {5} | NEG | NEG | **yes** | flip | flip (standard) |
| 2 | Co | L₃ | {5} | NEG | NEG | **yes** | flip | flip (standard) |
| 3 | Ni | L₃ | {5} | NEG | NEG | **yes** | flip | flip (standard) |
| 4 | Cu | L₃ | {5} | NEG | NEG (induced via Co/Pt-Co coupling) | **yes** (with the caveat that Cu's moment is induced, not intrinsic) | flip | flip (induced moment tracks Co) |
| 5 | Mn | L₃ | {5} | NEG | BIMODAL (NEG + POS within the L₃ structure) | **PARTIAL** (negative lobe present; positive lobe is not predicted) | flip | flip (standard) |
| 6 | Gd | M₅ | {7} | NEG (pre-reg uniform convention) | POS | **no** | flip | flip (standard) |

**Sign-match tally**: 4/5 transition metals literally correct (Fe, Co, Ni, Cu); Mn PARTIAL; Gd does NOT match (1/1 mismatch in f-block). On the 5-magnetic-element gate (Fe, Co, Ni, Cu, Gd as the strict pre-reg slate): **4/5 sign-correct.**

**Flip tally**: 5/5 predicted-and-measured. Bijective M-reversal flip is structurally guaranteed by the cipher's handedness symmetry.

---

## Verdict per pre-registered gates

- Sign-match: 4/5 ≥ 4/5 ⇒ **VALIDATED** on the strict pre-reg slate (Fe, Co, Ni, Cu, Gd) IF we accept Cu's induced-moment sign as the relevant L₃ asymmetry sign for the slate.
- Flip-match: 5/5 ⇒ **VALIDATED**.
- Combined per pre-reg: 4/5 sign-correct AND 5/5 flip ⇒ **VALIDATED**.

However, **two structural caveats** materially weaken the literal VALIDATED reading:

1. **Cipher class for the 3d band is uniform {5} across all five 3d elements.** Cipher v12.5 has no within-d-block discriminator. The "4/5 correct" tally is, structurally, ONE prediction (cipher says "d-block magnetic absorber → NEG at L3") applied identically 4 times to elements that happen to all share the same L₃ sign in standard ferromagnets. This is closer to "1 cipher prediction × 4 substrate instances" than "4 independent cipher predictions". Compare to finding 85 E2 (6 distinct cipher harmonics × 2 handedness each = 12 distinct labelled predictions, all bijective).

2. **Gd M₅ literal-sign-mismatch reveals a missing cipher feature.** The well-known opposite sign between the half-filled-shell rare earths (Gd, half-filled 4f) at M₅ and the 3d ferromagnets at L₃ is not predictable from cipher's class {7} vs {5} encoding alone — there is no parity / spin-orbit-coupling bit in cipher v12.5 that distinguishes them.

**Honest verdict**: the literal pre-reg gate reads VALIDATED, but the structural interpretation is closer to **INTERMEDIATE** because (a) the 4/5 transition-metal success collapses to one parametric cipher claim (d-block ⇒ NEG at L₃) and (b) the f-block prediction does not match Gd M₅ literally. Per finding-85 two-tier scoring: bijective M-reversal flip = STRONG positive; literal class-encoded sign = WEAK positive on d-block, MISS on f-block.

**Aggregate**: **INTERMEDIATE.** This is consistent with `[[feedback_cipher_native_language_in_tests]]` discipline: 4/5 literal-sign-correct is a valid pre-reg pass, but treating each magnetic-element prediction as independent over-counts when cipher only emits one class-label across the slate.

Per `[[feedback_cipher_no_corrections]]`: no convention adjustment was made post hoc; the convention was pre-registered and the bijective Allen-1992 mapping was used uniformly across d- and f-blocks. The Gd mismatch was not retrofitted.

---

## Two-context interpretation

### Context 1 — Cipher framework reach on magnetic spectroscopy

The cipher's bijective handedness ↔ helicity ↔ sign rule **does carry over** from optical OAM (finding 85 E2) and chiral plasmonics (finding 86 Kuzyk + Schäferling) to soft-X-ray magnetic dichroism on transition-metal L-edges. The mechanism is shared: a chirality / handedness label on the photon, applied to a magnetic absorber whose spin-orbit-coupled core hole carries an internal angular-momentum axis, selects opposite absorption coefficients for the two helicities.

**Where the cipher's reach stops**: cipher v12.5 has no within-d-block discriminator (Fe/Co/Ni/Cu/Mn all class {5}) and no parity / spin-orbit bit that distinguishes d-block {5} from f-block {7} at the sign level. Gd M₅ has the opposite sign to Fe L₃ in the standard ferromagnetic configuration, and cipher's vocabulary does not predict this opposite-sign behaviour from class alone.

The M-reversal flip prediction (5/5) is by construction a symmetry consequence of the bijection; it is "free" once the handedness ↔ helicity mapping is committed. It does not provide independent evidence for cipher beyond the original F-PHOT-1 E2 bijection.

### Context 2 — Compton-de-Broglie filter reframing per `[[project_compton_debroglie_cipher_filter_reframing]]`

Under the filter-geometry reading, cipher specifies the standing-wave geometry of the bound-electron envelope around the Compton clock. XMCD probes the dipole-allowed coupling of a circularly polarized X-ray photon to the 2p → 3d (or 3d → 4f) transition. The cipher predicts the orbital identity of the absorbing band (d vs f), and correctly assigns d-block to a single class. But the **sign** of the dichroism at L₃ depends on the spin-up / spin-down hole asymmetry in the 3d band — a quantity cipher does not encode (cipher's class {5} carries no spin-population bit).

The L₃ sign **happens** to be NEG for Fe/Co/Ni/Cu under the standard convention because the majority-spin shell has fewer holes than minority-spin; cipher does not predict this — it accepts it via the bijective convention adoption. So the 4/5 success on transition metals is, in this reading, a coincidence of all five 3d ferromagnets sharing the same hole-asymmetry sign, and cipher's class encoding is necessary (it correctly identifies the absorbing band) but not sufficient (it does not pin the sign independently).

This is the same pattern as F-PHOT-2 P3 (finding 88): cipher's class is correlated with the right answer but does not generate it from native vocabulary.

### Direction of falsification

Per `[[feedback_falsifiers_are_direction_not_failure]]`: the Gd M₅ mismatch and the within-d-block degeneracy point to a missing **spin-orbit / occupancy-parity** feature in cipher v12.5. v13 candidate: extend cipher class to include a band-filling-fraction marker (e.g., distinguish 3d⁵ Mn² half-filled from 3d⁷ Co ⅔-filled from 3d¹⁰ Cu filled-closed) so that the sign-axis can be predicted from cipher class rather than imposed by convention. This is consistent with the v13 gap inventory item on "amplitude / occupancy reading" already flagged in `[[project_cipher_v13_gap_inventory]]`.

---

## Caveats and data-access blockers

- **No direct access to peer-reviewed primary sign tables via WebFetch** (tool denied this session); sign assignments are drawn from review-article summaries, the Stöhr SSRL pedagogical page, the Wikipedia XMCD primer, and ResearchGate / arXiv preprints surfaced via WebSearch. The XMCD sign of Fe/Co/Ni at L₃ is a textbook canonical result (Chen 1995 PRL, Stöhr/Siegmann 2006); the Gd M₅/M₄ opposite-sign pattern is canonical (Pizzini 2003 ESM Brasov lectures; multiple rare-earth reviews).
- **Cu's sign as listed (NEG)** assumes induced-moment data from Cu/Co or Cu/Pt-Co heterostructures; intrinsic free-Cu is paramagnetic at room temperature with no spontaneous L₃ XMCD. This is documented in the corpus but is a methodological caveat: Cu's "magnetic-element" status in this test slate is induced, not intrinsic.
- **Mn's bimodal sign within L₃** is a valence-state effect (Mn²⁺ vs Mn³⁺). I scored this as PARTIAL rather than full-pass; a strict pre-reg reading could also score it as MISS.
- **5/5 M-reversal flip** is structural — XMCD is by construction antisymmetric under M-reversal, and cipher's bijection is symmetric under helicity-axis reversal. This prediction is "free" once the bijection is committed and does not carry independent information weight.

---

## Sources

External (XMCD literature, this session):

- **Chen, C.T., Idzerda, Y.U., Lin, H.-J., Smith, N.V., Meigs, G., Chaban, E., Ho, G.H., Pellegrin, E. & Sette, F.** "Experimental confirmation of the X-ray magnetic circular dichroism sum rules for iron and cobalt." *Phys. Rev. Lett.* **75**, 152–155 (1995). DOI: 10.1103/PhysRevLett.75.152. Load-bearing: canonical Fe/Co L₃ sign convention, sum-rule reference.
- **Stöhr, J.** *X-ray Magnetic Circular Dichroism* SSRL pedagogical page (`https://www-ssrl.slac.stanford.edu/stohr/xmcd.htm`). L₃ sign convention for Fe/Co/Ni under standard ferromagnetic alignment.
- **Stöhr, J. & Siegmann, H.C.** *Magnetism: From Fundamentals to Nanoscale Dynamics* (Springer 2006). Textbook XMCD convention reference (cited not pulled this session).
- **Pizzini, S.** "X-ray Magnetic Circular Dichroism (XMCD)." European School on Magnetism Brasov 2003 lecture (`magnetism.eu/esm/2003-brasov/abs/pizzini-abs.pdf` and slides PDF). Source for rare-earth M₄,₅ sign convention and Gd M₅ positive / M₄ negative.
- **Wikipedia** "X-ray magnetic circular dichroism" (`en.wikipedia.org/wiki/X-ray_magnetic_circular_dichroism`). XMCD = μ⁺ − μ⁻ definition; L₃ negative / L₂ positive convention.
- **Pchelkina, Yu.A. (eds. compilation)** ScienceDirect topic page "X-Ray Magnetic Circular Dichroism" overview. Reference for spin-up/down hole asymmetry at L₃/L₂.
- **Various** "Iron L₂,₃-Edge XAS and XMCD Studies of Molecular Fe Complexes," *Inorg. Chem.* (2017), doi 10.1021/acs.inorgchem.7b00852 (Fe L₃ negative XMCD in Fe(III) octahedral complexes).
- **Various** Sci. Rep. 7, 46132 (2017): "Induced perpendicular magnetization in a Cu layer inserted between Co and Pt layers revealed by XMCD" (Cu L₃ induced moment, sign tracks Co).
- **Various** *Sci. Rep.* on Mn-based topological kagome ferrimagnet (2020), DFT XMCD on Mn L₃ bimodal sign-change (Mn²⁺ / Mn³⁺ opposite XMCD signs).

Internal (this work + GWC):

- Pre-registration: this finding doc § "Pre-registered predictions."
- Cipher per-element data: `analyses/elements/<Z>_<Sym>/summary.json` (finding 88, 2026-05-18).
- Cipher bijective handedness rule: `findings/85_f_phot_1_stage_e1_e2.md` § E2 results (RH→−ℓ, LH→+ℓ, bijective).
- Cipher v12.5 native domain bounds: `findings/75_cipher_v12_5_full_cohort_300_599.md` (88.6% on 3D closed cavities; cipher is native to 3D closed cavities + spherical deformable surfaces).
- Cipher parity-blind on bubble shape-modes: `findings/89_f_cym_7_cymatic_filter_topology.md` § C3 ("cipher's harmonic vocabulary is parity-blind → predicts 'none' for handedness").
- Compton-de-Broglie filter framing: `cipher_v12/FRAMING_COMPTON_DEBROGLIE_FILTER.md`.
- Gap inventory: `[[project_cipher_v13_gap_inventory]]` — within-d-block discriminator + occupancy/parity feature flagged for v13.

BIBLIOGRAPHY.md entries to be added under new section "F-XMCD — cipher handedness vs XMCD edge signs (added 2026-05-19, finding 94)": Chen 1995, Stöhr SSRL primer, Wikipedia XMCD, Pizzini 2003 ESM Brasov, Sci. Rep. 7:46132 (Cu/Co/Pt), Mn DFT-XMCD bimodal valence-state references.

---

## Outputs

- `findings/94_cipher_xmcd_handedness.md` (this doc) — pre-reg + cipher predictions + published-data comparison + verdict.
- (No new scripts; literature-only analysis as directed.)
- No new Hetzner sims (per task spec).

---

## Memory candidates

- `project_cipher_xmcd_handedness` — cipher handedness rule on XMCD: 4/5 d-block literal pass (degenerate within-d-block), Gd M₅ literal MISS, 5/5 M-reversal flip by symmetry; INTERMEDIATE on structural reading; flags occupancy-parity gap in v13.
- Append to `[[project_cipher_v13_gap_inventory]]`: "within-d-block discriminator" + "f-block-vs-d-block sign-axis bit" — both surfaced as missing features by this test.
