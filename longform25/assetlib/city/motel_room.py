"""Cheap roadside motel room at night (world 2400x1350, floor 1120). Two beds (home/bed.py, headboards left) with a
nightstand + soft table lamp between, seascape prints, small window at the right with half-open blinds and the pink
"MOTEL" neon outside (its light spills on the wall and carpet), AC unit, dresser with a TV, suitcases.
state: neon 0..1 (flicker: pass 1 or 0.35..1), lamp 0..1, tv (dict for city/tv_news.draw, or False = off),
       suitcases 0..4, quilt colour is the approved bed's. Bed contacts: BED1_X, BED2_X (bed centres), floor FLOOR."""
import random
from math import sin
from ..core import _save, _box, _grad, _line, _shape, _oval, _word
from ._setkit import W, H, FLOOR, PPM, halo, place
from ..home import bed as BED, nightstand as NIGHT
from ..street.airport_hall import draw_suitcase
from . import tv_news

meta = dict(name="motel_room", size_m=(W/PPM, H/PPM), views=("side set",),
            contacts={"floor_y": FLOOR, "bed1_x": 470, "bed2_x": 1180, "window": (1820, 620), "tv": (2120, 915),
                      "mattress_m": .53},
            animatable={"neon": (0, 1), "lamp": (0, 1), "suitcases": (0, 4)})

BED1_X, BED2_X = 470, 1180
NEON = "ff5fa8"


