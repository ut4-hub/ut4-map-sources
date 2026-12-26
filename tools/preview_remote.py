#!/usr/bin/env python3
"""Remote half of tools/build_previews.py. Runs ON a build host (python3 + Pillow), read-only on the
data, and writes one tar stream to stdout: 480px-wide JPEGs plus index.json describing each one.
build_previews.py pipes this file over ssh (`python3 - <mode>`), so nothing is installed on the host.

Modes (host in brackets):
  community   [extraction host] the map's own level-summary screenshot: UTLevelSummary.Screenshot in
              mapport/mapsrc-out/<Map>/mapsrc/map.json -> decoded PNG in mapport/extract/<Map>/textures.
              Output name <Map>.jpg.
  stock       [stock-map host] Epic's uncooked LevelShots/*.uasset (source PNG embedded in the uasset, bPNGCompressed)
              -> LS_<shot>.jpg for every shot, and index["maps"][<Map>] = shot for each stock .umap whose
              name table mentions a shot.
  client      [client-check host] best viewpoint shot of our UE 5.9 client checks (.../<Map>/shots/*.png), scored by
              luma statistics; output <Map>.jpg.
Env PVLIB: extra sys.path for Pillow.
"""
import sys, os, io, re, json, glob, tarfile, hashlib, struct
sys.path.insert(0, os.environ.get("PVLIB", "/tmp/pvdecode/lib"))
from PIL import Image, ImageStat

W = 480
MAXB = 120_000

def jpeg(im):
    im = im.convert("RGB")
    h = max(1, round(im.height * W / im.width))
    im = im.resize((W, h), Image.LANCZOS)
    for q in (72, 66, 60, 54, 48, 40):
        b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
        if b.tell() <= MAXB: break
    return b.getvalue()

def luma_stats(im):
    g = im.convert("L"); g.thumbnail((160, 160))
    st = ImageStat.Stat(g); h = g.histogram(); n = sum(h)
    return st.mean[0], st.stddev[0], sum(h[:24]) / n, sum(h[237:]) / n

def usable(im):
    """Reject tiny, flat, near-black/white images."""
    if im.width < 200 or im.height < 100: return False
    m, sd, dark, bright = luma_stats(im)
    return sd > 10 and 12 < m < 245 and dark < 0.85 and bright < 0.9

class Out:
    def __init__(self): self.items, self.index = [], {}
    def add(self, name, data, meta):
        self.items.append((name, data))
        meta = dict(meta, md5=hashlib.md5(data).hexdigest()); self.index[name] = meta
    def write(self, extra=None):
        idx = {"files": self.index}; idx.update(extra or {})
        tf = tarfile.open(fileobj=sys.stdout.buffer, mode="w|")
        for n, d in self.items + [("index.json", json.dumps(idx).encode())]:
            ti = tarfile.TarInfo(n); ti.size = len(d); tf.addfile(ti, io.BytesIO(d))
        tf.close()

def pak_ids(R):
    """utcc id -> extraction names (mapsrc-out dir == pak name without -WindowsNoEditor.pak). The catalog name of a
    map often differs from its pak name (BBurner vs CTF-BBurner), so the catalog is matched by utcc id."""
    ids = {}
    for d in glob.glob("/mnt/nvme/ut4/utcc/paks/*/"):
        for f in sorted(os.listdir(d)):
            if not f.lower().endswith(".pak"): continue
            n = re.sub(r"-WindowsNoEditor$", "", f[:-4], flags=re.I)
            if os.path.isdir(R + "mapsrc-out/" + n): ids.setdefault(os.path.basename(d.rstrip("/")), []).append(n)
    return ids

def community():
    R = "/mnt/nvme/ut4/mapport/"
    out, miss = Out(), {}
    for p in sorted(glob.glob(R + "mapsrc-out/*/mapsrc/map.json")):
        m = p.split("/")[-3]
        s = open(p).read()
        i = s.find('"class":"/Script/UnrealTournament.UTLevelSummary"')
        if i < 0: miss[m] = "no level summary"; continue
        j = s.find('\n  {"', i); j = len(s) if j < 0 else j
        mt = re.search(r'"Screenshot":\{"\$asset":"([^"]+)"', s[i:j])
        if not mt: miss[m] = "level summary has no Screenshot"; continue
        asset = mt.group(1).split(".")[0]
        if asset.startswith("/Game/RestrictedAssets/Maps/LevelShots/"):
            miss[m] = "stock:" + asset.rsplit("/", 1)[1]; continue    # resolved from the stock LevelShots
        ed = R + "extract/" + m + "/textures/"
        found = None
        for mf in glob.glob(ed + "*.meta.json"):
            try: t = json.load(open(mf)).get("target", "")
            except Exception: continue
            if t == asset: found = mf[:-10]; break
        if not found or not os.path.exists(found): miss[m] = "screenshot texture not extracted: " + asset; continue
        try: im = Image.open(found); im.load()
        except Exception as e: miss[m] = "undecodable: %s" % e; continue
        if not usable(im): miss[m] = "screenshot unusable (tiny/flat/black)"; continue
        out.add(m + ".jpg", jpeg(im), {"asset": asset})
    out.write({"missing": miss, "ids": pak_ids(R), "dirs": sorted(os.listdir(R + "mapsrc-out"))})

