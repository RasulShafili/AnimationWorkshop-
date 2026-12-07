import cairo
"""strength: cast + story props + the DAY counter. Imported by sh_a/sh_b/sh_c/sh_d (from skit import *).
RULES: strength doubles every midnight (Day n = x2^n); body tough, weight normal; feather mode = slow open hands."""
from kitbase import *
import asets  # noqa: night sets (hilltop, highway_night …)
import gsets  # noqa: this film's sets
from rlib import RING
from sets import _clock, _window
from fcast import _blob
from rcast import dodgeball, car_big, school_bus, cracked_phone, plate
from fcast import jets, concrete_chunks, splash, mist, water_surface, flood_wave, newspaper
from cast import helicopter

RING[0] = 0.
YF = 1120

# ---------------------------------------------------------------- cast (black heads = house style; mixed cast)
OWEN = Ch("OWEN", 350, "d83a3a", "b02a2a", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy", extra={"hoodie": 1})
TESS = Ch("TESS", 340, "3a9a5a", "2a7a44", "2b2440", "f4f4f4", "braids", "1e1410", kind="girl", extra={"jacket": 1, "glasses": 1})
MIA = Ch("MIA", 235, "f2c94c", "d8a838", "f2c94c", "e85a7a", "pigtails", "6a4024", sleeves="short", kind="girl", headk=1.32, extra={"skirt": "f2c94c"})
MOM = Ch("MOM", 385, "6ab8c8", "4a98a8", "6ab8c8", "f4f4f4", "bun", "6a3a22", kind="woman")
DAD = Ch("DAD", 400, "f08a2c", "d06a1a", "2e3240", "3a2a20", "short", "4a2e1e", kind="man", extra={"cap": "f2b020", "beard": "4a2e1e", "beard_k": .5})
DAD_HOME = Ch("DAD", 400, "4a7a9a", "3a6a8a", "2e3240", "3a2a20", "short", "4a2e1e", kind="man", extra={"beard": "4a2e1e", "beard_k": .5})
DANTE = Ch("DANTE", 440, "4a4e5a", "3a3e48", "2a2a34", "f4f4f4", "buzz", "5a5a64", sleeves="short", kind="boy")
HALE = Ch("HALE", 405, "8a7a52", "6e6040", "6e6040", "1a1a1a", "short", "a8a8a8", kind="man", extra={"officer": "6e6040", "mous": "d8d8d8", "medals": 1, "tie": "3a3a2a"})
SOLDIER = Ch("SOLDIER", 400, "6a7a48", "5a6a3a", "5a6a3a", "2a2a20", "short", "1a1a1a", kind="man", extra={"cap": "5a6a3a"})
COACH = Ch("COACH", 395, "2a4ab0", "1e3a90", "2a2a34", "f4f4f4", "bald", "1a1a1a", kind="man", extra={"cap": "d83a3a"})
REPORTER = Ch("REPORTER", 380, "c84a6a", "a83a5a", "2a2a34", "2a2a2e", "bun", "3a2416", kind="woman", extra={"jacket": 1})
NEWSM = Ch("NEWS", 395, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "short", "2a1c14", kind="man", extra={"jacket": 1, "tie": "d83a3a"})
SAILOR = Ch("SAILOR", 395, "f4f4f6", "d8dce4", "1e2a48", "1a1a1a", "short", "1e1410", kind="man", extra={"cap": "f4f4f6"})
ENGR = Ch("ENGR", 395, "f08a2c", "d06a1a", "2e3240", "3a2a20", "short", "1e1410", kind="woman", extra={"cap": "f2b020"})
AGENT = Ch("AGENT", 400, "2a4a8a", "1e3a70", "2a2a34", "1a1a1a", "quiff", "3a2416", kind="man", extra={"jacket": 1, "tie": "c8a030"})
OWEN_DIM = .0


def day_mult(n):
    return 2 ** n


def mult_txt(n):
    v = 2 ** n
    if v >= 10 ** 9: return f"x{v / 1e9:.1f} BILLION".replace(".0 ", " ")
    return f"x{v:,}"


def day_hud(c, n, a=1., y=120, sub="STRONGER"):
    """top-left DAY counter: big 'DAY 7' + red multiplier pill. Screen coords."""
    if a <= 0: return
    c.save(); c.push_group()
    font(c, 64); t1 = f"DAY {n}"; w1 = tw(c, t1)
    c.new_path(); rrect(c, 60, y, w1 + 60, 92, 22); fill(c, (0.06, .07, .1), .82)
    text(c, t1, 90, y + 70, C("f4f4f4"))
    font(c, 42); t2 = mult_txt(n) + " " + sub; w2 = tw(c, t2)
    c.new_path(); rrect(c, 60, y + 104, w2 + 48, 66, 18); fill(c, C("e8402a"))
    text(c, t2, 84, y + 150, C("ffffff"))
    c.pop_group_to_source(); c.paint_with_alpha(clamp(a)); c.restore()


def day_flip(F_, n0, n1, t0, d=.6, y=120):
    """counter that rolls n0 → n1 at shot time t0 (midnight beat)"""
    q = clamp((F_.u - t0) / d); n = n0 if q < .5 else n1
    c = F_.screen(); s_ = 1 + .25 * math.sin(q * math.pi)
    c.save(); c.translate(60, y); c.scale(s_, s_); c.translate(-60, -y); day_hud(c, n, 1, y); c.restore()


# ---------------------------------------------------------------- props
def jar(c, x, y, s=1., lid_off=0., lid_ang=0., pickles=True):
    """pickle jar standing on y (bottom); lid lifts by lid_off px (unscaled) and spins"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -46, -150, 92, 150, 22); fill(c, (.75, .88, .8, .55))
    if pickles:
        for k, (px, py) in enumerate(((-18, -40), (14, -60), (-10, -95), (18, -110), (-20, -125))):
            c.new_path(); ell(c, px, py, 13, 30, .3 * (k % 2 - .5)); fill(c, C("6a8a2a"))
    c.new_path(); rrect(c, -46, -150, 92, 150, 22); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4); c.stroke()
    line(c, [(-30, -135), (-30, -30)], (1, 1, 1, .5), 6)
    c.new_path(); rrect(c, -40, -100, 80, 40, 6); fill(c, C("f4ecd8")); font(c, 16); text(c, "PICKLES", -34, -74, C("2a5a2a"))
    c.save(); c.translate(0, -158 - lid_off); c.rotate(lid_ang)
    c.new_path(); rrect(c, -44, -14, 88, 24, 6); fill(c, C("d8a020"))
    for k in range(-36, 40, 10): line(c, [(k, -12), (k, 8)], C("b08010"), 2)
    c.restore(); c.restore()


def cake13(c, x, y, s=1., lit=1., n=13, t=0.):
    """birthday cake (bottom at y) with n candles; lit 0..1 (flames)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); ell(c, 0, 4, 200, 22); fill(c, C("e8e8ee"))
    c.new_path(); rrect(c, -170, -130, 340, 130, 18); fill(c, C("6a3a24"))
    c.new_path(); rrect(c, -170, -140, 340, 46, 18); fill(c, C("f8f0f4"))
    for j in range(9): c.new_path(); c.arc(-150 + j * 37.5, -96, 16, 0, 3.14); fill(c, C("f8f0f4"))
    for j in range(12): c.new_path(); c.arc(-150 + j * 27, -60 + (j % 3) * 14, 5, 0, 7); fill(c, C(["e84a4a", "4ab0e8", "f2c94c"][j % 3]))
    for k in range(n):
        cx = -150 + k * 300 / max(n - 1, 1); col = ["e85a7a", "5ab0e8", "f2c94c", "6ad08a"][k % 4]
        c.rectangle(cx - 5, -196, 10, 56); fill(c, C(col))
        if lit > 0:
            fl = 1 + .15 * math.sin(t * 17 + k)
            c.new_path(); ell(c, cx, -210, 7 * fl, 15 * fl); fill(c, C("ffb030"), lit); c.new_path(); ell(c, cx, -206, 3.5, 8); fill(c, C("fff4c0"), lit)
            glow(c, cx, -210, 34, "ffc860", .3 * lit)
        else:
            c.new_path(); c.arc(cx, -214 - 20 * math.sin(k), 6, 0, 7); c.set_source_rgba(.85, .85, .9, .35); c.fill()
    c.restore()


