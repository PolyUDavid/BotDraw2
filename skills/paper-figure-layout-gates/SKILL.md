---
name: paper-figure-layout-gates
description: >-
  Hard layout gates for paper-figure A-PPT: axis ticks, abl leaders, chart
  z-order/markers, Fig08 step line, and axis_arrows_outward_pass (t53u/t32u).
---
# Layout gates（含 t53u / t32u 轴朝外）

Load with [quality-merge](sand-workflow:paper-figure-quality-merge)。轴尖金标：`gold_bars/axis_arrows_outward/`。

## Gates
1. `axis_ticks_pass`
2. `abl_leader_pass`
3. Fig10 band / vrefs / markers
4. `mech_step_line_pass`（Fig08）
5. **`axis_arrows_outward_pass`（t53u · t32u 再强调）**
   - Y 顶 **朝上**；X 右 **朝右**（离开绘图区）
   - **禁** flip 导致 tip 朝原点/朝里（Fig02 panel c 朝里 = FAIL）
   - 优先 filled **poly tip**（`ax_y_head` / `ax_x_head`）
   - JSON 必须含 `axis_arrows_outward_pass` + `axis_tip_method`

有坐标轴的图缺本项 = FAIL。箭头方向/压字/大小校审见 [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。
