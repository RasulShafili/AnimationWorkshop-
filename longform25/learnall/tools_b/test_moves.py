"""Test renders for la_moves (pattern: ninjavalley tools_b/test_moves.py).
    ulimit -v 2500000; python3 tools_b/test_moves.py --powers --both --novideo
Per move: out/moves/<name>[_L].mp4 (960×540), strip out/moves/<name>[_L]_strip.png (8 frames, 1024 px), motionqa
(ELBOW_BACKWARD on, LID_OFFSET, FACE_COVER, RUBBER_ARM, …) + move checks PLANT_OFF / PLANT_SLIDE / GRIP_OFF.
Report: out/moves/report[_partial].txt."""
import gc
import resource
import math
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "ifn"))
import cairo                                   # noqa: E402
from PIL import Image, ImageDraw               # noqa: E402
import ifnlib as I                             # noqa: E402
import camera as CM                            # noqa: E402
import motionqa as MQ                          # noqa: E402
import la_cast as CA                           # noqa: E402
import la_moves as MV                          # noqa: E402

OUT = HERE / "out" / "moves"
OUT.mkdir(parents=True, exist_ok=True)
FPS = 30
# name: (main who, x, floor, camera (dx, dy, frac): cx = x + d·dx·h, cy = floor − dy·h, actor = frac of frame height)
CFG = {
    "piano": ("BEN", 1150, 1150, (.15, .55, .70)), "piano_wrong": ("BEN", 1150, 1150, (.15, .55, .70)),
    "swim": ("BEN", 900, 1000, (.9, .1, .45)), "pier_rescue": ("BEN", 1100, 1000, (.35, .3, .55)),
    "parkour": ("BEN", 500, 1300, (1.2, .9, .30)), "karate": ("BEN", 1150, 1150, (.1, .5, .65)),
    "kick_catch": ("BEN", 1000, 1150, (.3, .5, .60)), "juggle": ("BEN", 1200, 1150, (0., .6, .60)),
    "juggle7": ("BEN", 1200, 1150, (0., .7, .50)), "cube": ("BEN", 1200, 1150, (0., .5, .75)),
    "cube_behind": ("BEN", 1200, 1150, (0., .5, .70)), "drone_land": ("BEN", 1100, 1150, (.3, .7, .50)),
    "guitar": ("MAYA", 1200, 1150, (.1, .5, .70)), "bike": ("ROSIE", 800, 1150, (.9, .5, .55)),
    "bike_help": ("ROSIE", 800, 1150, (.9, .5, .50)), "catch_person": ("BEN", 1000, 1200, (.2, 1.0, .40)),
    "hug": ("BEN", 1050, 1150, (.3, .5, .65)), "phone_film": ("MAYA", 1200, 1150, (.1, .5, .70)),
    "buzzer": ("BEN", 1200, 1150, (.05, .5, .70)), "walk": ("BEN", 800, 1150, (.6, .5, .60)),
    "run": ("BEN", 700, 1150, (.9, .5, .55)), "talk": ("BEN", 1200, 1150, (0., .5, .70)),
    "idle": ("BEN", 1200, 1150, (0., .5, .70)), "wave": ("BEN", 1200, 1150, (0., .5, .70)),
    "point": ("BEN", 1200, 1150, (0., .5, .70)), "cheer": ("OMAR", 1200, 1150, (0., .55, .65)),
    "clap": ("MOM", 1200, 1150, (0., .5, .70)), "sit": ("DAD", 1200, 1150, (0., .5, .70)),
}


POWER_CAM = dict(speed_run=(.73,.51,.56),flight=(1.1,.99,.40),wall_climb=(.05,1,.44),
    invisibility=(.46,.53,.68),underwater_swim=(.94,0,.56),electric_punch=(.44,.5,.65),
    fire_breath=(.61,.57,.67),giant_lift=(1.33,1.55,.28),bridge_hold=(.72,.91,.46),stone_block=(.51,.55,.65),stop_bus=(1.01,.81,.46),
    catch_kid=(.18,1.14,.37),overload=(0,.98,.43),sit_eating_cereal=(-.24,.91,.48),
    transform_giant=(.12,1.94,.227))
for name in MV.POWER_MOVES:
    default = (0,.95,.46) if name.startswith("transform_") else (.14,.55,.68)
    CFG[name] = ("BEN",1200,1150,POWER_CAM.get(name,default))


CFG["underwater_swim"]=("BEN",740,726,(.94,0,.56))
CFG.update(rosie_hook=("ROSIE",1200,1150,(.12,.68,.82)),winch_pull=("DAD",1200,1150,(.34,.52,.75)),
           bus_roof=("BEN",850,940,(.64,.36,.65)),roof_plain=CFG["sit_eating_cereal"])

