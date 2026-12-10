---
name: paper-figure-workflow-edges-complete
description: >-
  Use when paper-figure redraw is missing arrows/edges (t23u), uses ugly
  diagonals / floating stubs (t29u), Panel B neural/model-backbone arrows
  are not a 1:1 trace (t42u), or arrow bends do not match ORIG waypoints
  (t44u). Measure ORIG edges, routes, and bend waypoints once; native PPT
  connectors in one pass. Locked into botdraw.
---
# paper-figure-workflow-edges-complete（Daniel t23u · t29u）

**失败类：** 文字不叠了，但 **箭头/连线/分叉不完整**；或箭头在但 **乱斜、过短、接不到块**（相对 ORIG 不美观）。

## 硬合同
1. **边清单先于绘制。** `diag/<fig>_workflow_edges.json`：每条边 `id, from, to, kind, head|tail, panel, route (ortho|diag)`。禁止凭印象少画。
2. **量完就画。** Runtime 只加载 [botdraw](sand-workflow:botdraw) 一次；边清单 → 一次 builder 用 [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows) 全部落成。
3. **走线（t29u）。** 对照 ORIG：**优先 L/Z/bus 正交弯折**；尽量少斜线；端点必须贴到目标边（禁悬空短箭）。
4. **完整性门禁。** `qa/<fig>_workflow_edges_gate.json`：关键边缺一 FAIL；另查 floating stubs。
5. **清晰度。** 线宽/虚线对照 ORIG；原生 `headEnd`；禁三角拼线。
6. **与文字解耦。** 文字 PASS ≠ 边完整 ≠ 走线美观。

## 自检
- Dual 内无连接 / Cross-Gating·Inverse 悬空 → FAIL
- Inverse / Cross-Gating 用斜线而 ORIG 是弯折 → FAIL（t29u）
- 箭头头尾碰不到色块边 → FAIL

## Panel B 骨干箭头（t42u）
Panel B 里每一条神经/模型骨干架构箭头都要 1:1 临摹 ORIG，不是抽样。边清单仍只量一次，写入 `diag/<fig>_workflow_edges.json`，`panel` 标出 Panel B，并带 `head` 与 `tail`。落笔走本技能 + [native-ppt-arrows](sand-workflow:paper-figure-native-ppt-arrows) + [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。门禁 `panel_b_arrows_1to1_ok`，见 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout)。缺一条、方向反、头尾不在 ORIG 同一端点 = FAIL。

## 弯折位置（t44u）
正交只说明优先 L/Z，不说明拐点在哪。每条弯折箭头量 ORIG waypoint，写入同一份边清单的 `waypoints[]`，再 1:1 落笔。门禁 `arrow_bend_match_ok`。该弯却拉直、多拐、或拐点不在量到的位置 = FAIL。字穿箭头同时失败 `layer_overlap_ok`。见 [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout) 与 [paper-figure-forbid-reuse-1to1](sand-workflow:paper-figure-forbid-reuse-1to1)。清单 `gold_bars/fig01_arrow_bend_overlap_font_t44u/checklist.md`。

## 反馈
`user_feedback_*/t29u_ortho_arrows_text/` → 本技能 + native-ppt-arrows + botdraw。
`user_feedback_*/t42u_panel_b_arrows_1to1/` → Panel B 边清单。
`user_feedback_*/t44u_arrow_bend_overlap_font/` → 弯折 waypoint。
