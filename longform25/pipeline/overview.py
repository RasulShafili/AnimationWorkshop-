"""Overview pages from qa.py frames: python3 pipeline/overview.py <proj>/out/qa <from_idx> <to_idx> <out_prefix> → 8 shots x 2 frames per 1920x1080 page."""
import sys, glob, re
from PIL import Image, ImageDraw
d = sys.argv[1]; lo, hi = int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]
ids = sorted({int(re.findall(r"f(\d+)_", f)[0]) for f in glob.glob(f"{d}/f*_15.jpg")}); ids = [i for i in ids if lo <= i <= hi]
pages = [ids[k:k + 8] for k in range(0, len(ids), 8)]
for p, grp in enumerate(pages):
    im = Image.new("RGB", (1920, 1080), "black"); dr = ImageDraw.Draw(im)
    for k, i in enumerate(grp):
        for j, q in enumerate(("15", "85")):
            t = Image.open(f"{d}/f{i:03d}_{q}.jpg").resize((480, 270)); x = (k % 2) * 960 + j * 480; y = (k // 2) * 270; im.paste(t, (x, y))
        dr.rectangle([(k % 2) * 960, (k // 2) * 270, (k % 2) * 960 + 60, (k // 2) * 270 + 22], fill="black"); dr.text(((k % 2) * 960 + 4, (k // 2) * 270 + 4), str(i), fill="yellow")
    im.save(f"{out}_{p}.jpg", quality=85); print(f"{out}_{p}.jpg")
