---
name: paper-figure-layout-distribution
description: >-
  Use when paper-figure fonts look uneven within a type, graphics overlap (叠图),
  or layout spacing looks arbitrary: same-role type lock, shape/graphic
  clearance, ORIG gutters — Kevin t49u hard gate with
  tools/layout_type_shape_gate.py. t45u disharmony (stacked peers, oversized
  schematics, text on markers, cards over titles) is visual-layout-harmony.
---
# Paper figure layout distribution (Kevin t49u)

Companion to [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration), [paper-figure-text-layout-clearance](sand-workflow:paper-figure-text-layout-clearance), [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure), [paper-figure-quality-merge](sand-workflow:paper-figure-quality-merge).

## Why
OCR cleared 叠字, but Kevin still saw **uneven same-type sizes**, **叠图** (cards/icons/badges riding each other), and **arbitrary spacing**. Those are hard FAIL before PASS / Drive.

## Hard gate before PASS

```bash
FIG_ROOT=<figroot> python tools/ocr_font_overlap_gate.py A FigXX
FIG_ROOT=<figroot> python tools/layout_type_shape_gate.py A FigXX
```

Require both JSONs:
- `qa/<fig>_ocr_font_overlap.json` — `font_pass` ∧ `overlap_pass` (t48u)
- `qa/<fig>_layout_type_shape.json` — `type_uniform_pass` ∧ `shape_overlap_pass` ∧ `text_shape_clear_pass` (t49u)

Missing either = FAIL.

## 1. Same-type font lock (`type_uniform_pass`)
Within one **panel/region**, every text block that shares a **role** must use the **same** `font_px`:

Roles (examples): `title`, `section`, `body`, `caption`, `chip`, `badge`, `hero`, `axis`, `key_cell`, `footnote`.

Rules:
1. Designer writes `role` + `font_px_orig` on every `text_blocks[]` row in `diag/<fig>_measure_coords.json`.
2. Drawer uses **one** px per `(panel, role)` — never per-string eyeballing.
3. Gate: within group, `max/min ≤ 1.08` and absolute Δ ≤ 1pt; else FAIL with samples.
4. Fitting overflow: wrap / widen slot / **shrink the whole role group together** — ban shrinking one chip while siblings stay large.
5. Hero / OMML subscripts are separate roles; do not mix into `body`.

## 2. Graphic / shape clearance (`shape_overlap_pass` · 叠图)
Non-contained sibling shapes (cards, pills, icon wells, pics, badges) must **not** overlap:

- IoU ≥ 0.05 between siblings = FAIL (unless true parent contains child ≥85% area — text-in-card OK).
- Text riding a non-parent graphic: IoU ≥ 0.06 = FAIL (`text_shape_clear_pass`).
- Z-order still: fill → chrome → icons → arrows → text/OMML on top — but **geometry must not collide** even with z-order.
- Arrows/connectors excluded from 叠图 area test when tiny; shafts still need text clearance (t48u).

Fix order: move to ORIG measured slots → enlarge gutters → shrink decorative only if ORIG does → never hide overlap under opacity.

## 3. Layout distribution (合理布局)
1. **Big panels first**, then modules, then text — hierarchical measure.
2. Gutters / padding / column alignment copy **ORIG** measure table (1:1), not “looks balanced”.
3. Same-row siblings: equal visual weight and shared baseline when ORIG does.
4. Key/Results = measured grid (`key_grid_iou`); ban free-float badges across cells.
5. Crowded dual labels get **separate reserved slots** (mech vs Confidence, etc.).
6. If distribution drifts: rebuild coords from ORIG, do not nudge one box forever.

## Deliver
`qa/<fig>_layout_type_shape.json` + updated `diag/<fig>_measure_coords.json` with `role` on every text block.
Region freeze only when t48u OCR **and** t49u layout gates pass on that region/full slide.

## Quality sync — semantic overlap is a second ledger
Load [paper-figure-semantic-overlap-exceptions](sand-workflow:paper-figure-semantic-overlap-exceptions) when a source time window, trajectory, nest, or foreground label trips this gate.
Do not move data, a window, or a marker to make IoU pass. Keep `measured_pass: false` on the original report. Write `REVIEWED_SEMANTIC_EXCEPTION` only with `finding_id`, source evidence, object ids, and `geometry_unchanged: true`.

```bash
python3 tools/quality_sync.py review-semantic --report qa/<fig>_overlap_raw.json --exceptions qa/<fig>_semantic_exceptions.json
```

No object-level evidence means no page-wide waiver. A new clip or a new collision is still a real fix. The counterexample is a second finding that stays in `unexcepted_finding_ids`.

## t45u — harmony after this gate
`shape_overlap_pass` can be true while the plate is still disharmonious: Fourier scales stacked into a tower, Sparse FBG input sitting on dots, a Guardian NN larger than its ORIG box, a Validation card eating its title. Those fail [paper-figure-visual-layout-harmony](sand-workflow:paper-figure-visual-layout-harmony) (`text_marker_clearance_ok`, `module_gutter_ok`, `schematic_scale_ok`, `card_title_clearance_ok`, `visual_harmony_ok`). Do not collapse a gutter or reuse another figure's spacing to force optical weight. This skill's IoU tests stay in force.

## Daniel t49u is not this file
This file's t49u is Kevin's same-type font and shape-overlap gate (`type_uniform_pass`, `shape_overlap_pass`, `text_shape_clear_pass`). Daniel t49u — clean Recommended T-fork, Inverse Head polyline clearance, PPT layered heatmap blocks, Guardian NN and FBG input lower in the frame, tighter Validation bullets, Panel C RTD box, unstacked chassis arrows — lives in [paper-figure-nn-heatmap-layout](sand-workflow:paper-figure-nn-heatmap-layout). Do not retune `TYPE_RATIO_MAX` or the IoU thresholds here for that feedback.

## Anti-patterns
- Per-string font tweaks that break role uniformity
- Office overlap=OK while cards/icons still collide in preview
- Stacking badges to “save space” against ORIG gutters
- Claiming PASS on OCR alone after t49u
