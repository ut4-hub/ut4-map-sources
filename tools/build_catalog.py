#!/usr/bin/env python3
"""Regenerate docs/data/maps.json from README.md + cached data.

Inputs (all local, no network):
  README.md                      the catalog tables (source of truth)
  tools/cache/converted.json     snapshot of reconstructed maps + audit verdict
  tools/cache/releases.json      snapshot of released map paks per platform
  tools/cache/utcc-sizes.json    UTCC pak sizes by UTCC id (from the download manifest of the extraction host)
  tools/cache/preview-sources.json  where each preview came from (build_previews.py)
  tools/cache/previews.json      preview fetch index (written by fetch_previews.py)
  docs/previews/*.jpg            committed thumbnails

Optional refresh of the snapshots (needs ssh / gh access, run by hand):
  build_catalog.py --snapshot-converted  read-only ssh to the conversion host (SNAPSHOT_SSH in local/ut4-local.env)
  build_catalog.py --snapshot-releases   gh release view on ut4-hub/ut4-install
"""
import glob, json, os, re, shlex, subprocess, sys, datetime, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
CACHE = os.path.join(ROOT, "tools", "cache")
SITE = os.path.join(ROOT, "docs")


def local_settings(*need):
    """real hosts/paths of the maintainers: KEY=VALUE lines of local/ut4-local.env (git-ignored; template local/ut4-local.env.example) or $UT_LOCAL_ENV; the
    process environment wins.  Stops with a clear message when the file or a needed key is missing."""
    import shlex
    f = os.environ.get("UT_LOCAL_ENV") or os.path.join(ROOT, "local", "ut4-local.env")
    env = {}
    if os.path.isfile(f):
        for line in open(f):
            for t in shlex.split(line, comments=True):
                if "=" in t:
                    k, v = t.split("=", 1); env[k] = v
    for k in list(env) + list(need):
        if os.environ.get(k): env[k] = os.environ[k]
    miss = [k for k in need if not env.get(k)]
    if miss:
        raise SystemExit("%s: %s not set; put %s in %s (copy local/ut4-local.env.example; it is not in git) or in the environment"
                         % (os.path.basename(sys.argv[0]), ", ".join(miss), "it" if len(miss) == 1 else "them", f))
    return env

def safe_name(name):
    return re.sub(r"[^A-Za-z0-9._-]", "_", name)

def load(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return default

def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False, sort_keys=False)
        f.write("\n")

# ---------------------------------------------------------------- snapshots
def snapshot_converted():
    L = local_settings("SNAPSHOT_SSH", "SNAPSHOT_RECOVERED_DIR", "SNAPSHOT_RESULTS_TSV")
    def ssh(cmd):
        return subprocess.run(["ssh", "-o", "ConnectTimeout=10", L["SNAPSHOT_SSH"], cmd],
                              check=True, capture_output=True, text=True).stdout
    dirs = [l.strip() for l in ssh("ls " + shlex.quote(L["SNAPSHOT_RECOVERED_DIR"])).splitlines() if l.strip()]
    tsv = ssh("cat " + shlex.quote(L["SNAPSHOT_RESULTS_TSV"])).splitlines()
    verdicts = {}
    for line in tsv[1:]:
        c = line.split("\t")
        # header omits the verdict column; rows are: map, structural, qa_collision,
        # reach_fail, nodes_nofloor, stairs_fail, grid_passthrough, grid_hover,
        # fidelity_unresolved, VERDICT, wall_s, timestamp
        if len(c) >= 10:
            verdicts[c[0]] = c[9]
    maps = {d: verdicts.get(d, "UNAUDITED") for d in dirs}
    dump(os.path.join(CACHE, "converted.json"),
         {"snapshot": datetime.date.today().isoformat(), "maps": maps})

def snapshot_releases():
    out = {"snapshot": datetime.date.today().isoformat(), "platforms": {}}
    for plat, tag in (("linux", "maps-linux-v1"), ("mac", "maps-mac-v1"), ("win", "maps-win-v1")):
        r = subprocess.run(["gh", "release", "view", tag, "-R", "ut4-hub/ut4-install",
                            "--json", "assets"], check=True, capture_output=True, text=True)
        names = {}
        for a in json.loads(r.stdout)["assets"]:
            m = re.match(r"(.+)-(?:Linux|Mac|Windows)NoEditor\.pak$", a["name"])
            if m:
                names[m.group(1)] = {"asset": a["name"], "size": a["size"]}
        out["platforms"][plat] = {"tag": tag, "assets": names}
    dump(os.path.join(CACHE, "releases.json"), out)

