---
name: paper-figure-box-containment
description: >-
  Use when child chips, text, or shapes spill past a parent dashed/solid frame
  (Channel-Mix past Dual branch, Frozen note clipped, titles cut) — keep every
  child strictly inside its parent with measured padding (Daniel t19u). Merge
  into botdraw.
---
# Box containment — children inside parents (Daniel t19u)

**Trigger:** 子方框/文字越过父虚线框或实线框（如 Channel-Mix 伸出 Dual 橙/蓝框；Frozen 侧注被裁；标题缺字）。

Load with [botdraw](sand-workflow:botdraw), [paper-figure-textbox-adapt](sand-workflow:paper-figure-textbox-adapt), [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout), [paper-figure-text-layout-clearance](sand-workflow:paper-figure-text-layout-clearance).

## Hard rule
每个子 shape 的 AABB 必须落在父 frame 内，且距父边 ≥ `pad`（默认 4–8 px，跟 ORIG gutter）。墨迹同样不得出框。

## Fix order
1. 量 ORIG：父框与每个子芯片的 bbox → `diag/<fig>_box_containment.json`
2. 子芯片略缩宽/高或左移，使右缘 ≤ 父右缘 − pad
3. 仍塞不下 → 加宽父框（保持与邻面板 gutter）或整组 chip 缩字号（同 role）
4. 文字出框走 [paper-figure-textbox-adapt](sand-workflow:paper-figure-textbox-adapt)

## Frozen / note frames
侧注整段可见：框宽 ≥ 最长行测宽 + padding；禁右侧裁半句。

## Gate
`containment_pass`: 对每对 (child, parent)，`child.max_x ≤ parent.max_x - pad` 且 y 同理。失败 = FAIL，不得 Drive。

## FAIL
子框压父边或穿出；父框内 padding 为 0 导致贴边糊成一块。
