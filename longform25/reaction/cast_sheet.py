"""cast + props reference sheet (owner check + Gemini thumbnail reference)"""
from core import *
from rshlib import *
f = F(3., 0, 10); c = f.dark((.93, .91, .87))
c.rectangle(0, 0, W, H); fill(c, C("ece6dc")); c.rectangle(0, 720, W, 360); fill(c, C("d9d1c4"))
Y = 720
cast = [(MAX, "MAX (you, 14)", dict(expr="smug")), (OMAR, "OMAR (best friend)", dict(expr="happy")), (TYLER, "TYLER (athlete)", dict(expr="smug")),
        (LENA, "LENA (films it)", dict(expr="happy")), (MOM, "MOM", {}), (COACH, "COACH DIAZ", {}), (REYES, "DR. REYES", {}), (NEWS, "TV HOST", dict(expr="happy")),
        (OPERATOR, "RIDE OPERATOR", {})]
for k, (ch, lb, p) in enumerate(cast):
    x = 110 + k * 212; q = dict(face=0); q.update(p); draw_char(c, ch, x, Y, ch.h * 1.15, q, 3.)
    font(c, 20); text(c, lb, x - tw(c, lb) / 2, 760, C("2a2622"))
dodgeball(c, 120, 1000, 34); school_bus(c, 420, 1060, .3); stroller(c, 700, 1060, .6); flower_pot(c, 850, 1050, .6)
pitch_machine(c, 1000, 1060, .45); estop(c, 1190, 960, .5); coaster_car(c, 1380, 1040, 0, 3, 1.4); fire_truck(c, 1700, 1060, .35)
font(c, 40); s = "WHAT IF YOUR REACTION TIME WAS 10x FASTER? - CAST"; text(c, s, W / 2 - tw(c, s) / 2, 70, C("2a2622"))
to_pil(f.sf).convert("RGB").save("out/cast_sheet.png")
