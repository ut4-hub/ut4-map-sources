#!/usr/bin/env python3
"""One-time (resumable) preview fetcher for cards that carry a stevelois_url (the author's own page for the map).
For each such card without a picture: one request for the page, take its first og:image (the author's own picture),
one request for that image, downscale to a 480px JPEG like fetch_previews.py, origin "stevelois" in
tools/cache/preview-sources.json. Results cached in tools/cache/stevelois.json (never refetched).
Polite: generic UA, robots.txt checked (paths used must not be disallowed), 1.5 s between requests."""
import json, os, re, sys, time, urllib.request, urllib.robotparser
sys.path.insert(0, os.path.dirname(__file__))
from build_catalog import safe_name, SITE, CACHE, load, dump
from fetch_previews import thumb, UA
IDX = os.path.join(CACHE, "stevelois.json")
SRC = os.path.join(CACHE, "preview-sources.json")

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read()

def main():
    rp = urllib.robotparser.RobotFileParser("https://stevelois.com/robots.txt"); rp.read()
    maps = json.load(open(os.path.join(SITE, "data", "maps.json")))["maps"]
    idx, srcs = load(IDX, {}), load(SRC, {})
    for m in maps:
        u = m.get("stevelois_url"); key = safe_name(m["name"])
        out = os.path.join(SITE, "previews", key + ".jpg")
        if not u or os.path.exists(out) or u in idx: continue
        try:
            if not rp.can_fetch(UA, u): idx[u] = {"status": "robots"}; continue
            time.sleep(1.5)
            html = get(u).decode("utf-8", "replace")
            mt = re.search(r'property="og:image" content="(https://stevelois\.com/wp-content/uploads/[^"]+)"', html)
            if not mt or not rp.can_fetch(UA, mt.group(1)): idx[u] = {"status": "no-image"}; continue
            time.sleep(1.5)
            thumb(get(mt.group(1)), out)
            idx[u] = {"status": "ok", "src": mt.group(1)}; srcs[key] = "stevelois"
            print("ok", m["name"])
        except Exception as e:
            idx[u] = {"status": "error", "error": str(e)[:150]}
        dump(IDX, idx)
    dump(IDX, idx); dump(SRC, dict(sorted(srcs.items())))
    import build_catalog; build_catalog.main()

if __name__ == "__main__": main()
