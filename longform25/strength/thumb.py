"""thumbnail = the answer to the title: A) Finn bursting into every shape at once (cheetah, elephant, eagle, whale, cloud) in a lime swirl, bubble 'I CAN BE ANYTHING!';
B) the elephant stopping the runaway bus one step from the little girl — 'BUS vs ME'."""
import sys
from core import *
from kit import *
import sh_a


def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-11, 12, 2):
        for dy in range(-11, 12, 2):
            if dx * dx + dy * dy <= 121: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10)
if v == "A":
    c = f.set("hill_city", (1500, 760, 1.15))
    c = f.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .25); c.fill(); glow(c, 960, 620, 900, "c6ff4a", .45)
    r = random.Random(3)
    for k in range(60): a = r.random() * 6.28; d = r.uniform(200, 900); c.new_path(); c.arc(960 + math.cos(a) * d, 600 + math.sin(a) * d * .6, r.uniform(4, 12), 0, 7); fill(c, LIME, .8)
    for k in range(3): c.new_path(); c.arc(960, 600, 300 + 130 * k, k, k + 3.6); c.set_source_rgba(*LIME, .7); c.set_line_width(10); c.stroke()
    storm_cloud(c, 1500, 190, 700, 3., 1, eye="finn", rain=.0)
    wing_bird(c, 420, 230, 1.6, 1, 3.1, col="6a4a30", kind="eagle", span=1.2)
    quad(c, 1520, 1060, .55, -1, 3., 0, sp=ELEPHANT, pose=dict(head_kw=dict(trunk_up=.7)))
    quad(c, 360, 1040, .75, 1, 3., 1, dist=300, sp=CHEETAH)
    whale(c, 1660, 600, .32, -1, 3.)
    rf = draw_char(c, FINN, 960, 1220, 900, dict(face=0, expr="happy", mouth="open", la=(2.5, .5), ra=(2.5, .5)), 3.)
    hx, hy = rf["head"]
    for sd in (-1, 1): glow(c, hx + sd * rf["R"] * .38, hy - rf["R"] * .05, 70, "c6ff4a", .9)
    bubble(c, 520, 560, "I CAN BE ANYTHING!", 46, (.6, 1))
    big(c, "ANYTHING?!", 1400, 1010, 130, "c6ff4a")
else:
    c = f.set("hill_city", (1700, sh_a.gy(1700) - 230, 1.55))
    xe = sh_a.EX + 30; bus_on_road(c, xe - 1000, 3., 200, 1., sparks=1., crumple=1, driver=sh_a.drv())
    sh_a.ele(c, xe, f, 1); concrete_chunks(c, xe - 230, sh_a.gy(xe) - 300, 3.1, 3.0, n=12)
    f.ch(GIRL6, sh_a.GX + 120, sh_a.gy(sh_a.GX) - 10, dict(face=-1, expr="shock", la=(.3, 1.6), ra=(.2, .2)), sh_a.KID)
    c = f.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(1, .9, .4, .05); c.fill()
    big(c, "BUS vs ME", 480, 200, 140, "ffd24a"); big(c, "6,000 KG", 1520, 1000, 90, "c6ff4a")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
