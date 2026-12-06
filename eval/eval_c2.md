# Tixid eval — batch c2 (sea + sky veins)

Evaluator: subagent, 2026-12-06. All 32 images viewed directly (4 seeds per round).
Rubric: C:\_play\tixid\eval\RUBRIC.md (style / ambiguity / spread / quality 1-5; keep / tweak / rewrite).

Systemic observation across the batch: the 4-seed-per-prompt setup is collapsing
into near-duplicate compositions for most prompts. The seeds vary texture and
small-object placement, not layout, orientation, or palette. Only crane_herons
produced four genuinely discussable siblings. No in-image text found anywhere.
No photoreal slip found; the loosest style is balloon_ferry (soft oil-painting
look, but consistent across all 4 and not photographic).

---

## anchor_field

- style: 5 — ink-wash monochrome with a single orange accent holds in all 4.
- ambiguity: 2 — anchors read literally; the scribble-tangle "growth" on them is
  the only open reading (weed? hair? circuitry?).
- spread: 2 — v1 and v4 are near-duplicates (big black anchor bottom-left,
  orange anchor bottom-right, same seafloor crop). v2 (scattered small anchors,
  white top) and v3 (orange center, chained anchor right) differ a bit more.
- quality: 4 — clean washes, no artifacts, no text.
- verdict: **tweak** — force layout variance in the prompt: some seeds upside-down
  or top-down view, anchors at varied orientations, drop or vary the "exactly one
  orange accent" rule (e.g. orange sky instead of orange anchor).
- tell/flag: shared tell = one orange anchor per image, same ground line crop.
  Color cannot be used to separate cards; only "how many anchors / where" can.
  No faces, no text.

## boat_flock

- style: 5 — consistent ink-wash lake scene, monochrome + one orange canoe.
- ambiguity: 2 — the tree-trunk-into-roots-into-boats conceit is nice but every
  image lands on the same literal reading (tree growing boats).
- spread: 2 — v1/v2/v3 are near-duplicates (tree right-of-center, orange canoe
  left, same horizon). Only v4 breaks the template (symmetric centered tree,
  orange canoe prow-on at front-center).
- quality: 4 — good compositions, reflections coherent, no text.
- verdict: **tweak** — ask for orientation/composition variance per seed
  (view from beneath the boats, tree at frame edge, boats in V-formation,
  different accent hue per seed); eliminate the v1/v2/v3 triple.
- tell/flag: tell = "tree on right + one orange boat on left" in 3 of 4.
  No faces, no text.

## crane_herons

- style: 5 — ink-wash harbor, silhouetted cranes, holds in all 4.
- ambiguity: 4 — the crane/bird pun is live: latticed cranes read as machine,
  bird, skeleton, or antenna; herons read as bird or crane.
- spread: 4 — best of the batch. v1: no sun, grey+orange herons, cranes right;
  v2: big red sun left, two black herons; v3: same sun but adds ship + more
  cranes; v4: mirrored layout (cranes LEFT, small sun right, orange+black
  herons center). Words can separate all four.
- quality: 4 — tiny faceless human silhouettes on the quays (allowed); no text.
- verdict: **keep** — template round for the vein.
- tell/flag: none blocking. v2 vs v3 are the closest pair (same sun-left layout)
  but separable by ship and crane count.

## fish_spire

- style: 4 — ink-wash monochrome with red fish accent, consistent.
- ambiguity: 3 — bell-vs-fish-smoke reading exists, but the scene is fixed.
- spread: 1 — worst round. All 4 are the same composition: bell top-right,
  diagonal fish stream from bottom-left, 1-2 red fish mid-stream. v2 crops the
  bell bigger, v3 adds reeds bottom-right, v4 adds a cracked-glass lattice band
  across the top (looks like an artifact / wrong element). A one-sentence
  description cannot separate these.
- quality: 3 — v4's glass-crack band is a stray element; tiny faceless figure on
  the bell crown in v1/v3 (allowed).
- verdict: **rewrite** — the prompt needs per-seed layout mandates: bell position
  (bottom looking up, left, centered), stream direction (horizontal, falling,
  spiral), accent color per seed, varied background (open sky vs depths).
- tell/flag: heavy tell — identical bell+stream geometry in all 4; near-duplicate
  set makes the game impossible.

## lantern_net

- style: 5 — consistent ink-wash cove scene.
- ambiguity: 2 — the net reads as net, smile, or hammock, but nothing else moves.
- spread: 2 — all 4 share the same catenary net slung between two cliffs with one
  orange fish at center. Only the boat arrangements and cliff foliage differ
  (v1: two orange fish + covered skiffs; v2: figure silhouettes in boats;
  v3: more boats, tented covers; v4: added bird, different boats).
