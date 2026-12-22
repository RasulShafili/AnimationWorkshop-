"""People of the stopped world. Everybody runs on WORLD time: when the world stops they hang exactly in the pose they had, when it goes on they
go on from there: no jump, no second set of poses. Stopped people are cached pictures (cheap), moving ones are drawn live.

    crowd = CR.Crowd("street", CR.rows("street", zs=(5.2, 6.8, 8.6), x0=-4, x1=4), "street", seed=3, w0=clock.wt(t_stop))
    y     = CR.between("street", 5.2, 6.8)                    # floor row where Ben runs between the two rows
    sc.draw(c, t, clock, still=crowd.items(clock.wt(t)), movers=[(y, ben)])
    seats = CR.Seated("arena_stand", spots, mood="gasp", w0=...)        # same items(); spots from stand_spots() of the set
    grass = CR.Grass("arena", ben=80, rosie=50)                    # rescued people in chair pose; grass.items(wt - wt_snap)
    CR.carry(c, "BEN", victim, x, floor, scale, t, d, stopped)           # Ben in colour, the carried one violet
w0 = the world second at which the poses of KINDS are reached (the moment of the stop). gone = indices already carried away."""
import math
import random
from collections import OrderedDict

import cairo
import lp_world as LP
import la_acting as A
import la_cast as C
import la_moves as M
import la_moves_extra as X

# caught in the middle of something: (move, second of the move)
KINDS = {
    "street": [("walk", .14), ("phone_text", .2), ("walk", .62), ("talk", .35), ("run", .30), ("drink", 1.3), ("wave", .12), ("walk", .40), ("phone_call", .4), ("laugh", .3), ("carry", .3),
               ("point", .3), ("eat", .9), ("look_around", 1.2), ("walk", .88), ("film_phone", .5), ("read", .3), ("think", .4), ("sad_walk", .5), ("clap", .15)],
    "arena": [("look_up", .4), ("point", .2), ("run_scared", .12), ("cower", .3), ("film_phone", .5), ("surprised", .6), ("run_scared", .38), ("hands_on_head", .4), ("drink", 1.3), ("cheer", .3),
              ("run_scared", .24), ("shout", .5), ("look_up", 1.4), ("clap", .2), ("run_scared", .50)],
    "race": [("sprint", .08), ("sprint", .19), ("sprint", .30), ("sprint", .02), ("sprint", .25), ("sprint", .14), ("sprint", .36)],
    "cheer": [("cheer", .1), ("clap", .2), ("cheer", .5), ("laugh", .3), ("fist_pump", .3), ("film_phone", .4), ("cheer", .9), ("point", .1), ("wave", .3)],
    "school": [("laugh_at", .3), ("laugh", .2), ("talk", .4), ("clap", .2), ("phone_text", .3), ("laugh", .55), ("point", .2), ("whisper", .5), ("cheer", .3), ("shrug", .5)],
}
MOODS = dict(gasp=("gasp", "scared", "gasp", "watch", "gasp", "film", "scared", "gasp"), race=("watch", "cheer", "smile", "clap", "watch", "film", "smile", "cheer"),
             laugh=("laugh", "laugh", "point", "smile", "laugh", "clap"), cheer=("cheer", "clap", "cheer", "laugh", "film", "cheer", "smile"), watch=("watch", "smile", "watch", "bored", "watch", "film"))
CACHE_MB = 70
_cache, _bytes = OrderedDict(), [0]


class _norec:
    """frozen pictures are not people for Motion QA (they do not move on purpose)"""
    def __enter__(self):
        self.mq = C._mq()
        self.rec = getattr(self.mq, "_rec", None) if self.mq else None
        if self.rec is not None:
            self.mq._rec = None

    def __exit__(self, *a):
        if self.rec is not None:
            self.mq._rec = self.rec


def _zoom(c):
    a, b = c.user_to_device_distance(1, 0)
    return max(.2, math.hypot(a, b))


def seen(c, x, y, h, up=1.5, down=.3, side=1.1):
    """False = completely outside the picture: do not draw (and do not fill the sprite caches) for nothing. Pixels stay the same."""
    a, b, a1, b1 = c.clip_extents()
    return x + side * h > a and x - side * h < a1 and y + down * h > b and y - up * h < b1


def picture(c, key, x, y, h, fn, up=1.45, down=.22, side=1.05):
    """fn(c) painted once around (x, y) and then blitted; h = px height; the picture has the sharpness of the camera of now (10 % steps)"""
    if not seen(c, x, y, h, up, down, side):
        return
    z = 1.10 ** math.ceil(math.log(_zoom(c), 1.10))
    k = key + (round(z, 2),)
    if k not in _cache:
        w_, h_ = int(2 * side * h * z) + 4, int((up + down) * h * z) + 4
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w_, h_)
        g = cairo.Context(sf); g.translate(w_ / 2, up * h * z); g.scale(z, z); g.translate(-x, -y)
        with _norec():
            fn(g)
        _cache[k] = sf, w_ / 2, up * h * z
        _bytes[0] += w_ * h_ * 4
        while _bytes[0] > CACHE_MB * 1e6 and len(_cache) > 1:
            old = _cache.popitem(last=False)[1][0]; _bytes[0] -= old.get_width() * old.get_height() * 4
    _cache.move_to_end(k)
    sf, ax, ay = _cache[k]
    c.save(); c.translate(x, y); c.scale(1 / z, 1 / z); c.set_source_surface(sf, -ax, -ay); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()


