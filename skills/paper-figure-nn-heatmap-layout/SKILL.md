---
name: paper-figure-nn-heatmap-layout
description: >-
  Use when a neural-net schematic, heatmap, callout, car, or dense panel drifts
  from ORIG (Daniel t40u–t44u, t46u, t48u, t49u, t51u): full topology, ORIG-thin mesh,
  both cars 1:1, loom-joined RTD/thermometer tails, ORIG heatmap composition
  including T(x,y,z,t) with no invented tilt, clear Validation Comparison
  borders, Panel B backbone arrows 1:1, measure-once px→PPT proportions,
  arrow bends that match measured waypoints, no stacked overlapping layers,
  same-role fonts, Guardian NN plus three-heatmap 留白 within ±15%, native
  arrows between Validation Ref/Pred/Err, Panel B hardware arrows 1:1,
  sparse FBG/Guardian Input Δλ(t) with dashed leaders, progressive heatmaps
  in both trios, a clean Recommended T-fork (one stem to three cards, no
  extra mid-bar or side arrowheads), Inverse Head polylines clear of text,
  PPT layered 2D heatmap blocks with optional grain, Guardian NN and FBG
  input lower in the frame, larger tighter Validation bullets, an independent
  Panel C RTD/thermometer box under the car, and unstacked Chassis arrows
  to the right panel. Panel A RTD, multi-point T, and sparse ε callouts
  tip on measured ORIG sensor or fibre loci (chassis_callout_tip_ok), with
  tip centroids in the measure JSON, not on a vague surface. Gates nn_schematic_ok, heatmap_grade_ok,
  arrow_referent_ok, whitespace_ok, nn_line_weight_ok, cars_1to1_ok,
  arrow_loom_tail_ok, heatmap_orig_match_ok, validation_panel_ok,
  panel_b_arrows_1to1_ok, proportion_measure_ok, arrow_bend_match_ok,
  layer_overlap_ok, font_role_ok, guardian_nn_heatmap_whitespace_ok,
  validation_inter_heatmap_arrows_ok, panel_b_hardware_arrows_ok,
  whitespace_ratio_ok, sibling_edge_ok, fbg_input_topology_ok,
  heatmap_progressive_ok, recommended_fork_clean_ok,
  polyline_text_clearance_ok, heatmap_ppt_blocks_ok, guardian_nn_vertical_ok,
  validation_bullet_layout_ok, panel_c_rtd_box_ok, chassis_triple_arrow_ok,
  chassis_callout_tip_ok. Locked into botdraw. Kevin OCR t48u and Kevin layout t49u are different
  gates and stay.
---
# paper-figure-nn-heatmap-layout（Daniel t40u · t41u · t42u · t43u · t44u · t46u · t48u · t49u · t51u）

**失败类：** 网络图画成空壳或粗线网格、热图达不到 Cycles 级或构图偏离 ORIG、标注箭头没扎到同一物理对象或尾没接入电池线束、双车不 1:1、Validation Comparison 边框不清、Panel B 神经/模型骨干箭头没有整张 1:1、未先量测就按感觉落比例、箭头弯折不跟 ORIG、层叠在一起、同角色字号不齐或标签挤死、密图面板里留大块死白。t46u 再加：Guardian NN 与三张热图的留白比偏离 ORIG、Validation 的 Ref/Pred/Err 之间没有原生箭头或被高空柱隔开、NN 网格加粗到难看、Chassis 箭头尖不清楚、Chassis / interrogator / cycler / NN 的硬件箭头清单不 1:1。t48u 再加：FBG/Guardian Input 的稀疏 Δλ(t) 或虚线引线不跟 ORIG、Output 的 T/ε/q̇ 或 Validation 的 Ref/Pred/Err 不是循序渐进、两张热图是同一块复制粘贴。Daniel t49u 再加：Recommended 分叉多出中杠或侧边箭头、读成 recommendation↔recommendation；Inverse Head→ECTM / Q_rev / ε_pl 折线压字；热图不是 PPT 分层二维色块；Guardian NN 或 FBG input 浮在画框上部；Validation 子弹偏小、偏松、留白过多；Panel C 车下没有独立 RTD/温度计盒子；Chassis 到右侧面板的三支箭头叠成一根。t51u 再加：Panel A 的 RTD、多点 T 或稀疏 ε 尖落在机箱表面、光纤中段或一整块区域上，而不是量到的那一个传感器或光纤点；尖心质心没有写入量测 JSON。

