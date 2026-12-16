"""Basement set (world 2400x1350, floor 1120): stone walls, concrete floor, wooden stairs coming down from a
ceiling opening at the left, one bare bulb on a cord, old boxes under the stairs, the gravity machine on the right.
state: fold 0..1 (stairs buckle and fold flat), bulb 0..1 (light), swing (bulb angle, degrees), top_light 0..1
       (door open upstairs), machine (dict for basement_machine.draw, or False), machine_x (default 1620),
       cracks 0..1 (floor/wall cracks), dust 0..1.
Stair geometry for actors: stair_point(t) -> (x, y) along the tread line, t 0 = top step, 1 = floor."""
import random
from math import sin, cos, pi, radians, atan2
from ..core import _save, _box, _grad, _line, _shape, _oval
from ..city._setkit import W, H, FLOOR, PPM, halo, place
from ..home.heavy_fx import crack_star
from . import basement_machine as MACH

meta = dict(name="basement_room", size_m=(W/PPM, H/PPM), views=("side set",),
            contacts={"floor_y": FLOOR, "ceiling_y": 200, "stairs_top": (70, 200), "stairs_bottom": (790, FLOOR),
                      "bulb": (640, 420), "machine_x": 1620},
            animatable={"fold": (0, 1), "bulb": (0, 1), "swing": "degrees", "top_light": (0, 1), "cracks": (0, 1)})

CEIL = 200
N_STEPS = 15
SX0, SY0, SX1, SY1 = 70, CEIL, 790, FLOOR       # stair nosing line, top -> bottom


def _sag(t, fold):
    """Downward + forward displacement of the stairs at t (0 top .. 1 bottom)."""
    return fold*190*sin(pi*min(1, t*1.15))**1.4, fold*40*sin(pi*t)


def stair_point(t, fold=0.):
    dy, dx = _sag(t, fold)
    return SX0+(SX1-SX0)*t+dx, SY0+(SY1-SY0)*t+dy


def _stones(c, x0, y0, x1, y1, seed):
    rng = random.Random(seed)
    _box(c, x0, y0, x1-x0, y1-y0, 0, _grad(y0, y1, "6d6670", "5a5560"))
    y = y0
    row = 0
    while y < y1:
        h = rng.uniform(95, 130)
        x = x0-rng.uniform(0, 120)
        while x < x1:
            w = rng.uniform(150, 260)
            tone = rng.choice((("b7aea0", "9c9283", "857b6d"), ("aaa294", "8f877a", "7a7266"),
                               ("c2b8a6", "a59b8a", "8c8273"), ("a7a3a0", "8c8885", "77736f")))
            _box(c, x+7, y+7, w-14, h-14, 26, _grad(y, y+h, *tone), "625b58", 3)
            _shape(c, [(x+20, y+14), (x+w-30, y+14), (x+w-50, y+30), (x+30, y+30)], "ffffff30")
            if rng.random() < .25:
                _line(c, [(x+w*.3, y+h*.3), (x+w*.45, y+h*.55), (x+w*.4, y+h*.8)], "5e57544d", 3)
            x += w
        y += h
        row += 1


