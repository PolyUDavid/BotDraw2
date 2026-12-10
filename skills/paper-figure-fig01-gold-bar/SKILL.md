---
name: paper-figure-fig01-gold-bar
description: >-
  Use when redrawing ConsensusRetNet / FBG figures after Kevin locked Fig01
  gold_bar look: clearance, full OMML, arrow+tail, gold_bar layered ORIG-grade
  UI — Fig02–10 same bar (t53u/t54u). Includes Inside RWKV chip-row archetype
  after Daniel t16u STOP_SAME_CLASS on caption pile.
---
# Fig01 / cross-fig gold_bar UI bar

Load with [paper-figure-gold-bar-calibration](sand-workflow:paper-figure-gold-bar-calibration) and [botdraw](sand-workflow:botdraw).

## Principle
精致 = gold_bar crop + checklist + pass_example，不是散文。Fig02–10 同一 bar。

## Inside RWKV chip row (Daniel t16u / Fig02)
After `STOP_SAME_CLASS: Inside_RWKV_chip_caption_pile`, do **not** micro-nudge captions.

1. Archive ORIG Dual/Inside crop under `gold_bars/inside_rwkv_chip_row/orig.png`.
2. `checklist.md` must require:
   - Colored chips carry **short title only** (DDTS, Time-Mix, State Update, Channel-Mix) — never the long gloss inside the chip.
   - Gloss/caption sits **below** the chip with gap ≥ 0.4× caption font height; caption–caption gap ≥ 0.3× font; caption–chip IoU = 0.
   - Inside strip height ≥ 0.92× ORIG strip height; one horizontal row, no wrap pile.
   - Thermal and Strain Inside strips share the same role fonts and gutters.
3. Rebuild the whole Dual/Inside module from `diag/<fig>_dual_inside_measure.json` (1:1), not local nudges.
4. PASS only when SBS Dual crop matches ORIG breathing room and checklist fields are checked.

## NN / heatmap / callout / whitespace (Daniel t40u)
Fig01 also loads [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout). PASS needs `nn_schematic_ok`, `heatmap_grade_ok`, `arrow_referent_ok`, and `whitespace_ok`. Checklist: `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md` (checklist only; no owner screenshots).

## NN line, cars, loom tails, heatmap, Panel B arrows, proportions (Daniel t41u–t43u)
Same skill plus [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1). PASS also needs `nn_line_weight_ok`, `cars_1to1_ok`, `arrow_loom_tail_ok`, `heatmap_orig_match_ok`, `validation_panel_ok`, `panel_b_arrows_1to1_ok`, and `proportion_measure_ok`. Panel B backbone arrows are a measure-once edge inventory drawn with workflow-edges-complete, native-ppt-arrows, and arrow-proofread. Proportions come from `diag/<fig>_ocr_proportion.json` and `diag/<fig>_ocr_layout.json` (or an equivalent measure JSON) before PASS. Checklist: `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md` (checklist only; no owner screenshots; do not commit a large orig.png).

## Arrow bends, layer stack, font roles (Daniel t44u)
PASS also needs `arrow_bend_match_ok`, `layer_overlap_ok`, and `font_role_ok`. Bent arrows match measured ORIG waypoints. Q-FLN and branch titles, ε and Closure, Cross-Gating heads, and text versus arrows do not stack. Same-role Q and ε share one size; crowded labels are adjusted. Self-check those SBS crop regions before PASS. Checklist: `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md` (checklist only; no large orig.png).

## Visual layout harmony (Daniel t45u)
PASS also needs `text_marker_clearance_ok`, `module_gutter_ok`, `schematic_scale_ok`, `card_title_clearance_ok`, and `visual_harmony_ok` in `qa/<fig>_visual_layout_harmony.json`. Flatten the 4-scale Fourier. Keep Sparse FBG input off the dots. Shrink Guardian NN to the measured box. Keep Validation cards clear of their titles. The t45u lock in forbid-reuse-1to1 points at [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony). Checklist: `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md` (checklist only; no large orig.png).

