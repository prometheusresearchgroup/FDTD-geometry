# ADR 0001 — Drop square_planar from the active primitive vocabulary

**Status:** Accepted
**Date:** 2026-05-10

## Context

`square_planar` was originally part of the "5-shape complete primitive vocabulary" in Patent 5 and the F-2 synthesis. The framing assumed it was a 4-vertex multi-channel primitive that operated as a "switch."

Test K2 (`tpu_resim_2026_05_09/results_test_k2/`) measured vertex spectrum independence under F-2 coherent drive for all 5 primitives. Square_planar returned:

- Effective rank: 1/4 (25%)
- Singular values: [1.997, 0.104, 0.043, 0.032]
- Mean cosine similarity: 1.00 (vertices fully correlated)

One dominant mode; three correlated copies, not independent channels.

Combined with Test M's source-artifact finding (the d=0.5 dip is in the modulated source spectrum, not the cavity), the original "cleanest switching primitive" framing has no physical foundation under the F-2 paradigm.

## Decision

Remove `square_planar` from the active primitive vocabulary. It does not appear in `primitives/validated.md` or `primitives/marginal.md`. It is moved to `primitives/falsified.md` with citation.

## Alternatives considered

- **Keep as a marginal primitive.** Rejected: rank 1/4 with mean cosine 1.00 is not "marginal," it's degenerate. Other marginal primitives (trigonal_pyramidal at 3/4) have multiple distinguishable channels.
- **Reframe as a single-channel primitive.** Deferred to open question: is square_planar useful as a 1-vertex single-state primitive locked to the {2,3} band? Not enough data to decide. If a directed test shows distinct fingerprint family, it can be re-promoted as a single-channel primitive.

## Consequences

- **Buys us:** Honest primitive vocabulary. The compiler does not try to address 4 channels on a primitive that has 1.
- **Costs us:** One fewer primitive in the active vocabulary. Patent 5 needs revision to drop the square_planar claim or re-frame it as single-channel.
- **Forecloses:** Nothing material. If single-channel value emerges, this ADR can be superseded.

## References

- Test K2 result: `/root/tpu_resim_2026_05_09/results_test_k2/test_k2_results.json`
- Test M source-artifact finding: `/root/tpu_resim_2026_05_09/results_test_m/test_m_results.json`
- F-2 synthesis: `/root/tpu_resim_2026_05_09/findings/test_f2_synthesis.md`
- Canonical state memory: `project_geometric_compute_state_2026_05_10.md`
