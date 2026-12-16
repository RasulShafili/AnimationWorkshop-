"""Ben's street (world 2400x1350, floor 1120 = the sidewalk where people stand at full scale).
Left edge: Mr. Park's garage + driveway (his car parked in it). Centre-left: Ben's house (no. 12). Right: Maya's house
(no. 14). Low picket fences along the lawns and between the yards, sidewalk, curb, road, three lamp posts.
state: time 'day'|'dusk'|'night', pull 0..1 (the house's gravity reaches the street: lamp posts bend toward Ben's
       house, Park's car sinks into the driveway, the road cracks, Ben's house looks pressed down),
       car_depth (override, m), car_pop 0..1 (car springs back out), heavy (Ben's house, default = pull),
       dial_glow 0..1 (kitchen window), park_car True/False, tape True/False (police tape + National Gravity Lab van),
       van True/False (default = tape), lights (street lamps on; default: not day), extra (callable(c) drawn last).
Depth scale: house line y 830 = 100 px/m, sidewalk floor y 1120 = 251.7 px/m (depth_ppm(y) gives the scale)."""
import random
from math import sin, pi
from ..core import _save, _box, _grad, _line, _shape, _oval
from ._setkit import W, H, FLOOR, PPM, halo, place
from . import suburban_house as HOUSE
from ..street import lamp_post_bend as LAMP, police_tape as TAPE
from ..vehicles import sinking_car as CAR, science_van as VAN
from ..nature import fence as FENCE, tree as TREE, clouds as CLOUDS, bush as BUSH
from ..home.heavy_fx import crack_star

meta = dict(name="ben_street", size_m=(W/PPM, H/PPM), views=("front set",),
            contacts={"floor_y": FLOOR, "house_line_y": 830, "ben_door": (830, 830), "maya_door": (1860, 830),
                      "ben_x": 830, "maya_x": 1860, "park_car": (255, 880), "tape_y": 1050, "road_y": 1300},
            animatable={"pull": (0, 1), "time": ("day", "dusk", "night"), "tape": (False, True), "car_pop": (0, 1)})

HL = 830                 # house ground line
BEN_X, MAYA_X = 830, 1860
SKY = {"day": ("8fc6ee", "cfe8f7", "eef6f6"), "dusk": ("3d4a8a", "c9799a", "f5b67e"), "night": ("0e1636", "1d2a5c", "33407a")}


def depth_ppm(y):
    return 100+(y-HL)/(FLOOR-HL)*(PPM-100)


def _sky(c, time):
    _box(c, 0, 0, W, HL, 0, _grad(0, HL, *SKY[time]))
    if time == "night":
        rng = random.Random(4)
        for _ in range(110):
            _oval(c, rng.uniform(0, W), rng.uniform(0, 520), 1.6, 1.6, "e8ecff")
        halo(c, 2050, 150, 180, 180, "f4f1dc", .3)
        _oval(c, 2050, 150, 52, 52, "f4f1dc")
    else:
        for x, y, k in ((380, 170, 5.2), (1350, 110, 4.2), (2150, 210, 4.8)):
            CLOUDS.draw(c, x, y, k, 1, {})


def _backdrop(c, time):
    # far roofs + trees behind the houses
    rng = random.Random(2)
    for x in range(-60, W+100, 260):
        h = rng.uniform(80, 150)
        _shape(c, [(x, HL-40), (x+40, HL-40-h), (x+200, HL-40-h), (x+240, HL-40)], "a7a0b4" if time == "day" else "39406a")
    for x in range(-40, W+120, 170):
        TREE.draw(c, x+rng.uniform(-30, 30), HL-20, rng.uniform(58, 75), 1, {"kind": rng.choice(("round", "round", "pine"))})
    _box(c, 0, HL-30, W, 40, 0, "7cb65a")


def _lawn(c):
    _box(c, 0, HL, W, 1040-HL, 0, _grad(HL, 1040, "86c466", "6fb252"))
    for k, x in enumerate(range(-200, W+200, 120)):
        if k % 2:
            _shape(c, [(x, HL), (x+60, HL), (x+60+(x-1200)*.3, 1040), (x+(x-1200)*.3, 1040)], "ffffff12")
    # walks from the porches
    for hx in (BEN_X, MAYA_X):
        _shape(c, [(hx-70, HL+10), (hx+70, HL+10), (hx+100, 1042), (hx-100, 1042)], _grad(HL, 1040, "ddd8cf", "c9c3b8"),
               "aaa49a", 2)
        for y in range(HL+40, 1040, 40):
            t = (y-HL)/(1040-HL)
            _line(c, [(hx-70-30*t, y), (hx+70+30*t, y)], "b0aa9f", 2)
    # Park's garage (partial, left edge) and driveway
    _box(c, -40, HL-330, 340, 330, 0, _grad(HL-330, HL, "e6e0f0", "cbc3d8"), "8f86a0", 2)
    _shape(c, [(-60, HL-320), (140, HL-420), (340, HL-320)], "5d5a6e", "3c3a4a", 2)
    _box(c, 20, HL-250, 250, 250, 4, _grad(HL-250, HL, "f7f5f8", "d9d4e0"), "8f86a0", 2)
    for y in range(HL-225, HL, 40):
        _line(c, [(26, y), (264, y)], "b9b2c6", 3)
    _shape(c, [(0, HL), (330, HL), (520, 1045), (-60, 1045)], _grad(HL, 1045, "cfcac2", "bab4aa"), "9c968c", 2)
    for y in (900, 975):
        t = (y-HL)/(1045-HL)
        _line(c, [(0-60*t, y), (330+190*t, y)], "a8a297", 2)


