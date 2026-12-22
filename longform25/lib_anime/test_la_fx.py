"""Tests + sheets for la_fx. python3 test_la_fx.py [group|name ...]  numeric checks (seconds)
python3 test_la_fx.py sheet [group|name ...]     sheets/fx_<group>.jpg: 3 times on a day set + 1 night cell per effect
python3 test_la_fx.py obj | obsheet [name] | compsheet [name]    the same for la_objects
python3 test_la_fx.py index                      la_fx_index.json
python3 test_la_fx.py all                        everything"""
import json
import sys
from math import pi, sin, cos
from pathlib import Path

import cairo
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import la_fx as fx  # noqa: E402

STEPPED = ("electric", "focus_lines")          # redrawn in steps on purpose
GW, GH, GY = 800, 600, 500          # test cell in world px, floor line


def path_demo(t):
    return 400 + 230 * cos(t * 1.7), 260 + 120 * sin(t * 2.3)


DEMO = {   # name: (group, x, y, size, kwargs, times)
    "flame": ("fire", 400, 500, 260, {}, (0, .3, .9)),
    "fire_ground": ("fire", 400, 500, 170, dict(width=640), (0, .3, .9)),
    "fire_ring": ("fire", 400, 470, 270, dict(h=100), (0, .3, .9)),
    "fire_column": ("fire", 400, 500, 370, dict(width=.3), (0, .3, .9)),
    "fire_tornado": ("fire", 400, 510, 390, {}, (0, .5, 1.3)),
    "fireball": ("fire", 520, 280, 60, {}, (0, .2, .5)),
    "fireball_throw": ("fire", 180, 300, 38, dict(to=(610, 330), arc=30), (.35, .8, 1.15)),
    "burst": ("fire", 400, 290, 170, {}, (.05, .2, .45)),
    "smoke_puff": ("smoke", 400, 500, 420, {}, (.1, .35, .75)),
    "smoke_column": ("smoke", 330, 500, 440, dict(dark=.5), (0, 1.1, 2.6)),
    "steam": ("smoke", 400, 440, 260, {}, (0, .6, 1.3)),
    "dust": ("smoke", 400, 500, 300, {}, (.08, .25, .55)),
    "dust_trail": ("smoke", 620, 500, 560, {}, (0, .2, .5)),
    "sparks": ("smoke", 400, 300, 200, dict(floor=500), (.06, .2, .42)),
    "debris": ("smoke", 400, 500, 280, {}, (.15, .5, 1.1)),
    "explosion": ("smoke", 400, 500, 210, {}, (.07, .35, 1.)),
    "splash": ("water", 400, 500, 300, {}, (.12, .35, .7)),
    "ripples": ("water", 400, 500, 260, {}, (0, .4, 1.3)),
    "flood": ("water", -40, 560, 120, dict(width=880), (0, .7, 2.)),
    "wave": ("water", 560, 540, 400, dict(length=1.3), (0, .5, 1.3)),
    "water_jet": ("water", 120, 330, 34, dict(to=(620, 440)), (0, .3, .8)),
    "rain": ("weather", 0, 0, 600, dict(width=800), (0, .3, .7)),
    "snow": ("weather", 0, 0, 600, dict(width=800), (0, 1.1, 2.7)),
    "lightning": ("weather", 420, 510, 500, {}, (.05, .2, .35)),
    "electric": ("weather", 400, 330, 150, dict(h=1.2), (0, .2, .5)),
    "ice": ("weather", 400, 500, 260, dict(width=640), (.4, .8, 1.6)),
    "wind": ("wind", 400, 300, 320, dict(width=740), (0, .6, 1.5)),
    "gust": ("wind", 130, 320, 230, dict(reach=2.4), (.15, .4, .7)),
    "wind_tornado": ("wind", 400, 520, 430, {}, (0, .6, 1.7)),
    "halo": ("light", 400, 300, 200, {}, (0, 1.3, 2.9)),
    "aura": ("light", 400, 500, 360, {}, (0, .5, 1.2)),
    "sparkles": ("light", 400, 300, 220, {}, (0, .5, 1.2)),
    "focus_lines": ("light", 0, 0, 600, dict(width=800), (0, .1, .25)),
    "speed_lines": ("light", 500, 300, 300, {}, (0, .15, .4)),
    "impact_star": ("light", 400, 300, 230, {}, (.05, .15, .28)),
    "shock_ring": ("light", 400, 500, 340, {}, (.1, .3, .55)),
    "power_ring": ("magic", 400, 470, 95, dict(vx=400, yv=170), (0, .7, 1.9)),
    "flying_trail": ("magic", 640, 170, 70, dict(path=[(110 + 53 * i, 420 - 62 * sin(i * .62) - 21 * i) for i in range(11)]), (0, .4, 1.1)),
    "magic_cloud": ("magic", 400, 500, 360, {}, (.25, .6, 1.2)),
    "magic_beam": ("magic", 150, 330, 60, dict(to=(640, 300)), (0, .3, .7)),
    "confetti": ("fun", 0, 0, 600, dict(width=800), (0, 1.1, 2.9)),
    "confetti_burst": ("fun", 400, 500, 420, {}, (.15, .5, 1.5)),
    "money_rain": ("fun", 0, 0, 600, dict(width=800), (0, 1.1, 2.9)),
    "money_burst": ("fun", 400, 500, 420, {}, (.15, .5, 1.3)),
    "hearts": ("fun", 400, 470, 330, {}, (0, .7, 1.9)),
    "hologram": ("info", 400, 510, 300, dict(title="POWER SCAN", lines=("NAME: BEN", "POWER: 0", "DANGER: ???")), (0.1, .5, 2.2)),
    "formulas": ("info", 400, 330, 130, {}, (0, 1.2, 3.1)),
    "sound_waves": ("info", 200, 320, 380, {}, (0, .3, .8)),
    "music_notes": ("info", 250, 420, 330, {}, (0, .8, 2.1)),
    "emote": ("info", 400, 340, 110, dict(kind="alert"), (.1, .5, 1.)),
}


