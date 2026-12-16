"""Two-storey suburban house, front elevation (seen from the street). Units cm (frame 100/m). Anchor: centre of
the ground line. Text never mirrors (facing only swaps the door side).
state: style 'side_gable' (Ben) | 'front_gable' (Maya), siding / trim / door / roof colours (hex),
       time 'day'|'dusk'|'night' (glass + lit rooms), lit (0..1 lamp light in windows), number (str),
       heavy 0..1 (house pressed down: sinks into the lawn, roof ridge sags, gutters droop, cracked walls,
       porch steps cracked), dial_glow 0..1 (orange G-dial glow seen through the kitchen window, lower right),
       curtains True/False, porch_light 0..1."""
import random
from math import sin, pi
import cairo
from ..core import _save, _box, _grad, _line, _shape, _oval, _word
from ..street._metal import frame
from ..street import porch_steps
from ..home.heavy_fx import crack_star
from ._setkit import halo

meta = dict(name="suburban_house", size_m=(9.4, 8.4), views=("front",),
            contacts={"door": (.0, 0.54), "porch_floor": .54, "kitchen_window": (2.6, 1.6)},
            animatable={"heavy": (0, 1), "lit": (0, 1), "dial_glow": (0, 1), "time": ("day", "dusk", "night")})

BEN = dict(siding="f3e2c0", siding_dk="d9c39c", trim="fffaf0", roof="6b5b73", roof_dk="4e4257", door="3d7a5c",
           shutter="5b7f9e")
MAYA = dict(siding="b9d8d0", siding_dk="93bdb2", trim="fffaf0", roof="8a5a48", roof_dk="6a4234", door="c94f4f",
            shutter="e0a84a")


