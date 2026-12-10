---
name: paper-figure-scientific-layout-theory
description: >-
  Daniel t50u scientific layout theory for paper figures. Distills the Nature
  Reviews artwork guide, Nature scientific illustration principles, the Nature
  research figure guide (panel arrangement and fonts), and the Springer Nature
  visualization checklist into measurable rules: LTR/TTB flow, hierarchy by
  saturation/detail/grouping, same-role sibling panel scale ±10%, purposeful
  whitespace on an alignment grid, and horizontal type at one size per role
  (widen a band before stretching it tall). Gates sibling_panel_scale_ok,
  validation_match_output_scale_ok, bullet_type_scale_ok, band_aspect_ok,
  layout_theory_ok. Cited by paper-figure-visual-layout-harmony. Locked into
  botdraw. Runtime still loads botdraw once. No figure rebuild. t40u–t49u stay.
---
# paper-figure-scientific-layout-theory（Daniel t50u）

**失败类：** 框和 OCR 都过了，版面仍不像科学插图。同角色三连面板一大一小；Validation 的尺度跟 Output 对不上；子弹字号忽大忽小或被转成竖排；横带被拉高去填空；信息从右往左或从底往上读；重点和背景一样饱和；留白是空洞而不是分隔。

本技能把四份公开指南收成可测规则。只点名，不粘贴原文：

- **Nature Reviews artwork guide**，《Guide to designing figures》：信息从上到下、从左到右；颜色用来分组；同一张图里颜色、形状、朝向、顺序保持一致。
- **Nature scientific illustration principles**，《Scientific illustration for commissioned content: Our guiding principles for conceptual figures》：层级靠饱和度和细节（重点更饱和、更具体；背景更中性、更简）；相关元素成组；每一块只占它读得清所需要的空间。
- **Nature research figure guide**，《Building and exporting figure panels》（panel arrangement / fonts）：面板按字母从左到右、从上到下排；同角色面板不要无故一大一小；文字水平、无衬线、同一角色一个字号。期刊 5–7 pt（研究图）或 Reviews 全文 8 pt 只说明「角色内一致」，不是 ORIG 1:1 之上的第二套字号。
- **Springer Nature visualization checklist**，《A checklist for designing and improving the visualization of scientific data》：文字尽量水平；用留白把面板分开；用网格对齐；多面板图的刻度、标题、图例落在同一套网格上。

t40u–t49u 的门禁全部保留。本文件不放宽 t45u 的 0.92–1.08 尺度、t46u 的 ±15% 留白比、Daniel t49u 的 `validation_bullet_layout_ok`，也不代替 Kevin t48u OCR 或 Kevin t49u 同类型字号。禁止复用仍走 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。不重建图。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。

金标说明：`gold_bars/fig01_validation_scale_layout_t50u/README.md`（只 README，无二进制裁切）。

## 五条可测规则

数值从**这一张** ORIG 量，px→PPT 1:1。禁止拿上一张图的尺度来配平。

1. **信息流 LTR / TTB。** 横排的同级元素，质心 x 按 ORIG 的阅读顺序从左到右递增。竖排的同级元素，质心 y 从上到下递增。起点在左上，除非 ORIG 自己不是这个顺序。ORIG 是从左到右时，重绘不得改成从右到左、环状、或先底后顶。面板字母顺序跟这个流向。
2. **层级靠饱和度、细节、分组。** 同一组里，ORIG 当作重点的那一块仍然最饱和，背景更中性。重点的笔画更具体，背景更简。ORIG 用同一颜色或同一形状族绑在一起的元素，重绘仍在那一族。禁止把一个 ORIG 组拆成互不相关的颜色来「做层级」，也禁止把背景画得比重点更饱和。
3. **同角色三连的兄弟尺度 ±10%（`sibling_panel_scale_ok`）。** 同一角色的三连（Fig01：Output 的 T / ε / q̇，Validation 的 Ref / Pred / Err）比较兄弟，不跟别的角色比。
    - ORIG 上该三连的宽、高、面积 max/min ≤ 1.10 时，重绘也必须 max/min ≤ 1.10（宽、高、面积各自算）。
    - ORIG 自己已经超过 1.10 时，重绘的 max/min 相对 ORIG 的 max/min 满足 `| r_redraw / r_orig − 1 | ≤ 0.10`，不要把 ORIG 故意拉开的三连压成一样大。
    - 不是三连的角色不进这一条。t45u 每个模块相对自己的 ORIG 框仍是 0.92–1.08；本条是兄弟之间，不代替那一条。
