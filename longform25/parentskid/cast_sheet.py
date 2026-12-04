"""cast + props reference sheet (owner check + Gemini thumbnail reference)"""
from core import *
from shlib import *
from fcast import *
f = F(3., 0, 10); c = f.dark((.93, .91, .87))
c.rectangle(0, 0, W, H); fill(c, C("ece6dc")); c.rectangle(0, 720, W, 360); fill(c, C("d9d1c4"))
Y = 720
cast = [(SAM, "SAM (you, 2026)", dict(expr="happy")), (DANNY, "DANNY (dad at 14)", dict(expr="happy", ra=(2.6, .3))), (ROSA, "ROSA (mom at 14)", dict(expr="smug")),
        (BROCK, "BROCK (Hill Kids)", dict(expr="angry")), (MIKE, "MIKE (big brother)", {}), (DAD, "DAD (2026)", dict(expr="bored")),
        (MOM, "MOM (2026)", {}), (MAYOR, "MAYOR", {}), (TEACHER, "TEACHER", {})]
for k, (ch, lb, p) in enumerate(cast):
    x = 110 + k * 212; q = dict(face=0); q.update(p); draw_char(c, ch, x, Y, ch.h * 1.15, q, 3.)
    font(c, 20); text(c, lb, x - tw(c, lb) / 2, 760, C("2a2622"))
draw_char(c, SAM, 110, 1060, 260, dict(face=1, phones=1, expr="shock"), 3.)
cassette(c, 330, 960, .6); walkman(c, 490, 960, .6, 1); capsule(c, 720, 1050, .55, open_=1.)
skateboard(c, 960, 1000, .7); drumkit(c, 1160, 1060, .5, .5); boxy_car(c, 1450, 1060, .5); pickup(c, 1750, 1060, .45)
font(c, 40); s = "WHAT IF YOU WOKE UP WHEN YOUR PARENTS WERE KIDS? - CAST"; text(c, s, W / 2 - tw(c, s) / 2, 70, C("2a2622"))
to_pil(f.sf).convert("RGB").save("out/cast_sheet.png")
