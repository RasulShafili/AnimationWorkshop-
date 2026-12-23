"""Say No, harbour 4/4: the module the film imports. Read HARBOUR.md first.

    import sn_harbour as HB
    HB.play(s, water="chin", wave=.8, crowd="smile_wave", things=[HB.omar(s, "pole"), HB.boat(s, -2.6, act="reach", hand="omar")])

keys: harbour:storm (wide), harbour:storm+rock, +boat, +wall, +fishing; light day dusk storm sunrise (morning) night."""
from sn_harbour_crowd import *
from sn_harbour_crowd import _fill, _path

import la_acting as A
import la_objects as OB
from PIL import Image

K_ = C
VIEW_NAMES = tuple(VIEWS)
CALM = dict(day=.14, sunrise=.10, dusk=.24, night=.2, storm=.85)          # wave, when the shot does not say it
WATER = dict(day=0., sunrise=0., dusk=.05, night=.2, storm=.80)


def resolve(key):
    """harbour:storm+rock -> sn_harbour_rock:storm"""
    base, *opts = key.split("+")
    name, _, tod = base.partition(":")
    if name.startswith("sn_harbour_"):
        view = name[11:]
    elif name in ("harbour", "harbor"):
        view = next((o for o in opts if o in VIEWS), "wide"); opts = [o for o in opts if o not in VIEWS]
    else:
        raise KeyError(f"{key!r} is not a harbour key; views: {', '.join(VIEWS)}")
    if view not in VIEWS:
        raise KeyError(f"harbour has no view {view!r}: {', '.join(VIEWS)}")
    tod = ALIAS_TOD.get(tod, tod or "storm")
    if tod not in LIGHT:
        raise KeyError(f"harbour has no light {tod!r}: {', '.join(LIGHT)}")
    return "+".join([f"sn_harbour_{view}:{tod}"] + opts)


def is_harbour(key):
    return key.startswith(("harbour", "harbor", "sn_harbour"))


def camera(key, name="medium"):
    """(cx, cy, zoom) for filmkit. names: wide medium close + rock/omar/head/crowd/boat/ben/rows/rosie/two ..., see HARBOUR.md"""
    return SL.camera(resolve(key), name)


# ------------------------------------------------------------------ painter
def _surf(im):
    a = np.asarray(im).astype(np.uint16); al = a[..., 3:4]
    out = np.empty(a.shape, np.uint8, "C"); out[..., :3] = (a[..., 2::-1] * al + 127) // 255; out[..., 3] = a[..., 3]
    return cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)


_CROWD = {}


def crowd_of(n=300, rows=6, seed=2):
    k = n, rows, seed
    if k not in _CROWD:
        _CROWD[k] = Crowd(*k)
    return _CROWD[k]


class Frame:
    """what a thing painter gets: f.lens, f.sea, f.tod, f.t, f.view"""


