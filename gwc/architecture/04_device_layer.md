# Device Layer — Downstream

The device is the full processor with global modes spanning the entire structure. Mode timescale is the longest; device-scale modes hold "program state" across many cycles.

**Do not sketch yet.** Device-layer design is downstream of region-layer validation, which is downstream of cluster-layer validation. Currently the cluster layer is un-validated (see `02_cluster_layer.md`).

When device work begins:
- Device-level mode structure
- Global mode coupling to region modes
- I/O architecture (drive inputs, fingerprint readout pipeline)
- Physical packaging and shielding considerations
- Power budget at device scale (compare to thermal floor margin)
