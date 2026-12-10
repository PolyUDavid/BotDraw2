---
name: paper-figure-forbid-reuse-1to1
description: >-
  Use before the next paper figure (Daniel t37u–t49u): do not reuse a previous
  figure or redraw, trace each figure serially 1:1 from its own ORIG, measure
  arrow tip and tail, confirm one figure at a time, trace Panel B backbone
  arrows 1:1 from a measure-once edge inventory, measure ORIG proportions
  before drawing px→PPT 1:1, match arrow bends, layer stack, and font roles,
  and lock visual harmony to paper-figure-visual-layout-harmony (t45u).
  t46u, Fig01 t48u, Daniel t49u, and t51u chassis_callout_tip_ok locks point at
  paper-figure-nn-heatmap-layout. Panel A RTD / multi-point T / sparse ε
  tips land on measured sensor or fibre loci, with tip centroids in the
  measure JSON.
  t47u locks the Elastic-strain T-junction and Recommended-card versus OMML
  clearance. Daniel t49u also requires a clean one-stem Recommended fork
  (recommended_fork_clean_ok) without replacing t47u. Gates
  proportion_measure_ok, panel_b_arrows_1to1_ok, arrow_bend_match_ok,
  layer_overlap_ok, font_role_ok, panel_b_branch_arrows_ok,
  recommended_card_text_clearance_ok, plus text_marker_clearance_ok,
  module_gutter_ok, schematic_scale_ok, card_title_clearance_ok,
  visual_harmony_ok. Self-check SBS crop regions before PASS.
  Wipe-not-reuse is unchanged. Locked into botdraw. Runtime still loads
  botdraw once.
---
# paper-figure-forbid-reuse-1to1（Daniel t37u–t49u）

**失败类：** 拿上一张图或上一轮重绘当底复用；多图并行套同一模板；只量箭头尖不量尾；一张图还没确认就批量宣称 PASS；Panel B 骨干箭头没有整张 1:1；没量准就按感觉画比例；箭头弯折不跟 ORIG；层叠在一起（Q-FLN 与分支标题、ε 压进 Closure、Cross-Gating 头堆成一摞、字穿箭头）；同角色的 Q 与 ε 字号不一，或拥挤标签没调开。Daniel t49u 再加：Recommended 分叉多出中杠或侧边箭头，读成 recommendation↔recommendation。

Fig01 的线宽、双车、线束尾、热图和 Validation 边框见 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)。清单 `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`。弯折、叠层、字号清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`（只 checklist，不提交大体积 orig.png）。比例与间隙的不和谐（Fourier 堆叠、FBG 字压点、Guardian NN 过大、Validation 卡片吃标题）归 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。t46u 留白与硬件箭头、Fig01 t48u 热图循序渐进、Daniel t49u 箭头/热图色块/Panel C、t51u Panel A 尖点的阈值也在 nn-heatmap-layout。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`、`gold_bars/fig01_heatmap_progressive_t48u/README.md`、`gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`、`gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t47u 分叉清单 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。Daniel t50u 的版式理论在 [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)，不在这里另写阈值。第 1 条禁止复用（擦掉重画，不贴上一张）不因 t46u–t49u 或 t51u 改写。

## 硬合同（t37u–t41u）
1. **禁止复用。** 每张图只从该图自己的 ORIG 临摹。禁止把上一张 Fig、上一轮 PPTX、或「差不多」的车 / 网络 / 热图贴过来改名。可以沿用金标的分层画法，几何、朝向、线宽、标签必须重新量。复用上一张的测量当这一张 = FAIL。
2. **串行 1:1。** 一次只画一张。量测 → 一次 builder → gates → SBS，全部对照该图 ORIG。下一张不得提前套用上一张的坐标或模块。禁止先出一套再统一修。
3. **尖和尾都要量。** 每条 callout、RTD、温度计箭头写下 tip 与 tail 的 ORIG 落点。只校尖、尾悬空、或尾没有接到 ORIG 的那束线 = FAIL。Fig01 电池线束尾是 `arrow_loom_tail_ok`。
4. **一次一图确认。** 确认模式是单图：当前图的 gates 与 SBS 过了，才开始下一张。禁止用一张图的确认覆盖整套。用户未确认的图不得标 PASS。串行确认不是把 Catalog 逐条重载。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。

## 硬合同（t42u）
5. **Panel B 整张神经/模型骨干箭头 1:1 临摹。** 该面板里每一条架构箭头都对照 ORIG，不是抽样、不是示意图。
    - **边清单只量一次。** `diag/<fig>_workflow_edges.json` 写全 Panel B 的 `id, from, to, kind, head, tail, panel, route`。之后只按这份清单画。
    - **落笔配对** [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete)、[native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows)、[arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。
    - 门禁 `panel_b_arrows_1to1_ok`。缺边、方向反、头尾不在 ORIG 同一端点 = FAIL。没有 Panel B 的图在门禁里写 `panel_b: absent` 且不得用缺省冒充 true。

## 硬合同（t43u）
6. **先量准，再按正确比例画（`proportion_measure_ok`）。** 一次量完 ORIG，再 px→PPT 1:1。量：OCR 角色字号比、质心、gutter、箭头长度、NN 笔画与节点 px、车比例、热图分块、Panel B 块。
    - 配对 [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout) 与 [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure)。
    - PASS 前必须已有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`，或同等量测 JSON（字段覆盖角色比、质心、gutter，并在门禁 `measure_json` 里点名）。`diag/<fig>_measure_coords.json` 是分层落位的补充。
    - 没有这些 JSON 就宣称 PASS = FAIL。目测落位、最后整页放大 = FAIL。

