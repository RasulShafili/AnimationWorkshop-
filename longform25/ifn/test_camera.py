"""Camera grammar test: one kitchen scene (Mom + Owen) in every shot size + moves → out/camera_test.jpg"""
import os, sys, cairo
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import ifnlib as I, acting as A, sets_kit as K, camera as CM
from ifnlib import Ch, draw_char
from PIL import Image, ImageDraw, ImageFont
OWEN = Ch("OWEN", "2f7de1", hair_col="69452f"); MOM = Ch("MOM", "cf474d", hair="long", hair_col="4d3129")
m = K.MARKS["kitchen"]; F = m["floor_y"]; xm, xo = m["stand"]["mother"][0], m["stand"]["child"][0]
HO, HM = 329, 390
set_img = K.bake("kitchen", "day")

def cast(c, t=.3):
    draw_char(c, MOM, xm, F, HM, A.merge(A.talk(t, 1), emo="sad"), t)
    draw_char(c, OWEN, xo, F, HO, A.merge(A.plead(t, -1), emo="shock"), t)

def owen_shoulder(c):
    draw_char(c, OWEN, xo, F, HO, A.merge(A.talk(.3, -1)), .3)

def mom_only(c, t=.3):
    draw_char(c, OWEN, xo, F, HO, A.merge(A.plead(t, -1), emo="shock"), t)
    pass

shots = [
    ("WIDE", CM.frame((xm + xo) / 2, F, HO, "wide"), "wide", cast, None),
    ("FULL two-shot", CM.two_shot(xm, xo, F, HO, "full", Hb=HM), "full", cast, None),
    ("MEDIUM two-shot", CM.two_shot(xm, xo, F, HO, "medium", Hb=HM), "medium", cast, None),
    ("MCU Mom (look room)", CM.frame(xm, F, HM, "mcu", 1), "mcu", cast, None),
    ("CU Owen", CM.frame(xo, F, HO, "cu", -1), "cu", cast, None),
    ("OTS: Owen fg blurred", CM.ots(xo, xm, F, HM, "mcu"), "mcu",
     lambda c: draw_char(c, MOM, xm, F, HM, A.merge(A.talk(.3, 1), emo="sad"), .3), owen_shoulder),
    ("INSERT final notice", CM.insert(*m["hands"]["notice"], 260), "cu", cast, None),
    ("DUTCH (climax only)", CM.frame(xo, F, HO, "medium", -1, rot=.08), "medium", cast, None),
]
tiles = []
for name, k, size, fn, fg in shots:
    tiles.append((name, CM.render_shot(set_img, k, fn, size, fg)))
k0 = CM.frame(xm, F, HM, "medium", 1)
for i, t in enumerate((0, 2, 4)):
    tiles.append((f"push 6%/s t={t}s", CM.render_shot(set_img, CM.push(k0, t, 4, .06), cast, "medium")))
tiles.append(("shake t_hit+.05", CM.render_shot(set_img, CM.shake(k0, .05, 0, 40), cast, "medium")))
tw, th, cols = 480, 270, 4
S = Image.new("RGB", (cols * tw + (cols + 1) * 8, ((len(tiles) + cols - 1) // cols) * (th + 34) + 8), "#1c1c22")
d = ImageDraw.Draw(S); f = ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/NunitoHeavy.ttf"), 20)
for i, (n, im) in enumerate(tiles):
    r, cc = divmod(i, cols); x, y = 8 + cc * (tw + 8), 8 + r * (th + 34)
    S.paste(im.resize((tw, th), Image.LANCZOS), (x, y)); d.text((x + 4, y + th + 4), n, fill="#fff", font=f)
S.save(f"{D}/out/camera_test.jpg", quality=88); print(S.size)
