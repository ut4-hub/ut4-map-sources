#!/usr/bin/env python3
"""Fill missing catalog previews (docs/previews/<safe name>.jpg) and record where each one came from.

Sources, best first (per map):
  author-screenshot  the map's own level-summary screenshot (UTLevelSummary.Screenshot). Community maps:
                     decoded textures on the extraction host (mapport/mapsrc-out + mapport/extract). Stock maps: Epic's
                     uncooked LevelShots uasset on the stock-map host (PNG embedded in the uasset).
  ue59-client        best viewpoint shot of our UE 5.9 client checks on the client-check host (scored by luma, no void/black).
  utcc               the thumbnail fetch_previews.py took from utcustomcontent.com (kept as is).
A UTCC preview is replaced by an author screenshot only when that screenshot is clearly the author's own
(a map-specific texture whose name says screenshot/preview, not a reused stock LevelShot or a texture shared
by several maps); it never gets replaced by a ue59-client shot.

Decoding happens on the hosts (tools/preview_remote.py is piped over ssh; read-only there, Pillow needed in
PVLIB=/tmp/pvdecode/lib). Only small JPEGs come back. Output: docs/previews/*.jpg and
tools/cache/preview-sources.json ({safe name: source}); then build_catalog.main() regenerates maps.json
(m["preview"], m["preview_src"]). Re-runnable: existing author-screenshot / ue59-client previews are only
upgraded, never downgraded, so run it again whenever maps get built or extracted.

  build_previews.py [--only community,stock,client] [--keep DIR] [--dry-run]
Unreachable hosts are skipped with a warning.
"""
import io, json, os, re, shutil, subprocess, sys, tarfile, tempfile, collections
sys.path.insert(0, os.path.dirname(__file__))
import build_catalog as bc

HERE = os.path.dirname(os.path.abspath(__file__))
REMOTE = os.path.join(HERE, "preview_remote.py")
SRC_FILE = os.path.join(bc.CACHE, "preview-sources.json")
MODES = ("community", "stock", "client", "overview")
def host_of(mode):
    """ssh target per source (PREVIEW_SSH_COMMUNITY / _STOCK / _CLIENT): local/ut4-local.env, not in git"""
    if mode == "overview": mode = "community"
    return bc.local_settings("PREVIEW_SSH_" + mode.upper())["PREVIEW_SSH_" + mode.upper()]
RANK = {"map-overview": 0, "utcc": 1, "map-version": 1, "ue59-client": 2, "author-screenshot": 3}   # "map-version:<card>" = same map, other version/mode
SHOT_NAME = re.compile(r"screen|shot|preview|thumb|summary|menu|^ss[-_]", re.I)

def fetch(mode, keep):
    cmd = ["ssh", "-o", "ConnectTimeout=10", "-o", "BatchMode=yes", host_of(mode),
           "PVLIB=/tmp/pvdecode/lib python3 - " + mode]
    r = subprocess.run(cmd, stdin=open(REMOTE, "rb"), capture_output=True)
    if r.returncode != 0:
        print("warning: %s (%s) failed: %s" % (mode, host_of(mode), r.stderr.decode()[-300:].strip())); return None
    files, idx = {}, None
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as tf:
        for ti in tf:
            data = tf.extractfile(ti).read()
            if ti.name == "index.json": idx = json.loads(data)
            else: files[ti.name] = data
    if keep:
        os.makedirs(os.path.join(keep, mode), exist_ok=True)
        for n, d in files.items(): open(os.path.join(keep, mode, n), "wb").write(d)
    print("%s: %d images" % (mode, len(files)))
    return files, idx