def backdrop(c, night):
    g = cairo.LinearGradient(0, 0, 0, GY)
    for u, col in ((0, "1a2350" if night else "7cc8ee"), (1, "3a4a86" if night else "dff3f6")):
        g.add_color_stop_rgb(u, *fx.rgb(col))
    c.set_source(g); c.paint()
    c.rectangle(0, GY - 60, GW, 200); c.set_source_rgb(*fx.rgb("2c3f5c" if night else "a9cf8a")); c.fill()
    c.rectangle(0, GY - 62, GW, 3); c.set_source_rgb(*fx.rgb("22304a" if night else "86b06c")); c.fill()


def draw(name, t, night=0, bg=True, scale=1., margin=0, **over):
    grp, x, y, size, kw, times = DEMO[name]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((GW + 2 * margin) * scale), int((GH + 2 * margin) * scale))
    c = cairo.Context(s)
    c.scale(scale, scale); c.translate(margin, margin)
    if bg:
        backdrop(c, night)
    getattr(fx, name)(c, x, y, t, size, night=night, **{**kw, **over})
    s.flush()
    return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()


def rgbim(a):
    return Image.fromarray(a[..., 2::-1])


def sheets(names):
    groups = {}
    for n, v in DEMO.items():
        if not names or n in names or v[0] in names:
            groups.setdefault(v[0] if not names or v[0] in names else "pick", []).append(n)
    cw, ch = 398, 298
    for g, ns in groups.items():
        for part in range(0, len(ns), 5):
            chunk = ns[part:part + 5]
            out = Image.new("RGB", (1600, len(chunk) * (ch + 2)), "white")
            for r, n in enumerate(chunk):
                ts = DEMO[n][5]
                for k, (t, ni) in enumerate([(ts[0], 0), (ts[1], 0), (ts[2], 0), (ts[1], 1)]):
                    a = draw(n, t, ni)
                    s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, GW, GH)
                    c = cairo.Context(s)
                    fx.text(c, f"{n}  t={t}" + ("  night" if ni else ""), 14, 28, 30, "ffffff" if ni else "22202e", anchor="l")
                    s.flush()
                    out.paste(rgbim(a).resize((cw, ch), Image.LANCZOS), (k * (cw + 2), r * (ch + 2)))
            (HERE / "sheets").mkdir(exist_ok=True)
            p = HERE / "sheets" / f"fx_{g}{'' if len(ns) <= 5 else part // 5 + 1}.jpg"
            out.save(p, quality=86)
            print(p)


