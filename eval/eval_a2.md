# Tixid eval — batch A2 (garden + interior veins)

Evaluator: subagent A2. All 32 images viewed (4 seeds × 8 rounds).
Global notes: no in-image text found in any round; no photoreal slip in any round
(everything holds flat/riso/watercolor); the only face-adjacent items are animal
faces and pareidolia, flagged per round below. A structural observation applies to
ALL eight rounds: the prompt pins composition hard, so the 4 seeds share the same
crop/orientation. The game survives because palette/line/prop differ, but spread is
capped at 3-4 everywhere and "same crop" is the universal tell to watch.

## cloud_pumpkins
- style 5 — consistent vintage riso/halftone print look across all 4.
- ambiguity 3 — reading collapses fairly literal (pumpkins on clouds over a field);
  v4's black field rows add a good extra reading (mounds? water?).
- spread 3 — same crop/central vanishing point in all 4; separation is palette only:
  v1 red cloud outlines + halftone, v2 orange outlines + ripples under pumpkins,
  v3 gold sky + black outlines + leafy greens, v4 black rows + curly tendrils.
- quality 4 — clean; no text, no faces.
- verdict: keep.
- tell/flag: identical composition (horizon ~2/3, rows converge center) in all 4;
  game reduces to color/outline calls. No text/faces.

## hedge_maze
- style 5 — consistent linocut green print look.
- ambiguity 4 — spiral reads as maze / nautilus / nest / fingerprint; cat is literal
  but the ring composition stays open.
- spread 3 — identical centered circular crop in all 4; separation = hedge hue
  (v2 darkest, v3/v4 pale) + cat head direction (v1/v3 left, v2/v4 right).
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: v1 vs v3 is a near-duplicate pair (cat-left, mid-green); distinguish
  only by hue + hedge 3D vs flat. CAT FACE in all 4 (simple closed-eye animal face,
  whiskers) — animal, not human, not photoreal; borderline vs the no-faces rule, flag.

## root_greenhouse
- style 5 — consistent night-blue riso look.
- ambiguity 4 — floating greenhouse + root ball reads as house / dandelion seed /
  jellyfish / lantern. Good openness.
- spread 4 — orthogonal distinguishers: sky hue (indigo/navy/navy/teal), field
  treatment (grass vs diagonal vs radial furrows), figure presence (v1 centered
  silhouette, v3 small figure right, v2/v4 none), tilt direction.
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: identical centered crop (subject in upper 2/3) in all 4. Faceless
  human figures in v1/v3 — allowed per rules, but note them as a built-in
  distinguisher ("the one with the person").

## sunflower_roof
- style 5 — consistent flat riso look.
- ambiguity 3 — all 4 collapse to the same reading (looking up a courtyard of
  flower-walls under a moon); little double meaning.
- spread 2 — identical symmetric V-crop with moon top-center in all 4; same palette
  family; differences are thin single props (v1 antenna, v2 shutters + mottled moon,
  v4 face-like moon, v3/v4 corner blooms). Descriptions become one-word calls.
- quality 4 — clean; no text.
- verdict: tweak — regenerate 2 seeds at a different angle (ground-level roof view or
  side view) and one with a warm/dusk sky so the set isn't four copies of the same
  crop; keep v1+v4 as the odd ones out.
- tell/flag: same orientation + same crop + moon top-center in all 4 = the trivial
  tell. v4 moon carries face-like pareidolia (blue dot eyes + yellow squiggle mouth)
  — flag vs no-faces rule.

## bed_flood
- style 5 — consistent watercolor/gouache look.
- ambiguity 4 — quilt reads as flood / roots / river / snow; good openness.
- spread 3 — identical bed angle + crop in all 4; separation = room props and floor:
  v1 plain green wall + white veins, v2 window + pink curtains + black tendrils,
  v3 framed picture on wall + brown roots, v4 pink/salmon floor + blue roots.
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: same bed orientation/crop in all 4 (headboard top-left). No faces/text.

## chair_walk
- style 5 — consistent watercolor look.
- ambiguity 5 — best of the batch: stacked chairs / orbiting planets / plates as
  moons / forks as satellites all read at once.
- spread 4 — separation by fork presence (v3/v4 have forks on plates, v1/v2 don't),
  moon position (TL / R / TR / center), ceiling hue (green-grey / grey / grey-green /
  beige), chair palette.
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: same upward viewpoint in all 4, but content arrangement varies more than
  other rounds. v1 moon shows face-like pareidolia (grey patches + yellow squiggle)
  — flag, minor.

## teacup_orbit
- style 5 — consistent watercolor storybook look.
- ambiguity 4 — cups as planets / rain-clouds as weather systems / chandelier as sun;
  v4's visible brown tea adds a reading (cups full vs empty).
- spread 3 — identical chandelier-centered radial crop in all 4; separation = cup
  pattern (v2 hearts, v3 floral sprigs, v4 stripes), cloud tone (v1 white+dark,
  v2/v3 grey), background wash (v4 green hill + pink sky), v1 stars.
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: same centered composition (chandelier top, cup ring) in all 4.
  Some clouds in v1/v3 show closed-eye pareidolia — minor, flag.

## window_garden
- style 5 — consistent flat gouache look.
- ambiguity 4 — window-as-frame / garden-as-wallpaper / interior-exterior fold; open.
- spread 3 — identical frontal bay-window crop + floor in all 4; separation = pane
  content: v1 curtain rod + red poppies, v2 no rod + big center pane + cosmos,
  v3 dark-black panes top-right + yellow daisy, v4 tree trunk in right pane.
- quality 4 — clean, no text.
- verdict: keep.
- tell/flag: same frontal crop/orientation in all 4; prop-level differences carry the
  game. No faces/text.
