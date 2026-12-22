"""isStyle test sheets (1920x1080): heads_A/B, compare_cast, expressions, genius_mode.
    ulimit -v 1500000; python3 longform25/island/style_test/sheets.py [heads|compare|expr|genius|all]"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import cairo                                   # noqa: E402
import is_cast as K                            # noqa: E402

I = K.I
W, H = 1920, 1080


def surface(bg="eef1f5"):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(sf)
    c.set_source_rgb(*I.C(bg)); c.paint()
    return sf, c


def label(c, x, y, txt, size=22, col="2a2a33", bold=True, center=False):
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0)
    c.set_font_size(size)
    if center:
        x -= c.text_extents(txt).x_advance / 2
    c.move_to(x, y); c.set_source_rgb(*I.C(col)); c.show_text(txt)


def head_scale_h(who, head_px):
    b = K.CAST[who]["body"]
    return head_px / (.30 * b["head_scale"]) / K.height(who)


def bust(c, who, cx, top, head_px, pose, anime, view="front", t=0., clip=None):
    s = head_scale_h(who, head_px)
    h = K.height(who, s)
    b = K.CAST[who]["body"]
    floor = top + h * (1.0 + .02) - (.30 * b["head_scale"] * h * 0) + h * .0
    # head top ≈ floor - h·(1 - small): place so the head top sits at `top`
    floor = top + h * .985
    c.save()
    if clip:
        c.rectangle(*clip); c.clip()
    r = K.draw(c, who, cx, floor, pose, t, scale=s, view=view, anime=anime)
    c.restore()
    return r


def heads(names, out):
    sf, c = surface()
    views = [("CURRENT front", False, 0., "front"), ("CURRENT 3/4", False, .6, "front"), ("ANIME front", True, 0., "front"),
             ("ANIME 3/4", True, .6, "front"), ("ANIME profile", True, .97, "front"), ("ANIME back", True, 0., "back")]
    cw, ch_ = W / 6, (H - 40) / len(names)
    for j, (title, *_r) in enumerate(views):
        label(c, cw * j + cw / 2, 28, title, 20, center=True)
    for i, who in enumerate(names):
        for j, (title, anime, face, view) in enumerate(views):
            x0, y0 = cw * j, 40 + ch_ * i
            c.rectangle(x0 + 3, y0 + 3, cw - 6, ch_ - 6); c.set_source_rgb(*I.C("dfe6ee" if anime else "e9e4ef")); c.fill()
            bust(c, who, x0 + cw / 2, y0 + 34, 150 if len(names) > 3 else 170, dict(face=face), anime, view,
                 clip=(x0 + 3, y0 + 3, cw - 6, ch_ - 6))
        label(c, 10, 40 + ch_ * i + 24, K.CAST[who]["label"], 18)
    sf.write_to_png(str(out))


def compare(out):
    sf, c = surface("f3f1ec")
    widths = dict(BEN=250, OMAR=280, ROSIE=240, MIA=255, TANK=350, KAI=255, PARK=255)
    tot = sum(widths.values())
    x = (W - tot) / 2
    s = 345 / K.height("TANK")
    for row, anime in enumerate((False, True)):
        y0 = row * 540
        c.rectangle(0, y0, W, 540); c.set_source_rgb(*I.C("eef0f4" if anime else "f4efe9")); c.fill()
        label(c, 16, y0 + 30, "ANIME layer" if anime else "CURRENT (house look)", 24, "1f2a44")
        xx = x
        for who in K.ORDER:
            wd = widths[who]
            floor = y0 + 525
            c.set_source_rgba(0, 0, 0, .08); I.ell(c, xx + wd * .30, floor, 50, 8); c.fill()
            I.ell(c, xx + wd * .72, floor, 50, 8); c.fill()
            K.draw(c, who, xx + wd * .25, floor, dict(face=0.), 0., scale=s, anime=anime)
            K.draw(c, who, xx + wd * .70, floor, dict(face=.6, la=(.04, .12), ra=(.10, .12)), 0., scale=s,
                   anime=anime)
            if row == 0:
                label(c, xx + wd / 2, 62, K.CAST[who]["label"], 20, center=True)
            xx += wd
    sf.write_to_png(str(out))


EXPR = [("smile, talking", dict(emo="smile", mouth=.55, look=(.2, 0))),
        ("sparkle eyes", dict(emo="smile", mouth=.7, fx={"sparkle"}, look=(0, -.2))),
        ("shock-white + sweat", dict(emo="shock", mouth=.6, fx={"shockwhite", "sweat"})),
        ("blush lines + sweat", dict(emo="blush", fx={"blush", "sweat"}, look=(.4, .5), face=.3)),
        ("angry", dict(emo="angry", mouth=.35, face=.35)),
        ("crying", dict(emo="cry", mouth=.4))]


def expressions(out):
    sf, c = surface("f2f4f8")
    cw = W / 6
    for i, who in enumerate(("BEN", "ROSIE")):
        for j, (title, pose) in enumerate(EXPR):
            x0, y0 = cw * j, i * 540
            c.rectangle(x0 + 4, y0 + 4, cw - 8, 532); c.set_source_rgb(*I.C("dde7f0" if i == 0 else "f3e3ec")); c.fill()
            bust(c, who, x0 + cw / 2, y0 + 70, 230, dict(pose), True, clip=(x0 + 4, y0 + 4, cw - 8, 532), t=.3)
            c.rectangle(x0 + 4, y0 + 496, cw - 8, 40); c.set_source_rgba(1, 1, 1, .85); c.fill()
            label(c, x0 + cw / 2, y0 + 523, f"{K.CAST[who]['label']}: {title}", 17, center=True)
    sf.write_to_png(str(out))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("heads", "all"):
        heads(["BEN", "OMAR", "ROSIE", "MIA"], HERE / "heads_A.png")
        heads(["TANK", "KAI", "PARK"], HERE / "heads_B.png")
    if what in ("compare", "all"):
        compare(HERE / "compare_cast.png")
    if what in ("expr", "all"):
        expressions(HERE / "expressions.png")
    print("ok")
