import sys; sys.path.insert(0, "..")
from cast import *
sf = surf(W, H); c = cairo.Context(sf); c.set_source_rgb(*C("3a4450")); c.paint()
draw_char(c, ELI, 200, 950, None, dict(face=0, expr="neutral"), 1.)
draw_char(c, NORA, 470, 950, None, dict(face=-1, expr="happy", la_to=(430, 720), ra=(1.2, .3), hold={"la": lambda c_, hp, a_: violin(c_, hp)}), 1.)
draw_char(c, GENERAL, 760, 950, None, dict(face=0, expr="angry", la=HIPS, ra=HIPS), 1.)
alien(c, 1100, 950, 460, 1., dict(expr="angry", crown=1))
alien(c, 1400, 950, 700, 1.); drone(c, 1700, 400, 1., 1.); machine(c, 1700, 950, 1., 1., on=1.)
sf.write_to_png("../out/cast_ia.png")