class Harbour:
    def __init__(self, key):
        self.key = resolve(key); self.view, self.tod = self.key.split("+")[0][11:].split(":")
        d, meta = R._meta(self.key); self.s = {}
        for k in ("sky", "clouds", "hills", "town"):
            if k in meta["order"]:
                im = Image.open(d / f"{k}.png").convert("RGBA"); bb = im.getbbox() or (0, 0, 1, 1); self.s[k] = _surf(im.crop(bb)), bb[0], bb[1]

    def blit(self, c, k, dx=0., dy=0.):
        if k in self.s:
            sf, x, y = self.s[k]; c.set_source_surface(sf, x + dx, y + dy); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()

    def frame(self, t=0., water=None, wave=None, eye=None, calm=None):
        f = Frame()
        f.view, f.tod, f.t = self.view, self.tod, t
        f.water = WATER[self.tod] if water is None else water(t) if callable(water) else water
        f.wave = CALM[self.tod] if wave is None else wave(t) if callable(wave) else wave
        lev = tide(f.water)
        f.lens = Lens(self.view, lev, eye(t) if callable(eye) else eye)
        f.sea = Sea(lev, f.wave, t, [(POLE_X - .1, ROCK_D + .4, 1.25)] if calm is None else calm)
        return f

    def draw(self, c, t=0., water=None, wave=None, crowd=None, things=(), eye=None, rows_=6, people=300, helpers=None, rock_=True, rain_=None, lamps=1., wind=None, movers=(), calm=None, sails=None):
        """water: 0..1 or name; wave 0..1; crowd: state or cues; things: from omar() / boat() / ben() / rosie() ...; eye: camera height in m (number or
        fn(t)); rows_ = how many rows of the crowd; helpers = seconds since the rescue boats left; movers = [(d, fn(c))]"""
        if calm is None and any(getattr(q, "calm", None) for q in things):       # a swimmer: low waves at his face
            calm = [q.calm for q in things if getattr(q, "calm", None)]
        f = self.frame(t, water, wave, eye, calm); lens, sea, tod = f.lens, f.sea, f.tod
        if crowd is None:
            crowd = "smile_wave" if tod == "storm" else "none"
        c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
        self.blit(c, "sky")
        dx = t * (26. if tod == "storm" else 7.) % W if wind is None else t * wind % W
        for o in (0, -W):
            self.blit(c, "clouds", dx + o, .4 * lens.dy)
        if tod == "storm":                                        # a far flash behind the clouds every 7 s, soft in and out
            u = (t + 1.5) % 7.
            if u < .5:
                a = .20 * math.sin(math.pi * u / .5) * (.6 + .4 * math.sin(u * 40)); c.set_source_rgba(.75, .85, 1., a); c.rectangle(-60, -60, W + 120, lens.yv + 80); c.fill()
        self.blit(c, "hills", 0, lens.dy)
        zf = 60. if lens.v.look == "town" else 420.
        yh = lens.yv; rect(c, -60, yh, W + 120, H + 300, hexmix(LIGHT[tod]["sea"][1], LIGHT[tod]["haze"], .5))
        items = [(z, 0, fn) for z, fn in rows(c, lens, sea, tod)]
        if lens.v.look == "town":
            items.append((lens.z(0) + .8, 1, lambda c: self._wall(c, f, crowd, rows_, people, lamps, things)))
            if LIGHT[tod]["lamps"]:
                items += [(z, 2, fn) for z, fn in glints(c, lens, sea, tod, [(x, 0, .62) for x in LAMPS])]
            if sea.wave > .4:
                for i, x in enumerate((-19, -13.6, -8.2, -1.2, 5.8, 10.6)):
                    items.append((lens.z(.45), 3, lambda c, i=i, x=x: spray(c, lens, sea, tod, x, .3, sea.level - .1, t, 2.9 + .37 * i, 1.15, i)))
        else:
            sx = {"day": 1750, "dusk": 1500, "sunrise": 1560, "night": 1800}.get(tod)
            if sx:
                items += [(z, 2, fn) for z, fn in glints(c, lens, sea, tod, [(sx,)])]
            if sails is None:
                sails = tod in ("day", "sunrise", "dusk")
            if sails:
                items += [(88., 1, lambda c: _sail(c, f, 14 + .22 * t, 92., 0)), (60., 1, lambda c: _sail(c, f, -11 - .16 * t, 66., 1))]
        if rock_ and self.view != "wall":
            zr = lens.z(ROCK_D); near = zr - ROCK_RD * 1.12
            items += [(near, 1, lambda c: rock(c, lens, sea, tod)), (near - .001, 2, lambda c: rock_foam(c, lens, sea, tod))]
            if not any(getattr(q, "pole", 0) for q in things):
                items.append((near - .002, 3, lambda c: wet(c, lambda c: pole(c, lens, tod), POLE_X, ROCK_D, lens, sea, tod, .5)))
            if sea.wave > .4 and sea.level > -.3:
                items.append((zr + 1.7, 3, lambda c: spray(c, lens, sea, tod, -2.5, ROCK_D - 1.7, sea.level - .22, t, 3.3, .8, 11)))
        if helpers is not None:
            items += helpers_boats(f, helpers)
        for q in things:
            if q.d is not None:
                z = lens.z(q.d)
                if rock_ and self.view != "wall" and abs(q.d - ROCK_D) < ROCK_RD and getattr(q, "on_rock", False):
                    z = min(z, zr - ROCK_RD * 1.12 - .01 + (z - zr) * .001)      # somebody on the rock: after the whole rock
                items.append((z, 4, lambda c, q=q: q(c, f)))
            if getattr(q, "after", None):
                items.append((z2 if (z2 := lens.z(q.after[0])) < (near if rock_ and self.view != "wall" and abs(q.after[0] - ROCK_D) < ROCK_RD else 1e9) else near - .02, 5, lambda c, q=q: q.after[1](c, f)))
        for d, fn in movers:
            items.append((lens.z(d), 4, lambda c, fn=fn: fn(c)))
        for _, _, fn in sorted(items, key=lambda i: (-i[0], i[1])):
            fn(c)
        for q in things:
            if q.d is None and not getattr(q, "wall", False):
                q(c, f)
        rain(c, t, LIGHT[tod]["rain"] if rain_ is None else rain_, tod)
        c.set_source_surface(_vig(.2 if tod in ("day", "sunrise") else .38)); c.paint()
        c.restore()
        return f

    def _wall(self, c, f, crowd, rows_, people, lamps, things):
        self.blit(c, "town", 0, f.lens.card(D_TOWN))
        wall(c, f.lens, f.sea, f.tod, f.t)
        if crowd != "none":
            f.lights = crowd_of(people, 6).draw(c, f.lens, crowd, f.t, f.tod, rows_)
        for q in things:
            if getattr(q, "wall", False):
                q(c, f)
        furniture(c, f.lens, f.tod, f.t, lamps)
        self._ropes(c, f, crowd)
        # white water at the foot of the wall
        lens, sea = f.lens, f.sea
        x0, _, x1, _ = c.clip_extents(); a, b = max(x0, lens.pt(WALL_X0, 0, 0)[0]), min(x1, lens.pt(WALL_X1, 0, 0)[0] + 6)
        if b > a:
            X = np.linspace(a, b, max(12, int((b - a) / 7))); wx = lens.x(X, 0); m = lens.m(0)
            Y = lens.yv + (lens.eye - sea.level - sea.amp * (.5 + .7 * sea.shape(wx, 0.))) * m
            th = m * (.025 + .055 * sea.wave) * (.35 + .65 * np.abs(np.sin(wx * 3.1 + 1.3 * f.t)))
            f.foot = X, Y, th
            _path(c, X, Y - th - 1.5, X, Y + th + 40); _fill(c, LIGHT[f.tod]["sea"][4], .5); _path(c, X, Y - th, X, Y + th + 40); _fill(c, LIGHT[f.tod]["sea"][3], .95)

    def _ropes(self, c, f, crowd):
        """run_help: ropes and lifebelts fly from the wall into the water"""
        cl = cue_list(crowd); t0 = next((s for s, n in cl if n == "run_help"), None)
        if t0 is None:
            return
        lens, sea = f.lens, f.sea; m = lens.m(0)
        for i, x in enumerate((-12.4, -7.4, -2.2, 3.4, 6.6, 10.2)):
            u = (f.t - t0 - .9 - .38 * i) / .9
            if u <= 0:
                continue
            k = min(1., u); x1, d1 = x + (1.2 if i % 2 else -.8), 2.6 + .5 * (i % 3)
            end = lens.pt(x + (x1 - x) * k, WALL_H + .9 + 1.7 * k - (WALL_H + 2.6 - sea.at(x1, d1)) * k * k + (0), d1 * k)
            a = lens.pt(x, WALL_H + .95, -.3)
            sag = (.25 + .5 * k) * m
            for w, col in ((.07, "3a2a1c"), (.042, "ecd3a0")):
                c.new_path(); c.move_to(*a); c.curve_to(a[0], a[1] + sag, end[0], end[1] - .4 * m, *end); c.set_source_rgb(*I.C(lc(col, f.tod))); c.set_line_width(w * m); c.stroke()
            r = .27 * lens.m(d1 * k)
            c.save(); c.translate(*end); c.scale(1, .45 if k >= 1 else 1); belt(c, 0, 0, r); c.restore()


_V, _GET = {}, {}


def _vig(k):
    if k not in _V:
        _V[k] = _surf(R._vig(k))
    return _V[k]


def get(key):
    key = resolve(key)
    if key not in _GET:
        while len(_GET) > 1:
            _GET.pop(next(iter(_GET)))
        _GET[key] = Harbour(key)
    return _GET[key]


def play(s, things=(), t=None, **kw):
    """paint the living harbour inside a filmkit action (s = Scene). People added with s.on / s.pair before stand in it by their floor line."""
    hb = get(s.stage); t = s.u if t is None else t
    f = hb.frame(t, kw.get("water"), kw.get("wave"), kw.get("eye"))
    q, s.q.items = [(f.lens.d(max(.5, f.lens.v.foc * f.lens.eye / max(1., y - f.lens.yv))), lambda c, g=g: g()) for y, _, _, g in sorted(s.q.items, key=lambda i: i[:3])], []
    for th in things:
        th.scene = s
    return hb.draw(s.c, t, things=things, movers=[*q, *kw.pop("movers", ())], **kw)


def picture(key, t=0., box=None, width=1600, cam=None, **kw):
    """PIL picture as the film camera sees it: box = (x, y, w, h) of the plate or cam = name of a framing"""
    x, y, w, h = box or (SL.framings(resolve(key))[cam] if cam else (0, 0, W, H))
    z = width / w; sf = cairo.ImageSurface(cairo.FORMAT_RGB24, width, round(h * z)); c = cairo.Context(sf); c.scale(z, z); c.translate(-x, -y)
    c.rectangle(x, y, w, h); c.clip()
    get(key).draw(c, t, **kw); sf.flush()
    a = np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :width]
    return Image.fromarray(a[..., 2::-1].copy(), "RGB")


