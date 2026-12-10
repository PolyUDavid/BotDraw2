# Fig01 arrows, heatmap blocks, and Panel C (Daniel t49u)

PASS note for `paper-figure-nn-heatmap-layout`.
The t49u lock in `paper-figure-forbid-reuse-1to1` points here.
`paper-figure-visual-layout-harmony` cites polyline clearance, Guardian/FBG vertical position, and Validation bullet packing. It does not publish a second set of numbers.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Binary crops were not available for this lock. Small fail-crop PNGs stay optional and must stay small.
This lock does not rebuild any figure.

This is Daniel's Fig01 arrow / heatmap-block / Panel C lock. It is not Kevin's same-type font and shape-overlap t49u (`qa/<fig>_layout_type_shape.json`). That layout gate still has to pass on its own. Kevin OCR t48u still has to pass on its own. t40u–t48u gates stay in force. Wipe-not-reuse (erase and redraw; do not paste the previous figure) is unchanged.

Reference subjects: a clean Recommended T-fork, Inverse Head polylines clear of text, PPT layered 2D heatmap color-blocks, Guardian NN and FBG input lower in the frame, tighter Validation bullets, an independent Panel C RTD/thermometer box under the car, and three unstacked Chassis arrows into the right panel.

Priority for the batch that starts at Fig03 (about 60 figures): quality-first, serious 1:1. Speed is secondary. That priority lives in `botdraw`. It is not a reason to skip a gate on this page.

Gate file: `qa/<fig>_nn_heatmap_layout.json`.
Measures: `diag/<fig>_workflow_edges.json` (`kind`: `recommended_fork` | `inverse_head_polyline` | `chassis_right_panel`), `diag/<fig>_guardian_vertical.json`, `diag/<fig>_panel_c_rtd.json`.
Prose such as "looks clean" is not a gate.

## recommended_fork_clean_ok
- [ ] The Recommended fork is one stem into three cards
- [ ] No extra arrowhead on the mid-bar
- [ ] No side arrowhead that reads as recommendation↔recommendation
- [ ] No second stem
- [ ] t47u still holds: vertical stem → horizontal T-bar → three heads into block depth, order depth, and ECTM head (`panel_b_branch_arrows_ok`)
- [ ] The edge inventory records `kind: recommended_fork`
- [ ] A figure without this fork records `recommended_fork: absent`
- [ ] An SBS crop (`kind: recommended_fork`) was checked before PASS

FAIL: a mid-bar or side arrowhead that makes the three cards look as if they recommend each other, or a second stem. This item does not replace the t47u three-head inventory.
PASS: one stem, three heads, no extra arrowheads. Recommended labels still clear OMML (`recommended_card_text_clearance_ok`).

## polyline_text_clearance_ok
- [ ] Inverse Head→ECTM, Inverse Head→Q_rev, and Inverse Head→ε_pl are present when ORIG has them
- [ ] Each polyline's ink does not meet text or OMML (IoU = 0)
- [ ] Clearance is at least 0.35 × the nearby text height
- [ ] Waypoints are in the edge inventory as `kind: inverse_head_polyline`
- [ ] A figure without these polylines records `inverse_head_polyline: absent`
- [ ] An SBS crop (`kind: inverse_polyline`) was checked before PASS

FAIL: a stroke through a label or formula, a formula cut to make room, or a white patch hiding the collision.
PASS: the three polylines route clear of text. t44u "text through arrows" still applies. Harmony cites this item and does not loosen it.

## heatmap_ppt_blocks_ok
- [ ] Each heatmap is layered 2D color-blocks in PowerPoint (native fills)
- [ ] Grain is present only when ORIG shows grain; a smooth ORIG stays smooth
- [ ] The blocks still carry ORIG colormap, range, and structure, including `T(x,y,z,t)` when ORIG has it
- [ ] No invented tilt
- [ ] Both trios stay progressive: Output T → ε → q̇ and Validation Ref → Pred → Err (`heatmap_progressive_ok`)
- [ ] No heatmap is a copy-paste of another heatmap
- [ ] An SBS crop (`kind: heatmap_blocks`) was checked before PASS

