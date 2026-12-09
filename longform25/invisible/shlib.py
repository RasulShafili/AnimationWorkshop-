"""Helpers shared by the chapter shot files."""
from core import shot, wt, LN, F, AURA, G
from rlib import *
import re
from props import *
from sets import FLOOR

HT = 360          # standard teen height


def wide(x=1200, y=760, z=1.0): return (x, y, z)
def med(x, yf=1120, z=1.55, h=HT): return (x, yf - .5 * h, z)
def cu(x, yf=1120, z=2.5, h=HT): return (x, yf - .66 * h, z)


def push(a, k=1.08):
    """slow push-in from camera a"""
    return a, (a[0], a[1], a[2] * k)


def ramp(t, a, b): return ease((t - a) / max(b - a, 1e-3))
def pulse(t, a, d=.35): return clamp(1 - abs(t - a) / d)


def fade_in(t, a, d=.25): return clamp((t - a) / d)


def at(lid, w=0): return wt(lid, w)


def walk_x(F_, x0, x1, t0=0., t1=None):
    """x position walking from x0 to x1 between shot times t0..t1 (seconds into the shot), and the distance walked"""
    t1 = F_.D if t1 is None else t1; q = clamp((F_.u - t0) / max(t1 - t0, .01)); x = x0 + (x1 - x0) * q
    return x, abs(x - x0)


def lying_head_right(F_, ch, xh, y, p=None, h=HT):
    """character lying on its back, head on the right at xh (head centre), body line at y; face turned to the camera"""
    p = dict(p or {}); s = h
    xf = xh - .88 * s
    p.update(face=0, rot=(math.pi / 2, (xf, y)), tilt=p.get("tilt", -1.25), noshadow=1)
    if ch is MAX and AURA(F_.t) > 0: glow(F_.c, xh - .35 * s, y, .55 * s, "9a7aff", .22 * AURA(F_.t))
    return F_.ch(ch, xf, y, p, h, aura=0)


def name_card(c, x, y, name, role, col="c6ff4a", a=1.):
    """first-close-up name card (readable who-is-who)"""
    if a <= 0: return
    font(c, 46); w1 = tw(c, name); font(c, 26); w2 = tw(c, role); w = max(w1, w2) + 50
    c.push_group(); rrect(c, x, y, w, 110, 16); c.set_source_rgba(.05, .07, .14, .82); c.fill_preserve(); c.set_source_rgb(*C(col)); c.set_line_width(3); c.stroke()
    font(c, 46); text(c, name, x + 25, y + 55, C(col)); font(c, 26); text(c, role, x + 25, y + 92, (.85, .88, .95))
    c.pop_group_to_source(); c.paint_with_alpha(a)


def counter_val(t, t0, t1, v0, v1):
    q = ease((t - t0) / max(t1 - t0, .01)); v = v0 + (v1 - v0) * q
    return f"{int(round(v)):,}".replace("-", "−")


