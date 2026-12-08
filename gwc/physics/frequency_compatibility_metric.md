# Frequency Compatibility Metric — R-13

> The second axis of the 2-axis coupling prediction surface (the first is spiral angle Δθ from R-12). Decoupled from R-12; defines whether two shapes' frequency spectra "agree" independent of their spiral position.

## Choice (with rationale)

**Primary metric:** **K-nacci-ratio match score** for the dominant-peak frequencies.

```
compat_freq(A, B; K) = exp( −min_n |log(F_B / F_A) − n · log(τ_K)|² / σ² )
```

where:
- `F_A`, `F_B` are the dominant peak frequencies of shapes A, B at the K=2 baseline drive
- `τ_K` is the K-arity constant from R-14 (φ for cell-layer, τ₃ for cluster, etc.)
- `n` ∈ ℤ ranges over integer multiples (n = -4..+4 covers practical range)
- `σ` is a tolerance (default `σ = 0.05 · log(τ_K)`, i.e. 5% of one full spiral revolution)

**Interpretation:** compat_freq → 1 when F_B / F_A is exactly a power of τ_K (the resonant ratios from R-14 P7); → 0 when far from any power. Score is in [0, 1].

**Why this over alternatives:**

- **(rejected) Spectral overlap integral** ∫|S_A(f)|·|S_B(f)| df — sensitive to absolute frequency scale; doesn't capture the ratio structure that R-14 predicts.
- **(rejected) Simple peak-distance** |F_A − F_B| — penalizes all separations equally, missing the resonant-ratio physics.
- **(rejected) 7-vector cosine similarity** — per R-7 finding doc 52, NMF effective rank is ~4 not 7, so this metric carries 3 inert dimensions; would dilute signal. Re-evaluate after T-10 re-fit.
- **(chosen) K-nacci-ratio match** — directly tests R-14 P7 prediction; aligns with the spiral metric from R-12 (Δθ = 0 iff ratio is a power of τ_K); single scalar in [0,1].

## Secondary metric (companion)

For robustness, also compute a **peak-overlap score** independent of K-nacci structure:

```
compat_peaks(A, B) = (count of peaks within 5% of one another) / max(|peaks_A|, |peaks_B|)
```

This catches the case where shapes share rich multi-peak structures (e.g. modulator-type cavities like prism_11fold) without being dominant-peak-ratio-locked.

The two metrics are reported separately. T-14 analysis correlates each against observed coupling outcomes.

## When compat_freq fires high vs low (interpretation)

| compat_freq | Interpretation |
|---|---|
| > 0.9 | Strong resonant alignment on the K-arity spiral — pre-registered constructive coupling at aperture topology (single-path). Per phi-inversion caveat, multi-path topologies may invert. |
| 0.5 – 0.9 | Near-resonant — partial coupling expected; sensitive to exact ratio |
| 0.1 – 0.5 | Off-resonance — coupling weak unless drive parameters force overlap |
| < 0.1 | No resonance — independent shapes; expected null on coupling |

## 2-axis prediction surface (combined with R-12)

The full T-14 prediction is a tensor product:

```
predicted_outcome(A, B, topology) =
    f_topology(Δθ_AB)  ·  g(compat_freq(A, B))
```

where:
- `f_topology` encodes the phi-inversion rule: single-path → resonate at Δθ=0; multi-path → may destruct at Δθ=0
- `g` is monotone increasing in compat_freq

Empirical fitting of `f_topology` and `g` from T-14 data is the deliverable of R-11 (compositional operator algebra).

## Implementation pointer

Will be written as `scripts/compute_frequency_compat.py` after T-13 K=2 baseline data lands (need F_TRUE per shape). Inputs: per-shape `F_TRUE` from T-13 derived_fingerprint.json. Output: 600×600 compat_freq matrix + 600×600 compat_peaks matrix.

## Sources

- R-14 derivation: `tests/lookup_findings/50_knacci_rg_flow_derivation_2026-05-15.md` (the φⁿ resonant-ratio prediction this metric implements)
- R-12 spiral metric: `physics/c_potential_metric.md` (companion axis)
- R-7 finding (NMF rank): `tests/lookup_findings/52_info_density_fingerprint_2026-05-15.md` (why 7-vector cosine was rejected)
- `[[gotcha_phi_inverts_multi_path]]` (HPC-014, why the topology-class split matters)
- Section E5 of `questions.txt` (origin of 2-axis prediction-surface framing)

## Cross-references

R-12 (companion metric), R-11 (operator algebra that consumes both metrics), T-14 (primary consumer), T-13 (provides F_TRUE input), R-7 finding 52 (informs rejection of 7-vector cosine).
