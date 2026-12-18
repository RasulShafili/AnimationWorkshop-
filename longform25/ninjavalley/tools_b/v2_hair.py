"""v2 hair sheet: short ring vs long curly hair + brown beard in front / side / back -> out/moves/v2_hair.png"""
import sys; from pathlib import Path
H = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(H), str(H.parent / "ifn")]
import cairo, ben_body as B
from PIL import Image, ImageDraw
W, Ht = 1600, 900
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, Ht); c = cairo.Context(sf)
c.set_source_rgb(.93, .95, .97); c.paint()
cells = [("short front", {}, "front", 1), ("short side", {"face": .8}, "front", 1), ("short back", {}, "back", 1),
         ("long front", {"mane": .5, "beard": .5}, "front", 5), ("long side", {"mane": .5, "beard": .5, "face": .8}, "front", 5),
         ("long side L", {"mane": .5, "beard": .5, "face": -.8}, "front", 5), ("long back", {"mane": .5, "beard": .5}, "back", 5)]
labs = []
for i, (lab, p, v, st) in enumerate(cells):
    x = 120 + i * 225; B.draw_ben(c, x, 820, 560, dict(p), stage=st, outfit="robe", t=.3, view=v); labs.append((x, lab))
sf.write_to_png(str(H / "out/moves/v2_hair_a.png"))
im = Image.open(H / "out/moves/v2_hair_a.png").convert("RGB")
# beard close-up
sf2 = cairo.ImageSurface(cairo.FORMAT_RGB24, 800, 800); c2 = cairo.Context(sf2); c2.set_source_rgb(.93, .95, .97); c2.paint()
B.draw_ben(c2, 230, 2150, 2000, {"mane": .5, "beard": .5}, stage=5, outfit="robe", t=.3)
B.draw_ben(c2, 620, 2150, 2000, {"mane": .5, "beard": .5, "face": .8}, stage=5, outfit="robe", t=.3)
sf2.write_to_png(str(H / "out/moves/v2_hair_b.png"))
cl = Image.open(H / "out/moves/v2_hair_b.png").convert("RGB")
out = Image.new("RGB", (1600, 900 + 800), "white"); out.paste(im, (0, 0)); out.paste(cl, (400, 900))
d = ImageDraw.Draw(out)
for x, lab in labs: d.text((x - 40, 840), lab, fill=(0, 0, 0))
out.save(H / "out/moves/v2_hair.png")
