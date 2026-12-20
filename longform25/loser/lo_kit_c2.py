"""loC2 helpers for shots_c05 … shots_c08 (2026-12-20). Built on lo_kit (C1) — import only, never edited here.
Football (ball, kit players, keeper), stadium floodlights going dark, the family in the lit window, birthday cake +
balloons tied to a chair, water-bottle crate, the cube rescue crowd, poses (soft kick, scarecrow, tap finger)."""
import math
import random

import ifnlib as I
import acting as A
import cast as CA
import lo_kit as KT
import lo_fx as FX
from lo_kit import box, oval, poly, line, label, rect, gradient   # noqa: F401

PPM = CA.PPM


def pose(**kw):
    return dict(kw)


def reach_pose(d, near, far=None, emo="neutral", **kw):
    """profile-ish stance with both hands placed (fractions of H from the floor point; x signed by facing d)."""
    n, f = ("l", "r") if d < 0 else ("r", "l")
    p = dict(motion_yaw=d * 1.0, face_yaw=d * .6, emo=emo, reach={n: (d * near[0], near[1])})
    if far:
        p["reach"][f] = (d * far[0], far[1])
    p.update(kw)
    return p


# ------------------------------------------------------------------ football
def ball(c, x, y, r, rot=0., shadow_y=None):
    if shadow_y is not None:
        oval(c, x, shadow_y, r * 1.1, r * .28, "000000", 0, .18 * max(0, 1 - (shadow_y - y) / (12 * r)), out=False)
    c.save(); c.translate(x, y); c.rotate(rot)
    oval(c, 0, 0, r, r, "fbfbf6", max(1.5, r * .09))
    for j in range(5):
        a = j * math.tau / 5
        px, py = .62 * r * math.cos(a), .62 * r * math.sin(a)
        oval(c, px, py, r * .2, r * .2, "2a2a33", 0, 1, out=False)
    oval(c, 0, 0, r * .26, r * .26, "2a2a33", 0, 1, out=False)
    c.restore()


TEAM = {"green": ("3f9a55", "f4f4ec"), "maroon": ("8e3b46", "ece4d8"), "keeper": ("e8a33a", "2b2b41")}
HAIRS = ("cap", "long", "bun", "beanie", "flat", "buns", "crest")


def kit_ch(team, i):
    top, pants = TEAM[team]
    rnd = random.Random(i * 7 + len(team))
    hair = HAIRS[i % len(HAIRS)]
    head = ("1b1820", "3a2a24")[i % 2]
    return I.Ch(f"P{team}{i}", top, pants=pants, shoes="1d1f26", hair=hair,
                hair_col=("2b1e18", "5a3a24", "3b2d24", "6b4a32")[rnd.randrange(4)], head=head)


def player(k, team, i, x, floor, p, scale, build="average"):
    """a footballer (not a lead): kit colour per team, hair never Omar's bald head (motionqa LOOKALIKE)."""
    import emotion as E
    q = dict(p)
    q["blink"] = max(q.get("blink", 0), E.blink_track(k.t, i * 5 + 3))
    return CA.draw(k.c, f"EXTRA{i % 6}", x, floor, q, k.t, scale, ch=kit_ch(team, i), build=CA.BUILD[build])


def kick_pose(d, kk, emo="focused"):
    """soft side-foot kick: kk 0 = plant, 1 = foot through the ball (low, no high swing)."""
    n, f = ("l", "r") if d < 0 else ("r", "l")
    ax = d * (-.05 + .2 * kk)
    return dict(motion_yaw=d * 1.1, face_yaw=d * .5, look=(d * .5, .6), emo=emo, lean=d * .03,
                ankles={n: (ax, -.0385 - .03 * math.sin(math.pi * kk)), f: (-d * .06, -.0385)},
                reach={n: (-d * .14, -.42), f: (d * .2, -.45)})


def floodlights_dim(c, k01, xs=(150, 2250), y=75):
    """cover the plate floodlight banks one by one (k01 0 = all on, 1 = all off)."""
    for j, x in enumerate(xs):
        a = I.clamp((k01 - j * .4) / .35)
        if a <= 0:
            continue
        box(c, x - 120, y - 50, 240, 100, "0b1022", 10, 0, a)