def _wallpaper(c):
    _box(c, 0, 0, W, FLOOR, 0, _grad(0, FLOOR, "6f8f8a", "5f7d79"))
    for x in range(0, W, 120):
        _box(c, x, 0, 60, FLOOR, 0, "ffffff0c")
    rng = random.Random(1)
    for y in range(80, FLOOR-200, 160):
        for x in range(60 if (y//160) % 2 else 120, W, 120):
            _shape(c, [(x, y-14), (x+9, y), (x, y+14), (x-9, y)], "e9dcb422")
    _box(c, 0, 0, W, 50, 0, _grad(0, 50, "e9e2d2", "cfc6b2"))                     # ceiling + crown
    _box(c, 0, 50, W, 16, 0, "f4eee0", "bdb4a0", 2)
    _box(c, 0, FLOOR-560, W, 18, 2, "d8cdb3", "a99f88", 2)                          # chair rail
    _box(c, 0, FLOOR-542, W, 542, 0, _grad(FLOOR-542, FLOOR, "8a6f5a", "735a48"))   # wood wainscot
    for x in range(0, W, 150):
        _line(c, [(x, FLOOR-540), (x, FLOOR-30)], "5e4838", 3)
    _box(c, 0, FLOOR-34, W, 34, 0, _grad(FLOOR-34, FLOOR, "5e4838", "4a3829"))       # skirting


def _carpet(c):
    _box(c, 0, FLOOR, W, H-FLOOR, 0, _grad(FLOOR, H, "7a3f45", "5e2f36"))
    for y in range(FLOOR+30, H, 60):
        for x in range(-40+(y % 120), W, 120):
            _shape(c, [(x, y-12), (x+30, y), (x, y+12), (x-30, y)], "e8b86a26")
    _box(c, 0, FLOOR, W, 12, 0, "00000040")


def _print(c, x, y, w, h):
    _box(c, x-10, y-10, w+20, h+20, 4, _grad(y, y+h, "c9a56a", "8f6e3e"), "6e5230", 3)
    _box(c, x, y, w, h*.55, 0, _grad(y, y+h*.55, "f6c79a", "f2e2b8"))
    _box(c, x, y+h*.55, w, h*.45, 0, _grad(y+h*.55, y+h, "5f9cc0", "2f6c96"))
    _oval(c, x+w*.7, y+h*.42, h*.12, h*.12, "ffe7a0")
    for k in range(3):
        _line(c, [(x+w*.1+k*w*.25, y+h*(.66+k*.08)), (x+w*.3+k*w*.25, y+h*(.66+k*.08))], "ffffff88", 3)
    _shape(c, [(x+w*.15, y+h*.55), (x+w*.22, y+h*.3), (x+w*.25, y+h*.55)], "fffaf0")         # sail


def _window(c, neon):
    x, y, w, h = 1700, 470, 280, 300
    _box(c, x-18, y-18, w+36, h+36, 4, "e9e2d2", "a99f88", 3)
    _box(c, x, y, w, h, 0, _grad(y, y+h, "131a3a", "26244e"))
    # outside: parking lot lights + the neon sign
    _box(c, x, y+h-60, w, 60, 0, "1b1b2a")
    halo(c, x+w*.5, y+h*.55, 170, 120, NEON, .55*neon)
    with _save(c):
        c.rectangle(x, y, w, h)
        c.clip()
        _box(c, x+28, y+120, 230, 84, 10, "2a1830", "4a2850", 3)
        for k, ch in enumerate("MOTEL"):
            _word(c, ch, x+44+k*42, y+140, 30, 44, NEON if neon > .5 else "7a3a5a")
            if neon > .5:
                halo(c, x+59+k*42, y+162, 30, 30, NEON, .5*neon)
        _word(c, "VACANCY", x+66, y+214, 150, 20, "6ae0d0" if neon > .2 else "2a5a5a")
    # blinds (top half closed)
    for k in range(9):
        yy = y+k*11
        _box(c, x, yy, w, 9, 1, _grad(yy, yy+9, "f2ecdc", "d2c9b2"), "a99f88", 1)
    _line(c, [(x+w-20, y), (x+w-20, y+h*.8)], "d2c9b2", 2)
    _box(c, x-28, y+h+18, w+56, 16, 3, "e9e2d2", "a99f88", 2)          # sill
    # light spill on wall + carpet
    if neon > 0:
        _shape(c, [(x, y+h+34), (x+w, y+h+34), (x+w+180, FLOOR), (x-160, FLOOR)], NEON+"%02x" % round(28*neon))
        _shape(c, [(x-160, FLOOR), (x+w+180, FLOOR), (x+w+340, H), (x-300, H)], NEON+"%02x" % round(34*neon))
        halo(c, x+w/2, y+h/2, 420, 360, NEON, .16*neon)


def _ac(c):
    x, y = 1690, FLOOR-330
    _box(c, x, y, 300, 190, 10, _grad(y, y+190, "e7e1d3", "c9c1ae"), "958c78", 3)
    for k in range(9):
        _line(c, [(x+20, y+20+k*12), (x+190, y+20+k*12)], "a99f88", 3)
    _box(c, x+210, y+24, 70, 60, 6, "d8d1c0", "958c78", 2)
    for k in range(3):
        _oval(c, x+228+k*17, y+54, 6, 6, "8f877a")


def _dresser(c, tv):
    x, w, h = 2010, 330, 400
    _box(c, x, FLOOR-h, w, h, 6, _grad(FLOOR-h, FLOOR, "9a6b45", "7a5234"), "5a3a22", 3)
    for k in range(3):
        y = FLOOR-h+20+k*122
        _box(c, x+18, y, w-36, 108, 5, _grad(y, y+108, "a87650", "8a5e3c"), "5a3a22", 2)
        _box(c, x+w/2-36, y+46, 72, 14, 6, "d9c07a", "8a6a2a", 1.5)
    _box(c, x-10, FLOOR-h-14, w+20, 16, 3, "b5835a", "5a3a22", 2)
    st = dict(tv) if isinstance(tv, dict) else {"on": False}
    st.setdefault("glow", .7)
    tv_news.draw(c, x+w/2, FLOOR-h-14, PPM*.62, 1, st)
    # ice bucket + key fob
    _box(c, x+20, FLOOR-h-74, 50, 60, 8, _grad(FLOOR-h-74, FLOOR-h-14, "d9dde3", "9ea4ae"), "5d636e", 2)
    _box(c, x+w-80, FLOOR-h-30, 40, 16, 4, "e0a34a", "8a5e22", 1.5)


def _lamp(c, x, base, on):
    if on:
        halo(c, x, base-140, 380, 300, "ffd98a", .35*on)
    _shape(c, [(x-18, base), (x+18, base), (x+10, base-70), (x-10, base-70)], _grad(base-70, base, "d9b26a", "a8823e"), "7a5a22", 2)
    _line(c, [(x, base-70), (x, base-110)], "8a6a2a", 5)
    shade = [(x-60, base-110), (x+60, base-110), (x+40, base-190), (x-40, base-190)]
    _shape(c, shade, _grad(base-190, base-110, "fff3d0" if on else "e9dfc6", "f5d79a" if on else "cfc3a6"), "b39a6a", 2)


def _details(c, neon):
    # smoke detector, wall sconces over the beds, mirror over the dresser, room-rules card, coat hooks
    _oval(c, 900, 74, 34, 12, "f4f1ea", "bdb4a0", 2)
    _oval(c, 900, 74, 5, 4, "d05a5a")
    for bx in (BED1_X, BED2_X):
        _box(c, bx-260, 520, 26, 60, 6, "c9a56a", "8a6a2a", 2)
        halo(c, bx-247, 540, 70, 60, "ffd98a", .3)
        _shape(c, [(bx-275, 520), (bx-219, 520), (bx-228, 480), (bx-266, 480)], "f6e7c4", "b39a6a", 2)
    _box(c, 2050, 180, 250, 330, 10, _grad(180, 510, "c9a56a", "8f6e3e"), "6e5230", 3)
    _box(c, 2066, 196, 218, 298, 6, _grad(196, 494, "a9c3c9", "6f8f9a"))
    _shape(c, [(2080, 480), (2150, 210), (2190, 210), (2120, 480)], "ffffff22")
    if neon > 0:
        halo(c, 2120, 300, 90, 120, NEON, .35*neon)
    _box(c, 1480, 380, 120, 160, 4, "f6f1e4", "a99f88", 2)
    _word(c, "ROOM 9", 1498, 396, 84, 18, "6e3a30")
    for k in range(5):
        _line(c, [(1498, 432+k*18), (1580-(k % 3)*14, 432+k*18)], "a99f88", 3)


def draw_set(c, st):
    neon = float(st.get("neon", 1))
    lamp = float(st.get("lamp", .8))
    _wallpaper(c)
    _carpet(c)
    _details(c, neon)
    _print(c, BED1_X-200, 300, 300, 190)
    _print(c, BED2_X-200, 300, 300, 190)
    _window(c, neon)
    _ac(c)
    for bx in (BED1_X, BED2_X):
        BED.draw(c, bx, FLOOR, PPM, 1, {"size": "double"})
    nx = (BED1_X+BED2_X)/2+20
    NIGHT.draw(c, nx, FLOOR, PPM, 1, {"clock": True, "minutes": 23*60+48})
    _lamp(c, nx+50, FLOOR-.56*PPM, lamp)
    _dresser(c, st.get("tv", {"headline": "THE HEAVIEST HOUSE ON EARTH", "viewers": "4,000,000 WATCHING"}))
    for k in range(int(st.get("suitcases", 0))):
        draw_suitcase(c, 1500+k*120, FLOOR+40+(k % 2)*16, PPM*(.9+.04*(k % 2)), 1 if k % 2 else -1)
    c.set_source_rgba(.06, .05, .2, .12)
    c.rectangle(0, 0, W, H)
    c.fill()


draw = place(draw_set)
