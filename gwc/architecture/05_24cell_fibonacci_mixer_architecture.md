---
name: 24cell-fibonacci-mixer-architecture
description: "Architecture D — alternative compute substrate organization. Photonic-crystal cluster nodes assigned Fibonacci / anti-Fibonacci derivative bands per K-nacci recurrence (K=2,3,5,8,13), feeding a 30-vertex icosidodecahedron central mixer whose 10 three-fold-axis structure and antipodal axis pairs intrinsically implement sign-opposing differential pairs. 30 vertices = 5 K-bands × 2 signs × 3 nodes/track exactly. Earlier depth-4 24-cell draft retained as D-8 test arm. NOT in production — design draft for discussion."
metadata:
  type: architecture_design_draft
  status: DESIGN_DRAFT
  date: 2026-05-16
  authors: rhetroiluso + Claude
  related: 01_cell_layer.md (current architecture), 02_cluster_layer.md, 03_region_layer.md, 04_device_layer.md
  parent_conversation: questions.txt discussion turns 5-9
---

## Status

**DESIGN DRAFT — not yet tested in simulation or fabrication.** Companion to current K-nacci ladder architecture documents (01–04), which describe the cell→cluster→region→device feedforward structure. This document proposes a structurally different alternative for evaluation.

Three architectures were considered before D:
- **A** (user): cell layer (compute) → receptor layer (process) → mixer (output). Feedforward, three functional layers.
- **B** (Claude refinement of A): A + lateral inhibition within cell layer + top-down feedback from mixer to cell. Five functional layers.
- **C** (Claude alternative): Field Interference Compute — no discrete cells, one continuous resonant chamber with many drive ports and many readout probes. Zero functional layers.

Architecture D supersedes both A/B (by collapsing the bilateral mirror into mixer geometry) and offers a structural alternative to C (by retaining discrete nodes for interpretability).

## Conceptual basis

1. **Photon-explicit framing.** Substrate accepts photon-level inputs. Same architecture works at 300 K (many photons, classical FDTD describes everything), 4 K (thermal noise drops ~75×, signal-to-noise improves), 100 mK (single-photon regime, photon-counting detectors needed). Per [[project_gwc_nature_information_paradigm]], we engineer how nature processes information over current binary/gate informatics.

2. **Cipher v12 selects geometries.** Each component (cluster shell, lattice constituent, mixer) is chosen per cipher v12's (band, integer) classification. Cipher v12 currently validated at 80% accuracy against master.json catalog harmonics on T-13 pilot data (finding doc 61_cipher_v12_5_pilot_validation).

3. **K-nacci ladder assigns frequency bands.** Per [[project_meta_fibonacci_cycles]] and R-14 K-nacci RG-flow derivation (physics/knacci_rg_flow.md), the K-recurrence orders are Fibonacci/Tribonacci/Pentanacci/Octonacci with τ_K limits 1.618 / 1.839 / 1.966 / 1.996. Each K defines a natural resonance band; nodes operate within their assigned K's band.

4. **Fibonacci / anti-Fibonacci sign opposition.** Each K-band has two tracks: Fib derivative (+) and anti-Fib derivative (−). Anti-Fibonacci values are negative-index Fibonacci (signs alternate, magnitudes preserved): negaFib(n) = (−1)^(n+1) · Fib(n). Physically: anti-track nodes drive at the same frequency magnitude but with π phase inversion. This makes destructive vs constructive interference an explicit design parameter per node-pair.

5. **Mixer antipodal structure carries the differential pairs.** The v1 icosidodecahedron mixer has 30 vertices arranged in 10 three-fold rotation axes (5 antipodal axis pairs × 2 axes per pair × 3 vertices per axis ring = 30). Wiring +Fib-track nodes to one axis-ring and −Fib-track nodes to the antipodal axis-ring makes bilateral differential intrinsic to the mixer geometry — no separately-fabricated mirror chamber needed. The mixer's own symmetry handles common-mode rejection at the axis-pair level. The earlier depth-4 24-cell draft (12 antipodal vertex pairs) realizes the same principle at one-K-band-shallower depth and is retained as the D-8 test arm.

6. **Empirical ENAQT support.** Today's finding 58_v2_t18a_raw_spectra: 63.9% of cavity configurations show intermediate-decoherence peak in energy transfer (classical-ENAQT signature). Substantively supports the design choice of operating cluster Q at the sweet spot rather than minimizing loss.

## Component architecture

### Input nodes (cell-clusters)

Each node = small chamber with photonic-crystal interior.

- **Outer shell:** ~cm-scale closed cavity. Cipher v12 classification picks shape per K-band assignment.
- **Photon entry ports:** 3–4 per node on shell boundary. Each port accepts photon input from common drive source (broadband Gaussian noise in v1).
- **Interior lattice:** photonic crystal
  - **v1 (LOCKED 2026-05-16): heterogeneous, cipher v12 selects lattice constituent per node** (60 cipher selections across 30 nodes: 30 shell + 30 interior; antipodal-pair phase-sharing collapses to 16 distinct fabricated parts). Heterogeneous chosen for Fibonacci-frequency precision per node rather than only-shell-tuning. T-19 P4 is the empirical falsifier — if heterogeneous interior doesn't outperform homogeneous, this decision re-opens.
  - **Alternative (homogeneous hex)**: clean band structure, predictable bandgap, 2× simpler fab. Retained as the 19b arm of T-19 for direct heterogeneous-vs-homogeneous comparison.
