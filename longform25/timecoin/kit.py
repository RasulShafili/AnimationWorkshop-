import cairo
"""timecoin: cast (with age variants), wrist-ring inserts, time transfer, Tap Gates, money dust, hourglass vault.
RULES: gold ring on the LEFT wrist = years left; body looks (80 − years). Pay = touch wrists / tap a gate. Kids richest.
Every cast member draws a ring automatically (rlib RING[0]); shots before the rings appear set RING[0] = 0."""
from kitbase import *
import tsets  # noqa: registers this film's sets
from rlib import RING, wrist_ring

GOLD, GOLD2, DUSTC = "ffc84a", "ffe08a", "9a9a9a"

# ---------------------------------------------------------------- cast (light-skinned hero + mixed cast; skin is the house black head)
MILO = Ch("MILO", 350, "1ea0a0", "168080", "2c3550", "f2f2f2", "messy", "7a4a24", kind="boy", extra={"hoodie": 1})
MILO23 = Ch("MILO", 405, "1ea0a0", "168080", "2c3550", "f2f2f2", "messy", "6a4024", kind="man", sleeves="short", extra={"hoodie": 1, "beard": "8a5a34", "beard_k": .45}, headk=.8)   # 23: taller, smaller head ratio, stubble, outgrown sleeves
MILO_SUIT = Ch("MILO", 405, "2a2e3a", "1e222c", "2a2e3a", "1a1a1a", "messy", "6a4024", kind="man", sleeves="short", extra={"jacket": 1, "tie": "1ea0a0", "beard": "8a5a34", "beard_k": .45}, headk=.8)   # suit 3 sizes too small: bare forearms
MILO_OLD = Ch("MILO", 365, "2a2e3a", "1e222c", "2a2e3a", "1a1a1a", "messy", "e4e4e4", kind="man", sleeves="short", extra={"jacket": 1, "tie": "1ea0a0", "age": 1., "beard": "e4e4e4", "beard_k": .45}, headk=.92)   # ~74: white hair + beard, shrunk
AMIR = Ch("AMIR", 345, "e8702a", "c85a1a", "3a3a44", "f4f4f4", "short", "1e1410", kind="boy", extra={"cap": "2a4ab0", "hoodie": 1})
AMIR15 = Ch("AMIR", 380, "e8702a", "c85a1a", "3a3a44", "f4f4f4", "short", "1e1410", kind="boy", extra={"cap": "2a4ab0", "hoodie": 1, "beard": "6a4a34", "beard_k": .5}, headk=.95)
AMIR_DELIV = Ch("AMIR", 345, "d83a2a", "b02a20", "3a3a44", "f4f4f4", "short", "1e1410", kind="boy", extra={"cap": "d83a2a"})
JUNE = Ch("JUNE", 340, "7a5ad8", "5a3ab0", "2b2440", "f4f4f4", "pony", "a8582a", kind="girl", extra={"skirt": "3a3a6a", "glasses": 1, "cardigan": 1})
ROSE = Ch("ROSE", 340, "8a6ab0", "6a4a90", "3a3a48", "6a4a3a", "bun", "e0e0e4", kind="woman", extra={"glasses": 1, "cardigan": 1, "age": 1.})
ROSE_YOUNG = Ch("ROSE", 365, "8a6ab0", "6a4a90", "3a3a48", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"glasses": 1, "cardigan": 1, "age": .35})
MOM = Ch("MOM", 385, "c25a7a", "9c4560", "2e3048", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"cardigan": 1})
HALE_OLD = Ch("HALE", 370, "d8a630", "b08420", "2a2a30", "1a1a1a", "bald", "e8e8e8", kind="man", extra={"jacket": 1, "tie": "1a1a1a", "age": 1., "beard": "e8e8e8", "beard_k": .5})
HALE = Ch("HALE", 405, "d8a630", "b08420", "2a2a30", "1a1a1a", "quiff", "2a1c14", kind="man", extra={"jacket": 1, "tie": "1a1a1a"})
NEWS = Ch("NEWS", 380, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "bun", "3a2416", kind="woman", extra={"cardigan": 1})
DOCTOR = Ch("DOCTOR", 390, "f4f4f6", "d8dce4", "3a4a6a", "2a2a2e", "short", "2a1c14", kind="man", extra={"glasses": 1, "jacket": 1, "tie": "3a6ad8"})   # white coat (QA: teal = Milo)
GUARD = Ch("GUARD", 400, "2a2a30", "1e1e24", "2a2a30", "1a1a1a", "short", "1a1a1a", kind="man", extra={"cap": "1e1e24"})
GIRL9 = Ch("GIRL9", 270, "f07aa8", "d85a8a", "5a4a8a", "f4f4f4", "pigtails", "3a2416", sleeves="short", kind="girl", headk=1.2)
GIRL39 = Ch("GIRL9", 372, "f07aa8", "d85a8a", "5a4a8a", "f4f4f4", "pony", "3a2416", kind="woman", extra={"age": .25})
CARBOY = Ch("CARBOY", 345, "3a8ad8", "2a6ab0", "2c3550", "f4f4f4", "spiky", "e8c040", kind="boy", extra={"jacket": 1})
CARBOY_OLD = Ch("CARBOY", 380, "3a8ad8", "2a6ab0", "2c3550", "f4f4f4", "short", "c8c8cc", kind="man", extra={"jacket": 1, "age": .75})
YF = 1120
NUM = {}


