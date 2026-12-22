"""QA sheet per set: standing + seated rankzero-style figures on the marks, named framings, light variants, walk overlay.
    python3 sets_qa.py living_room [kitchen ...] [--marks]   -> sheets/set_<name>.jpg   (1600 px wide)
    --fast = main view + night only (edit loops: 2 bakes instead of 8) -> /tmp/set_<name>.jpg
QA only: figures come from rankzero/ (rz_moves); films use la_cast."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rankzero"))
import rz_moves as M
import rz_cast as C
sys.path.insert(0, str(HERE))
import sets_lib as SL
import sets_engine as R

FONT = ImageFont.truetype("DejaVuSans-Bold.ttf", 18)
WHO = ("BEN", "ROSIE", "OMAR", "MOM", "DAD", "JUNE", "BLAZE", "TEACHER")


def figure(key, who, spot=None, seat=None, d=1, t=.4):
    """(feet_y, painter) for SL.paint."""
    if spot:
        q = SL.stand(key, spot)
        sc = q["hs"] / C.height("BEN")
        return q["y"], SL.cast_layer(lambda c: C.draw(c, who, q["x"], q["y"], M._base(d, .4, emo="smile"), t, sc, cape=False))
    q = SL.seat(key, seat)
    sc = q["hs"] / C.height("BEN")
    h = C.height(who, sc)
    fl = q["y"] + M.seat_top(who) * h
    face = q["face"]
    if face in ("front", "back"):
        p, x = M.B.sofa(t, d, who, "smile"), q["x"]
    else:
        d = 1 if face == "right" else -1
        p, x = M.B.sit(t, d, who, emo="smile", hands="knees"), q["x"] + d * .07 * h
    return q["floor"], SL.cast_layer(lambda c: C.draw(c, who, x, fl, p, t, sc, view="back" if face == "back" else "front", cape=False))


def cast(key, n_stand=3, n_seat=3):
    m = SL.marks(key)
    st = [k for k, (x, y) in m.get("stand", {}).items() if not k.startswith("exit") and 120 < x < 2280 and y < 1330]
    seen = {}
    for k in st:                                              # one figure per spot, spread over x
        seen.setdefault(m["stand"][k][0] // 170, k)
    st = [k for k in st if k in seen.values()]
    se = [k for k, (x, y) in m.get("seats", {}).items() if 60 < x < 2340]
    out, w = [], iter(WHO * 3)
    pick = lambda a, n: a[:1] + a[-1:] if n == 2 else a[:n]
    for k in pick(st, n_stand):
        out.append(figure(key, next(w), spot=k, d=1 if m["stand"][k][0] < 1200 else -1))
    for k in pick(se, n_seat):
        out.append(figure(key, next(w), seat=k))
    return out


def tag(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, d.textlength(text, font=FONT) + 16, 26), fill=(20, 20, 30)); d.text((8, 3), text, fill="white", font=FONT)
    return im


def sheet(name, variants=None, marks=False, fast=False):
    keys = [k for g in SL.GROUPS.values() for k in g if SL.parse(k)[0] == name and k != name]
    keys = variants or keys
    out = []
    main = SL.paint(name, cast(name))
    if marks:
        main = SL.walk_overlay(main, name)
    big = tag(main.resize((1600, 900), Image.LANCZOS), name)
    fr = SL.framings(name)
    row = []
    for k in [k for k in fr if k != "wide"][:4]:
        x, y, w, h = fr[k]
        row.append(tag(main.crop((x, y, x + w, y + h)).resize((400, 225), Image.LANCZOS), k))
    var = []
    todo = [f"{name}:{t}" for t in ("day", "dusk", "night", "red") if t != SL.S.DEFAULT_TOD.get(name)] + [f"{name}+empty"]
    if fast:
        todo, keys = [f"{name}:night"] if SL.S.DEFAULT_TOD.get(name) != "night" else [f"{name}:day"], []
    for k in dict.fromkeys(todo + keys):
        try:
            c = cast(k, 1, 1) if "+" in k and "empty" not in k else ()
            var.append(tag(SL.paint(k, c).resize((400, 225), Image.LANCZOS), k.replace(name, "") or k))
        except ValueError:
            pass
    tiles = row + [Image.new("RGB", (400, 225), "white")] * (-len(row) % 4) + var
    rows = -(-len(tiles) // 4)
    im = Image.new("RGB", (1600, 900 + 225 * rows), "white")
    im.paste(big, (0, 0))
    for i, q in enumerate(tiles):
        im.paste(q, (i % 4 * 400, 900 + i // 4 * 225))
    p = Path("/tmp") / f"set_{name}.jpg" if fast else HERE / "sheets" / f"set_{name}.jpg"
    im.save(p, quality=86)
    print("wrote", p.name, im.size, flush=True)


if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if not a.startswith("-")]:
        sheet(n, marks="--marks" in sys.argv, fast="--fast" in sys.argv)
