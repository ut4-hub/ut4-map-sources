#!/usr/bin/env python3
"""Remote half of the "map-overview" previews. Runs ON the extraction host (python3 + numpy + Pillow in PVLIB),
read-only; piped over ssh by build_previews.py (`python3 - <map> <map> ...`). Writes one tar stream: <Map>.jpg (480 px wide) plus index.json.

A map's own geometry (mapsrc bundle: static meshes placed by map.json, BSP brushes, landscape heightmaps) is drawn
as a point-sampled, z-buffered, simply shaded view from an angle (orthographic, azimuth 35, elevation 52). The sky /
cloud / far-away objects are left out and the top of closed buildings is cut away so the inside shows.
Maps whose meshes are not in the bundle (stock-only art) come out sparse and are rejected by the coverage check.
"""
import sys, os, io, re, json, gzip, glob, tarfile, hashlib
sys.path.insert(0, os.environ.get("PVLIB", "/tmp/pvdecode/lib"))
import numpy as np
from PIL import Image

R = "/mnt/nvme/ut4/mapport/mapsrc-out/"
W, H, SS = 480, 270, 2            # output size, supersampling
SKY = re.compile(r"sky|cloud|dome|skybox|atmos|horizon|fog|sphere|backdrop|starfield|galaxy|planet", re.I)

def rot(p, y, r):
    p, y, r = map(np.radians, (p, y, r))
    cp, sp, cy, sy, cr, sr = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r)
    F = (cp * cy, cp * sy, sp)
    Rt = (sr * sp * cy - cr * sy, sr * sp * sy + cr * cy, -sr * cp)
    U = (-(cr * sp * cy + sr * sy), cy * sr - cr * sp * sy, cr * cp)
    return np.array([F, Rt, U])           # rows; v' = v.x*F + v.y*R + v.z*U  ->  v @ M

