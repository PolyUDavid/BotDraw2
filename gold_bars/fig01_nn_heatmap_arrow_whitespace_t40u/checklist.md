# Fig01 NN / heatmap / callout referent / dense whitespace (Daniel t40u)

PASS checklist for `paper-figure-nn-heatmap-layout`.
Checklist only. Owner screenshots are not stored in this folder.

Gate file: `qa/<fig>_nn_heatmap_layout.json`.
All four fields below must be true. Prose such as "ORIG-grade" is not a gate.

## nn_schematic_ok
- [ ] Every ORIG-visible layer, node row, skip, and inter-layer edge is drawn
- [ ] Topology matches ORIG (which block connects to which)
- [ ] `diag/<fig>_nn_topology.json` records layer names, node counts, and edges before the draw
- [ ] No empty shell: a labeled rounded rectangle or flat gray card is not a network

## heatmap_grade_ok
- [ ] Colormap, dynamic range, and spatial structure match ORIG
- [ ] Grade is Blender Cycles or equal: smooth color, readable structure
- [ ] No blurry screenshot paste, posterized blocks, or a single flat fill standing in for the map
- [ ] A B inset still follows Confirmation Cycles (`film_transparent`, Freestyle `#34363A`, dual SUN, `SAMPLES≥96`)

## arrow_referent_ok
- [ ] Each callout tip lands on the same ORIG physical referent (same chip, peak, cell, neuron, or inset)
- [ ] Tip center sits on that referent's ink, not on nearby whitespace or a sibling module
- [ ] Shaft scale matches ORIG: head visible, neither giant nor hairline
- [ ] Shaft alignment follows the ORIG approach angle

## whitespace_ok
- [ ] Dense panels do not contain a large interior dead region that ORIG fills with modules, labels, heatmap, or connectors
- [ ] Content bbox inside the panel matches ORIG occupancy
- [ ] Outer margins and gutters between panels may stay; interior holes may not

## Hard bans
- Empty NN shell
- Heatmap below Cycles-or-equal grade
- Callout tip on the wrong physical object, or scale/alignment off ORIG
- Large dead whitespace inside a dense panel
- PASS claimed without the four JSON fields true

## pass
`pass` is true only when `nn_schematic_ok`, `heatmap_grade_ok`, `arrow_referent_ok`, and `whitespace_ok` are all true.
