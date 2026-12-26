# Regenerate docs/og-image.jpg (1200x630 link-preview card) from docs/data/maps.json.
# Usage: python3 tools/make_og_image.py <repo-root> [font-dir]   (needs Pillow; default fonts are macOS)
# Also update the counts in the og:/twitter:description tags in docs/index.html.
import json, random, sys
from collections import Counter
from PIL import Image, ImageDraw, ImageFont, ImageFilter
root = sys.argv[1]
d = json.load(open(f"{root}/docs/data/maps.json"))
maps = d["maps"] if isinstance(d, dict) else d
st = Counter(m.get("status") for m in maps)
with_prev = [m for m in maps if m.get("preview")]
# Prefer maps that are ported/converted, then fill with others; deterministic pick.
random.seed(7)
pri = [m for m in with_prev if m.get("status") in ("ported", "converted")]
rest = [m for m in with_prev if m not in pri]
random.shuffle(pri); random.shuffle(rest)
pick = (pri + rest)[:18]
W, H, cols, rows = 1200, 630, 6, 3
cw, ch = W // cols, H // rows
img = Image.new("RGB", (W, H), (12, 12, 14))
for i, m in enumerate(pick):
    t = Image.open(f"{root}/docs/{m['preview']}").convert("RGB")
    r = max(cw / t.width, ch / t.height)
    t = t.resize((int(t.width * r) + 1, int(t.height * r) + 1), Image.LANCZOS)
    l, u = (t.width - cw) // 2, (t.height - ch) // 2
    img.paste(t.crop((l, u, l + cw, u + ch)), ((i % cols) * cw, (i // cols) * ch))
# darken + left-to-right gradient so text reads
shade = Image.new("L", (W, H))
sd = ImageDraw.Draw(shade)
for x in range(W):
    sd.line([(x, 0), (x, H)], fill=int(235 - 120 * (x / W)))
img = Image.composite(Image.new("RGB", (W, H), (8, 8, 10)), img, shade)
dr = ImageDraw.Draw(img)
orange = (255, 122, 26)
F = sys.argv[2] if len(sys.argv) > 2 else "/System/Library/Fonts/Supplemental/"  # dir with Impact.ttf + Arial Bold.ttf
big = ImageFont.truetype(F + "Impact.ttf", 104)
mid = ImageFont.truetype(F + "Arial Bold.ttf", 34)
sm = ImageFont.truetype(F + "Arial Bold.ttf", 26)
dr.rectangle([60, 110, 72, 300], fill=orange)
dr.text((96, 98), "UT4 MAP", font=big, fill=(245, 245, 245))
dr.text((96, 198), "CATALOG", font=big, fill=orange)
dr.text((98, 330), "Every known UT4 map - UE 5.9 port", font=mid, fill=(230, 230, 230))
src = sum(1 for m in maps if m.get("mapsrc") or m.get("extracted") or m.get("status") == "source")
stats = [(f"{len(maps):,}", "maps"), (f"{src:,}", "converted to source"), (str(sum(1 for m in maps if m.get("orig"))), "original sources found")]
x = 98
for n, label in stats:
    dr.text((x, 410), n, font=ImageFont.truetype(F + "Impact.ttf", 64), fill=orange)
    w = dr.textlength(n, font=ImageFont.truetype(F + "Impact.ttf", 64))
    dr.text((x + w + 12, 438), label, font=sm, fill=(220, 220, 220))
    x += w + 12 + dr.textlength(label, font=sm) + 48
dr.text((98, 540), "ut4-hub.github.io/ut4-map-sources", font=sm, fill=(170, 170, 170))
img.convert("RGB").save(f"{root}/docs/og-image.jpg", quality=86, optimize=True, progressive=True)
print("wrote og-image.jpg", img.size, dict(st))
