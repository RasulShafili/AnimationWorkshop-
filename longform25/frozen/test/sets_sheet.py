import sys; sys.path.insert(0, ".")
from rlib import *
from sets import SETS, MID
from PIL import Image
names = sys.argv[1:] or ["lab", "lab_dark", "museum_old", "underwater", "forest_ruins", "ruins_dark", "city3026", "city_dusk", "bridge", "plaza", "plastic_park", "museum_2026", "office", "hideout", "elevator"]
ims = []
for n in names:
    sf = surf(2400, 1350); c = cairo.Context(sf); SETS[n](c, 2400, 1350)
    if n in MID: MID[n](c)
    ims.append(to_pil(sf).convert("RGB").resize((640, 360)))
sh = Image.new("RGB", (640 * 3, 360 * ((len(ims) + 2) // 3)))
for k, im in enumerate(ims): sh.paste(im, ((k % 3) * 640, (k // 3) * 360))
sh.save("test/sets.jpg"); print("ok")
