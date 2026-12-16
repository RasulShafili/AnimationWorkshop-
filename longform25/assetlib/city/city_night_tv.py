"""City at night with an electronics shop window full of TVs showing the news (world 2400x1350, floor 1120 =
the pavement in front of the shop). Skyline: three depth layers of towers with lit windows, a water tower, antenna
lights, moon. Shop: 'BRIGHT TV & RADIO' sign, big window with five TVs (one large) all on the same feed.
state: tv (dict for city/tv_news.draw_screen: headline, viewers, picture, t...), t (seconds: antenna blink),
       rain False/True (light rain streaks + wet pavement reflections), crowd_gap (unused space hint)."""
import random
from math import sin, pi
from ..core import _save, _box, _grad, _line, _shape, _oval, _word
from ._setkit import W, H, FLOOR, PPM, halo, place
from . import tv_news
from ..street import lamp_post as LAMP, fire_hydrant as HYD, trash_bin as BIN

meta = dict(name="city_night_tv", size_m=(W/PPM, H/PPM), views=("front set",),
            contacts={"floor_y": FLOOR, "window": (560, 470, 1290, 560), "big_tv": (1205, 700)},
            animatable={"t": "seconds", "rain": (False, True)})


def _skyline(c, t):
    _box(c, 0, 0, W, FLOOR, 0, _grad(0, FLOOR, "0c1230", "1b2552", "3a3f72"))
    rng = random.Random(7)
    for _ in range(90):
        _oval(c, rng.uniform(0, W), rng.uniform(0, 380), 1.5, 1.5, "e8ecff")
    halo(c, 2100, 160, 200, 200, "f4f1dc", .25)
    _oval(c, 2100, 160, 56, 56, "f4f1dc")
    _oval(c, 2085, 150, 10, 8, "e2dfc8")
    for layer, (base, cols, win, p) in enumerate(((760, ("27305f", "1f2750"), "4a5a9a", .25),
                                                  (880, ("1c2349", "161c3c"), "f2c46a", .35),
                                                  (980, ("141a38", "0f1430"), "ffd27a", .45))):
        x = -60
        while x < W+40:
            w = rng.uniform(150, 280)
            h = rng.uniform(420, 720)-layer*110
            top = base-h
            _box(c, x, top, w, FLOOR-top, 0, _grad(top, FLOOR, *cols))
            _box(c, x, top, w, 6, 0, "ffffff12")
            for wy in range(int(top+26), int(FLOOR-40), 44):
                for wx in range(int(x+16), int(x+w-26), 36):
                    if rng.random() < p:
                        _box(c, wx, wy, 18, 24, 2, win)
            kind = rng.random()
            if kind < .18 and abs(x+w/2-2100) > 90:            # antenna with blinking light (never on the moon)
                _line(c, [(x+w/2, top), (x+w/2, top-110)], "4a5070", 4)
                if (t*1.1+x*.01) % 1 < .5:
                    halo(c, x+w/2, top-112, 22, 22, "ff4a4a", .8)
                    _oval(c, x+w/2, top-112, 5, 5, "ff8a8a")
            elif kind < .3 and layer == 1:                    # water tower
                for lx in (-30, 30):
                    _line(c, [(x+w/2+lx, top), (x+w/2+lx*.6, top-60)], "3a4068", 5)
                _box(c, x+w/2-45, top-140, 90, 84, 10, _grad(top-140, top-56, "5a4a52", "3a2f38"), "2a2228", 2)
                _shape(c, [(x+w/2-52, top-138), (x+w/2, top-176), (x+w/2+52, top-138)], "4a3c44", "2a2228", 2)
            x += w+rng.uniform(4, 30)


