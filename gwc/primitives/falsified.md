# Falsified Primitives — Cell Layer

These shapes were originally claimed as multi-channel primitives but fail Test K2 (vertex spectrum independence under F-2 drive). They are NOT usable as multi-channel cell-layer primitives.

A shape can still appear in the 619-shape fingerprint dictionary at the cell layer — being falsified as a multi-channel primitive means only that its vertex readouts are not independent under coherent drive, not that the shape has zero compute value.

## Square Planar (4 nominal / 1 effective)

| Property | Value | Source |
|---|---|---|
| Effective rank | 1 / 4 (25%) | Test K2 |
| Singular values | [1.997, 0.104, 0.043, 0.032] | Test K2 |
| Mean cosine similarity | 1.00 (vertices fully correlated) | Test K2 |

**Verdict:** DEGENERATE. One dominant mode under F-2 coherent drive; the other three vertices are correlated copies, not independent channels. The original "cleanest switching primitive" framing combined with Test M's source-artifact finding means square_planar should be removed from the active primitive vocabulary.

**Decision:** see `decisions/0001_drop_square_planar.md`.

**Open question:** is square_planar useful as a SINGLE-channel primitive (1 vertex's worth of compute)? Cipher v12 reads CN=4 → tetrahedral / square-planar geometry as part of the {2,3} band. If a single-channel readout from square_planar carries a unique fingerprint family, it could be useful as a band-locked single-state primitive. Untested.

## Bicone Asymmetric (data bug)

| Property | Value | Source |
|---|---|---|
| Vertex set | IDENTICAL to bicone in cipher_candidate_verts.json | Manual JSON inspection |
| Test K2 result | indistinguishable from bicone | Test K2 |

**Verdict:** DATA BUG. The `bicone_asymmetric` entry stored literally identical vertex coordinates to `bicone`. F-2's earlier "5D specialist with 2.25× boost" claim mis-attributed something from the cipher dimensional lens analysis to a non-existent geometry.

**Remediation:** Test S ran a properly asymmetric bicone (h₁ ≠ h₂). See `primitives/marginal.md` Test S entry.

## Test G (legacy on/off ratio)

The legacy convergence metric `n_unique_peaks_at_5percent_threshold` did not converge with grid (76% spread). Replaced by F-2 `n_unique_peaks_100mhz_bins` (CONVERGED, see Test G2 in `tests/INDEX.md`).

Any cell-layer claim citing the legacy on/off ratio is on a falsified metric and must be re-derived under F-2.

## Aperture coupling between separate cavities (Patent 7 original framing)

Not a primitive, but listed here because it falsifies a cell-layer composition assumption. Test O measured aperture coupling at max aperture (28% R): −41 dB (1 part in 13,000). Modes bleed through (Jaccard 0.18–0.23) but energy transfer is far too weak for "two cavities resonating as one."

**Verdict:** aperture coupling as a cluster-mechanism is DEAD. The remaining live cluster-mechanism is shared-wall radiation cascade (Option B), see `architecture/02_cluster_layer.md`.
