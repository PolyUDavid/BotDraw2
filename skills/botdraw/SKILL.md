---
name: botdraw
description: >-
  PRIMARY BotDraw entry. Quality-first (t27u); t12–t49 craft locks incl.
  arrow-proofread 校审, panel-block-detail, nn-heatmap-layout,
  forbid-reuse-1to1, visual-layout-harmony; t46u–t48u whitespace, hardware
  arrows, Elastic-strain T-junction, FBG Δλ(t), progressive heatmaps.
  Daniel t49u: Fig03+ ~60 figs quality-first serious 1:1, speed secondary;
  clean Recommended T-fork, polyline clearance, PPT heatmap blocks, Panel C.
  Daniel t50u scientific-layout-theory (sibling panel scale ±10%).
  Daniel t51u chassis_callout_tip_ok on Panel A sensor/fibre loci.
  Sofia NexusPredict: Fig1 v14 + Fig2 v7 gold; ≤10 min/fig measure-once
  path in paper-figure-nexus-fast-1to1; parallel builders OK, soffice flock.
  Runtime botdraw once. Wipe-not-reuse unchanged.
---
# botdraw — 主入口

仓库：[PolyUDavid/BotDraw](https://github.com/PolyUDavid/BotDraw)

**下一台 bot：只加载本技能一次。**

## 优先级（t27u · Daniel t49u）
质量好 + 高效准确；禁随便搞与技能仪式。见 [throughput](sand-workflow:paper-figure-throughput)。
**Daniel t49u：** Fig03 起大约 60 张图，质量第一、认真 1:1；速度是第二位。不得为了赶完这一批把 1:1 做松。t27u 仍然有效；t49u 只点名这一批的次序。不重建已锁定的图来演示这条优先级。Runtime 仍只加载本技能一次。

## Runtime
Skill 一次 botdraw → 量测（边清单+方向+弯折 waypoint+板块细节+箭头长度与尖尾+NN 拓扑/线宽/节点+热图构图+参照+死白+双车+Panel B 块+OCR 比例+叠层+同角色字号+视觉和谐+Recommended 分叉+折线间隙+热图色块+Panel C 盒子+同角色三连尺度+Panel A 尖点质心）→ 一次 builder → 批 gates（含 **arrow-proofread 校审** + block_detail + nn_heatmap + forbid-reuse + visual-layout-harmony + scientific-layout-theory）→ SBS 裁切自检。Runtime 仍只加载本技能一次。
t46u–t48u：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) + [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) + [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) — Guardian NN 与三热图留白比 ±15%、Validation Ref→Pred→Err 原生箭头、Panel B 硬件箭头与 Elastic-strain 竖茎 T 杠、FBG 稀疏 Δλ(t) 虚线引线、Output T/ε/q̇ 与 Validation 两组热图循序渐进（禁复制粘贴）。不逐条重载 Catalog。
Daniel t50u：[paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)，`sibling_panel_scale_ok` 同时记在 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)。同角色三连尺度 ±10%，Validation 对齐 Output，子弹水平且角色内一个字号，先加宽再拉高。Runtime 仍只加载本技能一次。
Daniel t51u：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，并由 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) 引用。门禁 `chassis_callout_tip_ok`：Panel A 的 RTD / 多点 T / 稀疏 ε 尖落在量到的传感器或光纤点上，尖心质心写入量测 JSON。不逐条重载 Catalog。Runtime 仍只加载本技能一次。
Daniel t49u：同一条加载。Recommended 一根茎到三张卡片，禁止中杠/侧边多余箭头；Inverse Head→ECTM / Q_rev / ε_pl 折线不压字；热图为 PPT 分层二维色块（颗粒可选）且两组仍循序渐进；Guardian NN 与 FBG input 在画框下部；Validation 子弹更大、更紧、留白更少；Panel C 车下独立 RTD/温度计盒子；Chassis 到右侧面板的三支箭头不叠。擦掉重画不改。

