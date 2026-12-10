---
name: paper-figure-mso-pptx-fidelity
description: >-
  Use when paper-figure A-PPT must open correctly in Microsoft PowerPoint (not
  only LibreOffice): stacked/overlapping text, squashed proportions, clipped
  panels, OMML Choice/Fallback that Office breaks, digit-split chart labels, or
  owner reports MS Office display FAIL (Daniel t12u Fig02).
---
# Paper figure Microsoft PowerPoint fidelity (Daniel t12u)

**Trigger:** Owner opens A-PPT in **MS PowerPoint / Office** and sees piled text, wrong proportions, clipped content, broken math, or digit-split labels — even when LibreOffice preview / OCR gates look PASS.

Load with [paper-figure-quality-merge](sand-workflow:paper-figure-quality-merge), [paper-figure-text-layout-clearance](sand-workflow:paper-figure-text-layout-clearance), [paper-figure-full-omml](sand-workflow:paper-figure-full-omml), [paper-figure-hierarchical-measure](sand-workflow:paper-figure-hierarchical-measure).

## Hard rule
**Delivery client = Microsoft PowerPoint.** LibreOffice SBS is a helper, never the sole pass. `native_application_review` must be `POWERPOINT_OPENED` or stay `NOT_PERFORMED` (never claim Office PASS without opening).

## Failure classes from Fig02 owner crop (2026-12-08)
1. **Stacked / piled text (字跌在一起):** Multiple text frames or OMML boxes share the same ink region (Frozen Backbone notes over Dual branches; Inside RWKV chips on top of each other; Inverse Head column illegible).
2. **Proportion squash:** Vertical axis ticks, chart point labels, and chip rows compressed so digits break across lines (`0.` above `54`).
3. **Incomplete display:** Titles, footer banners, axis ends, or panel chrome clipped by slide edge or parent group crop.
4. **Office-only corruption:** Content that looks OK in LO export but piles, blanks, or shifts in PowerPoint (bad AlternateContent, autofit, overlapping txBody, group transform).

## PPTX construction gates (must all hold)
1. **One content block → one shape** with a single `a:txBody` (or one OMML Choice). Never layer two labels for the same role.
2. **No intersecting text AABBs** after layout (gap ≥ 0.3× smaller font). Side notes (Frozen Backbone, Inverse Head bullets) get a **dedicated measured column** — never float over Dual / Cross-Gating ink.
3. **`a:bodyPr`:** `wrap="square"`, **no** `normAutofit` / `spAutoFit` that Office reflows unpredictably. Prefer fixed box + measured font; wrap before shrink; never shrink below ORIG role floor.
4. **OMML:** Keep `mc:AlternateContent` Choice=`m:oMath` + rich DrawingML Fallback. Ban unwrap-only Choice. Ban underscore/`₍₎` fakes. Fallback baseline must match Choice so Office and LO both show subscripts.
5. **Chart / trajectory labels:** Each numeric label is one run on **one line** (no mid-number line break). Y-tick strings must not overlap. Point labels clear of markers by ≥0.5× digit height.
6. **Slide geometry:** Slide size = ORIG px (1 px = 1 PPT EMU mapping). No negative off-slide anchors for visible ink. Panel titles fully inside chrome.
7. **Z-order:** fill → chrome → media → arrows → text/OMML. Never put explanatory paragraphs under later solid fills that Office composites differently than LO.

## Measure-first (ban thrash)
Before redraw: measure ORIG gutters, role font heights, and every note column. Rebuild dirty regions clean — do not micro-nudge piled frames.

## Verification before Drive
1. OCR + layout gates PASS (`n_overlap=0`, `text_in_box_pass`).
2. Parent-grade SBS vs ORIG: no piled ink, no digit split, no clip.
3. **Office check:** open the PPTX in Microsoft PowerPoint (desktop or web). Confirm Frozen/Inside/Inverse/axis regions readable. Record `native_application_review: POWERPOINT_OPENED` + crop if possible.
4. If only LO was used → leave `NOT_PERFORMED` and do **not** tell the owner Office is fine.

## STOP_SAME_CLASS
If the same pile/clip/Office-break class repeats 3 times on the same fig under this skill version → stop, archive crops under `user_feedback_YYYYMMDD/`, update gold_bar / this skill, then clean redraw. Do not stack patches.

## Synthetic check (no private pixels in skills/)
Positive: three non-overlapping note boxes with measured gutters + one-line chart labels.
Negative: two txBody sharing >30% AABB IoU, or a label with an internal line break between integer and fraction digits.
