# Tixid prompt pack

Prompt seeds for the Dixit-like game: one prompt is fed to the image model
**4 times** (different seeds) → 4 variants. One player picks a variant and
describes it; the others must pick the same one from the description alone.

Design rules used here:
- **Concrete noun + impossible arrangement.** Each core gives the model one
  clear anchor subject (door, whale, boat, mask…) so variants stay discussable,
  but the arrangement is dreamlike so nothing is fully coherent.
- **One style clause per prompt**, varied across prompts (gouache, ink,
  risograph, collage, ink-wash) so rounds look different from each other,
  while the 4 variants of a round share a look.
- **No faces (silhouettes ok), no text, no brand references** — keeps
  output in illustration territory and avoids uncanny realism. Figure rule
  decided 2026-12-05: faceless silhouettes are allowed.

## How to use

Feed `prompt` (= core + style, see prompts.json) to the generator 4× with
different seeds. Thenoise: `POST /jobs/text2image {"prompt": ..., "seed": N}`.

## The prompts

| id | prompt |
|---|---|
| door_meadow | a single freestanding door standing open in a misty meadow, no walls attached to it, children's picture-book illustration, soft gouache texture, muted pastel palette, grainy paper grain |
| whale_sky | a huge whale drifting slowly through the sky above a village of tiny houses, ink and watercolor storybook illustration, loose brushwork, muted dusk palette |
| ink_boat | a tiny paper boat carrying a small traveler across a sea of spilled black ink, flat risograph-style illustration, limited two-color palette, grainy print texture, dreamlike |
| clockwork_bird | a clockwork bird nesting in a pair of deer antlers, surreal paper-collage illustration, torn paper edges, muted earth tones, folk-art feel |
| bath_staircase | a spiral staircase rising out of a clawfoot bathtub into a small private rain cloud, whimsical storybook illustration, gouache, soft edges, warm twilight palette |
| hand_lanterns | a forest of hands rising from the soil, each holding a small lit lantern, folk-tale illustration, grainy texture, muted palette, dreamlike vignette composition |
| kite_lighthouse | a lighthouse on a rock whose lamp is a single glowing kite, soft-edged storybook painting, dreamy twilight colors, quiet mood |
| book_train | a train built from stacked books crossing a bridge made of yarn, cut-paper collage illustration, warm pastel palette, grainy texture, naive shapes |
| mask_mountain | a face mask whose lower half becomes a mountain ridge under one small cloud, minimalist surreal illustration, flat shapes, limited palette, quiet ambiguous mood |
| umbrella_storm | a single umbrella sheltering a small captive thunderstorm, ink-wash illustration, monochrome with one accent color, sparse dreamlike composition |

## Evaluation results (krea2, 4 seeds per prompt)

Full per-tile findings: `eval/eval_a.md`, `eval/eval_b.md`, `eval/eval_c.md`,
`eval/my_notes.md`. Rubric: `eval/RUBRIC.md`.

Verdicts (style / ambiguity / spread / quality, 1-5):

| id | verdict | why |
|---|---|---|
| bath_staircase | keep | props (tap / rain / bench / table) give four clean verbal handles |
| umbrella_storm | keep | best round; monochrome + orange accent holds, figure present/absent is a clean handle |
| ink_boat | keep | pool shape, gesture, blue-vs-black ink are describable |
| hand_lanterns | keep | moon / close-crop / symmetric / sparkles separate the four |
| whale_sky | keep | village layout + horizon differ; whales all face right (shared tell) |
| book_train | tweak | same right-facing side view in all four; palette is the only handle |
| clockwork_bird | tweak | spread is a 2v2 left/right orientation split |
| whale_sky | tweak | all four whales face right; village placement is the only real handle |
| ink_boat | tweak | differences only in colour/flag/gesture (view A) |
| mask_mountain | tweak | v2/v4 near-duplicates, v1 drops the mountain, v3 adds a human head |
| kite_lighthouse | tweak | four near-identical crops |
| door_meadow | rewrite | four clones of one composition |

**Cross-cutting finding:** a prompt whose core is a single centred object
(door, lighthouse) collapses to one composition across seeds; prompts with
many repeatable elements (hands, houses, books, masks-as-crowd) let the seeds
vary. Variance has to be invited by the prompt, not by the seed. Tweak variants
below test that.

## Tweak cores (validated 2026-12-05)

Variance clauses tested against the same four seeds (eval/SUMMARY.md):
multiplicity + viewpoint/scale cues in the core sentence widen what the seeds
can express. All four tweaks improved intra-round spread; door_meadow 1→4,
book_train 3→4, mask_mountain 3→4, kite_lighthouse 2→3.

| id | tweak | verdict |
|---|---|---|
| door_meadow_tweak | adds multiplicity (loose pages flying out) + "low odd angle" | adopt |
| kite_lighthouse_tweak | stormy sea + kite tangled in railing + "viewed from far out on the water" | adopt (weakest round, still flagged) |
| mask_mountain_tweak | masks become a crowd at different heights | adopt (new concept: masks on a ridge) |
| book_train_tweak | "three-quarter view, sky taking most of the frame" | adopt |