## 锁定要点
- 边完整 + 正交弯折、端点接满（t29u）：[workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete) · [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows)
- **板块内部细节（t34u）**：[panel-block-detail](sand-workflow:paper-figure-panel-block-detail) — 每个 section/branch 按 ORIG 画内部模块，禁止空壳或只精画一支
- **箭头校审（t32u/t34u）**：[arrow-proofread](sand-workflow:paper-figure-arrow-proofread) — 方向、轴朝外、不压字、真元素、头够大、**长度跨空隙**（禁无故超短 stub）
- **NN / 热图 / 参照 / 死白（t40u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) — 网络全拓扑禁空壳；热图 Cycles 级或同等；标注箭头尖扎 ORIG 同一物理参照且比例对齐；密图面板禁大块死白。门禁 `nn_schematic_ok` · `heatmap_grade_ok` · `arrow_referent_ok` · `whitespace_ok`
- **线宽 / 双车 / 线束尾 / 热图构图 / Validation（t41u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) — ORIG 细网格，禁粗线；两车各自 1:1；RTD/温度计箭头尾接入电池线束；热图构图含 `T(x,y,z,t)`，ORIG 近正交则不另加倾斜；Validation Comparison 边框清楚。门禁 `nn_line_weight_ok` · `cars_1to1_ok` · `arrow_loom_tail_ok` · `heatmap_orig_match_ok` · `validation_panel_ok`
- **禁止复用、串行 1:1（t37u–t41u）**：[paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) — 不复用上一张图或上一轮重绘；一次一图；尖和尾都量；确认完当前图再画下一张。Runtime 仍只加载本技能一次
- **Panel B 骨干箭头 1:1（t42u）**：Panel B 整张神经/模型骨干架构箭头按 ORIG 临摹。边清单只量一次（`diag/<fig>_workflow_edges.json`），再走 [workflow-edges-complete](sand-workflow:paper-figure-workflow-edges-complete) + [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows) + [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。门禁 `panel_b_arrows_1to1_ok`
- **先量准再按比例画（t43u）**：一次量 ORIG（OCR 角色比、质心、gutter、箭头长度、NN 笔画/节点 px、车比例、热图分块、Panel B 块）再 px→PPT 1:1。配对 [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout) + [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure)。门禁 `proportion_measure_ok`。PASS 前须有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（或同等量测 JSON）
- **弯折 / 叠层 / 字号（t44u）**：[paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) + [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) — 箭头弯折量 waypoint 跟 ORIG；禁止叠层（Q-FLN 与分支标题、ε 压进 Closure、Cross-Gating 头堆叠、字穿箭头）；同角色 Q/ε 同字号，拥挤标签调开。PASS 前自检这三类 SBS 裁切。门禁 `arrow_bend_match_ok` · `layer_overlap_ok` · `font_role_ok`。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`。Runtime 仍只加载本技能一次
- **视觉和谐（t45u）**：[paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)，并由 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) 锁住 — 邻近、对齐、尺度层级、间隙、长宽比、视觉重量、先摊平再堆叠。OCR 叠字通过仍可能不和谐。门禁 `text_marker_clearance_ok` · `module_gutter_ok` · `schematic_scale_ok` · `card_title_clearance_ok` · `visual_harmony_ok`。Fig01：四尺度 Fourier 摊平；Sparse FBG 输入与点留白；Guardian NN 缩回量到的框；Validation 卡片不吃标题。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。Runtime 仍只加载本技能一次
- **留白 / 热图间箭头 / 硬件箭头（t46u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，`whitespace_ratio_ok` 与 `sibling_edge_ok` 同时写入 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) — Guardian NN 与三张热图留白比 ±15%；Validation Ref→Pred→Err 原生箭头，禁止高空柱；NN 网格只略加粗到 ORIG，仍纤细，禁难看粗线；Chassis→结构/温度计尖清楚；Chassis↔interrogator↔cycler 与 interrogator→NN 清单 1:1。门禁 `guardian_nn_heatmap_whitespace_ok` · `validation_inter_heatmap_arrows_ok` · `panel_b_hardware_arrows_ok` · `nn_line_weight_ok` · `whitespace_ratio_ok` · `sibling_edge_ok`。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`
- **Elastic-strain 分叉（t47u）**：[paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) — 竖茎 → 水平 T 杠 → 三个头进入 Recommended 的 block depth、order depth、ECTM head，1:1。Recommended 标签不压 OMML。门禁 `panel_b_branch_arrows_ok` · `recommended_card_text_clearance_ok`。清单 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。擦掉重画，不复用上一张
- **FBG 输入与热图循序渐进（Daniel t48u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，并由 forbid-reuse 锁住 — FBG/Guardian Input 稀疏 Δλ(t) 与虚线引线跟 ORIG；Output T→ε→q̇ 与 Validation Ref→Pred→Err 都循序渐进，禁复制粘贴。第二组的原生箭头仍是 t46u。门禁 `fbg_input_topology_ok` · `heatmap_progressive_ok` · `validation_inter_heatmap_arrows_ok`。清单 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。Kevin OCR t48u（`ocr_font_overlap`）仍是另一道门。Runtime 仍只加载本技能一次
- **箭头 / 热图色块 / Panel C（Daniel t49u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，并由 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) 锁住。位置与间隙在 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 只引用、不另写阈值。Recommended T 形分叉是一根茎到三张卡片，禁止中杠或侧边箭头把 recommendation 读成互相推荐（t47u 的竖茎、T 杠、三个头仍然有效）。Inverse Head→ECTM / Q_rev / ε_pl 折线不压文字。热图是 PPT 分层二维色块，颗粒可选，两组循序渐进仍要过。Guardian NN 与 FBG input 在画框下部。Validation 子弹更大、更紧、留白更少。Panel C 在车下有独立 RTD/温度计盒子。Chassis 到右侧面板的三支箭头不叠。门禁 `recommended_fork_clean_ok` · `polyline_text_clearance_ok` · `heatmap_ppt_blocks_ok` · `guardian_nn_vertical_ok` · `validation_bullet_layout_ok` · `panel_c_rtd_box_ok` · `chassis_triple_arrow_ok`。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。这不是 Kevin 的同类型字号与叠图 t49u。擦掉重画不改。不重建图。Runtime 仍只加载本技能一次
- **科学版式（Daniel t50u）**：[paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)，`sibling_panel_scale_ok` 同时写入 [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)。信息流从左到右、从上到下；层级靠饱和度、细节和分组；同角色三连尺度 ±10%；Validation 尺度对齐 Output；有目的的留白和对齐网格；文字水平、同一角色一个字号，先加宽带子再拉高。门禁 `sibling_panel_scale_ok` · `validation_match_output_scale_ok` · `bullet_type_scale_ok` · `band_aspect_ok` · `layout_theory_ok`。清单 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。t40u–t49u 不改。不重建图。Runtime 仍只加载本技能一次
- **Panel A 尖点（Daniel t51u）**：[paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，并由 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1) 引用。Panel A 的 RTD、多点 T、稀疏 ε 标注箭头，尖必须落在量到的 ORIG 传感器或光纤点上，禁止落在机箱表面、光纤中段或一整块区域。尖心质心清单写入 `diag/<fig>_chassis_callout_tips.json`，并列入 `measure_json[]`。门禁 `chassis_callout_tip_ok`。清单 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t40u 参照、t41u 线束尾、t46u Panel B 硬件尖、Daniel t49u 的 Panel C 盒子和 Chassis 三支箭头仍然有效。不重建图。Runtime 仍只加载本技能一次
- 轴朝外：[layout-gates](sand-workflow:paper-figure-layout-gates)
- A2D：[a2d-gold-refine](sand-workflow:paper-figure-a2d-gold-refine) + `gold_bars/owner_a2d_t24u/`
- t12–t19：MSO / OCR / textbox / chart labels / containment