## Whitespace, inter-heatmap arrows, hardware arrows (Daniel t46u)
PASS also needs `guardian_nn_heatmap_whitespace_ok`, `whitespace_ratio_ok`, `sibling_edge_ok`, `validation_inter_heatmap_arrows_ok`, `nn_line_weight_ok`, and `panel_b_hardware_arrows_ok`. Guardian NN and its three heatmaps match ORIG 留白 within ±15%. Validation Ref→Pred→Err uses native arrows and no tall empty pillars. The NN mesh may thicken only up to the measured ORIG stroke and stays delicate. Chassis tips onto structure and thermometers are clear. Chassis↔interrogator↔cycler and interrogator→NN are a 1:1 inventory. `whitespace_ratio_ok` and `sibling_edge_ok` are also fields on the harmony JSON; the thresholds live in nn-heatmap-layout. Note: `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md` (README only; no binary crops).

## Elastic-strain T-junction (Daniel t47u)
PASS also needs `panel_b_branch_arrows_ok` and `recommended_card_text_clearance_ok` in `qa/<fig>_forbid_reuse_1to1.json`. Elastic strain → vertical stem → horizontal T-bar → three heads into Recommended block depth, order depth, and ECTM head, 1:1 with ORIG. Recommended card labels do not overlap OMML. The wipe-not-reuse rule is unchanged. Note: `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`.

## FBG input and progressive heatmaps (Daniel t48u)
PASS also needs `fbg_input_topology_ok` and `heatmap_progressive_ok`. FBG/Guardian Input sparse Δλ(t) and dashed leaders match ORIG. Both trios progress: Output T → ε → q̇ and Validation Ref → Pred → Err. Identical copy-paste heatmaps fail. The second trio still needs the t46u native arrows (`validation_inter_heatmap_arrows_ok`). This lock is not Kevin OCR t48u. Note: `gold_bars/fig01_heatmap_progressive_t48u/README.md`.

## Arrows, heatmap blocks, Panel C (Daniel t49u)
PASS also needs `recommended_fork_clean_ok`, `polyline_text_clearance_ok`, `heatmap_ppt_blocks_ok`, `guardian_nn_vertical_ok`, `validation_bullet_layout_ok`, `panel_c_rtd_box_ok`, and `chassis_triple_arrow_ok`. The Recommended fork is one stem to three cards, with no extra mid-bar or side arrowheads that read as recommendation↔recommendation. t47u's stem, T-bar, and three heads stay. Inverse Head→ECTM / Q_rev / ε_pl polylines do not cover text. Heatmaps are PPT layered 2D color-blocks with optional grain, and both trios stay progressive. Guardian NN and FBG input sit lower in the frame. Validation bullets are larger, tighter, and less airy than a loose redraw. Panel C has its own RTD/thermometer box under the car. The three Chassis arrows into the right panel are unstacked. This lock is not Kevin layout t49u. Wipe-not-reuse is unchanged. No figure rebuild. Note: `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`. Harmony cites the clearance and vertical items; the thresholds live in nn-heatmap-layout.

## Scientific layout theory (Daniel t50u)
PASS also needs `sibling_panel_scale_ok`, `validation_match_output_scale_ok`, `bullet_type_scale_ok`, `band_aspect_ok`, and `layout_theory_ok` in `qa/<fig>_scientific_layout_theory.json`. Same-role trios stay within ±10%. Validation scale matches Output. Bullets stay horizontal at one size per role. Widen a band before stretching it tall. `sibling_panel_scale_ok` is also a field on the harmony JSON; the ±10% lives in [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory). t40u–t49u stay. No figure rebuild. Note: `gold_bars/fig01_validation_scale_layout_t50u/README.md`.

## Panel A chassis callout tips (Daniel t51u)
PASS also needs `chassis_callout_tip_ok`. Panel A RTD, multi-point T, and sparse ε callouts tip on measured ORIG sensor or fibre loci, not on a vague surface. Tip centroids are inventoried in `diag/<fig>_chassis_callout_tips.json` and listed in `measure_json[]`. The threshold lives in [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) and is cited by forbid-reuse. t40u referents, t41u loom tails, t46u Panel B tips, and Daniel t49u's Panel C box and triple arrows stay. No figure rebuild. Note: `gold_bars/fig01_chassis_callout_tips_t51u/README.md`.

## General
Clearance, full OMML, arrow+tail, layered ORIG-grade UI for all panels. See botdraw locked stack (t12u MSO + t13u OCR proportion).