def check(n):
    """every numeric check of one effect -> list of failures"""
    bad = []

    def ck(ok, msg):
        if not ok:
            bad.append(f"{n}: {msg}")
    x, y, size, kw, times = DEMO[n][1:]
    r = fx.REG[n]
    kind, d = r["kind"], r["dur"]

    def total(t):
        return draw(n, t, bg=False, scale=.25)[..., 3].astype(float).sum()
    for ni in (0, 1):
        a = draw(n, times[1], ni, bg=False, scale=.5)
        ck((a == draw(n, times[1], ni, bg=False, scale=.5)).all(), "not deterministic")
        ck(a[..., 3].any(), f"draws nothing at t={times[1]} night={ni}")
        if ni == 0:
            day = a
    ck((day != a).any(), "night same as day")
    if kind == "loop":
        for t in (times[0] + .13, times[2]):
            q = np.abs(draw(n, t, bg=False, scale=.5).astype(int) - draw(n, t + d, bg=False, scale=.5)).max()
            ck(q <= 2, f"loop jump {q} at t={t}")
        f = 1 / 30                                           # no pops: neighbouring frames differ a little, everywhere in the loop
        prev, js = draw(n, 0, bg=False, scale=.25).astype(np.int16), []
        for i in range(1, int(d / f) + 1):
            cur = draw(n, i * f, bg=False, scale=.25).astype(np.int16)
            js.append(np.abs(cur - prev).mean()); prev = cur
        ck(n in STEPPED or max(js) <= 2.6 * np.median(js) + .15, f"pop in the loop, max {max(js):.2f} median {np.median(js):.2f}")
        ck(np.median(js) > .004, "loop looks frozen")
    else:
        peak = max(total(t) for t in times)
        ck(not draw(n, -.01, bg=False, scale=.25).any(), "draws before the event")
        s0 = total(.0001) / peak
        ck(s0 < .06, f"starts at {s0:.0%} of the peak")
        if kind == "shot":
            L = getattr(fx, n).length
            e = L(kw) if L else d
            s1 = total(e - .01) / peak
            ck(s1 < .05, f"ends at {s1:.0%} of the peak")
            ck(not draw(n, e + .01, bg=False, scale=.25).any(), "still there after dur")
    return bad


def test(names=()):
    """threads, not processes: cairo and numpy release the GIL and it stays ONE small python (7 GB machine)"""
    from concurrent.futures import ThreadPoolExecutor
    ns = [n for n in DEMO if not names or n in names or DEMO[n][0] in names]
    bad = [f"{n}: no demo" for n in fx.REG if n not in DEMO]
    with ThreadPoolExecutor(3) as ex:
        for b in ex.map(check, ns):
            bad += b
    for n in ns:                                             # serial: flips a module switch. Nothing may be cut by a group clip
        t, m = DEMO[n][5][1], 300
        big = draw(n, t, 0, bg=False, scale=.3, margin=m)
        fx.CLIP_GROUPS = False
        free = draw(n, t, 0, bg=False, scale=.3, margin=m)
        fx.CLIP_GROUPS = True
        if np.abs(big.astype(int) - free).max() > 24:
            bad.append(f"{n}: a group clip cuts it")
    for b in bad:
        print("FAIL", b)
    print(f"{len(ns)} effects, {len(bad)} failures")
    return not bad