## NexusPredict 快路径（Fig. 1 v14 · Fig. 2 v7）
金标下限：`gold_bars/nexus_fig01_v14/` 与 `gold_bars/nexus_fig02_v7/`（主人：「这套标准非常好」「现在画的很好」）。
操作合同：[paper-figure-nexus-fast-1to1](sand-workflow:paper-figure-nexus-fast-1to1) — **如何量 / 如何画 / 如何更快（≤10 分钟）**；数据决策见同技能与 [paper-figure-data-provenance](sand-workflow:paper-figure-data-provenance)。
Fig. 1 专条仍见 [paper-figure-nexus-fig01-v14](sand-workflow:paper-figure-nexus-fig01-v14)。
**不放松 1:1。** t49u「质量第一」仍在；快只等于量一次→画一次→一张完整 SBS，外加可并行写 PPTX、`tools/soffice_locked.sh` 串行渲染。禁止复用他图坐标。Runtime 仍只加载本技能一次。

## Catalog
quality-merge · nexus-fast-1to1 · nexus-fig01-v14 · throughput · workflow-edges · native-ppt-arrows · arrow-proofread · arrow-proportion · panel-block-detail · nn-heatmap-layout · forbid-reuse-1to1 · visual-layout-harmony · scientific-layout-theory · layout-gates · a2d-gold-refine · containment · textbox-adapt · chart-label-boxes · ocr-proportion · mso-fidelity · illustrator-layer-trace · scene-ui · …（Runtime 不逐条加载）
