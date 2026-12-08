# Files patched

| File | Line ranges touched | LOC added | LOC removed | Net |
|---|---|---:|---:|---:|
| `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/shapes/viewer.html` | 150-156 (viewTabs strip) | +2 | 0 | +2 |
| `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/shapes/viewer.js` | 71-73 (placeholderView decl), 293-385 (updateInfo + new updateJJPairReadouts), 535-580 (updatePlaceholderImage rewrite) | +84 | -2 | +82 |
| **Total** | | **+86** | **-2** | **+84** |

The user-requested "tab swap + sweepLabel update" plus the fingerprint readouts are in place. The new tab is wired through the existing `#viewTabs .view-tab` click handler (line 786 in the patched file) without modifying the dispatch logic; the only entry-point change was data: `placeholderView === 'jj_pair'` is now a recognized branch in `updatePlaceholderImage()`.

# Pattern preserved

The 4th tab mirrors the existing 3 tabs structurally: it lives in the same `<div id="viewTabs">` container, carries the same `.view-tab` class, and is selected via `data-view="jj_pair"`. The existing `bindEvents()` dispatcher (`btn.dataset.view → placeholderView → updatePlaceholderImage()`) was not touched — the new tab plugs into it transparently. `updatePlaceholderImage()` was extended with an early-return JJ-pair branch that mirrors the default branch's three observable side-effects (set `img.src`, set `sweepLabel`, toggle `.active` class on the right tab button) and adds a fourth (placeholder-text fallback) that re-uses the same `#sweepPlaceholder`/`#placeholderText` DOM nodes already used by `showMipPlaceholder()` for the global "no images at all" state.

# Failure-mode behavior

1. `entry.images.heatmap_jj_pair === undefined|null` AND user has JJ-pair tab active → existing `#sweepPlaceholder` is shown with text "No JJ coupled-pair heatmap for this shape yet". `#sweepImage` is hidden. Other tabs remain clickable and revert to normal MIP behavior on click (the default branch explicitly restores `img.style.display = ''` and `ph.style.display = 'none'`).
2. `entry.jj_pair_summary === undefined|null` OR `{status: 'not_yet_tested'}` → `updateJJPairReadouts()` hides the dynamically-created `#jjPairReadouts` block and returns. The standard 8-cell fingerprint grid renders normally.
3. `entry.jj_pair_summary` populated but missing individual fields (e.g. no `centroid_GHz`) → each row falls back to `--` via the `pct()` / `num()` helpers; no exceptions thrown.
4. Shape with JJ data → user navigates to a shape without it → tab state persists (`placeholderView === 'jj_pair'`), `showMipPlaceholder()` calls `updatePlaceholderImage()`, JJ branch hits null, placeholder text shown. UI does not break; user can click any other tab to recover.
5. The dynamic `#jjPairReadouts` block is created once and reused; it does not pollute the `.fp-grid` and is appended to `.fp-panel` after the existing distortion note.

# Sanity-check result

```
$ node --check viewer.js
exit=0
```

Pass. No parse errors, no unbalanced braces. (`escapeHtml` is hoisted within the IIFE — function declarations remain available across the closure.)

# Per-family-slug test plan for the user

Open `https://prometheusresearch.tech/geometric-library/shapes/viewer.html?id=<id>` for each:

| Family slug | Sample id (canonical / mid-stack) | Expected JJ-pair tab behavior |
|---|---|---|
| `prisms (3-13)` n=7 | `prism_7fold` canonical | Image renders; readouts populated |
| `prisms (3-13)` n=11 | `prism_11fold` canonical | Image renders; readouts populated (modulator_q_max ~56.9) |
| `prisms (3-13)` n=13 | `prism_13fold` canonical | Image renders; readouts populated |
| `prisms (3-13)` n=3 | `prism_3fold` canonical | Either populated OR `not_yet_tested` placeholder — both must render cleanly |
| `antiprisms (3-13)` n=5 | `antiprism_5fold` canonical | Either populated OR placeholder |
| `antiprisms (3-13)` n=7 | `antiprism_7fold` canonical | Likely populated if integration script ran on antiprism set |
| `n=14 hept prism` | id=454 / 455 region | No images at all → existing global placeholder; JJ-pair tab should also show its own "no JJ heatmap" text |
| `n=10 pent antiprism` | mid-stack distortion variant | Placeholder expected (not in JJ-tested set) |
| `n=8 cube↔antiprism` | mid-stack | Placeholder expected |
| `n=6 trig prism` | canonical | Placeholder expected |
| Any non-prism (e.g. `octahedron`) | id=1 area | JJ-pair tab still appears (it's static HTML), clicking it shows "no JJ heatmap" placeholder. Confirms no regression for non-prism shapes |
| `bicone` | canonical | JJ-pair placeholder; MIP tabs still work |

For each: click through Top → Front → Side → JJ pair → back to Top. Confirm that `sweepLabel` updates correctly each time, no orphaned `#sweepPlaceholder` visible after returning to Top, and the 7D fingerprint panel renders the JJ readouts only when `jj_pair_summary` is populated (and never when null).

# Reply to the spawner — quick stats

- **Total LOC changed:** +84 net (+86 added, -2 removed) across 2 files.
- **Syntax check:** `node --check viewer.js` → pass (exit 0). `viewer.html` validated by tag-count grep (5 `view-tab` matches: 1 container class + 4 buttons).
- **Unexpected complexity:** one item — `updatePlaceholderImage()` originally relied on the default branch always producing a usable image and never explicitly resetting `#sweepPlaceholder.style.display`. To support tab-flip recovery (JJ-pair-with-null → user clicks Top), the default branch now explicitly restores `ph.style.display='none'` and `img.style.display=''`. This is a strict superset of prior behavior — any existing call site that previously hit the default branch on a shape with at least one MIP image still gets a visible image; the only new effect is hiding the placeholder, which was already hidden in those cases. No regression risk identified.
- **What the spawner agent may need to know:** the fingerprint panel HTML grid is fixed at 8 cells; new readouts had to be appended as a sub-section under `.fp-panel` rather than added as new `.fp-cell` elements. This avoids touching `viewer.html`'s grid and keeps CSS untouched per the constraint. The block is created lazily on first populated render and reused thereafter. Inline styles only (no CSS file changes).

# Sources

- `[ref:gwc-test-jj-prism-extended-2026-05-14]` — proposal source; `jj_pair_summary` field shape spec.
- `[ref:master-json-geometric-library]` — schema target for the new `jj_pair_summary` and `images.heatmap_jj_pair` fields (separate agent populates).
- `08_prometheus_website_update_proposal_2026-05-14.md` — approved patch spec (§"Heatmap integration plan").
- Code: `/root/rhetroiluso/websites/prometheusresearch.tech/geometric-library/shapes/viewer.js`, `viewer.html` (this patch).

No new external references. No new bibliography slugs. Append `10_viewer_js_patch_2026-05-14.md` to `Used in:` for `[ref:master-json-geometric-library]` and `[ref:gwc-test-jj-prism-extended-2026-05-14]`.
