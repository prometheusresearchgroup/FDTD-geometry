# Wall-material {7}-fold extension — diff sketch (2026-05-13)

**Target.** Add `prism_7fold` to the three queued wall-material tests so the queue runs each at both `octahedron` and `prism_7fold` cells. Lands cleanly on Hetzner before queue script fires.

**Files (all on Hetzner `<BOX1_IP>:/root/tpu_resim_2026_05_09/`):**

1. `test_jj_wall_sigma.py`
2. `test_jj_wall_fss.py`
3. `test_jj_wall_plasma.py`
4. `queue_wall_material_tests_after_jj.sh` (only a comment-touch documenting the new run order)

**Safety net.** Per `feedback_git_before_building`: take a commit BEFORE applying any of this. The wall-material scripts live in a git repo at `/root/tpu_resim_2026_05_09/`; the queue auto-fires when JJ exits and won't re-run completed configs (idempotent skip), so we can patch live and the existing octahedron pre-registration still gets honored.

**Build pattern shared by all three test scripts.** They each have:

- a stub `get_shape("octahedron")` registry,
- a hard-coded `shape='octahedron'` passed to engine v2's `build_two_cavity_pair_with_wall(...)`,
- a `_config_id_for(...)` helper that string-prefixes `"octahedron+octahedron__"`,
- a `_generate_phase1_configs()` that emits N configs with `shape_A = shape_B = "octahedron"`.

The diff widens each of those four points symmetrically.

---

## §1 — Patch all three scripts (same pattern, applied separately)

### §1.1 Widen the shape registry

Replace the stub `get_shape` in each script with a JSON-aware version that mirrors `test_jj_fibonacci_stack.py`'s registry:

```diff
- # ============================================================================
- # Shape registry — octahedron-only here. (The wall-σ test is octa+octa per
- # the pre-registered description; shape-axis sweeps belong to other tests.)
- # ============================================================================
- def get_shape(name):
-     """Unified shape access. Returns (verts, faces) normalized to unit max-norm."""
-     if name == "octahedron":
-         return get_octahedron_faces()
-     raise KeyError(f"Unknown shape for JJ-Wall-σ: {name}")
+ # ============================================================================
+ # Shape registry — widened 2026-05-13 to support prism_7fold per the
+ # seven-fold extension test proposals (see tests/test_seven_fold_extension_
+ # proposals_2026-05-13.md, item A1). The original octahedron pre-registration
+ # is preserved; prism_7fold runs as an ADDITIONAL shape axis after the octa
+ # baseline completes.
+ # ============================================================================
+ _JSON_SHAPES = {"bicone", "prism_7fold", "prism_11fold", "prism_13fold"}
+
+ def get_shape(name):
+     """Unified shape access. Returns (verts, faces) normalized to unit max-norm.
+
+     Mirrors test_jj_fibonacci_stack.get_shape for prism_*; engine v2's
+     build_two_cavity_pair_with_wall(shape=...) handles the same name via
+     _load_shape_verts_faces, so the names stay in lockstep.
+     """
+     if name == "octahedron":
+         return get_octahedron_faces()
+     if name in _JSON_SHAPES:
+         with open(CANDIDATE_VERTS_PATH) as f:
+             sv = json.load(f)
+         verts = np.array(sv[name], dtype=float)
+         # Normalize to unit max-norm (engine v2 also rescales internally;
+         # this lines up our get_vertex_positions probes with engine geometry).
+         scale = float(np.max(np.linalg.norm(verts, axis=1)))
+         if scale > 0:
+             verts = verts / scale
+         from scipy.spatial import ConvexHull
+         hull = ConvexHull(verts)
+         faces = hull.simplices
+         return verts, faces
+     raise KeyError(f"Unknown shape for wall-material test: {name}")
```

(Both `json` and `numpy as np` are already imported in all three scripts; `CANDIDATE_VERTS_PATH` is defined at module scope. `scipy.spatial.ConvexHull` may need a top-of-file import if not already there — `grep -q "ConvexHull" test_jj_wall_*.py` before applying.)