# ------------------------------------------------------------------------------------------------ la_objects
def _ob():
    import la_objects as ob
    return ob


OB_STATE = dict(   # extra looks on the sheets: name -> list of (view, state)
    book=[("front", dict(title="HERO DIARY")), ("front", dict(open=1)), ("back", dict(open=1)), ("side", {})],
    box=[("front", dict(label="BEN")), ("front", dict(open=1)), ("3/4", dict(fragile=True))],
    letter=[("front", dict(name="BEN")), ("back", {}), ("back", dict(open=1., text=("COME ALONE", "MIDNIGHT")))],
    paper=[("front", dict(title="MATH TEST", grade="A+")), ("front", dict(title="CONTRACT", lines=("I will never", "use my power", "at school")))],
    tape_measure=[("side", dict(length=.35))], scanner=[("side", dict(value="9,415", beam=.3))],
    clipboard=[("front", dict(title="HERO TEST", items=("Fly", "Lift a car", "Save a cat"), done=1.7))],
    gift=[("front", {}), ("front", dict(open=1.))], tray=[("front", {}), ("front", dict(food="cups")), ("side", {})],
    camera=[("front", dict(flash=.7)), ("back", {})], safe=[("front", {}), ("front", dict(open=.8))],
    scan_gate=[("front", dict(value="POWER 0", ok=False))], podium=[("front", dict(text="HERO DAY"))],
    sign=[("front", dict(text="SCHOOL", arrow=1)), ("front", dict(text="CITY PARK"))], mic=[("front", dict(cube="NEWS"))],
    flashlight=[("side", dict(on=1., reach=.35))], raft=[("side", dict(sail="ffe2b0"))], drone=[("front", dict(parcel=True))],
)


def ob_bounds(name, view, state, m=200., d=1, night=0):
    ob = _ob()
    s = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
    ob.REG[name]["fn"](cairo.Context(s), 0, 0, m, at="base", view=view, d=d, night=night, **state)
    return s.ink_extents()


def ob_check(name):
    ob = _ob()
    bad, r = [], ob.REG[name]
    for view in r["views"]:
        for st in [{}] + [q for v, q in OB_STATE.get(name, []) if v == view]:
            x, y, w, h = ob_bounds(name, view, st)
            if w < 1 or h < 1:
                bad.append(f"{name}/{view}: draws nothing")
            if view == r["views"][0] and not st:
                k = max(w, h) / 200 / max(r["size_m"])
                if not .7 < k < 1.45:
                    bad.append(f"{name}/{view}: drawn {w / 200:.2f} x {h / 200:.2f} m, declared {r['size_m']}")
    for d in (1, -1):                                       # the requested grip lands on (x, y); where() == draw
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 300)
        for g in r["grips"]:
            q = r["fn"](cairo.Context(s), 150, 160, 60, at=g, d=d, rot=.3)
            if abs(q[g][0] - 150) + abs(q[g][1] - 160) > 1e-6 or q != ob.where(name, 150, 160, 60, at=g, d=d, rot=.3):
                bad.append(f"{name}: grip {g} is not on (x, y)")
    # night differs from day, and wide shots (20 px/m) do not crash
    im = []
    for ni in (0, 1):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 400, 300)
        r["fn"](cairo.Context(s), 200, 250, 60, night=ni)
        r["fn"](cairo.Context(s), 200, 250, 20, night=ni, d=-1)
        s.flush(); im.append(bytes(s.get_data()))
    if im[0] == im[1]:
        bad.append(f"{name}: night same as day")
    return bad


def comp_draw(name, t, w, h=None, **kw):
    ob = _ob()
    r = ob.COMP[name]
    h = h or w / r["ratio"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w + 40), int(h + 40))
    c = cairo.Context(s)
    c.translate(20, 20)
    out = r["fn"](c, w, h, t, **kw)
    s.flush()
    return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy(), out


