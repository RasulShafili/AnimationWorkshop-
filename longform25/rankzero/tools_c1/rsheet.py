"""pages from the RENDERED frames (no drawing): rsheet.py OUT.jpg [--n 4] [--w 640] [--cols 2] [--page 2] ids…"""
import argparse, sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film
film.load(HERE)
from filmkit import core
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("ids", nargs="+"); a.add_argument("--n", type=int, default=4); a.add_argument("--w", type=int, default=640)
a.add_argument("--cols", type=int, default=2); a.add_argument("--page", type=int, default=2); a = a.parse_args()
S = [s for s in core.registry().shots if any(s.id.startswith(i) or s.action == i for i in a.ids)]
h = a.w * 9 // 16
for pg in range(0, len(S), a.page):
    part = S[pg:pg + a.page]; n = len(part) * a.n
    im = Image.new("RGB", (a.w * a.cols, h * -(-n // a.cols))); d = ImageDraw.Draw(im)
    for j in range(n):
        s = part[j // a.n]; f = s.start + int((s.stop - s.start - 1) * (.06 + .9 * (j % a.n) / max(1, a.n - 1)))
        x, y = a.w * (j % a.cols), h * (j // a.cols)
        fr = Image.open(HERE / f"out/frames/{f:05d}.jpg"); fr.draft("RGB", (a.w, h)); im.paste(fr.resize((a.w, h)), (x, y))
        d.rectangle((x, y, x + 110, y + 11), fill=0); d.text((x + 2, y), f"{s.id} {(f - s.start) / 30:.1f}s", fill=(255, 255, 0))
    im.save(HERE / (a.out if len(S) <= a.page else a.out.replace(".jpg", f"_{pg // a.page:02}.jpg")), quality=88)
print("ok", len(S))
