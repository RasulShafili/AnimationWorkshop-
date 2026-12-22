"""Checks and sheets of la_moves_extra / la_fx_extra. One process, each part well under a minute:

    ulimit -v 1500000; python3 test_la_extra.py moves [name ..] | pairs [name ..] | fx [name ..] | ob [name ..] | misc | maps | index | all
    python3 test_la_extra.py strip jog:BEN jog_talk:OMAR:-1        (7 frames each -> /tmp/lx_strip.jpg)
    python3 test_la_extra.py pstrip carry_heavy:BEN+DAD:-1          (pairs)
    python3 test_la_extra.py sheet moves|pairs|fx|studio|stop|...       (writes sheets/extra_*.jpg)
"""
import json
import math
import re
import sys
import time

import test_la_cast as T
from test_la_cast import FAILS, HERE, K, cairo, grid, ok, surf
import la_acting as A
import la_moves as M
import la_fx as fx
import la_objects as ob
import la_fx_extra as XF
import la_moves_extra as X

FX_DEMO = {   # name: (group, x, y, size, kwargs, (t0, t1, t2)) on the 800 x 600 card of test_la_fx
    "fountain": ("extra", 400, 520, 330, {}, (0, .4, 1.3)),
    "hang_drops": ("extra", 400, 300, 420, {}, (0, 1.2, 2.9)),
    "hang_dust": ("extra", 0, 0, 600, dict(width=800, n=60), (0, 1.1, 3.4)),
    "hot_soles": ("extra", 400, 430, 190, {}, (0, .4, .9)),
    "run_line": ("extra", 80, 330, 12, dict(path_=((0, 0), (160, -90), (330, 60), (480, -60), (640, 40))), (.3, .8, 1.6)),
    "heal_pulse": ("extra", 400, 330, 170, {}, (0, .35, .7)),
    "heal_run": ("extra", 90, 330, 26, dict(path_=[(90, 380), (190, 300), (300, 330), (400, 400), (520, 330), (640, 300), (720, 380)]), (.35, .8, 1.5)),
    "heal_done": ("extra", 400, 540, 430, {}, (.3, .65, 1.)),
    "light_line": ("extra", 60, 330, 9, dict(path_=[(60, 420), (200, 380), (330, 250), (470, 230), (600, 330), (740, 300)]), (.5, 1., 1.9)),
    "eyelid": ("extra", 0, 0, 600, dict(width=800), (.12, .25, .6)),
    "ink_blot": ("extra", 0, 0, 600, dict(width=800), (.2, .4, .9)),
    "gold_ripple": ("extra", 0, 0, 600, dict(width=800), (.25, .45, .65)),
    "eye_insert": ("extra", 0, 0, 600, dict(width=800, inside=lambda c, r: M.draw(c, "glide", "BEN", 0, r * .35, .2, 1, r / 200, travel=False)), (.05, .14, .6)),
    "tink": ("extra", 400, 300, 190, {}, (.05, .15, .35)),
    "wind_trail": ("extra", 640, 250, 330, dict(kind="both"), (0, .8, 1.7)),
    "paper_burst": ("extra", 400, 540, 480, {}, (.3, .9, 1.8)),
    "glass_shard": ("extra", 400, 300, 420, {}, (0, 1.2, 3.)),
    "glass_roof": ("extra", 0, 0, 230, dict(width=800, frame="4a5568", fall=420., n=130), (.35, 1.0, 1.35)),
    "glass_rain": ("extra", 400, 520, 130, dict(width=700, rows_=2, step=80), (.15, .5, 1.6)),
    "ink_drip": ("extra", 400, 200, 130, dict(width=400, n=4), (0, .6, 1.3)),
    "light_beam": ("extra", 120, 300, 760, {}, (.2, 1.2, 4.3)),
    "cast_pop": ("extra", 400, 280, 230, dict(fall=250.), (.1, .4, .8)),
    "snore": ("extra", 300, 400, 90, {}, (0, .8, 1.7)),
}
GRADES = {"stop_grade", "stop_wave"}                             # grade what is already painted: own test


def _names(a, pool):
    return [n for n in pool if not a or n in a]


def t_moves(a=()):
    """7 builds, both facings, rig rules, no joint jumps, planted feet (the rules of test_la_cast.t_moves)"""
    M.FACE_OK.update(X.FACE_OK)
    T_moves_core(_names(a, X.NEW))