- **Internal sensor probes:** 5–10 per node, distributed across lattice. Each probe reads (frequency, amplitude) at its location. Output: sensor vector per node.

### Track assignment per node

Each node is assigned a (K-band, sign) tuple. The K-band assignment uses the K-nacci ladder, which is itself Fibonacci-indexed (K=2=Fib(3), K=3=Fib(4), K=5=Fib(5), K=8=Fib(6), K=13=Fib(7), …). This makes the choice of *ladder depth* (how many K-levels to include) a principled design parameter rather than an arbitrary truncation.

#### K-ladder depth as design parameter

The number of K-bands included determines the mixer vertex count and which polytope fits:

| Depth | K-bands included | Tracks (×2 sign) | Nodes/track | Total nodes | Natural polytope match | Top dimension corresponds to |
|---|---|---|---|---|---|---|
| 3 | {2, 3, 5} | 6 | 2 | 12 | Icosahedron / cuboctahedron / truncated tetrahedron | 3D regime ceiling |
| 4 | {2, 3, 5, 8} | 8 | 3 | 24 | 24-cell (4D polytope; retained as D-8 test arm only) | 4D regime ceiling |
| 5 | {2, 3, 5, 8, 13} | 10 | 2 | 20 | Dodecahedron | 5D regime ceiling |
| 5 | {2, 3, 5, 8, 13} | 10 | 3 | **30** | **Icosidodecahedron** (default v1, LOCKED 2026-05-16) | 5D regime ceiling |
| 6 | {2, 3, 5, 8, 13, 21} | 12 | 5 | 60 | Truncated icosahedron (C60 buckminsterfullerene cage) | 6D regime ceiling |

The 5-deep × 3-nodes/track icosidodecahedron (30 nodes) is the v1 default, LOCKED 2026-05-16. Rationale (per § "Default v1: 30-node icosidodecahedron" below): full K=13 inclusion gives the 5D-regime ceiling, 3 consecutive Fibonacci-derivative nodes per track give a genuine spectral comb (not just an edge), and the 10-three-fold-axis × 3-vertex-ring structure of the icosidodecahedron exactly carries the 10-track × 3-node track partitioning.

The depth-4 24-cell draft was the earlier default; it truncates the K-ladder before K=13 and loses the 5D-regime ceiling. Retained as the **D-8 test arm** (4D-projection-fidelity component test) for empirical comparison against the icosidodecahedron, NOT as the v1 production target.

The 5-deep dodecahedron (20 nodes, 2 nodes/track) closes a magic shell cleanly: 12 pentagonal faces correspond to 12 K-band-sign tracks (5 K-bands × 2 signs), antipodal pentagons are Fib / anti-Fib pairs of the same K-band. Insufficient nodes/track for a genuine 3-point Fibonacci comb (only edge-pair intervals); see § "Reconciling icosidodecahedron with magic-number hierarchy" below for why the icosidodecahedron beats it at v1 despite not being a magic-number total.

The 6-deep truncated icosahedron is the C60 buckminsterfullerene cage — connects to [[project_fullerene_battery_breakthrough]] and is a well-studied photonic structure in its own right.

#### Depth-4 8-track partitioning (SUPERSEDED — D-8 test arm reference only)

> The depth-4 × 8-track × 3-nodes-per-track partitioning below was the earlier v1 default. It is **SUPERSEDED 2026-05-16 by the depth-5 × 10-track × 3-nodes-per-track icosidodecahedron** (see § "Default v1: 30-node icosidodecahedron" below). The depth-4 partitioning is retained here as the **D-8 test arm reference** — the 24-cell mixer with this 8-track structure is the empirical comparison arm against the icosidodecahedron v1 in the D-8 4D-projection-fidelity test.

| Track | K | Sign | Frequency band | Phase |
|---|---|---|---|---|
| A | 2 | +Fib | GHz Fibonacci derivative | 0 |
| B | 2 | −Fib | GHz Fibonacci derivative | π |
| C | 3 | +Tribonacci | sub-GHz | 0 |
| D | 3 | −Tribonacci | sub-GHz | π |
| E | 5 | +Pentanacci | shifted band | 0 |
| F | 5 | −Pentanacci | shifted band | π |
| G | 8 | +Octonacci | shifted band | 0 |
| H | 8 | −Octonacci | shifted band | π |

**3 nodes per track × 8 tracks = 24 nodes total** in the D-8 24-cell arm.

Within each track, the 3 nodes use 3 successive Fibonacci derivatives in their K's recurrence (e.g., for K=2 Track A: nodes at F_5=5, F_6=8, F_7=13 — or whatever 3 consecutive indices give viable engineering frequencies). This gives intra-track resonance laddering AND inter-track sign-pair structure. The same per-track derivation pattern applies in the depth-5 × 10-track icosidodecahedron v1 (see geometric embedding section below); the D-8 arm differs only in the truncation of K=13 and the polytope match.

#### K-depth becomes a testable parameter

The user's insight (2026-05-16): rather than fixing K-depth at v1 and treating it as a design decision, treat it as a **sweep parameter** with prediction-bearing values across depths. Specific testable questions:

- Does compute capacity scale monotonically with K-depth?
- Does the τ_K → 2 convergence (R-14 partial result) predict where compute capacity saturates?
- Does cipher v12's dimensional-regime prediction differentiate depth-3 from depth-5 architectures empirically?
- Is the K-depth that maximizes compute capacity the same as the K-depth that minimizes interference between K-bands?

Test arm added: **D-8 K-depth sweep** (see Test plan below).

### Nuclear-magic-number layering for architectural growth

User insight (2026-05-16, continued): the K-nacci framework has already derived the seven nuclear magic numbers (per [[project_magic_numbers_dimensional_confirmation]]): **2, 8, 20, 28, 50, 82, 126**. These are not arbitrary integers; they are closed-shell completion counts that emerge from the K-nacci recurrence + {7, 9, 11, 13} intruder corrections. They define the **node counts at successive architectural layers** when architecture grows hierarchically.

#### Magic numbers as nested shell closures

Each magic number is a *cumulative shell closure* — the layer at which the previous shell + new shell reaches geometric completeness:

| Layer | Adds shell of size | Cumulative total | Shell type | Natural polytope / structure |
|---|---|---|---|---|
| 1 | 2 | **2** | s shell | pair (minimum compute primitive) |
| 2 | +6 | **8** | p shell | cube / octahedron / square antiprism |
| 3 | +12 | **20** | d shell + corrections | **dodecahedron** (depth-5 K-ladder match exactly) |
| 4 | +8 | **28** | f7/2 intruder shell | nested 20 core + 8 outer |
| 5 | +22 | **50** | remaining f + g | nested 20 core + 30 outer (icosidodecahedron shell) |
| 6 | +32 | **82** | h shell | progressively larger nested shells |
| 7 | +44 | **126** | i shell | full substrate at 6D-regime ceiling |

#### Why magic-number layering is non-arbitrary

1. **Closed-shell completion points are stable.** Intermediate node counts (e.g., 25 nodes) are not "small architectures" — they're incomplete shells, structurally analogous to mid-shell isotopes that are less stable than magic-number isotopes.

2. **Compute capacity should jump at each magic number**, not scale linearly. This is empirically testable: sweep node count from 16 to 32, look for discontinuity at 20 and 28. Linear scaling falsifies the magic-number hypothesis; step-function scaling validates it.

3. **The substrate has a natural endpoint at 126 nodes.** Beyond 126 (7th magic), the K-ladder has exceeded K=21=Fib(8) and τ_K is within 10⁻³ of 2 — the K-recurrence has effectively converged. No structural reason to grow beyond this scale.

4. **Layer 7 = 126 nodes** is biology-comparable in scale (cortical functional units are roughly 10²–10³ neurons). The architecture has a *biology-plausible top scale* without requiring brain-scale fabrication.

#### Default v1: 30-node icosidodecahedron (LOCKED 2026-05-16)

The depth-5 K-ladder × 2 signs × **3 nodes/track = 30 = icosidodecahedron**. User commit (2026-05-16):
- 3 nodes per track for genuine "linear line" of consecutive Fibonacci derivatives (not just an edge with 2 vertices)
- Cipher v12 selects BOTH shell shape AND interior lattice constituent per node — heterogeneous interior chosen for Fibonacci-frequency precision, not homogeneous (which limits tuning to shell choice only)
- 60 total cipher selections across 30 nodes (shell + interior per node)

Earlier candidates and reason for selection:
- **20-node dodecahedron** (2 nodes/track) closed a magic shell but provides only edge-pair Fib intervals (a 2-node "line" is just an edge). Insufficient for a genuine spectral comb.
- **24-cell** (depth-4 K-ladder) was earlier default but truncates the K-ladder before K=13. Loses the 5D-regime ceiling. Retained as D-8 test arm for empirical comparison.
- **Icosidodecahedron** wins: 3 nodes per track gives an actual linear comb (3-point Fibonacci progression), full 5-K-band coverage, cipher-per-node heterogeneous tuning.

#### Reconciling icosidodecahedron with magic-number hierarchy

30 is NOT a magic number. It sits between 28 (4th magic, f7/2 intruder) and 50 (5th magic, full f+g shell). This is intentional and structurally clean — magic numbers describe **vertical growth** (hierarchical shell-wrapping for nested device architectures), while track depth describes **horizontal precision** (more Fibonacci derivatives per K-band in a single-layer architecture).

The two growth axes are orthogonal:

| Axis | Growth direction | Architecture parameter | Example progression |
|---|---|---|---|
| **Horizontal (precision)** | More nodes per track | nodes/track | 2 → 3 → 4 → 5 ... |
| **Vertical (hierarchy)** | Shell-wrap layers | magic-number layer count | 20 → 28 → 50 → 82 → 126 |

v1 commits to horizontal-axis growth at the 3-nodes/track point (icosidodecahedron). Magic-number hierarchical wrapping becomes an *additional* growth direction available later — but v1 is single-layer.

This makes architectural sense: prove the K-nacci/Fibonacci precision matters BEFORE adding hierarchy complexity. The horizontal-precision axis is where the empirical falsifier lives (does exact-Fibonacci node matching drive compute capacity, or is approximate-Fibonacci enough?).

#### Geometric embedding of 10 tracks on icosidodecahedron