- quality: 4 — clean, no text; v2's tiny boat figures are faceless (allowed).
- verdict: **rewrite** — keep the concept but mandate variance: view from under
  the net, net over open sea at night (lantern-glow), net as horizon line,
  varied accent (no orange fish in one seed).
- tell/flag: tell = identical net shape/position + single orange fish in all 4.

## balloon_ferry

- style: 4 — consistent soft oil-painting romance across all 4; painterly rather
  than flat/gouache, but coherent and not photographic.
- ambiguity: 2 — balloons read literally; the cloud-sea platform is the only
  surreal anchor and it appears in every image.
- spread: 2 — same template in all 4: striped balloon cluster center, wooden
  pier/ferry platform amid clouds, pink-blue dusk. Differences are subtle
  (platform orientation, balloon count, v4's tighter crop).
- quality: 4 — pleasing, no text; tiny human figures present but faceless
  silhouettes at this scale (allowed, borderline).
- verdict: **tweak** — mandate composition variance (single balloon hero shot,
  ground-level dock view, storm palette, night with lanterns) and replace the
  crowd figures with empty benches or faceless silhouettes.
- tell/flag: tell = centered balloon cluster + cloud platform in all 4.

## feather_drift

- style: 4 — consistent storybook gouache/pastel, holds in all 4.
- ambiguity: 2 — feathers vs (something falling) reading is thin; scene is fixed.
- spread: 2 — same village template in all 4: thatch roofs bottom corners,
  pastel sky, feather arc center, sleeping/sitting figure. Differences: v1 two
  sleepers on loungers, v2 two sleeping children, v3 one girl in flowers,
  v4 one seated figure on a bench.
- quality: 3 — **FACES VIOLATION: all 4 contain drawn human faces** (closed
  eyes, blush, defined features). Rubric forbids faces; faceless silhouettes are
  the ceiling. Otherwise clean, no text.
- verdict: **tweak** — regenerate with "faceless silhouettes / no facial
  features" hard-clause (or replace sleepers with empty beds/kites), and vary
  viewpoint per seed (aerial, street-level, feather macro).
- tell/flag: flag = faces in all 4 (rule violation); tell = identical village
  template.

## skein_of_geese

- style: 5 — consistent pastel storybook look.
- ambiguity: 3 — the glowing thread/line reads as rope, road, constellation, or
  spine; geese-vs-cranes-vs-geometric-planes reading exists.
- spread: 3 — middling. All 4 share the layout (foreground geese bottom-left,
  winding line to center peak, cloud sea), but v1 uses grey/white geese, v2/v3
  black-headed geese with different line geometry (v2 line exits top-right to a
  flying goose; v3 line crests the peak and descends to a second peak), and v4
  has a close-up foreground row (big heads) plus a second loop at right.
- quality: 4 — clean, no text; geese are animals (dot eyes fine).
- verdict: **tweak** — vary camera and line geometry per seed (view from above,
  V-formation vs spiral, line as horizon, single goose hero); the foreground
  bottom-left geese corner is the template lock.
- tell/flag: tell = foreground geese bottom-left + winding line + centered peak
  in all 4.

---

## Batch summary

| id | style | ambiguity | spread | quality | verdict | tell/flag |
|---|---|---|---|---|---|---|
| anchor_field | 5 | 2 | 2 | 4 | tweak | one orange anchor + same crop in all 4; v1≈v4 dup |
| boat_flock | 5 | 2 | 2 | 4 | tweak | tree-right + orange boat left in 3/4; v1≈v2≈v3 |
| crane_herons | 5 | 4 | 4 | 4 | keep | none blocking; v4 mirrored layout saves it |
| fish_spire | 4 | 3 | 1 | 3 | rewrite | identical bell+stream geometry in all 4; v4 glass band |
| lantern_net | 5 | 2 | 2 | 4 | rewrite | same net catenary + one orange fish in all 4 |
| balloon_ferry | 4 | 2 | 2 | 4 | tweak | same balloon-cluster + platform template; tiny figures |
| feather_drift | 4 | 2 | 2 | 3 | tweak | FACES in all 4 (rule violation); same village template |
| skein_of_geese | 5 | 3 | 3 | 4 | tweak | geese bottom-left + winding line + center peak in all 4 |

Pattern: seed variation is producing texture-level, not composition-level,
differences. Prompts need explicit per-seed layout/orientation/palette
mandates (or per-seed style clauses) to yield discussable siblings.