"""Placement QA (v2, 2026-12-18 owner: "characters walk ON TOP of things that should be behind / in front").
motionqa cfg.CHECKS hook. For every recorded character on a set with nv_sets.WALK zones:
  FEET_OFF_FLOOR — the floor point is not on the set's walkable floor (on a wall, a hedge, the sky, water…);
  ON_PROP        — the floor point is inside a baked prop's box (behind the prop's base line): the prop is in the
                   far/mid layer, the person is drawn over it, so they read as standing on / in front of it.
Skipped: sitting, airborne (_mq_air / cfg.AIR_ACTIONS), cross-fade layers, shots that paint their own full-frame
picture (INSERTS), feet off screen (FEET_OFF_FLOOR) / prop off screen (ON_PROP).
Standalone: python3 placeqa.py out/qa_v2b/rec_v1.pkl  (records from `fk qa --dump`)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FW, FH = 1920, 1080
TOL = 10                                   # px (world) slack around floor polygons
# props the shot REDRAWS over the cast (draw order fixed in the shot): {shot id prefix: {prop labels}}
PLACE_AIR = {"lantern_hop", "rosie_bakes"}  # lantern tops on purpose (stunt); v3 E1: Rosie on a step stool
REDRAWN = {"c02_n1_01": {"fir_tub"}, "c05_n7_02": {"light_stand", "tv_camera"}}


def _inserts():
    p = HERE / "out" / "qa_v2b" / "inserts.json"           # tools_c/inserts.py: share of the frame painted by the shot
    try:
        return {k for k, v in json.loads(p.read_text()).items() if v > .6}
    except OSError:
        return set()


INSERTS = _inserts()


def _in_poly(x, y, poly):
    n, inside = len(poly), False
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def _seg_d(x, y, a, b):
    (ax, ay), (bx, by) = a, b
    vx, vy = bx - ax, by - ay
    t = max(0., min(1., ((x - ax) * vx + (y - ay) * vy) / max(vx * vx + vy * vy, 1e-9)))
    return ((x - ax - t * vx) ** 2 + (y - ay - t * vy) ** 2) ** .5


def on_floor(x, y, polys, tol=TOL):
    for p in polys:
        if _in_poly(x, y, p) or min(_seg_d(x, y, p[i], p[(i + 1) % len(p)]) for i in range(len(p))) <= tol:
            return True
    return False


def _base(stage):
    return stage.split("+")[0].split(":")[0]


def check(by_shot, shot_of, add, T=None, air_actions=None, waive=None):
    import nv_sets as V
    if air_actions is None:
        try:
            import motionqa_cfg as C
            air_actions = set(getattr(C, "AIR_ACTIONS", ()))
        except ImportError:
            air_actions = set()
    air_actions = set(air_actions) | PLACE_AIR
    for sid, recs in by_shot.items():
        shot = shot_of.get(sid)
        if shot is None or sid in INSERTS:
            continue
        zone = V.WALK.get(_base(shot.stage))
        if not zone or shot.action in air_actions:
            continue
        for r in recs:
            if not (shot.start + 2 <= r["frame"] < shot.stop - 2):
                continue
            z = r.get("z", 1.)
            cx = cy = None
            for ch in r["chars"]:
                if ch.get("layer") or ch.get("sit") or ch.get("air") or str(ch.get("key", "")).startswith("CROWD#"):
                    continue                     # baked stand crowd (recorded once when the set picture is built)
                hx, hy, R = ch["head"]
                sx, sy = ch["floor"]
                if not (-.5 * R < hx < FW + .5 * R and -R < hy < FH) or ch["Hs"] < 40:
                    continue
                x, y = ch["w_floor"]
                feet_vis = -40 < sx < FW + 40 and sy < FH + .03 * ch["Hs"]
                if feet_vis and not on_floor(x, y, zone["floor"]):
                    add(sid, "FEET_OFF_FLOOR", ch["key"], r["frame"], 1., f"floor point ({x:.0f},{y:.0f}) off the "
                        f"walkable floor of {_base(shot.stage)}")
                m = .06 * ch["Hw"]
                for lab, x0, x1, top, base in zone["block"]:
                    if any(sid.startswith(k_) and lab in v_ for k_, v_ in REDRAWN.items()):
                        continue
                    if x0 - m < x < x1 + m and top < y < base - 4:
                        # prop on screen? (world → screen through the frame's camera: use the char's own mapping)
                        k = ch["Hs"] / max(ch["Hw"], 1e-6)          # = camera zoom
                        px0, px1 = sx + (x0 - x) * k, sx + (x1 - x) * k
                        py0, py1 = sy + (top - y) * k, sy + (base - y) * k
                        if px1 < 0 or px0 > FW or py1 < 0 or py0 > FH:
                            continue
                        add(sid, "ON_PROP", ch["key"], r["frame"], (base - y) / max(ch["Hw"], 1),
                            f"floor point ({x:.0f},{y:.0f}) is {base - y:.0f}px behind the {lab}'s base (y {base}) "
                            f"but drawn over it")
                        break


if __name__ == "__main__":
    import pickle
    import sys
    from collections import defaultdict
    sys.path[:0] = [str(HERE), str(HERE.parent / "ifn"), str(HERE.parent / "pipeline")]
    import os
    os.chdir(HERE)
    from filmkit import film as F
    F.load(str(HERE))
    import filmkit.core as core
    shots = core.registry().shots
    recs, _ = pickle.load(open(sys.argv[1], "rb"))
    by = defaultdict(list)
    for r in recs:
        by[r["shot"]].append(r)
    for v in by.values():
        v.sort(key=lambda r: r["frame"])
    import motionqa as M
    H = M.Hits()
    check(by, {s.id: s for s in shots}, H.add)
    hits = H.grouped(30 + 12)
    for h in hits:
        print(f"{h['shot']:<12} f{h['frames'][0]}-{h['frames'][1]} {h['check']:<14} {h['who']:<10} x{h['n']:<3} {h['detail']}")
    print(len(hits), "hits")
