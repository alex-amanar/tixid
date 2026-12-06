# tixid

> New session? Read `HANDOFF.md` first — state, decisions, backlog.

A Dixit-like party game: each round, 4 AI illustrations are generated from one
prompt. One player picks a card and describes it; the others must pick that
same card from the 4 using only the words. Less rules, brand-new images
every time.

## The split

Two workstreams, one seam:

- **Production** (offline): the prompt pack, batch generation, QC and the
  image folders under `generated/`. Scripts: `generate_variants.py`
  (batch, resumable, model-agnostic), `make_sheets.py` (contact sheets for
  human review). The pack lives in `prompts.json` / `prompts_tweak.json`;
  the rules for writing good prompts are in `prompts.md` and
  `eval/SUMMARY.md` (chiefly: *invite variance in the wording* — multiplicity,
  viewpoint and scale cues — because seeds alone will not vary composition).
- **The game** (interactive): `server.py` + `web/index.html`. Hot-seat,
  one screen, zero-score sandbox. It treats `generated/` as the source of
  truth: every folder with ≥4 PNGs is a round, and the manifest
  (`GET /api/manifest`) is the contract between the two workstreams.

The game never knows which model made the art; production never knows how
the art is played. The fresh-round button is the only runtime contact:
the game server shells out to `generate_variants.py` with a random prompt
from the pack, so mid-session rounds are generated live (~3 min for 4).

## Run

```
.venv\Scripts\python.exe server.py            # game at http://localhost:8010
.venv\Scripts\python.exe generate_variants.py # offline batch, e.g. the whole pack
.venv\Scripts\python.exe generate_variants.py prompts_tweak.json
```

The game has its own venv (`.venv`, tixid-only — it no longer borrows
thenoise's): the server and generator are stdlib-only; Pillow (the one real
dependency, for `make_sheets.py`) lives there too. The thenoise image server
(`http://localhost:8000`) must be running for generation.

The game server binds all interfaces and prints two URLs on startup: the
tablet (guessers, 4-image grid) at `http://<host>:8010/` and the
storyteller (phone) at `http://<host>:8010/secret`. Open the `/secret` URL
on a phone on the same network; if the phone can't connect, allow Python
through the Windows firewall. Game state (phase, round, target, pawns) lives
server-side; a server restart returns the game to the setup screen.

UI strings ship in English and Romanian (`web/strings.js`); the header /
phone toggle switches live and the choice is remembered per device.

## Play (tablet, on the tabletop)

The game was redesigned 2026-12-05 for a tablet lying on a table, played in
person around the display. Flow per round:

0. **Setup**: the game asks how many players (1–8) and shows that many
   numbered, coloured pawns. The storyteller rotates per round.
1. **Secret**: the game picks one of the round's 4 images at random and shows
   it ONLY on the phone (`/secret`). The tablet already shows the full pack
   (guessers see all four eventually), but pawns only join once the
   storyteller taps done — so voting never starts before the clue.
2. **Describe**: the storyteller describes the image **out loud** — there is
   no text input; the words happen in the room.
3. **Guess**: the game displays all 4 images; each player drags their pawn
   onto the image they think was described (multi-touch: several players can
   drag at once).
4. **Reveal**: the described image is highlighted, pawns show ✓/✗, and the
   hit count is shown. Zero points anywhere — a sandbox for the words, not a
   ledger.
5. **next round →** opens the rating dialog: the table taps a 1–5 rating
   (+ optional note) for the round just played; submitting stores it in
   `eval/ratings.jsonl` — tagged with the prompt pack the round came from,
   the tuning signal for future pack revisions — and advances to the next
   round.
6. The **fresh round** button generates a new one live.

## Files

| path | what |
|---|---|
| prompts.json / prompts_tweak.json | the prompt pack (core + style per round) |
| prompts.md | pack rules + evaluation verdicts |
| generated/&lt;round&gt;/v*_s*.png | the art (4 seeds per round) |
| eval/ | rubric, per-round findings, contact sheets |
| eval/ratings.jsonl | playthrough ratings, append-only, one line per rating (ts, round, pack, rating, note) |
| generate_variants.py | batch generator (thenoise HTTP API) |
| make_sheets.py | 2x2 contact sheets for review |
| server.py | game server (stdlib) |
| web/index.html | tablet (guessers) UI |
| web/secret.html | phone (storyteller) UI |
| web/strings.js | en/ro UI strings + language toggle |
