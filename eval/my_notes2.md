# Maintainer review — pack 2 (2026-12-06)

Evaluator reports: `eval_a2.md` (garden+interior), `eval_b2.md` (machine+night),
`eval_c2.md` (sea+sky). Tally: 12 keep / 9 tweak / 4 rewrite.

## Curator decisions

All 13 non-keep rounds got revised cores in `prompts_pack2_tweak.json`
(`_tweak` ids, same fixed seeds 101/202/303/404, per-vein style clauses kept).
Levers applied, per the pack-1 variance rule:

- **Locked crop** (the dominant tell: "same crop all 4" in 11 rounds): added a
  vantage-point change the seeds can express — top-down (anchor_field,
  fish_spire, gramophone_dunes), waterline low angle (boat_flock), high odd
  angle (windup_mice, dusk_wire, sunflower_roof, feather_drift), off-to-one-side
  (balloon_ferry), far-away-across-lake (skein_of_geese).
- **Rule breaches**: feather_drift and windup_mice generated human faces —
  revised cores say "faceless" explicitly (sanctioned vocabulary since
  2026-12-05) and shrink figures to silhouettes/distance.
- **Rewrites** kept the anchor noun but changed the geometry that locked:
  fish_spire bell-tower side view → seen from directly above ice;
  lantern_net two-cliff catenary → torn net adrift, fish escaping at different
  heights/distances; gramophone_dunes crowd-on-dunes → half-buried crowd from
  very high above, ribbons tangling (no moon anchor); windup_mice faces →
  faceless parade at different distances.

## Kept-as-is notes

- watch_bloom: Roman-numeral dials = in-image text flag from evaluator B.
  Kept: natural to a clock face, consistent across seeds, not garbled.
  If it ever reads as "text glitch" in playtests, blank the dials.
- hedge_maze: cat face in all 4 (animal, closed eyes). The no-faces rule
  targets human faces; animal faces with closed eyes read as illustration.
- cloud_pumpkins / teacup_orbit / window_garden / bed_flood: shared crop, but
  evaluators found reliable prop-level verbal hooks (outline color, cup pattern,
  panes, floor hue). Spread 3 is playable.

## Re-eval results (final)

- E (`eval_e2.md`, night/machine/sky): adopt dusk_wire, sleep_beds (spread
  2→3), windup_mice (faces cleared), gramophone_dunes (spread 1→3); revert
  skein_of_geese (3→2) and lantern_moths (2→1) — tweak wording over-constrained
  and collapsed the rounds; originals are better.
- D (`eval_d2.md`, sea/garden/sky): adopt boat_flock (2→3), lantern_net (2→3),
  sunflower_roof (1→4, best fix of the batch), feather_drift (faces CLEARED,
  2→3); tweak-again anchor_field, fish_spire, balloon_ferry (locks survived).
- F (`eval_f2.md`, pass 2): adopt anchor_field_tweak2 (spread 3),
  fish_spire_tweak2 (spread 4, lock broken); revert balloon_ferry_tweak2
  (crop re-locked; the `_tweak` version is the best of three).

Final best-version map for the 25 pack-2 concepts: **14 original, 9 `_tweak`,
2 `_tweak2`** — recorded in `eval/SUMMARY.md`. All four pack files are in
server.py PROMPT_FILES; a running :8010 server needs a restart to sample them.
