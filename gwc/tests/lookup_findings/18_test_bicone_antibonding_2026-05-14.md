# 18 — Bicone × Bicone Near-Field: Antibonding Mode Test

**Date:** 2026-05-14
**Pre-registration:** `tests/pending.md` § 3b (bicone × bicone near_field DC-collapse follow-up).
**Triggering reviews:** `13_lit_review_cavity_coupling_2026-05-14.md` (Agent B); `14_lit_review_photon_trap_tunnel_2026-05-14.md` (Agent C).

---

## Question

The 2026-05-13 comprehensive JJ pull reported a single-peak / DC-locked result for bicone × bicone near_field: `magnitude_ratio ≈ 1.0003` and `joint_spectrum_summary.centroid_hz ≈ 27 MHz`. Boriskina photonic-molecule theory `[ref:boriskina-2010]` predicts a bonding + antibonding doublet (2κ split) for two evanescently-coupled cavities. We see a singlet. Three candidate explanations:

- **(i) Antibonding present but below readout sensitivity** (low-Q antibonding, swamped by the bonding peak).
- **(ii) Readout aperture sits at the symmetry-plane node** (geometric blind spot — antibonding has a node at midplane).
- **(iii) Genuinely non-CMT regime** (dynamics outside coupled-mode theory's validity); aligns with Smith-Boyd CRIT-like absorption-cancellation `[ref:smith-boyd-2004]` flagged by Agent C.

This doc resolves which.

---

## Pickle inspection — what's actually stored

Pickle source: `/root/rhetroiluso/prometheus_research_group/geometric_wave_compute/data/2026_05_14_pull/jj_fingerprints.pkl` (list of 682 dicts, NOT a DataFrame). Built by `data/2026_05_14_pull/build_dataframe.py` from `results_test_jj/<config_id>/{meta.json, derived_fingerprint.json}`.

Fields per record: scalar fingerprints (`magnitude_ratio`, `joint_total_energy`, …), spectrum summaries (`joint__centroid_hz`, `joint__entropy_bits`, …), top-30 Prony peaks (`joint_top_peaks`, `singleA_top_peaks`, `cell_A_top_peaks`, …). **No spatial fields. No time-domain traces.**

**However**, the per-config result *directories* (sibling to the pickle) contain ancillary `.npy` arrays that the pickle drops:

```
results_test_jj/bicone+bicone__near_field_c2__dA30_dB30__fA750_fB0750/
  freqs.npy            (1945,)
  joint_spectrum.npy   (1945,)        # mid-probe spectrum
  global_spec.npy      (7, 1945)      # 7 spatial readouts!
  vert_spec_A.npy      (10, 1945)     # per-vertex (10 verts) inside cavity A
  vert_spec_B.npy      (10, 1945)
  baselineA_joint.npy, baselineA_vert.npy   # single-cavity-A reference
  baselineB_joint.npy, baselineB_vert.npy
```

`global_spec` has **seven** spatial readout points — confirmed via `tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` lines 425–431:

| `g[i]` | Coordinates `(x, y, z)` in 128³ grid | Position relative to symmetry plane (x = 64) |
|---|---|---|
| `g[0]` | (64, 64, 64) | **MID-PLANE center** (in the gap) |
| `g[1]` | (32, 64, 64) | OFF-plane, deep in cavity A (far wall) |
| `g[2]` | (96, 64, 64) | OFF-plane, deep in cavity B (far wall) |
| `g[3]` | (64, 32, 64) | MID-PLANE, off-axis −Y |
| `g[4]` | (64, 96, 64) | MID-PLANE, off-axis +Y |
| `g[5]` | (64, 64, 32) | MID-PLANE, off-axis −Z |
| `g[6]` | (64, 64, 96) | MID-PLANE, off-axis +Z |

**Path A applies** — multi-position spatial readouts already exist; no re-simulation needed. An antibonding mode (anti-symmetric under x → 128 − x) would have a node at all 5 on-plane probes (g[0], g[3]–g[6]) and finite amplitude at the 2 off-plane probes (g[1], g[2]). We can detect it directly.

`vert_spec_A`/`vert_spec_B` are 10 probes inside each cavity at vertex positions (bicone has 2 z-axis apexes + 8 equatorial verts, all at `0.85·R` from center).

---

## Method

For each bicone × bicone near_field config (50 total), define an **antibonding-signature ratio**:

```
R_ab(f) = (g[1](f) + g[2](f)) / (2 · g[0](f) + ε)
```

R_ab → ∞ at antibonding frequencies (mid-plane node, finite off-plane amplitude).
R_ab → 0 at bonding frequencies (mid-plane antinode, weaker off-plane field).
R_ab ≈ 1 means roughly equal — non-distinct or non-coupled.

Filter on `g[1]+g[2] > 0.001 × max(g[1]+g[2])` to suppress noise-floor false positives. Frequency resolution `Δf = 39–55 MHz` per bin (depends on `steps_used`). Range 0–76 GHz.

We focus on the two **fully symmetric-drive configs** (`decoh_A = decoh_B = 0.3`, `f_A = f_B = 1.125 GHz = 0.75·f₀`), which are the cleanest test of CMT bonding/antibonding splitting:

- `bicone+bicone__near_field_c2__dA30_dB30__fA750_fB0750` (gap = 2 cells)
- `bicone+bicone__near_field_c8__dA30_dB30__fA750_fB0750` (gap = 8 cells)

Asymmetric-drive configs (decoh or f mismatch) are checked as cross-references.

---

## Results

### 1. The "27 MHz singlet" is a centroid artifact, NOT a real mode

`joint_spectrum_summary.centroid_hz` is the spectrum-amplitude-weighted mean frequency over the FULL 0-76 GHz band (engine source: `test_jj_fibonacci_stack.py` lines 645–683). Inspecting the symmetric c=2 case:

| bin | freq (MHz) | joint spectrum |
|---|---|---|
| 0 | 0.00 | **2.08 × 10⁵** |
| 1 | 54.98 | **6.29 × 10⁴** |
| 2 | 109.97 | 5.38 × 10² |
| 3 | 164.95 | 33.96 |
| 20 | 1099.66 | 562.9 |
| 23 | 1264.61 | 631.9 |

`band_energy_fraction[0]` (the lowest-freq band, 0–9.5 GHz) = **0.99988**. Bin 0 (DC) alone holds 76% of total spectral energy.

The probe samples `|E(t)|` (magnitude of E-vector — see `tpu_resim_engine.field_magnitude_at`), which is intrinsically non-negative and carries a large time-mean. After the Hann-window FFT, the DC bin and its leakage skirt dominate everything. The reported "27 MHz" is just `Σ f·S(f) / Σ S(f)` pulled toward zero by the DC mass — there is no resonance there. The actual cavity-mode peaks reported by Prony (`joint_top_peaks`) live at **1.10, 1.26, 2.25, 3.35 GHz** with amplitudes 23–25 (vs the DC bin at 2 × 10⁵). The "singlet" framing was a misread of the centroid statistic.

### 2. Per-config peak detection at extended sensitivity

Symmetric c=2 case — top spectrum bins per probe (raw spectrum, no Prony cutoff):

```
MID center g[0]:    bin0=DC, bin1=55MHz leak, bin23=1.26GHz, bin20=1.10GHz, bin2=110MHz, bin21=1.15GHz, ...
OFF inside-A g[1]:  bin0, bin1, bin465=25.57GHz, bin567=31.18GHz, bin444=24.41GHz, ...
OFF inside-B g[2]:  bin0, bin1, bin465=25.57GHz, bin568=31.23GHz, bin552=30.35GHz, ...
```

The mid probe (g[0]) is dominated by low-frequency content (DC + cavity-fundamental modes near 1 GHz). The off-plane probes (g[1], g[2]) carry distinctly *different* peak structure: their strongest non-DC peaks sit at **25–31 GHz and 60+ GHz** — far above the cavity fundamental (`F_FUNDAMENTAL = c/4R = 1.5 GHz`).

### 3. Antibonding-signature scan — symmetric c=2

Top R_ab bins (filtered, sorted descending):

| bin | f (GHz) | R_ab | g[0] (mid) | g[1] (off-A) | g[2] (off-B) |
|---|---|---|---|---|---|
| 568 | 31.230 | **2.30 × 10⁴** | 2.0e-5 | 0.50 | 0.44 |
| 465 | 25.567 | **4.78 × 10³** | 5.3e-4 | 2.91 | 2.14 |
| 567 | 31.175 | **4.02 × 10³** | 1.3e-4 | 0.67 | 0.40 |
| 466 | 25.622 | 1.46 × 10³ | 3.9e-4 | 0.52 | 0.61 |
| 464 | 25.512 | 9.4 × 10² | 1.5e-3 | 1.79 | 1.02 |
| 444 | 24.412 | 4.7 × 10² | 6.0e-4 | 0.54 | 0.03 |
| 423 | 23.258 | 3.9 × 10² | 8.0e-4 | 0.37 | 0.26 |
| 1099 | 60.426 | 35 | 9.5e-3 | 0.22 | 0.45 |

**There ARE antibonding-style spatial signatures present** — but at 25–31 GHz and 60 GHz, NOT at the cavity-fundamental ~1 GHz. These are very-high-order standing waves whose half-wavelength is comparable to the cavity radius and which happen to have nodes at midplane. They are **not** the Boriskina photonic-molecule antibonding partner of the 1 GHz bonding mode.

### 4. Antibonding-signature scan — symmetric c=8 (larger gap)

Same drive, gap widened from 2 → 8 cells. Mid-probe maximum drops from 2.08 × 10⁵ to 2.01 × 10³ (100× reduction — consistent with evanescent decay across the wider gap). The high-freq antibonding-style peaks persist:

| bin | f (GHz) | R_ab | g[0] | g[1] | g[2] |
|---|---|---|---|---|---|
| 1160 | 63.78 | 3.7 × 10³ | 8.7e-5 | 0.62 | 0.03 |
| 465 | 25.57 | 3.1 × 10² | 4.7e-3 | 1.75 | 1.13 |
| 845 | 46.46 | 2.3 × 10² | 1.4e-3 | 0.59 | 0.06 |

Critically, at the cavity fundamental (~1 GHz) the c=8 case shows g[0]=5.7, g[1]=0.10, g[2]=0.15 — bonding-style only. **No new antibonding peak appeared near the fundamental as the gap widened.** A genuine bonding/antibonding doublet should narrow and become more visible at smaller coupling (larger gap → less hybridization → cleaner doublet); we see no such structure at any gap.

### 5. The bicone is the outlier — octahedron baseline shows the geometric source

For comparison, the symmetric octahedron+octahedron near_field at c=2 same drive yields:

| probe | total energy |
|---|---|
| g[0] MID center | **1.76 × 10⁻⁹** (numerical noise) |
| g[1] OFF inside-A | 123 |
| g[2] OFF inside-B | 136 |
| g[3]–g[6] MID off-axis | 35–40 each |

For the octahedron, the mid-plane center has **no field** — every probe sees real structure except g[0]. R_ab values reach ~10¹¹ at almost every off-plane peak, but this is a DIVISION-BY-ZERO artifact: there is no bonding mode pushing g[0] up, so any tiny off-plane field produces an enormous ratio. The octahedron mid-plane sits in a geometric shadow.

For the **bicone**, the mid-plane center is huge (2.08 × 10⁵, the dominant probe in the entire dataset). This is geometry-driven: the bicone vertex layout (apexes on z-axis, 8-fold equatorial ring in xy-plane) places injection vertex `v[2] = (1, 0, 0)` of cavity A pointing +X — directly into the gap, very close to the mid-probe position. Cavity B's `v[2]` also points +X — i.e., AWAY from cavity A. So the drive layout is **not mirror-symmetric** even when (f, decoh) are identical: cavity A blasts the gap, cavity B blasts away from it. The huge g[0] amplitude reflects the asymmetric driving geometry, not coupled-mode bonding.

### 6. Per-vertex spectra — both cavities respond identically

For the symmetric drive, `vert_spec_A` and `vert_spec_B` are equal at every spectral bin to better than 1% at all candidate peak frequencies (sample: bin 20 ratio = 0.9995, bin 23 = 1.012, bin 41 = 1.001, bin 61 = 1.000). This is the expected reciprocity given identical injection — but it carries no information about bonding vs antibonding character because per-vertex probes record `|E|` magnitude, not phase.

### 7. Magnitude-ratio is NOT CRIT-like

Across all 50 bicone × bicone near_field configs:

```
magnitude_ratio: count=50  min=1.000284  max=1.000301  mean=1.000292  std=5e-6
```

Across other near_field shape pairs:

| shape pair | n | mean mag_ratio | range |
|---|---|---|---|
| bicone × bicone | 50 | 1.0003 | 1.00028–1.00030 |
| octahedron × octahedron | 75 | 1.0008 | 1.00075–1.00084 |
| prism_7fold × prism_7fold | 50 | 1.0000 | flat |
| prism_11fold × prism_11fold | 50 | 1.0000 | flat |

`magnitude_ratio ≈ 1.0` means joint-system total energy = sum of single-cavity baselines (i.e. **linear superposition, no coupling-induced absorption or amplification**). The 0.03% excess for bicone (and 0.08% for octahedron) is in the *positive* direction (joint slightly *exceeds* additive). Smith-Boyd CRIT `[ref:smith-boyd-2004]` requires *destructive* cancellation: `mag_ratio << 1`. **The bicone × bicone result is not CRIT.** It's the null result for an under-coupled / negligible-coupling regime — no interference because there's essentially no inter-cavity energy exchange affecting the totals.

### Hypothesis verdict

The clean trichotomy posed by the lit review collapses once the readout artifact is removed. Restated:

- **(i) — Antibonding below readout sensitivity:** PARTIAL. There IS no antibonding mode at the cavity-fundamental ~1 GHz at any sensitivity. The mid probe has full dynamic range there and shows bonding-style structure, off-plane probes show essentially nothing at 1 GHz. So there's no missed-doublet at the relevant frequency.
- **(ii) — Symmetry-plane blind spot:** PARTIAL. The blind-spot pattern IS visible at high frequencies (25–31 GHz, 60 GHz) — those bins ARE missed by the mid probe. But these are very-high-order standing waves, NOT the doublet partner Boriskina theory predicts.
- **(iii) — Non-CMT regime:** SUPPORTED IN A DIFFERENT WAY than Agent C suggested. The 1.0003 magnitude ratio is NOT CRIT-like (CRIT would be << 1, not ≈ 1). Instead, the regime is **near-zero coupling**: the bicone-bicone separation `2R + gap` is large enough that the cavities are essentially independent. The "singlet at 27 MHz" was never a real mode — it was the centroid of a DC-dominated `|E|`-magnitude spectrum.

**Genuine verdict (none of the original three exactly):** The puzzle dissolves once the readout-aperture and centroid statistics are inspected. There is no anomalous singlet to explain. The bicone × bicone near_field is in the **uncoupled regime** for these gap widths; the photonic-molecule framework simply doesn't activate. The unique bicone signature (huge mid-probe field) is an artifact of the **asymmetric vertex-3 injection geometry** plus the bicone's apex-equator vertex layout, not coupled-mode physics.

Confidence: **HIGH** for the centroid-artifact and CRIT-misread parts; **MEDIUM-HIGH** for the "essentially uncoupled" regime conclusion (cleaner test would symmetrize the injection geometry and use a phase-preserving probe).

---

## What this changes

### For `[[project_composite_metal_glass_chamber]]` — CRIT addendum status

The CRIT addendum (`01_metallic_glass_composite_addendum_2026-05-14.md`, `03_metallic_glass_photon_harvest_composite_addendum_2026-05-14.md`, `05_photon_consumption_composite_addendum_2026-05-14.md`) was conditioned on the bicone × bicone result being in or near the CRIT regime per Smith-Boyd. **That conditioning is invalid.** The 1.0003 magnitude ratio is the *uncoupled-cavities* null result, not an absorption-cancellation signature. The CRIT-evasion strategy (load the bicone interior to break under-coupling) may still be a fine recipe, but the *motivation* needs rewording: we are not "evading CRIT" — we are "introducing coupling and loss into a system that currently has neither". The composite-chamber design is unaffected; the addendum's *reason for being* needs editing.

### For BC-Trap-Composite test design

Original prediction (per pre-reg § 3b): if (ii) is correct, off-symmetry-plane probes will reveal antibonding doublet partner at the cavity fundamental.

**Revised prediction:** Off-symmetry-plane probes (g[1], g[2]) at the cavity fundamental show ~10⁻⁴ × the mid-probe amplitude. They're not hiding an antibonding partner; they're recording the actual (very weak) field that leaked through the bicone walls. Doublet structure does NOT appear at cavity-fundamental frequencies at any of c=2, c=8 gap widths.

BC-Trap-Composite test should:
1. Symmetrize the injection geometry (use only z-axis-apex sources, NOT v[2] equator vertex which breaks A↔B mirror symmetry). Optional: drive both cavities anti-symmetrically (sig_A at v[2] of A, +sig_A at v[6] of B) to *force* antibonding excitation and check whether ANY antibonding mode is supported.
2. Add explicit phase-preserving probes (vector E_x at midplane, not just |E| magnitude) — the "27 MHz centroid" artifact is fundamentally a magnitude-detector problem.
3. Reduce the FFT-detrend or remove the sample-mean before FFT to suppress the DC dominance that buries real structure.
4. Re-baseline the predicted `mag_ratio` for the composite case against the actual (not the CRIT-misread) baseline of 1.0003.

### For `[[project_bicone_near_field_dc_collapse]]` (memory)

The memory should be revised. The bicone × bicone near_field does not show a "DC-collapse" in the photonic-molecule sense. Two facts to record:

- **Fact 1:** `centroid_hz = 27 MHz` is a measurement artifact (DC-dominated `|E|`-magnitude spectrum), not a real resonance.
- **Fact 2:** `magnitude_ratio = 1.0003` is the linear-superposition / uncoupled-regime null, not Smith-Boyd CRIT.
- **Fact 3:** The mid-probe field dominance IS real and bicone-specific, but it is driven by the asymmetric injection geometry (v[2] equatorial vertex of A points into the gap, v[2] of B points away), not by mode hybridization.
- **Open puzzle that survives:** the very-high-frequency antibonding-style signatures at 25–31 GHz and 60 GHz are real and multi-cavity-shared but un-explained — they may be the Floquet-Bloch-band-edge signatures of the gap+cavity periodic-array picture. Worth a separate test, not part of the CRIT thread.

---

## Open follow-ups

1. **Symmetrize the injection** and re-run one bicone × bicone near_field config locally (~30 min on tpu_resim engine, 3000 steps). Drop v[2] from the source list, use only the two z-axis apex vertices. If a clean bonding/antibonding doublet appears in the mid + off-plane probes, hypothesis (ii) is restored. If still no doublet, the "essentially uncoupled" verdict hardens. (BLOCKED on this session — engine modification + re-sim is outside the time-cap; flagged for next pass.)
2. **Phase-preserving probes**: the engine currently records `|E(x,y,z,t)|` (magnitude), losing all phase information about bonding vs antibonding character. A future run should record one component of E(t) (e.g. E_z) at each probe, allowing complex spectra (sign changes across midplane = antibonding signature directly, no R_ab gymnastics).
3. **Detrend before FFT**: subtract the time-mean of `|E(t)|` per probe before windowing. This will suppress the DC bin and recover the actual cavity-mode peak structure for `centroid_hz` and `bandwidth_hz` statistics. Recommended for next pull's `analyze.py`.
4. **Investigate the 25–31 GHz off-plane peaks** — they are real, present in both bicone and octahedron systems, gap-width-sensitive, and have antibonding-like spatial signatures. Possibly Floquet-Bloch band-edge features of the cavity-pair-as-periodic-unit. Independent thread; not part of CRIT.
5. **Re-issue corrected prereg outcome** — `tests/pending.md` § 3b should be marked CLOSED with a verdict pointer to this doc. The pre-registered hypothesis trichotomy (i / ii / iii) is replaced by the trichotomy being miscalibrated against the actual physical regime.

---

## Sources

- `[ref:smith-boyd-2004]` — Smith, Chang, Fuller, Rosenberger & Boyd, *Coupled-resonator-induced transparency*, Phys. Rev. A 69, 063804 (2004). Cited here to clarify that the CRIT regime requires `mag_ratio << 1`, which is not what the bicone × bicone data show.
- `[ref:boriskina-2010]` — Boriskina, *Photonic Molecules and Spectral Engineering*, Springer (2010). Cited as the source of the bonding/antibonding doublet prediction we tested for and did not find at the cavity fundamental.
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` — `tests/test_jj_comprehensive_2026-05-13.md`. Original "DC-collapse" claim re-interpreted here as a centroid-statistic artifact + asymmetric-injection geometric effect.
- Internal sources (no slug needed):
  - `data/2026_05_14_pull/jj_fingerprints.pkl` — pickle inspected; structure documented above.
  - `data/2026_05_14_pull/results_test_jj/bicone+bicone__near_field_*` — per-config NPY arrays (50 dirs).
  - `tpu_resim_2026_05_09/test_jj_fibonacci_stack.py` — engine source. `global_probes` definition (lines 425–431); `spectrum_summary` definition (lines 645–683); `near_field_pair` build (lines 341–359); injection layout (lines 433–438).
  - `tpu_resim_2026_05_09/cipher_candidate_verts.json` — bicone vertex coordinates (10 verts: 2 z-axis apexes + 8-fold xy-equator ring).
  - Lit review predecessors: `13_lit_review_cavity_coupling_2026-05-14.md` § G; `14_lit_review_photon_trap_tunnel_2026-05-14.md` § Q3 + table row 1.

### To add to BIBLIOGRAPHY.md

None — all cited refs already slugged. **Bibliography map updates needed:**

- `[ref:smith-boyd-2004]` `Used in:` — append `18_test_bicone_antibonding_2026-05-14.md`
- `[ref:boriskina-2010]` `Used in:` — append `18_test_bicone_antibonding_2026-05-14.md`
- `[ref:gwc-test-jj-comprehensive-2026-05-13]` `Used in:` — append `18_test_bicone_antibonding_2026-05-14.md`