### §1.2 Parameterize the config_id helper

```diff
- def _config_id_for(sigma, wall_thickness_m, f_A_hz, f_B_hz):
+ def _config_id_for(sigma, wall_thickness_m, f_A_hz, f_B_hz, shape="octahedron"):
      """JJ-style config_id, e.g.
-        octahedron+octahedron__wall_sigma_3e6_t50um__fA1125_fB1125
+        prism_7fold+prism_7fold__wall_sigma_3e6_t50um__fA1125_fB1125
      """
      return (
-         f"octahedron+octahedron__wall_sigma_{_sigma_exp_label(sigma)}"
+         f"{shape}+{shape}__wall_sigma_{_sigma_exp_label(sigma)}"
          f"_t{_thickness_um_label(wall_thickness_m)}"
          f"__fA{int(round(f_A_hz / 1e6)):04d}_fB{int(round(f_B_hz / 1e6)):04d}"
      )
```

(For `test_jj_wall_fss.py` and `test_jj_wall_plasma.py` the `_config_id_for` template differs — `wall_fss_…` and `wall_plasma_…` instead of `wall_sigma_…` — but the literal `octahedron+octahedron__` prefix is the same and the change is identical.)

### §1.3 Thread shape through the run pair function

The `run_pair_sim`-equivalent in each script currently hard-codes `shape='octahedron'` in the call to `build_two_cavity_pair_with_wall(...)`. Add a `shape` parameter at the call site and at the get_shape call for vertex probes:

```diff
  def run_pair_sim(sigma, wall_thickness_m, f_A_hz, decoh_A, f_B_hz, decoh_B,
-                  nx=NX, steps=STEPS_DEFAULT, sample_every=SAMPLE_EVERY,
-                  dx=DX, sep_R=SEP_R, verbose=False):
+                  nx=NX, steps=STEPS_DEFAULT, sample_every=SAMPLE_EVERY,
+                  dx=DX, sep_R=SEP_R, shape="octahedron", verbose=False):
      ...
      sim, vertex_indices_A, vertex_indices_B = build_two_cavity_pair_with_wall(
-         shape='octahedron',
+         shape=shape,
          R_cells=R_CELLS,
          ...
      )
      ...
-     verts, _ = get_shape('octahedron')
+     verts, _ = get_shape(shape)
      vert_pos_A = get_vertex_positions(verts, c_A, R_CELLS)
      vert_pos_B = get_vertex_positions(verts, c_B, R_CELLS)
```

Same edit for `run_single_baseline`: take a `shape` arg, default `"octahedron"`, pass to `get_shape(shape)` instead of `get_shape('octahedron')`.

### §1.4 Plumb shape through `do_config`

```diff
  def do_config(config):
      ...
      result = run_pair_sim(
          sigma=config["sigma"],
          wall_thickness_m=config["wall_thickness_m"],
          f_A_hz=config["f_A_hz"], decoh_A=config["decoh_A"],
          f_B_hz=config["f_B_hz"], decoh_B=config["decoh_B"],
+         shape=config.get("shape_A", "octahedron"),
      )
```

(do_config reads from config dict — no other change needed since the sweep generator already writes `shape_A` and `shape_B`.)

### §1.5 Widen the sweep generator to loop on shape

