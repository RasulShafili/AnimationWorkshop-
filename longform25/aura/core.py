"""Shot engine for the aura film.  python3 show.py stills [ids...] | render [from to] | sheet
Shots are registered by chapter files (sh_a/sh_b/sh_c) with @shot(line_id, word_index, offset). A shot lasts until the next one.
Inside a shot function f(F): F.u = seconds into the shot, F.D = shot length, F.t = film time."""
import os, sys, json, math, bisect
from multiprocessing import Pool
from rlib import *
from sets import SETS, MID
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; FPS = 30
G = json.load(open(f"{O}/global.json")); WORDS = json.load(open(f"{O}/words.json"))
ENV = json.load(open(f"{O}/env.json")) if os.path.exists(f"{O}/env.json") else {}
LN = {l["id"]: l for l in G["lines"]}
_wi, k = {}, 0                                            # line id → its words
for l in G["lines"]:
    n = len([tx for c, i, s, tx in __import__("lines").L if i == l["id"]][0].split()); _wi[l["id"]] = WORDS[k:k + n]; k += n


def wt(lid, w=0, end=False):
    """time of word w of line lid (negative w counts from the end)"""
    ws = _wi[lid]; x = ws[w if w >= 0 else len(ws) + w]; return x[1] if end else x[0]


SHOTS = []


def shot(lid, w=0, off=0., name=None):
    def deco(fn):
        SHOTS.append([wt(lid, w) + off if lid else off, fn, name or fn.__name__]); return fn
    return deco


STOP = set("a an the and or but so to of in on at for with is are was were be it it's its i you your you're he his she her they them their this that "
           "my me we our not no do does did just like as by from up down one two then than into out over all very".split())


def cap_groups():
    """2–4 word caption chunks, broken at punctuation, one keyword each"""
    gs, cur = [], []
    for k, (a, b, w) in enumerate(WORDS):
        cur.append((a, b, w))
        nxt = WORDS[k + 1] if k + 1 < len(WORDS) else None
        brk = w[-1] in ".?!," or len(cur) >= 4 or len(" ".join(x[2] for x in cur)) > 17 or not nxt or nxt[0] - b > .45
        if brk:
            ws = [x[2] for x in cur]; cand = [x for x in ws if x.strip(".,!?").lower() not in STOP]
            key = max(cand, key=len).strip(".,!?").lower() if cand and len(max(cand, key=len)) > 3 else None
            gs.append(dict(t0=cur[0][0], t1=cur[-1][1], words=ws, key=key)); cur = []
    for k, g in enumerate(gs):
        nx = gs[k + 1]["t0"] if k + 1 < len(gs) else g["t1"] + .5; g["t1"] = min(nx, g["t1"] + .35)
    return gs


CAPS = cap_groups(); CAP_T = [g["t0"] for g in CAPS]


class F:
    def __init__(s, t, start, end):
        s.t, s.u, s.D = t, t - start, end - start; s.p = clamp(s.u / max(s.D, .01)); s.sf = None; s.c = None; s.cam = None; s.post = []; s.capy = 1012; s.nocap = False

    def set(s, name, a=(1200, 700, 1.), b=None, e=ease, light=1):
        """background set + camera from a to b over the shot (cx, cy, zoom)"""
        b = b or a; q = e(s.p); s.cam = Cam(*(lerp(a[i], b[i], q) for i in range(3))); s.light = light
        s.sf, s.c = frame_start(bake(SETS[name]), s.cam)
        if name in MID: MID[name](s.c)                       # near furniture stays sharp
        return s.c

    def dark(s, col=(.04, .05, .1)):
        s.sf = surf(W, H); s.c = cairo.Context(s.sf); s.c.set_source_rgb(*col); s.c.paint(); s.c.save(); s.cam = Cam(W / 2, H / 2, 1); return s.c

    def talking(s, ch):
        for l in G["lines"]:
            if l["who"] == ch.name and l["t0"] - .05 <= s.t <= l["t1"] + .05:
                e = ENV.get(l["id"]); k = int((s.t - l["t0"]) * FPS)
                if not e: return "open" if int(s.t * 9) % 2 else "small"
                v = e[k] if 0 <= k < len(e) else 0
                return "open" if v > .35 else "small" if v > .12 else None
        return None

    def ch(s, ch, x, y, p=None, h=None, aura=None, alpha=1.):
        p = dict(p or {}); m = s.talking(ch)
        if ch is MAX: p.setdefault("chad", AURA(s.t))            # sigma look fades with the aura
        if m: p["mouth"] = m
        if aura is None: aura = AURA(s.t) if ch is MAX else 0
        if aura > 0: aura_fx(s.c, x, y + p.get("bob", 0), h or ch.h, s.t, aura)
        return draw_char(s.c, ch, x, y, h, p, s.t, light=s.light if hasattr(s, "light") else 1, alpha=alpha)

    def screen(s):
        """switch from world to screen coordinates (for panels, tags)"""
        s.c.restore(); s.c.save(); return s.c


def AURA(t):
    """Max's aura strength over the film: full until the talent show, drains in c12 (to zero on the word 'Zero')"""
    import re as _re
    ws = [_re.sub(r"[^a-z]", "", x[2].lower()) for x in _wi["c10_n5"]]
    a = wt("c10_n5", ws.index("down")); z = wt("c10_n5", ws.index("zero"))
    if t < a: return 1.
    if t < z: return 1 - (t - a) / (z - a)
    return 0.


def render_frame(t):
    i = bisect.bisect_right([x[0] for x in SHOTS], t) - 1; i = max(i, 0)
    st, fn, nm = SHOTS[i]; en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else G["total"]
    f = F(t, st, en); fn(f)
    c = f.c; c.restore(); c.identity_matrix()
    for p in f.post: p(c)
    dust(c, t, n=40); vignette(c, .5)
    j = bisect.bisect_right(CAP_T, t) - 1
    if not f.nocap and j >= 0 and CAPS[j]["t0"] <= t < CAPS[j]["t1"]:
        g = CAPS[j]; pop = clamp((t - g["t0"]) / .08); c.save(); c.translate(W / 2, f.capy); s_ = .88 + .12 * pop; c.scale(s_, s_); c.translate(-W / 2, -f.capy)
        caption(c, g["words"], g["key"], y=f.capy); c.restore()
    return f.sf


def load_shots(mods=("sh_a", "sh_b", "sh_c")):
    import importlib
    for m in mods:
        try: importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m: raise
    SHOTS.sort(key=lambda x: x[0])


def _job(args):
    a, b = args; os.makedirs(f"{O}/frames", exist_ok=True)
    if not SHOTS: load_shots()                             # python 3.14 workers start fresh (forkserver), register shots again
    for i in range(a, b):
        p = f"{O}/frames/{i:05d}.jpg"
        if os.path.exists(p) and os.path.getsize(p) > 5000 and "force" not in sys.argv: continue
        to_pil(render_frame(i / FPS)).convert("RGB").save(p, quality=90)
    return b - a


