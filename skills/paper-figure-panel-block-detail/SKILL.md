---
name: paper-figure-panel-block-detail
description: >-
  Use when paper-figure panel/section blocks look empty vs ORIG (Daniel t34u):
  each distinct section must carry its own internal module detail (chips,
  captions, nested Inside boxes), not a flat placeholder. Locked into botdraw.
---
# paper-figure-panel-block-detail（Daniel t34u）

**失败类：** 大框/分支看起来「有了」，但相对 ORIG **缺内部细节**——不同板块应用不同细节贴齐，不能只画空壳或一套糊弄所有分支。

## 硬合同
1. **按板块清单。** `diag/<fig>_block_detail.json`：每个 section/branch（如 Thermal RWKV、Strain RWKV、FiLM、heads）列出 ORIG 内部模块：名称、颜色角色、嵌套「Inside」框、下方短说明文案。
2. **分板块贴细节。** Thermal 与 Strain 等对称分支各自完整绘制（DDTS / Time-Mix / State Update / Channel-Mix + Inside 行 + 说明），禁止只精画一支、另一支留空或简化。
3. **对照 ORIG 密度。** SBS 局部放大：模块数、标签、色块层次应与 ORIG 同级；空灰块 / 单色大卡盖住细节 = FAIL。
4. **与金标层数。** 配合 [a2d-gold-refine](sand-workflow:paper-figure-a2d-gold-refine) / [illustrator-layer-trace](sand-workflow:paper-figure-illustrator-layer-trace)：icon≥3 层；卡片嵌套完整。
5. **不牺牲箭头。** 细节补齐后仍跑 [arrow-proofread](sand-workflow:paper-figure-arrow-proofread)。

## 门禁
`qa/<fig>_block_detail_gate.json`：`sections_audited`, `missing_modules[]`, `pass`。缺模块 ID → FAIL。

## 反馈
`user_feedback_*/t34u_block_detail_arrow_len/` → 本技能 + botdraw。