def _sidewalk(c, pull):
    _box(c, 0, 1040, W, 125, 0, _grad(1040, 1165, "dcd7ce", "cbc5ba"))
    _line(c, [(0, 1041), (W, 1041)], "b2aca0", 3)
    for x in range(-300, W+300, 190):
        _line(c, [(x, 1042), (x+(x-1200)*.1, 1163)], "b2aca0", 3)
    _box(c, 0, 1163, W, 28, 0, _grad(1163, 1191, "eeeae2", "b7b1a6"), "9c968c", 2)          # curb
    _box(c, 0, 1191, W, H-1191, 0, _grad(1191, H, "7f7e88", "6c6b74"))                      # road
    _box(c, 0, 1191, W, 10, 0, "00000030")
    for x in range(-100, W, 330):
        _box(c, x, 1300, 170, 9, 2, "f3e7b8cc")
    _box(c, 1500, 1170, 120, 22, 3, "4a4a52", "33333a", 2)                                   # storm drain
    for k in range(6):
        _line(c, [(1510+k*20, 1174), (1510+k*20, 1188)], "26262c", 3)
    if pull > 0:
        crack_star(c, 1000, 1100, 700, pull, seed=21, squash=.2, dark="6e685f", light="ffffff", lw=3)
        crack_star(c, 700, 1270, 600, pull*.9, seed=22, squash=.2, dark="3e3d45", light="b9b8c0", lw=3)


def _fences(c, s):
    k = depth_ppm(1032)*.7
    for x0, x1 in ((540, BEN_X-110), (BEN_X+110, 1340), (1390, MAYA_X-110), (MAYA_X+110, 2420)):
        L = (x1-x0)/k
        FENCE.draw(c, (x0+x1)/2, 1034, k, 1, {"length": L})
    # divider between the two yards, receding toward the houses
    for i in range(9):
        t = i/8
        y = HL+20+t*(1032-HL-20)
        kk = depth_ppm(y)*.7
        h = 1.0*kk
        _box(c, 1362-.05*kk, y-h, .1*kk, h, 2, _grad(y-h, y, "fffaf0", "e3d9c6"), "b3a58a", 1.5)
    _line(c, [(1362, HL+20-.6*depth_ppm(HL+20)*.7), (1362, 1032-.6*k)], "e9dfcb", 6)


def draw_set(c, st):
    time = st.get("time", "day")
    pull = max(0., min(1., float(st.get("pull", 0))))
    tape = st.get("tape", False)
    _sky(c, time)
    _backdrop(c, time)
    _lawn(c)
    lit = .9 if time != "day" else 0
    HOUSE.draw(c, BEN_X, HL, 100, 1, dict(number="12", time=time, lit=lit, heavy=st.get("heavy", pull),
                                         dial_glow=st.get("dial_glow", 0)))
    HOUSE.draw(c, MAYA_X, HL, 100, 1, dict(style="front_gable", number="14", time=time, lit=lit*.8))
    for bx in (1270, 1450, 2300):
        BUSH.draw(c, bx, HL+30, 90, 1, {})
    if st.get("park_car", True):
        depth = float(st.get("car_depth", .95*pull))
        CAR.draw(c, 255, 880, depth_ppm(880), 1, dict(view="3/4", colour="silver", depth_m=depth, material="concrete",
                                                      pop=float(st.get("car_pop", 0))))
    _sidewalk(c, pull)
    _fences(c, st)
    on = float(st.get("lights", 0 if time == "day" else 1))
    for lx in (60, 1362, 2330):
        LAMP.draw(c, lx, 1052, 190, 1, dict(bend=pull*(.55 if abs(lx-BEN_X) < 700 else .4),
                                            dir=1 if lx < BEN_X else -1, on=on, crack=pull))
    if time != "day":
        c.set_source_rgba(.05, .08, .25, .18 if time == "night" else .08)
        c.rectangle(0, 0, W, H)
        c.fill()
    if tape:
        TAPE.draw(c, 120, 1060, depth_ppm(1060), 1, dict(length_m=1250/depth_ppm(1060), stakes=5, flutter=.3))
    if st.get("van", tape):
        VAN.draw(c, 1840, 1335, 205, -1, dict(lights=1 if time != "day" else .6))
    if callable(st.get("extra")):
        st["extra"](c)


draw = place(draw_set)
