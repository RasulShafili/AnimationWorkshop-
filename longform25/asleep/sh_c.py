"""asleep c07–c09: market chase → Nora in the bus station (deaf, types) → the plan (tower on the hill) → bridge blocked → fire-truck ladder
over the roofs → train roof over the river → the zoo (giraffe, penguins, LION) → ice cream truck + fish sticks → the tower: fish-stick
trail scares the guards → control room: Crane → 2% → Leo pulls Crane's earplug → 0% → Leo falls asleep pointing at the red cable."""
from kit import *


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


def _rotp(pt, piv, a):
    """rotate a point around piv by a (cairo convention)"""
    dx, dy = pt[0] - piv[0], pt[1] - piv[1]; ca, sa = math.cos(a), math.sin(a)
    return piv[0] + dx * ca - dy * sa, piv[1] + dx * sa + dy * ca


def _body_frame(c, r, p, x, y):
    """push the transform the rig used for the head (rot → lean → tilt) so head props sit on the drawn head"""
    c.save()
    if p.get("rot"): a, pv = p["rot"]; c.translate(*pv); c.rotate(a); c.translate(-pv[0], -pv[1])
    hp = r["hip"]; c.translate(*hp); c.rotate(r["lean"]); c.translate(-hp[0], -hp[1])
    hx, hy = r["head"]; R = r["R"]; c.translate(hx, hy + R); c.rotate(p.get("tilt", 0.)); c.translate(-hx, -(hy + R))


def head_world(r, p):
    """screen/world position of the drawn head centre (after lean, tilt, rot)"""
    hx, hy = r["head"]; R = r["R"]
    pt = _rotp((hx, hy), (hx, hy + R), p.get("tilt", 0.)); pt = _rotp(pt, r["hip"], r["lean"])
    if p.get("rot"): pt = _rotp(pt, p["rot"][1], p["rot"][0])
    return pt


def leo2(F_, x, y=YF, p=None, h=None, down=0.):
    """Leo with the headphones locked to the drawn head even when leaning / tilted / rotated"""
    p = dict(p or {}); r = F_.ch(LEO, x, y, p, h)
    _body_frame(F_.c, r, p, x, y); headphones(F_.c, r, p.get("face", 0), down=down); F_.c.restore()
    return r


def hop(x, x0, w=230, hgt=170):
    """jump arc height while passing x0"""
    d = (x - x0) / w
    return hgt * math.cos(d * math.pi / 2) if abs(d) < 1 else 0.


def nora_type(F_, x, y=YF, p=None, h=None, typing=True):
    """Nora holds the phone out at chest height in her front (right) hand and types with the other thumb"""
    h = h or NORA.h; p = dict(p or {}); p.setdefault("face", 1); f = p["face"]
    ty = y - .58 * h; jig = 5 * math.sin(F_.t * 22) if typing else 0
    p.setdefault("ra_to", (x + f * .2 * h, ty)); p.setdefault("la_to", (x + f * .17 * h, ty + 8 + jig))
    p.setdefault("look", (.6 * f, .8))
    r = F_.ch(NORA, x, y, p, h)
    hd = r["hands"]["ra"]; phone_hand(F_.c, (hd[0], hd[1] + 8), 1.2 * h / 340, scr="b89aff", ang=.25 * f)
    return r, F_.c.user_to_device(hd[0] + f * 4, hd[1] - 40 * h / 340)


def typed_bubble(F_, lid, tip, x=1060, y=70, s=.68, w=760, frac=1.):
    """typed message bubble (text appears as she types) with a tail down to her phone (tip, screen coords)"""
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    n = int(len(txt) * clamp(frac)); shown = txt[:n] if n < len(txt) else txt
    c = F_.screen(); font(c, 44 * s); nl = len(__import__("kit")._wrap(c, shown or ".", w * s - 80 * s)); hh = (90 + 58 * nl) * s
    bx0, bx1 = x + 50, x + 190
    c.new_path(); c.move_to(bx0, y + hh + 20); c.line_to(tip[0], tip[1]); c.line_to(bx1, y + hh + 20); c.close_path(); fill(c, C("1a1a20"))
    c.new_path(); c.move_to(bx0 + 14, y + hh); c.line_to(tip[0], tip[1] - 12); c.line_to(bx1 - 14, y + hh); c.close_path(); fill(c, C("f4f4f8"))
    typed(c, x, y, shown + ("|" if n < len(txt) and int(F_.t * 4) % 2 else ""), 1., s, w)


def _lamp_c(c, x, yf):
    c.rectangle(x - 6, yf - 380, 12, 380); fill(c, C("2a2e38")); c.rectangle(x - 6, yf - 380, 56, 10); fill(c, C("2a2e38"))
    c.new_path(); ell(c, x + 48, yf - 368, 20, 9); fill(c, C("ffe8a8")); glow(c, x + 48, yf - 350, 200, "ffd890", .25)


def tower_view(F_, z0=1., z1=1.08, fx=1100, fy=420, blink=True, moon=(1650, 150)):
    """THE tower, always the same: grey needle with red lights on a dark hill across the river (matches d31 on the hilltop).
    Drawn full-frame in screen coordinates on top of the tower_ext set; slow push-in toward (fx, fy)."""
    F_.set("tower_ext", (1120, 640, 1.)); c = F_.screen(); t = F_.t
    z = lerp(z0, z1, ease(F_.p)); c.save(); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
    g = cairo.LinearGradient(0, -300, 0, 720); g.add_color_stop_rgb(0, *C("070a1a")); g.add_color_stop_rgb(1, *C("26345a"))
    c.rectangle(-400, -400, W + 800, 1200); c.set_source(g); c.fill()
    rr = random.Random(4)
    for _ in range(120): c.new_path(); c.arc(rr.uniform(-300, W + 300), rr.uniform(-300, 560), rr.uniform(1, 2.6), 0, 7); fill(c, (1, 1, .95), rr.uniform(.3, .9))
    glow(c, *moon, 200, "c8d8ff", .16); c.new_path(); c.arc(*moon, 48, 0, 7); fill(c, C("f2f0e0"))
    x = -300                                                                  # far city on the other bank
    while x < W + 300:
        bw = rr.uniform(60, 130); bh = rr.uniform(30, 120); c.rectangle(x, 690 - bh, bw, bh + 4); fill(c, C(rr.choice(["141a2c", "1a2036", "182034"])))
        for yy in range(int(690 - bh + 8), 684, 16):
            for xx in range(int(x + 6), int(x + bw - 8), 14):
                if rr.random() < .4: c.rectangle(xx, yy, 6, 8); fill(c, C("ffd890"), .7)
        x += bw + rr.uniform(4, 14)
    c.new_path(); c.move_to(380, 700); c.curve_to(620, 470, 860, 430, 1100, 425); c.curve_to(1340, 430, 1580, 470, 1820, 700); c.close_path(); fill(c, C("1a2e22"))   # the hill
    c.new_path(); c.move_to(600, 700); c.curve_to(760, 560, 900, 500, 1100, 490); c.curve_to(1000, 560, 900, 640, 860, 700); c.close_path(); fill(c, C("223a2a"))
    line(c, [(1100, 428), (1080, 520), (1120, 600), (1060, 700)], C("4a4438"), 6)                     # road up the hill
    # grey needle (same colours as the hilltop close-up): tapered shaft, two platforms, antenna
    c.new_path(); c.move_to(1070, 430); c.line_to(1094, 120); c.line_to(1106, 120); c.line_to(1130, 430); c.close_path(); fill(c, C("6a6e78"))
    c.new_path(); c.move_to(1100, 430); c.line_to(1100, 120); c.line_to(1106, 120); c.line_to(1130, 430); c.close_path(); fill(c, C("5a5e68"))
    for py, pw in ((300, 34), (190, 26)): c.new_path(); rrect(c, 1100 - pw, py - 8, 2 * pw, 16, 5); fill(c, C("7a7e88"))
    line(c, [(1100, 120), (1100, 40)], C("8a8e98"), 4)
    c.rectangle(1092, 412, 16, 18); fill(c, C("ffd890"))
    on = (int(t * 2) % 2) if blink else 1
    for py, rad in ((40, 7), (190, 6), (300, 6)):
        c.new_path(); c.arc(1100, py, rad, 0, 7); fill(c, C("ff3a3a") if on else C("6a2a2a"))
        if on: glow(c, 1100, py, 50, "ff3a3a", .7)
    g = cairo.LinearGradient(0, 700, 0, 900); g.add_color_stop_rgb(0, *C("1e2e50")); g.add_color_stop_rgb(1, *C("0c1628"))   # the river
    c.rectangle(-400, 700, W + 800, 500); c.set_source(g); c.fill()
    for k in range(70):
        r2 = random.Random(k); xx = r2.uniform(-200, W + 200); yy = r2.uniform(705, 880); sh = 20 * math.sin(t * 1.5 + k)
        line(c, [(xx + sh, yy), (xx + sh + r2.uniform(20, 70), yy)], C("ffd890") if k % 3 else C("aab8e0"), 2)
    for k in range(5): line(c, [(1100 - 10 + 3 * math.sin(t * 3 + k), 712 + k * 26), (1100 + 10 + 3 * math.sin(t * 3 + k), 712 + k * 26)], (1, .3, .3, .5 * on), 4)   # red reflection
    c.restore(); return c


