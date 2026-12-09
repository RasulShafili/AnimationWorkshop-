"""Invisible film core (IFNation look): rlib sets baked bright + ifnlib characters, speech bubbles, no captions.
X(lid, word, set, cam_a, cam_b, cast, fx, grade, post) registers a shot.
Cast entries accept a dictionary or a legacy (who, x, yf, height, pose) tuple.
Gaits use seconds and walk speed. One-off actions use delay and duration.
Paired actions use role=0 or role=1, and hand_off uses shared anchors.
World effects draw around the cast. Screen effects and dialogue bubbles draw after the camera."""
import os, sys, json, math, bisect, re, cairo, hashlib
from multiprocessing import get_context; Pool = get_context("fork").Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ifn"))
import rlib
from rlib import bake, Cam, frame_start, to_pil, from_pil, surf
from sets import SETS
import isets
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
    "LEO": Ch("LEO", "2f7de1", hair_col="553325", laces="1f5fb5"),
    "THEO": Ch("THEO", "e8842f", head="3a2a24", hair="curly", hair_col="382219"),
    "MIA": Ch("MIA", "a760cb", hair="buns", hair_col="563626"),
    "MOM": Ch("MOM", "cf474d", hair_col="4d3129"),
    "DAD": Ch("DAD", "469257", hair_col="493024"),
    "GRAVES": Ch("GRAVES", "25252b", hair_col="231e1d"),
    "REPORTER": Ch("REPORTER", "a88a63", head="3a2a24", hair="long", hair_col="422820"),
    "HOST": Ch("HOST", "68646b", hair="curly", hair_col="412921"),
    "PUPIL": Ch("PUPIL", "b3a797", head="3a2a24", hair="braids", hair_col="3b2721"),
    "PLAYER": Ch("PLAYER", "eac969", hair="curly", hair_col="403023"),
    "CREW": Ch("CREW", "73777c", hair="cap", hair_col="827967"),
}
HT = dict(LEO=520, THEO=523, MIA=380, MOM=607, DAD=645, GRAVES=648,
          REPORTER=601, HOST=640, BISCUIT=212, PUPIL=511, PLAYER=620, CREW=640)
GAIT = {"walk": I.walk, "run": I.run}
TIMED = {name: getattr(I, name) for name in (
    "sit_down", "stand_up", "pick_up", "put_down", "turn", "jump", "hand_off", "hug")}
LOOPS = {name: getattr(I, name) for name in ("wave", "cry_shake", "laugh_bounce")}


def actor(item, f):
    if isinstance(item, dict):
        p = dict(item)
        who, x = p.pop("who"), p.pop("x")
        yf = p.pop("yf", 1120)
        height = p.pop("height", None)
    else:
        who, x, yf, height, p = item
        p = dict(p or {})
        x = p.pop("x", x)
    x = x(f) if callable(x) else x
    yf = yf(f) if callable(yf) else yf
    h = height or HT[who]
    act = p.pop("act", None)
    elapsed = max(0., f.u - p.pop("delay", 0.))
    if act in GAIT:
        motion = GAIT[act](elapsed, p.pop("speed", 1.), view=p.pop("view", "three_quarter"),
                           facing=p.pop("facing", 1))
        camera_x = p.pop("feet_lock", 0.)
        x = I.feet_lock(motion, h, x, camera_x=camera_x(f) if callable(camera_x) else camera_x)
    elif act in TIMED:
        phase = clamp(elapsed / p.pop("duration", max(.01, f.D)))
        args = p.pop("anchors") if act == "hand_off" else ()
        motion = TIMED[act](phase, *args)
        if act in ("hug", "hand_off"):
            motion = motion[p.pop("role")]
    elif act in LOOPS:
        motion = LOOPS[act](elapsed)
    elif act == "point":
        motion = I.point(p.pop("direction", 1))
    else:
        motion = {}
        if p.get("walk"):  # legacy pose tuples
            motion = I.walk(f.t, p.pop("walk"))
    for key in ("reach", "lean"):
        path = p.pop(f"{key}_path", None)
        if path is not None:
            p[key] = path(f)
    return who, x, yf, h, {**motion, **p}, act


def head_geometry(x, yf, h, p):
    moving = "motion_yaw" in p
    radius = .15 * h * p.get("headk", 1.)
    hx = x + p.get("hx", 0.) + h * (p.get("head_x", 0.) + (p.get("root_x", 0.) if moving else 0.))
    hy = yf + p.get("bob", 0.) + h * ((p.get("root_y", 0.) if moving else 0.) +
                                    (.127 if p.get("sit") else 0.) - 1) + radius
    return hx, hy, radius


def torso_pivot(x, yf, h, p):
    moving = "motion_yaw" in p
    return (x + (h*p.get("root_x", 0.) if moving else 0.),
            yf + p.get("bob", 0.) + h*((p.get("root_y", 0.) if moving else 0.)
                                      + (.127 if p.get("sit") else 0.) - .36))


SHOTS = []; CUR = [None]
def X(lid, word=None, set_=None, a=(1200, 700, 1.), b=None, cast=(), fx=(), grade="day", post=(), n=1, off=0., name=None, blur=1.2, shake=None):
    t0 = (tw(lid, word, n) if lid else 0.) + off
    a = a or (1200, 675, 1.)
    SHOTS.append([t0, dict(lid=lid, set=set_, a=a, b=b, cast=list(cast), fx=list(fx), grade=grade, post=list(post), blur=blur, shake=shake), name or f"{lid}_{word or 0}"])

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