def bake(key):
    """RGB plate 2400 x 1350 for filmkit's sets.bake (t = 0, no people)"""
    return picture(key, width=W, crowd="none")


# ------------------------------------------------------------------ light on people of the shot
def graded(c, tod, fn, k=1., face=None):
    """fn(c) in the light of tod. k = how strong. face = fn(result) -> (x, y, r): there the light stays (lamp, lantern)"""
    g = LIGHT[tod]
    if g["mul"] == (1, 1, 1):
        return fn(c)
    c.push_group(); r = fn(c); pat = c.pop_group()
    c.set_source(pat); c.paint()
    c.save(); c.set_operator(cairo.OPERATOR_MULTIPLY)
    base = [1 - (1 - v) * k * .74 for v in g["mul"]]
    q = face(r) if face else None
    if q and g["lamps"]:
        x, y, rad = q; s = cairo.RadialGradient(x, y, rad * .5, x, y, rad * 2.4)
        s.add_color_stop_rgb(0, *[min(1, v + .30) for v in base]); s.add_color_stop_rgb(1, *base); c.set_source(s)
    else:
        c.set_source_rgb(*base)
    c.mask(pat); c.restore()
    return r


class Thing:
    """something in the harbour: d = distance from the wall (depth); fn(c, f) paints it"""
    def __init__(self, d, fn, **kw):
        self.d, self.fn, self.scene, self.rig = d, fn, None, None
        self.__dict__.update(kw)

    def __call__(self, c, f):
        self.rig = r = self.fn(c, f)
        if self.scene is not None and isinstance(r, dict) and "head" in r and getattr(self, "who", None):
            self.scene.rigs[self.who] = r
        return r


def _face(s, who, over):
    """filmkit mouth of the voice + the shot's own changes"""
    return s._face(who, over) if s is not None and hasattr(s, "_face") else (lambda p: dict(over(p) if callable(over) else over or {}))


# ------------------------------------------------------------------ Omar
def armbands(c, r, m, n=2, col="ff8a2a"):
    """orange swimming armbands on the upper arms (n = 1: the left one is gone)"""
    for j, (sh, el, _, _) in enumerate(sorted(r["arms"], key=lambda a: a[0][0])):
        if j >= n:
            break
        x, y = sh[0] + (el[0] - sh[0]) * .62, sh[1] + (el[1] - sh[1]) * .62; a = math.atan2(el[1] - sh[1], el[0] - sh[0])
        c.save(); c.translate(x, y); c.rotate(a)
        S.box(c, -.062 * m, -.088 * m, .124 * m, .176 * m, col, .05 * m, max(1.3, .012 * m)); rect(c, -.014 * m, -.08 * m, .028 * m, .16 * m, "fff3dc"); oval(c, .034 * m, -.05 * m, .012 * m, .012 * m, "fff3dc", 0, out=False)
        c.restore()


def whistle(c, r, m):
    hx, hy, R_ = r["head"][:3]; x, y = hx + math.sin(r.get("yaw", 0)) * .42 * R_, hy + .52 * R_
    S.box(c, x - .02 * m, y - .022 * m, .085 * m, .044 * m, "f2c230", .012 * m, max(1.2, .01 * m)); oval(c, x + .065 * m, y + .012 * m, .032 * m, .032 * m, "f2c230", max(1.2, .01 * m)); oval(c, x + .065 * m, y + .012 * m, .010 * m, .010 * m, "3a2a18", 0, out=False)


