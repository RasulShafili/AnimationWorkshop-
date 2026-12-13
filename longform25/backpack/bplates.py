"""Authored 720p Blender plates for the second Backpack unit."""
from pathlib import Path
import sys
import os

ROOT = Path(__file__).resolve().parent
LIB = ROOT.parents[1] / "longform3d" / "hybrid" / "lib"
OUT = ROOT / "out3d" / "buildB"
sys.path.insert(0, str(LIB))
from hybrid import camera_pose, shot

PLATES = {}


def plate(name, room, eye, aim, *, end=None, frames=1, variant="normal",
          night=False, focus=None, fx=None, **options):
    frames = min(frames, 24)
    last_eye, last_aim = end or ((eye[0]+.001,*eye[1:]), aim)
    PLATES[name] = dict(set=room, variant=variant, tod="night" if night else "day",
                        camera_keys=[(1,eye,aim),(max(2,frames),last_eye,last_aim)],
                        frames=frames, lens=30, focus=focus or aim, fx=fx, **options)


plate("hook","bridge",(-14,-16,10),(2,2.7,4),
      end=((-12.3,-14.3,9.3),(2.5,2.8,4.15)),frames=60,variant="hanging")
plate("bumper","bridge",(-3.6,-5.9,7.3),(3.25,.1,6.22),variant="hanging")
plate("rear_window","bridge",(2.57,-4.64,7.48),(3.32,-1.93,7.68),variant="hanging",aperture=5.6)
plate("approach","bridge",(-7.3,-2.85,6),(1,-.5,5.14),variant="hanging")
plate("bed","bedroom",(1.12,-3.96,4.39),(-.43,.50,3.79),
      end=((.45,-3.71,4.36),(-.54,.53,3.79)),frames=60)
plate("bed_side","bedroom",(-.91,-2.42,4.23),(-1.21,.14,3.87))
plate("sleep_side","garage",(-3.73,-2.03,1.39),(-6.12,.17,.57),night=True)
plate("family","bedroom",(.68,-3.19,4.35),(.27,-.27,3.83))
plate("strap","bedroom",(.78,-2.15,4.09),(.09,-.61,3.94))
plate("bath","bathroom",(6.7,-3.45,1.64),(5.72,.15,.82),
      end=((6.44,-3.14,1.55),(5.72,.15,.83)),frames=48,scale_value=10)
for value in (10,20,30):
    plate(f"dial{value}","bathroom",(5.55,-1.15,.79),(5.72,-.47,.10),scale_value=value,scale_max=60)
plate("dial0","bathroom",(5.55,-1.15,.79),(5.72,-.47,.10),scale_value=96,scale_readout=False)
plate("floor","bedroom",(1.12,-3.8,4.45),(0,.34,3.68),night=True,fx="clock")
plate("fall","kitchen",(-1.54,-2.48,.66),(0,.69,2.49),
      end=((-1.68,-2.85,.66),(0,.71,1.39)),frames=48,night=True,variant="broken")
plate("broken_table","kitchen",(.4,-3.35,1.42),(.18,.63,.91),night=True,variant="broken")
plate("dad","kitchen",(.45,-2.36,1.50),(1.19,-.20,1.03),night=True,variant="broken")
plate("garage","garage",(-4.4,-3.68,1.51),(-5.89,.27,.70),
      end=((-4.73,-3.31,1.42),(-5.92,.26,.68)),frames=72,night=True)
plate("mat","garage",(-5.9,-2.25,1.28),(-6.06,.26,.61),night=True)
plate("phone","garage",(-4.65,-2.01,1.40),(-5.96,.20,.64),night=True)
plate("candle","garage",(-5.15,-.97,.46),(-5.50,-.40,.12),night=True)
plate("wall","garage",(-6.42,-2.56,1.55),(-4.82,1.42,1.14),night=True)
plate("whisper","kitchen",(-.89,-3.68,1.48),(1.05,.38,1.06),night=True)
plate("ride","bridge",(-7.2,-12,7.9),(.7,.5,5.32),
      end=((-6.85,-11.8,7.8),(1.14,.55,5.34)),frames=24,fx="drive")
