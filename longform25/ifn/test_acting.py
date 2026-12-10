"""Acting library test sheet: every pose on Owen (+ pair poses). out/acting_test.jpg"""
import sys, os, math, cairo
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import ifnlib as I, acting as A
from ifnlib import Ch, draw_char, C
from PIL import Image, ImageDraw, ImageFont
OWEN = Ch("OWEN", "2f7de1", hair_col="69452f"); MOM = Ch("MOM", "cf474d", hair="long", hair_col="4d3129")
ROSIE = Ch("ROSIE", "e574a4", hair="buns", hair_col="785039"); KAI = Ch("KAI", "e8842f", head="3a2a24", hair="curly", hair_col="34221b")
CW, CH_, HS, FL = 420, 460, 300, 420
def cell(name, draw):
    sf = I.surf(CW, CH_); c = cairo.Context(sf); c.set_source_rgb(*C("eef1f6")); c.paint()
    c.rectangle(0, FL, CW, CH_ - FL); c.set_source_rgb(*C("c9ccd4")); c.fill()
    draw(c); im = I.to_pil(sf).convert("RGB"); d = ImageDraw.Draw(im)
    d.text((8, 6), name, fill="#111", font=ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/NunitoHeavy.ttf"), 22))
    return im
cells = []
for name, fn in A.LIBRARY.items():
    args = {"t": .3} if "t" in fn.__code__.co_varnames[:fn.__code__.co_argcount] else {}
    if name == "hammer_overhead": args = {"k": 0.}
    p = fn(**args)
    cells.append(cell(name, lambda c, p=p: draw_char(c, OWEN, CW / 2, FL, HS, p, .3)))
cells.append(cell("hammer k=1", lambda c: draw_char(c, OWEN, CW / 2, FL, HS, A.hammer_overhead(1.), .3)))
def hugmk(Ha, Hb, ca, cb, k=1.):
    def f(c):
        (ax, pa), (bx, pb) = A.hug_pair(120, 300, FL, Ha, Hb, k)
        draw_char(c, ca, ax, FL, Ha, pa, .3); draw_char(c, cb, bx, FL, Hb, pb, .3)
    return f
cells.append(cell("hug_pair mom+rosie", hugmk(HS * 1.18, HS * .74, MOM, ROSIE)))
cells.append(cell("hug_pair owen+kai", hugmk(HS * .95, HS * .95, OWEN, KAI)))
def hh(c):
    pa, pb = A.hold_hands(150, 270, FL, HS * .95, HS * .74); draw_char(c, OWEN, 150, FL, HS * .95, pa); draw_char(c, ROSIE, 270, FL, HS * .74, pb)
cells.append(cell("hold_hands", hh))
def gc(c):
    draw_char(c, OWEN, 280, FL, HS * .9, A.slump(-1)); draw_char(c, KAI, 130, FL, HS * .9, A.grab_collar(130, 280, FL, HS * .9, HS * .9))
cells.append(cell("grab_collar", gc))
def sh(c):
    draw_char(c, ROSIE, 280, FL, HS * .74, A.slump(-1)); draw_char(c, MOM, 120, FL, HS * 1.1, A.hand_on_shoulder(120, 280, FL, HS * 1.1, HS * .74))
cells.append(cell("hand_on_shoulder", sh))
cols = 6; rows = math.ceil(len(cells) / cols)
S = Image.new("RGB", (cols * CW, rows * CH_), "white")
for i, im in enumerate(cells): S.paste(im, ((i % cols) * CW, (i // cols) * CH_))
S.save(f"{D}/out/acting_test.jpg", quality=88); print(S.size, len(cells))
