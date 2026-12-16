"""Grandpa's gravity dial: round brass wall gauge on a walnut plaque, with the small trim knob under it.
Front view only (wall object; facing is ignored so numbers never mirror). Units inside: mm.
state: value 0..1000 (needle + counter), glow 0..1, crack 0..1, knob 'ok'|'broken'|'none', knob_turn 0..1,
       tape True/False (Grandpa's yellow 'DON'T' tape; torn when the knob is broken), mount_h (centre height, m),
       wobble (needle jitter in degrees, animate with sin(t)), counter (override the 4-digit counter text).
Scale: 1 -> 100 is logarithmic over the first 18 % of the sweep, 100 -> 1000 is linear (marks every 100)."""
from math import cos, sin, radians, log10, pi
import cairo
from ..core import _save, _box, _oval, _grad, _line, _shape, _word, _paint
from .heavy_fx import crack_star
from ..props._hand import hand_text

meta = dict(name="gravity_dial", size_m=(.6, 1.0), depth_m=.08, views=("front",),
            contacts={"centre": (0, 1.55), "knob": (0, 1.22), "bezel_radius_m": .25},
            animatable={"value": (0, 1000), "glow": (0, 1), "crack": (0, 1), "knob": ("ok", "broken", "none"),
                        "knob_turn": (0, 1), "tape": (False, True), "wobble": "degrees"})

R, RF = 250, 222          # bezel and face radius (mm)
A0, SWEEP = 135, 270      # start angle (screen, y down), clockwise sweep
BRASS = ("fff0b0", "e9b85a", "b77b2c", "7a4b1d")


def frac(v):
    v = float(v)
    if v <= 1:
        return -.025+.025*max(0, v)
    if v <= 100:
        return .18*log10(v)/2
    return .18+.82*(min(v, 1100)-100)/900


def angle(v):
    return radians(A0+SWEEP*frac(v))


def _brass(r):
    g = cairo.LinearGradient(-r*.7, -r, r*.7, r)
    for i, col in enumerate(BRASS):
        g.add_color_stop_rgb(i/3, *[int(col[k:k+2], 16)/255 for k in (0, 2, 4)])
    return g


def _ring(c, r0, r1, src):
    c.new_path()
    c.arc(0, 0, r1, 0, 2*pi)
    c.arc_negative(0, 0, r0, 2*pi, 0)
    _paint(c, src)
    c.fill()


def _glow(c, r0, r1, col, a):
    g = cairo.RadialGradient(0, 0, r0, 0, 0, r1)
    rgb = [int(col[k:k+2], 16)/255 for k in (0, 2, 4)]
    g.add_color_stop_rgba(0, *rgb, a)
    g.add_color_stop_rgba(.45, *rgb, a*.45)
    g.add_color_stop_rgba(1, *rgb, 0)
    c.new_path()
    c.arc(0, 0, r1, 0, 2*pi)
    c.set_source(g)
    c.fill()


def _glow_col(v):
    t = max(0, min(1, (float(v)-300)/700))
    a, b = (255, 196, 92), (255, 82, 58)
    return "%02x%02x%02x" % tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))


def _ticks(c):
    for v in [2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90]:
        a = angle(v)
        L = 18 if v in (10, 50) else 10
        _line(c, [(cos(a)*(RF-14), sin(a)*(RF-14)), (cos(a)*(RF-14-L), sin(a)*(RF-14-L))], "6b5a48", 3 if L > 10 else 2)
    for v in range(150, 1000, 100):
        a = angle(v)
        _line(c, [(cos(a)*(RF-14), sin(a)*(RF-14)), (cos(a)*(RF-36), sin(a)*(RF-36))], "4a3d33", 4)
    for v in range(125, 1000, 25):
        if v % 50:
            a = angle(v)
            _line(c, [(cos(a)*(RF-14), sin(a)*(RF-14)), (cos(a)*(RF-26), sin(a)*(RF-26))], "7a6a58", 2)
    for v in [1]+list(range(100, 1001, 100)):
        a = angle(v)
        _line(c, [(cos(a)*(RF-12), sin(a)*(RF-12)), (cos(a)*(RF-46), sin(a)*(RF-46))], "2d2420", 7)


def _numbers(c):
    for v in [1]+list(range(100, 1001, 100)):
        a = angle(v)
        txt = str(v)
        h = 25
        w = {1: 9}.get(len(txt), 14.5*len(txt)) if txt != "1" else 9
        rr = RF-78
        x, y = cos(a)*rr, sin(a)*rr
        col = "c8341f" if v >= 900 else "2d2420"
        _word(c, txt, x-w/2, y-h/2, w, h, col)