def crowd_row(F_, xs, y, seed=1, h=330, faces=None, expr=None, phones=0., cheer=0., look=None, alpha=1.):
    """a row of extras standing; deterministic people per x (no popping); cheer bounces arms"""
    r = random.Random(seed)
    for k, x in enumerate(xs):
        ch = extra(seed * 17 + k, h * r.uniform(.94, 1.04)); f = (faces[k % len(faces)] if faces else r.choice((-1, 0, 1)))
        ph = r.random() * 6; up = cheer > 0 and (k % 3 != 1)
        la = (2.6 + .25 * math.sin(F_.t * 7 + ph), .3) if up else DOWN
        p = dict(face=f, expr=expr or r.choice(("neutral", "happy", "shock")), la=la, ra=DOWN, bob=-abs(math.sin(F_.t * 6 + ph)) * 8 * cheer)
        if look is not None: p["look"] = look
        hold = None
        if phones and r.random() < phones:
            p["ra"] = (1.0, 1.3) if f == 0 else (1.2, .9)
            hold = {"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, rec=True)}
            p["hold"] = hold
        F_.ch(ch, x + r.uniform(-12, 12), y + r.uniform(-4, 4), p, alpha=alpha)


from lines import L as _L
_TX = {i: t for c_, i, w_, t in _L}


def wi(lid, word, n=1):
    """index of the n-th occurrence of word in line lid (punctuation/case ignored)"""
    ws = [re.sub(r"[^a-z0-9']", "", x.lower()) for x in _TX[lid].split()]; key = re.sub(r"[^a-z0-9']", "", word.lower()); k = -1
    for _ in range(n): k = ws.index(key, k + 1)
    return k


def S(lid, word=None, n=1, off=0., name=None):
    """register a shot starting at a word of a line"""
    return shot(lid, wi(lid, word, n) if word else 0, off, name)


def tw_(lid, word, n=1, end=False): return wt(lid, wi(lid, word, n), end)


def lt(F_, lid, word, n=1):
    """shot-local time of a word"""
    return tw_(lid, word, n) - (F_.t - F_.u)


# ---------------------------------------------------------------- owner fixes 2026-11-29: beds, chairs, tables, things ON tables
def in_bed(F_, ch, xh, y, h=HT, p=None, col="3a5aa8"):
    """lying on the back, head on the pillow at xh, body line y; quilt covers the WHOLE body from the feet to the neck"""
    c = F_.c; c.new_path(); rrect(c, xh - .2 * h, y - .2 * h, .45 * h, .16 * h, .07 * h); fill(c, C("f6f6fa"))      # pillow under the head
    c.new_path(); rrect(c, xh - .2 * h, y - .2 * h, .45 * h, .05 * h, .025 * h); fill(c, (0, 0, 0), .05)
    lying_head_right(F_, ch, xh, y, p, h)
    x0 = xh - 1.08 * h - 30; x1 = xh - .12 * h
    quilt(F_.c, x0, x1, y - .11 * h, y + .2 * h, col)


TABLE_K = .32       # table top height as a share of the sitter's height (seat .2 h → elbows over the top)


def table_top_y(yf, h=HT): return yf - TABLE_K * h - 14


def chair_for(F_, x, yf, face, h=HT, col="5a6a8a"):
    chair_side(F_.c, x - face * 10, yf, face, seat=.2 * h, col=col)


def sit_side(F_, ch, x, yf, face, h=None, p=None, hands_on=None, chair=True, col="5a6a8a"):
    """side-view sitter on a chair; hands_on = x of the table edge → both hands rest on the table top"""
    h = h or ch.h; p = dict(p or {}); p.update(face=face, sit=1)
    if chair: chair_for(F_, x, yf, face, h, col)
    if hands_on is not None:
        ty = table_top_y(yf, h) + 2
        p.setdefault("la_to", (hands_on + face * 30, ty)); p.setdefault("ra_to", (hands_on + face * 55, ty))
    return F_.ch(ch, x, yf, p, h)


def table_between(F_, x0, x1, yf, h=HT, col="a8805a"):
    table_side(F_.c, x0, x1, yf, TABLE_K * h, col)


def on_table(c, x, yf, kind, h=HT, t=0.):
    """props standing exactly on the table top"""
    ty = table_top_y(yf, h)
    if kind == "cup":
        c.new_path(); rrect(c, x - 22, ty - 46, 44, 46, 8); fill(c, C("f4f0ea")); c.new_path(); c.arc(x + 26, ty - 26, 11, -1.4, 1.4); c.set_source_rgb(*C("f4f0ea")); c.set_line_width(6); c.stroke()
        for j in range(2): line(c, [(x - 6 + j * 12, ty - 52), (x - 2 + j * 12, ty - 80 - 8 * math.sin(t * 2 + j))], (1, 1, 1, .4), 3)
    elif kind == "plate":
        c.new_path(); ell(c, x, ty - 6, 70, 12); fill(c, C("f4f4f4")); c.new_path(); ell(c, x, ty - 9, 46, 7); fill(c, C("e0e0e6"))
    elif kind == "bowl":
        c.new_path(); c.move_to(x - 52, ty - 34); c.curve_to(x - 48, ty, x + 48, ty, x + 52, ty - 34); c.close_path(); fill(c, C("e8e0d0")); c.new_path(); ell(c, x, ty - 34, 52, 9); fill(c, C("d8803a"))
    elif kind == "tray":
        c.new_path(); rrect(c, x - 90, ty - 10, 180, 12, 4); fill(c, C("c8ccd4"))


def front_table(F_, x0, x1, yf, h=HT, col="b08a5a"):
    """long table seen from the FRONT: top strip + front skirt; people sitting behind it are hidden below the waist"""
    top = yf - TABLE_K * h; c = F_.c
    c.new_path(); rrect(c, x0, top - 18, x1 - x0, 22, 6); fill(c, mix(C(col), (1, 1, 1), .12))
    c.rectangle(x0 + 10, top + 4, x1 - x0 - 20, TABLE_K * h * .55); fill(c, C(col))
    for lx in (x0 + 20, x1 - 36): c.rectangle(lx, top + 4, 16, TABLE_K * h - 4); fill(c, mix(C(col), (0, 0, 0), .3))
    return top - 18


def sit_desk(F_, ch, x, yf, h=None, p=None, w=None, chair="5a6a8a", desk="c8a46a", hands=True):
    """front-view student: chair → sitter → desk, both hands resting on the desk top"""
    h = h or ch.h; p = dict(p or {}); p.update(sit=1); p.setdefault("face", 0)
    chair_front(F_.c, x, yf, h, chair)
    top = .42 * h; ty = yf - top - 18
    if hands: p.setdefault("la_to", (x - .1 * h, ty)); p.setdefault("ra_to", (x + .1 * h, ty))
    r = F_.ch(ch, x, yf, p, h); desk_front(F_.c, x, yf, w or .64 * h, top, desk); return r
