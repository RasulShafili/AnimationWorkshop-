"""Check each hybrid shot's sampled arm poses in both screen directions."""
from collections import Counter
from contextlib import contextmanager
import math

import cairo
from PIL import Image, ImageDraw

import bcast_b
from bcast import HEIGHT, I, draw
from bcore import Q, registry, render_frame
from bsh_b import BEATS
from timeline import OUT


@contextmanager
def poses_seen():
    poses = []

    def capture(c, who, x, floor, pose, **options):
        poses.append((who,pose.copy(),options.copy()))
        return draw(c,who,x,floor,pose,**options)

    original = bcast_b.draw
    bcast_b.draw = capture
    try:
        yield poses
    finally:
        bcast_b.draw = original


def mirror(pose):
    p = pose.copy()
    for key in ("motion_yaw","face_yaw","lean","head_x","hx","root_x"):
        if key in p:
            p[key] = -p[key]
    for key in ("reach","ankles"):
        if key in p:
            p[key] = {side:(-p[key][other][0],p[key][other][1])
                      for side,other in (("l","r"),("r","l")) if other in p[key]}
    if "la" in p and "ra" in p:
        p["la"],p["ra"] = tuple(-a for a in p["ra"]),tuple(-a for a in p["la"])
    return p


def check():
    Q.watch(I,heights=HEIGHT)
    totals = Counter()
    directory = OUT/"buildB_facing_review"
    directory.mkdir(exist_ok=True)
    bundle = []
    cases = 0

    def sheet():
        columns,w,h = 8,236,328
        im = Image.new("RGB",(columns*w,math.ceil(len(bundle)/columns)*h),"#20212c")
        labels = ImageDraw.Draw(im)
        for j,(caption,panel) in enumerate(bundle):
            x,y = j%columns*w,j//columns*h
            im.paste(panel,(x,y))
            labels.text((x+4,y+304),caption,fill="white")
        im.save(directory/f"poses_{(cases-len(bundle))//48+1:02}.jpg",quality=91)
        bundle.clear()

    for shot in registry().shots:
        if shot.line["id"] not in BEATS:
            continue
        for phase in (.16,.49,.81):
            frame = shot.start+round((shot.stop-shot.start-1)*phase)
            with poses_seen() as actors:
                render_frame(frame,shot,qa_preview=True)
            for who,pose,options in actors:
                positive = pose if pose.get("motion_yaw",0)>=0 else mirror(pose)
                for direction,view in (("+",positive),("-",mirror(positive))):
                    surface = I.surf(236,300)
                    ctx = cairo.Context(surface)
                    ctx.set_source_rgb(.54,.51,.53)
                    ctx.paint()
                    # Preserve absolute hx in canonical height units.
                    view = dict(view)
                    if "hx" in view:
                        view["hx"] *= 206/(HEIGHT[who]*options["scale"])
                    review_options = dict(options,scale=206/HEIGHT[who])
                    Q.begin(shot.id,wide=True,size=(236,300))
                    draw(ctx,who,118,282,view,**review_options)
                    errors = [code for code,_ in Q.end() if code in {"ELBOW","HANDS_LOW"}]
                    if errors:
                        print(shot.id,who,direction,phase,errors,flush=True)
                    totals.update(errors)
                    bundle.append((f"{shot.id} {who} {direction} {phase:g}",I.to_pil(surface).convert("RGB")))
                    cases += 1
                    if len(bundle)==48:
                        sheet()
    if bundle:
        sheet()
    print(cases,"pose views",dict(totals))
    return totals


if __name__=="__main__":
    raise SystemExit(bool(check()))
