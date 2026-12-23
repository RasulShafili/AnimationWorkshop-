"""Say No kit: what all chapter files share. Read KIT.md. Clocks = seconds in the shot, positions = plate pixels.

    import sn_kit as q
    from sn_kit import Frame, cut, frame
    def c03_r1_first_tok(s):
        with Frame(s) as f:
            f.on("ROSIE", at="center", yes=.5)          # TOK: mouth, nod, eyes
Frame knows the line: clothes, armbands, water, boxes, who has to smile. Write only what differs."""
import math
import random
import warnings
from functools import lru_cache

import cairo

import sys as _sys
from pathlib import Path as _P
_sys.path[:0] = [q_ for q_ in (str(_P(__file__).resolve().parent), str(_P(__file__).resolve().parents[1] / "pipeline")) if q_ not in _sys.path]
from filmkit.lib import A, FX, K, M, OB, SL, X, XF            # noqa: F401
import cast
import sets
import ifnlib as I

HB, PL = sets.harbour, sets.places
TAU = math.tau
line = K._line
PAPER, BLUE_LINE, PEN, WAVY = "fff6df", "a9cbe0", "2b3560", "f4e6c4"


def ramp(t, a, b):
    k = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return k * k * (3 - 2 * k)


def bell(t, a, b):
    return math.sin(math.pi * (t - a) / (b - a)) if a < t < b else 0.


def oval(c, x, y, w, h, col, edge=None, lw=2., a=1.):
    c.save(); c.translate(x, y); c.scale(max(w, 1e-3), max(h, 1e-3)); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore()
    K._rgb(c, col, a); c.fill_preserve()
    if edge:
        K._rgb(c, edge); c.set_line_width(lw); c.stroke()
    c.new_path()


def text(c, x, y, s, h, col=PEN, font="Nunito", bold=True, align="c", slant=0., w=None):
    """one line of text; (x, y) = middle of the line (align c), its left (l) or right end (r). w = widest allowed"""
    c.save(); c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(h)
    if w:
        c.set_font_size(h * min(1., w / max(1., c.text_extents(s)[4])))
    e = c.text_extents(s); c.translate(x - dict(c=e[4] / 2, l=0, r=e[4])[align], y + h * .34)
    if slant:
        c.transform(cairo.Matrix(1, 0, -slant, 1, 0, 0))
    c.move_to(0, 0); K._rgb(c, col); c.show_text(s); c.restore(); c.new_path()
    return e[4]


# ================================================================ faces
def _overlay(q, fn):
    """remember fn(c, th, spec) for the head of this person; seal() binds it to the finished pose"""
    q.setdefault("_ov", []).append(fn)
    return q


def seal(who, base, q):
    """last step of every face: base = the pose, q = the changes. Paints the remembered things over the head, turned like the head"""
    fns = q.pop("_ov", None)
    if fns:
        p = {**base, **q}; th, sp, old = K._theta(p), K.spec(who), p.get("head_overlay")

        def paint(c):
            if old:
                old(c)
            for fn in fns:
                c.save(); fn(c, th, sp); c.restore()
        q["head_overlay"] = paint
    return q


def _mouth_space(c, male, th):
    f = th / .93
    c.translate(math.sin(f * 1.11) * .85, .47); c.rotate(-.12 * f); c.scale((1 - .32 * abs(f)) * (.88 if male else 1.), .90 if male else 1.)


def own_mouth(p, k=1., open_=0., left=1., right=1., width=1., tears=0., t=0., tongue=0.):
    """replace the painted mouth: k 1 neat smile .. 0 straight .. -1 hanging corners; left / right multiply one corner; open_ 0..1 (voice);
    tears 0..1 = length of the tear tracks. Eyes and brows stay those of p["emo"]. Works with every move, turn and tilt of the head."""
    def paint(c, th, s):
        if abs(th) > 1.2:
            return
        c.save(); _mouth_space(c, s["male"], th)
        c.rectangle(-.31, -.160, .62, .42); c.restore(); c.save(); c.clip()                    # the skin of the ball again: the old mouth is gone
        K._skin_ball(c, K.C(s["skin"]), s["male"]); c.restore()
        if tears > 0:
            for d in (-1, 1):
                x, y, z = K._sph(d * .45, -.27, 1., th)
                if z < .18:
                    continue
                ln = (.28 + .36 * tears) * (.96 + .04 * math.sin(3 * t + d)); drop = (t * .75 + .4 * d) % 1.
                pts = [(x, y), (x + d * .035, y + ln * .5), (x + d * .01, y + ln)]
                c.push_group(); line(c, pts, "6fb0d8", .080); line(c, pts, "d2f2ff", .050); c.pop_group_to_source(); c.paint_with_alpha(.88)
                u = y + ln * drop; oval(c, x + d * .03 * math.sin(math.pi * drop), u, .050, .072, "f2fcff", "6fb0d8", .012)
        c.save(); _mouth_space(c, s["male"], th)
        w = .188 * width; b = .108 * k
        ly, ry = -b * .62 * left, -b * .62 * right                                              # the corners
        mid = b * .72
        if open_ > .04:
            h = .05 + .14 * open_
            c.new_path(); c.move_to(-w, ly); c.curve_to(-w * .4, mid * .55, w * .4, mid * .55, w, ry); c.curve_to(w * .75, mid + h * 1.05, -w * .75, mid + h * 1.05, -w, ly); c.close_path()
            K._rgb(c, "76202f"); c.fill_preserve(); c.save(); c.clip()
            c.rectangle(-w, min(ly, ry) - .02, 2 * w, abs(b) * .9 + .045); K._rgb(c, "fffdf6"); c.fill()   # a neat row of teeth
            oval(c, 0, mid + h * .92, w * .55, h * (.42 + .5 * tongue), "ea7286"); c.restore()
            c.new_path(); c.move_to(-w, ly); c.curve_to(-w * .4, mid * .55, w * .4, mid * .55, w, ry); c.curve_to(w * .75, mid + h * 1.05, -w * .75, mid + h * 1.05, -w, ly); c.close_path()
            K._rgb(c, "2b2030"); c.set_line_width(.026); c.stroke()
        else:
            line(c, _curve((-w, ly), (-w * .45, mid), (w * .45, mid), (w, ry)), "2b2030", .034)
        if k > .25:                                                                             # small creases: this smile is held
            for d, y, m in ((-1, ly, left), (1, ry, right)):
                if m > .3:
                    line(c, _curve((d * (w + .015), y - .035), (d * (w + .045), y - .01), (d * (w + .045), y + .02), (d * (w + .02), y + .045)), "2b2030", .018)
        c.restore()
    return _overlay(p, paint)


