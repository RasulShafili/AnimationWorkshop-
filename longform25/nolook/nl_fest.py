"""No Look: festival, lawn and tower_air. The only module the film imports.

    import nl_fest as F
    F.play(s, crowd=[(0, "look"), (1.2, "shut", dict(at=(0, 5), speed=25))], people=[...])      # inside an action of filmkit (s = Scene)
    F.at("festival:night+mic", "mic") -> dict(x, floor, scale)                                 # place for M.draw / A.pair
    F.camera("festival:night+ots", "wide") -> (cx, cy, zoom)

Look:  python3 nl_fest.py look festival:night+ots [more keys]    -> /tmp/nlf/<key>.jpg"""
import math
import random

import cairo

import sys
from pathlib import Path

import nl_fest_core as Z
import nl_fest_crowd as CR
from nl_fest_core import (CORAL, TURQ, GOLD, CREAM, NAVY, BERRY, LEAF, PLUM, SAND, WOOD, STONE, TAU, W, H, K, S, N, R, SL, I, INK, HillCam, Fest, at, balloon, bake,
                          bulbs, cam, dk, fleet, gc, get, glow, grad, halo, hexmix, label, line, lit, live, lt, oval, picture, pic, poly, rect, resolve, stamp, strings, view)
import nl_fest_air
import nl_fest_lawn
import nl_fest_mic
import nl_fest_ots
import nl_fest_tower
import nl_fest_wide


# ------------------------------------------------------------------ use in the film
def camera(key, name="medium"):
    return SL.camera(resolve(key), name)


def play(s, crowd=None, movers=(), t=None, **kw):
    """paint the whole living picture inside a filmkit action; people added with s.on / s.walk / s.pair before stay on top of the set in depth order.
    movers = [(feet_y, fn(c))]."""
    q, s.q.items = [(y, lambda c, f=f: f()) for y, _, _, f in sorted(s.q.items, key=lambda i: i[:3])], []
    get(s.stage).draw(s.c, s.u if t is None else t, crowd, [*q, *movers], **kw)


def eyes_open(key, crowd, t, solo=()):
    """share of the crowd with open eyes at second t of the shot: must be 0.0 whenever Ben is in the air"""
    sea = get(key).sea()
    return sea.eyes_open(t, crowd or "look", solo) if sea else 0.


if __name__ == "__main__":
    if sys.argv[1:2] == ["look"]:
        import time
        w = 1600
        if "-s" in sys.argv:
            sys.argv.remove("-s"); w = 800
        Path("/tmp/nlf").mkdir(exist_ok=True)
        for k in sys.argv[2:]:
            k, _, st = k.partition("@")
            t0 = time.time(); im = picture(k, .5, crowd=st or None, width=w)
            im.save("/tmp/nlf/%s.jpg" % (k + st).replace(":", "_").replace("+", "_"), quality=88); print(k, st, "%.2f s" % (time.time() - t0))