def nora(F_, x, y=YF, p=None, h=None, phone=False):
    p = dict(p or {})
    if phone: p.setdefault("ra", (1.5, 2.1))
    r = F_.ch(NORA, x, y, p, h)
    if phone: phone_hand(F_.c, r["hands"]["ra"], .8 * (h or NORA.h) / 340, scr="b89aff")
    return r


def nora_go(F_, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, **p):
    return any_go(F_, NORA, x0, x1, t0, t1, run, y, h, **p)


def say_typed(F_, lid, x=1180, y=90, s=.75, w=760):
    """Nora's typed text pops up as a phone bubble while her line plays"""
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    c = F_.screen(); typed(c, x, y, txt, fade_in(F_.u, .1), s, w)


KEEPER = Ch("KEEPER", 370, "6a8a4a", "54703a", "4a4a3a", "1a1a1a", "short", "2a1c14", kind="man", extra={"cap": "4a6a3a"})
DRIVER = Ch("DRIVER", 380, "3a5aa8", "2a4a90", "2a2a30", "1a1a1a", "short", "1e1410", kind="man", extra={"cap": "1e2a48"})


def train_top(c, x0, n=3, y=520, t=0., driver=True, F_=None):
    """commuter train standing on the rail bridge (side view), roof at y-150"""
    L = 520
    for k in range(n):
        x = x0 + k * (L + 16); c.new_path(); rrect(c, x, y - 150, L, 150, 16); fill(c, C("c8ccd4"))
        c.rectangle(x, y - 60, L, 10); fill(c, C("3a6ad8"))
        for j in range(5): c.new_path(); rrect(c, x + 30 + j * 98, y - 128, 64, 56, 8); fill(c, C("ffe8a8"), .8)
        for wx in (x + 60, x + L - 60): c.new_path(); c.arc(wx, y - 4, 16, 0, 7); fill(c, C("2a2a30"))
    if driver:                                                         # cab nose + window with the snoring driver
        fx = x0 + n * (L + 16) - 16; c.new_path(); c.move_to(fx - 4, y - 150); c.curve_to(fx + 60, y - 150, fx + 90, y - 90, fx + 90, y - 20); c.line_to(fx + 90, y); c.line_to(fx - 4, y); fill(c, C("c8ccd4"))
        c.rectangle(fx - 4, y - 60, 94, 10); fill(c, C("3a6ad8")); c.new_path(); c.arc(fx + 70, y - 34, 10, 0, 7); fill(c, C("ffe8a8"))
        wx, wy, ww, wh = fx - 170, y - 140, 236, 92
        c.new_path(); rrect(c, wx, wy, ww, wh, 10); fill(c, C("4a5a78")); glow(c, wx + ww / 2, wy + wh / 2, 120, "ffe8a8", .25)
        if F_ is not None:
            c.save(); c.new_path(); rrect(c, wx, wy, ww, wh, 10); c.clip()
            r = F_.ch(DRIVER, wx + 110, y + 40, dict(face=1, blink=1, expr="tired", mouth="o", tilt=.45 + .03 * math.sin(t * 1.6)), 165)
            c.restore(); hx, hy = r["head"]
            c.new_path(); rrect(c, wx, wy, ww, wh, 10); fill(c, (.8, .9, 1), .12)
            zz(c, hx + 20, wy - 4, t, .6)
        font(c, 18); text(c, "714", fx + 10, y - 80, C("2a3a52")) if False else None
# ================================================================ c07_n1 the chase
@S("c07_n1")
def d01_run(F):
    """Leo sprints down Main Street, Pickle running at his heels on the pavement, two men in black chasing"""
    xl = lerp(400, 1900, F.p); c = F.set("main_street", (xl + 100, 780, 1.3))
    pickle(c, xl + 170, YF, .5, 1, F.t, run=1, dist=F.u * 420)
    leo_go(F, 400, 1900, 0, F.D, run=True, expr="shock")
    for k in range(2): any_go(F, MEN[k], -100 - k * 160, 1500 - k * 160, 0, F.D, run=True, plugs=True, expr="angry")

@S("c07_n1", "market,")
def d02_market(F):
    """night market: Leo hurdles a fruit seller asleep against his stall, Pickle leaps after him; oranges roll;
    the chaser has to pull up short in front of the seller and the oranges"""
    xl = lerp(500, 1800, F.p); c = F.set("market_night", (xl + 80, 800, 1.35))
    any_go(F, MAN2, 100, 880, .6, F.D * .92, run=True, plugs=True, expr="angry")
    sleeper(F, extra(81, 360), 1150, YF, "slump", 1)
    for k in range(6): c.new_path(); c.arc(1000 + k * 50 - 60 * F.u, YF - 10, 18, 0, 7); fill(c, C("f2902a"))
    xp = xl + 150; pickle(c, xp, YF - hop(xp, 1150, 200, 130), .5, 1, F.t, run=1, dist=F.u * 420)
    leo_go(F, 500, 1800, 0, F.D, run=True, y=YF - hop(xl, 1150, 230, 175), expr="determined")