Icosidodecahedron has 30 vertices arranged in groups of 3 around 10 three-fold rotation axes (10 axes × 3 vertices per axis ring = 30). This gives a natural mapping:

- **10 three-fold axes** of icosidodecahedron's Ih symmetry → 10 tracks
- **3 vertices around each axis** → 3 nodes per track (the three Fibonacci derivatives F_n, F_{n+1}, F_{n+2})
- **Antipodal axis pairs** (5 pairs) → Fib / anti-Fib sign opposition per K-band
- Each K-band's +Fib track is one 3-vertex ring around one 3-fold axis; the −Fib track is the antipodal 3-vertex ring around the antipodal axis

The K-nacci structure is encoded in the polytope's symmetry group itself. The 10 three-fold axes (5 antipodal pairs) carry exactly the 5 K-bands × 2 signs. Cipher v12 picks 60 (shell, interior-lattice) tuples — one per node — to land each of the 30 nodes at its target Fibonacci-derivative frequency, with antipodal pairs carrying π-phase-inverted versions for sign opposition.

#### Magic-number growth path (vertical axis, post-v1)

After v1 validates, hierarchical shell-wrapping becomes the growth direction:

- **v1 (single-layer, 30 nodes, icosidodecahedron):** depth-5 K-ladder × 3 nodes/track. Smallest meaningful architecture at full precision.
- **v2 (nested, 30 core + outer shell at magic 50):** v1 wrapped by additional 20-node shell. Tests whether shell-wrapping extends compute capacity.
- **v3 (nested 2 shells, 30 core + 50 wrapped + 32 added → 82):** v2 + h-shell wrap.
- **v4 (full substrate, 126):** v3 + i-shell wrap. 6D-regime ceiling. Biology-comparable scale.

Each vertical transition is a *single shell addition*, not a redesign of v1. The horizontal precision is preserved at every hierarchy level — outer shells inherit the 5-K-band × 3-node/track structure.

#### Cross-reference

This layering structure is implicit in cipher v12's perspective rule (CN ≤ 6 → 2D Thomson; CN ≥ 7 → 3D fill). The CN cutoff is the boundary between layers 2 (8 nodes) and 3 (20 nodes) of this magic-number ladder. Cipher v12 was already organizing predictions around the same shell structure without it being named explicitly.

Test arm added: **D-9 magic-number scaling sweep** (sweep node counts from 4 to 32, look for compute-capacity discontinuities at 8, 20, 28).

### Central mixer (icosidodecahedron, v1 default)

- **Geometry:** icosidodecahedron from cipher v12 catalog. 30 vertices, 60 edges, 32 faces (20 triangles + 12 pentagons). 3D polytope (no 4D-projection complications).
- **Input wiring:** each of 30 nodes → one icosidodecahedral vertex. The 10 three-fold rotation axes carry the 10 K-band-sign tracks; antipodal axis pairs carry Fib / anti-Fib sign opposition; 3 vertices per axis ring carry the 3 consecutive Fibonacci derivatives within each track.
- **Internal mode structure:** icosidodecahedral mode spectrum does the mixing. Antipodal-axis Fib/anti-Fib pairs cancel common-mode at the axis level; surviving asymmetric component propagates into the mixer interior. Cross-K-band interference between non-antipodal axes is the compute output.
- **Output readout:** subset of 30 vertices, or interior probes at face centers (32 candidate readout points: 20 triangular face centers + 12 pentagonal face centers). Programmable.
- **Why not 24-cell:** 4D polytope can only be physically fabricated as 3D projection; "4D character" claim hard to validate empirically. Icosidodecahedron is 3D-native, no projection ambiguity, and its symmetry structure (10 three-fold axes) carries exactly the 5-K-band × 2-sign structure we need.
- **Alternative tested in D-8 sweep:** 24-cell projection retained as a test arm to empirically check if 4D-character provides differentiation beyond icosidodecahedral mixing. If yes, future v2/v3 could revisit; if no (D-5 falsifier triggers), icosidodecahedron is the durable choice.

### Programming = activation + readout pattern

The architecture is **physically fixed but operationally programmable.** Programming consists of:

1. **Which nodes activate** (input pattern across 30 nodes)
2. **Which mixer ports receive** (subset of 30 icosidodecahedron vertices accepting input)
3. **Which mixer ports/probes are read** (output subset)
4. **Activation sequencing in time** (temporal coding)

The compute substrate is FIXED at fabrication. The "instructions" are which subsets of inputs/outputs are used at each compute cycle.

## Operational principles

### Photon flow per compute cycle

1. Photons enter selected input nodes at chosen entry ports
2. Each node's lattice resonates at its K-banded frequency, modulated by photon entry pattern
3. Each node's sensor probes read amplitude pattern at lattice sites
4. Sensor outputs propagate to assigned icosidodecahedron vertices (each node wires to one of the 30 vertices, with antipodal-axis-ring placement carrying the Fib / anti-Fib sign opposition per K-band)
5. At each antipodal axis-ring pair, common-mode signal cancels at the axis-pair level; surviving asymmetric components propagate into the mixer interior
6. Surviving differential signals from all 5 K-band axis-pairs interfere inside the icosidodecahedron mixer (10 axes / 5 antipodal pairs / 5 K-bands)
7. Interference pattern reads at output vertex subset (or interior face-center probes; see "Output readout" below)
8. Output vector = the compute answer

