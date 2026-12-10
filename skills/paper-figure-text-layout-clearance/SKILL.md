---
name: paper-figure-text-layout-clearance
description: >-
  Use when paper-figure text overlaps, graphics overlap, overflows boxes, or
  crowds arrows/icons: OCR text–text gate, shape clearance, whole-block boxes,
  padding, wrap before shrink, z-order; self-check each region while drawing
  (t58u). Also when MS Office shows piled text that LO missed — load
  paper-figure-mso-pptx-fidelity (t12u).
---
# Paper figure text + graphic layout clearance

## Principle
Measured slots first. **叠字 and 叠图 are hard FAIL.** OCR gate PASS 仍须目视（t58u：门禁可假阴性）。
**t12u：** 主人用 **Microsoft PowerPoint** 打开时字跌在一起 / 比例压扁 / 显示不全 = FAIL，即使 LO 门禁绿。详见 [paper-figure-mso-pptx-fidelity](sand-workflow:paper-figure-mso-pptx-fidelity)。

## Self-check while drawing（t58u）
每区落笔后立刻查叠字/骑边/出框；发现即改，禁止整页攒着修。

## Hard gates
```bash
FIG_ROOT=<figroot> python tools/ocr_font_overlap_gate.py A FigXX
FIG_ROOT=<figroot> python tools/layout_type_shape_gate.py A FigXX
```
Require overlap_pass、shape_overlap_pass、text_shape_clear_pass、text_in_box_pass。
Office check-overlap alone **not enough**.

## Whole-block text
One box per content block；禁一行一 shape；math = 真 OMML。
侧注（Frozen Backbone、Inverse Head 说明）必须有 **独立量测列**，禁止漂在 Dual / Cross-Gating 墨迹上（Fig02 t12u）。

## Clearance
1. Box padding ≥2–4 px ink inside border
2. text–text gap ≥0.3× smaller font
3. shape–shape IoU &lt; 0.05
4. text–arrow ≥1.5× shaft
5. Panel letters / titles **不得压** 截图标题条或媒体（ED）
6. Z-order: fill → chrome → pics → arrows → text/OMML
7. Chart 数字标签 **禁止数字中间折行**（`0.` 与 `54` 分两行 = FAIL）

## If still overlaps
Widen frame → wrap → role-group shrink → re-gate + 目视 SBS + **PowerPoint 打开抽查**。

## Quality sync — ink, not the padded box
An OCR or padded AABB can intersect while the ink still has a visible gap. The reverse is also true: text can exist and still be cut, covered, or broken. Do not treat “the string was recognized” as clearance.
For each hit, keep the same ROI crop of source and candidate, the box XML, and one class: missing/wrong glyph, real crop or occlusion, source semantic overlap, or pairing/recognition error. A recognition error keeps the original FAIL. Compare source line breaks with the candidate’s readable breaks. See [paper-figure-spatial-ocr-pairing](sand-workflow:paper-figure-spatial-ocr-pairing).
