import sys; sys.path.insert(0, "..")
from sets import *
from PIL import Image
names = ["hospital", "nursery", "living_room", "playground", "kindergarten", "barbershop", "street_night", "kitchen_night"]
tiles = []
for n in names:
    bg = bake(SETS[n]); sf, c = frame_start(bg, Cam(1200, 760, 1.0))
    if n == "hospital": hospital_bed(c, 300, 1000, 1120); draw_char(c, DOCTOR, 1250, 1120, None, dict(face=-1, expr="shock", la_to=(1160, 1120 - .62 * 390), ra_to=(1185, 1120 - .66 * 390)), 1.); draw_baby(c, 1150, 1120 - .6 * 390, 110, dict(expr="smug"), 1.); draw_char(c, DAD, 1650, 1120, None, dict(face=-1, expr="shock"), 1.)
    if n == "nursery":
        for k in range(5): x = 500 + k * 330; draw_baby(c, x, 1120 - 200, 95, dict(expr="shock" if k != 2 else "smug", look=((2 - k) * .4, 0)), 1., blanket=["f0a8c8", "8ab4ee", "8ab4ee", "f0d070", "a8e0a8"][k]); crib(c, x, 1120)
    if n == "living_room": draw_char(c, MAX_TOD, 1100, 1140, None, walk_pose(40, 1, 165), 1.); draw_char(c, MOM, 700, 1120, None, dict(face=1, expr="shock"), 1.)
    if n == "playground": draw_char(c, MAX_KID, 1150, 1140, None, dict(face=1, expr="smug"), 1.)
    if n == "kindergarten": draw_char(c, MAX_KID, 1000, 1150, None, dict(face=1, expr="neutral"), 1.); draw_char(c, JAY_KID, 1350, 1150, None, dict(face=-1, expr="happy", la=(1.3, .3)), 1.)
    if n == "barbershop": barber_chair(c, 1200, 1140); draw_char(c, MAX_TOD, 1200, 1060, None, dict(face=0, sit=1, expr="smug"), 1.)
    c.restore(); vignette(c)
    tiles.append(to_pil(sf).convert("RGB").resize((640, 360)))
s = Image.new("RGB", (1280, 1440))
for i, t in enumerate(tiles): s.paste(t, ((i % 2) * 640, (i // 2) * 360))
s.save("../out/sets3.jpg")
