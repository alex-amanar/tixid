# Tixid eval B2 — machine + night veins (9 rounds)

Evaluator notes per rubric (`eval/RUBRIC.md`). All 36 images viewed (4 per round).
Scores 1-5 on style / ambiguity / spread / quality. Verdict: keep / tweak / rewrite.

Cross-cutting observations:
- **No photoreal slip** anywhere; every round holds a flat/gouache/collage or storybook paint look (windup_mice v1/v3/v4 drift semi-3D painterly but still illustrative).
- **In-image text**: watch_bloom and windup_mice clock dials carry Roman numerals (clean, intentional dial markings — flagged against the strict no-text rule; swap to tick marks if the rule is absolute). windup_mice v1/v3 include hand-written-score scribble (music notation, not lettering). No garbled lettering anywhere.
- **Faces**: windup_mice mice have full expressive faces (eyes/nose/mouth/whiskers) — violates the no-faces rule; should be faceless silhouettes. All human figures in star_jars / window_river are faceless silhouettes (compliant). Moths in lantern_moths have dot eyes only (borderline, acceptable).
- **Systemic tell**: six of nine rounds (gramophone_dunes, windup_mice, dusk_wire, lantern_moths, sleep_beds, and partly star_jars/window_river) are composition-locked across seeds — same crop, same orientation, same focal layout. The model is collapsing one prompt into one picture; per-variant axes (orientation, palette, crop, count) must be demanded in the prompt for the description game to have four discussable siblings.

---

## gear_orchard
- style 5 | ambiguity 4 | spread 3 | quality 4
- All four hold the torn-paper collage look: cut-paper gears growing in a meadow, ripped-paper sky band. No faces, no text.
- Ambiguity is good: gears read as flowers/suns/machines interchangeably; stems read as plant stalks.
- Spread: v1 (gears on long stems + daisies, pale open sky) vs v4 (gears mounted in grass, wheat ears, rustier palette) are separable; v2 (foggy ghost-gear silhouettes behind) vs v3 (adds silver/steel gears + patchwork sky) are the closest pair but separable by "the one with the grey/silver gears".
- **Tell/flag**: torn-paper edge band at top on all four (style constant, harmless); v2/v3 are a near-duplicate pair (same big gear top-right, same cluster layout) — words must lean on palette (silver gears) to split them.
- **Verdict: keep.** (Optional tweak: if v2/v3 keep feeling duplicative, regenerate v3 with a horizontal band composition.)

## gramophone_dunes
- style 5 | ambiguity 3 | spread 1 | quality 4
- Beautiful consistent gouache collage: horned gramophones scattered on paper dunes under a night sky, torn-paper beam running to a full moon. No faces, no text.
- **Fatal spread collapse**: all four seeds produce the *same locked composition* — moon top-right, beam diagonal from centre, dune ridge, gramophone scatter facing similar ways. Differences are sub-prop level (v2 flying birds + red labels, v3 tether cables at bottom, v4 grey cloud band + black cable). A one-sentence description cannot separate them; the round cannot be played.
- **Tell/flag**: same crop/composition on all four = the trivialising tell.
- **Verdict: rewrite.** Keep the concept but rewrite the prompt to force per-variant axes: e.g. "one variant close-up of a single gramophone, one vertical/portrait orientation, one dawn palette instead of night, one overhead view of the dunes" — otherwise the four seeds keep returning one picture.

## watch_bloom
- style 5 | ambiguity 4 | spread 4 | quality 4
- Best-spread round of the batch: v1 upright watch-on-stem with leaves, v2 tilted watch with swinging chain, v3 watch lying flat with lid open right and branches growing from the dial, v4 upright watch seated in its open lid bowl with spiky grass. Orientation + support differ enough that "the one where it lies flat" / "the one with the chain swinging out" are real sentences.
- Ambiguity strong: dial hands are branches; watch reads as flower/fruit/sun.
- **Tell/flag**: Roman-numeral dials = in-image text (clean and intentional; flag per strict no-text rule). v1/v4 share upright orientation + lid-bowl base but split on stem+leaves vs grass+no stem.
- **Verdict: keep.**

## windup_mice
- style 4 | ambiguity 2 | spread 2 | quality 3
- Style drifts: v2 is flat tapestry-gouache while v1/v3/v4 are soft semi-3D painterly; still non-photoreal.
- **Rule violation: the mice have full faces** (eyes, noses, mouths, whiskers) — the rubric allows faceless silhouettes only. This is the one hard-rule break in the batch.
- Composition locked across all four: giant moon-clock top-centre, diagonal file of mice on scooter-boards pulling strings, wooden floor, dark sky. Hooks are prop-level at best (v1 score sheet foreground, v3 room interior with framed painting, v2 flat style + 4 mice, v4 confetti scraps + clouds right) and the subjects are literal (mice carrying a clock-moon), so ambiguity collapses.
- **Tell/flag**: same crop on all four; faces; sheet-music scribble on v1/v3.
- **Verdict: rewrite.** Re-prompt as faceless silhouette mice (rubric-compliant), and demand per-variant composition axes (crop, orientation, palette, file direction) so the four become discussable siblings.

