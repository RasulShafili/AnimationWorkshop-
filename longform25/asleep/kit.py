import cairo
"""asleep: cast, headphones + battery HUD, sleeping poses (zzz), hum waves, orange earplugs, animals, vehicles, props.
RULES: hum from every speaker → people asleep where they stand. Leo awake = headphones on. Nora deaf. Crane + men = orange earplugs."""
from kitbase import *
import asets  # noqa: registers this film's sets
from beasts import quad, LION, DOG
from rlib import RING

RING[0] = 0.
HUMC, ORANGE, GOLDB = "9aa4c8", "ff8a1a", "ffcc3a"

# ---------------------------------------------------------------- cast (light-skinned hero + mixed cast; heads = house black)
LEO = Ch("LEO", 350, "f2c230", "d8a420", "2c3550", "f2f2f2", "messy", "8a5a2a", kind="boy", extra={"hoodie": 1})
NORA = Ch("NORA", 340, "8a4ad8", "6a32b0", "2b2440", "f4f4f4", "bun", "1e1410", kind="girl", extra={"jacket": 1})
IVY = Ch("IVY", 235, "f07aa8", "d85a8a", "5a4a8a", "f4f4f4", "pigtails", "8a5a2a", sleeves="short", kind="girl", headk=1.32)
MOM = Ch("MOM", 385, "c25a7a", "9c4560", "2e3048", "6a4a3a", "bun", "6a3a22", kind="woman", extra={"cardigan": 1})
DAD = Ch("DAD", 400, "f4f4f6", "d8dce4", "1e2a48", "1a1a1a", "short", "6a4024", kind="man", extra={"tie": "1e2a48", "cap": "1e2a48"})
COPILOT = Ch("COPILOT", 395, "f4f4f6", "d8dce4", "1e2a48", "1a1a1a", "short", "1e1410", kind="woman", extra={"tie": "1e2a48", "cap": "1e2a48"})
CRANE = Ch("CRANE", 405, "6a6e78", "54585f", "4a4e58", "1a1a1a", "quiff", "d8d8de", kind="man", extra={"jacket": 1, "tie": "1a1a1a"})
MAN1 = Ch("MAN", 410, "1e1e24", "16161a", "2a2a30", "1a1a1a", "short", "1a1a1a", kind="man", extra={"jacket": 1})
MAN2 = Ch("MAN", 400, "1e1e24", "16161a", "2a2a30", "1a1a1a", "bald", "1a1a1a", kind="man", extra={"jacket": 1, "cap": "1e1e24"})
NEWSM = Ch("NEWS", 395, "2a4ab0", "1e3a90", "2a2a34", "2a2a2e", "short", "2a1c14", kind="man", extra={"jacket": 1, "tie": "d83a3a"})
POLICE = Ch("POLICE", 400, "1e3a7a", "16306a", "1e2a48", "1a1a1a", "short", "1a1a1a", kind="man", extra={"cap": "1e2a48"})
NURSE = Ch("NURSE", 380, "6ac8c8", "4aa8a8", "6ac8c8", "f4f4f4", "bun", "2a1c14", kind="woman")
CHEF = Ch("CHEF", 395, "f4f4f6", "d8dce4", "2a2a30", "1a1a1a", "short", "2a1c14", kind="man", extra={"cap": "f4f4f6"})
TAXI = Ch("TAXI", 395, "e8b020", "c89018", "2a2a30", "1a1a1a", "short", "2a1c14", kind="man", extra={"cap": "2a2a30"})
MAIL = Ch("MAIL", 395, "3a5aa8", "2a4a90", "3a5aa8", "1a1a1a", "short", "1e1410", kind="man", extra={"cap": "3a5aa8"})
OWNER = Ch("OWNER", 390, "f4c8d8", "e0a8c0", "2a2a30", "1a1a1a", "bald", "1a1a1a", kind="man", extra={"glasses": 1})
YF = 1120
MEN = (MAN1, MAN2)


