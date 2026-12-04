"""character reference sheet for Gemini thumbnails: the real cast in one image, labelled"""
from core import *
from shlib import *
from fcast import *
f = F(3., 0, 10); c = f.dark((.93, .91, .87))
c.rectangle(0, 0, W, H); fill(c, C("ece6dc"))
c.rectangle(0, 900, W, 180); fill(c, C("d9d1c4"))
Y = 900
pod(c, 170, Y, .78, door=.0, frost_a=.0, t=2., screen=("POD 7", "OPEN"))
draw_char(c, LEO, 440, Y, 520, dict(face=0, expr="shock", la=(2.6, .3), ra=(1.2, 1.2), hold={"ra": jar_hold(1., 1.)}), 3.)
draw_char(c, ZIA, 730, Y, 500, dict(face=0, expr="happy", la=(.3, .2), ra=(.3, .2)), 3.)
draw_char(c, MIA, 960, Y, 330, dict(face=0, expr="happy"), 3.)
draw_char(c, MOMF, 1160, Y, 540, dict(face=0, expr="neutral"), 3.)
draw_char(c, VANCE, 1410, Y, 560, dict(face=0, expr="angry", la=(.3, .2), ra=(.3, .2)), 3.)
robot(c, 1700, Y - 190, 1.1, 3., face=0)
font(c, 30)
for x, s in [(170, "POD 7"), (440, "LEO (hero)"), (730, "ZIA"), (960, "MIA (sister)"), (1160, "MOM"), (1410, "VANCE (villain)"), (1700, "ROBOT")]:
    text(c, s, x - tw(c, s) / 2, 980, C("2a2622"))
font(c, 44); s = "WHAT IF YOU WERE FROZEN FOR 1,000 YEARS? - CAST"; text(c, s, W / 2 - tw(c, s) / 2, 90, C("2a2622"))
to_pil(f.sf).convert("RGB").save("out/cast_sheet.png")