COMP_KW = dict(ranking=dict(change={"BEN": 9999}), scoreboard=dict(new=(1, 0)), news=dict(viewers=48213), chalk=dict(bg="2f5a4a"), viral={},
               city_map=dict(route=((.25, .3), (.286, .6), (.7, .6))), counter=dict(frm=985, to=1205300, prefix="$"), calendar=dict(note="9 DAYS LEFT"))
COMP_T = dict(ranking=(0, 1.55, 3), scoreboard=(0, 1.1, 3), chat=(.2, 1.9, 4), viral=(0, 1.5, 4), counter=(0, .9, 3), calendar=(0, 1, 4),
              chalk=(.5, 2, 6), chart=(.4, 1.1, 3), city_map=(.2, 1.2, 3), search=(.6, 1.5, 3), gauge=(0, .4, 2), progress=(.3, 1, 3), timer=(0, 12, 60.2))


def comp_check(name):
    bad = []
    ts, kw = COMP_T.get(name, (0, .7, 3)), COMP_KW.get(name, {})
    for w in (640, 90, 24):                                  # close-up, medium, far away
        a = [comp_draw(name, t, w, **kw)[0] for t in ts]
        if not a[2][..., 3].any():
            bad.append(f"{name}: draws nothing at w={w}")
        if w == 640:
            if name not in ("photo", "phone_home") and (a[0] == a[1]).all() and (a[1] == a[2]).all():
                bad.append(f"{name}: never moves")
            if (a[1] != comp_draw(name, ts[1], w, **kw)[0]).any():
                bad.append(f"{name}: not deterministic")
    return bad


def ob_test():
    from concurrent.futures import ThreadPoolExecutor
    ob, bad = _ob(), []
    with ThreadPoolExecutor(3) as ex:
        for b in list(ex.map(ob_check, ob.REG)) + list(ex.map(comp_check, ob.COMP)):
            bad += b
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10))
    try:
        ob.say(c, "A TEXT THAT IS MUCH TOO LONG FOR THIS LITTLE PANEL", 0, 0, 60, 40, "000000")
        bad.append("say(): too long text not caught")
    except AssertionError:
        pass
    for v, want in ((0, "0"), (999, "999"), (1205300, "1,205,300")):   # the odometer ends on the right number
        a = comp_draw("counter", 9, 500, frm=5, to=v)[0]
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 165); q = cairo.Context(s); q.translate(20, 20)
        ob.COMP["counter"]["fn"](q, 500, 125, 99, v, v)
        s.flush()
        if np.abs(a.astype(int) - np.ndarray(a.shape, np.uint8, s.get_data())).max() > 40 and v > 5:
            bad.append(f"counter does not stop on {want}")
    for b in bad:
        print("FAIL", b)
    print(f"{len(ob.REG)} objects + {len(ob.COMP)} components, {len(bad)} failures")
    return not bad


