# Near-Field Coupling — Formalization

**Status: FORMALIZED 2026-05-22.** The designated inter-cell coupling channel
for the GWC cluster layer. This file is the canonical statement; `CANONICAL_STATE.md`
and `architecture/02_cluster_layer.md` defer to it.

## Statement

**Near-field (reactive, evanescent / probe-mediated) coupling is the designated
inter-cell coupling channel for the GWC cluster layer.** Cells communicate and
share frequency through the reactive near field at their shared boundary, not
through far-field radiation across an aperture and not through evanescent
leakage across a machined conductor wall.

## Why — the empirical basis

Two independent lines of evidence, both from existing data:

1. **Coupling-power dominance (Test JJ leakage analysis, 2026-05-12).**
   Near-field topology measured ~1.2×10⁹ vs ~5×10⁵ for aperture/shared-wall —
   **~3000× stronger**, the strongest cluster-coupling signal in the entire
   test program. (`tests/test_jj_leakage_findings_2026-05-12.md`.)

2. **Boundary-localized coupling signal (JJ re-analysis, 2026-05-22).**
   The original `cos_joint_vs_r1` emergence metric — which bulk-averages over
   all vertices and the whole spectrum — sat at machine epsilon and produced a
   false "no cluster emergence" verdict. Re-analysis of the **same** JJ data
   with the pre-registered `boundary_vertex_leakage_score` (baseline-subtracted
   excess-power form) found, for the 50 near-field bicone-pair configs:
   - near-field excess leakage **~2700×** aperture/shared-wall (refines the
     ~3000× power estimate);
   - the leakage is **boundary-localized** — the partner-facing hemisphere
     carries **5.9×** more excess than the away-facing hemisphere
     (Wilcoxon p ≈ 1.9×10⁻⁶; 86% of configs; cell A's dominant leakage vertex
     is v2, its exact partner-facing equatorial vertex);
   - aperture and shared-wall show **no** boundary-localized signal — their
     tiny excess is FFT-windowing artifact on the z-apex vertices.

## What is established vs what is open

**ESTABLISHED:** near-field is the only topology in the JJ data with a real,
statistically significant, boundary-localized inter-cell **coupling channel**.
Aperture coupling is falsified (Test O/O2, −41 dB). Standard shared-wall
radiation cascade is analytically dead for machined Al walls (d/δ_s > 700) and
empirically weak under PEC walls.

**OPEN:** the signal so far is **linear direct leakage** — each cell's drive
appearing in the partner cavity. It is a coupling *channel*, not yet a
demonstration of **collective compute emergence** (cross-cell joint modes that
are absent from the single-cell spectra). The JJ data showed zero
intermodulation (pure linear Maxwell engine). Promotion of near-field from
*"designated coupling channel"* to *"validated cluster mechanism"* is gated on:
- (a) ✅ the boundary-vertex re-analysis — **done, positive** (this doc, point 2);
- (b) ⬜ a near-field **N≥3 collective test** producing positive joint-mode
  emergence under a proper null (needs the multi-chamber FDTD builder).

## Adjacent mechanisms

- **Shared-wall, mechanical/acoustic sense — NEW CANDIDATE, untested.** Every
  shared-wall treatment in GWC to date is EM/skin-depth. A *mechanical/acoustic*
  shared-wall coupling — energy transferred between cells as wall vibration
  rather than EM leakage — is a distinct, currently undocumented mechanism.
  Recorded here as a candidate; it connects to the cymatic/Chladni substrate
  track. Not yet specced or tested.
- **Engineered-material shared-wall** (FSS / SRR windows, lower-σ conductors,
  glass-plasma-glass) survives only as the JJ-Wall-σ/FSS/Plasma arc — a
  narrow engineering exception, not the default channel.

## Metric note

The pre-registered `boundary_vertex_leakage_score` raw form `mean(coupled)/mean(solo)`
is asymmetric and partly artifactual (each cell's low-frequency mode tail floods
the partner-frequency band). The trustworthy form is **excess power**
(coupled − solo per boundary vertex). Recommend the metric be re-specified as
excess power, and that a per-shape `boundary_vertex` map be added to
`derive_fingerprint` before sweep-wide use.

## Open provenance question

The project owner has stated that cipher and TLT theory formalized near-field
as the correct coupling. A search of `cipher_v12/`, `cipher_v13/`, and the full
TLT theory tree did **not** find that formalization on paper — what exists is
the GWC empirical evidence above. If a cipher/TLT *theoretical* basis for
near-field exists, it should be added here. This file currently formalizes
near-field on the GWC empirical evidence + design decision only.
