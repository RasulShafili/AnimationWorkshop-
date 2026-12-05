"""Sharp props drawn in world coordinates over the blurred set (same depth as the cast), plus screen inserts."""
from rlib import *


def dog(c, x, y, s=1., f=1, look=0, t=0, run=0., col="c8a070", tail=1):
    """side-view dog, feet at y. look: 0 ahead, 1 toward camera (both eyes)."""
    c.save(); c.translate(x, y); c.scale(f * s, s)
    body = C(col); dk = mix(body, (0, 0, 0), .25)
    ph = t * 14 * run
    for k, lx in enumerate((-45, -30, 35, 50)):
        a = math.sin(ph + k * math.pi) * .5 * run
        line(c, [(lx, -55), (lx + math.sin(a) * 50, -2)], dk if k % 2 else body, 13)
    c.new_path(); rrect(c, -70, -95, 145, 55, 27); fill(c, body)
    wag = math.sin(t * 12) * .5 * tail
    line(c, [(-68, -82), (-95, -110 - 10 * wag), (-100 + 12 * wag, -125)], body, 10)
    c.new_path(); c.arc(78, -110, 33, 0, 7); fill(c, body)
    ell(c, 106, -100, 22, 15); fill(c, mix(body, (1, 1, 1), .25)); c.new_path(); c.arc(124, -104, 7, 0, 7); fill(c, INK)
    ell(c, 62, -128, 12, 24, .5); fill(c, dk)
    for ex in ((86,) if not look else (70, 92)):
        c.new_path(); c.arc(ex, -118, 8, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(ex + 2, -118, 4.5, 0, 7); fill(c, INK)
    c.restore()


def cat(c, x, y, s=1., f=1, look=0, t=0, run=0., col="6a6a74", sit=0):
    c.save(); c.translate(x, y); c.scale(f * s, s); body = C(col); dk = mix(body, (0, 0, 0), .3)
    ph = t * 16 * run
    if sit:
        c.new_path(); c.move_to(-30, 0); c.curve_to(-40, -60, -10, -90, 15, -80); c.curve_to(40, -60, 40, -10, 30, 0); fill(c, body)
        hx, hy = 15, -95
    else:
        for k, lx in enumerate((-35, -22, 25, 38)):
            a = math.sin(ph + k * math.pi) * .6 * run; line(c, [(lx, -40), (lx + math.sin(a) * 36, -2)], dk if k % 2 else body, 9)
        c.new_path(); rrect(c, -50, -70, 100, 38, 19); fill(c, body); hx, hy = 60, -78
    line(c, [(-45, -55), (-80, -90), (-70, -120)], body, 8)
    c.new_path(); c.arc(hx, hy, 26, 0, 7); fill(c, body)
    for sx in (-14, 12): c.new_path(); c.move_to(hx + sx - 9, hy - 18); c.line_to(hx + sx, hy - 40); c.line_to(hx + sx + 9, hy - 18); fill(c, body)
    for ex in ((hx + 12,) if not look else (hx - 8, hx + 10)):
        ell(c, ex, hy - 3, 7, 8); fill(c, C("d8e86a")); ell(c, ex + 1, hy - 3, 2.5, 6); fill(c, INK)
    c.restore()


def bird(c, x, y, s=1., f=-1, t=0, hop=0):
    c.save(); c.translate(x, y - abs(math.sin(t * 9)) * 8 * hop); c.scale(f * s, s)
    line(c, [(-4, 0), (-4, -14)], C("e8a040"), 3); line(c, [(6, 0), (6, -14)], C("e8a040"), 3)
    ell(c, 0, -30, 26, 18); fill(c, C("5a8ad0")); c.new_path(); c.arc(20, -48, 14, 0, 7); fill(c, C("5a8ad0"))
    ell(c, 0, -30, 14, 10, -.3); fill(c, C("3a6ab0")); c.new_path(); c.move_to(32, -50); c.line_to(44, -46); c.line_to(32, -42); fill(c, C("f0b040"))
    c.new_path(); c.arc(23, -51, 4, 0, 7); fill(c, INK); c.new_path(); c.arc(24, -52, 1.5, 0, 7); fill(c, (1, 1, 1))
    c.new_path(); c.move_to(-24, -32); c.line_to(-42, -26); c.line_to(-24, -24); fill(c, C("3a6ab0"))
    c.restore()


def car(c, x, y, s=1., f=1, col="c84a3a", t=0, v=0., driver=None, look=0):
    """side car, wheels on y; v = speed (wheel spin, sign from f)"""
    c.save(); c.translate(x, y); c.scale(f * s, s); body = C(col)
    c.new_path(); rrect(c, -210, -120, 420, 85, 30); fill(c, body)
    c.new_path(); c.move_to(-120, -118); c.line_to(-80, -195); c.line_to(90, -195); c.line_to(140, -118); fill(c, body)
    c.new_path(); c.move_to(-105, -122); c.line_to(-72, -182); c.line_to(5, -182); c.line_to(5, -122); fill(c, C("c8dce8"))
    c.new_path(); c.move_to(18, -122); c.line_to(18, -182); c.line_to(84, -182); c.line_to(122, -122); fill(c, C("c8dce8"))
    if driver:
        c.save(); c.rectangle(18, -182, 104, 60); c.clip(); c.new_path(); c.arc(60, -140, 26, 0, 7); fill(c, INK)
        for ex in ((70,) if not look else (52, 70)): c.new_path(); c.arc(ex, -144, 7, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(ex - 2 * look, -144, 3, 0, 7); fill(c, INK)
        c.restore()
    line(c, [(-200, -70), (200, -70)], mix(body, (0, 0, 0), .25), 4)
    c.rectangle(185, -105, 25, 16); fill(c, C("f8f0c0")); c.rectangle(-210, -105, 16, 18); fill(c, C("e84a3a"))
    for wx in (-130, 130):
        c.new_path(); c.arc(wx, -32, 40, 0, 7); fill(c, C("2a2a30")); c.new_path(); c.arc(wx, -32, 20, 0, 7); fill(c, C("b8bcc4"))
        a = t * v / 40
        for k in range(4): line(c, [(wx, -32), (wx + math.cos(a + k * 1.57) * 18, -32 + math.sin(a + k * 1.57) * 18)], C("6a6a70"), 3)
    c.restore()


def bike(c, x, y, s=1., f=1, rider=None, t=0, tilt=0., pedal=0.):
    """bicycle with an optional rider (Ch). tilt rotates around the front wheel contact (falling)."""
    c.save(); c.translate(x, y); c.rotate(tilt * f); c.scale(f * s, s)
    for wx in (-75, 75):
        c.new_path(); c.arc(wx, -50, 48, 0, 7); c.set_source_rgb(*C("2a2a30")); c.set_line_width(7); c.stroke()
        for k in range(6): a = k * math.pi / 3 + pedal; line(c, [(wx, -50), (wx + math.cos(a) * 46, -50 + math.sin(a) * 46)], (.6, .6, .65), 1.5)
    fr = C("3aa86a")
    line(c, [(-75, -50), (-10, -50), (40, -120), (-25, -120), (-75, -50)], fr, 7); line(c, [(-10, -50), (-25, -130)], fr, 7); line(c, [(40, -120), (75, -50)], fr, 7)
    line(c, [(40, -120), (48, -150), (30, -155)], C("2a2a30"), 6); c.new_path(); rrect(c, -45, -138, 40, 12, 6); fill(c, C("2a2a30"))
    if rider:
        p = dict(face=1, sit=1, ll=(1.2, 1.4 + .3 * math.sin(pedal)), rl=(1.2, 1.4 - .3 * math.sin(pedal)), ra=(1.3, -.1), la=(1.3, -.1), lean=.25, expr="shock", look=(1, 0), noshadow=1)
        draw_char(c, rider, -20, -20, 300, p, t)
    c.restore()


def bush(c, x, y, s=1.):
    for dx, dy, r in ((-60, -40, 55), (0, -60, 70), (65, -40, 55), (-20, -20, 50), (30, -20, 50)):
        c.new_path(); c.arc(x + dx * s, y + dy * s, r * s, 0, 7); fill(c, C("4a7a44") if dx % 2 else C("5a8a50"))


def table_side(c, x0, x1, y, top=.34 * 360, col="b08a5a", legs=True):
    """side view table: top surface at floor y - top"""
    tc = C(col); c.new_path(); rrect(c, x0, y - top - 14, x1 - x0, 18, 5); fill(c, tc)
    if legs:
        for lx in (x0 + 18, x1 - 30): c.rectangle(lx, y - top, 12, top); fill(c, mix(tc, (0, 0, 0), .25))


def desk_front(c, x, y, w=230, top=.42 * 360, col="c8a46a"):
    """classroom desk seen from the front: hides a seated student's legs"""
    tc = C(col); c.new_path(); rrect(c, x - w / 2, y - top - 12, w, 16, 4); fill(c, tc)
    c.rectangle(x - w / 2 + 10, y - top + 4, w - 20, top * .55); fill(c, mix(tc, (0, 0, 0), .18))
    for lx in (x - w / 2 + 14, x + w / 2 - 24): c.rectangle(lx, y - top, 10, top); fill(c, C("5a5a62"))


def chair_side(c, x, y, f=1, seat=.2 * 360, col="5a6a8a"):
    """chair seen from the side, back on the -f side of x"""
    cc = C(col); c.new_path(); rrect(c, x - 35, y - seat - 8, 75, 12, 4); fill(c, cc)
    bx = x - f * 40; c.new_path(); rrect(c, bx - 6, y - seat - 150, 12, 150, 5); fill(c, cc)
    for lx in (x - 30, x + 30): line(c, [(lx, y - seat), (lx, y)], mix(cc, (0, 0, 0), .3), 6)


def quilt(c, x0, x1, ytop, ybot, col="5a7ad0"):
    """bed quilt over a lying body, soft bump"""
    c.new_path(); c.move_to(x0, ybot); c.curve_to(x0 - 10, ytop + 30, x0 + 40, ytop, x0 + 120, ytop)
    c.curve_to((x0 + x1) / 2, ytop - 18, x1 - 60, ytop + 8, x1, ytop + 20); c.line_to(x1 + 10, ybot); c.close_path(); fill(c, C(col))
    for k in range(3): line(c, [(x0 + 150 + k * 170, ytop + 10), (x0 + 120 + k * 170, ybot - 8)], (*mix(C(col), (0, 0, 0), .2), .6), 4)
    c.new_path(); rrect(c, x1 - 70, ytop + 4, 80, ybot - ytop - 4, 14); fill(c, mix(C(col), (1, 1, 1), .35))      # sheet folded back at the NECK end (owner: a fold at the feet read as a pillow)


def phone_hand(c, hand, s=1., scr="9ad0ff", ang=0., rec=False):
    c.save(); c.translate(*hand); c.rotate(ang); c.scale(s, s); c.new_path(); rrect(c, -14, -46, 28, 50, 6); fill(c, C("1a1a20"))
    c.rectangle(-11, -42, 22, 40); fill(c, C(scr))
    if rec: c.new_path(); c.arc(6, -36, 3, 0, 7); fill(c, C("ff3a3a"))
    c.restore()


def spoon(c, x, y, ang=0., s=1., face=False):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); line(c, [(0, 0), (0, 60)], C("c8ccd4"), 6)
    ell(c, 0, -10, 11, 16); fill(c, C("dce0e8"))
    if face:
        for ex in (-4, 4): c.new_path(); c.arc(ex, -12, 1.8, 0, 7); fill(c, INK)
        for ex in (-6, 6): c.new_path(); c.arc(ex, -6, 2.5, 0, 7); fill(c, (1, .5, .55, .8))
    c.restore()


def notes(c, x, y, t, n=5, col=(1, 1, 1), spread=160, seed=1):
    r = random.Random(seed)
    for k in range(n):
        ph = (t * .45 + k / n) % 1; px = x + r.uniform(-spread, spread) + math.sin(t * 2 + k) * 18; py = y - ph * 260
        a = math.sin(ph * math.pi); c.save(); c.translate(px, py); c.rotate(math.sin(t * 3 + k) * .3)
        c.new_path(); ell(c, 0, 0, 11, 8, -.4); c.set_source_rgba(*col, a); c.fill(); line(c, [(9, -2), (9, -40), (24, -32)], (*col, a), 4); c.restore()


def hearts(c, x, y, t, n=4, s=1., seed=2):
    r = random.Random(seed)
    for k in range(n):
        ph = (t * .5 + k / n) % 1; px = x + r.uniform(-50, 50) * s; py = y - ph * 140 * s; a = math.sin(ph * math.pi); z = (12 + 6 * a) * s
        c.save(); c.translate(px, py); c.new_path(); c.move_to(0, z * .6); c.curve_to(-z * 1.4, -z * .4, -z * .5, -z * 1.3, 0, -z * .4)
        c.curve_to(z * .5, -z * 1.3, z * 1.4, -z * .4, 0, z * .6); c.set_source_rgba(1, .35, .5, a); c.fill(); c.restore()


def sweat(c, x, y, t, s=1.):
    ph = (t * 1.3) % 1; c.save(); c.translate(x, y + ph * 30 * s); c.scale(s, s); c.new_path(); c.move_to(0, -14); c.curve_to(10, 0, 8, 10, 0, 10); c.curve_to(-8, 10, -10, 0, 0, -14)
    c.set_source_rgba(.6, .85, 1, 1 - ph); c.fill(); c.restore()


def tears(c, head, R, t):
    for sd in (-1, 1):
        ph = (t * 1.6 + (sd > 0) * .5) % 1; x = head[0] + sd * R * .36; y = head[1] + R * .25 + ph * R * 1.3
        c.new_path(); ell(c, x, y, R * .07, R * .11); c.set_source_rgba(.6, .85, 1, 1 - ph * .6); c.fill()


def stars_dizzy(c, head, R, t):
    for k in range(3):
        a = t * 4 + k * 2.1; x = head[0] + math.cos(a) * R * 1.2; y = head[1] - R * 1.1 + math.sin(a) * R * .3
        c.save(); c.translate(x, y); c.new_path()
        for j in range(10): rr = R * (.18 if j % 2 == 0 else .08); aa = j * math.pi / 5; (c.line_to if j else c.move_to)(math.sin(aa) * rr, -math.cos(aa) * rr)
        c.close_path(); fill(c, C("ffd84a")); c.restore()


def smoke(c, x, y, t, amt=1., spread=1., rev=False, seed=4, col=(.88, .88, .92)):
    """smoke puffs drifting from (x, y) to the right/up; rev=True sucks them back in"""
    r = random.Random(seed)
    for k in range(26):
        ph = (t * .22 + k / 26) % 1
        if rev: ph = 1 - ph
        px = x + ph * r.uniform(200, 700) * spread; py = y - ph * r.uniform(40, 260) * spread; rad = 30 + ph * 110 * spread
        a = .45 * amt * (1 - ph) * min(1, ph * 6)
        g = cairo.RadialGradient(px, py, 0, px, py, rad); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.new_path(); c.arc(px, py, rad, 0, 7); c.fill()


def smoke_machine(c, x, y):
    c.new_path(); rrect(c, x - 60, y - 70, 120, 70, 10); fill(c, C("2a2a30")); c.new_path(); c.arc(x + 60, y - 40, 16, 0, 7); fill(c, C("4a4a52"))
    c.rectangle(x - 40, y - 60, 50, 14); fill(c, C("c8302a")); line(c, [(x - 60, y - 10), (x - 200, y - 4), (x - 400, y - 6)], C("1a1a1e"), 5)


def football(c, x, y, r=22, spin=0.):
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, C("f4f4f4"))
    for k in range(5): a = spin + k * 1.256; c.new_path(); c.arc(x + math.cos(a) * r * .6, y + math.sin(a) * r * .6, r * .25, 0, 7); fill(c, INK)
    c.new_path(); c.arc(x, y, r * .28, 0, 7); fill(c, INK)