def glass_tower(c, t=0., x0=980, x1=1420, top=60, base=1090, inset=50):
    """the Minute Bank: gold-glass tower with floors, mullions, reflections, crown + antenna, logo, lit entrance"""
    tx0, tx1 = x0 + inset, x1 - inset
    g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgb(0, *C("a8822a")); g.add_color_stop_rgb(.45, *C("fff0b0")); g.add_color_stop_rgb(1, *C("8a6a1e"))
    c.new_path(); c.move_to(x0, base); c.line_to(tx0, top); c.line_to(tx1, top); c.line_to(x1, base); c.close_path(); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for y in range(int(top) + 40, int(base), 44): line(c, [(x0 - 10, y), (x1 + 10, y)], (.35, .25, .05, .45), 3)          # floors
    for k in range(1, 9): xa = lerp(x0, x1, k / 9); xb = lerp(tx0, tx1, k / 9); line(c, [(xa, base), (xb, top)], (.3, .2, .05, .4), 3)   # mullions
    for k in range(3):                                                                                                   # sky reflections sliding
        o = ((t * 40 + k * 300) % 1400) - 300; c.new_path(); c.move_to(x0 + o, base); c.line_to(x0 + o + 120, base); c.line_to(x0 + o - 260, top); c.line_to(x0 + o - 380, top); c.close_path(); c.set_source_rgba(1, 1, 1, .16); c.fill()
    for k in range(40):                                                                                                  # a few lit windows
        r_ = random.Random(k); y = r_.randrange(int(top) + 60, int(base) - 120, 44); xa = lerp(lerp(x0, tx0, (base - y) / (base - top)), lerp(x1, tx1, (base - y) / (base - top)), r_.random())
        c.rectangle(xa, y + 6, 22, 30); c.set_source_rgba(1, .97, .8, .55); c.fill()
    c.restore()
    c.rectangle(tx0 + 30, top - 60, tx1 - tx0 - 60, 62); fill(c, C("8a6a1e")); c.rectangle(tx0 + 70, top - 110, tx1 - tx0 - 140, 52); fill(c, C("c8a24a"))   # crown
    line(c, [((tx0 + tx1) / 2, top - 110), ((tx0 + tx1) / 2, top - 260)], C("8a8c94"), 8); c.new_path(); c.arc((tx0 + tx1) / 2, top - 262, 10, 0, 7); fill(c, (1, .3, .25) if int(t * 2) % 2 else (.5, .1, .1))
    c.new_path(); rrect(c, (x0 + x1) / 2 - 120, base - 150, 240, 150, 10); fill(c, C("2a1e0a")); c.new_path(); rrect(c, (x0 + x1) / 2 - 104, base - 136, 208, 136, 6); fill(c, (1, .93, .7, .85))   # lit doors
    c.new_path(); rrect(c, (x0 + x1) / 2 - 190, base - 200, 380, 46, 8); fill(c, C("1a140a")); font(c, 30); text(c, "MINUTE BANK", (x0 + x1) / 2 - tw(c, "MINUTE BANK") / 2, base - 166, C(GOLD))


