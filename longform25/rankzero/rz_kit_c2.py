"""Ranked Zero second-half helpers (rzC2 2026-12-22) on top of rz_kit (C1's). Shots of c05–c08 only.

    CH = Chap("c05")
    @CH.shot("map", "office", 1200, 640, 1.2, "full", cam=dict(z=(1, 1.1)))      # registers painter + beat
    def _(k): ...
    CH.line("n1", ["map", "dots"], [("red", .3)])                                # → CUTS
    CUTS, ACT, AIR, INSERTS = CH.out()
"""
import math
import random
from functools import lru_cache

import cairo
from PIL import Image

import rz_kit as KT
import rz_cast as K
import rz_moves as M
import rz_fx as F
import rz_sets as RS
import rz_core as RC
import sets as S
import cast as CA
import ifnlib as I
from rz_kit import B, P, A, walk, sit, pair, seg, lerp, ease, clamp, cue, since, cue_u, eout, lead, TAU, no_rec  # noqa: F401

PPM = KT.PPM
AX = KT.AX


class Chap:
    def __init__(self, ch):
        self.ch, self.beats, self.acts, self.cuts = ch, {}, {}, []
        self.air, self.inserts, self.waive = set(), set(), {}
        self.raw = {}

    def shot(self, name, stage, x, y, z, size="full", dlg=False, cam=None, insert=False, air=False, near=True, hits=None, waive=None):
        key = f"{self.ch}_{name}"
        self.beats[name] = B(stage, x, y, z, key, size, dlg)
        if cam:
            KT.CAM[key] = cam
        if insert:
            self.inserts.add(key)
        if not near:
            KT.NO_NEAR.add(key)
        if air:
            self.air.add(key)
        if hits:
            AX.HITS[key] = hits
        for w in waive or ():
            self.waive.setdefault(w, set()).add(key)

        def deco(fn):
            def paint(k):
                fn(k)
            self.acts[key] = paint
            return fn
        return deco

    def move(self, cam, shot, u):
        """my shots pan by their own CAM entry: the core's 60 px/s side drift is cut to 12 px/s."""
        if shot.action in self.raw:                              # a repeated shot: the drift of the original
            cam = dict(cam); cam["cx"] -= 60 * (shot.drift - self.raw[shot.action]()) * u / shot.camera[2]
        elif shot.action in self.acts and shot.action not in self.inserts:
            cam = dict(cam); cam["cx"] -= 48 * shot.drift * u / shot.camera[2]
        return cam

    def line(self, lid, names, cues=(), mins=1.2):
        self.cuts.append((f"{self.ch}_{lid}", [self.beats[n] for n in names], list(cues), mins))


def ring(k, x, y, bite=0., a=.8):
    """Ben's 3 m circle clipped to the plate's walkable floor: never drawn up a wall."""
    c = k.c
    c.save(); c.new_path()
    for pg in RS.walk(k.st)["floor"]:
        c.move_to(*pg[0])
        for q in pg[1:]:
            c.line_to(*q)
        c.close_path()
    c.clip()
    KT.ring(k, x, y, bite, a=a)
    c.restore()


# ------------------------------------------------------------------ people details
def rehand(c, who, r, labs="lr"):
    for a in labs:
        M._hand(c, who, r, a)


def folded_cape(c, who, r, d, col="d42a7c"):
    """Rosie's cape folded and tucked under the near arm: cloth pressed against the ribs, the hand under it."""
    H = r["h"]
    lab = lead(d)[1]
    hx, hy = r["hands"][lab]
    c.save(); c.translate(hx, hy - .035 * H)
    for i in range(3):
        I.rrect(c, (-.095 + .008 * i) * H, (-.030 - .030 * i) * H, (.19 - .014 * i) * H, .036 * H, .014 * H)
        c.set_source_rgb(*I.C(col if i % 2 == 0 else "b01f66")); c.fill_preserve()
        c.set_source_rgb(*I.C("6a1340")); c.set_line_width(max(1.2, .005 * H)); c.stroke()
    I.ell(c, .055 * H, -.085 * H, .013 * H, .013 * H); c.set_source_rgb(*I.C("ffd34a")); c.fill()
    c.restore()
    M._hand(c, who, r, lab)


