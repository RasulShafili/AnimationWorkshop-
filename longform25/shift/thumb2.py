"""clickbait thumbnails v2 (owner 2026-12-06: 'show what he can do, interesting, full clickbait').
A) huge glowing-eyed Finn points at the elephant crushing the bus — 'THAT'S ME!' — cheetah, eagle, flying whale all around, red circle + arrow, 'ANY ANIMAL?!'
C) huge Finn in the centre, six round windows of his powers around him (bus/elephant, fire/condor, ship/whale, storm cloud, cat, lamp) — 'PICK ONE?!'"""
import sys
from core import *
from kit import *
import sh_a

T = 3.


def big(c, txt, x, y, size, col, rot=-.04):
    c.save(); c.translate(x, y); c.rotate(rot); font(c, size); w = tw(c, txt)
    c.new_path(); tpath(c, txt, -w / 2, 0); c.set_source_rgb(0, 0, 0); c.set_line_width(size * .22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*C(col)); c.fill(); c.restore()


def red_circle(c, x, y, rx, ry, w=14):
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 6.6); c.restore(); c.set_source_rgb(*C("ff2a2a")); c.set_line_width(w); c.stroke()


def red_arrow(c, p0, p1, w=22):
    line(c, [p0, p1], C("ff2a2a"), w); a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    c.new_path(); c.move_to(p1[0] + math.cos(a) * 40, p1[1] + math.sin(a) * 40)
    for s_ in (2.5, -2.5): c.line_to(p1[0] + math.cos(a + s_) * 60, p1[1] + math.sin(a + s_) * 60)
    c.close_path(); fill(c, C("ff2a2a"))


def burst(c, x, y, r, col="ffd24a", n=14):
    c.new_path()
    for k in range(n * 2):
        a = k * math.pi / n; rr = r if k % 2 == 0 else r * .55; c.line_to(x + math.cos(a) * rr, y + math.sin(a) * rr)
    c.close_path(); fill(c, C(col))


def finn_big(f, x, y, h, la, ra, expr="happy"):
    r = f.ch(FINN, x, y, dict(face=0, expr=expr, mouth="open", la=la, ra=ra), h)
    hx, hy = r["head"]; R = r["R"]
    for sd in (-1, 1): glow(f.c, hx + sd * R * .38, hy - R * .05, R * .55, "c6ff4a", .95)
    return r


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(T, 0, 10)
if v == "A":
    c = f.set("hill_city", (1650, 700, 1.25))
    c = f.screen()
    g = cairo.RadialGradient(620, 620, 50, 620, 620, 900); g.add_color_stop_rgba(0, .78, 1, .29, .55); g.add_color_stop_rgba(1, .78, 1, .29, 0); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    burst(c, 1430, 640, 330, "ffd24a"); burst(c, 1430, 640, 230, "fff4c0")
    city_bus(c, 1080, 930, .78, 1, T, 200, .06, 1., crumple=1, driver=sh_a.drv())
    quad(c, 1560, 1000, .62, -1, T, 0, sp=ELEPHANT, pose=dict(front_a=.22, back_a=-.18, head_kw=dict(trunk_up=.6)))
    concrete_chunks(c, 1350, 640, T + .1, T, n=16); glass(c, 0, 0) if False else None
    for k in range(10): r_ = random.Random(k); line(c, [(1340, 700), (1340 - r_.uniform(80, 260), 700 + r_.uniform(-200, 200))], (1, 1, 1, .9), 6)
    whale(c, 1420, 170, .34, -1, T)
    wing_bird(c, 1830, 300, 1.0, -1, T + .2, col="6a4a30", kind="eagle", span=1.2)
    quad(c, 300, 1010, .8, 1, T, 1, dist=420, sp=CHEETAH); speed_lines(c, -100, 200, 860, 1000, T, n=14, f=1, a=.7)
    crowd_film(f, [1880, 1960], 1100, h=300, f=-1)
    r = finn_big(f, 620, 1700, 1500, la=(2.75, .35), ra=(1.55, .05), expr="happy")
    hx, hy = r["head"]; R = r["R"]
    red_circle(c, 1560, 760, 300, 230); red_arrow(c, (900, 470), (1270, 560))
    bubble(c, 960, 330, "THAT'S ME!", 60, (-.7, 1))
    big(c, "ANY ANIMAL?!", 520, 160, 120, "ffd24a")
    vignette(c, .35)