@S("c07_n1", "hand")
def d03_grab(F):
    """Leo races past the bus-station door; Nora's arm shoots out of the dark doorway, her hand closes on his hood
    and she yanks him backwards inside (headphones stay on, Pickle scrambles in after him)"""
    c = F.set("main_street", (1640, 780, 1.4))
    DX0, DX1 = 1230, 1640                                                    # dark doorway of the bus station
    c.rectangle(DX0 - 24, 600, DX1 - DX0 + 48, 480); fill(c, C("5a6a7a")); c.rectangle(DX0, 624, DX1 - DX0, 456); fill(c, C("101420"))
    c.new_path(); rrect(c, DX0 - 10, 540, DX1 - DX0 + 20, 54, 8); fill(c, C("3a6ad8")); font(c, 30); text(c, "BUS STATION", DX0 + 22, 578, (1, 1, 1))
    tg, tp = .75, 1.0                                                        # grab / pull start (s into the shot)
    any_go(F, MAN1, 250, 1080, 0, F.D, run=True, plugs=True, expr="angry")
    if F.u < tg:                                                             # running past the door
        xl = lerp(1380, 1780, F.u / tg); xp = xl + 160
        nora(F, 1470, YF, dict(face=1, expr="determined"))
        c.save(); c.rectangle(DX0, 624, DX1 - DX0, 456); c.set_source_rgba(.06, .08, .12, .82); c.fill(); c.restore()
        pickle(c, xp, YF, .5, 1, F.t, run=1, dist=F.u * 420)
        leo2(F, xl, YF, walk_pose(xl - 1380, 1, LEO.h, run=True) | dict(expr="shock"))
        return
    q = ramp(F.u, tp, F.D * .95)
    xl = lerp(1780, 1540, q)
    pL = dict(face=1, expr="shock", lean=-.28, la=(1.9, .5), ra=(2.2, .4), ll=(.45, .05), rl=(.15, .1), mouth="open")
    gL = geo(LEO, xl, YF, pL)
    hood = _rotp((xl - .05 * LEO.h, YF - .74 * LEO.h), gL["hip"], -.28)
    xn = hood[0] - 118 + 30 * (1 - ramp(F.u, tg, tp))
    nora(F, xn, YF, dict(face=1, expr="determined", lean=.12, ra_to=hood))
    leo2(F, xl, YF, pL)
    r2 = geo(NORA, xn, YF, dict(face=1, lean=.12, ra_to=hood)); hx, hy = r2["hands"]["ra"]
    c.new_path(); c.arc(hx, hy, 15, 0, 7); fill(c, C("1a1a1a"))             # her fist closed on the hood
    xp = lerp(1930, xl + 120, ramp(F.u, tg, F.D)); pickle(c, xp, YF, .5, -1, F.t, run=1, dist=F.u * 420)
    a = .55 * ramp(F.u, F.D * .7, F.D)
    c.save(); c.rectangle(DX0, 624, DX1 - DX0, 456); c.set_source_rgba(.06, .08, .12, a); c.fill(); c.restore()


# ================================================================ c07_n2 Nora
@S("c07_n2")
def d04_nora_reveal(F):
    """inside the bus station: a girl in a purple jacket, finger on her lips; the men run past the window"""
    c = F.set("bus_station", (1200, 760, 1.35), (1200, 760, 1.45))
    for k in range(2): any_go(F, MEN[k], 2600 + k * 180, -200, 0, F.D, run=True, y=YF - 520, h=200, plugs=True)
    nora(F, 1100, YF, dict(face=1, expr="determined", la=(2.2, 2.6)))
    leo(F, 1400, YF, dict(face=-1, expr="shock")); pickle(c, 1560, YF, .6, -1, F.t)


@S("c07_n2", "nora.")
def d05_nora_card(F):
    """close on Nora; name card"""
    c = F.set("bus_station", (1100, YF - 260, 2.4), (1100, YF - 260, 2.55))
    nora(F, 1100, YF, dict(face=0, expr="happy"))
    c = F.screen(); name_card(c, 1300, 680, "NORA", "12 · BORN DEAF", "b89aff", fade_in(F.u, .1))


@S("c07_n2", "hearing")
def d06_aids(F):
    """insert: close on Nora's purple jacket pocket — two beige behind-the-ear hearing aids sit in it, switched OFF"""
    c = F.dark((.2, .12, .32)); z = lerp(1., 1.07, ease(F.p)); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *C("9a5ae8")); g.add_color_stop_rgb(1, *C("6a32b0")); c.rectangle(-100, -100, W + 200, H + 200); c.set_source(g); c.fill()
    for k in range(-6, 30): line(c, [(k * 80, -100), (k * 80 - 300, H + 100)], (0, 0, 0, .05), 3)          # fabric weave
    line(c, [(1500, -50), (1560, H + 50)], C("d8d8dc"), 26); line(c, [(1528, -50), (1588, H + 50)], C("4a2a80"), 6)   # zipper
    for y in range(0, H, 26): line(c, [(1514 + y * .055, y), (1546 + y * .055, y + 6)], C("b8b8c0"), 5)
    glow(c, 860, 620, 600, "ffffff", .18)
    c.new_path(); rrect(c, 380, 420, 960, 560, 60); fill(c, C("5a2a9a"))                  # pocket (open, dark inside)
    c.new_path(); rrect(c, 410, 450, 900, 120, 40); fill(c, C("1e1030"))
    for k in range(40): c.new_path(); c.arc(400 + k * 24, 418 + (k % 2) * 2, 3, 0, 7); fill(c, C("c8a8f0"), .7)   # stitching
    def aid(x, y, a):
        c.save(); c.translate(x, y); c.rotate(a)
        c.new_path(); c.move_to(-30, 120); c.curve_to(-70, 20, -40, -110, 40, -120); c.curve_to(90, -110, 90, -60, 50, -40); c.curve_to(10, 0, 30, 90, 20, 120); c.close_path()
        fill(c, C("e8d4bc")); c.new_path(); c.move_to(-30, 120); c.curve_to(-70, 20, -40, -110, 40, -120); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6); c.stroke()
        c.new_path(); c.arc(30, -86, 9, 0, 7); fill(c, C("3a3a40"))                       # mic hole
        c.new_path(); c.arc(-12, 60, 14, 0, 7); fill(c, C("8a8a90"))                      # switch
        line(c, [(40, -120), (110, -170), (170, -150), (190, -90)], C("d8e4f0"), 12)       # clear tube
        c.new_path(); ell(c, 196, -70, 28, 22); fill(c, C("f0e8e0")); c.restore()           # ear dome
    aid(700, 470, -.35); aid(1010, 490, .25)
    c.new_path(); rrect(c, 380, 560, 960, 420, 60); fill(c, C("6a32b0")); c.new_path(); rrect(c, 380, 560, 960, 40, 20); fill(c, C("7a42c0"))   # pocket front over the aids
    line(c, [(420, 600), (1300, 600)], C("c8a8f0"), 3)
    c.new_path(); rrect(c, 560, 160, 560, 120, 30); fill(c, (0, 0, 0), .55)
    font(c, 52); text(c, "HEARING AIDS", 600, 238, (1, 1, 1))
    c.new_path(); rrect(c, 1150, 180, 170, 80, 26); fill(c, C("e84a3a")); font(c, 44); text(c, "OFF", 1190, 236, (1, 1, 1))


@S("c07_n2", "hum")
def d07_immune(F):
    """graphic: hum rings hit Nora and slide off; she stays bright while the crowd behind sleeps"""
    c = F.set("bus_station", (1200, 760, 1.3))
    sleeper(F, extra(90, 340), 600, YF, "lean", 1); sleeper(F, extra(91, 340), 1800, YF, "slump", -1)
    hum_waves(c, 1200, 600, F.t, .9, 2.4)
    glow(c, 1200, 900, 300, "b89aff", .3)
    nora(F, 1200, YF, dict(face=0, expr="smug"))
    c = F.screen(); tag(c, 1280, 240, "IMMUNE", "b89aff", fade_in(F.u, .3))


