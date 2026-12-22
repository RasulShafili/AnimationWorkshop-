"""More motion QA checks (2026-12-22), from the errors people found by eye in rankzero. Called by motionqa.analyse.

All work on the rig records of motionqa (no pictures). Codes, severity and what they mean:
  CUT_LEVEL   2  same place across a cut: a person's floor height jumps (a rise that starts again from the ground)
  CUT_SIZE    2  same place across a cut: a person's body size in the world changes
  CUT_SIDE    2  same place across a cut: two people swap left and right
  CUT_GONE    3  a person seen before the cut is missing although the new picture shows that spot (or the other way
                 round); only when the rest of the scene goes on
  CUT_ITEM    2  something held before the cut is not held after it (needs cfg.PROPS / M.prop)
  EXTRA_TWICE 3  the same extra is on screen twice
  BUBBLE_FACE 1  a bubble or its tail lies over the speaker's face
  TAIL_BEHIND 3  the tail ends at the back of a head that looks the other way
  FEET_OFF_FLOOR 1, ON_PROP 1   floor point outside the walk zone / inside a prop's box (needs cfg.WALK)
  SHOES_ON_FRONT 1  a sitter's shoes are painted on the front of the furniture, above the floor (needs cfg.WALK)
  TEXT_OUT    2  text wider than the panel it is written on
  FX_OUT      2  an effect paints outside its circle (needs cfg.EFFECTS)
  FX_FLAT     2  an effect ends in a straight horizontal cut (needs cfg.EFFECTS)
  CROWD_FROZEN 2 a painted crowd does not move for the whole shot (needs cfg.CROWDS)
  EMPTY_EDGE  3  nobody on screen for the first or last half second of a shot that has people

Film config (motionqa_cfg.py), all optional:
  WALK = fn(stage) -> {"floor": [polygons], "block": [(label, x0, x1, top, base)]} in world px (sets_lib.walk)
  REDRAWN = {shot id prefix: {block labels}}   fronts that the shot draws over the cast
  EFFECTS = {"module.fn": {"circle": fn(args) -> (x, y, rx, ry), "base": True}}
  CROWDS = fn(stage) -> names of crowd layers painted into the plate;  LAYERS = {"module.fn": fn(args) -> (name, dx, dy)}
  NEW_TIME = {shot ids where time or place jumps on purpose}: no cut checks between it and the shot before
  WAIVE as for every check.
"""
import math
import re

FW, FH = 1920, 1080
SEV = {"CUT_LEVEL": 2, "CUT_SIZE": 2, "CUT_SIDE": 2, "CUT_GONE": 3, "CUT_ITEM": 2, "EXTRA_TWICE": 3, "BUBBLE_FACE": 1,
       "TAIL_BEHIND": 3, "SHOES_ON_FRONT": 1, "TEXT_OUT": 2, "FX_OUT": 2, "FX_FLAT": 2, "CROWD_FROZEN": 2, "EMPTY_EDGE": 3}
CUT_CODES = {"CUT_LEVEL", "CUT_SIZE", "CUT_SIDE", "CUT_GONE", "CUT_ITEM", "CUT_JUMP", "BUBBLE_FLIP"}
SOFT = re.compile("sofa|couch|bed|armchair")      # seats with a closed front (feet under a table or chair are fine)
TOL = 10                        # px slack around walk zones


def base(stage):
    return stage.split("+")[0].split(":")[0]