4. **有目的的留白，对齐在网格上。** 留白是两组之间量到的 gutter，或 ORIG 就有的分隔。同角色带子内部，能再塞进一块同级面板的空洞 = 无目的留白 = 失败。ORIG 共边、共基线或共中心的同级元素，重绘仍共用那一条网格线，偏差 ≤ 幻灯片高度的 0.5%（与 t45u 对齐同一数字，不另开一套）。t46u 的 `whitespace_ratio_ok`（Guardian NN 与三张热图 ±15%）仍然有效，本条不改那个比。
5. **文字：水平、同一角色一个字号；先加宽，再考虑拉高（`bullet_type_scale_ok`，`band_aspect_ok`）。**
    - 子弹和同一角色的列表标签：字高 max/min ≤ 1.08。旋转角绝对值 ≤ 2°。禁止把横排子弹转成竖排来塞进窄带。
    - 同一角色横带里，每块 `| (h/w)_redraw / (h/w)_orig − 1 | ≤ 0.10`。`(h_redraw / h_orig) / (w_redraw / w_orig) > 1.10` = 拉高 = 失败。带子挤时，加宽带子或整组一起缩，禁止单块拉高。
    - Daniel t49u 的 `validation_bullet_layout_ok`（子弹相对 ORIG 更大、更紧、留白更少）仍然有效。本条只锁角色内一致和水平，不放宽那三条。
    - Kevin t49u 的 `type_uniform_pass` 仍然有效。

**Validation 对齐 Output 的尺度（`validation_match_output_scale_ok`）。** 取 Validation 三连与 Output 三连的中位宽、中位高。`| (med_val / med_out)_redraw / (med_val / med_out)_orig − 1 | ≤ 0.10`，宽和高都要满足。ORIG 两组一样大时，重绘不得把 Validation 缩成一小条或拉成高条。这不是把 Validation 子弹字号并进热图尺度。

## 门禁

先有 t43u 的 `diag/<fig>_ocr_proportion.json` 与 `diag/<fig>_ocr_layout.json`。再写 `qa/<fig>_scientific_layout_theory.json`。

字段：`sibling_panel_scale_ok`, `validation_match_output_scale_ok`, `bullet_type_scale_ok`, `band_aspect_ok`, `layout_theory_ok`, `trios[]`, `absent[]`, `measure_json[]`, `sbs_regions[]`, `failing_ids[]`, `pass`。

- **`sibling_panel_scale_ok`。** 每个在场的同角色三连满足第 3 条。量测写入 `diag/<fig>_sibling_panel_scale.json`（`trio`, `role`, `orig_max_min`, `redraw_max_min`，宽、高、面积各一组）。没有同角色三连时 `absent[]` 含 `"same_role_trios"`，不得缺字段冒充 true。
- **`validation_match_output_scale_ok`。** 上面的中位宽、中位高之比在 ±10%。没有 Validation+Output 这一对时 `absent[]` 含 `"validation_output_pair"`。
- **`bullet_type_scale_ok`。** 每个在场的子弹角色满足第 5 条的字高比和水平角。没有子弹时 `absent[]` 含 `"bullets"`。
- **`band_aspect_ok`。** 每个在场的同角色横带满足第 5 条的长宽比，且没有拉高。没有这种带子时 `absent[]` 含 `"same_role_bands"`。
- **`layout_theory_ok`。** 上面四项都为 true，并且第 1、2、4 条对在场的三连和带子都成立（LTR/TTB、饱和度/细节/分组、有目的的留白、对齐网格）。任一条失败则本项 false。

`pass` 为 true 仅当这五项都为 true，且每个 `present: true` 的三连在 `sbs_regions[]` 里有 `kind: sibling_trio` 且 `ok: true`。Fig01 在场时至少包括 Output 三连与 Validation 三连。散文「看起来像 Nature」不能代替这些字段。t40u–t49u 任一项失败时，本文件也不得写成 PASS。

[paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) 把 `sibling_panel_scale_ok` 记进和谐 JSON，±10% 的算法只以本文件为准。和谐文件的 t45u 五项和 t46u 的 ±15% 不改。

## 反馈

`user_feedback_*/t50u_scientific_layout_theory/` → 本技能 + [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony)。清单 `gold_bars/fig01_validation_scale_layout_t50u/README.md`。Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。不重建图。
