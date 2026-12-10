---
name: paper-figure-illustrator-layer-trace
description: >-
  Use when higher-end paper-figure UI needs Illustrator-style layer tracing
  mapped to pure-vector A-PPT. Includes owner A2D gold motifs (t24u/t27u).
---
# Illustrator-style layer trace → pure-vector A-PPT

Sources (study, then apply in PPT — box may lack Adobe Illustrator):
- Skills: [icebird1998/scientific-illustrator](https://github.com/icebird1998/scientific-illustrator)
- MCP: [ie3jp/illustrator-mcp-server](https://github.com/ie3jp/illustrator-mcp-server)

Load with [botdraw](sand-workflow:botdraw). Prefer pure vector; no ORIG screenshot embeds unless re-allowed.

## Layer grammar
| Illustrator | A-PPT |
|---|---|
| Named layers | Semantic names + `diag/<fig>_layers.json` back→front |
| z-order | background → panel → icons → connectors → text/OMML |
| group | One icon = many shapes (motif) |
| paths + gradients | Freeform + soft fills; ban emoji/MDI |

## Construction order
1. Designer: reconstruction_spec before draw
2. Drawer: region-by-region, back→front; icons ≥3–6 layered paths
3. Reviewer: gates + icon SBS vs gold_bar/ORIG
4. Corrector: object-level only

## Premium UI checklist
Pastel equal cards; multi-path icons; ORIG font feel; equal connector spacing.

## Hard bans
Flat clip-art; whole-panel raster; draw without spec; inventing chart numbers.

## Owner A2D gold motifs (t24u / t27u)
- 金标：`gold_bars/owner_a2d_t24u/`；配方：`meta/motif_recipes.json`；学习：`meta/LEARNINGS.md`；技能：[a2d-gold-refine](sand-workflow:paper-figure-a2d-gold-refine)。
- 图层顺序（后→前）：背景场景 → 面板框 → 分区卡 → 内层小卡 → icon 多层 → 连线+箭头 → 文字/OMML。
- icon：精致 ≥3 层 / ≥6 部件；金标车 18 部件可复用。
- 箭头：金标外观是小三角头，**实现必须**原生 `a:ln`+`headEnd`/`tailEnd`（t19u），禁三角拼线。
- **质量第一**（t27u）：高效准确；<1h 是能力参考非截止。
