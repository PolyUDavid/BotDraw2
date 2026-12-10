---
name: paper-figure-arrow-proportion
description: >-
  Use when paper-figure arrows are too short, hairline heads, or unclear
  (t32u/t34u), miss the ORIG physical referent (t40u), or faked with triangle
  shapes (t19u). Enforce visible head size, referent alignment, AND length
  spanning ORIG gaps.
---
# paper-figure-arrow-proportion（t19u · t32u · t34u）

交付箭头 = 原生 `a:ln` + `headEnd`/`tailEnd`。见 [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows) + [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。

## 比例（t32u）
- 头相对线宽协调；**必须肉眼可辨**（SBS 缩略图也能看出朝向）。
- 禁：裸三角 shape、巨三角挡字、hairline 几乎看不见的 tip。
- 流程线约 0.5–0.75 pt 时，head `w`/`len` 按 ORIG 标定，宁可略大不可过小。
- 方向对齐 ORIG；反了 = FAIL。

## 参照与对齐（t40u）
- callout 尖必须扎在 ORIG 的同一物理对象上，尖心在该对象墨迹上。
- 头与杆的比例、接近角跟 ORIG：肉眼可辨，既不巨也不发丝。
- `arrow_referent_ok`。见 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)。

## 长度（t34u）
- **跨距对齐 ORIG：** 箭头必须跨越源→目标之间的空隙，端点贴边；禁止「贴在框缝上的超短 stub」。
- 量 ORIG 同名边的视觉长度 / 框间距，重画时长度不低于合理比例（约 ≥ ORIG 间距的大部分，禁止只画 1–3pt 装饰尖）。
- 短隙模块间（chip 相邻）可短，但仍须 **触边**；跨面板 / 跨虚线框的边必须拉满。
- `qa`：`arrow_length_ok` / `n_too_short`；对照 owner crop「太短」归档。

## Hard bans
三角拼线 · 无 tip 有向边 · 头不可见 · 方向反 · 压字 · **无故过短**