def T_moves_core(names):
    for n in names:
        mv, hits = M.MOVES[n], {}
        for who, ds, us in (("BEN", (1, -1), (0., .17, .34, .5, .67, .83, 1.)), *((w, (1, -1), (.12, .45, .8)) for w in T.BUILDS)):
            for d in ds:
                for u in us:
                    for b in T.one_move(M, n, who, d, u * mv.dur)[2]:
                        k = b.split()[0]
                        hits.setdefault(k, []).append(f"{who}{'+' if d > 0 else '-'}{u * mv.dur:.2f} {b[len(k):].strip()}")
        prev, jump, slide = None, 0., 0.
        for i in range(int(min(max(mv.dur, 1.2), 3.2) * 30)):
            p, r, _ = T.one_move(M, n, "BEN", 1, i / 30)
            tr = p.get("travel", 0.) if mv.travel else 0.
            ox, oy = p.get("_off", (0., 0.))
            pts = {k + s: ((r[k][s][0]) / r["h"] + tr + ox, r[k][s][1] / r["h"] + oy) for k in ("hands", "ankles", "knees") for s in "lr"}
            pts["head"] = (r["head"][0] / r["h"] + tr + ox, r["head"][1] / r["h"] + oy)
            if prev:
                q, st = prev
                k = max(pts, key=lambda k: math.dist(pts[k], q[k]))
                lim = X.FAST.get(n, .21)
                if math.dist(pts[k], q[k]) > lim and math.dist(pts[k], q[k]) > jump:
                    jump = math.dist(pts[k], q[k]); hits["JUMP"] = [f"{k} {jump:.2f}H at {i / 30:.2f}s"]
                for s in set(st) & set(p.get("stance", ())):
                    dx = abs(pts["ankles" + s][0] - q["ankles" + s][0])
                    if dx > max(.004, slide):
                        slide = dx; hits["FOOT_SLIDE"] = [f"{dx:.3f}H/frame at {i / 30:.2f}s"]
            prev = pts, p.get("stance", ())
        if mv.loop and not mv.travel:                            # a loop has no seam (moves that turn or sway slowly included)
            a_, b_ = (M.probe("BEN", 0., 0., M.pose(n, t, 1, "BEN"), t, 1.) for t in (.013, .013 + mv.dur))
            e = max(math.dist(a_[k][s], b_[k][s]) for k in ("hands", "ankles") for s in "lr") / a_["h"]
            ok(e < .02 or n in X.FREE_LOOP, f"{n}: loop seam {e:.3f}H after {mv.dur:.2f}s")
        for k, v in hits.items():
            if k not in X.WAIVE.get(n, ()):
                ok(False, f"{n}: {k} x{len(v)}: {', '.join(v[:4])}")
    print(len(names), "moves")


CASTS = (None, ("MOM", "LROSIE"), ("TANK", "MIA"), ("BEN", "DAD"), ("OMAR", "DAD"), ("LBEN", "GRANNY"), ("ROSIE", "BEN"), ("BEN", "OMAR"))


def t_pairs(a=()):
    """hands meet, nobody's face covered, elbows, feet; both facings; then frame by frame without jumps"""
    s, c = surf(8, 8)
    c.rectangle(0, 0, 0, 0); c.clip()
    names = _names(a, X.NEW_PAIRS)
    face, hair = K._anime_face, K._draw_hair
    K._anime_face = K._draw_hair = lambda *q: None
    try:
        for n in names:
            pr, hits, seen = A.PAIRS[n], {}, 0
            for who in CASTS if pr.anyone else (None,):
                for d in (1, -1):
                    for u in (0., .25, .45, .7, 1.):
                        try:
                            r = A.pair(c, n, 0, 0, u * pr.dur, d, .5, who=who)
                        except ValueError as err:
                            ok(who and "too small" in str(err), f"pair {n}: {err}")
                            break
                        seen += 1
                        seats = [(-900, 900, r[w]["hip"][1]) for w in r["order"] if (r[w]["pose"].get("seat_contact") or r[w]["pose"].get("sit"))]
                        for b in A.check(r, seats):
                            k = b.split(": ")[1].split()[0]
                            if k not in X.WAIVE.get(n, ()):
                                hits.setdefault(k, []).append(f"{'/'.join(who or pr.who)}{'+' if d > 0 else '-'}{u * pr.dur:.2f} {b}")
            for k, v in hits.items():
                ok(False, f"pair {n}: {k} x{len(v)} of {seen}: {' | '.join(v[:3])}")
            prev, worst = None, (0., "")
            for i in range(int(pr.dur * 30) + 1):
                r = A.pair(c, n, 0, 0, i / 30, 1, .5)
                pts = {f"{w}.{k}.{b}": (q, r[w]["h"]) for w in r["order"] for k in ("hands", "ankles", "knees") for b, q in r[w][k].items()}
                pts.update({f"{w}.head": (r[w]["head"][:2], r[w]["h"]) for w in r["order"]})
                if prev:
                    worst = max(worst, max((math.dist(v[0], prev[k][0]) / v[1], f"{k} at {i / 30:.2f}s") for k, v in pts.items()))
                prev = pts
            ok(worst[0] < X.FAST.get(n, .24), f"pair {n}: {worst[1]} jumps {worst[0]:.2f}H")
    finally:
        K._anime_face, K._draw_hair = face, hair
    print(len(names), "pairs")


def _tfx():
    import test_la_fx as F
    F.DEMO.update(FX_DEMO)
    return F


def t_fx(a=()):
    F = _tfx()
    ns = _names(a, [n for n in XF.NEW_FX if n not in GRADES])
    for n in ns:
        if ok(n in FX_DEMO, f"{n}: no demo"):
            for b in F.check(n):
                ok(False, b)
    print(len(ns), "effects")


def t_ob(a=()):
    F = _tfx()
    F.OB_STATE.update(OB_STATE)
    ns = _names(a, XF.NEW_OB)
    for n in ns:
        for b in F.ob_check(n):
            ok(False, b)
    print(len(ns), "objects")


OB_STATE = {}


