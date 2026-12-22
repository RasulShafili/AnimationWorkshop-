from pathlib import Path

import ka_act as T
import ka_fx as X
import la_acting as A
import la_moves as M
import sets_lib as SL
from filmkit.core import speaking
from ka_filmkit import KeyArt

KS = KeyArt(Path(__file__).resolve().parent / "assets/keyart")


@KS.shot("crowd_runs")
def _(k):
    k.cam(1.02 + .10 * k.q, y=20 - 30 * k.q, shake=3, over=1.16, dmax=1.5)
    k.plate("bg_stadium", depth="ground:.56:1.5", live="fire,smoke")
    k.glow(960, 330, 620, (255, 120, 30), .16)
    for i, (x, y, h, fl, ph) in enumerate(((420, 800, 215, False, 0), (1500, 815, 235, True, .5), (960, 1010 + 190 * k.q, 470 + 230 * k.q, False, .2))):
        g = T.gait(k.d, ("run_a", "run_b"), h, "run", phase=ph)
        k.put(g["pic"], x, y + g["dy"] + 34 * k.q * (i < 2), h * (1 + .12 * k.q), flip=fl, shadow=dict(len=-.18, a=.55),
              haze=((120, 40, 20), .28) if i < 2 else None)
    X.embers(k); k.grade("fire"); X.cut_out(k, "whip")


@KS.shot("ben_walks_in")
def _(k):
    k.cam(1.02 + .10 * k.q, over=1.16, dmax=1.5)
    k.plate("bg_stadium", depth="ground:.56:1.5", live="fire,smoke")
    k.glow(960, 400, 560, (255, 130, 40), .2)
    g = T.gait(k.d, ("ben_back_a", "ben_back_b", "ben_back_c", "ben_back_b"), 600, "walk")
    y = 985 - 60 * k.q
    X.ring(k, 960, y - 8, 470, a=T.ease(k.t / .6))
    k.put(g["pic"], 960, y + g["dy"], 600 - 60 * k.q, shadow=dict(len=-.3, a=.6), who="BEN")
    X.embers(k, wind=-40); k.grade("fire"); X.cut_in(k, "whip")


@KS.shot("ben_speaks")
def _(k):
    k.cam(1.04 + .05 * k.q, hand=5, over=1.16)
    k.plate("bg_ground", live="fire,smoke", tint=(.8, .78, .8), blur=2)
    k.put("ben_face_a", 1130, 1190, 1130, who="BEN", blink=True, talk=True, sway="hair", breathe=5, light=(150, .5, 14, (255, 160, 70), .4))
    X.embers(k, 40, size=5); k.grade("fire")


@KS.shot("blaze_screams")
def _(k):
    k.cam(1.06 + .08 * k.q, roll=.05 * T.math.sin(k.t * 1.4), over=1.2, shake=4)
    k.plate("bg_ground", live="fire,smoke", amp=1.3)
    pos = lambda t: (1090 + 26 * T.math.sin(t * 1.7), 560 + 34 * T.math.sin(t * 2.3))
    x, y = pos(k.d)
    k.put("blaze_a", x, y, 860, anchor="mid", rot=.07 * T.math.sin(k.d * 1.9), who="BLAZE", talk=True, sway=True)
    X.speed(k, x, y - 200, .8); X.embers(k, up=420); k.grade("fire")


@KS.shot("board")
def _(k):
    k.cam(1.02 + .10 * T.ease(k.q), over=1.1)
    k.plate("bg_board")
    on = 1 if k.t > .5 or int(k.t * 15) % 3 else .15
    X.sign(k, [("BEN", 90), ("RANK 0", 250)], 960, 470, box=(1240, 560), on=on)
    X.dust(k, 30); k.grade("night")


def register(r):
    B = KS.beat
    r.cut("c01_n1", [B("crowd_runs")])
    r.cut("c01_n2", [B("ben_walks_in")])
    r.cut("c01_b1", [B("ben_speaks", True)])
    r.cut("c01_z1", [B("blaze_screams", True)])
    r.cut("c01_n3", [("kitchen", (1120, 760, 1.0), "full", "home", False)])
    r.cut("c01_b2", [("kitchen", (1120, 730, 1.25), "medium", "home", True)])
    r.cut("c01_n4", [B("board")])


def play(c, shot, u, t, rigs):
    if KS.play(c, shot, u, t, rigs):
        return
    m = speaking(shot, t) if shot.line["who"] == "BEN" else 0
    rigs["BEN"] = M.draw(c, "talk" if m else "idle", "BEN", t=t, d=1, over=dict(mouth=m), **A.on_floor(SL, "kitchen", 950, 1146))
    rigs["MOM"] = M.draw(c, "idle", "MOM", t=t + 1, d=-1, **A.on_floor(SL, "kitchen", 1270, 1146))
