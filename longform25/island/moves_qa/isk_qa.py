"""isK motion-QA harness: every move x every character that uses it x both facings, 2 s each, on a plain floor.
    ulimit -v 1500000; python3 longform25/ifn/motionqa_run.py longform25/island/moves_qa --core isk_qa --stride 1 --workers 1
(hdcore pattern: registry() + render_frame(frame, shot, qa_preview=True))."""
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
import is_moves as M                            # noqa: E402

FPS, LEN, FLOOR, FIG = 30, 60, 1000, 400


@dataclass
class Shot:
    id: str
    stage: str
    start: int
    stop: int
    action: str = None
    line: dict = field(default_factory=dict)
    dialogue: bool = False
    who: str = "BEN"
    d: int = 1

    @property
    def duration(self):
        return (self.stop - self.start) / FPS


class Registry:
    def __init__(self):
        self.shots = []
        f = 0
        for name, mv in M.MOVES.items():
            for who in mv.who:
                for d in (1, -1):
                    sid = f"{name}_{who}_{'R' if d > 0 else 'L'}"
                    self.shots.append(Shot(sid, "plain", f, f + LEN, action=name, who=who, d=d, line={"id": sid}))
                    f += LEN
        for a, b in (("BEN", "ROSIE"), ("BEN", "KAI"), ("MIA", "BEN")):
            self.shots.append(Shot(f"hug_{a}_{b}", "plain", f, f + LEN, action="hug", who=a, d=1)); f += LEN
            self.shots[-1].line = {"other": b, "id": self.shots[-1].id}


@lru_cache(maxsize=1)
def registry():
    return Registry()


def _shot_at(frame):
    for s in registry().shots:
        if s.start <= frame < s.stop:
            return s


def render_frame(frame, shot=None, *, qa_preview=False):
    shot = shot or _shot_at(frame)
    t = (frame - shot.start) / FPS
    scale = .25 if qa_preview else 1
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, round(CM.OW * scale), round(CM.OH * scale))
    sf.set_device_scale(scale, scale)
    c = cairo.Context(sf)
    c.set_source_rgb(.93, .95, .97); c.paint()
    c.save()
    who, d = shot.who, shot.d
    s = FIG / K.height(who)
    cx, x0 = CM.OW / 2, 960
    if shot.action in M.MOVES and M.MOVES[shot.action].travel:          # the camera follows the traveller
        Hs = K.height(who, s)
        x0 = 1200 - Hs * M.pose(shot.action, LEN / FPS, d, who).get("travel", 0.) / 2   # stay inside the 2400 world
        cx = x0 + Hs * M.pose(shot.action, t, d, who).get("travel", 0.)
    CM.apply(c, dict(cx=cx, cy=CM.OH / 2, z=1.))
    for gx in range(-4000, 6000, 160):                                  # floor marks (world-locked)
        c.rectangle(gx, FLOOR + 4, 60, 4); c.set_source_rgb(.8, .82, .86); c.fill()
    if shot.action == "hug":
        other = shot.line["other"]
        Ha, Hb = K.height(who, s), K.height(other, s)
        k = min(1., t / 1.2)
        (ax, pa), (bx, pb) = M.hug_pair(820, 1100, FLOOR, Ha, Hb, k)
        K.draw(c, who, ax, FLOOR, pa, t, scale=s)
        K.draw(c, other, bx, FLOOR, pb, t, scale=s)
    else:
        floor = FLOOR
        if shot.action == "zipline":
            floor = FLOOR + 40
        M.draw(c, shot.action, who, x0, floor, t, d, scale=s)
    c.restore()
    if qa_preview:
        return sf
    return K.I.to_pil(sf)
