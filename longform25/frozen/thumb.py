"""thumbnail = the answer to the title: Leo bursts out of the frosty pod into the year-3026 city. A: 'YEAR 3026?!'  B: split 2026 | 3026"""
import sys
from core import *
from shlib import *
from fcast import *
from tpl import stamp
from sh_a import cars_flow


def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-11, 12, 2):
        for dy in range(-11, 12, 2):
            if dx * dx + dy * dy <= 121: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10); c = f.set("city3026", (1200, 760, 1.25))
cars_flow(c, 2., 520, 12, 3, .7); train(c, 2100, 520, 4, .7, 1)
pod(c, 1500, 1180, 1.25, door=.85, frost_a=.9, mist=.8, t=2., lit="5aff8a", age=.6, screen=("YEAR 3026", "OPEN"))
for k in range(26):                                                   # ice shards flying out
    a = -2.6 + k * .2; r = 200 + (k * 53) % 300; x, y = 1500 + math.cos(a) * r, 760 + math.sin(a) * r * .7
    c.new_path(); c.move_to(x, y); c.line_to(x + 18, y + 6); c.line_to(x + 4, y + 22); fill(c, (.85, .95, 1, .9))
f.ch(LEO, 1180, 1180, dict(face=0, expr="shock", mouth="open", la=(2.7, .3), ra_to=(1290, 860)), h=520)
seed_jar(c, 1290, 900, 1.0, 1.)
c = f.screen()
if v == "A": big(c, "YEAR 3026?!", W / 2 - 380, 230, 170, "ffffff")
else:
    big(c, "2026", 330, 220, 150, "9ae8ff"); big(c, "→ 3026", 900, 220, 150, "ffd24a")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
