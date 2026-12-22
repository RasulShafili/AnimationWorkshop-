"""Checks and gallery sheets of la_cast / la_moves / la_acting. Each part runs alone in well under a minute, one process:

    ulimit -v 1500000; python3 test_la_cast.py cast | moves0 | moves1 | acting | pairs | film | index        (checks; exit 1 on a failure)
    ulimit -v 1500000; python3 test_la_cast.py sheet cast|extras|outfits|moves1..4|pairs|crowd     (writes sheets/*.jpg)
    python3 test_la_cast.py strip walk:TANK sit_down eat:OMAR:-1      (7 frames of each move -> /tmp/la_strip.jpg)
"""
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cairo                                               # noqa: E402
import la_cast as K                                        # noqa: E402

SHEETS = HERE / "sheets"
FAILS = []


def ok(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL", msg)
    return bool(cond)


def surf(w, h, bg="e9efe6"):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(w), int(h))
    c = cairo.Context(s)
    c.set_source_rgb(*K.C(bg)); c.paint()
    return s, c


def pixels(s):
    import numpy as np
    s.flush()
    return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), -1, 4)[:, :, :3].astype(int)


def save(s, name):
    from PIL import Image
    s.flush()
    im = Image.frombuffer("RGB", (s.get_width(), s.get_height()), bytes(s.get_data()), "raw", "BGRX", s.get_stride())
    im.save(SHEETS / name, quality=86)
    print("sheets/" + name, im.size, f"{(SHEETS / name).stat().st_size // 1024} KB")