### Sweet-spot operation

Per finding 58_v2:
- Cluster Q chosen so operation lives at ENAQT sweet spot (intermediate decoh, empirically supported at 63.9% prevalence)
- Cell-scale: GHz with Q ~ 100 (typical for our pilot cavities at mid decoh)
- Loss high enough that distinct mode patterns don't drift; low enough that mode amplitudes persist past compute window

### Recurrent operation (optional v3)

Mixer output can feed back into input nodes (modulating photon entry amplitude per node), creating a recurrent loop. The system relaxes to a fixed-point attractor — Hopfield 1982 result: symmetric coupling matrices guarantee convergence. Bilateral mirror is symmetric by construction, so stability comes for free. Bounce timescale must be tuned relative to cluster Q.

## Comparison to alternative architectures

| Feature | A (feedforward) | B (A + lateral + feedback) | C (FIC, single chamber) | **D (icosidodecahedron + Fib/anti-Fib + magic-hierarchy)** |
|---|---|---|---|---|
| Discrete cells? | Yes | Yes | No | Yes (30 nodes v1; 20/24/60 alternative depths) |
| Functional layers | 3 | 4–5 | 0 | 2 (nodes + mixer), 3 with feedback; vertical-hierarchy growth available post-v1 |
| Internal lattice in cells? | No | No | N/A | Yes (photonic crystal); cipher v12 heterogeneous per node in v1 |
| Differential pairs | None | Lateral inhibition (cell scale) | None | Intrinsic via antipodal axis-rings (5 K-band pairs in v1) |
| K-nacci ladder role | Optional scale ordering | Optional scale ordering | Internal mode physics | Track partitioning across 10 three-fold axes (5 K-bands × 2 signs) |
| Sign opposition | No | Implicit in negative lateral | No | Explicit (Fib/anti-Fib π phase, antipodal-axis-ring placement) |
| Cipher v12 role | Per-cell shape | Per-cell shape | Chamber shape | Per-node (shell + interior lattice) + mixer shape — 60 cipher selections total in v1 |
| Recurrent dynamics | No | Via feedback | No | Optional via mixer→nodes loop |
| Fabrication complexity | Array of N cells | N cells + lateral wiring + feedback paths | One precise chamber | 30 nodes (PhC heterogeneous interior, 60 cipher selections) + one icosidodecahedron mixer; nested precision across shell-scale + lattice-scale |
| Compute density limit | Cell count | Cell count | λ/2 spatial bins | Node count × K-band × interference modes (5 K-bands × 6 nodes/K-band-pair in v1) |
| Engineering risk | Moderate | High | Moderate (one big shape) | High (multi-scale precision + 60-design heterogeneous fab; 4D-projection risk applies only to D-8 test arm) |
| Interpretability | Per-cell readout | Per-cell + neighborhood | Field probe pattern (harder) | Per-vertex differential output (30 vertices), per-face interior probes (32 candidate readout points) |

## Engineering challenges (D-specific)

### Multi-scale fabrication precision
- Outer cluster shell: cm precision
- Interior photonic crystal lattice: sub-mm precision (λ/2 at GHz ~ 1.5 cm; for higher frequencies, mm or below)
- Icosidodecahedron mixer: dependent on operational frequency; cm-scale for GHz; 3D-native, no projection ambiguity
- Combined: nested precision across two scales per node, plus mixer

### 60-cipher-selection-per-architecture heterogeneous-interior fab
v1 commits to cipher v12 picking BOTH the outer shell AND the interior-lattice constituent per node (heterogeneous interior, per the "Default v1: 30-node icosidodecahedron" lock-in). Across 30 nodes this is 60 distinct cipher selections (and up to 60 distinct fabricated geometries). Per the K-band-sign symmetry of the icosidodecahedron, antipodal axis-ring pairs share the same shell+interior selection but with π-phase-inverted drive — so the *distinct-design* count is 15 (one per K-band-sign-track-node-index triple) × 2 phase variants = 30 nodes, but only 15 distinct designs + 1 mixer = 16 distinct fabricated parts. The cipher-selection complexity is the load-bearing fab challenge T-19 P4 directly tests; if T-19 P4 fails, the heterogeneous-interior commitment is re-opened (Decision 1 returns to "homogeneous v1") and the design count collapses to ~5 (one per K-band shell archetype) + 1 mixer.

### 4D → 3D projection fidelity (D-8 test arm only, NOT v1)
The depth-4 24-cell draft is a 4D regular polytope; fabricating it requires its 3D projection (cuboctahedral shadow). The "4D character" — what distinguishes 24-cell from cuboctahedron — survives projection as additional coupling channels among the 24 vertices beyond what 3D cuboctahedral symmetry alone provides. Whether this differentiation is sufficient to make 24-cell empirically distinct from cuboctahedron is the **D-5 / D-8 component test question**, NOT a v1 production concern. The icosidodecahedron v1 mixer is 3D-native and bypasses this challenge entirely.

### Differential pair matching
For antipodal axis-ring common-mode rejection to work, antipodal nodes must be fabricated identically within tolerance ≪ wavelength. At GHz, this means ~1 mm matching. Achievable with current fab but constraint we don't have in C. In v1, this constraint applies to 5 axis-ring pairs (10 axis-rings × 3 nodes per ring = 30 nodes, paired antipodally for sign opposition).

