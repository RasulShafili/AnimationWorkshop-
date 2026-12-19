"""c01 HOOK 0:00–0:33 — SEEN first: Ben with two wings of light on the school roof edge, eating cereal, nine bars over
his head (the last one grey and empty); Rosie at the bus stop below. Then the hook angle (school_roof_edge — the SAME
camera returns at the low point c06_n10 and the mirror c08_n4), the empty bar, the bus flash-forward, the drop and
glide, DAD CALLING → DECLINE, the live news and the bars cracking."""
import math
import random

import cairo

import la_kit as KT
from la_kit import (A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text)

SF, RE, BR, BRN = "school_front+nobus", "school_roof_edge:sunrise", "river_bridge:storm+empty", "bedroom:night"
HOOK_CAM = (1060, 420, 1.2)              # THE hook angle: c01_n1, c06_n10, c08_n4 use exactly this
HOOK_SEAT = (1000, 600)                  # cornice seat line on school_roof_edge (Ben 359 px)
HB = 359.
FLASH = {"ff_bus", "ff_decline", "ff_news", "ff_crack"}       # flash-forwards: cold tint
INSERTS = {"ff_decline", "ff_news"}
AIR = {"roof_launch", "glide_crowd", "glide_land", "roof_school_front"}

CUTS = [
    ("c01_r1", [B(SF, 900, 625, 1.1, "roof_school_front", "wide", True)], None),
    ("c01_n1", [B(RE, *HOOK_CAM, "hook_roof", "full"),
                B(RE, 990, 350, 1.75, "hook_spoon", "medium")], [("on the school", .5)]),
    ("c01_n2", [B(RE, 990, 330, 1.8, "hook_bars", "close")], None),
    ("c01_n3", [B(BR, 1640, 760, 1.55, "ff_bus", "medium")], None),
    ("c01_n4", [B(RE, 1150, 520, 1.05, "roof_launch", "full"),
                B(SF, 1200, 520, 1.25, "glide_crowd", "wide"),
                B(SF, 520, 700, 1.35, "glide_land", "full")], [("he sees", .42), ("and four", .74)]),
    ("c01_n5", [B(BRN, 1200, 675, .8, "ff_decline", "close")], None),
    ("c01_n6", [B(BR, 1200, 675, .8, "ff_news", "close"),
                B(BR, 1150, 560, 1.9, "ff_crack", "medium")], [("lose every", .5)]),
]


# ------------------------------------------------------------------ shared: Ben on a roof edge eating cereal
def roof_ben(k, x, seat_y, h, d=1, wings=True, bars=True, flap=None, tt=None, invisible=False, reach=None, mix=1.):
    """sit_eating_cereal on a cornice whose top is seat_y (no roof drawn by the move: the plate has it).
    reach = {lab: (plate x, y)} moves that hand to a plate point (blend mix) — e.g. up to touch the grey bar."""
    y = seat_y + I.SEAT_HEIGHT * h
    m = mv("sit_eating_cereal", k.t if tt is None else tt, x, y, h, d, wings=wings, bars=False,
           invisible=invisible, draw_roof=False)
    if reach:
        m = dict(m); m["cast"] = [dict(e) for e in m["cast"]]
        for e in m["cast"]:
            if e["who"] == "BEN":
                p = dict(e["pose"]); r = dict(p.get("reach") or {})
                ex, ey = e.get("x", x), e.get("y", y)
                for lab, pt in reach.items():
                    tgt = A.to_reach(ex, ey, e.get("h", h), pt)
                    if lab in r:
                        tgt = (lerp(r[lab][0], tgt[0], mix), lerp(r[lab][1], tgt[1], mix))
                    r[lab] = tgt
                p["reach"] = r; e["pose"] = p
    add = {}
    if flap is not None:
        add = {"BEN": {"flap": flap}}
    m = play_move(k, m, pose_add=add)
    rig = k.rigs["BEN"]
    if bars:
        KT.bars(k, rig, 9 if wings else 0, dad=0 if wings else 3)
    return rig


