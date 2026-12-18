"""PANDA pass (2026-12-19): the valley panda in the background of 8 valley shots. Each function is called by the
shot's painter right after KT.parallax(k) (so the panda stands on the mid plane, behind the cast and behind the
near-plane props drawn by k.fg()). Positions are on the floor polygons (nv_sets.WALK), scaled by depth.
Panda's age: 0 in the training years, .55 at year 1000 (c03_n12, c03_h4), 1 on Ben's second trip (c06)."""
import math

import nv_panda as PD
from nv_kit import H, seg, ease, lerp

BEN1 = H("BEN", 1)                       # reference person height (443 px at scale 1): the panda's size never
VW_S = lambda y: PD.depth_s(y, 1182, BEN1 * .97, 880)   # follows Ben's growth
BM_S = lambda y: PD.depth_s(y, 1150, BEN1 * .95, 930)


def valley_walk(k):
    """c03_n2_01 (wide): the panda ambles across the far lawn toward the bamboo, on all fours."""
    y = 1098
    s = VW_S(y)
    x = 1400 + PD.walk_dx(0, k.u) * s
    PD.panda(k, x, y, s, dict(mode="walk", phase=PD.walk_phase(k.u)), d=1)


def best_day(k):
    """c03_n5_03: the panda sits at the edge of the bamboo, eating; when Ben cheers it lifts its bamboo too."""
    y = 1100
    p = PD.eat(k.t, 1.3)
    r = ease(seg(k.p, .30, .45)) * (1 - ease(seg(k.p, .82, .95)))
    if r > 0:
        p["bite"] *= 1 - r
        p["chew"] = 0.
        p["raise"] = r
        p["emo"] = "happy"
    PD.panda(k, 1560, y, VW_S(y), p, d=-1)


def bamboo_plant(k):
    """c03_n6_02: in the grove behind Ben, the panda eats; it stops chewing to watch the seed go in."""
    y = 1102
    p = PD.eat(k.t, .4)
    w = ease(seg(k.p, .25, .40))
    p["bite"] *= 1 - w
    if w > .5:
        p["chew"] = 0.
    p.update(look=(.8, .5 * w), emo="neutral" if w > .5 else "smug")
    PD.panda(k, 860, y, BM_S(y), p, d=1)


def staff_fight(k):
    """c03_n9b_01: on the next floating island the panda stands on its hind legs and copies Ben's fighting
    stance (lead paw up), bobbing a little — a small funny beat, far right."""
    x, y = 905, 968
    s = PD.size_for(BEN1 * .86)
    b = .5 + .5 * math.sin(k.t * 7)
    p = dict(mode="stand", stance=True, emo="focused", look=(.9, .1), lean=-.03 * b)
    PD.panda(k, x, y - 2 * b, s, p, d=-1)


def hair_grown(k):
    """c03_n12_01: year 1000 — the panda (greyer now) stops eating and stares at Ben's beard, then one slow nod."""
    y = 1100
    p = PD.eat(k.t, .9)
    stop = ease(seg(k.p, .15, .3))
    p["bite"] *= 1 - stop
    if stop > .5:
        p["chew"] = 0.
    nod = math.sin(math.pi * seg(k.p, .55, .80))
    p.update(age=.55, emo="sleepy" if stop < .5 else "neutral", look=(.8, -.2 + .5 * nod), nod=nod)
    PD.panda(k, 1250, y, VW_S(y), p, d=-1)


def gate_points(k):
    """c03_n12_02: same spot, it follows Jun's staff and looks at the gate."""
    y = 1100
    p = PD.eat(k.t, .9)
    p.update(age=.55, bite=p["bite"] * .3, chew=0., emo="neutral", look=(1., -.1))
    PD.panda(k, 1250, y, VW_S(y), p, d=-1)


def gate_farewell(k):
    """c03_h4_01 (night): the old panda sits behind Ben; it raises a paw — a slow wave — then a small nod."""
    y = 1104
    wave = ease(seg(k.p, .25, .38)) * (1 - ease(seg(k.p, .66, .78)))
    nod = math.sin(math.pi * seg(k.p, .80, .95))
    p = dict(mode="sit", age=.55, emo="happy" if wave > .3 else "neutral", wave=wave, nod=nod, look=(.9, .05))
    PD.panda(k, 1220, y, VW_S(y), p, d=-1)


def hana_ignores(k):
    """c06_n3_01: Ben's second trip — the panda is old now (grey muzzle, white brows); it keeps eating like Jun
    keeps sweeping, one glance at Ben, then back to the bamboo."""
    y = 1100
    p = PD.eat(k.t, 2.1, period=2.9)
    g = ease(seg(k.p, .35, .45)) * (1 - ease(seg(k.p, .65, .75)))
    p.update(age=1., emo="sleepy", look=(.9 * g - .3 * (1 - g), .5 - .5 * g))
    if g > .2:
        p["bite"] *= 1 - g
    PD.panda(k, 1400, y, VW_S(y), p, d=-1)
