# BotDraw

论文插图 1:1 临摹 → 可编辑纯矢量 A-PPTX（可选 Blender B）技能包，供下一台 Grok Bot 下载安装。

English: a standalone skill pack that traces paper figures 1:1 into editable pure-vector A-PPTX, with an optional Blender B pass. Clone it onto the next Grok Bot or Cursor Agent and copy `skills/` into that bot’s workflows root.

**Clone:** `https://github.com/PolyUDavid/BotDraw.git`

本仓库自包含。技能正文里的 `sand-workflow:` 链接是技能 id，不是外部仓库依赖。更早的草稿仓库是 [PolyUDavid/internaldraw](https://github.com/PolyUDavid/internaldraw)；BotDraw 不读取、不依赖它。

## 入口

先加载 **`botdraw`**。新 bot 首次先做下面的「新 bot：自检预调试」（t69u），并先跑 `python3 tools/quality_sync.py selftest`（标准库；全绿只证明工具逻辑，不是用户图 PASS）。`qa/onboard_selftest.json` 的 `ready:true` 之后才画用户图。它会拉起 `paper-figure-quality-merge`、`paper-figure-data-provenance`、`paper-figure-gold-bar-calibration` 与 `paper-figure-media-slot-harmony`（t58u），再带上 Fig01 金线、全真 OMML、`paper-figure-source-symbol-audit`、箭头小尾巴、对照 `gold_bars/` 的精致分层 UI、`paper-figure-font-renderer-proof`、`paper-figure-spatial-ocr-pairing`、`paper-figure-semantic-overlap-exceptions`、轴箭头朝外、t48u OCR 字号与叠字硬门禁、t49u 同类型字号与叠图布局硬门禁，以及版式、测量、密图分区和不可区分门禁。需要 B 时再加载 `paper-figure-b-blender`（t68u：糊截图或过简灰块 Cycles = FAIL）。交付走 `paper-figure-unified-delivery`。不要跳过 quality-merge、gold-bar 校准或 media-slot-harmony 直接画图或宣称 PASS。用户接受当前外观不改写历史 FAIL。

`internaldraw` 与 `internaldraw-2` 是历史别名，职责与 **botdraw** 相同；新对话请用 **botdraw**。二者同样应拉起 `paper-figure-media-slot-harmony`（或直接加载 botdraw，由其加载顺序带上该技能）。

- **t58u：** `@botdraw` 加载顺序包含 `paper-figure-media-slot-harmony`（边画边自检、禁截图裁半、可选局部 AI 补槽）。见 [docs/README_T58U.md](docs/README_T58U.md) 与 [docs/T58U_MEDIA_SLOT.md](docs/T58U_MEDIA_SLOT.md)。
- **t68u B：** 加载顺序第 15 步是 `paper-figure-b-blender`。糊截图或过简灰块 Cycles = FAIL；须按 ORIG 构图用 Confirmation Cycles 重建（`film_transparent`、Freestyle `#34363A`、双 SUN、`SAMPLES≥96`）。范例：Fig08 (a) HIL / FiSens / PV。
- **t69u：** 加载顺序第 0 步是 `paper-figure-onboard-selftest`。见下方「新 bot：自检预调试」。`qa/onboard_selftest.json` 的 `ready:true` 之后才画。t68u 在自测之后仍然有效。
- **t126：** `@botdraw` 在 `paper-figure-scene-ui` 之后加载 `paper-figure-illustrator-layer-trace`（Illustrator 图层临摹 / z-order / 多 path 图标 → 纯矢量 A-PPT；金标 `gold_bars/asset_icons_row`）。
- **t12u–t19u（Daniel）：** 下一台 bot 只加载 `botdraw` 即复现锁定栈：`paper-figure-mso-pptx-fidelity`（t12u MSO）、`paper-figure-ocr-proportion-layout`（t13u OCR 比例与布局）、`paper-figure-textbox-adapt`（t17u 文字框自适应）、`paper-figure-chart-label-boxes`（t18u 图表标注框）、`paper-figure-box-containment`（t19u 子框入父框）、`paper-figure-native-ppt-arrows`（t19u 原生 PPT 箭头）。
- **t22u：** `paper-figure-throughput`。Runtime 只加载 `botdraw` 一次（Catalog 是验收细则，不是每图逐条 Skill）；measure-once → build → gate → SBS。
- **t23u：** `paper-figure-workflow-edges-complete`。ORIG 的箭头、连线、分叉都要在；先写边清单再一次画原生连接线。文字不叠不能代替边完整（失败类：字过了、箭头烧掉）。
- **t29u：** 箭头优先正交 L/Z 弯折、端点接满、少斜线；仍用原生 `headEnd`。悬空短箭或该弯却斜 = FAIL。见 `gold_bars/owner_a2d_t24u/meta/T29U_ORTHO_ARROWS.md`。
- **t32u：** `paper-figure-arrow-proofread`。交付前校审每条箭头：方向对齐 ORIG、轴尖朝外、不压字、原生 `headEnd`、头够大。见 `gold_bars/owner_a2d_t24u/meta/T32U_ARROW_PROOFREAD.md`。
- **t34u：** `paper-figure-panel-block-detail`。每个 section/branch 按 ORIG 画内部模块（芯片、短说明、嵌套 Inside），禁止空壳或只精画一支；箭头长度必须跨空隙，禁止无故超短 stub。见 `gold_bars/owner_a2d_t24u/meta/T34U_BLOCK_DETAIL_ARROW_LEN.md`。
- **t40u：** `paper-figure-nn-heatmap-layout`。神经网络必须是 ORIG 全拓扑，禁止空壳；热图须达 Blender Cycles 级或同等；标注箭头尖扎同一物理参照，并校比例与对齐；密图面板禁止大块死白。门禁 `nn_schematic_ok`、`heatmap_grade_ok`、`arrow_referent_ok`、`whitespace_ok`。清单 `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md`。
- **t41u–t43u：** `paper-figure-nn-heatmap-layout` 与 `paper-figure-forbid-reuse-1to1`。t41u：ORIG 细 NN 网格（禁粗线）、两车各自 1:1、RTD/温度计箭头尾接入电池线束、热图构图含 `T(x,y,z,t)`（ORIG 近正交则不另加倾斜）、Validation Comparison 边框清楚。t37u–t41u：禁止复用上一张图，串行 1:1，尖和尾都量，一次确认一张图。t42u：Panel B 整张神经/模型骨干箭头 1:1，边清单只量一次，再走 workflow-edges-complete、native-ppt-arrows、arrow-proofread。t43u：先量准再按比例画（OCR 角色比、质心、gutter、箭头长度、NN 笔画/节点 px、车比例、热图分块、Panel B 块）并 px→PPT 1:1；PASS 前须有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（或同等量测 JSON）。门禁 `nn_line_weight_ok`、`cars_1to1_ok`、`arrow_loom_tail_ok`、`heatmap_orig_match_ok`、`validation_panel_ok`、`panel_b_arrows_1to1_ok`、`proportion_measure_ok`。清单 `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`（只 checklist，不提交大体积 orig.png）。Runtime 仍只加载 `botdraw` 一次。
- **t44u：** `paper-figure-forbid-reuse-1to1` 与 `paper-figure-nn-heatmap-layout`。箭头弯折量 waypoint 跟 ORIG；禁止叠层（Q-FLN 与分支标题、ε 压进 Closure、Cross-Gating 头堆叠、字穿箭头）；同角色 Q/ε 同字号，拥挤标签调开。PASS 前自检这三类 SBS 裁切。门禁 `arrow_bend_match_ok`、`layer_overlap_ok`、`font_role_ok`。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`（只 checklist，不提交大体积 orig.png）。Runtime 仍只加载 `botdraw` 一次。
- **t45u：** `paper-figure-visual-layout-harmony`，并由 `paper-figure-forbid-reuse-1to1` 锁住。邻近、对齐、尺度层级、间隙、长宽比、视觉重量、先摊平再堆叠。OCR 叠字通过仍可能不和谐。门禁 `text_marker_clearance_ok`、`module_gutter_ok`、`schematic_scale_ok`、`card_title_clearance_ok`、`visual_harmony_ok`。Fig01：摊平四尺度 Fourier；Sparse FBG 输入不压点；Guardian NN 缩回量到的框；Validation 卡片不吃标题。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`（只 checklist，不提交大体积 orig.png）。Runtime 仍只加载 `botdraw` 一次。
- **t46u：** `paper-figure-nn-heatmap-layout`，`whitespace_ratio_ok` 与 `sibling_edge_ok` 同时记在 `paper-figure-visual-layout-harmony`，并由 `paper-figure-forbid-reuse-1to1` 锁住。Guardian NN 与三张热图的留白比跟 ORIG ±15%；Validation Ref→Pred→Err 用原生箭头，禁止高空柱；NN 网格只略加粗到 ORIG，仍纤细；Chassis→结构/温度计尖清楚；Chassis↔interrogator↔cycler 与 interrogator→NN 清单 1:1。门禁 `guardian_nn_heatmap_whitespace_ok`、`validation_inter_heatmap_arrows_ok`、`panel_b_hardware_arrows_ok`、`nn_line_weight_ok`、`whitespace_ratio_ok`、`sibling_edge_ok`。说明 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`（只 README，无二进制裁切）。Runtime 仍只加载 `botdraw` 一次。
- **t47u：** `paper-figure-forbid-reuse-1to1`。Panel B：Elastic strain → 竖茎 → 水平 T 杠 → 三个头进入 Recommended 的 block depth、order depth、ECTM head，1:1。Recommended 卡片标签不压 OMML。门禁 `panel_b_branch_arrows_ok`、`recommended_card_text_clearance_ok`。说明 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。禁止复用（擦掉重画）不改。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t48u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 锁住。FBG/Guardian Input 的稀疏 Δλ(t) 与虚线引线跟 ORIG；Output T→ε→q̇ 与 Validation Ref→Pred→Err 都循序渐进，禁止复制粘贴同一块热图。第二组的原生箭头仍是 t46u 的 `validation_inter_heatmap_arrows_ok`。门禁 `fbg_input_topology_ok`、`heatmap_progressive_ok`。说明 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。这不是 Kevin 的 OCR 叠字 t48u。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t49u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 锁住；`paper-figure-visual-layout-harmony` 只引用折线间隙、Guardian/FBG 高低和 Validation 子弹，不另写阈值。Recommended T 形分叉是一根茎到三张卡片，禁止中杠或侧边箭头把 recommendation 读成互相推荐（t47u 的竖茎、T 杠、三个头仍然有效）。Inverse Head→ECTM / Q_rev / ε_pl 折线不压文字。热图是 PPT 分层二维色块，颗粒可选，两组仍循序渐进。Guardian NN 与 FBG input 在画框下部。Validation 子弹更大、更紧、留白更少。Panel C 在车下有独立 RTD/温度计盒子。Chassis 到右侧面板的三支箭头不叠。门禁 `recommended_fork_clean_ok`、`polyline_text_clearance_ok`、`heatmap_ppt_blocks_ok`、`guardian_nn_vertical_ok`、`validation_bullet_layout_ok`、`panel_c_rtd_box_ok`、`chassis_triple_arrow_ok`。说明 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。这不是 Kevin 的同类型字号与叠图 t49u。Fig03 起大约 60 张图：质量第一、认真 1:1，速度第二。禁止复用（擦掉重画）不改。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t50u：** `paper-figure-scientific-layout-theory`，`sibling_panel_scale_ok` 同时记在 `paper-figure-visual-layout-harmony`。信息流从左到右、从上到下；层级靠饱和度、细节和分组；同角色三连尺度 ±10%；Validation 尺度对齐 Output；有目的的留白和对齐网格；文字水平、同一角色一个字号，先加宽再拉高。门禁 `sibling_panel_scale_ok`、`validation_match_output_scale_ok`、`bullet_type_scale_ok`、`band_aspect_ok`、`layout_theory_ok`。说明 `gold_bars/fig01_validation_scale_layout_t50u/README.md`（只 README，无二进制裁切）。t40u–t49u 不改。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t51u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 引用。Panel A 的 RTD、多点 T、稀疏 ε 尖落在量到的传感器或光纤点上，不落在含糊的表面。尖心质心写入 `diag/<fig>_chassis_callout_tips.json` 并列入 `measure_json[]`。门禁 `chassis_callout_tip_ok`。说明 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。t40u 参照、t41u 线束尾、t46u Panel B 尖、Daniel t49u 的盒子和三支箭头仍然有效。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **t24u–t27u：** `paper-figure-a2d-gold-refine`。质量第一、高效准确（t27u，时间不是死截止）。金标 `gold_bars/owner_a2d_t24u/`。箭头外观学金标小三角，实现用原生 `headEnd`。

安装步骤见 [INSTALL.md](INSTALL.md)。技能关系见 [docs/OVERVIEW.md](docs/OVERVIEW.md)。本地 Cursor 粘贴提示词见 [docs/MASTER_PROMPT_zh.md](docs/MASTER_PROMPT_zh.md)（对话里 `@botdraw`）。

## 技能一览

| 文件夹 | 一句话职责 |
| --- | --- |
| `botdraw` | 主入口。Runtime 只加载一次（t27u 质量第一；Daniel t49u：Fig03 起约 60 张，认真 1:1，速度第二）。锁定 t12–t19、t22u throughput、t23u 边完整、t24u A2D 金标、t29u 正交箭头、t32u 箭头校审、t34u 板块内部细节与箭头跨距、t40u 网络全拓扑 / 热图 / 参照箭头 / 密图死白、t41u 线宽 / 双车 / 线束尾 / 热图构图 / Validation 边框、t42u Panel B 箭头 1:1、t43u 先量后画、t44u 弯折 waypoint / 禁叠层 / 同角色字号、t45u 视觉和谐、t46u 留白比与硬件箭头、t47u Elastic-strain T 形分叉、Daniel t48u FBG 输入与两组热图循序渐进、Daniel t49u Recommended 干净分叉 / 折线不压字 / PPT 热图色块 / Panel C、Daniel t50u 科学版式、Daniel t51u Panel A 尖点。 |
| `internaldraw` | 历史别名，指向 `botdraw`（含 gold-bar、media-slot-harmony 与 t12–t19）。新对话请用 botdraw。 |
| `internaldraw-2` | 历史别名，指向 `botdraw`（与 `internaldraw` 同一套门禁，含 gold-bar、media-slot-harmony 与 t12–t19）。 |
| `getting-started` | 新 bot 首次对话：问清语言、Drive、期刊与风格参考。用户图之前先过 onboard selftest。 |
| `paper-figure-onboard-selftest` | t69u：自检预调试。先跑标准库 `quality_sync.py selftest`，再对照 `fixtures/onboard/` 跑 OnboardDemo。`ready:true` 不代替逐源审查。 |
| `paper-figure-data-provenance` | 逐系列标明 raw / printed / 像素几何 / synthetic / verified。禁止编造实验序列。冲突时主临摹与旁路分开。 |
| `paper-figure-source-symbol-audit` | 源图逐符号审计。覆盖计数不是正确。Choice 与 Fallback 分开。`<` 与 `≤` 不自动等价。 |
| `paper-figure-font-renderer-proof` | 本次 PDF 的 `/BaseFont` 与 span 证据。`fc-match` 只是预测。`pdffonts` 可选。 |
| `paper-figure-spatial-ocr-pairing` | 位置、方向、一对一 OCR。不改 t48u 历史 PASS，也不把未配行算成完整。 |
| `paper-figure-semantic-overlap-exceptions` | 源图科学叠放另账。原测量 FAIL 保留，不写成测得 PASS。 |
| `paper-figure-unified-delivery` | 显式 `out_A`/`out_B`、原子写入、SHA/CRC。缺 B 不回退 A。远端没有 hash 字段则 UNKNOWN。 |
| `paper-figure-quality-merge` | 总闸。t12–t51 以 `botdraw` 为准；Runtime 只加载一次。文字 PASS ≠ 边完整 ≠ 板块细节齐 ≠ 箭头够长 ≠ 网络全拓扑 ≠ 热图够级 ≠ 箭头扎对参照 ≠ 密图无死白 ≠ Panel B 箭头 1:1 ≠ 先量后画 ≠ 弯折跟 ORIG ≠ 层不叠 ≠ 同角色字号 ≠ 比例和谐 ≠ 留白比 ±15% ≠ 热图间原生箭头 ≠ 硬件箭头 1:1 ≠ Elastic-strain T 形分叉 ≠ FBG 输入拓扑 ≠ 两组热图循序渐进 ≠ Recommended 分叉干净 ≠ 折线不压字 ≠ PPT 分层色块 ≠ Panel C 独立 RTD 盒 ≠ 同角色三连 ±10% ≠ Panel A 尖在传感器或光纤点。 |
| `paper-figure-throughput` | t22u/t27u：质量第一；measure-once → build → gate → SBS。历史「一批约 1h」是能力参考，不是死截止。Daniel t49u：Fig03 起约 60 张，认真 1:1，速度第二。 |
| `paper-figure-a2d-gold-refine` | t24u–t27u：对照 `gold_bars/owner_a2d_t24u/` 画马卡龙卡片与多层 icon；箭头外观学金标，实现用原生 headEnd。 |
| `paper-figure-workflow-edges-complete` | t23u/t29u/t44u：ORIG 每条边都要在，并记下 `route=ortho\|diag` 与弯折 `waypoints[]`；悬空短箭 FAIL；拐点不跟 ORIG 则 `arrow_bend_match_ok` FAIL。 |
| `paper-figure-gold-bar-calibration` | 跨 bot 精致度主标准：`gold_bars/` 裁切 + checklist。禁散文单独 PASS。 |
| `paper-figure-fig01-gold-bar` | ConsensusRetNet Fig01 外观金线；Fig02–10 同一标准；UI 对照 gold_bars。 |
| `paper-figure-full-omml` | 全真可编辑 OMML，且 Fallback 预览要像 ORIG 的 LaTeX。 |
| `paper-figure-arrow-proportion` | 有向边禁裸三角、巨头、hairline 与无故超短 stub；头必须肉眼可辨，长度须跨 ORIG 空隙。MSO 交付以原生 PPT `headEnd` 为准（`paper-figure-native-ppt-arrows` + `paper-figure-arrow-proofread`）。 |
| `paper-figure-arrow-proofread` | t32u/t34u 校审：每条箭头方向对齐 ORIG、轴尖朝外、不压字、原生 `cxnSp`+`headEnd`、头够大、长度跨空隙（`arrow_length_ok`）。 |
| `paper-figure-native-ppt-arrows` | t19u/t29u/t32u/t34u：原生 `a:ln` + `headEnd`/`tailEnd`；正交 L/Z、端点接满；方向对齐 ORIG、不压字、头够大、长度跨空隙。禁三角拼线与超短 stub。 |
| `paper-figure-panel-block-detail` | t34u：每个 section/branch 按 ORIG 画内部模块（芯片、短说明、嵌套 Inside）；禁止空壳或只精画一支。 |
| `paper-figure-nn-heatmap-layout` | t40u–t44u、t46u、Daniel t48u、Daniel t49u：神经网络 ORIG 全拓扑（禁空壳）且线宽跟 ORIG 细网格（t46u 只许略加粗到 ORIG，仍纤细）；热图 Cycles 级或同等，构图含 `T(x,y,z,t)`，近正交不另加倾斜；标注箭头尖扎同一物理参照，RTD/温度计尾接线束；两车 1:1；Validation Comparison 边框清楚；Panel B 骨干箭头 1:1；先量后画；弯折 waypoint 跟 ORIG；禁叠层；同角色字号。t46u：Guardian NN 与三热图留白比 ±15%，Ref→Pred→Err 原生箭头，硬件箭头 1:1。Daniel t48u：FBG 稀疏 Δλ(t) 与虚线引线；Output 与 Validation 两组热图循序渐进，禁复制粘贴。Daniel t49u：Recommended 一根茎到三张卡片（禁多余箭头）、折线不压字、PPT 分层二维色块（两组仍循序渐进）、Guardian/FBG 偏低、Validation 子弹更紧、Panel C 独立 RTD 盒、Chassis 三支箭头不叠。门禁含 t40u–t44u 全部字段，另加 `guardian_nn_heatmap_whitespace_ok`、`whitespace_ratio_ok`、`sibling_edge_ok`、`validation_inter_heatmap_arrows_ok`、`panel_b_hardware_arrows_ok`、`fbg_input_topology_ok`、`heatmap_progressive_ok`、`recommended_fork_clean_ok`、`polyline_text_clearance_ok`、`heatmap_ppt_blocks_ok`、`guardian_nn_vertical_ok`、`validation_bullet_layout_ok`、`panel_c_rtd_box_ok`、`chassis_triple_arrow_ok`、`chassis_callout_tip_ok`。Daniel t51u：Panel A 的 RTD / 多点 T / 稀疏 ε 尖落在量到的传感器或光纤点，尖心质心写入量测 JSON。不是 Kevin layout t49u。 |
| `paper-figure-forbid-reuse-1to1` | t37u–t49u：禁止复用上一张图或上一轮重绘（擦掉重画，t46u–t49u 与 t51u 不改这条）；串行 1:1；尖和尾都量；一次确认一张图。Panel B 边清单只量一次。PASS 前须有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（或同等量测 JSON）。t44u：弯折 waypoint、禁叠层、同角色 Q/ε，PASS 前自检 SBS 裁切。t45u 锁指向 `paper-figure-visual-layout-harmony`。t46u、Daniel t48u、Daniel t49u 与 t51u `chassis_callout_tip_ok` 的阈值指向 `paper-figure-nn-heatmap-layout`。t50u 的 ±10% 指向 `paper-figure-scientific-layout-theory`。t47u：Elastic-strain 竖茎 → T 杠 → Recommended 三头，标签不压 OMML。Runtime 仍只加载 botdraw 一次。 |
| `paper-figure-visual-layout-harmony` | t45u：邻近、对齐、尺度层级、间隙、长宽比、视觉重量、先摊平再堆叠。OCR/几何门禁 `text_marker_clearance_ok`、`module_gutter_ok`、`schematic_scale_ok`、`card_title_clearance_ok`、`visual_harmony_ok`。Fig01：摊平四尺度 Fourier；Sparse FBG 输入对点；缩小 Guardian NN；Validation 卡片对标题。t46u 另加 `whitespace_ratio_ok`、`sibling_edge_ok`，阈值在 `paper-figure-nn-heatmap-layout`。Daniel t49u 只引用折线间隙、Guardian/FBG 偏低、Validation 子弹更紧，阈值仍在 nn-heatmap-layout。Daniel t50u 另加 `sibling_panel_scale_ok`，±10% 在 `paper-figure-scientific-layout-theory`。 |
| `paper-figure-scientific-layout-theory` | Daniel t50u：信息流 LTR/TTB；层级靠饱和度、细节、分组；同角色三连尺度 ±10%；Validation 对齐 Output；有目的的留白与对齐网格；文字水平、角色内一个字号，先加宽再拉高。门禁 `sibling_panel_scale_ok`、`validation_match_output_scale_ok`、`bullet_type_scale_ok`、`band_aspect_ok`、`layout_theory_ok`。Runtime 仍只加载 botdraw 一次。 |
| `paper-figure-media-slot-harmony` | t58u：边画边自检叠字与裁半；媒体槽必须完整；优先完整 ORIG 裁切，必要时 AI 局部补槽。 |
| `paper-figure-scene-ui` | 每图强制精致分层 UI。含 t24u A2D 马卡龙卡片 / 胶囊标题 / 低对比背景；照片位留空。媒体槽完整（t58u）。 |
| `paper-figure-illustrator-layer-trace` | t126 + t24u：Illustrator 图层临摹 → 纯矢量 A-PPT；icon 多层 path。金标含 `asset_icons_row` 与 `owner_a2d_t24u`。 |
| `paper-figure-layout-gates` | 坐标刻度、Abl 引导线、图表层级、Fig08 机制阶梯线、`axis_arrows_outward_pass`（t53u/t32u 轴朝外）。 |
| `paper-figure-layout-gates-2` | 文字入框、左右不镜像、Key 网格 IoU。YAML `name` 与上一文件夹冲突，按路径加载。 |
| `paper-figure-text-layout-clearance` | 整块文本框、边距，以及文字与线/箭头/图标的间隙；t48u OCR 叠字与 t49u 叠图硬门禁；t58u 边画边自检。 |
| `paper-figure-textbox-adapt` | t17u：同一语义优先一个文字框；禁孤字母折行；出框先扩框再整组缩字。 |
| `paper-figure-box-containment` | t19u：子芯片与文字必须落在父框内并留 padding。 |
| `paper-figure-type-calibration` | 按 ORIG 测高再落字；禁止整页统一放大当唯一修复；t48u OCR 字号与 t49u 同类型字号锁定。 |
| `paper-figure-ocr-proportion-layout` | t13u：OCR 测角色字号比例与模块位置；拥挤 ORIG 只加 gutter，不改拓扑。 |
| `paper-figure-chart-label-boxes` | t18u：曲线点标注单框单行；框宽按测宽加 padding。 |
| `paper-figure-mso-pptx-fidelity` | t12u：交付以 Microsoft PowerPoint 为准；未打开则 `NOT_PERFORMED`。 |
| `paper-figure-hierarchical-measure` | 大面板 → 小模块 → 整块文本；同一 `(panel, role)` 共用字号；ORIG 像素 1:1 映到 PPT。 |
| `paper-figure-dense-region-pipeline` | 密图分区冻结：切片、zoom-trace、逐区画完再冻结。 |
| `paper-figure-layout-distribution` | 同类型字号锁定、叠图与 ORIG 间距；t49u `layout_type_shape_gate`。叠图通过后的比例不和谐归 t45u `paper-figure-visual-layout-harmony`。 |
| `paper-figure-indistinguishable-gate` | 交付前对照 ORIG 自检（OCR 与 t49u 布局门禁，外加 gold_bar 字段、轴朝外与 t58u 媒体槽 complete）；缺 artifact 或任一硬缺陷即 FAIL。 |
| `paper-figure-feedback-to-skill` | 失败裁剪归档、映到门禁、必要时新增 gold_bar archetype、改技能，再重画。 |
| `paper-figure-a-ppt` | A 版合同：每张图一个纯矢量可编辑 PPTX。 |
| `a-ppt` | A 版执行：真 OMML、箭头小尾巴、分层 UI、重叠门禁、只缩不放。 |
| `paper-figure-b-blender` | A 通过之后的 B 版（t68u）：糊截图或过简灰块 = FAIL，按 ORIG 用 Confirmation Cycles 重建（Fig08 HIL/FiSens/PV；SAMPLES≥96）。 |
| `ppt-blender` | 论文全套 A+B 重绘流程（一图一 PPTX、OMML、重叠硬门禁）。 |
| `scientific-figure-faithful-replica` | 保真临摹，不是改设计：几何、图种、公式跟 ORIG。 |
| `vector-ui-overlay-stack` | OCR 叠齐 + 多层矢量 UI；Designer→Drawer→Reviewer→Corrector 逐区过闸。 |
| `advsci-endnote-polish` | Advanced Science 文献核实、排版、润色与 EndNote（稿件技能，不是插图绘制）。 |

共 50 个技能文件夹，每个里面一份 `SKILL.md`。质量同步的差异与仍未自动化的部分见 [docs/QUALITY_SYNC_GAP_MATRIX.md](docs/QUALITY_SYNC_GAP_MATRIX.md) 与 [docs/QUALITY_SYNC.md](docs/QUALITY_SYNC.md)。

## t53u/t54u 金标（gold bar）

- 新增仓库根 `gold_bars/` 与技能 `paper-figure-gold-bar-calibration`。
- 散文「精致/ORIG级」不可单独 PASS。
- scene-ui：大脑强制层；icon SBS vs gold_bar；`scene_ui.json` 必含 gold_bar 字段。
- layout-gates：`axis_arrows_outward_pass`。
- 跨 bot 最小包：`botdraw` + `tools/` + `gold_bars/` + [docs/MASTER_PROMPT_zh.md](docs/MASTER_PROMPT_zh.md)。

`gold_bars/` 与 `skills/` 并列。每个 archetype 有 `orig.png`、`checklist.md`，已冻结的还有 `pass_example.png`。当前：`brain_layered`、`gear_layered`、`axis_arrows_outward`、`type_title_body_caption`，t126 `asset_icons_row`（`orig.png` + `checklist.md`），t24u `owner_a2d_t24u`（pptx、prev、fbg_ref_crops、meta），t40u `fig01_nn_heatmap_arrow_whitespace_t40u`（仅 `checklist.md`，不含主人私有截图），t41u–t43u `fig01_nn_line_arrow_car_heatmap_t41u`（仅 `checklist.md`，不提交大体积 orig.png），t44u `fig01_arrow_bend_overlap_font_t44u`（仅 `checklist.md`，不提交大体积 orig.png），t45u `fig01_visual_layout_harmony_t45u`（仅 `checklist.md`，不提交大体积 orig.png），t46u `fig01_nn_whitespace_arrow_t46u`（仅 `README.md`，ORIG 留白与硬件箭头，无二进制裁切），t47u `fig01_panel_b_branch_arrows_t47u`（仅 `README.md`，Elastic-strain T 形分叉到 Recommended 三头），Daniel t48u `fig01_heatmap_progressive_t48u`（仅 `README.md`，FBG 输入与两组热图循序渐进；不是 Kevin OCR t48u），Daniel t49u `fig01_t49u_arrow_heatmap_panelc`（仅 `README.md`，Recommended 干净分叉、折线不压字、PPT 热图色块、Panel C；不是 Kevin layout t49u；不重建图），Daniel t50u `fig01_validation_scale_layout_t50u`（仅 `README.md`，同角色三连尺度与 Validation 对齐 Output；不重建图），以及 Daniel t51u `fig01_chassis_callout_tips_t51u`（仅 `README.md`，Panel A 尖点落在传感器或光纤点；不重建图）。说明见 [docs/GOLD_BAR_CALIBRATION.md](docs/GOLD_BAR_CALIBRATION.md)。

## 硬门禁（ConsensusRetNet 金线）

画图与交付按这条金线，缺一项即未过：

1. **Clearance（留白与不重叠）。** 整块文本入框；ink 与边、邻字、箭头、图标留间隙；只允许局部缩小，禁止短字符串放大。
2. **全真可编辑 OMML + 像 LaTeX 的 Fallback。** Choice 用完整 `m:oMath`。LibreOffice 画的是 Fallback，所以保留 `mc:AlternateContent`，Fallback 用 DrawingML 富文本（`a:rPr baseline` 真下标/上标、横分式或堆叠分子分母）。禁止 unwrap Choice、禁止 Unicode 括号下标 `₍` `₎`、禁止 `V_sys` 这类下划线假公式。
3. **箭头杆 + 小尾巴。** 每条有向边是 shaft 加清晰箭头；杆在导出图上肉眼可见。裸三角、巨头、发丝线都是 FAIL。
4. **精致分层 UI。** 图标从底到顶一层层贴（底色、形体、齿/沟、内形、轮廓、高光）。扁平剪贴画、单形状脑/齿轮不算过。
5. **坐标刻度。** ORIG 有刻度短线就必须画（`axis_ticks_pass`）。
6. **Abl 引导线。** Abl 标签与点之间要有 leader（`abl_leader_pass`）。
7. **Fig08 机制阶梯线。** Predicted Mechanism 区要有五段彩色阶梯粗水平线（Hybrid 绿 / PoS 蓝 / PBFT 紫 / PoW 红 / DPoS 橙），竖虚线分隔；只有图标加文字、没有粗线 = FAIL（`mech_step_line_pass`）。
8. **不可区分门禁。** 交卷前写 SBS 与 `qa/<fig>_indistinguishable.json`。读者看得见的重叠、错内容、假公式、劣箭头、粗糙 UI，任一即 FAIL。
9. **密图分区冻结。** 高密度图先切片和 zoom-trace，一个区域做完分层 UI、OMML、箭头并 SBS 通过后再冻结；兄弟面板对齐最好的那一块，不得逐图降级。
10. **OCR 字号 + 叠字（t48u）。** 宣称 PASS / 冻结前跑 `tools/ocr_font_overlap_gate.py`。`qa/<fig>_ocr_font_overlap.json` 必须 `font_pass` 且 `overlap_pass`。只靠 office check-overlap 不算过。
11. **同类型字号 + 叠图（t49u）。** 同一轮再跑 `tools/layout_type_shape_gate.py`。`qa/<fig>_layout_type_shape.json` 必须 `type_uniform_pass`、`shape_overlap_pass`、`text_shape_clear_pass`。只过 t48u OCR、同一 role 字号不齐、或卡片/图标仍叠，都不算过。
12. **Gold-bar 精致度（t53u/t54u）。** 散文「精致/ORIG级」不可单独 PASS。对照 `gold_bars/<archetype>/` 裁切与 checklist；icon SBS vs gold_bar。`qa/<fig>_scene_ui.json` 必含 `gold_bar_ref`、`layer_count`、`sulci_strokes`、`icon_sbs`、`pass`。
13. **轴箭头朝外。** 有坐标轴则 `axis_arrows_outward_pass`：Y 顶朝上、X 右朝右；优先 poly tip；禁止 flip 把箭头画朝里。
14. **媒体槽完整（t58u）。** 边画边自检叠字与裁半。禁止截图裁半。优先完整 ORIG 裁切；槽不完整或不和谐时允许局部 AI 补图插入（禁整页 AI）。`qa/<fig>_media_slots.json` 每槽 `complete:true`。技能 `paper-figure-media-slot-harmony`，由 `@botdraw` 加载。
15. **B 媒体槽 Cycles 重建（t68u）。** 糊截图或过简灰块 Cycles = FAIL。须按 ORIG 构图用 Blender Cycles 重建（硬件、线缆、屏幕）。Confirmation：`film_transparent`、Freestyle `#34363A`、双 SUN、`SAMPLES≥96`。范例：Fig08 (a) HIL / FiSens / PV 必须 Cycles inset。技能 `paper-figure-b-blender`，由 `@botdraw` 在需要 B 时加载。自测通过后此禁令仍然有效。
16. **新 bot：自检预调试（t69u）。** 克隆安装后先跑下面两道门禁。证明文件 `qa/onboard_selftest.json` 必须 `ready:true`。禁止无 artifact 宣称 ready。未 ready 不要打开用户 `FIG_ROOT`。技能 `paper-figure-onboard-selftest`，是 `@botdraw` 加载顺序第 0 步。

```bash
FIG_ROOT=<onboard_root> python tools/ocr_font_overlap_gate.py A OnboardDemo
FIG_ROOT=<onboard_root> python tools/layout_type_shape_gate.py A OnboardDemo
```

## 工具

`tools/fig_gate_audit.py` 与 `tools/audit_omml_arrows.py` 是本地 PPTX 审计脚本（OMML、Fallback 泄漏、箭头杆）。宣称 PASS 前必须同时跑过两道硬门禁：

- `tools/ocr_font_overlap_gate.py`（Kevin t48u）：对 ORIG 比字高（`font_pass` / `h_med`），并检查 A 预览墨迹框叠字（`overlap_pass`）。用法见 [docs/OCR_FONT_OVERLAP_GATE.md](docs/OCR_FONT_OVERLAP_GATE.md)。
- `tools/layout_type_shape_gate.py`（Kevin t49u）：同一 `(panel, role)` 字号锁定（`type_uniform_pass`），卡片/图标兄弟形状不叠图（`shape_overlap_pass`），文字不骑非父级图形（`text_shape_clear_pass`）。用法见 [docs/LAYOUT_TYPE_SHAPE_GATE.md](docs/LAYOUT_TYPE_SHAPE_GATE.md)。
- `tools/onboard_selftest.py`（Kevin t69u）：新 bot 首次先跑质量同步标准库自检与技能接线，再对照 `fixtures/onboard/` 产出 OnboardDemo，跑上面两道门禁，写出 `qa/onboard_selftest.json`（`ready:true`）。未 ready 不要画用户图。同一失败类连续 3 轮不变则停止该类重试。
- `tools/quality_sync.py`：`selftest`、`wiring`、`resolve-variant`、`audit-coverage`、`math-signature`、`pair-boxes`、`review-semantic`、`font-evidence`、`review-media`、`review-vehicle`、`review-series`、`status-policy`、`freeze`、`make-zip`、`verify-zip`。除 OCR 绘制夹具外，这些命令只用 Python 3 标准库。
- `tools/spatial_ocr_pairing.py`：写空间配对报告。退出码 0 表示报告已写出，不是 t48u PASS。
- `tools/export_skill_sync.py`：把相对 `main` 有改动的 `SKILL.md` 打成带 hash manifest 的 zip，供技能库同步。不把 zip 的自哈希写进包内。

它们不携带论文数据。默认路径指向操作者自己的工作区，运行前改成你的目录，或把 PPTX 路径传给 `audit_omml_arrows.py`。不要把生成的 `*.pptx`、`qa/*.json` 或 `.ocr_cache/` 提交进本仓库。

## 新 bot：自检预调试

克隆本仓库、把 `skills/` 装进 workflows 之后，任何用户图之前：

```bash
python3 tools/onboard_selftest.py
FIG_ROOT=<onboard_root> python tools/ocr_font_overlap_gate.py A OnboardDemo
FIG_ROOT=<onboard_root> python tools/layout_type_shape_gate.py A OnboardDemo
```

证明文件是 `qa/onboard_selftest.json`，其中 `ready` 必须为 true，并指向 `qa/OnboardDemo_ocr_font_overlap.json`、`qa/OnboardDemo_layout_type_shape.json`、`qa/OnboardDemo_whole_sbs.png`。夹具说明在 [fixtures/onboard/README.md](fixtures/onboard/README.md)（媒体槽用完整 `gold_bars/brain_layered/orig.png`）。t68u：糊截图或过简灰块仍禁止当 B。

## 仓库里没有的东西

不含论文原稿、插图、Drive 文件 ID、令牌或密钥。那些留在操作者自己的工作区。
