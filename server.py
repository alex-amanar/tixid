"""Tixid hot-seat game server (stdlib only).

Serves the tablet page (web/index.html at /) and the phone storyteller page
(web/secret.html at /secret), exposes the round manifest derived from
generated/, owns the game phase machine server-side, and can kick off live
generation of a fresh round via generate_variants.py. Playthrough ratings
(POST /api/rating) append to eval/ratings.jsonl, tagged with the prompt pack
each round came from - the tuning signal for future pack revisions. Every real
user action (phase moves, ratings, fresh generation) also appends one JSON line
to eval/game_log.jsonl and mirrors to stdout; polling endpoints stay silent.

Run:  python server.py [port]     (default 8010)
"""
import json
import random
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).parent
GEN = ROOT / "generated"
WEB = ROOT / "web"
PROMPT_FILES = ("prompts.json", "prompts_tweak.json", "prompts_pack2.json", "prompts_pack2_tweak.json", "prompts_pack2_tweak2.json")

_fresh_lock = threading.Lock()
_fresh_job = {"status": "idle", "id": None, "error": None}

# In-memory game state: the server is the single source of truth for the phase
# machine, so the tablet (guessers) never shows the secret image and the phone
# only ever shows it. A restart returns to "setup" — fine for a hot-seat game.
_game_lock = threading.Lock()
_game = {"phase": "setup", "idx": 0, "count": 0, "target": None, "pawns": []}
IMAGES_PER_ROUND = 4  # scan_rounds() guarantees exactly four images per round
GAME_POSTS = ("/api/start", "/api/described", "/api/pawn", "/api/reveal", "/api/next")

# Playthrough ratings: append-only JSONL, one line per submitted rating, tagged
# with the prompt pack the played round came from. The tablet's rating dialog
# gates the round end (reveal -> rating -> next), so every played round leaves
# a trace here for offline pack tuning.
RATINGS = ROOT / "eval" / "ratings.jsonl"
_ratings_lock = threading.Lock()

# Game progress log: append-only JSONL, one line per real user action that moves
# the phase machine (start / described / pawn / reveal / next), plus ratings and
# fresh-generation milestones. Polling endpoints (/api/state, /api/manifest) and
# page/image fetches are deliberately silent. Mirrored to stdout so a running
# server shows the game unfold live; eval/game_log.jsonl is the durable trace.
GAME_LOG = ROOT / "eval" / "game_log.jsonl"
_log_lock = threading.Lock()


def log_event(event, **fields):
    rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "event": event, **fields}
    line = json.dumps(rec, ensure_ascii=False)
    print(line, flush=True)
    try:
        with _log_lock:
            GAME_LOG.parent.mkdir(parents=True, exist_ok=True)
            with GAME_LOG.open("a", encoding="utf-8") as f:
                f.write(line + "\n")
    except OSError:
        pass  # a full/unwritable disk must not break the game


def _round_id_at(idx):
    """Which round a player is looking at for phase index idx (same mapping the
    pages use: rounds order, idx % len)."""
    rounds = scan_rounds()
    return rounds[idx % len(rounds)]["id"] if rounds else None


def prompt_pool():
    pool = []
    for name in PROMPT_FILES:
        for p in json.loads((ROOT / name).read_text(encoding="utf-8")):
            pool.append({"id": p["id"], "core": p["core"], "style": p["style"]})
    return pool


def lookup_prompt(round_id):
    for p in prompt_pool():
        if p["id"] == round_id:
            return f"{p['core']}, {p['style']}"
    return ""


def pack_of(round_id):
    """Which prompt pack file (by stem) defines this round id — the per-pack tag
    for ratings. Fresh rounds own their id, so they tag as "fresh"; a round id
    that matches no pack file (deleted/rename) tags as "unknown"."""
    rid = str(round_id)
    for name in PROMPT_FILES:
        try:
            for p in json.loads((ROOT / name).read_text(encoding="utf-8")):
                if p.get("id") == rid:
                    return Path(name).stem
        except (OSError, ValueError):
            continue  # a pack file being edited offline must not break rating
    return "fresh" if rid.startswith("fresh_") else "unknown"


def record_rating(body):
    """Validate one rating and append it to eval/ratings.jsonl.
    Returns None on success, or (http_status, error_message)."""
    rating = body.get("rating")
    rid = body.get("round")
    if not _is_int(rating) or not 1 <= rating <= 5:
        return (400, "rating must be an integer from 1 to 5")
    if not isinstance(rid, str) or not rid or len(rid) > 120:
        return (400, "round must be a non-empty string of at most 120 chars")
    note = body.get("note") or ""
    if not isinstance(note, str) or len(note) > 500:
        return (400, "note must be a string of at most 500 chars")
    rec = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "round": rid,
        "pack": pack_of(rid),
        "rating": rating,
        "note": note.strip(),
    }
    with _ratings_lock:
        RATINGS.parent.mkdir(parents=True, exist_ok=True)
        with RATINGS.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    log_event("rating", round=rec["round"], pack=rec["pack"],
              rating=rec["rating"], note=rec["note"])
    return None


