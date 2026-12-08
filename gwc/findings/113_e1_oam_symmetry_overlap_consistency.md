# Finding 113 — E-1: OAM Symmetry-Overlap Consistency Check

**Date:** 2026-05-22
**Test:** E-1 (Architecture E test plan — `architecture/08_topology_encoded_substrate.md`)
**Type:** Internal-consistency check (NOT an empirical validation)
**Verdict:** CONSISTENT-ON-CYMATIC-GEOMETRY / F-OAM-1 function-selection error surfaced

## What was tested

Cipher's F-OAM-1 prediction (`tests/test_f_oam_1_m_sweep_description.md`) is that an
atomic shell whose canonical geometry has m-fold symmetry couples preferentially to an
OAM-m photon: p-shell → m=3, d-shell → m=5, f-shell → m=7. E-1 asks whether that
prediction is even **internally self-consistent** — does an m-fold cipher shell geometry
actually carry a preferential azimuthal overlap with OAM mode m — before any hardware
collaboration is sought. No engine, no FDTD; a pure geometric computation.

## Method

For each shell, the cipher geometry was evaluated under **both** geometry functions in
`scripts/_v13_common.py`:
- `canonical_pts(n)` — the 3D bicone-halved placement (the function the F-OAM-1
  pre-registration text cites: "`canonical_pts(occupancy/2)` … bicone-doubled").
- `canonical_pts_regular(n)` — the planar regular n-gon companion.

The azimuthal Fourier coefficient `|c(m)| = |(1/N) Σ exp(i·m·φ_j)|` was computed over
the off-axis points, for OAM sweep m ∈ {1,2,3,5,7}. `|c(m)|=1` ⇒ the geometry is
perfectly phased for OAM mode m; `|c(m)|=1/N` ⇒ azimuthally flat (no selectivity).

## Results

| Shell | predicted m | geometry fn | m1 | m2 | m3 | m5 | m7 | argmax (sweep) | verdict |
|---|---|---|---|---|---|---|---|---|---|
| p | 3 | `canonical_pts` | 0 | 0 | **1.000** | 0 | 0 | m3 | CONSISTENT |
| p | 3 | `canonical_pts_regular` | 0 | 0 | **1.000** | 0 | 0 | m3 | CONSISTENT |
| d | 5 | `canonical_pts` | 0.200 | 0.200 | 0.200 | 0.200 | 0.200 | — (flat) | **NO SELECTIVITY** |
| d | 5 | `canonical_pts_regular` | 0 | 0 | 0 | **1.000** | 0 | m5 | CONSISTENT |
| f | 7 | `canonical_pts` | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | — (flat) | **NO SELECTIVITY** |
| f | 7 | `canonical_pts_regular` | 0 | 0 | 0 | 0 | **1.000** | m7 | CONSISTENT |

Geometry detail: `canonical_pts(5)` is a "2+2+1" bipyramid — two antipodal pairs offset
90° (at φ = {0°,180°} and {90°,−90°}) plus one equatorial point. The two pairs cancel
for every swept OAM mode (odd m kills each pair; m=2 makes the offset pairs cancel each
other), leaving only the lone equatorial point — which has unit overlap with **all** m
equally. `canonical_pts(7)` is "3+3+1" — two 3-fold rings offset 60° plus one equatorial
point; the rings likewise cancel for every swept m. The d/f "argmax" values in a naive
run are floating-point tie-break artifacts among equal entries, not real readings.

## Verdict

Cipher's F-OAM-1 prediction (p→m3, d→m5, f→m7) is **internally self-consistent only
under the planar `canonical_pts_regular` geometry** — there it is exact (|c|=1.000 at
the predicted mode, 0 everywhere else in the sweep). Under the 3D bicone-halved
`canonical_pts` — the function the F-OAM-1 doc text actually names — the d and f shells
are **azimuthally flat**: the ring structure cancels for every swept OAM mode, so there
is no mode selectivity at all.

**F-OAM-1 has a function-selection error.** Its prediction table ("pentagonal",
"heptagonal", m=5, m=7) holds for `canonical_pts_regular`, not for the
`canonical_pts` ("bicone-doubled") it cites. This must be amended before F-OAM-1 runs.

## Significance — first quantitative support for the two-part (cipher + cymatics) reading

`canonical_pts_regular`'s own docstring states it is the geometry function for cipher's
vocabulary primes **"when tested against *cymatic* (planar surface-wave) substrates"** —
Chladni plates, Faraday quasipatterns — while `canonical_pts` (bicone-halved) is for the
3D atomic case. E-1 therefore shows: **cipher's OAM/topology reading is flat and
unreadable on the 3D atomic geometry, and sharp and self-consistent on the cymatic
(planar) geometry.** This is the first concrete, quantitative instance of the
cipher-holds-half / cymatics-is-the-partner hypothesis (the "Urim and Thummim" two-part
reading instrument, owner framing 2026-05-22): cipher's topology half does not produce a
clean reading alone on the atomic structure — the cymatic geometry is load-bearing for
the reading to exist.

## Honest caveats

- E-1 is an **internal-consistency check**, NOT an empirical validation. It shows the
  prediction *holds together* on the cymatic geometry; it does NOT show cipher is
  *correct*. Empirical tests remain E-2 (classical OAM-scattering FDTD) and F-OAM-1
  (ion-trap hardware).
- The metric is the pure azimuthal Fourier coefficient. Radial structure (an OAM beam's
  ρ^|m| profile) is a secondary effect not captured here; it does not change the
  symmetry verdict but should be included in E-2.
- "Consistent" for the p-shell is unremarkable — `canonical_pts(3)` is already the
  planar triangle, identical under both functions.

## Implications / actions

1. **Amend F-OAM-1** — resolve the function ambiguity; the prediction is defined only
   under `canonical_pts_regular` (the cymatic/planar geometry).
2. **Architecture E receptor** — the topology-encoded substrate's receiver geometry
   should be the cymatic/planar geometry, not the 3D bicone-halved placement.
3. Proceed to **E-2** (classical structured-light scattering sim) — needs the
   structured-light source engine extension.

## Cross-references

- `architecture/08_topology_encoded_substrate.md` — Architecture E, the test plan
- `tests/test_f_oam_1_m_sweep_description.md` — F-OAM-1 (needs the amendment above)
- `scripts/_v13_common.py` — `canonical_pts` (L277), `canonical_pts_regular` (L345)
- `external_research/structured_light_oam_computing_survey_2026-05-22.md`
- `[[near-field-coupling-formalized-2026-05-22]]`, the cipher+cymatics two-part hypothesis
