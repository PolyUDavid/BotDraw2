# gold_bars — BotDraw visual calibration (Kevin t53u)

Prose like "精致 / ORIG-grade" is **not** a stable gate. Use this crop library.

Each archetype:
- `orig.png` — ORIG pixel crop (source of truth)
- `pass_example.png` — last passing replica crop (ORIG placeholder until freeze)
- `checklist.md` — min layers / strokes / bans

## Archetypes
| id | purpose |
|----|---------|
| `brain_layered` | Fig01/Fig03 brain fineness |
| `gear_layered` | Fig03 gear mass |
| `axis_arrows_outward` | Fig09 axis tips outward |
| `type_title_body_caption` | type ladder (with PPT ruler) |
| `asset_icons_row` | t126 Kevin ORIG asset cards (orig.png + checklist.md; pass_example not frozen) |
| `owner_a2d_t24u` | t24u owner A-scheme 2D gold (pptx + prev + fbg_ref_crops + meta). Skill `paper-figure-a2d-gold-refine`. |
| `fig01_nn_heatmap_arrow_whitespace_t40u` | Daniel t40u Fig01 PASS checklist only (NN topology, Cycles-grade heatmap, callout referent, dense-panel whitespace). No owner screenshots. Skill `paper-figure-nn-heatmap-layout`. |
| `fig01_nn_line_arrow_car_heatmap_t41u` | Daniel t41u–t43u Fig01 PASS checklist only (ORIG-thin NN mesh, both cars 1:1, loom-joined arrow tails, heatmap composition, Validation borders, Panel B backbone arrows 1:1, measure-then-draw). No owner screenshots and no large orig.png. Skills `paper-figure-nn-heatmap-layout` and `paper-figure-forbid-reuse-1to1`. |
| `fig01_arrow_bend_overlap_font_t44u` | Daniel t44u Fig01 PASS checklist only (arrow bends match measured waypoints, no stacked layers, same-role fonts). No owner screenshots and no large orig.png. Skills `paper-figure-nn-heatmap-layout` and `paper-figure-forbid-reuse-1to1`. |
| `fig01_visual_layout_harmony_t45u` | Daniel t45u Fig01 PASS checklist only (flatten 4-scale Fourier, Sparse FBG input vs dots, shrink Guardian NN, Validation cards vs titles). No owner screenshots and no large orig.png. Skill `paper-figure-visual-layout-harmony`; t45u lock in `paper-figure-forbid-reuse-1to1`. |
| `fig01_nn_whitespace_arrow_t46u` | Daniel t46u Fig01 README only (ORIG whitespace / 留白 ratios for Guardian NN and its three heatmaps, native Ref/Pred/Err arrows, Panel B hardware arrow tips). No owner screenshots and no binary crops. Skill `paper-figure-nn-heatmap-layout`; `whitespace_ratio_ok` and `sibling_edge_ok` also cited by `paper-figure-visual-layout-harmony`. |
| `fig01_panel_b_branch_arrows_t47u` | Daniel t47u Fig01 README only (Elastic-strain vertical stem → horizontal T-bar → three heads into Recommended block depth, order depth, and ECTM head). No owner screenshots and no binary crops. Skill `paper-figure-forbid-reuse-1to1`. |
| `fig01_heatmap_progressive_t48u` | Daniel t48u Fig01 README only (sparse FBG/Guardian Input Δλ(t) with dashed leaders; Output T/ε/q̇ and Validation Ref/Pred/Err both progress; no copy-paste heatmaps). Not Kevin OCR t48u. No owner screenshots and no binary crops. Skill `paper-figure-nn-heatmap-layout`. |
| `fig01_t49u_arrow_heatmap_panelc` | Daniel t49u Fig01 README only (clean Recommended T-fork, Inverse Head polylines clear of text, PPT layered 2D heatmap blocks with optional grain, Guardian NN and FBG input lower in the frame, tighter Validation bullets, Panel C RTD box under the car, unstacked Chassis arrows). Not Kevin layout t49u. No owner screenshots and no binary crops. No figure rebuild. Skill `paper-figure-nn-heatmap-layout`; cited by `paper-figure-forbid-reuse-1to1` and `paper-figure-visual-layout-harmony`. |
| `fig01_validation_scale_layout_t50u` | Daniel t50u Fig01 README only (LTR/TTB flow, hierarchy by saturation/detail/grouping, same-role trio scale ±10%, Validation scale matches Output, horizontal one-size-per-role type, widen before stretch-tall). No owner screenshots and no binary crops. No figure rebuild. Skill `paper-figure-scientific-layout-theory`; `sibling_panel_scale_ok` also cited by `paper-figure-visual-layout-harmony`. |
| `fig01_chassis_callout_tips_t51u` | Daniel t51u Fig01 README only (Panel A RTD / multi-point T / sparse ε tips on measured sensor or fibre loci, tip-centroid inventory in the measure JSON). No owner screenshots and no binary crops. No figure rebuild. Skill `paper-figure-nn-heatmap-layout`; cited by `paper-figure-forbid-reuse-1to1`. |

See skill `paper-figure-gold-bar-calibration`.

## 跨 bot（t54u）
本目录是「精致度」的可执行标准。新 bot 最小包必须包含 `gold_bars/`；缺目录则 scene-ui / 大脑精致度不可宣称 PASS。