# Order memoization for scan_rounds(): the pack order is shuffled ONCE per
# server process (a restart re-randomizes it), each round's image filenames are
# shuffled ONCE per round id, new round dirs append to the end of the remembered
# order, and vanished rounds are dropped lazily. Stability across calls is the
# point: the tablet grid positions, the phone's secret image, and state.target
# must all agree. Guarded by _scan_lock; lock order is _game_lock first, then
# _scan_lock — never the reverse.
_scan_lock = threading.Lock()
_pack_order = None  # list of round dir names, in the remembered (shuffled) order
_image_order = {}  # round dir name -> its four v*.png filenames, shuffled once per round


def scan_rounds():
    global _pack_order
    rounds = []
    if not GEN.is_dir():
        return rounds
    found = {}
    for d in GEN.iterdir():
        if not d.is_dir():
            continue
        names = sorted(i.name for i in d.glob("v*.png"))[:IMAGES_PER_ROUND]
        if len(names) < 4:
            continue
        found[d.name] = names
    with _scan_lock:
        present = set(found)
        if _pack_order is None:
            # first scan of this process: shuffle the pack order once and
            # remember it (a server restart re-randomizes)
            _pack_order = sorted(present)
            random.shuffle(_pack_order)
        else:
            # drop vanished rounds, append new ones at the end; never reorder
            _pack_order = [name for name in _pack_order if name in present]
            _pack_order.extend(sorted(present - set(_pack_order)))
        for name in _pack_order:
            if name not in _image_order or sorted(_image_order[name]) != found[name]:
                shuffled = list(found[name])
                random.shuffle(shuffled)
                _image_order[name] = shuffled
        for name in list(_image_order):
            if name not in found:
                del _image_order[name]
        order = list(_pack_order)
    for name in order:
        d = GEN / name
        sidecar = d / "prompt.txt"
        rounds.append({
            "id": name,
            "prompt": sidecar.read_text(encoding="utf-8") if sidecar.exists() else lookup_prompt(name),
            "images": [f"/api/img?path=generated/{name}/{f}" for f in _image_order[name]],
        })
    return rounds


def run_fresh(round_id):
    pool = prompt_pool()
    pick = random.choice(pool)
    pick["id"] = round_id  # fresh rounds get their own folder, never reuse a pack's
    tmp = ROOT / "sessions" / f"_fresh_{round_id}.json"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(json.dumps([pick]), encoding="utf-8")
    side = GEN / round_id
    side.mkdir(parents=True, exist_ok=True)
    (side / "prompt.txt").write_text(f"{pick['core']}, {pick['style']}", encoding="utf-8")
    try:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "generate_variants.py"), str(tmp), "--random-seeds"],
            capture_output=True, text=True, timeout=1800,
        )
        tail = (proc.stdout or proc.stderr or "").strip().splitlines()[-1:] or [""]
        if proc.returncode != 0:
            _fresh_job.update(status="error", error=tail[0])
            log_event("fresh_error", round=round_id, error=tail[0])
        else:
            _fresh_job.update(status="done")
            log_event("fresh_done", round=round_id)
    except Exception as e:  # noqa: BLE001
        _fresh_job.update(status="error", error=str(e))
        log_event("fresh_error", round=round_id, error=str(e))
    finally:
        tmp.unlink(missing_ok=True)


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _storyteller(g):
    """Player index whose pawn sits out this round — it cycles: idx % count."""
    return g["idx"] % g["count"] if g["count"] else -1


def _snapshot_locked():
    """Caller must hold _game_lock."""
    return {
        "phase": _game["phase"],
        "idx": _game["idx"],
        "count": _game["count"],
        "target": _game["target"],
        "pawns": list(_game["pawns"]),
        "fresh": dict(_fresh_job),
    }


def _snapshot():
    with _game_lock:
        return _snapshot_locked()


