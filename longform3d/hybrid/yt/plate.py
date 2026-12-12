"""Render Blender plates and write exact per-frame projection metadata."""
import argparse
import json
import math
import os
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import lib3d as L
import ysets3d as sets

W, H, FPS = 1920, 1080, 30
# Camera, aim, focal length. The aim is also the DOF focus point.
VIEWS = {
    "crane": ((-12,-19,33),(0,2,17.7),29),
    "baby": ((-1.9,-1.45,21.39),(-1.53,.36,21.15),35),
    "tilt": ((-7.6,-12,26.5),(0,1.2,13.1),29),
    "lanes": ((13,-21,7.6),(0,-2,.5),31),
    "trap": ((2.13,-3.2,21.29),(.45,.51,20.70),31),
    "pool": ((4.6,-5.5,8.5),(0,1.25,.55),31),
    "button": ((-.22,-1.03,21.30),(-.94,.30,20.90),34),
    "countdown": ((-3.1,-7.3,25),(0,4.04,23),35),
    "dad": ((-2.68,-2.23,21.54),(-1.53,.35,21.24),34),
    "two_shot": ((-.60,-5.6,21.55),(.02,.35,20.91),34),
    "shock": ((-1.20,-1.82,21.36),(-1.53,.35,21.15),35),
    "mia_smile": ((2.40,-1.68,21.28),(.34,.4,21.04),35),
    "counter": ((2.25,-7.7,23.65),(0,4.04,23),35),
    "match": ((-.84,-.04,1.155),(-.82,.916,1.115),35),
    "ots": ((-.69,-2.42,1.69),(.15,.68,.96),31),
    "typing": ((2.16,-1.37,1.38),(.04,.20,.80),32),
    "credits": ((1.68,2.32,1.67),(-.08,-.24,1.02),28),
    "phone": ((.65,-.02,1.13),(.72,.33,.775),35),
    "listen": ((-.92,-2.32,1.53),(.16,.40,.93),33),
    "promise": ((1.78,1.42,1.45),(0,-.15,1.03),33),
    "email": ((1.02,.05,1.21),(.82,.914,1.12),35),
    "fired": ((1.59,-.92,1.23),(0,-.10,1.03),34),
    "collapse": ((2.09,-1.47,1.25),(.04,.02,.78),30),
}
ANCHORS = {
    "DAD": (-1.53,.36,20),
    "MIA": (.34,.40,20.008),
    "SAM": (0,-.16,0),
}
ADULT = 1.75
HEIGHTS = {"DAD": ADULT, "MIA": 1.35, "SAM": ADULT}
STILLS = {"c01": ("crane","trap","pool","lanes"), "c02": ("ots","typing","credits","collapse")}


def camera_pose(camera, shot, frame):
    action = shot["action"]
    position, aim, _ = VIEWS[action]
    offset = Vector(position)-Vector(aim)
    duration = (shot["stop"]-shot["start"])/FPS
    u = (frame-shot["start"])/FPS
    # Arc and dolly in world space. Limit orbit on inserts to hold tiny props.
    angle = math.radians(shot["drift"]*(5 if offset.length<1.6 else 9))*u/duration
    rotation = math.cos(angle), math.sin(angle)
    x,y = offset.x, offset.y
    offset.x,offset.y = x*rotation[0]-y*rotation[1],x*rotation[1]+y*rotation[0]
    offset *= math.exp(-.027*u)
    target = Vector(aim)
    if action=="crane":
        offset.z -= 6.1*u/duration
        target.z += 1.6*u/duration
    if action=="tilt":
        target.z -= 6.0*u/duration
    if action=="match":
        offset *= 1+u*.22
        target.x += .22*u/duration
    camera.location = target+offset
    camera.rotation_euler = (-offset).to_track_quat("-Z","Y").to_euler()
    camera.data.dof.focus_distance = offset.length


def runner_anchors(t):
    for row in range(3):
        for j in range(3 if row<2 else 2):
            for member in range(2):
                speed = 29 if row==2 else 62+row*9
                origin = (55,477,1600)[j] if row<2 else (35,1660)[j]
                x = origin+49*member+speed*t
                yield f"runner/{row}/{j}/{member}", ((x%2440)/68-17.9,-11+5*row-.35*member,.025), (1.75 if member==0 else 1.35)


def projection(scene, cam, point, height):
    point = Vector(point)
    def uv(location):
        p = world_to_camera_view(scene,cam,location)
        return p.x*W,(1-p.y)*H,p.z
    x,y,depth = uv(point)
    _, top, _ = uv(point+Vector((0,0,height)))
    # Thin lens circle of confusion in image pixels, with a finite minimum depth.
    focal = cam.data.lens / 1000
    focus = cam.data.dof.focus_distance
    blur = abs((depth-focus)/max(.10,depth))*focal*focal/(cam.data.dof.aperture_fstop*max(.01,focus-focal))*W/.036
    floor = [uv(point+Vector((a,b,.005)))[:2] for a,b in ((-.25,0),(.25,0),(0,-.16),(0,.16))]
    return [x,y,(y-top)/height,depth,min(24,blur),floor]