def t_misc():
    """grades, painters and crowds"""
    import numpy as np
    px = T.pixels
    s, c = surf(200, 200, "e2504a")
    fx.stop_grade(c, 0, 0, 0, 200, width=200)
    a = px(s)[100, 100]
    s2, c2 = surf(200, 200, "ffffff")
    XF.tint(c2, lambda c: (c.set_source_rgb(*K.C("e2504a")), c.rectangle(0, 0, 200, 200), c.fill()))
    b = px(s2)[100, 100]
    ok(abs(a - b).max() <= 3, f"stop_grade {a} and tint {b} differ")
    ok(a.max() - a.min() < 60, f"the stopped world is still colourful: {a}")
    s, c = surf(200, 200, "e2504a")
    fx.stop_wave(c, 0, 0, .6, 200, width=200)
    ok(abs(px(s)[100, 100] - a).max() <= 3, "stop_wave does not end in stop_grade")
    s, c = surf(200, 200, "e2504a")
    fx.stop_wave(c, 0, 0, .6, 200, width=200, back=True)
    ok(abs(px(s)[100, 100] - px(surf(8, 8, "e2504a")[0])[0, 0]).max() <= 2, "stop_wave back leaves a grade")
    q = X.FrozenCrowd(A.rows(0, 600, 100, 300, 3, 6, 90, 150), "panic", 3)
    ok(len({p["who"] for p in q.people}) == 18, "FrozenCrowd repeats people")
    s, c = surf(600, 330)
    q.draw(c); a1 = px(s).copy()
    s, c = surf(600, 330)
    q.draw(c); ok((a1 == px(s)).all(), "FrozenCrowd is not deterministic")
    for n in X.MISC:
        n(ok)
    for d in (-1,1):
        for t in (0.,.1,.25,.43):
            r = M.draw(c,"ride_bucking","BEN",280,290,t,d,.55,props=True)
            g = ob.where("ink_bike",280,290,.46*r["h"],d=d,t=t)
            ok(math.dist(r["hip"],g["saddle"]) < .025*r["h"], "bike lost saddle")
            ok(math.dist(r["hands"][X.lead(d)[0]],g["bars"]) < .045*r["h"], "bike lost bars")
            crowd = X.umbrella_crowd(c,[("ROSIE",160,280,"935574"),("OMAR",335,280,"ecba55")],t,.5,d)
            for name in ("hospital_bed","laundry_cart","trolley"):
                r,g = X.push_rolling(c,name,"OMAR",280,290,t,d,.55)
                goal = g["left" if name=="hospital_bed" else "handle"]
                for hand in r["hands"].values():
                    ok(math.dist(hand,goal)<.03*r["h"],f"{name} lost handle")
            ok(len(crowd)==2, "missing umbrella holder")
    print("misc done")


# ------------------------------------------------------------------ library maps
def _known():
    out = set()
    for n in M.MOVES:
        out.add("M:" + n)
    for n in A.PAIRS:
        out.add("A:" + n)
    for n in fx.REG:
        out.add("fx:" + n)
    for n in (*ob.REG, *ob.COMP):
        out.add("ob:" + n)
    for mod, pre in ((X, "X:"), (XF, "XF:")):
        out |= {pre + n for n in vars(mod) if not n.startswith("_")}
    out |= {"K:cast"}
    out.update("K:"+k for k in K.OUTFITS)
    return out


def t_maps():
    """write the status column of longform25/*/library_map.md from the live registries"""
    import sets_lib as SL
    known, films = _known(), HERE.parent
    miss_all = {}
    for f in ("lastplace", "nolook", "drawn", "healer"):
        p = films / f / "library_map.md"
        out, n, bad = [], [0, 0, 0], []
        for ln in p.read_text().splitlines():
            q = ln.split(" | ")
            if ln.startswith("| ") and len(q) == 4 and q[3] != "status |":
                names = re.findall(r"`((?:M|A|fx|ob|K|set|X|XF):[^` ]+)`?", q[2])
                gone = [w for w in names if not (w in known or w.startswith("set:") and SL.parse(w[4:])[0] in SL.NAMES)]
                st = "build in the film" if not names else "MISSING " + ", ".join(gone) if gone else "nearest only" if "nearest" in q[2] else "ready"
                n[0 if st == "ready" else 1 if gone else 2] += 1
                bad += gone
                ln = " | ".join((*q[:3], st + " |"))
            out.append(ln)
        p.write_text("\n".join(out) + "\n")
        miss_all[f] = bad
        ok(not bad, f"{f}: unresolved names {bad}")
        print(f"{f}: ready {n[0]}, missing {n[1]}, nearest/film {n[2]}", "| missing:", " ".join(dict.fromkeys(bad)))
    return miss_all