# ---------------------------------------------------------------- headphones / earplugs
def headphones(c, r, f=0, col="f4f4f6", down=0.):
    """big over-ear headphones on the head (r = draw_char result); down 0..1 = pulled down around the neck"""
    hx, hy = r["head"]; R = r["R"]; dy = down * R * 1.25
    c.save()
    if f == 0:
        c.new_path(); c.arc(hx, hy - R * .1 + dy, R * 1.08, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*C("d8d8de")); c.set_line_width(R * .16); c.stroke()
        for sd in (-1, 1):
            c.new_path(); rrect(c, hx + sd * R * 1.02 - R * .22, hy - R * .05 + dy, R * .44, R * .62, R * .2); fill(c, C(col))
            c.new_path(); rrect(c, hx + sd * R * 1.02 - R * .14, hy + R * .05 + dy, R * .28, R * .42, R * .12); fill(c, C("3a3e48"))
    else:
        c.new_path(); c.arc(hx - f * R * .05, hy - R * .1 + dy, R * 1.06, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*C("d8d8de")); c.set_line_width(R * .16); c.stroke()
        ex = hx - f * R * .42
        # side cup: DARK shell + white rim + yellow dot (a white cup read as a big white eye)
        c.new_path(); rrect(c, ex - R * .27, hy - R * .22 + dy, R * .54, R * .66, R * .22); fill(c, C("9a9ea8"))
        c.new_path(); rrect(c, ex - R * .19, hy - R * .12 + dy, R * .38, R * .46, R * .15); fill(c, C("5a5e68"))
        c.new_path(); c.rectangle(ex - R * .05, hy - R * .04 + dy, R * .1, R * .3); fill(c, C("f2c230"))
    c.restore()


def earplug(c, r, f=0, a=1.):
    """bright orange foam earplug(s)"""
    hx, hy = r["head"]; R = r["R"]
    for sd in ((-1, 1) if f == 0 else (-f,)):
        x = hx + sd * R * .98 if f == 0 else hx - f * R * .4
        c.new_path(); ell(c, x, hy + R * .1, R * .16, R * .2); fill(c, C(ORANGE), a); glow(c, x, hy + R * .1, R * .5, ORANGE, .25 * a)


def leo(F_, x, y=YF, p=None, h=None, phones=1., down=0.):
    """Leo always with headphones (phones=0 hides them)"""
    p = dict(p or {}); r = F_.ch(LEO, x, y, p, h)
    if phones: headphones(F_.c, r, p.get("face", 0), down=down)
    return r


def crane_man(F_, ch, x, y=YF, p=None, h=None, plugs=1):
    p = dict(p or {}); r = F_.ch(ch, x, y, p, h)
    if plugs: earplug(F_.c, r, p.get("face", 0))
    return r


# ---------------------------------------------------------------- sleep
def zz(c, x, y, t, s=1., seed=0, a=1.):
    for k in range(3):
        ph = (t * .45 + k / 3 + seed * .37) % 1; al = a * math.sin(ph * math.pi)
        c.save(); c.translate(x + 50 * s * ph, y - 130 * s * ph); c.rotate(-.18); font(c, (24 + 12 * k) * s)
        c.set_source_rgba(.92, .94, 1, al); tpath(c, "z", 0, 0); c.fill(); c.restore()


def sleeper(F_, ch, x, y=YF, kind="stand", f=0, h=None, p=None, z=True, seed=0):
    """asleep where they stand: stand (head drooped, arms hanging), lean (leaning sideways), sit (needs a seat drawn first: use
    sit_side / sit_desk with blink), slump (sitting on the floor against something), lie (on the ground, head right)"""
    h = h or ch.h; q = dict(face=f, blink=1, expr="tired", mouth="small"); q.update(p or {}); t = F_.t
    br = math.sin(t * 1.6 + seed) * .02                                               # slow breathing sway
    if kind == "stand": q.setdefault("tilt", .32 * (1 if f >= 0 else -1) + br); q.setdefault("la", (.08, .05)); q.setdefault("ra", (.08, .05))
    elif kind == "lean": q.setdefault("tilt", .42 + br); q.setdefault("lean", .12); q.setdefault("la", (.1, .08)); q.setdefault("ra", (.1, .08))
    elif kind == "slump": q.update(floor=1); q.setdefault("tilt", .5 + br)
    if kind == "lie":
        r = lying_head_right(F_, ch, x, y, dict(blink=1, expr="tired", tilt=-1.35 + br), h)
        if z: zz(F_.c, x + 20, y - .2 * h, t, h / 360, seed)
        return r
    r = F_.ch(ch, x, y, q, h)
    if z: hx, hy = r["head"]; zz(F_.c, hx + r["R"] * .8, hy - r["R"] * .6, t, h / 360, seed)
    return r


