"""Frame-by-frame contact checks, five-frame shot strips, and the timed preview."""
import argparse
from collections import Counter
from itertools import combinations
import math
from pathlib import Path

import cairo

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "out"
current = None


def mark(c, name, point):
    if current is not None:
        current["marks"][name] = c.user_to_device(*point)


def actor(c, name, rig, pose, height):
    if current is None or "collar" not in rig:
        return
    key = (name, sum(k[0] == name for k in current["actors"]))
    head = rig["head"]
    current["actors"][key] = (math.dist(head[:2], rig["collar"])/height,
                              pose.get("head_x", 0), pose.get("hx", 0)/height,
                              bool(pose.get("sit")), head[:2], head[2])
    if pose.get("sit") and "contact_frame" not in pose:
        for side, point in rig["ankles"].items():
            contact((key, side), point, True)


def pack(yaw, bounds, travel_facing):
    if current is None:
        return
    x, _, width, _ = bounds
    offset = x+width/2
    forward = math.sin(yaw)
    if abs(forward) > .05 and offset*forward >= 0:
        current["pack_hits"].append(("PACK_SIDE", (yaw,offset)))
    if travel_facing is not None and forward*travel_facing < .05:
        current["pack_hits"].append(("PACK_TRAVEL", (yaw,travel_facing)))
    current["packs"] += 1


def contact(name, point, planted):
    if current is not None:
        current["contacts"][name] = point, planted


def cycle(name, distance, phase):
    if current is not None:
        current["cycles"][name] = distance, phase


def vehicle(name, x, y, left, right, *, height=85):
    if current is not None:
        current["vehicles"][name] = (x+left,y-height,x+right,y)


def begin(c):
    global current
    current = dict(matrix=c.get_matrix(), marks={}, actors={}, contacts={}, cycles={}, vehicles={}, packs=0, pack_hits=[], projection_hits=[])


def finish():
    global current
    result, current = current, None
    return result


def compare(previous, frame):
    matrix=cairo.Matrix(*frame["matrix"])
    matrix.invert()
    old_matrix=cairo.Matrix(*previous["matrix"])
    old_matrix.invert()
    for name, point in frame["marks"].items():
        if name in previous["marks"]:
            old=old_matrix.transform_point(*previous["marks"][name])
            if math.dist(matrix.transform_point(*point),old) > .10:
                yield "PROP_DRIFT", name
    for name, (point, planted) in frame["contacts"].items():
        if planted and name in previous["contacts"]:
            old, was_planted=previous["contacts"][name]
            if was_planted and math.dist(point,old) > .85:
                yield "FOOT_SLIDE", name
    for name, (distance, phase) in frame["cycles"].items():
        if name in previous["cycles"]:
            old_dist, old_phase=previous["cycles"][name]
            if abs(phase-old_phase) > .001 and abs(distance-old_dist) < .015:
                yield "CYCLE_WITHOUT_TRAVEL", name
    for key, (gap, shift, hx, _, _, _) in frame["actors"].items():
        if key in previous["actors"]:
            old_gap, old_shift, old_hx, *_=previous["actors"][key]
            if abs(gap-old_gap) > .006+abs(shift-old_shift)+abs(hx-old_hx):
                yield "HEAD_BODY_DRIFT", key
    for (name,a),(other,b) in combinations(frame["actors"].items(),2):
        if a[3] or b[3]:
            continue
        (ax,ay),ar=a[4:]
        (bx,by),br=b[4:]
        # Similar-size standing characters need separate shoulder columns.
        if min(ar,br)>.77*max(ar,br) and abs(ay-by)<.43*min(ar,br):
            if abs(ax-bx)<.74*min(ar,br):
                yield "BODY_OVERLAP", (name,other)
    for (name,a),(other,b) in combinations(frame["vehicles"].items(),2):
        if min(a[2],b[2])-max(a[0],b[0])>5 and min(a[3],b[3])-max(a[1],b[1])>12:
            yield "VEHICLE_OVERLAP", (name, other)


def inspect(shot, every_frame):
    import autoqa as Q
    from bcore import FPS, render_frame

    checks, samples, reduced = Counter(), {}, []
    strip = Image.new("RGB", (1600, 180))
    marks = [shot.start+round((shot.stop-shot.start-1)*i/4) for i in range(5)]
    middle = (shot.start + shot.stop) // 2
    previous = None
    packs = 0
    panel = None
    frames = range(shot.start,shot.stop) if every_frame else sorted({middle,*marks})
    for frame in frames:
        Q.begin(shot.id,wide=shot.size=="wide")
        image = render_frame(frame,shot,qa_preview=frame not in marks and frame!=middle,motion=True)
        observation = finish()
        hits = Q.end() + observation["pack_hits"] + observation["projection_hits"]
        packs += observation["packs"]
        if previous is not None and every_frame:
            hits.extend(compare(previous,observation))
        for code, detail in hits:
            checks[code] += 1
            samples.setdefault(code,(frame,detail))
        previous = observation
        if every_frame:
            reduced.append(image.resize((240,135),Image.Resampling.BOX))
        if frame == middle:
            panel = image.resize((520,292),Image.Resampling.LANCZOS)
        for index, mark_frame in enumerate(marks):
            if frame == mark_frame:
                strip.paste(image.resize((320,180),Image.Resampling.LANCZOS),(320*index,0))
    for second, score in Q.static_check(reduced,FPS):
        checks["STATIC"] += 1
        samples.setdefault("STATIC",(second,score))
    return checks,samples,len(frames),panel,strip,packs


def main():
    from bcore import Cast, I, Q, registry, make_sheet

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapters",nargs="*",default=[f"c{i:02}" for i in range(3,9)])
    parser.add_argument("--sample",action="store_true")
    args = parser.parse_args()
    Q.watch(I,heights=Cast.HEIGHT)
    total = Counter()
    for chapter in args.chapters:
        shots = [s for s in registry().shots if s.line["ch"]==chapter]
        strips = Image.new("RGB",(1600,202*len(shots)),"#212129")
        labels = ImageDraw.Draw(strips)
        counts, panels, checked, packs = Counter(), [], 0, 0
        for index, shot in enumerate(shots):
            hits,samples,frames,panel,strip,attached = inspect(shot,not args.sample)
            packs += attached
            panels.append((shot.id,panel))
            strips.paste(strip,(0,index*202))
            labels.text((5,index*202+182),shot.id,fill="white")
            if hits:
                print(shot.id,dict(hits),samples,flush=True)
            counts.update(hits)
            checked += frames
        make_sheet(chapter,panels)
        strips.save(OUTPUT/f"motion_{chapter}.jpg",quality=92)
        total.update(counts)
        print(chapter,len(shots),"shots",checked,"frames",packs,"pack draws",dict(counts),flush=True)
    print("TOTAL",dict(total),flush=True)
    raise SystemExit(bool(total))


if __name__=="__main__":
    import sys
    sys.modules["motionqa"]=sys.modules[__name__]
    main()