def _apply_game(path, body):
    """Advance the phase machine. Caller must hold _game_lock.
    Returns None on success, or (http_status, error_message)."""
    g = _game
    if path == "/api/start":
        # valid from setup, and doubles as a reset from any phase
        count = body.get("count")
        if not _is_int(count) or not 1 <= count <= 8:
            return (400, "count must be an integer from 1 to 8")
        g["phase"] = "secret"
        g["idx"] = 0
        g["count"] = count
        g["target"] = random.randrange(IMAGES_PER_ROUND)
        g["pawns"] = [None] * count
        return None
    if path == "/api/described":
        if g["phase"] != "secret":
            return (409, "not in the secret phase")
        g["phase"] = "guess"
        return None
    if path == "/api/pawn":
        if g["phase"] != "guess":
            return (409, "not in the guess phase")
        i, card = body.get("i"), body.get("card")
        if not _is_int(i) or not 0 <= i < g["count"]:
            return (400, "bad pawn index")
        if i == _storyteller(g):
            return (409, "the storyteller's pawn does not guess")
        if card is not None and (not _is_int(card) or not 0 <= card < IMAGES_PER_ROUND):
            return (400, "bad card index")
        g["pawns"][i] = card
        return None
    if path == "/api/reveal":
        if g["phase"] != "guess":
            return (409, "not in the guess phase")
        st = _storyteller(g)
        if any(p is None for k, p in enumerate(g["pawns"]) if k != st):
            return (409, "every guesser's pawn must be placed first")
        g["phase"] = "reveal"
        return None
    if path == "/api/next":
        if g["phase"] != "reveal":
            return (409, "not in the reveal phase")
        rounds = scan_rounds()
        if not rounds:
            return (409, "no rounds available")
        g["idx"] = (g["idx"] + 1) % len(rounds)
        g["target"] = random.randrange(IMAGES_PER_ROUND)
        g["pawns"] = [None] * g["count"]
        g["phase"] = "secret"
        return None
    return (404, "not found")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # quiet
        pass

    def _send(self, code, body, ctype="application/json"):
        if isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        if url.path == "/":
            self._send(200, (WEB / "index.html").read_text(encoding="utf-8"), "text/html; charset=utf-8")
        elif url.path == "/secret":
            self._send(200, (WEB / "secret.html").read_text(encoding="utf-8"), "text/html; charset=utf-8")
        elif url.path == "/strings.js":
            self._send(200, (WEB / "strings.js").read_text(encoding="utf-8"), "application/javascript; charset=utf-8")
        elif url.path == "/api/state":
            self._send(200, json.dumps(_snapshot()))
        elif url.path == "/api/manifest":
            self._send(200, json.dumps({"rounds": scan_rounds(), "fresh": _fresh_job}))
        elif url.path == "/api/img":
            q = urllib.parse.parse_qs(url.query)
            rel = (q.get("path") or [""])[0]
            target = (ROOT / rel).resolve()
            if not target.is_relative_to(GEN.resolve()) or target.suffix != ".png":
                self._send(403, json.dumps({"error": "forbidden"}))
                return
            try:
                self._send(200, target.read_bytes(), "image/png")
            except OSError:
                self._send(404, json.dumps({"error": "not found"}))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)
        if url.path == "/api/fresh":
            with _fresh_lock:
                if _fresh_job["status"] == "generating":
                    self._send(409, json.dumps({"error": "already generating"}))
                    return
                round_id = f"fresh_{time.strftime('%Y%m%d_%H%M%S')}"
                _fresh_job.update(status="generating", id=round_id, error=None)
                log_event("fresh_start", round=round_id)
                threading.Thread(target=run_fresh, args=(round_id,), daemon=True).start()
            self._send(200, json.dumps(_fresh_job))
        elif url.path == "/api/rating":
            body = self._read_json_body()
            if body is None:
                self._send(400, json.dumps({"error": "expected a JSON object"}))
                return
            err = record_rating(body)
            if err is not None:
                self._send(err[0], json.dumps({"error": err[1]}))
            else:
                self._send(200, json.dumps({"ok": True}))
        elif url.path in GAME_POSTS:
            self._game_post(url.path)
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def _read_json_body(self):
        """Parsed JSON object, {} for an empty body, or None if unparseable."""
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        raw = self.rfile.read(n) if n > 0 else b""
        if not raw:
            return {}
        try:
            body = json.loads(raw)
        except json.JSONDecodeError:
            return None
        return body if isinstance(body, dict) else None

    def _game_post(self, path):
        body = self._read_json_body()
        if body is None:
            self._send(400, json.dumps({"error": "expected a JSON object"}))
            return
        with _game_lock:
            err = _apply_game(path, body)
            snap = _snapshot_locked()
        if err is not None:
            log_event("reject", action=path, error=err[1],
                      **{k: body[k] for k in ("count", "i", "card") if k in body})
            self._send(err[0], json.dumps({"error": err[1]}))
            return
        fields = {"round": _round_id_at(snap["idx"])}
        if path == "/api/start":
            fields["count"] = snap["count"]
        elif path == "/api/pawn":
            fields["player"] = body.get("i")
            fields["card"] = body.get("card")
        elif path == "/api/reveal":
            fields["target"] = snap["target"]
            fields["pawns"] = snap["pawns"]
        log_event(path, **fields)
        self._send(200, json.dumps(snap))


def lan_ip():
    """Best-effort LAN address: ask the OS which local interface would route to
    8.8.8.8. A UDP connect sends no packets, so this never touches the network."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()


def main():
    (ROOT / "sessions").mkdir(exist_ok=True)
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8010
    srv = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    ip = lan_ip()
    print(f"tixid on http://localhost:{port}/  ({len(scan_rounds())} rounds)")
    if ip:
        print(f"tablet: http://{ip}:{port}/   storyteller phone: http://{ip}:{port}/secret")
    else:
        print("could not detect a LAN address - use the localhost URL above")
    srv.serve_forever()


if __name__ == "__main__":
    main()
