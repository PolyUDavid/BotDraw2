# Fig01 NN line, cars, loom tails, heatmap, Panel B arrows, proportions (Daniel t41u–t43u)

PASS checklist for `paper-figure-nn-heatmap-layout` and `paper-figure-forbid-reuse-1to1`.
Checklist only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.

t40u gates stay in `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md` and must still pass.

Gate files: `qa/<fig>_nn_heatmap_layout.json` and `qa/<fig>_forbid_reuse_1to1.json`.
Prose such as "ORIG-grade" or "1:1" is not a gate.

## nn_line_weight_ok (t41u)
- [ ] NN mesh, grid, and inter-layer strokes use the thin weight measured on ORIG
- [ ] Stroke width in px is recorded before the draw

FAIL: thick black bars, fat outlines, or a fine mesh drawn as heavy wires.
PASS: every NN stroke matches the ORIG thin mesh.

## cars_1to1_ok (t41u)
- [ ] Both cars are traced from their own ORIG outline, scale, facing, and part stack
- [ ] Neither car is a simplified stand-in or a copy of the other car's parts

FAIL: one hero car and one generic silhouette, or parts swapped between the two cars.
PASS: each car matches its own ORIG instance 1:1.

## arrow_loom_tail_ok (t41u)
- [ ] RTD and thermometer callouts are measured at both tip and tail
- [ ] Each tail joins the ORIG battery loom, with the tail center on loom ink
- [ ] The tip still lands on the same physical referent (`arrow_referent_ok`)

FAIL: tail in whitespace, on a sibling module, or only the tip checked.
PASS: tip and tail both match ORIG, and the tail joins the battery loom.

## heatmap_orig_match_ok (t41u)
- [ ] Heatmap tiling, orientation, and labels match ORIG composition
- [ ] ORIG `T(x,y,z,t)` labels are present
- [ ] A near-orthographic ORIG stays near-orthographic

FAIL: missing `T(x,y,z,t)`, or an invented oblique tilt when ORIG is near-ortho.
PASS: composition matches ORIG, including labels and view angle. Color grade remains `heatmap_grade_ok`.

## validation_panel_ok (t41u)
- [ ] Validation Comparison borders and dividers are drawn and visible
- [ ] Borders are not clipped or buried under the heatmap or labels

FAIL: missing, faint, or eaten borders.
PASS: panel borders read as clearly as ORIG.

## panel_b_arrows_1to1_ok (t42u)
- [ ] Measure-once edge inventory `diag/<fig>_workflow_edges.json` lists every Panel B neural/model-backbone arrow (`id, from, to, kind, head, tail, panel, route`)
- [ ] The draw uses workflow-edges-complete, native-ppt-arrows, and arrow-proofread
- [ ] Count, direction, route, and both endpoints match ORIG

FAIL: a subset of backbone arrows, a schematic substitute, a reused edge from another panel, or a missing inventory.
PASS: the entire Panel B architecture-arrow set is a 1:1 trace of ORIG.

## proportion_measure_ok (t43u)
- [ ] One ORIG measure covers OCR role ratios, centroids, gutters, arrow lengths, NN stroke and node px, both car scales, heatmap tiles, and Panel B blocks
- [ ] Those pixels map 1:1 onto the PPT
- [ ] `diag/<fig>_ocr_proportion.json` and `diag/<fig>_ocr_layout.json` exist before PASS, or an equivalent measure JSON is named in `measure_json` and covers role ratios, centroids, and gutters
- [ ] Paired with paper-figure-ocr-proportion-layout and paper-figure-hierarchical-measure

FAIL: eyeball placement, a final whole-slide scale, or PASS claimed without the measure JSON.
PASS: draw uses the measured proportions and the required JSON is on disk.

## Process (t37u–t41u)
- [ ] This figure is traced from its own ORIG, not a previous figure or redraw
- [ ] One figure is confirmed before the next starts
- [ ] Arrow tip and tail are both measured

## pass
`pass` is true only when `nn_line_weight_ok`, `cars_1to1_ok`, `arrow_loom_tail_ok`, `heatmap_orig_match_ok`, `validation_panel_ok`, `panel_b_arrows_1to1_ok`, and `proportion_measure_ok` are all true, the t40u four gates are true, and the measure JSON required above is present.
