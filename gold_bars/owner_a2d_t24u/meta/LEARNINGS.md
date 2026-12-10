# 主人 A 方案 2D 金标 · 学习笔记（Daniel t24u / t25u / t27u）

来源：`pptx/` 13 份主人金标 PPT（att_13 CoPEM/CoDAIC 仿真框图、att_6 Figure C1 架构、att_9 Figure D2 对照图、att_2 几何/图表、att_4 Figure A2 定位图最密）。
数据：`motif_recipes.json`（卡片网格 / icon 部件 / 调色 / 描边角色 / 连线模式）、`fbg_ref_crops.json`。

## 优先级（t27u）
- **质量第一，高效且准确。** 不到 1 小时画完多张图是当时的能力参考，**不是硬截止**。
- 两头都禁：把技能目录当运行时仪式反复加载；为赶时间交出粗糙图。
- Runtime 只加载一次 botdraw：量一次（含边清单 + A2D motif）→ 一次 builder → 批门禁 → SBS。

## “精致”的可操作定义 / What “refined” means, operationally
1. **多层矢量图标**：一个精致 icon ≥3 层（底色、中层细节、高光/描边），≥6 个基本部件。金标车（后视）固定 18 部件 = custGeom 8 + ellipse 4 + rect 4 + roundRect 2，同一资产复用/缩放。扁平单色符号、灰块、emoji = FAIL。
   *Refined icon ≥3 layers / ≥6 primitives; gold rear-view car = 18 parts, reused.*
2. **马卡龙圆角卡片体系**：所有卡片 roundRect，圆角约 4–6 pt（6 in 画布），描边 0.34–0.51 pt 同色系加深色，**无阴影**；填充为很浅的分区色或上浅下略深的两段渐变。
   *Pastel roundRect cards, tinted thin border, no shadows.*
3. **三层嵌套**：面板框 → 分区卡 → 内层小卡 → icon+短标签。每个小卡都有自己的 icon 和短标签，不是大框灌字。
4. **分区胶囊标题**：卡片顶边居中的饱和色圆角胶囊（INPUTS / TRUST / LEARN / CERTIFY / BOUND / ACTUATE），白字加粗——一眼读出流水线阶段。
5. **同级一致**：同一行/列的兄弟卡等高、等宽、同圆角、同描边、等间距。
6. **配色角色**：浅色只做底；饱和色只用于分区胶囊、柱条、关键数字/警示（红 D8473F）。大面积饱和填充 = 不精致。
7. **描边分角色**：卡边 0.34–0.51 pt · icon 轮廓 0.21–0.42 pt · 流程连线 0.5–0.75 pt 藏青 2E4A6B · 坐标轴 ~1–1.4 pt。大画布（att_2 15.5 in）按比例放大。
8. **连线完整且清楚**：竖向堆叠短下箭头；兄弟卡落到公共横总线再一个箭头下去（bus-merge）；列间 L/Z 折线；底部 icon→箭头→icon 流水线；天线同心弧表示无线链路。**每条 ORIG 边都在清单里并画出来**（t23u）。
9. **箭头实现**：金标文件里**没有** `a:ln headEnd/tailEnd`，箭头头是线端的小填充三角 custGeom（约 3–3.7 pt，藏青）。学它的**外观**（大小、颜色），实现仍按 t19u 用 PPT 原生连接线 + headEnd/tailEnd；不要复制“三角拼线”做法。
   *Match the gold arrow look; implement with native PPT connectors.*
10. **图表精致度**（att_9 / att_2）：柱条平涂、数值标签同字号加粗；象形行（条件标签 + 3 辆小车，故障车染红 + 横条 + 百分比列）；关键条件行用橙色圆角描边圈出；时间轴泳道带小 icon + 虚线事件线；公式放在一列浅色圆角 chip 里（真 OMML）。
11. **背景场景**：道路灰渐变 + 白色虚线车道 + 树（树干 7A6250 + 2–3 个重叠树冠，3–4 种绿色）+ 淡蓝灰楼群，低对比，不抢主体。
12. **字体角色**：Arial + Cambria Math；标题加粗，斜体只给变量；按角色比例定字号，不整页缩放。
13. **真实照片位**：att_2/att_9 内嵌位图（照片/道路插画）。FBG A-PPT 中真实照片位**留空**给 Daniel 贴；插画类场景尽量矢量重建。

## FBG 对照面板 / FBG reference panels
`fbg_ref_crops/`：fig01_C、fig05_A、fig06_C、fig02_A2、fig03_B1（各有 ORIG 与 prev/A 两版）。
- fig02_A2、fig03_B1 为**尽力判断**：FBG 图中没有字面 “A2/B1” 标签，取 panel (a) SHARED BACKBONE 与 panel (b) IN-DOMAIN BENCHMARK。
- 另一解读：“Fig02 A2” = 主人金标 att_4 **Figure A2**（定位图），已另存 `gold_att4_Figure_A2_positioning.png`。
- 已知 prev/A 退化：Fig01 C 仪器与照片位空/简化；Fig05 A 第 2、4 步 icon（神经网、闭环曲线）糊；Fig02 A 出现乱码小字——这些都要按金标层数补回。