def ob_sheets(names=()):
    ob = _ob()
    cells = {}
    for n, r in ob.REG.items():
        if names and n not in names and r["group"] not in names:
            continue
        if n in OB_STATE:
            v = OB_STATE[n] + [(q, {}) for q in r["views"] if q not in [a for a, _ in OB_STATE[n]]]
        else:
            v = [(q, {}) for q in r["views"]]
        for view, st in v:
            cells.setdefault(r["group"], []).append((n, view, st))
    for g, cs in cells.items():
        cols, cw, ch, per = (5, 318, 230, 30) if g != "vehicle" else (4, 398, 250, 24)
        for part in range(0, len(cs), per):
            sub = cs[part:part + per]
            rows = -(-len(sub) // cols)
            s = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * cw, rows * ch)
            c = cairo.Context(s)
            for i, (n, view, st) in enumerate(sub):
                night = i % 7 == 6
                c.save(); c.translate(i % cols * cw, i // cols * ch); c.rectangle(0, 0, cw - 2, ch - 2); c.clip()
                c.set_source_rgb(*fx.rgb("2c3a66" if night else "dcebe6")); c.paint()
                x, y, w, h = ob_bounds(n, view, st)
                m = 200 * min((cw - 30) / w, (ch - 52) / h)
                ox, oy = cw / 2 - (x + w / 2) * m / 200, 34 + (ch - 48) / 2 - (y + h / 2) * m / 200
                q = ob.REG[n]["fn"](c, ox, oy, m, at="base", view=view, night=int(night), **st)
                for k, (gx, gy) in q.items():
                    if k != "base" and view == ob.REG[n]["views"][0]:
                        fx.dot(c, gx, gy, 3.5, "ff2fd0", 1, 1, "ffffff", 1.2)
                fx.text(c, f"{n}  {view}  {w / 200:.2f} x {h / 200:.2f} m", 8, 15, 16, "ffffff" if night else "22202e", anchor="l")
                c.restore()
            s.flush()
            a = np.ndarray((rows * ch, cols * cw, 4), np.uint8, s.get_data())
            path = HERE / "sheets" / f"objects_{'pick' if names else g}{part // per + 1 if len(cs) > per else ''}.jpg"
            rgbim(a).save(path, quality=86); print(path.name)


def comp_sheet(names=()):
    ob = _ob()
    ns = [n for n in ob.COMP if not names or n in names]
    half = -(-len(ns) // 2) if len(ns) > 9 else len(ns)
    for part in range(0, len(ns), half):
        sub, H1 = ns[part:part + half], 236
        out = Image.new("RGB", (1600, (len(sub) + 1) // 2 * (H1 + 26)), "white")
        for i, n in enumerate(sub):
            for j, t in enumerate(COMP_T.get(n, (0, .7, 3))):
                ra = ob.COMP[n]["ratio"]
                w = min(256, H1 * ra)
                a, _ = comp_draw(n, t, w * 2, **COMP_KW.get(n, {}))
                im = rgbim(a[20:-20, 20:-20])
                im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
                out.paste(im, (int(i % 2 * 802 + j * 264 + (260 - im.width) / 2), i // 2 * (H1 + 26) + 24))
            lab = np.full((24, 790, 4), 255, np.uint8)
            s = cairo.ImageSurface.create_for_data(lab, cairo.FORMAT_ARGB32, 790, 24)
            fx.text(cairo.Context(s), f"{n}   t = " + ", ".join(map(str, COMP_T.get(n, (0, .7, 3)))), 6, 13, 17, "22202e", anchor="l"); s.flush()
            out.paste(rgbim(lab), (i % 2 * 802, i // 2 * (H1 + 26)))
        path = HERE / "sheets" / f"objects_{'pick' if names else 'screens'}{part // half + 1 if half < len(ns) else ''}.jpg"
        out.save(path, quality=86); print(path.name)


def index():
    ob = _ob()
    import la_status as ST
    out = {n: dict(module="la_fx", **ST.fields("fx", n), group=DEMO[n][0], **{k: v for k, v in r.items() if k != "fn"}) for n, r in fx.REG.items()}
    for reg, kind in ((ob.REG, "object"), (ob.COMP, "screen")):
        for n, r in reg.items():
            key = n if n not in out else f"ob.{n}"
            out[key] = dict(module="la_objects", kind=kind, **ST.fields(kind, n), **{k: v for k, v in r.items() if k != "fn"})
    (HERE / "la_fx_index.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(len(out), "entries in la_fx_index.json")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sheet"]:
        sheets(a[1:])
    elif a[:1] == ["obsheet"]:                               # obsheet [name | hand | stand | vehicle ...]
        ob_sheets(a[1:])
        if not a[1:]:
            comp_sheet()
    elif a[:1] == ["compsheet"]:
        comp_sheet(a[1:])
    elif a[:1] == ["index"]:
        index()
    elif a[:1] == ["obj"]:
        sys.exit(0 if ob_test() else 1)
    elif a[:1] == ["all"]:
        ok = [test(), ob_test()]
        sheets([]); ob_sheets(); comp_sheet(); index()
        sys.exit(0 if all(ok) else 1)
    else:
        sys.exit(0 if test(a) else 1)