GR = {"midnight": ((1.0, .95, 1.02), .96, .94, 0, .44), "day": (1., 1., 1., 0, .85), "night": ((.78, .84, 1.0), .9, .9, 0, .5), "warm": ((1.06, .97, .86), 1., 1.05, 0, .8),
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
    en = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else shot_end(); f = F_(t, st, en); CUR[0] = f
    a = S_["a"]; b = S_["b"] or (a[0], a[1], a[2] * (1 + min(.15, .03 * f.D))); q = ease(f.p)
    cx, cy, z = (a[j] + (b[j] - a[j]) * q for j in range(3))
    dx, dy = S_["shake"](f) if S_["shake"] else (0, 0)
    cam = Cam(cx+dx, cy+dy, z)
    if S_["set"] in SETS: sf, c = frame_start(bake(SETS[S_["set"]], blur=S_["blur"], sat=1.05, bright=1.03), cam)
    else:
        sf = surf(W, H); c = cairo.Context(sf); c.save(); cam.apply(c)
        if S_["set"]: S_["set"](c, f)
    mouths = {}
    for fx in S_["fx"]:
        if getattr(fx, "behind", False): fx(f, c)
    from gprops import biscuit, costume
    actors = sorted((actor(it, f) for it in S_["cast"]), key=lambda item: item[2])
    leo = next((x for who, x, *_ in actors if who == "LEO"), None)
    f.hands = {}
    for who, x, yf, Hs, p, act in actors:
        if who == "BISCUIT":
            biscuit(c, x, yf, Hs, p.get("dog_pose", "wag"), f.u, 1 if leo is None or leo >= x else -1)
            continue
        ch = p.get("wardrobe", CAST[who])
        p.setdefault("blink", blink(who, t))
        m = talking(who, t)
        if m:
            p["mouth"] = max(p.get("mouth", 0), m)
        if (p.get("sit") or act in ("sit_down", "stand_up")) and not p.get("nochair"):
            animated = act in ("sit_down", "stand_up")
            hy = yf - (I.SEAT_HEIGHT if animated else .233) * Hs
            cx = x - (.133 * Hs if animated else 0)
            isets.chair(c, cx, yf, (yf - hy) / .233)
        hx, hy, radius = head_geometry(x, yf, Hs, p)
        costume(c, who, hx, hy, radius, x, yf, Hs, p, behind=True)
        f.hands[who] = draw_char(c, ch, x, yf, Hs, p, t)
        costume(c, who, hx, hy, radius, x, yf, Hs, p, behind=False)
        yaw = p.get("face_yaw", p.get("motion_yaw"))
        face = clamp(1.28*math.sin(yaw), -1.23, 1.23) if yaw is not None else clamp(p.get("face", 0.), -1., 1.)
        mouth = (hx + math.sin(face * 1.11) * .85 * radius, hy + .46 * radius)
        mouths[who] = I._rotate_at(mouth, torso_pivot(x, yf, Hs, p), p.get("lean", 0.))
    for fx in S_["fx"]:
        if not getattr(fx, "behind", False): fx(f, c)
    c.restore(); c.save()
    for l in G["lines"]:                                   # bubble for the dialogue line on screen
        if l["who"] and l["who"] in mouths and l["t0"] - .1 <= t <= l["t1"] + .25 and l["who"] not in ("CROWD",):
            hx, hy = mouths[l["who"]]; sx = (hx - cam.cx) * cam.z + W / 2; sy = (hy - cam.cy) * cam.z + H / 2
            ws = _wi[l["id"]]; shown = sum(1 for w_ in ws if t >= w_[0] - .05); tin = (t - max(l["t0"] - .1, st)) * FPS
            bx = clamp(sx + (410 if sx < W * .55 else -410), 330, W - 330); by = clamp(sy - 195, 95, H * .45)
            # Counter the bubble pop transform so its tip stays at the lips.
            pop = (.87, .93, .99, 1.03, 1.01, 1.)[min(int(tin), 5)]
            tip = (bx + (sx-bx)/pop, by + (sy-by)/pop)
            bubble(c, TX[l["id"]], shown, bx, by, tip, tin, size=36, maxw=560)
    for p_ in S_["post"]: p_(f, c)
    c.restore()
    return grade(to_pil(sf).convert("RGB"), S_["grade"])

def load_shots(mods=("ish_a", "ish_b", "ish_c", "ish_d")):
    import importlib
    for m in mods:
        try: importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m: raise
    SHOTS.sort(key=lambda x: x[0])

def shot_end():
    last_chapter = SHOTS[-1][1]["lid"][:3]
    return next((line["t0"] for line in G["lines"]
                 if line["id"][:3] > last_chapter), G["total"])


MIN_SHOT = 1.2
def fix_short(verbose=False):
    """real timing puts some anchors <1.2 s apart: borrow time from the previous shot, else the next, else drop the shot"""
    end = lambda k: SHOTS[k + 1][0] if k + 1 < len(SHOTS) else shot_end()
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
            st = SHOTS[k][0]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else shot_end()
            im = render_frame(st + (en - st) * (float(sys.argv[5]) if len(sys.argv) > 5 else .6)).resize((400, 225)); ims.append((k, SHOTS[k][2], im))
        from PIL import ImageDraw
        sh = Image.new("RGB", (1600, 245 * ((len(ims) + 3) // 4)), "white"); d = ImageDraw.Draw(sh)
        for j, (k, nm, im) in enumerate(ims): sh.paste(im, ((j % 4) * 400, (j // 4) * 245)); d.text(((j % 4) * 400 + 4, (j // 4) * 245 + 227), f"{k} {nm}", fill=(0, 0, 0))
        sh.save(out, quality=82)
    elif cmd == "render":
        n = int(_g.shot_end() * FPS); SP = int(os.environ.get("SP", "6"))
        with Pool(SP) as pool:
            for _ in pool.imap_unordered(_job, [(x, min(x + 30, n)) for x in range(0, n, 30)]): pass
        print("frames done", n)