def flower(c, x, y, ang=0., col="e86a8a", s=1.):
    line(c, [(x, y), (x + math.sin(ang) * 40 * s, y - 70 * s)], C("4a8a4a"), 5 * s)
    hx, hy = x + math.sin(ang) * 40 * s, y - 70 * s
    for k in range(6): a = k * 1.047; c.new_path(); c.arc(hx + math.cos(a) * 12 * s, hy + math.sin(a) * 12 * s, 9 * s, 0, 7); fill(c, C(col))
    c.new_path(); c.arc(hx, hy, 8 * s, 0, 7); fill(c, C("f0c840"))


def bubble(c, x, y, txt, size=34, tail=(0, 1), a=1.):
    font(c, size); wd = tw(c, txt); w, h = wd + 44, size * 1.7
    c.push_group(); rrect(c, x - w / 2, y - h / 2, w, h, h / 2.4); fill(c, (1, 1, 1))
    c.new_path(); c.move_to(x - 14, y + h / 2 - 2); c.line_to(x + tail[0] * 30, y + h / 2 + 34 * tail[1]); c.line_to(x + 14, y + h / 2 - 2); fill(c, (1, 1, 1))
    text(c, txt, x - wd / 2, y + size * .36, C("1a1a22")); c.pop_group_to_source(); c.paint_with_alpha(a)


