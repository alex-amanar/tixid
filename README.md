# tixid

<p align="center">
<img src="eval/sheets/balloon_ferry.png" width="760" alt="balloon_ferry: four takes on striped hot-air balloons moored to a pier above the clouds">
<br>
<em>balloon_ferry — one prompt, four seeds. One of these four is the secret card.</em>
</p>

**A Dixit-like party game whose artwork is born fresh every round.** Each round,
four illustrations are generated from a single prompt. The storyteller sees one
of them, in secret, on their phone — and describes it out loud. Everyone else
drags pawn tokens onto the image they think was described. Few rules, no
scoreboard, new art every time.

> New session? Read `HANDOFF.md` first — state, decisions, hard-won rules,
> backlog.

## How a round goes

1. **Setup** — the game asks how many players (1–8) and shows that many
   numbered, coloured pawns. The storyteller rotates per round.
2. **Secret** — one of the round's four images is shown *only* on the
   storyteller's phone (`/secret`). Guessers see the tablet grid, but pawns
   only join once the storyteller taps done — voting never starts before the
   clue.
3. **Describe** — the storyteller describes the image **out loud**. There is no
   text input; the words happen in the room.
4. **Guess** — the tablet shows all four images; each player drags their pawn
   onto the one they think was described. Multi-touch: several players drag at
   once.
5. **Reveal** — the described image is highlighted, correct pawns pop, wrong
   ones mute. Zero points anywhere: a sandbox for the words, not a ledger.
6. **Rate & advance** — "next round →" opens the rating dialog (1–5 + optional
   note, tagged with the prompt pack); submitting it advances the round. The
   **fresh round** button generates a brand-new round live (~3 min for four).

## The split

Two workstreams, one seam — the filesystem:

- **Production** (offline): the prompt packs (`prompts*.json`), the batch
  generator (`generate_variants.py`, resumable, model-agnostic), contact sheets
  for human review (`make_sheets.py`), and the rubrics in `eval/`. The rules
  for writing prompts live in `prompts.md` and `eval/SUMMARY.md` — chiefly:
  *invite variance in the wording* (multiplicity, viewpoint, scale cues),
  because seeds alone will not vary composition.
- **The game** (interactive): `server.py` owns the phase machine server-side;
  the tablet (`web/index.html`) never shows the secret image and the phone
  (`web/secret.html`) only ever shows it. Every folder under `generated/` with
  ≥4 PNGs is a round; the manifest is the contract between the two workstreams.

The game never knows which model made the art; production never knows how the
art is played. The fresh-round button is the only runtime contact: the game
server shells out to the generator with a random prompt from the pack.

Play traces land in append-only JSONL: `eval/ratings.jsonl` (the tuning signal
per prompt pack) and `eval/game_log.jsonl` (every real user action, polling
excluded) — so the game improves while you play.

## Run

```
.venv\Scripts\python.exe server.py            # game at http://localhost:8010
.venv\Scripts\python.exe generate_variants.py # offline batch, e.g. the whole pack
.venv\Scripts\python.exe generate_variants.py prompts_tweak.json
```

The game has its own venv (`.venv`, tixid-only): server and generator are
stdlib-only; Pillow (for `make_sheets.py`) lives there too. Generation needs
the thenoise image server on `http://localhost:8000`.

The server binds all interfaces and prints two URLs on startup: the tablet
(guessers) at `http://<host>:8010/` and the storyteller phone at
`http://<host>:8010/secret`. If the phone can't connect, allow Python through
the Windows firewall. A server restart returns the game to setup — fine for a
hot-seat game.

## At the table

The UI is built for a tablet lying on the tabletop: big touch targets, no
hover-dependent state, and an e-ink-safe reveal (heavy borders, a sanctioned
7-repeat steps() pop — nothing smooth, because e-paper panels ghost). The
play tablet's panel is colour but muted, so the UI carries state by luminance
and glyph shape (☆ vs ★), never hue alone — see `HANDOFF.md` rule 5.

UI strings ship in English and Romanian (`web/strings.js`); the header toggle
switches live and the choice is remembered per device.

## Files

| path | what |
|---|---|
| prompts*.json | the prompt packs (core + style per round) |
| prompts.md, eval/SUMMARY.md | pack rules + evaluation verdicts |
| generated/&lt;round&gt;/v*_s*.png | the art (4 seeds per round) |
| eval/ | rubric, per-round findings, contact sheets, ratings.jsonl, game_log.jsonl |
| generate_variants.py | batch generator (thenoise HTTP API) |
| make_sheets.py | 2x2 contact sheets for review |
| server.py | game server (stdlib), phase machine + logging |
| web/index.html | tablet (guessers) UI |
| web/secret.html | phone (storyteller) UI |
| web/strings.js | en/ro UI strings + language toggle |