def bunny(c, x, y, s=1., ang=0.):
    """small stuffed bunny, (x, y) = its centre"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for dx in (-12, 12): c.new_path(); ell(c, dx, -54, 9, 26, dx * .02); fill(c, C("f4e8ec")); c.new_path(); ell(c, dx, -52, 4, 16); fill(c, C("f0b8c8"))
    c.new_path(); c.arc(0, -22, 24, 0, 7); fill(c, C("f4e8ec")); c.new_path(); ell(c, 0, 18, 26, 30); fill(c, C("f4e8ec"))
    for dx in (-9, 9): c.new_path(); c.arc(dx, -26, 3.5, 0, 7); fill(c, C("2a2a2a"))
    c.new_path(); c.arc(0, -16, 3, 0, 7); fill(c, C("e88aa8"))
    c.restore()


def notebook(c, x, y, s=1., rows=("2", "4", "8", "16", "32"), title="OWEN x2?", a=1.):
    """Tess's open notebook (x, y = centre)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.push_group()
    c.new_path(); rrect(c, -170, -120, 340, 240, 10); fill(c, C("2a4a7a"))
    for sx in (-1, 1): c.new_path(); rrect(c, -160 if sx < 0 else 4, -110, 156, 220, 6); fill(c, C("fbf8ee"))
    for k in range(8): line(c, [(-150, -70 + k * 24), (150, -70 + k * 24)], (.55, .7, .9, .5), 2)
    font(c, 22); text(c, title, -150, -82, C("c83a3a"))
    for k, r_ in enumerate(rows):
        col = C("1a1a2a"); xx = -140 if k < 5 else 20; yy = -46 + (k % 5) * 30
        font(c, 26); text(c, r_, xx, yy, col)
    line(c, [(0, -110), (0, 110)], (0, 0, 0, .25), 3)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def steel_spoon(c, hand, s=1., ang=-.6):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    line(c, [(0, 0), (0, -70)], C("8a929a"), 10); c.new_path(); ell(c, 0, -86, 15, 21); fill(c, C("b8c0c8")); c.new_path(); ell(c, -4, -90, 5, 9); fill(c, (1, 1, 1, .6))
    c.restore()