# ------------------------------------------------------------------ places
def rows(key, zs, x0, x1, step=1.35, jitter=.22, seed=0, skip=(), dz=.12):
    """standing places in depth rows, far to near. zs = metres from the lens per row; x0..x1 metres (number, or fn(z)); every second row is
    shifted half a step, so nobody hides behind the one in front. skip = [(xm, z, r)] keep free."""
    rnd, out = random.Random(seed), []
    for r, z in enumerate(sorted(zs, reverse=True)):
        a, b = (q(z) if callable(q) else q for q in (x0, x1))
        n = max(1, int((b - a) / step))
        st = (b - a) / n
        for i in range(n):
            xm, zz = a + (i + (.72 if r % 2 else .28)) * st + rnd.uniform(-1, 1) * jitter * st * .6, z + rnd.uniform(-dz, dz)
            if any(math.hypot(xm - q[0], zz - q[1]) < q[2] for q in skip):
                continue
            x, y = LP.pt(key, xm, zz)
            out.append(dict(x=x, y=y, row=r, i=i, xm=xm, z=zz, m=LP.cam(key).pz(zz)))
    return out


def between(key, z1, z2):
    """screen floor row half way between two rows of people"""
    return LP.pt(key, 0, (z1 + z2) / 2)[1]


# ------------------------------------------------------------------ standing people
class Crowd:
    """one move and one phase per person; stop and go share the clock"""
    def __init__(self, key, spots, kind="street", seed=0, w0=0., people=None, d=None, ages=("teen", "adult", "elder", "kid"), wear=None, face=None):
        rnd = random.Random(seed * 101 + 7)
        n, do = len(spots), KINDS[kind] if isinstance(kind, str) else kind
        names = [people[i % len(people)] for i in range(n)] if people else [w for j in range(-(-n // 40)) for w in C.crowd(min(40, n), seed + j, ages)][:n]
        st = rnd.randrange(len(do))
        self.w0, self.id = w0, (object(),)
        self.people = []
        for i, (s, who) in enumerate(zip(spots, names)):
            mv, t0 = do[(st + i) % len(do)]
            m = s.get("m") or LP.ppm(key, s["y"])
            dd = d or (1 if face is not None and s["x"] < face else -1 if face is not None else rnd.choice((1, -1)))
            self.people.append(dict(s, who=who, i=i, move=mv, t0=t0, d=s.get("d", dd), scale=m / C.PPM, H=C.height(who, m / C.PPM), wear=wear))

    def one(self, c, q, wt, stopped=False, k=0.):
        t = q["t0"] + wt - self.w0
        if t < 0 and not M.MOVES[q["move"]].loop:
            t = 0.
        elif t < 0:
            t += math.ceil(-t / M.MOVES[q["move"]].dur) * M.MOVES[q["move"]].dur
        t0 = q["t0"] + (t - (q["t0"] + wt - self.w0))                    # travel is measured from the place of the stop
        mv = M.MOVES[q["move"]]
        x = q["x"]
        if mv.travel:
            x += q["H"] * (M.pose(q["move"], t, q["d"], q["who"]).get("travel", 0.) - M.pose(q["move"], t0, q["d"], q["who"]).get("travel", 0.))
        if not -q["H"] < x < LP.W + q["H"]:
            return
        fn = lambda c: M.draw(c, q["move"], q["who"], x, q["y"], t, q["d"], q["scale"], props=bool(mv.prop), travel=False, wear=q["wear"])
        if stopped:
            picture(c, self.id + (q["i"], round(t, 3)), x, q["y"], q["H"], fn)
        else:
            fn(c)

    def items(self, wt, stopped=True, gone=()):
        """still=... of Scene.draw. stopped=clock.stopped(t): True = cached pictures, False = live figures (same pose)"""
        return [(q["y"], lambda c, q=q: self.one(c, q, wt, stopped)) for q in self.people if q["i"] not in gone]


# ------------------------------------------------------------------ seated people
class Seated:
    """People in the stand. spots = bleacher_spots / stand_spots of the set: dict(x, y = the step, h = 1.40 m in px, row)."""
    def __init__(self, key, spots, mood="race", seed=0, fill=.9, w0=0., ages=("teen", "adult", "elder", "kid"), people=None):
        rnd = random.Random(seed * 77 + 5)
        spots = [s for s in spots if rnd.random() < fill]
        names = [people[i % len(people)] for i in range(len(spots))] if people else C.crowd(40, seed, ages)
        md = MOODS[mood] if isinstance(mood, str) else mood
        prev = None
        self.people, self.w0 = [], w0
        for i, s in enumerate(spots):
            st = md[rnd.randrange(len(md))]
            if st == prev:
                st = md[rnd.randrange(len(md))]
            prev = st
            who = names[(i * 7) % len(names)]
            self.people.append(dict(s, who=who, i=i, state=st, off=rnd.random() * 9, d=1 if s["x"] < 1200 else -1, H=s["h"] * M.SOFA_SEAT("BEN") / M.SOFA_SEAT(who)))

    def items(self, wt, stopped=True, gone=(), state=None):
        """state = name for all (the moods change when he comes last...), else everybody keeps his own"""
        by = OrderedDict()
        for q in self.people:
            if q["i"] not in gone:
                by.setdefault(round(q["y"]), []).append(q)
        return [(y, lambda c, ps=ps: [self._one(c, q, wt, state) for q in ps]) for y, ps in sorted(by.items())]

    def _one(self, c, q, wt, state):
        if not seen(c, q["x"], q["y"], q["H"]):
            return
        z = _zoom(c)                                                       # the library picture is made for h px: ask for the real size on screen
        c.save(); c.translate(q["x"], q["y"]); c.scale(1 / z, 1 / z)
        A.member(c, q["who"], state or q["state"], 0, 0, q["H"] * z, q["off"] + wt - self.w0, True, q["d"])
        c.restore()


# ------------------------------------------------------------------ the rows on the grass
class Grass:
    """The rescued people, still in the shape of a sitter. Ben's part (from xb) stands crooked, Rosie's part (from xr) in neat pairs: the clue.
    items(wt): wt <= 0 stopped; from 0 on they fall on their bottoms (.42 s) and look around."""
    def __init__(self, key, ben=None, rosie=None, xb=None, xr=None, zs=None, seed=0):
        rnd = random.Random(seed + 31)
        high = LP.S.parse(LP.resolve(key)[0])[2] == "high"
        if ben is None: ben = 40 if high else 8
        if rosie is None: rosie = 30 if high else 8
        extent = 7.5 if high else 4.1
        xb = xb or (-extent, -.6)
        xr = xr or (.6, extent)
        zs = zs or ((10.6, 16.3) if high else (4.18, 4.86))
        self.people = []
        names = C.crowd(40, seed + 2, ("teen", "adult", "elder", "kid"))

        def add(xm, z, d, neat):
            x, y = LP.pt(key, xm, z); m = LP.cam(key).pz(z); who = names[len(self.people) * 11 % 40]
            self.people.append(dict(x=x, y=y, who=who, d=d, scale=m / C.PPM, H=C.height(who, m / C.PPM), i=len(self.people), neat=neat, lag=rnd.random() * .12,
                                    emo=rnd.choice(("shock", "scared", "shock", "happy")), roll=0. if neat else rnd.uniform(-.10, .10)))
        for n, (a, b), neat in ((ben, xb, False), (rosie, xr, True)):
            if not n:
                continue
            nr = max(1, round(math.sqrt(n * (zs[1] - zs[0]) / (b - a) * .9)))
            per = math.ceil(n / nr)
            if neat and per % 2:
                per += 1
                nr = math.ceil(n / per)
            for r in range(nr):
                z = zs[1] - (zs[1] - zs[0]) * r / max(1, nr - 1)
                for i in range(min(per, n - r * per)):
                    if neat:                                                 # pairs face to face, one ruler line
                        g = (b - a) / math.ceil(per / 2)
                        add(a + (i // 2 + .5) * g + (-.21 if i % 2 == 0 else .21) * g * 1.05, z, 1 if i % 2 == 0 else -1, True)
                    else:
                        add(a + (i + .5) * (b - a) / per + rnd.uniform(-.12, .12), z + rnd.uniform(-.07, .07), rnd.choice((1, 1, -1)), False)

    def items(self, wt=0., n=None):
        """n = only the first n people are there already (the row grows)"""
        ps = self.people[:n] if n is not None else self.people
        return [(q["y"], lambda c, q=q: self._one(c, q, wt)) for q in ps]

    def _one(self, c, q, wt):
        t = min(0., wt) if wt <= 0 else max(0., wt - q["lag"])
        def fn(c):
            c.save()
            if q["roll"] and t <= 0:
                c.translate(q["x"], q["y"]); c.rotate(q["roll"]); c.translate(-q["x"], -q["y"])
            M.draw(c, "chair_pose", q["who"], q["x"], q["y"], t, q["d"], q["scale"], emo=q["emo"], props=False)
            c.restore()
        picture(c, ("grass", q["i"], q["who"], round(q["H"], 2), q["emo"], q["roll"], q["d"]), q["x"], q["y"], q["H"], fn) if t <= 0 else fn(c)


# ------------------------------------------------------------------ carried
def carry(c, hero, victim, x, floor, scale, t, d=1, stopped=True, gait="run", **kw):
    """Ben or Rosie carries one person. Bigger than about .8 of the carrier: on the back, shoes drag (carry_heavy); smaller: stiff under the arms.
    The carried one is violet while the world stands. Paint it as a MOVER. Returns the rigs (rigs['travel'] in px for gait run / walk)."""
    big = C.height(victim) >= .97 * C.height(hero)
    name = "carry_heavy" if big else "carry_under"
    return A.pair(c, name, x, floor, t, d, scale, who=(hero, victim), gait=gait, stiff=stopped, **kw)
