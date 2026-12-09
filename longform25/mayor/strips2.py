"""big motion strips for morphs/animals: python3 strips2.py name [name...] → out/strips/<name>_big.jpg (8 frames, 2x4 at 960 px)"""
import sys, os
from core import *
from PIL import Image, ImageDraw
load_shots(); os.makedirs(f"{O}/strips", exist_ok=True)
for nm in sys.argv[1:]:
    k = [i for i, s in enumerate(SHOTS) if s[2] == nm][0]; st = SHOTS[k][0]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
    en = min(en, st + 12)
    sh = Image.new("RGB", (1920, 2160)); d = ImageDraw.Draw(sh)
    for j in range(8):
        tt = st + (en - st) * (j + .5) / 8; im = to_pil(render_frame(tt)).convert("RGB").resize((960, 540)); sh.paste(im, ((j % 2) * 960, (j // 2) * 540))
        d.text(((j % 2) * 960 + 8, (j // 2) * 540 + 8), f"{nm} +{tt - st:.2f}s", fill="yellow")
    sh.save(f"{O}/strips/{nm}_big.jpg")
