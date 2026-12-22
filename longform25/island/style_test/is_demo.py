"""isStyle demo (7 s): Ben walks on a beach, turns to camera, goes into genius mode, eureka + 2 impact frames.
Built on the hdcore pattern so the project motion QA runs on it:
    ulimit -v 1500000; python3 longform25/ifn/motionqa_run.py longform25/island/style_test --core is_demo --stride 1 --workers 1
Render:  ulimit -v 1500000; python3 longform25/island/style_test/is_demo.py [video|genius|frames N…]"""
import math
import subprocess
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent), str(HERE.parents[1] / "ifn")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cairo                                    # noqa: E402
import camera as CM                             # noqa: E402
import is_cast as K                             # noqa: E402

I = K.I
C, clamp, ease = I.C, I.clamp, I.ease
FPS = 30
N = 210
FLOOR = 1075
X0 = 640
OUT = HERE / "out"
WALK_END, TURN_END, BUILD0, EUREKA, IMPACT = 70, 94, 100, 150, 164


@dataclass
class Shot:
    id: str
    stage: str
    start: int
    stop: int
    action: str = None
    line: dict = field(default_factory=dict)
    dialogue: bool = False

    @property
    def duration(self):
        return (self.stop - self.start) / FPS


class Registry:
    def __init__(self):
        self.shots = [Shot("demo", "beach", 0, N, action="walk_turn_genius")]


@lru_cache(maxsize=1)
def registry():
    return Registry()


# ------------------------------------------------------------------ beach (2400 x 1350 world)
def _palm(c, x, y, h, lean, seed):
    rnd = K._rand(seed)
    pts = []
    for i in range(13):
        u = i / 12
        pts.append((x + lean * h * u * u, y - h * u))
    c.set_source_rgba(0, 0, 0, .12); I.ell(c, x + h * .35, y + 6, h * .45, 14); c.fill()
    for i in range(12):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        w = 22 - 9 * i / 12
        c.new_path(); c.move_to(ax - w, ay); c.line_to(bx - w * .9, by); c.line_to(bx + w * .9, by); c.line_to(ax + w, ay)
        c.close_path(); I.fill_line(c, C("9a6b3f") if i % 2 else C("8a5d35"), 2.2, C("5e3d22"))
    tx, ty = pts[-1]
    for k in range(9):
        a = math.pi * (1.05 + 0.9 * k / 8) + rnd.uniform(-.08, .08)
        ln = h * rnd.uniform(.42, .55)
        ex, ey = tx + math.cos(a) * ln, ty + math.sin(a) * ln * .55 + ln * .25
        mx, my = tx + math.cos(a) * ln * .5, ty + math.sin(a) * ln * .5 - 30
        c.new_path(); c.move_to(tx, ty); c.curve_to(mx, my - 10, mx, my, ex, ey)
        c.curve_to(mx + 12, my + 26, mx - 4, my + 18, tx, ty + 8); c.close_path()
        I.fill_line(c, C("3f9a48") if k % 2 else C("2f8540"), 2.4, C("1f5a2c"))
        for j in range(1, 7):
            u = j / 7
            px, py = (1 - u) ** 2 * tx + 2 * (1 - u) * u * mx + u * u * ex, (1 - u) ** 2 * ty + 2 * (1 - u) * u * (my - 5) + u * u * ey
            K.L._stroke(c, [(px, py), (px + 14 * math.cos(a + 1.2), py + 14 * math.sin(a + 1.2) + 8)], C("2b7a3a"), 3)
    for k in range(3):
        I.ell(c, tx - 10 + k * 12, ty + 12 + (k % 2) * 6, 11, 11); I.fill_line(c, C("6b4a2a"), 2, C("3e2a18"))


