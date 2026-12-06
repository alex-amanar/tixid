# Tixid handoff

Read this first in a new session, then `README.md`, then `eval/SUMMARY.md`,
then `prompts.md`. Status as of 2026-12-05.

## The game (user's concept)

Dixit-like, less rules: per round, 4 illustrations are generated from ONE
prompt; the game shows ONE of them to the storyteller (on a phone), who
describes it out loud; the other players drag pawn tokens onto the image they
think was described on a tablet; reveal highlights the original and shows who
guessed right. Brand-new images each time. User's forks, decided 2026-12-05:
**split-screen two pages** (tablet `/` = guessers with the 4-image grid;
phone `/secret` = storyteller-only secret image — replaces pure hot-seat for
the describe step), **pre-baked packs + a "fresh round" button**,
**zero-score sandbox**, **tablet-on-a-tabletop UI** (voice description, pawn
drag-guessing, player count asked at game start). Guessers = total players − 1:
the storyteller cycles per round (`idx % count`) and that player's pawn sits out
(dimmed, unplayable; the server rejects its moves with 409). Pawns are
inline-SVG chess-pawn tokens (numbered, palette-colored, two-tone black/white
outline so they read on dark and light backgrounds), dragged free onto the
artwork with no snap-docking; reveal emphasis is e-ink-safe (heavy border +
"★ THE ONE" badge, muted wrong cards, glow + a 7-repeat 3-frame steps() pop on
correct pawns — the only sanctioned motion in the UI; no verdict badges). UI
strings are localized via
web/strings.js (en base + ro shipped, 34 keys each; EN/RO toggle persisted in
localStorage). The generation prompt is never rendered on a play surface.

## Architecture / the split

Seam = the filesystem. `generated/<round>/v*_s*.png` is the source of
truth; `server.py` derives the round manifest from it. Production (prompt
pack, batch gen, QC) writes folders; the game reads them. The fresh-round
button is the only runtime contact: game server shells out to
`generate_variants.py` with a random pack prompt and `--random-seeds`.

## What runs (and how to bring it back)

- **thenoise image server** on :8000 (user-started, currently krea2 turbo):
  from `C:\_play\thenoise`:
  `"C:\_play\thenoise\.venv\Scripts\python.exe" -m thenoise serve
  --dit .\models\krea2\diffusion_models\krea2_turbo_bf16.safetensors
  --vae .\models\krea2\vae\qwen_image_vae.safetensors
  --text-encoder .\models\krea2\text_encoders\qwen3vl_4b_bf16.safetensors
  --host 127.0.0.1 --port 8000`
  Models on disk: anima, krea2 (in use), mage_flow, qwen_image21.
  **flux-klein is NOT downloaded** (see backlog). ~40-44 s/image at 1024²,
  8 steps, sequential queue.
- **game server** on :8010 (stdlib only, any python 3.9+), run from tixid's
  own venv — never thenoise's:
  `C:\_play\tixid\.venv\Scripts\python.exe C:\_play\tixid\server.py 8010` →
  tablet `http://<host>:8010/`,
  storyteller phone `http://<host>:8010/secret`. API: `GET /api/manifest`,
  `GET /api/img?path=generated/...`, `GET /api/state`, `POST /api/fresh`
  (409 while generating), and the phase actions `POST /api/start`,
  `/api/described`, `/api/pawn`, `/api/reveal`, `/api/next` (409 on
  wrong-phase), plus `POST /api/rating` (append-only playthrough ratings in
  `eval/ratings.jsonl`: ts, round, pack, rating 1–5, note; pack = the prompt
  file the round id came from, so ratings aggregate per pack for tuning).
  Pack order AND each pack's image order are randomized
  server-side once per process (memoized so every page sees the same order;
  restart re-randomizes; fresh rounds append at the end). Phase state
  (setup/secret/guess/reveal, idx, count,
  target, pawns) is server-side under a lock; pages poll it and re-render
  only on change; a restart resets to setup.

**Windows gotcha:** killing a session's background shell can orphan its
python child; two `server.py` processes silently double-bind :8010
(SO_REUSEADDR). If state looks ghosted, kill all:
`Get-CimInstance Win32_Process | ? { $_.CommandLine -like '*tixid\server.py*' } | % { Stop-Process -Id $_.ProcessId -Force }`
then start one. Same for stray thenoise serves. Also: PowerShell 5.1
`Invoke-WebRequest` needs `-UseBasicParsing` in non-interactive shells.

## Inventory (generated/)

