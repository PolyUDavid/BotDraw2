---
name: paper-figure-native-ppt-arrows
description: >-
  Native PPT arrows (cxnSp+headEnd); t29u ortho+touch; t32u direction vs ORIG,
  no text overlap, visible head size; t34u length spans ORIG gaps. Pair with
  arrow-proofread and workflow-edges-complete.
---
# paper-figure-native-ppt-arrows（t19u · t23u · t29u · t32u · t34u）

## 形态
只用 `cxnSp`/`a:ln` + `headEnd`/`tailEnd`（+ `prstDash`）。**禁止** 三角 shape + 线段。

## 走线（t29u）
优先正交 L/Z/bus；少斜线；端点贴目标边。

## 方向 · 压字 · 大小（t32u）
- **方向**必须与 ORIG 一致（边清单 `from→to`）；疑似反了先对照 ORIG 再画。
- **不得压字**：改道或抬 z-order；禁止箭头穿过标签。
- **头要大到看得见**：`headEnd` type=triangle（或合适类型）+ 足够 `w`/`len`；对照 ORIG 与 [arrow-proportion](sand-workflow:paper-figure-arrow-proportion)。金标外观小三角 ≈3–4pt 起，FBG 大图可按比例略放大，禁 hairline。
- **轴尖**另见 [layout-gates](sand-workflow:paper-figure-layout-gates) 朝外 poly tip，勿用翻转让 headEnd 朝里。

## 长度（t34u）
- **跨空隙拉满**：箭头必须跨越源→目标之间的空隙，端点贴边；禁止贴在框缝上的超短 stub。
- 跨面板 / 跨虚线框的边必须拉满；短隙 chip 相邻可短，但仍须触边。
- 见 [arrow-proportion](sand-workflow:paper-figure-arrow-proportion)。

## 完整性
边清单 → 一次落盘；交付前跑 [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。

## 门禁
`qa/<fig>_native_arrow_gate.json` + `qa/<fig>_arrow_proofread.json`。视觉 SBS 不过不算 PASS。
