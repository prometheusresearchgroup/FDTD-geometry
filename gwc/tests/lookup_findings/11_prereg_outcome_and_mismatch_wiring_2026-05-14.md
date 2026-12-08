# Pre-reg outcome note & mismatch heatmap wiring — 2026-05-14

**Scope.** Two cleanup items requested in one pass:

1. Append an honest "Outcome" section to the JJ joint-emergence pre-registration so the third (orthogonal) outcome that actually landed is on record.
2. Wire the existing 360 mismatch heatmap PNGs into `master.json`, which had `heatmap_mismatch: null` for every one of its 619 entries (per [ref:gwc-prism-spectral-heatmap-inventory-2026-05-14] §1, this gap was already flagged).

**Bounded.** Did not modify any prereg windows or hypotheses; did not touch the JJ pair-heatmap rendering work; did not deploy.

---

# Item 1: Pre-reg outcome note

## File patched

`/root/rhetroiluso/websites/prometheusresearch.tech/research/_src/predictions/test-jj-joint-emergence-prereg.md`

(The corresponding `.md.txt`, `.html`, and `api/entries/*.json` mirrors were **not** edited — they regenerate on deploy. The source-of-truth `.md` is the only file changed.)

## Where the new section sits

Appended at the end of the file, after the existing "Pre-registration locks thresholds…" closing line. **Existing prereg windows and hypotheses (Confirmed / Partially confirmed / Falsified, plus the non-monotonic-teeter-totter narrative) are left bit-for-bit unchanged for the historical record.** The new section is clearly framed as an after-the-fact record, separated by a horizontal rule.

## Content of the addition (substance, not verbatim)

The new `## Outcome (2026-05-14)` section says four things:

1. **Honest framing.** The prereg only enumerated outcomes *along the cos-distance / non-monotonic-teeter-totter axis* (confirmed, partially confirmed, falsified). The actual JJ phase-1 result landed in a **third orthogonal outcome** the prereg did not anticipate.
2. **What the data showed (claim 1).** Joint emergence is **falsified** at the predicted scales: cos-distance never crossed 0.15, no non-monotonic signature, near_field control was not differentially null. Magnitude ratio sat at 1.0000 ± 0.001 — coupled cavities do not amplify (cite: [ref:gwc-test-jj-prism-extended-2026-05-14]).
3. **What the data showed (claim 2).** A **separate, unpredicted** prism-class drive-invariant spectral lock emerged: BW std/mean = 3.9 % (prism_7fold), 4.9 % (prism_11fold), 7.1 % (prism_13fold), pooled across topologies and decoh ratios — vs 111.6 % (octahedron×octahedron) and 59.2 % (bicone×bicone) on the same dataset. Cited to [ref:gwc-test-jj-prism-extended-2026-05-14] (681 configs, 2026-05-14 pull) and [ref:gwc-test-jj-comprehensive-2026-05-13] (418-config mid-flight precursor).
4. **Lessons-learned for future preregs.** Three concrete protocol changes:
   - Enumerate **orthogonal outcomes**, not just gradations along the primary axis.
   - **Pre-register the discovery channel** — name the auxiliary observables the run will be probed against (e.g., pooled BW std/mean per shape would have been a useful pre-registered auxiliary metric here).
   - **Pre-commit to publishing the orthogonal finding** with the same rigor as the registered claim, so falsified-primary results don't get quietly archived while the real signal gets reported informally.

## Status flag

