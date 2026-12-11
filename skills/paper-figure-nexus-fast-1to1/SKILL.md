---
name: paper-figure-nexus-fast-1to1
description: >-
  NexusPredict fast 1:1 path after Fig. 1 v14 and Fig. 2 v7 acceptance.
  Measure once, one-pass back-to-front build, one full SBS; ≤10 min/figure
  without relaxing 1:1; data-provenance decision rule; parallel builders OK
  with serialized LibreOffice. Runtime still loads botdraw once.
---

# paper-figure-nexus-fast-1to1

下一台 Grok Bot **只加载 [botdraw](sand-workflow:botdraw) 一次**；本技能由 botdraw / quality-merge 指向，不要再逐条仪式重载 Catalog。

## 已接受的质量下限

| 金标 | 主人原话（摘要） | 路径 |
|------|------------------|------|
| Fig. 1 v14 | 「这套标准非常好，已经是非常可用了」 | `gold_bars/nexus_fig01_v14/` · `examples/nexus_fig01_v14/` · [paper-figure-nexus-fig01-v14](sand-workflow:paper-figure-nexus-fig01-v14) |
| Fig. 2 v7 | 「现在画的很好」 | `gold_bars/nexus_fig02_v7/` · `examples/nexus_fig02_v7/` |

后续图：**精致度接近 Fig. 2 v7，且不低于 Fig. 1 v14**。不要为了赶时间把 1:1、真 OMML、原生箭头、禁止复用坐标做成松的。

本技能**不削弱** botdraw 已锁定的 t12–t51 门禁；它把 NexusPredict 批次里验证过的「如何量 / 如何画 / 如何更快」写成可一次学会的操作合同。

---

## 整图合同（一张图从头到尾）

1. **收这一张 ORIG。** 幻灯片尺寸 = 原图像素。禁止拿上一张图的几何/坐标复用（可复用**方法**，不可复用**坐标**）。
2. **Runtime 一次。** `Skill botdraw` 一次。需要本技能细则时按指针读，不要把 quality-merge / hierarchical-measure / OMML / arrows 再各加载一遍当仪式。
3. **量一次 → 停。** 写成一张量测表（见下「如何量」），然后停止量测。禁止「量一层画一层再量一层」。
4. **按从后到前画一次。** 一个 builder 落笔（见「如何画」）。
5. **门禁批跑 + 一张完整 SBS。** 左 ORIG，右新图。不要只交局部裁切。
6. **主人点名才微修。** 未点名的面板不要动。未要求就不要开第二轮重量或微移循环。
7. **LibreOffice 渲染必须串行。** 多图可以并行**写** PPTX，但 `soffice` 转换必须走 `tools/soffice_locked.sh`（`flock`），禁止多个 soffice 抢同一用户配置。

---

## 如何量（量一次）

目标：一次量全，够画完；不是为了写长报告。

### 顺序

1. **大面板** — 各 panel 外框 bbox；整图宽高；panel 间距 gutter。
2. **小模块** — 分区卡、inset、色条、图例槽、图标井；父子包含关系。
3. **文字角色** — 按角色量**墨迹高度**（title / panel_title / body / tick / formula / footnote…）。同一 `(panel, role)` 一个 `font_px_orig`。`pt ≈ font_px_orig * 72/96`。
4. **箭头** — 每条边：起点、终点、弯折 waypoint、轴粗、箭头头大小、尾是否接入参照物；方向相对 ORIG。
5. **公式版式** — 行内斜杠（保持一行）还是上下分式（形状级 AlternateContent）。禁止凭「好看」改版式。
6. **轮廓锚点** — 车、云、色带、曲面边界：沿 ORIG 轮廓取少量锚点（拐点/极值），供后续贝塞尔穿过。
7. **叠放顺序** — 从后到前的 z 列表：背景 → 框 → 卡 → icon 层 → 连线箭头 → 文字/OMML。
8. **数据类面板** — 直方图柱高、缺柱、曲面朝向、轴标签朝向、色带宽度等，按像素记进表（见数据决策）。

### 量测表最低字段

写入 `diag/<fig>_measure.json`（或同等），至少含：

```text
slide[w,h]
panels[]: id, bbox, z
modules[]: parent, bbox, kind
text_roles[]: role, font_px_orig, sample_bbox, sample_string
edges[]: id, pts[], shaft_px, head_px, referent
formulas[]: id, layout=inline_slash|stacked_fraction, bbox
anchors[]: path_id, points[]   # 轮廓锚点
z_order[]: shape_ids back→front
data_notes[]: panel, what_measured_in_px
```

**量完停。** 禁止再开「全图 OCR 第二轮 / 逐层对比循环」除非主人点名某块。

### 设计不替代测量

临摹后可以把碎轮廓收成少量平滑三次贝塞尔，并分层做精致 UI——**但曲线必须穿过已量锚点**；布局比例、字号、箭头几何仍以量测为准。v9 曾「线顺了但形漂了」——禁止重演。

---

## 如何画（画一次）

### 硬禁止

- 整页贴 ORIG 截图；potrace / 抠图冒充矢量。
- 复用上一张图或上一版的坐标几何（forbid-reuse-1to1）。
- 假公式：Unicode 下标拼、普通文本拼符号、源码形如 `e^{a₀}`。
- 假箭头：直线 + 独立三角形。
- 同一串文字拆成每字/每行一个文本框。
- 扁平剪贴画 icon（对照 gold：≥3 层、≥6 部件的分层）。

### 从后到前落笔

1. 背景场景 / 地面 / 大色块  
2. 面板外框与分区卡  
3. 内层小卡、井、inset  
4. 分层 icon / 硬件 / 车体（贝塞尔过锚点）  
5. 图表几何（柱、线、曲面、Sankey 色带……）  
6. 原生 PPT 箭头（`cxnSp` + `headEnd`，尖尾接入）  
7. 文字整块框 + 真 OMML  

