# Prism single-cavity spectral & heatmap inventory — 2026-05-14

**Source:** today's prism-extended JJ pull confirmed a drive-invariant Chebyshev `2·cos(2π/N)` lock at the **paired-cavity** level ([ref:gwc-test-jj-prism-extended-2026-05-14] §1b, §5). Question: do we have **single-cavity** spectral data / heatmaps for prism_5/7/11/13fold to compare?

**Headline:** the data is there. Nearly all single-cavity heatmap assets exist on disk; most are linked from `master.json`. Two real gaps: (1) `master.json` does not index the existing 21-step sweeps in `geometric-library/data/sweep/` (no `sweep_manifest.json` was produced); (2) no `heatmap_mismatch` is populated for any prism/antiprism entry even though raw mismatch data exists for 36 N-fold targets. **No generation was needed this pass.**

---

## 1. Inventory

`master.json` has **138 prism/antiprism entries across 12 families**. Field-coverage:

| field | present | null | absent |
|---|---:|---:|---:|
| `images.heatmap_static` | 130 | 8 | 0 |
| `images.heatmap_pulsed` | 136 | 2 | 0 |
| `images.heatmap_rotational` | **138** | 0 | 0 |
| `images.heatmap_mismatch` | 0 | **138** | 0 |
| `images.mip_xy/xz/yz` | 136 | 2 | 0 |
| `images.heatmap_hires_*` | 0 | 0 | **138** |
| sweep-link field (any name) | 0 | 0 | **138** |

Per the eight target shapes the user named:

| shape | master rows | sweep webps on disk | sweep linked? | rot raw | mismatch raw | static hm | pulsed hm | rot hm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| prism_5fold (h=0.3/0.7/1.1) | 3 | 3×84 | NO | 3 | 12 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| prism_7fold (h=0.3/0.7/1.1) | 3 | 3×84 | NO | 3 | 6 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| prism_11fold (h=0.3/0.7/1.1) | 3 | 3×84 | NO | 3 | 6 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| prism_13fold (h=1.1 only) | 1 | 1×84 | NO | 1 | **0** | NULL | NULL | Y |
| antiprism_5fold | 3 | 3×84 | NO | 3 | 6 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| antiprism_7fold | 3 | 3×84 | NO | 3 | 3 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| antiprism_11fold | 3 | 3×84 | NO | 3 | 3 | Y/Y/Y | Y/Y/Y | Y/Y/Y |
| antiprism_13fold (h=1.1 only) | 1 | 1×84 | NO | 1 | **0** | NULL | NULL | Y |

Each sweep dir = **42 JSON + 42 webp = 84 files** (21 steps × {3D drive, 4D drive}). JSON = per-step aggregates (concentration, anisotropy, peak_count, hotspot_count, total_energy, t). webp = cross-section heatmap panel.

Older single-instance entries (`Trigonal Prism` id 7, `Square Antiprism` id 11, `Tricapped Trigonal Prism` id 13, `Bicapped Square Antiprism` id 14) are foundational with full coverage; a few have null `heatmap_static` because generated via rotational run only.

---

## 2. Gap analysis

Ranked by leverage:

1. **No `sweep_manifest.json` for `geometric-library/data/sweep/`.** All 602 sweep subdirs exist with full webp + JSON, but `master.json` has no field pointing at them. Website can't show per-step sweep panels. Highest impact, cheapest fix (manifest builder; no FDTD recompute).
2. **`heatmap_mismatch` null for all 138 prism/antiprism rows** even though `fdtd_results_mismatch/` has 36 prism JSONs covering prism+antiprism 5/7/11fold. Existing `generate_full_sweep_heatmaps.py` can render these directly.
3. **prism_13fold + antiprism_13fold have no mismatch / static raw / static / pulsed heatmap.** Late additions (ids 454-455), rotational + sweep only.
4. **No hires (128³/192³) for any prism beyond trigonal/hexagonal/square-antiprism.** N=5/7/11/13 never made it into a hires sweep.

**Brief claims to retract:** "ALL show `has_heatmap=False`" is doubly wrong: (a) `master.json` has no `has_heatmap` field; (b) `images.heatmap_*` fields are 130/136/138 populated for static/pulsed/rotational. The zero-coverage cells are `heatmap_mismatch` and the missing sweep-link. Sweep webps already exist for every named target.

---

## 3. What was generated

**Nothing.** Step-2 routed to no-op: requested heatmaps already exist on disk; the gap is in `master.json` linking, which the brief forbids touching by hand. Scratch scripts in `/tmp/inv_*.py` produced the tables and cross-check below.

## 4. What's still missing — cost to close

| gap | scope | est. work | wall-clock |
|---|---|---|---|
| `sweep_manifest.json` builder + master.json sweep field | 602 dirs to index, 138 prism rows updated | ~60-line script, 1 test entry, bulk run | ~30 min code + ~2 min run |
| Mismatch heatmaps for prism+antiprism 5/7/11fold (36 JSONs) | 36 entries × 3 panels | reuse `generate_full_sweep_heatmaps.py` cross-section render → `images/heatmaps/mismatch/` | ~5 min |
| prism_13fold + antiprism_13fold static + pulsed FDTD raw | 2 shapes × 1 height × 1 grid | re-run FDTD at 64³ static + pulsed locally | ~30 min total |
| Hires (128³/192³) for prism N=5/7/11/13 | 8 shapes × 2 grids | HPC-class; defer (Hetzner load 8.00) | hours |