@lru_cache(maxsize=1)
def beach():
    w, h = CM.WW, CM.WH
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(sf)
    g = cairo.LinearGradient(0, 0, 0, 770)
    for u, col in ((0, "3b97df"), (.55, "86c9ef"), (1, "d8f1f7")):
        g.add_color_stop_rgb(u, *C(col))
    c.rectangle(0, 0, w, 770); c.set_source(g); c.fill()
    sun = cairo.RadialGradient(1960, 200, 0, 1960, 200, 420)
    sun.add_color_stop_rgba(0, 1, .98, .86, .95); sun.add_color_stop_rgba(.12, 1, .96, .8, .8)
    sun.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.rectangle(0, 0, w, 770); c.set_source(sun); c.fill()
    rnd = K._rand(4)
    for cx, cy, s in ((380, 210, 1.2), (900, 120, .9), (1380, 260, 1.1), (2200, 380, .8), (640, 420, .7)):
        for k in range(7):
            x = cx + (k - 3) * 48 * s + rnd.uniform(-10, 10); y = cy + rnd.uniform(-18, 10) * s - (12 if 1 < k < 5 else 0) * s
            I.ell(c, x, y + 10 * s, 62 * s, 34 * s); c.set_source_rgba(.78, .86, .94, .8); c.fill()
        for k in range(7):
            x = cx + (k - 3) * 48 * s + rnd.uniform(-10, 10); y = cy + rnd.uniform(-18, 10) * s - (12 if 1 < k < 5 else 0) * s
            I.ell(c, x, y, 58 * s, 36 * s); c.set_source_rgb(1, 1, 1); c.fill()
    # far island on the horizon
    c.new_path(); c.move_to(150, 772)
    c.curve_to(260, 700, 520, 690, 700, 772); c.close_path(); I.fill_line(c, C("5c9e74"), 2, C("44795a"))
    for x in (300, 400, 560):
        K.L._stroke(c, [(x, 722), (x + 6, 690)], C("4d6b4f"), 4)
        for a in (-2.4, -1.9, -1.2, -.7):
            K.L._stroke(c, [(x + 6, 690), (x + 6 + 22 * math.cos(a), 690 + 14 * math.sin(a) + 12)], C("3f7d52"), 4)
    # sea
    g = cairo.LinearGradient(0, 770, 0, 915)
    g.add_color_stop_rgb(0, *C("2c86c4")); g.add_color_stop_rgb(1, *C("56c2d6"))
    c.rectangle(0, 770, w, 150); c.set_source(g); c.fill()
    for j in range(26):
        y = 785 + j * 5 + (j * j) * .1
        for k in range(10):
            x = rnd.uniform(0, w); ln = rnd.uniform(30, 110) * (.6 + j / 26)
            K.L._stroke(c, [(x, y), (x + ln, y)], C("bfeaf4"), 1.5 + j * .08, .45)
    for k in range(40):
        x, y = rnd.uniform(1500, 2400), rnd.uniform(775, 840)
        K._star(c, x, y, rnd.uniform(3, 7), C("ffffff"), .8)
    # wreck far out on the reef (story: the ferry)
    c.new_path(); c.move_to(1660, 790); c.line_to(1840, 778); c.line_to(1820, 800); c.line_to(1670, 806); c.close_path()
    I.fill_line(c, C("eeeef0"), 2, C("8a8e98"))
    c.rectangle(1730, 760, 40, 22); I.fill_line(c, C("d8dade"), 2, C("8a8e98"))
    K.L._stroke(c, [(1760, 760), (1766, 735)], C("8a8e98"), 3)
    # surf + sand
    c.new_path(); c.move_to(0, 912)
    for x in range(0, w + 40, 40):
        c.line_to(x, 912 + 6 * math.sin(x * .02))
    c.line_to(w, 960); c.line_to(0, 960); c.close_path(); c.set_source_rgb(*C("e2c48e")); c.fill()
    c.new_path(); c.move_to(0, 914)
    for x in range(0, w + 40, 30):
        c.line_to(x, 916 + 7 * math.sin(x * .021 + 1))
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(7); c.stroke()
    g = cairo.LinearGradient(0, 950, 0, h)
    g.add_color_stop_rgb(0, *C("efd6a2")); g.add_color_stop_rgb(1, *C("f6e2b6"))
    c.new_path(); c.move_to(0, 958)
    for x in range(0, w + 40, 40):
        c.line_to(x, 955 + 5 * math.sin(x * .017 + 2))
    c.line_to(w, h); c.line_to(0, h); c.close_path(); c.set_source(g); c.fill()
    for k in range(900):
        x, y = rnd.uniform(0, w), rnd.uniform(965, h)
        c.arc(x, y, rnd.uniform(.8, 2.2), 0, math.tau); c.set_source_rgba(.75, .6, .38, .35); c.fill()
    # rocks, crate, shells, starfish, driftwood
    for x, y, s in ((520, 1000, 1.0), (590, 1012, .6), (1990, 985, 1.2)):
        c.new_path(); c.move_to(x - 70 * s, y); c.curve_to(x - 60 * s, y - 60 * s, x + 40 * s, y - 70 * s, x + 75 * s, y)
        c.close_path(); I.fill_line(c, C("8d8f96"), 3, C("5b5d66"))
        K.L._stroke(c, [(x - 30 * s, y - 40 * s), (x + 20 * s, y - 48 * s)], C("b4b6bc"), 5 * s, .8)
    c.rectangle(1640, 960, 120, 80); I.fill_line(c, C("b7854f"), 3, C("6e4a2a"))
    for j in range(3):
        K.L._stroke(c, [(1640, 980 + j * 25), (1760, 980 + j * 25)], C("8a6038"), 3)
    K.L._stroke(c, [(1650, 1040), (1750, 960)], C("8a6038"), 6)
    c.new_path(); c.move_to(860, 1003); c.curve_to(960, 985, 1060, 1000, 1110, 990)
    c.set_source_rgb(*C("a88a66")); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for x, y in ((400, 1180), (1500, 1250), (2150, 1150), (980, 1290), (1800, 1120)):
        c.new_path()
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            r = 18 if k % 2 == 0 else 8
            c.line_to(x + math.cos(a) * r, y + math.sin(a) * r * .75)
        c.close_path(); I.fill_line(c, C("f07a4a"), 2, C("b84a2a"))
    for x, y in ((700, 1220), (1280, 1170), (2000, 1260), (300, 1100)):
        I.ell(c, x, y, 12, 9); I.fill_line(c, C("fff3ea"), 2, C("c9a98e"))
    _palm(c, 240, 1000, 520, .35, 1)
    _palm(c, 2160, 990, 560, -.3, 2)
    _palm(c, 2330, 1005, 380, -.5, 3)
    return sf


