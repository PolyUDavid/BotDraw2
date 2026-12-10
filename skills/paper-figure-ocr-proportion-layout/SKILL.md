---
name: paper-figure-ocr-proportion-layout
description: >-
  Use when paper-figure fonts look wrongly proportioned, layout positions drift
  from ORIG, or the owner asks for OCR-driven font-size ratios and layout that
  match ORIG (or a clearer layout than a cramped ORIG). Companion to
  type-calibration and hierarchical-measure (Daniel t13u).
---
# OCR-driven font proportion + layout position (Daniel t13u)

**Goal:** Every drawable text role and every major module sits at **ORIG-matched proportions and positions** measured by OCR (+ manual ink for Greek/OMML). When ORIG itself is cramped or piled, keep the same topology and content, but **improve gutters/alignment** so the redraw is at least as clear as ORIG — never looser in a way that breaks 1:1 panel mapping.

Load with [paper-figure-quality-merge](sand-workflow:paper-figure-quality-merge), [paper-figure-type-calibration](sand-workflow:paper-figure-type-calibration), [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure), [paper-figure-layout-distribution](sand-workflow:paper-figure-layout-distribution), [paper-figure-spatial-ocr-pairing](sand-workflow:paper-figure-spatial-ocr-pairing), [paper-figure-mso-pptx-fidelity](sand-workflow:paper-figure-mso-pptx-fidelity).

## Hard rule
1. **Font sizes** = ORIG role ratios from OCR ink heights (not eyeballing, not late global scale).
2. **Layout positions** = ORIG panel/module/text centroids and gutters from OCR boxes (1 px = 1 PPT).
3. **Better-than-ORIG layout** is allowed only to fix measured defects (叠字、骑边、数字折行、侧注漂在主干上)：widen gutters / align columns / dedicated note column — **same content, same reading order, same panel bounds**.

## Pipeline (before Drawer)
### 1. OCR ORIG
```bash
FIG_ROOT=<figroot> python tools/qa_ocr2.py ORIG FigXX
# or RapidOCR export into diag/<fig>_orig_ocr.json with boxes + text + h_px
```
Collect every line: `text`, `bbox (x,y,w,h)`, `h_px`.

### 2. Role tagging + proportion table
Tag each line `role` ∈ `title|section|body|caption|chip|badge|hero|axis|tick|point_label|footnote|note_col|…`.
Build `diag/<fig>_ocr_proportion.json`:
```json
{
  "roles": {
    "title": {"h_med": 42, "n": 3},
    "body": {"h_med": 22, "n": 40},
    "chip": {"h_med": 16, "n": 12},
    "axis": {"h_med": 18, "n": 8},
    "point_label": {"h_med": 14, "n": 7}
  },
  "ratios_vs_body": {
    "title": 1.91,
    "chip": 0.73,
    "axis": 0.82,
    "point_label": 0.64
  },
  "slide_px": [W, H]
}
```
Redraw fonts for each `(panel, role)` = that role’s `h_med` (or zone-adjusted ×1.00–1.08 if owner asks slightly larger — **whole role group together**).

### 3. Layout position map
From OCR boxes write `diag/<fig>_ocr_layout.json`:
- `panels[]`: outer chrome bbox
- `modules[]`: Dual branches, heads, chart, footer, note columns
- `text_blocks[]`: role, bbox, centroid, parent module
Gutters = gaps between sibling module AABBs on ORIG.

### 4. Place then gate
Place shapes at measured coords. Same `(panel, role)` → identical `font_px`.
```bash
FIG_ROOT=<figroot> python tools/ocr_font_overlap_gate.py A FigXX
FIG_ROOT=<figroot> python tools/layout_type_shape_gate.py A FigXX
```
Require:
- `font_pass` with **h_med in band vs ORIG** (default 0.92–1.16; prefer ~1.00–1.08)
- `type_uniform_pass` (same-role max/min ≤ 1.08)
- `n_overlap = 0`, `text_in_box_pass`
- Layout: panel IoU vs ORIG ≥ 0.85; module centroids within ~3% slide diagonal of ORIG unless a documented better-gutter exception

### 5. Better-than-ORIG exception (optional)
If ORIG OCR shows text–text IoU > 0 or note ink over Dual:
- Keep panel outer frame.
- Move note block into a **dedicated column** with gutter ≥ 0.3× body font.
- Record in `diag/<fig>_layout_improve.json`: `{reason, orig_bbox, new_bbox}`.
Do **not** invent new labels or drop content.

## Chart / axis special
- Tick and point-label heights from OCR role medians.
- Point labels **one line** (no digit split).
- Y-tick strings must not overlap; spacing from ORIG tick OCR boxes.

## Deliver artifacts (required before PASS claim)
- `diag/<fig>_ocr_proportion.json`
- `diag/<fig>_ocr_layout.json`
- `qa/<fig>_ocr_font_overlap.json` + `qa/<fig>_layout_type_shape.json`
- Optional `diag/<fig>_layout_improve.json` when gutters beat ORIG

## FAIL classes
- Role fonts not from OCR table (eyeball only)
- Global `FIG_TYPE_SCALE` as the only fix
- Layout drift: modules slid without measure file
- “Better layout” that changes topology or drops ORIG text
- Gate green but SBS shows wrong relative sizes (title ≈ body, chips >> body)

## STOP_SAME_CLASS
Three repeats of wrong proportion / drifted layout under this skill version → stop, archive crops, update this skill / gold_bar, clean redraw.