# Follow the travelling rigs so their contact frames stay in view.
CFG.update(run=("BEN",700,1150,(.08,.51,.76)),speed_run=("BEN",700,1150,(.04,.51,.77)),
           swim=("BEN",900,1000,(.16,0,.89)),underwater_swim=("BEN",740,726,(.16,0,.94)),
           giant_lift=("BEN",1200,1150,(.53,2.12,.201)),bus_roof=("BEN",1037,516,(.68,-.60,.231)),
           transform_gills=("BEN",1200,1150,(.04,.74,.589)))
CFG["dad_answer"]=("DAD",1200,1150,(.14,.55,.68))
CFG["underwater_dog"]=CFG["underwater_swim"]
CFG["sit_eating_cereal"]=CFG["roof_plain"]=("BEN",1200,820,(.045,.24,.313))


def background(c, floor):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *I.C("e4eef6")); g.add_color_stop_rgb(1, *I.C("cfe0ee"))
    c.rectangle(-3000, -3000, 9000, 7000); c.set_source(g); c.fill()
    c.rectangle(-3000, floor, 9000, 3000); c.set_source_rgb(*I.C("d9c4a4")); c.fill()
    for i in range(-40, 90):                         # world-locked floor ticks show any foot slide
        c.new_path(); c.move_to(i * 60, floor + 4); c.line_to(i * 60 - 14, floor + 30)
        c.set_source_rgba(*I.C("a8875f"), .7); c.set_line_width(3); c.stroke()


def preview_height(name,who):
    if name in ("giant_lift","transform_giant","catch_kid","speed_run","bus_roof"):
        return 240.
    if name in ("sit_eating_cereal","roof_plain"):
        return 310.
    return CA.height(who)


def preview_camera(c,name,t,x,floor,h,d,cx,cy,z):
    follow=0
    if name in ("run","speed_run","swim","underwater_swim","underwater_dog"):
        follow=MV.MOVES[name](t,x,floor,h,d=d)["cast"][0]["x"]-x
    CM.apply(c,dict(cx=cx+follow,cy=cy,z=z*(1+.02*t)))
    background(c,floor+3.25*h/1.76 if name=="bus_roof" else floor)
    if name=="swim":
        c.set_source_rgb(*I.C("c6edfc"))
        c.paint()
    if name in ("underwater_swim","underwater_dog"):
        g=cairo.LinearGradient(0,200,0,1200)
        g.add_color_stop_rgb(0,*I.C("36b8cd"))
        g.add_color_stop_rgb(1,*I.C("10375f"))
        c.set_source(g)
        c.paint()