## 硬合同（t44u）
7. **箭头弯折跟 ORIG（`arrow_bend_match_ok`）。** 每条有弯的箭头量 waypoint，不只量尖和尾。弯的个数、拐点顺序、拐向跟 ORIG，再 px→PPT 1:1。正交偏好（t29u）不能代替拐点位置。该弯却拉直、该直却多拐、拐点漂到别的模块 = FAIL。
    - waypoint 写入 `diag/<fig>_workflow_edges.json`：弯折边带 `waypoints[]`（ORIG 像素 `{x,y}`，按走向排序）。直边写空数组。
    - 落笔仍走 [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete) + [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows)。
8. **禁止叠层（`layer_overlap_ok`）。** 本该分开的层不得叠成一摞。点名失败：
    - Q-FLN 与分支标题叠在同一块墨迹上
    - ε 压进 Closure
    - Cross-Gating 头堆成一摞
    - 文字穿过箭头
    源图自己的科学叠放仍走 [paper-figure-semantic-overlap-exceptions](sand-workflow:paper-figure-semantic-overlap-exceptions)，不能用它放过新画出来的叠层。
9. **字号按角色调（`font_role_ok`）。** 同一角色的 Q 与 ε 用同一个量到的字号，禁止一个大一个小。拥挤标签要调开：扩框、换行或整组缩，标签仍留在 ORIG 的那一块，不叠死、不挤出框。配对 [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration) 与 [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout)。同 `(panel, role)` 的 max/min 仍 ≤ 1.08。
10. **PASS 前自检 SBS 裁切。** 整页看一眼不算。三类区域各做 SBS（ORIG | 重绘）再写 `pass`：每条弯折箭头；Q-FLN/分支标题、ε 与 Closure、Cross-Gating 头、字与箭头的交界；同角色 Q/ε 和每处拥挤标签。把查过的裁切记在 `sbs_regions[]`（`id`, `kind` 为 `bend`|`overlap`|`font`, `ok`）。缺一类，对应门禁就是 false。

## 硬合同（t45u）
11. **视觉和谐锁到比例技能（不在这里另写一套阈值）。** OCR 叠字通过，仍可能不和谐。PASS 前必须另有 `qa/<fig>_visual_layout_harmony.json`，且 `text_marker_clearance_ok`、`module_gutter_ok`、`schematic_scale_ok`、`card_title_clearance_ok`、`visual_harmony_ok` 都为 true。规则、Fig01 四原型（摊平四尺度 Fourier、Sparse FBG 输入对点、缩小 Guardian NN、Validation 卡片对标题）和 SBS `kind` 只以 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 为准。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。
    - 间距从**这一张** ORIG 重测。用上一张图或上一轮重绘的 gutter 来配平 = 复用 = FAIL。
    - 本文件的 `pass` 不能代替和谐文件的 `pass`。和谐文件缺了，或五项有一项 false，这张图不得宣称 PASS，也不得开始下一张。