def roof_school_front(k):
    """Wide from the street: Ben (tiny, glowing wings, bars) on the school roof cornice eating cereal; students on
    the sidewalk film him; Rosie at the bus stop does not look up from her phone and says her line."""
    c = k.c
    for j, x in enumerate((760, 860, 1000, 1110, 1260, 1380, 1520, 1650)):     # students behind the fence line
        sc = KT.sc_at(SF, 905)
        dd = 1 if x < 980 else -1
        pose = A.merge(idle(k, dd, "shock" if j % 3 == 0 else "happy"), look=(dd * .15, -.95),
                       reach={"r" if dd > 0 else "l": (dd * .2, -.86)})
        rig = extra(k, j, x, 905, pose, sc, 1.6 + .2 * ((j * 7) % 3) / 2)
        hx, hy = rig["hands"]["r" if dd > 0 else "l"]
        box(c, hx - 7, hy - 24, 14, 24, "1d1f26", 3, 1.5); box(c, hx - 5, hy - 22, 10, 18, "9fd3ff", 2, 0)
    roof_ben(k, 900, 158, 100, 1, flap=.3 * math.sin(k.t * 5))
    sc = KT.sc_at(SF, 1050)
    act(k, "ROSIE", 520, 1050, A.merge(idle(k, 1, "neutral"), look=(.4, .7), reach={"r": (.16, -.55), "l": (.05, -.5)}), sc)
    r = k.rigs["ROSIE"]
    hx, hy = r["hands"]["r"]
    box(c, hx - 12, hy - 34, 24, 36, "1d1f26", 4, 2); box(c, hx - 9, hy - 31, 18, 28, "ffd2e6", 3, 0)


def hook_roof(k):
    """THE hook angle: Ben sits on the cornice, two wings of light, a bowl of cereal, nine bars + the grey one."""
    roof_ben(k, *HOOK_SEAT, HB, 1)


def hook_spoon(k):
    roof_ben(k, *HOOK_SEAT, HB, 1, tt=k.t + .5)


def hook_bars(k):
    """Close on the halo: the grey bar at the end pulses, empty, no label."""
    rig = roof_ben(k, *HOOK_SEAT, HB, 1, tt=1.9 + .1 * math.sin(k.t))
    hx, hy, r = rig["head"]
    y_grey = hy - r - .104 * HB + .033 * HB              # centre of the grey (last) row, right above the head
    pulse = .5 + .5 * math.sin(k.t * 3.2)
    k.post.append(lambda: halo(k.c, hx, y_grey, 110, 22, "ffffff", .3 * pulse))


# ------------------------------------------------------------------ flash-forward: the bus on the broken bridge
def bus_scene(k, angle, hazard=None, kids=True, rosie_lean=0.):
    import la_sets_city as LC
    hz = (1 if int(k.t * 2.4) % 2 else .25) if hazard is None else hazard
    LC.bridge_bus(k.c, 1290, 929, angle, roll=0, hazard=hz, shade=0)
    if kids:
        KT.bus_kids(k, 1290, 929, angle, k.t, rosie=True, rosie_lean=rosie_lean)


def ff_bus(k):
    angle = .146 + .012 * math.sin(k.t * 1.7) + .02 * ease(seg(k.p, .5, .7))
    bus_scene(k, angle)


# ------------------------------------------------------------------ drop + glide
def glide_move(x, y, h, d, flap):
    """flight's glide pose (la_moves.flight at full glide) at any path point (x, y = virtual floor under him)."""
    p = MV._stance(d, "wings", (.625, -.435), (.69, -.556), root_y=0, lean=d * 1.15,
                   face_roll=-d * 1.15 * .82, face_yaw=d * .68, flap=flap, no_shadow=True)
    p["ankles"] = {lab: MV.mx(d, (-.29 + s * .034, -.245 + s * .058)) for s, lab in zip((-1, 1), MV.labs(d))}
    return MV._ben(x, y, h, p, air=("BEN",))


def roof_launch(k):
    """He swallows, the wings flare, he pushes off the cornice and glides out over the town (gold feathers)."""
    c, u = k.c, k.u
    t_go = .95
    if u < t_go:
        roof_ben(k, *HOOK_SEAT, HB, 1, tt=k.t * .5, flap=.2 + .9 * seg(u, .2, t_go) * abs(math.sin(u * 9)))
        return
    e = ease(seg(u - t_go, 0, k.dur - t_go))
    x = HOOK_SEAT[0] + 140 + 900 * e
    y = HOOK_SEAT[1] + .3 * HB + 120 * math.sin(math.pi * min(1, e * 1.3)) - 260 * e
    m = play_move(k, glide_move(x, y, HB, 1, math.cos(k.t * 11) * .6))
    rig = k.rigs["BEN"]
    KT.bars(k, rig, 9)
    k.post.append(lambda: FX.feathers(c, rig, HB, 1, k.t, 1))


