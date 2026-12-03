import sys; sys.path.insert(0, ".")
from rlib import *
from fcast import *
sf = surf(2400, 1350); c = cairo.Context(sf); c.set_source_rgb(.35, .4, .48); c.paint()
for k, ch in enumerate((LEO, MIA, MIA18, MIAOLD, MOMF, ZIA, VANCE)):
    draw_char(c, ch, 150 + k * 190, 620, None, dict(face=[0, 1, -1][k % 3], expr="happy" if k % 2 else "neutral"), 0)
    font(c, 22); text(c, ch.name, 110 + k * 190, 660, (1, 1, 1))
pod(c, 1600, 640, .9, frost_a=.8, mist=.5, inside=lambda c_: draw_char(c_, LEO, 1600, 600, 330, dict(face=0, expr="tired"), 0), screen=("YEAR 1000", "BATT 0%"))
pod(c, 2000, 640, .9, door=.6, age=.8)
seed_jar(c, 2300, 640, 1.2, glow_a=1)
robot(c, 200, 1300, 1., 0, eye="ff3a3a", arms=.7); robot(c, 420, 1300, .8, 1, eye="5ad0ff")
flying_car(c, 800, 900, 1.2, 1); flying_car(c, 800, 1100, 1., -1, "3a8ad8")
train(c, 1700, 900, 3, .8)
garbage_drone(c, 1250, 1220, .9, 0)
food_printer(c, 1700, 1340, 0, .6)
case(c, 2150, 1340, 200, 160, lambda c_, x, y: spinner(c_, x, y, 1.), "FIDGET SPINNER", "c. 2017 · use unknown")
sprout(c, 2350, 1300, 1.); apple(c, 2350, 1000)
hologram(c, lambda c_: draw_char(c_, MIAOLD, 1000, 1330, 300, dict(face=0), 0), 900, 950, 1100, 1340, 0)
to_pil(sf).convert("RGB").resize((1600, 900)).save("test/props.jpg")
