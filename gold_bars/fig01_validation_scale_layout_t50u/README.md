# Fig01 validation scale and scientific layout (Daniel t50u)

PASS note for `paper-figure-scientific-layout-theory`.
`paper-figure-visual-layout-harmony` cites `sibling_panel_scale_ok` from that skill and does not set a second ±10%.
README only. Owner screenshots are not stored in this folder. Do not commit a large `orig.png`.
No binary crops. No figure rebuild.

t40u–t49u gates stay in their own notes and must still pass. This note is not Kevin OCR t48u and not Kevin layout t49u. Daniel t49u `validation_bullet_layout_ok` (larger, tighter Validation bullets versus ORIG) stays in force. t45u module-versus-ORIG scale (0.92–1.08) and t46u whitespace ratio (±15%) stay in force.

Sources, named only: Nature Reviews artwork guide (*Guide to designing figures*); Nature scientific illustration principles (*Scientific illustration for commissioned content*); Nature research figure guide (*Building and exporting figure panels*, panel arrangement and fonts); Springer Nature visualization checklist (*A checklist for designing and improving the visualization of scientific data*).

Gate file: `qa/<fig>_scientific_layout_theory.json`.
Measures: `diag/<fig>_sibling_panel_scale.json`, plus this figure's `diag/<fig>_ocr_proportion.json` and `diag/<fig>_ocr_layout.json`.
Prose such as "looks like Nature" is not a gate.

## sibling_panel_scale_ok
- [ ] Output trio T / ε / q̇: width, height, and area max/min ≤ 1.10 when ORIG max/min ≤ 1.10
- [ ] Validation trio Ref / Pred / Err: the same ±10% sibling test
- [ ] If ORIG max/min already exceeds 1.10, redraw max/min stays within ±10% of that ORIG ratio
- [ ] `diag/<fig>_sibling_panel_scale.json` lists `trio`, `role`, `orig_max_min`, `redraw_max_min`
- [ ] A figure without a same-role trio records `absent[]` contains `"same_role_trios"`

FAIL: one panel in a same-role trio much larger or smaller than its siblings.
PASS: both Fig01 trios match. t45u scale versus each panel's own ORIG box still applies.

## validation_match_output_scale_ok
- [ ] Median Validation width / median Output width is within ±10% of that ORIG ratio
- [ ] The same ±10% holds for median height
- [ ] A figure without both trios records `absent[]` contains `"validation_output_pair"`

FAIL: Validation heatmaps shrunk or stretched relative to Output where ORIG keeps them in scale.
PASS: the Validation/Output scale ratio matches ORIG. Bullet size is not this ratio.

## bullet_type_scale_ok
- [ ] Bullets and same-role list labels share one height (max/min ≤ 1.08)
- [ ] Text is horizontal (|rotation| ≤ 2°)
- [ ] No bullets on the figure is recorded as `absent[]` contains `"bullets"`

FAIL: mixed bullet sizes inside one role, or bullets rotated to fit a narrow band.
PASS: role sizes match and stay horizontal. Daniel t49u bullet packing versus ORIG still applies.

## band_aspect_ok
- [ ] Each panel in a same-role horizontal band keeps `| (h/w)_redraw / (h/w)_orig − 1 | ≤ 0.10`
- [ ] No panel is stretch-tall: `(h_redraw / h_orig) / (w_redraw / w_orig) ≤ 1.10`
- [ ] A tight band is widened, or the group is scaled together
- [ ] A figure without such a band records `absent[]` contains `"same_role_bands"`

FAIL: a heatmap or card pulled tall to fill a column when ORIG is a horizontal band.
PASS: bands stay at the ORIG aspect. t45u flatten-before-stack still applies to the Fourier band.

## layout_theory_ok
- [ ] The four gates above are true
- [ ] Information flow is left-to-right on rows and top-to-bottom on columns, matching ORIG
- [ ] Hierarchy follows ORIG: focus is more saturated and more detailed; context is quieter; ORIG groups stay one colour/shape family
- [ ] Whitespace is a measured gutter or an ORIG separator, not a hole that could hold another sibling
- [ ] Shared edges, baselines, and centers stay on one grid (Δ ≤ 0.5% of slide height)
- [ ] Each present trio has an SBS crop (`kind: sibling_trio`, `ok: true`) before PASS

## pass
`pass` is true only when `sibling_panel_scale_ok`, `validation_match_output_scale_ok`, `bullet_type_scale_ok`, `band_aspect_ok`, and `layout_theory_ok` are all true, the present trio SBS crops were checked, and the t40u–t49u gates are still true.