def omar(s=None, act="pole", x=None, d=None, bands=2, emo=None, over=None, t=None, reach=None, face=None, wear=None, blow=False):
    """Omar on the rock.
    act  pole   both arms locked round the pole (the shot of the film); his body stands on the rock, the water covers it
         stand  stands beside the pole, arms down (the water is still low; day, dusk)
         float  he is free: head and shoulders over the water, he drifts; reach 0..1 (number or fn(t)) = he brings his hand to the meeting point
    bands = armbands left, blow = whistle in the mouth, face -1/1 = where he looks. Returns a Thing; its .rig is his rig after painting."""
    on = act != "float"
    x = (POLE_X - .36 if act == "pole" else -.45 if act == "stand" else -1.0) if x is None else x
    d = ROCK_D - .02 if d is None and on else ROCK_D + 2.0 if d is None else d

    def go(c, f):
        lens, sea, tt = f.lens, f.sea, f.t if t is None else t
        m = lens.m(d); sc = m / C.PPM; H_ = C.height("OMAR", sc)
        o = _face(s, "OMAR", over)
        sh = .012 * math.sin(TAU * 1.9 * tt) * (sea.level > .1)          # he shivers
        if act == "float":
            hy = sea.at(x, d); X, Y = lens.pt(x, hy - .86, d)
            Y += .02 * m * math.sin(2.2 * tt)
            p = M.pose("idle", tt, 1, "OMAR"); p.update(emo=emo or "scared", mouth=.2, no_shadow=True); p["_mq_air"] = True
            g = M.legs("OMAR"); w = .5 * C.CAST["OMAR"]["body"]["shoulder_w"]
            p["reach"] = {"l": (-w - .235 - .012 * math.sin(3.1 * tt), g["sh_y"] + .13 + .03 * math.sin(3.1 * tt + 1)), "r": (w + .235 + .012 * math.sin(2.7 * tt), g["sh_y"] + .13 + .03 * math.sin(2.7 * tt))}
            p.pop("elbows", None)
            f_ = 1 if (face or -1) > 0 else -1; k = reach(tt) if callable(reach) else (reach or 0.)
            p.update(look=(.6 * f_, -.45), face_yaw=.35 * f_)
            p["motion_yaw"] = .12 * f_
            if k > 0:
                lab = "r" if f_ > 0 else "l"; k = k * k * (3 - 2 * k); a0 = p["reach"][lab]; b0 = (X + a0[0] * H_, Y + a0[1] * H_); b1 = th.meet(f)
                if getattr(th, "partner", None) and th.partner.hand:                  # Ben's real hand; what his arm cannot reach, his body does (he is pulled up)
                    b1 = th.partner.hand; b1 = (b1[0] + .03 * m, b1[1] + .015 * m)
                    q = A.touch(dict(p), "OMAR", X, Y, sc, **{lab: b1}); h1 = M.probe("OMAR", X, Y, q, tt, sc)["hands"][lab]
                    X, Y = X + (b1[0] - h1[0]) * k, Y + (b1[1] - h1[1]) * k; b0 = (X + a0[0] * H_, Y + a0[1] * H_)
                p = A.touch(p, "OMAR", X, Y, sc, **{lab: (b0[0] + (b1[0] - b0[0]) * k + f_ * .20 * m * math.sin(math.pi * k), b0[1] + (b1[1] - b0[1]) * k + .06 * m * math.sin(math.pi * k))})
            p = M.fit(p, "OMAR"); p.update(o(p))

            def body(c):
                r = C.draw(c, "OMAR", X, Y, p, tt, sc, **(wear or {})); armbands(c, r, m, bands); return r
            r = wet(c, lambda c: graded(c, f.tod, body, face=lambda r: r["head"][:3]), x, d, lens, sea, f.tod, 1.3)
            collar(c, x, d, lens, sea, f.tod, .30)
            return r
        X, Y = lens.pt(x, 0, d)
        dr = 1 if (POLE_X - x) > 0 else -1
        p = M.pose("idle", tt, dr, "OMAR")
        if act == "pole":
            u, v = lens.pt(POLE_X, 0, d); lev = sea.level
            h1 = max(.70, min(.98, lev + .13)); h2 = h1 - .13
            p["motion_yaw"] = .62 * dr; p.update(emo=emo or ("scared" if lev > .3 else "sad"), lean=.05 * dr, no_shadow=lev > .02)
            a, b = M.lead(dr)
            p = A.touch(p, "OMAR", X, Y, sc, **{a: (u + .07 * m, Y - (h1 + sh) * m), b: (u + .05 * m, Y - (h2 + sh) * m)})
            p["look"] = (-.3 * dr if face is None else .7 * face, .0)
        else:
            p.update(emo=emo or "neutral")
        p["root_x"] = p.get("root_x", 0.) + sh * .4
        p = M.fit(p, "OMAR"); p.update(o(p))

        def both(c):
            r = C.draw(c, "OMAR", X, Y, p, tt, sc, **(wear or {}))
            armbands(c, r, m, bands)
            if blow:
                whistle(c, r, m)
            return dict(r, floor=Y, x=X, move="omar_" + act, d=dr)

        def all_(c):
            if act != "pole":
                pole(c, lens, f.tod)
            r = graded(c, f.tod, both, face=lambda r: r["head"][:3])
            if act == "pole":
                pole(c, lens, f.tod)

                def arm(c):                                        # near arm and both hands lie round the pole
                    M.redraw_arm(c, "OMAR", r, M.lead(dr)[0]); armbands(c, r, m, 0)
                graded(c, f.tod, arm)
            return r
        if sea.level < -.02 - .3 * sea.amp:
            return all_(c)
        r = wet(c, all_, (x + POLE_X) / 2, d, lens, sea, f.tod, 1.5)
        k = min(1., (sea.level + .05) / .12)
        collar(c, x + .02, d, lens, sea, f.tod, .30 if sea.level > .3 else .22, k)
        collar(c, POLE_X, d - .02, lens, sea, f.tod, .10, .7 * k, drops=0)
        return r
    th = Thing(d, go, who="OMAR", on_rock=on, pole=on, calm=None if on else (x, d + .45, 1.3))

    def meet(f):
        """plate point where Ben's hand and Omar meet: over the water beside him (float) or his near shoulder (pole)"""
        f_ = 1 if (face or -1) > 0 else -1
        return f.lens.pt(x + f_ * .37, f.sea.at(x, d) + .36, d) if act == "float" else f.lens.pt(x - .21, max(.84, f.sea.level + .06), d)
    th.meet = meet
    return th


# ------------------------------------------------------------------ the rowing boat
BOAT_L, BOAT_H = 3.5, .52
BENCH, BOW_SEAT = -.25, .62                                                       # Ben's bench, metres from the middle
OARLOCK = (.28, .56)


def hull(c, m, tod, part, wetk=0., name="NO. 7"):
    """rowing boat from the side, bow at +x, (0, 0) = middle at the waterline. part "in" = far side and benches, "out" = near side"""
    q = lambda col: lc(col, tod); lw = max(1.6, .016 * m); P_ = lambda pts: [(x * m, -y * m) for x, y in pts]
    L = BOAT_L / 2
    if part == "in":
        poly(c, P_([(-L + .06, .50), (-1., .60), (0, .62), (1., .68), (L - .06, .84), (1.2, .30), (-1.4, .20)]), q("6e3a28"), lw)
        for x in (-1.2, -.6, 0, .6, 1.1):
            line(c, P_([(x, .60), (x + .02, .25)]), q("8d5038"), .05 * m)
        line(c, P_([(-L + .06, .52), (-1., .61), (0, .63), (1., .69), (L - .06, .85)]), q("e6b680"), .045 * m)
        for x, w in ((BENCH, .17), (.95, .15), (-1.2, .15)):
            S.box(c, (x - w) * m, -.32 * m, 2 * w * m, .055 * m, q("d99a5e"), 2, lw * .8)
        return
    top = [(-L, .48), (-1.2, .44), (-.4, .42), (.4, .43), (1.1, .52), (L, .78)]
    c.new_path(); T = P_(top); c.move_to(*T[0]); c.curve_to(*T[1], *T[2], -.0 * m, -.42 * m); c.curve_to(.6 * m, -.42 * m, 1.2 * m, -.52 * m, *T[-1])
    c.curve_to(*(P_([(L - .06, .3)])[0]), *(P_([(L - .3, -.10)])[0]), *(P_([(1.0, -.24)])[0])); c.line_to(-1.35 * m, .24 * m); c.curve_to(-1.6 * m, .1 * m, -1.72 * m, -.2 * m, *T[0]); c.close_path()
    c.set_source_rgb(*I.C(q("d2643c"))); c.fill_preserve(); c.save(); c.clip()
    for k, col in ((.27, "bf5432"), (.10, "a84829")):
        c.new_path(); c.move_to(-2 * m, -(k + .02) * m); c.curve_to(-1. * m, -(k - .03) * m, .4 * m, -(k - .05) * m, 2 * m, -(k + .20) * m); c.line_to(2 * m, .5 * m); c.line_to(-2 * m, .5 * m); c.close_path(); c.set_source_rgb(*I.C(q(col))); c.fill_preserve(); c.set_source_rgb(*I.C(q("5f2719"))); c.set_line_width(lw * .8); c.stroke()
    c.new_path(); c.move_to(-2 * m, -.40 * m); c.curve_to(-1. * m, -.34 * m, .5 * m, -.34 * m, 2 * m, -.66 * m); c.set_source_rgb(*I.C(q("fff1d6"))); c.set_line_width(.05 * m); c.stroke()
    c.restore()
    c.new_path(); c.move_to(*T[0]); c.curve_to(*T[1], *T[2], 0, -.42 * m); c.curve_to(.6 * m, -.42 * m, 1.2 * m, -.52 * m, *T[-1])
    c.set_source_rgb(*I.C(q("4a2016"))); c.set_line_width(.075 * m); c.stroke_preserve(); c.set_source_rgb(*I.C(q("f0c08a"))); c.set_line_width(.045 * m); c.stroke()
    S.box(c, .70 * m, -.425 * m, .64 * m, .19 * m, q("fff1d6"), .03 * m, lw * .8); label(c, name, 1.02 * m, -.305 * m, .14 * m, q("5a2417"))


