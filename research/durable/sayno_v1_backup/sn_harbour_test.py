"""Say No, harbour: test pictures and numbers. One python, about a minute per command.
    python3 sn_harbour_test.py one NAME [t]     one scene -> /tmp/snh_NAME.jpg        python3 sn_harbour_test.py names
    python3 sn_harbour_test.py sheet            every camera x light -> assets/harbour_sheet.jpg
    python3 sn_harbour_test.py strip            8 neighbouring frames -> assets/harbour_strip.jpg
    python3 sn_harbour_test.py tide | crowd | boat | scenes -> assets/harbour_<name>.jpg
    python3 sn_harbour_test.py numbers          smooth water, stable people, speed"""
import time

import sn_harbour as HB
from sn_harbour import *
from PIL import ImageDraw

ASSETS = HERE / "assets"
OM = lambda **k: HB.omar(None, "pole", **k)


SCENES = dict(
    wide=("harbour:storm", None, dict(water="chin", things=lambda: [OM(bands=1)])),
    rock=("harbour:storm+rock", None, dict(water="chin", things=lambda: [OM(bands=1)])),
    omar=("harbour:storm+rock", "omar", dict(water="chin", things=lambda: [OM(bands=1)])),
    chest=("harbour:storm+rock", "low", dict(water="chest", things=lambda: [OM(blow=True)])),
    dusk=("harbour:dusk+rock", "low", dict(water="shoes", things=lambda: [HB.omar(None, "stand")])),
    dry=("harbour:day+rock", "low", dict(water=0., things=lambda: [HB.omar(None, "stand")])),
    row=("harbour:storm+boat", "boat", dict(water="chin", things=lambda: [HB.boat(None, -4.4, 13.6, "row", 1)])),
    reach=("harbour:storm+boat", "boat", dict(water="chin", things=lambda: [HB.boat(None, -4.4, 13.6, "reach", 1)])),
    pull=("harbour:storm+rock", "low", dict(water="chin", things=lambda: HB.rescue(pole=True, bands=2))),
    floating=("harbour:storm+boat", "boat", dict(water="chin", things=lambda: HB.rescue(x=-3.9, d=13.8))),
    taken=("harbour:storm+boat", "ben", dict(water="chin", things=lambda: HB.rescue(x=-3.9, d=13.8, reach=1.))),
    wall=("harbour:storm+wall", None, dict(water="chin", things=lambda: [HB.rosie(None, "book")])),
    faces=("harbour:storm+wall", "faces", dict(water="chin", crowd="smile_wave")),
    still=("harbour:storm+wall", "faces", dict(water="chin", crowd="smile_still")),
    shock=("harbour:storm+wall", "faces", dict(water="chin", crowd=[(0, "smile_still"), (.2, "shock")])),
    help=("harbour:storm+wall", None, dict(water="chin", crowd=[(0, "shock"), (.1, "run_help")], helpers=5.5, things=lambda: [HB.rosie(None, "shout")])),
    rosie=("harbour:storm+wall", "rosie", dict(water="chin", things=lambda: [HB.rosie(None, "book")])),
    end=("harbour:storm+end", None, dict(water="chin", crowd="smile_still", things=lambda: [HB.rosie(None, "book")])),
    no=("harbour:storm+end", "rosie", dict(water="chin", crowd=[(0, "smile_still"), (.2, "shock")], things=lambda: [HB.rosie(None, "shout")])),
    fight=("harbour:storm+wall", "rosie", dict(water="chin", things=lambda: [HB.rosie(None, "fight")])),
    throw=("harbour:storm+end", "rosie", dict(water="chin", crowd="smile_still", things=lambda: [HB.rosie(None, "throw", t=.4), HB.flying_book(None, .12)])),
    flight=("harbour:storm+wall", None, dict(water="chin", crowd="smile_still", things=lambda: [HB.rosie(None, "throw", t=.9), HB.flying_book(None, .6, end=(-1.6, 1.4, 9.))])),
    night=("harbour:night+rock", None, dict(water="knees", crowd="none", things=lambda: [OM()])),
    fishing=("harbour:day+fishing", None, dict(things=lambda: [HB.fisher(None, "BEN", -1.05 * -1, -1), HB.fisher(None, "OMAR", -1.05, 1, bands=2), HB.bucket(), HB.gulls()])),
    two=("harbour:dusk+fishing", "two", dict(water=0., things=lambda: [HB.fisher(None, "BEN", 1.05, -1, "look"), HB.fisher(None, "OMAR", -1.05, 1, bands=2), HB.bucket(), HB.gulls()])))