一个 builder 脚本按此顺序生成，避免画完再整页挪。

### 公式

- 真 OMML（`m:oMath`，Cambria Math）。
- 行内斜杠保持一行。
- 上下分式：形状级 `mc:AlternateContent`（Choice=OMML，Fallback=定位好的分子/细分数线/分母）。禁止段落 `a:br` + 框线字符假分数线。
- 细节见 [paper-figure-nexus-fig01-v14](sand-workflow:paper-figure-nexus-fig01-v14) 与 [paper-figure-full-omml](sand-workflow:paper-figure-full-omml)。

### 三维 inset

- Matplotlib 透明背景矢量 SVG，嵌入 `ppt/media/`。
- 曲面优先单路径 + 连续 `linearGradient`，避免多色带接缝。
- 等高线/轴线保留矢量描边；底轴过刻度点。
- 竖轴标题：若 `vert="vert270"` 在 LO 仍横排，用 `xfrm rot="-5400000"`（−90°）。

### Sankey / 色带

- 带宽跟 ORIG（见 `gold_bars/nexus_craft_fixes/fig03_ribbon_width_sbs.png`）。禁止收成蛛丝细线。

### 箭头与文字

- 轴粗、头大小、长度跨 ORIG 空隙；弯折 waypoint 对齐。
- 同角色一字号；同一叙事系列一个文本框。

---

## 如何更快（≤10 分钟 / 图）

历史：早期约 **3–5 分钟/图**；反复重量可拖到 **≥30 分钟**——主人明确太慢。加速后目标：**每张剩余图 ≤10 分钟**，质量仍接近 Fig. 2 v7。

### 时间盒（建议）

| 阶段 | 预算 | 做什么 |
|------|------|--------|
| 量 | ≤3 min | 大→小，填一张表，停 |
| 画 | ≤5 min | 一个 builder，从后到前一次落盘 |
| 检 | ≤2 min | 批 gates + 导出一张完整 SBS |

超时还在「再量一轮 / 微移一轮」→ **停**，交当前完整 SBS，等主人点名。

### 加速做法（允许）

- Runtime 只加载 botdraw 一次；不仪式重载。  
- 量一次 → 画一次 → 一张完整 SBS。  
- 主人说某侧已对齐 → 冻结，不重画。  
- **多图并行写 PPTX** 可以（加速批次）；但每张仍必须临摹**自己的** ORIG，禁止拷坐标。  
- **LibreOffice 必须串行**：`tools/soffice_locked.sh <profile> --headless …`（内部 `flock`）。  
- 同失败类最多 2 次全量 rebuild，然后干净重画；禁止无效微移（throughput）。

### 加速禁止（仍算犯规）

- 为赶时省略真 OMML / 原生箭头 / 分层 icon。  
- 复用他图几何。  
- 只交局部裁切、不交完整左右对比。  
- 未点名就改数据或「美化」曲线。

### 与旧优先级条文的关系

botdraw / quality-merge 里 Daniel t49u「质量第一、速度第二」**仍然有效**：快不得牺牲 1:1。本技能只把主人在 Fig. 2 v7 接受后下达的 **≤10 分钟操作节拍**写清；不把门禁改成可选项。

---

## 数据来源决策（t51u–t55u 批次提炼）

画图前给每个数据系列打标签：`paper_or_source` / `near_source` / `not_original` / `silhouette_fit`。

| 情况 | 动作 |
|------|------|
| 数据来自论文/源数据，或已接近源数据 | **禁止改数据**去「更好看」或过门禁 |
| 数据**不是**原始数据，且与 ORIG 像素不一致 | **改到与 ORIG 一致**（几何/柱高/朝向/缺柱） |
| 仅轮廓近似拟合、主人未点名、且已接近 | **可先留下**；记录 `silhouette_fit`，等点名再动 |

### 已验证例子（规则，不是日记）

- **Fig. 6d 三维曲面**：曾非原文朝向/形态 → 按 ORIG 改 elev/azim、轴标签、贴地前沿与后侧峰谷。  
- **Fig. 4 在 ρ=200 的截断尖峰**：直方代码抹掉 → 按 ORIG 像素高度恢复竖线与旁侧灰柱，且不得冲出直方图框。  
- **Fig. 10c 缺小柱**：按 ORIG 补小深蓝柱与独立小灰柱；为放下元素可扩地面网格，但参照仍是 ORIG。  
- **Fig. 12c 轮廓拟合**：接近且未点名 → 未改。

完整门禁叙述见更新后的 [paper-figure-data-provenance](sand-workflow:paper-figure-data-provenance)。

---

## 交付

每张图最低交付：

1. `out_A/<FigID>_vN.pptx`（纯矢量可编辑）  
2. `qa/<FigID>_vN_full_sbs.png`（**完整**全图，左 ORIG，右新图）  
3. `diag/<FigID>_measure.json`（或同等量测表）

主人确认前的上传策略：听主人当下指示；默认未确认不批量上传。批次加速且主人要求「改完上传」时，按点名版本上传。

---

## 自检清单（交 SBS 前 30 秒）

- [ ] 只临摹了本张 ORIG，没有贴旧图坐标  
- [ ] 量测表只有一版，没有重量循环  
- [ ] 真 OMML；原生箭头；同角色字号；整串一个文本框  
- [ ] 3D 为 Matplotlib 透明 SVG（若有）  
- [ ] 数据系列标签已判定；非原始且偏离 ORIG 的已改回  
- [ ] 一张完整左右对比，不是只有 crop  
- [ ] 若并行多图，soffice 走了 `soffice_locked.sh`
