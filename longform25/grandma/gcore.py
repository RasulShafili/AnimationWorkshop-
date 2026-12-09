"""grandma film core (IFNation look): rlib sets baked bright + ifnlib characters, speech bubbles, no captions.
Shot = X(lid, word, set, cam_a, cam_b, cast, fx, grade, post). cast item = (who, x, yf, H, pose) ; fx(F, c) drawn in world;
post(F, c) drawn in screen space. Bubbles for dialogue lines are automatic when the speaker is in the cast."""
import os, sys, json, math, bisect, re, cairo, hashlib
from multiprocessing import get_context; Pool = get_context("fork").Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ifn"))
import rlib
from rlib import bake, Cam, frame_start, to_pil, from_pil, surf
from sets import SETS
import ifnlib as I
from ifnlib import Ch, draw_char, bubble, power_disc, sparkles, C, rrect, fill_line, ell, glossy_ball, ease, clamp, mix, LAP
from PIL import Image, ImageEnhance, ImageFilter
from lines import L
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; FPS = 30; W, H = 1920, 1080
G = json.load(open(f"{O}/global.json")); WORDS = json.load(open(f"{O}/words.json"))
ENV = json.load(open(f"{O}/env.json")) if os.path.exists(f"{O}/env.json") else {}
TX = {i: t for c, i, s, t in L}; WHO = {i: s for c, i, s, t in L}; LN = {l["id"]: l for l in G["lines"]}
_wi, k = {}, 0
for l in G["lines"]:
    n = len(TX[l["id"]].split()); _wi[l["id"]] = WORDS[k:k + n]; k += n
def wt(lid, w=0, end=False):
    ws = _wi[lid]; x = ws[w if w >= 0 else len(ws) + w]; return x[1] if end else x[0]
def wi(lid, word, n=1):
    ws = [re.sub(r"[^a-z0-9']", "", x.lower()) for x in TX[lid].split()]; key = re.sub(r"[^a-z0-9']", "", word.lower()); k = -1
    for _ in range(n): k = ws.index(key, k + 1)
    return k
def tw(lid, word=None, n=1, end=False): return wt(lid, wi(lid, word, n) if word else (-1 if end else 0), end)

# ---------------------------------------------------------------- cast (hero BLUE in every film)
CAST = {
 "LEO": Ch("LEO", "2f7de1", laces="1f5fb5"),
 "KAI": Ch("KAI", "3aa35a", hair="curly", hair_col="2a1c14", head="3a2a24"),
 "RUBY": Ch("RUBY", "f2c230", hair="buns", hair_col="7a4a2a"),
 "MOM": Ch("MOM", "2aa198", hair="long", hair_col="6a4128"),
 "JUNE": Ch("JUNE", "f07aa8", hair="long", hair_col="8a5a34", laces="d0588a"),          # grandma at 12: same pink cardigan
 "OLDJUNE": Ch("OLDJUNE", "f07aa8", hair="bun", hair_col="c9c6cc", pants="6a5a78"),
 "BRIGGS": Ch("BRIGGS", "8a7a4a", pants="3a3a3a"),
 "BRICK": Ch("BRICK", "c8443a", hair="cap", hair_col="2a2a2a"),
 "PELL": Ch("PELL", "8a6a4a", hair="curly", hair_col="c9c6cc", pants="4a4a52"),
 "PRIYA": Ch("PRIYA", "f08a2a", hair="braids", hair_col="2a1a14", head="3a2a24"),
 "HOST": Ch("HOST", "6a3ab8", pants="1a1a2a"),
 "REPORTER": Ch("REPORTER", "2a4a8a", hair="bun", hair_col="3a2a1a"),
 "SCI": Ch("SCI", "f2f2f2", pants="4a5a6a"),
}
HT = {"LEO": 520, "KAI": 520, "RUBY": 380, "MOM": 640, "JUNE": 520, "OLDJUNE": 600, "BRIGGS": 660, "BRICK": 600, "PELL": 600,
      "PRIYA": 510, "HOST": 660, "REPORTER": 640, "SCI": 650}
SPEAK = {"JUNE": "JUNE", "OLDJUNE": "OLDJUNE"}
EXTRA_CH = {}
for i, col in enumerate(["e05a5a", "5a8ae0", "8a5ae0", "e0a03a", "3ab0a0", "a0a0a8", "d070b0", "70b040"]):
    CAST[f"K{i}"] = Ch(f"K{i}", col, hair=[None, "curly", "long", "cap", "bun", "braids", "beanie", None][i],
                       hair_col=["3a2a1a", "2a1a14", "7a4a2a", "2a3a6a", "4a2a1a", "2a1a14", "6a2a3a", "3a2a1a"][i],
                       head="3a2a24" if i % 3 == 1 else "1b1820"); HT[f"K{i}"] = 500

