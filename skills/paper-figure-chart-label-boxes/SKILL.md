---
name: paper-figure-chart-label-boxes
description: >-
  Use when paper-figure chart/trajectory point labels, tick labels, or callout
  numbers have wrong box size, split digits, collide with markers/axes, or look
  oversized vs ORIG — set box and font proportions from OCR (Daniel t18u Fig02).
  Merge into botdraw.
---
# Chart / trajectory label boxes + proportions (Daniel t18u)

**Trigger:** 折线/柱状图上的点标注（如 `0.5413`）、轴刻度、旁注数字框比例不对：框太大/太小、数字折行、压住 marker/轴线、字号相对 ORIG 失调。

Load with [botdraw](sand-workflow:botdraw), [paper-figure-ocr-proportion-layout](sand-workflow:paper-figure-ocr-proportion-layout), [paper-figure-textbox-adapt](sand-workflow:paper-figure-textbox-adapt), [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration), [paper-figure-mso-pptx-fidelity](sand-workflow:paper-figure-mso-pptx-fidelity).

## Hard rules
1. **每个点标注 = 一个文字框**，内容**单行**（完整 `0.5413`），禁止 `0.` / `5413` 分两行，禁止碎成多个 shape。
2. **框宽** = 目标字体测得的 advance(字符串) + 左右 padding（默认各 ≥ 0.15×font_px）；框高 = font_px × 1.15–1.25（含 baseline），不要巨大空白选区框。
3. **字号** = OCR role `chart_val` / `point_label` 的 `h_med`（见 `diag/<fig>_ocr_proportion.json`），同图所有点标注同一 `font_px`（max/min ≤ 1.08）。
4. **位置：** 标注中心相对 marker 的偏移取 ORIG OCR 质心；与 marker 净距 ≥ 0.5×font_px；与邻标注 AABB IoU = 0；不压轴线/网格数字。
5. **美观：** 框本身无描边无底（除非 ORIG 有 chip）；字重 = 全图 `chart_val` role；颜色跟 ORIG 系列色。

## Fit order（比例不对时）
1. 按测宽重设框宽/高（先改框，不先乱缩字）
2. 微移标注（保持相对 marker 的 ORIG 方位：上方优先）
3. 整组 `chart_val` 略缩字号（≥ 0.92× OCR h_med）并同步所有点
4. 仍碰车 → 交错上下放置，但须在 `diag/<fig>_chart_label_layout.json` 记录，且 SBS 仍清晰

## Axis ticks
`chart_tick` role：同样单行、统一字号、框贴刻度；Y 轴竖排标签用**一个**竖排框，禁逐字碎框。

## Artifacts
`diag/<fig>_chart_label_boxes.json`：
```json
{
  "role_font_px": 46,
  "padding_x": 7,
  "labels": [{"text": "0.5413", "box": [x,y,w,h], "marker": [mx,my], "advance_w": 62}]
}
```

## FAIL
- 点标注数字折行或碎框
- 选中态可见的巨大空框（高/宽 ≫ 墨迹）
- 点标注字号互不一致或相对 ORIG h_med 偏离 band
- 标注压 marker / 轴 / 彼此重叠

## STOP_SAME_CLASS
同类点标注比例/折行连续 3 次 → 停微移，按 OCR 重测整条轨迹标注层。