def old_x(i, h=None):
    """elderly extra: grey/white hair, wrinkles, a little shorter (QA: 'old people look young')"""
    e = extra(i, h); e.h *= .95; e.hair_col = C(["c8c8c8", "e8e8e8", "a8a8a8"][i % 3]); e.hair = "bald" if i % 4 == 0 else e.hair
    e.extra = {**e.extra, "age": .85}; e.kind = {"boy": "man", "girl": "woman"}.get(e.kind, e.kind); return e


def morph(F_, a, b, x, y, q, p=None, pb=None, h=None, hb=None, fx=True):
    """age transformation a → b (q 0..1): cross-dissolve inside a gold shimmer; heights ease so the floor contact stays"""
    q = clamp(q); ha = h or a.h; hb_ = hb or b.h; hh = lerp(ha, hb_, ease(q)); pb = pb or p
    if fx and 0 < q < 1:
        k = math.sin(q * math.pi); glow(F_.c, x, y - hh * .55, hh * .75, GOLD, .55 * k)
        r = random.Random(int(F_.t * 20))
        for j in range(26):
            yy = y - r.uniform(0, hh); xx = x + r.uniform(-.3, .3) * hh; s_ = r.uniform(3, 8)
            F_.c.new_path(); F_.c.arc(xx, yy, s_, 0, 7); F_.c.set_source_rgba(1, .85, .4, .8 * k); F_.c.fill()
    if q < 1: ra = F_.ch(a, x, y, p, hh, alpha=1 - ease(q))
    if q > 0: rb = F_.ch(b, x, y, pb, hh, alpha=ease(q))
    return rb if q > .5 else ra


# ---------------------------------------------------------------- ring inserts (diegetic numbers live on the wrist)
def fmt_years(v):
    """years (float) → '67 Y  2 M  4 D' style"""
    v = max(v, 0); y = int(v); m = int((v - y) * 12); d = int(((v - y) * 12 - m) * 30.4)
    return f"{y} Y  {m} M  {d} D"


def ring_readout(c, x, y, txt, a=1., s=1., col=GOLD, sec=None):
    """floating gold digits over a wrist (screen space); sec = running seconds shown small"""
    if a <= 0: return
    font(c, 54 * s); w = tw(c, txt) + 50 * s; x = min(max(x, w / 2 + 50), 1920 - w / 2 - 50); c.push_group()
    c.new_path(); rrect(c, x - w / 2, y - 62 * s, w, 84 * s, 42 * s); c.set_source_rgba(.06, .05, .02, .78); c.fill_preserve()
    c.set_source_rgb(*C(col)); c.set_line_width(4 * s); c.stroke(); glow(c, x, y - 20 * s, w * .6, col, .25)
    text(c, txt, x - w / 2 + 25 * s, y, mix(C(col), (1, 1, 1), .35))
    if sec is not None: font(c, 26 * s); st = f"{int(sec) % 60:02d} s"; text(c, st, x + w / 2 - tw(c, st) - 24 * s, y + 46 * s, C(GOLD2))
    c.pop_group_to_source(); c.paint_with_alpha(a)


