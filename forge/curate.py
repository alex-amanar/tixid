"""Curate forge/candidates.json -> ../prompts_pack2.json (the 25 accepted sets).

Curator decisions (2026-12-06, session after the first pack):
  drop seed_rising   (redundant with anchor_field: 'each one sprouting its own...')
  drop corridor_seas (third 'row of portals each opening onto X'; door_meadow covers doors)
  drop cog_teapot    (teacup motif overlaps teacup_orbit, which is stronger)
  drop island_moorings (balloon tethering overlaps balloon_ferry)
  drop window_drift  (third window core; window_river + window_garden kept)
Normalization: capitalize first letter, strip trailing '.' (generator joins core + ', ' + style).
Order: grouped by vein, veins alphabetical.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
DROP = {"seed_rising", "corridor_seas", "cog_teapot", "island_moorings", "window_drift"}

cands = json.loads((ROOT / "candidates.json").read_text(encoding="utf-8"))
old_ids = set()
for name in ("prompts.json", "prompts_tweak.json"):
    old_ids |= {p["id"] for p in json.loads((ROOT.parent / name).read_text(encoding="utf-8"))}

out = []
for c in sorted(cands, key=lambda c: (c["_vein"], c["id"])):
    if c["id"] in DROP:
        continue
    core = c["core"].strip().rstrip(".").strip()
    core = core[0].upper() + core[1:]
    assert c["id"] not in old_ids, c["id"]
    out.append({"id": c["id"], "core": core, "style": c["style"]})

assert len(out) == 25, f"expected 25, got {len(out)}"
(ROOT.parent / "prompts_pack2.json").write_text(
    json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote prompts_pack2.json: {len(out)} sets")
for p in out:
    print(f"  [{p['id']}] {p['core']}")