# ------------------------------------------------------------------ choreography
def _walk(t):
    """house walk with the arms swung .14 rad wider: in the 3/4 view the plain cycle passes both hands together in
    front of the hips (motion QA HANDS_LOW, owner rule) — measured: 25 of 70 frames before, 0 after."""
    p = I.walk(t)
    for lab, sd in (("l", -1), ("r", 1)):
        u, low = p[lab + "a"]
        p[lab + "a"] = (u + sd * .14, low)
    return p


@lru_cache(maxsize=1)
def _walk_end():
    return _walk((WALK_END - 1e-6) / FPS)


def _rig_hands(pose):
    """hand points (units of Hs from the floor point) that this pose produces, by a dry run."""
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4)
    c = cairo.Context(sf)
    h = K.height("BEN")
    r = K.draw(c, "BEN", 0., 0., pose, 0.)
    return {k: (v[0] / h, v[1] / h) for k, v in r["hands"].items()}


def pose_at(f):
    """(pose, world x, genius k, extras) for frame f."""
    t = f / FPS
    hs = K.height("BEN")
    if f < WALK_END:
        p = _walk(t)
        p.update(emo="smile", look=(.6, 0.))
        return p, X0 + hs * p["travel"], 0.
    end = _walk_end()
    xw = X0 + hs * end["travel"]
    if f < TURN_END:
        k = ease((f - WALK_END) / (TURN_END - WALK_END))
        yaw = .65 * (1 - k)
        rest = I._rest_ankles(yaw)
        ank = {}
        for lab, start in (("l", 0.), ("r", .45)):
            u = ease(clamp((k - start) / .55))
            a0 = end["ankles"][lab]
            lift = .022 * math.sin(math.pi * u)
            ank[lab] = (a0[0] + (rest[lab][0] - a0[0]) * u, a0[1] + (rest[lab][1] - a0[1]) * u - lift)
        p = dict(motion_yaw=yaw, face_yaw=.65 * (1 - ease(min(1, k * 1.35))), ankles=ank, emo="smile",
                 look=(.6 * (1 - k), 0.))
        for lab, sd in (("l", -1), ("r", 1)):
            a0 = end[lab + "a"]
            p[lab + "a"] = (a0[0] + (sd * .08 - a0[0]) * k, a0[1] * (1 - k))
        return p, xw, 0.
    # right arm in explicit (upper, lower) angles, lower > 0 = natural flexion toward the head. Reach IK bent the
    # raised arm the wrong way in the front view (forearm turned away from the head = reads as a backward elbow).
    rest, chin, up = (.08, 0.), (1.222, 2.618), (2.45, .25)        # chin = the measured angles of hand at (.13, -.70)
    lerp = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    p = dict(motion_yaw=0., look=(0., 0.), la=(-.08, 0.))
    if f < EUREKA:
        k = ease((f - TURN_END) / 20.)
        p.update(ra=lerp(rest, chin, k), emo="focused" if f >= BUILD0 else "smile", look=(.35 * k, -.55 * k))
        gk = ease((f - BUILD0) / 22.) if f >= BUILD0 else 0.
        return p, xw, gk
    if f < IMPACT:
        k = ease((f - EUREKA) / 8.)
        p.update(ra=lerp(chin, up, k), emo="shock", mouth=.5, look=(0., -.2), fx={"sparkle"})
        return p, xw, 1.
    k = (f - IMPACT) / FPS
    bounce = (.5 + .5 * math.sin(math.tau * 2.2 * k)) * min(1, k * 3)
    p.update(ra=(up[0] + .06 * bounce, up[1] + .15 * bounce), emo="happy", mouth=.8, look=(0., -.2),
             root_y=-.012 * bounce)
    return p, xw, max(.35, 1 - k * .6)


