# 提议补丁 → paper-figure-illustrator-layer-trace（Daniel t24u/t27u）

在 SKILL.md 末尾追加：

## Owner A2D gold motifs (t24u)
- 金标：`gold_bars/owner_a2d_t24u/`；配方：`meta/motif_recipes.json`；学习：`meta/LEARNINGS.md`。
- reconstruction_spec 的图层顺序（后→前）：背景场景（道路/树/楼群）→ 面板框 → 分区卡 → 内层小卡 → icon 多层部件 → 连线+箭头 → 文字/OMML。
- icon 部件表：每个 icon 记录层数与部件数；精致门槛 ≥3 层 / ≥6 部件；车资产 = 18 部件（custGeom 8 + ellipse 4 + rect 4 + roundRect 2）。
- 箭头：金标箭头头是小填充三角（≈3–3.7 pt 藏青 2E4A6B），外观照金标，实现用原生 `a:ln headEnd/tailEnd`（t19u）。
- 质量第一（t27u）：高效且准确；<1h 是能力参考非截止；禁仪式化慢与粗糙赶工。