```diff
+ DEFAULT_SHAPES = ["octahedron", "prism_7fold"]  # 2026-05-13: A1 widening
+
  def _generate_phase1_configs():
      """Phase 1: σ sweep at fixed D = 50 μm, symmetric drive at 1.125 GHz."""
      configs = []
-     for sigma in PHASE1_SIGMA_SWEEP_S_PER_M:
-         cfg = {
-             "sigma": float(sigma),
-             "wall_thickness_m": PHASE1_WALL_THICKNESS_M,
-             "f_A_hz": F_DRIVE_HZ,
-             "decoh_A": DECOH_DEFAULT,
-             "f_B_hz": F_DRIVE_HZ,
-             "decoh_B": DECOH_DEFAULT,
-             "shape_A": "octahedron",
-             "shape_B": "octahedron",
-             "topology": "shared_wall_finite_sigma",
-         }
-         cfg["config_id"] = _config_id_for(
-             cfg["sigma"], cfg["wall_thickness_m"], cfg["f_A_hz"], cfg["f_B_hz"])
-         configs.append(cfg)
+     for shape in SHAPE_LIST:                # set from CLI (see §1.6)
+         for sigma in PHASE1_SIGMA_SWEEP_S_PER_M:
+             cfg = {
+                 "sigma": float(sigma),
+                 "wall_thickness_m": PHASE1_WALL_THICKNESS_M,
+                 "f_A_hz": F_DRIVE_HZ,
+                 "decoh_A": DECOH_DEFAULT,
+                 "f_B_hz": F_DRIVE_HZ,
+                 "decoh_B": DECOH_DEFAULT,
+                 "shape_A": shape,
+                 "shape_B": shape,
+                 "topology": "shared_wall_finite_sigma",
+             }
+             cfg["config_id"] = _config_id_for(
+                 cfg["sigma"], cfg["wall_thickness_m"],
+                 cfg["f_A_hz"], cfg["f_B_hz"],
+                 shape=shape,
+             )
+             configs.append(cfg)
      return configs
```

Same pattern for `_generate_phase2_configs` if present (sigma script has it; fss and plasma each have their own phase-1/1b/2 generators).

### §1.6 CLI shape selector (back-compatible default = both shapes)

In the argparse section near `if __name__ == "__main__":`:

```diff
  parser.add_argument("--phase1", action="store_true", ...)
  parser.add_argument("--workers", type=int, default=8, ...)
+ parser.add_argument(
+     "--shapes", default="octahedron,prism_7fold",
+     help="Comma-separated shape list. Default runs octa first (the original "
+          "pre-registration) then prism_7fold (the {7}-extension, 2026-05-13).",
+ )
  args = parser.parse_args()

+ # Stage shape list module-globally so sweep generators see it.
+ SHAPE_LIST = [s.strip() for s in args.shapes.split(",") if s.strip()]
+ for s in SHAPE_LIST:
+     # Fail fast on typos before launching the pool.
+     _ = get_shape(s)
```

(`SHAPE_LIST` was referenced in §1.5; this is where it gets defined.)

**Run ordering matters.** Octahedron MUST be first in the list — the existing pre-registration commits to octa as the baseline, and if prism_7fold fails mid-run we want the octa data to be complete. The default `--shapes octahedron,prism_7fold` enforces this.

### §1.7 Optional: skip prism_7fold if validation fails

Belt-and-suspenders for the queue script. At the top of `do_config`:

```diff
  def do_config(config):
+     shape = config.get("shape_A", "octahedron")
+     if shape != "octahedron":
+         # Verify the candidate verts file actually contains this shape.
+         try:
+             get_shape(shape)
+         except (KeyError, FileNotFoundError, ValueError) as e:
+             logging.warning(
+                 f"Skipping {config['config_id']}: shape '{shape}' "
+                 f"unavailable ({e}). Octahedron baseline is unaffected."
+             )
+             return {"config_id": config["config_id"], "skipped": True,
+                     "reason": f"shape unavailable: {e}"}
      ...
```

Without this, a missing/corrupted `cipher_candidate_verts.json` on a worker would crash the prism configs AND poison the multiprocessing pool. With it, the queue gracefully demotes back to octahedron-only.

---

## §2 — Queue wrapper documentation touch-up

`queue_wall_material_tests_after_jj.sh` doesn't need a code change (it just calls the test scripts and they pick up the new default `--shapes octahedron,prism_7fold`). One header-comment edit so the next reader knows the queue runs both shapes:

```diff
  # queue_wall_material_tests_after_jj.sh
  # Polls JJ auto-chain PID; on exit, launches sigma → FSS → plasma sequentially.
+ # 2026-05-13: each test now runs BOTH octahedron AND prism_7fold sequentially
+ # (octahedron first for backwards-compat with original pre-reg, then
+ # prism_7fold for the {7}-extension per
+ # tests/test_seven_fold_extension_proposals_2026-05-13.md item A1).
+ # Approximate total wall-time DOUBLES vs the original octa-only plan:
+ # sigma ~3h → ~6h, fss ~2h → ~4h, plasma ~4h → ~8h. Total: ~18h vs ~9h.
```

If the user wants the cheaper "prism at sweet-spot only" version (mentioned in the proposals doc), the queue script would launch prism with `--phase1-points-only sweet_spot` (would require an additional flag in the test scripts). Not sketched here — the default doubles wall-time, which is acceptable.

---

## §3 — Validation steps before launching the patched scripts

1. **Smoke test the geometry on each worker before mass launch:**
   ```bash
   ssh root@<BOX1_IP> "cd /root/tpu_resim_2026_05_09 && \
       python3 test_jj_wall_sigma.py --audit-geometry --shapes prism_7fold"
   ```
   This renders the prism_7fold cavity masks the same way the existing octahedron audit does, and writes them to `results_test_jj_wall_sigma/geometry_audit/`. Visual confirmation only — no compute.

2. **Single-config dry run** (one σ point at one shape, ~10 min):
   ```bash
   ssh root@<BOX1_IP> "cd /root/tpu_resim_2026_05_09 && \
       python3 test_jj_wall_sigma.py --phase1 --workers 1 \
           --shapes prism_7fold --max-configs 1"
   ```
   Confirms the engine v2 path runs through end-to-end with the new shape.

3. **Diff against snapshot.** Each test script auto-snapshots itself when launched (via `_snapshot_source_for_scope`). After the patches land, `git diff` against the snapshot directory should show only the §1 changes — nothing else mutated.

---

## §4 — Rollback plan

If prism_7fold runs prove problematic mid-sweep:

- Workers can be SIGINT'd; the queue script will resume from where they were (configs are idempotent — completed ones skip on re-launch).
- Re-launch with `--shapes octahedron` and the original behavior is restored.
- The completed prism_7fold configs from the partial run are preserved in `results_test_jj_wall_*/prism_7fold+prism_7fold__*` directories — analysis can use whatever finished.

---

## §5 — What this doesn't cover

- **Heterogeneous shape pairs (B1).** That requires a separate script with two distinct `shape_A` and `shape_B` parameters and matching pair geometry; engine v2 supports it but the build_two_cavity_pair_with_wall signature currently takes one `shape=` only. Out of scope for this patch.
- **prism_11fold / prism_13fold in wall-material tests.** They're already in JJ phase 1; whether they get added to wall-material is a follow-up after the prism_7fold wall results land. Pre-registered cost: another 3× wall-time multiplier.
- **prism_5fold (A2).** Separate mini-scope on the JJ Fibonacci-stack script; not a wall-material concern.

---

## §6 — Summary checklist for applying the patch

- [ ] Take a git commit of `/root/tpu_resim_2026_05_09/` BEFORE editing
- [ ] Patch `test_jj_wall_sigma.py` per §1.1–1.6 (plus §1.7 if paranoid)
- [ ] Patch `test_jj_wall_fss.py` per §1.1–1.6
- [ ] Patch `test_jj_wall_plasma.py` per §1.1–1.6
- [ ] Update header comment in `queue_wall_material_tests_after_jj.sh` per §2
- [ ] Verify queue script polls every 5 min (it does — confirmed in queue_master.log)
- [ ] Run `--audit-geometry --shapes prism_7fold` on each script (§3.1)
- [ ] Run single-config dry-run on at least one script (§3.2)
- [ ] Commit the patched scripts
- [ ] Wait for JJ phase 1 to exit; queue auto-fires; first prism_7fold wall-σ results land within ~3h of queue start