# ---------------------------------------------------------------- README
GT_ALIAS = {"FR": "FR", "FLAGRUN": "FR"}

def status_of(cell):
    if "✅" in cell: return "ported"
    if "📦" in cell: return "source"
    return "todo"

def norm_gt(s):
    s = s.strip()
    if s in ("", "—", "-"): return []
    return [GT_ALIAS.get(g.strip().upper(), "iCTF" if g.strip().upper() == "ICTF" else g.strip().upper()) for g in s.split("/") if g.strip()]

def gt_from_name(name):
    m = re.match(r"([A-Za-z0-9]+)-", name)
    if not m: return []
    p = m.group(1).upper()
    return [{"CTF": "CTF", "DM": "DM", "FR": "FR", "ICTF": "iCTF", "TDM": "TDM", "DUEL": "DUEL",
             "TUT": "TUT", "ELI": "ELI", "SD": "SD", "TSD": "TSD"}.get(p, p)]

def parse_readme():
    lines = open(README, encoding="utf-8").read().splitlines()
    maps, section, sub, header = [], "", "", None
    for line in lines:
        if line.startswith("## "): section, sub, header = line[3:].strip(), "", None
        elif line.startswith("### "): sub, header = line[4:].strip(), None
        m = re.search(r"<summary><b>(.+?)</b>", line)
        if m: sub = m.group(1)
        if not line.startswith("|"): 
            if header and not line.strip(): header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] == "Map": header = cells; continue
        if set(cells[0]) <= set("-: ") : continue
        if not header or len(cells) < len(header): continue
        row = dict(zip(header, cells))
        name = re.sub(r"[`*]", "", row["Map"]).strip()
        if section.startswith("Epic"): bucket = "epic"
        elif "in this repo" in section: bucket = "repo"
        elif "stevelois" in section: bucket = "stevelois"
        elif "UTCC" in section: bucket = "utcc"
        else: continue
        gts = norm_gt(row.get("Gametype", row.get("Gametypes", "")))
        m = re.search(r"utcustomcontent\.com/map/(\d+)", row.get("UTCC", row.get("Cross-listed", "")))
        utcc = int(m.group(1)) if m else None
        sl = re.search(r"\((https://stevelois\.com[^)]+)\)", row.get("Source page", ""))
        e = {"name": name, "gametypes": gts or gt_from_name(name), "bucket": bucket,
             "author": row.get("Creator") or None, "utcc": utcc,
             "status": status_of(row["Status"]),
             "group": row.get("Group") or None}
        if bucket == "utcc": e["category"] = sub
        if bucket == "epic":
            e["author"] = "Epic Games"
            if "EpicInternal" in sub: e["note"] = "Retail-only EpicInternal map (cooked 4.15 only)"
            if row.get("Source") and "uncooked" in row["Source"]: e["note"] = "Uncooked source archived in this repo"
        if bucket == "repo":
            e["note"] = re.sub(r"[`]", "", row.get("Provenance", "")).split(" by ")[0].split(" — ")[0]
            e["author"] = (re.search(r"by ([^—`]+?)(?: —|$)", row.get("Provenance", "")) or [None, None])[1]
        if bucket == "stevelois":
            e["author"] = "Stevelois"
            e["stevelois_url"] = sl.group(1) if sl else None
        e = {k: v for k, v in e.items() if v not in (None, [])} | {"gametypes": e["gametypes"]}
        maps.append(e)
    # fold stevelois maps cross-listed on UTCC into their UTCC entry
    by_utcc = {m["utcc"]: m for m in maps if m["bucket"] == "utcc"}
    out = []
    for m in maps:
        if m["bucket"] == "stevelois" and m.get("utcc") in by_utcc:
            by_utcc[m["utcc"]]["stevelois_url"] = m.get("stevelois_url")
            continue
        out.append(m)
    return out

VERDICT_RANK = {"PASS": 0, "PASS-WITH-GAPS": 1, "FAIL": 2, "UNAUDITED": 3, "NA": 4}
VERSION_RE = re.compile(r"^(v?\d+[a-z]?|wip\d*|beta\d*[a-z]*|alpha\d*[a-z]*|stock|uc|cup|mmt|ut4|final|fix|test|team|xl|classic)+$")

