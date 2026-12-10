# 安装 BotDraw

把本仓库的 `skills/` 拷进下一台 Grok Bot / Cursor Agent 的 **workflows 根目录**（该目录下每个子文件夹一份 `SKILL.md`，由 bot 按文件夹发现）。

```bash
git clone https://github.com/PolyUDavid/BotDraw.git
cd BotDraw

# 将 $BOT_WORKFLOWS_ROOT 换成这台 bot 实际的 workflows 根
mkdir -p "$BOT_WORKFLOWS_ROOT"
cp -a skills/. "$BOT_WORKFLOWS_ROOT/"

# 标准库质量同步自检。全绿不是用户图 PASS，也不需要 OCR / Office / Blender。
python3 tools/quality_sync.py selftest
python3 tools/quality_sync.py wiring
python3 -m unittest discover -s tests -v

# 新 bot：自检预调试。ready:true 之前不要画用户图。
# onboard 绘制夹具需要可选依赖：Pillow、rapidocr_onnxruntime、一款 DejaVu 或 Liberation 字体。
# LibreOffice、Blender、pdffonts 也是可选的；缺失时对应结论写 UNKNOWN，不要写成 PASS。
python3 tools/onboard_selftest.py
FIG_ROOT=<onboard_root> python tools/ocr_font_overlap_gate.py A OnboardDemo
FIG_ROOT=<onboard_root> python tools/layout_type_shape_gate.py A OnboardDemo
# 证明文件 qa/onboard_selftest.json 里 "ready": true
```

装完后，新对话先加载文件夹 **`botdraw`**。加载顺序第 0 步是 `paper-figure-onboard-selftest`（t69u）：`qa/onboard_selftest.json` 的 `ready:true` 之后再画。`internaldraw` 与 `internaldraw-2` 是历史别名，仅兼容旧提示词；二者应同样拉起 `paper-figure-media-slot-harmony`（或直接加载 botdraw）。主入口会拉起 `paper-figure-quality-merge`、`paper-figure-gold-bar-calibration`、`paper-figure-media-slot-harmony` 以及 OMML、箭头、分层 UI、t48u OCR 字号+叠字门禁、t49u 同类型字号+叠图门禁和其余门禁。

