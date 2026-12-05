"""reaction cast + sharp story props. Characters: MAX (rlib), OMAR, TYLER, LENA, MOM (rlib), COACH, REYES, NEWS, OLDMAN, GIRL, OPERATOR.
Detailed props only where the story looks at them: school bus, frozen rain, lightning + sign, plate/fork/egg/pan, fly, dodgeballs,
pitching machine, flower pot, stroller, reaction light board, racing sim, Sky Loop coaster (track, bolt, train), emergency stop, ladder, fire truck."""
from rlib import *
from props import car

OMAR = Ch("OMAR", 352, "2a9a6a", "1e7a52", "3a3a44", "f2f2f2", "short", "1e1410", kind="boy", extra={"hoodie": 1, "glasses": 1})
TYLER = Ch("TYLER", 395, "c8302a", "f2efe6", "2c3550", "f4f4f4", "quiff", "a8682a", kind="boy", extra={"jacket": 1})
LENA = Ch("LENA", 342, "9b5bd4", "7a3fb0", "2b2440", "f07aa8", "pony", "5a2e1a", kind="girl", extra={"skirt": "4a3a7a", "clip": "ffd34a"})
COACH = Ch("COACH", 400, "1e3a7a", "16305e", "3a3e4e", "f2f2f2", "short", "2a1e18", kind="man", extra={"cap": "1e3a7a"})
REYES = Ch("REYES", 392, "eef2f4", "d8dee4", "3a3e4e", "2a2a2e", "short", "8a8a90", kind="man", extra={"glasses": 1, "cardigan": 1})
NEWS = Ch("NEWS", 380, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
OLDMAN = Ch("OLDMAN", 372, "8a7a6a", "6a5a4a", "3a3a44", "3a2a20", "bald", "d8d8d8", kind="man", extra={"glasses": 1, "cardigan": 1})
GIRL = Ch("GIRL", 215, "f2c94c", "d8a838", "5a7ad0", "e85a7a", "pigtails", "5a2e1a", sleeves="long", kind="girl", headk=1.32)
OPERATOR = Ch("OPERATOR", 385, "c83a4a", "a82a3a", "2a2a34", "2a2a2e", "short", "3a2416", kind="man", extra={"cap": "c83a4a"})


# ------------------------------------------------------------------ c01 school bus (side view; wheels on y)
def school_bus(c, x, y, s=1., f=1, t=0., v=0., tilt=0., kids=True, lights=0.):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(f * s, s); Y = C("f2b928"); D = mix(Y, (0, 0, 0), .25)
    c.new_path(); rrect(c, -460, -330, 900, 270, 34); fill(c, Y)                      # body
    c.new_path(); c.move_to(440, -200); c.line_to(560, -190); c.curve_to(585, -186, 590, -160, 590, -140); c.line_to(590, -70); c.line_to(440, -60); c.close_path(); fill(c, Y)  # hood
    c.rectangle(-460, -132, 1050, 20); fill(c, C("1a1a1e")); c.rectangle(-460, -100, 1050, 10); fill(c, C("1a1a1e"))
    for k in range(7):                                                                 # windows with kids
        wx = -430 + k * 116; c.new_path(); rrect(c, wx, -300, 96, 92, 10); fill(c, C("c8dce8"))
        if kids and k % 2 == 0:
            c.save(); c.new_path(); rrect(c, wx, -300, 96, 92, 10); c.clip(); c.new_path(); c.arc(wx + 48, -228, 30, 0, 7); fill(c, INK)
            for ex in (-10, 10): c.new_path(); ell(c, wx + 48 + ex, -236, 7, 9); fill(c, (1, 1, 1))
            c.restore()
    c.new_path(); rrect(c, 380, -300, 50, 230, 8); fill(c, C("c8dce8")); line(c, [(405, -300), (405, -70)], D, 4)   # door
    c.new_path(); c.move_to(450, -310); c.line_to(540, -200); c.line_to(450, -200); c.close_path(); fill(c, C("c8dce8"))  # windscreen
    font(c, 54); c.save(); text(c, "SCHOOL BUS", -330, -150, C("1a1a1e")); c.restore()
    c.new_path(); c.arc(-440, -300, 14, 0, 7); fill(c, C("e84a3a")); c.new_path(); c.arc(570, -110, 16, 0, 7); fill(c, C("fff4c0"))
    if lights: glow(c, 600, -110, 120, "fff4c0", .5 * lights)
    c.new_path(); rrect(c, 580, -80, 30, 26, 6); fill(c, C("b8bcc4"))
    for wx in (-300, 400):                                                             # wheel arches + wheels
        c.new_path(); c.arc(wx, -50, 74, math.pi, 0); fill(c, C("1a1a1e"))
        c.new_path(); c.arc(wx, -40, 60, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -40, 30, 0, 7); fill(c, C("c8ccd4"))
        a = t * v / 60
        for k in range(5): line(c, [(wx, -40), (wx + math.cos(a + k * 1.256) * 28, -40 + math.sin(a + k * 1.256) * 28)], C("6a6a70"), 4)
        c.new_path(); c.arc(wx, -40, 8, 0, 7); fill(c, C("6a6a70"))
    c.restore()


# ------------------------------------------------------------------ rain: falling streaks → frozen glass beads (slow = 0 normal … 1 frozen)
def rain_slow(c, t, slow=0., n=240, seed=3, a=.55, cam_shift=(0, 0)):
    r = random.Random(seed)
    for k in range(n):
        bx, by, sp = r.uniform(0, W), r.uniform(0, H), r.uniform(.8, 1.2)
        tt = t * (1 - .985 * slow)
        x = (bx + tt * 200 + cam_shift[0]) % W; y = (by + tt * 1500 * sp + cam_shift[1]) % H
        L_ = 40 * (1 - slow) + 6
        if slow < .6: line(c, [(x, y), (x - 10 * (1 - slow), y + L_)], (.8, .86, 1, a), 2)
        else:
            rr = 4 + 3 * r.random(); c.new_path(); c.arc(x, y, rr, 0, 7); c.set_source_rgba(.85, .92, 1, a * .9); c.fill()
            c.new_path(); c.arc(x - rr * .35, y - rr * .35, rr * .35, 0, 7); c.set_source_rgba(1, 1, 1, a); c.fill()


def time_tint(c, a=1.):
    """'slow world' look: cool blue tint + soft ring"""
    if a <= 0: return
    c.rectangle(0, 0, W, H); c.set_source_rgba(.25, .45, .85, .12 * a); c.fill()
    g = cairo.RadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, H * .85); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .1, .25, .6, .4 * a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()