# ================================================================ c07_nora1 typed
@S("c07_nora1")
def d08_types(F):
    """Nora holds her phone out at chest height and types fast; the words appear in a bubble whose tail leads to her phone"""
    c = F.set("bus_station", (1120, YF - 240, 1.75), (1150, YF - 240, 1.95))
    _, tip = nora_type(F, 960, YF, dict(face=1, expr="smug"))
    leo(F, 1330, YF, dict(face=-1, expr="raised", look=(-.6, .5)))
    typed_bubble(F, "c07_nora1", tip, 790, 40, .6, frac=ramp(F.u, 0, F.D * .75))


# ================================================================ c07_n3 the network — the tower
@S("c07_n3")
def d09_trucks_map(F):
    """Nora's phone: a city map with red truck dots she has tracked"""
    c = F.dark((.05, .04, .1))
    c.new_path(); rrect(c, 560, 60, 800, 960, 50); fill(c, C("111318")); c.new_path(); rrect(c, 590, 120, 740, 860, 30); fill(c, C("1e2a3a"))
    for k in range(9): line(c, [(600, 160 + k * 95), (1320, 200 + k * 95)], (1, 1, 1, .1), 10)
    for k in range(6): line(c, [(640 + k * 130, 130), (700 + k * 120, 970)], (1, 1, 1, .1), 10)
    r = random.Random(5)
    for k in range(int(ramp(F.u, 0, F.D * .7) * 12)): px, py = 640 + r.uniform(0, 640), 160 + r.uniform(0, 780); c.new_path(); c.arc(px, py, 14, 0, 7); fill(c, C("ff4a3a"))
    font(c, 34); text(c, "CRANE TRUCKS — 7:30 → 8:30", 610, 105, (1, 1, 1))


@S("c07_n3", "emergency")
def d10_network(F):
    """diagram: millions of phones ← towers ← ONE master switch (pulsing)"""
    c = F.dark((.03, .04, .09))
    mx, my = W / 2, 260; c.new_path(); rrect(c, mx - 160, my - 70, 320, 140, 20); fill(c, C("b8201a"))
    font(c, 34); text(c, "MASTER SWITCH", mx - tw(c, "MASTER SWITCH") / 2, my + 12, (1, 1, 1)); glow(c, mx, my, 200, "ff4a3a", .25 + .15 * math.sin(F.t * 4))
    for k in range(5):
        tx = 260 + k * 350; ty = 560; line(c, [(mx, my + 70), (tx, ty - 60)], (1, 1, 1, .3), 4)
        line(c, [(tx - 30, ty + 40), (tx, ty - 60), (tx + 30, ty + 40)], C("c8ccd4"), 6)
        for j in range(4):
            px = tx - 120 + j * 80; py = 820; line(c, [(tx, ty + 40), (px, py - 40)], (1, 1, 1, .15), 3)
            hum_phone(c, px, py, .35, F.t + j, wave=False)
    hum_waves(c, mx, my, F.t, .6, 1.2)


@S("c07_n3", "tower,")
def d11_tower_far(F):
    """through the station window: the Emergency Broadcast Tower — grey needle, red lights — on the hill across the river"""
    c = tower_view(F, 1.05, 1.18)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, W, H); c.rectangle(160, 70, 1600, 860); fill(c, C("c8ccd4")); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for x in (160, 960, 1760): line(c, [(x, 70), (x, 930)], C("8a909a"), 26)
    line(c, [(160, 70), (1760, 70)], C("8a909a"), 26); line(c, [(160, 930), (1760, 930)], C("8a909a"), 30)
    c.new_path(); c.move_to(300, 110); c.line_to(520, 110); c.line_to(250, 700); c.line_to(200, 700); c.close_path(); fill(c, (1, 1, 1), .05)   # glass sheen
    tag(c, 1440, 200, "CRANE'S TOWER", ORANGE, pop(F, "c07_n3", "crane's", n=2))


# ================================================================ c07_nora2 deal
@S("c07_nora2")
def d12_deal(F):
    """Nora types the plan (bubble from her phone); at 'Deal?' she holds out her fist and Leo bumps it"""
    c = F.set("bus_station", (1150, YF - 240, 1.75), (1160, YF - 240, 1.95))
    td = lt(F, "c07_nora2", "deal?"); dl = F.u > td
    if not dl:
        _, tip = nora_type(F, 990, YF, dict(face=1, expr="determined"))
        leo(F, 1300, YF, dict(face=-1, expr="raised", look=(-.6, .5)))
        typed_bubble(F, "c07_nora2", tip, 820, 40, .6, frac=ramp(F.u, 0, td * .95))
    else:
        q = ramp(F.u, td, td + .5); mx = 1150; my = YF - .55 * 345
        nora(F, 1050, YF, dict(face=1, expr="happy", ra_to=(lerp(1100, mx - 14, q), my)))
        leo(F, 1255, YF, dict(face=-1, expr="happy", la_to=(lerp(1205, mx + 14, q), my)))
        glow(c, mx, my, 70, "ffffff", .6 * pulse(F.u, td + .5, .3))


# ================================================================ c07_n4 10 km, 61%, 1h15
@S("c07_n4")
def d13_hill(F):
    """Leo and Nora on the near river bank look at the far hill with the tower; '10 KM'; HUD battery 61% + fuel 1h 15m"""
    c = tower_view(F, 1., 1.1, 1100, 500, moon=(640, 230))
    c.new_path(); c.move_to(-50, 900); c.curve_to(400, 860, 900, 900, 1300, 940); c.line_to(1300, H + 10); c.line_to(-50, H + 10); fill(c, C("1a2230"))   # near bank
    c.new_path(); c.move_to(-50, 900); c.curve_to(400, 860, 900, 900, 1300, 940); c.set_source_rgb(*C("2e3a4a")); c.set_line_width(8); c.stroke()
    _lamp_c(c, 860, 960)
    nora(F, 300, 975, dict(face=1, expr="determined", look=(.6, -.5)), 280)
    leo(F, 480, 985, dict(face=1, expr="worried", look=(.6, -.5)), 290)
    pickle(c, 640, 985, .42, 1, F.t, look=(1, -1))
    c.set_dash([14, 12]); line(c, [(560, 720), (1060, 450)], (1, .9, .6, .6 * pop(F, "c07_n4", "ten")), 4); c.set_dash([])
    tag(c, 1180, 560, "10 KM", "ffe08a", pop(F, "c07_n4", "ten"))
    battery(c, 60, 60, 61, 1., pop(F, "c07_n4", "battery"))
    fuel(c, 1390, 60, "1h 15m", pop(F, "c07_n4", "plane"), 1.)


