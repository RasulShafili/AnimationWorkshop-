"""thumbnail: saucer behind, Eli holds a hologram of his machine on his palm, Nora amazed, 'YOU BUILT THIS?!'"""
import sys
from core import *
from shlib import *
from cast import *

def holo(c, x, y, s, t):
    c.push_group(); machine(c, x, y, s, t, on=1.)
    c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(.45, 1, .95, .55); c.paint()
    c.pop_group_to_source(); c.paint_with_alpha(.85)
    glow(c, x + 20 * s, y - 110 * s, 240 * s, "8af0e8", .4)
    for k in range(13): c.rectangle(x - 150 * s, y - 250 * s + k * 20 * s, 350 * s, 2.5 * s); c.set_source_rgba(.7, 1, .97, .22); c.fill()

def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-10, 11, 2):
        for dy in range(-10, 11, 2):
            if dx * dx + dy * dy <= 100: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))

v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10); c = f.set("city_ship", (1200, 820, 2.4))
saucer(c, 1200, 705, 520, 2., beam=.0)
f.ch(NORA, 1440, 1150, dict(face=0, expr="shock", mouth="open", la_to=(1400, 900), ra_to=(1480, 900), look=(-1, -.3)))
f.ch(ELI, 990, 1150, dict(face=1, expr="happy", ra_to=(1106, 950), la=DOWN))
palm = (1108, 942)
c.new_path(); c.move_to(palm[0] - 10, palm[1]); c.line_to(palm[0] - 80, palm[1] - 150); c.line_to(palm[0] + 100, palm[1] - 150); c.line_to(palm[0] + 10, palm[1]); c.close_path(); c.set_source_rgba(.55, 1, .95, .2); c.fill()
holo(c, palm[0] - 10, palm[1] - 45, .45, 2.)
c = f.screen()
big(c, "YOU BUILT THIS?!", W / 2, 165, 150 if v == "A" else 130, "ffffff" if v == "A" else "ffd24a")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