def _zone(c, v0, v1, col, r0, r1):
    c.new_path()
    c.arc(0, 0, r1, angle(v0), angle(v1))
    c.arc_negative(0, 0, r0, angle(v1), angle(v0))
    c.close_path()
    _paint(c, col)
    c.fill()


def _needle(c, v, wob):
    a = angle(v)+radians(wob)
    with _save(c):
        c.rotate(a)
        _shape(c, [(-58, -11), (RF-30, -2.5), (RF-18, 0), (RF-30, 2.5), (-58, 11)],
               _grad(-11, 11, "ff7a5c", "d62f1c", "8f1d12"), "7a1a10", 2.5)
        _line(c, [(-40, -4), (RF-40, -1)], "ffb3a0", 2)
        _oval(c, -62, 0, 22, 22, _grad(-22, 22, "e04a33", "8f1d12"), "6c160e", 2.5)
    _oval(c, 0, 0, 30, 30, _brass(30), "6e4519", 3)
    _oval(c, 0, 0, 13, 13, _grad(-13, 13, "fff3c4", "b6843a"), "6e4519", 2)
    _oval(c, -5, -6, 4, 3, "ffffffcc")


def _counter(c, text, glow):
    w, h = 124, 42
    y = 122
    _box(c, -w/2-8, y-8, w+16, h+16, 10, _brass(80), "6e4519", 2.5)
    _box(c, -w/2, y, w, h, 5, "201a18", "120e0d", 2)
    cw = w/len(text)
    for i, ch in enumerate(text):
        x0 = -w/2+i*cw
        _box(c, x0+3, y+3, cw-6, h-6, 3, _grad(y, y+h, "efe8d8", "fffaf0", "d6cdbb"))
        _word(c, ch, x0+cw*.28, y+11, cw*.44, h-22, "c8341f" if glow > .5 and text >= "0900" else "2a221e")
        _line(c, [(x0+3, y+h/2), (x0+cw-3, y+h/2)], "00000022", 1.5)
    _box(c, -w/2, y, w, 12, 5, "0000002a")


def _knob(c, st):
    kind = st.get("knob", "ok")
    turn = float(st.get("knob_turn", 0))
    y = 330
    _oval(c, 0, y, 62, 62, _brass(62), "6e4519", 3)
    _oval(c, 0, y, 50, 50, _grad(y-50, y+50, "d9a85a", "fbe2a0"), "8a5a22", 2)
    for i in range(9):          # tiny scale arc around the knob
        a = radians(150+i*30)
        _line(c, [(cos(a)*52, y+sin(a)*52), (cos(a)*58, y+sin(a)*58)], "5a3c1c", 2.5)
    for k in (-1, 1):
        _oval(c, k*46, y+44, 5, 5, _grad(y+39, y+49, "fff3c4", "8a5a22"), "5a3c1c", 1)
    if kind == "ok":
        with _save(c):
            c.translate(0, y)
            c.rotate(radians(-120+240*turn))
            _oval(c, 0, 0, 36, 36, _grad(-36, 36, "4c3a33", "1f1714"), "140e0c", 2)
            for i in range(24):
                a = 2*pi*i/24
                _line(c, [(cos(a)*31, sin(a)*31), (cos(a)*36, sin(a)*36)], "6a554b", 2)
            _oval(c, 0, 0, 24, 24, _grad(-24, 24, "6a554b", "2b201c"))
            _box(c, -4, -34, 8, 26, 3, "fff3d6")
            _oval(c, -9, -12, 8, 5, "ffffff40")
    elif kind == "broken":
        _oval(c, 0, y, 12, 12, _grad(y-12, y+12, "d8dbe0", "7d828c"), "4d515a", 2)
        _shape(c, [(-9, y-2), (-7, y-14), (-2, y-9), (3, y-17), (8, y-8), (9, y-2)], "a9aeb7", "4d515a", 1.5)
        for a, L in ((.4, 40), (2.3, 34), (3.9, 30)):
            _line(c, [(cos(a)*16, y+sin(a)*16), (cos(a)*L, y+sin(a)*L)], "fff6d855", 2)
    else:
        _oval(c, 0, y, 8, 8, "1b1412")
    if st.get("tape", True):
        torn = kind != "ok"
        with _save(c):
            c.translate(0, y+82)
            c.rotate(radians(-4))
            pts = [(-92, -20), (92, -20), (96, -8), (90, 4), (94, 20), (-90, 20), (-95, 6), (-90, -6)]
            if torn:
                pts = [(-92, -20), (8, -20), (-4, -8), (12, 2), (-2, 20), (-90, 20), (-95, 6), (-90, -6)]
            _shape(c, pts, _grad(-20, 20, "ffe680", "f4c94a"), "c99a2a", 1.5)
            for i in range(6):
                _line(c, [(-88+i*30, -18), (-86+i*30, 18)], "ffffff22", 6)
            with _save(c):
                c.new_path()
                for i, p in enumerate(pts):
                    (c.move_to if i == 0 else c.line_to)(*p)
                c.close_path()
                c.clip()
                hand_text(c, "DON'T", -66, 12, 26, "1d1a2a", width=5, seed=7, slant=.08, wobble=.08, alpha=.95)