def speed_meter(c, x, y, val, label="REACTION", unit="x", col="8af0ff", a=1.):
    """round gauge (1x … 100x)"""
    if a <= 0: return
    c.push_group(); c.new_path(); c.arc(x, y, 110, 0, 7); c.set_source_rgba(.05, .07, .15, .85); c.fill()
    c.new_path(); c.arc(x, y, 92, math.pi * .75, math.pi * 2.25); c.set_source_rgba(1, 1, 1, .15); c.set_line_width(14); c.stroke()
    q = clamp(math.log10(max(val, 1)) / 2); c.new_path(); c.arc(x, y, 92, math.pi * .75, math.pi * (.75 + 1.5 * q)); c.set_source_rgb(*C(col)); c.set_line_width(14); c.stroke()
    font(c, 50); s_ = f"{val:.0f}{unit}"; text(c, s_, x - tw(c, s_) / 2, y + 16, C(col)); font(c, 20); text(c, label, x - tw(c, label) / 2, y + 60, (.85, .88, .95))
    c.pop_group_to_source(); c.paint_with_alpha(a)


# ------------------------------------------------------------------ c03 bus stop sign + lightning
def stop_sign(c, x, yf, s=1., glow_a=0.):
    """metal bus-stop sign on a pole; the pole top is at (x, yf - 420 s); returns grip point at chest height"""
    line(c, [(x, yf), (x, yf - 420 * s)], C("8a929e"), 12 * s); line(c, [(x - 3 * s, yf), (x - 3 * s, yf - 420 * s)], (1, 1, 1, .3), 3 * s)
    c.new_path(); rrect(c, x - 70 * s, yf - 560 * s, 140 * s, 150 * s, 14 * s); fill(c, C("2a6ad8"))
    c.new_path(); rrect(c, x - 60 * s, yf - 550 * s, 120 * s, 130 * s, 10 * s); c.set_source_rgb(1, 1, 1); c.set_line_width(4 * s); c.stroke()
    font(c, 70 * s); text(c, "B", x - tw(c, "B") / 2, yf - 460 * s, (1, 1, 1)); font(c, 22 * s); text(c, "BUS STOP", x - tw(c, "BUS STOP") / 2, yf - 430 * s, (1, 1, 1))
    if glow_a > 0: glow(c, x, yf - 420 * s, 400 * s, "dff0ff", glow_a); line(c, [(x, yf), (x, yf - 420 * s)], (1, 1, 1, glow_a), 18 * s)
    return (x, yf - 250 * s)


def lightning(c, x0, y0, x1, y1, seed=1, a=1., w=10):
    if a <= 0: return
    r = random.Random(seed); pts = [(x0, y0)]; n = 12
    for k in range(1, n):
        q = k / n; pts.append((lerp(x0, x1, q) + r.uniform(-70, 70), lerp(y0, y1, q)))
    pts.append((x1, y1))
    for wd, col in ((w * 4, (.6, .8, 1, .25 * a)), (w * 1.6, (.85, .93, 1, .7 * a)), (w * .6, (1, 1, 1, a))): line(c, pts, col, wd)
    for k in (3, 6, 9):                                                    # branches
        bx, by = pts[k]; q = [(bx, by)]
        for j in range(4): q.append((q[-1][0] + r.uniform(20, 70) * (1 if k % 2 else -1), q[-1][1] + r.uniform(30, 60)))
        line(c, q, (.85, .93, 1, .6 * a), w * .5)


def lichtenberg(c, hx, hy, s=1., a=1.):
    """tree-branch pattern on the back of the hand"""
    r = random.Random(4)
    def br(x, y, ang, L_, d):
        if d == 0 or L_ < 3: return
        x2, y2 = x + math.cos(ang) * L_, y + math.sin(ang) * L_; line(c, [(x, y), (x2, y2)], (1, .55, .45, .85 * a), max(1, d * .9) * s)
        br(x2, y2, ang + r.uniform(-.6, -.2), L_ * .7, d - 1); br(x2, y2, ang + r.uniform(.2, .6), L_ * .7, d - 1)
    br(hx, hy, -math.pi / 2, 26 * s, 5)