def camera_at(f):
    hs = K.height("BEN")
    _, x, _ = pose_at(min(f, TURN_END))
    xf = pose_at(f)[1]
    full = CM.frame(xf + .25 * hs, FLOOR, hs, "full", face=1)
    if f < TURN_END:
        k = CM.push(full, f / FPS, N / FPS, .02)
        return k
    endx = pose_at(TURN_END)[1]
    a = CM.push(CM.frame(endx + .25 * hs, FLOOR, hs, "full", face=1), TURN_END / FPS, N / FPS, .02)
    b = CM.frame_head((endx, FLOOR - .85 * hs), hs, "mcu")
    b["cy"] -= .14 * hs                     # room above the head for the genius lines
    b["z"] *= .62
    u = ease((f - TURN_END) / (EUREKA - TURN_END))
    k = CM.lerp_cam(a, b, u)
    if f >= IMPACT:
        k = CM.push(b, (f - IMPACT) / FPS, 2., .03)
        k = CM.shake(k, (f - IMPACT) / FPS, 0., amp=16., dur=.27)
    return k


# ------------------------------------------------------------------ frame
def render_frame(frame, shot=None, *, qa_preview=False):
    pose, x, gk = pose_at(frame)
    t = frame / FPS
    cam = CM.clamp_cam(camera_at(frame))
    scale = .25 if qa_preview else 1
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, round(CM.OW * scale), round(CM.OH * scale))
    sf.set_device_scale(scale, scale)
    c = cairo.Context(sf)
    c.save()
    CM.apply(c, cam)
    c.set_source_surface(beach(), 0, 0)
    c.paint()
    hs = K.height("BEN")
    c.set_source_rgba(0, 0, 0, .16); I.ell(c, x, FLOOR + 2, hs * .16, hs * .025); c.fill()
    pose = dict(pose, genius=gk, blink=_blink(frame))
    c.push_group()
    r = K.draw(c, "BEN", x, FLOOR, pose, t)
    char = c.pop_group()
    mask_sf = None
    if not qa_preview and frame in (IMPACT, IMPACT + 1):          # character alpha for the impact frame
        mask_sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, CM.OW, CM.OH)
        mc = cairo.Context(mask_sf); CM.apply(mc, cam); mc.set_source(char); mc.paint()
    if gk > 0:
        K.genius_mode(c, r["head"], t, gk, layer="back")
    c.set_source(char); c.paint()
    if gk > 0:
        K.genius_mode(c, r["head"], t, gk, layer="front")
    head = r["head"]
    c.restore()
    hx, hy = CM.world_to_screen(cam, head[0], head[1])
    hr = head[2] * cam["z"]
    if EUREKA <= frame < IMPACT + 12:
        kk = ease((frame - EUREKA) / 10.) if frame < IMPACT else 1 - (frame - IMPACT) / 12.
        K.speed_lines(c, CM.OW, CM.OH, hx, hy, kk, hr * 2.6, seed=frame)
    if qa_preview:
        return sf
    im = I.to_pil(sf)
    im = I.vignette(im, .85)
    if mask_sf is not None:
        im = K.impact_frame(im, 1 + frame - IMPACT, centre=(hx, hy), mask=_alpha(mask_sf))
    return im


def _alpha(sf):
    from PIL import Image
    sf.flush()
    return Image.frombuffer("RGBA", (sf.get_width(), sf.get_height()), bytes(sf.get_data()), "raw", "BGRA", 0, 1).split()[3]


def _blink(f):
    for b in (40, 125, 190):
        if b <= f < b + 5:
            return (.5, 1., 1., .6, .2)[f - b]
    return 0.


def video(out):
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS),
           "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "2",
           "-c:a", "aac", "-b:a", "128k", str(out)]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(render_frame(f).convert("RGB").tobytes())
    pr.stdin.close()
    pr.wait()


def genius_sheet(out):
    """genius mode frame (full size) with the first impact frame inset bottom-left; both impact frames saved full size."""
    g = render_frame(EUREKA - 6)
    imp1, imp2 = render_frame(IMPACT), render_frame(IMPACT + 1)
    imp1.save(HERE / "genius_impact_1.png"); imp2.save(HERE / "genius_impact_2.png")
    from PIL import ImageDraw
    sheet = g.copy()
    ins = imp1.resize((576, 324))
    d = ImageDraw.Draw(sheet)
    d.rectangle((26, 1080 - 324 - 30, 576 + 30, 1080 - 26), fill=(255, 255, 255))
    sheet.paste(ins, (28, 1080 - 324 - 28))
    sheet.save(out)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "video"
    if what == "video":
        video(HERE / "demo.mp4")
    elif what == "genius":
        genius_sheet(HERE / "genius_mode.png")
    elif what == "frames":
        OUT.mkdir(exist_ok=True)
        for f in sys.argv[2:]:
            render_frame(int(f)).save(OUT / f"f{int(f):03d}.png")
    print("ok")
