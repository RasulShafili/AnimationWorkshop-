"""Grandpa's gravity machine: brass boiler with a glowing core window, copper pipes to the ceiling, control cabinet
with three gauges and the big red lever. Side elevation, about the size of a box truck (5.6 x 3.0 m). Units mm.
Anchor: floor contact, centre. Text never mirrors.
state: lever 0..1 (0 = up/ON, 1 = down/OFF), glow 0..1, pulse 0..1 (phase of the hum; animate t*hz % 1),
       steam 0..1 + steam_t (seconds, puffs drift), core_col (hex), gauges (3 values 0..1),
       photo (Grandpa's polaroid taped on the cabinet), recorder (small tape recorder labelled 'BEN'),
       shake (px offset for the roar; pass a small number), pipe_top (m, default 3.0: where the pipes meet the ceiling)."""
from math import cos, sin, pi, radians
import random
import cairo
from ..core import _save, _box, _grad, _line, _shape, _oval, _word, _paint
from ..home.kitchen_counter import _local
from ..props._hand import hand_text

meta = dict(name="basement_machine", size_m=(5.6, 3.0), depth_m=2.4, views=("side",),
            contacts={"lever_pivot": (2.15, 1.11), "lever_grip_up": (2.1, 1.71), "lever_grip_down": (2.49, .62),
                      "core": (-.55, 1.42), "recorder": (1.81, .76), "photo": (1.8, 1.48), "ceiling": 3.0},
            animatable={"lever": (0, 1), "glow": (0, 1), "pulse": (0, 1), "steam": (0, 1), "shake": "px",
                        "photo": (False, True), "recorder": (False, True)})

BRASS = ("fff1b8", "f0c060", "c88a30", "8a5a1e")
COPPER = ("ffc7a0", "e58a55", "b8582e", "7c3a1e")
EDGE_B, EDGE_C, IRON = "6e4519", "6b2f17", "3c3f4d"


def _hgrad(x0, x1, cols):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for i, col in enumerate(cols):
        g.add_color_stop_rgb(i/(len(cols)-1), *[int(col[k:k+2], 16)/255 for k in (0, 2, 4)])
    return g


def _vgrad(y0, y1, cols):
    return _grad(y0, y1, *cols)


def _rivets(c, pts, r=11):
    for x, y in pts:
        _oval(c, x, y, r, r, _grad(y-r, y+r, "fff6d6", "9a6a2a"), EDGE_B, 1.5)


def _text(c, d, s, cx, y, w, h, col):
    with _save(c):
        c.translate(cx, y)
        c.scale(d, 1)
        _word(c, s, -w/2, 0, w, h, col)


def _pipe_v(c, x, y0, y1, w, cols=COPPER, edge=EDGE_C):
    _box(c, x-w/2, min(y0, y1), w, abs(y1-y0), w*.2, _hgrad(x-w/2, x+w/2, cols), edge, 4)
    _line(c, [(x-w*.18, min(y0, y1)+10), (x-w*.18, max(y0, y1)-10)], "ffffff66", w*.12)


def _pipe_h(c, x0, x1, y, w, cols=COPPER, edge=EDGE_C):
    _box(c, min(x0, x1), y-w/2, abs(x1-x0), w, w*.2, _vgrad(y-w/2, y+w/2, cols), edge, 4)
    _line(c, [(min(x0, x1)+10, y-w*.18), (max(x0, x1)-10, y-w*.18)], "ffffff66", w*.12)


def _flange(c, x, y, w, h, vertical=True):
    if vertical:
        _box(c, x-w/2, y-h/2, w, h, 6, _hgrad(x-w/2, x+w/2, BRASS), EDGE_B, 3)
    else:
        _box(c, x-h/2, y-w/2, h, w, 6, _vgrad(y-w/2, y+w/2, BRASS), EDGE_B, 3)


def _elbow(c, x, y, r, w, a0, a1, cols=COPPER):
    for col, lw in ((EDGE_C, w+8), (cols[2], w), (cols[1], w*.62), ("ffffff55", w*.15)):
        c.new_path()
        c.arc(x, y, r, a0, a1)
        _paint(c, col)
        c.set_line_width(lw)
        c.stroke()