# ------------------------------------------------------------------ c04 kitchen things + fly
def plate(c, x, y, ang=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.new_path(); ell(c, 0, 0, 62, 14); fill(c, C("f4f4f6")); c.new_path(); ell(c, 0, -2, 42, 8); fill(c, C("dcdce4")); c.new_path(); ell(c, 0, 0, 62, 14); c.set_source_rgb(*C("3a6ad8")); c.set_line_width(3); c.stroke(); c.restore()


def fork(c, x, y, ang=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); line(c, [(0, 0), (0, 70)], C("c8ccd4"), 6)
    for k in (-8, -3, 3, 8): line(c, [(k, 0), (k, -22)], C("c8ccd4"), 3)
    line(c, [(-9, 0), (9, 0)], C("c8ccd4"), 5); c.restore()


def egg(c, x, y, ang=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-34, 0); c.curve_to(-40, -26, -10, -30, 0, -22); c.curve_to(14, -32, 42, -20, 34, 4); c.curve_to(26, 22, -26, 22, -34, 0); fill(c, C("fbfbf4"))
    c.new_path(); c.arc(2, -2, 14, 0, 7); fill(c, C("f6b42a")); c.new_path(); c.arc(-2, -6, 4, 0, 7); fill(c, (1, 1, 1, .7)); c.restore()


def pan(c, x, y, ang=0., s=1.):
    """frying pan; (x, y) = handle grip"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); line(c, [(0, 0), (90, 0)], C("2a2a30"), 12)
    c.new_path(); ell(c, 160, 0, 74, 18); fill(c, C("2a2a30")); c.new_path(); ell(c, 160, -4, 62, 12); fill(c, C("4a4a52")); c.restore()


def fly(c, x, y, t, slow=0., s=1.):
    ph = t * (60 * (1 - .95 * slow)); w_ = .5 + .5 * math.sin(ph)
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1): c.new_path(); ell(c, sd * 10, -10 - 10 * w_, 14, 7, sd * (.6 + .6 * w_)); c.set_source_rgba(.85, .92, 1, .65); c.fill()
    c.new_path(); ell(c, 0, 0, 14, 9); fill(c, C("1a1a20")); c.new_path(); c.arc(12, -2, 7, 0, 7); fill(c, C("2a1a1a"))
    c.new_path(); c.arc(14, -4, 3, 0, 7); fill(c, C("c83a3a")); c.restore()


def cracked_phone(c, x, y, s=1., ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.new_path(); rrect(c, -60, -110, 120, 220, 16); fill(c, C("15151a"))
    c.rectangle(-50, -98, 100, 196); fill(c, C("3a5a8a"))
    c.save(); c.rectangle(-50, -98, 100, 196); c.clip()                                  # owner: cracks went outside the phone
    r = random.Random(2); cx, cy = 18, -40
    for k in range(9):
        a = k * .7 + r.uniform(-.2, .2); L_ = r.uniform(60, 140); line(c, [(cx, cy), (cx + math.cos(a) * L_, cy + math.sin(a) * L_)], (1, 1, 1, .85), 2)
    for rr in (18, 40): c.new_path(); c.arc(cx, cy, rr, 0, 7); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(1.5); c.stroke()
    c.restore(); c.restore()


# ------------------------------------------------------------------ c05 dodgeball
def dodgeball(c, x, y, r=34, spin=0., col="d83a3a", blur=0., vx=0., vy=0.):
    if blur > 0:
        for k in range(1, 5): c.new_path(); c.arc(x - vx * k * .03 * blur, y - vy * k * .03 * blur, r, 0, 7); c.set_source_rgba(*C(col), .18 / k); c.fill()
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C(col))
    c.new_path(); c.arc(x, y, r, 0, 7); c.clip_preserve() if False else None
    line(c, [(x - r * .9, y + math.sin(spin) * r * .3), (x + r * .9, y - math.sin(spin) * r * .3)], mix(C(col), (0, 0, 0), .3), 3)
    c.new_path(); c.arc(x - r * .35, y - r * .4, r * .25, 0, 7); c.set_source_rgba(1, 1, 1, .35); c.fill()


# ------------------------------------------------------------------ c06 game screen, pitching machine, baseball, bat, sandwiches
def game_tv(c, x, y, w=520, h=300, t=0., boss=1., hits=0, win=False):
    c.new_path(); rrect(c, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 10); fill(c, C("101014"))
    g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgb(0, *C("3a1a5a")); g.add_color_stop_rgb(1, *C("1a1a3a")); c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source(g); c.fill()
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    if not win:
        bx = x + w * .22 + 20 * math.sin(t * 2); c.new_path(); ell(c, bx, y - 10, 70, 80); fill(c, C("c83a5a"))      # boss
        for sd in (-1, 1): c.new_path(); c.arc(bx + sd * 22, y - 30, 12, 0, 7); fill(c, C("ffe84a"))
        hx = x - w * .28; c.new_path(); c.arc(hx, y + 40, 22, 0, 7); fill(c, C("4ac8ff"))                           # hero
        for k in range(4):
            px = hx + ((t * 500 + k * 120) % (bx - hx)); c.new_path(); c.arc(px, y + 30 - k * 6, 6, 0, 7); fill(c, C("c6ff4a"))
        c.rectangle(x - w / 2 + 20, y - h / 2 + 16, (w - 40) * boss, 14); fill(c, C("e84a4a")); font(c, 16); text(c, "BOSS", x - w / 2 + 22, y - h / 2 + 48, (1, 1, 1))
        font(c, 18); text(c, f"HITS TAKEN: {hits}", x + w / 2 - 170, y - h / 2 + 48, C("c6ff4a"))
    else:
        font(c, 60); text(c, "YOU WIN!", x - tw(c, "YOU WIN!") / 2, y + 10, C("ffd24a")); font(c, 24); text(c, "NO DAMAGE  -  12:04", x - tw(c, "NO DAMAGE  -  12:04") / 2, y + 60, (1, 1, 1))
    c.restore()


def controller(c, hand_mid, s=1.):
    x, y = hand_mid; c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-60, -10); c.curve_to(-70, 30, -40, 40, -30, 20); c.line_to(30, 20); c.curve_to(40, 40, 70, 30, 60, -10); c.curve_to(50, -26, -50, -26, -60, -10); fill(c, C("2a2a34"))
    for k, col in enumerate(("e84a4a", "4ac860", "3a8af0", "e8c040")): c.new_path(); c.arc(30 + (k % 2) * 14, -8 + (k // 2) * 12, 5, 0, 7); fill(c, C(col))
    line(c, [(-40, -4), (-24, -4)], C("8a8a94"), 4); line(c, [(-32, -12), (-32, 4)], C("8a8a94"), 4); c.restore()


def pitch_machine(c, x, yf, s=1., t=0., fire=0.):
    """pitching machine on a tripod, two spinning wheels; ball exits at (x - 90 s, yf - 330 s)"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    for a in (-.35, 0, .35): line(c, [(0, -200), (math.sin(a) * 160, 0)], C("3a3e48"), 10)
    c.new_path(); rrect(c, -60, -260, 120, 70, 12); fill(c, C("2a6ad8"))
    for wy in (-340, -280):
        c.new_path(); c.arc(-10, wy + 0, 44, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(-10, wy, 18, 0, 7); fill(c, C("c8ccd4"))
        for k in range(3): a = t * 30 + k * 2.09; line(c, [(-10, wy), (-10 + math.cos(a) * 40, wy + math.sin(a) * 40)], C("6a6a70"), 4)
    line(c, [(-10, -310), (110, -400)], C("c8ccd4"), 16)                                 # feed chute
    c.new_path(); c.arc(120, -410, 20, 0, 7); fill(c, C("f4f4ee"))
    font(c, 20); text(c, "160", -38, -218, (1, 1, 1))
    if fire > 0: glow(c, -90, -330, 80, "ffffff", .5 * fire)
    c.restore()


def baseball(c, x, y, r=16, spin=0., trail=0., vx=-1):
    if trail > 0:
        for k in range(1, 7): c.new_path(); c.arc(x - vx * k * r * .9 * trail, y, r * (1 - k * .08), 0, 7); c.set_source_rgba(1, 1, 1, .12 * trail); c.fill()
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("f8f6ee"))
    for sd in (-1, 1): c.new_path(); c.arc(x + sd * r * 1.25, y, r * .9, math.pi - .8 if sd > 0 else -.8, math.pi + .8 if sd > 0 else .8); c.set_source_rgb(*C("d83a3a")); c.set_line_width(2); c.stroke()


def bat(c, hand, ang, s=1.):
    """baseball bat held at hand, pointing along ang (radians, 0 = +x)"""
    x, y = hand; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-10, -5); c.line_to(150, -14); c.curve_to(175, -14, 175, 14, 150, 14); c.line_to(-10, 5); c.close_path(); fill(c, C("c89a5a"))
    c.new_path(); c.arc(-14, 0, 8, 0, 7); fill(c, C("8a6a3a")); c.restore()


