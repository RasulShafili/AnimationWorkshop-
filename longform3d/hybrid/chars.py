# Hybrid test: draw the 2D IFN cast as transparent PNG frames (billboards for the Blender 3D set).
# python3 chars.py  ->  chars/<name>/0001.png ...  (24 fps, 288 frames = 12 s)
import sys, os, math, json, cairo
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/ifn")
import ifnlib as I, acting as A
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from poses import stand, blend
from ifnlib import Ch, draw_char
D = os.path.dirname(os.path.abspath(__file__)); FPS, N = 24, 288
CW, CHh, HS, FEET = 800, 1200, 900, 1140          # canvas px, draw height px, feet y px
OWEN = Ch("OWEN", "2f7de1", hair_col="69452f")
MOM = Ch("MOM", "cf474d", hair="long", hair_col="4d3129")
def blink(f, seed):                                   # 5-frame blink every ~3-5 s
    for b in [int(FPS * s) for s in ((1.2, 4.6, 8.3, 11.0) if seed == 0 else (2.4, 6.9, 10.2))]:
        if 0 <= f - b < 5: return [0, .6, 1, .6, 0][f - b]
    return 0.
STOP = 7.6                                            # mom stops walking here (s)
WALK_T = STOP - 5.0                                   # she walks 5.4 .. 7.6 s
def mom_pose(t):
    if t < 5.0: return None, 0.
    w = lambda tt: dict(I.walk(tt, view="three_quarter", facing=-1), emo="smile")
    if t < STOP: p = w(t - 5.0); return p, p["travel"]
    end = I.walk(WALK_T, view="three_quarter", facing=-1)["travel"]
    st = stand(-1, .35, emo="smile")
    p = blend(w(WALK_T), st, (t - STOP) / .25)              # settle the last step
    if t > STOP + .5: p = blend(st, A.talk(t, -1, .6), (t - STOP - .5) / .4)
    if t > 9.8: p = blend(A.talk(t, -1, .6), stand(-1, .35, emo="happy"), (t - 9.8) / .3)
    return p, end
def owen_pose(t):
    look = stand(1, 0., emo="neutral", look=(0, 0))
    turn = stand(1, .35, emo="smile")
    p = blend(look, turn, (t - 5.8) / .4)
    if t > 9.9: p = blend(turn, A.cheer(t, 1), (t - 9.9) / .35)
    return p
meta = {"canvas": [CW, CHh], "hs_px": HS, "feet_px": FEET, "fps": FPS, "frames": N, "mom_travel": []}
for name in ("owen", "mom"): os.makedirs(f"{D}/chars/{name}", exist_ok=True)
for f in range(N):
    t = f / FPS
    for name, ch, fn, seed in (("owen", OWEN, owen_pose, 0), ("mom", MOM, mom_pose, 1)):
        sf = I.surf(CW, CHh); c = cairo.Context(sf)
        if name == "owen": p = fn(t); trav = 0.
        else: p, trav = fn(t); meta["mom_travel"].append(trav)
        if p is not None:
            p = dict(p); p["blink"] = max(p.get("blink", 0.), blink(f, seed))
            draw_char(c, ch, CW / 2, FEET, HS, p, t)
        sf.write_to_png(f"{D}/chars/{name}/{f + 1:04d}.png")
json.dump(meta, open(f"{D}/chars/meta.json", "w"))
print("done", N)
