"""cast reference sheet for Gemini thumbnails"""
from core import *
from slib import *
from fcast import MOM as MOM_
f = F(3., 0, 10); c = f.dark((.93, .91, .87))
c.rectangle(0, 0, W, H); fill(c, C("ece6dc")); c.rectangle(0, 760, W, 320); fill(c, C("d9d1c4"))
Y = 760
cast = [(JAY, "JAY (hero, 13)", dict(expr="shock")), (ZIA, "ZIA (best friend)", dict(expr="happy")), (BROCK, "BROCK (big kid)", dict(expr="smug")),
        (MOM_, "MOM", dict(expr="happy")), (KAI, "OLD KAI (janitor)", {}), (ENGINEER, "ENGINEER", {}), (NOVA, "NOVA (no panel)", {})]
for k, (ch, lb, p) in enumerate(cast):
    x = 160 + k * 265; q = dict(face=0); q.update(p); r = draw_char(c, ch, x, Y, ch.h * 1.25, q, 3.)
    if ch is JAY: eye_glow(f, r, 1.4)
    font(c, 24); text(c, lb, x - tw(c, lb) / 2, 810, C("2a2622"))
    if ch is not NOVA: hud(c, x, Y - ch.h * 1.25 - 30, info(ch.name.title(), 12 + k * 7, 90 - k * 9, st=40 + k * 5), s=.8, rows=3)
font(c, 40); s = "WHAT IF YOU COULD SEE EVERYONE'S STATS? - CAST"; text(c, s, W / 2 - tw(c, s) / 2, 70, C("2a2622"))
to_pil(f.sf).convert("RGB").save("out/cast_sheet.png")
