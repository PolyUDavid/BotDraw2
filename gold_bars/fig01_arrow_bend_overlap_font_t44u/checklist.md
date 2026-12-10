# Fig01 arrow bends, layer overlap, font roles (Daniel t44u)

PASS checklist for `paper-figure-forbid-reuse-1to1` and `paper-figure-nn-heatmap-layout`.
Checklist only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Small fail-crop PNGs are optional and must stay small.

t40u gates stay in `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md`.
t41u–t43u gates stay in `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`.
Both must still pass.

Gate files: `qa/<fig>_nn_heatmap_layout.json` and `qa/<fig>_forbid_reuse_1to1.json`.
Prose such as "ORIG-grade" or "ortho" is not a gate.
`pass` also needs `sbs_regions[]` entries whose `kind` covers `bend`, `overlap`, and `font`.

## arrow_bend_match_ok
- [ ] Every bent arrow has measured ORIG waypoints in `diag/<fig>_workflow_edges.json` (`waypoints[]` of `{x,y}` in ORIG px, in travel order)
- [ ] Bend count, order, and turn direction match ORIG
- [ ] Those waypoints map px→PPT 1:1
- [ ] Straight ORIG arrows stay straight (`waypoints: []`)
- [ ] An SBS crop of each bend was checked before PASS

FAIL: a bend drawn straight, an extra bend, or a corner that is not the measured waypoint. Preferring an L/Z route is not a match.
PASS: every bend sits on the measured ORIG waypoints, and each bend has an SBS crop.

## layer_overlap_ok
- [ ] Q-FLN and branch titles do not share the same ink
- [ ] ε does not sit inside Closure
- [ ] Cross-Gating heads are not piled on each other
- [ ] Text does not run through arrows
- [ ] SBS crops of those four sites were checked before PASS

FAIL: Q-FLN stacked on a branch title, ε drawn into Closure, piled Cross-Gating heads, or text through an arrow shaft. A source-science overlap exception does not clear a stack the redraw added.
PASS: those layers stay separate, and each site has an SBS crop.

## font_role_ok
- [ ] Q and ε that share a role use one measured font size
- [ ] Crowded labels are adjusted (wider box, wrap, or a whole-role shrink) and stay in their ORIG region
- [ ] Within each `(panel, role)`, font max/min ≤ 1.08
- [ ] SBS crops of same-role Q/ε and of each crowded label cluster were checked before PASS

FAIL: same-role Q and ε at different sizes, or crowded labels left colliding or clipped.
PASS: same-role Q and ε match, crowded labels are readable, and those crops were checked.

## pass
`pass` is true only when `arrow_bend_match_ok`, `layer_overlap_ok`, and `font_role_ok` are all true, `sbs_regions[]` includes bend, overlap, and font, and the t40u and t41u–t43u gates are still true.