def scene(name, t=2., width=1600, **over):
    key, cam_, kw = SCENES[name]
    kw = {**kw, **over}
    if callable(kw.get("things")):
        kw["things"] = kw["things"]()
    return HB.picture(key, t, cam=cam_, width=width, **kw)


if __name__ == "__main__":
    cmd, *a = sys.argv[1:] or ["names"]
    t0 = time.time()
    if cmd == "names":
        print(" ".join(SCENES))
    elif cmd == "one":
        ims = [scene(n, float(a[-1]) if a[-1][0].isdigit() else 2., 1600 if len([q for q in a if not q[0].isdigit()]) < 2 else 800) for n in a if not n[0].isdigit()]
        im = Image.new("RGB", (1600, ims[0].height * ((len(ims) + 1) // 2 if len(ims) > 1 else 1)))
        for i, q in enumerate(ims):
            im.paste(q, (800 * (i % 2), q.height * (i // 2)))
        im.save("/tmp/snh_one.jpg", quality=88)
    elif cmd == "sheet":                                              # every camera x light; one row per call part: sheet 0..5, then sheet join
        LI = ("day", "sunrise", "dusk", "storm")
        V = {"wide": lambda d: [HB.omar(None, "pole" if d else "stand")], "rock": lambda d: [HB.omar(None, "pole" if d else "stand")],
             "boat": lambda d: [HB.boat(None, -4.4, 13.6, "reach" if d else "row", 1)], "wall": lambda d: [HB.rosie(None, "book" if d else "stand")],
             "end": lambda d: [HB.rosie(None, "book" if d else "stand")], "fishing": lambda d: [HB.fisher(None, "BEN", 1.05, -1), HB.fisher(None, "OMAR", -1.05, 1, bands=2), HB.bucket(), HB.gulls()] if not d else [HB.omar(None, "pole")]}
        w = 392; rows_ = []
        im = Image.new("RGB", (1600, 6 * 246), "white"); dr = ImageDraw.Draw(im)
        for j, (v, th) in enumerate(V.items()):
            for i, l in enumerate(LI):
                st = l == "storm"
                im.paste(HB.picture(f"harbour:{l}+{v}", 2., width=w, things=th(st), water=1. if st else None), (4 + 399 * i, 22 + 246 * j)); dr.text((8 + 399 * i, 6 + 246 * j), f"harbour:{l}+{v}", fill="black")
        im.save(ASSETS / "harbour_sheet.jpg", quality=86)
    elif cmd == "strip":                                              # 8 neighbouring frames at 24 fps, the same crop
        im = Image.new("RGB", (1600, 2 * 247), "white"); dr = ImageDraw.Draw(im)
        for i in range(8):
            im.paste(scene("chest", 3. + i / 24, 392), (4 + 399 * (i % 4), 22 + 247 * (i // 4))); dr.text((8 + 399 * (i % 4), 6 + 247 * (i // 4)), "frame %d" % i, fill="black")
        im.save(ASSETS / "harbour_strip.jpg", quality=90)
    elif cmd in ("tide", "crowd", "story"):
        P = dict(tide=[("rock", dict(water=q, wave=.12 if q in ("low",) else .3 if q in ("shoes", "knees") else .8, crowd="none" if q in ("low", "shoes") else None, things=[HB.omar(None, "pole", bands=1 if q == "chin" else 2)]), q, "omar") for q in ("low", "shoes", "knees", "belt", "chest", "chin")],
                 crowd=[("faces", dict(crowd=q), str(n), "faces") for n, q in (("smile_wave", "smile_wave"), ("smile_still", "smile_still"), ("smiles go out", [(0, "smile_still"), (1.65, "shock")]), ("shock", "shock"), ("run_help +1.5 s", [(0, "shock"), (.5, "run_help")]), ("run_help +6 s", [(-9, "shock"), (-4., "run_help")]))],
                 story=[(n, {}, n, None) for n in ("pull", "floating", "taken", "row", "end", "no", "help", "two")])[cmd]
        hh = 450; im = Image.new("RGB", (1600, (hh + 20) * ((len(P) + 1) // 2)), "white"); dr = ImageDraw.Draw(im)
        for i, (n, kw, tx, cam_) in enumerate(P):
            if cam_:
                SCENES["_"] = (SCENES[n][0], cam_, SCENES[n][2])
            im.paste(scene("_" if cam_ else n, 2., 796, **kw), (2 + 800 * (i % 2), 18 + (hh + 20) * (i // 2))); dr.text((8 + 800 * (i % 2), 4 + (hh + 20) * (i // 2)), tx, fill="black")
        im.save(ASSETS / f"harbour_{cmd}.jpg", quality=86)
    elif cmd == "numbers":
        bad = 0
        for n in a or ("omar", "row", "fishing"):                       # 40 neighbouring frames: the picture changes evenly, no frame jumps, none stands still
            F_ = [np.asarray(scene(n, 3. + i / 24, 480, rain_=0.), np.int16) for i in range(40)]
            dif = np.array([np.abs(p - q).mean() for p, q in zip(F_, F_[1:])]); r = dif.max() / np.median(dif); st = dif.min()
            tile = max(np.abs(p - q).mean(axis=2).reshape(-1, 30, 480)[:, :, :].mean(axis=(1, 2)).max() for p, q in zip(F_, F_[1:]))
            ok = r < 1.6 and st > .05; bad += not ok; print(f"smooth {n:8s} change per frame {np.median(dif):.2f} largest/median {r:.2f} smallest {st:.2f} worst row {tile:.1f}", "ok" if ok else "BAD")
        same = np.abs(np.asarray(scene("omar", 3., 480), np.int16) - np.asarray(scene("omar", 3., 480), np.int16)).max(); bad += same > 0; print("same second twice, largest difference", same)
        cr = HB.crowd_of(); print("people", cr.n, "different", len({q["who"] for r in cr.rows for q in r["ppl"]})); bad += cr.n < 300
        for q in ("dry", "shoes", "knees", "belt", "chest", "chin"):     # where the still water stands on Omar
            print(f"{q} {HB.tide(q) / 1.339:.2f} of his height", end="; ")
        gap = []
        for i in range(24):                                             # Ben's hand and Omar's hand over 6 s of storm
            f = None; th = HB.rescue(x=-3.9, d=13.8, reach=1.)
            HB.picture("harbour:storm+boat", i / 4, width=240, water="chin", crowd="none", rain_=0., things=th)
            m = HB.Lens("boat").m(13.8); hb, om = th[0].hand, min((v[:2] for v in th[1].rig["hands"].values()), key=lambda v: math.dist(v, th[0].hand)); gap.append(math.dist(hb, om) / m)
        print(f"\nhands of the rescue: largest gap {max(gap) * 100:.0f} cm"); bad += max(gap) > .08
        for n in ("wide", "wall", "end", "omar", "fishing"):
            scene(n, 1., 1920); t1 = time.time()
            for i in range(4):
                scene(n, 1.1 + i / 24, 1920)
            print(f"{n}: {(time.time() - t1) / 4:.2f} s per 1920 frame", end="; ")
        print("\nBAD" if bad else "\nall ok")
    print("%.1f s" % (time.time() - t0))