SHOTS = []; CUR = [None]
def X(lid, word=None, set_=None, a=(1200, 700, 1.), b=None, cast=(), fx=(), grade="day", post=(), n=1, off=0., name=None, blur=1.2):
    t0 = (tw(lid, word, n) if lid else 0.) + off
    a = a or (1200, 675, 1.)
    SHOTS.append([t0, dict(set=set_, a=a, b=b, cast=list(cast), fx=list(fx), grade=grade, post=list(post), blur=blur), name or f"{lid}_{word or 0}"])

class F_:
    def __init__(s, t, st, en): s.t, s.u, s.D = t, t - st, en - st; s.p = clamp(s.u / max(s.D, .01)); s.st = st

def talking(who, t):
    for l in G["lines"]:
        if l["who"] == who and l["t0"] - .03 <= t <= l["t1"] + .03:
            e = ENV.get(l["id"]); k = int((t - l["t0"]) * FPS)
            if not e: return .5 + .5 * math.sin(k * 2 * math.pi / 4)
            v = e[k] if 0 <= k < len(e) else 0; return clamp((v - .1) * 1.6)
    return 0.
def blink(name, t):
    h = int(hashlib.md5(name.encode()).hexdigest()[:4], 16) / 65535.; per = 3.5 + 3 * h; k = int(((t + h * 9) % per) * FPS)
    return {0: .5, 1: 1., 2: 1., 3: 1., 4: .5}.get(k, 0.)

GR = {"day": (1., 1., 1., 0, .85), "night": ((.78, .84, 1.0), .9, .9, 0, .5), "warm": ((1.06, .97, .86), 1., 1.05, 0, .8),
      "sad": ((.92, .95, 1.02), .9, .6, 0, .6), "flash": ((1.08, .98, .84), 1.02, .9, 0, .7), "stage": ((.62, .62, .95), .8, 1., 0, .45)}
def grade(im, g):
    mul, br, sat, _, vig = GR[g]
    if sat != 1: im = ImageEnhance.Color(im).enhance(sat)
    if br != 1: im = ImageEnhance.Brightness(im).enhance(br)
    if mul != 1:
        r, g_, b_ = im.split(); im = Image.merge("RGB", [x.point(lambda v, m=m: min(255, int(v * m))) for x, m in zip((r, g_, b_), mul)])
    return I.vignette(im, vig)

def render_frame(t):
    i = max(bisect.bisect_right([x[0] for x in SHOTS], t) - 1, 0); st, S_, nm = SHOTS[i]
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else G["total"]; f = F_(t, st, en); CUR[0] = f
    a = S_["a"]; b = S_["b"] or (a[0], a[1], a[2] * 1.06); q = ease(f.p)
    cam = Cam(*(a[j] + (b[j] - a[j]) * q for j in range(3)))
    if S_["set"] in SETS: sf, c = frame_start(bake(SETS[S_["set"]], blur=S_["blur"], sat=1.05, bright=1.03), cam)
    else:
        sf = surf(W, H); c = cairo.Context(sf); c.save(); cam.apply(c)
        if S_["set"]: S_["set"](c, f)
    heads = {}
    for fx in S_["fx"]:
        if getattr(fx, "behind", False): fx(f, c)
    for it in sorted(S_["cast"], key=lambda z: z[2]):
        who, x, yf, Hs, pose = (list(it) + [None, None])[:5]; ch = CAST[who]; Hs = Hs or HT[who]
        p = dict(pose or {}); p.setdefault("blink", blink(who, t))
        m = talking(SPEAK.get(who, who), t)
        if m: p["mouth"] = max(p.get("mouth", 0), m)
        if callable(p.get("x")): x = p["x"](f)
        if p.get("walk"):                                   # run/walk cycle: legs ±, arms opposite, bob
            ph = math.sin(t * 2 * math.pi * p["walk"]); p.setdefault("ll", (.45 * ph, .1)); p.setdefault("rl", (-.45 * ph, .1))
            p.setdefault("la", (-.35 * ph - .1, .3)); p.setdefault("ra", (-.35 * ph + .1, -.3)); p["bob"] = p.get("bob", 0) - abs(ph) * Hs * .015
        if p.get("sit") and not p.get("nochair"):          # every sitter gets a seat (owner error list: no sitting on air)
            hy = yf + .127 * Hs - .36 * Hs; cw = Hs * .34
            box_ = lambda X_, Y_, w_, h_, col: (rrect(c, X_, Y_, w_, h_, 6), fill_line(c, C(col), 2.5))
            box_(x - cw / 2, hy - Hs * .42, cw, Hs * .44, "4a6ab0"); box_(x - cw * .6, hy - 6, cw * 1.2, Hs * .05, "3a5aa0")
            for sx in (-1, 1): box_(x + sx * cw * .5 - 7, hy + Hs * .04, 14, yf - hy - Hs * .04, "5a5f6a")
        draw_char(c, ch, x, yf, Hs, p, t); heads[who] = (x, yf - Hs * (1.06 if not p.get("sit") else .94))
    for fx in S_["fx"]:
        if not getattr(fx, "behind", False): fx(f, c)
    c.restore(); c.save()
    for l in G["lines"]:                                   # bubble for the dialogue line on screen
        if l["who"] and l["who"] in heads and l["t0"] - .1 <= t <= l["t1"] + .25 and l["who"] not in ("CROWD",):
            hx, hy = heads[l["who"]]; sx = (hx - cam.cx) * cam.z + W / 2; sy = (hy - cam.cy) * cam.z + H / 2
            ws = _wi[l["id"]]; shown = sum(1 for w_ in ws if t >= w_[0] - .05); tin = (t - max(l["t0"] - .1, st)) * FPS
            bx = clamp(sx + (200 if sx < W * .55 else -200), 330, W - 330); by = clamp(sy - 140, 110, H * .45)
            bubble(c, TX[l["id"]], shown, bx, by, (sx, sy - 10), tin, size=36, maxw=560)
    for p_ in S_["post"]: p_(f, c)
    c.restore()
    return grade(to_pil(sf).convert("RGB"), S_["grade"])

