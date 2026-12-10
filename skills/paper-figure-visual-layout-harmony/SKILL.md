---
name: paper-figure-visual-layout-harmony
description: >-
  Use when a paper figure is 1:1 on boxes but visually disharmonious (Daniel
  t45u): proximity, alignment, scale hierarchy, clearance, aspect fitness,
  optical weight, and flatten-before-stack. OCR/geometry gates
  text_marker_clearance_ok, module_gutter_ok, schematic_scale_ok,
  card_title_clearance_ok, visual_harmony_ok. Fig01: flatten the 4-scale
  Fourier, keep Sparse FBG input off the dots, shrink Guardian NN, keep
  Validation cards clear of titles. Also lock t46u whitespace_ratio_ok and
  sibling_edge_ok (thresholds live in nn-heatmap-layout). Daniel t49u
  polyline clearance, Guardian/FBG vertical position, and Validation bullet
  packing are cited here; their thresholds stay in nn-heatmap-layout.
  Daniel t50u sibling panel scale ±10% is sibling_panel_scale_ok; the
  rule lives in paper-figure-scientific-layout-theory. Locked into
  botdraw. Runtime still loads botdraw once.
---
# paper-figure-visual-layout-harmony（Daniel t45u）

**失败类：** 框不重叠、OCR 叠字也绿，版面仍然不和谐。四尺度 Fourier 被堆成一摞；Sparse FBG 的输入字压在点上；Guardian NN 比 ORIG 大；Validation 卡片吃掉标题。

Kevin 的 t48u/t49u 只证明字高、叠字和叠图。本技能是其后的比例与间隙门禁。Daniel Fig01 t48u（热图循序渐进、FBG 输入）是另一道门，不在这句里。Daniel t49u 的折线间隙、Guardian/FBG 高低和 Validation 子弹只在文末引用，阈值在 nn-heatmap-layout。Daniel t50u 的同角色兄弟尺度 ±10% 记在本文件的 `sibling_panel_scale_ok`，算法只在 [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)。流程禁复用见 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。字号比与模块位置仍走 [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout)。同角色字号与叠图仍走 [paper-figure-layout-distribution](sand-workflow:paper-figure-layout-distribution)。

金标清单：`gold_bars/fig01_visual_layout_harmony_t45u/checklist.md`（只 checklist，不提交大体积 orig.png）。

## 七条比例 / 间隙

数值都从这张图自己的 ORIG 量，px→PPT 1:1。禁止拿上一张图的间距来「配平」。

1. **邻近（proximity）。** 标签属于它命名的那一个标记或模块。输入字和它的 FBG 通道是一组；不要把输入字放进点云，也不要贴到旁边的 Validation 卡片上。重绘后，该标签最近的兄弟模块必须仍是 ORIG 上最近的那一个。
2. **对齐（alignment）。** ORIG 共边、共基线或共中心的同级元素，重绘后仍共用那一条轴。同一条带子上，顶边或基线的偏差 ≤ 幻灯片高度的 0.5%。
3. **尺度层级（scale hierarchy）。** 字号顺序跟 OCR 角色：title ≥ section ≥ body ≥ caption（ORIG 就是这个顺序时）。示意图是模块，不是标题。示意图里的字可以是 body/chip，整块示意图不得压过面板标题，也不得高于 ORIG 量到的框。
4. **间隙（clearance）。** 比「AABB 不相交」更严。
    - 文字对标记/点：间隙 ≥ max(0.35 × 字高, 1.5 × 标记直径)，且 IoU = 0。
    - 模块 gutter：同一对兄弟，重绘 gutter ≥ 0.92 × ORIG gutter。ORIG 本身挤，只允许按 t13u 加 gutter，并写入 `diag/<fig>_layout_improve.json`；没有这条记录时，gutter ≤ 1.25 × ORIG。
    - 卡片与标题：间隙 ≥ 0.4 × 标题字高，IoU = 0。ORIG 把标题嵌在卡片头带里时，重绘也只放在那条头带里。
    - 字与箭头的间隙仍归 Kevin t48u，不在这里放宽。Inverse Head→ECTM / Q_rev / ε_pl 折线不压字是 Daniel t49u 的 `polyline_text_clearance_ok`，阈值在 nn-heatmap-layout，不在这里放宽。
