# Tixid prompt-pack evaluation — consolidated

Three evaluator passes (eval_a/b/c.md) + maintainer pass (my_notes.md), all
against eval/RUBRIC.md. Generated with thenoise / krea2 turbo, 1024², 8 steps,
4 fixed seeds (101/202/303/404) per prompt.

## Verdicts

| round | style | amb | spread | qual | consensus |
|---|---|---|---|---|---|
| umbrella_storm | 5 | 4 | 4 | 5 | keep (best round) |
| bath_staircase | 5 | 3 | 4 | 4 | keep |
| hand_lanterns | 5 | 3 | 4 | 4 | keep (tone: eerie) |
| whale_sky | 5 | 3 | 3 | 4 | tweak |
| ink_boat | 5 | 2 | 3 | 4 | tweak |
| clockwork_bird | 5 | 3 | 3 | 4 | tweak |
| book_train | 5 | 3 | 3 | 4 | tweak |
| mask_mountain | 4 | 3 | 3 | 4 | tweak |
| kite_lighthouse | 4 | 2 | 2 | 4 | tweak |
| door_meadow | 5 | 2 | 1 | 4 | rewrite |

## The one finding that matters

Style clauses work: krea2 honoured every style clause (gouache, ink-wash,
risograph, collage) across all four seeds, with no photoreal slip and no
in-image text. What does NOT work: a core sentence describing a single
centred object (door, lighthouse, mask) collapses all four seeds onto one
composition — the seed only varies palette/gesture, so the description game
has nothing to grab. Rounds with many repeatable elements (hands, houses,
books, storm texture) let seeds vary in crop, density and placement.

**Rule for the pack: invite variance in the prompt.** Multiplicity ("a crowd
of…", "loose pages flying out"), viewpoint cues ("from a low odd angle",
"viewed from far out"), and scale hints give the seed something to express.
This cannot be done per-variant while keeping the user's invariant of one
prompt for all four images — so the variance must be seeded by the wording.

## Secondary observations

- Orientation is the default discriminator krea2 falls into (whale_sky all
  face right; clockwork_bird 2v2 left/right). A 2v2 orientation split halves
  the game; prompts should not invite a binary.
- mask_mountain v3 (mask worn by a person) broke the "no faces" rule but is
  the most describable card in the round. Decided 2026-12-05: figures allowed
  as faceless silhouettes; rule is now "no faces, silhouettes ok".
- hand_lanterns reads macabre for a party game — decided 2026-12-05: keep,
  eerie is a feature.
- No garbled text in any of the 40 images; clock numerals in clockwork_bird
  are legitimate imagery.

## Tweak batch (prompts_tweak.json) — RESULTS

The variance-clause hypothesis (multiplicity + viewpoint/scale cues in the
core sentence) was tested on the four worst rounds with the same seeds:

| round | before spread | after | what the clause bought |
|---|---|---|---|
| door_meadow_tweak | 1 | 4 | "loose pages flying out" + "low odd angle": orientation, sky warmth, dark-vs-bright doorway, page placement all vary now. Best improvement of the batch. |
| book_train_tweak | 3 | 4 | "three-quarter view, sky taking most of the frame": v2/v4 became front-on views; crop and train orientation vary. |
| mask_mountain_tweak | 3 | 4 | "crowd of masks at different heights": density, perspective and mask scale vary. Concept shifted from "mask IS a mountain" to "masks ON a mountain ridge" — different round, still playable. |
| kite_lighthouse_tweak | 2 | 3 | "stormy sea" + "far out on the water": wave scale, birds, kite position vary, but v1/v2 remain close. Weakest tweak; kept but flagged. |

Confirmed rule for the pack: **variance is invited by the wording, not by the
seed.** A core that names one centred object gives the model a canonical
composition it will repeat across seeds; a core with multiplicity or an
explicit viewpoint/scale cue gives the seeds room.

## Final pack

- Keep as-is (6): umbrella_storm, bath_staircase, hand_lanterns, whale_sky*,
  ink_boat*, clockwork_bird*  (*mild tweaks recommended by evaluators:
  orientation/scale cues; their v1 images are already playable.)
- Use the tweaked core (4): door_meadow, kite_lighthouse, mask_mountain,
  book_train — see prompts_tweak.json.

56 images total on disk under generated/ (40 v1 + 16 tweak).

---

# Pack 2 (2026-12-06) — prompt forge run 1

25 new sets: six vein-drafter subagents → `forge/draft_*.json` (30 candidates)
→ curated 30→25 (`forge/curate.py`). Evaluators: `eval_a2/b2/c2.md`
(originals), `eval_d2/e2.md` (tweaks), `eval_f2.md` (pass 2); maintainer:
`eval/my_notes2.md`. Same krea2 turbo, fixed seeds 101/202/303/404.

## Final best-version map (25 concepts)

| best version | concepts |
|---|---|
| original (`prompts_pack2.json`) | cloud_pumpkins, hedge_maze, root_greenhouse, bed_flood, chair_walk, teacup_orbit, window_garden, gear_orchard, watch_bloom, star_jars, window_river, crane_herons, skein_of_geese, lantern_moths |
| `_tweak` (`prompts_pack2_tweak.json`) | sunflower_roof (spread 1→4), boat_flock (2→3), lantern_net (2→3), feather_drift (2→3, faces cleared), dusk_wire, sleep_beds (2→3), windup_mice (faces cleared), gramophone_dunes (1→3), balloon_ferry |
| `_tweak2` (`prompts_pack2_tweak2.json`) | anchor_field (spread 3), fish_spire (1→4) |

The two reverted tweaks (skein_of_geese_tweak, lantern_moths_tweak) stay on
disk as playable rounds but are NOT the best version of their concept.

## New findings (refine "variance is invited by the wording")

1. **Forced single-vantage cues homogenize.** "Seen from directly above /
   from a high odd angle" made all 4 seeds share one crop (anchor_field,
   fish_spire, balloon_ferry pass 1). A vantage standardizes; it does not
   invite variance.
2. **Scale/size/state/depth diversity invites variance.** Pass-2 cores replaced
   vantage cues with "wildly different sizes", "some upright, some half-buried",
   "at different depths/distances" → anchor_field spread 3, fish_spire spread 4.
3. **Over-constraint collapses.** Multiplicity + forced vantage + fixed motif
   together can be worse than the unmodified core (skein_of_geese 3→2,
   lantern_moths 2→1 — both reverted to original).
4. **Rule breaches are fixable by wording**: writing "faceless" into the core
   cleared human faces in feather_drift and windup_mice.

A running :8010 game server must be RESTARTED to sample from the new packs
(PROMPT_FILES is fixed at process start).