def pen(c, hand, s=1., ang=-.5, burst=0., t=0.):
    """pen in the hand; burst 0..1 = it explodes into ink and plastic bits"""
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    if burst < .05:
        c.new_path(); rrect(c, -5, -70, 10, 80, 4); fill(c, C("2a4ab0")); c.new_path(); rrect(c, -4, 6, 8, 14, 3); fill(c, C("d8d8de"))
    else:
        rr = random.Random(3)
        for k in range(16):
            a_ = rr.uniform(0, 6.28); d = 20 + 120 * burst * rr.uniform(.4, 1)
            c.new_path(); c.arc(math.cos(a_) * d, math.sin(a_) * d - 20, rr.uniform(4, 10) * (1.2 - .5 * burst), 0, 7); fill(c, C("1e2a7a"), 1 - .5 * burst)
        for k in range(6):
            a_ = rr.uniform(0, 6.28); d = 30 + 160 * burst
            c.save(); c.translate(math.cos(a_) * d, math.sin(a_) * d - 20); c.rotate(a_ + burst * 5); c.rectangle(-4, -12, 8, 24); fill(c, C("2a4ab0")); c.restore()
    c.restore()


def paper_contract(c, x, y, s=1., ink=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -120, -80, 240, 160, 6); fill(c, C("fbf8ee"))
    font(c, 20); text(c, "CONTRACT  $1,000,000", -105, -50, C("1a1a2a"))
    for k in range(4): line(c, [(-100, -20 + k * 18), (100, -20 + k * 18)], (.2, .2, .3, .35), 3)
    line(c, [(-90, 60), (60, 60)], C("1a1a2a"), 2)
    if ink > 0:
        for k, (dx, dy, r_) in enumerate(((-30, 40, 30), (10, 50, 22), (40, 30, 18), (-60, 20, 14), (60, 62, 12))):
            c.new_path(); c.arc(dx, dy, r_ * ink, 0, 7); fill(c, C("1e2a7a"), .9)
    c.restore()


