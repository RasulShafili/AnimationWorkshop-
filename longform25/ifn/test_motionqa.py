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


# ---- checks.py (2026-12-22)
def film(shot_chars, cfg=None, who=None, bubble=None, stage="room", cam=(960., 540., 1.), air=False, **rec):
    """One consecutive shot per entry of shot_chars (fn(frame in shot) -> chars); returns {(shot id, code)}."""
    shots, recs = [], []
    for n, make in enumerate(shot_chars):
        s = NS(id=f"s{n}", start=100 * n, stop=100 * (n + 1), stage=stage, action="fly" if air else "talk",
               line=dict(id=f"l{n}", who=who))
        shots.append(s)
        for u in range(2, 98, 2):
            chars = make(u)
            seen = {}
            for i, c in enumerate(chars):
                k = seen[c["name"]] = seen.get(c["name"], -1) + 1
                c.update(order=i + 1, key=c["name"] + (f"#{k}" if k else ""))
            extra = {k: (v(u) if callable(v) else v) for k, v in rec.items()}
            recs.append(dict(frame=s.start + u, shot=s.id, stage=stage, chars=chars, seats=[], z=1., cam=cam,
                             bubbles=[bubble] if bubble else [], **{"props": [], **extra}))
    return {(h["shot"], h["check"]) for h in M.analyse(recs, shots, cfg)}


def fly(name="BEN", x=960., up=0., **kw):
    c = char(name, x, 900. - up, **kw)
    c["air"] = True
    return c


