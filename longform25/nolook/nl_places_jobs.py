"""Pictures of the review sheets (nl_places_review.py)."""
import nl_places as P
import sys
sys.path[:0] = [str(P.HERE.parent / "pipeline"), str(P.HERE)]          # filmkit
import cast                                                        # noqa: E402,F401  the film's own people (dinner lady...)


def jobs(n, m, F):
    if n == "garden":
        k, d, u, a, q = "garden:night", "garden:day", "garden:dusk", "garden:night+above", "garden:night+top"
        c, near = P.circle(1.1)
        return [(d, F, dict(movers=[m(d, "hero"), (1025, lambda c: P.M.draw(c, "sofa", "ROSIE", t=.5, **P.swing_sit(.5, .1)))], extra=dict(ang=.1))),
                (k, F, dict(movers=[m(k, "hover", "lift_off"), m(k, "other", "eyes_shut", "OMAR")])),
                (u, "two", dict(on=("poster",), movers=[m(u, "frame"), (1025, lambda c: P.M.draw(c, "sofa", "ROSIE", t=.5, **P.swing_sit(1.2, tod="dusk")))])),
                (a, F, dict(movers=[(700 if near else 600, lambda x: P.A.pair(x, "fly_carry", c["x"], c["floor"], .5, c["d"], c["scale"], who=("LBEN", "LROSIE")))])),
                (q, F, dict(movers=[(2000, lambda x: P.A.pair(x, "fly_hands", 1290, 640, .5, 1, 215 / P.C.PPM, who=("BEN", "ROSIE")))])),
                (u, "poster", dict(on=("poster",))), (d + "+above", F, {})]
    if n == "alder":
        k, d = "alder:night", "alder:day"
        return [(k, F, dict(movers=[m(k, "ridge", "hammer", "X61:elder:m"), m(k, "hero")])),
                (k, "fall", dict(movers=[m(k, "sink_window", "hover", sort=1100)])), (k, "hedge", dict(movers=[m(k, "hedge_sit", "sit_floor")])),
                (d, F, dict(movers=[m(d, "hero"), m(d, "right", who="ROSIE")])), (k, "ridge", dict(movers=[m(k, "ridge_l", "idle", "X61:elder:m")]))]
    if n == "alder_room":
        d = "alder_room:day"
        return [(d, F, dict(movers=[m(d, "bed", "sofa", "X61:elder:m", sort=1000), m(d, "hero", "idle", "COP", d=-1)])), (d, "bed", {}), ("alder_room:night", F, {})]
    if n == "hall":
        k, g, r, a = "hall:day", "hall:day+mic", "hall:day+rows", "hall:day+air"
        return [(r, F, dict(movers=[m(r, "max", "sofa", "X45:teen:m")], extra=dict(eyes="shut", covered=1))),
                (k, F, dict(movers=[m(k, "mic", "talk", "ROSIE")])), (g, "full", dict(movers=[m(g, "hero", "talk", "ROSIE"), m(g, "stool", "sofa", "OMAR")])),
                (a, F, dict(movers=[m(a, "fly", "glide", travel=False)], extra=dict(wind=(1200, 1)))),
                (r, "crowd", dict(extra=dict(eyes=[(0, "open"), (.9, "laugh")]))), (r, "max", dict(extra=dict(eyes="one"))), (r, F, dict(extra=dict(eyes="flap")))]
    if n == "class2":
        k, b = "class2:day", "class2:day+desk"
        return [(k, F, dict(movers=[m(k, "on_desk", "arms_wide", "LBEN") if "arms_wide" in P.M.MOVES else m(k, "on_desk", "cheer", "LBEN"), m(k, "teacher", "idle", "TEACHER", d=1)])),
                (b, F, dict(movers=[m(b, "on_desk", "idle", "LBEN")])), (k, F, dict(extra=dict(eyes="laugh")))]
    if n == "bus":
        k = "bus:day"
        return [(k, F, dict(movers=[m(k, "rosie", "sofa", "ROSIE"), m(k, "boy1", "sofa", "X9:teen:m"), m(k, "boy2", "sofa", "X12:teen:m"), m(k, "ben", "sofa", "BEN")])),
                (k, "rosie", dict(movers=[m(k, "rosie", "sofa", "ROSIE")])), ("bus:dusk", F, {})]
    if n == "max_room":
        k, d = "max_room:night", "max_room:day"
        return [(k, F, dict(movers=[m(k, "desk", "sofa", "X45:teen:m")], extra=dict(on=[0, .2, .4, .6, 9, 9]))), (d, F, dict(movers=[m(d, "hero", "idle", "X45:teen:m")], extra=dict(on=0))),
                (k, "screens", dict(extra=dict(on=0)))]
    if n == "school_roof":
        a, d, b = "school_roof:dawn", "school_roof:day", "school_roof:day+below"
        return [(a, F, dict(movers=[m(a, "edge_sit", "sofa")])), (d, F, dict(movers=[m(d, "hero")])),
                (b, F, dict(movers=[m(b, "edge")] + [m(b, "crowd%d" % (i + 1), "idle", "X%d:teen:%s" % (7 + 5 * i, "mf"[i % 2]), d=1 if i in (0, 1, 2, 5) else -1) for i in range(6)] + [m(b, "omar", "talk", "OMAR")])),
                ("school_roof:dusk", F, {}), (a, "edge", dict(movers=[m(a, "edge")]))]
    if n == "corridor":
        k, f, h = "corridor:day", "cafeteria:day", "hatch:day"
        return [(k, F, dict(movers=[m(k, "center"), m(k, "mid_left", who="ROSIE")], extra=dict(clock=(10, 10)))), (f, F, dict(movers=[m(f, "aisle"), m(f, "t1_far2", "sofa", "OMAR")])),
                (h, F, dict(movers=[m(h, "lady", "cheer", "DINNER"), m(h, "hero")], extra=dict(splat=0)))]
    if n == "rosie_room":
        k, e = "rosie_room:night", "rosie_room:dusk"
        return [(k, F, dict(movers=[m(k, "bed", "sofa", "ROSIE"), m(k, "door", d=-1)], extra=dict(box=1.))), (e, F, dict(movers=[m(e, "hero", who="ROSIE")])), (k, "window", {})]
    if n == "ben_room":
        k, e, p = "ben_room:night", "ben_room:dusk", "ben_room:night+pillow"
        return [(k, F, dict(movers=[m(k, "bed", "sofa"), m(k, "door", who="ROSIE")])), (e, F, dict(movers=[m(e, "hero")])), (p, F, {}), ("ben_room:dusk+pillow", F, dict(extra=dict(mask=False)))]
    raise KeyError(n)