### Bounce-timescale tuning
If recurrent loop is included (v3), bounce period must be commensurate with cluster Q's response time. Too fast = no settling; too slow = compute throughput drops. Engineerable but constraint.

### Sensor probe extraction
Each node has 5–10 internal probes reading lattice-site amplitudes. Reading these without disturbing the field is the same problem as cQED measurement — well-studied in literature but non-trivial fab.

## Test plan (component-wise validation)

> v1 component tests D-1 through D-7 use the icosidodecahedron mixer (30 vertices, 10 three-fold axes, 5 antipodal axis-pairs). D-8 is the 4D-projection sweep arm comparing the depth-4 24-cell against the icosidodecahedron. D-9 is the magic-number scaling sweep (vertical-hierarchy axis).

### D-1: Single node, isolated — **producer description: `tests/test_t19_description.md` (T-19, PRE_REGISTERED 2026-05-16)**
- One cluster, photonic-crystal interior, 3 entry ports, 8+ sensor probes
- Common broadband noise drive (T-18B style)
- Three sweep arms: 19a (shell only) / 19b (shell + homogeneous hex) / 19c (shell + cipher-picked heterogeneous interior)
- Measure: sensor amplitude vector vs input port pattern; per-port cross-spectrum; multi-scale spectrum (shell + lattice peaks)
- Question: does cluster encode input port pattern in sensor vector?
- Question: does cipher v12 heterogeneous interior outperform homogeneous hex?
- Question: is encoding stable across decoh sweep (ENAQT sweet-spot verification per finding 58_v2)?
- Validation gate: cipher v12 should predict the node's eigenpeak within FFT resolution; bimodal spectrum confirms multi-scale resonance claim.

### D-2: Single node → mixer (no differential)
- One D-1 node → one vertex of icosidodecahedron mixer
- Mixer has 30 vertices but 29 are inactive
- Measure: mixer output vector for various single-node inputs
- Question: does mixer's mode structure produce useful output diversity?
- Validation gate: outputs at different mixer vertices should differ; icosidodecahedron isn't just acting as a passive distribution network.

### D-3: Bilateral differential pair via icosidodecahedron antipodal axis-rings
- Two nodes (Fib + anti-Fib at K=2) → two vertices on antipodal three-fold axis-rings of the mixer
- Apply common-mode signal: should cancel at the axis-pair level
- Apply differential signal: should propagate into mixer interior
- Question: common-mode rejection ratio achievable?
- Validation gate: ≥20 dB CMRR for the differential pair primitive to be useful.

### D-4: Single K-band activated, 3-node track (Fib) + 3-node antipodal track (anti-Fib)
- 6 nodes (3 Fib + 3 anti-Fib at K=2) → 6 vertices forming one antipodal three-fold-axis pair (one K-band orbit)
- 24 vertices inactive
- Measure: 6-node compute outputs
- Question: do the 3 differential pairs within a single K-band compute independently or interactively?
- Validation gate: configurable compute across the 3 pair channels.

### D-5: 5 K-bands, simultaneous (v1 full activation)
- All 30 nodes active
- Measure: full icosidodecahedron output mode structure
- Question: does multi-K-band activation produce orthogonal compute channels (one per K) or do bands interfere?
- Validation gate: cipher v12's icosidodecahedron-mixer prediction validates against observed mode structure.
- **Falsification arm (substrate-differentiation):** D-5 also includes a polytope-differentiation sweep — icosidodecahedron-v1 compared against a non-K-band-structured 30-vertex polytope (candidates: rhombicuboctahedron 24-vertex, snub cube 24-vertex, or one of the 30-vertex Catalan duals; producer-build locks the comparison polytope). If outputs are indistinguishable, the K-band track partitioning is not what's driving compute output; reframe accordingly. The 24-cell-vs-icosidodecahedron differentiation is the SEPARATE D-8 test arm (4D-projection question).

### D-6: Recurrent loop (v3)
- Mixer output → photon-amplitude modulation back to input nodes
- Measure: relaxation dynamics; presence of stable fixed points (Hopfield-style)
- Question: associative memory capacity (how many patterns can the network store and recall)?

### D-7: Single-photon regime
- Drop to ≤ 4 K + single-photon detectors
- Test: same architecture with photon-counting readout
- Question: do all D-1 through D-5 results survive at single-photon level (quantum scaling path validation)?

### D-8: 24-cell vs icosidodecahedron 4D-projection sweep (mixer-differentiation test arm)
- Rebuild Architecture D with the **depth-4 24-cell** mixer (24 vertices, 8 tracks × 3 nodes/track, K-bands {2, 3, 5, 8} only — see "Depth-4 8-track partitioning (SUPERSEDED — D-8 test arm reference only)" above)
- Run the analogous D-1 through D-5 sequence on the 24-cell variant
- Compare against the icosidodecahedron v1 results
- Question: does the 4D-character claim of the 24-cell survive its 3D projection, AND does it produce empirically distinct compute outputs vs the icosidodecahedron?
- Validation gate: if D-8 outputs match icosidodecahedron outputs within noise across all D-1–D-5 subtests, the 4D-character claim is falsified at the substrate level, and icosidodecahedron v1 is the durable choice. If D-8 outputs differ in a way cipher v12 predicts, the 4D-projection path opens for v2 / v3 exploration.