## dusk_wire
- style 5 | ambiguity 3 | spread 2 | quality 4
- Consistent storybook gouache night; bird silhouettes on a wire between two roof gables, star-lamps hanging, moon top-right. No faces, no text.
- Spread is prop-level only: v1 two roof lamps + centre TV antenna; v2 flying birds + wall lamp + dormer; v3 flower box + single lamp; v4 right-side antenna + one flying bird. A sentence *can* separate them ("the one with the flower box"), but all four read as one picture at a glance.
- **Tell/flag**: identical crop/composition on all four (same crop tell); hooks are small props, so the game is thin rather than impossible.
- **Verdict: tweak.** Add per-variant composition axes to the prompt (one close-up of wire-only, one portrait with moon dominant, one dawn/dusk palette, one reversed orientation) so palette/crop, not just props, carries the distinction.

## lantern_moths
- style 5 | ambiguity 4 | spread 2 | quality 4
- Lovely consistent night gouache; moth-lanterns ring a crescent moon over a sea. Moths have dot eyes only (borderline vs no-faces rule, acceptable).
- Spread hooks: v1 charcoal-grey moths (+ moth perched on the moon), v2 tan moths + flanking clouds + moth on moon, v3 tan moths, no moth on moon, higher horizon, v4 tilted diagonal moon. Palette and the on-moon moth split the set, but crescent orientation, ring layout and sea band are identical on all four.
- **Tell/flag**: same crop/orientation on all four; near-duplicate pairs v2/v3.
- **Verdict: tweak.** Force per-variant axes: alternate palette (grey vs tan vs dusk-rose), moon size/position, horizon height, or one portrait-oriented close-up; as-is the four are one image.

## sleep_beds
- style 5 | ambiguity 4 | spread 2 | quality 4
- Consistent flat gouache night palette; beds on ropes among stars/clouds. No faces, no text.
- Hooks: lamp count/placement (v1 five lamps, v2 two, v3 two, v4 five), v3's tidy grid of beds + star-spark rope knots, v2's sparse arrangement, cloud placement (bottom vs flanking). Enough for a sentence each, but the suspended-beds field is the same picture four times.
- **Tell/flag**: same crop/composition on all four; near-duplicate v1/v4 (both lamp-rich, similar scatter).
- **Verdict: tweak.** Demand per-variant axes (one dawn/daybreak palette, one portrait crop of a single bed cluster, one reversed rope direction, one where beds float over a sea instead of clouds).

## star_jars
- style 5 | ambiguity 4 | spread 3 | quality 4
- Consistent storybook gouache; jar-field on a slope with a lone figure, lamp, night sky. Human figures are faceless silhouettes (compliant).
- Spread hooks are real: figure pose/position (v1 standing left, v2 seated at table at right with two bystanders, v3 standing centre reaching up, v4 seated on bench centre-right), moon placement (v1 top-right, v4 top-left, v2 none — stars on strings, v3 none — shooting streaks), trees (v3/v4). A sentence separates all four.
- **Tell/flag**: shared slope + jar-field crop on all four (the crop tell is present but the hooks survive it).
- **Verdict: keep.** (Optional tweak: vary jar density or add a dawn palette to one seed for extra spread.)

## window_river
- style 5 | ambiguity 4 | spread 3 | quality 4
- Consistent night gouache street-river; tree left, waterway centre, lit windows right. Window figures are faceless silhouettes (compliant).
- Spread hooks: v3 is genuinely distinct (window frames floating on the water like lantern-boats); v2 has street lamp + full moon + flower boxes; v4 crescent moon + flying birds + mountain; v1 no moon + silhouetted window figures. Ambiguity is high (river-as-street, windows-as-boats, silhouette-as-person-or-cat).
- **Tell/flag**: shared tree-left / waterway-centre crop on all four; acceptable because v3's floating windows and the moon/props hooks split the set.
- **Verdict: keep.** (Optional tweak: give one seed a reversed orientation so the tree anchors right.)

---

### Batch summary
| id | style | ambiguity | spread | quality | verdict | tell/flag |
|---|---|---|---|---|---|---|
| gear_orchard | 5 | 4 | 3 | 4 | keep | torn-paper band shared (style constant); v2/v3 near-duplicate pair |
| gramophone_dunes | 5 | 3 | 1 | 4 | rewrite | identical locked composition on all 4 (same crop tell); no verbal hooks |
| watch_bloom | 5 | 4 | 4 | 4 | keep | Roman-numeral dials = in-image text (flag); v1/v4 share upright+base |
| windup_mice | 4 | 2 | 2 | 3 | rewrite | mice have full faces (no-faces rule); same crop all 4; score scribble v1/v3 |
| dusk_wire | 5 | 3 | 2 | 4 | tweak | same crop all 4; prop-level hooks only |
| lantern_moths | 5 | 4 | 2 | 4 | tweak | same ring + crescent orientation all 4; palette/on-moon moth hooks |
| sleep_beds | 5 | 4 | 2 | 4 | tweak | same suspended-beds field all 4; lamp-count/cloud hooks |
| star_jars | 5 | 4 | 3 | 4 | keep | shared slope/jar crop but 4 reliable hooks (figure pose, moon) |
| window_river | 5 | 4 | 3 | 4 | keep | shared tree/waterway crop; floating-window v3 + moon hooks split set |
