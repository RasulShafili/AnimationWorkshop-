"""Checks and review sheets of the festival family.  python3 nl_fest_test.py wave|speed|gate|sheet <name>   (each under a minute)"""
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

import nl_fest as F
import nl_fest_crowd as CR
import la_cast as C
import la_moves as M

OUT = Path(__file__).resolve().parent / "assets"
FULL = (0, 0, 2400, 1350)


def person(who, move, place, t=0., d=1, dy=0., **kw):
    """(feet_y, fn) for movers"""
    q = dict(place); q["floor"] += dy
    return place["floor"], lambda c: M.draw(c, move, who, t=t, d=d, travel=False, **q, **kw)


def back(who, place, t=0., p=None):
    """somebody from behind"""
    q = dict(M.pose("idle", t, 1, who), **(p or {}))
    return place["floor"], lambda c: C.draw(c, who, place["x"], place["floor"], q, t, place["scale"], view="back")


def sheet(name, shots, cols=2, w=788):
    """shots = [(label, key, t, box, kwargs)]"""
    ims = []
    for lab, key, t, box, kw in shots:
        im = F.picture(key, t, box=box or FULL, width=w, **kw); ImageDraw.Draw(im).text((8, 6), lab, fill="white", stroke_width=2, stroke_fill="black"); ims.append(im)
    h = max(i.height for i in ims); rows = -(-len(ims) // cols)
    o = Image.new("RGB", (cols * (w + 8) + 8, rows * (h + 8) + 8), "#20222c")
    for i, im in enumerate(ims):
        o.paste(im, (8 + i % cols * (w + 8), 8 + i // cols * (h + 8)))
    OUT.mkdir(exist_ok=True); o.save(OUT / f"fest_{name}.jpg", quality=86); print(OUT / f"fest_{name}.jpg", o.size)


OTS = "festival:night+ots"
WAVE = [(0, "look"), (.6, "shut", dict(from_="near", speed=24))]


def s_ots():
    ben = lambda t: [back("BEN", F.at(OTS, "hero"), t)]
    sheet("ots", [("ocean of eyes, Ben from behind", OTS, .5, None, dict(movers=ben(.5))),
                  ("wave up the hill 1.4 s", OTS, 1.4, None, dict(crowd=WAVE, movers=ben(1.4))), ("2.6 s", OTS, 2.6, None, dict(crowd=WAVE, movers=ben(2.6))),
                  ("dark hill 5 s", OTS, 5., None, dict(crowd=WAVE)), ("one man flaps", OTS, 1., (700, 500, 1000, 562), dict(solo=[(-.4, 4.7, "flap")], crowd="look")),
                  ("wind in the hair", OTS, 1., (700, 500, 1000, 562), dict(crowd="shutsmile", gust=1.))])


MIC = "festival:night+mic"


def s_mic():
    A = lambda n: F.at(MIC, n)
    ben = lambda t: [person("BEN", "talk", A("hero"), t)]
    two = lambda t: [person("BEN", "idle", A("left"), t), person("OMAR", "talk", A("right"), t, -1)]
    box = lambda n: tuple(F.SL.framings(F.resolve(MIC))[n])
    sheet("mic", [("wide", MIC, .5, None, dict(movers=ben(.5))), ("talk", MIC, 1., box("talk"), dict(movers=ben(1.))), ("two, mic in the hand", MIC, 1., box("two"), dict(movers=two(1.), mic="hand")),
                  ("monitor: grass", MIC, 1., box("tv"), dict(screen="grass")), ("hand insert", MIC, 1., box("hand"), {}), ("dusk, before 9:08", "festival:dusk+mic", 1., None, dict(movers=ben(1.)))])


TOW = "tower_air:night"


def s_tower():
    from nl_fest_tower import at_air, rosie, fireman
    ro = lambda t, h=34., **k: [(1300, lambda c: rosie(c, t, h, **k))]
    up = lambda t, h, who="BEN", x=-1.6: [(1301, lambda c: M.draw(c, "fly_up", who, t=t, d=1, travel=False, **at_air(x, h - 1., h)))]
    box = lambda n: tuple(F.SL.framings(F.resolve(TOW))[n])
    fire = lambda h: [(1302, lambda c: fireman(c, .4, h))]
    sheet("tower", [("h=34 Rosie on the rope", TOW, .5, None, dict(movers=ro(.5))), ("girl", TOW, .9, box("girl"), dict(movers=ro(.9))),
                    ("h=53 cloth and vane", TOW, .5, None, dict(h=53)), ("h=28 ladder far too short", TOW, .5, None, dict(h=28., movers=ro(.5, 28.) + fire(28.))),
                    ("edge, one thread", TOW, .5, box("edge"), dict(threads=1)), ("h=6 Ben starts", TOW, .5, None, dict(h=7, crowd="shut", movers=up(.5, 7)))])


def s_air():
    ae, lo, fi = "festival:night+aerial", "festival:night+low", "festival:%s+field"
    dad = lambda t: [person("X44:adult:m", "idle", F.at(lo, "dad"), t)]
    fly = lambda t: [(1400, lambda c: __import__("la_acting").pair(c, "fly_hands", 1200, 760, t, 1, 1.05, who=("BEN", "ROSIE"), mask=True))]
    sheet("air", [("aerial, eyes shut, they fly", ae, 1., None, dict(crowd="shutsmile", movers=fly(1.), gust=lambda t: (0, 34, 16, 1.2))), ("aerial, phones go dark", ae, 1.6, None, dict(crowd=[(0, "look"), (.3, "shut", dict(from_="near", speed=22, z0=16))])),
                  ("low, place for dad + baby + umbrella", lo, 1., None, dict(movers=dad(1.))), ("field dusk, coral basket", fi % "dusk", 1., None, dict(movers=[person("ROSIE", "wave", F.at(fi % "dusk", "rosie"), 1.)])),
                  ("field night, balloon leaves", fi % "night", 1., None, dict(up=7., movers=[person("X61:adult:m", "look_up", F.at(fi % "dusk", "pilot"), 1.)])), ("peg, two threads", fi % "night", 1., tuple(F.SL.framings("nl_fest_field:night")["peg"]), dict(threads=2))])


def s_wide():
    A = lambda n: F.at("festival:night", n)
    box = lambda n: tuple(F.SL.framings("nl_fest_wide:night")[n])
    sheet("wide", [("from the crowd", "festival:night", .5, None, {}), ("dusk, before", "festival:dusk", .5, None, {}), ("tower", "festival:night", 1., box("tower"), {}), ("phones off", "festival:night", 5., None, dict(crowd="shut", lens=1.35))])


def s_lawn():
    P = lambda key, *a, **k: person(*a[:2], F.at(key, a[2]), *a[3:], **k)
    l, te, st = "lawn:night", "lawn:night+tent", "lawn:night+stand"
    sheet("lawn", [("lawn, crowd looks up", l, .5, None, dict(movers=[P(l, "BEN", "idle", "hero", .5)])), ("lawn, eyes shut, he jumps", l, 1., None, dict(crowd="shut", movers=[P(l, "BEN", "lift_off", "hero", 1.2)])),
                   ("behind the tent, alone", te, 1., None, dict(movers=[P(te, "BEN", "hover", "hero", 1., dy=-150)])), ("cake", te, 1., None, dict(cake=1., peek=1.)),
                   ("sausage stand, dusk", "lawn:dusk+stand", 1., None, dict(movers=[P(st, "BEN", "slump" if "slump" in M.MOVES else "idle", "hero", 1.)])), ("balloon comes down", l, 1., None, dict(cloth=.6, crowd="look"))])


def wave():
    sea = F.get(OTS).sea()
    n = sum(5 if "who5" in q else 1 for r in sea.rows for q in r["ppl"])
    print("rows", len(sea.rows), "people drawn", n, "all eyes shut at", sea.dark_at(WAVE), "s; open share at 0 / 1.5 / 3 s:", [round(sea.eyes_open(t, WAVE), 2) for t in (0, 1.5, 3)])
    assert sea.eyes_open(0, WAVE) == 1 and sea.eyes_open(9, WAVE) == 0


KEYS = ["festival:night", OTS, MIC, "festival:night+low", "festival:night+aerial", "festival:night+field", "lawn:night", "lawn:night+tent", "lawn:night+stand", TOW]


def speed(which=("look", "wave", "wind"), key=OTS):
    """seconds per frame at 1920 px; add slow / flap to `which` for the two costly states"""
    kws = dict(look={}, wave=dict(crowd=WAVE), slow=dict(crowd="slow"), flap=dict(crowd="flap"), wind=dict(crowd="shut", gust=1.))
    for st in which:
        t0 = time.time(); F.picture(key, 0., width=1920, **kws[st]); a = time.time() - t0; t0 = time.time()
        [F.picture(key, i / 8, width=1920, **kws[st]) for i in range(20)]
        t1 = time.time(); [F.picture(key, i / 8, width=1920, **kws[st]) for i in range(5)]
        print(f"{key} {st}: first frame {a:.2f} s, next 20 {(t1 - t0) / 20:.3f} s each, warm {(time.time() - t1) / 5:.3f} s; cache {CR._bytes[0] / 1e6:.0f} MB", flush=True)


def views(keys=()):
    """every view: seconds of the first and of later frames"""
    for key in keys or KEYS:
        t0 = time.time(); F.picture(key, 0., width=1920); a = time.time() - t0; t0 = time.time()
        [F.picture(key, i / 10, width=1920) for i in range(1, 6)]
        print(f"{key:26s} first {a:.2f} s, then {(time.time() - t0) / 5:.3f} s", flush=True)


def gate():
    """marks on the floor, same picture for the same second, nobody with open eyes after the wave, no blue tops, one balloon in coral, all keys bake"""
    bad = [b for b in F.SL.check(sorted({F.resolve(k).split(":")[0] for k in KEYS}))]
    for k in KEYS:
        sea = F.get(k).sea()
        if sea:
            who = {q["who"] for r in sea.rows if r["big"] for q in r["ppl"]} | {w for r in sea.rows if not r["big"] for q in r["ppl"] for w in q["who5"]}
            bad += [f"{k}: {w} wears blue {C.spec(w)['top']}" for w in who if (lambda c: c[2] > c[0] + .18 and c[2] > c[1] + .10)(F.I.C(C.spec(w)["top"]))]
            if sea.dark_at([(0, "look"), (.5, "shut", dict(from_="near", speed=30))]) is None:
                bad.append(f"{k}: eyes never shut")
            for st in ("shut", "shutsmile"):
                if sea.eyes_open(1, st):
                    bad.append(f"{k}: open eyes in {st}")
    bad += [f"design {d} uses coral" for d in F.Z.DESIGNS if F.CORAL in d]
    a, b = (F.picture(OTS, 1.3, width=480, crowd=WAVE).tobytes() for _ in range(2))
    if a != b:
        bad.append("two pictures of the same second differ")
    print("\n".join(bad) or "gate OK"); return bad


OPEN_ST = ("look", "watch", "laugh", "flap", "slow")


def closed():
    """white eye pixels of every person of the pool per state (260 px high): shut states and open states must be clearly apart"""
    import numpy as np
    lo, hi, bad = 10 ** 9, 0, 0
    for who in CR.pool(3)[:36]:
        def white(st):
            s = CR.sprite(who, st, "", 0, 260., "day")[0]; s.flush(); g = np.ndarray((s.get_height(), s.get_stride() // 4, 4), np.uint8, s.get_data())[:int(s.get_height() * .45)]
            return int((g[..., :3].min(axis=2) > 250).sum())
        sh = max(white("shut"), white("shutsmile")); op = {st: white(st) for st in OPEN_ST}
        lo, hi = min(lo, *op.values()), max(hi, sh)
        for st, n in op.items():
            if n < sh + 25:
                bad += 1; print(who, st, "open eyes hard to see:", n, "shut:", sh)
    print(f"closed-eye check: fewest white pixels with open eyes {lo}, most with shut eyes {hi}:", "OK" if not bad else f"{bad} hits")


def s_states():
    """six people in every state, day light, as the crowd draws them"""
    import cairo, numpy as np
    sts = OPEN_ST + ("shut", "shutsmile"); w, h = 1500, 7 * 200
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(sf); c.set_source_rgb(.62, .76, .62); c.paint()
    for j, st in enumerate(sts):
        for i, who in enumerate(CR.pool(3)[::3][:10]):
            CR.paint(c, CR.sprite(who, st, CR._variant(st, CR.habit(who)), CR.n_poses(st, 200) // 2, 230., "day"), 180 + i * 140, j * 200 + 226, 230.)
        c.set_source_rgb(0, 0, 0); c.move_to(8, j * 200 + 60); c.set_font_size(26); c.show_text(st)
    sf.flush(); Image.fromarray(np.ndarray((h, w, 4), np.uint8, sf.get_data())[..., 2::-1].copy()).save(OUT / "fest_states.jpg", quality=86)


def s_dusk():
    keys = ("festival:dusk+low", "festival:dusk+aerial", "lawn:dusk",
            "lawn:dusk+tent", "tower_air:dusk", "festival:dusk+mic")
    sheet("dusk", [(key, key, .5, None, {}) for key in keys])


def s_tv():
    box = tuple(F.SL.framings(F.resolve(MIC))["tv"])
    sheet("tv", [(show, MIC, .5, box, dict(screen=show)) for show in ("sky", "torn")])


def s_umbrellas():
    """The low camera, fixed hand target and the actual night crowd."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
    import nl_kit as kit
    key = "festival:night+low"
    page = Image.new("RGB", (1560, 1760))
    for i, (size, t) in enumerate(((4, 0.), (4, .055), (1, .4), (2, .4),
                                   (3, .4), (4, .18), (4, .4))):
        def omar(c):
            hand = M.lead(-1)[0]
            r = M.draw(c, "idle", "OMAR", d=-1, t=t, **F.at(key, "omar"),
                       over={"reach": {hand: (-.245, -.58)}})
            kit._omar_grip(c, r, hand, size, t)

        def dad(c):
            r = M.draw(c, "idle", "DAD", **F.at(key, "dad"), over={"face":0, "motion_yaw":0})
            kit.baby(c, r, t)

        im = F.picture(key, t, width=1560 if i == 6 else 780,
                       movers=[(F.at(key, "omar")["floor"], omar), (F.at(key, "dad")["floor"], dad)], crowd="shut")
        if i == 6:
            im = im.crop((0, 320, 1560, 760))
        page.paste(im, (i % 2 * 780, i // 2 * 440))
    page.save(OUT / "kit_umbrellas.jpg", quality=92)


def film():
    """frames through the real filmkit Scene and camera, exactly like a chapter action -> assets/fest_film.jpg"""
    from types import SimpleNamespace as NS
    import cairo, numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
    from filmkit import film as FM
    FM.load(str(Path(__file__).resolve().parent))
    from filmkit.lib import Scene
    import camera as CM

    def c01_eyes(s):                                                   # OTS over the ocean of eyes
        s.on("BEN", "idle", "hero", wear=dict(view="back"))
        F.play(s, crowd="look")

    def c07_wave(s):                                                   # lights go out up the hill
        F.play(s, crowd=[(0, "look"), (.3, "shut", dict(from_="near", speed=24))])

    def c07_talk(s):
        s.on("BEN", "talk", "hero")
        F.play(s)

    def c07_jump(s):                                                   # all eyes shut: he may fly
        s.on("BEN", "lift_off", "hero")
        F.play(s, crowd="shut")

    ims = []
    for key, size, fn, u in ((OTS, "wide", c01_eyes, 1.), (OTS, "hill", c07_wave, 1.6), (MIC, "talk", c07_talk, 1.), ("lawn:night", "jump", c07_jump, 1.4)):
        stage = F.resolve(key); shot = NS(id="test", stage=stage, duration=4., dialogue=False, line=dict(who="N"), camera=F.camera(key, size), size=size)
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(sf); c.save(); CM.apply(c, CM.clamp_cam(CM.push(CM.cam(*shot.camera), u, 4., .03)))
        rigs = {}; s = Scene(c, shot, u, u, rigs); fn(s); s.flush(); c.restore(); sf.flush()
        ims.append(Image.fromarray(np.ndarray((1080, 1920, 4), np.uint8, sf.get_data())[..., 2::-1].copy()).resize((790, 444))); print(key, size, "rigs", list(rigs))
        if "BEN" in rigs and fn is c07_jump:
            assert F.eyes_open(key, "shut", u) == 0
    o = Image.new("RGB", (1600, 912), "#20222c")
    for i, im in enumerate(ims):
        o.paste(im, (8 + i % 2 * 798, 8 + i // 2 * 452))
    o.save(OUT / "fest_film.jpg", quality=86)


if __name__ == "__main__":
    fn = sys.argv[1]
    if fn == "sheet":
        for n in sys.argv[2:]:
            globals()["s_" + n]()
    else:
        globals()[fn](*([sys.argv[2:]] if sys.argv[2:] else []))