def wrist_insert(F_, years, txt=None, skin=(.07, .07, .09), sleeve="1ea0a0", bg=("1a1410", "3a2a1a"), drain=0., t_sec=True, label=None):
    """full-frame close-up of a LEFT forearm with the glowing ring and the years readout (sleeve colour = whose arm)"""
    c = F_.dark(C(bg[0])); g = cairo.RadialGradient(960, 520, 50, 960, 520, 1100); g.add_color_stop_rgb(0, *C(bg[1])); g.add_color_stop_rgb(1, *C(bg[0]))
    c.set_source(g); c.paint()
    c.save(); c.translate(960, 640); c.rotate(-.18)
    c.new_path(); rrect(c, -1100, -110, 760, 220, 40); fill(c, C(sleeve))                     # sleeve
    c.new_path(); rrect(c, -1100, -110, 760, 30, 15); fill(c, mix(C(sleeve), (1, 1, 1), .2))
    c.new_path(); c.move_to(-360, -86); c.line_to(260, -66); c.curve_to(330, -64, 330, 64, 260, 66); c.line_to(-360, 86); c.close_path(); fill(c, skin)   # forearm
    c.new_path(); c.move_to(250, -70); c.curve_to(420, -110, 520, -60, 540, 0); c.curve_to(520, 60, 420, 100, 250, 70); c.close_path(); fill(c, skin)   # hand
    for k in range(4): c.new_path(); rrect(c, 470, -64 + k * 34, 150 - abs(k - 1.5) * 20, 30, 15); fill(c, skin)                                       # fingers
    k_ = .85 + .15 * math.sin(F_.t * 4)
    glow(c, 150, 0, 260, GOLD, .5 * k_)
    c.new_path(); ell(c, 150, 0, 38, 98); c.set_source_rgb(*C(GOLD)); c.set_line_width(22); c.stroke()
    c.new_path(); ell(c, 150, 0, 30, 92); c.set_source_rgba(1, .97, .8, .9); c.set_line_width(6); c.stroke()
    if drain > 0:                                                                                   # gold leaving the wrist
        r = random.Random(int(F_.t * 30))
        for j in range(int(40 * drain)):
            q = (F_.t * 1.4 + j / 40) % 1; xx = 150 + q * 900; yy = math.sin(q * 6 + j) * 60 * q - q * 200
            c.new_path(); c.arc(xx, yy, 6 + 6 * (1 - q), 0, 7); c.set_source_rgba(1, .85, .4, (1 - q) * drain); c.fill()
    c.restore()
    ring_readout(c, 960, 300, txt or fmt_years(years), 1, 1.25, sec=(F_.t * 7 if t_sec else None))
    if label: tag(c, 120, 140, label, GOLD, 1, 34)
    return c


