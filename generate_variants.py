"""Generate 4 seed-variants per prompt from the tixid prompt pack via thenoise.

Usage: python generate_variants.py [prompts.json]
Writes images to generated/<prompt_id>/v<seed_index>.png and progress to generation_log.txt.
"""
import json
import random
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

BASE = "http://localhost:8000"
ROOT = Path(__file__).parent
OUT = ROOT / "generated"
LOG = ROOT / "generation_log.txt"
PROMPTS_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "prompts.json"
SEEDS = [101, 202, 303, 404]
TERMINAL_OK = {"completed"}


def api(method: str, path: str, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def log(msg: str):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    prompts = json.loads(PROMPTS_FILE.read_text(encoding="utf-8"))
    seeds = ([random.randint(1, 2**31 - 1) for _ in SEEDS]
             if "--random-seeds" in sys.argv else SEEDS)
    total = len(prompts) * len(seeds)
    done = 0
    for p in prompts:
        prompt = f"{p['core']}, {p['style']}"
        pdir = OUT / p["id"]
        pdir.mkdir(parents=True, exist_ok=True)
        for i, seed in enumerate(seeds, 1):
            dest = pdir / f"v{i}_s{seed}.png"
            if dest.exists() and dest.stat().st_size > 0:
                log(f"skip {p['id']} v{i} (exists)")
                done += 1
                continue
            t0 = time.time()
            try:
                job = api("POST", "/jobs/text2image", {"prompt": prompt, "seed": seed})
                job_id = job["id"]
                while True:
                    j = api("GET", f"/jobs/{job_id}")
                    if j["status"] not in ("queued", "running", "pending", "processing"):
                        break
                    time.sleep(1)
                dt = time.time() - t0
                if j["status"] in TERMINAL_OK:
                    with urllib.request.urlopen(f"{BASE}/jobs/{job_id}/content", timeout=120) as r:
                        dest.write_bytes(r.read())
                    done += 1
                    log(f"ok   {p['id']} v{i} seed={seed} in {dt:.1f}s ({done}/{total})")
                else:
                    log(f"FAIL {p['id']} v{i} seed={seed} status={j['status']} err={j.get('error')}")
            except Exception as e:  # noqa: BLE001 - log and continue the batch
                log(f"ERR  {p['id']} v{i} seed={seed}: {e}")
    log(f"batch finished: {done}/{total} images")


if __name__ == "__main__":
    main()
