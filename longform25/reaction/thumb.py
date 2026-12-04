"""thumbnail = the answer to the title: Max catches every ball in a frozen, slow-motion gym (A) / the 100x catch on the Sky Loop (B)."""
import sys
from core import *
from shlib import *
from rshlib import *


def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-11, 12, 2):
        for dy in range(-11, 12, 2):
            if dx * dx + dy * dy <= 121: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10)
if v == "A":
    c = f.set("gym", (1200, 760, 1.35))
    r = f.ch(MAX, 1050, YF, dict(face=1, expr="smug", la=(-.9, -.6), ra_to=(1170, YF - 330), look=(1, -.2)))
    dodgeball(c, r["hands"]["la"][0] - 20, r["hands"]["la"][1], 32); dodgeball(c, 1192, YF - 334, 32)
    for k, (x, y) in enumerate(((880, 520), (1240, 470), (900, 760), (1300, 640), (1420, 520))): dodgeball(c, x, y, 32, k, ["d83a3a", "3a6ad8", "e8b030"][k % 3], 1, 600, 0)
    f.ch(TYLER, 1640, YF, dict(face=-1, expr="shock", ra=(1.5, 0), la=(.6, .4)))
    f.ch(LENA, 640, YF, dict(face=1, expr="shock", mouth="o", ra=(1.3, 1.0), hold={"ra": lambda c_, hp, a: phone_hand(c_, hp, 1.6, rec=True)}))
    c = f.screen(); time_tint(c, .8); rain_slow(c, 3., 1, 160, 5, .5)
    big(c, "10x FASTER", 1300, 190, 130, "c6ff4a"); speed_meter(c, 230, 230, 10, a=1)
else:
    c = f.set("sky_high", (1170, 640, 1.65))
    import sh_c
    hl, hr, G, lx, yb = sh_c._scene(f); r = sh_c._max_ladder(f, lx, yb, 1., G, "determined", 1.); G = r["hands"]["ra"]
    sh_c._omar_at(f, G)
    c = f.screen(); time_tint(c, 1.)
    big(c, "100x", 330, 220, 170, "ff5a5a"); big(c, "ONE SECOND", W / 2, 1010, 110, "ffffff")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
