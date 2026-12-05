"""Tixid hot-seat game server (stdlib only).

Serves the tablet page (web/index.html at /) and the phone storyteller page
(web/secret.html at /secret), exposes the round manifest derived from
generated/, owns the game phase machine server-side, and can kick off live
generation of a fresh round via generate_variants.py.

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
PROMPT_FILES = ("prompts.json", "prompts_tweak.json")

_fresh_lock = threading.Lock()
_fresh_job = {"status": "idle", "id": None, "error": None}

# In-memory game state: the server is the single source of truth for the phase
# machine, so the tablet (guessers) never shows the secret image and the phone
# only ever shows it. A restart returns to "setup" — fine for a hot-seat game.
_game_lock = threading.Lock()
_game = {"phase": "setup", "idx": 0, "count": 0, "target": None, "pawns": []}
IMAGES_PER_ROUND = 4  # scan_rounds() guarantees exactly four images per round
GAME_POSTS = ("/api/start", "/api/described", "/api/pawn", "/api/reveal", "/api/next")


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


def scan_rounds():
    rounds = []
    if not GEN.is_dir():
        return rounds
    for d in sorted(GEN.iterdir(), key=lambda p: p.stat().st_mtime):
        if not d.is_dir():
            continue
        imgs = sorted(d.glob("v*.png"))
        if len(imgs) < 4:
            continue
        sidecar = d / "prompt.txt"
        rounds.append({
            "id": d.name,
            "prompt": sidecar.read_text(encoding="utf-8") if sidecar.exists() else lookup_prompt(d.name),
            "images": [f"/api/img?path=generated/{d.name}/{i.name}" for i in imgs[:4]],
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
        else:
            _fresh_job.update(status="done")
    except Exception as e:  # noqa: BLE001
        _fresh_job.update(status="error", error=str(e))
    finally:
        tmp.unlink(missing_ok=True)


def _is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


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
        if card is not None and (not _is_int(card) or not 0 <= card < IMAGES_PER_ROUND):
            return (400, "bad card index")
        g["pawns"][i] = card
        return None
    if path == "/api/reveal":
        if g["phase"] != "guess":
            return (409, "not in the guess phase")
        if any(p is None for p in g["pawns"]):
            return (409, "every pawn must be placed first")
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
                threading.Thread(target=run_fresh, args=(round_id,), daemon=True).start()
            self._send(200, json.dumps(_fresh_job))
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
            self._send(err[0], json.dumps({"error": err[1]}))
        else:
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