def handprint(c, x, y, s=1., a=1., ang=0.):
    """hand-shaped dent in concrete"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); ell(c, 0, 0, 34, 40); fill(c, (0, 0, 0), .28 * a)
    for k, (dx, ln) in enumerate(((-30, 40), (-14, 56), (2, 60), (18, 54), (36, 34))):
        c.new_path(); rrect(c, dx - 7, -36 - ln + (24 if k == 4 else 0), 14, ln, 7); fill(c, (0, 0, 0), .28 * a)
    for k in range(6): line(c, [(0, 0), (60 * math.cos(k), 60 * math.sin(k))], (0, 0, 0, .18 * a), 2)
    c.restore()


def wall_hole(c, x, y, r=40, a=1.):
    """ragged hole punched through a wall (see-through dark centre + cracks)"""
    c.new_path(); rr = random.Random(int(x))
    for k in range(14):
        an = k / 14 * 6.283; rad = r * rr.uniform(.8, 1.15); (c.move_to if k == 0 else c.line_to)(x + rad * math.cos(an), y + rad * math.sin(an))
    c.close_path(); fill(c, C("2a2a30"), a)
    for k in range(8):
        an = rr.uniform(0, 6.28); line(c, [(x + r * math.cos(an), y + r * math.sin(an)), (x + r * 2.2 * math.cos(an + .2), y + r * 2.2 * math.sin(an + .2))], (0, 0, 0, .35 * a), 3)


def shock_ring(c, x, y, t, t0, d=.6, r1=700, col=(1, 1, 1), a=.7, sq=.35):
    """ground/air shockwave expanding at shot time t0"""
    q = (t - t0) / d
    if not 0 <= q <= 1: return
    c.save(); c.translate(x, y); c.scale(1, sq); c.new_path(); c.arc(0, 0, 40 + r1 * q, 0, 7); c.set_source_rgba(*col, a * (1 - q)); c.set_line_width(26 * (1 - q) + 4); c.stroke(); c.restore()


def speed_lines(c, cx, cy, t, a=.5, n=40, seed=2):
    rr = random.Random(seed)
    for k in range(n):
        an = rr.uniform(0, 6.28); r0 = rr.uniform(380, 700) + (t * 900 % 300); L_ = rr.uniform(120, 300)
        line(c, [(cx + r0 * math.cos(an), cy + r0 * math.sin(an)), (cx + (r0 + L_) * math.cos(an), cy + (r0 + L_) * math.sin(an))], (1, 1, 1, a), 3)


def army_truck(c, x, y, s=1., f=1, t=0., v=0.):
    """green army truck, wheels on y"""
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.new_path(); rrect(c, -260, -250, 330, 190, 14); fill(c, C("5a6a3a"))
    for k in range(5): line(c, [(-240 + k * 70, -248), (-240 + k * 70, -64)], C("4a5a2e"), 4)
    c.new_path(); rrect(c, 80, -200, 150, 140, 18); fill(c, C("66784a")); c.new_path(); rrect(c, 120, -186, 90, 60, 8); fill(c, C("9ac0d0"))
    c.rectangle(-270, -70, 510, 24); fill(c, C("3a4428"))
    for wx in (-180, -60, 160):
        c.new_path(); c.arc(wx, -20, 46, 0, 7); fill(c, C("1a1a1a")); c.new_path(); c.arc(wx, -20, 20, 0, 7); fill(c, C("5a5a5a"))
        a_ = v * t * 3
        for k in range(3): line(c, [(wx, -20), (wx + 18 * math.cos(a_ + k * 2.1), -20 + 18 * math.sin(a_ + k * 2.1))], C("2a2a2a"), 4)
    c.new_path(); c.arc(-100, -150, 30, 0, 7); fill(c, C("f4f4f4")); font(c, 34); text(c, "★", -114, -138, C("5a6a3a"))
    c.restore()


def news_van(c, x, y, s=1., f=1):
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.new_path(); rrect(c, -240, -230, 420, 180, 22); fill(c, C("f2f2f4")); c.new_path(); rrect(c, 160, -170, 90, 120, 18); fill(c, C("f2f2f4"))
    c.new_path(); rrect(c, 170, -160, 60, 50, 8); fill(c, C("9ac0d0"))
    c.rectangle(-240, -140, 420, 40); fill(c, C("2a4ab0"))
    c.save(); c.scale(f, 1); font(c, 30); text(c, "CH 7 NEWS", -100, -110, C("ffffff")); c.restore()
    line(c, [(-60, -230), (-60, -300)], C("8a8a8a"), 8); c.new_path(); ell(c, -60, -320, 60, 22, -.4); fill(c, C("e8e8ec"))
    for wx in (-150, 150): c.new_path(); c.arc(wx, -40, 40, 0, 7); fill(c, C("1a1a1a")); c.new_path(); c.arc(wx, -40, 16, 0, 7); fill(c, C("8a8a8a"))
    c.restore()


def cargo_ship(c, x, y, s=1., f=1, ang=0., bob=0.):
    """giant container ship side view. (x, y) = waterline centre; hull ~1800 units long. ang = yaw cheat (stuck sideways tilt)."""
    c.save(); c.translate(x, y + bob); c.rotate(ang); c.scale(f * s, s)
    c.new_path(); c.move_to(-900, -40); c.line_to(820, -40); c.curve_to(900, -40, 960, -120, 980, -220); c.line_to(-880, -220); c.line_to(-900, -40); fill(c, C("2a3a5a"))
    c.new_path(); c.move_to(-900, -40); c.line_to(820, -40); c.curve_to(880, -40, 920, -70, 935, -100); c.line_to(-895, -100); fill(c, C("b83a2a"))   # red bottom paint
    c.rectangle(-880, -228, 1860, 14); fill(c, C("e8e8ec"))
    font(c, 54); text(c, "EVERMORE", 520, -150, C("f4f4f4"))
    cols = ["d83a3a", "2a6ab0", "e8a020", "3a8a4a", "8a8a92", "c86a2a", "4a4ab0", "e8e4da"]
    rr = random.Random(5)
    for col_i in range(22):                                                 # container stacks
        cx = -800 + col_i * 62
        if -260 < cx < -140: continue
        for row in range(rr.randint(3, 5)):
            c.rectangle(cx, -280 - row * 52, 58, 50); fill(c, C(cols[rr.randrange(8)]))
            for k in range(4): line(c, [(cx + 8 + k * 13, -276 - row * 52), (cx + 8 + k * 13, -234 - row * 52)], (0, 0, 0, .18), 2)
    c.new_path(); rrect(c, -260, -560, 120, 340, 6); fill(c, C("f2f2f4"))                    # bridge tower
    for k in range(4): c.rectangle(-250, -540 + k * 60, 100, 26); fill(c, C("2a3a4a"))
    c.rectangle(-230, -640, 40, 80); fill(c, C("d83a3a"))
    c.restore()


def crack(c, pts, w=10, open_=1., col="1a1a1e"):
    """jagged dam crack along pts; open_ widens it"""
    if open_ <= 0: return
    line(c, pts, C(col), w * open_)
    for k in range(1, len(pts) - 1, 2):
        x, y = pts[k]; d = 1 if k % 4 == 1 else -1
        line(c, [(x, y), (x + d * 50 * open_, y + 30), (x + d * 80 * open_, y + 26)], C(col), w * .4 * open_)


def rock_slab(c, x, y, w=420, h=300, ang=0., col="8a6e50"):
    """house-sized slab of cliff, (x, y) = centre"""
    c.save(); c.translate(x, y); c.rotate(ang)
    pts = [(-w / 2, -h * .4), (-w * .2, -h / 2), (w * .3, -h * .46), (w / 2, -h * .1), (w * .44, h / 2), (-w * .4, h * .46)]
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); fill(c, C(col))
    for k in range(5): line(c, [(-w * .4 + k * w * .18, -h * .3), (-w * .3 + k * w * .18, h * .3)], mix(C(col), (0, 0, 0), .25), 4)
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:3]]; c.line_to(w * .3, -h * .3); c.line_to(-w * .4, -h * .25); c.close_path(); fill(c, mix(C(col), (1, 1, 1), .12))
    c.restore()


def bed_frame(c, x, yf, w=520, broken=0., col="6a4a8a"):
    """side-view bed (headboard left): broken=1 → legs snapped, mattress on the floor"""
    drop = 52 * clamp(broken); top = yf - .2 * 350 + drop
    c.new_path(); rrect(c, x - w / 2 - 20, top - 120 + drop * .2, 30, 150 + (yf - top) * .5, 8); fill(c, mix(C(col), (0, 0, 0), .2))   # headboard
    c.new_path(); rrect(c, x - w / 2, top, w, 34, 10); fill(c, C("f2f0ea")); c.new_path(); rrect(c, x - w / 2, top + 30, w, 26, 6); fill(c, C(col))
    c.new_path(); rrect(c, x - w / 2 + 10, top - 26, 120, 30, 14); fill(c, C("fbfbfb"))
    for lx in (x - w / 2 + 20, x + w / 2 - 40):
        if broken < .5: c.rectangle(lx, top + 56, 20, max(0, yf - top - 56)); fill(c, mix(C(col), (0, 0, 0), .35))
        else:
            c.save(); c.translate(lx + 40, yf - 6); c.rotate(.2); c.rectangle(-30, -8, 60, 14); fill(c, mix(C(col), (0, 0, 0), .35)); c.restore()


def blown_window(c, x, y, w, h, a=1.):
    """empty window frame with glass shards around it"""
    c.rectangle(x, y, w, h); fill(c, C("2a2a34"), a)
    rr = random.Random(int(x + y))
    for k in range(7):
        px = x + rr.uniform(0, w); py = y + rr.uniform(0, h * .3)
        c.new_path(); c.move_to(x if k % 2 else x + w, py); c.line_to(px, y + rr.uniform(0, 20)); c.line_to(x if k % 2 else x + w, py + 30); fill(c, (.85, .92, 1, .7 * a))


def shards(c, x, y, t, t0, n=24, spread=600, seed=4):
    """glass bits flying out from (x, y) at shot time t0"""
    u = t - t0
    if u < 0 or u > 2: return
    rr = random.Random(seed)
    for k in range(n):
        vx = rr.uniform(-1, 1) * spread; vy = rr.uniform(-1.2, .2) * spread * .7
        px, py = x + vx * u, y + vy * u + 900 * u * u
        c.save(); c.translate(px, py); c.rotate(u * 9 + k); c.new_path(); c.move_to(0, -10); c.line_to(7, 6); c.line_to(-6, 8); c.close_path()
        c.set_source_rgba(.85, .93, 1, .85 * (1 - u / 2)); c.fill(); c.restore()


def hard_hat_glint(c, r):
    pass


def phone_ui(c, x, y, w, h, title, body_fn=None, a=1.):
    """generic app card (flight/views/news) drawn on a dark rounded rect"""
    ui_card(c, x, y, w, h, a=a)
    font(c, 30); text(c, title, x + 30, y + 52, C("c6ff4a"))
    if body_fn: body_fn(c, x, y, w, h)


def views_counter(c, x, y, v, a=1., s=1.):
    """'👁 20,000,000 views' pill"""
    c.save(); c.translate(x, y); c.scale(s, s); c.push_group()
    t_ = f"{int(v):,} views"; font(c, 46); w_ = tw(c, t_) + 120
    c.new_path(); rrect(c, -w_ / 2, -44, w_, 88, 44); fill(c, C("e8402a"))
    c.new_path(); ell(c, -w_ / 2 + 52, 0, 26, 16); fill(c, C("ffffff")); c.new_path(); c.arc(-w_ / 2 + 52, 0, 9, 0, 7); fill(c, C("e8402a"))
    text(c, t_, -w_ / 2 + 94, 16, C("ffffff"))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def toothpaste(c, hand, s=1., ang=-.3, squeezed=0.):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-14, 20); c.line_to(14, 20); c.line_to(18 - 10 * squeezed, -80); c.line_to(-18 + 10 * squeezed, -80); c.close_path(); fill(c, C("f2f2f4"))
    c.rectangle(-16, -40, 32, 20); fill(c, C("3a8ad8")); c.rectangle(-8, -96, 16, 16); fill(c, C("d83a3a"))
    c.restore()


def car_door_handle(c, hand, s=1.):
    c.save(); c.translate(*hand); c.scale(s, s); c.new_path(); rrect(c, -30, -10, 60, 20, 8); fill(c, C("c8ccd2")); c.new_path(); rrect(c, -36, -6, 12, 12, 3); fill(c, C("8a8e96")); c.restore()


def gym_rack(c, x, yf, s=1.):
    pass


def owen(F_, x, y=YF, p=None, h=None, strain=0.):
    """Owen + optional strain lines (effort) around him"""
    r = F_.ch(OWEN, x, y, p, h)
    if strain > 0:
        hx, hy = r["head"]; R = r["R"]
        for k in range(3):
            a_ = -1.2 + k * .5; line(F_.c, [(hx + R * 1.4 * math.cos(a_), hy + R * 1.4 * math.sin(a_)), (hx + R * 1.9 * math.cos(a_), hy + R * 1.9 * math.sin(a_))], (1, 1, 1, .7 * strain), 5)
    return r


def go(F_, ch, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, **p):
    """walker without tags"""
    return walker(F_, ch, x0, x1, y, run=run, t0=t0, t1=t1, h=h, **p)


def geo(ch, x, y, p=None, h=None):
    """where a pose puts the head/hands, without drawing it on screen"""
    return draw_char(cairo.Context(surf(10, 10)), ch, x, y, h, p, 0.)


def kid_crowd(F_, xs, y=YF, seed=1, h=330, expr=None, look=None, cheer=0., faces=None):
    crowd_row(F_, xs, y, seed=seed, h=h, faces=faces, expr=expr, look=look, cheer=cheer)