def glide_crowd(k):
    """Over the street: Ben glides left → right above the students; every phone turns to follow him."""
    c = k.c
    x = lerp(-150, 2400, k.p)
    y = 560 + 40 * math.sin(k.t * 2)
    hb_ = 170
    for j, sx in enumerate((300, 470, 650, 820, 1000, 1180, 1350, 1520, 1700, 1880, 2060)):
        dd = 1 if x > sx else -1
        sc = KT.sc_at(SF, 1010 + (j % 2) * 30)
        pose = A.merge(idle(k, dd, "shock" if j % 4 == 0 else "happy"), look=(dd * .5, -.8),
                       reach={"r" if dd > 0 else "l": (dd * .22, -.84)}, motion_yaw=dd * .5)
        rig = extra(k, j + 3, sx, 1010 + (j % 2) * 30, pose, sc, 1.6 + .1 * (j % 3))
        hx, hy = rig["hands"]["r" if dd > 0 else "l"]
        box(c, hx - 9, hy - 30, 18, 30, "1d1f26", 3, 1.5); box(c, hx - 7, hy - 27, 14, 23, "9fd3ff", 2, 0)
    play_move(k, glide_move(x, y, hb_, 1, math.cos(k.t * 10) * .5))
    rig = k.rigs["BEN"]
    KT.bars(k, rig, 9)


def glide_land(k):
    """He lands by the bus stop (dust puff), wings fold; Rosie scrolls on, not looking up."""
    c, u = k.c, k.u
    sc = KT.sc_at(SF, 1050)
    h = CA.height("BEN") * sc
    t_land = .7
    act(k, "ROSIE", 330, 1050, A.merge(idle(k, 1, "neutral"), look=(.4, .75), reach={"r": (.16, -.55), "l": (.05, -.5)}), sc)
    r = k.rigs["ROSIE"]
    hx, hy = r["hands"]["r"]
    box(c, hx - 12, hy - 34, 24, 36, "1d1f26", 4, 2); box(c, hx - 9, hy - 31, 18, 28, "ffd2e6", 3, 0)
    if u < t_land:
        e = ease(u / t_land)
        play_move(k, glide_move(lerp(-100, 600, e), 1050 - 260 * (1 - e) ** 1.5, h, 1, math.cos(k.t * 10) * .6))
    else:
        fold = ease(seg(u, t_land, t_land + .8))
        p = A.merge(idle(k, -1, "confident"), form="wings", blend=1 - .9 * fold, flap=.2 * (1 - fold), look=(-.5, .2))
        act(k, "BEN", 600, 1050, p, sc)
        age = u - t_land
        if age < .7:
            for sd in (-1, 1):
                for j in range(4):
                    px = 600 + sd * (.06 + .28 * (1 - math.exp(-age * 6)) * (1 + .25 * j)) * h
                    rr = (.025 + .012 * j + .05 * age) * h
                    c.new_path(); c.arc(px, 1050 - rr * .6, rr, 0, math.tau)
                    c.set_source_rgba(.94, .88, .78, .5 * (1 - age / .7)); c.fill()
    KT.bars(k, k.rigs["BEN"], 9)


# ------------------------------------------------------------------ flash-forward: DAD CALLING → DECLINE (insert)
def duvet(c, t):
    gradient(c, 0, 0, 2400, 1350, "24305a", "151c38")
    for j in range(9):
        line(c, [(-100, 150 + j * 150 + 30 * math.sin(j)), (800, 120 + j * 150), (1700, 180 + j * 150 + 20 * math.cos(j)),
                 (2500, 140 + j * 150)], "2e3b6b", 18, .6)
    halo(c, 1200, 640, 820, 560, "7aa8ff", .22)


