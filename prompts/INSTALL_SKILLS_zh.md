# 配置提示词：安装 BotDraw2 全套技能

把下面整段复制给新的 Grok Bot。

```
请安装论文插图技能包 BotDraw2，仓库：https://github.com/PolyUDavid/BotDraw2.git

安装步骤：
1. 克隆 https://github.com/PolyUDavid/BotDraw2.git 。
2. 把仓库 skills/ 下的每一个技能目录完整拷进本机技能库（Grok Bot 的 workflows/，或项目的 .cursor/skills/）。不要只装 botdraw。仓库里的技能都要装上，包括：
   - paper-figure-nexus-fast-1to1（量/画/更快 主操作合同）
   - paper-figure-nexus-fig01-v14
   - paper-figure-scientific-layout-theory
   以及其余 paper-figure-* / a-ppt / botdraw 等。
3. 保留仓库的 tools/、gold_bars/、fixtures/、docs/、examples/。
   - gold_bars/nexus_fig01_v14/ 与 gold_bars/nexus_fig02_v7/ 是质量金标，不要删。
   - tools/soffice_locked.sh 用于串行 LibreOffice，多图并行写 PPTX 时必须用它。
4. 主入口只有 botdraw。internaldraw 和 internaldraw-2 只是旧别名，运行时不要当入口。
5. 安装后做一次自检：
   python3 tools/onboard_selftest.py
   qa/onboard_selftest.json 必须是 ready:true。没有这个文件，不要宣称安装完成，也不要开始画用户的图。
6. 向我报告：装了哪些技能（列出目录名）、自检是否 ready:true、金标 nexus_fig01_v14 与 nexus_fig02_v7 是否在、soffice_locked.sh 是否在。

装好之后，画图用「画图提示词」prompts/DRAW_FAST_1TO1_zh.md（目标：Fig. 2 v7 质量、≤10 分钟、量一次画一次）。Fig. 1 专精细则仍见 DRAW_FIG01_V14_zh.md。
```