def extra_tests():
    two = lambda a, b: (lambda u: [char("BEN", a), char("ROSIE", b)])
    say = lambda x0, y0, x1, y1, tail: dict(x=(x0 + x1) / 2, tail=tail, side=1, order=9, box=(x0, y0, x1, y1))
    hx, hy, R = char()["head"]
    zone = NS(WALK=lambda s: dict(floor=[[(0, 800), (1920, 800), (1920, 1000), (0, 1000)]], block=[("desk", 850, 1100, 700, 950)]))
    couch = NS(WALK=lambda s: dict(floor=[], block=[("sofa", 850, 1100, 700, 950)]))
    crowd = NS(CROWDS=lambda s: ["crowd"])
    ball = lambda u: [dict(name="box", anchor=(960, 700), w_anchor=(960, 700), box=(950, 690, 970, 710), held_by=None,
                           wear=False, static=False, order=3)]
    hold = lambda u: [dict(char(), hands={"l": (960, 700)})]
    cases = [
        ("rise starts again at the cut", film([lambda u: [fly(up=3 * u)], lambda u: [fly(up=3 * u)]]), "s1", "CUT_LEVEL", True),
        ("rise goes on over the cut", film([lambda u: [fly(up=u)], lambda u: [fly(up=98 + u)]]), "s1", "CUT_LEVEL", False),
        ("body size changes at the cut", film([lambda u: [char(Hs=400)], lambda u: [char(Hs=280)]]), "s1", "CUT_SIZE", True),
        ("body size stays", film([lambda u: [char()], lambda u: [char()]]), "s1", "CUT_SIZE", False),
        ("two people swap sides", film([two(500, 1300), two(1300, 500)]), "s1", "CUT_SIDE", True),
        ("people keep their sides", film([two(500, 1300), two(600, 1250)]), "s1", "CUT_SIDE", False),
        ("girl vanishes at the cut", film([two(500, 1300), lambda u: [char("BEN", 500)]]), "s1", "CUT_GONE", True),
        ("girl stays", film([two(500, 1300), two(500, 1300)]), "s1", "CUT_GONE", False),
        ("other place after the cut", film([two(500, 1300), lambda u: [char("BEN", 500)]], NS(NEW_TIME={"s1"})), "s1", "CUT_GONE", False),
        ("same extra twice", film([lambda u: [char("S7", 500), char("S7", 1300)]], NS(LEADS={"BEN"})), "s0", "EXTRA_TWICE", True),
        ("bubble over the face", film([lambda u: [char()]], who="BEN", bubble=say(hx - 200, hy - 60, hx + 200, hy + 40, (hx, hy))),
         "s0", "BUBBLE_FACE", True),
        ("tail across the face", film([lambda u: [char(face=1)]], who="BEN", bubble=say(hx - 200, hy - 300, hx + 300, hy - 150,
                                                                                    (hx + .4 * R, hy + .7 * R))), "s0", "BUBBLE_FACE", True),
        ("tail ends beside the cheek", film([lambda u: [char(face=1)]], who="BEN", bubble=say(hx + 150, hy - 300, hx + 600, hy - 150,
                                                                                           (hx + .95 * R, hy + .5 * R))), "s0", "BUBBLE_FACE", False),
        ("tail at the back of the head", film([lambda u: [char(face=-1)]], who="BEN", bubble=say(hx + 150, hy - 300, hx + 600, hy - 150,
                                                                                              (hx + .95 * R, hy + .5 * R))), "s0", "TAIL_BEHIND", True),
        ("same in a three-quarter view", film([lambda u: [char(face=-.39)]], who="BEN", bubble=say(hx + 150, hy - 300, hx + 600, hy - 150,
                                                                                               (hx + .84 * R, hy + 12))), "s0", "TAIL_BEHIND", True),
        ("feet on the wall", film([lambda u: [char(floor=700.)]], zone), "s0", "FEET_OFF_FLOOR", True),
        ("feet on the floor", film([lambda u: [char(x=500)]], zone), "s0", "FEET_OFF_FLOOR", False),
        ("stands on the desk front", film([lambda u: [char()]], zone), "s0", "ON_PROP", True),
        ("stands beside the desk", film([lambda u: [char(x=500)]], zone), "s0", "ON_PROP", False),
        ("sitter's shoes on the sofa front", film([lambda u: [dict(char(sit=True), w_ankles={"l": (960, 860)})]], couch), "s0", "SHOES_ON_FRONT", True),
        ("sitter's shoes on the floor", film([lambda u: [dict(char(sit=True), w_ankles={"l": (960, 950)})]], couch), "s0", "SHOES_ON_FRONT", False),
        ("text wider than its sign", film([lambda u: []], texts=[("BANK", 20., (0, 0, 90, 20))]), "s0", "TEXT_OUT", True),
        ("effect outside its circle", film([lambda u: []], fx=[dict(name="ring", out=.3, flat=0)]), "s0", "FX_OUT", True),
        ("effect cut flat", film([lambda u: []], fx=[dict(name="fire", out=0, flat=200)]), "s0", "FX_FLAT", True),
        ("painted crowd stands still", film([lambda u: []], crowd, layers=[("crowd", 0, 0)]), "s0", "CROWD_FROZEN", True),
        ("painted crowd bobs", film([lambda u: []], crowd, layers=lambda u: [("crowd", 0, u % 7)]), "s0", "CROWD_FROZEN", False),
        ("empty start of the shot", film([lambda u: [char()] if u > 25 else []]), "s0", "EMPTY_EDGE", True),
        ("short empty doorway", film([lambda u: [char()] if u > 10 else []]), "s0", "EMPTY_EDGE", False),
        ("held box is gone after the cut", film([hold, hold], props=lambda u: ball(u)), "s1", "CUT_ITEM", False),
    ]
    ok = [expect(n, {c for s_, c in got if s_ == sid}, code, fire) for n, got, sid, code, fire in cases]
    s0, s1 = (NS(id=i, start=a, stop=a + 100, stage="room", action="talk", line=dict(id=i, who=None)) for i, a in (("s0", 0), ("s1", 100)))
    recs = [dict(frame=f, shot=s.id, stage="room", chars=[dict(hold(0)[0], order=1)], bubbles=[], seats=[], z=1., cam=(960, 540, 1.),
                 props=ball(0) if s is s0 else []) for s, f in [(s0, 50), (s0, 96), (s1, 102), (s1, 150)]]
    ok.append(expect("held box vanishes at the cut", {h["check"] for h in M.analyse(recs, [s0, s1])}, "CUT_ITEM", True))
    return ok + fx_tests()


def fx_tests():
    """_measure_fx on real cairo paint: a flat-cut column, a rounded one, a disc larger than its circle."""
    import cairo
    def paint(draw, circle=None):
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 480, 270); sf.set_device_scale(.25, .25)
        c = cairo.Context(sf); c.push_group(); c.set_source_rgb(1, .5, 0); draw(c); pat = c.pop_group()
        return M._measure_fx(c, pat, circle)
    def disc(c): c.arc(900, 500, 200, 0, 7); c.fill()
    def column(c): c.rectangle(800, 200, 300, 400); c.fill()
    return [expect("column with a straight foot", {"FX_FLAT"} if paint(column)[1] else set(), "FX_FLAT", True),
            expect("round foot", {"FX_FLAT"} if paint(disc)[1] else set(), "FX_FLAT", False),
            expect("disc larger than its circle", {"FX_OUT"} if paint(disc, (900, 500, 120))[0] > .06 else set(), "FX_OUT", True),
            expect("disc inside its circle", {"FX_OUT"} if paint(disc, (900, 500, 200))[0] > .06 else set(), "FX_OUT", False)]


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
res += extra_tests()
print(f"{sum(res)}/{len(res)} passed")
sys.exit(0 if all(res) else 1)
