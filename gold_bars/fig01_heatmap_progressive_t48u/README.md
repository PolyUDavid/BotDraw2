# Fig01 heatmap progression and FBG input (Daniel t48u)

PASS note for `paper-figure-nn-heatmap-layout`.
The t48u lock in `paper-figure-forbid-reuse-1to1` points here.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Binary crops were not available for this lock. Small fail-crop PNGs stay optional and must stay small.

This is the Fig01 heatmap-progression lock. It is not Kevin's OCR t48u gate (`qa/<fig>_ocr_font_overlap.json`). That OCR gate still has to pass on its own.

Reference subjects: sparse FBG/Guardian Input Δλ(t) with dashed leaders, and both heatmap trios moving step by step (循序渐进).

Gate file: `qa/<fig>_nn_heatmap_layout.json`.
Measures: `diag/<fig>_fbg_input_topology.json` and `diag/<fig>_heatmap_progressive.json`.
Prose such as "looks sequential" is not a gate.

## fbg_input_topology_ok
- [ ] FBG/Guardian Input Δλ(t) points are sparse, matching ORIG count and which points exist
- [ ] Each point sits on its measured ORIG pixel
- [ ] Each leader is dashed and joins the ORIG label to the ORIG point
- [ ] `diag/<fig>_fbg_input_topology.json` lists `id`, `orig_xy`, `leader_from`, `leader_to`, `dashed`
- [ ] A figure without this input records `fbg_input: absent`
- [ ] An SBS crop (`kind: fbg_input`) was checked before PASS

FAIL: a filled Δλ(t) grid, a solid leader where ORIG is dashed, a leader to the wrong point, or a missing leader.
PASS: sparse points and dashed leaders match ORIG. Dot clearance against input text stays the t45u `fbg_dots` gate.

## heatmap_progressive_ok
- [ ] Output trio progresses T → ε → q̇
- [ ] Validation trio progresses Ref → Pred → Err
- [ ] Each step matches that step on ORIG and is distinct from its sibling in the same trio
- [ ] No heatmap is a copy-paste of another heatmap
- [ ] `diag/<fig>_heatmap_progressive.json` lists `trio`, `order`, `distinct_from_sibling`
- [ ] SBS crops `heatmap_output_trio` and `heatmap_validation_trio` were checked before PASS

FAIL: identical blobs across a trio, or a later panel that repeats an earlier panel where ORIG advances.
PASS: both trios progress. `heatmap_grade_ok` and `heatmap_orig_match_ok` still apply.

## validation_inter_heatmap_arrows_ok
- [ ] The second trio still has the t46u native arrows: Ref→Pred and Pred→Err
- [ ] Progression does not replace those arrows
- [ ] Both `heatmap_progressive_ok` and `validation_inter_heatmap_arrows_ok` are true

The arrow geometry, native `cxnSp` / `headEnd`, and the ban on tall empty pillars stay in `gold_bars/fig01_nn_whitespace_arrow_t46u/README.md`. Do not open a second arrow gate.

## pass
`pass` is true only when `fbg_input_topology_ok`, `heatmap_progressive_ok`, and `validation_inter_heatmap_arrows_ok` are all true, the three SBS kinds were checked, and the t40u–t47u gates are still true.
Kevin OCR t48u is not waived by this note.
