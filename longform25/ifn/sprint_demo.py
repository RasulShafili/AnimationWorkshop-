"""Engine-sprint demo (8 s): set kit + camera grammar + emotion arcs + hand props + auto-QA → out/sprint_demo.mp4"""
import os, sys, subprocess, cairo
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import ifnlib as I, acting as A, sets_kit as K, camera as CM, emotion as E, autoqa as Q
from ifnlib import Ch
from PIL import ImageFilter
FPS = 30; OUT = f"{D}/out/demo_frames"; os.makedirs(OUT, exist_ok=True)
OWEN = Ch("OWEN", "2f7de1", hair_col="69452f"); MOM = Ch("MOM", "cf474d", hair="long", hair_col="4d3129")
HT = {"OWEN": 329, "MOM": 390}
Q.watch(I, heights=HT)
m = K.MARKS["kitchen"]; F = m["floor_y"]; seat = m["seats"]["chair"]; xo = m["stand"]["right"][0]
SET = K.bake("kitchen", "night", table=False)
MOM_KEYS = [(0, "sad"), (6.15, "smile", {"mouth": 0.})]
OWEN_KEYS = [(0, "neutral"), (3.55, "shock"), (4.4, "sad")]

def cast(t):
    def draw(c):
        mp = A.merge(E.arc(t, MOM_KEYS), look=(.25, .6) if t < 5.8 else (.8, -.1),
                     reach={"l": (.10, -.54), "r": (.30, -.55)})
        mp["blink"] = max(mp.get("blink", 0), E.blink_track(t, 2))
        r = I.draw_char(c, MOM, seat[0], F, HT["MOM"], K.seated_pose(seat, F, HT["MOM"], mp), t)
        E.held(c, MOM, r, "r", "notice", HT["MOM"], .25)
        K.kitchen_table(c, "night")
        op = A.merge(A.hug_self(t, -1) if t > 4.4 else A.nervous(t, -1), E.arc(t, OWEN_KEYS), look=(-.9, .25))
        op["blink"] = max(op.get("blink", 0), E.blink_track(t, 5))
        I.draw_char(c, OWEN, xo, F, HT["OWEN"], op, t)
    return draw

import cairo as _c
_probe = I.surf(10, 10); _r = I.draw_char(_c.Context(_probe), MOM, seat[0], F, HT["MOM"], K.seated_pose(seat, F, HT["MOM"], {}), 0)
MOM_HEAD = _r["head"]
SHOTS = [  # (t0, t1, base camera, size, move)
    (0, 3, CM.two_shot(seat[0], xo, F, 330, "full", Hb=390), "full", lambda k, u, d: CM.push(k, u, d, .03)),
    (3, 5, CM.frame(xo, F, 329, "cu", -1), "cu", lambda k, u, d: CM.handheld(k, u, 5)),
    (5, 8, CM.frame_head(MOM_HEAD, 390, "mcu", 1), "mcu", lambda k, u, d: CM.push(k, u, d, .07)),
]
n = 0; issues = set()
for t0, t1, k0, size, move in SHOTS:
    bg = SET.filter(ImageFilter.GaussianBlur(CM.depth_blur(size) / CM.clamp_cam(k0)["z"]))
    frames = []
    for i in range(int((t1 - t0) * FPS)):
        t = t0 + i / FPS; k = move(k0, i / FPS, t1 - t0)
        Q.begin(f"{t:.2f}", wide=size == "wide")
        im = CM.render_shot(bg, k, cast(t), "wide")
        if size == "mcu" and t > 6.25:
            sf = I.from_pil(im.convert("RGBA")); c = cairo.Context(sf)
            hx, hy = CM.world_to_screen(k, seat[0], F - .85 * 390)
            words = min(6, int((t - 6.25) / .22) + 1)
            I.bubble(c, "We're fine, baby. Go to bed.", words, 1380, 260, (hx + 90, hy - 40), (t - 6.25) * FPS, 44, 620)
            im = I.to_pil(sf).convert("RGB")
        issues |= {(size,) + x for x in Q.end()}
        im.save(f"{OUT}/{n:04d}.png"); frames.append(im.resize((240, 135))); n += 1
    for s, d in Q.static_check(frames, FPS):
        issues.add((size, "STATIC", f"second {t0 + s:.0f} diff {d}"))
print("frames", n); print("QA:", sorted(issues) or "clean")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{OUT}/%04d.png", "-c:v", "libx264",
                "-pix_fmt", "yuv420p", "-crf", "18", f"{D}/out/sprint_demo.mp4"], check=True)