plate("tire","bridge",(6.38,-2.2,5.23),(6.05,-.22,4.87),fx="tire")
plate("breach","bridge",(11.4,13.5,8.6),(3.1,3.24,5.17),
      end=((11.3,11.85,8.22),(3.41,3.35,5.12)),frames=48,variant="hanging",fx="breach")
plate("bank","bridge",(-17.6,-28.1,15.2),(-26.65,-5.9,4.5),
      end=((-18.6,-26.5,14.80),(-26.03,-5.9,4.5)),frames=48,variant="hanging")
plate("aerial","bridge",(-10,12.4,18),(1,2.4,3.61),
      end=((-7.84,13.0,17.0),(1.1,2.4,3.75)),frames=48,variant="hanging")
plate("pilasters","bridge",(-8.3,-11.1,8.9),(-1.0,-.45,4.75),
      end=((-5.4,-10.1,8.34),(.65,-.4,4.86)),frames=96,variant="hanging")
plate("friends","bridge",(-5.6,-4.44,5.9),(-1.69,-1.70,5.25),variant="hanging")
plate("level","bridge",(10,-9.6,8.4),(3.61,1.30,5.40),
      end=((8.45,-9.7,8.26),(3.59,1.34,5.4)),frames=48,variant="hanging",fx="level")
plate("rescue","bridge",(7.61,-7.25,7.31),(3.25,-.02,5.52),variant="hanging",tilt=1)
plate("swing","bridge",(7.61,-7.25,7.05),(3.78,-.15,5.20),variant="hanging",tilt=1)
plate("aftermath","bridge",(5.88,-5.86,6.91),(3.53,-.68,4.79),variant="hanging",tilt=1,fx="empty")
plate("drop","bridge",(12.0,14.1,9.1),(3.92,6.15,3.75),
      end=((11.45,13.37,9.4),(4.07,6.0,2.95)),frames=48,variant="hanging",tilt=1,fx="drop")
plate("splash","bridge",(13.6,17.2,10.1),(3.86,6.55,3.66),
      end=((12.92,16.75,10.67),(4,6.75,3.72)),frames=54,variant="fallen",fx="splash")
plate("water_quiet","bridge",(-10.1,12.5,17.6),(1,2.4,3.61),variant="fallen",fx="quiet")
plate("new_table","kitchen",(1.12,-3.76,1.56),(.02,.57,.92),
      end=((.67,-3.44,1.48),(.02,.57,.92)),frames=60,fx="new_table")
plate("monday","bathroom",(6.7,-3.45,1.64),(5.72,.15,.82),
      end=((6.44,-3.14,1.55),(5.72,.15,.83)),frames=48,scale_value=96,scale_readout=False)


plate("store","store",(1.16,-3.92,1.59),(.07,.48,.95))
plate("office","office",(.33,-3.71,1.61),(.16,.38,.95))
plate("lunch","lunch",(1.17,-3.87,1.60),(.29,.60,.96))
plate("school","school",(2.23,-5.9,2.31),(.25,.52,1.30))


