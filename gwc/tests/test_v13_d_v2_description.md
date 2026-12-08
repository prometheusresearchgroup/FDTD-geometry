---
name: v13-d-v2-hourglass-waist
description: "V13-D-V2: Phase-2 re-pass assessment of cipher v13 test V13-D (K/L hourglass-waist edge discontinuity). The original V13-D returned HONEST_NEG — the K-edge IS the largest mass-attenuation discontinuity but the prediction has no content beyond standard photoelectric physics, and the z(n,ℓ) depth-map is underived. Compass audit batch 6 flagged this LOW/exploratory and stated explicitly that bicone-bases-together (B2.2) is NOT a viable correction — the hourglass waist is BY DEFINITION the apex-together meeting plane; a bases-together bicone has no waist. This pre-registration is OUTCOME-AGNOSTIC and honest: it pre-registers the assessment of whether ANY cipher-native corrected configuration exists; if none does, the test reports HONEST_NEG with that diagnosis and does NOT force a rescue."
metadata:
  type: test_pre_registration
  status: PRE_REGISTERED
  test_id: V13-D-V2
  alt_id: F-V13-D-WAIST-BOUNDARY-ASSESSMENT
  reading_mode: "Axis 5 / mode #3 dual-overlay hourglass WAIST; B2.1 bicone apex-together; assessment of corrected-config viability"
  date: 2026-05-22
  cluster: Phase-2 (V13-series re-pass batch) — LOW / exploratory
  supersedes: none — NEW assessment; original V13-D locked verdict (HONEST_NEG) NOT modified
---

## 1. Scope and provenance

V13-D (`external_research/test_v13_d_hourglass_waist_kl_transition_2026-05-20.md`) tested cipher v13 Axis 5: the hourglass waist at z=H/2 of the dual-cone C_potential envelope was predicted to correspond to the K→L (n=1→n=2) atomic shell boundary, observable as a unique X-ray mass-attenuation discontinuity. Verdict: **HONEST_NEG**. The K-edge IS the largest discontinuity across the periodic table (10/11 K-valid elements), superficially confirming the prediction, but the construction-equality null check **FAILS** — the K-edge dominance is fully predicted by standard photoelectric absorption theory (Hubbell-Seltzer; Pratt-Tseng-Scofield) with zero cipher input. The cipher's hourglass-waist framing has no testable content independent of orthodox physics. V13-D §6 additionally identified that the cipher's **z(n,ℓ) depth-map is underived**: the render places higher-ℓ polygons at deeper z, but the actual mapping from (n,ℓ) to depth-coordinate z is unspecified, so "z=H/2 = K/L boundary" is a hand-wave, not a derivation.

Compass audit batch 6 (`compass_audit_batch6_2026-05-21.md` §2 V13-D row, §3, §4) flagged V13-D as **LOW / exploratory** and made two explicit determinations:

1. **Bicone-bases-together (B2.2) is NOT a correction.** The hourglass waist is BY DEFINITION the apex-together meeting plane (the waist IS where the two cones' apices meet). A bases-together bicone (B2.2) has two outward-pointing apices and **no waist at all**. Re-aiming V13-D to B2.2 tests a *different geometric claim* (two outward apices, not a central waist), and B2.2 is itself an untested catalog gap (G.3). So B2.2 is a flagged exploratory direction, NOT a corrected config that rescues the negative.
2. **The real blocker is the underived z(n,ℓ) depth-map (catalog gap G.10).** Until the depth-coordinate z(n,ℓ) is derived from cipher primitives, no waist-related atomic prediction is operational.

This is a **NEW V2 assessment (V13-D-V2)**. Per the task discipline ("assess honestly: if no cipher-native corrected config exists, report HONEST_NEG with that diagnosis; do NOT force a rescue"), this pre-registration is structured as an HONEST ASSESSMENT, not a rescue attempt. The original V13-D HONEST_NEG STANDS and is NOT modified.

## 2. The assessment question (LOCKED)

The single question this re-pass adjudicates: **does a cipher-native corrected configuration exist for V13-D's hourglass-waist atomic-boundary prediction, or is V13-D a genuine framework boundary?**

A corrected configuration would have to satisfy ALL of:
- (a) be cipher-native (derivable from cipher primitives: C_potential geometry, K-nacci-per-cycle, the dimensional trajectory — not a post-hoc layer);
- (b) supply a DERIVED z(n,ℓ) depth-map (catalog gap G.10), so that "waist at z=H/2" maps to a SPECIFIC atomic boundary by derivation, not by hand-wave;
- (c) produce a prediction with content INDEPENDENT of standard photoelectric absorption physics (so the construction-equality null can pass).

If no configuration satisfies (a)+(b)+(c), V13-D is a genuine boundary and the honest verdict is HONEST_NEG with that diagnosis.

## 3. Candidate configurations examined (LOCKED enumeration)

The assessment examines exactly the catalog-enumerated alternatives, BEFORE adjudication:

- **C1 — bicone bases-together (B2.2).** Per audit §3: a bases-together bicone has no waist. The waist observable cannot exist under B2.2. C1 fails requirement (a)/(b): it does not test the same geometric claim. REJECTED a priori as a *correction* (it is a different test).
- **C2 — apex-together bicone (B2.1) with a derived z(n,ℓ) map.** This is the original V13-D geometry. A genuine correction would supply the missing z(n,ℓ) derivation. The assessment checks: does cipher provide a derivation of z(n,ℓ)? Per catalog gap G.10 and V13-D §6.2, it does not — z(n=1) at the nucleus vs z(n=∞) at infinity are both "defensible, neither derived". C2 fails requirement (b).
- **C3 — reframe the waist as a non-atomic (cymatic / mesoscale) observable.** V13-D §6 Context-1 pivot direction 1 noted the hourglass waist "may have no atomic-scale observable; it might only manifest at cymatic / mesoscale substrate scales." This is a re-aim to a different observable class, NOT a correction of the atomic-boundary prediction. C3 does not rescue the atomic test.
- **C4 — sub-percent K-edge fine-structure residual vs Pratt-Tseng-Scofield.** V13-D §6 Context-2 flagged: any residual of the K-edge structure beyond the orthodox cross-section prediction would be cipher territory. But this requires high-precision atomic-physics computation beyond a re-pass's scope AND still has no DERIVED link to the hourglass waist. C4 is a future test, not an available corrected config.

## 4. Pre-registered assessment outcome (LOCKED)

**Pre-registered finding (outcome-agnostic, but the enumeration above forces it):** none of C1–C4 satisfies (a)+(b)+(c). C1 is geometrically a different claim (no waist under B2.2). C2 fails for lack of a derived z(n,ℓ) map. C3/C4 are re-aims to different observable classes, not corrections.

Therefore the pre-registered assessment outcome is: **V13-D has NO cipher-native corrected configuration available at this date. It is a genuine framework boundary, blocked on the underived z(n,ℓ) depth-map (catalog gap G.10).** The honest verdict is **HONEST_NEG** — confirming, not modifying, the original verdict, with the explicit diagnosis that the blocker is the underived depth-map and that bicone-bases-together is NOT a correction.

This pre-registration is locked outcome-agnostically: if, contrary to the enumeration, a configuration satisfying (a)+(b)+(c) were found during assessment, the verdict would change. The enumeration is the test.

## 5. LOCKED verdict criteria

- **HONEST_NEG (genuine boundary):** no C1–C4 (or other catalog-enumerated) configuration satisfies (a)+(b)+(c); V13-D is blocked on the z(n,ℓ) derivation. Diagnosis reported explicitly.
- **INTERMEDIATE:** a configuration is found that satisfies (a)+(b) but the construction-equality independence (c) is only partially met.
- **VALIDATED:** a configuration satisfying (a)+(b)+(c) is found AND, applied to the NIST mass-attenuation data, produces a waist-localized prediction with content beyond photoelectric physics.
- **ANTI_DIRECTION:** a derived z(n,ℓ) map places the waist at a boundary OTHER than K/L and the data confirms that other boundary.

## 6. Discipline anchors

`[Let the Data Speak]`, `[Take the Time to Get It Right]`, `[Test Description First]`, `[[feedback_cipher_no_corrections]]` (do NOT invent a z(n,ℓ) map post-hoc to rescue the test), `[[feedback_falsifiers_are_direction_not_failure]]` (HONEST_NEG-as-boundary is a direction-finder), `[[feedback_let_the_data_speak]]` (construction-equality discipline). Original V13-D locked verdict NOT modified. This re-pass is explicitly an HONEST ASSESSMENT, not a rescue — the task brief mandates reporting HONEST_NEG if no corrected config exists, and not forcing a rescue.

## 7. Data sources

- NIST X-Ray Mass Attenuation Coefficients (Hubbell & Seltzer 1996/2004): REUSED from `external_research/test_v13_d_hourglass_waist_kl_transition_2026-05-20.md` §2 — no new pull; the assessment is configuration-side, not data-side.
- Catalog gaps G.3 (bases-together untested) and G.10 (z(n,ℓ) underived): `cipher_v13/CIPHER_READING_CONFIGURATIONS_CATALOG_2026-05-21.md` Part G.
- `cipher_v13/V13_DIMENSIONAL_TRAJECTORY_SPEC.md` — Axis 5 pre-registration.
