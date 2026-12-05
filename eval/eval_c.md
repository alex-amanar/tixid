# Eval C — rounds: book_train, mask_mountain, umbrella_storm

## book_train

| metric | score | note |
|---|---|---|
| style | 5 | paper-collage look holds on all 4 (torn paper books, twine bridge, washed sky) |
| ambiguity | 3 | subject reads literally and identically: "books on a train"; rope bridge invites nest/sunburst readings but weakly |
| spread | 3 | all 4 are the same right-facing side view, same crop; variants differ only in palette/scale/smoke color |
| quality | 4 | clean, no text/artifacts; v4's book stack slightly busy |

Tiles:
- v1: right-facing side view, teal/green loco with red cab, sun cropped top-right, grey paper smoke, single rope arch.
- v2: same side view, red cab + brown boiler loco, blue-grey smoke, no sun, cream/pink sky, arch centered.
- v3: same side view, red cab + yellow boiler loco, warmer orange-pink sky, white clouds, full arch visible.
- v4: closer/larger crop, teal cab + red boiler loco, big book stack as cargo, red twine wound around bridge piers.

Verdict: **tweak** — all four share one composition (side profile, train mid-frame, bridge bottom), so only color words distinguish them; regenerate at least one seed with a different orientation/crop (front or 3/4 view, or vertical framing) to give composition words something to say.

## mask_mountain

| metric | score | note |
|---|---|---|
| style | 4 | flat vector holds on all 4, but v3 introduces a human head/ear, breaking the floating-object motif (borderline vs "no faces") |
| ambiguity | 3 | v2/v4 good (mask = landscape/valley); v1 collapses to plain mask, v3 collapses to literal person-in-mask |
| spread | 3 | four distinguishable concepts (no peaks / two peaks / person / one peak) but v2 and v4 are near-duplicates differing only in bg hue |
| quality | 4 | clean, no text; v3 anatomy fine but off-motif |

Tiles:
- v1: plain black mask silhouette floating on blue-grey, single white cloud above; the "mountain" half of the prompt is absent.
- v2: black mask with two snow-capped peaks rising from its top edge, sage-green bg, cloud above.
- v3: side profile of a person's head (ear, neck, featureless skin) wearing a mask printed with a mountain; clouds at temple.
- v4: black mask with a single brown snow-capped peak behind the top edge, blue-grey bg, cloud above.

Verdict: **tweak** — v2/v4 are the same image with a different background hue; regenerate one with a different orientation/crop (tilted mask, mask as horizon line, cloud inside the mask), and replace v3's human head with an object-only variant or accept it as the deliberate outlier.

## umbrella_storm

| metric | score | note |
|---|---|---|
| style | 5 | ink-wash on white holds perfectly; illustrative, silhouettes carry no faces |
| ambiguity | 4 | storm cloud reads as tree/canopy/crowd, lightning as roots/tentacles, umbrella-as-mushroom in the empty ones |
| spread | 4 | four separable concepts: empty umbrella w/ red panel; child holding dark umbrella; girl in dress w/ tilted red-panel umbrella; empty black umbrella in ripples |
| quality | 5 | best of the three: strong wash texture, varied lightning, no artifacts or text |

Tiles:
- v1: ink-wash storm, branching white lightning; open grey umbrella with one red panel standing/planted alone, no figure, splat at base.
- v2: same wash storm; small child silhouette holding a dark umbrella, orange J-handle, grass tuft mound.
- v3: same wash storm; girl in dress holding tilted red-panel umbrella at left, heavy lightning column right, splashes at feet.
- v4: same wash storm with thin rain streaks; empty black umbrella with orange handle planted in puddle rings.

Verdict: **keep** — style/ambiguity/quality strongest here; the only watch-item is that v1/v4 and v2/v3 form two pairs separable mainly by accent color and ripples, which words handle fine.