金标：`gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md`（t40u）、`gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`（t41u–t43u）、`gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`（t44u）、`gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`（t46u）、`gold_bars/fig01_heatmap_progressive_t48u/README.md`（t48u）、`gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`（Daniel t49u）、`gold_bars/fig01_chassis_callout_tips_t51u/README.md`（t51u）。都只文字，不含主人私有截图，不提交大体积 orig.png。不重建图。t47u 的 Elastic-strain T 形分叉不在本文件另写阈值，见 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)；Daniel t49u 只加「一根茎、禁止多余箭头」，不替换 t47u。Kevin 的 OCR 叠字 t48u（`qa/<fig>_ocr_font_overlap.json`）和 Kevin 的同类型字号与叠图 t49u（`qa/<fig>_layout_type_shape.json`）是另外两道门，本文件不改写它们。

## 硬合同（t40u）
1. **神经网络全拓扑（`nn_schematic_ok`）。** 画出 ORIG 上看得见的每一层、节点行、skip/残差和层间连线。先写 `diag/<fig>_nn_topology.json`（层名、节点数、边）。标了 "NN" 的圆角矩形、单色灰卡、没有节点的壳 = 空壳 = FAIL。拓扑跟 ORIG（谁连谁），禁止换成通用 MLP。
2. **热图 Cycles 级或同等（`heatmap_grade_ok`）。** 色图、动态范围、空间结构对齐 ORIG。达到 Blender Cycles 观感，或同等：平滑、可辨结构。糊截图、色阶海报块、一块平涂冒充热图 = FAIL。B 槽热图仍走 [paper-figure-b-blender](sand-workflow:paper-figure-b-blender) 的 Confirmation Cycles；2D 科学热图可以用同等观感的矢量单元或高分辨率栅格。
3. **标注箭头扎同一物理参照，并校比例与对齐（`arrow_referent_ok`）。** 每个 callout 尖落在 ORIG 的同一物理对象上（同一芯片、曲线峰、热图单元、神经元或 inset），尖心在该对象墨迹上。比例跟 ORIG：头肉眼可辨，既不巨也不发丝。杆的接近角跟 ORIG。扎到旁边空白或兄弟模块 = FAIL。长度与正交仍归 [arrow-proofread](sand-workflow:paper-figure-arrow-proofread) / [arrow-proportion](sand-workflow:paper-figure-arrow-proportion)。
4. **密图面板禁大块死白（`whitespace_ok`）。** 密图面板内部，ORIG 有模块、标签、热图或连线的区域不得留大块空白。内容包围盒对照 ORIG 占位。面板之间的外边距和 gutter 可以留；面板内部能再塞进一个模块的空洞 = FAIL。空壳细节同时过 [panel-block-detail](sand-workflow:paper-figure-panel-block-detail)。t46u 的 `whitespace_ratio_ok` 是留白比例（±15%），不代替这一条，也不放宽它。

## 硬合同（t41u）
5. **NN 线宽跟 ORIG 细网格（`nn_line_weight_ok`）。** 神经元连线、网格和层间边用 ORIG 上量到的细笔画。粗黑杠、发胖描边、把细网格画成粗导线 = FAIL。先量笔画像素再落线。t46u：现稿比 ORIG 更细时，只许略加粗到量到的那一笔，网格仍须纤细。加粗越过 ORIG、或画成难看的粗线（ugly-thick）= FAIL。
6. **两辆车都 1:1（`cars_1to1_ok`）。** 图上两辆车各自按自己的 ORIG 轮廓、比例、朝向和零件层级临摹。禁止一辆精画、另一辆用简化剪影或把 A 车零件挪到 B 车。金标只规定层数画法，不代替这张图的车体测量。
7. **RTD / 温度计箭头尾接入电池线束（`arrow_loom_tail_ok`）。** 尖仍满足 `arrow_referent_ok`。尾端必须接到 ORIG 的同一束电池线（battery loom），尾心落在线束墨迹上。尾悬空、接到旁边模块、或只校了尖没校尾 = FAIL。尖和尾都要量。
8. **热图构图跟 ORIG（`heatmap_orig_match_ok`）。** 在色级之上，分块、朝向和标注跟 ORIG。ORIG 上有的 `T(x,y,z,t)` 标签必须在。ORIG 接近正交就画近正交；禁止自作主张加倾斜透视。色图与动态范围仍归 `heatmap_grade_ok`。
9. **Validation Comparison 边框清楚（`validation_panel_ok`）。** 该面板的边框和分栏线按 ORIG 画清：线可见、不缺边、不被热图或文字吃掉。缺边或糊边 = FAIL。