The mismatch-heatmap generator is the single highest-value, lowest-cost item.

---

## 5. Single-cavity vs JJ pair: Chebyshev cross-check

JJ-pair finding ([ref:gwc-test-jj-prism-extended-2026-05-14] §5): dominant peak-spacing ratio at prism N is `2·cos(2π/N)` (second-order Chebyshev), not `2·cos(π/N)`.

**Aggregate sweep metrics** too coarse for `2·cos(2π/N)` directly (peak_count saturates at FFT bin count). Median peak_count is monotone but not Chebyshev-shaped: 5fold 651 → 7fold 751 → 11fold 817 → 13fold 949 (3D drive); slope ~+30/N.

**`master.json` `eigenvalue_ratios` (single-cavity, h=0.3 thin prism)** is more interesting:

| N | shape | eig_ratios (h=0.3) | `2·cos(2π/N)` | `1/[2·cos(2π/N)]` | match? |
|---:|---|---|---:|---:|---|
| 5 | 5-Prism h=0.3 | [0.59, 0.59] | 0.618 | 1.618 | **0.59 ≈ 0.618 (Chebyshev) within 4.5 %** |
| 7 | 7-Prism h=0.3 | [0.59, 0.59] | 1.247 | 0.802 | no (0.59 not near either) |
| 11 | 11-Prism h=0.3 | [0.59, 0.59] | 1.683 | **0.594** | **0.59 ≈ 0.594 (1/Chebyshev) within 1 %** |
| 13 | 13-Prism h=1.1 only | [0.384, 0.384] | 1.771 | 0.565 | no |

The `0.59` value reappears at h=0.3 for N=5, 7, 11. For N=5 it sits on Chebyshev (0.618); for N=11 it sits on `1/Chebyshev` (0.594). Same scalar, opposite sides — the Chebyshev curve crosses 0.59 at exactly two N-values ({5, 11}). For N=7 neither side is near 0.59. **The thin-prism eigenvalue ratio is one place single-cavity data partially echoes the JJ-pair Chebyshev story — not a clean ladder, but a scalar landing on two points of the curve.** Cleaner test needs per-mode peak frequencies from raw FDTD volumes (`fdtd_results_phase2/fdtd_109_prism_5fold.json` etc., 40k tokens each — out of scope here).

The h=0.7 and h=1.1 entries collapse to `[0.99, 0.99]` and `[1.0, 0.5848]` regardless of N — degenerate symmetric-mode signatures. Lock physics lives in the thin-prism limit.

---

## 6. Recommendation

1. Don't regenerate sweep heatmaps — they exist.
2. Build `sweep_manifest.json` over the 602 dirs (the action that unlocks the data).
3. Generate prism mismatch heatmaps from the 36 existing raw JSONs (~5 min).
4. Defer hires (128³/192³) for prism N≥5 until Hetzner load drops.
5. For the Chebyshev test: extract per-mode peak frequencies from `fdtd_results_phase2/fdtd_*_prism_*fold.json` and compute the actual peak-spacing ratio. That confirms or falsifies the single-cavity Chebyshev hypothesis cleanly.

---

## Sources

- [ref:gwc-test-jj-prism-extended-2026-05-14] — JJ-pair Chebyshev lock; BW ladder; 7fold/11fold near_field CV.
- [ref:gwc-test-jj-comprehensive-2026-05-13] — original 418-config analysis with (now-corrected) `2·cos(π/7)` label.
- `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json` — 619 entries, 138 prism/antiprism.
- `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/sweep/` — 602 dirs × 84 files.
- `/root/rhetroiluso/project_prometheus/research_data_raw/cipher_v12/{fdtd_results, fdtd_results_pulsed, fdtd_results_rotational, fdtd_results_mismatch, fdtd_results_phase2, fdtd_hires_*}/` — raw FDTD source.
- `/root/rhetroiluso/project_prometheus/heatmaps/{generate_sweep_heatmaps.py, generate_full_sweep_heatmaps.py, integrate_new_sweep_shapes.py}` — existing pipeline; can render missing mismatch heatmaps unchanged.
- `[[project_hpc039_heptagonal_resonance]]` — single-cavity {7}-fold self-resonance (2.7 % vs 8-56 %); same N-dependent lock thesis at single-cavity scale.
- `[[project_internal_geometry_discovery]]` — 7D fingerprint; cross_sections are the `images.heatmap_*` substrate.

## To add to BIBLIOGRAPHY.md

- New internal slug `[ref:gwc-test-jj-prism-extended-2026-05-14]` (already added in this pass).
- `Used in:` for `[ref:gwc-test-jj-comprehensive-2026-05-13]` updated.