def boat(s=None, x=-2.6, d=None, act="row", dir=1, who="BEN", hand=None, emo=None, over=None, t=None, lamp=None, wear=None, name="NO. 7"):
    """The rowing boat with Ben. It lies on the waves by itself (heave and pitch come from the water).
    act  row    he pulls the oars (he looks to -dir, as rowers do)    sit   sits and looks to +dir
         reach  leans over the near side with one hand out            pull  the same, both hands
         empty  nobody in it
    hand = where the hand goes: the Thing of omar() (his hand or his jacket; the arm is then painted over him), (X, Y) plate px or fn(f) -> (X, Y).
    None = low over the water. Place: his hand reaches x + 1.05 .. x + 1.55 for dir=1 (rescue() does it for you). dir = +1 bow to the right. The Thing has .hand (plate px) after painting."""
    d = ROCK_D + 1.2 if d is None else d
    late = {}

    def go(c, f):
        lens, sea, tt = f.lens, f.sea, f.t if t is None else t
        m = lens.m(d); x_ = x(tt) if callable(x) else x
        sg = 1 if lens.v.look == "town" else -1
        heave = (sea.at(x_ - .8, d) + sea.at(x_ + .8, d) + sea.at(x_, d)) / 3
        pit = -.62 * sg * sea.slope(x_, d, 2.4) + .012 * math.sin(1.7 * tt)
        X, Y = lens.pt(x_, heave + .02, d)
        dd = dir
        ca, sa = math.cos(pit), math.sin(pit)
        out = lambda p: (X + p[0] * ca - p[1] * sa, Y + p[0] * sa + p[1] * ca)          # boat px -> plate
        inn = lambda p: ((p[0] - X) * ca + (p[1] - Y) * sa, -(p[0] - X) * sa + (p[1] - Y) * ca)
        res = {}

        def person(c):
            o = _face(s, who, over); sc = m / C.PPM; H_ = C.height(who, sc)
            sx, sy = dd * (BOW_SEAT if act in ("reach", "pull") else BENCH) * m, -dict(reach=.26, pull=.24).get(act, .34) * m
            face = -dd if act == "row" else dd
            mv = "row" if act == "row" else "sit"
            px_, fl = M.seated_at(mv, who, sx, sy, face, sc)
            p = M.pose(mv, tt, face, who); p.update(emo=emo or ("focused" if act == "row" else "scared"), no_shadow=True)
            if act in ("reach", "pull"):
                p.update(lean=face * ((.64 if act == "pull" else .52) + .015 * math.sin(2 * tt)), motion_yaw=.80 * face, look=(.6 * face, .55), head_x=face * .05)
                h = hand.meet(f) if hasattr(hand, "meet") else hand(f) if callable(hand) else hand
                h = inn(h) if h else (sx + face * .62 * m, -.40 * m + .015 * m * math.sin(2.3 * tt))
                a, b = M.lead(face)
                p.pop("elbows", None)
                kw = {a: h, b: (h[0] - face * .09 * m, h[1] + .03 * m) if act == "pull" else (sx - face * .02 * m, -.46 * m)}
                p = A.touch(p, who, px_, fl, sc, **kw); p = M.fit(p, who)
            elif act == "row":                                          # both hands on the one oar, one behind the other
                a, b = M.lead(face); h = p["reach"][a]; p["reach"] = {a: h, b: (h[0] - face * .075, h[1] - .012)}; p.pop("elbows", None); p = M.fit(p, who)
            p.update(o(p))
            mq = C._mq()
            if mq is not None and hasattr(mq, "seat"):
                mq.seat(c, sx - .2 * m, sx + .2 * m, sy)
            r = C.draw(c, who, px_, fl, p, tt, sc, **(wear or {}))
            return dict(r, floor=fl, x=px_, move="boat_" + act, d=face, seat=(sx - .2 * m, sx + .2 * m, sy))

        def oar(c, near):
            r = res.get("r")
            if act == "row" and r:
                lab = M.lead(r["d"])[0 if near else 1]; g = r["hands"][lab][:2]
            else:
                g = (dd * (BENCH - .28) * m, -.62 * m)
            lk = (dd * OARLOCK[0] * m * (-1 if act == "row" else 1) + dd * 2 * BENCH * m * (act == "row") * 0, -(OARLOCK[1] - (.10 if near else -.06)) * m)
            if act == "row":
                lk = (dd * (BENCH - .62) * m, lk[1])
            ux, uy = lk[0] - g[0], lk[1] - g[1]; n = math.hypot(ux, uy) or 1; ux, uy = ux / n, uy / n
            if act == "row":                                            # the blade: into the water on the pull, out of it on the way back
                phase = tt * .8 % 1; uy = max(.10, uy); down = .34 + .28 * math.sin(TAU * phase - .5); ang = math.atan2(max(.06, down), abs(ux) / max(.2, abs(ux)))
                ux, uy = math.copysign(math.cos(ang), ux), math.sin(ang)
            else:
                ux, uy = -dd * .97, .18
            ln = 1.25 * m; e = (lk[0] + ux * ln, lk[1] + uy * ln); b = (e[0] + ux * .42 * m, e[1] + uy * .42 * m)
            q = lambda col: lc(col, f.tod)
            g2 = r["hands"][M.lead(r["d"])[1]][:2] if act == "row" and r else g
            line(c, (g2, g, lk, e), q("5a3520"), .075 * m); line(c, (g2, g, lk, e), q("e8bd84"), .046 * m)
            nx, ny = -uy * .085 * m, ux * .085 * m
            poly(c, [e, (e[0] + nx + ux * .1 * m, e[1] + ny + uy * .1 * m), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (e[0] - nx + ux * .1 * m, e[1] - ny + uy * .1 * m)], q("e8bd84"), max(1.4, .012 * m))
            oval(c, *lk, .035 * m, .035 * m, q("4a4f5e"), max(1.2, .01 * m))
            res["blade"] = out(((e[0] + b[0]) / 2, (e[1] + b[1]) / 2))

        def body(c):
            c.save(); c.translate(X, Y); c.rotate(pit)
            c.save(); c.scale(dd, 1); hull(c, m, f.tod, "in"); c.restore()
            if act != "empty":
                res["r"] = graded(c, f.tod, person, face=lambda r: r["head"][:3])
            c.save(); c.scale(dd, 1)
            hull_c = c
            hull_c.restore()
            c.save()
            if dd < 0:
                c.scale(-1, 1)
            _hull_out(c, m, f.tod, dd, name)
            c.restore()
            r = res.get("r")
            if act in ("reach", "pull") and r:                           # the arm goes over the side of the boat
                def arm(c):
                    for lab in (M.lead(r["d"]) if act == "pull" else M.lead(r["d"])[:1]):
                        M.redraw_arm(c, who, r, lab)
                graded(c, f.tod, arm)

                def again(c, f):
                    c.save(); c.translate(X, Y); c.rotate(pit); graded(c, f.tod, arm); c.restore()
                late["arm"] = again
            oar(c, True)
            if act == "row" and r:
                graded(c, f.tod, lambda c: M._hands(c, dict(who=who, r=r)))
            if lamp or (lamp is None and f.tod in ("storm", "night")):
                u, v = dd * 1.52 * m, -1.02 * m
                line(c, ((u, -.66 * m), (u, v)), lc("4a4f5e", f.tod), .035 * m); q = lantern(c, u, v - .02 * m, m); res["lamp"] = out(q)
            c.restore()
        wet(c, body, x_, d, lens, sea, f.tod, 2.6, deep=.4)
        # bow wave and foam along the hull
        foam, ink = LIGHT[f.tod]["sea"][3], LIGHT[f.tod]["sea"][4]
        XX = np.linspace(X - 1.62 * m, X + 1.62 * m, 60); wx = lens.x(XX, d); YY = lens.yv + (lens.eye - sea.h(wx, d)) * m
        e = np.sin(np.linspace(0, math.pi, 60)) ** .35
        th = m * .030 * (.35 + .65 * np.abs(np.sin(wx * 3.7 + 1.9 * tt))) * e * (.8 + sea.wave)
        _path(c, XX, YY - th - 1.5, XX, YY + th + 1.5); _fill(c, ink, .5); _path(c, XX, YY - th, XX, YY + th); _fill(c, foam, .95)
        if res.get("lamp"):
            glow(c, *res["lamp"], 1.1 * m, "ffd070", .6)
        r = res.get("r")
        if r:                                                            # rig in plate px
            mp = lambda p: out(p[:2])
            r = dict(r, head=(*mp(r["head"]), r["head"][2]), collar=mp(r["collar"]), hands={k: mp(v) for k, v in r["hands"].items()}, ankles={k: mp(v) for k, v in r["ankles"].items()}, knees={k: mp(v) for k, v in r["knees"].items()},
                     arms=[(mp(a), mp(b), mp(w), g) for a, b, w, g in r["arms"]], x=out((r["x"], r["floor"]))[0], floor=out((r["x"], r["floor"]))[1], hip=mp(r["hip"]))
            th_.hand = r["hands"][M.lead(r["d"])[0]]
        th_.origin, th_.pitch = (X, Y), pit
        return r or dict(origin=(X, Y))
    th_ = Thing(d, go, who=who if act != "empty" else None, hand=None)
    if hasattr(hand, "meet"):                                             # his arm again, right in front of Omar
        th_.after = (hand.d + (.02 if VIEWS["rock"].look == "town" else -.02), lambda c, f: late["arm"](c, f))
    return th_