def grid(name, items, cols, cw, ch):
    """items = [(label, fn(c, x_mid, floor))]"""
    s, c = surf(cols * cw, -(-len(items) // cols) * ch)
    for i, (lab, fn) in enumerate(items):
        x, y = i % cols * cw, i // cols * ch
        c.save(); c.rectangle(x, y, cw, ch); c.clip()
        c.set_source_rgb(*K.C("dfe6da" if (i % cols + i // cols) % 2 else "e9efe6")); c.paint()
        c.translate(x, y)
        c.set_source_rgb(.72, .77, .70); c.rectangle(0, ch - 34, cw, 1.5); c.fill()
        fn(c, cw / 2, ch - 34)
        c.set_source_rgb(.15, .15, .2); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(12)
        c.move_to(6, ch - 9); c.show_text(lab); c.restore()
    assert s.get_width() <= 1600, s.get_width()
    save(s, name)


# ------------------------------------------------------------------ cast
def t_cast():
    parity()
    seen = []
    for n in range(120):                                    # extras: stable, distinct, never blue, voice = drawn gender
        w = K.extra(n)
        s = K.CAST[w]
        ok(not K.is_blue(s["top"]), f"{w} wears blue")
        ok(K.voice(w)["gender"] == ("m" if s["male"] else "f"), f"{w} voice")
        ok(K._make_extra(w) == s, f"{w} is not reproducible")
        seen.append((s["hair"], s["hair_col"], s["skin"], s["top"], s["costume"]))
    ok(len(set(seen)) == 120, f"only {len(set(seen))}/120 extras are distinct")
    ok(len(set(K.crowd(40, 5))) == 40, "crowd() repeats somebody")
    tones = {K.CAST[w]["skin"] for w in K.crowd(12, 1)}
    ok(len(tones) >= 6, f"a crowd of 12 has only {len(tones)} skin tones")
    try:
        K.spec("OMAR", None, top="2879dc"); ok(False, "Omar was allowed to wear blue")
    except ValueError:
        pass
    # cape in an updraft: never higher than the head top + never a flat board
    s, c = surf(16, 16)
    for who in ("BLAZE", "ROSIE", "BEN"):
        for vy in (2., 5., 9.):
            for face in (-.9, 0., .9):
                for k in range(6):
                    r = K.draw(c, who, 300, 600, dict(face=face, _mq_air=True, _vel=(0., vy)), k * .13, cape=True)
                    H, tip = r["h"], r["cape"][-1]
                    mid = tip[len(tip) // 2]
                    ang = math.degrees(math.atan2(r["collar"][1] - mid[1], abs(mid[0] - r["collar"][0])))
                    ok(ang < 62, f"{who} cape stands up {ang:.0f} deg (vy {vy}, face {face})")
    r = K.draw(c, "BLAZE", 300, 600, dict(sit=True), 0.)
    ok("cape" not in r, "a sitter wears the cape through the seat")


def parity():
    """same pixels as rankzero for Ben, Omar, Rosie, Blaze (skipped where the film folder is not on this machine)."""
    rz = HERE.parent / "rankzero"
    if not (rz / "rz_moves.py").exists():
        print("parity skipped: rankzero is not here")
        return
    sys.path.insert(0, str(rz))
    import rz_cast as R
    import rz_moves as RM
    import numpy as np
    for who in ("BEN", "OMAR", "ROSIE", "BLAZE"):
        for mv, t, d, v in (("talk", .4, 1, "front"), ("run", .3, -1, "front"), ("cheer", .2, 1, "front"), ("idle", 0., 1, "back")):
            p = RM.MOVES[mv].fn(t, d=d, who=who)
            p["glow"] = 0.                                  # rankzero's lie-detector earlobes are a film power
            (sa, ca), (sb, cb) = surf(420, 520), surf(420, 520)
            R.draw(ca, who, 210, 470, dict(p), t, 1.05, v)
            K.draw(cb, who, 210, 470, dict(p), t, 1.05, v, cape=True if R.CAST[who].get("cape") else None)
            df = np.abs(pixels(sa) - pixels(sb)).max(2)
            n = int((df > 8).sum())
            ok(n <= 12, f"parity {who} {mv} {v}: {n} px differ")
            print(f"parity {who:6s}{mv:6s}{v:6s} max diff {df.max():3d}, pixels over 8/255: {n}")


def s_cast():
    it = []
    for w in K.NAMED:
        def f(c, x, y, w=w):
            K.draw(c, w, x - 58, y, dict(motion_yaw=.5), .3, .66, emo="smile", cape=True if w in ("BLAZE", "ROSIE", "LROSIE") else None)
            K.draw(c, w, x + 58, y, dict(motion_yaw=-1.0), .3, .66)
        it.append((f"{w}  {K.CAST[w]['body']['height']:.2f} m", f))
    grid("cast_named.jpg", it, 7, 228, 350)


def s_extras():
    it = []
    for i in range(48):
        w = K.extra(i)
        s = K.CAST[w]
        it.append((f"X{i} {s['age']} {s['gender']}", lambda c, x, y, w=w, i=i: K.draw(
            c, w, x, y, dict(motion_yaw=(.5, -.6, 0.2)[i % 3]), .3, .5, emo=("smile", "neutral", "happy", "confident")[i % 4])))
    grid("cast_extras.jpg", it, 12, 133, 270)


def s_outfits():
    it = []
    for i, o in enumerate(K.OUTFITS):
        w = ("OMAR", "ROSIE", "MIA", "DAD", "JUNE", "TANK")[i % 6]
        it.append((f"{w} {o}", lambda c, x, y, w=w, o=o: K.draw(c, w, x, y, dict(motion_yaw=.4), .3, .58, outfit=o)))
    for v in ("front", "back"):
        for w, k in (("BEN", dict(hat="cap")), ("BEN", dict(hat="beanie", scarf=True)), ("OMAR", dict(hat="party")), ("ROSIE", dict(hat="crown")),
                     ("BEN", dict(headphones=True)), ("MIA", dict(pack="c0563a")), ("JUNE", dict(shades=True)), ("BEN", dict(cape=True))):
            it.append((f"{w} {' '.join(k)}" + (" back" if v == "back" else ""),
                       lambda c, x, y, w=w, k=k, v=v: K.draw(c, w, x, y, dict(motion_yaw=-.7), .3, .58, v, **k)))
    grid("cast_outfits.jpg", it, 11, 145, 300)


# ------------------------------------------------------------------ moves
BUILDS = ("OMAR", "ROSIE", "DAD", "TANK", "GRANNY", "LROSIE")


def rel(r, q):
    return (q[0] - r["x"]) / r["h"], (q[1] - r["floor"]) / r["h"]


def one_move(M, name, who, d, t):
    p = M.pose(name, t, d, who)
    r = M.probe(who, 0., 0., p, t, 1.)
    bad = M.rig_issues(r, p, name in M.FACE_OK)
    if not p.get("_rot"):
        for lab, q in (p.get("reach") or {}).items():
            e = math.dist(rel(r, r["hands"][lab]), q)
            if e > .065:
                bad.append(f"MISSES_REACH {lab} {e:.2f}")
    return p, r, bad


def t_moves(part=None):
    """every move: 7 builds, both facings, rig rules; BEN frame by frame: no joint jump, planted feet stay planted."""
    import la_moves as M
    names = list(M.MOVES)
    if part is not None:
        names = names[part::2]
    for n in names:
        mv, hits = M.MOVES[n], {}
        for who, ds, us in (("BEN", (1, -1), (0., .17, .34, .5, .67, .83, 1.)), *((w, (1,), (.12, .45, .8)) for w in BUILDS)):
            for d in ds:
                for u in us:
                    for b in one_move(M, n, who, d, u * mv.dur)[2]:
                        k = b.split()[0]
                        hits.setdefault(k, []).append(f"{who}{'+' if d > 0 else '-'}{u * mv.dur:.2f} {b[len(k):].strip()}")
        prev, jump, slide = None, 0., 0.
        for i in range(int(min(max(mv.dur, 1.2), 2.6) * 30)):
            p, r, _ = one_move(M, n, "BEN", 1, i / 30)
            tr = p.get("travel", 0.) if mv.travel else 0.
            ox, oy = p.get("_off", (0., 0.))
            pts = {k + s: ((r[k][s][0]) / r["h"] + tr + ox, r[k][s][1] / r["h"] + oy) for k in ("hands", "ankles", "knees") for s in "lr"}
            pts["head"] = (r["head"][0] / r["h"] + tr + ox, r["head"][1] / r["h"] + oy)
            if prev:
                q, st = prev
                k = max(pts, key=lambda k: math.dist(pts[k], q[k]))
                if math.dist(pts[k], q[k]) > (.26 if n == "sprint" else .21) and math.dist(pts[k], q[k]) > jump:
                    jump = math.dist(pts[k], q[k]); hits["JUMP"] = [f"{k} {jump:.2f}H at {i / 30:.2f}s"]
                for s in set(st) & set(p.get("stance", ())):
                    dx = abs(pts["ankles" + s][0] - q["ankles" + s][0])
                    if dx > max(.004, slide):
                        slide = dx; hits["FOOT_SLIDE"] = [f"{dx:.3f}H/frame at {i / 30:.2f}s"]
            prev = pts, p.get("stance", ())
        for k, v in hits.items():
            ok(False, f"{n}: {k} x{len(v)}: {', '.join(v[:4])}")
    if part in (None, 0):
        for q, want in (("walk", "walk"), ("sad sit", "sad_sit"), ("throw ball", "throw"), ("phone call", "phone_call"), ("sleep", "sleep"), ("laugh point", "laugh_at"), ("car", "drive")):
            ok((M.find(q, pairs=False) or [None])[0] == want, f"find({q!r}) -> {M.find(q, pairs=False)[:3]}")
        s, c = surf(60, 60)
        try:
            M.draw(c, "sit", "BEN", 30, 50, 0., scale=.1)
            ok(False, "a sitter without a seat was accepted")
        except ValueError:
            pass


def t_pairs():
    """every pair frame by frame with its own cast: no hand, foot or head jumps; two hug and carry casts more"""
    import la_acting as A
    s, c = surf(8, 8)
    c.rectangle(0, 0, 0, 0); c.clip()
    face, K._anime_face = K._anime_face, lambda *a: None               # geometry only
    hair, K._draw_hair = K._draw_hair, lambda *a: None
    runs = [(n, None) for n in A.PAIRS] + [("hug", ("DAD", "LROSIE")), ("comfort", ("MOM", "LBEN")), ("help_up", ("COACH", "MIA"))]
    for n, who in runs:
        prev, worst = None, (0., "")
        for i in range(int(A.PAIRS[n].dur * 30) + 1):
            r = A.pair(c, n, 0, 0, i / 30, 1, .5, who=who)
            pts = {f"{w}.{k}.{b}": (q, r[w]["h"]) for w in r["order"] for k in ("hands", "ankles", "knees") for b, q in r[w][k].items()}
            pts.update({f"{w}.head": (r[w]["head"][:2], r[w]["h"]) for w in r["order"]})
            if prev:
                worst = max(worst, max((math.dist(v[0], prev[k][0]) / v[1], f"{k} at {i / 30:.2f}s") for k, v in pts.items()))
            prev = pts
        lim = .60 if n in ("swoop_grab", "catch_hug", "castle_fall", "wrist_catch") else .24      # real flying / falling speed
        ok(worst[0] < lim, f"pair {n} {who or ''}: {worst[1]} jumps {worst[0]:.2f}H")
    K._anime_face, K._draw_hair = face, hair


def t_acting():
    """pairs on several builds and both facings: hands meet, nobody's face covered, elbows, feet; walkers, holds, seats, crowd"""
    import la_acting as A
    import la_moves as M
    s, c = surf(64, 64)
    c.rectangle(0, 0, 0, 0); c.clip()
    casts = (None, ("MOM", "LROSIE"), ("TANK", "MIA"), ("OMAR", "DAD"), ("LBEN", "GRANNY"))
    for n, pr in A.PAIRS.items():
        hits = {}
        for who in casts if pr.anyone else (None,):
            for d in (1, -1):
                for u in (0., .25, .45, .7, 1.):
                    try:
                        r = A.pair(c, n, 0, 0, u * pr.dur, d, .5, who=who, props=True)
                    except ValueError as err:                         # a child cannot carry a grown-up
                        ok(who and "too small" in str(err), f"pair {n}: {err}")
                        break
                    seats = [(-900, 900, r[w]["hip"][1]) for w in r["order"] if (r[w]["pose"].get("seat_contact") or r[w]["pose"].get("sit"))]
                    for b in A.check(r, seats):
                        hits.setdefault(b.split(": ")[1].split()[0], []).append(f"{'/'.join(who or pr.who)}{'+' if d > 0 else '-'}{u * pr.dur:.2f} {b}")
        for k, v in hits.items():
            ok(False, f"pair {n}: {k} x{len(v)}: {' | '.join(v[:3])}")
    for g in ("walk", "run", "sad_walk", "sneak", "carry"):          # feet locked, exact arrival, no jump at start and stop
        for x0, x1 in ((100, 700), (700, 100)):
            w = A.Walk("BEN", x0, x1, .8, .3, g)
            ok(abs(w.at(w.t1 + .01)[0] - x1) < 1 and abs(w.at(w.t1 - 1e-4)[0] - x1) < 2, f"Walk {g} does not arrive")
            prev = None
            for i in range(int((w.t1 + .4) * 30)):
                x, p, mov = w.at(i / 30)
                r = M.probe("BEN", x, 0., p, 0., .8)
                pts = [r["hands"]["l"], r["hands"]["r"], r["ankles"]["l"], r["ankles"]["r"]]
                if prev:
                    j = max(math.dist(a, b) for a, b in zip(pts, prev[0])) / r["h"]
                    ok(j < .27, f"Walk {g} jumps {j:.2f}H at {i / 30:.2f}s")
                    for q in set(p.get("stance", ())) & set(prev[1]) if w.t0 + .2 < i / 30 < w.t1 - .2 else ():
                        dx = abs(r["ankles"][q][0] - prev[2][q][0]) / r["h"]
                        ok(dx < .006, f"Walk {g} slides {dx:.3f}H at {i / 30:.2f}")
                prev = pts, p.get("stance", ()), r["ankles"]
    h, prev = A.Hold.of("OMAR"), None                                 # the same thing at the same height in two shots
    for sc, mv in ((.6, "idle"), (1.3, "walk")):
        p, (cx, cy) = h.pose(M.pose(mv, .2, 1, "OMAR"), "OMAR", 0, 0, sc)
        r = M.probe("OMAR", 0, 0, p, 0, sc)
        ok(all(math.dist(q, (cx, cy)) < .30 * M.ppm(sc) for q in r["hands"].values()), f"Hold {mv}: hands are not on the object")
        hm_ = -cy / M.ppm(sc)
        ok(prev is None or abs(hm_ - prev) < .04, f"Hold height changes over the cut {prev} {hm_:.2f}")
        prev = hm_
    a = M.draw(c, "table", "BEN", 0, 0, 0., seat=(100, -50), scale=.5)
    ok(not A.check([a]), f"seated BEN: {A.check([a])}")
    b = dict(a, seat=None)
    ok(any("SEAT_MISSING" in q for q in A.check([b])), "a sitter without a seat passes the check")
    far, near = M.draw(c, "idle", "BEN", 0, 0, 0., scale=.5), M.draw(c, "idle", "MIA", 20, 60, 0., scale=.5)
    ok(any("WRONG_LAYER" in q for q in A.check([near, far])), "wrong paint order passes the check")
    ok(any("OUTSIDE_RADIUS" in q for q in A.check([far], radius=(0, 0, 50), effects=[(45, 0, 20)])), "an effect outside its radius passes")
    b = dict(far, arms=[((0, 0), (10, 0), (10, -10), True)] * 2)
    x1, y1, R = far["head"]
    b["arms"] = [((x1 - 2 * R, y1), (x1 - 1.9 * R, y1), (x1 + 2 * R, y1), True)] * 2
    ok(any("ARM_OVER_FACE" in q for q in A.check([far, dict(near, arms=b["arms"])])), "an arm over a face passes the check")
    cam = A.frame([far, dict(near)], "medium")
    ok(all(0 < A.to_screen(cam, q["head"][:2])[i] < (1920, 1080)[i] for q in (far, near) for i in (0, 1)), "frame() loses a head")
    q = A.Queue(c); order = []
    for y in (300, 100, 200):
        q.at(y, lambda y=y: order.append(y))
    q.flush([(150, lambda: order.append(150))])
    ok(order == [100, 150, 200, 300], f"Queue order {order}")
    au = A.Audience(A.rows(0, 60, 20, 60, 3, 6, 40, 60), seed=2)
    ok(len({p["who"] for p in au.people}) == 18, "audience repeats people")
    for t, st in ((0., "watch"), (1., [(0, "watch"), (.5, "gasp")]), (3., [(0, "watch"), (.5, "run")])):
        au.draw(c, t, st)


def t_index():
    """write la_index.json (cast, moves, pairs, states, outfits) and prove that every entry resolves"""
    import json
    import la_acting as A
    import la_moves as M
    import la_status as ST
    page = {n: f"sheets/moves_{i // 33 + 1}.jpg" for i, n in enumerate(M.MOVES)}
    who = lambda w: {k: v for k, v in dict(group=K.CAST[w]["group"], age=K.CAST[w]["age"], gender="m" if K.CAST[w]["male"] else "f", height_m=K.CAST[w]["body"]["height"],
                                           top=K.CAST[w]["top"], voice=K.voice(w), sheet="sheets/cast_named.jpg", **ST.fields("cast", w)).items()}
    first = lambda f: (f.__doc__ or "").strip().split("\n")[0]
    idx = dict(
        about="WhatIfVille cast + moves. Look here first, then K.draw / M.draw / A.pair. Written by test_la_cast.py index; do not edit.",
        cast={w: who(w) for w in K.NAMED},
        extras=dict(status="approved", status_note="crowd: any. SPEAKING woman or girl: give a role with a skirt/dress or take hair pony, longx, puffs, braid, knot, afro; with hair pixie, bowl, wavybob or in a suit she reads as a man (X17 X24 X26 X33)", how='K.extra(n, age, gender, role) or K.crowd(n, seed)', ages=["kid", "teen", "adult", "elder"], roles=sorted(K.OUTFITS), sheet="sheets/cast_extras.jpg"),
        outfits=dict(names=list(K.OUTFITS), wear=list(K.WEAR), sheet="sheets/cast_outfits.jpg"),
        moves={n: {k: v for k, v in dict(tags=m.tags.split(), loop=m.loop, dur=m.dur, travel=m.travel, air=m.air, seat=m.seat, prop=m.prop, hands=m.hands, best=list(m.best),
                                         both_facings=True, who="anybody", note=first(m.fn), sheet=page[n], **ST.fields("move", n)).items() if v not in (None, [], "")} for n, m in M.MOVES.items()},
        pairs={n: {k: v for k, v in dict(tags=p.tags.split(), who=list(p.who), any_two=p.anyone, loop=p.loop, dur=p.dur, travel=p.travel, prop=p.prop, hands=p.hands,
                                         note=p.note or first(p.fn), sheet="sheets/moves_pairs.jpg", **ST.fields("pair", n)).items() if v not in (None, [], "")} for n, p in A.PAIRS.items()},
        crowd=dict(states=sorted(A.STATES), how="A.Audience(A.rows(...), seed).draw(c, t, [(0, 'watch'), (3.2, 'gasp')]); A.group(...)", sheet="sheets/cast_crowd.jpg"),
        framing=dict(sizes=list(A.SIZES), how="cam = A.frame([rigA, rigB], 'medium'); A.bubble_spot(cam, speaker, [others])"))
    f = HERE / "la_index.json"
    f.write_text(json.dumps(idx, indent=1, ensure_ascii=False))
    j = json.loads(f.read_text())
    for sec in ("cast", "moves", "pairs"):
        for n, e in j[sec].items():
            ok((HERE / e["sheet"]).exists(), f"{n}: {e['sheet']} is missing")
    ok(all(n in M.MOVES for n in j["moves"]) and all(n in K.CAST for n in j["cast"]), "index names do not resolve")
    ok(M.find("hug")[0] == "hug" and "high_five" in M.find("celebrate") and M.find("hand over gift")[0] == "hand_over", "find() misses the pairs")
    print("la_index.json", f.stat().st_size // 1024, "KB:", *(f"{len(j[s])} {s}" for s in ("cast", "moves", "pairs")))


def t_film():
    """the way a film uses it: sitters, a walker and a pair on a sets_lib plate, recorded by the real ifn/motionqa.
    Look at /tmp/la_film.jpg: shoes on the floor in front of the sofa, nobody floats, the pair stands in front."""
    from types import SimpleNamespace as NS
    sys.path.insert(0, str(HERE.parent / "ifn"))
    import la_acting as A
    import la_moves as M
    import motionqa as Q
    import sets_lib as SL
    Q.install(None)
    key, shot = "living_room", NS(id="t1", stage="living_room", action="a", line={}, start=0, stop=60, wide=False)
    w = A.Walk("OMAR", 300, 900, **{"scale": A.on_floor(SL, key, 0, 1250)["scale"]}, t0=.1)

    def cast(t):
        out = []
        for who, seat, mv in (("BEN", "sofa_l", "sofa"), ("ROSIE", "sofa_r", "sad_sofa"), ("GRANNY", "armchair", "sofa")):
            kw = A.on_seat(SL, key, seat, who)
            out.append((A.seat_y(who, kw), lambda c, kw=kw, who=who, mv=mv: M.draw(c, mv, who, t=t, **kw)))
        out.append((1250, lambda c: w.draw(c, 1250, t)))
        out.append((1300, lambda c: A.pair(c, "hand_over", 1850, 1300, t % 1.5, 1, A.on_floor(SL, key, 0, 1300)["scale"], who=("MIA", "TANK"), props=True)))
        return out
    recs = []
    for f in range(0, 60, 2):
        Q.begin(f, shot)
        c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
        rigs = [fn(c) for _, fn in cast(f / 30)]
        recs.append(Q.end())
        ok(len(recs[-1]["chars"]) == 6, f"motion QA sees {len(recs[-1]['chars'])} people instead of 6 in frame {f}")
        ok(all(len(ch["arms"]) == 2 for ch in recs[-1]["chars"]), "motion QA misses arms")
        bad = A.check(rigs[:4])
        ok(not bad, f"frame {f}: {bad}")
    hits = Q.analyse(recs, [shot], NS(LEADS=("BEN", "OMAR", "ROSIE", "MIA", "TANK", "GRANNY"), ELBOW_BACKWARD=True))
    for h in hits:
        print("motion QA:", h["check"], h["who"], h["frames"], h["detail"])
    ok(not [h for h in hits if h["sev"] == 1 and h["n"] > 1], "motion QA S1 hits")
    SL.paint(key, cast=[(y, A.layer(fn)) for y, fn in cast(.7)]).convert("RGB").resize((1200, 675)).save("/tmp/la_film.jpg")


CHECKS = {"film": t_film, "index": t_index, "cast": t_cast, "acting": t_acting, "pairs": t_pairs, "moves": t_moves, "moves0": lambda: t_moves(0), "moves1": lambda: t_moves(1)}
def s_moves(page, per=33):
    """one frame per move, a different build each time, with its props"""
    import la_moves as M
    who = ("BEN", "OMAR", "ROSIE", "MIA", "DAD", "TANK", "JUNE", "BLAZE")
    names = list(M.MOVES)[page * per:(page + 1) * per]
    it = []
    for i, n in enumerate(names):
        mv = M.MOVES[n]
        w = mv.best[0] if mv.best else who[(i + page) % 8]
        d = 1 if i % 2 == 0 else -1
        s = .40 if mv.seat == "bed" or mv.air or n.startswith("p") and "cart" in n else .60
        s = min(s, s * 1.55 / M.hm(w))
        dx = -d * 16 if mv.prop else 0
        lift = {"bed": 50}.get(mv.seat, 0) + (30 if n in ("cruise", "fly_up", "dive", "tumble", "loop", "swim") else 0)
        it.append((f"{n}  {w} {'R' if d > 0 else 'L'}", lambda c, x, y, n=n, w=w, d=d, s=s, mv=mv, dx=dx, lift=lift: M.draw(
            c, n, w, x + dx, y - lift, mv.dur * (.42 if mv.loop else .55), d, s, props=True, travel=False)))
    grid(f"moves_{page + 1}.jpg", it, 11, 145, 300)


def s_strip(*names):
    """look at moves frame by frame (not a gallery sheet): writes /tmp/la_strip.jpg. Names: walk or walk:TANK or walk:TANK:-1"""
    import la_moves as M
    it, n = [], 7
    for nm in names:
        nm, w, d = (nm.split(":") + ["BEN", "1"][nm.count(":"):])[:3]
        mv = M.MOVES[nm]
        lying = mv.seat == "bed" or nm in ("swim", "cruise", "dive", "loop", "tumble", "fly_up", "fall_land")
        for k in range(n):
            t = mv.dur * k / (n - 1)
            it.append((f"{nm} {t:.2f}", lambda c, x, y, nm=nm, t=t, w=w, d=int(d), mv=mv, a=lying: M.draw(
                c, nm, w, x, y - (80 if a else 0), t, d, (.62 if a else .68) * 1.45 / M.hm(w), props=True, travel=False)))
    grid("/tmp/la_strip.jpg", it, n, 228, 300)


def s_pairs():
    import la_acting as A
    at = {"hug": .99, "comfort": .5, "high_five": .45, "fist_bump": .45, "handshake": .35, "hand_over": .45, "help_up": .6, "swoop_grab": .6, "catch_hug": .5, "arm_wrestle": .75, "wrist_catch": .5, "whisper_to": .3, "castle_fall": .95}
    alt = {"hug": ("DAD", "LROSIE"), "whisper_to": ("ROSIE", "MIA"), "fist_bump": ("TANK", "MIA"), "comfort": ("MOM", "LBEN"), "hold_hands": ("MOM", "LROSIE"), "high_five": ("TANK", "PIP"), "help_up": ("COACH", "MIA"), "collar_grab": ("TANK", "OMAR"), "argue": ("DAD", "MOM"),
           "handshake": ("PARK", "KAI"), "hand_over": ("GRANNY", "LBEN"), "piggyback": ("BEN", "LROSIE"), "carry_arms": ("DAD", "ROSIE")}
    it = []
    for n, pr in list(A.PAIRS.items()):
        for who, d in ((None, 1), (alt.get(n), -1)):
            if who or d == 1:
                s = .42 if not pr.anyone or n in ("argue", "tug_of_war") else .62
                kw = dict(walk=False) if n == "piggyback" else {}
                it.append((f"{n} {'+'.join(who or pr.who)}", lambda c, x, y, n=n, who=who, d=d, s=s, pr=pr, kw=kw: A.pair(
                    c, n, x, y - (90 if n == "wrist_catch" else 0), at.get(n, .5) * pr.dur, d, s * min(1., 1.6 / max(M_(w) for w in who or pr.who)), who=who, props=True, **kw)))
    grid("moves_pairs.jpg", it, 7, 228, 290)


def M_(w):
    return K.CAST[w]["body"]["height"]


def s_crowd():
    """an audience through one cue list, a standing group, a walker, a hold and a framed dialogue"""
    import la_acting as A
    cues = [(0, "watch"), (1., "laugh"), (2.2, "gasp"), (3.4, "cheer"), (4.6, "run")]
    aud = A.Audience(A.rows(20, 510, 120, 270, 3, (9, 8, 7), 95, 140, taper=.12), seed=4)
    it = [(f"Audience t={t}: {A.state_at(cues, t)[0]}", lambda c, x, y, t=t: aud.draw(c, t, cues)) for t in (.7, 1.9, 2.9, 4.2, 5.3)]
    kids = K.crowd(9, 5)

    def grp(c, x, y):
        q = A.Queue(c)
        q.add(A.group(c, kids, 20, 510, y - 70, y, lambda v: .30 + .0012 * (v - y + 70), 1., ("idle", "clap", "talk", "cheer", "laugh")))
        q.flush()
    it.append(("group + Queue", grp))
    w = A.Walk("BEN", 60, 460, .45, .2)
    it.append((f"Walk: {w.t1 - w.t0:.1f} s, 60 -> 460 px", lambda c, x, y: [w.draw(c, y, w.t0 - .1 + k * (w.t1 - w.t0 + .2) / 5) for k in range(6)]))

    def hold(c, x, y):
        import la_moves as M
        h = A.Hold.of("OMAR")
        for xx, s, mv in ((110, .45, "idle"), (330, .80, "walk")):
            p, (cx, cy) = h.pose(M.pose(mv, .25, 1, "OMAR"), "OMAR", xx, y, s)
            r = K.draw(c, "OMAR", xx, y, p, 0., s)
            m = M.ppm(s)
            c.rectangle(cx - .17 * m, cy - .13 * m, .34 * m, .26 * m); c.set_source_rgb(.78, .6, .38); c.fill_preserve(); c.set_source_rgb(.3, .2, .1); c.set_line_width(2); c.stroke()
            for lab in "lr":
                M._hand(c, "OMAR", r, lab)
    it.append(("Hold: same height in both shots", hold))

    def talk(c, x, y):
        import la_moves as M
        cs = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 2, 2))
        ps = {}
        for who, xx, mv, d, o in (("BEN", 300, "talk", 1, 640), ("ROSIE", 640, "idle", -1, 300)):
            p = M.pose(mv, .4, d, who)
            ps[who] = (xx, A.look_at(p, who, xx, 900, 1., (o, 900 + M.legs(who)["head_y"] * 365)), d)
        rigs = [M.probe(w, q[0], 900, q[1], 0., 1.) for w, q in ps.items()]
        cam = A.frame(rigs, "medium")
        k = 530 / 1920
        c.save(); c.translate(0, 0); c.scale(k, k); c.translate(960, 540); c.scale(cam["z"], cam["z"]); c.translate(-cam["cx"], -cam["cy"])
        for w, q in ps.items():
            K.draw(c, w, q[0], 900, q[1], 0., 1.)
        c.restore()
        b = A.bubble_spot(cam, rigs[0], rigs[1:])
        if b:
            c.save(); c.scale(k, k); K.I.rrect(c, b[0] - 260, b[1] - 65, 520, 130, 40); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(5); c.stroke()
            c.move_to(b[0], b[1] + 60); c.line_to(*b[2]); c.stroke(); c.restore()
    it.append(("frame() + look_at() + bubble_spot()", talk))
    grid("cast_crowd.jpg", it, 3, 530, 330)


DRAW = {"pairs": s_pairs, "crowd": s_crowd, **{f"moves{k + 1}": (lambda k=k: s_moves(k)) for k in range(4)}, "cast": s_cast, "extras": s_extras, "outfits": s_outfits}

if __name__ == "__main__":
    t0 = time.time()
    a = sys.argv[1:] or ["cast"]
    if a[0] == "strip":
        s_strip(*a[1:])
    elif a[0] == "sheet":
        for n in a[1:]:
            DRAW[n]()
    else:
        for n in a:
            CHECKS[n]()
    print(f"{'FAILED ' + str(len(FAILS)) if FAILS else 'OK'}  ({time.time() - t0:.0f} s)")
    sys.exit(bool(FAILS))