## 硬合同（t42u）
10. **Panel B 整张神经/模型骨干箭头 1:1（`panel_b_arrows_1to1_ok`）。** Panel B 里每一条神经网络或模型骨干架构箭头都按 ORIG 临摹：数量、方向、`from→to`、走线、头尾落点。禁止只画主干、用示意图箭头代替、或复用别的面板的边。
    - **先量一次边清单。** 写入 `diag/<fig>_workflow_edges.json`（`id, from, to, kind, head, tail, panel, route`），`panel` 标出 Panel B。量完不再凭印象补边。
    - **落笔走已锁定的三份技能：** [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete) + [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows) + [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。原生 `cxnSp`/`headEnd`，正交弯折与端点接满仍有效。
    - 缺一条、方向反、头尾不在 ORIG 同一端点 = FAIL。

## 硬合同（t43u）
11. **先量准，再按正确比例画（`proportion_measure_ok`）。** 一次量完 ORIG，再把像素 1:1 映到 PPT。量这些：OCR 角色字号比、质心、gutter、箭头长度、NN 笔画与节点 px、两车比例、热图分块、Panel B 块。禁止目测落位或最后整页放大当修复。
    - 配对 [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout) 与 [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure)。
    - PASS 前必须已有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`，或同等量测 JSON（`diag/<fig>_measure_coords.json` 可作补充，不能代替这两份，除非其中字段覆盖角色比、质心和 gutter，并在门禁里注明 `measure_json`）。
    - 没有这两份（或注明的同等 JSON）就宣称 PASS = FAIL。

## 硬合同（t44u）
12. **箭头弯折跟 ORIG（`arrow_bend_match_ok`）。** 量每条弯折箭头的 waypoint，不只量尖尾或只写「正交」。弯的个数、拐点顺序和拐向跟 ORIG，px→PPT 1:1。写入 `diag/<fig>_workflow_edges.json` 的 `waypoints[]`。该弯却拉直、该直却多拐、拐点不在量到的位置 = FAIL。走线技能仍是 [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete)。
13. **禁止叠层（`layer_overlap_ok`）。** 分开的层不得叠成一摞。点名失败：Q-FLN 与分支标题叠在一起；ε 压进 Closure；Cross-Gating 头堆成一摞；文字穿过箭头。源图科学叠放的例外账不放过这些新叠层。
14. **字号按角色调（`font_role_ok`）。** 同一角色的 Q 与 ε 共用一个量到的字号。拥挤标签扩框、换行或整组缩，仍留在 ORIG 的那一块。同 `(panel, role)` max/min ≤ 1.08，配对 [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration)。
15. **PASS 前自检 SBS 裁切。** 弯折、叠层、字号三类区域各做 SBS 再写 `pass`。没裁的那一类，对应门禁为 false。流程与 `sbs_regions[]` 见 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。

## 硬合同（t46u）
16. **Guardian NN 与三张热图的留白跟 ORIG（`guardian_nn_heatmap_whitespace_ok`，`whitespace_ratio_ok`）。** Guardian NN 块，以及 ORIG 上与它成组的三张热图（Fig01 为 Output 的 T、ε、q̇），各自的留白比 `r = 空白像素 / 该块包围盒像素`。`|r_redraw / r_orig − 1| ≤ 0.15`。`r_orig = 0` 时，重绘也必须是 0。空白按同一套算法在 ORIG 和重绘上量：包围盒里不是墨迹、不是热图色、不是节点的像素。留白还要落在 ORIG 的位置；比例碰巧一样、空白换到另一侧 = `guardian_nn_heatmap_whitespace_ok` false。`whitespace_ratio_ok` 只锁这个 ±15% 标量；标量失败时两项都 false。写入 `diag/<fig>_whitespace_ratio.json`（`region`, `orig_ratio`, `redraw_ratio`, `band`）。没有这份 JSON 就宣称这两项 PASS = FAIL。t40u 的 `whitespace_ok` 仍然有效。
17. **兄弟边（`sibling_edge_ok`）。** Guardian NN 与这三张热图、以及三张热图彼此，ORIG 上相邻的那一条边仍相邻。沿该边的间隙 `g` 满足 `|g_redraw / g_orig − 1| ≤ 0.15`；`g_orig = 0` 时重绘间隙也是 0。禁止把兄弟边拉开成高空柱（高度达到热图块高、宽度 > 1.15 × ORIG 间隙的竖空带），也禁止把有间隙的两边并成一条缝（ORIG 间隙 > 0 而重绘 < 0.85 × ORIG）。每个标签最近的兄弟模块必须仍是 ORIG 上最近的那一个。阈值只写在这里。[paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 引用这两项，不另写一套。
18. **Validation Ref / Pred / Err 之间用原生箭头，禁止高空柱（`validation_inter_heatmap_arrows_ok`）。** Ref、Pred、Err 之间的箭头是原生 `cxnSp` / `headEnd`，数量、方向、头尾落点跟 ORIG 1:1。序列方向是 Ref→Pred→Err：清单里有 Ref→Pred 和 Pred→Err；ORIG 在这三张之间另有的箭头也要在，禁止多画。箭头画在热图之间的间隙里。禁止用高空柱代替箭头。缺一条、方向反、或用空白柱填槽 = FAIL。落笔走 [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows)。边写入 `diag/<fig>_workflow_edges.json`，`kind: validation_inter_heatmap`。t48u 再次点名这一条，不另开第二套箭头门禁。
19. **NN 网格略向 ORIG 加粗，仍纤细（`nn_line_weight_ok`）。** 见第 5 条。只允许把偏细的网格略加粗到量到的 ORIG 笔画。仍然纤细。粗黑杠、发胖描边、难看的粗线 = FAIL。
20. **Chassis 尖清楚，硬件箭头清单 1:1（`panel_b_hardware_arrows_ok`）。** Panel B 硬件箭头按这一张 ORIG 写入同一份 `diag/<fig>_workflow_edges.json`（`panel: B`, `kind: hardware`）：
    - chassis → structure：尖心落在结构墨迹上，头清楚可见，不埋进机箱、不悬在空白里
    - chassis → thermometers：尖心落在温度计墨迹上，头同样清楚
    - chassis ↔ interrogator：ORIG 有的每个方向都在
    - interrogator ↔ cycler：ORIG 有的每个方向都在
    - interrogator → NN：头尾落在 ORIG 的同一端点
    缺一条、方向反、尖不清楚 = FAIL。t42u 的 `panel_b_arrows_1to1_ok`（神经/模型骨干）仍然有效。硬件清单不能代替骨干清单。Elastic-strain 的竖茎和 T 杠是 t47u，见 forbid-reuse，不写进这一条。
21. **PASS 前再裁三处 SBS。** Guardian NN + 三张热图的留白、Ref/Pred/Err 箭头间隙、chassis 尖与 interrogator 相关边，各做一张 SBS。`sbs_regions[]` 增加 `kind`: `whitespace` | `inter_heatmap_arrow` | `hardware_arrow`。缺一类，对应 t46u 门禁为 false。t44u 的 bend / overlap / font 裁切仍然要有。

## 硬合同（t48u）
22. **FBG / Guardian Input 的稀疏 Δλ(t) 与虚线引线跟 ORIG（`fbg_input_topology_ok`）。** Input 上的 Δλ(t) 是稀疏点，不是填满的网格。点的个数、在不在、ORIG 像素位置跟这一张 ORIG。每条引线是虚线，起点和终点接到 ORIG 的同一对标签和点。虚线画成实线、引到别的点、少一条、或把稀疏点画密 = FAIL。写入 `diag/<fig>_fbg_input_topology.json`（`id`, `orig_xy`, `leader_from`, `leader_to`, `dashed`）。没有这份 JSON 就宣称 PASS = FAIL。尺度和「输入字不压点」仍归 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 的 `fbg_dots`；这里锁拓扑和引线。
23. **两组热图都循序渐进（`heatmap_progressive_ok`）。** 两个 trio 都按 ORIG 的顺序渐变，禁止两张热图是同一块复制粘贴：
    - Output：T → ε → q̇
    - Validation：Ref → Pred → Err
    每一步的色图结构跟 ORIG 的那一步，并且和同组相邻张可区分。把一张热图复制到另一张、或三张色块相同而 ORIG 是递进 = FAIL。写入 `diag/<fig>_heatmap_progressive.json`（`trio`, `order`, `distinct_from_sibling`）。t41u 的 `heatmap_orig_match_ok` 与 `heatmap_grade_ok` 仍然有效。
24. **第二组 Ref→Pred→Err 的原生箭头保持 t46u。** `heatmap_progressive_ok` 不代替 `validation_inter_heatmap_arrows_ok`。第二组在循序渐进之外，仍必须有第 18 条的原生箭头（Ref→Pred、Pred→Err）。两项都要为 true。
25. **PASS 前 SBS。** FBG Input 的点和虚线引线、Output 三张、Validation 三张，各做 SBS。`sbs_regions[]` 增加 `kind`: `fbg_input` | `heatmap_output_trio` | `heatmap_validation_trio`。缺一类，对应 t48u 门禁为 false。

## 硬合同（Daniel t49u）
这是 Daniel 的箭头、热图色块和 Panel C 锁。不是 Kevin 的同类型字号与叠图 t49u。t40u–t48u 的门禁全部保留。禁止复用（擦掉重画）不在这里改写，见 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。

26. **Recommended T 形分叉是一根茎到三张卡片（`recommended_fork_clean_ok`）。** 这一支是一根茎，然后进入三张 Recommended 卡片。禁止在横杠中段或侧边再加箭头，让人读成 recommendation↔recommendation（卡片互相推荐）。t47u 的 Elastic-strain 竖茎 → 水平 T 杠 → 三个头（block depth、order depth、ECTM head）仍然有效；本条不另写那三个目标，只锁分叉干净：一根茎、三个头，中杠和侧边没有多余箭头。多一个中段箭头、侧向箭头、或第二根茎 = FAIL。写入 `diag/<fig>_workflow_edges.json`，`kind: recommended_fork`。没有这支分叉的图写 `recommended_fork: absent`，不得缺字段冒充 true。
27. **Inverse Head→ECTM / Q_rev / ε_pl 折线不压文字（`polyline_text_clearance_ok`）。** Inverse Head→ECTM、Inverse Head→Q_rev、Inverse Head→ε_pl 这三条折线的笔画不得盖住文字或 OMML（IoU = 0），间隙 ≥ 0.35 × 邻近字高。压字、切开公式、或用白块盖字腾路 = FAIL。waypoint 写入同一份边清单，`kind: inverse_head_polyline`。没有这组折线时写 `inverse_head_polyline: absent`。t44u 的「字穿箭头」仍然有效；本条点名这三根折线。间隙数字只写在这里。[paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 引用本条，不另写一套。
28. **热图是 PPT 分层二维色块，颗粒可选（`heatmap_ppt_blocks_ok`）。** 每张热图用 PowerPoint 分层的二维色块（多层原生填充）。ORIG 看得见颗粒时，可以再加一层轻颗粒；ORIG 平滑就保持平滑，禁止凭空铺噪点。一块平涂、糊截图、或自作倾斜透视 = FAIL。色图、动态范围、`T(x,y,z,t)` 和近正交仍归 `heatmap_grade_ok` 与 `heatmap_orig_match_ok`：分层色块必须带上 ORIG 的结构，才算 t40u 的「同等」。**两组都保持循序渐进。** `heatmap_progressive_ok` 仍然必须为 true（Output T→ε→q̇，Validation Ref→Pred→Err）。本条不代替循序渐进，也不许把两张热图复制粘贴。
29. **Guardian NN 与 FBG input 放在画框下部（`guardian_nn_vertical_ok`）。** 这两块跟这一张 ORIG 的偏低位置 1:1：各自的垂直中心相对 ORIG 的偏差 ≤ 画框高度的 4%。Fig01 的 ORIG 把它们放在画框下半部；重绘把任一块抬过画框中线，或相对 ORIG 上移超过 4% = FAIL。尺度仍归 t45u 的 `schematic_scale_ok`；拓扑仍归 `nn_schematic_ok` 与 `fbg_input_topology_ok`。本条只锁高低。写入 `diag/<fig>_guardian_vertical.json`（`id`, `orig_cy`, `redraw_cy`, `frame_h`）。没有这组块时写 `guardian_nn_fbg: absent`。没有这份 JSON 就宣称本项 PASS = FAIL。
30. **Validation 子弹更大、更紧、留白更少（`validation_bullet_layout_ok`）。** 对照这一张 ORIG 的 Validation 子弹列，不要画成又小又疏的一列：
    - 字高 ≥ 0.92 × ORIG 子弹字高（画小了 = FAIL）
    - 相邻子弹间隙 ≤ 1.08 × ORIG 间隙（拉开了 = FAIL）
    - 子弹列内部留白比 ≤ 1.15 × ORIG（更空 = FAIL）
    子弹彼此不相交。t45u 的卡片对标题不代替这一条。没有 Validation 子弹时写 `validation_bullets: absent`。
31. **Panel C 在车下有独立的 RTD/温度计盒子（`panel_c_rtd_box_ok`）。** Panel C 自己有一个 RTD/温度计盒子，放在车体下方，有自己的边框。它不在车的剪影里面，也不是把 Panel B 的温度计或电池线束尾抄过来。盒子缺失、ORIG 在车下而重绘放到旁边或上方、或与 Panel B 共用同一个盒子 = FAIL。`arrow_loom_tail_ok` 仍然单独有效。写入 `diag/<fig>_panel_c_rtd.json`（`box_bbox`, `under_car`, `independent`）。没有 Panel C 时写 `panel_c_rtd: absent`。没有这份 JSON 就宣称本项 PASS = FAIL。
32. **Chassis 到右侧面板的三支箭头不叠在一起（`chassis_triple_arrow_ok`）。** 从 Chassis 指向右侧面板的三支箭头各自有尾、有头、有自己的杆。禁止三支叠成一根杆或一个箭头。杆可以共用离开 Chassis 的短引出段，之后必须分开；沿程重合 = 叠在一起 = FAIL。少一支、并成一支、或三个头落在同一点而 ORIG 是三个落点 = FAIL。三个目标从这一张 ORIG 量，不在本锁里另起名字。写入边清单，`kind: chassis_right_panel`，三条都在。t46u 的 `panel_b_hardware_arrows_ok` 仍然单独有效。没有这三支时写 `chassis_right_panel: absent`。
33. **PASS 前 SBS。** 七处各做 SBS：Recommended 分叉、Inverse Head 折线、热图色块、Guardian/FBG 高低、Validation 子弹、Panel C 的 RTD 盒、Chassis 三支箭头。`sbs_regions[]` 增加 `kind`: `recommended_fork` | `inverse_polyline` | `heatmap_blocks` | `guardian_vertical` | `validation_bullets` | `panel_c_rtd` | `chassis_triple`。缺一类，对应 t49u 门禁为 false。t44u–t48u 已有的裁切种类仍然要有。

## 硬合同（Daniel t51u）
t40u–t49u 的门禁全部保留。本条不代替 `arrow_referent_ok`（任何 callout 仍扎同一物理对象）、`arrow_loom_tail_ok`（尾仍接线束）、`panel_b_hardware_arrows_ok`（Panel B 硬件尖）、`panel_c_rtd_box_ok`（车下的盒子）或 `chassis_triple_arrow_ok`（三支不叠）。禁止复用不在这里改写。不重建图。

34. **Panel A 的 RTD / 多点 T / 稀疏 ε 尖落在量到的传感器或光纤点上（`chassis_callout_tip_ok`）。** 只锁 Panel A 的这三类 callout。尖心必须落在这一张 ORIG 上量到的那一个传感器或光纤点，不是含糊的表面：机箱外壳、结构面、面板内部、光纤中段、或只写「在 chassis 上」。
    - 量测写入 `diag/<fig>_chassis_callout_tips.json`，并把该路径列入 `qa/<fig>_nn_heatmap_layout.json` 的 `measure_json[]`。没有这份清单就宣称本项 PASS = FAIL。
    - 每一行：`id`, `panel: "A"`, `kind`（`rtd` | `multi_point_t` | `sparse_eps`）, `locus_id`, `locus_class`（`sensor` | `fibre`）, `orig_tip_centroid` `{x,y}`, `redraw_tip_centroid` `{x,y}`。坐标是 ORIG 像素。
    - `locus_id` 点名一个传感器或一个光纤点。裸的表面词（chassis、surface、body、panel、region、structure，或没有点名的 fibre span）不是 locus。
    - 两个质心都在该点的墨迹上，不在周围表面的墨迹上。`|redraw − orig| ≤ max(4 px, 0.35 × 该点直径)`。
    - 行数跟 ORIG 的这三类 callout 一致。少一条、多一条、或尖落到旁边的表面 = FAIL。
    - 没有这三类 Panel A callout 时写 `chassis_callouts: absent`，不得缺字段冒充 true。
    - PASS 前 SBS：`sbs_regions[]` 增加 `kind: chassis_callout_tip`。缺这一类，本项为 false。
    清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。[paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) 引用本条，不另写阈值。尖和尾仍从这一张 ORIG 重测；贴上一轮的质心 = 复用 = FAIL。

## 门禁
`qa/<fig>_nn_heatmap_layout.json`：`nn_schematic_ok`, `heatmap_grade_ok`, `arrow_referent_ok`, `whitespace_ok`, `nn_line_weight_ok`, `cars_1to1_ok`, `arrow_loom_tail_ok`, `heatmap_orig_match_ok`, `validation_panel_ok`, `panel_b_arrows_1to1_ok`, `proportion_measure_ok`, `arrow_bend_match_ok`, `layer_overlap_ok`, `font_role_ok`, `guardian_nn_heatmap_whitespace_ok`, `whitespace_ratio_ok`, `sibling_edge_ok`, `validation_inter_heatmap_arrows_ok`, `panel_b_hardware_arrows_ok`, `fbg_input_topology_ok`, `heatmap_progressive_ok`, `recommended_fork_clean_ok`, `polyline_text_clearance_ok`, `heatmap_ppt_blocks_ok`, `guardian_nn_vertical_ok`, `validation_bullet_layout_ok`, `panel_c_rtd_box_ok`, `chassis_triple_arrow_ok`, `chassis_callout_tip_ok`, `measure_json[]`, `sbs_regions[]`, `failing_ids[]`, `pass`。
任一项 false，缺少比例量测 JSON、`diag/<fig>_whitespace_ratio.json`、`diag/<fig>_fbg_input_topology.json`、`diag/<fig>_heatmap_progressive.json`、`diag/<fig>_guardian_vertical.json`、`diag/<fig>_panel_c_rtd.json` 或 `diag/<fig>_chassis_callout_tips.json`，或 `sbs_regions[]` 缺 bend / overlap / font / whitespace / inter_heatmap_arrow / hardware_arrow / fbg_input / heatmap_output_trio / heatmap_validation_trio / recommended_fork / inverse_polyline / heatmap_blocks / guardian_vertical / validation_bullets / panel_c_rtd / chassis_triple / chassis_callout_tip → 不得宣称 PASS，不得上传 Drive。散文「ORIG 级」不能代替这些字段。没有 FBG Input 的图在门禁里写 `fbg_input: absent`；没有 Recommended 分叉、Inverse Head 折线、Guardian/FBG 块、Validation 子弹、Panel C、Chassis 三支箭头或 Panel A 的 RTD/多点 T/稀疏 ε callout 时，写对应的 `absent`，不得缺字段冒充 true。`chassis_callout_tip_ok` 还要求尖心质心清单出现在 `measure_json[]`。Kevin OCR t48u 与 Kevin layout t49u 仍单独过，不能用本文件的 `pass` 代替。t50u 的版式理论是另一份 JSON，不在这里改写。

## 反馈
`user_feedback_*/t40u_nn_heatmap_arrow_whitespace/` → 本技能 + botdraw。
`user_feedback_*/t41u_nn_line_arrow_car_heatmap/` → 线宽、双车、线束尾、热图构图、Validation 边框。
`user_feedback_*/t42u_panel_b_arrows_1to1/` → Panel B 边清单与箭头。
`user_feedback_*/t43u_proportion_measure/` → 先量后画。
`user_feedback_*/t44u_arrow_bend_overlap_font/` → 弯折、叠层、字号。流程禁复用见 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。
`user_feedback_*/t46u_nn_whitespace_arrow/` → 留白比、兄弟边、Ref/Pred/Err 原生箭头、线宽略加粗、硬件箭头。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`。
`user_feedback_*/t48u_heatmap_progressive/` → FBG 稀疏 Δλ(t) 与虚线引线、两组热图循序渐进。清单 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。Kevin OCR t48u 不在这个目录里改。
`user_feedback_*/t49u_arrow_heatmap_panelc/` → Recommended 干净分叉、Inverse Head 折线不压字、PPT 分层色块、Guardian/FBG 偏低、Validation 子弹、Panel C 独立 RTD 盒、Chassis 三支箭头不叠。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。Kevin layout t49u 不在这个目录里改。不重建图。
`user_feedback_*/t51u_chassis_callout_tips/` → Panel A 的 RTD / 多点 T / 稀疏 ε 尖点与质心清单。清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t40u–t49u 不在这个目录里改。不重建图。
