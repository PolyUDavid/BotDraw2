# Fig01 Panel A chassis callout tips (Daniel t51u)

PASS note for `paper-figure-nn-heatmap-layout`.
The t51u lock in `paper-figure-forbid-reuse-1to1` points here.
`botdraw` cites this gate. Runtime still loads botdraw once.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
No binary crops. No figure rebuild.

This is Panel A only: RTD, multi-point temperature (T), and sparse strain (ε) callouts. The tip must land on the measured ORIG sensor or fibre point, not on a vague surface.

These gates stay and are not replaced:

- t40u `arrow_referent_ok` — every callout still hits the same physical object
- t41u `arrow_loom_tail_ok` — RTD / thermometer tails still join the battery loom
- t46u `panel_b_hardware_arrows_ok` — Panel B chassis → structure / thermometer tips
- Daniel t49u `panel_c_rtd_box_ok` — the independent box under the car
- Daniel t49u `chassis_triple_arrow_ok` — three unstacked Chassis arrows

Gate file: `qa/<fig>_nn_heatmap_layout.json`, field `chassis_callout_tip_ok`.
Measure file: `diag/<fig>_chassis_callout_tips.json`, and that path listed in `measure_json[]`.
Prose such as "tip is on the chassis" is not a gate.

## chassis_callout_tip_ok
- [ ] Every Panel A callout of kind `rtd`, `multi_point_t`, or `sparse_eps` is one row in the inventory
- [ ] Each row has `id`, `panel: "A"`, `kind`, `locus_id`, `locus_class`, `orig_tip_centroid`, `redraw_tip_centroid`
- [ ] `locus_class` is `sensor` or `fibre`
- [ ] `locus_id` names one sensor or one fibre point from this figure's ORIG
- [ ] A bare surface is not a locus: chassis, surface, body, panel, region, structure, or an unnamed fibre span
- [ ] Both centroids are ORIG pixels `{x, y}` and lie on that locus ink
- [ ] `|redraw − orig| ≤ max(4 px, 0.35 × locus diameter)`
- [ ] The count matches ORIG (no missing callout, no extra callout)
- [ ] A figure without these Panel A callouts records `chassis_callouts: absent`
- [ ] An SBS crop (`kind: chassis_callout_tip`) was checked before PASS

FAIL: a tip on the chassis skin, on the middle of a fibre run, on "the structure", or anywhere inside the panel box; a missing centroid; an inventory that is not in `measure_json[]`.
PASS: each tip centroid is the measured ORIG sensor or fibre point. Tail-on-loom and Panel B hardware tips remain their own gates.

## pass
`chassis_callout_tip_ok` is true only when the inventory matches ORIG and the SBS crop was checked. The t40u–t50u gates are still required. This note does not rebuild the figure.
