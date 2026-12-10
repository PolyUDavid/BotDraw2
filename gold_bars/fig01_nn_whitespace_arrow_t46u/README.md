# Fig01 NN whitespace and hardware arrows (Daniel t46u)

PASS note for `paper-figure-nn-heatmap-layout`.
The t46u lock in `paper-figure-forbid-reuse-1to1` points here.
`paper-figure-visual-layout-harmony` cites `whitespace_ratio_ok` and `sibling_edge_ok` from here and does not set a second threshold.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Binary crops were not available for this lock. Small fail-crop PNGs stay optional and must stay small.

Reference subjects: ORIG whitespace (留白) inside Guardian NN and its three heatmaps, and Panel B hardware arrow tips.

t40u–t45u gates stay in their own checklists and must still pass.
t40u `whitespace_ok` (no large dead white inside a dense panel) still applies. The ±15% ratio does not relax it.

Gate file: `qa/<fig>_nn_heatmap_layout.json`.
Harmony file also carries `whitespace_ratio_ok` and `sibling_edge_ok`: `qa/<fig>_visual_layout_harmony.json`.
Measures: `diag/<fig>_whitespace_ratio.json` and `diag/<fig>_workflow_edges.json`.
Prose such as "balanced" or "ORIG-grade" is not a gate.

## guardian_nn_heatmap_whitespace_ok
- [ ] Guardian NN and the three heatmaps grouped with it on ORIG are measured (Fig01: Output T, ε, q̇)
- [ ] Empty bands sit where ORIG leaves them, not only as a matching scalar
- [ ] A matching ratio with the empty band moved to another side is FAIL

## whitespace_ratio_ok
- [ ] For each of those regions, `r = empty pixels / bbox pixels`
- [ ] `|r_redraw / r_orig − 1| ≤ 0.15` (`r_orig = 0` forces `r_redraw = 0`)
- [ ] Empty pixels are defined the same way on ORIG and the redraw: not ink, not heatmap color, not nodes
- [ ] `diag/<fig>_whitespace_ratio.json` lists `region`, `orig_ratio`, `redraw_ratio`, `band`

FAIL: 留白 ratio outside ±15%, or whitespace deleted to fill the block.
PASS: each region's ratio is inside ±15% and the JSON exists.

## sibling_edge_ok
- [ ] Each shared edge among Guardian NN and those three heatmaps is still the ORIG neighbor pair
- [ ] Gap `g` along that edge satisfies `|g_redraw / g_orig − 1| ≤ 0.15` (`g_orig = 0` forces gap 0)
- [ ] No tall empty pillar (heatmap-height empty band wider than 1.15 × the ORIG gap)
- [ ] No fused seam (`g_orig > 0` and redraw gap < 0.85 × ORIG)
- [ ] Each label's nearest sibling is still the ORIG nearest sibling

## validation_inter_heatmap_arrows_ok
- [ ] Ref, Pred, and Err have native `cxnSp` / `headEnd` arrows
- [ ] The sequence is Ref→Pred and Pred→Err, plus any other ORIG arrow among the three, and no extras
- [ ] No tall empty pillar stands in for an arrow
- [ ] Edges are in `diag/<fig>_workflow_edges.json` with `kind: validation_inter_heatmap`

t48u names this second trio again. This gate stays the arrow gate. Do not open a second one.

## nn_line_weight_ok
- [ ] Mesh that is thinner than ORIG may thicken only up to the measured ORIG stroke
- [ ] The mesh stays delicate
- [ ] Ugly-thick bars, bloated strokes, or a mesh drawn as heavy wire are FAIL

t41u still owns the measure-the-stroke rule. This note only adds the slight thicken-toward-ORIG allowance.

## panel_b_hardware_arrows_ok
- [ ] chassis → structure: tip center on the structure ink, head clearly visible
- [ ] chassis → thermometers: tip center on the thermometer ink, head clearly visible
- [ ] chassis ↔ interrogator: every ORIG direction is present
- [ ] interrogator ↔ cycler: every ORIG direction is present
- [ ] interrogator → NN: head and tail on the ORIG endpoints
- [ ] Rows are in `diag/<fig>_workflow_edges.json` with `panel: B` and `kind: hardware`

FAIL: a missing direction, a reversed arrow, or a tip buried in the chassis or floating in whitespace.
PASS: the inventory is 1:1. t42u backbone arrows and the t47u Elastic-strain T-junction stay on their own gates.

## pass
`pass` is true only when `guardian_nn_heatmap_whitespace_ok`, `whitespace_ratio_ok`, `sibling_edge_ok`, `validation_inter_heatmap_arrows_ok`, `nn_line_weight_ok`, and `panel_b_hardware_arrows_ok` are all true, the SBS kinds `whitespace`, `inter_heatmap_arrow`, and `hardware_arrow` were checked, and the t40u–t45u gates are still true.