def montage(room, variant, tod):
    import lib3d as L
    import sets3d as S
    from set_tools import box, label
    from sets_home import shell, lights, window

    L.world(L.hexc("dde6ec"),.50)
    if room == "school":
        box("sidewalk",(40,20,.14),(0,0,-.07),"ac9d8f")
        box("school brick",(12,.4,5),(0,4,2.50),"af8070")
        box("school steps",(3,1,.14),(0,3.30,.07),"bcb8a7")
        box("school entrance",(2.6,.16,2.38),(0,3.72,1.32),"5b7877")
        label("PINEWOOD SCHOOL",(0,3.74,3.22),.29,"fff0ce")
        for x in (-4.8,-2.75,2.75,4.8):
            box("school window frame",(1.35,.13,1.38),(x,3.74,2.05),"e6d1b0")
            box("school window",(1.19,.10,1.22),(x,3.66,2.05),"92b7c0")
        for x in (-4.95,-2.96,2.96,4.95):
            S.plant(x,2.77,0,.69)
        lights(0,0,False,(0,0))
    else:
        floor = "b5997c" if room == "office" else "a98d78"
        shell(0,0,"c6b4a4" if room == "office" else "b1bfb1",floor)
        lights(0,0,False,(0,.3))
        window(-1.2,1.90,False)
        if room == "store":
            for x in (-1.90,.36,1.96):
                S.shelf(x,2.18,w=1.23,h=1.72,d=.43,rows=4,seed=int(10+x*2))
            box("market sign",(2,.045,.37),(.54,2.56,2.26),"708878")
            label("PINEWOOD MARKET",(.54,2.51,2.26),.16,"fff1d5")
        elif room == "office":
            S.shelf(1.88,2.27,w=1.12,h=1.63,rows=4)
            S.counter(1.1,1.23,1.72)
            L.chair((1.14,1.64,0),0)
            box("principal desk sign",(.57,.10,.13),(.73,1.01,.86),"776354")
            label("PRINCIPAL",(.73,.947,.86),.07,"fff0d7")
            S.plant(-2.04,1.77,0,.66)
        else:
            S.long_table(0,1.08,w=2.72,trays=False)
            S.long_table(2.7,2.3,w=2.2,trays=True)
            S.counter(-1.81,2.18,1.38)
            label("SCHOOL LUNCH",(1.23,2.56,2.14),.15,"5c7162")
    return dict(hero=(0,0,0),adult=(.9,0,0))


def bridge_marks(scene):
    from mathutils import Vector
    bus = scene.objects["School bus pivot"].matrix_world
    marks = dict(bumper_seat=bus @ Vector((-6.16,0,.905)),
                 bumper_seat_left=bus @ Vector((-6.16,.77,.905)),
                 bumper_seat_right=bus @ Vector((-6.16,-.77,.905)),
                 bumper_hook=bus @ Vector((-6.14,-.97,.816)),
                 tire_hub=bus @ Vector((4.28,-1.18,.51)))
    for name, point in {
        "rear_head":(-6.09,0,2.36),
        "rear_star":(-6.09,-.22,2.28),
        "rear_lower_left":(-6.09,-.36,2.02),
        "rear_lower_right":(-6.09,.36,2.02),
        "rear_upper_right":(-6.09,.36,2.67),
        "rear_upper_left":(-6.09,-.36,2.67),
    }.items():
        marks[name] = bus @ Vector(point)
    for i,x in enumerate((-5.38,-4.41,-3.44,-2.47,-1.50,-.53,.44,1.41,2.38,3.34)):
        for side in (-1,1):
            marks[f"rider_{i}_{side}"] = bus @ Vector((x,side*1.315,2.58))
    return marks


