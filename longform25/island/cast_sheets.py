"""isK cast sheets (full size, 1920 px wide).
    ulimit -v 1500000; python3 longform25/island/cast_sheets.py [old|compare|cast|moves|all] [WHO ...]
old      : save the OLD anime columns (run once, before the 2026-12-21 face fix) → assets/_old_compare.png
compare  : old vs new, Ben / Rosie / Omar / Mia → assets/cast_compare_eyes.png
cast     : assets/cast_<who>.png (views + expressions) and assets/cast_lineup.png
moves    : assets/moves_<who>.png (every move of that character, both facings)
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cairo                                   # noqa: E402
import is_cast as K                            # noqa: E402

I = K.I
OUT = HERE / "assets"
W = 1920


def surface(w=W, h=1080, bg="eef1f5"):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(sf)
    c.set_source_rgb(*I.C(bg)); c.paint()
    return sf, c


def label(c, x, y, txt, size=20, col="2a2a33", bold=True, center=False):
    c.select_font_face("DejaVu Sans", 0, 1 if bold else 0)
    c.set_font_size(size)
    if center:
        x -= c.text_extents(txt).x_advance / 2
    c.move_to(x, y); c.set_source_rgb(*I.C(col)); c.show_text(txt)


def bust(c, who, cx, top, head_px, pose, view="front", t=.3, clip=None):
    b = K.CAST[who]["body"]
    s = head_px / (.30 * b["head_scale"]) / K.height(who)
    h = K.height(who, s)
    c.save()
    if clip:
        c.rectangle(*clip); c.clip()
    r = K.draw(c, who, cx, top + h * .985, pose, t, scale=s, view=view)
    c.restore()
    return r


CMP = ["BEN", "ROSIE", "OMAR", "MIA"]


def _compare_cols(c, which):
    """which: 0 = old column, 1 = new column of each character block."""
    bw = W / 4
    s = 470 / K.height("BEN")
    for i, who in enumerate(CMP):
        x0 = i * bw + which * bw / 2
        c.save(); c.rectangle(x0, 0, bw / 2, 1080); c.clip()
        c.rectangle(x0 + 3, 3, bw / 2 - 6, 1074); c.set_source_rgb(*I.C("e9e4ef" if which == 0 else "dfeaf2")); c.fill()
        label(c, x0 + bw / 4, 30, f"{K.CAST[who]['label']} — {'OLD' if which == 0 else 'NEW'}", 19, center=True)
        bust(c, who, x0 + bw / 4, 64, 190, dict(face=0., emo="smile", mouth=.3), clip=(x0 + 3, 40, bw / 2 - 6, 420))
        floor = 1050
        c.set_source_rgba(0, 0, 0, .1); I.ell(c, x0 + bw / 4, floor, 60, 9); c.fill()
        K.draw(c, who, x0 + bw / 4, floor, dict(face=.6 if which else .6, la=(.04, .12), ra=(.10, .12)), .3, scale=s)
        c.restore()


def compare(old=False):
    sf, c = surface(bg="f6f4f0")
    if old:
        _compare_cols(c, 0)
        sf.write_to_png(str(OUT / "_old_compare.png"))
        return
    _compare_cols(c, 1)
    oldsf = cairo.ImageSurface.create_from_png(str(OUT / "_old_compare.png"))
    bw = W / 4
    for i in range(4):
        c.save(); c.rectangle(i * bw, 0, bw / 2, 1080); c.clip(); c.set_source_surface(oldsf, 0, 0); c.paint(); c.restore()
    sf.write_to_png(str(OUT / "cast_compare_eyes.png"))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "old":
        compare(old=True)
    if what in ("compare", "all"):
        compare()
    if what in ("cast", "all") or what == "moves":
        import cast_sheets_more as M                # noqa: E402  (cast + move sheets)
        M.main(what, sys.argv[2:])
    print("ok")