# ---------------------------------------------------------------- transfers
def transfer(c, a, b, q, t=0., n=34, w=1., col=GOLD):
    """stream of gold light from point a to point b (q = progress 0..1; 1 = steady flow)"""
    if q <= 0: return
    mx_, my_ = (a[0] + b[0]) / 2, min(a[1], b[1]) - 60 - .15 * abs(b[0] - a[0])
    def pt(u): return ((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * mx_ + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * my_ + u * u * b[1])
    pts = [pt(u / 30 * min(q * 1.5, 1)) for u in range(31)]
    line(c, pts, (1, .8, .3, .35), 26 * w); line(c, pts, (1, .93, .6, .9), 7 * w)
    for j in range(n):
        u = (t * .9 + j / n) % 1
        if u > q * 1.5: continue
        x, y = pt(u); c.new_path(); c.arc(x, y, (4 + 4 * math.sin(j * 3.1 + t * 6) ** 2) * w, 0, 7); c.set_source_rgba(1, .86, .45, .9); c.fill()
    glow(c, b[0], b[1], 60 * w, col, .5 * min(q * 2, 1)); glow(c, a[0], a[1], 50 * w, col, .4 * min(q * 2, 1))


def wrist_pt(r, side="la"):
    """approx wrist point = the hand position (rings sit just above it)"""
    return r["hands"].get(side, r["head"])


def tap_gate(c, x, yf, s=1., t=0., lit=0., label="TAP GATE", price=None):
    """shop / bus pay pillar: chrome post + glowing gold reader pad"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    c.new_path(); rrect(c, -34, -300, 68, 300, 12); g = cairo.LinearGradient(-34, 0, 34, 0); g.add_color_stop_rgb(0, *C("e8ecf2")); g.add_color_stop_rgb(1, *C("8a94a4")); c.set_source(g); c.fill()
    c.new_path(); rrect(c, -70, -400, 140, 110, 18); fill(c, C("2a2a32"))
    k = .5 + .5 * lit
    c.new_path(); c.arc(0, -345, 34, 0, 7); c.set_source_rgba(1, .78, .25, .5 + .5 * k); c.set_line_width(7); c.stroke(); glow(c, 0, -345, 70, GOLD, .25 + .5 * lit)
    _hg(c, 0, -345, .3)
    if price: font(c, 22); text(c, price, -tw(c, price) / 2, -420, C(GOLD2))
    c.restore()


def _hg(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-30, -45); c.line_to(30, -45); c.line_to(4, 0); c.line_to(30, 45); c.line_to(-30, 45); c.line_to(-4, 0); c.close_path(); fill(c, C(GOLD))
    c.restore()


def money_dust(c, x, y, t, t0, s=1., kind="bill", seed=1):
    """a banknote/coins crumbling into grey dust from t0 (falls + drifts)"""
    q = clamp((t - t0) / 1.4); r = random.Random(seed)
    if q < 1:
        c.save(); c.translate(x, y); c.scale(s, s); c.push_group()
        if kind == "bill":
            c.new_path(); rrect(c, -110, -50, 220, 100, 8); fill(c, C("7aa86a")); c.new_path(); rrect(c, -96, -38, 192, 76, 6); c.set_source_rgb(*C("4a7a4a")); c.set_line_width(3); c.stroke()
            c.new_path(); c.arc(0, 0, 26, 0, 7); fill(c, C("5a8a5a")); font(c, 30); text(c, "5", -84, -8, C("2a4a2a")); text(c, "5", 66, 34, C("2a4a2a"))
        else:
            for k in range(4): c.new_path(); c.arc(-50 + k * 34, 10 - k * 6, 24, 0, 7); fill(c, C("d8b84a")); c.new_path(); c.arc(-50 + k * 34, 10 - k * 6, 17, 0, 7); c.set_source_rgb(*C("b8983a")); c.set_line_width(3); c.stroke()
        if q > 0:                                                    # eat the shape from the right edge
            c.set_operator(cairo.OPERATOR_DEST_OUT); c.rectangle(110 - 240 * q, -80, 300, 160); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
        c.pop_group_to_source(); c.paint(); c.restore()
    if q > 0:
        for j in range(60):
            u = clamp((t - t0) * 1.2 - j / 90);
            if u <= 0: continue
            px = x + (110 - 240 * (j / 60)) * s + r.uniform(-8, 8) + u * r.uniform(-20, 60); py = y + r.uniform(-40, 40) * s + u * u * 260
            c.new_path(); c.arc(px, py, r.uniform(2, 5), 0, 7); c.set_source_rgba(.6, .6, .6, .8 * (1 - u * .6)); c.fill()


def hourglass(c, x, y, w, h, t=0., fill_q=.6, storm=1., crack=0., pour=0.):
    """giant glass hourglass: gold light swirls in the top bulb (fill_q), storm = motion; crack = glass cracks; pour = gold bursting out"""
    c.save()
    def shape():
        c.new_path(); c.move_to(x - w / 2, y - h / 2); c.line_to(x + w / 2, y - h / 2); c.curve_to(x + w / 2, y - h * .1, x + w * .06, y - h * .06, x + w * .05, y)
        c.curve_to(x + w * .06, y + h * .06, x + w / 2, y + h * .1, x + w / 2, y + h / 2); c.line_to(x - w / 2, y + h / 2)
        c.curve_to(x - w / 2, y + h * .1, x - w * .06, y + h * .06, x - w * .05, y); c.curve_to(x - w * .06, y - h * .06, x - w / 2, y - h * .1, x - w / 2, y - h / 2); c.close_path()
    shape(); c.set_source_rgba(.7, .85, 1, .08); c.fill_preserve(); c.save(); c.clip()
    top = y - h / 2 + h / 2 * (1 - fill_q)
    g = cairo.LinearGradient(0, top, 0, y); g.add_color_stop_rgba(0, 1, .9, .55, .95); g.add_color_stop_rgba(1, 1, .7, .2, .95)
    c.rectangle(x - w, top, w * 2, y - top); c.set_source(g); c.fill()
    r = random.Random(4)
    for j in range(70):                                              # swirling sparks
        a0 = r.uniform(0, 6.28) + t * storm * r.uniform(.6, 1.6); rr = r.uniform(.05, .45) * w
        px = x + math.cos(a0) * rr; py = lerp(top, y, .5) + math.sin(a0) * rr * .35
        c.new_path(); c.arc(px, py, r.uniform(3, 8), 0, 7); c.set_source_rgba(1, 1, .85, .8); c.fill()
    c.rectangle(x - w * .015, y, w * .03, h / 2); c.set_source_rgba(1, .85, .4, .9); c.fill()           # thin falling stream
    c.new_path(); ell(c, x, y + h / 2, w * .3, h * .08); c.set_source_rgba(1, .75, .25, .9); c.fill()
    c.restore()
    shape(); c.set_source_rgba(.85, .95, 1, .7); c.set_line_width(10); c.stroke()
    glow(c, x, y - h * .2, w * .6, GOLD, .35)
    line(c, [(x - w * .38, y - h * .44), (x - w * .3, y - h * .2)], (1, 1, 1, .5), 10)                  # glass highlight
    if crack > 0:
        r = random.Random(9)
        for k in range(int(9 * crack)):
            px, py = x + r.uniform(-.35, .35) * w, y + r.uniform(-.4, .4) * h; pts = [(px, py)]
            for j in range(4): pts.append((pts[-1][0] + r.uniform(-60, 60), pts[-1][1] + r.uniform(-60, 60)))
            line(c, pts, (1, 1, 1, .9), 4)
    if pour > 0:
        r = random.Random(12)
        for j in range(90):
            u = (t * .7 + j / 90) % 1 * pour; a0 = r.uniform(-.6, .6) - math.pi / 2 + (j % 2) * 3.14
            px = x + math.cos(a0) * u * 1600; py = y - h * .2 + math.sin(a0) * u * 900
            c.new_path(); c.arc(px, py, 6 + 8 * (1 - u), 0, 7); c.set_source_rgba(1, .86, .45, .9 * (1 - u * .7)); c.fill()
    c.restore()


def master_gate(c, x, yf, s=1., t=0., power=0.):
    """roof pedestal with two gold hand plates at chest height (plates at yf − 252·s)"""
    c.save(); c.translate(x, yf); c.scale(s, s * .7)
    c.new_path(); rrect(c, -80, -330, 160, 330, 14); g = cairo.LinearGradient(-80, 0, 80, 0); g.add_color_stop_rgb(0, *C("dfe4ec")); g.add_color_stop_rgb(1, *C("7a8494")); c.set_source(g); c.fill()
    c.new_path(); rrect(c, -170, -380, 340, 60, 14); fill(c, C("3a3e4a"))
    for sd in (-1, 1):
        c.new_path(); ell(c, sd * 80, -360, 56, 18); c.set_source_rgba(1, .78, .25, .7 + .3 * power); c.fill(); glow(c, sd * 80, -360, 70 + 120 * power, GOLD, .3 + .5 * power)
    _hg(c, 0, -200, .9)
    if power > 0:
        r = random.Random(int(t * 24))
        for k in range(int(10 * power)):
            px = r.uniform(-60, 60); py = r.uniform(-330, 0); c.new_path(); c.arc(px, py, r.uniform(3, 7), 0, 7); c.set_source_rgba(1, .9, .5, .9); c.fill()
    c.restore()


# ---------------------------------------------------------------- things people buy
def phone_box(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); rrect(c, -60, -100, 120, 200, 14); fill(c, C("f4f4f6"))
    c.new_path(); rrect(c, -40, -70, 80, 130, 10); fill(c, C("1a1e2a")); c.new_path(); c.arc(0, -5, 18, 0, 7); fill(c, C("6a8af0")); c.restore()


def console_box(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); rrect(c, -110, -70, 220, 140, 10); fill(c, C("2a2a36"))
    c.new_path(); rrect(c, -90, -50, 180, 70, 6); fill(c, C("3a6ad8")); font(c, 22); text(c, "PLAYBOX 9", -62, 50, C("f4f4f4")); c.restore()


def sports_car(c, x, y, s=1., f=1, col="e83a2a", glass=1.):
    """low red sports car side view (wheel arches, tinted glass, rims)"""
    c.save(); c.translate(x, y); c.scale(s * f, s)
    def win(): c.move_to(-90, -112); c.curve_to(-40, -158, 70, -158, 120, -112); c.close_path()
    c.new_path(); c.move_to(-300, -40); c.curve_to(-290, -90, -200, -100, -120, -110); c.curve_to(-60, -170, 80, -170, 140, -110)
    c.curve_to(240, -100, 300, -80, 310, -40); c.line_to(310, -20); c.line_to(-300, -20); c.close_path(); win()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fill(c, C(col)); c.set_fill_rule(cairo.FILL_RULE_WINDING)          # window = hole (driver visible)
    c.new_path(); win(); fill(c, C("1e2a3a"), glass)
    line(c, [(-40, -150), (20, -114)], (1, 1, 1, .35), 6)
    c.rectangle(-300, -40, 610, 20); fill(c, mix(C(col), (0, 0, 0), .35))
    for wx in (-190, 200):
        c.new_path(); c.arc(wx, -20, 58, 0, 7); fill(c, C("1a1a1e")); c.new_path(); c.arc(wx, -20, 34, 0, 7); fill(c, C("c8ccd4"))
        for k in range(5): a0 = k * 1.256; line(c, [(wx, -20), (wx + math.cos(a0) * 30, -20 + math.sin(a0) * 30)], C("8a8e98"), 5)
    c.new_path(); ell(c, 290, -60, 16, 8); fill(c, C("fff4c8")); c.restore()


def limo(c, x, y, s=1., f=1):
    """long black limousine side view"""
    c.save(); c.translate(x, y); c.scale(s * f, s)
    c.new_path(); rrect(c, -520, -150, 1040, 120, 30); fill(c, C("1a1a20"))
    for k in range(5): c.new_path(); rrect(c, -420 + k * 170, -136, 140, 52, 8); fill(c, C("3a4250"))
    line(c, [(-500, -80), (500, -80)], C("c8ccd4"), 4)
    for wx in (-360, 340): c.new_path(); c.arc(wx, -30, 50, 0, 7); fill(c, C("0e0e12")); c.new_path(); c.arc(wx, -30, 28, 0, 7); fill(c, C("b8bcc4"))
    c.new_path(); ell(c, 510, -100, 14, 10); fill(c, C("fff4c8")); c.restore()


def pizza_box(c, x, y, s=1., n=1):
    for k in range(n):
        c.new_path(); rrect(c, x - 70 * s, y - (k + 1) * 26 * s, 140 * s, 24 * s, 4); fill(c, C("e8c890")); line(c, [(x - 40 * s, y - (k + .5) * 26 * s), (x + 40 * s, y - (k + .5) * 26 * s)], C("c83a2a"), 3)


def price_tag(c, x, y, txt, a=1., s=1.):
    """gold price sticker in time units"""
    tag(c, x, y, txt, GOLD, a, int(30 * s))


def gold_tint(c, a):
    if a <= 0: return
    c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(1, .8, .35, .25 * a); c.fill(); c.restore()
