import sys; sys.path.insert(0, "..")
from sets import *
from PIL import Image
names = ["bedroom", "bedroom_night", "street", "school_gate", "classroom", "cafeteria", "stage", "field"]
tiles = []
for n in names:
    bg = bake(SETS[n]); sf, c = frame_start(bg, Cam(1200, 700, 1.0)); draw_char(c, MAX, 1200, 1120, None, dict(face=0, expr="neutral"), 1.0); c.restore(); vignette(c)
    tiles.append(to_pil(sf).convert("RGB").resize((640, 360)))
s = Image.new("RGB", (1280, 1440))
for i, t in enumerate(tiles): s.paste(t, ((i % 2) * 640, (i // 2) * 360))
s.save("../out/sets2.jpg")
