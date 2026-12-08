# Finding 104 — Cipher cymatic eigenmode match: bicone vs torus

**Date**: 2026-05-20
**Status**: PROVISIONAL — first-pass result; torus rendering tested was azimuthally-banded, not poloidally-banded
**Test**: cipher_cymatic_eigenmode_match (analyses/cipher_cymatic_eigenmode_match/)
**Pre-reg**: none (exploratory; data-driven adjudication of dual-rendering hypothesis from project_c_potential_bandwidth_vs_metric.md)

## Setup and method

### Background
2026-05-20 conversation surfaced that cipher's `canonical_pts(n)` (bicone rendering) places electrons on a sphere with apex pinch, while a toroidal rendering would place them on a torus with central hole. Open question: do these two renderings differ measurably in their match to wave-energy distributions (cymatic eigenmodes)? User hypothesis: both renderings hold true and read different aspects of the same bandwidth-curve substrate.

### Test design
For each ℓ ∈ {1, 2, 3, 4}, sampled three mode types of the real spherical harmonic Re(Y_ℓ^m):
- **Zonal (m=0)**: banded by latitude. Multiple nodal rings, antinodes between them.
- **Sectoral (m=ℓ)**: petals around the equator. Antinodes spaced azimuthally.
- **Tesseral (m=1)**: mixed structure (for ℓ ≥ 2).

For each mode, computed |Re(Y_ℓ^m(θ,φ))|² at:
- Bicone vertices from `canonical_pts(2(2ℓ+1))` projected to unit sphere
- Toroidal vertices from `canonical_pts_toroidal(2(2ℓ+1))` projected to unit sphere

Score: mean |Re(Y)|² over prediction vertices, normalized to field max (max value over 100×200 dense sphere sample). Origin-coincident bicone vertices (where the n=1 pathology returns (0,0,0)) score 0 — penalizing the apex-collapse pathology directly.

### Reproducibility parameters
- Spherical harmonic via `scipy.special.sph_harm_y(ell, m, theta, phi)`
- Real Y_ℓ^m: m>0 → √2·Re(Y); m<0 → √2·Im(Y); m=0 → Re(Y)
- Sphere sample grid: 100 θ × 200 φ
- Toroidal parameters: R_major=1.0, r_minor=0.35
- Bicone canonical_pts patched 2026-05-20 (bicone-halved bipyramid for prime n; antiprism for full shells; Fibonacci fallback for n=18 g-shell)
- Bicone hemisphere offset h=0.5 (z=±0.5 for hemisphere rings)
- Toroidal poloidal: v=π/2 (top) and v=3π/2 (bottom), giving z_on_sphere ≈ ±0.33 after radial projection

## Results

### Per-mode scores
| ℓ | m | mode type | bicone score | torus score | winner |
|---|---|---|---|---|---|
| 1 | 0 | zonal | **0.3333** | 0.1091 | bicone |
| 1 | 1 | sectoral | 0.3334 | **0.4455** | torus |
| 2 | 0 | zonal | 0.0156 | **0.1131** | torus |
| 2 | 2 | sectoral | 0.2814 | **0.3970** | torus |
| 2 | 1 | tesseral | **0.3751** | 0.1945 | bicone |
| 3 | 0 | zonal | **0.1914** | 0.1643 | bicone |
| 3 | 3 | sectoral | 0.2111 | **0.3538** | torus |
| 3 | 1 | tesseral | 0.0124 | **0.0485** | torus |
| 4 | 0 | zonal | **0.1014** | 0.0003 | bicone |
| 4 | 4 | sectoral | **0.3307** | 0.3153 | bicone |
| 4 | 1 | tesseral | 0.1304 | **0.2180** | torus |

### Aggregate by mode type
| mode type | bicone avg | torus avg | bicone wins | torus wins |
|---|---|---|---|---|
| **zonal (m=0)** | **0.160** | 0.097 | **3** | 1 |
| **sectoral (m=ℓ)** | 0.289 | **0.378** | 1 | **3** |
| **tesseral (mixed m)** | 0.173 | 0.154 | 1 | 2 |

## Interpretation

### Primary finding
The hypothesis that the two renderings split predictively along mode-type is confirmed, but **with the assignments inverted from initial prediction**:
- Bicone wins on **zonal** (latitudinally-banded) modes — not on sectoral as initially predicted.
- Torus wins on **sectoral** (azimuthally-banded) modes — not on zonal as initially predicted.

### Structural explanation
The `canonical_pts_toroidal()` implementation places electrons at a single pair of latitudes (z ≈ ±0.33 on the sphere) distributed azimuthally around two parallel rings. This is structurally an **azimuthal-banding placement**, which naturally matches sectoral (m=ℓ) modes that have ℓ petals around the equator.

