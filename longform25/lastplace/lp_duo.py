"""Last Place: helpers for the sibling chapters (c07, c08), on top of lp_kit. Written by lpD.
    f = q.Frame(s); D.act(f, "BEN", "jog", D.st(4.6, .2), active=True)       # anybody, any place, own clock
    D.duo(f, "carry_heavy", ("ROSIE", D.BIGMAN), D.st(4.6, 1.), gait="jog")  # two people, clothes and medal from the wardrobe
    D.stand(f, 130)                                                          # frozen rows after 130 rescues (whole rows empty)
Places: st(z, xm) concourse of the stand, tier(k, xm) row k of the stand, lane(n, xm, var) a lane of the arena, g(key, xm, z)."""
import math
from functools import lru_cache

import cast as W_
import la_acting as A
import la_cast as C
import la_moves as M
import la_moves_extra as X
import la_objects as OB
import la_fx as FX
import la_fx_extra as XF
import lp_crowd as CR
import lp_kit as q
import lp_sets_arena as B
import lp_world as LP

LAST = {}                                              # head of the last painted rig per name, for bubbles drawn in overlay()
BIGMAN = "X325:adult:m"                                 # = HOTDOG of cast.py: the man who keeps his hot dog
DANGLE = ("start_block", "pant", "crawl", "jog_low", "cower")
STAND = "arena_stand:stop+withhole"
SUIT = dict(outfit="suit", top="6b5a48")


def V(cx, cy, w):
    """camera tuple: picture w plate px wide, centred on (cx, cy)"""
    return cx, cy, 1920 / w