def _roar(c, th, s, k):
    """a mouth that is one whole word"""
    if abs(th) > 1.2:
        return
    c.save(); _mouth_space(c, s["male"], th); c.rectangle(-.31, -.16, .62, .42); c.restore(); c.save(); c.clip(); K._skin_ball(c, K.C(s["skin"]), s["male"]); c.restore()
    c.save(); _mouth_space(c, s["male"], th); rx, ry = .10 + .085 * k, .04 + .185 * k; y = .02 + .05 * k
    oval(c, 0, y, rx, ry, "6b1a28"); c.save(); c.new_path(); c.save(); c.translate(0, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip()
    c.rectangle(-rx, y - ry, 2 * rx, ry * .36); K._rgb(c, "fffdf6"); c.fill(); oval(c, 0, y + ry * .86, rx * .82, ry * .55, "e2707a"); c.restore()
    c.save(); c.translate(0, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore(); K._rgb(c, "2b2030"); c.set_line_width(.032); c.stroke(); c.restore()


def _curve(a, b, c_, d, n=14):
    return [K._bez(a, b, c_, d, i / n) for i in range(n + 1)]


def tremble(t, salt=0.):
    """(left, right) corner of the smile that must not stop"""
    return 1 + .16 * math.sin(TAU * 7.3 * t + salt) * (.5 + .5 * math.sin(2.1 * t + salt)), 1 + .16 * math.sin(TAU * 6.1 * t + 2 + salt) * (.5 + .5 * math.sin(1.7 * t + 1 + salt))


# ---------------------------------------------------------------- THE FORCED YES
TOK = dict(mouth=0., nod=.12, eyes=.30, end=1.15)             # seconds after the yes begins. The sound "tok" belongs to TOK["nod"].


def feel(who, t, *, yes=None, smile=False, out=None, fight=None, stay=False, voice=0., plain=False, d=1, salt=None, no=None, eyes=None, tears=None):
    """fn(pose) -> pose changes for one face. The signature of the film lives here and nowhere else.
    yes    second(s) of a TOK: 0 mouth says yes in a neat little smile, .12 head dips, .30 eyes look down at the mouth, then the old face comes back
    plain  TOK of Omar on the pole: mouth and head only, no smile
    smile  the town's order: the smile stays, eyes stay frightened and wet, corners tremble. With yes= it starts at that TOK (stay=True is the same)
    out    second at which this smile goes out (c07_n12)
    fight  (t0, t1) Rosie fights for the word: one corner falls, comes back, falls; at the end the tongue finds the N
    no     second at which the word breaks out: mouth and eyes say the same thing (c07_r2)
    tears  0..1 length of the tear tracks of the held smile (None = the story's own); eyes = another expression above the held mouth
    voice  0..1 opening of the mouth from the voice (Frame gives it)"""
    salt = (sum(map(ord, who)) % 97) * .37 if salt is None else salt
    hits = [] if yes is None else sorted(yes) if isinstance(yes, (tuple, list)) else [yes]
    past = [h for h in hits if t >= h]
    u = t - past[-1] if past else None
    held = (smile and not hits) or ((smile or stay) and bool(past))
    gone = out is not None and t >= out

    def apply(p):
        q = {}
        base = dict(p)
        if no is not None and t >= no:
            k = ramp(t, no, no + .10)
            q.update(emo="shout", mouth=0., look=(.35 * d, -.1), blink=.0); _overlay(q, lambda c, th, s_: _roar(c, th, s_, max(.9 * k * (1 - ramp(t, no + .7, no + 1.1)), voice, .12)))
            q["face_roll"] = base.get("face_roll", 0.) - d * .05 * bell(t, no, no + .4)
            return q
        if gone:
            v = t - out
            k = 1 - ramp(v, 0, .22)
            q.update(emo="sad" if v < .55 else "scared", mouth=0., look=(.2 * d, .1))
            if v < .55:
                own_mouth(q, k=1.55 * k - .55, tears=.8, t=t + salt)
            else:
                q["mouth"] = .5 + .4 * abs(math.sin(5 * v))
            return q
        if held and (u is None or u > TOK["end"] or fight):
            l, r = tremble(t, salt)
            k, tongue, op = 1., 0., voice
            if fight and t >= fight[0]:
                v = min(1., (t - fight[0]) / (fight[1] - fight[0]))
                # one corner goes down, comes back, goes down; then the other
                r *= 1 - 2.2 * ramp(v, .08, .24) + 2.0 * ramp(v, .32, .44) - 2.3 * ramp(v, .55, .72)
                l *= 1 - 1.3 * ramp(v, .62, .86)
                tongue = ramp(v, .78, .92); op = max(op, .32 * ramp(v, .76, .90))
                q["face_roll"] = base.get("face_roll", 0.) + .05 * math.sin(TAU * 5.3 * t) * ramp(v, .1, .4)
            q.update(emo=eyes or ("scared" if who in cast.LEADS else "sad"), mouth=0., blink=0., look=q.get("look", (.25 * d + .1 * math.sin(.9 * t + salt), .0)))
            own_mouth(q, k=k, open_=op if who in cast.LEADS else max(op, .10), width=1.22, left=l, right=r, tears=.55 + .35 * math.sin(salt) ** 2 if tears is None else tears, t=t + salt, tongue=tongue)
            return q
        if u is None:
            return q
        # the TOK itself
        dip = bell(u, TOK["nod"], TOK["nod"] + .26)
        q["face_roll"] = base.get("face_roll", 0.) + d * .17 * dip
        q["head_x"] = base.get("head_x", 0.) + d * .016 * dip
        q["lean"] = base.get("lean", 0.) + d * .035 * dip
        say = max(voice, .62 * bell(u, 0., .30))
        if plain:
            q.update(mouth=say)
            return q
        if u >= TOK["eyes"]:                                   # who said that?
            back = 1 - ramp(u, TOK["end"] - .25, TOK["end"])
            q.update(look=(.12 * d, 1. * back), blink=.0)
            if u < TOK["end"]:
                q["emo"] = "surprise"
        if u < TOK["end"] or stay or smile:
            q["mouth"] = 0.
            k = 1. if (stay or smile) else 1 - 1.3 * ramp(u, TOK["end"] - .30, TOK["end"] - .08)        # falls off like a sticker
            own_mouth(q, k=k, open_=say, t=t)
        return q
    return apply


def real_smile(t, at=.2, laugh=False, voice=0.):
    """the reverse: eyes first, then the mouth, no tok (Mia c05_n1, c08_m2, Omar c07_o4)"""
    def apply(p):
        q = {"look": (p.get("look", (0, 0))[0], -.05)}
        q["emo"] = "neutral" if t < at else "laugh" if laugh and t > at + .55 else "happy"
        if at <= t < at + .40:                                 # the eyes laugh, the mouth is still straight
            q["mouth"] = 0.; own_mouth(q, k=ramp(t, at + .18, at + .40), t=t)
        elif t >= at:
            q["mouth"] = voice if voice or not laugh else .45 + .4 * abs(math.sin(9 * t))
            if not laugh and not voice:
                own_mouth(q, k=1.15, t=t)
        return q
    return apply


# ---------------------------------------------------------------- things that belong to a head
def _moustache(c, th, t=0., up=0.):
    """Mister Pike. up 0..1 = the moustache is more surprised than he is"""
    x, y, z = K._sph(0, -.36, 1., th)
    c.save(); c.translate(x * .98, .355 - .07 * up); c.scale(1 - .28 * abs(math.sin(th)), 1)
    w = .30
    for lw, col in ((.028, "2c1c14"), (0, "5a3c28")):
        for d in (-1, 1):
            e = -.10 * up + .012 * math.sin(6 * t) * up
            c.new_path(); c.move_to(0, -.045); c.curve_to(d * w * .4, -.10, d * w * .9, -.04, d * w * 1.12, .07 + e * 1.4); c.curve_to(d * w * .8, .075 + e * .3, d * w * .3, .095, 0, .045); c.close_path()
            K._rgb(c, col); c.fill_preserve() if lw else c.fill()
            if lw:
                c.set_line_width(lw * 2); c.stroke()
    c.restore()


def _hood(c, th, col=cast.RAIN_YELLOW):
    """hood of the yellow raincoat, rain jumps off it"""
    k = math.sin(th)
    for grow, colr in ((.035, "7a5a12"), (0., col)):
        c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path()
        c.move_to(-1.12 - grow, 1.02 + grow); c.curve_to(-1.56 - grow, .2, -1.30 - grow, -1.18 - grow, -.10 * k, -1.38 - grow); c.curve_to(1.30 + grow, -1.18 - grow, 1.56 + grow, .2, 1.12 + grow, 1.02 + grow)
        c.curve_to(.5, 1.18 + grow, -.5, 1.18 + grow, -1.12 - grow, 1.02 + grow); c.close_path()
        c.new_sub_path(); c.save(); c.translate(.20 * k, .06); c.scale(.90 - grow, .92 - grow); c.arc(0, 0, 1, 0, TAU); c.restore()
        K._rgb(c, colr); c.fill(); c.restore()
    c.save(); c.translate(.20 * k, .06); c.scale(.93, .95); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore(); K._rgb(c, "d9a51e"); c.set_line_width(.05); c.stroke()


def _drips(c, th, t, salt=0):
    """soaked: strands stick to the forehead, drops run and fall"""
    for i, (a, ln) in enumerate(((-.42, .34), (-.10, .46), (.26, .38))):
        x, y, z = K._sph(a, .80, 1.02, th); x2, y2, z2 = K._sph(a * .9 + .05, .80 - ln * 1.25, 1.02, th)
        if min(z, z2) > .1:
            pts = _curve((x, y), (x + .06, y + .12), (x2 + .06, y2 - .1), (x2, y2))
            line(c, pts, "120d14", .085); line(c, pts, "2c1f22", .05)
    for i in range(4):
        k = (t * (.9 + .13 * i) + i * .27 + salt) % 1.; x = (-.78, -.3, .42, .84)[i]
        oval(c, x, -.35 + 1.5 * k * k + .2 * k, .035, .06, "d8f1ff", "5f8fb4", .012, 1 - .5 * k)


def _tired(c, th, t=0., flour=1.):
    """two days awake: grey shadows under red-rimmed eyes, flour on cheek and forehead"""
    if abs(th) > 1.2:
        return
    for d in (-1, 1):
        x, y, z = K._sph(d * .42, -.02, 1., th)
        if z > .15:
            w = .20 * max(.3, z)
            line(c, _curve((x - w, y + .27), (x - w * .5, y + .37), (x + w * .5, y + .37), (x + w, y + .27)), "8d7480", .042, .75)
            line(c, _curve((x - w * .9, y + .22), (x - w * .5, y + .29), (x + w * .5, y + .29), (x + w * .9, y + .22)), "c4524e", .026, .8)
    for lx, ly, rx, ry in ((.66, -.42, .14, .075), (.52, -.52, .07, .045), (-.30, .42, .12, .05)):
        x, y, z = K._sph(lx, ly, 1., th)
        if z > .1:
            oval(c, x, y, rx * z, ry, "fffaf0", None, 0, .85 * flour)


def nod_off(t):
    """0..1 lids of somebody who fights sleep: they sink, snap open, sink deeper"""
    u = (t % 3.2) / 3.2
    return .42 + .5 * ramp(u, .10, .48) - .62 * ramp(u, .50, .55) + .12 * ramp(u, .7, 1.)


def marks(who, stage="", lid="", t=0., tok_at=None):
    """fn(pose) that adds what always belongs to this person: moustache, hood, wet hair"""
    def apply(q):
        st = cast.state(lid) if lid else {}
        if who == "PIKE":
            up = bell(t, tok_at, tok_at + 1.1) ** .5 if tok_at is not None and tok_at < t < tok_at + 1.1 else 0.
            _overlay(q, lambda c, th, s_: _moustache(c, th, t, up))
        if who == "ROSIE" and st.get("chapter") == "c07":
            _overlay(q, lambda c, th, s_: _hood(c, th))
        if who in ("BEN", "OMAR") and st.get("storm"):
            _overlay(q, lambda c, th, s_: _drips(c, th, t, len(who) * .3))
        if who == "BAKER" and lid in cast.TIRED:
            _overlay(q, lambda c, th, s_: _tired(c, th, t)); q["blink"] = max(q.get("blink", 0.), nod_off(t))
        return q
    return apply


# ================================================================ small things
def _box(c, x, y, w, h, col, r=8, lw=4, edge="2b2630"):
    I.rrect(c, x, y, w, h, r); K._rgb(c, col); c.fill_preserve()
    if lw:
        K._rgb(c, edge); c.set_line_width(lw); c.stroke()
    c.new_path()


def armband(c, x, y, m, rot=0., air=1.):
    """one orange armband, centre; air 0..1 (blown up)"""
    c.save(); c.translate(x, y); c.rotate(rot); h = .088 * m * (.55 + .45 * air)
    _box(c, -.066 * m, -h, .132 * m, 2 * h, cast.BAND, .05 * m, max(1.4, .012 * m), "8f3f10"); _box(c, -.016 * m, -h * .94, .032 * m, h * 1.88, "fff3dc", 1, 0)
    oval(c, .038 * m, -h * .55, .014 * m, .014 * m, "fff3dc", "8f3f10", max(1, .006 * m)); c.restore()


def armbands(c, r, n=2):
    """on the upper arms of a rig. n = 1: the band on the arm at the left of the picture stays, the other arm is bare"""
    m = r["h"] / K.height(r["who"]) * K.PPM
    for sh, el, *_ in sorted(r["arms"], key=lambda a: a[0][0])[:n]:
        armband(c, sh[0] + (el[0] - sh[0]) * .60, sh[1] + (el[1] - sh[1]) * .60, m, math.atan2(el[1] - sh[1], el[0] - sh[0]))


def armband_afloat(s, x, d, t=None):
    """Thing for f.things: the lost armband drifts away (c06_n8 at the pole, c07_n6)"""
    def go(c, f):
        u = f.t if t is None else t
        X, Y = f.lens.pt(x + .22 * u, f.sea.at(x + .22 * u, d) + .03, d); m = f.lens.m(d)
        armband(c, X, Y, 1.5 * m, .3 * math.sin(1.7 * u)); oval(c, X, Y + .10 * m, .17 * m, .03 * m, "dbe9f4", None, 1, .7)
    return HB.Thing(d, go)


def whistle(c, r, blow=False):
    """yellow whistle on a cord round the neck; blow = between the teeth"""
    m = r["h"] / K.height(r["who"]) * K.PPM; (cx, cy), (hx, hy, R) = r["collar"], r["head"]
    if blow:
        x, y = hx + math.sin(r.get("yaw", 0)) * .50 * R, hy + .50 * R
    else:
        x, y = cx + .02 * m, cy + .23 * m
        line(c, [(cx - .085 * m, cy + .02 * m), (x, y), (cx + .085 * m, cy + .02 * m)], "3a2f3e", .016 * m)
    _box(c, x - .03 * m, y - .024 * m, .10 * m, .048 * m, "f2c230", .012 * m, max(1.2, .009 * m)); oval(c, x + .07 * m, y + .012 * m, .036 * m, .036 * m, "f2c230", "2b2630", max(1.2, .009 * m)); oval(c, x + .07 * m, y + .012 * m, .012 * m, .012 * m, "3a2a18")


def captain_band(c, r):
    """white band with C, a little too big (it slides down)"""
    m = r["h"] / K.height(r["who"]) * K.PPM; sh, el, *_ = max(r["arms"], key=lambda a: a[3])
    x, y = sh[0] + (el[0] - sh[0]) * .74, sh[1] + (el[1] - sh[1]) * .74
    c.save(); c.translate(x, y); c.rotate(math.atan2(el[1] - sh[1], el[0] - sh[0]) - math.pi / 2)
    _box(c, -.068 * m, -.036 * m, .136 * m, .072 * m, "fffdf4", .012 * m, max(1.2, .009 * m)); text(c, 0, 0, "C", .066 * m, "c23b3b"); c.restore()


def sash(c, r, words="PRESIDENT"):
    m = r["h"] / K.height(r["who"]) * K.PPM; (ax, ay), (bx, by) = r["collar"], r["hip"]
    a, b = (ax - .075 * m, ay + .055 * m), (bx + .115 * m, by - .02 * m)
    K._poly(c, [(a[0] - .045 * m, a[1] + .01 * m), (a[0] + .06 * m, a[1] - .035 * m), (b[0] + .035 * m, b[1] - .05 * m), (b[0] - .035 * m, b[1] + .055 * m)], "f4cf56", "7a5a12", .010 * m)
    c.save(); c.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.rotate(math.atan2(b[1] - a[1], b[0] - a[0])); text(c, 0, 0, words, .062 * m, "7a2f2a", w=.36 * m); c.restore()


def fire_helmet(c, r):
    hx, hy, R = r["head"]; k = math.sin(r.get("yaw", 0)); c.save(); c.translate(hx, hy - .10 * R); c.scale(R, R)
    c.new_path(); c.move_to(-1.30 - .1 * k, -.34); c.curve_to(-1.15, -1.75, 1.15, -1.75, 1.30 + .1 * k, -.34); c.curve_to(.6, -.12, -.6, -.12, -1.30 - .1 * k, -.34); c.close_path()
    K._rgb(c, "cf3a34"); c.fill_preserve(); K._rgb(c, "4a1a18"); c.set_line_width(.06); c.stroke()
    line(c, [(.1 * k, -1.36), (.1 * k, -.26)], "f4cf56", .13); oval(c, .42 * k, -.72, .26, .30, "f4cf56", "4a1a18", .04); c.restore()


def pizza_box(c, x, y, m, n=1, night=False):
    """n flat boxes; (x, y) = middle of the bottom edge"""
    PL.pizza(c, x, y, n, .062 * m, night)


def carry_boxes(r_c, r, n=1):
    """after=: boxes on both hands (move hold_box or carry)"""
    m = r["h"] / K.height(r["who"]) * K.PPM; a, b = r["hands"]["l"], r["hands"]["r"]
    PL.pizza(r_c, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .02 * m, n, .062 * m, False); M._hands(r_c, dict(who=r["who"], r=r))


def milk(c, x, y, m, level=.7):
    """glass bottle, (x, y) = middle of the base"""
    c.save(); c.translate(x, y); c.scale(m, m)
    def shape():
        c.new_path(); c.move_to(-.05, 0); c.line_to(-.05, -.16); c.curve_to(-.05, -.20, -.026, -.20, -.026, -.235); c.line_to(-.026, -.27); c.line_to(.026, -.27); c.line_to(.026, -.235); c.curve_to(.026, -.20, .05, -.20, .05, -.16); c.line_to(.05, 0); c.close_path()
    shape(); c.set_source_rgba(.86, .95, .97, .9); c.fill(); c.save(); shape(); c.clip(); c.rectangle(-.06, -.25 * level, .12, .3); K._rgb(c, "ffffff"); c.fill(); c.restore()
    shape(); K._rgb(c, "49566a"); c.set_line_width(.008); c.stroke(); _box(c, -.032, -.288, .064, .026, "e2574c", .008, .006); _box(c, -.05, -.115, .10, .055, "9fd8bd", .004, .004); text(c, 0, -.088, "MILK", .038, "25334a"); c.restore()


def bowl(c, x, y, m, wet=False):
    """cereal bowl, dry until the end"""
    oval(c, x, y - .055 * m, .088 * m, .026 * m, "fffaf0", "49566a", max(1.2, .007 * m))
    for i in range(9):
        a = i * 2.4; oval(c, x + .060 * m * math.sin(a) * (i % 3 + 1) / 3, y - (.060 + .008 * math.cos(a)) * m, .013 * m, .009 * m, "e0a24c", "8a5a20", max(.8, .003 * m))
    c.new_path(); c.move_to(x - .088 * m, y - .055 * m); c.curve_to(x - .07 * m, y + .012 * m, x + .07 * m, y + .012 * m, x + .088 * m, y - .055 * m); c.curve_to(x + .06 * m, y - .022 * m, x - .06 * m, y - .022 * m, x - .088 * m, y - .055 * m); c.close_path()
    K._rgb(c, "ef8a5a"); c.fill_preserve(); K._rgb(c, "49566a"); c.set_line_width(max(1.2, .007 * m)); c.stroke()


def cake(c, x, y, m, lit=True, t=0., blow=0., piece=False, card=""):
    """very small birthday cake with ONE candle "17"; blow -1..1 bends the flame (towards his mouth = the wish); piece = only the last piece; card = text"""
    w = .055 if piece else .13
    oval(c, x, y, (w + .05) * m, .018 * m, "ffffff", "49566a", max(1.2, .006 * m))
    _box(c, x - w * m, y - .10 * m, 2 * w * m, .10 * m, "b56a3c", .012 * m, max(1.2, .008 * m)); _box(c, x - w * m, y - .062 * m, 2 * w * m, .018 * m, "fff1d0", 0, 0)
    _box(c, x - (w + .006) * m, y - .125 * m, (2 * w + .012) * m, .042 * m, "f7a9bd", .018 * m, max(1.2, .007 * m))
    if not piece:
        _box(c, x - .016 * m, y - .235 * m, .032 * m, .115 * m, "fff3b8", .004 * m, max(1., .006 * m)); text(c, x, y - .175 * m, "17", .034 * m, "c23b3b")
        if lit:
            c.save(); c.translate(x, y - .24 * m); c.transform(cairo.Matrix(1, 0, -.9 * blow, 1, 0, 0)); f = 1 + .06 * math.sin(17 * t); halo(c, 0, -.03 * m, .30 * m, "ffd27a", .5)
            for r_, col in ((1., "ff9a2e"), (.6, "ffe27a")):
                c.new_path(); c.move_to(0, -.075 * m * r_ * f); c.curve_to(.03 * m * r_, -.03 * m * r_, .02 * m * r_, 0, 0, 0); c.curve_to(-.02 * m * r_, 0, -.03 * m * r_, -.03 * m * r_, 0, -.075 * m * r_ * f); K._rgb(c, col); c.fill()
            c.restore()
    if card:
        c.save(); c.translate(x + .26 * m, y); c.rotate(.04); _box(c, -.12 * m, -.15 * m, .24 * m, .15 * m, "fffdf4", .006 * m, max(1.2, .006 * m))
        ws = card.split(); k = math.ceil(len(ws) / 2); text(c, 0, -.10 * m, " ".join(ws[:k]), .036 * m, w=.21 * m); text(c, 0, -.048 * m, " ".join(ws[k:]), .036 * m, w=.21 * m); c.restore()


def halo(c, x, y, r, col, a=.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r); v = K.C(col); g.add_color_stop_rgba(0, *v, a); g.add_color_stop_rgba(1, *v, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, TAU); c.fill()


def question_smoke(c, x, y, m, u):
    """after the candle: one thread of smoke that ends as a small question mark (u = seconds)"""
    k = ramp(u, 0, 1.4)
    pts = [(0, 0), (.012, -.05), (-.010, -.10), (.004, -.15), (.0, -.19), (.03, -.225), (.055, -.26), (.035, -.30), (-.005, -.305), (-.03, -.275)]
    n = max(2, round(k * (len(pts) - 1)) + 1); q = [(x + a * m, y + b * m) for a, b in pts[:n]]
    c.push_group(); line(c, q[:4], "dfe3ee", .010 * m); line(c, q[4:] if n > 5 else q[:2], "dfe3ee", .015 * m); c.pop_group_to_source(); c.paint_with_alpha(.85 * (1 - ramp(u, 1.8, 2.8)))


def rod(c, r, hand="r", d=1, sea_y=None, bite=0.):
    """fishing rod in the hand, line down to the float at sea_y"""
    m = r["h"] / K.height(r["who"]) * K.PPM; x, y = r["hands"][hand]; tip = (x + d * 1.25 * m, y - (.75 - .12 * bite) * m)
    pts = _curve((x - d * .16 * m, y + .10 * m), (x + d * .4 * m, y - .25 * m), (x + d * .9 * m, y - .62 * m), tip)
    line(c, pts, "3d2a1c", .034 * m); line(c, pts, "c98a4c", .018 * m); oval(c, x + d * .05 * m, y + .015 * m, .04 * m, .04 * m, "5b6874", "25303c", 2)
    e = (tip[0] + d * .10 * m, sea_y if sea_y else y + .9 * m); line(c, _curve(tip, (tip[0], tip[1] + .3 * m), (e[0], e[1] - .3 * m), e), "f4f7fa", max(1.3, .006 * m)); oval(c, *e, .035 * m, .045 * m, "fff6ea", "7a2a22", 2)
    M._hands(c, dict(who=r["who"], r=r), hand)


def crisps(c, r, hand="r"):
    m = r["h"] / K.height(r["who"]) * K.PPM; x, y = r["hands"][hand]
    c.save(); c.translate(x, y); c.rotate(-.12); K._poly(c, [(-.085 * m, -.17 * m), (.085 * m, -.17 * m), (.075 * m, .10 * m), (-.075 * m, .10 * m)], "f2c230", "7a4a12", .009 * m)
    oval(c, 0, -.03 * m, .058 * m, .05 * m, "fff6dc"); text(c, 0, -.03 * m, "CRISPS", .034 * m, "a3372c", w=.10 * m)
    for i in range(4):
        oval(c, (-.05 + .033 * i) * m, (-.175 - .012 * (i % 2)) * m, .028 * m, .020 * m, "f0b850", "8a5a20", .004 * m)
    c.restore(); M._hands(c, dict(who=r["who"], r=r), hand)


def gold_chain(c, x0, x1, y, m):
    """gold chain links (studio barrier, c06): from (x0, y) to (x1, y), hanging"""
    n = max(4, round(abs(x1 - x0) / (.075 * m)))
    for i in range(n + 1):
        k = i / n; x, v = x0 + (x1 - x0) * k, y + 4 * k * (1 - k) * .16 * m
        c.save(); c.translate(x, v); c.rotate((1 - 2 * k) * .5); c.scale(1, .55 if i % 2 else 1.); c.new_path(); c.arc(0, 0, .034 * m, 0, TAU); c.restore()
        K._rgb(c, "6b4a10"); c.set_line_width(.026 * m); c.stroke_preserve(); K._rgb(c, "ffcf4a"); c.set_line_width(.014 * m); c.stroke()


def phone_screen(kind, t=0.):
    """screen= for OB.phone: "tv" (CITY TV calls), "help" (EMERGENCY)"""
    def paint(c, w, h):
        c.rectangle(0, 0, w, h); K._rgb(c, "3a1f4a" if kind == "tv" else "8f1f26"); c.fill()
        a, b, col = ("CITY TV", "LIVE TONIGHT", "ffbf50") if kind == "tv" else ("EMERGENCY", "SLIDE TO CALL", "fff4da")
        oval(c, w / 2, h * .30, w * (.20 + .02 * math.sin(9 * t)), w * (.20 + .02 * math.sin(9 * t)), col); text(c, w / 2, h * .30, "TV" if kind == "tv" else "!", w * .2, "3a1f2a")
        text(c, w / 2, h * .56, a, w * .17, "fffaf0", w=w * .88); text(c, w / 2, h * .70, b, w * .10, col, w=w * .86)
        for d, k in ((-1, "e2574c"), (1, "58b368")):
            oval(c, w * (.5 + .25 * d), h * .87, w * .11, w * .11, k)
    return paint


def ball(c, x, y, m, rot=0.):
    r = .11 * m; oval(c, x, y - r, r, r, "fffef8", "25303c", max(1.5, .010 * m)); c.save(); c.translate(x, y - r); c.rotate(rot); c.new_path(); c.arc(0, 0, r * .97, 0, TAU); c.clip()
    for i in range(6):
        a = i * TAU / 5; u, v, k = (0, 0, .34) if i == 5 else (math.cos(a) * r * .92, math.sin(a) * r * .92, .30)
        K._poly(c, [(u + r * k * math.cos(j * TAU / 5 - .3), v + r * k * math.sin(j * TAU / 5 - .3)) for j in range(5)], "2f3746")
    c.restore()


def tin(c, x, y, m, lid=0.):
    """tin of beans; lid 0..1 = the lid flies (c08_n3)"""
    _box(c, x - .042 * m, y - .11 * m, .084 * m, .11 * m, "b9c4cc", .006 * m, max(1.2, .007 * m)); _box(c, x - .042 * m, y - .085 * m, .084 * m, .06 * m, "d9644a", 0, 0); text(c, x, y - .055 * m, "BEANS", .026 * m, "fff4da", w=.075 * m)
    c.save(); c.translate(x + .22 * m * lid, y - .112 * m - .42 * m * math.sin(math.pi * .62 * lid)); c.rotate(7 * lid); oval(c, 0, 0, .044 * m, .012 * m, "e6edf0", "49566a", max(1.2, .006 * m)); c.restore()


def ask(c, x, y, sign="?", r=46, t=0., tail=None, torn=0.):
    """small bubble with ? (works) or ! (does nothing). torn 0..1: the wind takes it (c07_n5). tail = mouth point"""
    k = min(1., t / .16) if t < .16 else 1 + .05 * math.sin(6 * t)
    if k <= 0:
        return
    c.save(); c.translate(x + torn * 5 * r, y - torn * 1.6 * r - .6 * r * math.sin(torn * 9)); c.rotate(torn * 2.2); c.scale(k * (1 - .5 * torn), k * (1 - .5 * torn))
    if tail and not torn:
        a = math.atan2(tail[1] - y, tail[0] - x); q = (math.cos(a) * r * 1.6, math.sin(a) * r * 1.6)
        K._poly(c, [(math.cos(a + .35) * r * .95, math.sin(a + .35) * r * .95), q, (math.cos(a - .35) * r * .95, math.sin(a - .35) * r * .95)], "ffffff", "2b2630", r * .08)
    oval(c, 0, 0, r, r, "ffffff", "2b2630", r * .08); text(c, 0, 0, sign, r * 1.35, "2b2630" if sign == "?" else "b9b4b0"); c.restore()


# ================================================================ the No Book
def book(c, x, y, m, state="flat", rot=0., view="front", band=True):
    """THE NO BOOK closed. (x, y) = middle. state flat | wet (dark, drops) | wavy (dried: thick, swollen pages). view front | side (lies on a table, (x, y) = middle of the base)"""
    red = dict(flat="c23b3b", wet="7d2830", wavy="b04038")[state]; paper = dict(flat="fff6df", wet="c9b896", wavy=WAVY)[state]
    lw = max(1.3, .009 * m); c.save(); c.translate(x, y); c.rotate(rot)
    if view == "side":
        th = .10 if state == "flat" else .15
        K._rgb(c, paper); c.rectangle(-.15 * m, -th * m, .30 * m, th * m); c.fill_preserve(); K._rgb(c, "5a3a30"); c.set_line_width(lw); c.stroke()
        for i in range(5):
            v = -th * m * (i + .8) / 5.6; w_ = 0 if state == "flat" else .008 * m
            line(c, [((-.15 + .02 * j) * m, v + w_ * math.sin(j * 1.9 + i)) for j in range(16)], "cdb48a", lw * .6)
        _box(c, -.165 * m, -(th + .022) * m, .33 * m, .024 * m, red, .006 * m, lw); _box(c, -.165 * m, -.012 * m, .33 * m, .024 * m, red, .006 * m, lw)
        if band:
            _box(c, .06 * m, -(th + .026) * m, .022 * m, (th + .036) * m, "e8c77a", 2, lw * .7)
        c.restore(); return
    w, h = .125 * m, .165 * m
    for i in range(3 if state == "flat" else 5):
        o = (i + 1) * .006 * m; j = 0 if state == "flat" else .007 * m * math.sin(i * 2.2)
        c.new_path(); c.move_to(-w + o, -h + o + j); c.line_to(w + o, -h + o)
        for k in range(9):
            c.line_to(w + o + (0 if state == "flat" else .007 * m * math.sin(k * 1.7 + i)), -h + o + (k + 1) * 2 * h / 9)
        c.line_to(-w + o, h + o); c.close_path(); K._rgb(c, paper); c.fill_preserve(); K._rgb(c, "8a6a4a"); c.set_line_width(lw * .6); c.stroke()
    _box(c, -w, -h, 2 * w, 2 * h, red, .012 * m, lw); _box(c, -w, -h, .028 * m, 2 * h, "7a2428", .008 * m, 0)
    _box(c, -.086 * m, -.115 * m, .148 * m, .105 * m, paper, .004 * m, lw * .7); text(c, -.012 * m, -.083 * m, "THE", .032 * m); text(c, -.012 * m, -.042 * m, "NO BOOK", .042 * m, w=.132 * m)
    if state == "wet":
        for i in range(5):
            oval(c, (-.08 + .04 * i) * m, (.02 + .03 * (i * 7 % 4)) * m, .007 * m, .012 * m, "bfe3f4")
    if state == "wavy":
        for i in range(3):
            line(c, [((-.09 + .02 * j) * m, (.05 + .035 * i + .006 * math.sin(j * 1.3 + i)) * m) for j in range(11)], "8f3230", lw * .8)
    if band and state == "flat":
        _box(c, .072 * m, -h * 1.02, .020 * m, 2.04 * h, "e8c77a", 2, lw * .7)
    c.restore()


def open_book(c, x, y, m, state="wavy", rot=0., mark="ROSIE"):
    """open book held up (c07_b1) or in the hands: (x, y) = middle of the spine; the right page shows 413 ROSIE and the EMPTY field"""
    p = WAVY if state != "flat" else PAPER; lw = max(1.3, .008 * m); c.save(); c.translate(x, y); c.rotate(rot)
    _box(c, -.235 * m, -.155 * m, .47 * m, .32 * m, "b04038", .012 * m, lw)
    for d in (-1, 1):
        w_ = [0. if state == "flat" else .007 * m * math.sin(k * 1.5 + d) for k in range(10)]
        c.new_path(); c.move_to(0, -.135 * m); [c.line_to(d * .024 * m * k, -.148 * m + w_[k]) for k in range(1, 10)]; c.line_to(d * .218 * m, .145 * m); [c.line_to(d * .024 * m * k, .145 * m + w_[k]) for k in range(9, 0, -1)]; c.line_to(0, .152 * m); c.close_path()
        K._rgb(c, p); c.fill_preserve(); K._rgb(c, "6a4a3a"); c.set_line_width(lw); c.stroke()
        for i in range(5):
            line(c, [(d * .02 * m, (-.095 + .045 * i) * m), (d * .205 * m, (-.095 + .045 * i) * m)], BLUE_LINE, lw * .7)
            if d < 0:
                text(c, -.112 * m, (-.11 + .045 * i) * m, ("410 a dog NO", "411 ice cream NO", "412 Rosie NO")[i] if i < 3 else "", .030 * m, w=.17 * m)
    if mark:
        text(c, .112 * m, -.075 * m, "413", .055 * m); text(c, .112 * m, -.005 * m, mark, .062 * m, w=.17 * m); I.rrect(c, .035 * m, .045 * m, .155 * m, .068 * m, 3); K._rgb(c, "c23b3b"); c.set_line_width(lw * 1.3); c.stroke()
    c.restore()


NAMES = ("bus driver", "chess club", "Gran", "football team", "Mister Pike", "the zoo", "a dog", "the dentist", "Uncle Ray", "the library", "a duck", "ice cream man", "Mum", "the choir")
HAND = "Nunito"


def rows_before(n, count):
    """[(number, who, "NO")] of the lines above number n (always the same names at the same numbers)"""
    return [(k, "Rosie (milk)" if k == 412 else NAMES[(k * 5) % len(NAMES)], "NO") for k in range(n - count, n)]


def page(c, rows=None, t=0., wavy=False, write=None, box=(300, 60, 1800, 1230), title=True, mouths=0., rub=None, finger=None):
    """full-frame page of the No Book: No. | WHO | ANSWER.
    rows   [(number, who, answer[, hand])]; hand "ben" (neat, dark blue) or "rosie" (big, round, pink-red). answer "" = empty field, None = no field (a rule)
    write  (row, column 0..2 or "rule", t0, seconds): this field is being written now, a pen follows it
    mouths 0..1: small mouths open in the writing (c04_n8). finger = row that a finger points at; (row, "answer") = it points at the answer field of that row"""
    x, y, w, h = box; rows = rows if rows is not None else rows_before(412, 6) + [(412, "Rosie (milk)", "NO")]
    paper = WAVY if wavy else PAPER
    wob = (lambda i, k: 9 * math.sin(k * .55 + i * 1.3) + 5 * math.sin(k * 1.3 + i)) if wavy else (lambda i, k: 0.)
    c.save()
    for o, col in ((26, "7d2830"), (14, "e6d3a8"), (0, paper)):
        c.new_path(); c.move_to(x - (18 if o == 26 else 0), y - (12 if o == 26 else 0))
        for k in range(1, 25):
            c.line_to(x + w * k / 24 + o, y + (wob(0, k) if o < 26 else -12))
        for k in range(1, 19):
            c.line_to(x + w + o + (wob(3, k) if o < 26 else 0), y + h * k / 18 + o * .6)
        for k in range(23, -1, -1):
            c.line_to(x + w * k / 24 + o * .5, y + h + (wob(5, k) if o < 26 else 0) + o * .6)
        c.close_path(); K._rgb(c, col); c.fill_preserve(); K._rgb(c, "5a4036"); c.set_line_width(5); c.stroke()
    if wavy:                                                   # it got wet and dried: soft waves, one stain
        for i in range(6):
            v = y + h * (i + .7) / 6.4
            pts = [(x + 14 + (w - 28) * k / 24, v + wob(i, k) * 1.6) for k in range(25)]; line(c, pts, "dcc792", 16, .35); line(c, [(a, b + 13) for a, b in pts], "fff8e4", 9, .6)
        c.save(); c.translate(x + w * .46, y + h * .80); c.scale(1.4, 1); c.new_path(); c.arc(0, 0, 120, 0, TAU); c.restore(); K._rgb(c, "c9a56a", .16); c.fill_preserve(); K._rgb(c, "b08a4a", .35); c.set_line_width(5); c.stroke()
    top = y + (120 if title else 30); n = len(rows); rh = min(150, (h - (top - y) - 40) / max(n, 1)); cols = (x + w * .035, x + w * .20, x + w * .72, x + w * .97)
    if title:
        for s_, a, b in zip(("No.", "WHO", "ANSWER"), cols, cols[1:]):
            text(c, a + 16, y + 74, s_, 46, "9a5a50", align="l")
        line(c, [(cols[0], top), (cols[3], top)], "d0705e", 6)
    for a in cols[1:3]:
        line(c, [(a - 14, y + 30), (a - 14, y + h - 30)], "e8a49a", 4)
    pen = None
    for i, row in enumerate(rows):
        num, who, ans, *hand = row; hand = hand[0] if hand else "ben"; yy = top + rh * (i + 1); base = yy - rh * .40
        line(c, [(cols[0] + (cols[3] - cols[0]) * k / 12, yy + wob(i, k) * .4) for k in range(13)], BLUE_LINE, 4)
        for j, s_ in enumerate((str(num) if num else "", who, ans)):
            a, b = cols[j] + 16, cols[j + 1] - 30; col = "c2486a" if hand == "rosie" and j else PEN; hgt = rh * (.66 if hand == "rosie" and j else .54)
            if j == 2 and s_ is None:                          # a rule, not a person: no answer field
                continue
            if j == 1 and ans is None:
                b = cols[3] - 20
            if j == 2 and not s_:
                I.rrect(c, a - 8, yy - rh * .86, b - a + 20, rh * .76, 10); c.save(); c.set_dash([18, 12]); K._rgb(c, "c9b28a"); c.set_line_width(4); c.stroke(); c.restore(); continue
            k = 1.
            if write and write[0] == i and write[1] == j:
                k = min(1., max(0., (t - write[2]) / write[3]))
            elif write and write[0] == i and write[1] != "rule" and j > write[1]:
                k = 0. if t < write[2] + write[3] else 1.
            if k <= 0:
                pen = (a, base) if write and write[0] == i and write[1] == j else pen; continue
            c.save(); c.select_font_face(HAND, 0, 1); c.set_font_size(hgt); tw = min(b - a, c.text_extents(s_)[4])
            c.rectangle(a - 12, yy - rh * 1.05, (tw + 24) * k, rh * 1.1); c.clip(); text(c, a, base, s_, hgt, col, HAND, align="l", slant=.0 if hand == "rosie" else .12, w=b - a); c.restore()
            if k < 1:
                pen = (a + tw * k, base + rh * .12 * math.sin(26 * t))
            if mouths and j == 2 and s_.startswith("NO"):
                op = mouths * abs(math.sin(5.2 * t + i * 1.7)); u, v = a + tw + 58, base
                oval(c, u, v, 34, 8 + 26 * op, "76202f", PEN, 5); oval(c, u, v + 14 * op, 17, 11 * op, "ea7286")
        if write and write[0] == i and write[1] == "rule" and t >= write[2]:
            k = min(1., (t - write[2]) / write[3]); a, b = cols[0], cols[3]; line(c, [(a, yy - 8), (a + (b - a) * k, yy - 8 + 3 * math.sin(9 * k))], PEN, 7)
            if k < 1:
                pen = (a + (b - a) * k, yy - 8)
    if finger is not None:
        row_, field = finger if isinstance(finger, tuple) else (finger, None)
        pointing_hand(c, cols[2] + 150 if field else cols[1] + 380, top + rh * (row_ + 1) - rh * (.22 if field else .28), 1.5)
    if rub is not None:                                        # he rubs, the ink stays
        u, v = cols[1] + 380 + 130 * math.sin(11 * rub), top + rh * n - rh * .45
        for i in range(9):
            oval(c, u - 90 + (i * 53) % 210, v + 40 + (i * 29) % 34, 9, 5, "e58b97")
        c.save(); c.translate(u, v); c.rotate(-.5); _box(c, -62, -36, 124, 72, "f2a9b8", 12, 5); _box(c, 6, -36, 56, 72, "5b8fae", 10, 5); c.restore()
    if pen:
        c.save(); c.translate(*pen); c.rotate(.62); K._poly(c, [(0, 0), (-13, -40), (13, -40)], "f0d2a8", PEN, 4); _box(c, -14, -330, 28, 292, "e9b24a", 8, 5); _box(c, -14, -330, 28, 34, "c23b3b", 8, 5); c.restore()
    c.restore()


def pointing_hand(c, x, y, k=1., sleeve=K.BLUE, skin="f2c9a4"):
    """a finger from below, its tip at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(-.35); c.scale(k, k); e = "8a5a44"
    line(c, [(10, 250), (20, 520)], "173a72", 176); line(c, [(10, 250), (20, 520)], sleeve, 160)
    oval(c, 6, 178, 74, 82, skin, e, 7); line(c, [(0, 28), (0, 140)], e, 60); line(c, [(0, 28), (0, 150)], skin, 47)
    for i in range(3):
        oval(c, 34 + i * 17, 128 + i * 17, 24, 30, skin, e, 5)
    oval(c, -52, 178, 24, 46, skin, e, 5); oval(c, 0, 14, 14, 12, "ffe4cf"); c.restore()


def framed_page(c, x, y, m, crooked=0.):
    """c08_n5: 413 ROSIE NO! in a gold frame, signed with a flourish and a star. (x, y) = middle"""
    c.save(); c.translate(x, y); c.rotate(crooked); w, h, lw = .23 * m, .29 * m, max(1.5, .008 * m)
    _box(c, -w, -h, 2 * w, 2 * h, "e9b949", .012 * m, lw, "6b4a10"); _box(c, -w * .84, -h * .87, w * 1.68, h * 1.74, WAVY, 2, lw, "6b4a10")
    for i in range(7):
        line(c, [(-w * .76, -h * .62 + i * h * .23), (w * .76, -h * .62 + i * h * .23)], BLUE_LINE, lw * .7)
    text(c, 0, -h * .60, "413", .105 * m); text(c, 0, -h * .27, "ROSIE", .10 * m, "c2486a", w=w * 1.4); text(c, 0, h * .15, "NO!", .19 * m, "c23b3b")
    line(c, _curve((-w * .55, h * .58), (-w * .2, h * .36), (0, h * .80), (w * .28, h * .52)), "c2486a", .013 * m); text(c, -w * .2, h * .54, "Rosie", .066 * m, "c2486a", slant=.25)
    K._star(c, w * .52, h * .55, .045 * m, K.C("c2486a")); c.restore()


# ---------------------------------------------------------------- film transition: a page of the No Book turns across the picture
TURN = .5


def page_turn(c, k, back=False, wavy=False, word="NO", w=1920, h=1080):
    """screen space. k 0..1: the page comes in from the right (back: from the left), covers everything at .5, leaves. Call it for BOTH shots:
    k = .5 + (u - duration)/TURN at the end of the old shot, k = .5 + u/TURN at the start of the new one (q.turns does it)"""
    if not 0 < k < 1:
        return
    e = k * k * (3 - 2 * k); c.save()
    if back:
        c.translate(w, 0); c.scale(-1, 1)
    lead, trail = w * (1.18 - 2.36 * min(1., e * 1.0) * 1.0), w * (2.36 - 2.36 * e + .0)
    lead = w * 1.10 - w * 2.35 * e; trail = lead + w * 1.25
    bend = 150 * math.sin(math.pi * k); wob = (lambda i: 13 * math.sin(i * 1.1 + 3 * k)) if wavy else (lambda i: 0.)

    def edge(x0, b):
        return [(x0 + b * math.sin(math.pi * i / 16) + wob(i), -20 + (h + 40) * i / 16) for i in range(17)]
    L_, R_ = edge(lead, -bend), edge(trail, bend * .4)
    g = cairo.LinearGradient(lead - 130, 0, lead, 0); g.add_color_stop_rgba(0, .1, .07, .1, 0); g.add_color_stop_rgba(1, .1, .07, .1, .42); c.rectangle(lead - 230, 0, 240, h); c.set_source(g); c.fill()
    c.new_path(); [c.line_to(*q_) for q_ in L_]; [c.line_to(*q_) for q_ in R_[::-1]]; c.close_path()
    paper = K.C(WAVY if wavy else PAPER); c.set_source_rgb(*paper); c.fill_preserve(); c.save(); c.clip()
    for i in range(1, 9):
        y = i * h / 8.6; line(c, [(lead - 200 + j * 160, y + (7 * math.sin(j * 1.2 + i) if wavy else 0)) for j in range(20)], BLUE_LINE, 5)
    line(c, [(lead + w * .16, 0), (lead + w * .16, h)], "e8a49a", 6)
    if back:                                                   # writing is never mirrored
        c.save(); c.translate(lead + w * .62, h * .51); c.scale(-1, 1); text(c, 0, 0, "… " + word, 170, PEN, slant=.12); c.restore()
    else:
        text(c, lead + w * .62, h * .51, "… " + word, 170, PEN, slant=.12)
    g = cairo.LinearGradient(lead, 0, lead + 260, 0); g.add_color_stop_rgba(0, 1, 1, 1, .75); g.add_color_stop_rgba(.35, .75, .62, .45, .30); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint(); c.restore()
    c.new_path(); [c.line_to(*q_) for q_ in L_]; K._rgb(c, "6a4a3a"); c.set_line_width(6); c.stroke(); c.new_path(); [c.line_to(*q_) for q_ in R_]; c.stroke(); c.restore()


def turns(c, shot, u, *, out=(), into=(), back=(), wavy=None):
    """call it in the chapter's overlay(): out = actions whose END is covered by the page, into = actions whose START is; back = the ones that go back in time.
    The two halves of one cut must stand in out and into (of two chapter files, when the cut is a chapter change)."""
    lid = shot.line["id"]; wv = cast.after(lid, "c04_n9") if wavy is None else wavy
    if shot.action in out:
        page_turn(c, .5 + (u - shot.duration) / TURN, shot.action in back, wv)
    if shot.action in into:
        page_turn(c, .5 + u / TURN, shot.action in back, wv)


def flutter(c, t, n=6, seconds=3., w=1920, h=1080):
    """c01_n6: NO, NO, NO, NO: pages turn backwards faster and faster, sun shines through at the end (screen space, full frame)"""
    u = min(.9999, max(0., t / seconds)); f = u ** 1.8 * n; i = int(f)
    K._rgb(c, PAPER); c.paint()
    for j in range(1, 9):
        line(c, [(0, j * h / 8.6), (w, j * h / 8.6)], BLUE_LINE, 5)
    text(c, w * .5, h * .5, "NO", 260, PEN, slant=.12)
    g = cairo.RadialGradient(w * .5, h * .42, 40, w * .5, h * .42, w * .7); k = ramp(u, .45, 1.); g.add_color_stop_rgba(0, 1, .97, .72, .98 * k); g.add_color_stop_rgba(1, 1, .86, .45, .55 * k); c.set_source(g); c.paint()
    page_turn(c, f - i, True, False)


# ================================================================ big hands (INSERTs of the storm)
def _finger(c, pts, r, skin, edge):
    line(c, pts, edge, 2 * r + 9); line(c, pts, skin, 2 * r)


def big_hand(c, x, y, k, pose="open", rot=0., skin="f2c9a4", sleeve="2362b4", wet=True, t=0., side=1, bands=False):
    """INSERT hand. (x, y) = wrist, the arm comes from behind it along -rot. pose: open (palm up, waiting) | fist | reach | hold (fingers round something in front of the palm).
    k = scale (1: a hand about 330 px long). side -1 mirrors the thumb"""
    e = "%02x%02x%02x" % tuple(round(v * .55 * 255) for v in K.C(skin)); hi = "%02x%02x%02x" % tuple(min(255, round(v * 255 + 16)) for v in K.C(skin))
    dk = "%02x%02x%02x" % tuple(round(v * .62 * 255) for v in K.C(sleeve))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k * side); c.set_line_join(cairo.LINE_JOIN_ROUND)
    line(c, [(-900, 14), (-90, 4)], dk, 196); line(c, [(-900, 14), (-96, 4)], sleeve, 182); line(c, [(-860, 52), (-120, 44)], dk, 18, .4)
    if bands:
        _box(c, -560, -118, 190, 252, cast.BAND, 60, 10, "8f3f10"); _box(c, -486, -112, 44, 240, "fff3dc", 4, 0)
    _box(c, -112, -88, 60, 184, sleeve, 26, 8, dk)
    line(c, [(-60, 2), (30, 2)], e, 124); line(c, [(-70, 2), (30, 2)], skin, 114)
    if pose == "open":
        for i, (a, ln) in enumerate(((-.36, 150), (-.10, 176), (.13, 170), (.38, 138))):
            b = (118 + 6 * math.cos(a), -56 + 37 * i); sw = .03 * math.sin(2.1 * t + i)
            _finger(c, _curve(b, (b[0] + ln * .4, b[1] + ln * .30 * a), (b[0] + ln * .75, b[1] + ln * (.75 * a + sw)), (b[0] + ln, b[1] + ln * (a + sw) * .9)), 20, skin, e)
        oval(c, 72, 0, 98, 84, skin, e, 9); _finger(c, _curve((34, -62), (60, -112), (100, -136), (146, -142)), 22, skin, e); oval(c, 60, -40, 40, 34, skin)
        oval(c, 84, 6, 60, 50, hi); line(c, _curve((52, -44), (84, -20), (92, 24), (70, 62)), e, 5, .55); line(c, _curve((120, -36), (102, -16), (92, -8), (66, -6)), e, 5, .45)
    elif pose == "reach":
        for i, (a, ln) in enumerate(((-.22, 150), (-.05, 172), (.10, 164), (.26, 134))):
            b = (112, -50 + 34 * i); _finger(c, [b, (b[0] + ln * .5, b[1] + ln * .5 * a), (b[0] + ln, b[1] + ln * a * 1.2)], 19, skin, e)
        oval(c, 66, 0, 88, 78, skin, e, 9); _finger(c, _curve((30, 58), (70, 100), (110, 112), (150, 104)), 21, skin, e); oval(c, 60, 34, 36, 34, skin)
    else:
        oval(c, 62, 0, 92, 84, skin, e, 9)
        for i in range(4):
            v = -60 + 38 * i; q_ = [(74, v), (128, v + 2), (122 if pose == "hold" else 106, v + 14)]; _finger(c, q_, 20, skin, e)
            line(c, [(118, v + 19), (74, v + 19)], e, 5, .6)
        _finger(c, _curve((10, -58), (50, -98), (96, -92), (120, -70)) if pose == "fist" else _curve((10, 64), (50, 102), (96, 104), (128, 84)), 22, skin, e)
    if wet:
        for i in range(7):
            u = (i * .37 + t * .5) % 1; oval(c, -40 + (i * 61) % 230, -60 + (i * 47) % 110 + 26 * u, 6, 9, "e8f7ff", "6fa3c4", 2, .9)
    c.restore()


def _sea_back(c, t, dark_=True, y=760):
    """black water and rain behind an insert (plate space 2400 x 1350)"""
    g = cairo.LinearGradient(0, 0, 0, 1350); g.add_color_stop_rgb(0, *K.C("16203c")); g.add_color_stop_rgb(1, *K.C("0d1a34")); c.set_source(g); c.paint()
    halo(c, 330, 170, 760, "ffc060", .34)
    for i in range(6):
        v = y - 260 + i * 130; col = ("1b3156", "234169", "1c3a62", "2c5078", "1d3c66", "16305a")[i]
        c.new_path(); c.move_to(-10, 1360)
        for k in range(61):
            x = k * 40; c.line_to(x, v + (16 + 7 * i) * math.sin(x * .0052 + i * 1.9 + t * (1.1 + .1 * i)) + 8 * math.sin(x * .013 - t * 1.7 + i))
        c.line_to(2410, 1360); c.close_path(); K._rgb(c, col); c.fill_preserve(); K._rgb(c, "7fa6c4", .45); c.set_line_width(4 + i); c.stroke()


def _rain(c, t, a=.5):
    rnd = random.Random(5); c.set_line_width(3.5)
    for i in range(120):
        x, v = rnd.uniform(-100, 2500), rnd.uniform(1500, 2300); y = (rnd.uniform(0, 1500) + v * t) % 1500 - 80
        c.move_to(x - y * .12, y); c.rel_line_to(-9, 74)
    c.set_source_rgba(.78, .88, 1., a); c.stroke()


def insert_grip(s, state="locked", bands=2, t0=.5, blind=False):
    """INSERT of c01_n1/3, c07_n4/1, c07_n5/3, c07_n13/1: two arms round the red pole. state locked | strain (fingers try to open, shake, close) | open (from t0 on)"""
    t = s.u
    def go(c):
        _sea_back(c, s.t); x = 1200; skin = K.spec("OMAR")["skin"]; sl = cast.soaked("OMAR")["top"]
        op = ramp(t, t0, t0 + .35) if state == "open" else .10 * (bell(t, t0, t0 + 1.) + bell(t, t0 + 1.1, t0 + 2.)) if state == "strain" else 0.
        sh = 5 * math.sin(TAU * 9 * t) * (state == "strain")
        def arm(side):                                         # one forearm from its own side, round the pole
            y = 560 if side > 0 else 790; back = side * 430 * op
            c.save(); c.translate(x + side * (150 + 360 * op) + sh, y - 130 * op); c.scale(-side, 1)
            pose = "reach" if op > .5 else "hold"; big_hand(c, 0, 0, 1.55, pose, -.06 - .55 * op, skin, sl, True, t, 1, bands >= (2 if side > 0 else 1)); c.restore()
        if op <= .5:
            arm(-1)
        for w, col in ((176, "3b1016"), (158, "b32d33"), (40, "e2675f")):
            line(c, [(x + (-38 if w == 40 else 0), -60), (x + (-38 if w == 40 else 0), 1420)], col, w)
        for y in (150, 1130):
            _box(c, x - 84, y, 168, 74, "e6e2dc", 4, 6)
        arm(1)
        if op > .5:
            arm(-1)
        _rain(c, s.t)
    s.put(1300, go)


def insert_hand(s, act="wait", wave=None):
    """INSERT of Ben's open hand over the water: wait (c07_n14/2) | wave = second at which a wave goes over it (c07_n15/2) | grip = hand in hand, at the wrist (c07_n16/2)"""
    t = s.u
    def go(c):
        _sea_back(c, s.t, y=800); y = 640 + 16 * math.sin(1.9 * s.t)
        if act == "grip":
            k = ramp(t, .15, .45); dark, far = K.spec("OMAR")["skin"], 420 * (1 - k)
            big_hand(c, 985, y, 1.75, "reach" if k < .9 else "hold", .08, t=t)
            big_hand(c, 1345 + far, y + 46 + .25 * far, 1.75, "reach" if k < .9 else "hold", math.pi + .14, dark, cast.soaked("OMAR")["top"], True, t, -1)
            if k >= .9:                                        # his fingers lie round Omar's wrist, Omar's round his: grip at the wrist
                for i in range(4):
                    u = 1262 + i * 50; _finger(c, _curve((u - 34, y - 78 + 9 * i), (u + 8, y - 112 + 9 * i), (u + 22, y - 40 + 9 * i), (u + 14, y + 26 + 8 * i)), 27, "f2c9a4", "856f5a")
        else:
            big_hand(c, 1080, y, 1.9, "open", .06, t=t)
        if wave is not None:
            u = (t - wave) / 1.1
            if 0 < u < 1:                                      # it covers the hand and runs off; the hand is still there
                X, top = -700 + 3800 * u, 700 * math.sin(math.pi * min(1., u * 1.05))
                pts = [(x, 1010 - top * math.exp(-((x - X) / (620 if x < X else 400)) ** 2) + 12 * math.sin(x * .013 + 5 * t)) for x in range(-20, 2440, 20)]
                for off, col, a in ((0, "2a5a86", .96), (90, "1f4670", .9), (210, "173a5e", .9)):
                    c.new_path(); c.move_to(-20, 1400); [c.line_to(x, v + off + (14 * math.sin(x * .009 + off) if off else 0)) for x, v in pts]; c.line_to(2440, 1400); c.close_path(); K._rgb(c, col, a); c.fill()
                line(c, pts, "9cc4de", 46, .8); line(c, [(x, v - 6) for x, v in pts], "f2f9fd", 24)
                for i in range(11):
                    x = X - 260 + 56 * i; oval(c, x, 1010 - top * math.exp(-((x - X) / 520) ** 2) - 40 - (i * 37) % 70, 10 + i % 3 * 5, 10 + i % 3 * 5, "eef6fb")
        _rain(c, s.t)
    s.put(1300, go)


def _press(t, a, b):
    """push .. held back .. push: how far the thing has moved, 0..1 (the right hand wins)"""
    u = min(1., max(0., (t - a) / (b - a)))
    return .45 * ramp(u, .05, .28) - .25 * ramp(u, .32, .50) + .8 * ramp(u, .62, .95) + .012 * math.sin(TAU * 8 * t) * (0 < u < .95)


def _table(c, top="c98d5a", back="4a3a4a", y=640):
    K._rgb(c, back); c.paint(); halo(c, 1200, 120, 1100, "ffc878", .30)
    c.rectangle(-10, y, 2420, 1360 - y); K._rgb(c, top); c.fill(); line(c, [(-10, y), (2410, y)], "5a3a2a", 12)
    for i in range(6):
        line(c, _curve((-10, y + 90 + 110 * i), (700, y + 70 + 112 * i), (1500, y + 116 + 108 * i), (2410, y + 84 + 111 * i)), "8a5634", 5, .35)


def insert_tug(s, thing="plate", who="ROSIE", t0=.3, t1=2.1, tok=True):
    """INSERT "the hands disagree": one hand gives (to the right), the other holds back; the giving hand wins. plate = last piece of pizza (c03_r1/2) | ball (c03_n3/3) | book.
    who = whose hands. In the end the holding hand stays behind in the air, open"""
    t = s.u; sp = K.spec(who); skin, sl = sp["skin"], sp["top"]
    def go(c):
        k = _press(t, t0, t1); lost = ramp(t, t0 + .80 * (t1 - t0), t0 + .92 * (t1 - t0)); x = 1020 + 520 * k; y = 860
        if thing == "plate":
            _table(c); oval(c, x, y + 46, 350, 92, "3a2028", None, 0, .28); oval(c, x, y, 340, 118, "fffaf0", "49566a", 9); oval(c, x, y - 6, 236, 74, "e9eef0")
            K._poly(c, [(x - 190, y + 2), (x + 170, y - 62), (x + 190, y + 32)], "f0b64a", "7a4a1c", 8); K._poly(c, [(x + 160, y - 74), (x + 204, y - 62), (x + 216, y + 34), (x + 180, y + 44)], "c98443", "7a4a1c", 8)
            for a, b in ((-40, -8), (70, -34), (90, 12)):
                oval(c, x + a, y + b, 34, 14, "c9473c", "7a2420", 5)
        elif thing == "ball":
            K._rgb(c, "9fd3ee"); c.paint(); c.rectangle(-10, 900, 2420, 470); K._rgb(c, "7fb75c"); c.fill(); line(c, [(-10, 900), (2410, 900)], "4c7a3a", 8); y = 760; ball(c, x, y + 235, 2140, .5 * k)
        else:
            _table(c); book(c, x, y + 30, 1500, "flat", .04)
        w = {"plate": 330, "ball": 226, "book": 190}[thing]; j = 4 * math.sin(TAU * 9 * t) * (1 - lost) * (t > t0)
        # the hand that holds back: from the left, fingers over the near edge; it slips off and stays behind
        hx = x - w - 74 if lost <= 0 else (1020 + 520 * _press(t0 + .80 * (t1 - t0), t0, t1) - w - 74) - 60 * lost
        big_hand(c, hx + j, y - 40 - 40 * lost, 1.35, "hold" if lost < .4 else "reach", .10 - .16 * lost, skin, sl, False, t)
        # the hand that gives: from below, flat against the back edge, it pushes
        big_hand(c, x - w * .5 - 175, y + 335, 1.35, "reach", -.62, skin, sl, False, t, -1)
    s.put(1300, go)


def insert_phone(s, kind="tv", who="BEN", shake=1., thumb=None):
    """INSERT phone in a hand. kind tv (c05_n9, it shakes) | help (EMERGENCY, c06_n7: thumb="wave": the thumb hangs over the button and waves instead)"""
    t = s.u; sp = K.spec(who); skin, sl = sp["skin"], sp["top"]
    e = "%02x%02x%02x" % tuple(round(v * .55 * 255) for v in K.C(skin))
    def go(c):
        dx = shake * (7 * math.sin(TAU * 11 * t) * (math.sin(TAU * .9 * t) > -.2)); x, y, w, h = 1200 + dx, 610, 520, 1000
        g = cairo.LinearGradient(0, 0, 0, 1350); a, b = ("a9c4d2", "6f94a8") if kind == "tv" else ("1f2748", "3a2a3a"); g.add_color_stop_rgb(0, *K.C(a)); g.add_color_stop_rgb(1, *K.C(b)); c.set_source(g); c.paint()
        halo(c, x, y, 900, "ffbf50" if kind == "tv" else "ff7a50", .28)
        line(c, [(x + 40, 1700), (x + 20, 1120)], e, 420); line(c, [(x + 40, 1700), (x + 20, 1150)], sl, 400); oval(c, x + 10, 1050, 330, 190, skin, e, 11)
        _box(c, x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, "2b2f3d", 60, 10, "14161f")
        c.save(); c.translate(x - w / 2, y - h / 2); I.rrect(c, 0, 0, w, h, 38); c.clip(); phone_screen(kind, t)(c, w, h); c.restore()
        for i in range(4):                                     # fingertips come round the right edge
            _finger(c, [(x + w / 2 + 62, y + 40 + 104 * i), (x + w / 2 - 14, y + 48 + 104 * i)], 40, skin, e)
        r = .5 * math.sin(TAU * 1.3 * t) if thumb == "wave" else 0.
        px, py = x - w / 2 - 50, y + 390; ln = 330 if thumb else 190; a = -1.05 + (.55 + .42 * r if thumb else 0.)
        tip = (px + ln * math.cos(a), py + ln * math.sin(a)); mid = (px + ln * .5 * math.cos(a - .22), py + ln * .5 * math.sin(a - .22))
        _finger(c, [(px - 10, py + 170), (px, py), mid, tip], 50, skin, e); n = (tip[0] - 8 * math.cos(a), tip[1] - 8 * math.sin(a))
        c.save(); c.translate(*n); c.rotate(a); oval(c, 8, 0, 34, 26, "fbe3d2" if sum(K.C(skin)) > 1.6 else "c99a80", e, 4); c.restore()
    s.put(1300, go)


def insert_shake(s, act="shake", armband_=True, let_go=1.4, sky=None):
    """INSERT Ben's and Omar's handshake over the calm sea: shake (c03_n7/2; Kevin's wing on top from .9 s) | part (c05_n7/3: the same grip, then Ben's fingers let go at let_go)"""
    t = s.u
    def go(c):
        dusk = act == "shake"
        g = cairo.LinearGradient(0, 0, 0, 1350); pal = sky or (("ffc58a", "ffe2ae", "4f8f9c", "ffd9a0") if dusk else ("cbd6dc", "dfe6e8", "7d9aa6", "b9cbd2"))     # sky = (top, horizon, sea, glints)
        [g.add_color_stop_rgb(i, *K.C(v)) for i, v in ((0, pal[0]), (.45, pal[1]))]; c.set_source(g); c.paint()
        c.rectangle(-10, 610, 2420, 760); K._rgb(c, pal[2]); c.fill()
        for i in range(8):
            v = 660 + 90 * i; line(c, [(x, v + 9 * math.sin(x * .008 + i * 2 + t)) for x in range(-20, 2440, 40)], pal[3], 6, .5)
        k = 0. if act == "shake" else ramp(t, let_go, let_go + .7); y = 700 + (34 * math.sin(TAU * 1.6 * t) * (t < 1.25) if act == "shake" else 0.); dark = K.spec("OMAR")["skin"]
        big_hand(c, 1345, y + 46, 1.75, "hold" if k < .15 else "reach", math.pi + .14, dark, K.spec("OMAR")["top"], False, t, -1, bands=armband_)
        big_hand(c, 985 - 560 * k, y + 90 * k, 1.75, "hold" if k < .15 else "reach", .08 + .10 * k, wet=False, t=t)
        if k < .15:
            for i in range(4):
                u = 1262 + i * 50; _finger(c, _curve((u - 34, y - 78 + 9 * i), (u + 8, y - 112 + 9 * i), (u + 22, y - 40 + 9 * i), (u + 14, y + 26 + 8 * i)), 27, "f2c9a4", "856f5a")
        if act == "shake":                                     # the wing: slap
            q_ = ramp(t, .9, 1.05); v = y - 150 - 520 * (1 - q_)
            if t > .8:
                c.save(); c.translate(1190, v); c.rotate(-.10); c.new_path(); c.move_to(-60, -720); c.curve_to(-250, -420, -230, -60, -60, 40); c.curve_to(60, 90, 190, 40, 210, -60); c.curve_to(230, -300, 190, -560, 120, -720); c.close_path()
                K._rgb(c, "2f3a52"); c.fill_preserve(); K._rgb(c, "151b2a"); c.set_line_width(10); c.stroke(); line(c, _curve((-120, -260), (-90, -80), (20, 0), (120, -30)), "55668a", 10, .7); c.restore()
    s.put(1300, go)


def kit_bag(c, r, hand=None):
    """Omar's kit bag (c02_n6, c05): green roll with two orange straps, over the shoulder (behind the arm) or in hand="l" or "r" of the rig"""
    m = r["h"] / K.height(r["who"]) * K.PPM; d = r.get("d", 1)
    if hand:
        x, y = r["hands"][hand][:2]; y += .19 * m; line(c, _curve((x - .13 * m, y - .06 * m), (x - .05 * m, y - .20 * m), (x + .05 * m, y - .20 * m), (x + .13 * m, y - .06 * m)), "3a4a34", .022 * m)
    else:
        (cx, cy), (hx, hy) = r["collar"], r["hip"]; x, y = hx - d * .19 * m, hy - .02 * m; line(c, [(cx + d * .07 * m, cy + .05 * m), (x + d * .05 * m, y - .05 * m)], "3a4a34", .026 * m)
    _box(c, x - .19 * m, y - .085 * m, .38 * m, .18 * m, "5f7f4c", .08 * m, max(1.4, .010 * m)); [_box(c, x + a * m - .014 * m, y - .083 * m, .028 * m, .176 * m, cast.BAND, 1, 0) for a in (-.10, .10)]
    _box(c, x - .055 * m, y - .03 * m, .11 * m, .06 * m, "fff3dc", .008 * m, max(1, .006 * m)); text(c, x, y, "SAFE", .036 * m, "3a4a34", w=.09 * m)


def street_bin(c, x, y, m, t=0., book_at=None, state="flat"):
    """street bin (c04_n8, n9), (x, y) = its foot. book_at 0..1 = the book falls in from above; 1 = one corner looks out"""
    if book_at is not None:
        book(c, x + .02 * m, y - (1.55 - .72 * ramp(book_at, 0, 1) ** 1.5) * m, m, state, .25 + .5 * book_at)
    oval(c, x, y, .25 * m, .04 * m, "1a1626", None, 0, .25)
    K._poly(c, [(x - .22 * m, y - .72 * m), (x + .22 * m, y - .72 * m), (x + .18 * m, y), (x - .18 * m, y)], "4f7a6c", "23352f", .012 * m)
    for i in range(5):
        a = -.15 + .075 * i; line(c, [(x + a * 1.18 * m, y - .62 * m), (x + a * m, y - .06 * m)], "35564b", .016 * m)
    _box(c, x - .245 * m, y - .765 * m, .49 * m, .075 * m, "6b9a8a", .03 * m, max(1.4, .012 * m), "23352f")


def hairdryer(c, r, hand="r", d=1, t=0.):
    """in a hand, with a warm stream (c06_n10)"""
    m = r["h"] / K.height(r["who"]) * K.PPM; x, y = r["hands"][hand][:2]; c.save(); c.translate(x, y); c.scale(d * m, m); c.rotate(-.12)
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; line(c, _curve((.20 + .20 * u, -.14 + .05 * (i - 1)), (.26 + .2 * u, -.17 + .05 * (i - 1)), (.30 + .2 * u, -.11 + .05 * (i - 1)), (.36 + .2 * u, -.14 + .07 * (i - 1))), "fff0c8", .014, .8 * (1 - u))
    _box(c, -.025, -.10, .05, .15, "7a4f8c", .015, .009); _box(c, -.09, -.195, .22, .11, "9a6cb0", .05, .009); _box(c, .115, -.18, .055, .08, "3a2f46", .01, .009); c.restore()


def page_line(c, x0, x1, y, m, n=5, t=0., blow=None):
    """wet pages of the book hang on a cord like washing (c06_n10). blow = x of the hairdryer stream: near pages lift"""
    P = [(x0 + (x1 - x0) * i / 24, y + .12 * m * 4 * (i / 24) * (1 - i / 24)) for i in range(25)]; line(c, P, "5a4a4a", max(2, .010 * m))
    for i in range(n):
        k = (i + .7) / (n + .4); x, v = x0 + (x1 - x0) * k, y + .12 * m * 4 * k * (1 - k); a = .05 * math.sin(1.7 * t + 1.3 * i)
        if blow is not None:
            a += .45 * math.exp(-((x - blow) / (.30 * m)) ** 2) * (1 + .3 * math.sin(11 * t + i))
        c.save(); c.translate(x, v); c.rotate(-a); w, h = .13 * m, .32 * m
        c.new_path(); c.move_to(-w, 0); c.line_to(w, 0); [c.line_to(w + .010 * m * math.sin(j * 1.8 + i), h * j / 6) for j in range(1, 7)]; [c.line_to(-w + .010 * m * math.sin(j * 1.5 + i), h * j / 6) for j in range(6, 0, -1)]; c.close_path()
        K._rgb(c, WAVY); c.fill_preserve(); K._rgb(c, "7a5a3a"); c.set_line_width(max(1.3, .008 * m)); c.stroke()
        for j in range(5):
            line(c, [(-.10 * m, (.06 + .05 * j) * m), (.045 * m, (.06 + .05 * j) * m)], BLUE_LINE, max(1.5, .008 * m)); text(c, .082 * m, (.055 + .05 * j) * m, "NO", .034 * m)
        for b in (-1, 1):
            _box(c, b * .09 * m - .010 * m, -.022 * m, .020 * m, .055 * m, "d9a24c", 2, max(1, .005 * m))
        if (t * .5 + i * .37) % 1 < .6:
            u = (t * .5 + i * .37) % 1; oval(c, .06 * m, h + .25 * m * u * u * 3, .008 * m, .013 * m, "a9d3ea")
        c.restore()


# ================================================================ push-ups
def pushup(c, who, x, floor, t, scale, d=1, tired=0., rate=.9, over=None, outfit=None):
    """hands flat, body one line from head to heels. x = the hands. tired 0..1: slower, deeper pauses, elbows shake. Returns the rig; r["low"] 0..1 = how far down"""
    H = K.height(who, scale); ph = t * rate * (1 - .45 * tired); u = .5 - .5 * math.cos(TAU * ph); low = u ** (1 + tired)
    b = K.CAST[who]["body"]; g = M.legs(who); a_, b_ = M.lead(d)
    p = dict(motion_yaw=1.45 * d, face_yaw=.95 * d, ankles={a_: (d * .006, -M.SOLE), b_: (-d * .012, -M.SOLE)}, look=(.5 * d, .2), emo="focused" if tired < .5 else "sad", no_shadow=True, _mq_air=True, lean=0.)
    ln = -g["sh_y"]                                            # heels -> shoulders
    sh_h = (.300 - .150 * low + .006 * math.sin(40 * t) * tired) * H                                    # height of the shoulders over the floor
    toe = .058 * H; ang = math.asin(max(-1., min(1., (sh_h - toe) / (ln * H))))
    rot = d * (math.pi / 2 - ang)
    # hip point of the upright figure → rotated body so that the shoulders are above the hands
    hip = g["hip"] * H; sx = x - d * .02 * H; hx = sx - d * math.cos(ang) * (ln * H - hip); hy = floor - sh_h + math.sin(ang) * (ln * H - hip)
    p["_rot"] = rot; fx, fy = hx, hy + hip
    p["face_roll"] = -d * .62
    p.update(over(p) if callable(over) else over or {})
    p = A.touch(p, who, fx, fy, scale, **{a_: (x + d * .03 * H, floor - .018 * H), b_: (x - d * .02 * H, floor - .024 * H)})
    c.save(); c.translate(hx, floor); c.scale(.52 * H, .035 * H); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore(); c.set_source_rgba(.1, .07, .14, .18); c.fill()
    r = K.draw(c, who, fx, fy, p, t, scale, outfit=outfit); r.update(low=low, floor=floor, move="pushup", d=d)
    return r


# ================================================================ who smiles when: the check
class SmileWarning(UserWarning):
    pass


CROWD_SMILES = ("smile_wave", "smile_still")


def _crowd_faces(f):
    """[(name, power smile?)] of the painted crowds that the options of this frame show"""
    o, t, st = f.options, f.t, f.s.stage
    if sets.is_harbour(st):
        cues = o.get("crowd")
        if cues is None:
            cues = "smile_wave" if ":storm" in st else "none"
        cl = [(0., cues)] if isinstance(cues, str) else list(cues); now = [n for a, n in cl if a <= t][-1]
        return [] if now == "none" or "fishing" in st else [("harbour crowd", now in CROWD_SMILES)]
    if st.startswith("sn_town"):
        p = o.get("people", "smile_still")
        return [("street people", p == "smile_still")] if p else []
    if st.startswith("sn_studio"):
        return [("studio audience", bool(o.get("smiling")))]
    return []


def yes_state(shot, seconds=None):
    """Between c06_n3 and c07_r2 everybody except Ben and Omar smiles, before and after nobody does (a TOK of a second is allowed).
    Frame calls it by itself. For a finished shot: q.yes_state(core.registry().shots[i]) renders it small and returns the list of messages."""
    if not isinstance(shot, Frame):
        from filmkit import core
        fps = core.FPS
        frames = range(shot.start, shot.stop, 5) if seconds is None else [shot.start + round(seconds * fps)]
        with warnings.catch_warnings(record=True) as seen:
            warnings.simplefilter("always", SmileWarning)
            for i in frames:
                core.render_frame(i, shot, qa_preview=True)
        return list(dict.fromkeys(str(w.message) for w in seen if w.category is SmileWarning))
    f, lid = shot, shot.id
    if f.memory:
        return []
    out = []
    for who, on in f.faces + _crowd_faces(f):
        must = cast.town_smiles(lid) and who not in cast.FREE and not (who == "ROSIE" and lid == cast.LAST_SMILE)
        if must and not on and not f.before(who):
            out.append(f"{lid} {f.t:.2f}s: {who} does not smile, but the town's order holds")
        if on and not must and not f.after_no(who):
            out.append(f"{lid} {f.t:.2f}s: {who} smiles because of the power, but outside c06_n3 .. c07_r2")
    for m in out:
        warnings.warn(m, SmileWarning, stacklevel=2)
    return out


# ================================================================ Frame
OUTSIDE = {"c06_n3": "the order comes in this line", "c07_n12": "the smiles go out in this line"}


class Frame:
    """one frame of one shot: people with the right clothes, faces and things, the moving set, the smile check.
    Options of the set go in here (water, wave, crowd, things, boxes, frame, rolls, light, blind, people, fire, lost, smiling, lamp_fall, score, speed);
    what the story fixes for this line is filled in. memory=True: a look back, the town's order does not count."""

    def __init__(self, s, memory=False, set_live=True, **options):
        self.s, self.t, self.memory, self.set_live = s, s.u, memory, set_live
        self.id = s.shot.line["id"]; self.data = cast.state(self.id); self.options = options; self.faces, self.things = [], list(options.pop("things", ()))
        self.pre = set()

    def __enter__(self):
        return self

    def before(self, who):                                     # c06_n3: the yes has not been said yet
        return who in self.pre or (self.id == cast.FIRST_SMILE and who in ("street people", "studio audience"))

    def after_no(self, who):                                   # c07_n12: smiles are still going out
        return self.id in ("c07_n11", "c07_n12")

    def __exit__(self, exc, *a):
        if exc is not None:
            return
        s, st, o = self.s, self.data, self.options
        name = SL.parse(s.stage)[0]
        if name.startswith("sn_harbour"):
            o.setdefault("water", st["water"])
            o.setdefault("crowd", "smile_wave" if st["town"] and not self.memory and ":storm" in s.stage else "none")
        elif name == "sn_kitchen":
            o.setdefault("boxes", st["boxes"]); o.setdefault("frame", st["frame"])
        elif name == "sn_town":
            o.setdefault("people", "smile_still" if st["town"] and not self.memory else None); o.setdefault("lost", self.id == "c06_n6")
        elif name == "sn_studio":
            o.setdefault("smiling", cast.after(self.id, cast.FIRST_SMILE))
        elif name == "sn_extra_bus" and "driver" not in o:
            self.driver()
        elif name == "sn_zoo":
            o.setdefault("pose", None)
        yes_state(self)
        if self.set_live and (name.startswith("sn_")):
            if name.startswith("sn_harbour"):
                o = dict(o, things=self.things)
            sets.live(s, **o)

    # ---- faces
    def voice(self, who):
        from filmkit import core
        return core.speaking(self.s.shot, self.s.t) if self.s.shot.line["who"] == who else 0.

    def said(self, word=None, n=0):
        """second in this shot at which the word (default: the first) of the line begins: yes=f.said("yes")"""
        ws = [w for w in self.s.shot.line["words"] if word is None or w[2].lower().strip(".,!?…") == word.lower()]
        start = self.s.t - self.s.u
        return ws[min(n, len(ws) - 1)][0] - start if ws else 0.

    def face(self, who, d=1, yes=None, smile=None, over=None, real=None, laugh=False, turn=None, **kw):
        """fn(pose) for one person: story smile + TOK + moustache, hood, wet hair. real = second of a REAL smile (eyes first)"""
        auto = smile is None and cast.smiles(who, self.id) and not self.memory
        hold = bool(smile) or auto
        if yes == "voice":
            yes = self.said()
        first = min(yes) if isinstance(yes, (tuple, list)) else yes
        plain = kw.pop("plain", who == "OMAR" and self.data["storm"])
        out = kw.get("out")
        now = hold and (first is None or self.t >= first) and not (out is not None and self.t >= out + .22)
        if self.id == cast.FIRST_SMILE and hold and not now:
            self.pre.add(who)
        if hold and self.id != cast.FIRST_SMILE and first is not None:                     # in later lines the smile was there before the tok
            now = not (out is not None and self.t >= out + .22)
            kw["was"] = True
        self.faces.append((who, now))
        was = kw.pop("was", False); v = self.voice(who)

        def apply(p):
            q = {**({} if turn is None else {"face_yaw": turn * d}), **dict(over(p) if callable(over) else over or {})}; base = {**p, **q}
            if was and self.t < first:
                q.update(feel(who, self.t, smile=True, voice=v, d=d, **{k: x for k, x in kw.items() if k != "stay"})(base))
            elif real is not None:
                q.update(real_smile(self.t, real, laugh, v)(base))
            elif yes is not None or hold or kw.get("no") is not None or out is not None:
                q.update(feel(who, self.t, yes=yes, smile=hold, voice=v, plain=plain, d=d, **kw)(base))
            return seal(who, p, marks(who, self.s.stage, self.id, self.t, first)(q))
        return apply

    def dress(self, who, kw):
        for k, v in cast.clothes(who, self.id, self.s.stage).items():
            kw.setdefault(k, v)
        return kw

    def _after(self, who, extra=None, bands=None, blow=False, side=None, d=1):
        st, sea = self.data, sets.is_harbour(self.s.stage)

        def go(c, r):
            r["d"] = side or d
            if who == "OMAR" and (sea or bands or "sn_engine" in self.s.stage):
                armbands(c, r, st["bands"] if bands is None else bands)
                if sea and st["whistle"]:
                    whistle(c, r, blow)
            if who == "BEN" and st["captain"] and not sea:
                captain_band(c, r)
            if extra:
                extra(c, r)
        return go

    # ---- people. Every keyword of the library works too (t, hold, outfit, wear ...)
    FACE = ("yes", "smile", "out", "fight", "no", "real", "laugh", "plain", "stay", "salt", "eyes", "tears", "turn")

    def _split(self, who, d, over, kw):
        fk = {k: kw.pop(k) for k in self.FACE if k in kw}
        return self.face(who, d, over=over, **fk)

    def on(self, who, move="idle", at="center", d=1, *, over=None, after=None, side=None, bands=None, **kw):
        """somebody at a mark or (x, y). Faces: yes=.5 (TOK) · yes="voice" · smile=True/False · out=1.2 · real=.4 (own smile) · laugh=True · turn=.3 (head to the camera, 0 = front)"""
        fn = self._split(who, d, over, kw)
        self.s.on(who, move, at, d, over=fn, after=self._after(who, after, bands, side=side, d=d), **self.dress(who, kw))

    def seat(self, who, seat, move="sofa", d=None, *, over=None, after=None, side=None, bands=None, **kw):
        fd = d or {"left": -1}.get(SL.seat(self.s.stage, seat).get("face"), 1)
        fn = self._split(who, fd, over, kw)
        self.s.seat(who, move, seat, **({"d": d} if d else {}), over=fn, after=self._after(who, after, bands, side=side, d=fd), **self.dress(who, kw))

    def walk(self, who, start, end, t0=.2, *, over=None, after=None, **kw):
        d = 1 if self.s.xy(end)[0] >= self.s.xy(start)[0] else -1; fn = self._split(who, d, over, kw)
        return self.s.walk(who, start, end, t0, over=fn, after=self._after(who, after, d=d), **self.dress(who, kw))

    def pair(self, name, who, at="center", start=0., d=1, over=None, faces=None, after=None, **kw):
        """two people in contact. faces = {"OMAR": dict(yes=.5)}; clothes and faces come from the story"""
        ov = {w: self._split(w, d if i == 0 else -d, (over or {}).get(w), dict((faces or {}).get(w, {}))) for i, w in enumerate(who)}
        dressed = {w: {**{k: v for k, v in (cast.clothes(w, self.id, self.s.stage).get("wear") or {}).items()}, **({"outfit": o} if (o := cast.clothes(w, self.id, self.s.stage).get("outfit")) else {})} for w in who}
        wear = {**{w: v for w, v in dressed.items() if v}, **(kw.pop("wear", None) or {})}

        def done(c, r):
            for i, w in enumerate(who):
                self._after(w, d=d if i == 0 else -d)(c, r[w])
            if after:
                after(c, r)
        self.s.pair(name, who, at, start, d, over=ov, after=done, **({"wear": wear} if wear else {}), **kw)

    def dialogue(self, left, right, listen="idle"):
        """(name, mark) left and right: turned to each other, the speaker of this line talks"""
        for (w, p), d in zip((left, right), (1, -1)):
            self.on(w, "talk" if self.s.shot.line["who"] == w else listen, p, d, side=d)

    def row(self, people, marks_, move="idle", d=1, delay=.12, begin=.2, faces=None, **kw):
        """many people one after another, like dominoes: move "shake_head", "idle" with faces=dict(yes=0.) = toks like rain"""
        rnd = random.Random(7)
        for i, (w, at) in enumerate(zip(people, marks_)):
            u = self.t - begin - delay * i; f_ = {k: (v + begin + delay * i + .02 * rnd.random() if k in ("yes", "out") else v) for k, v in (faces or {}).items()}
            self.on(w, move if u >= 0 else "idle", at, d, t=max(0., u) + (0 if move != "idle" else .4 * i), **f_, **kw)

    def pushups(self, at, who="PIKE", d=1, tired=0., yes=None, **kw):
        x, y = self.s.xy(at); fn = self.face(who, d, yes=yes)
        def go(c):
            self.s.rigs[who] = pushup(c, who, x, y, self.t, self.s.scale(y), d, tired, over=fn, **kw)
        self.s.put(y, go)

    def ask(self, sign="?", who="BEN", dx=None, t0=.3, torn=None, caught=None, r=46):
        """small ? or ! bubble at the mouth of somebody already queued. torn = second at which the wind tears it off;
        caught = second at which the own two hands close round it (c05_n2). The bubble goes where the hands are: use the move "hold_box" from that second on"""
        def go(c):
            g = self.s.rigs.get(who)
            if not g or self.t < t0:
                return
            hx, hy, R = g["head"]; d = g.get("d", 1); x, y = hx + d * (R * 1.2 + r * 1.5 if dx is None else dx), hy - R * .55
            if caught is not None and self.t >= caught:
                (ax, ay), (bx, by) = g["hands"]["l"][:2], g["hands"]["r"][:2]; k = ramp(self.t, caught, caught + .16); x += ((ax + bx) / 2 - x) * k; y += ((ay + by) / 2 - y) * k
                q_ = r * (1 - .14 * k * (1 + .3 * math.sin(TAU * 6 * self.t))); ask(c, x, y, sign, q_, self.t - t0, None)
                for a, b in ((ax, ay), (bx, by)):              # the hands lie on it
                    d_ = 1 if a > x else -1; oval(c, x + d_ * q_ * .97, y + .15 * q_, .17 * R, .20 * R, K.spec(who)["skin"], "7a5a48", max(1.5, .035 * R))
                return
            ask(c, x, y, sign, r, self.t - t0, (hx + d * R * .75, hy + R * .45), ramp(self.t, torn, torn + .7) if torn is not None else 0.)
        self.s.put(1345, go)

    def kevin(self, at, pose="idle", d=1, h=.59, band=False):
        """the penguin. h = height in metres; waddle starts at `at`. band = he wears the lost armband (c08_n4)"""
        x, y = self.s.xy(at); m = self.s.scale(y) * K.PPM
        def go(c):
            X_, Y_ = PL.kevin(c, x, y, h * m, self.t, pose, d)
            if band:
                armband(c, X_ - d * .24 * h * m, y - .42 * h * m, .95 * m, 1.35)
        self.s.put(y, go)

    # ---- harbour (painters of sn_harbour, clothes and faces of the story)
    def _wear(self, who, wear=None):
        cl = cast.clothes(who, self.id, self.s.stage); return {**(cl.get("wear") or {}), **({"outfit": cl["outfit"]} if cl.get("outfit") else {}), **(wear or {})}

    def _d(self, th, d):
        go = th.fn
        def fn(c, f):
            r = go(c, f)
            if isinstance(r, dict) and "head" in r:
                r["d"] = d
            return r
        th.fn = fn
        self.things.append(th); return th

    def omar(self, act="pole", *, over=None, emo=None, d=1, **kw):
        """Omar in the water: pole | stand | float. yes=[.4, 1.1] = toks without a smile. More keywords: HARBOUR.md (reach, blow, x, d_=depth)"""
        fn = self._split("OMAR", d, {**({"emo": emo} if emo else {}), **(over or {})} if not callable(over) else over, kw)
        kw.setdefault("bands", self.data["bands"]); depth = kw.pop("depth", None)
        return self._d(HB.omar(self.s, act, d=depth, over=fn, wear=self._wear("OMAR", kw.pop("wear", None)), **kw), d)

    def boat(self, act="sit", x=-2.6, *, over=None, emo=None, dir=1, look=None, **kw):
        """Ben in the rowing boat: row | sit | reach | pull | empty (HARBOUR.md)"""
        who = kw.get("who", "BEN"); d = look or (-dir if act == "row" else dir)
        fn = self._split(who, d, {**({"emo": emo} if emo else {}), **(over or {})} if not callable(over) else over, kw) if act != "empty" else None
        depth = kw.pop("depth", None)
        return self._d(HB.boat(self.s, x, depth, act, dir, over=fn, wear=self._wear(who, kw.pop("wear", None)) if act != "empty" else None, **kw), d)

    def rescue(self, x=-3.6, depth=13.9, act="reach", reach=0., omar=None, ben=None):
        """Ben hangs over the side, Omar in the water, hands can meet: reach 0..1 or fn(t) = how far Omar gives his hand. omar= / ben= dict(emo=, real=, no= ...)"""
        o = self.omar("float", x=x, depth=depth, d=-1, face=-1, reach=reach, **(omar or {}))
        b = self.boat(act, x - 1.55, depth=depth - .5, hand=o, **(ben or {})); o.partner = b
        self.things.remove(b); self.things.insert(self.things.index(o), b); return b, o

    def pull(self, omar=None, ben=None):
        """Omar still at the pole, Ben has both hands on his jacket (c07_n3/3)"""
        o = self.omar("pole", **(omar or {})); b = self.boat("pull", HB.POLE_X - 1.72, depth=HB.ROCK_D - .12, hand=o, **(ben or {}))
        self.things.remove(b); self.things.insert(self.things.index(o), b); return b, o

    def fisher(self, who, x=None, act="fish", side=None, *, over=None, **kw):
        """day / dusk only: somebody on his crate on the rock with a rod: fish | look (turned to the friend).
        The camera looks out to sea, so x=1.05 is LEFT in the picture (default: Ben) and x=-1.05 is right (Omar). Each rod points outwards"""
        x = (1.05 if who == "BEN" else -1.05) if x is None else x; side = side or (-1 if x > 0 else 1)
        d = side if act == "fish" else -side; fn = self._split(who, d, over, kw); kw.setdefault("bands", self.data["bands"] if who == "OMAR" else 0)
        return self._d(HB.fisher(self.s, who, x, side, act, over=fn, wear=self._wear(who, kw.pop("wear", None)), **kw), d)

    def driver(self, who="DRIVER", face_yaw=.95, look=(.5, 0.), **kw):
        """the bus driver with a face of this kit: yes=.4, no head shake: face_yaw=fn or number. The bus is told to use him"""
        base = {**M.sit(who=who, leg_out=.84), "face_yaw": face_yaw, "look": look}; q = self.face(who, 1, **kw)(base)
        self.options.update(driver=who, face={"face_yaw": face_yaw, "look": look, **q})

    def rosie(self, act="stand", *, over=None, d=-1, **kw):
        """Rosie at the end of the wall in the yellow raincoat: stand | book | throw | shout | fight"""
        fn = self._split("ROSIE", d, over, kw)
        return self._d(HB.rosie(self.s, act, over=fn, d_=d, wear=self._wear("ROSIE", kw.pop("wear", None)), **kw), d)

    def wall(self, who, x, move="idle", *, d=1, over=None, after=None, depth=-.45, **kw):
        """one real person on the harbour wall in front of the crowd: the WOMAN of c01, the harbour MASTER, Ben who runs in. x = metres along the wall"""
        fn = self._split(who, d, over, kw); wear = self._wear(who, kw.pop("wear", None)); clock = kw.pop("t", None)
        def go(c, f):
            X_, Y_ = f.lens.pt(x, HB.WALL_H, depth); sc = f.lens.m(depth) / K.PPM; tt = f.t if clock is None else clock
            def body(c):
                r = M.draw(c, move, who, X_, Y_, tt, d, sc, over=self.s._face(who, fn), wear={k: v for k, v in wear.items() if k != "outfit"} or None, outfit=wear.get("outfit"), **kw)
                r["d"] = d
                if after:
                    after(c, r)
                return r
            return HB.graded(c, f.tod, body, face=lambda r: r["head"][:3])
        return self._d(HB.Thing(None, go, who=who, wall=True), d)

    def put(self, y, fn, layer=0):
        self.s.put(y, fn, layer)

    def page(self, *a, **kw):
        """the page fills the picture (set key "page"). wavy, and t are filled in"""
        kw.setdefault("wavy", self.data["book"] == "wavy"); kw.setdefault("t", self.t); self.s.put(1300, lambda c: page(c, *a, **kw))


# ================================================================ shot helpers
def cut(key, action, view="medium", size="medium", dlg=False):
    """one beat. key = storyboard key; view = camera name of the set or (cx, cy, zoom); "+stairs" picks its own camera"""
    from filmkit.chapters import beat
    real = sets.stage(key)
    if view == "medium" and sets.view(key) in SL.framings(real):
        view = sets.view(key)
    return beat(real, view, action, size, dlg)


def frame(key, *people, size="medium"):
    """camera round people: (name, mark or (x, y)) ...; size full | medium | close"""
    key = sets.stage(key); b = []
    for name, p in people:
        x, y = SL.marks(key)["stand"][p] if isinstance(p, str) else p; h = K.height(name, SL.ppm(key, y) / K.PPM)
        b.append((x - .36 * h, x + .36 * h, y - 1.18 * h, y + dict(full=.13, medium=-.36, close=-.62)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))


def wall_frame(key, *people, size="medium", water="chest"):
    """camera round people on the harbour wall or in the water: (name, x along the wall[, d[, h]]) in metres. Best close-ups: key "harbour:storm+end", x 10.9 .. 12.6
    (the WOMAN stands at 11.35, ROSIE at 12.35)"""
    key = sets.stage(key); lens = HB.get(key).frame(0., water).lens; b = []
    for name, x, *o in people:
        d, up = (o + [-.45, HB.WALL_H][len(o):]); X_, Y_ = lens.pt(x, up, d); h = K.height(name) / K.PPM * lens.m(d)
        b.append((X_ - .36 * h, X_ + .36 * h, Y_ - 1.18 * h, Y_ + dict(full=.13, medium=-.36, close=-.62)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))


WOMAN_X = 11.35                                                # her place in every shot (c01_n3, c07_n10, c07_n12)


def seat_frame(key, *people, size="medium"):
    """the same for sitters: (name, seat) ..."""
    key = sets.stage(key); b = []
    for name, seat in people:
        q_ = A.on_seat(SL, key, seat, name); h = K.height(name, q_["scale"]); x, y = SL.seat(key, seat)["x"], SL.seat(key, seat)["y"]
        b.append((x - .40 * h, x + .40 * h, y - .80 * h, y + dict(full=.36, medium=.05, close=-.20)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))


# ---- the first picture of the film and its twin. Import both names into ONE chapter file and use them in c01 and c07.
FIRST_CAM = (1165, 770, 2.05)
FIRST_T = 3.1                                                  # both shots start at this second of the sea, so the waves are the same


def first_picture(s):
    """c01_n1/1 = c07_n6/1: LOW, Omar at the red pole, no land under him. Only the water (chest / chin) and the bare arm differ: they come from the line"""
    with Frame(s, set_live=False) as f:
        f.omar("pole", emo="scared")
        rise = f.data["water"]
        lev = {"chest": (.55, .80), "chin": (.93, 1.)}[rise]
        HB.play(s, f.things, t=FIRST_T + s.u, water=lev[0] + (lev[1] - lev[0]) * ramp(s.u, .3, 1.9), wave=.85, eye=2.45, crowd="smile_wave")


def grip_picture(s):
    """c01_n1/3 = c07_n5/3: two arms locked round the pole"""
    insert_grip(s, "locked", bands=2)


def first_cut():
    return cut("harbour:storm+rock", "first_picture", FIRST_CAM, "close")


def grip_cut():
    return cut("harbour:storm+rock", "grip_picture", (1200, 675, .86), "close")


# ================================================================ standalone tests:  python3 sn_kit.py sets [kitchen ..] | examples [c03_r1 ..] | qa [c03_r1 ..] | props | faces
def _boot():
    from filmkit import film
    from pathlib import Path
    here = Path(__file__).resolve().parent
    film.load(here, "/tmp/sayno-kit"); (here / "out" / "global.json").exists()
    return here


def _check(command, only=()):
    from pathlib import Path
    from types import ModuleType
    import json
    import re
    from filmkit import core, timeline
    from PIL import Image
    here = _boot()
    if command == "sets":
        keys = sorted(set(re.findall(r"^\| c\d\d_\S+ \| (\S+) \|", (here / "storyboard.md").read_text(), re.M)))
        keys = [k for k in keys if not only or any(k.startswith(o) for o in only)]
        for key in keys:
            key = "page:day" if key == "page" else key
            real = sets.stage(key); assert sets.stage(real) == real, real
            im = sets.bake(key); assert im.mode == "RGB" and im.size == (2400, 1350), key
            assert SL.marks(real)["stand"], real
            assert SL.camera(real, sets.view(key) or "medium")
            print(key, "->", real, flush=True); SL._bake.cache_clear(); SL.R._stack.cache_clear()
        print(len(keys), "keys. Stand-ins:", sets.MISSING or "none")
        return
    src = (here / "KIT.md").read_text().split("```python", 1)[1].split("```", 1)[0]
    m = ModuleType("kit_examples"); exec(compile(src, "KIT.md", "exec"), vars(m))
    from filmkit import chapters
    chapters.CH[:] = [m]; chapters.AIR.update(m.AIR)
    if command == "qa":
        warnings.simplefilter("error", SmileWarning)
        import motionqa as mq
        import motionqa_cfg as cfg
        cfg.WAIVE = {k: set(v) for k, v in {**cfg.WAIVE, **m.WAIVE}.items()}; mq.install(cfg)
    if only:
        m.CUTS[:] = [q_ for q_ in m.CUTS if q_[0] in only]
    n = len(m.CUTS); page_ = Image.new("RGB", (1440, 405 * math.ceil(n / 2))); hits = []
    g = json.loads((here / "out" / "global.json").read_text()); real_lines = {q_["id"]: q_ for q_ in g["lines"]}
    for i, (lid, [b], *_) in enumerate(m.CUTS):
        key, cam, size, action, dlg = b; ln = dict(real_lines[lid]); t0 = ln["t0"]
        ln.update(who=ln["who"] if dlg else ln["who"], t0=0., t1=ln["t1"] - t0, words=[(a - t0, z - t0, w) for a, z, w in ln["words"]])
        shot = core.Shot(lid + "_01", ln, 0, round(3 * core.FPS), key, cam, size, action, 0, dlg)
        if command == "qa":
            rec = []
            for k in range(0, 75):
                mq.begin(k, shot); core.render_frame(k, shot, qa_preview=True); rec.append(mq.end())
            hits += mq.analyse(rec, [shot], cfg, stride=1)
        else:
            im = core.render_frame(round(core.FPS * m.AT.get(action, 1.0)), shot); page_.paste(im.resize((720, 405)), (i % 2 * 720, i // 2 * 405))
        print(lid, action, key, flush=True); core.background.cache_clear(); SL._bake.cache_clear(); SL.R._stack.cache_clear()
    if command == "qa":
        print("\n".join(map(str, hits[:20])) or "0 hits"); raise SystemExit(bool(hits))
    page_.save("/tmp/kit_some.jpg" if only else here / "assets" / "kit_examples.jpg", quality=90)


def _faces():
    """assets/kit_faces.jpg: TOK step by step, the town smile, how it goes out, the fight, a real smile"""
    here = _boot(); from PIL import Image
    W_, H_ = 1600, 1180; sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_); c = cairo.Context(sf); K._rgb(c, "dfe8dd"); c.paint()
    def bust(who, i, row, t, cap, d=1, base=None, **kw):
        x, y = 100 + i * 200, 236 * row; c.save(); c.rectangle(i * 200 + 4, y + 4, 192, 228); c.clip(); K._rgb(c, "cfdccf"); c.paint()
        p = M.pose("idle", t, d, who); p.update(base or {}); fn = kw.pop("fn", None) or feel(who, t, d=d, **kw); p.update(seal(who, p, marks(who, "", "c07_r2" if who == "ROSIE" and row == 3 else "", t, kw.get("yes"))(fn(p))))
        cl = cast.RAINCOAT if who == "ROSIE" and row == 3 else None
        K.draw(c, who, x, y + 116 + .80 * K.height(who, 1.45), p, t, 1.45, outfit=cl); c.restore(); text(c, x, y + 220, cap, 17, "25334a")
    for i, u in enumerate((-.1, .06, .20, .34, .62, .95, 1.05, 1.4)):
        bust("ROSIE", i, 0, 1 + u, f"tok {u:+.2f}", yes=1.); bust("PIKE", i, 1, 1 + u, f"tok {u:+.2f}", yes=1., d=-1)
    for i, w in enumerate(("ROSIE", "MOM", "WOMAN", "CAMERAMAN", "MASTER", "TOWN0", "TOWN2", "TOWN4")):
        bust(w, i, 2, 1.3 + i * .21, w + " order", smile=True, d=(1, -1)[i % 2])
    for i, v in enumerate((.02, .26, .48, .70, .85, .97)):
        bust("ROSIE", i, 3, v * 2, f"fight {v:.2f}", smile=True, fight=(0., 2.), d=-1)
    bust("ROSIE", 6, 3, 1.2, "NO!", no=1., d=-1); bust("MIA", 7, 3, .30, "Mia: eyes first", fn=real_smile(.30, .2))
    for i, v in enumerate((-.1, .08, .16, .3, .9)):
        bust("WOMAN", i, 4, 1 + v, f"out {v:+.2f}", smile=True, out=1.)
    bust("MIA", 5, 4, 1.4, "Mia: laugh", fn=real_smile(1.4, .2, True)); bust("OMAR", 6, 4, 1.06, "pole: plain", yes=1., plain=True, base=dict(emo="sad")); bust("OMAR", 7, 4, 1.5, "plain after", yes=1., plain=True, base=dict(emo="sad"))
    sf.write_to_png("/tmp/f.png"); Image.open("/tmp/f.png").convert("RGB").save(here / "assets" / "kit_faces.jpg", quality=90)


def _props():
    """assets/kit_props.jpg + kit_pages.jpg"""
    here = _boot(); from PIL import Image
    def sheet(w, h, col="dfe8dd"):
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(sf); K._rgb(c, col); c.paint(); return sf, c
    def save(sf, name, w=1600):
        sf.write_to_png("/tmp/p.png"); im = Image.open("/tmp/p.png").convert("RGB"); im.resize((w, round(im.height * w / im.width))).save(here / "assets" / name, quality=90)
    sf, c = sheet(1600, 1000); m = 520
    for i, (st, vw) in enumerate((("flat", "front"), ("wet", "front"), ("wavy", "front"), ("flat", "side"), ("wavy", "side"))):
        book(c, 90 + i * 170, 120 if vw == "front" else 160, m, st, view=vw); text(c, 90 + i * 170, 232, f"book {st} {vw}", 17)
    open_book(c, 1010, 120, m); text(c, 1010, 232, "open_book", 17); framed_page(c, 1250, 130, 420); text(c, 1250, 268, "framed_page", 17)
    milk(c, 1410, 200, m); bowl(c, 1510, 200, m); text(c, 1460, 232, "milk, bowl", 17)
    cake(c, 90, 420, m, t=.3); cake(c, 260, 420, m, blow=.8); cake(c, 420, 420, m, lit=False); question_smoke(c, 420, 300, m, 1.5); cake(c, 540, 420, m, piece=True); cake(c, 680, 420, m, lit=False, card="THANK YOU FOR COMING BACK")
    text(c, 420, 452, "cake: t, blow, lit=False + question_smoke, piece, card", 17)
    ball(c, 960, 420, m, .4); tin(c, 1080, 420, m * 1.4); tin(c, 1210, 420, m * 1.4, .5); armband(c, 1370, 370, m, .2); armband(c, 1370, 440, m, 0, .2); ask(c, 1480, 350, "?", 40, 1, (1440, 430)); ask(c, 1560, 350, "!", 30, 1); text(c, 1250, 452, "ball, tin, armband (air), ask", 17)
    pizza_box(c, 900, 300, 420, 3); gold_chain(c, 1010, 1330, 290, 420); text(c, 1100, 330, "pizza_box, gold_chain", 17)
    def person(who, i, move, cap, after=None, over=None, hold=None, outfit=None, d=1, t=.5):
        x, fl, sc = 90 + i * 158, 940, 1.18; p = M.pose(move, t, d, who); q_ = dict(over or {}); p.update(seal(who, p, marks(who, "", "", t)(q_)))
        r = K.draw(c, who, x, fl, p, t, sc, outfit=outfit)
        if hold:
            OB.hold(hold[0], c, r, K.PPM * sc, hold[1], **hold[2])
        if after:
            after(c, r)
        text(c, x, 975, cap, 17)
    person("OMAR", 0, "idle", "armbands, whistle", lambda c, r: (armbands(c, r), whistle(c, r))); person("OMAR", 1, "idle", "one left, blow", lambda c, r: (armbands(c, r, 1), whistle(c, r, True)), outfit=cast.soaked("OMAR"))
    person("PIZZA", 2, "hold_box", "carry_boxes", lambda c, r: carry_boxes(c, r, 1)); person("BEN", 3, "idle", "captain_band, sash", lambda c, r: (captain_band(c, r), sash(c, r))); person("BEN", 4, "idle", "fire_helmet", fire_helmet)
    person("OMAR", 5, "idle", "crisps", lambda c, r: crisps(c, r, "r")); person("BEN", 6, "phone_text", "phone_screen", hold=("phone", "r", dict(screen=phone_screen("tv")))); person("BEN", 7, "idle", "rod", lambda c, r: rod(c, r, "r"))
    pushup(c, "PIKE", 1530, 700, 0., .72); pushup(c, "PIKE", 1530, 860, .55, .72); text(c, 1440, 890, "pushups up / down", 17)
    save(sf, "kit_props.jpg")
    sf, c = sheet(2400, 2025, "3a2a2c")
    def tile(i, fn, k=.333, w=2400, h=1350):
        c.save(); c.translate(i % 3 * 800, i // 3 * 450); c.rectangle(4, 4, 792, 442); c.clip(); c.scale(k, k); fn(); c.restore()
    tile(0, lambda: page(c, t=1., write=(6, 2, .3, 1.2))); tile(1, lambda: page(c, [(0, "Mia", "")], box=(300, 300, 1800, 700)))
    tile(2, lambda: page(c, [(412, "Rosie (milk)", "NO"), (413, "ROSIE", "", "rosie")], wavy=True, finger=None)); tile(3, lambda: page(c, rows_before(413, 7), mouths=1., t=1.3))
    tile(4, lambda: page(c, [(0, "RULE 2:", None), (0, "THE FIRST YES WINS.", None)], rub=.7)); tile(5, lambda: page(c, [(413, "ROSIE", "NO!", "rosie"), (414, "Mia", "NO")], wavy=True, write=(1, 2, 0., 2.), t=1.2))
    for i, (k, b, wv) in enumerate(((.25, False, False), (.5, False, False), (.75, False, True), (.3, True, False))):
        tile(6 + i, lambda: (K._rgb(c, "6fae9a"), c.paint(), page_turn(c, k, b, wv)), .4167)
    tile(10, lambda: flutter(c, 2.0), .4167); tile(11, lambda: page(c, rows_before(413, 6), finger=3))
    save(sf, "kit_pages.jpg")


def _more():
    """assets/kit_props2.jpg: inserts and small props of the second round"""
    from types import SimpleNamespace as NS
    here = _boot(); from PIL import Image
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1600, 1500); c = cairo.Context(sf); K._rgb(c, "dfe8dd"); c.paint()
    def tile(i, fn, u, cap, **kw):
        c.save(); c.translate(i % 4 * 400, i // 4 * 250); c.rectangle(3, 3, 394, 222); c.clip(); c.scale(1 / 6, 1 / 6)
        s = NS(u=u, t=u, put=lambda y, g, layer=0: g(c)); fn(s, **kw); c.restore(); text(c, i % 4 * 400 + 200, i // 4 * 250 + 237, cap, 17)
    for i, (u, th) in enumerate(((.7, "plate"), (1.3, "plate"), (2.6, "plate"), (1.3, "ball"))):
        tile(i, insert_tug, u, f"insert_tug {th} {u}", thing=th, who="ROSIE" if th == "plate" else "PUPIL2")
    tile(4, insert_phone, .3, "insert_phone tv"); tile(5, insert_phone, .2, "insert_phone help, wave", kind="help", who="TOWN3", shake=0., thumb="wave")
    tile(6, insert_shake, 1.3, "insert_shake"); tile(7, insert_shake, 2.4, "insert_shake part", act="part")
    m = 420
    street_bin(c, 90, 860, 260); street_bin(c, 260, 860, 260, book_at=.5); street_bin(c, 430, 860, 260, book_at=1.); text(c, 260, 888, "street_bin, book_at", 17)
    page_line(c, 560, 1140, 560, m, 4, .7, 980); text(c, 850, 760, "page_line", 17)
    for i, (who, cap, fn) in enumerate((("OMAR", "kit_bag", lambda c, r: (armbands(c, r), whistle(c, r), kit_bag(c, r))), ("OMAR", "kit_bag hand", lambda c, r: kit_bag(c, r, "r")), ("ROSIE", "hairdryer", lambda c, r: hairdryer(c, r, "r", 1, .4)))):
        p = M.pose("idle", .5, 1, who); q_ = {}; p.update(seal(who, p, marks(who)(q_))); fn(c, K.draw(c, who, 640 + 200 * i, 1420, p, .5, 1.1)); text(c, 640 + 200 * i, 1452, cap, 17)
    for i, (lid, t, kw) in enumerate((("c04_n4", .2, {}), ("c04_n4", 1.5, {}), ("c04_w1", 1.5, dict(real=.2)))):
        p = M.pose("idle", t, 1, "BAKER"); q_ = real_smile(t, kw["real"])(p) if kw else {}; p.update(seal("BAKER", p, marks("BAKER", "", lid, t)(q_)))
        c.save(); c.rectangle(100 + i * 170 - 84, 920, 168, 300); c.clip(); K.draw(c, "BAKER", 100 + i * 170, 1040 + .8 * K.height("BAKER", .95), p, t, .95); c.restore()
    text(c, 260, 1245, "Mrs. Bell: tired, automatic", 17)
    sf.write_to_png("/tmp/m.png"); Image.open("/tmp/m.png").convert("RGB").save(here / "assets" / "kit_props2.jpg", quality=90)


if __name__ == "__main__":
    import sys
    sys.modules["sn_kit"] = sys.modules[__name__]
    a = sys.argv[1] if len(sys.argv) > 1 else "examples"
    _faces() if a == "faces" else _props() if a == "props" else _more() if a == "more" else _check(a, sys.argv[2:])