- **t58u：** `@botdraw` 加载顺序包含 `paper-figure-media-slot-harmony`（边画边自检、禁截图裁半、可选局部 AI 补槽）。见 [docs/README_T58U.md](docs/README_T58U.md)。
- **t68u B：** 需要 B 时加载顺序含 `paper-figure-b-blender`。糊截图或过简灰块 Cycles = FAIL；按 ORIG 用 Confirmation Cycles 重建（`film_transparent`、Freestyle `#34363A`、双 SUN、`SAMPLES≥96`）。范例：Fig08 (a) HIL / FiSens / PV。自测之后仍然有效。
- **t126：** `@botdraw` 在 `paper-figure-scene-ui` 之后加载 `paper-figure-illustrator-layer-trace`（Illustrator 图层临摹 → 纯矢量 A-PPT；金标 `gold_bars/asset_icons_row`）。
- **t12u–t19u（Daniel）：** 只加载 `botdraw` 即复现锁定栈：`paper-figure-mso-pptx-fidelity`、`paper-figure-ocr-proportion-layout`、`paper-figure-textbox-adapt`、`paper-figure-chart-label-boxes`、`paper-figure-box-containment`、`paper-figure-native-ppt-arrows`。
- **t22u：** `paper-figure-throughput`。Runtime 只加载 `botdraw` 一次；Catalog 按需读，不在每图上逐条 Skill。
- **t23u：** `paper-figure-workflow-edges-complete`。ORIG 箭头、连线、分叉都要在；量完边清单再一次画原生连接线。文字不叠不能代替边完整。
- **t29u：** 箭头优先正交弯折、端点接满、少斜线；原生 `headEnd` 不变。
- **t32u：** `paper-figure-arrow-proofread`。校审方向对齐 ORIG、轴尖朝外、不压字、原生头够大。见 `gold_bars/owner_a2d_t24u/meta/T32U_ARROW_PROOFREAD.md`。
- **t34u：** `paper-figure-panel-block-detail`。每个 section/branch 按 ORIG 画内部模块，禁止空壳；箭头长度必须跨空隙，禁止无故超短 stub。见 `gold_bars/owner_a2d_t24u/meta/T34U_BLOCK_DETAIL_ARROW_LEN.md`。
- **t40u：** `paper-figure-nn-heatmap-layout`。神经网络必须是 ORIG 全拓扑，禁止空壳；热图须达 Blender Cycles 级或同等；标注箭头尖扎同一物理参照，并校比例与对齐；密图面板禁止大块死白。门禁 `nn_schematic_ok`、`heatmap_grade_ok`、`arrow_referent_ok`、`whitespace_ok`。清单 `gold_bars/fig01_nn_heatmap_arrow_whitespace_t40u/checklist.md`。
- **t41u–t43u：** `paper-figure-nn-heatmap-layout` 与 `paper-figure-forbid-reuse-1to1`。ORIG 细 NN 网格（禁粗线）；两车各自 1:1；RTD/温度计箭头尾接入电池线束；热图构图含 `T(x,y,z,t)`，ORIG 近正交则不另加倾斜；Validation Comparison 边框清楚。禁止复用，串行 1:1，尖和尾都量，一次确认一张图。Panel B 整张神经/模型骨干箭头 1:1（边清单只量一次，再走 workflow-edges-complete、native-ppt-arrows、arrow-proofread）。先量准再 px→PPT 1:1；PASS 前须有 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（或同等量测 JSON）。门禁 `nn_line_weight_ok`、`cars_1to1_ok`、`arrow_loom_tail_ok`、`heatmap_orig_match_ok`、`validation_panel_ok`、`panel_b_arrows_1to1_ok`、`proportion_measure_ok`。清单 `gold_bars/fig01_nn_line_arrow_car_heatmap_t41u/checklist.md`。Runtime 仍只加载 `botdraw` 一次。
- **t44u：** `paper-figure-forbid-reuse-1to1` 与 `paper-figure-nn-heatmap-layout`。箭头弯折量 waypoint 跟 ORIG；禁止叠层（Q-FLN 与分支标题、ε 压进 Closure、Cross-Gating 头堆叠、字穿箭头）；同角色 Q/ε 同字号，拥挤标签调开。PASS 前自检这三类 SBS 裁切。门禁 `arrow_bend_match_ok`、`layer_overlap_ok`、`font_role_ok`。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`。Runtime 仍只加载 `botdraw` 一次。
- **t45u：** `paper-figure-visual-layout-harmony`，并由 `paper-figure-forbid-reuse-1to1` 锁住。邻近、对齐、尺度层级、间隙、长宽比、视觉重量、先摊平再堆叠。OCR 叠字通过仍可能不和谐。门禁 `text_marker_clearance_ok`、`module_gutter_ok`、`schematic_scale_ok`、`card_title_clearance_ok`、`visual_harmony_ok`。Fig01：摊平四尺度 Fourier；Sparse FBG 输入不压点；Guardian NN 缩回量到的框；Validation 卡片不吃标题。清单 `gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`。Runtime 仍只加载 `botdraw` 一次。
- **t46u：** `paper-figure-nn-heatmap-layout`，`whitespace_ratio_ok` 与 `sibling_edge_ok` 同时记在 `paper-figure-visual-layout-harmony`，并由 `paper-figure-forbid-reuse-1to1` 锁住。Guardian NN 与三张热图留白比 ±15%；Validation Ref→Pred→Err 原生箭头，禁止高空柱；NN 网格只略加粗到 ORIG；Chassis 尖清楚；硬件箭头清单 1:1。门禁 `guardian_nn_heatmap_whitespace_ok`、`validation_inter_heatmap_arrows_ok`、`panel_b_hardware_arrows_ok`、`nn_line_weight_ok`、`whitespace_ratio_ok`、`sibling_edge_ok`。说明 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`。Runtime 仍只加载 `botdraw` 一次。
- **t47u：** `paper-figure-forbid-reuse-1to1`。Elastic strain → 竖茎 → 水平 T 杠 → 三个头进入 Recommended 的 block depth、order depth、ECTM head。Recommended 标签不压 OMML。门禁 `panel_b_branch_arrows_ok`、`recommended_card_text_clearance_ok`。说明 `gold_bars/fig01_panel_b_branch_arrows_t47u/README.md`。禁止复用的规则不改。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t48u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 锁住。FBG/Guardian Input 稀疏 Δλ(t) 与虚线引线跟 ORIG；Output T→ε→q̇ 与 Validation Ref→Pred→Err 都循序渐进，禁止复制粘贴。第二组原生箭头仍是 t46u。门禁 `fbg_input_topology_ok`、`heatmap_progressive_ok`。说明 `gold_bars/fig01_heatmap_progressive_t48u/README.md`。这不是 Kevin 的 OCR 叠字 t48u。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t49u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 锁住。`paper-figure-visual-layout-harmony` 只引用，不另写阈值。Recommended 一根茎到三张卡片，禁止中杠/侧边多余箭头（t47u 三头仍有效）。Inverse Head→ECTM / Q_rev / ε_pl 不压字。热图为 PPT 分层二维色块，颗粒可选，两组仍循序渐进。Guardian NN 与 FBG input 在画框下部。Validation 子弹更大、更紧、留白更少。Panel C 车下独立 RTD/温度计盒子。Chassis 到右侧面板的三支箭头不叠。门禁 `recommended_fork_clean_ok`、`polyline_text_clearance_ok`、`heatmap_ppt_blocks_ok`、`guardian_nn_vertical_ok`、`validation_bullet_layout_ok`、`panel_c_rtd_box_ok`、`chassis_triple_arrow_ok`。说明 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。这不是 Kevin 的同类型字号与叠图 t49u。Fig03 起约 60 张：质量第一、认真 1:1，速度第二。禁止复用不改。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t50u：** `paper-figure-scientific-layout-theory`，`sibling_panel_scale_ok` 同时记在 `paper-figure-visual-layout-harmony`。同角色三连尺度 ±10%；Validation 对齐 Output；文字水平、角色内一个字号；先加宽再拉高。门禁 `sibling_panel_scale_ok`、`validation_match_output_scale_ok`、`bullet_type_scale_ok`、`band_aspect_ok`、`layout_theory_ok`。说明 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。t40u–t49u 不改。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **Daniel t51u：** `paper-figure-nn-heatmap-layout`，并由 `paper-figure-forbid-reuse-1to1` 引用。Panel A 的 RTD / 多点 T / 稀疏 ε 尖落在量到的传感器或光纤点，尖心质心写入量测 JSON。门禁 `chassis_callout_tip_ok`。说明 `gold_bars/fig01_chassis_callout_tips_t51u/README.md`。不重建图。Runtime 仍只加载 `botdraw` 一次。
- **t24u–t27u：** `paper-figure-a2d-gold-refine`。质量第一（t27u）。金标 `gold_bars/owner_a2d_t24u/`。箭头外观像小三角，实现用原生 `headEnd`。

