"""python3 crop.py name frac [x0 y0 x1 y1] → out/crop_<name>.png (full-res frame crop)"""
import sys
from core import *
load_shots(); nm = sys.argv[1]; q = float(sys.argv[2]); box = tuple(map(int, sys.argv[3:7])) if len(sys.argv) > 6 else None
k = [i for i, s in enumerate(SHOTS) if s[2] == nm][0]; st = SHOTS[k][0]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
im = to_pil(render_frame(st + (en - st) * q)).convert("RGB")
(im.crop(box) if box else im).save(f"{O}/crop_{nm}.png")