def load_shots(mods=("gsh_a", "gsh_b", "gsh_c", "gsh_d")):
    import importlib
    for m in mods:
        try: importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m: raise
    SHOTS.sort(key=lambda x: x[0]); fix_short()

MIN_SHOT = 1.2
def fix_short(verbose=False):
    """real timing puts some anchors <1.2 s apart: borrow time from the previous shot, else the next, else drop the shot"""
    end = lambda k: SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
    k = 0
    while k < len(SHOTS):
        d = end(k) - SHOTS[k][0]
        if d < MIN_SHOT:
            need = MIN_SHOT - d
            if k > 0 and SHOTS[k][0] - need - SHOTS[k - 1][0] >= 1.5: SHOTS[k][0] -= need; how = "earlier"
            elif k + 1 < len(SHOTS) and end(k + 1) - (SHOTS[k + 1][0] + need) >= 1.5: SHOTS[k + 1][0] += need; how = "next later"
            else: how = "dropped"; nm = SHOTS.pop(k)[2]
            if verbose: print(f"  short {SHOTS[k][2] if how != 'dropped' else nm}: {d:.2f}s -> {how}")
            if how == "dropped": continue
        k += 1

def _job(args):
    a, b = args; os.makedirs(f"{O}/frames", exist_ok=True)
    if not SHOTS: load_shots()
    for i in range(a, b):
        p = f"{O}/frames/{i:05d}.jpg"
        if os.path.exists(p) and os.path.getsize(p) > 5000 and "force" not in sys.argv: continue
        render_frame(i / FPS).save(p, quality=90)
    return b - a

if __name__ == "__main__":
    import gcore as _g; _g.load_shots(); SHOTS = _g.SHOTS; render_frame = _g.render_frame; _job = _g._job; cmd = sys.argv[1]
    if cmd == "list":
        for k, (st, s_, nm) in enumerate(SHOTS): print(f"{k:3d} {st:7.2f} {nm}")
    elif cmd == "sheet":                                   # sheet <from> <to> [out] : one mid frame per shot, 4 wide
        a, b_ = int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4] if len(sys.argv) > 4 else f"{O}/sheet.jpg"; ims = []
        for k in range(a, min(b_, len(SHOTS))):
            st = SHOTS[k][0]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
            im = render_frame(st + (en - st) * .6).resize((400, 225)); ims.append((k, SHOTS[k][2], im))
        from PIL import ImageDraw
        sh = Image.new("RGB", (1600, 245 * ((len(ims) + 3) // 4)), "white"); d = ImageDraw.Draw(sh)
        for j, (k, nm, im) in enumerate(ims): sh.paste(im, ((j % 4) * 400, (j // 4) * 245)); d.text(((j % 4) * 400 + 4, (j // 4) * 245 + 227), f"{k} {nm}", fill=(0, 0, 0))
        sh.save(out, quality=82)
    elif cmd == "render":
        n = int(G["total"] * FPS); SP = int(os.environ.get("SP", "6"))
        with Pool(SP) as pool:
            for _ in pool.imap_unordered(_job, [(x, min(x + 30, n)) for x in range(0, n, 30)]): pass
        print("frames done", n)