def fetch_overview(names):
    """draw the geometry overview of the given mapsrc-out names on the extraction host (tools/overview_remote.py)"""
    cmd = ["ssh", "-o", "ConnectTimeout=10", "-o", "BatchMode=yes", host_of("overview"),
           "PVLIB=/tmp/pvdecode/lib python3 - " + " ".join(names)]
    r = subprocess.run(cmd, stdin=open(os.path.join(HERE, "overview_remote.py"), "rb"), capture_output=True)
    if r.returncode != 0:
        print("warning: overview failed: %s" % r.stderr.decode()[-300:].strip()); return None
    files, idx = {}, None
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as tf:
        for ti in tf:
            data = tf.extractfile(ti).read()
            if ti.name == "index.json": idx = json.loads(data)
            else: files[ti.name] = data
    print("overview: %d images, %d not drawn" % (len(files), len((idx or {}).get("missing", {}))))
    return files, idx

def main():
    args = sys.argv[1:]
    only = set(args[args.index("--only") + 1].split(",")) if "--only" in args else set(MODES)
    keep = args[args.index("--keep") + 1] if "--keep" in args else None
    dry = "--dry-run" in args
    maps = json.load(open(os.path.join(bc.SITE, "data", "maps.json")))["maps"]
    pdir = os.path.join(bc.SITE, "previews")
    srcs = bc.load(SRC_FILE, {})
    srcs = {k: v for k, v in srcs.items()}
    for fn in os.listdir(pdir):            # previews that predate this file came from fetch_previews.py
        if fn.endswith(".jpg") and fn[:-4] not in srcs: srcs[fn[:-4]] = "utcc"

    # name -> catalog entries (exact name first, then recorded variants / mapsrc names)
    exact, loose = collections.defaultdict(list), collections.defaultdict(list)
    for m in maps:
        exact[m["name"].lower()].append(m)
        for v in set(m.get("variants", []) + ([m["mapsrc"]["name"]] if m.get("mapsrc") else [])):
            if v.lower() != m["name"].lower(): loose[v.lower()].append(m)
    def entries(name):
        return exact.get(name.lower()) or loose.get(name.lower()) or []

    cand = {}   # safe name -> (source, jpeg bytes, detail, quality flag)
    def offer(m, source, data, detail, own=False):
        key = bc.safe_name(m["name"])
        if source + ":" + key in reject: return      # "ue59-client:<name>" rejects one source only
        cur = cand.get(key)
        if cur is None or RANK[source] > RANK[cur[0]]: cand[key] = (source, data, detail, own)

    reject = bc.load(os.path.join(bc.CACHE, "preview-reject.json"), {})   # {safe name: reason} checked by eye, never offered
    by_id = collections.defaultdict(list)
    for m in maps:
        if m.get("utcc"): by_id[str(m["utcc"])].append(m)
    got = {}
    for mode in ("community", "stock", "client"):
        if mode in only or (mode == "community" and "overview" in only): got[mode] = fetch(mode, keep)

    stock_files = (got.get("stock") or ({}, {}))[0]
    stock_idx = (got.get("stock") or ({}, {}))[1] or {}
    if got.get("community"):
        files, idx = got["community"]
        md5n = collections.Counter(v["md5"] for v in idx["files"].values())
        for fn, data in files.items():
            name = fn[:-4]; meta = idx["files"][fn]
            own = md5n[meta["md5"]] <= 2 and bool(SHOT_NAME.search(meta["asset"].rsplit("/", 1)[-1]))
            if md5n[meta["md5"]] > 6: continue      # one placeholder image reused by many maps
            for m in entries(name)[:1]: offer(m, "author-screenshot", data, meta["asset"], own)
        for uid, names in (idx.get("ids") or {}).items():     # catalog name != pak name: match by utcc id
            for m in by_id.get(uid, []):
                if bc.safe_name(m["name"]) in cand: continue
                nm = [n for n in names if n + ".jpg" in files and md5n[idx["files"][n + ".jpg"]["md5"]] <= 6]
                if nm: nm.sort(key=lambda n: (n.lower() != m["name"].lower(), n)); offer(m, "author-screenshot", files[nm[0] + ".jpg"], idx["files"][nm[0] + ".jpg"]["asset"], False)
        for name, why in idx.get("missing", {}).items():      # summaries that point at Epic's LevelShots
            if why.startswith("stock:") and "LS_%s.jpg" % why[6:] in stock_files:
                for m in entries(name)[:1]: offer(m, "author-screenshot", stock_files["LS_%s.jpg" % why[6:]], "LevelShots/" + why[6:], False)
    use = collections.Counter(s for lst in (stock_idx.get("maps") or {}).values() for s in {x for e in lst for x in e["shots"]})
    for name, lst in (stock_idx.get("maps") or {}).items():
        shots = [s for e in lst for s in e["shots"]]
        key = re.sub(r"^[A-Za-z]+-", "", name).lower()
        pick = [s for s in shots if key and key in s.lower()] or (shots if len(set(shots)) == 1 and use[shots[0]] == 1 else [])
        if pick and "LS_%s.jpg" % pick[0] in stock_files:
            for m in entries(name)[:1]:
                if m["bucket"] in ("epic", "repo"): offer(m, "author-screenshot", stock_files["LS_%s.jpg" % pick[0]], "LevelShots/" + pick[0], True)
    if got.get("client"):
        files, idx = got["client"]
        for fn, data in files.items():
            for m in entries(fn[:-4])[:1]: offer(m, "ue59-client", data, idx["files"][fn]["file"])

    if "overview" in only and got.get("community"):
        idx = got["community"][1]; dirs = {d.lower(): d for d in idx.get("dirs", [])}
        need = {}                                   # pak name -> catalog entries still without any picture
        for m in maps:
            key = bc.safe_name(m["name"])
            if key in cand or os.path.exists(os.path.join(pdir, key + ".jpg")) or key in reject: continue
            ns = list((idx.get("ids") or {}).get(str(m.get("utcc")), []))
            for n in [m["name"], (m.get("mapsrc") or {}).get("name")] + list(m.get("variants", [])):
                if n and n.lower() in dirs: ns.append(dirs[n.lower()])
            if ns: need.setdefault(ns[0], []).append(m)
        ov = fetch_overview(sorted(need)) if need else None
        if ov:
            for fn, data in ov[0].items():
                if "map-overview-pak:" + fn[:-4] in reject: continue      # drawn but judged unreadable by eye
                for m in need.get(fn[:-4], []): offer(m, "map-overview", data, "map-overview", False)
    stats = collections.Counter(); changes = []
    for m in maps:
        key = bc.safe_name(m["name"]); c = cand.get(key)
        if not c or key in reject: continue
        source, data, detail, own = c
        cur = srcs.get(key) if os.path.exists(os.path.join(pdir, key + ".jpg")) else None
        if cur is None or (cur == "utcc" and source == "author-screenshot" and own) or \
           (cur not in (None, "utcc") and RANK[source] > RANK[cur.split(":")[0]]):
            changes.append((key, source, detail, "replace" if cur else "new"))
            stats[(source, "replace" if cur else "new")] += 1
            if not dry:
                open(os.path.join(pdir, key + ".jpg"), "wb").write(data); srcs[key] = source
    # cards with no picture of their own: borrow the picture of the same map in another version/mode (list vetted by eye)
    vers = bc.load(os.path.join(bc.CACHE, "preview-versions.json"), {})
    names = {m["name"]: bc.safe_name(m["name"]) for m in maps}
    for card, sib in sorted(vers.items()):
        k, sk = names.get(card), names.get(sib)
        if not k or not sk or k in reject or (os.path.exists(os.path.join(pdir, k + ".jpg")) and srcs.get(k) != "map-overview") or not os.path.exists(os.path.join(pdir, sk + ".jpg")) or srcs.get(sk) == "map-overview": continue
        stats[("map-version", "new")] += 1
        if not dry:
            shutil.copyfile(os.path.join(pdir, sk + ".jpg"), os.path.join(pdir, k + ".jpg")); srcs[k] = "map-version:" + sib
    for k, v in sorted(stats.items()): print(k, v)
    if dry: return
    bc.dump(SRC_FILE, dict(sorted(srcs.items())))
    bc.main()

if __name__ == "__main__":
    main()