### D-9: Magic-number vertical-hierarchy scaling sweep
- Sweep total node count across magic-number layer boundaries: 4, 8, 12, 16, 20, 24, 28, 30 (v1), 32
- Same per-node test methodology as D-1 through D-5; vary only total node count
- Question: is compute capacity a step function with jumps at 8, 20, 28 (nuclear magic numbers), or a smooth function of node count?
- Validation gate: step-function scaling validates the magic-number hypothesis (per project_magic_numbers_dimensional_confirmation); linear scaling falsifies it.
- Note: D-9 launches AFTER D-5 validates v1; D-9 is the gate for vertical-hierarchy growth (v2 = 50 nodes, v3 = 82, v4 = 126).

## Open decisions

> Decisions LOCKED 2026-05-16 are marked **LOCKED**. Remaining open decisions stay producer-build-time decisions or test-gated decisions.

1. **Hexagonal interior — homogeneous (clean PhC) or heterogeneous (cipher v12 per site)?** **LOCKED 2026-05-16: heterogeneous (cipher v12 per site) is the v1 commit.** T-19 P4 is the empirical falsifier for this commit; if T-19 P4 fails, this decision re-opens.
2. **Mixer polytope — icosidodecahedron or 24-cell?** **LOCKED 2026-05-16: icosidodecahedron v1.** 24-cell preserved as D-8 test arm. D-5 / D-8 are the empirical falsifiers.
3. **Anti-Fibonacci implementation — physical π phase shift or sign-inverted drive?** Default (still open): π phase shift at the port (simpler than sign-inverted electronics).
4. **3 nodes per track — locked.** **LOCKED 2026-05-16: 3 nodes/track is the v1 commit (not 2).** Specific 3 Fibonacci-derivative values per K still need T-19 pilot to lock.
5. **K-ladder depth — locked.** **LOCKED 2026-05-16: depth-5 ({2, 3, 5, 8, 13}) is the v1 commit.** Depth-3 and depth-6 alternatives can be revisited only after D-5 validates depth-5.
6. **Cipher selections per architecture — locked.** **LOCKED 2026-05-16: cipher v12 picks 60 selections in v1 (30 shells + 30 interior lattices, with antipodal pairs sharing selection up to π phase, so 15 distinct designs + 1 mixer = 16 distinct fabricated parts).**
7. **Mixer probe readout — vertex-only or interior probes too?** Default (still open): vertex-only v1; add interior probes (32 candidate face-center points) if D-5 shows mode structure that vertex sampling misses.
8. **Recurrent loop in v1 or defer?** Default (still open): defer to v3. Single-pass first.
9. **Operating temperature for v1 prototype?** Default (still open): 300 K (classical FDTD validates immediately). Single-photon regime in D-7 as later milestone.

## What this commits us to vs. our current K-nacci ladder

The current K-nacci ladder architecture (docs 01–04 in this directory) treats cell/cluster/region/device as scale-progressive layers, each performing similar resonance compute at a larger scale. D treats nodes/mixer as functionally differentiated — nodes do resonance sensing, mixer does interference compute.

**These don't have to compete.** The K-nacci ladder describes resonance math within a layer (how nodes' geometries inherit Fibonacci recurrence at different scales). D describes the system-level functional organization (what each layer does). They're orthogonal structuring principles. The K-nacci ladder INFORMS D's node design (which K assigns which band to which node) without conflicting with D's overall structure.

Practical implication: if D validates empirically, the current ladder docs (01–04) get reframed as "K-nacci is the within-layer math; D is the cross-layer functional design." Both stay.

## What this would establish if validated

1. **Differential compute primitive at GHz substrate.** Common-mode rejection IC analog at electromagnetic scale, not electronic. Patentable as novel substrate primitive.
2. **K-nacci ladder as compute organization principle.** Not just a math curiosity from cipher v12; the actual physical organizing structure of a compute device.
3. **Photonic crystal cluster as basic compute unit.** Multi-scale resonance per node — chamber scale + lattice scale simultaneously.
4. **Quantum scaling path validated at substrate level.** Same architecture works at 300 K and 100 mK with no architectural change, only detector swap.
5. **Per [[project_gwc_nature_information_paradigm]]:** demonstrates that nature's information paradigm (combinatorial fingerprint encoding, hierarchical pattern matching, geometric scaffold, sign opposition) can be engineered in physical substrate without imitating biology directly.

## What this would reframe (or falsify) if it failed