def pngs_in(d):
    res = []
    for m in re.finditer(rb"\x89PNG\r\n\x1a\n", d):
        e = d.find(b"IEND", m.start())
        if e > 0: res.append(d[m.start():e + 8])
    return res

def stock():
    C = "/mnt/nvme/ut4/ue59/UnrealTournament/Content/"
    LS = C + "RestrictedAssets/Maps/LevelShots/"
    out, shots = Out(), []
    TT = C + "RestrictedAssets/Tutorials/Textures/"      # tutorial maps keep their shot_<name> pictures here, not in LevelShots
    todo = [(LS, f) for f in sorted(os.listdir(LS))] + [(TT, f) for f in sorted(os.listdir(TT)) if f.lower().startswith("shot_")]
    for d_, f in todo:
        if not f.endswith(".uasset"): continue
        pl = pngs_in(open(d_ + f, "rb").read())
        if not pl: continue
        im = None
        for blob in sorted(pl, key=len, reverse=True):   # largest embedded PNG is the source; the other is a thumbnail
            try: im = Image.open(io.BytesIO(blob)); im.load(); break
            except Exception: im = None
        if im is None or not usable(im): continue
        shots.append(f[:-7]); out.add("LS_%s.jpg" % f[:-7], jpeg(im), {"shot": f[:-7]})
    maps = {}
    for root, _, fs in os.walk(C):
        if "RecoveredMaps" in root or "/Developers" in root or "/MIGRATED" in root: continue
        for f in fs:
            if not f.endswith(".umap"): continue
            with open(os.path.join(root, f), "rb") as fh: head = fh.read(1 << 20)    # name table is in the header
            hit = [s for s in shots if re.search(rb"(?<![A-Za-z0-9_])" + re.escape(s.encode()) + rb"\x00", head)]
            if f.startswith("TUT-") and not hit:                 # tutorial maps: shot_<mapname> by name
                hit = [x for x in shots if x.lower() == "shot_" + f[4:-5].lower()]
            if hit: maps.setdefault(f[:-5], []).append({"path": os.path.join(root, f)[len(C):], "shots": hit})
    out.write({"maps": maps})

try:
    import numpy as np
except Exception:
    np = None

def detail_stats(im):
    """(detail, flat): mean local gradient (enough detail) and the share of the picture that is flat colour
    (a wall or floor right in front of the camera fills the frame with flat areas)."""
    if np is None: return 8.0, 0.0
    g = np.asarray(im.convert("L").resize((192, 108)), np.float32)
    gx = np.abs(np.diff(g, axis=1))[:-1]; gy = np.abs(np.diff(g, axis=0))[:, :-1]
    mag = gx + gy
    return float(mag.mean()), float((mag < 2.0).mean())

def score(im, fn):
    m, sd, dark, bright = luma_stats(im)
    if sd < 22 or not (35 < m < 215) or dark > 0.45 or bright > 0.5: return None
    detail, flat = detail_stats(im)
    if flat > 0.55 or detail < 3.0: return None             # wall in the face / empty sky or floor
    s = min(sd, 70) / 70 + (1 - abs(m - 110) / 110) - 2 * dark - bright + min(detail, 14) / 14 - flat
    f = fn.lower()
    if "overview" in f: s += 0.6
    elif "start" in f: s += 0.3
    if "lineup" in f or "postmatch" in f: s -= 1.0
    return s

def client():
    R = "/mnt/nvme/ut4/"
    roots = [R + "mapport/batch59check", R + "mapport/verify59", R + "clienttest", R + "inst59-view"]
    cands = {}
    for root in roots:
        for dp, dns, fns in os.walk(root):
            if os.path.basename(dp) == "shots":
                name = os.path.basename(os.path.dirname(dp))
                try:                                            # a look only counts when its own verdict is PASS
                    v = json.load(open(os.path.join(os.path.dirname(dp), "index.json"))).get("verdict")
                    if v is not None and v != "PASS": dns[:] = []; continue
                except Exception: pass
                cands.setdefault(name, []).extend(os.path.join(dp, f) for f in fns if f.lower().endswith(".png"))
                dns[:] = []
    out, miss = Out(), {}
    for name, files in sorted(cands.items()):
        best = None
        for fp in sorted(files):
            try: im = Image.open(fp); im.load()
            except Exception: continue
            sc = score(im, os.path.basename(fp))
            if sc is not None and (best is None or sc > best[0]): best = (sc, fp, im)
        if best is None: miss[name] = "no usable shot among %d" % len(files); continue
        out.add(name + ".jpg", jpeg(best[2]), {"file": best[1], "score": round(best[0], 3)})
    out.write({"missing": miss})

if __name__ == "__main__":
    {"community": community, "stock": stock, "client": client}[sys.argv[1]]()
