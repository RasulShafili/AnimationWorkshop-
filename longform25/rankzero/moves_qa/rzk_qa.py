"""rzK motion QA: every move x every user x both facings, every two/three-person action x both facings, on a plain floor.
Single process (owner's memory limit: one python at a time, no Pool):
    ulimit -v 1500000; python3 rzk_qa.py [--part i/n] [--stride 2] [--shots prefix ...]
Writes out/qa_<part>.txt. Also usable with ifn/motionqa_run.py --core rzk_qa (registry / render_frame)."""
import argparse
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
for _p in (str(HERE), str(HERE.parent), str(HERE.parents[1] / "ifn")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import cairo                                    # noqa: E402
import rz_cast as K                             # noqa: E402
import rz_moves as M                            # noqa: E402
import camera as CM                             # noqa: E402

FPS, FLOOR, FIG = 30, 1000, 400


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
        self.shots, f = [], 0
        todo = [(n, w, mv.dur) for n, mv in M.MOVES.items() for w in mv.who] + [(f"pair_{n}", p.who[0], p.dur) for n, p in M.PAIRS.items()]
        for name, who, dur in todo:
            for d in (1, -1):
                sid = f"{name}_{who}_{'R' if d > 0 else 'L'}"
                ln = max(12, round(dur * FPS))
                self.shots.append(Shot(sid, "plain", f, f + ln, action=name, who=who, d=d, line={"id": sid}))
                f += ln


@lru_cache(maxsize=1)
def registry():
    return Registry()


def render_frame(frame, shot=None, *, qa_preview=False):
    shot = shot or next(s for s in registry().shots if s.start <= frame < s.stop)
    t, n = (frame - shot.start) / FPS, (shot.stop - shot.start) / FPS
    scale = .25 if qa_preview else 1
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, round(CM.OW * scale), round(CM.OH * scale))
    sf.set_device_scale(scale, scale)
    c = cairo.Context(sf)
    c.set_source_rgb(.93, .95, .97); c.paint(); c.save()
    who, d = shot.who, shot.d
    cx, cy, x0 = CM.OW / 2, CM.OH / 2, 960
    if shot.action.startswith("pair_"):
        nm = shot.action[5:]
        s = {"castle_fall": .46, "finale": .55, "little_hug": 1.25, "write_sorry": 1.5}.get(nm, .85) * FIG / K.height("BEN")
        if nm == "swoop_grab" and t > M.GRAB_T:                       # the camera goes up with them
            (ox, oy), _ = M._path(t - M.GRAB_T, (0., 0.), (d * 1.3, -6.6))
            cx, cy = cx + ox * M.ppm(s), cy + oy * M.ppm(s)
        CM.apply(c, dict(cx=cx, cy=cy, z=1.))
        M.pair(c, nm, x0, FLOOR - (240 if nm == "wrist_catch" else 0), t, d, s,
               **({"props": False} if nm in ("castle_fall", "twins_lift") else {}))      # no seats or QA props in them
    else:
        mv, s = M.MOVES[shot.action], FIG * {"fall_land": .55, "loop": .6, "fly_up": .6, "dive": .6}.get(shot.action, 1.) / K.height(who)
        H = K.height(who, s)
        fl = FLOOR - (150 if mv.air else 0)
        if mv.travel:                                                  # the camera follows the traveller
            pos = lambda u: (lambda p: (p.get("travel", 0.) + p.get("_off", (0, 0))[0], p.get("_off", (0, 0))[1]))(M.pose(shot.action, u, d, who))
            x0 = 1200 - H * pos(n)[0] / 2
            ox, oy = pos(t)
            cx = x0 + H * ox
            if mv.air:
                cy += H * oy
        CM.apply(c, dict(cx=cx, cy=cy, z=1.))
        M.draw(c, shot.action, who, x0, fl, t, d, scale=s)
    c.restore()
    return sf if qa_preview else K.I.to_pil(sf)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1/1"); ap.add_argument("--stride", type=int, default=2)
    ap.add_argument("--shots", nargs="*"); ap.add_argument("--top", type=int, default=50)
    a = ap.parse_args()
    t0 = time.time()
    import motionqa as Q
    import importlib.util as IU                                       # by path: island has a motionqa_cfg.py of its own
    sp = IU.spec_from_file_location("rzk_qa_cfg", HERE / "motionqa_cfg.py")
    cfg = IU.module_from_spec(sp); sp.loader.exec_module(cfg)
    i, n = map(int, a.part.split("/"))
    allsh = registry().shots
    shots = [s for s in allsh if any(s.id.startswith(p) for p in a.shots)] if a.shots else allsh[len(allsh) * (i - 1) // n:len(allsh) * i // n]
    render_frame(shots[0].start, shots[0], qa_preview=True)
    Q.install(cfg)
    recs, errs = [], []
    for s in shots:
        for f in range(s.start, s.stop, a.stride):
            Q.begin(f, s)
            try:
                render_frame(f, s, qa_preview=True); recs.append(Q.end())
            except Exception as e:
                Q.end(); errs.append(f"{s.id} f{f - s.start}: {e!r}"[:200])
    hits = Q.analyse(recs, allsh, cfg, stride=a.stride)
    st = {s.id: s.start for s in allsh}
    lines = [f"rzK QA part {a.part}: {len(shots)} shots, {len(recs)} frames (stride {a.stride}), chars seen {sum(len(r['chars']) for r in recs)}, "
             f"{len(hits)} hits {dict(Counter(h['check'] for h in hits))}, {len(errs)} errors, {time.time() - t0:.0f} s"] + errs[:8]
    lines += [f"S{h['sev']} {h['shot']:<24} f{h['frames'][0] - st.get(h['shot'], 0)}-{h['frames'][1] - st.get(h['shot'], 0)} {h['check']:<14} {h['who']:<11} x{h['n']:<3} {h['detail']}" for h in hits]
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / f"qa_{'sel' if a.shots else a.part.replace('/', 'of')}.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(x[:210] for x in lines[:a.top]))


if __name__ == "__main__":
    main()