def ease(a, b, t):
    u = max(0., min(1., (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def g(key, xm, z, h=0.):
    return LP.at3(key, xm, z, h)


def st(z, xm):
    return g(STAND, xm, z)


def tier(k, xm):
    z, h = B.t_row(k)
    return g(STAND, xm, z + .12, h)


def lane(n, xm, var="", h=0.):
    return g("arena:night" + ("+" + var if var else ""), xm, B.lane_z(n, var), h)


def shift(p, dx=0., dy=0.):
    return dict(p, x=p["x"] + dx, floor=p["floor"] + dy)


def travel(who, gait, t, d=1):
    """metres the gait has gone after t seconds"""
    who = W_.IDS.get(who, who)
    return abs(M.pose(gait, max(0., t), 1, who)["travel"] - M.pose(gait, 0., 1, who)["travel"]) * C.height(who, 1.) / C.PPM


def act(f, name, move, at_, t=None, d=1, active=False, over=None, hold=None, bubble=None, layer=0, trail=0, after=None, key=None, seat=None, mouth=True, **kw):
    """p = dict(x, floor, scale). active = own time and colour (Ben, Rosie). t = clock of the move. after(c, rig) = extra drawing on him."""
    t = (f.t if active else f.wt) if t is None else t
    p_ = at_
    if seat:                                            # hip height in metres above his step
        kw["seat"] = (p_["x"], p_["floor"] - seat * p_["scale"] * C.PPM)
    face = f.s._face(name, over) if mouth else over
    dangle = name == "BEN" and move in DANGLE and W_.STATES[f.lid]["medal"] == "over"
    if dangle:
        kw["state"] = {**(kw.get("state") or {}), "medal": "off"}

    def one(c, u, pp=p_):
        r = q.actor(c, name, move, pp["x"], pp["floor"], u, d, pp["scale"], f.lid, over=face, **kw)
        if hold:
            kind, hand, *a = hold
            q.prop(c, kind, *r["hands"][hand], C.PPM * pp["scale"], a[0] if a else "", u, d, a[1] if len(a) > 1 else 0.)
        return r

    def paint(c):
        r = one(c, t)
        if dangle:                                      # bent over: it hangs straight down from the neck
            (a, b), h = r["collar"], r["h"]
            m = a + d * .02 * h, b + .135 * h
            q.line(c, [(a - .03 * h, b - .01 * h), m, (a + .03 * h, b - .01 * h)], "91432b", .011 * h)
            q.medal(c, *m, h * .115)
        if after:
            after(c, r)
        r["d"] = bubble if bubble is not None else d
        f.s.rigs[key or name] = r
        LAST[name] = r["head"]
    (f.movers if active else f.still).append((p_["floor"] + layer, paint))


def go(f, name, p, t0=0., d=1, gait="run", active=False, trail=False, phase=0., t=None, **kw):
    """runs or walks from p from second t0 on; feet travel with the ground. Returns the place where he is now."""
    t = (f.t if active else f.wt) if t is None else t
    m = p["scale"] * C.PPM
    at = lambda u: shift(p, d * m * (travel(name, gait, phase + u) - travel(name, gait, phase)))
    u = max(0., t - t0)
    now = at(u)
    if trail and u > .05:
        def ghosts(c):
            X.after_images(c, lambda c, v: q.actor(c, name, gait, at(max(0., v))["x"], p["floor"], phase + max(0., v), d, p["scale"], f.lid), u, n=min(3, int(u / .07)))
        f.movers.append((p["floor"] - .5, ghosts))
    act(f, name, gait, now, phase + u, d, active, heat=trail and name == "BEN", **kw)
    return now


def wear(name, lid, **more):
    who, w, state = W_.wardrobe(name, lid)
    return who, {**w, **more}, state


def duo(f, pair, who, p, t=None, d=1, active=True, clothes=None, faces=None, after=None, layer=0, medal=False, **kw):
    """two people of la_acting in the clothes of this film. faces = {name: dict(emo=, mouth=, look=)}. rigs under the film names."""
    t = f.t if t is None else t
    ids, ws = [], {}
    for n in who:
        i, w, state = wear(n, f.lid)
        w.update((clothes or {}).get(n, {}))
        o = dict((faces or {}).get(n, {}))
        line = f.s.shot.line
        if line["who"] == n and f.s.shot.dialogue:
            from filmkit import core
            m = core.speaking(f.s.shot, f.s.t)
            if m:
                o["mouth"] = m
        ids.append(i); ws[i] = {**w, **o}

    def paint(c):
        r = A.pair(c, pair, p["x"], p["floor"], t, d, p["scale"], who=tuple(ids), wear=ws, **kw)
        for n, i in zip(who, ids):
            if i in r:
                r[i]["d"] = d
                f.s.rigs[n] = r[i]
                LAST[n] = r[i]["head"]
        if medal and "BEN" in r:
            hang(c, r["BEN"])
        if after:
            after(c, r)
    (f.movers if active else f.still).append((p["floor"] + layer, paint))


def hang(c, r):
    """the cardboard medal on a rig that lp_kit.actor did not draw"""
    h, (a, b), (u, v) = r["h"], r["collar"], r["hip"]
    m = (.57 * a + .43 * u, .57 * b + .43 * v)
    q.line(c, [(a - h * .065, b), m, (a + h * .065, b)], "91432b", .011 * h)
    q.medal(c, *m, h * .126)


# ------------------------------------------------------------------ the rows of the stand
@lru_cache(1)
def _seated():
    return CR.Seated(STAND, B.near_spots(), "gasp", seed=8)          # the same people as in shots_c01.seats


LEVEL = {0: 0, 40: 10, 70: 16, 130: 26, 150: 45, 180: 78, 200: 101}    # 130 = GONE of shots_c01 (the cold open is this moment)


def gone(count, extra=()):
    """indices of the near rows that are empty after `count` rescues; sets grow, nobody comes back"""
    return {s["i"] for s in _seated().people if (s["i"] * 37) % 100 < LEVEL[count] and (count > 130 or s["i"] < 200)} | set(extra)


@lru_cache(1)
def _walkers():
    spots = [dict(zip("xy", LP.pt(STAND, x, z)), xm=x, z=z, m=LP.cam(STAND).pz(z), d=d) for x, z, d in ((-4.75, 6.5, 1), (-1.95, 6.45, 1), (1.7, 6.5, -1), (4.6, 6.45, -1))]
    return CR.Crowd(STAND, spots, [("point", .5), ("film_phone", .5), ("look_up", .4), ("hands_on_head", .4)], seed=5)


def stand(f, count, keep=(), state=None, live=False, walkers=(), cull=False):
    """rows of the stand. keep = [(k, xm, r)]: free seats for named people. walkers = which of the four standing people of the cold open are still here."""
    ps = _seated()
    away = gone(count, [s["i"] for s in ps.people for k, xm, r in keep if s["k"] == k and abs(s["xm"] - xm) < r])
    if cull:
        # Skip completely invisible rows before Scene.one allocates a full-frame tint mask.
        away.update(s["i"] for s in ps.people
                    if not CR.seen(f.s.c, s["x"], s["y"], s["H"]))
    f.still.extend(ps.items(f.wt if live else 0., not live, away, state))
    if walkers:
        f.still.extend(_walkers().items(0., True, [i for i in range(4) if i not in walkers]))


def rows(f, b, r, elapsed=0., mood=None):
    """arena +high: the first b of Ben's half and r of Rosie's half sit on the grass, their seats are empty (any numbers)"""
    f.options["hide"] = (*f.options.get("hide", ()), "block")
    seats, row = q._arena(f.key)
    away = [*range(b), *range(100, 100 + r)]
    f.still.extend(seats.items(elapsed, elapsed <= 0, away, state=mood))
    f.still.extend((p["y"], lambda c, p=p: row._one(c, p, elapsed)) for p in (row.people[i] for i in away))


@lru_cache(1)
def _block():
    return CR.Seated("arena:stop+withhole", B.block_spots(""), "gasp", 904, 1., people=W_.ARENA)


def block(f, count):
    """arena seen from the grass (no +high): the 200 seats under the roof after `count` rescues"""
    b, r = q.SAVED[count]
    f.options["hide"] = (*f.options.get("hide", ()), "block")
    f.still.extend(_block().items(0., True, [*range(b), *range(100, 100 + r)]))


def seat_of(i):
    seats, _ = q._arena("arena:stop+high+withhole")
    return seats.people[i]


def grass_of(i):
    _, row = q._arena("arena:stop+high+withhole")
    return row.people[i]


# ------------------------------------------------------------------ small drawings
def popcorn(c, x, y, m, seed=1, n=16):
    """a bag that was dropped and its corn, hanging in the air"""
    import random
    rnd = random.Random(seed)
    q.rect(c, x - .07 * m, y - .02 * m, .14 * m, .20 * m, q.CRIM)
    for i in (-1, 1):
        q.rect(c, x + i * .035 * m - .012 * m, y - .02 * m, .024 * m, .20 * m, "fff8e6")
    for i in range(n):
        a, r = rnd.uniform(-2.7, -.5), rnd.uniform(.05, .34) * m
        q.oval(c, x + r * math.cos(a), y + r * math.sin(a) * 1.1, .024 * m, .02 * m, "fff1b8", 1)


def sweat(c, r, t, n=6, back=False):
    """drops that stay hanging where he shook them off"""
    x, y, z = r["head"]
    for i in range(n):
        a = 2.399 * i + .4
        k = 1.35 + .22 * (i % 3)
        u, v = x + z * k * math.cos(a) * 1.15, y - z * .2 + z * k * math.sin(a) * .7
        q.oval(c, u, v, z * .05, z * .075, "d8f3ff", max(1, z * .012))


def bow(c, r, col=None):
    """Rosie's bow on both shoes"""
    for u, v in r["ankles"].values():
        k = r["h"] * .0042
        c.save(); c.translate(u + r.get("d", 1) * r["h"] * .02, v - r["h"] * .004); c.scale(k, k)
        q._bow(c, 0, 0)
        c.restore()


def bubble(c, shot, t, camera, who_rig=None, tip=None, at=(960, 170), size=40):
    """speech bubble in a shot that is not marked as dialogue (an insert while she goes on talking)"""
    import ifnlib as I
    from filmkit import core
    line = shot.line
    if t < line["t0"]:
        return
    vis, _ = core._aligned_visible(line, t)
    if vis:
        I.bubble(c, line["text"], vis, *at, tip or (at[0], -60), 9, size, 475)


def back(f, name, p, t=None, active=True, pose=None, layer=0, key=None, after=None, **more):
    """somebody seen from behind (over the shoulder shots)"""
    t = f.t if t is None else t
    who, w, _ = wear(name, f.lid, **more)

    def paint(c):
        po = M.pose("idle", t, 1, who)
        if pose:
            po.update(pose(po) if callable(pose) else pose)
        r = C.draw(c, who, p["x"], p["floor"], po, t, p["scale"], view="back", **w)
        if after:
            after(c, r)
        f.s.rigs[key or name] = r
    (f.movers if active else f.still).append((p["floor"] + layer, paint))
