"""Frame-by-frame contact checks, five-frame shot strips, and the timed preview."""
import argparse
from collections import Counter
from itertools import combinations
import math
from multiprocessing import get_context
from pathlib import Path
import subprocess

import cairo

from PIL import Image

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "out/v2"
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
    current = dict(matrix=c.get_matrix(), marks={}, actors={}, contacts={}, cycles={}, vehicles={})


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


def inspect(shot):
    import autoqa as Q
    from ycore import FPS, render_frame

    checks, samples, reduced = Counter(), {}, []
    strip=Image.new("RGB",(1920,216))
    marks=[shot.start+round((shot.stop-shot.start-1)*i/4) for i in range(5)]
    previous=None
    for frame in range(shot.start,shot.stop):
        Q.begin(shot.id,wide=shot.size=="wide")
        image=render_frame(frame,shot,qa_preview=frame not in marks,motion=True)
        observation=finish()
        hits=Q.end()
        if previous is not None:
            hits.extend(compare(previous,observation))
        for code, detail in hits:
            checks[code]+=1
            samples.setdefault(code,(frame,detail))
        previous=observation
        reduced.append(image.resize((240,135),Image.Resampling.BOX))
        for index, mark_frame in enumerate(marks):
            if frame==mark_frame:
                strip.paste(image.resize((384,216),Image.Resampling.LANCZOS),(384*index,0))
    for second, score in Q.static_check(reduced,FPS):
        checks["STATIC"]+=1
        samples.setdefault("STATIC",(second,score))
    strip.save(destination/f"{shot.id}.jpg",quality=95)
    return shot.id,checks,samples,len(reduced)


def render_batch(bounds):
    from ycore import render_frame
    for frame in range(*bounds):
        render_frame(frame).save(OUTPUT/"preview_frames"/f"{frame:05d}.jpg",
                                 quality=91,subsampling=0)


def main():
    from ycore import Cast, I, Q, registry
    from timeline import FPS

    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapters",nargs="*")
    parser.add_argument("--workers",type=int,default=6)
    parser.add_argument("--preview",action="store_true")
    parser.add_argument("--strip-dir",type=Path)
    args=parser.parse_args()
    if args.preview:
        (OUTPUT/"preview_frames").mkdir(parents=True,exist_ok=True)
        frames=60*FPS
        with get_context("fork").Pool(args.workers) as pool:
            pool.map(render_batch,[(i,min(i+30,frames)) for i in range(0,frames,30)])
        audio=ROOT/"out/audio.wav"
        temp=OUTPUT/"preview_0_60.partial.mp4"
        subprocess.run(["ffmpeg","-v","error","-y","-framerate",str(FPS),"-i",
                        str(OUTPUT/"preview_frames/%05d.jpg"),"-i",str(audio),
                        "-t","60","-c:v","libx264","-preset","fast","-crf","18",
                        "-pix_fmt","yuv420p","-c:a","aac","-b:a","256k",
                        "-movflags","+faststart",str(temp)],check=True)
        temp.replace(OUTPUT/"preview_0_60.mp4")
        return
    strip_dir=args.strip_dir or OUTPUT/"strips"
    strip_dir.mkdir(parents=True,exist_ok=True)
    global destination
    destination=strip_dir
    Q.watch(I,heights=Cast.HEIGHT)
    shots=[s for s in registry().shots if not args.chapters or s.line["ch"] in args.chapters]
    total=Counter()
    checked=0
    with get_context("fork").Pool(args.workers) as pool:
        for shot, hits, examples, frames in pool.imap(inspect,shots):
            if hits:
                print(shot,dict(hits),examples,flush=True)
            total.update(hits)
            checked+=frames
    print(len(shots),"shots",checked,"frames",dict(total),flush=True)
    raise SystemExit(bool(total))


if __name__=="__main__":
    import sys
    sys.modules["motionqa"]=sys.modules[__name__]
    main()