def _stairs(c, fold, seed=2):
    rng = random.Random(seed)
    run, rise = (SX1-SX0)/N_STEPS, (SY1-SY0)/N_STEPS
    # wall shadow under the stairs
    _shape(c, [(SX0, SY0)]+[stair_point(t/20, fold) for t in range(21)]+[(SX1, FLOOR), (SX0-70, FLOOR)], "00000038")

    def P(t, dx=0, dy=0):
        x, y = stair_point(t, fold)
        return x+dx, y+dy
    # far stringer peeks above the treads
    far = [P(t/20, 26, -34) for t in range(21)]
    _line(c, far, "5e3b20", 40)
    _line(c, far, "8e5d34", 32)
    # treads + risers (sawtooth), each step tilts a little when the stairs fold
    for i in range(N_STEPS):
        t0, t1 = i/N_STEPS, (i+1)/N_STEPS
        x0, y0 = P(t0)
        x1, y1 = P(t1)
        rot = fold*rng.uniform(-.3, .45)*sin(pi*t0)
        with _save(c):
            c.translate(x1, y0)
            c.rotate(rot)
            dx, dy = x1-x0, y1-y0
            _box(c, -dx-18, -4, dx+24, dy+4, 2, _grad(-4, dy, "8a5d36", "6e4728"), "5e3b20", 2)      # riser
            _box(c, -dx-24, -20, dx+34, 24, 5, _grad(-20, 4, "eab97c", "c08549"), "7a4d2a", 3)    # tread
            _line(c, [(-dx-18, -14), (6, -14)], "fbe0b088", 3)
            if fold > .5 and i % 4 == 1:
                _line(c, [(-dx*.6, -18), (-dx*.4, 0), (-dx*.2, -10)], "5a341c", 3)
    # near stringer: a board under the sawtooth
    top = [P(t/20, 6, 18) for t in range(21)]
    bot = [P(t/20, -60, 120) for t in range(21)]
    _shape(c, top+bot[::-1], _grad(SY0, SY1, "b47a46", "9a643a"), "5e3b20", 4)
    _line(c, [P(t/20, 2, 30) for t in range(21)], "e6b07a88", 6)
    for t in (.2, .45, .7, .95):
        x, y = P(t, -24, 70)
        _oval(c, x, y, 7, 7, "8f949e", "4a4e58", 1.5)
    # handrail on posts
    rail = [P(t/20, 10, -330+60*fold*sin(pi*t/20)) for t in range(21)]
    for t in (.12, .4, .68, .96):
        px, py = P(t, 10, 0)
        rx, ry = rail[round(t*20)]
        _line(c, [(px, py-20), (rx, ry)], "6e4426", 18)
        _line(c, [(px, py-20), (rx, ry)], "b47a46", 11)
    _line(c, rail, "5e3b20", 24)
    _line(c, rail, "c58a52", 15)
    _line(c, [(x, y-4) for x, y in rail], "f0c08888", 4)
    if fold > .3:      # splinters around the bend
        mx, my = P(.5)
        for k in range(7):
            a = rng.uniform(-pi, 0)
            L = rng.uniform(30, 80)*fold
            _line(c, [(mx, my+40), (mx+cos(a)*L, my+40+sin(a)*L)], "e3b276", 5)


def _boxes(c):
    for x, y, w, h, tilt, lab in ((230, FLOOR, 260, 190, -.02, "XMAS"), (470, FLOOR, 200, 150, .03, ""),
                                  (300, FLOOR-190, 190, 140, .04, "BEN TOYS")):
        with _save(c):
            c.translate(x+w/2, y)
            c.rotate(tilt)
            _box(c, -w/2, -h, w, h, 5, _grad(-h, 0, "e2b47a", "c48d52"), "8a5c32", 3)
            _box(c, -w/2, -h, w, 26, 4, "d39f62", "8a5c32", 2)
            _box(c, -14, -h, 28, h*.45, 2, "f3e3b0aa")
            if lab:
                from ..props._hand import hand_text
                hand_text(c, lab, -w*.32, -h*.3, h*.16, "3a2f2a", width=4, seed=len(lab))
    # paint cans
    for x, col in ((700, "6fa8dc"), (745, "e06666")):
        _box(c, x-24, FLOOR-70, 48, 70, 5, _grad(FLOOR-70, FLOOR, "d9dde3", "9ea4ae"), "5d636e", 2)
        _box(c, x-24, FLOOR-50, 48, 30, 0, col)
        _oval(c, x, FLOOR-70, 24, 5, "c9ced6", "5d636e", 1.5)


