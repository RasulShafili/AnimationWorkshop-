import sys; sys.path.insert(0, "..")
from rlib import *
sf = surf(W, H); c = cairo.Context(sf)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("3a4a5a")); g.add_color_stop_rgb(1, *C("1e2630")); c.set_source(g); c.paint()
c.rectangle(0, 860, W, 220); fill(c, C("2a2f38"))
cast = [(MAX, dict(face=0, expr="smug", mouth="smile")), (JAY, dict(face=1, expr="shock", la=(.3, .3), ra=(2.6, .4))),
        (LILY, dict(face=-1, expr="happy", la=HIPS, ra=HIPS)), (KAI, dict(face=0, expr="neutral", mouth="line", la=POCKET, ra=POCKET)),
        (MOM, dict(face=0, expr="raised", la=HIPS, ra=CROSS)), (PRINCIPAL, dict(face=-1, expr="neutral", mouth="smile")), (SIS, dict(face=0, expr="neutral", look=(.5, -.5)))]
for k, (ch, p) in enumerate(cast):
    x = 170 + k * 265
    if ch is MAX: aura_fx(c, x, 860, ch.h, 1.3)
    draw_char(c, ch, x, 860, None, p, t=1.0)
    font(c, 30); e = c.text_extents(ch.name); c.set_source_rgb(1, 1, 1); c.move_to(x - e.x_advance / 2, 920); c.show_text(ch.name)
for k in range(8): draw_char(c, extra(k), 120 + k * 240, 1060, 160, dict(face=(k % 3) - 1), t=2.0)
vignette(c, .4); sf.write_to_png("../out/cast.png")