def _window(c, x, y, w, h, st, P, key, lit, time, glow=0, curtains=True):
    _box(c, x-8, y-8, w+16, h+16, 3, P["trim"], "c9bfae", 1.2)
    if time == "day":
        glass = _grad(y, y+h, "bfe3f2", "e9f6fb", "9fcbe0")
    elif time == "dusk":
        glass = _grad(y, y+h, "f7c68f", "e7a77c", "a7768a")
    else:
        glass = _grad(y, y+h, "1d2547", "2a3460")
    _box(c, x, y, w, h, 1, glass, "8e8a86", 1)
    if lit > 0 and time != "day":
        _box(c, x, y, w, h, 1, _grad(y, y+h, "ffe3a0", "ffc870"))
        if lit < 1:
            _box(c, x, y, w, h, 1, "1d2547%02x" % round(255*(1-lit)))
        halo(c, x+w/2, y+h/2, w*.9, h*.8, "ffd98a", .35*lit)
    if glow > 0:            # the G dial seen through the kitchen window
        gx, gy = x+w*.68, y+h*.42
        halo(c, gx, gy, 46, 46, "ff8a3c", .9*glow)
        _oval(c, gx, gy, 8, 8, "ffb35c", "8a5a22", 1)
        _oval(c, gx, gy, 5, 5, "fff1c0")
    if time == "day":
        _shape(c, [(x+4, y+h*.7), (x+w*.35, y+4), (x+w*.5, y+4), (x+4, y+h*.95)], "ffffff55")
    if curtains:
        cc = "f6efe4" if key != "kid" else "f2b6c6"
        _shape(c, [(x, y), (x+w*.24, y), (x+w*.16, y+h*.55), (x+w*.2, y+h), (x, y+h)], cc+"e6")
        _shape(c, [(x+w, y), (x+w*.76, y), (x+w*.84, y+h*.55), (x+w*.8, y+h), (x+w, y+h)], cc+"e6")
    _line(c, [(x+w/2, y), (x+w/2, y+h)], P["trim"], 2.4)
    _line(c, [(x, y+h/2), (x+w, y+h/2)], P["trim"], 2.4)
    _box(c, x-11, y+h+6, w+22, 6, 1.5, P["trim"], "c9bfae", 1)                    # sill
    for s in (-1, 1):                                                         # shutters
        sx = x-30 if s < 0 else x+w+10
        _box(c, sx, y-4, 20, h+8, 1.5, P["shutter"], "00000044", 1)
        for k in range(1, int(h/9)):
            _line(c, [(sx+3, y-4+k*9), (sx+17, y-4+k*9)], "00000030", 1.2)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    P = dict(MAYA if st.get("style") == "front_gable" else BEN)
    P.update({k: st[k] for k in P if k in st})
    time = st.get("time", "day")
    lit = float(st.get("lit", 0 if time == "day" else .9))
    hv = max(0., min(1., float(st.get("heavy", 0))))
    rng = random.Random(5)
    sinkd = 28*hv
    with frame(c, x, ground_y, px_per_m, facing):
        with _save(c):
            c.rectangle(-700, -1200, 1400, 1200+2)
            c.clip()
            c.translate(0, sinkd)
            W2 = 450
            WALL = 560
            # chimney (behind roof)
            if st.get("style") != "front_gable":
                _box(c, 360, -WALL-236, 64, 200, 2, _grad(0, 1, "b86a54", "a35a46"), "7f3e2e", 1.4)
                for k in range(7):
                    _line(c, [(360, -WALL-236+k*28), (424, -WALL-236+k*28)], "e8c3b066", 1)
                _box(c, 352, -WALL-246, 80, 14, 2, "8f8a84", "5f5a55", 1)
            # roof
            sag = 30*hv
            if st.get("style") == "front_gable":
                ridge = -WALL-300
                roof = [(-W2-40, -WALL+10), (0, ridge+sag), (W2+40, -WALL+10)]
                _shape(c, roof, _grad(ridge, -WALL, P["roof"], P["roof_dk"]), "3c2a24", 2)
                tri = [(-W2+10, -WALL), (0, ridge+30+sag), (W2-10, -WALL)]
                _shape(c, tri, _grad(ridge, -WALL, P["siding"], P["siding_dk"]), "00000033", 1)
                with _save(c):
                    _shape(c, tri, "00000000")
                    c.new_path()
                    c.move_to(*tri[0]); c.line_to(*tri[1]); c.line_to(*tri[2]); c.close_path()
                    c.clip()
                    for yy in range(-WALL-18, int(ridge), -18):
                        _line(c, [(-W2, yy), (W2, yy)], "00000018", 1.4)
                _oval(c, 0, -WALL-140+sag*.5, 46, 46, P["trim"], "c9bfae", 1.5)          # round attic window
                _oval(c, 0, -WALL-140+sag*.5, 36, 36, _grad(-WALL-176, -WALL-104, "bfe3f2", "9fcbe0") if time == "day"
                      else ("ffd98a" if lit > .3 else "2a3460"), "8e8a86", 1)
                _line(c, [(-W2-40, -WALL+10), (0, ridge+sag), (W2+40, -WALL+10)], P["trim"], 6)
            else:
                ridge = -WALL-250
                roof = [(-W2-50, -WALL+12), (-W2+120, ridge), (0, ridge+sag), (W2-120, ridge), (W2+50, -WALL+12)]
                _shape(c, roof, _grad(ridge, -WALL, P["roof"], P["roof_dk"]), "3c2a24", 2)
                for k in range(1, 9):
                    t = k/9
                    yy = ridge+(-WALL+12-ridge)*t
                    xx = (W2-120)+(170)*t
                    _line(c, [(-xx, yy+sag*(1-t)*.6), (0, yy+sag*(1-t)), (xx, yy+sag*(1-t)*.6)], "00000026", 1.4)
                # dormer
                _shape(c, [(-90, -WALL-60), (-90, -WALL-150+sag), (0, -WALL-215+sag), (90, -WALL-150+sag), (90, -WALL-60)],
                       _grad(-WALL-215, -WALL-60, P["siding"], P["siding_dk"]), "00000044", 1.4)
                _shape(c, [(-110, -WALL-146+sag), (0, -WALL-226+sag), (110, -WALL-146+sag), (0, -WALL-206+sag)],
                       P["roof_dk"], "3c2a24", 1.4)
                _window(c, -42, -WALL-150+sag, 84, 80, st, P, "attic", lit*.7, time, curtains=False)
            # walls with lap siding
            _box(c, -W2, -WALL, 2*W2, WALL, 0, _grad(-WALL, 0, P["siding"], P["siding_dk"]), "00000044", 1.4)
            for yy in range(-WALL+18, -40, 18):
                _line(c, [(-W2, yy), (W2, yy)], "00000018", 1.4)
                _line(c, [(-W2, yy+1.6), (W2, yy+1.6)], "ffffff30", 1)
            for s in (-1, 1):
                _box(c, s*W2-(12 if s > 0 else 0), -WALL, 12, WALL, 0, P["trim"], "c9bfae", 1)
            _box(c, -W2-12, -WALL-8, 2*W2+24, 14, 2, P["trim"], "c9bfae", 1)              # fascia / gutter
            g_droop = 22*hv
            _line(c, [(-W2-14, -WALL+8), (-W2/2, -WALL+8+g_droop*.6), (0, -WALL+8+g_droop), (W2/2, -WALL+8+g_droop*.4),
                      (W2+14, -WALL+8)], "b9b4ad", 6)
            _line(c, [(W2+8, -WALL+8), (W2+8, -20)], "b9b4ad", 5)                       # downspout
            _box(c, -W2-10, -50, 2*W2+20, 50, 0, _grad(-50, 0, "bdb8af", "9d978d"), "857f76", 1.2)   # foundation
            # upstairs windows
            for wx, key in ((-320, "kid"), (-60, "bed"), (200, "bed")):
                _window(c, wx, -WALL+44, 120, 136, st, P, key, lit*(.6 if key == "bed" else 1), time)
            # downstairs: big living-room window left, door centre-left, kitchen window right
            _window(c, -380, -312, 200, 160, st, P, "living", lit, time)
            _window(c, 180, -300, 150, 136, st, P, "kitchen", lit, time, glow=float(st.get("dial_glow", 0)))
            # porch: slab, roof on two columns, door
            _box(c, -150, -54, 300, 54, 0, _grad(-54, 0, "d8d4cc", "b4afa6"), "857f76", 1.2)
            _shape(c, [(-170, -310), (170, -310), (150, -345), (-150, -345)], P["roof_dk"], "3c2a24", 1.4)
            _box(c, -170, -312, 340, 12, 1.5, P["trim"], "c9bfae", 1)
            for s in (-1, 1):
                _box(c, s*150-7, -300, 14, 246, 2, _grad(-300, -54, P["trim"], "e6dccb"), "c9bfae", 1)
            _box(c, -60, -276, 120, 222, 2, P["trim"], "c9bfae", 1.2)
            _box(c, -50, -266, 100, 212, 3, _grad(-266, -54, P["door"], P["door"]), "00000055", 1.2)
            for py in (-250, -160):
                _box(c, -40, py, 34, 70, 2, "00000000", "00000040", 1.2)
                _box(c, 6, py, 34, 70, 2, "00000000", "00000040", 1.2)
            _box(c, -26, -256, 52, 24, 3, "bfe3f2" if time == "day" else ("ffd98a" if lit > .3 else "2a3460"), "00000055", 1)
            _oval(c, 34, -160, 4, 4, "e8c86a", "8a6a2a", .8)
            num = st.get("number", "")
            if num:
                with _save(c):
                    c.translate(100, -230)
                    c.scale(facing, 1)
                    _box(c, -18, -12, 36, 22, 2, "2f3340", None)
                    _word(c, num, -13, -8, 26, 14, "f6f2e8")
            pl = float(st.get("porch_light", 1 if time != "day" else 0))
            _box(c, -88, -240, 12, 22, 2, "2f323b", None)
            if pl:
                halo(c, -82, -228, 60, 60, "ffd98a", .6*pl)
                _oval(c, -82, -228, 5, 5, "fff3c8")
            # plants by the porch
            for bx in (-260, 260):
                for k, (dx, r) in enumerate(((-40, 34), (0, 42), (40, 32))):
                    _oval(c, bx+dx, -30-r*.6, r, r*.8, _grad(-30-r*1.4, -30, "86c46a", "4f9a45"), "3f7a3a", 1)
            if hv > 0:
                crack_star(c, -200, -200, 220, hv*.9, seed=3, dark="5e5048", light="ffffff", lw=max(.8, px_per_m*.012))
                crack_star(c, 320, -420, 180, hv*.7, seed=9, dark="5e5048", light="ffffff", lw=max(.8, px_per_m*.012))
        with _save(c):
            c.translate(0, sinkd)
            porch_steps.draw(c, 0, 0, 100, 1, dict(view="front", width_m=1.4, crack=hv, sink=hv*.5))
        if hv > 0:          # lawn pushed up around the sunk foundation
            for s in (-1, 1):
                _shape(c, [(s*470, 2), (s*470, -8*hv), (s*430, -14*hv), (s*380, 2)], "6fae4f", "4f8a3a", 1)