def sleep_sit(F_, ch, x, yf, face, h=None, p=None, hands_on=None, chair=True, seed=0, z=True):
    q = dict(blink=1, expr="tired", tilt=.35 * face + math.sin(F_.t * 1.6 + seed) * .02); q.update(p or {})
    r = sit_side(F_, ch, x, yf, face, h, q, hands_on, chair)
    if z: hx, hy = r["head"]; zz(F_.c, hx + r["R"] * .8, hy - r["R"] * .6, F_.t, (h or ch.h) / 360, seed)
    return r


def sleep_crowd(F_, xs, y=YF, seed=1, h=330, kinds=None, z=True, hide=()):
    """row of sleeping extras standing/leaning/lying"""
    rr = random.Random(seed); out = []
    for k, x in enumerate(xs):
        if k in hide: continue
        kind = kinds[k] if kinds else rr.choice(["stand", "stand", "lean", "slump"])
        ch = extra(seed * 10 + k, h); out.append(sleeper(F_, ch, x, y, kind, rr.choice([-1, 1, 0]), h, z=z and k % 2 == 0, seed=k))
    return out


# ---------------------------------------------------------------- hum + HUD
def hum_waves(c, x, y, t, a=1., s=1., col=HUMC):
    """grey rings pulsing out of a speaker"""
    for k in range(4):
        ph = (t * .8 + k / 4) % 1; c.new_path(); c.arc(x, y, (30 + 220 * ph) * s, 0, 7)
        c.set_source_rgba(*C(col), a * (1 - ph) * .7); c.set_line_width(6 * s); c.stroke()


def grey_screen(c, x, y, w, h, t, word="EMERGENCY ALERT", a=1.):
    """the hum broadcast: flat grey screen with a slow wave line"""
    c.save(); c.new_path(); rrect(c, x, y, w, h, 10); c.clip(); c.rectangle(x, y, w, h); fill(c, C("8a8e9a"), a)
    pts = [(x + k * w / 60, y + h * .6 + math.sin(k * .5 + t * 3) * h * .06) for k in range(61)]; line(c, pts, (1, 1, 1, .7 * a), max(2, h * .015))
    font(c, max(14, h * .09)); text(c, word, x + w / 2 - tw(c, word) / 2, y + h * .3, (1, 1, 1)); c.restore()


def hum_phone(c, x, y, s=1., t=0., wave=True, word="ALERT"):
    c.new_path(); rrect(c, x - 55 * s, y - 100 * s, 110 * s, 200 * s, 16 * s); fill(c, C("1a1a20"))
    grey_screen(c, x - 47 * s, y - 88 * s, 94 * s, 176 * s, t, word)
    if wave: hum_waves(c, x, y, t, .9, s * .8)


def battery(c, x, y, pct, s=1., a=1., label="HEADPHONES"):
    """screen HUD: headphone icon + battery bar + %"""
    col = "4ae88a" if pct > 40 else "ffcc3a" if pct > 15 else "ff4a3a"
    c.new_path(); rrect(c, x, y, 380 * s, 120 * s, 24 * s); fill(c, (0, 0, 0), .55 * a)
    c.new_path(); c.arc(x + 62 * s, y + 66 * s, 30 * s, math.pi, 0); c.set_source_rgba(1, 1, 1, a); c.set_line_width(7 * s); c.stroke()
    for sd in (-1, 1): c.new_path(); rrect(c, x + 62 * s + sd * 30 * s - 10 * s, y + 60 * s, 20 * s, 34 * s, 7 * s); fill(c, (1, 1, 1), a)
    c.new_path(); rrect(c, x + 120 * s, y + 38 * s, 150 * s, 50 * s, 8 * s); c.set_source_rgba(1, 1, 1, a); c.set_line_width(5 * s); c.stroke()
    c.rectangle(x + 270 * s, y + 52 * s, 9 * s, 22 * s); fill(c, (1, 1, 1), a)
    c.new_path(); rrect(c, x + 127 * s, y + 45 * s, max(4, 136 * s * pct / 100), 36 * s, 5 * s); fill(c, C(col), a)
    font(c, 40 * s); text(c, f"{int(round(pct))}%", x + 290 * s, y + 80 * s, C(col))
    font(c, 18 * s); text(c, label, x + 120 * s, y + 28 * s, (1, 1, 1, .8 * a))


