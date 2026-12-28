#!/usr/bin/env python3
"""Two mouths / slipped face paint: python3 longform25/pipeline/mouthcheck.py <film_dir> <kit module> [workers]
A face overlay (big open mouth, grin, tears) is placed for the head angle known when acting()/seal()/detail() ran. When the
shot turns the head AFTERWARDS (p.update(face_yaw=...)), the normal mouth shows beside it. Renders each shot at 3 moments and
compares both angles; every line printed is a shot to fix: set face_yaw BEFORE acting(), and mouth=0 under a drawn mouth."""
import importlib, sys
from pathlib import Path
from multiprocessing import Pool
D = Path(sys.argv[1]).resolve(); KIT = sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 4
sys.path[:0] = [str(Path(__file__).resolve().parent), str(D)]
from filmkit import core, film

def one(i):
    film.load(D); R = core.registry(); q = importlib.import_module(KIT); from filmkit.lib import K
    out, seen, cur, orig = [], 0, set(), K.draw
    def tag(r, pose, what):
        o = r.get("head_overlay") if isinstance(r, dict) else None
        if o is not None:
            try: o.f0 = (what, K._theta(pose))
            except AttributeError: pass
        return r
    if hasattr(q, "acting"):
        act = q.acting
        def acting(*a, **k):
            g = act(*a, **k); what = next((x for x in [k.get("feeling"), *a[1:]] if isinstance(x, str)), "?")
            return lambda p: (lambda r: tag(r, {**p, **r}, what))(g(p))
        q.acting = acting
    if hasattr(q, "seal"):
        sl = q.seal; q.seal = lambda who, base, r: tag(sl(who, base, r), {**base, **r}, "seal")
    def draw(c, who, x, y, p, *k, **kw):
        f0 = getattr(p.get("head_overlay"), "f0", None)
        if f0: cur.add((who, f0[0], round(f0[1], 2), round(K._theta(p), 2)))
        return orig(c, who, x, y, p, *k, **kw)
    K.draw = draw
    for s in R.shots[i::N]:
        cur.clear()
        for u in (.2, .6, .9):
            core.render_frame(s.start + int(u*(s.stop-s.start-1)))
        seen += len(cur); out += [(s.start, s.action, *w) for w in cur if abs(w[2]-w[3]) > .08]
    return seen, out

if __name__ == "__main__":
    with Pool(N) as p: r = p.map(one, range(N))
    bad = sorted(sum((o for _, o in r), []))
    for b in bad: print("frame", *b)
    print(f"{D.name}: {sum(n for n, _ in r)} overlay angles compared, {len(bad)} slipped")
    if not sum(n for n, _ in r): print("NOTHING COMPARED: this kit draws faces another way (or the kit name is wrong), so this is no pass; look at laughing/crying/speaking faces LARGE")