## 新 bot：自检预调试

`qa/onboard_selftest.json` 必须 `"ready": true`。无此文件不得宣称 ready，不得开始用户 `FIG_ROOT`。命令：

```bash
python3 tools/onboard_selftest.py
FIG_ROOT=<onboard_root> python tools/ocr_font_overlap_gate.py A OnboardDemo
FIG_ROOT=<onboard_root> python tools/layout_type_shape_gate.py A OnboardDemo
```

夹具 [fixtures/onboard/README.md](fixtures/onboard/README.md) 指向 `gold_bars/brain_layered`，并说明如何产出 OnboardDemo。t68u 粗糙 B 禁令在自测之后仍然有效。

本地 Cursor 的粘贴提示词在 [docs/MASTER_PROMPT_zh.md](docs/MASTER_PROMPT_zh.md)：对话里 `@botdraw`。

`tools/` 留在克隆目录里按需运行，不必拷进 workflows 根。`fig_gate_audit.py` 需要本机已安装的 Python 3、`lxml`、`Pillow`，并且它写死了操作者工作区路径，跑之前改 `ROOT`。`audit_omml_arrows.py` 接受 PPTX 路径参数：

```bash
python3 tools/audit_omml_arrows.py /path/to/Fig01.pptx
```

`ocr_font_overlap_gate.py` 是宣称 PASS / 冻结前的 OCR 字号 + 叠字硬门禁（Kevin t48u）。需要 Python 3、`Pillow`、`rapidocr_onnxruntime`。`FIG_ROOT` 指向操作者自己的图目录：

```bash
FIG_ROOT=<figroot> python tools/ocr_font_overlap_gate.py A FigXX
```

通过条件与 JSON 字段见 [docs/OCR_FONT_OVERLAP_GATE.md](docs/OCR_FONT_OVERLAP_GATE.md)。仅 office check-overlap 不够。

`layout_type_shape_gate.py` 是同一轮宣称 PASS / 冻结前的同类型字号 + 叠图硬门禁（Kevin t49u）。需要 Python 3（标准库；读 PPTX 与 `diag/<fig>_measure_coords.json`）。`FIG_ROOT` 同样指向操作者自己的图目录：

```bash
FIG_ROOT=<figroot> python tools/layout_type_shape_gate.py A FigXX
```