def ff_decline(k):
    c, p = k.c, k.p
    duvet(c, k.t)
    buzz = 6 * math.sin(k.t * 70) * (1 - seg(p, .4, .55))
    cx, cy = 1200 + buzz, 690
    w, hh = 520, 1000
    c.save(); c.translate(cx, cy); c.rotate(-.06); c.translate(-cx, -cy)
    box(c, cx - w / 2 + 14, cy - hh / 2 + 22, w, hh, "0a0d18", 60, 0)           # shadow
    r = KT.phone_body(c, cx, cy, w, hh, sleeve=False)
    sx, sy, sw, sh = r
    dk = seg(p, .45, .95)
    KT.call_screen(c, r, k.t, decline_k=dk)
    # Ben's thumb (blue sleeve from the lower right) slides from ACCEPT to DECLINE
    tx = lerp(sx + sw * .73, sx + sw * .27, ease(seg(p, .3, .62)))
    ty = sy + sh * .82
    reach = ease(seg(p, 0, .3))
    bx, by = lerp(cx + 900, tx + 80, reach), lerp(cy + 900, ty + 120, reach)
    arm = [(bx + 900, by + 1100), (bx + 330, by + 300), (bx + 70, by + 70)]
    line(c, arm, "1d5fa8", 236); line(c, arm, "2879dc", 220)                    # blue hoodie sleeve
    line(c, [(bx + 120, by + 135), (bx + 200, by + 60)], "1d5fa8", 30)        # cuff
    oval(c, bx + 40, by + 40, 105, 92, "1b1820", 4)                           # hand
    tx, ty = lerp(bx + 10, tx + 6, reach), lerp(by + 10, ty + 8, reach)       # thumb grows out of the hand
    line(c, [(bx + 10, by + 10), (tx, ty)], "1b1820", 70)            # thumb on the glass
    oval(c, tx, ty, 38, 40, "1b1820", 0, 1, out=False)
    c.restore()
    halo(c, cx, cy, 700, 800, "9fc4ff", .12)


# ------------------------------------------------------------------ flash-forward: the live news + the bars crack
def ff_news(k):
    c, p = k.c, k.p
    x, y, w, h = 160, 110, 2080, 1130
    KT.set_picture(c, "river_bridge:storm", x, y, w, h, (300, 200, 2000, 1086))
    import la_sets_city as LC
    LC.rain(c,k.t)
    KT.rain_screen(c, k.t, 120, .25)
    n = 300 + (2100 - 300) * ease(seg(p, .1, .9))
    viewers = f"{n / 1000:.1f} MILLION WATCHING" if n >= 1000 else f"{int(n)}K WATCHING"
    KT.tv_frame(c, x, y, w, h, True, k.t, "COPY KID — LIVE", ticker="BREAKING: SCHOOL BUS ON THE RIVER BRIDGE",
                viewers=viewers, breaking=True)


def ff_crack(k):
    """Ben in the rain on the bridge, every form at once; the bars over his head crack one by one."""
    sc = 1.0
    p = A.merge(KT.idle(k, 1, "shock"), form="final", blend=1, flap=.6 * math.sin(k.t * 9),
                motion_yaw=.5, reach={"l": (.3, -.5), "r": (.42, -.6)})
    rig = act(k, "BEN", 1150, 929, p, sc)
    age = .03 + .17 * seg(k.p, .1, .95)
    KT.bars(k, rig, 9, shatter=age)


# ------------------------------------------------------------------ overlay / camera
def overlay(c, shot, u, t, camera):
    a = shot.action
    if a in FLASH:                                       # cold flash-forward look
        c.set_source_rgba(.55, .7, 1, .10); c.paint()
    if a in ("ff_bus", "ff_crack"):
        KT.rain_screen(c, t)
        KT.lightning_flash(c, u, (.35,) if a == "ff_bus" else (1.1,))


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a == "glide_crowd":
        cam = dict(cam); cam["cx"] = lerp(500, 1900, ease(p)); cam["cy"] = 600
    if a == "roof_launch":
        e = ease(seg(u - .95, 0, shot.duration - .95))
        cam = dict(cam); cam["cx"] = lerp(1100, 1650, e); cam["cy"] = lerp(520, 420, e)
    if a == "ff_bus":
        cam = CM.handheld(cam, u, 4)
    if a == "roof_school_front":                       # starts ON Ben (roof), tilts down to Rosie as she speaks
        e = ease(seg(u, .15, 1.25))
        cam = dict(cam); cam["z"] = lerp(1.3, .98, e) * (1 + .02 * p); cam["cy"] = lerp(420, 610, e); cam["cx"] = lerp(900, 960, e)
    return cam


ACT = dict(roof_school_front=roof_school_front, hook_roof=hook_roof, hook_spoon=hook_spoon, hook_bars=hook_bars,
           ff_bus=ff_bus, roof_launch=roof_launch, glide_crowd=glide_crowd, glide_land=glide_land,
           ff_decline=ff_decline, ff_news=ff_news, ff_crack=ff_crack)