5. **长宽比（aspect fitness）。** 每个模块 `| (w/h)_redraw / (w/h)_orig − 1 | ≤ 0.08`。禁止把 Fourier 尺度拉成高条去填一层竖堆，也禁止把 Validation 卡片压扁给过大的 NN 让位。
6. **视觉重量（optical weight）。** 示意图的宽、高、面积都要落在 ORIG 的 0.92–1.08。超过就整组缩回量到的框（节点、笔画、示意图内的字一起缩）。稀疏点保持 ORIG 直径（0.92–1.08）；禁止把点放大去填 ORIG 故意留空的地方。密图内部死白仍归 `whitespace_ok`，两条同时有效。
7. **先摊平再堆叠（flatten-before-stack）。** ORIG 把同级元素放在一条横带里，重绘就保持一条横带。只有 ORIG 自己堆叠时才堆叠。横带判定：同级并集 `w/h ≥ 1.4`，且各中心的 y 跨度 ≤ 并集高度的 0.35。重绘必须仍满足这两条，同级高度 max/min ≤ 1.08，阅读顺序跟 ORIG 从左到右。带子挤时，整组一起缩或加宽带子，禁止折成 2×2 或竖塔。

## OCR / 几何门禁

先有 t43u 的 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`（模块、文字框、标记、gutter、质心）。再写 `qa/<fig>_visual_layout_harmony.json`。

字段：`text_marker_clearance_ok`, `module_gutter_ok`, `schematic_scale_ok`, `card_title_clearance_ok`, `visual_harmony_ok`, `whitespace_ratio_ok`, `sibling_edge_ok`, `sibling_panel_scale_ok`, `archetypes[]`, `absent[]`, `measure_json[]`, `sbs_regions[]`, `failing_ids[]`, `pass`。

- **`text_marker_clearance_ok`。** 每条输入/标签文字与每个点或标记满足第 4 条的间隙和 IoU。点直径在 0.92–1.08。没有标记时写入 `absent[]: "markers"`，不能靠缺字段当成 true。
- **`module_gutter_ok`。** 每一对兄弟模块的 gutter 和对齐满足第 1、2、4 条。有兄弟模块就必须量，不能缺省。
- **`schematic_scale_ok`。** 每个 `kind: schematic` 的模块（含 Guardian NN、Fourier 尺度）宽、高、面积都在 0.92–1.08。没有示意图时写入 `absent[]: "schematics"`。
- **`card_title_clearance_ok`。** 每张带标题的卡片满足第 4 条的标题间隙。没有这类卡片时写入 `absent[]: "cards"`。
- **`visual_harmony_ok`。** 上面四项都为 true，且七条规则对在场的原型都成立（摊平、邻近、对齐、尺度层级、长宽比、视觉重量）。任一条失败则本项 false。

`pass` 为 true 仅当这五项 OCR/几何门禁都为 true，t46u 的 `whitespace_ratio_ok` 与 `sibling_edge_ok` 也都为 true，t50u 的 `sibling_panel_scale_ok` 为 true，且 `qa/<fig>_scientific_layout_theory.json` 的 `layout_theory_ok` 为 true，且每个 `present: true` 的原型在 `sbs_regions[]` 里有一条 `ok: true`。`kind` 取 `fourier` | `fbg_dots` | `guardian_nn` | `validation_card`。缺一类，`pass` 就是 false。散文「看起来齐」不能代替这些字段。Kevin OCR t48u、t49u、t44u 任一失败时，本文件也不得写成 PASS。Daniel Fig01 t48u（热图循序渐进）是另一道门，见 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)，不改这里的五项。t45u 五项的定义不因 t50u 改写。

## Fig01 四个原型

Fig01 的 `archetypes[]` 必须四条都在。不在这张图上的写 `present: false`。

1. **摊平四尺度 Fourier（`fourier`）。** 四个尺度是一条横带：等高、共基线、gutter 照 ORIG。禁止竖堆或 2×2。挤就整组缩。关联 `visual_harmony_ok`、`schematic_scale_ok`、`module_gutter_ok`。
2. **Sparse FBG 输入对点（`fbg_dots`）。** 输入字留在量到的槽里，不压在点上。点径跟 ORIG，不放大。关联 `text_marker_clearance_ok`。
3. **缩小 Guardian NN（`guardian_nn`）。** 网络示意大于 ORIG 框时，整组缩回量到的宽高。只缩标签、留下过大的节点 = FAIL。拓扑与线宽仍归 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)；这里只锁尺度。关联 `schematic_scale_ok`。
4. **Validation 卡片对标题（`validation_card`）。** 卡片填色不盖标题，间隙 ≥ 0.4 × 标题字高。同一行标题共基线。关联 `card_title_clearance_ok`。

PASS 前对这四个在场原型各做一张 SBS 裁切（ORIG | 重绘），记入 `sbs_regions[]`。

## t46u 留白比与兄弟边

上面五项 OCR/几何门禁保持不变，阈值也不改。

另加两项。±15% 的算法、Guardian NN 与三张热图（Fig01 为 Output 的 T、ε、q̇）、高空柱和高缝的定义，只以 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) 的 t46u 为准。本文件不另写数字。

- **`whitespace_ratio_ok`。** 那些块的留白比相对这一张 ORIG 在 ±15% 以内。量测是 `diag/<fig>_whitespace_ratio.json`。
- **`sibling_edge_ok`。** 那些兄弟边的间隙相对 ORIG 在 ±15% 以内。禁止高空柱，也禁止并成一条缝。

没有这组 Guardian NN + 三热图时，写入 `absent[]`: `"guardian_nn_heatmaps"`，不得缺字段冒充 true。清单 `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`。

## t50u 同角色兄弟尺度

上面五项 OCR/几何门禁保持不变，t46u 的 ±15% 也不改。

**`sibling_panel_scale_ok`。** 同一角色三连的宽、高、面积，兄弟之间 ±10%。Fig01 是 Output 的 T / ε / q̇ 与 Validation 的 Ref / Pred / Err。ORIG 自己已经拉开时，跟 ORIG 的 max/min 比，不要压成一样大。±10% 的算法、Validation 对 Output 的中位尺度、子弹水平与角色内字号、先加宽再拉高，只以 [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory) 为准。本文件不另写数字。

没有同角色三连时，写入 `absent[]`: `"same_role_trios"`，不得缺字段冒充 true。清单 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。其余四项（`validation_match_output_scale_ok`、`bullet_type_scale_ok`、`band_aspect_ok`、`layout_theory_ok`）写在 `qa/<fig>_scientific_layout_theory.json`。和谐 `pass` 要求 `layout_theory_ok` 为 true，不把那四项的阈值抄到这里。Daniel t49u 的 `validation_bullet_layout_ok` 不因本条放宽。

## Daniel t49u 位置与间隙（阈值不在这里）

上面七条和 t45u 五项不改。t46u 的 ±15% 也不改。下面三项的数字只在 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)。本文件不把它们写进 `qa/<fig>_visual_layout_harmony.json` 的 `pass` 公式，避免和第二套阈值分叉。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。

- **`polyline_text_clearance_ok`。** Inverse Head→ECTM、Inverse Head→Q_rev、Inverse Head→ε_pl 的折线不压文字。t45u 的文字对点间隙不代替这组折线。
- **`guardian_nn_vertical_ok`。** Guardian NN 与 FBG input 在画框下部，跟 ORIG 的偏低位置。t45u 的 `schematic_scale_ok` 只锁尺度（缩回量到的框），不锁高低。
- **`validation_bullet_layout_ok`。** Validation 子弹更大、更紧、留白更少。t45u 的卡片对标题不代替子弹排版。

Kevin 的同类型字号与叠图 t49u 仍是另一道门。Daniel t49u 也不改擦掉重画。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。

## 反馈

`user_feedback_*/t45u_visual_layout_harmony/` → 本技能 + [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。
`user_feedback_*/t46u_nn_whitespace_arrow/` → `whitespace_ratio_ok` 与 `sibling_edge_ok`。数字在 nn-heatmap-layout。
`user_feedback_*/t49u_arrow_heatmap_panelc/` → 折线不压字、Guardian/FBG 偏低、Validation 子弹更紧。数字在 nn-heatmap-layout。清单 `gold_bars/fig01_t49u_arrow_heatmap_panelc/README.md`。
`user_feedback_*/t50u_scientific_layout_theory/` → `sibling_panel_scale_ok`。±10% 与其余理论门禁在 [paper-figure-scientific-layout-theory](sand-workflow:paper-figure-scientific-layout-theory)。清单 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。