通过条件：`qa/<fig>_layout_type_shape.json` 里 `type_uniform_pass`、`shape_overlap_pass`、`text_shape_clear_pass` 都为真。字段见 [docs/LAYOUT_TYPE_SHAPE_GATE.md](docs/LAYOUT_TYPE_SHAPE_GATE.md)。两道门禁都要过；只跑其中一道不算 PASS。

`layout_type_shape_gate.py` 只读取 `FIG_ROOT/out_A/<Fig>.pptx` 或 `FIG_ROOT/out_B/<Fig>.pptx`。`FIG_SUPPLEMENTARY=1` 时改为对应的 `SI/` 子目录。缺 B 不会改用 A，也不会递归搜到旧备份。阈值仍是 t49u 原值。

空间配对（标准库）：

```bash
python3 tools/spatial_ocr_pairing.py --source qa/src_boxes.json --redraw qa/redraw_boxes.json --out qa/Fig_spatial_ocr_pairing.json
```

字体证据读的是 PDF 文件里的 `/BaseFont`。`pdffonts`（poppler-utils）可选；没安装时 span 归属保持 UNKNOWN，不能用 `fc-match` 填上。

```bash
python3 tools/quality_sync.py font-evidence --pdf path/to/exported.pdf
```

## 要拷贝的技能文件夹（49）

- `a-ppt`
- `advsci-endnote-polish`
- `botdraw`
- `getting-started`
- `internaldraw`
- `internaldraw-2`
- `paper-figure-a-ppt`
- `paper-figure-a2d-gold-refine`
- `paper-figure-arrow-proportion`
- `paper-figure-arrow-proofread`
- `paper-figure-b-blender`
- `paper-figure-box-containment`
- `paper-figure-chart-label-boxes`
- `paper-figure-data-provenance`
- `paper-figure-dense-region-pipeline`
- `paper-figure-feedback-to-skill`
- `paper-figure-font-renderer-proof`
- `paper-figure-fig01-gold-bar`
- `paper-figure-forbid-reuse-1to1`
- `paper-figure-full-omml`
- `paper-figure-gold-bar-calibration`
- `paper-figure-hierarchical-measure`
- `paper-figure-indistinguishable-gate`
- `paper-figure-illustrator-layer-trace`
- `paper-figure-layout-distribution`
- `paper-figure-layout-gates`
- `paper-figure-layout-gates-2`
- `paper-figure-media-slot-harmony`
- `paper-figure-mso-pptx-fidelity`
- `paper-figure-native-ppt-arrows`
- `paper-figure-nn-heatmap-layout`
- `paper-figure-ocr-proportion-layout`
- `paper-figure-onboard-selftest`
- `paper-figure-panel-block-detail`
- `paper-figure-quality-merge`
- `paper-figure-scene-ui`
- `paper-figure-scientific-layout-theory`
- `paper-figure-semantic-overlap-exceptions`
- `paper-figure-source-symbol-audit`
- `paper-figure-spatial-ocr-pairing`
- `paper-figure-text-layout-clearance`
- `paper-figure-textbox-adapt`
- `paper-figure-throughput`
- `paper-figure-type-calibration`
- `paper-figure-unified-delivery`
- `paper-figure-visual-layout-harmony`
- `paper-figure-workflow-edges-complete`
- `ppt-blender`
- `scientific-figure-faithful-replica`
- `vector-ui-overlay-stack`

每个文件夹只含 `SKILL.md`。不要改名，入口技能按文件夹名加载。

## 名称冲突：`layout-gates` 与 `layout-gates-2`

这两个文件夹的 YAML 都写成了 `name: paper-figure-layout-gates`：

| 文件夹 | 内容 |
| --- | --- |
| `paper-figure-layout-gates` | ConsensusRetNet 金线（t41u/t42u/t53u）：坐标刻度、Abl 引导线、图表 z-order / 标记、Fig08 机制阶梯线、`axis_arrows_outward_pass`。`paper-figure-quality-merge` 指的是这一份。 |
| `paper-figure-layout-gates-2` | 文字入框（`text_in_box_pass`）、左右不镜像（`panel_side_match`）、Key 网格 IoU（`key_grid_iou`）。 |

若加载器只认 YAML `name`，后拷贝的那一份会盖住前一份。需要指定某一份时，**按文件夹路径加载**，不要只凭 `name`。两份都要留在 workflows 根里。

## t53u/t54u 追加

1. 仓库根保留 `gold_bars/`。
2. `ln -s /path/to/BotDraw/gold_bars FIG_ROOT/gold_bars`
3. 新技能 `paper-figure-gold-bar-calibration` 由 botdraw 加载顺序拉起。