def tuck(d, p):
    """arm pose for folded_cape on top of any pose."""
    a, bk = lead(d)
    q = dict(p.get("reach", {}))
    if a not in q:
        q[a] = (d * .19, -.37)
    q[bk] = (d * .045, -.515)                             # at the ribs, not at the belt (HANDS_LOW)
    p.pop("la", None); p.pop("ra", None)
    p["reach"] = q
    return p


def aura(k, x, y, h, a=1., col="ff7ab8"):
    """Rosie's flight glow around her body centre (x, y): soft pink light + a few sparkles. a = 0 when her power is off."""
    if a <= .01:
        return
    c = k.c
    KT.halo(c, x, y, h * .95, h * .85, col, .55 * a)
    for i in range(9):
        q = (k.t * .7 + i * .618) % 1
        an = i * 2.4 + k.t * .6
        F.star(c, x + math.cos(an) * h * (.35 + .35 * q), y + math.sin(an) * h * (.30 + .3 * q), h * .035 * (1 - q) * a, "ffd0e6")


def flat_ring(k, x, y, m, bite=0., pitch=.24, a=1.):
    """a 3 m ring where there is no floor marker (close cameras)."""
    F.Field(x, y, m, pitch).ring(k.c, k.t, bite * a)


# ------------------------------------------------------------------ photos of Omar beside every glitch
PHOTO_BG = ["hallway", "chem_lab", "gym", "cafeteria", "courtyard", "main_hall", "cape_room", "arena"]