def sandwiches(c, x, y, n=5, s=1.):
    for k in range(n):
        sx = x + (k % 3) * 70 * s; sy = y - (k // 3) * 36 * s
        c.new_path(); c.move_to(sx - 30 * s, sy); c.line_to(sx + 30 * s, sy); c.line_to(sx, sy - 34 * s); c.close_path(); fill(c, C("e8c890"))
        line(c, [(sx - 22 * s, sy - 6 * s), (sx + 22 * s, sy - 6 * s)], C("6ab04a"), 4 * s); line(c, [(sx - 18 * s, sy - 11 * s), (sx + 18 * s, sy - 11 * s)], C("d85a4a"), 4 * s)


# ------------------------------------------------------------------ c07 flower pot, stroller
def flower_pot(c, x, y, s=1., ang=0., broken=0.):
    if broken > 0:                                                         # shards + soil splash on the ground at y
        r = random.Random(5)
        c.new_path(); ell(c, x, y, 90 * s, 14 * s); fill(c, C("5a3a24"))
        for k in range(8):
            a = r.uniform(math.pi, 2 * math.pi); d = 30 + 90 * broken * r.random()
            px, py = x + math.cos(a) * d * 1.4 * s, y - 6 + math.sin(a) * d * .3 * s; c.new_path(); c.move_to(px, py); c.line_to(px + 22 * s, py - 6 * s); c.line_to(px + 12 * s, py + 10 * s); c.close_path(); fill(c, C("c8704a"))
        for k in range(3): flower_head(c, x - 40 * s + k * 40 * s, y - 8 * s, s * .8, ["e84a6a", "f0c040", "e86ab0"][k])
        return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for k, col in enumerate(("e84a6a", "f0c040", "e86ab0")):
        line(c, [(-20 + k * 20, -60), (-30 + k * 30, -120)], C("4a8a4a"), 5); flower_head(c, -30 + k * 30, -124, .9, col)
    c.new_path(); c.move_to(-50, -64); c.line_to(50, -64); c.line_to(38, 10); c.line_to(-38, 10); c.close_path(); fill(c, C("c8704a"))
    c.rectangle(-56, -72, 112, 16); fill(c, C("b0603a")); c.restore()


def flower_head(c, x, y, s, col):
    for k in range(6): a = k * 1.047; c.new_path(); c.arc(x + math.cos(a) * 11 * s, y + math.sin(a) * 11 * s, 9 * s, 0, 7); fill(c, C(col))
    c.new_path(); c.arc(x, y, 7 * s, 0, 7); fill(c, C("f8e070"))


def stroller(c, x, y, s=1., f=1, t=0., v=0., baby=True, happy=False):
    """detailed pram (owner 2026-12-05: 'not detailed'): spoked wheels with tyres + hubs, chassis frame, suspension springs,
    deep bassinet with stitching and trim, folding hood with ribs, padded handle with foam grip, blanket, shopping basket, brake pedal.
    Wheels on y; returns the handle grip (world)."""
    c.save(); c.translate(x, y); c.scale(f * s, s)
    FR, BODY, DARK, TRIM = C("3a3e48"), C("3a8ad0"), C("2a6ab0"), C("f0f2f6")
    a = t * v / 26
    def wheel(wx, r):
        c.new_path(); c.arc(wx, -r, r, 0, 7); fill(c, C("1e1e24")); c.new_path(); c.arc(wx, -r, r * .78, 0, 7); fill(c, C("c8ccd4"))
        for k in range(12): ang = a + k * math.pi / 6; line(c, [(wx, -r), (wx + math.cos(ang) * r * .76, -r + math.sin(ang) * r * .76)], C("8a8e98"), 1.6)
        c.new_path(); c.arc(wx, -r, r * .2, 0, 7); fill(c, C("5a5e68")); c.new_path(); c.arc(wx, -r, r * .08, 0, 7); fill(c, C("d8dce4"))
    wheel(-62, 30); wheel(70, 24)                                                    # big rear, small front
    line(c, [(-62, -30), (-30, -78), (40, -78), (70, -24)], FR, 7)                   # chassis
    line(c, [(-30, -78), (-90, -175), (-118, -205)], FR, 7)                          # handle bar frame
    c.new_path(); rrect(c, -150, -214, 50, 18, 9); fill(c, C("1e1e24"))              # foam grip
    for sx in (-20, 30):                                                             # suspension springs
        for k in range(5): line(c, [(sx - 6, -80 - k * 5), (sx + 6, -83 - k * 5)], C("9aa0aa"), 2)
    c.new_path(); c.move_to(-34, -74); c.line_to(44, -74); c.line_to(36, -52); c.line_to(-26, -52); c.close_path(); fill(c, C("2a2e36"), .8)   # basket
    for k in range(5): line(c, [(-28 + k * 16, -74), (-22 + k * 14, -52)], C("5a5e68"), 1.5)
    line(c, [(-62, -30), (-80, -18)], FR, 5); c.new_path(); rrect(c, -92, -22, 18, 8, 3); fill(c, C("e84a3a"))                   # brake pedal
    c.new_path(); c.move_to(-82, -150); c.curve_to(-84, -78, 92, -78, 92, -150); c.close_path(); fill(c, BODY)                   # bassinet
    c.new_path(); c.move_to(-82, -150); c.curve_to(-84, -78, 92, -78, 92, -150); c.set_source_rgb(*TRIM); c.set_line_width(4); c.stroke()
    c.save(); c.set_dash([6, 5]); c.new_path(); c.move_to(-72, -142); c.curve_to(-72, -90, 82, -90, 82, -142); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(2); c.stroke(); c.restore()
    c.new_path(); rrect(c, -86, -158, 182, 14, 7); fill(c, TRIM)                     # rim
    if baby:                                                                         # baby + blanket
        c.new_path(); c.arc(-2, -172, 24, 0, 7); fill(c, INK)
        if happy:
            c.set_source_rgb(1, 1, 1); c.set_line_width(3)
            for ex in (-9, 7): c.new_path(); c.arc(ex, -175, 6, math.pi * 1.1, math.pi * 1.9); c.stroke()
            c.new_path(); c.arc(-1, -164, 8, .3, math.pi - .3); c.stroke()
        else:
            for ex in (-9, 7): c.new_path(); ell(c, ex, -175, 5, 6); fill(c, (1, 1, 1))
        c.new_path(); rrect(c, 16, -170, 70, 18, 8); fill(c, C("f4b8c8"))
        for k in range(3): c.new_path(); c.arc(28 + k * 20, -161, 3, 0, 7); fill(c, (1, 1, 1))
    c.new_path(); c.move_to(-86, -150); c.curve_to(-70, -250, 60, -262, 96, -150); c.line_to(54, -150); c.curve_to(40, -214, -26, -214, -40, -150); c.close_path(); fill(c, DARK)   # hood
    for k in range(3): c.new_path(); c.arc(5, -150, 58 + k * 14, math.pi * 1.06, math.pi * 1.94); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(2); c.stroke()
    c.new_path(); c.move_to(-86, -150); c.curve_to(-70, -250, 60, -262, 96, -150); c.set_source_rgb(*TRIM); c.set_line_width(3); c.stroke()
    c.new_path(); c.arc(-40, -150, 7, 0, 7); fill(c, FR)                             # hood hinge
    c.restore(); return (x + f * (-125) * s, y - 205 * s)


# ------------------------------------------------------------------ c08 reaction light board, racing sim
def light_board(c, x, y, t, rate=2., s=1., hit=None):
    """grid of lights that flash; hit = index of a light that just got pressed (green)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); rrect(c, -230, -170, 460, 340, 18); fill(c, C("1a2030"))
    k_on = int(t * rate) % 12
    for k in range(12):
        lx, ly = -165 + (k % 4) * 110, -100 + (k // 4) * 100; on = k == (k_on * 7) % 12
        col = "4ac860" if hit == k else ("ff4a3a" if on else "3a4050"); c.new_path(); c.arc(lx, ly, 34, 0, 7); fill(c, C(col))
        if on: glow(c, lx, ly, 70, "ff6a4a", .5)
    c.restore()


def race_sim(c, x, yf, s=1., t=0., lead=0.):
    """racing simulator rig (seat, wheel, three screens). Driver sits at (x, yf); wheel grips returned."""
    c.save(); c.translate(x, yf); c.scale(s, s)
    for k, ox in enumerate((-430, 0, 430)):
        c.new_path(); rrect(c, 120 + ox * .5, -560, 380, 230, 8); fill(c, C("101014"))
        g = cairo.LinearGradient(0, -550, 0, -340); g.add_color_stop_rgb(0, *C("5a9ae8")); g.add_color_stop_rgb(.55, *C("a8c8e8")); g.add_color_stop_rgb(.56, *C("4a4a52")); g.add_color_stop_rgb(1, *C("3a3a42"))
        c.rectangle(130 + ox * .5, -550, 360, 210); c.set_source(g); c.fill()
        line(c, [(310 + ox * .5, -340), (310 + ox * .5 + 40 * math.sin(t * .8 + k), -440)], C("e8e0b0"), 4)
    font(c, 26); text(c, f"LAP 3/3   +{lead:.1f}s", 150, -520, C("c6ff4a"))
    for lx in (100, 520): line(c, [(lx, -330), (lx, 0)], C("2a2a30"), 14)              # screen stand legs to the floor
    c.new_path(); rrect(c, -170, -24, 420, 24, 8); fill(c, C("2a2a30"))                  # base plate
    line(c, [(-20, -24), (-20, -112)], C("2a2a30"), 22)                                   # seat post
    c.new_path(); rrect(c, -110, -260, 90, 150, 30); fill(c, C("c83a3a"))                 # bucket seat back
    c.new_path(); rrect(c, -90, -150, 170, 40, 16); fill(c, C("a82a2a"))
    line(c, [(200, 0), (200, -220)], C("2a2a30"), 14)                                     # wheel column
    c.new_path(); c.arc(170, -240, 52, 0, 7); c.set_source_rgb(*C("1a1a20")); c.set_line_width(14); c.stroke()
    c.restore(); return (x + 140 * s, yf - 262 * s), (x + 130 * s, yf - 215 * s)


def billboard(c, x, y, w=600, h=320, txt="FAST.", sub="MAX x BOLT SHOES", col="e8402a"):
    c.new_path(); rrect(c, x, y, w, h, 10); fill(c, C("101014")); c.rectangle(x + 10, y + 10, w - 20, h - 20); fill(c, C(col))
    font(c, 90); text(c, txt, x + 40, y + 140, (1, 1, 1)); font(c, 30); text(c, sub, x + 40, y + h - 40, (1, 1, 1))
    c.new_path(); c.arc(x + w - 110, y + h / 2 - 10, 80, 0, 7); fill(c, INK)
    for sd in (-1, 1): c.new_path(); ell(c, x + w - 110 + sd * 28, y + h / 2 - 20, 17, 21); fill(c, (1, 1, 1))
    line(c, [(x + w / 2 - 20, y + h), (x + w / 2 - 20, y + h + 200)], C("3a3e48"), 16)


# ------------------------------------------------------------------ c10/c11 Sky Loop coaster (sharp prop, one geometry for every shot)
def _seg_line(a, b, n=20): return [(lerp(a[0], b[0], k / n), lerp(a[1], b[1], k / n)) for k in range(n + 1)]


def _coaster_local():
    pts = _seg_line((0, 0), (700, -820), 40)                                             # lift hill
    for k in range(1, 21): a = math.pi * (k / 20); pts.append((700 + 60 * (1 - math.cos(a)) * 1, -820 - 18 * math.sin(a)))  # crest
    pts += _seg_line((820, -820), (1150, -60), 30)[1:]                                   # first drop
    cx, cy, R = 1500, -420, 340                                                          # loop: enters at bottom (1500,-80)
    pts += _seg_line((1150, -60), (1500, -80), 10)[1:]
    global LOOP_I; LOOP_I = len(pts) + 29
    for k in range(1, 61): a = math.pi / 2 - 2 * math.pi * k / 60; pts.append((cx + R * math.cos(a) + 70 * k / 60, cy + R * math.sin(a)))
    pts += _seg_line(pts[-1], (2300, -60), 20)[1:]
    return pts


_CL = _coaster_local()
_CD = [0.]
for _i in range(1, len(_CL)): _CD.append(_CD[-1] + math.hypot(_CL[_i][0] - _CL[_i - 1][0], _CL[_i][1] - _CL[_i - 1][1]))
LIFT_END = _CD[40]; CREST_END = _CD[60]; LOOP_TOP = _CD[LOOP_I]
BOLT_D = LOOP_TOP


def track_at(d):
    """local point + angle at distance d along the track"""
    d = clamp(d, 0, _CD[-1]); import bisect; i = max(1, bisect.bisect_left(_CD, d)); i = min(i, len(_CD) - 1)
    a, b = _CL[i - 1], _CL[i]; q = (d - _CD[i - 1]) / max(_CD[i] - _CD[i - 1], 1e-6)
    return (lerp(a[0], b[0], q), lerp(a[1], b[1], q)), math.atan2(b[1] - a[1], b[0] - a[0])


def coaster(c, x0, yf, s=1., t=0., bolt=0., broken=False, train=None, last_off=None, red=0., last_riders=2):
    """whole Sky Loop: lattice supports, rails, chain on the lift hill, the loose bolt (bolt 0..1 shake), train cars.
    train = distance of the FIRST car; last_off = (x, y, ang) local pose of the detached last car (None = attached)."""
    c.save(); c.translate(x0, yf); c.scale(s, s)
    for k in range(0, len(_CL), 4):                                                      # supports down to the ground
        px, py = _CL[k]
        if py < -40: line(c, [(px, py), (px, 0)], C("8a96a8"), 7); line(c, [(px - 30, 0), (px, py * .5), (px + 30, 0)], C("9aa6b8"), 3)
    for off, col, wd in ((10, "6a7488", 10), (-4, "c8d0dc", 8)):                         # double rail
        q = [(x, y + off) for x, y in _CL]; line(c, q, C(col), wd)
    for k in range(0, len(_CL) - 1, 2):
        (ax, ay), (bx, by) = _CL[k], _CL[k + 1]; ang = math.atan2(by - ay, bx - ax); nx, ny = -math.sin(ang), math.cos(ang)
        line(c, [(ax - nx * 8, ay - ny * 8), (ax + nx * 14, ay + ny * 14)], C("5a6474"), 4)
    for k in range(0, 40, 1):                                                            # lift chain + anti-rollback teeth
        (ax, ay) = _CL[k]; c.new_path(); c.arc(ax, ay + 3, 3, 0, 7); fill(c, C("3a3a40"))
        if k % 3 == 0: c.new_path(); c.move_to(ax - 6, ay + 14); c.line_to(ax + 6, ay + 14); c.line_to(ax + 2, ay + 24); c.close_path(); fill(c, C("4a4a52"))
    (bx, by), _ = track_at(BOLT_D)                                                       # the loose bolt at the top of the loop
    sh = math.sin(t * 40) * 3 * bolt
    c.new_path(); rrect(c, bx - 18, by - 22, 36, 36, 6); fill(c, C("5a6474"))
    c.new_path(); c.arc(bx + sh, by - 4 + sh * .5, 9, 0, 7); fill(c, C("d8dce4"))
    if red > 0: c.new_path(); c.arc(bx, by - 4, 40, 0, 7); c.set_source_rgba(1, .2, .2, red); c.set_line_width(6); c.stroke()
    if broken: line(c, [(bx - 26, by - 30), (bx + 6, by + 8), (bx - 4, by + 26)], C("1a1a1e"), 5)
    if train is not None:
        for k in range(4):
            if k == 3 and last_off is not None:
                car_x, car_y, ang = last_off
            else:
                (car_x, car_y), ang = track_at(train - k * 110)
            coaster_car(c, car_x, car_y, ang, k, s=1., riders=last_riders if k == 3 else 2)
    c.restore()


def coaster_car(c, x, y, ang, k=0, s=1., riders=2, hands_up=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for j in range(riders):                                                              # little riders (wide shots)
        hx = -22 + j * 44; c.new_path(); c.arc(hx, -62, 17, 0, 7); fill(c, INK)
        for sd in (-1, 1): c.new_path(); ell(c, hx + sd * 6, -64, 4, 5); fill(c, (1, 1, 1))
        if hands_up: line(c, [(hx - 10, -50), (hx - 18, -95)], INK, 5); line(c, [(hx + 10, -50), (hx + 18, -95)], INK, 5)
    c.new_path(); rrect(c, -50, -50, 100, 42, 10); fill(c, C(["e84a3a", "f0c040", "3a8ad0", "4ac88a"][k % 4]))
    line(c, [(-40, -50), (40, -50)], (1, 1, 1, .5), 3)
    for wx in (-30, 30): c.new_path(); c.arc(wx, -4, 8, 0, 7); fill(c, C("2a2a30"))
    c.restore()


def car_big(c, x, y, s=1., col="4ac88a", front=True):
    """close-up coaster car (side) — draw the riders first, then this over their legs; seat top ~ y - 150 s"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -220, -170, 440, 160, 28); fill(c, C(col))
    c.new_path(); rrect(c, -220, -170, 440, 26, 12); fill(c, mix(C(col), (1, 1, 1), .25))
    line(c, [(-200, -100), (200, -100)], mix(C(col), (0, 0, 0), .25), 5)
    font(c, 36); text(c, "SKY LOOP", -90, -60, (1, 1, 1))
    for wx in (-150, 150): c.new_path(); c.arc(wx, -8, 30, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -8, 12, 0, 7); fill(c, C("b8bcc4"))
    c.restore()


def lap_bar(c, x, y, s=1., broken=False):
    """over-the-shoulder bar seen from the side, pivot at (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    pts = [(0, 0), (40, -10), (70, 40), (80, 110)] if not broken else [(0, 0), (60, -40), (110, -40)]
    line(c, pts, C("2a2a34"), 18); line(c, pts, C("4a4a58"), 8); c.restore()


def estop(c, x, y, s=1., glass=1., pressed=0.):
    """emergency stop: yellow box, red mushroom button, glass cover (glass 1 = intact, 0 = smashed)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -118, -118, 236, 236, 18); fill(c, C("1a1a1e")); c.new_path(); rrect(c, -110, -110, 220, 220, 16); fill(c, C("f0c020"))
    c.new_path(); c.arc(0, 10 + 8 * pressed, 66, 0, 7); fill(c, C("8a1a1a")); c.new_path(); c.arc(0, 4 + 10 * pressed, 60, 0, 7); fill(c, C("e82a2a"))
    c.new_path(); c.arc(-18, -14 + 10 * pressed, 18, 0, 7); c.set_source_rgba(1, 1, 1, .4); c.fill()
    font(c, 22); text(c, "EMERGENCY STOP", -tw(c, "EMERGENCY STOP") / 2, 100, C("1a1a1e"))
    if glass > 0:
        c.new_path(); rrect(c, -96, -96, 192, 170, 12); c.set_source_rgba(.75, .9, 1, .28 * glass); c.fill()
        line(c, [(-70, -80), (-30, -40)], (1, 1, 1, .6 * glass), 4)
    else:
        r = random.Random(3)
        for k in range(12):
            px, py = r.uniform(-120, 120), r.uniform(-40, 140); c.new_path(); c.move_to(px, py); c.line_to(px + r.uniform(8, 20), py + r.uniform(-6, 6)); c.line_to(px + 5, py + 14); c.close_path(); c.set_source_rgba(.85, .95, 1, .7); c.fill()
    c.restore()


