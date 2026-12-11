# BotDraw2

这是 BotDraw 技能的第二仓库，作为新的技能包。

来源：
- BotDraw 分支 `cursor/t50u-t51u-layout-callouts-6244`（含 main 到 t49u，以及 t50u/t51u 的 scientific layout theory）
- `skills/paper-figure-nexus-fig01-v14`：NexusPredict Fig. 1 v14 精致度与量一次画一次
- `skills/paper-figure-nexus-fast-1to1`：**如何量 / 如何画 / 如何更快（≤10 分钟）**，金标对齐 Fig. 2 v7 + Fig. 1 v14；含数据决策、并行写 PPTX、`soffice_locked.sh`
- 金标 `gold_bars/nexus_fig01_v14/`、`gold_bars/nexus_fig02_v7/`
- 样例 `examples/nexus_fig01_v14/`、`examples/nexus_fig02_v7/`
- 工艺对照 `gold_bars/nexus_craft_fixes/`（如 Sankey 色带宽度）

提示词：
- `prompts/INSTALL_SKILLS_zh.md` 配置 / 安装
- `prompts/DRAW_FAST_1TO1_zh.md` 画图（推荐，快路径）
- `prompts/DRAW_FIG01_V14_zh.md` Fig. 1 v14 专精

主入口：`skills/botdraw`（Runtime 只加载一次；由它指向 fast-1to1 / quality-merge 等）。