def letterbox(c, a=1.):
    c.rectangle(0, 0, W, 120 * a); fill(c, (0, 0, 0)); c.rectangle(0, H - 120 * a, W, 120 * a); fill(c, (0, 0, 0))


# ------------------------------------------------------------------ screen inserts (full frame, sharp, dark backdrop)
def phone_screen(c, t, draw_fn, cx=W / 2, cy=H / 2 - 30, scale=1.):
    """big phone in the middle of a dark frame; draw_fn(c, x, y, w, h) fills the screen"""
    c.save(); c.translate(cx, cy); c.scale(scale, scale)
    pw, ph = 430, 860
    c.new_path(); rrect(c, -pw / 2 - 14, -ph / 2 - 14, pw + 28, ph + 28, 58); fill(c, C("15151a"))
    c.new_path(); rrect(c, -pw / 2, -ph / 2, pw, ph, 46); fill(c, C("f4f4f6")); c.save(); rrect(c, -pw / 2, -ph / 2, pw, ph, 46); c.clip()
    draw_fn(c, -pw / 2, -ph / 2, pw, ph); c.restore()
    c.new_path(); rrect(c, -60, -ph / 2 + 12, 120, 30, 15); fill(c, C("15151a"))
    c.restore()


def tv_frame(c, draw_fn, cx=W / 2, cy=H / 2 - 40, w=1300, h=730):
    c.new_path(); rrect(c, cx - w / 2 - 22, cy - h / 2 - 22, w + 44, h + 44, 18); fill(c, C("15151a"))
    c.save(); c.rectangle(cx - w / 2, cy - h / 2, w, h); c.clip(); draw_fn(c, cx - w / 2, cy - h / 2, w, h); c.restore()
    c.rectangle(cx - 120, cy + h / 2 + 22, 240, 26); fill(c, C("15151a"))