def animation(kind):
    from math import cos, radians, sin
    from mathutils import Matrix, Vector

    def apply(scene, u):
        heading = radians(84)
        root = scene.objects.get("School bus pivot")
        if kind in {"drive","tire"}:
            root.location.x = .70+1.15*(u if kind=="drive" else 1)
        elif kind in {"breach","level","drop","empty"}:
            position = root.matrix_world.translation.copy()
            if kind == "empty":
                root.hide_render = True
                for child in root.children:
                    child.hide_render = True
                return
            if kind == "level":
                tilt = 19-18*(u*u*(3-2*u))
                pitch = radians(tilt)
                z = 4.35+.51*(1-cos(pitch))-2.82*sin(pitch)
                # Preserve the deck-lip contact as the rear settles down.
                lip = .83+.012*max(0,17-tilt)
                underside = (4.35-z+lip*sin(pitch))/cos(pitch)
                y = 3.71-sin(radians(84))*(lip*cos(pitch)+underside*sin(pitch))+cos(radians(84))*1.23
                position = Vector((3.72,y,z))
                pad = next(obj for obj in root.children if obj.name.startswith("underside crossmember"))
                pad.location.x, pad.location.z = lip+.125, underside+.08
            elif kind == "breach":
                t = u*u*(3-2*u)
                heading = radians(19+65*t)
                pitch = radians(19*t**3)
                z = 4.35+.51*(1-cos(pitch))-2.82*sin(pitch)
                final_pitch = radians(19)
                final_z = 4.35+.51*(1-cos(final_pitch))-2.82*sin(final_pitch)
                underside = (4.35-final_z+.83*sin(final_pitch))/cos(final_pitch)
                final_y = 3.71-sin(radians(84))*(.83*cos(final_pitch)+underside*sin(final_pitch))+cos(radians(84))*1.23
                # Swing the body through the opening while keeping the tail
                # clear of the opposite rail. Center its cross-section at
                # the height where the lip and rail can make contact.
                y = max(-3.61+6.04*cos(pitch)*sin(heading)+1.26*cos(heading),
                        -.10+(final_y+.10)*t)
                corners = []
                for a,b in ((-6.04,-1.26),(6.03,-1.26),(6.03,1.26),(-6.04,1.26)):
                    along = a*cos(pitch)+1.05*sin(pitch)
                    corners.append((along*cos(heading)-b*sin(heading), y+along*sin(heading)+b*cos(heading)))
                section = []
                for (ax,ay),(bx,by) in zip(corners,corners[1:]+corners[:1]):
                    if (ay-3.65)*(by-3.65)<0:
                        section.append(ax+(bx-ax)*(3.65-ay)/(by-ay))
                center = sum(section)/len(section) if section else max(x for x,_ in corners)
                x = (3.77-center)*(1-t**6)+3.72*t**6
                position = Vector((x,y,z))
                for obj in scene.objects:
                    if obj.name.startswith(("bent torn railing","torn rail tip")):
                        obj.hide_render = u < .37
                from set_tools import box
                for height in (.48,.98):
                    name = f"tearaway rail {height}"
                    bar = scene.objects.get(name)
                    if bar is None:
                        bar = box(name,(4.1,.093,.092),(3.77,3.65,4.35+height),"82908a")
                    q = max(0,(u-.25)/.75)
                    bar.location = (3.77+.62*q,3.65+3.05*q,4.35+height+1.34*q-3.50*q*q)
                    bar.rotation_euler = (q*.45,q*.45,q*.59)
                    bar.hide_render = u>.92
            else:
                pitch = radians(1+68*u)
                position = Vector((3.72+.33*u,2.81+4.39*u,4.30-6.22*u*u))
            root.matrix_world = Matrix.Translation(position) @ Matrix.Rotation(heading,4,'Z') @ Matrix.Rotation(pitch,4,'Y')
        elif kind == "quiet":
            for obj in (*root.children, *scene.objects):
                if obj.parent == root or obj.name.startswith(("splash crown","splash plume","spray droplet","crest spray")):
                    obj.hide_render = True
        elif kind == "splash":
            for obj in scene.objects:
                if obj.name.startswith(("splash crown","splash plume","spray droplet","crest spray","foam ring")):
                    if "initial_z" not in obj:
                        obj["initial_z"],obj["initial_scale"] = obj.location.z,tuple(obj.scale)
                    amount = .23 + .77*(1-(1-u)**3)
                    obj.location.z = obj["initial_z"]*amount
                    initial = obj["initial_scale"]
                    obj.scale = (initial[0],initial[1],initial[2]*amount)
        elif kind == "clock":
            from set_tools import box, label
            if scene.objects.get("night clock") is None:
                box("night clock",(.30,.14,.125),(.69,1.99,3.695),"564e5f")
                box("night clock display",(.256,.013,.080),(.69,1.915,3.702),"32323e")
                label("3:00 AM",(.69,1.905,3.697),.045,"efb17f")
        elif kind == "new_table":
            for i,obj in enumerate(o for o in scene.objects if o.name.startswith("Grandpa oak plank")):
                obj.rotation_euler.z = .04 + .014*(i%3)
                obj.location.x = -.07 + .025*i
            for obj in scene.objects:
                if obj.type == 'FONT' and obj.data.body == "Grandpa built it":
                    obj.hide_render = True

    return apply


if __name__ == "__main__":
    name = sys.argv[sys.argv.index("--")+1]
    config = dict(PLATES[name])
    fx = config.pop("fx")
    shot(**config, out=OUT/name, res=(1280,720), samples=int(os.environ.get("BUILDB_SAMPLES", "6" if config["frames"]>1 else "12")), ao=False,
         shadow_jitter=False, animate=animation(fx) if fx else None,
         frame_marks=bridge_marks if config["set"] == "bridge" else None,
         set_factory=montage if config["set"] in {"store","office","lunch","school"} else None)