def draw_at(c, cx, cy, radius_px, state=None):
    """Close-up helper: dial centre at (cx, cy) with bezel radius radius_px."""
    st = state or {}
    v = float(st.get("value", 100))
    glow = max(0., min(1., float(st.get("glow", .35))))
    crack = float(st.get("crack", 0))
    gcol = st.get("glow_col") or _glow_col(v)
    with _save(c):
        c.translate(cx, cy)
        c.scale(radius_px/R, radius_px/R)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        # walnut plaque with brass screws
        _box(c, -300, -300, 600, 760, 60, _grad(-300, 460, "9a5e38", "7d4728", "5e3420"), "4a2817", 4)
        _box(c, -282, -282, 564, 724, 48, _grad(-282, 440, "a8693f", "8a5030"), "6b3b22", 2)
        for x0 in range(-250, 260, 62):
            _line(c, [(x0, -270), (x0+14, 0), (x0-6, 430)], "6b3b2233", 5)
        for sx, sy in ((-248, -248), (248, -248), (-248, 410), (248, 410)):
            _oval(c, sx, sy, 13, 13, _brass(13), "6e4519", 2)
            _line(c, [(sx-8, sy), (sx+8, sy)], "6e4519", 3)
        if glow > 0:
            _glow(c, R*.9, R*1.55, gcol, .55*glow)
        # bezel
        _oval(c, 4, 10, R+8, R+8, "00000030")
        _oval(c, 0, 0, R, R, _brass(R), "6e4519", 4)
        _ring(c, R-20, R-6, _grad(-R, R, "7a4b1d", "e9b85a", "fff0b0"))
        for i in range(24):
            a = 2*pi*i/24
            _oval(c, cos(a)*(R-13), sin(a)*(R-13), 4.5, 4.5, _grad(-5, 5, "fff6d0", "8a5a22"))
        # enamel face
        face = cairo.RadialGradient(-40, -60, 20, 0, 0, RF)
        warm = [int(gcol[k:k+2], 16)/255 for k in (0, 2, 4)]
        t = .28*glow
        face.add_color_stop_rgb(0, *(1-t*(1-w) for w in warm))
        face.add_color_stop_rgb(1, *((.93-t*(.93-w*.85)) for w in warm))
        _oval(c, 0, 0, RF, RF, face, "8a6a40", 3)
        _ring(c, RF-6, RF, "c9b38c")
        _zone(c, 600, 900, "f2b34ccc", RF-36, RF-16)
        _zone(c, 900, 1000, "e2422ad9", RF-36, RF-16)
        _ticks(c)
        _numbers(c)
        # the G
        if glow > 0:
            with _save(c):
                c.translate(0, -78)
                _glow(c, 10, 95, gcol, .8*glow)
        _word(c, "G", -26, -116, 52, 66, "8a5a22")
        if glow > 0:
            _word(c, "G", -26, -116, 52, 66, gcol+"%02x" % round(255*glow))
        _word(c, "x EARTH", -46, -40, 92, 13, "6b5a48")
        _counter(c, st.get("counter") or "%04d" % round(max(0, min(9999, v))), glow)
        _word(c, "GRAVITY", -44, 180, 88, 13, "6b5a48")
        _needle(c, v, float(st.get("wobble", 0)))
        # glass
        with _save(c):
            c.new_path()
            c.arc(0, 0, RF, 0, 2*pi)
            c.clip()
            _shape(c, [(-RF, -40), (-RF*.4, -RF), (-RF*.1, -RF), (-RF, 30)], "ffffff2e")
            _shape(c, [(RF*.55, RF*.5), (RF*.75, RF*.2), (RF*.8, RF*.28), (RF*.62, RF*.58)], "ffffff24")
            if crack > 0:
                crack_star(c, 70, -60, RF*1.25, crack, seed=11, dark="5b5f66", light="ffffff", lw=max(.8, radius_px*.009), n=7)
                if crack > .55:
                    _oval(c, 70, -60, 14*crack, 14*crack, "ffffff88", "5b5f66", 1.5)
        _knob(c, st)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    h = float(st.get("mount_h", 1.55))
    draw_at(c, x, ground_y-h*px_per_m, R/1000*px_per_m, st)
