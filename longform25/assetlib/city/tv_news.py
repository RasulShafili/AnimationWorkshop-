"""TV news feed + a flat-screen TV to show it. Reusable for any film (all text is in the world, on the screen).
draw_screen(c, x, y, w, h, state): the broadcast inside a rectangle (pixels).
draw(c, x, ground_y, px_per_m, facing, state): 55" flat TV on its foot (1.24 x 0.78 m), anchored at the foot centre
       on a surface. Text never mirrors.
state: on (default True), headline (str), kicker ('BREAKING NEWS'), live (True), viewers (str, e.g. '4,000,000 WATCHING'),
       channel ('NEWS 7'), ticker (str), picture: 'street' (Ben's street, uses city/ben_street with picture_state),
       'house' (Ben's house close), a hex colour, or a callable(c, x, y, w, h); picture_state (dict for the set),
       t (seconds: ticker scroll + LIVE dot blink), glow (light spill around the TV 0..1)."""
from math import sin, pi
import cairo
from ..core import _save, _box, _grad, _line, _oval, _shape, _word
from ._setkit import W as SW, H as SH, halo

meta = dict(name="tv_news", size_m=(1.24, .86), views=("front",),
            contacts={"screen_m": (1.18, .67), "foot": (0, 0)},
            animatable={"on": (False, True), "t": "seconds", "picture": ("street", "house", "hex", "callable")})


def _fit(c, text, x, y, w, h, col):
    n = max(1, len(text))
    tw = min(w, h*.72*n)
    _word(c, text, x, y, tw, h, col)
    return tw


def _picture(c, x, y, w, h, st):
    pic = st.get("picture", "street")
    with _save(c):
        c.rectangle(x, y, w, h)
        c.clip()
        if callable(pic):
            pic(c, x, y, w, h)
        elif pic in ("street", "house"):
            from . import ben_street
            ps = dict(dict(pull=.7, time="night", tape=True), **st.get("picture_state", {}))
            k = w/SW if pic == "street" else w/SW*2.2
            with _save(c):
                if pic == "street":
                    c.translate(x, y+h/2-SH*k*.5)
                else:
                    c.translate(x-830*k+w/2, y+h*.62-830*k)
                c.scale(k, k)
                ben_street.draw_set(c, ps)
        else:
            _box(c, x, y, w, h, 0, pic)


def draw_screen(c, x, y, w, h, state=None):
    st = state or {}
    t = float(st.get("t", 0))
    _picture(c, x, y, w, h, st)
    with _save(c):
        c.rectangle(x, y, w, h)
        c.clip()
        u = h/100
        # LIVE bug + channel
        if st.get("live", True):
            on = (t*1.2) % 1 < .6
            _box(c, x+3*u, y+4*u, 17*u, 7*u, 1*u, "d62f2f")
            _oval(c, x+6.5*u, y+7.5*u, 1.6*u, 1.6*u, "ffffff" if on else "ffb3b3")
            _word(c, "LIVE", x+9.5*u, y+5.6*u, 9*u, 3.8*u, "ffffff")
        _box(c, x+w-25*u, y+4*u, 22*u, 7*u, 1*u, "1b2a55cc")
        _fit(c, st.get("channel", "NEWS 7"), x+w-23*u, y+5.6*u, 18*u, 3.8*u, "ffffff")
        vw = st.get("viewers")
        if vw:
            _box(c, x+3*u, y+13*u, len(vw)*2.5*u+6*u, 6*u, 1*u, "000000aa")
            _oval(c, x+6*u, y+16*u, 1.4*u, 1.4*u, "ff4a4a")
            _fit(c, vw, x+9*u, y+14.4*u, len(vw)*2.5*u, 3.2*u, "ffffff")
        # lower third
        _box(c, x, y+h-34*u, w, 34*u, 0, _grad(y+h-34*u, y+h, "00000000", "00000066"))
        kick = st.get("kicker", "BREAKING NEWS")
        _box(c, x+3*u, y+h-31*u, len(kick)*2.6*u+6*u, 7*u, 0, "d62f2f")
        _fit(c, kick, x+6*u, y+h-29.5*u, len(kick)*2.6*u, 4*u, "ffffff")
        _box(c, x+3*u, y+h-24*u, w-6*u, 12*u, 0, _grad(y+h-24*u, y+h-12*u, "ffffff", "e6e9f0"))
        _fit(c, st.get("headline", "THE STREET THAT EATS CARS"), x+6*u, y+h-21.5*u, w-12*u, 7*u, "15203f")
        _box(c, x, y+h-10*u, w, 10*u, 0, "1b2a55")
        tick = st.get("ticker", "GRAVITY LAB ON SCENE  •  MAPLE STREET CLOSED  •  LAMP POSTS BENDING  •  ")
        tw = len(tick)*2.4*u
        off = (t*12*u) % tw
        with _save(c):
            c.rectangle(x, y+h-10*u, w, 10*u)
            c.clip()
            for k in range(3):
                _word(c, tick.replace("•", "-"), x+2*u-off+k*tw, y+h-7.6*u, tw-2*u, 4*u, "ffffff")
    # glass sheen
    _shape(c, [(x, y), (x+w*.35, y), (x+w*.15, y+h), (x, y+h)], "ffffff0c")


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    p = px_per_m
    sw, sh = 1.18*p, .67*p
    sx, sy = x-sw/2, ground_y-.12*p-sh
    if st.get("on", True) and st.get("glow", .5):
        halo(c, x, sy+sh/2, sw*1.1, sh*1.2, "9fc4ff", .25*float(st.get("glow", .5)))
    _box(c, x-.18*p, ground_y-.02*p, .36*p, .02*p, .005*p, _grad(ground_y-.02*p, ground_y, "4a4d5c", "25272f"))
    _box(c, x-.03*p, ground_y-.12*p, .06*p, .11*p, .005*p, "2f323c")
    _box(c, sx-.03*p, sy-.03*p, sw+.06*p, sh+.06*p, .02*p, _grad(sy, sy+sh, "2b2d36", "16171c"), "0c0c10", max(1, .004*p))
    if st.get("on", True):
        draw_screen(c, sx, sy, sw, sh, st)
    else:
        _box(c, sx, sy, sw, sh, 0, _grad(sy, sy+sh, "1d2230", "0e1118"))
        _shape(c, [(sx, sy), (sx+sw*.4, sy), (sx+sw*.2, sy+sh), (sx, sy+sh)], "ffffff10")
    _oval(c, x, sy+sh+.015*p, .006*p, .006*p, "6ad06a" if st.get("on", True) else "d05a5a")