def key(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def match_recovered(maps, recovered):
    """Map recovered dir names onto catalog entries: exact (case-insens.), else
    catalog name + version-like suffix (Cheops-v01, Gardens02, Foundry-WIP6 ...)."""
    by_key = {}
    for m in maps: by_key.setdefault(key(m["name"]), []).append(m)
    out = {}
    for d, verdict in recovered.items():
        dk = key(d); target = None
        if dk in by_key: target = by_key[dk][0]
        else:
            best = ""
            for mk in by_key:
                if dk.startswith(mk) and len(mk) > len(best) and VERSION_RE.match(re.sub(r"[^a-z0-9]", "", d.lower())[len(mk):] or "x"):
                    best = mk
            if best: target = by_key[best][0]
        if target: out.setdefault(target["id"], []).append((d, verdict))
    return out

def scan_mapsrc():
    """every committed mapsrc v1 export -> {map name: summary}"""
    out = {}
    for gt in sorted(os.listdir(ROOT)):
        gd = os.path.join(ROOT, gt)
        if not os.path.isdir(gd) or gt.startswith(".") or gt in ("docs", "tools", "docker"):
            continue
        for name in sorted(os.listdir(gd)):
            pj = os.path.join(gd, name, "mapsrc", "provenance.json")
            if not os.path.exists(pj):
                continue
            p = load(pj, {})
            b = load(os.path.join(gd, name, "mapsrc", "bundle.json"), {})
            a = p.get("audit") or {}
            out[name] = {"version": p.get("mapsrc_version"), "origin": p.get("origin"),
                         "path": "%s/%s/mapsrc" % (gt, name), "folder": gt, "author": p.get("author"), "title": p.get("title"),
                         "lossless": a.get("roundtrip_lossless"),
                         "source_url": p.get("source_url"),
                         "oracle_score": a.get("oracle_score"), "self_audit": a.get("self_audit"),
                         "bundle": (b.get("oci") or {}).get("ref") if (b.get("oci") or {}).get("published") else None}
    return out

# ---------------------------------------------------------------- build
def scan_index():
    """extracted source kept in the ut4-mapsrc-* repos: */*/index.json -> {UTCC id: link}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "*", "*", "index.json"))):
        j = load(f, {})
        src = j.get("source") or {}
        if not src.get("url"): continue
        for i in (j.get("utcc") or {}).get("ids") or []:
            out[str(i)] = {"repo": src.get("repo"), "url": src["url"]}
    return out

def main():
    if "--snapshot-converted" in sys.argv: snapshot_converted()
    if "--snapshot-releases" in sys.argv: snapshot_releases()

    maps = parse_readme()
    conv = load(os.path.join(CACHE, "converted.json"), {"snapshot": None, "maps": {}})
    rel = load(os.path.join(CACHE, "releases.json"), {"snapshot": None, "platforms": {}})
    prev_idx = load(os.path.join(CACHE, "previews.json"), {})
    utcc_sz = load(os.path.join(CACHE, "utcc-sizes.json"), {})   # utcc id -> original UTCC pak bytes (size estimate proxy)
    conv_l = {k.lower(): (k, v) for k, v in conv["maps"].items()}
    rel_l = {p: {k.lower(): v for k, v in d["assets"].items()} for p, d in rel["platforms"].items()}

    # assign ids first, then match recovered dirs (pak names often carry version suffixes)
    seen, paks_claimed = set(), set()
    prio = {"epic": 0, "repo": 1, "stevelois": 2, "utcc": 3}
    seen = set()
    for i, m in enumerate(maps):
        m["id"] = (f"utcc-{m['utcc']}" if m.get("utcc") else safe_name(m["name"]).lower())
        if m["id"] in seen: m["id"] += f"-{i}"
        seen.add(m["id"])
    variants = match_recovered(maps, conv["maps"])
    for i, m in enumerate(sorted(maps, key=lambda m: prio[m["bucket"]])):
        n = m["name"]
        k = n.lower()
        base = re.sub(r"\+$", "", k)
        dl = {} if (k in paks_claimed) else {p: {"asset": d[k]["asset"], "size": d[k]["size"], "tag": rel["platforms"][p]["tag"]}
              for p, d in rel_l.items() if k in d}
        if dl:
            paks_claimed.add(k)
            m["downloads"] = dl
            if m["status"] == "todo": m["status"] = "ported"
        hits = variants.get(m["id"])
        if hits:
            hits.sort(key=lambda h: VERDICT_RANK.get(h[1], 9))
            m["verdict"] = hits[0][1]
            if len(hits) > 1 or hits[0][0].lower() != k:
                m["variants"] = [h[0] for h in hits]
            if m["status"] == "todo": m["status"] = "converted"
        pv = os.path.join(SITE, "previews", safe_name(n) + ".jpg")
        if os.path.exists(pv): m["preview"] = "previews/" + safe_name(n) + ".jpg"

    # mapsrc v1 (engine-independent source) committed in this repo:
    # <Gametype>/<Map>/mapsrc/{provenance,bundle}.json  -> m["mapsrc"]
    msrc = scan_mapsrc()
    # same name matching as the recovered dirs (pak names carry version suffixes)
    by_id = {m["id"]: m for m in maps}
    matched = set()
    for mid, hits in match_recovered(maps, {n: "x" for n in msrc}).items():
        m = by_id[mid]
        for name, _ in sorted(hits):
            info = dict(msrc[name], name=name); matched.add(name)
            if name not in m.setdefault("variants", [m["name"]]): m["variants"].append(name)
            cur = m.get("mapsrc")
            # real uncooked source beats a reconstruction when both exist
            if cur is None or (info["origin"] == "uncooked-source" and cur["origin"] != "uncooked-source"):
                m["mapsrc"] = info
        if m["status"] == "todo": m["status"] = "source"
    # pak names that match no catalog name: fall back to the UTCC id in provenance
    by_utcc = {str(m["utcc"]): m for m in maps if m.get("utcc")}
    for name in sorted(set(msrc) - matched):
        mm = re.search(r"utcustomcontent\.com/map/(\d+)", msrc[name].get("source_url") or "")
        m = by_utcc.get(mm.group(1)) if mm else None
        if m is None:
            continue
        matched.add(name)
        if "mapsrc" not in m: m["mapsrc"] = dict(msrc[name], name=name)
        if name not in m.setdefault("variants", [m["name"]]): m["variants"].append(name)
        if m["status"] == "todo": m["status"] = "source"
    # every mapsrc map gets a catalog entry: anything still unmatched becomes its own "repo" entry
    FOLDER_GT = {"CTF": "CTF", "Deathmatch": "DM", "Duel": "DUEL", "FlagRun": "FR"}
    added_src = []
    for name in sorted(set(msrc) - matched):
        info = msrc[name]
        gts = gt_from_name(name) or [FOLDER_GT.get(info["folder"], info["folder"].upper())]
        e = {"name": name, "gametypes": gts, "bucket": "repo", "status": "source",
             "id": safe_name(name).lower(), "mapsrc": dict(info, name=name)}
        if info.get("author"): e["author"] = info["author"]
        if info.get("source_url"):
            e["note"] = "mapsrc " + ("from original source" if info.get("origin") == "uncooked-source" else "reconstructed from the cooked pak")
            mm = re.search(r"utcustomcontent\.com/map/(\d+)", info["source_url"])
            if mm: e["utcc"] = int(mm.group(1))
        if e["id"] in by_id: e["id"] += "-src"
        pv = os.path.join(SITE, "previews", safe_name(name) + ".jpg")
        if os.path.exists(pv): e["preview"] = "previews/" + safe_name(name) + ".jpg"
        maps.append(e); by_id[e["id"]] = e; matched.add(name); added_src.append(name)
    unmatched_src = sorted(set(msrc) - matched)

    ext = scan_index()
    for m in maps:
        if m.get("utcc") and "mapsrc" not in m and str(m["utcc"]) in ext: m["extracted"] = ext[str(m["utcc"])]

    pv_src = load(os.path.join(CACHE, "preview-sources.json"), {})   # written by build_previews.py
    for m in maps:
        if "preview" in m: m["preview_src"] = pv_src.get(safe_name(m["name"]), "utcc")
        if m.get("utcc") and str(m["utcc"]) in utcc_sz: m["utcc_bytes"] = utcc_sz[str(m["utcc"])]
    maps.sort(key=lambda m: m["name"].lower())
    counts = {s: sum(1 for m in maps if m["status"] == s) for s in ("ported", "converted", "source", "todo")}
    counts["mapsrc"] = sum(1 for m in maps if "mapsrc" in m)
    counts["extracted"] = sum(1 for m in maps if "extracted" in m)
    readme = open(README, encoding="utf-8").read()
    upd = re.search(r"Last updated \*\*([\d-]+)\*\*", readme)
    meta = {"generated": datetime.date.today().isoformat(), "readme_updated": upd.group(1) if upd else None,
            "total": len(maps), "counts": counts, "converted_snapshot": conv["snapshot"],
            "releases_snapshot": rel["snapshot"], "converted_unmatched": sorted(set(conv["maps"]) - {d for v in variants.values() for d, _ in v}),
            "with_preview": sum(1 for m in maps if "preview" in m),
            "mapsrc_unmatched": unmatched_src, "mapsrc_added": added_src,
            "request_form": "https://github.com/ut4-hub/ut4-map-sources/issues/new"}
    dump(os.path.join(SITE, "data", "maps.json"), {"meta": meta, "maps": maps})
    dump(os.path.join(SITE, "data", "converted.json"), conv)
    print(json.dumps(meta, indent=1))

if __name__ == "__main__":
    main()
