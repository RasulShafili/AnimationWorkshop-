"""Synthetic tests for motionqa.analyse: every owner-registry check must fire on a bad case and stay quiet on the good
one. Run: python3 longform25/ifn/test_motionqa.py   (no film, no rendering; ~1 s)."""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).parent))
import motionqa as M                                   # noqa: E402


def shot(sid="s01", who=None, action="talk"):
    return NS(id=sid, start=0, stop=100, stage="room", action=action, line=dict(id="l1", who=who))


def char(name="BEN", x=960., floor=900., Hs=400., face=0., sit=False, arms=(), key=None, collar_dy=None,
         stance=(), travel=None, head_k=1.):
    R = .15 * Hs
    hy = floor - Hs * head_k + R
    collar = (x, hy + (collar_dy if collar_dy is not None else .135 * Hs))
    return dict(name=name, key=key or name, order=0, head=(x, hy, R), Hs=Hs, floor=(x, floor), hip=(x, floor - .36 * Hs),
                ankles={}, hands={}, arms=list(arms), travel=travel, stance=tuple(stance), yaw=None, root_y=0., bob=0.,
                sit=sit, air=False, hold=None, col=None, hair=None, layer=False, face=face, collar=collar,
                w_floor=(x, floor), w_head=(x, hy), w_hip=(x, floor - .36 * Hs), w_pts=[(x, hy)], w_ankles={}, Hw=Hs)


def run(make, sh=None, cfg=None, frames=range(10, 40, 2)):
    sh = sh or shot()
    recs = []
    for f in frames:
        chars = make(f)
        for i, c in enumerate(chars):
            c["order"] = i + 1
        recs.append(dict(frame=f, shot=sh.id, stage=sh.stage, chars=chars, bubbles=[], seats=[], props=[], z=1.))
    return {h["check"] for h in M.analyse(recs, [sh], cfg)}


def run_props(move):
    sh = shot()
    recs = [dict(frame=f, shot=sh.id, stage=sh.stage, chars=[], bubbles=[], seats=[], z=1.,
                 props=[dict(name="finish_line", anchor=(900 + move * f, 700), w_anchor=(900 + move * f, 700),
                             box=(800 + move * f, 650, 1000 + move * f, 750), held_by=None, wear=False, static=True,
                             order=1)]) for f in range(10, 40, 2)]
    return {h["check"] for h in M.analyse(recs, [sh])}


def expect(name, codes, code, fire):
    ok = (code in codes) == fire
    print(f"{'ok ' if ok else 'FAIL'} {name:34s} {code:12s} {'fires' if fire else 'quiet'}  got {sorted(codes)}")
    return ok


SH, EL_FWD, EL_BACK = (960, 520), (1020, 580), (900, 580)
WR = (960, 640)
cfg = NS(LEADS={"BEN", "ROSIE", "TYLER"}, HEIGHTS={"BEN": 400, "ROSIE": 400})
res = [
    expect("elbow bent toward the face", run(lambda f: [char(face=1, arms=[(SH, EL_FWD, WR, True)])]), "ELBOW", True),
    expect("elbow bent back (correct)", run(lambda f: [char(face=1, arms=[(SH, EL_BACK, WR, True)])]), "ELBOW", False),
    expect("face right, hand reaches left", run(lambda f: [char(face=1, arms=[(SH, (900, 540), (840, 540), True)])],
                                                cfg=cfg), "ARM_DIR", True),
    expect("face left, hand reaches left", run(lambda f: [char(face=-1, arms=[(SH, (900, 540), (840, 540), True)])],
                                               cfg=cfg), "ARM_DIR", False),
    expect("walk swing behind is fine", run(lambda f: [char(face=1, stance=("l",), travel=.1 * f,
                                                            arms=[(SH, (900, 540), (840, 540), True)])], cfg=cfg),
           "ARM_DIR", False),
    expect("lead drawn twice", run(lambda f: [char(x=600), char(x=1300, key="BEN#1")], cfg=cfg), "DOUBLE_DRAW", True),
    expect("near person smaller than far one", run(lambda f: [char("BEN", 600, 950, 300), char("ROSIE", 1300, 800, 400)],
                                                   cfg=cfg), "DEPTH_SCALE", True),
    expect("near person bigger (correct)", run(lambda f: [char("BEN", 600, 950, 420), char("ROSIE", 1300, 800, 380)],
                                               cfg=cfg), "DEPTH_SCALE", False),
    expect("speaker faces away from listener", run(lambda f: [char("BEN", 1200, face=1), char("ROSIE", 600)],
                                                   sh=shot(who="BEN"), cfg=cfg), "EYELINE", True),
    expect("speaker faces the listener", run(lambda f: [char("BEN", 1200, face=-1), char("ROSIE", 600)],
                                             sh=shot(who="BEN"), cfg=cfg), "EYELINE", False),
    expect("sitter as tall as standing", run(lambda f: [char(sit=True, head_k=1.06)]), "SEAT_TORSO", True),
    expect("sitter shrunk", run(lambda f: [char(sit=True, head_k=.55)]), "SEAT_TORSO", True),
    expect("sitter normal (.88)", run(lambda f: [char(sit=True, head_k=.88)]), "SEAT_TORSO", False),
    expect("head jumps off the collar", run(lambda f: [char(collar_dy=.135 * 400 + (40 if f == 20 else 0))]),
           "HEAD_DETACH", True),
    expect("head stays on the collar", run(lambda f: [char()]), "HEAD_DETACH", False),
    expect("static prop travels with the actor", run_props(4.), "WORLD_LOCK", True),
    expect("static prop stays put", run_props(0.), "WORLD_LOCK", False),
]
print(f"{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
