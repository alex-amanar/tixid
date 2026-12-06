# Tixid eval E2 — tweak revisions (evaluator pass)

Scope: 6 tweaked rounds vs their originals (same ids without `_tweak`). Seeds 101/202/303/404 kept.
Rubric: style / ambiguity / spread / quality (1-5); verdicts adopt / revert / tweak-again.
Key question per round: did the vantage-point + multiplicity/scale tweak levers actually break the
"same crop in all 4 variants" lock, or fix rule breaches?

Summary table (tweak-set scores):

| id | style | ambiguity | spread | quality | verdict |
|---|---|---|---|---|---|
| skein_of_geese_tweak | 5 | 3 | 2 | 4 | revert |
| dusk_wire_tweak | 5 | 3 | 2 | 4 | adopt |
| lantern_moths_tweak | 5 | 2 | 1 | 4 | revert |
| sleep_beds_tweak | 5 | 3 | 3 | 4 | adopt |
| windup_mice_tweak | 4 | 3 | 3 | 4 | adopt |
| gramophone_dunes_tweak | 5 | 3 | 3 | 4 | adopt |

---

## skein_of_geese — REVERT (tweak regressed spread)

- Tweak set: all 4 are the SAME crop — two peaks centered, lake band at bottom, goose-spiral
  climbing into sky. Only the colour grade differs (v1 warm peach dusk, v2 dark starry with orange
  cloud band, v3 pale misty pink, v4 pinker with geese wading). That is exactly the flagged failure
  mode: one crop, four colour grades. Spread 2 (was ~4 in original).
- Original set: genuinely varied vantages — v1 single peak above cloud-sea with oversized grey goose
  foreground, v2 S-chain of geese over cloud sea with flying leader, v3 chain walking over a ridge,
  v4 ground-level row of geese. Four word-distinguishable compositions ("the one where the geese
  walk", "the one with the single peak"). Spread ~4.
- No faces/text/photoreal in either set; style holds (flat gouache) in both.
- Verdict: revert. The vantage levers backfired here — the generator collapsed all four to one
  locked crop. If re-tweaked later, force per-variant camera (aerial / ground-level / through-the-
  clouds) rather than palette-only wording.

## dusk_wire_tweak — ADOPT (marginal; lock partially broken)

- Tweak set: core motif still locked (wire of black birds + star lights + moon + roofs), but the
  camera now varies: v1 high 3/4 diagonal wire, v2 high with balcony + flying bird, v3 true
  street-level look-up between two buildings (a vantage the original set entirely lacked), v4 high
  with roof ridge foreground. Remaining tell: moon side splits 2/2 (v1+v2 left, v3+v4 right), so
  "moon on the left" is not a unique hook.
- Original set: same eye-level crop in all 4, but richer prop hooks (twin lamp posts / dormer+lower
  lamp / flower box / TV antenna). Spread comparable to tweak (~2.5 each).
- Style holds (flat night gouache), no faces/text. Quality clean in both.
- Verdict: adopt. Tweak converts a pure prop-lock into a vantage-lock, which is a better foundation;
  if tweaked again, break the 2/2 moon-side split (force moon position or a unique foreground prop
  per variant).

## lantern_moths_tweak — REVERT (tweak made the lock WORSE)

- Tweak set: four near-identical images — crescent moon top-center, sea light-path center, moths
  mirror-symmetric left/right in every variant. Differences are wing-spot colour and moth count
  only. Spread 1 (was ~2). The game is unplayable: any description matches all four.
- Original set: same motif but moon placement/tilt varies (v1 huge centered ring-of-moths, v2 moon
  left with a moth perched on its horn, v3 colander/perforated lanterns, v4 tilted moon) — a few
  word hooks existed. Still weak, but strictly better than the tweak.
- No faces/text; style consistent in both.
- Verdict: revert. If this round is retried, the levers must hit composition, not multiplicity:
  vary horizon height, moon phase/position, or viewing angle (from below the sea, aerial ring).

## sleep_beds_tweak — ADOPT

- Tweak set: adds a ground band the original lacked — v1 seated back-view girl on a flowered hillock
  (faceless, rule-safe), v2 hillock + stone path, v3 path + shrubs under a symmetric bed grid, v4
  low angle with big dark leaf silhouettes in corners. Four foreground vantages → word-distinguishable
  ("the one with the girl", "the one seen from the path"). Spread ~3 (original ~2).
- Original set: sky-only crops; hooks were faint (v1 headboard intruding corner, v3 star-knot sparkles).
- Style flat illustration holds; no faces (v1 figure is a back view), no text. Quality clean.
- Verdict: adopt.

## windup_mice_tweak — ADOPT (rule breach cleared)

- Original set: RULE BREACH confirmed — mice have full faces (black bead eyes, open smiling mouths),
  dressed in vests, and the render is semi-photographic/3D, violating both the no-faces and
  illustrative-not-photographic clauses.
- Tweak set: breach cleared — mice are faceless profiles/silhouettes (ears, snouts, whiskers only),
  flat torn-paper collage style holds in all 4. Spread ~3: v3 is a genuine outdoor diagonal road
  vantage; v1/v2/v4 keep a clock-center crop but differ by background (station shelf / dark wall
  queue / quilt floor with flowers). No text; clock faces carry Roman numerals, which read as
  illustration not signage — acceptable.
- Verdict: adopt.

## gramophone_dunes_tweak — ADOPT (biggest improvement)

- Original set: zero verbal hooks, identical locked composition in all 4 (night sky, full moon
  top-right, torn streamer to the moon, gramophons on dunes). Spread ~1 — unplayable.
- Tweak set: lock broken — now daytime blue sky; the streamer becomes a field of looping ribbons/
  piano-roll tape whose colour and pattern differ per variant (v1 white/black ticked roll, v2
  red/sage/black bands, v3 multicolour loops, v4 thin mixed ribbons), and vantage varies (v1/v3
  high over the crowd, v2/v4 mid with dunes + grey mountains). Spread ~3.
- Style flat collage holds; no faces/text. Quality clean.
- Verdict: adopt.

---

## Cross-cutting notes

- The vantage levers worked for 4/6 rounds (dusk_wire, sleep_beds, windup_mice, gramophone_dunes)
  and backfired for 2 (skein_of_geese, lantern_moths), where the generator collapsed all four seeds
  to one crop regardless of wording.
- Multiplicity/scale wording did not produce usable spread anywhere; where it was the main lever
  (lantern_moths) the set is worst-of-show.
- No faces, no in-image text signage, no photoreal remaining in any tweak set except the original
  windup_mice (the breach being fixed). sleep_beds_tweak v1's figure is a back-view silhouette — legal.
- Residual tells to watch: dusk_wire_tweak moon-side 2/2 split; lantern_moths_tweak bilateral symmetry;
  skein_of_geese_tweak identical crop.