# ------------------------------------------------------------------ home
def birthday_cake(c, x, base_y, s=1., t=0., candles=15, lit=True):
    """small round cake on a plate (base_y = table top)."""
    oval(c, x, base_y - 3 * s, 70 * s, 12 * s, "f4f2ee", 2)
    box(c, x - 55 * s, base_y - 60 * s, 110 * s, 56 * s, "f7c6d6", 10 * s, 2.5)
    box(c, x - 55 * s, base_y - 64 * s, 110 * s, 18 * s, "fff4f6", 8 * s, 2)
    for j in range(7):
        oval(c, x - 45 * s + j * 15 * s, base_y - 34 * s, 4 * s, 4 * s, ("ee7fb0", "f7d77a", "9cd3e8")[j % 3], 0, 1, out=False)
    n = 5
    for j in range(n):
        cx = x - 40 * s + j * 20 * s
        box(c, cx - 2.5 * s, base_y - 86 * s, 5 * s, 22 * s, ("9cd3e8", "f7d77a", "ee7fb0")[j % 3], 2 * s, 1)
        if lit:
            fl = 1 + .15 * math.sin(t * 19 + j * 2)
            oval(c, cx, base_y - 93 * s, 4 * s, 8 * s * fl, "ffb53a", 0, 1, out=False)
            oval(c, cx, base_y - 92 * s, 2 * s, 4 * s * fl, "fff1b0", 0, 1, out=False)


def balloon(c, x, y, r, col, t=0., tie=None, seed=0):
    """balloon bobbing on its string; tie = (x, y) where the string is tied (chair back / table leg)."""
    bx = x + 4 * math.sin(t * 1.3 + seed)
    by = y + 3 * math.sin(t * 1.7 + seed * 2)
    if tie:
        mx, my = (bx + tie[0]) / 2 + 10 * math.sin(t + seed), (by + tie[1]) / 2
        c.new_path(); c.move_to(bx, by + r * 1.15); c.curve_to(mx, my, mx, my, *tie)
        c.set_source_rgba(*I.C("8a7a6a"), 1); c.set_line_width(1.6); c.stroke()
    oval(c, bx, by, r * .86, r, col, 2.2)
    poly(c, [(bx - 5, by + r * 1.15), (bx + 5, by + r * 1.15), (bx, by + r * .96)], col, 1.5)
    oval(c, bx - r * .3, by - r * .38, r * .16, r * .26, "ffffff", 0, .55, out=False)


def window_family(k, stage, t, eat=True):
    """Mom, Dad, Rosie eating at the table, seen through the lit window of night_yard (clipped to the panes)."""
    import lo_sets as LS
    c = k.c
    mk = LS.marks(stage)
    wx, wy, ww, wh = mk["window"]
    fl = mk["window_family_floor"]
    c.save(); c.rectangle(wx + 10, wy + 10, ww - 20, wh - 20); c.clip()
    sc = .42
    with KT.no_rec():
        for who, x, d in (("DAD", wx + ww * .2, 1), ("MOM", wx + ww * .5, 1), ("ROSIE", wx + ww * .8, -1)):
            h = CA.height(who) * sc
            fork = math.sin(t * 2.2 + x * .01)
            p = dict(motion_yaw=0, face=.3 * d, emo="neutral", look=(d * .3, .4),
                     reach={"r": (.18, -.62 + .06 * max(0, fork) if eat else -.5), "l": (-.18, -.5)}, blink=0)
            CA.draw(c, who, x, fl, p, t, sc)
        # table edge in front of them (hides the legs)
        box(c, wx + 10, fl - .34 * CA.height("DAD") * sc, ww - 20, 80, "c98a52", 4, 2.5)
        for j, px in enumerate((wx + ww * .2, wx + ww * .5, wx + ww * .8)):
            oval(c, px, fl - .34 * CA.height("DAD") * sc - 4, 22, 6, "f4f2ee", 1.5)
        # the empty fourth chair / plate (his place)
        oval(c, wx + ww * .65, fl - .34 * CA.height("DAD") * sc - 4, 22, 6, "f4f2ee", 1.5)
    c.restore()
    # warm glass sheen over the people
    c.save(); c.rectangle(wx + 10, wy + 10, ww - 20, wh - 20); c.set_source_rgba(1, .86, .5, .16); c.fill(); c.restore()


def water_crate(c, x, base_y, s=1., n=6):
    """plastic crate of water bottles (carried by its handles; base_y = crate bottom)."""
    w, h = 120 * s, 46 * s
    for j in range(n):
        bx = x - w / 2 + 14 * s + j * (w - 28 * s) / (n - 1)
        box(c, bx - 7 * s, base_y - h - 34 * s, 14 * s, 40 * s, "bfe6f7", 4 * s, 1.5)
        box(c, bx - 4 * s, base_y - h - 40 * s, 8 * s, 7 * s, "2f7fd0", 2 * s, 1)
    box(c, x - w / 2, base_y - h, w, h, "f08a3c", 6 * s, 2.5)
    for j in range(4):
        box(c, x - w / 2 + 10 * s + j * 27 * s, base_y - h + 10 * s, 18 * s, h - 20 * s, "c86a26", 3 * s, 0)


# ------------------------------------------------------------------ people trapped under the cube
TRAPPED = [(-1.05, .55), (-.6, .65), (-.15, .6), (.3, .62), (.75, .58), (1.1, .52)]