def _wheel(c, x, y, r, rot=0):
    with _save(c):
        c.translate(x, y)
        c.rotate(rot)
        for k in range(5):
            a = 2*pi*k/5
            _line(c, [(0, 0), (cos(a)*r*.85, sin(a)*r*.85)], "8f241a", r*.14)
        c.new_path()
        c.arc(0, 0, r*.88, 0, 2*pi)
        c.set_source_rgb(.56, .14, .1)
        c.set_line_width(r*.2)
        c.stroke()
        c.new_path()
        c.arc(0, 0, r*.88, pi*1.1, pi*1.6)
        c.set_source_rgba(1, .7, .6, .6)
        c.set_line_width(r*.06)
        c.stroke()
        _oval(c, 0, 0, r*.2, r*.2, _grad(-r*.2, r*.2, "fff1b8", "8a5a1e"), EDGE_B, 2)


def _gauge(c, x, y, r, val):
    _oval(c, x, y, r, r, _hgrad(x-r, x+r, BRASS), EDGE_B, 3)
    _oval(c, x, y, r*.8, r*.8, _grad(y-r, y+r, "fffdf4", "e9e2cf"), "8a6a40", 2)
    for k in range(9):
        a = radians(135+270*k/8)
        _line(c, [(x+cos(a)*r*.62, y+sin(a)*r*.62), (x+cos(a)*r*.74, y+sin(a)*r*.74)], "3a302a", 3)
    c.new_path()
    c.arc(x, y, r*.68, radians(135+270*.8), radians(405))
    c.set_source_rgba(.88, .26, .16, .9)
    c.set_line_width(r*.1)
    c.stroke()
    a = radians(135+270*max(0, min(1, val)))
    _line(c, [(x, y), (x+cos(a)*r*.66, y+sin(a)*r*.66)], "c8341f", r*.07)
    _oval(c, x, y, r*.1, r*.1, "3a302a")
    _shape(c, [(x-r*.6, y-r*.3), (x-r*.2, y-r*.72), (x, y-r*.75), (x-r*.55, y-r*.1)], "ffffff44")


def _glow(c, x, y, r, col, a):
    rgb = [int(col[k:k+2], 16)/255 for k in (0, 2, 4)]
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a)
    g.add_color_stop_rgba(.4, *rgb, a*.5)
    g.add_color_stop_rgba(1, *rgb, 0)
    c.new_path()
    c.arc(x, y, r, 0, 2*pi)
    c.set_source(g)
    c.fill()


def _core(c, x, y, R, col, g, pulse):
    """Porthole on the boiler with the glowing gravity core inside."""
    _oval(c, x, y, R+70, R+70, _hgrad(x-R, x+R, BRASS), EDGE_B, 5)
    _oval(c, x, y, R+30, R+30, _grad(y-R, y+R, "8a5a1e", "f0c060", "fff1b8"), EDGE_B, 3)
    _rivets(c, [(x+cos(2*pi*k/16)*(R+50), y+sin(2*pi*k/16)*(R+50)) for k in range(16)], 13)
    rgb = [int(col[k:k+2], 16)/255 for k in (0, 2, 4)]
    inner = cairo.RadialGradient(x, y, 0, x, y, R)
    inner.add_color_stop_rgb(0, 1, 1, .96)
    inner.add_color_stop_rgb(.25+.1*g, *[min(1, v*1.1) for v in rgb])
    inner.add_color_stop_rgb(1, *[v*.18 for v in rgb])
    with _save(c):
        c.new_path()
        c.arc(x, y, R, 0, 2*pi)
        c.clip()
        _oval(c, x, y, R, R, _grad(y-R, y+R, "201a24", "0c0a10"))
        c.new_path()
        c.arc(x, y, R, 0, 2*pi)
        c.set_source(inner)
        c.paint_with_alpha(.25+.75*g)
        # orbit rings around the core (the gravity field)
        for k, (rx, ry, rot) in enumerate(((R*.82, R*.28, .5), (R*.7, R*.22, -.7), (R*.92, R*.16, 1.4))):
            c.save()
            c.translate(x, y)
            c.rotate(rot+pulse*2*pi*(.15 if k % 2 else -.1))
            c.scale(rx, ry)
            c.new_path()
            c.arc(0, 0, 1, 0, 2*pi)
            c.restore()
            c.set_source_rgba(1, .97, .85, .35+.4*g)
            c.set_line_width(R*.025)
            c.stroke()
        _oval(c, x, y, R*.3*(1+.08*sin(pulse*2*pi)), R*.3*(1+.08*sin(pulse*2*pi)), "fffef2")
        _shape(c, [(x-R*.8, y-R*.3), (x-R*.3, y-R*.85), (x-R*.1, y-R*.92), (x-R*.75, y-R*.05)], "ffffff33")