def ladder(c, x, y0, y1, w=90, col="d8dce4"):
    line(c, [(x - w / 2, y0), (x - w / 2, y1)], C(col), 12); line(c, [(x + w / 2, y0), (x + w / 2, y1)], C(col), 12)
    for y in range(int(min(y0, y1)), int(max(y0, y1)), 60): line(c, [(x - w / 2, y), (x + w / 2, y)], C(col), 8)
    line(c, [(x - w / 2 - 3, y0), (x - w / 2 - 3, y1)], (0, 0, 0, .2), 3)


def fire_truck(c, x, y, s=1., f=1, t=0., ladder_up=0., lights=1.):
    c.save(); c.translate(x, y); c.scale(f * s, s); R = C("d82a2a")
    c.new_path(); rrect(c, -380, -260, 600, 210, 20); fill(c, R)
    c.new_path(); c.move_to(220, -260); c.line_to(330, -260); c.line_to(380, -170); c.line_to(380, -50); c.line_to(220, -50); c.close_path(); fill(c, R)
    c.new_path(); c.move_to(235, -245); c.line_to(320, -245); c.line_to(360, -170); c.line_to(235, -170); c.close_path(); fill(c, C("c8dce8"))
    c.rectangle(-380, -120, 760, 14); fill(c, C("f4f4f4"))
    for k in range(5): c.new_path(); rrect(c, -360 + k * 110, -230, 90, 90, 8); fill(c, C("b82020"))
    for k, col in enumerate(("3a8af0", "ff3a3a")):
        on = (int(t * 6) + k) % 2; c.new_path(); rrect(c, 250 + k * 50, -285, 40, 24, 6); fill(c, C(col) if on else mix(C(col), (0, 0, 0), .5))
        if on and lights: glow(c, 270 + k * 50, -273, 90, col, .5)
    for wx in (-260, 260): c.new_path(); c.arc(wx, -50, 56, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -50, 24, 0, 7); fill(c, C("c8ccd4"))
    c.save(); c.translate(-200, -270); c.rotate(-ladder_up * 1.1)                       # ladder on a turntable
    Ln = 520 + 900 * ladder_up; line(c, [(0, -10), (Ln, -10)], C("d8dce4"), 10); line(c, [(0, 20), (Ln, 20)], C("d8dce4"), 10)
    for k in range(0, int(Ln), 50): line(c, [(k, -10), (k, 20)], C("d8dce4"), 6)
    c.restore(); c.new_path(); c.arc(-200, -270, 26, 0, 7); fill(c, C("3a3e48"))
    c.restore()


