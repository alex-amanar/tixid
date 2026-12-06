"""Merge forge/draft_*.json into one candidate list; validate + report.

Usage: python merge_drafts.py            -> writes forge/candidates.json (all valid)
Prints a compact per-vein table: id, core word count, duplicate flags.
Existing pack ids are checked for collisions too.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
EXISTING = ROOT.parent  # tixid root holds prompts.json / prompts_tweak.json

def load_pack(name):
    p = ROOT.parent / name
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))

old_ids = {p["id"] for p in load_pack("prompts.json")} | {p["id"] for p in load_pack("prompts_tweak.json")}

candidates = []
problems = []
for f in sorted(ROOT.glob("draft_*.json")):
    vein = f.stem.replace("draft_", "")
    try:
        entries = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        problems.append(f"{f.name}: PARSE FAIL {e}")
        continue
    if not isinstance(entries, list):
        problems.append(f"{f.name}: not a list")
        continue
    for e in entries:
        issues = []
        if not isinstance(e, dict):
            problems.append(f"{f.name}: entry not an object")
            continue
        for key in ("id", "core", "style"):
            if not isinstance(e.get(key), str) or not e[key].strip():
                issues.append(f"missing/bad {key}")
        cid = e.get("id", "?")
        if not re.fullmatch(r"[a-z0-9_]+", cid):
            issues.append("id not snake_case")
        if cid in old_ids:
            issues.append("id collides with existing pack")
        wc = len(e.get("core", "").split())
        if wc < 8 or wc > 32:
            issues.append(f"core length {wc}w (want 8-32)")
        if issues:
            problems.append(f"{f.name}::{cid}: {'; '.join(issues)}")
        e["_vein"] = vein
        candidates.append(e)

# duplicate ids within the new batch
seen = {}
for c in candidates:
    seen.setdefault(c.get("id"), []).append(c["_vein"])
dupes = {k: v for k, v in seen.items() if len(v) > 1}

(ROOT / "candidates.json").write_text(
    json.dumps(candidates, indent=1, ensure_ascii=False), encoding="utf-8")

print(f"candidates: {len(candidates)}  problems: {len(problems)}  dup ids: {dupes or 'none'}")
for c in candidates:
    print(f"  [{c['_vein']}] {c.get('id')}: {c.get('core', '')[:90]}")
for p in problems:
    print("PROBLEM:", p)