1. **If T-19 (D-1) fails (cipher v12 per-node prediction misses by > 5%, or heterogeneous interior doesn't outperform homogeneous, or ENAQT sweet spot doesn't manifest, or no multi-scale resonance):** Architecture D's compute primitive doesn't work as designed at the single-node level. Downstream D-2–D-9 do NOT launch. See `tests/test_t19_description.md` F1–F5 for specific failure-mode handling. v1 may need to fall back to homogeneous interior (Decision 1 re-opens) or to single-cavity (no PhC) per-node geometry.
2. **If D-3 fails (CMRR < 20 dB):** physical-mirror differential at GHz isn't achievable; fall back to digital subtraction (violates analog-purity constraint), or revise architecture toward C (no differential).
3. **If D-5 fails (icosidodecahedron mixer not distinguishable from its non-magic-structure counterpart):** the K-band orthogonality claim doesn't hold; reframe as scale-progressive (current ladder docs) only.
4. **If D-4 fails (K-band channels not independent):** K-nacci ladder doesn't organize compute orthogonally; reframe as scale-progressive (current ladder docs) only.
5. **If D-7 fails (single-photon regime doesn't reproduce D-1 through D-5):** quantum scaling path is broken; architecture is classical-only.
6. **If D-8 fails to differentiate 24-cell from icosidodecahedron (or both fail to differentiate from cuboctahedron):** the 4D-character claim of the 24-cell doesn't survive 3D projection; cipher v12's 4D ratings are interpretive only at the substrate level. v1 (icosidodecahedron) remains the durable choice; the 24-cell arm is retired as production-irrelevant.
7. **If D-9 fails to show step-function compute-capacity scaling at magic-number boundaries:** vertical-hierarchy growth (v2 = 50 nodes, v3 = 82, v4 = 126) loses its empirical grounding; the architecture stops at v1 (30 nodes) and the magic-number-layering claim is reframed as classificational only.

## Sources

- Photonic crystals: Yablonovitch 1987 Phys Rev Lett 58:2059; Krauss 2003; Notomi 2008 Rep Prog Phys 73:096501
- 24-cell geometry: Coxeter 1973 *Regular Polytopes* 3rd ed.; Conway & Sloane 1988 *Sphere Packings* (24-cell as kissing-configuration)
- Differential pair compute: Razavi 2001 *Design of Analog CMOS Integrated Circuits* ch. 4
- Hopfield 1982 *PNAS* 79:2554 (recurrent associative memory)
- ENAQT mechanism: Plenio & Huelga 2008 New J Phys 10:113019; classical analog established today, finding 58_v2_t18a_raw_spectra
- TLT dimensional ladder: paper_sections_X_XI_XII.txt; K-nacci RG flow physics/knacci_rg_flow.md
- Cipher v12 validation: finding 61_cipher_v12_5_pilot_validation
- Coupling-angle framework: physics/c_potential_metric.md (R-12), physics/coupling_angles_reconciliation.md (R-15)

## Cross-references to memory

- [[project_gwc_nature_information_paradigm]] — foundational thesis
- [[project_harmonic_compute_paradigm_clean_room]] — analog-purity constraint
- [[project_biology_as_compiler_template]] — compute idiom alignment with biology
- [[project_meta_fibonacci_cycles]] — K-nacci recurrence math
- [[project_glass_plasma_coupling_node]] — plasma phasing as feedback substrate
- [[project_drive_comb_subtraction_t18a_reversal]] — drive-harmonic-comb subtraction primitive enables peak readout
- [[project_completion_latch_primitive]] — memory primitives discussion

## Discussion log

This document is the product of conversation in `questions.txt` discussion turns 5–9 (2026-05-15 → 2026-05-16):
- Turn 5: cryo conditions and quantum scaling path
- Turn 6: biological compute mechanisms (no interpretation)
- Turn 7: ENAQT, analog purity, noise as resource
- (Turn 8 implicit): peak-based vs heatmap-based readout; cipher v12 already does peak readout
- (Turn 9 implicit): architectures A/B/C/D proposed and evaluated; user proposed Architecture A (cell/receptor/mixer); Claude proposed B (A + lateral + feedback); Claude proposed C (FIC, single chamber); user proposed D (photonic-crystal cluster + 24-cell mixer + bilateral); user added Fib/anti-Fib track structure

### 2026-05-16 — Architecture D v1 lock-in (icosidodecahedron + cipher-per-node + 3-nodes/track)
Major decisions LOCKED:
1. **Mixer polytope → icosidodecahedron (30 vertices, depth-5 K-ladder).** Earlier depth-4 24-cell draft retired to D-8 test arm reference; loses K=13 inclusion and the 5D-regime ceiling.
2. **3 nodes per track (not 2).** Genuine 3-point Fibonacci comb per track, not just an edge.
3. **Cipher v12 picks BOTH shell AND interior lattice per node (heterogeneous interior).** 60 cipher selections total; 16 distinct fabricated parts (15 node designs + 1 mixer) due to antipodal-pair phase-sharing.
4. **Magic-number layering established as the vertical-hierarchy growth axis** (post-v1): v1 (30) → v2 (50) → v3 (82) → v4 (126). Orthogonal to the horizontal-precision axis (more nodes/track within a layer).
5. **T-19 pre-registered as the D-1 producer-build target.** Validates the single-node compute primitive before any mixer / multi-node / bilateral / hierarchical scaling. T-19 description: `tests/test_t19_description.md`.
6. **D-8 test arm added:** 24-cell-vs-icosidodecahedron comparison, retains the depth-4 draft for empirical comparison.
7. **D-9 test arm added:** magic-number scaling sweep (4 → 32 node count), step-function vs linear scaling.

Companion artifacts:
- Finding 58_v2_t18a_raw_spectra — empirical ENAQT support
- Finding 61_cipher_v12_5_pilot_validation — cipher v12 80% validation
- physics/knacci_rg_flow.md — K-nacci recurrence derivation
- **tests/test_t19_description.md** — D-1 producer pre-registration (2026-05-16)