def rescue(s=None, x=-3.6, d=None, reach=0., act="reach", pole=False, bands=1, emo=None, omar_emo=None, wave_d=.5, **kw):
    """[boat with Ben, Omar in the water] placed so that the hands can meet. x = Omar. reach 0..1 or fn(t) = how far Omar gives his hand
    (0 he looks at it, 1 he takes it). pole=True: Omar still at the pole, Ben pulls at his jacket."""
    if pole:
        o = omar(s, "pole", bands=bands, emo=omar_emo); return [boat(s, POLE_X - .36 - 1.36, ROCK_D - .12, "pull", 1, hand=o, emo=emo, **kw), o]
    d = ROCK_D + 1.9 if d is None else d
    o = omar(s, "float", x=x, d=d, face=-1, bands=bands, reach=reach, emo=omar_emo)
    b = boat(s, x - 1.55, d - wave_d, act, 1, hand=o, emo=emo, **kw); o.partner = b
    return [b, o]


def _hull_out(c, m, tod, dd, name="NO. 7"):
    """near side; the name on it is never mirrored"""
    global label
    if dd > 0:
        hull(c, m, tod, "out", name=name); return
    keep = label
    try:
        def label(c, txt, x, y, sz, col):                              # noqa: F811
            c.save(); c.translate(x, y); c.scale(-1, 1); keep(c, txt, 0, 0, sz, col); c.restore()
        hull(c, m, tod, "out", name=name)
    finally:
        label = keep


def helpers_boats(f, u):
    """three boats with lamps come out from the wall, u = seconds since they left; (u, far, shift): far < 1 = they are still near the wall, shift = metres along it"""
    out = []; u, far, shift = u if isinstance(u, tuple) else (u, 1., 0.)
    for i, (x0, x1, d1, v) in enumerate(((-9.5, -4.2, 9.2, 1.), (8.6, 4.4, 8.4, .85), (-14.5, -8.0, 7.0, .7))):
        k = min(1., max(0., (u - .8 * i) * v / 9.)); k = k * k * (3 - 2 * k)
        if u - .8 * i <= 0:
            continue
        d = 1.0 + (d1 - 1.0) * k * far; x = x0 + (x1 - x0) * k + shift; dr = 1 if x1 > x0 else -1
        who = pool(2)[(5, 11, 17)[i]]; m = f.lens.m(d)
        b = boat(None, x, d, "row", dr, who=who, emo="focused", name=("NO. 3", "NO. 12", "NO. 5")[i])
        out.append((f.lens.z(d), 4, lambda c, b=b: b(c, f)))
    return out


