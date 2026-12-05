# Eval A — rounds: door_meadow, whale_sky, ink_boat, clockwork_bird

Tiles per sheet: v1 top-left, v2 top-right, v3 bottom-left, v4 bottom-right.

## door_meadow

- v1: wooden door standing open in a flowery meadow, misty trees, pale sky.
- v2: same door/composition, denser colorful flowers, birds in sky, warmer horizon.
- v3: same door, sparser meadow, paler palette, fewer flowers, empty sky.
- v4: same door, pink/purple wildflowers foreground, faint blue sky wash.

Scores: style 5 / ambiguity 2 / spread 1 / quality 4

- Style: consistent watercolor across all 4; holds well.
- Ambiguity: low. All four collapse to one literal reading ("a door standing in a field"); nothing invites a second interpretation.
- Spread: very low. Same camera, same door angle, same crop in all 4. Only word-distinguishable traits: v2 has birds, v4 has pink flowers. A description game on these is trivial/vacuous.
- Quality: clean, no artifacts. No in-image text (sheet captions are harness labels).

Verdict: **rewrite** the prompt for composition variance — e.g. require differing viewpoints/crops (door seen from inside looking out, door ajar in tall grass, door tilted/falling, wide vs close crop). As-is the 4 seeds are the same image.

## whale_sky

- v1: large humpback whale facing right over a dense village with a river, sunset clouds.
- v2: smaller whale facing right, village with winding path, more cloud cover, tiny birds.
- v3: large whale facing right, village clustered on a hill, two smoke plumes.
- v4: whale tilted upward facing right, village on a shore with sea horizon and trees at left.

Scores: style 5 / ambiguity 3 / spread 3 / quality 4

- Style: consistent ink-line + watercolor wash; holds.
- Ambiguity: medium. Flying whale over village is surreal but every tile reads identically literal; no tile admits a second reading.
- Spread: medium. All 4 whales face the same direction (an obvious shared tell that makes "the one where the whale faces right" useless as a discriminator), but village placement differs (river / path / hill / sea), giving some word-able distinctions.
- Quality: good; no broken anatomy or text glitches.

Verdict: **tweak** — ask for at least one variant with the whale flipped/opposite orientation and one with a very different scale (whale huge vs tiny) so orientation stops being a shared tell.

## ink_boat

- v1: figure with flag standing in a white paper boat on a small blue ink blot.
- v2: same figure from behind, black ink, much larger blot, flag held high.
- v3: figure with flag, black ink, blot stretched into a long trailing river to the right, stippled texture.
- v4: blue figure waving (no flag), boat tilted, blue-outlined boat on black blot.

Scores: style 5 / ambiguity 2 / spread 3 / quality 4

- Style: consistent flat ink-on-cream; strongest style coherence of the four rounds.
- Ambiguity: low. All four read as one literal scene ("person in paper boat on ink spill"); v4's waving/no-flag figure is the only one that shifts the reading (saluting? falling?).
- Spread: medium. Distinguishable by words: blue vs black ink (v1/v4 vs v2/v3), flag vs waving (v4), trailing tail (v3). But composition/crop is near-identical in all 4.
- Quality: clean; v4's figure is simplest but not broken.

Verdict: **tweak** — inject composition variance (boat orientation, figure vs empty boat, blot shape/scale, top-down vs side view). Color + gesture alone gives too few hooks for a one-sentence game.

## clockwork_bird

- v1: clockwork bird facing left, large roman-numeral clock chest, red breast, antler nest, collage backdrop.
- v2: bird facing left, smaller side clock, pine trees added at lower left, similar antlers.
- v3: bird facing right, two clock dials, darker green collage background.
- v4: bird facing right, two clocks, bigger nest, warmer collage palette.

Scores: style 5 / ambiguity 3 / spread 3 / quality 4

- Style: excellent — torn-paper collage look holds across all 4; best style execution.
- Ambiguity: medium. The mechanical-bird-on-antlers premise is inherently evocative, but all tiles converge on the same reading; none offers a surprising second interpretation.
- Spread: medium. Main discriminator is orientation: v1/v2 face left, v3/v4 face right (a 2v2 split that halves the game). Secondary: clock count, background trees (v2 only), palette.
- Quality: good; intricate but no obvious artifacts or text glitches (clock numerals are legitimate imagery, not garbled text).

Verdict: **tweak** — break the left/right 2v2 symmetry (require mixed orientations or varied scale/crop) and ask for one variant where the bird is the odd one out (e.g., no clock, or bird in flight) so descriptions have more than orientation to grab.

## Cross-round note

All four rounds share the same failure mode: 4 seeds produce near-identical compositions, so the only distinguishing words are palette/gesture. Prompts need explicit composition-variance clauses (viewpoint, scale, orientation, crop) to make the 4 variants discussable siblings. door_meadow is the worst offender; clockwork_bird and whale_sky are closest to playable.