def _steam(c, x, y, amount, t):
    rng = random.Random(9)
    for k in range(7):
        ph = (t*.45+k/7) % 1
        r = 60+220*ph
        a = amount*(1-ph)*.85
        px = x+rng.uniform(-40, 40)+ph*260
        py = y-ph*900
        _oval(c, px, py, r, r*.8, "ffffff%02x" % round(255*a))
        _oval(c, px-r*.25, py-r*.2, r*.5, r*.4, "ffffff%02x" % round(200*a))


def _photo(c, d):
    with _save(c):
        c.translate(1800, -1480)
        c.rotate(-.08)
        c.scale(.72, .72)
        _box(c, -150, -170, 300, 360, 8, "fdfbf4", "cfc6b4", 3)
        _box(c, -125, -145, 250, 250, 4, _grad(-145, 105, "f4d7a6", "c99a68"))
        _box(c, -125, 30, 250, 75, 0, "7f8fa6")              # sweater
        _oval(c, 0, -40, 78, 78, _grad(-118, 38, "403a44", "14121a"))   # glossy black head
        _oval(c, -28, -70, 18, 10, "ffffff55")
        _shape(c, [(-82, -60), (-70, -112), (0, -128), (70, -112), (82, -60), (60, -96), (0, -108), (-60, -96)], "e9e6e0")
        for ex in (-26, 26):
            _oval(c, ex, -36, 20, 20, "00000000", "d9d2c8", 5)       # glasses
            _oval(c, ex, -36, 6, 7, "ffffff")
        _line(c, [(-14, -10), (0, -4), (14, -10)], "ffffff", 4)
        _oval(c, -48, -12, 10, 6, "e58a9a88")
        _oval(c, 48, -12, 10, 6, "e58a9a88")
        with _save(c):
            c.scale(d, 1)
            hand_text(c, "GRANDPA '94", -110, 168, 34, "3f3a45", width=4, seed=4)
        for tx in (-1, 1):                                            # tape strips
            with _save(c):
                c.translate(tx*120, -175)
                c.rotate(tx*.5)
                _box(c, -55, -18, 110, 36, 3, "f7efc0bb", "d8c98a88", 1.5)


