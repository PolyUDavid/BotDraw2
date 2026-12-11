# 画图提示词：按 Fig. 2 v7 / Fig. 1 v14 快路径 1:1 重绘

把下面整段复制给已经装好 BotDraw2 的 Grok Bot。

```
按 BotDraw2 全套技能，把我给的原图 1:1 重绘成可编辑的纯矢量 A-PPT。
质量下限：接近 NexusPredict Fig. 2 v7（「现在画的很好」），且不低于 Fig. 1 v14。
金标：
- gold_bars/nexus_fig02_v7/full_sbs_left_orig_right_v7.png
- examples/nexus_fig02_v7/fig02_v7.pptx
- gold_bars/nexus_fig01_v14/（精致度参照）

入口只加载 botdraw 一次。遵守 skills/paper-figure-nexus-fast-1to1（如何量 / 如何画 / 如何更快）。

顺序（目标 ≤10 分钟一张）：
1. 只用这一张 ORIG。可复用方法，禁止复用上一张图的坐标几何。
2. 量一次（≤3 分钟）：大面板 → 小模块 → 文字角色墨迹高度 → 箭头尖/尾/弯折/粗细 → 公式行内或分式 → 轮廓锚点 → 从后到前叠放 → 数据类像素备注。写成 diag/<图号>_measure.json 后停止量。不要重量循环。
3. 画一次（≤5 分钟）：从后到前一个 builder——背景 → 面板框 → 分区卡 → 内层 → 分层 icon（贝塞尔必须过锚点）→ 图表 → 原生 PPT 箭头 → 文字与真 OMML。
4. 检一次（≤2 分钟）：批门禁 + 一张完整全图对比（左 ORIG，右新图）。不要只给裁切。
5. 我点名哪一块就只改哪一块。未点名不要微修循环。
6. 多图可以并行写 PPTX，但 LibreOffice 必须用 tools/soffice_locked.sh 串行。

必须做到：
- 纯矢量可编辑 PPT。禁止整页 ORIG 截图，禁止 potrace/抠图冒充矢量。
- 真 OMML。行内斜杠保持一行；上下分式用形状级 AlternateContent。禁止源码形如 e^{a₀}，禁止普通文本拼公式。
- 原生 PPT 箭头（cxnSp+headEnd），不要线+三角形。粗细与头大小按 ORIG。
- 同一串文字一个文本框；同角色一个字号（由墨迹高度换算）。
- 三维：Matplotlib 透明矢量 SVG 嵌入；单渐变优先；竖轴标题必要时用形状旋转 −90°。
- Sankey/色带宽度跟 ORIG，禁止细成蛛丝（见 gold_bars/nexus_craft_fixes/）。
- 数据决策：来自/接近论文源数据的不要改；不是原始数据且与 ORIG 不符的改到 ORIG；仅轮廓近似且我未点名的可先留。

本次输入：
- 原图：<路径或附件>
- 图号：<FigXX>
- 只要 A

回复用中文。先给完整对比图和 pptx。
```