def load_mesh(path):
    try: j = json.load(open(path))
    except Exception: return None
    pos = np.array(j.get("positions") or [], dtype=np.float32).reshape(-1, 3)
    idx = np.array(j.get("indices") or [], dtype=np.int64)
    if len(pos) < 3 or len(idx) < 3: return None
    idx = idx[: len(idx) // 3 * 3].reshape(-1, 3)
    idx = idx[(idx < len(pos)).all(1)]
    return pos[idx]                       # (T,3,3)

def triangles(m):
    """list of (tri array (T,3,3) in world space, kind)"""
    root = R + m + "/"
    mp = json.load(open(root + "mapsrc/map.json"))
    meshes = {}
    for f in glob.glob(root + "bundle/meshes/*.json"):
        meshes[os.path.basename(f)[:-5].lower()] = f
    cache, out = {}, []
    groups = {}
    for a in mp.get("actors", []):
        for c in [a] + (a.get("sub") or []):
            pr = c.get("props") or {}
            sm = pr.get("StaticMesh")
            if not isinstance(sm, dict) or "$asset" not in sm: continue
            nm = sm["$asset"].split(".")[-1].lower()
            if nm not in meshes or SKY.search(nm): continue
            loc = pr.get("RelativeLocation") or {}; rt = pr.get("RelativeRotation") or {}; sc = pr.get("RelativeScale3D") or {}
            if c is a or "RootComponent" in (a.get("props") or {}) or True:
                groups.setdefault(nm, []).append((
                    (loc.get("X", 0), loc.get("Y", 0), loc.get("Z", 0)),
                    (rt.get("Pitch", 0), rt.get("Yaw", 0), rt.get("Roll", 0)),
                    (sc.get("X", 1), sc.get("Y", 1), sc.get("Z", 1))))
    loaded = {}
    for nm in groups:
        t = load_mesh(meshes[nm])
        if t is not None: loaded[nm] = t
    total = sum(len(loaded[n]) * len(groups[n]) for n in loaded)
    gstep = max(1.0, total / 3_000_000)                        # global budget: ~3M placed triangles per map
    for nm, t in loaded.items():
        insts = groups[nm]
        step = max(1, int(gstep))
        t = t[::step] if step > 1 else t
        for loc, r, s in insts:
            M = rot(*r)
            out.append((t * np.array(s, np.float32)) @ M.astype(np.float32) + np.array(loc, np.float32))
    tris = [np.concatenate(out)] if out else []
    # BSP brushes
    try:
        b = json.load(gzip.open(root + "bundle/level/bsp.json.gz"))
        bs = []
        for o in b.get("objects", []):
            d = o.get("data") or {}
            vb = [(v["Position"]["X"], v["Position"]["Y"], v["Position"]["Z"]) for v in (d.get("VertexBuffer") or {}).get("Vertices", [])]
            if not vb: continue
            vb = np.array(vb, np.float32)
            for n in d.get("Nodes", []):
                k, i0 = n.get("NumVertices", 0), n.get("iVertexIndex", 0)
                if k < 3 or i0 + k > len(vb): continue
                p = vb[i0:i0 + k]
                for q in range(1, k - 1): bs.append((p[0], p[q], p[q + 1]))
        if bs: tris.append(np.array(bs, np.float32))
    except Exception: pass
    n_bsp = len(tris[-1]) if tris and len(tris) > (1 if out else 0) else 0
    # landscape
    pts = []
    try:
        l = json.load(open(root + "mapsrc/landscape.json"))
        rl, rs = l["rootLoc"], l["rootScale"]
        for c in l["components"]:
            f = root + "bundle/" + c["file"]
            if not os.path.exists(f): continue
            h = np.array(Image.open(f), dtype=np.float32)
            sz = h.shape[0]
            gy, gx = np.mgrid[0:sz, 0:sz].astype(np.float32)
            X = rl[0] + (c["bx"] + gx) * rs[0]; Y = rl[1] + (c["by"] + gy) * rs[1]
            Z = (h - 32768) / 128 * rs[2] + rl[2]
            P = np.stack([X, Y, Z], -1)
            # two triangles per cell
            a, b_, c_, d_ = P[:-1, :-1], P[:-1, 1:], P[1:, :-1], P[1:, 1:]
            pts.append(np.stack([a, b_, c_], 2).reshape(-1, 3, 3)); pts.append(np.stack([b_, d_, c_], 2).reshape(-1, 3, 3))
    except Exception: pass
    if pts: tris.append(np.concatenate(pts))
    return tris

def render(tris):
    T = np.concatenate(tris)
    T = T[np.isfinite(T).all((1, 2))]
    if len(T) < 40: return None, "too few triangles (%d)" % len(T)
    c = T.mean(1)
    lo, hi = np.percentile(c, 1, axis=0), np.percentile(c, 99, axis=0)
    mid, span = (lo + hi) / 2, (hi - lo)
    keep = (np.abs(c - mid) <= span * 1.6 + 500).all(1)       # drop far-away stragglers
    T = T[keep]
    if len(T) < 40: return None, "too few triangles after clipping"
    c = T.mean(1)
    zlo, zhi = np.percentile(c[:, 2], 3), np.percentile(c[:, 2], 99)
    # cut away the top of closed buildings, keep tall free-standing things only up to the cut
    cut = zlo + 0.72 * (zhi - zlo)
    T = T[c[:, 2] < cut + 1] if (c[:, 2] < cut).mean() > 0.6 else T
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    ar = np.linalg.norm(n, axis=1); good = ar > 1e-3
    T, n, ar = T[good], n[good], ar[good]; n /= ar[:, None]
    az, el = np.radians(35), np.radians(52)
    cam = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])      # towards the camera (above)
    fwd = -cam
    up = np.array([0, 0, 1.0]); right = np.cross(up, fwd); right /= np.linalg.norm(right)
    upv = np.cross(fwd, right)
    # flip normals toward the camera, cull the ones that face away (ceilings seen from above, back faces)
    s = np.sign(n @ cam); s[s == 0] = 1
    n = n * s[:, None]
    P = T.reshape(-1, 3)
    sx, sy, dz = P @ right, P @ upv, P @ fwd
    x0, x1 = np.percentile(sx, 0.5), np.percentile(sx, 99.5); y0, y1 = np.percentile(sy, 0.5), np.percentile(sy, 99.5)
    scale = min((W * SS * 0.94) / max(x1 - x0, 1), (H * SS * 0.94) / max(y1 - y0, 1))
    ox = W * SS / 2 - (x0 + x1) / 2 * scale; oy = H * SS / 2 + (y0 + y1) / 2 * scale
    px = (sx * scale + ox).reshape(-1, 3); py = (oy - sy * scale).reshape(-1, 3); dd = dz.reshape(-1, 3)
    # per-triangle sample count from its screen area
    area = np.abs((px[:, 1] - px[:, 0]) * (py[:, 2] - py[:, 0]) - (px[:, 2] - px[:, 0]) * (py[:, 1] - py[:, 0])) / 2
    dens = 2.4
    for _ in range(3):
        k = np.maximum(np.ceil(area * dens), 1).astype(np.int64)
        k = np.where(area > 2e6, 0, k)
        tot = int(k.sum())
        if tot <= 14_000_000: break
        dens *= 14_000_000 / tot * 0.9
    if tot > 14_000_000:
        k = np.where(np.random.RandomState(1).rand(len(k)) < 14_000_000 / tot, k, 0); tot = int(k.sum())
    ti = np.repeat(np.arange(len(k)), k)
    r1, r2 = np.random.RandomState(2).rand(2, tot).astype(np.float32); f = r1 + r2 > 1; r1[f], r2[f] = 1 - r1[f], 1 - r2[f]
    w0, w1, w2 = 1 - r1 - r2, r1, r2
    X = px[ti, 0] * w0 + px[ti, 1] * w1 + px[ti, 2] * w2
    Y = py[ti, 0] * w0 + py[ti, 1] * w1 + py[ti, 2] * w2
    D = dd[ti, 0] * w0 + dd[ti, 1] * w1 + dd[ti, 2] * w2
    Zw = T[ti, 0, 2] * w0 + T[ti, 1, 2] * w1 + T[ti, 2, 2] * w2
    # shading
    light = np.array([0.55, -0.45, 0.70]); light /= np.linalg.norm(light)
    lam = np.clip(n @ light, 0, 1)[ti]
    up_ = np.clip(n[:, 2], 0, 1)[ti]                       # facing up = floors/roofs
    hz = np.clip((Zw - zlo) / max(zhi - zlo, 1), 0, 1)
    base = 0.22 + 0.78 * lam ** 0.8
    floor_c = np.array([226, 200, 150], np.float32); wall_c = np.array([150, 170, 200], np.float32)
    tint = (wall_c[None] * (1 - up_[:, None]) + floor_c[None] * up_[:, None]) / 255
    col = np.clip(base[:, None] * tint * 255 * (0.75 + 0.45 * hz[:, None]), 0, 255)
    ix, iy = np.round(X).astype(np.int64), np.round(Y).astype(np.int64)
    ok = (ix >= 0) & (ix < W * SS) & (iy >= 0) & (iy < H * SS)
    ix, iy, D, col = ix[ok], iy[ok], D[ok], col[ok]
    order = np.argsort(-D, kind="stable")                      # far first, near writes last
    img = np.zeros((H * SS, W * SS, 3), np.float32); cov = np.zeros((H * SS, W * SS), bool); dep = np.zeros((H * SS, W * SS), np.float32)
    for dx in (0, 1):
        for dy in (0, 1):
            jx = np.clip(ix[order] + dx, 0, W * SS - 1); jy = np.clip(iy[order] + dy, 0, H * SS - 1)
            img[jy, jx] = col[order]; cov[jy, jx] = True; dep[jy, jx] = D[order]
    frac = cov.mean()
    for _ in range(2):                                      # fill pinholes from covered neighbours (nearest-depth average)
        acc = np.zeros_like(img); dacc = np.zeros_like(dep); cnt = np.zeros(cov.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dx == 0 and dy == 0: continue
                c2 = np.roll(cov, (dy, dx), (0, 1)); acc += np.roll(img, (dy, dx), (0, 1)) * c2[..., None]
                dacc += np.roll(dep, (dy, dx), (0, 1)) * c2; cnt += c2
        fill = (~cov) & (cnt >= 3)
        img[fill] = acc[fill] / cnt[fill][:, None]; dep[fill] = dacc[fill] / cnt[fill]; cov |= fill
    if cov.any():                                           # darken silhouettes: big depth jumps between covered neighbours
        rng = max(np.percentile(dep[cov], 98) - np.percentile(dep[cov], 2), 1)
        jx = (np.abs(dep - np.roll(dep, 1, 1)) > 0.05 * rng) & np.roll(cov, 1, 1)
        jy = (np.abs(dep - np.roll(dep, 1, 0)) > 0.05 * rng) & np.roll(cov, 1, 0)
        edge = (jx | jy) & cov
        img[edge] *= 0.5
    bg = np.array([34, 38, 48], np.float32)
    yy = np.linspace(0, 1, H * SS)[:, None, None]
    back = bg * (0.7 + 0.5 * (1 - yy))
    out = np.where(cov[..., None], img, back)
    im = Image.fromarray(out.astype(np.uint8)).resize((W, H), Image.LANCZOS)
    return im, "ok cov=%.2f tris=%d" % (frac, len(T))

def jpeg(im):
    for q in (72, 66, 60, 54, 48, 40):
        b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
        if b.tell() <= 120_000: break
    return b.getvalue()

def main():
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (5 << 30, 5 << 30))      # never take more than 5 GB of the host
    names = sys.argv[1:] or [l.strip() for l in open(os.environ["OV_NAMES"]) if l.strip()]
    items, index, miss = [], {}, {}
    for m in names:
        try:
            if not os.path.exists(R + m + "/mapsrc/map.json"): miss[m] = "no mapsrc"; continue
            tris = triangles(m)
            if not tris: miss[m] = "no geometry in the bundle"; continue
            im, why = render(tris)
            if im is None: miss[m] = why; continue
            g = np.asarray(im.convert("L"), np.float32)
            cov = float(why.split("cov=")[1].split()[0])
            if cov < 0.08 or g.std() < 12: miss[m] = "unreadable (" + why + ")"; continue
            d = jpeg(im); items.append((m + ".jpg", d)); index[m + ".jpg"] = {"info": why, "md5": hashlib.md5(d).hexdigest()}
        except (Exception, MemoryError) as e:
            miss[m] = "error: %s" % (str(e)[:120] or type(e).__name__)
    tf = tarfile.open(fileobj=sys.stdout.buffer, mode="w|")
    for n, d in items + [("index.json", json.dumps({"files": index, "missing": miss}).encode())]:
        ti = tarfile.TarInfo(n); ti.size = len(d); tf.addfile(ti, io.BytesIO(d))
    tf.close()

if __name__ == "__main__":
    main()
