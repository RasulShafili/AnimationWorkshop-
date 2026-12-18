"""mid frames (or fraction --f) of given shot ids from out/frames → one sheet: python3 tools_c/midsheet.py ids... --to x.jpg --w 530 --f .5"""
import sys, argparse
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image, ImageDraw
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
ap = argparse.ArgumentParser(); ap.add_argument("ids", nargs="+"); ap.add_argument("--to", default="/tmp/mid.jpg")
ap.add_argument("--w", type=int, default=530); ap.add_argument("--f", type=float, default=.5); ap.add_argument("--cols", type=int, default=3)
a = ap.parse_args()
sh = {s.id: s for s in CORE.registry().shots}
ims = []
for i in a.ids:
    sid, _, fr = i.partition("@")
    s = sh[sid]; f = float(fr) if fr else a.f
    n = s.start + int(f * (s.end - s.start - 1)) if hasattr(s, "end") else s.start + int(f * s.duration * 30)
    im = Image.open(HERE / "out" / "frames" / f"{n:05d}.jpg"); im = im.resize((a.w, a.w * 9 // 16))
    ImageDraw.Draw(im).text((5, 3), i, fill="red"); ims.append(im)
cols = min(a.cols, len(ims)); rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * a.w, rows * a.w * 9 // 16), "white")
for j, im in enumerate(ims):
    sheet.paste(im, ((j % cols) * a.w, (j // cols) * a.w * 9 // 16))
sheet.save(a.to, quality=88); print(a.to, sheet.size)