else:
    c = f.dark((.06, .07, .12))
    c.rectangle(0, 0, W, H); g = cairo.RadialGradient(960, 600, 50, 960, 600, 1000); g.add_color_stop_rgb(0, *C("3a5a2a")); g.add_color_stop_rgb(1, *C("0e1420")); c.set_source(g); c.fill()
    for k in range(80): r_ = random.Random(k); a = r_.random() * 6.28; d = r_.uniform(150, 1000); c.new_path(); c.arc(960 + math.cos(a) * d, 600 + math.sin(a) * d * .6, r_.uniform(3, 10), 0, 7); fill(c, LIME, .7)
    wins = [((330, 290), "hill_city", (1500, 760, 1.4), lambda c_: (bus_on_road(c_, EX_ - 1000, T, 200, 1., sparks=1., crumple=1), quad(c_, EX_, sh_a.gy(EX_), sh_a.SC, -1, T, 0, sp=ELEPHANT, pose=dict(front_a=.22, back_a=-.18, head_kw=dict(trunk_up=.55)))), "ELEPHANT"),
            ((330, 800), "street_night", (1250, 600, 1.2), lambda c_: (apartment_fire(c_, 890, 1060, T, 1.), wing_bird(c_, 1600, 520, 2.0, -1, T, col="1e1e22", kind="condor", span=1.5)), "CONDOR"),
            ((1590, 290), "sea_day", (1300, 760, 1.2), lambda c_: (cruise_ship(c_, 1250, 860, .9, T), whale(c_, 1500, 980, .9, -1, T, blow=.8)), "WHALE"),
            ((1590, 800), "forest_fire", (1200, 600, 1.0), lambda c_: (fire_line(c_, -100, 2500, 1100, 360, T), storm_cloud(c_, 1200, 260, 2000, T, 1, rain=.8)), "STORM"),
            ((960, 140), "bedroom_night", (1160, 1075, 7.0), lambda c_: quad(c_, 1150, 1120, .8, 1, T, 0, sp=FCAT, look=(.3, -.3)), "CAT")]
    EX_ = sh_a.EX + 30
    for (cx, cy), sn, cam, fn, lab in wins:
        rr = 210 if lab != "CAT" else 120
        c.save(); c.new_path(); c.arc(cx, cy, rr, 0, 7); c.clip()
        mini_scene(c, cx - rr, cy - rr, 2 * rr, 2 * rr, sn, fn, cam); c.restore()
        c.new_path(); c.arc(cx, cy, rr, 0, 7); c.set_source_rgb(*LIME); c.set_line_width(12); c.stroke()
        font(c, 40 if rr > 150 else 30); w_ = tw(c, lab); c.new_path(); rrect(c, cx - w_ / 2 - 18, cy + rr - 34, w_ + 36, 58, 14); fill(c, INK); text(c, lab, cx - w_ / 2, cy + rr + 10, LIME)
    for (cx, cy), *_ in wins[:4]:
        dx, dy = cx - 960, cy - 600; d = math.hypot(dx, dy); red_arrow(c, (960 + dx / d * 260, 600 + dy / d * 200), (cx - dx / d * 240, cy - dy / d * 230), 16)
    r = finn_big(f, 960, 1640, 1350, la=(2.6, .4), ra=(2.6, .4), expr="happy")
    big(c, "PICK ONE?!", 960, 1010, 120, "ffd24a", rot=-.02)
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)
