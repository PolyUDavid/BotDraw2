# Fig01 Panel B Elastic-strain branch (Daniel t47u)

PASS note for `paper-figure-forbid-reuse-1to1`.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
Binary crops were not available for this lock. Small fail-crop PNGs stay optional and must stay small.

Reference subject: Elastic-strain T-junction into the Recommended trio.

The path on ORIG is one piece:

1. Elastic strain
2. vertical stem
3. horizontal T-bar
4. three heads into Recommended block depth, order depth, and ECTM head

t42u backbone arrows and t46u hardware arrows stay on their own gates.
The wipe-not-reuse rule in forbid-reuse section 1 is unchanged: trace this branch from this figure's ORIG. Do not paste a previous figure or a previous redraw.

Gate file: `qa/<fig>_forbid_reuse_1to1.json`.
Edges: `diag/<fig>_workflow_edges.json` with `kind: elastic_strain_branch`.
Draw with native `cxnSp` / `headEnd`.
Prose such as "ORIG-grade" is not a gate.

## panel_b_branch_arrows_ok
- [ ] One vertical stem leaves Elastic strain
- [ ] One horizontal T-bar follows that stem
- [ ] Three heads land on Recommended block depth, order depth, and ECTM head
- [ ] Left-to-right order follows the measured ORIG of this figure
- [ ] The branch is not three radiating diagonals and the stem is not slanted to skip the T-bar
- [ ] Waypoints are in the edge inventory
- [ ] An SBS crop (`kind: elastic_strain_branch`) was checked before PASS
- [ ] A figure without this branch records `elastic_strain_branch: absent` instead of a missing field

FAIL: a missing head, a stem drawn as a diagonal, or a T-bar replaced by three separate arrows.
PASS: stem, T-bar, and the three heads match ORIG 1:1.

## recommended_card_text_clearance_ok
- [ ] Recommended card label ink does not meet OMML formula ink (IoU = 0)
- [ ] Gap ≥ 0.35 × the label text height
- [ ] The formula stays real OMML
- [ ] An SBS crop (`kind: recommended_omml`) was checked before PASS
- [ ] A figure without a Recommended card records `recommended_card: absent`

FAIL: label text overlapping the formula, the formula unwrapped to plain text, or a white patch covering the formula.
PASS: the label is clear of the OMML and the formula is still editable OMML.

## pass
`pass` is true only when `panel_b_branch_arrows_ok` and `recommended_card_text_clearance_ok` are both true (or explicitly absent), both SBS crops were checked when the objects are present, and the t37u–t46u locks are still true.
