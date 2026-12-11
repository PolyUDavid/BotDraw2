---
name: paper-figure-nexus-fig01-v14
description: >-
  NexusPredict Fig. 1 v14 quality bar and the fast path that reached it.
  Use when installing BotDraw2 or redrawing a paper figure to the Fig. 1 v14
  refinement: measure once, draw once, fix only the panel the owner named,
  real OMML with shape-level AlternateContent, Matplotlib transparent vector
  3D embedded in the PPTX, and one full-figure side-by-side (left ORIG, right
  the new drawing). Runtime still loads botdraw once.
---

# paper-figure-nexus-fig01-v14

主人 2026-12-11 确认：Fig. 1 v14 这套标准非常好，已经非常可用。后续画图以这一版的精致度和质量为下限。金标对照：

- `gold_bars/nexus_fig01_v14/orig.png`
- `gold_bars/nexus_fig01_v14/full_sbs_left_orig_right_v14.png`（左 ORIG，右 v14）
- `examples/nexus_fig01_v14/fig01_v14.pptx`
- `examples/nexus_fig01_v14/panel_b_3d_grad.svg`

本技能不放宽 botdraw 已锁定的 1:1、真 OMML、原生箭头、同角色字号、禁止复用。它补上 v14 实际做成的做法，以及速度约束：以前 3–5 分钟一张，反复重量会拖到半小时以上。禁止再开一轮轮重量循环。

Runtime 仍只加载 [botdraw](sand-workflow:botdraw) 一次。

## 整套运作顺序

1. **收源。** 正文、SI、实验记录。抽出这一张 ORIG。幻灯片尺寸等于原图像素。
2. **自检。** 新环境先跑 `tools/onboard_selftest.py`。`qa/onboard_selftest.json` 的 `ready:true` 之后才画用户图。
3. **入口一次。** 只加载 `botdraw`。其余工艺技能由它指向，不逐条仪式重载。
4. **串行。** 一次一张。当前图主人确认之前，不开始下一张。
5. **量一次。** 大面板，再小模块。记下文字角色的墨迹高度、箭头的尖和尾与弯折、公式是行内斜杠还是上下分式、从后到前的叠放顺序。写成一张量测表后停止量。
6. **定叠放，再画一次。** 从后到前：背景场景 → 面板框 → 分区卡 → 内层小卡 → 多层 icon → 连线加原生 PPT 箭头 → 文字和 OMML。一个 builder 按这个顺序落笔。
7. **只改被点名的面板。** 主人说某一侧已经对齐，就不要动它。v14 只改了 B 的公式和三维，A、C、D 保持不动。
8. **一张完整对比。** 每次重绘结束后，给主人一张完整全图对比：左 ORIG，右新图。不要只给局部裁切。
9. **确认后再下一张，再上传（默认）。** 主人没确认，不上传云盘。若主人已接受金标并要求加速批次，改走 [paper-figure-nexus-fast-1to1](sand-workflow:paper-figure-nexus-fast-1to1)：仍禁止复用坐标，但可并行写多张；上传听主人当下指示。

## v14 做成的工艺

### 公式

- 必须是可编辑的真 OMML（`m:oMath`，Cambria Math）。禁止用下划线或 Unicode 下标冒充。
- ORIG 写成行内斜杠的，就保持一行，例如 `A = 8800 D w(W)/R ms`。不要拆成上下分式，也不要竖排单字母。
- ORIG 是上下分式的，PowerPoint 读 Choice 里的 OMML；LibreOffice 预览读 Fallback。用**形状级** `mc:AlternateContent`：Choice `Requires="a14"` 放 OMML，旁边的 Fallback 用定位好的前缀、分子、一条细分数线、分母。
- 禁止在段落 Fallback 里用 `a:br` 加框线字符 `────────` 当分数线。那会把分式画坏。
- 不要拆掉 AlternateContent。lxml 写回时不要插入非法的 `xmlns:ns0`。
- 同一串文字用一个文本框。

### 三维

- 用 Matplotlib 画透明背景的矢量 SVG，再作为图片嵌进 PPTX（`ppt/media/*.svg`，关系类型 image）。
- 不要把 ORIG 截图贴进去，也不要用 potrace 抠图冒充矢量。
- 曲面用**一个**菱形加一条 `linearGradient`，不要用几十条色带拼，色带会出接缝。
- 等高线和坐标轴线保留为矢量描边，叠在渐变上面。
- 坐标底线要穿过刻度点，并和地面网格相交。
- 竖排轴标题如果 `vert="vert270"` 在 LibreOffice 里仍是横的，改用形状旋转 `xfrm rot="-5400000"`（−90°）。

### 箭头、字号、细节

- 箭头用原生 PPT 连接符（`cxnSp` + `headEnd`），尖和尾都接到对应元素。不要用一条线加一个三角形拼。粗细和箭头大小按 ORIG 比例。
- 字号从 ORIG 该角色的墨迹高度量，`pt = font_px_orig * 72/96`。同一角色一个字号。
- 临摹位置大致对了还不够，要按设计把层次、留白和卡片收干净。金标后视车不要贴到这张图的侧视轿车上。描这一张 ORIG。
- icon 至少 3 层、至少 6 个部件，对照 gold bar 的分层，不要扁平剪贴画。

## 速度

- 「量一次画」= 量一次，画一次。不是多张图并行，也不是量完再量。
- 主人说太慢、不要再分析时，停止重量，直接出下一版，并附一张完整对比。
- 已对齐的面板不要重画。

## 交付

- 一个可编辑 `out_A/<FigID>.pptx`
- 一张完整对比图，左 ORIG，右新图
- 不把未确认的图传到云盘

## 与 fast-1to1 的关系
Fig. 1 v14 仍是精致度金标之一。Fig. 2 v7 接受后，批次操作（≤10 分钟、并行写 PPTX、soffice flock、数据决策）收口到 [paper-figure-nexus-fast-1to1](sand-workflow:paper-figure-nexus-fast-1to1) 与 `gold_bars/nexus_fig02_v7/`。本技能保留 Fig. 1 专有 OMML/三维细则；不要为了赶时跳过这些细则。