The Outcome section closes with `**Status.** This entry is now closed.` — the prereg's own header `status: open` (line 8 frontmatter) was **not** edited. That's a flag to the deploy/index pipeline operator: status field needs flipping from `open` → `closed` (or whatever this project's status vocabulary uses for "result published") on next pass. Did not touch frontmatter without explicit authorization.

---

# Item 2: Mismatch heatmap wiring

## Disk inventory

**Mismatch heatmaps live at:** `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/images/heatmaps/mismatch/`

- 360 `.png` files
- Naming convention: `heat_NNN_<shape>.png` where `NNN` is a 3-digit zero-padded render-order index (1–376, with 16 gaps), and `<shape>` is a snake_case shape token.
- ID range observed: 1, 2, 3, …, 376 (with 16 indices missing in the middle).
- Sibling directories use the same `heat_NNN_<shape>` stem in `.webp` form: `pulsed/`, `rotational/`, `static/`. The mismatch render is the `.png`-format peer.

**Critical gotcha discovered.** The `NNN` in the filename is **NOT** the master.json `id` field. They drift heavily. Examples: `heat_001_triangle.png` exists, but master entry `id=1` is "Equilateral Triangle" (no heatmap stem at all); master entry `id=3` is "Tetrahedron", which is correctly served by `heat_016_tetrahedron.png`, not `heat_003_*`. Naive id-to-id mapping would have silently mis-wired ~250 entries.

## Mapping logic (canonical, derived from sibling fields)

For every master entry `e`, derive the canonical heatmap stem from its **already-correct** `heatmap_pulsed` (preferred) or `heatmap_rotational` field — both of which use the same `heat_NNN_<shape>` stem in `.webp` form. Strip the `pulsed/` / `rotational/` directory prefix and the `.webp` suffix; reattach `mismatch/` and `.png`. If the resulting `mismatch/heat_NNN_<shape>.png` exists on disk, set `e.images.heatmap_mismatch = "mismatch/heat_NNN_<shape>.png"`. Otherwise leave `null`.

Why this works: the pulsed and rotational fields were populated by an earlier render pipeline that had the canonical entry-to-stem mapping. We're piggybacking on that mapping rather than re-deriving it from filename heuristics. The wired path is consistent with the `heatmap_pulsed` / `heatmap_rotational` neighbors in the same `images` block, which is how the website's viewer is already finding the other three heatmap layers.

Spot-check (Tetrahedron, `id=3`): pulsed = `pulsed/heat_016_tetrahedron.webp`, rotational = `rotational/heat_016_tetrahedron.webp`, **new** mismatch = `mismatch/heat_016_tetrahedron.png`. All three reference the same `heat_016_tetrahedron` stem. Consistent.

## Tally

| metric | count |
|---|---:|
| mismatch PNGs on disk | 360 |
| **master entries with mismatch field newly set** | **357** |
| unique mismatch files referenced after wiring | 340 |
| **orphan mismatch files (on disk, no master entry references)** | **20** |
| master entries where `heatmap_pulsed` and `heatmap_rotational` are both null/absent (no stem to derive) | 169 |
| master entries where the derived `heat_NNN_<shape>.png` does not exist on disk | 93 |

**Why 357 entries reference 340 unique files.** Distortion-sibling entries (e.g., `Tet elongation=0.00` through `Tet elongation=1.00`) sometimes share the same canonical heatmap render — the pulsed/rotational fields already encode this multi-pointing (see master.json id=3 `Tetrahedron` and id=37 `Tet elongation=0.00` both pointing at `heat_016_tetrahedron`). The mismatch wiring inherits the same many-to-one pattern.

**Why 169 entries got no stem.** These are primitive 1D/2D shapes and triangle-lift / dimer entries that never had a pulsed or rotational render produced. Examples: `Linear (Dimer)` id=0, `Equilateral Triangle` id=1, `Triangle lift=0.00` id=22 through `Triangle lift=1.00` id=36. These are not regressions — the renderer was never run on them; consistent with `heatmap_static`/`heatmap_pulsed`/`heatmap_rotational` also being null for these same entries.

**Why 93 entries got a stem but no file.** The pulsed / rotational fields exist (so a stem can be derived), but the corresponding mismatch sweep was not run. Of these 93: **79** have a pulsed `.webp` on disk (so the geometry is real and rendered for other layers — just not for mismatch), and **14** have neither. This is a downstream rendering gap, not a wiring gap; the wiring script correctly leaves `heatmap_mismatch: null` for these and they're available targets for a future mismatch-sweep run.

## Orphan inventory (20 files on disk that no master entry references)

Full list:

```
heat_001_triangle.png         heat_009_triangle.png
heat_002_triangle.png         heat_010_triangle.png
heat_003_triangle.png         heat_011_triangle.png
heat_004_triangle.png         heat_012_triangle.png
heat_005_triangle.png         heat_013_triangle.png
heat_006_triangle.png         heat_014_triangle.png
heat_007_triangle.png         heat_015_triangle.png
heat_008_triangle.png         heat_081_octahedron.png
heat_090_octahedron.png       heat_192_cuboctahedron_ico.png
heat_121_pentagonal_bipyramid.png
heat_122_pentagonal_bipyramid.png
```

The 15 `heat_001..015_triangle.png` entries are clearly the lifted-triangle ladder (matches the 15 `Triangle lift=0.00..1.00` master entries id=22..36, which have no pulsed/rotational stem to wire against). The 5 misc orphans (`heat_081`, `heat_090`, `heat_121`, `heat_122`, `heat_192`) are likely from an earlier render index that got renumbered before master.json was rebuilt.

**Action items deferred to future passes (not in this scope):**

- Wire the 15 triangle-ladder orphans by giving the `Triangle lift=*` master entries explicit pulsed/rotational stems pointing at `heat_001..015_triangle.png` (or by giving them new pulsed/rotational renders that re-use the existing stem). Either path requires a coordinated decision about whether the triangle-lift ladder should have its own heatmap-render lineage.
- Investigate the 5 misc orphans — likely safe to delete after confirming they're pre-renumbering leftovers. Do NOT delete in this pass; they're cheap to keep and could still be referenced by a fresh-eyes render pipeline.
- Run the missing-mismatch sweep on the 79 entries that have pulsed renders but no mismatch render. Cost: 79 FDTD-mismatch passes; not cheap, but not enormous. Sequence after the current Hetzner JJ phase-1 wraps.

## Backup

`/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/data/master.json.bak_2026-05-14_mismatch_wiring`

`shutil.copy2` was used (preserves mtime/permissions). Backup was written **before** any modification to the live file. The wiring script also refuses to overwrite an existing backup, so re-runs are safe.

## Wiring script

`/tmp/wire_mismatch.py` (one-shot; not promoted to a permanent location yet — if this becomes a recurring need, fold the logic into whatever governs `master.json` regeneration so newly-rendered mismatch files are picked up automatically rather than via manual passes).

---

# Sources

- [ref:gwc-test-jj-comprehensive-2026-05-13] — JJ Fibonacci-stack comprehensive findings (418 configs, mid-flight). Cited in the new prereg Outcome section as the precursor data point that hinted at the falsified-primary / orthogonal-finding pattern.
- [ref:gwc-test-jj-prism-extended-2026-05-14] — JJ phase-1 prism-extended findings (681 configs, 2026-05-14 pull). Cited in the new prereg Outcome section as the load-bearing evidence for both (a) the falsified emergence claim and (b) the prism-class spectral lock that was the actual finding.
- [ref:master-json-geometric-library] — the file the mismatch wiring patch lands in. 619 entries; previously had `heatmap_mismatch: null` for all of them.
- [ref:gwc-prism-spectral-heatmap-inventory-2026-05-14] — `06_prism_spectral_heatmap_inventory_2026-05-14.md` § 1 and § 2 first flagged this null-field gap. (Not slugged in BIBLIOGRAPHY.md; the doc lives one level up in `tests/lookup_findings/` and is searchable by name.)
- Internal: `/root/rhetroiluso/websites/prometheusresearch.tech/research/_src/predictions/test-jj-joint-emergence-prereg.md` (the prereg patched; lines 1–153 unchanged, new section appended after line 153).
- Internal: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/images/heatmaps/{mismatch,pulsed,rotational,static}/` (the four heatmap-layer directories; pulsed and rotational provided the canonical stem mapping that the mismatch wiring inherits).
