# Eval F2 — pack2 rounds, three-version comparison (original / _tweak / _tweak2)

Evaluator: subagent, 2026-12-06. All 36 images viewed (12 per round). Prompts cross-checked
against `prompts_pack2.json`, `prompts_pack2_tweak.json`, `prompts_pack2_tweak2.json`.
Rubric: `eval/RUBRIC.md` (style / ambiguity / spread / quality 1-5).

Style clause for the two ink-wash rounds: "ink-wash illustration, monochrome with one accent
color, sparse dreamlike composition". For balloon_ferry the clause is "soft-edged storybook
painting, dreamy twilight colors, quiet mood" (NOT monochrome, so the accent tell does not apply).

---

## Round 1 — anchor_field  (ink-wash + one accent)

### original
- v1: soft misty seafloor, big black anchor left, orange accent anchor bottom-right.
- v2: lighter bg, orange anchor center AND orange flake bottom-right (accent twice), big black left.
- v3: orange accent anchor center, big black anchor right, misty rocks.
- v4: orange accent right, big black left, misty bg.
- All 4 share: grey mist wash bg + same layout family (one big foreground anchor + 2-3 mid anchors).
  Accent orange in ALL 4 → tell flagged. Intra-set spread LOW: a sentence pins at most 2 of 4.
- Style 5, ambiguity 4, spread 2, quality 4.

### _tweak
- All 4 share a strong cracked-tile / cobble ground texture (white veins) — a unifying tell not
  present in the other two versions; vantage does vary (v1 steep overhead diagonal, v2 horizontal
  with horizon row, v3 close-in right, v4 low horizon right). v3/v4 near-pair.
- Accent (orange/red anchor) in all 4 → tell. Style 5, ambiguity 4, spread 3, quality 4.

### _tweak2  (scored set)
- v1: tilted diagonals, low horizon, orange anchor+coral bottom-right, big empty top.
- v2: dune horizon, bird specks, orange anchor bottom-left + orange coral center-right.
- v3: vast white sky, giant anchor right, orange coral center.
- v4: giant anchor right, orange coral center, different left cluster than v3.
- Accent orange in ALL 4 → tell flagged (inherent to the style clause, but here it also collapses
  two cards: v3/v4 read as the same image). Ground treatment varies more than in _tweak (no
  monotone tile texture). v3/v4 near-pair is the weak point.
- Style 5, ambiguity 4, spread 3, quality 4.

### Verdict: ADOPT TWEAK2 (keeper)
Tweak2 has the most varied use of space/horizons of the three and avoids _tweak's monotone
cracked-tile ground; original is the weakest spread of the three. Caveat: v3/v4 remain a
near-pair and the orange accent appears in all 4 (tell). A pass-3 could vary v3/v4 by flipping
the giant anchor side, but not blocking.

---

## Round 2 — fish_spire  (ink-wash + one accent)

### original  — THE LOCKED-COMPOSITION FAILURE
- All 4: bell top-right corner, identical diagonal fish stream from bottom-left, exactly two
  orange fish each. Same crop four times. Spread 1-2. This is the round-3 "collapsed onto one
  crop" failure. Style 4, ambiguity 3, spread 1, quality 4.

### _tweak
- Bell became a campanile tower, but tower stands RIGHT in all 4 (crop lock persists); backgrounds
  do vary (v1 cracked tiles + overhead, v2 ghost whale + web lines, v3 leaf-vein, v4 reflection).
- Orange/red accent in all 4 (as fish or bell) → tell. Style 5, ambiguity 4, spread 3, quality 4.

### _tweak2  (scored set)
- Lock BROKEN: bell lies on its side in a flooded plain; position/tilt varies (v1 right-lean,
  v2 center-left lean, v3 right-lean, v4 left-lean); dressing varies per seed (v1 hills+bird+
  reeds; v2 bare tree+fence; v3 leaping fish top-left; v4 giant fish silhouettes + hatched
  orange fish right). 1-2 orange accent fish in all 4 → tell (expected under style clause).
- Minor: v3 bell band shows glyph-like pseudo-text marks (quality nit).
- Style 5, ambiguity 4, spread 4, quality 4.

### Verdict: ADOPT TWEAK2 (keeper, clear best)
Original is the failed lock; _tweak only moved the lock to "tower on the right". Tweak2 is the
only version where all four cards are distinguishable by a sentence ("the one leaning left",
"the one with the giant fish"). Best spread of the three versions.

---

## Round 3 — balloon_ferry  (soft storybook painting, twilight — NOT monochrome)

### original
- All 4: same composition family — central striped-balloon cluster + wooden cloud-pier bottom
  center + twilight band. Locked-ish. Spread 2. Style 5, quality 4.

### _tweak
- Best spread of the three versions: pier present in only 2/4 (v1, v2) and absent in v1/v3;
  dominant balloon position varies (v1 left, v2 top-right red, v3 top-left, v4 top-center);
  v1 has a cloud-river horizon. Cards are describable against each other. Spread 4.
- Style 5, ambiguity 3, spread 4, quality 4.

### _tweak2  (scored set)
- RE-LOCKS THE CROP: all 4 place the dominant balloon center-right AND the pier bottom-right.
  Same layout four times; only stripe patterns/mini-balloon counts differ. A sentence like
  "the one with the pier" matches all four → game impossible. Spread 2.
- Style 5, ambiguity 3, quality 4.

### Verdict: REVERT TO TWEAK (tweak2 is NOT the keeper)
Tweak2 reintroduces exactly the failure mode the pass-2 wording was meant to break (all four
seeds collapse onto one crop: pier bottom-right). _tweak's set is the only version with usable
intra-round spread for this round. If a pass-3 is run for this round, push altitude/size
diversity explicitly ("one balloon enormous and low, the rest tiny and high") and forbid a
bottom-corner anchor object.

---

## Summary table

| round | style | ambiguity | spread | quality | verdict | notes |
|---|---|---|---|---|---|---|
| anchor_field | 5 | 4 | 3 | 4 | adopt tweak2 | orange accent in all 4 (tell); v3/v4 near-pair; original weakest spread |
| fish_spire | 5 | 4 | 4 | 4 | adopt tweak2 | original was the locked crop; tweak kept tower-right lock; tweak2 breaks it |
| balloon_ferry | 5 | 3 | 2 | 4 | revert to tweak | tweak2 re-locks pier bottom-right in all 4; tweak has best spread |

Accent-color tell check (ink-wash rounds): accent appears in all 4 of every version of both
anchor_field and fish_spire — expected under the style clause, but flagged; in tweak2 the accent's
ROLE varies (anchor vs coral vs fish), which is what preserves some spread.