# ================================================================ c08_n1 bridge blocked → fire truck → ladder
@S("c08_n1")
def d14_bridge(F):
    """the bridge: two armored trucks parked nose to tail across the deck; two guards with orange earplugs stand in front of them"""
    c = F.set("bridge", (1130, 800, 1.15), (1150, 800, 1.2))
    armored_truck(c, 1120, YF + 20, .9, -1, F.t); armored_truck(c, 1780, YF + 20, .9, -1, F.t)
    for k, x in enumerate((900, 1450)): crane_man(F, MEN[k], x, YF + 95, dict(face=1 if k == 0 else -1, expr="smug", la=(.15, .1), ra=(.15, .1)), 380)
    pk = ramp(F.u, .3, 1.0) * 30                                                         # kids hide behind crates and peek
    leo(F, 520, YF + 70 - pk, dict(face=1, expr="worried"), 290); nora(F, 420, YF + 70 - pk * .7, dict(face=1, expr="worried"), 280)
    for bx, by, bw, bh in ((330, YF + 90, 170, 150), (500, YF + 90, 170, 150), (410, YF - 60, 160, 120)):
        c.new_path(); rrect(c, bx, by - bh, bw, bh, 6); fill(c, C("9a6a3a"))
        c.rectangle(bx, by - bh, bw, 12); fill(c, C("b8844a")); line(c, [(bx + 10, by - bh + 16), (bx + bw - 10, by - 8)], C("7a5228"), 8)
        c.set_source_rgb(*C("6a4420")); c.set_line_width(4); c.rectangle(bx, by - bh, bw, bh); c.stroke()


@S("c08_n1", "fire")
def d15_fire_truck(F):
    """a parked fire truck, lights still flashing; the kids look at the steering wheel, then at the ladder"""
    c = F.set("main_street", (1200, 780, 1.25))
    fire_truck(c, 1250, YF + 30, 1.2, 1, F.t, ladder_up=ramp(F.u, F.D * .6, F.D))
    leo(F, 600, YF, dict(face=1, expr="raised")); nora(F, 450, YF, dict(face=1, expr="smug"))
    c = F.screen(); tag(c, 600, 240, "CAN'T DRIVE", "ff6a4a", pop(F, "c08_n1", "can't"))


@S("c08_n1", "ladder")
def d16_ladder(F):
    """rooftops: the fire ladder laid across the gap; Leo crawls over with Pickle, Nora behind, the alley far below"""
    c = F.set("roofs_night", (1200, 760, 1.25), (1250, 760, 1.32))
    line(c, [(820, 812), (1580, 852)], C("d8dce4"), 10); line(c, [(820, 836), (1580, 876)], C("d8dce4"), 10)
    for k in range(16): x = 830 + k * 48; line(c, [(x, 812 + (x - 820) * .053), (x, 836 + (x - 820) * .053)], C("d8dce4"), 6)
    xl = lerp(860, 1420, F.p); yl = 812 + (xl - 820) * .053
    leo2(F, xl, yl, dict(face=1, kneel=1, lean=.5, expr="worried", la=(1.4, .2), ra=(1.3, .3)), 300)
    pickle(c, xl + 130, yl, .4, 1, F.t)
    xn = max(700, xl - 260); yn = 812 + (xn - 820) * .053 if xn > 820 else 820
    nora(F, xn, yn, dict(face=1, kneel=1, lean=.5, expr="determined", la=(1.4, .2), ra=(1.3, .3)), 290)


# ================================================================ c08_n2 train roof → zoo
@S("c08_n2")
def d17_train(F):
    """the rail bridge: the kids walk along the roof of a stopped train over the river; the driver snores in the cab window"""
    c = F.set("river_night", (1200, 420, 1.9), (1350, 420, 1.9))
    train_top(c, 108, 3, 520, F.t, F_=F)
    leo_go(F, 800, 1450, 0, F.D, y=370, h=120, la=(1.6, .1), ra=(1.6, .1))
    nora_go(F, 640, 1290, 0, F.D, y=370, h=116)


@S("c08_n2", "zoo.")
def d18_zoo_gate(F):
    """the zoo gate: both leaves swung wide open; the keeper asleep on a stool by the ticket booth"""
    c = F.set("zoo_street", (1200, 760, 1.15), (1200, 760, 1.25))
    for sd, px in ((-1, 875), (1, 1525)):                                     # open gate leaves, swung outward (foreshortened)
        tip = px + sd * 230
        c.new_path(); c.move_to(px, 470); c.line_to(tip, 520); c.line_to(tip, 1050); c.line_to(px, 1080); c.close_path(); fill(c, C("2a2e36"), .35)
        for k in range(9):
            x = px + sd * (14 + k * 25); y0 = lerp(470, 520, (k * 25 + 14) / 230); y1 = lerp(1080, 1050, (k * 25 + 14) / 230)
            line(c, [(x, y0), (x, y1)], C("8a8e98"), 7)
        line(c, [(px, 470), (tip, 520)], C("9aa0aa"), 12); line(c, [(px, 780), (tip, 790)], C("9aa0aa"), 10); line(c, [(px, 1074), (tip, 1046)], C("9aa0aa"), 10)
        for hy in (520, 1000): c.new_path(); c.arc(px, hy, 12, 0, 7); fill(c, C("3a3e48"))
    bx = 360; c.new_path(); rrect(c, bx, 640, 300, 440, 10); fill(c, C("c86a3a"))      # ticket booth
    c.new_path(); c.move_to(bx - 30, 650); c.line_to(bx + 150, 580); c.line_to(bx + 330, 650); fill(c, C("2a6a3a"))
    c.new_path(); rrect(c, bx + 40, 720, 220, 150, 8); fill(c, C("ffe8a8"), .85); font(c, 34); text(c, "TICKETS", bx + 80, 905, (1, 1, 1))
    sleep_sit(F, KEEPER, 760, YF, -1, None, dict(tilt=-.45, look=(0, 1)), chair=True)
    leo(F, 1550, YF, dict(face=-1, expr="raised")); nora(F, 1720, YF, dict(face=-1, expr="worried"))


@S("c08_n2", "animals")
def d19_eyes(F):
    """darkness behind the gate: dozens of glowing eyes blink open"""
    c = F.set("zoo_street", (1200, 860, 2.0))
    r = random.Random(7)
    for k in range(int(ramp(F.u, 0, 1.5) * 18)):
        x, y = 940 + r.uniform(0, 520), 760 + r.uniform(0, 260); glow(c, x, y, 26, "c8ff4a", .6)
        for dx in (-10, 10): c.new_path(); c.arc(x + dx, y, 5, 0, 7); fill(c, C("e8ff8a"))


# ================================================================ c08_n3 giraffe / penguins / lion
@S("c08_n3")
def d20_giraffe(F):
    """a giraffe munches the leafy roof plants of the bus stop"""
    c = F.set("zoo_street", (1950, 760, 1.4))
    giraffe(c, 1950, YF, .55, 1, F.t, 1.)
    for k in range(7): c.new_path(); c.arc(1990 + k * 42, 628 + 6 * math.sin(k), 26, 0, 7); fill(c, C("3a8a4a"))


@S("c08_n3", "penguins")
def d21_penguins(F):
    """a line of penguins waddling down the road under the street lamps"""
    c = F.set("zoo_street", (1200, 860, 1.4))
    for k in range(6): penguin(c, lerp(700, 1500, F.p) - k * 140, YF + 40, 1.1, 1, F.t + k * .2)


@S("c08_n3", "lion")
def d22_lion(F):
    """the lion in the middle of the road, staring; Pickle freezes, ears flat"""
    c = F.set("zoo_street", (1200, 900, 1.5), (1200, 900, 1.6))
    lion(c, 900, YF + 40, 1.1, 1, F.t, look=(1, 0))
    pickle(c, 1500, YF + 40, .7, -1, F.t, look=(-1, 0))
    c = F.screen(); stamp(c, "VERY AWAKE", pop(F, "c08_n3", "awake"), "ffcc3a", 160)


