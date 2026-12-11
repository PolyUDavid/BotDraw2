---
name: paper-figure-throughput
description: >-
  Efficient accurate redraw: measure-once → one-pass build → gates → SBS.
  Quality first (t27u); ban skill-ritual and sloppy shortcuts. Historical <1h
  batches are a capability hint, not a hard deadline.
---
# paper-figure-throughput（t22u · t25–t27u）

## 优先级（Daniel t27u · Daniel t49u）
**质量好 + 高效准确** 第一。时间参考（金标曾一批约 1 小时）只说明「可以又快又好」，**不是死 deadline**；禁止为赶时随便搞。
**Daniel t49u：** Fig03 起大约 60 张图，质量第一、认真 1:1，速度第二。不得为了赶完这一批把 1:1 做松。细则在 [botdraw](sand-workflow:botdraw)。本文件的 measure-once 流程不改。Runtime 仍只加载 botdraw 一次。

## 硬合同
1. Runtime **只 Skill 一次** [botdraw](sand-workflow:botdraw)。禁 Catalog 仪式。
2. Measure-once → Build-once → Gate → SBS。同失败类最多 2 次全量 rebuild → `STOP_SAME_CLASS` 干净重画（禁无效微移）。
3. **准确：** 边完整、字不叠、原生箭头、2D motif 达金标层数；门禁 + parent 目视。
4. **高效：** 一次量测一次落盘；批跑 gates；不重复全图 OCR/Skill。
5. 单图空转（大量 tool calls 无 SBS/无质量进展）→ 停，整图重画，不「磨洋工」。

历史吞吐（多图/时、<1h 一批）= 能力上限参考，**质量不达标不得用速度当借口交差**。

## NexusPredict 节拍（主人 2026-12-11）
Fig. 2 v7 接受后：剩余图目标 **≤10 分钟/张**，质量接近 v7。
落地：[paper-figure-nexus-fast-1to1](sand-workflow:paper-figure-nexus-fast-1to1)。
允许并行写多张 PPTX；LibreOffice 必须 `tools/soffice_locked.sh` 串行。
禁止用速度当借口省略 OMML / 原生箭头 / 完整 SBS / 本图 ORIG 临摹。
