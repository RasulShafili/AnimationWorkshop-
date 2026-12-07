"""quick cast/props test sheet (not part of the film)"""
import sys; sys.argv = ['x']
from skit import *
import core
from core import F
from rlib import to_pil
from PIL import Image
def s1(f):
    c = f.set("kitchen", (1200, 700, 1.0))
    for k, ch in enumerate((OWEN, TESS, MIA, MOM, DAD, DANTE, HALE, SOLDIER, COACH)): f.ch(ch, 180 + k * 255, YF, dict(face=0, expr="happy"))
    c = f.screen(); day_hud(c, 7)
def s2(f):
    c = f.set("kitchen", (1200, 760, 1.0))
    jar(c, 300, 900, 1.2, 60, .5); cake13(c, 800, 900, 1.2, 1, t=f.t); bunny(c, 1200, 820, 1.5); notebook(c, 1600, 800, 1.2)
    bed_frame(c, 600, YF + 150, broken=1); paper_contract(c, 2000, 820, 1.2, .7); handprint(c, 2200, 500, 1.5); wall_hole(c, 1900, 500, 60)
def s3(f):
    c = f.set("canal", (1200, 700, 1.0)); cargo_ship(c, 1200, 900, .9, 1, -.04)
def s4(f):
    c = f.set("dam_face", (1200, 700, 1.0)); crack(c, [(1300, 300), (1260, 500), (1320, 700), (1250, 950), (1290, 1150)], 14, 1.)
    jets(c, [(1260, 500), (1320, 700), (1250, 950)], f.t); rock_slab(c, 400, 400, 300, 220)
    army_truck(c, 2100, 1300, .6); news_van(c, 300, 1300, .6)
for k, fn in enumerate((s1, s2, s3, s4)):
    f = F(1.0, 0, 5); fn(f); f.c.restore(); im = to_pil(f.sf).convert("RGB").resize((960, 540)); im.save(f"out/tc{k}.jpg")
ims = [Image.open(f"out/tc{k}.jpg") for k in range(4)]; S = Image.new("RGB", (1920, 1080))
for k, im in enumerate(ims): S.paste(im, ((k % 2) * 960, (k // 2) * 540))
S.save("out/test_cast.jpg")