# ------------------------------------------------------------------ others
def rosie(s=None, act="book", x=12.35, emo=None, over=None, t=None, d_=-1, target=None, wear=None):
    """Rosie at the open end of the wall. act: book (holds the No Book), throw (t = seconds; the book leaves her hand at .45), shout (hands at the mouth),
    fight (she fights for the word: fists, eyes shut), stand"""
    def go(c, f):
        lens, tt = f.lens, f.t if t is None else t
        X, Y = lens.pt(x, WALL_H, -.45); m = lens.m(-.45); sc = m / C.PPM
        name = {"book": "idle", "throw": "throw", "shout": "idle", "fight": "idle", "stand": "idle"}[act]
        p = M.pose(name, tt, d_, "ROSIE")
        g = M.legs("ROSIE"); w = .5 * C.CAST["ROSIE"]["body"]["shoulder_w"]
        if act == "book":
            b = .010 * math.sin(TAU * .55 * tt); q = .004 * math.sin(TAU * 2.1 * tt)          # she breathes hard and shivers
            p.pop("elbows", None); p["reach"] = {"l": (-.085 + q, g["sh_y"] + .15 + b), "r": (.085 + q, g["sh_y"] + .15 + b)}; p.update(emo="scared", motion_yaw=.2 * d_, root_x=q, look=(.55 * d_ + .25 * math.sin(.9 * tt), .25))
        elif act == "shout":
            p.pop("elbows", None); p["reach"] = {"l": (-w - .035, g["head_y"] + .17), "r": (w + .035, g["head_y"] + .17)}; p.update(emo="shout", mouth=.9, motion_yaw=.05 * d_, face_yaw=.05 * d_)
        elif act == "fight":
            q = .008 * math.sin(TAU * 7 * tt); p.pop("elbows", None)
            p["reach"] = {"l": (-w - .10 + q, g["sh_y"] + .17), "r": (w + .10 + q, g["sh_y"] + .17)}; p.update(emo="angry", mouth=.25 + .2 * abs(math.sin(9 * tt)), lean=.05 * d_, blink=.0, root_x=q)
        if emo:
            p["emo"] = emo
        p = M.fit(p, "ROSIE"); p.update(_face(s, "ROSIE", over)(p))

        def body(c):
            r = C.draw(c, "ROSIE", X, Y, p, tt, sc, **(wear or {}))
            if act == "book":
                (a, b), (e, h) = r["hands"]["l"][:2], r["hands"]["r"][:2]
                nobook(c, (a + e) / 2, (b + h) / 2 + .02 * m, m)
                M._hands(c, dict(who="ROSIE", r=r))
            return dict(r, floor=Y, x=X, move="rosie_" + act, d=d_)
        return graded(c, f.tod, body, face=lambda r: r["head"][:3])
    return Thing(None, go, who="ROSIE", wall=True)


def nobook(c, x, y, m, rot=0., open_=False):
    """the No Book (closed): red cover, white label. (x, y) = its lower middle. For close shots use the kit's own book."""
    c.save(); c.translate(x, y); c.rotate(rot)
    S.box(c, -.105 * m, -.25 * m, .21 * m, .27 * m, "fff6e0", 2, max(1.2, .01 * m)); S.box(c, -.115 * m, -.255 * m, .21 * m, .27 * m, "c23b3b", .012 * m, max(1.2, .011 * m))
    S.box(c, -.075 * m, -.21 * m, .14 * m, .075 * m, "fff6e0", 1, max(1, .008 * m)); label(c, "NO", -.005 * m, -.172 * m, .065 * m, "3a2a2a"); c.restore()


def flying_book(f, u, start=(12.2, 1.2, -.4), end=(-1.6, 1.4, 13.), dur=1.1):
    """Thing: the book on its way from Rosie to Ben (x, h over the wall/rock, d); u = seconds since the throw"""
    k = min(1., max(0., u / dur))
    x, d = start[0] + (end[0] - start[0]) * k, start[2] + (end[2] - start[2]) * k
    h = (WALL_H + start[1]) * (1 - k) + end[1] * k + 3.2 * k * (1 - k)

    def go(c, f):
        X, Y = f.lens.pt(x, h, d); nobook(c, X, Y, f.lens.m(d), 9 * k); return None
    return Thing(max(.2, d), go)


def _sail(c, f, x, d, k):
    lens = f.lens; m = lens.m(d) * 1.0; X, Y = lens.pt(x, f.sea.level, d); q = lambda col: lc(col, f.tod, .28)
    c.save(); c.translate(X, Y + .1 * m); c.rotate(.04 * math.sin(.9 * f.t + k)); s = 1 if k else -1
    poly(c, [(-3 * m, -1.0 * m), (3.4 * m, -1.2 * m), (2.4 * m, .1 * m), (-2.4 * m, .1 * m)], q("c8503c" if k else "f4efe2"), 1.5)
    line(c, ((0, -1 * m), (0, -9 * m)), q("6a4a3a"), max(1.5, .16 * m))
    poly(c, [(s * .2 * m, -8.8 * m), (s * 3.4 * m, -1.7 * m), (s * .2 * m, -1.6 * m)], q("fffaf0"), 1.5); poly(c, [(-s * .2 * m, -8.2 * m), (-s * 2.4 * m, -1.8 * m), (-s * .2 * m, -1.7 * m)], q("f4b942" if k else "f2d9c0"), 1.5); c.restore()


def gulls(n=5, seed=1, y=330, spread=800, size_=54, cx=1200):
    """gulls that glide and flap over the picture"""
    def go(c, f):
        g = lambda col: lc(col, f.tod)
        for i in range(n):
            r = random.Random(seed * 50 + i); a = f.t * r.uniform(.16, .26) + r.random() * TAU; sz = size_ * r.uniform(.6, 1.2)
            x = cx + spread * math.sin(a) + 120 * r.uniform(-1, 1); yy = y + 110 * r.uniform(-1, 1) + 46 * math.sin(2 * a); d = 1 if math.cos(a) > 0 else -1
            fl = .5 + .5 * math.sin(TAU * r.uniform(1.1, 1.5) * f.t + i) if math.sin(f.t * .8 + i * 2) > -.2 else .60
            up = -.45 + 1.45 * fl
            c.save(); c.translate(x, yy); c.scale(d * sz, sz); lw = 2.2 / sz
            for s_, col in ((-.10, "c9d3da"), (.06, "fbfdff")):
                c.new_path(); c.move_to(-.16 + s_, 0); c.curve_to(-.3 + s_, -.45 * up - .1, -.55, -.8 * up, -.95 + s_, -.72 * up + .06); c.curve_to(-.5, -.5 * up + .1, -.1, -.25 * up + .12, .18 + s_, .02); c.close_path()
                c.set_source_rgb(*I.C(g(col))); c.fill_preserve(); c.set_source_rgb(*I.C(g("3a4454"))); c.set_line_width(lw); c.stroke()
            c.new_path(); c.move_to(-.62, .06); c.curve_to(-.2, -.12, .25, -.16, .5, -.04); c.curve_to(.3, .16, -.2, .18, -.62, .06); c.close_path(); c.set_source_rgb(*I.C(g("ffffff"))); c.fill_preserve(); c.set_source_rgb(*I.C(g("3a4454"))); c.stroke()
            poly(c, [(.48, -.08), (.70, -.01), (.48, .03)], g("f2a13a"), lw); oval(c, .38, -.06, .03, .03, "20202a", 0, out=False); c.restore()
        return None
    return Thing(None, go)


def crate(c, X, Y, m, tod, col="c98a4e"):
    q = lambda k: lc(k, tod); lw = max(1.4, .013 * m); w, h = .26 * m, .30 * m
    S.box(c, X - w, Y - h, 2 * w, h, q(col), 2, lw)
    for k in (.33, .66):
        line(c, ((X - w, Y - h * k), (X + w, Y - h * k)), q("7d4f2a"), lw * .8)
    for s in (-1, 1):
        rect(c, X + s * w * .82 - .02 * m, Y - h, .04 * m, h, q("a36c3a"))