def fuel(c, x, y, txt, a=1., s=1., col="ff6a4a", label="FLIGHT 714  FUEL"):
    c.new_path(); rrect(c, x, y, 470 * s, 120 * s, 24 * s); fill(c, (0, 0, 0), .55 * a)
    font(c, 22 * s); text(c, label, x + 26 * s, y + 38 * s, (1, 1, 1, .8 * a))
    font(c, 52 * s); text(c, txt, x + 26 * s, y + 98 * s, C(col))


def clock_tag(c, x, y, txt, a=1., s=1.):
    c.new_path(); rrect(c, x, y, 250 * s, 84 * s, 18 * s); fill(c, (0, 0, 0), .55 * a)
    font(c, 50 * s); text(c, txt, x + 22 * s, y + 62 * s, C("ffe08a"))


def typed(c, x, y, txt, a=1., s=1., w=760):
    """Nora's phone, held up to camera: big typed message bubble"""
    font(c, 44 * s); lines_ = _wrap(c, txt, w * s - 80 * s)
    hh = (90 + 58 * len(lines_)) * s
    c.new_path(); rrect(c, x - 30 * s, y - 30 * s, w * s + 60 * s, hh + 60 * s, 46 * s); fill(c, C("1a1a20"), a)
    c.new_path(); rrect(c, x, y, w * s, hh, 26 * s); fill(c, C("f4f4f8"), a)
    c.new_path(); rrect(c, x + 30 * s, y + 30 * s, w * s - 60 * s, hh - 60 * s, 22 * s); fill(c, C("8a4ad8"), a)
    for k, l in enumerate(lines_): font(c, 44 * s); text(c, l, x + 56 * s, y + 92 * s + k * 58 * s, (1, 1, 1, a))


def _wrap(c, s, maxw):
    out, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if tw(c, t) > maxw and cur: out.append(cur); cur = wd
        else: cur = t
    if cur: out.append(cur)
    return out


# ---------------------------------------------------------------- animals
def pickle(c, x, y, s=.75, f=1, t=0., run=0., look=(0, 0), dist=None, bark=0.):
    quad(c, x, y, s, f, t, run, dist=dist, sp=PICKLE_SP, look=look)
    if bark > 0:
        hx = x + f * 150 * s; hy = y - 160 * s
        for k in range(3): line(c, [(hx + f * (30 + 18 * k) * s, hy - 26 * s + k * 16 * s), (hx + f * (54 + 18 * k) * s, hy - 34 * s + k * 22 * s)], (1, 1, 1, .8 * bark), 5)


PICKLE_SP = dict(DOG, col="e8902a", belly="f4c890")


def lion(c, x, y, s=1., f=1, t=0., run=0., dist=None, look=(0, 0), pose=None):
    quad(c, x, y, s, f, t, run, dist=dist, sp=LION, look=look, pose=pose)


def giraffe(c, x, y, s=1., f=1, t=0., chew=0.):
    c.save(); c.translate(x, y); c.scale(f * s, s); col = C("e8b850"); sp_ = C("a8682a")
    for lx in (-110, -70, 70, 110): c.rectangle(lx - 12, -330, 24, 330); fill(c, col if lx > 0 else mix(col, (0, 0, 0), .2))
    c.new_path(); ell(c, 0, -380, 190, 90); fill(c, col)
    c.save(); c.translate(120, -420); c.rotate(-.35 + .03 * math.sin(t)); c.rectangle(-28, -520, 56, 540); fill(c, col)
    for k in range(5): c.new_path(); ell(c, 0, -60 - k * 100, 18, 26); fill(c, sp_)
    c.new_path(); ell(c, 30, -540, 70, 38); fill(c, col); c.new_path(); c.arc(40, -556, 9, 0, 7); fill(c, INK)
    for hx in (-8, 12): c.rectangle(hx, -610, 8, 40); fill(c, C("6a4a2a"))
    c.new_path(); ell(c, 88, -530 + 4 * math.sin(t * 6) * chew, 22, 14); fill(c, mix(col, (0, 0, 0), .15)); c.restore()
    for px, py in ((-100, -390), (-30, -420), (40, -370), (110, -400), (-60, -340)): c.new_path(); ell(c, px, py, 28, 22); fill(c, sp_)
    line(c, [(-190, -380), (-230, -300)], col, 8); c.restore()


