"""thumbnail = the answer to the title: you sit in the 1996 class between your kid-dad (backflip off the desk) and kid-mom.
A: 'MY DAD?!' arrow to Danny   B: split 1996 kid | 2026 dad"""
import sys
from core import *
from shlib import *
from fcast import *
from sh_b import fanclub, trash_can


def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-11, 12, 2):
        for dy in range(-11, 12, 2):
            if dx * dx + dy * dy <= 121: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10); YF = 1120
if v == "A":
    c = f.set("class96", (1250, 820, 1.35))
    for k, x in enumerate((560, 1960)): sit_desk(f, extra(60 + k, 340), x, YF, p=dict(expr="shock", la=(2.6, .3)))
    sit_desk(f, SAM, 900, YF, p=dict(expr="shock", mouth="open", la=(2.6, .3)))
    sit_desk(f, ROSA, 1650, YF, p=dict(expr="smug"))
    trash_can(c, 1420, YF, .9)
    f.ch(DANNY, 1330, 900, dict(face=1, expr="happy", mouth="grin", la=(2.8, .4), ra=(2.8, -.4), ll=(-.3, 1.3), rl=(-.2, 1.2), rot=(-2.6, (1330, 720)), noshadow=1))
    c = f.screen(); big(c, "MY DAD?!", 470, 200, 140, "ffd24a")
    c.set_source_rgb(1, .3, .3); c.set_line_width(14); c.move_to(780, 240); c.curve_to(880, 260, 960, 330, 1010, 420); c.stroke()
    c.new_path(); c.move_to(1030, 460); c.line_to(975, 415); c.line_to(1040, 395); fill(c, (1, .3, .3))
    big(c, "1996", 1650, 180, 90, "ff7ac8")
else:
    c = f.dark((0, 0, 0)); w = (W - 10) / 2
    mini_scene(c, 0, 0, w, H, "quarry", lambda cc: draw_char(cc, DANNY, 900, 1080, 355, dict(face=1, expr="happy", mouth="grin", la=(2.8, .4), ra=(2.8, -.4)), 3.), (900, 860, 3.0))
    mini_scene(c, w + 10, 0, w, H, "home26", lambda cc: draw_char(cc, DAD, 1200, 1120, 395, dict(face=0, expr="bored", la=CROSS, ra=CROSS), 3.), (1200, 860, 3.0))
    c.rectangle(w, 0, 10, H); fill(c, (1, 1, 1))
    big(c, "1996", w / 2, 200, 130, "ffd24a"); big(c, "2026", w + 10 + w / 2, 200, 130, "9ae8ff")
    big(c, "SAME GUY?!", W / 2, 1000, 120, "ffffff")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