def basketball(c, x, y, r=40, sig=True):
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("e8782a"))
    line(c, [(x - r, y), (x + r, y)], C("3a2014"), 3); line(c, [(x, y - r), (x, y + r)], C("3a2014"), 3)
    c.new_path(); c.arc(x - r * 1.1, y, r * .8, -.9, .9); c.set_source_rgb(*C("3a2014")); c.set_line_width(3); c.stroke()
    if sig:
        for k in range(4): line(c, [(x - r * .6 + k * 10, y - r * .3 + k * 12), (x - r * .3 + k * 14, y - r * .4 + k * 12)], C("2a2a5a"), 2)


def weather_map(c, x, y, w, h, t):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *C("2a4a7a")); g.add_color_stop_rgb(1, *C("1a2a4a")); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    c.new_path(); c.move_to(x + w * .1, y + h * .7); c.curve_to(x + w * .3, y + h * .3, x + w * .6, y + h * .6, x + w * .9, y + h * .35); c.line_to(x + w * .9, y + h); c.line_to(x + w * .1, y + h); fill(c, C("4a7a4a"))
    cx, cy = x + w * (.25 + .05 * math.sin(t)), y + h * .4
    for k in range(4): c.new_path(); c.arc(cx + k * 50, cy - (k % 2) * 20, 60, 0, 7); fill(c, C("5a5e6a"))
    lightning(c, cx + 60, cy + 20, cx + 30, cy + 160, int(t * 3) % 5, .9, 5)
    font(c, 44); text(c, "FRIDAY: SUPER STORM", x + 30, y + 60, (1, 1, 1))