def write_frame(scene, target):
    if target.exists() and target.stat().st_size:
        return
    temp = target.with_name("pending_"+target.name)
    scene.render.filepath = str(temp)
    bpy.ops.render.render(write_still=True)
    temp.replace(target)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("chapter",choices=STILLS)
    p.add_argument("mode",choices=("still","preview","final","project"))
    p.add_argument("--stride",type=int,default=10)
    p.add_argument("--percent",type=int,default=50)
    p.add_argument("--action")
    args=p.parse_args(sys.argv[sys.argv.index("--")+1:])
    shots=json.loads((HERE/"shots.json").read_text())
    shots=[s for s in shots if s["chapter"]==args.chapter and (not args.action or args.action==s["action"])]
    root=(HERE.parents[2]/"longform25"/"youtuber"/"out_h"/"stills"
          if args.mode=="still" else HERE/"out"/args.mode)
    root.mkdir(parents=True,exist_ok=True)
    L.fresh()
    scene=bpy.context.scene
    L.setup(res=(W,H),samples=24 if args.mode=="final" else 2)
    scene.render.fps=FPS
    scene.render.resolution_percentage=100 if args.mode=="final" else args.percent
    scene.render.threads_mode="FIXED"
    scene.render.threads=int(os.getenv("HYBRID_THREADS","6"))
    scene.view_settings.view_transform="Standard"
    scene.view_settings.look="None"
    scene.render.image_settings.quality=94
    scene.render.use_file_extension=False
    scene.render.use_placeholder=False
    scene.eevee.use_gtao=True
    if hasattr(scene.eevee,"use_fast_gi"):
        scene.eevee.use_fast_gi=True
    update, foreground = getattr(sets,"maze" if args.chapter=="c01" else "edit")()
    camera_data=bpy.data.cameras.new("Hybrid camera")
    camera=bpy.data.objects.new("Hybrid camera",camera_data)
    bpy.context.collection.objects.link(camera)
    scene.camera=camera
    camera.data.clip_end=250
    camera.data.dof.use_dof=True
    camera.data.dof.aperture_fstop=2.8
    meshes=[o for o in scene.objects if o.type in {"MESH","FONT","CURVE"}]

    result={}
    only=os.getenv("ONLY_FRAMES")
    for shot in shots:
        action=shot["action"]
        start,stop=shot["start"],shot.get("preview_stop",shot["stop"])
        camera.data.lens=VIEWS[action][2]
        points=set(round(start+(stop-start-1)*i/4) for i in range(5))
        points.add((shot["start"]+shot["stop"])//2)
        if args.mode=="still":
            samples={(shot["start"]+shot["stop"])//2} if action in STILLS[args.chapter] else set()
        elif args.mode=="preview":
            samples=points|set(range(start,stop,args.stride))
        elif args.mode=="final":
            samples=set(range(start,shot["stop"]))
        else:
            samples=set()
        if only:
            first,last=map(int,only.split("-"))
            samples={f for f in samples if first<=f+1<=last}
        for frame in range(start,stop):
            camera_pose(camera,shot,frame)
            bpy.context.view_layer.update()
            anchors={k: projection(scene,camera,point,HEIGHTS[k]) for k,point in ANCHORS.items()
                     if (k=="SAM")== (args.chapter=="c02")}
            if args.chapter=="c01":
                anchors["button"]=projection(scene,camera,(-.94,.32,20.943),ADULT)[:2]
            if args.chapter=="c02":
                anchors["SAM_seat"]=projection(scene,camera,(0,-.16,.465),ADULT)[:2]
            elif action in {"crane","tilt","lanes"}:
                for name, point, height in runner_anchors(frame/FPS):
                    anchors[name]=projection(scene,camera,point,height)
            result[frame]=anchors
            if frame not in samples:
                continue
            u=min(frame,shot["stop"]-1)-start
            update(action,u/FPS,frame/FPS)
            scene.render.image_settings.file_format="JPEG"
            scene.render.image_settings.color_mode="RGB"
            image=root/(f"{args.chapter}_{action}.jpg" if args.mode=="still" else f"{frame:05}.jpg")
            write_frame(scene,image)
            # Optional hold-in-front objects, in a separate transparent render.
            fg=foreground.get(action)
            if fg and args.mode!="still":
                visible={o:o.hide_render for o in meshes}
                for o in meshes:
                    o.hide_render = visible[o] or o not in fg
                scene.render.film_transparent=True
                scene.render.image_settings.file_format="PNG"
                scene.render.image_settings.color_mode="RGBA"
                write_frame(scene,root/f"{frame:05}_fg.png")
                scene.render.film_transparent=False
                for o,state in visible.items():
                    o.hide_render=state
    (root/f"{args.chapter}{'_'+args.action if args.action else ''}.json").write_text(json.dumps(result,separators=(",",":")))


if __name__=="__main__":
    main()
