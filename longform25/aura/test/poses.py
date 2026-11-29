import sys; sys.path.insert(0, "..")
from rlib import *
sf = surf(W, H); c = cairo.Context(sf); c.set_source_rgb(*C("3a4450")); c.paint()
for row, y in enumerate((330, 660)):
    c.rectangle(0, y, W, 4); fill(c, C("6a7480"))
    for k in range(8):
        d = k * (1.15 * 300 if row else .55 * 300) / 8
        draw_char(c, MAX if row else JAY, 120 + k * 230, y, 300, walk_pose(d, 1, 300, run=bool(row)), 0)
y = 1040; c.rectangle(0, y, W, 4); fill(c, C("6a7480"))
c.rectangle(150 - 10, y - .2 * 300, 120, 12); fill(c, C("8a6a4a")); c.rectangle(150 + 90, y - .2 * 300, 10, .2 * 300); fill(c, C("8a6a4a")); c.rectangle(150 - 10, y - .2 * 300 - 110, 10, 110); fill(c, C("8a6a4a"))
draw_char(c, LILY, 160, y, 300, dict(face=1, sit=1, la=(.6, .9), ra=(.7, .8)), 0)
draw_char(c, MAX, 520, y, 300, dict(face=1, kneel=1, ra=(.9, .6), la=(.5, .4)), 0)
draw_char(c, SIS, 800, y, 300, dict(face=0, floor=1), 0) if False else draw_char(c, LILY, 820, y, 300, dict(face=1, floor=1, la=(-.6, 0), ra=(-.5, 0), expr="happy"), 0)
draw_char(c, MAX, 1150, y, 300, dict(face=0, sit=1), 0)
draw_char(c, JAY, 1500, y, 300, dict(face=1, rot=(-1.2, (1500, y)), expr="shock"), 0)
draw_char(c, KAI, 1800, y - 120, 300, dict(face=1, rot=(math.pi, (1800, y - 270)), la=(2.5, 0), ra=(2.5, 0)), 0)
sf.write_to_png("../out/poses.png")