## 硬合同（t46u）
12. **留白、热图间箭头、硬件箭头锁到 nn-heatmap（不在这里另写一套阈值）。** PASS 前 `qa/<fig>_nn_heatmap_layout.json` 里 `guardian_nn_heatmap_whitespace_ok`、`validation_inter_heatmap_arrows_ok`、`panel_b_hardware_arrows_ok`、`nn_line_weight_ok`、`whitespace_ratio_ok`、`sibling_edge_ok` 都为 true。规则只以 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) 为准。`qa/<fig>_visual_layout_harmony.json` 里的 `whitespace_ratio_ok` 与 `sibling_edge_ok` 也必须为 true。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`。留白比和箭头从这一张 ORIG 重测。用上一张的留白比或箭头坐标 = 复用 = FAIL。第 1 条不变。

## 硬合同（t47u）
13. **Panel B Elastic strain 分叉 1:1（`panel_b_branch_arrows_ok`）。** 从 Elastic strain 出发的这一支跟 ORIG：
    - 先一条竖茎（vertical stem）
    - 再一条水平 T 杠（horizontal T-bar）
    - T 杠上三个头，分别进入 Recommended 的 block depth、order depth、ECTM head
    三个目标都要被击中。茎在前、T 杠在后，禁止三根放射线，禁止把茎斜过去。头的左右顺序以这一张 ORIG 的量测为准；本锁的目标就是这三处。waypoint 写入 `diag/<fig>_workflow_edges.json`，`kind: elastic_strain_branch`。落笔仍是原生 `cxnSp` / `headEnd`，走 [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete) + [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows)。清单 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。没有这条分叉的图写 `elastic_strain_branch: absent`，不得缺字段冒充 true。t42u 骨干清单和 t46u 硬件清单仍然单独有效。
14. **Recommended 卡片标签不得压住 OMML（`recommended_card_text_clearance_ok`）。** 卡片上的标签文字与卡片内 OMML 公式墨迹不相交（IoU = 0），间隙 ≥ 0.35 × 标签字高。可以扩框、换行或整组缩标签。公式保持全真 OMML。把公式改成纯文本、切掉公式、或用白块盖住公式来腾位置 = FAIL。没有 Recommended 卡片时写 `recommended_card: absent`。
15. **第 1 条不改。** t47u 的茎、T 杠、三个头和标签间隙都从这一张 ORIG 重测。禁止把上一张图或上一轮 PPTX 的这支箭头贴过来改名。

## 硬合同（t48u）
16. **FBG 输入拓扑与两组热图循序渐进锁到 nn-heatmap（不在这里另写一套阈值）。** 这是 Daniel Fig01 t48u，不是 Kevin 的 OCR 叠字 t48u（`qa/<fig>_ocr_font_overlap.json` 仍单独有效）。PASS 前 `qa/<fig>_nn_heatmap_layout.json` 里 `fbg_input_topology_ok` 与 `heatmap_progressive_ok` 都为 true：FBG/Guardian Input 的稀疏 Δλ(t) 和虚线引线跟 ORIG；Output 的 T → ε → q̇ 与 Validation 的 Ref → Pred → Err 都循序渐进，禁止复制粘贴同一块热图。第二组 Ref→Pred→Err 的原生箭头仍是 t46u 的 `validation_inter_heatmap_arrows_ok`，必须同时为 true。清单 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。点、引线和热图都从这一张 ORIG 重测。贴上一轮的点或热图 = 复用 = FAIL。第 1 条不变。

## 硬合同（Daniel t49u）
17. **箭头、热图色块、Panel C 锁到 nn-heatmap（不在这里另写一套阈值）。** 这是 Daniel t49u，不是 Kevin 的同类型字号与叠图 t49u（`qa/<fig>_layout_type_shape.json` 仍单独有效）。PASS 前 `qa/<fig>_nn_heatmap_layout.json` 里下列字段都为 true：`recommended_fork_clean_ok`、`polyline_text_clearance_ok`、`heatmap_ppt_blocks_ok`、`guardian_nn_vertical_ok`、`validation_bullet_layout_ok`、`panel_c_rtd_box_ok`、`chassis_triple_arrow_ok`。规则只以 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) 为准。折线间隙、Guardian/FBG 高低、Validation 子弹的引用见 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)，数字不在那边重写。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。
    - Recommended 分叉是一根茎到三张卡片。禁止中杠或侧边多出的箭头把 recommendation 读成互相推荐。t47u 的 `panel_b_branch_arrows_ok`（竖茎、T 杠、三个头）和 `recommended_card_text_clearance_ok` 仍然要为 true；本条不代替它们。
    - Inverse Head→ECTM / Q_rev / ε_pl 折线不压文字。
    - 热图是 PPT 分层二维色块，颗粒可选。两组循序渐进（`heatmap_progressive_ok`）仍然要为 true。
    - Guardian NN 与 FBG input 在画框下部。
    - Validation 子弹更大、更紧、留白更少。
    - Panel C 在车下有独立的 RTD/温度计盒子。
    - Chassis 到右侧面板的三支箭头不叠在一起。
18. **第 1 条不改。** 擦掉重画，不贴上一张。茎、折线、色块、盒子和箭头都从这一张 ORIG 重测。贴上一张图或上一轮 PPTX = 复用 = FAIL。不重建已有的图来证明这条。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。

## 硬合同（t51u）
19. **Panel A 尖点锁到 nn-heatmap（不在这里另写一套阈值）。** PASS 前 `qa/<fig>_nn_heatmap_layout.json` 里 `chassis_callout_tip_ok` 为 true。Panel A 的 RTD、多点 T、稀疏 ε，尖落在这一张 ORIG 量到的传感器或光纤点上，不落在含糊的表面。尖心质心清单是 `diag/<fig>_chassis_callout_tips.json`，并且该路径在 `measure_json[]` 里。规则只以 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) 为准。清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t40u `arrow_referent_ok`、t41u `arrow_loom_tail_ok`、t46u `panel_b_hardware_arrows_ok`、Daniel t49u 的 `panel_c_rtd_box_ok` 与 `chassis_triple_arrow_ok` 仍然要为 true。贴上一轮的尖心坐标 = 复用 = FAIL。
20. **第 1 条不改。** t51u 的尖点从这一张 ORIG 重测。不重建图。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。Daniel t50u 的 `layout_theory_ok` 在 `qa/<fig>_scientific_layout_theory.json`，规则在 [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)，本文件不另写 ±10%。

## 门禁
`qa/<fig>_forbid_reuse_1to1.json`：`no_reuse_ok`, `serial_1to1_ok`, `tip_tail_measured_ok`, `one_fig_confirm_ok`, `panel_b_arrows_1to1_ok`, `proportion_measure_ok`, `arrow_bend_match_ok`, `layer_overlap_ok`, `font_role_ok`, `panel_b_branch_arrows_ok`, `recommended_card_text_clearance_ok`, `measure_json[]`, `sbs_regions[]`, `failing_ids[]`, `pass`。
任一项 false，或 `sbs_regions[]` 缺 bend / overlap / font → 不得宣称该图 PASS，不得开始下一张。t47u 另要求 Elastic-strain 分叉与 Recommended 标签的 SBS（`kind`: `elastic_strain_branch` | `recommended_omml`）。Fig01 同时要求 `qa/<fig>_nn_heatmap_layout.json` 里 `panel_b_arrows_1to1_ok`、`proportion_measure_ok`、`arrow_bend_match_ok`、`layer_overlap_ok`、`font_role_ok` 为 true，t46u 六项与 t48u 的 `fbg_input_topology_ok`、`heatmap_progressive_ok`、`validation_inter_heatmap_arrows_ok` 也为 true，Daniel t49u 的七项（`recommended_fork_clean_ok`、`polyline_text_clearance_ok`、`heatmap_ppt_blocks_ok`、`guardian_nn_vertical_ok`、`validation_bullet_layout_ok`、`panel_c_rtd_box_ok`、`chassis_triple_arrow_ok`）也为 true，t51u 的 `chassis_callout_tip_ok` 也为 true，且尖心质心清单在 `measure_json[]`。t45u 另要求 `qa/<fig>_visual_layout_harmony.json` 的五项和谐门禁以及 `whitespace_ratio_ok`、`sibling_edge_ok`、`sibling_panel_scale_ok` 都为 true。t50u 另要求 `qa/<fig>_scientific_layout_theory.json` 的 `layout_theory_ok` 为 true。

## 反馈
`user_feedback_*/t37u_t41u_forbid_reuse_1to1/` → 复用、串行、尖尾、单图确认。
`user_feedback_*/t42u_panel_b_arrows_1to1/` → Panel B 边清单。
`user_feedback_*/t43u_proportion_measure/` → 先量后画。
`user_feedback_*/t44u_arrow_bend_overlap_font/` → 弯折 waypoint、叠层、同角色字号。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`。
`user_feedback_*/t45u_visual_layout_harmony/` → 比例与间隙。规则在 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。
`user_feedback_*/t46u_nn_whitespace_arrow/` → 留白与硬件箭头。阈值在 nn-heatmap-layout。
`user_feedback_*/t47u_panel_b_branch_arrows/` → Elastic-strain 竖茎、T 杠、三个头，以及 Recommended 标签与 OMML。清单 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。
`user_feedback_*/t48u_heatmap_progressive/` → FBG 输入与两组热图。阈值在 nn-heatmap-layout。清单 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。Kevin OCR t48u 仍走 `ocr_font_overlap`，不在这里改。
`user_feedback_*/t49u_arrow_heatmap_panelc/` → Recommended 干净分叉、折线不压字、PPT 色块、Panel C、Chassis 三支箭头。阈值在 nn-heatmap-layout。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。Kevin layout t49u 仍走 `layout_type_shape`，不在这里改。第 1 条不改。
`user_feedback_*/t51u_chassis_callout_tips/` → Panel A 尖点。阈值在 nn-heatmap-layout。清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。第 1 条不改。不重建图。