58 round folders: 10 pack rounds (`prompts.json`), 4 pack-1 tweak rounds
(`prompts_tweak.json`), 3 live `fresh_*` rounds, 25 pack-2 rounds
(`prompts_pack2.json`), 13 pack-2 tweak rounds (`prompts_pack2_tweak.json`),
3 pack-2 tweak2 rounds (`prompts_pack2_tweak2.json`). Every folder = one round
= 4 PNGs (pack rounds use seeds 101/202/303/404; fresh use random).
`eval/sheets/` has 2×2 contact sheets per round for review. Best-version map
for the pack-2 concepts: `eval/SUMMARY.md` pack-2 section.

## Hard-won rules (do not regress)

1. **Variance is invited by the wording, not the seed.** A core naming one
   centred object (door, lighthouse) collapses all seeds onto one
   composition; cores with multiplicity + viewpoint/scale cues let seeds
   vary (measured: door_meadow spread 1→4 after tweak). Any new prompt must
   carry such a cue. Full verdicts: `eval/SUMMARY.md`, per-tile: `eval_a/b/c.md`.
   **Refinement 2026-12-06 (pack 2):** a FORCED single vantage ("seen from
   directly above") homogenizes the crop across seeds — vantage standardizes,
   it doesn't invite variance; scale/size/state/depth diversity does
   (anchor_field spread 3, fish_spire 1→4). Over-constraining (multiplicity +
   forced vantage + fixed motif) can collapse worse than the plain core
   (skein_of_geese 3→2, lantern_moths 2→1 — reverted). "Faceless" in the core
   is sanctioned vocabulary that clears face breaches. Details:
   `eval_a2/b2/c2/d2/e2/f2.md`, `eval/my_notes2.md`.
2. Fresh rounds must own their folder id (`fresh_<ts>`) or the resumable
   generator skips them as "exists" (`generate_variants.py` skips existing
   files — that's a feature for batches, a trap for fresh rounds; the server
   now rewrites the picked prompt's id and writes a `prompt.txt` sidecar).
3. `sessions/` must exist (server creates it now).
4. Style clauses work well on krea2 (gouache/ink/riso/collage all held, no
   photoreal slip, no in-image text). Keep style clauses in the pack.
5. **The play tablet's e-ink panel is color but muted** (2026-12-06): colors
   render desaturated with low variance between them, so hue-only state
   distinctions (gold vs gray stars) wash out to invisible. Carry state by
   luminance, glyph shape (☆ vs ★), weight and heavy borders instead — never
   hue alone. The rating dialog is the reference implementation: solid black
   backdrop/box, 3px white border, white text, outline→filled stars, white
   submit button. Apply the same lens to any future play-surface UI.

## Backlog, in priority order

1. **Playtest** (user, hot-seat at :8010) — in progress. Taste calls
   resolved 2026-12-05: hand_lanterns stays as-is (eerie is a feature);
   figures allowed as faceless silhouettes — pack rule is now **"no faces,
   silhouettes ok"** (applies to the forge and all future prompts).
2. **Prompt forge**: subagents draft new cores per style-vein following the
   variance rule; curator (me/user) accepts. Output → prompts.json.
   **Run 1 done 2026-12-06**: six vein-drafters → `forge/draft_*.json` (30
   candidates), curated 30→25 into `prompts_pack2.json` (+ 13 `_tweak`,
   3 `_tweak2` revisions; all registered in server.py). Scripts:
   `forge/merge_drafts.py`, `forge/curate.py`. Outcome: every concept has a
   validated best version (14 original / 9 tweak / 2 tweak2). Restart the
   :8010 server to sample the new packs in fresh rounds.
3. **Model bake-off**: qwen_image21 is on disk; flux2-klein needs
   `scripts/download.py` (verify exact model flag in thenoise repo).
   Compare style adherence + seed variance per model; pack should record
   which model each round looks best on.
4. **Auto-QC**: evaluator subagents score fresh rounds against `eval/RUBRIC.md`
   and flag near-duplicate quads (the 2v2-orientation tell pattern).
5. UI polish ideas (post tablet-redesign): per-round timer, card zoom on
   tap, keyboard picks, pawn names instead of numbers, cumulative scoring /
   session leaderboard only if the user ever wants it.
6. LAN/online multiplayer: not planned; hot-seat chosen. Don't build speculatively.

## Working agreements for sessions

- This repo is small on purpose; keep new docs here, not scattered.
- Prefer granular commits (one logical change per commit); squash only on request.
- Generation is slow (≈44 s/image, sequential): batch it, run in background,
  do docs/eval while it cooks.
- Don't inline big file contents in replies; read files on demand.
- The user owns taste/rules; code is ours.
