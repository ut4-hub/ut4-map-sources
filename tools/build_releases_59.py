#!/usr/bin/env python3
"""Write docs/data/releases-59.json: which map paks are published for UE 5.9.

Reads the maps-<plat>-v2 releases of ut4-hub/ut4-install (needs `gh`, authenticated
via GH_TOKEN in CI). Pak names are <Map>-<Plat>NoEditor.pak with Plat Linux/Mac/Windows.
A missing release or one with no assets is recorded as an empty platform.
docs/app.js merges this with docs/data/status-59.json.
"""
import json, os, re, subprocess, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "data", "releases-59.json")
PLATS = (("linux", "Linux"), ("mac", "Mac"), ("win", "Windows"))

def assets(tag):
    r = subprocess.run(["gh", "release", "view", tag, "-R", "ut4-hub/ut4-install", "--json", "assets"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("warning: %s: %s" % (tag, r.stderr.strip()))
        return None
    return json.loads(r.stdout)["assets"]

def main():
    out = {"engine": "5.9", "platforms": {}}
    for plat, label in PLATS:
        tag = "maps-%s-v2" % plat
        a = assets(tag)
        if a is None:
            # keep the previous snapshot for this platform rather than dropping it on a transient error
            try: out["platforms"][plat] = json.load(open(OUT))["platforms"][plat]
            except Exception: out["platforms"][plat] = {"tag": tag, "maps": {}}
            continue
        maps = {}
        for x in a:
            m = re.match(r"(.+)-%sNoEditor\.pak$" % label, x["name"])
            if m: maps[m.group(1)] = x["size"]
        out["platforms"][plat] = {"tag": tag, "maps": dict(sorted(maps.items()))}
    try: old = json.load(open(OUT))
    except Exception: old = {}
    if old.get("platforms") == out["platforms"]:
        print("unchanged"); return
    out["generated_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1); f.write("\n")
    print({p: len(d["maps"]) for p, d in out["platforms"].items()})

if __name__ == "__main__":
    main()
