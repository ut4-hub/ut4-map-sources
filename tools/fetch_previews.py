#!/usr/bin/env python3
"""One-time (resumable) preview fetcher. NOT run in CI.

For every catalog map with a UTCC id, fetch https://utcustomcontent.com/map/<id> once,
take the page's main screenshot (the html background-image), downscale to a ~480px
JPEG thumbnail with macOS `sips` and store it as docs/previews/<safe name>.jpg.
Results are cached in tools/cache/previews.json so reruns never refetch.

Polite: generic UA, 2 workers, delay between requests, robots.txt checked
(utcustomcontent.com/robots.txt currently returns 404 = no restrictions).
"""
import json, os, re, subprocess, sys, tempfile, time, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from build_catalog import safe_name, SITE, CACHE, load, dump

BASE = "https://utcustomcontent.com"
UA = "ut4-map-catalog-preview-fetcher/1.0 (one-time thumbnail fetch)"
DELAY = 0.7
IDX = os.path.join(CACHE, "previews.json")
lock = threading.Lock()

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def robots_ok():
    try:
        txt = get(BASE + "/robots.txt").decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code == 404          # no robots.txt = no restrictions
    # conservative: refuse if anything is disallowed for * that covers /map/ or /ct-image/
    ua_all, bad = False, False
    for line in txt.splitlines():
        l = line.split("#")[0].strip().lower()
        if l.startswith("user-agent:"): ua_all = l.endswith("*")
        elif ua_all and l.startswith("disallow:"):
            p = l.split(":", 1)[1].strip()
            if p == "/" or "/map" in p or "/ct-image" in p: bad = True
    return not bad

def thumb(raw, out):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "src.img"); open(src, "wb").write(raw)
        for q in (62, 50, 40, 30):
            subprocess.run(["sips", "--resampleWidth", "480", "-s", "format", "jpeg",
                            "-s", "formatOptions", str(q), src, "--out", out],
                           check=True, capture_output=True)
            if os.path.getsize(out) < 60_000: break

def work(m, idx):
    time.sleep(DELAY)
    key = str(m["utcc"]); out = os.path.join(SITE, "previews", safe_name(m["name"]) + ".jpg")
    try:
        html = get(f"{BASE}/map/{m['utcc']}").decode("utf-8", "replace")
        mt = re.search(r"background-image:url\((/ct-image/[^)]+)\)", html) or \
             re.search(r'content="(https://utcustomcontent\.com/ct-image/[^"]+)"', html)
        if not mt:
            res = {"status": "no-image"}
        else:
            time.sleep(DELAY)
            u = mt.group(1); u = u if u.startswith("http") else BASE + u
            thumb(get(u), out)
            res = {"status": "ok", "src": u, "bytes": os.path.getsize(out)}
    except Exception as e:
        res = {"status": "error", "error": str(e)[:200]}
    with lock:
        idx[key] = res
        dump(IDX, idx)
    return res["status"]

def main():
    if not robots_ok():
        sys.exit("robots.txt disallows fetching; stopping.")
    maps = json.load(open(os.path.join(SITE, "data", "maps.json")))["maps"]
    idx = load(IDX, {})
    todo = [m for m in maps if m.get("utcc") and str(m["utcc"]) not in idx
            and not os.path.exists(os.path.join(SITE, "previews", safe_name(m["name"]) + ".jpg"))]
    if len(sys.argv) > 1: todo = todo[:int(sys.argv[1])]
    print(len(todo), "to fetch")
    n = 0
    with ThreadPoolExecutor(2) as ex:
        for st in ex.map(lambda m: work(m, idx), todo):
            n += 1
            if n % 50 == 0: print(n, flush=True)
    from collections import Counter
    print(Counter(v["status"] for v in idx.values()))

if __name__ == "__main__":
    main()