def _shop(c, st):
    # facade (brick) with the shop window; upper floor windows
    _box(c, 280, 300, 1850, FLOOR-300, 0, _grad(300, FLOOR, "8a4a3c", "6e3a30"))
    _box(c, 262, 286, 1886, 24, 3, _grad(286, 310, "b0a89a", "7a7266"), "4a443c", 2)      # parapet
    for y in range(310, FLOOR, 26):
        _line(c, [(280, y), (2130, y)], "5a2e26", 2)
        off = 0 if (y//26) % 2 else 40
        for x in range(280+off, 2130, 80):
            _line(c, [(x, y), (x, y+26)], "5a2e2688", 2)
    # sign
    _box(c, 420, 330, 1570, 110, 10, _grad(330, 440, "1b2a55", "0f1a3a"), "0a0f22", 4)
    halo(c, 1205, 385, 760, 90, "6ae0ff", .25)
    _word(c, "BRIGHT TV & RADIO", 520, 352, 1370, 66, "8ff0ff")
    # awning
    for k in range(16):
        x = 420+k*98.1
        _shape(c, [(x, 450), (x+98.1, 450), (x+98.1+10, 520), (x+10, 520)], "d64545" if k % 2 else "f4efe6", "8a2e2e", 2)
    for k in range(16):
        x = 430+k*98.1
        c.new_path()
        c.arc(x+49, 520, 49, 0, pi)
        c.set_source_rgb(*((.84, .27, .27) if k % 2 else (.96, .94, .9)))
        c.fill()
    # window frame + interior
    X, Y, WW, HH = 470, 590, 1470, 470
    _box(c, X-24, Y-24, WW+48, HH+48, 6, _grad(Y, Y+HH, "3a3d48", "22242c"), "14151a", 3)
    _box(c, X, Y, WW, HH, 0, _grad(Y, Y+HH, "1a1f2e", "2c3246"))
    _box(c, X, Y+HH-80, WW, 80, 0, _grad(Y+HH-80, Y+HH, "5a4a3c", "3f3329"))     # display shelf
    tv = dict(st.get("tv", {}))
    tv.setdefault("headline", "THE HEAVIEST HOUSE ON EARTH")
    tv.setdefault("viewers", "4,000,000 WATCHING")
    tv.setdefault("t", st.get("t", 0))
    # five TVs: big centre, two each side
    big = (X+WW/2-300, Y+30, 600, 340)
    smalls = [(X+40, Y+40, 300, 170), (X+40, Y+230, 300, 170), (X+WW-340, Y+40, 300, 170), (X+WW-340, Y+230, 300, 170)]
    for (x, y, w, h) in [big]+smalls:
        halo(c, x+w/2, y+h/2, w*.8, h*.9, "9fc4ff", .2)
    for (x, y, w, h) in smalls+[big]:
        _box(c, x-10, y-10, w+20, h+20, 6, _grad(y, y+h, "2b2d36", "16171c"), "0c0c10", 2)
        tv_news.draw_screen(c, x, y, w, h, tv)
        _box(c, x+w/2-30, y+h+10, 60, 8, 2, "2f323c")
    # price tags
    for (x, y, w, h), price in zip(smalls, ("$299", "$349", "$399", "$249")):
        _box(c, x+w-70, y+h-30, 64, 26, 3, "fff6c8", "c9a84a", 1.5)
        _word(c, price, x+w-64, y+h-25, 52, 16, "c8341f")
    # glass reflections
    for k, dx in enumerate((120, 520, 1100)):
        _shape(c, [(X+dx, Y), (X+dx+90, Y), (X+dx-60, Y+HH), (X+dx-150, Y+HH)], "ffffff10")
    _box(c, X-30, Y+HH+20, WW+60, 22, 3, _grad(Y+HH+20, Y+HH+42, "6a6d78", "3a3d48"), "22242c", 2)   # sill
    # door
    _box(c, 1990, 590, 120, 510, 4, _grad(590, 1100, "2c3246", "1a1f2e"), "14151a", 3)
    _box(c, 2010, 610, 80, 300, 2, "3a4466")
    _box(c, 2080, 840, 10, 60, 3, "c9ccd4")
    _word(c, "OPEN", 2016, 640, 66, 26, "ff5fa8")


def draw_set(c, st):
    t = float(st.get("t", 0))
    _skyline(c, t)
    _shop(c, st)
    # pavement + curb + road
    _box(c, 0, FLOOR-20, W, 20, 0, "3a3d48")
    _box(c, 0, FLOOR, W, 150, 0, _grad(FLOOR, FLOOR+150, "5a5d6a", "4a4d5a"))
    for x in range(-200, W+200, 200):
        _line(c, [(x, FLOOR), (x+(x-1200)*.12, FLOOR+150)], "434654", 3)
    _box(c, 0, FLOOR+150, W, 24, 0, _grad(FLOOR+150, FLOOR+174, "8a8d98", "5a5d6a"))
    _box(c, 0, FLOOR+174, W, H-FLOOR-174, 0, "2a2c36")
    halo(c, 1205, FLOOR+40, 800, 90, "9fc4ff", .22)                    # window light on the pavement
    LAMP.draw(c, 140, FLOOR+120, 190, 1, {"on": 1})
    HYD.draw(c, 2250, FLOOR+60, PPM, -1, {})
    BIN.draw(c, 2200, FLOOR+20, PPM*.92, 1, {})
    if st.get("rain"):
        rng = random.Random(int(t*12))
        c.set_source_rgba(.75, .82, 1, .35)
        c.set_line_width(2)
        for _ in range(160):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            c.move_to(x, y)
            c.line_to(x-8, y+34)
        c.stroke()
        for k in range(6):
            _oval(c, 300+k*380, FLOOR+90+(k % 2)*30, 110, 9, "9fc4ff33")


draw = place(draw_set)
