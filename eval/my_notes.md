# Maintainer review (my own pass over eval/sheets/*.png)

Round-by-round, tiles in reading order (v1 TL, v2 TR, v3 BL, v4 BR):

- **door_meadow** — style 5, ambiguity 3, spread 2, quality 5. All four are the
  same centered composition; only sky warmth, bird presence and flower colours
  differ. Playable but the description game is thin ("the one with birds").
  Tweak: add a variable element to the core, e.g. "…with one small object
  lying in front of it".
- **whale_sky** — style 5, ambiguity 4, spread 4, quality 5. Village layout,
  smoke, horizon differ meaningfully (v4 puts a sea horizon). Keep.
- **ink_boat** — style 5, ambiguity 4, spread 4, quality 5. Pool shape,
  figure pose, blue-vs-black ink give real handles. Keep.
- **clockwork_bird** — style 5, ambiguity 4, spread 3, quality 5. Mostly
  facing-direction + background differences (v2 pine trees). Keep.
- **bath_staircase** — style 5, ambiguity 5, spread 5, quality 5. Best round:
  v3 has rain, v4 bubbles + side table, v1 brass tap, v2 bare. Words
  distinguish all four. Keep.
- **hand_lanterns** — style 4, ambiguity 5, spread 4, quality 4. Moon vs stars
  vs fog vs tight crop. The uncanny hands are exactly the Dixit flavour. Keep.
- **kite_lighthouse** — style 4, ambiguity 3, spread 2, quality 5. Near-clones
  again (same pose, kite top-right). v3 red band and v4 skyline are the only
  real handles. Tweak like door_meadow.
- **book_train** — style 5, ambiguity 4, spread 4, quality 5. v3's smiling
  smoke-puffs is free charm. Keep.
- **mask_mountain** — style 4, ambiguity 4, spread 4, quality 4. v3 breaks the
  "no faces" rule by putting the mask on a person; for THIS game that outlier
  is actually a great describable card ("the one being worn"). Keep, but note
  the model sometimes adds a figure — decide if that's allowed.
- **umbrella_storm** — style 5, ambiguity 5, spread 4, quality 5. Monochrome +
  orange accent holds perfectly; figure present/absent and umbrella orientation
  are clean handles. Keep.

Cross-cutting:
- Krea2 honours style clauses reliably; no photoreal slips, no in-image text.
- Two rounds (door_meadow, kite_lighthouse) suffer from low intra-round
  variance: same prompt → same composition. Fix is in the prompt, not the
  model: put the *variable* thing inside the core sentence.
- Seed choice matters less than the prompt; all four seeds produced valid art.
