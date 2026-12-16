"""Yellow police tape strung between striped stakes, sagging, with repeated 'POLICE LINE  DO NOT CROSS' text.
Anchor: first stake base. Units cm (frame 100/m). Text never mirrors.
state: length_m (default 6), stakes (count, default 4), sag (cm, default 14), flutter (phase 0..1, animate),
       text, broken (True: the span after the 2nd stake hangs down, someone ducked under / cut it), height_m (0.95)."""
from math import sin, cos, atan2, hypot, pi
from ..core import _save, _box, _line, _oval, _shape, _word, _grad
from ._metal import frame

meta = dict(name="police_tape", size_m=(6, 1.0), views=("side",),
            contacts={"tape_height_m": .95},
            animatable={"flutter": (0, 1), "broken": (False, True), "length_m": "metres"})

YEL, DARK = "ffd23f", "1d1d22"


def _stake(c, x, h):
    _oval(c, x, 0, 16, 3.5, "00000030")
    _box(c, x-14, -6, 28, 6, 2, _grad(-6, 0, "e24a3a", "a8322a"), "6e1f1a", .8)       # weighted base
    _box(c, x-2.6, -h-6, 5.2, h, 1.5, "fafafa", "6b6b72", .6)
    for k in range(int(h/14)):
        if k % 2:
            _box(c, x-2.6, -h-6+k*14, 5.2, 14, 0, "e24a3a")
    _oval(c, x, -h-7, 3.6, 3.6, "2b2b30")


def _span(c, p0, p1, sag, flutter, text, d, seed):
    n = 16
    pts = []
    for i in range(n+1):
        t = i/n
        x = p0[0]+(p1[0]-p0[0])*t
        y = p0[1]+(p1[1]-p0[1])*t+sag*4*t*(1-t)+sin(t*pi*3+flutter*2*pi+seed)*2.2*sin(pi*t)
        pts.append((x, y))
    # tape as a ribbon 6 cm tall, twisting slightly
    top = [(x, y-3) for x, y in pts]
    bot = [(x, y+3+sin(i*.7+flutter*6)*.6) for i, (x, y) in enumerate(pts)]
    _shape(c, top+bot[::-1], YEL, "c79a14", .5)
    # text: one word chunk per few segments, rotated along the tape
    words = (text+"   ")*6
    seg = 3
    k = 0
    for i in range(0, n-seg+1, seg):
        a, b = pts[i], pts[i+seg]
        ang = atan2(b[1]-a[1], b[0]-a[0])
        L = hypot(b[0]-a[0], b[1]-a[1])
        chunk = text.split("  ")[k % len(text.split("  "))]
        k += 1
        with _save(c):
            c.translate((a[0]+b[0])/2, (a[1]+b[1])/2)
            c.rotate(ang)
            c.scale(d, 1)
            w = min(L*.86, len(chunk)*3.1)
            _word(c, chunk, -w/2, -2.1, w, 4.2, DARK)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    L = float(st.get("length_m", 6))*100
    n = max(2, int(st.get("stakes", 4)))
    h = float(st.get("height_m", .95))*100
    sag = float(st.get("sag", 14))
    fl = float(st.get("flutter", 0))
    text = st.get("text", "POLICE LINE  DO NOT CROSS")
    d = 1 if facing >= 0 else -1
    with frame(c, x, ground_y, px_per_m, facing):
        xs = [L*i/(n-1) for i in range(n)]
        for xx in xs:
            _stake(c, xx, h)
        for i in range(n-1):
            p0, p1 = (xs[i], -h), (xs[i+1], -h)
            if st.get("broken") and i == 1:
                _span(c, p0, (xs[i]+30, -8), 6, fl, text, d, i)
                _span(c, (xs[i+1]-26, -10), p1, 4, fl, text, d, i+5)
                continue
            _span(c, p0, p1, sag, fl, text, d, i)
        for xx in xs:                                    # knot over the stake top
            _oval(c, xx, -h, 4, 4, YEL, "c79a14", .6)
