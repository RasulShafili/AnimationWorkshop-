"""motion strips: python3 strips.py name [name...]  → out/strips/<name>.jpg (8 frames across the shot's action, 4x2 at 960 px)"""
import sys, os
from core import *
from PIL import Image, ImageDraw
load_shots(); os.makedirs(f"{O}/strips", exist_ok=True)
for nm in sys.argv[1:]:
    k = [i for i, s in enumerate(SHOTS) if s[2] == nm][0]; st = SHOTS[k][0]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
    sh = Image.new("RGB", (1920, 540)); d = ImageDraw.Draw(sh)
    for j in range(8):
        tt = st + (en - st) * (j + .5) / 8; im = to_pil(render_frame(tt)).convert("RGB").resize((480, 270)); sh.paste(im, ((j % 4) * 480, (j // 4) * 270)); d.text(((j % 4) * 480 + 5, (j // 4) * 270 + 5), f"{tt - st:.2f}s", fill="yellow")
    sh.save(f"{O}/strips/{nm}.jpg")
