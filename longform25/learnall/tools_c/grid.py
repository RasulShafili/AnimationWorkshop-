"""python3 tools_c/grid.py out.jpg a.jpg b.jpg ... → 2-column grid, ≤1280 px wide"""
import sys
from PIL import Image
out, fs = sys.argv[1], sys.argv[2:]
ims = [Image.open(f).convert("RGB") for f in fs]
w = 640; ims = [i.resize((w, round(w * i.height / i.width))) for i in ims]
h = max(i.height for i in ims)
cols = 2 if len(ims) > 1 else 1
rows = (len(ims) + cols - 1) // cols
g = Image.new("RGB", (w * cols, h * rows), "#222")
for j, i in enumerate(ims):
    g.paste(i, ((j % cols) * w, (j // cols) * h))
g.save(out, quality=85)