# ================================================================ c08_leo6 nobody move
@S("c08_leo6")
def d23_nobody_move(F):
    """Leo whispers, hand out towards Pickle; the lion's tail flicks"""
    c = F.set("zoo_street", (1350, 820, 1.5))
    lion(c, 700, YF + 40, 1.0, 1, F.t)
    pickle(c, 1250, YF + 40, .65, -1, F.t, run=.8 if F.u > lt(F, "c08_leo6", "pickle!") else 0)
    leo(F, 1650, YF, dict(face=-1, expr="shock", la=(1.5, .2), mouth="small")); nora(F, 1850, YF, dict(face=-1, expr="shock"))


# ================================================================ c08_n4 chase → ice cream truck → fish sticks
@S("c08_n4")
def d24_chase(F):
    """the chain: Pickle runs, the lion runs after Pickle, Leo after the lion, Nora after Leo"""
    xl = lerp(400, 2000, F.p); c = F.set("zoo_street", (xl, 820, 1.2))
    d = F.u * 900
    pickle(c, xl + 500, YF + 40, .6, 1, F.t, run=1, dist=d)
    lion(c, xl + 100, YF + 40, .9, 1, F.t, run=1, dist=d)
    r, _ = leo_go(F, 400 - 350, 2000 - 350, 0, F.D, run=True, expr="shock")
    nora_go(F, 400 - 600, 2000 - 600, 0, F.D, run=True, expr="shock", ra=(2.0, 1.6))


@S("c08_n4", "ice")
def d25_truck(F):
    """everyone in an ice cream truck, doors shut; the lion rears up, face squashed on the serving window, tongue licking the glass;
    the kids pressed back against the far side"""
    c = F.set("zoo_street", (1200, 820, 1.5), (1210, 820, 1.58))
    icecream_truck(c, 1300, YF + 40, 1.0, 1, F.t)
    c.save(); c.new_path(); rrect(c, 1000, 830, 320, 160, 14); c.clip()
    r = F.ch(NORA, 1270, 1215, dict(face=-1, expr="shock", lean=.12))
    r = F.ch(LEO, 1190, 1225, dict(face=-1, expr="shock", lean=.12)); headphones(c, r, -1)
    pickle(c, 1290, 1000, .4, -1, F.t)
    c.restore()
    lk = .5 + .5 * math.sin(F.t * 7)
    c.save(); c.new_path(); rrect(c, 1000, 830, 320, 160, 14); c.clip()                     # wet lick marks on the glass
    for k in range(3): line(c, [(1050 + k * 14, 975), (1058 + k * 14, 880)], (1, 1, 1, .18), 16)
    c.restore()
    lion(c, 880, YF + 78, 1.0, 1, F.t, pose=dict(rot=-.15, front_a=.5))
    mx, my = 1100, 905
    c.new_path(); c.move_to(mx - 10, my + 4); c.curve_to(mx + 20, my - 10 - 30 * lk, mx + 46, my - 20 - 30 * lk, mx + 30, my + 24); c.close_path(); fill(c, C("e86a8a"))
    line(c, [(mx + 10, my - 4 - 16 * lk), (mx + 26, my + 10)], C("c84a6a"), 3)


@S("c08_n4", "nora")
def d26_fish(F):
    """Nora flings a box of frozen fish sticks out of the serving window; the lion (outside, in front of the truck) bounds after it;
    Leo stays inside next to her"""
    c = F.set("zoo_street", (1100, 820, 1.25))
    icecream_truck(c, 1450, YF + 40, .9, 1, F.t)
    q = ramp(F.u, .3, 1.3); th = q > 0
    c.save(); c.new_path(); rrect(c, 1180, 863, 288, 144, 12); c.clip()
    r = F.ch(LEO, 1400, 1265, dict(face=-1, expr="shock")); headphones(c, r, -1)
    rn = F.ch(NORA, 1280, 1260, dict(face=-1, expr="smug", ra=(2.3 - 1.0 * q, .3)))
    c.restore()
    if q < 1:
        bx = lerp(1195, 380, q); by = lerp(900, YF + 25, q) - 280 * math.sin(math.pi * q)
        fish_sticks(c, bx, by, 1.2, F.t * 6 * (q > 0))
    else: fish_sticks(c, 380, YF + 25, 1.2, .2)
    lx = lerp(860, 480, ramp(F.u, .9, F.D))
    lion(c, lx, YF + 85, 1.0, -1, F.t, run=ramp(F.u, .8, 1.2), dist=max(0, 860 - lx), look=(-1, 0))


# ================================================================ c08_n5 a very bad idea
@S("c08_n5")
def d27_look_fish(F):
    """close: under a street lamp Nora holds the box of fish sticks at her chest and looks down at it"""
    c = F.set("zoo_street", (1640, YF - 250, 2.4), (1640, YF - 260, 2.6))
    glow(c, 1700, YF - 330, 520, "ffd890", .4)
    r = nora(F, 1640, YF, dict(face=1, expr="raised", look=(.5, .9), ra_to=(1700, YF - 190), la_to=(1680, YF - 175)))
    hx, hy = r["hands"]["ra"]; fish_sticks(c, hx + 6, hy - 4, 1.1, -.08)


@S("c08_n5", "lion.")
def d28_look_lion(F):
    """the lion happily crunching fish sticks under a street lamp"""
    c = F.set("zoo_street", (500, 860, 2.0))
    lion(c, 520, YF + 40, 1.0, 1, F.t, pose=dict(rot=.05))
    fish_sticks(c, 720, YF + 30, 1.0)


@S("c08_n5", "tower")
def d29_look_tower(F):
    """the tower on the hill across the river, red lights blinking (same needle as everywhere)"""
    tower_view(F, 1.45, 1.6, 1100, 380)


@S("c08_n5", "smiles,")
def d30_smile(F):
    """Nora's slow evil-genius smile; Leo next to her looks worried"""
    c = F.set("zoo_street", (1300, YF - 250, 2.2), (1300, YF - 250, 2.4))
    nora(F, 1200, YF, dict(face=0, expr="smug")); leo(F, 1430, YF, dict(face=-1, expr="worried"))
    c = F.screen(); tag(c, 1250, 230, "VERY BAD IDEA", "ff6a4a", pop(F, "c08_n5", "bad"))


# ================================================================ c09_n1 the tower
@S("c09_n1")
def d31_tower(F):
    """the tower on the hilltop: four guards with orange earplugs at the door; Crane's black car outside"""
    c = F.set("hilltop", (1200, 700, 1.0), (1200, 710, 1.06))
    c.new_path(); c.move_to(980, 1000); c.line_to(1070, 430); c.line_to(1150, 430); c.line_to(1240, 1000); c.close_path(); fill(c, C("6a6e78"))
    c.new_path(); c.move_to(1110, 1000); c.line_to(1110, 430); c.line_to(1150, 430); c.line_to(1240, 1000); c.close_path(); fill(c, C("5a5e68"))
    c.new_path(); rrect(c, 1050, 418, 120, 24, 6); fill(c, C("7a7e88"))
    c.new_path(); c.move_to(1088, 420); c.line_to(1106, 268); c.line_to(1114, 268); c.line_to(1132, 420); c.close_path(); fill(c, C("6a6e78"))
    line(c, [(1110, 268), (1110, 245)], C("8a8e98"), 4)
    on = int(F.t * 2) % 2
    for y in (245, 410):
        c.new_path(); c.arc(1110, y, 9, 0, 7); fill(c, C("ff3a3a") if on else C("6a2a2a"))
        if on: glow(c, 1110, y, 60, "ff3a3a", .8)
    c.rectangle(1060, 860, 100, 160); fill(c, C("ffd890"))
    for k, x in enumerate((800, 900, 1320, 1420)): crane_man(F, MEN[k % 2], x, YF - 80, dict(face=1 if x < 1100 else -1, expr="bored"), 300)
    from props import car
    car(c, 1800, YF - 60, 1.0, -1, "1a1a20", F.t)