def penguin(c, x, y, s=1., f=1, t=0., walk=1.):
    w_ = math.sin(t * 9) * .12 * walk; c.save(); c.translate(x, y); c.scale(f * s, s); c.rotate(w_)
    c.new_path(); ell(c, 0, -80, 50, 82); fill(c, C("1e1e26")); c.new_path(); ell(c, 10, -70, 34, 64); fill(c, C("f4f4f4"))
    c.new_path(); c.arc(14, -150, 6, 0, 7); fill(c, (1, 1, 1)); c.new_path(); c.arc(16, -150, 3, 0, 7); fill(c, INK)
    c.new_path(); c.move_to(36, -146); c.line_to(64, -138); c.line_to(36, -130); fill(c, C("f2a030"))
    for fx in (-18, 18): c.new_path(); ell(c, fx, 0, 20, 7); fill(c, C("f2a030"))
    c.restore()


# ---------------------------------------------------------------- vehicles + props
def plane(c, x, y, s=1., f=1, t=0., lights=1.):
    """side airliner, nose toward f"""
    c.save(); c.translate(x, y); c.scale(f * s, s); body = C("e8ecf2")
    c.new_path(); c.move_to(-520, -40); c.line_to(-560, -170); c.line_to(-470, -170); c.line_to(-380, -50); fill(c, C("2a4ab0"))   # tail fin
    c.new_path(); rrect(c, -540, -70, 1040, 120, 60); fill(c, body)
    c.new_path(); c.move_to(440, -70); c.curve_to(560, -60, 580, 20, 520, 50); c.line_to(440, 50); fill(c, body)
    c.new_path(); c.move_to(410, -50); c.line_to(480, -48); c.line_to(470, -20); c.line_to(410, -22); fill(c, C("2a3a5a"))   # cockpit windows
    for k in range(18): c.new_path(); rrect(c, -400 + k * 44, -38, 22, 26, 8); fill(c, C("ffe8a8"), .9)
    c.new_path(); c.move_to(-80, 10); c.line_to(120, 10); c.line_to(-60, 190); c.line_to(-160, 190); fill(c, C("c8ccd4"))   # wing
    c.new_path(); rrect(c, -40, 60, 150, 60, 28); fill(c, C("9aa0aa"))
    line(c, [(-480, 0), (440, 0)], C("2a4ab0"), 10)
    if lights: glow(c, -150, 190, 40, "ff3a3a", .6 * (int(t * 2) % 2)); glow(c, -540, -160, 30, "ffffff", .7 * ((int(t * 2) + 1) % 2))
    c.restore()


def armored_truck(c, x, y, s=1., f=1, t=0., v=0., doors=0.):
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.new_path(); rrect(c, -340, -330, 480, 290, 18); fill(c, C("5a6a5a")); c.new_path(); rrect(c, 140, -260, 200, 220, 26); fill(c, C("5a6a5a"))
    c.new_path(); rrect(c, 190, -240, 120, 90, 12); fill(c, C("2a3440"))
    c.save(); c.translate(-100, -170); c.scale(f, 1); font(c, 46); text(c, "SECURE", -tw(c, "SECURE") / 2, 0, C("e8e0c0")); c.restore()
    if doors: c.rectangle(-340 - 140 * doors, -320, 140 * doors, 270); fill(c, C("4a5a4a")); c.rectangle(-340, -320, 30, 270); fill(c, C("1a1e1a"))
    for wx in (-230, 230):
        c.new_path(); c.arc(wx, -40, 52, 0, 7); fill(c, C("1e1e22")); c.new_path(); c.arc(wx, -40, 24, 0, 7); fill(c, C("9aa0aa"))
        a = t * v / 50
        for k in range(3): line(c, [(wx, -40), (wx + math.cos(a + k * 2.1) * 22, -40 + math.sin(a + k * 2.1) * 22)], C("5a5e68"), 4)
    c.rectangle(330, -120, 14, 24); fill(c, C("ffe8a8")); c.restore()