def fisher(s=None, who="BEN", x=-.95, face=-1, act="fish", emo="smile", over=None, t=None, bands=0, bite=0., d=ROCK_D + .1, wear=None):
    """somebody on a wooden crate on the rock with a fishing rod: rod, line and float belong together. face = side of the picture (-1 left).
    act: fish / look (turned to the friend, the rod rests) ; bite 0..1 = the float dips and the rod bends"""
    def go(c, f):
        lens, sea, tt = f.lens, f.sea, f.t if t is None else t
        X, Y = lens.pt(x, 0, d); m = lens.m(d); sc = m / C.PPM; q = lambda k: lc(k, f.tod)
        oval(c, X, Y + .02 * m, .42 * m, .05 * m, "2a2036", 0, .22, out=False); crate(c, X, Y, m, f.tod)
        px_, fl = M.seated_at("sit", who, X, Y - .30 * m, face, sc)
        low = Y - fl
        g = M.legs(who); H_ = C.height(who, sc)
        p = M.pose("sit", tt, face, who); p.update(emo=emo, no_shadow=True)
        if low > 2:
            p["ankles"] = {k: (v[0], v[1] + 0 * low / H_) for k, v in p["ankles"].items()}
        a, b = M.lead(face); wob = .012 * math.sin(1.3 * tt)
        p.pop("elbows", None)
        gx, gy = px_ + face * .27 * H_, fl - (.50 + wob + .05 * bite) * H_
        p = A.touch(p, who, px_, fl, sc, **{a: (gx + face * .05 * H_, gy - .035 * H_), b: (gx - face * .055 * H_, gy + .02 * H_)})
        p["look"] = (.7 * face, .15) if act == "fish" else (-.8 * face, 0.)
        if act == "look":
            p["face_yaw"] = -.55 * face
        p = M.fit(p, who); p.update(_face(s, who, over)(p))

        def body(c):
            r = C.draw(c, who, px_, fl, p, tt, sc, **(wear or {}))
            armbands(c, r, m, bands)
            (hx, hy), (h2, h3) = r["hands"][a][:2], r["hands"][b][:2]
            ang = math.radians(33) + .03 * math.sin(1.3 * tt); L = 2.05 * m
            p0 = (h2 - face * .22 * m * math.cos(ang), h3 + .22 * m * math.sin(ang)); tip = (hx + face * L * math.cos(ang), hy - L * math.sin(ang) + bite * .35 * m)
            mid = (hx + face * L * .55 * math.cos(ang), hy - L * .55 * math.sin(ang) - .05 * m - .05 * bite * m)
            for w, col in ((.045, "3a2415"), (.028, "d9a45c")):
                c.new_path(); c.move_to(*p0); c.line_to(hx, hy); c.curve_to(*mid, *mid, *tip); c.set_source_rgb(*I.C(col)); c.set_line_width(w * m); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            oval(c, h2 + (hx - h2) * .4, h3 + (hy - h3) * .4 + .05 * m, .05 * m, .05 * m, "4a5266", max(1.2, .01 * m))
            M._hands(c, dict(who=who, r=r))
            return dict(r, floor=fl, x=px_, move="fish", d=face, tip=tip, seat=(X - .2 * m, X + .2 * m, Y - .30 * m))
        r = graded(c, f.tod, body)
        mq = C._mq()
        if mq is not None and hasattr(mq, "seat"):
            mq.seat(c, X - .2 * m, X + .2 * m, Y - .30 * m)
        tip = r["tip"]; dx, dd = lens.x(tip[0] + face * .10 * m, d + (.9 if lens.v.look == "town" else -.0)), d - .5 if lens.v.look == "sea" else d + 1.2   # float beside the rock
        sg = 1 if lens.v.look == "town" else -1
        dx = sg * face * (ROCK_RX + .75)
        fx_, fy = lens.pt(dx, sea.at(dx, dd) - .10 * bite, dd); mm = lens.m(dd)
        c.new_path(); c.move_to(*tip); c.curve_to(tip[0] + (fx_ - tip[0]) * .3, tip[1] + (fy - tip[1]) * .55, tip[0] + (fx_ - tip[0]) * .8, tip[1] + (fy - tip[1]) * .8, fx_, fy - .08 * mm); c.set_source_rgba(*I.C(q("ffffff")), .85); c.set_line_width(max(1.3, .008 * m)); c.stroke()
        if bite < .8:
            oval(c, fx_, fy - .05 * mm, .045 * mm, .06 * mm, q("fff6ea"), max(1.2, .009 * m)); c.save(); c.rectangle(fx_ - mm, fy - .3 * mm, 2 * mm, .25 * mm); c.clip(); oval(c, fx_, fy - .05 * mm, .045 * mm, .06 * mm, q("e8402c"), max(1.2, .009 * m)); c.restore()
        for i in range(2):
            u = (tt * .45 + i * .5) % 1; rr = mm * (.06 + .20 * u); c.save(); c.translate(fx_, fy); c.scale(1, .28); c.new_path(); c.arc(0, 0, rr, 0, TAU); c.restore(); c.set_source_rgba(*I.C(LIGHT[f.tod]["sea"][3]), .8 * math.sin(math.pi * u)); c.set_line_width(max(1.3, .010 * mm)); c.stroke()
        return r
    return Thing(d, go, who=who, on_rock=True)


def bucket(x=0., d=ROCK_D + .35):
    """bucket and tackle box between the friends (the fishing afternoon)"""
    def go(c, f):
        X, Y = f.lens.pt(x, 0, d); m = f.lens.m(d); q = lambda k: lc(k, f.tod); lw = max(1.4, .013 * m)
        poly(c, [(X - .13 * m, Y - .27 * m), (X + .13 * m, Y - .27 * m), (X + .10 * m, Y), (X - .10 * m, Y)], q("f4b942"), lw); oval(c, X, Y - .27 * m, .13 * m, .035 * m, q("6fb4c8"), lw)
        S.box(c, X + .20 * m, Y - .17 * m, .34 * m, .17 * m, q("4f9a6a"), .02 * m, lw); rect(c, X + .20 * m, Y - .11 * m, .34 * m, .02 * m, q("2f6a48")); S.box(c, X + .33 * m, Y - .21 * m, .08 * m, .04 * m, q("2f6a48"), 2, lw * .7)
        return None
    return Thing(d, go, on_rock=True)


if __name__ == "__main__":
    import time
    if sys.argv[1:2] == ["look"]:                                      # python3 sn_harbour.py look harbour:storm+rock [cam]
        t0 = time.time(); im = picture(sys.argv[2], .5, cam=sys.argv[3] if len(sys.argv) > 3 else None); im.save("/tmp/snh.jpg", quality=88); print("%.2f s /tmp/snh.jpg" % (time.time() - t0))
