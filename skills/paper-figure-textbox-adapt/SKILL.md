---
name: paper-figure-textbox-adapt
description: >-
  Use when paper-figure text piles because it was split into many tiny boxes, a
  label like × L layers wraps a lone letter onto the next line, stroke weight
  looks wrong vs the figure, or a text box overflows its chrome — adaptive
  merge-vs-split and width/font fit (Daniel t17u). Merge into botdraw.
---
# Adaptive text-box merge / split / fit (Daniel t17u)

**Trigger:** 字跌在一起是因为同一语义被拆成很多小文字框且没整理；或 `× L layers` 之类把单个字母挤到下一行；或字重与全图比例不协调；或文字溢出方框/压到邻框。

Load with [botdraw](sand-workflow:botdraw), [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout), [paper-figure-text-layout-clearance](sand-workflow:paper-figure-text-layout-clearance), [paper-figure-mso-pptx-fidelity](sand-workflow:paper-figure-mso-pptx-fidelity), [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration).

## Adaptive decision (必做，禁止瞎拆)
对每个**语义单元**（一条说明、一个标签、一个标题）先判断：

| 条件 | 动作 |
|------|------|
| 单行装得下（Liberation/目标字体测宽 ≤ 可用宽 − 2×padding） | **合并为一个文字框**，一行 |
| 单行装不下，但 ORIG 本就是多行块（段落/侧注） | **一个框内软换行**（同一 `a:txBody`），按词边界，禁字母级折行 |
| 窄竖条标签（如 `× L layers`）且 ORIG 竖排 | **一个竖排文字框**（整词旋转或整串竖排），框宽 ≥ 最宽字形；禁把 `layers` 拆成 `layer` / `s` |
| 多角色必须分开（标题 vs 正文） | 多个框，但每个角色一个框；同角色 sibling 对齐 |

**禁止：** 把同一短语拆成无组织的多个 shape；字母孤行；为了挤进窄框而任意切词。

## Fit order（美观优先）
当文字相对框「太大 / 溢出 / 压邻」时，按序尝试（每步后目视）：
1. **加宽或加高本框**（若 gutter 仍 ≥ 0.3×font 且不侵邻模块）
2. **挪后面的框**（整列/整行平移，保持拓扑）写下 `layout_improve`
3. **整 role 组缩字号**（同 `(panel, role)` 一起缩，下限 ≥ 0.92× OCR `h_med`）
4. 仍溢出 → 合并碎框或改换行策略，回到自适应表

禁止只缩某一个 chip 导致同 role 字号乱跳。

## Lone-letter wrap = FAIL
- 任何标签出现单独字母/单独 `s`/`.` 占一行 → FAIL。
- 修复：加宽框 **或** 略缩字号 **或** 改单框单行/合法竖排，使 `× L layers` 完整可读。
- 测宽：用目标字体（交付用面）量字符串 advance，勿用随便猜的框宽。

## Stroke / weight（粗细）
- 字重跟 **全图同 role** 走：title / body / chip / note 各一档，来自 ORIG OCR + 目视。
- 禁局部加粗导致 Cross-Gating 比 Dual 标题还抢；禁 hairline 字在深色底上发虚。
- 描边框线粗细也跟 ORIG 面板线宽比例，不随文字溢出去乱加粗。

## Overflow（出框）
文字墨迹不得越出父圆角框 / 虚线框。若越出：
- 先扩框或缩字（见 Fit order）
- 邻框被压 → 移动邻框，不裁字
- PowerPoint 里 `wrap=square`、禁失控 autofit；一个语义一个 `txBody`

## Frozen / note columns（t17u crop）
侧注（Frozen Backbone 等）= **一个合并框**（标题+条目），或「标题框 + 正文框」最多两个；禁叠一层 “(no changes…)” 小框骑在正文上。

## Cross-Gating / short badges
短标签框宽 ≥ 字符串测宽 + padding；宁可略宽于 ORIG，也不要 `Cross-Gating` 字母漏出圆角外。

## Artifacts
`diag/<fig>_textbox_adapt.json`：每个争议标签记录 `{id, decision: merge|softwrap|vertical|split_roles, box_w, font_px, advance_w, overflow_fixed_how}`。

## FAIL classes
- 碎框堆叠导致字跌在一起
- 孤字母折行（`s` 单独一行）
- 字重与全图 role 不一致且抢镜
- 文字出框未扩框/未缩 role
- 无自适应记录就宣称整理完成

## STOP_SAME_CLASS
同类碎框/孤字母/出框连续 3 次 → 停微移，整模块按本技能重做并更新 gold_bar。
