# Fig01 visual layout harmony (Daniel t45u)

PASS checklist for `paper-figure-visual-layout-harmony`.
The t45u lock in `paper-figure-forbid-reuse-1to1` points here.
Checklist only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Small fail-crop PNGs are optional and must stay small. This folder ships none.

t40u–t44u gates stay in their own checklists and must still pass.
t48u OCR overlap and t49u shape clearance can pass while this checklist fails.

Gate file: `qa/<fig>_visual_layout_harmony.json`.
Prose such as "balanced" or "ORIG-grade" is not a gate.
Measures come from this figure's own `diag/<fig>_ocr_proportion.json` and `diag/<fig>_ocr_layout.json`.

## text_marker_clearance_ok
- [ ] Each input or label clears every marker and dot by ≥ max(0.35 × text height, 1.5 × marker diameter)
- [ ] Text–marker IoU is 0
- [ ] Dot diameter is 0.92–1.08 × ORIG
- [ ] Sparse FBG input text sits in its measured slot, not on a dot
- [ ] No markers on the figure is recorded as `absent[]` contains `"markers"`, not a missing field

FAIL: input text on a Sparse FBG dot, or a gap below the rule, or dots enlarged to fill ORIG whitespace.
PASS: text and markers are clear, and the Sparse FBG crop was checked when that panel is present.

## module_gutter_ok
- [ ] Each sibling pair keeps gutter ≥ 0.92 × the ORIG gutter of that same pair
- [ ] A wider gutter has a `diag/<fig>_layout_improve.json` record; otherwise gutter ≤ 1.25 × ORIG
- [ ] Peers that share an edge or baseline on ORIG still do (Δ ≤ 0.5% of slide height)
- [ ] The nearest sibling of a label is the same module as on ORIG

FAIL: a collapsed gutter, or a label moved onto an unrelated card to make the numbers fit.
PASS: gutters and neighbors match the measured ORIG pairs.

## schematic_scale_ok
- [ ] Each schematic (Guardian NN, each Fourier scale) has width, height, and area within 0.92–1.08 of ORIG
- [ ] An oversized Guardian NN is shrunk as one group: nodes, strokes, and in-schematic labels together
- [ ] No schematics on the figure is recorded as `absent[]` contains `"schematics"`

FAIL: Guardian NN larger than the measured box, or only its caption shrunk.
PASS: the schematic box matches ORIG. Topology and line weight remain the t40u/t41u gates.

## card_title_clearance_ok
- [ ] Title ink does not meet the card fill (IoU = 0), unless ORIG already nests that title in a header band
- [ ] Gap from card chrome to title ≥ 0.4 × title height
- [ ] Validation titles on one ORIG row share a baseline
- [ ] No titled cards is recorded as `absent[]` contains `"cards"`

FAIL: a Validation card covers its title, or the title is clipped by the card edge.
PASS: the title sits clear of the card, in the same band ORIG uses.

## visual_harmony_ok
- [ ] The four gates above are true
- [ ] Four Fourier scales that ORIG lays in one band stay one band (`w/h ≥ 1.4`, center y-span ≤ 0.35 × union height, height max/min ≤ 1.08, left-to-right order)
- [ ] They are not wrapped into a 2×2 or a vertical stack
- [ ] Module aspect ratios stay within 8% of ORIG
- [ ] Title ≥ section ≥ body ≥ caption when ORIG has that order
- [ ] Fig01 `archetypes[]` lists `fourier`, `fbg_dots`, `guardian_nn`, and `validation_card`, each `present` true or false
- [ ] Each present archetype has an SBS crop (`kind` + `ok: true`) before PASS

FAIL: stacked Fourier scales, a heavy Guardian NN, input text on dots, or a card eating its title, including when OCR overlap is green.
PASS: all five JSON fields are true and the present SBS crops were checked.

## pass
`pass` is true only when `text_marker_clearance_ok`, `module_gutter_ok`, `schematic_scale_ok`, `card_title_clearance_ok`, and `visual_harmony_ok` are all true, every present archetype has an SBS region, and the t40u–t44u gates are still true.
