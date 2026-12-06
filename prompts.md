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

## Pack 2 — prompt forge run (2026-12-06)

25 new sets, drafted by six subagents (one per style vein: night, sea, interior
domestic, machine/clockwork, garden, sky), then curated 30→25. Drafts archived in
`forge/draft_*.json`; curation logic in `forge/curate.py`. Dropped: seed_rising
(redundant with anchor_field), corridor_seas (third "row of portals each opening
onto X"), cog_teapot (teacup motif overlaps teacup_orbit), island_moorings
(balloon tethering overlaps balloon_ferry), window_drift (window count). Every
accepted core carries a variance cue (multiplicity and/or viewpoint/scale) per
hard-won rule 1. Registered in `server.py` PROMPT_FILES; rounds use the fixed
pack seeds 101/202/303/404 like pack 1.

| vein | ids |
|---|---|
| night | dusk_wire, lantern_moths, sleep_beds, star_jars, window_river |
| sea | anchor_field, boat_flock, crane_herons, fish_spire, lantern_net |
| interior | bed_flood, chair_walk, teacup_orbit, window_garden |
| machine | gear_orchard, gramophone_dunes, watch_bloom, windup_mice |
| garden | cloud_pumpkins, hedge_maze, root_greenhouse, sunflower_roof |
| sky | balloon_ferry, feather_drift, skein_of_geese |

Evaluation (2026-12-06, evaluator subagents A/B/C: `eval/eval_a2.md`,
`eval_b2.md`, `eval_c2.md`): **12 keep, 9 tweak, 4 rewrite**.

| verdict | ids |
|---|---|
| keep (12) | cloud_pumpkins, hedge_maze, root_greenhouse, bed_flood, chair_walk, teacup_orbit, window_garden, gear_orchard, watch_bloom, star_jars, window_river, crane_herons |
| tweak (9) | sunflower_roof, anchor_field, boat_flock, balloon_ferry, feather_drift, skein_of_geese, dusk_wire, lantern_moths, sleep_beds |
| rewrite (4) | gramophone_dunes, windup_mice, fish_spire, lantern_net |

Flags noted, not blocking: watch_bloom shows Roman-numeral dial text (kept —
natural to the subject, not garbled AI text); hedge_maze has animal cat faces
(closed eyes); feather_drift + windup_mice had **human faces** (rule breach —
fixed via `_tweak` cores using "faceless" vocabulary).

**Cross-cutting finding (refines hard-won rule 1):** multiplicity cues alone
were NOT enough this run — 13/25 rounds still locked to one crop because the
fixed seeds + one style clause converge hard. The tweak batch added vantage-point
changes (top-down, waterline, high odd angle, off-to-one-side) on top of
multiplicity.

Tweak re-eval (`eval/eval_d2.md`, `eval_e2.md`): **8 adopt, 2 revert, 3
tweak-again**.

| tweak verdict | ids |
|---|---|
| adopt (8) | boat_flock, lantern_net, sunflower_roof (spread 1→4, best fix), feather_drift (faces CLEARED), dusk_wire, sleep_beds, windup_mice (faces cleared), gramophone_dunes (spread 1→3) |
| revert (2) | skein_of_geese, lantern_moths — tweak wording collapsed the round further; originals are better (both versions remain playable rounds) |
| tweak-again (3) | anchor_field, fish_spire, balloon_ferry — locks survived the vantage change |

**Rule refinement (pass 2):** a forced single-vantage cue ("seen from directly
above") homogenizes the crop across ALL seeds — it standardizes the viewpoint
instead of inviting variance. What produced spread was scale/size/state/depth
diversity in the core. Pass-2 result: anchor_field spread 3, fish_spire spread
4 (both `_tweak2` adopted); balloon_ferry reverted to its `_tweak`. Final
best-version map for all 25 concepts: `eval/SUMMARY.md` (pack-2 section).

Tweak/rewrite cores: `prompts_pack2_tweak.json` (13 sets, `_tweak` ids,
registered in server.py PROMPT_FILES). Pass-2 cores: `prompts_pack2_tweak2.json`
(3 sets, `_tweak2` ids).