# ================================================================ c09_n2 fish-stick trail, the lion, guards flee
@S("c09_n2")
def d32_trail(F):
    """three guards (orange earplugs in their ears) look down: a trail of fish sticks leads right to their shoes"""
    c = F.set("hilltop", (980, 890, 1.45), (1000, 900, 1.55))
    for k in range(10): fish_stick(c, 220 + k * 72, YF - 70 + 5 * math.sin(k), 1.3, .3 * k)
    for k, (x, ch) in enumerate(((1000, MAN1), (1190, MAN2), (1370, MAN1))):
        crane_man(F, ch, x, YF - 80 + k * 6, dict(face=-1, expr="raised", look=(-.5, 1), tilt=-.15 + .03 * math.sin(F.t * 2 + k)), 330 - k * 6)


@S("c09_n2", "lion,")
def d33_lion_arrives(F):
    """at the other end of the trail: the lion steps out of the dark, licking its lips"""
    c = F.set("hilltop", (800, 900, 1.6))
    lion(c, lerp(300, 650, F.p), YF - 70, 1.0, 1, F.t, run=.3, dist=F.u * 200)
    for k in range(4): fish_stick(c, 800 + k * 80, YF - 70, 1.3, .3 * k)
    c = F.screen(); big_word(c, 520, 170, "A LION.", "ffcc3a", fade_in(F.u, .2), 100)


@S("c09_n2", "scream")
def d34_guards_flee(F):
    """the four guards scream and sprint down the hill; the lion trots after the snacks"""
    c = F.set("hilltop", (1200, 800, 1.15))
    for k in range(4): any_go(F, MEN[k % 2], 900 + k * 120, 2600 + k * 120, .1 * k, F.D, run=True, y=YF - 80, h=300, plugs=True, expr="shock", la=WAVE, ra=WAVE)
    lion(c, lerp(500, 1900, ramp(F.u, .5, F.D)), YF - 80, .8, 1, F.t, run=1, dist=F.u * 700)
    leo(F, 300, YF - 80, dict(face=1, expr="happy"), 290); nora(F, 180, YF - 80, dict(face=1, expr="smug"), 280)


# ================================================================ c09_n3 the control room — Crane
@S("c09_n3")
def d35_room(F):
    """the control room: one huge wall screen reads BROADCASTING (small ones either side); the kids sneak in"""
    c = F.set("control_room", (1150, 760, 1.2), (1150, 760, 1.3))
    for x in (360, 1740): grey_screen(c, x, 380, 300, 200, F.t + x, "BROADCASTING")
    c.new_path(); rrect(c, 690, 290, 1020, 380, 16); fill(c, C("0e121c"))
    grey_screen(c, 710, 310, 980, 340, F.t, "")
    font(c, 108); wd = tw(c, "BROADCASTING"); text(c, "BROADCASTING", 1200 - wd / 2, 470, (1, 1, 1))
    c.new_path(); c.arc(760, 345, 14, 0, 7); fill(c, C("ff3a3a") if int(F.t * 2) % 2 else C("6a2a2a"))
    leo_go(F, 680, 940, 0, F.D, expr="worried"); nora_go(F, 510, 770, 0, F.D, expr="determined")


@S("c09_n3", "standing")
def d36_crane_turns(F):
    """Victor Crane, at the main desk, turns slowly to face them"""
    c = F.set("control_room", (1450, YF - 280, 2.0), (1450, YF - 280, 2.2))
    crane_man(F, CRANE, 1450, YF, dict(face=-1 if F.u > .6 else 1, expr="smug"))


# ================================================================ c09_crane3 too late
@S("c09_crane3")
def d37_too_late(F):
    """Crane strolls toward Leo, smiling, hands behind his back"""
    c = F.set("control_room", (1200, YF - 250, 1.7))
    any_go(F, CRANE, 1600, 1350, 0, F.D * .6, plugs=True, expr="smug", la=(.4, -1.6), ra=(.4, -1.6))
    leo(F, 900, YF, dict(face=1, expr="worried")); nora(F, 740, YF, dict(face=1, expr="angry"))


@S("c09_crane3", "headphones,")
def d38_two_pct(F):
    """HUD: battery 2%, flashing red over Leo's frightened face"""
    c = F.set("control_room", (900, YF - 300, 2.6))
    leo(F, 900, YF, dict(face=0, expr="shock"))
    c = F.screen(); battery(c, 690, 110, 2, 1.3, .4 + .6 * (int(F.t * 4) % 2))


# ================================================================ c09_n4 the earplugs
@S("c09_n4")
def d39_beep(F):
    """close on the headphones: BEEP — red light"""
    c = F.set("control_room", (900, YF - 320, 3.2))
    r = leo(F, 900, YF, dict(face=0, expr="worried"))
    glow(c, r["head"][0] + r["R"] * 1.0, r["head"][1], 60, "ff3a3a", .9 * (int(F.t * 4) % 2))
    c = F.screen(); big_word(c, W / 2, 240, "BEEP", "ff4a3a", .4 + .6 * (int(F.t * 4) % 2), 90)


@S("c09_n4", "understand")
def d40_realise(F):
    """Leo's eyes narrow at Crane's ears; zoom insert on the two orange plugs"""
    c = F.set("control_room", (1350, YF - 330, 3.0), (1350, YF - 330, 3.4))
    crane_man(F, CRANE, 1350, YF, dict(face=0, expr="smug"))
    c = F.screen(); tag(c, 1250, 260, "HIS ONLY PROTECTION", ORANGE, pop(F, "c09_n4", "orange"))


# ================================================================ c09_n5 pull the plug
@S("c09_n5")
def d41_charge(F):
    """Leo runs straight at Crane"""
    c = F.set("control_room", (1200, YF - 230, 1.6))
    leo_go(F, 700, 1180, 0, F.D, run=True, expr="angry")
    crane_man(F, CRANE, 1400, YF, dict(face=-1, expr="shock"))


@S("c09_n5", "grabs")
def d42_grab(F):
    """Crane grabs Leo's arm; Leo stretches up with the other hand"""
    c = F.set("control_room", (1300, YF - 290, 2.3))
    gc = geo(CRANE, 1420, YF, dict(face=0)); ear = (gc["head"][0] - gc["R"] * .98, gc["head"][1] + gc["R"] * .1)
    q = ramp(F.u, 0, F.D * .5); xl = ear[0] - 62; bob = -lerp(0, 28, q)                  # on tiptoe, hand climbs to Crane's ear
    pL = dict(face=1, expr="determined", bob=bob, lean=.08, la=(.9, .4), ra_to=(lerp(xl + 60, ear[0], q), lerp(YF - 200, ear[1], q)))
    gl = geo(LEO, xl, YF, pL); wr = gl["hands"]["la"]
    crane_man(F, CRANE, 1420, YF, dict(face=0, expr="angry", look=(-.6, .3), la_to=wr))
    leo2(F, xl, YF, pL)
    c.new_path(); c.arc(wr[0], wr[1], 16, 0, 7); fill(c, C("1a1a1a"))                   # Crane's fist round Leo's wrist