FAIL: one flat fill, a blurry paste, invented perspective, heavy noise ORIG does not have, or a trio that no longer progresses.
PASS: layered 2D blocks (optional grain) and both trios still progress. `heatmap_grade_ok` and `heatmap_orig_match_ok` still apply. t40u's "Cycles or equal" is met by blocks that carry the ORIG structure, not by a single posterized slab.

## guardian_nn_vertical_ok
- [ ] Guardian NN and FBG input each sit on this figure's lower ORIG position
- [ ] `|cy_redraw − cy_orig| / frame_h ≤ 0.04` for each block
- [ ] Neither block is lifted across the frame midline when ORIG keeps it in the lower half
- [ ] `diag/<fig>_guardian_vertical.json` lists `id`, `orig_cy`, `redraw_cy`, `frame_h`
- [ ] A figure without these blocks records `guardian_nn_fbg: absent`
- [ ] An SBS crop (`kind: guardian_vertical`) was checked before PASS

FAIL: either block floating in the upper half, or shifted up by more than 4% of frame height. Scale stays the t45u `schematic_scale_ok` lock. Topology stays `nn_schematic_ok` and `fbg_input_topology_ok`.
PASS: both blocks are lower in the frame, on the measured ORIG centers.

## validation_bullet_layout_ok
- [ ] Bullet text height is at least 0.92 × the ORIG bullet height
- [ ] The gap between consecutive bullets is at most 1.08 × the ORIG gap
- [ ] Whitespace inside the bullet column is at most 1.15 × the ORIG ratio
- [ ] Bullets do not collide with each other
- [ ] A figure without Validation bullets records `validation_bullets: absent`
- [ ] An SBS crop (`kind: validation_bullets`) was checked before PASS

FAIL: bullets shrunk, gaps opened, or a column airier than ORIG. The t45u card-versus-title gap does not clear this item.
PASS: bullets are as large and tight as ORIG, with no extra whitespace.

## panel_c_rtd_box_ok
- [ ] Panel C has its own RTD/thermometer box with its own border
- [ ] The box sits under the car, not inside the car silhouette
- [ ] The box is not Panel B's thermometer or the battery-loom tail copied across
- [ ] `diag/<fig>_panel_c_rtd.json` lists `box_bbox`, `under_car`, `independent`
- [ ] A figure without Panel C records `panel_c_rtd: absent`
- [ ] An SBS crop (`kind: panel_c_rtd`) was checked before PASS

FAIL: no box, a box beside or above the car when ORIG puts it under the car, or one shared box with Panel B.
PASS: an independent box under the car. `arrow_loom_tail_ok` still applies to the loom tails.

## chassis_triple_arrow_ok
- [ ] Three arrows run from Chassis into the right panel
- [ ] Each has its own tail, shaft, and head
- [ ] Shafts may share only a short exit stub at the Chassis; after that they do not lie on top of each other
- [ ] The three heads land on the three ORIG targets, not one point
- [ ] The edge inventory has three `kind: chassis_right_panel` edges
- [ ] A figure without these three arrows records `chassis_right_panel: absent`
- [ ] An SBS crop (`kind: chassis_triple`) was checked before PASS

FAIL: three arrows stacked into one shaft or one head, a missing arrow, or heads collapsed onto one point. Target names come from this figure's ORIG. t46u `panel_b_hardware_arrows_ok` still applies on its own.
PASS: three separate arrows, unstacked.

## pass
`pass` is true only when `recommended_fork_clean_ok`, `polyline_text_clearance_ok`, `heatmap_ppt_blocks_ok`, `guardian_nn_vertical_ok`, `validation_bullet_layout_ok`, `panel_c_rtd_box_ok`, and `chassis_triple_arrow_ok` are all true, the seven SBS kinds were checked, `heatmap_progressive_ok` is still true, and the t40u–t48u gates are still true.
Kevin layout t49u is not waived by this note. Wipe-not-reuse is not waived by this note. Runtime still loads `botdraw` once.