@lru_cache(maxsize=20)
def photo_sf(i, dark=False, w=400, h=300):
    """a snapshot: a real school place, the glitch in the back, Omar with his kit in front (earlobes lit or dark)."""
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    im = Image.open(RS.ASSETS / f"sets_{PHOTO_BG[i % len(PHOTO_BG)]}.png").convert("RGB")
    rnd = random.Random(i * 7 + 1)
    x0 = rnd.randrange(250, 1000)
    im = im.crop((x0, 330, x0 + 1200, 330 + 900)).resize((w, h), Image.LANCZOS)
    data = bytearray(im.convert("RGBA").tobytes("raw", "BGRA"))
    bg = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h)
    c.set_source_surface(bg, 0, 0); c.paint()
    c.set_source_rgba(.1, .05, .2, .12); c.paint()
    kind = i % 4                                             # what went wrong in the back
    if kind == 0:
        F.gust(c, w * .52, h * .40, 1.3 + i, 95)
    elif kind == 1:
        F.ice(c, w * .80, h * .72, .4, 62, 1.)
    elif kind == 2:
        F.smoke(c, w * .80, h * .60, 1.1 + i, 150)
    else:
        F.fireball(c, (w * .7, h * .3), (w * .95, h * .2), .5, 120, .30, .2)
    d = 1 if i % 2 else -1
    x = w * (.40 if d > 0 else .52)
    s = 262 / PPM / 1.40                                    # Omar ≈ 262 px: waist-up in the snapshot
    with no_rec():
        who, f = "OMAR", h * 1.24
        mv = ["kit_wear", "talk", "surprised", "point"][i // 2 % 4]
        if mv != "kit_wear":
            F.kit(c, x - d * 105, f - 60, 190, min(2, i // 5))
        p = M.pose(mv, .4 + i * .7, d, who)
        p.update(glow=0. if dark else 1., blink=0)
        if mv == "talk":
            p.update(mouth=.8, emo="happy")
        M.draw(c, mv, who, x, f, .4 + i * .7, d, s, p=p, travel=False, stage=min(1, i // 5))
    sf.flush()
    return sf


def photo(c, x, y, w, i, a=0., dark=False, pop=1., pin=True):
    """a print, top centre (x, y), picture width w px. pop 0..1 = it is being slapped on the wall."""
    if pop <= 0:
        return
    sf = photo_sf(i, dark)
    h = w * .75
    c.save(); c.translate(x, y); c.rotate(a + .25 * (1 - pop)); s = 1 + .8 * (1 - pop); c.scale(s, s)
    g = min(1, pop * 2)
    c.rectangle(-w * .54 + w * .02, w * .025, w * 1.08, h + w * .16); c.set_source_rgba(.1, .06, .2, .28 * g); c.fill()
    c.rectangle(-w * .54, 0, w * 1.08, h + w * .15); c.set_source_rgba(.99, .98, .95, g); c.fill_preserve()
    c.set_source_rgba(.35, .3, .4, g); c.set_line_width(max(.8, w * .008)); c.stroke()
    c.save(); c.translate(-w / 2, w * .04); c.scale(w / sf.get_width(), w / sf.get_width())
    c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(g); c.restore()
    if pin:
        F.pin(c, 0, w * .015, w * 2.0)
    c.restore()


# ------------------------------------------------------------------ insert hands
def arm(c, x, y, ang, s, sleeve="f4f3ee", skin="9a6544", ln=6., rim="8f8a94"):
    """a forearm entering the frame for inserts: the hand (mitten, thumb) at (x, y), the sleeve running away along ang."""
    c.save(); c.translate(x, y); c.rotate(ang)
    I.rrect(c, .55 * s, -.62 * s, ln * s, 1.24 * s, .28 * s); c.set_source_rgb(*I.C(sleeve)); c.fill_preserve()
    c.set_source_rgb(*I.C(rim)); c.set_line_width(.06 * s); c.stroke()
    I.rrect(c, .45 * s, -.70 * s, .52 * s, 1.40 * s, .2 * s); c.set_source_rgb(*I.dark(I.C(sleeve), .10)); c.fill_preserve()
    c.set_source_rgb(*I.C(rim)); c.stroke()
    ink = I.dark(I.C(skin), .55)
    I.ell(c, 0, 0, .72 * s, .62 * s); c.set_source_rgb(*I.C(skin)); c.fill_preserve(); c.set_source_rgb(*ink); c.stroke()
    I.ell(c, -.18 * s, -.48 * s, .38 * s, .24 * s); c.set_source_rgb(*I.C(skin)); c.fill_preserve(); c.set_source_rgb(*ink); c.stroke()
    for j in range(3):
        c.move_to(-.62 * s, (-.12 + .2 * j) * s); c.line_to(-.30 * s, (-.12 + .2 * j) * s); c.stroke()
    c.restore()


# ------------------------------------------------------------------ TV
def tv_frame(k, stage="home_living:night+tv"):
    return RS.marks(stage)["rects"]["tv"]


def on_tv(k, x, y, w, h, stage, src, draw=None, live="HERO DAY LIVE"):
    """live picture in a TV rect: part `src` (world px of `stage`) + draw(c) in that stage's own world px."""
    c = k.c
    c.save(); c.rectangle(x, y, w, h); c.clip()
    KT.set_picture(c, stage, x, y, w, h, src)
    if draw:
        sx, sy, sw, sh = src
        c.save(); c.translate(x, y); c.scale(w / sw, h / sh); c.translate(-sx, -sy)
        old = k.st, k.items
        k.st, k.items = stage, []
        with no_rec():
            draw(c)
            for _, _, f in sorted(k.items, key=lambda q: q[:2]):
                f()
        k.st, k.items = old
        c.restore()
    if live:
        lw = w * .27
        KT.rrect(c, x + w * .03, y + h * .05, lw, h * .10, h * .02, "d8282c")
        F.dot(c, x + w * .03 + lw * .09, y + h * .10, h * .02, "ffffff", .5 + .5 * math.sin(k.t * 5))
        KT.text(c, live, x + w * .03 + lw * .56, y + h * .10, h * .056, "ffffff", maxw=lw * .78)
    for i in range(int(h / 6)):                                  # faint scan lines
        c.rectangle(x, y + i * 6, w, 1.2); c.set_source_rgba(0, 0, 0, .10); c.fill()
    c.restore()


def lower_third(c, x, y, w, h, big, small, u=1.):
    """news strap inside a TV rect (x, y, w, h)."""
    if u <= 0:
        return
    c.save(); c.rectangle(x, y, w, h); c.clip()
    ww = w * .74 * eout(u)
    KT.rrect(c, x + w * .03, y + h * .76, ww, h * .13, h * .015, "ffffff")
    KT.rrect(c, x + w * .03, y + h * .885, ww * .8, h * .075, h * .01, "d8282c")
    c.rectangle(x + w * .03, y, ww, h); c.clip()
    KT.text(c, big, x + w * .05, y + h * .825, h * .095, "20183c", "l", maxw=w * .68)
    KT.text(c, small, x + w * .05, y + h * .922, h * .05, "ffffff", "l", maxw=w * .54)
    c.restore()


def crowd_wobble(k, name="crowd", amp=2.2, a=1.):
    """a still crowd layer, alive: three interleaved vertical bands hop at different phases."""
    q = S.surface(k.st, name)
    if not q:
        return
    c = k.c
    sf, x0, y0 = q
    w, h = sf.get_width(), sf.get_height()
    n = 24
    for j in range(n):
        dy = -abs(math.sin(k.t * TAU * 1.1 + j * 2.1)) * amp
        c.save(); c.rectangle(x0 + w * j / n, y0 - amp - 2, w / n + .6, h + amp + 4); c.clip()
        c.set_source_surface(sf, x0, y0 + dy); c.paint_with_alpha(a); c.restore()


# ------------------------------------------------------------------ live seated audience (assembly)
AH = "assembly"
_SM = RS.marks(AH)
AH_BEN = S.world(AH, _SM["seats"]["ben"][0], _SM["seat_floors"]["ben"])


@lru_cache(maxsize=2)
def seats_of(stage):
    """every numbered chair: (name, x px, floor px, xm, z)."""
    m = RS.marks(stage)
    out = []
    for n, (x, _) in m["seats"].items():
        if n in ("ben", "rosie"):
            continue
        fl = m["seat_floors"][n]
        xm, z = S.world(stage, x, fl)
        out.append((n, x, fl, xm, z))
    return out


def audience(k, turn=None, ben=AH_BEN, skip=(), look=None, back=False, hop=0., free=3.05):
    """seated students drawn live, row by row (depth-sorted). turn(xm, z, j) → face −1…1; nobody sits within `free` m of ben;
    skip = [(xm, z)] seats of the leads."""
    rows = {}
    for j, (n, x, fl, xm, z) in enumerate(seats_of(k.st)):
        if ben and math.hypot(xm - ben[0], z - ben[1]) <= free:
            continue
        if any(abs(xm - a) < .3 and abs(z - b) < .3 for a, b in skip):
            continue
        rows.setdefault(fl, []).append((j, xm, z))
    cam = S.cam(k.st)

    def paint(row):
        with cam.on():
            for j, xm, z in row:
                rnd = random.Random(j * 13 + 5)
                f = turn(xm, z, j) if turn else 0.
                f = max(-.95, min(.95, f + .10 * math.sin(k.t * .9 + j)))
                h0 = .012 * math.sin(k.t * 2.1 + j * 1.7) + hop * abs(math.sin(k.t * 9 + j)) * .05
                RC.kid(k.c, xm, z - .02, rnd, "sit", face=f, h0=h0, back=back)
    for fl, row in rows.items():
        k.at(fl - .5, lambda row=row: paint(row))