def draw_set(c, st):
    fold = max(0., min(1., float(st.get("fold", 0))))
    bulb = float(st.get("bulb", 1))
    cracks = float(st.get("cracks", 0))
    # back wall stones
    _stones(c, 0, CEIL, W, FLOOR, 7)
    # ceiling: floorboards of the house above, joists end-on, one long beam in front
    _box(c, 0, 0, W, CEIL, 0, _grad(0, CEIL, "2e2420", "3c2f28"))
    _box(c, 0, 0, W, 64, 0, _grad(0, 64, "c9975f", "a7743f"))
    for x in range(-60, W, 190):
        _line(c, [(x, 4), (x, 60)], "8a5d3488", 3)
    _line(c, [(0, 62), (W, 62)], "5e3f26", 4)
    for x in range(-20, W, 240):
        _box(c, x, 62, 86, CEIL-62, 0, _grad(62, CEIL, "9e7146", "6f4b2c"), "4e3420", 3)
        _line(c, [(x+12, 70), (x+12, CEIL-10)], "c9975f88", 4)
    _box(c, 0, CEIL-46, W, 52, 4, _grad(CEIL-46, CEIL+6, "c08d58", "94653b", "6e4b2c"), "4e3420", 3)
    _line(c, [(0, CEIL-38), (W, CEIL-38)], "e9b98288", 4)
    for x in range(120, W, 600):
        _box(c, x, CEIL-46, 14, 52, 2, "8f949e", "4a4e58", 1.5)
    _box(c, 0, CEIL+6, W, 30, 0, _grad(CEIL+6, CEIL+36, "00000055", "00000000"))
    # stair opening with light from upstairs
    tl = float(st.get("top_light", .6))
    _box(c, 0, 0, 260, CEIL+10, 0, _grad(0, CEIL, "1d1820", "2c2530"))
    if tl > 0:
        halo(c, 150, CEIL-40, 260, 200, "ffe9b8", .55*tl)
        _shape(c, [(20, CEIL), (240, CEIL), (520, FLOOR*.7), (60, FLOOR*.7)], "fff2d0%02x" % round(40*tl))
    _box(c, 0, CEIL-12, 280, 24, 3, _grad(CEIL-12, CEIL+12, "a77a4e", "6e4c2f"), "4e3420", 3)
    # floor
    _box(c, 0, FLOOR, W, H-FLOOR, 0, _grad(FLOOR, H, "a39d94", "8c867e", "7b756e"))
    _box(c, 0, FLOOR, W, 10, 0, "00000033")
    for x in range(-200, W+200, 300):
        _line(c, [(x, FLOOR+4), (x-(x-1200)*.25, H)], "7b756e", 3)
    _line(c, [(0, FLOOR+90), (W, FLOOR+90)], "7b756e88", 3)
    _oval(c, 1100, FLOOR+150, 70, 18, "5f5a55", "4a4642", 3)        # drain
    for k in range(-3, 4):
        _line(c, [(1100+k*16, FLOOR+138), (1100+k*16, FLOOR+162)], "3a3734", 3)
    if cracks > 0:
        crack_star(c, 1150, FLOOR+70, 520, cracks, seed=4, squash=.18, dark="4a4642", light="d8d2c8", lw=3)
        crack_star(c, 420, 620, 300, cracks*.8, seed=8, squash=1, dark="3e3837", light="d8d2c8", lw=3)
    # under-stairs junk, then the stairs
    _boxes(c)
    with _save(c):
        c.rectangle(0, 0, W, FLOOR+8)
        c.clip()
        _stairs(c, fold)
    # the machine
    m = st.get("machine", {})
    if m is not False:
        mst = dict(pipe_top=(FLOOR-CEIL)/PPM)
        mst.update(m or {})
        MACH.draw(c, st.get("machine_x", 1620), FLOOR, PPM, 1, mst)
    # the bulb
    sw = radians(float(st.get("swing", 0)))
    ax, ay = 640, CEIL
    L = 220
    bx, by = ax+sin(sw)*L, ay+cos(sw)*L
    if bulb > 0:
        halo(c, bx, by+20, 900, 650, "ffd98a", .32*bulb)
        halo(c, bx, by+20, 160, 160, "fff3c8", .8*bulb)
    _line(c, [(ax, ay), (bx, by)], "2a2522", 4)
    with _save(c):
        c.translate(bx, by)
        c.rotate(-sw)
        _box(c, -12, 0, 24, 26, 3, _grad(0, 26, "c9ccd4", "6e727e"), "3c3f4d", 2)
        _oval(c, 0, 46, 24, 28, "fffbe6" if bulb > .3 else "d9d4c8", "b8ae90", 2)
        if bulb > .3:
            _line(c, [(-6, 40), (0, 30), (6, 40)], "ff9f3a", 3)
    # pull chain
    _line(c, [(bx+10, by+24), (bx+14, by+150)], "b8a77a", 2)
    _oval(c, bx+14, by+154, 5, 5, "b8a77a")
    # dust motes in the light
    if st.get("dust", .5) and bulb > 0:
        rng = random.Random(3)
        for k in range(26):
            _oval(c, bx+rng.uniform(-300, 300), by+rng.uniform(-60, 500), 2.5, 2.5, "fff4d0%02x" % round(140*bulb))


draw = place(draw_set)