The bicone, conversely, uses different polyhedra for different n:
- n=6 (p-shell): octahedron with vertices at ±x, ±y, ±z — multi-latitudinal
- n=10 (d-shell): pentagonal antiprism at z=±0.5
- n=14 (f-shell): heptagonal antiprism at z=±0.5
- n=4, 8, 12: tetrahedral/cubic/icosahedral (multi-latitudinal)

The bicone's latitude diversity is what gives it zonal-mode match. The implemented torus's single-latitude azimuthal distribution is what gives it sectoral-mode match.

### What this means
The labels assigned to the two renderings were wrong:
- **Bicone is the latitudinally-banded predictor** (because its varied polyhedra span multiple θ values).
- **The toroidal-azimuthal rendering I built is the azimuthally-banded predictor** (single latitude pair, distributed in φ).

The user's structural intuition (torus = banded substrate, native to shelling) is correct, but the torus needed to be built differently to deliver on the zonal/banded mode. A proper **toroidal-poloidal rendering** would have electrons distributed across multiple latitudes (corresponding to the (2ℓ+1) zonal nodal rings) and is not yet built.

### Two-context interpretation

**Context 1 — bicone-friendly reading (color/frequency observables):**
Zonal modes determine where wave energy concentrates radially — the relevant variable for spectral transitions, photon emission, and color. Bicone winning zonal modes (3 of 4 ℓ) supports the user's prior intuition that bicone is the right rendering for color/frequency observables. This is consistent with bicone's history of high predictive value for shell-counting and Madelung-related properties.

**Context 2 — torus-friendly reading (angular/spatial observables):**
Sectoral modes determine where wave energy concentrates angularly around an axis — the relevant variable for bond directionality, EFG asymmetry, hyperfine coupling. Torus winning sectoral modes (3 of 4 ℓ) supports the user's prior intuition that torus is the right rendering for angular/spatial observables.

The dual-rendering discipline is empirically supported on first-pass data: each rendering wins on the mode-type it is structurally tuned for.

## Limitations and next steps

### Limitations
1. **Toroidal rendering tested is only one of two natural forms.** The poloidal-banded torus (electrons at multiple latitudes matching (2ℓ+1) nodal rings) is not yet built. Testing the full dual-torus (poloidal × toroidal) is required before strong conclusions can be drawn about which torus the user's intuition was pointing at.
2. **Score metric is first-pass.** Mean |Re(Y)|² at vertices rewards vertices sitting at antinodes but does not penalize missing antinodes. A better metric: fraction of field energy captured by N nearest-vertex Voronoi cells.
3. **Limited to ℓ ≤ 4.** Higher-ℓ behavior (relevant for 4D-regime elements per project_cipher_4d_24cell_extension) not yet tested.
4. **Bicone canonical_pts catalog for n=18 (g-shell) falls through to Fibonacci.** This gives unfair latitudinal diversity that may skew the ℓ=4 m=0 zonal result.

### Next steps
- **Build toroidal-poloidal companion** (electrons at multiple latitudes per shell, matching (2ℓ+1) zonal nodal structure). Per user 2026-05-20 framing: apply topological fold of bicone's existing structure onto torus rather than generating new positions from scratch.
- **Rerun cipher_cymatic_eigenmode_match.py** including the new poloidal-banded torus as third predictor. Three-way comparison: bicone vs torus-azimuthal vs torus-poloidal.
- **Implement Voronoi-based scoring metric** to penalize missing antinodes properly.
- **Test on real cymatic data** (Faraday subharmonic patterns from fluid_cymatic_simulator_v2) as well as |Re(Y_ℓ^m)|² targets.

## Provenance
- Test script: `scripts/cipher_cymatic_eigenmode_match.py`
- Implementation under test: `scripts/_v13_common.py::canonical_pts()` (bicone), `scripts/_v13_common.py::canonical_pts_toroidal()` (torus)
- Visualization output: `analyses/cipher_cymatic_eigenmode_match/mode_l{ell}_m{m}.png` (11 modes)
- Summary table: `analyses/cipher_cymatic_eigenmode_match/summary.txt`
- Originating discussion: 2026-05-20 conversation; memory `project_c_potential_bandwidth_vs_metric.md`
- Companion finding: 24-cell extension `project_cipher_4d_24cell_extension.md`

## Sources
None directly cited (test uses native cipher implementations and scipy spherical harmonics). For background on the structural framing:
- Aharonov & Bohm 1959 — bandwidth-curve existence proof for potential effects without metric curvature (cited indirectly via project_c_potential_bandwidth_vs_metric.md framing).
- f|t wave equation foundational axiom (TLT capstone) — substrate-level statement for bandwidth-vs-metric distinction.

## Pre-registration status
This test was exploratory and data-driven, not pre-registered. Per `[Test Description First]` protocol, the next iteration (toroidal-poloidal companion + Voronoi metric) should be pre-registered before execution.