def t_index():
    first = lambda f: " ".join((f.__doc__ or "").split())
    import la_status as ST
    F = _tfx()
    out = dict(about="la_moves_extra + la_fx_extra. Written by test_la_extra.py index; do not edit. Import both modules, then M.draw / A.pair / fx.* / ob.*",
               moves={n: dict(**ST.fields("move", n), tags=M.MOVES[n].tags.split(), loop=M.MOVES[n].loop, dur=round(M.MOVES[n].dur, 2), travel=M.MOVES[n].travel, air=M.MOVES[n].air, seat=M.MOVES[n].seat,
                              hands=M.MOVES[n].hands, note=first(M.MOVES[n].fn)) for n in X.NEW},
               pairs={n: dict(**ST.fields("pair", n), tags=A.PAIRS[n].tags.split(), who=A.PAIRS[n].who, dur=A.PAIRS[n].dur, loop=A.PAIRS[n].loop, any_two=A.PAIRS[n].anyone, note=first(A.PAIRS[n].fn)) for n in X.NEW_PAIRS},
               effects={n: {**ST.fields("fx", n), **{k: v for k, v in fx.REG[n].items() if k != "fn"}} for n in XF.NEW_FX},
               objects={n: {**ST.fields("object", n), **{k: v for k, v in ob.REG[n].items() if k != "fn"}} for n in XF.NEW_OB})
    (HERE / "la_extra_index.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print("la_extra_index.json", {k: len(v) for k, v in out.items() if isinstance(v, dict)})


# ------------------------------------------------------------------ pictures
def s_strip(names, pairs=False):
    it, n = [], 7
    for nm in names:
        nm, w, d = (nm.split(":") + ["", "1"][nm.count(":"):])[:3] if ":" in nm else (nm, "", "1")
        if pairs:
            pr = A.PAIRS[nm]
            who = tuple(w.split("+")) if w else None
            for k in range(n):
                t = pr.dur * k / (n - 1)
                s = .6 * min(1, 1.6 / max(hm for hm in (M.hm(q) for q in who or pr.who)))
                it.append((f"{nm} {t:.2f}", lambda c, x, y, nm=nm, t=t, who=who, d=int(d), s=s: A.pair(c, nm, x, y - X.LIFT.get(nm, 0) * .5, t, d, s, who=who, props=True)))
            continue
        w = w or "BEN"
        mv = M.MOVES[nm]
        for k in range(n):
            t = mv.dur * k / (n - 1) if not mv.loop else mv.dur * k / n
            it.append((f"{nm} {t:.2f}", lambda c, x, y, nm=nm, t=t, w=w, d=int(d), mv=mv: M.draw(
                c, nm, w, x, y - X.LIFT.get(nm, 0), t, d, (.45 if nm in X.LIFT else .68) * 1.45 / M.hm(w), props=True, travel=False if mv.travel and nm not in X.PATH else None)))
    grid("/tmp/lx_strip.jpg", it, n, 228, 300)


def overview(name, items, cols, cw, ch):
    """Fit the whole pose, including travel and props, inside its overview cell."""
    def fit(fn):
        def draw(c,x,y):
            surf = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
            fn(cairo.Context(surf),0,0)
            left,top,w,h = surf.ink_extents()
            k = min(1,(cw-14)/w,(ch-44)/h)
            c.save()
            c.translate(x-k*(left+w/2),y-k*(top+h))
            c.scale(k,k)
            c.set_source_surface(surf,0,0)
            c.paint()
            c.restore()
        return draw
    grid(name,[(label,fit(fn)) for label,fn in items],cols,cw,ch)


SHEETS = {}


def sheet(fn):
    SHEETS[fn.__name__[2:]] = fn
    return fn


@sheet
def s_moves():
    who = ("BEN", "OMAR", "ROSIE", "MIA", "DAD", "TANK", "JUNE", "GRANNY")
    per = 33
    for pg in range(0, len(X.NEW), per):
        it = []
        for i, n in enumerate(X.NEW[pg:pg + per]):
            mv = M.MOVES[n]
            w = mv.best[0] if mv.best else who[(i + pg // per) % 8]
            d = 1 if i % 2 == 0 else -1
            s = (.40 if mv.seat == "bed" or n in X.LIFT else .60) * min(1, 1.55 / M.hm(w))
            it.append((f"{n} {w}", lambda c, x, y, n=n, w=w, d=d, s=s, mv=mv: M.draw(c, n, w, x, y - X.LIFT.get(n, 0), mv.dur * X.AT.get(n, .42), d, s, props=True, travel=None if n in X.PATH else False)))
        overview(f"extra_moves_{pg // per + 1}.jpg", it, 11, 145, 300)


@sheet
def s_pairs():
    it = []
    for n in X.NEW_PAIRS:
        pr = A.PAIRS[n]
        for who, d in ((None, 1), (X.ALT.get(n), -1)):
            if who or d == 1:
                s = .55 * min(1, 1.5 / max(M.hm(w) for w in who or pr.who))
                it.append((f"{n} {'+'.join(who or pr.who)}", lambda c, x, y, n=n, who=who, d=d, s=s, pr=pr: A.pair(c, n, x, y - X.LIFT.get(n, 0), pr.dur * X.AT.get(n, .5), d, s, who=who, props=True)))
    overview("extra_pairs.jpg", it, 4, 340, 320)


@sheet
def s_fx():
    F = _tfx()
    from PIL import Image
    ns = [n for n in XF.NEW_FX if n not in GRADES]
    for part in range(0, len(ns), 6):
        F.sheets_dir = None
        rows = ns[part:part + 6]
        out = Image.new("RGB", (1600, len(rows) * 300), "white")
        for r, n in enumerate(rows):
            ts = FX_DEMO[n][5]
            for k, (t, ni) in enumerate([(ts[0], 0), (ts[1], 0), (ts[2], 0), (ts[1], 1)]):
                a = F.draw(n, t, ni)
                sf = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, F.GW, F.GH)
                fx.text(cairo.Context(sf), f"{n}  t={t}" + ("  night" if ni else ""), 14, 28, 30, "ffffff" if ni else "22202e", anchor="l")
                sf.flush()
                out.paste(F.rgbim(a).resize((398, 298), Image.LANCZOS), (k * 400, r * 300))
        p = HERE / "sheets" / f"extra_fx_{part // 6 + 1}.jpg"
        out.save(p, quality=84); print(p.name)


def plate(key, x0, y0, w, h, scale=1.):
    """(surface, context in plate px) of a region of a library set"""
    import sets_lib as SL
    im = SL.bake(key).crop((x0, y0, x0 + w, y0 + h)).convert("RGBA")
    if scale != 1:
        im = im.resize((int(w * scale), int(h * scale)))
    raw = bytearray(im.tobytes("raw", "BGRA"))
    s = cairo.ImageSurface.create_for_data(raw, cairo.FORMAT_ARGB32, im.width, im.height)
    c = cairo.Context(s); c.scale(scale, scale); c.translate(-x0, -y0)
    return s, c, SL


def panels(name, w, h, cols, fns):
    """sheet of bigger pictures: fns = [(label, fn(c, w, h))]"""
    s, c = surf(cols * w, -(-len(fns) // cols) * h)
    for i, (lab, fn) in enumerate(fns):
        x, y = i % cols * w, i // cols * h
        c.save(); c.rectangle(x, y, w - 3, h - 3); c.clip(); c.translate(x, y)
        fn(c, w - 3, h - 3)
        c.restore(); c.save(); c.translate(x, y)
        fx.text(c, lab, 10, 16, 17, "22202e", anchor="l", halo="ffffff", hw=4); c.restore()
    T.save(s, name)


@sheet
def s_stop():
    """the stopped street: people between the frozen, before / stopped / snap back"""
    s0, _, SL = plate("city_street", 300, 330, 1700, 1000, .47)
    spots = [dict(x=x, y=y, h=SL.hs_at("city_street", y) / 1.71 * 1.45) for x, y in ((560, 880), (800, 960), (1330, 900), (1560, 1010), (1800, 930), (430, 1090), (1700, 1180))]
    q = X.FrozenCrowd(spots, "street", 4)

    def shot(k, t, wave=None):
        def f(c, w, h):
            c.set_source_surface(s0, 0, 0); c.paint()
            c.scale(.47, .47); c.translate(-300, -330)
            if wave is None:
                fx.stop_grade(c, 300, 330, 0, 1000, width=1700, k=k)
            Q = A.Queue(c)
            Q.add(q.row_items(c, k))
            sc = SL.ppm("city_street", 1050) / K.PPM
            Q.at(1050, lambda: M.draw(c, "jog_talk", "BEN", 1080, 1050, t, 1, sc))
            Q.flush()
            if wave is None and k:
                fx.hang_dust(c, 300, 330, t, 1000, width=1700)
        return f
    panels("extra_stop.jpg", 800, 470, 2, [("colour", shot(0, 0)), ("stopped, Ben jogs", shot(1, .2)), ("stopped", shot(1, .5)), ("k = .4 (snap back)", shot(.4, .7))])


@sheet
def s_chain():
    ppl = ["BEN", "ROSIE", "X31:teen", "X12:adult:m:chef", "KAI", "LBEN", "X40:adult", "OMAR"]

    def chain(t, night, **kw):
        def f(c, w, h):
            c.set_source_rgb(*K.C("2f3f63" if night else "a9cf8a")); c.paint()
            ch = X.hand_chain(c, ppl, 52, h - 60, .3, .39, **kw)
            X.chain_glow(c, ch, t / 1.5 * 1.35)
            fx.heal_run(c, 0, 0, t, 11, path_=ch["path"], dur=1.5)
        return f

    def pr(n, d, who=None, t=1.1):
        def f(c, w, h):
            c.set_source_rgb(*K.C("dfe6da")); c.paint()
            r = A.pair(c, n, w / 2, h - 50, t, d, .88, who=who)
            fx.heal_pulse(c, *r["hit"], t, 70)
            fx.heal_run(c, 0, 0, t - .5, 13, path_=r["path"])
        return f
    panels("extra_chain.jpg", 800, 430, 2, [
        ("hand_chain, light at .5 s", chain(.5, 0)), ("1.1 s, night", chain(1.1, 1)),
        ("sit / kneel / stand", chain(.9, 0, stance=["kneel", "stand", "sit", "stand", "sit", "stand", "kneel", "stand"])),
        ("stairs", chain(.9, 0, floors=[260, 278, 296, 314, 332, 350, 368, 386])),
        ("heal_hand", pr("heal_hand", 1)), ("heal_shin", pr("heal_shin", 1)), ("heal_hand GRANNY", pr("heal_hand", -1, ("BEN", "GRANNY"))), ("heal_shin MIA", pr("heal_shin", -1, ("BEN", "MIA")))])


@sheet
def s_ink():
    def bg(c, h):
        c.set_source_rgb(*K.C("cfd9e2")); c.paint(); c.set_source_rgb(*K.C("a9b7a0")); c.rectangle(0, h - 60, 900, 90); c.fill()

    def two(c, w, h):
        bg(c, h)
        M.draw(c, "talk", "OMAR", 90, h - 40, .4, 1, .62)
        X.omar_two(c, "talk", 250, h - 40, .4, -1, .62)
        X.omar_two(c, "proud", 410, h - 40, .4, -1, .62, tape=1.)

    def many(c, w, h):
        bg(c, h)
        for i, (n, q) in enumerate((("wave", "MIA"), ("run", "BEN"), ("cower", "TANK"), ("walk", "GRANNY"))):
            X.ink_draw(c, n, q, 80 + 130 * i, h - 40, .3, 1, .62, travel=False)

    def pl(t):
        def f(c, w, h):
            c.set_source_rgb(*K.C("b98a5a")); c.paint()
            c.save(); c.transform(cairo.Matrix(1, 0, -.25, .55, 60, h - 150)); c.set_source_rgb(1, 1, .97); c.rectangle(20, -90, 330, 220); c.fill(); c.restore()
            man = lambda q: X.ink_draw(q, "wave", "OMAR2", 0, 0, .3, 1, .62)
            XF.peel(c, man, t, 390, h - 40, page=(190, h - 90, .55))
        return f

    def tr(t):
        def f(c, w, h):
            bg(c, h)
            XF.tear(c, lambda q: X.omar_two(q, "wave", 0, 0, .3, 1, .66), t, w / 2, h - 40)
        return f
    panels("extra_ink.jpg", 533, 330, 3, [("OMAR + omar_two + tape", two), ("ink_draw", many)] + [(f"peel {t}", pl(t)) for t in (-1, .35, .6, .85, 1.1, 1.3, 1.6)] + [(f"tear {t}", tr(t)) for t in (.15, .7, 1.5)])


@sheet
def s_fly():
    import sets_lib as SL
    s0, _, _ = plate("city_street:night", 0, 0, 2400, 700, .33)

    def sky(c):
        c.set_source_surface(s0, 0, -40); c.paint(); c.set_source_rgba(.08, .12, .28, .45); c.paint()

    def P(n, t, d=1, who=None, s=.72, **kw):
        def f(c, w, h):
            sky(c)
            A.pair(c, n, w / 2, h - 50, t, d, s, who=who, **kw)
        return f

    def crowd(st):
        def f(c, w, h):
            sky(c)
            A.Audience(A.rows(20, 510, 130, 300, 3, (9, 8, 7), 110, 160), seed=4, sit=st != "flap_slow", bench="9a6a45" if st != "flap_slow" else None).draw(c, 1.2, st)
        return f

    def hang(c, w, h):
        sky(c)
        c.set_source_rgb(.8, .65, .4); c.set_line_width(4); c.move_to(266, 0); c.line_to(266, 330); c.stroke()
        for t, x in ((.3, 266),):
            xx, f = X.hang_at("ROSIE", x, 70, 1, .72, t)
            p = X.mask_arm(M.pose("hang_rope", t, 1, "ROSIE"), .8, 1, "ROSIE", "l")
            M.draw(c, "hang_rope", "ROSIE", xx, f, t, 1, .72, p=p)
    panels("extra_fly.jpg", 533, 330, 3, [
        ("fly_hands", P("fly_hands", .3, mask=True)), ("fly_hands L", P("fly_hands", 2., -1)), ("fly_carry child", P("fly_carry", .5)),
        ("fly_carry KAI, eyes shut", P("fly_carry", .5, -1, ("BEN", "KAI"), .6, shut=True)), ("air_catch .5", P("air_catch", .5, s=.6)), ("air_catch .8", P("air_catch", .8, s=.6)),
        ("air_catch 1.2", P("air_catch", 1.2, s=.6)), ("hang_rope + mask_arm", hang)] + [(st, crowd(st)) for st in ("look_up", "eyes_shut", "flap", "flap_slow")])


@sheet
def s_carry():
    """the rescue in the stopped hall"""
    def bg(c, w, h):
        c.set_source_rgb(*K.C("cfe3d6")); c.paint(); c.set_source_rgb(*K.C("8fc27a")); c.rectangle(0, h - 95, w, 95); c.fill()

    def P(n, t, d=1, who=None, s=.61, **kw):
        def f(c, w, h):
            bg(c, w, h)
            fx.stop_grade(c, 0, 0, 0, h, width=w)
            A.pair(c, n, w / 2, h - 45, t, d, s, who=who, **kw)
        return f

    def row(c, w, h):
        bg(c, w, h); fx.stop_grade(c, 0, 0, 0, h, width=w)
        for i, q in enumerate(("MOM", "KAI", "X4:adult", "GRANNY", "LBEN")):
            X.frozen(c, lambda c: M.draw(c, "chair_pose", q, 60 + 95 * i, h - 60, 0., 1, .62))
    panels("extra_carry.jpg", 533, 330, 3, [
        ("carry_heavy", P("carry_heavy", .2)), ("carry_heavy BEN+DAD", P("carry_heavy", .5, -1, ("BEN", "DAD"))), ("carry_under", P("carry_under", .2)),
        ("carry_under a child", P("carry_under", .5, -1, ("BEN", "LROSIE"))), ("hand_slap .75", P("hand_slap", .75)), ("chair_pose row", row)])


@sheet
def s_glass():
    q = X.FrozenCrowd(A.rows(0, 800, 285, 400, 3, (12, 10, 8), 92, 140), "seat_gasp", 3)
    aud = A.Audience(A.rows(0, 800, 285, 400, 3, (12, 10, 8), 92, 140), 3, people=[p["who"] for p in q.people])

    def hall(t, stop=0., rain=None, night=1):
        def f(c, w, h):
            c.set_source_rgb(*K.C("4a5580")); c.paint()
            empty = rain is not None
            if stop:
                aud.people, keep = [], aud.people
                aud.draw(c, 0.); aud.people = keep
                q.draw(c, 0.)
            else:
                keep = aud.people
                aud.people = [] if empty else keep
                aud.draw(c, t, "gasp" if t > .1 else "cheer"); aud.people = keep
            fx.glass_roof(c, 0, 0, t, 170, width=w, frame="39415f", fall=520, night=night, at_=(.5, .6))
            if stop:
                fx.stop_grade(c, 0, 0, 0, h, width=w)
                fx.glass_shard(c, 560, 235, .8, 120)
                fx.stop_grade(c, 0, 0, 0, 1, width=1)
                M.draw(c, "jog_look", "BEN", 560, h - 14, .3, 1, .52)
                fx.hang_dust(c, 0, 0, .7, h, width=w)
            if empty:
                fx.glass_rain(c, w / 2, h - 50, rain, 70, width=w, rows_=3, step=50, night=night)
        return f
    panels("extra_glass.jpg", 800, 470, 2, [("cracks .45", hall(.45)), ("STOPPED at 1.12", hall(1.12, 1)), ("glass_rain .3, empty seats", hall(2.6, rain=.3)), ("1.6", hall(3.6, rain=1.6))])


@sheet
def s_creatures():
    P = lambda n, m, dy=30, **kw: lambda c, w, h: (c.set_source_rgb(*K.C(kw.get("bg", "c9d6df"))), c.paint(), c.set_source_rgb(*K.C("a5b59c")), c.rectangle(0, h - dy, w, dy), c.fill(),
                                                    ob.REG[n]["fn"](c, w / 2 + kw.get("dx", 0), h - dy + kw.get("up", 0), m, at=kw.get("at", "base"), **kw.get("q", {})))
    it = [("ink_cat " + v, P("ink_cat", 470, q=dict(view=v, t=.2))) for v in ("sit", "wave", "walk", "stretch")]
    it += [("ink_sandwich", P("ink_sandwich", 1000, q=dict(t=.1))), ("ink_pony", P("ink_pony", 175)), ("ink_bike", P("ink_bike", 190, q=dict(t=.12))), ("ink_bike brake", P("ink_bike", 190, q=dict(speed=0., brake=1.))),
           ("ink_knight", P("ink_knight", 165)), ("dragon_small", P("dragon_small", 105)), ("ink_whale", P("ink_whale", 36, 70, dx=15, q=dict(sing=1., t=.6))), ("ink_bridge", P("ink_bridge", 6., 60, q=dict(step=.2))),
           ("dragon_head -1", P("dragon_head", 75, 10, up=-25, q=dict(open_=.4))), ("0", P("dragon_head", 75, 10, up=-25, q=dict(brow=0., open_=0.))), ("+1 sorry", P("dragon_head", 75, 10, up=-25, q=dict(brow=1., open_=0., wet=1., t=.9))), ("ink_moon", P("ink_moon", 28, 10, up=-10, bg="24305c", q=dict(glow_=1.)))]
    panels("extra_creatures.jpg", 400, 300, 4, it)

    def tower(brow, wet, op, tod):
        def f(c, w, h):
            c.set_source_rgb(*K.C("26305a" if tod else "b9d3e6")); c.paint(); c.set_source_rgb(*K.C("1d2f4e" if tod else "5b9ab5")); c.rectangle(0, h - 60, w, 60); c.fill()
            m, x, y = 18., w * .45, h - 40
            q = dict(brow=brow, wet=wet, open_=op, t=.4)
            ob.ink_dragon(c, x, y, m, layer="back", night=tod * .3, **q)
            g = ob.lighthouse(c, x, y, m, night=tod)
            fx.light_beam(c, *g["lamp"], .6, 500, night=tod)
            ob.ink_dragon(c, x, y, m, layer="front", night=tod * .3, **q)
        return f

    def hands(c, w, h):
        c.set_source_rgb(*K.C("26305a")); c.paint()
        ob.dragon_head(c, w / 2, 235, 75, brow=1., open_=0., wet=1., t=.3, look=(0, -.9), night=.3)
        g = ob.dragon_hands(c, w / 2, h - 30, 95, layer="back", night=.3)
        x, y = g["palm"]
        M.draw(c, "sit_floor", "ROSIE", x, y + 8, .3, 1, 95 / K.PPM, outfit="windbreaker", wear=dict(top="f2c230"))
        ob.dragon_hands(c, w / 2, h - 30, 95, layer="front", night=.3)
    panels("extra_dragon.jpg", 533, 560, 3, [("ink_dragon", tower(-1, 0, .5, 1)), ("day, sorry", tower(1, .5, 0, 0)), ("dragon_hands + head", hands)])


def _objs(name, rows, cw=228, ch=230, cols=7):
    """rows = [(object, m, kw)]"""
    it = []
    for n, m, kw in rows:
        g = ob.REG[n]["group"]
        it.append((n + "".join(f" {k}={v}" for k, v in kw.items() if k in ("view", "open_", "layer", "bite", "torn", "threads"))[:18], lambda c, x, y, n=n, m=m, kw=kw: ob.REG[n]["fn"](c, x, y - kw.get("_up", 0), m, at="base", **{k: v for k, v in kw.items() if k != "_up"})))
    grid(name, it, cols, cw, ch)


@sheet
def s_hospital():
    _objs("extra_ob_hospital.jpg", [("wheelchair", 190, {}), ("hospital_bed", 98, dict(quilt="7fb6a4", up=.6)), ("laundry_cart", 180, {}), ("puppet_booth", 87, dict(t=.2, talk=1)), ("monitor", 125, dict(t=.4)), ("monitor", 125, dict(t=.4, alarm=1.)), ("crutch", 150, {}),
        ("wool_glove", 720, {}), ("wool_glove", 720, dict(fingers=5)), ("sock_puppet", 410, dict(mask=True)), ("soup_pot", 300, dict(t=.3)), ("gold_ladle", 290, {}), ("parrot", 245, dict(tag="DO YOU DO CARS?", _up=50)), ("plaster", 1150, {})])

    def ch(t):
        def f(c, x, y):
            r = A.pair(c, "push_wheelchair", x - 70, y, t, 1, .40, gait="run", over2=None)
        return f

    def worn(c, x, y):
        r = M.draw(c, "idle", "X4:adult", x - 45, y, .3, 1, .5); X.leg_cast(c, r, "r"); X.race_number(c, r, 412); 
        r = M.draw(c, "sit_cross", "MIA", x + 60, y, .3, -1, .55); X.foil_blanket(c, r, -1, .4)

    def kn(c, x, y):
        r = M.draw(c, "knit", "ROSIE", x, y, .3, 1, .6, props=True); X.knitting(c, r, 1, .3)

    def lm(c, x, y):
        r = M.draw(c, "limp", "KAI", x, y, .4, 1, .6, travel=False); X.with_crutch(c, r, 1)

    def spl(c, x, y):
        r = M.draw(c, "lie_back", "X23:adult", x + 12, y, .4, 1, .39); X.leg_cast(c, r, "r", splint=True)
    grid("extra_hospital.jpg", [("push_wheelchair run", ch(.3)), ("push_wheelchair L", lambda c, x, y: A.pair(c, "push_wheelchair", x + 50, y, .3, -1, .40, who=("OMAR", "GRANNY"), gait="walk")),
        ("catch_head .5", lambda c, x, y: A.pair(c, "catch_head", x, y, .5, 1, .34)), ("catch_head 1.4", lambda c, x, y: A.pair(c, "catch_head", x, y, 1.4, 1, .34)), ("hold_up", lambda c, x, y: X.hold_up(c, x, y, .3, .62)),
        ("cast, number, foil", worn), ("knit", kn), ("limp + crutch", lm), ("splint", spl), ("faint", lambda c, x, y: M.draw(c, "faint", "TEACHER", x - 78, y, .7, 1, .40)), ("slide_down", lambda c, x, y: M.draw(c, "slide_down", "BEN", x, y, 1.6, 1, .7)),
        ("drum", lambda c, x, y: M.draw(c, "drum", "LBEN", x, y, .2, 1, .66)), ("glove_teeth .4", lambda c, x, y: M.draw(c, "glove_teeth", "BEN", x, y, .4, 1, .7)), ("conduct", lambda c, x, y: M.draw(c, "conduct", "OMAR", x, y, .3, 1, .7))], 7, 228, 330)


@sheet
def s_raceprops():
    _objs("extra_raceprops.jpg", [(n,m,{}) for n,m in zip("trolley pram wall_clock card_medal baton sneakers road_sign banana hot_dog radio sandwich".split(), [175,155,450,410,530,380,110,690,710,600,800])] + [("sandwich",800,dict(bite=1))],cols=6)

@sheet
def s_festival():
    _objs("extra_festival.jpg", [
        ("hot_air_balloon",13,{}),("hot_air_balloon",13,dict(torn=1)),("big_umbrella",88,{}),
        ("big_umbrella",135,dict(open_=.3)),("cloud",69,{}),("mini_cam",1700,{}),
        ("sleep_mask",530,{}),("sleep_mask",530,dict(view="back")),("plate",510,{}),
        ("cat",340,{}),("cat",340,dict(mask=True)),("rope",280,dict(h=.62,threads=1))],cols=6)

@sheet
def s_studio():
    _objs("extra_studio.jpg", [(n,m,{}) for n,m in zip("pen sketchbook tide_pole popcorn mop gold_frame".split(), [950,470,42,710,125,160])] + [("sketchbook",470,dict(view="black")),("mop",125,dict(view="broom"))],cols=4)

@sheet
def s_drawn_moves():
    items = []
    for n in ("ride_bucking","wade","mop","broom_draw","hold_ladder","umbrellas"):
        for d,t in [(1,.08),(-1,.32)]:
            def paint(c,x,y,n=n,d=d,t=t):
                if n=="umbrellas":
                    X.umbrella_crowd(c,[("MIA",x-60,y,"e66655"),("OMAR",x+62,y,"578e73")],t*3,.34,d)
                elif n=="hold_ladder":
                    A.pair(c,n,x,y,t*7,d,.45)
                else:
                    M.draw(c,n,"BEN",x,y,t,d,.54,props=True,travel=False)
            items.append((n,paint))
    grid("extra_drawn_moves.jpg",items,4,320,312)

@sheet
def s_small():
    _objs("extra_small.jpg", [(n,m,{}) for n,m in zip("tea_cup last_ribbon hurdle mattress birthday_cake cafe_chair piano kite swing".split(), [900,550,156,100,600,184,124,113,76])] + [("cafe_chair",204,dict(view="stool")),("piano",97,dict(open_=1)),("swing",76,dict(ang=.23))],cols=6)

@sheet
def s_inserts():
    _objs("extra_inserts.jpg", [(n,m,{}) for n,m in zip("bowl spoon tripod oxygen_mask paper_bag headband nightcap pacifier aerial cinema_ticket tape_roll".split(), [810,860,130,568,290,400,231,1530,129,1090,1020])] + [("bowl",810,dict(view="pudding"))],cols=6)

@sheet
def s_rolling():
    items=[]
    for n in ("trolley","laundry_cart","bed_ride"):
        for d in (1,-1):
            def draw(c,x,y,n=n,d=d):
                if n=="bed_ride":
                    A.pair(c,n,x,y,.35,d,.51)
                else:
                    X.push_rolling(c,n,"BEN",x,y,.35,d,.51)
            items.append((n,draw))
    overview("extra_rolling.jpg",items,3,435,345)

def main():
    """several parts in one process, separated by + : moves yawn + pairs heal_shin + fx + sheet fx"""
    line = " ".join(sys.argv[1:]) or "all"
    parts = [q.split() for q in line.split(" + ")]
    for q in parts:
        part(q)
    sys.exit(1 if FAILS else 0)


def part(a):
    t0 = time.time()
    cmd, rest = a[0], a[1:]
    if cmd == "strip":
        return s_strip(rest)
    if cmd == "pstrip":
        return s_strip(rest, True)
    if cmd == "sheet":
        for n in rest or SHEETS:
            SHEETS[n]()
        return
    run = dict(moves=lambda: t_moves(rest), pairs=lambda: t_pairs(rest), fx=lambda: t_fx(rest), ob=lambda: t_ob(rest), misc=t_misc, maps=t_maps, index=t_index)
    for k in run if cmd == "all" else (cmd,):
        run[k]()
    print(f"{len(FAILS)} failures so far, {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