@S("c09_n5", "pull")
def d43_pluck(F):
    """POP — the orange plug comes out of Crane's ear in Leo's fingers"""
    c = F.set("control_room", (1400, YF - 330, 3.2))
    q = ramp(F.u, .1, .5)
    r = F.ch(CRANE, 1420, YF, dict(face=-1, expr="shock"))
    hx, hy = r["head"]; R = r["R"]
    if q < 1: earplug(c, r, -1)
    c.new_path(); ell(c, hx + R * .4 + 80 * q, hy + R * .1 - 60 * q, R * .16, R * .2); fill(c, C(ORANGE))
    c = F.screen(); big_word(c, W / 2, 230, "POP!", ORANGE, fade_in(F.u, .4), 110)


@S("c09_n5", "roll")
def d44_eyes_roll(F):
    """Crane's eyes roll back, he sways"""
    c = F.set("control_room", (1420, YF - 330, 3.0))
    q = ramp(F.u, 0, 1.0)
    F.ch(CRANE, 1420, YF, dict(face=0, expr="tired", blink=1 if q > .6 else 0, look=(0, -1), tilt=.3 * q))
    hum_waves(c, 1700, 500, F.t, .7, 1.5)


@S("c09_n5", "victor")
def d45_face_desk(F):
    """THUD — Crane, sitting on his chair, slumps forward: head and both arms land on the top of his control desk (desk on legs)"""
    c = F.set("control_room", (1330, 860, 1.6))
    h = CRANE.h; x = 1150; q = ramp(F.u, 0, .45); ln = lerp(.35, 1.02, q * q)
    top = YF - .36 * h                                                       # desk top surface
    dx0, dx1 = x + 95, x + 640
    for lx in (dx0 + 20, dx1 - 40): c.rectangle(lx, top + 20, 22, YF - top - 20); fill(c, C("2a2e38"))
    c.new_path(); rrect(c, dx0 + 40, top + 20, dx1 - dx0 - 80, 90, 6); fill(c, C("30343e"))
    c.new_path(); rrect(c, dx0, top, dx1 - dx0, 26, 8); fill(c, C("4a4e5a"))
    for k in range(6): c.new_path(); c.arc(dx0 + 360 + k * 44, top - 4, 9, math.pi, 0); fill(c, C(["e84a3a", "4ae88a", "ffcc3a"][k % 3]))
    hip = (x, YF + .17 * h - .37 * h)
    def loc(pt): return _rotp(pt, hip, -ln)
    p = dict(face=1, sit=1, blink=1, expr="tired", lean=ln, tilt=.25 * q,
             la_to=loc((x + 410, top - 6)), ra_to=loc((x + 380, top - 4)))
    r = sit_side(F, CRANE, x, YF, 1, h, p)
    hw = head_world(r, p)
    if F.u > .45: zz(c, hw[0] + 30, hw[1] - 80, F.t, 1.1)
    shake(F, 8, .4, .7)


# ================================================================ c09_n6 1% → 0%
@S("c09_n6")
def d46_zero(F):
    """HUD drops 1% → 0%; the headphone light dies"""
    c = F.set("control_room", (1100, YF - 300, 2.4))
    leo(F, 1100, YF, dict(face=0, expr="shock", la=(2.4, 1.8), ra=(2.4, 1.8)))
    c = F.screen(); battery(c, 690, 110, 0 if F.u > lt(F, "c09_n6", "zero.") else 1, 1.3, .5 + .5 * (int(F.t * 4) % 2))


@S("c09_n6", "hum")
def d47_rush(F):
    """the hum rushes in: grey rings flood the frame, the image blurs dark"""
    c = F.set("control_room", (1100, YF - 300, 2.4))
    q = ramp(F.u, 0, F.D)
    leo(F, 1100, YF, dict(face=0, expr="tired", blink=1 if q > .6 else 0, tilt=.3 * q))
    for k in range(3): hum_waves(c, 1100, YF - 300, F.t + k * .3, .9, 3)
    F.post.append(lambda c_: (c_.rectangle(0, 0, W, H), c_.set_source_rgba(0, 0, 0, .5 * q), c_.fill()))


# ================================================================ c09_leo7 the red cable
@S("c09_leo7")
def d48_point(F):
    """Leo on his knees, pointing at a cabinet with a fat red cable, eyes closing"""
    c = F.set("control_room", (1600, YF - 220, 1.4))
    red_cable(c, [(1900, 700), (1950, 900), (2100, YF)])
    c.new_path(); rrect(c, 1750, 520, 300, 560, 12); fill(c, C("3a3e48"))
    leo(F, 1100, YF, dict(face=1, kneel=1, expr="tired", blink=int(F.t * 2) % 2, ra=(1.6, .1)))
    nora(F, 850, YF, dict(face=1, expr="shock"))


# ================================================================ c09_n7 asleep, hand still pointing
@S("c09_n7")
def d49_asleep(F):
    """Leo asleep face-down on the floor, headphones on, one arm still stretched out pointing at the red-cable cabinet;
    Nora kneels behind him shaking his shoulder; Pickle licks his face"""
    c = F.set("control_room", (1320, YF - 130, 1.75), (1340, YF - 130, 1.85))
    red_cable(c, [(1900, 700), (1950, 900), (2100, YF)])
    c.new_path(); rrect(c, 1750, 520, 300, 560, 12); fill(c, C("3a3e48"))
    sh = 4 * math.sin(F.t * 13) * (int(F.t * 1.2) % 2)
    nora(F, 1140, YF - 30, dict(face=1, kneel=1, expr="worried", ra_to=(1255 + sh, YF - 70)), 330)
    pickle(c, 1580, YF - 20, .55, -1, F.t, look=(-1, .8))
    xf, y = 1010 + sh, YF - 26
    p = dict(face=1, rot=(math.pi / 2, (xf, y)), blink=1, expr="tired", noshadow=1, ra=(math.pi + .7, 0.), la=(.25, .15), ll=(.05, .1), rl=(-.05, .05))
    c.save(); c.translate(1180, YF - 2); c.scale(1, .12); c.new_path(); c.arc(0, 0, 320, 0, 7); c.restore(); fill(c, (0, 0, 0), .3)
    r = F.ch(LEO, xf, y, p)
    hx_, hy_ = _rotp(r["hands"]["ra"], (xf, y), math.pi / 2)                  # index finger pointing on toward the cabinet
    line(c, [(hx_, hy_), (hx_ + 26, hy_ - 20)], INK, 9)
    hw = head_world(r, p); R = r["R"]; X, Y = hw                               # face-down head seen from the side: back of head + hair,
    c.new_path(); c.arc(X, Y, R * 1.02, 0, 7); fill(c, INK)                    # band over the crown, cup over the ear
    c.save(); c.new_path(); c.arc(X, Y, R * 1.02, 0, 7); c.clip(); c.new_path(); c.arc(X + R * .55, Y - R * .55, R * 1.05, 0, 7); fill(c, C("8a5a2a")); c.restore()
    c.new_path(); c.arc(X, Y, R * 1.1, math.pi * 1.3, math.pi * 2.05); c.set_source_rgb(*C("d8d8de")); c.set_line_width(R * .16); c.stroke()
    c.new_path(); ell(c, X - R * .05, Y + R * .05, R * .36, R * .42); fill(c, C("f4f4f6")); c.new_path(); ell(c, X - R * .05, Y + R * .05, R * .2, R * .26); fill(c, C("c8ccd4")); zz(c, hw[0] - 120, hw[1] - 50, F.t, .9)