def gold_bars(c, x, y, n=3, s=1.):
    for k in range(n):
        bx = x + (k % 3) * 70 * s - 70 * s; by = y - (k // 3) * 34 * s
        c.new_path(); c.move_to(bx - 30 * s, by); c.line_to(bx + 30 * s, by); c.line_to(bx + 22 * s, by - 30 * s); c.line_to(bx - 22 * s, by - 30 * s); fill(c, C(GOLDB))
        c.new_path(); c.move_to(bx - 22 * s, by - 30 * s); c.line_to(bx + 22 * s, by - 30 * s); c.line_to(bx + 16 * s, by - 24 * s); c.line_to(bx - 16 * s, by - 24 * s); fill(c, C("fff0a0"))


def icecream_truck(c, x, y, s=1., f=1, t=0., v=0., window_face=None, lion_lick=0.):
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.new_path(); rrect(c, -380, -420, 560, 380, 30); fill(c, C("f4f0f4")); c.new_path(); rrect(c, 180, -300, 200, 260, 30); fill(c, C("f4f0f4"))
    for k in range(7): c.rectangle(-380 + k * 80, -420, 40, 50); fill(c, C("e86a9a"))
    c.new_path(); rrect(c, -300, -330, 320, 160, 14); fill(c, C("3a4a68"))                     # serving window (kids inside)
    c.new_path(); rrect(c, 220, -280, 120, 100, 14); fill(c, C("3a4a68"))
    c.new_path(); c.arc(-140, -470, 50, 0, 7); fill(c, C("f8d8a8")); c.new_path(); c.move_to(-180, -440); c.line_to(-100, -440); c.line_to(-140, -360); fill(c, C("d8a050"))   # cone on roof
    font(c, 40); text(c, "ICE CREAM", -320, -110, C("e86a9a"))
    for wx in (-260, 260):
        c.new_path(); c.arc(wx, -40, 48, 0, 7); fill(c, C("1e1e22")); c.new_path(); c.arc(wx, -40, 22, 0, 7); fill(c, C("c8ccd4"))
    c.restore()


def fish_sticks(c, x, y, s=1., ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -60, -24, 120, 48, 6); fill(c, C("3a7ad8")); font(c, 16); text(c, "FISH", -26, 6, (1, 1, 1)); c.restore()


def fish_stick(c, x, y, s=1., ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.new_path(); rrect(c, -22 * s, -8 * s, 44 * s, 16 * s, 6 * s); fill(c, C("e8a040")); c.restore()


def key_card(c, x, y, s=1., ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.new_path(); rrect(c, -36 * s, -24 * s, 72 * s, 48 * s, 6 * s); fill(c, C("f4f4f8"))
    c.rectangle(-36 * s, -12 * s, 72 * s, 10 * s); fill(c, C("d83a3a")); c.restore()


def red_cable(c, pts, w=26, ripped=0.):
    line(c, pts, C("b8201a"), w); line(c, [(p[0], p[1] - w * .25) for p in pts], C("e8402a"), w * .35)
    if ripped:
        ex, ey = pts[-1]
        for k in range(5): line(c, [(ex, ey), (ex + 30 * math.cos(k * 1.3), ey + 30 * math.sin(k * 1.3))], C("f2c230"), 4)


def police_car(c, x, y, s=1., f=1, t=0., v=0., lights=1.):
    from props import car
    car(c, x, y, s, f, "f4f4f8", t, v)
    c.save(); c.translate(x, y); c.scale(f * s, s); c.rectangle(-200, -95, 400, 24); fill(c, C("1e2a48"))
    font(c, 30); text(c, "POLICE", -60, -66, (1, 1, 1))
    on = int(t * 4) % 2
    c.new_path(); rrect(c, -40, -215, 36, 20, 6); fill(c, C("ff3a3a") if on else C("6a2a2a")); c.new_path(); rrect(c, 4, -215, 36, 20, 6); fill(c, C("3a6aff") if not on else C("2a2a6a"))
    if lights: glow(c, -20 if on else 20, -205, 200, "ff3a3a" if on else "3a6aff", .3)
    c.restore()


def world_map(c, x, y, w, h, t, asleep=1., label=True, wake=0.):
    """dark map panel with cities going grey (asleep) or bright (wake)"""
    c.new_path(); rrect(c, x, y, w, h, 18); fill(c, C("0e1424"))
    conts = [(.18, .32, .12, .14), (.26, .62, .07, .16), (.48, .3, .07, .1), (.52, .58, .08, .16), (.68, .32, .16, .14), (.82, .7, .06, .06)]
    for cx, cy, rx, ry in conts: c.new_path(); ell(c, x + cx * w, y + cy * h, rx * w, ry * h); fill(c, C("2a3a5a"))
    cities = [("NEW YORK", .22, .36), ("LONDON", .47, .26), ("TOKYO", .8, .34), ("CAIRO", .52, .42), ("RIO", .29, .66), ("SYDNEY", .84, .72)]
    for nm, cx, cy in cities:
        px, py = x + cx * w, y + cy * h; col = mix(C("ffd24a"), C(HUMC), asleep) if not wake else mix(C(HUMC), C("ffd24a"), wake)
        hum_waves(c, px, py, t, .5 * asleep * (1 - wake), w / 2400)
        c.new_path(); c.arc(px, py, 10 * w / 1400, 0, 7); fill(c, col)
        if label: font(c, 22 * w / 1400); text(c, nm + (" — ASLEEP" if asleep > .5 and not wake else ""), px + 16, py + 8, (1, 1, 1, .85))


# ---------------------------------------------------------------- shot helpers
def leo_go(F_, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, dog=False, phones=1., **p):
    """Leo walking/running x0→x1 (feet never slide), headphones on; dog=True carries Pickle under the right arm"""
    x, d = walk_x(F_, x0, x1, t0, t1); f = 1 if x1 >= x0 else -1; h = h or LEO.h
    moving = t0 <= F_.u <= (F_.D if t1 is None else t1)
    q = walk_pose(d, f, h, run=run) if moving else dict(face=f)
    q.update(p)
    if dog:
        q["ra"] = (.35, 1.35)
        q["hold"] = {"ra": lambda c, hp, *_: pickle(c, hp[0] + f * 5, hp[1] + 46 * h / 350, .4 * h / 350, f, F_.t)}
    r = F_.ch(LEO, x, y, q, h)
    if phones: headphones(F_.c, r, f)
    return r, x


def any_go(F_, ch, x0, x1, t0=0., t1=None, run=False, y=YF, h=None, plugs=False, **p):
    x, d = walk_x(F_, x0, x1, t0, t1); f = 1 if x1 >= x0 else -1; h = h or ch.h
    moving = t0 <= F_.u <= (F_.D if t1 is None else t1)
    q = walk_pose(d, f, h, run=run) if moving else dict(face=f); q.update(p)
    r = F_.ch(ch, x, y, q, h)
    if plugs: earplug(F_.c, r, f)
    return r, x


def car_sleeper(c, x, y, s=1., f=1, col="e8b020", t=0., taxi=False):
    """parked car with a sleeping driver (head tipped, eyes shut) + floating z"""
    from props import car
    car(c, x, y, s, f, col, t, 0)
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.save(); c.rectangle(18, -182, 104, 60); c.clip(); c.new_path(); c.arc(64, -136, 26, 0, 7); fill(c, INK)
    for ex in (60, 76): line(c, [(ex - 6, -142), (ex + 6, -140)], (1, 1, 1), 3)
    c.restore()
    if taxi: c.new_path(); rrect(c, -40, -230, 90, 34, 6); fill(c, C("f4e070")); font(c, 20); text(c, "TAXI", -26, -206, INK)
    c.restore()
    zz(c, x + f * 70 * s, y - 210 * s, t, s * 1.1)


def cake(c, x, y, s=1., squish=0.):
    for k, (w_, h_, col) in enumerate(((260, 90, "f4c8d8"), (190, 80, "f8e8f0"), (120, 70, "f4c8d8"))):
        yy = y - sum((90, 80, 70)[:k]) * s; c.new_path(); rrect(c, x - w_ / 2 * s, yy - h_ * s, w_ * s, h_ * s, 14 * s); fill(c, C(col))
        for j in range(5): c.new_path(); c.arc(x - w_ / 2 * s + (j + .5) * w_ / 5 * s, yy - h_ * s, 12 * s, 0, 3.14); fill(c, C("ffffff"))
    c.new_path(); c.arc(x, y - 250 * s, 18 * s, 0, 7); fill(c, C("e83a3a"))


def geo(ch, x, y, p=None, h=None):
    """where a pose puts the head/hands, without drawing it on screen"""
    return draw_char(cairo.Context(surf(10, 10)), ch, x, y, h, p, 0.)


def plane_seat(c, x, yf, h=420, col="2a4ab0"):
    """side-view airliner seat facing right (draw BEFORE the sitter, armrest after)"""
    c.new_path(); rrect(c, x - .26 * h, yf - .72 * h, .2 * h, .58 * h, .07 * h); fill(c, C(col))
    c.new_path(); rrect(c, x - .26 * h, yf - .26 * h, .55 * h, .12 * h, .05 * h); fill(c, C(col))
    c.new_path(); rrect(c, x - .27 * h, yf - .76 * h, .22 * h, .1 * h, .04 * h); fill(c, C("e8ecf2"))
