---
name: paper-figure-quality-merge
description: >-
  Locked stack mirrors botdraw including t22–t49 (ortho arrows, arrow-proofread
  校审, panel-block-detail, nn-heatmap-layout, forbid-reuse-1to1, bend match,
  visual-layout-harmony, t46u whitespace, t47u T-junction, t48u progressive
  heatmaps, Daniel t49u fork/heatmap blocks/Panel C, t50u
  scientific-layout-theory, t51u chassis_callout_tip_ok,
  nexus-fast-1to1 after Fig1 v14/Fig2 v7). Runtime: botdraw once.
  Quality-first 1:1; after gold accept, ≤10 min/fig via measure-once path.
---
# quality-merge

入口 [botdraw](sand-workflow:botdraw)。Runtime 只加载一次。
必含：throughput · workflow-edges-complete · native-ppt-arrows · **arrow-proofread（t32u 校审）** · arrow-proportion · **panel-block-detail（t34u）** · **[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)（t40u–t44u · t46u · t48u · Daniel t49u · t51u）** · **[paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)（t37u–t49u）** · **[paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)（t45u · t46u 留白比 · Daniel t49u 引用 · t50u sibling_panel_scale_ok）** · **[paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)（t50u）** · layout-gates（轴朝外） · a2d-gold-refine · containment · textbox-adapt · chart-label-boxes · ocr-proportion · mso-fidelity · illustrator-layer-trace / scene-ui。
文字 PASS ≠ 边完整 ≠ 板块细节齐 ≠ 箭头够长 ≠ 方向正确 ≠ 头够大 ≠ 不压字 ≠ 网络全拓扑 ≠ 热图够级 ≠ 箭头扎对参照 ≠ 密图无死白 ≠ 线宽跟 ORIG ≠ 双车 1:1 ≠ 尾接线束 ≠ 热图构图跟 ORIG ≠ Validation 边框清楚 ≠ Panel B 箭头 1:1 ≠ 先量后画 ≠ 弯折跟 ORIG ≠ 层不叠 ≠ 同角色字号 ≠ 比例和谐 ≠ 留白比 ±15% ≠ 热图间原生箭头 ≠ 硬件箭头 1:1 ≠ Elastic-strain T 形分叉 ≠ Recommended 标签让开 OMML ≠ FBG 输入拓扑 ≠ 两组热图循序渐进 ≠ Recommended 分叉干净 ≠ 折线不压字 ≠ PPT 分层色块 ≠ Guardian/FBG 偏低 ≠ Validation 子弹紧 ≠ Panel C 独立 RTD 盒 ≠ Chassis 三支箭头不叠 ≠ 同角色三连尺度 ±10% ≠ Validation 对齐 Output ≠ 子弹水平同字号 ≠ 带子不拉高 ≠ Panel A 尖在传感器或光纤点。
**优先级（Daniel t49u）：** Fig03 起大约 60 张图，质量第一、认真 1:1，速度第二。不得为了赶完这一批把 1:1 做松。t27u 仍然有效。Runtime 仍只加载一次。擦掉重画不改。
t40u 门禁：`nn_schematic_ok` · `heatmap_grade_ok` · `arrow_referent_ok` · `whitespace_ok`。清单 `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md`。
t41u–t43u 门禁：`nn_line_weight_ok` · `cars_1to1_ok` · `arrow_loom_tail_ok` · `heatmap_orig_match_ok` · `validation_panel_ok` · `panel_b_arrows_1to1_ok` · `proportion_measure_ok`。清单 `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`。PASS 前须有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（或同等量测 JSON）。Panel B 箭头走 workflow-edges-complete + native-ppt-arrows + arrow-proofread，边清单只量一次。
t44u 门禁：`arrow_bend_match_ok` · `layer_overlap_ok` · `font_role_ok`。弯折箭头的 waypoint 跟 ORIG；禁止叠层（Q-FLN/分支标题、ε 压进 Closure、Cross-Gating 头堆叠、字穿箭头）；同角色 Q/ε 同字号，拥挤标签调开。PASS 前自检这三类 SBS 裁切。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`。
t45u 门禁：`text_marker_clearance_ok` · `module_gutter_ok` · `schematic_scale_ok` · `card_title_clearance_ok` · `visual_harmony_ok`。OCR 叠字通过不等于比例和谐。Fig01：摊平四尺度 Fourier；Sparse FBG 输入不压点；Guardian NN 缩回量到的框；Validation 卡片不吃标题。规则在 visual-layout-harmony，并由 forbid-reuse-1to1 锁住。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。
t46u 门禁：`guardian_nn_heatmap_whitespace_ok` · `validation_inter_heatmap_arrows_ok` · `panel_b_hardware_arrows_ok` · `nn_line_weight_ok` · `whitespace_ratio_ok` · `sibling_edge_ok`。Guardian NN 与三张热图留白比 ±15%；Ref→Pred→Err 原生箭头，禁止高空柱；网格只略加粗到 ORIG；Chassis 尖清楚；硬件箭头清单 1:1。`whitespace_ratio_ok` 与 `sibling_edge_ok` 同时写在 visual-layout-harmony，阈值只在 nn-heatmap-layout。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`。
t47u 门禁：`panel_b_branch_arrows_ok` · `recommended_card_text_clearance_ok`。Elastic strain → 竖茎 → 水平 T 杠 → 三个头进入 Recommended 的 block depth、order depth、ECTM head。Recommended 标签不压 OMML。擦掉重画的规则不改。清单 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。
Daniel t48u 门禁：`fbg_input_topology_ok` · `heatmap_progressive_ok`，并且 t46u 的 `validation_inter_heatmap_arrows_ok` 仍为 true。FBG/Guardian Input 稀疏 Δλ(t) 与虚线引线跟 ORIG；Output T→ε→q̇ 与 Validation Ref→Pred→Err 都循序渐进，禁止复制粘贴。这不是 Kevin OCR t48u。清单 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。
Daniel t49u 门禁：`recommended_fork_clean_ok` · `polyline_text_clearance_ok` · `heatmap_ppt_blocks_ok` · `guardian_nn_vertical_ok` · `validation_bullet_layout_ok` · `panel_c_rtd_box_ok` · `chassis_triple_arrow_ok`。Recommended 一根茎到三张卡片，禁止中杠/侧边多余箭头（t47u 三头仍然有效）；Inverse Head→ECTM / Q_rev / ε_pl 不压字；热图为 PPT 分层二维色块，颗粒可选，两组仍循序渐进；Guardian NN 与 FBG input 在画框下部；Validation 子弹更大、更紧、留白更少；Panel C 车下独立 RTD/温度计盒子；Chassis 到右侧面板的三支箭头不叠。这不是 Kevin 的同类型字号与叠图 t49u。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。擦掉重画不改。不重建图。
Daniel t50u 门禁：`sibling_panel_scale_ok` · `validation_match_output_scale_ok` · `bullet_type_scale_ok` · `band_aspect_ok` · `layout_theory_ok`。同角色三连尺度 ±10%；Validation 尺度对齐 Output；子弹水平且角色内一个字号；先加宽再拉高。`sibling_panel_scale_ok` 同时写在 visual-layout-harmony，阈值只在 scientific-layout-theory。清单 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。t40u–t49u 不改。不重建图。
Daniel t51u 门禁：`chassis_callout_tip_ok`。Panel A 的 RTD / 多点 T / 稀疏 ε 尖落在量到的传感器或光纤点上，尖心质心写入 `diag/<fig>_chassis_callout_tips.json` 并列入 `measure_json[]`。阈值在 nn-heatmap-layout，并由 forbid-reuse-1to1 引用。清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t40u 参照、t41u 线束尾、t46u Panel B 尖、Daniel t49u 的盒子和三支箭头仍然有效。不重建图。

## NexusPredict 快路径指针
入口仍是 [botdraw](sand-workflow:botdraw)。批次操作合同：[paper-figure-nexus-fast-1to1](sand-workflow:paper-figure-nexus-fast-1to1)（量一次 / 画一次 / ≤10 分钟、完整 SBS、数据决策、soffice flock）。
金标：`nexus_fig01_v14` · `nexus_fig02_v7`。不把门禁改成可选项；t49u 质量第一仍在。