# ------------------------------------------------------------------ geometry
def in_poly(x, y, poly):
    inside = False
    for (x0, y0), (x1, y1) in zip(poly, [*poly[1:], poly[0]]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def seg_dist(x, y, a, b):
    (ax, ay), (bx, by) = a, b
    vx, vy = bx - ax, by - ay
    t = max(0., min(1., ((x - ax) * vx + (y - ay) * vy) / max(vx * vx + vy * vy, 1e-9)))
    return math.hypot(x - ax - t * vx, y - ay - t * vy)


def on_floor(x, y, polys):
    return any(in_poly(x, y, p) or min(seg_dist(x, y, a, b) for a, b in zip(p, [*p[1:], p[0]])) <= TOL for p in polys)


def _seen(ch, k=1.):
    """Head well inside the picture and big enough to be noticed."""
    hx, hy, R = ch["head"]
    return k * R < hx < FW - k * R and .6 * R < hy < FH - R and ch["Hs"] >= 100 and not ch["layer"]


def _would_show(ch, cam):
    """Would this person (at the same world spot) be clearly inside the picture of camera (cx, cy, z)?"""
    cx, cy, z = cam
    x, y = (ch["w_head"][0] - cx) * z + FW / 2, (ch["w_head"][1] - cy) * z + FH / 2
    R = ch["head"][2] / max(ch["Hs"], 1) * ch["Hw"] * z
    return 2.5 * R < x < FW - 2.5 * R and 1.2 * R < y < FH - 1.5 * R and ch["Hw"] * z >= 100


# ------------------------------------------------------------------ inside one shot
def _shot(shot, recs, cfg, add, stride, fps):
    walk = getattr(cfg, "WALK", None)
    zone = walk(shot.stage) if walk else None
    redrawn = set().union(*[v for k, v in (getattr(cfg, "REDRAWN", None) or {}).items() if shot.id.startswith(k)] or [set()])
    air = shot.action in set(getattr(cfg, "AIR_ACTIONS", ()) or ())
    for r in recs:
        f, seen = r["frame"], {}
        for ch in r["chars"]:
            if _seen(ch, .3) and "#" in ch["key"] and ch["name"] not in ("CROWD", "X", "EXTRA"):
                first = next(c for c in r["chars"] if c["key"] == ch["name"])
                if _seen(first, .3) and abs(first["head"][0] - ch["head"][0]) > ch["head"][2]:
                    seen[ch["name"]] = ch
            if zone and not (ch["layer"] or ch["sit"] or ch["air"] or air) and ch["Hs"] >= 60:
                sx, sy = ch["floor"]
                hx, hy, R = ch["head"]
                x, y = ch["w_floor"]
                if not (-20 < sx < FW + 20 and sy < FH + .03 * ch["Hs"] and -R < hx < FW + R and hy > -R):
                    continue
                if zone.get("floor") and not on_floor(x, y, zone["floor"]):
                    add(shot.id, "FEET_OFF_FLOOR", ch["key"], f, 1., f"floor point ({x:.0f},{y:.0f}) is off the walk zone "
                                                                    f"of {base(shot.stage)}")
                m = .06 * ch["Hw"]
                for lab, x0, x1, top, low in zone.get("block") or ():
                    if lab not in redrawn and x0 - m < x < x1 + m and top < y < low - 4:
                        add(shot.id, "ON_PROP", ch["key"], f, (low - y) / max(ch["Hw"], 1),
                            f"stands {low - y:.0f}px behind the front of '{lab}' but is drawn over it")
                        break
            if zone and ch["sit"] and not ch.get("back") and not ch["layer"] and ch["Hs"] >= 60 and _seen(ch, 0.):
                for ax, ay in ch["w_ankles"].values():
                    sole = ay + .0385 * ch["Hw"]
                    hit = next((b for b in zone.get("block") or () if b[0] not in redrawn and SOFT.search(b[0]) and b[1] < ax < b[2]
                                and b[3] < sole < b[4] - .03 * ch["Hw"]), None)
                    if hit:
                        add(shot.id, "SHOES_ON_FRONT", ch["key"], f, (hit[4] - sole) / ch["Hw"],
                            f"soles {hit[4] - sole:.0f}px above the floor line of '{hit[0]}'")
                        break
        for name in seen:
            add(shot.id, "EXTRA_TWICE", name, f, 1., f"{name} is on screen twice")
        for b in r["bubbles"][:1]:
            _bubble(shot, r, b, add)
        for text, over, box in r.get("texts", ()):
            add(shot.id, "TEXT_OUT", text[:18], f, over, f"text sticks out {over:.0f}px of its panel at "
                                                        f"({box[0]:.0f},{box[1]:.0f})")
        for e in r.get("fx", ()):
            if e["out"] > .06:
                add(shot.id, "FX_OUT", e["name"], f, e["out"], f"{e['out']:.0%} of the effect is outside its circle")
            if e["flat"]:
                add(shot.id, "FX_FLAT", e["name"], f, e["flat"], f"straight bottom edge, {e['flat']:.0f}px wide")
    _crowd(shot, recs, cfg, add, fps)
    _empty(shot, recs, add, stride, fps)


def _bubble(shot, r, b, add):
    who = shot.line.get("who")
    names = (getattr(_bubble, "names", None) or {}).get(who, who)
    tx, ty = b["tail"]
    near = [c for c in r["chars"] if c["name"] in (who, names)] or \
        [c for c in r["chars"] if math.dist(c["head"][:2], (tx, ty)) < 1.8 * c["head"][2]]
    if not near:
        return
    ch = min(near, key=lambda c: math.dist(c["head"][:2], (tx, ty)))
    hx, hy, R = ch["head"]
    face = max(-1., min(1., ch["face"] or 0.))
    ex, ey = hx + .38 * R * face, hy + .1 * R                          # middle of the drawn face
    if R < 14:
        return
    box = b.get("box")
    if box:
        dx, dy = max(box[0] - ex, 0, ex - box[2]), max(box[1] - ey, 0, ey - box[3])
        if math.hypot(dx, dy) < .45 * R:
            add(shot.id, "BUBBLE_FACE", ch["key"], r["frame"], 1., "the bubble covers the speaker's face")
            return
        sx, sy = min(max(tx, box[0] + 30), box[2] - 30), min(max(ty, box[1]), box[3])   # where the tail leaves the bubble
        d = seg_dist(ex, ey, (sx, sy), (tx, ty)) / R
        if d < .42:
            add(shot.id, "BUBBLE_FACE", ch["key"], r["frame"], 1 - d, f"the tail crosses the face ({d:.2f} R from its middle)")
    if abs(face) > .3 and (tx - hx) * math.copysign(1, face) < -.55 * R and abs(ty - hy) < .9 * R:
        add(shot.id, "TAIL_BEHIND", ch["key"], r["frame"], abs(tx - hx) / R, "the tail ends at the back of the head")


def _crowd(shot, recs, cfg, add, fps):
    names = list((getattr(cfg, "CROWDS", None) or (lambda s: ()))(shot.stage) or ())
    if not names or len(recs) < 3 or recs[-1]["frame"] - recs[0]["frame"] < fps:
        return
    for name in names:
        at = [tuple(round(v, 1) for v in (dx, dy)) for r in recs for n, dx, dy in r.get("layers", ()) if n == name]
        if len(set(at)) < 3:
            add(shot.id, "CROWD_FROZEN", name, recs[0]["frame"], 1., f"painted crowd '{name}' stands still for "
                f"{(recs[-1]['frame'] - recs[0]['frame']) / fps:.1f} s")


def _empty(shot, recs, add, stride, fps):
    full = [any(-.5 * c["head"][2] < c["head"][0] < FW + .5 * c["head"][2] and c["head"][1] < FH and c["Hs"] >= 60
                for c in r["chars"]) for r in recs]
    if len(full) < 6 or sum(full) < .6 * len(full):
        return
    need = fps / 2
    for flags, frame, where in ((full, recs[0]["frame"], "first"), (full[::-1], recs[-1]["frame"], "last")):
        n = next((i for i, v in enumerate(flags) if v), 0)
        if n * stride >= need:
            add(shot.id, "EMPTY_EDGE", where, frame, n * stride, f"nobody on screen in the {where} {n * stride / fps:.1f} s")


# ------------------------------------------------------------------ across a cut
def _cut(a, b, ra, rb, cfg, add):
    """ra / rb = last record before and first record after the cut, same stage."""
    if not ra.get("cam") or not rb.get("cam"):
        return
    air = set(getattr(cfg, "AIR_ACTIONS", ()) or ())
    A = {c["key"]: c for c in ra["chars"] if not c["layer"]}
    B = {c["key"]: c for c in rb["chars"] if not c["layer"]}
    f = rb["frame"]
    both = [k for k in A if k in B and _seen(A[k]) and _seen(B[k])]
    for k in both:
        p, q = A[k], B[k]
        h = max(p["Hw"], q["Hw"])
        ratio = q["Hw"] / max(p["Hw"], 1)
        dy = q["w_floor"][1] - p["w_floor"][1]
        if p["sit"] == q["sit"] and abs(dy) > .4 * h and (p["air"] or q["air"] or a.action in air or b.action in air):
            add(b.id, "CUT_LEVEL", k, f, abs(dy) / h, f"height above the floor jumps {dy:+.0f}px ({abs(dy) / h:.2f} body "
                                                     f"heights) from {a.id}")
        elif abs(dy) < .06 * h and not .8 < ratio < 1.25:              # same depth, other size
            add(b.id, "CUT_SIZE", k, f, abs(math.log(ratio)), f"body size x{ratio:.2f} at the same depth after {a.id}")
    for i, k in enumerate(both):
        for m in both[i + 1:]:
            d0 = A[k]["w_floor"][0] - A[m]["w_floor"][0]
            d1 = B[k]["w_floor"][0] - B[m]["w_floor"][0]
            if d0 * d1 < 0 and min(abs(d0), abs(d1)) > .35 * max(A[k]["Hw"], B[k]["Hw"]):
                add(b.id, "CUT_SIDE", f"{k}/{m}", f, min(abs(d0), abs(d1)), f"swap left and right after {a.id}")
    # Someone standing still in both pictures' view must be in both. Walkers may leave, and in a crowd nobody is missed.
    leads = getattr(cfg, "LEADS", None) or ()
    still = lambda ch: not ch["stance"] and ch["travel"] is None and not ch["air"]
    few = max(sum(_seen(c) for c in ra["chars"]), sum(_seen(c) for c in rb["chars"])) <= 6
    lost = [(k, word) for src, dst, cam, word in ((A, B, rb["cam"], "gone after the cut from"),
                                                  (B, A, ra["cam"], "was not there before the cut in"))
            for k, ch in src.items() if k not in dst and "#" not in k and still(ch) and (ch["name"] in leads or few)
            and _seen(ch, 2.) and _would_show(ch, cam)]
    if both and len(lost) <= 2:                                  # nobody in common, or many changes: another moment
        for k, word in lost:
            add(b.id, "CUT_GONE", k, f, 1., f"{word} {a.id}, the spot is in both pictures")
    held = lambda r, ch: {p["name"] for p in r["props"] if not p.get("static") and not p.get("wear") and ch["hands"] and
                          min(math.dist(p["anchor"], h) for h in ch["hands"].values()) < .14 * ch["Hs"]}
    for k in both:
        gone = held(ra, A[k]) - {p["name"] for p in rb["props"]}
        if gone:
            add(b.id, "CUT_ITEM", k, f, 1., f"held {', '.join(sorted(gone))} in {a.id}, not in this shot")


def run(by_shot, shots, cfg, add, stride=2, fps=30):
    """by_shot: {shot id: records sorted by frame}; add(shot, code, who, frame, value, detail)."""
    _bubble.names = getattr(cfg, "SPEAKERS", None)
    jump = set(getattr(cfg, "NEW_TIME", ()) or ())
    inside = lambda s: [r for r in by_shot.get(s.id, ()) if s.start + 2 <= r["frame"] < s.stop - 2]
    for s in shots:
        recs = inside(s)
        if recs:
            _shot(s, recs, cfg, add, stride, fps)
    for a, b in zip(shots, shots[1:]):
        if a.stage == b.stage and b.id not in jump and a.id in by_shot and b.id in by_shot:
            ra, rb = inside(a), inside(b)
            if ra and rb:
                _cut(a, b, ra[-1], rb[0], cfg, add)
