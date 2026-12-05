"""shift: cast + sharp story props + shot helpers. Imported by sh_a/sh_b/sh_c/sh_d.
Readability: FINN = smallest kid, green hoodie, messy brown hair; every animal that is Finn has LIME eyes.
MAYA = teal top + yellow clip ponytail; LILY = tiny, pink, pigtails; TANK = biggest kid, red jacket + cap;
CRANE = white lab coat, glasses, grey slick hair, red-eyed shapes; KEEPER = khaki uniform + cap."""
from rshlib import *
from beasts import *
from beasts import _eye
from zsets import road_y, road_ang, HILL_X
from slib import idle, debris, eye_glow, house_front

FINN = Ch("FINN", 318, "4caf50", "3a8a3e", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy", extra={"hoodie": 1})
MAYA = Ch("MAYA", 340, "1ea0a0", "168080", "2b2440", "f4f4f4", "pony", "1e1410", kind="girl", extra={"skirt": "3a4a7a", "clip": "ffd34a"})
LILY = Ch("LILY", 235, "f07aa8", "d85a8a", "5a4a8a", "f4f4f4", "pigtails", "6a4024", sleeves="short", kind="girl", headk=1.32)
TANK = Ch("TANK", 420, "c8302a", "9a2420", "2c3550", "f4f4f4", "short", "3a2a1a", kind="boy", extra={"jacket": 1, "cap": "2a2a30"})
CRANE = Ch("CRANE", 398, "f2f2f4", "d8dce2", "2e3240", "1e1e22", "short", "9a9aa4", kind="man", extra={"jacket": 1, "glasses": 1})
KEEPER = Ch("KEEPER", 372, "8a7a4a", "6a5a38", "5a5038", "3a2a20", "short", "d8d8d8", kind="man", extra={"cap": "6a5a38"})
MOM2 = Ch("MOM", 385, "c25a7a", "9c4560", "2e3048", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"cardigan": 1})
NEWSW = Ch("NEWS", 380, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
DRIVER = Ch("DRIVER", 390, "3a5a9a", "2a4a7a", "2e3240", "2a2a2e", "short", "2a1e18", kind="man", extra={"cap": "2a4a7a"})
GIRL6 = Ch("GIRL", 225, "f2c94c", "d8a838", "5a7ad0", "e85a7a", "pigtails", "5a2e1a", sleeves="long", kind="girl", headk=1.32)



# ------------------------------------------------------------------ city bus (side view, wheels on y, tilt follows the road)
def city_bus(c, x, y, s=1., f=1, t=0., v=0., tilt=0., sparks=0., driver=None, crumple=0.):
    """white/blue city bus, s=1 → 1100 px long. v = speed px/s (wheels turn the right way); sparks 0..1 under the wheels (brakes gone).
    driver = fn(c, x, y) drawn in the driver window (local coords)."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(f * s, s); B = C("f2f2f0"); BL = C("2a6ac8")
    c.new_path(); rrect(c, -560, -400, 1120, 340, 40); fill(c, B)
    c.rectangle(-560, -170, 1120, 60); fill(c, BL); c.rectangle(-560, -110, 1120, 16); fill(c, C("e8c040"))
    for k in range(7):
        wx = -520 + k * 132; c.new_path(); rrect(c, wx, -370, 112, 150, 12); fill(c, C("9ac0d8"))
        if k % 2 == 1:                                                   # passengers (scared heads)
            c.save(); c.new_path(); rrect(c, wx, -370, 112, 150, 12); c.clip(); hy = -268 + 6 * math.sin(t * 20 + k)
            c.new_path(); c.arc(wx + 56, hy, 38, 0, 7); fill(c, INK)
            for ex in (-13, 13): c.new_path(); ell(c, wx + 56 + ex, hy - 6, 10, 13); fill(c, (1, 1, 1))
            c.new_path(); ell(c, wx + 56, hy + 18, 9, 11); fill(c, C("e8606a")); c.restore()
    c.new_path(); c.move_to(410, -390); c.line_to(540, -390); c.curve_to(560, -390, 566, -370, 566, -340); c.line_to(566, -200); c.line_to(410, -200); c.close_path(); fill(c, C("9ac0d8"))
    if driver: c.save(); c.new_path(); c.rectangle(410, -390, 156, 190); c.clip(); driver(c, 480, -200); c.restore()
    line(c, [(380, -380), (380, -80)], C("c8ccd4"), 6)                    # door
    c.new_path(); rrect(c, -520, -440, 260, 44, 10); fill(c, C("1a1a1e")); font(c, 30); text(c, "42  DOWNTOWN", -508, -408, C("ffb84a"))
    c.new_path(); c.arc(560, -110, 18, 0, 7); fill(c, C("fff4c0")); glow(c, 600, -110, 90, "fff4c0", .35)
    c.new_path(); rrect(c, 540, -80, 40, 30, 6); fill(c, C("b8bcc4"))
    if crumple > 0:                                                      # front crushed after the hit
        c.new_path(); c.move_to(566, -360); c.line_to(566 - 60 * crumple, -300); c.line_to(566 - 20 * crumple, -230); c.line_to(566 - 70 * crumple, -150); c.line_to(566, -90)
        c.set_source_rgba(0, 0, 0, .35); c.set_line_width(5); c.stroke()
    for wx in (-360, 380):
        c.new_path(); c.arc(wx, -60, 80, math.pi, 0); fill(c, C("1a1a1e"))
        c.new_path(); c.arc(wx, -48, 64, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -48, 32, 0, 7); fill(c, C("c8ccd4"))
        a = -t * v / 64                                                  # rolling forward (f=+1) → negative angle
        for k in range(5): line(c, [(wx, -48), (wx + math.cos(a + k * 1.256) * 30, -48 + math.sin(a + k * 1.256) * 30)], C("6a6a70"), 5)
        if sparks > 0:
            r = random.Random(int(t * 30) + wx)
            for j in range(10):
                ang = math.pi + r.uniform(-.5, .6); L_ = r.uniform(30, 130) * sparks
                line(c, [(wx - 40, 14), (wx - 40 + math.cos(ang) * L_, 14 + math.sin(ang) * L_ * .5)], C("ffd24a"), 4)
    c.restore()


def bus_on_road(c, xb, t, v=0., s=1., sparks=0., driver=None, crumple=0.):
    """bus whose centre is at world x = xb on the hill_city road (rear and front wheels both on the slope)"""
    L = 740 * s; xr, xf = xb - L / 2, xb + L / 2; yr, yf = road_y(xr) + 40, road_y(xf) + 40
    ang = math.atan2(yf - yr, xf - xr); city_bus(c, (xr + xf) / 2, (yr + yf) / 2, s, 1, t, v, ang, sparks, driver, crumple)


def lamp_post(c, x, yf, h=640, light=0.):
    line(c, [(x, yf), (x, yf - h)], C("3a3e48"), 16); line(c, [(x, yf - h), (x + 90, yf - h - 20)], C("3a3e48"), 12)
    c.new_path(); rrect(c, x + 70, yf - h - 26, 70, 26, 8); fill(c, C("2a2e36"))
    c.new_path(); rrect(c, x - 14, yf - 30, 28, 30, 4); fill(c, C("2a2e36"))
    if light: glow(c, x + 105, yf - h, 140, "fff4c0", .4 * light)


def speed_lines(c, x0, x1, y0, y1, t, n=26, seed=3, f=1, a=.6):
    r = random.Random(seed)
    for k in range(n):
        y = r.uniform(y0, y1); L_ = r.uniform(120, 420); x = x0 + ((r.random() * (x1 - x0) - f * t * 2400) % (x1 - x0))
        line(c, [(x, y), (x - f * L_, y)], (1, 1, 1, a * r.uniform(.4, 1)), r.uniform(2, 5))


def dust_puff(c, x, y, t, t0, s=1., col=(.82, .78, .7)):
    q = (t - t0) / .9
    if not 0 <= q <= 1: return
    for k in range(9):
        a = math.pi + k / 8 * math.pi; r_ = 40 + 160 * q * s
        c.new_path(); c.arc(x + math.cos(a) * r_, y + math.sin(a) * r_ * .35, (20 + 40 * q) * s, 0, 7); fill(c, col, .55 * (1 - q))


def you_tag(c, x, y, a=1., label="YOU"):
    """big lime 'YOU' tag with an arrow pointing down at (x, y)"""
    if a <= 0: return
    c.push_group(); font(c, 52); w = tw(c, label)
    c.new_path(); rrect(c, x - w / 2 - 26, y - 150, w + 52, 76, 18); fill(c, LIME)
    text(c, label, x - w / 2, y - 92, INK)
    c.new_path(); c.move_to(x - 18, y - 76); c.line_to(x + 18, y - 76); c.line_to(x, y - 40); c.close_path(); fill(c, LIME)
    c.pop_group_to_source(); c.paint_with_alpha(a)


def crowd_film(F_, xs, y, seed=7, h=330, look=None, f=None):
    """sidewalk people holding phones up, filming (recording dot), small life in every arm"""
    r = random.Random(seed)
    for k, x in enumerate(xs):
        ch = extra(seed * 11 + k, h * r.uniform(.94, 1.05)); fc = f if f is not None else r.choice((-1, 1, 0)); ph = r.random() * 6
        p = dict(face=fc, expr=r.choice(("shock", "shock", "raised")), ra=(1.25 + .06 * math.sin(F_.t * 3 + ph), 1.15) if fc == 0 else (1.35, .8 + .1 * math.sin(F_.t * 3 + ph)),
                 la=(.5 + .4 * math.sin(F_.t * 4 + ph), 1.2) if k % 3 == 0 else DOWN, hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, rec=True)})
        if look is not None: p["look"] = look
        F_.ch(ch, x + r.uniform(-10, 10), y + r.uniform(-5, 5), p)


def title_card(c, txt1, txt2, a=1., y=430):
    """the big title question (house style: white + lime keyword, dark glass band)"""
    if a <= 0: return
    c.push_group(); c.new_path(); c.rectangle(0, y - 150, W, 260); c.set_source_rgba(.03, .04, .08, .72); c.fill()
    font(c, 84); w1 = tw(c, txt1); text(c, txt1, W / 2 - w1 / 2, y - 40, (1, 1, 1))
    font(c, 110); w2 = tw(c, txt2); text(c, txt2, W / 2 - w2 / 2, y + 80, LIME)
    c.pop_group_to_source(); c.paint_with_alpha(a)


def rewind_fx(c, t, a=1.):
    """VHS rewind lines + ◀◀ glyph"""
    if a <= 0: return
    r = random.Random(int(t * 24))
    for k in range(14): y = r.uniform(0, H); c.rectangle(0, y, W, r.uniform(2, 8)); c.set_source_rgba(1, 1, 1, .18 * a); c.fill()
    c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(.2, .3, .6, .18 * a); c.fill()
    font(c, 90); text(c, "◀◀", 80, 160, (1, 1, 1, a))


def ltag(c, x, y, label, col="c6ff4a", a=1., size=30):
    """tag whose LEFT edge sits at x (rlib.tag centres on x)"""
    font(c, size); tag(c, x + (tw(c, label) + 34) / 2, y, label, col, a, size)


def to_screen(c, x, y):
    """world point → screen pixel (call before F.screen())"""
    return c.user_to_device(x, y)


# ================================================================ c02–c05 props
FINN_PJ = Ch("FINN", 318, "5a7ad0", "4a62b0", "5a7ad0", "f2f2f2", "messy", "6a4024", kind="boy")          # blue pyjamas
FINN_W = Ch("FINN", 318, "4caf50", "3a8a3e", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy")           # (no hood) wet/kneeling variant
PET = CAT("e89a4a")                      # the family's real cat: ORANGE (Finn-cat is grey with lime eyes)
FCAT = CAT("8a8a94")                     # Finn as a cat
LCAT = CAT("f2ece0")                     # Lily as a cat (cream, pink eyes drawn as normal)


def glass_box(c, x, yf, t=0., lid=0., mimic=True, col="8a9078", eye=None, tongue=0., look=(0, 0), w=320, empty=False, stand=True):
    """the LAST terrarium: low glass box on a stand (Finn can reach in), lid slides open by `lid`. Mimic on the branch."""
    top = yf - 600 if stand else yf - 310
    if stand: c.rectangle(x - w / 2 + 20, top + 330, 24, yf - top - 330); fill(c, C("3a3a34")); c.rectangle(x + w / 2 - 44, top + 330, 24, yf - top - 330); fill(c, C("3a3a34"))
    if stand: c.rectangle(x - w / 2 - 10, top + 310, w + 20, 30); fill(c, C("4a4a40"))
    g = cairo.LinearGradient(0, top + 80, 0, top + 310); g.add_color_stop_rgb(0, *C("4a6a5a")); g.add_color_stop_rgb(1, *C("23382e"))
    c.new_path(); c.rectangle(x - w / 2, top + 80, w, 230); c.set_source(g); c.fill(); glow(c, x, top + 110, 200, "c8f0a0", .3)
    c.rectangle(x - w / 2, top + 270, w, 40); fill(c, C("8a7a5a"))
    line(c, [(x - w / 2 + 20, top + 270), (x + w / 2 - 30, top + 220)], C("5a4030"), 14)
    if mimic and not empty: chameleon(c, x - 20, top + 236, .9, 1, t, col, eye, tongue, look)
    if empty: line(c, [(x + 40, top + 262), (x + 90, top + 250), (x + 120, top + 262)], C("8a9078"), 7)     # just a grey tail
    c.new_path(); c.rectangle(x - w / 2, top + 80, w, 230); c.set_source_rgba(.8, 1, .9, .07); c.fill()
    line(c, [(x - w / 2 + 30, top + 92), (x - w / 2 + 70, top + 290)], (1, 1, 1, .12), 12)
    c.new_path(); c.rectangle(x - w / 2, top + 80, w, 230); c.set_source_rgba(.75, .85, .8, .6); c.set_line_width(5); c.stroke()
    lx = x - w / 2 - 6 + lid * w * .55; c.new_path(); rrect(c, lx, top + 66, w + 12, 18, 6); fill(c, C("5a5a50"))      # mesh lid
    for k in range(12): line(c, [(lx + 10 + k * w / 12, top + 68), (lx + 10 + k * w / 12, top + 82)], (0, 0, 0, .3), 2)
    if stand: c.rectangle(x - 70, top + 340, 140, 36); fill(c, C("d8d0b0")); font(c, 20); text(c, "MIMIC · 200?", x - 64, top + 365, C("2a2a2a"))
    return (x - 20 + 70 * .9, top + 236 - 46 * .9)            # Mimic's eye (world)


def tingle(c, r, t, a=1., n=14, seed=3):
    """lime sparkles crawling over a body (r = draw_char result)"""
    if a <= 0: return
    hx, hy = r["head"]; R = r["R"]; rr = random.Random(seed + int(t * 12))
    for k in range(n):
        px = hx + rr.uniform(-1.6, 1.6) * R; py = hy + rr.uniform(-.5, 7) * R
        c.new_path(); c.arc(px, py, rr.uniform(2, 6), 0, 7); fill(c, LIME, a * rr.uniform(.4, 1))


def think(c, x, y, draw, a=1., r=120):
    """thought bubble at (x, y) with a little picture drawn by draw(c, cx, cy)"""
    if a <= 0: return
    c.push_group()
    for k, (dx, dy, rr) in enumerate(((-r * .9, r * 1.3, 12), (-r * .6, r * 1.0, 20))): c.new_path(); c.arc(x + dx, y + dy, rr, 0, 7); fill(c, (1, 1, 1), .92)
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, (1, 1, 1), .92); draw(c, x, y)
    c.pop_group_to_source(); c.paint_with_alpha(a)


def bathtub(c, x0, x1, yf, front=True, water=1.):
    """white tub standing on the floor; draw front=False first (back + water), then the character, then front=True (rim + side)"""
    top = yf - 190
    if not front:
        c.new_path(); rrect(c, x0, top - 10, x1 - x0, 60, 26); fill(c, C("dfe6ea"))
        if water: c.rectangle(x0 + 20, top + 20, x1 - x0 - 40, 30); fill(c, C("8ac8e8"), .9)
        return
    c.new_path(); c.move_to(x0, top + 20); c.line_to(x1, top + 20); c.curve_to(x1, yf - 30, x1 - 40, yf - 20, x1 - 80, yf - 20); c.line_to(x0 + 80, yf - 20)
    c.curve_to(x0 + 40, yf - 20, x0, yf - 30, x0, top + 20); fill(c, C("f4f6f8"))
    c.new_path(); rrect(c, x0 - 10, top + 6, x1 - x0 + 20, 28, 14); fill(c, C("ffffff"))
    for fx in (x0 + 60, x1 - 60): c.new_path(); ell(c, fx, yf - 10, 26, 12); fill(c, C("c8ccd4"))
    if water:
        for k in range(9): c.new_path(); c.arc(x0 + 40 + k * (x1 - x0 - 80) / 8, top + 14 + 6 * math.sin(k * 2.1), 22, 0, 7); fill(c, (1, 1, 1), .85)   # foam


def drips(c, x, y, w, t, n=8, seed=4):
    r = random.Random(seed)
    for k in range(n):
        px = x + r.uniform(-w / 2, w / 2); ph = (t * 1.6 + r.random()) % 1; py = y + ph * 90
        c.new_path(); ell(c, px, py, 4, 7); fill(c, C("8ac8f0"), 1 - ph)


def trash_can(c, x, yf, s=1.):
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); c.move_to(-70, -220); c.line_to(70, -220); c.line_to(56, 0); c.line_to(-56, 0); c.close_path(); fill(c, C("6a7a8a"))
    for k in range(4): line(c, [(-40 + k * 27, -200), (-34 + k * 23, -14)], (0, 0, 0, .18), 5)
    c.new_path(); rrect(c, -80, -236, 160, 22, 8); fill(c, C("5a6a7a")); c.restore()


def stink(c, x, y, t, a=1., r=160, seed=5):
    """green skunk cloud with wavy stink lines"""
    if a <= 0: return
    rr = random.Random(seed)
    for k in range(12):
        ang = rr.random() * 6.28 + t * .4; d = r * rr.uniform(.2, 1.)
        c.new_path(); c.arc(x + math.cos(ang) * d, y + math.sin(ang) * d * .7, r * rr.uniform(.25, .45), 0, 7); fill(c, C("9ad84a"), .22 * a)
    for k in range(5):
        px = x + (k - 2) * r * .4; c.new_path(); c.move_to(px, y + r * .3)
        for j in range(8): c.line_to(px + 14 * math.sin(t * 6 + j + k), y + r * .3 - j * 22)
        c.set_source_rgba(*C("6ab02a"), .7 * a); c.set_line_width(5); c.stroke()


def skunk_held(c, x, y, s, t, f=1):
    """a skunk held up under the front legs, tail fluffed up, lime eyes"""
    quad(c, x, y, s, f, t, 0, sp=SKUNK, pose=dict(front_a=.3, back_a=-.3, front_k=.3, back_k=.3))


def monkey_arm(c, sh, hand, w=26):
    """long furry monkey arm painted over a kid's arm (shoulder → hand)"""
    col = C("7a4a2a"); mx = (sh[0] + hand[0]) / 2 + 12; my = (sh[1] + hand[1]) / 2
    line(c, [sh, (mx, my), hand], col, w)
    for k in range(9):
        q = k / 8; px = lerp(sh[0], hand[0], q); py = lerp(sh[1], hand[1], q)
        line(c, [(px - w * .5, py), (px - w * .9, py + 6)], col, 5)
    c.new_path(); c.arc(hand[0], hand[1], w * .8, 0, 7); fill(c, C("5a3a20"))


def kangaroo_legs(c, x, yf, h, f=1, tuck=0.):
    """big kangaroo hind legs painted over a kid (hip at yf-.37h): thick thigh forward to the knee, long shin back down to the hock,
    very long foot forward. tuck 0 = standing/landing, 1 = folded up mid-air."""
    col = C("b07a4a"); dk = mix(col, (0, 0, 0), .25); hy = yf - .37 * h
    for sd, cc in ((-1, dk), (1, col)):
        hx = x + sd * 8
        kx, ky = hx + f * lerp(36, 70, tuck), hy + lerp(62, 30, tuck)                 # knee
        ax, ay = kx - f * lerp(46, 20, tuck), ky + lerp(64, 50, tuck)                 # hock (heel)
        tx, ty = ax + f * lerp(84, 70, tuck), ay + lerp(4, -30, tuck)                 # toes
        c.new_path(); ell(c, (hx + kx) / 2, (hy + ky) / 2, 30, 46, -.6 * f); fill(c, cc)     # muscular thigh
        line(c, [(kx, ky), (ax, ay)], cc, 17); line(c, [(ax, ay), (tx, ty)], cc, 15)
        c.new_path(); c.arc(tx, ty, 8, 0, 7); fill(c, mix(cc, (0, 0, 0), .3))


def big_fist(c, x, y, s=1.):
    """close-up clenched fist (cast black): palm block, 4 curled knuckles, thumb across"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -150, -110, 300, 260, 70); fill(c, INK)
    for k in range(4): c.new_path(); c.arc(-110 + k * 73, -110, 42, 0, 7); fill(c, INK)
    for k in range(3): line(c, [(-74 + k * 73, -120), (-74 + k * 73, -40)], (.25, .27, .35), 4)
    c.new_path(); c.save(); c.translate(-40, 0); c.rotate(-.15); rrect(c, -120, -36, 220, 64, 32); c.restore(); fill(c, (.12, .12, .15))
    c.rectangle(-110, 140, 220, 220); fill(c, INK); c.restore()


def notebook(c, x, y, w, h, rows, t, t0s, a=1., ang=-.03):
    """open notebook insert: rows of handwriting that appear at times t0s[i] (film time)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.push_group()
    c.new_path(); rrect(c, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 18); fill(c, C("3a5a8a"))
    c.new_path(); rrect(c, -w / 2, -h / 2, w, h, 8); fill(c, C("fbf8ee"))
    for k in range(int(h / 60)): line(c, [(-w / 2 + 20, -h / 2 + 70 + k * 60), (w / 2 - 20, -h / 2 + 70 + k * 60)], C("a8c4e8"), 2)
    line(c, [(-w / 2 + 90, -h / 2), (-w / 2 + 90, h / 2)], C("e8909a"), 3)
    for k, (txt, col, size) in enumerate(rows):
        if t < t0s[k]: continue
        q = clamp((t - t0s[k]) / .6); font(c, size); full = tw(c, txt)
        c.save(); c.rectangle(-w / 2 + 100, -h / 2 + 10 + k * 120, full * q + 4, 130); c.clip()
        text(c, txt, -w / 2 + 110, -h / 2 + 116 + k * 120, C(col)); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def rider_on(F_, ch, hip, f, h, expr="happy", la=None, ra=None, la_to=None, ra_to=None, look=None, lean=.15, foot_dx=30, foot_dy=None):
    """character SITTING ON an animal's back: hips at `hip` (on the back line), legs straddling down the animal's side"""
    th, sh_ = .19 * h, .185 * h; ft = (hip[0] + f * foot_dx, hip[1] + (foot_dy if foot_dy is not None else .3 * h))
    lg = leg_ik(hip, ft, th, sh_, f)
    p = dict(face=f, sit=1, ll=lg, rl=lg, lean=lean * f, expr=expr, noshadow=1)
    for k, v in (("la", la), ("ra", ra), ("la_to", la_to), ("ra_to", ra_to), ("look", look)):
        if v is not None: p[k] = v
    return F_.ch(ch, hip[0], hip[1] + .2 * h, p, h)


def horse_back(x, y, s, f=1):
    """world point on the HORSE's back (saddle spot) for quad(HORSE) at (x, y, s, f)"""
    return (x - f * 30 * s, y - (HORSE["H"] + HORSE["bh"] * .02) * s)


# ================================================================ c06–c09 props
def apartment_fire(c, x, base, t, fire=1., floors=7, w=620):
    """apartment block with windows burning (fire grows with `fire`); returns the 6th-floor window centre"""
    fh = 120; top = base - floors * fh
    c.rectangle(x, top, w, base - top); fill(c, C("c8a888")); c.rectangle(x - 10, top - 20, w + 20, 24); fill(c, C("8a6a5a"))
    wins = []
    for fl in range(floors):
        for j in range(4):
            wx = x + 40 + j * 145; wy = base - (fl + 1) * fh + 25
            burn = fire > 0 and ((fl * 3 + j) % 4 != 0) and fl < 5
            c.rectangle(wx, wy, 90, 75); fill(c, C("ffb040") if burn else C("3a4250"))
            if burn: flame_lick(c, wx + 45, wy + 70, 90, 120 * fire, t, seed=fl * 7 + j, a=.95)
            wins.append(((fl + 1), j, wx + 45, wy + 40))
    smoke(c, x + w / 2, top, t, 1.6 * fire, 2.2)
    six = [p for p in wins if p[0] == 6 and p[1] == 2][0]
    return six[2], six[3]


def family_window(F_, wx, wy, h=120, scared=1.):
    """three people waving from INSIDE a burning window: clipped to the window, only heads/arms above the sill show"""
    c = F_.c; c.save(); c.rectangle(wx - 45, wy - 60, 90, 95); c.clip()
    c.rectangle(wx - 45, wy - 40, 90, 75); fill(c, C("5a3a2a"))
    for k_, (dx, i, hk) in enumerate(((-24, 81, 1.), (4, 82, 1.), (28, 83, .72))):
        hh = h * hk; F_.ch(extra(i, hh), wx + dx, wy + 35 + hh * .45, dict(face=0, expr="shock", mouth="open", la=(2.6 + .3 * math.sin(F_.t * 7 + k_), .3), ra=(2.6, .3 + .3 * math.sin(F_.t * 6 + k_)), noshadow=1), hh)
    c.restore()
    c.rectangle(wx - 52, wy + 33, 104, 10); fill(c, C("8a6a5a"))                 # sill
    smoke(c, wx, wy - 50, F_.t, .5, .6)


def truck_ladder(c, pivot, tip, q=1.):
    """extended fire-truck ladder from the turntable pivot toward tip (q = how far it has extended)"""
    x0, y0 = pivot; x1, y1 = lerp(x0, tip[0], q), lerp(y0, tip[1], q); L_ = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / max(L_, 1) * 16, (x1 - x0) / max(L_, 1) * 16
    for sd in (-1, 1): line(c, [(x0 + nx * sd, y0 + ny * sd), (x1 + nx * sd, y1 + ny * sd)], C("d8dce4"), 9)
    for j in range(int(L_ / 40)): px, py = lerp(x0, x1, j * 40 / L_), lerp(y0, y1, j * 40 / L_); line(c, [(px - nx, py - ny), (px + nx, py + ny)], C("d8dce4"), 5)


def cruise_ship(c, x, y, s=1., t=0., tilt=0., people=1., f=1):
    """white cruise ship, waterline at y, s=1 → 1500 px long; tiny passengers along the rails"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(f * s, s)
    c.new_path(); c.move_to(-760, -150); c.line_to(700, -150); c.line_to(800, -230); c.line_to(760, 40); c.line_to(-700, 40); c.close_path(); fill(c, C("f4f4f6"))
    c.rectangle(-700, -10, 1460, 50); fill(c, C("2a4a8a"))
    for d in range(4):
        y0 = -230 - d * 80; x0 = -640 + d * 60; x1 = 560 - d * 90
        c.rectangle(x0, y0, x1 - x0, 80); fill(c, C("ffffff") if d % 2 == 0 else C("eef0f4"))
        for k in range(int((x1 - x0) / 46)): c.rectangle(x0 + 16 + k * 46, y0 + 26, 28, 26); fill(c, C("3a6a9a"))
        if people > 0:
            for k in range(int((x1 - x0) / 34)):
                px = x0 + 20 + k * 34; bob = 4 * math.sin(t * 8 + k)
                c.new_path(); c.arc(px, y0 - 14 + bob, 8, 0, 7); fill(c, INK); line(c, [(px - 6, y0 - 22 + bob), (px - 10, y0 - 36 + bob * 2)], INK, 3)
    c.rectangle(-60, -620, 140, 120); fill(c, C("c8302a")); c.rectangle(-60, -560, 140, 20); fill(c, C("1a1a1e"))      # funnel
    c.restore()


def rocks(c, x, y, s=1., seed=2):
    r = random.Random(seed); c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(6):
        rx = -300 + k * 120 + r.uniform(-30, 30); hh = r.uniform(120, 300)
        c.new_path(); c.move_to(rx - 90, 30); c.line_to(rx - 40, -hh); c.line_to(rx + 30, -hh * .8); c.line_to(rx + 90, 30); fill(c, mix(C("4a4a50"), C("6a6a70"), r.random()))
        line(c, [(rx - 40, -hh), (rx + 10, -hh * .4)], (1, 1, 1, .12), 6)
    for k in range(8): c.new_path(); c.arc(-320 + k * 90, 20 + 6 * math.sin(k), 40, math.pi, 0); fill(c, (1, 1, 1), .5)
    c.restore()


def steel_cage(c, x, yf, w=520, h=560, drop=1., front=True):
    """steel cage (bars) whose bottom edge is at yf when drop=1; draw front=False before the prisoner, front=True after"""
    y1 = yf - (1 - drop) * 900; y0 = y1 - h
    if not front:
        for k in range(9): line(c, [(x - w / 2 + 20 + k * (w - 40) / 8, y0 + 20), (x - w / 2 + 40 + k * (w - 40) / 8, y1 - 30)], C("3a3e44"), 8)
        return
    c.new_path(); rrect(c, x - w / 2 - 14, y0 - 20, w + 28, 40, 6); fill(c, C("5a5e66")); c.new_path(); rrect(c, x - w / 2 - 14, y1 - 20, w + 28, 26, 6); fill(c, C("5a5e66"))
    for k in range(11): line(c, [(x - w / 2 + k * w / 10, y0), (x - w / 2 + k * w / 10, y1)], C("8a8e96"), 12)
    line(c, [(x, y0 - 20), (x, y0 - 1400)], C("3a3a40"), 8)


def drain(c, x, y, w=150):
    c.new_path(); ell(c, x, y, w / 2, w * .14); fill(c, C("15151a"))
    for k in range(6): line(c, [(x - w * .4 + k * w * .16, y - w * .1), (x - w * .4 + k * w * .16, y + w * .1)], C("6a6e76"), 6)


def police_car(c, x, y, s=1., f=1, t=0.):
    car(c, x, y, s, f, "f4f4f6", t, 0)
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.rectangle(-210, -92, 420, 26); fill(c, C("1e2a5a")); c.save(); c.scale(f, 1); font(c, 30); text(c, "POLICE", -60, -70, (1, 1, 1)); c.restore()
    on = int(t * 6) % 2
    c.new_path(); rrect(c, -40, -215, 80, 22, 6); fill(c, C("ff3030") if on else C("3a6aff"))
    glow(c, -20 if on else 20, -205, 160, "ff3030" if on else "3a6aff", .45)
    c.restore()


def shifter_logo(c, r, a=1.):
    """lime 'S' logo on a character's T-shirt chest (r = draw_char result)"""
    hx, hy = r["head"]; R = r["R"]; cx, cy = hx, hy + R * 2.6
    c.new_path(); c.arc(cx, cy, R * .55, 0, 7); fill(c, C("15151a"), a)
    c.new_path(); c.arc(cx, cy, R * .55, 0, 7); c.set_source_rgba(*LIME, a); c.set_line_width(3); c.stroke()
    font(c, int(R * .7)); text(c, "S", cx - R * .2, cy + R * .25, (*LIME, a))


def cctv(c, t, label="CAM 03  FIRST CITY BANK", a=1.):
    """security-camera look over the frame: green-grey tint, scanlines, noise, REC + timestamp"""
    c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(.25, .32, .25, .35 * a); c.fill()
    r = random.Random(int(t * 15))
    for k in range(0, H, 6): c.rectangle(0, k, W, 2); c.set_source_rgba(0, 0, 0, .18 * a); c.fill()
    for k in range(400): c.rectangle(r.uniform(0, W), r.uniform(0, H), 3, 3); c.set_source_rgba(1, 1, 1, .12 * a); c.fill()
    font(c, 34); text(c, label, 60, 80, (1, 1, 1, .9 * a)); text(c, "02:14:%02d" % (int(t * 7) % 60), W - 260, 80, (1, 1, 1, .9 * a))
    if int(t * 2) % 2: c.new_path(); c.arc(80, 140, 14, 0, 7); fill(c, C("ff3030"), a)
    font(c, 30); text(c, "REC", 104, 152, (1, 1, 1, .9 * a))


def vault_door(c, x, y, r=260, open_=0., smashed=0.):
    c.new_path(); c.arc(x, y, r + 30, 0, 7); fill(c, C("4a4e56"))
    c.save(); c.translate(x + open_ * r * 1.2, y); c.scale(1 - .6 * open_, 1)
    c.new_path(); c.arc(0, 0, r, 0, 7); fill(c, C("9aa0aa"))
    for k in range(3): c.new_path(); c.arc(0, 0, r * (.85 - k * .2), 0, 7); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(5); c.stroke()
    for k in range(6): a = k * 1.047; line(c, [(math.cos(a) * 40, math.sin(a) * 40), (math.cos(a) * 110, math.sin(a) * 110)], C("5a5e66"), 14)
    if smashed:
        for k in range(5): a = k * 1.3; line(c, [(0, 0), (math.cos(a) * r * .95, math.sin(a) * r * .95)], INK, 5)
    c.restore()


def bear_cam(c, x, y, s, t, eye="crane", pose=None):
    """grizzly with RED eyes (Crane's shapes)"""
    quad(c, x, y, s, 1, t, 0, sp=BEAR, eye=eye, pose=pose)


# ================================================================ c10–c14 props
def tree_trunk(c, x, yf, h=700, broken=0., ang=0., col="4a3424"):
    """sharp foreground trunk; broken 0..1 snaps it at mid height and tips the top over by ang"""
    if broken <= 0:
        c.rectangle(x - 34, yf - h, 68, h); fill(c, C(col)); line(c, [(x - 10, yf - h), (x - 14, yf)], (0, 0, 0, .2), 6); return
    mid = yf - h * .45; c.rectangle(x - 34, mid, 68, yf - mid); fill(c, C(col))
    c.new_path(); c.move_to(x - 34, mid); c.line_to(x - 14, mid - 26); c.line_to(x + 4, mid - 6); c.line_to(x + 20, mid - 30); c.line_to(x + 34, mid); fill(c, C(col))
    c.save(); c.translate(x + 34, mid); c.rotate(ang * broken); c.rectangle(-68, -h * .55, 68, h * .55); fill(c, mix(C(col), (0, 0, 0), .1)); c.restore()
    for k in range(6): r = random.Random(k + int(x)); line(c, [(x, mid), (x + r.uniform(-90, 90) * broken, mid + r.uniform(-60, 30) * broken)], C("c8a070"), 4)


def scratches(c, r, a=1.):
    """little red cuts on a hurt character's face/arm"""
    hx, hy = r["head"]; R = r["R"]
    for k, (dx, dy) in enumerate(((-.4, -.3), (.3, .2), (-.1, 2.4), (.5, 3.2))):
        line(c, [(hx + dx * R, hy + dy * R), (hx + dx * R + 10, hy + dy * R + 8)], C("e83a3a"), 3)


def cardboard_drawing(c, x, y, w=520, h=360, t=0., a=1., ang=0.):
    """the kids' crayon drawing: messy-haired boy, crooked smile, a pigeon on his shoulder"""
    c.save(); c.translate(x, y); c.rotate(ang); c.push_group()
    c.new_path(); c.rectangle(-w / 2, -h / 2, w, h); fill(c, C("c8a070"))
    for k in range(5): line(c, [(-w / 2 + 10, -h / 2 + 30 + k * 70), (w / 2 - 10, -h / 2 + 34 + k * 70)], (0, 0, 0, .05), 3)
    s = h / 360
    c.new_path(); c.move_to(-45 * s, 40 * s); c.line_to(45 * s, 40 * s); c.line_to(60 * s, 165 * s); c.line_to(-60 * s, 165 * s); c.close_path(); fill(c, C("3a8a3e"))   # green hoodie
    line(c, [(-42 * s, 50 * s), (-80 * s, 140 * s)], C("3a8a3e"), 16 * s); line(c, [(42 * s, 50 * s), (78 * s, 138 * s)], C("3a8a3e"), 16 * s)   # arms down
    line(c, [(0, -2 * s), (0, 40 * s)], C("1a1a1e"), 7 * s)
    c.new_path(); c.arc(0, -40 * s, 70 * s, 0, 7); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(7 * s); c.stroke()
    for k in range(9): a_ = math.pi + k * .4; line(c, [(math.cos(a_) * 70 * s, -40 * s + math.sin(a_) * 70 * s), (math.cos(a_) * 100 * s, -40 * s + math.sin(a_) * 100 * s - 10 * s)], C("6a4024"), 7 * s)   # messy hair
    for ex in (-25, 25): c.new_path(); c.arc(ex * s, -50 * s, 8 * s, 0, 7); fill(c, C("1a1a1e"))
    c.new_path(); c.move_to(-30 * s, -10 * s); c.curve_to(-10 * s, 5 * s, 20 * s, 10 * s, 38 * s, -18 * s); c.set_source_rgb(*C("c83a3a")); c.set_line_width(6 * s); c.stroke()   # crooked smile
    c.new_path(); ell(c, 90 * s, 40 * s, 32 * s, 22 * s); fill(c, C("8a90a0")); c.new_path(); c.arc(112 * s, 20 * s, 14 * s, 0, 7); fill(c, C("6a7a8a"))   # pigeon on the shoulder
    c.new_path(); c.move_to(124 * s, 18 * s); c.line_to(138 * s, 22 * s); c.line_to(124 * s, 26 * s); fill(c, C("e8b060"))
    font(c, int(40 * s)); text(c, "FINN!", w / 2 - 170 * s, -h / 2 + 60 * s, C("c83a3a"))
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def tent(c, x, yf, w=300, col="e8604a", open_=0.):
    c.new_path(); c.move_to(x - w / 2, yf); c.line_to(x, yf - w * .7); c.line_to(x + w / 2, yf); fill(c, C(col))
    c.new_path(); c.move_to(x - w * .14, yf); c.line_to(x, yf - w * .45); c.line_to(x + w * .14, yf); fill(c, mix(C(col), (0, 0, 0), .45))


def steam(c, x, y, w, t, a=1., seed=8):
    if a <= 0: return
    r = random.Random(seed)
    for k in range(14):
        ph = (t * .6 + r.random()) % 1; px = x + r.uniform(-w / 2, w / 2) + 30 * math.sin(t + k); py = y - ph * 400
        c.new_path(); c.arc(px, py, 30 + 80 * ph, 0, 7); fill(c, (.92, .92, .95), a * .35 * (1 - ph))


def rain_band(c, x0, x1, y0, y1, t, n=260, seed=3, a=.6):
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(x0, x1); L_ = y1 - y0; y = y0 + (t * 1600 + r.random() * L_) % L_
        line(c, [(x, y), (x - 10, y + 46)], (.75, .85, 1, a), 3)


def air_box(c, x, y, s=1., open_=0., mimic=0.):
    """cardboard box with air holes (Mimic's bed for the night); open_ folds the flaps up; mimic peeks out"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if mimic: chameleon(c, -10, -118, .8, 1, 0, "8a9078")
    c.rectangle(-110, -120, 220, 120); fill(c, C("c8a070"))
    for k in range(5): c.new_path(); c.arc(-70 + k * 35, -70, 6, 0, 7); fill(c, C("5a4030"))
    for sd in (-1, 1):
        c.save(); c.translate(sd * 110, -120); c.rotate(-sd * (1.9 * open_)); c.rectangle(-110 if sd > 0 else 0, -10, 110, 12); fill(c, C("b89060")); c.restore()
    c.restore()


def sneeze_fx(c, x, y, t, t0, a=1.):
    q = (t - t0) / .5
    if not 0 <= q <= 1: return
    for k in range(12): ang = -1.2 + k * .2; d = 40 + 200 * q; c.new_path(); c.arc(x + math.cos(ang) * d, y + math.sin(ang) * d * .6, 6 * (1 - q) + 2, 0, 7); fill(c, (1, 1, 1), (1 - q) * a)


def snake_wrap(c, x, ytop, ybot, t, q=1., col="5a7a3a", eye="crane", w=26):
    """snake coiled round a leg at x (rings from ybot up to ytop as q grows), head raised beside the knee, tail on the ground"""
    g = C(col); dk = mix(g, (0, 0, 0), .3); n = 5; top = lerp(ybot, ytop, q)
    line(c, [(x - 40, ybot), (x - 160, ybot + 6), (x - 260, ybot - 4)], g, w * .8)                         # tail along the ground
    for k in range(n):
        y = lerp(ybot - 20, top, k / (n - 1)); rx = 52
        c.new_path(); c.save(); c.translate(x, y); c.scale(1, .32); c.arc(0, 0, rx, 0, math.pi); c.restore(); c.set_source_rgb(*g); c.set_line_width(w); c.stroke()   # front half of a ring
        c.new_path(); c.save(); c.translate(x, y); c.scale(1, .32); c.arc(0, 0, rx, .2, math.pi - .2); c.restore(); c.set_source_rgba(1, 1, 1, .15); c.set_line_width(4); c.stroke()
    hx, hy = x + 70, top - 60 - 10 * math.sin(t * 4)
    line(c, [(x + 50, top), (x + 70, top - 30), (hx, hy)], g, w)
    c.new_path(); ell(c, hx + 18, hy, 34, 20, -.2); fill(c, g); _eye(c, hx + 24, hy - 8, 6, eye)
    line(c, [(hx + 48, hy + 4), (hx + 66, hy + 8 + 4 * math.sin(t * 20))], C("e83a3a"), 3)


def eagle_standing(c, x, yf, s, t, eye="finn", look=(0, 0), col="6a4a30", flap=0., ang=-.7):
    """a LANDED eagle: body tilted upright, wings folded, two straight yellow legs down to the ground at yf"""
    lift = 82 * s; cy = yf - lift
    bx, by = -math.sin(ang) * 30 * s * -1, 0                                      # belly point (local 0, +30s) rotated about the body centre
    bx = -30 * s * math.sin(ang); by = 30 * s * math.cos(ang)
    for k in (-1, 1):
        lx = x + bx + k * 12 * s
        line(c, [(lx, cy + by), (lx, yf - 6 * s)], C("f0b040"), 7 * s)
        for d in (-1, 0, 1): line(c, [(lx, yf - 6 * s), (lx + 14 * s * d + 8 * s, yf)], INK, 3.5 * s)
    c.save(); c.translate(x, cy); c.rotate(ang); c.translate(-x, -cy)
    wing_bird(c, x, cy, s, 1, t, col=col, kind="eagle", flap=flap, tuck=1, eye=eye, look=look); c.restore()