def mini_scene(c, x, y, w, h, set_name, draw_cast, cam=(1200, 760, 1.)):
    """draw a set + cast inside a rectangle (videos on phones, split screens)"""
    from sets import SETS
    bg = bake(SETS[set_name]); c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x + w / 2, y + h / 2); z = w / W * cam[2]; c.scale(z, z); c.translate(-cam[0], -cam[1])
    c.set_source_surface(bg, 0, 0); c.paint(); draw_cast(c); c.restore()


def chair_front(c, x, y, h=360, col="5a6a8a"):
    """school chair seen from the front, drawn BEFORE its sitter: backrest shows behind the shoulders, seat edges beside the hips"""
    cc = C(col); sy = y - .2 * h; sw = .36 * h
    for lx in (x - sw / 2 + 4, x + sw / 2 - 12): c.rectangle(lx, sy, 8, .2 * h); fill(c, C("4a4a52"))
    c.new_path(); rrect(c, x - sw / 2, sy - 8, sw, 14, 5); fill(c, cc)
    for lx in (x - sw * .42, x + sw * .42 - 8): c.rectangle(lx, sy - .36 * h, 8, .36 * h); fill(c, C("4a4a52"))
    c.new_path(); rrect(c, x - sw * .46, sy - .36 * h, sw * .92, .14 * h, 8); fill(c, mix(cc, (0, 0, 0), .1))
