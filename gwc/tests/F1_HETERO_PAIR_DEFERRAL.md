# F1 Hetero-Pair JJ Sweep -- Deferral & Fix Decision

**Date:** 2026-05-15
**Status:** DEFERRED -- code-level fix required before re-queue
**Blocker for:** [[project_cipher_v13_gap_inventory]] Gap C3 (cipher BF discrimination on hetero pairs)
**Related:** [[project_completion_latch_primitive]], [[project_directional_channel_memory_pivot]],
             CMT v2 failure mode A (combine_with_te11 collapses on HOMO pairs).

---

## What happened

The BOX-2 wave-1 queue (queue_box2_after_producerfix.sh) had 'set -e' and tried
to launch F1 as slot 2/5 with:

    python3 -u test_jj_fibonacci_stack.py --phase1 hetero_pair --workers 16

Argparse rejected the invocation:

    test_jj_fibonacci_stack.py: error: argument --phase1: invalid choice:
    'hetero_pair' (choose from 'initial_dense', 'topology_compare', 'full_phase1')

'set -e' then killed the queue, taking HPC-039, F2, F3 down with it. The wave-1
repair queue (queue_box2_wave1_repair.sh) restores HPC-039/F2/F3; F1 stays
parked here pending the decision below.

## Discrepancy in the script

The session-checklist comment (line 1068-1075 of test_jj_fibonacci_stack.py)
claims hetero_pair was added 2026-05-14 and the scope body IS implemented
(lines 1068-1107 generate 5x4/2 = 10 unordered pairs x 3 topologies x 9 (d_A,
d_B, f_B) combos ~ 270 configs). The bug is purely the argparse 'choices'
list on line 1287:

    ap.add_argument("--phase1", type=str, default=None,
                    choices=["initial_dense", "topology_compare", "full_phase1"],
                    help="run Phase 1 sweep at given scope")

"hetero_pair" is missing. The scope body got committed; the argparse update
did not.

## Two fix options

### Option (a) -- Add hetero_pair to the existing scope list

Change (1 line):

    choices=["initial_dense", "topology_compare", "full_phase1", "hetero_pair"],

Pros:
- Minimal diff (one literal added to choices).
- The scope body is already implemented, the snapshot/source-archive plumbing
  already handles arbitrary scope strings, and the output structure
  (results_test_jj/<config_id>/...) already accommodates hetero IDs
  ({s_A}+{s_B}__{topo}_c{cval}__dA__dB__fA__fB).
- F1 launches cleanly; no parallel script to maintain.
- The cipher-BF discrimination question (CMT v2 failure mode A) is a Phase-1
  question -- keeping it inside test_jj_fibonacci_stack.py keeps phase-1
  artifacts colocated for cross-scope comparison (HOMO vs HETERO rankings).

Cons:
- Bloats the phase-1 script (already 56 KB).
- The hetero_pair config structure has both shape_A and shape_B keys whereas
  other scopes have only one shape -- silent schema drift if any downstream
  analyzer assumes single-shape configs.

### Option (b) -- Split into test_jj_hetero_pair.py and remove --phase1 hetero_pair

Change:
- Extract the _generate_phase1_configs(scope="hetero_pair") body, run_phase1,
  and the relevant do_config paths into a new script test_jj_hetero_pair.py
  with its own CLI: python3 test_jj_hetero_pair.py --workers 16 [--smoke].
- Remove the elif scope == "hetero_pair" branch from test_jj_fibonacci_stack.py.
- New script can have its own results dir (results_test_jj_hetero/<config_id>/...)
  to make the HOMO/HETERO split explicit on disk.

Pros:
- Clean separation: phase-1 (HOMO) and hetero (HETERO) live in different
  scripts with different output trees. No schema drift risk.
- Easier to evolve hetero-pair config generation independently (e.g. add
  ordered pairs later, swap to 5x4 = 20 if symmetry-break tests need it).
- HETERO is a different scientific question (mode-conversion classification,
  v4 notation A2.1) than HOMO -- structural separation reflects that.

Cons:
- Bigger diff: extract ~40-line config-gen block, duplicate snapshot plumbing,
  duplicate do_config dispatch.
- Two scripts to keep in sync if the do_config core ever changes (probe
  protocol, FFT settings, fingerprint shape).
- A copy of the snapshot/manifest logic in two places -- tech debt.

## Recommendation

Option (a). The scope body is already written, structurally matches the other
scopes, and lives in the right file conceptually -- JJ Phase 1 is about pair
fingerprint discrimination, and HETERO pairs are the same experiment with a
relaxed symmetry constraint. The schema-drift risk in (a) is easily mitigated:
downstream analyzers should key on shape_A (always present) and treat shape_B
as config.get("shape_B", config["shape_A"]). That's a one-line guard, not a
script split.

If after running the HETERO sweep we discover the analysis pipeline really
does fork meaningfully (different fingerprint extraction, different
significance gates), graduate to Option (b) at that point with concrete
evidence -- don't pre-split on speculation.

Action required (separate session):

1. Edit test_jj_fibonacci_stack.py line 1287 to add "hetero_pair" to choices.
2. Audit any downstream analyzer that loads results_test_jj/<cid>/meta.json
   and assumes single-shape (grep -rn "config\[.shape.\]" analyzers/ style
   sweep). Add shape_B fallback where needed.
3. Re-queue F1 on BOX-2 with a wave-2 queue script (drops 'set -e', same
   plumbing as wave-1 repair). ETA ~1-2 hr at 16 workers (270 configs x
   ~2 min/config ~ 540 min / 16 ~ 35 min, but pair-doubled simulation cost
   stretches it to roughly 1-2 hr).

## Sources

- BOX-2 logs:
  - /root/tpu_resim_2026_05_09/logs/box2_queue/test_jj_hetero_pair.log
    (argparse failure)
  - /root/tpu_resim_2026_05_09/logs/box2_queue/queue_master.log (wave-1
    crash trail)
- BOX-2 script: /root/tpu_resim_2026_05_09/test_jj_fibonacci_stack.py
  - Header session-checklist: lines 1-30
  - hetero_pair scope body: lines 1068-1107
  - Argparse declaration (the bug): lines 1286-1289
- Memory pointers: [[project_cipher_v13_gap_inventory]] Gap C3,
  [[project_session_checklist_2026-05-14]] F1,
  [[project_layer2_cmt_methodology]] failure mode A.

## Gotcha discovered (2026-05-15 wave-1 plumbing failure)

[[gotcha_queue_set_e_kills_wave]] -- Any BOX-2 (or any) sequential queue script
MUST drop 'set -e' and instead wrap each launch in 'if ...; then OK; else
FAILED ec=$?; fi' with a non-empty output dir gate. The wave-1 crash today
cost us the entire 1.5 hr queue because slot 2 died instantly. Plumbing
robustness > brevity for queue scripts. Apply to all future queue orchestrators.