def render(name, d=1, stride=1, video=True):
    who, x, floor, cam = CFG[name]
    fn = MV.MOVES[name]
    h = preview_height(name,who)
    if d < 0:
        x = 2400 - x
    cx, cy, z = x + d * cam[0] * h, floor - cam[1] * h, 1080 * cam[2] / h
    N = int(MV.DUR[name] * FPS)
    shot = NS(id=f"{name}{'' if d > 0 else '_L'}", start=0, stop=N, stage="test", action=name,
              line=dict(id=name, who=None))
    recs, issues, prev = [], [], {}
    tol = .005 if name in MV.POWER_MOVES else .05
    strip = Image.new("RGB",(1024,288),"white")
    dr = ImageDraw.Draw(strip)
    i = 0
    ff = None
    if video:
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "960x540",
                               "-r", str(FPS), "-i", "-", "-pix_fmt", "yuv420p", "-crf", "20", str(OUT / f"{shot.id}.mp4")],
                              stdin=subprocess.PIPE)
    samples = {round(i*((N-1)//stride)/7)*stride for i in range(8)}
    if name.startswith("transform_") and stride==1:
        samples = {0,60,99,107,116,122,130,N-1}
    for fr in range(0, N, stride):
        t = fr / FPS
        width = 960 if video else 512 if fr in samples else 128
        height = width*9//16
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24,width,height)
        # Device scaling preserves QA coordinates in the 1920x1080 camera space.
        sf.set_device_scale(width/1920,width/1920)
        c = cairo.Context(sf)
        MQ.begin(fr, shot)
        c.save()
        preview_camera(c,name,t,x,floor,h,d,cx,cy,z)
        kw = {"who": who} if name in ("guitar", "phone_film", "bike", "bike_help", "cheer", "clap", "sit") else {}
        m = fn(t, x, floor, h, d=d, **kw)
        rigs = {}
        try:
            MV.play(c, m, rigs, t)
        except Exception as e:                       # report, keep going
            issues.append((fr, "CRASH", who, repr(e)[:60], 0))
        c.restore()
        recs.append(MQ.end())
        for k, feet in m["planted"].items():
            for lab, pt in (feet or {}).items():
                a = rigs.get(k, {}).get("ankles", {}).get(lab)
                if a is None:
                    continue
                err = math.dist(a, pt)
                if err > 2.0:
                    issues.append((fr, "PLANT_OFF", k, lab, round(err, 1)))
                key = (k, lab)
                if key in prev and prev[key][0] == fr - stride and math.dist(prev[key][1], pt) > 1.0:
                    issues.append((fr, "PLANT_SLIDE", k, lab, round(math.dist(prev[key][1], pt), 1)))
                prev[key] = (fr, pt)
        for k, hands in m["grip"].items():
            if k not in rigs:
                issues.append((fr,"NO_RIG",k,"grip",0))
                continue
            hh = rigs[k].get("h", h)
            for lab, pt in hands.items():
                hp = rigs[k]["hands"].get(lab)
                if hp is None:
                    issues.append((fr,"NO_HAND",k,lab,0))
                elif math.dist(hp, pt) > tol * hh:
                    issues.append((fr, "GRIP_OFF", k, lab, round(math.dist(hp, pt) / hh, 3)))
        if video or fr in samples:
            im = Image.frombytes("RGB",(width,height),bytes(sf.get_data()),"raw","BGRX")
            if fr in samples:
                xy = (i%4*256,i//4*144)
                strip.paste(im.resize((256,144),Image.LANCZOS),xy)
                dr.text((xy[0]+3,xy[1]+2),f"{shot.id}  {t:.2f}s",fill=(60,20,40))
                i += 1
            if ff:
                ff.stdin.write(im.tobytes())
            del im
        del c, rigs, m
        sf.finish()
        del sf
        if fr%12==0:
            gc.collect()
    if ff:
        ff.stdin.close(); ff.wait()
    cfg = NS(LEADS=set(CA.HEIGHT), AIR_ACTIONS=set(), WAIVE={}, HERO_COL=None, ELBOW_BACKWARD=True)
    hits = MQ.analyse([r for r in recs if r], [shot], cfg, stride=stride, fps=FPS)
    strip.save(OUT / f"{shot.id}_strip.png")
    return shot.id, hits, issues


def summarize(sid, hits, issues):
    lines = []
    for hd in hits:
        lines.append(f"  MQ S{hd['sev']} {hd['check']} {hd['who']} f{hd['frames'][0]}-{hd['frames'][1]} n={hd['n']}"
                     f" worst f{hd['worst_frame']}: {hd['detail']}")
    agg = {}
    for fr, code, who, lab, v in issues:
        k = (code, who, lab)
        a = agg.setdefault(k, [fr, fr, v, 0]); a[1] = fr; a[2] = max(a[2], v) if isinstance(v, (int, float)) else v; a[3] += 1
    for (code, who, lab), (f0, f1, v, n) in agg.items():
        lines.append(f"  MV {code} {who}.{lab} f{f0}-{f1} n={n} max={v}")
    return f"{sid}: {'OK' if not lines else str(len(lines)) + ' hits'}\n" + "\n".join(lines)


def frame(name, t, d=1, out=None, crop=None):
    """one full-size frame (1280×720) → out (default /tmp/<name>_<t>.png); crop = (x0, y0, x1, y1) screen box"""
    who, x, floor, cam = CFG[name]
    h = preview_height(name,who)
    if d < 0:
        x = 2400 - x
    cx, cy, z = x + d * cam[0] * h, floor - cam[1] * h, 1080 * cam[2] / h
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    sf.set_device_scale(2/3,2/3)
    c = cairo.Context(sf)
    preview_camera(c,name,t,x,floor,h,d,cx,cy,z)
    kw = {"who": who} if name in ("guitar", "phone_film", "bike", "bike_help", "cheer", "clap", "sit") else {}
    MV.play(c, MV.MOVES[name](t, x, floor, h, d=d, **kw), {}, t)
    im = Image.frombuffer("RGBA", (1280, 720), bytes(sf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    if crop:
        im = im.crop(crop)
    im.save(out or f"/tmp/{name}_{t:.2f}{'_L' if d < 0 else ''}.png")


if __name__ == "__main__" and "--frame" in sys.argv:
    a = [v for v in sys.argv[1:] if not v.startswith("--")]
    crop = tuple(int(v) for v in a[3].split(",")) if len(a) > 3 else None
    frame(a[0], float(a[1]), int(a[2]) if len(a) > 2 else 1, crop=crop)
    sys.exit()

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(CFG)
    if "--powers" in sys.argv and not args:
        names = list(MV.POWER_MOVES)+["walk","run","talk","hug"]
    both = "--both" in sys.argv
    MQ.install(None)
    rep = []
    for nm in names:
        for d in ((1, -1) if both else (1,)):
            sid, hits, issues = render(nm, d, video="--novideo" not in sys.argv)
            s = summarize(sid, hits, issues)
            print(s, flush=True)
            rep.append(s)
            print("Peak RSS (KiB)",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    with open(OUT / ("report_powers.txt" if "--powers" in sys.argv else "report.txt" if not args else "report_partial.txt"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