def _recorder(c, d):
    with _save(c):
        c.translate(1810, -760)
        c.rotate(.04)
        c.scale(.78, .78)
        _box(c, -170, -110, 340, 220, 22, _grad(-110, 110, "4a4d5c", "25272f"), "16171c", 3)
        _box(c, -140, -80, 200, 120, 10, "1b1c22", "0f1013", 2)
        for k in (-1, 1):
            _oval(c, -40+k*48, -20, 26, 26, "d7d9de", "7d808a", 2)
            _oval(c, -40+k*48, -20, 9, 9, "3a3c44")
        for k in range(3):
            _box(c, 82, -80+k*46, 60, 34, 6, ["e05a4a", "e8eaee", "e8eaee"][k], "16171c", 2)
        for k in range(5):
            _line(c, [(-140, 62+k*9), (60, 62+k*9)], "6a6e7c", 3)
        with _save(c):                                                # masking tape label: BEN
            c.translate(-30, 70)
            c.rotate(-.05)
            _box(c, -110, -30, 220, 62, 4, _grad(-30, 32, "fff2b0", "f0d878"), "c9a84a", 2)
            with _save(c):
                c.scale(d, 1)
                hand_text(c, "BEN", -64, 22, 46, "1d1a2a", width=7, seed=12, slant=.06)
        for tx in (-1, 1):
            with _save(c):
                c.translate(tx*175, -60)
                c.rotate(tx*-.9)
                _box(c, -60, -16, 120, 32, 3, "e9e5dccc", "bfb6a688", 1.5)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    d = 1 if facing >= 0 else -1
    lever = max(0., min(1., float(st.get("lever", 0))))
    glow = max(0., min(1., float(st.get("glow", 1-lever))))
    pulse = float(st.get("pulse", 0)) % 1
    col = st.get("core_col", "ffb347")
    g = glow*(.78+.22*sin(2*pi*pulse))
    top = -1000*float(st.get("pipe_top", 3.0))
    sh = float(st.get("shake", 0))
    with _local(c, x+sh, ground_y, px_per_m, d):
        # soft hum light on the surroundings
        if g > 0:
            _glow(c, -550, -1420, 2600, col, .35*g)
        # pipes to the ceiling (behind the boiler)
        for px_, w in ((-2100, 150), (-1500, 190), (150, 170), (950, 130)):
            _pipe_v(c, px_, top+40, -1900, w)
            _flange(c, px_, top+40, w+70, 50)
            _flange(c, px_, -1500 if px_ < 0 else -1700, w+60, 46)
        _box(c, -2500, top, 3700, 46, 4, _vgrad(top, top+46, ("8b8f9c", "5d616e")), IRON, 3)     # ceiling plate
        for bx in range(-2400, 1200, 300):
            _oval(c, bx, top+23, 9, 9, "c9ccd4", IRON, 1.5)
        # skid / base frame
        _box(c, -2780, -300, 5560, 300, 18, _vgrad(-300, 0, ("6b6f7e", "474b59", "30333e")), IRON, 5)
        for bx in range(-2700, 2800, 220):
            _oval(c, bx, -260, 11, 11, "9da1ad", IRON, 1.5)
        for fx in (-2600, -1300, 0, 1300, 2500):
            _box(c, fx-120, -70, 240, 70, 8, _vgrad(-70, 0, ("595d6b", "2b2e37")), IRON, 3)
            _oval(c, fx-70, -36, 13, 13, "c9ccd4", IRON, 2)
            _oval(c, fx+70, -36, 13, 13, "c9ccd4", IRON, 2)
        # cradles under the boiler
        for cx in (-2000, -400, 900):
            _shape(c, [(cx-260, -300), (cx-190, -560), (cx+190, -560), (cx+260, -300)],
                   _vgrad(-560, -300, ("5d616e", "3c3f4d")), IRON, 4)
        # the boiler: horizontal brass drum with domed ends
        y0, y1 = -2380, -520
        _box(c, -2700, y0, 3900, y1-y0, 900, _vgrad(y0, y1, ("fff1b8", "f0c060", "c88a30", "9a6a24", "7a4b1d")), EDGE_B, 6)
        _line(c, [(-2300, y0+90), (800, y0+90)], "ffffffaa", 26)
        _line(c, [(-2400, y1-70), (900, y1-70)], "5e3a1255", 30)
        for hx in (-2250, -1650, 450, 1000):                                  # copper hoops
            _box(c, hx-45, y0+12, 90, y1-y0-24, 40, _hgrad(hx-45, hx+45, COPPER), EDGE_C, 4)
            _rivets(c, [(hx, yy) for yy in range(y0+120, y1-60, 210)], 12)
        _rivets(c, [(xx, y0+230) for xx in range(-2150, 1000, 170) if not -1150 < xx < 60], 10)
        # name plate
        _box(c, -1980, -900, 620, 170, 16, _vgrad(-900, -730, ("2c2a33", "17161c")), "fff1b8", 6)
        _text(c, d, "GRAVITY ENGINE", -1670, -870, 520, 54, "f6dc8e")
        _text(c, d, "No. 1  -  1994", -1670, -795, 300, 40, "d8b86a")
        _core(c, -550, -1450, 520, col, g, pulse)
        # pressure dome + steam valve on top
        _box(c, -2550, -2620, 360, 300, 140, _hgrad(-2550, -2190, BRASS), EDGE_B, 4)
        _pipe_v(c, -2370, -2900, -2600, 80, BRASS, EDGE_B)
        _wheel(c, -2370, -2800, 120, pulse*.3)
        if st.get("steam", 0):
            _steam(c, -2370, -2950, float(st["steam"]), float(st.get("steam_t", 0)))
        # pipes boiler -> cabinet
        _pipe_h(c, 1100, 1550, -1900, 130)
        _pipe_h(c, 1100, 1550, -1050, 110)
        _flange(c, 1180, -1900, 190, 44, False)
        _flange(c, 1180, -1050, 170, 44, False)
        _wheel(c, 1330, -1900, 115, .4)
        # control cabinet
        X0, X1, T = 1550, 2760, -2420
        _box(c, X0, T, X1-X0, -300-T, 30, _vgrad(T, -300, ("e9a172", "d27a48", "a9532a")), EDGE_C, 6)
        _box(c, X0+40, T+40, X1-X0-80, 120, 14, _vgrad(T+40, T+160, ("fff1b8", "c88a30")), EDGE_B, 3)
        for k, lc in enumerate(("63e08c", "ffd34d", "ff5c4a")):                 # indicator lamps
            on = (k == 0 and lever < .5) or (k == 2 and g > .7)
            lx = X0+180+k*180
            if on:
                _glow(c, lx, T+100, 90, lc, .7)
            _oval(c, lx, T+100, 34, 34, lc if on else "6a5a50", EDGE_B, 3)
            _oval(c, lx-10, T+90, 10, 7, "ffffff99")
        gv = st.get("gauges", (.35+.6*g, .5+.3*sin(pulse*2*pi)*g, .2+.75*g))
        for k, v in enumerate(gv):
            _gauge(c, X0+260+k*350, T+440, 140, v)
        # panel seams + rivets
        _line(c, [(X0+30, T+650), (X1-30, T+650)], "7c3a1e", 5)
        _rivets(c, [(xx, T+690) for xx in range(X0+80, X1-40, 140)], 9)
        # lever slot plate
        PX, PY = 2150, -1150
        _box(c, PX-110, PY-60, 220, 860, 40, _vgrad(PY-60, PY+800, ("3c3f4d", "22242c")), "16171c", 4)
        _box(c, PX-22, PY, 44, 700, 20, "0f1013")
        _text(c, d, "ON", PX-200, PY-40, 110, 60, "63e08c")
        _text(c, d, "OFF", PX-210, PY+620, 140, 60, "ff6a55")
        # the lever (pivot near the top of the slot, swings down)
        a = radians(-95+150*lever)
        hx, hy = PX+cos(a)*600, PY+40+sin(a)*600
        _line(c, [(PX, PY+40), (hx, hy)], "40434f", 66)
        _line(c, [(PX, PY+40), (hx, hy)], "9ea3ae", 42)
        _line(c, [(PX-8, PY+32), (hx-8, hy-8)], "e6e9ee", 10)
        _oval(c, PX, PY+40, 70, 70, _grad(PY-30, PY+110, "c9ccd4", "5d616e"), IRON, 4)
        _oval(c, hx, hy, 120, 120, _grad(hy-120, hy+120, "ff7a5c", "d62f1c", "8f1d12"), "6c160e", 5)
        _oval(c, hx-40, hy-45, 38, 24, "ffffffaa")
        if st.get("photo", True):
            _photo(c, d)
        if st.get("recorder", False):
            _recorder(c, d)
        # warning stencil on the skid
        for k in range(10):
            _shape(c, [(-1150+k*120, -280), (-1080+k*120, -280), (-1150+k*120+70, -20), (-1220+k*120+70, -20)],
                   "f2c230" if k % 2 else "24252c")
        _box(c, -1240, -290, 1270, 280, 0, "00000000", IRON, 4)
